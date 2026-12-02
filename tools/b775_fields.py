# -*- coding: utf-8 -*-
"""b775, (R385)(4)(b): THE FIELDS OF THE EDITIONS. This form carries the route that reads, for each row of each Correspondence, the
axiom print at its tag, and its controls; the route that fills the fields is added by a later commit, before its first run.

  python -X utf8 -u tools/b775_fields.py reach [--bank]     each principal name of data/b775_rows.json read against the print at its tag
  python -X utf8 -u tools/b775_fields.py controls           the planted controls, each naming the one outcome it plants

(4)(b) as written: "the axiom profile, read for each row from the print at its tag (data/b774_axiom_prints.txt for the statements b774
landed, the tag's build record for the others), a row whose profile differs saying so in its Status cell ... A field the seat cannot
fill from a bank stays as its marker, and the closing lists it."

THE PRINTS READ. For SIDE-explicit-formula v0.47, SIDE-kernel v1.9 and SIDE-lv-conservation v0.15.0, the axioms file of b774's run at the
tag's commit (runs 46696087455, 46701732874 and 46710880513), each confirmed whole by the sha256 data/b774_dispatch_rows.json records for
its run before a line of it is read; a file of another digest is refused and nothing is read from it. A row at v0.46 or v1.8 (text [2]'s)
is read at v0.47 or v1.9, as text [2] has its cells follow the row tool to those tags. A name at any other kernel is counted apart, as
NOT READ BY THIS ROUTE: that kernel's tag's build record is tied to its tag by a later commit before it is read.

THE NAME READ. The full name of a principal name is read from the file the row tool found it declared in, at the tag's commit: the
namespaces open at its declaration line ('namespace A.B' opens A and B; 'end' closes the last section or namespace opened; a section
opens no name), joined to the name the source declares after its keyword (a '_root_.' name standing alone). FOUND: that full name is a
print in the tag's file, with its profile. UNREACHED: it is not. A name with no declared place is read by the written name's suffix
among the prints, FOUND only where exactly one print matches. Prints names, kernels, tags, commits, counts and relay paths alone: no
path of a kernel's clone or of a run's download is printed or banked; a run is named by its id and its file by its digest.
"""
import collections, hashlib, io, json, os, re, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROWS = 'data/b775_rows.json'
DISPATCH = 'data/b774_dispatch_rows.json'
OUT_TXT, OUT_JSON = 'data/b775_reach.txt', 'data/b775_reach.json'
RUNS_AT = 'D:/b774-runs'
# ### kernel: (tag, commit, run, the download's prefix)
TAGRUN = collections.OrderedDict([
    ('SIDE-explicit-formula', ('v0.47', 'f1bb361f701d65d871628f93dc972f607d9bd839', 46696087455, 'ef')),
    ('SIDE-kernel', ('v1.9', '4705c56214e4635eddd0387c86b989fb54def457', 46701732874, 'sk')),
    ('SIDE-lv-conservation', ('v0.15.0', '803b29d6b930cd27e0cee58dc852da79fdf4c92a', 46710880513, 'lv')),
])
FOLLOW = {('SIDE-explicit-formula', 'v0.46'): 'v0.47', ('SIDE-kernel', 'v1.8'): 'v1.9'}
STANDARD = ('propext', 'Classical.choice', 'Quot.sound')

PRINT_RX = re.compile(r"(?m)^'(.+?)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)$")
NS_RX = re.compile(r'^\s*namespace\s+([^\s]+)')
SEC_RX = re.compile(r'^\s*(?:noncomputable\s+)?section\b')
MUT_RX = re.compile(r'^\s*mutual\b')
END_RX = re.compile(r'^\s*end\b')
DECL_RX = re.compile(r'\b(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|opaque|axiom)\s+([^\s:({\[]+)')


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def parse_prints(text):
    """the print lines of an axioms file, continuation lines joined (a space opening each), both forms read."""
    t = re.sub(r'\n (?=\S)', ' ', text.replace('\r', ''))
    return dict((m.group(1), tuple(a.strip() for a in (m.group(2) or '').split(',') if a.strip())) for m in PRINT_RX.finditer(t))


