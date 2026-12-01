# -*- coding: utf-8 -*-
"""⟪ACT⟫_citation.py -- THE CITATION CHECK AS A GATE STEP (standing from b662, OPEN_TRAILS :14136), ⟪ACT⟫'s step zero, run before any other step
(the ferry's Component 0); the ferry banked before it by the Write tool; and, from (R278)(4) (OPEN_TRAILS :14292), THE CHECK ON EACH MID-ACT
AUTHOR ANSWER before the seat acts on it.
### The helpers are b677's, IMPORTED from tools/b677_citation.py and unchanged, its anchor pointed at this act's ruling and its session at this
### act's (bde68a30, a new session after the clear; the anchor (⟪RUL⟫)'s line); the answer route is b682's, imported from
### tools/b682_citation.py with its act names pointed at ⟪ACT⟫, b706's repair carried (a bare eight-hex token a bank names as a sha256 or a
### kernel's lakefile pins as a rev is not read as a commit); the `word` route is b694's. Routes: `check [dry]` -> data/⟪ACT⟫_citation_check.txt
### (.json) ; `ferry` -> data/⟪ACT⟫_ferry_scan.txt ; `answer <needle>` / `word <needle>` -> the check on one answer.
### Carried by diff from ⟪PREV⟫_citation.py (data/⟪ACT⟫_carry_citation.txt), ⟪PREV⟫'s cite rows pruned (data/⟪ACT⟫_prune_citation.txt) and this
### ruling's written by the Edit tool; this tool writes only the banks named above. Its (⟪RUL⟫)(1) row reads lv's release list by `gh` (the
### seat's own authenticated client; the repository's owner path its only argument, no identifier of the author's person). A kernel's file at a tag is read here by `git cat-file` and `git grep` inside this
### tool (a named tool's read, its rows banked), never printed whole.
"""
import glob
import json
import os
import re
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D, T = os.path.join(ROOT, 'data'), os.path.join(ROOT, 'tools')
sys.path.insert(0, T)
import b677_citation as C   # noqa: E402  ### the helpers, imported unchanged
import ⟪ACT⟫_worklist as K   # noqa: E402
import act_membrane as MEM  # noqa: E402  ### (⟪RUL⟫)(2)(ii): the membrane before every bank write of this tool


def _root_exclude():
    import ⟪ACT⟫_record as REC   # ### the record tool's exclusion pattern, the one the root route reads (imported at the call, nothing written)
    return REC.R.ROOT_EXCLUDE


C.SESSION = 'C:/Users/echo chamber/.claude/projects/D--/%s.jsonl' % K.SESSION_ID


def continuation_sessions():
    """the act's continuation sessions (K.SESSIONS_AFTER, b671's form) as transcript paths, read by b677's helpers after the seat's session."""
    return tuple('C:/Users/echo chamber/.claude/projects/D--/%s.jsonl' % sid for sid, _anc in K.SESSIONS_AFTER)


C.SESSIONS_AFTER = continuation_sessions()
NL = chr(10)
PP = C.PP
C.ANCHOR, C.TAIL = K.ANCHOR, K.TAIL
ANCHOR, TAIL = C.ANCHOR, C.TAIL; from standing import chain as _CHN; C.ferry_text = _CHN.ferry_reader(C, K, ROOT)   # noqa: E702,E402  ### v1.40.0, (R384), b774 defect (a): the ruling delivered as a file read as the delivery (tools/standing/chain.py ferry_reader), on this line so that no line of the template moves (the acts before b735 key their overrides by line)
g, rd = C.g, C.rd
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')


def act_root_line(act):
    t = rd(os.path.join(D, 'act_roots.txt')) or ''
    return [l.split() for l in t.split(NL) if l.strip() and l.split()[0] == act]


def lines_of(path):
    return (rd(path) or '').split(NL)


def first(L, needle, start=1):
    return next((i + 1 for i, l in enumerate(L) if i + 1 >= start and needle in l), 0)


def at(L, n):
    return L[n - 1] if n and len(L) >= n else ''


def _ws(s):
    return ''.join((s or '').split())


def _jl(name):
    try:
        return json.loads(rd(os.path.join(D, name)) or '{}')
    except Exception:
        return {}


