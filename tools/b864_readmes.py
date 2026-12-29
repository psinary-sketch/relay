"""b864 (R474)(17)(a) to (d): ONE LINE OF THE README OF FOUR KERNELS. In SIDE-cosmo, SIDE-trivium, SIDE-bijection and SIDE-meta, in
that order: what stands read, the run of (17)(c) counted at the head, one commit of README.md that replaces the run and changes no other
byte, one push with no force, the annotated next tag cut at that commit and pushed, and the read back as a visitor reads.

Written new at step zero by the Write tool over the READMEs tool carried from b863 (tools/b863_readmes.py; data/b864_carry_readmes.txt),
whose openings and licence file are not this act's; b863's routes kept where they serve: the one place a command is
sent (call), the remote read by ls-remote with each tag peeled, the commit built in the clone's store from the head's tree with one entry
set (hash-object, mktree, commit-tree), refused where its diff holds a path but README.md, the push of that commit to main with no force,
the annotated tag, the visitor's GET with a generic agent and no credential. The four runs, their words and the tags are read from the
ferry's own clause (17) (data/b864_ferry.txt, its sha256 pinned), never typed here.

  python -X utf8 -u tools/b864_readmes.py search|dry|stands|runs|place <kernel>|readback|join
    search    the search of this tool by its syntax tree, before its run: data/b864_readmes_search.txt
    dry       for each kernel the reads of (a) and (b) and the change (c) would make, one line out and one line in; writes nothing
    stands    (17)(a): data/b864_stands.txt and .json          runs   (17)(b): data/b864_runs.txt and .json
    place K   (17)(c) for the kernel K alone, the kernels in order: data/b864_commits_<K>.txt and .json
    readback  (17)(d): data/b864_readback.txt and .json        join   the four commit banks joined: data/b864_commits.txt

Its limits ((17), (15)): it writes in the seat's clone the blob, the tree and the commit of (c) and the annotated tag, and no other ref: the
working tree, the index and every local branch stand as they stood (main is moved by the levelling route, tools/b864_level.py, alone). It
holds no call that forces a push, moves or deletes a tag, deletes a branch, makes a release, changes a setting or the visibility of a
repository, or sends anything to Zenodo. It reads no credential and prints none; it prints neither the account's name nor a person's
name, nor a host's folder. No Lean file, licence file or workflow file is read into a commit.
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
PATH = 'README.md'
WORDS = 'One line of the README set by the ruling (R474)(17)'   # ### (17)(c): "its words naming this ruling and no person"; the tag's the same
HEADING = '## Build and history'
FERRY_SHA = '351e462e09d08290'
ORDER = ('SIDE-cosmo', 'SIDE-trivium', 'SIDE-bijection', 'SIDE-meta')
CUT_BY = {'SIDE-cosmo': 'b863_commits_1.json', 'SIDE-trivium': 'b862_commits_3.json', 'SIDE-bijection': 'b862_commits_1.json',
          'SIDE-meta': 'b862_commits_3.json'}   # ### (17)(a): "beside the tag b862 or b863 cut (data/b862_commits_1.txt to _3.txt; data/b863_commits_1.txt)"
NAV_LINE = {'SIDE-cosmo': 60, 'SIDE-trivium': 75, 'SIDE-bijection': 51, 'SIDE-meta': 32}   # ### (17)(b): the navigator's lines; the seat's count governs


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


# ---------------------------------------------------------------- the clause, read from the ferry

def clause():
    raw = open(os.path.join(D, 'b864_ferry.txt'), 'rb').read()
    if not hashlib.sha256(raw).hexdigest().startswith(FERRY_SHA):
        sys.exit('### THE FERRY IS NOT AT ITS DELIVERED DIGEST -- NOTHING SENT')
    t = raw.decode('utf-8')
    i = t.find('(17) ONE LINE OF THE README OF FOUR KERNELS')
    a = t.find('(a) WHAT STANDS', i)
    c = t.find('(c) THE COMMIT AND THE TAG.', i)
    d = t.find('(d) THE READ BACK', i)
    if min(i, a, c, d) < 0 or not (i < a < c < d):
        sys.exit('### CLAUSE (17) NOT FOUND IN ITS PARTS IN THE FERRY -- NOTHING SENT')
    ca = t[a:c]
    cc = t[c:d]
    mn = re.search(r'the newest tag, (v[\d.]+), (v[\d.]+), (v[\d.]+) and (v[\d.]+) in that order', ca)
    mx = re.search(r'the next tag, (v[\d.]+), (v[\d.]+), (v[\d.]+) and (v[\d.]+) in that order', ca)
    runs = {}
    for m in re.finditer(r'IN (SIDE-[\w-]+): the run "([^"]+)" becomes "([^"]+)"; the tag (v[\d.]+)\.', cc):
        runs[m.group(1)] = (m.group(2), m.group(3), m.group(4))
    ms = re.search(r'IN (SIDE-[\w-]+): the same run becomes the same words; the tag (v[\d.]+)\.', cc)
    if ms and 'SIDE-bijection' in runs:
        runs[ms.group(1)] = (runs['SIDE-bijection'][0], runs['SIDE-bijection'][1], ms.group(2))
    if not (mn and mx) or sorted(runs) != sorted(ORDER):
        sys.exit('### THE TAGS OR THE FOUR RUNS NOT READ FROM (17) -- NOTHING SENT')
    out = []
    for j, k in enumerate(ORDER):
        old, new, tag = runs[k]
        if tag != mx.group(j + 1):
            sys.exit('### %s: THE TAG OF (17)(c) %s IS NOT THE NEXT TAG OF (17)(a) %s -- NOTHING SENT' % (k, tag, mx.group(j + 1)))
        out.append(dict(repo=k, newest=mn.group(j + 1), new=tag, old=old, to=new))
    return out


KERNELS = clause()


def kernel(name):
    for b in KERNELS:
        if b['repo'] == name:
            return b
    sys.exit('### %s IS NOT ONE OF THE FOUR OF (17) -- REFUSED, NOTHING SENT' % name)


def clone(name):
    kernel(name)
    return os.path.join(KROOT, name)


# ---------------------------------------------------------------- the one place a command is sent

SENT = []


def call(k, args, send=True, data=None):
    """the one place a command is sent: git in the clone of k. Returns (exit, stdout bytes, stderr text); with send False nothing is sent."""
    SENT.append((' '.join(args), send))
    if not send:
        print('  CALL (DRY, NOT SENT): git %s' % mask(' '.join(args)))
        return None, b'', ''
    p = subprocess.run(['git', '-C', clone(k)] + list(args), capture_output=True, input=data, timeout=300)
    return p.returncode, p.stdout, p.stderr.decode('utf-8', 'replace')


def gtext(k, args):
    rc, out, err = call(k, args)
    return rc, out.decode('utf-8', 'replace'), err


def blob(k, ref):
    rc, out, err = call(k, ['cat-file', 'blob', '%s:%s' % (ref, PATH)])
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
    """scanned as the papers' captures are scanned; each identifier held in memory and printed as a count alone"""
    import hostmask as HM
    import b864_address_scan as AS
    home = os.path.expanduser('~')
    prof = sum(text.lower().count(f.lower()) for f in (home, home.replace('\\', '/'), os.path.basename(home)))
    return dict(host=HM.count(text), profile=prof, address=AS.count(text, AS.previous_address()), name=AS.count(text, AS.author_name()),
                previous_name=AS.count(text, AS.previous_username()), orcid=AS.count(text, AS.author_orcid()))


