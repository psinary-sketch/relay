# -*- coding: utf-8 -*-
"""tools/b775_t8search.py -- b775, (R385)(6), part 2's (T)(8) (data/b775_clauses.txt :189-:202): THE SEARCH OF THE AUTHOR'S MACHINE FOR
THE CORRELATION STUDY'S LIST OF 100 L-FUNCTIONS, THEIR ZEROS AND A SCRIPT, by file name and by content, every path masked. Written by the
Write tool and committed before any run of it (N2). Read only: no file is opened for writing but the act's two banks and, where asked, one
scratch file of the hits' places, which is outside the relay and never banked or printed.

  python -X utf8 -I -u tools/b775_t8search.py controls
  python -X utf8 -I -u tools/b775_t8search.py search <part> [--seconds N] [--places <scratch file>] [--bank]
      part: profile          the user's profile from its root, its AppData apart
            drive:<L>        a drive from its root, the system's folders and the user folders apart (the profile is its own part)
      --bank sets the part's figures and hits in data/b775_t8_search.json and renders data/b775_t8_search.txt from every part banked

THE SEARCH. A folder is pruned by its name (the system's folders and the profile's application data at the part's root alone; version
control, build trees, caches, toolchains and an editor's extensions at any depth), a link or junction is not followed, a file the host
holds online only is not read (reading it would fetch it), or a folder is pruned by what it is (a Lean build tree, a folder named build
beside a lean-toolchain file; the relay; the papers' repository; the profile when a drive is walked), each prune counted by its rule. A
Lean project is walked: its build tree alone is pruned, since a folder holding a lean-toolchain file can hold other things (at its first
search the papers' tree stood inside one and was pruned with it). A file is a NAME hit where its name carries a word of the study (lmfdb, L-function, correlation, conductor, synthetic, zeros). A file
of a text kind is read (one over the cap of 4 MB by stream, a megabyte at a time, so that nothing is left unread for its size), and so
is each text member of a zip archive or an office document (an archive of another kind is counted and not opened); each is a CONTENT
hit of one or more kinds: SCRIPT (a program's text naming a correlation and the
database or a conductor), LIST (fifty or more labels of the database's L-functions), FIGURES (the study's figures beside a correlation:
0.42 and 0.34, or 879), ZEROS (a file whose name carries zero, a thousand or more lines of numbers), CODE (a text not a program's, an
export of conversations or a document, holding code: a correlation's call, a mark of code and the database or a conductor; at its third
form a script kept as code inside such a text was classed by nothing). Each hit is printed by its number, its
part, its kinds, its extension, its size, the opening of its sha256 and its date; never its name, its folder or its path. THE BOUND is
printed with the hits: the part, the folders entered and pruned by rule, the files seen, read and over the cap, the bytes read, the time,
and whether the time cap stopped the walk.
"""
import codecs
import hashlib
import io
import json
import os
import re
import shutil
import sys
import tempfile
import time
import zipfile
import zlib

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
sys.path.insert(0, T)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

NL = '\n'
OUT_TXT, OUT_JSON = 'data/b775_t8_search.txt', 'data/b775_t8_search.json'
CAP_BYTES = 4 * 1024 * 1024
TEXT_EXT = {'.txt', '.csv', '.tsv', '.json', '.py', '.ipynb', '.md', '.dat', '.gp', '.sage', '.m', '.r', '.jl', '.log', '.out', '.tex',
            '.sql', '.xml', '.yaml', '.yml', '.html', '.htm', '.js', '.ts', '.c', '.cpp', '.h', '.mpl', '.mw', '.nb', '.mat', '.text'}
PROG_EXT = {'.py', '.ipynb', '.gp', '.sage', '.m', '.r', '.jl', '.js', '.ts', '.c', '.cpp', '.mpl', '.mw', '.nb'}
PRUNE_ANY = {'.git': 'version control', '.svn': 'version control', '.hg': 'version control', '.lake': 'a build tree',
             'lake-packages': 'a build tree', 'node_modules': 'a build tree', '__pycache__': 'a build tree', '.venv': 'a build tree',
             'venv': 'a build tree', 'site-packages': 'a build tree', '.cache': 'a cache', '.mypy_cache': 'a cache',
             '.pytest_cache': 'a cache', '.elan': 'a toolchain', '.rustup': 'a toolchain', '.cargo': 'a toolchain',
             '.vscode': 'an editor`s extensions', '.npm': 'a package cache', '.nuget': 'a package cache', '.gradle': 'a package cache',
             '.m2': 'a package cache', '$recycle.bin': 'the system'}
