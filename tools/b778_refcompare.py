# -*- coding: utf-8 -*-
"""tools/b778_refcompare.py -- b778, (R388)(7) with (6)(a): tools/refcompare.py, as b777 kept it, run for the three editions, reading
part 3's block [MAP] over part 3 of (R387)'s.

  dry     read and compare, print; nothing written
  write   the same, then bank data/b778_refcompare.txt (mode x): this tool's head and the map it lays over, then the kept tool's print whole

WHY A WRAPPER. The kept tool, run alone for this act (its dry of 2026-12-04T17:04:48Z), reads part 3's [MAP] by itself, so
its map holds the six, four and one entries the keys add or change and no entry for the other lines (NOT IN THE MAP 60). It reads
neither "T<n>" (a row of this act's [SRC]) nor "b777:SRC-R<n>" as a row, and it reads a carrier that has a gloss in parentheses as a
carrier with that name. It refuses itself, CONTROLS 15 OF 19. Part 3's head (data/b778_texts.txt :16) says the lines the keys do not
touch "stand as part 3 of (R387) maps them", and (6)(a) has the tool read that block "over part 3 of (R387)'s". This tool gives the
kept tool those three readings and nothing else; its verdict rules, matchers and controls stay as kept. The file tools/refcompare.py is
not edited.

  THE MAP LAID OVER: for each line of part 3's [MAP] (label, version), the line of the same label in part 3 of (R387)
                     (data/b777_texts.txt, at the size and digest b777's ferry gives), each target's "R<n>" read as b777's row
                     ("b777:SRC-R<n>"); then each entry of part 3's line replaces the entry of the same words, or is added
  THE ROWS:          "T<n>" read as this act's row SRC-T<n> (data/b778_sources.json); "b<NNN>:SRC-R<n>" read as that act's row
  THE CARRIERS:      a gloss in parentheses at the end of a carrier is printed and set aside; the carrier is the words before it

No git write; nothing fetched; no paper and no ledger written. Committed before its run.
"""
import contextlib
import hashlib
import io
import json
import os
import re
import sys
import time

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import refcompare as RC   # noqa: E402
import hostmask as HM     # noqa: E402

ACT, BASE = 'b778', 'b777'
NL = '\n'
BANK = os.path.join(D, 'b778_refcompare.txt')
ORIG_READ_MAP, ORIG_PARSE = RC.read_map, RC.parse_target
LOG = dict(glosses=[], overlay=[])


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def base_texts():
    """part 3 of (R387), at the size and digest b777's ferry gives; None where it is not"""
    ferry = open(os.path.join(D, '%s_ferry.txt' % BASE), encoding='utf-8').read()
    tb = open(os.path.join(D, '%s_texts.txt' % BASE), 'rb').read()
    m = re.search(r'part 3, the texts, ([\d,]+) bytes, ([0-9a-f]{16})', ferry)
    ok = bool(m) and len(tb) == int(m.group(1).replace(',', '')) and sha(tb).startswith(m.group(2))
    return (tb.decode('utf-8') if ok else None), (m.group(2) if m else 'NOT NAMED')


def as_base_rows(target):
    """b777's "R<n>" in a target's rows read as b777's row; the carrier's words left as they stand"""
    m = re.search(r',\s*carriers? ', target)
    head, tail = (target[:m.start()], target[m.start():]) if m else (target, '')
    if head.startswith('bank:') or head.startswith('BIBLIOGRAPHY ') or head in ('none',) or head.startswith('the library'):
        return target
    return re.sub(r'(?<![\w:])R(\d+)\b', r'%s:SRC-R\1' % BASE, head) + tail


