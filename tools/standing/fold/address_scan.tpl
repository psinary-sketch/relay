# -*- coding: utf-8 -*-
"""THE ADDRESS SCAN as a standing template (tools/standing/fold/address_scan.tpl, v1.39.0, (R382)(4) [S1]), served by
tools/standing/fold.py for the act data/act_current.json names or --act: (R332)(9)(i), no new occurrence of the author's name, e-mail address,
previous user.name or ORCID in the new text the act wrote (the commits from the act's bases in relay, PLACE-papers and the sitting's kernels,
each repository's staged set and working tree, the act's untracked banks and tools), counted by place and never printed. THE CONTROLS FIRST:
a planted line carrying each, counted 1 each, and a clean line counted 0. --bank writes data/<act>_address_scan.txt (after the lock, the
post-lock bank). Written from tools/⟪ACT⟫_address_scan.py (b772, [S1]), its act names as tokens outside comments; the notes of the
act-numbered copies stand in their files and in the comments carried here as written. The control of the ruling's N5 reads the act's
ruling by its name; an act whose N5 holds a byline exception overrides that line in its act file.

  python -X utf8 -u tools/standing/fold.py address_scan scan [--bank] [--act bNNN]
"""
import json
import os
import re
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
D = os.path.join(ROOT, 'data')
NL = chr(10)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

import ⟪ACT⟫_worklist as K   # noqa: E402

ACT = '⟪ACT⟫'
PP = K.PP
NOREPLY = 'users.noreply.github.com'


def git(repo, *a):
    return subprocess.run(['git', '-C', repo, *a], capture_output=True, text=True, encoding='utf-8', errors='replace').stdout


def previous_address():
    """the one address of relay's history up to the act's base that is not the noreply form; anything else refuses."""
    seen = set(x.strip().lower() for x in git(ROOT, 'log', '--format=%ae%n%ce', K.PRE_RELAY).split(NL) if x.strip())
    old = sorted(x for x in seen if not x.endswith(NOREPLY) and '@' in x)
    if len(old) != 1:
        sys.exit('### THE HISTORY CARRIES %d ADDRESSES OTHER THAN THE NOREPLY FORM, NOT ONE -- NOTHING READ' % len(old))
    return old[0]


def author_name():
    import b722_llm_line as LL   # ### b739 carry-time repair: the shift named b738_llm_line, which does not exist; b722's read, as b738 read it
    n = (LL.monograph()[5] or '').strip()
    if len(n) < 4:
        sys.exit('### THE BYLINE NOT READ -- NOTHING READ')
    return n


ORCID_FILE = 'day1/A_Place_to_Stand.md'   # ### b739: the monograph, at the act's base; the form is the ORCID's own, sixteen digits in four groups
ORCID_FORM = re.compile(r'(?<![0-9-])[0-9]{4}-[0-9]{4}-[0-9]{4}-[0-9]{3}[0-9X](?![0-9-])')


def author_orcid():
    """### b739, (R349)(2)(v): the one ORCID the monograph's text carries, read at the act's base; anything but one refuses."""
    found = sorted(set(ORCID_FORM.findall(git(PP, 'show', '%s:%s' % (K.PRE_PP, ORCID_FILE)))))
    if len(found) != 1:
        sys.exit('### THE MONOGRAPH CARRIES %d ORCIDS, NOT ONE -- NOTHING READ' % len(found))
    return found[0]


USERNAME_REF = '91cb997e~1'   # ### b738: 30c0b3c8, the last relay commit before b737's step zero (b737's act_current, 91cb997e)


def previous_username():
    """### b739, the author's word: the previous user.name, the author field of USERNAME_REF; refuses when it is unset or the login."""
    n = git(ROOT, 'log', '-1', '--format=%an', USERNAME_REF).strip()
    login = subprocess.run(['gh', 'api', 'user', '--jq', '.login'], capture_output=True, text=True, encoding='utf-8', errors='replace').stdout.strip()
    if len(n) < 2 or n == login:
        sys.exit('### THE PREVIOUS user.name NOT READ (unset, or the account login) -- NOTHING READ')
    return n


def count(text, needle):
    return text.lower().count(needle.lower())


