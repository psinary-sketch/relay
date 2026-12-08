# -*- coding: utf-8 -*-
"""b785_face.py -- THE ACT'S FACE, COMPOSED: b775's sealed face (lines above its lock block) read unedited, the last face any act wrote
(tools/b785_worklist.py B711_FACE; b776 to b784 composed none), the standing paragraphs between b775's blocks carried by the act shift, the
act's own blocks from tools/b785_face_blocks.txt, the field of pre-face commits read from the logs ((R338)(2)(iv)(a)), and the (W) row of the
standing composer: the files the ruling's clauses order written, read from the ruling, added to the list where it does not cover them (b731's
(R341)(2)(i)). The carried paragraphs are found by b775's own blocks' first and last lines in b775's face, no line number kept.
Writes data/b785_registration_<DATE>.txt alone, and only before the lock: it refuses when the face already carries a lock block. Written by the
Write tool from tools/b775_face.py before any run (data/b785_events.txt, the row of its commit): its OLD, MAP, PAT, LOGS and FIXES; the
refusals' two acts, b785 against b784, each kind above b784's count named by its event rows; the summaries reader with a row that restates a
summary another row counts set apart (SKIP_ROWS); the defects reader taking a row with no FOR THE MEASURE sentence, (R395) ordering no
measure and the record reading the rows so (tools/acts/b785.py _measure_b785); the block file's fills (the cadence's kind in three places, the
defects line computed from the defects bank, Component 5's rest); and the arms declared before the lock (DECLARED, DECLARED_LINES, NEWLY) from
the probes (data/b785_probe_<part>.txt) and the pre-lock print. Each of KIND_HEAD, KIND_PARTS, KIND_SHORT, C4_REST, DECLARED, DECLARED_LINES
and NEWLY stands None until set from its read, and the face is refused while one does. b775's own sets stand in tools/b775_face.py, read by
nothing here.
### (R395) as amended (data/b785_amendments.json row 1): the (W) row and N5's write clause regenerated from the ruling by
### tools/standing/amend.py over the act's amendment rows, the regeneration printed into the face's (W) section before the lock.
### The face is written whole to a scratch name beside it and moved over the face only after the write returns (no zero-byte husk on an error).
### Composed after the act's last commit before the gate and before the gate's add (tools/standing/fold/checks.tpl nothing_ahead_ok reads every
### commit to the lock declared on the face by hash but the gate's step commits).
"""
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(T)
D = os.path.join(ROOT, 'data')
sys.path.insert(0, T)
from standing import faceform as FF   # noqa: E402,F401
from standing.faceform import PRE_FACE_TITLE   # noqa: E402
from standing import amend as AM   # noqa: E402
import b785_worklist as K   # noqa: E402
ACT, PREV = 'b785', 'b784'
OLD, NEW = os.path.join(D, 'b783_registration_2026-12-05.txt'), os.path.join(D, 'b785_registration_%s.txt' % K.DATE)   # ### b785: b783's sealed face by its own date, the last face an act wrote (b784 composed none)
OLD_BLOCKS, BLOCKS = os.path.join(T, 'b783_face_blocks.txt'), os.path.join(T, 'b785_face_blocks.txt')
FERRY = os.path.join(D, 'b785_ferry.txt')
ORDER = ('HEAD', 'ZERO', 'A', 'B_TOOLS', 'B_LAST', 'C', 'D', 'NEEDLES', 'G2', 'G2_RUN', 'W', 'Z')
KEEP = ('keiper-b725', 'c2-b725', 'detect-b729', 'zq-b730', 'scratch-b724', 'rebuild-b721', 'b732_phase2_frontdoors')
# ### b785 (the Write tool, before any run): the shift of b775's face to b785 (b775 -> b785, b774 -> b784, b776 -> b786, R385 -> R395), one
# ### pass of one alternation so that no name is shifted twice; b776 to b784 wrote no face, so the carried paragraphs' sentences that name
# ### b774's objects are read against b784's banks in the dry and set by FIXES where b784 has no such object
MAP = {'b783_registration_2026-12-05': 'b785_registration_%s' % K.DATE, 'b781': 'b783', 'b782': 'b784', 'b783': 'b785', 'b784': 'b786',
       '(R393)': '(R395)', 'R393': 'R395'}
