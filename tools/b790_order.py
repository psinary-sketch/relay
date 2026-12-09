# -*- coding: utf-8 -*-
"""tools/b790_order.py <KEY> [--bank] -- b790, (R400)(6)(d): THE ORDER W-ORD-STANDING-IN-ONE-PLACE AT A GATE OF THIS ACT.

b788's lister of the order's lines (scratch ord788.py, b788's events (28)) under this act's name by (R400)(2)(u), committed before its run.
The reading unchanged: the reading WORD of relay data/b773_standing_sentences.txt (its head :3-:5), taken by import from tools/b773_standing.py
(A_WORD, B_WORD, terms): a line holds one of the four terms and one of the nine words, each at a word's start. The edition's lines are
carried to its source's by difflib's alignment, as b788's lister carried them.

  US, INV   READ ((6)(d), first sentence): the edition's list beside (R398)'s block [O] for the source (relay data/b788_texts.txt :20, :21,
            banked for these editions at data/b788_order_O_US_INV.txt), [O]'s line numbers read against the source at PLACE-papers 84080af2
            and its blob at HEAD compared. Part 3's rule [O](2) (relay data/b790_texts.txt :12) applied: a line of the edition's list that
            differs from its source's line by a key T- or N- alone (each such key of part 2 for the paper applied to the source's line, and the
            result equal to the edition's line) keeps the source line's class and is printed with that class and the key's id.
  EPS, APTS CONTROLS ((6)(d), its last sentences but one): the edition's list beside the list b788 banked for the source (relay
            data/b788_order_list_EPS.txt, data/b788_order_list_APTS.txt), each line with b788's tag for the source line it stands at; no key
            of part 2 is expected to add a line.

THE COUNT at the foot: the list's lines at [O]'s class (or b788's tag), the lines kept by [O](2) with their keys, the lines beyond those,
[O]'s lines no longer held, and APART FROM THE CRITERION PAPER as [O] gives it. The seat classes no line: a line beyond those is printed with
its line and words for the author's read. --bank writes data/b790_order_list_<KEY>.txt (mode x). No paper is edited; no git write.
"""
import difflib
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import textwrap

T = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(T)
D = os.path.join(R, 'data')
sys.path.insert(0, T)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b773_standing as ST   # noqa: E402
import b790_worklist as K    # noqa: E402

PP = K.PP
NL = '\n'
READ = {'US': 'The Unconditional Surround of ξ v1.4', 'INV': 'Invariance Barriers in Analytic Number Theory v2.4'}
CTRL = {'EPS': 'data/b788_order_list_EPS.txt', 'APTS': 'data/b788_order_list_APTS.txt'}
STEM = {'US': 'THE_UNCONDITIONAL_SURROUND', 'INV': 'INVARIANCE_BARRIERS', 'EPS': 'THE_EPSTEIN_CONTROL_OBJECT', 'APTS': 'A_Place_to_Stand'}
TITLE = {'US': 'The Unconditional Surround of ξ', 'INV': 'Invariance Barriers in Analytic Number Theory',
         'EPS': 'The Control at Discriminant −23', 'APTS': 'A Place to Stand'}
O_BASE = '84080af2'
O_TEXTS, O_SHA = 'data/b788_texts.txt', '1ad8821b10208cc4'
PART2, PART2_SHA = 'data/b790_keys.txt', '497b181c43c93c0f'
B788_TAG = re.compile(r'^  :(\d+) \| (\[O\] (\w+) \(source :(\d+)\)|NOT IN \[O\]`S LIST \(source :([^)]*)\)) \|')


def show(rev, p):
    r = subprocess.run(['git', '-C', PP, 'show', '%s:%s' % (rev, p)], capture_output=True)
    if r.returncode:
        sys.exit('### %s ABSENT AT %s' % (p, rev))
    return r.stdout.decode('utf-8')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def listed(text):
    out = []
    for i, l in enumerate(text.split(NL), 1):
        a, b = ST.terms(l, ST.A_WORD, ST.B_WORD)
        if a and b:
            out.append((i, a, b, l))
    return out