def _jl_any(path):
    """a JSON file by its full path (the mirror's roster under tools/), {} where absent or unreadable."""
    try:
        return json.loads(rd(path) or '{}')
    except Exception:
        return {}


def _blob(repo, rev, path):
    """a file's text at a revision, read inside the tool (`git cat-file -p`), '' when absent."""
    r = subprocess.run(['git', '-C', repo, 'cat-file', '-p', '%s:%s' % (rev, path)], capture_output=True)
    return r.stdout.decode('utf-8', 'replace') if r.returncode == 0 else ''


def _decl_files(repo, rev, name):
    """the .lean files at `rev` that DECLARE `name` (its last dotted component after theorem/lemma/def/structure), by git grep -l inside the tool."""
    short = name.split('.')[-1]
    r = subprocess.run(['git', '-C', repo, 'grep', '-l', '-E', r'^\s*(private\s+)?(theorem|lemma|def|structure|abbrev|instance)\s+' + re.escape(short) + r'(\s|$|:)',
                        rev, '--', '*.lean'], capture_output=True)
    return [l.split(':', 1)[1] for l in r.stdout.decode('utf-8', 'replace').split(NL) if ':' in l]


def _decl_line(text, short):
    rx = re.compile(r'^\s*(private\s+)?(theorem|lemma|def|structure|abbrev|instance)\s+' + re.escape(short) + r'(\s|$|:)')
    return next((i + 1 for i, l in enumerate(text.split(NL)) if rx.match(l)), 0)


def _remote_heads(repo):
    out = g(repo, 'ls-remote', '--heads', 'origin')[1] or ''
    return dict((l.split('\t', 1)[1].strip(), l.split('\t', 1)[0]) for l in out.split(NL) if '\t' in l)


def _quote(text, start, stop):
    """the ruling's quotation that opens with `start`, cut at `stop` (the quotation's own closing mark and the clause after it)."""
    i = text.find(start)
    if i < 0:
        return ''
    j = text.find(stop, i)
    return text[i:j] if j > 0 else ''


def rows():
    """(where, what, ok, how, component)."""
    R = []
    add = lambda where, what, ok, how, comp: R.append((where, what, bool(ok), how, comp))   # noqa: E731
    p = lambda *a: os.path.join(ROOT, *a)   # noqa: E731
    OT = os.path.join(PP, 'OPEN_TRAILS.md')
    FI = os.path.join(PP, 'FINDINGS.md')
    ot, fi = lines_of(OT), lines_of(FI)
    text = C.ferry_text()
    # ### ⟪ACT⟫: the cite rows of (⟪RUL⟫) and its ferry, written by the Edit tool after ⟪PREV⟫'s rows were pruned (data/⟪ACT⟫_prune_citation.txt)
    gr = lambda repo, *a: (g(repo, *a)[1] or '').strip()   # noqa: E731
    # ### (⟪RUL⟫)(1): ⟪PREV⟫ at its weight
    cl = lines_of(p('data', '⟪PREV⟫_closing.txt'))
⟪SLOT 1⟫
    ev = lines_of(p('data', '⟪PREV⟫_events.txt'))
⟪SLOT 2⟫
    starts = [int(m.group(1)) for m in (re.match(r'^    \((\d+)\) ', l) for l in ev) if m]
⟪SLOT 3⟫
    dl = lines_of(p('data', '⟪PREV⟫_defects.txt'))
    letters = [m.group(1) for m in (re.match(r"^    \(([a-z]'*)\) ", l) for l in dl) if m]   # ### v1.34.0, (R364)(3)(viii)
⟪SLOT 4⟫
        at(lines_of(p('tools', 'standing', 'VERSION')), 1), '1')
⟪SLOT 5⟫
    src = rd(p('tools', 'b711_coeffs.py')) or ''
⟪SLOT 6⟫
    for repo_, names_ in K.DELETE:
        mg = gr(repo_, 'branch', '--merged', 'main', '--list', 'push-⟪PREV⟫-*').replace('*', '').split()
