# -*- coding: utf-8 -*-
"""standing/legacy.py -- THE ACT-NUMBERED PREDECESSOR MODULES THE FOLDED TOOLS IMPORT, BY NAME ((R333)(2)(i), the author`s word:
Option 2). THE STATED EXCEPTION TO tools/standing/act.py`S RULE: tools/standing/fold.py`s import finder lets an act-numbered import
through only where it is a folded tool or is named here. Written at b723 by tools/b723_fold.py legacy from the imports written in
the folded tools and, followed, in the modules they reach; their flattening priced and carried to b724 (data/b723_fold.txt).
v1.5.0 ((R335)(2)(iii), b725): b644_record removed -- served from its standing copy tools/standing/routes/b644_record.py (fold.py's
RouteLoader); 191 names remain, listed with their price in data/b725_standing_v150.txt. v1.39.0 ((R382)(4) [S1], b772): b307_handoff_census,
b378_lockgate and b722_llm_line added, the predecessors the standing lock gate and address scan (tools/standing/fold/lockgate.tpl,
address_scan.tpl) import when fold.py serves them; 194 names. v1.39.21 ((R382)(5), b772): (5) read equal (data/b772_replay_prepush.txt,
data/b772_replay_root.txt), so the rebuilt tools serve from the act after this one: CARRIED names the first act each slice serves, COPIES
the act-numbered copies made no more from it, ROUTES each slice's route, and in_force(slice, act) the gate the slices' tools read."""
NAMES = (
    'b300_regspec',
    'b302_correspondence',
    'b303_correspondence',
    'b303_source',
    'b305_source',
    'b307_handoff_census',
    'b327_bridge_pairs',
    'b327_faces_row',
    'b327_faces_rows',
    'b378_lockgate',
    'b378_terminals',
    'b551_record',
    'b558_record',
    'b560_record',
    'b561_record',
    'b562_record',
    'b563_record',
    'b564_record',
    'b565_record',
    'b566_record',
    'b569_record',
    'b601_checks',
    'b601_record',
    'b602_record',
    'b604_record',
    'b604_rows',
    'b610_census',
    'b616_claims',
    'b616_record',
    'b618_record',
    'b619_census',
    'b626_record',
    'b626_worklist',
    'b632_record',
    'b632_worklist',
    'b633_census',
    'b633_record',
    'b633_worklist',
    'b634_elab',
    'b634_record',
    'b634_worklist',
    'b635_elab',
    'b635_record',
    'b635_worklist',
    'b637_record',
    'b637_worklist',
    'b638_record',
    'b638_worklist',
    'b639_record',
    'b639_worklist',
    'b640_record',
    'b640_worklist',
    'b641_record',
    'b641_worklist',
    'b643_record',
    'b643_worklist',
    'b644_worklist',
    'b645_record',
    'b645_worklist',
    'b646_record',
    'b646_worklist',
    'b647_record',
    'b647_worklist',
    'b652_checks',
    'b652_record',
    'b652_worklist',
    'b671_worklist',
    'b672_checks',
    'b672_record',
    'b672_regspec',
    'b672_worklist',
    'b677_citation',
    'b682_citation',
    'b695_worklist',
    'b696_worklist',
    'b697_worklist',
    'b698_record',
    'b698_worklist',
    'b699_worklist',
    'b700_worklist',
    'b701_worklist',
    'b702_worklist',
    'b703_checks',
    'b703_record',
    'b703_regspec',
    'b703_standing_figures',
    'b703_worklist',
    'b704_checks',
    'b704_read_arm',
    'b704_record',
    'b704_regspec',
    'b704_worklist',
    'b705_checks',
    'b705_record',
    'b705_regspec',
    'b705_standing_figures',
    'b705_worklist',
    'b706_checks',
    'b706_citation',
    'b706_record',
    'b706_regspec',
    'b706_standing_figures',
    'b706_worklist',
    'b707_checks',
    'b707_record',
    'b707_regspec',
    'b707_worklist',
    'b708_checks',
    'b708_record',
    'b708_regspec',
    'b708_worklist',
    'b709_checks',
    'b709_record',
    'b709_regspec',
    'b709_tests',
    'b709_worklist',
    'b710_checks',
    'b710_citation',
    'b710_closing',
    'b710_fit',
    'b710_record',
    'b710_regspec',
    'b710_standing',
    'b710_worklist',
    'b711_checks',
    'b711_closing',
    'b711_record',
    'b711_regspec',
    'b711_tests',
    'b711_worklist',
    'b712_checks',
    'b712_closing',
    'b712_record',
    'b712_regspec',
    'b712_tests',
    'b712_worklist',
    'b713_checks',
    'b713_closing',
    'b713_record',
    'b713_regspec',
    'b713_tests',
    'b713_worklist',
    'b714_checks',
    'b714_closing',
    'b714_pilot',
    'b714_record',
    'b714_regspec',
    'b714_tests',
    'b714_worklist',
    'b715_checks',
    'b715_closing',
    'b715_record',
    'b715_regspec',
    'b715_tests',
    'b715_worklist',
    'b716_checks',
    'b716_closing',
    'b716_record',
    'b716_regspec',
    'b716_tests',
    'b716_worklist',
    'b717_checks',
    'b717_closing',
    'b717_record',
    'b717_regspec',
    'b717_tests',
    'b717_worklist',
    'b718_checks',
    'b718_closing',
    'b718_record',
    'b718_regspec',
    'b718_standing',
    'b718_tests',
    'b718_worklist',
    'b719_arms',
    'b719_checks',
    'b719_closing',
    'b719_record',
    'b719_regspec',
    'b719_tests',
    'b719_worklist',
    'b720_checks',
    'b720_closing',
    'b720_record',
    'b720_regspec',
    'b720_tests',
    'b720_worklist',
    'b721_tests',
    'b721_worklist',
    'b722_llm_line',
    'b722_tests',
    'b722_worklist',
    'b723_tests',
    'b723_worklist',
)

