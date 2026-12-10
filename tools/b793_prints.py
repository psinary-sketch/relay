"""b793 (R403)(5)(d), (6): THE AXIOM PRINTS OF EVERY CITED NAME, IN (P)'S FORM, as b785's bank: "<name>: axioms <profile>, <kernel> at
<commit>, run <id>; read at <file> :<line>", the profile the print's own list ("none" where it reads "does not depend on any axioms"), the
file and line the declaration's at the newest tag as the re-pin table (data/b793_repin_rows.json) read them.

  (5) SIDE-explicit-formula, SIDE-kernel, SIDE-lv-conservation, in turn: each kernel's section from its print run's read row (the last read
      row of that kernel in data/b793_dispatch_rows.json, its verdict KERNEL) and the run's downloaded axioms file; one line for each name
      the table cites in that kernel; the names the act added to the list (the list at the run's commit against the list at the newest tag)
      named in the head. A kernel with no read row yet: its section says so, and no line is written for it.
  (6)(a) SIDE-fano-darkness: data/b783_axiom_prints.txt :161 to :165 copied as read, with the tag's peel at the remote from one ls-remote.
  (6)(b) SIDE-compression: data/b793_compression_prints.txt, the seat's build's axioms output, where it stands.
  (6)(c) SIDE-simplicity: its run's read row where one stands, else the hand-read lines of data/b793_banked_prints.json.
  (6)(d) each other kernel: data/b793_banked_prints.json, the seat's hand read of a banked print at the newest tag's commit for each cited
      name, or the words NO BANKED PRINT AT THE TAG; the count of names with none, by kernel.

  python -X utf8 -u tools/b793_prints.py dry      prints the bank; writes nothing
  python -X utf8 -u tools/b793_prints.py write    writes data/b793_axiom_prints.txt whole (by a scratch name moved over it)
Read only of every repository; one ls-remote for SIDE-fano-darkness where its section is written; no folder of the host printed.
"""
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
for p_ in (T, os.path.join(T, 'standing')):
    if p_ not in sys.path:
        sys.path.insert(0, p_)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b770_controls as B   # noqa: E402  (its pure readers: axioms_of)

NL = '\n'
RUNS, RUNS_ROLE = 'D:/b793-runs', 'RUNS'
STANDARD = ('propext', 'Classical.choice', 'Quot.sound')
FIVE = ('SIDE-explicit-formula', 'SIDE-kernel', 'SIDE-lv-conservation')
KEY = {'SIDE-explicit-formula': 'ef', 'SIDE-kernel': 'sk', 'SIDE-lv-conservation': 'lv', 'SIDE-simplicity': 'sm'}
LIST = {'SIDE-explicit-formula': 'print_targets.txt', 'SIDE-lv-conservation': 'print_targets.txt', 'SIDE-kernel': '.github/workflows/build-module.yml',
        'SIDE-simplicity': 'print_targets.txt'}
OUT = os.path.join(D, 'b793_axiom_prints.txt')


def git(repo, *a):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True)
    return r.stdout.decode('utf-8', 'replace') if r.returncode == 0 else ''


def jload(name, default):
    p = os.path.join(D, name)
    return json.load(io.open(p, encoding='utf-8')) if os.path.exists(p) else default


def profile(a):
    return 'none' if a == () else '[%s]' % ', '.join(a)


def listed(k, rev):
    """the names a kernel's print list carries at rev: print_targets.txt's names (a module first where the line has two fields or more), or
    the workflow's #print axioms lines and its table's names (SIDE-kernel)."""
    t = git('D:/' + k, 'show', '%s:%s' % (rev, LIST[k]))
    out = []
    if LIST[k].endswith('.yml'):
        out += re.findall(r'#print axioms (\S+)', t)
        m = re.search(r"cat > out/prints/table\.txt <<'EOF'\n(.*?)\n\s*EOF", t, re.S)
        for l in (m.group(1).split(NL) if m else []):
            out += l.split()[1:]
    else:
        for l in t.replace('\r', '').split(NL):
            f = l.split()
            if f and not f[0].startswith('#'):
                out += f[1:] if len(f) > 1 else f
    return out


def cited(rows, k):
    """[(full, path, line)] the names the table cites in kernel k, each once, with its place at the newest tag."""
    seen, out = set(), []
    for d in rows:
        if d['kernel'] == k and d['full'] not in seen:
            seen.add(d['full'])
            out.append((d['full'], d.get('new_path'), d.get('new_line')))
    return sorted(out)


