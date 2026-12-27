"""tools/b857_drafts.py -- b857, (R467)(17): THE DRAFTS b856 MADE AT ZENODO, MENDED BY THE SEAT AND READ BACK, NONE MADE, NONE DELETED, NONE PUBLISHED.

Written at b856 step zero after the seat's read of Zenodo's public developer documentation (https://developers.zenodo.org/, read
2026-12-26 ~21:57Z), as b856's tools/b856_drafts.py; carried to b857 by the standing carry ((R467)(2)(he)), set, committed before its run and
run dry with no call to Zenodo. The words below to THE HOLDS are b856's, its clauses (R466)(18)(a) and (b) where they say (18).

THE READ OF THE DOCUMENTATION, AS IT BEARS ON THIS TOOL ((R466)(18)(a): the seat's own read governs):
  - two scopes: deposit:write ("Grants write access to depositions, but does not allow publishing the upload") and deposit:actions
    ("Grants access to publish, edit and discard edits for depositions"); the new version is an action (POST .../actions/newversion).
  - authentication by the header Authorization: Bearer <token>, over HTTPS; this tool sends the token in that header and nowhere else.
  - a deposition is made by POST /api/deposit/depositions with {"metadata": {"prereserve_doi": true}} and stays a draft until the action
    that publishes; the reserved identifier is read at metadata.prereserve_doi.doi.
  - a file is sent whole by PUT {links.bucket}/{name}; Zenodo gives its checksum as md5:<hex>; a draft's file is removed by
    DELETE /api/deposit/depositions/:id/files/:file_id; an unpublished deposition is deleted by DELETE /api/deposit/depositions/:id.
  - the fields by PUT /api/deposit/depositions/:id {"metadata": {...}}: upload_type, publication_type, title, creators [{name, affiliation,
    orcid}], description (HTML, a short list of tags), access_right, license, keywords, communities, language (ISO 639-2 or -3), version,
    publication_date (the table marks it required and "Defaults to current date"), related_identifiers [{identifier, relation}].
  - the token's own depositions by GET /api/deposit/depositions (q, status, size, all_versions); a new version's draft stands among them.
  - a published record read without a token at GET /api/records/:id; its newest version at its links.latest.
  - limits: 100 requests a minute, 5000 an hour, for a client with a token; this tool waits 0.7 s between its calls.
  DIFFERENCES FROM THE RULING'S LEAD, printed by the part `doc`: none in kind; the date of publication cannot be left empty at the
  interface, which gives the current date by default where none is sent: the tool sends none, and the read back prints the date Zenodo set.

THE HOLDS ((R467)(15), (18)(b)): no call that publishes, edits a published record or makes a new version stands in this tool; every call
goes through call(), which refuses a path holding /actions/ and refuses a write to a deposition that reads as submitted. The token is read
from its place at the run (TOKEN_PLACE(), formed from the host's own home, printed nowhere), held in memory, sent in the header alone,
written to no file and printed in no character. The creator's name and identifier are read at the run from the public page of the
monograph's newest version, held in memory, sent in the creators field alone, and written to no file and no bank.

B857, (R467)(17): CARRIED UNDER THIS ACT'S NAME AND SET AT STEP ZERO, COMMITTED BEFORE ITS RUN. THE DRAFTS b856 MADE ARE CHANGED AS (17) SAYS
AND NONE IS MADE OR DELETED: the parts that made a draft (make, kernels, papers, monograph, remake) are removed, and the door refuses every
POST and every DELETE but that of one file of a draft ((15): "the removal from a draft of each file that (17)(a) replaces"). The drafts are
read from b856's state (data/b856_drafts.json), which this tool does not write; its own state is data/b857_drafts.json.

  python -X utf8 -u tools/b857_drafts.py search          the search of the tool's calls, printed
  python -X utf8 -u tools/b857_drafts.py dry             every draft's files and fields set from the folders and banks; no call made
  python -X utf8 -u tools/b857_drafts.py token           whether the token stands in its place (its bytes not read)
  python -X utf8 -u tools/b857_drafts.py files <NN ...>  (17)(a): in each draft named, each file whose bytes differ from its folder's replaced
                                                         (removed, then sent whole), a file the folder no longer holds removed; then read back
  python -X utf8 -u tools/b857_drafts.py mitid           (17)(b): the licence id a draft of a kernel with the MIT licence file carries
  python -X utf8 -u tools/b857_drafts.py licences        (17)(b): that id set on each kernel draft whose page text gives the MIT licence by
                                                         this act's word; then read back
  python -X utf8 -u tools/b857_drafts.py relations       (17)(c): the relations of each draft set by data/b855_relations.json, SIDE-kernel
                                                         at v1.12 read as SIDE-kernel's record; SIDE-kernel's description set from its page
  python -X utf8 -u tools/b857_drafts.py reread <NN>     one draft read back
  python -X utf8 -u tools/b857_drafts.py readback        (17)(d): every draft read back, data/b857_drafts.txt written, SAME or CHANGED
                                                         beside data/b856_drafts.txt
"""
import hashlib
import html as HTML
import io
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
NL = '\n'
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
API = 'https://zenodo.org/api'
UA = 'side-deposit-drafts/1.0'          # ### a generic name: no address of a person in a header
STATE = os.path.join(D, 'b857_drafts.json')     # ### this act's state: b856's drafts as read, with what this act set; no person
STATE856 = os.path.join(D, 'b856_drafts.json')  # ### the drafts b856 made: folder, deposition id, reserved identifier; read, not written
BANK856 = os.path.join(D, 'b856_drafts.txt')
BANK = os.path.join(D, 'b857_drafts.txt')
MONO824 = os.path.join(D, 'b824_records_monograph.json')
RELJ = os.path.join(D, 'b855_relations.json')   # ### b857 step zero set back from the carry's shift: the relations b855 banked, as (R467)(17)(c) names them
MONO_RECID = '21539167'                 # ### the monograph's newest public version as b824 read it (data/b824_records_monograph.json)
MONO_CONCEPT = '19675355'
MONO_VERSION = 'v2.0.0'                 # ### block [P]'s version (data/b855_records_monograph.json row.version)
KERNEL_CITED = 'SIDE-kernel at v1.12'   # ### (R467)(17)(c): the papers' rows at the tag they cite, read as SIDE-kernel's record, which deposits v1.13
SENT_KERNEL = ('This record deposits the tag v1.13; the papers cite v1.12, and the two tags differ by one line of the file that lists what the '
               'repository ignores and by no Lean file.')   # ### (R467)(17)(c), in its words; the page text takes it by tools/b857_deposit.py pages
