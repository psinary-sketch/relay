# -*- coding: utf-8 -*-
"""tools/b871_close.py -- b871, (R481)(2): THE RECORD CLOSE, AND THE COUNT OF (10).

b871's own: carried from tools/b870_close.py by the route of the act before (data/b871_carry_close.txt) and WRITTEN WHOLE here, in the form of
b810's page (tools/b810_close.py), for this act's count ((R481)(2)(ir): "THE PAGE OF THE CLOSE TOOL ... SET FROM THIS RULING'S OWN LINES,
WRITTEN WHOLE, in the form of b810's page, and no line of a papers act's page is left standing in them"). b790's close (tools/b790_close.py)
is read as a module, its helpers and its scan arms used unchanged in what they read, its act-level names set to this act's at import; b855's
keys tool is read for its identifiers alone (the planted control of the identifier scan). The page holds (10) in its order, one disposition
each, none silent; then (11)'s defaults as used, the read-backs, the events and defects, the expectations (N1) to (N10) each on its own,
(12) as carried, (16) in plain words, and the root of (14). By (3)(a) the root's wait stands apart from the ceiling. A bank not yet written
prints NOT YET WRITTEN, so that a dry run before the act's end runs to its foot. Committed before any run.

  python -X utf8 -u tools/b871_close.py scans dry|bank
  python -X utf8 -u tools/b871_close.py closing dry|write
"""
import calendar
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
import b871_worklist as K      # noqa: E402
import b855_keys as KT         # noqa: E402  (its identifiers alone, for the planted control)
import b790_close as C         # noqa: E402
import b871_ledgerlines as LL  # noqa: E402  (the feet's needles and (7)'s sentences, one source with the ledger line)
import b871_source_build as SB  # noqa: E402  (the facts of a run's artifact, read as text)

ACT = 'b871'
NL = '\n'
OPENING = '2026-12-31T04:31:17Z'   # ### the opening row, step 1 (relay 31e9c3f0)
SCANS = 'b871_close_scans'
CLOSING = 'b871_closing.txt'
HOOK_BANK = 'data/b871_hook_refusals.txt'
GATED_AT = '40f68411'              # ### the gated repository's main at the act's start (b870's entry); it takes no file at this act ((15))
ROOT_HEADER = 'Next act'
EF = 'D:/SIDE-explicit-formula'
BASE = '80f6d356f878350097dd0aafa89676bba60707df'   # ### main and v0.64 at the act's start
V064 = 'v0.64'
BRANCH = 'push-b871-workflow'
WORKFLOW = '.github/workflows/build-module.yml'
B832_RUN = 50266615026
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.PP = K.PP
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
C.QKEYS = {ROOT_HEADER: []}
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b871_relay_push-b871-preroot_push_out.txt'
C.push_captures = lambda: re.findall(CAP_RX, C.rd(RELAY_CAP)) if os.path.isfile(os.path.join(D, RELAY_CAP)) else []
RP = json.load(open(os.path.join(D, 'b871_price.json'), encoding='utf-8'))
CEIL_H, CLOSE_BY = float(RP['ceiling_taken_h']), RP['begin_close_at']
CEIL_END = '2026-12-31T12:31:17Z'

TOOLS = (   # ### (2)(ir): each tool, the act it comes from, how it was carried, its bank of the carry
    ('tools/b871_controls.py', 'b832', 'tools/standing/carry.py by its path', 'data/b871_carry_controls.txt', 'its controls 44 of 44 (data/b871_controls_control.txt), committed before its first send'),
    ('tools/b871_prints.py', 'b832', 'tools/standing/carry.py by its path', 'data/b871_carry_prints.txt', 'its files-differ dry at v0.64 read a vacuous pass and its verdict was mended (4e5ec75a) before its write (data/b871_files_differ.txt)'),
    ('tools/b871_print_comparison.py', 'b832', 'tools/standing/carry.py by its path', 'data/b871_carry_print_comparison.txt', 'its control 9 of 9 before its write'),
    ('tools/b871_remote_heads.py', 'b832', 'tools/standing/carry.py by its path', 'data/b871_carry_remote_heads.txt', 'run after the last push'),
    ('tools/b871_source_build.py', 'b810', 'tools/standing/carry.py by its path', 'data/b871_carry_source_build.txt', 'its dry on run 52913923774 refused as built (not the item source)'),
    ('tools/b871_close.py', 'b870', 'the route of the act before, then written whole in b810`s form', 'data/b871_carry_close.txt', 'this page dry before written'),
    ('tools/b871_ledgerlines.py', 'b870', 'the route of the act before, then written whole for this act`s feet', 'data/b871_carry_ledgerlines.txt', 'its dry before its write'),
    ('tools/b871_price.py', 'b870', 'the route of the act before, then priced from the step rows of b832 and b810', 'data/b871_carry_price.txt', 'run at step zero (data/b871_price.txt)'),
    ('tools/b871_worklist.py', 'b870', 'the route of the act before', 'data/b871_carry_worklist.txt', 'read by the standing tools'),
    ('tools/b871_address_scan.py', 'b870', 'the route of the act before', 'data/b871_carry_address_scan.txt', 'run at each commit by the one-call tool'),
    ('tools/b871_prepaths.py', 'b870', 'the route of the act before', 'data/b871_carry_prepaths.txt', 'run at step zero'),
    ('tools/b871_saves.py', 'no act (THE NEW TOOL)', 'none, written under this act`s name by (3)(e)', 'no carry bank', 'committed at 4e5ec75a before its first run ; GET alone'),
)
NOT_RUN = ('the keys tool, the registry tool, the re-pin reader, the builder, the Glossaries, the gate tools, the entry, the tool for ERRATA, the plan, '
           'the table tool, the records tool, the READMEs tool and the levelling route ((2)(ir): "NO TOOL OF A PAPERS ACT IS RUN")')