PRUNE_ROOT = {'system volume information': 'the system', 'windows': 'the system', 'program files': 'the system',
              'program files (x86)': 'the system', 'programdata': 'the system', 'recovery': 'the system', 'perflogs': 'the system',
              '$windows.~bt': 'the system', '$windows.~ws': 'the system', 'msocache': 'the system', 'config.msi': 'the system',
              'appdata': 'the profile`s application data', 'users': 'the user folders (the profile is its own part)'}
ONLINE_ONLY = 0x400000 | 0x40000 | 0x1000
STREAM_CHUNK = 1 << 20
ZIP_EXT = {'.zip', '.docx', '.xlsx', '.pptx', '.odt', '.ods'}
OTHER_ARCHIVES = {'.7z', '.rar', '.tar', '.gz', '.tgz', '.bz2', '.xz'}
NAME_RX = re.compile(r'lmfdb|l[-_ ]?functions?(?![a-z])|lfunc|correlat|conductor|synthetic|zeros', re.I)
LABEL_RX = re.compile(r'(?<![\w.-])\d-\d+-\d+\.\d+-[cr]\d+(?:\.\d+)?(?:-\d+)+(?![\w.])')
LABEL2_RX = re.compile(r'\b(?:EllipticCurve/Q|ModularForm/GL2|Character/Dirichlet|Genus2Curve/Q|ArtinRepresentation|NumberField)/[\w.]+')
NUMLINE_RX = re.compile(r'^\s*[-+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?(?:[\s,;]+[-+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?)*\s*$')
CORR_RX = re.compile(r'correlation|corrcoef|pearsonr|spearmanr|\bcorr\(', re.I)
CORRCALL_RX = re.compile(r'corrcoef\s*\(|pearsonr\s*\(|spearmanr\s*\(|kendalltau\s*\(|\.corr\s*\(')
CODE_RX = re.compile(r'\bimport\s+(?:numpy|scipy|pandas|mpmath|requests|json|math|csv)\b|\bfrom\s+(?:scipy|numpy|lmfdb|mpmath|sage)\b'
                     r'|\bnp\.\w+\(|\bdef\s+\w+\s*\(')


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def real(p):
    return os.path.normcase(os.path.realpath(p))


def is_lean_project(d):
    try:
        return os.path.isfile(os.path.join(d, 'lean-toolchain'))
    except OSError:
        return False


def classify_stream(name, ext, fh):
    """the content kinds of a text stream read in chunks of a megabyte, whole lines at a time (a line longer than the cap read in
    segments, the last 256 characters kept for the next), and its sha256 and byte count beside them: one reader for a file in memory,
    a file over the cap and an archive's member alike."""
    h = hashlib.sha256()
    nbytes = 0
    f = dict(corr=False, corrcall=False, code=False, lmfdb=False, cond=False, f042=False, f034=False, f879=False, labels=0, nums=0)
    zero_name = 'zero' in name.lower()

    def scan(seg, count):
        if not f['corr'] and CORR_RX.search(seg):
            f['corr'] = True
        if not f['corrcall'] and CORRCALL_RX.search(seg):
            f['corrcall'] = True
        if not f['code'] and CODE_RX.search(seg):
            f['code'] = True
        low = seg.lower()
        f['lmfdb'] = f['lmfdb'] or 'lmfdb' in low
        f['cond'] = f['cond'] or 'conductor' in low
        f['f042'] = f['f042'] or '0.42' in seg
        f['f034'] = f['f034'] or '0.34' in seg
        f['f879'] = f['f879'] or '879' in seg
        if count:
            f['labels'] += len(LABEL_RX.findall(count)) + len(LABEL2_RX.findall(count))
            if zero_name:
                f['nums'] += sum(1 for l in count.split('\n') if NUMLINE_RX.match(l))
    dec = codecs.getincrementaldecoder('utf-8')('replace')
    carry = ''
    while True:
        b = fh.read(STREAM_CHUNK)
        if not b:
            break
        h.update(b)
        nbytes += len(b)
        s = carry + dec.decode(b)
        cut = s.rfind('\n')
        if cut >= 0:
            done, carry = s[:cut], s[cut + 1:]
            scan(done, done)
        else:
            carry = s
        if len(carry) > CAP_BYTES:
            scan(carry, carry[:-256])
            carry = carry[-256:]
    s = carry + dec.decode(b'', final=True)
    if s:
        scan(s, s)
    kinds = []
    if ext in PROG_EXT and f['corr'] and (f['lmfdb'] or f['cond']):
        kinds.append('SCRIPT')
    if f['labels'] >= 50:
        kinds.append('LIST')
    if f['corr'] and ((f['f042'] and f['f034']) or f['f879']):
        kinds.append('FIGURES')
    if zero_name and f['nums'] >= 1000:
        kinds.append('ZEROS')
    if ext not in PROG_EXT and f['corrcall'] and f['code'] and (f['lmfdb'] or f['cond']):
        kinds.append('CODE')
    return kinds, f['labels'], f['nums'], h.hexdigest(), nbytes


