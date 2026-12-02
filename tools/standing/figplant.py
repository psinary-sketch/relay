# -*- coding: utf-8 -*-
"""standing/figplant.py -- v1.40.2, (R385)(1)(e), b775: THE PLANT OF THE FOUR STANDING FIGURE ARMS.

The four standing figure arms of the checks template (tools/standing/fold/checks.tpl) -- G-CORRESPONDENCE-CURRENCY, G-README-CURRENCY
and G-PARTNER-COPIES, each read by fig_ok (the figure no more than the previous act's), and G-SISTER-PINS, read by sister_pins_ok (the
figure 0, the faces named, no pin moved) -- shared one plant, tools/b703_checks.py _raise_fig, which raised the figure by one from its own
value. Where the figure has fallen below the previous act's, the raised copy can still read no more than the previous figure and pass: at
b774 G-CORRESPONDENCE-CURRENCY read 0 against b773's 1, its raised copy 1 passed, its control could not show the arm failing, and the arm
was withheld (data/b774_checks.txt :223). By the author's word at b774's seal, entered as (R385)(1)(e): the plant raises the figure to one
more than the previous act's figure. The checks template binds its _raise_fig to raise_fig below, after b703's helpers; tools/b703_checks.py
is not edited.

THE PLANTED CONTROL (`control`): (a) the template read -- the four arms found in ARMS_ALL by name, each arm's plant `_raise_fig(S, <key>)`
and its predicate (fig_ok on its key, or sister_pins_ok), and _raise_fig bound to this module's raise_fig after b703's binding; (b) for
each arm, three states -- b774's figures against b773's (data/b774_standing_figures.json, data/b773_standing_figures.json, the state of
b774's suite), a planted fallen figure (3 before, 1 now) and a planted equal figure (1 and 1) -- read unplanted, with b703's plant and
with this one: this plant's copy must FAIL in every state, and b703's copy passing where the figure has fallen is printed as the defect
reproduced. AS WANTED where (a) holds and every copy of this plant fails.

  python -X utf8 -u tools/standing/figplant.py control            prints; writes nothing
  python -X utf8 -u tools/standing/figplant.py control --bank     writes data/standing_figure_plant_controls.txt (LF), once per version
Written by the Write tool at b775's step zero and committed before its first run ((R385) N2).
"""
import copy
import io
import json
import os
import re
import sys
import time

