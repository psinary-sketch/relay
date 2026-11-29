# -*- coding: utf-8 -*-
"""standing/defaults.py -- THE DEFAULTS OF A RULING'S BLOCK, EACH READ WITH THE CLAUSE IT STANDS IN, AND THEIR WAY INTO THE ANSWERS PAIR
((R382)(4) [S5], tools/standing/ v1.39.16, b772; v1.39.17 the last item's words and the value's line). Written by the Write tool;
committed before it runs ((R382) N2).

(R382)(4) [S5]: "A default of a ruling's block enters the answers pair through the composer as an answer of the author's given in the
ruling, marked as such, with the clause it stands in. A default stands on the author's word and on no other ground. Control: a default with
no clause behind it refuses."

THE DEFAULT AND ITS CLAUSE: the block's `defaults:` line (between BLOCK BEGIN and BLOCK END of data/<act>_ferry.txt) read as key=value
pairs; the clause a default stands in is the ruling's clause or lettered item -- "(7)", "(7)(a)", read between RULING (R...) BEGIN and END,
the block's own lines and the ferry after the ruling left out -- whose words carry every word of the default's key (a word of three letters
or fewer as a whole word, a longer one as the opening of a word), the clause the block's `clauses:` line names for the defaults taken first.
A default whose key no clause carries has no clause behind it and REFUSES: it is entered nowhere, and the question is asked as before. The
value's words are read in the clause or in a clause it cites by number and printed beside it; the value stands on the clause, never on a
reading of the seat's. A lettered item within its clause's line runs to the next item; the last such item to the end of its first
sentence, the rest of the line standing as the clause's own (v1.39.17, b772 defect (aa): (7)(c) had carried (7)'s closing sentence).

THE WAY INTO THE PAIR: tools/standing/rootprompt.py's `default` route (the composer) reads the default here, checks the question it answers
as check_hand checks a hand question, banks it as data/<act>_put_<k>.json (kind DEFAULT, the question kept under default_question and never
under questions, so the hook's put_fault never reads it as put), and enters these lines into data/<act>_author_answers.txt through
standing.act.answers_append -- a line already in the bank never rewritten -- and its call into the json pair by id:

  ### DEFAULT GIVEN IN THE RULING (data/<act>_put_<k>.json, entered by the composer at <time>; no question put): <header>
  ### THE QUESTION THE DEFAULT ANSWERS (data/<act>_put_<k>.json, <header>): <question>
  ANSWER (data/<act>_put_<k>.json; THE AUTHOR'S, GIVEN IN THE RULING AS THE DEFAULT <key>=<value> OF ITS BLOCK; THE CLAUSE <clause>, data/<act>_ferry.txt :<line>): "<the clause's words>"

each line carrying its put bank, so no line of one default's block is read by the appender as a line of another's already in the bank.

IN FORCE where the run is a replay (tools/standing/replayenv.py's child) or where the act is at or after the act tools/standing/legacy.py's
CARRIED names for [S5]; at b772 it is reached by its controls alone ((R382)(8), b772 misses (8)).

  python -X utf8 -u tools/standing/defaults.py read <act>          each default of the act's block with its clause, or REFUSED
  python -X utf8 -u tools/standing/defaults.py controls [--bank]   (R382)(4) [S5]'s control and the seat's beside it
"""
import io
import json
import os
import re
import shutil
import stat
import sys
import tempfile
import time

S = os.path.dirname(os.path.abspath(__file__))
T = os.path.dirname(S)
ROOT = os.path.dirname(T)
NL = '\n'
for _p in (T, S):
    if _p not in sys.path:
        sys.path.insert(0, _p)


class Refused(SystemExit):
    pass


def _utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def _version():
    try:
        return io.open(os.path.join(S, 'VERSION'), encoding='utf-8').read().strip()
    except OSError:
        return '-'