CLAUSES = (
    ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2: amendment row 1 ; data/b871_remote_heads.txt read in the post-push suite`s place'),
    ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b871-preroot in the relay, moved forward before each push ; push-b871-workflow in the kernel, pushed at its commit '
     'and then to main by (4)(g) ; nothing deleted'),
    ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist set to (R481), the W list banked ; no amendment row after row 1'),
    ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s makers, tests and waits in the scratch folder (wftest870.py, wfdiff870.py, closure870.py, '
     'trialtarget870.py, wait870.py, trial870.py), the runs` artifacts in the act`s run folder on the data volume'),
    ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push of the relay ; one relay push refused by it, at 09:28:02Z (a pushed bank rewritten, data/b871_defects.txt, a line set inside (d)), nothing pushed, the bank set back to its pushed form with the line appended and pushed at 09:31:43Z (events (33))'),
    ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
    ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no refusal of the close met to this page'),
    ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit: the flag read, clear at each'),
    ('(R397)(2)(l)', 'THE PAPERS` COMMITS', '%(papers)s'),
    ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'AS (R481)(2)(it) below, kept and not kept at the boundaries it names'),
    ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2, straight after the opening row (data/b871_amendments.json)'),
    ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
    ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'AS (R481)(2)(it) below ; the progress note written at the record close'),
    ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: the gated repository takes no file at this act ((15))'),
    ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', '%(repairs)s'),
    ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED at the root alone, put as banked ; no question before it'),
    ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT: the dispatch tool`s controls 44 of 44, the files-differ tool`s 43 of 43, the '
     'comparison`s 9 of 9 ; the workflow`s print step tested on the host over the 2,867 names and a planted list before the kernel commit (data/b871_workflow.txt) ; '
     'the ledger tool`s planted feet ; this page dry before written'),
    ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'AS (R481)(2)(it) below'),
    ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: nothing computed at a zero ; this page screened for the figures'),
    ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; no letter withdrawn, no pushed row rewritten'),
    ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop of the act ; the summaries met were no stop, each continued by the chain read'),
    ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED as (R481)(2)(is) below'),
    ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted, no save deleted ; the act`s kernel branch stands'),
    ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: the step-zero banks committed and the relay pushed and read back before component 1'),
    ('(R481)(2)(ir)', 'THE TOOLS', 'USED: as THE TOOLS above ; each under this act`s name and committed before its run ; the control refusing an edit of a file '
     'standing at a tag set to the one workflow file in the route`s commit (27cfe6fc)'),
    ('(R481)(2)(is)', 'THE PARTS BY (2)(af)', 'USED: the read of (3)(e), the edit with its trial, the move of main, the save on main with its read and the comparison, '
     'the restored read with the list read again, the ledger line, each banked, its step row written and the relay pushed and read back before the next ; each '
     'dispatch`s row committed before its send ; the kernel`s remote read before each kernel commit and before its push'),
    ('(R481)(2)(it)', 'THE REPEATS, RESTATED ; THE TWO CALLS AFTER A SUMMARY', '%(summaries)s'),
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', '%(root)s'),
    ('the papers` captures', 'staged after a masked read', '%(pcap)s'),
    ('over the ceiling', 'the order of (3)(c)', '%(over)s'),
    ('a dispatch not returned at the hour the table prints', 'read when it returns, nothing sent after it', '%(late)s'),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop of the act'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED: no doubt entered as an event'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED: none met to this page'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: none met to this page'),
    ('the list of (3)(e) refused by the platform', 'one line, the act goes on', 'NOT USED: the list read at step zero and again'),
    ('the trial otherwise after its one mend', '(7)(c), main not moved, no question', 'NOT USED: the trial read as wanted with no mend'),
    ('a second file at the move, a third at (5)(a)', 'not made, the file named', '%(files)s'),
    ('an edit needing a second file, a larger runner, a lower hold, a setting or a delete of a save', 'not taken, one line, carried to the root', 'NOT USED: the one file sufficed'),
    ('a carry the route refuses', 'an event, the tool written from its source', 'NOT USED: no carry refused'),
    ('the host`s restart flag set at a commit', 'an event, the act goes on ([W6])', 'NOT USED: the flag clear at every commit'),
)
LEADS = (
    ('(i)', 'THE INPUT BESIDE THE TWO BEFORE IT, ITS ENVIRONMENT LINE IN THE PLANTED INPUT`S FORM', 'CHECKED AND USED: the input save, off its default, and env SAVE in the form of the planted input`s line (data/b871_workflow_diff.txt)'),
    ('(ii)', 'THE REFUSAL ONE CASE MORE', 'CHECKED AND USED: case "$SAVE" beside the two cases, before any build'),
    ('(iii)', 'THE TWO CONDITIONS WIDENED', 'CHECKED AND USED: both conditions read (inputs.restore == `on` || inputs.save == `on`) ; with the restore off the look-up restored nothing (dispatch 1: hit none, files before 0)'),
    ('(iv)', 'A CLASS OF LETTERS BY THE LOCALE, OR THE PYTHON THE BUILD STEP CALLS', 'CHECKED AND USED, the second: the print step a python3 heredoc reading a letter by Unicode`s tables, its self-test on the runner at each run'),
    ('(v)', 'A RUN AT A BRANCH SAVES UNDER THAT BRANCH, A RUN AT MAIN UNDER MAIN', '%(lead_v)s'),
    ('(vi)', 'A SECOND RUN AT THE SAME COMMIT READS AN EXACT HIT', '%(lead_vi)s'),
    ('(vii)', 'THE SIZE OF ONE SAVE NOT READ AGAINST THE PLATFORM`S LIMIT', '%(lead_vii)s'),
)
NOT_TAKEN = (
    'Any Lean file, the comments of Schema/ZQ/Family.lean among them: not taken up ; none in a commit of this act ((12), (15)).',
    'A line of the print list, of the list of imports or of README.md: not taken up ((12)).',
    'A tag, cut or moved: not taken up ; v0.64 stays at 80f6d356 ((12), (15)).',
    'A sentence of a paper, an edition or an entry at the gate: not taken up ; the gated repository took no file ((12), (15)).',
    'A record or a version at Zenodo: not taken up ; no call went to Zenodo ((12), (15)).',
    'The table of what is deposited beside what stands since: not drawn again, by (16).',
    'The delete of a save: not taken up ; no save deleted by the seat or a tool ((12), (15)).',
    'The hold, the cap of restarts and the size of a part: not taken up ; each stands as it was ((12), (15)).',
)
LEFT = (
    'THE LEAN ACT, under its own ruling, which the root names: the sum over the three class characters of the field of discriminant −23 under one criterion, beside the control, by the order of 6 December (data/b784_author_words.txt :7) ; its branch cut from main`s head as this act leaves it, its opening dispatch restoring the save of (5) ((12)).',
    'THE COMMENTS OF Schema/ZQ/Family.lean at :17 to :20 and :150 to :151 (data/b814_closing.txt :135): mended in the Lean act ((12)).',
    'THE README OF SIDE-explicit-formula, its rows and its dated line: after the papers act that follows the Lean act ([W48], (12)).',
    'THE FIVE PLACES b870`s gate set beside its items (data/b870_gate_read_EPS.txt :63 to :72): with the navigator, for the next papers act ((12)).',
    'THE ACT ROOTS of b864, b866, b867, b868 and b870: not made at their closes and not ordered here ((12)).',
    'WHAT (R480)(12) AND THE RULINGS IT NAMES LEAVE: stands as written there (data/b870_ferry.txt) ((12)).',
)


