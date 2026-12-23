# -*- coding: utf-8 -*-
"""tools/b849_close.py -- b849, (R459)(2): THE RECORD CLOSE, AND THE COUNT OF (10).
b849's own: carried from tools/b848_close.py by the standing carry (data/b849_carry_close.txt; b848 -> b849, b847 -> b848, R458 -> R459,
R457 -> R458) and set at step zero by scratch setclose849.py, before component 1, as (R459)(2)(gg) orders: the constants to b849's opening row
(relay 069067eb, 03:17:37Z), the gated repository's main at the act's start (64096974) and its price table (data/b849_price.json, read at run
time for the ceiling, the close's hour and the last gate's hour); the texts of (11) and (12) as (R459) gives them; closing() on the carried
helpers, each figure read from its bank: the run of (17) and its verdict, 12 papers by the keys of parts 2 and 3 (50 or 49 by the verdict),
groups F, G, Q and V, eight papers standing with no key, no source entered and no statement set, the checks of (5), the search of (7), the
gates, the entries, the dated lines and the line of FINDINGS of (9), the four prints of (18), the banks of (16) and this act's ledger line;
the waits of the root and of (6)(e) each counted once and set apart from the ceiling ((3)(a)); the expectations N1 to N8 of (R459), each read
on its own and none joined to another. A bank not yet written is read as NOT WRITTEN, so that the dry run runs at step zero and prints each
line the page will hold. The needles of banks not yet written (the run's verdict, the editions' foot, the sentences by part, the search's
foot, the prints, the banks of (16)) are read against their banks when written ((R459)(2)(gg), b842's defect (k), b844's defect (h)) and set
there by the Edit tool, each committed before its run. The scans() route is b835's unchanged; b790's close (tools/b790_close.py) read as a
module for its helpers and scan arms.

  python -X utf8 -u tools/b849_close.py scans dry|bank
  python -X utf8 -u tools/b849_close.py closing dry|write
"""
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import time
from collections import OrderedDict

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b849_worklist as K   # noqa: E402
try:
    import b849_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
except ImportError:             # ### b849 step zero: the keys tool is carried at step zero; were it absent, its identifiers are read from b848's
    import b848_keys as KT      # noqa: E402
try:
    import b849_gate as GT      # noqa: E402  (ORDER, EDITIONS, EARLIER, TITLES: the twenty papers and their editions)
except (ImportError, OSError):  # ### b849 step zero: the gate tool stands carried but reads data/b849_editions.json at import, written at component 1; before it, no paper is read and each line says so (b844 defects (b))
    GT = None
import b790_close as C      # noqa: E402

ACT = 'b849'
NL = '\n'
OPENING = '2026-12-23T03:17:37Z'        # ### b849: the opening row, step 1 (relay 069067eb)
KEYS_AT = EDITION_AT = ERRATA_AT = None   # ### b849: read from the step rows at run time
SCANS = 'b849_close_scans'
CLOSING = 'b849_closing.txt'
HOOK_BANK = 'data/b849_hook_refusals.txt'
GATED_AT = '64096974'   # ### b849: the gated repository's main at the act's start (read at step zero)
ROOT_HEADER = 'Next act'
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.PP = K.PP
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b849_relay_push-b849-preroot_push_out.txt'
PP_CAP = 'b849_PLACE-papers_push-b849-preroot_push_out.txt'
SAFE_CAP = 'b849_Leveled-Foundations-Safe_push-b849-safe_push_out.txt'
C.push_captures = lambda: re.findall(CAP_RX, C.rd(RELAY_CAP)) if os.path.isfile(os.path.join(D, RELAY_CAP)) else []   # ### b849: no push before step zero's

ORDER = tuple(GT.ORDER) if GT else ()
C.QKEYS = {ROOT_HEADER: []}
TITLES = dict((k, GT.TITLES[k]) for k in ORDER)
BASE = dict((k, GT.EDITIONS[k].split('/')[-1]) for k in ORDER)
EARLIER = dict((k, GT.EARLIER[k]) for k in ORDER)


def gate_notes():
    """the places each gate read printed beside its items for the navigator, sentences no key wrote ((6)(b)), read from each gate read's
    lines under PRINTED BESIDE THE ITEMS, each with its gate read and line; none typed"""
    out = []
    for k in ORDER:
        pth = os.path.join(D, 'b849_gate_read_%s.txt' % k)
        if not os.path.isfile(pth) and k in globals().get('NOGATE', ()):
            out.append('%s: NO GATE, by (5)(a) or (5)(b) (data/b849_builder_check.txt ; data/b849_repin.txt)' % k)
            continue
        if not os.path.isfile(pth):
            out.append('%s: NO GATE READ YET' % k)
            continue
        L = io.open(pth, encoding='utf-8').read().split('\n')
        at = [i for i, l in enumerate(L) if l.startswith('## PRINTED BESIDE THE ITEMS')]
        if not at:
            out.append('%s: NO LINE PRINTED BESIDE THE ITEMS READ' % k)
            continue
        for i in range(at[0] + 1, len(L)):
            l = L[i]
            if not l.startswith('##   ('):
                if l.startswith('##   '):
                    continue
                break
            out.append('%s (data/b849_gate_read_%s.txt :%d) %s' % (k, k, i + 1, l[5:].strip()[:260]))
    return out


