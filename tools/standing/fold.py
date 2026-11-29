# -*- coding: utf-8 -*-
"""standing/fold.py -- THE SEVEN CLOSE TOOLS AS ONE STANDING MODULE TAKING THE ACT ((R333)(2)(i), v1.3.0, on the author's word: Option 2).
Written whole at b723 by the Write tool.

The seven tools (checks, citation, closing, record, reg_gate, regspec, report) are one template each, tools/standing/fold/<tool>.tpl, the
lines every act shares, its act names as tokens (the act ⟪ACT⟫, the act before ⟪PREV⟫, the act's ruling ⟪RUL⟫, the ruling before ⟪PRUL⟫)
and its act's own lines as slots (⟪SLOT n⟫). An act's tool is the template rendered with that act's names and its slots filled from the
act's arms module, the sections file data/act_current.json names (`sections`, else tools/acts/<act>.py). The names are read from
data/act_current.json for the act and the act before it, and from its `replay` rows for an act before those; no act's figure stands here.

  load(act, tool)    the act's tool as a module, registered as <act>_<tool>; every name the tool reads from the act's worklist (the alias
                     its `import <act>_worklist as X` binds) checked against that worklist first, a missing name refusing the load
  install()          the import finder: an import of <act>_<tool> for an act with a sections file is that act's folded tool; such an act's
                     own other tools (its worklist, its carry, its components' tools) are its files; every other act-numbered import must
                     be named in tools/standing/legacy.py (the act-numbered predecessor modules, the stated exception to
                     tools/standing/act.py's rule), or it is refused. v1.5.0 ((R335)(2)(iii)): a predecessor copied under its own name
                     into tools/standing/routes/ is served from that copy (its code compiled from the copy, its __file__ the original's
                     path in tools/, so a source computing ROOT from __file__ reads the relay), and is named in legacy.py no more
  render(act, tool)  the act's tool as text

  python -X utf8 tools/standing/fold.py <tool> [args...] [--act bNNN]
                     runs the act's tool as `python tools/<act>_<tool>.py args...` runs it (its own __main__, tools/ first on the path),
                     the act from data/act_current.json unless --act names one

v1.39.0, b772, (R382)(4) [S1], THE ACT'S NUMBER AS AN ARGUMENT: the carry, the lock gate, the probe-path tool and the address scan
(ACT_TOOLS) are templates beside the seven, tools/standing/fold/<tool>.tpl, rendered with the act's names (from data/act_current.json or its
replay rows), an act's module optional for them; `fold.py <tool>` runs them, and the finder serves <act>_<tool> from its template where the
act has no act-numbered copy (a copy in tools/ is imported as before, so an act that carried its copies runs on them). An act's module that
holds the line #⟪ARMS⟫ takes the standing arms, tools/standing/fold/arms.py (the sections and overrides every act shares, their act names as
tokens), for each key it does not hold itself (tools/standing/actfile.py divides a module and writes an act's file from a ruling's block); a
module without that line renders as before.
"""
import hashlib
import importlib.abc
import importlib.util
import json
import linecache
import os
import re
import sys
import types

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS_DIR = os.path.dirname(HERE)
ROOT = os.path.dirname(TOOLS_DIR)
TPL_DIR = os.path.join(HERE, 'fold')
ROUTES_DIR = os.path.join(HERE, 'routes')   # ### v1.5.0: the predecessor routes copied under their own names
TOOLS =('checks', 'citation', 'closing', 'record', 'reg_gate', 'regspec', 'report')
ACT_TOOLS = ('address_scan', 'carry', 'lockgate', 'prepaths')   # ### v1.39.0, (R382)(4) [S1]: the act's number as an argument
ARMS_LINE = re.compile(r'(?m)^#⟪ARMS⟫$')                        # ### v1.39.0: a module taking the standing arms
ARMS_PATH = os.path.join(TPL_DIR, 'arms.py')
ACT_NAME = re.compile(r'^b\d{3}_\w+$')
SLOT = re.compile(r'(?m)^⟪SLOT (\d+)⟫\n')
SECTION = re.compile(r'(?m)^#⟪(SECTION|OVERRIDE) (\w+) (\d+)(?: (\d+))?( NOEOL)?(?: REPAIR ([\w()]+))?⟫\n')
# ### v1.15.0, (R345)(2)(ii), b734 defect (q): AN OVERRIDE KEYED TO A MARKER THE TOOL FINDS, NOT TO A LINE NUMBER. "#⟪OVERRIDE <tool> MARK <hash> <count>⟫": the template's <count> lines whose
# ### mark is <hash>, found by render wherever they stand, the same bytes found exactly once or refused; an edit above them moves nothing, an edit of them refuses. Count 0 inserts before the one
# ### line the mark reads. From b735 an act's override keyed by a number is refused; the acts before read as they did.
MARK = re.compile(r'(?m)^#⟪OVERRIDE (\w+) MARK ([0-9a-f]{12}) (\d+)( NOEOL)?(?: REPAIR ([\w()]+))?⟫\n')
MARK_FROM = 735
END = '#⟪END⟫\n'