def kernel_section(k, rows, newest, drows):
    """(lines, counts) for one of the three kernels, or SIDE-simplicity where it has a read row."""
    reads = [r for r in drows if r.get('kind') == 'read' and r.get('kernel') == k]
    disp = [r for r in drows if r.get('kind') == 'dispatch' and r.get('kernel') == k]
    nb = newest.get(k) or {}
    names = cited(rows, k)
    L = []
    if not reads:
        L.append('## %s: NO RUN READ YET -- no line written for its %d cited names' % (k, len(names)))
        return L, dict(cited=len(names), printed=0, within=0, outside=0, missing=len(names), read=False)
    r = reads[-1]
    d = [x for x in disp if int(x.get('run') or 0) == int(r['run'])]
    sha = (d[0]['sha'] if d else r.get('built_ref')) or ''
    art = os.path.join(RUNS, '%s-%s' % (KEY[k], r['run']), 'build-module-%s' % r['run'])
    axt = B._f(art, 'axioms.txt')
    ax = B.axioms_of(axt)
    base = nb.get('commit') or ''
    added = [x for x in listed(k, sha) if x not in set(listed(k, base))] if sha and base else []
    L.append('## %s, %s: dispatch %s (item %s), run %s, at %s on %s; the newest tag %s at %s' % (
        k, '(5)' if k in FIVE else '(6)(c)', r.get('n'), r.get('item'), r['run'], sha[:8], r.get('at_ref'), nb.get('tag'), base[:8]))
    L.append('  THE READ: verdict %s ; build exit %s ; the ref built %s ; the axioms print %s ; the axioms file %s lines, sha256 %s ; sorryAx %s' % (
        r.get('verdict'), r.get('build_exit'), 'EQUAL' if r.get('built_equal') else 'NOT EQUAL', r.get('axioms_print'), r.get('axioms_file_lines'),
        (r.get('axioms_sha256') or '')[:16], 'present' if r.get('sorryAx') else 'absent'))
    L.append('  THE NAMES THE ACT ADDED TO THE PRINT LIST (%s at %s against the tag`s %s): %d -- %s' % (LIST[k], sha[:8], base[:8], len(added), ', '.join(added) or 'NONE'))
    L.append('  THE CITED NAMES, ONE LINE EACH (%d):' % len(names))
    c = dict(cited=len(names), printed=0, within=0, outside=0, missing=0, read=True)
    for n, path, line in names:
        a = ax.get(n)
        place = '%s :%s' % (path, line) if path else 'no place read at the tag'
        if a is None:
            c['missing'] += 1
            L.append('    %s: NO AXIOMS LINE in run %s, %s at %s; read at %s' % (n, r['run'], k, sha[:8], place))
            continue
        c['printed'] += 1
        out = set(a) - set(STANDARD)
        c['within' if not out else 'outside'] += 1
        L.append('    %s: axioms %s, %s at %s, run %s; read at %s%s' % (n, profile(a), k, sha[:8], r['run'], place, '' if not out else '  ### OUTSIDE THE STANDARD THREE: %s' % ', '.join(sorted(out))))
    return L, c


def fano_section():
    L = ['## SIDE-fano-darkness, (6)(a): the tag read at the remote, the five prints copied from data/b783_axiom_prints.txt :161 to :165 as read']
    r = subprocess.run(['git', '-C', 'D:/SIDE-fano-darkness', 'ls-remote', 'origin', 'refs/tags/v0.1.0', 'refs/tags/v0.1.0^{}', 'refs/heads/main'], capture_output=True, text=True)
    refs = dict((l.split('\t')[1], l.split('\t')[0]) for l in r.stdout.split(NL) if '\t' in l)
    L.append('  THE TAG AT THE REMOTE: v0.1.0 object %s, peeled %s ; main %s%s' % (refs.get('refs/tags/v0.1.0', '-')[:8], refs.get('refs/tags/v0.1.0^{}', '-')[:8],
                                                                                   refs.get('refs/heads/main', '-')[:8], '' if r.returncode == 0 else ' ; THE REMOTE READ REFUSED'))
    b = io.open(os.path.join(D, 'b783_axiom_prints.txt'), encoding='utf-8').read().split(NL)
    L += [b[i - 1] for i in range(161, 166)]
    ok = r.returncode == 0 and refs.get('refs/tags/v0.1.0^{}', '').startswith('0f6ce5b1')
    return L, dict(cited=5, printed=5, copied=True, tag_at_remote=ok)


def banked_section(k, bank, rows, newest):
    """(6)(b)-(d): the seat's hand-read lines from data/b793_banked_prints.json for kernel k."""
    names = cited(rows, k)
    nb = newest.get(k) or {}
    e = bank.get(k) or {}
    L = ['## %s, (6): the newest tag %s at %s ; %s' % (k, nb.get('tag'), (nb.get('commit') or '')[:8], e.get('_how', 'the seat`s read of the banked prints'))]
    none = 0
    for n, path, line in names:
        v = e.get(n)
        if v:
            none += v.startswith('NO BANKED PRINT AT THE TAG')   # ### a hand-read line with the words counts as none
            L.append('    %s: %s' % (n, v))
        else:
            none += 1
            L.append('    %s: NO BANKED PRINT AT THE TAG ; read at %s :%s' % (n, path, line))
    return L, dict(cited=len(names), none=none)