def own_words_ok(b, old_line, line):
    """(15) "No author identifier, host folder or account name stands in anything the act writes": the words the act writes (the run's
    new words) hold no kind of the scan and no account name; the line's account count stands as it stood at the head (the dry run of
    18:20:15Z read the account once in the line at the head of SIDE-cosmo and of SIDE-trivium, in the line's bytes outside the run)"""
    w = scan_text(b['to'])
    return not any(w.values()) and b['to'].count(ACCT) == 0 and b['old'].count(ACCT) == 0 and line.count(ACCT) == old_line.count(ACCT), line.count(ACCT)


# ---------------------------------------------------------------- the remote, read

def remote_refs(k):
    """the remote's heads and tags by one ls-remote, each tag peeled to its commit"""
    rc, out, err = gtext(k, ['ls-remote', 'origin'])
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


def vkey(t):
    return tuple(int(x) for x in t.lstrip('v').split('.') if x.isdigit())


def vis_bank():
    m = {}
    for l in rd('repo_visibility.txt').split(NL):
        p = l.split(' | ')
        if len(p) == 3 and p[0] in ('PRIVATE', 'PUBLIC'):
            m[p[1]] = p[0]
    return m


def deposited():
    """data/b860_deposited.txt: each kernel's row, its deposited tag and the commit its tag named there"""
    t = rd('b860_deposited.txt')
    out = {}
    for m in re.finditer(r'^## \d+ (SIDE-[\w-]+) (v[\d.]+), KERNEL\n(?:.*\n)*?  the tag (v[\d.]+) at the remote names ([0-9a-f]{12})', t, re.M):
        out[m.group(1)] = (m.group(3), m.group(4))
    return out


def cut_by(k):
    """the tag b862 or b863 cut in the kernel, with its commit, from that act's commit bank"""
    for r in json.loads(rd(CUT_BY[k]))['rows']:
        if r.get('repo') == k and r.get('placed'):
            return r.get('tag'), r.get('commit')
    return None, None


# ---------------------------------------------------------------- (17)(a)

