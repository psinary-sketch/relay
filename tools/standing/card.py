# -*- coding: utf-8 -*-
"""standing/card.py -- THE STATE CARD, THE RITUAL ROUTE AND THE INCREMENTAL BOUNDARY COUNT ((R382)(4) [S4], tools/standing/ v1.39.15,
b772). Written by the Write tool from the seat's draft (scratch card_draft772.py, set aside under b772 defect (v)); committed before it
runs ((R382) N2).

THE CARD (`write`): data/<act>_card.txt, at most 60 lines, written after a row: the step and its commit (the act's step bank's last row),
the relay's HEAD and origin/main and the papers' HEAD, the last boundary the seat entered, the next write and what is owed (the seat's
words), the binding rules (the hook's kinds and the rules beside them, read from the seat's file), what is not done (the ruling's holds
clause and its N1, read from the ferry bank), and the sha256 of the LF bytes of each bank the restatement rule names (the ferry, the
amendments, the author's words and answers, the step-zero, events, post-seal events, defects and misses banks, the step bank and the seat's
file; the refusals bank by its digest and its rows by kind, never its text); its last line the card's own digest over the lines above.
Above 60 lines it refuses and writes nothing. At b772 it is reached by its controls alone ((R382)(8); b772 misses (8)); its call after
each row from the one-call tool enters where (5) carries the slice.
  `read`: the card's digest recomputed -- altered or absent, the card REFUSED and every bank to be read whole; else each bank whose digest
  differs from the card's named, to be read whole, and the rest UNCHANGED.

THE BOUNDARY COUNT (`count`): tools/standing/chain.py's chain read (rows, writes lost, compaction boundaries, by its rule), made incremental:
the last count's state (the byte offset; the digests of the file's first 4096 bytes and of the 4096 before the offset; the rows; every
uuid; the rows whose parent was not yet found; the boundaries) kept in a folder of the host's temporary folder, outside data/ and tools/;
a count reads only the bytes after the offset, and the whole file where the file is shorter than the offset or either digest moved. A last
line with no line end is not counted until it is ended (chain.chain counts it); over a file whose last line is ended its reading equals
chain.chain()'s (controls K1, K2, K6, K10).

THE LINE CHECKS (`lines`): each bank's lines counted and the lines flagged by four screens, by number alone, no text printed: the papers'
folder by any of its path forms (the place read from the orders reader), a drive path within 60 characters before the folder's name, the
[Q] word (read at run time from the papers' REGISTRY heading whose line's sha256 opens 53d53060a58f6b9b, as scratch qrule760.py reads it;
held in no file and never printed), and a path under the profile (the account's folder read from the environment, or any user folder
whose name carries a space).

THE RITUAL (`ritual`): one route after a summary -- the boundary finder (every boundary of the count, and those after the last the card
entered), the chain count, the harness (tools/standing/harness.py control), the process list (lean processes, N1), the line checks over the
card's banks, the restatement after the last boundary (each assistant text record opening with '1. ' or carrying five numbered items, its
non-empty lines, numbered items and sub-lines counted as scratch rlines769.py counts them; FOUND where one opens with a numbered item and
holds ten lines or fewer, each numbered, none a sub-line) and the card read -- ending in one verdict line. CLEAR where no write is lost,
the harness reads AS WANTED, no lean process runs, the restatement is FOUND or none is owed, and the card's digest verifies; the banks the
card names to read whole are printed beside the verdict and do not withhold it.

  python -X utf8 -u tools/standing/card.py write <act> --next "<the next write>" [--owed "<item>; <item>"] [--boundary <line>]
  python -X utf8 -u tools/standing/card.py read <act>
  python -X utf8 -u tools/standing/card.py count <session>
  python -X utf8 -u tools/standing/card.py lines <act> [<relay path> ...]
  python -X utf8 -u tools/standing/card.py ritual <act> <session>
  python -X utf8 -u tools/standing/card.py controls [--bank]        (R382)(4) [S4]'s two controls and the seat's beside them
"""
import hashlib
import io
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import time

S = os.path.dirname(os.path.abspath(__file__))
T = os.path.dirname(S)
ROOT = os.path.dirname(T)
D = os.path.join(ROOT, 'data')
NL = '\n'
MAX_LINES = 60
STATE = os.path.join(tempfile.gettempdir(), 'relay_boundary_state')
HEAD_DIGEST = '53d53060a58f6b9b'
for _p in (T, S):
    if _p not in sys.path:
        sys.path.insert(0, _p)


def _utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def _version():
    try:
        return io.open(os.path.join(S, 'VERSION'), encoding='utf-8').read().strip()
    except OSError:
        return '-'


def _sha_lf(p):
    if not os.path.isfile(p):
        return 'ABSENT'
    return hashlib.sha256(open(p, 'rb').read().replace(b'\r\n', b'\n')).hexdigest()


def _git(repo, *a):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True)
    return r.stdout.decode('utf-8', 'replace').strip() if r.returncode == 0 else ''


def _rd(p):
    return io.open(p, encoding='utf-8', errors='replace').read().replace('\r', '') if os.path.isfile(p) else ''


def _pp():
    try:
        import standing.orders as OR   # the papers' place as the handoff page reads it; never printed
        return OR.PP
    except Exception:   # noqa: BLE001 -- the card names the papers NOT READ
        return None