class FoldRefused(ImportError):
    pass


def _rd(p):
    with open(p, 'rb') as f:
        return f.read().decode('utf-8')


def act_current():
    with open(os.path.join(ROOT, 'data', 'act_current.json'), encoding='utf-8') as f:
        return json.load(f)


def names(act):
    """the act's four names: ACT, PREV, RUL, PRUL -- from data/act_current.json for its act and the act before, else its replay rows."""
    ac = act_current()
    prev = 'b%d' % (int(act[1:]) - 1)
    if act == ac['act']:
        rul, prul = ac['ruling'], ac['prev_ruling']
    else:
        rp = ac.get('replay', {})
        if act not in rp or prev not in rp:
            raise FoldRefused('fold: %s or %s has no ruling in data/act_current.json (act or replay rows)' % (act, prev))
        rul, prul = rp[act]['ruling'], rp[prev]['ruling']
    return {'⟪ACT⟫': act, '⟪PREV⟫': prev, '⟪RUL⟫': rul, '⟪PRUL⟫': prul}


def sections_path(act):
    """the act's arms module: data/act_current.json's `sections` for its act, else tools/acts/<act>.py -- in a directory of its own, so
    no worklist's SEALED (os.listdir of tools/, every tools/<act>_*.py) takes it in."""
    ac = act_current()
    if act == ac['act'] and ac.get('sections'):
        return os.path.join(ROOT, *ac['sections'].split('/'))
    return os.path.join(TOOLS_DIR, 'acts', '%s.py' % act)


def has_sections(act):
    return os.path.isfile(sections_path(act))


def _parse(act, t=None):
    """(sections {(tool, n): text}, overrides {tool: [(first, last, text)]}) -- each the lines from its marker line to the next line
    "#⟪END⟫" (no source carries the mark, so the end cannot be mistaken; a marker ending " NOEOL" means the text's last line has no newline,
    the one written before the end line dropped). A SECTION fills the template's slot n; an OVERRIDE is the act's own lines in place of the
    template's lines first..last (1-based, inclusive; last = first - 1 inserts before first), the way an act changes a line every earlier
    act shares without changing their renders: the template stays, the act's module carries the change. Edited by the Edit tool."""
    t = _rd(sections_path(act)) if t is None else t   # ### v1.12.0: a module's text passed, a blob read at its commit
    secs, ovs = _parse_text(act, t)
    if ARMS_LINE.search(t):
        merge_arms(act, secs, ovs)
    return secs, ovs


def arms_text(act, arms=None):
    """v1.39.0: the standing arms with the act's names in place of their tokens."""
    t = _rd(ARMS_PATH) if arms is None else arms
    for tok, v in names(act).items():
        t = t.replace(tok, v)
    return t


def merge_arms(act, secs, ovs, arms=None):
    """v1.39.0: each standing arm the act's module does not hold itself (a section by its tool and slot, an override by its tool and mark),
    added to the module's parse in place."""
    a_secs, a_ovs = _parse_text(act, arms_text(act, arms))
    for k, v in a_secs.items():
        secs.setdefault(k, v)
    for tool, lst in a_ovs.items():
        have = set((f, l) for f, l, _x in ovs.get(tool, []))
        for f, l, x in lst:
            if (f, l) not in have:
                ovs.setdefault(tool, []).append((f, l, x))
    return secs, ovs


