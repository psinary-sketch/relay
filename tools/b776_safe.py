# -*- coding: utf-8 -*-
"""tools/b776_safe.py -- b776, (R386)(6)(c) AND b775's PART 2 (S)(4): A PAPER THAT PASSED THE GATE WITH THE AUTHOR'S WORD ENTERS THE GATED
REPOSITORY; THE TWO GENERATED FILES REBUILT WHOLE, COMMITTED, PUSHED BY THE GATED PUSH AND READ BACK AT THE REMOTE.

Written by the Write tool and committed before any run of it; every route refuses where this file differs from its blob at the relay's HEAD.
After tools/b775_safe.py, the route that made the repository: the account read from the relay's own remote at run time and written <account>;
the clone beside the relay, written by its name alone; no identifier of the author and no folder of the host typed into any string here.

  python -X utf8 -I -u tools/b776_safe.py selftest        the planted controls, nothing written
  python -X utf8 -I -u tools/b776_safe.py branch          the act's branch push-b776-safe made at the clone's HEAD, read equal to its remote's
                                                          main, and checked out (one git write)
  python -X utf8 -I -u tools/b776_safe.py stage <KEY>     the edition the gate read (data/b776_gate_<KEY>.txt, its path and digest), read at the
                                                          papers' HEAD equal to its working file, written into the clone under its own name;
                                                          MAP_OF_LEAN.md and MAP_BETWEEN_PAPERS.md rebuilt whole by the builders the clone
                                                          commits, each read equal to its blob at the relay's HEAD first; the identifier scan
                                                          over the three files; staged, the index read against them (one git write)
  python -X utf8 -I -u tools/b776_safe.py commit <KEY>    the clone's commit, its subject composed here and naming no act and no person, the
                                                          identity a noreply address (one git write)
  python -X utf8 -I -u tools/b776_safe.py readback <KEY>  after `bash tools/push_gated.sh ../Leveled-Foundations-Safe push-b776-safe`: the
                                                          remote's main read against the commit, each blob of its tree against its want and no
                                                          other, the repository read private; data/b776_safe.txt appended
A KEY enters only where the author's word for it stands in data/b776_author_words_preseal.txt (WORDS); each route records itself in
data/b776_safe.json. Nothing deposits; the repository stays private ((12)).

A Place to Stand, by amendment 2 to (R386) and the author's words on questions 5 and 6: its edition is read from the gate's second run,
data/b776_gate_APTS_2.txt (tools/b776_gate.py sfx); and the refusal of an edition carrying an identifier is lifted for its line :64 and the
account's kind alone (PLACED), the author's own placing of the address for this private repository. Any other kind, that kind at any other
line, or any other kind at :64 beside it, still refuses; each map is screened with no lift.
"""
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import time

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
S = os.path.join(T, 'standing')
for _p in (S, T):
    if _p not in sys.path:
        sys.path.insert(0, _p)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import act as A          # noqa: E402
import b776_gate as GT   # noqa: E402
import b776_worklist as K   # noqa: E402

ACT, NL = 'b776', '\n'
NAME = 'Leveled-Foundations-Safe'
CLONE = os.path.join(os.path.dirname(RELAY), NAME)
SHOWN = '../%s (beside the relay)' % NAME
BRANCH = 'push-%s-safe' % ACT
NOREPLY = '@users.noreply.github.com'
BANK, TXT = 'data/b776_safe.json', 'data/b776_safe.txt'
WORDS_BANK = 'data/b776_author_words_preseal.txt'
WORDS = {'CRIT': ('data/b776_put_3.json', '"Criterion" = "1. Enter. The criterion paper\'s v3.1 enters Leveled Foundations Safe as one file under its edition\'s name'),
         # ### the author's word on question 4 (data/b776_author_words_preseal.txt :30-:36, appended 17:24:40Z), set by the Edit tool before the route's run
         'CTRL': ('data/b776_put_4.json', '"Control" = "Enter (option 1), with three things banked beside the word.'),
         # ### the author's word on question 6 (data/b776_author_words_preseal.txt :54-:56, appended 18:55:27Z), set by the Edit tool before the route's run
         'APTS': ('data/b776_put_6.json', '"Book again" = "Enter, :64 as your placing"')}
