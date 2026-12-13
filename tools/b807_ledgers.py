# -*- coding: utf-8 -*-
"""tools/b807_ledgers.py -- b807, (R417)(7): THE ORDER'S LINE. [O]: one line at OPEN_TRAILS' end, the block [O] (data/b807_texts.txt :13) as
it stands, with "its figures and its outcome set by the seat from the banks" after it: the outcome in the words of [T](7) (:9) for the case
the banks show (the target compiles and the tag is cut), the three groups each with its commit and run, the prints, the lines, the
dispatches and the tag. [C]: the corrigendum lines (en), (eo) and (ep) stand in data/b807_corrigendum.txt ((7): "The corrigendum lines of (1) go to the
act's corrigendum bank and to no ledger of the papers"); this tool reads them there and writes them nowhere. No registry row, no source row and
no line of MAP_OF_LEAN ((7)).

Carried from tools/b805_ledgers.py by (R417)(2)(bk) ("the ledger tool"), by a counted carry (scratch mk_led807.py) and committed before
its run.

  ledgers dry|write   write: OPEN_TRAILS.md in the papers' repository; data/b807_ledgers.txt and .json, the text by its file, line and sha256.
  readback            one ls-remote of the papers' main; the line read by git show of that commit and compared by its sha256;
                      data/b807_ledgers_readback.txt.

No PLACE-papers line is printed but the text appended; the identifiers and the account are counted, never printed; no git write; nothing
fetched but the one ls-remote of readback. A control not as wanted holds the whole write.
"""
import hashlib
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
import b807_worklist as K   # noqa: E402

ACT, NL, PP = 'b807', '\n', K.PP
TEXTS, TEXTS_SHA = os.path.join(D, 'b807_texts.txt'), 'eb4f7066cf97fafd'
CORR = os.path.join(D, 'b807_corrigendum.txt')
PP_PIN = '2716017f'     # ### the papers' head the ruling read (its scope line); no papers commit at this act before this one
OT = 'OPEN_TRAILS.md'
LBANK, LJSON = os.path.join(D, 'b807_ledgers.txt'), os.path.join(D, 'b807_ledgers.json')
RBANK = os.path.join(D, 'b807_ledgers_readback.txt')
ORDER = 'W-ORD-ZQ-FAMILY'
O_LINE, T7_LINE, C_LINES = 13, 9, (17, 18, 19)
GROUPS = (('(4)(a)', 'the lattice of every form, the seven fields other than the inversion and the representation of 1', '7e9833d4', 49160744577),   # ### apostrophes, not backticks, in the papers' line (b805 defect (f))
          ('(4)(b)', 'the inversion of the theta function of every form', '55427591', 49161971872),
          ('(4)(c)', 'the supply at every form that represents 1, the target familyBody_of_represents_one and the control at the form (2, 1, 1)', '2b7b73c7', 49163016652))
TAG, TAG_AT, TAG_RUN = 'v0.59', '210abede', 49167325043
TAG_KIND = 'a run with the restore on, the build from source carried to the next act that sends one'
NAMES, NEW_LINES, LIST_LINES, DISPATCHES = 35, 578, 35, 5   # ### data/b807_axiom_prints.txt (its count), data/b807_files_differ.txt (its count), data/b807_dispatch_rows.json
NAMED_BANKS = ('data/b791_family_plan.txt', 'data/b807_axiom_prints.txt', 'data/b807_files_differ.txt', 'data/b807_dispatch_rows.json')
NAMED_AHEAD = ('data/b807_closing.txt',)   # ### [O]'s own words name the closing page, written at this act's close after the line


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def die(msg):
    sys.exit('### %s -- NOTHING WRITTEN' % msg)


def g(repo, *a):
    r = subprocess.run(['git', '-C', repo, *a], capture_output=True)
    return r.stdout.decode('utf-8', 'replace'), r.returncode


def texts():
    with open(TEXTS, 'rb') as f:
        b = f.read()
    if sha(b)[:16] != TEXTS_SHA or b'\r' in b:
        die('THE TEXTS BANK IS NOT ITS BANKED BYTES (sha256 %s)' % sha(b)[:16])
    return b.decode('utf-8').split(NL)


def outcome(L):
    """[T](7)'s sentence for the outcome "The target compiles and the tag is cut", quoted from :12 between its quotation marks."""
    m = re.search(r'The target compiles and the tag is cut: "([^"]+)"', L[T7_LINE - 1])
    if not m:
        die('[T](7)`S SENTENCE FOR THE TARGET COMPILED AND THE TAG CUT NOT FOUND AT :%d' % T7_LINE)
    return m.group(1)