def ruling_text(act, relay=ROOT):
    p = os.path.join(relay, 'data', '%s_ferry.txt' % act)
    if not os.path.isfile(p):
        raise Refused('### NO RULING BANK data/%s_ferry.txt -- NO DEFAULT READ' % act)
    return io.open(p, encoding='utf-8').read().replace('\r', '')


def block(text):
    """{key: value} of the block's lines; {} where no block stands."""
    L = text.split(NL)
    try:
        a, b = L.index('BLOCK BEGIN'), L.index('BLOCK END')
    except ValueError:
        return {}
    out = {}
    for l in L[a + 1:b]:
        if ':' in l:
            k, v = l.split(':', 1)
            out[k.strip()] = v.strip()
    return out


def defaults_of(text):
    """[(key, value)] of the block's defaults line, in its order."""
    out = []
    for part in (block(text).get('defaults') or '').split(';'):
        if '=' in part:
            k, v = part.split('=', 1)
            out.append((k.strip(), v.strip()))
    return out


CLAUSE = re.compile(r'^\((\d+)\)\s')
ITEM_LINE = re.compile(r'^\(([a-z])\)\s')
ITEM_IN = re.compile(r'(?:(?<=\s)|^)\(([a-z])\)\s(?=[A-Z])')


def clauses(text):
    """[(label, line, words)]: each numbered clause of the ruling ("(7)") with its whole words, and each of its lettered items ("(7)(a)"),
    on its own line or within the clause's line; the block's lines and the text after RULING (R...) END left out."""
    L = text.split(NL)
    lo = next((i for i, l in enumerate(L) if re.match(r'^RULING \(R\d+\) BEGIN$', l.strip())), 0)
    hi = next((i for i, l in enumerate(L) if re.match(r'^RULING \(R\d+\) END$', l.strip())), len(L))
    inblock, cur, out = False, None, []
    for i in range(lo, hi):
        l = L[i].strip()
        if l == 'BLOCK BEGIN':
            inblock = True
            continue
        if l == 'BLOCK END':
            inblock = False
            continue
        if inblock or not l:
            continue
        m = CLAUSE.match(l)
        if m:
            cur = m.group(1)
            out.append(('(%s)' % cur, i + 1, l))
            its = list(ITEM_IN.finditer(l))
            for k, mm in enumerate(its):
                end = its[k + 1].start() if k + 1 < len(its) else len(l)
                w = l[mm.start():end].strip()
                if k + 1 == len(its):   # ### v1.39.17, b772 defect (aa): the last item's words end at its first sentence; the rest of the line is the clause's
                    w = re.split(r'(?<=\.)\s+(?=[A-Z])', w, 1)[0]
                out.append(('(%s)(%s)' % (cur, mm.group(1)), i + 1, w))
            continue
        mi = ITEM_LINE.match(l)
        if mi and cur:
            out.append(('(%s)(%s)' % (cur, mi.group(1)), i + 1, l))
    return out


def _carries(words, key):
    for w in [x for x in re.split(r'[_\W]+', key.lower()) if x]:
        pat = r'\b%s\b' % re.escape(w) if len(w) <= 3 else r'\b%s' % re.escape(w)
        if not re.search(pat, words.lower()):
            return False
    return True


def _named_clause(text):
    """the clause number the block's `clauses:` line names for the defaults ("7 defaults"), or None."""
    for part in (block(text).get('clauses') or '').split(';'):
        m = re.match(r'^\s*(\d+)\s+defaults?\b', part.strip(), re.I)
        if m:
            return m.group(1)
    return None


def clause_of(text, key):
    """(label, line, words) of the clause the default stands in, or None: the lettered items before whole clauses, the clause the block
    names for the defaults first."""
    cs = [c for c in clauses(text) if _carries(c[2], key)]
    if not cs:
        return None
    named = _named_clause(text)
    items = [c for c in cs if c[0].count('(') == 2]
    for pool in ([c for c in items if named and c[0].startswith('(%s)(' % named)], [c for c in cs if named and c[0] == '(%s)' % named], items, cs):
        if pool:
            return pool[0]
    return None