PAT = re.compile('|'.join(re.escape(x) for x in KEEP + ('b783_registration_2026-12-05', '(R393)', 'R393', 'b781', 'b782', 'b783', 'b784')))
# ### b785 (the Edit tool, 2026-12-08, before any run): the commits before the act's own as (R395)'s SCOPE READ gives them, relay 39e89c70
# ### (b784's closing step row, at its remote) and PLACE-papers ab9296a0 (b784's last papers commit, at its remote), the worklist's
# ### PRE_RELAY and PRE_PP: the pre-face commits after them. The notes below that name b783's dates and commits are the carry's (scratch
# ### face785.py shifted b783's tool to b785's names); each constant beneath them is set from b785's own reads, its own note beside it
LOGS = ((ROOT, K.PRE_RELAY), (K.PP, K.PRE_PP))
W_ANCHOR = '### No Zeta23 or vendored byte;'
# ### b785: the sentences of b775's face carried between its blocks, read against b785 in the dry and set where (R395), its amendment row,
# ### the cadence or the standing route reads otherwise; set before the face's first write
# ### b785, Component 5 (the Edit tool, 2026-12-06T17:0xZ, after the dry of 16:56Z on 358b866b and before the face's first write): the
# ### carried sentences the dry printed with b775's objects shifted to b785's names where b785's record reads otherwise, each target one
# ### line of the shifted text and found once (scratch carriedof783.py, facedry783a.txt): (G1)'s components, b775's 0 to 4 with 4 its
# ### close (data/b775_ferry.txt :54-:58), b785's 0 to 5 (data/b785_ferry.txt :127-:132); the post-push suite's move, (R385)(8)(d)
# ### and b775's word of 2026-12-02 shifted to (R395), which has no (8)(d), where b785's is amendment row 1 on the author's answer of
# ### 03:14:11Z (data/b785_author_answers.txt :7), in (G2)'s head and its foot; the freeze, b774's face shifted to b784's, which b784
# ### never wrote, where the freeze reads b775's (data/b785_events.txt (105)); the figure arms' reference, b775's figures by the act
# ### module's six overrides (events (117)); the long-phase arm's banks, b775's ten against b775's root by override 4115dec6ec1b (events
# ### (131)); tools/standing/'s version, v1.40.5 (allow.py, hook.py and arms.py unchanged since b784's close 9c19a0d2, VERSION alone
# ### moved among the four, git diff --stat, read only). No text set here carries a token g2_names counts. b785, Component 5 (the Edit
# ### tool, 2026-12-06): v1.40.6 at 1d53344b (amendment row 2: pushcheck.py, standingdry.py and VERSION; allow.py, hook.py and arms.py
# ### still untouched); (the Edit tool, 2026-12-06T22:1xZ) v1.40.7 at f7cf81bd (amendment row 3: pushcheck.py and VERSION; the same three
# ### still untouched).
FIXES = ()   # ### b785: set after the first dry, each target read once
# ### b785: the block file's three places for the cadence's kind, read by `tools/standing/cadence.py show b785`; set before the first run
# ### b785, Component 5 (the Edit tool, 2026-12-06T16:5xZ, before any run of this tool): the cadence's show of 16:25:07Z (data/b785_events.txt
# ### (133)): THE KIND PAPER by [K29], the (W) list reaching phase1.5/method/THE_METHOD_CANON.md; the pre-run's ten parts each RUN, b784
# ### having committed no pre-run bank of standing-c to standing-b3, standing-a1, standing-a2 and the act part keeping their place; in the
# ### previous act's mode three RUN and seven NOT RUN, not a sitting, that pass moved to the deposit act by amendment row 1
# ### b785, Component 5 (the Edit tool, 2026-12-08, before any run of this tool): the cadence's show of 00:21Z: THE KIND LEAN AND NO PAPER
# ### by [K27], the (W) list naming a kernel's files (12 patterns) and no path under day1/, phase1.5/, phase2/ or internal/ of PLACE-papers;
# ### at the pre-run standing-a1, standing-a2, standing-c, standing-b1, standing-b3 and the act part RUN, standing-b2a to standing-b2d NOT
# ### RUN; in the previous act's mode standing-a1, standing-a2 and the act part RUN and the seven others not, that pass moved to the deposit
# ### act by amendment row 1
KIND_HEAD = ('LEAN AND NO PAPER by [K27], the (W) list naming a kernel`s files (12 patterns) and no path under day1/, phase1.5/, phase2/ or '
             'internal/ of PLACE-papers, so at the pre-run standing-a1, standing-a2, standing-c, standing-b1, standing-b3 and the act part run '
             'and standing-b2a to standing-b2d, the act-root chain`s four quarters, not, and in the previous act`s mode standing-a1, standing-a2 '
             'and the act part run and the seven others not, not a sitting, that pass moved to the deposit act by amendment row 1')