AFFIL = 'SIDE Door research laboratory'
LICENCE_IDS = {'MIT License': 'mit', 'Apache License': 'apache-2.0', 'cc-by-4.0': 'cc-by-4.0'}
TRIAL = '08'
PLANTED = ('actions/' + 'publish', 'actions/' + 'newversion', 'actions/' + 'edit', 'actions/' + 'discard')   # ### the dry control's planted paths, given to is_action() alone
_TOKEN = [None]
_CREATORS = [None]
CALLS = []


def KEEP():
    # ### b857 step zero set back from the carry's shift: the folders in b856's lasting place ((R467)(16))
    return os.path.join(os.path.expanduser('~'), '.claude', 'side-deposit', 'b856_deposit')


def TOKEN_PLACE():
    return os.path.join(os.path.expanduser('~'), '.claude', 'side-deposit', 'zenodo-token.txt')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def md5(b):
    return hashlib.md5(b).hexdigest()


def utc():
    import datetime as DT
    return DT.datetime.now(DT.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


# ---------------------------------------------------------------- the one door to Zenodo
def token():
    if _TOKEN[0] is None:
        p = TOKEN_PLACE()
        if not os.path.isfile(p):
            sys.exit('### THE TOKEN IS NOT IN ITS PLACE: NO CALL MADE')
        t = open(p, 'rb').read().decode('utf-8', 'replace').strip()
        if not re.fullmatch(r'[A-Za-z0-9]{20,200}', t):
            sys.exit('### THE TOKEN`S PLACE HOLDS NOT ONE TOKEN ALONE: NO CALL MADE (no character printed)')
        _TOKEN[0] = t
    return _TOKEN[0]


def is_action(url):
    """True where a path names an action of Zenodo's (publish, edit, discard, new version): the door refuses it"""
    return '/actions/' in url or url.split('?')[0].rstrip('/').endswith(('/publish', '/newversion', '/edit', '/discard'))


def door(method, url):
    """the words of the refusal, or None: an action; a method but GET, PUT and DELETE (no POST, so that no draft is made); a DELETE but of one
    file of a draft (so that no draft is deleted); a PUT but of a draft's fields or of a file to a bucket ((R467)(15), b857 step zero)"""
    p = url.split('?')[0]
    if is_action(url):
        return '### REFUSED: A CALL TO AN ACTION (%s): NOTHING SENT' % url.split('/api', 1)[-1]
    if method not in ('GET', 'PUT', 'DELETE'):
        return '### REFUSED: THE METHOD %s: NO DRAFT IS MADE AT THIS ACT' % method
    if method == 'DELETE' and not re.search(r'/deposit/depositions/\d+/files/[0-9a-f-]{8,}$', p):
        return '### REFUSED: A DELETE BUT OF ONE FILE OF A DRAFT: NO DRAFT IS DELETED AT THIS ACT'
    if method == 'PUT' and not (re.search(r'/deposit/depositions/\d+$', p) or re.search(r'/api/files/[0-9a-f-]{8,}/[^/]+$', p)):
        return '### REFUSED: A PUT BUT OF A DRAFT`S FIELDS OR OF A FILE TO ITS BUCKET'
    return None


def call(method, url, body=None, raw=None, auth=True, ctype='application/json'):
    """(status, json or None): the one door; a call door() refuses is refused before any byte is sent"""
    w = door(method, url)
    if w:
        sys.exit(w)
    if method in ('PUT', 'DELETE') and '/deposit/depositions/' in url:
        dep = re.search(r'/deposit/depositions/(\d+)', url).group(1)
        st, js = call('GET', API + '/deposit/depositions/' + dep)
        if st != 200 or js.get('submitted') is not False:
            sys.exit('### REFUSED: A WRITE TO A DEPOSITION NOT READ AS AN UNSUBMITTED DRAFT (status %s): NOTHING SENT' % st)
    data = raw if raw is not None else (json.dumps(body).encode('utf-8') if body is not None else None)
    h = {'User-Agent': UA, 'Accept': 'application/json'}
    if data is not None:
        h['Content-Type'] = ctype if raw is None else 'application/octet-stream'
    if auth:
        h['Authorization'] = 'Bearer ' + token()
    rq = urllib.request.Request(url, data=data, method=method, headers=h)
    time.sleep(0.7)
    try:
        with urllib.request.urlopen(rq, timeout=300) as r:
            st, b = r.status, r.read()
    except urllib.error.HTTPError as e:
        st, b = e.code, e.read()
    except Exception as e:
        CALLS.append((method, url.split('/api', 1)[-1], 'FAILED %s' % type(e).__name__))
        return -1, None
    CALLS.append((method, re.sub(r'/files/[0-9a-f-]{36}', '/files/<id>', url.split('/api', 1)[-1].split('?')[0]), st))
    try:
        js = json.loads(b.decode('utf-8')) if b else None
    except Exception:
        js = None
    return st, js


def err_words(js):
    if not isinstance(js, dict):
        return ''
    e = js.get('errors') or []
    return (js.get('message') or '') + ''.join(' [%s: %s]' % (x.get('field'), x.get('message') or x.get('messages')) for x in e if isinstance(x, dict))


# ---------------------------------------------------------------- the creator, from the public record, held in memory
def creators():
    if _CREATORS[0] is None:
        st, js = call('GET', API + '/records/' + MONO_RECID, auth=False)
        if st != 200:
            sys.exit('### THE MONOGRAPH`S PUBLIC RECORD NOT READ (status %s): NO DRAFT MADE' % st)
        latest = (js.get('links') or {}).get('latest')
        if latest and not latest.rstrip('/').endswith(MONO_RECID):
            st2, js2 = call('GET', latest, auth=False)
            if st2 == 200:
                js = js2
        C = (js.get('metadata') or {}).get('creators') or []
        out = []
        for c in C:
            d = {'name': c.get('name')}
            if c.get('orcid'):
                d['orcid'] = c['orcid']
            d['affiliation'] = AFFIL
            out.append(d)
        if not out or not all(x['name'] for x in out):
            sys.exit('### THE CREATORS NOT READ FROM THE PUBLIC RECORD: NO DRAFT MADE')
        _CREATORS[0] = (out, js.get('id'))
        print('  THE CREATOR READ FROM THE PUBLIC PAGE OF THE MONOGRAPH`S NEWEST VERSION: creators %d, each with an identifier %s ; held in memory alone' % (
            len(out), all('orcid' in x for x in out)))
    return _CREATORS[0][0]


# ---------------------------------------------------------------- the folders and their page texts
def folders():
    k = KEEP()
    if not os.path.isdir(k):
        sys.exit('### THE FOLDERS NOT IN THEIR LASTING PLACE: run tools/b857_deposit.py complete write first')
    return sorted(d for d in os.listdir(k) if os.path.isdir(os.path.join(k, d)))


def page(d):
    t = io.open(os.path.join(KEEP(), d, 'PAGE.txt'), encoding='utf-8').read()
    F = {}
    for l in t.split(NL):
        m = re.match(r'^  (KIND|LANGUAGE|LICENCE|VERSION|DATE OF PUBLICATION|KEYWORDS|COMMUNITY|CREATOR|AFFILIATION): (.*)$', l)
        if m:
            F[m.group(1)] = m.group(2)
    F['TITLE'] = t.split(NL, 1)[0][len('TITLE: '):]
    a = t.index(NL + 'DESCRIPTION:' + NL) + len(NL + 'DESCRIPTION:' + NL)
    j = t.index(NL + NL + 'RELATIONS', a)
    F['DESCRIPTION'] = t[a:j]
    return F


def inline(s):
    s = HTML.escape(s, quote=False)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<![\w*])\*([^*\s][^*]*?)\*(?![\w*])', r'<em>\1</em>', s)
    return s