S_ = os.path.dirname(os.path.abspath(__file__))
T = os.path.dirname(S_)
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
NL = '\n'
VERSION = 'v1.40.2'
BANK = os.path.join(D, 'standing_figure_plant_controls.txt')
ARMS = (('G-CORRESPONDENCE-CURRENCY', 'correspondence', 'fig_ok'), ('G-README-CURRENCY', 'readme', 'fig_ok'),
        ('G-PARTNER-COPIES', 'partners', 'fig_ok'), ('G-SISTER-PINS', 'pins', 'sister_pins_ok'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')


def raise_fig(S, key):
    """the plant: the figure at `key` set to one more than the previous act's figure (S['fig_prev'][key]['figure'] + 1; 0 + 1 where the
    previous act has none), on a copy of S['fig'] put into S as b703's helpers put (S returned)."""
    d = copy.deepcopy(S['fig'])
    p = ((S.get('fig_prev') or {}).get(key) or {}).get('figure')
    d[key] = dict(d.get(key) or {}, figure=(p if isinstance(p, int) else 0) + 1)
    S['fig'] = d
    return S


def _c3():
    if T not in sys.path:
        sys.path.insert(0, T)
    import b703_checks as C3
    return C3


def template_read(text):
    """(a): [(arm, found, plant_ok, pred_ok)] and whether _raise_fig is bound to this module after b703's binding."""
    out = []
    for name, key, pred in ARMS:
        m = re.search(r"\('%s',[^\n]*\n\s+lambda S: ([^\n]*?), lambda S: (_raise_fig\(S, '(\w+)'\))\)" % re.escape(name), text)
        want_pred = "fig_ok(S, '%s')" % key if pred == 'fig_ok' else 'sister_pins_ok(S)'
        out.append((name, bool(m), bool(m) and m.group(3) == key, bool(m) and m.group(1) == want_pred))
    L = text.split(NL)
    b3 = [i for i, l in enumerate(L) if re.match(r'^_rl, _mut, _live, _planted, _raise_fig, fig_ok, sister_pins_ok = C3\.', l)]
    bf = [i for i, l in enumerate(L) if re.match(r'^_raise_fig = FIGP\.raise_fig\b', l)]
    imp = [i for i, l in enumerate(L) if re.match(r'^from standing import figplant as FIGP\b', l)]
    bound = len(b3) == 1 and len(bf) == 1 and len(imp) == 1 and b3[0] < imp[0] < bf[0]
    return out, bound


def states():
    rd = lambda n: json.load(io.open(os.path.join(D, n), encoding='utf-8'))   # noqa: E731
    f74, f73 = rd('b774_standing_figures.json'), rd('b773_standing_figures.json')
    out = [('b774`s figures against b773`s (the state of b774`s suite)', {k: f74[k] for k in ('correspondence', 'readme', 'partners', 'pins')},
            {k: f73[k] for k in ('correspondence', 'readme', 'partners', 'pins')})]
    for what, now, before in (('a planted fallen figure, 1 against 3', 1, 3), ('a planted equal figure, 1 against 1', 1, 1)):
        fig = dict((k, dict(figure=now)) for k in ('correspondence', 'readme', 'partners'))
        fig['pins'] = dict(figure=0, faces=['planted'], moved=[])
        prev = dict((k, dict(figure=before)) for k in ('correspondence', 'readme', 'partners', 'pins'))
        out.append((what, fig, prev))
    return out


def control():
    C3 = _c3()
    preds = dict(fig_ok=C3.fig_ok, sister_pins_ok=lambda S, _k=None: C3.sister_pins_ok(S))
    tpl = io.open(os.path.join(S_, 'fold', 'checks.tpl'), encoding='utf-8').read()
    arms, bound = template_read(tpl)
    L = ['standing/figplant.py %s -- THE PLANTED CONTROL OF THE FOUR STANDING FIGURE ARMS` PLANT ((R385)(1)(e), the author`s word at b774`s seal) '
         '(%s)' % (VERSION, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())), '',
         '## (a) THE TEMPLATE READ (tools/standing/fold/checks.tpl, the working file)']
    for name, found, plant_ok, pred_ok in arms:
        L.append('  %-28s found %s ; its plant _raise_fig on its key %s ; its predicate as named %s' % (name, found, plant_ok, pred_ok))
    L.append('  _raise_fig bound to standing/figplant.py raise_fig after b703`s binding: %s' % bound)
    a_ok = bound and all(f and p and q for _n, f, p, q in arms)
    L += ['', '## (b) EACH ARM`S COPY: unplanted ; with b703`s plant (the figure + 1) ; with this plant (the previous act`s figure + 1)']
    fails, n, old_pass_fallen = 0, 0, []
    for what, fig, prev in states():
        L.append('  ### %s' % what)
        for name, key, pred in ARMS:
            S0 = dict(fig=copy.deepcopy(fig), fig_prev=copy.deepcopy(prev))
            p = (lambda S: preds[pred](S, key)) if pred == 'fig_ok' else (lambda S: preds[pred](S))
            live = p(copy.deepcopy(S0))
            old = p(C3._raise_fig(copy.deepcopy(S0), key))
            new_s = raise_fig(copy.deepcopy(S0), key)
            new = p(new_s)
            n += 1
            fails += int(not new)
            fallen = isinstance((fig.get(key) or {}).get('figure'), int) and isinstance((prev.get(key) or {}).get('figure'), int) and fig[key]['figure'] < prev[key]['figure']
            if old and fallen:
                old_pass_fallen.append('%s (%s)' % (name, what.split(' (')[0]))
            L.append('    %-28s figure %s against %s ; unplanted %s ; b703`s copy (%s) %s ; this copy (%s) %s %s' % (
                name, (fig.get(key) or {}).get('figure'), (prev.get(key) or {}).get('figure'), 'PASS' if live else 'FAIL',
                C3._raise_fig(copy.deepcopy(S0), key)['fig'][key]['figure'], 'PASS' if old else 'FAIL', new_s['fig'][key]['figure'],
                'PASS' if new else 'FAIL', 'AS WANTED' if not new else '### NOT AS WANTED: THE MUTATED COPY PASSES'))
    ok = a_ok and fails == n
    L += ['', '  b703`s copy passing where the figure had fallen (the defect reproduced, b774`s withheld arm): %d %s' % (len(old_pass_fallen), old_pass_fallen or ''),
          '', '### ### **THE FIGURE ARMS` PLANT: THE TEMPLATE %s ; THIS PLANT`S COPIES FAILING %d OF %d ; %s**' % (
              'READ AS WANTED' if a_ok else '### NOT AS WANTED', fails, n, 'AS WANTED' if ok else 'NOT AS WANTED')]
    return ok, L


def main(argv):
    if argv[:1] != ['control']:
        print(__doc__)
        return 2
    ok, L = control()
    text = NL.join(L) + NL
    print(text, end='')
    if '--bank' in argv[1:]:
        s = text
        with open(BANK + '.tmp', 'wb') as f:
            f.write(s.encode('utf-8'))
        os.replace(BANK + '.tmp', BANK)
        print('  WRITTEN data/standing_figure_plant_controls.txt (%d lines)' % text.count(NL))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
