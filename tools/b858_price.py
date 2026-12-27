"""b858 step zero, (R468)(3)(a), (b), (c): THE PRICE TABLE, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

Carried in b857's form (tools/b857_price.py). (R468)(3)(a): the figure of 3 hours is the navigator's, from b857, and the seat's table
governs by (b). The parts this act shares with b857 are priced from b857's step rows (data/b857_steps.json): the close (rows 24 to 28, the
root's wait of 241 s apart) and the ledger line (rows 20 to 24). The parts no act has made in this form (the fourteen descriptions, the four
new drafts filled, the relations set again and the deletes, the second tag, the read back with the search of the descriptions) are the
seat's own estimates, each named. Where the sum passes 3 hours, the sum is the ceiling, to 5 hours and no further, with no miss entered
((3)(b)). The shares ((3)(c)): step zero whole before component 1; (17)(a) begun by hour 1. The root's wait and the waits of (17)(b), (d)
and (f) are set apart and priced at nought.
Writes data/b858_price.txt and data/b858_price.json, each new.

  python -X utf8 -u tools/b858_price.py dry|write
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
CEIL_MAX = 5.0
A_BY = 1.0
PAUSED = 0.0
ROOT_WAIT_857 = 241          # ### b857's root's wait (data/b857_closing.txt :7)
# ### the seat's own estimates, each in hours
EST = dict(
    rest_sz=0.25,     # the list of (3)(d), the ferry scan, intake, readfirst, the token's place, the four public records, the stepzero, events, defects and misses banks
    tools=0.50,       # the tool of the folders, the drafts tool (its new parts: find, fill, delete), the ledger-lines tool and the close carried and set, run dry
    descs=0.20,       # (17)(a): the fourteen page texts and drafts set word for word, read back
    newdrafts=0.35,   # (17)(b): the four new drafts found, cleared, filled from their folders, read back
    rels=0.25,        # (17)(c): the relations set again in the thirty-nine, the four replaced drafts deleted
    second=0.10,      # (17)(d): the ask put once; record 14 filled where the author does both, else carried
    readback=0.30,    # (17)(e): the thirty-nine read back with the search of each description, a DIFFERS mended once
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


OPEN = rows('b858')[0]
assert OPEN['commit'].startswith('9034fc51'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    close=span('b857', 24, 28, '067fd7fe', '006fbdae'),     # b857's close tool set, its mend, the scans, the root's question and answer, the page, the root
    ledger=span('b857', 20, 24, '427854d1', '067fd7fe'),    # b857's ledger tool set, its [L1] and its banks
)
CLOSE = round(LIKE['close']['hx'] - ROOT_WAIT_857 / 3600.0, 2)
LEDGER = round(LIKE['ledger']['hx'], 2)
PARTS = [
    ('(3)', 'SZ', 'THE REST OF STEP ZERO: the list of (3)(d), the ferry scan, intake, readfirst, the token`s place, the four public records, the step-zero, events, defects and misses banks', EST['rest_sz'], 'the seat`s estimate'),
    ('(2)(hh)', 'SZ', 'THE FOUR TOOLS carried and set, the drafts tool`s search printed with its list of five, run dry with no call that writes', EST['tools'], 'the seat`s estimate'),
    ('(17)(a)', 'C1', 'THE FOURTEEN DESCRIPTIONS in the page texts and the drafts, read back', EST['descs'], 'the seat`s estimate'),
    ('(17)(b)', 'C2', 'THE FOUR NEW DRAFTS found, cleared, filled and read back', EST['newdrafts'], 'the seat`s estimate'),
    ('(17)(c)', 'C3', 'THE RELATIONS SET AGAIN AND THE FOUR DELETES', EST['rels'], 'the seat`s estimate'),
    ('(17)(d)', 'C4', 'THE SECOND TAG: the ask, and record 14 filled or carried', EST['second'], 'the seat`s estimate'),
    ('(17)(e)', 'C5', 'THE READ BACK OF THE THIRTY-NINE with the search of the descriptions, data/b858_drafts.txt', EST['readback'], 'the seat`s estimate'),
    ('(9)', 'C6', 'THE LEDGER LINE [L1] TO OPEN_TRAILS, read back at the papers` remote', LEDGER, 'b857 rows 20 to 24'),
]
SZ = round(SPENT + EST['rest_sz'] + EST['tools'], 2)
LO = round(SZ + sum(p[3] for p in PARTS[2:]) + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)

L = []
L.append('b858 -- STEP ZERO, (R468)(3)(a), (b), (c): THE PRICE TABLE, FROM b857`S STEP ROWS AND THE SEAT`S ESTIMATES, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b858_price.py, committed before its run; the parts b857 shares priced from data/b857_steps.json;')
L.append('### the parts no act has made in this form the seat`s own estimates ((3)(a): "the seat`s table governs by (b)"); its json data/b858_price.json written by the same run.')
L.append('### the opening row %s at %sZ ; spent at this run %.2f h ; paused %.2f h ; the root`s wait and the waits of (17)(b), (d) and (f) APART, priced at nought.' % (OPEN['commit'][:8], OPEN['at'][:19], SPENT, PAUSED))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): b857 rows 24 to 28 (%s to %s, %s to %s) %.2f h less its root`s wait %d s ; THE PRICE %.2f h' % (
    LIKE['close']['at_a'], LIKE['close']['at_b'], LIKE['close']['ca'], LIKE['close']['cb'], LIKE['close']['hx'], ROOT_WAIT_857, CLOSE))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e): (17)(a), (b), (c), (d), (e), THEN (9)`S LEDGER LINE; THE PARTS OF STEP ZERO BEFORE THEM')
for cl, comp, words, hh, src in PARTS:
    L.append('  %-8s %-3s %s | %.2f h (%s)' % (cl, comp, words, hh, src))
L.append('')
L.append('## THE SUM AND THE CEILING ((3)(a), (b))')
L.append('  STEP ZERO WHOLE AND (17)(a) BEGUN AT HOUR %.2f (%s), THE SHARE OF (3)(c) BY HOUR %.2f: %s' % (
    SZ, at(SZ), A_BY, 'WITHIN IT' if SZ <= A_BY else 'PAST IT BY %.2f h AT THE PRICE, THE SHARE GOVERNING: (17)(a) BEGUN AFTER HOUR %.2f IS AN EVENT' % (SZ - A_BY, A_BY)))
L.append('  THE SUM %.2f h ; THE CEILING TAKEN %.2f h (%s)' % (LO, CEIL_TAKEN, 'the 3 h of (3)(a)' if LO <= CEIL else ('the sum, within 5 h, no miss entered' if LO <= CEIL_MAX else 'the 5 h cap')))
L.append('  THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and the waits apart; a pause or a wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE DEFAULT ((3)(c)): a mend not made by hour %.2f is NOT MADE WITH ITS CAUSE, the drafts standing as they are; a read back not made by that hour NOT READ WITH ITS CAUSE.' % BEGIN_CLOSE)
L.append('')
L.append('### ### **THE PRICE TABLE: THE SUM %.2f h, THE CEILING %.2f h ; THE RECORD CLOSE %.2f h, BEGUN BY HOUR %.2f ; (17)(a) PRICED TO BEGIN AT HOUR %.2f AGAINST ITS SHARE BY HOUR %.2f ; THE WAITS APART.**' % (
    LO, CEIL_TAKEN, CLOSE, BEGIN_CLOSE, SZ, A_BY))
TXT = NL.join(L) + NL
# ### the json in b857's keys, which the carried close tool reads (ceiling_taken_h, begin_close_h, last_gate_begin_h: here (17)(a)'s hour)
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_max_h=CEIL_MAX, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT,
         paused_h=PAUSED, sum_h=LO, close_h=CLOSE, begin_close_h=BEGIN_CLOSE, last_gate_begin_h=A_BY, a_by_h=A_BY,
         a_priced_at_h=SZ, step_zero_whole_h=SZ, tools_h=EST['tools'], ledger_h=LEDGER, estimates=EST,
         waits_apart=['root', '(17)(b)', '(17)(d)', '(17)(f)'])
print(TXT)
if sys.argv[1:] == ['write']:
    for name, body in (('b858_price.txt', TXT), ('b858_price.json', json.dumps(J, indent=1, ensure_ascii=False) + NL)):
        p = os.path.join(D, name)
        with io.open(p, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s read back %s' % (name, 'EQUAL' if io.open(p, encoding='utf-8', newline='').read() == body else 'DIFFERS'))
else:
    print('DRY, NOTHING WRITTEN')
