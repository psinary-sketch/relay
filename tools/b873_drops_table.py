# -*- coding: utf-8 -*-
"""tools/b873_drops_table.py -- (R483)(6)(d): THE TABLE OF THE ROWS, DRAWN AGAIN, banked as data/b873_drops_table.txt in the form of
data/b785_drops_table.txt, which is not rewritten. THIS ACT'S OWN TOOL ((R483)(2)(ja)), written at b873 with its planted controls and
committed before any run of it, a dry run counted.

One row for each of the twelve hypotheses, in b785's order, with its word and what stands for it. THE WORDS are b785's: WITNESS COMPILED
and HOLDS WITHOUT IT, COMPILED, each with its declaration, its file and its line at the commit read (the commit to be tagged); NOT DECIDED
for each row no statement of the kernel decides, with the lines of data/b873_field_use.txt ((6)(c)) in the place of b785's step. The five
rows b785 compiled are carried with their lines at v0.66 (Schema/DetectorDrops.lean :68, :106, :139, :148, :173), each read at v0.66 and
at the commit. A row this act decides is COMPILED where its declaration stands once in its file at the commit AND the act's dispatch read
(data/b873_dispatch_rows.json) prints it COMPILED with the standard axioms or fewer; otherwise the row is printed NOT AS WANTED and nothing
is written. A group not begun leaves its row as b785 had it, with the step as (6)(c) and the ruling read it. The rows are counted by word at
the foot. No numeral of the toy point is written: the point is named by its name ((R483)(15)); b785's own (K4) line is not copied.

  python -X utf8 -u tools/b873_drops_table.py control        the planted controls, printed
  python -X utf8 -u tools/b873_drops_table.py dry <rev>      the controls, then the table printed, nothing written
  python -X utf8 -u tools/b873_drops_table.py write <rev>    the same, then data/b873_drops_table.txt written whole (a scratch name moved over it)
"""
import json
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(T)
D = os.path.join(ROOT, 'data')
OUT = os.path.join(D, 'b873_drops_table.txt')
EF = 'D:/SIDE-explicit-formula'
V066 = '244b880b'
NL = '\n'
STD = {'propext', 'Classical.choice', 'Quot.sound'}
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