# ### the author's word on question 5, its 6. (data/b776_author_words_preseal.txt :52): "On :64: when the book is put again, the address stands
# ### as my own placing, as option 1 words it, for this private repository"; and on question 6, "Enter, :64 as your placing". Option 1's words
# ### (data/b776_put_5.json): "The tool's refusal is lifted for that line and that kind alone, by a change committed before the stage with a
# ### planted control that still refuses any other identifier." The line and the kind, by the keys tool's identifier vector (tools/b776_keys.py
# ### ids(), its fifth, the account name), read by scratch stagepred776.py at the first composition (data/b776_events.txt (40)).
PLACED = {'APTS': (64, ['id4'])}
BUILDERS = (('tools/b775_safe_leanmap.py', 'build_lean_map.py'), ('tools/b775_safe_papermap.py', 'build_paper_map.py'))
MAPS = ('MAP_OF_LEAN.md', 'MAP_BETWEEN_PAPERS.md')
KERNELS = os.path.dirname(RELAY)   # ### the kernels' clones stand beside the relay, each by its name (tools/b775_gate.py ROOT)
PROFILE = re.compile(r'[A-Za-z]:[\\/]+Users[\\/]+[^\\/\s\'"]+', re.I)
EDITION_RX = re.compile(r'^### the edition: (\S+), (\d+) bytes, sha256 ([0-9a-f]{16}),')


class Refused(SystemExit):
    pass


def die(msg):
    raise Refused('### %s -- NOTHING FURTHER DONE' % msg)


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


def owner():
    rc, out, _e = git(RELAY, 'remote', 'get-url', 'origin')
    m = re.match(r'^(?:https://(?:[^@/]+@)?github\.com/|git@github\.com:)([A-Za-z0-9-]+)/[^/]+?/?$', out.strip()) if rc == 0 else None
    if not m:
        die('THE ACCOUNT NOT READ FROM THE RELAY`S REMOTE')
    return m.group(1)


def mask(s, o=None):
    s = PROFILE.sub('<profile>', s or '').replace(CLONE, SHOWN).replace(CLONE.replace('\\', '/'), SHOWN)
    s = s.replace(K.PP, '<papers>').replace(K.PP.replace('\\', '/'), '<papers>')
    return s.replace(o, '<account>') if o else s


def committed():
    here = open(os.path.abspath(__file__), 'rb').read().replace(b'\r', b'')
    b = A.blob('HEAD', 'tools/b776_safe.py')
    if b is None or b.replace(b'\r', b'') != here:
        die('tools/b776_safe.py DIFFERS FROM ITS BLOB AT THE RELAY`S HEAD, OR IS NOT COMMITTED')


def jl():
    p = os.path.join(RELAY, BANK)
    return json.load(io.open(p, encoding='utf-8')) if os.path.isfile(p) else dict(act=ACT, repository='<account>/%s' % NAME, entries={})


def put(R):
    R['at'] = utc()
    p = os.path.join(RELAY, BANK)
    with open(p + '.tmp', 'w', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(R, indent=1, ensure_ascii=False) + NL)
    os.replace(p + '.tmp', p)


def state():
    head = git(CLONE, 'symbolic-ref', '--short', 'HEAD')[1].strip()
    dirty = [x for x in git(CLONE, 'status', '--porcelain', '--untracked-files=all')[1].replace('\r', '').split(NL) if x]
    h = git(CLONE, 'rev-parse', 'HEAD')[1].strip()
    om = git(CLONE, 'rev-parse', 'refs/remotes/origin/main')[1].strip()
    crlf = git(CLONE, 'config', 'core.autocrlf')[1].strip()
    return head, dirty, h, om, crlf


def tree(commit):
    return sorted(x for x in git(CLONE, 'ls-tree', '-r', '--name-only', commit)[1].replace('\r', '').split(NL) if x)


def index_blobs():
    out = {}
    for l in git(CLONE, 'ls-files', '-s')[1].replace('\r', '').split(NL):
        m = re.match(r'^\d+ ([0-9a-f]{40}) \d\t(.+)$', l)
        if m:
            out[m.group(2)] = m.group(1)
    return out


def word_ok(key, text=None):
    if key not in WORDS:
        return False
    pb, needle = WORDS[key]
    text = io.open(os.path.join(RELAY, WORDS_BANK), encoding='utf-8').read() if text is None else text
    return os.path.isfile(os.path.join(RELAY, pb)) and text.count(needle) == 1


