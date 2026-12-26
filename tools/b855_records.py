# -*- coding: utf-8 -*-
"""tools/b855_records.py -- b855, (R465)(16)(a): THE RECORDS TOOL OF b824 (tools/b824_records.py, new at b824 by (R434)(2)(dj)), carried
under this act`s name by the standing carry (tools/standing/carry.py, data/b855_carry_records.txt) and set at step zero by scratch
setrec848.py, committed before any run of it (a dry run counted as a run). By (R465)(15) no page is read at Zenodo by this act: each of
the four places that read one answers NOT READ BY (R465)(15) and asks nothing of a server. It reads and writes the banks of (4) to (7)
and nothing else:

  data/b855_records.txt         (4)(a) the kernels, (4)(b) the papers, (4)(c) the monograph's new version, then (7) the matters, each part
                                appended beneath the one before (the first part writes the bank, each later part appends and rewrites nothing)
  data/b855_records_<part>.json the rows of each part of (4) (kernels, papers, monograph), and data/b855_records.json composed from the three
                                at the monograph's part, no row read again
  data/b855_monograph_files_list.txt   (4)(c) the list of the new version's files, a plain table drafted by the seat
  data/b855_relations.txt, .json       (5) the relations by name and the order of opening, with the three readings of the documentation
  data/b855_checks.txt, .json          (6) (a) to (e)

  python -X utf8 -I -u tools/b855_records.py controls              each control against its planted subject; nothing asked of a server, nothing written
  python -X utf8 -I -u tools/b855_records.py <part> [write]        part: kernels | papers | monograph | relations | checks | matters; the
                                                                   controls first, the part refused where its control is not as wanted;
                                                                   without `write` it prints and writes nothing

Its library is the plan tool carried under this act's name (tools/b855_plan.py, (2)(dj)): the mask and the identifiers, the gated map's rows,
the tags at a remote, Zenodo's public records by GET alone (tools/b769_zenodo.py's reader: no token, no account, no identity in a header, no
redirect followed), table D's kinds and table E's scan. No function of the library is edited here.

THE HOLDS ((15)): nothing deposits; nothing is written to Zenodo; a page that does not answer reads NOT READ with its cause and no other route is
tried ((11)); each kernel is read at its tag from a clean clone made in the seat's scratch folder (tools/b855_worklist.py SP, outside every
tracked tree), twice, each clone's archive made by git archive and the two compared, and both clones and archives removed when the row is
written: no archive is banked or sent. No kernel, paper or ledger is written. No author identifier, host folder, address or account name is
printed: every bank is refused where one survives the mask. Where a Zenodo page gives the creators, the bank says so and prints none. No
paper's text is quoted beyond its title and line numbers.
"""
import hashlib
import html as HTML
import io
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import time
import zipfile

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
for _p in (os.path.join(T, 'standing'), T):
    if _p not in sys.path:
        sys.path.insert(0, _p)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b855_plan as PL       # noqa: E402  the carried plan tool, a library at this act
import b855_worklist as WL   # noqa: E402  SP, the scratch folder in its reader form
Z = PL.Z
ZEN_NOT_READ = 'NOT READ BY (R465)(15): no page is read at Zenodo by this act, nothing asked of the server'


def zen_get(url):
    """### b855 step zero, (R465)(15): in the place of Z.get at each of the three places that read a page of Zenodo's API; the status -15
    reads NOT READ with its cause, ZEN_NOT_READ, and no request is made"""
    return -15, b'', None, None

ACT, NL = 'b855', '\n'
CLONE, PP, CONCEPT = PL.CLONE, PL.PP, PL.CONCEPT
D = os.path.join(RELAY, 'data')
REC = os.path.join(D, 'b855_records.txt')
RJ = os.path.join(D, 'b855_records_%s.json')
RALL = os.path.join(D, 'b855_records.json')
FLIST = os.path.join(D, 'b855_monograph_files_list.txt')
RELB, RELJ = os.path.join(D, 'b855_relations.txt'), os.path.join(D, 'b855_relations.json')
CHB, CHJ = os.path.join(D, 'b855_checks.txt'), os.path.join(D, 'b855_checks.json')
TEXTS = os.path.join(D, 'b824_texts.txt')   # ### b855 (00:22Z), (R465)(16)(a): block [P] of (R434) stands as banked at data/b824_texts.txt (:6, :7), not in this act's texts
B823 = os.path.join(D, 'b854_closing.txt')
WORK = os.path.join(WL.SP, 'b855_records_work')
ENV = dict(os.environ, GIT_TERMINAL_PROMPT='0', GCM_INTERACTIVE='never')
OUT = []
AUTH = "THE AUTHOR'S"

# ---------------------------------------------------------------- the documentation's pages, each with the words found on it
DOCS = dict(
    reserve=('https://help.zenodo.org/docs/deposit/describe-records/reserve-doi/',
             'you can use the method described below to reserve a DOI',
             'AN IDENTIFIER CAN BE RESERVED ON A DRAFT BEFORE IT IS PUBLISHED'),
    metadata=('https://help.zenodo.org/docs/deposit/manage-records/',
              'You can edit the metadata (title, creators, etc) of a published record at any time',
              'A PUBLISHED RECORD`S METADATA, ITS DESCRIPTION AND RELATED IDENTIFIERS AMONG IT, CAN BE CHANGED AFTERWARDS WITHOUT A NEW VERSION'),
    files=('https://help.zenodo.org/docs/deposit/manage-records/',
           'Files in the record however can only be edited (added, modified or deleted) after publication by contacting support',
           'A PUBLISHED RECORD`S FILES ARE CHANGED BY THE OWNER NOT AT ALL AFTER A WINDOW, AND THEN ONLY BY CONTACTING SUPPORT; A NEW VERSION FOR AN UPDATE OF ITS FILES'),
    files2=('https://help.zenodo.org/docs/deposit/manage-files/',
            'you can edit the uploaded files of the record',
            'WITHIN THE WINDOW AFTER PUBLICATION THE OWNER CAN EDIT THE UPLOADED FILES, FOR MINOR CORRECTIONS'),
    versions=('https://help.zenodo.org/docs/deposit/manage-versions/',
              'Versioning is used when you have updated the files of your published record',
              'A NEW VERSION IS THE ROUTE WHEN A PUBLISHED RECORD`S FILES ARE UPDATED'),
    kinds=('https://developers.zenodo.org/',
           'isNewVersionOf',
           'THE KINDS OF RELATION ARE THE CONTROLLED VOCABULARY OF related_identifiers'),
)
KIND_WORDS = ('cites', 'references', 'isPartOf', 'hasPart', 'isNewVersionOf', 'isSupplementedBy', 'isSupplementTo')


def out(s=''):
    OUT.append(s)
    print(s)


B824 = {}


def b824_rows(part):
    """### b855 step zero, (R465)(16)(b): b854's rows of a part, read from its bank (data/b854_records_<part>.json), once"""
    if part not in B824:
        p = os.path.join(RELAY, 'data', 'b854_records_%s.json' % part)
        B824[part] = json.load(io.open(p, encoding='utf-8'))['rows'] if os.path.isfile(p) else []
    return B824[part]


def b824_kernel(k, tag, exact=False):
    """b854's block at the same tag; where none, b854's block of the kernel (its tag moved since), save where the map now gives the kernel
    at two tags (exact): then a tag new since b854's banks has NO BLOCK AT b854"""
    rs = [r for r in b824_rows('kernels') if r.get('kernel') == k]
    at = [r for r in rs if r.get('tag') == tag]
    return (at or ([] if exact else rs) or [None])[0]


def vs(old_row, field, new, show=None):
    """### b855 (00:06Z), (R465)(16)(b): the word beside a new cell: SAME, or CHANGED with b854's cell, or NO BLOCK AT b854"""
    if old_row is None:
        return ' -- beside b854: NO BLOCK AT b854'
    old = old_row.get(field)
    if old == new:
        return ' -- beside b854: SAME'
    s = show(old) if show else old
    return ' -- beside b854: CHANGED (b854: %s)' % (str(s)[:160] if s is not None else 'NO CELL')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def md5(b):
    return hashlib.md5(b).hexdigest()


def git(repo, *a):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True, env=ENV, timeout=600)
    return r.returncode, r.stdout.decode('utf-8', 'replace').replace('\r', '')


def gitb(repo, *a):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True, env=ENV, timeout=600)
    return r.returncode, r.stdout


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


# ---------------------------------------------------------------- the scan, its kinds split: a folder of a host's profile apart from a bare drive path
PROFILE_RX = PL.HOST_RX[:5]
DRIVE_RX = PL.HOST_RX[5]


def scan_ids(I):
    """### b824 mend (b824`s events (22)): the plan's e_scan reads its four slots as name, ORCID, address, previous name; KT.ids() gives five, the
    fourth the name again in another case, so the slot `prev` read the name and the previous name was read by no slot (the first kernels
    run, 01:17Z, printed the name's lines as PRIVATE NAME). The slots are set here: the name, the ORCID, the address, and the first entry
    after them that is none of the three in another case."""
    if len(I) <= 4 and not any(x.lower() == I[0].lower() for x in I[1:]):
        return list(I)
    head = list(I[:3])
    rest = [x for x in I[3:] if x.lower() not in [h.lower() for h in head]]
    return head + rest[:1]


def scan_text(text, I, acct):
    """{kind: [lines]}: the plan's e_scan (table E's kinds, the byline in a file's first fifteen lines apart), its kind `host` split into
    the folder of a host's profile (Users, home, AppData, .claude) and a bare drive path with a backslash, each counted on its own; its
    kind `private_name` is the previous name (scan_ids), renamed `previous_name`"""
    K = PL.e_scan(text, scan_ids(I), acct)
    K['previous_name'] = K.pop('private_name')
    prof, drive = [], []
    for k in K.pop('host'):
        l = text.split(NL)[k - 1]
        if any(p.search(l) for p in PROFILE_RX):
            prof.append(k)
        if DRIVE_RX.search(l):
            drive.append(k)
    K['host_folder'] = prof
    K['drive_path'] = drive
    return K


HIT_KINDS = ('host_folder', 'address', 'account', 'previous_name', 'name_outside_byline')


def hits_of(K):
    return {k: v for k, v in K.items() if k in HIT_KINDS and v}


def ctl_scan():
    I = ['Planted Person', '0000-0001-2345-6789', 'planted@example.org', 'oldplanted']
    t = '# T\n\nby Planted Person (0000-0001-2345-6789)\nx\n' + 'y\n' * 14 + 'C:\\Users\\Someone\\x and /c/Users/x\nwrite to a@b.org\n' \
        'github.com/acctplanted/z\nthe oldplanted name\nPlanted Person again\nclean\nD:\\data\\x'
    K = scan_text(t, I, 'acctplanted')
    I5 = ['Planted Person', '0000-0001-2345-6789', 'planted@example.org', 'PLANTED PERSON', 'oldplanted']
    K5 = scan_text(t, I5, 'acctplanted')
    ok = (K['byline'] == [3] and K['host_folder'] == [19] and K['address'] == [20] and K['account'] == [21] and K['previous_name'] == [22]
          and K['name_outside_byline'] == [23] and K['drive_path'] == [19, 25] and not scan_text('clean\nlines\n', I, 'acctplanted')['address']
          and K5['previous_name'] == [22] and K5['byline'] == [3] and K5['name_outside_byline'] == [23])
    return ok, 'planted, none real: a byline, a host folder in both forms, an address, an account, a previous name, the name outside the ' \
               'byline, a bare drive path, each on its line, and two clean lines read clean; the same with five identifiers, the name twice ' \
               'in two cases, the previous name read on its own line alone'


# ---------------------------------------------------------------- the gated map
def map_cited_by(text):
    """[(decl, kernel, tag, commit, [titles citing])] from MAP_OF_LEAN.md's rows, the titles the italics of its last cell"""
    R = []
    for l in text.split(NL):
        m = PL.ROW_RX.match(l)
        if not m:
            continue
        cells = [c.strip() for c in l.strip().strip('|').split(' | ')]
        r = PL.map_rows(l)[0]
        R.append((r['decl'], r['kernel'], r['tag'], r['commit'], re.findall(r'\*([^*]+)\*', cells[-1])))
    return R