KIND_PARTS = ('standing-a1, standing-a2, standing-c, standing-b1, standing-b3 and the act part, six of ten, standing-b2a to standing-b2d not '
              'run by [K27]')
KIND_SHORT = 'LEAN AND NO PAPER by [K27]'
# ### b785: Component 5's commits from the record block to this face's tool, each with its step row and its events row; set before the first run
# ### b785, Component 5 (the Edit tool, before any run): the commits after this tool's block file to this face's writing, each in the face's
# ### field and on its step row; set again with their hashes before the face is written where a later commit stands
C4_REST = None
# ### b785: the arms failing at the pre-run on real state, declared by name before the lock, each with its reason, set by hand from b785's
# ### probes and `tools/standing/prelock.py print b785`; NEWLY the print's list by name
# ### b785, Component 5 (the Edit tool, before any run): from the probes of standing-a1, standing-a2 (its run of 16:11:06Z), standing-b3 and
# ### the act part (data/b785_events.txt (105), (118), (126), (132)), each predicate read at its line: standing-a2's eight on the record as it
# ### stands, standing-b3's one and the act part's three that a step before the lock does not reach (G-ROWGEN-STEPZERO, its route barred by
# ### (R395)(15); G-LISTINGS-BEFORE-CLAUSES and G-ACT-CURRENT, as b774 and b775 declared them). The act part's other ten read steps not yet
# ### made before the lock (the gate's dry step, the closing dry, the rootdry, the guard, this face, the entry, the root, the trail), and
# ### G-DELETES-ONE-BRANCH reads the command bank `record commands` writes before the lock, as at b773, b774 and b775: none declared.
# ### NEWLY the fifteen of scratch prelockvs783.py's compare against b775's lists (events (132)), by name.
DECLARED = None
DECLARED_LINES = None
NEWLY = None

def shift(s):
    return PAT.sub(lambda m: MAP.get(m.group(0), m.group(0)), s)


def blocks(path):
    out, cur = {}, None
    for l in open(path, encoding='utf-8').read().split('\n'):
        m = re.match(r'^@@@ (\S+)$', l)
        if m:
            cur = m.group(1)
            out[cur] = []
        elif cur:
            out[cur].append(l)
    return {k: '\n'.join(v).rstrip('\n') for k, v in out.items()}