# ================================================================ the card
def banks(act, d=None):
    """[(relay path, file path)]: the banks the restatement rule names, the refusals bank last (read by kind)."""
    d = d or D
    names = ['%s_ferry.txt', '%s_amendments.json', '%s_author_words_preseal.txt', '%s_author_words.txt', '%s_author_answers.txt',
             '%s_stepzero.txt', '%s_events.txt', '%s_events_postseal.txt', '%s_defects.txt', '%s_misses.txt', '%s_steps.json']
    out = [('data/' + n % act, os.path.join(d, n % act)) for n in names]
    out.append(('CLAUDE.md', os.path.join(os.path.dirname(d), 'CLAUDE.md')))
    out.append(('data/%s_hook_refusals.txt' % act, os.path.join(d, '%s_hook_refusals.txt' % act)))
    return out


KINDS = re.compile(r'\b(READ|PIPE|REDIR|ENV|REMOTE|SUITE|ORDER|POSTSEAL|GITWRITE|LOCKED|INPLACE|SUBJECT|BACKGROUND|SED|HASHED|ROWID|PLAINGIT|'
                   r'BYDESIGN|WLIST|COMPOSER|LIMIT)\b')


def refusal_kinds(p):
    c = {}
    for l in _rd(p).split(NL):
        m = KINDS.search(l)
        if m:
            c[m.group(1)] = c.get(m.group(1), 0) + 1
    return c


def _rules(root):
    """(the hook's kinds, the rules beside the hook, each rule's continuation lines joined to it) from the seat's file."""
    t = _rd(os.path.join(root, 'CLAUDE.md'))
    kinds = re.findall(r'(?m)^- ([A-Z]+) -- refused:', t)
    beside = t.split('## The rules beside the hook', 1)[1].split('\n## ', 1)[0] if '## The rules beside the hook' in t else ''
    rules = []
    for l in beside.split(NL):
        if l.startswith('- '):
            rules.append(l[2:].strip())
        elif l.startswith('  ') and l.strip() and rules:
            rules[-1] += ' ' + l.strip()
    return kinds, rules


def _holds(act, d):
    t = _rd(os.path.join(d, '%s_ferry.txt' % act))
    h = next((l.strip() for l in t.split(NL) if re.match(r'^\s*\(\d+\) THE DRAFT stands at ', l)), 'NO HOLDS CLAUSE IN THE FERRY')
    n1 = re.search(r'\(N1\) (.+?)(?= \(N2\)|$)', t, re.M)
    return h, n1.group(1).strip() if n1 else 'NO (N1) IN THE FERRY'


def _wrap(s, w=148):
    out, cur = [], ''
    for word in s.split(' '):
        if cur and len(cur) + len(word) + 1 > w:
            out.append(cur)
            cur = word
        else:
            cur = (cur + ' ' + word) if cur else word
    return out + ([cur] if cur else [])


def _steps(act, d):
    try:
        j = json.load(io.open(os.path.join(d, '%s_steps.json' % act), encoding='utf-8'))
    except (OSError, ValueError):
        return []
    if isinstance(j, list):
        return j
    return next((v for v in j.values() if isinstance(v, list)), []) if isinstance(j, dict) else []


def compose(act, nxt, owed, boundary=None, d=None, pp='READ'):
    d = d or D
    root = os.path.dirname(d)
    rows = _steps(act, d)
    last = rows[-1] if rows else {}
    kinds, beside = _rules(root)
    hold, n1 = _holds(act, d)
    if pp == 'READ':
        pp = _pp()
    L = ['%s -- THE STATE CARD, (R382)(4) [S4] (tools/standing/card.py, tools/standing/ %s), WRITTEN %s' % (act, _version(), _utc()),
         '## THE STEP: %s' % (('step %d: %s %s %s -- %s' % (len(rows), last.get('repo', '-'), (last.get('commit') or '-')[:8], last.get('at', '-'),
                                                             last.get('phase', '-'))) if last else 'NO STEP ROW'),
         '## THE LAST COMMITS: the relay HEAD %s, origin/main %s ; the papers HEAD %s' % (
             _git(root, 'rev-parse', 'HEAD')[:8] or '-', _git(root, 'rev-parse', 'origin/main')[:8] or '-',
             (_git(pp, 'rev-parse', 'HEAD')[:8] or '-') if pp else 'NOT READ'),
         '## THE LAST BOUNDARY ENTERED: %s' % (boundary if boundary is not None else 'NONE NAMED')]
    L += ['## THE NEXT WRITE:'] + ['  ' + x for x in _wrap(nxt or 'NONE NAMED')]
    L += ['## THE BINDING RULES: the hook`s %d kinds, each refused in its form: %s' % (len(kinds), ' '.join(kinds))]
    L += ['  ' + x for b in beside for x in _wrap(b)]
    L += ['## WHAT IS OWED:'] + (['  ' + x for o in owed for x in _wrap(o)] or ['  NONE NAMED'])
    L += ['## WHAT IS NOT DONE:'] + ['  ' + x for x in _wrap(hold)] + ['  ' + x for x in _wrap('(N1) ' + n1)]
    L += ['## THE BANKS (sha256 of the LF bytes; the refusals bank by kind, never its text):']
    for rel, p in banks(act, d):
        if rel.endswith('_hook_refusals.txt'):
            k = refusal_kinds(p)
            L.append('  %s %s rows %d: %s' % (rel, _sha_lf(p), sum(k.values()), ', '.join('%s %d' % kv for kv in sorted(k.items())) or 'NONE'))
        else:
            L.append('  %s %s' % (rel, _sha_lf(p)))
    if len(L) + 1 > MAX_LINES:
        raise ValueError('THE CARD WOULD RUN TO %d LINES, ABOVE %d -- NOT WRITTEN' % (len(L) + 1, MAX_LINES))
    L.append('## THE CARD`S DIGEST: %s' % hashlib.sha256(NL.join(L).encode('utf-8')).hexdigest())
    return L