def between(text):
    """{citing title: set of titles pointed to inside} from MAP_BETWEEN_PAPERS.md, the outward pointers left out"""
    B = {}
    for l in text.split(NL):
        m = re.match(r'^\| \*(.+?)\* \| [^|]* \| (outward: )?\*(.+?)\* \|', l)
        if m and not m.group(2):
            B.setdefault(m.group(1), set()).add(m.group(3))
    return B


def ctl_map():
    t = '| `A.b` | SIDE-x | v0.2, `abcdef12` | `F.lean` :1 | G | s | *Paper One*, P1; *Paper Two*, Q2 |\n' \
        '| `A.c` | SIDE-x | v0.2, `abcdef12` | `F.lean` :2 | G | s | *Paper One*, P3 |'
    R = map_cited_by(t)
    bt = '| *Paper One* | 1 | *Paper Two* | s |\n| *Paper One* | 1 | outward: *A Book* | s |\n| *Paper Two* | 2 | *Paper One* | s |'
    B = between(bt)
    ok = (R == [('A.b', 'SIDE-x', 'v0.2', 'abcdef12', ['Paper One', 'Paper Two']), ('A.c', 'SIDE-x', 'v0.2', 'abcdef12', ['Paper One'])]
          and B == {'Paper One': {'Paper Two'}, 'Paper Two': {'Paper One'}})
    return ok, 'planted: two rows of the map read with the titles citing each; the map between papers read with an outward pointer left out'


# ---------------------------------------------------------------- the kernels: a clean clone at the tag, twice, and its archive
def rm_tree(p):
    p = os.path.abspath(p)
    if not p.startswith(os.path.abspath(WORK) + os.sep) and p != os.path.abspath(WORK):
        raise RuntimeError('a removal outside the work folder refused')

    def onerr(f, q, _e):
        os.chmod(q, stat.S_IWRITE)
        f(q)
    if os.path.exists(p):
        shutil.rmtree(p, onerror=onerr)


def make_archive(url, tag, name, where):
    """a clean shallow clone of the tag into `where`, its archive by git archive (zip, the prefix <name>-<tag>/); (archive bytes, the
    clone's HEAD, the tree's files {path: bytes}) or raises"""
    rm_tree(where)
    r = subprocess.run(['git', 'clone', '--quiet', '--depth', '1', '--branch', tag, '--no-tags', url, where], capture_output=True, env=ENV, timeout=900)
    if r.returncode != 0:
        raise RuntimeError('the clone exit %d' % r.returncode)
    _r, head = git(where, 'rev-parse', 'HEAD')
    zp = where + '.zip'
    r = subprocess.run(['git', '-C', where, 'archive', '--format=zip', '--prefix=%s-%s/' % (name, tag), '-o', zp, 'HEAD'], capture_output=True, env=ENV, timeout=900)
    if r.returncode != 0:
        raise RuntimeError('the archive exit %d' % r.returncode)
    b = open(zp, 'rb').read()
    os.remove(zp)
    _r, ls = git(where, 'ls-tree', '-r', '--name-only', 'HEAD')
    files = {}
    for f in [x for x in ls.split(NL) if x]:
        _r, fb = gitb(where, 'show', 'HEAD:' + f)
        files[f] = fb
    return b, head.strip(), files


def zip_files(b):
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        return sum(1 for i in z.infolist() if not i.is_dir())


def licence_of(files):
    for f in sorted(files):
        if '/' not in f and re.match(r'(?i)^(licen[cs]e|copying)(\.\w+)?$', f):
            first = [l.strip().lstrip('﻿') for l in files[f].decode('utf-8', 'replace').split(NL) if l.strip().lstrip('﻿')]
            return '%s (%s)' % ((first[0][:80] if first else 'AN EMPTY FILE'), f)
    return 'NO LICENCE FILE'


def toolchain_of(files):
    t = files.get('lean-toolchain')
    if t is None:
        return 'NO TOOLCHAIN FILE (lean-toolchain)'
    return t.decode('utf-8', 'replace').strip().split(NL)[0][:120] + ' (lean-toolchain)'


def readme_head(files):
    for f in sorted(files):
        if '/' not in f and re.match(r'(?i)^readme(\.\w+)?$', f):
            h = PL.head_title(files[f].decode('utf-8', 'replace'))
            return ('%s (%s)' % (h, f)) if h else 'NOT READ: no head line in %s' % f
    return 'NOT READ: no README at the tag'


def ctl_kernel():
    """a planted repository made in the work folder, tagged, archived twice from two clean clones: the same; a changed file: not the same"""
    src = os.path.join(WORK, 'ctl_src')
    rm_tree(src)
    os.makedirs(src)
    e = dict(ENV, GIT_AUTHOR_NAME='p', GIT_AUTHOR_EMAIL='p@example.invalid', GIT_COMMITTER_NAME='p', GIT_COMMITTER_EMAIL='p@example.invalid',
             GIT_AUTHOR_DATE='2026-01-01T00:00:00Z', GIT_COMMITTER_DATE='2026-01-01T00:00:00Z')

    def g(*a):
        subprocess.run(['git', '-C', src] + list(a), capture_output=True, env=e, check=True)
    io.open(os.path.join(src, 'README.md'), 'w', encoding='utf-8', newline='\n').write('# Planted Kernel\n\nx\n')
    io.open(os.path.join(src, 'LICENSE'), 'w', encoding='utf-8', newline='\n').write('\nPlanted Licence\n')
    io.open(os.path.join(src, 'lean-toolchain'), 'w', encoding='utf-8', newline='\n').write('leanprover/lean4:v0.0.0\n')
    g('init', '-q')
    g('add', '-A')
    g('commit', '-q', '-m', 'a')
    g('tag', 'v0.1')
    url = 'file:///' + src.replace('\\', '/')
    a1, h1, f1 = make_archive(url, 'v0.1', 'K', os.path.join(WORK, 'ctl_c1'))
    a2, h2, _f2 = make_archive(url, 'v0.1', 'K', os.path.join(WORK, 'ctl_c2'))
    io.open(os.path.join(src, 'README.md'), 'w', encoding='utf-8', newline='\n').write('# Planted Kernel\n\ny\n')
    g('add', '-A')
    g('commit', '-q', '-m', 'b')
    g('tag', 'v0.2')
    a3, _h3, _f3 = make_archive(url, 'v0.2', 'K', os.path.join(WORK, 'ctl_c3'))
    for p in ('ctl_src', 'ctl_c1', 'ctl_c2', 'ctl_c3'):
        rm_tree(os.path.join(WORK, p))
    ok = (a1 == a2 and h1 == h2 and a3 != a1 and zip_files(a1) == 3 and readme_head(f1) == 'Planted Kernel (README.md)'
          and licence_of(f1) == 'Planted Licence (LICENSE)' and toolchain_of(f1) == 'leanprover/lean4:v0.0.0 (lean-toolchain)'
          and licence_of({'x': b''}) == 'NO LICENCE FILE' and not os.path.exists(os.path.join(WORK, 'ctl_c1')))
    return ok, 'planted: a repository of three files tagged, its archive made from two clean clones and read the same, a changed file ' \
               'read not the same; its README head line, its licence and its toolchain read; a tree with no licence file read so; the clones removed'


def kz(k, I):
    """Zenodo's public search by the kernel's name, as b817 read it: the records whose title or related identifiers name it"""
    st, body, _s, _l = zen_get('https://zenodo.org/api/records?q=%%22%s%%22&size=25&sort=mostrecent' % k)
    if st != 200:
        return dict(status=st, found=[])
    try:
        o = json.loads(body.decode('utf-8'))
    except ValueError:
        return dict(status=-200, found=[])
    F = []
    for h in (o.get('hits') or {}).get('hits') or []:
        m = h.get('metadata') or {}
        blob = json.dumps(dict(t=m.get('title'), r=m.get('related_identifiers')), ensure_ascii=False).lower()
        if re.search(r'(?<![\w\-])%s(?![\w\-])' % re.escape(k.lower()), blob):
            F.append(dict(id=str(h.get('id')), concept=str(h.get('conceptrecid')), version=m.get('version'), date=m.get('publication_date'),
                          creators=bool(m.get('creators')), licence=((m.get('license') or {}).get('id') if isinstance(m.get('license'), dict) else m.get('license'))))
    return dict(status=st, found=F)