def desc_html(desc):
    """the page text's description, no word changed, its paragraphs marked as the field wants them: <p> a paragraph; the Markdown marks
    for bold, italic and code set as their tags"""
    P = [p for p in re.split(r'\n\s*\n', desc.strip()) if p.strip()]
    return ''.join('<p>%s</p>' % inline(' '.join(x.strip() for x in p.split(NL))) for p in P)


def licence_id(s):
    for k, v in LICENCE_IDS.items():
        if s.startswith(k):
            return v
    return None


def metadata(d):
    F = page(d)
    kind = F['KIND']
    M = dict(title=F['TITLE'], description=desc_html(F['DESCRIPTION']), access_right='open', version=F['VERSION'],
             language=F['LANGUAGE'].split()[0], keywords=[k.strip() for k in F['KEYWORDS'].split(';') if k.strip()])
    if kind == 'software':
        M['upload_type'] = 'software'
    else:
        M['upload_type'] = 'publication'
        M['publication_type'] = 'preprint'
    lid = licence_id(F['LICENCE'])
    if lid:
        M['license'] = lid
    if not F['COMMUNITY'].startswith('none'):
        M['communities'] = [{'identifier': c.strip()} for c in F['COMMUNITY'].split(';')]
    return M, F


def files_of(d):
    """the files a draft takes: each file of the folder but PAGE.txt, which is the page text the fields come from"""
    return sorted(f for f in os.listdir(os.path.join(KEEP(), d)) if f != 'PAGE.txt')


# ---------------------------------------------------------------- the state: the drafts this tool made
def state():
    """this act's state where it stands, else b856's drafts as b856 left them (read, not written); no draft is made at this act"""
    if os.path.isfile(STATE):
        return json.load(io.open(STATE, encoding='utf-8'))
    S = json.load(io.open(STATE856, encoding='utf-8'))
    return dict(act='b857', drafts=S['drafts'], from_state='data/b856_drafts.json')