⟪SLOT 7⟫
    stc = gr('D:/relay', 'status', '--porcelain', '--', 'data/⟪PREV⟫_relay_push-⟪PREV⟫-closing_push_out.txt', 'data/⟪PREV⟫_steps.json')
⟪SLOT 8⟫
        and 'M data/⟪PREV⟫_steps.json' in stc, stc.replace(NL, ' | '), '0')
⟪SLOT 9⟫
    # ### the ferry's read-first list
⟪SLOT 10⟫
    standing_rows(text, add)
    return R


def run_numstat(repo, a, b, path):
    """(added, removed) of one file between two commits, by `git diff --numstat` inside the tool; None where unread."""
    r = subprocess.run(['git', '-C', repo, 'diff', '--numstat', a, b, '--', path], capture_output=True, text=True, encoding='utf-8', errors='replace')
    f = (r.stdout or '').split()
    return (int(f[0]), int(f[1])) if len(f) >= 2 and f[0].isdigit() and f[1].isdigit() else None


def standing_rows(text, add):
    """the citation tool reads the standing clauses by version (data/b712_rules.txt row (1)): for each version a ferry names as "standing clauses v<N>"
    outside a quotation, the bank data/standing_clauses_v<N>.txt present with its VERSION line -- v1 with its control banked AS WANTED; a version this
    act writes at step zero (v2, (⟪RUL⟫)(2)) read as TO BE WRITTEN when absent and from the bank when present."""
    import b718_standing as SC   # ### ⟪ACT⟫ carry-time repair: the shift named ⟪PREV⟫_standing, which does not exist; ⟪PREV⟫ imported b718's
    flat = re.sub(r'“[^”]*”', '', ' '.join(text.split()))
⟪SLOT 11⟫
    for v in names or [1]:
        p = os.path.join(D, 'standing_clauses_v%d.txt' % v)
        t = rd(p) or ''
        ver = re.search(r'^VERSION: (\d+)$', t, re.M)
        if v == 1:
            ctl = _jl('⟪PREV⟫_standing_control.json')
            add('ferry (standing clauses)', 'the standing clauses v1: data/standing_clauses_v1.txt', bool(t) and bool(ver) and ver.group(1) == '1' and bool(SC.parse(t)) and ctl.get('ok') is True,
                'present %s ; VERSION %s ; rows %d ; the re-assembly control AS WANTED %s' % (bool(t), ver.group(1) if ver else 'NONE', len(SC.parse(t)), ctl.get('ok')), '0')
        elif not t:
⟪SLOT 12⟫
        else:
            add('ferry (standing clauses)', 'the standing clauses v%d: data/standing_clauses_v%d.txt' % (v, v), bool(ver) and ver.group(1) == str(v), 'present ; VERSION %s' % (ver.group(1) if ver else 'NONE'), '0')


def _write(L, R, miss, clean=False):
    for n_ in ('⟪ACT⟫_citation_check.txt', '⟪ACT⟫_citation_check.json'):
        MEM.guard('⟪ACT⟫', n_, _root_exclude())
    now_ = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    # ### b727, (R337)(2), G-BRANCHES-BANKED: a re-bank keeps the first banking's time, which the arm reads against the first delete
    sys.path.append(os.path.join(T, 'standing'))
    import act as STANDING_ACT
    first_ = STANDING_ACT.first_stamp(_jl('⟪ACT⟫_citation_check.json'), now_)
    for name, data in (('⟪ACT⟫_citation_check.txt', (NL.join(L) + NL).encode('utf-8')),
                       ('⟪ACT⟫_citation_check.json', (json.dumps(dict(at=now_, first_at=first_, rows=R,
                                                                       misses=[r[1] for r in miss], clean=clean), indent=1, ensure_ascii=False) + NL).encode('utf-8'))):
        q = os.path.join(D, name)
        with open(q + '.tmp', 'wb') as fh:
            fh.write(data)
        os.replace(q + '.tmp', q)


