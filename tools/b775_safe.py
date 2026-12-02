# -*- coding: utf-8 -*-
"""tools/b775_safe.py -- b775, (R385)(5) and part 2's (S)(1), (S)(2) and (S)(7): THE GATED REPOSITORY OF KEYSTONES, ITS CREATION.

Written by the Write tool and committed before any run of it (N2); every route refuses where this file differs from its blob at the relay's
HEAD. After tools/project_set.py, b765's builder of a private repository, the precedent part 2 names (data/b775_clauses.txt :5-:6): the
account is read from the relay's own remote at run time and written <account>; the clone stands beside the relay, outside every
repository, and is written by its name alone; no identifier of the author and no folder of the host is typed into any string here.

  python -X utf8 -I -u tools/b775_safe.py selftest   the planted controls, nothing remote and nothing in the clone, each naming what it plants
  python -X utf8 -I -u tools/b775_safe.py create     the repository made private under the account where it is absent, read back private
  python -X utf8 -I -u tools/b775_safe.py clone      the empty repository cloned beside the relay, its HEAD the act's branch push-b775-safe
                                                     unborn, its core.autocrlf false, no file (one git write)
  python -X utf8 -I -u tools/b775_safe.py seed       (S)(2): GATE.md, the page stating the gate, the text of (S)(3) as ruled read from part
                                                     2's blob by its size, its digest and its two anchors, and the two builders of (S)(4)
                                                     byte for byte from their blobs at the relay's HEAD, each under the name its own head
                                                     gives it; written into the clone, read back, staged, the index read against them (one
                                                     git write); nothing else
  python -X utf8 -I -u tools/b775_safe.py commit     the clone's first commit, its subject composed here, the identity a noreply address
                                                     (one git write)
  python -X utf8 -I -u tools/b775_safe.py controls   each builder's controls run from the clone's committed copy, the copy read equal to its
                                                     blob at the commit and at the relay's HEAD first, the clone read clean after
  python -X utf8 -I -u tools/b775_safe.py readback   after `bash tools/push_gated.sh ../Leveled-Foundations-Safe push-b775-safe`: the
                                                     remote's main read against the commit, each blob of its tree against its want and no
                                                     other, the repository read private; data/b775_safe.txt rendered
Each route records itself in data/b775_safe.json. Nothing deposits; the repository stays private until the author's word ((S)(7)).
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
S = os.path.join(T, 'standing')
for _p in (S, T):
    if _p not in sys.path:
        sys.path.insert(0, _p)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import act as A   # noqa: E402

ACT, NL = 'b775', '\n'
NAME = 'Leveled-Foundations-Safe'
CLONE = os.path.join(os.path.dirname(RELAY), NAME)
SHOWN = '../%s (beside the relay)' % NAME
BRANCH = 'push-%s-safe' % ACT
NOREPLY = '@users.noreply.github.com'
BANK, TXT = 'data/b775_safe.json', 'data/b775_safe.txt'
CLAUSES, CLAUSES_SIZE, CLAUSES_SHA16 = 'data/b775_clauses.txt', 21010, '802aa2224ace59b4'
GATE_OPEN, GATE_NEXT = '(S)(3) THE GATE. ', '(S)(4) THE TWO GENERATED FILES'
AMENDED = 'A result cited through a refereed paper that states it passes, the reference saying so and naming the paper read'
BUILDERS = (('tools/b775_safe_leanmap.py', 'build_lean_map.py'), ('tools/b775_safe_papermap.py', 'build_paper_map.py'))
KERNELS = os.path.dirname(RELAY)   # ### the kernels' clones stand beside the relay, each by its name (tools/b775_gate.py ROOT)
PROFILE = re.compile(r'[A-Za-z]:[\\/]+Users[\\/]+[^\\/\s\'"]+', re.I)
SUBJECT = ('Leveled Foundations Safe created: the gate as ruled (GATE.md) and the two builders of the generated files (build_lean_map.py, '
           'build_paper_map.py), each committed before its run; no paper inside yet')


class Refused(SystemExit):
    pass


def die(msg):
    raise Refused('### %s' % msg)


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def sha(b):
    return hashlib.sha256(b).hexdigest()


def gitblob(b):
    return hashlib.sha1(b'blob %d\0' % len(b) + b).hexdigest()


def run(cmd, cwd=None):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True)
    return r.returncode, r.stdout.decode('utf-8', 'replace'), r.stderr.decode('utf-8', 'replace')


def git(repo, *a):
    return run(['git', '-C', repo] + list(a))


def parse_owner(url):
    m = re.match(r'^(?:https://(?:[^@/]+@)?github\.com/|git@github\.com:)([A-Za-z0-9-]+)/[^/]+?/?$', (url or '').strip())
    return m.group(1) if m else None


def owner():
    rc, out, _e = git(RELAY, 'remote', 'get-url', 'origin')
    o = parse_owner(out) if rc == 0 else None
    if not o:
        die('THE ACCOUNT NOT READ FROM THE RELAY`S REMOTE -- NOTHING DONE')
    return o


def mask(s, o=None):
    s = PROFILE.sub('<profile>', s or '').replace(CLONE, SHOWN).replace(CLONE.replace('\\', '/'), SHOWN)
    return s.replace(o, '<account>') if o else s


def committed():
    here = open(os.path.abspath(__file__), 'rb').read().replace(b'\r', b'')
    b = A.blob('HEAD', 'tools/b775_safe.py')
    if b is None or b.replace(b'\r', b'') != here:
        die('tools/b775_safe.py DIFFERS FROM ITS BLOB AT THE RELAY`S HEAD, OR IS NOT COMMITTED -- NOTHING RUN')


def jl():
    p = os.path.join(RELAY, BANK)
    return json.load(open(p, encoding='utf-8')) if os.path.isfile(p) else dict(act=ACT, repository='<account>/%s' % NAME, clone=None)


def put(R):
    R['at'] = utc()
    p = os.path.join(RELAY, BANK)
    with open(p + '.tmp', 'w', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(R, indent=1, ensure_ascii=False) + NL)
    os.replace(p + '.tmp', p)


def in_repository(p):
    rc, out, _e = git(p, 'rev-parse', '--is-inside-work-tree')
    return rc == 0 and out.strip() == 'true'


def clone_state(clone=CLONE):
    head = git(clone, 'symbolic-ref', '--short', 'HEAD')[1].strip()
    crlf = git(clone, 'config', 'core.autocrlf')[1].strip()
    dirty = [x for x in git(clone, 'status', '--porcelain')[1].replace('\r', '').split(NL) if x]
    files = sorted(set(os.listdir(clone)) - {'.git'}) if os.path.isdir(clone) else None
    return head, crlf, dirty, files


# ================================================================================ WHAT THE REPOSITORY HOLDS AT ITS CREATION
def read_part2(blob=None):
    """part 2 read from its blob at the relay's HEAD by its size and the opening of its sha256."""
    b = blob if blob is not None else A.blob('HEAD', CLAUSES)
    if b is None or len(b) != CLAUSES_SIZE or sha(b)[:16] != CLAUSES_SHA16:
        die('PART 2 NOT READ BY ITS SIZE AND DIGEST (%s, %s) -- NOTHING WRITTEN' % (None if b is None else len(b), None if b is None else sha(b)[:16]))
    return b.decode('utf-8')