def scans(mode):
    t0 = time.time()
    struck, _un = C.FS.parse_record()
    stl = C.FS.stems()
    ctl = C.scan_controls(struck, stl)
    names = C.banks(exclude=(SCANS + '.txt', SCANS + '.json', CLOSING))
    rows, hits = C.run_scans(names, struck, stl)
    nk = [r for r in rows if C.flagged(r)]
    ok = all(v for _w, v in ctl)
    L = ['%s -- (R481)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b871_close.py scans)' % (ACT, C.utc()), '',
         '### every file data/%s_* (tracked or not, none binary) and data/act_current.json, this bank not among them; the ferry scan by tools/ferry_scan.py`s' % ACT,
         '### own pass; the identifier scan by the gate`s kinds, the host`s folders by hostmask`s count, the profile`s folder by its long and short names,',
         '### and a profile path in its drive or shell form (b790`s arms, read from tools/b790_close.py unchanged). By place, line and kind alone. The',
         '### hook`s own bank (%s) is among the banks: the hook wrote it at each refusal.' % HOOK_BANK, '', '## THE CONTROLS FIRST']
    L += ['  %-150s %s' % (w, 'AS WANTED' if v else 'NOT AS WANTED') for w, v in ctl]
    L += ['', '## THE BANKS: bank | bytes | lines | struck | stems | excepted | identifier kinds | host forms | profile name | profile paths']
    L += ['  %-56s %9d %6d | %d | %d | %d | %s | %d | %d | %d' % (r['bank'], r['bytes'], r['lines'], r['struck'], r['stems'], r['excepted'],
                                                                  ','.join(r['kinds']) or '-', r['host'], r['profile'], r['ppath']) for r in rows]
    L += ['', '## THE FERRY HITS, BY PLACE (bank :line col, the label; each read by hand)']
    L += ['  %s :%d col %d  %s' % h for h in hits] or ['  NONE']
    L += ['', '## THE BANKS WITH AN IDENTIFIER KIND, A HOST FORM, THE PROFILE NAME OR A PROFILE PATH: %s' % (
        '; '.join('%s (%s ; host %d ; profile %d ; paths %d)' % (r['bank'], ','.join(r['kinds']) or '-', r['host'], r['profile'], r['ppath']) for r in nk) or 'NONE')]
    v = '### ### **THE SCANS: BANKS %d ; FERRY HITS %d ; IDENTIFIER KINDS %d BANKS ; HOST FORMS %d ; PROFILE NAME %d ; PROFILE PATHS %d IN %d BANKS ; CONTROLS %d OF %d AS WANTED ; %d s ; %s.**' % (
        len(rows), len(hits), sum(1 for r in rows if r['kinds']), sum(r['host'] for r in rows), sum(r['profile'] for r in rows),
        sum(r['ppath'] for r in rows), sum(1 for r in rows if r['ppath']), sum(1 for _w, x in ctl if x), len(ctl), int(time.time() - t0),
        ('WRITTEN' if mode == 'bank' else 'DRY, NOTHING WRITTEN') if ok else 'A CONTROL NOT AS WANTED, NOTHING WRITTEN')
    L += ['', v]
    text = NL.join(L) + NL
    k, h, p = C.id_kinds(text)
    if k or h or p or C.path_forms(text):
        sys.exit('### THE SCANS BANK WOULD CARRY AN IDENTIFIER KIND, A HOST FORM, THE PROFILE NAME OR A PROFILE PATH -- NOTHING PRINTED OR WRITTEN')
    print(text)
    if mode != 'bank' or not ok:
        return 0 if ok else 1
    with open(os.path.join(D, SCANS + '.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    with open(os.path.join(D, SCANS + '.json'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(dict(act=ACT, at=C.utc(), controls=[dict(what=w, ok=x) for w, x in ctl], rows=rows,
                                hits=[dict(bank=a, line=b, col=c, label=d) for a, b, c, d in hits], verdict=v), indent=1, ensure_ascii=False) + NL)
    print('written data/%s.txt and .json' % SCANS)
    return 0


def has(name):
    return os.path.isfile(os.path.join(D, name))


def lines_of(name):
    return C.rd(name).replace('\r', '').split(NL) if has(name) else []


def foot(name):
    return C.foot(name).replace('### ### ', '') if has(name) else 'NOT YET WRITTEN'


def tagged(names, rx):
    out = []
    for n in names:
        out += [m.group(1) for m in (re.match(rx, l) for l in lines_of(n)) if m]
    return out


def act_root():
    r = [l for l in lines_of('act_roots.txt') if (' %s ' % ACT) in l[:40] or l.startswith(ACT)]
    return r[-1].strip() if r else 'NOT MADE (not ordered by (R481))'


def kg(*a):
    r = subprocess.run(['git', '-C', EF] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')
    return (r.stdout or '').replace('\r', '')


def dispatches():
    rows = C.jl('b871_dispatch_rows.json')
    return dict((r['n'], r) for r in rows if r.get('kind') == 'read'), dict((r['n'], r) for r in rows if r.get('kind') == 'dispatch')


def kernel_backs():
    steps = C.jl('%s_steps.json' % ACT)['rows']
    kc = [r['commit'] for r in steps if r['repo'] == 'SIDE-explicit-formula']
    r = subprocess.run(['git', '-C', EF, 'ls-remote', 'origin', 'refs/heads/main', 'refs/heads/%s' % BRANCH, 'refs/tags/%s^{}' % V064], capture_output=True, text=True)
    rem = dict((l.split()[1], l.split()[0]) for l in (r.stdout or '').split(NL) if len(l.split()) == 2)
    rm, rb, rt = rem.get('refs/heads/main'), rem.get('refs/heads/%s' % BRANCH), rem.get('refs/tags/%s^{}' % V064)   # ### the tag peeled: its commit, not its object
    rows = []
    for c in kc:
        at = [n for n, x in (('main', rm), (BRANCH, rb)) if x and subprocess.run(['git', '-C', EF, 'merge-base', '--is-ancestor', c, x], capture_output=True).returncode == 0]
        rows.append((c, ('UNDER THE REMOTE ' + ' AND '.join(at)) if at else 'NOT AT THE REMOTE'))
    return rm, rb, rt, ('read' if r.returncode == 0 else 'FAILED exit %d' % r.returncode), rows


def saves_readings():
    """each reading of data/b871_saves.txt: (its head line, [entries], its foot)"""
    t = C.rd('b871_saves.txt') if has('b871_saves.txt') else ''
    out = []
    for part in t.split('## THE READING OF ')[1:]:
        P = part.split(NL)
        ents = []
        for l in P:
            m = re.match(r'^    (\S+) \| (kernel-build-\S+) \| (\d+) \| (\S+) \| (\S+)', l)
            if m:
                ents.append(dict(ref=m.group(1), key=m.group(2), size=int(m.group(3)), made=m.group(4), last=m.group(5)))
        ft = [l for l in P if l.startswith('### ### ')]
        out.append(('THE READING OF ' + P[0], ents, ft[-1].replace('### ### ', '') if ft else 'NO FOOT'))
    return out


def plus7(at):
    try:
        t = calendar.timegm(time.strptime(at[:19], '%Y-%m-%dT%H:%M:%S')) + 7 * 86400
    except ValueError:
        return '-'
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t))


