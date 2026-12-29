# -*- coding: utf-8 -*-
"""b864 step zero, (R474)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b855_price.py's form, priced from the step rows of b855 and b862 as (3)(a) names (b855: seven editions by 18 keys, seven gates
with items 0, seven entries without a question, (5)(d) over 10 keys, seven lines of ERRATA; b862: its ledger line and its close), with
b863's close beside b862's, and the seat's own estimates where no act before has priced the part in this form (the row of [S] by the
ledger tool in b839's form; the four kernels of (17) with their levelling; the table of (17)(g)). This act holds three editions by 12
keys of groups E and V, the checks of (5)(a) to (c) and (e), the search of (7), three gates, the entries, (5)(d) over the 9 keys of
group E, three lines of ERRATA, (17) in four kernels and [L1]. EACH PART SCALED to this act's count where its part is a paper's or a
key's (the editions by keys, the gates and the entries by papers, the ERRATA lines by papers, (5)(d) by keys of its group), unscaled
where it is a fixed procedure or a walk of the twenty (the tools, the checks and search, the ledger line, the close). The close is
priced first, the larger of b862's and b863's, each with its root's wait apart. Where the sum passes 4 hours, the sum is the ceiling, to
6 hours and no further, with no miss entered ((3)(b)). The shares ((3)(c)): step zero whole before component 1; the gates the part after
the source's row, the editions, the checks of (5)(a) to (c) and (e) and the search, ahead of every other; the last gate read begun by
hour 2, with no default; (17) begun by hour 2.5. The root's wait and the wait of (6)(e) are set apart; no pause stands at this table.
No module is built, no toolchain is called and no dispatch is priced ((15)).
Writes data/b864_price.txt and data/b864_price.json, each new.

  python -X utf8 -u tools/b864_price.py dry|write
"""
import datetime as DT
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
CEIL = 4.0
CEIL_MAX = 6.0
LAST_GATE_BY = 2.0
KERNELS_BY = 2.5
PAUSED = 0.0
NPAPERS = 3
NKEYS = 12
NKEYS_E = 9
NKERNELS = 4
ROOT_WAIT_862 = 1241        # ### b862's root's wait (data/b862_closing.txt :7)
ROOT_WAIT_863 = 3508        # ### b863's root's wait (data/b863_closing.txt :7)
# ### the seat's own estimates, each in hours
EST = dict(
    rest_sz=0.15,     # the list of files written after the lock, the ferry scan, intake, readfirst, the step-zero, events and defects banks
    source=0.15,      # (4)(e): the ledger tool in b839's form set to the one row of [S], the file found by size and digest, appended and read back at the papers' remote
    kernels=0.60,     # (17)(a) to (e) in four kernels, each pushed and its clone levelled before the next, each bank committed and the relay pushed
    table=0.15,       # (17)(g): the table of what is deposited beside what stands since, one row a record of data/b860_deposited.txt
)


def rows(act):
    return json.load(io.open(os.path.join(D, '%s_steps.json' % act), encoding='utf-8'))['rows']


def t(s):
    return DT.datetime.strptime(s[:19], '%Y-%m-%dT%H:%M:%S')


def span(act, a, b):
    r = rows(act)
    x, y = r[a - 1], r[b - 1]
    h = (t(y['at']) - t(x['at'])).total_seconds() / 3600.0
    return dict(act=act, a=a, b=b, at_a=x['at'][11:19], at_b=y['at'][11:19], ca=x['commit'][:8], cb=y['commit'][:8], h=round(h, 2), hx=h)


def show(s):
    return '%s rows %d to %d, %s to %s, %.2f h (%s to %s)' % (s['act'], s['a'], s['b'], s['at_a'], s['at_b'], s['h'], s['ca'], s['cb'])


def at(h):
    return (T0 + DT.timedelta(hours=h)).isoformat() + 'Z'