def gate_text(blob=None, text=None):
    """(S)(3) as ruled: the lines of part 2 from its opening anchor to the line before (S)(4), trailing blank lines dropped."""
    L = (text if text is not None else read_part2(blob)).split(NL)
    i = [n for n, l in enumerate(L) if l.startswith(GATE_OPEN)]
    j = [n for n, l in enumerate(L) if l.startswith(GATE_NEXT)]
    if len(i) != 1 or len(j) != 1 or not i[0] < j[0]:
        die('PART 2: (S)(3) OR (S)(4) NOT FOUND ONCE, IN ORDER -- NOTHING WRITTEN')
    G = L[i[0]:j[0]]
    while G and not G[-1].strip():
        G.pop()
    if AMENDED not in ' '.join(' '.join(G).split()):
        die('PART 2: (S)(3)(c) AS AMENDED NOT READ -- NOTHING WRITTEN')
    return G, i[0] + 1, i[0] + len(G)


def page(blob=None):
    G, a, b = gate_text(blob)
    text = NL.join(['# Leveled Foundations Safe', '', '## The gate', '', '```text'] + G + ['```']) + NL
    return text.encode('utf-8'), a, b


def wants(blobs=None):
    """[(name in the repository, bytes, the source)]: the gate's page and the two builders, each builder by the name its head gives it."""
    pg, a, b = page((blobs or {}).get(CLAUSES))
    out = [('GATE.md', pg, '%s :%d-:%d, (S)(3) as ruled' % (CLAUSES, a, b))]
    for src, nm in BUILDERS:
        bb = (blobs or {}).get(src) if blobs else A.blob('HEAD', src)
        if bb is None or b'\r' in bb:
            die('THE BUILDER %s NOT READ AT THE RELAY`S HEAD, OR CARRYING A CARRIAGE RETURN -- NOTHING WRITTEN' % src)
        if not bb.split(b'\n', 2)[1].startswith(('"""%s -- ' % nm).encode('utf-8')):
            die('THE BUILDER %s DOES NOT NAME ITSELF %s AT ITS HEAD -- NOTHING WRITTEN' % (src, nm))
        out.append((nm, bb, '%s at the relay`s HEAD' % src))
    return out


