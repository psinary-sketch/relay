"""b864 (R474)(17)(e): THE LEVELLING ROUTE. In the seat's own clone of each of the four kernels of (17), the default branch moved forward
to its remote's by a fast-forward and by nothing else, one kernel a run, each after its own push of (17)(c).

b864, set at step zero by the Edit tool: KERNELS the four of (17) in its order; the commit placed read from this act's bank of that kernel
(data/b864_commits_<kernel>.json, tools/b864_readmes.py place); the modes `dry K` and `run K` level the one kernel K, banked as
data/b864_level_dry_<K>.txt and data/b864_level_<K>.txt and .json; `join` writes data/b864_level.txt from the four. The route of each
clone, its search and its limits, as carried. b863's paragraph, as carried:

For each clone: a fetch of origin; then
  - main equal to origin/main                                   -> LEVEL ALREADY
  - main an ancestor of origin/main, and origin/main the commit placed (b863's commit for the seventeen, from data/b863_commits_N.json;
    this act's for SIDE-cosmo, from data/b864_commits_1.json):
      main not checked out -> `git fetch origin main:main`, which refuses all but a fast-forward (no `+`)
      main checked out     -> `git merge --ff-only refs/remotes/origin/main`, which refuses all but a fast-forward, and refuses where a
                              file left changed in the working tree would be touched
    then main read again: equal to origin/main                  -> MOVED FORWARD with the count of commits
  - otherwise                                                   -> NOT LEVELLED WITH ITS CAUSE, the clone standing as it stood.

Its limits ((17)(e), (15)): it holds no reset, no forced checkout, no checkout at all, no stash, no clean, no rebase, no merge that makes a
commit, no commit, no tag and no push; it moves no branch but main; it reads no credential and prints none, nor the account's name, a
person's name or a host's folder. Its search by its syntax tree is printed and banked before its run; its dry run prints each call it would
send, sending none but reads.

  python -X utf8 -u tools/b864_level.py search|dry|run
"""
import ast
import datetime as DT
import hashlib
import io
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
KROOT = os.path.dirname(ROOT)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
NL = '\n'
ACT = 'b864'
RULING = '(R474)'
KERNELS = ('SIDE-cosmo', 'SIDE-trivium', 'SIDE-bijection', 'SIDE-meta')   # ### b864 (R474)(17): the four, in that order
SENT = []


