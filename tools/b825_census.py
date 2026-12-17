"""tools/b825_census.py -- (R435)(2)(dm), (4)(c), [T](3), [T](4)(iii): THE CENSUS OF THE CHAIN FOR THE CRITERION AT L(s, psi), A BANK AND NO LEAN.

One new tool under this act's name, committed before its run. It LISTS the declarations and their lengths from the files at the tag v0.61
(git show v0.61:<path> in SIDE-explicit-formula, nothing read from the working tree), and SAYS OF NO ROW WHAT ITS COLUMN IS: the column of
each row, (A), (B), (C) or (D), with READ WHOLE or READ AT ITS USES OF THE FORM and the row's phrase, is the seat's own read, entered by the
seat in data/b825_census_columns.json and copied here as entered; the closing parts (the classical replacements of the (C) rows, the price
in acts and lines, the three sentences) are the seat's, entered in data/b825_census_seat.json and copied as entered.

THE FILES ([T](3)): FamShape.lean, FamCont.lean, FamBound.lean, FamGrowth.lean, FamRealAxis.lean, FamLead.lean, FamZeros.lean,
FamCount.lean, FamLogDeriv.lean (Schema/ZQ/), the files of Schema/ZQ/EF whose names open with Fam, and every other file of the import
closure between FamShape.lean and Criterion/Criterion.lean (a module Criterion.lean reaches by imports and that itself reaches FamShape.lean).

usage:
  list                 the file set, the declarations with file, line, kind, name, length; [T](4)(iii) the list set against the print list
                       for the same files; writes data/b825_census_list.json (mode x: a standing list is not written over)
  write                joins the list with the seat's columns and closing; writes data/b825_census.txt and data/b825_census.json
  control              planted cases on the parser, the closure and the join; --bank appends to data/b825_census_control.txt
"""
import io, json, os, re, subprocess, sys

KERNEL = 'D:/SIDE-explicit-formula'
TAG = 'v0.61'
RELAY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(RELAY, 'data')
LIST = os.path.join(D, 'b825_census_list.json')
COLS = os.path.join(D, 'b825_census_columns.json')
SEAT = os.path.join(D, 'b825_census_seat.json')
OUT_TXT = os.path.join(D, 'b825_census.txt')
OUT_JSON = os.path.join(D, 'b825_census.json')
CONTROL_BANK = os.path.join(D, 'b825_census_control.txt')
NL = '\n'
ROOT_MOD = 'SIDEExplicitFormula.Schema.ZQ.Criterion.Criterion'
SHAPE_MOD = 'SIDEExplicitFormula.Schema.ZQ.FamShape'
NAMED = ['FamShape', 'FamCont', 'FamBound', 'FamGrowth', 'FamRealAxis', 'FamLead', 'FamZeros', 'FamCount', 'FamLogDeriv']
COLUMNS = ('A', 'B', 'C', 'D')
READS = ('READ WHOLE', 'READ AT ITS USES OF THE FORM')
KINDS = ('theorem', 'lemma', 'def', 'abbrev', 'structure', 'class', 'instance', 'inductive', 'opaque', 'axiom')
DECL = re.compile(r'^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|nonrec|partial|unsafe)\s+)*(' + '|'.join(KINDS) +
                  r')\b\s*([^\s:({\[]*)')
IMPORT = re.compile(r'^import\s+(\S+)')


def git(*a):
    r = subprocess.run(['git', '-C', KERNEL] + list(a), capture_output=True)
    if r.returncode != 0:
        sys.exit('### git %s: %s' % (' '.join(a[:2]), r.stderr.decode('utf-8', 'replace')[:200]))
    return r.stdout.decode('utf-8')


def mod_path(m):
    return m.replace('.', '/') + '.lean'


def path_mod(p):
    return p[:-5].replace('/', '.')


def show(path, cache={}):
    if path not in cache:
        r = subprocess.run(['git', '-C', KERNEL, 'show', '%s:%s' % (TAG, path)], capture_output=True)
        cache[path] = r.stdout.decode('utf-8').replace('\r', '') if r.returncode == 0 else None
    return cache[path]


def imports_of(text):
    return [m.group(1) for m in (IMPORT.match(l) for l in text.split(NL)) if m]