def carried(o, old):
    """the paragraphs of b775's face standing between its blocks: gap[k], the lines after block k up to the next; the lines found by each
    block's own last and first lines, each read once."""
    gaps = {}
    i = 0
    for n, k in enumerate(ORDER):
        ls = old[k].split('\n')
        first = next(l for l in ls if l and '@@' not in l)
        last = ls[-1]
        a = o.index(first, i)
        b = o.index(last, a)
        if n:
            gaps[ORDER[n - 1]] = o[i:a]
        i = b + 1
    return gaps


WORDS = ('no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen',
         'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen', 'twenty', 'twenty-one', 'twenty-two', 'twenty-three', 'twenty-four',
         'twenty-five', 'twenty-six', 'twenty-seven', 'twenty-eight', 'twenty-nine', 'thirty', 'thirty-one', 'thirty-two', 'thirty-three',
         'thirty-four', 'thirty-five', 'thirty-six', 'thirty-seven', 'thirty-eight', 'thirty-nine', 'forty', 'forty-one', 'forty-two',
         'forty-three', 'forty-four', 'forty-five', 'forty-six', 'forty-seven', 'forty-eight', 'forty-nine', 'fifty', 'fifty-one',
         'fifty-two', 'fifty-three', 'fifty-four', 'fifty-five', 'fifty-six', 'fifty-seven', 'fifty-eight', 'fifty-nine', 'sixty')
WORDS = WORDS + tuple(t_ + ('-' + u_ if u_ else '') for t_ in ('sixty', 'seventy', 'eighty', 'ninety') for u_ in ('',) + WORDS[1:10])[1:]


def _refusal_rows(act):
    """the hook's refusals bank of an act, one row a line ("<time> | <KIND> | <tool> | ..."), as (line number, time, kind); () where absent."""
    p = os.path.join(D, '%s_hook_refusals.txt' % act)
    if not os.path.exists(p):
        return ()
    out = []
    for n, l in enumerate(open(p, encoding='utf-8').read().split('\n'), 1):
        f = [x.strip() for x in l.split(' | ')]
        if len(f) >= 2 and re.match(r'^\d{4}-\d\d-\d\dT[\d:]+Z$', f[0]) and re.match(r'^[A-Z]+$', f[1]):
            out.append((n, f[0], f[1]))
    return tuple(out)


def _kinds(rows):
    k = {}
    for _n, _t, kind in rows:
        k[kind] = k.get(kind, 0) + 1
    return k


# ### [U3]: each refusal kind above b784's count (data/b784_hook_refusals.txt: READ 1, LIMIT 1), the rows of data/b785_events.txt that enter
# ### it. b785 (the Edit tool, 2026-12-08, before any run, the two banks read by their rows' time and kind alone): REDIR 2 (16:17:25Z,
# ### 16:57:22Z; events (16), (34)), PLAINGIT 1 (16:50:59Z; events (31)), PIPE 2 (17:04:36Z, 00:57:15Z; events (36), (92)), WLIST 1
# ### (00:06:48Z; events (90)); LIMIT 1 (20:20:07Z) not above b784's 1
ABOVE_EVENTS = {'REDIR': ('16', '34'), 'PLAINGIT': ('31',), 'PIPE': ('36', '92'), 'WLIST': ('90',)}

