# -*- coding: utf-8 -*-
"""tools/b858_deposit.py -- b858, (R468)(17): THE DEPOSIT MADE READY FOR THE AUTHOR'S HAND. Written at step zero, committed before its run
and run dry over a planted folder ((17): "Its tool is written at step zero, committed before its run and run dry over a planted folder").
New at this act ((R468)(2): "its last part, (17), is new at this act and its tool is written at step zero and run dry there").

THE PARTS, each its own call, each printing and, with `write`, writing its bank part:
  dry                    the planted folder: two planted kernels (one whose change is in helper files alone, one whose change reaches a
                         Lean file), a planted paper with a table and formulas, a planted record set; each part below run over it and
                         read AS WANTED or NOT AS WANTED; nothing of the relay, the papers, the gate or a kernel is read or written.
  tool                   (17)(c): the tool the seat holds for a printable copy, printed: the system's Chromium browser in its headless
                         print mode, fed a page this tool composes from the paper's Markdown (headings, paragraphs, lists, tables, quotes,
                         emphasis; the formulas are the paper's own Unicode and are set as text), with pypdf to read the pages back.
  trees KERNEL           (17)(a): the kernel at the tag the papers cite: each line of its tree that holds a folder of the host or the
                         previous name of the account, by file and line number, no line quoted; the kind of each file (a Lean file, a
                         toolchain file, a manifest, a workflow or a helper); main beside the tag; the new tag (the cited tag's last part
                         raised by one) and whether it stands, locally and at the remote (one remote read). Writes nothing in the kernel.
  apply KERNEL           (17)(a), ON THE ANSWER TO CUT: the change made in the kernel's working tree on the branch the one-call tool
                         checked out at the tag's commit -- the line of the ignore file removed, or the previous name replaced by the
                         account's present name -- and no other byte; the diff against the tag read by file names and line counts; a
                         Lean file, a toolchain file, a manifest or a workflow in the diff stops the kernel and the change is undone.
                         The commit, the push and the tag are the one-call tool's and tools/push_gated.sh's, each its own message.
  licences               (17)(b): for each kernel of (16) at the tag that deposits, whether its tree holds a licence file and its opening line.
  trial                  (17)(c): the copy of The Third Identity Element made and read: its pages read for a formula left as source and
                         for a table drawn as running text.
  copies                 (17)(c): the twenty copies, each made and read as the trial is; written to the work folder alone.
  folders                (17)(d): one folder a record, in the seat's scratch: the files the record takes and its page text; the bank.
  check                  (17)(d): each paper's file equal by its bytes to its copy inside the gate; each companion's copy in the
                         monograph's folder equal to the file in its own folder; the string scan over every file of every folder, the
                         printable copies read as text and the archives read member by member; a hit by its file and line, no string.

No folder and no path is printed to a bank or to the screen ((17)(d), the author's word for this act); a folder is named by its record.
No record is opened, nothing is sent to Zenodo, no credential is handled, no module is built and no toolchain is run ((15)).

  python -X utf8 -u tools/b858_deposit.py <part> [KERNEL] [write]
"""
import hashlib
import html as HTML
import io
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import zipfile

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
for _p in (os.path.join(T, 'standing'), T):
    if _p not in sys.path:
        sys.path.insert(0, _p)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b855_records as REC   # noqa: E402  b855's records tool, a library here: its scan, its archive, its licence and README readers ((R468)(2)(he): the records tool is not run; b858 step zero set back from the carry's shift, the file b857 imported)
import b858_worklist as WL   # noqa: E402  SP, the scratch folder in its reader form

ACT, NL = 'b858', '\n'
D = os.path.join(RELAY, 'data')
KTREES = os.path.join(D, 'b858_kernel_trees.txt')
FOLDB = os.path.join(D, 'b858_deposit_folders.txt')
WORK = os.path.join(WL.SP, 'b858_deposit_work')
OUTF = os.path.join(WL.SP, 'b858_deposit')        # ### the folders of (17)(d): in the seat's scratch, outside every repository
PAGE_TEXTS = os.path.join(D, 'b857_page_texts.txt')   # ### b858 step zero mend: the page texts the delivery brought at b857; this act brings none
PAGE_TEXTS_SHA = '41af2026'
THREE = ('SIDE-kernel', 'SIDE-cosmo', 'SIDE-trivium')   # ### (17)(a)
WHAT = {'SIDE-kernel': 'host_folder', 'SIDE-cosmo': 'previous_name', 'SIDE-trivium': 'previous_name'}   # ### (17)(a): what the bank named in each
# ### b858 component 5, THE AUTHOR'S ANSWER to the one question of (17)(a) (2026-12-26T17:10:51Z, data/b858_author_answers.txt :8, amendment
# ### row 2): "Option 1, and a fourth commit and tag in SIDE-grh-transfer for its one README line, on the same terms." Option 1: SIDE-kernel
# ### loses its host folder line and has the previous name replaced on its lines; SIDE-cosmo and SIDE-trivium have the previous name replaced.
FOUR = ('SIDE-kernel', 'SIDE-cosmo', 'SIDE-trivium', 'SIDE-grh-transfer')
ANSWER = {'SIDE-kernel': ('host_folder', 'previous_name'), 'SIDE-cosmo': ('previous_name',), 'SIDE-trivium': ('previous_name',),
          'SIDE-grh-transfer': ('previous_name',)}
CITED = {'SIDE-kernel': 'v1.12', 'SIDE-cosmo': 'v0.3.1', 'SIDE-trivium': 'v0.1.2', 'SIDE-grh-transfer': 'v0.5.1'}   # ### the tags the papers cite (data/b858_records.txt (4)(a))
TRIAL = 'The Third Identity Element of Arithmetic'
ENV = dict(os.environ, GIT_TERMINAL_PROMPT='0', GCM_INTERACTIVE='never')
OUT = []


def out(s=''):
    OUT.append(s)
    print(s)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def git(repo, *a, binary=False):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True, env=ENV, timeout=600)
    return r.returncode, (r.stdout if binary else r.stdout.decode('utf-8', 'replace'))


def utc():
    import datetime as DT
    return DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None).isoformat() + 'Z'


def rm_tree(p):
    p = os.path.abspath(p)
    roots = [os.path.abspath(WORK), os.path.abspath(OUTF)]
    if not any(p == r or p.startswith(r + os.sep) for r in roots):
        raise RuntimeError('a removal outside the work folder and the folders of (17)(d) refused')

    def onerr(f, q, _e):
        os.chmod(q, stat.S_IWRITE)
        f(q)
    if os.path.exists(p):
        shutil.rmtree(p, onerror=onerr)


# ---------------------------------------------------------------- the kinds of a file in a kernel's diff ((17)(a))
def kind_of(f):
    b = f.replace('\\', '/')
    if b.endswith('.lean'):
        return 'LEAN'
    if os.path.basename(b) == 'lean-toolchain':
        return 'TOOLCHAIN'
    if os.path.basename(b) in ('lake-manifest.json', 'lakefile.lean', 'lakefile.toml'):
        return 'MANIFEST'
    if b.startswith('.github/workflows/'):
        return 'WORKFLOW'
    return 'HELPER'


STOPS = ('LEAN', 'TOOLCHAIN', 'MANIFEST', 'WORKFLOW')


def bump(tag):
    m = re.match(r'^(v?)((?:\d+\.)*)(\d+)$', tag)
    if not m:
        raise ValueError('a tag not of numbered parts')
    return '%s%s%d' % (m.group(1), m.group(2), int(m.group(3)) + 1)


def prev_name(I):
    ids = REC.scan_ids(I)
    return ids[3] if len(ids) > 3 else None


def name_rx(name):
    return re.compile(r'(?<![\w\-])%s(?![\w\-])' % re.escape(name), re.I)


def tree_hits(repo, tag, I, acct):
    """{file: {kind: [lines]}} over the tree at `tag`, the kinds host_folder and previous_name, by the records tool's scan"""
    _r, ls = git(repo, 'ls-tree', '-r', '--name-only', tag)
    H = {}
    for f in [x for x in ls.split(NL) if x]:
        _r, b = git(repo, 'show', '%s:%s' % (tag, f), binary=True)
        if b'\0' in b[:8000]:
            continue
        K = REC.scan_text(b.decode('utf-8', 'replace'), I, acct)
        h = {k: K[k] for k in ('host_folder', 'previous_name') if K.get(k)}
        if h:
            H[f] = h
    return H


def part_trees(repo, kernel, tag, I, acct, remote=True):
    """(17)(a), read alone: the plan for one kernel. Returns a dict and prints lines with no string quoted."""
    want = WHAT.get(kernel, 'host_folder')
    wants = (want,) if isinstance(want, str) else tuple(want)   # ### b858 component 5: one kind, or the kinds the author's answer names
    H = tree_hits(repo, tag, I, acct)
    _r, tagc = git(repo, 'rev-parse', tag + '^{commit}')
    _r, mainc = git(repo, 'rev-parse', 'refs/heads/main')
    tagc, mainc = tagc.strip(), mainc.strip()
    past = mainc != tagc
    anc = subprocess.run(['git', '-C', repo, 'merge-base', '--is-ancestor', tagc, mainc], capture_output=True, env=ENV).returncode == 0
    new = bump(tag)
    _r, loc = git(repo, 'tag', '-l', new)
    at_remote = None
    if remote:
        _r, rem = git(repo, 'ls-remote', '--tags', 'origin', 'refs/tags/' + new)
        at_remote = bool(rem.strip())
    change = {f: sorted(set(x for w in wants for x in h.get(w, []))) for f, h in H.items() if any(h.get(w) for w in wants)}
    host = {f: list(h.get('host_folder', [])) for f, h in H.items() if 'host_folder' in wants and h.get('host_folder')}
    other = {f: {k: v for k, v in h.items() if k not in wants} for f, h in H.items() if any(k not in wants for k in h)}
    kinds = {f: kind_of(f) for f in change}
    stop = sorted(f for f, k in kinds.items() if k in STOPS)
    out('  %s at %s (%s) : the change takes %s ; lines of that kind %d in %d file(s): %s' % (
        kernel, tag, tagc[:8], ' AND '.join(w.replace('_', ' ').upper() for w in wants), sum(len(v) for v in change.values()), len(change),
        '; '.join('%s :%s [%s]' % (f, ','.join(str(x) for x in v), kinds[f]) for f, v in sorted(change.items())) or 'NONE'))
    out('    beside them, of the other kind (not this kernel`s change by (17)(a)): %s' % (
        '; '.join('%s %s :%s' % (f, k.replace('_', ' '), ','.join(str(x) for x in v)) for f, h in sorted(other.items()) for k, v in sorted(h.items())) or 'NONE'))
    out('    main %s the tag (main %s%s) ; the new tag %s : locally %s ; at the remote %s ; a file that stops the kernel in the change: %s' % (
        'STANDS PAST' if past else 'EQUALS', mainc[:8], (', the tag its ancestor' if anc else ', THE TAG NOT ITS ANCESTOR') if past else '',
        new, 'STANDS' if loc.strip() else 'ABSENT', 'NOT READ' if at_remote is None else ('STANDS' if at_remote else 'ABSENT'),
        ', '.join('%s [%s]' % (f, kinds[f]) for f in stop) or 'NONE'))
    return dict(kernel=kernel, tag=tag, tag_commit=tagc, main=mainc, main_past=past, new_tag=new, new_local=bool(loc.strip()),
                new_remote=at_remote, want=want, host=host, change={f: v for f, v in change.items()}, kinds=kinds, stop=stop,
                other={f: {k: v for k, v in h.items()} for f, h in other.items()})


def apply_change(repo, plan, I, acct, undo_on_stop=True):
    """(17)(a), ON THE ANSWER TO CUT: the working tree's change, no other byte; returns (diff rows [(file, added, removed)], stopped)"""
    want, prev = plan['want'], prev_name(I)
    rx = name_rx(prev) if prev else None
    for f, lines in sorted(plan['change'].items()):
        p = os.path.join(repo, f)
        b = open(p, 'rb').read()
        crlf = b'\r\n' in b
        t = b.decode('utf-8')
        L = t.split('\r\n' if crlf else '\n')
        gone = plan.get('host', {}).get(f, lines if want == 'host_folder' else [])   # ### b858 component 5: a host folder line removed, a previous name replaced
        for k in sorted(lines, reverse=True):
            if k in gone:
                del L[k - 1]
            else:
                L[k - 1] = rx.sub(acct, L[k - 1])
        nb = ('\r\n' if crlf else '\n').join(L).encode('utf-8')
        with open(p, 'wb') as fh:
            fh.write(nb)
    _r, st = git(repo, 'diff', '--numstat', plan['tag_commit'])
    rows = []
    for l in [x for x in st.split(NL) if x.strip()]:
        a, r_, f = l.split('\t', 2)
        rows.append((f, int(a), int(r_)))
    stop = sorted(f for f, _a, _r in rows if kind_of(f) in STOPS)
    if stop and undo_on_stop:
        for f, _a, _r in rows:
            git(repo, 'checkout', plan['tag_commit'], '--', f)
    return rows, stop


# ---------------------------------------------------------------- (17)(c): the page a paper's Markdown makes, and its printable copy
ESC = re.compile(r'\\([\\`*_{}\[\]()#+\-.!|~<>])')   # ### b858 step zero mend: Markdown's backslash escapes, read as their character outside code


def inline(s):
    # ### b858 step zero mend (the dry trial of 08:57:16Z, read by the seat at its pictures): an escaped bar \| printed with its backslash;
    # ### each backslash escape outside a code span is held as a placeholder through the marks and set as its character after them
    parts = re.split(r'(`[^`]+`)', s)
    s = ''.join(p if p.startswith('`') else ESC.sub(lambda m: '\x00%d\x00' % ord(m.group(1)), p) for p in parts)
    s = HTML.escape(s, quote=False)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<![\w*])\*(?!\s)([^*\n]+?)(?<!\s)\*(?![\w*])', r'<em>\1</em>', s)
    s = re.sub(r'!\[([^\]]*)\]\(([^)]+)\)', r'[figure: \1]', s)
    s = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'\1', s)
    s = re.sub('\x00(\\d+)\x00', lambda m: HTML.escape(chr(int(m.group(1))), quote=False), s)
    return s


def is_sep(l):
    return bool(re.match(r'^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$', l))


def cells(l):
    s = l.strip()
    if s.startswith('|'):
        s = s[1:]
    if s.endswith('|') and not s.endswith('\\|'):
        s = s[:-1]
    return [c.strip() for c in re.split(r'(?<!\\)\|', s)]