def part_kernels(I, acct):
    text = io.open(os.path.join(CLONE, 'MAP_OF_LEAN.md'), encoding='utf-8').read()
    R = map_cited_by(text)
    order = []
    for _d, k, _t, _c, _ti in R:
        if k not in order:
            order.append(k)
    out('# b855 -- (R465)(4) TO (7): THE RECORDS OF THE DEPOSIT, PREPARED AS BANKS AND OPENING NONE (tools/b855_records.py, begun %s)' % utc())
    out('')
    out('### Written to be read from top to bottom. A block opens with the record`s title on its own line; each cell after it is a labelled line.')
    out('### A cell the author fills reads THE AUTHOR`S with the matter of (7) that names it; a cell not read reads NOT READ with its cause.')
    out('### Nothing deposited, no record opened, no identifier reserved, no file sent. No page of Zenodo is read at this act ((R465)(15)): each cell that would read one reads NOT READ with that cause.')
    out('### No person`s name, identifier, address, account or host folder is printed: where a Zenodo page gives the creators, the cell says so.')
    out('### (R465)(16)(b): beside each cell that b854`s bank gave (data/b854_records_kernels.json, data/b854_records_papers.json), the word SAME or CHANGED, with b854`s cell where it moved.')
    out('')
    # ### b855 (00:06Z), (R465)(16)(b): a block for each tag where the map gives a kernel at two; the kernels counted from the map, not from b824
    units = []
    for k in order:
        kr = [r for r in R if r[1] == k]
        for c in sorted(set((r[2], r[3]) for r in kr if r[2])) or [None]:
            units.append((k, c))
    out('## (4)(a) THE KERNELS, %d, AT %d TAGS, IN THE ORDER OF THE GATED MAP (MAP_OF_LEAN.md at the gated repository`s HEAD, by each kernel`s first row; '
        'a block for each tag where the map gives a kernel at two)' % (len(order), len(units)))
    out('')
    rows, nr_all, na_all = [], 0, 0
    os.makedirs(WORK, exist_ok=True)
    for n, (k, c1) in enumerate(units, 1):
        kr = [r for r in R if r[1] == k and (c1 is None or (r[2], r[3]) == c1)]
        cites = [c1] if c1 else []
        cby = {}
        for d, _k, _t, _c, tis in kr:
            for ti in tis:
                cby.setdefault(ti, set()).add(d)
        nr = 0
        row = dict(n=n, kernel=k, cites=cites)
        out('### K%d. %s%s' % (n, k, (' at %s' % c1[0]) if c1 and sum(1 for u in units if u[0] == k) > 1 else ''))
        out('  repository: %s (PUBLIC by data/repo_visibility.txt: %s)' % (k, PL.vis_bank().get(k, 'NOT IN THE BANK')))
        if len(cites) != 1:
            out('  version: NOT READ: the map cites %d tags of this kernel (%s)' % (len(cites), ', '.join('%s %s' % c for c in cites)))
            nr += 1
            rows.append(row)
            out('')
            continue
        tag, cm = cites[0]
        url = 'https://github.com/%s/%s.git' % (acct, k)
        rr = subprocess.run(['git', 'ls-remote', '--tags', url], capture_output=True, env=ENV, timeout=120)
        tags = PL.tags_of(rr.stdout.decode('utf-8', 'replace')) if rr.returncode == 0 else {}
        at = tags.get(tag)
        row.update(tag=tag, map_commit=cm, remote_commit=at)
        tagcell = ('%s, AT THE REMOTE, NAMING %s ; the gated map gives `%s`: %s' % (tag, at, cm, 'THE SAME COMMIT' if at.startswith(cm) else 'ANOTHER COMMIT')) \
            if at else ('%s: NOT READ AT THE REMOTE (ls-remote exit %d, or the tag absent there)' % (tag, rr.returncode))
        nr += 0 if at else 1
        try:
            a1, h1, files = make_archive(url, tag, k, os.path.join(WORK, 'c1'))
            a2, h2, _f2 = make_archive(url, tag, k, os.path.join(WORK, 'c2'))
            same = a1 == a2 and h1 == h2
            zname = '%s-%s.zip' % (k, tag)
            row.update(archive=dict(name=zname, size=len(a1), sha256=sha(a1), md5=md5(a1), files=zip_files(a1), same=same, head=h1,
                                    head_is_tag=bool(at) and h1 == at))
            title = readme_head(files)
            lic, tc = licence_of(files), toolchain_of(files)
            K = {}
            nf = 0
            for f, fb in sorted(files.items()):
                ks = scan_text(fb.decode('utf-8', 'replace'), I, acct)
                nf += 1
                for kk, v in ks.items():
                    if v:
                        K.setdefault(kk, []).extend('%s :%d' % (f, x) for x in v)
            row.update(title=title, licence=lic, toolchain=tc, scan={kk: v for kk, v in K.items()}, scan_files=nf)
        except Exception as e:
            out('  the file the record would hold: NOT READ: %s' % PL.mask(str(e), I)[:120])
            nr += 1
            title, lic, tc, K, nf = 'NOT READ: no clone', 'NOT READ: no clone', 'NOT READ: no clone', {}, 0
        finally:
            rm_tree(os.path.join(WORK, 'c1'))
            rm_tree(os.path.join(WORK, 'c2'))
        nr += 1 if title.startswith('NOT READ') else 0
        zs = kz(k, I)
        time.sleep(2)
        if zs['status'] != 200:
            rec = 'NOT READ: Zenodo`s search answered HTTP %s' % zs['status']
            nr += 1
        elif not zs['found']:
            rec = 'A NEW RECORD: Zenodo`s public search finds no record that names it'
        else:
            f0 = zs['found'][0]
            rec = 'A NEW VERSION OF A RECORD THAT EXISTS: the record for all versions %s ; its newest public version, record %s, version %s, %s%s' % (
                f0['concept'], f0['id'], f0['version'], f0['date'], ' ; the page gives the creators, not printed here' if f0['creators'] else '')
        row.update(record=rec, zenodo=zs)
        o = b824_kernel(k, tag, exact=sum(1 for u in units if u[0] == k) > 1)
        cbn = {ti: len(ds) for ti, ds in cby.items()}
        hk = {kk: v for kk, v in K.items() if kk in HIT_KINDS}
        hk_old = None if o is None else {kk: v for kk, v in (o.get('scan') or {}).items() if kk in HIT_KINDS and v}
        out('  title, the README`s head line at the tag: %s%s' % (PL.mask(title, I), vs(o, 'title', title, lambda x: PL.mask(str(x), I))))
        out('  version, the tag the papers cite: %s%s' % (tag, vs(o, 'tag', tag)))
        out('  the commit the tag names: %s%s' % (tagcell, vs(o, 'remote_commit', at, lambda x: (x or '')[:8])))
        out('  the record: %s%s' % (rec, (' -- beside b854: NOT COMPARED, not read at this act (b854: %s)' % o.get('record')[:120]) if o is not None and rec.startswith('NOT READ') and o.get('record')
                                        else vs(o, 'record', rec)))
        if row.get('archive'):
            a = row['archive']
            out('  the file the record would hold: %s ; %d bytes ; sha256 %s ; md5 %s ; files %d ; %s ; made from a clean clone at the tag in the '
                'scratch folder, removed when this row was written%s' % (a['name'], a['size'], a['sha256'], a['md5'], a['files'],
                                                                     'THE SAME AT TWO MAKINGS' if a['same'] else 'NOT THE SAME AT TWO MAKINGS',
                                                                     ' -- beside b854: NO BLOCK AT b854' if o is None else
                                                                     (' -- beside b854: SAME' if (o.get('archive') or {}).get('sha256') == a['sha256'] else
                                                                      ' -- beside b854: CHANGED (b854: %s, sha256 %s)' % ((o.get('archive') or {}).get('name'),
                                                                                                                         ((o.get('archive') or {}).get('sha256') or '')[:16]))))
        out('  licence, the tree`s licence file at the tag: %s%s' % (PL.mask(lic, I), vs(o, 'licence', lic, lambda x: PL.mask(str(x), I))))
        out('  toolchain, the line the tree holds: %s%s' % (tc, vs(o, 'toolchain', tc)))
        out('  the papers inside the gate that cite it, with the declarations each cites (the gated map): %s%s' % (
            ' ; '.join('%s (%d)' % (ti, len(ds)) for ti, ds in sorted(cby.items())) or 'NONE',
            vs(o, 'cited_by', cbn, lambda x: ' ; '.join('%s (%d)' % (ti, m) for ti, m in sorted((x or {}).items())) or 'NONE')))
        out('  the scan of (6)(c) over the tree at the tag: files %d ; %s ; the byline lines apart %d ; bare drive paths apart %d%s' % (
            nf, ' ; '.join('%s %d (%s)' % (kk.replace('_', ' ').upper(), len(v), ', '.join(v[:6])) for kk, v in sorted(hk.items())) or 'NO HIT',
            len(K.get('byline', [])), len(K.get('drive_path', [])),
            ' -- beside b854: NO BLOCK AT b854' if o is None else (' -- beside b854: SAME' if hk_old == {kk: v for kk, v in hk.items() if v} else
                                                                ' -- beside b854: CHANGED (b854: %s)' % (' ; '.join('%s %d' % (kk.replace('_', ' ').upper(), len(v)) for kk, v in sorted(hk_old.items())) or 'NO HIT'))))
        row['beside_b854'] = 'NO BLOCK' if o is None else o.get('tag')
        out('  description: %s (Q2: the README`s opening paragraph, word for word, by the recommendation)' % AUTH)
        out('  creators and their identifiers: %s (Q1)' % AUTH)
        out('  keywords, community and the words of the form: %s (Q6)' % AUTH)
        row.update(not_read=nr, authors=3, cited_by={ti: len(ds) for ti, ds in cby.items()})
        nr_all += nr
        na_all += 3
        out('  cells NOT READ %d ; cells THE AUTHOR`S 3' % nr)
        out('')
        rows.append(row)
    nsame = sum(1 for r in rows if (r.get('archive') or {}).get('same'))
    ntag = sum(1 for r in rows if r.get('remote_commit') and r['remote_commit'].startswith(r.get('map_commit') or 'x'))
    nhit = sum(1 for r in rows if any(kk in HIT_KINDS and v for kk, v in (r.get('scan') or {}).items()))
    nnew = sum(1 for r in rows if (r.get('record') or '').startswith('A NEW RECORD'))
    nver = sum(1 for r in rows if (r.get('record') or '').startswith('A NEW VERSION'))
    nrec = sum(1 for r in rows if (r.get('record') or '').startswith('NOT READ'))
    out('### ### **(4)(a) THE KERNELS: %d AT %d TAGS, BLOCKS %d ; TAGS AT THE REMOTE NAMING THE MAP`S COMMIT %d ; ARCHIVES THE SAME AT TWO MAKINGS %d ; A NEW RECORD %d, '
        'A NEW VERSION %d, THE RECORD NOT READ BY (R465)(15) %d ; TREES WITH A HIT %d ; CELLS NOT READ %d ; CELLS THE AUTHOR`S %d.**' % (
            len(order), len(rows), len(rows), ntag, nsame, nnew, nver, nrec, nhit, nr_all, na_all))
    return rows


# ---------------------------------------------------------------- the papers
IMG_RX = [re.compile(r'!\[[^\]]*\]\(\s*<?([^)\s>]+)'), re.compile(r'(?i)<img[^>]*\bsrc="([^"]+)"'),
          re.compile(r'(?i)\]\(\s*<?(?!https?:|mailto:|#)([^)\s>]+\.(?:png|svg|jpe?g|gif|pdf|csv|html?|json|txt|zip))')]


def calls_for(text):
    """[(line, the path called for)]: an image, an <img>, or a link to a local file that is not a paper"""
    R = []
    for k, l in enumerate(text.split(NL), 1):
        seen = set()
        for rx in IMG_RX:
            for m in rx.finditer(l):
                p = m.group(1).split('#')[0]
                if p and not p.startswith('http') and p not in seen:
                    seen.add(p)
                    R.append((k, p))
    return R


def summary_span(text):
    """the paper's opening: from its second line to the line before the first heading that follows the first body line; (a, b) or None"""
    L = text.split(NL)
    body = None
    for k in range(1, len(L)):
        l = L[k].strip()
        if not l:
            continue
        if l.startswith('#'):
            if body is not None:
                return (2, k) if k >= 2 else None
            continue
        if body is None:
            body = k + 1
    return None


def words(text, a, b, I):
    n = 0
    for l in text.split(NL)[a - 1:b]:
        s = l.strip()
        if not s or s.startswith('#'):
            continue
        low = s.lower()
        if any(x.lower() in low for x in I[:2] if x):
            continue
        n += len(re.findall(r"[^\W_]+(?:['’\-][^\W_]+)*", s))
    return n


def ctl_paper():
    t = '# Title\n\n*by someone*\n\nThe opening paragraph has seven words here.\n\n## 1. First\n\n![a fig](fig.png)\nsee [the table](data.csv) and ' \
        '[a paper](Other.md) and [web](https://x.org/a.png)\n'
    s = summary_span(t)
    c = calls_for(t)
    t2 = '# Title\n## Subtitle\n\nbody line\n\n## Next\n'
    E = ['**Dated line (2026-12-16, b820, `(R430)`(9)(b)) — X v1.3: ITS DEPOSITED EDITION IS v1.0.** X v1.3 (`day1/X_v1_3.md`, the papers\' b) is']
    ok = (s == (2, 6) and words(t, 2, 6, ['someone']) == 7 and c == [(9, 'fig.png'), (10, 'data.csv')] and summary_span(t2) == (2, 5)
          and PL.errata_lines(E).get('X')[4] == 'v1.0')
    return ok, 'planted: the opening before the first numbered section read by its lines with its words, the byline line not counted; a ' \
               'subtitle read inside the opening; an image and a local file called for, a paper and a web address not; a dated line read for its deposited edition'


def p3_titles():
    t = io.open(TEXTS, encoding='utf-8').read()
    m = re.search(r'\(P3\) The monograph\'s companions are seven, by title: (.+?) \(the author\'s mark', t)
    if not m:
        return None
    T7 = []
    for x in m.group(1).split('; '):
        x = re.sub(r'^and ', '', x.strip())
        x = re.sub(r', deposited under the title .*$', '', x).strip()
        T7.append(x)
    return T7


def b854_list():
    L = io.open(B823, encoding='utf-8').read().split(NL)
    i = [k for k, l in enumerate(L) if l.startswith('## THE TWENTY PAPERS INSIDE AFTER THE ACT')][0]
    F = []
    for l in L[i + 1:]:
        if not l.startswith('  '):
            break
        m = re.search(r'\s([\w\-]+\.md) ; (\d+) bytes ; sha256 ([0-9a-f]{64})', l)
        if m:
            F.append((m.group(1), int(m.group(2)), m.group(3)))
    return F


def b855_list():
    """### b855 (00:12Z), (R465)(16)(a): b854's list of the twenty inside, as this act's entries leave it: each earlier edition an entry removed
    replaced by the edition entered, with its bytes and sha256 as the entry bank gives them (data/b855_safe.json, each read back as wanted)"""
    S = json.load(io.open(os.path.join(RELAY, 'data', 'b855_safe.json'), encoding='utf-8')).get('entries') or {}
    rep = {}
    for _k, e in S.items():
        st, rb = e.get('stage') or {}, e.get('readback') or {}
        if not rb.get('as_wanted') or not st.get('name'):
            continue
        it = [x for x in st.get('items') or [] if x.get('name') == st['name']]
        rem = (st.get('removed') or {}).get('name')
        if it and rem:
            rep[rem] = (st['name'], it[0]['bytes'], it[0]['sha256'])
    return [rep.get(f, (f, n, s)) for f, n, s in b854_list()], len(rep)