def index_blobs(clone=CLONE):
    """{name: blob id} of the clone's index."""
    out = {}
    for x in git(clone, 'ls-files', '-s')[1].replace('\r', '').split(NL):
        m = re.match(r'^\d+ ([0-9a-f]{40}) \d+\t(.+)$', x)
        if m:
            out[m.group(2)] = m.group(1)
    return out


# ================================================================================ THE ROUTES
def create(*a):
    committed()
    o = owner()
    full = '%s/%s' % (o, NAME)
    R = jl()
    if R.get('create'):
        die('THE BANK RECORDS A CREATION ALREADY -- NOT CREATED')
    rc, out, err = run(['gh', 'repo', 'view', full, '--json', 'name,visibility'])
    if rc == 0:
        R['create'] = dict(at=utc(), absent_before=False, view=mask(out, o).strip(), as_wanted=False)
        put(R)
        die('THE REPOSITORY STANDS ALREADY -- NOT CREATED: %s' % mask(out, o).strip())
    absent = mask(err, o).strip()
    rc2, out2, err2 = run(['gh', 'repo', 'create', full, '--private'])
    rc3, out3, _e3 = run(['gh', 'repo', 'view', full, '--json', 'name,visibility,isPrivate'])
    v = json.loads(out3) if rc3 == 0 and out3.strip() else {}
    ok = rc2 == 0 and v.get('isPrivate') is True and v.get('name') == NAME
    R['create'] = dict(at=utc(), absent_before=True, absent_read=absent[:200], create_rc=rc2, create_print=mask(out2 + err2, o).strip()[:300],
                       view=v, view_rc=rc3, as_wanted=ok)
    put(R)
    print('  read before: absent (%s)' % absent[:160])
    print('  create: exit %d ; %s' % (rc2, mask(out2 + err2, o).strip()[:200]))
    print('  read back: %s ; %s' % (v, 'PRIVATE AS WANTED' if ok else '### NOT AS WANTED'))
    print('written', BANK)
    return 0 if ok else 1