DD = 'SIDEExplicitFormula/Schema/Drops/'
DET = 'SIDEExplicitFormula/Schema/DetectorDrops.lean'
NS = 'SIDEExplicitFormula.Schema.Drops.'
# ### the twelve rows in b785's order: (row, kind, word, declaration, file, line at v0.66 or None, what stands for it)
ROWS = (
    ('one_le_mult', 'new', 'WITNESS COMPILED', 'drop_one_le_mult_witness', DD + 'CfgCount.lean', None,
     'Over WeilConfigNoOneLe (the schema`s configuration less one_le_mult, the count as cfgCount over the carrier and the multiplicity, '
     'equivalent to B321.HCount by hcount_iff_cfgCount): two real points of the strip, each the other`s reflection, with multiplicity 0 and the '
     'arithmetic side 0 at every test; every other field holds; positivity on classK holds and the strip form fails. The direction that fails: '
     'positivity ⟹ strip form. The bound 1 ≤ mult is sharp.'),
    ('strip', 'field', 'NOT DECIDED', None, None, None, None),
    ('reflect_mem', 'field', 'NOT DECIDED', None, None, None, None),
    ('mult_reflect', 'field', 'NOT DECIDED', None, None, None, None),
    ('finite_window', 'field', 'NOT DECIDED', None, None, None,
     'Group (4)(d) NOT BEGUN at this act ((3)(c), no miss): the witness of [T](4), the whole strip as the carrier, is not built.'),
    ('ef', 'b785', 'WITNESS COMPILED', 'drop_ef_witness', DET, 68,
     'b785`s row, carried: the toy configuration`s zero configuration, count and target with the arithmetic side −1 (WeilConfigNoEF); the strip '
     'form holds and positivity on classK fails at the test 0 (classK_zero). The direction that fails: strip form ⟹ positivity.'),
    ('count', 'field', 'NOT DECIDED', None, None, None, None),
    ('target_iff', 'b785', 'HOLDS WITHOUT IT, COMPILED', 'drop_target_iff_holds', DET, 106,
     'b785`s row, carried: the equivalence over WeilConfigNoTarget, by h2_sign_cfg_iff_online at its completion.'),
    ('(K1) evenness', 'new', 'HOLDS WITHOUT IT, COMPILED', 'drop_K1_holds_allTests', DD + 'EvenTests.lean', None,
     'Over WeilConfigAllTests (the explicit formula at every C², compactly supported test): positivity over classK_noK1, the class with evenness '
     'removed, is the strip form; from left to right by h2_sign_cfg_imp_online called by name, from right to left by the forward half`s argument '
     'with the formula taken at the test without evenness. The witness where the formula binds even tests ([T](3), group (4)(c)) is NOT BEGUN '
     'at this act ((3)(c), no miss), so the row reads one way alone, over that structure.'),
    ('(K2) C²', 'b785', 'HOLDS WITHOUT IT, COMPILED', 'drop_K2_holds', DET, 139, 'b785`s row, carried: (K4) gives (K2), the class unchanged.'),
    ('(K3) support', 'b785', 'HOLDS WITHOUT IT, COMPILED', 'drop_K3_holds', DET, 148, 'b785`s row, carried: (K4) gives (K3), the class unchanged.'),
    ('(K4) weilTest', 'b785', 'WITNESS COMPILED', 'drop_K4_witness', DET, 173,
     'b785`s row, carried: at the toy configuration (its one point named by its name, toyCfg of SaltCheckSimplicity.lean), the negative of the '
     'detector`s base test is even, C² and compactly supported (classK_noK4) and not of the form weilTest h h, and its arithmetic side is negative '
     'by base_nonzero_at_width. The direction that fails: strip form ⟹ positivity.'),
)
DECL = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?(?:(?:noncomputable|private|protected)\s+)*(?:def|theorem|lemma|structure|abbrev|instance)\s+([^\s:({\[]+)')


def git(*a):
    r = subprocess.run(['git', '-C', EF] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')
    return r.stdout.replace('\r', '') if r.returncode == 0 else None


def lines_of(src, name):
    return [i for i, l in enumerate((src or '').split(NL), 1) for m in [DECL.match(l)] if m and m.group(1) == name]


def printed(rows):
    """{name: (word, axioms)} from the act's dispatch reads, the last read of each name standing."""
    out = {}
    for r in rows:
        if r.get('kind') != 'read':
            continue
        for x in r.get('names') or []:
            out[x[0]] = (x[1], x[2])
    return out


def field_lines(text):
    """{field: its heading line} from the (6)(c) bank, with its foot."""
    out = {}
    for l in text.split(NL):
        m = re.match(r'^## (\w+)( \(A CONTROL ON THE READ\))? -- reads ', l)
        if m:
            out[m.group(1)] = l[3:]
    foot = [l for l in text.split(NL) if l.startswith('### ### **THE FIELD-USE READ AT ')]
    return out, (foot[0] if len(foot) == 1 else None)


def build(rev, src_at, prints, fu_text):
    fl, fu_foot = field_lines(fu_text or '')
    L, bad, words = [], [], {}
    for row, kind, word, decl, f, l66, what in ROWS:
        if kind == 'field':
            step = fl.get(row)
            L.append('  %-14s %s. Step: where the converse uses the field, data/b873_field_use.txt: %s' % (row, word, step or 'NOT FOUND IN THE BANK'))
            if what:
                L.append('                 %s' % what)
            if not step:
                bad.append(row + ': no line in the field-use bank')
        else:
            at = lines_of(src_at(rev, f), decl)
            at66 = lines_of(src_at(V066, f), decl) if kind == 'b785' else None
            pr = prints.get(NS + decl) if kind == 'new' else None
            ok = len(at) == 1 and (kind != 'b785' or at66 == [l66]) and (kind != 'new' or (pr and pr[0] == 'COMPILED'
                                                                                               and set(re.findall(r'[\w.]+', pr[1])) <= STD))
            loc = '%s :%s' % (f, at[0] if len(at) == 1 else 'NOT FOUND ONCE')
            loc += (' (at v0.66 :%s)' % (at66[0] if at66 and len(at66) == 1 else 'NOT FOUND ONCE')) if kind == 'b785' else ''
            loc += (' ; the act`s dispatch read: %s %s' % pr) if pr else (' ; the act`s dispatch read: NOT PRINTED' if kind == 'new' else '')
            L.append('  %-14s %s: %s -- %s' % (row, word, decl, loc))
            L.append('                 %s' % what)
            if not ok:
                bad.append(row)
        words[word] = words.get(word, 0) + 1
    return L, bad, words, fu_foot


def render(full, L, bad, words, fu_foot, ctl):
    H = ['b873 -- (R483)(6)(d): EACH HYPOTHESIS OF THE CRITERION OVER CONFIGURATIONS DROPPED IN TURN; THE TABLE DRAWN AGAIN, ONE ROW EACH, AT %s (tools/b873_drops_table.py)' % full[:8], '',
         '### SIDE-explicit-formula at %s on push-b873-line. The criterion: h2_sign_cfg_iff_online (Schema/Converse.lean :260). b785`s table,' % full[:8],
         '### data/b785_drops_table.txt, is not rewritten: its five compiled rows are carried with their lines at v0.66, each read at v0.66 and',
         '### at the commit; its step for each row not decided is replaced by the line of data/b873_field_use.txt ((6)(c)). A row this act decides',
         '### is COMPILED by its declaration standing once at the commit and by the act`s dispatch read. No numeral of the toy point is written.',
         '### The field-use bank`s foot: %s' % (fu_foot or 'NOT FOUND'), '',
         '## THE CONTROLS, BEFORE THE ROWS']
    H += ['  %s: %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    H += ['', '## THE ROWS'] + L
    order = ('WITNESS COMPILED', 'HOLDS WITHOUT IT, COMPILED', 'NOT DECIDED')
    H += ['', '### ### **THE TABLE AT %s: ROWS %d ; %s ; ROWS NOT AS WANTED %d%s ; CONTROLS %d OF %d AS WANTED.**' % (
        full[:8], sum(words.values()), ' ; '.join('%s %d' % (w, words.get(w, 0)) for w in order), len(bad),
        (' (%s)' % ', '.join(bad)) if bad else '', sum(1 for _w, o in ctl if o), len(ctl))]
    return NL.join(H) + NL


def controls():
    out = []
    src = {('r', DET): 'theorem drop_ef_witness : P := x\n', ('r', DD + 'CfgCount.lean'): 'theorem drop_one_le_mult_witness : P := x\n',
           ('r', DD + 'EvenTests.lean'): 'theorem drop_K1_holds_allTests : P := x\n'}   # ### the (K1) row found once, so that its refusal is by sorryAx alone
    fu = '## strip -- reads 3 in 2 declarations ; x\n## count -- reads 1 in 1 declarations ; y\n### ### **THE FIELD-USE READ AT abc: x.**\n'
    pr = {NS + 'drop_one_le_mult_witness': ('COMPILED', '[propext, Classical.choice, Quot.sound]'), NS + 'drop_K1_holds_allTests': ('COMPILED', '[sorryAx]')}
    at = lambda rev, f: src.get(('r', f)) if rev == 'r' else None
    L, bad, words, foot = build('r', at, pr, fu)
    out.append(('twelve rows in b785`s order', len(L) >= 12 and [r[0] for r in ROWS][:2] == ['one_le_mult', 'strip'] and len(ROWS) == 12))
    out.append(('the new row found once and printed COMPILED with the standard axioms passes (one_le_mult)', 'one_le_mult' not in bad))
    out.append(('a new row printing sorryAx refused ((K1))', '(K1) evenness' in bad))
    out.append(('a carried row not at its v0.66 line refused (ef, no v0.66 source)', 'ef' in bad))
    out.append(('a field row with its line in the field-use bank passes (strip), one without refused (reflect_mem)', 'strip' not in bad and 'reflect_mem: no line in the field-use bank' in bad))
    out.append(('the words counted over the twelve', sum(words.values()) == 12 and words.get('NOT DECIDED') == 5))
    out.append(('the field-use bank`s foot read once', foot is not None))
    out.append(('no numeral of the toy point in the rows` words (no digit beside an i)', not any(re.search(r'\d\s*i\b', r[6] or '') for r in ROWS)))
    return out


def main():
    a = sys.argv[1:]
    if a[:1] == ['control'] and len(a) == 1:
        c = controls()
        for w, o in c:
            print('  %s: %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED'))
        print('### ### **THE PLANTED CONTROLS: %d OF %d AS WANTED.**' % (sum(1 for _w, o in c if o), len(c)))
        sys.exit(0 if all(o for _w, o in c) else 1)
    if a[:1] in (['dry'], ['write']) and len(a) == 2:
        c = controls()
        if not all(o for _w, o in c):
            sys.exit('### A PLANTED CONTROL NOT AS WANTED -- NOTHING WRITTEN')
        full = (git('rev-parse', a[1] + '^{commit}') or '').strip()
        if not full:
            sys.exit('### THE COMMIT NOT READ -- NOTHING WRITTEN')
        prints = printed(json.load(open(os.path.join(D, 'b873_dispatch_rows.json'), encoding='utf-8')))
        fu = os.path.join(D, 'b873_field_use.txt')
        fu_text = open(fu, encoding='utf-8').read() if os.path.exists(fu) else ''
        L, bad, words, foot = build(full, lambda rev, f: git('show', '%s:%s' % (rev, f)), prints, fu_text)
        t = render(full, L, bad, words, foot, c)
        print(t)
        if bad or not foot:
            sys.exit('### A ROW NOT AS WANTED OR THE FIELD-USE BANK NOT READ -- NOTHING WRITTEN')
        if a[0] == 'write':
            tmp = OUT + '.part'
            with open(tmp, 'w', encoding='utf-8', newline='') as f:
                f.write(t)
            os.replace(tmp, OUT)
            print('WROTE data/b873_drops_table.txt', t.count(NL), 'lines')
        return
    sys.exit(__doc__)


if __name__ == '__main__':
    main()
