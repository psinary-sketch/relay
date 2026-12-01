# -*- coding: utf-8 -*-
"""standing/chain.py -- v1.33.0, (R363)(7)(iii), b752 events (6): THE CHAIN READ AND THE ANSWER READ FROM THE BLOB ROW.

THE CHAIN READ (from the hold's script, read and rewritten in the standing form): for a session's transcript, every row naming a parent
(parentUuid) that no row of the file holds, by line and time. A compaction boundary is told apart by this rule: a row of subtype
compact_boundary carries no parentUuid and a logicalParentUuid; it is a BOUNDARY, never counted as an absent parent, and it is printed with
whether its logical parent stands in the file. A row naming an absent parent is a WRITE LOST (the row it names was never written or was lost
before the file was read), whatever its type. Run at step zero, before the answers route's dry and before the lock; a row it finds after the
act's opening row is an event, and the answers and author-words routes print its count beside what they bank.

THE BLOB ANSWER: where a put's call (AskUserQuestion) has no ordinary result row (a user row's tool_result) and an api-request-blob row of
the transcript carries a tool_result for that call, the answer is read from that row, marked READ FROM THE api-request-blob ROW with its
line. b752's root answer: call toolu_01A9s3DA... at :10971, its user row :10972 naming a parent the file does not hold and carrying no
answer, the answer in the blob row :11286. No past bank is rewritten by it.

  chain(path) -> dict(rows, lost=[(line, ts, type)], boundaries=[(line, ts, logical_in_file)])      ABSENT path: SystemExit printing ABSENT
  blob_results(path, ids) -> {id: (line, text)}
  fill(lines, blob) -> (lines, filled)        the composed answers lines, each `### NO RESULT` of a call the blob row answers replaced, marked

  python -X utf8 -u tools/standing/chain.py read <session id> [<session id> ...]
  python -X utf8 -u tools/standing/chain.py control
  python -X utf8 -u tools/standing/chain.py sessions          the act's sessions in chain order, each session's chain read from its line

v1.34.1, b754 amendment row 4 (2): THE ACT'S SESSIONS IN CHAIN ORDER. The close's reads (tools/standing/v1330.py :149, :220;
tools/standing/append.py :46) took data/act_current.json's one session id; b754 runs in three: 5a4228ab, where (R364) was delivered, then
b4958cff and 11d67961. They read the chain (R364)(3)(xxii) orders for the ferry reader: the session the ruling was delivered in, from the
delivery's line, then each session after it, as the act's worklist names them (SESSION_ID, SESSIONS_AFTER; b671's form), read by literal
parse and never imported.
  act_sessions(act=None) -> [(session id, from line)]      delivery_line(path, anchor, tail) -> line or None
  store_reads(sessions, prev_sid) -> (ok, lines)          store_read over the chain, each session beside the one before it
"""
import io
import json
import os
import re
import sys

PROJ = 'C:/Users/echo chamber/.claude/projects/D--'
RELAY = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
B752 ='43048615-75cd-4480-bfa6-362a3c13092b'
B752_LOST = (10972, 12569, 12570, 12571, 12572, 12573, 12892, 12903, 12904)


def path_of(sid, proj=PROJ):
    p = '%s/%s.jsonl' % (proj, sid)
    if not os.path.isfile(p):
        raise SystemExit('### ABSENT: session %s -- no transcript at %s; NOTHING READ' % (sid, p))
    return p


def _rows(path):
    for i, raw in enumerate(io.open(path, encoding='utf-8', errors='replace'), 1):
        try:
            yield i, json.loads(raw)
        except ValueError:
            yield i, None


def chain(path):
    rows = list(_rows(path))
    uu = set(o.get('uuid') for _i, o in rows if o and o.get('uuid'))
    lost, bounds = [], []
    for i, o in rows:
        if not o:
            continue
        if o.get('subtype') == 'compact_boundary' and not o.get('parentUuid'):
            bounds.append((i, o.get('timestamp'), o.get('logicalParentUuid') in uu))
            continue
        if o.get('parentUuid') and o['parentUuid'] not in uu:
            lost.append((i, o.get('timestamp'), o.get('type')))
    return dict(rows=len(rows), lost=lost, boundaries=bounds)


