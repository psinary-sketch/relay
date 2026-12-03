# -*- coding: utf-8 -*-
"""tools/b776_control_edition.py -- b776, (R386)(4)(g): THE CONTROL PAPER'S EDITION READ FROM REGISTRY, for check 29 and the entry.

(4)(g): "the standing suite's check 29 takes its expected edition from REGISTRY's row for the control paper, with a planted control,
committed before the command that uses it". Check 29 is the act module's section `checks 29` (tools/acts/b776.py), ENTRY_NEEDLES, read
by finding_ok (tools/standing/fold/checks.tpl :1420-:1423); its last needle is the entry's INTEGRATION line, which named
phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v0_2.md as a constant. The record's _integ_line composed the entry's line from the same
constant. Both now read the edition here.

THE READING: REGISTRY's row is read with every row update beneath its tables that names it, as the registry is read (its row and its
dated notes; the author's ruling of 2026-10-16, OPEN_TRAILS :14450, "REGISTRY is the source of truth"). The row 1.5c-24 (:180) gives
its File cell; each row-update table row whose ID cell is 1.5c-24 (b775's form, REGISTRY :1597, and b776's) gives the edition in its
fifth cell, "vX.Y (`path`)"; the last in the file's order is the edition current.

  control     the planted control: REGISTRY at the papers' b8a61c56 (the row alone), at cb89d930 (b775's row update) and at HEAD; a
              planted row update for the row naming a later file; one for another row; the row removed. Banked to
              data/b776_check29.txt (mode x); nothing else written.

Imported by tools/acts/b776.py (checks 29 and _integ_line); no git write; nothing fetched.
"""
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
NL = '\n'
ROW_ID = '1.5c-24'
CLUSTER, STAGE = 'The Epstein instance', 'CLUSTERED'
BANK = os.path.join(RELAY, 'data', 'b776_check29.txt')
PATH_RX = re.compile(r'`([^`]+\.md)`')


def _pp():
    sys.path.insert(0, T)
    import b776_worklist as K
    return K.PP


def registry(rev='HEAD'):
    r = subprocess.run(['git', '-C', _pp(), 'show', '%s:REGISTRY.md' % rev], capture_output=True)
    return r.stdout.decode('utf-8', 'replace').replace('\r', '') if r.returncode == 0 else None


def _cells(line):
    c = [x.strip() for x in line.split('|')]
    return c[1:-1] if len(c) >= 3 else []


def reading(reg):
    """[(line, how, path)] in the file's order: the row's File cell, then each row update naming the row"""
    out = []
    for i, l in enumerate((reg or '').split(NL), 1):
        c = _cells(l)
        if len(c) >= 4 and c[0] == ROW_ID:
            m = PATH_RX.search(c[2])
            out.append((i, 'the row`s File cell', m.group(1) if m else None))
        elif len(c) >= 5 and c[0].startswith('`REGISTRY.md:') and c[1] == ROW_ID:
            m = PATH_RX.search(c[4])
            out.append((i, 'a row update`s edition cell', m.group(1) if m else None))
    return out


def edition(reg=None):
    rd = reading(registry() if reg is None else reg)
    rows = [r for r in rd if r[1] == 'the row`s File cell']
    if len(rows) != 1 or any(p is None for _i, _h, p in rd):
        return None
    return rd[-1][2]


def integration_line(reg=None, strict=True):
    """strict (the record's composer): no edition read stops the composition. Not strict (check 29, read at the suite's import): the
    line names no edition, so that the check fails and the suite goes on."""
    ed = edition(reg)
    if ed is None:
        if strict:
            sys.exit('### REGISTRY DOES NOT NAME ONE ROW %s WITH ITS EDITIONS -- NOTHING COMPOSED' % ROW_ID)
        ed = '<NO EDITION READ FROM REGISTRY>'
    return 'INTEGRATION: cluster %s ; keystone %s ; stage %s' % (CLUSTER, ed, STAGE)


def control():
    import time
    head = registry()
    b8, cb = registry('b8a61c56'), registry('cb89d930')
    v = lambda s: 'phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_%s.md' % s   # noqa: E731
    later = (head or '') + NL + '| `REGISTRY.md:180` | 1.5c-24 | `%s`, v0.2 | `%s` | v9.9 (`%s`) | t | `%s:5` |' % (v('v0_2'), v('v1_1'), v('v9_9'), v('v9_9')) + NL
    other = (head or '') + NL + '| `REGISTRY.md:999` | 1.5c-99 | `x.md`, v0.1 | `x.md` | v9.9 (`%s`) | t | `x:5` |' % v('v9_9') + NL
    gone = NL.join(l for l in (head or '').split(NL) if not (_cells(l)[:1] == [ROW_ID]))
    hd = edition(head)
    rows = [('the papers` b8a61c56, b775`s base: the row alone', edition(b8), v('v0_2')),
            ('the papers` cb89d930, b775`s close: the row and b775`s row update', edition(cb), v('v1_0')),
            ('PLANTED: HEAD with a row update for 1.5c-24 naming v9_9 after the last', edition(later), v('v9_9')),
            ('PLANTED: HEAD with a row update for another row naming v9_9', edition(other), hd),
            ('PLANTED: HEAD with the row 1.5c-24 removed', edition(gone), None)]
    ctl = [(w, got == want, got, want) for w, got, want in rows]
    ctl.append(('the line composed at HEAD names the edition read at HEAD', hd is not None and integration_line(head).endswith(
        '; keystone %s ; stage %s' % (hd, STAGE)), hd, hd))
    nl_ = integration_line(gone, strict=False)
    ctl.append(('PLANTED: the row removed, the needle check 29 reads names no edition and the suite goes on', '<NO EDITION READ' in nl_,
                nl_.split(' ; ')[1], 'keystone <NO EDITION READ FROM REGISTRY>'))
    ok = all(c for _w, c, _g, _x in ctl)
    W = ['b776 -- (R386)(4)(g): CHECK 29`S EXPECTED EDITION, READ FROM REGISTRY`S ROW %s AND ITS ROW UPDATES, by tools/b776_control_edition.py '
         'control (%s)' % (ROW_ID, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())), '',
         '### the reading at HEAD: ' + ' ; '.join(':%d %s %s' % (i, h, p) for i, h, p in reading(head)),
         '### the edition at HEAD: %s' % hd, '', '## THE CONTROLS: words | read | wanted | verdict']
    W += ['  %s | %s | %s | %s' % (w, g, x, 'AS WANTED' if c else 'NOT AS WANTED') for w, c, g, x in ctl]
    W += ['', '### ### **CHECK 29: THE EDITION AT HEAD %s ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
        hd, sum(1 for _w, c, _g, _x in ctl if c), len(ctl), 'BANKED' if ok else 'HELD')]
    print(NL.join(W))
    if not ok:
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    with open(BANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(W) + NL)
    print('written data/b776_check29.txt')
    return 0


if __name__ == '__main__':
    if sys.argv[1:] == ['control']:
        sys.exit(control())
    sys.exit(__doc__)
