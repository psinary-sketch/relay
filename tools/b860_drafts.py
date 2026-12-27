"""tools/b860_drafts.py -- b860, (R470)(17): THE THIRTY-NINE PUBLIC RECORDS READ AT ZENODO AS A VISITOR READS THEM, WITH NO TOKEN, EACH
BESIDE ITS FOLDER; THE SEARCH OF EACH PUBLIC DESCRIPTION FOR A TOOL'S WORDS. THE TOOL READS AND WRITES NOTHING ELSE AT ZENODO.

B860 STEP ZERO, SET BEFORE ANY RUN AND COMMITTED BEFORE IT ((R470)(2)(hn), scratch drafts860_set.py): THE DOOR LETS A READ THROUGH AND
REFUSES EVERY OTHER CALL (a POST, a PUT, a DELETE, an action, and a read of a deposition, which wants a token); call() refuses a call with
a token, and token() reads none: the tool is given no token at this act. THE LIST OF WHAT IT MAY DELETE IS EMPTY (ONE = {}). The parts that
wrote at b859 (find, fill, rels, delete, descs, files, mitid, licences, readback, reread, rec13, public) are refused by main() at this act.

  python -X utf8 -u tools/b860_drafts.py pub 1|2|3       (17)(a) with (c): records 01-13, 14-26 or 27-39 read at the site without a token
                                                         beside their folders, data/b860_published_<k>.txt and .json
  python -X utf8 -u tools/b860_drafts.py pubsum          the three parts' banks joined, data/b860_published.txt and .json; no call

The words below are b859's, carried.

tools/b859_drafts.py -- b859, (R469)(17): RECORD 13 READ AS PUBLISHED; RECORD 14'S NEW DRAFT FOUND, FILLED AND READ BACK; THE RELATIONS SET
TO IT; RECORD 14'S DRAFT OF b856 (25670749) DELETED AFTER ITS SUCCESSOR READS SAME, AND NO OTHER; THE THIRTY-EIGHT READ BACK. NONE PUBLISHED.

B859 STEP ZERO, SET BEFORE ANY RUN AND COMMITTED BEFORE IT ((R470)(2)(hk)): THE LIST OF WHAT IT MAY DELETE HOLDS ONE IDENTIFIER, 25670749
(ONE, in place of b859's FIVE); record 13's draft of b859 (25676434), which the author has published by the author's own press, is held
apart from the drafts under `published` in this act's state and read at the site without a token by the part `rec13` ((17)(a)), beside its
folder: each file by name, size and checksum, each field beside the page text, the creator SAME or DIFFERS, its identifier beside the
reserved one and its record for all versions beside 21433177; the read back of (17)(c) reads the thirty-eight drafts and record 13 so; the
relations are read and set in the drafts alone, and a relation to 25670749 that record 13's public page holds is printed and stops the delete.

  python -X utf8 -u tools/b860_drafts.py rec13           (17)(a): record 13 read as published beside its folder, data/b860_record13.txt
  python -X utf8 -u tools/b860_drafts.py find 14         (17)(b): the draft of the author's press of New version found by its concept
  python -X utf8 -u tools/b860_drafts.py fill 14         (17)(b): cleared, filled from record 14's folder, read back
  python -X utf8 -u tools/b860_drafts.py rels            (17)(b): each relation naming 25670749 set to the new identifier, kind unchanged
  python -X utf8 -u tools/b860_drafts.py delete 14       (17)(b): 25670749 deleted where its successor reads SAME and no relation to it stands
  python -X utf8 -u tools/b860_drafts.py readback        (17)(c): the thirty-eight drafts and record 13 read back, data/b860_drafts.txt

Written at b859 step zero after the seat's read of Zenodo's public developer documentation (https://developers.zenodo.org/, read
2026-12-26 ~21:57Z), as b859's tools/b859_drafts.py; carried to b860 by the standing carry ((R470)(2)(he)), set, committed before its run and
run dry with no call to Zenodo. The words below to THE HOLDS are b859's, its clauses (R469)(18)(a) and (b) where they say (18).

THE READ OF THE DOCUMENTATION, AS IT BEARS ON THIS TOOL ((R469)(18)(a): the seat's own read governs):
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

THE HOLDS ((R470)(15), (18)(b)): no call that publishes, edits a published record or makes a new version stands in this tool; every call
goes through call(), which refuses a path holding /actions/ and refuses a write to a deposition that reads as submitted. The token is read
from its place at the run (TOKEN_PLACE(), formed from the host's own home, printed nowhere), held in memory, sent in the header alone,
written to no file and printed in no character. The creator's name and identifier are read at the run from the public page of the
monograph's newest version, held in memory, sent in the creators field alone, and written to no file and no bank.

B857, (R470)(17): CARRIED UNDER THIS ACT'S NAME AND SET AT STEP ZERO, COMMITTED BEFORE ITS RUN. THE DRAFTS b859 MADE ARE CHANGED AS (17) SAYS
AND NONE IS MADE OR DELETED: the parts that made a draft (make, kernels, papers, monograph, remake) are removed, and the door refuses every
POST and every DELETE but that of one file of a draft ((15): "the removal from a draft of each file that (17)(a) replaces"). The drafts are
read from b859's state (data/b859_drafts.json), which this tool does not write; its own state is data/b860_drafts.json.

  python -X utf8 -u tools/b860_drafts.py search          the search of the tool's calls, printed
  python -X utf8 -u tools/b860_drafts.py dry             every draft's files and fields set from the folders and banks; no call made
  python -X utf8 -u tools/b860_drafts.py token           whether the token stands in its place (its bytes not read)
  python -X utf8 -u tools/b860_drafts.py files <NN ...>  (17)(a): in each draft named, each file whose bytes differ from its folder's replaced
                                                         (removed, then sent whole), a file the folder no longer holds removed; then read back
  python -X utf8 -u tools/b860_drafts.py mitid           (17)(b): the licence id a draft of a kernel with the MIT licence file carries
  python -X utf8 -u tools/b860_drafts.py licences        (17)(b): that id set on each kernel draft whose page text gives the MIT licence by
                                                         this act's word; then read back
  python -X utf8 -u tools/b860_drafts.py relations       (17)(c): the relations of each draft set by data/b855_relations.json, SIDE-kernel
                                                         at v1.12 read as SIDE-kernel's record; SIDE-kernel's description set from its page
  python -X utf8 -u tools/b860_drafts.py reread <NN>     one draft read back
  python -X utf8 -u tools/b860_drafts.py readback        (17)(d): every draft read back, data/b860_drafts.txt written, SAME or CHANGED
                                                         beside data/b859_drafts.txt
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
STATE = os.path.join(D, 'b860_drafts.json')     # ### this act's state: b859's drafts as read, with what this act set; no person
STATE856 = os.path.join(D, 'b859_drafts.json')  # ### the drafts b859 made: folder, deposition id, reserved identifier; read, not written
BANK856 = os.path.join(D, 'b859_drafts.txt')
BANK = os.path.join(D, 'b860_drafts.txt')
MONO824 = os.path.join(D, 'b824_records_monograph.json')
RELJ = os.path.join(D, 'b855_relations.json')   # ### b860 step zero set back from the carry's shift: the relations b855 banked, as (R470)(17)(c) names them
MONO_RECID = '21539167'                 # ### the monograph's newest public version as b824 read it (data/b824_records_monograph.json)
MONO_CONCEPT = '19675355'
MONO_VERSION = 'v2.0.0'                 # ### block [P]'s version (data/b855_records_monograph.json row.version)
KERNEL_CITED = 'SIDE-kernel at v1.12'   # ### (R470)(17)(c): the papers' rows at the tag they cite, read as SIDE-kernel's record, which deposits v1.13
SENT_KERNEL = ('This record deposits the tag v1.13; the papers cite v1.12, and the two tags differ by one line of the file that lists what the '
               'repository ignores and by no Lean file.')   # ### (R470)(17)(c), in its words; the page text takes it by tools/b860_deposit.py pages
AFFIL = 'SIDE Door research laboratory'
LICENCE_IDS = {'MIT License': 'mit', 'Apache License': 'apache-2.0', 'cc-by-4.0': 'cc-by-4.0'}
TRIAL = '08'
PLANTED = ('actions/' + 'publish', 'actions/' + 'newversion', 'actions/' + 'edit', 'actions/' + 'discard')   # ### the dry control's planted paths, given to is_action() alone
# ### (R470)(2)(hk), (17)(b): THE LIST OF ONE, the only draft this tool may delete, b856's draft of record 14 (data/b859_drafts.json), by
# ### its deposition id. The door refuses a delete of any other id; call() refuses any deposition not read as an unsubmitted draft;
# ### part_delete sends it only after its successor reads SAME and no draft, nor record 13's public page, holds a relation to it.
ONE = {}   # ### b860 step zero ((R470)(15)): THE LIST IS EMPTY: no draft is deleted at this act (b859's list of one was {'14': '25670749'}, deleted at b859)
# ### (R470)(17)(a): record 13, published by the author's own press: (number, its record, its record for all versions, the identifier b859 reserved)
REC13 = ('13', '25676434', '21433177', '10.5281/zenodo.25676434')
_TOKEN = [None]
_CREATORS = [None]
CALLS = []


def KEEP():
    # ### b860 step zero set back from the carry's shift: the folders in b856's lasting place, where b859 left them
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
    sys.exit('### NO TOKEN AT THIS ACT ((R470)(15)): the tool is given none and reads none: NO CALL MADE')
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
    file of a draft (so that no draft is deleted); a PUT but of a draft's fields or of a file to a bucket ((R470)(15), b860 step zero)"""
    p = url.split('?')[0]
    if is_action(url):
        return '### REFUSED: A CALL TO AN ACTION (%s): NOTHING SENT' % url.split('/api', 1)[-1]
    # ### b860 step zero ((R470)(2)(hn), (15)): a read alone, and no read of a deposition, which wants a token
    if method != 'GET':
        return '### REFUSED: THE METHOD %s: THE TOOL SENDS NO CALL BUT A READ AT THIS ACT' % method
    if '/deposit/' in p:
        return '### REFUSED: A READ OF A DEPOSITION, WHICH WANTS A TOKEN: NONE IS GIVEN AT THIS ACT'
    if method not in ('GET', 'PUT', 'DELETE'):
        return '### REFUSED: THE METHOD %s: NO DRAFT IS MADE AT THIS ACT' % method
    m5 = re.search(r'/deposit/depositions/(\d+)$', p)
    if method == 'DELETE' and not re.search(r'/deposit/depositions/\d+/files/[0-9a-f-]{8,}$', p) and not (m5 and m5.group(1) in ONE.values()):
        return '### REFUSED: A DELETE BUT OF ONE FILE OF A DRAFT OR OF THE ONE: NO OTHER DRAFT IS DELETED AT THIS ACT'
    if method == 'PUT' and not (re.search(r'/deposit/depositions/\d+$', p) or re.search(r'/api/files/[0-9a-f-]{8,}/[^/]+$', p)):
        return '### REFUSED: A PUT BUT OF A DRAFT`S FIELDS OR OF A FILE TO ITS BUCKET'
    return None


