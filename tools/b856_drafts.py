"""tools/b856_drafts.py -- b856, (R466)(18): THE RECORDS OPENED AS DRAFTS AT ZENODO, BY THE SEAT, AND NONE PUBLISHED.

Written at b856 step zero after the seat's read of Zenodo's public developer documentation (https://developers.zenodo.org/, read
2026-12-26 ~21:57Z), committed before its run and run dry with no call to Zenodo ((R466)(2)(hb), (18)(a)).

THE READ OF THE DOCUMENTATION, AS IT BEARS ON THIS TOOL ((18)(a): the seat's own read governs):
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

THE HOLDS ((R466)(15), (18)(b)): no call that publishes, edits a published record or makes a new version stands in this tool; every call
goes through call(), which refuses a path holding /actions/ and refuses a write to a deposition that reads as submitted. The token is read
from its place at the run (TOKEN_PLACE(), formed from the host's own home, printed nowhere), held in memory, sent in the header alone,
written to no file and printed in no character. The creator's name and identifier are read at the run from the public page of the
monograph's newest version, held in memory, sent in the creators field alone, and written to no file and no bank.

  python -X utf8 -u tools/b856_drafts.py search          the search of the tool's calls, printed
  python -X utf8 -u tools/b856_drafts.py dry             every draft's files and fields set from the folders and banks; no call made
  python -X utf8 -u tools/b856_drafts.py token           whether the token stands in its place (its bytes not read)
  python -X utf8 -u tools/b856_drafts.py make <NN>       one draft for the folder NN (the trial: 08), then its read back
  python -X utf8 -u tools/b856_drafts.py kernels|papers  the drafts of the kernels or of the papers in the order of opening
  python -X utf8 -u tools/b856_drafts.py monograph       the new version's draft found among the token's depositions and filled
  python -X utf8 -u tools/b856_drafts.py relations       the relations of each draft set by data/b855_relations.json
  python -X utf8 -u tools/b856_drafts.py readback        every draft read back, data/b856_drafts.txt written
  python -X utf8 -u tools/b856_drafts.py remake <NN>     a draft this tool made deleted and made once more ((18)(g))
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
STATE = os.path.join(D, 'b856_drafts.json')     # ### the drafts this tool made: folder, deposition id, reserved identifier; no person
BANK = os.path.join(D, 'b856_drafts.txt')
MONO824 = os.path.join(D, 'b824_records_monograph.json')
RELJ = os.path.join(D, 'b855_relations.json')
MONO_RECID = '21539167'                 # ### the monograph's newest public version as b824 read it (data/b824_records_monograph.json)
MONO_CONCEPT = '19675355'
MONO_VERSION = 'v2.0.0'                 # ### block [P]'s version (data/b855_records_monograph.json row.version)
AFFIL = 'SIDE Door research laboratory'
LICENCE_IDS = {'MIT License': 'mit', 'Apache License': 'apache-2.0', 'cc-by-4.0': 'cc-by-4.0'}
TRIAL = '08'
PLANTED = ('actions/' + 'publish', 'actions/' + 'newversion', 'actions/' + 'edit', 'actions/' + 'discard')   # ### the dry control's planted paths, given to is_action() alone
_TOKEN = [None]
_CREATORS = [None]
CALLS = []


def KEEP():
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


def call(method, url, body=None, raw=None, auth=True, ctype='application/json'):
    """(status, json or None): the one door; a path holding /actions/ is refused before any byte is sent"""
    if is_action(url):
        sys.exit('### REFUSED: A CALL TO AN ACTION (%s): NOTHING SENT' % url.split('/api', 1)[-1])
    if method not in ('GET', 'POST', 'PUT', 'DELETE'):
        sys.exit('### REFUSED: THE METHOD %s' % method)
    if method == 'POST' and not url.rstrip('/').endswith('/deposit/depositions'):
        sys.exit('### REFUSED: A POST BUT TO MAKE A DEPOSITION')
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
        sys.exit('### THE FOLDERS NOT IN THEIR LASTING PLACE: run tools/b856_deposit.py complete write first')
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
    if os.path.isfile(STATE):
        return json.load(io.open(STATE, encoding='utf-8'))
    return dict(act='b856', drafts={})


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


def make(d, S):
    if d in S['drafts']:
        print('  %s: A DRAFT OF THIS TOOL`S STANDS (%s): not made again' % (d, S['drafts'][d]['id']))
        return True
    M, F = metadata(d)
    st, js = call('POST', API + '/deposit/depositions', body={'metadata': {'prereserve_doi': True}})
    if st != 201:
        print('  %s: NOT MADE: the deposition not opened (status %s) %s' % (d, st, err_words(js)[:300]))
        return False
    dep = str(js['id'])
    doi = ((js.get('metadata') or {}).get('prereserve_doi') or {}).get('doi')
    S['drafts'][d] = dict(id=dep, doi=doi, html=(js.get('links') or {}).get('html'), made=utc(), by='b856_drafts.py')
    save(S)
    print('  %s: THE DRAFT OPENED: deposition %s, the identifier reserved %s' % (d, dep, doi))
    send_files(dep, js['links']['bucket'], d)
    M['creators'] = creators()
    M['prereserve_doi'] = True
    st, js = call('PUT', API + '/deposit/depositions/' + dep, body={'metadata': M})
    print('    the fields set: status %s %s' % (st, err_words(js)[:400] if st != 200 else ''))
    return st == 200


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
            # ### mended after the trial (R466)(18)(c): the kernel holds no licence file and none is sent; Zenodo gives an open record its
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
    print('b856 -- (R466)(18): THE DRAFTS, THE PART `%s` (tools/b856_drafts.py, %s)' % (part, utc()))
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
        print('### ### **THE DRY RUN: FOLDERS %d SET ; NO CALL TO ZENODO MADE (%d) ; THE DOOR REFUSES THE ACTIONS %s.**' % (n, len(CALLS), refused and refused2))
        return 0 if refused and refused2 and not CALLS else 1
    S = state()
    if part == 'make':
        d = [x for x in folders() if x.startswith(argv[1])][0]
        ok = make(d, S)
        rows = readback(d, S)
        for w, v, e in rows:
            print('    %s: %s %s' % (w, v, e))
        dif = sum(1 for _w, v, _e in rows if v in ('DIFFERS', 'NOT READ', 'NOT MADE'))
        print('### ### **THE DRAFT %s: %s ; READ BACK %s (DIFFERS %d) ; CALLS %d.**' % (d[:2], 'MADE' if ok else 'NOT AS WANTED', 'SAME' if not dif else 'DIFFERS', dif, len(CALLS)))
        return 0 if ok and not dif else 1
    if part in ('kernels', 'papers'):
        ds = [d for d in folders() if (int(d[:2]) <= 19) == (part == 'kernels') and not d.endswith('_monograph') and d[:2] != TRIAL]
        bad = 0
        for d in ds:
            ok = make(d, S)
            rows = readback(d, S)
            dif = [w for w, v, _e in rows if v in ('DIFFERS', 'NOT READ', 'NOT MADE')]
            zd = sum(1 for _w, v, _e in rows if v == 'ZENODO`S DEFAULT')
            print('    read back: %s%s%s' % ('SAME' if not dif else 'DIFFERS', (' (%s)' % '; '.join(dif)) if dif else '',
                                         ' ; THE LICENCE AT ZENODO`S DEFAULT' if zd else ''))
            bad += (not ok) or bool(dif)
        print('### ### **THE %s: %d ; MADE AND READ SAME %d ; NOT AS WANTED %d ; CALLS %d.**' % (part.upper(), len(ds), len(ds) - bad, bad, len(CALLS)))
        return 0 if not bad else 1
    if part == 'reread':
        d = [x for x in folders() if x.startswith(argv[1])][0]
        rows = readback(d, S)
        for w, v, e in rows:
            print('    %s: %s %s' % (w, v, e))
        dif = sum(1 for _w, v, _e in rows if v in ('DIFFERS', 'NOT READ', 'NOT MADE'))
        zd = sum(1 for _w, v, _e in rows if v == 'ZENODO`S DEFAULT')
        print('### ### **THE DRAFT %s READ AGAIN: READ BACK %s (DIFFERS %d) ; ZENODO`S DEFAULT %d ; CALLS %d.**' % (d[:2], 'SAME' if not dif else 'DIFFERS', dif, zd, len(CALLS)))
        return 0 if not dif else 1
    if part == 'remake':
        d = [x for x in folders() if x.startswith(argv[1])][0]
        x = S['drafts'].get(d)
        if not x or x.get('by') != 'b856_drafts.py' or x.get('remade'):
            sys.exit('### NOT A DRAFT THIS TOOL MADE ONCE: NOT TOUCHED')
        st, _js = call('DELETE', API + '/deposit/depositions/' + x['id'])
        print('  %s: THE DRAFT %s DELETED: status %s' % (d, x['id'], st))
        if st not in (201, 204):
            return 1
        del S['drafts'][d]
        save(S)
        ok = make(d, S)
        S['drafts'][d]['remade'] = True
        save(S)
        for w, v, e in readback(d, S):
            print('    %s: %s %s' % (w, v, e))
        return 0 if ok else 1
    if part == 'monograph':
        return monograph(S)
    if part == 'relations':
        return relations(S)
    if part == 'readback':
        return readback_all(S)
    sys.exit('### the part `%s` is not a part of this tool' % part)


def monograph(S):
    d = [x for x in folders() if x.endswith('_monograph')][0]
    st, js = call('GET', API + '/deposit/depositions?status=draft&size=100&all_versions=true')
    if st != 200:
        print('### ### **THE MONOGRAPH`S DRAFT: THE DEPOSITIONS NOT READ (status %s).**' % st)
        return 1
    cand = [x for x in js if str(x.get('conceptrecid')) == MONO_CONCEPT and x.get('submitted') is False]
    print('  the token`s depositions read: %d ; drafts of the monograph`s record (concept %s) not submitted: %d' % (len(js), MONO_CONCEPT, len(cand)))
    if len(cand) != 1:
        print('### ### **THE MONOGRAPH`S DRAFT: NOT FOUND ONCE (%d): NOT MADE.**' % len(cand))
        return 1
    dep = str(cand[0]['id'])
    st, js = call('GET', API + '/deposit/depositions/' + dep)
    doi = ((js.get('metadata') or {}).get('prereserve_doi') or {}).get('doi')
    S['drafts'][d] = dict(id=dep, doi=doi, html=(js.get('links') or {}).get('html'), made=utc(), by='the author`s press, filled by b856_drafts.py')
    save(S)
    pub = json.load(io.open(MONO824, encoding='utf-8'))['row']['public_files']
    rd = {f['key']: f['reading'] for f in pub}
    for f in (js.get('files') or []):
        k = f.get('filename') or f.get('key')
        if k in rd:
            st2, _j = call('DELETE', API + '/deposit/depositions/%s/files/%s' % (dep, f['id']))
            print('    the file %s of the earlier version: %s ; removed, status %s' % (k, rd[k][:60], st2))
        else:
            print('    the file %s of the earlier version: in no reading of the list: LEFT' % k)
    send_files(dep, js['links']['bucket'], d)
    M, F = metadata(d)
    M['version'] = MONO_VERSION
    M['creators'] = creators()
    st, js = call('PUT', API + '/deposit/depositions/' + dep, body={'metadata': M})
    print('    the fields set: status %s %s' % (st, err_words(js)[:400] if st != 200 else ''))
    return 0 if st == 200 else 1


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
    print('### ### **THE RELATIONS: DRAFTS %d SET, NOT SET %d ; RELATIONS %d ; LEFT OUT %d ; CALLS %d.**' % (len(want) - bad, bad, sum(len(v) for v in want.values()), len(left), len(CALLS)))
    return 0 if not bad else 1


def readback_all(S):
    L = ['b856 -- (R466)(18)(f): THE DRAFTS READ BACK (tools/b856_drafts.py readback, %s)' % utc(), '',
         '### one block a record, in the order of opening of data/b855_relations.txt; each draft read from Zenodo and set beside its folder in its lasting place;',
         '### each file by its name, size and the md5 checksum Zenodo gives, computed in the same kind over the folder`s file; each field beside the page text;',
         '### the creator SAME or DIFFERS with no value; no name, no identifier of a person, no folder and no path. NOTHING IS PUBLISHED.', '']
    tot = dict(made=0, same=0, differs=0, notmade=0, zdefault=0)
    for d in folders():
        F = page(d)
        L.append('### record %s, %s' % (d[:2], F['TITLE']))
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
        L.append('')
    L.append('### ### **(18)(f): RECORDS %d ; DRAFTS MADE %d, NOT MADE %d ; READ BACK SAME %d, DIFFERS %d ; THE LICENCE AT ZENODO`S DEFAULT %d ; EACH A DRAFT NOT PUBLISHED ; CALLS %d.**' % (
        len(folders()), tot['made'], tot['notmade'], tot['same'], tot['differs'], tot['zdefault'], len(CALLS)))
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
    print('### written: data/b856_drafts.txt, %d bytes, sha256 %s' % (len(t.encode('utf-8')), sha(t.encode('utf-8'))[:16]))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
