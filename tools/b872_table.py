# -*- coding: utf-8 -*-
"""tools/b872_table.py -- b872, (R482)(17): THE TABLE OF WHAT IS DEPOSITED BESIDE WHAT STANDS SINCE, MADE A TRACKED TOOL.

The reader b865 drew its table with (scratch table864.py, b865 defects (j); [C] (nj)), committed here with its act read from
data/act_current.json and nothing else changed in what it reads or how it reads it.

WHAT IT READS: data/b860_deposited.txt (the deposited side, alone); for a kernel, its tags at its remote by one ls-remote of the clone's
origin (no credential sent, nothing of the url printed); for a paper, its editions inside the gated repository at its head (git ls-tree and
git show, read alone); the monograph's file there and its log since MONO_BASE; the commit banks data/b862_commits*.json onward for the act
that cut each tag; each act's data/<act>_safe.txt for the act that entered each edition. Nothing is fetched, nothing pushed, no
repository written, nothing asked of Zenodo, no line of data/b860_deposited.txt changed.

WHAT IT WRITES, mode `run` alone: data/<act>_deposited_beside_inside.txt, the table (mode x); and data/<act>_table.txt, its yield set
beside a table named by --beside (default data/b871_deposited_beside_inside.txt, set at b872 by (R482)(17)), row by row, EQUAL or DIFFERS with each row that differs,
its foot in the form tools/b872_ledgerlines.py fixes (FOOT_TABLE). THE COMPARISON reads each row's block (its head, DEPOSITED, STANDS
SINCE, BETWEEN and THE ROW lines) after one normalisation printed in the bank: an act's attribution "by this act bNNN" read as "by bNNN"
and "(this act)" read as "(an act)", the act of the run being another than the act of the table beside it.

  python -X utf8 -u tools/b872_table.py run [--beside data/<act>_deposited_beside_inside.txt]
  python -X utf8 -u tools/b872_table.py dry      the table printed, nothing written
"""
import glob
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
KROOT = os.path.dirname(RELAY)
GATED = os.path.join(KROOT, 'Leveled-Foundations-Safe')
NL = '\n'
ACT = json.load(io.open(os.path.join(D, 'act_current.json'), encoding='utf-8'))['act']
MONO_BASE = 'f35f3f15'   # ### the gated head before b865 entered its three editions, the base b865's table read the monograph's log from
sys.path.insert(0, T)
import b872_ledgerlines as LL   # noqa: E402


def git(repo, *a):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True)
    return r.returncode, r.stdout.decode('utf-8', 'replace')


def vkey(t):
    return tuple(int(x) for x in re.findall(r'\d+', t))


