"""b862 step zero, (R472)(3)(a), (b), (c): THE PRICE TABLE, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

Carried in b861's form (tools/b861_price.py). (R472)(3)(a): the figure of 4 hours is the navigator's, and the seat's table governs by
(b). The parts this act shares with b861 are priced from b861's step rows (data/b861_steps.json): the close (rows 15 to 20, the root's
wait of 3659 s apart) and the ledger line (rows 13 to 14). The parts no act has made in this form (the READMEs tool written, searched
and run dry; what stands read and each name read at its tag; the commits and the tags in three parts of six; the read back as a
visitor) are the seat's own estimates, each named. Where the sum passes 4 hours, the sum is the ceiling, to 6 hours and no further,
with no miss entered ((3)(b)). The shares ((3)(c)): step zero whole before component 1; (17)(a) follows step zero at once; the last
part of (17)(c) begun by hour 3. The root's wait is set apart and priced at nought.
Writes data/b862_price.txt and data/b862_price.json, each new.

  python -X utf8 -u tools/b862_price.py dry|write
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
A_BY = 3.0
PAUSED = 0.0
ROOT_WAIT_861 = 3659      # ### b861's root's wait (data/b861_closing.txt :7)
# ### the seat's own estimates, each in hours
EST = dict(
    rest_sz=0.20,     # the list of files written after the lock, the ferry scan, intake, readfirst, the stepzero, events, defects and misses banks
    tools=0.60,       # the ledger-lines tool and the close carried and set; the READMEs tool written (the eighteen names, two paths, no forbidden call), its search and dry run printed
    stands=0.40,      # (17)(a) and (b): each kernel fetched, public, its tag, its head and its next tag read; each name of its opening read at the tag
    commits=1.00,     # (17)(c): the README composed, the licence file set, one commit, one push, the tag cut and pushed, in three parts of six, each part's bank committed and the relay pushed
    readback=0.30,    # (17)(d): each README at its new tag read as a visitor beside the composed file, the licence file answering, the tags listed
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


OPEN = rows('b862')[0]
assert OPEN['commit'].startswith('4ec0679d'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    close=span('b861', 15, 20, 'daa25c70', 'b075f577'),     # b861's close after its ledger line: the close set and mended, the scans, the root's question and answer, the page, the root
    ledger=span('b861', 13, 14, '73ca51e4', '6350e06d'),    # b861's ledger-lines tool set and its [L1] pushed
)
CLOSE = round(LIKE['close']['hx'] - ROOT_WAIT_861 / 3600.0, 2)
LEDGER = round(LIKE['ledger']['hx'], 2)
PARTS = [
    ('(3)', 'SZ', 'THE REST OF STEP ZERO: the list of files written after the lock, the ferry scan, intake, readfirst, the step-zero, events, defects and misses banks', EST['rest_sz'], 'the seat`s estimate'),
    ('(2)(ht)', 'SZ', 'THE TOOLS: the ledger-lines tool and the close carried, the READMEs tool written, its syntax-tree search printed and its dry run writing nothing', EST['tools'], 'the seat`s estimate'),
    ('(17)(a)(b)', 'C1', 'WHAT STANDS READ AND BANKED BEFORE ANYTHING IS WRITTEN; EACH NAME AN OPENING CITES READ AT ITS TAG', EST['stands'], 'the seat`s estimate'),
    ('(17)(c)', 'C2', 'THE COMMITS AND THE TAGS, ONE COMMIT OF TWO PATHS AND ONE NEXT TAG A KERNEL, A PART FOR EACH SIX KERNELS', EST['commits'], 'the seat`s estimate'),
    ('(17)(d)', 'C2', 'THE READ BACK AS A VISITOR, EACH README AT ITS NEW TAG BESIDE THE COMPOSED FILE', EST['readback'], 'the seat`s estimate'),
    ('(9)', 'C3', 'THE LEDGER LINE [L1] TO OPEN_TRAILS, read back at the papers` remote', LEDGER, 'b861 rows 13 to 14'),
]
SZ = round(SPENT + EST['rest_sz'] + EST['tools'], 2)
LO = round(SZ + sum(p[3] for p in PARTS[2:]) + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
C3_AT = round(SZ + EST['stands'] + EST['commits'] * 2 / 3, 2)

L = []
L.append('b862 -- STEP ZERO, (R472)(3)(a), (b), (c): THE PRICE TABLE, FROM b861`S STEP ROWS AND THE SEAT`S ESTIMATES, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b862_price.py, committed before its run; the parts b861 shares priced from data/b861_steps.json;')
L.append('### the parts no act has made in this form the seat`s own estimates ((3)(a): "the seat`s table governs by (b)"); its json data/b862_price.json written by the same run.')
L.append('### the opening row %s at %sZ ; spent at this run %.2f h ; paused %.2f h ; the root`s wait APART, priced at nought.' % (OPEN['commit'][:8], OPEN['at'][:19], SPENT, PAUSED))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): b861 rows 15 to 20 (%s to %s, %s to %s) %.2f h less its root`s wait %d s ; THE PRICE %.2f h' % (
    LIKE['close']['at_a'], LIKE['close']['at_b'], LIKE['close']['ca'], LIKE['close']['cb'], LIKE['close']['hx'], ROOT_WAIT_861, CLOSE))
L.append('')
L.append('## THE PARTS IN THE ORDER OF THE PARTS: (17)(a) AND (b), THEN (c), THEN (d), THEN (9); THE PARTS OF STEP ZERO BEFORE THEM')
for cl, comp, words, hh, src in PARTS:
    L.append('  %-10s %-3s %s | %.2f h (%s)' % (cl, comp, words, hh, src))
L.append('')
L.append('## THE SUM AND THE CEILING ((3)(a), (b))')
L.append('  STEP ZERO WHOLE AND (17)(a) BEGUN AT ONCE AT HOUR %.2f (%s) ; THE LAST PART OF (17)(c) PRICED TO BEGIN AT HOUR %.2f (%s), THE SHARE OF (3)(c) BY HOUR %.2f: %s' % (
    SZ, at(SZ), C3_AT, at(C3_AT), A_BY, 'WITHIN IT' if C3_AT <= A_BY else 'PAST IT BY %.2f h AT THE PRICE, THE SHARE GOVERNING: THE LAST PART BEGUN AFTER HOUR %.2f IS AN EVENT' % (C3_AT - A_BY, A_BY)))
L.append('  THE SUM %.2f h ; THE CEILING TAKEN %.2f h (%s)' % (LO, CEIL_TAKEN, 'the 4 h of (3)(a)' if LO <= CEIL else ('the sum, within 6 h, no miss entered' if LO <= CEIL_MAX else 'the 6 h cap')))
L.append('  THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and the waits apart; a pause or a wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE DEFAULT ((3)(c), (11)): a kernel not placed by hour %.2f is printed NOT PLACED WITH ITS CAUSE, standing as it is; a read back not made by then NOT READ WITH ITS CAUSE.' % BEGIN_CLOSE)
L.append('')
L.append('### ### **THE PRICE TABLE: THE SUM %.2f h, THE CEILING %.2f h ; THE RECORD CLOSE %.2f h, BEGUN BY HOUR %.2f ; (17)(a) PRICED TO BEGIN AT HOUR %.2f ; THE LAST PART OF (17)(c) AT HOUR %.2f AGAINST ITS SHARE BY HOUR %.2f ; THE ROOT`S WAIT APART.**' % (
    LO, CEIL_TAKEN, CLOSE, BEGIN_CLOSE, SZ, C3_AT, A_BY))
TXT = NL.join(L) + NL
# ### the json in b861's keys, which the carried close tool reads (ceiling_taken_h, begin_close_h, last_gate_begin_h: here (17)(a)'s hour)
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_max_h=CEIL_MAX, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT,
         paused_h=PAUSED, sum_h=LO, close_h=CLOSE, begin_close_h=BEGIN_CLOSE, last_gate_begin_h=A_BY, a_by_h=A_BY, c_last_part_at_h=C3_AT,
         a_priced_at_h=SZ, step_zero_whole_h=SZ, tools_h=EST['tools'], ledger_h=LEDGER, estimates=EST,
         waits_apart=['root'])
print(TXT)
if sys.argv[1:] == ['write']:
    for name, body in (('b862_price.txt', TXT), ('b862_price.json', json.dumps(J, indent=1, ensure_ascii=False) + NL)):
        p = os.path.join(D, name)
        with io.open(p, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s read back %s' % (name, 'EQUAL' if io.open(p, encoding='utf-8', newline='').read() == body else 'DIFFERS'))
else:
    print('DRY, NOTHING WRITTEN')