def check(*a):
    text = C.ferry_text()
    R = rows()
    miss = [r for r in R if not r[2]]
    L = ['⟪ACT⟫ -- THE CITATION CHECK, A GATE STEP AT STEP ZERO, BEFORE ANY OTHER STEP (standing from b662; the ferry`s Component 0) (%s)' % time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), '',
         '### the source: the ruling and the ferry as pasted, read from the session transcript (%d characters, %r to %r); every cite checked at '
         'HEAD; rows are cites: where | what | OK or MISS | how | the component that cites it.' % (len(text), ANCHOR, TAIL), '']
    for where, what, ok, how, comp in R:
        L.append('  %-4s | %s | %s | %s | Component %s' % ('OK' if ok else 'MISS', where, what, how, comp))
    L += ['', '### THE MISSES, EACH RAISED TO THE AUTHOR OR ENTERED BY THE FACT CLAUSE BEFORE THE COMPONENT THAT CITES IT RUNS (none repaired silently):']
    L += ['  %s -- %s (Component %s)' % (what, how, comp) for _w, what, ok, how, comp in miss] or ['  NONE']
    # ### v1.9.0, (⟪RUL⟫)(2)(vii): a count or an object noun typed on a text the act's rows name, differing from its bank, halts the check
    SN, LN = __import__('standing.nouns', fromlist=['halts']), __import__('standing.cites', fromlist=['lean_rows']).lean_rows(text, getattr(K, 'LEAN_TREES', ()))   # ### v1.12.0, (R342)(2)(iii): every Lean path the ruling or ferry names, and a declaration beside it, against the tree at the pin
    hl = SN.halts(getattr(K, 'NOUN_ROWS', ()), lambda n: rd(os.path.join(D, n)) or '') + [r[:3] for r in LN if not r[3]]
    L += ['', '### THE TYPED COUNTS AND NOUNS AGAINST THEIR BANKS: rows %d ; THE LEAN PATHS AND THE DECLARATIONS BESIDE THEM AGAINST THE TREE: rows %d ; differing %d' % (len(getattr(K, 'NOUN_ROWS', ())), len(LN), len(hl))]
    L += ['  HALT | %s | typed %r | the bank reads %r' % h for h in hl]
    # ### v1.18.0, (⟪RUL⟫)(2)(ii): the act's banks' comparative sentences against the tables they cite (K.COMPARATIVE_BANKS, K.COMPARATIVE_ROWS); a
    # ### CONTRADICTS or an UNREAD word halts the check, before the lock
    CT = __import__('standing.cites', fromlist=['comparative_rows'])
    _rd_ = lambda n: rd(os.path.join(D, n.split('/', 1)[1] if n.startswith('data/') else n)) or ''
    crows = CT.comparative_rows(getattr(K, 'COMPARATIVE_ROWS', ()), _rd_)
    chits = [h for n in getattr(K, 'COMPARATIVE_BANKS', ()) for h in CT.comparative_hits(n, _rd_(n))]
    cun = CT.comparative_unread(chits, crows)
    chalt = [r for r in crows if r[5] != 'AGREES'] + [(b, l, w, '-', {}, 'UNREAD', 'no reading row') for b, l, w in cun]
    L += ['', '### THE COMPARATIVE SENTENCES AGAINST THE TABLES THEY CITE ((R348)(2)(ii)): banks %d, words %d, rows %d ; AGREES %d, CONTRADICTS %d, UNREAD %d' % (
        len(getattr(K, 'COMPARATIVE_BANKS', ())), len(chits), len(crows), sum(1 for r in crows if r[5] == 'AGREES'), sum(1 for r in crows if r[5] == 'CONTRADICTS'),
        sum(1 for r in chalt if r[5] == 'UNREAD'))]
    L += ['  %-11s | %s :%d | %r | %s | %s%s' % (r[5], r[0], r[1], r[2], r[3], ', '.join('%s %g' % kv for kv in list(r[4].items())[:6]) + (' ...' if len(r[4]) > 6 else ''),
                                             (' | ' + r[6]) if r[6] else '') for r in crows]
    L += ['  %-11s | %s :%d | %r | no reading row' % ('UNREAD', b, l, w) for b, l, w in cun]
    cno = [h for n in getattr(K, 'COMPARATIVE_BANKS', ()) for h in getattr(CT, 'comparative_nouns', lambda *_a: [])(n, _rd_(n))]   # ### v1.34.0, b754 (k)
    L += ['  the pattern`s words used as nouns, read apart and not halting (v1.34.0, b754 (k)): %d%s' % (len(cno), (' -- ' + ', '.join('%s :%d %r' % h for h in cno)) if cno else '')]
    # ### v1.32.0, (R362)(7)(i): every path the ruling and the ferry name, OK or NONE at HEAD, by the text alone (standing.cites.ferry_paths)
    FP = __import__('standing.cites', fromlist=['ferry_paths']).ferry_paths(text, '⟪ACT⟫', ROOT, PP)
    fn = [x for x in FP if x[2] == 'NONE']
    # ### v1.34.0, (R364) amendment row 3 (6): a bare name read by the trees (relay, PLACE-papers or both); one in neither that a (W) word row
    # ### orders reads TO BE WRITTEN with the row's clause, counted with the act's own and its clause printed
    L += ['', '### EVERY PATH THE RULING AND THE FERRY NAME, AT HEAD ((R362)(7)(i); a bare name by the trees, (R364) amendment row 3 (6)): paths %d ; OK %d ; NONE %d ; the act`s own, to be written %d ; to be written by a clause %d' % (
        len(FP), sum(1 for x in FP if x[2] == 'OK'), len(fn), sum(1 for x in FP if x[2].startswith('THE ACT')), sum(1 for x in FP if x[2].startswith('TO BE WRITTEN, ')))]
    L += ['  %-4s | %s %s%s' % ('OK' if s == 'OK' else ('NONE' if s == 'NONE' else 'OWN'), r, p, (' -- ' + s) if s.startswith('TO BE WRITTEN, ') else '') for p, r, s in FP]
    L += ['', '### ### **CITES CHECKED %d ; OK %d ; MISSES %d.**' % (len(R), len(R) - len(miss), len(miss))]
    L += ['### ### **THE FERRY`S PATHS %d ; OK %d ; NONE %d%s.**' % (len(FP), sum(1 for x in FP if x[2] == 'OK'), len(fn), (' -- ' + ', '.join(p for p, _r, _s in fn)) if fn else '')]
    clean = not hl and not chalt
    L += ['### ### **THE CHECK %s** (halts %d: Lean paths and nouns %d, comparatives %d) -- the branch deletes wait on CLEAN ((R348)(2)(iv))' % (   # ### v1.34.0, b754 (j): each printed clause by the ruling that made it
        'CLEAN' if clean else 'HALTED', len(hl) + len(chalt), len(hl), len(chalt))]
    if 'dry' in a:
        print(NL.join(L))
        return
    _write(L, R, miss, clean)
    print(NL.join(L[-(len(miss) + len(hl) + len(crows) + len(cun) + 10):]))
    if hl or chalt:
        sys.exit(3)


