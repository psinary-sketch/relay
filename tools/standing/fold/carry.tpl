# -*- coding: utf-8 -*-
"""THE CARRY BY DIFF as a standing template (tools/standing/fold/carry.tpl, v1.39.0, (R382)(4) [S1]), served by tools/standing/fold.py
for the act data/act_current.json names or --act: a tool carried from the act before is produced from the act before's tool by the act names'
substitution alone and its diff banked (data/b709_rules.txt row (1), (R319)(2)); the seat reads the carried tool through the act before's
tool-repairs bank and the spans those diffs name, by offset and limit, and not whole. Written from tools/⟪ACT⟫_carry.py (b772, [S1]), its act
names as tokens; the substitution's four pairs from the names (the act and the act before, the ruling and the ruling before, and the act
before's own pair of each, read by fold.names); the notes of the act-numbered copies stand in their files.

### `carry <name>`: tools/<prev>_<name>.py -> tools/<act>_<name>.py, the diff banked in data/<act>_carry_<name>.txt (autojunk=False
### opcodes) with the spans data/<prev>_tool_repairs.txt names for the tool; `prune` removes the act before's routes over its own objects
### (data/<act>_prune_<name>.txt); `repairdiff` banks the carry-time repairs as a diff against the carried form; `spans` summarises in
### data/<act>_carry_spans.txt; `acts` carries the act's sections file, tools/acts/<prev>.py -> tools/acts/<act>.py (data/<act>_carry_acts.txt).

  python -X utf8 -u tools/standing/fold.py carry <carry|acts|prune|repairdiff|spans|spanlist> ... [--act bNNN]
"""
import difflib
import io
import os
import re
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D, T = os.path.join(ROOT, 'data'), os.path.join(ROOT, 'tools')
NL = chr(10)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

PREV, ACT = '⟪PREV⟫', '⟪ACT⟫'
sys.path.insert(0, os.path.join(T, 'standing'))
import fold as _FOLD   # noqa: E402  -- v1.39.0: the act before's own names, as fold reads them
# ### v1.39.3 (v1390 O2, 04:06:11Z, KeyError 'b770'): the act before's two names read by fold.names' own token keys, built by chr() so the
# ### render, which replaces each token in a template line, leaves the keys standing
_BEFORE = dict((k_, _FOLD.names(PREV)[chr(0x27ea) + k_ + chr(0x27eb)]) for k_ in ('PREV', 'PRUL'))
SUBS = ((PREV, ACT), (_BEFORE['PREV'], PREV), ('⟪PRUL⟫', '⟪RUL⟫'), (_BEFORE['PRUL'], '⟪PRUL⟫'))   # ### b716's carry-time repair kept: the bare pairs in
#   ### descending order shift each name once


def rd(p):
    return io.open(p, encoding='utf-8', errors='replace').read().replace(chr(13), '') if os.path.exists(p) else ''


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def _membrane(p):
    """standing clauses v2 row (53): the membrane before a write under relay data/ (tools/act_membrane.py guard_path); the exclusion pattern
    the record tool's where it imports, none before it is carried."""
    sys.path.insert(0, T)
    import act_membrane as MEM
    try:
        import ⟪ACT⟫_record as REC
        ex = REC.R.ROOT_EXCLUDE
    except Exception:
        ex = None
    MEM.guard_path(ACT, p, ex)


def substitute(text):
    """the act names shifted by one act, in order so that ⟪PREV⟫ -> ⟪ACT⟫ runs before b719 -> ⟪PREV⟫; v1.13.0: through the standing route, a kept branch's name held out."""
    sys.path.insert(0, T)
    import standing.carry as CR
    return CR.substitute(text, SUBS)


def udiff(old, new, a_name, b_name):
    sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
    L = ['--- ' + a_name, '+++ ' + b_name]
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            continue
        L.append('@@ -%d,%d +%d,%d @@' % (i1 + 1, i2 - i1, j1 + 1, j2 - j1))
        for l in old[i1:i2]:
            L.append('-' + l)
        for l in new[j1:j2]:
            L.append('+' + l)
    return L


def repair_spans(name):
    """the rows of the previous act's tool-repairs bank naming tools/<prev>_<name>.py (the row's line and its first words), and the hunk headers
    of the previous act's repairdiff bank for the tool (data/<prev>_repairdiff_<name>.txt): [(line, header)]."""
    out = []
    for i, l in enumerate(rd(os.path.join(D, '%s_tool_repairs.txt' % PREV)).split(NL), 1):
        if re.search(r'tools/%s_%s\.py' % (PREV, name), l):
            out.append((i, l.strip()[:90]))
    for i, l in enumerate(rd(os.path.join(D, '%s_repairdiff_%s.txt' % (PREV, name))).split(NL), 1):
        if l.startswith('@@'):
            out.append((i, l.strip()))
    return out