def value_read(text, words, value):
    """(where the value's words stand, the clause cited, its line) -- ('IN THE CLAUSE', None, None), ('IN THE CLAUSE IT CITES (n)', '(n)',
    its line) or ('NOT READ IN THE CLAUSE', None, None); printed, never a ground."""
    if _carries(words, value):
        return 'IN THE CLAUSE', None, None
    for n in re.findall(r'\((\d+)\)', words):
        for lab, ln, w in clauses(text):
            if lab == '(%s)' % n and _carries(w, value):
                return 'IN THE CLAUSE IT CITES (%s)' % n, lab, ln
    return 'NOT READ IN THE CLAUSE', None, None


def find(act, key, relay=ROOT, text=None):
    """dict(key, value, clause, bank, line, words, value_read) of the block's default `key`; Refused where the block names no such default or
    no clause stands behind it."""
    text = text if text is not None else ruling_text(act, relay)
    dv = dict(defaults_of(text))
    if key not in dv:
        raise Refused('### NO DEFAULT %s IN THE BLOCK OF data/%s_ferry.txt (its defaults: %s) -- NOTHING ENTERED' % (
            key, act, ', '.join(dv) or 'NONE'))
    c = clause_of(text, key)
    if c is None:
        raise Refused('### A DEFAULT WITH NO CLAUSE BEHIND IT REFUSED: %s=%s -- no clause of the ruling carries its words; nothing entered, '
                      'the question asked as before' % (key, dv[key]))
    vr, vlab, vln = value_read(text, c[2], dv[key])
    return dict(key=key, value=dv[key], clause=c[0], bank='data/%s_ferry.txt' % act, line=c[1], words=c[2], value_read=vr, value_clause=vlab,
                value_line=vln)


def read_all(act, relay=ROOT, text=None):
    """[(key, value, the found dict or None, the refusal or '')] for every default of the block."""
    text = text if text is not None else ruling_text(act, relay)
    out = []
    for k, v in defaults_of(text):
        try:
            out.append((k, v, find(act, k, relay, text), ''))
        except Refused as e:
            out.append((k, v, None, str(e)))
    return out


def in_force(act):
    """a replay's child, or the act at or after the act legacy.CARRIED names for [S5]."""
    if os.environ.get('RELAY_REPLAY_DIR'):
        return True
    try:
        import legacy as LG
    except ImportError:
        from standing import legacy as LG
    first = (getattr(LG, 'CARRIED', None) or {}).get('S5')
    num = lambda a: int(re.sub(r'\D', '', str(a)) or 0)   # noqa: E731
    return bool(first) and num(act) >= num(first)


def answer_lines(rel, j):
    d, q = j['default'], j['default_question']
    return ['### DEFAULT GIVEN IN THE RULING (%s, entered by the composer at %s; no question put): %s' % (rel, j['at'], q['header']),
            '### THE QUESTION THE DEFAULT ANSWERS (%s, %s): %s' % (rel, q['header'], q['question']),
            'ANSWER (%s; THE AUTHOR`S, GIVEN IN THE RULING AS THE DEFAULT %s=%s OF ITS BLOCK; THE CLAUSE %s, %s :%d%s): "%s"' % (
                rel, d['key'], d['value'], d['clause'], d['bank'], d['line'],
                ('; ITS VALUE READ IN THE CLAUSE IT CITES %s, %s :%d' % (d['value_clause'], d['bank'], d['value_line'])) if d.get('value_clause') else '',
                d['words'])]


def answer_call(rel, j):
    d = j['default']
    return dict(id='default:%s' % rel, kind='DEFAULT GIVEN IN THE RULING', line=None, ts=j['at'], result_ts=None, key=d['key'], value=d['value'],
                clause=d['clause'], bank=d['bank'], clause_line=d['line'], value_clause=d.get('value_clause'), value_line=d.get('value_line'))


# ================================================================ the controls
def _rm(p):
    def onerr(fn, q, _e):
        os.chmod(q, stat.S_IWRITE)
        fn(q)
    if os.path.isdir(p):
        shutil.rmtree(p, onerror=onerr)


