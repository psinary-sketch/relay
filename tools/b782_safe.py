# -*- coding: utf-8 -*-
"""tools/b782_safe.py -- b782, (R392)(6)(d) AND (e): EACH OF THE SIX EDITIONS OF (R392)(5), PUT TO THE GATE IN (6)'S ORDER AND ENTERING ON
THE AUTHOR'S WORD, ADDED TO THE GATED REPOSITORY UNDER THE RULE (S)(4) GIVES FOR A PAPER NOT INSIDE; THE TWO GENERATED FILES REBUILT WHOLE,
COMMITTED, PUSHED BY THE GATED PUSH AND READ BACK AT THE REMOTE.

Carried from tools/b781_safe.py under this act's name by scratch mksafe782.py (exact replacements, each found as many times as stated), and
committed before any run of it; every route refuses where this file differs from its blob at the relay's HEAD. What b782 changes: the six keys
of tools/b782_gate.py (ORDER, TITLES, EDITIONS), each a companion added and none replacing an earlier edition (EARLIER empty). The author's
word: for SIMP, the answer to the composer's question data/b782_put_1.json, banked by fold.py record answers in data/b782_author_answers.txt;
for BAL, PAIR, LEVEL and INV, the answers to data/b782_put_2.json, data/b782_put_4.json, data/b782_put_5.json and data/b782_put_6.json in
the same bank (each edited in after its answer and committed before its stage); for ARITY, kept out by the answer to data/b782_put_3.json
(STANDING_KEYS), the author's word for gates 2 to 6 (data/b782_author_words.txt :9-:12) with gate 2's answer beside it (a
differing sentence of the frame's wording carried, not holding a paper out), which holds for a key where the seat's read of its gate
(data/b782_gate_read_<KEY>.txt) states its conditions held, by one line the tool reads there once (STANDING_LINE). The word
of 3 December 16:48 for a clean gate is not used ((6)(d)), and a word in that shape or under another clause is refused. The account read from
the relay's own remote at run time and written <account>; the clone beside the relay, written by its name alone; no identifier of the author
and no folder of the host typed into any string here.

  python -X utf8 -I -u tools/b782_safe.py selftest        the planted controls, nothing written
  python -X utf8 -I -u tools/b782_safe.py branch          the act's branch push-b782-safe made at the clone's HEAD, read equal to its remote's
                                                          main, and checked out (one git write)
  python -X utf8 -I -u tools/b782_safe.py stage KEY       KEY one of SIMP BAL ARITY PAIR LEVEL INV: the edition the gate read
                                                          (data/b782_gate_<KEY>.txt, its path and digest), read at the papers' HEAD equal to its
                                                          working file, written into the clone under its own name, no file removed;
                                                          MAP_OF_LEAN.md and MAP_BETWEEN_PAPERS.md rebuilt whole by the builders the clone
                                                          commits, each read equal to its blob at the relay's HEAD first; the identifier scan
                                                          over the three files; staged, the index read against them (one git write)
  python -X utf8 -I -u tools/b782_safe.py commit KEY      the clone's commit, its subject composed here and naming no act and no person, the
                                                          identity a noreply address (one git write)
  python -X utf8 -I -u tools/b782_safe.py readback KEY    after `bash tools/push_gated.sh ../Leveled-Foundations-Safe push-b782-safe`: the
                                                          remote's main read against the commit, each blob of its tree against its want and no
                                                          other, the papers inside one more than the parent's, the repository read private;
                                                          data/b782_safe.txt appended
  python -X utf8 -I -u tools/b782_safe.py restore KEY     after a stage refused past its writes (b778 defect (l)): the new file removed at its
                                                          verified path and the moved maps checked out from HEAD, the clone read clean (one git
                                                          write); the bank holding no entry for KEY
The key enters only where the author's word for it stands once in its words bank (WORDS); each route records itself in data/b782_safe.json.
Nothing deposits; the repository stays private ((14)).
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
import b779_gate as BG   # noqa: E402
import b782_gate as GT   # noqa: E402
import b782_worklist as K   # noqa: E402

ACT, NL = 'b782', '\n'
NAME = 'Leveled-Foundations-Safe'
CLONE = os.path.join(os.path.dirname(RELAY), NAME)
SHOWN = '../%s (beside the relay)' % NAME
BRANCH = 'push-%s-safe' % ACT
NOREPLY = '@users.noreply.github.com'
BANK, TXT = 'data/b782_safe.json', 'data/b782_safe.txt'
ANSWERS = 'data/b782_author_answers.txt'
WORDSBANK = 'data/b782_author_words.txt'
# ### the key's word: (the words bank, the bank that carries it -- the composer's question --, the needle, the clause). The key enters only where
# ### its needle stands once in its words bank and the carrying bank stands.
WORDS = {
    # ### SIMP: the author's answer to gate 1's question of (R392)(6)(d), put at 2026-12-05T18:38:11Z by data/b782_put_1.json and answered at
    # ### 18:41:46Z, banked by fold.py record answers in data/b782_author_answers.txt; the needle is the question's last words and the answer, in
    # ### the composer's shape ('<question>"="<answer>"')
    'SIMP': (ANSWERS, 'data/b782_put_1.json', 'Does it enter the gated repository?"="Enter v2.0.1 (Recommended)"', '(6)(d)'),
    # ### BAL: the author's answer to gate 2's question, put at 18:56:09Z by data/b782_put_2.json and answered at 19:00:59Z, the same bank: a
    # ### differing sentence of the frame's wording (its :31) is carried to the next editions and, at gates 3 to 6, does not hold a paper out
    'BAL': (ANSWERS, 'data/b782_put_2.json', 'Does Balance and Positivity v1.0.1 enter the gated repository?"="Enter v1.0.1, as your option 2 states it.',
            '(6)(d)'),
    # ### PAIR: the author's answer to gate 4's question, put at 19:44:43Z by data/b782_put_4.json and answered at 19:49:43Z, the same bank: enter,
    # ### the glossary's Trivium sentence carried to this paper's next edition and not to the monograph's
    'PAIR': (ANSWERS, 'data/b782_put_4.json',
             'Does The Pair {2, 3} v1.1 enter the gated repository?"="Enter v1.1, as your option 1 states it, with one change', '(6)(d)'),
    # ### LEVEL: the author's answer to gate 5's question, put at 20:07:48Z by data/b782_put_5.json and answered at 20:25:24Z, the same bank
    'LEVEL': (ANSWERS, 'data/b782_put_5.json',
              'Does The Level Curves of the Real Part of ξ v1.0.1 enter the gated repository?"="Enter v1.0.1 (Recommended)"', '(6)(d)'),
    # ### INV: the author's answer to gate 6's question, put at 20:49:12Z by data/b782_put_6.json and answered at 20:56:46Z, the same bank; its
    # ### read (data/b782_gate_read_INV.txt) printed four items outside the word for gates 2 to 6, so it was put as gates 1 to 5 were
    'INV': (ANSWERS, 'data/b782_put_6.json',
            'Does Invariance Barriers in Analytic Number Theory v2.2 enter the gated repository?"="Enter v2.2 (Recommended)"', '(6)(d)'),
}
# ### the keys whose word is the author's word for gates 2 to 6, with gate 2's answer beside it: ARITY, kept out by the answer to
# ### data/b782_put_3.json (Do not enter), stays here, so that its read, which carries no standing line, refuses it
STANDING_KEYS = ('ARITY',)
# ### the author's word for gates 2 to 6, typed after gate 1's answer and banked by tools/standing/append.py (data/b782_author_words.txt :9-:12).
# ### It holds for a key where the seat's read of its gate states the word's conditions held, by the line STANDING_LINE % key standing once there:
# ### a fifth member of the key's word, the line its carrier must hold once (word_ok)
STANDING_NEEDLE = ("For gates 2 to 6 the same word holds ahead: where the builder in its check mode refuses no row, line (d) is borne out at each "
                   "pointer, line (e) sets no differing sentence beside a paper inside, and each item of the seat's read is a reference line's "
                   "wording or a sentence reporting what a read source says, the paper enters")
STANDING_LINE = ("## THE AUTHOR'S WORD FOR GATES 2 TO 6 (data/b782_author_words.txt :9-:12) HOLDS FOR %s: THE BUILDER REFUSES NO ROW, LINE (d) "
                 "IS BORNE OUT AT EACH POINTER, LINE (e) SETS NO DIFFERING SENTENCE BESIDE A PAPER INSIDE BUT ONE OF THE FRAME'S WORDING, WHICH "
                 "THE AUTHOR'S ANSWER TO GATE 2 CARRIES (data/b782_author_answers.txt), AND EACH ITEM IS A REFERENCE LINE'S WORDING OR A "
                 "SENTENCE REPORTING WHAT A READ SOURCE SAYS")
for _k in STANDING_KEYS:
    WORDS[_k] = (WORDSBANK, 'data/b782_gate_read_%s.txt' % _k, STANDING_NEEDLE, '(6)(d)', STANDING_LINE % _k)
STALE_WORD = "The author's word for a clean gate"   # ### (R392)(6)(d): the word of 3 December 16:48 is not used for any of the six
PLACED = {}   # ### no placing: each of the six editions is screened at its stage with no lift, as every paper is (selftest (21))
ORDER = GT.ORDER
TITLES = dict(GT.TITLES)
EDITIONS = dict(GT.EDITIONS)
COMPANIONS = GT.COMPANIONS
EARLIER = dict(GT.EARLIER)   # ### (R392)(6)(d): none of the six is inside; each is added under (S)(4), none replaces an earlier edition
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
    b = A.blob('HEAD', 'tools/b782_safe.py')
    if b is None or b.replace(b'\r', b'') != here:
        die('tools/b782_safe.py DIFFERS FROM ITS BLOB AT THE RELAY`S HEAD, OR IS NOT COMMITTED')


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


# ### (R388)(6)(d) and (S)(4), pure: the changed set an entry wants, and the tree it wants; EARLIER None for an addition
def changed_want(name, earlier):
    return sorted([name] + ([earlier] if earlier else []) + list(MAPS))


def tree_want(parent_tree, earlier, item_names):
    return sorted((set(parent_tree) - ({earlier} if earlier else set())) | set(item_names))


def papers_want(parent_tree, earlier):
    """the papers inside after the entry: as many as the parent's for a replacement, one more for an addition"""
    return len(papers_of(parent_tree)) + (0 if earlier else 1)