def save(S):
    t = json.dumps(S, indent=1, ensure_ascii=False) + NL
    if re.search(r'\d{4}-\d{4}-\d{4}-\d{3}[\dX]', t):
        sys.exit('### AN IDENTIFIER OF A PERSON IN THE STATE: NOTHING WRITTEN')
    with io.open(STATE + '.tmp', 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(t)
    os.replace(STATE + '.tmp', STATE)


# ---------------------------------------------------------------- the parts
def send_files(dep, bucket, d):
    rows = []
    for f in files_of(d):
        b = open(os.path.join(KEEP(), d, f), 'rb').read()
        st, js = call('PUT', bucket + '/' + urllib.request.quote(f), raw=b)
        ok = st in (200, 201) and isinstance(js, dict) and js.get('checksum') == 'md5:' + md5(b) and int(js.get('size', -1)) == len(b)
        rows.append((f, len(b), st, ok))
        print('    sent %s: %d bytes, status %s, checksum and size %s' % (f, len(b), st, 'SAME' if ok else 'DIFFER'))
    return rows


def replace_files(d, S):
    """(17)(a): [(file, words, ok)] for one draft b856 made: each file whose bytes differ from its folder's removed and sent whole; a file
    the folder no longer holds (a printable copy NOT MADE) removed; a file of the folder the draft lacks sent; no other file touched"""
    x = S['drafts'].get(d)
    if not x:
        return None
    st, js = call('GET', API + '/deposit/depositions/' + x['id'])
    if st != 200 or js.get('submitted') is not False:
        print('  %s: NOT READ AS AN UNSUBMITTED DRAFT (status %s): NOTHING SENT' % (d[:2], st))
        return None
    bucket = js['links']['bucket']
    zf = {(f.get('filename') or f.get('key')): f for f in (js.get('files') or [])}
    want = files_of(d)
    rows = []
    for f in sorted(set(zf) | set(want)):
        z = zf.get(f)
        if f in want:
            b = open(os.path.join(KEEP(), d, f), 'rb').read()
            if z and (z.get('checksum') or '').replace('md5:', '') == md5(b) and int(z.get('filesize', z.get('size', -1))) == len(b):
                continue
            if z:
                st2, _j = call('DELETE', API + '/deposit/depositions/%s/files/%s' % (x['id'], z['id']))
                if st2 not in (200, 204):
                    rows.append((f, 'NOT REMOVED (status %s), not sent' % st2, False))
                    continue
            st3, j3 = call('PUT', bucket + '/' + urllib.request.quote(f), raw=b)
            ok = st3 in (200, 201) and isinstance(j3, dict) and j3.get('checksum') == 'md5:' + md5(b) and int(j3.get('size', -1)) == len(b)
            rows.append((f, '%s, %d bytes, status %s, checksum and size %s' % ('REPLACED' if z else 'SENT', len(b), st3, 'SAME' if ok else 'DIFFER'), ok))
        else:
            st2, _j = call('DELETE', API + '/deposit/depositions/%s/files/%s' % (x['id'], z['id']))
            rows.append((f, 'REMOVED, the folder no longer holding it (status %s)' % st2, st2 in (200, 204)))
    S['drafts'][d]['files_set'] = utc()
    save(S)
    return rows


def set_meta(d, S, change):
    """GET the draft's fields, change them in memory, PUT them back whole: (status, words); the door refuses a draft not read as unsubmitted"""
    x = S['drafts'][d]
    st, js = call('GET', API + '/deposit/depositions/' + x['id'])
    if st != 200 or js.get('submitted') is not False:
        return st, 'NOT READ AS AN UNSUBMITTED DRAFT'
    m = js.get('metadata') or {}
    change(m)
    m.pop('doi', None)
    st, js = call('PUT', API + '/deposit/depositions/' + x['id'], body={'metadata': m})
    return st, err_words(js)[:300] if st != 200 else ''


def readback(d, S, R=None):
    """[(what, SAME|DIFFERS, words)] for one draft: its files, its fields, the creator, its state"""
    x = S['drafts'].get(d)
    if not x:
        return [('the draft', 'NOT MADE', '')]
    st, js = call('GET', API + '/deposit/depositions/' + x['id'])
    if st != 200:
        return [('the draft', 'NOT READ', 'status %s' % st)]
    rows = []
    zf = {f.get('filename') or f.get('key'): f for f in (js.get('files') or [])}
    want = files_of(d) if d != 'MONO' else None
    for f in want:
        b = open(os.path.join(KEEP(), d, f), 'rb').read()
        z = zf.get(f)
        ok = z is not None and int(z.get('filesize', z.get('size', -1))) == len(b) and (z.get('checksum') or '').replace('md5:', '') == md5(b)
        rows.append(('file %s ; %d bytes ; md5 %s' % (f, len(b), md5(b)), 'SAME' if ok else 'DIFFERS', '' if z else 'not in the draft'))
    for f in sorted(set(zf) - set(want)):
        rows.append(('file %s' % f, 'DIFFERS', 'in the draft and not in the folder'))
    M, F = metadata(d)
    m = js.get('metadata') or {}
    for k in ('title', 'upload_type', 'publication_type', 'version', 'language', 'access_right', 'license', 'keywords', 'communities', 'description'):
        a, b = M.get(k), m.get(k)
        if k == 'license' and isinstance(b, dict):
            b = b.get('id')
        if k == 'license' and a and b and a != b and ZIDS.get(a) == b:
            # ### mended at (18)(g) after the kernels' read: Zenodo keeps the licence sent under its own older id, the same licence
            rows.append(('field license', 'SAME', 'sent %s, kept by Zenodo under its id %s' % (a, b)))
            continue
        if k == 'communities' and b is not None:
            b = [{'identifier': c.get('identifier')} for c in b]
        if k == 'description' and a and b:
            same = re.sub(r'\s+', ' ', HTML.unescape(re.sub(r'<[^>]+>', ' ', a))).strip() == re.sub(r'\s+', ' ', HTML.unescape(re.sub(r'<[^>]+>', ' ', b))).strip()
        else:
            same = (a == b) or (a in (None, []) and b in (None, []))
        if k == 'license' and a is None and b == ZDEFAULT and F['LICENCE'].startswith('NO LICENCE FILE'):
            # ### mended after the trial (R467)(18)(c): the kernel holds no licence file and none is sent; Zenodo gives an open record its
            # ### default (the page for developers: the licence defaults to cc-by), so the draft cannot stand without one ((18)(a): the page governs,
            # ### the difference printed). Neither SAME nor DIFFERS: its own class, counted apart, and brought to the root's question.
            rows.append(('field license', 'ZENODO`S DEFAULT', 'none sent, the kernel holding no licence file ; Zenodo set %s on the open draft ; for the author to set before publishing' % b))
            continue
        rows.append(('field %s' % k, 'SAME' if same else 'DIFFERS', '' if same else ('the page`s %s, the draft`s %s' % (str(a)[:60], str(b)[:60]))))
    C = creators()
    got = [{'name': c.get('name'), 'orcid': c.get('orcid'), 'affiliation': c.get('affiliation')} for c in (m.get('creators') or [])]
    wantc = [{'name': c['name'], 'orcid': c.get('orcid'), 'affiliation': c['affiliation']} for c in C]
    rows.append(('the creator beside the public record`s, with the affiliation', 'SAME' if got == wantc else 'DIFFERS', ''))
    rows.append(('the date of publication', 'SET BY ZENODO' if m.get('publication_date') else 'NONE', 'the page leaves it for the day the author publishes'))
    rows.append(('the state', 'A DRAFT NOT PUBLISHED' if js.get('submitted') is False else 'DIFFERS', 'state %s, submitted %s' % (js.get('state'), js.get('submitted'))))
    rows.append(('the identifier reserved', 'SAME' if ((m.get('prereserve_doi') or {}).get('doi')) == x['doi'] else 'DIFFERS', x['doi'] or ''))
    if R is not None:
        R[d] = js
    return rows


ACTION_WORDS = ('actions', 'publish', 'newversion', 'discard', '/edit')
ZDEFAULT = 'cc-by-4.0'   # ### Zenodo's default licence of an open record sent none, as the trial read it
ZIDS = {'mit': 'mit-license', 'apache-2.0': 'apache2.0'}   # ### the id sent -> the id Zenodo keeps, as the drafts 05 and 07 read them


def search():
    """by the tool's own syntax tree: (each call() with its method and the strings of its path, the calls whose path's strings name an
    action, the string constants outside the docstrings and outside this search that name an action, the names given to call())"""
    import ast
    tree = ast.parse(open(os.path.abspath(__file__), encoding='utf-8').read())
    docs = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef)) and node.body and isinstance(node.body[0], ast.Expr) and isinstance(getattr(node.body[0], 'value', None), ast.Constant):
            docs.add(id(node.body[0].value))
    skip = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == 'search' or isinstance(node, ast.Assign) and any(getattr(t, 'id', '') == 'ACTION_WORDS' for t in node.targets):
            for sub in ast.walk(node):
                skip.add(id(sub))
    calls, bad_calls, bad_strings, names = [], [], [], set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and getattr(node.func, 'id', None) == 'call':
            meth = node.args[0].value if node.args and isinstance(node.args[0], ast.Constant) else '?'
            strs = [s.value for s in ast.walk(node.args[1]) if isinstance(s, ast.Constant)] if len(node.args) > 1 else []
            strs = [s for s in strs if isinstance(s, str)]
            nm = sorted({n.id for n in ast.walk(node.args[1]) if isinstance(n, ast.Name)}) if len(node.args) > 1 else []
            names.update(nm)
            calls.append((node.lineno, meth, ' + '.join(strs) or '-', nm))
            if any(w in s for s in strs for w in ACTION_WORDS):
                bad_calls.append(node.lineno)
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and id(node) not in docs and id(node) not in skip:
            if re.search(r'/actions/(publish|newversion|edit|discard)', node.value):
                bad_strings.append(node.lineno)
    return sorted(calls), bad_calls, bad_strings, sorted(names)