def ids():
    import b779_address_scan as SC
    import project_set as PS
    return [x for x in (SC.author_name(), SC.author_orcid(), SC.previous_address(), SC.previous_username(), PS.owner()) if x]


def compose(otext, sent):
    grp = '; '.join('%s %s, at %s (run %d)' % (c, w, at, run) for c, w, at, run in GROUPS)
    return (otext + ' The outcome, in the words of (R417)\'s [T](7): "%s" The three groups, each COMPILED in SIDE-explicit-formula with no sorry: %s. '
            'The eight fields of the bundle FamShape other than the representation of 1 proved for every form, the ninth from the hypothesis, no field changed. The prints, taken by name: %d names, the act\'s new theorems with '
            'the target of [T](4) and the control of [T](5) among them, each printed by the axioms file of the prints run within propext, '
            'Classical.choice and Quot.sound, none sorryAx. Lines written %d in three new files and %d in the print list; no file standing at v0.58 '
            'edited but the print list; names of v0.58 absent at the tag 0; the statement of familyBody_of_shape the same at v0.58 and at the tag; '
            '%d dispatches, the run from source with the restore off (run 49164959202) stopped under the hold in its first part and the others KERNEL. The tag: %s at %s, cut on %s (run %d) (relay data/b807_axiom_prints.txt, data/b807_files_differ.txt, data/b807_dispatch_rows.json).'
            % (sent.replace('\u2019', "'"), grp, NAMES, NEW_LINES, LIST_LINES, DISPATCHES, TAG, TAG_AT, TAG_KIND, TAG_RUN))


