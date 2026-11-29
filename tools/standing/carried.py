# -*- coding: utf-8 -*-
"""standing/carried.py -- THE CARRY OF (R382)'S SLICES AND ITS CONTROLS ((R382)(5)'s first sentence, tools/standing/ v1.39.21, b772). Written
by the Write tool; committed before it runs ((R382) N2).

(5) read equal: the 116 verdicts of b771's pre-push suite equal on the rebuilt tools with G-SEAL-HASHES and G-TRAIL-CARRIES-SEAL read apart by
the author's word, each of their sixteen files changed by a slice (data/b772_replay_prepush.txt), and b771's root 284f73fe recomputed
(data/b772_replay_root.txt). So the rebuilt tools serve from the act after this one: tools/standing/legacy.py names it for each slice
(CARRIED), the act-numbered copies made no more (COPIES) and each slice's route (ROUTES), and in_force(slice, act) is the gate; [S5]'s gate
(tools/standing/defaults.py in_force) reads CARRIED as written at v1.39.16, and [S3]'s cache, inserted in the shared suite template, reads it
from v1.39.21 (tools/standing/statecache.py ACT and in_force, tools/standing/fold/checks.tpl), so that b772's own close runs as carried from
b771 ((R382)(8)).

  python -X utf8 -u tools/standing/carried.py controls [--bank]   the controls; with --bank written to data/<act>_carried_controls.txt and .json
"""
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.dirname(HERE)
RELAY = os.path.dirname(TOOLS)
NL = '\n'
for _p in (HERE, TOOLS):
    if _p not in sys.path:
        sys.path.insert(0, _p)


def _version():
    with open(os.path.join(HERE, 'VERSION'), encoding='utf-8') as fh:
        return fh.read().strip()


class _Env:
    """one environment variable set or removed for a block, restored after."""

    def __init__(self, name, value):
        self.name, self.value = name, value

    def __enter__(self):
        self.saved = os.environ.pop(self.name, None)
        if self.value is not None:
            os.environ[self.name] = self.value

    def __exit__(self, *a):
        os.environ.pop(self.name, None)
        if self.saved is not None:
            os.environ[self.name] = self.saved


