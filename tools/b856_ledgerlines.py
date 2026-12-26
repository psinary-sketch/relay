# -*- coding: utf-8 -*-
"""tools/b856_ledgerlines.py -- b856, (R466)(9): THIS ACT'S LEDGER LINE [L1] TO OPEN_TRAILS.md.

b856's own: carried from tools/b855_ledgerlines.py by the standing carry (data/b856_carry_ledgerlines.txt) and set at step zero by scratch
set855.py ((R466)(2)(gy)) to this act's name, counts and page: one mode, own; b855's [L1] stands at OPEN_TRAILS.md :21050 already,
entered by b855's close. Its form is b855's -- the paragraph the line of block [L] with the seat's figures read from the banks by needles each
found once, the texts' line cited, appended to OPEN_TRAILS.md after one blank line, no dated line rewritten, the file read back, each control
able to fail and a control not as wanted holding the whole write.

  own  (R466)(9): this act's [L1] of data/b856_texts.txt (:12) with its figures from this act's banks: the keys and editions, the re-pin
       reader, the builder's check, the reader's scan, the check of (5)(d) over the keys of group D, the Glossary comparison of
       (5)(e), the search of (7), the seven gate reads, the entries, the answers where the question of (6)(e) was put, the registry blocks,
       this act's dated lines of ERRATA, the banks of (16) with the table of (16)(d) and the banks of (17); so it runs after the registry and
       ERRATA writes, the banks of (16) and the work of (17), the figures of (17) set into the paragraph by the Edit tool when its banks land. No run, no print, no source and no statement at this act. Each needle of a bank not yet written at step zero
       is set at this act's counts (7 papers, the 18 keys of part 2, the groups D and V), read against its bank when written (b842's defect
       (k), b844's defect (h)) and set there by the Edit tool, committed before its run; at step zero the dry run prints each needle's bank
       ABSENT and the write is refused. Banks data/b856_ledgerlines.txt and .json.

  prev b855's route for b852's [L1], carried and NOT USED at this act ((R466)(1): b855's [L1] stands, entered by its close).

  python -X utf8 -I -u tools/b856_ledgerlines.py own|prev dry|write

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
import b856_worklist as K   # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
OT = 'OPEN_TRAILS.md'
D = os.path.join(RELAY, 'data')
OT_END = 21050   # ### b856 step zero: OPEN_TRAILS ends with b855's [L1] at :21050, entered by b855's close
OT_LAST = '[L1] THE PAPERS ACT AFTER THE THIRD PANEL OF READERS: THIRTEEN GATED PAPERS'
TEXTS_SHA = '547486cf'
L1_HEAD = '[L1] THE LAST ACT BEFORE THE AUTHOR OPENS THE RECORDS: SEVEN GATED PAPERS'
NPAPERS = 7


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def rd(name):
    p = os.path.join(D, name)
    return io.open(p, encoding='utf-8').read() if os.path.isfile(p) else None


def own(case):
    """b856's [L1] composed: the texts' line :12 with the seat's figures from this act's banks, each by a needle found once"""
    TXB = rd('b856_texts.txt')
    TX = TXB.split(NL)
    case(sha(TXB.encode('utf-8')).startswith(TEXTS_SHA), 'b856`s texts at their banked bytes (%s)' % TEXTS_SHA)
    case(TX[10].startswith('---- [L] THE LEDGER LINE') and TX[12] == '---- end [L]' and TX[11].startswith(L1_HEAD),
         'b856`s block [L] at :11 to :13, its [L1] at :12')

    def one(bank, rx, what):
        t = rd(bank)
        if t is None:
            case(False, '%s: ABSENT (%s)' % (bank, what))
            return None
        m = re.findall(rx, t)
        case(len(m) == 1, '%s: %s found once (%d)' % (bank, what, len(m)))
        return m[0] if m else None
    keys = one('b856_editions.txt', r'KEYS (\d+) IN 7 PAPERS \(GROUP D (\d+) ; VERSION (\d+)\) ; APPLIED (\d+) ; RETURNED UNDER \(4\)\(b\) 0 ; RETURNED UNDER \(4\)\(d\) 0', 'the keys')
    eds = one('b856_editions.txt', r'EDITIONS WRITTEN (\d+) OF 7, EACH A NEW FILE BESIDE ITS SOURCE ; READ BACK EQUAL (\d+)', 'the editions')
    # ### b856: the two needles are b855's as its banks were written; each is read again against this act's bank when written (b842's defect
    # ### (k), b844's defect (h)) and set there by the Edit tool, committed before its run
    rp = one('b856_repin.txt', r'ROWS (\d+) ; DISPOSITIONS (\d+): SAME (\d+), MOVED (\d+), STATEMENT DIFFERS 0, GONE (\d+), UNREAD 0', 'the re-pin reader')   # ### b856 step zero: b855's needle (its bank's own foot), no row GONE wanted by (R466)(2); read again against this act's bank when written
    bc = one('b856_builder_check.txt', r'THE TREATMENT OF \(5\)\) exit \d ; REFUSED LINES (\d+) ; NOTE LINES 0', 'the builder`s check')
    case(rd('b856_builder_check.txt') is not None,
         'the builder`s check bank written (each row it refuses read there when written, (R466)(5)(b))')
    # ### b856: the three needles below are b855's as its banks were written (its reader's scan run again by its defect (f), its (5)(e) naming entries
    # ### Relay); each is read again against this act's bank when written, at component 2 and 4, and set there by the Edit tool, committed before its run
    sc = one('b856_reader_scan.txt', r'TABLE D HITS (\d+) ; TABLE E STRINGS (\d+) ;', 'the reader`s scan')   # ### b856: one run of the scan, its bank b856_reader_scan.txt (:91), no second run
    se = one('b856_sentences.txt', r'READINGS (\d+)[^;]* ; THE KEYS THAT REMOVE \d+, DIFFERS \d+ ; SAME (\d+) ; DIFFERS (\d+) \(at \(i\).*?\) ; NOT APPLICABLE (\d+)', 'the check of (5)(d)')   # ### b856 component 2: set from the bank's own foot when it landed (relay 469e3d9a), the step-zero needle reading it 0 times (scratch needles849.py, yield 1)
    # ### b856 component 6: the foot's NOT READ WITH ITS CAUSE read beside, so that the four parts sum to the readings (56 + 3 + 121 + 1 = 181)
    snr = one('b856_sentences.txt', r'; NOT READ WITH ITS CAUSE (\d+) ;', 'the check of (5)(d), its readings not read with their cause')
    if se and snr:
        case(int(se[1]) + int(se[2]) + int(se[3]) + int(snr) == int(se[0]),
             'the check of (5)(d): SAME, DIFFERS, NOT APPLICABLE and NOT READ WITH ITS CAUSE sum to the readings (%s)' % se[0])
    # ### b856 step zero: no entry is written at this act ((R466)(5)(e)); the needle reads the papers and the names standing twice, read again
    # ### against the bank's own foot when it lands at component 2 (b842's defect (k))
    gl = one('b856_glossary.txt', r'\(5\)\(e\): PAPERS (\d+) ; EDITIONS \d+ ; STANDING \d+ ; TWICE (\d+)', 'the comparison of (5)(e)')
    # ### b856 component 6: the needle set to the search bank's own foot (data/b856_search.txt :67, "(7): PAPERS 20 ; LINES PRINTED 8 ; ITEMS 0 ;
    # ### PLACES BESIDE THE ITEMS 8 ; UNREAD 0"), by the Edit tool after its dry run found it 0 times; the step-zero needle was b855's form, whose search
    # ### counted the citations of Paths by section, a clause this act's search does not write (defects (j))
    sr = one('b856_search.txt', r'\(7\): PAPERS \d+ ; LINES PRINTED (\d+) ; ITEMS (\d+) ; PLACES BESIDE THE ITEMS (\d+) ; UNREAD 0', 'the search of (7)')
    rg = one('b856_registry.txt', r'REGISTRY BLOCKS (\d+), EACH NAMING ITS EDITION THE COPY OF RECORD', 'the registry blocks')
    eo = one('b856_errata.txt', r'DATED LINES (\d+) ; ENTRIES FILED 0 ; ERRATA\.md :(\d+) TO :(\d+) ; READ BACK EQUAL', 'this act`s dated lines')
    # ### b856, (R466)(9) and (16): [L1] after the banks of (16); each needle is the foot the records tool of b824 writes, carried, and the
    # ### table of (16)(d) at the form fixed by scratch setledger848.py
    # ### b856: the two needles are b855's records tool's footers (data/b855_records.txt), read against this act's bank when written
    rk = one('b856_records.txt', r'\(4\)\(a\) THE KERNELS: \d+ AT \d+ TAGS, BLOCKS (\d+) ; TAGS AT THE REMOTE NAMING THE MAP`S COMMIT (\d+) ; ARCHIVES THE SAME AT TWO MAKINGS (\d+) ;', 'the kernels of (16)')
    rpp = one('b856_records.txt', r'\(4\)\(b\) THE PAPERS: BLOCKS (\d+) ; THE SAME AS THE LIST AS THIS ACT`S ENTRIES LEAVE IT (\d+) ;', 'the papers of (16)')
    rl = one('b856_relations.txt', r'\(5\)\(a\) RELATIONS (\d+):', 'the relations of (16)')
    ck = one('b856_checks.txt', r'\(6\)\(a\): PAPERS (\d+) ; EQUAL (\d+) ; DIFFERS (\d+) ; NOT READ (\d+)\.', 'the checks of (16)')
    ri = one('b856_rows_in_prints.txt', r'THE ROWS IN THE PRINTS: PAPERS 20 ; ROWS (\d+) ; DECLARATIONS (\d+) ; FOUND AT ITS TAG (\d+) ; FOUND AT AN EARLIER TAG (\d+) ; A DEFINITION, NO LINE (\d+) ; NOT FOUND IN A BANKED PRINT (\d+)', 'the table of (16)(d)')
    # ### b856 component 6: the figures of (17) set into the paragraph when its banks landed (relay 5cdc36c2, 0a70655c), each needle the bank's own foot
    kt = one('b856_kernel_trees.txt', r'\(17\)\(b\): KERNEL BLOCKS (\d+), WITH A LICENCE FILE (\d+), WITH NONE (\d+)\.', 'the licence files of (17)(b)')
    ktc = one('b856_kernel_trees.txt', r'\(17\)\(a\): SIDE-kernel CUT AT (v[\d.]+), ITS DIFF ONE HELPER FILE, NO LEAN FILE ; SIDE-cosmo, SIDE-trivium AND SIDE-grh-transfer NO COMMIT AND NO TAG', 'the kernels of (17)(a)')
    fo = one('b856_deposit_folders.txt', r'\(17\)\(d\): RECORDS (\d+) ; FOLDERS MADE (\d+) ; NOT MADE (\d+) ; PRINTABLE COPIES IN THEIR FOLDERS (\d+) ;', 'the folders of (17)(d)')
    fc = one('b856_deposit_folders.txt', r'\(17\)\(d\) THE CHECK: PAPERS` FILES EQUAL (\d+), NOT EQUAL (\d+) ; COMPANIONS EQUAL (\d+) OF (\d+) ; FILES SCANNED (\d+) ; HITS IN A KERNEL`S ARCHIVE (\d+) ; HITS IN A PAPER`S FILE, A COPY OR A PAGE TEXT (\d+) ;', 'the check of (17)(d)')
    nc = len(re.findall(r'THE PRINTABLE COPY: NOT MADE WITH ITS CAUSE: the paper`s Markdown holds TeX', rd('b856_deposit_folders.txt') or ''))
    case(nc == 2, 'the folders bank: the copies NOT MADE for TeX the tool does not set, read twice, the monograph`s and The Instructions` (%d)' % nc)
    if None in (kt, ktc, fo, fc):
        return []
    IT = {}
    # ### b856: the gate reads are seven, each of the seven to the gate ((R466)(6)); an amendment bank of (6)(b) beside a
    # ### read (data/b856_gate_read_<KEY>_amend.txt) gives that paper's items after it, the read banked standing unedited
    for p in sorted(glob.glob(os.path.join(D, 'b856_gate_read_*.txt'))):
        k = os.path.basename(p)[len('b856_gate_read_'):-4]
        if k.endswith('_amend'):
            continue
        m = re.findall(r'^## THE ITEMS: (\d+) ', io.open(p, encoding='utf-8').read(), re.M)
        case(len(m) == 1, 'the gate read of %s: its line THE ITEMS once (%s)' % (k, m))
        IT[k] = int(m[0]) if m else None
        ap = os.path.join(D, 'b856_gate_read_%s_amend.txt' % k)
        if os.path.isfile(ap):
            a = re.findall(r'^## THE ITEMS AFTER THE AMENDMENT: (\d+) \(the read banked printed (\d+)\)', io.open(ap, encoding='utf-8').read(), re.M)
            case(len(a) == 1 and m and int(a[0][1]) == int(m[0]), 'the amendment of %s: its line THE ITEMS AFTER THE AMENDMENT once, the read`s count beside it (%s)' % (k, a))
            IT[k] = int(a[0][0]) if a else None
    CARRIED = ()   # ### b856 step zero, (R466)(3)(c): a gate read has no default, each of the seven made, none carried
    NREAD = NPAPERS - len(CARRIED)
    case(len(IT) == NREAD and not set(IT) & set(CARRIED), 'the gate reads: %d of %d banked, %s carried by (3)(c) with none' % (len(IT), NPAPERS, ', '.join(CARRIED)))
    SF = rd('b856_safe.txt') or ''
    ent = re.findall(r'### ### \*\*(\w+) ENTERED IN PLACE OF ITS EARLIER EDITION, THE MAPS REBUILT WHOLE, THE REMOTE`S MAIN READ BACK EQUAL, 20 PAPERS INSIDE, THE REPOSITORY PRIVATE\.\*\*', SF)
    mains = re.findall(r'THE READ-BACK: the remote`s main ([0-9a-f]{8}), equal to the commit True', SF)
    case(len(ent) == len(mains) and len(ent) > 0, 'the entries bank: %d entered, each read back (%s)' % (len(ent), ', '.join(ent)))
    AN = rd('b856_author_answers.txt') or ''
    # ### b856 step zero: the question of (6)(e) read apart from the root's by its header, each CALL block with its PROMPT and RESULT (b855's
    # ### tool counted every CALL, the root's among them, as the question of (6)(e): a defect of b855's tool lettered at this act)
    t0, t1 = [], []
    for blk in re.split(r'(?m)^(?=### CALL tool-use id )', AN):
        hd = re.search(r'(?m)^### PROMPT \d+ \(([^)]*)\):', blk)
        if not blk.startswith('### CALL') or not hd or hd.group(1) == 'Next act':
            continue
        t0 += re.findall(r'^### CALL tool-use id \S+ \(session \S+ transcript line \d+, (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)\.\d+Z\)', blk, re.M)
        t1 += re.findall(r'(?m)^RESULT \(transcript line \d+, (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)\.\d+Z\)', blk)
    case(not re.search(r'(?m)^### CALL tool-use id ', '### PROMPT 1 (Next act): x') and len(re.split(r'(?m)^(?=### CALL tool-use id )', '### CALL tool-use id a\nb\n### CALL tool-use id c\n')) == 3,
         'PLANTED: the answers bank split at each CALL, a PROMPT line read as no CALL')
    case(len(t0) == len(t1) and len(t0) <= 1, 'the answers bank: the question of (6)(e) put %d time(s), answered %d' % (len(t0), len(t1)))
    if None in (keys, eds, rp, bc, sc, se, snr, gl, sr, rg, eo, rk, rpp, rl, ck, ri) or None in IT.values() or len(IT) != NREAD or not mains:
        return []
    ts = lambda s: calendar.timegm(time.strptime(s, '%Y-%m-%dT%H:%M:%S'))
    wait = ts(t1[0]) - ts(t0[0]) if t0 and t1 else 0
    ni = sum(IT.values())
    with_items = sorted(k for k, v in IT.items() if v)
    carried = NPAPERS - len(ent)
    F = (" THE SEAT'S FIGURES FROM THE BANKS: the %s keys of part 2 applied in the seven papers "
         "(group D %s, the version keys %s), none returned, each composition equal to part 2's digest, %s editions written beside their sources and read back equal (relay "
         "`data/b856_editions.txt`); the re-pin reader read %s "
         "dispositions of %s rows, %s SAME, %s MOVED and %s GONE (relay `data/b856_repin.txt`); the map's builder in "
         "its check mode refused %s row(s) of the seven editions (relay `data/b856_builder_check.txt`); the "
         "reader's scan printed %s hits in table D and %s strings of table E (relay `data/b856_reader_scan.txt`); of the %s readings of (5)(d), "
         "%s SAME, %s DIFFERS, %s NOT APPLICABLE and %s NOT READ WITH ITS CAUSE (relay `data/b856_sentences.txt`); the Glossaries of the %s papers read for a name standing twice found %s (relay `data/b856_glossary.txt`); the search of the twenty as they would stand inside printed %s lines and %s items "
         "(relay `data/b856_search.txt`); the gates printed %d item(s) in %d paper(s)%s; %d entered, %d carried%s; the gated repository at %s, "
         "twenty papers, private, the two maps rebuilt (relay `data/b856_safe.txt`); %s registry blocks (relay `data/b856_registry.txt`) and %s "
         "dated lines of ERRATA at :%s to :%s (relay `data/b856_errata.txt`); the records of the deposit prepared again as banks and none opened: "
         "%s kernel blocks, %s tags at their remotes naming the map's commit and %s archives the same at two makings, %s paper blocks, %s the same as "
         "the list of the twenty as this act's entries leave it (relay `data/b856_records.txt`), %s relations by name (relay `data/b856_relations.txt`), of the %s papers inside %s equal to "
         "their copies of record, %s differing and %s not read (relay `data/b856_checks.txt`); the table of (16)(d) read %s rows and %s declarations: "
         "%s found at their tag, %s at an earlier tag of the same kernel, %s a definition with no line and %s not found in a banked print "
         "(relay `data/b856_rows_in_prints.txt`). THE DEPOSIT MADE READY, AS THE BANKS GIVE IT AND WHERE IT DIFFERS FROM THE LINE ABOVE: SIDE-kernel took "
         "one commit and one tag, %s, the line naming a folder of the host removed from its ignore file, the diff one helper file and no Lean file; "
         "SIDE-cosmo, SIDE-trivium and SIDE-grh-transfer took no commit and no tag, NOT CUT, the cause that the lines the scan read as a previous name "
         "are the account's present name, which the author's ruling keeps, so that the change was no byte; of %s kernel blocks %s hold a licence file "
         "and %s none (relay `data/b856_kernel_trees.txt`); %s records, %s folders made and %s not made, %s printable copies in their folders, the copy of "
         "A Place to Stand and of The Instructions NOT MADE, the cause that their Markdown holds formulas the seat's tool does not set; the check: "
         "%s papers' files equal to their copies inside and %s not, companions %s of %s equal, %s files scanned, hits in kernels' archives in %s files "
         "and members and in no paper's file, copy or page text (%s) (relay `data/b856_deposit_folders.txt`). Entered under `(R466)`(9)." % (
             keys[0], keys[1], keys[2], eds[0], rp[1], rp[0], rp[2], rp[3], rp[4], bc, sc[0], sc[1], se[0], se[1], se[2], se[3], snr, gl[0], gl[1], sr[0], sr[1],
             ni, len(with_items), (' (%s)' % ', '.join(with_items)) if with_items else '', len(ent), carried,
             # ### b856 component 6: the gates printed no item, so no question of (6)(e) is put; the one question in the answers bank beside the
             # ### root's is that of (17)(a) (data/b856_put_1.json), the dry of 20:18Z having printed it as (6)(e)'s
             ((', the question of (6)(e) put 0 times, the one question of (17)(a) put once, its wait %d s set apart from the ceiling (relay `data/b856_author_answers.txt`)' % wait)
              if ni == 0 else (', the question of (6)(e) put once, its wait %d s set apart from the ceiling (relay `data/b856_author_answers.txt`)' % wait)) if t0 else ', the question of (6)(e) put 0 times',
             mains[-1], rg, eo[0], eo[1], eo[2], rk[0], rk[1], rk[2], rpp[0], rpp[1], rl, ck[0], ck[1], ck[2], ck[3], ri[0], ri[1], ri[2], ri[3], ri[4], ri[5],
             ktc, kt[0], kt[1], kt[2], fo[0], fo[1], fo[2], fo[3], fc[0], fc[1], fc[2], fc[3], fc[4], fc[5], fc[6]))
    return [('L1', 12, TX[11] + F + ' (relay `data/b856_texts.txt` :12)')]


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
         'OPEN_TRAILS.md ends at :%d with b855`s [L1] (%d line ends)' % (OT_END, ot.count(b'\n')))
    case('Entered under `(R466)`(9)' not in ot.decode('utf-8'), 'OPEN_TRAILS.md holds no line of (R466)(9)')
    case(not OL[OT_END - 3].startswith(OT_LAST), 'PLANTED (negative): :%d read as b855`s [L1] fails' % (OT_END - 2))
    case('`a` b`'.count('`') % 2 == 1, 'PLANTED: an odd count of code marks is found')
    if paras:
        case(len(paras) == 1 and paras[0][2].startswith(L1_HEAD) and paras[0][2].count('Entered under `(R466)`(9)') == 1,
             'one paragraph, [L1], the clause of (9) once')
    add = ''.join(NL + p + NL for _k, _n, p in paras)
    case(all(p.count('`') % 2 == 0 for _k, _n, p in paras), 'each paragraph`s code spans closed')
    case(HM.count(add) == 0 and not re.search(r'\d+\.\d{5,}', add), 'no host form and no figure of five places or more in what is appended')
    new = ot + add.encode('utf-8')
    case(new.startswith(ot) and (not paras or new.count(b'\n') == ot.count(b'\n') + 2), 'the file a prefix of the composition, 2 line ends added (1 line)')
    print('b856 -- (R466)(9): THIS ACT`S LEDGER LINE FOR OPEN_TRAILS.md, mode own, %s (%s)' % (how, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
    bank = ['b856 -- (R466)(9): THIS ACT`S LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b856_ledgerlines.py own write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '',
            "  [L1] b856`s texts :12 -> OPEN_TRAILS.md :%d, sha256 %s" % (n, rows[0]['sha'])]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ; OPEN_TRAILS.md :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (n, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(D, 'b856_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(D, 'b856_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b856', mode='own', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


# ### b856 step zero, (R466)(1): b855's [L1], which its close did not reach, entered by this carried tool. b855's composer (tools/b855_ledgerlines.py
# ### own(), committed at b09f5327, its figures from b855's banks) is read as a module and not edited; data/b855_texts.txt is not edited. Two faults of
# ### b855's tool are mended here, each found once, and lettered as defects at this act: (i) it writes a code mark in "Tate`s thesis", so that its own
# ### control of closed code spans refuses the line; (ii) it reads the root's question in b855's answers bank as the question of (6)(e), where b855 put
# ### none and its closing gives the root's wait of 812 s set apart (data/b855_closing.txt :7). The line says the question of (6)(e) put 0 times, the
# ### root's wait apart, as b855's closing has it.
PREV_OT_END = 21042
PREV_OT_LAST = '[L1] THE SHORT ACT AFTER b849: FIVE GATED PAPERS'
PREV_HEAD = '[L1] THE SHORT ACT AFTER b850: THREE GATED PAPERS'
PREV_MENDS = (
    ('at Tate`s thesis (SRC-32)', "at Tate's thesis (SRC-32)"),
    (', the question of (6)(e) its wait 812 s set apart from the ceiling (relay `data/b855_author_answers.txt`)',
     ", the question of (6)(e) put 0 times, the root's wait of 812 s set apart from the ceiling (relay `data/b855_closing.txt` :7)"),
    ('Entered under `(R465)`(9).', 'Entered under `(R465)`(9), at b856`s step zero by `(R466)`(1).'.replace('b856`s', "b856's")),
)


def run_prev(how):
    import b855_ledgerlines as P851   # noqa: E402
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    paras = P851.own(case)
    case(len(paras) == 1 and paras[0][0] == 'L1' and paras[0][2].startswith(PREV_HEAD), 'b855`s composer: one paragraph, its [L1] from b855`s texts :10')
    CL = rd('b855_closing.txt') or ''
    CLL = CL.split(NL)
    case(len(CLL) > 7 and 'Next act asked' in CLL[6] and '812 s' in CLL[6] and 'The 2 papers asked' not in CL, 'b855`s closing :7: the root`s wait 812 s, no wait of (6)(e)')
    txt = paras[0][2] if paras else ''
    for o, n in PREV_MENDS:
        c = txt.count(o)
        case(c == 1, 'the mend found once: %r (%d)' % (o[:60], c))
        txt = txt.replace(o, n)
    case('Tate`s' not in txt and '(6)(e) its wait' not in txt, 'neither fault left in the line')
    rc, ot = git('show', 'HEAD:%s' % OT)
    work = open(os.path.join(K.PP, OT), 'rb').read()
    case(rc == 0 and work == ot, 'OPEN_TRAILS.md: its working file its blob at the papers` HEAD')
    OL = ot.decode('utf-8').split(NL)
    case(ot.count(b'\n') == PREV_OT_END and OL[PREV_OT_END - 1].startswith(PREV_OT_LAST),
         'OPEN_TRAILS.md ends at :%d with b850`s [L1] (%d line ends)' % (PREV_OT_END, ot.count(b'\n')))
    case(PREV_HEAD not in ot.decode('utf-8'), 'OPEN_TRAILS.md holds no [L1] of b855')
    case(not OL[PREV_OT_END - 3].startswith(PREV_OT_LAST), 'PLANTED (negative): :%d read as b850`s [L1] fails' % (PREV_OT_END - 2))
    case('`a` b`'.count('`') % 2 == 1, 'PLANTED: an odd count of code marks is found')
    add = NL + txt + NL
    case(txt.count('`') % 2 == 0, 'the paragraph`s code spans closed')
    case(HM.count(add) == 0 and not re.search(r'\d+\.\d{5,}', add), 'no host form and no figure of five places or more in what is appended')
    new = ot + add.encode('utf-8')
    case(new.startswith(ot) and new.count(b'\n') == ot.count(b'\n') + 2, 'the file a prefix of the composition, 2 line ends added (1 line)')
    print('b856 -- (R466)(1): b855`S LEDGER LINE FOR OPEN_TRAILS.md, mode prev, %s (%s)' % (how, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
    print()
    print('  ' + txt)
    print()
    for ok, w in ctl:
        print('  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w))
    good = sum(1 for ok, _w in ctl if ok)
    if good != len(ctl):
        print('### ### **b855`S LEDGER LINE ; CONTROLS %d OF %d AS WANTED ; %s -- NOTHING WRITTEN.**' % (good, len(ctl), 'DRY' if how != 'write' else 'REFUSED'))
        return 1 if how == 'write' else 0
    if how != 'write':
        print('### ### **b855`S LEDGER LINE ; CONTROLS %d OF %d AS WANTED ; DRY.**' % (good, len(ctl)))
        return 0
    p = os.path.join(K.PP, OT)
    with open(p + '.tmp', 'wb') as f:
        f.write(new)
    os.replace(p + '.tmp', p)
    eq = open(p, 'rb').read() == new
    n = ot.count(b'\n') + 2
    rows = [dict(key='L1', act='b855', texts_line=10, ot_line=n, sha=sha(txt)[:16])]
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b856 -- (R466)(1): b855`S LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b856_ledgerlines.py prev write (%s)' % stamp, '',
            '### b855`s composer read as a module (tools/b855_ledgerlines.py own(), not edited), its figures from b855`s banks; data/b855_texts.txt not edited;',
            '### the two faults of b855`s tool mended here, each found once (the code mark in Tate`s thesis; the root`s question read as the question of (6)(e)).',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '',
            "  [L1] b855`s texts :10 -> OPEN_TRAILS.md :%d, sha256 %s" % (n, rows[0]['sha'])]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **b855`S LEDGER LINE 1 ; OPEN_TRAILS.md :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (n, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(D, 'b856_ledgerlines_b855.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(D, 'b856_ledgerlines_b855.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b856', mode='prev', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == 'own' and sys.argv[2] in ('dry', 'write'):
        sys.exit(run_own(sys.argv[2]))
    if len(sys.argv) == 3 and sys.argv[1] == 'prev' and sys.argv[2] in ('dry', 'write'):
        sys.exit(run_prev(sys.argv[2]))
    sys.exit(__doc__)