def clone(*a):
    committed()
    o = owner()
    R = jl()
    if not (R.get('create') or {}).get('as_wanted'):
        die('THE REPOSITORY NOT READ CREATED AND PRIVATE BY THE create ROUTE -- NOT CLONED')
    if os.path.exists(CLONE):
        die('%s STANDS ALREADY -- NOT CLONED' % SHOWN)
    if in_repository(os.path.dirname(CLONE)):
        die('THE FOLDER BESIDE THE RELAY LIES INSIDE A REPOSITORY -- NOT CLONED')
    url = 'https://github.com/%s/%s.git' % (o, NAME)
    rc, out, err = run(['git', 'clone', url, CLONE])
    rc2 = rc4 = None
    if rc == 0:
        rc2 = git(CLONE, 'symbolic-ref', 'HEAD', 'refs/heads/%s' % BRANCH)[0]
        rc4 = git(CLONE, 'config', 'core.autocrlf', 'false')[0]
    head, crlf, dirty, files = clone_state() if rc == 0 else ('', '', [], None)
    unborn = git(CLONE, 'rev-parse', '--verify', '--quiet', 'HEAD')[0] != 0 if rc == 0 else None
    ok = rc == 0 and rc2 == 0 and rc4 == 0 and head == BRANCH and unborn is True and crlf == 'false' and files == [] and not dirty
    R['clone'] = dict(at=utc(), place=SHOWN, remote=mask(url, o), clone_rc=rc, clone_print=mask(out + err, o).strip()[:300], head=head,
                      unborn=unborn, autocrlf=crlf, files=files, as_wanted=ok)
    put(R)
    print('  clone: exit %s ; %s' % (rc, mask(out + err, o).strip()[:200]))
    print('  %s: HEAD %s ; unborn %s ; core.autocrlf %s ; files beside .git %s ; %s' % (SHOWN, head, unborn, crlf, files,
                                                                                         'AS WANTED' if ok else '### NOT AS WANTED'))
    print('written', BANK)
    return 0 if ok else 1


def seed(*a):
    committed()
    R = jl()
    if not (R.get('clone') or {}).get('as_wanted'):
        die('THE CLONE NOT READ MADE BY THE clone ROUTE -- NOTHING WRITTEN')
    if R.get('seed'):
        die('THE BANK RECORDS THE SEED ALREADY -- NOTHING WRITTEN')
    head, crlf, dirty, files = clone_state()
    if head != BRANCH or crlf != 'false' or dirty or files:
        die('THE CLONE IS NOT AS THE clone ROUTE LEFT IT (HEAD %s, core.autocrlf %s, changes %d, files %s) -- NOTHING WRITTEN' % (
            head, crlf, len(dirty), files))
    W = wants()
    for nm, b, _src in W:
        with open(os.path.join(CLONE, nm), 'xb') as f:
            f.write(b)
    back = dict((nm, open(os.path.join(CLONE, nm), 'rb').read() == b) for nm, b, _s in W)
    files2 = sorted(set(os.listdir(CLONE)) - {'.git'})
    names = sorted(nm for nm, _b, _s in W)
    if not all(back.values()) or files2 != names:
        die('THE FILES AS WRITTEN ARE NOT THE WANTS (read back %s ; files %s) -- NOTHING STAGED; the files stand in the clone, unstaged' % (back, files2))
    rc, out, err = git(CLONE, 'add', '--', *names)
    ix = index_blobs()
    equal = sorted(ix) == names and all(ix.get(nm) == gitblob(b) for nm, b, _s in W)
    R['seed'] = dict(at=utc(), rc=rc, staged_equal=equal, items=[dict(name=nm, bytes=len(b), sha256=sha(b), blob=gitblob(b), source=src)
                                                                 for nm, b, src in W])
    put(R)
    for nm, b, src in W:
        print('  %-18s %6d bytes ; sha256 %s ; from %s ; read back %s ; in the index %s' % (nm, len(b), sha(b)[:16], src, back[nm],
                                                                                             ix.get(nm) == gitblob(b)))
    print('  add exit %d ; the index %d names, equal to the wants %s' % (rc, len(ix), equal))
    print('written', BANK)
    return 0 if rc == 0 and equal else 1


def commit(*a):
    committed()
    R = jl()
    s = R.get('seed') or {}
    if not s.get('staged_equal'):
        die('THE SEED IS NOT READ STAGED BY THE seed ROUTE -- NOT COMMITTED')
    if R.get('commit'):
        die('THE CLONE`S COMMIT IS MADE ALREADY (the bank`s commit) -- NOT COMMITTED')
    ix = index_blobs()
    if sorted(ix) != sorted(it['name'] for it in s['items']) or any(ix.get(it['name']) != it['blob'] for it in s['items']):
        die('THE INDEX IS NOT THE SEED, BY NAME OR BY BLOB -- NOT COMMITTED')
    em = git(CLONE, 'config', 'user.email')[1].strip()
    if not em.endswith(NOREPLY):
        die('THE COMMIT IDENTITY IS NOT A NOREPLY ADDRESS -- NOT COMMITTED')
    rc, out, err = git(CLONE, 'commit', '-q', '-m', SUBJECT)
    sha1 = git(CLONE, 'rev-parse', 'HEAD')[1].strip()
    subj = git(CLONE, 'log', '-1', '--format=%s')[1].strip()
    head = git(CLONE, 'symbolic-ref', '--short', 'HEAD')[1].strip()
    R['commit'] = dict(at=utc(), rc=rc, sha=sha1, subject=subj, subject_equal=(subj == SUBJECT), noreply=True, branch=head)
    put(R)
    print('  commit %s on %s ; exit %d ; the identity a noreply address' % (sha1[:8], head, rc))
    print('  subject   : %s' % subj)
    print('  read back : %s' % ('EQUAL' if subj == SUBJECT else '### NOT EQUAL'))
    print('written', BANK)
    return 0 if rc == 0 and subj == SUBJECT and head == BRANCH else 1