def write(act, nxt, owed, boundary=None, d=None, pp='READ'):
    d = d or D
    L = compose(act, nxt, owed, boundary, d, pp)
    p = os.path.join(d, '%s_card.txt' % act)
    with open(p + '.tmp', 'wb') as fh:
        fh.write((NL.join(L) + NL).encode('utf-8'))
    os.replace(p + '.tmp', p)
    return L


BANK_LINE = re.compile(r'^  (\S+) ([0-9a-f]{64}|ABSENT)\b')
DIGEST_LINE = re.compile(r'^## THE CARD`S DIGEST: ([0-9a-f]{64})$')


def read(act, d=None):
    """(verdict, [banks to read whole], [unchanged], why): verdict CLEAR, READ <n> WHOLE, REFUSED or NO CARD."""
    d = d or D
    t = _rd(os.path.join(d, '%s_card.txt' % act))
    every = [rel for rel, _p in banks(act, d)]
    if not t:
        return 'NO CARD', every, [], 'no card written: every bank read whole'
    L = t.rstrip(NL).split(NL)
    m = DIGEST_LINE.match(L[-1])
    if not m or hashlib.sha256(NL.join(L[:-1]).encode('utf-8')).hexdigest() != m.group(1):
        return 'REFUSED', every, [], 'THE CARD`S DIGEST ALTERED OR ITS LINE ABSENT: the card read as none, every bank read whole'
    card = dict((mm.group(1), mm.group(2)) for mm in (BANK_LINE.match(l) for l in L[:-1]) if mm)
    whole, same = [], []
    for rel, pth in banks(act, d):
        (same if card.get(rel) == _sha_lf(pth) else whole).append(rel)
    return ('CLEAR' if not whole else 'READ %d WHOLE' % len(whole)), whole, same, 'the card`s digest verified'


def entered_boundary(act, d=None):
    m = re.search(r'(?m)^## THE LAST BOUNDARY ENTERED: (\d+)', _rd(os.path.join(d or D, '%s_card.txt' % act)))
    return int(m.group(1)) if m else 0


# ================================================================ the incremental boundary count
def _dig(path, a, b):
    with open(path, 'rb') as fh:
        fh.seek(a)
        return hashlib.sha256(fh.read(max(0, b - a))).hexdigest()


def _parse_into(st, data):
    """the complete lines of data parsed into st (rows, uuids, boundaries, rows naming a parent); the bytes consumed."""
    pos = 0
    while True:
        j = data.find(b'\n', pos)
        if j < 0:
            break
        raw = data[pos:j]
        pos = j + 1
        st['rows'] += 1
        i = st['rows']
        try:
            o = json.loads(raw.decode('utf-8', 'replace'))
        except ValueError:
            o = None
        if not o or not isinstance(o, dict):
            continue
        if o.get('uuid'):
            st['uuids'].append(o['uuid'])
        if o.get('subtype') == 'compact_boundary' and not o.get('parentUuid'):
            st['boundaries'].append([i, o.get('timestamp'), o.get('logicalParentUuid')])
        elif o.get('parentUuid'):
            st['pending'].append([i, o.get('timestamp'), o.get('type'), o['parentUuid']])
    return pos


def _state_file(path, state_dir):
    return os.path.join(state_dir, hashlib.sha256(os.path.abspath(path).replace('\\', '/').lower().encode('utf-8')).hexdigest()[:24] + '.json')


def count(path, state_dir=None):
    """dict(rows, lost [(line, ts, type)], boundaries [(line, ts, logical parent in the file)], read_bytes, whole) -- chain.chain()'s reading
    over the file's ended lines."""
    state_dir = state_dir or STATE
    sp = _state_file(path, state_dir)
    size = os.path.getsize(path)
    st = None
    if os.path.isfile(sp):
        try:
            st = json.load(io.open(sp, encoding='utf-8'))
        except ValueError:
            st = None
    whole = True
    if st and 0 < st.get('offset', 0) <= size:
        o = st['offset']
        whole = _dig(path, 0, min(4096, o)) != st.get('head') or _dig(path, max(0, o - 4096), o) != st.get('tail')
    if whole:
        st = dict(offset=0, head='', tail='', rows=0, uuids=[], boundaries=[], pending=[])
    with open(path, 'rb') as fh:
        fh.seek(st['offset'])
        data = fh.read()
    st['offset'] += _parse_into(st, data)
    o = st['offset']
    st['head'] = _dig(path, 0, min(4096, o)) if o else ''
    st['tail'] = _dig(path, max(0, o - 4096), o) if o else ''
    uu = set(st['uuids'])
    lost = [(i, ts, ty) for i, ts, ty, par in st['pending'] if par not in uu]
    st['pending'] = [x for x in st['pending'] if x[3] not in uu]   # ### a parent found is found for good; the rest read again next time
    os.makedirs(state_dir, exist_ok=True)
    with open(sp + '.tmp', 'w', encoding='utf-8') as fh:
        json.dump(st, fh)
    os.replace(sp + '.tmp', sp)
    return dict(rows=st['rows'], lost=lost, boundaries=[(i, ts, lp in uu) for i, ts, lp in st['boundaries']], read_bytes=len(data), whole=whole)