def ns_at(lines, upto):
    """the namespace parts open before line `upto` (1-based): each 'namespace A.B' pushes one frame of parts, each 'section' or
    'mutual' one empty frame, each 'end' pops the last frame."""
    st = []
    for l in lines[:max(upto - 1, 0)]:
        m = NS_RX.match(l)
        if m:
            st.append(m.group(1).split('.'))
        elif SEC_RX.match(l) or MUT_RX.match(l):
            st.append([])
        elif END_RX.match(l) and st:
            st.pop()
    return [p for fr in st for p in fr]


def full_name(lines, line):
    """the declaration's full name at `line`: the open namespaces joined to the token after its keyword; None where no keyword stands."""
    if not lines or line < 1 or line > len(lines):
        return None
    m = DECL_RX.search(lines[line - 1])
    if not m:
        return None
    tok = m.group(1)
    if tok.startswith('_root_.'):
        return tok[len('_root_.'):]
    return '.'.join(ns_at(lines, line) + [tok])


def resolve(prints, written, lines, line):
    """(full name or None, outcome, profile): FOUND, UNREACHED, or by suffix where no declared place is given."""
    if lines is not None and line:
        fn = full_name(lines, line)
        if fn is not None:
            return (fn, 'FOUND', prints[fn]) if fn in prints else (fn, 'UNREACHED', None)
    c = [p for p in prints if p == written or p.endswith('.' + written)]
    if len(c) == 1:
        return c[0], 'FOUND', prints[c[0]]
    return None, ('UNREACHED' if not c else 'AMBIGUOUS'), None


class Src(object):
    """a kernel's file at a commit, by git show in its clone; cached; the clone's place never printed."""
    def __init__(self):
        self.c = {}

    def lines(self, k, commit, path):
        key = (k, commit, path)
        if key not in self.c:
            r = subprocess.run(['git', '-C', 'D:/' + k, 'show', '%s:%s' % (commit, path)], capture_output=True)
            self.c[key] = r.stdout.decode('utf-8', 'replace').replace('\r', '').split('\n') if r.returncode == 0 else None
        return self.c[key]


def recorded_sha(run):
    """the axioms file's sha256 data/b774_dispatch_rows.json records for the run (its read row), or None."""
    J = json.load(io.open(os.path.join(ROOT, DISPATCH), encoding='utf-8'))
    rows = J if isinstance(J, list) else J.get('rows', [])
    got = [r.get('axioms_sha256') for r in rows if isinstance(r, dict) and r.get('run') == run and r.get('kind') == 'read']
    got = [g for g in got if g]
    return got[-1] if got else None


def load_prints(k):
    """(prints, facts) for kernel k's tag run, the file confirmed whole by its recorded sha256; refused otherwise."""
    tag, commit, run, pre = TAGRUN[k]
    p = '%s/%s-%d/build-module-%d/axioms.txt' % (RUNS_AT, pre, run, run)
    try:
        b = open(p, 'rb').read()
    except OSError:
        return None, {'run': run, 'refused': 'THE RUN`S AXIOMS FILE NOT FOUND AT ITS DOWNLOAD'}
    h, want = hashlib.sha256(b).hexdigest(), recorded_sha(run)
    if want is None or h != want:
        return None, {'run': run, 'refused': 'DIGEST: the file %s, the record %s' % (h[:16], (want or 'none')[:16])}
    pr = parse_prints(b.decode('utf-8', 'replace'))
    return pr, {'run': run, 'sha256': h, 'lines': b.count(b'\n'), 'prints': len(pr), 'tag': tag, 'commit': commit[:8]}


def kernel_of_name(row, n):
    """the kernel of the place a name is declared in: the row's place whose file is the declared file, else the row's first kernel."""
    if n.get('declared'):
        f = n['declared'][0][0]
        for pl in row.get('places') or []:
            if pl[2] == f:
                return pl[0], pl[1]
    k = row['kernels'][0]
    return k[0], k[1]