def b824_paper(fname):
    rs = [r for r in b824_rows('papers') if PL.stem(r.get('file') or '') == PL.stem(fname)]
    return rs[0] if rs else None


def remote_head(repo):
    rr = subprocess.run(['git', '-C', repo, 'ls-remote', 'origin', 'refs/heads/main'], capture_output=True, env=ENV, timeout=120)
    m = re.match(r'^([0-9a-f]{40})', rr.stdout.decode('utf-8', 'replace'))
    return (m.group(1) if m else None), rr.returncode


def gated_at():
    rh, ex = remote_head(CLONE)
    _r, head = git(CLONE, 'rev-parse', 'HEAD')
    head = head.strip()
    return (rh or head), ('the remote`s main read %s, HEAD %s, %s' % (rh[:8], head[:8], 'EQUAL' if rh == head else 'NOT EQUAL')) if rh else \
        ('the remote not read (ls-remote exit %d): HEAD %s, b854`s closing read the remote`s main 85a9350f' % (ex, head[:8]))   # ### b855 step zero: b854's figure 0401bae1 as carried, set to b854's closing (the gated main at this act's start, 85a9350f)


def pp_at():
    rh, ex = remote_head(PP)
    _r, tr = git(PP, 'rev-parse', 'origin/main')
    tr = tr.strip()
    return (rh or tr), ('the papers` remote main read %s' % rh[:8]) if rh else ('the papers` remote not read (ls-remote exit %d): its tracking ref %s' % (ex, tr[:8]))


def copy_of_record(fname, ppfiles, reg):
    cands = [f for f in ppfiles if os.path.basename(f) == fname]
    named = [f for f in cands if f in reg]
    return named[0] if len(named) == 1 else None, cands


def part_papers(I, acct):
    gat, gtxt = gated_at()
    ppat, ptxt = pp_at()
    _r, err = git(PP, 'show', '%s:ERRATA.md' % ppat)
    _r, reg = git(PP, 'show', '%s:REGISTRY.md' % ppat)
    _r, ppl = git(PP, 'ls-tree', '-r', '--name-only', ppat)
    ppfiles = [x for x in ppl.split(NL) if x]
    E = PL.errata_lines(err.split(NL))
    lean = map_cited_by(io.open(os.path.join(CLONE, 'MAP_OF_LEAN.md'), encoding='utf-8').read())
    BT = between(io.open(os.path.join(CLONE, 'MAP_BETWEEN_PAPERS.md'), encoding='utf-8').read())
    V = PL.vis_bank()
    priv = sorted([k for k, v in V.items() if v == 'PRIVATE'] + [PL.NAME])
    P = PL.d_patterns(priv, ['REGISTRY.md', 'ERRATA.md'])
    T7 = p3_titles() or []
    LST, nent = b855_list()
    out('## (4)(b) THE PAPERS, %d, IN THE ORDER OF b854`S LIST OF THE TWENTY INSIDE (data/b854_closing.txt :175-:194) AS THIS ACT`S %d ENTRIES LEAVE IT '
        '(each earlier edition replaced by the edition entered, data/b855_safe.json) ; the gated repository at %s (%s) ; '
        'ERRATA.md and REGISTRY.md at %s ; the companions of (P3) by title: %d' % (len(LST), nent, gat[:8], gtxt, ppat[:8], len(T7)))
    out('')
    rows, nr_all, na_all = [], 0, 0
    for n, (fname, n823, s823) in enumerate(LST, 1):
        rc, b = gitb(CLONE, 'show', '%s:%s' % (gat, fname))
        nr = 0
        if rc != 0:
            out('### P%d. %s' % (n, fname))
            out('  the file: NOT READ: not at the gated repository`s %s' % gat[:8])
            rows.append(dict(n=n, file=fname, not_read=1))
            nr_all += 1
            out('')
            continue
        t = b.decode('utf-8')
        title = PL.head_title(t) or 'NOT READ: no head line'
        nr += 1 if title.startswith('NOT READ') else 0
        mono = PL.stem(fname) == 'A_Place_to_Stand'
        comp = any(title.startswith(x) for x in T7)
        rec = 'A NEW VERSION OF THE MONOGRAPH`S RECORD (P2), its block at (4)(c)' if mono else \
            ('A NEW RECORD (P1) AND A COPY IN THE MONOGRAPH`S NEW VERSION (P2), (P3)' if comp else 'A NEW RECORD (P1)')
        cor, cands = copy_of_record(fname, ppfiles, reg)
        callf = []
        for k, p in calls_for(t):
            if cor:
                q = os.path.normpath(os.path.join(os.path.dirname(cor), p)).replace('\\', '/')
                rq, qb = gitb(PP, 'show', '%s:%s' % (ppat, q))
                callf.append(dict(line=k, path=p, present=rq == 0, size=len(qb) if rq == 0 else None, sha256=sha(qb) if rq == 0 else None,
                                  md5=md5(qb) if rq == 0 else None))
            else:
                callf.append(dict(line=k, path=p, present=None))
        e = E.get(PL.stem(fname))
        dep = ('ERRATA :%d (%s, %s): %s' % (e[0], e[1], e[2], e[3])) if e else 'NOT READ: no dated line of ERRATA.md names its file'
        nr += 0 if e else 1
        sp = summary_span(t)
        sw = words(t, sp[0], sp[1], I) if sp else None
        nr += 0 if sp else 1
        kc = {}
        for d, k, tg, cm, tis in lean:
            if title in tis:
                kc.setdefault((k, tg, cm), set()).add(d)
        named = sorted(BT.get(title, set()))
        relay = sorted(set(x.replace('relay', '').replace('`', '').strip() for _k, kd, tk in PL.d_scan(t, P) if kd == 'A BANK OR TOOL OF THE RELAY' for x in tk))
        o = b824_paper(fname)
        kl = [[k, tg, cm, len(ds)] for (k, tg, cm), ds in sorted(kc.items())]
        cl = [dict(line=c['line'], path=c['path'], present=c['present'], sha256=c.get('sha256')) for c in callf]
        ocl = None if o is None else [dict(line=c.get('line'), path=c.get('path'), present=c.get('present'), sha256=c.get('sha256')) for c in (o.get('calls_for') or [])]
        out('### P%d. %s' % (n, title))
        out('  title, the paper`s head line: %s%s' % (title, vs(o, 'title', title)))
        out('  edition: %s%s' % (PL.vstr(fname) or 'NOT READ', vs(o, 'edition', PL.vstr(fname))))
        out('  the file the record would hold: %s ; %d bytes ; sha256 %s ; md5 %s (the gated repository at %s ; the list: %d bytes, %s)%s' % (
            fname, len(b), sha(b), md5(b), gat[:8], n823, 'THE SAME' if (n823 == len(b) and s823 == sha(b)) else 'NOT THE SAME',
            ' -- beside b854: NO BLOCK AT b854' if o is None else (' -- beside b854: SAME' if o.get('sha256') == sha(b) else
                                                                ' -- beside b854: CHANGED (b854: %s, %s bytes, sha256 %s)' % (o.get('file'), o.get('size'), (o.get('sha256') or '')[:16]))))
        out('  the files it calls for: %s%s' % ('NONE' if not callf else ' ; '.join(
            ':%d %s %s' % (c['line'], c['path'], ('NOT READ: no copy of record found' if c['present'] is None else
                                                  ('PRESENT beside the copy of record, %d bytes, sha256 %s, md5 %s' % (c['size'], c['sha256'], c['md5']) if c['present'] else 'ABSENT beside the copy of record')))
            for c in callf), ' -- beside b854: NO BLOCK AT b854' if o is None else (' -- beside b854: SAME' if ocl == cl else
                                                                                   ' -- beside b854: CHANGED (b854: %d called for)' % len(ocl))))
        out('  the record: %s%s' % (rec, vs(o, 'record', rec)))
        out('  a deposited edition, from ERRATA.md`s dated lines: %s%s' % (dep, vs(o, 'deposited', e[4] if e else None)))
        out('  the paper`s own summary, the candidate for the description (Q2): %s%s' % (
            ('lines :%d-:%d, %d words (headings, blank lines and the byline not counted), not quoted' % (sp[0], sp[1], sw)) if sp else 'NOT READ: no opening found',
            vs(o, 'summary_words', sw, lambda x: '%s words' % x)))
        out('  the kernels it cites, with their tags (the gated map): %s%s' % (
            ' ; '.join('%s %s `%s` (%d declarations)' % (k, tg or 'no tag', (cm or '')[:8], len(ds)) for (k, tg, cm), ds in sorted(kc.items())) or 'NONE',
            vs(o, 'kernels', kl, lambda x: ' ; '.join('%s %s (%s)' % (y[0], y[1], y[3]) for y in (x or [])) or 'NONE')))
        out('  the papers inside the gate it names (the gated map between papers): %d -- %s%s' % (len(named), ' ; '.join(named) or 'NONE',
                                                                                                  vs(o, 'named', named, lambda x: '%d named' % len(x or []))))
        out('  the relay`s banks and tools it cites: %d%s' % (len(relay), vs(o, 'relay', relay, lambda x: '%d' % len(x or []))))
        out('  description: %s (Q2) ; creators and their identifiers: %s (Q1) ; keywords, community and the words of the form: %s (Q6)' % (AUTH, AUTH, AUTH))
        out('  cells NOT READ %d ; cells THE AUTHOR`S 3' % nr)
        out('')
        rows.append(dict(n=n, file=fname, title=title, edition=PL.vstr(fname), size=len(b), sha256=sha(b), md5=md5(b), same_as_b854=(n823 == len(b) and s823 == sha(b)),
                         record=rec, companion=comp, monograph=mono, copy_of_record=cor, copy_candidates=cands, calls_for=callf, deposited=(e[4] if e else None),
                         dated_line=(e[0] if e else None), summary=sp, summary_words=sw, kernels=[[k, tg, cm, len(ds)] for (k, tg, cm), ds in sorted(kc.items())],
                         named=named, relay=relay, not_read=nr, authors=3))
        nr_all += nr
        na_all += 3
    ncomp = sum(1 for r in rows if r.get('companion'))
    ncall = sum(len(r.get('calls_for') or []) for r in rows)
    nabs = sum(1 for r in rows for c in (r.get('calls_for') or []) if c['present'] is False)
    out('### ### **(4)(b) THE PAPERS: BLOCKS %d ; THE SAME AS THE LIST AS THIS ACT`S ENTRIES LEAVE IT %d ; COMPANIONS BY (P3) %d ; FILES CALLED FOR %d, ABSENT %d ; A DEPOSITED EDITION %d ; '
        'CELLS NOT READ %d ; CELLS THE AUTHOR`S %d.**' % (len(rows), sum(1 for r in rows if r.get('same_as_b854')), ncomp, ncall, nabs,
                                                       sum(1 for r in rows if r.get('deposited')), nr_all, na_all))
    return rows


# ---------------------------------------------------------------- the monograph's new version
DIAGRAMS = ('PAPER_DEPENDENCIES.svg', 'FORMATION_ARCHITECTURE.html')
FORMER = {'Seven_Mechanism_Classes.md': ('THE_INSTRUCTIONS_IN_THE_SPECIFICATION_OF_XI', 'd1-5', 'Seven_Mechanism_Classes.md'),
          'ONE_PAGE_PROOF.md': ('WEIL_POSITIVITY_IS_EQUIVALENT_TO_THE_RIEMANN_HYPOTHESIS', 'd1-8', 'ONE_PAGE_PROOF.md')}