def carry(name, *a):
    _carry(name, 'tools/%s_%s.py' % (PREV, name), 'tools/%s_%s.py' % (ACT, name), *a)


def acts(*a):
    """`acts`: the act's sections file, tools/acts/⟪PREV⟫.py -> tools/acts/⟪ACT⟫.py, by the substitution alone; its diff in data/⟪ACT⟫_carry_acts.txt."""
    _carry('acts', 'tools/acts/%s.py' % PREV, 'tools/acts/%s.py' % ACT, *a)


def _carry(name, src_rel, dst_rel, *a):
    src = os.path.join(ROOT, *src_rel.split('/'))
    dst = os.path.join(ROOT, *dst_rel.split('/'))
    old = rd(src)
    if not old:
        sys.exit('### %s IS NOT THERE -- NOTHING CARRIED' % src_rel)
    if os.path.exists(dst) and 'again' not in a:
        sys.exit('### %s EXISTS -- NOTHING WRITTEN (give `again` to rewrite the carried form)' % dst_rel)
    # ### b754, Component 1, (R364)(3)(ii), tools/standing/ v1.34.0: the act's module and its worklist carried by the standing route, which
    # ### substitutes code alone (a cite in a comment or a docstring stands) and stubs what reads a ruling or an act's banks; every other
    # ### tool by the substitution as before
    sys.path.insert(0, T)
    sys.path.insert(0, os.path.join(T, 'standing'))
    import standing.carry as CR
    stubbed = []
    if name == 'acts':
        rul = [b for a_, b in SUBS if a_.startswith('R')]
        # ### v1.39.2 (v1390 T, 03:52:43Z): the four keys are fold.names' own tokens, which stub_check hands to fold in place of names(act);
        # ### built by chr() so the render, which replaces each token in a template line, leaves them standing (b771's copy holds them as typed)
        nm = dict((chr(0x27ea) + k_ + chr(0x27eb), v_) for k_, v_ in (('ACT', ACT), ('PREV', PREV), ('RUL', rul[0] if rul else ''), ('PRUL', rul[1] if len(rul) > 1 else '')))
        new, stubs = CR.carry_module(old, SUBS, ACT)
        new, res = CR.stub_check(ACT, new, stubs, nm=nm)
        bad = dict((k, v) for k, v in res.items() if v != 'COMPILES')
        if bad:
            sys.exit('### THE CARRIED MODULE`S TOOLS DO NOT ALL COMPILE WITH THE STUBS: %s -- NOTHING WRITTEN' % bad)
        stubbed = CR.stubs_in(new)
    elif name == 'worklist':
        new, _names = CR.carry_worklist(old, SUBS, ACT)
        compile(new, dst_rel, 'exec')
        stubbed = CR.stubs_in(new)
    else:
        new = substitute(old)
    # ### v1.35.1, (R366)(6), b755 (n) at 19 acts: each carried cite of an earlier act's bank the tree lacks, printed before any write of the act
    absent = CR.shifted_absent(old, new, ACT, lambda p_: os.path.exists(os.path.join(ROOT, *p_.split('/'))))
    # ### b764, (R374)(5) [K2], tools/standing/ v1.38.11: each cite the shift moved by a ferry's line or a row's letter, OWN where onto this
    # ### act's own ferry or rows, printed before any write of the act, so the scan's exception and its cites are read against this ruling
    moved = CR.shifted_cites(old, new, ACT) if hasattr(CR, 'shifted_cites') else []
    ol, nl_ = old.split(NL), new.split(NL)
    diff = udiff(ol, nl_, src_rel, dst_rel)
    spans = repair_spans(name)
    with open(dst + '.tmp', 'wb') as fh:
        fh.write(new.encode('utf-8'))
    os.replace(dst + '.tmp', dst)
    changed = sum(1 for l in diff if l.startswith('+') and not l.startswith('+++'))
    L = ['%s -- THE CARRY BY DIFF (data/b709_rules.txt row (1)): %s -> %s (%s)' % (ACT, src_rel, dst_rel, utc()), '',
         '### the previous act`s tool carried by the act names` substitution alone (%s); %d lines, %d lines changed by the substitution; the seat reads' % (
             ', '.join('%s -> %s' % s for s in SUBS), len(nl_), changed),
         '### the carried tool through the spans the previous act`s banks name for it (below) and this diff, by offset and limit, not whole.',
         '### THE SPANS data/%s_tool_repairs.txt AND data/%s_repairdiff_%s.txt NAME FOR THIS TOOL (the bank`s line ; the row or hunk header):' % (PREV, PREV, name)]
    L += ['  :%d ; %s' % s for s in spans] or ['  NONE: no repair of this tool at %s; the seat reads this diff`s hunks alone' % PREV]
    if name in ('acts', 'worklist'):
        L += ['', '### THE STUBS THE CARRY LEFT ((R364)(3)(ii), tools/standing/carry.py v1.34.0), each refusing itself when used until written for the act: %d' % len(stubbed)]
        L += ['  :%d %s' % s for s in stubbed]
    L += [''] + CR.absent_lines(absent)
    L += ([''] + CR.cite_lines(moved)) if hasattr(CR, 'cite_lines') else []
    L += ['', '### THE DIFF OF THE SUBSTITUTION, FROM autojunk=False OPCODES:'] + ['  ' + l for l in diff]
    L += ['', '### ### **CARRIED %s ; LINES %d ; CHANGED BY THE SUBSTITUTION %d ; REPAIR SPANS AT %s %d ; THE SEAT READS THE SPANS, NOT THE WHOLE.**' % (
        dst_rel, len(nl_), changed, PREV, len(spans))]
    p = os.path.join(D, '%s_carry_%s.txt' % (ACT, name))
    _membrane(p)
    with open(p + '.tmp', 'wb') as fh:
        fh.write((NL.join(L) + NL).encode('utf-8'))
    os.replace(p + '.tmp', p)
    print(NL.join(L[:6] + CR.absent_lines(absent) + (CR.cite_lines(moved) if hasattr(CR, 'cite_lines') else []) + L[-1:]))