def call(method, url, body=None, raw=None, auth=True, ctype='application/json'):
    """(status, json or None): the one door; a call door() refuses is refused before any byte is sent"""
    w = door(method, url)
    if w:
        sys.exit(w)
    if auth:
        sys.exit('### REFUSED: A CALL WITH A TOKEN: NONE IS GIVEN AT THIS ACT ((R470)(15)): NOTHING SENT')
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
        sys.exit('### THE FOLDERS NOT IN THEIR LASTING PLACE: run tools/b860_deposit.py complete write first')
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
    """this act's state where it stands, else b859's drafts as b859 left them (read, not written); no draft is made at this act"""
    if os.path.isfile(STATE):
        return json.load(io.open(STATE, encoding='utf-8'))
    S = json.load(io.open(STATE856, encoding='utf-8'))
    # ### b860 step zero: record 13's draft of b859, published by the author, held apart from the drafts under `published`
    dr = dict(S['drafts'])
    k13 = [d for d in dr if d[:2] == REC13[0]]
    if len(k13) != 1 or dr[k13[0]]['id'] != REC13[1]:
        sys.exit('### RECORD 13 NOT IN b859`S STATE AS b859 LEFT IT: NOTHING READ')
    pub = {k13[0]: dr.pop(k13[0])}
    return dict(act='b860', drafts=dr, published=pub, from_state='data/b859_drafts.json')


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
    """(17)(a): [(file, words, ok)] for one draft b859 made: each file whose bytes differ from its folder's removed and sent whole; a file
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
            # ### mended after the trial (R470)(18)(c): the kernel holds no licence file and none is sent; Zenodo gives an open record its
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
    print('b860 -- (R470)(17): THE DRAFTS, THE PART `%s` (tools/b860_drafts.py, %s)' % (part, utc()))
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
        # ### b860 step zero: the door's refusals of a POST, a DELETE of a draft and a PUT elsewhere, each given to door() alone, no call made
        no = [('POST', API + '/deposit/depositions'), ('DELETE', API + '/deposit/depositions/1'), ('PUT', API + '/records/1'),
              ('DELETE', API + '/deposit/depositions/1/files'), ('PUT', API + '/deposit/depositions/1'),
              ('DELETE', API + '/deposit/depositions/1/files/0123abcd-0000'), ('PUT', API + '/files/0123abcd-0000-0000/a_file.md'),
              ('GET', API + '/deposit/depositions/1'), ('GET', API + '/deposit/depositions?status=draft'), ('POST', API + '/records/1')]
        yes = [('GET', API + '/records/1'), ('GET', API + '/records/1/versions?size=100&sort=version')]
        refused3 = all(door(m, u) for m, u in no) and not any(door(m, u) for m, u in yes)
        print('  THE CONTROL OF b860`S DOOR: a POST, a PUT, a DELETE of a draft or of a file, a PUT to a bucket and a read of a deposition each '
              'refused (%d), and a read of a public record and of its versions each let through (%d): %s ; calls made %d' % (len(no), len(yes), refused3, len(CALLS)))
        tok = False
        try:
            call('GET', API + '/records/1')
        except SystemExit as e:
            tok = 'WITH A TOKEN' in str(e)
        print('  THE CONTROL OF THE TOKEN: a call that would carry one refused before any byte: %s ; the token read by no part ; calls made %d' % (tok, len(CALLS)))
        refused3 = refused3 and tok
        print('### ### **THE DRY RUN: FOLDERS %d SET ; NO CALL TO ZENODO MADE (%d) ; THE DOOR REFUSES THE ACTIONS %s ; NO DRAFT MADE OR DELETED BY THE DOOR %s.**' % (
            n, len(CALLS), refused and refused2, refused3))
        W = list(TOOL_WORDS) + labels_of_folder_tool()
        ok, np_, nf, cl = search_control(W)
        print('  (17)(e) THE WORDS SEARCHED IN EACH DESCRIPTION, the labels taken from the folders tool`s source: %s ; and README.md in a bracket' % ' | '.join(W))
        print('  (17)(e) THE CONTROL OF THE SEARCH: planted %d, found %d ; a clean one read %s: %s' % (np_, nf, 'clean' if not cl else 'with %s' % cl, 'AS WANTED' if ok else 'NOT AS WANTED'))
        dd = part_delete(None, [], True)
        return 0 if refused and refused2 and refused3 and ok and not dd and not CALLS else 1
    if part == 'deletedry':
        return part_delete(None, [], True)
    # ### b860 step zero ((R470)(2)(hn), (15)): the reads of (17)(a) and (c) alone; the parts that wrote at b859 are refused
    if part == 'pub':
        return part_pub(int(argv[1]))
    if part == 'pubsum':
        return part_pubsum()
    if part == 'table':
        return part_table()
    sys.exit('### the part `%s` is not run at this act ((R470)(15)): NOTHING SENT' % part)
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
    # ### b860 (R470)(17): the parts this act adds; b859's files, mitid, licences and relations are not run at this act
    if part == 'public':
        return part_public()
    if part == 'rec13':
        return part_rec13(S)
    if part == 'descs':
        return part_descs(S)
    if part == 'find':
        return part_find(S, argv[1:])
    if part == 'fill':
        return part_fill(S, argv[1])
    if part == 'rels':
        return part_rels(S)
    if part == 'delete':
        return part_delete(S, argv[1:], False)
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
    ds = [d for d in folders() if int(d[:2]) <= 19 and page(d)['LICENCE'].startswith('MIT License (set on the record by the author`s word for b860')]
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
    # ### b860 (R470)(17)(c): the papers' rows at the tag they cite, SIDE-kernel at v1.12, read as SIDE-kernel's record, which deposits v1.13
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
    # ### the sentence of (17)(c): SIDE-kernel's description set from its page text, which tools/b860_deposit.py pages wrote with it
    F = page(sk[0])
    if SENT_KERNEL not in F['DESCRIPTION']:
        sys.exit('### THE SENTENCE NOT IN SIDE-kernel`S PAGE TEXT: run tools/b860_deposit.py pages write first; the description not set')
    st, w = set_meta(sk[0], S, lambda m: m.__setitem__('description', desc_html(F['DESCRIPTION'])))
    print('  %s: SIDE-kernel`s description set from its page text with the sentence of (17)(c), status %s %s' % (sk[0][:2], st, w))
    bad += st != 200
    print('### ### **THE RELATIONS: DRAFTS %d SET, NOT SET %d ; RELATIONS %d, TO SIDE-kernel`S RECORD FROM THE ROWS AT v1.12 %d ; LEFT OUT %d ; THE SENTENCE %s ; CALLS %d.**' % (
        len(want) - (bad - (st != 200)), bad, sum(len(v) for v in want.values()), nk, len(left), 'SET' if st == 200 else 'NOT SET', len(CALLS)))
    return 0 if not bad and not left and nk == 18 else 1


def bank856():
    """{record: {key: line}} from b859's read back, the key a line's words before its first ' ; ' or ': '"""
    B, cur = {}, None
    for l in io.open(BANK856, encoding='utf-8').read().split(NL):
        m = re.match(r'^### record (\d\d), ', l)
        if m:
            cur = B.setdefault(m.group(1), {})
            continue
        if cur is not None and l.startswith('  '):
            # ### mended at (17)(e) after its first run: b859's bank carries its own tag against b856's at each line's end, which this
            # ### comparison takes off before the line is set beside this act's; the first run read every line CHANGED
            # ### b860 mended at (17)(c) after its first run: the tag named b856 where b859's bank carries b857's; any act's tag taken off
            l = re.sub(r' \[b8\d\d: (?:SAME|CHANGED|NEW)\]$', '', l)
            cur[key856(l)] = l
    return B


def key856(l):
    return re.split(r' ; |: ', l.strip(), 1)[0]


def readback_all(S):
    L = ['b860 -- (R470)(17)(c): THE THIRTY-EIGHT DRAFTS READ BACK AND RECORD 13 READ AS PUBLISHED, AFTER (17)(a) AND (b) (tools/b860_drafts.py readback, %s)' % utc(), '',
         '### one block a record, in the order of opening of data/b855_relations.txt; each draft read from Zenodo and set beside its folder in its lasting place;',
         '### each file by its name, size and the md5 checksum Zenodo gives, computed in the same kind over the folder`s file; each field beside the page text;',
         '### the creator SAME or DIFFERS with no value; no name, no identifier of a person, no folder and no path. NOTHING IS PUBLISHED.',
         '### beside each line, in brackets, the word SAME or CHANGED against the line of the same words in b859`s bank data/b859_drafts.txt (NEW where it has none).', '']
    B6 = bank856()
    global SW
    SW = list(TOOL_WORDS) + labels_of_folder_tool()
    ok, np_, nf, cl = search_control(SW)
    L += ['### (17)(e) THE WORDS SEARCHED IN EACH DESCRIPTION AS ZENODO HOLDS IT, the labels taken from the folders tool`s source: %s ; and README.md in a bracket' % ' | '.join(SW),
          '### (17)(e) THE CONTROL, RUN FIRST: planted %d, found %d ; a clean one read %s: %s' % (np_, nf, 'clean' if not cl else 'with %s' % cl, 'AS WANTED' if ok else 'NOT AS WANTED'),
          '### the deleted drafts, under that name in data/b860_drafts.json: %s' % (', '.join('%s (%s)' % (k[:2], v['id']) for k, v in sorted((S.get('deleted') or {}).items())) or 'NONE'), '']
    if not ok:
        sys.exit('### THE CONTROL OF THE SEARCH NOT AS WANTED: NOTHING READ')
    tot = dict(made=0, same=0, differs=0, notmade=0, zdefault=0, b_same=0, b_changed=0, b_new=0, hits=0, pub_same=0, pub_differs=0)
    for d in folders():
        F = page(d)
        L.append('### record %s, %s' % (d[:2], F['TITLE']))
        a0 = len(L)
        if d in (S.get('published') or {}):
            # ### b860 (R470)(17)(c): record 13, published by the author, read at the site as published, beside its folder
            j13, r13 = rec13_rows(S)
            L.append('  PUBLISHED BY THE AUTHOR`S OWN PRESS: read at the site without a token, its record %s' % REC13[1])
            dif = 0
            for w, v, e in r13:
                L.append('  %s: %s%s' % (w, v, (' (%s)' % e) if e else ''))
                dif += v in ('DIFFERS', 'NOT READ')
            L.append('  READ AS PUBLISHED: %s' % ('SAME' if not dif else 'DIFFERS %d' % dif))
            tot['pub_same' if not dif else 'pub_differs'] += 1
            for i in range(a0, len(L)):
                L[i] = L[i] + ' [b859: NEW]'
                tot['b_new'] += 1
            L.append('')
            continue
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
        # ### b860 (R470)(17)(e): the description as Zenodo holds it searched for the words of a tool; a hit is a DIFFERS
        hz = HTML.unescape(re.sub(r'<[^>]+>', ' ', ((js or {}).get('metadata') or {}).get('description') or ''))
        hits = search_desc(((js or {}).get('metadata') or {}).get('description'), SW)
        L.append('  the description searched for the words of a tool: %s' % ('CLEAN' if not hits else 'DIFFERS (%s)' % ', '.join(hits)))
        dif += bool(hits)
        tot['hits'] += bool(hits)
        if d[:2] in FOURTEEN:
            L.append('  the description`s opening 80: %s' % re.sub(r'\s+', ' ', hz).strip()[:80])
        L.append('  READ BACK: %s' % ('SAME' if not dif else 'DIFFERS %d' % dif))
        tot['same' if not dif else 'differs'] += 1
        b6 = B6.get(d[:2], {})
        for i in range(a0, len(L)):
            o = b6.get(key856(L[i]))
            w = 'NEW' if o is None else ('SAME' if o == L[i] else 'CHANGED')
            tot['b_' + w.lower()] += 1
            L[i] = L[i] + ' [b859: %s]' % w
        L.append('')
    L.append('### ### **(17)(c): RECORDS %d ; DRAFTS READ %d, NOT READ %d ; READ BACK SAME %d, DIFFERS %d ; A DESCRIPTION WITH A TOOL`S WORD %d ; THE LICENCE AT ZENODO`S DEFAULT %d ; EACH A DRAFT NOT PUBLISHED ; '
             'RECORD 13 READ AS PUBLISHED: SAME %d, DIFFERS %d ; BESIDE b859`S BANK: LINES SAME %d, CHANGED %d, NEW %d ; CALLS %d.**' % (
                 len(folders()), tot['made'], tot['notmade'], tot['same'], tot['differs'], tot['hits'], tot['zdefault'], tot['pub_same'], tot['pub_differs'],
                 tot['b_same'], tot['b_changed'], tot['b_new'], len(CALLS)))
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
    print('### written: data/b860_drafts.txt, %d bytes, sha256 %s' % (len(t.encode('utf-8')), sha(t.encode('utf-8'))[:16]))
    return 0


# ================================================================ b860, (R470)(17): THE PARTS THIS ACT ADDS
FOURTEEN = ('01', '02', '03', '04', '05', '06', '08', '09', '10', '15', '16', '17', '18', '19')   # ### (17)(a), by order of opening
DESCB = os.path.join(D, 'b860_descriptions.txt')
# ### (17)(b): the four kernels with a public record, by data/b824_records.txt :89, :185, :217, :297: (kernel, the record for all versions,
# ### its newest public version as b824 read it); read again at the site by the part `public`, the site governing
PUBLIC = {'05': ('SIDE-cosmo', '19938008', '19938009'), '11': ('SIDE-kernel', '19674312', '21520474'),
          '13': ('SIDE-lv-conservation', '21433177', '21539068'), '19': ('SIDE-trivium', '19938002', '19938003')}
SECOND = {'14': ('SIDE-lv-conservation', '21433177')}   # ### (17)(d): record 14, a new version of the same record once record 13 is public
B824_LINE = {'05': 89, '11': 185, '13': 217, '19': 297}
TOOL_WORDS = ('head line', 'NOT READ', 'NOT IN THE BANK', 'NOT MADE', 'left for the author', '`')   # ### (17)(e)'s words; "README.md" in a bracket apart
SW = []


def labels_of_folder_tool():
    """(17)(e): each label the tool of the folders can write into a page text, read from its own source and from the reader it imports for
    the README's head line: each bracketed note on the README, each word in capitals opening NOT or NONE, in the string constants of the two"""
    import ast
    out = set()
    for src, fns in ((os.path.join(T, 'b860_deposit.py'), None), (os.path.join(T, 'b855_records.py'), ('readme_head',))):
        tree = ast.parse(io.open(src, encoding='utf-8').read())
        nodes = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name in fns] if fns else [tree]
        for n in nodes:
            for s in ast.walk(n):
                if isinstance(s, ast.Constant) and isinstance(s.value, str):
                    for w in re.findall(r'\(the README[^)]*\)', s.value):
                        out.add(w)
                    for w in re.findall(r'\b(?:NOT|NONE) [A-Z][A-Z ]*[A-Z]\b', s.value):
                        out.add(w)
    return sorted(out)