def classify(name, ext, data):
    """the content kinds of one text file's bytes, by the stream reader."""
    kinds, labels, nums, _sha, _n = classify_stream(name, ext, io.BytesIO(data))
    return kinds, labels, nums


def walk(root, prune_real, seconds, now=time.time):
    """the walk of one part: the hits (with their places, kept apart from the print) and the bound."""
    t0 = now()
    st = dict(entered=0, pruned={}, files=0, read=0, bytes_read=0, over_cap=0, over_cap_streamed=0, zips=0, zip_members_read=0,
              archives_not_opened=0, unreadable=0, links=0, online_only=0, stopped=False)
    hits = []
    stack = [root]
    while stack:
        if now() - t0 > seconds:
            st['stopped'] = True
            st['left'] = len(stack)
            break
        d = stack.pop()
        st['entered'] += 1
        try:
            it = list(os.scandir(d))
        except OSError:
            st['unreadable'] += 1
            continue
        at_root = d == root
        for e in it:
            try:
                if e.is_symlink() or (hasattr(e, 'is_junction') and e.is_junction()):
                    st['links'] += 1
                    continue
                if e.is_dir(follow_symlinks=False):
                    nm = e.name.lower()
                    rule = PRUNE_ANY.get(nm) or (PRUNE_ROOT.get(nm) if at_root else None)
                    if rule is None and real(e.path) in prune_real:
                        rule = prune_real[real(e.path)]
                    if rule is None and nm == 'build' and is_lean_project(d):
                        rule = 'a Lean build tree'
                    if rule:
                        st['pruned'][rule] = st['pruned'].get(rule, 0) + 1
                    else:
                        stack.append(e.path)
                    continue
                if not e.is_file(follow_symlinks=False):
                    continue
            except OSError:
                st['unreadable'] += 1
                continue
            st['files'] += 1
            ext = os.path.splitext(e.name)[1].lower()
            kinds = ['NAME'] if NAME_RX.search(e.name) else []
            labels = nums = 0
            try:
                est = e.stat(follow_symlinks=False)
                size, mtime = est.st_size, est.st_mtime
                online = bool(getattr(est, 'st_file_attributes', 0) & ONLINE_ONLY)
            except OSError:
                st['unreadable'] += 1
                continue
            data = sha = None
            if online:
                st['online_only'] += 1
            elif ext in TEXT_EXT:
                if size > CAP_BYTES:
                    st['over_cap'] += 1
                    try:
                        with open(e.path, 'rb') as fh:
                            ck, labels, nums, sha, nb = classify_stream(e.name, ext, fh)
                        st['over_cap_streamed'] += 1
                        st['bytes_read'] += nb
                        kinds += ck
                    except OSError:
                        st['unreadable'] += 1
                else:
                    try:
                        with open(e.path, 'rb') as fh:
                            data = fh.read()
                        st['read'] += 1
                        st['bytes_read'] += len(data)
                        ck, labels, nums = classify(e.name, ext, data)
                        kinds += ck
                    except OSError:
                        st['unreadable'] += 1
            elif ext in ZIP_EXT:
                try:
                    with zipfile.ZipFile(e.path) as z:
                        st['zips'] += 1
                        for zi in z.infolist():
                            if zi.is_dir():
                                continue
                            mname = zi.filename.rsplit('/', 1)[-1]
                            mext = os.path.splitext(mname)[1].lower()
                            mk = ['NAME'] if NAME_RX.search(mname) else []
                            ml = mn = 0
                            msha = None
                            if mext in TEXT_EXT:
                                with z.open(zi) as fh:
                                    ck, ml, mn, msha, nb = classify_stream(mname, mext, fh)
                                st['zip_members_read'] += 1
                                st['bytes_read'] += nb
                                mk += ck
                            if mk:
                                hits.append(dict(kinds=mk, ext=mext or '(none)', bytes=zi.file_size, sha256=msha,
                                                 date='%04d-%02d-%02d' % zi.date_time[:3], labels=ml, number_lines=mn,
                                                 place=e.path + '::' + zi.filename, in_archive=True))
                except (OSError, zipfile.BadZipFile, RuntimeError, NotImplementedError, EOFError, ValueError, zlib.error):
                    st['unreadable'] += 1
            elif ext in OTHER_ARCHIVES:
                st['archives_not_opened'] += 1
            if kinds:
                if sha is None and data is None and size <= CAP_BYTES and not online:
                    try:
                        with open(e.path, 'rb') as fh:
                            data = fh.read()
                    except OSError:
                        data = None
                if sha is None and data is not None:
                    sha = hashlib.sha256(data).hexdigest()
                hits.append(dict(kinds=kinds, ext=ext or '(none)', bytes=size, sha256=sha,
                                 date=time.strftime('%Y-%m-%d', time.gmtime(mtime)), labels=labels, number_lines=nums, place=e.path))
    st['seconds'] = round(now() - t0, 1)
    return hits, st


