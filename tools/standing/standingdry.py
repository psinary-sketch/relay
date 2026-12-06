# -*- coding: utf-8 -*-
"""standing/standingdry.py -- v1.28.0, (R358)(3)(viii), b747 defects (r), (v): A STANDING REPAIR LANDS WITH THE RECORD'S DRY COMPOSITION RUN OVER IT.

v1.27.0's repair (7) (relaypath.rdn refusing a path to no file) landed without the record's dry composition run over it, and the dry, first
run at Component 4, halted on banks the root and the close write (the events bank, the answers bank, the answer check, the pre-lock bank), which
the record read strictly. `run(act)` runs the record's dry compositions (`fold.py record findings dry`, `fold.py record scores dry` read for its
first halt without writing: the scores route's dry is not run, it writes its bank) over the tools as they stand, and banks the reading in
data/<act>_standing_dry.txt with the sha256 of every tools/standing/ file that differs from HEAD: a halt on a bank a component of the act writes
before the record (its corrigendum, its section banks) is PENDING, named; a halt on a bank the root or the close writes (CLOSE_LATE), or a
Traceback, is NOT CLEAN. tools/standing/commit.py refuses a commit staging tools/standing/ files unless this bank is staged beside them, reads
CLEAN or PENDING, and names each staged standing file at its staged blob's sha256.

v1.31.0, (R361)(3)(vi), b750 defect (j): the dry also renders every act module through every template and compiles each render (renders,
compile_reading), the earliest error printed with its line; a render that compiled at HEAD's templates and fails now is NOT CLEAN.

  python -X utf8 -u tools/standing/standingdry.py run          data/<act>_standing_dry.txt

v1.40.6, (R393) as the author's answers of 2026-12-06 amend it (relay data/b783_amendments.json row 2), b783 defect (v): A DRY BANK
APPENDED, NOT REWRITTEN. The bank was written whole at each run, and a bank pushed and run over again is a pushed bank rewritten, which
tools/standing/pushcheck.py refuses. run() now appends its reading beneath a bank already written (appended), the standing bytes a prefix of
the new, and check() reads the last reading alone (last_reading): its foot and its file rows.
"""
import hashlib
import os
import re
import subprocess
import sys
import time

S = os.path.dirname(os.path.abspath(__file__))
T = os.path.dirname(S)
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
NL = '\n'
CLOSE_LATE = ('events', 'author_answers', 'answer_check', 'prelock', 'scores', 'scores_close', 'act_root', 'root_arm', 'root_banks', 'closing',
              'desk_notes', 'checks', 'checks_postpush', 'mirror', 'mirror_verify', 'report', 'trail', 'findings', 'components', 'table_final')
HALT = re.compile(r'### REFUSED: (\S+) resolves to no file')
FOOT = re.compile(r'^### ### \*\*THE STANDING DRY: (CLEAN|PENDING|NOT CLEAN)\b', re.M)
FILEROW = re.compile(r'^  (tools/standing/\S+) sha256 ([0-9a-f]{64})$', re.M)
READING = re.compile(r'^\S+ -- \(R358\)\(3\)\(viii\): THE RECORD`S DRY COMPOSITION RUN OVER THE STANDING REPAIR \(', re.M)   # ### v1.40.6: a reading's head


def appended(prior, new):
    """v1.40.6: the bank's bytes after a reading -- `new` alone where nothing stands, else the bank as it stands, one blank line and `new`
    beneath it, the standing bytes a prefix of the result. Pure."""
    if not prior:
        return new
    return prior + (b'' if prior.endswith(b'\n') else b'\n') + b'\n' + new


def last_reading(text):
    """v1.40.6: the last reading of a dry bank, from the head of its last reading to its end; the text whole where no head stands. Pure."""
    ms = list(READING.finditer(text or ''))
    return (text or '')[ms[-1].start():] if ms else (text or '')