def tn_keys(src_path):
    """part 2's keys T- and N- for the paper whose source is src_path: [(id, anchor, new)], parsed as tools/b790_keys.py parses them"""
    import b790_keys as KT
    raw = open(os.path.join(R, PART2), 'rb').read()
    if not sha(raw).startswith(PART2_SHA):
        sys.exit('### PART 2 NOT AT ITS DIGEST')
    _e, _h, keys, _l = KT.parse(raw.decode('utf-8'))
    return [(k['id'], k['anchor'], k['new'] or '') for k in keys if k['paper'] == src_path and re.match(r'^[TN]-', k['id'])]


def by_rule_o2(sline, eline, keys):
    """[O](2): the keys T- or N- whose anchor stands in the source's line, applied to it in part 2's order; the ids if the result is the edition's line"""
    t, used = sline, []
    for kid, a, n in keys:
        if a and a in t and '\n' not in a:
            t = t.replace(a, n, 1)
            used.append(kid)
    return used if used and t == eline else None


def align(src, ed):
    smap = {}
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, src.split(NL), ed.split(NL), autojunk=False).get_opcodes():
        if op == 'equal':
            for k in range(i2 - i1):
                smap[i1 + k + 1] = j1 + k + 1
    return smap


def controls():
    """planted: the rule [O](2) reads a line changed by a key alone, and refuses a line changed beside the key"""
    ks = [('T-X-01', '*Old Title*', '*New Title*'), ('N-X-01', 'old name', 'new name')]
    c = [('[O](2) PLANTED: a line changed by one key T- alone keeps its class, the key named',
          by_rule_o2('As *Old Title* says, RH is equivalent.', 'As *New Title* says, RH is equivalent.', ks) == ['T-X-01']),
         ('[O](2) PLANTED: a line changed by a key T- and one word beside it is not kept',
          by_rule_o2('As *Old Title* says, RH is equivalent.', 'As *New Title* shows, RH is equivalent.', ks) is None),
         ('[O](2) PLANTED: a line changed by two keys, T- and N-, alone keeps its class, both named',
          by_rule_o2('*Old Title* and the old name: RH is open.', '*New Title* and the new name: RH is open.', ks) == ['T-X-01', 'N-X-01']),
         ('[O](2) PLANTED: an unchanged line is not read by the rule', by_rule_o2('RH is open.', 'RH is open.', ks) is None),
         ('THE READING PLANTED: a line with a term and a word listed, a line with the term alone not',
          len(listed('The Riemann Hypothesis is equivalent to this.\nThe Riemann Hypothesis.\n')) == 1)]
    return c