OPEN = rows('b864')[0]
assert OPEN['commit'].startswith('37a4082d'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    tools855=span('b855', 5, 9),      # b855's fourteen tools carried and set, the deposit tool mended, the dry runs and intake
    eds855=span('b855', 9, 14),       # b855's keys applied, seven editions, the registry blocks, pushed and read back
    chk855=span('b855', 14, 15),      # b855's re-pin reader, builder check, reader's scan, glossaries and search
    gates855=span('b855', 15, 22),    # b855's seven gate reads, each banked and pushed
    ent855=span('b855', 22, 30),      # b855's entry tool set and its seven entries without a question, the maps rebuilt
    sent855=span('b855', 30, 31),     # b855's (5)(d) over the 10 keys of group D
    err855=span('b855', 31, 34),      # b855's seven dated lines of ERRATA, pushed and read back
    ledger862=span('b862', 14, 16),   # b862's ledger-lines tool set, its [L1] pushed and read back
    close862=span('b862', 16, 20),    # b862's close: the close set, the scans, the root's question and answer, the page
    close863=span('b863', 14, 15),    # b863's close: the same
)
CHK = (('tools855', '777a8746', 'be5d2ea7'), ('eds855', 'be5d2ea7', '96e608d0'), ('chk855', '96e608d0', '246a99a0'),
       ('gates855', '246a99a0', '7b4d488a'), ('ent855', '7b4d488a', '1504be17'), ('sent855', '1504be17', '0ae079c1'),
       ('err855', '0ae079c1', 'ed28729f'), ('ledger862', 'bf62547e', 'c05457a5'), ('close862', 'c05457a5', '8986053f'),
       ('close863', '1faabadc', '25c7b56f'))
for k, a_, b_ in CHK:
    assert LIKE[k]['ca'] == a_ and LIKE[k]['cb'] == b_, (k, LIKE[k])


def h(k, sc=1.0, w=0):
    return sc * (LIKE[k]['hx'] - w / 3600.0)