def ferry(*a):
    """the ferry is banked by the Write tool (data/⟪ACT⟫_ferry.txt); this route compares it with the transcript's text and runs the scan."""
    text = C.ferry_text()
    q = os.path.join(D, '⟪ACT⟫_ferry.txt')
    banked = (rd(q) or '').rstrip(NL)
    r = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(T, 'ferry_scan.py'), q], capture_output=True, cwd=ROOT)
    s = os.path.join(D, '⟪ACT⟫_ferry_scan.txt')
    MEM.guard('⟪ACT⟫', '⟪ACT⟫_ferry_scan.txt', _root_exclude())
    with open(s + '.tmp', 'wb') as fh:
        fh.write((r.stdout + r.stderr).replace(b'\r\n', b'\n'))
    os.replace(s + '.tmp', s)
    eq = banked == text.rstrip(NL)
    print('  ⟪ACT⟫_ferry.txt %d characters ; the transcript`s text %d characters ; equal %s ; ferry_scan exit %d' % (
        len(banked), len(text), eq, r.returncode))
    if not eq:
        i = next((k for k in range(min(len(banked), len(text))) if banked[k] != text[k]), min(len(banked), len(text)))
        print('  the first difference at %d: banked %r ; transcript %r' % (i, banked[i - 20:i + 40], text[i - 20:i + 40]))