def roots_of(part):
    """the root of a part and the folders pruned by what they are, each by its rule; no path printed."""
    import b775_worklist as W
    prof = os.path.expanduser('~')
    prune = {real(RELAY): 'the relay', real(W.PP): 'the papers` repository'}
    if part == 'profile':
        return prof, prune
    m = re.match(r'^drive:([A-Za-z])$', part)
    if m:
        prune[real(prof)] = 'the profile (its own part)'
        return m.group(1).upper() + ':\\', prune
    return None, None


def render_part(name, P):
    st = P['bound']
    W = ['## THE PART %s (searched %s): FOLDERS ENTERED %d ; PRUNED %s ; FILES SEEN %d ; TEXT FILES READ %d ; OVER THE CAP OF %d '
         'BYTES %d, READ BY STREAM %d ; ARCHIVES OPENED %d, TEXT MEMBERS READ %d ; ARCHIVES OF OTHER KINDS NOT OPENED %d ; BYTES READ %d ; '
         'ONLINE ONLY, NOT READ %d ; LINKS AND JUNCTIONS NOT FOLLOWED %d ; UNREADABLE %d ; %.1f s%s' % (
             name, P['at'], st['entered'], ', '.join('%s %d' % (k, v) for k, v in sorted(st['pruned'].items())) or 'none', st['files'],
             st['read'], CAP_BYTES, st['over_cap'], st.get('over_cap_streamed', 0), st.get('zips', 0), st.get('zip_members_read', 0),
             st.get('archives_not_opened', 0), st['bytes_read'], st.get('online_only', 0), st.get('links', 0), st['unreadable'],
             st['seconds'],
             ' ; STOPPED AT THE TIME CAP OF %d s, %d FOLDERS NOT ENTERED' % (P['cap'], st.get('left', 0)) if st['stopped'] else ' ; WALKED WHOLE')]
    byk = {}
    for h in P['hits']:
        for k in h['kinds']:
            byk[k] = byk.get(k, 0) + 1
    W.append('  HITS %d ; %s' % (len(P['hits']), ' ; '.join('%s %d' % (k, byk.get(k, 0)) for k in ('NAME', 'SCRIPT', 'LIST', 'FIGURES', 'ZEROS',
                                                                                                 'CODE'))))
    content = [h for h in P['hits'] if set(h['kinds']) - {'NAME'}]
    for h in content:
        W.append('  #%d %s | %s | %d bytes | sha256 %s | %s | labels %d ; number lines %d%s' % (
            h['n'], '+'.join(h['kinds']), h['ext'], h['bytes'], (h['sha256'] or 'NOT READ')[:16], h['date'], h['labels'], h['number_lines'],
            ' | a member of an archive' if h.get('in_archive') else ''))
    names = [h for h in P['hits'] if set(h['kinds']) == {'NAME'}]
    ext = {}
    for h in names:
        ext[h['ext']] = ext.get(h['ext'], 0) + 1
    W.append('  NAME HITS ALONE %d, by extension: %s' % (len(names), ', '.join('%s %d' % (k, v) for k, v in sorted(ext.items())) or 'none'))
    return W