CLOSE = round(max(h('close862', 1.0, ROOT_WAIT_862), h('close863', 1.0, ROOT_WAIT_863)), 2)
TOOLS = round(h('tools855'), 2)
EDS = round(h('eds855', NKEYS / 18.0), 2)
CHECK = round(h('chk855'), 2)
GATES = round(h('gates855', NPAPERS / 7.0), 2)
ENTRIES = round(h('ent855', NPAPERS / 7.0), 2)
SENT = round(h('sent855', NKEYS_E / 10.0), 2)
ERR = round(h('err855', NPAPERS / 7.0), 2)
LEDGER = round(h('ledger862'), 2)
KERN = round(EST['kernels'] + EST['table'], 2)
SZ = round(SPENT + EST['rest_sz'] + TOOLS, 2)
BEFORE_GATES = round(SZ + EST['source'] + EDS + CHECK, 2)
LAST_GATE_AT = round(BEFORE_GATES + GATES * (NPAPERS - 1) / NPAPERS, 2)
KERN_AT = round(BEFORE_GATES + GATES + ENTRIES + SENT + ERR, 2)
LO = round(SZ + EST['source'] + EDS + CHECK + GATES + ENTRIES + SENT + ERR + KERN + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
LAST_GATE_BEGIN = min(LAST_GATE_BY, BEGIN_CLOSE)
KERN_BEGIN = min(KERNELS_BY, BEGIN_CLOSE)

L = []
L.append('b864 -- STEP ZERO, (R474)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS AND THE SEAT`S ESTIMATES, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b864_price.py, committed before its run, from the step rows of b855 and b862 ((3)(a), (b)), with b863`s close beside b862`s,')
L.append('### each part scaled to this act`s %d editions by %d keys where its part is a paper`s or a key`s; the row of [S], (17) and its table by the seat`s own estimates; its json data/b864_price.json written by the same run.' % (NPAPERS, NKEYS))
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it; the root`s wait and the wait of (6)(e) printed apart and not counted.' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k in sorted(LIKE):
    L.append('  %-10s %s' % (k, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): the larger of b862`s and b863`s, each with its root`s wait apart; the root`s question before the closing page ((14))')
L.append('  b862: %.2f h less %d s = %.2f ; b863: %.2f h less %d s = %.2f ; THE PRICE %.2f h' % (
    LIKE['close862']['h'], ROOT_WAIT_862, h('close862', 1.0, ROOT_WAIT_862), LIKE['close863']['h'], ROOT_WAIT_863, h('close863', 1.0, ROOT_WAIT_863), CLOSE))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e): (4)(e), THEN (4), THEN (5)(a) TO (c) AND (e), THEN (7), THEN (6), THEN (5)(d), THEN (9)`S ERRATA, THEN (17), THEN [L1]')
L.append('  (3)      SZ  STEP ZERO SPENT %.2f h to this table ; THE REST OF STEP ZERO %.2f h (the seat`s estimate)' % (SPENT, EST['rest_sz']))
L.append('  (2)(hz)  SZ  THE TOOLS OF b855 AND OF b863 CARRIED, SET AND RUN DRY, the READMEs tool and the levelling route searched | %.2f h (b855 %.2f, unscaled)' % (TOOLS, LIKE['tools855']['h']))
L.append('  (4)(e)   C1  THE ROW OF [S] ENTERED IN BIBLIOGRAPHY.md, read back at the papers` remote | %.2f h (the seat`s estimate)' % EST['source'])
L.append('  (4)      C1  THE EDITIONS by the keys tool at %d keys in %d papers, with their REGISTRY blocks, pushed and read back | %.2f h (b855 %.2f by %d/18)' % (NKEYS, NPAPERS, EDS, LIKE['eds855']['h'], NKEYS))
L.append('  (5)(7)   C2  THE CHECKS OF (5)(a) TO (c) AND (e) AND THE SEARCH OF (7) | %.2f h (b855 %.2f, unscaled)' % (CHECK, LIKE['chk855']['h']))
L.append('  (6)      C3  THE THREE GATE READS, each banked and pushed before the next is begun | %.2f h (b855 %.2f by %d/7)' % (GATES, LIKE['gates855']['h'], NPAPERS))
L.append('  (6)      C3  THE ENTRIES, THE ONE QUESTION OF (6)(e) WHERE AN ITEM STANDS (its wait APART), THE MAPS REBUILT | %.2f h (b855 %.2f by %d/7)' % (ENTRIES, LIKE['ent855']['h'], NPAPERS))
L.append('  (5)(d)   C3  EACH SENTENCE, CELL AND LINE A KEY OF GROUP E WROTE SET BESIDE WHAT CARRIES IT, %d KEYS | %.2f h (b855 %.2f by %d/10)' % (NKEYS_E, SENT, LIKE['sent855']['h'], NKEYS_E))
L.append('  (9)      C4  THE THREE DATED LINES OF ERRATA | %.2f h (b855 %.2f by %d/7)' % (ERR, LIKE['err855']['h'], NPAPERS))
L.append('  (17)     C5  FOUR KERNELS, (a) TO (e), EACH PUSHED AND ITS CLONE LEVELLED BEFORE THE NEXT %.2f h, AND THE TABLE OF (17)(g) %.2f h | %.2f h (the seat`s estimates) ; BEGUN, AS PRICED, AT HOUR %.2f' % (EST['kernels'], EST['table'], KERN, KERN_AT))
L.append('  (9)      C6  [L1] TO OPEN_TRAILS, read back at the papers` remote | %.2f h (b862 %.2f)' % (LEDGER, LIKE['ledger862']['h']))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R474)(3)(a), (b), (c)): 4 hours of the clock from the opening row, the root`s wait and the wait of (6)(e) apart, each printed with its length, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 4 hours end at %s with no pause and the waits apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + [S] %.2f + the editions %.2f + the checks and search %.2f + the gates %.2f + the entries %.2f + (5)(d) %.2f + ERRATA %.2f + (17) %.2f + [L1] %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SZ, EST['source'], EDS, CHECK, GATES, ENTRIES, SENT, ERR, KERN, LEDGER, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 6 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and the waits apart; a pause or a wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; THE GATES THE PART AFTER THE SOURCE`S ROW, THE EDITIONS, THE CHECKS OF (5)(a) TO (c) AND (e) AND THE SEARCH, AHEAD OF EVERY OTHER ; '
         'THE LAST GATE READ BEGUN BY HOUR %.2f, %s ; (17) BEGUN BY HOUR %.2f, %s (the ruling`s hours 2 and 2.5 or the close`s hour %.2f, whichever is sooner); '
         'A GATE READ HAS NO DEFAULT: each of the three is made, and where one is not begun by its hour the seat goes on to it and prints the hour; '
         'a reading of (5)(d) not made by the hour the close must begin is printed NOT READ WITH ITS CAUSE; a kernel of (17) not reached by that hour is printed NOT PLACED WITH ITS CAUSE and carried' % (
             LAST_GATE_BEGIN, at(LAST_GATE_BEGIN), KERN_BEGIN, at(KERN_BEGIN), BEGIN_CLOSE))