def ledgers(mode):
    import card as C
    import hostmask as HM
    import orders as O
    L = texts()
    otext = L[O_LINE - 1]
    sent = outcome(L)
    line = compose(otext, sent)
    pp_head = g(PP, 'rev-parse', 'HEAD')[0].strip()
    origin = g(PP, 'rev-parse', 'origin/main')[0].strip()
    branch = g(PP, 'rev-parse', '--abbrev-ref', 'HEAD')[0].strip()
    base_o, rc = g(PP, 'show', 'HEAD:%s' % OT)
    if rc != 0:
        die('%s ABSENT AT THE PAPERS` HEAD' % OT)
    work_o = open(os.path.join(PP, OT), 'rb').read()
    OL = base_o.split(NL)
    new_o = base_o + NL + line + NL
    NO = new_o.split(NL)
    # ### the controls
    ob, oa = dict(O.read(OL)), dict(O.read(NO))
    moved = sorted(n for n in set(ob) | set(oa) if (ob.get(n) or {}).get('status') != (oa.get(n) or {}).get('status'))
    named = sorted(set(re.findall(r'W-ORD-[A-Z0-9]+(?:-[A-Z0-9]+)*', line)))
    p_ord = sum(1 for l in OL if 'W-ORD-NO-SUCH-ORDER-PLANTED' in l)
    p_named = sum(1 for l in OL if ORDER in l)
    rel_banks = [(p, g(RELAY, 'cat-file', '-e', 'HEAD:%s' % p)[1] == 0) for p in NAMED_BANKS]
    ahead = [(p, g(RELAY, 'cat-file', '-e', 'HEAD:%s' % p)[1] == 0) for p in NAMED_AHEAD]
    tag_peel = g(K.EF if hasattr(K, 'EF') else 'D:/SIDE-explicit-formula', 'rev-parse', '%s^{}' % TAG)[0].strip()
    grp_ok = all(g('D:/SIDE-explicit-formula', 'cat-file', '-e', '%s^{commit}' % at)[1] == 0 for _c, _w, at, _r in GROUPS)
    corr = open(CORR, encoding='utf-8').read()
    c_in = [(n, L[n - 1][:4], corr.count(L[n - 1])) for n in C_LINES]
    c_ot = [n for n in C_LINES if L[n - 1] in base_o]
    I = ids()
    low = (line + NL).lower()
    idn = sum(low.count(x.lower()) for x in I) + low.count('github.com/')
    sc = C.screens()
    scr = sum(len(v) for v in C.screen_lines([line], sc).values())
    ctl = [('the texts bank at its banked bytes (sha256 %s): [O] at :%d opening "%s," ; [T](7)`s sentence for the target compiled and the tag cut at :%d' % (
                TEXTS_SHA, O_LINE, ORDER, T7_LINE), otext.startswith(ORDER + ', THE OPENING ACT OF TIER 3 at b807 ') and bool(sent)),
           ('the banks the line names committed at the relay`s HEAD: %s ; named ahead, written at the close: %s' % (
               ', '.join('%s %s' % (p, 'YES' if ok else 'NO') for p, ok in rel_banks), ', '.join('%s %s' % (p, 'NOT YET' if not ok else 'STANDS') for p, ok in ahead)),
            all(ok for _p, ok in rel_banks)),
           ('the tag %s peeled at the clone %s, wanted %s ; the three groups` commits in the kernel' % (TAG, tag_peel[:8], TAG_AT),
            tag_peel.startswith(TAG_AT) and grp_ok),
           ('[C]: (en), (eo), (ep) each once in data/b807_corrigendum.txt byte for byte (%s) ; in OPEN_TRAILS at HEAD %d ; written by this tool 0' % (
                ', '.join('%s %d' % (h, k) for _n, h, k in c_in), len(c_ot)), all(k == 1 for _n, _h, k in c_in) and not c_ot),
           ('the papers on main at %s, origin/main %s, the ruling`s %s (no papers commit before this one)' % (pp_head[:8], origin[:8], PP_PIN),
            branch == 'main' and pp_head.startswith(PP_PIN) and origin.startswith(PP_PIN)),
           ('OPEN_TRAILS` working file its bytes at HEAD, no carriage return, a final line end',
            work_o == base_o.encode('utf-8') and b'\r' not in work_o and base_o.endswith(NL)),
           ('the line enters absent from OPEN_TRAILS at HEAD, and once after the write', base_o.count(line) == 0 and new_o.count(line) == 1),
           ('the orders the line names: %s ; wanted %s alone (named at HEAD on %d lines)' % (', '.join(named) or 'none', ORDER, p_named),
            named == [ORDER] and p_named > 0),
           ('PLANTED: an order no line names counts 0 in OPEN_TRAILS (%d)' % p_ord, p_ord == 0),
           ('the orders by tools/standing/orders.py`s rule: at HEAD %d, after the write %d ; moved %s ; %s %s before and after (the opening act of Tier 3, '
            'the forms that do not represent 1 after it)' % (len(ob), len(oa), moved or 'none', ORDER, (ob.get(ORDER) or {}).get('status')),
            not moved and set(oa) == set(ob) and (oa.get(ORDER) or {}).get('status') == 'OPEN'),
           ('the line`s backticks paired (%d)' % line.count('`'), line.count('`') % 2 == 0),
           ('OPEN_TRAILS` bytes at HEAD a prefix of the new bytes (%d to %d lines)' % (len(OL) - 1, len(NO) - 1), new_o.startswith(base_o)),
           ('the author`s identifiers, the account and a host`s address in the line: %d (%d read, never printed)' % (idn, len(I)), idn == 0 and len(I) >= 4),
           ('the card`s screens over the line: %d ; the [Q] word %s' % (scr, sc['word_read']), scr == 0 and sc['word_read'] == 'READ'),
           ('the host forms in the line: %d' % HM.count(line), HM.count(line) == 0)]
    ok = all(o for _w, o in ctl)
    P = ['%s -- (R417)(7) [O] AND [C]: THE ORDER`S LINE, READ %s by tools/b807_ledgers.py %s; the papers` repository at HEAD %s' % (
             ACT, utc(), mode, pp_head[:8]),
         '### [O]: the block [O] (data/b807_texts.txt :%d) whole, its figures and its outcome after it, the outcome in [T](7)`s words (:%d), one line'
         % (O_LINE, T7_LINE),
         '### at OPEN_TRAILS` end, a blank line before it. [C]: (en) to (ep) stand in data/b807_corrigendum.txt, as (7) places them; none written here.',
         '### No folder, file name or path of the author`s. No registry row, no source row and no line of MAP_OF_LEAN ((7)).', '',
         '## THE CONTROLS']
    P += ['  %-160s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    P += ['', '### ### **(7) [O] 1 OF 1, %s %s AFTER IT ; [C] %d OF %d IN THE CORRIGENDUM BANK ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
        ORDER, (oa.get(ORDER) or {}).get('status'), sum(1 for _n, _h, k in c_in if k == 1), len(C_LINES), sum(1 for _w, o in ctl if o), len(ctl),
        ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD')]
    print(NL.join(P))
    print('')
    print('## THE TEXT TO BE SET (OPEN_TRAILS.md)')
    print('    ' + line)
    if mode == 'dry':
        return 0 if ok else 1
    if not ok:
        die('A CONTROL NOT AS WANTED')
    for p in (LBANK, LJSON):
        if os.path.exists(p):
            die('%s STANDS ALREADY' % os.path.basename(p))
    p = os.path.join(PP, OT)
    data = new_o.encode('utf-8')
    with open(p + '.tmp', 'wb') as f:
        f.write(data)
    os.replace(p + '.tmp', p)
    if open(p, 'rb').read() != data:
        die('%s: THE WRITTEN FILE IS NOT THE COMPOSED BYTES (THE PAPERS` FILE WRITTEN; READ IT)' % OT)
    led = [dict(key='O', file=OT, line=NO.index(line, len(OL) - 1) + 1, sha256=sha(line))]
    LP = P + ['', '## THE LINES WRITTEN: key | file | line | sha256 of the text']
    LP += ['  [%s] | %s | :%d | %s' % (r['key'], r['file'], r['line'], r['sha256'][:16]) for r in led]
    LP += ['', '## THE TEXT SET', '    ' + line]
    LP += ['', '### ### **WRITTEN: OPEN_TRAILS %d TO %d LINES, sha256 %s ; TEXTS 1 OF 1.**' % (len(OL) - 1, len(NO) - 1, sha(new_o)[:16])]
    out = NL.join(LP) + NL
    if sum(out.lower().count(x.lower()) for x in I) or HM.count(out) or sum(len(v) for v in C.screen_lines(out.split(NL), sc).values()):
        die('AN IDENTIFIER, A HOST FORM OR A SCREENED LINE IN THE BANK (THE PAPERS` FILE WRITTEN; READ IT)')
    body = json.dumps(dict(act=ACT, at=utc(), pp_head=pp_head, lines=led, trail_sha256=sha(new_o), orders_moved=moved,
                           corrigendum_in=CORR.replace(RELAY + os.sep, '').replace('\\', '/'), controls=[[w, o] for w, o in ctl]),
                      ensure_ascii=False, indent=1) + NL
    with open(LBANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(out)
    with open(LJSON, 'x', encoding='utf-8', newline='\n') as f:
        f.write(body)
    print('')
    print(NL.join(LP[len(P):]))
    print('written OPEN_TRAILS.md in the papers` repository; data/b807_ledgers.txt and .json')
    return 0


def readback():
    if os.path.exists(RBANK):
        die('%s STANDS ALREADY' % os.path.basename(RBANK))
    j = json.load(open(LJSON, encoding='utf-8'))
    r = subprocess.run(['git', '-C', PP, 'ls-remote', 'origin', 'refs/heads/main'], capture_output=True)
    tip = (r.stdout.decode().split() or [''])[0]
    head = g(PP, 'rev-parse', 'HEAD')[0].strip()
    P = ['%s -- (R417)(7): THE ORDER`S LINE READ BACK AT THE PAPERS` REMOTE (%s, tools/b807_ledgers.py readback, read only but this bank)' % (ACT, utc()),
         '### one ls-remote of the papers` main: %s ; the line read by git show of that commit, compared with its sha256 in data/b807_ledgers.json' % tip[:8], '']
    eq = 0
    L = g(PP, 'show', '%s:%s' % (tip, OT))[0].split(NL) if tip else []
    for x in j['lines']:
        ok = 1 <= x['line'] <= len(L) and sha(L[x['line'] - 1]) == x['sha256']
        eq += ok
        P.append('  [%s] | %s | :%d | %s' % (x['key'], x['file'], x['line'], 'EQUAL AT THE REMOTE' if ok else 'NOT EQUAL AT THE REMOTE'))
    P += ['', '### ### **READ BACK AT THE REMOTE MAIN %s: %d OF %d EQUAL ; THE TIP THE ACT PUSHED %s.**' % (tip[:8], eq, len(j['lines']),
                                                                                                    'YES' if tip and tip == head else 'NO')]
    out = NL.join(P) + NL
    print(out, end='')
    with open(RBANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(out)
    return 0 if eq == len(j['lines']) else 1


def main(argv):
    if len(argv) == 2 and argv[0] == 'ledgers' and argv[1] in ('dry', 'write'):
        return ledgers(argv[1])
    if argv == ['readback']:
        return readback()
    sys.exit('usage: tools/b807_ledgers.py ledgers dry|write | readback')


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