def workflow_lines():
    """the lines of the difference that show [T](1): the input, the env line, the refusal, the two conditions, the record`s line, the print step`s test"""
    new = kg('show', '%s:%s' % ('main', WORKFLOW)).split(NL)
    old = kg('show', '%s:%s' % (BASE, WORKFLOW)).split(NL)
    pick = lambda rx: [':%d %s' % (i + 1, l.strip()) for i, l in enumerate(new) if re.search(rx, l)]
    return dict(new=new, old=old,
                inp=pick(r'^      save:$') + pick(r'^        default: .off.$')[:3],
                env=pick(r'^\s+SAVE: '),
                case=pick(r'case "\$SAVE"'),
                cond=pick(r"inputs\.restore == 'on' \|\| inputs\.save == 'on'"),
                rec=pick(r'save input:'),
                test=pick(r'isalnum|isalpha|unicodedata|SELFTEST|selftest')[:8],
                tag16=new[15:17] == old[15:17],
                tagword=pick(r'restore off and the save off|the restore off and the save off'))


def requirements(reads, sends, W, src_n, rst_n):
    num = [l.split('\t') for l in kg('diff', '--numstat', BASE, 'main').split(NL) if l.strip()]
    ed =re.findall(LL.RX_EDIT, C.rd('b871_workflow.txt')) if has('b871_workflow.txt') else []
    src = reads.get(src_n) if src_n else None
    rst = reads.get(rst_n) if rst_n else None
    tri = [reads[n] for n in sorted(reads) if sends[n]['item'] in ('trial_source', 'trial_restored')]
    out = []
    out.append(('(i) ONE INPUT MORE', 'MET' if W['inp'] and W['env'] and W['case'] else 'NOT MET', ' | '.join(W['inp'] + W['env'] + W['case'])))
    sc = (src or {}).get('cache') or {}
    out.append(('(ii) A RUN FROM SOURCE THAT SAVES', 'MET' if src and src.get('verdict') == 'KERNEL' and sc.get('save') == 'success' and sc.get('from_source') else 'NOT MET',
                (('run %s: %s ; from source %s ; the save %s ; key %s' % (src['run'], src.get('verdict'), sc.get('from_source'), sc.get('save'), sc.get('key'))) if src else 'NOT YET READ')
                + ' ; ' + ' | '.join(W['cond'])))
    out.append(('(iii) BOTH OFF, EVERY STEP AS IT WAS', 'MET' if ed and ed[0][3] == 'UNCHANGED' else 'NOT MET',
                'data/b871_workflow.txt: the build step :176 to :351 %s ; no run with both off sent at this act (none ordered)' % (ed[0][3] if ed else 'NOT READ')))
    rr = [r for r in tri + ([rst] if rst else []) if (r.get('cache') or {}).get('hit') == 'true']
    out.append(('(iv) THE RESTORE ON, EVERY STEP AS IT WAS', 'MET' if rr and all(r.get('verdict') == 'KERNEL' for r in rr) else 'NOT MET',
                ' ; '.join('run %s hit %s, key matched %s, save %s' % (r['run'], r['cache'].get('hit'), r['cache'].get('matched') == r['cache'].get('key'), r['cache'].get('save')) for r in rr) or 'no run with the restore on read'))
    out.append(('(v) THE SENTENCE ON THE TAG`S RUN STANDS', 'MET' if W['tag16'] and W['tagword'] else 'NOT MET',
                ':16 to :17 the same as at 80f6d356: %s ; %s' % (W['tag16'], ' | '.join(W['tagword']) or 'no line of the comment says both off')))
    st = [r for r in reads.values() if r.get('selftest')]
    out.append(('(vi) THE PRINT STEP PRINTS EVERY NAME, TESTED AT EACH RUN', 'MET' if st and all(r.get('selftest') == 'AS WANTED' for r in st) and has('b871_print_comparison.txt')
                and 'AS WANTED: 2,864 THE SAME AND THE THREE NEW' in foot('b871_print_comparison.txt') else 'NOT MET',
                'self-test %s ; the comparison: %s' % (' ; '.join('run %s %s' % (r['run'], r['selftest']) for r in sorted(st, key=lambda x: x['n'])), foot('b871_print_comparison.txt')[:160])))
    out.append(('(vii) THE RECORD OF THE CACHE GAINS THE SAVE`S LINE', 'MET' if W['rec'] and all((r.get('cache') or {}).get('save_input') in ('on', 'off') for r in reads.values()) else 'NOT MET',
                ' | '.join(W['rec']) + ' ; save input in each read row: ' + ', '.join('%s' % (r.get('cache') or {}).get('save_input') for r in sorted(reads.values(), key=lambda x: x['n']))))
    out.append(('(viii) NOTHING ELSE CHANGES', 'MET' if [p for _a, _b, p in num] == [WORKFLOW] and ed else 'NOT MET',
                'the difference from 80f6d356 to main: %s ; %s' % (' ; '.join('%s +%s -%s' % (p, a, b) for a, b, p in num) or 'NONE',
                                                                 ('%s places, the file %s lines' % (ed[0][0], ed[0][4])) if ed else 'the edit not read')))
    return out