def reading(key, new, err_file):
    """the reading of one public file beside the new version's files: (word, the file it is replaced by or None)"""
    if key in DIAGRAMS:
        return 'STANDS WITH THE EARLIER VERSIONS AND IS NOT IN THE NEW ONE BY THE AUTHOR`S ANSWER (P11)', None
    if key == 'ERRATA.md':
        return 'REPLACED BY', err_file
    if key in FORMER:
        hit = [f for f in new if PL.stem(f) == FORMER[key][0]]
        return ('REPLACED BY', hit[0]) if hit else ('NO WORD OF THE AUTHOR`S YET', None)
    st = PL.stem(key)
    hit = [f for f in new if PL.norm(PL.stem(f)) == PL.norm(st)]
    return ('REPLACED BY', hit[0]) if hit else ('NO WORD OF THE AUTHOR`S YET', None)


def ctl_mono():
    new = ['A_Place_to_Stand_v7_16.md', 'THE_INSTRUCTIONS_IN_THE_SPECIFICATION_OF_XI_v5_7.md', 'ERRATA.md']
    ok = (reading('A_Place_to_Stand.md', new, 'ERRATA.md') == ('REPLACED BY', 'A_Place_to_Stand_v7_16.md')
          and reading('Seven_Mechanism_Classes.md', new, 'ERRATA.md') == ('REPLACED BY', 'THE_INSTRUCTIONS_IN_THE_SPECIFICATION_OF_XI_v5_7.md')
          and reading('PAPER_DEPENDENCIES.svg', new, 'ERRATA.md')[0].startswith('STANDS WITH')
          and reading('ONE_PAGE_PROOF.md', new, 'ERRATA.md')[0] == 'NO WORD OF THE AUTHOR`S YET'
          and reading('Planted_Unknown.md', new, 'ERRATA.md')[0] == 'NO WORD OF THE AUTHOR`S YET')
    return ok, 'planted: a public file read as replaced by its paper, a former title by its paper of today, a diagram as standing with the ' \
               'earlier versions, a former title with no paper beside it and an unknown file each as NO WORD'


def record_meta(rid, I):
    st, body, _s, _l = zen_get('https://zenodo.org/api/records/' + rid)
    if st != 200:
        return st, None
    o = json.loads(body.decode('utf-8'))
    m = o.get('metadata') or {}
    lic = m.get('license')
    lic = lic.get('id') if isinstance(lic, dict) else lic
    rt = m.get('resource_type') or {}
    return st, dict(id=str(o.get('id')), concept=str(o.get('conceptrecid')), version=m.get('version'), date=m.get('publication_date'),
                    title=PL.mask(m.get('title') or '', I)[:200], creators=bool(m.get('creators')), licence=lic,
                    resource_type=(rt.get('title') or rt.get('type') or '') + ((' / ' + rt.get('subtype')) if rt.get('subtype') else ''),
                    language=m.get('language'), keywords=[PL.mask(k, I) for k in (m.get('keywords') or [])],
                    communities=[c.get('id') if isinstance(c, dict) else str(c) for c in (m.get('communities') or [])],
                    related=len(m.get('related_identifiers') or []),
                    files=[dict(key=PL.mask(f.get('key') or '', I), size=f.get('size'), checksum=f.get('checksum')) for f in (o.get('files') or [])])


def part_monograph(I, acct):
    PR = json.load(io.open(RJ % 'papers', encoding='utf-8'))['rows']
    t = io.open(TEXTS, encoding='utf-8').read()
    m8 = re.search(r'\(P8\) The title of the monograph\'s record: "(.+?)" \(', t)
    title = m8.group(1) if m8 else 'NOT READ: (P8) not found in data/b824_texts.txt'
    ppat, ptxt = pp_at()
    rc, eb = gitb(PP, 'show', '%s:ERRATA.md' % ppat)
    mono = [r for r in PR if r.get('monograph')]
    comps = [r for r in PR if r.get('companion')]
    files = [(r['file'], r['title'], r['edition'], r['size'], r['sha256'], r['md5']) for r in mono + comps]
    eh = PL.head_title(eb.decode('utf-8')) if rc == 0 else None
    if rc == 0:
        files.append(('ERRATA.md', eh or 'ERRATA.md (no head line)', 'as it stands at the papers` remote %s' % ppat[:8], len(eb), sha(eb), md5(eb)))
    nr = (0 if m8 else 1) + (0 if rc == 0 else 1) + (0 if len(comps) == 7 else 1)
    out('## (4)(c) THE MONOGRAPH`S NEW VERSION')
    out('')
    out('### THE MONOGRAPH`S NEW VERSION: %s' % title)
    out('  the record: a new version of the record whose number for all versions ends %s ((P2))' % CONCEPT[-8:])
    out('  title, as (P8) gives it: %s' % title)
    out('  version: v2.0.0 ((P10))')
    out('  the files the new version would hold, %d: the monograph, its %d companions (each the file of its own record, equal in bytes) and ERRATA.md as '
        'it stands at the papers` remote (%s):' % (len(files), len(comps), ptxt))
    for f in files:
        out('    %s | %s | %s | %d bytes | sha256 %s | md5 %s' % f)
    out('  the list of those files: data/b855_monograph_files_list.txt, a plain table drafted by the seat')
    st, _b, _s, loc = zen_get('https://zenodo.org/api/records/' + CONCEPT)
    to = re.search(r'/records/(\d+)', loc or '')
    rid = to.group(1) if to else None
    R = None
    if rid:
        s2, R = record_meta(rid, I)
        time.sleep(2)
    pub = []
    if not R:
        out('  THE NEWEST PUBLIC VERSION: NOT READ (the record for all versions answered HTTP %s%s)' % (st, (', its version %s' % rid) if rid else ''))
        nr += 1
    else:
        out('  the newest public version: record %s, version %s, %s, files %d%s' % (R['id'], R['version'], R['date'], len(R['files']),
                                                                                ' ; the page gives the creators, not printed here' if R['creators'] else ''))
        newf = [f[0] for f in files]
        el = PL.errata_lines(eb.decode('utf-8').split(NL)) if rc == 0 else {}
        _r, reg = git(PP, 'show', '%s:REGISTRY.md' % ppat)
        regl = reg.split(NL)
        for f in R['files']:
            w, by = reading(f['key'], newf, 'ERRATA.md')
            conf = ''
            if f['key'] in FORMER and by:
                st_, rid_, old = FORMER[f['key']]
                e = el.get(PL.stem(by))
                rrow = [k for k, l in enumerate(regl, 1) if re.match(r'^\|\s*%s\s*\|' % re.escape(rid_), l) and old in l]
                if e and e[4] and rrow:
                    vr = re.search(r'\|\s*(v[\d.]+)\s*\|', regl[rrow[0] - 1])
                    conf = ' ; CONFIRMED by ERRATA :%d (its deposited edition %s) and REGISTRY :%d (row %s, the file %s, %s)' % (
                        e[0], e[4], rrow[0], rid_, old, vr.group(1) if vr else 'no version cell')
                    if vr and vr.group(1) != e[4]:
                        conf += ' ; THE LINE DOES NOT BEAR IT OUT: the versions differ'
                else:
                    conf = ' ; THE LINE DOES NOT BEAR IT OUT: %s' % ('no dated line' if not e else 'no registry row naming %s' % old)
            pub.append(dict(key=f['key'], size=f['size'], checksum=f['checksum'], reading=w, by=by))
            out('    %s | %s bytes | %s | %s%s%s' % (f['key'], f['size'], f['checksum'], w, (' ' + by) if by else '', conf))
    nw = [p for p in pub if p['reading'].startswith('NO WORD')]
    out('  description: %s (Q2) ; creators and their identifiers: %s (Q1) ; keywords, community and the words of the form: %s (Q6)' % (AUTH, AUTH, AUTH))
    out('  cells NOT READ %d ; cells THE AUTHOR`S 3' % nr)
    out('')
    out('### ### **(4)(c) THE MONOGRAPH`S NEW VERSION: BLOCKS 1 ; FILES %d (THE MONOGRAPH 1, COMPANIONS %d, ERRATA.md %d) ; THE NEWEST PUBLIC VERSION`S FILES %s: '
        'REPLACED BY %d, STANDING WITH THE EARLIER VERSIONS %d, NO WORD %d ; CELLS NOT READ %d ; CELLS THE AUTHOR`S 3.**' % (
            len(files), len(comps), 1 if rc == 0 else 0, len(pub) if R else 'NOT READ', sum(1 for p in pub if p['reading'] == 'REPLACED BY'),
            sum(1 for p in pub if p['reading'].startswith('STANDS')), len(nw), nr))
    L = ['b855 -- (R465)(4)(c): THE FILES OF THE MONOGRAPH`S NEW VERSION (v2.0.0), A PLAIN TABLE DRAFTED BY THE SEAT FOR THE RECORD (tools/b855_records.py, %s)' % utc(),
         '', '| File | Title | Edition |', '|---|---|---|'] + ['| %s | %s | %s |' % (f[0], f[1], f[2]) for f in files] + \
        ['', '### ### **FILES %d: THE MONOGRAPH, %d COMPANIONS AND ERRATA.md ; EACH COMPANION THE FILE OF ITS OWN RECORD, EQUAL IN BYTES.**' % (len(files), len(comps))]
    return dict(title=title, version='v2.0.0', files=[dict(file=f[0], title=f[1], edition=f[2], size=f[3], sha256=f[4], md5=f[5]) for f in files],
                public=(dict((k, v) for k, v in R.items() if k != 'files') if R else None), public_files=pub, no_word=[p['key'] for p in nw],
                not_read=nr, authors=3), NL.join(L) + NL


# ---------------------------------------------------------------- (5) the relations and the order
def page_text(url):
    if url:   # ### b855 step zero, (R465)(15): no page of the documentation at Zenodo is read; the status -15, the cause ZEN_NOT_READ
        return -15, ZEN_NOT_READ
    import urllib.request
    import urllib.error
    req = urllib.request.Request(url, method='GET', headers={'User-Agent': Z.UA, 'Accept': 'text/html'})
    try:
        with Z.OPENER.open(req, timeout=60) as r:
            return r.status, r.read().decode('utf-8', 'replace')
    except urllib.error.HTTPError as e:
        return e.code, ''
    except Exception as e:
        return 0, type(e).__name__


def flat(h):
    h = re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', h)
    h = re.sub(r'<[^>]+>', ' ', h)
    return re.sub(r'\s+', ' ', HTML.unescape(h)).replace('\u2019', "'")


def found(h, needle):
    return re.sub(r'\s+', ' ', needle) in flat(h)


def ctl_docs():
    h = '<p>You can <b>edit the metadata</b> (title, creators, etc) of a published record at any time.</p><script>x</script>'
    return (found(h, 'You can edit the metadata (title, creators, etc) of a published record at any time') and not found(h, 'reserve a DOI')), \
        'planted: a page whose words stand across a tag read as found, and words absent from it read as not found'


def docs_read():
    Rd, cache = {}, {}
    for k, (url, needle, word) in DOCS.items():
        if url not in cache:
            cache[url] = page_text(url)
            time.sleep(2)
        st, h = cache[url]
        Rd[k] = dict(url=url, status=st, found=(st == 200 and found(h, needle)), word=word, needle=needle)
        if k == 'kinds' and st == 200:
            Rd[k]['kinds'] = [w for w in KIND_WORDS if re.search(r'(?<![\w])%s(?![\w])' % w, flat(h))]
    return Rd