def ids_screen(key, text, placed=None):
    """the identifier kinds the text carries that the author has not placed, by name ([] where it may enter): with no placing for KEY,
    every kind the gate's scan reads; with one, every kind outside its line, and at its line any set of kinds but the placed one."""
    pl = PLACED.get(key) if placed is None else placed
    if not pl:
        return list(GT.ids_hit(text))
    n, kinds = pl
    L = text.split(NL)
    if len(L) < n:
        return ['NO LINE :%d' % n]
    rest = GT.ids_hit(NL.join(L[:n - 1] + [''] + L[n:]))
    at = sorted(set(GT.ids_hit(L[n - 1])))
    return ['%s outside :%d' % (k, n) for k in rest] + ([] if at == sorted(kinds) else ['at :%d the kinds %s, not %s' % (n, at, sorted(kinds))])


def gate_bank(key):
    """the gate's bank the edition is read from: the second run's for the book once amendment 2's bank stands (tools/b776_gate.py sfx)"""
    return 'data/b776_gate_%s%s.txt' % (key, GT.sfx(key)) if key in GT.ORDER else 'data/b776_gate_%s.txt' % key


def gate_edition(key):
    p = os.path.join(RELAY, *gate_bank(key).split('/'))
    if not os.path.isfile(p):
        die('THE GATE BANK OF %s NOT WRITTEN' % key)
    L = io.open(p, encoding='utf-8').read().split(NL)
    m = EDITION_RX.match(L[1]) if len(L) > 1 else None
    if not m:
        die('THE GATE BANK OF %s DOES NOT NAME ITS EDITION AT ITS LINE 2' % key)
    return m.group(1), int(m.group(2)), m.group(3)


def check_edition(blob, work, n, sha16):
    return blob is not None and blob == work and len(blob) == n and sha(blob).startswith(sha16)


def edition(key):
    path, n, sha16 = gate_edition(key)
    r = subprocess.run(['git', '-C', K.PP, 'show', 'HEAD:%s' % path], capture_output=True)
    blob = r.stdout if r.returncode == 0 else None
    work = open(os.path.join(K.PP, *path.split('/')), 'rb').read() if os.path.isfile(os.path.join(K.PP, *path.split('/'))) else None
    if not check_edition(blob, work, n, sha16):
        die('%s: THE BLOB AT THE PAPERS` HEAD, ITS WORKING FILE AND THE GATE BANK`S SIZE AND DIGEST DO NOT AGREE' % path)
    return path, blob


def subject(key, name):
    return ('Entered by the gate: %s (%s); MAP_OF_LEAN.md and MAP_BETWEEN_PAPERS.md rebuilt whole by the builders committed here'
            % (GT.TITLES[key], name))


def builders_equal(at='HEAD'):
    bad = []
    for src, nm in BUILDERS:
        here = open(os.path.join(CLONE, nm), 'rb').read() if os.path.isfile(os.path.join(CLONE, nm)) else None
        r0 = subprocess.run(['git', '-C', CLONE, 'show', '%s:%s' % (at, nm)], capture_output=True)
        if here is None or r0.returncode != 0 or here != r0.stdout or here != A.blob('HEAD', src):
            bad.append(nm)
    return bad


def branch(*a):
    committed()
    R = jl()
    if R.get('branch'):
        die('THE BANK RECORDS THE BRANCH ALREADY')
    head, dirty, h, om, crlf = state()
    if git(CLONE, 'rev-parse', '-q', '--verify', 'refs/heads/%s' % BRANCH)[0] == 0:
        die('%s STANDS IN THE CLONE ALREADY' % BRANCH)
    if dirty or h != om or len(h) != 40 or crlf != 'false':
        die('THE CLONE NOT CLEAN AT ITS REMOTE`S MAIN (changes %d ; HEAD %s ; origin/main %s ; core.autocrlf %s)' % (len(dirty), h[:8], om[:8], crlf))
    rc, out, err = git(CLONE, 'checkout', '-q', '-b', BRANCH)
    head2, dirty2, h2, _om2, _c2 = state()
    ok = rc == 0 and head2 == BRANCH and h2 == h and not dirty2
    R['branch'] = dict(at=utc(), rc=rc, made_from=head, at_commit=h, branch=head2, as_wanted=ok)
    put(R)
    print('  branch: exit %d ; %s made at %s from %s, checked out %s ; clean %s ; %s' % (rc, BRANCH, h[:8], head, head2, not dirty2,
                                                                                        'AS WANTED' if ok else '### NOT AS WANTED'))
    print('written', BANK)
    return 0 if ok else 1