def stand_of(b, vb, dep):
    k = b['repo']
    s = dict(repo=k, newest_wanted=b['newest'], new=b['new'])
    rc, _, err = gtext(k, ['fetch', 'origin'])
    s['fetch'] = 'exit %d' % rc
    code, body = visit('https://api.github.com/repos/%s/%s' % (ACCT, k))
    js = {}
    if code == 200:
        try:
            js = json.loads(body.decode('utf-8'))
        except ValueError:
            js = {}
    s['public_visitor'] = 'PUBLIC' if code == 200 and js.get('private') is False else 'NOT READ AS PUBLIC (HTTP %s)' % code
    s['public_bank'] = vb.get(k, 'NOT IN THE BANK')
    s['default'] = js.get('default_branch')
    rr, why = remote_refs(k)
    if rr is None:
        s['cause'] = 'THE REMOTE NOT READ: ' + mask(why)
        return s
    tags = sorted((t for t in rr['tags'] if re.match(r'^v\d+(\.\d+)*$', t)), key=vkey)
    s['newest'] = tags[-1] if tags else None
    s['newest_commit'] = rr['tags'].get(s['newest']) if s['newest'] else None
    ct, cc = cut_by(k)
    s['cut_by_bank'] = ct
    s['cut_equal'] = ct == s['newest'] and bool(cc) and cc == s['newest_commit']
    d = dep.get(k)
    s['deposited'] = d[0] if d else None
    s['deposited_commit'] = rr['tags'].get(d[0]) if d else None
    s['deposited_as_bank'] = bool(d and s['deposited_commit'] and s['deposited_commit'].startswith(d[1]))
    head = rr['refs'].get('refs/heads/main')
    s['head'] = head
    rc2, tracked, _ = gtext(k, ['rev-parse', 'refs/remotes/origin/main'])
    s['fetched_equal'] = rc2 == 0 and tracked.strip() == head
    s['at_newest'] = bool(head) and head == s['newest_commit']
    s['new_free_remote'] = b['new'] not in rr['tags']
    rc3, _, _ = gtext(k, ['rev-parse', '-q', '--verify', 'refs/tags/%s' % b['new']])
    s['new_free_local'] = rc3 != 0
    pub = s['public_visitor'] == 'PUBLIC' and s['public_bank'] == 'PUBLIC'
    if not pub:
        s['cause'] = 'NOT PUBLIC'
    elif s['default'] != 'main':
        s['cause'] = 'THE DEFAULT BRANCH IS NOT main'
    elif not (head and s['fetched_equal']):
        s['cause'] = 'NOT READ: the head or the fetch'
    elif s['newest'] != b['newest']:
        s['cause'] = 'THE NEWEST TAG IS %s, NOT %s' % (s['newest'], b['newest'])
    elif not s['cut_equal']:
        s['cause'] = 'THE NEWEST TAG NOT AT THE COMMIT %s BANKED' % CUT_BY[k]
    elif not s['at_newest']:
        s['cause'] = 'THE HEAD IS PAST ITS NEWEST TAG'
    elif not (s['new_free_remote'] and s['new_free_local']):
        s['cause'] = 'THE NEXT TAG STANDS'
    else:
        s['cause'] = None
    return s


def stands(write=True):
    vb, dep = vis_bank(), deposited()
    L = ['%s -- %s(17)(a): WHAT STANDS, READ BEFORE ANYTHING IS WRITTEN, A KERNEL AT A TIME (tools/b864_readmes.py stands, %s)' % (ACT, RULING, now()), '',
         '### each kernel fetched at the seat`s clone; public by a visitor`s read of the repository (no credential) and by data/repo_visibility.txt;',
         '### the newest tag at the remote (ls-remote, each tag peeled) beside the tag b862 or b863 cut and its commit; the head of main the commit of',
         '### that tag; the next tag free at the remote and in the clone; the deposited tag at the commit data/b860_deposited.txt gives. No folder, no person.', '']
    rows = []
    for i, b in enumerate(KERNELS, 1):
        s = stand_of(b, vb, dep)
        rows.append(s)
        L.append('## %02d %s, the newest tag wanted %s, the next %s' % (i, s['repo'], b['newest'], b['new']))
        L.append('  public: a visitor`s read %s ; the visibility bank %s ; the default branch %s ; fetched %s' % (s['public_visitor'], s['public_bank'], s.get('default'), s['fetch']))
        L.append('  the newest tag at the remote %s at %s ; the tag cut by %s: %s ; %s' % (s.get('newest'), (s.get('newest_commit') or 'NONE')[:12], CUT_BY[s['repo']],
                 s.get('cut_by_bank'), 'THE SAME TAG AT THE SAME COMMIT' if s.get('cut_equal') else 'NOT THE SAME'))
        L.append('  the head %s ; the fetched branch equal %s ; %s' % ((s.get('head') or 'NONE')[:12], s.get('fetched_equal'), 'AT THE NEWEST TAG' if s.get('at_newest') else 'NOT AT THE NEWEST TAG'))
        L.append('  the next tag %s: %s at the remote, %s in the clone ; the deposited tag %s at %s, %s' % (b['new'], 'FREE' if s.get('new_free_remote') else 'STANDS',
                 'FREE' if s.get('new_free_local') else 'STANDS', s.get('deposited'), (s.get('deposited_commit') or 'NONE')[:12],
                 'AS data/b860_deposited.txt GIVES IT' if s.get('deposited_as_bank') else 'NOT AS THE BANK GIVES IT'))
        L.append('  THE ROW: %s' % ('STANDS AS (17)(a) EXPECTS' if s['cause'] is None else 'NOT PLACED WITH ITS CAUSE: %s' % s['cause']))
        L.append('')
        print('  %02d %-16s %s' % (i, s['repo'], L[-2]))
    n_ok = sum(1 for s in rows if s['cause'] is None)
    L.append('### ### **WHAT STANDS: KERNELS %d ; STANDING AS (17)(a) EXPECTS %d ; NOT PLACED %d%s.**' % (len(rows), n_ok, len(rows) - n_ok,
             (' (' + ' ; '.join('%s: %s' % (s['repo'], s['cause']) for s in rows if s['cause']) + ')') if n_ok < len(rows) else ''))
    if write:
        write_bank('b864_stands.txt', NL.join(L) + NL)
        write_json('b864_stands.json', dict(at=now(), rows=rows))
    return rows, L