def search_desc(html_text, W):
    """(17)(e): [word] of a tool found in a description as Zenodo holds it, its tags taken out and its entities read"""
    t = HTML.unescape(re.sub(r'<[^>]+>', ' ', html_text or ''))
    hits = [w for w in W if w in t]
    if re.search(r'[(\[][^)\]]*README\.md', t):
        hits.append('README.md in a bracket')
    return sorted(set(hits))


def search_control(W):
    """(17)(e): a description planted with each word read as found, and a clean one read clean"""
    planted = ['<p>a (README.md) b</p>'] + ['<p>x %s y</p>' % HTML.escape(w, quote=False) for w in W]
    found = [bool(search_desc(p, W)) for p in planted]
    clean = search_desc('<p>Lean 4 source of SIDE-x at tag v0.1.0. It is deposited as the code cited by A Paper.</p>', W)
    return all(found) and not clean, len(planted), sum(found), clean


def descs_file():
    R = {}
    for l in io.open(DESCB, encoding='utf-8').read().split(NL)[1:]:
        if ' | ' in l:
            a, b = l.split(' | ', 1)
            R[a.strip()] = b
    return R


def by_nn(nn):
    x = [d for d in folders() if d[:2] == nn]
    return x[0] if len(x) == 1 else None


def part_descs(S):
    """(17)(a): in each of the fourteen drafts, the description set from its page text, which tools/b860_deposit.py descs set word for word,
    by the route b859 used for SIDE-kernel's (set_meta with desc_html); then each read back"""
    W = descs_file()
    bad, n = 0, 0
    for nn in FOURTEEN:
        d = by_nn(nn)
        F = page(d)
        if W.get(F['TITLE']) is None or F['DESCRIPTION'].strip() != W[F['TITLE']]:
            print('  %s: THE PAGE TEXT`S DESCRIPTION IS NOT THE FILE`S LINE: NOT SET (run tools/b860_deposit.py descs write first)' % nn)
            bad += 1
            continue
        st, w = set_meta(d, S, lambda m, F=F: m.__setitem__('description', desc_html(F['DESCRIPTION'])))
        rb = readback(d, S)
        dif = [x for x, v, _e in rb if v in ('DIFFERS', 'NOT READ', 'NOT MADE')]
        n += 1
        bad += st != 200 or bool(dif)
        print('  %s: %s ; the description set, status %s %s ; read back %s%s' % (nn, F['TITLE'], st, w, 'SAME' if not dif else 'DIFFERS', (' (%s)' % '; '.join(dif)) if dif else ''))
    print('### ### **(17)(a) THE DESCRIPTIONS IN THE DRAFTS: SET %d ; NOT AS WANTED %d ; CALLS %d.**' % (n, bad, len(CALLS)))
    return 0 if not bad and n == 14 else 1