def stage(key):
    committed()
    R = jl()
    if not (R.get('branch') or {}).get('as_wanted'):
        die('THE BRANCH NOT READ MADE BY THE branch ROUTE')
    if not word_ok(key):
        die('THE AUTHOR`S WORD FOR %s NOT READ IN %s' % (key, WORDS_BANK))
    if key in R['entries']:
        die('THE BANK RECORDS %s ALREADY' % key)
    head, dirty, h, om, crlf = state()
    if head != BRANCH or dirty or h != om or crlf != 'false':
        die('THE CLONE NOT ON %s CLEAN AT ITS REMOTE`S MAIN (HEAD %s ; changes %d ; at %s ; origin/main %s)' % (BRANCH, head, len(dirty), h[:8], om[:8]))
    bad = builders_equal('HEAD')
    if bad:
        die('THE BUILDER(S) %s IN THE CLONE NOT THEIR BLOBS AT THE CLONE`S HEAD AND AT THE RELAY`S HEAD' % ', '.join(bad))
    path, blob = edition(key)
    name = path.split('/')[-1]
    if not name.endswith('.md') or name in MAPS or name in ('GATE.md', 'README.md') or os.path.exists(os.path.join(CLONE, name)):
        die('%s STANDS IN THE CLONE ALREADY, OR IS NO PAPER`S NAME' % name)
    scr = ids_screen(key, blob.decode('utf-8'))
    if scr:
        die('THE EDITION CARRIES AN IDENTIFIER THE AUTHOR HAS NOT PLACED (%d: %s), NOT WRITTEN' % (len(scr), '; '.join(scr)))
    if key in PLACED:
        print('  the identifier the author placed (questions 5 and 6): %s :%d, the kind %s alone, no other kind in the edition'
              % (name, PLACED[key][0], ', '.join(PLACED[key][1])))
    with open(os.path.join(CLONE, name), 'xb') as f:
        f.write(blob)
    runs = []
    for src, nm in BUILDERS:
        cmd = [sys.executable, '-X', 'utf8', '-I', '-u', os.path.join(CLONE, nm), 'build', '--papers', CLONE] + (
            ['--kernels', KERNELS] if nm == 'build_lean_map.py' else [])
        r = subprocess.run(cmd, cwd=CLONE, capture_output=True)
        txt = mask((r.stdout + r.stderr).decode('utf-8', 'replace').replace('\r', ''))
        L = [l for l in txt.split(NL) if l]
        verdict = ([l for l in L if l.startswith('### ### ')] or ['(no verdict line)'])[-1]
        ok = r.returncode == 0 and verdict.endswith('WRITTEN.**') and 'NOT WRITTEN' not in verdict
        runs.append(dict(builder=nm, rc=r.returncode, verdict=verdict, lines=L[-12:], as_wanted=ok))
        print('  %s (the clone`s committed copy): exit %d ; %s' % (nm, r.returncode, verdict))
        for l in L[:-1]:
            print('    ' + l[:300])
    if not all(x['as_wanted'] for x in runs):
        die('A BUILDER DID NOT WRITE ITS MAP -- %s AND ANY MAP WRITTEN STAND IN THE CLONE, UNSTAGED' % name)
    names = sorted([name] + list(MAPS))
    files = dict((nm, open(os.path.join(CLONE, nm), 'rb').read()) for nm in names)
    hit = dict((nm, len(ids_screen(key, b.decode('utf-8')) if nm == name else GT.ids_hit(b.decode('utf-8')))) for nm, b in files.items())
    hit = dict((nm, v) for nm, v in hit.items() if v)
    if hit:
        die('A FILE CARRIES AN IDENTIFIER (%s) -- THE FILES STAND IN THE CLONE, UNSTAGED' % hit)
    head, dirty, h, om, crlf = state()
    changed = sorted(x[3:] for x in dirty)
    if changed != names:
        die('THE CLONE`S CHANGES ARE NOT THE ENTRY AND THE TWO MAPS (%s) -- NOTHING STAGED' % changed)
    rc, _o, _e = git(CLONE, 'add', '--', *names)
    ix = index_blobs()
    before = tree('HEAD')
    equal = sorted(ix) == sorted(set(before) | set(names)) and all(ix.get(nm) == gitblob(b) for nm, b in files.items())
    R['entries'][key] = dict(stage=dict(at=utc(), rc=rc, edition=path, name=name, from_head=h, staged_equal=equal, builders=runs,
                                        placed=(dict(line=PLACED[key][0], kinds=PLACED[key][1]) if key in PLACED else None), gate_bank=gate_bank(key),
                                        items=[dict(name=nm, bytes=len(b), sha256=sha(b), blob=gitblob(b)) for nm, b in sorted(files.items())]))
    put(R)
    for nm, b in sorted(files.items()):
        print('  %-36s %7d bytes ; sha256 %s ; in the index %s' % (nm, len(b), sha(b)[:16], ix.get(nm) == gitblob(b)))
    print('  add exit %d ; the index %d names (the tree at %s and the three), equal %s' % (rc, len(ix), h[:8], equal))
    print('written', BANK)
    return 0 if rc == 0 and equal else 1