def finder(c, entered):
    """the boundaries of a count after the line the card entered."""
    return [b for b in c['boundaries'] if b[0] > entered]


# ================================================================ the line checks
SPACED = re.compile(r'users[/\\]+[^/\\\n"\']*\s[^/\\\n"\']*[/\\]', re.I)
DRIVE = re.compile(r'(?:[A-Za-z]:[\\/]|(?<![A-Za-z0-9])/[A-Za-z]/)')


def screens(pp='READ'):
    """dict(forms, tail, word, word_read, acct) -- the papers' folder, its name, the [Q] word and the account's folder, read at run time and
    never printed."""
    if pp == 'READ':
        pp = _pp()
    forms, tail, word, why = [], '', None, 'the papers` place not read'
    if pp:
        f = {pp, pp.replace('\\', '/'), pp.replace('/', '\\')}
        if len(pp) > 2 and pp[1] == ':':
            rest = pp[2:].replace('\\', '/')
            f |= {'/' + pp[0].lower() + rest, '/' + pp[0].upper() + rest, pp[0].lower() + pp[1:], pp[0].lower() + pp[1:].replace('\\', '/')}
        f |= {x.replace('\\', '\\\\') for x in list(f)}
        forms = sorted({x.lower() for x in f}, key=len, reverse=True)
        tail = os.path.basename(pp.rstrip('/\\')).lower()
        try:
            reg = io.open(os.path.join(pp, 'REGISTRY.md'), encoding='utf-8', errors='replace').read().replace('\r', '').split(NL)
            hits = [l for l in reg if hashlib.sha256(l.encode('utf-8')).hexdigest()[:16] == HEAD_DIGEST]
            m = re.match(r'^(#+)\s*\**\s*([A-Za-z][A-Za-z\-]*)', hits[0]) if len(hits) == 1 else None
            word = m.group(2).lower() if m else None
            why = 'READ' if word else 'REGISTRY lines carrying the heading`s digest %d' % len(hits)
        except OSError as e:
            why = type(e).__name__
    home = os.path.expanduser('~')
    acct = os.path.basename(home.rstrip('/\\')).lower()
    if '~' in acct:   # ### the short form: the long name from the profile variable
        acct = os.path.basename(os.environ.get('USERPROFILE', home).rstrip('/\\')).lower()
    return dict(forms=forms, tail=tail, word=word, word_read=why, acct=acct)


def screen_lines(L, sc):
    """{screen: [line numbers]} over a list of lines; nothing of a line returned."""
    out = dict(folder=[], near=[], word=[], profile=[])
    for i, l in enumerate(L, 1):
        ll = l.lower()
        if sc['forms'] and any(f in ll for f in sc['forms']):
            out['folder'].append(i)
        if sc['tail']:
            k = ll.find(sc['tail'])
            while k >= 0:
                if DRIVE.search(l[max(0, k - 60):k]):
                    out['near'].append(i)
                    break
                k = ll.find(sc['tail'], k + 1)
        if sc['word'] and sc['word'] in ll:
            out['word'].append(i)
        if (len(sc['acct']) > 2 and sc['acct'] in ll) or SPACED.search(l):
            out['profile'].append(i)
    return out


def _nums(x):
    return (', '.join(map(str, x[:20])) + (' (+%d)' % (len(x) - 20) if len(x) > 20 else '')) or 'NONE'


def lines_check(act, paths=None, d=None, sc=None):
    """[(relay path, lines or None, {screen: [lines]})] over the card's banks or the paths named."""
    d = d or D
    sc = sc or screens()
    items = [(p, os.path.join(ROOT, *p.split('/'))) for p in paths] if paths else banks(act, d)
    out = []
    for rel, p in items:
        if not os.path.isfile(p):
            out.append((rel, None, {}))
            continue
        L = io.open(p, encoding='utf-8', errors='replace').read().split(NL)
        out.append((rel, len(L), screen_lines(L, sc)))
    return out


def lines_print(rows, sc):
    L = []
    for rel, n, f in rows:
        if n is None:
            L.append('  %s: ABSENT' % rel)
        else:
            L.append('  %s: lines %d ; the folder at %s ; a drive path near its name at %s ; the [Q] word at %s ; a profile path at %s' % (
                rel, n, _nums(f['folder']), _nums(f['near']), _nums(f['word']), _nums(f['profile'])))
    L.append('  the [Q] word`s screen: %s' % ('READ (never printed)' if sc['word'] else 'NOT READ -- ' + sc['word_read']))
    return L


# ================================================================ the restatement and the process list
RNUM = re.compile(r'^\d+\.\s')
RSUB = re.compile(r'^(\s+([-*]|\d+\.)\s|[-*]\s)')