def main(argv):
    if not argv:
        sys.exit(__doc__)
    part = argv[0]
    print('b857 -- (R467)(17): THE DRAFTS, THE PART `%s` (tools/b857_drafts.py, %s)' % (part, utc()))
    if part == 'search':
        calls, bad_calls, bad_strings, names = search()
        for k, m, s, nm in calls:
            print('  :%d call(%s, %s)%s' % (k, m, s, (' with the names %s' % ', '.join(nm)) if nm else ''))
        print('  THE NAMES A PATH IS BUILT FROM: %s ; PLANTED among them: %s' % (', '.join(names), 'PLANTED' in names))
        print('  A CALL WHOSE PATH NAMES AN ACTION (publish, edit, discard, a new version): %d%s' % (len(bad_calls), ''.join(' [:%d]' % k for k in bad_calls)))
        print('  A STRING OF THE CODE, OUTSIDE THE DOCSTRINGS AND THIS SEARCH, THAT NAMES AN ACTION`S PATH: %d%s' % (len(bad_strings), ''.join(' [:%d]' % k for k in bad_strings)))
        print('  THE DRY CONTROL`S %d PLANTED PATHS, each word joined to actions/ at the run, are given to is_action() alone' % len(PLANTED))
        print('### ### **THE SEARCH OF THE TOOL`S CALLS, BY ITS SYNTAX TREE: CALLS %d, EACH THROUGH call() ; A CALL THAT NAMES AN ACTION %d ; A STRING THAT NAMES ONE %d ; THE PLANTED PATHS IN A CALL %s.**' % (
            len(calls), len(bad_calls), len(bad_strings), 'PLANTED' in names))
        return 0 if not bad_calls and not bad_strings and 'PLANTED' not in names else 1
    if part == 'token':
        print('  THE TOKEN IN ITS PLACE: %s (its bytes not read, no character printed)' % os.path.isfile(TOKEN_PLACE()))
        return 0
    if part == 'dry':
        n = 0
        for d in folders():
            M, F = metadata(d)
            fs = files_of(d)
            print('  %s: %s ; %s ; files %d (%s) ; licence %s ; keywords %d ; description %d characters' % (
                d[:2], M['title'][:60], M['upload_type'] + ('/' + M['publication_type'] if 'publication_type' in M else ''), len(fs),
                ', '.join(fs)[:120], M.get('license', 'NONE'), len(M['keywords']), len(M['description'])))
            n += 1
        planted = [API + '/deposit/depositions/1/' + w for w in PLANTED]   # ### planted paths, read by is_action() alone; no call is made with them
        refused = all(is_action(u) for u in planted)
        refused2 = not is_action(API + '/deposit/depositions/1') and not is_action(API + '/deposit/depositions?status=draft')
        print('  THE CONTROL OF THE DOOR: the four planted paths of the actions each read as an action, so that call() refuses them before any byte: %s ; '
              'a draft`s own path not so read: %s ; calls made %d' % (refused, refused2, len(CALLS)))
        # ### b857 step zero: the door's refusals of a POST, a DELETE of a draft and a PUT elsewhere, each given to door() alone, no call made
        no = [('POST', API + '/deposit/depositions'), ('DELETE', API + '/deposit/depositions/1'), ('PUT', API + '/records/1'),
              ('DELETE', API + '/deposit/depositions/1/files')]
        yes = [('GET', API + '/deposit/depositions/1'), ('PUT', API + '/deposit/depositions/1'), ('DELETE', API + '/deposit/depositions/1/files/0123abcd-0000'),
               ('PUT', API + '/files/0123abcd-0000-0000/a_file.md')]
        refused3 = all(door(m, u) for m, u in no) and not any(door(m, u) for m, u in yes)
        print('  THE CONTROL OF b857`S DOOR: a POST, a DELETE of a draft, a DELETE of no one file and a PUT elsewhere each refused, and a read, a PUT of '
              'a draft`s fields, a DELETE of one file and a PUT to a bucket each let through: %s ; calls made %d' % (refused3, len(CALLS)))
        print('### ### **THE DRY RUN: FOLDERS %d SET ; NO CALL TO ZENODO MADE (%d) ; THE DOOR REFUSES THE ACTIONS %s ; NO DRAFT MADE OR DELETED BY THE DOOR %s.**' % (
            n, len(CALLS), refused and refused2, refused3))
        return 0 if refused and refused2 and refused3 and not CALLS else 1
    S = state()
    if part == 'files':
        # ### (17)(a): the drafts named, by their folders' numbers; each draft's changed files replaced, then the draft read back
        ds = [d for d in folders() if d[:2] in argv[1:]]
        if not ds or len(ds) != len(set(argv[1:])):
            sys.exit('### NAME THE DRAFTS BY THEIR FOLDERS` NUMBERS, EACH ONCE')
        bad, L = 0, []
        for d in ds:
            rows = replace_files(d, S)
            if rows is None:
                bad += 1
                L.append('  %s: NOT REPLACED: no draft read' % d[:2])
                continue
            for f, w, ok in rows:
                print('  %s: %s: %s' % (d[:2], f, w))
            rb = readback(d, S)
            dif = [w for w, v, _e in rb if v in ('DIFFERS', 'NOT READ', 'NOT MADE')]
            bad += bool(dif) or not all(ok for _f, _w, ok in rows)
            L.append('  %s: files replaced or sent %d, removed %d ; read back %s%s' % (
                d[:2], sum(1 for _f, w, _o in rows if w.startswith(('REPLACED', 'SENT'))), sum(1 for _f, w, _o in rows if w.startswith('REMOVED')),
                'SAME' if not dif else 'DIFFERS', (' (%s)' % '; '.join(dif)) if dif else ''))
        for l in L:
            print(l)
        print('### ### **(17)(a) THE DRAFTS` FILES: DRAFTS %d ; READ SAME %d ; NOT AS WANTED %d ; CALLS %d.**' % (len(ds), len(ds) - bad, bad, len(CALLS)))
        return 0 if not bad else 1
    if part == 'mitid':
        return mitid(S)
    if part == 'licences':
        return licences(S)
    if part == 'reread':
        d = [x for x in folders() if x.startswith(argv[1])][0]
        rows = readback(d, S)
        for w, v, e in rows:
            print('    %s: %s %s' % (w, v, e))
        dif = sum(1 for _w, v, _e in rows if v in ('DIFFERS', 'NOT READ', 'NOT MADE'))
        zd = sum(1 for _w, v, _e in rows if v == 'ZENODO`S DEFAULT')
        print('### ### **THE DRAFT %s READ AGAIN: READ BACK %s (DIFFERS %d) ; ZENODO`S DEFAULT %d ; CALLS %d.**' % (d[:2], 'SAME' if not dif else 'DIFFERS', dif, zd, len(CALLS)))
        return 0 if not dif else 1
    if part == 'relations':
        return relations(S)
    if part == 'readback':
        return readback_all(S)
    sys.exit('### the part `%s` is not a part of this tool' % part)