def _parse_text(act, t):
    secs, ovs, i = {}, {}, 0
    while True:
        m, k = SECTION.search(t, i), MARK.search(t, i)
        if k and (not m or k.start() < m.start()):
            e = t.find(END, k.end())
            if e < 0 or (e > k.end() and t[e - 1] != '\n'):
                raise FoldRefused('fold: %s module: OVERRIDE %s MARK %s has no end line' % (act, k.group(1), k.group(2)))
            text = t[k.end():e]
            ovs.setdefault(k.group(1), []).append((k.group(2), int(k.group(3)), text[:-1] if k.group(4) else text))
            if k.group(5):
                REPAIRS.setdefault(act, {})[(k.group(1), k.group(2))] = k.group(5)
            i = e + len(END)
            continue
        if not m:
            break
        e = t.find(END, m.end())
        if e < 0 or (e > m.end() and t[e - 1] != '\n'):
            raise FoldRefused('fold: %s module: %s %s %s has no end line' % (act, m.group(1), m.group(2), m.group(3)))
        text = t[m.end():e]
        if m.group(5):
            text = text[:-1]
        if m.group(1) == 'SECTION':
            secs[(m.group(2), int(m.group(3)))] = text
        else:
            if int(act[1:]) >= MARK_FROM:
                raise FoldRefused('fold: %s module: OVERRIDE %s %s keyed by a line number, refused from b%d; key it by a MARK ((R345)(2)(ii))' % (act, m.group(2), m.group(3), MARK_FROM))
            ovs.setdefault(m.group(2), []).append((int(m.group(3)), int(m.group(4)), text))
            if m.group(6):
                REPAIRS.setdefault(act, {})[(m.group(2), int(m.group(3)))] = m.group(6)
        i = e + len(END)
    return secs, ovs


REPAIRS = {}   # ### {act: {(tool, first): repair}} -- an OVERRIDE marked " REPAIR <name>": the act's named repair of a shared line


def sections(act):
    return _parse(act)[0]


def overrides(act):
    return _parse(act)[1]


def mark_of(lines):
    """v1.15.0: the mark of a span of template lines: its bytes hashed with the line ends stripped, twelve hex."""
    return hashlib.sha256(''.join(x.rstrip('\r\n') + '\n' for x in lines).encode('utf-8')).hexdigest()[:12]


def find_mark(tpl, mark, count, what=''):
    """v1.15.0: (first, last) of the span the mark names, read over the template's lines, refused unless found exactly once."""
    n = max(count, 1)
    hits = [i for i in range(len(tpl) - n + 1) if mark_of(tpl[i:i + n]) == mark]
    if len(hits) != 1:
        raise FoldRefused('fold: override %s MARK %s %d found %d times in the template, wanted once' % (what, mark, count, len(hits)))
    return hits[0] + 1, hits[0] + count


def render(act, tool, secs=None, ovs=None, tpl=None):
    tpl = (_rd(os.path.join(TPL_DIR, tool + '.tpl')) if tpl is None else tpl).splitlines(keepends=True)   # ### v1.15.0: a template's text passed, a blob read at its commit
    nm = names(act)
    if secs is None or ovs is None:
        s0, o0 = ({}, {}) if tool in ACT_TOOLS and not has_sections(act) else _parse(act)   # ### v1.39.0: no module needed for the four
        secs = s0 if secs is None else secs
        ovs = o0 if ovs is None else ovs
    at = {}
    for first, last, text in ovs.get(tool, []):
        if isinstance(first, str):
            first, last = find_mark(tpl, first, last, '%s %s' % (act, tool))
        if first < 1 or last < first - 1 or last > len(tpl) or first in at:
            raise FoldRefused('fold: %s override %s %d-%d out of the template (%d lines) or overlapping' % (act, tool, first, last, len(tpl)))
        if any(SLOT.match(tpl[j]) for j in range(first - 1, last)):
            raise FoldRefused('fold: %s override %s %d-%d covers a slot line' % (act, tool, first, last))
        at[first] = (last, text)
    out, i = [], 0
    while i < len(tpl):
        if i + 1 in at:
            last, text = at.pop(i + 1)
            out.append(text)
            if last >= i + 1:
                i = last
                continue
        l = tpl[i]
        m = SLOT.match(l)
        if m:
            k = (tool, int(m.group(1)))
            if k not in secs:
                raise FoldRefused('fold: %s has no section %s %s' % (act, tool, m.group(1)))
            out.append(secs[k])
        else:
            for tok, v in nm.items():
                l = l.replace(tok, v)
            out.append(l)
        i += 1
    if at:
        raise FoldRefused('fold: %s override(s) %s not reached' % (act, sorted(at)))
    return ''.join(out)


