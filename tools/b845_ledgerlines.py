# -*- coding: utf-8 -*-
"""tools/b845_ledgerlines.py -- b845, (R455)(9): THIS ACT'S LEDGER LINE [L1] TO OPEN_TRAILS.md.

b845's own: carried from tools/b844_ledgerlines.py by the standing carry (data/b845_carry_ledgerlines.txt; b844 -> b845, b843 -> b844,
R454 -> R455, R453 -> R454) and set at step zero by scratch setledger845.py ((R455)(2)(fu)) to this act's name, counts and page: one mode,
own; b844's [L1] stands at OPEN_TRAILS.md :21030 already. Its form is b844's -- the paragraph the line of block [L] with the seat's figures
read from the banks by needles each found once, the texts' line cited, appended to OPEN_TRAILS.md after one blank line, no dated line
rewritten, the file read back, each control able to fail and a control not as wanted holding the whole write.

  own  (R455)(9): this act's [L1] of data/b845_texts.txt (:16) with its figures from this act's banks: the keys and editions, the re-pin
       reader, the builder's check, the reader's scan, the check of (5)(d), the Glossary comparison of (5)(e), the search of (7), the twenty
       gate reads, the entries, the answers where the question of (6)(e) was put, the registry blocks and this act's dated lines of ERRATA;
       so it runs after the registry and ERRATA writes. No source and no statement at this act. Each needle of a bank not yet written at step
       zero is set at this act's counts (20 papers, 179 keys, the groups H, K and V), read against its bank when written (b842's defect (k),
       b844's defect (h)) and set there by the Edit tool, committed before its run; at step zero the dry run prints each needle's bank ABSENT
       and the write is refused. Banks data/b845_ledgerlines.txt and .json.

  python -X utf8 -I -u tools/b845_ledgerlines.py own dry|write

No identifier or host form in what it appends; no value of a zero; no git write; nothing fetched.
"""
import calendar
import glob
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import time

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b845_worklist as K   # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
OT = 'OPEN_TRAILS.md'
D = os.path.join(RELAY, 'data')
OT_END = 21030
OT_LAST = '[L1] THE PAPERS ACT AFTER b843: TWENTY GATED PAPERS'
TEXTS_SHA = '16e908f4'
L1_HEAD = '[L1] THE FURTHER PAPERS ACT: TWENTY GATED PAPERS'
NPAPERS = 20


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def rd(name):
    p = os.path.join(D, name)
    return io.open(p, encoding='utf-8').read() if os.path.isfile(p) else None


