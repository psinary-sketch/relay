"""b856 step zero, (R466)(3)(a), (b), (c): THE PRICE TABLE, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

(R466)(3)(a): no act of this kind stands before it to price from, and the seat's table governs by (b). The parts this act shares with
b855 are priced from b855's step rows (data/b855_steps.json): the close (rows 58 to 61, the root's wait of 608 s apart), the ledger lines
(rows 55 to 58), the deposit tool's run of (17) (rows 49 to 54), the tools carried and set (rows 5 to 6, scaled to this act's 3 tools of
b855's 14 and never below the seat's estimate). The parts no act has made (the tool of (18), the trial, the kernels' drafts, the papers'
drafts, the monograph's draft, the read back) are the seat's own estimates, each named. Each part shared with b855 is the larger of b855's
span and the seat's estimate. Where the sum passes 5 hours, the sum is the ceiling, to 7 hours and no further, with no miss entered ((3)(b)).
The shares ((3)(c)): step zero whole before component 1; (17) whole before (18); the trial of (18)(c) begun by hour 2.
The waits of the root, of (18)(b) and of (18)(e) are set apart and priced at nought.
Writes data/b856_price.txt and data/b856_price.json, each new.

  python -X utf8 -u tools/b856_price.py dry|write
"""
import datetime as DT
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
CEIL = 5.0
CEIL_MAX = 7.0
TRIAL_BY = 2.0
PAUSED = 0.0
ROOT_WAIT_855 = 608          # ### b855's root's wait (data/b855_closing.txt :7)
# ### the seat's own estimates, each in hours
EST = dict(
    rest_sz=0.20,     # the list of (3)(d), the ferry scan, intake, readfirst, the stepzero, events, defects and misses banks
    tools=0.30,       # b855's tool of (17), the ledger-lines tool and the close carried under this act's name and set, run dry
    tool18=0.50,      # Zenodo's public developer documentation read, the tool of (18) written, its search, committed, run dry
    folders=0.90,     # (17): the two copies read and placed, the page texts set, the fields, the folders kept, the bank and its check
    trial=0.40,       # (18)(c): the token asked (its wait apart), the trial draft for the smallest kernel archive, read back
    kernels=0.60,     # (18)(d): the kernel drafts, each made, its files sent, its fields set, read back
    papers=0.60,      # (18)(d): the paper drafts, the same
    monograph=0.30,   # (18)(e): the press asked (its wait apart), the new version found, the files list applied, the fields set
    readback=0.40,    # (18)(f), (g): the relations set, every draft read back, a DIFFERS mended once, data/b856_drafts.txt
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


OPEN = rows('b856')[0]
assert OPEN['commit'].startswith('abdc5657'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    close=span('b855', 58, 61, '4e6b3724', '984c80cd'),     # b855's close tool set, the scans, the root's question and answer, the page, the root
    ledger=span('b855', 55, 58, '1758dbb7', '4e6b3724'),    # b855's ledger tool set, its [L1] and its banks
    folders=span('b855', 49, 54, '3e09d178', '7513255f'),   # b855's deposit tool's parts, the trees, the copies, the folders and their check
    tools=span('b855', 5, 6, '777a8746', '266f41f8'),       # b855's fourteen tools carried and set
)
CLOSE = round(LIKE['close']['hx'] - ROOT_WAIT_855 / 3600.0, 2)
LEDGER = round(LIKE['ledger']['hx'], 2)
FOLDERS = round(max(LIKE['folders']['hx'], EST['folders']), 2)
TOOLS = round(max(LIKE['tools']['hx'] * 3 / 14.0, EST['tools']), 2)
PARTS = [
    ('(3)', 'SZ', 'THE REST OF STEP ZERO: the list of (3)(d), the ferry scan, intake, readfirst, the step-zero, events, defects and misses banks', EST['rest_sz'], 'the seat`s estimate'),
    ('(2)(hb)', 'SZ', 'b855`S TOOL OF (17), THE LEDGER-LINES TOOL AND THE CLOSE carried and set, run dry', TOOLS, 'the larger of b855 rows 5 to 6 (%.2f h) by 3 of 14 and the seat`s %.2f' % (LIKE['tools']['hx'], EST['tools'])),
    ('(18)(a)', 'SZ', 'THE TOOL OF (18): the documentation read, the tool written and searched, committed, run dry with no call', EST['tool18'], 'the seat`s estimate'),
    ('(17)', 'C1', 'THE FOLDERS COMPLETED: the copies read and placed, the page texts, the fields, the folders kept, the bank and its check', FOLDERS, 'the larger of b855 rows 49 to 54 (%.2f h) and the seat`s %.2f' % (LIKE['folders']['hx'], EST['folders'])),
    ('(18)(c)', 'C2', 'THE TRIAL: the token asked (its wait APART), one draft for the kernel with the smallest archive, read back', EST['trial'], 'the seat`s estimate'),
    ('(18)(d)', 'C3', 'THE KERNELS` DRAFTS in the order of data/b855_relations.txt', EST['kernels'], 'the seat`s estimate'),
    ('(18)(d)', 'C4', 'THE PAPERS` DRAFTS in the same order', EST['papers'], 'the seat`s estimate'),
    ('(18)(e)', 'C5', 'THE MONOGRAPH`S DRAFT: the press asked (its wait APART), the files list applied, the fields', EST['monograph'], 'the seat`s estimate'),
    ('(18)(f)', 'C5', 'THE RELATIONS AND THE READ BACK, a DIFFERS mended once, data/b856_drafts.txt', EST['readback'], 'the seat`s estimate'),
    ('(9)', 'C6', 'THE LEDGER LINES [L1] AND [L2] TO OPEN_TRAILS, read back at the papers` remote', LEDGER, 'b855 rows 55 to 58'),
]
SZ = round(SPENT + EST['rest_sz'] + TOOLS + EST['tool18'], 2)
TRIAL_AT = round(SZ + FOLDERS, 2)
LO = round(SZ + sum(p[3] for p in PARTS[3:]) + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)

L = []
L.append('b856 -- STEP ZERO, (R466)(3)(a), (b), (c): THE PRICE TABLE, FROM b855`S STEP ROWS AND THE SEAT`S ESTIMATES, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b856_price.py, committed before its run; the parts b855 shares priced from data/b855_steps.json, each the larger of its span and the seat`s estimate;')
L.append('### the parts no act has made the seat`s own estimates ((3)(a): "the seat`s table governs by (b)"); its json data/b856_price.json written by the same run.')
L.append('### the opening row %s at %sZ ; spent at this run %.2f h ; paused %.2f h ; the waits of the root, (18)(b) and (18)(e) APART, priced at nought.' % (OPEN['commit'][:8], OPEN['at'][:19], SPENT, PAUSED))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): b855 rows 58 to 61 (%s to %s, %s to %s) %.2f h less its root`s wait %d s ; THE PRICE %.2f h' % (
    LIKE['close']['at_a'], LIKE['close']['at_b'], LIKE['close']['ca'], LIKE['close']['cb'], LIKE['close']['hx'], ROOT_WAIT_855, CLOSE))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e): (17), THEN (18), THEN (9)`S LEDGER LINES; THE PARTS OF STEP ZERO BEFORE THEM')
