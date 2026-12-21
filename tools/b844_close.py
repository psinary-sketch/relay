# -*- coding: utf-8 -*-
"""tools/b844_close.py -- b844, (R454)(2): THE RECORD CLOSE, AND THE COUNT OF (10).
b844's own: carried from tools/b843_close.py by the standing carry (data/b844_carry_close.txt; b843 -> b844, b842 -> b843, R453 -> R454,
R452 -> R453) and set at step zero by scratch setclose844.py, before component 1, as (R454)(2)(fr) orders: the constants to b844's opening row
(relay 4150a4c1, 15:35:19Z), the gated repository's main at the act's start (a4880071) and its price table (data/b844_price.json, read at run
time for the ceiling, the close's hour and the last gate's hour); the texts of (11) and (12) as (R454) gives them; closing() on the carried
helpers, each figure read from its bank: 20 papers by 144 keys, groups D, G and V, no source entered and no statement set, the checks of (5)
with the Glossary comparison of (5)(e), the gates, the entries, this act's ledger line and dated lines of (9); the waits of the root and of
(6)(e) each counted once and set apart from the ceiling ((3)(a)); the expectations N1 to N7 of (R454). A bank not yet written is read as NOT
WRITTEN, so that the dry run runs at step zero and prints each line the page will hold. The needles of banks not yet written (the editions'
foot, the sentences by part, the Glossary comparison's foot) are read against their banks when written ((R454)(2)(fr), b842's defect (h))
and set there by the Edit tool, each committed before its run. The scans() route is b835's unchanged; b790's close (tools/b790_close.py)
read as a module for its helpers and scan arms.

  python -X utf8 -u tools/b844_close.py scans dry|bank
  python -X utf8 -u tools/b844_close.py closing dry|write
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
import b844_worklist as K   # noqa: E402
try:
    import b844_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
except ImportError:             # ### b844 step zero: the keys tool is carried at step zero; were it absent, its identifiers are read from b843's
    import b843_keys as KT      # noqa: E402
try:
    import b844_gate as GT      # noqa: E402  (ORDER, EDITIONS, EARLIER, TITLES: the twenty papers and their editions)
except (ImportError, OSError):  # ### b844 step zero: the gate tool stands carried but reads data/b844_editions.json at import, written at component 1; before it, no paper is read and each line says so (b843 defects (b))
    GT = None
import b790_close as C      # noqa: E402

ACT = 'b844'
NL = '\n'
OPENING = '2026-12-21T15:35:19Z'        # ### b844: the opening row, step 1 (relay 4150a4c1)
KEYS_AT = EDITION_AT = ERRATA_AT = None   # ### b844: read from the step rows at run time
SCANS = 'b844_close_scans'
CLOSING = 'b844_closing.txt'
HOOK_BANK = 'data/b844_hook_refusals.txt'
GATED_AT = 'a4880071'   # ### b844: the gated repository's main at the act's start (read at step zero)
ROOT_HEADER = 'Next act'
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.PP = K.PP
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b844_relay_push-b844-preroot_push_out.txt'
PP_CAP = 'b844_PLACE-papers_push-b844-preroot_push_out.txt'
SAFE_CAP = 'b844_Leveled-Foundations-Safe_push-b844-safe_push_out.txt'
C.push_captures = lambda: re.findall(CAP_RX, C.rd(RELAY_CAP)) if os.path.isfile(os.path.join(D, RELAY_CAP)) else []   # ### b844: no push before step zero's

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
        pth = os.path.join(D, 'b844_gate_read_%s.txt' % k)
        if not os.path.isfile(pth) and k in ('EXCL',):
            out.append('%s: NO GATE, by (5)(b): the builder`s check refused its row E15 (data/b844_builder_check.txt :38)' % k)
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
            out.append('%s (data/b844_gate_read_%s.txt :%d) %s' % (k, k, i + 1, l[5:].strip()[:260]))
    return out


GATE_NOTES = tuple(gate_notes())
NOT_TAKEN = (
    'Any record at Zenodo, its page, its metadata or its files ; any kernel, tag or print of this programme`s own ; any build of a module or call of a toolchain ((12), (15)).',
    'FOR THE FURTHER PAPERS ACT, which the author chose on 21 December 05:06Z ([W24]), its wording to the author ahead: the internal references, each pointer read against the place it points to ; the history in the tables, the words of earlier editions and earlier tags in Status cells and rows of pins ; the form of a label at the fourteen places the navigator listed ; of the wording file on the remnants, the items of exactness each needing its lines read again, and the row of Paths to the Critical Line for the theorem on the range ; of the file on The Control and the hedges, the closing clauses its part B lists that no key here takes ; of the file on the re-cuts of October, the step on density in the Alpoge paper and one sentence of The Third Identity Element ; the place b843`s gate printed for a sentence of A Place to Stand that says "covers" without its object ; the four lines of three papers on the control`s functional equation and Euler product, which (7) prints ; each item a gate of this act carries ((12)).',
    'LEFT WITH THEIR REASON, as (R453)(12) left them and no key here takes them: the titles of the criterion paper and of Paths to the Critical Line written with capitals where another paper cites them ; row A1 of Paths to the Critical Line ; the row of The Residue naming the log`s file and no lines ; the companion Index Arity at the Critical Line names in its body and not in its References ; the citations with no reference line (Connes and Consani ; Johansson 2015 and Voros 2004 ; the line of Epstein 1903) ; four reference lines of Balance and Positivity ; the order of the reference lists of The Residue and of six names in A Place to Stand, the year of one line and the place of another in The Pair {2, 3} ; Lean names in brackets in The Control (§6) and Paths to the Critical Line ; one glossary entry of Invariance Barriers ; the title of the monograph`s Chapter 28 ; the words "this collection" in five papers ; the words "The √ mechanism" and the sentence of The Exclusion Argument on the seventh instruction ; the dated lines of the Alpöge paper`s comparison ; the two thirds in the kernel by route 2 ; the line of A Place to Stand on the modular group itself ; the inputs of the order at OPEN_TRAILS :18885 ((12)).',
)
LEFT = (
    'FOR THE NAVIGATOR`S SEAT, BEFORE THE RECORDS: a read of each paper this act changes at the edition it leaves inside, at each place a key wrote and each place that points to one, for what a reader takes from the sentence in its section and result before sentence (the author`s words of 21 December 03:27Z and 04:31Z) ; each item a gate of this act prints, each DIFFERS of (5)(d) and of (5)(e), each line of (7) printed and each hit of the reader`s scan ; the closings of b841, of b843 beyond its count, and of this act read whole ; the amendment of the navigator`s written derivation of 19 December at its third step, by (R451)`s corrigendum (id) ; several whole reads of the gated set made apart and compared, before the text of the record pages (the author`s word of 16 December 20:16Z) ((12)).',
    'FOR A LEAN ACT AFTER THE DEPOSIT, each the author`s to order: Parsing Invariance compiled, as a statement about groupings of a list of conditions ; the compiled conjunction of The Residue stated again with the theorem on the range in the place of its assumed middle ; the two thirds by route 1 ; the determination tried at the control`s theta function ; a proof of Hecke`s theorem in the kernel ; the open order on the transformation stage (OPEN_TRAILS :20617) ((12)).',
    'FOR THE NEXT ACT THAT EDITS TOOLS: the two readings of the reference compare that are the tool`s own ((R446)(12)), with its matcher for a surname with an initial ; the mask of the gate that matched a word of a heading of A Place to Stand at b833 ; the axioms print that ran with error lines at b841 (its event (27)), set beside b793`s runs of that kernel ((12)).',
    'TO THE ACT THAT PREPARES THE RECORDS, by the author`s word alone: the refresh of the deposit`s banks, which describe the editions of 17 December 2026 ; the axioms of the declarations rows X5, C33b and E15 cite, printed where that act prints the others ; the clause on the print of the build at v0.61 in the Status cells of rows pinned to v0.63 ; the entries of ERRATA owed on the deposited monograph ; the two figures of the Alpöge paper and the diagrams of the monograph ; the two generated maps ; the kernel of row I10 and the tag v0.19.0 among the kernels the records list ; the relay`s history standing by the author`s answer of 19 December 20:49Z, option (1) ((12)).',
    'TO THE AUTHOR`S WORD: each deposit ([W5]) ; the hits of b824`s scan in seven kernels` trees and the thirteen kernels with no licence file at their tags ((12)). To later Lean acts and to the next act that edits tools: what the closings of b841, b842 and b843 leave to each, as they say there.',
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
CHAIN_READS = ('the boundary :183806 met before the word ; the boundary :184606 (15:43:48Z), the chain read after reads and a search, LATE (defect (a)) ; '
               'at :185472 (16:19:11Z) the chain read :185546 first, the restatement :185564 next ; at :186186 (16:41:46Z) the chain read :186215 first, '
               'a Glob and a Read for the restatement`s script before it at :186261, no write between (defect (d)) ; at :186940 (17:08:25Z) the chain read '
               ':186970 first, the restatement :187033 next ; at :188181 (18:09:55Z) the chain read :188272 first, the restatement :188287 next ; at :189270 '
               '(19:04:34Z) the chain read :189385 first, the restatement :189402 next ; each read from the session file`s assistant rows, the replayed '
               'request rows set aside (event (33))')   # ### b844: set at the close from the session file (scratch after844.py)
NOGATE = ('EXCL',)   # ### b844, (R454)(5)(b): the builder's check refused row E15 of The Exclusion Argument; it went to no gate and was not entered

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
    L = ['%s -- (R454)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b844_close.py scans)' % (ACT, C.utc()), '',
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
        L = lines_of('b844_gate_read_%s.txt' % k)
        m = [(i + 1, re.match(r'^## THE ITEMS: (\d+)', l)) for i, l in enumerate(L)]
        m = [(i, x) for i, x in m if x]
        out[k] = (int(m[-1][1].group(1)), m[-1][0]) if m else (None, None)
        # ### b844: an amendment bank of (6)(b) beside the read gives the items after it, the read banked standing (INV, RES)
        A = lines_of('b844_gate_read_%s_amend.txt' % k)
        a = [(i + 1, re.match(r'^## THE ITEMS AFTER THE AMENDMENT: (\d+) \(the read banked printed (\d+)\)', l)) for i, l in enumerate(A)]
        a = [(i, x) for i, x in a if x]
        if len(a) == 1 and out[k][0] == int(a[0][1].group(2)):
            out[k] = (int(a[0][1].group(1)), out[k][1])
    return out


def gate_begun():
    """{key: the stamp of the gate's check} from the first line of data/b844_gate_<key>.txt"""
    out = {}
    for k in ORDER:
        L = lines_of('b844_gate_%s.txt' % k)
        m = re.search(r' at (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ), by ', L[0]) if L else None
        out[k] = m.group(1) if m else None
    return out


def entered():
    """{key: verdict} from the entry bank's verdict lines. b828's mend, carried: a key whose read-back route ran before its push (b828 defect
    (b)) is read as entered where its commit in data/b844_safe.json is the main the gated push capture read back once (its DONE block)."""
    out = {}
    for l in lines_of('b844_safe.txt'):
        m = re.match(r'^### ### \*\*([A-Z]+) (ENTERED IN PLACE OF ITS EARLIER EDITION|ADDED),', l)
        if m:
            out[m.group(1)] = m.group(2)
    sp = os.path.join(D, 'b844_safe.json')
    sj = json.load(io.open(sp, encoding='utf-8')) if os.path.isfile(sp) else {}
    cap = C.rd(SAFE_CAP) if os.path.isfile(os.path.join(D, SAFE_CAP)) else ''
    for k in ORDER:
        sha_ = (((sj.get('entries') or {}).get(k) or {}).get('commit') or {}).get('sha')
        if k not in out and sha_ and cap.count('push_gated: main read back at the remote: %s' % sha_) == 1 and sha_ in done_main(cap):
            out[k] = 'ENTERED IN PLACE OF ITS EARLIER EDITION, ITS MAIN READ BACK BY THE PUSH CAPTURE'
        elif k not in out and sha_ and any(re.search(r'\b%s\.\.[0-9a-f]{7}\s+push-b844-safe -> main' % sha_[:7], blk)
                                           for blk in cap.split('push_gated: capture on -> ')[1:] if 'push_gated: DONE' in blk):
            # ### b844's mend: its own read-back met an empty remote; a DONE push moved the gated main from its commit (EPS, defect (e))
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
            # ### b844: a paper of (5)(b) was not entered; its predecessor stands inside, printed in its place and named so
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
    """the author's typed answer after the root's call was declined (data/b844_author_answers.txt, by `record answers`): (answer, its
    transcript time) of the last message after the root's CALL block that is not the harness's interrupt line; (None, None) where none"""
    L = lines_of('b844_author_answers.txt')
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
    """b844's page, written at step zero on the carried helpers: each figure read from the bank it names; a bank not yet written NOT WRITTEN."""
    now = C.utc()
    backs, gated = C.read_backs()
    W0, A = C.waits()
    W, seen = [], set()
    for w in W0:   # ### b843's defect (q): a question's wait counted once, not once for each copy of its prompt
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
    price = jl0('b844_price.json', {})
    CEIL_H = float(price.get('ceiling_taken_h', 4.0))
    CLOSE_BY_H = float(price.get('begin_close_h', CEIL_H))
    GATE_BY_H = float(price.get('last_gate_begin_h', 2.0))
    sc = foot0(SCANS + '.txt')
    ev = tagged(('b844_events.txt',), r'^    \((\d+)\) ')
    df = tagged(('b844_defects.txt',), r'^    \(([a-z]+)\) ')
    steps = C.jl('b844_steps.json')['rows']
    first = lambda ph: [r['at'] for r in steps if r.get('phase') == ph]
    sz = first('step zero')
    stepzero_end = sz[-1] if sz else OPENING
    c1 = first('component 1')
    c2 = first('component 2')
    c4 = first('component 4')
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
    eds = jl0('b844_editions.json', {}).get('papers', [])
    equal = sum(1 for p in eds if p.get('comp_sha') and p.get('comp_sha') == p.get('want_sha'))
    returned = sum(1 for p in eds if str(p.get('returned')) not in ('[]', 'None', ''))
    keys_foot = foot_with('b844_editions.txt', 'KEYS 144 IN 20 PAPERS') if os.path.isfile(os.path.join(D, 'b844_editions.txt')) else 'NOT WRITTEN: data/b844_editions.txt'
    ed_foot = foot_with('b844_editions.txt', 'EDITIONS WRITTEN') if os.path.isfile(os.path.join(D, 'b844_editions.txt')) else 'NOT WRITTEN: data/b844_editions.txt'
    mw = re.search(r'EDITIONS WRITTEN (\d+) OF 20', ed_foot)
    written = int(mw.group(1)) if mw else 0
    mask_foot = foot_with('b844_hook_mask_control.txt', 'THE TWO CONTROLS')
    mask_ok = 'AS WANTED' in mask_foot and 'NOT AS WANTED' not in mask_foot
    n_items = sum(v or 0 for v, _l in gi.values())
    with_items = [k for k in ORDER if gi[k][0]]
    carried = len(ORDER) - len(en)
    not_begun = [k for k in ORDER if not gb.get(k) and k not in NOGATE]   # ### b844: a paper of (5)(b) is carried by (5)(b), not by (3)(c)
    nogate = [k for k in ORDER if k in NOGATE and not gb.get(k)]
    repin_foot = foot0('b844_repin.txt')
    repin_same = bool(re.search(r'DISPOSITIONS (\d+): SAME \1,', repin_foot))
    builder_foot = foot0('b844_builder_check.txt')
    builder_zero = bool(re.search(r'EDITIONS REFUSED 0\b', builder_foot))
    rs = foot_with('b844_reader_scan.txt', 'TABLE D HITS') if os.path.isfile(os.path.join(D, 'b844_reader_scan.txt')) else 'NOT WRITTEN: data/b844_reader_scan.txt'
    mr = re.search(r'TABLE D HITS (\d+)', rs)
    rs_hits = int(mr.group(1)) if mr else None
    cells = foot_with('b844_sentences.txt', 'READINGS') if os.path.isfile(os.path.join(D, 'b844_sentences.txt')) else 'NOT WRITTEN: data/b844_sentences.txt'
    m_c = re.search(r'READINGS (\d+) \([A-Z ]+\) ; SAME (\d+) ; DIFFERS (\d+) \(at .*?\) ; NOT APPLICABLE (\d+)', cells)   # ### b842 defects (k): the foot prints the parts after DIFFERS
    c_read, c_same, c_diff, c_vac = (int(m_c.group(1)), int(m_c.group(2)), int(m_c.group(3)), int(m_c.group(4))) if m_c else (None, None, None, None)
    search_foot = foot0('b844_search.txt')
    gloss = foot0('b844_glossary.txt')   # ### b844: the comparison of (5)(e), its needle read against the bank when written at component 2
    m_g = re.search(r'ENTRIES (\d+) ; SAME (\d+) ; DIFFERS (\d+) ; TWICE (\d+) ; NO USE (\d+)', gloss)
    g_n, g_same, g_diff, g_twice, g_nouse = (int(x) for x in m_g.groups()) if m_g else (None, None, None, None, None)
    lo = jl0('b844_ledgerlines.json', {})
    eo = jl0('b844_errata.json', {})
    run_h = C.hours(OPENING, now) - root_wait / 3600.0 - q_wait / 3600.0
    close_h = C.hours(OPENING, begun) - sum((w['wait'] or 0.0) for w in W if w['ask'] and C.ts(w['ask']) <= C.ts(begun)) / 3600.0
    close_kept = close_h <= CLOSE_BY_H
    last_gate = max(x for x in gb.values() if x) if any(gb.values()) else None
    recommended = ('the further papers act for the internal references and the history, with what this act`s gates carry, its wording '
                   'to the author ahead (the author chose it on 21 December, (R454)(14))')   # ### b844: (14) recommends it in each case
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
        ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay 4aee04e6): amendment row 1 ; no mirror built at this act'),
        ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b844-preroot in the relay and the papers, push-b844-safe in the gated clone, each moved forward, nothing deleted'),
        ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R454)`s words, the W list banked from them'),
        ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers and makers in the scratch folder'),
        ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push, in each capture ; a record close takes no lock'),
        ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal'),
        ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED'),
        ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED: read by the one-call tool at each commit, none set'),
        ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers %s, each pushed and read back' % (', '.join(reversed(pp_commits)) or 'NONE')),
        ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', CHAIN_READS),
        ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay 4aee04e6), straight after the opening row'),
        ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d)'),
        ('(R399)(2)(s)', 'THE CHAIN READ FIRST', 'as (R397)(2)(m)'),
        ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: each paper in its predecessor`s place'),
        ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: no pushed commit rewritten'),
        ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: each question composed and banked before it was put (data/b844_put_<n>.json)'),
        ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS', 'KEPT at each tool run'),
        ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'as (R397)(2)(m)'),
        ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: the gates` masks ; this page screened for the figures'),
        ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged'),
        ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', STOPS),
        ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R454)(2)(fs)'),
        ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted'),
        ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: whole at %s, before component 1' % stepzero_end[11:]),
        ('(R454)(2)(fr)', 'THE TOOLS OF b843', 'USED: each under this act`s name by the standing carry, committed before its run ; the close, ledger-lines and ERRATA tools set and run dry at step zero'),
        ('(R454)(2)(fs)', 'THE PARTS BY (2)(af)', 'USED: the editions with the checks, the search, each gate read and each entry, and the lines of (9), each banked with its step row and the relay pushed before the next'),
        ('(R454)(2)(ft)', 'THE REPEATS RESTATED ; THE ROOT BEFORE THE PAGE', 'USED: the root`s question put through the composer before this page ; each summary with the call that followed it as (R397)(2)(m) prints, printed at each part`s close'),
        ('(R454)(3)(f)', 'THE HOOK, ITS TWO CONTROLS', 'USED at step zero: %s (data/b844_hook_mask_control.txt)' % ('AS WANTED' if mask_ok else 'NOT AS WANTED')),
    )
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R454)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b844_close.py closing)' % (ACT, now), '',
         '### The ruling (R454), three files: the ruling with its ferry and its texts, 87,806 bytes, sha256 1a018cd28631a0a1 (data/b844_ferry.txt ; its texts data/b844_texts.txt) ; '
         'the keys dated 2026-12-21, the act`s date, 101,621 bytes, 3cf08051e965258a (data/b844_keys.txt) ; the dating of 2026-12-22 (4dc2b5e6e072fa21) not banked.',
         '### The opening row relay 4150a4c1 at %s ; the ceiling %.2f h by (3)(b), to %s, the root`s wait and the wait of (6)(e) apart ; the last gate begun by hour %.2f, %s ; the close priced to begin by hour %.2f, %s.' % (
             OPENING, CEIL_H, at_h(CEIL_H)[11:], GATE_BY_H, at_h(GATE_BY_H)[11:], CLOSE_BY_H, at_h(CLOSE_BY_H)[11:]),
         '### this page at %s, hour %.2f of the clock, %.2f with the waits set apart ; PAUSED 0.00.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS: step zero whole at %s (hour %.2f) ; component 1 begun by %s ; the editions committed by %s ; the gates begun %s to %s ; the close begun at %s (hour %.2f, the waits apart), %s.' % (
             stepzero_end[11:], C.hours(OPENING, stepzero_end), c1[-1][11:] if c1 else 'NONE', c2[0][11:] if c2 else 'NONE',
             min(x for x in gb.values() if x)[11:] if any(gb.values()) else 'NONE', last_gate[11:] if last_gate else 'NONE', begun[11:], close_h, 'KEPT' if close_kept else 'PASSED'),
         '### THE WAITS, EACH COUNTED ONCE AND SET APART: %s' % (' ; '.join('%s asked %s, answered %s, %s' % (w['header'], (w['ask'] or 'NOT ASKED')[11:], (w['end'] or 'NONE')[11:],
                                                                                    '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-') for w in W) or 'NONE'), '',
         '## (1) b843 AT ITS WEIGHT AND THE CORRIGENDUM (data/b844_corrigendum.txt)', '  ' + foot0('b844_corrigendum.txt'), '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE LEFTOVERS OF b843 BY (1): as data/b844_corrigendum.txt prints them, each TAKEN or NOT THERE']
    G += ['  THE 144 KEYS OF PART 2 IN 20 PAPERS: ' + keys_foot,
          '  THE COMPOSITIONS AGAINST THEIR DIGESTS, AND THE EDITIONS:']
    for p in eds:
        disp = 'WRITTEN' if p.get('comp_sha') == p.get('want_sha') else 'NOT WRITTEN: ' + str(p.get('verdict'))
        G.append('    %-66s keys %3s ; composition %s, part 2 %s ; %s' % (p['edition'].split('/')[-1], p.get('keys'), str(p.get('comp_sha'))[:16], str(p.get('want_sha'))[:16], disp))
    G += ['    ' + ed_foot,
          '  THE SYNTHETIC ROWS OF (2)(fr) AND THE SCAN`S TWO CONTROLS: as data/b844_editions.txt and each gate bank`s line 3 print them',
          '  THE HOOK`S TWO CONTROLS ((3)(f)): ' + mask_foot,
          '  THE RE-PIN READER OF (5)(a): ' + repin_foot,
          '  THE BUILDER`S CHECK OF (5)(b): ' + builder_foot,
          '  THE READER`S SCAN OF (5)(c), table D and table E: ' + rs + ' ; the contribution statement NOT LAST in each of the twenty (each gate bank)',
          '  THE CHECK OF (5)(d), each sentence of each key with its readings (data/b844_sentences.txt): ' + cells,
          '  THE GLOSSARY COMPARISON OF (5)(e), each of the 43 keys of group G against block [G] (data/b844_glossary.txt): ' + gloss,
          '  THE SEARCH OF (7) (data/b844_search.txt): ' + search_foot,
          '  THE GATES, EACH WITH ITS ITEMS (data/b844_gate_read_<key>.txt, the line THE ITEMS):']
    for i, k in enumerate(ORDER, 1):
        n, ln = gi.get(k)
        if k in nogate:
            G.append('    gate %2d, %s, in the place of %s: NO GATE, by (5)(b), the builder`s check refusing its row E15 ; NOT ENTERED, its predecessor standing inside' % (i, TITLES[k], EARLIER[k]))
            continue
        G.append('    gate %2d, %s, in the place of %s, begun %s: ITEMS %s%s%s' % (i, TITLES[k], EARLIER[k], (gb[k] or 'NOT BEGUN')[11:] if gb[k] else 'NOT BEGUN',
                                                                         'UNREAD' if n is None else n, (' (:%d)' % ln) if ln else '',
                                                                         ' (after the amendment, data/b844_gate_read_%s_amend.txt)' % k if lines_of('b844_gate_read_%s_amend.txt' % k) else ''))
    if not ORDER:
        G.append('    NO GATE TOOL YET: tools/b844_gate.py is carried at component 3')
    G += ['    THE PLACES PRINTED BESIDE THE ITEMS FOR THE NAVIGATOR, NO ITEM BY (6)(b), %d:' % len(GATE_NOTES)] + ['      ' + x for x in GATE_NOTES]
    G += ['  THE ENTRIES WITHOUT A QUESTION ((6)(d)), %d: %s' % (sum(1 for k in ORDER if k in en and gi[k][0] == 0), ' ; '.join(TITLES[k] for k in ORDER if k in en and gi[k][0] == 0) or 'NONE'),
          '  THE QUESTION OF (6)(e) AND ITS ANSWER WITH ITS WAIT, COUNTED ONCE: %s ; entered on the answer: %s' % (
              ' ; '.join('"%s", asked %s, answered %s, %.2f h' % (w['answer'], (w['ask'] or '')[11:], (w['end'] or '')[11:], (w['wait'] or 0) / 3600.0) for w in qw) or 'NONE PUT',
              ' ; '.join(TITLES[k] for k in ORDER if k in en and gi[k][0]) or 'NONE'),
          '  THE PAPERS ENTERED: %d of 20 ; CARRIED %d ; the gated repository at %s, private' % (len(en), carried, (gated['remote'] or 'UNREAD')[:8]),
          '  THE TWO MAPS ((6)(g)): REBUILT WHOLE at the last entry: MAP_OF_LEAN.md %s ; MAP_BETWEEN_PAPERS.md %s' % (gfile(gated, 'MAP_OF_LEAN.md'), gfile(gated, 'MAP_BETWEEN_PAPERS.md')),
          '  THIS ACT`S LEDGER LINE [L1] ((9)): %s' % ('ENTERED, OPEN_TRAILS.md :%d' % lo['rows'][0]['ot_line'] if lo.get('rows') else 'NOT ENTERED: ' + foot0('b844_ledgerlines.txt')),
          '  ITS DATED LINES OF ERRATA ((9)): %s ; no entry filed' % ('ENTERED %d, ERRATA.md :%d TO :%d' % (len(eo['rows']), eo['rows'][0]['er_line'], eo['rows'][-1]['er_line']) if eo.get('rows') else 'NOT ENTERED: ' + foot0('b844_errata.txt')),
          '  THE REGISTRY ROWS ((9)): ' + foot0('b844_registry.txt'),
          '  THE CORRIGENDUM LINES (iu) TO (jb): ENTERED in data/b844_corrigendum.txt, as (1) above',
          '  THE ENTRIES OF [W]: banked at data/b844_author_words.txt before any clause resting on one ; none struck',
          '  THE LIST OF (3)(d): data/b844_writes_after_lock.txt, banked at step zero',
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
          '  events %d (data/b844_events.txt) ; defects %d (data/b844_defects.txt), lettered %s' % (len(ev), len(df), ', '.join(df) or 'NONE'),
          '  the misses: data/b844_misses.txt', '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- %d of 20 compositions equal to part 2`s digests, keys returned %d' % ('HOLDS' if equal == 20 and returned == 0 else 'DOES NOT HOLD', equal, returned),
          '  (N2) %s -- the gates printed %d item(s) in %d paper(s) (%s, the amendments of (6)(b) counted), no more than eight wanted, none on what a statement of the kernel holds at rows X5, C33b or E15 (read by hand at each gate) ; gates read %d of 20, %s at no gate by (5)(b), its row E15 refused by the builder and read under (N3)' % ('HOLDS' if n_items <= 8 and len(ORDER) == 20 and not not_begun else 'DOES NOT HOLD', n_items, len(with_items), ', '.join('%s %d' % (k, gi[k][0]) for k in with_items) or 'NONE', len(ORDER) - len(not_begun) - len(nogate), ', '.join(nogate) or 'NONE'),
          '  (N3) %s -- the re-pin reader SAME at every disposition, rows X5, C33b and E15 among them: %s ; the builder`s check refused no row: %s' % ('HOLDS' if repin_same and builder_zero else 'DOES NOT HOLD', repin_same, builder_zero),
          '  (N4) %s -- the check of (5)(d) readings %s, SAME %s, NOT APPLICABLE %s, DIFFERS %s (by part: as data/b844_sentences.txt prints them ; wanted at most four of the 80 at (i), at most one at (ii), none at (iv), at most four at (iii) and (v) together) ; the reader`s scan hits %s, the two of table D that (5)(c) names wanted and no other' % (
              'READ BY PART AT THE BANK' if c_diff else ('HOLDS' if c_diff == 0 and rs_hits == 2 else 'DOES NOT HOLD'), c_read, c_same, c_vac, c_diff, rs_hits),   # ### b844: the part counts' needle set at component 2
          '  (N5) %s -- the comparison of (5)(e): entries %s, SAME %s, DIFFERS %s, a name standing twice %s, entries for a word with no use counted %s (wanted every entry SAME, none twice, at most three with no use) ; the gates found five names standing twice in three papers that the comparison read as two names (Invariance Barriers 1, The Residue 2, The Unconditional Surround 2 ; defect (g))' % (
              'HOLDS AT THE BANK AS PRINTED, DOES NOT HOLD AT THE PAPERS' if m_g and g_same == g_n and g_twice == 0 and g_nouse <= 3 else 'DOES NOT HOLD', g_n, g_same, g_diff, g_twice, g_nouse),
          '  (N6) %s -- %s' % ('READ AT THE SEARCH`S FOOT', search_foot[:300]),
          '  (N7) %s -- papers carried by (3)(c): %s ; commits not at their remote: %s ; gated: %s ; the scans (no folder of the host and no address in a bank): %s ; at each summary the chain read and the restatement the next two calls: as (R397)(2)(m) above prints' % (
              'HOLDS' if not not_begun and not bad_rows and not bad_g and ' HOST FORMS 0 ' in sc and 'defect' not in CHAIN_READS else 'DOES NOT HOLD',
              ', '.join(not_begun) or 'NONE', ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', ', '.join('%s %s' % x for x in bad_g) or 'NONE', sc[:160]), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE'] + ['  ' + x for x in LEFT]
    G += ['  the items, each by its line: %s' % (' ; '.join('%s, data/b844_gate_read_%s.txt :%d' % (TITLES[k], k, gi[k][1]) for k in with_items) or 'NONE')]
    G += ['  the papers carried by (3)(c), each with its edition written and unaltered and its predecessor standing inside: %s' % (' ; '.join(TITLES[k] for k in not_begun) or 'NONE')]
    G += ['  the papers carried by (5)(b), to the navigator, each with its edition written and unaltered in the papers` repository and its predecessor standing inside: %s' % (
        ' ; '.join('%s, its row E15 refused by the builder`s check (data/b844_builder_check.txt :38) and read MOVED by the re-pin reader (data/b844_repin.txt :954)' % TITLES[k] for k in nogate) or 'NONE')]
    G += ['', '## THE TWENTY PAPERS INSIDE AFTER THE ACT, each at this act`s edition, read at the gated repository`s remote main %s ((10)) ; papers %d' % ((gated['remote'] or 'UNREAD')[:8], len(ins))]
    for t_, f, n, h in ins:
        G.append('  %-80s %s ; %s bytes ; sha256 %s' % (t_, f.split('/')[-1], n if n is not None else 'NOT FOUND ONCE', h or '-'))
    G += ['', '## THE ROOT ((14))', '  recommended: %s' % recommended, '  the root`s answer: %s' % root_line, '  the act root: ' + act_root(), '',
          '### ### **b844 CLOSED AS A RECORD CLOSE: EDITIONS %d OF 20 BY 144 KEYS AT PART 2`S DIGESTS ; RE-PIN SAME %s ; CHECK (5)(b) REFUSED 0 %s ; '
          'THE READER`S SCAN HITS %s ; (5)(d) DIFFERS %s OF %s ; (5)(e) DIFFERS %s ; ITEMS %d ; ENTERED %d OF 20, CARRIED %d ; QUESTIONS BUT THE ROOT`S %d ; THE PAGE AT HOUR %.2f OF %.2f WITH THE WAITS APART.**' % (
              written, repin_same, builder_zero, rs_hits, c_diff, c_read, g_diff, n_items, len(en), carried, len(qw), run_h, CEIL_H)]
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