def render(J):
    W = ['b775 -- (R385)(6), PART 2`S (T)(8): THE SEARCH OF THE AUTHOR`S MACHINE FOR THE CORRELATION STUDY`S LIST, ZEROS AND SCRIPT, by '
         'tools/b775_t8search.py at %s' % utc(),
         '### the clause: data/b775_clauses.txt :189-:202 ; by file name and by content ; every path masked: a hit is printed by its number, '
         'kinds, extension, size, sha256 and date, never its name, folder or path ; no file opened for writing outside the act`s banks', '']
    parts = J['parts']
    for name in sorted(parts):
        W += render_part(name, parts[name]) + ['']
    found = {k: sum(1 for p in parts.values() for h in p['hits'] if k in h['kinds']) for k in ('SCRIPT', 'LIST', 'FIGURES', 'ZEROS',
                                                                                             'CODE')}
    whole = all(not p['bound']['stopped'] for p in parts.values())
    W.append('### ### **THE (T)(8) SEARCH: PARTS %d (%s), %s ; LIST %d ; ZEROS %d ; SCRIPT %d ; CODE %d ; FIGURES %d ; NAME HITS %d.**' % (
        len(parts), ', '.join(sorted(parts)), 'EACH WALKED WHOLE' if whole else 'ONE OR MORE STOPPED AT THE TIME CAP',
        found['LIST'], found['ZEROS'], found['SCRIPT'], found['CODE'], found['FIGURES'],
        sum(1 for p in parts.values() for h in p['hits'] if 'NAME' in h['kinds'])))
    return NL.join(W) + NL


def search(part, seconds, places, bank):
    root, prune = roots_of(part)
    if not root:
        print('REFUSED: a part is profile or drive:<letter>')
        return 2
    if not os.path.isdir(root):
        print('REFUSED: the part %s has no root on this machine' % part)
        return 2
    hits, st = walk(root, prune, seconds)
    for i, h in enumerate(hits, 1):
        h['n'] = i
    P = dict(at=utc(), cap=seconds, bound=st, hits=[{k: v for k, v in h.items() if k != 'place'} for h in hits])
    if places:
        with io.open(places, 'w', encoding='utf-8', newline='\n') as fh:
            for h in hits:
                fh.write('%d\t%s\t%s\n' % (h['n'], '+'.join(h['kinds']), h['place']))
    out = NL.join(render_part(part, P)) + NL
    import b775_gate as G
    ids = G.live_ids()
    if G.needles_in(out, ids):
        print('REFUSED: a needle stands in the print; nothing printed or banked')
        return 1
    print(out)
    if bank:
        jp = os.path.join(RELAY, *OUT_JSON.split('/'))
        J = json.load(io.open(jp, encoding='utf-8')) if os.path.isfile(jp) else dict(act='b775', clause='data/b775_clauses.txt :189-:202', parts={})
        J['parts'][part] = P
        js = json.dumps(J, ensure_ascii=False, indent=1) + NL
        txt = render(J)
        if G.needles_in(js, ids) or G.needles_in(txt, ids):
            print('REFUSED: a needle stands in the bank; nothing banked')
            return 1
        for p, s in ((OUT_JSON, js), (OUT_TXT, txt)):
            with io.open(os.path.join(RELAY, *p.split('/')), 'w', encoding='utf-8', newline='\n') as fh:
                fh.write(s)
        print(txt.split(NL)[-2])
        print('BANKED: %s, %s' % (OUT_TXT, OUT_JSON))
    return 0