def classify(act, out, rc):
    """('CLEAN' | 'PENDING' | 'NOT CLEAN', [lines]) for one dry composition's output and exit, pure in its arguments."""
    if rc == 0:
        return 'CLEAN', ['exit 0']
    if 'Traceback' in out:
        last = [l for l in out.split(NL) if l.strip()][-1:]
        return 'NOT CLEAN', ['a Traceback: %s' % (last[0][:200] if last else '?')]
    m = HALT.search(out)
    if not m:
        return 'NOT CLEAN', ['exit %d with no named halt: %s' % (rc, out.strip()[-200:])]
    name = m.group(1)
    stem = name[len(act) + 1:] if name.startswith(act + '_') else name
    stem = re.sub(r'\.(txt|json)$', '', stem)
    if stem in CLOSE_LATE:
        return 'NOT CLEAN', ['a strict read of %s, a bank the root or the close writes: the record must read it optional' % name]
    return 'PENDING', ['a halt on %s, a bank a component of the act writes before the record: PENDING' % name]


def _git(*a):
    return subprocess.run(['git', '-C', RELAY] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')


def changed_standing():
    names = sorted(set(p for p in (_git('diff', '--name-only', 'HEAD', '--', 'tools/standing/').stdout.split(NL)
                                   + _git('ls-files', '--others', '--exclude-standard', '--', 'tools/standing/').stdout.split(NL)) if p.strip()))
    return [(n, hashlib.sha256(open(os.path.join(RELAY, n), 'rb').read().replace(b'\r\n', b'\n')).hexdigest()) for n in names if os.path.isfile(os.path.join(RELAY, n))]


# ================================================================================ v1.31.0, (R361)(3)(vi): EVERY RENDERED MODULE COMPILED
# ### b750 defect (j): the first standing dry over v1.30.0 read NOT CLEAN only through the record dry's own run, where the rendered
# ### tools/b734_record.py raised IndentationError: the acts before b735 key their overrides by line, and lines added above them in record.tpl
# ### and checks.tpl moved the keys. The dry now renders every act module (tools/acts/b*.py) through every template and compiles each render,
# ### printing the earliest error with its line; a render that compiles at HEAD's templates and fails at the working ones is NOT CLEAN, a render
# ### failing at both is printed as carried (the old acts' checks and closing renders, which their own commits render).
def acts_rendered():
    import glob
    return sorted(os.path.basename(p)[:-3] for p in glob.glob(os.path.join(T, 'acts', 'b*.py')))


def head_templates(at='HEAD'):
    import fold as F
    return dict((t, _git('show', '%s:tools/standing/fold/%s.tpl' % (at, t)).stdout) for t in F.TOOLS)


def renders(acts=None, tpls=None):
    """{(act, tool): (ok, detail)}: each act module rendered through each template (tpls {tool: text} in place of the working template) and
    compiled; detail the earliest error with its line."""
    for p_ in (S, T):
        if p_ not in sys.path:
            sys.path.insert(0, p_)
    import fold as F
    out = {}
    for a in (acts or acts_rendered()):
        try:
            secs, ovs = F._parse(a)
        except Exception as e:  # noqa: BLE001
            for t in F.TOOLS:
                out[(a, t)] = (False, 'the module not parsed: %s' % str(e)[:120])
            continue
        for t in F.TOOLS:
            try:
                text = F.render(a, t, secs=secs, ovs=ovs, tpl=(tpls or {}).get(t))
                compile(text, '%s_%s.py' % (a, t), 'exec')
                out[(a, t)] = (True, '%d lines' % text.count(NL))
            except SyntaxError as e:
                out[(a, t)] = (False, '%s line %s: %s' % (type(e).__name__, e.lineno, (e.text or '').strip()[:80]))
            except F.FoldRefused as e:
                out[(a, t)] = (False, 'refused: %s' % str(e)[:120])
    return out


def compile_reading(now, head):
    """(verdict, lines): the renders failing now that compiled at HEAD's templates are NOT CLEAN, each with its earliest error; those failing at
    both are carried. Pure."""
    new = sorted(k for k, v in now.items() if not v[0] and head.get(k, (False,))[0])
    carried = sorted(k for k, v in now.items() if not v[0] and not head.get(k, (False,))[0])
    L = ['  renders %d over %d act modules ; compiling %d ; failing %d: new %d, carried from HEAD`s templates %d' % (
        len(now), len(set(a for a, _t in now)), sum(1 for v in now.values() if v[0]), len(new) + len(carried), len(new), len(carried))]
    L += ['  NEW   %s %s: %s' % (a, t, now[(a, t)][1]) for a, t in new]
    L += ['  carried %s %s: %s' % (a, t, now[(a, t)][1][:90]) for a, t in carried]
    return ('NOT CLEAN' if new else 'CLEAN'), L


def run(act=None):
    sys.path.insert(0, S)
    import act as A
    act = act or A.current()['act']
    L = ['%s -- (R358)(3)(viii): THE RECORD`S DRY COMPOSITION RUN OVER THE STANDING REPAIR (%s)' % (act, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())), '',
         '### the record tool rendered from the templates as they stand and its dry compositions run: `record findings dry`. A halt on a bank a component',
         '### writes before the record is PENDING; a strict read of a bank the root or the close writes, or a Traceback, is NOT CLEAN.', '',
         '## THE STANDING FILES THE DRY RAN OVER (differing from HEAD or new), sha256 of the LF bytes']
    files = changed_standing()
    L += ['  %s sha256 %s' % (n, h) for n, h in files] or ['  NONE']
    verdicts = []
    cv, cl = compile_reading(renders(), renders(tpls=head_templates()))   # ### v1.31.0, (R361)(3)(vi)
    verdicts.append(cv)
    L += ['', '## EVERY RENDERED MODULE COMPILED ((R361)(3)(vi)): each act module through each template, at the working templates and at HEAD`s -> %s' % cv] + cl
    for args in (['record', 'findings', 'dry'],):
        r = subprocess.run([sys.executable, '-X', 'utf8', '-u', os.path.join(S, 'fold.py')] + args, capture_output=True, text=True, encoding='utf-8',
                           errors='replace', cwd=RELAY, timeout=590)
        v, why = classify(act, (r.stdout or '') + (r.stderr or ''), r.returncode)
        verdicts.append(v)
        L += ['', '## `fold.py %s`: exit %d -> %s' % (' '.join(args), r.returncode, v)] + ['  ' + w for w in why]
    final = 'NOT CLEAN' if 'NOT CLEAN' in verdicts else ('PENDING' if 'PENDING' in verdicts else 'CLEAN')
    L += ['', '### ### **THE STANDING DRY: %s ; FILES %d ; COMPOSITIONS %d (the compile of every render among them).**' % (final, len(files), len(verdicts))]
    p = os.path.join(D, '%s_standing_dry.txt' % act)
    prior = open(p, 'rb').read() if os.path.exists(p) else b''
    b = appended(prior, (NL.join(L) + NL).encode('utf-8'))   # ### v1.40.6: appended beneath a bank already written, never rewritten
    with open(p + '.tmp', 'wb') as f:
        f.write(b)
    os.replace(p + '.tmp', p)
    print(NL.join(L))
    print('%s data/%s_standing_dry.txt' % ('appended to' if prior else 'written', act))
    return final


