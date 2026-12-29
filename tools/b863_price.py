"""b863 step zero, (R473)(3)(a), (b), (c): THE PRICE TABLE, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

Carried in b862's form (tools/b862_price.py). (R473)(3)(a): the figure of 2 hours is the navigator's, and the seat's table governs by
(b). The parts this act shares with b862 are priced from b862's step rows (data/b862_steps.json): the close (rows 16 to 20, the root's
wait of 1241 s apart) and the ledger line (rows 14 to 16). The parts no act has made in this form (the READMEs tool set to SIDE-cosmo
alone and the levelling route written, each searched and run dry; SIDE-cosmo's (17)(a) to (d); the clones levelled; the root b862
carries) are the seat's own estimates, each named. Where the sum passes 2 hours, the sum is the ceiling, to 3 hours and no further,
with no miss entered ((3)(b)). The shares ((3)(c)): step zero whole before component 1; (17)(a) follows step zero at once; (17)(e)
begun by hour 1. The root's wait is set apart and priced at nought.
Writes data/b863_price.txt and data/b863_price.json, each new.

  python -X utf8 -u tools/b863_price.py dry|write
"""
import datetime as DT
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
CEIL = 2.0
CEIL_MAX = 3.0
A_BY = 1.0
PAUSED = 0.0
ROOT_WAIT_862 = 1241      # ### b862's root's wait (data/b862_closing.txt :7)
# ### the seat's own estimates, each in hours
EST = dict(
    rest_sz=0.15,     # the list of files written after the lock, the ferry scan, intake, readfirst, the stepzero, events, defects and misses banks
    tools=0.45,       # the ledger-lines tool, the close and the READMEs tool carried and set (SIDE-cosmo alone, AGENTS.md a file of notes); the levelling route written; each searched by its syntax tree and run dry
    cosmo=0.30,       # (17)(a) to (d) in SIDE-cosmo: what stands, the name, the one commit and the tag pushed, the read back, the bank committed and the relay pushed
    level=0.25,       # (17)(e): the eighteen clones fetched and moved forward one after another, the bank committed and the relay pushed
    root=0.20,        # (17)(f): the root route run as it stands for b862, its parts and its root, the bank committed and the relay pushed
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


OPEN = rows('b863')[0]
assert OPEN['commit'].startswith('93cc0d32'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    close=span('b862', 16, 20, 'c05457a5', '8986053f'),     # b862's close after its ledger line read back: the close set and mended, the scans, the root's question and answer, the page
    ledger=span('b862', 14, 16, 'bf62547e', 'c05457a5'),    # b862's ledger-lines tool set, its [L1] pushed and read back
)
CLOSE = round(LIKE['close']['hx'] - ROOT_WAIT_862 / 3600.0, 2)
LEDGER = round(LIKE['ledger']['hx'], 2)
PARTS = [
    ('(3)', 'SZ', 'THE REST OF STEP ZERO: the list of files written after the lock, the ferry scan, intake, readfirst, the step-zero, events, defects and misses banks', EST['rest_sz'], 'the seat`s estimate'),
    ('(2)(hw)', 'SZ', 'THE TOOLS: the ledger-lines tool, the close and the READMEs tool carried and set, the levelling route written, each searched by its syntax tree and its dry run writing nothing', EST['tools'], 'the seat`s estimate'),
    ('(17)(a)-(d)', 'C1', 'SIDE-cosmo: WHAT STANDS, THE NAME, THE ONE COMMIT OF README.md AND THE TAG v0.3.2, THE READ BACK', EST['cosmo'], 'the seat`s estimate'),
    ('(17)(e)', 'C2', 'THE CLONES BROUGHT LEVEL, EACH MAIN MOVED FORWARD BY A FAST-FORWARD ALONE', EST['level'], 'the seat`s estimate'),
    ('(17)(f)', 'C2', 'THE ROOT b862 CARRIES, BY THE ROOT ROUTE AS IT STANDS', EST['root'], 'the seat`s estimate'),
    ('(9)', 'C3', 'THE LEDGER LINE [L1] TO OPEN_TRAILS, read back at the papers` remote', LEDGER, 'b862 rows 14 to 16'),
]
SZ = round(SPENT + EST['rest_sz'] + EST['tools'], 2)
LO = round(SZ + sum(p[3] for p in PARTS[2:]) + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
C3_AT = round(SZ + EST['cosmo'], 2)

L = []
L.append('b863 -- STEP ZERO, (R473)(3)(a), (b), (c): THE PRICE TABLE, FROM b862`S STEP ROWS AND THE SEAT`S ESTIMATES, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b863_price.py, committed before its run; the parts b862 shares priced from data/b862_steps.json;')
L.append('### the parts no act has made in this form the seat`s own estimates ((3)(a): "the seat`s table governs by (b)"); its json data/b862_price.json written by the same run.')
L.append('### the opening row %s at %sZ ; spent at this run %.2f h ; paused %.2f h ; the root`s wait APART, priced at nought.' % (OPEN['commit'][:8], OPEN['at'][:19], SPENT, PAUSED))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): b862 rows 16 to 20 (%s to %s, %s to %s) %.2f h less its root`s wait %d s ; THE PRICE %.2f h' % (
    LIKE['close']['at_a'], LIKE['close']['at_b'], LIKE['close']['ca'], LIKE['close']['cb'], LIKE['close']['hx'], ROOT_WAIT_862, CLOSE))
L.append('')
L.append('## THE PARTS IN THE ORDER OF THE PARTS: (17)(a) TO (d), THEN (e), THEN (f), THEN (9); THE PARTS OF STEP ZERO BEFORE THEM')
for cl, comp, words, hh, src in PARTS:
    L.append('  %-10s %-3s %s | %.2f h (%s)' % (cl, comp, words, hh, src))
L.append('')
L.append('## THE SUM AND THE CEILING ((3)(a), (b))')
L.append('  STEP ZERO WHOLE AND (17)(a) BEGUN AT ONCE AT HOUR %.2f (%s) ; (17)(e) PRICED TO BEGIN AT HOUR %.2f (%s), THE SHARE OF (3)(c) BY HOUR %.2f: %s' % (
    SZ, at(SZ), C3_AT, at(C3_AT), A_BY, 'WITHIN IT' if C3_AT <= A_BY else 'PAST IT BY %.2f h AT THE PRICE, THE SHARE GOVERNING: (17)(e) BEGUN AFTER HOUR %.2f IS AN EVENT' % (C3_AT - A_BY, A_BY)))
L.append('  THE SUM %.2f h ; THE CEILING TAKEN %.2f h (%s)' % (LO, CEIL_TAKEN, 'the 2 h of (3)(a)' if LO <= CEIL else ('the sum, within 3 h, no miss entered' if LO <= CEIL_MAX else 'the 3 h cap')))
L.append('  THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and the waits apart; a pause or a wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE DEFAULT ((3)(c), (11)): SIDE-cosmo not placed by hour %.2f is printed NOT PLACED WITH ITS CAUSE, a clone not levelled NOT LEVELLED WITH ITS CAUSE, the root not made NOT MADE WITH ITS CAUSE, each standing as it is.' % BEGIN_CLOSE)
L.append('')
L.append('### ### **THE PRICE TABLE: THE SUM %.2f h, THE CEILING %.2f h ; THE RECORD CLOSE %.2f h, BEGUN BY HOUR %.2f ; (17)(a) PRICED TO BEGIN AT HOUR %.2f ; (17)(e) AT HOUR %.2f AGAINST ITS SHARE BY HOUR %.2f ; THE ROOT`S WAIT APART.**' % (
    LO, CEIL_TAKEN, CLOSE, BEGIN_CLOSE, SZ, C3_AT, A_BY))
TXT = NL.join(L) + NL
# ### the json in b862's keys, which the carried close tool reads (ceiling_taken_h, begin_close_h, last_gate_begin_h: here (17)(a)'s hour)
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_max_h=CEIL_MAX, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT,
         paused_h=PAUSED, sum_h=LO, close_h=CLOSE, begin_close_h=BEGIN_CLOSE, last_gate_begin_h=A_BY, a_by_h=A_BY, c_last_part_at_h=C3_AT,
         a_priced_at_h=SZ, step_zero_whole_h=SZ, tools_h=EST['tools'], ledger_h=LEDGER, estimates=EST,
         waits_apart=['root'])
print(TXT)
if sys.argv[1:] == ['write']:
    for name, body in (('b863_price.txt', TXT), ('b863_price.json', json.dumps(J, indent=1, ensure_ascii=False) + NL)):
        p = os.path.join(D, name)
        with io.open(p, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s read back %s' % (name, 'EQUAL' if io.open(p, encoding='utf-8', newline='').read() == body else 'DIFFERS'))
else:
    print('DRY, NOTHING WRITTEN')