def commit(key):
    committed()
    R = jl()
    e = (R.get('entries') or {}).get(key) or {}
    s = e.get('stage') or {}
    if not s.get('staged_equal'):
        die('THE ENTRY OF %s NOT READ STAGED BY THE stage ROUTE' % key)
    if e.get('commit'):
        die('THE ENTRY OF %s IS COMMITTED ALREADY' % key)
    head, _dirty, h, _om, _c = state()
    if head != BRANCH or h != s['from_head']:
        die('THE CLONE NOT ON %s AT THE STAGE`S HEAD %s' % (BRANCH, s['from_head'][:8]))
    ix = index_blobs()
    if any(ix.get(it['name']) != it['blob'] for it in s['items']) or sorted(ix) != sorted(set(tree('HEAD')) | set(it['name'] for it in s['items'])):
        die('THE INDEX IS NOT THE STAGE, BY NAME OR BY BLOB')
    if not git(CLONE, 'config', 'user.email')[1].strip().endswith(NOREPLY):
        die('THE COMMIT IDENTITY IS NOT A NOREPLY ADDRESS')
    subj = subject(key, s['name'])
    rc, _o, _e = git(CLONE, 'commit', '-q', '-m', subj)
    sha1 = git(CLONE, 'rev-parse', 'HEAD')[1].strip()
    back = git(CLONE, 'log', '-1', '--format=%s')[1].strip()
    head2 = git(CLONE, 'symbolic-ref', '--short', 'HEAD')[1].strip()
    parent = git(CLONE, 'rev-parse', 'HEAD~1')[1].strip()
    e['commit'] = dict(at=utc(), rc=rc, sha=sha1, parent=parent, subject=back, subject_equal=(back == subj), noreply=True, branch=head2)
    put(R)
    print('  commit %s on %s, its parent %s ; exit %d ; the identity a noreply address' % (sha1[:8], head2, parent[:8], rc))
    print('  subject   : %s' % back)
    print('  read back : %s' % ('EQUAL' if back == subj else '### NOT EQUAL'))
    print('written', BANK)
    return 0 if rc == 0 and back == subj and head2 == BRANCH and parent == s['from_head'] else 1