def rcounts(text):
    ls = [l for l in text.split(NL) if l.strip()]
    return len(ls), sum(1 for l in ls if RNUM.match(l)), sum(1 for l in ls if RSUB.match(l))


def restatements(path, after):
    """[(line, ts, lines, numbered, sub-lines, opens)] for the assistant text records after the line opening with '1. ' or carrying five
    numbered items (scratch rlines769.py's selection); counts only."""
    out = []
    with io.open(path, encoding='utf-8', errors='replace') as fh:
        for i, raw in enumerate(fh, 1):
            if i <= after:
                continue
            try:
                rec = json.loads(raw)
            except ValueError:
                continue
            if not isinstance(rec, dict) or rec.get('type') != 'assistant':
                continue
            cont = (rec.get('message') or {}).get('content')
            if not isinstance(cont, list):
                continue
            for item in cont:
                t = (item.get('text') or '') if isinstance(item, dict) and item.get('type') == 'text' else ''
                opens = t.lstrip().startswith('1. ')
                if t and (opens or rcounts(t)[1] >= 5):
                    out.append((i, rec.get('timestamp')) + rcounts(t) + (opens,))
    return out


def good(r):
    return r[5] and r[2] <= 10 and r[3] == r[2] and r[4] == 0


def lean_processes():
    r = subprocess.run(['tasklist', '/FO', 'CSV', '/NH'], capture_output=True)
    names = [l.split('","')[0].strip('"').lower() for l in r.stdout.decode('utf-8', 'replace').splitlines() if l.strip()]
    return [n for n in names if n.startswith('lean') or n.startswith('lake')]


# ================================================================ the ritual
def ritual(act, sid, d=None, path=None, state_dir=None):
    import chain as CH
    import harness as HA
    d = d or D
    path = path or CH.path_of(sid)
    c = count(path, state_dir)
    entered = entered_boundary(act, d)
    after = finder(c, entered)
    last = c['boundaries'][-1][0] if c['boundaries'] else 0
    rs = restatements(path, last) if last else []
    gd = [r for r in rs if good(r)]
    hl, ok_h = HA.control(sid)
    lean = lean_processes()
    sc = screens()
    lc = lines_check(act, d=d, sc=sc)
    flagged = sum(len(v) for _r, n, f in lc if n is not None for v in f.values())
    cv, whole, same, why = read(act, d)
    L = ['### THE BOUNDARY FINDER: boundaries %d ; after the last the card entered (:%d) %d: %s' % (
        len(c['boundaries']), entered, len(after), ', '.join(':%d %s' % (b[0], b[1]) for b in after) or 'NONE'),
         '### THE CHAIN COUNT (incremental, %s): rows %d ; writes lost %d%s ; bytes read %d' % (
             'THE WHOLE FILE' if c['whole'] else 'FROM THE LAST OFFSET', c['rows'], len(c['lost']),
             (' (%s)' % ', '.join(':%d' % x[0] for x in c['lost'][:10])) if c['lost'] else '', c['read_bytes']),
         '### THE HARNESS: %s' % (hl[-1] if hl else 'NO LINE'),
         '### THE PROCESS LIST: lean processes %d%s' % (len(lean), (' (%s)' % ', '.join(lean)) if lean else '')]
    L += ['### THE LINE CHECKS over the card`s banks:'] + lines_print(lc, sc)
    L.append('### THE RESTATEMENT AFTER THE LAST BOUNDARY (:%d): records %d ; FOUND (opening with a numbered item, ten lines or fewer, each '
             'numbered, no sub-line) %d%s' % (last, len(rs), len(gd), (' ; the first found at :%d %s, lines %d, numbered %d, sub-lines %d' % gd[0][:5])
                                              if gd else ''))
    L.append('### THE CARD: %s (%s) ; to read whole: %s' % (cv, why, ', '.join(whole) or 'NONE'))
    rstate = 'FOUND' if gd else ('NONE OWED' if not last else 'NOT FOUND')
    clear = not c['lost'] and ok_h and not lean and rstate != 'NOT FOUND' and cv in ('CLEAR',) + tuple('READ %d WHOLE' % k for k in range(1, 40))
    L.append('### ### **THE RITUAL: %s ; BOUNDARIES %d, AFTER THE CARD`S %d ; LOST %d ; HARNESS %s ; LEAN %d ; LINES FLAGGED %d ; RESTATEMENT %s ; '
             'THE CARD %s.**' % ('CLEAR' if clear else 'NOT CLEAR', len(c['boundaries']), len(after), len(c['lost']),
                                 'AS WANTED' if ok_h else 'NOT AS WANTED', len(lean), flagged, rstate, cv))
    return clear, L


# ================================================================ the controls
def _rm(p):
    def onerr(fn, q, _e):
        os.chmod(q, stat.S_IWRITE)
        fn(q)
    if os.path.isdir(p):
        shutil.rmtree(p, onerror=onerr)


def _row(**k):
    return json.dumps(k) + NL


def _same(c, ch):
    return c['rows'] == ch['rows'] and [tuple(x) for x in c['lost']] == [tuple(x) for x in ch['lost']] and \
        [tuple(x) for x in c['boundaries']] == [tuple(x) for x in ch['boundaries']]