def worklist_names(act, text):
    """(alias, the names the text reads through the alias bound to <act>_worklist)."""
    m = re.search(r'(?m)^import %s_worklist as (\w+)' % act, text)
    if not m:
        return None, set()
    return m.group(1), set(re.findall(r'(?<![\w.])%s\.([A-Za-z_]\w*)' % m.group(1), text))


DEAD = re.compile(r'(?m)^#⟪DEAD (\w+) ([\w,]*)⟫$')


def dead(act):
    """{tool: set} -- the names the act's tool reads through its worklist alias on a route the act never runs, its worklist lacking them,
    each declared in the sections file by a line "#⟪DEAD <tool> <name,...>⟫": a missing name so declared is printed, not refused."""
    p = sections_path(act)
    if not os.path.isfile(p):
        return {}
    return dict((m.group(1), set(x for x in m.group(2).split(',') if x)) for m in DEAD.finditer(_rd(p)))


PENDING = re.compile(r'(?m)^#⟪PENDING (\w+) ([\w,]*)⟫$')


def pending(act):
    """{tool: set} -- the names the act's tool reads on routes the act has still to write for itself (carried from the act before, its
    worklist not yet carrying them): each printed on stderr at every load, never silent; the act's suite holds the set empty at its seal."""
    p = sections_path(act)
    if not os.path.isfile(p):
        return {}
    return dict((m.group(1), set(x for x in m.group(2).split(',') if x)) for m in PENDING.finditer(_rd(p)))


def missing_names(act, text, worklist=None):
    alias, used = worklist_names(act, text)
    if alias is None:
        return None, set(), set()
    wl = worklist if worklist is not None else importlib.import_module('%s_worklist' % act)
    return alias, used, set(n for n in used if not hasattr(wl, n))


def check_names(act, tool, text, worklist=None):
    """the names read through the act's worklist alias, each in its worklist or declared dead; an undeclared missing name refuses."""
    alias, used, missing = missing_names(act, text, worklist)
    pend = sorted(missing & pending(act).get(tool, set()))
    bad = sorted(missing - dead(act).get(tool, set()) - set(pend))
    if bad:
        raise FoldRefused('fold: %s_%s reads %d name(s) its worklist lacks, not declared dead or pending: %s' % (act, tool, len(bad), ', '.join(bad)))
    if pend:
        sys.stderr.write('### fold: %s_%s PENDING %d (routes the act has still to write; a call on one fails): %s\n' % (act, tool, len(pend), ', '.join(pend)))
    return sorted(used)


def _code(act, tool, text):
    fn = os.path.join(TOOLS_DIR, '%s_%s.py' % (act, tool))   # ### the path the tool had as a file: its own ROOT reads resolve as before
    linecache.cache[fn] = (len(text), None, text.splitlines(keepends=True), fn)
    return fn, compile(text, fn, 'exec')


def load(act, tool, worklist=None, name=None):
    text = render(act, tool)
    check_names(act, tool, text, worklist)
    fn, code = _code(act, tool, text)
    name = name or '%s_%s' % (act, tool)
    mod = types.ModuleType(name)
    mod.__file__ = fn
    mod.__fold__ = (act, tool)
    if name != '__main__':
        sys.modules[name] = mod
    try:
        exec(code, mod.__dict__)
    except BaseException:
        if name != '__main__':
            sys.modules.pop(name, None)
        raise
    return mod