def prune(name, start, end, *a):
    """`prune <name> <start prefix> <end prefix>`: the lines of tools/⟪ACT⟫_<name>.py from the one line starting with <start prefix> up to (not
    including) the one line starting with <end prefix> removed, the removal banked as a hunk in data/⟪ACT⟫_prune_<name>.txt (appended)."""
    dst = os.path.join(T, '%s_%s.py' % (ACT, name))
    L = rd(dst).split(NL)
    si = [i for i, l in enumerate(L) if l.startswith(start)]
    ei = [i for i, l in enumerate(L) if l.startswith(end)]
    if len(si) != 1 or len(ei) != 1 or ei[0] <= si[0]:
        sys.exit('### THE PRUNE MARKERS DO NOT NAME ONE SPAN (start %s, end %s) -- NOTHING WRITTEN' % (si, ei))
    s, e = si[0], ei[0]
    new = L[:s] + L[e:]
    with open(dst + '.tmp', 'wb') as fh:
        fh.write(NL.join(new).encode('utf-8'))
    os.replace(dst + '.tmp', dst)
    hunk = ['@@ -%d,%d +%d,0 @@ PRUNED (%s)' % (s + 1, e - s, s + 1, utc())] + ['-' + l for l in L[s:e]]
    p = os.path.join(D, '%s_prune_%s.txt' % (ACT, name))
    _membrane(p)
    prev = rd(p)
    head = '' if prev else ('%s -- THE PRUNES OF THE CARRIED tools/%s_%s.py: the previous act`s routes over its own objects, removed at carry time (data/b709_rules.txt row (1)); rows are hunks.' % (ACT, ACT, name) + NL + NL)
    with open(p + '.tmp', 'wb') as fh:
        fh.write((prev + head + NL.join(hunk) + NL + NL).encode('utf-8'))
    os.replace(p + '.tmp', p)
    print('  pruned tools/%s_%s.py :%d-:%d (%d lines, %r .. %r) ; banked in data/%s_prune_%s.txt' % (ACT, name, s + 1, e, e - s, start[:40], end[:40], ACT, name))