def md_html(text, title):
    L = text.replace('\r\n', '\n').split('\n')
    H, i, ntab = [], 0, 0
    while i < len(L):
        l = L[i]
        s = l.strip()
        if not s:
            i += 1
            continue
        if s.startswith('```'):
            j = i + 1
            while j < len(L) and not L[j].strip().startswith('```'):
                j += 1
            H.append('<pre>%s</pre>' % HTML.escape(NL.join(L[i + 1:j]), quote=False))
            i = j + 1
            continue
        m = re.match(r'^(#{1,6})\s+(.*)$', s)
        if m:
            n = len(m.group(1))
            H.append('<h%d>%s</h%d>' % (n, inline(m.group(2).strip('# ')), n))
            i += 1
            continue
        if re.match(r'^(-{3,}|\*{3,}|_{3,})$', s):
            H.append('<hr/>')
            i += 1
            continue
        if s.startswith('|') and i + 1 < len(L) and is_sep(L[i + 1]):
            head = cells(s)
            rows = []
            j = i + 2
            while j < len(L) and L[j].strip().startswith('|'):
                rows.append(cells(L[j]))
                j += 1
            ntab += 1
            H.append('<table><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (
                ''.join('<th>%s</th>' % inline(c) for c in head),
                ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % inline(c) for c in r) for r in rows)))
            i = j
            continue
        if s.startswith('>'):
            j = i
            q = []
            while j < len(L) and L[j].strip().startswith('>'):
                q.append(L[j].strip()[1:].strip())
                j += 1
            H.append('<blockquote><p>%s</p></blockquote>' % '<br/>'.join(inline(x) for x in q))
            i = j
            continue
        if re.match(r'^([-*+]|\d+[.)])\s+', s):
            ordered = bool(re.match(r'^\d+[.)]\s+', s))
            items = []
            j = i
            while j < len(L) and L[j].strip():
                t2 = L[j].strip()
                m2 = re.match(r'^([-*+]|\d+[.)])\s+(.*)$', t2)
                if m2:
                    items.append(m2.group(2))
                elif items:
                    items[-1] += ' ' + t2
                j += 1
            tag = 'ol' if ordered else 'ul'
            H.append('<%s>%s</%s>' % (tag, ''.join('<li>%s</li>' % inline(x) for x in items), tag))
            i = j
            continue
        j = i
        para = []
        while j < len(L) and L[j].strip() and not L[j].strip().startswith(('#', '|', '>', '```')) and not re.match(r'^([-*+]|\d+[.)])\s+', L[j].strip()):
            para.append(L[j].strip())
            j += 1
        if not para:
            para, j = [s], i + 1
        H.append('<p>%s</p>' % inline(' '.join(para)))
        i = j
    css = ('@page{size:A4;margin:20mm 18mm}body{font-family:Cambria,"Cambria Math","Segoe UI Symbol","Segoe UI",serif;font-size:10.5pt;'
           'line-height:1.42;color:#000}h1{font-size:17pt}h2{font-size:13.5pt;margin-top:1.3em}h3{font-size:11.5pt}'
           'table{border-collapse:collapse;width:100%;margin:.8em 0;font-size:8.6pt;page-break-inside:auto}tr{page-break-inside:avoid}'
           'th,td{border:1px solid #777;padding:2px 4px;vertical-align:top;text-align:left;overflow-wrap:break-word;word-break:normal;hyphens:manual}'   # ### b858 step zero mend: anywhere broke words in a narrow column (the Glossary's terms), break-word keeps each word whole where it fits
           'code{font-family:Consolas,monospace;font-size:9pt;overflow-wrap:anywhere}pre{white-space:pre-wrap;font-size:8.6pt}'
           'blockquote{margin:.6em 1.5em;font-style:italic}')
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>%s</title><style>%s</style></head><body>%s</body></html>'
            % (HTML.escape(title), css, NL.join(H))), ntab


def md_tables(text):
    L = text.replace('\r\n', '\n').split('\n')
    return sum(1 for i in range(len(L) - 1) if L[i].strip().startswith('|') and is_sep(L[i + 1]))