def controls(*a):
    committed()
    R = jl()
    c = R.get('commit') or {}
    if not c.get('sha'):
        die('NO COMMIT IN THE BANK -- NOTHING RUN')
    runs = []
    for src, nm in BUILDERS:
        here = open(os.path.join(CLONE, nm), 'rb').read()
        r0 = subprocess.run(['git', '-C', CLONE, 'show', '%s:%s' % (c['sha'], nm)], capture_output=True)
        if r0.returncode != 0 or here != r0.stdout or here != A.blob('HEAD', src):
            die('%s IN THE CLONE IS NOT ITS BLOB AT THE COMMIT AND AT THE RELAY`S HEAD -- NOTHING RUN' % nm)
        cmd = [sys.executable, '-X', 'utf8', '-I', '-u', os.path.join(CLONE, nm), 'controls'] + (
            ['--kernels', KERNELS] if nm == 'build_lean_map.py' else [])
        r = subprocess.run(cmd, cwd=CLONE, capture_output=True)
        txt = mask((r.stdout + r.stderr).decode('utf-8', 'replace').replace('\r', ''))
        L = [l for l in txt.split(NL) if l]
        verdict = ([l for l in L if l.startswith('### ### ')] or ['(no verdict line)'])[-1]
        bad = [l for l in L if 'NOT AS WANTED' in l and not l.startswith('### ### ')]
        m = re.search(r'(\d+) OF (\d+) AS WANTED\.\*\*$', verdict)
        ok = r.returncode == 0 and bool(m) and m.group(1) == m.group(2) and 'NOT AS WANTED' not in verdict and not bad
        runs.append(dict(builder=nm, run_from='%s/%s at %s' % (NAME, nm, c['sha'][:8]), rc=r.returncode, verdict=verdict, not_as_wanted=bad,
                         lines=len(L), as_wanted=ok))
        print('  %s (the clone`s copy at %s): exit %d ; %s' % (nm, c['sha'][:8], r.returncode, verdict))
        for l in bad:
            print('    ' + l[:300])
    head, crlf, dirty, files = clone_state()
    clean = not dirty and files == sorted(it['name'] for it in R['seed']['items'])
    R['controls'] = dict(at=utc(), runs=runs, clone_clean_after=clean, as_wanted=all(x['as_wanted'] for x in runs) and clean)
    put(R)
    print('  the clone after the runs: changes %d ; files %s ; %s' % (len(dirty), files, 'CLEAN' if clean else '### NOT CLEAN'))
    print('### ### **THE BUILDERS` CONTROLS FROM THE GATED REPOSITORY`S COMMIT: %s.**' % (
        ' ; '.join('%s %s' % (x['builder'], x['verdict'].strip('#* ').rstrip('.*')) for x in runs) + (' ; CLEAN' if clean else ' ; ### NOT CLEAN')))
    print('written', BANK)
    return 0 if R['controls']['as_wanted'] else 1