def main(argv):
    if argv not in (['dry'], ['write']):
        print(__doc__)
        return 2
    J = jload('b793_repin_rows.json', {})
    rows, newest = J.get('rows', []), J.get('newest', {})
    drows = jload('b793_dispatch_rows.json', [])
    bank = jload('b793_banked_prints.json', {})
    H = ['b793 -- (R403)(5)(d), (6): THE AXIOM PRINTS OF EVERY CITED NAME, IN (P)`S FORM (tools/b793_prints.py, %s)' % time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), '',
         '### Each line "<name>: axioms <profile>, <kernel> at <commit>, run <id>; read at <file> :<line>", the profile the print`s own list, "none" where',
         '### the print reads "does not depend on any axioms"; the file and line the declaration`s at the newest tag as data/b793_repin_rows.json read them.',
         '### The runs read from their downloaded artifacts under RUNS on the data volume. No tag is cut by this tool.', '']
    counts = {}
    for k in FIVE:
        L, c = kernel_section(k, rows, newest, drows)
        H += L + ['']
        counts[k] = c
    # ### b793 (2)(af): (6) one kernel in turn -- a section is written for each kernel data/b793_banked_prints.json's _order names, in that
    # ### order, and for no other, so each kernel's section is appended, committed and pushed before the next is begun.
    sixth = [x for x in bank.get('_order', []) if x not in FIVE and x in newest]
    if sixth:
        for k in sixth:
            if k == 'SIDE-fano-darkness':
                L, c = fano_section()
            elif k == 'SIDE-simplicity' and any(r.get('kind') == 'read' and r.get('kernel') == k for r in drows):
                L, c = kernel_section(k, rows, newest, drows)
            else:
                L, c = banked_section(k, bank, rows, newest)
            H += L + ['']
            counts[k] = c
    else:
        H += ['## (6): NOT YET READ -- the other kernels` sections are written when (6) is read', '']
    tot_out = sum(c.get('outside', 0) for c in counts.values())
    tot_miss = sum(c.get('missing', 0) for k, c in counts.items() if k in FIVE and c.get('read'))   # ### a kernel not yet read is counted NO RUN READ, not missing
    H.append('## THE COUNT BY KERNEL: ' + ' ; '.join('%s %s' % (k, ', '.join('%s %s' % kv for kv in sorted(c.items()))) for k, c in counts.items()))
    H.append('### ### **b793 THE AXIOM PRINTS: %s ; OUTSIDE THE STANDARD THREE %d ; NO AXIOMS LINE IN THE THREE %d.**' % (
        ' ; '.join('%s %s' % (k, ('%d of %d printed' % (c['printed'], c['cited'])) if 'printed' in c and c.get('read', True) else
                                ('%d cited, %d with no banked print' % (c['cited'], c.get('none', 0)) if 'none' in c else 'NO RUN READ'))
                   for k, c in counts.items()), tot_out, tot_miss))
    text = NL.join(H) + NL
    # ### b793 defect: a pushed bank takes appends only (tools/push_gated.sh's pushcheck refused a whole rewrite at 11:54:05Z). The bank is
    # ### built on its pushed form at the relay's origin/main: where that stands, each kernel's section not yet in it is appended with a
    # ### foot of its own, and nothing above it changes.
    pushed = subprocess.run(['git', '-C', RELAY, 'show', 'origin/main:data/b793_axiom_prints.txt'], capture_output=True)
    if pushed.returncode == 0 and pushed.stdout:
        base = pushed.stdout.decode('utf-8').replace('\r', '')
        secs, cur = [], None
        for l in H:
            if l.startswith('## ') and not l.startswith('## THE COUNT') and not l.startswith('## (6): NOT YET READ'):
                cur = [l]
                secs.append(cur)
            elif l.startswith('## THE COUNT') or l.startswith('### ### **'):
                cur = None
            elif cur is not None:
                cur.append(l)
        add = [s for s in secs if s[0].split(':')[0] not in [b.split(':')[0] for b in base.split(NL) if b.startswith('## ')]]
        text = base
        for s in add:
            k = s[0][3:].split(',')[0]
            text += NL.join(['### appended %s by tools/b793_prints.py: the section of %s; every line above stands as pushed' % (
                time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), k)] + [x for x in s if x != ''] + ['']) + NL
        if add:
            text += NL.join(H[-2:]) + NL
    if argv == ['write']:
        with io.open(OUT + '.tmp', 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(text)
        os.replace(OUT + '.tmp', OUT)
        print('written data/b793_axiom_prints.txt, %d lines' % text.count(NL))
    print(NL.join(H[-3:]) if argv == ['write'] else text)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