def draw():
    src = io.open(os.path.join(D, 'b860_deposited.txt'), encoding='utf-8').read().split(NL)
    rows, cur = [], None
    for l in src:
        m = re.match(r'^## (\d\d) (.+), (KERNEL|PAPER|MONOGRAPH)$', l)
        if m:
            cur = {'n': m.group(1), 'head': m.group(2), 'kind': m.group(3), 'lines': []}
            rows.append(cur)
            continue
        if cur is not None and l.startswith('  '):
            cur['lines'].append(l.strip())
    CUT = {}
    for f in sorted(glob.glob(os.path.join(D, 'b8[6-9][0-9]_commits*.json'))):
        act = os.path.basename(f)[:4]
        if int(act[1:]) < 862:
            continue
        t = io.open(f, encoding='utf-8').read()
        for k, v in re.findall(r'"(SIDE-[a-z0-9-]+)"[^{}]*?"(?:tag|new_tag|next)"\s*:\s*"(v[\d.]+)"', t):
            CUT.setdefault((k, v), act)
        for k, v in re.findall(r'"kernel"\s*:\s*"(SIDE-[a-z0-9-]+)"[^{}]*?"tag"\s*:\s*"(v[\d.]+)"', t):
            CUT.setdefault((k, v), act)
    SAFES = [(os.path.basename(f)[:4], io.open(f, encoding='utf-8').read()) for f in sorted(glob.glob(os.path.join(D, 'b8[6-9][0-9]_safe.txt')))]
    rc, ghead = git(GATED, 'rev-parse', '--short=8', 'HEAD')
    ghead = ghead.strip()
    rc, tree = git(GATED, 'ls-tree', '--name-only', 'HEAD')
    gfiles = [x for x in tree.split(NL) if x]
    out = []
    P = out.append
    P('%s -- (R482)(17): THE TABLE OF WHAT IS DEPOSITED BESIDE WHAT STANDS SINCE, ONE ROW A RECORD OF data/b860_deposited.txt IN ITS ORDER (tools/b872_table.py, %s)' % (ACT, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
    P('')
    P('### THE DEPOSITED SIDE from data/b860_deposited.txt alone (the edition or the tag, and the identifier); nothing asked of Zenodo. THE OTHER')
    P('### SIDE read at this act: a kernel`s tags at its remote (one ls-remote of the clone`s origin, no credential sent), the newest with its commit,')
    P('### and the deposited tag at the commit the bank gives; a paper`s edition inside the gated repository at its head %s, with its digest.' % ghead)
    P('### AS DEPOSITED where the two sides are one; AHEAD where they differ, each tag or edition between named in order beside the act that wrote')
    P('### it (a tag`s act read from the commit banks of b862 on). This table writes nothing to a paper, a kernel, the gate or Zenodo, and')
    P('### changes no line of data/b860_deposited.txt, which stays the bank of what is deposited.')
    P('')
    cnt = {'AS DEPOSITED': 0, 'AHEAD': 0, 'NOT READ': 0}
    moved_papers = []
    for r in rows:
        vline = next((x for x in r['lines'] if x.startswith('version ')), '')
        ver = re.search(r'version (\S+)', vline).group(1)
        ident = re.search(r'identifier (\S+)', vline).group(1)
        P('## %s %s, %s' % (r['n'], r['head'], r['kind']))
        P('  DEPOSITED: %s ; identifier %s' % (ver, ident))
        word = 'NOT READ'
        if r['kind'] == 'KERNEL':
            k = r['head'].split(' ')[0]
            dc = re.search(r'beside the bank`s commit ([0-9a-f]{7,40})', ' '.join(r['lines']))
            dcommit = dc.group(1) if dc else None
            rc, ls = git(os.path.join(KROOT, k), 'ls-remote', '--tags', 'origin')
            tags = {}
            for l in ls.split(NL):
                if not l.strip():
                    continue
                h, ref = l.split('\t')
                name = ref[len('refs/tags/'):]
                if name.endswith('^{}'):
                    tags[name[:-3]] = h
                else:
                    tags.setdefault(name, h)
            if rc != 0 or not tags:
                P('  STANDS SINCE: the remote not read (ls-remote exit %d)' % rc)
            else:
                vt = sorted([t for t in tags if re.match(r'^v[\d.]+$', t)], key=vkey)
                newest = vt[-1]
                dep_at = tags.get(ver, '')[:12]
                P('  STANDS SINCE: the newest tag %s at %s ; the deposited tag %s at %s, beside the bank`s commit %s: %s' % (
                    newest, tags[newest][:12], ver, dep_at or 'NOT LISTED', dcommit, 'THE SAME' if dep_at and dcommit and dep_at.startswith(dcommit[:min(len(dcommit), 12)]) else 'DIFFERS'))
                between = [t for t in vt if vkey(t) > vkey(ver)]
                if between:
                    word = 'AHEAD'
                    DEP = {(re.match(r'^(SIDE-[a-z0-9-]+) (v[\d.]+)$', x['head']) or re.match('()()', '')).groups() for x in rows if x['kind'] == 'KERNEL'}
                    P('  BETWEEN, IN ORDER: ' + ' ; '.join('%s at %s (%s)' % (t, tags[t][:12], CUT.get((k, t), 'itself a deposited tag, record %s of the bank' % next(x['n'] for x in rows if x['head'] == '%s %s' % (k, t)) if (k, t) in DEP else 'an act before b862')) for t in between))
                else:
                    word = 'AS DEPOSITED'
        elif r['kind'] == 'PAPER':
            fl = next((x for x in r['lines'] if x.startswith('the file inside the gate')), '')
            m = re.search(r': (\S+\.md) ; (\d+) bytes ; sha256 ([0-9a-f]{16})', fl)
            fname, dsha = m.group(1), m.group(3)
            stem = re.sub(r'_v\d+(_\d+)*\.md$', '', fname)
            eds = sorted([g for g in gfiles if re.sub(r'_v\d+(_\d+)*\.md$', '', g) == stem and g.endswith('.md')], key=vkey)
            if not eds:
                P('  STANDS SINCE: no edition of the stem inside at %s' % ghead)
            else:
                top = eds[-1]
                b = subprocess.run(['git', '-C', GATED, 'show', 'HEAD:' + top], capture_output=True).stdout
                sha = hashlib.sha256(b).hexdigest()[:16]
                P('  STANDS SINCE: inside at %s the edition %s ; %d bytes ; sha256 %s' % (ghead, top, len(b), sha))
                if top == fname:
                    word = 'AS DEPOSITED' if sha == dsha else 'AHEAD'
                    P('  the deposited file at the head: %s' % ('THE SAME' if sha == dsha else 'ITS DIGEST MOVED'))
                else:
                    word = 'AHEAD'
                    # ### b872 mend after its dry of 19:58:58Z: an entry removes its predecessor from the tree, so the editions between are
                    # ### read from every file of the stem added in the gated history to HEAD, not from HEAD's tree alone (row 21 named
                    # ### v3.25 and not v3.24, entered at b864)
                    rc_a, la = git(GATED, 'log', '--no-renames', '--diff-filter=A', '--format=', '--name-only', 'HEAD')   # ### an entry reads as a rename (R098) without --no-renames
                    hist = sorted(set(g for g in la.split() if g.endswith('.md') and re.sub(r'_v\d+(_\d+)*\.md$', '', g) == stem), key=vkey)
                    betw = [g for g in hist if vkey(g) > vkey(fname) and vkey(g) <= vkey(top)]

                    def by(g):
                        rc, lg = git(GATED, 'log', '--format=%h', '--diff-filter=A', 'HEAD', '--', g)
                        h = (lg.split() or [''])[0][:7]
                        acts = [a for a, s in SAFES if h and h in s]
                        return ('entered at the gated %s, by %s (data/%s_safe.txt)' % (h, acts[0], acts[0])) if acts else 'entered at the gated %s, the act not read' % h
                    P('  BETWEEN, IN ORDER: ' + ' ; '.join('%s (%s)' % (g, by(g)) for g in betw))
                    moved_papers.append('%s (%s)' % (r['head'].split(':')[0], {1: 'one edition past', 2: 'two editions past', 3: 'three editions past'}.get(len(betw), '%d editions past' % len(betw))))
        else:
            fl = r['lines'][1] if len(r['lines']) > 1 else ''
            mf = re.match(r'(\S+\.md) ; (\d+) bytes', fl)
            mfile = mf.group(1) if mf else ''
            b = subprocess.run(['git', '-C', GATED, 'show', 'HEAD:' + mfile], capture_output=True).stdout if mfile else b''
            rc, lg = git(GATED, 'log', '--format=%h', MONO_BASE + '..HEAD', '--', mfile) if mfile else (1, '')
            P('  STANDS SINCE: the monograph`s file %s inside at %s, %s since %s ; sha256 %s' % (
                mfile, ghead, 'UNCHANGED' if not lg.strip() else 'CHANGED', MONO_BASE, hashlib.sha256(b).hexdigest()[:16] if b else 'NOT READ'))
            P('  OF THE COPIES IT HOLDS, THE PAPERS SINCE MOVED: ' + (' ; '.join(moved_papers) if moved_papers else 'none') +
              ' -- each past the edition deposited by the count beside it, inside the gate (an act); the monograph`s own text not changed')
            word = 'AS DEPOSITED' if not lg.strip() else 'AHEAD'
        cnt[word] += 1
        P('  THE ROW: %s' % word)
        P('')
    P('### ### **THE TABLE: ROWS %d ; AS DEPOSITED %d ; AHEAD %d ; NOT READ %d ; NOTHING SENT TO ZENODO.**' % (len(rows), cnt['AS DEPOSITED'], cnt['AHEAD'], cnt['NOT READ']))
    return out, len(rows)


def norm(l):
    return re.sub(r'by this act (b\d{3})', r'by \1', l).replace('(this act)', '(an act)')


def blocks(lines):
    out, cur = {}, None
    for l in lines:
        m = re.match(r'^## (\d\d) ', l)
        if m:
            cur = m.group(1)
            out[cur] = [l]
        elif cur and l.startswith('  '):
            out[cur].append(norm(l.rstrip()))
        elif cur and not l.strip():
            cur = None
    return out


def main(argv):
    mode = argv[0] if argv else ''
    if mode not in ('run', 'dry'):
        sys.exit(__doc__)
    beside = argv[argv.index('--beside') + 1] if '--beside' in argv else 'data/b871_deposited_beside_inside.txt'   # ### b872: (R482)(17), b871's table
    out, n = draw()
    print(NL.join(out))
    if mode == 'dry':
        print('DRY, NOTHING WRITTEN')
        return 0
    tb = os.path.join(D, '%s_deposited_beside_inside.txt' % ACT)
    if os.path.exists(tb):
        # ### b872 mend (20:08Z): the run of 20:06:32Z wrote the table and stopped at the comparison (FOOT_TABLE absent from the ledger-lines
        # ### tool); a later run reads the table it wrote where the new drawing is the same but for its first line (the time), and writes nothing over it
        old = io.open(tb, encoding='utf-8').read().split(NL)
        new = (NL.join(out) + NL).split(NL)
        if old[1:] != new[1:]:
            sys.exit('### THE TABLE BANK STANDS AND THIS DRAWING DIFFERS FROM IT BEYOND ITS FIRST LINE -- NOTHING WRITTEN')
        print('### THE TABLE BANK STANDS, THIS DRAWING THE SAME BUT FOR ITS FIRST LINE: READ, NOT WRITTEN AGAIN')
        out = old[:-1] if old and old[-1] == '' else old
    else:
        with io.open(tb, 'x', encoding='utf-8', newline=NL) as fh:
            fh.write(NL.join(out) + NL)
    a = blocks(out)
    b = blocks(io.open(os.path.join(RELAY, beside), encoding='utf-8').read().split(NL))
    diff = sorted(set(a) | set(b))
    differ = [k for k in diff if a.get(k) != b.get(k)]
    L = ['%s -- (R482)(17): THE TABLE READER`S YIELD BESIDE %s (tools/b872_table.py run, %s)' % (ACT, beside, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())), '',
         '### the yield: data/%s_deposited_beside_inside.txt, %d rows ; beside it %s, %d rows ; each row`s block compared after the' % (ACT, len(a), beside, len(b)),
         '### normalisation "by this act bNNN" -> "by bNNN" and "(this act)" -> "(an act)" ; the heads, the feet and the times not compared.', '']
    for k in differ:
        L.append('## ROW %s DIFFERS' % k)
        L += ['  THIS RUN : ' + x for x in a.get(k, ['(absent)'])]
        L += ['  BESIDE   : ' + x for x in b.get(k, ['(absent)'])]
    L += ['', LL.FOOT_TABLE.format(rows=len(a), beside=beside, verdict='EQUAL' if not differ else 'DIFFERS AT ROWS ' + ' '.join(differ))]
    with io.open(os.path.join(D, '%s_table.txt' % ACT), 'x', encoding='utf-8', newline=NL) as fh:
        fh.write(NL.join(L) + NL)
    print(NL.join(L))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