def lines(sid, r, after=None):
    """the print: the counts, every lost row, every boundary; with after (a line), the rows past it counted apart (each an event)."""
    late = [x for x in r['lost'] if after is not None and x[0] > after]
    L = ['### THE CHAIN READ, session %s: ROWS %d ; WRITES LOST (a parent no row holds) %d%s ; COMPACTION BOUNDARIES %d (a boundary carries no parent '
         'and a logical parent; never counted lost)' % (sid[:8], r['rows'], len(r['lost']), (' ; AFTER LINE %d: %d' % (after, len(late))) if after is not None else '',
                                                        len(r['boundaries']))]
    L += ['   LOST :%d %s %s' % x for x in r['lost']]
    L += ['   BOUNDARY :%d %s logical parent in the file %s' % x for x in r['boundaries']]
    return L


def blob_results(path, ids):
    ids, out = set(ids), {}
    for i, o in _rows(path):
        if not o or o.get('type') != 'api-request-blob':
            continue
        for c in (o.get('message') or {}).get('content') or []:
            if isinstance(c, dict) and c.get('type') == 'tool_result' and c.get('tool_use_id') in ids and c['tool_use_id'] not in out:
                t = c.get('content')
                out[c['tool_use_id']] = (i, ''.join(x.get('text', '') for x in t if isinstance(x, dict)) if isinstance(t, list) else (t or ''))
    return out


CALL = re.compile(r'^### CALL tool-use id (\S+) ')
NONE = re.compile(r'^RESULT \(transcript line None(?:, None)?\): ### NO RESULT$')


def fill(lines_, blob):
    out, cur, filled = [], None, []
    for l in lines_:
        m = CALL.match(l)
        if m:
            cur = m.group(1)
        if cur in blob and NONE.match(l):
            ln, t = blob[cur]
            out.append('RESULT (READ FROM THE api-request-blob ROW, transcript line %d; no ordinary result row): %s' % (ln, t))
            filled.append((cur, ln))
            continue
        out.append(l)
    return out, filled


def unanswered(path):
    """the AskUserQuestion call ids of the file's assistant rows that no user row's tool_result answers."""
    asks, done = [], set()
    for _i, o in _rows(path):
        if not o:
            continue
        for c in (o.get('message') or {}).get('content') or [] if isinstance((o.get('message') or {}).get('content'), list) else []:
            if isinstance(c, dict) and c.get('type') == 'tool_use' and c.get('name') == 'AskUserQuestion' and o.get('type') == 'assistant':
                asks.append(c['id'])
            if isinstance(c, dict) and c.get('type') == 'tool_result' and o.get('type') == 'user':
                done.add(c.get('tool_use_id'))
    return [a for a in asks if a not in done]


def _version(path):
    """the harness version the transcript's last row carrying one names; '-' where none."""
    v = '-'
    for _i, o in _rows(path):
        if o and o.get('version'):
            v = o['version']
    return v


def models(path):
    """[(model, assistant rows, first line, first time)] in the order the transcript's assistant rows first name each: the seat's model beside
    the harness's version (the author's word of 2026-11-11, b753 events (3)); a model beyond the ones an act expects is a fallback, an event."""
    out, at = {}, []
    for i, o in _rows(path):
        if o and o.get('type') == 'assistant':
            m = (o.get('message') or {}).get('model') or '?'
            if m.startswith('<'):   # ### the harness's own synthetic rows name no model
                continue
            if m not in out:
                out[m] = [0, i, o.get('timestamp')]
                at.append(m)
            out[m][0] += 1
    return [(m, out[m][0], out[m][1], out[m][2]) for m in at]