def closure_between(src_of, root, shape):
    """the modules root reaches by imports (root included) that themselves reach shape (shape included). Pure over src_of(m) -> text|None."""
    seen, order, stack = set(), [], [root]
    while stack:
        m = stack.pop()
        if m in seen or not m.startswith('SIDEExplicitFormula.'):
            continue
        t = src_of(m)
        if t is None:
            continue
        seen.add(m)
        order.append(m)
        stack.extend(imports_of(t))
    memo = {}

    def reaches(m, path=()):
        if m == shape:
            return True
        if m in memo:
            return memo[m]
        if m in path:
            return False
        t = src_of(m)
        r = bool(t) and any(reaches(x, path + (m,)) for x in imports_of(t) if x.startswith('SIDEExplicitFormula.'))
        memo[m] = r
        return r
    return sorted(m for m in seen if reaches(m))


def decls(text):
    """the declarations of a file: (line, kind, short name, full name, length). The length runs from the declaration's first line (its doc
    comment where one opens on the lines just above, or an `open ... in` line) to its last non-blank line before the next declaration's first
    line, a namespace or section line, or the file's end. Pure."""
    L = text.split(NL)
    ns, rows, starts = [], [], []
    in_block = 0
    for i, l in enumerate(L):
        s = l.strip()
        if in_block:
            in_block += l.count('/-') - l.count('-/')
            continue
        if s.startswith('/-') and not s.startswith('/--'):
            in_block = l.count('/-') - l.count('-/')
            continue
        m = re.match(r'^namespace\s+(\S+)', l)
        if m:
            ns.append(m.group(1))
            starts.append((i, None))
            continue
        m = re.match(r'^end\s+(\S+)', l)
        if m and ns and ns[-1] == m.group(1):
            ns.pop()
            starts.append((i, None))
            continue
        if re.match(r'^(section|end)\b', l):
            starts.append((i, None))
            continue
        m = DECL.match(l)
        if m and m.group(2):
            first = i
            j = i - 1
            while j >= 0 and (L[j].startswith('open ') and L[j].rstrip().endswith(' in') or L[j].startswith('@[')):
                first = j
                j -= 1
            if j >= 0 and L[j].rstrip().endswith('-/'):
                k = j
                while k >= 0 and not L[k].lstrip().startswith('/--'):
                    k -= 1
                if k >= 0:
                    first = k
                    j = k - 1
                    while j >= 0 and (L[j].startswith('open ') and L[j].rstrip().endswith(' in') or L[j].startswith('@[')):
                        first = j
                        j -= 1
            name = m.group(2)
            full = '.'.join(ns + [name]) if not name.startswith('_root_.') else name[len('_root_.'):]
            rows.append(dict(line=i + 1, first=first + 1, kind=m.group(1), name=name, full=full))
            starts.append((first, len(rows) - 1))
    bounds = sorted(set(s for s, _ in starts) | {len(L)})
    for r in rows:
        nxt = min(b for b in bounds if b > r['line'] - 1)
        end = nxt - 1
        while end >= r['first'] and not L[end].strip():
            end -= 1
        r['length'] = end - (r['first'] - 1) + 1
    return rows


def file_set():
    allf = git('ls-tree', '-r', '--name-only', TAG, 'SIDEExplicitFormula/Schema/ZQ/').split(NL)
    named = ['SIDEExplicitFormula/Schema/ZQ/%s.lean' % n for n in NAMED]
    ef = sorted(p for p in allf if re.match(r'^SIDEExplicitFormula/Schema/ZQ/EF/Fam[^/]*\.lean$', p))
    between = [mod_path(m) for m in closure_between(lambda m: show(mod_path(m)), ROOT_MOD, SHAPE_MOD)]
    out, why = [], {}
    for p in named + ef + between:
        if p not in why:
            out.append(p)
            why[p] = []
        why[p].append('named' if p in named else 'EF Fam' if p in ef else 'closure')
    for p in between:
        if 'closure' not in why[p]:
            why[p].append('closure')
    return out, why


def print_names():
    t = show('print_targets.txt') or ''
    return set(l.strip() for l in t.split(NL) if l.strip() and not l.strip().startswith('#'))