def own(case):
    """b845's [L1] composed: the texts' line :16 with the seat's figures from this act's banks, each by a needle found once"""
    TXB = rd('b845_texts.txt')
    TX = TXB.split(NL)
    case(sha(TXB.encode('utf-8')).startswith(TEXTS_SHA), 'b845`s texts at their banked bytes (%s)' % TEXTS_SHA)
    case(TX[14].startswith('---- [L] THE LEDGER LINE') and TX[16] == '---- end [L]' and TX[15].startswith(L1_HEAD),
         'b845`s block [L] at :15 to :17, its [L1] at :16')

    def one(bank, rx, what):
        t = rd(bank)
        if t is None:
            case(False, '%s: ABSENT (%s)' % (bank, what))
            return None
        m = re.findall(rx, t)
        case(len(m) == 1, '%s: %s found once (%d)' % (bank, what, len(m)))
        return m[0] if m else None
    keys = one('b845_editions.txt', r'KEYS (\d+) IN 20 PAPERS \(GROUP H (\d+) ; GROUP K (\d+) ; VERSION (\d+)\) ; APPLIED (\d+) ; RETURNED UNDER \(4\)\(b\) 0 ; RETURNED UNDER \(4\)\(d\) 0', 'the keys')
    eds = one('b845_editions.txt', r'EDITIONS WRITTEN (\d+) OF 20, EACH A NEW FILE BESIDE ITS SOURCE ; READ BACK EQUAL (\d+)', 'the editions')
    # ### b845: the two needles are b844's as its banks were written; each is read again against this act's bank when written (b842's defect
    # ### (k), b844's defect (h)) and set there by the Edit tool, committed before its run
    rp = one('b845_repin.txt', r'ROWS (\d+) ; DISPOSITIONS (\d+): SAME (\d+), MOVED (\d+), STATEMENT DIFFERS 0, GONE 0, UNREAD 0', 'the re-pin reader')
    bc = one('b845_builder_check.txt', r'THE TREATMENT OF \(5\)\) exit \d ; REFUSED LINES (\d+) ; NOTE LINES 0', 'the builder`s check')
    case(rd('b845_builder_check.txt') is not None,
         'the builder`s check bank written (each row it refuses read there when written, (R455)(5)(b))')
    # ### b845, set at component 4 against this act's banks as written: the reader's scan run again by defect (f) (data/b845_reader_scan2.txt,
    # ### the first run's bank standing with its control NOT AS WANTED); (5)(d)'s footer naming the keys that remove apart; (5)(e)'s naming the entries Relay
    sc = one('b845_reader_scan2.txt', r'TABLE D HITS (\d+) ; TABLE E STRINGS (\d+) ;', 'the reader`s scan')
    se = one('b845_sentences.txt', r'READINGS (\d+) \(FIVE PARTS A KEY, ONE A KEY THAT REMOVES\) ; THE KEYS THAT REMOVE \d+, DIFFERS \d+ ; SAME (\d+) ; DIFFERS (\d+) \(at .*?\) ; NOT APPLICABLE (\d+)', 'the check of (5)(d)')
    gl = one('b845_glossary.txt', r'RELAY ENTRIES (\d+) ; SAME (\d+) ; DIFFERS (\d+) ; TWICE (\d+) ; RELAY WITH NO USE (\d+)', 'the comparison of (5)(e)')
    sr = one('b845_search.txt', r'; LINES (\d+) ; ITEMS (\d+) ; NO ITEM (\d+) ; BESIDE (\d+) ; UNREAD 0', 'the search of (7)')
    rg = one('b845_registry.txt', r'REGISTRY BLOCKS (\d+), EACH NAMING ITS EDITION THE COPY OF RECORD', 'the registry blocks')
    eo = one('b845_errata.txt', r'DATED LINES (\d+) ; ENTRIES FILED 0 ; ERRATA\.md :(\d+) TO :(\d+) ; READ BACK EQUAL', 'this act`s dated lines')
    IT = {}
    # ### b845: the gate reads are twenty, each of the twenty to the gate ((R455)(6)); an amendment bank of (6)(b) beside a
    # ### read (data/b845_gate_read_<KEY>_amend.txt) gives that paper's items after it, the read banked standing unedited
    for p in sorted(glob.glob(os.path.join(D, 'b845_gate_read_*.txt'))):
        k = os.path.basename(p)[len('b845_gate_read_'):-4]
        if k.endswith('_amend'):
            continue
        m = re.findall(r'^## THE ITEMS: (\d+) ', io.open(p, encoding='utf-8').read(), re.M)
        case(len(m) == 1, 'the gate read of %s: its line THE ITEMS once (%s)' % (k, m))
        IT[k] = int(m[0]) if m else None
        ap = os.path.join(D, 'b845_gate_read_%s_amend.txt' % k)
        if os.path.isfile(ap):
            a = re.findall(r'^## THE ITEMS AFTER THE AMENDMENT: (\d+) \(the read banked printed (\d+)\)', io.open(ap, encoding='utf-8').read(), re.M)
            case(len(a) == 1 and m and int(a[0][1]) == int(m[0]), 'the amendment of %s: its line THE ITEMS AFTER THE AMENDMENT once, the read`s count beside it (%s)' % (k, a))
            IT[k] = int(a[0][0]) if a else None
    case(len(IT) == NPAPERS, 'the gate reads: %d of %d banked' % (len(IT), NPAPERS))
    SF = rd('b845_safe.txt') or ''
    ent = re.findall(r'### ### \*\*(\w+) ENTERED IN PLACE OF ITS EARLIER EDITION, THE MAPS REBUILT WHOLE, THE REMOTE`S MAIN READ BACK EQUAL, 20 PAPERS INSIDE, THE REPOSITORY PRIVATE\.\*\*', SF)
    mains = re.findall(r'THE READ-BACK: the remote`s main ([0-9a-f]{8}), equal to the commit True', SF)
    case(len(ent) == len(mains) and len(ent) > 0, 'the entries bank: %d entered, each read back (%s)' % (len(ent), ', '.join(ent)))
    AN = rd('b845_author_answers.txt') or ''
    t0 = re.findall(r'^### CALL tool-use id \S+ \(session \S+ transcript line \d+, (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)\.\d+Z\)', AN, re.M)
    t1 = re.findall(r'^RESULT \(transcript line \d+, (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)\.\d+Z\)', AN, re.M)
    case(len(t0) == len(t1) and len(t0) <= 1, 'the answers bank: the question of (6)(e) put %d time(s), answered %d' % (len(t0), len(t1)))
    if None in (keys, eds, rp, bc, sc, se, gl, sr, rg, eo) or None in IT.values() or len(IT) != NPAPERS or not mains:
        return []
    ts = lambda s: calendar.timegm(time.strptime(s, '%Y-%m-%dT%H:%M:%S'))
    wait = ts(t1[0]) - ts(t0[0]) if t0 and t1 else 0
    ni = sum(IT.values())
    with_items = sorted(k for k, v in IT.items() if v)
    carried = NPAPERS - len(ent)
    F = (" THE SEAT'S FIGURES FROM THE BANKS: the %s keys of part 2 applied in the twenty papers (group H %s, group K %s, the version keys %s), none "
         "returned, each composition equal to part 2's digest, %s editions written beside their sources and read back equal (relay "
         "`data/b845_editions.txt`); the re-pin reader read %s "
         "dispositions of %s rows, %s SAME and %s MOVED (relay `data/b845_repin.txt`); the map's builder in "
         "its check mode refused %s row(s) of the twenty editions (relay `data/b845_builder_check.txt`); the "
         "reader's scan printed %s hits in table D and %s strings of table E (relay `data/b845_reader_scan2.txt`); of the %s readings of (5)(d), "
         "%s SAME, %s DIFFERS and %s NOT APPLICABLE (relay `data/b845_sentences.txt`); the Glossary comparison of (5)(e) read %s entries Relay, %s SAME and %s DIFFERS (relay `data/b845_glossary.txt`); the search of the twenty as they would stand inside printed %s lines and %s items "
         "(relay `data/b845_search.txt`); the gates printed %d item(s) in %d paper(s)%s; %d entered, %d carried%s; the gated repository at %s, "
         "twenty papers, private, the two maps rebuilt (relay `data/b845_safe.txt`); %s registry blocks (relay `data/b845_registry.txt`) and %s "
         "dated lines of ERRATA at :%s to :%s (relay `data/b845_errata.txt`). Entered under `(R455)`(9)." % (
             keys[0], keys[1], keys[2], keys[3], eds[0], rp[1], rp[0], rp[2], rp[3], bc, sc[0], sc[1], se[0], se[1], se[2], se[3], gl[0], gl[1], gl[2], sr[0], sr[1],
             ni, len(with_items), (' (%s)' % ', '.join(with_items)) if with_items else '', len(ent), carried,
             (', the question of (6)(e) its wait %d s set apart from the ceiling (relay `data/b845_author_answers.txt`)' % wait) if t0 else '',
             mains[-1], rg, eo[0], eo[1], eo[2]))
    return [('L1', 16, TX[15] + F + ' (relay `data/b845_texts.txt` :16)')]