def lic_of(m):
    v = m.get('license')
    return v.get('id') if isinstance(v, dict) else v


def mitid(S):
    """(17)(b): the licence id the drafts of the kernels whose licence file is MIT carry, each read; one id, or none"""
    ids = set()
    for d in folders():
        if int(d[:2]) <= 19 and page(d)['LICENCE'].startswith('MIT License (LICENSE)'):
            st, js = call('GET', API + '/deposit/depositions/' + S['drafts'][d]['id'])
            v = lic_of((js or {}).get('metadata') or {}) if st == 200 else None
            ids.add(v)
            print('  %s: a kernel whose licence file is MIT ; the draft carries the licence id %s' % (d[:2], v))
    one = ids.pop() if len(ids) == 1 else None
    S['mit_id'] = one
    save(S)
    print('### ### **(17)(b): THE MIT LICENCE`S ID AS THE DRAFTS THAT CARRY IT READ: %s.**' % (one or 'NOT ONE ID'))
    return 0 if one else 1


def licences(S):
    """(17)(b): on each kernel draft whose page text gives the MIT licence by this act's word, the id mitid read; then read back"""
    one = S.get('mit_id')
    if not one:
        sys.exit('### THE MIT ID NOT READ: run `mitid` first')
    ds = [d for d in folders() if int(d[:2]) <= 19 and page(d)['LICENCE'].startswith('MIT License (set on the record by the author`s word for b857')]
    bad = 0
    for d in ds:
        st, w = set_meta(d, S, lambda m: m.__setitem__('license', one))
        rb = readback(d, S)
        dif = [x for x, v, _e in rb if v in ('DIFFERS', 'NOT READ', 'NOT MADE', 'ZENODO`S DEFAULT')]
        bad += st != 200 or bool(dif)
        print('  %s: the licence set %s, status %s %s ; read back %s%s' % (d[:2], one, st, w, 'SAME' if not dif else 'DIFFERS', (' (%s)' % '; '.join(dif)) if dif else ''))
    print('### ### **(17)(b): KERNEL DRAFTS WITH NO LICENCE FILE %d ; THE LICENCE SET AND READ SAME %d ; NOT AS WANTED %d ; CALLS %d.**' % (len(ds), len(ds) - bad, bad, len(CALLS)))
    return 0 if len(ds) == 14 and not bad else 1