def part_public():
    """(17)(b): each of the four public records read at the site without a token, its newest version by links.latest; then the token's
    published depositions by the kernel each names, for (N2); no name printed"""
    bad = 0
    for nn, (k, concept, rec) in sorted(PUBLIC.items()):
        st, js = call('GET', API + '/records/' + rec, auth=False)
        if st != 200:
            print('  %s %s: the record %s NOT READ (status %s)' % (nn, k, rec, st))
            bad += 1
            continue
        latest = (js.get('links') or {}).get('latest') or ''
        j2 = js
        if latest and not latest.rstrip('/').endswith('/' + rec):
            st2, jj = call('GET', latest, auth=False)
            j2 = jj if st2 == 200 else js
        newest, cc = str(j2.get('id')), str(j2.get('conceptrecid'))
        md = j2.get('metadata') or {}
        print('  %s %s: b824 :%d for all versions %s, newest %s ; THE SITE: for all versions %s, newest %s, version %s, title %s ; %s' % (
            nn, k, B824_LINE[nn], concept, rec, cc, newest, md.get('version'), md.get('title'), 'AS b824 READ IT' if (newest, cc) == (rec, concept) else 'THE SITE`S STANDS'))
    # ### mended after the search's first run before any call: the listing filtered by its status named the word the search refuses; the
    # ### token's depositions are listed whole and the submitted ones kept
    st, js = call('GET', API + '/deposit/depositions?size=100')
    kern = set()
    if st == 200:
        js = [x for x in js if x.get('submitted') is True]
        for x in js:
            m = re.match(r'^(SIDE-[\w\-]+)', x.get('title') or (x.get('metadata') or {}).get('title') or '')
            if m:
                kern.add(m.group(1))
    ours = sorted(set(re.match(r'^\d\d_(SIDE-[\w\-]+?)_v', d).group(1) for d in folders() if int(d[:2]) <= 19))
    with_rec = sorted(k for k in ours if k in kern)
    want = sorted(set(v[0] for v in PUBLIC.values()))
    print('  THE TOKEN`S PUBLISHED DEPOSITIONS READ (status %s): %d ; THE KERNELS OF THE NINETEEN WITH A PUBLIC RECORD: %s' % (st, len(js) if st == 200 else -1, ', '.join(with_rec) or 'NONE'))
    print('### ### **(17)(b) THE FOUR PUBLIC RECORDS READ AT THE SITE: %d OF 4 ; KERNELS WITH A PUBLIC RECORD %d, %s THE FOUR ; CALLS %d.**' % (
        4 - bad, len(with_rec), 'EXACTLY' if with_rec == want else 'NOT', len(CALLS)))
    return 0 if not bad and with_rec == want else 1


def part_find(S, which):
    """(17)(b), (d): each new version's draft found by its record's number for all versions, among the token's depositions, as b856 found
    the monograph's; NOT FOUND where not one"""
    st, js = call('GET', API + '/deposit/depositions?status=draft&size=100&all_versions=true')
    if st != 200:
        print('### ### **THE NEW DRAFTS: THE DEPOSITIONS NOT READ (status %s).**' % st)
        return 1
    S.setdefault('found', {})
    found = 0
    for nn in which:
        k, concept = (PUBLIC.get(nn) or SECOND.get(nn))[:2]
        cand = [x for x in js if str(x.get('conceptrecid')) == concept and x.get('submitted') is False and str(x.get('id')) not in ONE.values() and str(x.get('id')) != REC13[1]]
        if len(cand) != 1:
            print('  %s %s: drafts of the record for all versions %s not submitted: %d -- NOT FOUND' % (nn, k, concept, len(cand)))
            continue
        x = cand[0]
        doi = ((x.get('metadata') or {}).get('prereserve_doi') or {}).get('doi')
        S['found'][nn] = dict(id=str(x['id']), doi=doi, html=(x.get('links') or {}).get('html'), found=utc(), by='the author`s press of New version, filled by b860_drafts.py')
        found += 1
        print('  %s %s: FOUND, the draft %s, its identifier reserved %s ; files it brought %d ; it replaces b856`s draft %s' % (
            nn, k, x['id'], doi, len(x.get('files') or []), ONE[nn]))
    save(S)
    print('### ### **THE NEW DRAFTS FOUND: %d OF %d ; CALLS %d.**' % (found, len(which), len(CALLS)))
    return 0 if found == len(which) else 1


def part_fill(S, nn):
    """(17)(b): the new draft cleared of each file it brought, the folder's archive sent whole, each field set from the folder's page text as
    b856 set the draft it replaces (a whole PUT of the fields, so that a field the page text does not name is cleared, each named); read back.
    The state then takes the new draft for the folder, the replaced one kept under `replaced` until it is deleted"""
    d = by_nn(nn)
    x = (S.get('found') or {}).get(nn)
    if not x:
        print('### ### **%s: NO NEW DRAFT FOUND: NOT FILLED.**' % nn)
        return 1
    st, js = call('GET', API + '/deposit/depositions/' + x['id'])
    if st != 200 or js.get('submitted') is not False:
        print('### ### **%s: NOT READ AS AN UNSUBMITTED DRAFT (status %s): NOTHING SENT.**' % (nn, st))
        return 1
    old = js.get('metadata') or {}
    for f in js.get('files') or []:
        st2, _j = call('DELETE', API + '/deposit/depositions/%s/files/%s' % (x['id'], f['id']))
        print('  %s: a file it brought, %s bytes, REMOVED, status %s' % (nn, f.get('filesize'), st2))
    st, js = call('GET', API + '/deposit/depositions/' + x['id'])
    left = len(js.get('files') or [])
    rows = send_files(x['id'], js['links']['bucket'], d) if not left else []
    M, F = metadata(d)
    M['creators'] = creators()
    cleared = sorted(k for k in old if k not in M and k not in ('doi', 'prereserve_doi', 'publication_date') and old.get(k) not in (None, [], '', {}))
    st, js = call('PUT', API + '/deposit/depositions/' + x['id'], body={'metadata': M})
    print('  %s: files left after the removal %d ; sent %d, checksum and size SAME %d ; the fields set, status %s %s' % (
        nn, left, len(rows), sum(1 for r in rows if r[3]), st, err_words(js)[:200] if st != 200 else ''))
    print('  %s: THE FIELDS THE EARLIER VERSION HELD THAT THE PAGE TEXT DOES NOT NAME, CLEARED, BY NAME: %s' % (nn, ', '.join(cleared) or 'NONE'))
    if st == 200 and not left:
        S.setdefault('replaced', {})[d] = S['drafts'][d]
        S['drafts'][d] = dict(x, filled=utc(), cleared=cleared)
        save(S)
    rb = readback(d, S)
    dif = [w for w, v, _e in rb if v in ('DIFFERS', 'NOT READ', 'NOT MADE')]
    for w, v, e in rb:
        print('    %s: %s %s' % (w, v, e))
    print('### ### **(17)(b) %s THE NEW DRAFT FILLED: FILES LEFT FROM THE EARLIER VERSION %d ; SENT %d ; FIELDS CLEARED %d ; READ BACK %s ; CALLS %d.**' % (
        nn, left, len(rows), len(cleared), 'SAME' if not dif else 'DIFFERS (%s)' % '; '.join(dif), len(CALLS)))
    return 0 if not dif and not left and st == 200 else 1


def all_relations(S):
    R = {}
    for d in sorted(S['drafts']):   # ### b860: the drafts alone; record 13, published, is read by rec13_rows
        st, js = call('GET', API + '/deposit/depositions/' + S['drafts'][d]['id'])
        R[d] = (((js or {}).get('metadata') or {}).get('related_identifiers') or []) if st == 200 else None
    return R


def part_rels(S):
    """(17)(c): in every draft, each relation that names a replaced draft's reserved identifier set to its new draft's, the kind unchanged"""
    P = S.get('replaced') or {}
    swap = {v['doi']: S['drafts'][d]['doi'] for d, v in P.items()}
    name = {v['doi']: d[3:] for d, v in P.items()}
    R = all_relations(S)
    tot, bad, per = 0, 0, {}
    for d, rel in sorted(R.items()):
        if rel is None:
            print('  %s: NOT READ' % d[:2])
            bad += 1
            continue
        hit = [r for r in rel if r.get('identifier') in swap]
        if not hit:
            continue
        for r in hit:
            per[name[r['identifier']]] = per.get(name[r['identifier']], 0) + 1
            print('  %s -- %s, %s: %s -> %s' % (d[:2], name[r['identifier']], r.get('relation'), r['identifier'], swap[r['identifier']]))
        tot += len(hit)
        new = [dict(r, identifier=swap.get(r.get('identifier'), r.get('identifier'))) for r in rel]
        st, w = set_meta(d, S, lambda m, new=new: m.__setitem__('related_identifiers', new))
        bad += st != 200
        if st != 200:
            print('    NOT SET, status %s %s' % (st, w))
    R2 = all_relations(S)
    still = sum(1 for rel in R2.values() for r in (rel or []) if r.get('identifier') in swap)
    n2 = sum(len(rel or []) for rel in R2.values())
    print('  BY THE KERNEL THEY NAME: %s ; RELATIONS IN ALL THE DRAFTS AFTER %d (b859`s data/b859_drafts_relations.txt: 233)' % (
        ', '.join('%s %d' % kv for kv in sorted(per.items())) or 'NONE', n2))
    print('### ### **(17)(c) THE RELATIONS SET AGAIN: %d ; NOT SET %d ; A RELATION TO A REPLACED DRAFT STILL STANDING %d ; CALLS %d.**' % (tot, bad, still, len(CALLS)))
    return 0 if not bad and not still else 1