def controls():
    import chain as CH
    base = tempfile.mkdtemp(prefix='relay_card_controls_')
    out, out_l = [], []

    def put(name, ok, det):
        out.append((name, bool(ok), det))
    try:
        sdir = os.path.join(base, 'state')
        tp = os.path.join(base, 'session.jsonl')
        with open(tp, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(_row(uuid='a1', type='user', timestamp='2026-01-01T00:00:01Z') + _row(uuid='a2', parentUuid='a1', type='assistant') +
                     _row(uuid='a3', parentUuid='zz', type='user', timestamp='2026-01-01T00:00:03Z') +
                     _row(type='system', subtype='compact_boundary', uuid='b1', parentUuid=None, logicalParentUuid='a2', timestamp='2026-01-01T00:00:04Z') +
                     _row(uuid='a5', parentUuid='b1', type='user') + 'not a json row' + NL)
        c1, h1 = count(tp, sdir), CH.chain(tp)
        more = _row(uuid='a7', parentUuid='a8', type='assistant') + _row(uuid='a8', parentUuid='a5', type='user')
        with open(tp, 'a', encoding='utf-8', newline='\n') as fh:
            fh.write(more)
        c2, h2 = count(tp, sdir), CH.chain(tp)
        put('K1 the incremental count equals chain.chain() at the first read (the whole file) and after two rows appended (read from the last '
            'offset, the appended bytes alone; a row whose parent comes after it not counted lost)',
            _same(c1, h1) and c1['whole'] and _same(c2, h2) and not c2['whole'] and c2['read_bytes'] == len(more.encode('utf-8')) and
            [x[0] for x in c2['lost']] == [3],
            'rows %d and %d ; lost %s and %s ; the second read %s, %d bytes of %d appended ; equal %s and %s' % (
                c1['rows'], c2['rows'], [x[0] for x in c1['lost']], [x[0] for x in c2['lost']], 'WHOLE' if c2['whole'] else 'FROM THE OFFSET',
                c2['read_bytes'], len(more.encode('utf-8')), _same(c1, h1), _same(c2, h2)))
        # ### K2, the ruling's: a planted boundary counted
        d0 = os.path.join(base, 'data')
        os.makedirs(d0)
        write('b000', 'the planted next write', [], boundary=c2['boundaries'][-1][0], d=d0, pp=None)
        plant = _row(type='system', subtype='compact_boundary', uuid='b2', parentUuid=None, logicalParentUuid='a8', timestamp='2026-01-01T00:00:09Z') + \
            _row(uuid='a10', parentUuid='b2', type='user')
        with open(tp, 'a', encoding='utf-8', newline='\n') as fh:
            fh.write(plant)
        c3, h3 = count(tp, sdir), CH.chain(tp)
        aft = finder(c3, entered_boundary('b000', d0))
        put('K2 (R382)(4) [S4]: A PLANTED BOUNDARY IS COUNTED -- the incremental count reads it from the last offset at its line, equal to '
            'chain.chain(), and the finder names it as the one boundary after the card`s',
            len(c3['boundaries']) == len(c2['boundaries']) + 1 and c3['boundaries'][-1][0] == 9 and not c3['whole'] and _same(c3, h3) and
            [b[0] for b in aft] == [9],
            'boundaries %d then %d, the planted at :%s (chain.chain: %s) ; read %s ; the card entered :%d, the finder after it %s' % (
                len(c2['boundaries']), len(c3['boundaries']), c3['boundaries'][-1][0], [b[0] for b in h3['boundaries']],
                'WHOLE' if c3['whole'] else 'FROM THE OFFSET', entered_boundary('b000', d0), [b[0] for b in aft]))
        # ### K3, the ruling's: a card whose digest is altered refuses
        cp = os.path.join(d0, 'b000_card.txt')
        with open(os.path.join(d0, 'b000_events.txt'), 'w', encoding='utf-8') as fh:
            fh.write('a planted events bank\n')
        write('b000', 'the planted next write', ['one owed item'], boundary=4, d=d0, pp=None)
        v0 = read('b000', d0)
        good_card = _rd(cp)
        bad = good_card.replace('  data/b000_events.txt ' + _sha_lf(os.path.join(d0, 'b000_events.txt')), '  data/b000_events.txt ' + '0' * 64, 1)
        with open(cp, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(bad)
        v1 = read('b000', d0)
        nodig = NL.join(l for l in good_card.split(NL) if not l.startswith('## THE CARD`S DIGEST')) + NL
        with open(cp, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(nodig)
        v2 = read('b000', d0)
        put('K3 (R382)(4) [S4]: A CARD WHOSE DIGEST IS ALTERED REFUSES -- a bank`s digest in the card changed: REFUSED, every bank to be read '
            'whole; the card`s digest line taken out: REFUSED',
            bad != good_card and v0[0] == 'CLEAR' and v1[0] == 'REFUSED' and len(v1[1]) == len(banks('b000', d0)) and v2[0] == 'REFUSED',
            'the card as written %s ; altered %s (to read whole %d of %d) ; without its digest line %s' % (
                v0[0], v1[0], len(v1[1]), len(banks('b000', d0)), v2[0]))
        # ### K4: the card read names the bank that moved, and that bank alone
        with open(cp, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(good_card)
        with open(os.path.join(d0, 'b000_events.txt'), 'a', encoding='utf-8') as fh:
            fh.write('a row added after the card\n')
        v3 = read('b000', d0)
        put('K4 a bank written after the card: that bank alone named to read whole, the rest UNCHANGED',
            v3[0] == 'READ 1 WHOLE' and v3[1] == ['data/b000_events.txt'] and len(v3[2]) == len(banks('b000', d0)) - 1,
            '%s: %s ; unchanged %d' % (v3[0], v3[1], len(v3[2])))
        # ### K5: above 60 lines the card refuses and writes nothing
        before = _rd(cp)
        try:
            write('b000', 'the planted next write', ['owed item %d' % k for k in range(40)], d=d0, pp=None)
            refused = False
        except ValueError as e:
            refused = 'ABOVE 60' in str(e)
        put('K5 a card that would run above 60 lines refuses and writes nothing', refused and _rd(cp) == before,
            'refused %s ; the card unmoved %s' % (refused, _rd(cp) == before))
        # ### K6: the opening rewritten: the whole file read again, equal
        t = open(tp, 'rb').read()
        with open(tp, 'wb') as fh:
            fh.write(t.replace(b'"a1"', b'"A1"', 1).replace(b'"parentUuid": "a1"', b'"parentUuid": "A1"', 1))
        c4, h4 = count(tp, sdir), CH.chain(tp)
        put('K6 the file`s opening rewritten: the whole file read again, equal to chain.chain()', c4['whole'] and _same(c4, h4),
            'read %s ; rows %d ; equal %s' % ('WHOLE' if c4['whole'] else 'FROM THE OFFSET', c4['rows'], _same(c4, h4)))
        # ### K10: a last line with no line end is not counted until ended (chain.chain counts it)
        part = _row(uuid='a11', parentUuid='a10', type='assistant')
        with open(tp, 'a', encoding='utf-8', newline='\n') as fh:
            fh.write(part[:-1])
        c5, h5 = count(tp, sdir), CH.chain(tp)
        with open(tp, 'a', encoding='utf-8', newline='\n') as fh:
            fh.write(NL)
        c6, h6 = count(tp, sdir), CH.chain(tp)
        put('K10 a last line with no line end: not counted by the incremental count, counted by chain.chain(); once ended, equal',
            c5['rows'] == h5['rows'] - 1 and _same(c6, h6) and not c6['whole'],
            'rows %d against chain`s %d ; ended %d against %d, equal %s' % (c5['rows'], h5['rows'], c6['rows'], h6['rows'], _same(c6, h6)))
        # ### K7: the restatement's line check, rlines769's two plants
        rp = os.path.join(base, 'restate.jsonl')
        plain = NL.join('%d. item %d' % (i, i) for i in range(1, 11))
        nested = NL.join(['1. a', '2. b', '3. c', '4. d', '5. e', '6. f:', '   - x', '   - y', '   - z', '   - w', '7. g', '8. h', '9. i', '10. j'])
        with open(rp, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(_row(uuid='r1', type='user') + _row(type='system', subtype='compact_boundary', uuid='rb', parentUuid=None, logicalParentUuid='r1') +
                     _row(uuid='r3', parentUuid='rb', type='assistant', message=dict(content=[dict(type='text', text=nested)])) +
                     _row(uuid='r4', parentUuid='r3', type='assistant', message=dict(content=[dict(type='text', text='a status line')])) +
                     _row(uuid='r5', parentUuid='r4', type='assistant', message=dict(content=[dict(type='text', text=plain)])))
        rs = restatements(rp, 2)
        put('K7 the restatement`s line check: the plain plant (10, 10, 0) FOUND, the nested plant (14, 10, 4) not, a status line not read as one',
            [(r[0], r[2], r[3], r[4], good(r)) for r in rs] == [(3, 14, 10, 4, False), (5, 10, 10, 0, True)],
            ', '.join(':%d lines %d numbered %d sub-lines %d %s' % (r[0], r[2], r[3], r[4], 'FOUND' if good(r) else 'NOT') for r in rs))
        # ### K8: the line checks, planted in memory; nothing of a line printed
        sc = screens()
        acct = sc['acct']
        plants = ['a clean line', 'the papers at ' + (sc['forms'][-1] if sc['forms'] else '-') + '/x', 'X:/somewhere/' + sc['tail'],
                  'the rule word ' + (sc['word'] or '-'), 'c:/users/' + acct + '/x', 'C:/Users/Some' + chr(32) + 'One/x', 'another clean line']
        f = screen_lines(plants, sc)
        put('K8 the line checks: the papers` folder (its own form a drive path near its name too), a drive path near its name, the [Q] word and '
            'two paths under the profile each flagged at its own line, the clean lines at none (the plants in memory, never written, never printed)',
            bool(sc['forms']) and sc['word'] is not None and f['folder'] == [2] and f['near'] == [2, 3] and f['word'] == [4] and f['profile'] == [5, 6]
            and 1 not in sum(f.values(), []) and 7 not in sum(f.values(), []),
            'the folder at %s ; near at %s ; the word at %s (its screen %s) ; the profile at %s' % (
                f['folder'], f['near'], f['word'], 'READ' if sc['word'] else sc['word_read'], f['profile']))
        # ### K9: the ritual over this act's live session, the card in a temporary folder
        cur = json.load(io.open(os.path.join(D, 'act_current.json'), encoding='utf-8'))
        sid = cur.get('session')
        lp = CH.path_of(sid)
        d1 = os.path.join(base, 'live', 'data')
        os.makedirs(d1)
        live = count(lp, os.path.join(base, 'livestate'))
        write(cur.get('act'), 'the planted next write', [], boundary=live['boundaries'][-1][0] if live['boundaries'] else 0, d=d1, pp=None)
        ok9, L9 = ritual(cur.get('act'), sid, d=d1, path=lp, state_dir=os.path.join(base, 'livestate'))
        verdicts = [l for l in L9 if l.startswith('### ### **THE RITUAL:')]
        put('K9 the ritual over this act`s live session (the card in a temporary folder): one verdict line, the last ; the incremental count read '
            'from its last offset ; CLEAR', len(verdicts) == 1 and L9[-1] == verdicts[0] and 'FROM THE LAST OFFSET' in L9[1] and ok9,
            verdicts[0][len('### ### **'):-3] if verdicts else 'NO VERDICT LINE')
        out_l = L9
    finally:
        _rm(base)
    return out, out_l, not os.path.exists(base)


def _cur_act():
    try:
        return json.load(io.open(os.path.join(D, 'act_current.json'), encoding='utf-8'))['act']
    except (OSError, ValueError, KeyError):
        return 'b000'


def main(argv):
    bank = '--bank' in argv
    argv = [a for a in argv if a != '--bank']

    def opt(k):
        return argv[argv.index(k) + 1] if k in argv and argv.index(k) + 1 < len(argv) else None
    if argv[:1] == ['write'] and len(argv) >= 2:
        owed = [x.strip() for x in (opt('--owed') or '').split(';') if x.strip()]
        b = opt('--boundary')
        try:
            L = write(argv[1], opt('--next'), owed, int(b) if b else None)
        except ValueError as e:
            print('### ' + str(e))
            return 1
        print(NL.join(L))
        print('written data/%s_card.txt (%d lines)' % (argv[1], len(L)))
        return 0
    if argv[:1] == ['read'] and len(argv) == 2:
        v, whole, same, why = read(argv[1])
        print('### THE CARD: %s (%s)' % (v, why))
        print('  to read whole: %s' % (', '.join(whole) or 'NONE'))
        print('  unchanged: %s' % (', '.join(same) or 'NONE'))
        return 0 if v not in ('REFUSED', 'NO CARD') else 1
    if argv[:1] == ['count'] and len(argv) == 2:
        import chain as CH
        c = count(CH.path_of(argv[1]))
        print('### THE CHAIN COUNT (incremental, %s), session %s: ROWS %d ; WRITES LOST %d ; COMPACTION BOUNDARIES %d ; bytes read %d' % (
            'THE WHOLE FILE' if c['whole'] else 'FROM THE LAST OFFSET', argv[1][:8], c['rows'], len(c['lost']), len(c['boundaries']), c['read_bytes']))
        print(NL.join('   LOST :%d %s %s' % x for x in c['lost']))
        print(NL.join('   BOUNDARY :%d %s logical parent in the file %s' % x for x in c['boundaries']))
        return 0
    if argv[:1] == ['lines'] and len(argv) >= 2:
        sc = screens()
        print(NL.join(lines_print(lines_check(argv[1], argv[2:] or None, sc=sc), sc)))
        return 0
    if argv[:1] == ['ritual'] and len(argv) == 3:
        ok, L = ritual(argv[1], argv[2])
        print(NL.join(L))
        return 0 if ok else 1
    if argv[:1] == ['controls']:
        rows, L9, removed = controls()
        act = _cur_act()
        L = ['%s -- THE CONTROLS OF THE STATE CARD, THE RITUAL AND THE INCREMENTAL COUNT, (R382)(4) [S4] (tools/standing/card.py, tools/standing/ %s, '
             '%s)' % (act, _version(), _utc()), '',
             '### planted in a temporary folder of the host`s, removed; the line checks` plants held in memory; K2 and K3 are the ruling`s controls.', '']
        for n, ok, det in rows:
            L += ['## %s: %s' % (n, 'AS WANTED' if ok else 'NOT AS WANTED'), '  ' + det, '']
        L += ['## K9`S RITUAL, AS IT PRINTED:'] + ['  ' + l for l in L9] + ['']
        L += ['## THE TEMPORARY FOLDER REMOVED: %s' % ('AS WANTED' if removed else 'NOT AS WANTED'), '']
        n_ok = sum(1 for r in rows if r[1]) + (1 if removed else 0)
        L.append('### ### **THE CARD`S CONTROLS : %d OF %d AS WANTED.**' % (n_ok, len(rows) + 1))
        print(NL.join(L))
        if bank:
            for rel, body in (('data/%s_s4_controls.txt' % act, NL.join(L) + NL), ('data/%s_s4_controls.json' % act, json.dumps(dict(
                    version=_version(), rows=[dict(name=n, as_wanted=ok, detail=det) for n, ok, det in rows], removed=removed, ritual=L9),
                    ensure_ascii=False, indent=1) + NL)):
                p = os.path.join(ROOT, *rel.split('/'))
                with open(p + '.tmp', 'wb') as fh:
                    fh.write(body.encode('utf-8'))
                os.replace(p + '.tmp', p)
            print('written data/%s_s4_controls.txt and .json' % act)
        return 0 if n_ok == len(rows) + 1 else 1
    sys.exit(__doc__)


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    sys.exit(main(sys.argv[1:]))