# ---------------------------------------------------------------- (17)(b)

def run_of(b, head):
    k = b['repo']
    raw = blob(k, head) if head else None
    r = dict(repo=k, run=b['old'], to=b['to'])
    if raw is None:
        r.update(count=None, cause='README.md NOT READ AT THE HEAD')
        return r, None
    txt = raw.decode('utf-8')
    r['readme_bytes'], r['readme_sha'] = len(raw), hashlib.sha256(raw).hexdigest()
    r['count'] = txt.count(b['old'])
    lines = txt.split(NL)
    hl = [j for j, l in enumerate(lines, 1) if l.strip() == HEADING]
    r['heading_line'] = hl[0] if len(hl) == 1 else None
    at = txt.find(b['old'])
    r['line'] = txt[:at].count(NL) + 1 if at >= 0 else None
    r['nav_line'] = NAV_LINE[k]
    if r['count'] != 1:
        r['cause'] = 'NOT PLACED WITH THE COUNT %d' % r['count']
    elif not r['heading_line'] or r['line'] <= r['heading_line']:
        r['cause'] = 'NOT PLACED: THE RUN ABOVE THE HEADING %s (the heading at %s)' % (HEADING, r['heading_line'])
    else:
        r['cause'] = None
    return r, raw


def runs(write=True):
    st = {s['repo']: s for s in json.loads(rd('b864_stands.json'))['rows']}
    L = ['%s -- %s(17)(b): THE RUN, READ AT THE HEAD (tools/b864_readmes.py runs, %s)' % (ACT, RULING, now()), '',
         '### in README.md at the head data/b864_stands.json read, the run (17)(c) gives counted; FOUND ONCE under the heading Build and history the',
         '### kernel goes on; the navigator`s line beside the seat`s, the seat`s count governing. The run`s words are the ruling`s; no line printed whole.', '']
    rows = []
    for i, b in enumerate(KERNELS, 1):
        s = st[b['repo']]
        if s.get('cause'):
            r = dict(repo=b['repo'], cause='NOT PLACED AT (17)(a): %s' % s['cause'])
        else:
            r, _ = run_of(b, s['head'])
        rows.append(r)
        L.append('## %02d %s at the head %s' % (i, b['repo'], (s.get('head') or 'NONE')[:12]))
        L.append('  the run "%s": found %s time(s), at :%s (the navigator read :%s), the heading %s at :%s' % (b['old'], r.get('count'), r.get('line'), NAV_LINE[b['repo']],
                 HEADING, r.get('heading_line')))
        L.append('  README.md at the head: %s bytes, sha256 %s' % (r.get('readme_bytes'), (r.get('readme_sha') or 'NONE')[:16]))
        L.append('  THE ROW: %s' % ('FOUND ONCE UNDER THE HEADING, THE KERNEL GOES ON' if r.get('cause') is None else r['cause']))
        L.append('')
        print('  %02d %-16s %s' % (i, b['repo'], L[-2]))
    n_ok = sum(1 for r in rows if r.get('cause') is None)
    L.append('### ### **THE RUNS: FOUND ONCE UNDER THE HEADING %d OF %d ; NOT PLACED %d.**' % (n_ok, len(rows), len(rows) - n_ok))
    if write:
        write_bank('b864_runs.txt', NL.join(L) + NL)
        write_json('b864_runs.json', dict(at=now(), rows=rows))
    return rows, L


# ---------------------------------------------------------------- (17)(c)

def compose(b, raw):
    txt = raw.decode('utf-8')
    new = txt.replace(b['old'], b['to'], 1)
    a, z = txt.split(NL), new.split(NL)
    d = [l for l in difflib.ndiff(a, z) if l[:2] in ('- ', '+ ')]
    one = len(a) == len(z) and len(d) == 2 and d[0].startswith('- ') and d[1].startswith('+ ')
    line = d[1][2:] if one else ''
    old_line = d[0][2:] if one else ''
    return new.encode('utf-8'), one, line, old_line


def make_commit(k, base, data):
    """the tree of the head with README.md set; a commit on the head; nothing in the working tree, the index or a local branch"""
    rc, out, err = call(k, ['hash-object', '-w', '--stdin'], data=data)
    if rc != 0:
        return None, 'hash-object exit %d' % rc
    bsha = out.decode().strip()
    rc, out, err = call(k, ['ls-tree', base])
    entries, seen = [], 0
    for l in out.decode('utf-8').split(NL):
        if not l:
            continue
        meta, path = l.split('\t', 1)
        if path == PATH:
            seen += 1
            if not meta.startswith('100644 blob '):
                return None, 'README.md AT THE HEAD IS NOT A PLAIN FILE -- REFUSED'
            continue
        entries.append(l)
    if seen != 1:
        return None, 'README.md NOT ONE ENTRY OF THE HEAD`S TREE -- REFUSED'
    entries.append('100644 blob %s\t%s' % (bsha, PATH))
    rc, out, err = call(k, ['mktree'], data=(NL.join(entries) + NL).encode('utf-8'))
    if rc != 0:
        return None, 'mktree exit %d' % rc
    tree = out.decode().strip()
    rc, out, err = call(k, ['-c', 'user.name=' + ACCT, '-c', 'user.email=' + ACCT + '@users.noreply.github.com', 'commit-tree', tree, '-p', base, '-m', WORDS])
    if rc != 0:
        return None, 'commit-tree exit %d' % rc
    c = out.decode().strip()
    rc, out, err = gtext(k, ['diff-tree', '--no-commit-id', '--name-only', '-r', base, c])
    diff = sorted(p for p in out.split(NL) if p)
    if diff != [PATH]:
        return None, 'THE DIFF HOLDS %s, NOT README.md ALONE -- REFUSED' % diff
    return c, diff