# ### b706's repair of the answer checker (b705 defect (n)), carried: a token that a bank's row names as a sha256 -- the root list, a hashes
# ### bank's row, a bank line carrying "sha256" -- or that a kernel's lakefile or manifest pins as a rev, is not a commit.
_HEX8 = re.compile(r'(?<![0-9a-f])([0-9a-f]{8})(?![0-9a-f])')


def _sha_rows():
    out = {}
    for q in [os.path.join(D, 'act_roots.txt')] + sorted(glob.glob(os.path.join(D, '*.txt')), reverse=True):   # ### the later act's row named first
        t = rd(q) or ''
        if 'sha256' not in t and not q.endswith('act_roots.txt') and not q.endswith('_hashes.txt'):
            continue
        for i, l in enumerate(t.split(NL), 1):
            if 'sha256' in l or q.endswith('act_roots.txt') or q.endswith('_hashes.txt'):
                for m in re.finditer(r'(?<![0-9a-f])([0-9a-f]{64})(?![0-9a-f])', l):
                    out.setdefault(m.group(1)[:8], ('data/' + os.path.basename(q), i))
    for kd in sorted(d_ for d_ in os.listdir('D:/') if d_.startswith('SIDE-') and os.path.isdir(os.path.join('D:/', d_, '.git'))):
        for f in ('lakefile.toml', 'lakefile.lean', 'lake-manifest.json'):
            t = rd(os.path.join('D:/', kd, f)) or ''
            for i, l in enumerate(t.split(NL), 1):
                for m in re.finditer(r'(?:rev\s*=\s*"|"rev"\s*:\s*"|@\s*"|rev\s+")([0-9a-f]{40})"', l):
                    out.setdefault(m.group(1)[:8], ('%s/%s' % (kd, f), i))
    return out


def answer(needle, *a):
    """(R278)(4): b682's route, imported, with its act names pointed at ⟪ACT⟫, and b706's repair carried."""
    import b682_citation as P
    P.C.ANCHOR = P.ANCHOR = ANCHOR
    P.C.SESSION = C.SESSION
    P.C.SESSIONS_AFTER = C.SESSIONS_AFTER
    P.REPOS = tuple(P.REPOS) + tuple(r for r in (K.EF_DIR, K.LV_DIR, K.JOIN_DIR, 'D:/SIDE-archimedean', 'D:/SIDE-simplicity', 'D:/SIDE-substrate-cluster',
                                                 'D:/SIDE-window', 'D:/SIDE-effects', 'D:/SIDE-bijection', 'D:/SIDE-interfaces', 'D:/SIDE-li-map',
                                                 'D:/SIDE-kernel') if r not in P.REPOS and os.path.isdir(r))
    P.act_root_line, P.D = act_root_line, D
    P.after_root = lambda: bool(act_root_line('⟪ACT⟫'))
    shas = _sha_rows()
    base = P.C._user_texts

    def masked(*k, **kw):
        out = []
        for t in base(*k, **kw):
            if t and needle in t:
                for m in _HEX8.finditer(t):
                    h8 = m.group(1)
                    if h8 in shas:
                        print('  ### SHA256 PREFIX %s... NAMED BY %s :%d -- a root or file hash by its bank`s row, not a commit; OK, masked from the commit reading' % (h8, shas[h8][0], shas[h8][1]))
                        t = t.replace(h8, 'SHA-' + h8[:4] + '-' + h8[4:])
            out.append(t)
        return out

    P.C._user_texts = masked
    src = open(os.path.join(T, 'b682_citation.py'), encoding='utf-8').read()
    body = src[src.index('def answer(needle, *a):'):src.index("if __name__ == '__main__':")].replace('b682', '⟪ACT⟫')
    # ### (⟪RUL⟫)(2), the item repair: THE WHOLE ANSWER. b682's cut ends at the first "END" after the needle (`best.find('END', k)`, :221), which a
    # ### word carrying END (AMENDMENT, APPENDED, RECOMMENDED) ends inside: ⟪PREV⟫'s answers read 468 characters. The cut now ends at the answer's
    # ### last END (`best.rfind('END')`), the paste's own tail; the substitution printed, the route refusing where it does not apply.
    if body.count("best.find('END', k)") != 1:
        sys.exit('### b682`s CUT NOT FOUND ONCE IN ITS answer -- NOTHING CHECKED')
    body = body.replace("best.find('END', k)", "best.rfind('END')")
    # ### b727, (R337)(2), b725 event (4): the check's output in a bank of its own, named by the lock gate, never in the banks tracked at the lock
    if body.count("'⟪ACT⟫_defects.txt' if after_root() else '⟪ACT⟫_citation_check.txt'") != 1:
        sys.exit('### b682`s BANK NOT FOUND ONCE IN ITS answer -- NOTHING CHECKED')
    body = body.replace("'⟪ACT⟫_defects.txt' if after_root() else '⟪ACT⟫_citation_check.txt'", "'⟪ACT⟫_answer_check.txt'")
    body = body.replace("    open(q + '.tmp', 'wb')", "    MEM.guard('⟪ACT⟫', os.path.basename(q), ROOT_EXCLUDE)\n    open(q + '.tmp', 'wb')").replace("    miss = [r for r in rows_ if not r[2]]", "    rows_ += __import__('standing.cites', fromlist=['word_rows']).word_rows(best)\n    miss = [r for r in rows_ if not r[2]]")   # ### v1.11.0: the word's clauses, instruments and figures read too
    ns = dict(vars(P))
    ns.update(MEM=MEM, ROOT_EXCLUDE=_root_exclude())
    exec(compile(body, 'b682_citation.answer (⟪ACT⟫)', 'exec'), ns)
    ns['answer'](needle)


