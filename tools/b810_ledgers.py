# -*- coding: utf-8 -*-
"""tools/b810_ledgers.py -- b810, (R420)(7), (8): THE TWO LEDGER LINES. [O1], the build from source, the block [O1] (data/b810_texts.txt
:14) whole with the outcome in the words of (R420)(6) (data/b810_ferry.txt :21) and its figures after it, each read from the banks, never
typed: the source runs and the control from data/b810_dispatch_rows.json (each read row's verdict, build minutes, stops, restarts, low and
the job a stopped run ended at), the comparison's foot from data/b810_print_comparison.txt where a run from source completed, and the
kernel's main read at the clone (b969d759, or a descendant of it differing in the one file of (4)(d) alone, where (4)(f) merged). [O2], the
close of the order W-ORD-ZQ-FAMILY by (8), the block [O2] (:15) whole. Each line at OPEN_TRAILS' end with a blank line before it; no dated
line rewritten; no registry row, no source row and no line of a paper ((7)).

Carried from tools/b808_ledgers.py by (R420)(2)(bt) ("the ledger tool") and committed before its run.

  ledgers dry|write   write: OPEN_TRAILS.md in the papers' repository; data/b810_ledgers.txt and .json, each line by its file, line, sha256.
  readback            one ls-remote of the papers' main; each line read by git show of that commit and compared by its sha256;
                      data/b810_ledgers_readback.txt.

No PLACE-papers line is printed but the text appended; the identifiers and the account are counted, never printed; no git write; nothing
fetched but the one ls-remote of readback. A control not as wanted holds the whole write.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import time

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b810_worklist as K   # noqa: E402

ACT, NL, PP = 'b810', '\n', K.PP
EF = 'D:/SIDE-explicit-formula'
TEXTS, TEXTS_SHA = os.path.join(D, 'b810_texts.txt'), 'b23e208253913b50'
FERRY, FERRY_SHA = os.path.join(D, 'b810_ferry.txt'), '1c89bd73f8d3cc34'
PP_PIN = '5ae68516'     # ### the papers' head the ruling read (its scope line); no papers commit at this act before this one
OT = 'OPEN_TRAILS.md'
LBANK, LJSON = os.path.join(D, 'b810_ledgers.txt'), os.path.join(D, 'b810_ledgers.json')
RBANK = os.path.join(D, 'b810_ledgers_readback.txt')
ORDER = 'W-ORD-ZQ-FAMILY'
O1_LINE, O2_LINE, S6_LINE = 14, 15, 21
ENTRY_AT, PLAN_AT = 17716, 20868   # ### [O2]'s own citations of OPEN_TRAILS, read at HEAD
BASE = 'b969d75992918fa9d243051f7f22d823e7976253'
WF = '.github/workflows/build-module.yml'
ROWS = os.path.join(D, 'b810_dispatch_rows.json')
CMP = os.path.join(D, 'b810_print_comparison.txt')
ROUTES = {1: ('[T](2)(ii), the part run again after a stop within the run, the cap 6', '36284676'),
          2: ('[T](2)(i) beside (ii), the closure of the target in topological order four modules at a time, a stopped chunk run again one '
              'module at a time, the cap 6', '0101b09b')}


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def die(msg):
    sys.exit('### %s -- NOTHING WRITTEN' % msg)


def g(repo, *a):
    r = subprocess.run(['git', '-C', repo, *a], capture_output=True)
    return r.stdout.decode('utf-8', 'replace'), r.returncode


def banked(path, want):
    with open(path, 'rb') as f:
        b = f.read()
    if sha(b)[:16] != want or b'\r' in b:
        die('%s IS NOT ITS BANKED BYTES (sha256 %s)' % (os.path.basename(path), sha(b)[:16]))
    return b.decode('utf-8').split(NL)


def sentences(F):
    """(R420)(6)'s three sentences, quoted from the ferry's :21 between their quotation marks, in the order (a), (b), (c)."""
    s = re.findall(r'\(([abc])\) [^"]*?: "([^"]+)"', F[S6_LINE - 1])
    if [k for k, _ in s] != ['a', 'b', 'c']:
        die('(R420)(6)`S THREE SENTENCES NOT READ AT :%d (%s)' % (S6_LINE, [k for k, _ in s]))
    return dict(s)


def runs():
    rows = json.load(open(ROWS, encoding='utf-8'))
    disp = dict((r['n'], r) for r in rows if r.get('kind') == 'dispatch')
    reads = dict((r['n'], r) for r in rows if r.get('kind') == 'read')
    unread = sorted(set(disp) - set(reads))
    return disp, reads, unread


def run_words(n, d, r):
    if d['item'] == 'control':
        return 'the control with the restore on, dispatch %d, run %d: %s, build %.1f min, stops %d, restarts %d, low %s MB' % (
            n, r['run'], r['verdict'], r.get('build_min') or 0, r.get('stops', 0), r.get('restarts_n', 0), r.get('runner_low_mb'))
    if n not in ROUTES:
        die('DISPATCH %d FROM SOURCE HAS NO ROUTE NAMED IN THIS TOOL' % n)
    route, kc = ROUTES[n]
    end = ''
    if r.get('ended_stopped'):
        m = re.search(r'job (\[\d+/\d+\])', r['ended_stopped'][0])
        end = ', ended stopped at the cap at job %s' % (m.group(1) if m else '?')
    return 'dispatch %d, run %d, the restore off, the workflow at kernel %s by route %s: %s, build %.1f min, stops %d, restarts %d%s, low %s MB' % (
        n, r['run'], kc, route, r['verdict'], r.get('build_min') or 0, r.get('stops', 0), r.get('restarts_n', 0), end, r.get('runner_low_mb'))


def comparison():
    if not os.path.exists(CMP):
        return None, []
    t = open(CMP, encoding='utf-8').read()
    foot = [l for l in t.split(NL) if l.startswith('### ### **')]
    if len(foot) != 1:
        die('THE COMPARISON BANK CARRIES %d FEET' % len(foot))
    agree = 'AGREE ON EVERY NAME' in foot[0]
    sec = t.split('## EACH NAME THAT DIFFERS', 1)[1] if '## EACH NAME THAT DIFFERS' in t else ''
    names = re.findall(r'^  [A-Z][A-Z ]+: (\S+)$', sec, re.M)
    return (agree, foot[0]), names


def kernel_main():
    main = g(EF, 'rev-parse', 'main')[0].strip()
    om = g(EF, 'rev-parse', 'refs/remotes/origin/main')[0].strip()
    if main == BASE:
        return main, om, []
    anc = g(EF, 'merge-base', '--is-ancestor', BASE, main)[1] == 0
    files = [x for x in g(EF, 'diff', '--name-only', BASE, main)[0].split(NL) if x]
    return main, om, files if anc else ['NOT A DESCENDANT OF b969d759']


def compose(L, F):
    S = sentences(F)
    disp, reads, unread = runs()
    src = [n for n in sorted(reads) if disp[n]['item'] == 'source']
    ctl = [n for n in sorted(reads) if disp[n]['item'] == 'control']
    done = [n for n in src if reads[n]['verdict'] == 'KERNEL']
    cmpr, names = comparison()
    main, om, files = kernel_main()
    if done and cmpr is None:
        die('A RUN FROM SOURCE COMPLETED AND NO COMPARISON BANK STANDS')
    if done and cmpr[0]:
        key, sent, tail = 'a', S['a'], ''
    elif done:
        key, sent, tail = 'b', S['b'], ' The names: %s.' % ', '.join(names)
    else:
        key, sent, tail = 'c', S['c'], ''
    figs = '; '.join(run_words(n, disp[n], reads[n]) for n in src + ctl)
    if unread:
        figs += '; dispatched and not read at this line: %s' % ', '.join('dispatch %d' % n for n in unread)
    merged = (' The workflow\'s edit merged on the kernel\'s main at %s, which differs from b969d759 in %s alone; no tag cut and none moved, v0.60 at b969d759.'
              % (main[:8], WF) if main != BASE else
              ' The kernel\'s main not moved, at b969d759; the branch push-b810-source stands at %s, named in the closing; no tag cut and none moved.'
              % g(EF, 'rev-parse', 'push-b810-source')[0].strip()[:8])
    line1 = (L[O1_LINE - 1] + ' The outcome, in the words of (R420)(6)(%s): "%s"%s The runs: %s.%s' % (key, sent, tail, figs, merged))
    line2 = L[O2_LINE - 1]
    facts = dict(key=key, src=src, ctl=ctl, done=done, unread=unread, cmp=cmpr, names=names, main=main, origin_main=om, files=files,
                 ctl_kernel=any(reads[n]['verdict'] == 'KERNEL' for n in ctl))
    return line1, line2, facts


def ids():
    import b779_address_scan as SC
    import project_set as PS
    return [x for x in (SC.author_name(), SC.author_orcid(), SC.previous_address(), SC.previous_username(), PS.owner()) if x]


def ledgers(mode):
    import card as C
    import hostmask as HM
    import orders as O
    L = banked(TEXTS, TEXTS_SHA)
    F = banked(FERRY, FERRY_SHA)
    line1, line2, fx = compose(L, F)
    lines = [('O1', line1), ('O2', line2)]
    pp_head = g(PP, 'rev-parse', 'HEAD')[0].strip()
    origin = g(PP, 'rev-parse', 'origin/main')[0].strip()
    branch = g(PP, 'rev-parse', '--abbrev-ref', 'HEAD')[0].strip()
    base_o, rc = g(PP, 'show', 'HEAD:%s' % OT)
    if rc != 0:
        die('%s ABSENT AT THE PAPERS` HEAD' % OT)
    work_o = open(os.path.join(PP, OT), 'rb').read()
    OL = base_o.split(NL)
    new_o = base_o + NL + line1 + NL + NL + line2 + NL
    NO = new_o.split(NL)
    ob, oa = dict(O.read(OL)), dict(O.read(NO))
    moved = sorted(n for n in set(ob) | set(oa) if (ob.get(n) or {}).get('status') != (oa.get(n) or {}).get('status'))
    n1 = sorted(set(re.findall(r'W-ORD-[A-Z0-9]+(?:-[A-Z0-9]+)*', line1)))
    n2 = sorted(set(re.findall(r'W-ORD-[A-Z0-9]+(?:-[A-Z0-9]+)*', line2)))
    p_ord = sum(1 for l in OL if 'W-ORD-NO-SUCH-ORDER-PLANTED' in l)
    first = next((i + 1 for i, l in enumerate(OL) if ORDER in l), 0)
    plan_ok = len(OL) >= PLAN_AT and ORDER in OL[PLAN_AT - 1] and 'PLANNED' in OL[PLAN_AT - 1]
    named = ['data/b810_source_build.txt'] + (['data/b810_print_comparison.txt'] if fx['done'] else [])
    rel_banks = [(p, g(RELAY, 'cat-file', '-e', 'HEAD:%s' % p)[1] == 0) for p in named]
    ahead = [(p, g(RELAY, 'cat-file', '-e', 'HEAD:%s' % p)[1] == 0) for p in ('data/b810_closing.txt',)]
    tag_peel = g(EF, 'rev-parse', 'v0.60^{}')[0].strip()
    main_ok = fx['main'] == BASE or fx['files'] == [WF]
    pushed_ok = fx['main'] == fx['origin_main']
    merge_ok = fx['main'] == BASE or (bool(fx['done']) and fx['cmp'] is not None and fx['cmp'][0] and fx['ctl_kernel'])
    I = ids()
    both = line1 + NL + line2 + NL
    low = both.lower()
    idn = sum(low.count(x.lower()) for x in I) + low.count('github.com/')
    sc = C.screens()
    scr = sum(len(v) for v in C.screen_lines([line1, line2], sc).values())
    ctl = [('the texts bank at its banked bytes (sha256 %s): [O1] at :%d, [O2] at :%d opening "%s CLOSED,"' % (TEXTS_SHA, O1_LINE, O2_LINE, ORDER),
            L[O1_LINE - 1].startswith('[O1] THE BUILD OF SIDE-explicit-formula FROM ITS SOURCE') and L[O2_LINE - 1].startswith('[O2] %s CLOSED,' % ORDER)),
           ('the ferry at its banked bytes (sha256 %s): (R420)(6)`s three sentences at :%d ; the outcome read (%s)' % (FERRY_SHA, S6_LINE, fx['key']), True),
           ('the runs read: from source %s, completed %s ; the control %s ; unread %s' % (fx['src'], fx['done'], fx['ctl'], fx['unread'] or 'none'),
            bool(fx['src'])),
           ('the comparison: %s ; the names that differ %d' % ((fx['cmp'][1][:120] if fx['cmp'] else 'NO BANK (no run from source completed)'), len(fx['names'])),
            (fx['cmp'] is None) == (not fx['done']) and (fx['cmp'] is None or fx['cmp'][0] == (not fx['names']))),
           ('the kernel`s main %s, its origin/main %s ; the files it differs in from b969d759: %s ; v0.60 peeled %s' % (
               fx['main'][:8], fx['origin_main'][:8], fx['files'] or 'none', tag_peel[:8]),
            main_ok and pushed_ok and tag_peel == BASE),
           ('(4)(f): main moved only where a run from source completed, the prints agree and the control read KERNEL', merge_ok),
           ('the banks [O1] names committed at the relay`s HEAD: %s ; named ahead, written at the close: %s' % (
               ', '.join('%s %s' % (p, 'YES' if ok else 'NO') for p, ok in rel_banks), ', '.join('%s %s' % (p, 'NOT YET' if not ok else 'STANDS') for p, ok in ahead)),
            all(ok for _p, ok in rel_banks)),
           ('[O2]`s citations at HEAD: the first line naming %s :%d (wanted :%d) ; :%d its plan' % (ORDER, first, ENTRY_AT, PLAN_AT), first == ENTRY_AT and plan_ok),
           ('the papers on main at %s, origin/main %s, the ruling`s %s (no papers commit before this one)' % (pp_head[:8], origin[:8], PP_PIN),
            branch == 'main' and pp_head.startswith(PP_PIN) and origin.startswith(PP_PIN)),
           ('OPEN_TRAILS` working file its bytes at HEAD, no carriage return, a final line end',
            work_o == base_o.encode('utf-8') and b'\r' not in work_o and base_o.endswith(NL)),
           ('each line enters absent from OPEN_TRAILS at HEAD, and once after the write',
            all(base_o.count(x) == 0 and new_o.count(x) == 1 for _k, x in lines)),
           ('the orders [O1] names: %s (wanted none) ; [O2]: %s (wanted %s alone)' % (n1 or 'none', n2 or 'none', ORDER), n1 == [] and n2 == [ORDER]),
           ('PLANTED: an order no line names counts 0 in OPEN_TRAILS (%d)' % p_ord, p_ord == 0),
           ('the orders by tools/standing/orders.py`s rule: at HEAD %d, after the write %d ; moved %s ; %s %s before, %s after' % (
               len(ob), len(oa), moved or 'none', ORDER, (ob.get(ORDER) or {}).get('status'), (oa.get(ORDER) or {}).get('status')),
            moved == [ORDER] and set(oa) == set(ob) and (ob.get(ORDER) or {}).get('status') == 'OPEN' and (oa.get(ORDER) or {}).get('status') == 'CLOSED'),
           ('the lines` backticks paired (%d, %d)' % (line1.count('`'), line2.count('`')), line1.count('`') % 2 == 0 and line2.count('`') % 2 == 0),
           ('OPEN_TRAILS` bytes at HEAD a prefix of the new bytes (%d to %d lines)' % (len(OL) - 1, len(NO) - 1), new_o.startswith(base_o)),
           ('the author`s identifiers, the account and a host`s address in the lines: %d (%d read, never printed)' % (idn, len(I)), idn == 0 and len(I) >= 4),
           ('the card`s screens over the lines: %d ; the [Q] word %s' % (scr, sc['word_read']), scr == 0 and sc['word_read'] == 'READ'),
           ('the host forms in the lines: %d' % HM.count(both), HM.count(both) == 0)]
    ok = all(o for _w, o in ctl)
    P = ['%s -- (R420)(7), (8): THE TWO LEDGER LINES [O1] AND [O2], READ %s by tools/b810_ledgers.py %s; the papers` repository at HEAD %s' % (
             ACT, utc(), mode, pp_head[:8]),
         '### [O1]: the block [O1] (data/b810_texts.txt :%d) whole, the outcome in (R420)(6)`s words (data/b810_ferry.txt :%d) and its figures after' % (O1_LINE, S6_LINE),
         '### it, read from the banks; [O2]: the block [O2] (:%d) whole. Each at OPEN_TRAILS` end, a blank line before it. No folder, file name or' % O2_LINE,
         '### path of the author`s. No registry row, no source row and no line of a paper ((7)).', '',
         '## THE CONTROLS']
    P += ['  %-160s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    P += ['', '### ### **(7) [O1] AND [O2] 2 OF 2, THE OUTCOME (6)(%s), %s %s AFTER THEM ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
        fx['key'], ORDER, (oa.get(ORDER) or {}).get('status'), sum(1 for _w, o in ctl if o), len(ctl),
        ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD')]
    print(NL.join(P))
    print('')
    print('## THE TEXT TO BE SET (OPEN_TRAILS.md)')
    for _k, x in lines:
        print('    ' + x)
    if mode == 'dry':
        return 0 if ok else 1
    if not ok:
        die('A CONTROL NOT AS WANTED')
    for p in (LBANK, LJSON):
        if os.path.exists(p):
            die('%s STANDS ALREADY' % os.path.basename(p))
    p = os.path.join(PP, OT)
    data = new_o.encode('utf-8')
    with open(p + '.tmp', 'wb') as f:
        f.write(data)
    os.replace(p + '.tmp', p)
    if open(p, 'rb').read() != data:
        die('%s: THE WRITTEN FILE IS NOT THE COMPOSED BYTES (THE PAPERS` FILE WRITTEN; READ IT)' % OT)
    led = [dict(key=k, file=OT, line=NO.index(x, len(OL) - 1) + 1, sha256=sha(x)) for k, x in lines]
    LP = P + ['', '## THE LINES WRITTEN: key | file | line | sha256 of the text']
    LP += ['  [%s] | %s | :%d | %s' % (r['key'], r['file'], r['line'], r['sha256'][:16]) for r in led]
    LP += ['', '## THE TEXT SET'] + ['    ' + x for _k, x in lines]
    LP += ['', '### ### **WRITTEN: OPEN_TRAILS %d TO %d LINES, sha256 %s ; TEXTS 2 OF 2.**' % (len(OL) - 1, len(NO) - 1, sha(new_o)[:16])]
    out = NL.join(LP) + NL
    if sum(out.lower().count(x.lower()) for x in I) or HM.count(out) or sum(len(v) for v in C.screen_lines(out.split(NL), sc).values()):
        die('AN IDENTIFIER, A HOST FORM OR A SCREENED LINE IN THE BANK (THE PAPERS` FILE WRITTEN; READ IT)')
    body = json.dumps(dict(act=ACT, at=utc(), pp_head=pp_head, outcome=fx['key'], lines=led, trail_sha256=sha(new_o), orders_moved=moved,
                           kernel_main=fx['main'], controls=[[w, o] for w, o in ctl]), ensure_ascii=False, indent=1) + NL
    with open(LBANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(out)
    with open(LJSON, 'x', encoding='utf-8', newline='\n') as f:
        f.write(body)
    print('')
    print(NL.join(LP[len(P):]))
    print('written OPEN_TRAILS.md in the papers` repository; data/b810_ledgers.txt and .json')
    return 0


def readback():
    if os.path.exists(RBANK):
        die('%s STANDS ALREADY' % os.path.basename(RBANK))
    j = json.load(open(LJSON, encoding='utf-8'))
    r = subprocess.run(['git', '-C', PP, 'ls-remote', 'origin', 'refs/heads/main'], capture_output=True)
    tip = (r.stdout.decode().split() or [''])[0]
    head = g(PP, 'rev-parse', 'HEAD')[0].strip()
    P = ['%s -- (R420)(7): THE TWO LEDGER LINES READ BACK AT THE PAPERS` REMOTE (%s, tools/b810_ledgers.py readback, read only but this bank)' % (ACT, utc()),
         '### one ls-remote of the papers` main: %s ; each line read by git show of that commit, compared with its sha256 in data/b810_ledgers.json' % tip[:8], '']
    eq = 0
    L = g(PP, 'show', '%s:%s' % (tip, OT))[0].split(NL) if tip else []
    for x in j['lines']:
        ok = 1 <= x['line'] <= len(L) and sha(L[x['line'] - 1]) == x['sha256']
        eq += ok
        P.append('  [%s] | %s | :%d | %s' % (x['key'], x['file'], x['line'], 'EQUAL AT THE REMOTE' if ok else 'NOT EQUAL AT THE REMOTE'))
    P += ['', '### ### **READ BACK AT THE REMOTE MAIN %s: %d OF %d EQUAL ; THE TIP THE ACT PUSHED %s.**' % (tip[:8], eq, len(j['lines']),
                                                                                                    'YES' if tip and tip == head else 'NO')]
    out = NL.join(P) + NL
    print(out, end='')
    with open(RBANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(out)
    return 0 if eq == len(j['lines']) else 1


def main(argv):
    if len(argv) == 2 and argv[0] == 'ledgers' and argv[1] in ('dry', 'write'):
        return ledgers(argv[1])
    if argv == ['readback']:
        return readback()
    sys.exit('usage: tools/b810_ledgers.py ledgers dry|write | readback')


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