GATE_NOTES = tuple(gate_notes())
NOT_TAKEN = (
    'Any record at Zenodo, its page, its metadata or its files ; any commit to a kernel or tag of this programme`s own, and any print beyond the four of (18) and the reads of (16)(d) ; any build of a module or call of a toolchain beyond what (18) bounds ((12), (15)).',
    'FOR THE AUTHOR`S READ OF THE EDITIONS WHOLE, before the deposit, by the author`s word of 21 December 21:36Z ([W25]): the twelve editions this act writes, which the navigator gives the author as composed for each verdict, and the eight that stand ; what the author notes at that read is the author`s to order ((12)).',
    'LEFT WITH ITS REASON AT THIS ACT: a row of the Alpöge paper`s table of statements with no Lean statement that calls the seven conditions at the control a written argument from compiled statements, and a row of The Pair {2, 3} that says the same of a statement of another paper, each read at its line and not in its section ; Closure 1 of the monograph, which is the closure for the places and says so ; the row of Exhaustive Enumeration as a Mathematical Method that names the kernel SIDE-window, a kernel the navigator has not read ; the third clause of Theorem 3 of the research paper on Poisson Exhaustion, on zeta beside L(s, chi), which no key writes ; two sentences of the Alpöge paper that say a comparison is this laboratory`s or this paper`s reading of another author`s statements, and the sentences of Paths to the Critical Line that say a reading is written and not compiled ; counts in the monograph outside the catalogue`s passages, which the lens did not read ; three lines that name a paper outside the deposit, two of A Place to Stand and one of The Pair {2, 3} ; the two items of b845 that (R456)(1) names as standing ; the sentence of The Residue and of Paths to the Critical Line on the reading of the conjunction, which stands by (R456)(4)(c)(iii) ((12)).',
    'LEFT WITH THEIR REASON, as (R453)(12) left them and no key here takes them: the titles of the criterion paper and of Paths to the Critical Line written with capitals where another paper cites them ; row A1 of Paths to the Critical Line ; the companion Index Arity at the Critical Line names in its body and not in its References ; the citations with no reference line (Connes and Consani ; Johansson 2015 and Voros 2004 ; the line of Epstein 1903) ; four reference lines of Balance and Positivity ; the order of the reference lists of The Residue and of six names in A Place to Stand, the year of one line and the place of another in The Pair {2, 3} ; Lean names in brackets in The Control (§6) and Paths to the Critical Line ; the title of the monograph`s Chapter 28 ; the words "this collection" in five papers ; the words "The √ mechanism" and the sentence of The Exclusion Argument on the seventh instruction ; the dated lines of the Alpöge paper`s comparison ; the two thirds in the kernel by route 2 ; the line of A Place to Stand on the modular group itself ; the inputs of the order at OPEN_TRAILS :18885 ((12)).',
    'TAKEN AT THIS ACT, of what (R458)(12) and b848`s root left to it: the four names its table did not find in a banked print ((18)) ; the cell of The Control that names the print list of the build (CT-F1) ; the wording from the panel of 22 December ((4)(c)) ; the two runs the wording had left for an act after the deposit ((17)) ((12)).',
)
LEFT = (
    'FOR THE NAVIGATOR`S SEAT, BEFORE THE RECORD PAGES: each item a gate of this act prints, each DIFFERS of (5)(d) and of (5)(e), each line of (7) printed and each hit of the reader`s scan ; the closings of b841 and of this act read whole ; the amendment of the navigator`s written derivation of 19 December at its third step, by (R451)`s corrigendum (id) ; several whole reads of the gated set made apart and compared, before the text of the record pages (the author`s word of 16 December 20:16Z) ((12)).',
    'FOR A LEAN ACT AFTER THE DEPOSIT, each the author`s to order: Parsing Invariance compiled, as a statement about groupings of a list of conditions ; the compiled conjunction of The Residue stated again with the theorem on the range in the place of its assumed middle ; the two thirds by route 1 ; the determination tried at the control`s theta function ; a proof of Hecke`s theorem in the kernel ; the open order on the transformation stage (OPEN_TRAILS :20617), whose trigger the author accepted as met on 19 December ((12)).',
    'FOR THE NEXT ACT THAT EDITS TOOLS: the two readings of the reference compare that are the tool`s own ((R446)(12)), with its matcher for a surname with an initial ; the mask of the gate that matched a word of a heading of A Place to Stand at b833 ; the axioms print that ran with error lines at b841 (its event (27)), set beside b793`s runs of that kernel ((12)).',
    'FOR THE WORK AFTER THIS DEPOSIT, filed by the author as phase 1.6 and later ([W29]): why the average`s remainder after the pole`s share is small at the columns computed, which (17) observes and proves nowhere ; a source read at its text for the sentence PS-F7 writes on Tate`s local test functions ; the sentence of Index Arity at the Critical Line that a reader marked and the navigator did not word ; a row for lambda_2 > 0 in The Unconditional Surround ; one table of standings across the corpus and a reading order, which two readers asked for ((12)).',
    'LEFT TO THE ACTS AFTER: the entries of ERRATA owed on the deposited monograph, which follow the author`s read of the editions whole ; the two figures of the Alpöge paper and the diagrams of the monograph, which stand in the papers` repository beside their copies of record and not in the gated repository ; the two generated maps, the author`s to say whether the deposit carries them ; a name the table of (16)(d) reads as not found after (18), for a Lean act or for the words of its row ; the relay`s tree at a tag that reads clean, by the author`s answer of 19 December 20:49Z, cut by the act that deposits and by none before it ; the text of the record pages, after several whole reads of the gated set made apart and compared, of which the panel of 22 December is one ((12)).',
    'TO THE AUTHOR`S WORD: each deposit ([W5]), each record opened as a draft ; the hits of the scan in seven kernels` trees and the kernels with no licence file at their tags ; the two matters b848`s seat printed with NO ANSWER ((12)). To later Lean acts and to the next act that edits tools: what the closings of b841 to b848 leave to each, as they say there.',
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', None),
    ('the papers` captures', 'staged after a masked read', 'USED: the papers` push captures read masked before their stage'),
    ('over the ceiling', 'the order of (3)(c)', None),
    ('a stop of any kind', '(2)(ae), no question', None),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', None),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: no NOT CLEAR named [U3]'),
    ('the answer of (6)(e) not come', '(6)(f)', None),
    ('the host`s restart flag', 'an event, the act going on ([W6])', 'NOT USED: the flag read at each commit, none set'),
)
STOPS = 'NOT USED: no stop'   # ### set at the close where a stop is met
DOUBTS = 'NOT USED'           # ### set at the close where a doubt is entered as an event
CHAIN_READS = ('the boundaries of the act, each with the call that followed it, read from the session file`s assistant rows by scratch cmds848.py '
               '(the replayed request rows set aside, and read again row by row by scratch rows849.py): :220664 the chain read the first call (:220716) and the restatement next (:220733), '
               'the line set at step zero naming a Write there having read a replayed request row (:220687), set right here by the Edit tool ; '
               ':221396 the chain read the first call (:221458) and the restatement next (:221475) ; '
               ':222150 the write of a scratch of step zero the first call (:222180), then the intake, the chain read not made until after them, defect (a) of this act`s bank ; '
               ':222883 the chain read the first call (:222912) ; :223592 the chain read the first call (:223621) ; :224326 the chain read the first call (:224356) ; '
               ':225148 the chain read the first call (:225233, the replayed request rows set apart) ; '
               ':226316 a stage of the step rows the first call (:226422), the chain read not made after it, a defect of this act`s bank ; '
               ':228372 the chain read the first call (:228518) and the restatement next ; '
               'each summary written before its boundary row (06:44Z against 06:58Z, 08:34Z against 09:15Z), the calls between replayed from before it')   # ### b849: set at the close ((2)(gi)), read by scratch rows849.py
NOGATE = ()   # ### b849, (R459)(5)(a), (b): a paper whose row the builder's check refuses or the re-pin reader reads otherwise goes to no gate; set where one does