def part_relations(I, acct):
    KR = json.load(io.open(RJ % 'kernels', encoding='utf-8'))['rows']
    PR = json.load(io.open(RJ % 'papers', encoding='utf-8'))['rows']
    MR = json.load(io.open(RJ % 'monograph', encoding='utf-8'))['row']
    Rd = docs_read()
    kinds = set(Rd['kinds'].get('kinds') or [])
    out('b855 -- (R465)(5): THE RELATIONS BETWEEN THE RECORDS BY NAME, AND THE ORDER OF OPENING (tools/b855_records.py relations, begun %s)' % utc())
    out('')
    out('### Each relation by the records` titles or names, the source line that joins them and the kind the seat proposes in Zenodo`s own word. No')
    out('### identifier is written: none exists until a record opens, and by (P12) the identifiers stand in the records` metadata and in no paper.')
    out('### No page of Zenodo`s documentation is read at this act ((R465)(15)): each page is cited by its address and the words b824 read there, with the cause it is not read.')
    out('')
    out('## THE DOCUMENTATION, NOT READ BY (R465)(15)')
    for k, d in Rd.items():
        out('  %-9s %s : %s' % (k, d['url'], ('the words "%s" FOUND: %s' % (d['needle'], d['word'])) if d['found'] else
                                 ('%s ; the words b824 read there: "%s"' % (ZEN_NOT_READ, d['needle'])) if d['status'] == -15 else
                                 'HTTP %s ; NOT READ: the words "%s" not found on the page as read' % (d['status'], d['needle'])))
    if Rd['kinds']['found']:
        out('  the kinds proposed below, each found as a word of that vocabulary on the page: %s ; the deposit form`s own labels for them: NOT READ (the '
            'help pages read list none)' % (', '.join(sorted(kinds)) or 'NONE'))

    def kw(w):
        return w if w in kinds else ('NOT READ (%s: the vocabulary not read by (R465)(15))' % w if Rd['kinds']['status'] == -15 else
                                     'NOT READ (%s not found in the vocabulary as read)' % w)
    out('')
    out('## (5)(a) THE RELATIONS')
    rel = []
    ktitle = {r['kernel']: r['kernel'] for r in KR}
    for r in PR:
        if r.get('not_read') and not r.get('title'):
            continue
        for k, tg, cm, nd in r.get('kernels') or []:
            rel.append(('a paper and a kernel it cites', r['title'], '%s at %s' % (ktitle.get(k, k), tg), 'MAP_OF_LEAN.md, %d row(s) citing %s' % (nd, k), kw('references')))
        for t2 in r.get('named') or []:
            rel.append(('a paper and a paper it names', r['title'], t2, 'MAP_BETWEEN_PAPERS.md, the rows of %s' % r['title'][:40], kw('references')))
    for r in PR:
        if r.get('companion'):
            rel.append(('the monograph`s new version and a companion`s own record', 'A Place to Stand, v2.0.0', r['title'], '(P2), (P3): the copy equal in bytes', kw('hasPart')))
    for r in KR:
        if (r.get('record') or '').startswith('A NEW VERSION'):
            rel.append(('a kernel`s new version and the record it continues', '%s at %s' % (r['kernel'], r.get('tag')), 'its record for all versions (by Zenodo`s '
                        'versioning)', '(P4); the record read at (4)(a)', kw('isNewVersionOf')))
    by = {}
    for i, (what, a, b, src, kd) in enumerate(rel, 1):
        out('  R%d | %s | %s | %s | %s | %s' % (i, what, a, b, src, kd))
        by[what] = by.get(what, 0) + 1
    out('### ### **(5)(a) RELATIONS %d: %s ; KINDS NOT READ %d ; NO IDENTIFIER WRITTEN.**' % (len(rel), ' ; '.join('%s %d' % kv for kv in sorted(by.items())),
                                                                                              sum(1 for x in rel if x[4].startswith('NOT READ'))))
    out('')
    out('## (5)(b) THE ORDER OF OPENING, A PROPOSAL FOR THE AUTHOR`S READ AND THE ORDER OF NO ACT UNTIL A RULING MAKES IT ONE ((P9): the kernels, then the papers, then the monograph`s new version)')
    out('  WHAT THE ORDER RESTS ON, AS THE DOCUMENTATION STATES IT:')
    out('    an identifier reserved on a draft before it is published: %s' % (Rd['reserve']['word'] + ' (%s)' % Rd['reserve']['url'] if Rd['reserve']['found'] else 'NOT READ'))
    out('    a published record`s description and related identifiers changed afterwards without a new version: %s' % (
        Rd['metadata']['word'] + ' (%s)' % Rd['metadata']['url'] if Rd['metadata']['found'] else 'NOT READ'))
    out('    a published record`s files changed: %s' % ('; '.join(Rd[k]['word'] + ' (%s)' % Rd[k]['url'] for k in ('files', 'files2', 'versions') if Rd[k]['found']) or 'NOT READ'))
    steps = []
    for r in KR:
        nv = (r.get('record') or '').startswith('A NEW VERSION')
        steps.append(('%s at %s' % (r['kernel'], r.get('tag')), '%s; the archive %s uploaded; the metadata the author fills (Q1, Q2, Q6); published' % (
            'a new version of its record opened' if nv else 'a draft opened', (r.get('archive') or {}).get('name', 'NOT READ')),
            'the record`s page read back: its version, its file`s name, size and md5 against (4)(a)'))
    for r in PR:
        if r.get('monograph') or not r.get('title'):
            continue
        steps.append((r['title'], 'a draft opened; the file %s uploaded; the metadata the author fills; the related identifiers to its kernels` records; published' % r['file'],
                      'the record`s page read back: its file`s name, size and md5 against (4)(b)'))
    steps.append(('A Place to Stand, the new version v2.0.0', 'a new version of the record ending %s opened; its %d files uploaded; the earlier files not carried '
                  'removed from the new version; the related identifiers to the companions` and the kernels` records; published' % (CONCEPT[-8:], len(MR['files'])),
                  'the record`s page read back: version v2.0.0, each file`s name, size and md5 against (4)(c)'))
    steps.append(('every record opened above', 'the related identifiers of the records opened earlier set to the records opened later, where the documentation '
                  'lets metadata change without a new version (above)', 'each record`s page read back for its related identifiers'))
    for i, (rec, what, rb) in enumerate(steps, 1):
        out('  %d. %s: %s ; then %s' % (i, rec, what, rb))
    out('### ### **(5)(b) THE ORDER OF OPENING: STEPS %d (KERNELS %d, PAPERS %d, THE MONOGRAPH`S NEW VERSION 1, THE RELATED IDENTIFIERS 1) ; THE THREE READINGS: '
        'RESERVE %s, METADATA %s, FILES %s ; A PROPOSAL, THE ORDER OF NO ACT.**' % (
            len(steps), len(KR), len(steps) - len(KR) - 2, 'READ' if Rd['reserve']['found'] else 'NOT READ', 'READ' if Rd['metadata']['found'] else 'NOT READ',
            'READ' if (Rd['files']['found'] or Rd['files2']['found']) else 'NOT READ'))
    return dict(docs=Rd, relations=[dict(what=a, a=b, b=c, source=d, kind=e) for a, b, c, d, e in rel], steps=len(steps))


