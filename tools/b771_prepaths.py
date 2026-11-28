# -*- coding: utf-8 -*-
"""b771 -- THE PROBE-PATH REFUSAL PRINTED BEFORE THE LOCK GATE, N2: standing.probes.refusal over the relay's tracked paths, its controls first,
the bank written whatever it reads. Reads git; writes data/b771_pathrefusal.txt alone. Carried from tools/b770_prepaths.py, the act's names set
(Component 4, the Write tool, 08:42Z).

  python -X utf8 -u tools/b771_prepaths.py [--bank]
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'standing'))
import probes as P   # noqa: E402

ACT = 'b771'
BANK = os.path.join(ROOT, 'data', 'b771_pathrefusal.txt')
PLANTS = ('data/b771_probe_act.txt', 'data/b771_checks_act.txt', 'data/b771_exercise_standing-a1.json', 'data/b771_mid_exercise_act.json')


def main():
    names = [n for n in subprocess.run(['git', '-C', ROOT, 'ls-files'], capture_output=True, text=True, encoding='utf-8').stdout.split('\n') if n]
    L = ['b771 -- THE PROBE-PATH REFUSAL, N2, READ BEFORE THE LOCK GATE: standing.probes.refusal OVER THE RELAY`S TRACKED PATHS', '', '## THE CONTROLS FIRST']
    good = 0
    for p in PLANTS:
        r, _l = P.refusal(ACT, names + [p])
        good += bool(r)
        L.append('  a planted %-40s refused: %s' % (p, r))
    L += ['### CONTROLS %d OF %d AS WANTED' % (good, len(PLANTS)), '', '## THE PATHS READ']
    refused, lines = P.refusal(ACT, names)
    L += lines
    L += ['', '### ### **THE PROBE-PATH REFUSAL : %s ; %d TRACKED PATHS READ ; CONTROLS %d OF %d.**' % ('REFUSES' if refused else 'CLEAR', len(names), good, len(PLANTS))]
    if '--bank' in sys.argv:
        with open(BANK, 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(L) + '\n')
    print(L[-1])


if __name__ == '__main__':
    main()