def readback(*a):
    committed()
    o = owner()
    R = jl()
    c = R.get('commit') or {}
    s = R.get('seed') or {}
    if not c.get('sha') or not (R.get('controls') or {}).get('as_wanted'):
        die('NO COMMIT IN THE BANK, OR ITS CONTROLS NOT READ AS WANTED -- NOTHING READ')
    rc, out, _e = git(CLONE, 'ls-remote', 'origin', 'refs/heads/main')
    remote = (out.split() or [''])[0]
    rcv, ov, _ev = run(['gh', 'repo', 'view', '%s/%s' % (o, NAME), '--json', 'name,visibility,isPrivate'])
    v = json.loads(ov) if rcv == 0 and ov.strip() else {}
    blobs = []
    for it in s['items']:
        r = subprocess.run(['git', '-C', CLONE, 'show', '%s:%s' % (c['sha'], it['name'])], capture_output=True)
        b = r.stdout if r.returncode == 0 else None
        blobs.append((it['name'], 'MISSING' if b is None else ('EQUAL' if sha(b) == it['sha256'] and len(b) == it['bytes'] else 'DIFFERS')))
    names = sorted(x for x in git(CLONE, 'ls-tree', '-r', '--name-only', c['sha'])[1].replace('\r', '').split(NL) if x)
    extra = sorted(set(names) - set(it['name'] for it in s['items']))
    ok = remote == c['sha'] and v.get('isPrivate') is True and all(st == 'EQUAL' for _n, st in blobs) and not extra
    R['readback'] = dict(at=utc(), remote_main=remote, equal=(remote == c['sha']), visibility=v.get('visibility'), private=v.get('isPrivate'),
                         tree_files=len(names), blobs=dict(blobs), extra=extra, as_wanted=ok)
    put(R)
    cr = R['create']
    L = ['%s -- (R385)(5) AND PART 2`S (S)(2): THE GATED REPOSITORY OF KEYSTONES CREATED, by tools/b775_safe.py, each route`s record in %s (%s)' % (
        ACT, BANK, utc()), '',
         '### THE REPOSITORY: <account>/%s, %s, read by the host`s tool ; absent before its creation %s ; created %s' % (
             NAME, v.get('visibility'), cr.get('absent_before'), cr.get('at')),
         '### ITS CLONE: %s, outside every repository of the record ; its branch %s ; core.autocrlf false' % (SHOWN, BRANCH),
         '### WHAT IT HOLDS, (S)(2): ' + ' ; '.join('%s, %d bytes, sha256 %s, from %s' % (it['name'], it['bytes'], it['sha256'][:16], it['source'])
                                                   for it in s['items']),
         '### THE COMMIT: %s, its subject read back %s: %s' % (c['sha'][:8], 'EQUAL' if c.get('subject_equal') else '### NOT EQUAL', c['subject']),
         '### THE BUILDERS` CONTROLS, run from the commit before the push: ' + ' ; '.join(
             '%s exit %d, %s' % (x['builder'], x['rc'], x['verdict'].strip('#* ')) for x in R['controls']['runs']),
         '### THE READ-BACK: the remote`s main %s, equal to the commit %s ; its tree %d files, each blob %s, EXTRA %s ; private %s' % (
             remote[:8], remote == c['sha'], len(names), dict(blobs), extra or 'none', v.get('isPrivate')),
         '### ### **THE GATED REPOSITORY %s.**' % ('CREATED, PRIVATE, ITS HEAD READ BACK FROM THE REMOTE, AS WANTED' if ok else '### NOT AS WANTED')]
    p = os.path.join(RELAY, TXT)
    with open(p + '.tmp', 'w', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(L) + NL)
    os.replace(p + '.tmp', p)
    for l in L[2:]:
        print(l)
    print('written', TXT, 'and', BANK)
    return 0 if ok else 1