# ### v1.39.21, (R382)(5)'s first sentence, b772: THE REBUILT TOOLS SERVE FROM THE ACT AFTER THIS ONE. Each slice of (R382)(4) serves from the
# ### act named here; in_force(slice, act) reads it, a replay's child (RELAY_REPLAY_DIR set) being in force for every slice, as (5)'s replay ran
# ### them. b772's own close runs on the tools as carried from b771 ((R382)(8)): no slice is in force at b772 outside a replay.
CARRIED = {'S1': 'b773', 'S2': 'b773', 'S3': 'b773', 'S4': 'b773', 'S5': 'b773'}

# ### THE ACT-NUMBERED COPIES, MADE NO MORE FROM THE ACT CARRIED NAMES FOR [S1]: (the copy, the standing tool serving in its place). The copies
# ### of the acts before it stand as written; none is removed. Two readers still find a copy by its path, each run before its own commit
# ### (the one-call tool at every add and commit, the hook at every call), so neither is changed at b772 ((R382) N2): tools/standing/commit.py
# ### run_scan and carry_check (tools/<act>_address_scan.py) and tools/standing/limits.py's row for tools/<act>_prepaths.py.
COPIES = (
    ('tools/<act>_carry.py', 'tools/standing/fold.py carry --act <act> (tools/standing/fold/carry.tpl)'),
    ('tools/<act>_lockgate.py', 'tools/standing/fold.py lockgate --act <act> (tools/standing/fold/lockgate.tpl)'),
    ('tools/<act>_prepaths.py', 'tools/standing/fold.py prepaths --act <act> (tools/standing/fold/prepaths.tpl)'),
    ('tools/<act>_address_scan.py', 'tools/standing/fold.py address_scan --act <act> (tools/standing/fold/address_scan.tpl)'),
    ('the blocks every act shares, copied into tools/acts/<act>.py by the carry',
     'tools/standing/fold/arms.py, taken by a module holding the ARMS line; the act file written by tools/standing/actfile.py from the ruling`s block'),
)

