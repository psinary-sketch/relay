# -*- coding: utf-8 -*-
"""tools/b849_ledgerlines.py -- b849, (R459)(9): THIS ACT'S LEDGER LINE [L1] TO OPEN_TRAILS.md.

b849's own: carried from tools/b848_ledgerlines.py by the standing carry (data/b849_carry_ledgerlines.txt; b848 -> b849, b847 -> b848,
R458 -> R459, R457 -> R458) and set at step zero by scratch setledger849.py ((R459)(2)(gg)) to this act's name, counts and page: one mode,
own; b848's [L1] stands at OPEN_TRAILS.md :21038 already. Its form is b848's -- the paragraph the line of block [L] with the seat's figures
read from the banks by needles each found once, the texts' line cited, appended to OPEN_TRAILS.md after one blank line, no dated line
rewritten, the file read back, each control able to fail and a control not as wanted holding the whole write.

  own  (R459)(9): this act's [L1] of data/b849_texts.txt (:12) with its figures from this act's banks: the run of (17) and its verdict, the
       keys and editions, the re-pin reader, the builder's check, the reader's scan, the check of (5)(d), the Glossary comparison of (5)(e),
       the search of (7), the twelve gate reads, the entries, the answers where the question of (6)(e) was put, the registry blocks, this act's
       dated lines of ERRATA, the four prints of (18) and the banks of (16) with the table of (16)(d); so it runs after the registry and ERRATA
       writes and after the banks of (16). No source and no statement at this act. Each needle of a bank not yet written at step zero is set at
       this act's counts (12 papers, the keys of parts 2 and 3, the groups F, G, Q and V), read against its bank when written (b842's defect
       (k), b844's defect (h)) and set there by the Edit tool, committed before its run; at step zero the dry run prints each needle's bank
       ABSENT and the write is refused. Banks data/b849_ledgerlines.txt and .json.

  python -X utf8 -I -u tools/b849_ledgerlines.py own dry|write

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
import b849_worklist as K   # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
OT = 'OPEN_TRAILS.md'
D = os.path.join(RELAY, 'data')
OT_END = 21038
OT_LAST = '[L1] THE RECORDS ACT: FOURTEEN GATED PAPERS'
TEXTS_SHA = 'a0306ba6'
L1_HEAD = '[L1] THE SHORT ACT AFTER b848: TWELVE GATED PAPERS'
NPAPERS = 12


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def rd(name):
    p = os.path.join(D, name)
    return io.open(p, encoding='utf-8').read() if os.path.isfile(p) else None


def own(case):
    """b849's [L1] composed: the texts' line :12 with the seat's figures from this act's banks, each by a needle found once"""
    TXB = rd('b849_texts.txt')
    TX = TXB.split(NL)
    case(sha(TXB.encode('utf-8')).startswith(TEXTS_SHA), 'b849`s texts at their banked bytes (%s)' % TEXTS_SHA)
    case(TX[10].startswith('---- [L] THE LEDGER LINE') and TX[12] == '---- end [L]' and TX[11].startswith(L1_HEAD),
         'b849`s block [L] at :11 to :13, its [L1] at :12')

    def one(bank, rx, what):
        t = rd(bank)
        if t is None:
            case(False, '%s: ABSENT (%s)' % (bank, what))
            return None
        m = re.findall(rx, t)
        case(len(m) == 1, '%s: %s found once (%d)' % (bank, what, len(m)))
        return m[0] if m else None
    rv = one('b849_residue_product.txt', r'(?m)^### ### \*\*THE REGISTERED READING (HOLDS|DOES NOT HOLD), THE MEAN OF C_P OVER THE SIX COLUMNS (-?\d+\.\d+)', 'the verdict of (17)')   # ### b849 step zero: the form tools/b849_residue_product.py writes as its last line
    keys = one('b849_editions.txt', r'KEYS (\d+) IN 12 PAPERS \(GROUP F (\d+) ; GROUP G (\d+) ; GROUP Q (\d+) ; VERSION (\d+)\) ; APPLIED (\d+) ; RETURNED UNDER \(4\)\(b\) 0 ; RETURNED UNDER \(4\)\(d\) 0', 'the keys')
    eds = one('b849_editions.txt', r'EDITIONS WRITTEN (\d+) OF 12, EACH A NEW FILE BESIDE ITS SOURCE ; READ BACK EQUAL (\d+)', 'the editions')
    # ### b849: the two needles are b848's as its banks were written; each is read again against this act's bank when written (b842's defect
    # ### (k), b844's defect (h)) and set there by the Edit tool, committed before its run
    rp = one('b849_repin.txt', r'ROWS (\d+) ; DISPOSITIONS (\d+): SAME (\d+), MOVED (\d+), STATEMENT DIFFERS 0, GONE 0, UNREAD 0', 'the re-pin reader')
    bc = one('b849_builder_check.txt', r'THE TREATMENT OF \(5\)\) exit \d ; REFUSED LINES (\d+) ; NOTE LINES 0', 'the builder`s check')
    case(rd('b849_builder_check.txt') is not None,
         'the builder`s check bank written (each row it refuses read there when written, (R459)(5)(b))')
    # ### b849: the three needles below are b848's as its banks were written (its reader's scan run again by its defect (f), its (5)(e) naming entries
    # ### Relay); each is read again against this act's bank when written, at component 2 and 4, and set there by the Edit tool, committed before its run
    sc = one('b849_reader_scan.txt', r'TABLE D HITS (\d+) ; TABLE E STRINGS (\d+) ;', 'the reader`s scan')   # ### b849: one run of the scan, its bank b849_reader_scan.txt (:91), no second run
    se = one('b849_sentences.txt', r'READINGS (\d+)[^;]* ; THE KEYS THAT REMOVE \d+, DIFFERS \d+ ; SAME (\d+) ; DIFFERS (\d+) \(at \(i\).*?\) ; NOT APPLICABLE (\d+)', 'the check of (5)(d)')   # ### b849 component 2: set from the bank's own foot when it landed (relay 469e3d9a), the step-zero needle reading it 0 times (scratch needles849.py, yield 1)
    # ### b849 component 6: the foot's NOT READ WITH ITS CAUSE read beside, so that the four parts sum to the readings (56 + 3 + 121 + 1 = 181)
    snr = one('b849_sentences.txt', r'; NOT READ WITH ITS CAUSE (\d+) ;', 'the check of (5)(d), its readings not read with their cause')
    if se and snr:
        case(int(se[1]) + int(se[2]) + int(se[3]) + int(snr) == int(se[0]),
             'the check of (5)(d): SAME, DIFFERS, NOT APPLICABLE and NOT READ WITH ITS CAUSE sum to the readings (%s)' % se[0])
    # ### b849 step zero: no entry is written at this act ((R459)(5)(e)); the needle reads the papers and the names standing twice, read again
    # ### against the bank's own foot when it lands at component 2 (b842's defect (k))
    gl = one('b849_glossary.txt', r'\(5\)\(e\): PAPERS (\d+) ; EDITIONS \d+ ; STANDING \d+ ; TWICE (\d+)', 'the comparison of (5)(e)')
    sr = one('b849_search.txt', r'; LINES (\d+) ; ITEMS (\d+) ; NO ITEM (\d+) ; BESIDE (\d+) ; UNREAD 0', 'the search of (7)')
    rg = one('b849_registry.txt', r'REGISTRY BLOCKS (\d+), EACH NAMING ITS EDITION THE COPY OF RECORD', 'the registry blocks')
    eo = one('b849_errata.txt', r'DATED LINES (\d+) ; ENTRIES FILED 0 ; ERRATA\.md :(\d+) TO :(\d+) ; READ BACK EQUAL', 'this act`s dated lines')
    # ### b849, (R459)(9) and (16): [L1] after the banks of (16); each needle is the foot the records tool of b824 writes, carried, and the
    # ### table of (16)(d) at the form fixed by scratch setledger848.py
    # ### b849: the two needles are b848's records tool's footers (data/b848_records.txt), read against this act's bank when written
    rk = one('b849_records.txt', r'\(4\)\(a\) THE KERNELS: \d+ AT \d+ TAGS, BLOCKS (\d+) ; TAGS AT THE REMOTE NAMING THE MAP`S COMMIT (\d+) ; ARCHIVES THE SAME AT TWO MAKINGS (\d+) ;', 'the kernels of (16)')
    rpp = one('b849_records.txt', r'\(4\)\(b\) THE PAPERS: BLOCKS (\d+) ; THE SAME AS THE LIST AS THIS ACT`S ENTRIES LEAVE IT (\d+) ;', 'the papers of (16)')
    rl = one('b849_relations.txt', r'\(5\)\(a\) RELATIONS (\d+):', 'the relations of (16)')
    ck = one('b849_checks.txt', r'\(6\)\(a\): PAPERS (\d+) ; EQUAL (\d+) ; DIFFERS (\d+) ; NOT READ (\d+)\.', 'the checks of (16)')
    ri = one('b849_rows_in_prints.txt', r'THE ROWS IN THE PRINTS: PAPERS 20 ; ROWS (\d+) ; DECLARATIONS (\d+) ; FOUND AT ITS TAG (\d+) ; FOUND AT AN EARLIER TAG (\d+) ; A DEFINITION, NO LINE (\d+) ; NOT FOUND IN A BANKED PRINT (\d+)', 'the table of (16)(d)')
    # ### b849 component 5: set from the bank's own foot when it landed (relay a749636b), the step-zero needle reading it 0 times; the four
    # ### figures are the foot's count on the three or fewer, the name lines in (P)'s form as printed, and the rest by difference
    pf = one('b849_axiom_prints.txt', r'THE FOUR PRINTS: (\d+) OF 4 ON THE STANDARD THREE OR FEWER ; ERROR LINES (\d+) ; CONTROLS (\d+) OF (\d+) AS WANTED\.', 'the four prints of (18)')
    pr = None
    if pf:
        npl = len(re.findall(r'(?m)^\s+\S+: axioms (?:none|\[[^\]]*\]), SIDE-[a-z0-9-]+ at [0-9a-f]{7,40}', rd('b849_axiom_prints.txt')))
        case(pf[2] == pf[3], 'b849_axiom_prints.txt: its controls all as wanted (%s of %s)' % (pf[2], pf[3]))
        pr = (str(npl), pf[0], str(npl - int(pf[0])), str(4 - npl))
    IT = {}
    # ### b849: the gate reads are twelve, each of the twelve to the gate ((R459)(6)); an amendment bank of (6)(b) beside a
    # ### read (data/b849_gate_read_<KEY>_amend.txt) gives that paper's items after it, the read banked standing unedited
    for p in sorted(glob.glob(os.path.join(D, 'b849_gate_read_*.txt'))):
        k = os.path.basename(p)[len('b849_gate_read_'):-4]
        if k.endswith('_amend'):
            continue
        m = re.findall(r'^## THE ITEMS: (\d+) ', io.open(p, encoding='utf-8').read(), re.M)
        case(len(m) == 1, 'the gate read of %s: its line THE ITEMS once (%s)' % (k, m))
        IT[k] = int(m[0]) if m else None
        ap = os.path.join(D, 'b849_gate_read_%s_amend.txt' % k)
        if os.path.isfile(ap):
            a = re.findall(r'^## THE ITEMS AFTER THE AMENDMENT: (\d+) \(the read banked printed (\d+)\)', io.open(ap, encoding='utf-8').read(), re.M)
            case(len(a) == 1 and m and int(a[0][1]) == int(m[0]), 'the amendment of %s: its line THE ITEMS AFTER THE AMENDMENT once, the read`s count beside it (%s)' % (k, a))
            IT[k] = int(a[0][0]) if a else None
    case(len(IT) == NPAPERS, 'the gate reads: %d of %d banked' % (len(IT), NPAPERS))
    SF = rd('b849_safe.txt') or ''
    ent = re.findall(r'### ### \*\*(\w+) ENTERED IN PLACE OF ITS EARLIER EDITION, THE MAPS REBUILT WHOLE, THE REMOTE`S MAIN READ BACK EQUAL, 20 PAPERS INSIDE, THE REPOSITORY PRIVATE\.\*\*', SF)
    mains = re.findall(r'THE READ-BACK: the remote`s main ([0-9a-f]{8}), equal to the commit True', SF)
    case(len(ent) == len(mains) and len(ent) > 0, 'the entries bank: %d entered, each read back (%s)' % (len(ent), ', '.join(ent)))
    AN = rd('b849_author_answers.txt') or ''
    t0 = re.findall(r'^### CALL tool-use id \S+ \(session \S+ transcript line \d+, (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)\.\d+Z\)', AN, re.M)
    t1 = re.findall(r'^RESULT \(transcript line \d+, (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)\.\d+Z\)', AN, re.M)
    case(len(t0) == len(t1) and len(t0) <= 1, 'the answers bank: the question of (6)(e) put %d time(s), answered %d' % (len(t0), len(t1)))
    if None in (rv, keys, eds, rp, bc, sc, se, snr, gl, sr, rg, eo, rk, rpp, rl, ck, ri, pr) or None in IT.values() or len(IT) != NPAPERS or not mains:
        return []
    ts = lambda s: calendar.timegm(time.strptime(s, '%Y-%m-%dT%H:%M:%S'))
    wait = ts(t1[0]) - ts(t0[0]) if t0 and t1 else 0
    ni = sum(IT.values())
    with_items = sorted(k for k, v in IT.items() if v)
    carried = NPAPERS - len(ent)
    F = (" THE SEAT'S FIGURES FROM THE BANKS: the registered run of (17) read %s, the mean of its six columns at the product %s (relay "
         "`data/b849_registration_residue_product.txt`; `data/b849_residue_product.txt`); the %s keys of parts 2 and 3 applied in the twelve papers "
         "(group F %s, group G %s, group Q %s, the version keys %s), none returned, each composition equal to its part's digest, %s editions written beside their sources and read back equal (relay "
         "`data/b849_editions.txt`); the re-pin reader read %s "
         "dispositions of %s rows, %s SAME and %s MOVED (relay `data/b849_repin.txt`); the map's builder in "
         "its check mode refused %s row(s) of the twelve editions (relay `data/b849_builder_check.txt`); the "
         "reader's scan printed %s hits in table D and %s strings of table E (relay `data/b849_reader_scan.txt`); of the %s readings of (5)(d), "
         "%s SAME, %s DIFFERS, %s NOT APPLICABLE and %s NOT READ WITH ITS CAUSE (relay `data/b849_sentences.txt`); the Glossaries of the %s papers read for a name standing twice found %s (relay `data/b849_glossary.txt`); the search of the twenty as they would stand inside printed %s lines and %s items "
         "(relay `data/b849_search.txt`); the gates printed %d item(s) in %d paper(s)%s; %d entered, %d carried%s; the gated repository at %s, "
         "twenty papers, private, the two maps rebuilt (relay `data/b849_safe.txt`); %s registry blocks (relay `data/b849_registry.txt`) and %s "
         "dated lines of ERRATA at :%s to :%s (relay `data/b849_errata.txt`); of the four names of (18), %s printed, %s on the three standard axioms or "
         "fewer, %s with another axiom or an error line and %s not printed (relay `data/b849_axiom_prints.txt`); the records of the deposit prepared again as banks and none opened: "
         "%s kernel blocks, %s tags at their remotes naming the map's commit and %s archives the same at two makings, %s paper blocks, %s the same as "
         "the list of the twenty as this act's entries leave it (relay `data/b849_records.txt`), %s relations by name (relay `data/b849_relations.txt`), of the %s papers inside %s equal to "
         "their copies of record, %s differing and %s not read (relay `data/b849_checks.txt`); the table of (16)(d) read %s rows and %s declarations: "
         "%s found at their tag, %s at an earlier tag of the same kernel, %s a definition with no line and %s not found in a banked print "
         "(relay `data/b849_rows_in_prints.txt`). Entered under `(R459)`(9)." % (
             'THE REGISTERED READING ' + rv[0], '%.4f' % float(rv[1]), keys[0], keys[1], keys[2], keys[3], keys[4], eds[0], rp[1], rp[0], rp[2], rp[3], bc, sc[0], sc[1], se[0], se[1], se[2], se[3], snr, gl[0], gl[1], sr[0], sr[1],
             ni, len(with_items), (' (%s)' % ', '.join(with_items)) if with_items else '', len(ent), carried,
             (', the question of (6)(e) its wait %d s set apart from the ceiling (relay `data/b849_author_answers.txt`)' % wait) if t0 else '',
             mains[-1], rg, eo[0], eo[1], eo[2], pr[0], pr[1], pr[2], pr[3], rk[0], rk[1], rk[2], rpp[0], rpp[1], rl, ck[0], ck[1], ck[2], ck[3], ri[0], ri[1], ri[2], ri[3], ri[4], ri[5]))
    return [('L1', 12, TX[11] + F + ' (relay `data/b849_texts.txt` :12)')]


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
         'OPEN_TRAILS.md ends at :%d with b848`s [L1] (%d line ends)' % (OT_END, ot.count(b'\n')))
    case('Entered under `(R459)`(9)' not in ot.decode('utf-8'), 'OPEN_TRAILS.md holds no line of (R459)(9)')
    case(not OL[OT_END - 3].startswith(OT_LAST), 'PLANTED (negative): :%d read as b848`s [L1] fails' % (OT_END - 2))
    case('`a` b`'.count('`') % 2 == 1, 'PLANTED: an odd count of code marks is found')
    if paras:
        case(len(paras) == 1 and paras[0][2].startswith(L1_HEAD) and paras[0][2].count('Entered under `(R459)`(9)') == 1,
             'one paragraph, [L1], the clause of (9) once')
    add = ''.join(NL + p + NL for _k, _n, p in paras)
    case(all(p.count('`') % 2 == 0 for _k, _n, p in paras), 'each paragraph`s code spans closed')
    case(HM.count(add) == 0 and not re.search(r'\d+\.\d{5,}', add), 'no host form and no figure of five places or more in what is appended')
    new = ot + add.encode('utf-8')
    case(new.startswith(ot) and (not paras or new.count(b'\n') == ot.count(b'\n') + 2), 'the file a prefix of the composition, 2 line ends added (1 line)')
    print('b849 -- (R459)(9): THIS ACT`S LEDGER LINE FOR OPEN_TRAILS.md, mode own, %s (%s)' % (how, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
    bank = ['b849 -- (R459)(9): THIS ACT`S LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b849_ledgerlines.py own write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '',
            "  [L1] b849`s texts :12 -> OPEN_TRAILS.md :%d, sha256 %s" % (n, rows[0]['sha'])]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ; OPEN_TRAILS.md :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (n, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(D, 'b849_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(D, 'b849_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b849', mode='own', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == 'own' and sys.argv[2] in ('dry', 'write'):
        sys.exit(run_own(sys.argv[2]))
    sys.exit(__doc__)