def readback(key):
    committed()
    o = owner()
    R = jl()
    e = (R.get('entries') or {}).get(key) or {}
    c, s = e.get('commit') or {}, e.get('stage') or {}
    if not c.get('sha') or e.get('readback'):
        die('NO COMMIT OF %s IN THE BANK, OR ITS READ-BACK MADE ALREADY' % key)
    rc, out, _e = git(CLONE, 'ls-remote', 'origin', 'refs/heads/main')
    remote = (out.split() or [''])[0]
    rcv, ov, _ev = run(['gh', 'repo', 'view', '%s/%s' % (o, NAME), '--json', 'name,visibility,isPrivate'])
    v = json.loads(ov) if rcv == 0 and ov.strip() else {}
    blobs = []
    for it in s['items']:
        r = subprocess.run(['git', '-C', CLONE, 'show', '%s:%s' % (c['sha'], it['name'])], capture_output=True)
        b = r.stdout if r.returncode == 0 else None
        blobs.append((it['name'], 'MISSING' if b is None else ('EQUAL' if sha(b) == it['sha256'] and len(b) == it['bytes'] else 'DIFFERS')))
    names = tree(c['sha'])
    want = sorted(set(tree(c['parent'])) | set(it['name'] for it in s['items']))
    extra = sorted(set(names) - set(want))
    inside = [x for x in names if x.endswith('.md') and x not in MAPS and x not in ('GATE.md', 'README.md')]
    ok = remote == c['sha'] and v.get('isPrivate') is True and all(st == 'EQUAL' for _n, st in blobs) and names == want and not extra
    e['readback'] = dict(at=utc(), remote_main=remote, equal=(remote == c['sha']), visibility=v.get('visibility'), private=v.get('isPrivate'),
                         tree=names, blobs=dict(blobs), extra=extra, papers_inside=inside, as_wanted=ok)
    put(R)
    L = ['', '## %s, %s, ENTERED BY (R386)(6)(c), by tools/b776_safe.py (%s)' % (key, GT.TITLES[key], utc()),
         '### THE EDITION: %s, entered as %s ; the gate`s bank %s and the author`s word (%s)%s' % (
             s['edition'], s['name'], s.get('gate_bank') or gate_bank(key), WORDS[key][0],
             (' ; the identifier the author placed: :%d, the kind %s alone' % (s['placed']['line'], ', '.join(s['placed']['kinds'])))
             if s.get('placed') else ''),
         '### THE FILES: ' + ' ; '.join('%s, %d bytes, sha256 %s' % (it['name'], it['bytes'], it['sha256'][:16]) for it in s['items']),
         '### THE BUILDERS, the clone`s committed copies: ' + ' ; '.join('%s exit %d, %s' % (x['builder'], x['rc'], x['verdict'].strip('#* '))
                                                                      for x in s['builders']),
         '### THE COMMIT: %s on %s, its parent %s ; its subject read back %s: %s' % (c['sha'][:8], c['branch'], c['parent'][:8],
                                                                                   'EQUAL' if c.get('subject_equal') else '### NOT EQUAL', c['subject']),
         '### THE READ-BACK: the remote`s main %s, equal to the commit %s ; its tree %d files, each entered blob %s, EXTRA %s ; private %s ; '
         'the papers inside: %s' % (remote[:8], remote == c['sha'], len(names), dict(blobs), extra or 'none', v.get('isPrivate'), ', '.join(inside)),
         '### ### **%s %s.**' % (key, 'ENTERED, THE MAPS REBUILT WHOLE, THE REMOTE`S MAIN READ BACK EQUAL, THE REPOSITORY PRIVATE' if ok else '### NOT AS WANTED')]
    p = os.path.join(RELAY, TXT)
    new = not os.path.isfile(p)
    with open(p, 'a', encoding='utf-8', newline='\n') as f:
        if new:
            f.write('b776 -- (R386)(6)(c): THE PAPERS ENTERED IN THE GATED REPOSITORY <account>/%s, EACH APPENDED BY tools/b776_safe.py readback%s' % (NAME, NL))
        f.write(NL.join(L) + NL)
    for l in L[2:]:
        print(l)
    print('appended', TXT, '; written', BANK)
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

    case('(1) each subject names its paper and its file, and no act and no person', lambda: all(
        GT.TITLES[k] in subject(k, 'X.md') and 'X.md' in subject(k, 'X.md') and not re.search(r'\bb\d{3}\b', subject(k, 'X.md')) for k in GT.ORDER))
    case('(2) the mask: a profile path, the clone`s place in both slashes, the papers` place and a planted account each written by its role',
         lambda: mask('C:/Users/SomeOne/x %s %s %s github.com/plantedacct/y' % (CLONE, CLONE.replace('\\', '/'), K.PP), 'plantedacct')
         == '<profile>/x %s %s <papers> github.com/<account>/y' % (SHOWN, SHOWN))
    case('(3) the clone stands beside the relay under the repository`s name, no folder typed in this file; the branch push-* (Rule 4.10)',
         lambda: os.path.dirname(CLONE) == os.path.dirname(RELAY) and os.path.basename(CLONE) == NAME and BRANCH.startswith('push-'))
    case('(4) the author`s word for CRIT read once in the words bank, its question banked', lambda: word_ok('CRIT'))
    case('(5) PLANTED: CTRL`s and APTS`s words read once each; a words bank without the needle refused, for each of the three; no word for a key '
         'not in WORDS', lambda: word_ok('CTRL') and word_ok('APTS') and not word_ok('CRIT', text='"Criterion" = "2. Withhold."')
         and not word_ok('CTRL', text='"Control" = "Withhold"') and not word_ok('APTS', text='"Book again" = "Withhold"') and not word_ok('NONE'))
    path, n, s16 = gate_edition('CRIT')
    ed = edition('CRIT')[1]
    case('(6) CRIT`s edition read from its gate bank`s line 2, at the papers` HEAD, equal to its working file, its size and digest the gate`s',
         lambda: path == 'day1/ONE_PAGE_PROOF_v3_1.md' and len(ed) == n and sha(ed).startswith(s16))
    case('(7) PLANTED: the edition with one byte changed refused, by its digest', lambda: not check_edition(ed[:-1] + b'X', ed[:-1] + b'X', n, s16))
    case('(8) PLANTED: a working file unlike its blob refused', lambda: not check_edition(ed, ed + b'\n', n, s16))
    case('(9) the identifier scan reads a planted needle and the edition clean', lambda: not GT.ids_hit(ed.decode('utf-8'))
         and GT.G.needles_in('by Planted Author Name', dict(name='Planted Author Name')) == ['name'])
    case('(10) the two builders in the clone are their blobs at the clone`s HEAD and at the relay`s HEAD', lambda: builders_equal('HEAD') == [])
    case('(11) the blob id computed here equal to git`s own for a committed file', lambda: gitblob(
        open(os.path.join(CLONE, 'GATE.md'), 'rb').read()) == git(CLONE, 'rev-parse', 'HEAD:GATE.md')[1].strip())
    case('(12) PLANTED: a gate bank with no edition line refused', lambda: refused(lambda: gate_edition('NONE'), 'NOT WRITTEN'))
    # ### A Place to Stand, by amendment 2 and the author's words on questions 5 and 6
    ab = edition('APTS')[1]
    at = ab.decode('utf-8')
    AL = at.split(NL)
    I = GT.KT.ids()
    acct = I[int(PLACED['APTS'][1][0][2:])]
    other = [x for i, x in enumerate(I) if x and 'id%d' % i not in PLACED['APTS'][1]][0]

    def plant(n, s):
        M = list(AL)
        M[n - 1] = M[n - 1] + ' ' + s
        return NL.join(M)
    case('(13) APTS`s edition read from the gate`s second run (data/b776_gate_APTS_2.txt) at the papers` HEAD: 274613 bytes, sha256 7f6773f395fdf2c4, '
         'amendment 2`s ; CRIT`s and CTRL`s banks their first', lambda: gate_bank('APTS') == 'data/b776_gate_APTS_2.txt' and len(ab) == 274613
         and sha(ab).startswith('7f6773f395fdf2c4') and gate_bank('CRIT') == 'data/b776_gate_CRIT.txt' and gate_bank('CTRL') == 'data/b776_gate_CTRL.txt')
    case('(14) the placing: the book carries the account`s kind at :64 alone, which the unlifted scan refuses and the screen with the placing passes',
         lambda: sorted(set(GT.ids_hit(at))) == PLACED['APTS'][1] and sorted(set(GT.ids_hit(AL[63]))) == PLACED['APTS'][1]
         and ids_screen('APTS', at) == [] and ids_screen('APTS', at, placed=False) != [])
    case('(15) PLANTED: the account`s kind at another line, another kind at :64 beside it, another kind at another line, and :64 emptied, each '
         'refused ; the placing the book`s alone, CRIT and CTRL screened with no lift',
         lambda: ids_screen('APTS', plant(100, acct)) != [] and ids_screen('APTS', plant(64, other)) != [] and ids_screen('APTS', plant(100, other)) != []
         and ids_screen('APTS', NL.join(AL[:63] + [''] + AL[64:])) != [] and sorted(PLACED) == ['APTS']
         and ids_screen('CRIT', 'x %s y' % acct) != [] and ids_screen('CTRL', 'x %s y' % acct) != [])
    n_ok = sum(1 for _c, ok in cases if ok)
    print('### ### **THE ENTRY TOOL`S CONTROLS: %d OF %d AS WANTED.**' % (n_ok, len(cases)))
    return 0 if n_ok == len(cases) else 1


ROUTES = dict(selftest=selftest, branch=branch, stage=stage, commit=commit, readback=readback)


def main(argv):
    if not argv or argv[0] not in ROUTES or (argv[0] in ('stage', 'commit', 'readback')) != (len(argv) == 2) or (len(argv) == 2 and argv[1] not in GT.ORDER):
        sys.exit(__doc__)
    return ROUTES[argv[0]](*argv[1:]) or 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