def run(key, bank):
    P = []

    def p(s=''):
        P.append(s)
        print(s)
    eds = json.load(io.open(os.path.join(D, 'b790_editions.json'), encoding='utf-8'))['papers']
    e = [x for x in eds if os.path.basename(x['edition']).rsplit('_v', 1)[0] == STEM[key]]
    if len(e) != 1:
        sys.exit('### THE EDITIONS BANK NAMES %d EDITIONS FOR %s' % (len(e), key))
    src_p, ed_p = e[0]['source'], e[0]['edition']
    src_h, ed_h = show('HEAD', src_p), show('HEAD', ed_p)
    if not sha(ed_h.encode('utf-8')).startswith(e[0]['comp_sha'][:16]):
        sys.exit('### THE EDITION AT HEAD NOT AT THE EDITIONS BANK`S DIGEST')
    pph = subprocess.run(['git', '-C', PP, 'rev-parse', '--short=8', 'HEAD'], capture_output=True).stdout.decode().strip()
    LS, LE = listed(src_h), listed(ed_h)
    smap = align(src_h, ed_h)
    emap = dict((v, k) for k, v in smap.items())
    srcline = dict((n, l) for n, _a, _b, l in LS)
    keys = tn_keys(src_p)
    ctl = controls()
    mode = 'READ' if key in READ else 'CONTROL'
    p('b790 -- (R400)(6)(d): THE ORDER W-ORD-STANDING-IN-ONE-PLACE (OPEN_TRAILS :19781, :20375) %s AT THE GATE OF %s (%s), by tools/b790_order.py, '
      'the papers` HEAD %s' % ('READ' if mode == 'READ' else 'PRINTED AS A CONTROL', TITLE[key], key, pph))
    p('### the order`s pattern: the reading WORD of relay data/b773_standing_sentences.txt :3-:5, taken by import from tools/b773_standing.py (A_WORD, '
      'B_WORD, terms), unchanged: one of "Riemann Hypothesis", "RH", "h2_sign", "Weil positivity" and one of the nine words, each at a word`s start.')
    p('### the edition %s and its source %s at the papers` HEAD, aligned by difflib as b788`s lister aligned them; part 2`s keys T- and N- for '
      'this paper: %s' % (os.path.basename(ed_p), os.path.basename(src_p), ', '.join(k[0] for k in keys) or 'none'))
    tag = {}
    apart = '-'
    if mode == 'READ':
        tb = open(os.path.join(R, O_TEXTS), 'rb').read()
        if not sha(tb).startswith(O_SHA):
            sys.exit('### data/b788_texts.txt NOT AT ITS DIGEST')
        tx = tb.decode('utf-8').split(NL)
        orow = [(i + 1, l) for i, l in enumerate(tx) if l.startswith(READ[key] + ', ')]
        if len(orow) != 1:
            sys.exit('### [O] HOLDS %d ROWS FOR %s' % (len(orow), READ[key]))
        oln, orow = orow[0]
        for m in re.finditer(r'(EQUIVALENCE|LOCATED|CONDITIONAL|TITLE|OTHER) (\d+) \(([^)]*)\)', orow):
            nums = [int(x) for x in re.findall(r':(\d+)', m.group(3))]
            if len(nums) != int(m.group(2)):
                sys.exit('### [O]`S COUNT FOR %s READS %s, ITS LINES %d' % (m.group(1), m.group(2), len(nums)))
            for n in nums:
                tag[n] = '[O] %s' % m.group(1)
        apart = re.search(r'APART FROM THE CRITERION PAPER: (\w+)', orow).group(1)
        src_o = show(O_BASE, src_p)
        p('### beside it: (R398)`s block [O] for %s (relay %s :%d, sha256 %s), %d lines, APART FROM THE CRITERION PAPER: %s ; [O]`s lines read '
          'against %s at %s (%s THE BLOB AT HEAD). The seat classes no line.' % (READ[key], O_TEXTS, oln, O_SHA, len(tag), apart, src_p, O_BASE,
                                                                                  'EQUAL TO' if src_o == src_h else 'NOT EQUAL TO'))
        p('    | ' + orow)
    else:
        cb = io.open(os.path.join(R, CTRL[key]), encoding='utf-8').read()
        for l in cb.split(NL):
            m = B788_TAG.match(l)
            if m:
                tag[int(m.group(1))] = ('b788 [O] %s' % m.group(3)) if m.group(3) else 'b788 NOT IN [O]`S LIST'
        p('### beside it, A CONTROL: the list b788 banked for %s (relay %s, %d lines, sha256 %s), each line of this edition`s list with b788`s tag for '
          'the line of the source it stands at; no key of part 2 is expected to add a line. The seat classes no line.' % (
              os.path.basename(src_p), CTRL[key], len(tag), sha(cb.encode('utf-8'))[:16]))
    p('')
    p('## THE SOURCE`S LIST BY THE PATTERN BESIDE THE LIST READ: the pattern over %s %d lines ; beside it %d lines ; in the list beside and not '
      'in the pattern`s %s ; in the pattern`s and not in the list beside %s' % (
          os.path.basename(src_p), len(LS), len(tag), sorted(set(tag) - set(srcline)) or 'none', sorted(set(srcline) - set(tag)) or 'none'))
    p('')
    p('## THE EDITION`S LIST BY THE ORDER`S PATTERN: %s, %d lines ; each with the line of its source it stands at and the tag beside there' % (
        os.path.basename(ed_p), len(LE)))
    rows, beyond, kept = [], [], []
    for n, a, b, l in LE:
        sl = emap.get(n)
        tg, how = tag.get(sl) if sl else None, ''
        if not tg:
            # ### [O](2): a line not aligned, set beside each source line of the list beside that no edition line aligns with
            for s_n in sorted(tag):
                if s_n in smap or s_n not in srcline:
                    continue
                used = by_rule_o2(srcline[s_n], l, keys)
                if used:
                    sl, tg, how = s_n, tag[s_n], ' BY [O](2), %s' % ', '.join(used)
                    kept.append((n, s_n, used))
                    break
        if not tg:
            beyond.append(n)
        t_ = ('%s (source :%d)%s' % (tg, sl, how)) if tg else ('BEYOND THE LIST BESIDE (source :%s)' % (sl if sl else 'none, a line changed or new'))
        rows.append((n, tg))
        for w in textwrap.wrap(':%d | %s | %s ; %s | %s' % (n, t_, ', '.join(a), ', '.join(b), l.strip()), 230) or ['']:
            p('  ' + w)
    held = set(sl for n, _t in rows for sl in [emap.get(n)] if sl) | set(s for _n, s, _u in kept)
    gone = sorted(s for s in tag if s not in held)
    p('')
    p('## THE LINES KEPT BY [O](2) (%d): %s' % (len(kept), ', '.join(':%d (source :%d, %s)' % (n, s, ', '.join(u)) for n, s, u in kept) or 'none'))
    p('## THE LINES BEYOND THE LIST BESIDE (%d): %s' % (len(beyond), ', '.join(':%d' % n for n in beyond) or 'none'))
    p('## THE LIST BESIDE`S LINES THIS EDITION`S LIST NO LONGER HOLDS (%d): %s' % (len(gone), ', '.join(':%d (%s)' % (s, tag[s]) for s in gone) or 'none'))
    p('')
    p('## THE CONTROLS')
    for w, ok in ctl:
        p('  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w))
    cnt = {}
    for _n, tg in rows:
        cnt[tg or 'BEYOND'] = cnt.get(tg or 'BEYOND', 0) + 1
    good = sum(1 for _w, ok in ctl if ok)
    if mode == 'READ':
        met = 'THE ORDER`S CONDITION MET AT THIS EDITION IF IT ENTERS' if not beyond and apart == 'none' else \
            'THE ORDER`S CONDITION NOT MET AT THIS EDITION: %d LINE(S) BEYOND [O]`S LIST, FOR THE AUTHOR`S READ' % len(beyond)
    else:
        met = 'THE CONTROL %s: %d LINE(S) BEYOND b788`S LIST' % ('AS WANTED' if not beyond else 'NOT AS WANTED', len(beyond))
    p('')
    p('### ### **THE ORDER AT %s (%s): THE EDITION`S LIST %d LINES (%s) ; KEPT BY [O](2) %d ; BEYOND %d ; NO LONGER HELD %d ; APART FROM THE '
      'CRITERION PAPER: %s ; %s ; CONTROLS %d OF %d AS WANTED ; THE SEAT CLASSES NO LINE.**' % (
          key, mode, len(LE), ', '.join('%s %d' % kv for kv in sorted(cnt.items())), len(kept), len(beyond), len(gone), apart, met, good, len(ctl)))
    if good != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED')
    if bank:
        out = os.path.join(D, 'b790_order_list_%s.txt' % key)
        with io.open(out, 'x', encoding='utf-8', newline='\n') as f:
            f.write(NL.join(P) + NL)
        print('written data/b790_order_list_%s.txt' % key)
    return 0


def main(argv):
    if argv and argv[0] in STEM:
        return run(argv[0], '--bank' in argv)
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
