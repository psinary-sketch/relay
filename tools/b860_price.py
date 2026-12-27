"""b860 step zero, (R470)(3)(a), (b), (c): THE PRICE TABLE, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

Carried in b859's form (tools/b859_price.py). (R470)(3)(a): the figure of 3 hours is the navigator's, from b859, and the seat's table
governs by (b). The parts this act shares with b859 are priced from b859's step rows (data/b859_steps.json): the close (rows 13 to 18,
the root's wait of 95 s apart) and the ledger line (rows 11 to 13; this act enters two, priced at that figure once and a half). The parts
no act has made in this form (the thirty-nine read as published, in three parts of thirteen with the search of the descriptions; the
table of deposited beside pushed) are the seat's own estimates, each named. Where the sum passes 3 hours, the sum is the ceiling, to 4
hours and no further, with no miss entered ((3)(b)). The shares ((3)(c)): step zero whole before component 1; (17)(a) begun by hour 1.
The root's wait is set apart and priced at nought.
Writes data/b860_price.txt and data/b860_price.json, each new.

  python -X utf8 -u tools/b860_price.py dry|write
"""
import datetime as DT
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
CEIL = 3.0
CEIL_MAX = 4.0
A_BY = 1.0
PAUSED = 0.0
ROOT_WAIT_859 = 95        # ### b859's root's wait (data/b859_closing.txt :7)
# ### the seat's own estimates, each in hours
EST = dict(
    rest_sz=0.20,     # the list of (3)(d), the ferry scan, intake, readfirst, the token's place, the stepzero, events, defects and misses banks
    tools=0.40,       # the tool of the folders, the drafts tool (its door to a read alone, its delete list empty, no token), the ledger-lines tool and the close carried and set, run dry
    read39=0.60,      # (17)(a) with (c): the thirty-nine read at the site beside their folders, three parts of thirteen, each committed and pushed
    table=0.40,       # (17)(b): the table of deposited beside pushed, the kernels' tags and archives, the papers beside the gate, the monograph's files
)


def rows(act):
    return json.load(io.open(os.path.join(D, '%s_steps.json' % act), encoding='utf-8'))['rows']


def t(s):
    return DT.datetime.strptime(s[:19], '%Y-%m-%dT%H:%M:%S')


def span(act, a, b, ca, cb):
    r = rows(act)
    x, y = r[a - 1], r[b - 1]
    assert x['commit'].startswith(ca) and y['commit'].startswith(cb), (act, a, b, x['commit'], y['commit'])
    return dict(a=a, b=b, ca=ca, cb=cb, at_a=x['at'][11:19], at_b=y['at'][11:19], hx=(t(y['at']) - t(x['at'])).total_seconds() / 3600.0)


def at(h):
    return (T0 + DT.timedelta(hours=h)).isoformat() + 'Z'


OPEN = rows('b860')[0]
assert OPEN['commit'].startswith('208e2bef'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    close=span('b859', 13, 18, 'ac4f44ce', 'fbb50b23'),     # b859's close after its ledger line: the mend, the scans, the root's question and answer, the page, the root
    ledger=span('b859', 11, 13, '78b3cf7b', 'ac4f44ce'),    # b859's ledger and close tools set, its [L1] and its banks
)
CLOSE = round(LIKE['close']['hx'] - ROOT_WAIT_859 / 3600.0, 2)
LEDGER = round(LIKE['ledger']['hx'] * 1.5, 2)
PARTS = [
    ('(3)', 'SZ', 'THE REST OF STEP ZERO: the list of (3)(d), the ferry scan, intake, readfirst, the token`s place, the step-zero, events, defects and misses banks', EST['rest_sz'], 'the seat`s estimate'),
    ('(2)(hn)', 'SZ', 'THE FOUR TOOLS carried and set, the drafts tool`s search printed, its door to a read alone, its delete list empty, run dry with no call', EST['tools'], 'the seat`s estimate'),
    ('(17)(a)', 'C1', 'THE THIRTY-NINE AS PUBLISHED, three parts of thirteen, with the search of the descriptions of (17)(c)', EST['read39'], 'the seat`s estimate'),
    ('(17)(b)', 'C2', 'THE TABLE OF DEPOSITED BESIDE PUSHED, data/b860_deposited.txt', EST['table'], 'the seat`s estimate'),
    ('(9)', 'C3', 'THE LEDGER LINES [L1] AND [L2] TO OPEN_TRAILS, read back at the papers` remote', LEDGER, 'b859 rows 11 to 13, once and a half'),
]
SZ = round(SPENT + EST['rest_sz'] + EST['tools'], 2)
LO = round(SZ + sum(p[3] for p in PARTS[2:]) + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)