# ---------------------------------------------------------------- (6) the checks
def part_checks(I, acct):
    PR = json.load(io.open(RJ % 'papers', encoding='utf-8'))['rows']
    KR = json.load(io.open(RJ % 'kernels', encoding='utf-8'))['rows']
    gat, gtxt = gated_at()
    ppat, ptxt = pp_at()
    out('b855 -- (R465)(6): THE CHECKS OF WHAT WOULD DEPOSIT (tools/b855_records.py checks, begun %s)' % utc())
    out('')
    out('### No sentence quoted: each place by file, line and kind. The relay reads public; the papers` repository and the gated repository read private.')
    out('')
    out('## (6)(a) INSIDE THE GATE BESIDE THE COPY OF RECORD: the gated repository at %s (%s) ; the copy of record the papers` file REGISTRY.md names, at %s (%s)' % (
        gat[:8], gtxt, ppat[:8], ptxt))
    A = []
    for r in PR:
        cor = r.get('copy_of_record')
        if not cor:
            A.append((r['file'], 'NOT READ: %s' % ('no file of the papers by its name' if not r.get('copy_candidates') else
                                                   'REGISTRY.md names none of %d candidate(s) by path' % len(r['copy_candidates']))))
            continue
        rc, b = gitb(PP, 'show', '%s:%s' % (ppat, cor))
        A.append((r['file'], ('EQUAL' if (rc == 0 and len(b) == r['size'] and sha(b) == r['sha256']) else 'DIFFERS') +
                  ' (the copy of record %s, %s bytes, sha256 %s)' % (cor, len(b) if rc == 0 else 'NOT READ', sha(b)[:16] if rc == 0 else '-')))
    for f, w in A:
        out('  %s | %s' % (f, w))
    ne = sum(1 for _f, w in A if w.startswith('EQUAL'))
    nd = sum(1 for _f, w in A if w.startswith('DIFFERS'))
    out('### ### **(6)(a): PAPERS %d ; EQUAL %d ; DIFFERS %d ; NOT READ %d.**' % (len(A), ne, nd, len(A) - ne - nd))
    out('')
    out('## (6)(b) WHAT A PUBLIC READER COULD NOT FOLLOW: table D of the plan tool over the twenty as they stand inside, and each bank or tool of the '
        'relay a paper cites at the relay`s remote head')
    PL.OUT.clear()
    Arows = [dict(file=r['file'], title=r['title'], ed=r['edition']) for r in PR if r.get('title')]
    Dd, tot, pk = PL.table_d(Arows)
    OUT.extend(PL.OUT)
    PL.OUT.clear()
    rh, ex = remote_head(RELAY)
    paths = sorted(set(p for r in PR for p in (r.get('relay') or [])))
    pres = {}
    for p in paths:
        q = p.split(':')[0].strip()
        rc = subprocess.run(['git', '-C', RELAY, 'cat-file', '-e', '%s:%s' % (rh, q)], capture_output=True).returncode if rh else 1
        pres[p] = rc == 0
    out('  THE RELAY`S REMOTE HEAD: %s' % ((rh[:8]) if rh else 'NOT READ (ls-remote exit %d)' % ex))
    for p in paths:
        out('    %s | %s' % (p, 'PRESENT' if pres[p] else 'ABSENT'))
    out('### ### **(6)(b): TABLE D LINES %d (%s) ; PAPERS NAMING A PRIVATE REPOSITORY %d ; RELAY PATHS CITED %d: PRESENT %d, ABSENT %d.**' % (
        sum(len(v) for v in Dd.values()), ' ; '.join('%s %d' % kv for kv in sorted(tot.items())), len(pk), len(paths), sum(pres.values()),
        len(paths) - sum(pres.values())))
    out('')
    out('## (6)(c) THE SCAN FOR STRINGS THAT MUST NOT DEPOSIT, its planted controls run first (THE CONTROLS above the parts: a planted host folder, a '
        'planted address and a planted identifier, none real); by file, line and kind, no string printed; the byline apart and no hit')
    ok, what = ctl_scan()
    out('  THE PLANTED CONTROL: %s -- %s' % (what, 'AS WANTED' if ok else 'NOT AS WANTED'))
    if not ok:
        raise RuntimeError('the scan`s control not as wanted')
    C = {}

    def sc(label, text):
        K = scan_text(text, I, acct)
        C[label] = K
        h = hits_of(K)
        out('  %s | %s | byline apart %d ; drive paths apart %d' % (label, ' ; '.join('%s %d (%s)' % (k.replace('_', ' ').upper(), len(v), ', '.join(':%d' % x for x in v[:12]))
                                                                                    for k, v in sorted(h.items())) or 'NO HIT', len(K['byline']), len(K['drive_path'])))
    for r in PR:
        rc, b = gitb(CLONE, 'show', '%s:%s' % (gat, r['file']))
        sc('the paper ' + r['file'], b.decode('utf-8', 'replace') if rc == 0 else '')
        for c in r.get('calls_for') or []:
            if c.get('present') and r.get('copy_of_record'):
                q = os.path.normpath(os.path.join(os.path.dirname(r['copy_of_record']), c['path'])).replace('\\', '/')
                _rc, qb = gitb(PP, 'show', '%s:%s' % (ppat, q))
                sc('its file ' + c['path'], qb.decode('utf-8', 'replace'))
    rc, eb = gitb(PP, 'show', '%s:ERRATA.md' % ppat)
    sc('ERRATA.md at %s' % ppat[:8], eb.decode('utf-8', 'replace'))
    sc('data/b855_monograph_files_list.txt', io.open(FLIST, encoding='utf-8').read())
    for r in KR:
        h = {k: v for k, v in (r.get('scan') or {}).items() if k in HIT_KINDS}
        out('  the kernel %s at %s (its scan at (4)(a), files %s) | %s' % (r['kernel'], r.get('tag'), r.get('scan_files'),
                                                                         ' ; '.join('%s %d (%s)' % (k.replace('_', ' ').upper(), len(v), ', '.join(v[:6])) for k, v in sorted(h.items())) or 'NO HIT'))
    ph = sum(1 for k, K in C.items() if k.startswith('the paper') and hits_of(K))
    fh = sum(1 for k, K in C.items() if k.startswith('its file') and hits_of(K))
    eh = bool(hits_of(C['ERRATA.md at %s' % ppat[:8]]))
    kh = sum(1 for r in KR if any(k in HIT_KINDS and v for k, v in (r.get('scan') or {}).items()))
    out('### ### **(6)(c): THE PLANTED CONTROL AS WANTED ; PAPERS 20 WITH A HIT %d ; FILES CALLED FOR WITH A HIT %d ; ERRATA.md %s ; THE LIST %s ; KERNEL TREES WITH A HIT %d OF %d.**' % (
        ph, fh, 'A HIT' if eh else 'NO HIT', 'A HIT' if hits_of(C['data/b855_monograph_files_list.txt']) else 'NO HIT', kh, len(KR)))
    out('')
    out('## (6)(d) ERRATA.md AS A FILE OF A PUBLIC RECORD: table D`s kinds over it, by kind and count, no line quoted, none edited')
    V = PL.vis_bank()
    priv = sorted([k for k, v in V.items() if v == 'PRIVATE'] + [PL.NAME])
    _r, names = git(PP, 'ls-tree', '--name-only', ppat)
    led = sorted(x for x in names.split(NL) if x.endswith('.md') and x != 'README.md')
    ledgers = led + [x[:-3] for x in led if x[:-3].isupper() and len(x[:-3]) > 5]
    HD = PL.d_scan(eb.decode('utf-8', 'replace'), PL.d_patterns(priv, sorted(ledgers, key=len, reverse=True)))
    dk = {}
    for _k, kd, _t in HD:
        dk[kd] = dk.get(kd, 0) + 1
    out('### ### **(6)(d): ERRATA.md LINES %d ; LINES WITH A KIND OF TABLE D %d: %s.**' % (eb.count(b'\n'), len(HD), ' ; '.join('%s %d' % kv for kv in sorted(dk.items())) or 'NONE'))
    out('')
    out('## (6)(e) THE RELAY AS THE PLACE THE PAPERS` BANKS ARE READ: the scan of (c) over the relay`s tree at its remote head %s, by kind and count' % ((rh or '')[:8] or 'NOT READ'))
    tk, tf, nfiles, fk, ownf = {}, {}, 0, {}, set()
    OWN = own_folders()
    ok, what = ctl_forms()
    out('  THE PLANTED CONTROL OF THE FORMS: %s -- %s' % (what, 'AS WANTED' if ok else 'NOT AS WANTED'))
    if not ok:
        raise RuntimeError('the forms` control not as wanted')
    if rh:
        _r, ls = git(RELAY, 'ls-tree', '-r', '--name-only', rh)
        L = [x for x in ls.split(NL) if x]
        pr = subprocess.Popen(['git', '-C', RELAY, 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        for f in L:
            pr.stdin.write(('%s:%s\n' % (rh, f)).encode('utf-8'))
            pr.stdin.flush()
            hd = pr.stdout.readline().decode('utf-8', 'replace').split()
            if len(hd) < 3 or hd[1] == 'missing':
                continue
            body = pr.stdout.read(int(hd[2]))
            pr.stdout.read(1)
            nfiles += 1
            txt = body.decode('utf-8', 'replace')
            K = scan_text(txt, I, acct)
            for k, v in K.items():
                if v:
                    tk[k] = tk.get(k, 0) + len(v)
                    tf.setdefault(k, []).append(f)
            if K['host_folder']:
                TL = txt.split(NL)
                for x in K['host_folder']:
                    l = TL[x - 1]
                    for n, rx in FORMS:
                        if rx.search(l):
                            fk[n] = fk.get(n, 0) + 1
                    if any(m.group(1).lower() in OWN for m in USER_RX.finditer(l)):
                        fk['own'] = fk.get('own', 0) + 1
                        ownf.add(f)
        pr.stdin.close()
        pr.wait()
    for k in sorted(tk):
        fl = tf[k]
        out('  %s: lines %d in files %d%s' % (k.replace('_', ' ').upper(), tk[k], len(fl),
                                              (' -- ' + ', '.join(fl[:40]) + ((' and %d more' % (len(fl) - 40)) if len(fl) > 40 else '')) if k == 'host_folder' else ''))
    out('  A FOLDER OF A HOST BY ITS FORM (a line may carry more than one form): %s' % (' ; '.join('%s %d' % (n, fk.get(n, 0)) for n, _rx in FORMS)))
    out('  OF THOSE, THE LINES THAT CARRY THIS HOST`S OWN PROFILE FOLDER BY NAME (long or short form, the name held in memory and never printed): '
        'lines %d in files %d%s' % (fk.get('own', 0), len(ownf), (' -- ' + ', '.join(sorted(ownf)[:40]) + ((' and %d more' % (len(ownf) - 40)) if len(ownf) > 40 else ''))
                                   if ownf else ''))
    hist = history_line()
    out('  THE PATH OF A HOST IN THE RELAY`S HISTORY, held for the author`s word since 14 December 2026: %s' % hist)
    out('### ### **(6)(e): THE RELAY`S TREE AT %s, FILES %d ; A FOLDER OF A HOST %d LINE(S) IN %d FILE(S), THE HOST`S OWN PROFILE FOLDER BY NAME %d LINE(S) IN %d FILE(S) ; '
        'THE HISTORY`S PATH %s ; NOTHING QUOTED ; NO HISTORY REWRITTEN, NO COURSE PROPOSED.**' % (
            (rh or '')[:8], nfiles, tk.get('host_folder', 0), len(tf.get('host_folder', [])), fk.get('own', 0), len(ownf),
            'NOT READ' if hist.startswith('NOT READ') else 'LOCATED BY ITS BANK`S LINE'))
    return dict(a=[dict(file=f, reading=w) for f, w in A], equal=ne, differs=nd, d_tot=tot, relay_paths=len(paths), present=sum(pres.values()),
                absent=[p for p in paths if not pres[p]], paper_hits=ph, file_hits=fh, errata_hit=eh, kernel_hits=kh, errata_d=dk,
                relay_files=nfiles, relay_kinds=tk, relay_host_files=tf.get('host_folder', []), relay_forms=fk, relay_own_files=sorted(ownf), history=hist)


HISTORY_RX = re.compile(r'(?i)(path of a host|host`s path|host path|folder of the host)[^\n]{0,80}(history)')


def history_line():
    """the line of the relay`s banks that locates the path of a host in the relay`s history: the bank and line, nothing quoted.
    ### b824 mend (b824`s events (23)): the first run searched "path of a host" and read NOT READ; the banks write "the path of the host in the
    relay`s history (data/<bank>", so the naming is searched in both articles and the bank it cites is read for its line"""
    _r, ls = git(RELAY, 'grep', '-n', '-I', '-i', '-E', r'path of (a|the) host in the relay.s (public )?history \(data/', 'HEAD', '--',
                 'data/b81*', 'data/b80*', 'data/b79*')
    H = [l for l in ls.split(NL) if l]
    if not H:
        return 'NOT READ: no bank of b790 to b819 names it with the bank that holds it'
    first = sorted(H, key=lambda l: (l.split(':')[1], int(l.split(':')[2])))[0]
    _h, path, ln = first.split(':')[:3]
    m = re.search(r'(?i)path of (?:a|the) host in the relay.s (?:public )?history \((data/[\w.\-]+)', first)
    bank = m.group(1) if m else None
    if not bank:
        return 'NOT READ: relay %s :%s names it, the bank it cites not read' % (path, ln)
    _r, b = git(RELAY, 'grep', '-n', '-I', '-i', '-E', r'host.*histor|histor.*host', 'HEAD', '--', bank)
    B = [l.split(':')[2] for l in b.split(NL) if l]
    return ('relay %s :%s (%d line(s) of that bank), the bank relay %s :%s cites; named in %d line(s) of the banks of b790 to b819' % (
        bank, ', :'.join(B), len(B), path, ln, len(H))) if B else 'NOT READ: relay %s :%s cites %s, which holds no such line' % (path, ln, bank)


FORMS = (('a drive`s Users folder', PL.HOST_RX[0]), ('a /Users/ folder', PL.HOST_RX[1]), ('a /home/ folder', PL.HOST_RX[2]),
         ('an AppData folder', PL.HOST_RX[3]), ('a .claude folder', PL.HOST_RX[4]))
USER_RX = re.compile(r'(?i)(?:[A-Z]:[\\/]+|/(?:[a-z]/)?)(?:Users|home|Documents and Settings)[\\/]+([^\\/\s`\'"<>)]+)')


def own_folders():
    """the folder names of this host's own profile, long and short, lowercase; held in memory, never printed"""
    h = os.path.basename(os.path.expanduser('~')).lower()
    S = {h, h.replace(' ', '')}
    try:
        import ctypes
        buf = ctypes.create_unicode_buffer(512)
        if ctypes.windll.kernel32.GetShortPathNameW(os.path.expanduser('~'), buf, 512):
            S.add(os.path.basename(buf.value).lower())
    except Exception:
        pass
    return {x for x in S if x}


def ctl_forms():
    own = {'plantedhost', 'planted~1'}
    t = ['C:\\Users\\PlantedHost\\x', '/c/Users/PLANTED~1/y', '/home/other/z', 'see AppData/Local', '~/.claude/projects', 'clean']
    F = [[n for n, rx in FORMS if rx.search(l)] for l in t]
    O = [bool(m and m.group(1).lower() in own) for m in (USER_RX.search(l) for l in t)]
    ok = (F[0] == ['a drive`s Users folder'] and F[1] == ['a /Users/ folder'] and F[2] == ['a /home/ folder'] and F[3] == ['an AppData folder']
          and F[4] == ['a .claude folder'] and F[5] == [] and O == [True, True, False, False, False, False])
    return ok, 'planted, none real: a host folder in each of five forms read by its form, a planted profile name read in its long and short ' \
               'forms as the host`s own and another user`s folder and a bare .claude folder not, a clean line read clean'


# ---------------------------------------------------------------- (7) the matters
def q_texts():
    t = io.open(TEXTS, encoding='utf-8').read()
    m = re.search(r'THE MATTERS, each printed by \(7\) with the figures of the tables\. (.*)', t)
    s = m.group(1).split(NL)[0] if m else ''
    Q = re.split(r'(?=\(Q\d\) )', s)
    return [q.strip() for q in Q if q.startswith('(Q')]


def part_matters(I, acct):
    KR = json.load(io.open(RJ % 'kernels', encoding='utf-8'))['rows']
    PR = json.load(io.open(RJ % 'papers', encoding='utf-8'))['rows']
    MR = json.load(io.open(RJ % 'monograph', encoding='utf-8'))['row']
    RL = json.load(io.open(RELJ, encoding='utf-8'))
    CK = json.load(io.open(CHJ, encoding='utf-8'))
    Q = q_texts()
    out('## (7) THE MATTERS THAT WAIT ON THE AUTHOR, PRINTED AND NOT PUT (no question goes through the composer; the author answers them to the navigator)')
    out('### By [W7] the author has answered the seven ahead: each reads ANSWERED AHEAD, AS RECOMMENDED, then its figures; where its recommendation carries a')
    out('### condition of its own, THE CONDITION HOLDS or A FIGURE FOR THE AUTHOR`S READ. A matter the seat adds is marked THE SEAT`S and has no answer.')
    out('')
    lic_k = sorted(set((r.get('licence') or 'NOT READ').split(' (')[0] for r in KR))
    pub = MR.get('public') or {}
    kd = RL['docs']
    figs = {
        'Q1': ('the kernels` licence files: %s ; the monograph`s public record carries the licence %s' % ('; '.join(lic_k), pub.get('licence') or 'NOT READ'),
               len(lic_k) == 1 and not lic_k[0].startswith(('NO LICENCE', 'NOT READ'))),
        'Q2': ('the documentation read: an identifier reserved on a draft %s ; metadata changed without a new version %s (data/b855_relations.txt)' % (
            'READ, AS THE LEAD' if kd['reserve']['found'] else ('NOT READ BY (R465)(15)' if kd['reserve']['status'] == -15 else 'NOT READ'),
            'READ, AS THE LEAD' if kd['metadata']['found'] else ('NOT READ BY (R465)(15)' if kd['metadata']['status'] == -15 else 'NOT READ')),
            kd['reserve']['found'] and kd['metadata']['found']),
        'Q3': ('the twenty papers` files are Markdown, each a file inside the gate (data/b855_records.txt (4)(b)) ; the public record`s files: %s' % (
            ', '.join(sorted(set(os.path.splitext(f['key'])[1] for f in MR.get('public_files') or []))) or 'NOT READ'), None),
        'Q4': ('(6)(c) over ERRATA.md: %s ; (6)(d): %s' % ('A HIT' if CK['errata_hit'] else 'NO HIT', ' ; '.join('%s %d' % kv for kv in sorted(CK['errata_d'].items())) or 'NONE'),
               not CK['errata_hit']),
        'Q5': ('(6)(e): the relay`s tree, files %d, A FOLDER OF A HOST in %d file(s), this host`s own profile folder by name in %d file(s) ; the history`s path: %s' % (
            CK['relay_files'], len(CK['relay_host_files']), len(CK.get('relay_own_files') or []), CK['history']),
               len(CK['relay_host_files']) == 0),
        'Q6': ('the monograph`s public record today: the kind %s ; the date %s ; the language %s ; keywords %d ; communities %d' % (
            pub.get('resource_type') or 'NOT READ', pub.get('date') or 'NOT READ', pub.get('language') or 'NONE GIVEN', len(pub.get('keywords') or []),
            len(pub.get('communities') or [])), None),
        'Q7': ('the order of (5)(b): steps %d' % RL['steps'], None),
    }
    for q in Q:
        k = q[1:3]
        f, cond = figs.get(k, ('NO FIGURE', None))
        out('  %s' % q)
        out('      ANSWERED AHEAD, AS RECOMMENDED ([W7]). THE FIGURES: %s%s' % (f, '' if cond is None else
                                                                             (' -- THE CONDITION HOLDS' if cond else ' -- A FIGURE FOR THE AUTHOR`S READ')))
        if k == 'Q5':
            out('      ANSWERED AGAIN ON 19 DECEMBER, 20:49Z ((R465)(16)(c), (12)): option (1), the relay`s tree deposited at a tag that reads clean, '
                'cut by the act that deposits and by none before it. THE FIGURES are those above.')
    seat = []
    if MR.get('no_word'):
        seat.append('THE PUBLIC FILES WITH NO WORD OF THE AUTHOR`S YET (4)(c): %s. Whether each stands with the earlier versions or goes in the new one.' % ', '.join(MR['no_word']))
    ab = [(r['title'], c['path']) for r in PR for c in (r.get('calls_for') or []) if c.get('present') is False]
    if ab:
        seat.append('THE FILES A PAPER CALLS FOR THAT ARE ABSENT (4)(b): %s.' % '; '.join('%s: %s' % x for x in ab))
    if CK['differs']:
        seat.append('THE GATED FILES THAT DIFFER FROM THEIR COPY OF RECORD (6)(a): %d.' % CK['differs'])
    if CK['absent']:
        seat.append('THE RELAY PATHS A PAPER CITES THAT ARE ABSENT AT THE RELAY`S REMOTE HEAD (6)(b): %s.' % ', '.join(CK['absent']))
    nl = [r['kernel'] for r in KR if (r.get('licence') or '').startswith('NO LICENCE')]
    if nl:
        seat.append('THE KERNELS WITH NO LICENCE FILE AT THE TAG (4)(a): %s.' % ', '.join(nl))
    ns = [r['kernel'] for r in KR if not (r.get('archive') or {}).get('same')]
    if ns:
        seat.append('THE KERNELS WHOSE ARCHIVE IS NOT THE SAME AT TWO MAKINGS OR NOT READ (4)(a): %s.' % ', '.join(ns))
    if CK['paper_hits'] or CK['file_hits'] or CK['kernel_hits']:
        seat.append('THE HITS OF (6)(c): papers %d, files called for %d, kernel trees %d, each by file, line and kind in data/b855_checks.txt.' % (
            CK['paper_hits'], CK['file_hits'], CK['kernel_hits']))
    for i, s in enumerate(seat, 1):
        out('  (S%d) THE SEAT`S: %s NO ANSWER.' % (i, s))
    out('### ### **(7) THE MATTERS: BLOCK [P]`S %d, EACH ANSWERED AHEAD, AS RECOMMENDED ; CONDITIONS READ %d, HOLDING %d, A FIGURE FOR THE AUTHOR`S READ %d ; THE SEAT`S %d, '
        'NO ANSWER ; PRINTED AND NOT PUT.**' % (len(Q), sum(1 for v in figs.values() if v[1] is not None), sum(1 for v in figs.values() if v[1] is True),
                                                sum(1 for v in figs.values() if v[1] is False), len(seat)))
    return len(Q), len(seat)


# ---------------------------------------------------------------- the routes
CONTROLS = (('the scan of (6)(c)', ctl_scan), ('the gated map', ctl_map), ('the kernels` archives', ctl_kernel), ('the papers', ctl_paper),
            ('the monograph`s readings', ctl_mono), ('the documentation`s words', ctl_docs), ('table D (the plan tool`s own)', PL.ctl_d),
            ('the forms of a host folder', ctl_forms))


def controls():
    os.makedirs(WORK, exist_ok=True)
    R = []
    for name, f in CONTROLS:
        try:
            ok, what = f()
        except Exception as e:
            ok, what = False, 'FAILED: %s' % type(e).__name__
        R.append(ok)
        out('  THE CONTROL OF %s: %s -- %s' % (name.upper(), what, 'AS WANTED' if ok else 'NOT AS WANTED'))
    out('### ### **THE RECORDS TOOL`S CONTROLS: %d OF %d AS WANTED.**' % (sum(R), len(R)))
    return all(R)


def guard(t, I, acct):
    bad = PL.leak(t, I) + (['account'] if re.search(r'(?<![\w\-])%s(?![\w\-])' % re.escape(acct), t, re.I) else [])
    if bad:
        sys.exit('### THE BANK CARRIES AN IDENTIFIER, A HOST FOLDER OR AN ADDRESS (%d kind(s)): NOTHING WRITTEN' % len(bad))


def write_new(path, t):
    with io.open(path, 'x', encoding='utf-8', newline='\n') as f:
        f.write(t)
    if io.open(path, encoding='utf-8', newline='').read() != t:
        sys.exit('### %s NOT READ BACK EQUAL' % os.path.basename(path))
    print('written data/%s, %d lines, sha256 %s ; read back EQUAL' % (os.path.basename(path), t.count(NL), sha(t.encode('utf-8'))[:16]))


def append(path, t, after):
    prior = io.open(path, encoding='utf-8', newline='').read()
    last = [l for l in prior.split(NL) if l.strip()][-1]
    if not last.startswith(after):
        sys.exit('### data/%s DOES NOT END AT %s: NOTHING APPENDED' % (os.path.basename(path), after))
    with io.open(path, 'a', encoding='utf-8', newline='\n') as f:
        f.write(NL + t)
    if io.open(path, encoding='utf-8', newline='').read() != prior + NL + t:
        sys.exit('### data/%s NOT READ BACK AS ITS PRIOR TEXT AND THE APPEND' % os.path.basename(path))
    print('appended to data/%s: %d lines beneath %d ; nothing above rewritten ; read back EQUAL' % (os.path.basename(path), t.count(NL), prior.count(NL)))


def jdump(o):
    return json.dumps(o, indent=1, ensure_ascii=False, sort_keys=True) + NL


def main(part, write_it):
    I = PL.idents()
    acct = Z.RU.account()
    if not I or not acct:
        sys.exit('### THE IDENTIFIERS NOT READ: NOTHING ASKED')
    out('#### THE CONTROLS, run before the part %s (tools/b855_records.py, %s)' % (part, utc()))
    ok = controls()
    if not ok:
        sys.exit('### A CONTROL NOT AS WANTED: THE PART %s NOT RUN ; NOTHING WRITTEN' % part)
    ctl_text = NL.join(OUT) + NL
    OUT.clear()
    if part == 'kernels':
        rows = part_kernels(I, acct)
        t = NL.join(OUT[:6] + ['## THE CONTROLS, run first'] + ctl_text.split(NL)[1:-1] + [''] + OUT[6:]) + NL
        j = jdump(dict(act=ACT, part='kernels', rows=rows))
        guard(t + j, I, acct)
        if write_it:
            write_new(REC, t)
            write_new(RJ % 'kernels', j)
    elif part == 'papers':
        rows = part_papers(I, acct)
        t = NL.join(['## THE CONTROLS, run before (4)(b)'] + ctl_text.split(NL)[1:-1] + [''] + OUT) + NL
        j = jdump(dict(act=ACT, part='papers', rows=rows))
        guard(t + j, I, acct)
        if write_it:
            append(REC, t, '### ### **(4)(a) THE KERNELS')
            write_new(RJ % 'papers', j)
    elif part == 'monograph':
        row, fl = part_monograph(I, acct)
        t = NL.join(['## THE CONTROLS, run before (4)(c)'] + ctl_text.split(NL)[1:-1] + [''] + OUT) + NL
        j = jdump(dict(act=ACT, part='monograph', row=row))
        guard(t + j + fl, I, acct)
        if write_it:
            write_new(FLIST, fl)
            append(REC, t, '### ### **(4)(b) THE PAPERS')
            write_new(RJ % 'monograph', j)
            allj = dict(act=ACT, composed_from=['data/b855_records_kernels.json', 'data/b855_records_papers.json', 'data/b855_records_monograph.json'],
                        kernels=json.load(io.open(RJ % 'kernels', encoding='utf-8'))['rows'],
                        papers=json.load(io.open(RJ % 'papers', encoding='utf-8'))['rows'], monograph=row)
            write_new(RALL, jdump(allj))
    elif part == 'relations':
        R = part_relations(I, acct)
        t = NL.join(OUT[:4] + ['## THE CONTROLS, run first'] + ctl_text.split(NL)[1:-1] + [''] + OUT[4:]) + NL
        j = jdump(R)
        guard(t + j, I, acct)
        if write_it:
            write_new(RELB, t)
            write_new(RELJ, j)
    elif part == 'checks':
        R = part_checks(I, acct)
        t = NL.join(OUT[:4] + ['## THE CONTROLS, run first'] + ctl_text.split(NL)[1:-1] + [''] + OUT[4:]) + NL
        j = jdump(R)
        guard(t + j, I, acct)
        if write_it:
            write_new(CHB, t)
            write_new(CHJ, j)
    elif part == 'matters':
        part_matters(I, acct)
        t = NL.join(['## THE CONTROLS, run before (7)'] + ctl_text.split(NL)[1:-1] + [''] + OUT) + NL
        guard(t, I, acct)
        if write_it:
            append(REC, t, '### ### **(4)(c) THE MONOGRAPH')
    if not write_it:
        print('### DRY: NOTHING WRITTEN')


if __name__ == '__main__':
    try:
        a = sys.argv[1:]
        if a == ['controls']:
            os.makedirs(WORK, exist_ok=True)
            sys.exit(0 if controls() else 1)
        elif a[:1] and a[0] in ('kernels', 'papers', 'monograph', 'relations', 'checks', 'matters') and a[1:] in ([], ['write']):
            main(a[0], a[1:] == ['write'])
        else:
            print(__doc__)
    except SystemExit:
        raise
    except Exception as e:
        print('FAILED:', type(e).__name__, str(e)[:120] if not PL.leak(str(e), PL.idents()) else '')
        sys.exit(1)
