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
is read at v0.47 or v1.9, as text [2] has its cells follow the row tool to those tags. THE OTHER KERNELS (this tool's second commit):
each kernel of the table OTHER is read from the relay bank that holds its prints, at the commit its run printed; that print is the tag's
where both commits stand in the clone and no file among *.lean, lakefile*, lean-toolchain and lake-manifest.json differs between them,
and is refused otherwise. A name at a kernel or tag with no such record reads NO PRINT RECORD AT THE TAG.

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
# ### THE OTHER KERNELS (b775, the second commit of this tool): kernel -> (tag, the tag's commit, the commit its prints ran at, the relay
# ### bank holding them, its form, the line range read (None: the whole bank), the act's lines tying the print to the tag). The print is
# ### the tag's where both commits stand in the clone and git diff --name-only between them over *.lean, lakefile*, lean-toolchain and
# ### lake-manifest.json is empty; otherwise the kernel's names read UNREACHED with the reason. SIDE-fano-darkness: no print bank found.
OTHER = collections.OrderedDict([
    ('SIDE-archimedean', ('v0.1.1', 'fcecc454', '2bd9cc8', 'data/b693_axioms_SIDE-archimedean_after.txt', 'print', None,
                          'b693: data/b693_cut.txt :6-:7, data/b693_closing.txt :231-:232, data/b693_registration_2026-10-19.txt :47')),
    ('SIDE-class-number-anomaly', ('v0.2.1', '68df58d4', '328a06b', 'data/b684_axioms_SIDE-class-number-anomaly_after.txt', 'print', None,
                                   'b684: data/b684_cut.txt :24, data/b684_registration_2026-10-18.txt :33')),
    ('SIDE-dirichlet-mod-24', ('v0.2.0', 'e5ebdd15', 'e5ebdd15', 'data/b757_outcomes.txt', 'row', (84, 91),
                               'b757: data/b757_outcomes.txt :81-:83, data/b757_touch.txt :10')),
    ('SIDE-frobenius', ('v0.1.0', '2efe9f2f', 'b4ef3958', 'data/b723_axiom.txt', 'print', (124, 131),
                        'b723: data/b723_axiom.txt :120, :122-:123')),
    ('SIDE-grh-transfer', ('v0.5.1', '6e149db3', 'd487072', 'data/b668_prints_SIDE-grh-transfer.txt', 'row', None,
                           'b668: data/b668_prints_SIDE-grh-transfer.txt :1, data/b668_closing.txt :32')),
    ('SIDE-li-map', ('v0.1.1', '9e02bc00', 'e8bd373', 'data/b688_axioms_SIDE-li-map_after.txt', 'print', None,
                     'b688: data/b688_cut.txt :26-:27; data/b774_axiom_prints.txt :46-:47')),
    ('SIDE-rcurve', ('v0.1.1', '54c90407', 'e3df866', 'data/b691_axioms_SIDE-rcurve_after.txt', 'print', None,
                     'b691: data/b691_registration_2026-10-19.txt :39, data/b691_closing.txt :215')),
    ('SIDE-simplicity', ('v0.1.1', '53df27fb', 'b491ac5', 'data/b697_axioms_SIDE-simplicity_after.txt', 'print', None,
                         'b697: data/b697_cut.txt :5, :8-:9')),
    ('SIDE-spinor', ('v0.1.2', '7e570eed', '20d6392', 'data/b688_axioms_SIDE-spinor_after.txt', 'print', None,
                     'b688: data/b688_registration_2026-10-19.txt :45, data/b688_residue_actions.txt :45, data/b688_closing.txt :31')),
    ('SIDE-trivium', ('v0.1.2', '6ede9af6', 'fd42d96', 'data/b684_axioms_SIDE-trivium_after.txt', 'print', None,
                      'b684: data/b684_cut.txt :66, data/b684_cut_diff_SIDE-trivium.txt :3')),
])
SRC_GLOBS = ['*.lean', 'lakefile*', 'lean-toolchain', 'lake-manifest.json']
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


PRINT_ANY_RX = re.compile(r"'(\S+?)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)")
ROW_RX = re.compile(r"^\s+([A-Za-z_][^\s\[\]]*)\s+\[([^\]]*)\]\s*$")


def canon(axs):
    """a profile in the standard order, any other axiom after the three in its own order; 'none' and '' are no axiom."""
    a = [x.strip().strip("'\"") for x in axs]
    a = [x for x in a if x and x != 'none']
    return tuple([s for s in STANDARD if s in a] + [x for x in a if x not in STANDARD])


def parse_bank(text, form, rng=None):
    """the prints of a relay bank: form 'print' reads "'<name>' depends on axioms: [..]" anywhere in a line (continuations joined),
    form 'row' reads '  <name>  [<axioms>]'; rng (first, last) restricts the lines read, 1-based and inclusive."""
    L = text.replace('\r', '').split('\n')
    if rng:
        L = L[rng[0] - 1:rng[1]]
    if form == 'print':
        t = re.sub(r'\n (?=\S)', ' ', '\n'.join(L))
        return dict((m.group(1), canon((m.group(2) or '').split(','))) for m in PRINT_ANY_RX.finditer(t))
    out = {}
    for l in L:
        m = ROW_RX.match(l)
        if m and '.' in m.group(1):
            out[m.group(1)] = canon(m.group(2).split(','))
    return out


def src_diff(k, a, b):
    """(both present, the source files differing between commits a and b of kernel k's clone)."""
    def rp(c):
        r = subprocess.run(['git', '-C', 'D:/' + k, 'rev-parse', '--verify', '-q', c + '^{commit}'], capture_output=True)
        return r.stdout.decode().strip() if r.returncode == 0 else None
    A, B = rp(a), rp(b)
    if not A or not B:
        return False, []
    r = subprocess.run(['git', '-C', 'D:/' + k, 'diff', '--name-only', A, B, '--'] + SRC_GLOBS, capture_output=True)
    return True, [x for x in r.stdout.decode('utf-8', 'replace').split('\n') if x]


def load_other(k):
    """(prints, facts) for one of the other kernels, from its relay bank, tied to its tag by an empty source diff; refused otherwise."""
    tag, tc, pc, bank, form, rng, tie = OTHER[k]
    try:
        b = open(os.path.join(ROOT, bank), 'rb').read()
    except OSError:
        return None, {'refused': 'THE BANK NOT FOUND', 'bank': bank}
    present, diff = src_diff(k, pc, tc)
    f = {'tag': tag, 'commit': tc[:8], 'printed_at': pc, 'bank': bank, 'lines': ('%d-%d' % rng) if rng else 'whole',
         'sha256': hashlib.sha256(b).hexdigest(), 'tie': tie}
    if not present:
        f['refused'] = 'A COMMIT ABSENT FROM THE CLONE'
        return None, f
    if diff:
        f['refused'] = 'THE SOURCES DIFFER: %s' % ', '.join(diff[:4])
        return None, f
    pr = parse_bank(b.decode('utf-8', 'replace'), form, rng)
    f['prints'] = len(pr)
    return pr, f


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


def tag_commit(k, tag):
    """the commit a kernel's tag names in this tool's tables, or None where the tag is not the one the tables read."""
    if k in TAGRUN and tag == TAGRUN[k][0]:
        return TAGRUN[k][1]
    if k in OTHER and tag == OTHER[k][0]:
        return OTHER[k][1]
    return None


def reach(rows, P, src, refused=None):
    """each principal name's outcome. P: kernel -> prints (None where refused); refused: kernel -> the refusal's words."""
    out = []
    refused = refused or {}
    for r in rows:
        for n in r['names']:
            if n['role'] != 'principal':
                continue
            k, tag = kernel_of_name(r, n)
            tag = FOLLOW.get((k, tag), tag)
            rec = {'key': r['key'], 'label': r.get('label'), 'line': r.get('line'), 'kernel': k, 'tag': tag, 'written': n['name']}
            tc = tag_commit(k, tag)
            if k not in P or tc is None:
                rec.update(outcome='NO PRINT RECORD AT THE TAG', full=None, profile=None)
            elif P.get(k) is None:
                rec.update(outcome='REFUSED', full=None, profile=None, why=refused.get(k, ''))
            else:
                f, ln = (n['declared'][0] if n.get('declared') else (None, None))
                L = src.lines(k, tc, f) if f else None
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
    for k in OTHER:
        P[k], facts[k] = load_other(k)
    res = reach(J['rows'], P, Src(), dict((k, f.get('refused', '')) for k, f in facts.items()))
    by_k = collections.OrderedDict()
    per = collections.OrderedDict()
    for x in res:
        by_k.setdefault(x['kernel'], collections.Counter())[x['outcome']] += 1
        d = per.setdefault(x['key'], {'names': 0, 'profiles': collections.Counter(), 'unreached': [], 'within': True})
        d['names'] += 1
        if x['outcome'] == 'FOUND':
            d['profiles'][prof_words(x['profile'])] += 1
            if any(a not in STANDARD for a in x['profile']):
                d['within'] = False
        else:
            d['unreached'].append('%s %s (%s %s) %s' % (x['label'], x['full'] or x['written'], x['kernel'], x['tag'], x['outcome']))
    n_all = len(res)
    n_found = sum(1 for x in res if x['outcome'] == 'FOUND')
    n_unr = n_all - n_found
    n_norec = sum(1 for x in res if x['outcome'] == 'NO PRINT RECORD AT THE TAG')
    n_tied = sum(1 for k in OTHER if 'refused' not in facts[k])
    outside = [x for x in res if x['outcome'] == 'FOUND' and any(a not in STANDARD for a in x['profile'])]
    L = ['b775 -- (R385)(4)(b): EACH ROW`S PRINCIPAL NAME READ AGAINST THE AXIOM PRINT AT ITS TAG (%s)' % utc(), '',
         '### written by tools/b775_fields.py reach, committed before its run (N2). Read: %s (the row tool`s bank), each tag run`s axioms file'
         % ROWS,
         '### confirmed whole by the sha256 %s records for its run; the kernels` files at the tags` commits by git show in their clones, read'
         % DISPATCH,
         '### only. A row at v0.46 or v1.8 is read at v0.47 or v1.9 (text [2]`s cells follow the row tool). The other kernels` prints from',
         '### the relay banks of their table below, each the tag`s where no source file differs between the commit printed and the tag`s.',
         '### No clone or download path written.',
         '', '## THE PRINTS AT THE TAGS: kernel | tag | commit | run | the axioms file`s lines and sha256 | prints']
    for k in TAGRUN:
        f = facts[k]
        if 'refused' in f:
            L.append('  %s | %s | run %s | REFUSED: %s' % (k, TAGRUN[k][0], f['run'], f['refused']))
        else:
            L.append('  %s | %s | %s | run %d | %d lines, sha256 %s, equal to the record | %d prints'
                     % (k, f['tag'], f['commit'], f['run'], f['lines'], f['sha256'][:16], f['prints']))
    L += ['', '## THE OTHER KERNELS` RECORDS: kernel | tag | commit | printed at | the relay bank, its lines and sha256 | the source diff to'
              ' the tag | prints | the act`s lines tying it']
    for k in OTHER:
        f = facts[k]
        L.append('  %s | %s | %s | %s | %s %s, sha256 %s | %s | %s | %s'
                 % (k, f['tag'], f['commit'], f['printed_at'], f['bank'], f['lines'], f['sha256'][:16],
                    ('REFUSED: ' + f['refused']) if 'refused' in f else 'EMPTY, the print the tag`s', f.get('prints', 0), f['tie']))
    L.append('  SIDE-fano-darkness | none | 0f6ce5b1 | no print bank found among the relay`s banks naming it (its claim banks b649, b651, '
             'b654 read docstrings against prints, and print none of its own)')
    L += ['', '## BY KERNEL: outcome counts over the principal names']
    for k, c in by_k.items():
        L.append('  %-26s %s' % (k, ' ; '.join('%s %d' % (o, c[o]) for o in sorted(c)) or 'none'))
    L += ['', '## BY PAPER: names | the profiles found | not printed at the tag | each found within the standard three']
    for key in sorted(per, key=lambda s: int(s[1:])):
        d = per[key]
        L.append('  %-4s names %3d | %s | unreached %d | %s'
                 % (key, d['names'], '; '.join('%s x%d' % (p, c) for p, c in sorted(d['profiles'].items())) or 'none found',
                    len(d['unreached']), 'WITHIN' if d['within'] else 'OUTSIDE'))
    L += ['', '## THE NAMES UNREACHED, EACH WITH ITS PAPER AND LABEL: paper | label | full name | kernel tag | outcome']
    for key in sorted(per, key=lambda s: int(s[1:])):
        for u in per[key]['unreached']:
            L.append('  %-4s %s' % (key, u))
    L += ['', '## A PRINT OUTSIDE THE STANDARD THREE: %s' % ('; '.join('%s %s %s' % (x['key'], x['full'], prof_words(x['profile']))
                                                              for x in outside) or 'NONE')]
    verdict = ('### ### **THE PRINTS AT THE TAGS: NAMES %d ; FOUND %d ; NOT PRINTED AT THE TAG %d, OF THEM WITH NO PRINT RECORD %d ; '
               'OUTSIDE THE STANDARD THREE %d ; THE TAG RUNS CONFIRMED %d OF %d ; THE OTHER KERNELS TIED %d OF %d ; %d s.**'
               % (n_all, n_found, n_unr, n_norec, len(outside), sum(1 for k in TAGRUN if 'refused' not in facts[k]), len(TAGRUN),
                  n_tied, len(OTHER), int(time.time() - t0)))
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
    cases.append(('a row at a kernel with no prints given reads NO PRINT RECORD AT THE TAG',
                  res[1]['outcome'] == 'NO PRINT RECORD AT THE TAG'))
    # ### the other kernels: the bank readers, the tie by the source diff, and the outcomes through reach
    pb = ("ax | 'K.a' depends on axioms: [propext, Classical.choice, Quot.sound]\nax | 'K.b'' depends on axioms: [propext]\n"
          "ax | 'K.c' does not depend on any axioms\nax | 'K.out' depends on axioms: [propext]\n")
    Pp = parse_bank(pb, 'print', (1, 3))
    cases.append(('the print form read mid-line within its range: three names, the fourth line outside the range',
                  sorted(Pp) == ['K.a', "K.b'", 'K.c'] and Pp['K.a'] == STANDARD and Pp['K.c'] == ()))
    cases.append(("a primed name read whole: K.b' with [propext]", Pp.get("K.b'") == ('propext',)))
    rb = ("head line\n  K.r1      ['Classical.choice', 'Quot.sound', 'propext']\n  K.r2   []\n    K.r3   [none]\n"
          "  K.r4   [propext, Quot.sound]\n  notdotted   [propext]\n")
    Pr = parse_bank(rb, 'row')
    cases.append(('the row form: the standard three put in their order, [] and [none] read as none, an undotted word not a name',
                  Pr == {'K.r1': STANDARD, 'K.r2': (), 'K.r3': (), 'K.r4': ('propext', 'Quot.sound')}))
    cases.append(('an axiom beyond the three kept after them', canon(['sorryAx', 'propext']) == ('propext', 'sorryAx')))
    present, diff = src_diff('SIDE-class-number-anomaly', 'a66ac37', '328a06b')
    cases.append(('the source diff fires on a pair that differs (b684`s cut of SIDEClassNumberAnomaly/Basic.lean)',
                  present and diff == ['SIDEClassNumberAnomaly/Basic.lean']))
    present, diff = src_diff('SIDE-class-number-anomaly', 'a66ac37', '0000000')
    cases.append(('a commit absent from the clone reads absent', present is False))
    _sd = globals()['src_diff']
    try:
        globals()['src_diff'] = lambda k, a, b: (True, ['X/Planted.lean'])
        pr, f = load_other('SIDE-dirichlet-mod-24')
        cases.append(('a planted source diff refuses the record, nothing read',
                      pr is None and f.get('refused', '').startswith('THE SOURCES DIFFER')))
        globals()['src_diff'] = lambda k, a, b: (False, [])
        pr, f = load_other('SIDE-dirichlet-mod-24')
        cases.append(('a planted absent commit refuses the record, nothing read',
                      pr is None and f.get('refused') == 'A COMMIT ABSENT FROM THE CLONE'))
    finally:
        globals()['src_diff'] = _sd
    pr, f = load_other('SIDE-dirichlet-mod-24')
    cases.append(('the live record of SIDE-dirichlet-mod-24 read: 8 rows, units24_iso_signs [propext]',
                  pr is not None and len(pr) == 8 and pr.get('SIDEDirichletMod24.units24_iso_signs') == ('propext',)))
    pr, f = load_other('SIDE-frobenius')
    cases.append(('the live record of SIDE-frobenius read in its range: 8 prints, g_two_three [propext]',
                  pr is not None and len(pr) == 8 and pr.get('SIDEFrobenius.g_two_three') == ('propext',)))
    rows2 = [{'key': 'P0', 'label': 'O1', 'line': 3, 'kernels': [['SIDE-rcurve', 'v0.1.1', '54c90407']], 'places': [],
              'names': [{'name': 'K.r1', 'role': 'principal', 'at': [], 'declared': []}]},
             {'key': 'P0', 'label': 'O2', 'line': 4, 'kernels': [['SIDE-rcurve', 'v0.1.0', 'aaaaaaa']], 'places': [],
              'names': [{'name': 'K.r1', 'role': 'principal', 'at': [], 'declared': []}]},
             {'key': 'P0', 'label': 'O3', 'line': 5, 'kernels': [['SIDE-spinor', 'v0.1.2', '7e570eed']], 'places': [],
              'names': [{'name': 'K.s', 'role': 'principal', 'at': [], 'declared': []}]}]
    res = reach(rows2, {'SIDE-rcurve': Pr, 'SIDE-spinor': None}, Src(), {'SIDE-spinor': 'PLANTED'})
    cases.append(('a row at an other kernel`s table tag read from its record: FOUND with the profile',
                  res[0]['outcome'] == 'FOUND' and tuple(res[0]['profile']) == STANDARD))
    cases.append(('a row at an other kernel`s other tag reads NO PRINT RECORD AT THE TAG', res[1]['outcome'] == 'NO PRINT RECORD AT THE TAG'))
    cases.append(('a row at a refused record reads REFUSED with the refusal`s words', res[2]['outcome'] == 'REFUSED' and res[2]['why'] == 'PLANTED'))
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