def prior(k, base, rr):
    """after a stop: a commit of this tool already on the head, its parent the stands head"""
    head = rr['refs'].get('refs/heads/main')
    if head == base:
        return None
    rc, msg, _ = gtext(k, ['log', '-1', '--format=%P%n%B', head])
    parts = msg.split(NL, 1)
    if rc == 0 and len(parts) == 2 and parts[0].strip() == base and parts[1].strip() == WORDS:
        return head
    return False


def place(k, send=True):
    b = kernel(k)
    j = ORDER.index(k)
    for e in ORDER[:j]:
        if send and not os.path.exists(os.path.join(D, 'b864_level_%s.json' % e)):
            sys.exit('### %s COMES AFTER %s, WHOSE CLONE IS NOT YET LEVELLED (no data/b864_level_%s.json) -- NOTHING SENT' % (k, e, e))
    st = {s['repo']: s for s in json.loads(rd('b864_stands.json'))['rows']}[k]
    ru = {r['repo']: r for r in json.loads(rd('b864_runs.json'))['rows']}[k]
    L = ['%s -- %s(17)(c): THE COMMIT AND THE TAG, %s (tools/b864_readmes.py place %s, %s)' % (ACT, RULING, k, k, now()), '',
         '### the state read again (fetch, ls-remote): the head the stands bank read, the next tag free; README.md at the head with the run replaced',
         '### and no other byte changed, its diff one line out and one line in; the line as written scanned; one commit of README.md alone on the',
         '### head; one push of it to main with no force; the annotated tag cut at it and pushed; the remote read back. No folder, no person.', '']
    row = dict(repo=k, placed=False, tag=b['new'])

    def stop(cause):
        row['cause'] = cause
        L.append('  NOT PLACED WITH ITS CAUSE: %s' % cause)
        return finish()

    def finish():
        L.append('')
        L.append('### ### **%s: %s.**' % (k, ('PLACED AT %s, THE COMMIT %s' % (b['new'], row['commit'][:12])) if row['placed'] else 'NOT PLACED, %s' % row.get('cause')))
        if send:
            write_bank('b864_commits_%s.txt' % k, NL.join(L) + NL)
            write_json('b864_commits_%s.json' % k, dict(at=now(), rows=[row]))
        else:
            print(NL.join(L))
        return row
    L.append('## %s, the head %s, the run "%s" -> "%s", the tag %s' % (k, (st.get('head') or 'NONE')[:12], b['old'], b['to'], b['new']))
    if st.get('cause'):
        return stop('AT (17)(a): %s' % st['cause'])
    if ru.get('cause'):
        return stop('AT (17)(b): %s' % ru['cause'])
    rc, _, _ = gtext(k, ['fetch', 'origin'])
    rr, why = remote_refs(k)
    if rr is None:
        return stop('THE REMOTE NOT READ AGAIN: %s' % mask(why))
    pr = prior(k, st['head'], rr)
    if pr is False:
        return stop('THE HEAD MOVED SINCE THE STANDS READ: %s, not %s' % (rr['refs'].get('refs/heads/main', 'NONE')[:12], st['head'][:12]))
    raw = blob(k, st['head'])
    if raw is None or hashlib.sha256(raw).hexdigest() != ru['readme_sha']:
        return stop('README.md AT THE HEAD NOT THE FILE THE RUNS BANK READ')
    data, one, line, old_line = compose(b, raw)
    sc = scan_text(line)
    wok, nacc = own_words_ok(b, old_line, line)
    L.append('  README.md: %d bytes -> %d bytes, sha256 %s -> %s ; one line out and one line in: %s ; the line as written scanned: %s ; the words the act '
             'writes: %s ; the account in the line %d time(s), as it stood at the head' % (
                 len(raw), len(data), hashlib.sha256(raw).hexdigest()[:16], hashlib.sha256(data).hexdigest()[:16], one,
                 'CLEAN' if not any(sc.values()) else 'A HIT %s' % {a: v for a, v in sc.items() if v}, 'CLEAN' if wok else 'NOT CLEAN', nacc))
    row.update(readme_sha=hashlib.sha256(data).hexdigest(), line_at=ru['line'], account_in_line=nacc)
    if not one:
        return stop('THE CHANGE IS NOT ONE LINE OUT AND ONE LINE IN')
    if any(sc.values()):
        return stop('THE SCAN OF THE LINE AS WRITTEN HIT')
    if not wok:
        return stop('THE WORDS THE ACT WRITES NOT CLEAN, OR THE ACCOUNT IN THE LINE NOT AS IT STOOD')
    if not send:
        call(k, ['hash-object', '-w', '--stdin'], False)
        call(k, ['commit-tree', '<tree>', '-p', st['head'], '-m', WORDS], False)
        call(k, ['push', 'origin', '<commit>:refs/heads/main'], False)
        call(k, ['tag', '-a', b['new'], '<commit>', '-m', WORDS], False)
        call(k, ['push', 'origin', 'refs/tags/%s' % b['new']], False)
        row['cause'] = 'DRY'
        return finish()
    if pr:
        c = pr
        L.append('  THE COMMIT %s STANDS ON THE HEAD FROM BEFORE A STOP: not made again, not pushed again' % c[:12])
        if blob(k, c) != data:
            return stop('THE COMMIT FROM BEFORE A STOP DOES NOT HOLD THE FILE COMPOSED')
    else:
        c, diff = make_commit(k, st['head'], data)
        if c is None:
            return stop(diff)
        rc, out, err = call(k, ['push', 'origin', '%s:refs/heads/main' % c])
        L.append('  the commit %s, its paths %s ; the push to main, no force: exit %d' % (c[:12], diff, rc))
        if rc != 0:
            row['commit'] = c
            return stop('THE PUSH REFUSED: %s' % mask(err.strip().replace(NL, ' | ')[:300]))
    row['commit'] = c
    tagged = rr['tags'].get(b['new'])
    if tagged and tagged != c:
        return stop('THE TAG %s STANDS AT %s, NOT AT THE COMMIT' % (b['new'], tagged[:12]))
    rcl, _, _ = gtext(k, ['rev-parse', '-q', '--verify', 'refs/tags/%s' % b['new']])
    if rcl != 0:
        rc, out, err = call(k, ['-c', 'user.name=' + ACCT, '-c', 'user.email=' + ACCT + '@users.noreply.github.com', 'tag', '-a', b['new'], c, '-m', WORDS])
        L.append('  the tag %s cut at %s, annotated: exit %d' % (b['new'], c[:12], rc))
        if rc != 0:
            return stop('THE TAG NOT CUT')
    else:
        rc0, lc, _ = gtext(k, ['rev-parse', '%s^{commit}' % b['new']])
        if lc.strip() != c:
            return stop('THE TAG STANDS IN THE CLONE AT ANOTHER COMMIT')
        L.append('  the tag %s stands in the clone at the commit, from before a stop' % b['new'])
    if not tagged:
        rc, out, err = call(k, ['push', 'origin', 'refs/tags/%s' % b['new']])
        L.append('  the tag pushed, no force: exit %d' % rc)
        if rc != 0:
            return stop('THE TAG`S PUSH REFUSED: %s' % mask(err.strip().replace(NL, ' | ')[:300]))
    rr2, _ = remote_refs(k)
    h2 = rr2['refs'].get('refs/heads/main') if rr2 else None
    t2 = rr2['tags'].get(b['new']) if rr2 else None
    w2 = rr2['tags'].get(b['newest']) if rr2 else None
    d2 = rr2['tags'].get(st.get('deposited')) if rr2 and st.get('deposited') else None
    ok = h2 == c and t2 == c and w2 == st['newest_commit'] and d2 == st.get('deposited_commit')
    L.append('  read back at the remote: main %s, the tag %s at %s, the tag before it %s at %s (%s), the deposited tag %s at %s (%s) -- %s' % (
        (h2 or 'NONE')[:12], b['new'], (t2 or 'NONE')[:12], b['newest'], (w2 or 'NONE')[:12], 'UNMOVED' if w2 == st['newest_commit'] else 'MOVED',
        st.get('deposited'), (d2 or 'NONE')[:12], 'UNMOVED' if d2 == st.get('deposited_commit') else 'MOVED', 'PLACED' if ok else 'NOT AS WANTED'))
    row.update(placed=ok, before_unmoved=w2 == st['newest_commit'], deposited_unmoved=d2 == st.get('deposited_commit'))
    if not ok:
        row['cause'] = 'THE READ BACK AT THE REMOTE NOT AS WANTED'
    return finish()