def check(names, dry_text, staged_sha):
    """None, or the fault, for a commit staging `names`: where a tools/standing/ file is staged, the dry bank staged beside it, its foot CLEAN or
    PENDING, and each staged standing file named at its staged sha256 (staged_sha: name -> sha256 of the staged blob's LF bytes). Pure."""
    std = [n for n in names if n.startswith('tools/standing/')]
    if not std:
        return None
    if not dry_text:
        return 'tools/standing/ staged (%s) without the record`s dry over it: data/<act>_standing_dry.txt not staged' % ', '.join(std[:4])
    dry_text = last_reading(dry_text)   # ### v1.40.6: the last reading alone, its foot and its file rows
    m = FOOT.search(dry_text)
    if not m:
        return 'the standing dry bank carries no foot'
    if m.group(1) == 'NOT CLEAN':
        return 'the standing dry reads NOT CLEAN'
    rows = dict(FILEROW.findall(dry_text))
    off = [n for n in std if rows.get(n) != staged_sha.get(n)]
    if off:
        return 'staged standing files not at the sha256 the dry ran over: %s' % ', '.join(off[:4])
    return None


if __name__ == '__main__':
    if sys.argv[1:2] != ['run']:
        sys.exit(__doc__)
    sys.exit(0 if run() != 'NOT CLEAN' else 1)