def store_read(sid, prev_sid=None, proj=PROJ, store='D:/claude-store/projects-D--', settings='C:/Users/echo chamber/.claude/settings.json'):
    """v1.33.0, (R363)(7)(viii), at step zero: the retention setting; the projects path, a junction or not, with its target; this session's
    transcript by both paths at one size; the harness's version beside the previous session's. (ok, lines): ok where the setting reads 3650,
    the path is a junction to the store and both sizes agree."""
    try:
        ret = json.load(io.open(settings, encoding='utf-8')).get('cleanupPeriodDays')
    except (OSError, ValueError):
        ret = 'UNREADABLE'
    real = os.path.realpath(proj).replace('\\', '/')
    junction = real.lower() != proj.lower()
    a, b = path_of(sid, proj), '%s/%s.jsonl' % (store, sid)
    sa, sb = os.path.getsize(a), (os.path.getsize(b) if os.path.isfile(b) else None)
    v, pv = _version(a), (_version(path_of(prev_sid, proj)) if prev_sid else '-')
    ms = ', '.join('%s (%d rows from :%d, %s)' % x for x in models(a)) or '-'
    pm = (', '.join('%s (%d rows)' % x[:2] for x in models(path_of(prev_sid, proj))) or '-') if prev_sid else '-'
    ok = ret == 3650 and junction and real.lower() == store.lower() and sa == sb
    return ok, ['### THE STORE READ ((R363)(7)(viii)): retention %s days ; the projects path %s%s ; session %s by both paths %s and %s bytes%s ; '
                'the harness %s, the model %s ; the previous session the harness %s, the model %s ; %s' % (
                    ret, 'A JUNCTION TO ' if junction else '### NOT A JUNCTION, ', real, sid[:8], sa, sb, '' if sa == sb else ' ### DIFFERING', v, ms, pv, pm,
                    'AS WANTED' if ok else '### NOT AS WANTED')]


def route_fill(lines_, sids, proj=PROJ):
    """for the answers route: the composed lines filled from the blob rows of the act's sessions, and the note it prints -- each session's
    chain count (writes lost) beside what it banks. A session absent prints ABSENT and stops the route (path_of)."""
    out, notes = list(lines_), []
    for s in sids:
        p = path_of(s, proj)
        out, filled = fill(out, blob_results(p, unanswered(p)))
        r = chain(p)
        notes.append('%s: writes lost %d, answers read from the blob row %d %s' % (s[:8], len(r['lost']), len(filled), filled or ''))
    return out, '  the chain read beside the bank ((R363)(7)(iii)): ' + ' ; '.join(notes)


# ### v1.34.1, b754 amendment row 4 (2): THE ACT'S SESSIONS IN CHAIN ORDER (the docstring above).
def _consts(src, names):
    """the module-level assignments of `names` in a worklist's source, by literal parse; the module is never imported."""
    import ast
    out = {}
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name) and node.targets[0].id in names:
            out[node.targets[0].id] = ast.literal_eval(node.value)
    return out


def delivery_line(path, anchor, tail):
    """the transcript line of the last user text one of whose lines is the anchor and nothing else and a later line the tail and nothing else
    (tools/b677_citation.py delivery(), (R364)(3)(xxii)); None where no user text of the file is a delivery."""
    last = None
    for i, o in _rows(path):
        if not o or o.get('type') != 'user' or o.get('isCompactSummary'):
            continue
        cs = (o.get('message') or {}).get('content')
        for t in ([cs] if isinstance(cs, str) else [c.get('text', '') for c in (cs or []) if isinstance(c, dict) and c.get('type') == 'text']):
            L = [x.strip() for x in (t or '').replace('\r', '').split('\n')]
            if anchor in L and tail in L[L.index(anchor) + 1:]:
                last = i
    return last


PASTED = re.compile(r'(?s)^\s*<pasted_content[^>]*>\s*(.*?)\s*</pasted_content[^>]*>\s*$')


def word_line(path, anchor, digest):
    """v1.40.0, (R384), b774 defect (a): THE RULING DELIVERED AS A FILE. The transcript line of the last user text (the host's pasted-content
    element stripped) whose text opens with the anchor and names `digest`, the opening (16 hex) of the ferry bank's sha256 -- the author's word
    that delivers the ruling as a file and names it by its digest, ratifying it as if pasted; None where none, or where either is empty."""
    if not anchor or not digest:
        return None
    last = None
    for i, o in _rows(path):
        if not o or o.get('type') != 'user' or o.get('isCompactSummary'):
            continue
        cs = (o.get('message') or {}).get('content')
        for t in ([cs] if isinstance(cs, str) else [c.get('text', '') for c in (cs or []) if isinstance(c, dict) and c.get('type') == 'text']):
            t = PASTED.sub(r'\1', (t or '').replace('\r', '')).lstrip()
            if t.startswith(anchor) and digest in t:
                last = i
    return last


