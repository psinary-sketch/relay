# -*- coding: utf-8 -*-
"""standing/actfile.py -- THE ACT MODULE DIVIDED: ITS STANDING ARMS AND ONE ACT FILE GENERATED FROM A RULING'S BLOCK ((R382)(4) [S1],
v1.39.0, b772). Written by the Write tool; committed before it runs ((R382) N2).

An act's module (tools/acts/<act>.py) is blocks -- each SECTION and each OVERRIDE from its marker line to its end line -- and the lines
between them (its head, its DEAD and PENDING declarations). A block whose text, its act's four names written as tokens, is the same at each
of the acts read is a STANDING ARM: it is written once to tools/standing/fold/arms.py, and fold.py gives it to each module holding the line
#⟪ARMS⟫ that does not hold that key itself. The ACT FILE is the rest: the lines between the blocks, the line #⟪ARMS⟫, and each block that is
no standing arm; `new` writes an act's file from its ruling's block (BLOCK BEGIN ... BLOCK END, one `key: value` a line), the block's keys
as the section `block 1` (ACT_BLOCK, read by any tool through fold.sections), and the act before's own blocks carried by the code
substitution of tools/standing/carry.py, each that reads a ruling or an act's banks stubbed as that carry stubs it.

  python -X utf8 -u tools/standing/actfile.py arms <act> <act> ... [--write]     the arms equal at each act named; --write writes arms.py
  python -X utf8 -u tools/standing/actfile.py divide <act> [--out <path>]        the act's module less its standing arms (dry: counts)
  python -X utf8 -u tools/standing/actfile.py block <ferry bank>                 the block's keys, read and printed
  python -X utf8 -u tools/standing/actfile.py new <act> <ferry bank> [--out <path>]  the act's file from the block and the act before's

Nothing is written but by --write (arms.py alone) or --out (the path given, refused inside tools/acts/ unless it is the act's own file).
"""
import hashlib
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
T = os.path.dirname(HERE)
ROOT = os.path.dirname(T)
NL = '\n'
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import fold as F    # noqa: E402

MARKER = re.compile(r'(?m)^#⟪(?:SECTION (\w+) (\d+)|OVERRIDE (\w+) MARK ([0-9a-f]{12}) (\d+)|OVERRIDE (\w+) (\d+) (\d+))[^\n]*⟫\n')
END = F.END
TOKENS = ('⟪ACT⟫', '⟪PREV⟫', '⟪RUL⟫', '⟪PRUL⟫')
HEAD = ('# -*- coding: utf-8 -*-\n'
        '# tools/standing/fold/arms.py -- THE STANDING ARMS (v1.39.0, (R382)(4) [S1]): the blocks of the act modules whose text, the act names as\n'
        '# tokens, was the same at each act read (%s), written by tools/standing/actfile.py arms; fold.py gives each to a module holding the line\n'
        '# #⟪ARMS⟫ that does not hold its key. Edited by no hand: written again by its tool.\n\n')


def rd(p):
    with open(p, 'rb') as f:
        return f.read().decode('utf-8')


def blocks(text):
    """[(key, start, end)] in order: key ('S', tool, n) | ('O', tool, mark, count) | ('L', tool, first, last); the span from the marker
    line's start to the end line's end."""
    out, i = [], 0
    while True:
        m = MARKER.search(text, i)
        if not m:
            return out
        e = text.find(END, m.end())
        if e < 0:
            raise SystemExit('### A BLOCK WITH NO END LINE AT OFFSET %d -- NOTHING READ' % m.start())
        g = m.groups()
        key = ('S', g[0], int(g[1])) if g[0] else ('O', g[2], g[3], int(g[4])) if g[2] else ('L', g[5], int(g[6]), int(g[7]))
        out.append((key, m.start(), e + len(END)))
        i = e + len(END)


def tokenize(text, act):
    """the act's four names written as their tokens (a name not inside a longer word or a hyphenated branch name; a kept branch's name held)."""
    import carry as CR
    held = []

    def hold(m):
        held.append(m.group(0))
        return '\x01%d\x01' % (len(held) - 1)
    out = CR.KEPT_BRANCH.sub(hold, text)
    for tok, v in sorted(F.names(act).items(), key=lambda kv: TOKENS.index(kv[0])):
        out = re.sub(r'(?<![\w-])%s(?![0-9])' % re.escape(v), tok, out)
    return re.sub('\x01([0-9]+)\x01', lambda m: held[int(m.group(1))], out)


def module(act, text=None):
    return rd(os.path.join(T, 'acts', '%s.py' % act)) if text is None else text


def keyed(act, text=None):
    t = module(act, text)
    return t, [(k, s, e, tokenize(t[s:e], act)) for k, s, e in blocks(t)]


def arms(acts, texts=None):
    """[(key, tokenized block)]: the blocks equal, tokenized, at every act named, in the first act's order."""
    texts = texts or {}
    rows = [dict((k, tk) for k, _s, _e, tk in keyed(a, texts.get(a))[1]) for a in acts]
    return [(k, tk) for k, tk in rows[0].items() if all(r.get(k) == tk for r in rows[1:])]


def arms_text(acts, texts=None):
    return HEAD % ', '.join(acts) + ''.join(tk for _k, tk in arms(acts, texts))


def arms_keys(arms_src=None):
    """{key: tokenized block} of the standing arms file."""
    t = rd(F.ARMS_PATH) if arms_src is None else arms_src
    return dict((k, t[s:e]) for k, s, e in blocks(t))