def repairdiff(name, *a):
    """`repairdiff <name>`: the carry-time repairs of tools/⟪ACT⟫_<name>.py as a diff against its carried form; a pruned span printed as its hunk
    header with its line count, every other change in full; written to data/⟪ACT⟫_repairdiff_<name>.txt."""
    old = substitute(rd(os.path.join(T, '%s_%s.py' % (PREV, name)))).split(NL)
    new = rd(os.path.join(T, '%s_%s.py' % (ACT, name))).split(NL)
    sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
    L = ['%s -- THE CARRY-TIME REPAIRS OF tools/%s_%s.py AS A DIFF: the carried form (tools/%s_%s.py with the act names substituted) against the file now (%s)' % (ACT, ACT, name, PREV, name, utc()), '',
         '--- tools/%s_%s.py (the carried form)' % (ACT, name), '+++ tools/%s_%s.py (now)' % (ACT, name)]
    n_del, n_ins, n_hunks = 0, 0, 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            continue
        n_hunks += 1
        L.append('@@ -%d,%d +%d,%d @@' % (i1 + 1, i2 - i1, j1 + 1, j2 - j1))
        if tag == 'delete' and i2 - i1 > 12:
            L.append('-  ### %d lines pruned (data/%s_prune_%s.txt), the first: %s' % (i2 - i1, ACT, name, old[i1][:100]))
            n_del += i2 - i1
            continue
        for l in old[i1:i2]:
            L.append('-' + l)
        for l in new[j1:j2]:
            L.append('+' + l)
        n_del += i2 - i1
        n_ins += j2 - j1
    L += ['', '### ### **HUNKS %d ; LINES REMOVED %d ; LINES ADDED %d.**' % (n_hunks, n_del, n_ins)]
    p = os.path.join(D, '%s_repairdiff_%s.txt' % (ACT, name))
    _membrane(p)
    with open(p + '.tmp', 'wb') as fh:
        fh.write((NL.join(L) + NL).encode('utf-8'))
    os.replace(p + '.tmp', p)
    print(NL.join(L[-1:]))


def spans(*a):
    names = [f[len(ACT) + 1:-3] for f in sorted(os.listdir(T)) if f.startswith(ACT + '_') and f.endswith('.py') and os.path.exists(os.path.join(D, '%s_carry_%s.txt' % (ACT, f[len(ACT) + 1:-3])))]
    L = ['%s -- THE CARRIED TOOLS AND THEIR READ SPANS (N3 of b709; data/b709_rules.txt row (1)) (%s)' % (ACT, utc()), '',
         '### rows are carried tools: the tool | the spans the previous act`s banks name | the substitution`s hunks (count) | the bank.']
    tot = 0
    for n in names:
        sp = repair_spans(n)
        bank = rd(os.path.join(D, '%s_carry_%s.txt' % (ACT, n)))
        hunks = sum(1 for l in bank.split(NL) if l.strip().startswith('@@'))
        tot += len(sp)
        L.append('  tools/%s_%s.py | spans %d | substitution hunks %d | data/%s_carry_%s.txt' % (ACT, n, len(sp), hunks, ACT, n))
    L += ['', '### ### **CARRIED TOOLS %d ; SPANS NAMED %d ; EACH CARRIED BY THE SUBSTITUTION AND BANKED BY ITS DIFF.**' % (len(names), tot)]
    p = os.path.join(D, '%s_carry_spans.txt' % ACT)
    _membrane(p)
    with open(p + '.tmp', 'wb') as fh:
        fh.write((NL.join(L) + NL).encode('utf-8'))
    os.replace(p + '.tmp', p)
    print(NL.join(L))


def spanlist(name, *a):
    """`spanlist <name>`: the new-side line ranges of the previous act's repairdiff bank for the tool (data/⟪PREV⟫_repairdiff_<name>.txt, its hunk
    headers `@@ -i,n +j,m @@`), merged where they touch within 3 lines -- the spans the carry reads in the carried file (the substitution keeps
    every line in place, so the previous act's new side is the carried file's numbering before this act's own repairs). Print only."""
    hs = []
    for l in rd(os.path.join(D, '%s_repairdiff_%s.txt' % (PREV, name))).split(NL):
        m = re.match(r'^@@ -\d+,\d+ \+(\d+),(\d+) @@', l)
        if m and int(m.group(2)) > 0:
            hs.append([int(m.group(1)), int(m.group(1)) + int(m.group(2)) - 1])
    merged = []
    for s, e in sorted(hs):
        if merged and s <= merged[-1][1] + 3:
            merged[-1][1] = max(merged[-1][1], e)
        else:
            merged.append([s, e])
    print('  %s: hunks %d ; spans %d ; lines %d' % (name, len(hs), len(merged), sum(e - s + 1 for s, e in merged)))
    print('  ' + ' '.join(':%d-:%d' % (s, e) for s, e in merged))


if __name__ == '__main__':
    fn = {'carry': carry, 'acts': acts, 'spans': spans, 'prune': prune, 'repairdiff': repairdiff, 'spanlist': spanlist}.get(sys.argv[1] if len(sys.argv) > 1 else '')
    if fn is None:
        print('usage: ⟪ACT⟫_carry.py carry <name> [again] | acts [again] | prune <name> <start prefix> <end prefix> | repairdiff <name> | spans')
        sys.exit(2)
    fn(*sys.argv[2:])
