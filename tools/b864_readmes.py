"""b864 (R474)(2)(hw) and (17): THE READMEs TOOL, carried from b863 and set for this act: in SIDE-cosmo alone, the opening of its README
(its block of data/b863_openings.md), one commit of README.md and no other path, and the tag v0.3.2; every other name refused.

What it does, by its modes (each bank written new, mode x, and read back):
  search      the search of this tool by its syntax tree, before its run ((2)(ht)): data/b864_readmes_search.txt
  dry         for each kernel the commit it would make (its paths, each change, the licence file) and the tag it would cut; it writes
              nothing: no object, no ref, no bank; no command is sent but reads of the clone
  stands      (17)(a): what stands, read before anything is written: data/b864_stands.txt and .json
  names       (17)(b): each name an opening cites, read at the written tag, with its positive control: data/b864_names.txt and .json
  place N     (17)(c), the part N (1, 2 or 3) of six kernels: the state of each kernel read again, the README composed, the licence file
              set, one commit of the two paths, one push with no force, the annotated tag cut at it and pushed: data/b864_commits_N.txt
  readback    (17)(d): each README and licence file at the new tag read as a visitor reads, no credential: data/b864_readback.txt
  join        the whole: data/b864_readmes.txt

Its limits ((2)(ht)): it reads each kernel at the seat's own clone, fetched; it writes there the two files of (17)(c), README.md and
LICENSE, as objects of the clone's store, and no other: the working tree, the index and every local branch stand as they stood, the
commit being built on the default branch's head by the tree of that head with those two entries set. It holds the eighteen names of the
openings file and refuses each other. It refuses a commit whose diff holds a path other than the two. It holds no call that forces a push,
moves or deletes a tag, deletes a branch, makes a release, sends a dispatch, changes a setting or the visibility of a repository, or
sends anything to Zenodo. It reads no credential and prints none; it prints neither the account's name nor a person's name, nor a host's
folder. The licence file it adds or sets is SIDE-cosmo's at its deposited tag, byte for byte, never typed and never printed.

  python -X utf8 -u tools/b864_readmes.py search|dry|stands|names|place N|readback|join
"""
import ast
import datetime as DT
import difflib
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
KROOT = os.path.dirname(ROOT)
sys.path.insert(0, os.path.join(ROOT, 'tools'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

NL = '\n'
ACT = 'b864'
RULING = '(R474)'
UA = 'relay-readback/1.0'
PATHS = ('README.md',)   # ### b864 (R474)(17)(c), (15): one commit whose diff holds README.md and no other path; LICENSE STANDS
WORDS = 'The opening of the README, by the ruling (R474)'
HEADING = '## Build and history'
LICENCE_FROM = ('SIDE-cosmo', 'v0.3.1')
PART_SIZE = 6
AHEAD_OK = re.compile(r'^(README|LICEN[CS]E|COPYING|NOTES?|AGENTS)(\.[A-Za-z0-9]+)?$', re.I)   # ### b864 (R474)(2)(hw), (17)(a): AGENTS.md a file of notes
BOM = b'\xef\xbb\xbf'


def now():
    return DT.datetime.now(DT.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def rd(name):
    return io.open(os.path.join(D, name), encoding='utf-8', newline='').read()


def account():
    """the account's name as the relay's visibility bank has held it since b714; held in memory, printed as <account>"""
    m = re.search(r'rows are repositories of the ([A-Za-z0-9-]+) account', rd('repo_visibility.txt'))
    if not m:
        sys.exit('### THE ACCOUNT NOT READ FROM THE VISIBILITY BANK -- NOTHING SENT')
    return m.group(1)


ACCT = account()


def mask(s):
    s = s.replace(ACCT, '<account>')
    for f in (KROOT, KROOT.replace('\\', '/')):
        s = s.replace(f, '<the clones>' + os.sep)
    return s


# ---------------------------------------------------------------- the openings file

def blocks():
    src = rd('b863_openings.md')   # ### b864: SIDE-cosmo`s opening is its block of data/b863_openings.md as b863 banked it
    if hashlib.sha256(src.encode('utf-8')).hexdigest()[:16] != '8e1b9b52d5bd8933':
        sys.exit('### THE OPENINGS FILE IS NOT THE ONE DELIVERED (its digest) -- NOTHING SENT')
    out, cur = [], None
    for i, l in enumerate(src.split(NL), 1):
        if l.startswith('==== BEGIN '):
            h = l[len('==== BEGIN '):].split(' | ')
            if len(h) != 5:
                sys.exit('### A HEAD LINE NOT IN FIVE FIELDS AT :%d -- NOTHING SENT' % i)
            cur = dict(repo=h[0], written=h[1], new=h[2], lic=h[3], change=h[4], start=i + 1, lines=[])
        elif l.startswith('==== END '):
            if cur is None or l[len('==== END '):] != cur['repo']:
                sys.exit('### AN END LINE NOT ITS BLOCK`S AT :%d -- NOTHING SENT' % i)
            out.append(cur)
            cur = None
        elif cur is not None:
            cur['lines'].append(l)
    if len(out) != 18:
        sys.exit('### %d BLOCKS, NOT EIGHTEEN -- NOTHING SENT' % len(out))
    return out


REPOS = ('SIDE-cosmo',)   # ### b864 (R474)(2)(hw): the repository list of SIDE-cosmo only; every other name refused
BLOCKS = [b for b in blocks() if b['repo'] in REPOS]
if [b['repo'] for b in BLOCKS] != list(REPOS):
    sys.exit('### THE REPOSITORY LIST NOT FOUND IN THE OPENINGS FILE -- NOTHING SENT')
ALLOWED = REPOS


def block(name):
    if name not in ALLOWED:
        sys.exit('### %s IS NOT A NAME OF THE OPENINGS FILE -- REFUSED, NOTHING SENT' % name)
    return [b for b in BLOCKS if b['repo'] == name][0]


def clone(name):
    block(name)
    return os.path.join(KROOT, name)


# ---------------------------------------------------------------- the one place a command is sent

SENT = []


def call(args, send=True, cwd=None, data=None):
    """the one place a command is sent; printed first (masked); with send False nothing is sent. Returns (exit, stdout bytes, stderr text)."""
    shown = mask(' '.join(a if ' ' not in a else '"%s"' % a for a in args))
    SENT.append((shown, send))
    if not send:
        print('  CALL (DRY, NOT SENT): %s' % shown)
        return None
    p = subprocess.run(args, capture_output=True, cwd=cwd, input=data)
    return p.returncode, p.stdout, p.stderr.decode('utf-8', 'replace')


def git(name, *a, data=None):
    r = call(['git', '-C', clone(name)] + list(a), True, data=data)
    return r


def gtext(name, *a):
    rc, out, err = git(name, *a)
    return rc, out.decode('utf-8', 'replace'), err


def blob(name, ref, path):
    rc, out, err = git(name, 'cat-file', 'blob', '%s:%s' % (ref, path))
    return out if rc == 0 else None


def visit(url):
    """a visitor's request: GET, no credential, a generic agent"""
    req = urllib.request.Request(url, headers={'User-Agent': UA}, method='GET')
    try:
        r = urllib.request.urlopen(req, timeout=60)
        return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b''
    except Exception as e:
        return None, type(e).__name__.encode()


def write_bank(name, text):
    p = os.path.join(D, name)
    with io.open(p, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(text)
    back = io.open(p, encoding='utf-8', newline='').read()
    print('written data/%s, %d bytes, read back %s' % (name, len(text.encode('utf-8')), 'EQUAL' if back == text else 'DIFFERS'))


def write_json(name, obj):
    write_bank(name, json.dumps(obj, indent=1, ensure_ascii=False) + NL)


def scan_text(text):
    """scanned as the papers' captures are scanned: a host's path (hostmask), the profile's folder, the author's name, the previous address,
    the previous user name and the ORCID, each held in memory and printed as a count alone"""
    import hostmask as HM
    import b864_address_scan as AS
    home = os.path.expanduser('~')
    prof = sum(text.lower().count(f.lower()) for f in (home, home.replace('\\', '/'), os.path.basename(home)))
    return dict(host=HM.count(text), profile=prof, address=AS.count(text, AS.previous_address()), name=AS.count(text, AS.author_name()),
                previous_name=AS.count(text, AS.previous_username()), orcid=AS.count(text, AS.author_orcid()))


def holds_name(line):
    import b864_address_scan as AS
    return AS.count(line, AS.author_name()) > 0 or AS.count(line, AS.author_orcid()) > 0


# ---------------------------------------------------------------- the remote, read

def remote_refs(name):
    """the remote's heads and tags by ls-remote, each tag peeled to its commit"""
    rc, out, err = gtext(name, 'ls-remote', 'origin')
    if rc != 0:
        return None, err.strip()[:200]
    refs = {}
    for l in out.split(NL):
        if '\t' in l:
            s, r = l.split('\t', 1)
            refs[r] = s
    peeled = {}
    for r, s in refs.items():
        if r.startswith('refs/tags/') and not r.endswith('^{}'):
            peeled[r[len('refs/tags/'):]] = refs.get(r + '^{}', s)
    return dict(refs=refs, tags=peeled), ''


def listing():
    r = call(['gh', 'repo', 'list', ACCT, '--limit', '400', '--json', 'name,visibility,defaultBranchRef'], True)
    rc, out, err = r
    if rc != 0:
        sys.exit('### THE LISTING REFUSED (exit %d): %s' % (rc, mask(err.strip()[:300])))
    return {x['name']: x for x in json.loads(out.decode('utf-8'))}


def vis_bank():
    m = {}
    for l in rd('repo_visibility.txt').split(NL):
        p = l.split(' | ')
        if len(p) == 3 and p[0] in ('PRIVATE', 'PUBLIC'):
            m[p[1]] = p[0]
    return m


def deposited():
    """data/b860_deposited.txt: each kernel's row, the commit its tag named there"""
    t = rd('b860_deposited.txt')
    out = {}
    for m in re.finditer(r'^## \d+ (SIDE-[\w-]+) (v[\d.]+), KERNEL\n(?:.*\n)*?  the tag (v[\d.]+) at the remote names ([0-9a-f]{12})', t, re.M):
        out[m.group(1)] = (m.group(2), m.group(4))
    return out


# ---------------------------------------------------------------- (17)(a)

B862_HEAD = {r['repo']: r.get('head') for r in json.loads(rd('b863_stands.json'))['rows']}   # ### b864: the head b863 read for each kernel

def stand_of(b, lst, vb, dep):
    k = b['repo']
    s = dict(repo=k, written=b['written'], new=b['new'])
    rc, out, err = gtext(k, 'fetch', 'origin')
    s['fetch'] = 'exit %d' % rc
    row = lst.get(k)
    s['public_listing'] = row['visibility'] if row else 'NOT LISTED'
    s['public_bank'] = vb.get(k, 'NOT IN THE BANK')
    s['default'] = row['defaultBranchRef']['name'] if row and row.get('defaultBranchRef') else None
    rr, why = remote_refs(k)
    if rr is None:
        s['cause'] = 'THE REMOTE NOT READ: ' + mask(why)
        return s
    tc = rr['tags'].get(b['written'])
    s['written_commit'] = tc
    d = dep.get(k)
    s['deposited'] = d[1] if d and d[0] == b['written'] else None
    s['written_vs_deposited'] = 'THE SAME' if tc and s['deposited'] and tc.startswith(s['deposited']) else 'DIFFERS OR NOT READ'
    head = rr['refs'].get('refs/heads/%s' % s['default']) if s['default'] else None
    s['head'] = head
    rc2, tracked, _ = gtext(k, 'rev-parse', 'refs/remotes/origin/%s' % s['default'])
    s['fetched_equal'] = rc2 == 0 and tracked.strip() == head
    s['new_free_remote'] = b['new'] not in rr['tags']
    rc3, _, _ = gtext(k, 'rev-parse', '-q', '--verify', 'refs/tags/%s' % b['new'])
    s['new_free_local'] = rc3 != 0
    if tc and head:
        s['at_tag'] = head == tc
        rc4, cnt, _ = gtext(k, 'rev-list', '--count', '%s..%s' % (tc, head))
        s['ahead_commits'] = int(cnt.strip()) if rc4 == 0 else None
        rc5, _, _ = gtext(k, 'merge-base', '--is-ancestor', tc, head)
        s['tag_ancestor'] = rc5 == 0
        rc6, dif, _ = gtext(k, 'diff', '--name-only', tc, head)
        s['paths_differ'] = [p for p in dif.split(NL) if p]
    pub = s['public_listing'] == 'PUBLIC' and s['public_bank'] == 'PUBLIC'
    bad = [p for p in s.get('paths_differ', []) if not AHEAD_OK.match(p)]
    if not pub:
        s['cause'] = 'NOT PUBLIC'
    elif s['default'] != 'main':
        s['cause'] = 'THE DEFAULT BRANCH IS NOT main'
    elif not (tc and head and s['fetched_equal']):
        s['cause'] = 'NOT READ: the tag, the head or the fetch'
    elif s['written_vs_deposited'] != 'THE SAME':
        s['cause'] = 'THE WRITTEN TAG NOT AT ITS DEPOSITED COMMIT'
    elif bad:
        s['cause'] = 'HEAD AHEAD'
        s['bad_paths'] = bad
    elif head != B862_HEAD.get(k):
        s['cause'] = 'THE HEAD NOT AS b863 READ IT (%s)' % (B862_HEAD.get(k) or 'NONE')[:12]
    elif not (s['new_free_remote'] and s['new_free_local']):
        s['cause'] = 'THE TAG TO BE CUT STANDS'
    else:
        s['cause'] = None
    return s


def stands():
    lst = listing()
    vb = vis_bank()
    dep = deposited()
    L = ['%s -- %s(17)(a): WHAT STANDS, READ BEFORE ANYTHING IS WRITTEN, ONE ROW A KERNEL IN THE ORDER OF THE OPENINGS FILE (tools/b864_readmes.py stands, %s)' % (ACT, RULING, now()), '',
         '### each kernel fetched at the seat`s clone; public by GitHub`s own listing and by data/repo_visibility.txt; the written tag`s commit at the',
         '### remote (ls-remote, the tag peeled) beside data/b860_deposited.txt; the default branch`s head at the remote, AT THE WRITTEN TAG or AHEAD',
         '### OF IT with the commits and the paths that differ; the tag to be cut FREE or TAKEN at the remote and in the clone. No folder, no person.', '']
    rows = []
    for i, b in enumerate(BLOCKS, 1):
        s = stand_of(b, lst, vb, dep)
        rows.append(s)
        pos = ('AT THE WRITTEN TAG' if s.get('at_tag') else 'AHEAD OF IT BY %s COMMIT(S), THE TAG %s ITS ANCESTOR, THE PATHS THAT DIFFER %s' % (
            s.get('ahead_commits'), 'IS' if s.get('tag_ancestor') else 'IS NOT', s.get('paths_differ') or 'NONE')) if 'at_tag' in s else 'NOT READ'
        L.append('## %02d %s %s -> %s' % (i, s['repo'], s['written'], s['new']))
        L.append('  public: GitHub`s listing %s ; the visibility bank %s ; the default branch %s ; fetched %s' % (s['public_listing'], s['public_bank'], s['default'], s['fetch']))
        L.append('  the written tag %s at the remote names %s ; beside data/b860_deposited.txt`s %s: %s' % (s['written'], (s.get('written_commit') or 'NONE')[:12], s.get('deposited'), s.get('written_vs_deposited')))
        L.append('  the head %s ; the fetched branch equal %s ; %s' % ((s.get('head') or 'NONE')[:12], s.get('fetched_equal'), pos))
        L.append('  the tag to be cut %s: %s at the remote, %s in the clone' % (s['new'], 'FREE' if s.get('new_free_remote') else 'TAKEN', 'FREE' if s.get('new_free_local') else 'TAKEN'))
        L.append('  THE ROW: %s' % ('STANDS FOR (17)(c)' if s['cause'] is None else 'NOT PLACED, %s%s' % (s['cause'], (' (%s)' % s['bad_paths']) if s.get('bad_paths') else '')))
        L.append('')
        print('  %02d %-27s %s' % (i, s['repo'], L[-2]))
    n_pub = sum(1 for s in rows if s['public_listing'] == 'PUBLIC' and s['public_bank'] == 'PUBLIC')
    n_free = sum(1 for s in rows if s.get('new_free_remote') and s.get('new_free_local'))
    n_at = sum(1 for s in rows if s.get('at_tag'))
    n_ahead_bad = sum(1 for s in rows if s['cause'] == 'HEAD AHEAD')
    n_ok = sum(1 for s in rows if s['cause'] is None)
    L.append('### ### **WHAT STANDS: PUBLIC %d OF %d ; THE TAG TO BE CUT FREE %d OF %d ; AT THE WRITTEN TAG %d, AHEAD %d ; NOT PLACED, HEAD AHEAD %d ; STANDING FOR (17)(c) %d.**' % (
        n_pub, len(rows), n_free, len(rows), n_at, len(rows) - n_at, n_ahead_bad, n_ok))
    write_bank('b864_stands.txt', NL.join(L) + NL)
    write_json('b864_stands.json', dict(at=now(), rows=rows))


# ---------------------------------------------------------------- (17)(b)

TOK = re.compile(r'`([^`]+)`|(?<![\w/])(same file)\b|(stated at)\b|(:\d+)')


def toks(s):
    for m in TOK.finditer(s):
        if m.group(1) is not None:
            v = m.group(1)
            yield ('file' if v.endswith('.lean') else 'name', v, m.start(1))
        elif m.group(2):
            yield ('same', m.group(2), m.start(2))
        elif m.group(3):
            yield ('stated', m.group(3), m.start(3))
        else:
            yield ('line', m.group(4), m.start(4) + 1)


def prose_cites(s, default_file, row, base=0):
    """a name, then a file where one is named, then a line: a cite; a name with no line before the next name is named alone"""
    cites, cur, last_file = [], None, default_file
    for k, v, pos in toks(s):
        if k == 'name':
            if cur:
                cites.append(cur)
            cur = dict(name=v, file=None, line=None, col=None, row=row, stated=False)
        elif k == 'file':
            last_file = v
            if cur and cur['line'] is None:
                cur['file'] = v
        elif k == 'line' and cur is not None and cur['line'] is None:
            cur['line'] = int(v[1:])
            cur['col'] = base + pos
            if cur['file'] is None:
                cur['file'] = last_file
    if cur:
        cites.append(cur)
    return cites


def row_cites(raw, row, prev_file):
    cells = [c.strip() for c in raw.strip().strip('|').split('|')]
    if len(cells) < 3:
        return [], prev_file
    st, dc, fc = cells[0], cells[1], cells[2]
    names = [v for k, v, p in toks(dc) if k == 'name']
    groups, pos0 = [], raw.index(fc, raw.index(dc) + len(dc))
    for g in fc.split(';'):
        gs = raw.index(g, pos0)
        pos0 = gs + len(g)
        f, lines, stated = None, [], False
        for k, v, p in toks(g):
            if k == 'file':
                f = v
            elif k == 'same':
                f = prev_file
            elif k == 'stated':
                stated = True
            elif k == 'line':
                lines.append((int(v[1:]), gs + p))
        groups.append((f or prev_file, lines, stated))
    flat = [(f, n, p, s) for f, ls, s in groups for n, p in ls]
    cites = []
    if len(flat) == len(names):
        cites = [dict(name=nm, file=f, line=n, col=p, row=row, stated=s) for nm, (f, n, p, s) in zip(names, flat)]
    elif len(names) == 1:
        cites = [dict(name=names[0], file=f, line=n, col=p, row=row, stated=s) for f, n, p, s in flat]
    else:
        cites = [dict(name=' ; '.join(names), file=None, line=None, col=None, row=row, stated=False, unpaired=True)]
    first = groups[0][0] if groups else prev_file
    cites += [c for c in prose_cites(st, first, row, raw.index(st)) if c['line'] is not None]
    return cites, first


def cites_of(b):
    out, named, prev = [], [], None
    for j, l in enumerate(b['lines']):
        row = b['start'] + j
        if l.startswith('|') and not l.startswith('|---') and not l.startswith('| Statement'):
            c, prev = row_cites(l.replace('\\|', '¦'), row, prev)
            out += c
        elif l.strip():
            for c in prose_cites(l, None, row):
                (out if c['line'] is not None else named).append(c)
    return out, named


def decl_re(name, stated):
    last = re.escape(name.split('.')[-1])
    if stated:
        return re.compile(r'^\s*(?:theorem|lemma|def|abbrev|structure)\s+(?:[\w.]+\.)?' + last + r"(?![\w'])", re.I)
    return re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|nonrec|partial|unsafe)\s+)*'
                      r"(?:theorem|lemma|def|abbrev|instance|structure|inductive|class|axiom|opaque)\s+(?:[\w.']+\.)?" + last + r"(?![\w'.])")


def read_cite(k, tag, c, paths, lastdir):
    if c.get('unpaired') or c['file'] is None:
        return dict(c, state='NOT FOUND', cause='the names and the lines of the row are not paired'), lastdir
    f = c['file']
    cand = [p for p in paths if p == f or p.endswith('/' + f)]
    if len(cand) > 1 and lastdir:
        cand = [p for p in cand if p.startswith(lastdir)] or cand
    if len(cand) != 1:
        return dict(c, state='NOT FOUND', cause='the file %s answers %d path(s) at the tag' % (f, len(cand))), lastdir
    p = cand[0]
    lastdir = p.rsplit('/', 1)[0] + '/' if '/' in p else ''
    src = (blob(k, tag, p) or b'').decode('utf-8', 'replace').split(NL)
    R = decl_re(c['name'], c['stated'])
    found = [i + 1 for i, l in enumerate(src) if R.search(l)]
    if c['line'] in found:
        st = 'AT ITS LINE'
        ln = c['line']
    elif len(found) == 1:
        st = 'AT ANOTHER LINE'
        ln = found[0]
    else:
        st = 'NOT FOUND'
        ln = None
    r = dict(c, path=p, state=st, found=found, at=ln, decl=(src[ln - 1].strip()[:160] if ln else None))
    if st == 'NOT FOUND' and len(found) > 1:
        r['cause'] = 'declared at %d lines of the file, none the cited one' % len(found)
    return r, lastdir


def names_of(b):
    k = b['repo']
    rc, tree, _ = gtext(k, 'ls-tree', '-r', '--name-only', b['written'])
    paths = [p for p in tree.split(NL) if p.endswith('.lean')]
    cs, named = cites_of(b)
    out, lastdir = [], ''
    for c in cs:
        r, lastdir = read_cite(k, b['written'], c, paths, lastdir)
        out.append(r)
    return out, named, paths


def control(b, paths):
    """the positive control: a cite of the block moved by one line must read AT ANOTHER LINE, a planted name NOT FOUND"""
    cs, _ = cites_of(b)
    c = [x for x in cs if x['line'] is not None and x['file'] and not x['stated']][0]
    moved, _ = read_cite(b['repo'], b['written'], dict(c, line=c['line'] + 1), paths, '')
    planted, _ = read_cite(b['repo'], b['written'], dict(c, name=c['name'] + '_planted_b864'), paths, '')
    return moved['state'] == 'AT ANOTHER LINE' and planted['state'] == 'NOT FOUND', moved['state'], planted['state']


def names():
    L = ['%s -- %s(17)(b): EACH NAME AN OPENING CITES, READ AT THE WRITTEN TAG (tools/b864_readmes.py names, %s)' % (ACT, RULING, now()), '',
         '### for each row of a block`s table, and each declaration its prose names with a line, the declaration found in the file at the tag',
         '### (git cat-file at the tag in the seat`s clone): AT ITS LINE ; AT ANOTHER LINE, the opening`s line then set to the line found ;',
         '### or NOT FOUND. A name the prose gives with no line (a declaration of another kernel, an axiom, a tag) is listed and not read.',
         '### The declaration`s own line is printed beside each; the seat judges no row`s wording and sets no row side by side by its own reading.',
         '### "stated at" names the file and line where the proposition the theorem proves is defined; that line is read for the name in any case.', '']
    rows = []
    tot = dict(at=0, other=0, nf=0)
    ctl_ok = 0
    for i, b in enumerate(BLOCKS, 1):
        out, named, paths = names_of(b)
        ok, ms, ps = control(b, paths)
        ctl_ok += ok
        L.append('## %02d %s at %s: %d cite(s) ; the control (one cite moved a line: %s ; a planted name: %s): %s' % (
            i, b['repo'], b['written'], len(out), ms, ps, 'AS WANTED' if ok else 'NOT AS WANTED'))
        for r in out:
            key = 'at' if r['state'] == 'AT ITS LINE' else 'other' if r['state'] == 'AT ANOTHER LINE' else 'nf'
            tot[key] += 1
            L.append('  openings :%d %s -- %s :%s%s -- %s%s' % (r['row'], r['name'], r.get('path', r['file']), r['line'], ' (stated at)' if r['stated'] else '',
                     r['state'] + (' :%d (the opening`s :%d set to :%d)' % (r['at'], r['line'], r['at']) if r['state'] == 'AT ANOTHER LINE' else ''),
                     (' ; ' + r['cause']) if r.get('cause') else ''))
            if r.get('decl'):
                L.append('      its line: %s' % r['decl'])
        L.append('  named with no line, not read: %s' % ([c['name'] for c in named] or 'NONE'))
        L.append('')
        rows.append(dict(repo=b['repo'], cites=out, named=[c['name'] for c in named], control=ok))
        print('  %02d %-27s cites %d ; control %s' % (i, b['repo'], len(out), 'AS WANTED' if ok else 'NOT AS WANTED'))
    long3 = ('SIDE-explicit-formula', 'SIDE-kernel', 'SIDE-lv-conservation')
    l_at = sum(1 for r in rows if r['repo'] in long3 for c in r['cites'] if c['state'] == 'AT ITS LINE')
    l_n = sum(len(r['cites']) for r in rows if r['repo'] in long3)
    s_other = sum(1 for r in rows if r['repo'] not in long3 for c in r['cites'] if c['state'] == 'AT ANOTHER LINE')
    s_nf = sum(1 for r in rows if r['repo'] not in long3 for c in r['cites'] if c['state'] == 'NOT FOUND')
    L.append('  THE THREE LONG OPENINGS (%s): AT ITS LINE %d OF %d ; THE FIFTEEN SHORT: AT ANOTHER LINE %d, NOT FOUND %d' % (', '.join(long3), l_at, l_n, s_other, s_nf))
    L.append('  ROWS SET SIDE BY SIDE WITH THEIR DECLARATION: 0 (the seat judges no wording; each declaration`s line is printed beside its cite)')
    L.append('')
    L.append('### ### **THE NAMES: CITES %d ; AT ITS LINE %d ; AT ANOTHER LINE %d ; NOT FOUND %d ; THE CONTROLS AS WANTED %d OF 18.**' % (
        sum(tot.values()), tot['at'], tot['other'], tot['nf'], ctl_ok))
    write_bank('b864_names.txt', NL.join(L) + NL)
    write_json('b864_names.json', dict(at=now(), rows=rows))


# ---------------------------------------------------------------- (17)(c), the composition

def licence_bytes():
    k, tag = LICENCE_FROM
    b = blob(k, tag, 'LICENSE')
    if not b:
        sys.exit('### SIDE-cosmo`s LICENSE NOT READ AT ITS DEPOSITED TAG -- NOTHING SENT')
    return b


def lines_of(b):
    return (b[3:] if b.startswith(BOM) else b).decode('utf-8', 'replace').split('\n')


def licence_plan(b, k, base, cosmo):
    have = blob(k, base, 'LICENSE')
    if b['lic'] == 'ADD MIT':
        rc, tree, _ = gtext(k, 'ls-tree', '--name-only', base)
        other = [p for p in tree.split(NL) if re.match(r'(?i)^(licen[cs]e|copying)', p)]
        if have is not None or other:
            return dict(state='NOT MADE', cause='ADD MIT, but the tree holds %s' % other, bytes=None)
        return dict(state='ADDED', bytes=cosmo, note='SIDE-cosmo`s LICENSE at v0.3.1, %d bytes, sha256 %s' % (len(cosmo), hashlib.sha256(cosmo).hexdigest()[:16]))
    if have is None:
        return dict(state='NOT MADE', cause='STANDS, but no LICENSE at the head', bytes=None)
    if have == cosmo:
        return dict(state='STANDING', bytes=None, note='the same bytes as SIDE-cosmo`s')
    a, c = lines_of(have), lines_of(cosmo)
    first = a[0].strip() if a else ''
    if not first.startswith('MIT'):
        return dict(state='STANDING', bytes=None, note='not an MIT file (the first word of its title line: %s) ; it stands' % (first.split()[0] if first else '?'))
    diff = [i + 1 for i in range(max(len(a), len(c))) if (a[i] if i < len(a) else None) != (c[i] if i < len(c) else None)]
    copy = [i + 1 for i, l in enumerate(c) if l.lower().startswith('copyright') and i < len(a) and a[i].lower().startswith('copyright')]
    bom = '; the byte-order mark at line 1: SIDE-cosmo`s %s, this file`s %s' % ('present' if cosmo.startswith(BOM) else 'absent', 'present' if have.startswith(BOM) else 'absent')
    if diff == copy and len(copy) == 1:
        return dict(state='SET', bytes=cosmo, note='differs from SIDE-cosmo`s at line(s) %s alone, the copyright line, the words not printed%s ; set to SIDE-cosmo`s byte for byte' % (diff, bom))
    if not diff:
        return dict(state='STANDING', bytes=None, note='its lines the same as SIDE-cosmo`s%s ; it stands' % bom)
    return dict(state='STANDING', bytes=None, carried=True, note='differs from SIDE-cosmo`s at line(s) %s, beyond the copyright line %s%s ; it stands, carried' % (diff, copy, bom))


def compose(b, k, base, line_sets):
    """README.md: the opening whole; then, where the kernel has a README, one blank line, the heading, one blank line, and the present
    README from the line after its title line to its end, unaltered save by the change the head line names. Returns (text, notes, opening)."""
    lines = list(b['lines'])
    for ls in line_sets:
        j = ls['row'] - b['start']
        old = ':%d' % ls['line']
        if lines[j][ls['col'] - 1:ls['col'] - 1 + len(old)] != old:
            return None, ['THE LINE CHANGE AT openings :%d NOT AT ITS COLUMN' % ls['row']], None
        lines[j] = lines[j][:ls['col'] - 1] + ':%d' % ls['at'] + lines[j][ls['col'] - 1 + len(old):]
    opening = NL.join(lines) + NL
    present = blob(k, base, 'README.md')
    notes = []
    if b['change'].startswith('NO PRESENT TEXT'):
        if present is not None:
            return None, ['THE HEAD LINE SAYS NO PRESENT TEXT, BUT A README STANDS'], opening
        notes.append('no present README: the opening is the whole README')
        return opening, notes, opening
    if present is None:
        return None, ['NO PRESENT README AT THE HEAD'], opening
    p = present.decode('utf-8')
    if '\r' in p or present.startswith(BOM):
        return None, ['THE PRESENT README HOLDS A CARRIAGE RETURN OR A BYTE-ORDER MARK'], opening
    title, rest = p.split(NL, 1)
    if not title.startswith('# '):
        return None, ['THE PRESENT README`S FIRST LINE IS NO TITLE LINE'], opening
    notes.append('the present README: %d lines, its title line dropped, the rest kept from its line 2 (%s) to its end' % (
        p.count(NL) + (0 if p.endswith(NL) else 1), 'a blank line' if rest.split(NL, 1)[0] == '' else 'not blank'))
    ch = b['change']
    if ch == 'NONE':
        notes.append('the change of the head line: NONE')
    elif ch.startswith('IN THE SECTION HEADED License, CC-BY 4.0 BECOMES MIT'):
        i = rest.find('## License')
        sec = rest[i:] if i >= 0 else ''
        if i >= 0 and rest.count('## License') == 1 and sec.count('CC-BY 4.0') == 1 and rest.count('CC-BY 4.0') == 1:
            j = i + sec.index('CC-BY 4.0')
            rest = rest[:j] + 'MIT' + rest[j + len('CC-BY 4.0'):]
            notes.append('MADE: in the section headed License, the words "CC-BY 4.0" (found once) set to "MIT"')
        else:
            notes.append('NOT MADE, CARRIED: the words "CC-BY 4.0" found %d time(s) in the section, %d in the whole' % (sec.count('CC-BY 4.0'), rest.count('CC-BY 4.0')))
    elif ch.startswith('IN THE SECTION HEADED License, THE SENTENCE AFTER "MIT." IS REMOVED'):
        i = rest.find('## License')
        sec = rest[i:] if i >= 0 else ''
        if i >= 0 and rest.count('## License') == 1 and sec.count('MIT.') == 1 and re.match(r'^## License\n\nMIT\.\n', sec):
            tail = sec[len('## License\n\nMIT.\n'):]
            kept = rest[:i] + '## License\n\nMIT.\n'
            gone = [l for l in tail.split(NL) if l.strip()]
            if tail.endswith(NL) and '\n\n' not in tail.rstrip(NL) and not tail.strip().startswith('#'):
                rest = kept
                notes.append('MADE: in the section headed License, the sentence after "MIT." removed to the file`s end, %d line(s) of %d characters, its words printed nowhere ; the section reads "MIT."' % (len(gone), len(tail)))
            else:
                notes.append('NOT MADE, CARRIED: the text after "MIT." is not one paragraph to the file`s end')
        else:
            notes.append('NOT MADE, CARRIED: the section`s "MIT." not found once as its first line')
    elif ch.startswith('THE PRESENT FIRST PARAGRAPH'):
        parts = rest.split(NL)
        if parts[0] == '' and len(parts) > 2 and parts[1].strip() and parts[2] == '' and rest.count(parts[1]) == 1:
            n = len(parts[1])
            rest = NL.join([parts[0]] + parts[3:])
            notes.append('MADE: the present first paragraph (one line of %d characters, found once) left out, with the blank line after it' % n)
        else:
            notes.append('NOT MADE, CARRIED: the present first paragraph not found as one line between blank lines')
    else:
        return None, ['THE HEAD LINE`S CHANGE IS NOT ONE THE TOOL KNOWS'], opening
    text = opening + NL + HEADING + NL + NL + rest
    return text, notes, opening


def plan(b, s, names_row, cosmo):
    """what (17)(c) makes for one kernel, from the stands row and the names row; nothing written"""
    k = b['repo']
    if s['cause'] is not None:
        return dict(repo=k, placed=False, cause='NOT PLACED, ' + s['cause'])
    nf = [c for c in names_row['cites'] if c['state'] == 'NOT FOUND']
    if nf:
        return dict(repo=k, placed=False, cause='NOT PLACED, A NAME NOT FOUND (%s)' % ', '.join(c['name'] for c in nf))
    base = s['head']
    line_sets = [c for c in names_row['cites'] if c['state'] == 'AT ANOTHER LINE']
    text, notes, opening = compose(b, k, base, line_sets)
    if text is None:
        return dict(repo=k, placed=False, cause='NOT PLACED, ' + notes[0])
    sc = scan_text(opening)
    if any(sc.values()):
        return dict(repo=k, placed=False, cause='NOT PLACED, THE SCAN OF THE OPENING: %s' % {a: v for a, v in sc.items() if v})
    lic = licence_plan(b, k, base, cosmo)
    files = {'README.md': text.encode('utf-8')}
    if lic['bytes'] is not None:
        files['LICENSE'] = lic['bytes']
    return dict(repo=k, placed=None, base=base, new=b['new'], files=files, notes=notes, lic=lic, scan=sc,
                line_sets=[dict(row=c['row'], old=c['line'], new=c['at'], name=c['name']) for c in line_sets],
                readme_sha=hashlib.sha256(files['README.md']).hexdigest(), opening_lines=opening.count(NL))


def show_plan(i, pl, L):
    L.append('## %02d %s' % (i, pl['repo']))
    if pl['placed'] is False:
        L.append('  ' + pl['cause'])
        return
    L.append('  the commit, on the default branch`s head %s, its paths %s, its words "%s"' % (pl['base'][:12], sorted(pl['files']), WORDS))
    L.append('  README.md: the opening, %d lines (the scan of the opening: %s) ; %s' % (pl['opening_lines'], 'NO HIT' if not any(pl['scan'].values()) else pl['scan'],
             'then a blank line, "%s", a blank line and the present text' % HEADING if not pl['notes'][0].startswith('no present') else 'the whole README'))
    for n in pl['notes']:
        L.append('    ' + n)
    for ls in pl['line_sets']:
        L.append('    the line of %s in the opening set from :%d to :%d' % (ls['name'], ls['old'], ls['new']))
    L.append('    the composed README: %d bytes, sha256 %s' % (len(pl['files']['README.md']), pl['readme_sha'][:16]))
    L.append('  LICENSE: %s ; %s' % (pl['lic']['state'], pl['lic'].get('note') or pl['lic'].get('cause')))
    L.append('  the tag %s, annotated, its words the same, cut at the commit and pushed' % pl['new'])


def dry():
    print('%s -- %s(2)(ht): THE READMEs TOOL`S DRY RUN: FOR EACH KERNEL THE COMMIT AND THE TAG, NOTHING WRITTEN (%s)' % (ACT, RULING, now()))
    cosmo = licence_bytes()
    L = []
    for i, b in enumerate(BLOCKS, 1):
        k = b['repo']
        rr, why = remote_refs(k)
        head = rr['refs'].get('refs/heads/main') if rr else None
        rc, tracked, _ = gtext(k, 'rev-parse', 'refs/remotes/origin/main')
        base = tracked.strip() if rc == 0 else None
        s = dict(cause=None if base else 'NOT READ', head=base)
        out, named, paths = names_of(b)
        pl = plan(b, s, dict(cites=out), cosmo)
        show_plan(i, pl, L)
        if pl['placed'] is not False:
            L.append('  (the remote`s head %s ; the clone`s fetched branch %s: %s)' % ((head or 'NONE')[:12], (base or 'NONE')[:12], 'EQUAL' if head == base else 'NOT EQUAL: the stands read fetches first'))
            for p in sorted(pl['files']):
                call(['git', '-C', clone(k), 'hash-object', '--stdin'], False)
            call(['git', '-C', clone(k), 'mktree'], False)
            call(['git', '-C', clone(k), 'commit-tree', '<tree>', '-p', pl['base'][:12], '-m', WORDS], False)
            call(['git', '-C', clone(k), 'push', 'origin', '<commit>:refs/heads/main'], False)
            call(['git', '-C', clone(k), 'tag', '-a', pl['new'], '<commit>', '-m', WORDS], False)
            call(['git', '-C', clone(k), 'push', 'origin', 'refs/tags/%s' % pl['new']], False)
        print(NL.join(L))
        L = []
    w = sum(1 for s in SENT if s[1] and re.search(r' (hash-object -w|mktree|commit-tree|push|tag -a|fetch)\b', s[0]))
    print('### ### **THE DRY RUN: WRITING CALLS PRINTED %d, SENT %d ; READS SENT %d (ls-remote, rev-parse, cat-file, ls-tree) ; NO OBJECT, NO REF AND NO BANK WRITTEN.**' % (
        sum(1 for s in SENT if not s[1]), w, sum(1 for s in SENT if s[1])))


# ---------------------------------------------------------------- (17)(c), the commit and the tag

def make_commit(k, pl):
    """the tree of the head with the two entries set; a commit on the head; nothing in the working tree, the index or a local branch"""
    blobs = {}
    for p, data in pl['files'].items():
        rc, out, err = git(k, 'hash-object', '-w', '--stdin', data=data)
        if rc != 0:
            return None, 'hash-object exit %d' % rc
        blobs[p] = out.decode().strip()
    rc, out, err = git(k, 'ls-tree', pl['base'])
    entries = []
    for l in out.decode('utf-8').split(NL):
        if not l:
            continue
        meta, path = l.split('\t', 1)
        if path in blobs:
            continue
        entries.append(l)
    for p, sha in blobs.items():
        entries.append('100644 blob %s\t%s' % (sha, p))
    rc, out, err = git(k, 'mktree', data=(NL.join(entries) + NL).encode('utf-8'))
    if rc != 0:
        return None, 'mktree exit %d' % rc
    tree = out.decode().strip()
    rc, out, err = call(['git', '-C', clone(k), '-c', 'user.name=' + ACCT, '-c', 'user.email=' + ACCT + '@users.noreply.github.com',
                         'commit-tree', tree, '-p', pl['base'], '-m', WORDS], True)
    if rc != 0:
        return None, 'commit-tree exit %d' % rc
    c = out.decode().strip()
    rc, out, err = gtext(k, 'diff-tree', '--no-commit-id', '--name-only', '-r', pl['base'], c)
    diff = sorted(p for p in out.split(NL) if p)
    if not diff or any(p not in PATHS for p in diff) or sorted(diff) != sorted(pl['files']):
        return None, 'THE DIFF HOLDS %s, NOT THE PATHS PLANNED %s -- REFUSED' % (diff, sorted(pl['files']))
    return c, diff


def prior(k, base, rr):
    """after a stop: a commit of this tool already on the head, its parent the stands head"""
    head = rr['refs'].get('refs/heads/main')
    if head == base:
        return None
    rc, msg, _ = gtext(k, 'log', '-1', '--format=%P%n%B', head)
    parts = msg.split(NL, 1)
    if rc == 0 and parts[0].strip() == base and parts[1].strip() == WORDS:
        return head
    return False


def place(part):
    if part != 1:
        sys.exit('### THE PART IS 1 (one kernel at this act)')
    st = {r['repo']: r for r in json.loads(rd('b864_stands.json'))['rows']}
    nm = {r['repo']: r for r in json.loads(rd('b864_names.json'))['rows']}
    cosmo = licence_bytes()
    mine = BLOCKS[(part - 1) * PART_SIZE:part * PART_SIZE]
    L = ['%s -- %s(17)(c): THE COMMIT AND THE TAG, PART %d OF 1, KERNEL %d TO %d OF THE REPOSITORY LIST (tools/b864_readmes.py place %d, %s)' % (
        ACT, RULING, part, (part - 1) * PART_SIZE + 1, part * PART_SIZE, part, now()), '',
         '### each kernel`s state read again before anything is written to it (fetch, ls-remote): the head the stands bank read, the tag to be',
         '### cut free; the README composed and the licence file set; one commit of the two paths at most, on the head, refused where its diff',
         '### holds another path; one push of it to the default branch with no force; the annotated tag cut at it and pushed; the remote read', '### back. No folder, no person, no word of a licence`s copyright line.', '']
    rows = []
    for i, b in enumerate(mine, (part - 1) * PART_SIZE + 1):
        k = b['repo']
        s = st[k]
        print('  %02d %s' % (i, k))
        pl = plan(b, s, nm[k], cosmo)
        if pl['placed'] is False:
            show_plan(i, pl, L)
            rows.append(dict(repo=k, placed=False, cause=pl['cause']))
            L.append('')
            continue
        rc, _, _ = gtext(k, 'fetch', 'origin')
        rr, why = remote_refs(k)
        if rr is None:
            L.append('## %02d %s' % (i, k))
            L.append('  NOT PLACED, THE REMOTE NOT READ AGAIN: %s' % mask(why))
            rows.append(dict(repo=k, placed=False, cause='THE REMOTE NOT READ AGAIN'))
            L.append('')
            continue
        pr = prior(k, s['head'], rr)
        if pr is False:
            show_plan(i, pl, L)
            L.append('  NOT PLACED, THE HEAD MOVED SINCE THE STANDS READ: %s, not %s' % (rr['refs'].get('refs/heads/main', 'NONE')[:12], s['head'][:12]))
            rows.append(dict(repo=k, placed=False, cause='THE HEAD MOVED SINCE THE STANDS READ'))
            L.append('')
            continue
        show_plan(i, pl, L)
        if pr:
            c = pr
            rc, out, _ = gtext(k, 'diff-tree', '--no-commit-id', '--name-only', '-r', s['head'], c)
            diff = sorted(p for p in out.split(NL) if p)
            L.append('  THE COMMIT %s STANDS ON THE HEAD FROM BEFORE A STOP, its paths %s: not made again, not pushed again' % (c[:12], diff))
            pushed = 'BEFORE A STOP'
        else:
            c, diff = make_commit(k, pl)
            if c is None:
                L.append('  NOT PLACED, ' + diff)
                rows.append(dict(repo=k, placed=False, cause=diff))
                L.append('')
                continue
            rc, out, err = call(['git', '-C', clone(k), 'push', 'origin', '%s:refs/heads/main' % c], True)
            wf = re.findall(r'(?m)^remote: .*$', err)
            pushed = 'exit %d' % rc
            L.append('  the commit %s, its paths %s ; the push to the default branch, no force: %s' % (c[:12], diff, pushed))
            if rc != 0:
                L.append('  NOT PLACED, THE PUSH REFUSED: %s' % mask(err.strip().replace(NL, ' | ')[:300]))
                rows.append(dict(repo=k, placed=False, cause='THE PUSH REFUSED', commit=c))
                L.append('')
                continue
        tagged = rr['tags'].get(b['new'])
        if tagged and tagged != c:
            L.append('  NOT PLACED, THE TAG %s STANDS AT %s, NOT AT THE COMMIT' % (b['new'], tagged[:12]))
            rows.append(dict(repo=k, placed=False, cause='THE TAG TO BE CUT STANDS ELSEWHERE', commit=c))
            L.append('')
            continue
        rcl, _, _ = gtext(k, 'rev-parse', '-q', '--verify', 'refs/tags/%s' % b['new'])
        if rcl != 0:
            rc, out, err = call(['git', '-C', clone(k), '-c', 'user.name=' + ACCT, '-c', 'user.email=' + ACCT + '@users.noreply.github.com',
                                 'tag', '-a', b['new'], c, '-m', WORDS], True)
            L.append('  the tag %s cut at %s, annotated: exit %d' % (b['new'], c[:12], rc))
        else:
            rc0, lc, _ = gtext(k, 'rev-parse', '%s^{commit}' % b['new'])
            if lc.strip() != c:
                L.append('  NOT PLACED, THE TAG %s STANDS IN THE CLONE AT ANOTHER COMMIT' % b['new'])
                rows.append(dict(repo=k, placed=False, cause='THE TAG STANDS IN THE CLONE ELSEWHERE', commit=c))
                L.append('')
                continue
            L.append('  the tag %s stands in the clone at the commit from before a stop' % b['new'])
        if not tagged:
            rc, out, err = call(['git', '-C', clone(k), 'push', 'origin', 'refs/tags/%s' % b['new']], True)
            L.append('  the tag pushed, no force: exit %d' % rc)
            if rc != 0:
                L.append('  NOT PLACED IN FULL, THE TAG`S PUSH REFUSED: %s' % mask(err.strip().replace(NL, ' | ')[:300]))
                rows.append(dict(repo=k, placed=False, cause='THE TAG`S PUSH REFUSED', commit=c))
                L.append('')
                continue
        rr2, _ = remote_refs(k)
        h2 = rr2['refs'].get('refs/heads/main') if rr2 else None
        t2 = rr2['tags'].get(b['new']) if rr2 else None
        w2 = rr2['tags'].get(b['written']) if rr2 else None
        ok = h2 == c and t2 == c and w2 == s['written_commit']
        L.append('  read back at the remote: the head %s, the tag %s at %s, the written tag %s at %s (%s) -- %s' % (
            (h2 or 'NONE')[:12], b['new'], (t2 or 'NONE')[:12], b['written'], (w2 or 'NONE')[:12], 'UNMOVED' if w2 == s['written_commit'] else 'MOVED',
            'PLACED' if ok else 'NOT AS WANTED'))
        rows.append(dict(repo=k, placed=ok, commit=c, paths=diff, tag=b['new'], licence=pl['lic']['state'], notes=pl['notes'],
                         line_sets=pl['line_sets'], readme_sha=pl['readme_sha'], written_unmoved=w2 == s['written_commit']))
        L.append('')
    n = sum(1 for r in rows if r['placed'])
    L.append('### ### **PART %d: PLACED %d OF %d ; NOT PLACED %d%s.**' % (part, n, len(rows), len(rows) - n,
             (' (' + ' ; '.join('%s: %s' % (r['repo'], r['cause']) for r in rows if not r['placed']) + ')') if n < len(rows) else ''))
    write_bank('b864_commits_%d.txt' % part, NL.join(L) + NL)
    write_json('b864_commits_%d.json' % part, dict(at=now(), part=part, rows=rows))


# ---------------------------------------------------------------- (17)(d)

def adv(k):
    st, body = visit('https://github.com/%s/%s.git/info/refs?service=git-upload-pack' % (ACCT, k))
    if st != 200:
        return None, st
    refs = {}
    for s, n in re.findall(rb'([0-9a-f]{40}) (refs/[^\x00\n ]+)', body):
        refs[n.decode()] = s.decode()
    return refs, st


def readback():
    rows = []
    for p in (1, 2, 3):
        f = os.path.join(D, 'b864_commits_%d.json' % p)
        if os.path.exists(f):
            rows += json.loads(rd('b864_commits_%d.json' % p))['rows']
    st = {r['repo']: r for r in json.loads(rd('b864_stands.json'))['rows']}
    L = ['%s -- %s(17)(d): THE READ BACK, AS A VISITOR READS, NOTHING OF THE SEAT`S SENT BUT THE REQUEST (tools/b864_readmes.py readback, %s)' % (ACT, RULING, now()), '',
         '### for each kernel placed: README.md and LICENSE at the new tag (https://raw.githubusercontent.com/<account>/<kernel>/<tag>/<file>, GET, a',
         '### generic agent, nothing of the seat`s sent) beside the bytes of the commit in the seat`s clone; the refs as GitHub serves them to any visitor',
         '### (https://github.com/<account>/<kernel>.git/info/refs): the new tag listed at the commit, the written tag at the commit it stood at.', '']
    same = ans = listed = unmoved = 0
    placed = [r for r in rows if r['placed']]
    for i, r in enumerate(placed, 1):
        k = r['repo']
        b = block(k)
        L.append('## %02d %s %s' % (i, k, r['tag']))
        for p in PATHS:
            want = blob(k, r['commit'], p)
            code, got = visit('https://raw.githubusercontent.com/%s/%s/%s/%s' % (ACCT, k, r['tag'], p))
            if code != 200:
                L.append('  %s: NOT READ WITH ITS CAUSE (HTTP %s)' % (p, code))
                continue
            eq = got == want
            if p == 'README.md':
                same += eq
                L.append('  README.md at %s: %d bytes, sha256 %s, beside the commit`s %s: %s' % (r['tag'], len(got), hashlib.sha256(got).hexdigest()[:16],
                         hashlib.sha256(want or b'').hexdigest()[:16], 'SAME' if eq else 'DIFFERS'))
            else:
                ans += 1
                L.append('  LICENSE at %s: ANSWERS (HTTP 200, %d bytes), %s the commit`s bytes ; the licence file %s at this act' % (r['tag'], len(got), 'the same as' if eq else 'NOT the same as', r['licence']))
        refs, code = adv(k)
        if refs is None:
            L.append('  the refs: NOT READ WITH ITS CAUSE (HTTP %s)' % code)
        else:
            t = refs.get('refs/tags/%s^{}' % r['tag'], refs.get('refs/tags/%s' % r['tag']))
            w = refs.get('refs/tags/%s^{}' % b['written'], refs.get('refs/tags/%s' % b['written']))
            listed += t == r['commit']
            unmoved += w == st[k]['written_commit']
            L.append('  the refs as served: the new tag %s %s ; the written tag %s at %s, %s ; the default branch at %s' % (
                r['tag'], ('LISTED at %s' % t[:12]) if t == r['commit'] else 'NOT AT THE COMMIT (%s)' % (t or 'ABSENT')[:12], b['written'], (w or 'NONE')[:12],
                'UNMOVED' if w == st[k]['written_commit'] else 'MOVED', (refs.get('refs/heads/main') or 'NONE')[:12]))
        L.append('')
    n = len(placed)
    L.append('### ### **THE READ BACK: KERNELS PLACED %d ; README SAME %d OF %d ; LICENSE ANSWERS %d OF %d ; THE NEW TAG LISTED AT ITS COMMIT %d OF %d ; THE WRITTEN TAG UNMOVED %d OF %d.**' % (
        n, same, n, ans, n, listed, n, unmoved, n))
    write_bank('b864_readback.txt', NL.join(L) + NL)


def join():
    parts = ['b864_stands.txt', 'b864_names.txt', 'b864_commits_1.txt', 'b864_readback.txt']
    L = ['%s -- %s(17): THE OPENINGS AND THE LICENCE FILES, THE WHOLE: THE BANKS OF (17)(a) TO (d) JOINED BY THEIR FOOTERS (tools/b864_readmes.py join, %s)' % (ACT, RULING, now()), '']
    for p in parts:
        t = rd(p)
        foot = [l for l in t.split(NL) if l.startswith('### ### **')]
        L.append('## data/%s, %d bytes, sha256 %s' % (p, len(t.encode('utf-8')), hashlib.sha256(t.encode('utf-8')).hexdigest()[:16]))
        L.append('  ' + (foot[-1] if foot else 'NO FOOTER'))
        L.append('')
    rows = []
    for p in (1,):
        rows += json.loads(rd('b864_commits_%d.json' % p))['rows']
    L.append('## EACH KERNEL, IN THE ORDER OF THE OPENINGS FILE')
    for r in rows:
        L.append('  %-27s %s' % (r['repo'], ('PLACED at %s, the commit %s, its paths %s, the licence file %s' % (r['tag'], r['commit'][:12], r['paths'], r['licence']))
                                   if r['placed'] else 'NOT PLACED WITH ITS CAUSE: %s' % r['cause']))
    L.append('')
    n = sum(1 for r in rows if r['placed'])
    L.append('### ### **THE OPENINGS AND THE LICENCE FILES: PLACED %d OF %d ; NOT PLACED %d.**' % (n, len(rows), len(rows) - n))
    write_bank('b864_readmes.txt', NL.join(L) + NL)


# ---------------------------------------------------------------- the search, by the syntax tree

def search():
    src = io.open(os.path.abspath(__file__), encoding='utf-8').read()
    tree = ast.parse(src)
    funcs = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
    skip = set(id(n) for n in ast.walk(funcs['search']))
    if isinstance(tree.body[0], ast.Expr):
        skip.add(id(tree.body[0].value))
    for f in funcs.values():
        if f.body and isinstance(f.body[0], ast.Expr) and isinstance(f.body[0].value, ast.Constant):
            skip.add(id(f.body[0].value))
    parent = {}
    for n in ast.walk(tree):
        for c in ast.iter_child_nodes(n):
            parent[id(c)] = n

    def owner(n):
        while id(n) in parent:
            n = parent[id(n)]
            if isinstance(n, ast.FunctionDef):
                return n.name
        return '<module>'
    ACTIONS = [
        ('a forced push', r'(?i)--force|^-f$|--force-with-lease|^\+|--mirror'),
        ('a tag moved or deleted', r'(?i)^-f$|^--delete$|^-d$|tag -d|tag -f|:refs/tags'),
        ('a branch deleted', r'(?i)^-D$|^branch$|--delete|^:refs/heads'),
        ('a release', r'(?i)release'),
        ('a dispatch', r'(?i)dispatch|workflow run|/actions'),
        ('a setting or a visibility', r'--visibility|^edit$|^(PATCH|PUT|DELETE)$|has_issues|has_wiki|has_pages|default_branch|^archive|^unarchive'),
        ('a call to Zenodo', r'(?i)zenodo'),
        ('a credential', r'(?i)authorization|^token|_token|auth\s+token|credential'),
        ('a write to the working tree or the index', r'(?i)^add$|^checkout$|^switch$|^reset$|^restore$|^commit$|^merge$|^rebase$|^stash$'),
    ]
    STR = [(n, n.value) for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in skip]
    L = ['%s -- %s(2)(ht): THE SEARCH OF THE READMEs TOOL BY ITS SYNTAX TREE, BEFORE ITS RUN (%s ; tools/b864_readmes.py search ; the tool`s sha256 %s)' % (
        ACT, RULING, now(), hashlib.sha256(src.encode('utf-8')).hexdigest()[:16]), '']
    sub = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and isinstance(n.func.value, ast.Name)
           and n.func.value.id in ('subprocess', 'os') and n.func.attr in ('run', 'Popen', 'call', 'check_call', 'check_output', 'system', 'popen', 'startfile')]
    L.append('## THE PLACES A COMMAND IS SENT: %d' % len(sub))
    for n in sub:
        L.append('  :%d in %s() %s.%s, its list built by its caller' % (n.lineno, owner(n), n.func.value.id, n.func.attr))
    bad = []
    L.append('## THE CALLS THROUGH call() AND git() AND gtext(), EACH BY ITS LITERAL WORDS')
    kinds = {}
    for n in ast.walk(tree):
        if not (isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ('call', 'git', 'gtext')):
            continue
        if owner(n) in ('git', 'gtext') and n.func.id == 'call' or owner(n) == 'gtext' and n.func.id == 'git':
            L.append('  :%d in %s() the pass-through of %s()' % (n.lineno, owner(n), owner(n)))
            continue
        if n.func.id == 'call':
            a0 = n.args[0]
            if isinstance(a0, ast.BinOp):
                a0 = a0.left
            lit = [e.value if isinstance(e, ast.Constant) else '<%s>' % type(e).__name__ for e in a0.elts] if isinstance(a0, (ast.List,)) else ['<NOT A LIST>']
            words = [x for x in lit if isinstance(x, str) and not x.startswith('<') and x not in ('-C', '-c')]
        else:
            lit = [e.value if isinstance(e, ast.Constant) else '<%s>' % type(e).__name__ for e in n.args]
            words = ['git'] + [x for x in lit[1:] if isinstance(x, str) and not x.startswith('<')]
        verb = ' '.join(words[:2]) if words and words[0] == 'gh' else ('git ' + next((w for w in words[1:] if not w.startswith('user.')), '?')) if words and words[0] == 'git' else '?'
        if words[:3] == ['gh', 'repo', 'list']:
            verb = 'gh repo list'
        OK = ('git fetch', 'git ls-remote', 'git rev-parse', 'git rev-list', 'git merge-base', 'git diff', 'git ls-tree', 'git cat-file', 'git hash-object',
              'git mktree', 'git commit-tree', 'git diff-tree', 'git log', 'git push', 'git tag', 'gh repo list')
        good = verb in OK
        if verb == 'git push':
            good = good and len(lit) >= 2 and all(not (isinstance(x, str) and x.startswith(('-', '+'))) for x in lit if isinstance(x, str) and x not in ('-C',))
        if verb == 'git tag':
            good = good and '-a' in lit and not any(x in lit for x in ('-f', '-d', '--delete', '--force'))
        if verb == 'git hash-object':
            good = owner(n) == 'make_commit' or (owner(n) == 'dry' and '-w' not in lit)
        if not good:
            bad.append(n.lineno)
        kinds[verb] = kinds.get(verb, 0) + 1
        L.append('  :%d in %s() %s ; its literal words %s ; %s' % (n.lineno, owner(n), verb, [x for x in lit if x != ACCT], 'AS WANTED' if good else 'NOT AS WANTED'))
    w_owners, w_dry = {}, 0
    for n in ast.walk(tree):
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ('call', 'git'):
            elts = n.args[0].elts if n.func.id == 'call' and isinstance(n.args[0], ast.List) else n.args
            lit = [e.value for e in elts if isinstance(e, ast.Constant) and isinstance(e.value, str)]
            sent = not (n.func.id == 'call' and len(n.args) > 1 and isinstance(n.args[1], ast.Constant) and n.args[1].value is False)
            for v in ('push', 'tag', 'commit-tree', 'mktree', 'hash-object', 'fetch'):
                if v in lit:
                    if sent:
                        w_owners.setdefault(v, set()).add(owner(n))
                    else:
                        w_dry += 1
    L.append('## THE WRITES SENT, BY THEIR FUNCTION: %s' % {k: sorted(v) for k, v in sorted(w_owners.items())})
    L.append('  the writing calls of dry(), each with send False, printed and not sent: %d' % w_dry)
    vr = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == 'Request']
    L.append('## THE VISITOR`S REQUESTS (urllib Request): %d, each with its headers %s and its method %s' % (
        len(vr), [ast.unparse(k.value) for n in vr for k in n.keywords if k.arg == 'headers'], [ast.unparse(k.value) for n in vr for k in n.keywords if k.arg == 'method']))
    L.append('')
    L.append('## EACH ACTION (2)(ht) FORBIDS, SEARCHED IN EVERY STRING OF THE TOOL BUT THIS SEARCH`S OWN AND THE DOCSTRINGS')
    tot = 0
    for name, pat in ACTIONS:
        hits = [(n.lineno, v) for n, v in STR if re.search(pat, v)]
        tot += len(hits)
        L.append('  %-45s %d %s' % (name, len(hits), ' ; '.join(':%d %r' % (a, v[:60]) for a, v in hits)))
    L.append('')
    L.append('### ### **THE SEARCH OF THE READMEs TOOL BY ITS SYNTAX TREE: COMMANDS SENT IN %d PLACE(S) ; CALLS %d BY KIND %s, NOT AS WANTED %d ; A STRING THAT NAMES A FORBIDDEN ACTION %d.**' % (
        len(sub), sum(kinds.values()), kinds, len(bad), tot))
    t = NL.join(L) + NL
    print(t)
    return t, len(bad), tot


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    if mode == 'search':
        t, b, h = search()
        write_bank(sys.argv[2] if len(sys.argv) > 2 and re.match(r'^b864_readmes_search_\d\.txt$', sys.argv[2]) else 'b864_readmes_search.txt', t)
    elif mode == 'dry':
        dry()
    elif mode == 'stands':
        stands()
    elif mode == 'names':
        names()
    elif mode == 'place':
        place(int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 0)
    elif mode == 'readback':
        readback()
    elif mode == 'join':
        join()
    else:
        sys.exit('usage: b864_readmes.py search|dry|stands|names|place N|readback|join')