for cl, comp, words, hh, src in PARTS:
    L.append('  %-8s %-3s %s | %.2f h (%s)' % (cl, comp, words, hh, src))
L.append('')
L.append('## THE SUM AND THE CEILING ((3)(a), (b))')
L.append('  STEP ZERO WHOLE AT HOUR %.2f (%s) ; (17) WHOLE AND THE TRIAL BEGUN AT HOUR %.2f (%s), THE SHARE OF (3)(c) BY HOUR %.2f: %s' % (
    SZ, at(SZ), TRIAL_AT, at(TRIAL_AT), TRIAL_BY, 'WITHIN IT' if TRIAL_AT <= TRIAL_BY else 'PAST IT BY %.2f h AT THE PRICE, THE SHARE GOVERNING: (17) IS TAKEN AT ITS PACE AND A TRIAL BEGUN AFTER HOUR %.2f IS AN EVENT' % (TRIAL_AT - TRIAL_BY, TRIAL_BY)))
L.append('  THE SUM %.2f h ; THE CEILING TAKEN %.2f h (%s)' % (LO, CEIL_TAKEN, 'the 5 h of (3)(a)' if LO <= CEIL else ('the sum, within 7 h, no miss entered' if LO <= CEIL_MAX else 'the 7 h cap')))
L.append('  THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and the waits apart; a pause or a wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE DEFAULT ((3)(c)): a draft not made by hour %.2f is NOT MADE WITH ITS CAUSE, the drafts made standing, each read back; a read back not made by that hour NOT READ WITH ITS CAUSE.' % BEGIN_CLOSE)
L.append('')
L.append('### ### **THE PRICE TABLE: THE SUM %.2f h, THE CEILING %.2f h ; THE RECORD CLOSE %.2f h, BEGUN BY HOUR %.2f ; THE TRIAL PRICED AT HOUR %.2f AGAINST ITS SHARE BY HOUR %.2f ; THE WAITS APART.**' % (
    LO, CEIL_TAKEN, CLOSE, BEGIN_CLOSE, TRIAL_AT, TRIAL_BY))
TXT = NL.join(L) + NL
# ### the json in b855's keys, which the carried close tool reads (ceiling_taken_h, begin_close_h, last_gate_begin_h: here the trial's hour)
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_max_h=CEIL_MAX, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT,
         paused_h=PAUSED, sum_h=LO, close_h=CLOSE, begin_close_h=BEGIN_CLOSE, last_gate_begin_h=TRIAL_BY, trial_by_h=TRIAL_BY,
         trial_priced_at_h=TRIAL_AT, step_zero_whole_h=SZ, folders_h=FOLDERS, tools_h=TOOLS, ledger_h=LEDGER, estimates=EST,
         waits_apart=['root', '(18)(b)', '(18)(e)'])
print(TXT)
if sys.argv[1:] == ['write']:
    for name, body in (('b856_price.txt', TXT), ('b856_price.json', json.dumps(J, indent=1, ensure_ascii=False) + NL)):
        p = os.path.join(D, name)
        with io.open(p, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s read back %s' % (name, 'EQUAL' if io.open(p, encoding='utf-8', newline='').read() == body else 'DIFFERS'))
else:
    print('DRY, NOTHING WRITTEN')