def legacy():
    import legacy as L
    return set(L.NAMES)


class Finder(importlib.abc.MetaPathFinder, importlib.abc.Loader):
    def find_spec(self, fullname, path=None, target=None):
        if '.' in fullname or not ACT_NAME.match(fullname):
            return None
        act, tool = fullname[:4], fullname[5:]
        if tool in ACT_TOOLS and not os.path.isfile(os.path.join(TOOLS_DIR, fullname + '.py')):
            try:                            # ### v1.39.0: the act's tool from its template where the act has no copy and has names
                names(act)
                return importlib.util.spec_from_loader(fullname, self)
            except (FoldRefused, KeyError, ValueError, OSError):
                pass
        if tool in TOOLS and has_sections(act):
            return importlib.util.spec_from_loader(fullname, self)
        if has_sections(act) and tool not in TOOLS and os.path.isfile(os.path.join(TOOLS_DIR, fullname + '.py')):
            return None                     # ### a folded act's own tool beside the seven (its worklist, its carry, its components)
        if os.path.isfile(os.path.join(ROUTES_DIR, fullname + '.py')):
            return importlib.util.spec_from_loader(fullname, ROUTE_LOADER)   # ### v1.5.0: the standing copy
        if fullname in legacy():
            return None
        raise FoldRefused('fold: %s is act-numbered, neither a folded tool, a standing route nor named in tools/standing/legacy.py -- refused' % fullname)

    def create_module(self, spec):
        return None

    def exec_module(self, mod):
        act, tool = mod.__name__[:4], mod.__name__[5:]
        text = render(act, tool)
        check_names(act, tool, text)
        fn, code = _code(act, tool, text)
        mod.__file__ = fn
        mod.__fold__ = (act, tool)
        exec(code, mod.__dict__)


class RouteLoader(importlib.abc.Loader):
    """v1.5.0 ((R335)(2)(iii)): a predecessor served from its standing copy tools/standing/routes/<name>.py -- compiled from the copy (its
    tracebacks name the copy), executed with __file__ at the original's path in tools/ (ROOT read from __file__ stays the relay) and
    __route__ naming the copy."""

    def create_module(self, spec):
        return None

    def exec_module(self, mod):
        src = os.path.join(ROUTES_DIR, mod.__name__ + '.py')
        mod.__file__ = os.path.join(TOOLS_DIR, mod.__name__ + '.py')
        mod.__route__ = src
        exec(compile(_rd(src), src, 'exec'), mod.__dict__)


ROUTE_LOADER = RouteLoader()
FINDER = Finder()


def install():
    if HERE not in sys.path:
        sys.path.append(HERE)               # ### legacy.py, read by name
    if TOOLS_DIR not in sys.path:
        sys.path.insert(0, TOOLS_DIR)
    if FINDER not in sys.meta_path:
        sys.meta_path.insert(0, FINDER)


def main(argv):
    act = None
    if '--act' in argv:
        i = argv.index('--act')
        act = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
    if not argv or argv[0] not in TOOLS + ACT_TOOLS:
        sys.exit('usage: fold.py <%s> [args...] [--act bNNN]' % '|'.join(TOOLS + ACT_TOOLS))
    act = act or act_current()['act']
    tool = argv[0]
    sys.path[0] = TOOLS_DIR                 # ### as `python tools/<act>_<tool>.py` sets it
    install()
    sys.argv = [os.path.join(TOOLS_DIR, '%s_%s.py' % (act, tool))] + argv[1:]
    main_mod = sys.modules['__main__']
    text = render(act, tool)
    check_names(act, tool, text)
    fn, code = _code(act, tool, text)
    g = {'__name__': '__main__', '__file__': fn, '__builtins__': __builtins__, '__doc__': None, '__package__': None,
         '__spec__': None, '__loader__': None, '__fold__': (act, tool)}
    main_mod.__dict__.clear()
    main_mod.__dict__.update(g)
    exec(code, main_mod.__dict__)


if __name__ == '__main__':
    import fold as _F                       # ### the loader as its own module: the tool's run takes over __main__'s namespace
    _F.main(sys.argv[1:])