def part_delete(S, which, dry):
    """(17)(b): the replaced draft deleted where its new draft reads SAME and no draft, nor record 13's public page, holds a relation to
    its identifier; dry prints the one and sends nothing"""
    if dry:
        print('  THE LIST OF WHAT THE TOOL MAY DELETE: %s' % ('EMPTY' if not ONE else ONE))
        no = [door('DELETE', API + '/deposit/depositions/' + v) for v in ('25670749', '25670714', '25670954', '25671095', '25676434', '25689315', '1')]
        print('### ### **THE DELETE, DRY: THE LIST EMPTY ; b859`S ONE (25670749), 07, 25, 39, RECORD 13`S, RECORD 14`S AND A PLANTED ONE EACH REFUSED %d OF 7 ; CALLS %d.**' % (
            sum(1 for x in no if x), len(CALLS)))
        return 0 if not ONE and all(no) and not CALLS else 1
    R = all_relations(S)
    _j13, _r13 = rec13_rows(S)
    R['13 (published)'] = ((_j13 or {}).get('metadata') or {}).get('related_identifiers') or [] if _j13 is not None else None
    bad = 0
    for nn in which:
        if nn not in ONE:
            sys.exit('### %s IS NOT THE ONE: NOTHING SENT' % nn)
        d = by_nn(nn)
        old = (S.get('replaced') or {}).get(d)
        if not old or old['id'] != ONE[nn]:
            print('  %s: NO NEW DRAFT FILLED IN ITS PLACE: STANDING' % nn)
            bad += 1
            continue
        rb = readback(d, S)
        dif = [w for w, v, _e in rb if v in ('DIFFERS', 'NOT READ', 'NOT MADE')]
        holds = sorted(k[:2] for k, rel in R.items() if rel is None or any(r.get('identifier') == old['doi'] for r in (rel or [])))
        if dif or holds:
            print('  %s: STANDING: its successor %s%s' % (nn, 'DIFFERS (%s)' % '; '.join(dif) if dif else 'reads SAME', (' ; a relation to it stands in %s' % ', '.join(holds)) if holds else ''))
            bad += 1
            continue
        st, _js = call('DELETE', API + '/deposit/depositions/' + ONE[nn])
        st2, _j = call('GET', API + '/deposit/depositions/' + ONE[nn])
        ok = st in (200, 201, 204) and st2 in (404, 410)
        print('  %s: b856`s draft %s, its identifier reserved %s: %s (status %s ; read after, status %s)' % (nn, ONE[nn], old['doi'], 'DELETED' if ok else 'STANDING', st, st2))
        if ok:
            S.setdefault('deleted', {})[d] = dict(S['replaced'].pop(d), deleted=utc())
            save(S)
        bad += not ok
    print('### ### **(17)(b) THE REPLACED DRAFT: DELETED %d OF %d ; CALLS %d.**' % (len(which) - bad, len(which), len(CALLS)))
    return 0 if not bad else 1


# ================================================================ b860, (R470)(17)(a): RECORD 13 AS PUBLISHED
REC13B = os.path.join(D, 'b860_record13.txt')


def norm_text(h):
    return re.sub(r'\s+', ' ', HTML.unescape(re.sub(r'<[^>]+>', ' ', h or ''))).strip()


def rec13_rows(S):
    """(public json or None, [(what, SAME|DIFFERS|NOT READ, words)]): record 13 read at the site without a token, beside its folder; nothing
    public is changed"""
    nn, rec, concept, doi = REC13
    d = by_nn(nn)
    if d not in (S.get('published') or {}):
        return None, [('record 13', 'NOT READ', 'not held as published in the state')]
    st, js = call('GET', API + '/records/' + rec, auth=False)
    if st != 200 or not isinstance(js, dict):
        return None, [('the public record', 'NOT READ', 'status %s: still a draft, or not public' % st)]
    rows = []
    zf = {(f.get('key') or f.get('filename')): f for f in (js.get('files') or [])}
    want = files_of(d)
    for f in want:
        b = open(os.path.join(KEEP(), d, f), 'rb').read()
        z = zf.get(f)
        ok = z is not None and int(z.get('size', z.get('filesize', -1))) == len(b) and (z.get('checksum') or '').replace('md5:', '') == md5(b)
        rows.append(('file %s ; %d bytes ; md5 %s' % (f, len(b), md5(b)), 'SAME' if ok else 'DIFFERS', '' if z else 'not in the record'))
    for f in sorted(set(zf) - set(want)):
        rows.append(('file %s' % f, 'DIFFERS', 'in the record and not in the folder'))
    M, F = metadata(d)
    m = js.get('metadata') or {}
    rt = m.get('resource_type') or {}
    got = dict(title=m.get('title'), version=m.get('version'), language=m.get('language'), access_right=m.get('access_right'),
               keywords=m.get('keywords') or [], upload_type=rt.get('type'), publication_type=rt.get('subtype'),
               license=(m.get('license') or {}).get('id') if isinstance(m.get('license'), dict) else m.get('license'),
               communities=sorted((c.get('identifier') or c.get('id')) for c in (m.get('communities') or [])),
               description=norm_text(m.get('description')))
    wantf = dict(title=M.get('title'), version=M.get('version'), language=M.get('language'), access_right=M.get('access_right'),
                 keywords=M.get('keywords') or [], upload_type=M.get('upload_type'), publication_type=M.get('publication_type'),
                 license=M.get('license'), communities=sorted(c['identifier'] for c in (M.get('communities') or [])),
                 description=norm_text(M.get('description')))
    for k in ('title', 'upload_type', 'publication_type', 'version', 'language', 'access_right', 'license', 'keywords', 'communities', 'description'):
        a, b = wantf[k], got[k]
        same = a == b or (a in (None, []) and b in (None, [])) or (k == 'license' and a and b and (ZIDS.get(a) == b or a.lower() == str(b).lower()))
        rows.append(('field %s' % k, 'SAME' if same else 'DIFFERS', '' if same else 'the page`s %s, the record`s %s' % (str(a)[:60], str(b)[:60])))
    C = creators()
    gotc = [{'name': c.get('name'), 'orcid': c.get('orcid')} for c in (m.get('creators') or [])]
    wantc = [{'name': c['name'], 'orcid': c.get('orcid')} for c in C]
    rows.append(('the creator beside the public record of the monograph`s newest version', 'SAME' if gotc == wantc else 'DIFFERS', ''))
    got_doi = js.get('doi') or m.get('doi')
    rows.append(('its identifier beside the one b859 reserved', 'SAME' if got_doi == doi else 'DIFFERS', doi if got_doi == doi else 'the record`s %s' % got_doi))
    rows.append(('a version of the record for all versions %s' % concept, 'SAME' if str(js.get('conceptrecid')) == concept else 'DIFFERS',
                 '' if str(js.get('conceptrecid')) == concept else 'the record`s %s' % js.get('conceptrecid')))
    rows.append(('its date of publication', 'SET' if m.get('publication_date') else 'NONE', m.get('publication_date') or ''))
    return js, rows


