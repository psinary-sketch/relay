"""b857 step zero, (R467)(3)(a), (b), (c): THE PRICE TABLE, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

Carried in b856's form (tools/b856_price.py). (R467)(3)(a): the figure of 4 hours is the navigator's, from b856, and the seat's table
governs by (b). The parts this act shares with b856 are priced from b856's step rows (data/b856_steps.json): the close (rows 25 to 29, the
root's wait of 380 s apart) and the ledger line (rows 21 to 25, two lines there, one here, the span kept whole). The parts no act has made
in this form (the name set in the deposit copies, the printable copies made again, the drafts' files replaced, the licences, the relations,
the read back made again) are the seat's own estimates, each named. Where the sum passes 4 hours, the sum is the ceiling, to 6 hours and no
further, with no miss entered ((3)(b)). The shares ((3)(c)): step zero whole before component 1; (17)(a) begun by hour 1 and ahead of (b)
and (c). The root's wait and a wait of (17)(e) are set apart and priced at nought.
Writes data/b857_price.txt and data/b857_price.json, each new.

  python -X utf8 -u tools/b857_price.py dry|write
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
A_BY = 1.0
PAUSED = 0.0
ROOT_WAIT_856 = 380          # ### b856's root's wait (data/b856_closing.txt :7)
# ### the seat's own estimates, each in hours
EST = dict(
    rest_sz=0.25,     # the list of (3)(d), the ferry scan, intake, readfirst, the token's place, the stepzero, events, defects and misses banks
    tools=0.45,       # the tool of the folders, the drafts tool, the ledger-lines tool and the close carried and set, the search printed, run dry
    mono=0.45,        # (17)(a): the monograph's four lines, its printable copy from the page by a browser, read, its draft's files replaced
    nineteen=0.80,    # (17)(a): the two lines in each of the nineteen, the companions' copies, the printable copies, the drafts, four parts of five
    licences=0.20,    # (17)(b): the MIT id read from a draft that carries it, fourteen drafts and their page texts
    relations=0.20,   # (17)(c): eighteen relations and the sentence in SIDE-kernel's description and page text
    readback=0.30,    # (17)(d): the thirty-nine read back, SAME or CHANGED against b856's bank, a DIFFERS mended once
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


OPEN = rows('b857')[0]
assert OPEN['commit'].startswith('4c36870e'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    close=span('b856', 25, 29, '384a08b7', 'c3db3886'),     # b856's close tool set, the scans, the root's question and answer, the page, the root
    ledger=span('b856', 21, 25, 'de8f2a13', '384a08b7'),    # b856's ledger tool set, its [L1] and [L2] and their banks
)
CLOSE = round(LIKE['close']['hx'] - ROOT_WAIT_856 / 3600.0, 2)
LEDGER = round(LIKE['ledger']['hx'], 2)
PARTS = [
    ('(3)', 'SZ', 'THE REST OF STEP ZERO: the list of (3)(d), the ferry scan, intake, readfirst, the token`s place, the step-zero, events, defects and misses banks', EST['rest_sz'], 'the seat`s estimate'),
    ('(2)(he)', 'SZ', 'THE FOUR TOOLS carried and set, the drafts tool`s search printed, run dry with no call', EST['tools'], 'the seat`s estimate'),
    ('(17)(a)', 'C1', 'THE MONOGRAPH: its four lines set, its printable copy from the page by a browser and read, its draft`s files replaced', EST['mono'], 'the seat`s estimate'),
    ('(17)(a)', 'C1', 'THE NINETEEN: two lines each, the companions` copies, the printable copies, the drafts` files, a part for each five', EST['nineteen'], 'the seat`s estimate'),
    ('(17)(b)', 'C2', 'THE LICENCES on the fourteen kernels` drafts and their page texts', EST['licences'], 'the seat`s estimate'),
    ('(17)(c)', 'C3', 'THE RELATIONS, eighteen, and the sentence of SIDE-kernel', EST['relations'], 'the seat`s estimate'),
    ('(17)(d)', 'C4', 'THE READ BACK OF THE THIRTY-NINE, a DIFFERS mended once, data/b857_drafts.txt', EST['readback'], 'the seat`s estimate'),
    ('(9)', 'C5', 'THE LEDGER LINE [L1] TO OPEN_TRAILS, read back at the papers` remote', LEDGER, 'b856 rows 21 to 25'),
]
SZ = round(SPENT + EST['rest_sz'] + EST['tools'], 2)
LO = round(SZ + sum(p[3] for p in PARTS[2:]) + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)

L = []
L.append('b857 -- STEP ZERO, (R467)(3)(a), (b), (c): THE PRICE TABLE, FROM b856`S STEP ROWS AND THE SEAT`S ESTIMATES, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b857_price.py, committed before its run; the parts b856 shares priced from data/b856_steps.json;')
L.append('### the parts no act has made in this form the seat`s own estimates ((3)(a): "the seat`s table governs by (b)"); its json data/b857_price.json written by the same run.')
L.append('### the opening row %s at %sZ ; spent at this run %.2f h ; paused %.2f h ; the root`s wait and a wait of (17)(e) APART, priced at nought.' % (OPEN['commit'][:8], OPEN['at'][:19], SPENT, PAUSED))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): b856 rows 25 to 29 (%s to %s, %s to %s) %.2f h less its root`s wait %d s ; THE PRICE %.2f h' % (
    LIKE['close']['at_a'], LIKE['close']['at_b'], LIKE['close']['ca'], LIKE['close']['cb'], LIKE['close']['hx'], ROOT_WAIT_856, CLOSE))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e): (17)(a), (b), (c), (d), THEN (9)`S LEDGER LINE; THE PARTS OF STEP ZERO BEFORE THEM')
for cl, comp, words, hh, src in PARTS:
    L.append('  %-8s %-3s %s | %.2f h (%s)' % (cl, comp, words, hh, src))
L.append('')
L.append('## THE SUM AND THE CEILING ((3)(a), (b))')
L.append('  STEP ZERO WHOLE AND (17)(a) BEGUN AT HOUR %.2f (%s), THE SHARE OF (3)(c) BY HOUR %.2f: %s' % (
    SZ, at(SZ), A_BY, 'WITHIN IT' if SZ <= A_BY else 'PAST IT BY %.2f h AT THE PRICE, THE SHARE GOVERNING: (17)(a) BEGUN AFTER HOUR %.2f IS AN EVENT' % (SZ - A_BY, A_BY)))
L.append('  THE SUM %.2f h ; THE CEILING TAKEN %.2f h (%s)' % (LO, CEIL_TAKEN, 'the 4 h of (3)(a)' if LO <= CEIL else ('the sum, within 6 h, no miss entered' if LO <= CEIL_MAX else 'the 6 h cap')))
L.append('  THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and the waits apart; a pause or a wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE DEFAULT ((3)(c)): a mend not made by hour %.2f is NOT MADE WITH ITS CAUSE, the drafts standing as they are; a read back not made by that hour NOT READ WITH ITS CAUSE.' % BEGIN_CLOSE)
L.append('')
L.append('### ### **THE PRICE TABLE: THE SUM %.2f h, THE CEILING %.2f h ; THE RECORD CLOSE %.2f h, BEGUN BY HOUR %.2f ; (17)(a) PRICED TO BEGIN AT HOUR %.2f AGAINST ITS SHARE BY HOUR %.2f ; THE WAITS APART.**' % (
    LO, CEIL_TAKEN, CLOSE, BEGIN_CLOSE, SZ, A_BY))
TXT = NL.join(L) + NL
# ### the json in b856's keys, which the carried close tool reads (ceiling_taken_h, begin_close_h, last_gate_begin_h: here (17)(a)'s hour)
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_max_h=CEIL_MAX, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT,
         paused_h=PAUSED, sum_h=LO, close_h=CLOSE, begin_close_h=BEGIN_CLOSE, last_gate_begin_h=A_BY, a_by_h=A_BY,
         a_priced_at_h=SZ, step_zero_whole_h=SZ, tools_h=EST['tools'], ledger_h=LEDGER, estimates=EST,
         waits_apart=['root', '(17)(e)'])
print(TXT)
if sys.argv[1:] == ['write']:
    for name, body in (('b857_price.txt', TXT), ('b857_price.json', json.dumps(J, indent=1, ensure_ascii=False) + NL)):
        p = os.path.join(D, name)
        with io.open(p, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s read back %s' % (name, 'EQUAL' if io.open(p, encoding='utf-8', newline='').read() == body else 'DIFFERS'))
else:
    print('DRY, NOTHING WRITTEN')