def done_captures(name):
    """the stamps of the captures in a push bank whose block reads DONE (a refused push read apart)"""
    t = C.rd(name) if os.path.isfile(os.path.join(D, name)) else ''
    out = []
    for blk in t.split('push_gated: capture on -> ')[1:]:
        m = re.match(r'\S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)', blk)
        if m and 'push_gated: DONE' in blk:
            out.append(m.group(1))
    return out


def pushchecks(name):
    t = C.rd(name) if os.path.isfile(os.path.join(D, name)) else ''
    return t.count('pushcheck CLEAR'), len(re.findall(r'\(pushcheck exit \d+\)', t)), len(done_captures(name))


def scans(mode):
    t0 = time.time()
    struck, _un = C.FS.parse_record()
    stl = C.FS.stems()
    ctl = C.scan_controls(struck, stl)
    names = C.banks(exclude=(SCANS + '.txt', SCANS + '.json', CLOSING))
    rows, hits = C.run_scans(names, struck, stl)
    nk = [r for r in rows if C.flagged(r)]
    ok = all(v for _w, v in ctl)
    L = ['%s -- (R459)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b849_close.py scans)' % (ACT, C.utc()), '',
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


def act_root():
    r = [l for l in lines_of('act_roots.txt') if re.match(r'^\S*\s*%s\b' % ACT, l) or (' %s ' % ACT) in l[:40]]
    return r[-1].strip() if r else 'NOT YET MADE'


def feet(name):
    return [l for l in lines_of(name) if l.startswith('### ###')]


def foot_with(name, needle):
    f = [l for l in feet(name) if needle in l]
    return f[-1] if f else 'NO LINE WITH %s IN data/%s' % (needle, name)


def gate_items():
    """{key: (items, line number)} from each gate read's line "## THE ITEMS: N", the line the entry tool reads"""
    out = {}
    for k in ORDER:
        L = lines_of('b849_gate_read_%s.txt' % k)
        m = [(i + 1, re.match(r'^## THE ITEMS: (\d+)', l)) for i, l in enumerate(L)]
        m = [(i, x) for i, x in m if x]
        out[k] = (int(m[-1][1].group(1)), m[-1][0]) if m else (None, None)
        # ### b849: an amendment bank of (6)(b) beside the read gives the items after it, the read banked standing (INV, RES)
        A = lines_of('b849_gate_read_%s_amend.txt' % k)
        a = [(i + 1, re.match(r'^## THE ITEMS AFTER THE AMENDMENT: (\d+) \(the read banked printed (\d+)\)', l)) for i, l in enumerate(A)]
        a = [(i, x) for i, x in a if x]
        if len(a) == 1 and out[k][0] == int(a[0][1].group(2)):
            out[k] = (int(a[0][1].group(1)), out[k][1])
    return out


def gate_begun():
    """{key: the stamp of the gate's check} from the first line of data/b849_gate_<key>.txt"""
    out = {}
    for k in ORDER:
        L = lines_of('b849_gate_%s.txt' % k)
        m = re.search(r' at (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ), by ', L[0]) if L else None
        out[k] = m.group(1) if m else None
    return out


def entered():
    """{key: verdict} from the entry bank's verdict lines. b828's mend, carried: a key whose read-back route ran before its push (b828 defect
    (b)) is read as entered where its commit in data/b849_safe.json is the main the gated push capture read back once (its DONE block)."""
    out = {}
    for l in lines_of('b849_safe.txt'):
        m = re.match(r'^### ### \*\*([A-Z]+) (ENTERED IN PLACE OF ITS EARLIER EDITION|ADDED),', l)
        if m:
            out[m.group(1)] = m.group(2)
    sp = os.path.join(D, 'b849_safe.json')
    sj = json.load(io.open(sp, encoding='utf-8')) if os.path.isfile(sp) else {}
    cap = C.rd(SAFE_CAP) if os.path.isfile(os.path.join(D, SAFE_CAP)) else ''
    for k in ORDER:
        sha_ = (((sj.get('entries') or {}).get(k) or {}).get('commit') or {}).get('sha')
        if k not in out and sha_ and cap.count('push_gated: main read back at the remote: %s' % sha_) == 1 and sha_ in done_main(cap):
            out[k] = 'ENTERED IN PLACE OF ITS EARLIER EDITION, ITS MAIN READ BACK BY THE PUSH CAPTURE'
        elif k not in out and sha_ and any(re.search(r'\b%s\.\.[0-9a-f]{7}\s+push-b849-safe -> main' % sha_[:7], blk)
                                           for blk in cap.split('push_gated: capture on -> ')[1:] if 'push_gated: DONE' in blk):
            # ### b849's mend: its own read-back met an empty remote; a DONE push moved the gated main from its commit (EPS, defect (e))
            out[k] = 'ENTERED IN PLACE OF ITS EARLIER EDITION, ITS COMMIT THE MAIN A DONE PUSH MOVED FROM'
    return out


def done_main(cap):
    """the mains read back in the capture's DONE blocks"""
    return [m.group(1) for blk in cap.split('push_gated: capture on -> ')[1:] if 'push_gated: DONE' in blk
            for m in [re.search(r'main read back at the remote: ([0-9a-f]{40})', blk)] if m]


def head_title(b):
    for l in b.decode('utf-8', errors='replace').split(NL)[:20]:
        if l.startswith('# '):
            return l[2:].strip()
    return 'NO HEAD TITLE READ'


def inside(gated):
    """[(title, file, bytes, sha256)] for each paper inside the gated repository at its remote main: part 2's five in its order, then the others"""
    ref = gated['remote'] or 'HEAD'
    tree = [x for x in gated['tree'] if x.endswith('.md') and not x.split('/')[-1].startswith('MAP_') and x.split('/')[-1] not in ('README.md', 'GATE.md')]
    out, used = [], set()
    for k in ORDER:
        hit = [x for x in tree if x.split('/')[-1] == BASE[k]]
        if not hit and k in NOGATE:
            # ### b849: a paper of (5)(b) was not entered; its predecessor stands inside, printed in its place and named so
            prev = [x for x in tree if x.split('/')[-1] == EARLIER[k]]
            if len(prev) == 1:
                b = subprocess.run(['git', '-C', K.GATED_DIR, 'show', '%s:%s' % (ref, prev[0])], capture_output=True).stdout
                used.add(prev[0])
                out.append((TITLES[k] + ' (its predecessor, this act`s edition not entered by (5)(b))', prev[0], len(b), hashlib.sha256(b).hexdigest()))
                continue
        if len(hit) != 1:
            out.append((TITLES[k], BASE[k], None, None))
            continue
        b = subprocess.run(['git', '-C', K.GATED_DIR, 'show', '%s:%s' % (ref, hit[0])], capture_output=True).stdout
        used.add(hit[0])
        out.append((TITLES[k], hit[0], len(b), hashlib.sha256(b).hexdigest()))
    for x in tree:
        if x in used:
            continue
        b = subprocess.run(['git', '-C', K.GATED_DIR, 'show', '%s:%s' % (ref, x)], capture_output=True).stdout
        out.append((head_title(b) + ' (not of part 2)', x, len(b), hashlib.sha256(b).hexdigest()))
    return out


def gfile(gated, name):
    ref = gated['remote'] or 'HEAD'
    hit = [x for x in gated['tree'] if x.split('/')[-1] == name]
    if len(hit) != 1:
        return 'NOT FOUND ONCE'
    b = subprocess.run(['git', '-C', K.GATED_DIR, 'show', '%s:%s' % (ref, hit[0])], capture_output=True).stdout
    return '%d bytes, sha256 %s' % (len(b), hashlib.sha256(b).hexdigest()[:16])


def typed_root_answer():
    """the author's typed answer after the root's call was declined (data/b849_author_answers.txt, by `record answers`): (answer, its
    transcript time) of the last message after the root's CALL block that is not the harness's interrupt line; (None, None) where none"""
    L = lines_of('b849_author_answers.txt')
    at = [i for i, l in enumerate(L) if l.startswith('### PROMPT') and ('(%s)' % ROOT_HEADER) in l]
    if not at:
        return None, None
    msgs = [re.match(r'^### THE AUTHOR`S MESSAGE \(transcript line (\d+)\), verbatim: (.*)$', l) for l in L[at[-1]:]]
    msgs = [m for m in msgs if m and not m.group(2).startswith('[Request interrupted')]
    if not msgs:
        return None, None
    n, text = int(msgs[-1].group(1)), msgs[-1].group(2).strip()
    tline = ''
    with io.open(C.transcripts()[0], encoding='utf-8', errors='replace') as fh:
        for i, raw in enumerate(fh, 1):
            if i == n:
                tline = raw
                break
    m = re.search(r'"timestamp":\s*"(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?Z)"', tline)
    return text, (m.group(1) if m else None)


def foot0(name):
    return C.foot(name) if os.path.isfile(os.path.join(D, name)) else 'NOT WRITTEN: data/%s' % name


def jl0(name, default):
    p = os.path.join(D, name)
    return json.load(io.open(p, encoding='utf-8')) if os.path.isfile(p) else default


def at_h(h):
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(C.ts(OPENING).timestamp() + h * 3600.0))