L.append('    THE PRICE`S OWN HOUR FOR THE LAST GATE READ: %.2f, %s -- %s' % (LAST_GATE_AT, at(LAST_GATE_AT), 'BEFORE THE RULING`S HOUR' if LAST_GATE_AT <= LAST_GATE_BEGIN else 'AFTER THE RULING`S HOUR: THE GATE IS GONE ON TO, ITS HOUR PRINTED, NO DEFAULT'))
L.append('    THE PRICE`S OWN HOUR FOR (17): %.2f, %s -- %s' % (KERN_AT, at(KERN_AT), 'BEFORE THE RULING`S HOUR' if KERN_AT <= KERN_BEGIN else 'AFTER THE RULING`S HOUR: A KERNEL NOT REACHED BY THE CLOSE`S HOUR IS PRINTED NOT PLACED WITH ITS CAUSE'))
L.append('')
L.append('## THE TOOLCHAIN ((15)): no module built, no toolchain called, no Lean file in a commit ; THE DISPATCH CAP 0')
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (the larger of b862`s and b863`s, the waits apart), BEGUN BY HOUR %.2f ; '
         'THE LAST GATE BEGUN BY HOUR %.2f (PRICED AT %.2f), NO DEFAULT ; (17) BY HOUR %.2f (PRICED AT %.2f) ; THE SUM %.2f h AGAINST 4 h ; THE CEILING %.2f h ; THE WAITS APART ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, CLOSE, BEGIN_CLOSE, LAST_GATE_BEGIN, LAST_GATE_AT, KERN_BEGIN, KERN_AT, LO, CEIL_TAKEN))
TXT = NL.join(L) + NL
# ### the json in b855's keys (tools/b855_price.py), which the close tool reads (ceiling_taken_h, begin_close_h, last_gate_begin_h)
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_max_h=CEIL_MAX, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED,
         like={k: dict((a, b) for a, b in v.items() if a != 'hx') for k, v in LIKE.items()},
         close_record=dict(price=CLOSE, root_wait_862_s=ROOT_WAIT_862, root_wait_863_s=ROOT_WAIT_863), begin_close_h=BEGIN_CLOSE,
         last_gate_begin_h=LAST_GATE_BEGIN, last_gate_priced_h=LAST_GATE_AT, gate_default=None,
         kernels_begin_h=KERN_BEGIN, kernels_priced_h=KERN_AT, kernels_h=KERN, estimates=EST, tools_h=TOOLS, leftovers_h=0.0,
         editions_h=EDS, check_h=CHECK, sentences_h=SENT, gates_h=GATES, entries_h=ENTRIES, errata_h=ERR, ledger_h=LEDGER,
         rest_sz_h=EST['rest_sz'], step_zero_whole_h=SZ,
         scales=dict(editions=NKEYS / 18.0, sentences=NKEYS_E / 10.0, gates=NPAPERS / 7.0, entries=NPAPERS / 7.0, errata=NPAPERS / 7.0),
         waits_apart=['root', '(6)(e)'], sum_h=LO, dispatch_cap=0)
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
print(TXT)
if sys.argv[1:] == ['write']:
    for name, body in (('b864_price.txt', TXT), ('b864_price.json', json.dumps(J, indent=1, ensure_ascii=False) + NL)):
        p = os.path.join(D, name)
        with io.open(p, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s %d bytes' % (name, len(body.encode('utf-8'))))
elif sys.argv[1:] != ['dry']:
    sys.exit('usage: dry|write')
