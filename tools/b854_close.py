# -*- coding: utf-8 -*-
"""tools/b854_close.py -- b854, (R464)(2): THE RECORD CLOSE, AND THE COUNT OF (10).
b854's own: carried from tools/b853_close.py by the standing carry (data/b854_carry_close.txt) and set at step zero by scratch
setclose854.py, before component 1, as (R464)(2)(gv) orders: the constants to b854's opening row (relay 89dc5ba5, 23:16:58Z), the gated
repository's main at the act's start (0401bae1) and its price table (data/b854_price.json, read at run time for the ceiling, the close's hour
and the last gate's hour); the texts of (11) and (12) as (R464) gives them; closing() on the carried helpers, each figure read from its bank:
13 papers by the 38 keys of part 2, groups C and V, seven papers standing with no key, no source entered and no statement set, the checks of
(5), the search of (7), the gates (no default, (3)(c)), the entries, the check of (5)(d) over the keys of group C, the dated lines of ERRATA
of (9), the banks of (16) and this act's ledger line; no run, no print and no line of FINDINGS at this act; the waits of the root and of
(6)(e) each counted once and set apart from the ceiling ((3)(a)); the expectations N1 to N7 of (R464), each read on its own and none joined
to another, (N2) at most three items and (N4) at most two DIFFERS as (R464) words them. A bank not yet written is read as NOT WRITTEN, so
that the dry run runs at step zero and prints each line the page will hold. The needles of banks not yet written (the editions' foot, the
sentences by part, the search's foot, the re-pin reader's foot, the banks of (16)) are read against their banks when written ((R464)(2)(gv),
b842's defect (k), b844's defect (h)) and set there by the Edit tool, each committed before its run. The scans() route is b835's unchanged;
b790's close (tools/b790_close.py) read as a module for its helpers and scan arms.

  python -X utf8 -u tools/b854_close.py scans dry|bank
  python -X utf8 -u tools/b854_close.py closing dry|write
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
import b854_worklist as K   # noqa: E402
try:
    import b854_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
except ImportError:             # ### b854 step zero: the keys tool is carried at step zero; were it absent, its identifiers are read from b853's
    import b853_keys as KT      # noqa: E402
try:
    import b854_gate as GT      # noqa: E402  (ORDER, EDITIONS, EARLIER, TITLES: the twenty papers and their editions)
except (ImportError, OSError):  # ### b854 step zero: the gate tool stands carried but reads data/b854_editions.json at import, written at component 1; before it, no paper is read and each line says so (b844 defects (b))
    GT = None
import b790_close as C      # noqa: E402

ACT = 'b854'
NL = '\n'
OPENING = '2026-12-25T23:16:58Z'        # ### b854: the opening row, step 1 (relay 89dc5ba5)
KEYS_AT = EDITION_AT = ERRATA_AT = None   # ### b854: read from the step rows at run time
SCANS = 'b854_close_scans'
CLOSING = 'b854_closing.txt'
HOOK_BANK = 'data/b854_hook_refusals.txt'
GATED_AT = '0401bae1'   # ### b854: the gated repository's main at the act's start (read at step zero)
ROOT_HEADER = 'Next act'
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.PP = K.PP
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b854_relay_push-b854-preroot_push_out.txt'
PP_CAP = 'b854_PLACE-papers_push-b854-preroot_push_out.txt'
SAFE_CAP = 'b854_Leveled-Foundations-Safe_push-b854-safe_push_out.txt'
C.push_captures = lambda: re.findall(CAP_RX, C.rd(RELAY_CAP)) if os.path.isfile(os.path.join(D, RELAY_CAP)) else []   # ### b854: no push before step zero's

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
        pth = os.path.join(D, 'b854_gate_read_%s.txt' % k)
        if not os.path.isfile(pth) and k in globals().get('NOGATE', ()):
            out.append('%s: NO GATE, by (5)(a) or (5)(b) (data/b854_builder_check.txt ; data/b854_repin.txt)' % k)
            continue
        if not os.path.isfile(pth):
            out.append('%s: NO GATE READ YET' % k)
            continue
        L = io.open(pth, encoding='utf-8').read().split('\n')
        # ### b854, (R464)(2)(gv): the needle set from the form this act's gate reads write ("## BESIDE THE ITEMS, for the navigator: ...",
        # ### its text on that line and the lines "##   " after it), read against the thirteen banks before its commit
        at = [i for i, l in enumerate(L) if l.startswith('## BESIDE THE ITEMS')]
        if not at:
            out.append('%s: NO LINE PRINTED BESIDE THE ITEMS READ' % k)
            continue
        txt = [L[at[0]].split(': ', 1)[1] if ': ' in L[at[0]] else L[at[0]][3:]]
        for i in range(at[0] + 1, len(L)):
            if not L[i].startswith('##   '):
                break
            txt.append(L[i][5:].strip())
        out.append('%s (data/b854_gate_read_%s.txt :%d) %s' % (k, k, at[0] + 1, ' '.join(txt).strip()[:420]))
    return out


GATE_NOTES = tuple(gate_notes())
NOT_TAKEN = (
    'Any record at Zenodo, its page, its metadata or its files ; any kernel or tag of this programme`s own, and any print beyond the reads of (16)(d) ; any build of a module or call of a toolchain ((12), (15)).',
    'FOR THE AUTHOR`S READ OF THE EDITIONS WHOLE, before the deposit, by the author`s word of 21 December 21:36Z ([W25]): the thirteen editions this act writes, which the navigator gives the author as composed, and the seven that stand ; the author read the twenty whole before this act ([W32]), and what the author notes at a further read is the author`s to order ((12)).',
    'LEFT WITH ITS REASON AT THIS ACT: a row of the Alpöge paper`s table of statements with no Lean statement that calls the seven conditions at the control a written argument from compiled statements, and a row of The Pair {2, 3} that says the same of a statement of another paper, each read at its line and not in its section ; Closure 1 of the monograph, which is the closure for the places and says so ; the row of Exhaustive Enumeration as a Mathematical Method that names the kernel SIDE-window, a kernel the navigator has not read ; the third clause of Theorem 3 of the research paper on Poisson Exhaustion, on zeta beside L(s, chi), which the navigator did not examine and no key writes ; two sentences of the Alpöge paper that say a comparison is this laboratory`s or this paper`s reading of another author`s statements, and the sentences of Paths to the Critical Line that say a reading is written and not compiled, each of which the navigator read and told the author it stands ; counts in the monograph outside the catalogue`s passages, which the lens did not read ; three lines that name a paper outside the deposit, two of A Place to Stand and one of The Pair {2, 3} ; the two items of b845 that (R456)(1) names as standing ; the sentence of The Residue and of Paths to the Critical Line on the reading of the conjunction, which stands by (R456)(4)(c)(iii) ((12)).',
    'LEFT WITH THEIR REASON, as (R453)(12) left them and no key here takes them: the titles of the criterion paper and of Paths to the Critical Line written with capitals where another paper cites them ; row A1 of Paths to the Critical Line ; the companion Index Arity at the Critical Line names in its body and not in its References ; the citations with no reference line (Connes and Consani ; Johansson 2015 and Voros 2004 ; the line of Epstein 1903) ; four reference lines of Balance and Positivity ; the order of the reference lists of The Residue and of six names in A Place to Stand, the year of one line and the place of another in The Pair {2, 3} ; Lean names in brackets in The Control (§6) and Paths to the Critical Line ; the title of the monograph`s Chapter 28 ; the words "this collection" in five papers ; the words "The √ mechanism" and the sentence of The Exclusion Argument on the seventh instruction ; the dated lines of the Alpöge paper`s comparison ; the two thirds in the kernel by route 2 ; the line of A Place to Stand on the modular group itself ; the inputs of the order at OPEN_TRAILS :18885 ((12)).',
    'TAKEN AT THIS ACT: the instructions said in their conjunction at nine places, the paragraph of the centre in four papers, and nine statements of fact ([W34], (4)(c)) ((12)).',
    'NAMED BY THE NAVIGATOR AS NOT DONE FOR THIS ACT, each for the ruling after or for the author`s word: the readers` remarks below each reader`s ten ; in A Place to Stand, the order of its Account in Brief ; the length of the opening paragraphs of The Instructions and of The Silence of Foundations ; the Chinese texts beside the three epigraphs in Legge`s translation, which wait on a printed Legge ; the lines of Hilbert at the head of The Silence of Foundations set against a printed page ; a PDF made from each paper`s file beside it at deposit, a matter of the last-editions act ; the conditions of the seven instructions set side by side across the papers ; the sentence of A Place to Stand on the formula read place by place set against Balance and Positivity ; A Place to Stand`s Parts II to VI read whole for forward pointers and repeats ; in The Silence of Foundations, the grades of its cases told apart in its summary ; and the texts of the public pages, the record pages at Zenodo, the kernels` README files and the account`s front page, which the navigator words for the author`s read ([W33]) ((12)).',
    'OF THE READERS` LEADING REMARKS, LEFT WITH THEIR REASON, each read by the navigator at its line: the words discerns, the other verdict and different verdicts, which stand, being the word the Glossaries of the criterion paper and of Paths to the Critical Line define ; in The Level Curves, that no term of the completion holds the real part up, which is its Theorem 5 ; in Which Structure Confines the Zeros?, the observation across the instances tested, which its own sentence scopes ; in the Alpöge paper, that Section 2 is the one place where a statement of the archive enters a statement of ours ; in A Place to Stand, the sentence that a nonnegative sequence gives nonnegative Li coefficients, which waits on a read of its row`s statement in SIDE-li-map ; the sentences of A Place to Stand and of Balance and Positivity that balance places no zero, which are those papers` own point ((12)).',
)
LEFT = (
    'FOR THE NAVIGATOR`S SEAT, BEFORE THE RECORD PAGES: each item a gate of this act prints, each DIFFERS of (5)(d) and of (5)(e), each line of (7) printed and each hit of the reader`s scan ; the closing of b841 and of this act read whole ; the amendment of the navigator`s written derivation of 19 December at its third step, by (R451)`s corrigendum (id) ; several whole reads of the gated set made apart and compared, before the text of the record pages (the author`s word of 16 December 20:16Z) ((12)).',
    'FOR A LEAN ACT AFTER THE DEPOSIT, each the author`s to order: Parsing Invariance compiled, as a statement about groupings of a list of conditions ; the compiled conjunction of The Residue stated again with the theorem on the range in the place of its assumed middle ; the two thirds by route 1 ; the determination tried at the control`s theta function ; a proof of Hecke`s theorem in the kernel ; the open order on the transformation stage (OPEN_TRAILS :20617), whose trigger the author accepted as met on 19 December ((12)).',
    'FOR THE NEXT ACT THAT EDITS TOOLS: the two readings of the reference compare that are the tool`s own ((R446)(12)), with its matcher for a surname with an initial ; the mask of the gate that matched a word of a heading of A Place to Stand at b833 ; the axioms print that ran with error lines at b841 (its event (27)), set beside b793`s runs of that kernel ((12)).',
    'FOR THE WORK AFTER THIS DEPOSIT, filed by the author as phase 1.6 and later ([W29]): a registered search for a coupled system that would refute the Silence Principle ; why the average`s remainder after the pole`s share is small at the columns computed, which b849`s run observes and proves nowhere ; whether a function with the properties in T, no Euler product and all its zeros on the line exists without the Hypothesis, which IB-M1 leaves as the paper had it, none known ; a row for lambda_2 > 0 in The Unconditional Surround of xi, whose row H2 gives lambda_1 > 0 and stands ; one table of standings across the corpus and a reading order, which two readers asked for ((12)).',
    'LEFT TO THE ACTS AFTER: the entries of ERRATA owed on the deposited monograph, which follow the author`s read of the editions whole ; the two figures of the Alpöge paper and the diagrams of the monograph, which stand in the papers` repository beside their copies of record and not in the gated repository ; the two generated maps, the author`s to say whether the deposit carries them ; a name the table of (16)(d) reads as not found, for a Lean act or for the words of its row ; the relay`s tree at a tag that reads clean, by the author`s answer of 19 December 20:49Z, cut by the act that deposits and by none before it ; the text of the record pages, after several whole reads of the gated set made apart and compared, of which the panel of 22 December is one ((12)).',
    'TO THE AUTHOR`S WORD: each deposit ([W5]), each record opened as a draft ; the hits of the scan in seven kernels` trees and the kernels with no licence file at their tags ; the two matters b853`s seat printed with NO ANSWER ((12)). To later Lean acts and to the next act that edits tools: what the closings of b841 to b853 leave to each, as they say there.',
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
CHAIN_READS = ('the boundaries of the act (tools/standing/chain.py read), each with the calls that followed it, read from the session file`s '
               'assistant rows by scratch after853.py (rows counted from 1; the replayed request rows set aside): '
               ':7256 (23:28:11Z) the chain read the first call (:7304), then a Glob (:7321), a read of b853`s restatement scratch (:7324) and a Write '
               'of this act`s (:7336) before the restatement`s reads (:7338), defect (c) ; '
               ':8096 (00:05:46Z) the chain read the first call (:8176), the restatement`s reads the next (:8192, :8197), HELD ; '
               ':9555 (01:02:42Z) the chain read the first call (:9667), the restatement`s reads the next (:9684, :9689), HELD ; '
               ':11450 (02:41:02Z) the chain read the first call (:11610), the restatement`s reads the next (:11626, :11631), HELD ; '
               ':12818 (04:03:53Z) the chain read the first call (:12969), the restatement`s reads the next (:12985, :12990), HELD ; '
               'five summaries, the chain read the first call after each, the restatement the second at four of five')   # ### b854: set at each part`s close ((2)(gx)), and at the close by the Edit tool from scratch after853.py
CARRIED3C = ()   # ### b854 step zero, (R464)(3)(c): a gate read has no default; each of the thirteen is made, none carried
NOGATE = ()   # ### b854, (R464)(5)(a), (b): a paper whose row the builder's check refuses or the re-pin reader reads otherwise goes to no gate; set where one does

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
    L = ['%s -- (R464)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b854_close.py scans)' % (ACT, C.utc()), '',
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
        L = lines_of('b854_gate_read_%s.txt' % k)
        m = [(i + 1, re.match(r'^## THE ITEMS: (\d+)', l)) for i, l in enumerate(L)]
        m = [(i, x) for i, x in m if x]
        out[k] = (int(m[-1][1].group(1)), m[-1][0]) if m else (None, None)
        # ### b854: an amendment bank of (6)(b) beside the read gives the items after it, the read banked standing (INV, RES)
        A = lines_of('b854_gate_read_%s_amend.txt' % k)
        a = [(i + 1, re.match(r'^## THE ITEMS AFTER THE AMENDMENT: (\d+) \(the read banked printed (\d+)\)', l)) for i, l in enumerate(A)]
        a = [(i, x) for i, x in a if x]
        if len(a) == 1 and out[k][0] == int(a[0][1].group(2)):
            out[k] = (int(a[0][1].group(1)), out[k][1])
    return out


def gate_begun():
    """{key: the stamp of the gate's check} from the first line of data/b854_gate_<key>.txt"""
    out = {}
    for k in ORDER:
        L = lines_of('b854_gate_%s.txt' % k)
        m = re.search(r' at (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ), by ', L[0]) if L else None
        out[k] = m.group(1) if m else None
    return out


def entered():
    """{key: verdict} from the entry bank's verdict lines. b828's mend, carried: a key whose read-back route ran before its push (b828 defect
    (b)) is read as entered where its commit in data/b854_safe.json is the main the gated push capture read back once (its DONE block)."""
    out = {}
    for l in lines_of('b854_safe.txt'):
        m = re.match(r'^### ### \*\*([A-Z]+) (ENTERED IN PLACE OF ITS EARLIER EDITION|ADDED),', l)
        if m:
            out[m.group(1)] = m.group(2)
    sp = os.path.join(D, 'b854_safe.json')
    sj = json.load(io.open(sp, encoding='utf-8')) if os.path.isfile(sp) else {}
    cap = C.rd(SAFE_CAP) if os.path.isfile(os.path.join(D, SAFE_CAP)) else ''
    for k in ORDER:
        sha_ = (((sj.get('entries') or {}).get(k) or {}).get('commit') or {}).get('sha')
        if k not in out and sha_ and cap.count('push_gated: main read back at the remote: %s' % sha_) == 1 and sha_ in done_main(cap):
            out[k] = 'ENTERED IN PLACE OF ITS EARLIER EDITION, ITS MAIN READ BACK BY THE PUSH CAPTURE'
        elif k not in out and sha_ and any(re.search(r'\b%s\.\.[0-9a-f]{7}\s+push-b854-safe -> main' % sha_[:7], blk)
                                           for blk in cap.split('push_gated: capture on -> ')[1:] if 'push_gated: DONE' in blk):
            # ### b854's mend: its own read-back met an empty remote; a DONE push moved the gated main from its commit (EPS, defect (e))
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
    """[(title, file, bytes, sha256)] for each paper inside the gated repository at its remote main: part 2's thirteen in its order, then the others"""
    ref = gated['remote'] or 'HEAD'
    tree = [x for x in gated['tree'] if x.endswith('.md') and not x.split('/')[-1].startswith('MAP_') and x.split('/')[-1] not in ('README.md', 'GATE.md')]
    out, used = [], set()
    for k in ORDER:
        hit = [x for x in tree if x.split('/')[-1] == BASE[k]]
        if not hit and (k in NOGATE or k in CARRIED3C):
            # ### b854: a paper of (5)(b), or one carried by (3)(c), was not entered; its predecessor stands inside, printed in its place and named so
            prev = [x for x in tree if x.split('/')[-1] == EARLIER[k]]
            if len(prev) == 1:
                b = subprocess.run(['git', '-C', K.GATED_DIR, 'show', '%s:%s' % (ref, prev[0])], capture_output=True).stdout
                used.add(prev[0])
                out.append((TITLES[k] + ' (its predecessor, this act`s edition not entered by %s)' % ('(5)(b)' if k in NOGATE else '(3)(c)'), prev[0], len(b), hashlib.sha256(b).hexdigest()))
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
    """the author's typed answer after the root's call was declined (data/b854_author_answers.txt, by `record answers`): (answer, its
    transcript time) of the last message after the root's CALL block that is not the harness's interrupt line; (None, None) where none"""
    L = lines_of('b854_author_answers.txt')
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
    """b854's page, written at step zero on the carried helpers: each figure read from the bank it names; a bank not yet written NOT WRITTEN."""
    now = C.utc()
    backs, gated = C.read_backs()
    W0, A = C.waits()
    W, seen = [], set()
    for w in W0:   # ### b853's defect (q): a question's wait counted once, not once for each copy of its prompt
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
    price = jl0('b854_price.json', {})
    CEIL_H = float(price.get('ceiling_taken_h', 4.0))
    CLOSE_BY_H = float(price.get('begin_close_h', CEIL_H))
    GATE_BY_H = float(price.get('last_gate_begin_h', 2.0))
    sc = foot0(SCANS + '.txt')
    ev = tagged(('b854_events.txt',), r'^    \((\d+)\) ')
    df = tagged(('b854_defects.txt',), r'^    \(([a-z]+)\) ')
    steps = C.jl('b854_steps.json')['rows']
    first = lambda ph: [r['at'] for r in steps if r.get('phase') == ph]
    sz = first('step zero')
    stepzero_end = sz[-1] if sz else OPENING
    c1 = first('component 1')
    c2 = first('component 2')
    c4 = first('component 6')   # ### b854 component 6: the close is this act's component 6 (the ferry's COMPONENT 6), not b853's component 4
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
    eds = jl0('b854_editions.json', {}).get('papers', [])
    equal = sum(1 for p in eds if p.get('comp_sha') and p.get('comp_sha') == p.get('want_sha'))
    returned = sum(1 for p in eds if str(p.get('returned')) not in ('[]', 'None', ''))
    keys_foot = foot_with('b854_editions.txt', 'IN 13 PAPERS') if os.path.isfile(os.path.join(D, 'b854_editions.txt')) else 'NOT WRITTEN: data/b854_editions.txt'
    ed_foot = foot_with('b854_editions.txt', 'EDITIONS WRITTEN') if os.path.isfile(os.path.join(D, 'b854_editions.txt')) else 'NOT WRITTEN: data/b854_editions.txt'
    mw = re.search(r'EDITIONS WRITTEN (\d+) OF 13', ed_foot)
    written = int(mw.group(1)) if mw else 0
    mask_foot = foot_with('b854_hook_mask_control.txt', 'THE TWO CONTROLS')
    mask_ok = 'AS WANTED' in mask_foot and 'NOT AS WANTED' not in mask_foot
    n_items = sum(v or 0 for v, _l in gi.values())
    with_items = [k for k in ORDER if gi[k][0]]
    carried = len(ORDER) - len(en)
    not_begun = [k for k in ORDER if not gb.get(k) and k not in NOGATE]   # ### b854: a paper of (5)(b) is carried by (5)(b), not by (3)(c)
    nogate = [k for k in ORDER if k in NOGATE and not gb.get(k)]
    repin_foot = foot0('b854_repin.txt')
    m_rp = re.search(r'DISPOSITIONS (\d+): SAME (\d+), MOVED (\d+), STATEMENT DIFFERS (\d+), GONE (\d+), UNREAD (\d+)', repin_foot)   # ### b854 step zero, (N3)
    repin_same = ('%s OF %s, GONE %s' % (m_rp.group(2), m_rp.group(1), m_rp.group(5))) if m_rp else 'NOT READ'   # ### b854 step zero: (R464)(N3), every row SAME and none GONE
    repin_n3 = bool(m_rp) and m_rp.group(1) == m_rp.group(2) and m_rp.group(3) == '0' and m_rp.group(4) == '0' and m_rp.group(5) == '0' and m_rp.group(6) == '0'
    builder_foot = foot0('b854_builder_check.txt')
    builder_zero = bool(re.search(r'EDITIONS REFUSED 0\b', builder_foot))
    rs = foot_with('b854_reader_scan.txt', 'TABLE D HITS') if os.path.isfile(os.path.join(D, 'b854_reader_scan.txt')) else 'NOT WRITTEN: data/b854_reader_scan.txt'   # ### b854: the scan run once at this act, its bank b854_reader_scan.txt (:91)
    mr = re.search(r'TABLE D HITS (\d+)', rs)
    rs_hits = int(mr.group(1)) if mr else None
    cells = foot_with('b854_sentences.txt', 'READINGS') if os.path.isfile(os.path.join(D, 'b854_sentences.txt')) else 'NOT WRITTEN: data/b854_sentences.txt'
    m_c = re.search(r'READINGS (\d+)[^;]* ; THE KEYS THAT REMOVE \d+, DIFFERS (\d+) ; SAME (\d+) ; DIFFERS (\d+) \(at \(i\).*?\) ; NOT APPLICABLE (\d+)', cells)   # ### b854 component 2: set from the bank's foot when it landed (relay 469e3d9a), the step-zero needle reading it 0 times (scratch needles849.py) ; b854 step zero: the form the seat`s scratch for (5)(d) writes, its parts (i) and (ii), as tools/b854_ledgerlines.py reads it (scratch setledger848.py)
    c_read, c_rdiff, c_same, c_diff, c_vac = (int(m_c.group(1)), int(m_c.group(2)), int(m_c.group(3)), int(m_c.group(4)), int(m_c.group(5))) if m_c else (None, None, None, None, None)   # ### b854 step zero, (N4): the DIFFERS of the keys that remove counted beside
    search_foot = foot0('b854_search.txt')
    m_s7 = re.search(r'; ITEMS (\d+)', search_foot)   # ### b854 step zero, (N7): the foot the seat's search scratch writes, read against the bank when written
    gloss = foot0('b854_glossary.txt')   # ### b854: the comparison of (5)(e), its needle read against the bank when written at component 2
    # ### b854 step zero: no entry is written at this act ((R464)(2)(gp)); the needle reads the papers and the names standing twice, set again
    # ### from the bank`s own foot when it lands at component 2 (b842's defect (k))
    m_g = re.search(r'\(5\)\(e\): PAPERS (\d+) ; EDITIONS \d+ ; STANDING \d+ ; TWICE (\d+)()', gloss)
    g_n, g_twice = (int(x) for x in m_g.groups()[:2]) if m_g else (None, None)
    rec_foot = ' ; '.join(foot_with('b854_records.txt', nd) for nd in ('(4)(a) THE KERNELS', '(4)(b) THE PAPERS', '(4)(c) THE MONOGRAPH')) if os.path.isfile(os.path.join(D, 'b854_records.txt')) else 'NOT WRITTEN: data/b854_records.txt'
    rel_foot = foot0('b854_relations.txt') if os.path.isfile(os.path.join(D, 'b854_relations.txt')) else 'NOT WRITTEN: data/b854_relations.txt'
    chk_foot = foot0('b854_checks.txt') if os.path.isfile(os.path.join(D, 'b854_checks.txt')) else 'NOT WRITTEN: data/b854_checks.txt'
    rip_foot = foot0('b854_rows_in_prints.txt') if os.path.isfile(os.path.join(D, 'b854_rows_in_prints.txt')) else 'NOT WRITTEN: data/b854_rows_in_prints.txt'
    sixteen = [('data/b854_records.txt', rec_foot), ('data/b854_relations.txt', rel_foot), ('data/b854_checks.txt', chk_foot), ('data/b854_rows_in_prints.txt', rip_foot)]
    not_read16 = [b for b, f in sixteen if f.startswith('NOT WRITTEN')]
    lo = jl0('b854_ledgerlines.json', {})
    eo = jl0('b854_errata.json', {})
    run_h = C.hours(OPENING, now) - root_wait / 3600.0 - q_wait / 3600.0
    close_h = C.hours(OPENING, begun) - sum((w['wait'] or 0.0) for w in W if w['ask'] and C.ts(w['ask']) <= C.ts(begun)) / 3600.0
    close_kept = close_h <= CLOSE_BY_H
    last_gate = max(x for x in gb.values() if x) if any(gb.values()) else None
    recommended = ('the author`s read of this act`s banks and of the editions whole, and after it a ruling written from what the author answers '
                   'and notes, the act that opens the records as drafts among those it may be, where the gates print no item, each check of (R434)(6) '
                   'reads clean or reads a hit the author can weigh in the read, and the table of (16)(d) reads no name as not found ; a short act for '
                   'what this act carries, an item of a gate, a DIFFERS of the checks or a name not found in a banked print, under its own ruling, '
                   'where one stands ((R464)(14))')   # ### b854: set from (14) at step zero, b853`s defect (c)
    if rw and rw['end'] and rans:
        root_d, root_line = 'NOT USED: the root answered at %s' % rw['end'][11:], '"%s"' % rans
    else:
        root_d, root_line = 'USED: the root not answered at this page', 'NOT READY at this page: the recommended option by (11), %s' % recommended
    over_d = ('%s: the last gate begun at %s (hour %.2f) against hour %.2f, no default, each gate made ((3)(c)) ; papers whose gate was not begun: %s ; the close begun at %s, hour %.2f with the waits apart, %s hour %.2f' % (
        'USED' if not_begun else 'NOT USED', last_gate[11:] if last_gate else 'NONE', C.hours(OPENING, last_gate) if last_gate else -1.0, GATE_BY_H,
        ', '.join(not_begun) or 'NONE', begun[11:], close_h, 'before' if close_kept else 'AFTER', CLOSE_BY_H))
    qe_d = ('NOT USED: %s' % ('; '.join('put %s, answered %s' % ((w['ask'] or '')[11:], (w['end'] or 'NOT YET')[11:]) for w in qw)) if qw else 'NOT USED: no question of (6)(e) put')
    fill = {'the root`s answer not ready at the closing': root_d, 'over the ceiling': over_d, 'a stop of any kind': STOPS,
            'a doubt the composer cannot carry': DOUBTS, 'the answer of (6)(e) not come': qe_d}
    defaults = [(a, b, c if c is not None else fill[a]) for a, b, c in DEFAULTS]
    pp_commits = [x for x in C.gout(K.PP, 'log', '--format=%h', '%s..HEAD' % K.PRE_PP).split() if x]
    clauses = (
        ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay 55519aba): amendment row 1 ; no mirror built at this act'),
        ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b854-preroot in the relay and the papers, push-b854-safe in the gated clone, each moved forward, nothing deleted'),
        ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R464)`s words, the W list banked from them'),
        ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers and makers in the scratch folder'),
        ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push, in each capture ; a record close takes no lock'),
        ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal'),
        ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED'),
        ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED: read by the one-call tool at each commit, none set'),
        ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers %s, each pushed and read back' % (', '.join(reversed(pp_commits)) or 'NONE')),
        ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', CHAIN_READS),
        ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay 55519aba), straight after the opening row'),
        ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d)'),
        ('(R399)(2)(s)', 'THE CHAIN READ FIRST', 'as (R397)(2)(m)'),
        ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: each paper in its predecessor`s place'),
        ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: no pushed commit rewritten'),
        ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: each question composed and banked before it was put (data/b854_put_<n>.json)'),
        ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS', 'KEPT at each tool run'),
        ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'as (R397)(2)(m)'),
        ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: the gates` masks ; this page screened for the figures'),
        ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged'),
        ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', STOPS),
        ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R464)(2)(gw)'),
        ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted'),
        ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: whole at %s, before component 1' % stepzero_end[11:]),
        ('(R464)(2)(gv)', 'THE TOOLS OF b853', 'USED: each under this act`s name by the standing carry, committed before its run ; the close, ledger-lines and ERRATA tools set and run dry at step zero ; the records tool and its table of the rows beside the prints carried by (16)(a)'),
        ('(R464)(2)(gw)', 'THE PARTS BY (2)(af)', 'USED: the editions with the checks, the search, each gate read and each entry, the lines of (9) and each bank of (16), each banked with its step row and the relay pushed and read back before the next part ; each gate read a part of its own'),   # ### b854: set at the close by the Edit tool
        ('(R464)(2)(gx)', 'THE REPEATS RESTATED ; THE ROOT BEFORE THE PAGE', 'USED: the root`s question put through the composer before this page ; each summary with the call that followed it as (R397)(2)(m) prints, printed at each part`s close'),
        ('(R464)(3)(f)', 'THE HOOK, ITS TWO CONTROLS', 'USED at step zero: %s (data/b854_hook_mask_control.txt)' % ('AS WANTED' if mask_ok else 'NOT AS WANTED')),
    )
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R464)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b854_close.py closing)' % (ACT, now), '',
         '### The ruling (R464), three files: the ruling with its ferry and its texts, 81,311 bytes, sha256 359991c7d17fed6f (data/b854_ferry.txt ; its texts data/b854_texts.txt) ; '
         'in the dating of 2026-12-25, the act`s date: the keys of part 2, 17,246 bytes, 002d79b0c982bb1e (data/b854_keys.txt) ; the dating of 2026-12-26 (9e0854021b0e5250) not banked.',
         '### The opening row relay 89dc5ba5 at %s ; the ceiling %.2f h by (3)(b), to %s, the root`s wait and the wait of (6)(e) apart ; the last gate begun by hour %.2f, %s ; the close priced to begin by hour %.2f, %s.' % (
             OPENING, CEIL_H, at_h(CEIL_H)[11:], GATE_BY_H, at_h(GATE_BY_H)[11:], CLOSE_BY_H, at_h(CLOSE_BY_H)[11:]),
         '### this page at %s, hour %.2f of the clock, %.2f with the waits set apart ; PAUSED 0.00.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS: step zero whole at %s (hour %.2f) ; component 1 begun by %s ; the editions committed by %s ; the gates begun %s to %s ; the close begun at %s (hour %.2f, the waits apart), %s.' % (
             stepzero_end[11:], C.hours(OPENING, stepzero_end), c1[-1][11:] if c1 else 'NONE', c2[0][11:] if c2 else 'NONE',
             min(x for x in gb.values() if x)[11:] if any(gb.values()) else 'NONE', last_gate[11:] if last_gate else 'NONE', begun[11:], close_h, 'KEPT' if close_kept else 'PASSED'),
         '### THE WAITS, EACH COUNTED ONCE AND SET APART: %s' % (' ; '.join('%s asked %s, answered %s, %s' % (w['header'], (w['ask'] or 'NOT ASKED')[11:], (w['end'] or 'NONE')[11:],
                                                                                    '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-') for w in W) or 'NONE'), '',
         '## (1) b853 AT ITS WEIGHT AND THE CORRIGENDUM (data/b854_corrigendum.txt)', '  ' + foot0('b854_corrigendum.txt'), '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE LEFTOVERS OF b853 BY (1): as data/b854_corrigendum.txt prints them, each TAKEN or NOT THERE']
    G += ['  THE 38 KEYS OF PART 2 IN 13 PAPERS, 24 OF GROUP C AND 14 OF VERSION, SEVEN PAPERS STANDING WITH NO KEY: ' + keys_foot,
          '  THE COMPOSITIONS AGAINST THEIR DIGESTS, AND THE EDITIONS:']
    for p in eds:
        disp = 'WRITTEN' if p.get('comp_sha') == p.get('want_sha') else 'NOT WRITTEN: ' + str(p.get('verdict'))
        G.append('    %-66s keys %3s ; composition %s, part 2 %s ; %s' % (p['edition'].split('/')[-1], p.get('keys'), str(p.get('comp_sha'))[:16], str(p.get('want_sha'))[:16], disp))
    G += ['    ' + ed_foot,
          '  THE SYNTHETIC ROWS OF (2)(gv) AND THE SCAN`S TWO CONTROLS: as data/b854_editions.txt and each gate bank`s line 3 print them',
          '  THE HOOK`S TWO CONTROLS ((3)(f)): ' + mask_foot,
          '  THE RE-PIN READER OF (5)(a): ' + repin_foot,
          '  THE BUILDER`S CHECK OF (5)(b): ' + builder_foot,
          '  THE READER`S SCAN OF (5)(c), table D and table E: ' + rs + ' ; the contribution statement NOT LAST in each of the twenty (each gate bank)',
          '  THE CHECK OF (5)(d), each sentence and cell a key of group C wrote set beside what carries it, the five parts of (R457)(5)(d) (data/b854_sentences.txt): ' + cells,
          '  THE GLOSSARY COMPARISON OF (5)(e), the names of the twenty Glossaries with the article folded, its planted pair, each key that writes in a Glossary read after the key (data/b854_glossary.txt): ' + gloss,
          '  THE SEARCH OF (7) (data/b854_search.txt): ' + search_foot,
          '  THE GATES, EACH WITH ITS ITEMS (data/b854_gate_read_<key>.txt, the line THE ITEMS):']
    for i, k in enumerate(ORDER, 1):
        n, ln = gi.get(k)
        if k in nogate:
            G.append('    gate %2d, %s, in the place of %s: NO GATE, by (5)(a) or (5)(b) ; NOT ENTERED, its predecessor standing inside' % (i, TITLES[k], EARLIER[k]))
            continue
        if k in not_begun:
            G.append('    gate %2d, %s, in the place of %s: NOT BEGUN by the hour of the last gate, carried by (3)(c) ; NO GATE READ ; NOT ENTERED, its predecessor standing inside' % (i, TITLES[k], EARLIER[k]))
            continue
        G.append('    gate %2d, %s, in the place of %s, begun %s: ITEMS %s%s%s' % (i, TITLES[k], EARLIER[k], (gb[k] or 'NOT BEGUN')[11:] if gb[k] else 'NOT BEGUN',
                                                                         'UNREAD' if n is None else n, (' (:%d)' % ln) if ln else '',
                                                                         ' (after the amendment, data/b854_gate_read_%s_amend.txt)' % k if lines_of('b854_gate_read_%s_amend.txt' % k) else ''))
    if not ORDER:
        G.append('    NO GATE TOOL YET: tools/b854_gate.py is carried at component 3')
    G += ['    THE PLACES PRINTED BESIDE THE ITEMS FOR THE NAVIGATOR, NO ITEM BY (6)(b), %d:' % len(GATE_NOTES)] + ['      ' + x for x in GATE_NOTES]
    G += ['  THE ENTRIES WITHOUT A QUESTION ((6)(d)), %d: %s' % (sum(1 for k in ORDER if k in en and gi[k][0] == 0), ' ; '.join(TITLES[k] for k in ORDER if k in en and gi[k][0] == 0) or 'NONE'),
          '  THE QUESTION OF (6)(e) AND ITS ANSWER WITH ITS WAIT, COUNTED ONCE: %s ; entered on the answer: %s' % (
              ' ; '.join('"%s", asked %s, answered %s, %.2f h' % (w['answer'], (w['ask'] or '')[11:], (w['end'] or '')[11:], (w['wait'] or 0) / 3600.0) for w in qw) or 'NONE PUT',
              ' ; '.join(TITLES[k] for k in ORDER if k in en and gi[k][0]) or 'NONE'),
          '  THE PAPERS ENTERED: %d of 13 ; CARRIED %d ; the gated repository at %s, private' % (len(en), carried, (gated['remote'] or 'UNREAD')[:8]),
          '  THE TWO MAPS ((6)(g)): REBUILT WHOLE at the last entry: MAP_OF_LEAN.md %s ; MAP_BETWEEN_PAPERS.md %s' % (gfile(gated, 'MAP_OF_LEAN.md'), gfile(gated, 'MAP_BETWEEN_PAPERS.md')),
          '  THIS ACT`S LEDGER LINE [L1] ((9)): %s' % ('ENTERED, OPEN_TRAILS.md :%d' % lo['rows'][0]['ot_line'] if lo.get('rows') else 'NOT ENTERED: ' + foot0('b854_ledgerlines.txt')),
          '  ITS DATED LINES OF ERRATA ((9)): %s ; no entry filed' % ('ENTERED %d, ERRATA.md :%d TO :%d' % (len(eo['rows']), eo['rows'][0]['er_line'], eo['rows'][-1]['er_line']) if eo.get('rows') else 'NOT ENTERED: ' + foot0('b854_errata.txt')),
          '  THE REGISTRY ROWS ((9)): ' + foot0('b854_registry.txt'),
          '  NO LINE OF FINDINGS ((9)): none written at this act',
          '  THE BANKS OF (16), each by its foot:'] + ['    %s: %s' % (b, f[:400]) for b, f in sixteen] + [
          '  THE CORRIGENDUM LINES (li) TO (lo): ENTERED in data/b854_corrigendum.txt, as (1) above',
          '  THE ENTRIES OF [W]: banked at data/b854_author_words.txt before any clause resting on one ; none struck',
          '  THE LIST OF (3)(d): data/b854_writes_after_lock.txt, banked at step zero',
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
          '  events %d (data/b854_events.txt) ; defects %d (data/b854_defects.txt), lettered %s' % (len(ev), len(df), ', '.join(df) or 'NONE'),
          '  the misses: data/b854_misses.txt', '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- %d of 13 compositions equal to part 2`s digests, keys returned %d' % ('HOLDS' if equal == 13 and returned == 0 else 'DOES NOT HOLD', equal, returned),
          '  (N2) %s -- the gates printed %d item(s) in %d paper(s) (%s, the amendments of (6)(b) counted), at most three wanted ; gates read %d of 13, at no gate by (5)(a) or (5)(b): %s' % ('HOLDS' if n_items <= 3 and len(ORDER) == 13 and not not_begun and not nogate else 'DOES NOT HOLD', n_items, len(with_items), ', '.join('%s %d' % (k, gi[k][0]) for k in with_items) or 'NONE', len(ORDER) - len(not_begun) - len(nogate), ', '.join(nogate) or 'NONE'),   # ### b854 step zero: (R464)(N2), "at most three items in the thirteen papers"
          '  (N3) %s -- the re-pin reader: dispositions %s, SAME %s, MOVED %s, STATEMENT DIFFERS %s, GONE %s, UNREAD %s, every row SAME and none GONE wanted ; the builder`s check refused no row: %s' % ('HOLDS' if repin_n3 and builder_zero else ('NOT READ' if not m_rp else 'DOES NOT HOLD'), *(m_rp.groups() if m_rp else ('-',) * 6), builder_zero),   # ### b854 step zero: (R464)(N3), no row GONE
          '  (N4) %s -- the check of (5)(d) prints at most two DIFFERS: readings %s, SAME %s, NOT APPLICABLE %s, DIFFERS %s at the five parts and %s at the keys that remove' % (
              'HOLDS' if c_diff is not None and c_diff + c_rdiff <= 2 else ('NOT READ' if c_diff is None else 'DOES NOT HOLD'), c_read, c_same, c_vac, c_diff, c_rdiff),   # ### b854 step zero: (R464)(N4), "at most two DIFFERS"
          '  THE READER`S SCAN BESIDE IT, no expectation: hits %s, the four of table D that (5)(c) names wanted' % rs_hits,
          '  (N5) %s -- each of the twenty files inside EQUAL to its copy of record after the entries, and the table of (16)(d) reading no name as not found: %s ; %s' % ('READ AT THE BANKS` FEET', (foot_with('b854_checks.txt', '(6)(a): PAPERS') if os.path.isfile(os.path.join(D, 'b854_checks.txt')) else chk_foot)[:300], rip_foot[:300]),
          '  (N6) %s -- after each summary the chain read and the restatement the next two calls: as (R397)(2)(m) above prints' % ('HOLDS' if 'defect' not in CHAIN_READS else 'DOES NOT HOLD'),
          '  (N7) %s -- the search of (7) prints no item: %s' % ('HOLDS' if m_s7 and m_s7.group(1) == '0' else ('NOT READ' if not m_s7 else 'DOES NOT HOLD'), search_foot[:300]),   # ### b854 step zero: the needle set against the search bank when written
          '  THE OTHER READS OF THE CLOSE, no expectation: papers carried by (3)(c): %s ; tables of (16) NOT READ: %s ; commits not at their remote: %s ; gated: %s ; the scans (no folder of the host and no address in a bank): %s' % (
              ', '.join(not_begun) or 'NONE', ', '.join(not_read16) or 'NONE', ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', ', '.join('%s %s' % x for x in bad_g) or 'NONE', sc[:160]), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE'] + ['  ' + x for x in LEFT]
    G += ['  the items, each by its line: %s' % (' ; '.join('%s, data/b854_gate_read_%s.txt :%d' % (TITLES[k], k, gi[k][1]) for k in with_items) or 'NONE')]
    G += ['  the papers carried by (3)(c), each with its edition written and unaltered and its predecessor standing inside: %s' % (' ; '.join(TITLES[k] for k in not_begun) or 'NONE')]
    G += ['  the papers carried by (5)(b), to the navigator, each with its edition written and unaltered in the papers` repository and its predecessor standing inside: %s' % (
        ' ; '.join('%s, its row refused by the builder`s check or read otherwise by the re-pin reader (data/b854_builder_check.txt ; data/b854_repin.txt)' % TITLES[k] for k in nogate) or 'NONE')]
    G += ['', '## THE TWENTY PAPERS INSIDE AFTER THE ACT, each at this act`s edition, read at the gated repository`s remote main %s ((10)) ; papers %d' % ((gated['remote'] or 'UNREAD')[:8], len(ins))]
    for t_, f, n, h in ins:
        G.append('  %-80s %s ; %s bytes ; sha256 %s' % (t_, f.split('/')[-1], n if n is not None else 'NOT FOUND ONCE', h or '-'))
    G += ['', '## THE ROOT ((14))', '  recommended: %s' % recommended, '  the root`s answer: %s' % root_line, '  the act root: ' + act_root(), '',
          '### ### **b854 CLOSED AS A RECORD CLOSE: EDITIONS %d OF 13 AT PART 2`S DIGESTS ; RE-PIN SAME %s ; CHECK (5)(b) REFUSED 0 %s ; '
          'THE READER`S SCAN HITS %s ; (5)(d) DIFFERS %s OF %s ; (5)(e) TWICE %s ; ITEMS %d ; ENTERED %d OF 13, CARRIED %d ; TABLES OF (16) NOT READ %d ; QUESTIONS BUT THE ROOT`S %d ; THE PAGE AT HOUR %.2f OF %.2f WITH THE WAITS APART.**' % (
              written, repin_same, builder_zero, rs_hits, c_diff, c_read, g_twice, n_items, len(en), carried, len(not_read16), len(qw), run_h, CEIL_H)]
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
