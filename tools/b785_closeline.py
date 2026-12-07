# -*- coding: utf-8 -*-
"""tools/b785_closeline.py -- b785, (R395)(4)(a) and (4)(c): THE ORDER'S CLOSING LINE AND (4)(c)'S THREE FACT ITEMS. "Compiles: the
papers' finite-range rows cite it, the order closes" ((4)(a)) -- one line at OPEN_TRAILS' end for W-ORD-FINITE-RANGE-PREMISE (its entry
:20165), in b783's form of an order discharged by a compiled statement (tools/b783_closeline.py, OPEN_TRAILS :20623); and "A row HOLDS
WITHOUT IT enters OPEN_TRAILS as one fact item for the criterion paper's next edition" ((4)(c)) -- one line each for target_iff, (K2) and
(K3), in the form of the fact items at OPEN_TRAILS :20677 to :20685, the criterion paper the one data/b785_cells.txt names for (4)(c).

tools/b783_closeline.py's form under this purpose, written by the Write tool and committed before any run: each line composed from the banks
(data/b785_third_cut.txt's lines of (4)(a) and (4)(c), data/b785_drops_table.txt's three rows, data/b785_axiom_prints.txt's prints at the
tags v0.17.0 and v0.49, data/b785_cells.txt's criterion paper); the order's entry read at its line; the order OPEN at HEAD and not OPEN after
the write by tools/standing/orders.py's rule, no other order moved, the fact items moving none; OPEN_TRAILS' working bytes equal to its bytes
at HEAD, the old bytes a prefix of the new; the identifiers, the card's screens and the host forms over the appended text. A control not as
wanted holds the write.

  closeline dry|write    write: OPEN_TRAILS.md in the papers' repository, at its end, a blank line before each of the four lines;
                         data/b785_closeline.txt and .json.

No PLACE-papers line is printed but the text appended and the order's entry; the identifiers and the account are counted, never printed; no
git write; nothing fetched.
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
import b785_worklist as K   # noqa: E402

ACT, NL, PP = 'b785', '\n', K.PP
OT = 'OPEN_TRAILS.md'
ORDER, ENTRY_LINE = 'W-ORD-FINITE-RANGE-PREMISE', 20165
PP_AT = 'a31b3362'      # ### the papers' head after (10)'s ledger lines (step 16); no papers commit since
CBANK, CJSON = os.path.join(D, 'b785_closeline.txt'), os.path.join(D, 'b785_closeline.json')
NAME = 'SIDELvConservation.TheoremA.theoremA'
DD = 'SIDEExplicitFormula.Schema.DetectorDrops.'
ROWS = (('target_iff', DD + 'drop_target_iff_holds', 'HOLDS WITHOUT IT, COMPILED: drop_target_iff_holds'),
        ('(K2)', DD + 'drop_K2_holds', 'HOLDS WITHOUT IT, COMPILED: drop_K2_holds'),
        ('(K3)', DD + 'drop_K3_holds', 'HOLDS WITHOUT IT, COMPILED: drop_K3_holds'))
THREE = ('propext', 'Classical.choice', 'Quot.sound')
P_LINE = re.compile(r'^\s+(\S+): axioms (none|\[[^\]]*\]), (SIDE-[\w-]+) at ([0-9a-f]{8}), run (\d+); read at (\S+) :(\d+)$')
PAPER_FILE = 'day1/ONE_PAGE_PROOF_v3_2.md'


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def die(msg):
    sys.exit('### %s -- NOTHING WRITTEN' % msg)


def g(repo, *a):
    r = subprocess.run(['git', '-C', repo, *a], capture_output=True)
    return r.stdout.decode('utf-8', 'replace'), r.returncode


def rel_lines(name):
    p = os.path.join(D, name)
    return open(p, encoding='utf-8').read().replace('\r', '').split(NL) if os.path.isfile(p) else []


def the_print(name):
    """a statement's print at its tag from the prints bank: (profile, kernel, commit, run, file, line) or None."""
    for l in rel_lines('b785_axiom_prints.txt'):
        m = P_LINE.match(l)
        if m and m.group(1) == name:
            return m.groups()[1:]
    return None


def the_cut(part):
    """a part's line of the third cut bank: (label, disposition) or None."""
    for l in rel_lines('b785_third_cut.txt'):
        m = re.match(r'^  \(4\)\(%s\) ([^:]+): ([A-Z][^.]*?)\.(?= |$)' % part, l)
        if m:
            return m.groups()
    return None


