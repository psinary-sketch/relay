# b784 -- (R394)(8): THE README OF PLACE-papers, by part 4 and the author's word [W19].
#   The README as it stands at the papers' HEAD is copied whole and unedited to meta/README_through_2026-12-06.md; part 4's text is then
#   written as README.md, compared with part 4's digest and read back. Where meta/ holds a file of that name already, nothing of (8) is written.
# Modes:
#   check     -- writes nothing; runs the controls and prints what write would do
#   write     -- the controls first; then, if each condition holds, the copy and the new README, each read back from the working tree
#   readback  -- after the papers' commit: both files read at the papers' HEAD and at its remote-tracking main, each against its digest
# No line of either file is printed; no folder is printed: the papers' place is K.PP, read from the worklist and shown as <papers>.
import hashlib, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import b784_worklist as K
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

RELAY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PP = K.PP
PART4 = os.path.join(RELAY, 'data', 'PART_4_THE_README_OF_PLACE_PAPERS_REWRITTEN_FOR_THE_LABORATORYS_OWN_WORKERS.md')
PART4_SIZE, PART4_SHA = 7666, 'aad577f87f1bf81f'          # (R394) PATHS, the author's word: part 4 by its size and the opening of its sha256
OLD_SIZE, OLD_SHA = 26620, '0a4e3e31b45931ef'              # the README at the papers' HEAD as the ruling's scope read and step zero found it
README = 'README.md'
KEPT = 'meta/README_through_2026-12-06.md'
BANK = os.path.join(RELAY, 'data', 'b784_readme.txt')

def sha(b):
    return hashlib.sha256(b).hexdigest()

def git(*a):
    r = subprocess.run(['git', '-C', PP] + list(a), capture_output=True)
    return r.returncode, r.stdout

def blob(rev, path):
    rc, out = git('cat-file', '-p', '%s:%s' % (rev, path))
    return out if rc == 0 else None

def work(path):
    p = os.path.join(PP, path)
    return open(p, 'rb').read() if os.path.exists(p) else None

def tracked(rev, path):
    rc, out = git('ls-tree', '--name-only', rev, '--', path)
    return rc == 0 and out.strip() != b''

def conditions(head_readme, work_readme, part4, kept_head, kept_work):
    """the conditions of (8), each a (name, held) pair; write runs only if every one holds"""
    c = []
    c.append(('meta/ holds no file of that name, at HEAD or in the working tree', kept_head is None and kept_work is None))
    c.append(('the README at HEAD is %d bytes, sha256 %s' % (OLD_SIZE, OLD_SHA), head_readme is not None and len(head_readme) == OLD_SIZE and sha(head_readme).startswith(OLD_SHA)))
    c.append(('the working README equals its blob at HEAD', work_readme is not None and work_readme == head_readme))
    c.append(('part 4 is %d bytes, sha256 %s, LF, no BOM' % (PART4_SIZE, PART4_SHA), part4 is not None and len(part4) == PART4_SIZE and sha(part4).startswith(PART4_SHA)
              and not part4.startswith(b'\xef\xbb\xbf') and b'\r' not in part4))
    return c

OUT = []
def say(s=''):
    print(s)
    OUT.append(s)

def controls():
    """planted cases on bytes in memory; nothing touches the papers"""
    good_old = b'x' * 10
    rows = []
    def ok(name, cond):
        rows.append((name, bool(cond)))
    # (1) a kept copy already standing refuses
    global OLD_SIZE, OLD_SHA, PART4_SIZE, PART4_SHA
    keep = (OLD_SIZE, OLD_SHA, PART4_SIZE, PART4_SHA)
    p4 = b'# t\n'
    OLD_SIZE, OLD_SHA, PART4_SIZE, PART4_SHA = len(good_old), sha(good_old)[:16], len(p4), sha(p4)[:16]
    try:
        held = lambda c: all(h for _, h in c)
        ok('PLANTED: every condition holding passes', held(conditions(good_old, good_old, p4, None, None)))
        ok('PLANTED: a kept copy at HEAD refuses', not held(conditions(good_old, good_old, p4, b'k', None)))
        ok('PLANTED: a kept copy in the working tree alone refuses', not held(conditions(good_old, good_old, p4, None, b'k')))
        ok('PLANTED: a README of another digest refuses', not held(conditions(b'y' * 10, b'y' * 10, p4, None, None)))
        ok('PLANTED: a working README unlike its blob refuses', not held(conditions(good_old, good_old + b'!', p4, None, None)))
        ok('PLANTED: part 4 with one byte changed refuses', not held(conditions(good_old, good_old, b'# u\n', None, None)))
        for name, bad in (('PLANTED: part 4 with a BOM refuses, its size and digest the expected ones', b'\xef\xbb\xbf# t\n'),
                          ('PLANTED: part 4 with CRLF refuses, its size and digest the expected ones', b'# t\r\n')):
            PART4_SIZE, PART4_SHA = len(bad), sha(bad)[:16]   # only the BOM or CR arm can fire
            ok(name, not held(conditions(good_old, good_old, bad, None, None)))
        PART4_SIZE, PART4_SHA = len(p4), sha(p4)[:16]
    finally:
        OLD_SIZE, OLD_SHA, PART4_SIZE, PART4_SHA = keep
    # (2) the worklist's papers' place is a git work tree, and its HEAD resolves
    rc, out = git('rev-parse', '--is-inside-work-tree')
    ok('the papers\' place a work tree', rc == 0 and out.strip() == b'true')
    ok('the kept name stands under meta/ and is not README.md', KEPT.startswith('meta/') and KEPT != README)
    return rows