def ferry_digest(cur, relay=RELAY):
    """the opening (16 hex) of the sha256 of the ferry bank data/act_current.json names (`ferry`, read as LF bytes), or None where it names
    none or the bank is absent."""
    import hashlib
    rel = (cur or {}).get('ferry')
    p = os.path.join(relay, *rel.split('/')) if rel else None
    if not p or not os.path.exists(p):
        return None
    with open(p, 'rb') as fh:
        return hashlib.sha256(fh.read().replace(b'\r\n', b'\n')).hexdigest()[:16]


def ferry_reader(C, K, relay=RELAY, proj=PROJ):
    """v1.40.0, (R384), b774 defect (a): THE CITATION TOOL'S FERRY READER (tools/standing/fold/citation.tpl, its line installing it). b677's
    reader (C.ferry_text) takes the ruling from a user text holding its opening and closing markers each alone on a line; a ruling delivered as
    a file stands in no user text. Returned: a reader that tries b677's first and, where no user text is a delivery, takes the author's word
    delivering the ruling (act_sessions above, its word_line: a user text opening with the act's anchor and naming the opening of the ferry
    bank's sha256) as ratifying the banked ferry as if pasted, and returns data/<act>_ferry.txt from its opening marker (K.RULING_ANCHOR) to
    its closing marker (K.TAIL), as b677's delivery() cuts a pasted one; refused where the bank lacks either marker."""
    pasted = C.ferry_text

    def read():
        try:
            return pasted()
        except SystemExit:
            cur = json.load(io.open(os.path.join(relay, 'data', 'act_current.json'), encoding='utf-8'))
            dg = ferry_digest(cur, relay)
            sid, at = act_sessions(relay=relay, proj=proj, cur=cur)[0]   # ### refuses where neither a pasted delivery nor the word stands
            p = os.path.join(relay, *(cur.get('ferry') or 'data/-').split('/'))
            L_ = io.open(p, encoding='utf-8').read().replace('\r', '').split('\n') if os.path.exists(p) else []
            b = next((k for k, l in enumerate(L_) if l.strip() == K.RULING_ANCHOR), None)
            e = next((k for k in range(b + 1, len(L_)) if L_[k].strip() == K.TAIL), None) if b is not None else None
            if b is None or e is None or not dg:
                raise SystemExit('### THE FERRY BANK %s DOES NOT HOLD %r THEN %r ALONE ON A LINE, OR NAMES NO DIGEST -- NOTHING WRITTEN' % (
                    cur.get('ferry'), K.RULING_ANCHOR, K.TAIL))
            text = '\n'.join(L_[b:e + 1])
            print('  the ferry reader (v1.40.0, (R384), b774 defect (a)): no user text is a delivery; the author`s word at :%d of session %s opens '
                  'with the act`s anchor and names %s, the opening of the sha256 of %s -- the ruling taken from that bank, lines :%d-:%d, %d '
                  'characters' % (at, sid[:8], dg, cur.get('ferry'), b + 1, e + 1, len(text)))
            return text
    read.pasted = pasted
    return read


def act_sessions(act=None, relay=RELAY, proj=PROJ, cur=None):
    """[(session id, from line)]: the act's sessions in chain order -- the worklist's SESSION_ID from the delivery's line (the anchor and the
    tail data/act_current.json gives), then each of SESSIONS_AFTER from its first line. A worklist naming no SESSION_ID, or a first session
    holding no delivery, refuses; a session absent prints ABSENT (path_of)."""
    if cur is None:
        cur = json.load(io.open(os.path.join(relay, 'data', 'act_current.json'), encoding='utf-8'))
    act = act or cur.get('act')
    wl = os.path.join(relay, 'tools', '%s_worklist.py' % act)
    k = _consts(io.open(wl, encoding='utf-8').read(), ('SESSION_ID', 'SESSIONS_AFTER'))
    first = k.get('SESSION_ID')
    if not first:
        raise SystemExit('### NO SESSION_ID IN tools/%s_worklist.py -- THE ACT`S SESSIONS UNREAD' % act)
    at = delivery_line(path_of(first, proj), cur.get('anchor'), cur.get('tail'))
    if at is None:   # ### v1.40.0, (R384), b774 defect (a): no pasted delivery; the author's word delivering the ruling as a file, named by its digest
        at = word_line(path_of(first, proj), cur.get('anchor'), ferry_digest(cur, relay))
    if at is None:
        raise SystemExit('### NO DELIVERY OF %s IN SESSION %s -- THE ACT`S SESSIONS UNREAD' % (cur.get('anchor'), first[:8]))
    after = [s if isinstance(s, str) else s[0] for s in (k.get('SESSIONS_AFTER') or ())]
    for s in after:
        path_of(s, proj)
    return [(first, at)] + [(s, 1) for s in after]