def controls():
    import legacy as LG
    import defaults as DF
    import statecache as SC
    import fold as F
    out = []

    def case(name, ok, read):
        out.append((name, bool(ok), read))

    with _Env('RELAY_REPLAY_DIR', None):
        acts = ('b771', 'b772', 'b773', 'b800', None)
        want = (False, False, True, True, False)
        got = dict((s, tuple(LG.in_force(s, a) for a in acts)) for s in sorted(LG.CARRIED))
        case('G1 legacy.in_force outside a replay: b771 and b772 not in force, b773 and b800 in force, no act not, for each slice',
             sorted(LG.CARRIED) == ['S1', 'S2', 'S3', 'S4', 'S5'] and all(v == want for v in got.values()),
             'CARRIED %s ; %s' % (json.dumps(LG.CARRIED, sort_keys=True), ' '.join('%s=%s' % (s, ''.join('T' if x else 'F' for x in v)) for s, v in got.items())))
        case('G2 [S5]`s gate (defaults.in_force) agrees with legacy.in_force("S5"): b772 not in force, b773 in force',
             (DF.in_force('b772'), DF.in_force('b773')) == (False, True) == (LG.in_force('S5', 'b772'), LG.in_force('S5', 'b773')),
             'defaults b772 %s b773 %s' % (DF.in_force('b772'), DF.in_force('b773')))
    with _Env('RELAY_REPLAY_DIR', os.path.join(RELAY, 'no-such-replay')):
        r = [LG.in_force(s, 'b772') for s in sorted(LG.CARRIED)]
        case('G3 a replay`s child: every slice in force at b772, as (5)`s replay ran them', all(r), 'b772 in a replay %s' % r)
    saved_act = SC.ACT
    try:
        with _Env('RELAY_REPLAY_DIR', None), _Env('RELAY_STATE_CACHE', None):
            SC.ACT = 'b772'
            g4 = (SC.in_force(), SC.load('carried-control-key'), SC.store('carried-control-key', {'x': 1}), SC.patch_readers(None, None))
            case('G4 [S3] at b772 outside a replay: the cache neither read nor written, the transcript readers as they stand, the reason naming CARRIED',
                 g4[0] is False and g4[1][0] is None and 'CARRIED' in g4[1][1] and g4[2][0] is False and g4[2][1] == [] and 'AS THEY STAND' in g4[3]
                 and not os.path.exists(SC._path('carried-control-key')), 'in_force %s ; load %r ; store %r' % (g4[0], g4[1][1], g4[2][:2]))
            SC.ACT = 'b773'
            g5 = SC.in_force()
            SC.ACT = None
            g6 = SC.in_force()
            case('G5 [S3] at b773 in force, and with no act (the unit controls) in force', g5 is True and g6 is True, 'b773 %s ; None %s' % (g5, g6))
            SC.ACT = 'b773'
            with _Env('RELAY_STATE_CACHE', 'off'):
                g7 = (SC.in_force(), SC.off_reason())
            case('G6 RELAY_STATE_CACHE=off still turns the cache off where [S3] serves', g7 == (False, 'OFF (RELAY_STATE_CACHE=off)'), repr(g7))
    finally:
        SC.ACT = saved_act
    F.install()
    rend = {}
    for a in ('b771', 'b772'):
        try:
            rend[a] = F.render(a, 'checks')
        except Exception as e:   # noqa: BLE001 -- a render that fails is the control's reading
            rend[a] = '### RENDER FAILED: %s' % type(e).__name__
    line = lambda a: "    _SC.ACT = '%s'" % a   # noqa: E731
    gated = "if _SC.in_force() else ('-', None)"
    case('G7 the suite template rendered at b771 and b772 sets the act for the cache and computes its key only where it is in force',
         all(line(a) in rend[a].split(NL) and gated in rend[a] for a in rend),
         ' ; '.join('%s: act line %s, gated key %s' % (a, line(a) in rend[a].split(NL), gated in rend[a]) for a in sorted(rend)))
    named = [t for t in F.ACT_TOOLS if sum(1 for c, _s in LG.COPIES if c == 'tools/<act>_%s.py' % t) == 1]
    case('G8 the four act tools fold.py serves each named once among the copies, the routes keyed as CARRIED, the names 194 as at v1.39.0',
         len(named) == len(F.ACT_TOOLS) == 4 and len(LG.COPIES) == 5 and sorted(LG.ROUTES) == sorted(LG.CARRIED) and len(LG.NAMES) == 194,
         'named %s ; copies %d ; routes %s ; names %d' % (named, len(LG.COPIES), sorted(LG.ROUTES), len(LG.NAMES)))
    r9 = subprocess.run([sys.executable, '-X', 'utf8', '-u', os.path.join(HERE, 'statecache.py'), 'controls'], capture_output=True, text=True,
                        encoding='utf-8', errors='replace', cwd=RELAY)
    import re
    foot = [m for m in (re.search(r'UNIT CONTROLS : (\d+) OF (\d+) AS WANTED', l) for l in (r9.stdout or '').split(NL)) if m]
    case('G9 [S3]`s unit controls at v1.39.21 (no act set): every control as wanted', bool(foot) and foot[-1].group(1) == foot[-1].group(2)
         and int(foot[-1].group(2)) >= 15, foot[-1].group(0) if foot else '### NO FOOT (exit %d)' % r9.returncode)
    return out


def main(argv):
    if not argv or argv[0] != 'controls':
        sys.exit(__doc__)
    with open(os.path.join(RELAY, 'data', 'act_current.json'), encoding='utf-8') as fh:
        act = json.load(fh)['act']
    at = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    res = controls()
    n_ok = sum(1 for _n, ok, _r in res if ok)
    L = ['%s -- THE CARRY OF (R382)`S SLICES: THE GATES` CONTROLS ((R382)(5)`s first sentence; tools/standing/carried.py, tools/standing/ %s, %s)' % (
        act, _version(), at), '']
    for n, ok, r in res:
        L.append('  %-13s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', n))
        L.append('                READ: %s' % r)
    L += ['', '### ### **THE CARRY`S CONTROLS : %d OF %d AS WANTED.**' % (n_ok, len(res))]
    print(NL.join(L))
    if '--bank' in argv:
        base = os.path.join(RELAY, 'data', '%s_carried_controls' % act)
        body = NL.join(L) + NL
        js = json.dumps(dict(act=act, at=at, version=_version(), cases=[dict(name=n, ok=ok, read=r) for n, ok, r in res], ok=n_ok,
                             of=len(res)), indent=1) + NL
        for ext, text in (('.txt', body), ('.json', js)):
            with open(base + ext + '.tmp', 'w', encoding='utf-8', newline='\n') as fh:
                fh.write(text)
            os.replace(base + ext + '.tmp', base + ext)
        print('written data/%s_carried_controls.txt and .json' % act)
    sys.exit(0 if n_ok == len(res) else 1)


if __name__ == '__main__':
    main(sys.argv[1:])