def replay(needle, session_id, anchor, *a):
    """`replay <needle> <session id> <anchor>`: the repair's control, print only -- b682's selection (:210-:219, the latest user text after the
    anchor carrying the needle and an answer's mark) over the named session, then its cut two ways: b682's (`best.find('END', k)`) and the
    repaired (`best.rfind('END')`); each cut's length and its last 60 characters printed; nothing written."""
    import b682_citation as P
    P.C.SESSION = 'C:/Users/echo chamber/.claude/projects/D--/%s.jsonl' % session_id
    P.C.SESSIONS_AFTER = ()
    best, seen = None, False
    for t in P.C._user_texts():
        if anchor in t:
            seen = True
        u = t.replace('\u2019', "'")
        if seen and needle in t and ("NAVIGATOR'S ANSWER" in u or "NAVIGATOR'S NOTE" in u or "AUTHOR'S" in u or 'The user answered' in u
                                     or 'user has answered' in u):
            best = t
    if best is None:
        print('  ### NO ANSWER CARRYING %r AFTER %r IN SESSION %s' % (needle, anchor, session_id))
        return
    k = best.find(needle)
    out = {}
    for label, e0 in (('b682', best.find('END', k)), ('repaired', best.rfind('END'))):
        b0 = best.rfind('BEGIN', 0, k)
        cut = best[b0:e0 + 3] if b0 >= 0 and e0 > k else best
        out[label] = cut
        print('  %-8s cut: %d characters ; ends %r' % (label, len(cut), cut[-60:]))
    print('  the whole answer %d characters ; the repaired cut equal to the text from its BEGIN to its last END: %s' % (
        len(best), out['repaired'] == best[best.rfind('BEGIN', 0, k):best.rfind('END') + 3]))
    return dict((k_, len(v)) for k_, v in out.items())


def word(needle, *a):
    """(R278)(4) on an author's word delivered as a bare BEGIN ... END paste: b694's route."""
    import b682_citation as P
    base = C._user_texts

    def marked(*k, **kw):
        return [("THE AUTHOR'S WORD " + t) if (t or '').lstrip().startswith(('BEGIN', '<pasted_content')) and 'END' in (t or '') else t
                for t in base(*k, **kw)]

    C._user_texts = marked
    P.C._user_texts = marked
    answer(needle)


if __name__ == '__main__':
    fn = {'check': check, 'ferry': ferry, 'answer': answer, 'word': word, 'replay': replay}.get(sys.argv[1] if len(sys.argv) > 1 else '')
    if fn is None:
        print('usage: ⟪ACT⟫_citation.py check [dry] | ferry | answer <needle> | word <needle> | replay <needle> <session id> <anchor>')
        sys.exit(2)
    fn(*sys.argv[2:])