def rel_kind(k):
    m = re.search(r'\((\w+):', k)
    return m.group(1) if m else None


def relations(S):
    R = json.load(io.open(RELJ, encoding='utf-8'))['relations']
    byname = {}
    for d in folders():
        F = page(d)
        t = F['TITLE']
        byname[t] = d
        m = re.match(r'^(SIDE-[\w\-]+) (v[\w.]+)$', t)
        if m:
            byname['%s at %s' % (m.group(1), m.group(2))] = d
    mono = [x for x in folders() if x.endswith('_monograph')][0]
    byname['A Place to Stand, v2.0.0'] = mono
    # ### b857 (R467)(17)(c): the papers' rows at the tag they cite, SIDE-kernel at v1.12, read as SIDE-kernel's record, which deposits v1.13
    sk = [d for d in folders() if page(d)['TITLE'] == 'SIDE-kernel v1.13']
    if len(sk) != 1:
        sys.exit('### SIDE-kernel`S RECORD NOT FOUND ONCE: NOTHING SET')
    byname[KERNEL_CITED] = sk[0]
    want, left = {}, []
    for r in R:
        a = byname.get(r['a']) or (mono if r['a'] == 'A Place to Stand' else None)
        b = byname.get(r['b']) or (mono if r['b'] == 'A Place to Stand' else None)
        kind = rel_kind(r['kind'])
        if not (a and b and kind and S['drafts'].get(a) and S['drafts'].get(b) and S['drafts'][b].get('doi')):
            left.append('%s -- %s' % (r['a'], r['b']))
            continue
        want.setdefault(a, []).append({'identifier': S['drafts'][b]['doi'], 'relation': kind})
    bad = 0
    for a, rel in sorted(want.items()):
        st, js = call('GET', API + '/deposit/depositions/' + S['drafts'][a]['id'])
        m = js.get('metadata') or {}
        m['related_identifiers'] = [dict(t) for t in {tuple(sorted(x.items())) for x in rel}]
        m.pop('doi', None)
        st, js = call('PUT', API + '/deposit/depositions/' + S['drafts'][a]['id'], body={'metadata': m})
        print('  %s: relations %d set, status %s %s' % (a[:2], len(m['related_identifiers']), st, err_words(js)[:200] if st != 200 else ''))
        bad += st != 200
    print('  RELATIONS LEFT OUT, a record with no draft or a kind not given: %d%s' % (len(left), ''.join(' [%s]' % x for x in left[:20])))
    nk = sum(1 for r in R if r['b'] == KERNEL_CITED and r['a'] not in [x.split(' -- ')[0] for x in left])
    # ### the sentence of (17)(c): SIDE-kernel's description set from its page text, which tools/b857_deposit.py pages wrote with it
    F = page(sk[0])
    if SENT_KERNEL not in F['DESCRIPTION']:
        sys.exit('### THE SENTENCE NOT IN SIDE-kernel`S PAGE TEXT: run tools/b857_deposit.py pages write first; the description not set')
    st, w = set_meta(sk[0], S, lambda m: m.__setitem__('description', desc_html(F['DESCRIPTION'])))
    print('  %s: SIDE-kernel`s description set from its page text with the sentence of (17)(c), status %s %s' % (sk[0][:2], st, w))
    bad += st != 200
    print('### ### **THE RELATIONS: DRAFTS %d SET, NOT SET %d ; RELATIONS %d, TO SIDE-kernel`S RECORD FROM THE ROWS AT v1.12 %d ; LEFT OUT %d ; THE SENTENCE %s ; CALLS %d.**' % (
        len(want) - (bad - (st != 200)), bad, sum(len(v) for v in want.values()), nk, len(left), 'SET' if st == 200 else 'NOT SET', len(CALLS)))
    return 0 if not bad and not left and nk == 18 else 1