# ---------------------------------------------------------------- (17)(d)

def adv(k):
    st, body = visit('https://github.com/%s/%s.git/info/refs?service=git-upload-pack' % (ACCT, k))
    if st != 200:
        return None, st
    refs = {}
    for s, n in re.findall(rb'([0-9a-f]{40}) (refs/[^\x00\n ]+)', body):
        refs[n.decode()] = s.decode()
    return refs, st


def peel(refs, tag):
    return refs.get('refs/tags/%s^{}' % tag, refs.get('refs/tags/%s' % tag))


def readback():
    st = {s['repo']: s for s in json.loads(rd('b864_stands.json'))['rows']}
    L = ['%s -- %s(17)(d): THE READ BACK, AS A VISITOR READS, NO CREDENTIAL SENT (tools/b864_readmes.py readback, %s)' % (ACT, RULING, now()), '',
         '### for each kernel placed: README.md at the new tag (raw.githubusercontent.com/<account>/<kernel>/<tag>/README.md, GET, a generic agent)',
         '### beside the file as written (the commit`s blob in the seat`s clone); the refs as GitHub serves them to any visitor: the new tag listed',
         '### at the commit, the tag before it and the deposited tag each at the commit it stood at. No licence file is read ((C)(ne)).', '']
    rows = []
    for i, b in enumerate(KERNELS, 1):
        k = b['repo']
        p = os.path.join(D, 'b864_commits_%s.json' % k)
        c = json.load(io.open(p, encoding='utf-8'))['rows'][0] if os.path.exists(p) else dict(placed=False, cause='NO COMMIT BANK')
        L.append('## %02d %s %s' % (i, k, b['new']))
        if not c.get('placed'):
            L.append('  NOT PLACED AT (17)(c): %s ; nothing read back' % c.get('cause'))
            rows.append(dict(repo=k, placed=False))
            L.append('')
            continue
        want = blob(k, c['commit'])
        code, got = visit('https://raw.githubusercontent.com/%s/%s/%s/%s' % (ACCT, k, b['new'], PATH))
        same = code == 200 and got == want
        L.append('  README.md at %s: HTTP %s, %d bytes, sha256 %s, beside the file as written %s: %s' % (b['new'], code, len(got), hashlib.sha256(got).hexdigest()[:16],
                 hashlib.sha256(want or b'').hexdigest()[:16], 'SAME' if same else 'DIFFERS'))
        refs, code2 = adv(k)
        s = st[k]
        nt = peel(refs or {}, b['new'])
        bt = peel(refs or {}, b['newest'])
        dt = peel(refs or {}, s.get('deposited')) if s.get('deposited') else None
        L.append('  the refs a visitor is served (HTTP %s): the new tag %s at %s (%s) ; the tag before it %s at %s (%s) ; the deposited tag %s at %s (%s)' % (
            code2, b['new'], (nt or 'NONE')[:12], 'AT THE COMMIT' if nt == c['commit'] else 'NOT AT THE COMMIT', b['newest'], (bt or 'NONE')[:12],
            'UNMOVED' if bt == s['newest_commit'] else 'MOVED', s.get('deposited'), (dt or 'NONE')[:12], 'UNMOVED' if dt == s.get('deposited_commit') else 'MOVED'))
        r = dict(repo=k, placed=True, same=same, listed=nt == c['commit'], before_unmoved=bt == s['newest_commit'], deposited_unmoved=dt == s.get('deposited_commit'))
        rows.append(r)
        L.append('')
    pl = [r for r in rows if r['placed']]
    L.append('### ### **THE READ BACK: KERNELS PLACED %d OF %d ; README SAME %d ; THE NEW TAG LISTED AT ITS COMMIT %d ; THE TAG BEFORE IT UNMOVED %d ; THE DEPOSITED TAG UNMOVED %d.**' % (
        len(pl), len(rows), sum(r['same'] for r in pl), sum(r['listed'] for r in pl), sum(r['before_unmoved'] for r in pl), sum(r['deposited_unmoved'] for r in pl)))
    write_bank('b864_readback.txt', NL.join(L) + NL)
    write_json('b864_readback.json', dict(at=now(), rows=rows))