def overlay(own, base):
    out = []
    for ln in own:
        b = [x for x in base if x['label'] == ln['label']]
        if len(b) != 1:
            out.append(dict(ln, base_line=None, replaced=[], added=[k for k, _t in ln['entries']]))
            continue
        ents = [(k, as_base_rows(t)) for k, t in b[0]['entries']]
        keys = [k for k, _t in ents]
        rep, add = [], []
        for k, t in ln['entries']:
            if k in keys:
                ents[keys.index(k)] = (k, t)
                rep.append(k)
            else:
                ents.append((k, t))
                keys.append(k)
                add.append(k)
        out.append(dict(label=ln['label'], version=ln['version'], entries=ents, line=ln['line'], base_line=b[0]['line'],
                        base_version=b[0]['version'], replaced=rep, added=add))
    return out


def read_map_over(texts):
    own = ORIG_READ_MAP(texts)
    bt, _d = base_texts()
    base = ORIG_READ_MAP(bt) if bt else []
    ov = overlay(own, base)
    LOG['overlay'] = ov
    return ov


def parse_over(t):
    m = re.search(r',\s*(carriers?) (.+)$', t)
    tt = t
    if m:
        g = re.search(r'\s+\((.*)\)$', m.group(2))
        if g:
            LOG['glosses'].append((m.group(2)[:g.start()], g.group(1)))
            tt = t[:m.start(2)] + m.group(2)[:g.start()]
    d = ORIG_PARSE(tt)
    d['text'] = t
    rows = []
    for a, r in d['rows']:
        if a == '?':
            mt, mb = re.fullmatch(r'T(\d+)', r), re.fullmatch(r'(b\d+):(SRC-R\d+)', r)
            if mt:
                a, r = None, 'SRC-T' + mt.group(1)
            elif mb:
                a, r = mb.group(1), mb.group(2)
        rows.append((a, r))
    d['rows'] = rows
    return d