def the_rows():
    """(4)(c)'s three rows HOLDS WITHOUT IT in the drops table, each with its step's words: {key: text of the row's lines} ."""
    L = rel_lines('b785_drops_table.txt')
    out = {}
    for i, l in enumerate(L):
        for key, _n, head in ROWS:
            if l.startswith('  ' + key) and head in l:
                body = l[l.index(head):]
                j = i + 1
                while j < len(L) and L[j].startswith('                 '):
                    body += ' ' + L[j].strip()
                    j += 1
                out[key] = body
    return out


def the_paper():
    """the criterion paper data/b785_cells.txt names for (4)(c): its file, or None."""
    for l in rel_lines('b785_cells.txt'):
        m = re.match(r'^  \(4\)\(c\) \| (\S+) \| (\S+) \| COMPILED', l)
        if m:
            return m.group(2)
    return None


def ids():
    import b779_address_scan as SC
    import project_set as PS
    return [x for x in (SC.author_name(), SC.author_orcid(), SC.previous_address(), SC.previous_username(), PS.owner()) if x]


def compose_close(pr):
    return ('`%s` (its entry :%d), dated 2026-12-07 at b785 under `(R395)`(4)(a): DISCHARGED at b785: Theorem A compiled in '
            'SIDE-lv-conservation at v0.17.0 (%s), SIDELvConservation/TheoremA.lean :%s, theoremA proving TheoremAStatement (:160): for every '
            'real T at or above 14 and every weight on the nontrivial zeros, from VerifiedZerosTo T and the named premises NoZeroBelow14, '
            'WeightSymmetric, WeightConjSymmetric and ZeroCountBound, every limit of the symmetric sums of the Li coefficient of index 1 to T '
            'squared over the zeros is positive, the written proof Appendix A of The Residue of the Riemann Hypothesis; its print at that tag: '
            'axioms %s, run %s; PartialPositivity.lean stands unedited, and no paper is edited by this row.' % (ORDER, ENTRY_LINE, pr[2], pr[5], pr[0], pr[3]))


FACT_WORDS = {
    'target_iff': ('the field target_iff of WeilConfig carries no load: %s proves the equivalence of h2_sign_cfg with online over '
                   'WeilConfigNoTarget, the structure with the target and target_iff removed, by h2_sign_cfg_iff_online at its toWeilConfig; the '
                   'target is an output of the structure, not an input'),
    '(K2)': ('the conjunct (K2) of the test class classK, that the test is twice continuously differentiable, carries no load: %s proves the '
             'class unchanged without it, (K4) giving (K2) by Zeta23.EF.weilTest_contDiff'),
    '(K3)': ('the conjunct (K3) of the test class classK, that the test has compact support, carries no load: %s proves the class unchanged '
             'without it, (K4) giving (K3) by weilTest_hasCompactSupport')}


def compose_fact(key, name, pr, paper):
    return ('A FACT ITEM FOR THE NEXT EDITION OF %s, entered at b785 under `(R395)`(4)(c), its row %s of the table of each hypothesis of the '
            'criterion dropped in turn (relay `data/b785_drops_table.txt`), HOLDS WITHOUT IT, COMPILED: %s, in SIDE-explicit-formula at v0.49 '
            '(%s), %s :%s; its print at that tag: axioms %s, run %s. Carried to that paper’s next edition, where its sentences on the '
            'hypothesis are read against this statement; the paper is not read at this act.' % (
                paper, key, FACT_WORDS[key] % name.rsplit('.', 1)[1], pr[2], pr[4], pr[5], pr[0], pr[3]))


