# -*- coding: utf-8 -*-
"""b793 step zero, (R403)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b791_price.py's form, its rows set to (R403)'s parts. Each like row is read from a step bank (data/b790_steps.json and
data/b792_steps.json, the two record closes (3)(b) names; data/b791_steps.json, the last act that dispatched prints and cut a tag) by its two
rows' times and commits, never typed. The shares of (3)(c) are the ruling's and are printed as the parts' ceilings. THE RECORD CLOSE is
priced from b790's and b792's rows, the larger taken as the price; the hour it must begin for the act to end inside 5 hours is printed, and
by (3)(c) the kernels of (6) are begun by hour 3 or by that hour where it is sooner. The dispatch cap is set here before any dispatch.
Writes data/b793_price.txt and data/b793_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b793_price.py dry|write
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
SIX_BY = 3.0


def rows(act):
    return json.load(io.open(os.path.join(D, '%s_steps.json' % act), encoding='utf-8'))['rows']


def t(s):
    return DT.datetime.strptime(s[:19], '%Y-%m-%dT%H:%M:%S')


def span(act, a, b):
    r = rows(act)
    x, y = r[a - 1], r[b - 1]
    h = (t(y['at']) - t(x['at'])).total_seconds() / 3600.0
    return dict(act=act, a=a, b=b, at_a=x['at'][11:19], at_b=y['at'][11:19], ca=x['commit'][:8], cb=y['commit'][:8], h=round(h, 2),
                pa=x.get('phase'), pb=y.get('phase'))


def show(s):
    return '%s rows %d to %d, %s to %s, %.2f h (%s to %s)' % (s['act'], s['a'], s['b'], s['at_a'], s['at_b'], s['h'], s['ca'], s['cb'])


OPEN = rows('b793')[0]
assert OPEN['commit'].startswith('43b1964c'), OPEN['commit']
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0, 2)

LIKE = dict(
    rec790=span('b790', 23, 29),     # b790's record close: close tools, the root question and its wait, the root, the rows after it, the closing page
    rec792=span('b792', 22, 27),     # b792's record close: the close tool and remote heads, the root question and its wait, the root, the rows after it, the closing page
    sz792=span('b792', 1, 6),        # b792's step zero, its opening row to its last step-zero tool before Component 1
    disp791=span('b791', 21, 23),    # b791's statement committed, dispatched and its run read: one build dispatch to its read
    prints791=span('b791', 38, 46),  # b791's prints tool committed to its close step 1 (the prints banked inside)
    tag791=span('b791', 31, 32),     # b791's ledger banks to the tag cut at a0202fa4 and main read back
    ledger791=span('b791', 28, 31),  # b791's ledger tool to its order line appended and its banks
)
for k in ('rec790', 'rec792'):
    assert LIKE[k]['pb'] in ('record', 'closing', 'component 4', 'root'), (k, LIKE[k])
CLOSE_LO = max(LIKE['rec790']['h'], LIKE['rec792']['h'])
CLOSE_HI = 1.00
BEGIN_CLOSE = round(CEIL - CLOSE_LO, 2)
SIX_BEGIN = min(SIX_BY, BEGIN_CLOSE)
SHARES = [('(4)', 'C1', 'THE RE-PIN TABLE: a tool committed before its run, its three controls (a planted name at no tag GONE, a planted line off by one MOVED, the two map rows at SIDE-kernel v1.11 SAME) before its rows; every Correspondence row of every paper inside the gated repository at e3f4cd13, and b792`s three papers outside it named as outside, at its kernel`s newest tag by the builder`s own finder and statement reader', 1.0),
          ('(5)', 'C2', 'THE PRINTS IN SIDE-explicit-formula, SIDE-kernel AND SIDE-lv-conservation, in turn: the cited names read against the print list at the newest tag; the absent added in one commit a kernel by the kernel route and read back; one print run a kernel dispatched and read; one line a cited name banked', 1.5),
          ('(6)', 'C3', 'THE OTHER KERNELS: SIDE-fano-darkness`s five prints read from b783`s bank; SIDE-compression built at the seat at v0.2.0 from a check file of the relay`s; SIDE-simplicity at v0.1.2 from a banked print or one dispatch; every other kernel`s cited names against the banked prints', 0.5)]
DISPATCH_CAP = 4   # the seat's figure: one print run in each of the three kernels of (5) and one in SIDE-simplicity at most ((6)(c), (15))
REST_SZ = 0.40     # the seat's figure for the rest of step zero: the kernel route and its control, the citation check, the list of (3)(d), the banks' commit
TAGS_LEDGER = round(LIKE['tag791']['h'] * 3 + 0.10, 2)   # three tags at b791's one tag's time each, and [O] at the seat's 0.10 h
L = []
L.append('b793 -- STEP ZERO, (R403)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b793_price.py, committed before its run, from b790`s and b792`s step rows (the two record closes (3)(b) names) and')
L.append('### b791`s (the last act that dispatched prints and cut a tag); its json data/b793_price.json written by the same run. Rows are items:')
L.append('### the key | the component | what it is | the share or the range | the like row. An estimate is the seat`s and printed so. No figure of')
L.append('### the navigator`s workspace enters this table. THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it.' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rec790', 'b790`s record close: its close tools, the root question and the wait on the author`s answer, the root, the rows after it and the closing page'),
                ('rec792', 'b792`s record close: the close tool and the remote-heads reader, the root question and its wait, the banks left uncommitted, the root, the rows after it and the closing page'),
                ('sz792', 'b792`s step zero, its opening row to its source finder, the last step-zero tool before Component 1'),
                ('disp791', 'b791`s one build: the statement`s commit, its dispatch and the read of its run'),
                ('prints791', 'b791`s prints tool committed to its close step 1, the prints banked inside'),
                ('tag791', 'b791`s ledger banks to the tag v0.50 cut and main read back'),
                ('ledger791', 'b791`s ledger tool to the order line appended and its banks')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b))')
L.append('  THE RECORD CLOSE: b790`s %.2f h and b792`s %.2f h, the larger %.2f h THE PRICE ; the seat`s upper %.2f h beside it, no cap' % (
    LIKE['rec790']['h'], LIKE['rec792']['h'], CLOSE_LO, CLOSE_HI))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside %d hours: hour %.2f, %sZ' % (CEIL, BEGIN_CLOSE, (T0 + DT.timedelta(hours=BEGIN_CLOSE)).isoformat()))
L.append('')
L.append('## THE SHARES OF (3)(c), THE RULING`S, EACH A PART`S CEILING; THE DEFAULT IN PLACE OF A QUESTION: A PART AT ITS SHARE IS STOPPED WITH WHAT IT HAS BANKED')
h = SPENT + REST_SZ
for key, comp, what, share in SHARES:
    L.append('  %-4s %s  %s | share %.1f h | begins at hour %.2f, the seat`s figure (spent + %.2f h for the rest of step zero), each part before it at its whole share' % (key, comp, what, share, h, REST_SZ))
    h += share
L.append('  (7)(9) C3  THE TAGS, three at most, and [O] appended to OPEN_TRAILS and read back | %.2f h, the seat`s figure: three times %s, and 0.10 h for [O] beside %s' % (
    TAGS_LEDGER, show(LIKE['tag791']), show(LIKE['ledger791'])))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat`s %.2f h in the sum, printed so, beside %s' % (SPENT, REST_SZ, show(LIKE['sz792'])))
L.append('  A PRINT RUN, dispatched to read, like %s ; inside the share of (5)' % show(LIKE['disp791']))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R403)(3)(a), (b), (c)): 5 hours of the clock from the opening row, the waits inside it')
L.append('  the opening row %sZ ; the 5 hours end at %sZ' % (T0.isoformat(), (T0 + DT.timedelta(hours=CEIL)).isoformat()))
L.append('  THE KERNELS OF (6) BEGUN BY HOUR %.2f, %sZ: hour 3 or the close`s hour %.2f, whichever is sooner ((3)(c)); a part not begun by that hour carried by one line of the closing' % (
    SIX_BEGIN, (T0 + DT.timedelta(hours=SIX_BEGIN)).isoformat(), BEGIN_CLOSE))
LO = round(SPENT + REST_SZ + sum(s for *_x, s in SHARES) + TAGS_LEDGER + CLOSE_LO, 2)
L.append('  THE SUM AT THE SHARES: step zero %.2f + %.2f + the shares %.1f + the tags and [O] %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SPENT, REST_SZ, sum(s for *_x, s in SHARES), TAGS_LEDGER, CLOSE_LO, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE ORDER OF (3)(c) GOVERNS, EACH PART STOPPED AT ITS SHARE AND (6) BEGUN BY HOUR %.2f' % (LO - CEIL, SIX_BEGIN)))
L.append('')
L.append('## THE DISPATCH CAP ((5), (6)(c), (15)): %d, set here before any dispatch: the seat`s figure, printed so: one print run in each of SIDE-explicit-formula, SIDE-kernel and SIDE-lv-conservation and one in SIDE-simplicity at most; no dispatch in any other kernel; a dispatch past it is printed and asks no question' % DISPATCH_CAP)
L.append('')
L.append('## THE WAITS, COUNTED INSIDE THE CEILING AND NOT PRICED APART: the author`s word where the ruling says to wait (PATHS, :9; none at step')
L.append('## zero, the delivery found at its digest) and the root question of (14), each printed with its time and counted inside the 5 hours.')
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (the larger of b790`s and b792`s), BEGUN BY HOUR %.2f ; (6) BEGUN BY HOUR %.2f ; THE SHARES 1, 1.5 AND 0.5 h ; THE SUM %.2f h AGAINST 5 h ; THE DISPATCH CAP %d ; THE WAITS INSIDE THE CEILING**' % (
    SPENT, CLOSE_LO, BEGIN_CLOSE, SIX_BEGIN, LO, DISPATCH_CAP))
text = NL.join(L) + NL
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, spent_h=SPENT, like=LIKE, close_record=[CLOSE_LO, CLOSE_HI],
         begin_close_h=BEGIN_CLOSE, six_begin_h=SIX_BEGIN, shares=[dict(key=k, comp=c, share=s) for k, c, _w, s in SHARES], tags_ledger_h=TAGS_LEDGER,
         sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b793_price.txt', text), ('b793_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
