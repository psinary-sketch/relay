# -*- coding: utf-8 -*-
"""tools/b846_ledgerlines.py -- b846, (R456)(9): THIS ACT'S LEDGER LINE [L1] TO OPEN_TRAILS.md.

b846's own: carried from tools/b845_ledgerlines.py by the standing carry (data/b846_carry_ledgerlines.txt; b845 -> b846, b844 -> b845,
R455 -> R456, R454 -> R455) and set at step zero by scratch setledger846.py ((R456)(2)(fx)) to this act's name, counts and page: one mode,
own; b845's [L1] stands at OPEN_TRAILS.md :21032 already. Its form is b845's -- the paragraph the line of block [L] with the seat's figures
read from the banks by needles each found once, the texts' line cited, appended to OPEN_TRAILS.md after one blank line, no dated line
rewritten, the file read back, each control able to fail and a control not as wanted holding the whole write.

  own  (R456)(9): this act's [L1] of data/b846_texts.txt (:14) with its figures from this act's banks: the keys and editions, the re-pin
       reader, the builder's check, the reader's scan, the check of (5)(d), the Glossary comparison of (5)(e), the search of (7), the fifteen
       gate reads, the entries, the answers where the question of (6)(e) was put, the registry blocks and this act's dated lines of ERRATA;
       so it runs after the registry and ERRATA writes. No source and no statement at this act. Each needle of a bank not yet written at step
       zero is set at this act's counts (15 papers, 152 keys, the groups M, C, L and V), read against its bank when written (b842's defect (k),
       b844's defect (h)) and set there by the Edit tool, committed before its run; at step zero the dry run prints each needle's bank ABSENT
       and the write is refused. Banks data/b846_ledgerlines.txt and .json.

  python -X utf8 -I -u tools/b846_ledgerlines.py own dry|write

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
import b846_worklist as K   # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
OT = 'OPEN_TRAILS.md'
D = os.path.join(RELAY, 'data')
OT_END = 21032
OT_LAST = '[L1] THE FURTHER PAPERS ACT: TWENTY GATED PAPERS'
TEXTS_SHA = '72d4e5fe'
L1_HEAD = '[L1] THE SHORT PAPERS ACT AFTER b845: FIFTEEN GATED PAPERS'
NPAPERS = 15


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def rd(name):
    p = os.path.join(D, name)
    return io.open(p, encoding='utf-8').read() if os.path.isfile(p) else None


def own(case):
    """b846's [L1] composed: the texts' line :14 with the seat's figures from this act's banks, each by a needle found once"""
    TXB = rd('b846_texts.txt')
    TX = TXB.split(NL)
    case(sha(TXB.encode('utf-8')).startswith(TEXTS_SHA), 'b846`s texts at their banked bytes (%s)' % TEXTS_SHA)
    case(TX[12].startswith('---- [L] THE LEDGER LINE') and TX[14] == '---- end [L]' and TX[13].startswith(L1_HEAD),
         'b846`s block [L] at :13 to :15, its [L1] at :14')

    def one(bank, rx, what):
        t = rd(bank)
        if t is None:
            case(False, '%s: ABSENT (%s)' % (bank, what))
            return None
        m = re.findall(rx, t)
        case(len(m) == 1, '%s: %s found once (%d)' % (bank, what, len(m)))
        return m[0] if m else None
    keys = one('b846_editions.txt', r'KEYS (\d+) IN 15 PAPERS \(GROUP M (\d+) ; GROUP C (\d+) ; GROUP L (\d+) ; VERSION (\d+)\) ; APPLIED (\d+) ; RETURNED UNDER \(4\)\(b\) 0 ; RETURNED UNDER \(4\)\(d\) 0', 'the keys')
    eds = one('b846_editions.txt', r'EDITIONS WRITTEN (\d+) OF 15, EACH A NEW FILE BESIDE ITS SOURCE ; READ BACK EQUAL (\d+)', 'the editions')
    # ### b846: the two needles are b845's as its banks were written; each is read again against this act's bank when written (b842's defect
    # ### (k), b844's defect (h)) and set there by the Edit tool, committed before its run
    rp = one('b846_repin.txt', r'ROWS (\d+) ; DISPOSITIONS (\d+): SAME (\d+), MOVED (\d+), STATEMENT DIFFERS 0, GONE 0, UNREAD 0', 'the re-pin reader')
    bc = one('b846_builder_check.txt', r'THE TREATMENT OF \(5\)\) exit \d ; REFUSED LINES (\d+) ; NOTE LINES 0', 'the builder`s check')
    case(rd('b846_builder_check.txt') is not None,
         'the builder`s check bank written (each row it refuses read there when written, (R456)(5)(b))')
    # ### b846: the three needles below are b845's as its banks were written (its reader's scan run again by its defect (f), its (5)(e) naming entries
    # ### Relay); each is read again against this act's bank when written, at component 2 and 4, and set there by the Edit tool, committed before its run
    sc = one('b846_reader_scan2.txt', r'TABLE D HITS (\d+) ; TABLE E STRINGS (\d+) ;', 'the reader`s scan')
    se = one('b846_sentences.txt', r'READINGS (\d+) \(FIVE PARTS A KEY, ONE A KEY THAT REMOVES\) ; THE KEYS THAT REMOVE \d+, DIFFERS \d+ ; SAME (\d+) ; DIFFERS (\d+) \(at .*?\) ; NOT APPLICABLE (\d+)', 'the check of (5)(d)')
    # ### b846, component 4: the needle set from this act's own footer of data/b846_glossary.txt (:38), no entry Relay compared at this act
    # ### ((R456)(5)(e)); b845's needle read it 0 times at the dry run of 09:25:53Z
    gl = one('b846_glossary.txt', r'\(5\)\(e\): PAPERS (\d+) ; EDITIONS \d+ ; STANDING \d+ ; TWICE (\d+) ; THE TWO ENTRIES FOUND (\d+) OF 2 ;', 'the comparison of (5)(e)')
    sr = one('b846_search.txt', r'; LINES (\d+) ; ITEMS (\d+) ; NO ITEM (\d+) ; BESIDE (\d+) ; UNREAD 0', 'the search of (7)')
    rg = one('b846_registry.txt', r'REGISTRY BLOCKS (\d+), EACH NAMING ITS EDITION THE COPY OF RECORD', 'the registry blocks')
    eo = one('b846_errata.txt', r'DATED LINES (\d+) ; ENTRIES FILED 0 ; ERRATA\.md :(\d+) TO :(\d+) ; READ BACK EQUAL', 'this act`s dated lines')
    IT = {}
    # ### b846: the gate reads are fifteen, each of the fifteen to the gate ((R456)(6)); an amendment bank of (6)(b) beside a
    # ### read (data/b846_gate_read_<KEY>_amend.txt) gives that paper's items after it, the read banked standing unedited
    for p in sorted(glob.glob(os.path.join(D, 'b846_gate_read_*.txt'))):
        k = os.path.basename(p)[len('b846_gate_read_'):-4]
        if k.endswith('_amend'):
            continue
        m = re.findall(r'^## THE ITEMS: (\d+) ', io.open(p, encoding='utf-8').read(), re.M)
        case(len(m) == 1, 'the gate read of %s: its line THE ITEMS once (%s)' % (k, m))
        IT[k] = int(m[0]) if m else None
        ap = os.path.join(D, 'b846_gate_read_%s_amend.txt' % k)
        if os.path.isfile(ap):
            a = re.findall(r'^## THE ITEMS AFTER THE AMENDMENT: (\d+) \(the read banked printed (\d+)\)', io.open(ap, encoding='utf-8').read(), re.M)
            case(len(a) == 1 and m and int(a[0][1]) == int(m[0]), 'the amendment of %s: its line THE ITEMS AFTER THE AMENDMENT once, the read`s count beside it (%s)' % (k, a))
            IT[k] = int(a[0][0]) if a else None
    case(len(IT) == NPAPERS, 'the gate reads: %d of %d banked' % (len(IT), NPAPERS))
    SF = rd('b846_safe.txt') or ''
    ent = re.findall(r'### ### \*\*(\w+) ENTERED IN PLACE OF ITS EARLIER EDITION, THE MAPS REBUILT WHOLE, THE REMOTE`S MAIN READ BACK EQUAL, 20 PAPERS INSIDE, THE REPOSITORY PRIVATE\.\*\*', SF)
    mains = re.findall(r'THE READ-BACK: the remote`s main ([0-9a-f]{8}), equal to the commit True', SF)
    case(len(ent) == len(mains) and len(ent) > 0, 'the entries bank: %d entered, each read back (%s)' % (len(ent), ', '.join(ent)))
    AN = rd('b846_author_answers.txt') or ''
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
    F = (" THE SEAT'S FIGURES FROM THE BANKS: the %s keys of part 2 applied in the fifteen papers (group M %s, group C %s, group L %s, the version keys %s), none "
         "returned, each composition equal to part 2's digest, %s editions written beside their sources and read back equal (relay "
         "`data/b846_editions.txt`); the re-pin reader read %s "
         "dispositions of %s rows, %s SAME and %s MOVED (relay `data/b846_repin.txt`); the map's builder in "
         "its check mode refused %s row(s) of the fifteen editions (relay `data/b846_builder_check.txt`); the "
         "reader's scan printed %s hits in table D and %s strings of table E (relay `data/b846_reader_scan2.txt`); of the %s readings of (5)(d), "
         "%s SAME, %s DIFFERS and %s NOT APPLICABLE (relay `data/b846_sentences.txt`); the Glossaries of the %s papers read for a name standing twice found %s, and the two entries written found %s of 2 (relay `data/b846_glossary.txt`); the search of the twenty as they would stand inside printed %s lines and %s items "
         "(relay `data/b846_search.txt`); the gates printed %d item(s) in %d paper(s)%s; %d entered, %d carried%s; the gated repository at %s, "
         "twenty papers, private, the two maps rebuilt (relay `data/b846_safe.txt`); %s registry blocks (relay `data/b846_registry.txt`) and %s "
         "dated lines of ERRATA at :%s to :%s (relay `data/b846_errata.txt`). Entered under `(R456)`(9)." % (
             keys[0], keys[1], keys[2], keys[3], keys[4], eds[0], rp[1], rp[0], rp[2], rp[3], bc, sc[0], sc[1], se[0], se[1], se[2], se[3], gl[0], gl[1], gl[2], sr[0], sr[1],
             ni, len(with_items), (' (%s)' % ', '.join(with_items)) if with_items else '', len(ent), carried,
             (', the question of (6)(e) its wait %d s set apart from the ceiling (relay `data/b846_author_answers.txt`)' % wait) if t0 else '',
             mains[-1], rg, eo[0], eo[1], eo[2]))
    return [('L1', 14, TX[13] + F + ' (relay `data/b846_texts.txt` :14)')]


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
         'OPEN_TRAILS.md ends at :%d with b845`s [L1] (%d line ends)' % (OT_END, ot.count(b'\n')))
    case('Entered under `(R456)`(9)' not in ot.decode('utf-8'), 'OPEN_TRAILS.md holds no line of (R456)(9)')
    case(not OL[OT_END - 3].startswith(OT_LAST), 'PLANTED (negative): :%d read as b845`s [L1] fails' % (OT_END - 2))
    case('`a` b`'.count('`') % 2 == 1, 'PLANTED: an odd count of code marks is found')
    if paras:
        case(len(paras) == 1 and paras[0][2].startswith(L1_HEAD) and paras[0][2].count('Entered under `(R456)`(9)') == 1,
             'one paragraph, [L1], the clause of (9) once')
    add = ''.join(NL + p + NL for _k, _n, p in paras)
    case(all(p.count('`') % 2 == 0 for _k, _n, p in paras), 'each paragraph`s code spans closed')
    case(HM.count(add) == 0 and not re.search(r'\d+\.\d{5,}', add), 'no host form and no figure of five places or more in what is appended')
    new = ot + add.encode('utf-8')
    case(new.startswith(ot) and (not paras or new.count(b'\n') == ot.count(b'\n') + 2), 'the file a prefix of the composition, 2 line ends added (1 line)')
    print('b846 -- (R456)(9): THIS ACT`S LEDGER LINE FOR OPEN_TRAILS.md, mode own, %s (%s)' % (how, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
    rows = [dict(key='L1', texts_line=14, ot_line=n, sha=sha(paras[0][2])[:16])]
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b846 -- (R456)(9): THIS ACT`S LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b846_ledgerlines.py own write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '',
            "  [L1] b846`s texts :14 -> OPEN_TRAILS.md :%d, sha256 %s" % (n, rows[0]['sha'])]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ; OPEN_TRAILS.md :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (n, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(D, 'b846_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(D, 'b846_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b846', mode='own', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == 'own' and sys.argv[2] in ('dry', 'write'):
        sys.exit(run_own(sys.argv[2]))
    sys.exit(__doc__)