def run(mode):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))

    bt, bd = base_texts()
    case(bt is not None, 'part 3 of (R387) (data/%s_texts.txt) at the size and digest b777`s ferry gives (%s)' % (BASE, bd))
    own = ORIG_READ_MAP(open(os.path.join(D, '%s_texts.txt' % ACT), encoding='utf-8').read())
    base = ORIG_READ_MAP(bt) if bt else []
    ov = overlay(own, base)
    case(len(own) == 3 and all(x['base_line'] for x in ov), 'each of part 3`s three [MAP] lines has one line of its label in part 3 of (R387): %s'
         % ', '.join('%s %s over %s :%s' % (x['label'], x['version'], x.get('base_version', '?'), x['base_line']) for x in ov))
    # ### planted controls of the three readings
    pl = overlay([dict(label='PATHS', version='v9.9', entries=[('Zzyzx', 'T1')], line=0)], base)
    case(pl and pl[0]['added'] == ['Zzyzx'] and len(pl[0]['entries']) == len(next(x for x in base if x['label'] == 'PATHS')['entries']) + 1,
         'PLANTED: an entry no earlier line holds is added, the rest kept')
    banks = RC.Banks(ACT, None)
    st = [banks.stands(parse_over(x), '') for x in ('T2', '%s:SRC-R23' % BASE, 'T9', '%s:SRC-R999' % BASE)]
    case(st[0][0] and st[1][0] and not st[2][0] and not st[3][0], 'THE ROWS: T2 stands (%s) ; b777:SRC-R23 stands (%s) ; PLANTED T9 and '
         'b777:SRC-R999 do not' % (st[0][1], st[1][1]))
    dg = parse_over('none, carrier Maynard (a gloss (R1) here)')
    case(dg['carrier'] == 'Maynard' and dg['kind'] == 'NONE', 'THE CARRIERS: a gloss at the end set aside, the carrier "%s"' % dg['carrier'])
    case(as_base_rows('R9 and R10') == '%s:SRC-R9 and %s:SRC-R10' % (BASE, BASE) and as_base_rows('BIBLIOGRAPHY Weil1952') == 'BIBLIOGRAPHY Weil1952'
         and as_base_rows('b776:SRC-9, carrier Stark') == 'b776:SRC-9, carrier Stark', 'b777`s "R<n>" read as its row; other targets unchanged')
    LOG['glosses'] = []
    # ### the kept tool, its three readings given
    RC.read_map, RC.parse_target = read_map_over, parse_over
    buf = io.StringIO()
    code = 0
    try:
        with contextlib.redirect_stdout(buf):
            code = RC.run(ACT, 'dry') or 0
    except SystemExit as x:
        code = x.code if x.code is not None else 0
    finally:
        RC.read_map, RC.parse_target = ORIG_READ_MAP, ORIG_PARSE
    kept = buf.getvalue().rstrip(NL)
    kv = [l for l in kept.split(NL) if l.startswith('### ### **REFCOMPARE:')]
    case(code == 0 and len(kv) == 1 and 'CONTROLS' in kv[0], 'THE KEPT TOOL`S OWN CONTROLS ALL AS WANTED, ITS VERDICT ONE LINE: %s' % (
        'exit %s' % code))
    good = sum(1 for ok, _w in ctl if ok)
    W = ['%s -- (R388)(7) WITH (6)(a): tools/refcompare.py, AS b777 KEPT IT, FOR THE THREE EDITIONS, READING PART 3`S [MAP] OVER PART 3 OF '
         '(R387)`S, by tools/b778_refcompare.py %s (%s)' % (ACT, mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())), '',
         '### The kept tool alone (its dry of 2026-12-04T17:04:48Z) read part 3`s [MAP] by itself: ROWS 71 ; AGREES 4 ; DIFFERS 7 ; NOT IN THE MAP 60 ;',
         '### CONTROLS 15 OF 19, refusing itself: no line of (R387)`s map laid under it, the rows "T<n>" unread, a carrier`s gloss read as its name.',
         '### This tool gives it those three readings and nothing else; tools/refcompare.py is not edited. Its print follows whole, below the',
         '### map; its head names (R387)(7), the clause it was written under.', '',
         '## THE MAP LAID OVER: line | part 3 | over part 3 of (R387) | entries | replaced | added']
    for x in ov:
        W.append('  %s %s | data/b778_texts.txt :%d | data/b777_texts.txt :%s (%s) | %d | %s | %s' % (
            x['label'], x['version'], x['line'], x['base_line'], x.get('base_version'), len(x['entries']), ', '.join(x['replaced']) or 'none',
            ', '.join(x['added']) or 'none'))
    gl = sorted(set(LOG['glosses']))
    W += ['', '## THE CARRIERS` GLOSSES SET ASIDE (%d): the carrier read | the gloss' % len(gl)]
    W += ['  %s | %s' % g for g in gl]
    W += ['', '## THIS TOOL`S CONTROLS'] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    W += ['', '## THE KEPT TOOL`S PRINT, WHOLE', kept, '',
          '### ### **b778 REFCOMPARE: THE MAP LAID OVER 3 LINES ; GLOSSES SET ASIDE %d ; THIS TOOL`S CONTROLS %d OF %d AS WANTED ; THE KEPT TOOL: %s ; %s.**'
          % (len(gl), good, len(ctl), (kv[0].replace('### ### **', '').rstrip('*').rstrip('.').replace(' ; DRY', '')) if kv else 'NO VERDICT',
             'WRITTEN' if mode == 'write' else 'DRY')]
    text = NL.join(W)
    print(HM.mask(text))
    if good != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode != 'write':
        return 0
    if HM.count(text):
        sys.exit('### A HOST FORM IN THE BANK -- NOTHING WRITTEN')
    import b778_keys as KT
    I = KT.ids()
    if not I or sum(text.lower().count(i.lower()) for i in I):
        sys.exit('### AN IDENTIFIER IN THE BANK, OR NONE READ -- NOTHING WRITTEN')
    with open(BANK, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(text + NL)
    print('written data/b778_refcompare.txt (%d bytes, sha256 %s) ; identifiers read %d, in the bank 0 ; host forms 0' % (
        len((text + NL).encode('utf-8')), sha(text + NL)[:16], len(I)))
    return 0


def main(argv):
    if argv[:1] in (['dry'], ['write']):
        return run(argv[0])
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