def changed_ok(changed, name, earlier):
    """(R388)(6)(d) and (S)(4), pure: the clone's changes hold the new file, and for a replacement the earlier file's removal, and beside them
    each map its rebuild moved and no other name; a map rebuilt whole to the bytes of its blob is rebuilt and not changed (b778 defect (l))"""
    c = set(changed)
    must = {name} | ({earlier} if earlier else set())
    return len(c) == len(changed) and must <= c and c <= must | set(MAPS)


def restore_set_ok(dirty, name, earlier):
    """b778 defect (l), pure: the clone's porcelain lines are a refused stage's alone: the new file untracked, for a replacement the earlier file
    removed and unstaged, and the maps the rebuild moved modified and unstaged, nothing in the index"""
    moved = [x[3:] for x in dirty if x[:3] == ' M ']
    return set(moved) <= set(MAPS) and sorted(dirty) == sorted(['?? ' + name] + ([' D ' + earlier] if earlier else []) + [' M ' + m for m in moved])


def word_ok(key, text=None, carrier_text=None, words=None):
    """True where KEY's needle stands once in its words bank (or in TEXT, a planted bank), the bank that carries the word stands (or
    CARRIER_TEXT, a planted carrier), where the word names a line its carrier holds that line once, its clause is (6)(d) and its needle is not
    the word of 3 December 16:48 ((R392)(6)(d): that word is not used for any of the six)"""
    W = WORDS if words is None else words
    if key not in W:
        return False
    wb, carrier, needle, cl = W[key][:4]
    line = W[key][4] if len(W[key]) > 4 else None
    text = io.open(os.path.join(RELAY, *wb.split('/')), encoding='utf-8').read() if text is None else text
    cp = os.path.join(RELAY, *carrier.split('/'))
    if not ((os.path.isfile(cp) or carrier_text is not None) and text.count(needle) == 1):
        return False
    if line is not None:
        ct = io.open(cp, encoding='utf-8').read() if carrier_text is None else carrier_text
        if ct.split(NL).count(line) != 1:
            return False
    return cl == '(6)(d)' and STALE_WORD not in needle