def join():
    L = ['%s -- %s(17)(c): THE COMMITS AND THE TAGS OF THE FOUR KERNELS, THEIR BANKS JOINED (tools/b864_readmes.py join, %s)' % (ACT, RULING, now()), '']
    n = 0
    for k in ORDER:
        p = os.path.join(D, 'b864_commits_%s.txt' % k)
        if not os.path.exists(p):
            L += ['## %s: NO COMMIT BANK -- NOT PLACED' % k, '']
            continue
        L += rd('b864_commits_%s.txt' % k).rstrip(NL).split(NL) + ['']
        n += json.load(io.open(os.path.join(D, 'b864_commits_%s.json' % k), encoding='utf-8'))['rows'][0].get('placed', False)
    L.append('### ### **THE FOUR KERNELS: PLACED %d OF 4 ; NOT PLACED %d.**' % (n, 4 - n))
    write_bank('b864_commits.txt', NL.join(L) + NL)


def dry():
    rows, L = stands(write=False)
    print(NL.join(L))
    for b, s in zip(KERNELS, rows):
        r, raw = run_of(b, s.get('head')) if not s.get('cause') else (dict(cause='AT (17)(a)'), None)
        print('  %s: the run found %s time(s) at :%s (the navigator :%s), the heading at :%s ; %s' % (b['repo'], r.get('count'), r.get('line'), NAV_LINE[b['repo']],
              r.get('heading_line'), r.get('cause') or 'GOES ON'))
        if raw is not None and not r.get('cause'):
            data, one, line, old_line = compose(b, raw)
            sc = scan_text(line)
            wok, nacc = own_words_ok(b, old_line, line)
            print('    the change: one line out and one line in %s ; %d -> %d bytes ; the scan of the line as written %s ; the words the act writes %s ; '
                  'the account in the line %d, as it stood' % (one, len(raw), len(data), 'CLEAN' if not any(sc.values()) else 'A HIT',
                                                               'CLEAN' if wok else 'NOT CLEAN', nacc))
    w = [x for x, snd in SENT if snd and x.split(' ')[0] in ('push', 'tag', 'hash-object', 'mktree', 'commit-tree')]
    print('### ### **DRY: CALLS SENT %d, OF THEM A WRITE %d ; NOTHING WRITTEN.**' % (sum(1 for x in SENT if x[1]), len(w)))


# ---------------------------------------------------------------- the search, by the syntax tree