def divide(act, text=None, arms_src=None):
    """(the act file's text, kept, dropped): the module less each block equal, tokenized, to its standing arm; the line #⟪ARMS⟫ after the
    module's first line."""
    t, rows = keyed(act, text)
    ak = arms_keys(arms_src)
    out, k0, kept, dropped = [], 0, 0, 0
    for k, s, e, tk in rows:
        out.append(t[k0:s])
        if ak.get(k) == tk:
            dropped += 1
        else:
            out.append(t[s:e])
            kept += 1
        k0 = e
    out.append(t[k0:])
    body = ''.join(out)
    if not F.ARMS_LINE.search(body):
        nl = body.find(NL) + 1
        body = body[:nl] + '#⟪ARMS⟫\n' + body[nl:]
    return body, kept, dropped


BLOCK = re.compile(r'(?ms)^BLOCK BEGIN\n(.*?)^BLOCK END$')


def read_block(ferry_text):
    """{key: value}: the block's `key: value` lines, in order; None where the ferry holds no block."""
    m = BLOCK.search(ferry_text.replace('\r', ''))
    if not m:
        return None
    out = {}
    for l in m.group(1).split(NL):
        if not l.strip():
            continue
        k, sep, v = l.partition(':')
        if not sep or not re.match(r'^[a-z_][a-z0-9_]*$', k.strip()):
            raise SystemExit('### THE BLOCK HOLDS A LINE THAT IS NO `key: value`: %r -- NOTHING READ' % l[:80])
        out[k.strip()] = v.strip()
    return out


def block_section(blk):
    return '#⟪SECTION block 1⟫\nACT_BLOCK = %s\n#⟪END⟫\n' % json.dumps(blk, ensure_ascii=False, indent=1)


def new(act, ferry_text, prev_text=None, arms_src=None):
    """(text, stubs): the act's file from its ruling's block and the act before's own blocks carried by the code substitution."""
    import carry as CR
    blk = read_block(ferry_text)
    if blk is None:
        raise SystemExit('### THE FERRY HOLDS NO BLOCK -- NOTHING WRITTEN')
    if blk.get('act') != act:
        raise SystemExit('### THE BLOCK NAMES THE ACT %r, NOT %s -- NOTHING WRITTEN' % (blk.get('act'), act))
    nm = F.names(act)
    prev = nm['⟪PREV⟫']
    before = F.names(prev)
    subs = ((prev, act), (before['⟪PREV⟫'], prev), (nm['⟪PRUL⟫'], nm['⟪RUL⟫']), (before['⟪PRUL⟫'], nm['⟪PRUL⟫']))
    own, _kept, _dropped = divide(prev, prev_text, arms_src)
    carried, stubs = CR.carry_module(own, subs, act)
    nl = carried.find('#⟪ARMS⟫\n') + len('#⟪ARMS⟫\n')
    return carried[:nl] + block_section(blk) + carried[nl:], stubs


def digest(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()


def _out_ok(act, path):
    ap = os.path.abspath(path)
    acts_dir = os.path.abspath(os.path.join(T, 'acts'))
    return not ap.startswith(acts_dir + os.sep) or ap == os.path.join(acts_dir, '%s.py' % act)


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    cmd, a = argv[0], argv[1:]
    out = a[a.index('--out') + 1] if '--out' in a else None
    if cmd == 'arms':
        acts = [x for x in a if re.match(r'^b\d{3}$', x)]
        t = arms_text(acts)
        n = len(blocks(t))
        print('### THE STANDING ARMS AT %s: %d BLOCKS, %d LINES ; sha256 %s' % (', '.join(acts), n, t.count(NL), digest(t)[:16]))
        if '--write' in a:
            with open(F.ARMS_PATH + '.tmp', 'wb') as fh:
                fh.write(t.encode('utf-8'))
            os.replace(F.ARMS_PATH + '.tmp', F.ARMS_PATH)
            print('written tools/standing/fold/arms.py')
        return 0
    if cmd == 'divide':
        t, kept, dropped = divide(a[0])
        print('### %s DIVIDED: %d BLOCKS IN THE ACT FILE, %d GIVEN BY THE STANDING ARMS ; %d LINES ; sha256 %s' % (a[0], kept, dropped, t.count(NL), digest(t)[:16]))
    elif cmd == 'block':
        blk = read_block(rd(a[0]))
        print('### THE BLOCK: %s' % ('NONE' if blk is None else '%d KEYS: %s' % (len(blk), ', '.join(blk))))
        return 0 if blk is not None else 1
    elif cmd == 'new':
        t, stubs = new(a[0], rd(a[1]))
        print('### %s`S FILE FROM ITS BLOCK: %d LINES, %d BLOCKS, STUBS %d ; sha256 %s' % (a[0], t.count(NL), len(blocks(t)), len(stubs), digest(t)[:16]))
    else:
        print(__doc__)
        return 2
    if out:
        if not _out_ok(a[0], out):
            print('### THE OUT PATH IS IN tools/acts/ AND NOT THE ACT`S OWN FILE -- NOTHING WRITTEN')
            return 2
        with open(out + '.tmp', 'wb') as fh:
            fh.write(t.encode('utf-8'))
        os.replace(out + '.tmp', out)
        print('written %s' % os.path.basename(out))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