def controls():
    try:
        import rootprompt as RP
    except ImportError:
        from standing import rootprompt as RP
    from standing import act as SA
    base = tempfile.mkdtemp(prefix='relay_defaults_controls_')
    out = []

    def put(name, ok, det):
        out.append((name, bool(ok), det))
    real = ruling_text(json.load(io.open(os.path.join(ROOT, 'data', 'act_current.json'), encoding='utf-8'))['act'])
    try:
        os.makedirs(os.path.join(base, 'data'))

        def plant(act, text):
            with open(os.path.join(base, 'data', '%s_ferry.txt' % act), 'w', encoding='utf-8', newline='\n') as fh:
                fh.write(text)
        # ### D1 this ruling's three defaults, each with its clause
        rows = read_all('b000', text=real)
        got = [(k, f and f['clause'], f and f['line'], f and f['value_read']) for k, _v, f, _r in rows]
        fc = rows[2][2] if len(rows) == 3 and rows[2][2] else {}
        words_ok = (fc.get('words') == '(c) The price over the ceiling: (3).' and (fc.get('value_clause'), fc.get('value_line')) == ('(3)', 15)
                    and not any(f and 'next act' in f['words'] for _k, _v, f, _r in rows))
        put('D1 this ruling`s three defaults, each found with the clause it stands in: root_not_ready (7)(a), papers_captures (7)(b), '
            'price_over_ceiling (7)(c), each value read in its clause or the clause it cites; (7)(c)`s words its own sentence alone, not (7)`s '
            'closing sentence, its value at (3) :15 (defect (aa))',
            [(g[0], g[1]) for g in got] == [('root_not_ready', '(7)(a)'), ('papers_captures', '(7)(b)'), ('price_over_ceiling', '(7)(c)')]
            and all(g[3] != 'NOT READ IN THE CLAUSE' for g in got) and words_ok,
            '; '.join('%s %s :%s, the value %s' % g for g in got) + ' ; (7)(c)`s words "%s", its value at %s :%s' % (
                fc.get('words'), fc.get('value_clause'), fc.get('value_line')))
        # ### D2, the ruling's: a default with no clause behind it refuses -- by the reader and through the composer
        planted = real.replace('price_over_ceiling=drop_from_the_end', 'price_over_ceiling=drop_from_the_end; tea_time=at_four', 1)
        plant('b000', planted)
        try:
            find('b000', 'tea_time', base)
            r1 = ''
        except Refused as e:
            r1 = str(e)
        others = [k for k, _v, f, _r in read_all('b000', base) if f]
        q = dict(header='Planted', question='A planted question with no figure in it?')
        try:
            RP.default('b000', 'tea_time', q['header'], q['question'], relay=base, force=True)
            r2 = ''
        except SystemExit as e:
            r2 = str(e)
        wrote = sorted(x for x in os.listdir(os.path.join(base, 'data')) if not x.endswith('_ferry.txt'))
        put('D2 (R382)(4) [S5]: A DEFAULT WITH NO CLAUSE BEHIND IT REFUSES -- a default planted in the block that no clause carries refused by '
            'the reader and by the composer, nothing written; the three with their clauses still found',
            'NO CLAUSE BEHIND IT' in r1 and 'NO CLAUSE BEHIND IT' in r2 and not wrote and others == ['root_not_ready', 'papers_captures', 'price_over_ceiling'],
            'the reader: %s ; the composer: %s ; files written %s ; found beside it %s' % (r1[:90], r2[:90], wrote or 'NONE', others))
        # ### D3: one default's clause taken out -- that default refuses, the other two found as before
        m3 = re.search(r'\(b\) The push captures .*?where one shows\. ', real)
        cut = real.replace(m3.group(0), '', 1) if m3 else real
        rows3 = read_all('b000', text=cut)
        got3 = [(k, f['clause'] if f else 'REFUSED') for k, _v, f, _r in rows3]
        put('D3 the item (7)(b) taken out of the ruling: papers_captures refuses, no other clause standing behind it; root_not_ready and '
            'price_over_ceiling found at (7)(a) and (7)(c) as before',
            m3 is not None and got3 == [('root_not_ready', '(7)(a)'), ('papers_captures', 'REFUSED'), ('price_over_ceiling', '(7)(c)')]
            and 'NO CLAUSE BEHIND IT' in rows3[1][3],
            'the item %s ; %s' % ('FOUND AND TAKEN OUT' if m3 else 'NOT FOUND', '; '.join('%s %s' % g for g in got3)))
        # ### D4: the composer's route -- the put bank, the pair, the question never read as put
        plant('b000', real)
        with open(os.path.join(base, 'data', 'b000_notes.txt'), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write('a planted bank\nits figure 30 hours stands here\n')
        q4 = dict(header='Root', question='The root is not ready at its reading, its figure 30 hours (data/b000_notes.txt :2). Which option?')
        rel, n = RP.default('b000', 'root_not_ready', q4['header'], q4['question'], relay=base, force=True)
        pj = json.load(io.open(os.path.join(base, rel), encoding='utf-8'))
        at = io.open(os.path.join(base, 'data', 'b000_author_answers.txt'), encoding='utf-8').read()
        aj = json.load(io.open(os.path.join(base, 'data', 'b000_author_answers.json'), encoding='utf-8'))
        fault = RP.put_fault('b000', [q4], relay=base)
        put('D4 the composer`s default route: the put bank of kind DEFAULT, its question kept apart from the questions put (the hook`s '
            'put_fault still refuses it as put); the pair`s lines marked AS THE AUTHOR`S, GIVEN IN THE RULING, with the clause and its line, '
            'the clause`s words quoted from that line; its call in the json pair by id',
            rel == 'data/b000_put_1.json' and pj.get('kind') == 'DEFAULT GIVEN IN THE RULING' and 'questions' not in pj and fault is not None and
            n == 3 and 'GIVEN IN THE RULING AS THE DEFAULT root_not_ready=recommended' in at and 'THE CLAUSE (7)(a), data/b000_ferry.txt :32' in at
            and pj['default']['words'] in at and [c['id'] for c in aj.get('calls')] == ['default:data/b000_put_1.json'],
            'the bank %s, kind %s ; put_fault %s ; the pair %d line(s) appended, the clause %s :%d ; the json calls %s' % (
                rel, pj.get('kind'), 'REFUSES' if fault else 'PASSES', n, pj['default']['clause'], pj['default']['line'],
                [c['id'] for c in aj.get('calls')]))
        # ### D5: a question check_hand refuses (a sentence about the entry no sealed composer backs), nothing written; the pair's lines
        # ### appended once. (check_hand leaves a figure absent from its cited line as written and refuses none: scratch stale772.py,
        # ### 08:14:03Z; named in data/b772_misses.txt, not changed by [S5].)
        q5 = dict(header='Root', question='The entry names the root as ready (data/b000_notes.txt :2). Which option?')
        try:
            RP.default('b000', 'root_not_ready', q5['header'], q5['question'], relay=base, force=True)
            r5 = ''
        except SystemExit as e:
            r5 = str(e)
        after5 = sorted(x for x in os.listdir(os.path.join(base, 'data')) if x.startswith('b000_put_'))
        at5 = io.open(os.path.join(base, 'data', 'b000_author_answers.txt'), encoding='utf-8').read()
        again, n2 = SA.answers_append(at, answer_lines(rel, pj), _utc())
        put('D5 a default`s question carrying a sentence about the entry that no sealed composer backs refused by the composer`s check, no bank '
            'written and the pair unmoved; the pair`s lines composed again append nothing (the answers route`s own appender)',
            'NOT FROM THE SEALED COMPOSER' in r5 and after5 == ['b000_put_1.json'] and at5 == at and n2 == 0 and again.rstrip(NL) == at.rstrip(NL),
            'the composer: %s ; put banks %s ; the pair %s ; appended again %d' % (r5[:80], after5, 'UNMOVED' if at5 == at else 'MOVED', n2))
        # ### D6: the gate -- not in force at b772 outside a replay, the route refusing; in force in a replay's child
        saved = os.environ.pop('RELAY_REPLAY_DIR', None)
        try:
            off = in_force('b772')
            try:
                RP.default('b772', 'root_not_ready', q4['header'], q4['question'], relay=base)
                r6 = ''
            except SystemExit as e:
                r6 = str(e)
            os.environ['RELAY_REPLAY_DIR'] = base
            on = in_force('b772')
        finally:
            os.environ.pop('RELAY_REPLAY_DIR', None)
            if saved is not None:
                os.environ['RELAY_REPLAY_DIR'] = saved
        put('D6 the gate: [S5] not in force at b772 outside a replay (legacy.CARRIED naming no act for it), the composer`s route refusing; in force '
            'in a replay`s child', off is False and 'NOT IN FORCE' in r6 and on is True,
            'at b772 %s ; the route: %s ; in a replay %s' % ('IN FORCE' if off else 'NOT IN FORCE', r6[:80], 'IN FORCE' if on else 'NOT IN FORCE'))
    finally:
        _rm(base)
    return out, not os.path.exists(base)


def _cur_act():
    try:
        return json.load(io.open(os.path.join(ROOT, 'data', 'act_current.json'), encoding='utf-8'))['act']
    except (OSError, ValueError, KeyError):
        return 'b000'


def main(argv):
    bank = '--bank' in argv
    argv = [a for a in argv if a != '--bank']
    if argv[:1] == ['read'] and len(argv) == 2:
        for k, v, f, r in read_all(argv[1]):
            print('  %s=%s: %s' % (k, v, ('the clause %s, data/%s_ferry.txt :%d ; the value %s' % (f['clause'], argv[1], f['line'], f['value_read']))
                                   if f else r))
        print('### [S5] IN FORCE AT %s: %s' % (argv[1], in_force(argv[1])))
        return 0
    if argv[:1] == ['controls']:
        rows, removed = controls()
        act = _cur_act()
        L = ['%s -- THE CONTROLS OF THE DEFAULTS` WAY INTO THE ANSWERS PAIR, (R382)(4) [S5] (tools/standing/defaults.py and tools/standing/rootprompt.py`s '
             'default route, tools/standing/ %s, %s)' % (act, _version(), _utc()), '',
             '### planted in a temporary relay folder of the host`s, removed; D2 is the ruling`s control.', '']
        for n, ok, det in rows:
            L += ['## %s: %s' % (n, 'AS WANTED' if ok else 'NOT AS WANTED'), '  ' + det, '']
        L += ['## THE TEMPORARY FOLDER REMOVED: %s' % ('AS WANTED' if removed else 'NOT AS WANTED'), '']
        n_ok = sum(1 for r in rows if r[1]) + (1 if removed else 0)
        L.append('### ### **THE DEFAULTS` CONTROLS : %d OF %d AS WANTED.**' % (n_ok, len(rows) + 1))
        print(NL.join(L))
        if bank:
            for rel, body in (('data/%s_s5_controls.txt' % act, NL.join(L) + NL), ('data/%s_s5_controls.json' % act, json.dumps(dict(
                    version=_version(), rows=[dict(name=n, as_wanted=ok, detail=det) for n, ok, det in rows], removed=removed),
                    ensure_ascii=False, indent=1) + NL)):
                p = os.path.join(ROOT, *rel.split('/'))
                with open(p + '.tmp', 'wb') as fh:
                    fh.write(body.encode('utf-8'))
                os.replace(p + '.tmp', p)
            print('written data/%s_s5_controls.txt and .json' % act)
        return 0 if n_ok == len(rows) + 1 else 1
    sys.exit(__doc__)


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    sys.exit(main(sys.argv[1:]))