def ids_screen(key, text, placed=None):
    """the identifier kinds the text carries that the author has not placed, by name ([] where it may enter): with no placing for KEY,
    every kind the gate's scan reads; with one, every kind outside its line, and at its line any set of kinds but the placed one."""
    pl = PLACED.get(key) if placed is None else placed
    if not pl:
        return list(BG.ids_hit(text))
    n, kinds = pl
    L = text.split(NL)
    if len(L) < n:
        return ['NO LINE :%d' % n]
    rest = BG.ids_hit(NL.join(L[:n - 1] + [''] + L[n:]))
    at = sorted(set(BG.ids_hit(L[n - 1])))
    return ['%s outside :%d' % (k, n) for k in rest] + ([] if at == sorted(kinds) else ['at :%d the kinds %s, not %s' % (n, at, sorted(kinds))])


def gate_bank(key):
    return 'data/b782_gate_%s.txt' % key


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
    """(the earlier file's name or None for a companion, its blob id at AT or None, its working file's blob id or None)"""
    nm = EARLIER.get(key)
    if not nm:
        return None, None, None
    rc, out, _e = git(CLONE, 'rev-parse', '-q', '--verify', '%s:%s' % (at, nm))
    p = os.path.join(CLONE, nm)
    return nm, (out.strip() if rc == 0 and out.strip() else None), (gitblob(open(p, 'rb').read()) if os.path.isfile(p) else None)