def part_rec13(S):
    """(17)(a): record 13 read as published, banked in data/b860_record13.txt; a DIFFERS printed and carried, nothing public changed"""
    js, rows = rec13_rows(S)
    L = ['b860 -- (R470)(17)(a): RECORD 13, SIDE-lv-conservation AT v0.18.0, READ AS PUBLISHED BESIDE ITS FOLDER (tools/b860_drafts.py rec13, %s)' % utc(), '',
         '### read at the site without a token; each file by name, size and the md5 checksum Zenodo gives; each field beside the page text; the',
         '### creator SAME or DIFFERS with no value; no name, no identifier of a person, no folder and no path. NOTHING PUBLIC IS CHANGED.', '',
         '### record 13, its record %s, its address https://zenodo.org/records/%s' % (REC13[1], REC13[1])]
    dif = 0
    for w, v, e in rows:
        L.append('  %s: %s%s' % (w, v, (' (%s)' % e) if e else ''))
        dif += v in ('DIFFERS', 'NOT READ')
    notread = any(v == 'NOT READ' for _w, v, _e in rows)
    L += ['', '### ### **(17)(a) RECORD 13: %s ; DIFFERS %d ; CALLS %d.**' % (
        'NOT READ AS PUBLIC' if notread else ('PUBLIC AND SAME' if not dif else 'PUBLIC, DIFFERS PRINTED AND CARRIED'), dif, len(CALLS))]
    t = NL.join(L) + NL
    if re.search(r'\d{4}-\d{4}-\d{4}-\d{3}[\dX]', t) or re.search(r'(?i)(?<![a-z])[a-z]:[\\/]|/users/', t):
        sys.exit('### AN IDENTIFIER OF A PERSON OR A PATH IN THE BANK: NOTHING WRITTEN')
    for c in creators():
        if c['name'] and c['name'].split(',')[0].strip().lower() in t.lower():
            sys.exit('### A CREATOR`S NAME IN THE BANK: NOTHING WRITTEN')
    with io.open(REC13B, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(t)
    print(t)
    print('### written: data/b860_record13.txt, %d bytes, sha256 %s' % (len(t.encode('utf-8')), sha(t.encode('utf-8'))[:16]))
    return 0 if not dif else 1



# ================================================================ b860, (R470)(17)(a) and (c): THE THIRTY-NINE AS PUBLISHED, NO TOKEN
PUBB = os.path.join(D, 'b860_published_%d.txt')
PUBJB = os.path.join(D, 'b860_published_%d.json')
PUBSUM = os.path.join(D, 'b860_published.txt')
PUBJ = os.path.join(D, 'b860_published.json')
# ### (17)(a): the records that stand as a version of a record that existed, by the record for all versions b824's and b858's banks give
# ### (data/b824_records.txt :89, :185, :217, :297 and :617 for the monograph; data/b858_drafts.json for record 14 beside 13)
VERS = {'05': '19938008', '11': '19674312', '13': '21433177', '14': '21433177', '19': '19938002', '39': MONO_CONCEPT}
PARTS3 = {1: ('01', '13'), 2: ('14', '26'), 3: ('27', '39')}
_REC = {}
_VST = {}
# ### b860 component 1 mend: the record below each of the six, by data/b824_records.txt :89, :185, :217, :297 (its newest public version
# ### then), the monograph's earlier public record MONO_RECID, and record 13 below record 14
BELOW = {'05': '19938009', '11': '21520474', '13': '21539068', '14': '25676434', '19': '19938003', '39': MONO_RECID}


def all39():
    """{nn: (folder, record id, identifier reserved)} for the thirty-nine, from b859's state (read, not written)"""
    S = json.load(io.open(STATE856, encoding='utf-8'))
    A = dict(S['drafts'])
    A.update(S.get('published') or {})
    return {d[:2]: (d, A[d]['id'], A[d]['doi']) for d in sorted(A)}


def rec(rid):
    if rid not in _REC:
        _REC[rid] = call('GET', API + '/records/' + rid, auth=False)
    return _REC[rid]


def zid(identifier):
    m = re.search(r'(?:10\.5281/zenodo\.|zenodo\.org/records?/)(\d+)', identifier or '')
    return m.group(1) if m else None


def versions_of(rid):
    """[(record id, version word, publication date)] of every version of the record rid belongs to, in the order Zenodo lists them, or None"""
    # ### b860 component 1 mend (pub 1's first run, 19:30:18Z: the versions not read at each of 13, the status not printed): no sort asked,
    # ### the order taken from each version's own index; the status kept for the row
    st, js = call('GET', API + '/records/' + rid + '/versions?size=100', auth=False)
    _VST[rid] = st
    if st != 200 or not isinstance(js, dict):
        return None
    H = ((js.get('hits') or {}).get('hits')) or []
    out = []
    for h in H:
        m = h.get('metadata') or {}
        ix = (h.get('versions') or {}).get('index')
        out.append((ix if isinstance(ix, int) else 0, m.get('publication_date') or '', int(h.get('id') or 0), str(h.get('id')), m.get('version'), m.get('publication_date')))
    out.sort()
    return [(a, b, c) for _i, _p, _n, a, b, c in out]


def pub_rows(nn, d, rid, doi, W):
    """(record json or None, [(what, verdict, words)], facts) for one record read at the site with no token; nothing public is changed"""
    st, js = rec(rid)
    if st != 200 or not isinstance(js, dict):
        return None, [('the public record', 'NOT PUBLIC', 'status %s' % st)], dict(public=False, status=st)
    rows = []
    zf = {(f.get('key') or f.get('filename')): f for f in (js.get('files') or [])}
    want = files_of(d)
    FILES = []
    for f in want:
        b = open(os.path.join(KEEP(), d, f), 'rb').read()
        z = zf.get(f)
        ok = z is not None and int(z.get('size', z.get('filesize', -1))) == len(b) and (z.get('checksum') or '').replace('md5:', '') == md5(b)
        rows.append(('file %s ; %d bytes ; md5 %s' % (f, len(b), md5(b)), 'SAME' if ok else 'DIFFERS', '' if z else 'not in the record'))
        FILES.append(dict(name=f, size=len(b), md5=md5(b), sha256=sha(b), same=ok))
    for f in sorted(set(zf) - set(want)):
        rows.append(('file %s' % f, 'DIFFERS', 'in the record and not in the folder'))
    M, F = metadata(d)
    m = js.get('metadata') or {}
    rt = m.get('resource_type') or {}
    got = dict(title=m.get('title'), version=m.get('version'), language=m.get('language'), access_right=m.get('access_right'),
               keywords=m.get('keywords') or [], upload_type=rt.get('type'), publication_type=rt.get('subtype'),
               license=(m.get('license') or {}).get('id') if isinstance(m.get('license'), dict) else m.get('license'),
               communities=sorted((c.get('identifier') or c.get('id')) for c in (m.get('communities') or [])),
               description=norm_text(m.get('description')))
    wantf = dict(title=M.get('title'), version=M.get('version'), language=M.get('language'), access_right=M.get('access_right'),
                 keywords=M.get('keywords') or [], upload_type=M.get('upload_type'), publication_type=M.get('publication_type'),
                 license=M.get('license'), communities=sorted(c['identifier'] for c in (M.get('communities') or [])),
                 description=norm_text(M.get('description')))
    for k in ('title', 'upload_type', 'publication_type', 'version', 'language', 'access_right', 'license', 'keywords', 'communities', 'description'):
        a, b = wantf[k], got[k]
        same = a == b or (a in (None, []) and b in (None, [])) or (k == 'license' and a and b and (ZIDS.get(a) == b or a.lower() == str(b).lower()))
        rows.append(('field %s' % k, 'SAME' if same else 'DIFFERS', '' if same else 'the page`s %s, the record`s %s' % (str(a)[:60], str(b)[:60])))
    C = creators()
    gotc = [{'name': c.get('name'), 'orcid': c.get('orcid')} for c in (m.get('creators') or [])]
    wantc = [{'name': c['name'], 'orcid': c.get('orcid')} for c in C]
    rows.append(('the creator beside the public record of the monograph`s newest version', 'SAME' if gotc == wantc else 'DIFFERS', ''))
    aff = [c.get('affiliation') for c in (m.get('creators') or [])]
    rows.append(('the affiliation beside the papers` heading', 'SAME' if aff and all(a == AFFIL for a in aff) else 'DIFFERS', ''))
    got_doi = js.get('doi') or m.get('doi')
    rows.append(('its identifier beside the one its draft reserved', 'SAME' if got_doi == doi else 'DIFFERS', doi if got_doi == doi else 'the record`s %s' % got_doi))
    concept = str(js.get('conceptrecid'))
    rows.append(('its date of publication', 'SET' if m.get('publication_date') else 'NONE', m.get('publication_date') or ''))
    # ### b860 component 1 mend, the second (pub 1's second run, 19:32Z: the versions listing answered 400 at each of 13): a read refused is
    # ### not tried by another route ((15)), so the listing is not read again. The place among versions is read from the record's own read:
    # ### the record for all versions it belongs to, its index and whether it is the newest; for the six, the record below it (b824's newest
    # ### public version, or record 13 for record 14) read by the same route, its version word and its index beside this one's
    V = None
    _VST[rid] = 'NOT SENT: the listing answered 400 at the first and second runs of pub 1'
    rv = js.get('versions') if isinstance(js.get('versions'), dict) else {}
    rl = (((m.get('relations') or {}).get('version')) or [{}])[0] if isinstance((m.get('relations') or {}).get('version'), list) else {}
    vix, vnew = rv.get('index', rl.get('index')), rv.get('is_latest', rl.get('is_last'))
    own = 'the record`s own words: index %s ; the newest %s' % (vix, vnew)
    if nn in VERS:
        bid = BELOW[nn]
        s3, j3 = rec(bid)
        bv = (j3.get('versions') or {}) if s3 == 200 and isinstance(j3, dict) and isinstance(j3.get('versions'), dict) else {}
        # ### b860 component 1 mend, the third (pub 1's third run: the index of the record below read None): either form the site gives
        _bl = (((j3.get('metadata') or {}).get('relations') or {}).get('version')) if s3 == 200 and isinstance(j3, dict) else None
        if not isinstance(bv.get('index'), int) and isinstance(_bl, list) and _bl and isinstance(_bl[0], dict):
            bv = dict(index=_bl[0].get('index'), is_latest=_bl[0].get('is_last'))
        bword = ((j3.get('metadata') or {}).get('version')) if s3 == 200 and isinstance(j3, dict) else None
        bconc = str(j3.get('conceptrecid')) if s3 == 200 and isinstance(j3, dict) else None
        ok = concept == VERS[nn] and isinstance(vix, int) and vix >= 1 and bconc == VERS[nn] and isinstance(bv.get('index'), int) and bv['index'] < vix
        rows.append(('a version of the record for all versions %s, beside a record that existed' % VERS[nn], 'SAME' if ok else 'DIFFERS',
                     '%s%s ; below it record %s, version %s, index %s (status %s)' % (
                         own, '' if concept == VERS[nn] else ' ; the record`s concept %s' % concept, bid, bword, bv.get('index'), s3)))
    else:
        ok = vix == 0 and vnew is True and concept not in VERS.values()
        rows.append(('a record of its own (one version)', 'SAME' if ok else 'DIFFERS', own))
    if True:
        pass
    elif V is None:
        rows.append(('its place among versions', 'NOT READ', 'the versions not read (status %s) ; %s' % (_VST.get(rid), own)))
    elif nn in VERS:
        ix = [k for k, v in enumerate(V) if v[0] == str(rid)]
        words = ' < '.join('%s%s' % (v[1], ' [this]' if v[0] == str(rid) else '') for v in V)
        ok = concept == VERS[nn] and len(ix) == 1 and len(V) >= 2
        rows.append(('a version of the record for all versions %s, beside a record that existed' % VERS[nn], 'SAME' if ok else 'DIFFERS',
                     'versions %d: %s%s' % (len(V), words, '' if concept == VERS[nn] else ' ; the record`s concept %s' % concept)))
    else:
        ok = len(V) == 1 and V[0][0] == str(rid)
        rows.append(('a record of its own (one version)', 'SAME' if ok else 'DIFFERS', 'versions %d: %s' % (len(V), ' < '.join(str(v[1]) for v in V))))
    REL = m.get('related_identifiers') or []
    res, notz, nores = 0, [], []
    for r in REL:
        z = zid(r.get('identifier'))
        if not z:
            notz.append('%s %s' % (r.get('relation'), r.get('identifier')))
            continue
        s2, j2 = rec(z)
        if s2 == 200 and isinstance(j2, dict) and j2.get('doi'):
            res += 1
        else:
            nores.append('%s %s (status %s)' % (r.get('relation'), r.get('identifier'), s2))
    rows.append(('its relations %d: resolving to a public record of Zenodo %d ; not resolving %d ; naming no record of Zenodo %d' % (len(REL), res, len(nores), len(notz)),
                 'SAME' if not nores else 'DIFFERS', '; '.join(nores + ['NOT A ZENODO RECORD: ' + x for x in notz])[:900]))
    hits = search_desc(m.get('description'), W)
    rows.append(('(17)(c) the description searched for a tool`s words', 'SAME' if not hits else 'DIFFERS', ('found: %s' % ', '.join(hits)) if hits else 'none found'))
    facts = dict(public=True, status=st, nn=nn, folder=d, record=str(rid), doi=got_doi, doi_reserved=doi, concept=concept,
                 concept_doi=js.get('conceptdoi'), title=m.get('title'), version=m.get('version'), publication_date=m.get('publication_date'),
                 license=got['license'], files=FILES, relations=len(REL), relations_resolving=res, relations_not=len(nores), relations_other=len(notz),
                 versions=V, tool_words=hits, differs=[w for w, v, _e in rows if v in ('DIFFERS', 'NOT READ', 'NOT PUBLIC')])
    return js, rows, facts


def part_pub(k):
    """(17)(a) with (c), one part of thirteen: each record read as published, banked in data/b860_published_<k>.txt and .json"""
    a, z = PARTS3[k]
    A = all39()
    W = list(TOOL_WORDS) + labels_of_folder_tool()
    ok, np_, nf, cl = search_control(W)
    L = ['b860 -- (R470)(17)(a) WITH (c): THE PUBLIC RECORDS %s TO %s READ AT ZENODO AS A VISITOR READS THEM, WITH NO TOKEN, BESIDE THEIR FOLDERS (tools/b860_drafts.py pub %d, %s)' % (a, z, k, utc()), '',
         '### each record read at GET /api/records/<id> without a token, by the identifier its draft reserved; each file by name, size and the md5',
         '### checksum Zenodo gives; each field beside the page text; the creator and the affiliation SAME or DIFFERS with no value; its versions;',
         '### each relation read for a public record of Zenodo; the description searched for a tool`s words. NOTHING AT ZENODO IS WRITTEN OR CHANGED.',
         '### no name, no identifier of a person, no folder and no path.', '',
         '## (17)(c) THE CONTROL OF THE SEARCH, AHEAD: planted %d, found %d ; a clean one read %s: %s' % (np_, nf, 'clean' if not cl else 'with %s' % cl, 'AS WANTED' if ok else 'NOT AS WANTED'), '']
    if not ok:
        sys.exit('### THE SEARCH`S CONTROL NOT AS WANTED: NO RECORD READ')
    FACTS, npub, nsame, ndif = {}, 0, 0, 0
    for nn in sorted(A):
        if not (a <= nn <= z):
            continue
        d, rid, doi = A[nn]
        js, rows, facts = pub_rows(nn, d, rid, doi, W)
        FACTS[nn] = facts
        dif = [w for w, v, _e in rows if v in ('DIFFERS', 'NOT READ', 'NOT PUBLIC')]
        npub += bool(facts.get('public'))
        nsame += bool(facts.get('public')) and not dif
        ndif += bool(dif)
        L.append('## RECORD %s, %s ; its record %s, https://zenodo.org/records/%s ; %s' % (
            nn, d[3:], rid, rid, 'NOT PUBLIC' if not facts.get('public') else ('PUBLIC AND SAME' if not dif else 'PUBLIC, DIFFERS PRINTED AND CARRIED')))
        for w, v, e in rows:
            L.append('  %s: %s%s' % (w, v, (' (%s)' % e) if e else ''))
        L.append('')
    L.append('### ### **(17)(a) THE RECORDS %s TO %s: READ %d ; PUBLIC %d ; PUBLIC AND SAME %d ; A ROW NOT SAME %d ; CALLS %d, EACH A READ WITHOUT A TOKEN.**' % (
        a, z, len(FACTS), npub, nsame, ndif, len(CALLS)))
    t = NL.join(L) + NL
    tj = json.dumps(dict(part=k, records=FACTS, calls=len(CALLS), methods=sorted({c[0] for c in CALLS})), indent=1, ensure_ascii=False) + NL
    if re.search(r'\d{4}-\d{4}-\d{4}-\d{3}[\dX]', t + tj) or re.search(r'(?i)(?<![a-z])[a-z]:[\\/]|/users/', t + tj):
        sys.exit('### AN IDENTIFIER OF A PERSON OR A PATH IN THE BANK: NOTHING WRITTEN')
    for c in creators():
        if c['name'] and c['name'].split(',')[0].strip().lower() in (t + tj).lower():
            sys.exit('### A CREATOR`S NAME IN THE BANK: NOTHING WRITTEN')
    if any(c[0] != 'GET' for c in CALLS):
        sys.exit('### A CALL BUT A READ WAS MADE: NOTHING WRITTEN')
    for p, body in ((PUBB % k, t), (PUBJB % k, tj)):
        with io.open(p + '.tmp', 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        os.replace(p + '.tmp', p)
    print(t)
    print('### written: data/b860_published_%d.txt (%d bytes) and .json ; calls %d, methods %s' % (k, len(t.encode('utf-8')), len(CALLS), sorted({c[0] for c in CALLS})))
    return 0 if npub == len(FACTS) and nsame == len(FACTS) else 1


def part_pubsum():
    """the three parts' banks joined, no call: data/b860_published.txt and .json"""
    R, L = {}, []
    for k in (1, 2, 3):
        if not os.path.isfile(PUBJB % k):
            sys.exit('### THE PART %d NOT BANKED: NOTHING WRITTEN' % k)
        R.update(json.load(io.open(PUBJB % k, encoding='utf-8'))['records'])
    pub = [nn for nn in sorted(R) if R[nn].get('public')]
    same = [nn for nn in pub if not R[nn]['differs']]
    rel = sum(R[nn].get('relations', 0) for nn in pub)
    res = sum(R[nn].get('relations_resolving', 0) for nn in pub)
    oth = sum(R[nn].get('relations_other', 0) for nn in pub)
    tw = [nn for nn in pub if R[nn].get('tool_words')]
    L = ['b860 -- (R470)(17)(a) AND (c): THE THIRTY-NINE AS PUBLISHED, THE THREE PARTS JOINED (tools/b860_drafts.py pubsum, %s ; no call)' % utc(), '',
         '### from data/b860_published_1.json, _2.json and _3.json; each record`s rows in data/b860_published_<k>.txt. No name, no identifier of a person.', '']
    for nn in sorted(R):
        x = R[nn]
        L.append('  %s %s ; %s ; %s' % (nn, x.get('folder', '')[3:], 'https://zenodo.org/records/%s' % x.get('record') if x.get('record') else '',
                 'NOT PUBLIC' if not x.get('public') else ('SAME' if not x['differs'] else 'DIFFERS: %s' % '; '.join(x['differs']))))
    L += ['', '### ### **(17)(a) THE THIRTY-NINE: READ %d ; PUBLIC %d ; PUBLIC AND SAME %d ; NOT SAME %s ; RELATIONS %d, RESOLVING TO A PUBLIC RECORD %d, NAMING NO RECORD OF ZENODO %d ; (17)(c) A DESCRIPTION WITH A TOOL`S WORD %d.**' % (
        len(R), len(pub), len(same), ', '.join(nn for nn in sorted(R) if nn not in same) or 'NONE', rel, res, oth, len(tw))]
    t = NL.join(L) + NL
    tj = json.dumps(dict(records=R), indent=1, ensure_ascii=False) + NL
    for p, body in ((PUBSUM, t), (PUBJ, tj)):
        with io.open(p + '.tmp', 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        os.replace(p + '.tmp', p)
    print(t)
    return 0 if len(same) == 39 else 1


# ================================================================ b860, (R470)(17)(b): THE TABLE OF DEPOSITED BESIDE PUSHED
TABLE = os.path.join(D, 'b860_deposited.txt')
GATE_AT = 'f35f3f15'
B855R = os.path.join(D, 'b855_records.txt')
B856F = os.path.join(D, 'b856_deposit_folders.txt')


def b855_kernels():
    """{(kernel, tag): (archive sha256, the commit b855 read the tag naming at the remote)} from data/b855_records.txt (4)(a)"""
    out, k, v, c = {}, None, None, None
    for l in io.open(B855R, encoding='utf-8').read().split(NL):
        m = re.match(r'^### K\d+\. (SIDE-[\w-]+)', l)
        if m:
            k, v, c = m.group(1), None, None
        m = re.match(r'^  version, the tag the papers cite: (\S+)', l)
        if m:
            v = m.group(1)
        m = re.match(r'^  the commit the tag names: \S+, AT THE REMOTE, NAMING ([0-9a-f]{40})', l)
        if m:
            c = m.group(1)
        m = re.match(r'^  the file the record would hold: \S+\.zip ; \d+ bytes ; sha256 ([0-9a-f]{64})', l)
        if m and k and v:
            out[(k, v)] = (m.group(1), c)
    return out


def b856_archives():
    """{archive name: (sha256, the clone's HEAD)} from data/b856_deposit_folders.txt"""
    out = {}
    for l in io.open(B856F, encoding='utf-8').read().split(NL):
        m = re.match(r'^  (SIDE-[\w.-]+\.zip) ; \d+ bytes ; sha256 ([0-9a-f]{64}) ; the clone`s HEAD ([0-9a-f]{8})', l)
        if m:
            out[m.group(1)] = (m.group(2), m.group(3))
    return out


def remote_tag(acct, kernel, tag):
    """the commit the tag names at the remote (peeled where annotated), or None, with the exit"""
    import subprocess
    url = 'https://github.com/%s/%s.git' % (acct, kernel)
    env = dict(os.environ, GIT_TERMINAL_PROMPT='0', GCM_INTERACTIVE='never')
    r = subprocess.run(['git', 'ls-remote', '--tags', url, 'refs/tags/' + tag, 'refs/tags/' + tag + '^{}'], capture_output=True, env=env, timeout=120)
    T = {}
    for l in r.stdout.decode('utf-8', 'replace').split(NL):
        p = l.split('\t')
        if len(p) == 2:
            T[p[1].strip()] = p[0].strip()
    return T.get('refs/tags/' + tag + '^{}') or T.get('refs/tags/' + tag), r.returncode


def name_forms():
    """the author's name in its forms and the identifier, held in memory alone, from the creator read"""
    F = set()
    for c in creators():
        nm = (c.get('name') or '').strip()
        if nm:
            F.add(nm.lower())
            if nm.count(',') == 1:
                a, b = [x.strip() for x in nm.split(',')]
                F.add(('%s %s' % (b, a)).lower())
        if c.get('orcid'):
            F.add(c['orcid'].lower())
    return F


def beside_gate_lines(dep, gate, F):
    """(verdict, the deposited lines that differ by number, the gate's lines left out): EQUAL BUT AT THE LINES OF THE AUTHOR'S NAME where
    each line that differs holds the name or the identifier or is empty, and each line of the gate's that it stands in place of is empty or
    holds a mark; no value printed"""
    import difflib
    A, B = gate.decode('utf-8').split(NL), dep.decode('utf-8').split(NL)
    sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
    dl, gl, ok = [], [], True
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal':
            continue
        for j in range(j1, j2):
            dl.append(j + 1)
            if B[j].strip() and not any(f in B[j].lower() for f in F):
                ok = False
        for i in range(i1, i2):
            gl.append(i + 1)
            if A[i].strip() and not re.search('[‹›]', A[i]):
                ok = False
    if not dl and not gl:
        return 'EQUAL', dl, gl
    return ('EQUAL BUT AT THE LINES OF THE AUTHOR`S NAME' if ok and dl else 'NOT EQUAL'), dl, gl


def part_table():
    """(17)(b): one row a record in the order of opening, from the three parts' banks, the kernels' tags at their remotes, b855's records
    bank, b856's folders bank and the gated repository at f35f3f15; no call to Zenodo but the creator's read, held in memory"""
    import b855_records as REC
    acct = REC.Z.RU.account()
    if not acct:
        sys.exit('### THE ACCOUNT NOT READ: NOTHING WRITTEN')
    R = {}
    for k in (1, 2, 3):
        if not os.path.isfile(PUBJB % k):
            sys.exit('### THE PART %d NOT BANKED: NOTHING WRITTEN' % k)
        R.update(json.load(io.open(PUBJB % k, encoding='utf-8'))['records'])
    K55, F56, NF = b855_kernels(), b856_archives(), name_forms()
    byname = {}
    for nn, x in R.items():
        for f in x.get('files') or []:
            byname.setdefault(f['name'], []).append((nn, f['sha256']))
    L = ['b860 -- (R470)(17)(b): THE TABLE OF WHAT IS DEPOSITED BESIDE WHAT IS PUSHED, ONE ROW A RECORD IN THE ORDER OF OPENING (tools/b860_drafts.py table, %s)' % utc(), '',
         '### from data/b860_published_1.json to _3.json (each record as read at Zenodo with no token); each kernel`s tag read at its remote; the',
         '### archives beside data/b855_records.txt (4)(a) at the tag, and for a tag b855 did not bank beside data/b856_deposit_folders.txt; each',
         '### paper`s file beside the file inside the gated repository at %s by its digest. No name and no identifier of a person is printed:' % GATE_AT,
         '### a line of the author`s name is named by its number alone. No folder and no path. Nothing at Zenodo, a kernel or the gate is written.',
         '### This is the bank from which a later sentence says that a paper or a kernel is deposited at an edition or a tag.', '']
    kinds = dict(kernel=0, paper=0, monograph=0)
    good = dict(kernel=0, paper=0, monograph=0)
    for nn in sorted(R):
        x = R[nn]
        if not x.get('public'):
            L += ['## %s NOT PUBLIC: no row' % nn, '']
            continue
        d = x['folder']
        kind = 'kernel' if nn <= '19' else ('monograph' if nn == '39' else 'paper')
        kinds[kind] += 1
        L.append('## %s %s, %s' % (nn, x.get('title'), kind.upper()))
        L.append('  version %s ; identifier %s ; for all its versions %s ; published %s ; licence %s ; https://zenodo.org/records/%s' % (
            x.get('version'), x.get('doi'), x.get('concept_doi'), x.get('publication_date'), x.get('license'), x.get('record')))
        files = x.get('files') or []
        ok_row = True
        if kind == 'kernel':
            kname = d[3:].rsplit('_', 1)[0]
            tag = x.get('version')
            at, ex = remote_tag(acct, kname, tag)
            zf = files[0] if len(files) == 1 else None
            b55 = K55.get((kname, tag))
            if b55:
                ref, src, rc = b55[0], 'the records bank`s archive at %s (data/b855_records.txt)' % tag, b55[1]
            else:
                f56 = F56.get(zf['name']) if zf else None
                ref, src, rc = (f56[0], 'the folders bank`s archive at %s (data/b856_deposit_folders.txt), the records bank holding no block at that tag' % tag, f56[1]) if f56 else (None, 'NO BANK AT THAT TAG', None)
            same_a = bool(zf and ref and zf['sha256'] == ref)
            same_c = bool(at and rc and at.startswith(rc))
            L.append('  the tag %s at the remote names %s (ls-remote exit %d) ; beside the bank`s commit %s: %s' % (
                tag, (at or 'NOT READ')[:12], ex, (rc or '-')[:12], 'THE SAME' if same_c else 'ANOTHER'))
            L.append('  the archive %s ; %d bytes ; sha256 %s ; beside %s: %s' % (
                zf['name'] if zf else '-', zf['size'] if zf else 0, (zf['sha256'] if zf else '-')[:16], src, 'THE SAME' if same_a else 'ANOTHER'))
            ok_row = same_a and same_c
        elif kind == 'paper':
            md = [f for f in files if f['name'].endswith('.md')]
            pdf = [f for f in files if f['name'].endswith('.pdf')]
            for f in md:
                rc_, gb = REC.gitb(REC.CLONE, 'show', '%s:%s' % (GATE_AT, f['name']))
                if rc_ != 0:
                    L.append('  the file %s: NOT FOUND INSIDE THE GATE AT %s' % (f['name'], GATE_AT))
                    ok_row = False
                    continue
                dep = open(os.path.join(KEEP(), d, f['name']), 'rb').read()
                v, dl, gl = beside_gate_lines(dep, gb, NF)
                L.append('  the file inside the gate at %s: %s ; %d bytes ; sha256 %s' % (GATE_AT, f['name'], len(gb), sha(gb)[:16]))
                L.append('  the deposited file: %d bytes ; sha256 %s ; beside it: %s%s%s' % (
                    f['size'], f['sha256'][:16], v, (' (the deposited lines :%s)' % ', :'.join(str(k) for k in dl)) if dl else '',
                    (' ; the gate`s lines in their place :%s' % ', :'.join(str(k) for k in gl)) if gl else ''))
                ok_row = ok_row and v in ('EQUAL', 'EQUAL BUT AT THE LINES OF THE AUTHOR`S NAME')
            for f in pdf:
                L.append('  the printable copy: %s ; %d bytes ; sha256 %s' % (f['name'], f['size'], f['sha256'][:16]))
            ok_row = ok_row and len(md) == 1 and len(pdf) == 1
        else:
            for f in files:
                others = [(o, s) for o, s in byname.get(f['name'], []) if o != nn]
                w = ''
                if others:
                    eq = all(s == f['sha256'] for _o, s in others)
                    w = ' ; beside record %s`s file: %s' % (', '.join(o for o, _s in others), 'EQUAL' if eq else 'NOT EQUAL')
                    ok_row = ok_row and eq
                elif f['name'].endswith('.md') and f['name'] != 'ERRATA.md':
                    rc_, gb = REC.gitb(REC.CLONE, 'show', '%s:%s' % (GATE_AT, f['name']))
                    if rc_ == 0:
                        dep = open(os.path.join(KEEP(), d, f['name']), 'rb').read()
                        v, dl, _gl = beside_gate_lines(dep, gb, NF)
                        w = ' ; beside the file inside the gate at %s (sha256 %s): %s%s' % (GATE_AT, sha(gb)[:16], v, (' (the deposited lines :%s)' % ', :'.join(str(k) for k in dl)) if dl else '')
                        ok_row = ok_row and v in ('EQUAL', 'EQUAL BUT AT THE LINES OF THE AUTHOR`S NAME')
                    else:
                        w = ' ; no record of its own and not inside the gate by its name'
                else:
                    w = ' ; no record of its own'
                L.append('  %s ; %d bytes ; sha256 %s%s' % (f['name'], f['size'], f['sha256'][:16], w))
        good[kind] += ok_row
        L.append('  THE ROW: %s' % ('AS PUSHED' if ok_row else 'NOT AS PUSHED, PRINTED AND CARRIED'))
        L.append('')
    L.append('### ### **(17)(b) THE TABLE: ROWS %d ; KERNELS %d, AS PUSHED %d ; PAPERS %d, AS PUSHED %d ; THE MONOGRAPH %d, AS PUSHED %d ; CALLS %d, EACH A READ WITHOUT A TOKEN.**' % (
        sum(kinds.values()), kinds['kernel'], good['kernel'], kinds['paper'], good['paper'], kinds['monograph'], good['monograph'], len(CALLS)))
    t = NL.join(L) + NL
    if re.search(r'\d{4}-\d{4}-\d{4}-\d{3}[\dX]', t) or re.search(r'(?i)(?<![a-z])[a-z]:[\\/]|/users/', t) or acct.lower() in t.lower():
        sys.exit('### AN IDENTIFIER OF A PERSON, AN ACCOUNT OR A PATH IN THE TABLE: NOTHING WRITTEN')
    for f in NF:
        if f in t.lower():
            sys.exit('### A NAME OF A PERSON IN THE TABLE: NOTHING WRITTEN')
    if any(c[0] != 'GET' for c in CALLS):
        sys.exit('### A CALL BUT A READ WAS MADE: NOTHING WRITTEN')
    with io.open(TABLE + '.tmp', 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(t)
    os.replace(TABLE + '.tmp', TABLE)
    print(t)
    print('### written: data/b860_deposited.txt, %d bytes, sha256 %s' % (len(t.encode('utf-8')), sha(t.encode('utf-8'))[:16]))
    return 0 if sum(good.values()) == sum(kinds.values()) == 39 else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