def closing(mode):
    """b849's page, written at step zero on the carried helpers: each figure read from the bank it names; a bank not yet written NOT WRITTEN."""
    now = C.utc()
    backs, gated = C.read_backs()
    W0, A = C.waits()
    W, seen = [], set()
    for w in W0:   # ### b848's defect (q): a question's wait counted once, not once for each copy of its prompt
        key = (w['header'], w['ask'])
        if key in seen:
            continue
        seen.add(key)
        W.append(w)
    for w in W:
        if w['header'] == ROOT_HEADER and not w['answer']:
            ta, tt = typed_root_answer()
            if ta and tt:
                w['answer'], w['end'], w['wait'] = '%s (typed after the call was declined)' % ta, tt, C.secs(w['ask'], tt)
    price = jl0('b849_price.json', {})
    CEIL_H = float(price.get('ceiling_taken_h', 4.0))
    CLOSE_BY_H = float(price.get('begin_close_h', CEIL_H))
    GATE_BY_H = float(price.get('last_gate_begin_h', 2.0))
    sc = foot0(SCANS + '.txt')
    ev = tagged(('b849_events.txt',), r'^    \((\d+)\) ')
    df = tagged(('b849_defects.txt',), r'^    \(([a-z]+)\) ')
    steps = C.jl('b849_steps.json')['rows']
    first = lambda ph: [r['at'] for r in steps if r.get('phase') == ph]
    sz = first('step zero')
    stepzero_end = sz[-1] if sz else OPENING
    c1 = first('component 1')
    c2 = first('component 2')
    c4 = first('component 6')   # ### b849 component 6: the close is this act's component 6 (the ferry's COMPONENT 6), not b848's component 4
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    rw = rootw[-1] if rootw else None
    rans = rw['answer'] if rw else None
    qw = [w for w in W if w['header'] != ROOT_HEADER]
    root_wait = (rw['wait'] or 0.0) if rw else 0.0
    q_wait = sum((w['wait'] or 0.0) for w in qw)
    bad_rows = [(b['repo'], c[:8], s) for b in backs for c, s in b['rows'] if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    bad_g = [(c[:8], s) for c, s in gated['rows'] if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    gi = gate_items()
    gb = gate_begun()
    en = entered()
    ins = inside(gated)
    begun = c4[0] if c4 else now
    eds = jl0('b849_editions.json', {}).get('papers', [])
    equal = sum(1 for p in eds if p.get('comp_sha') and p.get('comp_sha') == p.get('want_sha'))
    returned = sum(1 for p in eds if str(p.get('returned')) not in ('[]', 'None', ''))
    keys_foot = foot_with('b849_editions.txt', 'IN 12 PAPERS') if os.path.isfile(os.path.join(D, 'b849_editions.txt')) else 'NOT WRITTEN: data/b849_editions.txt'
    ed_foot = foot_with('b849_editions.txt', 'EDITIONS WRITTEN') if os.path.isfile(os.path.join(D, 'b849_editions.txt')) else 'NOT WRITTEN: data/b849_editions.txt'
    mw = re.search(r'EDITIONS WRITTEN (\d+) OF 12', ed_foot)
    written = int(mw.group(1)) if mw else 0
    mask_foot = foot_with('b849_hook_mask_control.txt', 'THE TWO CONTROLS')
    mask_ok = 'AS WANTED' in mask_foot and 'NOT AS WANTED' not in mask_foot
    n_items = sum(v or 0 for v, _l in gi.values())
    with_items = [k for k in ORDER if gi[k][0]]
    carried = len(ORDER) - len(en)
    not_begun = [k for k in ORDER if not gb.get(k) and k not in NOGATE]   # ### b849: a paper of (5)(b) is carried by (5)(b), not by (3)(c)
    nogate = [k for k in ORDER if k in NOGATE and not gb.get(k)]
    repin_foot = foot0('b849_repin.txt')
    repin_same = bool(re.search(r'DISPOSITIONS (\d+): SAME \1,', repin_foot))
    builder_foot = foot0('b849_builder_check.txt')
    builder_zero = bool(re.search(r'EDITIONS REFUSED 0\b', builder_foot))
    rs = foot_with('b849_reader_scan.txt', 'TABLE D HITS') if os.path.isfile(os.path.join(D, 'b849_reader_scan.txt')) else 'NOT WRITTEN: data/b849_reader_scan.txt'   # ### b849: the scan run once at this act, its bank b849_reader_scan.txt (:91)
    mr = re.search(r'TABLE D HITS (\d+)', rs)
    rs_hits = int(mr.group(1)) if mr else None
    cells = foot_with('b849_sentences.txt', 'READINGS') if os.path.isfile(os.path.join(D, 'b849_sentences.txt')) else 'NOT WRITTEN: data/b849_sentences.txt'
    m_c = re.search(r'READINGS (\d+)[^;]* ; THE KEYS THAT REMOVE \d+, DIFFERS \d+ ; SAME (\d+) ; DIFFERS (\d+) \(at \(i\).*?\) ; NOT APPLICABLE (\d+)', cells)   # ### b849 component 2: set from the bank's foot when it landed (relay 469e3d9a), the step-zero needle reading it 0 times (scratch needles849.py) ; b849 step zero: the form the seat`s scratch for (5)(d) writes, its parts (i) and (ii), as tools/b849_ledgerlines.py reads it (scratch setledger848.py)
    c_read, c_same, c_diff, c_vac = (int(m_c.group(1)), int(m_c.group(2)), int(m_c.group(3)), int(m_c.group(4))) if m_c else (None, None, None, None)
    search_foot = foot0('b849_search.txt')
    gloss = foot0('b849_glossary.txt')   # ### b849: the comparison of (5)(e), its needle read against the bank when written at component 2
    # ### b849 step zero: no entry is written at this act ((R459)(2)(gg)); the needle reads the papers and the names standing twice, set again
    # ### from the bank`s own foot when it lands at component 2 (b842's defect (k))
    m_g = re.search(r'\(5\)\(e\): PAPERS (\d+) ; EDITIONS \d+ ; STANDING \d+ ; TWICE (\d+)()', gloss)
    g_n, g_twice = (int(x) for x in m_g.groups()[:2]) if m_g else (None, None)
    rec_foot = ' ; '.join(foot_with('b849_records.txt', nd) for nd in ('(4)(a) THE KERNELS', '(4)(b) THE PAPERS', '(4)(c) THE MONOGRAPH')) if os.path.isfile(os.path.join(D, 'b849_records.txt')) else 'NOT WRITTEN: data/b849_records.txt'
    rel_foot = foot0('b849_relations.txt') if os.path.isfile(os.path.join(D, 'b849_relations.txt')) else 'NOT WRITTEN: data/b849_relations.txt'
    chk_foot = foot0('b849_checks.txt') if os.path.isfile(os.path.join(D, 'b849_checks.txt')) else 'NOT WRITTEN: data/b849_checks.txt'
    rip_foot = foot0('b849_rows_in_prints.txt') if os.path.isfile(os.path.join(D, 'b849_rows_in_prints.txt')) else 'NOT WRITTEN: data/b849_rows_in_prints.txt'
    sixteen = [('data/b849_records.txt', rec_foot), ('data/b849_relations.txt', rel_foot), ('data/b849_checks.txt', chk_foot), ('data/b849_rows_in_prints.txt', rip_foot)]
    not_read16 = [b for b, f in sixteen if f.startswith('NOT WRITTEN')]
    r17 = re.sub(r'\d+\.\d{5,}', lambda m: '%.4f' % float(m.group(0)), foot0('b849_residue_product.txt'))   # ### b849: the verdict of (17), its last line, figures ROUNDED to four places (component 6: cut, it read 1.0347 against the 1.0348 of FINDINGS and [L1])
    p18_foot = foot0('b849_axiom_prints.txt')   # ### b849: the four prints of (18); its needle read against the bank when written
    # ### b849 component 6: the line of FINDINGS of (9) was appended by the seat's scratch to FINDINGS.md with no relay bank of its own (PLACE-papers
    # ### 04f6da3b); it is read here at the papers' HEAD, the lines naming (R459) counted, and its opening words printed
    _fl = subprocess.run(['git', '-C', K.PP, 'show', 'HEAD:FINDINGS.md'], capture_output=True).stdout.decode('utf-8', 'replace').split(NL)
    _fr = [i for i, l in enumerate(_fl, 1) if l.startswith('**b849, (R459)(17):')]
    fnd_foot = ('ENTERED, FINDINGS.md :%d at the papers` HEAD (PLACE-papers 04f6da3b), the one line naming (R459) (%d found), its head: %s' % (
        _fr[0], len(_fr), _fl[_fr[0] - 1][:len('**b849, (R459)(17): the average of the arithmetic channel at a product, registered as block [M] and run, HOLDS.**')])
        if len(_fr) == 1 else 'NOT FOUND ONCE at the papers` HEAD: %d lines' % len(_fr))
    lo = jl0('b849_ledgerlines.json', {})
    eo = jl0('b849_errata.json', {})
    run_h = C.hours(OPENING, now) - root_wait / 3600.0 - q_wait / 3600.0
    close_h = C.hours(OPENING, begun) - sum((w['wait'] or 0.0) for w in W if w['ask'] and C.ts(w['ask']) <= C.ts(begun)) / 3600.0
    close_kept = close_h <= CLOSE_BY_H
    last_gate = max(x for x in gb.values() if x) if any(gb.values()) else None
    recommended = ('the author`s read of this act`s banks and of the editions whole, and after it a ruling written from what the author answers '
                   'and notes, the act that opens the records as drafts among those it may be, where the gates print no item, the verdict of (17) is '
                   'printed, each check of (R434)(6) reads clean or reads a hit the author can weigh in the read, and the table of (16)(d) reads no name '
                   'as not found ; a short act for what this act carries, an item of a gate, a DIFFERS of the checks, a print of (18) not made or a name '
                   'not found in a banked print, under its own ruling, where one stands ((R459)(14))')   # ### b849: set from (14) at step zero, b848`s defect (c)
    if rw and rw['end'] and rans:
        root_d, root_line = 'NOT USED: the root answered at %s' % rw['end'][11:], '"%s"' % rans
    else:
        root_d, root_line = 'USED: the root not answered at this page', 'NOT READY at this page: the recommended option by (11), %s' % recommended
    over_d = ('%s: the last gate begun at %s (hour %.2f) against hour %.2f ; papers not begun by that hour, carried by (3)(c): %s ; the close begun at %s, hour %.2f with the waits apart, %s hour %.2f' % (
        'USED' if not_begun else 'NOT USED', last_gate[11:] if last_gate else 'NONE', C.hours(OPENING, last_gate) if last_gate else -1.0, GATE_BY_H,
        ', '.join(not_begun) or 'NONE', begun[11:], close_h, 'before' if close_kept else 'AFTER', CLOSE_BY_H))
    qe_d = ('NOT USED: %s' % ('; '.join('put %s, answered %s' % ((w['ask'] or '')[11:], (w['end'] or 'NOT YET')[11:]) for w in qw)) if qw else 'NOT USED: no question of (6)(e) put')
    fill = {'the root`s answer not ready at the closing': root_d, 'over the ceiling': over_d, 'a stop of any kind': STOPS,
            'a doubt the composer cannot carry': DOUBTS, 'the answer of (6)(e) not come': qe_d}
    defaults = [(a, b, c if c is not None else fill[a]) for a, b, c in DEFAULTS]
    pp_commits = [x for x in C.gout(K.PP, 'log', '--format=%h', '%s..HEAD' % K.PRE_PP).split() if x]
    clauses = (
        ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay 1f21a5d9): amendment row 1 ; no mirror built at this act'),
        ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b849-preroot in the relay and the papers, push-b849-safe in the gated clone, each moved forward, nothing deleted'),
        ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R459)`s words, the W list banked from them'),
        ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers and makers in the scratch folder'),
        ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push, in each capture ; a record close takes no lock'),
        ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal'),
        ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED'),
        ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED: read by the one-call tool at each commit, none set'),
        ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers %s, each pushed and read back' % (', '.join(reversed(pp_commits)) or 'NONE')),
        ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', CHAIN_READS),
        ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay 1f21a5d9), straight after the opening row'),
        ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d)'),
        ('(R399)(2)(s)', 'THE CHAIN READ FIRST', 'as (R397)(2)(m)'),
        ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: each paper in its predecessor`s place'),
        ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: no pushed commit rewritten'),
        ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: each question composed and banked before it was put (data/b849_put_<n>.json)'),
        ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS', 'KEPT at each tool run'),
        ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'as (R397)(2)(m)'),
        ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: the gates` masks ; this page screened for the figures'),
        ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged'),
        ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', STOPS),
        ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R459)(2)(gh)'),
        ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted'),
        ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: whole at %s, before component 1' % stepzero_end[11:]),
        ('(R459)(2)(gg)', 'THE TOOLS OF b848', 'USED: each under this act`s name by the standing carry, committed before its run ; the close, ledger-lines and ERRATA tools set and run dry at step zero ; the records tool and its table of the rows beside the prints carried by (16)(a)'),
        ('(R459)(2)(gh)', 'THE PARTS BY (2)(af)', 'USED: the editions with the checks, the search, each gate read and each entry, the lines of (9) and each bank of (16), each banked with its step row and the relay pushed and read back before the next part ; each gate read a part of its own'),   # ### b849: set at the close by the Edit tool
        ('(R459)(2)(gi)', 'THE REPEATS RESTATED ; THE ROOT BEFORE THE PAGE', 'USED: the root`s question put through the composer before this page ; each summary with the call that followed it as (R397)(2)(m) prints, printed at each part`s close'),
        ('(R459)(3)(f)', 'THE HOOK, ITS TWO CONTROLS', 'USED at step zero: %s (data/b849_hook_mask_control.txt)' % ('AS WANTED' if mask_ok else 'NOT AS WANTED')),
    )
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R459)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b849_close.py closing)' % (ACT, now), '',
         '### The ruling (R459), seven files: the ruling with its ferry and its texts, 96,426 bytes, sha256 bde9f3b6e4fc562f (data/b849_ferry.txt ; its texts data/b849_texts.txt) ; '
         'in the dating of 2026-12-23, the act`s date: the keys of part 2, 24,153 bytes, d8f09993dfefa19e (data/b849_keys.txt) ; part 3 for HOLDS, 5,053 bytes, 02e244a955ec4868 (data/b849_keys_residue_holds.txt) ; '
         'part 3 for DOES NOT HOLD, 3,505 bytes, 06af9a6ad0ae66ee (data/b849_keys_residue_other.txt) ; the dating of 2026-12-22 of each (823801dabb60effb, d10bd23d581c37ee, e0a93cae155bb936) not banked.',
         '### The opening row relay 069067eb at %s ; the ceiling %.2f h by (3)(b), to %s, the root`s wait and the wait of (6)(e) apart ; the last gate begun by hour %.2f, %s ; the close priced to begin by hour %.2f, %s.' % (
             OPENING, CEIL_H, at_h(CEIL_H)[11:], GATE_BY_H, at_h(GATE_BY_H)[11:], CLOSE_BY_H, at_h(CLOSE_BY_H)[11:]),
         '### this page at %s, hour %.2f of the clock, %.2f with the waits set apart ; PAUSED 0.00.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS: step zero whole at %s (hour %.2f) ; component 1 begun by %s ; the editions committed by %s ; the gates begun %s to %s ; the close begun at %s (hour %.2f, the waits apart), %s.' % (
             stepzero_end[11:], C.hours(OPENING, stepzero_end), c1[-1][11:] if c1 else 'NONE', c2[0][11:] if c2 else 'NONE',
             min(x for x in gb.values() if x)[11:] if any(gb.values()) else 'NONE', last_gate[11:] if last_gate else 'NONE', begun[11:], close_h, 'KEPT' if close_kept else 'PASSED'),
         '### THE WAITS, EACH COUNTED ONCE AND SET APART: %s' % (' ; '.join('%s asked %s, answered %s, %s' % (w['header'], (w['ask'] or 'NOT ASKED')[11:], (w['end'] or 'NONE')[11:],
                                                                                    '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-') for w in W) or 'NONE'), '',
         '## (1) b848 AT ITS WEIGHT AND THE CORRIGENDUM (data/b849_corrigendum.txt)', '  ' + foot0('b849_corrigendum.txt'), '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE LEFTOVERS OF b848 BY (1): as data/b849_corrigendum.txt prints them, each TAKEN or NOT THERE']
    G += ['  THE RUN OF (17), ITS CONTROLS, ITS ROWS AND ITS VERDICT (data/b849_registration_residue_product.txt ; data/b849_residue_product.txt): ' + r17,
          '  THE KEYS OF PARTS 2 AND 3 IN 12 PAPERS, PART 2`S 46 (30 OF GROUP F, 4 OF GROUP G, 12 OF VERSION) IN ELEVEN AND THE FILE OF PART 3 THE VERDICT NAMES, EIGHT PAPERS STANDING WITH NO KEY: ' + keys_foot,
          '  THE COMPOSITIONS AGAINST THEIR DIGESTS, AND THE EDITIONS:']
    for p in eds:
        disp = 'WRITTEN' if p.get('comp_sha') == p.get('want_sha') else 'NOT WRITTEN: ' + str(p.get('verdict'))
        G.append('    %-66s keys %3s ; composition %s, part 2 %s ; %s' % (p['edition'].split('/')[-1], p.get('keys'), str(p.get('comp_sha'))[:16], str(p.get('want_sha'))[:16], disp))
    G += ['    ' + ed_foot,
          '  THE SYNTHETIC ROWS OF (2)(gg) AND THE SCAN`S TWO CONTROLS: as data/b849_editions.txt and each gate bank`s line 3 print them',
          '  THE HOOK`S TWO CONTROLS ((3)(f)): ' + mask_foot,
          '  THE RE-PIN READER OF (5)(a): ' + repin_foot,
          '  THE BUILDER`S CHECK OF (5)(b): ' + builder_foot,
          '  THE READER`S SCAN OF (5)(c), table D and table E: ' + rs + ' ; the contribution statement NOT LAST in each of the twenty (each gate bank)',
          '  THE CHECK OF (5)(d), each cell, sentence and row a key of groups F, G and Q wrote set beside what carries it, the five parts of (R457)(5)(d) (data/b849_sentences.txt): ' + cells,
          '  THE GLOSSARY COMPARISON OF (5)(e), the names of the twenty Glossaries with the article folded, its planted pair, no entry written at this act (data/b849_glossary.txt): ' + gloss,
          '  THE SEARCH OF (7) (data/b849_search.txt): ' + search_foot,
          '  THE GATES, EACH WITH ITS ITEMS (data/b849_gate_read_<key>.txt, the line THE ITEMS):']
    for i, k in enumerate(ORDER, 1):
        n, ln = gi.get(k)
        if k in nogate:
            G.append('    gate %2d, %s, in the place of %s: NO GATE, by (5)(a) or (5)(b) ; NOT ENTERED, its predecessor standing inside' % (i, TITLES[k], EARLIER[k]))
            continue
        G.append('    gate %2d, %s, in the place of %s, begun %s: ITEMS %s%s%s' % (i, TITLES[k], EARLIER[k], (gb[k] or 'NOT BEGUN')[11:] if gb[k] else 'NOT BEGUN',
                                                                         'UNREAD' if n is None else n, (' (:%d)' % ln) if ln else '',
                                                                         ' (after the amendment, data/b849_gate_read_%s_amend.txt)' % k if lines_of('b849_gate_read_%s_amend.txt' % k) else ''))
    if not ORDER:
        G.append('    NO GATE TOOL YET: tools/b849_gate.py is carried at component 3')
    G += ['    THE PLACES PRINTED BESIDE THE ITEMS FOR THE NAVIGATOR, NO ITEM BY (6)(b), %d:' % len(GATE_NOTES)] + ['      ' + x for x in GATE_NOTES]
    G += ['  THE ENTRIES WITHOUT A QUESTION ((6)(d)), %d: %s' % (sum(1 for k in ORDER if k in en and gi[k][0] == 0), ' ; '.join(TITLES[k] for k in ORDER if k in en and gi[k][0] == 0) or 'NONE'),
          '  THE QUESTION OF (6)(e) AND ITS ANSWER WITH ITS WAIT, COUNTED ONCE: %s ; entered on the answer: %s' % (
              ' ; '.join('"%s", asked %s, answered %s, %.2f h' % (w['answer'], (w['ask'] or '')[11:], (w['end'] or '')[11:], (w['wait'] or 0) / 3600.0) for w in qw) or 'NONE PUT',
              ' ; '.join(TITLES[k] for k in ORDER if k in en and gi[k][0]) or 'NONE'),
          '  THE PAPERS ENTERED: %d of 12 ; CARRIED %d ; the gated repository at %s, private' % (len(en), carried, (gated['remote'] or 'UNREAD')[:8]),
          '  THE TWO MAPS ((6)(g)): REBUILT WHOLE at the last entry: MAP_OF_LEAN.md %s ; MAP_BETWEEN_PAPERS.md %s' % (gfile(gated, 'MAP_OF_LEAN.md'), gfile(gated, 'MAP_BETWEEN_PAPERS.md')),
          '  THIS ACT`S LEDGER LINE [L1] ((9)): %s' % ('ENTERED, OPEN_TRAILS.md :%d' % lo['rows'][0]['ot_line'] if lo.get('rows') else 'NOT ENTERED: ' + foot0('b849_ledgerlines.txt')),
          '  ITS DATED LINES OF ERRATA ((9)): %s ; no entry filed' % ('ENTERED %d, ERRATA.md :%d TO :%d' % (len(eo['rows']), eo['rows'][0]['er_line'], eo['rows'][-1]['er_line']) if eo.get('rows') else 'NOT ENTERED: ' + foot0('b849_errata.txt')),
          '  THE REGISTRY ROWS ((9)): ' + foot0('b849_registry.txt'),
          '  ITS LINE OF FINDINGS ((9)): ' + fnd_foot,
          '  THE FOUR PRINTS OF (18), each by its outcome and its route (data/b849_axiom_prints.txt): ' + p18_foot,
          '  THE BANKS OF (16), each by its foot:'] + ['    %s: %s' % (b, f[:400]) for b, f in sixteen] + [
          '  THE CORRIGENDUM LINES (ka) TO (kg): ENTERED in data/b849_corrigendum.txt, as (1) above',
          '  THE ENTRIES OF [W]: banked at data/b849_author_words.txt before any clause resting on one ; none struck',
          '  THE LIST OF (3)(d): data/b849_writes_after_lock.txt, banked at step zero',
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    G += ['  %-14s %-52s %s' % c for c in clauses]
    G += ['', '## THE DEFAULTS OF (11), EACH AS USED'] + ['  %-44s -> %-44s %s' % d for d in defaults]
    G += ['', '## WHAT (12) NAMES AS NOT TAKEN UP, EACH BY ONE LINE'] + ['  ' + x for x in NOT_TAKEN]
    G += ['', '## THE READ-BACKS (each commit of the act against its remote`s main)']
    for b in backs:
        G.append('  %s: remote main %s ; commits %d ; at or under the remote %d' % (
            b['repo'], (b['remote'] or 'UNREAD')[:8], len(b['rows']), sum(1 for _c, s in b['rows'] if s not in ('NOT AT THE REMOTE', 'UNREAD'))))
    G.append('  the gated repository: remote main %s ; the act`s commits after %s: %d, at or under the remote %d' % (
        (gated['remote'] or 'UNREAD')[:8], GATED_AT, len(gated['rows']), sum(1 for _c, s in gated['rows'] if s in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN'))))
    G += ['  the scans: ' + sc, '', '## THE EVENTS AND DEFECTS',
          '  events %d (data/b849_events.txt) ; defects %d (data/b849_defects.txt), lettered %s' % (len(ev), len(df), ', '.join(df) or 'NONE'),
          '  the misses: data/b849_misses.txt', '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- %d of 12 compositions equal to their part`s digests, keys returned %d' % ('HOLDS' if equal == 12 and returned == 0 else 'DOES NOT HOLD', equal, returned),
          '  (N2) %s -- the gates printed %d item(s) in %d paper(s) (%s, the amendments of (6)(b) counted), no more than four wanted ; gates read %d of 12, at no gate by (5)(a) or (5)(b): %s' % ('HOLDS' if n_items <= 4 and len(ORDER) == 12 and not not_begun and not nogate else 'DOES NOT HOLD', n_items, len(with_items), ', '.join('%s %d' % (k, gi[k][0]) for k in with_items) or 'NONE', len(ORDER) - len(not_begun) - len(nogate), ', '.join(nogate) or 'NONE'),
          '  (N3) %s -- the re-pin reader SAME at every disposition: %s ; the builder`s check refused no row: %s' % ('HOLDS' if repin_same and builder_zero else 'DOES NOT HOLD', repin_same, builder_zero),
          '  (N4) %s -- the check of (5)(d) readings %s, SAME %s, NOT APPLICABLE %s, DIFFERS %s (wanted no DIFFERS at part (iii) for the seven keys that write near where the Hypothesis stands) ; the reader`s scan hits %s, the four of table D that (5)(c) names wanted and no other' % (
              'HOLDS' if c_diff == 0 and rs_hits == 4 else 'DOES NOT HOLD', c_read, c_same, c_vac, c_diff, rs_hits),   # ### b849: the needle of m_c set from the bank`s own foot at component 2
          '  (N5) %s -- the three controls of [M] and the verdict (data/b849_residue_product.txt): %s' % ('HOLDS' if 'THE REGISTERED READING HOLDS' in r17 else 'DOES NOT HOLD', r17[:300]),
          '  (N6) %s -- the three names of the Alpöge paper`s rows T9 and T10 on propext, Classical.choice and Quot.sound or fewer, where printed (data/b849_axiom_prints.txt): %s' % ('READ AT THE BANK`S FOOT', p18_foot[:300]),
          '  (N7) %s -- each of the twenty files inside EQUAL to its copy of record after the entries, and the table of (16)(d) reading no name of group F`s rows as not found: %s ; %s' % ('READ AT THE BANKS` FEET', chk_foot[:300], rip_foot[:300]),
          '  (N8) %s -- after each summary the chain read and the restatement the next two calls: as (R397)(2)(m) above prints' % ('HOLDS' if 'defect' not in CHAIN_READS else 'DOES NOT HOLD'),
          '  THE OTHER READS OF THE CLOSE, no expectation: papers carried by (3)(c): %s ; tables of (16) NOT READ: %s ; commits not at their remote: %s ; gated: %s ; the scans (no folder of the host and no address in a bank): %s' % (
              ', '.join(not_begun) or 'NONE', ', '.join(not_read16) or 'NONE', ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', ', '.join('%s %s' % x for x in bad_g) or 'NONE', sc[:160]), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE'] + ['  ' + x for x in LEFT]
    G += ['  the items, each by its line: %s' % (' ; '.join('%s, data/b849_gate_read_%s.txt :%d' % (TITLES[k], k, gi[k][1]) for k in with_items) or 'NONE')]
    G += ['  the papers carried by (3)(c), each with its edition written and unaltered and its predecessor standing inside: %s' % (' ; '.join(TITLES[k] for k in not_begun) or 'NONE')]
    G += ['  the papers carried by (5)(b), to the navigator, each with its edition written and unaltered in the papers` repository and its predecessor standing inside: %s' % (
        ' ; '.join('%s, its row refused by the builder`s check or read otherwise by the re-pin reader (data/b849_builder_check.txt ; data/b849_repin.txt)' % TITLES[k] for k in nogate) or 'NONE')]
    G += ['', '## THE TWENTY PAPERS INSIDE AFTER THE ACT, each at this act`s edition, read at the gated repository`s remote main %s ((10)) ; papers %d' % ((gated['remote'] or 'UNREAD')[:8], len(ins))]
    for t_, f, n, h in ins:
        G.append('  %-80s %s ; %s bytes ; sha256 %s' % (t_, f.split('/')[-1], n if n is not None else 'NOT FOUND ONCE', h or '-'))
    G += ['', '## THE ROOT ((14))', '  recommended: %s' % recommended, '  the root`s answer: %s' % root_line, '  the act root: ' + act_root(), '',
          '### ### **b849 CLOSED AS A RECORD CLOSE: THE RUN OF (17) %s ; EDITIONS %d OF 12 AT THEIR PARTS` DIGESTS ; RE-PIN SAME %s ; CHECK (5)(b) REFUSED 0 %s ; '
          'THE READER`S SCAN HITS %s ; (5)(d) DIFFERS %s OF %s ; (5)(e) TWICE %s ; ITEMS %d ; ENTERED %d OF 12, CARRIED %d ; TABLES OF (16) NOT READ %d ; QUESTIONS BUT THE ROOT`S %d ; THE PAGE AT HOUR %.2f OF %.2f WITH THE WAITS APART.**' % (
              'DOES NOT HOLD' if 'DOES NOT HOLD' in r17 else ('HOLDS' if 'THE REGISTERED READING HOLDS' in r17 else 'NOT RUN'), written, repin_same, builder_zero, rs_hits, c_diff, c_read, g_twice, n_items, len(en), carried, len(not_read16), len(qw), run_h, CEIL_H)]
    text = NL.join(G) + NL
    k, h, p = C.id_kinds(text)
    if k or h or p or C.path_forms(text) or C.ZERO_RX.search(text):
        sys.exit('### THE PAGE WOULD CARRY AN IDENTIFIER KIND, A HOST FORM, THE PROFILE NAME, A PROFILE PATH OR A ZERO`S FIGURE -- NOTHING WRITTEN')
    if re.search(r'\d+\.\d{5,}', text):
        sys.exit('### THE PAGE WOULD CARRY A FIGURE OF FIVE OR MORE PLACES -- NOTHING WRITTEN')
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
