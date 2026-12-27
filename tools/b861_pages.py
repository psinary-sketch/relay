# -*- coding: utf-8 -*-
"""b861, (R471)(2)(hq) and (17): THE PAGES TOOL, written for this act and committed before any run of it (a dry run counted as a run).

It sends to GitHub, by the seat's own signed-in command-line client (gh, which holds its own sign-in) and by no token it reads, prints
or stores, the calls (17) names and no other; every call passes through call() and is printed before it is sent. It holds a list of
the repositories it may set, read from the About-lines file (data/b861_about_lines.txt), and refuses each other name. The read back of
(17)(d) is made as a visitor reads, by plain requests that carry no credential; an address of doi.org is asked with no redirect
followed, its answer's location read beside b860's table, so that no request goes to Zenodo ((15)). No folder and no path is printed.

  python -X utf8 -u tools/b861_pages.py search     the search of this tool by its syntax tree, banked (data/b861_pages_search.txt)
  python -X utf8 -u tools/b861_pages.py dry        each call printed, none sent (data/b861_pages_dry.txt)
  python -X utf8 -u tools/b861_pages.py stands     (17)(a): the listing read; data/b861_visibility.txt, data/b861_fields_before.txt/.json
  python -X utf8 -u tools/b861_pages.py make       (17)(b): the new repository, its one file, Issues and its two fields (data/b861_front_repo.txt)
  python -X utf8 -u tools/b861_pages.py about      (17)(c): the two fields of each other public row (data/b861_about_set.txt)
  python -X utf8 -u tools/b861_pages.py after      N7: the listing read again, each visibility beside (a) (data/b861_visibility_after.txt)
  python -X utf8 -u tools/b861_pages.py readback   (17)(d): as a visitor reads (data/b861_readback.txt)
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
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
sys.path.insert(0, os.path.join(ROOT, 'tools'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'standing'))
NL = '\n'
ACT = 'b861'
FIELDS = ('description', 'homepage', 'has_issues')
UA = 'relay-readback/1.0'
FRONT_ROW = 'THE FRONT PAGE'
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')


def now():
    return DT.datetime.now(DT.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def rd(name):
    return io.open(os.path.join(D, name), encoding='utf-8', newline='').read()


def account():
    """the account's name as the relay's visibility bank has held it since b714 (its head's third line)"""
    m = re.search(r'rows are repositories of the ([A-Za-z0-9-]+) account', rd('repo_visibility.txt'))
    if not m:
        sys.exit('### THE ACCOUNT NOT READ FROM THE VISIBILITY BANK -- NOTHING SENT')
    return m.group(1)


ACCT = account()


def about_rows():
    rows = []
    for l in rd('b861_about_lines.txt').split(NL)[2:]:
        if not l.strip():
            continue
        p = l.split(' | ')
        if len(p) != 3:
            sys.exit('### AN ABOUT-LINES ROW NOT IN THREE FIELDS -- NOTHING SENT')
        rows.append(dict(row=p[0], name=ACCT if p[0] == FRONT_ROW else p[0], about=p[1], website=p[2]))
    return rows


ROWS = about_rows()
ALLOWED = tuple(r['name'] for r in ROWS)


def target(name):
    if name not in ALLOWED:
        sys.exit('### %s IS NOT A NAME OF THE ABOUT-LINES FILE -- REFUSED, NOTHING SENT' % name)
    return 'repos/%s/%s' % (ACCT, name)


def field(k, v):
    if k not in FIELDS:
        sys.exit('### THE FIELD %s IS NOT ONE OF %s -- REFUSED, NOTHING SENT' % (k, FIELDS))
    return '%s=%s' % (k, v)


SENT = []


def call(args, send, cwd=None):
    """the one place a command is sent; printed first; with send False nothing is sent"""
    shown = ' '.join(a if ' ' not in a else '"%s"' % a for a in args)
    print('  CALL%s: %s' % ('' if send else ' (DRY, NOT SENT)', shown))
    SENT.append((shown, send))
    if not send:
        return None
    p = subprocess.run(args, capture_output=True, text=True, encoding='utf-8', errors='replace', cwd=cwd)
    return p.returncode, p.stdout, p.stderr


def visit(url, follow=True):
    """a visitor's request: GET, no credential, a generic agent; with follow False a redirect is read, not followed"""
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a, **k):
            return None
    opener = urllib.request.build_opener() if follow else urllib.request.build_opener(NoRedirect)
    req = urllib.request.Request(url, headers={'User-Agent': UA}, method='GET')
    try:
        r = opener.open(req, timeout=60)
        return r.status, r.headers.get('Location', ''), r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get('Location', ''), b''
    except Exception as e:
        return None, type(e).__name__, b''