def now():
    return DT.datetime.now(DT.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def mask(s):
    for f in (KROOT, KROOT.replace('\\', '/')):
        s = s.replace(f, '<the clones>' + os.sep)
    return s


def clone(k):
    if k not in KERNELS:
        sys.exit('### %s IS NOT ONE OF THE EIGHTEEN -- REFUSED, NOTHING SENT' % k)
    return os.path.join(KROOT, k)


def call(k, args, send=True):
    """the one place a command is sent: git in the clone of k, with the words given"""
    full = ['git', '-C', clone(k)] + list(args)
    SENT.append((' '.join(args), send))
    if not send:
        return None, '', ''
    r = subprocess.run(full, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=300)
    return r.returncode, r.stdout, r.stderr


def placed():
    """the commit placed in each kernel: this act's bank of that kernel (tools/b864_readmes.py place)"""
    out = {}
    for name in ['b864_commits_%s.json' % k for k in KERNELS]:
        p = os.path.join(D, name)
        if not os.path.exists(p):
            continue
        for r in json.load(io.open(p, encoding='utf-8'))['rows']:
            if r.get('placed') and r.get('commit'):
                out[r['repo']] = r['commit']
    return out


def plan(k, pl, send_writes):
    """one clone: the reads, then the one fast-forward the state allows; returns the row"""
    row = dict(repo=k)
    rc, _, err = call(k, ['fetch', 'origin'])
    row['fetch'] = 'exit %d' % rc
    if rc != 0:
        row['state'] = 'NOT LEVELLED: THE FETCH REFUSED (%s)' % mask(err.strip().replace(NL, ' | ')[:200])
        return row
    rc1, loc, _ = call(k, ['rev-parse', '-q', '--verify', 'refs/heads/main'])
    rc2, rem, _ = call(k, ['rev-parse', '-q', '--verify', 'refs/remotes/origin/main'])
    loc, rem = loc.strip(), rem.strip()
    row['main'], row['remote'] = loc, rem
    rc3, cur, _ = call(k, ['symbolic-ref', '-q', '--short', 'HEAD'])
    row['checked_out'] = cur.strip()
    if rc1 != 0 or rc2 != 0:
        row['state'] = 'NOT LEVELLED: main or origin/main NOT READ'
        return row
    if loc == rem:
        row['state'] = 'LEVEL ALREADY'
        return row
    rc4, _, _ = call(k, ['merge-base', '--is-ancestor', loc, rem])
    if rc4 != 0:
        row['state'] = 'NOT LEVELLED: main IS NOT AN ANCESTOR OF origin/main'
        return row
    want = pl.get(k)
    if rem != want:
        row['state'] = 'NOT LEVELLED: origin/main %s IS NOT THE COMMIT PLACED (%s)' % (rem[:12], (want or 'NONE')[:12])
        return row
    rc5, cnt, _ = call(k, ['rev-list', '--count', '%s..%s' % (loc, rem)])
    row['count'] = int(cnt.strip()) if rc5 == 0 and cnt.strip().isdigit() else None
    if row['checked_out'] == 'main':
        row['route'] = 'merge --ff-only refs/remotes/origin/main (main checked out)'
        rc6, out6, err6 = call(k, ['merge', '--ff-only', 'refs/remotes/origin/main'], send_writes)
    else:
        row['route'] = 'fetch origin main:main (main not checked out; %s checked out)' % (row['checked_out'] or 'a detached head')
        rc6, out6, err6 = call(k, ['fetch', 'origin', 'main:main'], send_writes)
    if not send_writes:
        row['state'] = 'DRY: WOULD MOVE FORWARD BY %s COMMIT(S)' % row['count']
        return row
    row['exit'] = rc6
    rc7, after, _ = call(k, ['rev-parse', '-q', '--verify', 'refs/heads/main'])
    row['after'] = after.strip()
    if rc6 == 0 and row['after'] == rem:
        row['state'] = 'MOVED FORWARD BY %s COMMIT(S)' % row['count']
    else:
        row['state'] = 'NOT LEVELLED: THE FAST-FORWARD REFUSED, exit %s (%s)' % (rc6, mask((err6 or '').strip().replace(NL, ' | ')[:200]))
    return row


def level(send_writes, only):
    pl = placed()
    clone(only)
    L = ['%s -- %s(17)(e): THE CLONE OF %s BROUGHT LEVEL%s, AFTER ITS PUSH (tools/b864_level.py %s %s, %s)' % (
        ACT, RULING, only, '' if send_writes else ', THE DRY RUN: NO BRANCH MOVED', 'run' if send_writes else 'dry', only, now()), '',
         '### the clone fetched; main and origin/main read; LEVEL ALREADY where equal; where main is an ancestor of origin/main and',
         '### origin/main is the commit placed (this act`s, data/b864_commits_<kernel>.json), the one fast-forward: `fetch origin main:main`',
         '### where main is not checked out, `merge --ff-only` where it is; main read again. No reset, no checkout, no stash, no clean, no rebase,',
         '### no commit, no push. No folder, no person.', '']
    rows = []
    for i, k in [(KERNELS.index(only) + 1, only)]:
        r = plan(k, pl, send_writes)
        rows.append(r)
        L.append('## %02d %s' % (i, k))
        L.append('  main %s ; origin/main %s ; checked out %s ; the commit placed %s' % (
            (r.get('main') or 'NONE')[:12], (r.get('remote') or 'NONE')[:12], r.get('checked_out') or 'NONE', (pl.get(k) or 'NONE')[:12]))
        if r.get('route'):
            L.append('  the route: %s' % r['route'])
        L.append('  THE ROW: %s' % r['state'])
        L.append('')
        print('  %02d %-27s %s' % (i, k, r['state']))
    lv = sum(1 for r in rows if r['state'] == 'LEVEL ALREADY')
    mv = sum(1 for r in rows if r['state'].startswith('MOVED FORWARD'))
    dr = sum(1 for r in rows if r['state'].startswith('DRY: WOULD'))
    bad = [r for r in rows if r['state'].startswith('NOT LEVELLED')]
    by1 = sum(1 for r in rows if r.get('count') == 1 and (r['state'].startswith('MOVED') or r['state'].startswith('DRY')))
    w = [s for s, snd in SENT if s.startswith(('merge --ff-only', 'fetch origin main:main'))]   # ### b864: the fast-forward calls alone, not the merge-base reads (the dry run's 34 counted them)
    L.append('### ### **THE CLONES%s: LEVEL ALREADY %d ; %s %d (BY ONE COMMIT %d) ; NOT LEVELLED %d%s ; THE FAST-FORWARD CALLS %s %d.**' % (
        '' if send_writes else ' (DRY)', lv, 'MOVED FORWARD' if send_writes else 'WOULD MOVE FORWARD', mv if send_writes else dr, by1, len(bad),
        (' (' + ' ; '.join('%s: %s' % (r['repo'], r['state']) for r in bad) + ')') if bad else '', 'SENT' if send_writes else 'PRINTED, NOT SENT', len(w)))
    return NL.join(L) + NL, rows


def write_bank(name, text):
    p = os.path.join(D, name)
    with io.open(p, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(text)
    print('written data/%s read back %s' % (name, 'EQUAL' if io.open(p, encoding='utf-8', newline='').read() == text else 'DIFFERS'))


# ---------------------------------------------------------------- the search, by the syntax tree

def search():
    src = io.open(os.path.abspath(__file__), encoding='utf-8').read()
    tree = ast.parse(src)
    funcs = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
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
    L = ['%s -- %s(17)(e): THE SEARCH OF THE LEVELLING ROUTE BY ITS SYNTAX TREE, BEFORE ITS RUN (%s ; tools/b864_level.py search ; the tool`s sha256 %s)' % (
        ACT, RULING, now(), hashlib.sha256(src.encode('utf-8')).hexdigest()[:16]), '']
    sub = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and isinstance(n.func.value, ast.Name)
           and n.func.value.id in ('subprocess', 'os') and n.func.attr in ('run', 'Popen', 'call', 'check_call', 'check_output', 'system', 'popen', 'startfile')]
    L.append('## THE PLACES A COMMAND IS SENT: %d' % len(sub))
    for n in sub:
        L.append('  :%d in %s() %s.%s' % (n.lineno, owner(n), n.func.value.id, n.func.attr))
    L.append('## THE CALLS THROUGH call(), EACH BY ITS LITERAL WORDS')
    OK = {'fetch', 'rev-parse', 'symbolic-ref', 'merge-base', 'rev-list', 'merge'}
    FORBID = {'reset', 'checkout', 'switch', 'stash', 'clean', 'rebase', 'commit', 'push', 'tag', 'branch', 'update-ref', 'restore', 'add', 'rm',
              'cherry-pick', 'revert', 'am', 'apply', 'pull', 'worktree', 'gc', 'prune', 'filter-branch', 'config'}
    bad, kinds = [], {}
    for n in ast.walk(tree):
        if not (isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == 'call'):
            continue
        a1 = n.args[1] if len(n.args) > 1 else None
        lit = [e.value if isinstance(e, ast.Constant) else '<%s>' % type(e).__name__ for e in a1.elts] if isinstance(a1, ast.List) else ['<NOT A LIST>']
        verb = lit[0] if lit and isinstance(lit[0], str) else '?'
        good = verb in OK
        if verb == 'merge':
            good = '--ff-only' in lit and owner(n) == 'plan'
        if verb == 'fetch':
            good = all(not (isinstance(x, str) and (x.startswith('+') or x in ('-f', '--force', '--update-head-ok', '--prune', '-p'))) for x in lit)
            good = good and (lit == ['fetch', 'origin'] or lit == ['fetch', 'origin', 'main:main'])
        if not good:
            bad.append(n.lineno)
        kinds[verb] = kinds.get(verb, 0) + 1
        L.append('  :%d in %s() git %s ; its literal words %s ; %s' % (n.lineno, owner(n), verb, lit, 'AS WANTED' if good else 'NOT AS WANTED'))
    fv = [(n.lineno, x) for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == 'call'
          and len(n.args) > 1 and isinstance(n.args[1], ast.List) for x in [e.value for e in n.args[1].elts if isinstance(e, ast.Constant)] if x in FORBID]
    STR = [(n.lineno, n.value) for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)
           and owner(n) != 'search' and not isinstance(parent.get(id(n)), ast.Expr)]
    words = fv + [(a, v) for a, v in STR if re.search(r'(?i)--force|--hard|^\+|zenodo|authorization|token|credential', v)]
    L.append('')
    L.append('## THE FORBIDDEN WORDS: a verb of %s in a call`s words, or a force, a credential or Zenodo in any string of the tool, the search and the docstrings apart: %d %s' % (
        sorted(FORBID), len(words), ' ; '.join(':%d %r' % w for w in words)))
    L.append('')
    L.append('### ### **THE SEARCH OF THE LEVELLING ROUTE BY ITS SYNTAX TREE: COMMANDS SENT IN %d PLACE(S) ; CALLS %d BY KIND %s, NOT AS WANTED %d ; A FORBIDDEN WORD %d.**' % (
        len(sub), sum(kinds.values()), kinds, len(bad), len(words)))
    t = NL.join(L) + NL
    print(t)
    return t, len(bad), len(words)


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    if mode == 'search':
        t, b, w = search()
        write_bank(sys.argv[2] if len(sys.argv) > 2 and re.match(r'^b864_level_search_\d\.txt$', sys.argv[2]) else 'b864_level_search.txt', t)
    elif mode == 'dry' and len(sys.argv) == 3:
        t, rows = level(False, sys.argv[2])
        print(t)
        write_bank('b864_level_dry_%s.txt' % sys.argv[2], t)
    elif mode == 'run' and len(sys.argv) == 3:
        t, rows = level(True, sys.argv[2])
        print(t)
        write_bank('b864_level_%s.txt' % sys.argv[2], t)
        with io.open(os.path.join(D, 'b864_level_%s.json' % sys.argv[2]), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(json.dumps(dict(at=now(), rows=rows), indent=1, ensure_ascii=False) + NL)
    elif mode == 'join':
        L = ['%s -- %s(17)(e): THE FOUR CLONES BROUGHT LEVEL, THEIR BANKS JOINED (tools/b864_level.py join, %s)' % (ACT, RULING, now()), '']
        for k in KERNELS:
            p = os.path.join(D, 'b864_level_%s.txt' % k)
            L += (io.open(p, encoding='utf-8').read().rstrip(NL).split(NL) if os.path.exists(p) else ['## %s: NO LEVEL BANK' % k]) + ['']
        write_bank('b864_level.txt', NL.join(L) + NL)
    else:
        sys.exit('usage: b864_level.py search|dry K|run K|join')