def refusals():
    """from the bank (no count kept by hand): the hook's refusals before this lock counted by kind, against b784's bank, and the kinds above
    b784's count, each entered by events rows by [U3] (data/b754_rules.txt (12)). Returns (n, kinds, sentence). Each row read by its time and
    kind alone; no other field of a row is printed."""
    own, prev = _refusal_rows(ACT), _refusal_rows(PREV)
    ko, kp = _kinds(own), _kinds(prev)
    kinds = ', '.join('%s %d' % (k, ko[k]) for k in sorted(ko)) or 'NONE'
    pk = ', '.join('%s %d' % (k, kp[k]) for k in sorted(kp)) or 'none'
    if not own:
        return '0', 'NONE', ('The hook refused nothing before this lock (data/%s_hook_refusals.txt absent), so by [U3] no kind stands above '
                             '%s`s count (data/%s_hook_refusals.txt: %s).' % (ACT, PREV, PREV, pk))
    rows = '; '.join('%s :%d %s' % (kind, n, t[11:]) for n, t, kind in own)
    above_k = [k for k in sorted(ko) if ko[k] > kp.get(k, 0)]
    ev_t = open(os.path.join(D, '%s_events.txt' % ACT), encoding='utf-8').read().replace(chr(13), '')
    bodies = dict((m.group(1), m.group(2)) for m in EVENT_ROW.finditer(ev_t))
    for k in above_k:
        es = ABOVE_EVENTS.get(k) or ()
        if not es or any(k not in bodies.get(e, '') or 'REFUS' not in bodies.get(e, '').upper() for e in es):
            sys.exit('REFUSED: the kind %s stands above %s`s count (%d against %d) with no event row of data/%s_events.txt naming it '
                     '(ABOVE_EVENTS %r) -- NOTHING WRITTEN' % (k, PREV, ko[k], kp.get(k, 0), ACT, es))
    above = ', '.join('%s %d against %d (events %s)' % (k, ko[k], kp.get(k, 0), ', '.join('(%s)' % e for e in ABOVE_EVENTS[k]))
                      for k in above_k)
    s = ('The hook refused %d call%s before this lock, each before it ran (data/%s_hook_refusals.txt: %s), counted by kind %s against %s`s '
         'bank`s %s; by [U3] each kind above %s`s count is entered by events of data/%s_events.txt and takes no letter: %s.'
         % (len(own), '' if len(own) == 1 else 's', ACT, rows, kinds, PREV, pk, PREV, ACT, above or 'none above it'))
    return str(len(own)), kinds, s


# ### an events row of one actor or of several ("THE SEAT'S AND THE HOST'S")
EVENT_ROW = re.compile(r"(?ms)^    \((\d+)\) THE [A-Z']+(?:(?:,| AND) THE [A-Z']+)* \[[^\]]*\]: (.*?)(?=^    \(\d+\) |^\S|\Z)")
BODY_COUNTS = {}
# ### b785: a row whose head names a summary another row counts: events (13), THE RESTATEMENT AFTER THE SUMMARY OF 23:06:51Z, LATE, the
# ### summary that events (9) counts; set apart, the row it restates named
SKIP_ROWS = {}