def reach(rows, P, src):
    """each principal name's outcome. P: kernel -> prints (None where refused)."""
    out = []
    for r in rows:
        for n in r['names']:
            if n['role'] != 'principal':
                continue
            k, tag = kernel_of_name(r, n)
            tag = FOLLOW.get((k, tag), tag)
            rec = {'key': r['key'], 'label': r.get('label'), 'line': r.get('line'), 'kernel': k, 'tag': tag, 'written': n['name']}
            if k not in TAGRUN or tag != TAGRUN[k][0]:
                rec.update(outcome='NOT READ BY THIS ROUTE', full=None, profile=None)
            elif P.get(k) is None:
                rec.update(outcome='REFUSED', full=None, profile=None)
            else:
                f, ln = (n['declared'][0] if n.get('declared') else (None, None))
                L = src.lines(k, TAGRUN[k][1], f) if f else None
                fn, oc, pf = resolve(P[k], n['name'], L, ln)
                rec.update(outcome=oc, full=fn, profile=list(pf) if pf is not None else None)
            out.append(rec)
    return out


def prof_words(p):
    return 'none' if not p else '[' + ', '.join(p) + ']'


def route_reach(bank):
    t0 = time.time()
    J = json.load(io.open(os.path.join(ROOT, ROWS), encoding='utf-8'))
    P, facts = {}, {}
    for k in TAGRUN:
        P[k], facts[k] = load_prints(k)
    res = reach(J['rows'], P, Src())
    by_k = collections.OrderedDict((k, collections.Counter()) for k in list(TAGRUN) + ['OTHER'])
    per = collections.OrderedDict()
    for x in res:
        kk = x['kernel'] if x['kernel'] in TAGRUN else 'OTHER'
        by_k[kk][x['outcome']] += 1
        d = per.setdefault(x['key'], {'names': 0, 'profiles': collections.Counter(), 'unreached': [], 'other': 0, 'within': True})
        d['names'] += 1
        if x['outcome'] == 'FOUND':
            d['profiles'][prof_words(x['profile'])] += 1
            if any(a not in STANDARD for a in x['profile']):
                d['within'] = False
        elif x['outcome'] == 'NOT READ BY THIS ROUTE':
            d['other'] += 1
        else:
            d['unreached'].append('%s %s (%s %s) %s' % (x['label'], x['full'] or x['written'], x['kernel'], x['tag'], x['outcome']))
    n_all = len(res)
    n_found = sum(1 for x in res if x['outcome'] == 'FOUND')
    n_unr = sum(1 for x in res if x['outcome'] in ('UNREACHED', 'AMBIGUOUS', 'REFUSED'))
    n_oth = sum(1 for x in res if x['outcome'] == 'NOT READ BY THIS ROUTE')
    outside = [x for x in res if x['outcome'] == 'FOUND' and any(a not in STANDARD for a in x['profile'])]
    L = ['b775 -- (R385)(4)(b): EACH ROW`S PRINCIPAL NAME READ AGAINST THE AXIOM PRINT AT ITS TAG (%s)' % utc(), '',
         '### written by tools/b775_fields.py reach, committed before its run (N2). Read: %s (the row tool`s bank), each tag run`s axioms file'
         % ROWS,
         '### confirmed whole by the sha256 %s records for its run; the kernels` files at the tags` commits by git show in their clones, read'
         % DISPATCH,
         '### only. A row at v0.46 or v1.8 is read at v0.47 or v1.9 (text [2]`s cells follow the row tool). No clone or download path written.',
         '', '## THE PRINTS AT THE TAGS: kernel | tag | commit | run | the axioms file`s lines and sha256 | prints']
    for k in TAGRUN:
        f = facts[k]
        if 'refused' in f:
            L.append('  %s | %s | run %s | REFUSED: %s' % (k, TAGRUN[k][0], f['run'], f['refused']))
        else:
            L.append('  %s | %s | %s | run %d | %d lines, sha256 %s, equal to the record | %d prints'
                     % (k, f['tag'], f['commit'], f['run'], f['lines'], f['sha256'][:16], f['prints']))
    L += ['', '## BY KERNEL: outcome counts over the principal names']
    for k, c in by_k.items():
        L.append('  %-24s %s' % (k, ' ; '.join('%s %d' % (o, c[o]) for o in sorted(c)) or 'none'))
    L += ['', '## BY PAPER: names | the profiles found | unreached | at kernels this route does not read | each found within the standard three']
    for key in sorted(per, key=lambda s: int(s[1:])):
        d = per[key]
        L.append('  %-4s names %3d | %s | unreached %d | other kernels %d | %s'
                 % (key, d['names'], '; '.join('%s x%d' % (p, c) for p, c in sorted(d['profiles'].items())) or 'none found',
                    len(d['unreached']), d['other'], 'WITHIN' if d['within'] else 'OUTSIDE'))
    L += ['', '## THE NAMES UNREACHED, EACH WITH ITS PAPER AND LABEL: paper | label | full name | kernel tag | outcome']
    for key in sorted(per, key=lambda s: int(s[1:])):
        for u in per[key]['unreached']:
            L.append('  %-4s %s' % (key, u))
    L += ['', '## A PRINT OUTSIDE THE STANDARD THREE: %s' % ('; '.join('%s %s %s' % (x['key'], x['full'], prof_words(x['profile']))
                                                              for x in outside) or 'NONE')]
    verdict = ('### ### **THE PRINTS AT THE TAGS: NAMES %d ; FOUND %d ; UNREACHED %d ; AT OTHER KERNELS, NOT READ BY THIS ROUTE %d ; '
               'OUTSIDE THE STANDARD THREE %d ; FILES CONFIRMED %d OF %d ; %d s.**'
               % (n_all, n_found, n_unr, n_oth, len(outside), sum(1 for f in facts.values() if 'refused' not in f), len(TAGRUN),
                  int(time.time() - t0)))
    L += ['', verdict]
    print('\n'.join(L))
    if bank:
        io.open(os.path.join(ROOT, OUT_TXT), 'w', encoding='utf-8', newline='\n').write('\n'.join(L) + '\n')
        data = {'act': 'b775', 'at': utc(), 'facts': facts, 'names': res, 'verdict': verdict}
        s = json.dumps(data, ensure_ascii=False, indent=1)
        io.open(os.path.join(ROOT, OUT_JSON), 'w', encoding='utf-8', newline='\n').write(s + '\n')
        print('written %s and %s' % (OUT_TXT, OUT_JSON))