def browser():
    for c in (r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', r'C:\Program Files\Microsoft\Edge\Application\msedge.exe'):
        if os.path.isfile(c):
            return c
    return None


def tool_line():
    b = browser()
    try:
        import pypdf
        pv = pypdf.__version__
    except Exception:
        pv = None
    ok = bool(b and pv)
    return ok, ('THE TOOL HELD: the system`s Chromium browser (Microsoft Edge) in its headless print mode, %s, fed a page this tool composes '
                'from the paper`s Markdown, the formulas the paper`s own Unicode set as text, the tables as tables ; pypdf %s to read the pages '
                'back ; no TeX, no pandoc and no Markdown library held' % ('FOUND' if b else 'NOT FOUND', pv or 'NOT HELD'))


def make_pdf(md_bytes, title, pdf_path, tag):
    """(pdf bytes, tables in the Markdown, tables in the page) or raises; the page and the browser's profile in the work folder"""
    os.makedirs(WORK, exist_ok=True)
    page, ntab = md_html(md_bytes.decode('utf-8'), title)
    hp = os.path.join(WORK, 'page_%s.html' % tag)
    with io.open(hp, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(page)
    prof = os.path.join(WORK, 'browser_profile')
    if os.path.exists(pdf_path):
        os.remove(pdf_path)
    r = subprocess.run([browser(), '--headless=new', '--disable-gpu', '--no-first-run', '--no-default-browser-check', '--disable-extensions',
                        '--disable-sync', '--user-data-dir=' + prof, '--no-pdf-header-footer', '--print-to-pdf=' + pdf_path,
                        'file:///' + hp.replace('\\', '/')], capture_output=True, timeout=300)
    if not os.path.isfile(pdf_path):
        raise RuntimeError('no copy made (the browser exit %d)' % r.returncode)
    return open(pdf_path, 'rb').read(), md_tables(md_bytes.decode('utf-8')), ntab


def pdf_text(b):
    import pypdf
    rd = pypdf.PdfReader(io.BytesIO(b))
    return len(rd.pages), [p.extract_text() or '' for p in rd.pages]


SOURCE_MARKS = (('a bold or italic mark left as source', re.compile(r'\*\*|(?<![\w*])\*[^\s*][^*\n]{0,80}\*(?![\w*])')),
                ('a code mark left as source', re.compile(r'`')),
                ('a TeX formula left as source', re.compile(r'\$[^$\n]{1,80}\$|\\(frac|sum|int|mathrm|mathbb|sigma|zeta|left|right|cdot)\b')),
                ('a heading mark left as source', re.compile(r'(?m)^\s*#{1,6}\s')),
                ('a Markdown escape left as source', re.compile(r'\\[|*_`#\[\]]')),   # ### b858 step zero mend
                ('a table drawn as running text', re.compile(r'(?m)^\s*\|.*\|.*\||\|\s*:?-{3,}')))


def read_copy(b, md_tabs, page_tabs):
    """(clean, pages, [(page, kind)]): each page read for a formula left as source and a table drawn as running text"""
    n, P = pdf_text(b)
    bad = []
    for k, t in enumerate(P, 1):
        for what, rx in SOURCE_MARKS:
            if rx.search(t):
                bad.append((k, what))
    if md_tabs != page_tabs:
        bad.append((0, 'tables in the Markdown %d, set as tables %d' % (md_tabs, page_tabs)))
    return not bad, n, bad


# ---------------------------------------------------------------- (17)(d): the page texts the delivery brings
def page_texts():
    b = open(PAGE_TEXTS, 'rb').read()
    if not sha(b).startswith(PAGE_TEXTS_SHA):
        raise RuntimeError('the page texts bank not at its digest')
    L = b.decode('utf-8').split(NL)
    i1 = [k for k, l in enumerate(L) if l.startswith('#### ---- THE LANDING PAGE THE AUTHOR PASSED')]
    i2 = [k for k, l in enumerate(L) if l.startswith('#### ---- THE SHORT DESCRIPTIONS OF THE TWENTY PAPERS')]
    if len(i1) != 1 or len(i2) != 1:
        raise RuntimeError('the page texts bank not in its two parts')
    landing = NL.join(L[i1[0] + 1:i2[0]]).strip(NL) + NL
    desc, kern = {}, {}
    for l in L[i2[0] + 1:]:
        m = re.match(r'^\*\*(SIDE-[\w\-]+)\*\* \((v[\d.]+)\)\. ', l)
        if m:
            kern[m.group(1)] = (m.group(2), l)
            continue
        m = re.match(r'^\*\*(.+?)\*\*', l)
        if m:
            desc[m.group(1).rstrip('.').strip()] = l
    return landing, desc, kern


def norm(t):
    return re.sub(r'[\s.?:]+$', '', re.sub(r'\s+', ' ', t)).strip().lower()


def find_desc(title, desc):
    """the short description of the paper by its title: equal, or the one a title opens with; else the one whose opening up to its first
    question mark, colon or full stop is the title's (a subtitle worded otherwise in the description, read and printed)"""
    nt = norm(title)
    hits = [v for k, v in desc.items() if norm(k) == nt or nt.startswith(norm(k)) or norm(k).startswith(nt)]
    if len(hits) == 1:
        return hits[0]
    head = lambda s: re.split(r'[?:.]', s, 1)[0]
    hits = [v for k, v in desc.items() if head(norm(k)) == head(nt)]
    return hits[0] if len(hits) == 1 else None


def summary_lines(text, span, I):
    if not span:
        return None
    L = text.split(NL)[span[0] - 1:span[1]]
    keep = [l for l in L if not any(x and x.lower() in l.lower() for x in I[:3])]
    while keep and not keep[0].strip():
        keep.pop(0)
    while keep and not keep[-1].strip():
        keep.pop()
    return NL.join(keep) if keep else None


def page_text(rec, I):
    """the record's page text: title, version, description, kind, language, licence where the bank holds one, relations in words"""
    L = ['TITLE: %s' % rec['title'], 'VERSION: %s' % rec['version'], 'KIND: %s' % rec['kind'], 'LANGUAGE: English',
         'LICENCE: %s' % (rec['licence'] or 'NOT IN THE BANK: the author`s to set'),
         'CREATORS AND OTHER FIELDS FOR PEOPLE: left for the author`s hand; this text names no person, identifier or address.', '',
         'DESCRIPTION:', rec['description'].rstrip(NL), '', 'RELATIONS, in words, by data/b858_relations.txt, no identifier of a record not yet made:']
    L += ['  - %s' % r for r in rec['relations']] or ['  - NONE IN THE BANK']
    return NL.join(L) + NL


# ---------------------------------------------------------------- the string scan over a folder
def scan_bytes(name, b, I, acct):
    """[(file, line, kind)] for a file's bytes: text by the records tool's scan; a zip member by member; a PDF by its pages' text"""
    R = []

    def text_hits(label, t):
        K = REC.hits_of(REC.scan_text(t, I, acct))
        for k, v in K.items():
            for ln in v:
                R.append((label, ln, k))
    if name.lower().endswith('.zip'):
        with zipfile.ZipFile(io.BytesIO(b)) as z:
            for m in z.infolist():
                if m.is_dir():
                    continue
                mb = z.read(m)
                if b'\0' in mb[:8000]:
                    continue
                text_hits('%s:%s' % (name, m.filename), mb.decode('utf-8', 'replace'))
    elif name.lower().endswith('.pdf'):
        _n, P = pdf_text(b)
        text_hits(name + ' (as text)', NL.join(P))
    else:
        text_hits(name, b.decode('utf-8', 'replace'))
    return R


def guard(t, I, acct):
    REC.guard(t, I, acct)
    if re.search(r'(?i)[a-z]:[\\/](users|my' + '-down' + 'loads)|appdata|/c/users/', t):   # ### the folder's name in parts, so that the source carries no host form
        sys.exit('### THE BANK CARRIES A PATH: NOTHING WRITTEN')


# ---------------------------------------------------------------- the planted folder ((17): run dry over a planted folder)
PI = ['Planted Person', '0000-0001-2345-6789', 'planted@example.org', 'oldplanted']
PACCT = 'acctplanted'
PMD = ('# A Planted Paper\n\nby Planted Person (0000-0001-2345-6789)\n\nThe opening: ζ(s) = ∑ n⁻ˢ for σ > 1, and λ_n ≥ 0 for every n ≥ 0.\n\n'
       '## 1. A table\n\n| Row | Statement | Status |\n|---|---|---|\n| P1 | `Planted.thm` : ∀ σ ∈ ℝ, σ² ≥ 0 | **compiled** |\n'
       '| P2 | the bound ξ(½ + it) ∈ ℝ | *classical* |\n| P3 | for \\|n\\| > 3 the bars escaped | stated |\n\n'
       '| Term | Meaning |\n|---|---|\n| Consecutive pair | two consecutive positive integers with no prime factor beyond 3, a long cell that would press its neighbour narrow if the words of the first could break anywhere at all in the page |\n\n## 2. A list\n\n- one item with ∏_p (1 − p⁻ˢ)⁻¹\n- two\n\n> a quote\n')


def planted_kernel(where, name, files, tag='v0.1.0'):
    rm_tree(where)
    os.makedirs(where)
    for f, t in files.items():
        p = os.path.join(where, f)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with io.open(p, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(t)
    for a in (['init', '--quiet', '-b', 'main'], ['add', '-A'], ['-c', 'user.name=planted', '-c', 'user.email=planted@example.invalid',
              'commit', '--quiet', '-m', 'planted'], ['-c', 'user.name=planted', '-c', 'user.email=planted@example.invalid', 'tag', '-a', tag, '-m', 'planted']):
        r = subprocess.run(['git', '-C', where] + a, capture_output=True, env=ENV)
        if r.returncode:
            raise RuntimeError('the planted kernel not made')
    return where


def part_dry():
    """each part over the planted folder; (all as wanted, lines)"""
    rows = []
    os.makedirs(WORK, exist_ok=True)
    prev_sys = list(WHAT.items())
    try:
        # (a) a kernel whose change is a helper file alone: the ignore line removed, nothing else
        k1 = planted_kernel(os.path.join(WORK, 'planted_k1'), 'K1', {
            '.gitignore': '.lake/\n/c/Users/Someone/x\nbuild/\n', 'README.md': '# K1\n\nclean\n', 'LICENSE': 'MIT License\n',
            'K1/Basic.lean': 'theorem t : True := trivial\n'})
        WHAT['K1'] = 'host_folder'
        p1 = part_trees(k1, 'K1', 'v0.1.0', PI, PACCT, remote=False)
        d1, s1 = apply_change(k1, p1, PI, PACCT)
        _r, gi = git(k1, 'show', ':.gitignore')
        now = io.open(os.path.join(k1, '.gitignore'), encoding='utf-8').read()
        ok1 = (p1['change'] == {'.gitignore': [2]} and p1['new_tag'] == 'v0.1.1' and not p1['stop'] and d1 == [('.gitignore', 0, 1)]
               and not s1 and now == '.lake/\nbuild/\n')
        rows.append((ok1, '(17)(a) a planted kernel, its ignore file`s line naming a host folder: the line read by number, the new tag v0.1.1, '
                          'the change one line removed in one helper file and no other byte'))
        # (b) a kernel whose previous name stands in a helper file and in a Lean file: the Lean file stops it, the change undone
        k2 = planted_kernel(os.path.join(WORK, 'planted_k2'), 'K2', {
            'AGENTS.md': '# helper\nsee github.com/oldplanted/K2\nclean\n', 'K2/Basic.lean': '-- oldplanted wrote this\ntheorem t : True := trivial\n'})
        WHAT['K2'] = 'previous_name'
        p2 = part_trees(k2, 'K2', 'v0.1.0', PI, PACCT, remote=False)
        d2, s2 = apply_change(k2, p2, PI, PACCT)
        _r, st2 = git(k2, 'status', '--porcelain')
        ok2 = (set(p2['change']) == {'AGENTS.md', 'K2/Basic.lean'} and p2['stop'] == ['K2/Basic.lean'] and s2 == ['K2/Basic.lean'] and not st2.strip())
        rows.append((ok2, '(17)(a) a planted kernel whose previous name stands in a helper file and in a Lean file: the Lean file stops it, '
                          'the change undone, the working tree clean'))
        # (c) the previous name replaced in a helper file alone: the line changed, the account's name in its place
        k3 = planted_kernel(os.path.join(WORK, 'planted_k3'), 'K3', {'AGENTS.md': '# helper\nsee github.com/oldplanted/K3 and OLDPLANTED\nclean\n',
                                                                     'K3/Basic.lean': 'theorem t : True := trivial\n'})
        WHAT['K3'] = 'previous_name'
        p3 = part_trees(k3, 'K3', 'v0.1.0', PI, PACCT, remote=False)
        d3, s3 = apply_change(k3, p3, PI, PACCT)
        t3 = io.open(os.path.join(k3, 'AGENTS.md'), encoding='utf-8').read()
        ok3 = (d3 == [('AGENTS.md', 1, 1)] and not s3 and t3 == '# helper\nsee github.com/acctplanted/K3 and acctplanted\nclean\n')
        rows.append((ok3, '(17)(a) a planted helper file with the previous name twice on one line: the line replaced, the account`s name in '
                          'its place, one line in and one out'))
        # (c2) b858 component 5, the author's answer: a kernel whose change takes both kinds -- its host folder line removed and its previous
        # name replaced, in helper files alone, the Lean file untouched
        k4 = planted_kernel(os.path.join(WORK, 'planted_k4'), 'K4', {
            '.gitignore': '.lake/\n/c/Users/Someone/x\nbuild/\n', 'LICENSE': 'MIT License\n\nCopyright (c) 2025 oldplanted\n',
            'README.md': '# K4\n\nsee github.com/oldplanted/K4\n', 'K4/Basic.lean': 'theorem t : True := trivial\n'})
        WHAT['K4'] = ('host_folder', 'previous_name')
        p4 = part_trees(k4, 'K4', 'v0.1.0', PI, PACCT, remote=False)
        d4, s4 = apply_change(k4, p4, PI, PACCT)
        t4 = [io.open(os.path.join(k4, f), encoding='utf-8').read() for f in ('.gitignore', 'LICENSE', 'README.md')]
        ok3b = (p4['change'] == {'.gitignore': [2], 'LICENSE': [3], 'README.md': [3]} and p4['host'] == {'.gitignore': [2]} and not s4
                and sorted(d4) == [('.gitignore', 0, 1), ('LICENSE', 1, 1), ('README.md', 1, 1)]
                and t4 == ['.lake/\nbuild/\n', 'MIT License\n\nCopyright (c) 2025 acctplanted\n', '# K4\n\nsee github.com/acctplanted/K4\n'])
        rows.append((ok3b, '(17)(a) by the author`s answer, a planted kernel whose change takes both kinds: the ignore line removed, the previous '
                           'name replaced in the licence and the README, the Lean file untouched, no other byte'))
        # (d) the tag raised by one, in its forms
        ok4 = bump('v1.12') == 'v1.13' and bump('v0.3.1') == 'v0.3.2' and bump('v0.1.2') == 'v0.1.3' and bump('v0.63') == 'v0.64'
        rows.append((ok4, '(17)(a) the cited tag`s last part raised by one: v1.12 to v1.13, v0.3.1 to v0.3.2, v0.1.2 to v0.1.3'))
        # (e) the printable copy of a planted paper read clean; a copy of the raw source read not clean
        tl_ok, _t = tool_line()
        if tl_ok:
            pdf = os.path.join(WORK, 'planted.pdf')
            b, mt, pt = make_pdf(PMD.encode('utf-8'), 'A Planted Paper', pdf, 'planted')
            c, n, bad = read_copy(b, mt, pt)
            raw = ('```\n' + PMD + '```\n').encode('utf-8')
            b2, mt2, pt2 = make_pdf(raw, 'raw', os.path.join(WORK, 'planted_raw.pdf'), 'planted_raw')
            c2, _n2, bad2 = read_copy(b2, mt2, pt2)
            # ### b858 step zero mend: two tables planted; the escaped bars read as bars in the copy, and the raw print reads the escape left
            # ### as source; the long word of the narrow column read whole in the copy's text (no break inside "Consecutive")
            ptx = NL.join(pdf_text(b)[1])
            ok5 = (c and n >= 1 and mt == pt == 2 and not c2 and any('table' in w for _k, w in bad2) and any('escape' in w for _k, w in bad2)
                   and '|n| > 3' in ptx and '\\|' not in ptx and 'Consecutive' in ptx)
            rows.append((ok5, '(17)(c) a planted paper with a table, formulas and marks: its copy made, %d page(s), read clean ; the same text '
                              'printed raw read NOT CLEAN (%d reading(s), a table drawn as running text among them)' % (n, len(bad2))))
        else:
            rows.append((False, '(17)(c) the tool for a printable copy not held'))
        # (f) a planted record folder: the page text with no person named, the scan reading a planted hit by its file and line
        rec = dict(title='A Planted Paper', version='v1.0', kind='publication', licence=None,
                   description='**A Planted Paper.** A planted description.\n\nThe opening line.', relations=['cites the kernel K1 at v0.1.1'])
        pt_ = page_text(rec, PI)
        hits_clean = scan_bytes('PAGE.txt', pt_.encode('utf-8'), PI, PACCT)
        hits_plant = scan_bytes('PAGE.txt', (pt_ + 'write to planted@example.org\n').encode('utf-8'), PI, PACCT)
        z = io.BytesIO()
        with zipfile.ZipFile(z, 'w') as zz:
            zz.writestr('K2-v0.1.0/AGENTS.md', 'see github.com/oldplanted/K2\nand github.com/%s/K2\n' % PACCT)
        hz = scan_bytes('K2-v0.1.0.zip', z.getvalue(), PI, PACCT)
        nl = pt_.count(NL)
        # ### b858 step zero mend: the first dry (08:54:00Z) wanted the kind `account` at a line that plants the previous name, which the scan
        # ### reads, rightly, as previous_name; the member now plants each, the previous name at :1 and the account at :2, each wanted by its kind
        ok6 = (not hits_clean and hits_plant == [('PAGE.txt', nl + 1, 'address')] and ('K2-v0.1.0.zip:K2-v0.1.0/AGENTS.md', 1, 'previous_name') in hz
               and ('K2-v0.1.0.zip:K2-v0.1.0/AGENTS.md', 2, 'account') in hz)
        rows.append((ok6, '(17)(d) a planted page text read clean, the same with a planted address read at its line, a planted archive read '
                          'member by member at its line; no string printed'))
        # (g) the page texts of the delivery read in their two parts
        landing, desc, kern = page_texts()
        ok7 = (landing.startswith('## A Place to Stand') and len(desc) == 20 and sorted(kern) == ['SIDE-explicit-formula', 'SIDE-kernel', 'SIDE-li-map', 'SIDE-lv-conservation']
               and find_desc('The Third Identity Element of Arithmetic', desc) is not None)
        rows.append((ok7, '(17)(d) the page texts at their digest: the landing page, %d short descriptions and %d kernel paragraphs, a paper`s '
                          'found by its title' % (len(desc), len(kern))))
    finally:
        for k in ('K1', 'K2', 'K3', 'K4'):
            WHAT.pop(k, None)
        assert list(WHAT.items()) == prev_sys
        for p in ('planted_k1', 'planted_k2', 'planted_k3', 'planted_k4'):
            rm_tree(os.path.join(WORK, p))
    return rows


def main(argv):
    if not argv:
        sys.exit(__doc__)
    part, write_it = argv[0], argv[-1] == 'write'
    out('b858 -- (R468)(17): THE DEPOSIT MADE READY, THE PART `%s` (tools/b858_deposit.py, %s)%s' % (part, utc(), '' if write_it else ' -- DRY'))
    if part == 'dry':
        rows = part_dry()
        for ok, what in rows:
            out('  %s -- %s' % (what, 'AS WANTED' if ok else 'NOT AS WANTED'))
        out('### ### **THE DRY RUN OVER A PLANTED FOLDER: %d OF %d AS WANTED ; NOTHING OF THE RELAY, THE PAPERS, THE GATE OR A KERNEL READ OR WRITTEN.**' % (sum(r[0] for r in rows), len(rows)))
        return 0 if all(r[0] for r in rows) else 1
    if part == 'tool':
        ok, line = tool_line()
        out('  ' + line)
        out('### ### **THE TOOL FOR A PRINTABLE COPY: %s.**' % ('HELD' if ok else 'NOT HELD'))
        return 0 if ok else 1
    if part == 'trial':
        # ### (17)(c): the copy of The Third Identity Element, its edition the one inside the papers` repository at its highest version,
        # ### written to the work folder alone and read; its pages are read by the seat as images besides, by the Read tool
        import glob
        fs = sorted(glob.glob(os.path.join(WL.PP, 'day1', 'Third_Identity_Element_v*.md')),
                    key=lambda p: [int(x) for x in re.findall(r'\d+', os.path.basename(p))])
        src = fs[-1]
        b = open(src, 'rb').read()
        pdf = os.path.join(WORK, 'trial_third_identity_element.pdf')
        pb, mt, pt = make_pdf(b, TRIAL, pdf, 'trial')
        c, n, bad = read_copy(pb, mt, pt)
        out('  the trial: %s, its source %d bytes sha256 %s ; the copy %d pages, %d bytes sha256 %s ; tables in the Markdown %d, set as tables %d'
            % (os.path.basename(src), len(b), sha(b)[:16], n, len(pb), sha(pb)[:16], mt, pt))
        for k, what in bad:
            out('    page %d: %s' % (k, what))
        out('### ### **THE TRIAL OF (17)(c): %s ; PAGES %d ; READINGS NOT CLEAN %d ; THE COPY IN THE WORK FOLDER ALONE.**' % (
            'READS CLEAN BY THE TOOL`S READING' if c else 'DOES NOT READ CLEAN', n, len(bad)))
        return 0 if c else 1
    if part in ('trees', 'apply'):
        # ### b858 component 5, on the author's answer (ANSWER): the plan read at the cited tag; `apply ... write` makes the change in the
        # ### kernel's working tree, on the act's push-b858-* branch checked out at the cited tag's commit with the tree clean, and nothing else
        if len(argv) < 2 or argv[1] not in FOUR:
            sys.exit('### NAME ONE OF THE FOUR: %s' % ', '.join(FOUR))
        k = argv[1]
        I = REC.PL.idents()
        acct = REC.Z.RU.account()
        if not I or not acct:
            sys.exit('### THE IDENTIFIERS NOT READ: NOTHING DONE')
        WHAT[k] = ANSWER[k]
        repo = 'D:/' + k
        plan = part_trees(repo, k, CITED[k], I, acct, remote=(part == 'trees'))
        if part == 'trees' or not write_it:
            return 0
        _r, hb = git(repo, 'symbolic-ref', '--short', '-q', 'HEAD')
        _r, hc = git(repo, 'rev-parse', 'HEAD')
        _r, st = git(repo, 'status', '--porcelain', '--untracked-files=no')
        if not hb.strip().startswith('push-%s-' % ACT) or hc.strip() != plan['tag_commit'] or st.strip() or plan['stop'] or plan['new_local']:
            sys.exit('### NOT APPLIED: HEAD %s at %s (the tag %s), tracked changes %d, a stopping file %s, the new tag locally %s -- the change is made '
                     'on the act`s push-%s-* branch at the cited tag`s commit with the tree clean' % (
                         hb.strip() or 'detached', hc.strip()[:8], plan['tag_commit'][:8], len([x for x in st.split(NL) if x.strip()]),
                         plan['stop'] or 'none', plan['new_local'], ACT))
        rows, stop = apply_change(repo, plan, I, acct)
        for f, a, r_ in rows:
            out('    the diff against %s: %s +%d -%d [%s]' % (CITED[k], f, a, r_, kind_of(f)))
        after = tree_hits_worktree(repo, I, acct)
        out('    the scan of the working tree after the change: %s' % ('; '.join('%s %s :%s' % (f, kk.replace('_', ' '), ','.join(str(x) for x in v))
                                                                          for f, h in sorted(after.items()) for kk, v in sorted(h.items())) or 'NO LINE OF EITHER KIND'))
        ok = not stop and sorted(f for f, _a, _r in rows) == sorted(plan['change']) and not after
        out('### ### **(17)(a) %s: %s ; FILES %d ; LINES IN %d, OUT %d ; A STOPPING FILE %s ; THE TREE AFTER %s.**' % (
            k, 'APPLIED' if ok else 'NOT AS WANTED', len(rows), sum(a for _f, a, _r in rows), sum(r_ for _f, _a, r_ in rows),
            ', '.join(stop) or 'NONE', 'CLEAN OF BOTH KINDS' if not after else 'WITH A LINE OF A KIND'))
        return 0 if ok else 1
    if part == 'descs':   # ### b858 (R468)(17)(a): the fourteen descriptions in the page texts, word for word from the delivery's file; dry plants first
        I = REC.PL.idents()
        acct = REC.Z.RU.account()
        if not I or not acct:
            sys.exit('### THE IDENTIFIERS NOT READ: NOTHING DONE')
        return part_descs(I, acct, write_it)
    if part in ('names', 'pages'):   # ### b857's (17)(a), (b), (c): NOT RUN at b858
        I = REC.PL.idents()
        acct = REC.Z.RU.account()
        if not I or not acct:
            sys.exit('### THE IDENTIFIERS NOT READ: NOTHING DONE')
        return (part_names if part == 'names' else part_pages)(I, acct, write_it)
    if part in ('licences', 'copies', 'folders', 'check', 'complete', 'check856'):
        I = REC.PL.idents()
        acct = REC.Z.RU.account()
        if not I or not acct:
            sys.exit('### THE IDENTIFIERS NOT READ: NOTHING DONE')
        if part == 'check856':   # ### b858 (17)(d): the check of b857's (17)(d) run again over the folders in their lasting place
            global OUTF, FOLDB
            OUTF, FOLDB = KEEP(), FOLDB856
            return part_check(I, acct, write_it)
        return {'licences': part_licences, 'copies': part_copies, 'folders': part_folders, 'check': part_check, 'complete': part_complete}[part](I, acct, write_it)
    sys.exit('### the part `%s` is not a part of this tool' % part)


# ---------------------------------------------------------------- b858 component 5A: (17)(a) banked, (17)(b), (17)(c), (17)(d)
DEPOSIT_TAG = {'SIDE-kernel': 'v1.13'}   # ### (17)(a) on the author's answer: SIDE-kernel cut at v1.13 (053fba4a); the other three at their cited tags
NOCHANGE = ('SIDE-cosmo', 'SIDE-trivium', 'SIDE-grh-transfer')
COPIES_JSON = os.path.join(WORK, 'copies.json')
KROWS = os.path.join(D, 'b857_records_kernels.json')   # ### b858 step zero set: the records banks are b857's; this act makes none ((R468)(2)(hb))
PROWS = os.path.join(D, 'b857_records_papers.json')
MROW = os.path.join(D, 'b857_records_monograph.json')
RELJ = os.path.join(D, 'b857_relations.json')
MLIST = os.path.join(D, 'b857_monograph_files_list.txt')
# ### b858 component 5A, THE COPIES READ BY HAND (19:55Z run, each reading printed at the seat with its digits masked): the tool's reading
# ### `a table drawn as running text` (a line of three bars) fired in five copies at a formula's absolute values (|w|, |q|_p, |Λ₀(s)|, |Γ(σ + iγ)|),
# ### each paper's tables set as tables, the counts equal; read so, each copy stands. The reading `a TeX formula left as source` in A Place to
# ### Stand (pages 8 to 95) and The Instructions (page 2) is true: the paper's Markdown holds TeX, which the tool does not set; no copy goes to
# ### their folders, by the author's word ("if your tool sets the formulas cleanly"), and the bank says so with its cause.
HANDREAD = {'THE_RESIDUE_OF_RH_v2_28.md': 15, 'Spectral_Inertness_v3_15.md': 4, 'Silence_of_Foundations_v3_18.md': 7,
            'INVARIANCE_BARRIERS_v2_25.md': 2, 'THE_CONTROL_AT_DISCRIMINANT_MINUS_23_v1_30.md': 13}


def copy_stands(f, c):
    """(stands, the words): a clean copy, or one whose only reading is the bars of a formula at the page read by hand"""
    if not c:
        return False, 'NOT MADE WITH ITS CAUSE: no copy in the work folder'
    if c['clean']:
        return True, 'read clean by the tool'
    if f in HANDREAD and all(w == 'a table drawn as running text' and k == HANDREAD[f] for k, w in c['bad']):
        return True, 'the tool`s reading at page %d is a formula`s absolute values, read by hand; its tables set as tables, %d of %d' % (HANDREAD[f], c['tables'], c['tables'])
    tex = sorted(set(k for k, w in c['bad'] if 'TeX' in w))
    return False, 'NOT MADE WITH ITS CAUSE: the paper`s Markdown holds TeX formulas, which the tool does not set, left as source at %d page(s); by the author`s word no copy' % len(tex)


def jl(p):
    return json.load(io.open(p, encoding='utf-8'))


def write_bank(path, lines, I, acct, append=False):
    t = NL.join(lines) + NL
    guard(t, I, acct)
    if append:
        old = open(path, 'rb').read().decode('utf-8')
        t = old + ('' if old.endswith(NL) else NL) + NL + t
    with io.open(path, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(t)
    out('### written: %s, %d bytes, sha256 %s' % (os.path.relpath(path, RELAY).replace('\\', '/'), len(t.encode('utf-8')), sha(t.encode('utf-8'))[:16]))


def top_files(repo, tag):
    _r, ls = git(repo, 'ls-tree', '--name-only', tag)
    F = {}
    for f in [x for x in ls.split(NL) if x]:
        rc, b = git(repo, 'show', '%s:%s' % (tag, f), binary=True)
        if rc == 0:
            F[f] = b
    return F


def hits_line(H):
    return '; '.join('%s %s :%s' % (f, k.replace('_', ' '), ','.join(str(x) for x in v)) for f, h in sorted(H.items()) for k, v in sorted(h.items())) or 'NO LINE OF EITHER KIND'


def part_licences(I, acct, write_it):
    """(17)(a) banked and (17)(b): data/b858_kernel_trees.txt"""
    L = ['b858 -- (R468)(17)(a) AND (b): THE KERNELS` TREES AND THE LICENCE FILES (tools/b858_deposit.py licences, %s)' % utc(), '',
         '### no line of a tree is quoted; a file by its name and its lines by number; no folder and no path; no module built and no print made at a new tag ((17)(a)).', '']
    L.append('## (17)(a) THE FOUR KERNELS OF THE AUTHOR`S ANSWER (data/b858_author_answers.txt :8): "Option 1, and a fourth commit and tag in SIDE-grh-transfer for its one README line, on the same terms."')
    pn = prev_name(I)
    same = bool(pn) and pn.lower() == acct.lower()
    L.append('  THE KIND `previous name` AS THE SCAN READS IT: the slot the records tool`s scan_ids takes for it is the account`s own present name: %s '
             '(the identifiers` fourth entry is the author`s name in another case and is skipped, the next entry being the account). Each line of that kind '
             'in the four trees is therefore a line of the account`s present name, which the author`s ruling of 25 December keeps ("names and account lines stay"); '
             'to replace it by the account`s present name changes no byte (the apply of SIDE-kernel read so, component 5). A defect of the seat`s, entered in the defects bank.' % (
                 'TRUE' if same else 'FALSE'))
    sk = 'D:/SIDE-kernel'
    for k in FOUR:
        repo, tag = 'D:/' + k, CITED[k]
        H0 = tree_hits(repo, tag, I, acct)
        _r, tc = git(repo, 'rev-parse', tag + '^{commit}')
        L.append('')
        L.append('### %s at its cited tag %s (%s)' % (k, tag, tc.strip()[:8]))
        L.append('  the scan of the tree at %s, the kinds host folder and previous name: %s' % (tag, hits_line(H0)))
        if k in DEPOSIT_TAG:
            nt = DEPOSIT_TAG[k]
            _r, nc = git(repo, 'rev-parse', nt + '^{commit}')
            _r, ns = git(repo, 'diff', '--numstat', tag, nt)
            rows = [l.split('\t', 2) for l in ns.split(NL) if l.strip()]
            kinds = [kind_of(f) for _a, _b, f in rows]
            H1 = tree_hits(repo, nt, I, acct)
            _r, rem = git(repo, 'ls-remote', 'origin', 'refs/tags/%s^{}' % nt)
            rp = rem.split('\t')[0].strip() if rem.strip() else None
            _r, mn = git(repo, 'rev-parse', 'refs/heads/main')
            L.append('  THE COMMIT AND THE TAG: %s at %s, one commit on main, main now %s; the tag at the remote peels to %s: %s' % (
                nt, nc.strip()[:8], mn.strip()[:8], (rp or 'NOT READ')[:8], 'EQUAL' if rp == nc.strip() else 'NOT EQUAL'))
            L.append('  THE DIFF %s..%s by its files: %s' % (tag, nt, '; '.join('%s +%s -%s [%s]' % (f, a, b, kind_of(f)) for a, b, f in rows) or 'NONE'))
            L.append('  A LEAN FILE, A TOOLCHAIN FILE, A MANIFEST OR A WORKFLOW IN THE DIFF: %s ; no Lean file differs between the two tags, by the diff ; '
                     'the paper rows stay at %s, the tag they cite' % (', '.join(f for (_a, _b, f), kk in zip(rows, kinds) if kk in STOPS) or 'NONE', tag))
            L.append('  the scan of the tree at the new tag %s: %s' % (nt, hits_line(H1)))
            L.append('  THE HOST FOLDER LINE: at %s %d, at %s %d' % (tag, sum(len(h.get('host_folder', [])) for h in H0.values()), nt,
                                                                    sum(len(h.get('host_folder', [])) for h in H1.values())))
        else:
            L.append('  NO COMMIT AND NO TAG: no line of the kind host folder at %s ; the lines of the kind previous name are the account`s present name (above), '
                     'so the change of the answer is no byte ; the kernel stays at %s and deposits there ; CARRIED BY ONE LINE, with this cause' % (tag, tag))
    L.append('')
    KR = jl(KROWS)['rows']
    L.append('## (17)(b) THE LICENCE FILES, one row a kernel of (16) at the tag that deposits (the records bank`s reading at the tag, data/b858_records_kernels.json, '
             'and for a kernel that deposits at a new tag the tree there read again); no licence file is written at this act')
    nl = 0
    for r in KR:
        k, tag = r['kernel'], r.get('tag')
        dep = DEPOSIT_TAG.get(k, tag)
        if dep != tag:
            lic = REC.licence_of(top_files('D:/' + k, dep))
            note = ' (read at %s; at %s the bank read %s: %s)' % (dep, tag, REC.PL.mask(r.get('licence') or '', I), 'THE SAME' if lic == r.get('licence') else 'ANOTHER')
        else:
            lic, note = r.get('licence') or 'NOT READ', ''
        nl += lic.startswith('NO LICENCE FILE')
        L.append('  K%d. %s at %s: %s%s' % (r['n'], k, dep, REC.PL.mask(lic, I), note))
    L.append('')
    L.append('### ### **(17)(a): SIDE-kernel CUT AT v1.13, ITS DIFF ONE HELPER FILE, NO LEAN FILE ; SIDE-cosmo, SIDE-trivium AND SIDE-grh-transfer NO COMMIT AND NO TAG, '
             'NO BYTE TO CHANGE, CARRIED AT THEIR CITED TAGS ; (17)(b): KERNEL BLOCKS %d, WITH A LICENCE FILE %d, WITH NONE %d.**' % (len(KR), len(KR) - nl, nl))
    for l in L:
        print(l)
    if write_it:
        write_bank(KTREES, L, I, acct)
    return 0


def gated_bytes(fname):
    rc, b = REC.gitb(REC.CLONE, 'show', 'HEAD:' + fname)
    return b if rc == 0 else None


def part_copies(I, acct, write_it):
    """(17)(c): the trial at the edition inside, then the twenty copies, each to the work folder alone; copies.json in the work folder"""
    ok, line = tool_line()
    out('  ' + line)
    if not ok:
        out('### ### **(17)(c): THE TOOL NOT HELD: NO COPY MADE.**')
        return 1
    _r, gh = REC.git(REC.CLONE, 'rev-parse', 'HEAD')
    out('  the gated repository`s HEAD %s' % gh.strip()[:8])
    PR = jl(PROWS)['rows']
    cd = os.path.join(WORK, 'copies')
    os.makedirs(cd, exist_ok=True)
    order = sorted(PR, key=lambda r: 0 if r['title'].startswith(TRIAL[:24]) else 1)
    res, made = {}, 0
    for i, r in enumerate(order):
        b = gated_bytes(r['file'])
        if b is None or sha(b) != r['sha256']:
            out('  %s: NOT MADE: its file inside not at the records bank`s digest' % r['title'])
            continue
        pdf = os.path.join(cd, r['file'][:-3] + '.pdf')
        try:
            pb, mt, pt = make_pdf(b, r['title'], pdf, 'c%02d' % r['n'])
            c, n, bad = read_copy(pb, mt, pt)
        except Exception as e:
            out('  %s: NOT MADE: %s' % (r['title'], str(e)[:100]))
            continue
        res[r['file']] = dict(pdf=os.path.basename(pdf), size=len(pb), sha256=sha(pb), pages=n, tables=mt, clean=c, bad=bad)
        made += c
        out('  %s%s: %d pages, %d bytes, sha256 %s ; tables %d of %d ; %s%s' % ('THE TRIAL, ' if i == 0 else '', r['title'], n, len(pb), sha(pb)[:16], pt, mt,
                                                                       'READS CLEAN' if c else 'NOT CLEAN', ''.join(' [page %d: %s]' % x for x in bad[:4])))
        if i == 0 and not c:
            out('### ### **(17)(c): THE TRIAL DOES NOT READ CLEAN: NO COPY MADE BEYOND IT.**')
            return 1
    if write_it:
        with io.open(COPIES_JSON, 'w', encoding='utf-8') as fh:
            json.dump(res, fh, indent=1)
    out('### ### **(17)(c): THE TRIAL %s ; COPIES MADE AND CLEAN %d OF %d ; IN THE WORK FOLDER ALONE.**' % (
        'READS CLEAN' if order and res.get(order[0]['file'], {}).get('clean') else 'NOT READ', made, len(PR)))
    return 0 if made == len(PR) else 1


def rels_for(name, R):
    return ['%s -- %s -- %s (%s)' % (x['a'], x['what'], x['b'], x['kind']) for x in R if x['a'] == name or x['b'] == name]


def put(folder, fname, b, M):
    with open(os.path.join(folder, fname), 'wb') as fh:
        fh.write(b)
    M.append((fname, len(b), sha(b)))


def part_folders(I, acct, write_it):
    """(17)(d): one folder a record in the scratch; the bank data/b858_deposit_folders.txt, no folder and no path"""
    if not write_it:
        out('### the folders part writes; run with `write`')
        return 1
    KR, PR, MR = jl(KROWS)['rows'], jl(PROWS)['rows'], jl(MROW)['row']
    R = jl(RELJ)['relations']
    CP = jl(COPIES_JSON) if os.path.isfile(COPIES_JSON) else {}
    landing, desc, kern = page_texts()
    rm_tree(OUTF)
    os.makedirs(OUTF)
    B = ['b858 -- (R468)(17)(d): ONE FOLDER A RECORD, MADE READY FOR THE AUTHOR`S HAND (tools/b858_deposit.py folders, %s)' % utc(), '',
         '### one block a record, in the order of opening of data/b858_relations.txt ((5)(b): the kernels, then the papers, then the monograph`s new version);',
         '### each file by its name, size and sha256; the page text by its size and sha256; no folder and no path; no record opened, nothing sent.', '']
    n, made, notm = 0, 0, []
    for r in KR:
        n += 1
        k, tag = r['kernel'], r.get('tag')
        dep = DEPOSIT_TAG.get(k, tag)
        name = 'record %02d, the kernel %s at %s' % (n, k, dep)
        fd = os.path.join(OUTF, '%02d_%s_%s' % (n, k, dep))
        os.makedirs(fd)
        M = []
        # ### b858 component 5A mend (the 19:59Z run): the records tool's make_archive removes by its own rm_tree, which takes its own work
        # ### folder alone; the clone is made there and removed by its tool
        os.makedirs(REC.WORK, exist_ok=True)
        try:
            a, head, files = REC.make_archive('https://github.com/%s/%s.git' % (acct, k), dep, k, os.path.join(REC.WORK, 'kclone'))
        except Exception as e:
            notm.append('%s: NOT MADE: the archive not made (%s)' % (name, REC.PL.mask(str(e), I)[:80]))
            B.append('### %s: NOT MADE WITH ITS CAUSE: the archive not made' % name)
            B.append('')
            continue
        finally:
            REC.rm_tree(os.path.join(REC.WORK, 'kclone'))
        zn = '%s-%s.zip' % (k, dep)
        put(fd, zn, a, M)
        lic = REC.licence_of(files)
        kp = kern.get(k)
        if kp:
            dsc, dnote = kp[1], ('' if kp[0] == dep else ' ; the paragraph names %s, the record deposits %s: a difference printed, no word changed' % (kp[0], dep))
        else:
            dsc, dnote = (REC.readme_head(files) + ' (the README`s head line at the tag)'), ''
        rel = rels_for('%s at %s' % (k, tag), R)
        if dep != tag:
            rel.append('this record deposits %s, the tree at %s with one line of the ignore file removed and no Lean file changed; the papers cite %s' % (dep, tag, tag))
        pt = page_text(dict(title='%s %s' % (k, dep), version=dep, kind='software', licence=None if lic.startswith('NO LICENCE') else lic,
                            description=dsc, relations=rel), I)
        pb = pt.encode('utf-8')
        put(fd, 'PAGE.txt', pb, [])
        same = (r.get('archive') or {}).get('sha256') == sha(a)
        B.append('### %s' % name)
        B.append('  %s ; %d bytes ; sha256 %s ; the clone`s HEAD %s ; beside the records bank`s archive at %s: %s' % (
            zn, len(a), sha(a), head[:8], tag, 'THE SAME' if same else 'ANOTHER (%s)' % ('the new tag' if dep != tag else 'NOT AS THE BANK')))
        B.append('  PAGE.txt ; %d bytes ; sha256 %s ; its description %s%s' % (len(pb), sha(pb), 'the delivery`s paragraph' if kp else 'the README`s head line', dnote))
        B.append('')
        made += 1
    mono = [r for r in PR if r.get('monograph')]
    for r in [x for x in PR if not x.get('monograph')] + mono:
        n += 1
        ism = bool(r.get('monograph'))
        name = 'record %02d, %s%s' % (n, 'THE MONOGRAPH`S NEW VERSION %s, ' % MR['version'] if ism else 'the paper ', r['title'])
        fd = os.path.join(OUTF, '%02d_%s' % (n, 'monograph' if ism else r['file'][:-3]))
        os.makedirs(fd)
        M = []
        want = [r] if not ism else [x for x in PR if x['file'] in [f['file'] for f in MR['files']]]
        bad = None
        for x in want:
            b = gated_bytes(x['file'])
            if b is None or sha(b) != x['sha256']:
                bad = '%s not at the records bank`s digest inside' % x['title']
                break
            put(fd, x['file'], b, M)
        c = CP.get(r['file'])
        cst, cwords = copy_stands(r['file'], c)
        if cst:
            src = os.path.join(WORK, 'copies', c['pdf'])
            put(fd, c['pdf'], open(src, 'rb').read(), M)
        if ism:
            er = [f for f in MR['files'] if f['file'] == 'ERRATA.md'][0]
            _pp, _t = REC.pp_at()
            rc, eb = REC.gitb(REC.PP, 'show', '%s:ERRATA.md' % _pp)
            if rc != 0 or sha(eb) != er['sha256']:
                bad = bad or 'ERRATA.md at the papers` remote not at the monograph bank`s digest'
            else:
                put(fd, 'ERRATA.md', eb, M)
            put(fd, 'LIST_OF_FILES.txt', open(MLIST, 'rb').read(), M)
        if bad:
            notm.append('%s: NOT MADE: %s' % (name, bad))
            B.append('### %s: NOT MADE WITH ITS CAUSE: %s' % (name, bad))
            B.append('')
            continue
        txt = gated_bytes(r['file']).decode('utf-8')
        if ism:
            dsc, dnote = landing, 'the landing page the author passed, whole'
        else:
            sd = find_desc(r['title'], desc)
            sm = summary_lines(txt, r.get('summary'), I)
            dsc = (sd or 'THE SHORT DESCRIPTION NOT FOUND BY ITS TITLE') + ((NL + NL + sm) if sm else '')
            dnote = '%s, then %s' % ('its short description' if sd else 'NO SHORT DESCRIPTION FOUND', 'the paper`s own Summary by its lines %s' % r.get('summary') if sm else 'no Summary')
        rel = rels_for(r['title'], R)
        pt = page_text(dict(title=MR['title'] if ism else r['title'], version=MR['version'] if ism else r['edition'], kind='publication', licence=None,
                            description=dsc, relations=rel), I)
        pb = pt.encode('utf-8')
        put(fd, 'PAGE.txt', pb, [])
        B.append('### %s' % name)
        for f, sz, h in M:
            B.append('  %s ; %d bytes ; sha256 %s' % (f, sz, h))
        B.append('  THE PRINTABLE COPY: %s' % cwords)
        B.append('  PAGE.txt ; %d bytes ; sha256 %s ; its description %s' % (len(pb), sha(pb), dnote))
        B.append('')
        made += 1
    B.append('## THE FOLDERS NOT MADE: %s' % ('; '.join(notm) or 'NONE'))
    B.append('')
    B.append('### ### **(17)(d): RECORDS %d ; FOLDERS MADE %d ; NOT MADE %d ; PRINTABLE COPIES IN THEIR FOLDERS %d ; IN THE SEAT`S SCRATCH, OUTSIDE EVERY REPOSITORY, ITS PLACE PRINTED NOWHERE.**' % (
        n, made, len(notm), sum(1 for r in PR if copy_stands(r['file'], CP.get(r['file']))[0])))
    for l in B:
        print(l)
    write_bank(FOLDB, B, I, acct)
    return 0 if not notm else 1


def part_check(I, acct, write_it):
    """(17)(d) THE CHECK, appended to the folders bank"""
    PR, MR = jl(PROWS)['rows'], jl(MROW)['row']
    fds = sorted(os.listdir(OUTF))
    L = ['## (17)(d) THE CHECK (tools/b858_deposit.py check, %s)' % utc()]
    eq, ne = 0, []
    byfile = {r['file']: r for r in PR}
    own = {}
    for fd in fds:
        for f in os.listdir(os.path.join(OUTF, fd)):
            if f in byfile and not fd.endswith('_monograph'):
                own[f] = open(os.path.join(OUTF, fd, f), 'rb').read()
    for fd in fds:
        for f in os.listdir(os.path.join(OUTF, fd)):
            if f in byfile:
                b = open(os.path.join(OUTF, fd, f), 'rb').read()
                g = gated_bytes(f)
                if g == b:
                    eq += 1
                else:
                    ne.append(f)
    comp_ok = [f['file'] for f in MR['files'] if f['file'] in own]
    comp_eq = sum(1 for f in comp_ok if open(os.path.join(OUTF, [d for d in fds if d.endswith('_monograph')][0], f), 'rb').read() == own[f])
    L.append('  EACH PAPER`S FILE IN A FOLDER BESIDE ITS COPY INSIDE THE GATED REPOSITORY: EQUAL %d ; NOT EQUAL %d%s' % (eq, len(ne), (' (%s)' % ', '.join(ne)) if ne else ''))
    L.append('  EACH COMPANION`S COPY IN THE MONOGRAPH`S FOLDER BESIDE THE FILE IN ITS OWN FOLDER: EQUAL %d OF %d' % (comp_eq, len(comp_ok)))
    hits, nfiles = {}, 0
    for fd in fds:
        for f in sorted(os.listdir(os.path.join(OUTF, fd))):
            nfiles += 1
            for lab, ln, kind in scan_bytes(f, open(os.path.join(OUTF, fd, f), 'rb').read(), I, acct):
                hits.setdefault((fd.split('_', 1)[0], lab), []).append('%s :%d' % (kind.replace('_', ' '), ln))
    paper_hits = {k: v for k, v in hits.items() if not k[1].split(':')[0].endswith('.zip')}
    L.append('  THE SCAN FOR STRINGS over %d files in %d folders, the printable copies read as text and the archives member by member: hits in %d file(s) or member(s)' % (
        nfiles, len(fds), len(hits)))
    for (rn, lab), v in sorted(hits.items()):
        L.append('    record %s, %s: %s' % (rn, lab, ', '.join(v[:12]) + (' and %d more' % (len(v) - 12) if len(v) > 12 else '')))
    L.append('')
    L.append('### ### **(17)(d) THE CHECK: PAPERS` FILES EQUAL %d, NOT EQUAL %d ; COMPANIONS EQUAL %d OF %d ; FILES SCANNED %d ; HITS IN A KERNEL`S ARCHIVE %d ; HITS IN A PAPER`S FILE, A COPY OR A PAGE TEXT %d ; NO STRING PRINTED.**' % (
        eq, len(ne), comp_eq, len(comp_ok), nfiles, len(hits) - len(paper_hits), len(paper_hits)))
    for l in L:
        print(l)
    if write_it:
        write_bank(FOLDB, L, I, acct, append=True)
    return 0


# ---------------------------------------------------------------- b858 (R468)(17): THE FOLDERS COMPLETED
# ### Set at b858 step zero from (R468)(17), committed before its run. The folders of b857 found by size and sha256 against b857's bank and taken;
# ### copied whole to a place of the seat's that outlasts the session, outside every repository (KEEP(), formed at the run from the host's own
# ### home and printed nowhere); there (a) the two printable copies the delivery brings, read and placed; (b) each kernel page text's tag for
# ### the record's own archive set to the record's tag, no other character changed, and each name its paragraph gives read at the tag; (c) the
# ### fields of every page text set alike under one heading in one order; (d) the bank data/b858_deposit_folders.txt in b857's form, each cell
# ### SAME or CHANGED beside b857's bank. `complete` alone is dry: it reads, sets in memory and prints, and writes nothing; `complete write` writes.
FOLDB855 = os.path.join(D, 'b857_deposit_folders.txt')
FOLDB856 = os.path.join(D, 'b858_deposit_folders.txt')
SRC855 = os.path.join(WL.SP, 'b857_deposit')
INBOX = os.path.join(WL.SP, 'b858_in')
MONO824 = os.path.join(D, 'b824_records_monograph.json')
AFFIL = 'SIDE Door research laboratory'   # ### (R468)(17)(c), the author's word [W37]
CREATOR_WORDS = 'as the monograph`s public record gives it'
DELIVERED = {'A_Place_to_Stand_v7_39.pdf': (563923, '024b32d3beb18dc4', 'A_Place_to_Stand_v7_39.md'),
             'THE_INSTRUCTIONS_IN_THE_SPECIFICATION_OF_XI_v5_20.pdf': (153020, '86c8ee8547fa58e0', 'THE_INSTRUCTIONS_IN_THE_SPECIFICATION_OF_XI_v5_20.md')}
# ### b858 (17)(a), THE RESIDUE READ BY HAND (the dry of 22:32:27Z): the one line of A Place to Stand the matcher read as not held, :475,
# ### stands in the copy at page 18 word for word, its C₁,...,Cₙ set as C1,...,Cn, which the matcher reads as a word of two letters the Markdown
# ### has not. The copy's page 1 holds the byline lines ‹AUTHOR› and ORCID: ‹ORCID›, which the paper's own file holds at :9 and :10 (and at
# ### :2373 and :2374): the copy faithful to its file; a matter of the deposited file, which this act does not edit, brought to the root.
HANDREAD856 = {'A_Place_to_Stand_v7_39.pdf': {475: 18}}
Q1_WORDS = ('NO LICENCE FILE AT THE TAG ; by the author`s answer to (Q1) of (R434), the kernels take the licence of their trees (data/b824_records.txt :664, '
            'ANSWERED AHEAD, AS RECOMMENDED): none at this tag ; brought to the author in the root`s question, the draft made without one')


def KEEP():
    # ### b858 step zero set back from the carry's shift: the folders stand in b856's lasting place, changed there by (R468)(17) alone
    return os.path.join(os.path.expanduser('~'), '.claude', 'side-deposit', 'b856_deposit')


def in_repo(p):
    q = os.path.abspath(p)
    while True:
        if os.path.exists(os.path.join(q, '.git')):
            return True
        nq = os.path.dirname(q)
        if nq == q:
            return False
        q = nq


def bank_blocks(path):
    """{record no.: dict(head, files {name: (size, sha, tail)}, lines [other lines])} from a folders bank"""
    B, cur = {}, None
    for l in io.open(path, encoding='utf-8').read().split(NL):
        m = re.match(r'^### record (\d\d), (.*)$', l)
        if m:
            cur = B.setdefault(m.group(1), dict(head=l, files={}, order=[], lines=[]))
            continue
        if l.startswith('## '):
            cur = None
            continue
        if cur is None or not l.strip():
            continue
        m = re.match(r'^  (\S.*?) ; (\d+) bytes ; sha256 ([0-9a-f]{64})(?: ; (.*))?$', l)
        if m:
            cur['files'][m.group(1)] = (int(m.group(2)), m.group(3), m.group(4) or '')
            cur['order'].append(m.group(1))
        else:
            cur['lines'].append(l)
    return B


def lost_text(md, pdf_pages):
    """the prose lines of the Markdown whose words the copy's text does not hold, by a window of six words from each line's middle"""
    # ### b858 step zero mend (the dry of 22:28:59Z, its residue read by hand at 12 lines): the copy's text read in its compatibility form, so
    # ### that a ligature (fi, ff, fl, ffl) reads as its letters, and a letter of one character dropped on both sides alike, so that a formula
    # ### set inline between words does not read as a passage lost
    import unicodedata
    T = ' ' + ' '.join(x for x in re.sub(r'[^a-z]+', ' ', unicodedata.normalize('NFKC', ' '.join(pdf_pages)).lower()).split() if len(x) > 1) + ' '
    miss, n = [], 0
    for k, l in enumerate(md.split(NL), 1):
        s = l.strip()
        if not s or s.startswith(('|', '#', '```', '$$', '<')) or '$' in s or '\\' in s or '`' in s:
            continue
        w = re.sub(r'[^a-z]+', ' ', re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s).lower()).split()
        w = [x for x in w if len(x) > 1]
        if len(w) < 10:
            continue
        n += 1
        mid = len(w) // 2 - 3
        if ' '.join(w[mid:mid + 6]) not in T:
            miss.append(k)
    return n, miss


def set_tag(desc, kernel, tag):
    """the paragraph's tag for the record's own archive, `**SIDE-x** (vN).`, set to the record's tag; no other character changed"""
    rx = re.compile(r'^(\*\*' + re.escape(kernel) + r'\*\* \()(v[0-9.]+)(\)\.)')
    m = rx.match(desc)
    if not m:
        return desc, None
    return (desc[:m.start(2)] + tag + desc[m.end(2):]), m.group(2)


def names_in(desc):
    """the declarations and files a paragraph names: each in code marks, and each file in parentheses"""
    N = re.findall(r'`([^`\s]+)`', desc)
    N += [x for x in re.findall(r'\(([\w./\-]+\.(?:md|lean|txt))\)', desc)]
    return list(dict.fromkeys(N))


def name_at(repo, tag, name):
    if name.endswith(('.lean', '.md', '.txt')) or '/' in name:
        rc, _o = git(repo, 'cat-file', '-e', '%s:%s' % (tag, name))
        return rc == 0
    last = name.split('.')[-1]
    rc, o = git(repo, 'grep', '-n', '-E', r'^\s*(@\[[^]]*\]\s*)?(private\s+|protected\s+|noncomputable\s+)*(theorem|lemma|def|abbrev|structure|inductive|instance|class)\s+([A-Za-z_.]*\.)?' + re.escape(last) + r'\b', tag, '--', '*.lean')
    return rc == 0 and bool(o.strip())


def fields_block(kind, version, licence, M):
    pub = M['row']['public']
    L = ['FIELDS, ALIKE AT EVERY RECORD ((R468)(17)(c)), in one order:',
         '  KIND: %s' % kind,
         '  LANGUAGE: %s (English)' % pub['language'],
         '  LICENCE: %s' % licence,
         '  VERSION: %s' % version,
         '  DATE OF PUBLICATION: left for the day the author publishes',
         '  KEYWORDS: %s' % '; '.join(pub['keywords']),
         '  COMMUNITY: %s' % ('; '.join(c if isinstance(c, str) else c.get('identifier', '') for c in pub['communities']) or 'none (the monograph`s public record joins none)'),
         'PEOPLE:',
         '  CREATOR: %s' % CREATOR_WORDS,
         '  AFFILIATION: %s' % AFFIL]
    return L


def new_page(old, kind, version, licence, M, kernel=None):
    """(the page text, the tag it had, the tag set): the title line kept, the old fields replaced by the block, the description and the rest kept"""
    a = old.index(NL + 'DESCRIPTION:' + NL)
    title = old.split(NL, 1)[0]
    if not title.startswith('TITLE: '):
        raise RuntimeError('a page text with no title line')
    rest = old[a + len(NL + 'DESCRIPTION:' + NL):]
    j = rest.index(NL + NL + 'RELATIONS')
    desc, tail = rest[:j], rest[j:]
    had = None
    if kernel:
        desc, had = set_tag(desc, kernel, version)
    t = NL.join([title] + fields_block(kind, version, licence, M)) + NL + NL + 'DESCRIPTION:' + NL + desc + tail
    return t, desc, had


def part_complete(I, acct, write_it):
    M = jl(MONO824)
    pub = M['row']['public']
    out('  the source of the fields: data/b824_records_monograph.json, the monograph`s newest public version as b824 read it: the kind %s ; the language %s ; '
        'the licence %s ; keywords %d ; communities %d ; the date %s (not taken: left for the day the author publishes)' % (
            pub['resource_type'], pub['language'], pub['licence'], len(pub['keywords']), len(pub['communities']), pub['date']))
    B5 = bank_blocks(FOLDB855)
    fds = sorted(d for d in os.listdir(SRC855) if os.path.isdir(os.path.join(SRC855, d))) if os.path.isdir(SRC855) else []
    found = {}
    for d in fds:
        n = d[:2]
        if n in B5:
            found[n] = d
    eq, ne = 0, []
    for n, blk in sorted(B5.items()):
        d = found.get(n)
        for f, (sz, sh, _t) in blk['files'].items():
            p = os.path.join(SRC855, d, f) if d else None
            if p and os.path.isfile(p):
                b = open(p, 'rb').read()
                if len(b) == sz and sha(b) == sh:
                    eq += 1
                    continue
            ne.append('%s %s' % (n, f))
        if d:
            extra = sorted(set(os.listdir(os.path.join(SRC855, d))) - set(blk['files']))
            ne += ['%s %s (not in the bank)' % (n, x) for x in extra]
    out('  THE FOLDERS OF b857 FOUND: %d of %d records ; FILES EQUAL TO b857`S BANK BY SIZE AND SHA256 %d ; ABSENT OR DIFFERING %d%s' % (
        len(found), len(B5), eq, len(ne), (' (%s)' % ', '.join(ne[:8])) if ne else ''))
    if ne or len(found) != len(B5) or len(B5) != 39:
        out('### ### **(17): A FOLDER OF b857 ABSENT OR DIFFERING: NOTHING TAKEN ; the folders are made again by the part `folders` from the banks and the trees, as b857 made them.**')
        return 1
    # ### (a) the two printable copies
    rows_a, place = [], {}
    for pdfname, (sz, pre, mdname) in DELIVERED.items():
        p = os.path.join(INBOX, pdfname)
        b = open(p, 'rb').read() if os.path.isfile(p) else b''
        ok_id = len(b) == sz and sha(b).startswith(pre)
        if not ok_id:
            rows_a.append((pdfname, None, 'NOT PLACED: the delivered copy not found at its size and digest'))
            continue
        npg, P = pdf_text(b)
        marks = []
        for k, t in enumerate(P, 1):
            for what, rx in SOURCE_MARKS:
                if rx.search(t):
                    marks.append((k, what))
        own = [d for n, d in found.items() if mdname in B5[n]['files'] and not d.endswith('_monograph')]
        mono = [d for n, d in found.items() if d.endswith('_monograph')][0]
        src_d = own[0] if own else mono
        md = open(os.path.join(SRC855, src_d, mdname), 'rb').read()
        g = gated_bytes(mdname)
        nl_, miss = lost_text(md.decode('utf-8'), P)
        tabs_md = md_tables(md.decode('utf-8'))
        rows_a.append((pdfname, dict(size=len(b), sha=sha(b), pages=npg, marks=marks, prose=nl_, miss=miss, tables=tabs_md,
                                     gated_equal=(g == md), own=own, mono=mono), None))
    for pdfname, r, why in rows_a:
        if r is None:
            out('  (17)(a) %s: %s' % (pdfname, why))
            continue
        out('  (17)(a) %s: %d bytes, sha256 %s ; pages %d ; the paper`s file in its folder equal to the gated copy at HEAD %s ; tables in the Markdown %d' % (
            pdfname, r['size'], r['sha'][:16], r['pages'], r['gated_equal'], r['tables']))
        out('      the readings of the pages (a formula left as source, a table drawn as running text, a mark left as source): %d%s' % (
            len(r['marks']), ''.join(' [page %d: %s]' % x for x in r['marks'][:12])))
        out('      the text beside the paper`s: prose lines read %d ; lines whose words the copy does not hold %d%s' % (
            r['prose'], len(r['miss']), (' (the Markdown`s lines %s)' % ', '.join(':%d' % k for k in r['miss'][:20])) if r['miss'] else ''))
    # ### (b) and (c) the page texts
    pages, rows_b, notfound = {}, [], []
    for n, d in sorted(found.items()):
        old = open(os.path.join(SRC855, d, 'PAGE.txt'), 'rb').read().decode('utf-8')
        head = B5[n]['head']
        mk = re.match(r'^### record \d\d, the kernel (SIDE-[\w\-]+) at (v[\w.]+)$', head)
        if mk:
            kn, tag = mk.group(1), mk.group(2)
            lic_line = [l for l in old.split(NL) if l.startswith('LICENCE: ')][0][9:]
            licence = lic_line if not lic_line.startswith('NOT IN THE BANK') else Q1_WORDS
            t, desc, had = new_page(old, 'software', tag, licence, M, kernel=kn)
            repo = 'D:/' + kn
            nm = names_in(desc)
            res = [(x, name_at(repo, tag, x)) for x in nm]
            for x, okn in res:
                if not okn:
                    notfound.append((n, kn, tag, x))
            rows_b.append('  record %s, %s at %s: the paragraph`s tag %s ; names the paragraph gives %d, found at the tag %d%s' % (
                n, kn, tag, ('%s, SET TO %s: CHANGED' % (had, tag)) if had and had != tag else ('%s: SAME' % had if had else 'none in the paragraph`s form: SAME'),
                len(res), sum(1 for _x, o in res if o), ''.join(' [%s %s]' % (x, 'FOUND' if o else 'NOT FOUND') for x, o in res)))
        else:
            ver = [l for l in old.split(NL) if l.startswith('VERSION: ')][0][9:]
            t, desc, had = new_page(old, 'publication, preprint (the monograph`s public record: %s)' % pub['resource_type'], ver,
                                    '%s (the monograph`s public record)' % pub['licence'], M)
            rows_b.append('  record %s, %s: a paper`s page text, no tag of a kernel`s archive in its paragraph: SAME' % (n, head.split(', ', 1)[1]))
        pages[n] = t
    for l in rows_b:
        out(l)
    out('  (17)(b) NAMES NOT FOUND AT THE TAG: %d%s' % (len(notfound), ''.join(' [record %s %s at %s: %s]' % x for x in notfound)))
    # ### the place outside every repository
    dst = KEEP()
    out('  THE LASTING PLACE: outside every repository %s ; it exists before this run %s ; its place printed nowhere' % (not in_repo(os.path.dirname(dst)), os.path.exists(dst)))
    if in_repo(os.path.dirname(dst)):
        out('### ### **(17): THE PLACE IS INSIDE A REPOSITORY: NOTHING WRITTEN.**')
        return 1
    # ### the bank
    L = ['b858 -- (R468)(17): THE FOLDERS COMPLETED, ONE A RECORD (tools/b858_deposit.py complete, %s)' % utc(), '',
         '### one block a record, in the order of opening of data/b857_relations.txt, in b857`s form (data/b857_deposit_folders.txt), each cell SAME or CHANGED beside it;',
         '### each file by its name, size and sha256; the page text by its size and sha256; no folder and no path; no record opened, nothing sent ((17)).',
         '### the folders of b857 found in the seat`s scratch, each file equal to b857`s bank, and taken; kept in a place of the seat`s that outlasts the session, outside every repository.',
         '### the fields of (17)(c) from data/b824_records_monograph.json (b824`s bank of the records, the monograph`s newest public version); the affiliation by [W37]; no creator`s name or identifier written.',
         '']
    nchg = dict(files=0, same=0, copies=0, pages=0)
    plan = {}
    for n, d in sorted(found.items()):
        blk = B5[n]
        L.append(blk['head'])
        files = {}
        for f in blk['order']:
            if f == 'PAGE.txt':
                continue
            sz, sh, tail = blk['files'][f]
            files[f] = open(os.path.join(SRC855, d, f), 'rb').read()
            L.append('  %s ; %d bytes ; sha256 %s%s -- SAME' % (f, sz, sh, (' ; ' + tail) if tail else ''))
            nchg['same'] += 1
        for pdfname, r, why in rows_a:
            if r is None:
                continue
            here = d in r['own'] or (d == r['mono'] and not r['own'])
            if d == r['mono'] and r['own']:
                here = any(x.lower().endswith('.pdf') for x in blk['files'])   # ### the monograph's folder takes it where it holds the companions' copies
            if not here:
                continue
            hr = HANDREAD856.get(pdfname, {})
            left = [k for k in r['miss'] if k not in hr]
            clean = not r['marks'] and not left
            if clean:
                files[pdfname] = open(os.path.join(INBOX, pdfname), 'rb').read()
                L.append('  %s ; %d bytes ; sha256 %s ; the navigator`s copy with the formulas set, read by the seat: pages %d, no formula or table left as source, no passage lost%s -- CHANGED (NEW)' % (
                    pdfname, r['size'], r['sha'], r['pages'],
                    ''.join(' (the matcher`s line :%d read by hand at page %d, held word for word)' % (k, hr[k]) for k in r['miss'] if k in hr)))
                nchg['copies'] += 1
            else:
                L.append('  THE PRINTABLE COPY %s: NOT PLACED: %s -- CHANGED' % (pdfname, '; '.join(
                    (['readings at pages %s' % ', '.join(str(k) for k, _w in r['marks'][:12])] if r['marks'] else []) +
                    (['lines not held %d' % len(r['miss'])] if r['miss'] else []))))
        for l in blk['lines']:
            if l.startswith('  THE PRINTABLE COPY: NOT MADE') and any(r and (d in r['own'] or d == r['mono']) for _p, r, _w in rows_a if r):
                L.append(l + ' -- CHANGED: b857`s line; the delivered copy read at this act, by the line above')
            else:
                L.append(l + ' -- SAME')
        pb = pages[n].encode('utf-8')
        osz, osh, otail = blk['files']['PAGE.txt']
        files['PAGE.txt'] = pb
        L.append('  PAGE.txt ; %d bytes ; sha256 %s ; %s ; the fields set under one heading in one order%s -- %s' % (
            len(pb), sha(pb), otail.split(' ; ')[0], ' ; the paragraph`s tag set to the record`s' if 'CHANGED' in ''.join(x for x in rows_b if x.startswith('  record %s,' % n)) else '',
            'CHANGED' if sha(pb) != osh else 'SAME'))
        nchg['pages'] += sha(pb) != osh
        L.append('')
        plan[d] = files
    L.append('## (17)(b) THE PAGE TEXTS READ FOR THEIR TAG')
    L += rows_b
    L.append('  NAMES NOT FOUND AT THE TAG: %d%s' % (len(notfound), ''.join(' [record %s %s at %s: %s]' % x for x in notfound)))
    L.append('')
    L.append('### ### **(17): RECORDS %d ; FOLDERS OF b857 TAKEN %d, MADE AGAIN 0 ; FILES SAME %d ; PRINTABLE COPIES PLACED %d ; PAGE TEXTS CHANGED %d OF %d ; NAMES NOT FOUND %d ; '
             'KEPT OUTSIDE EVERY REPOSITORY, ITS PLACE PRINTED NOWHERE.**' % (len(found), len(found), nchg['same'], nchg['copies'], nchg['pages'], len(found), len(notfound)))
    t = NL.join(L) + NL
    guard(t, I, acct)
    for n in pages:
        guard(pages[n], I, acct)
    if not write_it:
        out('  THE BANK, DRY: %d lines, %d bytes ; nothing written' % (len(L), len(t.encode('utf-8'))))
        for l in L[-3:]:
            out('  ' + l)
        return 0
    if os.path.exists(dst):
        out('### ### **(17): THE LASTING PLACE HOLDS A FOLDER ALREADY: NOTHING WRITTEN (read it first).**')
        return 1
    os.makedirs(dst)
    for d, files in plan.items():
        os.makedirs(os.path.join(dst, d))
        for f, b in files.items():
            with open(os.path.join(dst, d, f), 'xb') as fh:
                fh.write(b)
    back = sum(1 for d, files in plan.items() for f, b in files.items() if open(os.path.join(dst, d, f), 'rb').read() == b)
    out('  WRITTEN THE FOLDERS: %d, files %d, read back equal %d' % (len(plan), sum(len(x) for x in plan.values()), back))
    with io.open(FOLDB856, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(t)
    out('### written: data/b858_deposit_folders.txt, %d bytes, sha256 %s' % (len(t.encode('utf-8')), sha(t.encode('utf-8'))[:16]))
    return 0


# ---------------------------------------------------------------- b858 (R468)(17)(a) AND THE PAGE TEXTS OF (b) AND (c)
# ### Set at b858 step zero from (R468)(17), committed before its run. `names` alone is dry: it reads the public record, sets each copy in memory,
# ### prints each printable copy to the work folder, reads it and removes it, and writes nothing in a folder; `names write` writes the folders.
# ### THE TWO VALUES are read at the run from the public page of the monograph's newest version (no token), held in this process alone, and
# ### reach no bank, no screen and no file but the deposit copies and their printable copies ((15)); the scratch copy of a page, each copy made
# ### in the work folder and the browser's profile are removed after each print. The name is set in reading order where the record gives it
# ### as family, given; the bank says which form, and no value.
NAMESB = os.path.join(D, 'b858_names.txt')
PAGESB = os.path.join(D, 'b858_pages.txt')
MONO_RECID = '21539167'                 # ### the monograph's newest public version as b824 read it (data/b824_records_monograph.json); its latest link followed
ZAPI = 'https://zenodo.org/api'
ZUA = 'side-deposit-folders/1.0'        # ### a generic name: no address of a person in a header
LAB = 'SIDE Door research laboratory'
MARK_N, MARK_I = '‹AUTHOR›', '‹ORCID›'
APTS = 'A_Place_to_Stand_v7_39.md'
INSTR = 'THE_INSTRUCTIONS_IN_THE_SPECIFICATION_OF_XI_v5_20.md'
APTS_LINES = (9, 10, 2373, 2374)
PAGES = {APTS: ('A_Place_to_Stand_v7_39_PAGE_FOR_THE_PRINTABLE_COPY.html', 413924, '7bab0ec05f6af396', 2),
         INSTR: ('THE_INSTRUCTIONS_IN_THE_SPECIFICATION_OF_XI_v5_20_PAGE_FOR_THE_PRINTABLE_COPY.html', 60084, '581e8a7512c28ac1', 1)}
KNOWN_LOST = {APTS: {475}}              # ### b857 (17)(a): the line read by hand, set in the copy at its page, C1,...,Cn for its subscripts
SENT_KERNEL = ('This record deposits the tag v1.13; the papers cite v1.12, and the two tags differ by one line of the file that lists what the '
               'repository ignores and by no Lean file.')   # ### (R468)(17)(c), in its words
LIC_LINE = ('  LICENCE: MIT License (set on the record by the author`s word for b858, (R468)(17)(b); the kernel holds no licence file at the tag, '
            'one owed at its next tag, (R468)(12))')
_ME = [None]


def public_values():
    """(the name, the identifier, the words of the form, the record read): from the public page of the monograph's newest version"""
    if _ME[0] is None:
        import urllib.request

        def get(u):
            rq = urllib.request.Request(u, headers={'User-Agent': ZUA, 'Accept': 'application/json'})
            with urllib.request.urlopen(rq, timeout=120) as r:
                return json.loads(r.read().decode('utf-8'))
        js = get(ZAPI + '/records/' + MONO_RECID)
        latest = (js.get('links') or {}).get('latest')
        if latest and not latest.rstrip('/').endswith(MONO_RECID):
            js = get(latest)
        C = (js.get('metadata') or {}).get('creators') or []
        if len(C) != 1 or not (C[0].get('name') or '').strip() or not (C[0].get('orcid') or '').strip():
            sys.exit('### THE CREATOR NOT READ ONCE WITH AN IDENTIFIER FROM THE PUBLIC RECORD: NOTHING DONE')
        nm, oid = C[0]['name'].strip(), C[0]['orcid'].strip()
        if not re.fullmatch(r'\d{4}-\d{4}-\d{4}-\d{3}[\dX]', oid):
            sys.exit('### THE IDENTIFIER NOT IN ITS FORM: NOTHING DONE')
        form = 'as the record gives it'
        if nm.count(',') == 1:
            fam, giv = [x.strip() for x in nm.split(',')]
            if fam and giv:
                nm, form = giv + ' ' + fam, 'in reading order, the given name before the family name, from the record`s form family, given'
        _ME[0] = (nm, oid, form, str(js.get('id')))
    return _ME[0]


def set_apts(t, nm, oid):
    L = t.split(NL)
    for k in APTS_LINES:
        l = L[k - 1]
        if l.count(MARK_N) + l.count(MARK_I) != 1:
            raise RuntimeError('the line :%d holds not one mark' % k)
        L[k - 1] = l.replace(MARK_N, nm).replace(MARK_I, oid)
    return NL.join(L)


def set_lab(t, nm, oid):
    """(the new text, the laboratory's line) or (None, the cause)"""
    L = t.split(NL)
    k = [i for i, l in enumerate(L) if l == LAB]
    if len(k) != 1:
        return None, 'the laboratory`s line found %d times' % len(k)
    k = k[0]
    if k + 1 >= len(L) or L[k + 1] != '':
        return None, 'the laboratory`s line not followed by an empty line'
    L[k + 2:k + 2] = ['**%s**  ' % nm, 'ORCID: %s' % oid, '']
    return NL.join(L), k + 1


def beside_gate(new, gate, fname, at):
    """the words: the copy equal to the copy inside the gate but at the lines named"""
    if gate is None:
        return False, 'THE COPY INSIDE THE GATE NOT READ'
    N, G = new.split(NL), gate.decode('utf-8').split(NL)
    if fname == APTS:
        ok = len(N) == len(G) and [i + 1 for i in range(len(G)) if N[i] != G[i]] == list(APTS_LINES)
        return ok, 'EQUAL TO THE COPY INSIDE THE GATE BUT AT :%s, THE FOUR MARKS SET' % ', :'.join(str(x) for x in APTS_LINES) if ok else 'NOT EQUAL BUT AT THE FOUR LINES'
    # ### at: the laboratory's line by its index from 0; its empty line at + 1, the two lines added at + 2 and at + 3, the empty line added at + 4
    ok = N[:at + 2] + N[at + 5:] == G and N[at + 1] == '' and N[at + 4] == '' and N[at + 2].startswith('**') and N[at + 3].startswith('ORCID: ')
    return ok, ('EQUAL TO THE COPY INSIDE THE GATE BUT AT :%d TO :%d, THE TWO LINES AND THE EMPTY LINE ADDED' % (at + 3, at + 5)) if ok else 'NOT EQUAL BUT AT THE LINES ADDED'


def print_page(html_text, tag):
    """the pdf's bytes: the page written to the work folder, printed by the browser with no header and no footer, the page, the pdf and
    the profile removed after"""
    os.makedirs(WORK, exist_ok=True)
    hp, pdf, prof = os.path.join(WORK, 'page_%s.html' % tag), os.path.join(WORK, 'copy_%s.pdf' % tag), os.path.join(WORK, 'browser_profile_b858')
    try:
        with io.open(hp, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(html_text)
        if os.path.exists(pdf):
            os.remove(pdf)
        r = subprocess.run([browser(), '--headless=new', '--disable-gpu', '--no-first-run', '--no-default-browser-check', '--disable-extensions',
                            '--disable-sync', '--user-data-dir=' + prof, '--no-pdf-header-footer', '--print-to-pdf=' + pdf,
                            'file:///' + hp.replace('\\', '/')], capture_output=True, timeout=300)
        if not os.path.isfile(pdf):
            raise RuntimeError('no copy made (the browser exit %d)' % r.returncode)
        return open(pdf, 'rb').read()
    finally:
        for p in (hp, pdf):
            if os.path.exists(p):
                os.remove(p)
        if os.path.isdir(prof):
            rm_tree(prof)


def read20(pb, md, mt, pt, nm, fname):
    import unicodedata
    clean, n, bad = read_copy(pb, mt, pt)
    _n, P = pdf_text(pb)
    marks = sum(p.count('‹') + p.count('›') + p.count('AUTHOR›') for p in P)

    def norm(s):
        return re.sub(r'\s+', ' ', unicodedata.normalize('NFKC', s)).strip().lower()
    name = bool(P) and norm(nm) in norm(P[0])
    prose, miss = lost_text(md, P)
    miss = [k for k in miss if k not in KNOWN_LOST.get(fname, set())]
    # ### b858 step zero mend (the dry of 01:34:55Z, record 22, and its control, b855's copy of the same paper with no name, reading 4 such
    # ### lines): the reader joins two words at a line break ("manyzeros", "thetwo"); a window whose letters stand in the copy's text with
    # ### its spaces removed is held, joined at a break; the count printed beside
    Tj = re.sub(r'[^a-z]+', ' ', unicodedata.normalize('NFKC', ' '.join(P)).lower())
    Tj = ''.join(x for x in Tj.split() if len(x) > 1)
    ML, joined = md.split(NL), []
    for k in miss:
        w = [x for x in re.sub(r'[^a-z]+', ' ', re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', ML[k - 1].strip()).lower()).split() if len(x) > 1]
        mid = len(w) // 2 - 3
        if ''.join(w[mid:mid + 6]) in Tj:
            joined.append(k)
    miss = [k for k in miss if k not in joined]
    # ### a reading of the bars of a formula's absolute values at the page b855 read by hand, or one page on, the two lines added moving a break
    hr = HANDREAD.get(fname)
    bad2 = [(k, w) for k, w in bad if not (hr and w == 'a table drawn as running text' and abs(k - hr) <= 1)]
    return dict(pages=n, clean=clean, bad=bad, bad_left=bad2, marks=marks, name=name, prose=prose, miss=miss, joined=len(joined), size=len(pb), sha=sha(pb),
                stands=not bad2 and marks == 0 and name and not miss)


def part_names(I, acct, write_it):
    ok, line = tool_line()
    out('  ' + line)
    if not ok:
        out('### ### **(17)(a): THE BROWSER OR THE READER NOT HELD: NOTHING MADE.**')
        return 1
    nm, oid, form, rid = public_values()
    out('  THE TWO VALUES READ FROM THE PUBLIC PAGE OF THE MONOGRAPH`S NEWEST VERSION (record %s), held in memory alone: the name, %s ; the identifier in its form ; no value printed' % (rid, form))
    K = KEEP()
    fds = sorted(d for d in os.listdir(K) if os.path.isdir(os.path.join(K, d)))
    papers = [d for d in fds if d[:2].isdigit() and 20 <= int(d[:2]) <= 38]
    mono = [d for d in fds if d.endswith('_monograph')][0]
    L = ['b858 -- (R468)(17)(a): THE AUTHOR`S NAME AND IDENTIFIER IN THE DEPOSIT COPY OF EACH OF THE TWENTY PAPERS, AND EACH PRINTABLE COPY MADE AGAIN (tools/b858_deposit.py names, %s)' % utc(), '',
         '### the two values read at the run from the public page of the monograph`s newest version (record %s), held in the tool`s memory and printed nowhere;' % rid,
         '### the name set %s; each copy beside the copy inside the gate (the gated repository`s HEAD) by its lines; each printable copy made by %s' % (form, 'Microsoft Edge in its headless print mode, no page header and no page footer'),
         '### from the copy as now written (the eighteen by b855`s page of the Markdown, the two from the delivery`s pages with the values set in a scratch copy removed after), read as text;',
         '### no value, no folder and no path. The folders stand in b857`s lasting place.', '']
    _r, gh = REC.git(REC.CLONE, 'rev-parse', 'HEAD')
    L.append('  the gated repository`s HEAD %s' % gh.strip()[:8])
    W, rows, tot = {}, [], dict(set=0, notset=0, made=0, notmade=0)
    # ### the monograph's file
    for d, fname in [(mono, APTS)] + [(d, [f for f in os.listdir(os.path.join(K, d)) if f.endswith('.md')][0]) for d in papers]:
        old = io.open(os.path.join(K, d, fname), encoding='utf-8', newline='').read()
        gate = gated_bytes(fname)
        if fname == APTS:
            try:
                new, at = set_apts(old, nm, oid), None
                where = 'the four lines :%s SET, each mark replaced by its value' % ', :'.join(str(x) for x in APTS_LINES)
            except Exception as e:
                new, at, where = None, None, 'NOT SET: %s' % e
        else:
            new, at = set_lab(old, nm, oid)
            if new is None:
                where, at = 'NOT CHANGED: %s' % at, None
            else:
                where = 'the laboratory`s line :%d, followed by an empty line ; the two lines ADDED after it, at :%d and :%d, and one empty line at :%d' % (at, at + 2, at + 3, at + 4)
        L.append('### record %s, %s' % (d[:2], fname))
        L.append('  the deposit copy: %s' % where)
        if new is None:
            tot['notset'] += 1
            L.append('')
            continue
        tot['set'] += 1
        eq, words = beside_gate(new, gate, fname, (at - 1) if at else None)
        nb = new.encode('utf-8')
        L.append('  %s ; %d bytes ; sha256 %s ; %s' % (fname, len(nb), sha(nb), words))
        if not eq:
            tot['set'] -= 1
            tot['notset'] += 1
            L.append('  NOT WRITTEN: the copy not equal to the copy inside the gate but at the lines named')
            L.append('')
            continue
        W[(d, fname)] = nb
        # ### the printable copy
        pdfname = fname[:-3] + '.pdf'
        try:
            if fname in PAGES:
                pn, psz, ppre, nmark = PAGES[fname]
                pbytes = open(os.path.join(INBOX, pn), 'rb').read()
                if len(pbytes) != psz or not sha(pbytes).startswith(ppre):
                    raise RuntimeError('the delivery`s page not at its size and digest')
                ph = pbytes.decode('utf-8')
                if ph.count(MARK_N) != nmark or ph.count(MARK_I) != nmark:
                    raise RuntimeError('the page holds its marks not %d times each' % nmark)
                ph = ph.replace(MARK_N, HTML.escape(nm)).replace(MARK_I, HTML.escape(oid))
                pb = print_page(ph, 'p%s' % d[:2])
                mt, pt = md_tables(new), ph.count('<table')
                src = 'from the delivery`s page (%d bytes, sha256 %s), the values set at its %d marks of each kind in a scratch copy, removed after' % (psz, ppre, nmark)
            else:
                F = io.open(os.path.join(K, d, 'PAGE.txt'), encoding='utf-8').read().split(NL, 1)[0][len('TITLE: '):]
                page, pt = md_html(new, F)
                pb = print_page(page, 'c%s' % d[:2])
                mt = md_tables(new)
                src = 'by b855`s page of the Markdown as now written'
            R = read20(pb, new, mt, pt, nm, fname)
        except Exception as e:
            R, src = None, 'NOT MADE: %s' % str(e)[:120]
        oldp = os.path.join(K, d, pdfname)
        was = pdf_text(open(oldp, 'rb').read())[0] if os.path.isfile(oldp) else None
        if R is None:
            tot['notmade'] += 1
            L.append('  THE PRINTABLE COPY %s: %s ; the copy without the name removed from the folder and from the draft' % (pdfname, src))
            W[(d, pdfname)] = None
        else:
            words = ('formula left as source %s ; table run as text %s ; passage lost %d of %d prose lines%s%s ; a mark standing %d ; the name on its opening page %s' % (
                'none' if not any('TeX' in w or 'source' in w for _k, w in R['bad_left']) else 'AT %s' % ','.join(str(k) for k, w in R['bad_left'] if 'source' in w),
                'none' if not any('table' in w or 'tables' in w for _k, w in R['bad_left']) else 'AT %s' % ','.join(str(k) for k, w in R['bad_left'] if 'table' in w),
                len(R['miss']), R['prose'], (' (by hand %d, read so at b857)' % len(KNOWN_LOST[fname])) if fname in KNOWN_LOST else '',
                (' (%d held with two words joined at a line break by the reader)' % R['joined']) if R['joined'] else '', R['marks'],
                'PRESENT' if R['name'] else 'ABSENT'))
            if len(R['bad_left']) < len(R['bad']):
                words += ' ; the bars of a formula`s absolute values at page %s, read by hand at b855 (page %d) and taken so' % (
                    ','.join(str(k) for k, w in R['bad'] if (k, w) not in R['bad_left']), HANDREAD[fname])
            if R['stands']:
                tot['made'] += 1
                W[(d, pdfname)] = pb
                L.append('  THE PRINTABLE COPY %s: MADE %s ; %d pages (the copy it replaces %s) ; %d bytes ; sha256 %s' % (pdfname, src, R['pages'], was, R['size'], R['sha']))
            else:
                tot['notmade'] += 1
                W[(d, pdfname)] = None
                L.append('  THE PRINTABLE COPY %s: NOT MADE WITH ITS CAUSE, the read not passed ; the copy without the name removed from the folder and from the draft' % pdfname)
            L.append('    THE READ: %s%s' % (words, ''.join(' [page %d: %s]' % x for x in R['bad_left'][:6])))
        L.append('')
    # ### the companions' copies in the monograph's folder
    L.append('## THE COMPANIONS` COPIES IN THE MONOGRAPH`S FOLDER (record %s), each replaced by the file of its paper`s own folder as now written' % mono[:2])
    comp = sorted(f for f in os.listdir(os.path.join(K, mono)) if f.endswith('.md') and f not in (APTS, 'ERRATA.md'))
    ceq = 0
    for f in comp:
        own = [(d, x) for (d, x) in W if x == f and d != mono]
        if len(own) != 1 or W[own[0]] is None:
            L.append('  %s: NOT REPLACED: its paper`s file not set' % f)
            continue
        W[(mono, f)] = W[own[0]]
        ceq += 1
        L.append('  %s ; %d bytes ; sha256 %s ; EQUAL BY ITS BYTES TO THE FILE OF RECORD %s' % (f, len(W[own[0]]), sha(W[own[0]]), own[0][0][:2]))
    L.append('')
    L.append('### ### **(17)(a): DEPOSIT COPIES SET %d OF 20 (THE MONOGRAPH`S FOUR LINES AND THE TWO LINES IN EACH OF THE NINETEEN), NOT SET %d ; PRINTABLE COPIES MADE %d, NOT MADE %d ; '
             'THE COMPANIONS` COPIES REPLACED AND EQUAL %d OF %d ; NO VALUE PRINTED ; %s.**' % (tot['set'], tot['notset'], tot['made'], tot['notmade'], ceq, len(comp),
                                                                                  'THE FOLDERS WRITTEN' if write_it else 'DRY, NO FOLDER WRITTEN'))
    t = NL.join(L) + NL
    if nm.lower() in t.lower() or oid in t or any(p and p.lower() in t.lower() for p in nm.split() if len(p) > 3):
        sys.exit('### A VALUE IN THE BANK: NOTHING WRITTEN')
    guard(t, I, acct)
    for l in L:
        print(l)
    if write_it:
        # ### b858 component 1 mend (the write of 01:53:48Z stopped at record 21's backup, a path past the host's 260 characters, record 20
        # ### written and set back from its backup by scratch restore857.py): the backup under the record's two digits, and every path the
        # ### write takes read for its length before the first file is written
        prior = os.path.join(WORK, 'prior857')
        longp = [x for (d, f) in W for x in (os.path.join(K, d, f) + '.tmp', os.path.join(prior, d[:2], f)) if len(os.path.abspath(x)) >= 255]
        if longp:
            sys.exit('### %d PATHS OF THE WRITE PAST THE HOST`S LIMIT: NOTHING WRITTEN' % len(longp))
        for (d, f), b in sorted(W.items(), key=lambda x: x[0]):
            p = os.path.join(K, d, f)
            if os.path.isfile(p):
                os.makedirs(os.path.join(prior, d[:2]), exist_ok=True)
                if not os.path.exists(os.path.join(prior, d[:2], f)):
                    shutil.copyfile(p, os.path.join(prior, d[:2], f))
            if b is None:
                if os.path.isfile(p):
                    os.remove(p)
                continue
            with open(p + '.tmp', 'wb') as fh:
                fh.write(b)
            os.replace(p + '.tmp', p)
            if open(p, 'rb').read() != b:
                sys.exit('### %s %s NOT READ BACK EQUAL' % (d[:2], f))
        with io.open(NAMESB, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(t)
        out('### written: data/b858_names.txt, %d bytes, sha256 %s ; the folders` files written %d, removed %d, each read back equal ; the copies before kept in the work folder' % (
            len(t.encode('utf-8')), sha(t.encode('utf-8'))[:16], sum(1 for b in W.values() if b is not None), sum(1 for b in W.values() if b is None)))
    return 0 if tot['set'] == 20 and ceq == len(comp) else 1


def part_pages(I, acct, write_it):
    """(17)(b) and (c) in the page texts: the MIT licence in the page text of each kernel that holds no licence file, and the sentence after the
    last of SIDE-kernel's description; no other character changed"""
    K = KEEP()
    L = ['b858 -- (R468)(17)(b) AND (c): THE PAGE TEXTS OF THE FOURTEEN KERNELS WITH NO LICENCE FILE AND OF SIDE-kernel (tools/b858_deposit.py pages, %s)' % utc(), '',
         '### each page text in b857`s lasting place; its licence line set, or the sentence added after the description`s last; no other character changed; no folder and no path.', '']
    W, nl, keep, sent, stood = {}, 0, 0, 0, 0
    for d in sorted(x for x in os.listdir(K) if x[:2].isdigit() and int(x[:2]) <= 19):
        p = os.path.join(K, d, 'PAGE.txt')
        t = io.open(p, encoding='utf-8', newline='').read()
        T = t.split(NL)
        li = [i for i, l in enumerate(T) if l.startswith('  LICENCE: ')]
        if len(li) != 1:
            L.append('  record %s: THE LICENCE LINE FOUND %d TIMES: NOT CHANGED' % (d[:2], len(li)))
            continue
        new = T[:]
        if T[li[0]].startswith('  LICENCE: NO LICENCE FILE AT THE TAG'):
            new[li[0]] = LIC_LINE
            nl += 1
            L.append('  record %s, %s: the licence line :%d SET to the MIT licence, the kernel holding no licence file' % (d[:2], d[3:], li[0] + 1))
        else:
            keep += 1
            L.append('  record %s, %s: the licence line :%d READ, the kernel`s file names it (%s) ; NOT CHANGED' % (d[:2], d[3:], li[0] + 1, T[li[0]][len('  LICENCE: '):]))
        if d.startswith('11_SIDE-kernel'):
            a = new.index('DESCRIPTION:')
            j = [i for i in range(a + 1, len(new)) if new[i].startswith('RELATIONS')][0]
            last = max(i for i in range(a + 1, j) if new[i].strip())
            if SENT_KERNEL in NL.join(new):
                stood += 1
                L.append('    the sentence of (17)(c): ALREADY STANDS')
            else:
                new[last] = new[last] + ' ' + SENT_KERNEL
                sent += 1
                L.append('    the sentence of (17)(c) ADDED after the description`s last, at :%d, in the ruling`s words' % (last + 1))
        nt = NL.join(new)
        if nt != t:
            W[d] = nt
            diff = [i + 1 for i in range(len(T)) if T[i] != new[i]]
            L.append('    the page text: %d bytes -> %d bytes ; the lines changed %s ; no other character' % (len(t.encode('utf-8')), len(nt.encode('utf-8')), diff))
    L.append('')
    L.append('### ### **(17)(b) IN THE PAGE TEXTS: SET %d, THE KERNELS WITH A LICENCE FILE READ AND NOT CHANGED %d ; (17)(c): THE SENTENCE ADDED %d ; %s.**' % (
        nl, keep, sent, 'THE PAGE TEXTS WRITTEN' if write_it else 'DRY, NOTHING WRITTEN'))
    t = NL.join(L) + NL
    guard(t, I, acct)
    for l in L:
        print(l)
    if write_it:
        prior = os.path.join(WORK, 'prior857')
        for d, nt in sorted(W.items()):
            p = os.path.join(K, d, 'PAGE.txt')
            os.makedirs(os.path.join(prior, d), exist_ok=True)
            if not os.path.exists(os.path.join(prior, d, 'PAGE.txt')):
                shutil.copyfile(p, os.path.join(prior, d, 'PAGE.txt'))
            with io.open(p + '.tmp', 'w', encoding='utf-8', newline='\n') as fh:
                fh.write(nt)
            os.replace(p + '.tmp', p)
        with io.open(PAGESB, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(t)
        out('### written: data/b858_pages.txt, %d bytes, sha256 %s ; page texts written %d' % (len(t.encode('utf-8')), sha(t.encode('utf-8'))[:16], len(W)))
    return 0 if nl == 14 and keep == 5 and sent + stood == 1 else 1


DESCB = os.path.join(D, 'b858_descriptions.txt')
DESCSB = os.path.join(D, 'b858_descs.txt')
FOURTEEN = ('01', '02', '03', '04', '05', '06', '08', '09', '10', '15', '16', '17', '18', '19')   # ### (R468)(17)(a), by order of opening


def descs_file():
    """{title: description}, the text after ' | ' on each line of the delivery's file, word for word"""
    R = {}
    for l in io.open(DESCB, encoding='utf-8').read().split(NL)[1:]:
        if ' | ' in l:
            a, b = l.split(' | ', 1)
            R[a.strip()] = b
    return R


def new_page(t, want):
    """the page text with its description lines (after 'DESCRIPTION:' up to the blank line before RELATIONS) set to `want`, no other character"""
    T = t.split(NL)
    a = T.index('DESCRIPTION:')
    j = [i for i in range(a + 1, len(T)) if T[i].startswith('RELATIONS')][0]
    last = max(i for i in range(a + 1, j) if T[i].strip())
    return NL.join(T[:a + 1] + [want] + T[last + 1:]), list(range(a + 2, last + 2))


def part_descs(I, acct, write_it):
    """(R468)(17)(a): in the page text of each of the fourteen, the description set word for word from the delivery's file by its title;
    the dry run first plants a page text and reads it set; no other character changed; the page texts before kept in the work folder"""
    plant = 'TITLE: P v0\nX\n\nDESCRIPTION:\nold (the README`s head line)\n\nRELATIONS, in words:\n  - r\n'
    pn, _ = new_page(plant, 'NEW.')
    ctl = pn == 'TITLE: P v0\nX\n\nDESCRIPTION:\nNEW.\n\nRELATIONS, in words:\n  - r\n'
    W0 = descs_file()
    K = KEEP()
    L = ['b858 -- (R468)(17)(a): THE FOURTEEN DESCRIPTIONS IN THE PAGE TEXTS, WORD FOR WORD FROM data/b858_descriptions.txt (tools/b858_deposit.py descs, %s)' % utc(), '',
         '### the control: a planted page text set and read: %s' % ('AS WANTED' if ctl else 'NOT AS WANTED'),
         '### the file`s lines %d ; each page text in its lasting place, its description lines set to the line whose title is the page`s; no other character; no folder and no path.' % len(W0), '']
    W, bad = {}, 0
    names = sorted(x for x in os.listdir(K) if x[:2] in FOURTEEN)
    for d in names:
        p = os.path.join(K, d, 'PAGE.txt')
        t = io.open(p, encoding='utf-8', newline='').read()
        title = t.split(NL)[0][len('TITLE: '):]
        want = W0.get(title)
        if want is None:
            L.append('  record %s: the title %s NOT IN THE FILE: NOT CHANGED' % (d[:2], title))
            bad += 1
            continue
        nt, lines = new_page(t, want)
        if nt == t:
            L.append('  record %s, %s: the description ALREADY STANDS' % (d[:2], title))
            continue
        W[d] = nt
        L.append('  record %s, %s: the description lines %s SET ; %d bytes -> %d bytes ; the opening 80: %s' % (
            d[:2], title, lines, len(t.encode('utf-8')), len(nt.encode('utf-8')), want[:80]))
    used = set(io.open(os.path.join(K, d, 'PAGE.txt'), encoding='utf-8').read().split(NL)[0][len('TITLE: '):] for d in names)
    L.append('')
    L.append('### ### **(17)(a) THE PAGE TEXTS: RECORDS %d ; SET %d ; NOT IN THE FILE %d ; THE FILE`S TITLES MATCHED %d OF %d ; THE CONTROL %s ; %s.**' % (
        len(names), len(W), bad, len(used & set(W0)), len(W0), 'AS WANTED' if ctl else 'NOT AS WANTED', 'THE PAGE TEXTS WRITTEN' if write_it else 'DRY, NOTHING WRITTEN'))
    t = NL.join(L) + NL
    guard(t, I, acct)
    for l in L:
        print(l)
    if write_it and ctl and not bad:
        prior = os.path.join(WORK, 'p858')
        for d, nt in sorted(W.items()):
            p = os.path.join(K, d, 'PAGE.txt')
            os.makedirs(os.path.join(prior, d[:2]), exist_ok=True)
            if not os.path.exists(os.path.join(prior, d[:2], 'PAGE.txt')):
                shutil.copyfile(p, os.path.join(prior, d[:2], 'PAGE.txt'))
            with io.open(p + '.tmp', 'w', encoding='utf-8', newline='\n') as fh:
                fh.write(nt)
            os.replace(p + '.tmp', p)
            assert io.open(p, encoding='utf-8', newline='').read() == nt
        with io.open(DESCSB, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(t)
        out('### written: data/b858_descs.txt, %d bytes, sha256 %s ; page texts written %d, each read back equal' % (len(t.encode('utf-8')), sha(t.encode('utf-8'))[:16], len(W)))
    return 0 if ctl and not bad and len(names) == 14 and len(used & set(W0)) == 14 else 1


def tree_hits_worktree(repo, I, acct):
    """{file: {kind: [lines]}} over the tracked files of the working tree, the kinds host_folder and previous_name"""
    _r, ls = git(repo, 'ls-files')
    H = {}
    for f in [x for x in ls.split(NL) if x]:
        p = os.path.join(repo, f)
        if not os.path.isfile(p):
            continue
        b = open(p, 'rb').read()
        if b'\0' in b[:8000]:
            continue
        K = REC.scan_text(b.decode('utf-8', 'replace'), I, acct)
        h = {kk: K[kk] for kk in ('host_folder', 'previous_name') if K.get(kk)}
        if h:
            H[f] = h
    return H


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