def search():
    src = io.open(os.path.abspath(__file__), encoding='utf-8').read()
    tree = ast.parse(src)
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
    L = ['%s -- %s(17): THE SEARCH OF THE READMEs TOOL BY ITS SYNTAX TREE, BEFORE ITS RUN (%s ; tools/b864_readmes.py search ; the tool`s sha256 %s)' % (
        ACT, RULING, now(), hashlib.sha256(src.encode('utf-8')).hexdigest()[:16]), '']
    sub = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and isinstance(n.func.value, ast.Name)
           and n.func.value.id in ('subprocess', 'os') and n.func.attr in ('run', 'Popen', 'call', 'check_call', 'check_output', 'system', 'popen', 'startfile')]
    L.append('## THE PLACES A COMMAND IS SENT: %d' % len(sub))
    for n in sub:
        L.append('  :%d in %s() %s.%s' % (n.lineno, owner(n), n.func.value.id, n.func.attr))
    L.append('## THE CALLS THROUGH call() AND gtext(), EACH BY ITS LITERAL WORDS')
    READS = {'fetch', 'ls-remote', 'rev-parse', 'cat-file', 'ls-tree', 'diff-tree', 'log'}
    WRITES = {'hash-object': 'make_commit', 'mktree': 'make_commit', 'commit-tree': 'make_commit', 'push': 'place', 'tag': 'place'}
    FORBID = {'reset', 'checkout', 'switch', 'stash', 'clean', 'rebase', 'commit', 'branch', 'update-ref', 'restore', 'add', 'rm', 'merge',
              'cherry-pick', 'revert', 'am', 'apply', 'pull', 'worktree', 'gc', 'prune', 'filter-branch', 'config', 'notes', 'replace'}
    bad, kinds = [], {}
    for n in ast.walk(tree):
        if not (isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ('call', 'gtext')):
            continue
        a1 = n.args[1] if len(n.args) > 1 else None
        lit = [e.value if isinstance(e, ast.Constant) else '<%s>' % type(e).__name__ for e in a1.elts] if isinstance(a1, ast.List) else ['<NOT A LIST>']
        if a1 is not None and isinstance(a1, ast.Name) and owner(n) in ('gtext', 'blob'):
            lit = ['<passed through>']
        words = [x for x in lit if isinstance(x, str) and not x.startswith('<')]
        verbs = [x for x in words if x in READS or x in WRITES or x in FORBID]
        verb = verbs[0] if verbs else lit[0]
        printed = len(n.args) > 2 and isinstance(n.args[2], ast.Constant) and n.args[2].value is False   # ### the dry run's calls: printed, not sent
        good = verb in READS or verb == '<passed through>' or (verb in WRITES and (owner(n) == WRITES[verb] or printed))
        if verb == 'push':
            good = good and len(lit) == 3 and lit[1] == 'origin'
        if verb == 'tag':
            good = good and '-a' in lit and '-d' not in lit
        if verb == 'fetch':
            good = lit == ['fetch', 'origin']
        if any(isinstance(x, str) and (x in ('-f', '--force', '--delete', '-d', '--mirror', '--prune') or x.startswith('+')) for x in lit):
            good = False
        if verb in FORBID:
            good = False
        if not good:
            bad.append(n.lineno)
        kinds[verb] = kinds.get(verb, 0) + 1
        L.append('  :%d in %s() git %s ; its literal words %s ; %s' % (n.lineno, owner(n), verb, lit, 'AS WANTED' if good else 'NOT AS WANTED'))
    STR = [(n.lineno, n.value) for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)
           and owner(n) != 'search' and not isinstance(parent.get(id(n)), ast.Expr)]
    words = [(a, v) for a, v in STR if re.search(r'(?i)--force|--hard|^\+|zenodo|authorization|token|credential|\.lean\b|LICENSE|\.github/', v)
             and not re.search(r'(?i)no credential|credential sent|no licence', v)]
    L.append('')
    L.append('## THE FORBIDDEN WORDS: a force, a credential, Zenodo, a Lean file, a licence file or a workflow in any string of the tool, the search, the docstrings and the "no credential" phrases apart: %d %s' % (
        len(words), ' ; '.join(':%d %r' % w for w in words)))
    L.append('')
    L.append('### ### **THE SEARCH OF THE READMEs TOOL BY ITS SYNTAX TREE: COMMANDS SENT IN %d PLACE(S) ; CALLS %d BY KIND %s, NOT AS WANTED %d ; A FORBIDDEN WORD %d.**' % (
        len(sub), sum(kinds.values()), kinds, len(bad), len(words)))
    t = NL.join(L) + NL
    print(t)
    return t, len(bad), len(words)


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    if mode == 'search':
        t, b, w = search()
        write_bank(sys.argv[2] if len(sys.argv) > 2 and re.match(r'^b864_readmes_search_\d\.txt$', sys.argv[2]) else 'b864_readmes_search.txt', t)
    elif mode == 'dry':
        dry()
    elif mode == 'stands':
        stands()
    elif mode == 'runs':
        runs()
    elif mode == 'place' and len(sys.argv) == 3:
        place(sys.argv[2])
    elif mode == 'placedry' and len(sys.argv) == 3:
        place(sys.argv[2], send=False)
    elif mode == 'readback':
        readback()
    elif mode == 'join':
        join()
    else:
        sys.exit('usage: b864_readmes.py search|dry|stands|runs|place <kernel>|placedry <kernel>|readback|join')