# ================================================================================ THE PLANTED CONTROLS
def selftest(*a):
    committed()
    cases = []

    def case(name, f):
        try:
            ok = bool(f())
        except SystemExit:
            ok = False
        cases.append((name, ok))
        print('  %-150s %s' % (name[:150], 'AS WANTED' if ok else 'NOT AS WANTED'))

    def refused(f, why):
        try:
            f()
        except Refused as e:
            return why in str(e)
        return False

    cb = A.blob('HEAD', CLAUSES)
    G, ga, gb = gate_text()
    pg, _a, _b = page()
    case('(1) (S)(3) read from part 2`s blob by its size and digest: its lines :23 to :41, from "(S)(3) THE GATE." to (f)`s closing line, '
         '(c) as amended in it', lambda: (ga, gb) == (23, 41) and G[0].startswith(GATE_OPEN) and len(G) == 19
         and G[-1].strip() == "hold, and the paper's next step is the navigator's." and AMENDED in ' '.join(' '.join(G).split()))
    case('(2) the page: the title, the heading, the ruled lines fenced whole and unchanged, no other line',
         lambda: pg.decode('utf-8').split(NL)[:5] == ['# Leveled Foundations Safe', '', '## The gate', '', '```text']
         and pg.decode('utf-8').split(NL)[5:5 + len(G)] == G and pg.decode('utf-8').split(NL)[5 + len(G):] == ['```', ''])
    case('(3) PLANTED: part 2 with one byte changed refused, by its digest', lambda: refused(
        lambda: read_part2(cb[:-2] + b'X' + cb[-1:]), 'NOT READ BY ITS SIZE AND DIGEST'))
    t2 = cb.decode('utf-8')
    case('(4) PLANTED: part 2`s text without (S)(4)`s anchor refused, by the anchor', lambda: refused(
        lambda: gate_text(text=t2.replace(GATE_NEXT, '(S)(4) THE TWO GENERATE_ FILES')), 'NOT FOUND ONCE'))
    case('(4b) PLANTED: part 2`s text without (c) as amended refused, by the amendment', lambda: refused(
        lambda: gate_text(text=t2.replace('states it passes', 'states it fails')), 'AS AMENDED NOT READ'))
    W = wants()
    case('(5) the wants: GATE.md and the two builders, each builder byte for byte its blob at the relay`s HEAD and naming itself at its head',
         lambda: [w[0] for w in W] == ['GATE.md', 'build_lean_map.py', 'build_paper_map.py']
         and all(W[k + 1][1] == A.blob('HEAD', BUILDERS[k][0]) for k in (0, 1)))
    lm = A.blob('HEAD', BUILDERS[0][0])
    case('(6) PLANTED: a builder whose head names it otherwise refused, by its name',
         lambda: refused(lambda: wants({CLAUSES: cb, BUILDERS[0][0]: lm.replace(b'build_lean_map.py --', b'build_lean_mop.py --', 1),
                                        BUILDERS[1][0]: A.blob('HEAD', BUILDERS[1][0])}), 'DOES NOT NAME ITSELF'))
    tmp = tempfile.mkdtemp(prefix='b775safe_')
    try:
        fp = os.path.join(tmp, 'x.md')
        with open(fp, 'wb') as f:
            f.write(pg)
        ho = run(['git', 'hash-object', fp])[1].strip()
    finally:
        if os.path.dirname(tmp) == tempfile.gettempdir() and os.path.basename(tmp).startswith('b775safe_'):
            for x in os.listdir(tmp):
                os.remove(os.path.join(tmp, x))
            os.rmdir(tmp)
    case('(7) the blob id computed here equal to git`s own hash-object of the page', lambda: ho == gitblob(pg))
    case('(8) the mask: a profile path, the clone`s place in both slashes and a planted account each written by its role',
         lambda: mask('C:/Users/SomeOne/x %s %s github.com/plantedacct/y' % (CLONE, CLONE.replace('\\', '/')), 'plantedacct')
         == '<profile>/x %s %s github.com/<account>/y' % (SHOWN, SHOWN))
    case('(9) the clone stands beside the relay under the repository`s name, no folder typed in this file',
         lambda: os.path.dirname(CLONE) == os.path.dirname(RELAY) and os.path.basename(CLONE) == NAME)
    case('(10) the subject names no act and no person, and the act`s branch is push-* (push_gated.sh`s Rule 4.10)',
         lambda: not re.search(r'\bb\d{3}\b', SUBJECT) and BRANCH.startswith('push-'))
    n = sum(1 for _c, ok in cases if ok)
    print('### ### **THE SAFE TOOL`S CONTROLS: %d OF %d AS WANTED.**' % (n, len(cases)))
    return 0 if n == len(cases) else 1


ROUTES = dict(selftest=selftest, create=create, clone=clone, seed=seed, commit=commit, controls=controls, readback=readback)


def main(argv):
    if len(argv) != 1 or argv[0] not in ROUTES:
        sys.exit(__doc__)
    return ROUTES[argv[0]]() or 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