def summaries():
    """from the events bank: the act's summaries of the session, the rows of any actor or actors whose head names a SUMMARY or SUMMARIES. A
    row's head is read across its lines, from its tag to the first full stop after which most letters of the next thirty characters are
    small (the body's opening among them); each row counted for each summary its head names (a head naming "<WORD> SUMMARIES" by its number
    word; a row of BODY_COUNTS by the boundaries its body lists; otherwise one, and one more for each " AND A " in the clause naming it); a
    row of SKIP_ROWS not counted, the row it restates counting its summary. The count read against the chain read's boundaries after the
    delivery's first word (:12595) by hand before the face is composed: 21 at events (106), :12642 to :26307 (the chain read of 06:00:17Z);
    31 at events (133), :12642 to :33633 (the chain read of 16:42:34Z), (13) set apart; 32 at events (134), :12642 to :34263 (the chain
    read of 16:57Z).
    Returns (the phrase "<n words> summaries within it (events (a), ..., (z))", n, the rows with their counts)."""
    t = open(os.path.join(D, '%s_events.txt' % ACT), encoding='utf-8').read().replace(chr(13), '')
    hits = []
    for m in EVENT_ROW.finditer(t):
        row_ = ' '.join(x_.strip() for x_ in m.group(2).split('\n'))
        head_ = row_
        for p_ in re.finditer(r'\. ', row_):
            nx_ = [c_ for c_ in row_[p_.end():p_.end() + 30] if c_.isalpha()]
            if nx_ and sum(1 for c_ in nx_ if c_.islower()) * 2 > len(nx_):
                head_ = row_[:p_.start() + 1]
                break
        cl_ = [c_ for c_ in head_.split(';') if re.search(r'\bSUMMAR(?:Y|IES)\b', c_)]
        if not cl_ or 'BEFORE THE DELIVERY' in head_:
            continue
        if m.group(1) in SKIP_ROWS:
            if SKIP_ROWS[m.group(1)] not in [h_[0] for h_ in hits]:
                raise SystemExit('REFUSED: the events bank`s row (%s) set apart for row (%s), which no counted row precedes'
                                 % (m.group(1), SKIP_ROWS[m.group(1)]))
            continue
        if m.group(1) in BODY_COUNTS:
            b_ = re.findall(r':\d{5,6} \(\d\d:\d\d:\d\dZ\)', row_)
            if len(b_) != BODY_COUNTS[m.group(1)]:
                raise SystemExit('REFUSED: the events bank`s row (%s) lists %d boundaries against the %d its count reads'
                                 % (m.group(1), len(b_), BODY_COUNTS[m.group(1)]))
            hits.append((m.group(1), len(b_)))
            continue
        c_ = cl_[0]
        w_ = re.search(r'\b([A-Z][A-Z-]*) SUMMARIES\b', c_)
        hits.append((m.group(1), WORDS.index(w_.group(1).lower()) if w_ and w_.group(1).lower() in WORDS[2:] else 1 + c_.split('SUMMAR')[0].count(' AND A ')))
    ns, n_ = [h_[0] for h_ in hits], sum(h_[1] for h_ in hits)
    lst = ', '.join('(%s)' % n for n in ns[:-1]) + (' and (%s)' % ns[-1] if len(ns) > 1 else '(%s)' % ns[-1] if ns else '')
    return ('%s summar%s within it (events %s)' % (WORDS[n_] if n_ < len(WORDS) else n_, 'y' if n_ == 1 else 'ies', lst)), n_, hits