# ================================================================================ THE CONTROLS
def controls():
    res = []

    def want(name, got, wanted):
        ok = got == wanted
        res.append(ok)
        print('  (%d) %s: %s%s' % (len(res), name, 'AS WANTED' if ok else 'NOT AS WANTED', '' if ok else ' -- got %r, wanted %r' % (got, wanted)))

    base = tempfile.mkdtemp(prefix='t8ctl_')
    try:
        def put(rel, data):
            p = os.path.join(base, *rel.split('/'))
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, 'wb') as fh:
                fh.write(data.encode('utf-8') if isinstance(data, str) else data)
        labels = NL.join('2-%d-1.1-c1-0-%d' % (11 + i, i % 3) for i in range(60))
        put('w/lmfdb_names.pdf', b'%PDF binary')
        put('w/study.py', 'import numpy\nr = numpy.corrcoef(a, b)  # over LMFDB curves\n')
        put('w/sub/labels.txt', labels)
        put('w/sub/notes.md', 'the correlation was 0.42 on 56 and 0.34 on 100\n')
        put('w/plain.txt', 'nothing of the study here\n')
        put('w/zeros_list.dat', NL.join('%d.%04d' % (14 + i, i) for i in range(1200)))
        put('w/.git/objects/study.py', 'corrcoef lmfdb conductor\n')
        put('w/AppData/study.py', 'corrcoef lmfdb conductor\n')
        put('w/leanproj/lean-toolchain', 'leanprover/lean4:v4\n')
        put('w/leanproj/build/study.py', 'corrcoef lmfdb conductor\n')
        put('w/leanproj/aside/corr.py', 'corrcoef lmfdb conductor\n')
        put('w/relaylike/study.py', 'corrcoef lmfdb conductor\n')
        put('w/big.txt', 'correlation 0.42 0.34 ' + 'x' * (CAP_BYTES + 10))
        put('w/deep/Windows/lmfdb_deep.pdf', b'%PDF binary')
        put('w/sub/urls.txt', NL.join('EllipticCurve/Q/%d.a' % (50 + i) for i in range(60)))
        put('w/elsewhere/build/kept.md', 'the correlation was 0.42 on 56 and 0.34 on 100\n')
        with zipfile.ZipFile(os.path.join(base, 'w', 'arch.zip'), 'w', zipfile.ZIP_DEFLATED) as z:
            z.writestr('inner/study_corr.py', 'import numpy\nnumpy.corrcoef(a, b)  # LMFDB\n')
            z.writestr('inner/lfunctions.png', b'\x89PNG binary')
            z.writestr('inner/plain.txt', 'nothing of the study\n')
        put('w/other.7z', b'7z binary')
        put('w/chat_export.txt', '{"text": "import numpy as np\\nr = np.corrcoef(d, k)  # conductor q from the LMFDB\\n"}\n')
        put('w/prose.md', 'the correlation with the conductor in the LMFDB data was studied with np.corrcoef in a script\n')
        hits, st = walk(os.path.join(base, 'w'), {real(os.path.join(base, 'w', 'relaylike')): 'the relay'}, 60)
        kinds = sorted((os.path.basename(h['place']), '+'.join(h['kinds'])) for h in hits)
        want('the hits by kind: a name alone (a PDF, not read; one beneath a folder named as the system`s, below the root and so walked), '
             'a script (one inside a Lean project beside its build tree, one a member of a zip), a list of labels in each of the two forms, '
             'the figures (one in a folder named build where no lean-toolchain stands beside it, one in a file over the cap read by stream), '
             'a file of zeros, a member of a zip by its name, code kept inside a text of conversations (and not prose naming a call '
             'with no mark of code)',
             kinds, sorted([('lmfdb_names.pdf', 'NAME'), ('lmfdb_deep.pdf', 'NAME'), ('study.py', 'SCRIPT'), ('corr.py', 'SCRIPT'),
                            ('labels.txt', 'LIST'), ('urls.txt', 'LIST'), ('notes.md', 'FIGURES'), ('kept.md', 'FIGURES'),
                            ('zeros_list.dat', 'NAME+ZEROS'), ('big.txt', 'FIGURES'), ('study_corr.py', 'SCRIPT'),
                            ('lfunctions.png', 'NAME'), ('chat_export.txt', 'CODE')]))
        want('the prunes by rule: version control, the profile`s application data, a Lean build tree and not its project, the relay by what '
             'it is', st['pruned'], {'version control': 1, 'the profile`s application data': 1, 'a Lean build tree': 1, 'the relay': 1})
        want('a text file over the cap read by stream and counted; no file unreadable', (st['over_cap'], st['over_cap_streamed'],
                                                                                       st['unreadable']), (1, 1, 0))
        want('the archives: one zip opened and its two text members read, a 7z counted and not opened',
             (st['zips'], st['zip_members_read'], st['archives_not_opened']), (1, 2, 1))
        want('the walk whole within its time', st['stopped'], False)
        for i, h in enumerate(hits, 1):
            h['n'] = i
        P = dict(at='T', cap=60, bound=st, hits=[{k: v for k, v in h.items() if k != 'place'} for h in hits])
        out = NL.join(render_part('control', P))
        leaked = [s for s in ('t8ctl_', 'lmfdb_names', 'lmfdb_deep', 'study.py', 'corr.py', 'labels.txt', 'urls.txt', 'notes.md', 'kept.md',
                              'zeros_list', base, 'leanproj', 'relaylike', 'aside', 'elsewhere', 'arch.zip', 'study_corr', 'lfunctions',
                              'inner', 'other.7z', 'big.txt', 'chat_export', 'prose.md') if s in out]
        want('the print carries no name, folder or path of a hit or of the walk', leaked, [])
        want('the print counts each kind', [l for l in out.split(NL) if l.startswith('  HITS')],
             ['  HITS 13 ; NAME 4 ; SCRIPT 3 ; LIST 2 ; FIGURES 3 ; ZEROS 1 ; CODE 1'])
        want('the print says which hits are members of an archive', sum(1 for l in out.split(NL) if l.endswith('a member of an archive')), 1)
        clock = iter([0.0, 0.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0])
        _h2, st2 = walk(os.path.join(base, 'w'), {}, 1, now=lambda: next(clock, 9.0))
        want('a walk past its time cap stopped and said so, folders left counted', (st2['stopped'], st2.get('left', 0) > 0), (True, True))
        want('a list of fewer than fifty labels no LIST; a program without the database or a conductor no SCRIPT',
             [classify('a.txt', '.txt', ('2-11-1.1-c1-0-0\n' * 10).encode())[0], classify('b.py', '.py', b'corrcoef(x, y)')[0]], [[], []])
        want('the figures need a correlation beside them', classify('c.txt', '.txt', b'0.42 and 0.34')[0], [])
        want('a part not of the two forms refused', roots_of('elsewhere'), (None, None))
        many = ('\n'.join('2-%d-1.1-c1-0-%d' % (11 + i, i % 3) for i in range(60000)) + '\n').encode()
        cs = classify_stream('m.txt', '.txt', io.BytesIO(many))
        want('labels counted exactly across the stream`s chunk boundaries (a list of %d bytes), the sha256 and the bytes of the whole' % len(many),
             (cs[1], cs[3], cs[4]), (60000, hashlib.sha256(many).hexdigest(), len(many)))
        one = ('correlation ' + 'x' * (CAP_BYTES + 5) + ' 0.42 and 0.34').encode()
        want('a line longer than the cap read in segments, a figure beyond the first segment found', classify('one.txt', '.txt', one)[0],
             ['FIGURES'])
        code = b'import numpy as np\nr = np.corrcoef(a, b)  # LMFDB\n'
        want('code: in a text it is CODE, in a program SCRIPT and not CODE, without a mark of code or a call nothing, and the call '
             'beyond the stream`s first chunk found',
             [classify('e.txt', '.txt', code)[0], classify('e.py', '.py', code)[0],
              classify('f.md', '.md', b'r = corrcoef(a, b) over the LMFDB')[0], classify('g.md', '.md', b'import numpy  # LMFDB')[0],
              classify('h.txt', '.txt', b'import numpy  # LMFDB\n' + b'x\n' * (STREAM_CHUNK // 2 + 10) + b'np.corrcoef(a, b)\n')[0]],
             [['CODE'], ['SCRIPT'], [], [], ['CODE']])
    finally:
        if os.path.basename(base).startswith('t8ctl_') and os.path.dirname(os.path.realpath(base)) == os.path.realpath(tempfile.gettempdir()):
            shutil.rmtree(base)
    print('### ### **THE (T)(8) SEARCH`S CONTROLS: %d OF %d AS WANTED.**' % (sum(res), len(res)))
    return 0 if all(res) else 1


def main(a):
    def opt(n, d=None):
        return a[a.index(n) + 1] if n in a and a.index(n) + 1 < len(a) else d
    if a[:1] == ['controls']:
        return controls()
    if a[:1] == ['search'] and len(a) >= 2:
        return search(a[1], int(opt('--seconds', '500')), opt('--places'), '--bank' in a)
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