def added(diff):
    """the lines a diff adds, less any it removes verbatim: a line the diff shows moved is no new occurrence (b739 [88]: a byline standing once at HEAD and once after, shown - and +)."""
    gone, out = {}, []
    for l in diff.split(NL):
        if l.startswith('-') and not l.startswith('---'):
            gone[l[1:]] = gone.get(l[1:], 0) + 1
    for l in diff.split(NL):
        if l.startswith('+') and not l.startswith('+++'):
            if gone.get(l[1:], 0):
                gone[l[1:]] -= 1
            else:
                out.append(l[1:])
    return NL.join(out)


SITTING_REPOS = (('D:/SIDE-explicit-formula', 'SIDE-explicit-formula zq-b730', 'main..zq-b730'),)   # ### (R348)(3): b738's one kernel branch, by its ref, read at b739 where no kernel is written; b737 defect (p): its commits land in this repository, so the scan reads each at the commit
if os.path.exists(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', '⟪ACT⟫_kernel_bases.json')):   # ### (R350)(4) as the author amended it: the kernels the sitting writes, from each one's main at the sitting's head
    SITTING_REPOS += tuple(('D:/' + k_, k_, b_ + '..HEAD') for k_, b_ in sorted(json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', '⟪ACT⟫_kernel_bases.json'), encoding='utf-8')).items()))   # ### b766, (R376)(3): to HEAD, the checked-out push-b766-* branch whose commits stand before main moves (b745's '..main' read them only after)
BYLINE_FILE = 'day1/ONE_PAGE_PROOF_v2_0.md'   # ### b764's page, the file its (R374)(6) carried a byline into (b764's scan, carried here with its names shifted by one act). b764 defect (d), [K2] of (R374)(5): (R374)'s N5 read "beyond a byline, and this act writes no byline", so no file was excepted at b764. b766 step zero: (R376)'s N5, at the line of the act's ferry bank N5_AT reads at run time, reads "beyond a byline, the copies of the papers in the repository of (7) carrying theirs as written"; this act writes no paper in the repositories this scan reads ((R376)(12), N3) and the copies stand in the repository of (7), which it does not read, so no file is excepted at b766 either (BYLINE_FILES below). b767 step zero (this note set back from the carry's shift): (R377)'s N5 reads "beyond a byline, the copies of the papers in that repository carrying theirs as written", that repository the Project's, which this scan does not read, and (R377)(11) writes no sentence of a paper, so no file is excepted at b767 either. b768 step zero (this note set back from the carry's shift): (R378)'s N5 reads the same words at its line N5_AT, and (R378)(12) writes no sentence of a paper, so no file is excepted at b768 either. b769 step zero: (R379)'s N5, at its line N5_AT, reads "beyond a byline, the copies of the papers in the Project's repository carrying theirs as written", naming by its name the repository (R378) called "that repository", which this scan does not read, and (R379)(12) writes no sentence of a paper, so no file is excepted at b769 either. b770 step zero (this note set back from the carry's shift): (R380)'s N5 reads the same words at its line N5_AT (:124), and (R380)(12) writes no sentence of a paper, so no file is excepted at b770 either. b771 step zero: (R381)'s N5 (data/b771_ferry.txt :54) names branches and kernels alone and holds no byline exception; its identifier rule stands in (R381)(10) with none, and (R381) writes no sentence of a paper, so no file is excepted at b771 either


def ruling_byline(act='⟪ACT⟫'):
    """### b765, (R375)(6), the fault set of tools/standing/ v1.35.2 (b762 (e), carried): (the ruling's name, whether its N5 holds the
    byline exception), read at run time from the act's own ferry bank (data/<act>_ferry.txt: 'RULING (Rnnn) BEGIN', and the text after '(N5)'
    on the line carrying it). The heading and BYLINE_FILES were constants the carry shifted, so each act's scan named the previous ruling's
    exception under its own ruling's name until the seat set it by hand (b764 at 19:12:57Z, b765 at 13:02Z)."""
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', '%s_ferry.txt' % act)
    t = open(p, encoding='utf-8', errors='replace').read() if os.path.exists(p) else ''
    m = re.search(r'RULING \((R\d+)\) BEGIN', t)
    return (m.group(1) if m else 'THE RULING (its ferry bank unread)'), n5_holds(t)


N5_BYLINE = re.compile(r"beyond (?:a|the edition['’]s) byline")


def n5_holds(t):
    """### b760 defect (f): whether a ferry's N5 holds the byline exception, the text after '(N5)' on its line reading "beyond a byline" ((R369)'s
    and CLAUDE.md's wording) or "beyond the edition's byline" ((R370)'s, data/b760_ferry.txt :53). The first form alone read (R370)'s N5 as holding
    none, and the one-call tool refused v2.5.0's commit on the byline and two self-citations N5 excepts (2026-11-18T10:26:17Z). (⟪PRUL⟫)'s N5
    (its line N5_AT, read from the act's ferry bank at run time) carries the first form."""
    return any(N5_BYLINE.search(l[l.find('(N5)'):]) for l in t.split(NL) if '(N5)' in l)


N5_NONE = re.compile(r"this act writes no byline|the copies of the papers in the repository of \(7\) carrying theirs as written"
                     r"|the copies of the papers in that repository carrying theirs as written"
                     r"|the copies of the papers in the Project['’]s repository carrying theirs as written")   # ### b769 step zero: (R379)'s N5 names the Project's repository by its name ((R380)'s the same words). b766 step zero: (R376)'s N5 (data/b766_ferry.txt, the line N5_AT reads) names the Project's repository as "that repository", and the carried pattern read it as naming a byline file, so the control at the foot would fail on this act's own ruling


def n5_writes_none(t):
    """### b764 defect (d): whether a ferry's N5, holding the exception in its words, names no byline the act writes in the repositories this
    scan reads ((R374)'s N5: "beyond a byline, and this act writes no byline"; b765 step zero, (R375)'s N5: "beyond a byline, the copies of
    the papers in the repository of (7) carrying theirs as written", the repository of (7) one this scan does not read; b766 step zero,
    (R376)'s N5, at its line N5_AT: "beyond a byline, the copies of the papers in that repository carrying theirs as written", that
    repository the Project's, which this scan does not read; b769 step zero, (R379)'s N5, at its line N5_AT: "beyond a byline, the copies
    of the papers in the Project's repository carrying theirs as written", the same repository by its name); where it does, no file is
    excepted and every added line counts as any other."""
    return any(N5_NONE.search(l[l.find('(N5)'):]) for l in t.split(NL) if '(N5)' in l)


# ### b764, (R374)(5) [K2], b764 defect (d), b763 (k), b762 (f): THE EXCEPTION'S CLAUSE AND LINE READ FROM THE ACT'S OWN RULING AT RUN TIME.
# ### The scan's exception line and these notes cited N5 by a literal line of the ferry and the fault by a literal letter, each shifted by
# ### the carry one act on: b764's carried form cited that act's ferry at the line b763's N5 held in b763's ferry, and that act's defect by
# ### b763's letter, where b764's N5 opened at another line and its letter for the fault was (d). The clause's line is now read from the
# ### act's ferry bank, the line on which "(N5) " opens the clause, and the bank's exception line names it with no letter;
# ### tools/standing/carry.py (v1.38.11) prints each cite a carry moves by a line or a letter.
N5_CLAUSE = re.compile(r'\(N5\) [a-z]')


def n5_line(t):
    """the line (from 1) of a ferry's text on which "(N5) " opens the clause, None where no line does."""
    return next((i + 1 for i, l in enumerate((t or '').split(NL)) if N5_CLAUSE.search(l)), None)


def exception_head(act, ruling, n5_at, byline_files, has_exc):
    """### b764, (R374)(5) [K2]: the bank's exception line, its clause and line read from the act's ferry bank at run time (n5_line), no
    letter of a defect carried in it."""
    at = ('data/%s_ferry.txt :%d' % (act, n5_at)) if n5_at else ('data/%s_ferry.txt, NO LINE OPENING ITS N5' % act)
    return '## THE EXCEPTION, THE BYLINE UNDER I-23: %s%s' % (
        ('NONE TAKEN: %s`S N5 (%s), READ FROM ITS FERRY BANK AT RUN TIME, HOLDS NO BYLINE EXCEPTION (ITS IDENTIFIER RULE STANDING ELSEWHERE IN THE RULING WITH NONE), SO NO SECTION OF A DIFF IS READ AS A BYLINE`S AND EVERY ADDED LINE COUNTS' % (ruling, at)) if not byline_files and not BYLINE_HELD else
        ('NONE TAKEN: %s`S N5 (%s), READ FROM ITS FERRY BANK AT RUN TIME, HOLDS THE EXCEPTION IN ITS WORDS AND NAMES NO BYLINE THIS ACT WRITES IN '
         'THE REPOSITORIES THIS SCAN READS, SO NO SECTION OF A DIFF IS READ AS A BYLINE`S AND EVERY ADDED LINE COUNTS' % (ruling, at)) if not byline_files else
        ('TAKEN UNDER %s`S N5 (%s) AT %s, NAMED AND NOT COUNTED' % (ruling, at, ', '.join(byline_files))),
        ('' if not has_exc else ':'))


RULING_N5, BYLINE_HELD = ruling_byline()
NO_BYLINE = n5_writes_none(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', '⟪ACT⟫_ferry.txt'),
                                encoding='utf-8', errors='replace').read()) if os.path.exists(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', '⟪ACT⟫_ferry.txt')) else False
N5_AT = n5_line(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', '⟪ACT⟫_ferry.txt'), encoding='utf-8',
                     errors='replace').read()) if os.path.exists(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', '⟪ACT⟫_ferry.txt')) else None
BYLINE_FILES = (BYLINE_FILE,) if BYLINE_HELD and not NO_BYLINE else ()   # ### b764 defect (d), and b766 step zero: none -- (R376)'s N5 names copies in the Project's repository alone ("that repository"), which this scan does not read; each added line counted as any other
# ### b736 defect (r) (the carries shifted it to b737's at b737, b737 defect (n), and again at b738, b738 defect (f)): the (A1) edition carries v0.6's byline at :15 and, until its repair commit, v0.6's quotation of it; named at the bank's exception line
BYLINE_KIND = 'THE [46] BYLINE, EXCEPTED UNDER I-23'
BYLINE_MAX = 3   # ### the byline and two self-citations, one occurrence each: more than three is not the exception


def excepted(kind, x, y, z, o):
    """### b739: a place the byline exception takes: the byline's own kind, no address, each other target within the exception's count."""
    return kind == BYLINE_KIND and x == 0 and y <= BYLINE_MAX and z <= BYLINE_MAX and o <= BYLINE_MAX


def split_byline(diff):
    """### b739: the diff less BYLINE_FILE's section, and that section's added lines."""
    rest, by = [], []
    for sec in ('\n' + diff).split('\ndiff --git '):
        (by if sec.split(NL, 1)[0].endswith(tuple('/' + f_ for f_ in BYLINE_FILES)) else rest).append(sec)
    return '\ndiff --git '.join(rest), added(NL.join(by))


def places():
    """(kind, label, text): the new text the act wrote, by place."""
    out = []
    for repo, name, pre in ((ROOT, 'relay', K.PRE_RELAY), (PP, 'PLACE-papers', K.PRE_PP)) + tuple((r, n, p) for r, n, p in SITTING_REPOS):
        for h in [x for x in git(repo, 'rev-list', '--reverse', pre if '..' in pre else '%s..HEAD' % pre).split(NL) if x.strip()]:
            out.append(('commit fields', '%s %s' % (name, h[:8]), git(repo, 'log', '-1', '--format=%an%n%ae%n%cn%n%ce', h)))
            out.append(('commit message', '%s %s' % (name, h[:8]), git(repo, 'log', '-1', '--format=%B', h)))
            rest, by = split_byline(git(repo, 'show', '--format=', '--no-color', '--no-ext-diff', h))
            out.append(('commit added lines', '%s %s' % (name, h[:8]), added(rest)))
            if by:
                out.append((BYLINE_KIND, '%s %s' % (name, h[:8]), by))
        # ### b748, (R358)(3)(ii): the index read as its own kind (the staged set, HEAD to the index) and the working tree apart (the index to the
        # ### working tree); before, one `git diff HEAD` read both under the working tree's one place per repository, so a staged file moved no count
        rest, by = split_byline(git(repo, 'diff', '--cached', '--no-color', '--no-ext-diff'))
        out.append(('staged added lines', name, added(rest)))
        if by:
            out.append((BYLINE_KIND, name + ' staged', by))
        rest, by = split_byline(git(repo, 'diff', '--no-color', '--no-ext-diff'))
        out.append(('working tree added lines', name, added(rest)))
        if by:
            out.append((BYLINE_KIND, name + ' working tree', by))
    tracked = set(git(ROOT, 'ls-files', '--', 'data/').split(NL))
    for f in sorted(os.listdir(D)):
        p = 'data/' + f
        if f.startswith(ACT + '_') and os.path.isfile(os.path.join(D, f)) and p not in tracked and not f.endswith(('.gz', '.png')):
            out.append(('untracked bank', p, open(os.path.join(D, f), encoding='utf-8', errors='replace').read()))
    # ### b748, (R358)(3)(ii): the act's untracked tools (its own under tools/, its module, a new standing tool), which no kind read before their add
    for p in sorted(x for x in git(ROOT, 'ls-files', '--others', '--exclude-standard', '--', 'tools/').split(NL) if x.strip()):
        b_ = p.split('/')[-1]
        if (b_.startswith(ACT + '_') or p == 'tools/acts/%s.py' % ACT or p.startswith('tools/standing/')) and os.path.isfile(os.path.join(ROOT, *p.split('/'))):
            out.append(('untracked tool', p, open(os.path.join(ROOT, *p.split('/')), encoding='utf-8', errors='replace').read()))
    return out


def scan(*a):
    t0 = time.time()
    addr, name, uname, orcid = previous_address(), author_name(), previous_username(), author_orcid()
    ctl = [('a planted line carrying the address', count('x %s y' % addr, addr) == 1 and count('x %s y' % addr, name) == 0),
           ('a planted line carrying the name', count('x %s y' % name, name) == 1 and count('x %s y' % name, addr) == 0),
           ('a clean line', count('the noreply form ' + NOREPLY, addr) == 0 and count('the noreply form ' + NOREPLY, name) == 0
            and count('the noreply form ' + NOREPLY, uname) == 0)]
    s = 'control %s between %s end %s' % (addr, uname, orcid)   # ### b739: the author's word's control, one string built and dropped in memory
    ctl.append(('the address and the previous user.name, once each', count(s, addr) == 1 and count(s, uname) == 1))
    ctl.append(('a planted line carrying the ORCID', count('x %s y' % orcid, orcid) == 1 and count('x %s y' % orcid, addr) == 0 and count('the noreply form ' + NOREPLY, orcid) == 0))
    ctl.append(('a moved line is not added, a new line and a second copy are', added('-a\n+a\n+b') == 'b' and added('-a\n+a\n+a') == 'a'))
    ctl.append(('the ORCID excepted in the byline alone', all(excepted(k, 0, 0, 0, count(s, orcid)) == (k == BYLINE_KIND)
                                                             for k in (BYLINE_KIND, 'commit added lines', 'commit message', 'untracked bank'))))
    ctl.append(('N5 read in both rulings` wordings (b760 (f))', n5_holds('(N5) x; no new occurrence beyond a byline under I-23')
                and n5_holds("(N5) x; no identifier of the author beyond the edition's byline and two self-citations")
                and not n5_holds('(N5) x; no identifier of the author in anything the act writes') and not n5_holds('(N4) beyond a byline')
                and RULING_N5 == '⟪RUL⟫' and not BYLINE_HELD and not NO_BYLINE and BYLINE_FILES == ()   # ### b771 step zero: (R381)'s N5 holds no byline exception, its identifier rule standing in (R381)(10) with none, so nothing is excepted (the carried form wanted both true)
                and n5_writes_none('(N5) x; beyond a byline, and this act writes no byline') and not n5_writes_none('(N5) x; beyond a byline under I-23')
                and n5_writes_none('(N5) x; beyond a byline, the copies of the papers in the repository of (7) carrying theirs as written')
                and n5_writes_none('(N5) x; beyond a byline, the copies of the papers in that repository carrying theirs as written')
                and n5_writes_none("(N5) x; beyond a byline, the copies of the papers in the Project's repository carrying theirs as written")))   # ### b769 step zero: (R379)'s wording, the Project's repository by its name ((R380)'s the same). b764 defect (d), b766 step zero: (R376)'s N5 (its line N5_AT, read at run time) holds the exception in its words and names copies in the Project's repository alone ("that repository"), so no file is excepted; (R375)'s wording kept in the control beside it
    del s
    L = ['%s -- (R332)(9)(i): NO NEW OCCURRENCE OF THE AUTHOR`S NAME OR E-MAIL ADDRESS (%s)' % (ACT, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())),
         '', '### the previous address read from relay`s history to %s (author and committer e-mails less the noreply form: one address), the' % K.PRE_RELAY[:8],
         '### name from the monograph`s byline at run time, the previous user.name from 30c0b3c8`s author field, the ORCID from the monograph`s head (b739); all held in memory, none printed. New text only: the commits from relay %s and' % K.PRE_RELAY[:8],
         '### PLACE-papers %s to HEAD (fields, messages, added lines), the staged set (HEAD to the index), the working tree`s added lines (the index to the tree), the untracked banks and tools of %s.' % (K.PRE_PP[:8], ACT), '',
         '## THE CONTROLS FIRST']
    L += ['  %-40s %s' % (w, 'AS WANTED' if ok else 'NOT AS WANTED') for w, ok in ctl]
    if not all(ok for _w, ok in ctl):
        print(NL.join(L))
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING COUNTED')
    P = places()
    by = {}
    exc = []
    na = nn = nu = no = 0
    for kind, label, text in P:
        x, y, z, o = count(text, addr), count(text, name), count(text, uname), count(text, orcid)
        if excepted(kind, x, y, z, o):   # ### b739: named in the bank, not counted; beyond this it counts
            exc.append('  %s: %s: address %d ; name %d ; previous user.name %d ; ORCID %d (at most %d)' % (kind, label, x, y, z, o, BYLINE_MAX))
            continue
        na, nn, nu, no = na + x, nn + y, nu + z, no + o
        k = by.setdefault(kind, [0, 0, 0, 0, 0])
        k[0] += 1
        k[1] += x
        k[2] += y
        k[3] += z
        k[4] += o
    L += ['', '## THE PLACES READ, BY KIND (places ; address ; name ; previous user.name ; ORCID)']
    L += ['  %-28s %4d ; %d ; %d ; %d ; %d' % (k, v[0], v[1], v[2], v[3], v[4]) for k, v in sorted(by.items())]
    hits = sorted(set('%s %s' % (kind, label) for kind, label, text in P if kind != BYLINE_KIND and (count(text, addr) or count(text, name) or count(text, uname) or count(text, orcid))))
    L += ['', '## THE PLACES WITH AN OCCURRENCE (by place, never the text): %s' % ('; '.join(hits) if hits else 'NONE')]
    # ### b765, (R375)(3), tools/standing/ v1.35.4: the repositories whose commits, staged set and working tree this run read, by name; a
    # ### kernel's commit through tools/standing/commit.py wants its kernel named here
    L += ['', '## THE REPOSITORIES READ (commits from their base, the staged set, the working tree): %s' % '; '.join(
        ['relay', 'PLACE-papers'] + [n for _r, n, _p in SITTING_REPOS])]
    L += ['', exception_head(ACT, RULING_N5, N5_AT, BYLINE_FILES, bool(exc))] + exc   # ### b765, (R375)(5) [K2]: the clause and line read at run time
    L += ['', 'PREVIOUS ADDRESS: %d' % na, 'THE AUTHOR`S NAME: %d' % nn, 'PREVIOUS NAME: %d' % nu, 'THE ORCID: %d' % no, '',
          '### ### **PREVIOUS ADDRESS: %d ; THE AUTHOR`S NAME: %d ; PREVIOUS NAME: %d ; THE ORCID: %d ; PLACES %d ; CONTROLS %d OF %d AS WANTED ; %d s.**' % (
              na, nn, nu, no, len(P), len(ctl), len(ctl), int(time.time() - t0))]
    text = NL.join(L)
    if addr in text.lower() or name.lower() in text.lower() or uname.lower() in text.lower() or orcid.lower() in text.lower():
        sys.exit('### THE BANK WOULD CARRY THE ADDRESS OR THE NAME -- NOTHING PRINTED OR WRITTEN')
    print(text)
    if '--bank' in a:
        # ### v1.9.0, (R349)(2)(v): after the lock the run is written back to the scan's post-lock bank in the same form, the locked bank unedited
        import standing.act as SA
        locked = os.path.exists(os.path.join(D, '%s_lockgate.json' % ACT))
        nm = SA.scan_bank_name(ACT, locked)
        p = os.path.join(D, nm)
        body = SA.scan_append(open(p, encoding='utf-8').read() if os.path.exists(p) else '', time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), text) if locked else text + NL
        with open(p + '.tmp', 'wb') as fh:
            fh.write(body.encode('utf-8'))
        os.replace(p + '.tmp', p)
        print('written data/%s' % nm)
    return na, nn, nu, no


if __name__ == '__main__':
    fn = dict(scan=scan).get(sys.argv[1] if len(sys.argv) > 1 else '')
    if fn is None:
        sys.exit('usage: ⟪ACT⟫_address_scan.py scan [--bank]')
    fn(*sys.argv[2:])