def main(mode):
    say('b784 -- (R394)(8): THE README OF PLACE-papers BY PART 4 AND [W19], mode %s, tools/b784_readme.py' % mode)
    say('### the papers shown as <papers>; no line of either file printed')
    rows = controls()
    for n, h in rows:
        say('  %-92s %s' % (n, 'AS WANTED' if h else 'NOT AS WANTED'))
    good = all(h for _, h in rows)
    say('### THE CONTROLS: %d OF %d AS WANTED' % (sum(1 for _, h in rows if h), len(rows)))
    if not good:
        say('### ### **REFUSED: A CONTROL NOT AS WANTED ; NOTHING WRITTEN.**')
        return 1
    rc, headb = git('rev-parse', 'HEAD')
    head = headb.decode().strip()[:8]
    if mode == 'readback':
        rc2, ob = git('rev-parse', 'refs/remotes/origin/main')
        origin = ob.decode().strip()[:8]
        new = blob('HEAD', README); kept = blob('HEAD', KEPT)
        newo = blob('refs/remotes/origin/main', README); kepto = blob('refs/remotes/origin/main', KEPT)
        part4 = open(PART4, 'rb').read()
        prev = blob('HEAD~1', README)
        r = [('README.md at HEAD equals part 4, %d bytes, sha256 %s' % (PART4_SIZE, PART4_SHA), new == part4),
             ('meta copy at HEAD is %d bytes, sha256 %s, the earlier README whole' % (OLD_SIZE, OLD_SHA), kept is not None and len(kept) == OLD_SIZE and sha(kept).startswith(OLD_SHA)),
             ('the earlier README at HEAD~1 equals the meta copy', prev == kept),
             ('the remote-tracking main %s equals HEAD %s' % (origin, head), origin == head),
             ('both files at the remote-tracking main equal HEAD\'s', newo == new and kepto == kept),
             ('the commit changes these two files alone', git('diff', '--name-only', 'HEAD~1', 'HEAD')[1].decode().split() == sorted([KEPT, README]))]
        for n, h in r:
            say('  %-92s %s' % (n, 'EQUAL' if h else 'NOT EQUAL'))
        ok = all(h for _, h in r)
        say('### ### **(8) READ BACK: %s ; HEAD %s ; README.md %d bytes sha256 %s ; %s %d bytes sha256 %s.**' % (
            'EQUAL' if ok else 'NOT EQUAL', head, len(new or b''), sha(new or b'')[:16], KEPT, len(kept or b''), sha(kept or b'')[:16]))
        open(BANK, 'a', encoding='utf-8', newline='\n').write('\n'.join(OUT) + '\n')
        print('appended data/b784_readme.txt')
        return 0 if ok else 1
    head_readme = blob('HEAD', README); work_readme = work(README)
    kept_head = blob('HEAD', KEPT); kept_work = work(KEPT)
    part4 = open(PART4, 'rb').read() if os.path.exists(PART4) else None
    say('  the papers\' HEAD %s ; README.md at HEAD %s bytes, sha256 %s ; meta copy at HEAD %s, in the working tree %s' % (
        head, len(head_readme) if head_readme else 'ABSENT', sha(head_readme)[:16] if head_readme else '-', 'ABSENT' if kept_head is None else 'PRESENT', 'ABSENT' if kept_work is None else 'PRESENT'))
    say('  part 4: data/PART_4_THE_README_OF_PLACE_PAPERS_REWRITTEN_FOR_THE_LABORATORYS_OWN_WORKERS.md, %s bytes, sha256 %s' % (len(part4) if part4 else 'ABSENT', sha(part4)[:16] if part4 else '-'))
    c = conditions(head_readme, work_readme, part4, kept_head, kept_work)
    for n, h in c:
        say('  %-92s %s' % (n, 'HOLDS' if h else 'DOES NOT HOLD'))
    if not all(h for _, h in c):
        say('### ### **(8): A CONDITION DOES NOT HOLD ; NOTHING OF (8) WRITTEN.**')
        if mode == 'write':
            open(BANK, 'a', encoding='utf-8', newline='\n').write('\n'.join(OUT) + '\n')
        return 1
    if mode == 'check':
        say('### ### **(8) CHECK: EVERY CONDITION HOLDS ; WRITE WOULD COPY README.md WHOLE TO %s AND WRITE PART 4 AS README.md ; NOTHING WRITTEN.**' % KEPT)
        return 0
    kp = os.path.join(PP, KEPT)
    os.makedirs(os.path.dirname(kp), exist_ok=True)
    with open(kp, 'xb') as f:          # exclusive: refuses if the file appeared since the check
        f.write(head_readme)
    with open(os.path.join(PP, README), 'wb') as f:
        f.write(part4)
    k2 = work(KEPT); n2 = work(README)
    r = [('the meta copy read back equals the README at HEAD, byte for byte', k2 == head_readme),
         ('README.md read back equals part 4, byte for byte', n2 == part4)]
    for n, h in r:
        say('  %-92s %s' % (n, 'EQUAL' if h else 'NOT EQUAL'))
    ok = all(h for _, h in r)
    say('### ### **(8) WRITTEN: %s ; %s %d bytes sha256 %s ; README.md %d bytes sha256 %s ; FOR THE PAPERS\' COMMIT BY THE ONE-CALL TOOL.**' % (
        'EQUAL' if ok else 'NOT EQUAL', KEPT, len(k2), sha(k2)[:16], len(n2), sha(n2)[:16]))
    open(BANK, 'a', encoding='utf-8', newline='\n').write('\n'.join(OUT) + '\n')
    print('appended data/b784_readme.txt')
    return 0 if ok else 1

if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1] not in ('check', 'write', 'readback'):
        print('usage: b784_readme.py check|write|readback')
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