def closing(mode):
    now = C.utc()
    backs, gated = C.read_backs()
    krm, krb, krt, khow, krows = kernel_backs()
    W_, A = C.waits()
    sc = foot(SCANS + '.txt')
    rh = foot('b871_remote_heads.txt')
    ev = tagged(('b871_events.txt',), r'^ +\((\d+)\) ')
    df = tagged(('b871_defects.txt',), r'^ +\(([a-z]+)\) ')
    rootw = [w for w in W_ if w['header'] == ROOT_HEADER]
    rw = rootw[-1] if rootw else None
    rans = rw['answer'] if rw else None
    qasked = [a for a in A if a['headers'] and ROOT_HEADER not in a['headers']]
    nq = sum(len(a['headers']) for a in qasked)
    wait = rw['wait'] if rw and rw['wait'] else 0.0
    ask = rw['ask'] if rw else None
    run_to_q = C.hours(OPENING, ask) if ask else C.hours(OPENING, now)
    run_h = C.hours(OPENING, now) - wait / 3600.0
    added = [x.split() for x in C.gout(RELAY, 'log', '--format=%ct %h', '--', 'tools/b871_close.py').split(NL) if x.strip()]
    # ### the commit that wrote this tool whole (60a82236) and each after it, by its hash (the log newest first); the window of three hours
    # ### after the opening read neither, the tool written whole at 07:1xZ, before it (the dry of 14:22:59Z printed mends 0 and the close begun now)
    whole = [n for n, x in enumerate(added) if x[1].startswith('60a8223')]
    rewrites = added[:whole[0] + 1] if whole else []
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(rewrites[-1][0]))) if rewrites else now
    mends = max(len(rewrites) - 1, 0)
    bad_rows = [(b['repo'], c[:8], s) for b in backs for c, s in b['rows'] if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    bad_k = [(c[:8], s) for c, s in krows if s == 'NOT AT THE REMOTE']
    reads, sends = dispatches()
    item = lambda it: [n for n in sorted(sends) if sends[n]['item'] == it]   # noqa: E731
    src_n = (item('source') or [None])[-1]
    rst_n = (item('restored') or [None])[-1]
    src, rst = reads.get(src_n), reads.get(rst_n)
    led = C.jl('b871_ledgerlines.json') if has('b871_ledgerlines.json') else {}
    out = led.get('outcome') or 'NOT YET SET'
    W = workflow_lines()
    reqs = requirements(reads, sends, W, src_n, rst_n)
    SR = saves_readings()
    skey = ((src or {}).get('cache') or {}).get('key')
    main_save = [e for e in (SR[-1][1] if SR else []) if e['key'] == skey and e['ref'] == 'refs/heads/main'] if skey and len(SR) >= 2 else []
    tsave = [e for e in (SR[-1][1] if SR else []) if e['ref'] == 'refs/heads/%s' % BRANCH]
    cmpt = C.rd('b871_print_comparison.txt') if has('b871_print_comparison.txt') else ''
    sec = cmpt.split('## EACH NAME THAT DIFFERS', 1)[1].split('## THE ERROR LINES', 1)[0] if '## EACH NAME THAT DIFFERS' in cmpt else ''
    cmp_names = re.findall(r'^  [A-Z][A-Z ]+: (\S+)$', sec, re.M)
    three = re.findall(LL.RX_THREE, cmpt)
    ax3 = LL.axioms_of_three(three[0]) if three else []
    caps_pp = [f for f in os.listdir(D) if f.startswith('b871_PLACE-papers_') and f.endswith('_push_out.txt')]
    sm = C.jl('b871_summaries.json')['rows'] if has('b871_summaries.json') else []
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R481)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b871_close.py closing)' % (ACT, now), '',
         '### The ruling (R481), delivered as one file, 60,167 bytes, sha256 bb08fd13327dc8e4 (data/b871_ferry.txt ; its texts data/b871_texts.txt).',
         '### The opening row relay 31e9c3f0 at %s ; the ceiling %.0f h ((3)(a), data/b871_price.txt), ending %s before the root`s wait ; the close begun by %s ;' % (
             OPENING, CEIL_H, CEIL_END, CLOSE_BY),
         '### this page at %s, hour %.2f of the clock, %.2f with the root`s wait set apart.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS ((10)), EACH APART: run to the root`s question %.2f ; paused 0.00 (no pause asked) ; the root`s wait %s ; the close begun at %s (hour %.2f), '
         'the commit that wrote this tool whole, before any run of it.' % (
             run_to_q, ('%.0f s (%.2f h), asked %s, answered %s' % (wait, wait / 3600.0, rw['ask'], rw['end'])) if rw and rw['end'] else 'NOT ANSWERED AT THIS PAGE',
             begun, C.hours(OPENING, begun)),
         '### THE WAITS ON THE RUNS, each from its send to its read row: ' + ' ; '.join(
             'dispatch %d %s to %s, %.2f h' % (n, sends[n]['at'][11:19], reads[n]['at'][11:19] if n in reads else 'NOT READ',
                                               C.hours(sends[n]['at'], reads[n]['at']) if n in reads else -1.0) for n in sorted(sends)), '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE LEFTOVERS OF b870 ((1)): TAKEN: its last push capture, the scan appends of its commits and its hook refusals, with this act`s opening row (31e9c3f0) ; '
         'its act root NOT THERE (not made at its close)',
         '  THE CORRIGENDUM ((1)): ' + foot('b871_corrigendum.txt')[:300],
         '    the lines (oh) and (oi) entered in this act`s corrigendum bank (data/b871_corrigendum.txt), in no ledger of the papers, open to the author`s strike',
         '  THE TOOLS OF (2)(ir), each with the act it comes from, how it was carried, its bank and its dry run:']
    G += ['    %s, from %s, by %s (%s) ; %s' % t for t in TOOLS]
    G += ['  THE READ OF (3)(e) (data/b871_saves.txt): %s' % (SR[0][2] if SR else 'NOT YET WRITTEN')]
    G += ['    ' + l.strip() for l in lines_of('b871_saves.txt') if l.startswith('    ') and ' run ' in l and ('FOUND' in l or 'NOT THERE' in l)][:3]
    G += ['  THE EDIT AS STATED UNDER (4)(b) (data/b871_workflow.txt, relay 0c12d9e3, before the kernel commit): ' + foot('b871_workflow.txt'),
          '  THE WORKFLOW`S DIFFERENCE FROM 80f6d356 (data/b871_workflow_diff.txt, printed whole there), at main %s:' % (krm or 'UNREAD')[:8]]
    G += ['    %s +%s -%s' % (p, a, b) for a, b, p in [l.split('\t') for l in kg('diff', '--numstat', BASE, 'main').split(NL) if l.strip()]]
    G += ['    the lines its comment gained: ' + (' | '.join(':%d %s' % (i + 1, l.strip()) for i, l in enumerate(W['new']) if l.lstrip().startswith('#') and l not in W['old'])[:1500] or 'NONE')]
    G += ['  EACH REQUIREMENT OF [T](1):']
    G += ['    %-58s %-8s %s' % r for r in reqs]
    st_lines = (src or {}).get('selftest_lines') or []
    G += ['  THE SELF-TEST`S LINES, each string with its verdict (run %s, out/print_selftest.txt):' % ((src or {}).get('run') or 'NONE')]
    G += ['    ' + str(x) for x in st_lines] or ['    NOT YET READ']
    G += ['  THE DISPATCHES, %d of the cap 6:' % len(sends)]
    for n in sorted(sends):
        s, r = sends[n], reads.get(n)
        G.append('    dispatch %d, %s, licence %s, sent %s at %s, built %s, the restore %s, the save %s: %s' % (
            n, s['item'], ('data/b871_ferry.txt :%s' % (s.get('licence') or {}).get('line')) if isinstance(s.get('licence'), dict) else s.get('licence'), s['at'], s.get('at_ref'), (s.get('sha') or '')[:8], s.get('restore'), s.get('save'),
            ('run %s, %s, run %s min' % (r['run'], r['verdict'], r.get('run_min'))) if r else 'run %s NOT READ AT THIS PAGE' % s.get('run')))
        if r:
            f = SB.run_facts(int(r['run']), SB.ACT_DIR)
            G.append('      the cache`s record: ' + (' | '.join(f['ck'].split(NL)) or '-'))
            G.append('      the parts: %s ; chunks %d ; stops %d ; restarts %d ; ended stopped %d ; LOW %s MB ; %s' % (
                ' | '.join(f['parts']) or 'one part', f['chunks'], len(f['stops']), len(f['restarts']), len(f['ended']), f['low'], (f['completed'] or ['no COMPLETED line'])[-1]))
            G += ['        ' + x for x in f['stops'] + f['restarts']]
    G += ['  THE FILES DIFFERING BEFORE THE MOVE OF MAIN (data/b871_files_differ.txt, its foot its COUNT and VERDICT lines): ' + (
        ' | '.join(l[3:].strip() for l in lines_of('b871_files_differ.txt') if l.startswith(('## THE COUNT', '## THE VERDICT'))) or 'NOT YET WRITTEN'),
          '  THE MOVE OF MAIN ((4)(g)): ' + (('MADE: ' + foot('b871_main_move.txt')) if has('b871_main_move.txt') else 'NOT MADE'),
          '  THE FILES DIFFERING OF (5)(a) (data/b871_files_since_v063.txt): ' + foot('b871_files_since_v063.txt')]
    G += ['    ' + l.strip() for l in lines_of('b871_files_since_v063.txt') if re.match(r'^  [AMDR] ', l)]
    G += ['  THE RUN FROM SOURCE OF (5)(c) (data/b871_source_build.txt): ' + ('; '.join(m for m in re.findall(LL.RX_SOURCE.replace('(?m)', ''), C.rd('b871_source_build.txt'), re.M)[0]) if has('b871_source_build.txt') and re.findall(LL.RX_SOURCE, C.rd('b871_source_build.txt')) else 'NOT YET WRITTEN')]
    G += ['    ' + l for l in lines_of('b871_source_build.txt') if l.startswith(('## THE VERDICT', '## THE LINE', '## THE RESTARTS', '## THE PARTS', '## b832`S RUN'))]
    G += ['  THE COMPARISON OF (5)(d) (data/b871_print_comparison.txt, beside run %d): %s' % (B832_RUN, foot('b871_print_comparison.txt')),
          '    each name that differs: %s' % (', '.join(cmp_names) or 'NONE'),
          '    the three names with their prints: %s' % (' ; '.join('%s [%s]' % (n, ', '.join(l)) for n, l in ax3) or 'NOT YET READ')]
    G += ['  THE RESTORED READ OF (5)(e) BESIDE THE RUN IT RESTORES (data/b871_source_build.txt, its appended section):']
    rs_sec = C.rd('b871_source_build.txt').split('## (R481)(5)(e)', 1) if has('b871_source_build.txt') else []
    G += ['    ' + l.strip() for l in (('## (R481)(5)(e)' + rs_sec[1]).split(NL) if len(rs_sec) == 2 else ['NOT YET WRITTEN']) if l.strip()]
    G += ['  THE READ OF (6) (data/b871_saves.txt, its second reading): %s' % (SR[1][2] if len(SR) >= 2 else 'NOT YET WRITTEN'),
          '    the trial`s save under the act`s branch: %s' % (' ; '.join('%s %d bytes, last read %s' % (e['key'][-40:][:8], e['size'], e['last']) for e in tsave) or 'NOT THERE'),
          '    the save of (5)(b) under main: %s' % (('FOUND, %d bytes, last read %s' % (main_save[0]['size'], main_save[0]['last'])) if main_save else 'NOT THERE'),
          '  FOR THE ACT AFTER, ONE LINE ((6)): %s' % (
              ('the save under main is ref refs/heads/main, key %s ; its last read %s, the restored read of (5)(e) ; with no read between, the platform`s seven days end %s.' % (
                  main_save[0]['key'], main_save[0]['last'], plus7(main_save[0]['last']))) if main_save else 'NO SAVE UNDER MAIN READ IN THE LIST'),
          '  THE SENTENCE OF (7)(%s): "%s"' % (out, LL.SENT.get(out, LL.SENT['a'] if out == 'f' else 'NOT YET SET')),
          '  THE LEDGER LINE OF (9): ' + foot('b871_ledgerlines.txt'),
          '    the papers` push: %s' % (', '.join(caps_pp) or 'NOT YET PUSHED'),
          '    no line of ERRATA, FINDINGS, REGISTRY or BIBLIOGRAPHY written ; no status of an order changed ((9))',
          '  THE CORRIGENDUM LINES (oh), (oi): ENTERED, as (1) above',
          '  THE ENTRIES OF [W] ([W1], [W3], [W5], [W6], [W48], [W51]): BANKED at data/b871_author_words.txt by tools/standing/append.py at 04:30:18Z, before any '
          'clause resting on one, with the opening word verbatim and its time ; none struck',
          '  THE LEADS OF [T](2):']
    lead_v = ('CHECKED AND USED: the trial`s save under %s (dispatch 1) and the save of (5)(b) under main %s' % (
        BRANCH, 'FOUND in the list of (6)' if main_save else 'NOT FOUND in the list'))
    tr2 = [reads[n] for n in item('trial_restored') if n in reads]
    lead_vi = ('CHECKED AND USED: dispatch 2 at the same commit read hit %s, the key matched %s' % (tr2[-1]['cache'].get('hit'), tr2[-1]['cache'].get('matched') == tr2[-1]['cache'].get('key'))
               if tr2 else 'NOT MET: no second run read')
    lead_vii = ('CHECKED: the save under main %d bytes (%.1f MB) in the list of (6) ; the save step %s ; the sum of the list %s' % (
        main_save[0]['size'], main_save[0]['size'] / 1048576.0, ((src or {}).get('cache') or {}).get('save'), SR[-1][2][:60]) if main_save
        else 'NOT MET: the save under main not read in the list ; the sum at step zero %s' % (SR[0][2][:60] if SR else '-'))
    G += ['    %s %s: %s' % (a, b, c % dict(lead_v=lead_v, lead_vi=lead_vi, lead_vii=lead_vii) if '%(' in c else c) for a, b, c in LEADS]
    G += ['  THE LIST OF (3)(d): data/b871_writes_after_lock.txt, banked at step zero ; at a record close it runs from the opening row',
          '  THE TOOLS NAMED NOT RUN: ' + NOT_RUN,
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    summaries = ('the summaries met, each with the two calls that followed it (data/b871_summaries.json): ' + ' ; '.join(
        '%s %s (%s): %s, %s' % (r['boundary'], r['at'], r['part'], r['next'], 'HELD' if str(r['held']) == 'True' else 'NOT HELD') for r in sm))
    repairs = ('USED: the dispatch tool set to the four items (fa4d8893) ; the files-differ verdict mended after a vacuous dry (4e5ec75a) ; the kernel bases '
               'written by hand after the scan refused the kernel commit (55088002, defect (c)) ; this close tool written whole and mended forward %d time(s) '
               'after ; no pushed commit rewritten' % mends)
    papers = ('USED: the ledger line in one papers commit, its step row committed before the push, pushed and read back (%s)' % ', '.join(caps_pp)
              if caps_pp else 'NOT USED to this page: no papers commit')
    dd = dict(papers=papers, repairs=repairs, summaries=summaries)
    G += ['  %-14s %-62s %s' % (a, b, c % dd if '%(' in c else c) for a, b, c in CLAUSES]
    G += ['', '## THE DEFAULTS OF (11), EACH AS USED']
    root_d = ('NOT USED: the root answered at %s ; read at (14)' % rw['end']) if rw and rw['end'] and rans else 'USED: the root not answered at this page'
    late = ('USED: %s not read at this page' % ', '.join('dispatch %d' % n for n in sorted(set(sends) - set(reads)))) if set(sends) - set(reads) else \
        'NOT USED: every dispatch read when it returned'
    over = 'USED: the page past the ceiling' if run_h > CEIL_H else 'NOT REACHED: the page at hour %.2f of %.0f' % (run_h, CEIL_H)
    files = 'NOT USED: one file at the move, two at (5)(a)' if 'YES' in foot('b871_files_since_v063.txt') else 'READ ABOVE'
    pcap = 'USED: the papers` push capture read masked before its stage' if caps_pp else 'NOT USED: no papers capture to this page'
    G += ['  %-62s -> %-48s %s' % (a, b, c % dict(root=root_d, late=late, over=over, files=files, pcap=pcap) if '%(' in c else c) for a, b, c in DEFAULTS]
    G += ['', '## THE READ-BACKS (each commit of the act against its remote, read once per repository)']
    for b in backs:
        G.append('  %s: remote main %s (%s) ; commits %d ; at or under the remote %d ; step rows %d, each among the commits %s' % (
            b['repo'], (b['remote'] or 'UNREAD')[:8], b['how'], len(b['rows']), sum(1 for _c, s in b['rows'] if s not in ('NOT AT THE REMOTE', 'UNREAD')),
            b['step_rows'], b['step_rows_in']))
    G.append('  SIDE-explicit-formula: remote main %s, %s %s, %s %s (%s) ; the act`s commits %d ; under a remote head %d ; main local %s' % (
        (krm or 'UNREAD')[:8], BRANCH, (krb or 'UNREAD')[:8], V064, (krt or 'UNREAD')[:8], khow, len(krows),
        sum(1 for _c, s in krows if s != 'NOT AT THE REMOTE'), kg('rev-parse', 'main').strip()[:8]))
    G.append('  the gated repository: remote main %s ; the act`s commits after %s: %d (it takes no file at this act)' % ((gated['remote'] or 'UNREAD')[:8], GATED_AT, len(gated['rows'])))
    G += ['  the remote heads: ' + rh, '  the scans: ' + sc, '', '## THE EVENTS AND DEFECTS',
          '  events %d (data/b871_events.txt) ; defects %d (data/b871_defects.txt), lettered %s' % (len(ev), len(df), ', '.join(df) or 'none'),
          '  the hook`s own bank: %s, its rows %d' % (HOOK_BANK, len([l for l in lines_of('b871_hook_refusals.txt') if l.strip()])), '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN (all ten tests by the ruling`s own word)']
    s0 = re.findall(LL.RX_SAVES, C.rd('b871_saves.txt')) if has('b871_saves.txt') else []
    trial_ok = 'NO MEND' in foot('b871_trial.txt')
    st_all = [r for r in reads.values() if r.get('selftest')]
    srcf = SB.run_facts(int(src['run']), SB.ACT_DIR) if src else None
    bmin = srcf['mins'] if srcf else None
    rstok = 'AS (5)(e) WANTS' in ''.join(lines_of('b871_source_build.txt')[-6:]) and 'NOT AS (5)(e)' not in ''.join(lines_of('b871_source_build.txt')[-6:])
    hits_bank = [l for l in lines_of(SCANS + '.txt') if l.startswith('### ### ')]
    G += ['  (N1) %s -- the list at step zero: %s' % (('DOES NOT HOLD' if s0 and s0[0][2] != '0' else 'HOLDS') if s0 else 'NOT TESTED', SR[0][2] if SR else '-'),
          '  (N2) %s -- %s ; dispatch 2: %s' % ('HOLDS' if trial_ok and tr2 and tr2[-1]['cache'].get('hit') == 'true' else 'DOES NOT HOLD', foot('b871_trial.txt'),
                                               ('hit %s, Built 0 and Replayed 3 (data/b871_trial.txt)' % tr2[-1]['cache'].get('hit')) if tr2 else 'NOT READ'),
          '  (N3) %s -- the self-test at each run read: %s' % ('HOLDS' if st_all and all(r['selftest'] == 'AS WANTED' for r in st_all) else 'DOES NOT HOLD',
                                                           ', '.join('run %s %s' % (r['run'], r['selftest']) for r in sorted(st_all, key=lambda x: x['n']))),
          '  (N4) %s -- %s ; %s' % ('HOLDS' if has('b871_main_move.txt') and 'YES' in foot('b871_files_since_v063.txt') else 'DOES NOT HOLD', foot('b871_main_move.txt')[:110],
                                    foot('b871_files_since_v063.txt')[:90]),
          '  (N5) %s -- run %s %s, restarts %s, the save step %s, the build %s min against 165 to 225' % (
              ('HOLDS' if src and src.get('verdict') == 'KERNEL' and src['cache'].get('save') == 'success' and bmin is not None and 165 <= bmin <= 225 else 'DOES NOT HOLD') if src else 'NOT TESTED',
              (src or {}).get('run'), (src or {}).get('verdict'), len(srcf['restarts']) if srcf else '-', ((src or {}).get('cache') or {}).get('save'), '%.1f' % bmin if bmin is not None else '-'),
          '  (N6) %s -- %s' % (('HOLDS' if re.findall(LL.RX_SAME, cmpt) and re.findall(LL.RX_SAME, cmpt)[0][0] == 'AS WANTED' else 'DOES NOT HOLD') if cmpt else 'NOT TESTED',
                               (' ; '.join(re.findall(LL.RX_SAME, cmpt)[0][1:]) if re.findall(LL.RX_SAME, cmpt) else '-')),
          '  (N7) %s -- %s' % (('HOLDS' if ax3 and not LL.beyond(ax3) else 'DOES NOT HOLD') if ax3 else 'NOT TESTED', ' ; '.join('%s [%s]' % (n, ', '.join(l)) for n, l in ax3) or '-'),
          '  (N8) %s -- the restored read: %s' % (('HOLDS' if rstok else 'DOES NOT HOLD') if rst else 'NOT TESTED', ('run %s' % rst['run']) if rst else 'NOT SENT'),
          '  (N9) %s -- %s' % ('HOLDS' if sm and all(str(r['held']) == 'True' for r in sm) else 'DOES NOT HOLD', ' ; '.join('%s %s' % (r['boundary'], 'HELD' if str(r['held']) == 'True' else 'NOT HELD') for r in sm)),
          '  (N10) %s -- the page at hour %.2f of %.0f ; questions but the root`s %d ; commits not at their remote: %s ; kernel commits not under a remote head: %s ; the scans: %s' % (
              'HOLDS' if run_h <= CEIL_H and nq == 0 and not bad_rows and hits_bank and ' HOST FORMS 0 ' in hits_bank[-1] and 'FERRY HITS 0 ' in hits_bank[-1] else 'DOES NOT HOLD',
              run_h, CEIL_H, nq, ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', ', '.join('%s %s' % x for x in bad_k) or 'NONE', sc[:160]),
          '', '## WHAT (12) DOES NOT TAKE UP, EACH NAMED BY ONE LINE']
    G += ['  ' + x for x in NOT_TAKEN]
    G += ['', '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + x for x in LEFT]
    G += ['', '## THE RECORDS AND THE TABLE ((16))',
          '  The records, the folders, the pages, the openings and the four lines stand as b860 to b864 set them ; this act changes none.',
          '  The table is not drawn again: this act enters no edition and cuts no tag ; b870`s table stands, its row for SIDE-explicit-formula reading v0.64. The '
          'kernel`s main now stands above v0.64 by the workflow`s file alone (%s), so the table and the kernel`s remote are not to be read against each other as a fault.' % (krm or 'UNREAD')[:8],
          '  WHAT THE AUTHOR THEN HAS: %s' % (
              ('a kernel whose build runner holds a saved build again, made from source at main and shown to restore whole ; a workflow by which any later run from '
               'source can save ; a print step that prints every name of the print list ; the day by which the Lean act`s opening dispatch finds that save, %s, and, '
               'where that day has passed, an opening dispatch that is a run from source with the save on at its own branch ; and no Lean, no tag, no paper and no '
               'record at Zenodo touched.' % (plus7(main_save[0]['last']) if main_save else 'NOT READ'))
              if out == 'a' else
              'the outcome (7)(%s) above, with its sentence ; a workflow by which any later run from source can save, and a print step that prints every name of the '
              'print list, on main ; and no Lean, no tag, no paper and no record at Zenodo touched.' % out),
          '', '## THE ROOT ((14))', '  the root`s answer: "%s"' % (rans or 'NOT READY: the recommended option by (11)'), '  the act root: ' + act_root(), '',
          '### ### **b871 CLOSED AS A RECORD CLOSE: THE OUTCOME (7)(%s) ; DISPATCHES %d OF 6 ; [T](1) MET %d OF 8 ; MAIN AT %s, v0.64 AT %s, NO TAG CUT OR MOVED ; THE SAVE UNDER MAIN %s ; '
          'THE COMPARISON %s ; THE LEDGER LINE 1 ; QUESTIONS BUT THE ROOT`S %d ; THE PAGE AT HOUR %.2f OF %.0f WITH THE ROOT`S WAIT APART.**' % (
              out, len(sends), sum(1 for r in reqs if r[1] == 'MET'), (krm or 'UNREAD')[:8], (krt or 'UNREAD')[:8], 'FOUND' if main_save else 'NOT FOUND',
              'AS WANTED' if 'AS WANTED: 2,864' in foot('b871_print_comparison.txt') else 'NOT AS WANTED' if cmpt else 'NOT RUN', nq, run_h, CEIL_H)]
    text = NL.join(G) + NL
    k, h, p = C.id_kinds(text)
    if k or h or p or C.path_forms(text) or C.ZERO_RX.search(text):
        sys.exit('### THE PAGE WOULD CARRY AN IDENTIFIER KIND, A HOST FORM, THE PROFILE NAME, A PROFILE PATH OR A ZERO`S FIGURE -- NOTHING WRITTEN')
    print(text)
    if mode != 'write':
        print('DRY, NOTHING WRITTEN')
        return 0
    with open(os.path.join(D, CLOSING), 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print('written data/%s' % CLOSING)
    return 0


if __name__ == '__main__':
    a = sys.argv[1:]
    if a in (['scans', 'dry'], ['scans', 'bank']):
        sys.exit(scans(a[1]))
    if a in (['closing', 'dry'], ['closing', 'write']):
        sys.exit(closing(a[1]))
    sys.exit(__doc__)