def defects():
    """the defects line of the block file's (0), in b775's form, computed from data/b785_defects.txt: each lettered row by its head, "(letter)
    <ACTOR> [CLAIM|CLOSE ; NEW|REPEAT <act> (<letter>)]:", counted by tag, by actor and by NEW or REPEAT, every REPEAT with the class its tag
    names; a row's FOR THE MEASURE sentence read where it stands for the class a carried constant read with its previous meaning (the rule of
    tools/acts/b775.py _measure_r378), and a row with none read as naming none, (R395) ordering no measure (tools/acts/b785.py _measure_b785
    reads the rows so); a lettered row the head pattern does not read refused. An apostrophe in a letter or a tag printed as a backtick."""
    t = open(os.path.join(D, '%s_defects.txt' % ACT), encoding='utf-8').read().replace(chr(13), '')
    heads = re.findall(r"(?m)^    \([a-z]'*\) THE ", t)
    out = []
    for r in re.split(r"(?m)^(?=    \([a-z]'*\) )", t):
        m = re.match(r"^    \(([a-z]'*)\) (THE [A-Z' ]+?) \[(CLAIM|CLOSE) ; (NEW|REPEAT ([^\]]+))\]: ", r)
        if not m:
            continue
        fm = re.search(r'FOR THE MEASURE: (.+?)(?: The defective step|$)', ' '.join(r.split()))
        out.append(dict(l=m.group(1), actor=m.group(2), tag=m.group(3), kind=m.group(4).split()[0], ref=(m.group(5) or '').strip(), fm=bool(fm),
                        cc=bool(fm and re.search(r'(?<!not )(?<!beside )the class of a carried constant', fm.group(1), re.I))))
    if len(out) != len(heads) or not out:
        raise SystemExit('REFUSED: lettered rows %d against rows read by their heads %d' % (len(heads), len(out)))

    def L(x):
        return '(%s)' % x.replace("'", '`')

    def lst(ds):
        return '(%s)' % ', '.join(L(d['l']) for d in ds)
    n = len(out)
    claim = [d for d in out if d['tag'] == 'CLAIM']
    new = [d for d in out if d['kind'] == 'NEW']
    rep = [d for d in out if d['kind'] == 'REPEAT']
    actors = []
    for d in out:
        if d['actor'] not in actors:
            actors.append(d['actor'])
    by = sorted(actors, key=lambda a: (-sum(1 for d in out if d['actor'] == a), actors.index(a)))
    ap = []
    for i, a in enumerate(by):
        ds = [d for d in out if d['actor'] == a]
        nm = a.lower().replace("'", '`')
        ap.append('%s %d' % (nm, len(ds)) if i == 0 else '%s %d %s' % (nm, len(ds), lst(ds)))
    if len(claim) + (n - len(claim)) != n or len(new) + len(rep) != n or sum(1 for d in out if d['actor'] in actors) != n:
        raise SystemExit('REFUSED: the defects` counts do not sum to their rows')
    actor_s = ', '.join(ap[:-1]) + ' and ' + ap[-1] if len(ap) > 1 else ap[0]
    rep_s = '; '.join('%s, %s' % (L(d['l']), d['ref'].replace("'", '`')) for d in rep)
    fms = [d for d in out if d['fm']]
    cc = [d for d in out if d['cc']]
    if not fms:
        cc_s = ('no row carries a FOR THE MEASURE sentence, (R395) ordering no measure, so none names the class a carried constant read '
                'with its previous meaning (tools/acts/b785.py _measure_b785 reads the rows so)')
    else:
        cc_s = ('each FOR THE MEASURE sentence (%d of %d rows) read for the class a carried constant read with its previous meaning, by the '
                'rule of tools/acts/b775.py _measure_r378: %s' % (len(fms), n, 'none names it' if not cc else '%d (%s)' % (len(cc), ', '.join(L(d['l']) for d in cc))))
    return ('Defects %s-%s are entered (`%s_defects.txt`, %d rows), each before this lock, each tagged CLAIM or CLOSE and NEW or REPEAT: '
            'CLAIM %d %s, CLOSE %d, %s, NEW %d %s, REPEAT %d (%s); %s.'
            % (L(out[0]['l']), L(out[-1]['l']), ACT, n, len(claim), lst(claim), n - len(claim), actor_s, len(new), lst(new), len(rep), rep_s, cc_s))


def pre_face():
    hs = []
    for repo, r in LOGS:
        rng = r if '..' in r else r + '..HEAD'
        hs += subprocess.run(['git', '-C', repo, 'rev-list', '--reverse', rng], capture_output=True, text=True).stdout.split()
    return ' '.join(h[:8] for h in hs)