def subject(key, name, earlier):
    return ('Entered by the gate: %s (%s), %s; MAP_OF_LEAN.md and MAP_BETWEEN_PAPERS.md rebuilt whole by the builders committed here' % (
        TITLES[key], name, ('in place of %s, removed' % earlier) if earlier else 'added'))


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
    before = tree('HEAD')
    if earlier is not None and (earlier == name or earlier in NOT_PAPERS or earlier not in before or eblob is None or ework != eblob):
        die('THE EARLIER EDITION %s NOT IN THE CLONE`S TREE AT HEAD WITH ITS WORKING FILE EQUAL TO ITS BLOB (blob %s ; working %s)' % (
            earlier, (eblob or 'none')[:8], (ework or 'none')[:8]))
    if earlier is None and [p for p in papers_of(before) if p.split('_v')[0] == name.split('_v')[0]]:
        die('A COMPANION`S EARLIER FILE STANDS IN THE CLONE (%s), AND THIS TOOL NAMES NONE FOR %s' % (
            [p for p in papers_of(before) if p.split('_v')[0] == name.split('_v')[0]], key))
    pw = papers_want(before, earlier)
    scr = ids_screen(key, blob.decode('utf-8'))
    if scr:
        die('THE EDITION CARRIES AN IDENTIFIER THE AUTHOR HAS NOT PLACED (%d: %s), NOT WRITTEN' % (len(scr), '; '.join(scr)))
    if key in PLACED:
        print('  the identifier the author placed (question 5): %s :%d, the kind %s alone, no other kind in the edition'
              % (name, PLACED[key][0], ', '.join(PLACED[key][1])))
    eb = open(os.path.join(CLONE, earlier), 'rb').read() if earlier else None
    with open(os.path.join(CLONE, name), 'xb') as f:
        f.write(blob)
    if earlier:
        os.remove(os.path.join(CLONE, earlier))   # ### (R388)(6)(d): the earlier file leaves the tree, removed here and staged by the one add
        print('  %s written ; %s removed from the working tree (%d bytes, sha256 %s, its blob %s at %s)' % (
            name, earlier, len(eb), sha(eb)[:16], eblob[:8], h[:8]))
    else:
        print('  %s written, added under (S)(4) beside the %d papers inside at %s ; no file removed' % (name, len(papers_of(before)), h[:8]))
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
        die('A BUILDER DID NOT WRITE ITS MAP -- %s, ANY REMOVAL AND ANY MAP WRITTEN STAND IN THE CLONE, UNSTAGED' % name)
    names = sorted([name] + list(MAPS))
    files = dict((nm, open(os.path.join(CLONE, nm), 'rb').read()) for nm in names)
    hit = dict((nm, len(ids_screen(key, b.decode('utf-8')) if nm == name else BG.ids_hit(b.decode('utf-8')))) for nm, b in files.items())
    hit = dict((nm, v) for nm, v in hit.items() if v)
    if hit:
        die('A FILE CARRIES AN IDENTIFIER (%s) -- THE FILES AND ANY REMOVAL STAND IN THE CLONE, UNSTAGED' % hit)
    head, dirty, h, om, crlf = state()
    changed = sorted(x[3:] for x in dirty)
    if not changed_ok(changed, name, earlier):
        die('THE CLONE`S CHANGES ARE NOT THE NEW FILE, ANY REMOVAL AND THE MAPS THE REBUILD MOVED (%s) -- NOTHING STAGED' % changed)
    unmoved = [m for m in MAPS if m not in changed]
    print('  the maps the rebuild moved: %s ; rebuilt whole to the bytes of their blobs at %s: %s' % (
        ', '.join(m for m in MAPS if m in changed) or 'none', h[:8], ', '.join(unmoved) or 'none'))
    rc, _o, _e = git(CLONE, 'add', '--', *(names + ([earlier] if earlier else [])))
    ix = index_blobs()
    want = tree_want(before, earlier, names)
    equal = sorted(ix) == want and (earlier is None or earlier not in ix) and all(ix.get(nm) == gitblob(b) for nm, b in files.items())
    papers = papers_of(sorted(ix))
    equal = equal and len(papers) == pw
    R['entries'][key] = dict(stage=dict(at=utc(), rc=rc, edition=path, name=name, from_head=h, staged_equal=equal, builders=runs,
                                        kind='replacement' if earlier else 'addition',
                                        removed=(dict(name=earlier, bytes=len(eb), sha256=sha(eb), blob=eblob) if earlier else None),
                                        word=dict(bank=WORDS[key][0], carrier=WORDS[key][1], clause=WORDS[key][3]), gate_bank=gate_bank(key),
                                        placed=(dict(line=PLACED[key][0], kinds=PLACED[key][1]) if key in PLACED else None),
                                        papers_in_index=papers, papers_want=pw, maps_rebuilt_to_their_blobs=unmoved,
                                        items=[dict(name=nm, bytes=len(b), sha256=sha(b), blob=gitblob(b)) for nm, b in sorted(files.items())]))
    put(R)
    for nm, b in sorted(files.items()):
        print('  %-44s %7d bytes ; sha256 %s ; in the index %s' % (nm, len(b), sha(b)[:16], ix.get(nm) == gitblob(b)))
    if earlier:
        print('  %-44s removed ; in the index %s' % (earlier, earlier in ix))
    print('  add exit %d ; the index %d names (the tree at %s%s, with the three), equal %s ; papers in the index %d (wanted %d): %s' % (
        rc, len(ix), h[:8], (' less %s' % earlier) if earlier else '', equal, len(papers), pw, ', '.join(papers)))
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
    earlier = (s.get('removed') or {}).get('name')
    if any(ix.get(it['name']) != it['blob'] for it in s['items']) or (earlier and earlier in ix) or \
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
    rem = s.get('removed') or None
    earlier = rem['name'] if rem else None
    names = tree(c['sha'])
    want = tree_want(tree(c['parent']), earlier, [it['name'] for it in s['items']])
    extra = sorted(set(names) - set(want))
    inside = papers_of(names)
    gone = (earlier not in names and earlier in tree(c['parent'])) if earlier else True
    ok = remote == c['sha'] and v.get('isPrivate') is True and all(st == 'EQUAL' for _n, st in blobs) and names == want and not extra and gone \
        and len(inside) == s['papers_want']
    e['readback'] = dict(at=utc(), remote_main=remote, equal=(remote == c['sha']), visibility=v.get('visibility'), private=v.get('isPrivate'),
                         tree=names, blobs=dict(blobs), extra=extra, removed=earlier, removed_absent=gone, papers_inside=inside, as_wanted=ok)
    put(R)
    w = s.get('word') or dict(bank=WORDS[key][0], carrier=WORDS[key][1], clause=WORDS[key][3])
    L = ['', '## %s, %s, ENTERED BY (R392)(6)(e) ON THE AUTHOR`S WORD UNDER (R392)%s, %s, by tools/b782_safe.py (%s)' % (
        key, TITLES[key], w['clause'], 'IN PLACE OF ITS EARLIER EDITION ((R388)(6)(d))' if earlier else 'ADDED AS A PAPER NOT INSIDE ((S)(4))', utc()),
         '### THE EDITION: %s, entered as %s ; the gate`s bank %s and the author`s word (%s, carried by %s)' % (
             s['edition'], s['name'], s.get('gate_bank') or gate_bank(key), w['bank'], w['carrier']),
         ('### THE EARLIER EDITION REMOVED IN THE SAME COMMIT: %s, %d bytes, sha256 %s, its blob %s at the parent ; absent from the commit`s tree %s' % (
             earlier, rem['bytes'], rem['sha256'][:16], rem['blob'][:8], gone)) if earlier else
         '### NO EARLIER EDITION: a companion added under (S)(4); no file removed',
         '### THE FILES: ' + ' ; '.join('%s, %d bytes, sha256 %s' % (it['name'], it['bytes'], it['sha256'][:16]) for it in s['items']),
         '### THE BUILDERS, the clone`s committed copies: ' + ' ; '.join('%s exit %d, %s' % (x['builder'], x['rc'], x['verdict'].strip('#* '))
                                                                      for x in s['builders']),
         '### THE COMMIT: %s on %s, its parent %s ; its subject read back %s: %s' % (c['sha'][:8], c['branch'], c['parent'][:8],
                                                                                   'EQUAL' if c.get('subject_equal') else '### NOT EQUAL', c['subject']),
         '### THE READ-BACK: the remote`s main %s, equal to the commit %s ; its tree %d files, each entered blob %s, EXTRA %s ; private %s ; '
         'the papers inside %d (wanted %d): %s' % (remote[:8], remote == c['sha'], len(names), dict(blobs), extra or 'none', v.get('isPrivate'),
                                                   len(inside), s['papers_want'], ', '.join(inside)),
         '### ### **%s %s.**' % (key, ('%s, THE MAPS REBUILT WHOLE, THE REMOTE`S MAIN READ BACK EQUAL, %d PAPERS INSIDE, THE REPOSITORY PRIVATE' % (
             'ENTERED IN PLACE OF ITS EARLIER EDITION' if earlier else 'ADDED', len(inside))) if ok else '### NOT AS WANTED')]
    p = os.path.join(RELAY, TXT)
    new = not os.path.isfile(p)
    with open(p, 'a', encoding='utf-8', newline='\n') as f:
        if new:
            f.write('b782 -- (R392)(6)(e): EACH EDITION ENTERED IN THE GATED REPOSITORY <account>/%s, ADDED AS A PAPER NOT INSIDE ((S)(4)), '
                    'APPENDED BY tools/b782_safe.py readback%s' % (NAME, NL))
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

    case('(1) each subject names its paper, its file and the earlier file removed or the addition, and no act and no person', lambda: all(
        TITLES[k] in subject(k, 'X.md', 'Y.md') and 'X.md' in subject(k, 'X.md', 'Y.md') and 'in place of Y.md, removed' in subject(k, 'X.md', 'Y.md')
        and 'X.md), added;' in subject(k, 'X.md', None) and 'in place of' not in subject(k, 'X.md', None)
        and not re.search(r'\bb\d{3}\b', subject(k, 'X.md', 'Y.md') + subject(k, 'X.md', None)) for k in ORDER))
    case('(2) the mask: a profile path, the clone`s place in both slashes, the papers` place and a planted account each written by its role',
         lambda: mask('C:/Users/SomeOne/x %s %s %s github.com/plantedacct/y' % (CLONE, CLONE.replace('\\', '/'), K.PP), 'plantedacct')
         == '<profile>/x %s %s <papers> github.com/<account>/y' % (SHOWN, SHOWN))
    case('(3) the clone stands beside the relay under the repository`s name, no folder typed in this file; the branch push-* (Rule 4.10)',
         lambda: os.path.dirname(CLONE) == os.path.dirname(RELAY) and os.path.basename(CLONE) == NAME and BRANCH.startswith('push-'))
    case('(4) the author`s word for SIMP read once in the answers bank, its question banked by the composer, the clause (6)(d)',
         lambda: word_ok('SIMP') and WORDS['SIMP'][3] == '(6)(d)' and WORDS['SIMP'][0] == ANSWERS and WORDS['SIMP'][1] == 'data/b782_put_1.json')
    case('(5) PLANTED: a words bank without the needle refused, and one holding it twice; a key with no word (NONE) refused; the words` keys '
         'the keys of the order, each clause (6)(d); each answer-shaped word with the Stay out answer refused',
         lambda: not word_ok('SIMP', text=WORDS['SIMP'][2].split('"="')[0] + '"="Stay out"')
         and not word_ok('SIMP', text=WORDS['SIMP'][2] + NL + WORDS['SIMP'][2]) and not word_ok('NONE')
         and set(WORDS) == set(ORDER)
         and all(WORDS[k][3] == '(6)(d)' for k in WORDS)
         and all(not word_ok(k, text=WORDS[k][2].split('"="')[0] + '"="Stay out"') for k in WORDS if '"="' in WORDS[k][2]))
    path, n, s16 = gate_edition('SIMP')
    ed = edition('SIMP')[1]
    case('(6) SIMP`s edition read from its gate bank`s line 2, at the papers` HEAD, equal to its working file, its size and digest the gate`s '
         'and part 2`s (23709 bytes, 3e09d62a020a9f9e)', lambda: path == EDITIONS['SIMP'] and len(ed) == n == 23709
         and sha(ed).startswith(s16) and s16 == '3e09d62a020a9f9e')
    case('(7) PLANTED: the edition with one byte changed refused, by its digest', lambda: not check_edition(ed[:-1] + b'X', ed[:-1] + b'X', n, s16))
    case('(8) PLANTED: a working file unlike its blob refused', lambda: not check_edition(ed, ed + b'\n', n, s16))
    case('(9) the identifier scan reads a planted needle and the edition clean', lambda: not BG.ids_hit(ed.decode('utf-8'))
         and BG.G.needles_in('by Planted Author Name', dict(name='Planted Author Name')) == ['name'])
    case('(10) the two builders in the clone are their blobs at the clone`s HEAD and at the relay`s HEAD', lambda: builders_equal('HEAD') == [])
    case('(11) the blob id computed here equal to git`s own for a committed file', lambda: gitblob(
        open(os.path.join(CLONE, 'GATE.md'), 'rb').read()) == git(CLONE, 'rev-parse', 'HEAD:GATE.md')[1].strip())
    case('(12) PLANTED: a gate bank not written refused', lambda: refused(lambda: gate_edition('NONE'), 'NOT WRITTEN'))
    I = BG.KT.ids()
    acct = [x for x in I if x][0] if any(I) else None
    case('(13) no placing in this act: PLACED empty; each identifier the keys tool reads, planted in a one-line text, refused for every key',
         lambda: PLACED == {} and acct is not None and all(ids_screen(k, 'x %s y' % x) != [] for k in ORDER for x in I if x))
    case('(14) (R392)(6)(d): the word of 3 December 16:48 is not used: no key`s needle carries it; a planted word in its shape, and SIMP`s '
         'own needle under clause (7)(b), each refused',
         lambda: not any(STALE_WORD in WORDS[k][2] for k in WORDS)
         and not word_ok('_P', text=STALE_WORD, words={'_P': (WORDSBANK, 'data/b782_put_1.json', STALE_WORD, '(6)(d)')})
         and not word_ok('_Q', words={'_Q': (ANSWERS, 'data/b782_put_1.json', WORDS['SIMP'][2], '(7)(b)')}))
    R = jl()
    done = [k for k in ORDER if ((R.get('entries') or {}).get(k) or {}).get('readback')]

    def placed_right():
        t = tree('HEAD')
        for k in ORDER:
            new = EDITIONS[k].split('/')[-1]
            nm, eb, ew = earlier_state(k, 'HEAD')
            if k in done and not (new in t and (nm is None or nm not in t)):
                return False
            if k not in done and nm is not None and not (nm in t and eb is not None and ew == eb and new not in t and not os.path.exists(os.path.join(CLONE, new))):
                return False
            if k not in done and nm is None and (new in t or os.path.exists(os.path.join(CLONE, new))):
                return False
        return True
    case('(15) (R388)(6)(d) and (S)(4): each paper inside not yet entered has its earlier edition in the clone`s tree at HEAD, its working file '
         'equal to its blob, and its new name in neither; each companion not yet entered has its new name in neither; each entered has its new '
         'file and not its earlier (entered: %s)' % (', '.join(done) or 'none'), placed_right)
    case('(16) (R388)(6)(d) PLANTED: the changed set wanted is the new file, the earlier file and the two maps; a set missing the removal, and one '
         'with the earlier file kept beside the new, not equal to it', lambda: changed_want('N.md', 'E.md') == sorted(['N.md', 'E.md'] + list(MAPS))
         and sorted(['N.md'] + list(MAPS)) != changed_want('N.md', 'E.md') and sorted(['N.md', 'E.md', 'Z.md'] + list(MAPS)) != changed_want('N.md', 'E.md'))
    case('(17) (R388)(6)(d) PLANTED: the tree wanted is the parent`s less the earlier file with the new; a tree still holding the earlier file '
         'refused; as many papers as the parent`s; the clone`s tree at HEAD read, and each paper inside not yet entered keeping the count',
         lambda: tree_want(['GATE.md', 'E.md', 'P.md'] + list(MAPS), 'E.md', ['N.md'] + list(MAPS))
         == sorted(['GATE.md', 'P.md', 'N.md'] + list(MAPS))
         and sorted(['GATE.md', 'E.md', 'P.md', 'N.md'] + list(MAPS)) != tree_want(['GATE.md', 'E.md', 'P.md'] + list(MAPS), 'E.md', ['N.md'] + list(MAPS))
         and papers_want(['GATE.md', 'E.md', 'P.md'] + list(MAPS), 'E.md') == 2
         and all(len(papers_of(tree_want(tree('HEAD'), EARLIER[k], ['X.md'] + list(MAPS)))) == len(papers_of(tree('HEAD')))
                 for k in EARLIER if k not in done))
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
    case('(19) the six keys are the gate tool`s, in (6)`s order, with its titles and editions; all companions, no earlier edition',
         lambda: ORDER == ('SIMP', 'BAL', 'ARITY', 'PAIR', 'LEVEL', 'INV') and TITLES == GT.TITLES and EDITIONS == GT.EDITIONS
         and EARLIER == {} and COMPANIONS == ORDER)
    case('(20) (S)(4) PLANTED: a companion`s addition -- the changed set the new file and the maps moved, no removal; a set with a removal, or '
         'with another name, refused; the tree wanted the parent`s with the new file; one paper more than the parent`s; restore`s lines with '
         'no removal read, a removal among them refused; each of the six has no earlier edition',
         lambda: changed_want('N.md', None) == sorted(['N.md'] + list(MAPS)) and changed_ok(['N.md', M0, M1], 'N.md', None)
         and changed_ok(['N.md'], 'N.md', None) and not changed_ok(['N.md', 'E.md', M0], 'N.md', None) and not changed_ok([M0, M1], 'N.md', None)
         and tree_want(['GATE.md', 'P.md'] + list(MAPS), None, ['N.md'] + list(MAPS)) == sorted(['GATE.md', 'P.md', 'N.md'] + list(MAPS))
         and papers_want(['GATE.md', 'P.md', 'Q.md'] + list(MAPS), None) == 3
         and restore_set_ok(['?? N.md', ' M ' + M1], 'N.md', None) and not restore_set_ok(['?? N.md', ' D E.md'], 'N.md', None)
         and all(earlier_state(k)[0] is None for k in ORDER))
    # ### no placing: each edition screened with no lift, as every paper is
    st = ed.decode('utf-8')
    SL = st.split(NL)
    blobs6 = [subprocess.run(['git', '-C', K.PP, 'show', 'HEAD:%s' % EDITIONS[k]], capture_output=True).stdout for k in ORDER]

    def plant(n, s):
        M = list(SL)
        M[n - 1] = M[n - 1] + ' ' + s
        return NL.join(M)
    case('(21) no placing: each of the six editions at the papers` HEAD read, none empty, each carrying no identifier kind, the screen passing '
         'each with no lift', lambda: all(b for b in blobs6) and all(BG.ids_hit(b.decode('utf-8')) == [] and ids_screen(k, b.decode('utf-8')) == []
                                                                  for k, b in zip(ORDER, blobs6)))
    case('(22) PLANTED: each identifier the keys tool reads, set at SIMP`s :64 and at its last line, refused',
         lambda: all(ids_screen('SIMP', plant(64, x)) != [] and ids_screen('SIMP', plant(len(SL), x)) != [] for x in I if x))
    case('(23) the author`s word for gates 2 to 6 read once in the words bank; the one standing key (ARITY), the order`s keys with SIMP, BAL, '
         'PAIR, LEVEL and INV, carries it with the seat`s read of its gate as carrier and its own line; a key whose read is not written '
         'does not enter; PLANTED: a carrier holding the key`s line once '
         'enters, and one without it, with another key`s line, or with it twice, is refused',
         lambda: io.open(os.path.join(RELAY, *WORDSBANK.split('/')), encoding='utf-8').read().count(STANDING_NEEDLE) == 1
         and STANDING_KEYS == ('ARITY',) and set(STANDING_KEYS) | {'SIMP', 'BAL', 'PAIR', 'LEVEL', 'INV'} == set(ORDER)
         and all(WORDS[k][0] == WORDSBANK and WORDS[k][1] == 'data/b782_gate_read_%s.txt' % k and WORDS[k][4] == STANDING_LINE % k
                 for k in STANDING_KEYS)
         and not any(word_ok(k) for k in STANDING_KEYS if not os.path.isfile(os.path.join(RELAY, *WORDS[k][1].split('/'))))
         and word_ok('ARITY', carrier_text='x' + NL + STANDING_LINE % 'ARITY' + NL)
         and not word_ok('ARITY', carrier_text='x' + NL) and not word_ok('ARITY', carrier_text=STANDING_LINE % 'INV' + NL)
         and not word_ok('ARITY', carrier_text=STANDING_LINE % 'ARITY' + NL + STANDING_LINE % 'ARITY' + NL))
    case('(24) the author`s answer for BAL read once in the answers bank, its question banked by the composer, the clause (6)(d)',
         lambda: word_ok('BAL') and WORDS['BAL'][0] == ANSWERS and WORDS['BAL'][1] == 'data/b782_put_2.json' and WORDS['BAL'][3] == '(6)(d)')
    case('(25) the author`s answer for PAIR read once in the answers bank, its question banked by the composer, the clause (6)(d)',
         lambda: word_ok('PAIR') and WORDS['PAIR'][0] == ANSWERS and WORDS['PAIR'][1] == 'data/b782_put_4.json' and WORDS['PAIR'][3] == '(6)(d)')
    case('(26) ARITY, kept out by the answer to data/b782_put_3.json: that answer read once in the answers bank, and its word refused, its read '
         'written and holding no standing line; no key`s needle carries "Do not enter"',
         lambda: io.open(os.path.join(RELAY, *ANSWERS.split('/')), encoding='utf-8').read().count(
             'Does Index Arity at the Critical Line v1.2 enter the gated repository?"="Do not enter (Recommended)"') == 1
         and os.path.isfile(os.path.join(RELAY, *WORDS['ARITY'][1].split('/'))) and not word_ok('ARITY')
         and not any('Do not enter' in WORDS[k][2] for k in ORDER))
    case('(27) the author`s answer for LEVEL read once in the answers bank, its question banked by the composer, the clause (6)(d)',
         lambda: word_ok('LEVEL') and WORDS['LEVEL'][0] == ANSWERS and WORDS['LEVEL'][1] == 'data/b782_put_5.json' and WORDS['LEVEL'][3] == '(6)(d)')
    case('(28) the author`s answer for INV read once in the answers bank, its question banked by the composer, the clause (6)(d); its read '
         'holds no standing line, so the word for gates 2 to 6 is not its carrier',
         lambda: word_ok('INV') and WORDS['INV'][0] == ANSWERS and WORDS['INV'][1] == 'data/b782_put_6.json' and WORDS['INV'][3] == '(6)(d)'
         and 'INV' not in STANDING_KEYS and io.open(os.path.join(RELAY, 'data', 'b782_gate_read_INV.txt'), encoding='utf-8').read().count(
             STANDING_LINE % 'INV') == 0)
    n_ok = sum(1 for _c, ok in cases if ok)
    print('### ### **THE ENTRY TOOL`S CONTROLS: %d OF %d AS WANTED.**' % (n_ok, len(cases)))
    return 0 if n_ok == len(cases) else 1