def closeline(mode):
    import card as C
    import hostmask as HM
    import orders as O
    pp_head = g(PP, 'rev-parse', 'HEAD')[0].strip()
    origin = g(PP, 'rev-parse', 'origin/main')[0].strip()
    branch = g(PP, 'rev-parse', '--abbrev-ref', 'HEAD')[0].strip()
    base, rc = g(PP, 'show', 'HEAD:%s' % OT)
    if rc != 0:
        die('%s ABSENT AT THE PAPERS` HEAD' % OT)
    work = open(os.path.join(PP, OT), 'rb').read()
    BL = base.split(NL)
    entry = BL[ENTRY_LINE - 1] if len(BL) >= ENTRY_LINE else ''
    pr, cut_a, cut_c, rows, paper = the_print(NAME), the_cut('a'), the_cut('c'), the_rows(), the_paper()
    fps = [(k, n, the_print(n)) for k, n, _h in ROWS]
    if pr is None or cut_a is None or cut_c is None or any(p is None for _k, _n, p in fps) or paper is None:
        die('A PRINT, A LINE OF THE THIRD CUT OR THE CRITERION PAPER`S ROW NOT READ')
    texts = [compose_close(pr)] + [compose_fact(k, n, p, paper) for k, n, p in fps]
    new = base + ''.join(NL + t + NL for t in texts)
    prof = lambda p: [] if p[0] == 'none' else [x.strip() for x in p[0].strip('[]').split(',')]
    ob, oa = dict(O.read(base.split(NL))), dict(O.read(new.split(NL)))
    moved = sorted(n for n in set(ob) | set(oa) if (ob.get(n) or {}).get('status') != (oa.get(n) or {}).get('status'))
    plant = base + NL + texts[0].replace('DISCHARGED at b785: ', 'read at b785: ') + NL   # ### PLANTED: the line without its status word moves nothing
    op = dict(O.read(plant.split(NL)))
    p_moved = sorted(n for n in set(ob) | set(op) if (ob.get(n) or {}).get('status') != (op.get(n) or {}).get('status'))
    facts_only = base + ''.join(NL + t + NL for t in texts[1:])
    of = dict(O.read(facts_only.split(NL)))
    f_moved = sorted(n for n in set(ob) | set(of) if (ob.get(n) or {}).get('status') != (of.get(n) or {}).get('status'))
    I = ids()
    allt = NL.join(texts)
    low = (allt + NL).lower()
    idn = sum(low.count(x.lower()) for x in I) + low.count('github.com/')
    sc = C.screens()
    scr = sum(len(v) for v in C.screen_lines(texts, sc).values())
    ctl = [('the papers on main at %s, origin/main %s, the head after (10)`s lines %s' % (pp_head[:8], origin[:8], PP_AT),
            branch == 'main' and pp_head.startswith(PP_AT) and origin.startswith(PP_AT)),
           ('OPEN_TRAILS` working file its bytes at HEAD, no carriage return, a final line end', work == base.encode('utf-8') and b'\r' not in work
            and base.endswith(NL)),
           ('the order`s entry at :%d names the order and partialPositivity_finiteRange' % ENTRY_LINE,
            entry.startswith(ORDER + ' ENTERED') and 'partialPositivity_finiteRange' in entry),
           ('(4)(a)`s line of the third cut: %s, %s' % cut_a, cut_a[0] == 'THEOREM A, SIDE-lv-conservation' and cut_a[1] == 'COMPILED'),
           ('(4)(c)`s line of the third cut: %s, %s' % cut_c, cut_c[0] == 'EACH HYPOTHESIS DROPPED IN TURN, SIDE-explicit-formula' and cut_c[1].startswith('COMPILED')),
           ('the print of %s at the tag: %s, %s at %s, run %s, read at %s :%s, within the three standard axioms' % ((NAME,) + pr),
            pr[1] == 'SIDE-lv-conservation' and pr[2] == '385d1fbc' and pr[3] == '47902389171' and pr[4] == 'SIDELvConservation/TheoremA.lean'
            and set(prof(pr)) <= set(THREE)),
           ('(4)(c)`s three rows HOLDS WITHOUT IT in the drops table: %s' % ', '.join(sorted(rows)), sorted(rows) == sorted(k for k, _n, _h in ROWS)),
           ('the prints of the three rows` names at v0.49, each within the three: %s' % '; '.join('%s %s %s run %s' % (n.rsplit('.', 1)[1], p[1], p[2], p[3]) for _k, n, p in fps),
            all(p[1] == 'SIDE-explicit-formula' and p[2] == '6bd94cbf' and p[4] == 'SIDEExplicitFormula/Schema/DetectorDrops.lean'
                and set(prof(p)) <= set(THREE) for _k, _n, p in fps)),
           ('the criterion paper the cells bank names for (4)(c): %s' % paper, paper == PAPER_FILE),
           ('the order at HEAD by tools/standing/orders.py`s rule: %s' % (ob.get(ORDER) or {}).get('status'), (ob.get(ORDER) or {}).get('status') == 'OPEN'),
           ('after the write: %s ; moved %s ; wanted the order alone, not OPEN' % ((oa.get(ORDER) or {}).get('status'), moved or 'none'),
            moved == [ORDER] and (oa.get(ORDER) or {}).get('status') not in (None, 'OPEN') and set(oa) == set(ob)),
           ('PLANTED: the closing line without its status word moves %s (wanted none)' % (p_moved or 'none'), p_moved == []),
           ('the three fact items alone move %s (wanted none)' % (f_moved or 'none'), f_moved == [] and set(of) == set(ob)),
           ('the four texts one line each, absent at HEAD, their backticks paired',
            all(NL not in t and base.count(t) == 0 and t.count('`') % 2 == 0 for t in texts) and len(texts) == 4),
           ('OPEN_TRAILS` bytes at HEAD a prefix of the new bytes (no line moves)', new.startswith(base)),
           ('the author`s identifiers, the account and a host`s address in the appended text: %d (%d read, never printed)' % (idn, len(I)),
            idn == 0 and len(I) >= 4),
           ('the card`s screens over the appended text: %d ; the [Q] word %s' % (scr, sc['word_read']), scr == 0 and sc['word_read'] == 'READ'),
           ('the host forms in the appended text: %d' % HM.count(allt), HM.count(allt) == 0)]
    ok = all(o for _w, o in ctl)
    P = ['%s -- (R395)(4)(a) AND (4)(c): THE ORDER`S CLOSING LINE AND THREE FACT ITEMS, READ %s by tools/b785_closeline.py %s; the papers` repository at HEAD %s' % (
        ACT, utc(), mode, pp_head[:8]),
         '### "Compiles: the papers` finite-range rows cite it, the order closes" ((R395)(4)(a), data/b785_ferry.txt :19); "A row HOLDS WITHOUT IT',
         '### enters OPEN_TRAILS as one fact item for the criterion paper`s next edition" ((4)(c), :23); the closing line in b783`s form (OPEN_TRAILS',
         '### :20623), the fact items in the form of :20677 to :20685; composed from the third cut, the drops table, the prints and the cells banks.', '',
         '## THE CONTROLS']
    P += ['  %-160s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    P += ['', '## THE ORDER`S ENTRY (OPEN_TRAILS :%d at HEAD)' % ENTRY_LINE, '    ' + entry,
          '', '## THE PLACE: at OPEN_TRAILS` end (its last line :%d), a blank line before each' % (len(BL) - 1), '', '## THE TEXTS']
    P += ['    ' + t for t in texts]
    P += ['', '### ### **(4)(a)`S CLOSING LINE AND (4)(c)`S FACT ITEMS: THE ORDER %s ; AT HEAD %s ; AFTER %s ; MOVED %d ; FACT ITEMS %d ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
        ORDER, (ob.get(ORDER) or {}).get('status'), (oa.get(ORDER) or {}).get('status'), len(moved), len(texts) - 1, sum(1 for _w, o in ctl if o), len(ctl),
        ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD')]
    print(NL.join(P))
    if mode == 'dry':
        return 0 if ok else 1
    if not ok:
        die('A CONTROL NOT AS WANTED')
    for p in (CBANK, CJSON):
        if os.path.exists(p):
            die('%s STANDS ALREADY' % os.path.basename(p))
    I_out = I
    p = os.path.join(PP, OT)
    data = new.encode('utf-8')
    with open(p + '.tmp', 'wb') as f:
        f.write(data)
    os.replace(p + '.tmp', p)
    if open(p, 'rb').read() != data:
        die('%s: THE WRITTEN FILE IS NOT THE COMPOSED BYTES (THE PAPERS` FILE WRITTEN; READ IT)' % OT)
    NLn = new.split(NL)
    first = len(BL) + 1
    last = len(NLn) - 1
    LP = P + ['', '### ### **WRITTEN: OPEN_TRAILS %d TO %d LINES, sha256 %s ; THE LINES :%d TO :%d, sha256 %s.**' % (
        len(BL) - 1, last, sha(new)[:16], first, last, sha(allt)[:16])]
    out = NL.join(LP) + NL
    lw = out.lower()
    if sum(lw.count(x.lower()) for x in I_out) or HM.count(out) or sum(len(v) for v in C.screen_lines(out.split(NL), sc).values()):
        die('AN IDENTIFIER, A HOST FORM OR A SCREENED LINE IN THE BANK (THE PAPERS` FILE WRITTEN; READ IT)')
    with open(CBANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(out)
    with open(CJSON, 'x', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(dict(act=ACT, at=utc(), pp_head=pp_head, order=ORDER, entry_line=ENTRY_LINE, first=first, last=last,
                                lines=[i + 1 for i, l in enumerate(NLn) if l in texts], sha256=sha(allt), trail_sha256=sha(new),
                                print=list(pr), facts=[[k, n, list(p)] for k, n, p in fps], paper=paper, moved=moved,
                                controls=[[w, o] for w, o in ctl]), ensure_ascii=False, indent=1) + NL)
    print(LP[-1])
    print('written OPEN_TRAILS.md in the papers` repository; data/b785_closeline.txt and .json')
    return 0


def main(argv):
    if len(argv) == 2 and argv[0] == 'closeline' and argv[1] in ('dry', 'write'):
        return closeline(argv[1])
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