def main():
    if os.path.exists(NEW) and 'THE REGISTRATION LOCK' in open(NEW, encoding='utf-8').read():
        print('REFUSED: the face carries its lock block')
        return 2
    unset = [n_ for n_, v_ in (('KIND_HEAD', KIND_HEAD), ('KIND_PARTS', KIND_PARTS), ('KIND_SHORT', KIND_SHORT), ('C4_REST', C4_REST),
                               ('DECLARED', DECLARED), ('DECLARED_LINES', DECLARED_LINES), ('NEWLY', NEWLY)) if v_ is None]
    if unset:
        print('REFUSED: not set from b785`s reads:', ', '.join(unset))
        return 2
    o = open(OLD, encoding='utf-8', newline='').read().split('\n')
    o = o[:o.index(next(l for l in o if l.startswith('### THE REGISTRATION LOCK'))) - 1]
    G = carried(o, blocks(OLD_BLOCKS))
    B = blocks(BLOCKS)
    parts = []
    for k in ORDER:
        parts += [B[k]] + [shift(l) for l in G.get(k, [])]
    t = '\n'.join(parts) + '\n'
    t = t.replace('@@PREFACE@@', PRE_FACE_TITLE + ' ' + pre_face())
    t = t.replace('@@DATE@@', K.DATE)
    rn, rk, rs = refusals()
    t = t.replace('@@REFUSED_N@@', rn).replace('@@REFUSED_KINDS@@', rk).replace('@@REFUSALS_ZERO@@', rs)
    sp, sn, sh = summaries()
    t = t.replace('@@SUMMARIES@@', sp)
    ds = defects()
    t = t.replace('@@DEFECTS@@', ds)
    t = t.replace('@@KIND_HEAD@@', KIND_HEAD).replace('@@KIND_PARTS@@', KIND_PARTS).replace('@@KIND_SHORT@@', KIND_SHORT)
    t = t.replace('@@C4_REST@@', C4_REST)
    t = t.replace('@@DECLARED@@', ' '.join('`%s`' % a for a in DECLARED) + '.' if DECLARED else 'NONE.')
    t = t.replace('@@DECLARED_LINES@@\n', ''.join(l + '\n' for l in DECLARED_LINES))
    t = t.replace('@@NEWLY@@', ' '.join('`%s`' % a for a in NEWLY) if NEWLY else 'NONE')
    for a_, b_ in FIXES:
        if t.count(a_) != 1:
            print('REFUSED: a carried sentence to set found %d times: %s' % (t.count(a_), a_[:80].replace('\n', ' / ')))
            return 2
        t = t.replace(a_, b_)
        print('SET:', b_[:100].replace('\n', ' / '))
    left = [x for x in re.findall(r'@@\w+@@', t) if x != '@@N5_WRITES@@']
    if left:
        print('REFUSED: unfilled', sorted(set(left)))
        return 2
    stale = sorted(set(re.findall(r'b785_registration_(?!%s)[\d-]+' % K.DATE, t)))
    if stale:
        print('REFUSED: a stale face date', stale)
        return 2
    ferry = open(FERRY, encoding='utf-8', newline='').read()
    rows = AM.rows_of(ACT)
    row = AM.w_row(ferry, rows, t)
    if t.count(W_ANCHOR) != 1:
        print('REFUSED: the (W) anchor')
        return 2
    if row:
        t = t.replace(W_ANCHOR, row + '\n' + W_ANCHOR)
    regen = AM.regenerate(ACT, ferry, t, rows)
    t = t.replace(W_ANCHOR, '\n'.join(regen) + '\n' + W_ANCHOR)
    t = t.replace('@@N5_WRITES@@', AM.n5_clause(ferry, rows, t).upper())
    left = re.findall(r'@@\w+@@', t)
    if left:
        print('REFUSED: unfilled', sorted(set(left)))
        return 2
    print('\n'.join(regen))
    print('(W) COVERS THE RULING`S CLAUSE-ORDERED FILES:', AM.writes(ferry, rows), '; THE COMPOSER`S ROW:', row or 'NONE NEEDED', '; MISSING AFTER:', AM.missing(ferry, rows, t))
    print('SUMMARIES %d over rows %d: %s' % (sn, len(sh), ' '.join('(%s)x%d' % h for h in sh)))
    print('DEFECTS:', ds)
    print('REFUSALS:', rs)
    if '--dry' in sys.argv:
        print('DRY: nothing written', len(t), 'chars', t.count('\n'), 'lines')
        if '--show' in sys.argv:
            print(t)
        return 0
    tmp = NEW + '.part'
    with open(tmp, 'w', encoding='utf-8', newline='') as f:
        f.write(t)
    os.replace(tmp, NEW)
    print('WROTE', os.path.relpath(NEW, ROOT).replace('\\', '/'), len(t), 'chars', t.count('\n'), 'lines')
    return 0


if __name__ == '__main__':
    sys.exit(main())