def restore(key):
    """b778 defect (l): a stage refused after its writes leaves the new file written, any earlier file removed and the maps rebuilt, all unstaged.
    This route sets the clone back to its HEAD and does nothing else: the bank holds no entry for KEY; the clone is on the branch at its
    remote's main; its porcelain lines are the refused stage's alone (restore_set_ok); the new file's bytes are the edition's; the new file is
    removed at that verified path and any earlier file and the moved maps checked out from HEAD (one git write); the clone is then read clean."""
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
    if (earlier is not None and (earlier not in tree('HEAD') or eblob is None)) or name in tree('HEAD'):
        die('THE EARLIER EDITION %s NOT IN THE CLONE`S TREE AT HEAD, OR %s IN IT -- NOTHING RESTORED' % (earlier, name))
    if not restore_set_ok(dirty, name, earlier):
        die('THE CLONE`S CHANGES ARE NOT A REFUSED STAGE`S (%s) -- NOTHING RESTORED' % dirty)
    p = os.path.join(CLONE, name)
    if open(p, 'rb').read() != blob:
        die('%s IN THE CLONE IS NOT THE EDITION`S BYTES -- NOTHING RESTORED' % name)
    moved = sorted(x[3:] for x in dirty if x[:3] == ' M ')
    os.remove(p)
    back = ([earlier] if earlier else []) + moved
    rc = 0
    if back:
        rc, _o, _e = git(CLONE, 'checkout', '--', *back)
    head2, dirty2, h2, _om2, _c2 = state()
    _n, eb2, ew2 = earlier_state(key, 'HEAD')
    ok = rc == 0 and head2 == BRANCH and not dirty2 and h2 == h and (earlier is None or (eb2 is not None and ew2 == eb2)) and not os.path.exists(p)
    R.setdefault('restores', []).append(dict(at=utc(), key=key, removed_new=name, checked_out=back, rc=rc, at_commit=h,
                                             clean=not dirty2, earlier_equal=(earlier is None or ew2 == eb2), as_wanted=ok))
    put(R)
    print('  %s removed (the edition`s bytes) ; checked out from %s: %s ; exit %d ; the clone clean %s ; %s' % (
        name, h[:8], ', '.join(back) or 'nothing', rc, not dirty2, 'AS WANTED' if ok else '### NOT AS WANTED'))
    print('written', BANK)
    return 0 if ok else 1


ROUTES = dict(selftest=selftest, branch=branch, stage=stage, commit=commit, readback=readback, restore=restore)


def main(argv):
    if not argv or argv[0] not in ROUTES or (argv[0] in ('stage', 'commit', 'readback', 'restore')) != (len(argv) == 2) or (len(argv) == 2 and argv[1] not in ORDER):
        sys.exit(__doc__)
    return ROUTES[argv[0]](*argv[1:]) or 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