# ### EACH SLICE'S ROUTE FROM THE ACT CARRIED NAMES FOR IT (the slices [S2] to [S5] replace no act-numbered file).
ROUTES = {
    'S1': 'tools/standing/fold.py <carry|lockgate|prepaths|address_scan> [args] --act <act>; tools/standing/actfile.py for the act file',
    'S2': 'tools/standing/intake.py dry <act>, its one dry run inside step zero',
    'S3': 'tools/standing/statecache.py, read by the suite (tools/standing/fold/checks.tpl) where in_force("S3", act)',
    'S4': 'tools/standing/card.py write <act> after each row; card.py ritual <act> <session> after a summary, its count incremental',
    'S5': 'tools/standing/rootprompt.py default <act> <key> <question json>, where tools/standing/defaults.py in_force(act)',
}


def in_force(slice_, act):
    """True in a replay's child (RELAY_REPLAY_DIR set), or where `act` is at or after the act CARRIED names for the slice; False for no act."""
    import os
    import re
    if os.environ.get('RELAY_REPLAY_DIR'):
        return True
    first = CARRIED.get(slice_)
    num = lambda a: int(re.sub(r'\D', '', str(a)) or 0)   # noqa: E731
    return bool(first) and bool(act) and num(act) >= num(first)


# ### v1.40.0, (R384)(10)(d) as the author's word of 2026-12-01 amends it, (1) and (2), b774: THE RULING'S MOVES. An act that deposits nothing
# ### may move runs of its close to the deposit act by the author's word, banked as an amendment row of data/<act>_amendments.json carrying
# ### `deposits` false, `moves` (the runs' keys, below) and, for a run another read stands in for, `stands_in` {key: that read's bank}. The
# ### seal (tools/standing/close.py, the parts' runs on the previous act's banks) and the close order (tools/act_close.py close_refuses) read
# ### them here and set the moved runs aside; an act that deposits, or whose bank carries no row with `moves`, reads as before.
MOVE_KEYS = {
    'prev': 'the pass in the previous act`s mode (the parts` runs on the previous act`s banks, read by the seal, tools/standing/close.py)',
    'postpush': 'the post-push suite (the close`s step [20], data/<act>_checks_postpush.txt)',
    'mirror': 'the mirror (the close`s step [23], data/<act>_mirror.txt)',
    'project_set': 'the Project set (tools/project_set.py at the close)',
}
MOVE_EVIDENCE = {'postpush': 'data/<act>_checks_postpush.txt', 'mirror': 'data/<act>_mirror.txt'}   # the close order's evidence of a moved step


def moves(act, dd=None):
    """the act's moves, dict(deposits, moves, stands_in, row): read from the last row of data/<act>_amendments.json (in `dd`, the relay's data
    folder by default) that carries `moves`; row is that row's number in the bank. Where no row carries `moves`, or the row does not say
    `deposits` false, the act deposits and nothing is moved. A key outside MOVE_KEYS refuses."""
    import io
    import json
    import os
    dd = dd or os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'data')
    p = os.path.join(dd, '%s_amendments.json' % act)
    rows = []
    if act and os.path.exists(p):
        with io.open(p, encoding='utf-8') as f:
            rows = [(i, r) for i, r in enumerate(json.load(f).get('rows') or [], 1) if r.get('moves')]
    if not rows:
        return dict(deposits=True, moves=(), stands_in={}, row=None)
    i, r = rows[-1]
    bad = [m for m in r['moves'] if m not in MOVE_KEYS]
    if bad:
        raise SystemExit('### THE MOVES OF data/%s_amendments.json ROW %d NAME %s, OUTSIDE %s -- REFUSED' % (act, i, bad, sorted(MOVE_KEYS)))
    if r.get('deposits') is not False:
        return dict(deposits=True, moves=(), stands_in={}, row=i)
    return dict(deposits=False, moves=tuple(r['moves']), stands_in=dict(r.get('stands_in') or {}), row=i)


def moved(act, key, dd=None):
    """True where the act deposits nothing and its ruling's moves (moves() above) name the run `key`."""
    return key in moves(act, dd)['moves']