def cmd_list():
    files, why = file_set()
    missing = [p for p in files if show(p) is None]
    if missing:
        sys.exit('### FILES NOT AT THE TAG: %s' % missing)
    rows = []
    for p in files:
        for r in decls(show(p)):
            r.update(file=p.replace('SIDEExplicitFormula/', ''))
            rows.append(r)
    pn = print_names()
    names = set(r['full'] for r in rows)
    prefixes = set()
    for r in rows:
        prefixes.add(r['full'].rsplit('.', 1)[0] if '.' in r['full'] else '')
    thm = set(r['full'] for r in rows if r['kind'] in ('theorem', 'lemma'))
    in_print_of_files = set()
    for n in pn:
        for r in rows:
            if n == r['full']:
                in_print_of_files.add(n)
    print('## THE FILE SET at %s (%d files): the named %d, the EF Fam files %d, the closure between FamShape and Criterion %d' % (
        TAG, len(files), sum('named' in why[p] for p in files), sum('EF Fam' in why[p] for p in files), sum('closure' in why[p] for p in files)))
    for p in files:
        t = show(p)
        print('  %-58s %5d lines  %3d declarations  (%s)' % (p.replace('SIDEExplicitFormula/', ''), len(t.rstrip(NL).split(NL)),
                                                            sum(1 for r in rows if r['file'] == p.replace('SIDEExplicitFormula/', '')), ', '.join(why[p])))
    lines = sum(r['length'] for r in rows)
    print('## THE DECLARATIONS: %d rows, %d lines in their lengths ; theorems %d, defs %d, other kinds %d' % (
        len(rows), lines, len(thm), sum(r['kind'] in ('def', 'abbrev') for r in rows), sum(r['kind'] not in ('theorem', 'lemma', 'def', 'abbrev') for r in rows)))
    only_list = sorted(thm - pn)
    only_print = sorted(n for n in pn if any(n.startswith(f + '.') for f in ('SIDEExplicitFormula.Schema.ZQFamily',)) and n not in names
                        and n.rsplit('.', 1)[0] in prefixes)
    print('## [T](4)(iii) THE CONTROL: the tool`s theorems set against the print list at %s for the same files: theorems listed %d ; in the '
          'print list %d ; theorems in the list and not in the print list %d ; names of the print list under the files` namespaces and not in '
          'the list %d' % (TAG, len(thm), len(thm & pn), len(only_list), len(only_print)))
    for n in only_list[:400]:
        print('    LIST ONLY  %s' % n)
    for n in only_print[:400]:
        print('    PRINT ONLY %s' % n)
    with io.open(LIST, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(json.dumps(dict(tag=TAG, rev=git('rev-parse', TAG + '^{commit}').strip(), files=[dict(path=p.replace('SIDEExplicitFormula/', ''),
             why=why[p], lines=len(show(p).rstrip(NL).split(NL))) for p in files], rows=rows,
             control=dict(theorems=len(thm), in_print=len(thm & pn), list_only=only_list, print_only=only_print)), indent=1, ensure_ascii=False) + NL)
    print('written data/b825_census_list.json')


def join(rows, cols):
    """each row with the seat's entry, keyed file:name; rows with none are UNPLACED, entries naming no row are STRAY. Pure."""
    out, used = [], set()
    for r in rows:
        k = '%s:%s' % (r['file'], r['name'])
        c = cols.get(k)
        rr = dict(r)
        if c and c.get('col') in COLUMNS and c.get('read') in READS:
            rr.update(col=c['col'], read=c['read'], note=c.get('note', ''))
            used.add(k)
        else:
            rr.update(col=None, read=None, note=(c or {}).get('note', ''))
            if c:
                used.add(k)
        out.append(rr)
    stray = sorted(set(cols) - used)
    return out, stray


def cmd_write():
    lst = json.load(io.open(LIST, encoding='utf-8'))
    cols = json.load(io.open(COLS, encoding='utf-8'))
    seat = json.load(io.open(SEAT, encoding='utf-8')) if os.path.exists(SEAT) else {}
    rows, stray = join(lst['rows'], cols)
    tot = {c: [0, 0] for c in COLUMNS}
    unplaced = [r for r in rows if not r['col']]
    for r in rows:
        if r['col']:
            tot[r['col']][0] += 1
            tot[r['col']][1] += r['length']
    lines = sum(r['length'] for r in rows)
    reached = sorted(set(r['file'] for r in rows if r['col']))
    not_reached = [f['path'] for f in lst['files'] if f['path'] not in reached]
    L = ['b825 -- THE CENSUS OF THE CHAIN FOR THE CRITERION AT L(s, psi), (R435)(4)(c), [T](3): A BANK AND NO LEAN', '',
         '### the declarations and their lengths listed by tools/b825_census.py list from the files at %s (%s), data/b825_census_list.json;' % (
             lst['tag'], lst['rev'][:8]),
         '### the column of each row, its read and its phrase are the seat`s, entered in data/b825_census_columns.json and copied here as entered;',
         '### the closing parts are the seat`s, entered in data/b825_census_seat.json. The tool says of no row what its column is.', '',
         '## THE FILES (%d)' % len(lst['files'])]
    for f in lst['files']:
        L.append('  %-58s %5d lines (%s)%s' % (f['path'], f['lines'], ', '.join(f['why']), '' if f['path'] in reached else '  NOT REACHED'))
    L += ['', '## [T](4)(iii) THE CONTROL, BEFORE THE READ: theorems listed %d ; in the print list %d ; listed and not printed %d ; printed under the '
          'files` namespaces and not listed %d' % (lst['control']['theorems'], lst['control']['in_print'], len(lst['control']['list_only']),
                                                   len(lst['control']['print_only'])), '',
          '## THE ROWS: file :line kind name (length) | column | read | phrase']
    for r in rows:
        L.append('  %s :%d %s %s (%d) | %s | %s | %s' % (r['file'], r['line'], r['kind'], r['name'], r['length'], r['col'] or 'UNPLACED',
                                                       r['read'] or '-', r['note']))
    L += ['', '## THE TOTALS: rows %d, lines %d' % (len(rows), lines)]
    for c in COLUMNS:
        L.append('  (%s) rows %d, lines %d%s' % (c, tot[c][0], tot[c][1], '' if not lines else ' (%.1f%% of the lines)' % (100.0 * tot[c][1] / lines)))
    L.append('  UNPLACED (the rows the seat could place in no column) %d, lines %d' % (len(unplaced), sum(r['length'] for r in unplaced)))
    L.append('  (A) and (B) together: lines %d of %d' % (tot['A'][1] + tot['B'][1], lines))
    L.append('  the files not reached: %s' % (', '.join(not_reached) or 'none'))
    L.append('  entries naming no row (stray): %d %s' % (len(stray), stray[:10]))
    if seat.get('rule'):
        L.append('  %s' % seat['rule'])
    L += ['', '## THE ROWS OF COLUMN (C), AGAIN TOGETHER, EACH WITH THE CLASSICAL ARGUMENT THE SEAT WOULD PUT IN ITS PLACE']
    repl = seat.get('replacements', {})
    for r in rows:
        if r['col'] == 'C':
            k = '%s:%s' % (r['file'], r['name'])
            L.append('  %s :%d %s (%d) -- %s' % (r['file'], r['line'], r['name'], r['length'], r['note']))
            L.append('      IN ITS PLACE: %s' % repl.get(k, 'NOT KNOWN AT THIS SEAT'))
    L += ['', '## THE SEAT`S PRICE FOR THE BUILD OF [T](3)', '  %s' % seat.get('price', 'NOT ENTERED'), '',
          '## THE THREE SENTENCES']
    for i, key in enumerate(('zero_at_0_or_1', 'strip_edge', 'recursion_start'), 1):
        L.append('  (%d) %s' % (i, seat.get(key, 'NOT ENTERED')))
    L += ['', '### ### **THE CENSUS: ROWS %d ; LINES %d ; (A) %d ; (B) %d ; (C) %d ; (D) %d ; UNPLACED %d ; FILES NOT REACHED %d ; STRAY %d.**' % (
        len(rows), lines, tot['A'][1], tot['B'][1], tot['C'][1], tot['D'][1], len(unplaced), len(not_reached), len(stray))]
    with io.open(OUT_TXT + '.tmp', 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(NL.join(L) + NL)
    os.replace(OUT_TXT + '.tmp', OUT_TXT)
    with io.open(OUT_JSON + '.tmp', 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(json.dumps(dict(tag=lst['tag'], rev=lst['rev'], rows=rows, totals={c: dict(rows=tot[c][0], lines=tot[c][1]) for c in COLUMNS},
                                 unplaced=len(unplaced), lines=lines, not_reached=not_reached, stray=stray, seat=seat), indent=1, ensure_ascii=False) + NL)
    os.replace(OUT_JSON + '.tmp', OUT_JSON)
    print(L[-1])
    print('written data/b825_census.txt and data/b825_census.json')


def cmd_control(*a):
    out = []

    def put(label, ok, got):
        out.append((label, ok, got))
        print('  %s %s -- %s' % ('AS WANTED' if ok else 'NOT AS WANTED', label, got))
    src = ('/-\nhead\n-/\nimport X\nnamespace A\nnamespace B\n\n/-- doc\nmore -/\ntheorem t1 (x : Nat) : x = x := by\n  rfl\n\n'
           '@[simp] theorem t2 : True := trivial\n\nopen Foo in\n/-- d -/\nnoncomputable def f : Nat := 1\n\n'
           'structure S where\n  a : Nat\n\nend B\ntheorem t3 : True := trivial\nend A\n')
    ds = decls(src)
    put('the parser: names, kinds and full names', [(d['name'], d['kind'], d['full']) for d in ds] == [
        ('t1', 'theorem', 'A.B.t1'), ('t2', 'theorem', 'A.B.t2'), ('f', 'def', 'A.B.f'), ('S', 'structure', 'A.B.S'), ('t3', 'theorem', 'A.t3')],
        [(d['name'], d['full']) for d in ds])
    put('the parser: lengths with the doc comment, the attribute and the open-in line, trailing blanks cut',
        [d['length'] for d in ds] == [4, 1, 3, 2, 1], [d['length'] for d in ds])
    put('the parser: a declaration word inside a block comment is not a row', len(decls('/-\ntheorem x : True := trivial\n-/\n')) == 0, 0)
    srcs = {'R': 'import M1\nimport M2\n', 'M1': 'import S\n', 'M2': 'import Z\n', 'S': '', 'Z': ''}
    cl = closure_between(lambda m: srcs.get(m.replace('SIDEExplicitFormula.', '')),
                         'SIDEExplicitFormula.R', 'SIDEExplicitFormula.S')
    srcs2 = {k: v.replace('import ', 'import SIDEExplicitFormula.') for k, v in srcs.items()}
    cl = closure_between(lambda m: srcs2.get(m.replace('SIDEExplicitFormula.', '')), 'SIDEExplicitFormula.R', 'SIDEExplicitFormula.S')
    put('the closure: the root and the module between, the shape itself, not the branch that misses the shape',
        cl == ['SIDEExplicitFormula.M1', 'SIDEExplicitFormula.R', 'SIDEExplicitFormula.S'], cl)
    rows = [dict(file='F', name='a', length=3), dict(file='F', name='b', length=2)]
    j, stray = join(rows, {'F:a': dict(col='B', read='READ WHOLE', note='x'), 'F:z': dict(col='A', read='READ WHOLE'),
                           'F:b': dict(col='Q', read='READ WHOLE')})
    put('the join: an entry copied, a column outside A to D left UNPLACED, an entry naming no row STRAY',
        [r['col'] for r in j] == ['B', None] and stray == ['F:z'], ([r['col'] for r in j], stray))
    good = sum(1 for _, ok, _ in out if ok)
    print('### ### **THE CONTROLS: CASES %d ; AS WANTED %d.**' % (len(out), good))
    if '--bank' in a:
        prior = io.open(CONTROL_BANK, encoding='utf-8').read() if os.path.exists(CONTROL_BANK) else (
            'b825 -- THE CONTROLS OF tools/b825_census.py, appended by its control --bank' + NL)
        with io.open(CONTROL_BANK + '.tmp', 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(prior.rstrip(NL) + NL + NL + NL.join('  %s %s -- %s' % ('AS WANTED' if ok else 'NOT AS WANTED', l, g) for l, ok, g in out)
                     + NL + '### ### **THE CONTROLS: CASES %d ; AS WANTED %d.**' % (len(out), good) + NL)
        os.replace(CONTROL_BANK + '.tmp', CONTROL_BANK)
        print('appended to data/b825_census_control.txt')
    sys.exit(0 if good == len(out) else 1)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['list']:
        cmd_list()
    elif a[:1] == ['write']:
        cmd_write()
    elif a[:1] == ['control']:
        cmd_control(*a[1:])
    else:
        sys.exit(__doc__)