def bank856():
    """{record: {key: line}} from b856's read back, the key a line's words before its first ' ; ' or ': '"""
    B, cur = {}, None
    for l in io.open(BANK856, encoding='utf-8').read().split(NL):
        m = re.match(r'^### record (\d\d), ', l)
        if m:
            cur = B.setdefault(m.group(1), {})
            continue
        if cur is not None and l.startswith('  '):
            cur[key856(l)] = l
    return B


def key856(l):
    return re.split(r' ; |: ', l.strip(), 1)[0]


def readback_all(S):
    L = ['b857 -- (R467)(17)(d): THE DRAFTS READ BACK AFTER (17)(a) TO (c) (tools/b857_drafts.py readback, %s)' % utc(), '',
         '### one block a record, in the order of opening of data/b855_relations.txt; each draft read from Zenodo and set beside its folder in its lasting place;',
         '### each file by its name, size and the md5 checksum Zenodo gives, computed in the same kind over the folder`s file; each field beside the page text;',
         '### the creator SAME or DIFFERS with no value; no name, no identifier of a person, no folder and no path. NOTHING IS PUBLISHED.',
         '### beside each line, in brackets, the word SAME or CHANGED against the line of the same words in b856`s bank data/b856_drafts.txt (NEW where it has none).', '']
    B6 = bank856()
    tot = dict(made=0, same=0, differs=0, notmade=0, zdefault=0, b_same=0, b_changed=0, b_new=0)
    for d in folders():
        F = page(d)
        L.append('### record %s, %s' % (d[:2], F['TITLE']))
        a0 = len(L)
        x = S['drafts'].get(d)
        if not x:
            L.append('  THE DRAFT: NOT MADE')
            tot['notmade'] += 1
            L.append('')
            continue
        tot['made'] += 1
        L.append('  the draft`s address: %s ; the identifier reserved: %s' % (x.get('html'), x.get('doi')))
        rows = readback(d, S)
        dif = 0
        for w, v, e in rows:
            L.append('  %s: %s%s' % (w, v, (' (%s)' % e) if e else ''))
            dif += v in ('DIFFERS', 'NOT READ')
            tot['zdefault'] += v == 'ZENODO`S DEFAULT'
        st, js = call('GET', API + '/deposit/depositions/' + x['id'])
        rel = ((js or {}).get('metadata') or {}).get('related_identifiers') or []
        L.append('  the relations set: %d (%s)' % (len(rel), ', '.join(sorted({r.get('relation') for r in rel})) or 'none'))
        L.append('  READ BACK: %s' % ('SAME' if not dif else 'DIFFERS %d' % dif))
        tot['same' if not dif else 'differs'] += 1
        b6 = B6.get(d[:2], {})
        for i in range(a0, len(L)):
            o = b6.get(key856(L[i]))
            w = 'NEW' if o is None else ('SAME' if o == L[i] else 'CHANGED')
            tot['b_' + w.lower()] += 1
            L[i] = L[i] + ' [b856: %s]' % w
        L.append('')
    L.append('### ### **(17)(d): RECORDS %d ; DRAFTS READ %d, NOT READ %d ; READ BACK SAME %d, DIFFERS %d ; THE LICENCE AT ZENODO`S DEFAULT %d ; EACH A DRAFT NOT PUBLISHED ; '
             'BESIDE b856`S BANK: LINES SAME %d, CHANGED %d, NEW %d ; CALLS %d.**' % (
                 len(folders()), tot['made'], tot['notmade'], tot['same'], tot['differs'], tot['zdefault'], tot['b_same'], tot['b_changed'], tot['b_new'], len(CALLS)))
    t = NL.join(L) + NL
    # ### mended at the read back before its next run: a drive's letter stands after no letter, so that each draft's https address is not read as a path
    if re.search(r'\d{4}-\d{4}-\d{4}-\d{3}[\dX]', t) or re.search(r'(?i)(?<![a-z])[a-z]:[\\/]|/users/', t):
        sys.exit('### AN IDENTIFIER OF A PERSON OR A PATH IN THE BANK: NOTHING WRITTEN')
    C = creators()
    for c in C:
        if c['name'] and c['name'].split(',')[0].strip().lower() in t.lower():
            sys.exit('### A CREATOR`S NAME IN THE BANK: NOTHING WRITTEN')
    with io.open(BANK, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(t)
    print(t)
    print('### written: data/b857_drafts.txt, %d bytes, sha256 %s' % (len(t.encode('utf-8')), sha(t.encode('utf-8'))[:16]))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