def store_reads(sessions, prev_sid=None, proj=PROJ, **kw):
    """store_read over the act's sessions in chain order, each beside the session before it (the first beside prev_sid where that is another
    session). (ok, lines): ok where every session's read is."""
    oks, L, before = [], [], prev_sid
    for sid, _at in sessions:
        ok, l_ = store_read(sid, before if before != sid else None, proj, **kw)
        oks.append(ok)
        L += l_
        before = sid
    return bool(oks) and all(oks), ['### THE ACT`S SESSIONS IN CHAIN ORDER (b754 amendment row 4 (2)): %d -- %s' % (
        len(sessions), ', '.join('%s from :%d' % (s[:8], a) for s, a in sessions))] + L


def control(this=None):
    """(ok, lines): session 43048615 replayed, its nine lost rows; b752's unanswered put filled from the blob row, marked; a planted id that no
    file holds printing ABSENT; this act's session (when given) read."""
    p = path_of(B752)
    r = chain(p)
    got = tuple(x[0] for x in r['lost'])
    L = lines(B752, r) + ['   12892 IS A WRITE LOST: an assistant row whose parent, the row written 4 s before it, no row of the file holds; not a boundary '
                          '(it carries a parent and no logical parent)']
    un = unanswered(p)
    bl = blob_results(p, un)
    composed = ['### CALL tool-use id %s (session %s, transcript line 10971, -)' % (un[0] if un else '-', B752[:8]), 'RESULT (transcript line None, None): ### NO RESULT']
    f, filled = fill(composed, bl)
    try:
        path_of('00000000-0000-0000-0000-000000000000')
        absent = False
    except SystemExit as e:
        absent = str(e).startswith('### ABSENT')
    ok = got == B752_LOST and len(un) == 1 and len(filled) == 1 and filled[0][1] == 11286 and absent
    L += ['### b752`s puts without an ordinary result: %d %s ; filled from the blob row: %s ; the bank line: %s' % (len(un), un, filled, f[1][:140]),
          '### a planted session id no file holds: %s' % ('ABSENT' if absent else '### READ AS PRESENT')]
    # ### v1.34.1, b754 amendment row 4 (2): `this` a session id (the CLI's form) or the act's sessions in chain order [(id, from line)]
    for sid, at in ([] if not this else [(this, None)] if isinstance(this, str) else list(this)):
        L += lines(sid, chain(path_of(sid)), after=None if at is None else at - 1)
    L.append('### (chain) THE NINE ROWS %s ; THE BLOB ANSWER AT :11286 %s ; THE CONTROL %s' % ('REPRODUCED' if got == B752_LOST else '### NOT %s' % (got,),
             'BANKED WITH THE MARK' if filled else '### NOT FOUND', 'AS WANTED' if ok else 'NOT AS WANTED'))
    return ok, L


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['control']:
        ok, L = control(a[1] if len(a) > 1 else None)
        print('\n'.join(L))
        sys.exit(0 if ok else 1)
    if a[:1] == ['read'] and len(a) > 1:
        for s in a[1:]:
            print('\n'.join(lines(s, chain(path_of(s)))))
        sys.exit(0)
    if a[:1] == ['sessions']:
        ss = act_sessions()
        print('### THE ACT`S SESSIONS IN CHAIN ORDER (b754 amendment row 4 (2)): %d -- %s' % (len(ss), ', '.join('%s from :%d' % x for x in ss)))
        for s, at in ss:
            print('\n'.join(lines(s, chain(path_of(s)), after=at - 1)))
        sys.exit(0)
    sys.exit(__doc__)
