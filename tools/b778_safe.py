# -*- coding: utf-8 -*-
"""tools/b778_safe.py -- b778, (R388)(6)(b), (c) AND (d) AND b775's PART 2 (S)(4): AN EDITION THAT PASSED THE GATE, CLEAN ON THE AUTHOR'S
WORD OF 2026-12-03 16:48 OR WITH THE AUTHOR'S WORD ON ITS ITEMS, TAKES THE PLACE OF ITS PAPER'S EARLIER EDITION IN THE GATED REPOSITORY:
THE EARLIER FILE LEAVES THE TREE IN THE SAME COMMIT, BY REMOVAL THERE AND WITH NO HISTORY REWRITTEN; THE TWO GENERATED FILES REBUILT WHOLE,
COMMITTED, PUSHED BY THE GATED PUSH AND READ BACK AT THE REMOTE, THE TREE THEN HOLDING SIX PAPERS.

Carried from tools/b777_safe.py under this act's name, written by the Write tool and committed before any run of it; every route refuses
where this file differs from its blob at the relay's HEAD. What b778 adds, by (R388)(6)(d): the earlier edition (tools/b778_gate.py EARLIER)
must stand in the clone's tree at HEAD, its working file equal to its blob, and is removed from the working tree before the builders run, so
the maps are rebuilt over the papers the commit will hold; the one add stages the new file, the removal and the two maps; the changed set,
the index, the commit's check and the read-back's tree each want the parent's tree less the earlier file and with the new one. The account
read from the relay's own remote at run time and written <account>; the clone beside the relay, written by its name alone; no identifier of
the author and no folder of the host typed into any string here. No paper of this act carries a placing, and every identifier kind the gate's
scan reads refuses the stage.

  python -X utf8 -I -u tools/b778_safe.py selftest        the planted controls, nothing written
  python -X utf8 -I -u tools/b778_safe.py branch          the act's branch push-b778-safe made at the clone's HEAD, read equal to its remote's
                                                          main, and checked out (one git write)
  python -X utf8 -I -u tools/b778_safe.py stage <KEY>     the edition the gate read (data/b778_gate_<KEY>.txt, its path and digest), read at the
                                                          papers' HEAD equal to its working file, written into the clone under its own name;
                                                          the earlier edition removed from the clone's working tree, its working file read
                                                          equal to its blob first; MAP_OF_LEAN.md and MAP_BETWEEN_PAPERS.md rebuilt whole by
                                                          the builders the clone commits, each read equal to its blob at the relay's HEAD
                                                          first; the identifier scan over the three files; staged, the index read against
                                                          them and the removal (one git write)
  python -X utf8 -I -u tools/b778_safe.py commit <KEY>    the clone's commit, its subject composed here and naming no act and no person, the
                                                          identity a noreply address (one git write)
  python -X utf8 -I -u tools/b778_safe.py readback <KEY>  after `bash tools/push_gated.sh ../Leveled-Foundations-Safe push-b778-safe`: the
                                                          remote's main read against the commit, each blob of its tree against its want and no
                                                          other, the earlier edition absent, the repository read private; data/b778_safe.txt
                                                          appended
  python -X utf8 -I -u tools/b778_safe.py restore <KEY>   after a stage refused past its writes (b778 defect (l)): the new file removed at its
                                                          verified path and the earlier file and the moved maps checked out from HEAD, the
                                                          clone read clean (one git write); the bank holding no entry for KEY
A KEY enters only where the author's word for it stands once in its words bank (WORDS: the answer to a question banked by the composer,
(6)(c), in data/b778_author_words_preseal.txt; or the word of 16:48 for a clean gate, (6)(b), standing for this act in the same bank, with the
seat's read of the gate naming it clean); each route records itself in data/b778_safe.json. Nothing deposits; the repository stays private ((13)).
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
import b778_gate as GT   # noqa: E402
import b778_worklist as K   # noqa: E402

ACT, NL = 'b778', '\n'
NAME = 'Leveled-Foundations-Safe'
CLONE = os.path.join(os.path.dirname(RELAY), NAME)
SHOWN = '../%s (beside the relay)' % NAME
BRANCH = 'push-%s-safe' % ACT
NOREPLY = '@users.noreply.github.com'
BANK, TXT = 'data/b778_safe.json', 'data/b778_safe.txt'
PRESEAL = 'data/b778_author_words_preseal.txt'
# ### each key's word: (the words bank, the bank that carries it -- the composer's question or the seat's read of a clean gate --, the needle,
# ### the clause). A key enters only where its needle stands once in its words bank and the carrying bank stands. A key is set here by the
# ### Edit tool when its word is banked, and this file committed again before the route's run.
WORDS = {
    # ### the author's word on question 1 (data/b778_author_words_preseal.txt :8-:10, appended 17:37:35Z), the answer at transcript :4107
    'PATHS': (PRESEAL, 'data/b778_put_1.json', '"Paths" = "Enter, items carried (Recommended)"', '(6)(c)'),
    # ### the author's word on question 2 (data/b778_author_words_preseal.txt :12-:14, appended 18:05:04Z), the answer at transcript :4904; the author's
    # ### later word, typed in place of the option (the same bank :16-:17), enters it too and names the fact items' wording, given in full beside it
    # ### (the same bank :19-:24); the needle reads the first
    'RES': (PRESEAL, 'data/b778_put_2.json', '"Residue" = "Enter, items carried (Recommended)"', '(6)(c)'),
    # ### the clean gate's word (R388)(6)(b): the author's word of 3 December 16:48, standing for this act by the word beginning it (PRESEAL :6),
    # ### carried by the seat's read of the gate, whose verdict reads the gate clean (CLEAN_VERDICT, once); no question put
    'SURR': (PRESEAL, 'data/b778_gate_read_SURR.txt', 'My word of 3 December 16:48 for a clean gate stands for this act', '(6)(b)'),
}
CLEAN_WORD = 'My word of 3 December 16:48 for a clean gate stands for this act'   # ### the author's word beginning b778 (PRESEAL :6), for (6)(b)
CLEAN_VERDICT = 'So the gate is clean by (6)(b)'   # ### the verdict a clean gate's carrier, the seat's read, holds once
PLACED = {}
EARLIER = GT.EARLIER     # ### (R388)(6)(d): each paper's earlier edition inside the gated repository, by its file name
BUILDERS = (('tools/b775_safe_leanmap.py', 'build_lean_map.py'), ('tools/b775_safe_papermap.py', 'build_paper_map.py'))
MAPS = ('MAP_OF_LEAN.md', 'MAP_BETWEEN_PAPERS.md')
NOT_PAPERS = MAPS + ('GATE.md', 'README.md')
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
    b = A.blob('HEAD', 'tools/b778_safe.py')
    if b is None or b.replace(b'\r', b'') != here:
        die('tools/b778_safe.py DIFFERS FROM ITS BLOB AT THE RELAY`S HEAD, OR IS NOT COMMITTED')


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


def papers_of(names):
    return [x for x in names if x.endswith('.md') and x not in NOT_PAPERS]


# ### (R388)(6)(d), pure: the changed set a replacement wants, and the tree it wants
def changed_want(name, earlier):
    return sorted([name, earlier] + list(MAPS))


def tree_want(parent_tree, earlier, item_names):
    return sorted((set(parent_tree) - {earlier}) | set(item_names))


def changed_ok(changed, name, earlier):
    """(R388)(6)(d), pure: the clone's changes hold the new file and the earlier file's removal, and beside them each map its rebuild moved and no
    other name; a map rebuilt whole to the bytes of its blob is rebuilt and not changed (b778 defect (l): the Residue's maps, 18:10Z)"""
    c = set(changed)
    return len(c) == len(changed) and {name, earlier} <= c and c <= {name, earlier} | set(MAPS)


def restore_set_ok(dirty, name, earlier):
    """b778 defect (l), pure: the clone's porcelain lines are a refused stage's alone: the new file untracked, the earlier file removed and
    unstaged, and the maps the rebuild moved modified and unstaged, nothing in the index"""
    moved = [x[3:] for x in dirty if x[:3] == ' M ']
    return set(moved) <= set(MAPS) and sorted(dirty) == sorted(['?? ' + name, ' D ' + earlier] + [' M ' + m for m in moved])


def word_ok(key, text=None, carrier_text=None):
    """True where KEY's needle stands once in its words bank (or in TEXT, a planted bank) and the bank that carries the word stands; for a clean
    gate's word (clause (6)(b)) the carrier, the seat's read of the gate (or CARRIER_TEXT, a planted one), holds CLEAN_VERDICT once"""
    if key not in WORDS:
        return False
    wb, carrier, needle, cl = WORDS[key]
    text = io.open(os.path.join(RELAY, *wb.split('/')), encoding='utf-8').read() if text is None else text
    cp = os.path.join(RELAY, *carrier.split('/'))
    if not (os.path.isfile(cp) and text.count(needle) == 1):
        return False
    if cl == '(6)(b)':
        ct = io.open(cp, encoding='utf-8').read() if carrier_text is None else carrier_text
        return ct.count(CLEAN_VERDICT) == 1
    return True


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
    return 'data/b778_gate_%s.txt' % key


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


def earlier_state(key, at='HEAD'):
    """(the earlier file's name, its blob id at AT or None, its working file's blob id or None)"""
    nm = EARLIER[key]
    rc, out, _e = git(CLONE, 'rev-parse', '-q', '--verify', '%s:%s' % (at, nm))
    p = os.path.join(CLONE, nm)
    return nm, (out.strip() if rc == 0 and out.strip() else None), (gitblob(open(p, 'rb').read()) if os.path.isfile(p) else None)


def subject(key, name, earlier):
    return ('Entered by the gate: %s (%s), in place of %s, removed; MAP_OF_LEAN.md and MAP_BETWEEN_PAPERS.md rebuilt whole by the builders '
            'committed here' % (GT.TITLES[key], name, earlier))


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
        die('THE AUTHOR`S WORD FOR %s NOT READ ONCE IN ITS WORDS BANK' % key)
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
    if not name.endswith('.md') or name in NOT_PAPERS or os.path.exists(os.path.join(CLONE, name)):
        die('%s STANDS IN THE CLONE ALREADY, OR IS NO PAPER`S NAME' % name)
    earlier, eblob, ework = earlier_state(key, 'HEAD')
    if earlier == name or earlier in NOT_PAPERS or earlier not in tree('HEAD') or eblob is None or ework != eblob:
        die('THE EARLIER EDITION %s NOT IN THE CLONE`S TREE AT HEAD WITH ITS WORKING FILE EQUAL TO ITS BLOB (blob %s ; working %s)' % (
            earlier, (eblob or 'none')[:8], (ework or 'none')[:8]))
    before = tree('HEAD')
    scr = ids_screen(key, blob.decode('utf-8'))
    if scr:
        die('THE EDITION CARRIES AN IDENTIFIER THE AUTHOR HAS NOT PLACED (%d: %s), NOT WRITTEN' % (len(scr), '; '.join(scr)))
    eb = open(os.path.join(CLONE, earlier), 'rb').read()
    with open(os.path.join(CLONE, name), 'xb') as f:
        f.write(blob)
    os.remove(os.path.join(CLONE, earlier))   # ### (R388)(6)(d): the earlier file leaves the tree, removed here and staged by the one add
    print('  %s written ; %s removed from the working tree (%d bytes, sha256 %s, its blob %s at %s)' % (
        name, earlier, len(eb), sha(eb)[:16], eblob[:8], h[:8]))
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
        die('A BUILDER DID NOT WRITE ITS MAP -- %s, THE REMOVAL OF %s AND ANY MAP WRITTEN STAND IN THE CLONE, UNSTAGED' % (name, earlier))
    names = sorted([name] + list(MAPS))
    files = dict((nm, open(os.path.join(CLONE, nm), 'rb').read()) for nm in names)
    hit = dict((nm, len(ids_screen(key, b.decode('utf-8')) if nm == name else GT.ids_hit(b.decode('utf-8')))) for nm, b in files.items())
    hit = dict((nm, v) for nm, v in hit.items() if v)
    if hit:
        die('A FILE CARRIES AN IDENTIFIER (%s) -- THE FILES AND THE REMOVAL STAND IN THE CLONE, UNSTAGED' % hit)
    head, dirty, h, om, crlf = state()
    changed = sorted(x[3:] for x in dirty)
    if not changed_ok(changed, name, earlier):
        die('THE CLONE`S CHANGES ARE NOT THE NEW FILE, THE EARLIER FILE`S REMOVAL AND THE MAPS THE REBUILD MOVED (%s) -- NOTHING STAGED' % changed)
    unmoved = [m for m in MAPS if m not in changed]
    print('  the maps the rebuild moved: %s ; rebuilt whole to the bytes of their blobs at %s: %s' % (
        ', '.join(m for m in MAPS if m in changed) or 'none', h[:8], ', '.join(unmoved) or 'none'))
    rc, _o, _e = git(CLONE, 'add', '--', *(names + [earlier]))
    ix = index_blobs()
    want = tree_want(before, earlier, names)
    equal = sorted(ix) == want and earlier not in ix and all(ix.get(nm) == gitblob(b) for nm, b in files.items())
    papers = papers_of(sorted(ix))
    R['entries'][key] = dict(stage=dict(at=utc(), rc=rc, edition=path, name=name, from_head=h, staged_equal=equal, builders=runs,
                                        removed=dict(name=earlier, bytes=len(eb), sha256=sha(eb), blob=eblob),
                                        word=dict(bank=WORDS[key][0], carrier=WORDS[key][1], clause=WORDS[key][3]), gate_bank=gate_bank(key),
                                        papers_in_index=papers, maps_rebuilt_to_their_blobs=unmoved,
                                        items=[dict(name=nm, bytes=len(b), sha256=sha(b), blob=gitblob(b)) for nm, b in sorted(files.items())]))
    put(R)
    for nm, b in sorted(files.items()):
        print('  %-44s %7d bytes ; sha256 %s ; in the index %s' % (nm, len(b), sha(b)[:16], ix.get(nm) == gitblob(b)))
    print('  %-44s removed ; in the index %s' % (earlier, earlier in ix))
    print('  add exit %d ; the index %d names (the tree at %s less %s, with the three), equal %s ; papers in the index %d: %s' % (
        rc, len(ix), h[:8], earlier, equal, len(papers), ', '.join(papers)))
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
    earlier = s['removed']['name']
    if any(ix.get(it['name']) != it['blob'] for it in s['items']) or earlier in ix or \
            sorted(ix) != tree_want(tree('HEAD'), earlier, [it['name'] for it in s['items']]):
        die('THE INDEX IS NOT THE STAGE, BY NAME, BY BLOB OR BY THE REMOVAL')
    if not git(CLONE, 'config', 'user.email')[1].strip().endswith(NOREPLY):
        die('THE COMMIT IDENTITY IS NOT A NOREPLY ADDRESS')
    subj = subject(key, s['name'], earlier)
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
    earlier = s['removed']['name']
    names = tree(c['sha'])
    want = tree_want(tree(c['parent']), earlier, [it['name'] for it in s['items']])
    extra = sorted(set(names) - set(want))
    inside = papers_of(names)
    gone = earlier not in names and earlier in tree(c['parent'])
    ok = remote == c['sha'] and v.get('isPrivate') is True and all(st == 'EQUAL' for _n, st in blobs) and names == want and not extra and gone \
        and len(inside) == 6
    e['readback'] = dict(at=utc(), remote_main=remote, equal=(remote == c['sha']), visibility=v.get('visibility'), private=v.get('isPrivate'),
                         tree=names, blobs=dict(blobs), extra=extra, removed=earlier, removed_absent=gone, papers_inside=inside, as_wanted=ok)
    put(R)
    w = s.get('word') or dict(bank=WORDS[key][0], carrier=WORDS[key][1], clause=WORDS[key][3])
    L = ['', '## %s, %s, ENTERED BY (R388)%s IN PLACE OF ITS EARLIER EDITION ((6)(d)), by tools/b778_safe.py (%s)' % (key, GT.TITLES[key], w['clause'], utc()),
         '### THE EDITION: %s, entered as %s ; the gate`s bank %s and the author`s word (%s, carried by %s)' % (
             s['edition'], s['name'], s.get('gate_bank') or gate_bank(key), w['bank'], w['carrier']),
         '### THE EARLIER EDITION REMOVED IN THE SAME COMMIT: %s, %d bytes, sha256 %s, its blob %s at the parent ; absent from the commit`s tree %s' % (
             earlier, s['removed']['bytes'], s['removed']['sha256'][:16], s['removed']['blob'][:8], gone),
         '### THE FILES: ' + ' ; '.join('%s, %d bytes, sha256 %s' % (it['name'], it['bytes'], it['sha256'][:16]) for it in s['items']),
         '### THE BUILDERS, the clone`s committed copies: ' + ' ; '.join('%s exit %d, %s' % (x['builder'], x['rc'], x['verdict'].strip('#* '))
                                                                      for x in s['builders']),
         '### THE COMMIT: %s on %s, its parent %s ; its subject read back %s: %s' % (c['sha'][:8], c['branch'], c['parent'][:8],
                                                                                   'EQUAL' if c.get('subject_equal') else '### NOT EQUAL', c['subject']),
         '### THE READ-BACK: the remote`s main %s, equal to the commit %s ; its tree %d files, each entered blob %s, EXTRA %s ; private %s ; '
         'the papers inside %d: %s' % (remote[:8], remote == c['sha'], len(names), dict(blobs), extra or 'none', v.get('isPrivate'), len(inside),
                                       ', '.join(inside)),
         '### ### **%s %s.**' % (key, 'ENTERED IN PLACE OF ITS EARLIER EDITION, THE MAPS REBUILT WHOLE, THE REMOTE`S MAIN READ BACK EQUAL, SIX PAPERS '
                                       'INSIDE, THE REPOSITORY PRIVATE' if ok else '### NOT AS WANTED')]
    p = os.path.join(RELAY, TXT)
    new = not os.path.isfile(p)
    with open(p, 'a', encoding='utf-8', newline='\n') as f:
        if new:
            f.write('b778 -- (R388)(6): THE EDITIONS ENTERED IN THE GATED REPOSITORY <account>/%s, EACH IN PLACE OF ITS EARLIER EDITION, EACH APPENDED BY '
                    'tools/b778_safe.py readback%s' % (NAME, NL))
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

    case('(1) each subject names its paper, its file and the earlier file removed, and no act and no person', lambda: all(
        GT.TITLES[k] in subject(k, 'X.md', 'Y.md') and 'X.md' in subject(k, 'X.md', 'Y.md') and 'in place of Y.md, removed' in subject(k, 'X.md', 'Y.md')
        and not re.search(r'\bb\d{3}\b', subject(k, 'X.md', 'Y.md')) for k in GT.ORDER))
    case('(2) the mask: a profile path, the clone`s place in both slashes, the papers` place and a planted account each written by its role',
         lambda: mask('C:/Users/SomeOne/x %s %s %s github.com/plantedacct/y' % (CLONE, CLONE.replace('\\', '/'), K.PP), 'plantedacct')
         == '<profile>/x %s %s <papers> github.com/<account>/y' % (SHOWN, SHOWN))
    case('(3) the clone stands beside the relay under the repository`s name, no folder typed in this file; the branch push-* (Rule 4.10)',
         lambda: os.path.dirname(CLONE) == os.path.dirname(RELAY) and os.path.basename(CLONE) == NAME and BRANCH.startswith('push-'))
    case('(4) the author`s word for PATHS read once in the pre-seal words bank, its question banked by the composer, the clause (6)(c)',
         lambda: word_ok('PATHS') and WORDS['PATHS'][3] == '(6)(c)' and WORDS['PATHS'][0] == PRESEAL and WORDS['PATHS'][1] == 'data/b778_put_1.json')
    case('(5) PLANTED: a words bank without the needle refused, and one holding it twice; a key with no word (NONE) refused; the words` keys '
         'the gate`s order from its head, each read once, its clause (6)(b) or (6)(c); each word with the Withhold answer refused',
         lambda: not word_ok('PATHS', text='"Paths" = "Withhold"')
         and not word_ok('PATHS', text=WORDS['PATHS'][2] + NL + WORDS['PATHS'][2]) and not word_ok('NONE')
         and [k for k in GT.ORDER if k in WORDS] == list(GT.ORDER[:len(WORDS)]) and set(WORDS) <= set(GT.ORDER)
         and all(word_ok(k) and WORDS[k][3] in ('(6)(b)', '(6)(c)') for k in WORDS)
         and all(not word_ok(k, text=WORDS[k][2].split(' = ')[0] + ' = "Withhold"') for k in WORDS if WORDS[k][3] == '(6)(c)')
         # ### a clean gate's word has no answer to withhold: its plant is a carrier whose verdict does not read the gate clean
         and all(not word_ok(k, carrier_text='So the gate is not clean') for k in WORDS if WORDS[k][3] == '(6)(b)'))
    path, n, s16 = gate_edition('PATHS')
    ed = edition('PATHS')[1]
    case('(6) PATHS`s edition read from its gate bank`s line 2, at the papers` HEAD, equal to its working file, its size and digest the gate`s '
         'and part 2`s (70715 bytes, 61ced7ca7851b752)', lambda: path == 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_3.md' and len(ed) == n == 70715
         and sha(ed).startswith(s16) and s16 == '61ced7ca7851b752')
    case('(7) PLANTED: the edition with one byte changed refused, by its digest', lambda: not check_edition(ed[:-1] + b'X', ed[:-1] + b'X', n, s16))
    case('(8) PLANTED: a working file unlike its blob refused', lambda: not check_edition(ed, ed + b'\n', n, s16))
    case('(9) the identifier scan reads a planted needle and the edition clean', lambda: not GT.ids_hit(ed.decode('utf-8'))
         and GT.G.needles_in('by Planted Author Name', dict(name='Planted Author Name')) == ['name'])
    case('(10) the two builders in the clone are their blobs at the clone`s HEAD and at the relay`s HEAD', lambda: builders_equal('HEAD') == [])
    case('(11) the blob id computed here equal to git`s own for a committed file', lambda: gitblob(
        open(os.path.join(CLONE, 'GATE.md'), 'rb').read()) == git(CLONE, 'rev-parse', 'HEAD:GATE.md')[1].strip())
    case('(12) PLANTED: a gate bank not written refused', lambda: refused(lambda: gate_edition('NONE'), 'NOT WRITTEN'))
    I = GT.KT.ids()
    acct = [x for x in I if x][0] if any(I) else None
    case('(13) no placing in this act: PLACED empty, and each identifier the keys tool reads, planted in a line, refused for every paper',
         lambda: PLACED == {} and acct is not None and all(ids_screen(k, 'x %s y' % x) != [] for k in GT.ORDER for x in I if x))
    case('(14) the word of 16:48 for a clean gate stands once in data/b778_author_words_preseal.txt, the author`s word beginning the act, for (6)(b)',
         lambda: io.open(os.path.join(RELAY, *PRESEAL.split('/')), encoding='utf-8').read().count(CLEAN_WORD) == 1)
    R = jl()
    done = [k for k in GT.ORDER if ((R.get('entries') or {}).get(k) or {}).get('readback')]

    def placed_right():
        t = tree('HEAD')
        for k in GT.ORDER:
            new = GT.EDITIONS[k].split('/')[-1]
            nm, eb, ew = earlier_state(k, 'HEAD')
            if k in done and not (new in t and nm not in t):
                return False
            if k not in done and not (nm in t and eb is not None and ew == eb and new not in t and not os.path.exists(os.path.join(CLONE, new))):
                return False
        return True
    case('(15) (R388)(6)(d): each paper not yet entered has its earlier edition in the clone`s tree at HEAD, its working file equal to its blob, '
         'and its new name in neither; each entered has its new file and not its earlier (entered: %s)' % (', '.join(done) or 'none'), placed_right)
    case('(16) (R388)(6)(d) PLANTED: the changed set wanted is the new file, the earlier file and the two maps; a set missing the removal, and one '
         'with the earlier file kept beside the new, not equal to it', lambda: changed_want('N.md', 'E.md') == sorted(['N.md', 'E.md'] + list(MAPS))
         and sorted(['N.md'] + list(MAPS)) != changed_want('N.md', 'E.md') and sorted(['N.md', 'E.md', 'Z.md'] + list(MAPS)) != changed_want('N.md', 'E.md'))
    case('(17) (R388)(6)(d) PLANTED: the tree wanted is the parent`s less the earlier file with the new; a tree still holding the earlier file '
         'refused; six papers from a parent of six', lambda: tree_want(['GATE.md', 'E.md', 'P.md'] + list(MAPS), 'E.md', ['N.md'] + list(MAPS))
         == sorted(['GATE.md', 'P.md', 'N.md'] + list(MAPS))
         and sorted(['GATE.md', 'E.md', 'P.md', 'N.md'] + list(MAPS)) != tree_want(['GATE.md', 'E.md', 'P.md'] + list(MAPS), 'E.md', ['N.md'] + list(MAPS))
         # ### b778 defect (k): the live arm read EARLIER['PATHS'], which left HEAD's tree when Paths entered (28f0f4f3); it reads each paper not yet entered
         and len(papers_of(tree('HEAD'))) == 6
         and all(len(papers_of(tree_want(tree('HEAD'), EARLIER[k], ['X.md'] + list(MAPS)))) == 6 for k in GT.ORDER if k not in done))
    M0, M1 = list(MAPS)[0], list(MAPS)[1]
    case('(18) b778 defect (l) PLANTED: the changes a stage takes are the new file and the removal with the maps the rebuild moved, both, one or '
         'none; a set missing the removal, missing the new file, or with another name refused; a refused stage`s lines read for restore, and lines '
         'with a name staged, another file modified, or the removal missing refused',
         lambda: changed_ok(['N.md', 'E.md', M0, M1], 'N.md', 'E.md') and changed_ok(['N.md', 'E.md', M1], 'N.md', 'E.md')
         and changed_ok(['N.md', 'E.md'], 'N.md', 'E.md') and not changed_ok(['N.md', M0, M1], 'N.md', 'E.md')
         and not changed_ok(['E.md', M0, M1], 'N.md', 'E.md') and not changed_ok(['N.md', 'E.md', 'Z.md'], 'N.md', 'E.md')
         and restore_set_ok(['?? N.md', ' D E.md', ' M ' + M0], 'N.md', 'E.md') and restore_set_ok(['?? N.md', ' D E.md'], 'N.md', 'E.md')
         and not restore_set_ok(['A  N.md', ' D E.md', ' M ' + M0], 'N.md', 'E.md') and not restore_set_ok(['?? N.md', ' D E.md', ' M Z.md'], 'N.md', 'E.md')
         and not restore_set_ok(['?? N.md', ' M ' + M0], 'N.md', 'E.md'))
    case('(19) (R388)(6)(b): the clean gate`s word for SURR, its needle the word of 16:48 read once in the pre-seal bank, its carrier the seat`s '
         'read holding the clean verdict once, the clause (6)(b); PLANTED: a read whose verdict is absent, and one holding it twice, refused; '
         'the words bank without the needle refused',
         lambda: 'SURR' in WORDS and word_ok('SURR') and WORDS['SURR'] == (PRESEAL, 'data/b778_gate_read_SURR.txt', CLEAN_WORD, '(6)(b)')
         and not word_ok('SURR', carrier_text='So the gate is not clean')
         and not word_ok('SURR', carrier_text=CLEAN_VERDICT + NL + CLEAN_VERDICT)
         and not word_ok('SURR', text='My word of 3 December 16:48 for a clean gate'))
    n_ok = sum(1 for _c, ok in cases if ok)
    print('### ### **THE ENTRY TOOL`S CONTROLS: %d OF %d AS WANTED.**' % (n_ok, len(cases)))
    return 0 if n_ok == len(cases) else 1


def restore(key):
    """b778 defect (l): a stage refused after its writes leaves the new file written, the earlier file removed and the maps rebuilt, all unstaged.
    This route sets the clone back to its HEAD and does nothing else: the bank holds no entry for KEY; the clone is on the branch at its
    remote's main; its porcelain lines are the refused stage's alone (restore_set_ok); the new file's bytes are the edition's; the new file is
    removed at that verified path and the earlier file and the moved maps checked out from HEAD (one git write); the clone is then read clean,
    the earlier file's working bytes its blob's."""
    committed()
    R = jl()
    if key in (R.get('entries') or {}):
        die('THE BANK RECORDS %s -- NOTHING RESTORED' % key)
    head, dirty, h, om, _crlf = state()
    if head != BRANCH or h != om:
        die('THE CLONE NOT ON %s AT ITS REMOTE`S MAIN (HEAD %s ; at %s ; origin/main %s) -- NOTHING RESTORED' % (BRANCH, head, h[:8], om[:8]))
    path, blob = edition(key)
    name = path.split('/')[-1]
    earlier, eblob, _ew = earlier_state(key, 'HEAD')
    if earlier not in tree('HEAD') or eblob is None or name in tree('HEAD'):
        die('THE EARLIER EDITION %s NOT IN THE CLONE`S TREE AT HEAD, OR %s IN IT -- NOTHING RESTORED' % (earlier, name))
    if not restore_set_ok(dirty, name, earlier):
        die('THE CLONE`S CHANGES ARE NOT A REFUSED STAGE`S (%s) -- NOTHING RESTORED' % dirty)
    p = os.path.join(CLONE, name)
    if open(p, 'rb').read() != blob:
        die('%s IN THE CLONE IS NOT THE EDITION`S BYTES -- NOTHING RESTORED' % name)
    moved = sorted(x[3:] for x in dirty if x[:3] == ' M ')
    os.remove(p)
    rc, _o, _e = git(CLONE, 'checkout', '--', earlier, *moved)
    head2, dirty2, h2, _om2, _c2 = state()
    _n, eb2, ew2 = earlier_state(key, 'HEAD')
    ok = rc == 0 and head2 == BRANCH and not dirty2 and h2 == h and eb2 is not None and ew2 == eb2 and not os.path.exists(p)
    R.setdefault('restores', []).append(dict(at=utc(), key=key, removed_new=name, checked_out=[earlier] + moved, rc=rc, at_commit=h,
                                             clean=not dirty2, earlier_equal=(ew2 == eb2), as_wanted=ok))
    put(R)
    print('  %s removed (the edition`s bytes) ; checked out from %s: %s ; exit %d ; the clone clean %s ; %s`s working file its blob %s ; %s' % (
        name, h[:8], ', '.join([earlier] + moved), rc, not dirty2, earlier, ew2 == eb2, 'AS WANTED' if ok else '### NOT AS WANTED'))
    print('written', BANK)
    return 0 if ok else 1


ROUTES = dict(selftest=selftest, branch=branch, stage=stage, commit=commit, readback=readback, restore=restore)


def main(argv):
    if not argv or argv[0] not in ROUTES or (argv[0] in ('stage', 'commit', 'readback', 'restore')) != (len(argv) == 2) or (len(argv) == 2 and argv[1] not in GT.ORDER):
        sys.exit(__doc__)
    return ROUTES[argv[0]](*argv[1:]) or 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