L = []
L.append('b860 -- STEP ZERO, (R470)(3)(a), (b), (c): THE PRICE TABLE, FROM b859`S STEP ROWS AND THE SEAT`S ESTIMATES, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b860_price.py, committed before its run; the parts b859 shares priced from data/b859_steps.json;')
L.append('### the parts no act has made in this form the seat`s own estimates ((3)(a): "the seat`s table governs by (b)"); its json data/b860_price.json written by the same run.')
L.append('### the opening row %s at %sZ ; spent at this run %.2f h ; paused %.2f h ; the root`s wait APART, priced at nought.' % (OPEN['commit'][:8], OPEN['at'][:19], SPENT, PAUSED))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): b859 rows 13 to 18 (%s to %s, %s to %s) %.2f h less its root`s wait %d s ; THE PRICE %.2f h' % (
    LIKE['close']['at_a'], LIKE['close']['at_b'], LIKE['close']['ca'], LIKE['close']['cb'], LIKE['close']['hx'], ROOT_WAIT_859, CLOSE))
L.append('')
L.append('## THE PARTS IN THE ORDER OF THE PARTS ((3)(e)): (17)(a) WITH (c), THEN (b), THEN (9)`S LEDGER LINES; THE PARTS OF STEP ZERO BEFORE THEM')
for cl, comp, words, hh, src in PARTS:
    L.append('  %-8s %-3s %s | %.2f h (%s)' % (cl, comp, words, hh, src))
L.append('')
L.append('## THE SUM AND THE CEILING ((3)(a), (b))')
L.append('  STEP ZERO WHOLE AND (17)(a) BEGUN AT HOUR %.2f (%s), THE SHARE OF (3)(c) BY HOUR %.2f: %s' % (
    SZ, at(SZ), A_BY, 'WITHIN IT' if SZ <= A_BY else 'PAST IT BY %.2f h AT THE PRICE, THE SHARE GOVERNING: (17)(a) BEGUN AFTER HOUR %.2f IS AN EVENT' % (SZ - A_BY, A_BY)))
L.append('  THE SUM %.2f h ; THE CEILING TAKEN %.2f h (%s)' % (LO, CEIL_TAKEN, 'the 3 h of (3)(a)' if LO <= CEIL else ('the sum, within 4 h, no miss entered' if LO <= CEIL_MAX else 'the 4 h cap')))
L.append('  THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and the waits apart; a pause or a wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE DEFAULT ((3)(c)): a read not made by hour %.2f is printed NOT READ WITH ITS CAUSE and carried.' % BEGIN_CLOSE)
L.append('')
L.append('### ### **THE PRICE TABLE: THE SUM %.2f h, THE CEILING %.2f h ; THE RECORD CLOSE %.2f h, BEGUN BY HOUR %.2f ; (17)(a) PRICED TO BEGIN AT HOUR %.2f AGAINST ITS SHARE BY HOUR %.2f ; THE ROOT`S WAIT APART.**' % (
    LO, CEIL_TAKEN, CLOSE, BEGIN_CLOSE, SZ, A_BY))
TXT = NL.join(L) + NL
# ### the json in b859's keys, which the carried close tool reads (ceiling_taken_h, begin_close_h, last_gate_begin_h: here (17)(a)'s hour)
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_max_h=CEIL_MAX, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT,
         paused_h=PAUSED, sum_h=LO, close_h=CLOSE, begin_close_h=BEGIN_CLOSE, last_gate_begin_h=A_BY, a_by_h=A_BY,
         a_priced_at_h=SZ, step_zero_whole_h=SZ, tools_h=EST['tools'], ledger_h=LEDGER, estimates=EST,
         waits_apart=['root'])
print(TXT)
if sys.argv[1:] == ['write']:
    for name, body in (('b860_price.txt', TXT), ('b860_price.json', json.dumps(J, indent=1, ensure_ascii=False) + NL)):
        p = os.path.join(D, name)
        with io.open(p, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s read back %s' % (name, 'EQUAL' if io.open(p, encoding='utf-8', newline='').read() == body else 'DIFFERS'))
else:
    print('DRY, NOTHING WRITTEN')