def write_bank(name, text):
    p = os.path.join(D, name)
    with io.open(p, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(text)
    back = io.open(p, encoding='utf-8', newline='').read()
    print('written data/%s, %d bytes, read back %s' % (name, len(text.encode('utf-8')), 'EQUAL' if back == text else 'DIFFERS'))


# ---------------------------------------------------------------- the front page's file

def readme():
    front = rd('b861_front_page.md')
    places = front.count('<account>')
    body = front.replace('<account>', ACCT)
    return front, places, body


def scan_text(text):
    """the file scanned as the papers' captures are scanned: a host's path (hostmask), the profile's folder, the author's name, the previous
    address, the previous user name and the ORCID, each held in memory and printed as a count alone"""
    import hostmask as HM
    import b861_address_scan as AS
    home = os.path.expanduser('~')
    prof = sum(text.lower().count(f.lower()) for f in (home, home.replace('\\', '/'), os.path.basename(home)))
    counts = dict(host=HM.count(text), profile=prof, address=AS.count(text, AS.previous_address()), name=AS.count(text, AS.author_name()),
                  previous_name=AS.count(text, AS.previous_username()), orcid=AS.count(text, AS.author_orcid()))
    return counts


# ---------------------------------------------------------------- (17)(a)

def listing(send):
    r = call(['gh', 'repo', 'list', ACCT, '--limit', '400', '--json', 'name,visibility,description,homepageUrl'], send)
    if r is None:
        return None
    rc, out, err = r
    if rc != 0:
        sys.exit('### THE LISTING REFUSED (exit %d): %s' % (rc, err.strip()[:400]))
    return sorted(json.loads(out), key=lambda x: x['name'].lower())


def old_naming():
    m = {}
    for l in rd('repo_visibility.txt').split(NL):
        p = l.split(' | ')
        if len(p) == 3 and p[0] in ('PRIVATE', 'PUBLIC'):
            m[p[1]] = (p[0], p[2])
    return m


def vis_bank(L_, head):
    old = old_naming()
    out = [head, '',
           '### rows are repositories of the %s account: VISIBILITY | name | the naming. Read from GitHub`s own listing at %s (gh repo list, one call,' % (ACCT, now()),
           '### the seat`s signed-in client); each row named as the relay`s visibility bank (data/repo_visibility.txt, b714) names it, a row that bank does not',
           '### hold named NOT IN THE RELAY`S BANK. No folder and no path.']
    for v in ('PRIVATE', 'INTERNAL', 'PUBLIC'):
        rs = [x for x in L_ if x['visibility'] == v]
        if not rs:
            continue
        out += ['', '## %s' % v]
        for x in rs:
            o = old.get(x['name'])
            out.append('%s | %s | %s' % (v, x['name'], ('%s in the relay`s bank, %s' % (o[0], o[1])) if o else 'NOT IN THE RELAY`S BANK'))
    moved = [x['name'] for x in L_ if x['name'] in old and old[x['name']][0] != x['visibility']]
    gone = sorted(set(old) - set(x['name'] for x in L_))
    out += ['', '### ### **REPOSITORIES %d ; PRIVATE %d ; PUBLIC %d ; BESIDE THE RELAY`S BANK: A VISIBILITY OTHER THAN ITS ROW %d %s ; IN ITS BANK AND NOT LISTED %d %s.**' % (
        len(L_), sum(x['visibility'] == 'PRIVATE' for x in L_), sum(x['visibility'] == 'PUBLIC' for x in L_), len(moved), moved, len(gone), gone)]
    return NL.join(out) + NL


def stands():
    L_ = listing(True)
    by = {x['name']: x for x in L_}
    write_bank('b861_visibility.txt', vis_bank(L_, 'b861 -- (R471)(17)(a): THE ACCOUNT`S REPOSITORIES AS GITHUB LISTS THEM, BEFORE ANYTHING IS SET (tools/b861_pages.py stands)'))
    out = ['b861 -- (R471)(17)(a): EACH REPOSITORY OF THE ABOUT-LINES FILE, PUBLIC OR NOT PUBLIC, AND THE TWO FIELDS OF EACH PUBLIC ONE AS THEY STAND, BEFORE EITHER IS SET (%s)' % now(), '',
           '### from the same listing (gh repo list, one call); each field as GitHub gives it, so that each can be set back by',
           '###   gh api -X PATCH repos/<account>/<name> -f description=<the About line below> -f homepage=<the website below>',
           '### rows: the row | the repository | PUBLIC or NOT PUBLIC | the About line as it stands | the website as it stands', '']
    J = []
    acct_stands = ACCT in by
    for r in ROWS:
        x = by.get(r['name'])
        state = 'NOT FOUND' if x is None else ('PUBLIC' if x['visibility'] == 'PUBLIC' else 'NOT PUBLIC')
        if r['row'] == FRONT_ROW:
            state = ('STANDS, ' + state) if x else 'NONE STANDS'
        d0 = (x or {}).get('description') or ''
        h0 = (x or {}).get('homepageUrl') or ''
        out.append('%s | %s | %s | %s | %s' % (r['row'], r['name'], state, d0 if x else '-', h0 if x else '-'))
        J.append(dict(row=r['row'], name=r['name'], state=state, description=d0, homepage=h0))
    pub = sum(1 for j in J if j['state'] == 'PUBLIC')
    npub = [j['name'] for j in J if j['row'] != FRONT_ROW and j['state'] != 'PUBLIC']
    sec = {n: by[n]['visibility'] if n in by else 'NOT LISTED' for n in ('PLACE-papers', gated_name())}
    out += ['', '  THE PAPERS` REPOSITORY AND THE GATED REPOSITORY ((N7), before the act): %s' % ' ; '.join('%s %s' % (k, v) for k, v in sec.items()),
            '  A REPOSITORY OF THE ACCOUNT`S OWN NAME: %s' % ('STANDS -- (b) IS NOT RUN, NOTHING OF IT IS CHANGED' if acct_stands else 'NONE STANDS -- (b) MAY RUN'),
            '', '### ### **ROWS %d ; OTHER ROWS PUBLIC %d OF %d ; NOT PUBLIC OR NOT FOUND %d %s ; THE ACCOUNT`S OWN NAME %s ; THE TWO PRIVATE: %s.**' % (
                len(ROWS), pub, len(ROWS) - 1, len(npub), npub, 'STANDS' if acct_stands else 'NONE STANDS', ', '.join('%s' % v for v in sec.values()))]
    write_bank('b861_fields_before.txt', NL.join(out) + NL)
    write_bank('b861_fields_before.json', json.dumps(dict(at=now(), account_name_stands=acct_stands, rows=J, private=sec), indent=1, ensure_ascii=False) + NL)
    print(NL.join(out))


def gated_name():
    import b861_worklist as K
    return os.path.basename(os.path.normpath(K.GATED_DIR))


def before():
    return json.loads(rd('b861_fields_before.json'))


# ---------------------------------------------------------------- (17)(b)

def make(send):
    B = before() if send else dict(account_name_stands=False, rows=[])
    if B['account_name_stands']:
        sys.exit('### A REPOSITORY OF THE ACCOUNT`S OWN NAME STOOD AT (a) -- (b) IS NOT RUN, NOTHING SENT')
    front, places, body = readme()
    fd, bd = hashlib.sha256(front.encode('utf-8')).hexdigest(), hashlib.sha256(body.encode('utf-8')).hexdigest()
    sc = scan_text(body)
    hits = sum(sc.values())
    out = ['b861 -- (R471)(17)(b): THE NEW REPOSITORY, NAMED AS THE ACCOUNT IS (%s%s)' % (now(), '' if send else ', DRY'), '',
           '  THE DELIVERED TEXT: %d bytes, sha256 %s ; THE PLACES SET %d ; THE MARK LEFT %d ; ELSE UNCHANGED %s' % (
               len(front.encode('utf-8')), fd[:16], places, body.count('<account>'), body == front.replace('<account>', ACCT)),
           '  README.md: %d bytes, sha256 %s ; CR %d' % (len(body.encode('utf-8')), bd[:16], body.count('\r')),
           '  THE SCAN BEFORE THE PUSH: host path %(host)d ; profile %(profile)d ; the author`s name %(name)d ; previous address %(address)d ; previous name %(previous_name)d ; ORCID %(orcid)d' % sc]
    print(NL.join(out))
    if hits:
        sys.exit('### THE SCAN HIT %d -- THIS PART STOPS, NOTHING SENT' % hits)
    if send:
        live = listing(True)
        if any(x['name'] == ACCT for x in live):
            sys.exit('### A REPOSITORY OF THE ACCOUNT`S OWN NAME STANDS NOW -- NOTHING SENT')
    import b861_worklist as K
    W = os.path.join(K.SP, 'b861_front')
    if send:
        if os.path.exists(W):
            sys.exit('### THE SCRATCH CLONE STANDS ALREADY -- NOTHING SENT')
        os.makedirs(W)
        with io.open(os.path.join(W, 'README.md'), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
    res = []
    Wc = W if send else None

    def done(r, what):
        if r is None:
            return
        rc, o, e = r
        res.append('  exit %d: %s' % (rc, what))
        if rc != 0:
            out.extend(res + ['  REFUSED: %s' % e.strip()[:400]])
            write_bank('b861_front_repo.txt', NL.join(out) + NL)
            sys.exit('### A CALL OF (b) REFUSED -- CARRIED, NOT TRIED BY ANOTHER ROUTE')
    done(call(['git', 'init', '-b', 'main'], send, cwd=Wc), 'git init, the scratch clone')
    done(call(['git', 'add', 'README.md'], send, cwd=Wc), 'git add README.md')
    done(call(['git', '-c', 'user.name=' + ACCT, '-c', 'user.email=' + ACCT + '@users.noreply.github.com', 'commit', '-m', 'The front page'], send, cwd=Wc),
         'git commit, its one commit, the account`s name as its author')
    done(call(['gh', 'repo', 'create', ACCT + '/' + ACCT, '--public', '--source', '.', '--remote', 'origin', '--push'], send, cwd=Wc),
         'gh repo create, public, its one commit pushed')
    head = None
    if send:
        head = subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True, cwd=W).stdout.strip()
        nf = subprocess.run(['git', 'ls-tree', '--name-only', 'HEAD'], capture_output=True, text=True, cwd=W).stdout.split()
        out += res + ['  THE COMMIT %s ; ITS FILES %s ; ONE PUSH, NO FORCE' % (head[:8], nf)]
    fr = [r for r in ROWS if r['row'] == FRONT_ROW][0]
    r = call(['gh', 'api', '-X', 'PATCH', target(ACCT), '-F', field('has_issues', 'true'), '-f', field('description', fr['about']), '-f', field('homepage', fr['website'])], send)
    if r is not None:
        rc, o, e = r
        if rc != 0:
            out.append('  ISSUES AND THE TWO FIELDS REFUSED (exit %d): %s' % (rc, e.strip()[:400]))
        else:
            j = json.loads(o)
            out.append('  ISSUES %s ; THE ABOUT LINE %s ; THE WEBSITE %s ; VISIBILITY %s (as GitHub answered the call)' % (
                'ON' if j.get('has_issues') else 'OFF', 'SAME' if j.get('description') == fr['about'] else 'DIFFERS',
                'SAME' if j.get('homepage') == fr['website'] else 'DIFFERS', j.get('visibility')))
        out += ['', '### ### **(17)(b) THE NEW REPOSITORY: %s ; README.md sha256 %s ; PLACES SET %d ; SCAN HITS 0.**' % ('MADE' if head else 'NOT MADE', bd[:16], places)]
        write_bank('b861_front_repo.txt', NL.join(out) + NL)


# ---------------------------------------------------------------- (17)(c)

def about(send):
    B = before() if send else dict(rows=[dict(name=r['name'], state='PUBLIC') for r in ROWS])
    st = {j['name']: j['state'] for j in B['rows']}
    out = ['b861 -- (R471)(17)(c): THE ABOUT LINE AND THE WEBSITE FIELD OF EACH OTHER PUBLIC ROW, ONE CALL A REPOSITORY (%s%s)' % (now(), '' if send else ', DRY'), '']
    n = ok = 0
    for r in ROWS:
        if r['row'] == FRONT_ROW:
            continue
        if st.get(r['name']) != 'PUBLIC':
            out.append('  %s: %s AT (a) -- NOT SET' % (r['name'], st.get(r['name'], 'NOT FOUND')))
            continue
        n += 1
        res = call(['gh', 'api', '-X', 'PATCH', target(r['name']), '-f', field('description', r['about']), '-f', field('homepage', r['website'])], send)
        if res is None:
            continue
        rc, o, e = res
        if rc != 0:
            out.append('  %s: REFUSED (exit %d): %s -- CARRIED' % (r['name'], rc, e.strip()[:300]))
            continue
        j = json.loads(o)
        s = j.get('description') == r['about'] and j.get('homepage') == r['website']
        ok += s
        out.append('  %s: SET ; as GitHub answered: the About line %s, the website %s, visibility %s' % (
            r['name'], 'SAME' if j.get('description') == r['about'] else 'DIFFERS', 'SAME' if j.get('homepage') == r['website'] else 'DIFFERS', j.get('visibility')))
    out += ['', '### ### **(17)(c): CALLS %d ; ANSWERED SAME %d ; NOT SET %d.**' % (n, ok, len(ROWS) - 1 - n)]
    if send:
        write_bank('b861_about_set.txt', NL.join(out) + NL)
    print(NL.join(out))


# ---------------------------------------------------------------- N7 after

def after(send):
    L_ = listing(send)
    if L_ is None:
        return
    B = json.loads(rd('b861_fields_before.json'))
    old = {}
    for l in rd('b861_visibility.txt').split(NL):
        p = l.split(' | ')
        if len(p) == 3 and p[0] in ('PRIVATE', 'PUBLIC', 'INTERNAL'):
            old[p[1]] = p[0]
    moved = [x['name'] for x in L_ if x['name'] in old and old[x['name']] != x['visibility']]
    new = [x['name'] for x in L_ if x['name'] not in old]
    gone = sorted(set(old) - set(x['name'] for x in L_))
    by = {x['name']: x['visibility'] for x in L_}
    sec = {n: by.get(n, 'NOT LISTED') for n in B['private']}
    t = vis_bank(L_, 'b861 -- (R471)(N7) AND (15): THE ACCOUNT`S REPOSITORIES AS GITHUB LISTS THEM AFTER THE ACT`S CALLS (tools/b861_pages.py after)')
    t += NL + '### ### **BESIDE (a) (data/b861_visibility.txt): A VISIBILITY CHANGED %d %s ; NEW %d %s ; GONE %d %s ; THE TWO PRIVATE: %s.**' % (
        len(moved), moved, len(new), new, len(gone), gone, ' ; '.join('%s %s' % (k, v) for k, v in sec.items())) + NL
    write_bank('b861_visibility_after.txt', t)
    print(t[-600:])


# ---------------------------------------------------------------- (17)(d)

def table860():
    rows = {}
    cur = None
    for l in rd('b860_deposited.txt').split(NL):
        m = re.match(r'^## (\d\d) (.+)$', l)
        if m:
            cur = '%s %s' % (m.group(1), m.group(2))
        m = re.search(r'identifier 10\.5281/zenodo\.(\d+) ; for all its versions 10\.5281/zenodo\.(\d+)', l)
        if m and cur:
            rows.setdefault(m.group(1), []).append(('VERSION', cur))
            rows.setdefault(m.group(2), []).append(('ALL VERSIONS', cur))
    return rows


def readback(send):
    T = table860()
    front, places, body = readme()
    sets = [r for r in ROWS]
    out = ['b861 -- (R471)(17)(d): THE READ BACK, AS A VISITOR READS, NO CREDENTIAL SENT (%s ; tools/b861_pages.py readback ; agent %s)' % (now(), UA), '',
           '### each request a plain GET carrying no credential; an address of doi.org asked once with no redirect followed, its answer`s location read beside',
           '### b860`s table (data/b860_deposited.txt), so that no request goes to Zenodo; an address of GitHub asked once, redirects within GitHub followed.', '']
    if not send:
        for r in sets:
            print('  VISIT (DRY, NOT SENT): https://api.github.com/repos/%s/%s' % (ACCT, r['name']))
        print('  VISIT (DRY, NOT SENT): https://github.com/%s ; https://github.com/%s/%s/issues ; https://raw.githubusercontent.com/%s/%s/main/README.md' % (ACCT, ACCT, ACCT, ACCT, ACCT))
        links = re.findall(r'\]\((https://[^)\s]+)\)', body)
        print('  VISIT (DRY, NOT SENT): the front page`s links, %d places, %d distinct, each asked once' % (len(links), len(set(links))))
        return
    st, _, page = visit('https://github.com/%s' % ACCT)
    pt = page.decode('utf-8', 'replace')
    shows = st == 200 and 'SIDE Door research laboratory' in pt and 'Every deposited record' in pt
    out.append('  THE ACCOUNT`S FRONT PAGE: answers %s ; the text shown (its first heading and its record table`s summary on the page) %s' % (st, 'YES' if shows else 'NO'))
    st2, _, raw = visit('https://raw.githubusercontent.com/%s/%s/main/README.md' % (ACCT, ACCT))
    same_raw = raw == body.encode('utf-8')
    out.append('  README.md AS SERVED: answers %s ; %d bytes, sha256 %s ; beside the file made: %s' % (st2, len(raw), hashlib.sha256(raw).hexdigest()[:16], 'SAME' if same_raw else 'DIFFERS'))
    st3, _, _ = visit('https://github.com/%s/%s/issues' % (ACCT, ACCT))
    out.append('  THE ISSUES PAGE: answers %s -- %s' % (st3, 'ANSWERS' if st3 == 200 else 'NOT AS WANTED'))
    out += ['', '## EACH REPOSITORY SET, ITS TWO FIELDS BESIDE ITS ROW']
    nsame = nset = 0
    S = {}
    try:
        for l in rd('b861_about_set.txt').split(NL):
            m = re.match(r'^  (\S+): SET ', l)
            if m:
                S[m.group(1)] = True
    except FileNotFoundError:
        pass
    try:
        if '(17)(b) THE NEW REPOSITORY: MADE ' in rd('b861_front_repo.txt'):
            S[ACCT] = True
    except FileNotFoundError:
        pass
    for r in sets:
        if r['name'] not in S:
            out.append('  %-28s NOT SET AT THIS ACT -- not read' % r['name'])
            continue
        nset += 1
        s, _, b = visit('https://api.github.com/repos/%s/%s' % (ACCT, r['name']))
        if s != 200:
            out.append('  %-28s NOT READ WITH ITS CAUSE: answered %s' % (r['name'], s))
            continue
        j = json.loads(b.decode('utf-8'))
        a_ = 'SAME' if (j.get('description') or '') == r['about'] else 'DIFFERS'
        w_ = 'SAME' if (j.get('homepage') or '') == r['website'] else 'DIFFERS'
        nsame += (a_ == w_ == 'SAME')
        out.append('  %-28s the About line %s ; the website %s ; public %s' % (r['name'], a_, w_, not j.get('private')))
    out += ['', '## EACH LINK OF THE FRONT PAGE, ASKED ONCE']
    links = re.findall(r'\]\((https://[^)\s]+)\)', body)
    seen, nok, ndoi, ngh, bad = [], 0, 0, 0, []
    for u in links:
        if u in seen:
            continue
        seen.append(u)
        m = re.match(r'^https://doi\.org/10\.5281/zenodo\.(\d+)$', u)
        if m:
            ndoi += 1
            s, loc, _ = visit(u, follow=False)
            k = re.search(r'zenodo\.org/(?:records?/|doi/10\.5281/zenodo\.)(\d+)', loc or '')
            got = k.group(1) if k else None
            rows = T.get(m.group(1), [])
            on = got == m.group(1) and bool(rows)
            nok += on
            if not on:
                bad.append(u)
            out.append('  %s -> answered %s, the location`s record %s ; beside b860`s table: %s' % (
                u, s, got, ('ON ITS ROW, %s' % '; '.join('%s OF %s' % x for x in rows)) if on else 'ELSEWHERE OR NO ROW'))
        else:
            ngh += 1
            s, _, _ = visit(u)
            nok += (s == 200)
            if s != 200:
                bad.append(u)
            out.append('  %s -> answered %s -- %s' % (u, s, 'ANSWERS' if s == 200 else 'NO PAGE'))
    out += ['', '### ### **(17)(d): THE FRONT PAGE SHOWS THE TEXT %s ; README AS SERVED %s ; ISSUES %s ; REPOSITORIES SET %d, BOTH FIELDS SAME %d ; LINKS %d (doi.org %d, GitHub %d), ANSWERING ON THEIR ROWS %d ; CARRIED %d %s.**' % (
        'YES' if shows else 'NO', 'SAME' if same_raw else 'DIFFERS', 'ANSWERS' if st3 == 200 else st3, nset, nsame, len(seen), ndoi, ngh, nok, len(bad), bad)]
    write_bank('b861_readback.txt', NL.join(out) + NL)
    print(NL.join(out[-40:]))


# ---------------------------------------------------------------- the joining bank [L1] cites

def join():
    """data/b861_pages.txt: the banks of (17)(a) to (d) and N7's, each by its size, sha256 and foot; sends nothing"""
    names = ('b861_visibility.txt', 'b861_fields_before.txt', 'b861_fields_before.json', 'b861_front_repo.txt', 'b861_about_set.txt',
             'b861_visibility_after.txt', 'b861_readback.txt')
    out = ['b861 -- (R471)(17) AND [L1]: THE PAGES, THE BANKS OF (17)(a) TO (d) JOINED BY THEIR FEET (%s ; tools/b861_pages.py join, which sends nothing)' % now(), '',
           '### each bank of the part stands under its own name; this bank names each by its size, its sha256 and its foot. No folder and no path.', '']
    for n in names:
        b = open(os.path.join(D, n), 'rb').read()
        ft = [l for l in b.decode('utf-8').split(NL) if l.startswith('### ### **')]
        out.append('  data/%s ; %d bytes, sha256 %s' % (n, len(b), hashlib.sha256(b).hexdigest()[:16]))
        for f in ft:
            out.append('      ' + f)
    B = before()
    out += ['', '## HOW EACH FIELD IS SET BACK ((17)(e)), from data/b861_fields_before.json, one call a repository, by the author`s own signed-in client:',
            '  gh api -X PATCH repos/%s/<name> -f "description=<its About line before>" -f "homepage=<its website before>"' % ACCT,
            '  the values before, one row a repository (the About line | the website; an empty field stood empty):']
    for j in B['rows']:
        if j['row'] == FRONT_ROW:
            continue
        out.append('    %s | %s | %s' % (j['name'], j['description'] or '(empty)', j['homepage'] or '(empty)'))
    fb = rd('b861_front_repo.txt')
    rb = rd('b861_readback.txt')
    made = '(17)(b) THE NEW REPOSITORY: MADE ' in fb
    m = re.search(r'REPOSITORIES SET (\d+), BOTH FIELDS SAME (\d+) ; LINKS (\d+) \(doi\.org (\d+), GitHub (\d+)\), ANSWERING ON THEIR ROWS (\d+) ; CARRIED (\d+)', rb)
    out += ['', '### ### **THE PAGES: THE NEW REPOSITORY %s ; REPOSITORIES SET %s, BOTH FIELDS SAME %s ; LINKS %s, ANSWERING ON THEIR ROWS %s ; CARRIED %s ; THE BANKS JOINED %d.**' % (
        'MADE' if made else 'NOT MADE', m.group(1) if m else '?', m.group(2) if m else '?', m.group(3) if m else '?', m.group(6) if m else '?', m.group(7) if m else '?', len(names))]
    write_bank('b861_pages.txt', NL.join(out) + NL)
    print(NL.join(out[-3:]))


# ---------------------------------------------------------------- the search, by the syntax tree

def search():
    src = io.open(os.path.abspath(__file__), encoding='utf-8').read()
    tree = ast.parse(src)
    funcs = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
    skip = set()
    for n in ast.walk(funcs['search']):
        skip.add(id(n))
    doc = tree.body[0].value if isinstance(tree.body[0], ast.Expr) else None
    if doc is not None:
        skip.add(id(doc))
    for f in funcs.values():
        if f.body and isinstance(f.body[0], ast.Expr) and isinstance(f.body[0].value, ast.Constant):
            skip.add(id(f.body[0].value))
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
    ACTIONS = [
        ('a change of visibility', r'(?i)^--visibility$|^(private|visibility)=|^edit$|^archive|^unarchive'),
        ('a delete of a repository, branch, tag or release', r'(?i)delete|^DELETE$|/releases|git/refs|^tag$|^branch$|^-d$|^-D$|--delete'),
        ('a default branch', r'(?i)default_branch|--default-branch'),
        ('a collaborator', r'(?i)collaborator'),
        ('a rule', r'(?i)ruleset|/protection|branch_protection'),
        ('a secret', r'(?i)secret'),
        ('a webhook', r'(?i)/hooks|webhook'),
        ('a page setting', r'(?i)/pages|has_pages|has_wiki|has_projects'),
        ('a push to a repository that exists', r'(?i)^push$|^--force|^-f\+|^--mirror$|^--set-upstream$|^remote$'),
        ('a credential', r'(?i)authorization|^token|gh_token|github_token|auth\s+token'),
    ]
    STR = [(n, n.value) for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in skip]
    L = ['b861 -- (R471)(2)(hq): THE SEARCH OF THE PAGES TOOL BY ITS SYNTAX TREE, BEFORE ITS RUN (%s ; tools/b861_pages.py search ; the tool`s sha256 %s)' % (
        now(), hashlib.sha256(src.encode('utf-8')).hexdigest()[:16]), '']
    sub = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and isinstance(n.func.value, ast.Name)
           and n.func.value.id in ('subprocess', 'os') and n.func.attr in ('run', 'Popen', 'call', 'check_call', 'check_output', 'system', 'popen', 'startfile')]
    L.append('## THE PLACES A COMMAND IS SENT: %d' % len(sub))
    for n in sub:
        a0 = n.args[0] if n.args else None
        lit = [e.value for e in a0.elts if isinstance(e, ast.Constant)] if isinstance(a0, ast.List) else None
        L.append('  :%d in %s() %s.%s %s' % (n.lineno, owner(n), n.func.value.id, n.func.attr, ('the literal %s' % lit) if lit is not None else 'a list built by its caller'))
    calls = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == 'call']
    L.append('## THE CALLS THROUGH call(): %d' % len(calls))
    bad = []
    for n in calls:
        a0 = n.args[0]
        lit = [e.value if isinstance(e, ast.Constant) else '<%s>' % type(e).__name__ for e in a0.elts] if isinstance(a0, ast.List) else ['<NOT A LIST>']
        verb = ' '.join(x for x in lit[:3] if isinstance(x, str))
        kind = ('gh api PATCH' if lit[:4] == ['gh', 'api', '-X', 'PATCH'] else 'gh repo list' if lit[:3] == ['gh', 'repo', 'list'] else
                'gh repo create' if lit[:3] == ['gh', 'repo', 'create'] else 'git init' if lit[:2] == ['git', 'init'] else
                'git add' if lit[:2] == ['git', 'add'] else 'git commit' if lit[:1] == ['git'] and 'commit' in lit else 'OTHER')
        if kind == 'OTHER':
            bad.append(n.lineno)
        if kind == 'gh api PATCH':
            tg = [e for e in a0.elts if isinstance(e, ast.Call) and isinstance(e.func, ast.Name) and e.func.id == 'target']
            fl = [e for e in a0.elts if isinstance(e, ast.Call) and isinstance(e.func, ast.Name) and e.func.id == 'field']
            fk = [e.args[0].value if isinstance(e.args[0], ast.Constant) else '<computed>' for e in fl]
            okp = len(tg) == 1 and all(k in FIELDS for k in fk) and len(fl) + len(tg) + 4 + len(fl) == len(a0.elts)
            if not okp:
                bad.append(n.lineno)
            L.append('  :%d in %s() %s ; its repository through target() %d ; its fields %s ; %s' % (n.lineno, owner(n), kind, len(tg), fk, 'AS WANTED' if okp else 'NOT AS WANTED'))
        else:
            L.append('  :%d in %s() %s ; its literal words %s ; %s' % (n.lineno, owner(n), kind, lit, 'NOT AS WANTED' if kind == 'OTHER' else 'AS WANTED'))
        if kind == 'gh repo create' and owner(n) != 'make':
            bad.append(n.lineno)
    vr = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == 'Request']
    L.append('## THE VISITOR`S REQUESTS (urllib Request): %d, each with its headers %s and its method %s' % (
        len(vr), [ast.unparse(k.value) for n in vr for k in n.keywords if k.arg == 'headers'], [ast.unparse(k.value) for n in vr for k in n.keywords if k.arg == 'method']))
    L.append('')
    L.append('## EACH ACTION (2)(hq) FORBIDS, SEARCHED IN EVERY STRING OF THE TOOL BUT THIS SEARCH`S OWN AND THE DOCSTRINGS')
    tot = 0
    for name, pat in ACTIONS:
        hits = [(n.lineno, v) for n, v in STR if re.search(pat, v)]
        tot += len(hits)
        L.append('  %-50s %d %s' % (name, len(hits), ' ; '.join(':%d %r' % h for h in hits)))
    ghr = [n for n in calls if isinstance(n.args[0], ast.List) and [e.value for e in n.args[0].elts[:3] if isinstance(e, ast.Constant)] == ['gh', 'repo', 'create']]
    L.append('  the one push the tool makes: gh repo create --push, in make() alone (%d), after the listing reads no repository of the account`s name, to the repository it has just made' % len(ghr))
    L.append('')
    L.append('### ### **THE SEARCH OF THE PAGES TOOL BY ITS SYNTAX TREE: COMMANDS SENT IN %d PLACE(S), EACH IN call() OR A READ OF THE SCRATCH CLONE ; CALLS THROUGH call() %d, NOT AS WANTED %d ; A STRING THAT NAMES A FORBIDDEN ACTION %d ; THE PUSH ONE, OF THE NEW REPOSITORY.**' % (
        len(sub), len(calls), len(bad), tot))
    t = NL.join(L) + NL
    print(t)
    return t, len(bad), tot


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    if mode == 'search':
        t, b, h = search()
        write_bank(sys.argv[2] if len(sys.argv) > 2 and re.match(r'^b861_pages_search_\d\.txt$', sys.argv[2]) else 'b861_pages_search.txt', t)
    elif mode == 'dry':
        print('b861 -- (R471)(2)(hq): THE PAGES TOOL`S DRY RUN, EACH CALL PRINTED AND NONE SENT (%s) ; the account %s ; the names it may set %d' % (now(), ACCT, len(ALLOWED)))
        listing(False)
        make(False)
        about(False)
        print('  (after) the listing again:')
        after(False)
        readback(False)
        print('### ### **THE DRY RUN: CALLS PRINTED %d, SENT %d.**' % (len(SENT), sum(1 for s in SENT if s[1])))
    elif mode == 'stands':
        stands()
    elif mode == 'make':
        make(True)
    elif mode == 'about':
        about(True)
    elif mode == 'after':
        after(True)
    elif mode == 'readback':
        readback(True)
    elif mode == 'join':
        join()
    else:
        sys.exit('usage: b861_pages.py search|dry|stands|make|about|after|readback|join')
