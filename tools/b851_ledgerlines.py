# -*- coding: utf-8 -*-
"""tools/b851_ledgerlines.py -- b851, (R461)(9): THIS ACT'S LEDGER LINE [L1] TO OPEN_TRAILS.md.

b851's own: carried from tools/b850_ledgerlines.py by the standing carry (data/b851_carry_ledgerlines.txt; b850 -> b851, b849 -> b850,
R460 -> R461, R459 -> R460) and set at step zero by scratch setledger851.py ((R461)(2)(gm)) to this act's name, counts and page: one mode,
own; b850's [L1] stands at OPEN_TRAILS.md :21042 already. Its form is b850's -- the paragraph the line of block [L] with the seat's figures
read from the banks by needles each found once, the texts' line cited, appended to OPEN_TRAILS.md after one blank line, no dated line
rewritten, the file read back, each control able to fail and a control not as wanted holding the whole write.

  own  (R461)(9): this act's [L1] of data/b851_texts.txt (:10) with its figures from this act's banks: the keys and editions, the re-pin
       reader, the builder's check, the reader's scan, the check of (5)(d) and its two readings at Tate's thesis, the Glossary comparison of
       (5)(e), the search of (7), the three gate reads, the entries, the answers where the question of (6)(e) was put, the registry blocks,
       this act's dated lines of ERRATA and the banks of (16) with the table of (16)(d); so it runs after the registry and ERRATA writes and
       after the banks of (16). No run, no print, no source and no statement at this act. Each needle of a bank not yet written at step zero
       is set at this act's counts (3 papers, the 9 keys of part 2, the groups N and V), read against its bank when written (b842's defect
       (k), b844's defect (h)) and set there by the Edit tool, committed before its run; at step zero the dry run prints each needle's bank
       ABSENT and the write is refused. Banks data/b851_ledgerlines.txt and .json.

  python -X utf8 -I -u tools/b851_ledgerlines.py own dry|write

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
import b851_worklist as K   # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
OT = 'OPEN_TRAILS.md'
D = os.path.join(RELAY, 'data')
OT_END = 21042
OT_LAST = '[L1] THE SHORT ACT AFTER b849: FIVE GATED PAPERS'
TEXTS_SHA = '2bf7b47e'
L1_HEAD = '[L1] THE SHORT ACT AFTER b850: THREE GATED PAPERS'
NPAPERS = 3


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def rd(name):
    p = os.path.join(D, name)
    return io.open(p, encoding='utf-8').read() if os.path.isfile(p) else None


def own(case):
    """b851's [L1] composed: the texts' line :10 with the seat's figures from this act's banks, each by a needle found once"""
    TXB = rd('b851_texts.txt')
    TX = TXB.split(NL)
    case(sha(TXB.encode('utf-8')).startswith(TEXTS_SHA), 'b851`s texts at their banked bytes (%s)' % TEXTS_SHA)
    case(TX[8].startswith('---- [L] THE LEDGER LINE') and TX[10] == '---- end [L]' and TX[9].startswith(L1_HEAD),
         'b851`s block [L] at :9 to :11, its [L1] at :10')

    def one(bank, rx, what):
        t = rd(bank)
        if t is None:
            case(False, '%s: ABSENT (%s)' % (bank, what))
            return None
        m = re.findall(rx, t)
        case(len(m) == 1, '%s: %s found once (%d)' % (bank, what, len(m)))
        return m[0] if m else None
    keys = one('b851_editions.txt', r'KEYS (\d+) IN 3 PAPERS \(GROUP N (\d+) ; VERSION (\d+)\) ; APPLIED (\d+) ; RETURNED UNDER \(4\)\(b\) 0 ; RETURNED UNDER \(4\)\(d\) 0', 'the keys')
    eds = one('b851_editions.txt', r'EDITIONS WRITTEN (\d+) OF 3, EACH A NEW FILE BESIDE ITS SOURCE ; READ BACK EQUAL (\d+)', 'the editions')
    # ### b851: the two needles are b850's as its banks were written; each is read again against this act's bank when written (b842's defect
    # ### (k), b844's defect (h)) and set there by the Edit tool, committed before its run
    rp = one('b851_repin.txt', r'ROWS (\d+) ; DISPOSITIONS (\d+): SAME (\d+), MOVED (\d+), STATEMENT DIFFERS 0, GONE 0, UNREAD 0', 'the re-pin reader')
    bc = one('b851_builder_check.txt', r'THE TREATMENT OF \(5\)\) exit \d ; REFUSED LINES (\d+) ; NOTE LINES 0', 'the builder`s check')
    case(rd('b851_builder_check.txt') is not None,
         'the builder`s check bank written (each row it refuses read there when written, (R461)(5)(b))')
    # ### b851: the three needles below are b850's as its banks were written (its reader's scan run again by its defect (f), its (5)(e) naming entries
    # ### Relay); each is read again against this act's bank when written, at component 2 and 4, and set there by the Edit tool, committed before its run
    sc = one('b851_reader_scan.txt', r'TABLE D HITS (\d+) ; TABLE E STRINGS (\d+) ;', 'the reader`s scan')   # ### b851: one run of the scan, its bank b851_reader_scan.txt (:91), no second run
    se = one('b851_sentences.txt', r'READINGS (\d+)[^;]* ; THE KEYS THAT REMOVE \d+, DIFFERS \d+ ; SAME (\d+) ; DIFFERS (\d+) \(at \(i\).*?\) ; NOT APPLICABLE (\d+)', 'the check of (5)(d)')   # ### b851 component 2: set from the bank's own foot when it landed (relay 469e3d9a), the step-zero needle reading it 0 times (scratch needles849.py, yield 1)
    # ### b851 component 6: the foot's NOT READ WITH ITS CAUSE read beside, so that the four parts sum to the readings (56 + 3 + 121 + 1 = 181)
    snr = one('b851_sentences.txt', r'; NOT READ WITH ITS CAUSE (\d+) ;', 'the check of (5)(d), its readings not read with their cause')
    if se and snr:
        case(int(se[1]) + int(se[2]) + int(se[3]) + int(snr) == int(se[0]),
             'the check of (5)(d): SAME, DIFFERS, NOT APPLICABLE and NOT READ WITH ITS CAUSE sum to the readings (%s)' % se[0])
    # ### b851 step zero: no entry is written at this act ((R461)(5)(e)); the needle reads the papers and the names standing twice, read again
    # ### against the bank's own foot when it lands at component 2 (b842's defect (k))
    # ### b851 step zero, (R461)(5)(d): the two readings at Tate's thesis, the foot the seat's scratch for (5)(d) writes, read against the bank when written
    tt = one('b851_sentences.txt', r'THE THREE STATEMENTS: SAME (\d+) ; DIFFERS (\d+) ; NOT READ (\d+) ; THE REFERENCE LINE NAMES BOTH SECTIONS: (\w+)', 'the two readings of (5)(d) at Tate`s thesis')
    gl = one('b851_glossary.txt', r'\(5\)\(e\): PAPERS (\d+) ; EDITIONS \d+ ; STANDING \d+ ; TWICE (\d+)', 'the comparison of (5)(e)')
    # ### b851 component 6: the needle set to the search bank's own foot (data/b851_search.txt :68), the step-zero needle b850's form
    sr = one('b851_search.txt', r'\(7\): PAPERS \d+ ; LINES PRINTED (\d+) ; ITEMS (\d+) ; PLACES BESIDE THE ITEMS (\d+) ; UNREAD 0', 'the search of (7)')
    rg = one('b851_registry.txt', r'REGISTRY BLOCKS (\d+), EACH NAMING ITS EDITION THE COPY OF RECORD', 'the registry blocks')
    eo = one('b851_errata.txt', r'DATED LINES (\d+) ; ENTRIES FILED 0 ; ERRATA\.md :(\d+) TO :(\d+) ; READ BACK EQUAL', 'this act`s dated lines')
    # ### b851, (R461)(9) and (16): [L1] after the banks of (16); each needle is the foot the records tool of b824 writes, carried, and the
    # ### table of (16)(d) at the form fixed by scratch setledger848.py
    # ### b851: the two needles are b850's records tool's footers (data/b850_records.txt), read against this act's bank when written
    rk = one('b851_records.txt', r'\(4\)\(a\) THE KERNELS: \d+ AT \d+ TAGS, BLOCKS (\d+) ; TAGS AT THE REMOTE NAMING THE MAP`S COMMIT (\d+) ; ARCHIVES THE SAME AT TWO MAKINGS (\d+) ;', 'the kernels of (16)')
    rpp = one('b851_records.txt', r'\(4\)\(b\) THE PAPERS: BLOCKS (\d+) ; THE SAME AS THE LIST AS THIS ACT`S ENTRIES LEAVE IT (\d+) ;', 'the papers of (16)')
    rl = one('b851_relations.txt', r'\(5\)\(a\) RELATIONS (\d+):', 'the relations of (16)')
    ck = one('b851_checks.txt', r'\(6\)\(a\): PAPERS (\d+) ; EQUAL (\d+) ; DIFFERS (\d+) ; NOT READ (\d+)\.', 'the checks of (16)')
    ri = one('b851_rows_in_prints.txt', r'THE ROWS IN THE PRINTS: PAPERS 20 ; ROWS (\d+) ; DECLARATIONS (\d+) ; FOUND AT ITS TAG (\d+) ; FOUND AT AN EARLIER TAG (\d+) ; A DEFINITION, NO LINE (\d+) ; NOT FOUND IN A BANKED PRINT (\d+)', 'the table of (16)(d)')
    IT = {}
    # ### b851: the gate reads are three, each of the three to the gate ((R461)(6)); an amendment bank of (6)(b) beside a
    # ### read (data/b851_gate_read_<KEY>_amend.txt) gives that paper's items after it, the read banked standing unedited
    for p in sorted(glob.glob(os.path.join(D, 'b851_gate_read_*.txt'))):
        k = os.path.basename(p)[len('b851_gate_read_'):-4]
        if k.endswith('_amend'):
            continue
        m = re.findall(r'^## THE ITEMS: (\d+) ', io.open(p, encoding='utf-8').read(), re.M)
        case(len(m) == 1, 'the gate read of %s: its line THE ITEMS once (%s)' % (k, m))
        IT[k] = int(m[0]) if m else None
        ap = os.path.join(D, 'b851_gate_read_%s_amend.txt' % k)
        if os.path.isfile(ap):
            a = re.findall(r'^## THE ITEMS AFTER THE AMENDMENT: (\d+) \(the read banked printed (\d+)\)', io.open(ap, encoding='utf-8').read(), re.M)
            case(len(a) == 1 and m and int(a[0][1]) == int(m[0]), 'the amendment of %s: its line THE ITEMS AFTER THE AMENDMENT once, the read`s count beside it (%s)' % (k, a))
            IT[k] = int(a[0][0]) if a else None
    CARRIED = ()   # ### b851 step zero, (R461)(3)(c): a gate read has no default, each of the three made, none carried
    NREAD = NPAPERS - len(CARRIED)
    case(len(IT) == NREAD and not set(IT) & set(CARRIED), 'the gate reads: %d of %d banked, %s carried by (3)(c) with none' % (len(IT), NPAPERS, ', '.join(CARRIED)))
    SF = rd('b851_safe.txt') or ''
    ent = re.findall(r'### ### \*\*(\w+) ENTERED IN PLACE OF ITS EARLIER EDITION, THE MAPS REBUILT WHOLE, THE REMOTE`S MAIN READ BACK EQUAL, 20 PAPERS INSIDE, THE REPOSITORY PRIVATE\.\*\*', SF)
    mains = re.findall(r'THE READ-BACK: the remote`s main ([0-9a-f]{8}), equal to the commit True', SF)
    case(len(ent) == len(mains) and len(ent) > 0, 'the entries bank: %d entered, each read back (%s)' % (len(ent), ', '.join(ent)))
    AN = rd('b851_author_answers.txt') or ''
    t0 = re.findall(r'^### CALL tool-use id \S+ \(session \S+ transcript line \d+, (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)\.\d+Z\)', AN, re.M)
    t1 = re.findall(r'^RESULT \(transcript line \d+, (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)\.\d+Z\)', AN, re.M)
    case(len(t0) == len(t1) and len(t0) <= 1, 'the answers bank: the question of (6)(e) put %d time(s), answered %d' % (len(t0), len(t1)))
    if None in (keys, eds, rp, bc, sc, se, snr, tt, gl, sr, rg, eo, rk, rpp, rl, ck, ri) or None in IT.values() or len(IT) != NREAD or not mains:
        return []
    ts = lambda s: calendar.timegm(time.strptime(s, '%Y-%m-%dT%H:%M:%S'))
    wait = ts(t1[0]) - ts(t0[0]) if t0 and t1 else 0
    ni = sum(IT.values())
    with_items = sorted(k for k, v in IT.items() if v)
    carried = NPAPERS - len(ent)
    F = (" THE SEAT'S FIGURES FROM THE BANKS: the %s keys of part 2 applied in the three papers "
         "(group N %s, the version keys %s), none returned, each composition equal to part 2's digest, %s editions written beside their sources and read back equal (relay "
         "`data/b851_editions.txt`); the re-pin reader read %s "
         "dispositions of %s rows, %s SAME and %s MOVED (relay `data/b851_repin.txt`); the map's builder in "
         "its check mode refused %s row(s) of the three editions (relay `data/b851_builder_check.txt`); the "
         "reader's scan printed %s hits in table D and %s strings of table E (relay `data/b851_reader_scan.txt`); of the %s readings of (5)(d), "
         "%s SAME, %s DIFFERS, %s NOT APPLICABLE and %s NOT READ WITH ITS CAUSE, and at Tate`s thesis (SRC-32) of its three statements %s SAME, %s DIFFERS and %s not read, the reference line naming both sections %s (relay `data/b851_sentences.txt`); the Glossaries of the %s papers read for a name standing twice found %s (relay `data/b851_glossary.txt`); the search of the twenty as they would stand inside printed %s lines and %s items "
         "(relay `data/b851_search.txt`); the gates printed %d item(s) in %d paper(s)%s; %d entered, %d carried%s; the gated repository at %s, "
         "twenty papers, private, the two maps rebuilt (relay `data/b851_safe.txt`); %s registry blocks (relay `data/b851_registry.txt`) and %s "
         "dated lines of ERRATA at :%s to :%s (relay `data/b851_errata.txt`); the records of the deposit prepared again as banks and none opened: "
         "%s kernel blocks, %s tags at their remotes naming the map's commit and %s archives the same at two makings, %s paper blocks, %s the same as "
         "the list of the twenty as this act's entries leave it (relay `data/b851_records.txt`), %s relations by name (relay `data/b851_relations.txt`), of the %s papers inside %s equal to "
         "their copies of record, %s differing and %s not read (relay `data/b851_checks.txt`); the table of (16)(d) read %s rows and %s declarations: "
         "%s found at their tag, %s at an earlier tag of the same kernel, %s a definition with no line and %s not found in a banked print "
         "(relay `data/b851_rows_in_prints.txt`). Entered under `(R461)`(9)." % (
             keys[0], keys[1], keys[2], eds[0], rp[1], rp[0], rp[2], rp[3], bc, sc[0], sc[1], se[0], se[1], se[2], se[3], snr, tt[0], tt[1], tt[2], tt[3], gl[0], gl[1], sr[0], sr[1],
             ni, len(with_items), (' (%s)' % ', '.join(with_items)) if with_items else '', len(ent), carried,
             (', the question of (6)(e) its wait %d s set apart from the ceiling (relay `data/b851_author_answers.txt`)' % wait) if t0 else '',
             mains[-1], rg, eo[0], eo[1], eo[2], rk[0], rk[1], rk[2], rpp[0], rpp[1], rl, ck[0], ck[1], ck[2], ck[3], ri[0], ri[1], ri[2], ri[3], ri[4], ri[5]))
    return [('L1', 10, TX[9] + F + ' (relay `data/b851_texts.txt` :10)')]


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
         'OPEN_TRAILS.md ends at :%d with b850`s [L1] (%d line ends)' % (OT_END, ot.count(b'\n')))
    case('Entered under `(R461)`(9)' not in ot.decode('utf-8'), 'OPEN_TRAILS.md holds no line of (R461)(9)')
    case(not OL[OT_END - 3].startswith(OT_LAST), 'PLANTED (negative): :%d read as b850`s [L1] fails' % (OT_END - 2))
    case('`a` b`'.count('`') % 2 == 1, 'PLANTED: an odd count of code marks is found')
    if paras:
        case(len(paras) == 1 and paras[0][2].startswith(L1_HEAD) and paras[0][2].count('Entered under `(R461)`(9)') == 1,
             'one paragraph, [L1], the clause of (9) once')
    add = ''.join(NL + p + NL for _k, _n, p in paras)
    case(all(p.count('`') % 2 == 0 for _k, _n, p in paras), 'each paragraph`s code spans closed')
    case(HM.count(add) == 0 and not re.search(r'\d+\.\d{5,}', add), 'no host form and no figure of five places or more in what is appended')
    new = ot + add.encode('utf-8')
    case(new.startswith(ot) and (not paras or new.count(b'\n') == ot.count(b'\n') + 2), 'the file a prefix of the composition, 2 line ends added (1 line)')
    print('b851 -- (R461)(9): THIS ACT`S LEDGER LINE FOR OPEN_TRAILS.md, mode own, %s (%s)' % (how, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
    rows = [dict(key='L1', texts_line=12, ot_line=n, sha=sha(paras[0][2])[:16])]
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b851 -- (R461)(9): THIS ACT`S LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b851_ledgerlines.py own write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '',
            "  [L1] b851`s texts :10 -> OPEN_TRAILS.md :%d, sha256 %s" % (n, rows[0]['sha'])]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ; OPEN_TRAILS.md :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (n, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(D, 'b851_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(D, 'b851_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b851', mode='own', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == 'own' and sys.argv[2] in ('dry', 'write'):
        sys.exit(run_own(sys.argv[2]))
    sys.exit(__doc__)