def route_controls():
    """planted controls, each naming the one outcome it plants; NOT AS WANTED on any other."""
    ax = ("'A.B.x' depends on axioms: [propext,\n Classical.choice,\n Quot.sound]\n"
          "'A.y' does not depend on any axioms\n'z' depends on axioms: [propext]\n'A.B.w' depends on axioms: [propext, sorryAx]\n")
    P = parse_prints(ax)
    src = ['namespace A', 'theorem y : True := trivial', 'namespace B', 'section', 'lemma x : True := trivial', 'end',
           'theorem w : True := trivial', 'end B', 'def _root_.z : Nat := 0', 'theorem q : True := trivial', 'end A',
           'theorem outside : True := trivial', 'namespace A.B', 'theorem x2 : True := trivial', 'end A.B',
           'namespace C', 'mutual', 'def m1 : Nat := 0', 'end', 'theorem after : True := trivial', 'end C']
    cases = [
        ('a wrapped print parsed to its three axioms', P.get('A.B.x') == STANDARD),
        ('the form with no axioms parsed to none', P.get('A.y') == ()),
        ('four prints parsed, no more', len(P) == 4),
        ('a section opens no name: x at line 5 is A.B.x', full_name(src, 5) == 'A.B.x'),
        ('an end closes the section and not the namespace: w at line 7 is A.B.w', full_name(src, 7) == 'A.B.w'),
        ('a _root_ name stands alone: z', full_name(src, 9) == 'z'),
        ('end B closes B alone: q at line 10 is A.q', full_name(src, 10) == 'A.q'),
        ('end A closes A: outside at line 12 is outside', full_name(src, 12) == 'outside'),
        ('a dotted namespace opens both parts: x2 is A.B.x2', full_name(src, 14) == 'A.B.x2'),
        ('a line with no keyword gives no name', full_name(src, 4) is None),
        ('a mutual block opens no name and its end closes it alone: m1 is C.m1, after is C.after',
         full_name(src, 18) == 'C.m1' and full_name(src, 20) == 'C.after'),
        ('FOUND with its profile', resolve(P, 'B.x', src, 5) == ('A.B.x', 'FOUND', STANDARD)),
        ('UNREACHED where the full name is not printed', resolve(P, 'q', src, 10) == ('A.q', 'UNREACHED', None)),
        ('the written name does not decide where the declared place does', resolve(P, 'x', src, 10)[1] == 'UNREACHED'),
        ('by suffix where no place is given: one match FOUND', resolve(P, 'B.x', None, None) == ('A.B.x', 'FOUND', STANDARD)),
        ('by suffix: no match UNREACHED', resolve(P, 'nothere', None, None)[1] == 'UNREACHED'),
        ('a print outside the three read as such', any(a not in STANDARD for a in P['A.B.w'])),
    ]
    # ### the digest refusal, planted on a copy of a tag run's facts with a wrong record
    real = TAGRUN['SIDE-lv-conservation']
    _rs = globals()['recorded_sha']
    try:
        globals()['recorded_sha'] = lambda run: '0' * 64
        pr, f = load_prints('SIDE-lv-conservation')
        cases.append(('a file whose digest differs from its record is refused, nothing read', pr is None and f.get('refused', '').startswith('DIGEST')))
    finally:
        globals()['recorded_sha'] = _rs
    pr, f = load_prints('SIDE-lv-conservation')
    cases.append(('the live file of run %d read with its recorded digest' % real[2], pr is not None and 'refused' not in f and len(pr) == 46))
    # ### the row reader: a synthetic row at v1.8 follows to v1.9; a row at another kernel is counted apart
    rows = [{'key': 'P0', 'label': 'X', 'line': 1, 'kernels': [['SIDE-kernel', 'v1.8', '70aba3cd']], 'places': [['SIDE-kernel', 'v1.8', 'F.lean', [[1, 1]], 'file']],
             'names': [{'name': 'nope', 'role': 'principal', 'at': [], 'declared': []}]},
            {'key': 'P0', 'label': 'Y', 'line': 2, 'kernels': [['SIDE-trivium', 'v0.1.2', '6ede9af6']], 'places': [],
             'names': [{'name': 'Trivium.MechanismClass', 'role': 'principal', 'at': [], 'declared': []}]}]
    res = reach(rows, {'SIDE-kernel': {'A.nope': ()}}, Src())
    cases.append(('a row at v1.8 read at v1.9 (by suffix, FOUND)', res[0]['tag'] == 'v1.9' and res[0]['outcome'] == 'FOUND'))
    cases.append(('a row at another kernel counted apart', res[1]['outcome'] == 'NOT READ BY THIS ROUTE'))
    ok = 0
    for i, (w, v) in enumerate(cases, 1):
        ok += bool(v)
        print('  (%d) %-100s %s' % (i, w, 'AS WANTED' if v else 'NOT AS WANTED'))
    print('### ### **THE FIELDS TOOL`S CONTROLS: %d OF %d AS WANTED.**' % (ok, len(cases)))
    return ok == len(cases)


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] not in ('reach', 'controls'):
        sys.exit(__doc__)
    if a[0] == 'reach':
        route_reach('--bank' in a)
    else:
        sys.exit(0 if route_controls() else 1)