def run_own(how):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    paras = own(case)
    rc, ot = git('show', 'HEAD:%s' % OT)
    work = open(os.path.join(K.PP, OT), 'rb').read()
    case(rc == 0 and work == ot, 'OPEN_TRAILS.md: its working file its blob at the papers` HEAD')
    OL = ot.decode('utf-8').split(NL)
    case(ot.count(b'\n') == OT_END and OL[OT_END - 1].startswith(OT_LAST),
         'OPEN_TRAILS.md ends at :%d with b844`s [L1] (%d line ends)' % (OT_END, ot.count(b'\n')))
    case('Entered under `(R455)`(9)' not in ot.decode('utf-8'), 'OPEN_TRAILS.md holds no line of (R455)(9)')
    case(not OL[OT_END - 3].startswith(OT_LAST), 'PLANTED (negative): :%d read as b844`s [L1] fails' % (OT_END - 2))
    case('`a` b`'.count('`') % 2 == 1, 'PLANTED: an odd count of code marks is found')
    if paras:
        case(len(paras) == 1 and paras[0][2].startswith(L1_HEAD) and paras[0][2].count('Entered under `(R455)`(9)') == 1,
             'one paragraph, [L1], the clause of (9) once')
    add = ''.join(NL + p + NL for _k, _n, p in paras)
    case(all(p.count('`') % 2 == 0 for _k, _n, p in paras), 'each paragraph`s code spans closed')
    case(HM.count(add) == 0 and not re.search(r'\d+\.\d{5,}', add), 'no host form and no figure of five places or more in what is appended')
    new = ot + add.encode('utf-8')
    case(new.startswith(ot) and (not paras or new.count(b'\n') == ot.count(b'\n') + 2), 'the file a prefix of the composition, 2 line ends added (1 line)')
    print('b845 -- (R455)(9): THIS ACT`S LEDGER LINE FOR OPEN_TRAILS.md, mode own, %s (%s)' % (how, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
    print()
    for _k, _n, p in paras:
        print('  ' + p)
    print()
    for ok, w in ctl:
        print('  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w))
    good = sum(1 for ok, _w in ctl if ok)
    if good != len(ctl) or not paras:
        print('### ### **LEDGER LINES %d ; CONTROLS %d OF %d AS WANTED ; %s -- NOTHING WRITTEN.**' % (len(paras), good, len(ctl), 'DRY' if how != 'write' else 'REFUSED'))
        return 1 if how == 'write' else 0
    if how != 'write':
        print('### ### **LEDGER LINES %d ; CONTROLS %d OF %d AS WANTED ; DRY.**' % (len(paras), good, len(ctl)))
        return 0
    p = os.path.join(K.PP, OT)
    with open(p + '.tmp', 'wb') as f:
        f.write(new)
    os.replace(p + '.tmp', p)
    eq = open(p, 'rb').read() == new
    n = ot.count(b'\n') + 2
    rows = [dict(key='L1', texts_line=16, ot_line=n, sha=sha(paras[0][2])[:16])]
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b845 -- (R455)(9): THIS ACT`S LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b845_ledgerlines.py own write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '',
            "  [L1] b845`s texts :16 -> OPEN_TRAILS.md :%d, sha256 %s" % (n, rows[0]['sha'])]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ; OPEN_TRAILS.md :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (n, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(D, 'b845_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(D, 'b845_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b845', mode='own', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == 'own' and sys.argv[2] in ('dry', 'write'):
        sys.exit(run_own(sys.argv[2]))
    sys.exit(__doc__)
