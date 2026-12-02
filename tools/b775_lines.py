# -*- coding: utf-8 -*-
"""tools/b775_lines.py -- b775, (R385)(4)(e), (4)(g) and (6): THE LINES EACH EDITION BRINGS TO THE OTHER DOCUMENTS OF THE PAPERS'
REPOSITORY, each line a text names read before the text is filed. Written by the Write tool and committed before any run of it (N2).

  python -X utf8 -I -u tools/b775_lines.py controls
  python -X utf8 -I -u tools/b775_lines.py dry <key> --in <dir> --answers <json> [--edition <file>]   compose, read, print; write nothing
  python -X utf8 -I -u tools/b775_lines.py write <key> --in <dir>          answers from data/b775_fill_answers.json alone

ITS SECOND FORM COMPOSES TEXTS [1] TO [18]. For each key, after its edition is written by tools/b775_write.py and before the papers'
commit that takes both:
  REGISTRY   one block appended at the file's end, no row above edited. Its table's rows open with the row's line and not its ID, so
             that the block adds no row whose ID the file holds ((R355)(2)(i); tools/standing/rowid.py's refusals read as a control,
             defect (p)): each row's File and Version cells as they stand, the source, the edition's version and file, its title (its
             first heading) and its version line. Beneath: a text's own words on its row (text [8]); part 2's REGISTRY clauses as
             written ((T)(1), (T)(5), (T)(7), (T)(9)); texts [11] and [13]'s word counts and text [11]'s kernel cell; text [16]'s earlier
             title. Texts [1], [3], [12] and [15]'s rows by the answer rows_unnamed (data/b775_put_7.json question 1).
  ERRATA     appended at the end, each numbered E-<date>-<n> after the date's highest: text [2]'s widths erratum by the answer widths;
             (T)(2), (T)(7) and (T)(9)'s by the answer errata_form; the delivered erratum for Theorem 8.5 of The Trivium Identity
             Subspace with text [10], as written, the act setting its date, number, act and ruling.
  OPEN_TRAILS one dated head and the lines at the end: (T)(3), (T)(6) with its further piece, (T)(8) and (T)(9)'s orders as written;
             (T)(4), (T)(5) and (T)(7)'s fact items, one line each; the delivered fact item for Theorem 8.5; text [10]'s line of (4)(g)
             by the answer doors; text [13]'s line on the held residue file, which stays where it is and unedited (the author's word on
             data/b775_put_8.json, 8.2: no route of the one-call tool moves a file, and this tool has none), and its line on the premise
             order by the answer premise; text [16]'s fact item by the answer display172; (T)(7)'s second fact item, naming three orders the
             live ledger does not hold, by the answer archived (data/b775_put_10.json). The roster (tools/standing/orders.py) read before
             and after: exactly the orders the key enters move, each absent before and OPEN after (the roster enters an order at its first
             mention outside a quotation, so a fact item naming an order the ledger does not hold enters it).
  A DATED LINE beneath a named line, no line of the file rewritten: text [2]'s beneath THE_FINDINGS_AS_THEY_STAND.md :493 (widths);
             text [10]'s beneath internal/CATALOGOS.md :442 (catalogos, data/b775_put_9.json) and, by the answer doors=beneath, beneath
             the archived index of doors.
THE READ: every line the key's lines name, at the papers' HEAD, a kernel's clone at the ref named, the relay at its HEAD, or the delivered
text's keys by the composer's parse (tools/b775_edition.py), each with an anchor (exact, normalised, or across the line's wrap, by
tools/b773_errata.py's read_row); an erratum named by its number, read as one heading of ERRATA; a file named, read at HEAD by its
digest; an edition's rows named by label, read in the edition's tables; text [18]'s three archived orders, each one's latest line read
and printed. A line NOT AS NAMED or NOT FOUND holds the write.
THE HOLDS: the edition WRITTEN (data/b775_editions.json) and its file's bytes at the papers' working tree equal to the bank's; the papers'
working tree clean but for that file and the two standing untracked files; each ledger's bytes at HEAD a prefix of its new bytes (N3); no
source file of the eighteen touched; no field left; backticks paired; the identifiers and the account counted and never printed, none
allowed; the card's screens; the (R355) row-ID rule over every ledger the key writes; the edition's title or subtitle where a clause gives
it; section 4 of text [10]'s edition present where the line of (4)(g) names it.
No PLACE-papers line is printed but what this tool composes, a named line NOT AS NAMED and text [18]'s three archived lines, each through
the screens; no git write; nothing fetched; no kernel written.
"""
import io
import json
import os
import re
import shutil
import sys
import tempfile

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b775_worklist as K   # noqa: E402
import b773_errata as E     # noqa: E402
import b775_edition as E5   # noqa: E402
import rowid as RID         # noqa: E402

ACT, NL, PP = 'b775', '\n', K.PP
REG, ERR, OT = 'REGISTRY.md', 'ERRATA.md', 'OPEN_TRAILS.md'
CLAUSES, CLAUSES_SHA16 = 'data/b775_clauses.txt', '802aa2224ace59b4'
PUT7, PUT8, PUT9 = 'data/b775_put_7.json', 'data/b775_put_8.json', 'data/b775_put_9.json'
ANSWERS = 'data/b775_fill_answers.json'
# ### the author's word on 7b (data/b775_author_words_preseal.txt, appended 2026-12-02T15:43:19Z): the widths option's words with one
# ### sentence of What the lines say replaced (the answer widths=changed), both sentences read whole between the word's own quotation marks
PRESEAL = 'data/b775_author_words_preseal.txt'
W7B_OPEN = ('7b, the widths erratum: the option "These words", with one sentence changed. In the field What the lines say, the sentence "')
W7B_MID, W7B_END = '" is replaced by: "', '" Every other word of the option stands'
EJSON = 'data/b775_editions.json'
RJSON = 'data/b775_rows.json'
LBANK, LJSON = 'data/b775_lines.txt', 'data/b775_lines.json'
FINDS = 'phase2/method/THE_FINDINGS_AS_THEY_STAND.md'
CATALOGOS = 'internal/CATALOGOS.md'
ARCH_OT2 = 'archive/2026-08-24-ledger-split/OPEN_TRAILS-archive-2-historical-landings-and-programs.md'
TIS = 'phase1.5/deep-structure/TRIVIUM_IDENTITY_SUBSPACE.md'
GRH = 'phase1.5/spectral/GRH_CASCADE.md'
RCC = 'phase1.5/rcurve/R_CURVE_CRITERION.md'
PATHS_SRC = 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE.md'
HELD, HELD_SHA16 = 'phase1.5/proofs/HELD_RESIDUE_v1_1.md', '39135028c2d8011c'
E85_SIZE, E85_SHA16 = 3752, '9d753e32d70e5e51'
OPTIONS = dict(versions=('major', 'minor'), rows_unnamed=('appended', 'none'), widths=('words', 'changed', 'held'), errata_form=('errata', 'as_written'),
               doors=('end', 'beneath', 'held'), held_residue=('stays',), display172=('words', 'navigator'), premise=('line', 'none'),
               catalogos=('words', 'held'), archived=('as_written', 'held'))
# ### the answers each key reads beside the versions (a key's write waits on its own answers alone)
NEEDS = dict(P1=('rows_unnamed',), P2=('widths',), P3=('rows_unnamed', 'errata_form'), P10=('doors', 'catalogos'), P12=('rows_unnamed',),
             P13=('held_residue', 'premise'), P14=('errata_form',), P15=('rows_unnamed',), P16=('display172',), P18=('errata_form', 'archived'))
VERSIONS = {
    'major': dict(P1='v3.0', P2='v1.0', P3='v6.0', P4='v3.0.0', P5='v3.0', P6='v3.0', P7='v4.0', P8='v3.0', P9='v3.0', P10='v1.0',
                  P11='v1.0', P12='v1.0', P13='v2.0', P14='v1.0.0', P15='v2.0.0', P16='v1.0.0', P17='v1.0', P18='v2.0'),
    'minor': dict(P1='v2.1', P2='v0.3', P3='v6.0', P4='v2.6.0', P5='v2.4', P6='v2.4', P7='v3.4', P8='v2.4', P9='v2.4', P10='v0.8',
                  P11='v0.6', P12='v0.20', P13='v1.3', P14='v0.10.0', P15='v1.2.0', P16='v0.3.0', P17='v0.3', P18='v1.5'),
}
COMPOSED = tuple('P%d' % i for i in range(1, 19))
LABELS = ('Heading', 'Filed', 'What the lines say', 'What is true', 'The correction', 'Scope', 'Status')

# ### THE ROWS EACH KEY'S BLOCK NAMES: (ID, REGISTRY line, the File cell's anchor, the answer that gates it or None, the text's own words)
ROWS = dict(
    P1=[('d1-8', 90, '`day1/ONE_PAGE_PROOF.md`', 'rows_unnamed', None)],
    P2=[('1.5c-24', 180, '`phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v0_2.md`', None, None)],
    P3=[('d1-1', 83, '`day1/A_Place_to_Stand.md`', 'rows_unnamed', None)],
    P4=[('d1-3', 85, '`day1/Which_Structure_Confines.md`', None, None)],
    P5=[('d1-2', 84, '`day1/Exhaustive_Enumeration.md`', None, None)],
    P6=[('d1-4', 86, '`day1/Spectral_Inertness.md`', None, None)],
    P7=[('d1-5', 87, '`day1/Seven_Mechanism_Classes.md`', None, None)],
    P8=[('d1-7', 89, '`day1/Silence_of_Foundations.md`', None,
         'The row\'s note, "10 systems, falsifiable", gives way to the paper\'s nine, as the edition\'s text orders it (its paragraph on '
         'what the edition changes in other documents: "its note of ten systems gives way to the paper\'s nine").')],
    P9=[('d1-6', 88, '`day1/Third_Identity_Element.md`', None, None)],
    P10=[('1.5a-5', 503, '`phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE.md`', None, None)],
    P11=[('1.5a-6', 509, '`phase1.5/proofs/THE_UNCONDITIONAL_SURROUND.md`', None, None)],
    P12=[('1.5a-7', 146, '`phase1.5/proofs/INDEX_ARITY_AT_THE_CRITICAL_LINE.md`', 'rows_unnamed', None)],
    P13=[('1.5a-8', 905, '`phase1.5/proofs/THE_RESIDUE_OF_RH.md`', None, None)],
    P14=[('1.5c-16', 483, '`phase1.5/spectral/BALANCE_AND_POSITIVITY.md`', None, None)],
    P15=[('1.5b-6', 157, '`phase1.5/simplicity/SIMPLICITY_OF_RIEMANN_ZEROS.md`', 'rows_unnamed', None)],
    P16=[('1.5g-4', 218, '`phase1.5/rcurve/R_CURVE_CRITERION.md`', None, None)],
    P17=[('1.5e-7', 1019, '`phase1.5/deep-structure/THE_TWO_THREE_SUBSTRATE_AND_THE_TRIVIUM.md`', None, None)],
    P18=[('1.5h-8', 230, '`phase1.5/method/INVARIANCE_BARRIERS.md`', None, None)],
)
T9_NOTE_ROW = ('1.5f-4', 209, '`phase1.5/structural/FOUNDATIONS_OF_THE_SIDE_PROGRAMME.md`')
# ### rows a key's note names and the block does not take as an edition: each read by its ID and File cell before the block is composed
NOTE_ROWS = dict(P3=[T9_NOTE_ROW],
                 P14=[('1.5d-4', 189, '`phase1.5/spectral/GRH_CASCADE.md`'), ('1.5c-18', 1092, '`THE_CLAUSE_AND_ITS_COMPILED_FACES.md`'),
                      ('1.5c-19', 1093, '`THE_CLAUSE_AT_THE_DIRICHLET_INSTANCE.md`')],
                 P18=[('p2-4', 264, '`phase2/method/E_DIFFICULTY_THEOREM.md`')])
# ### THE NAMED LINES EACH KEY READS: (where, path, line or (a, b), anchor); where pp | k (kernel, ref, file) | relay | keys (text key, ids)
# ### | errata (ERRATA, None, its number) | file (path, None, sha256's opening or None) | edition (None, None, labels)
READS = dict(
    P1=[('pp', REG, 90, '| d1-8 |'), ('pp', REG, 1336, 'd1-8, its next edition')],
    P2=[('pp', REG, 180, '| 1.5c-24 |'),
        ('pp', 'phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v0_2.md', 242, 'for widths from 34 to 60'),
        ('pp', FINDS, 493, 'negative beyond its bound from width 34 to 60'),
        ('pp', 'FINDINGS.md', 5533, 'negative beyond its bound at widths 34-35, 39-60'),
        ('relay', 'data/b522_report.txt', (54, 90), 'negative beyond B : [34.0, 35.0, 39.0')],
    P3=[('pp', REG, 83, '| d1-1 |'), ('pp', REG, 209, '| 1.5f-4 |'),
        ('pp', 'phase1.5/structural/FOUNDATIONS_OF_THE_SIDE_PROGRAMME.md', 230, 'bypasses this obstruction'),
        ('pp', 'phase1.5/structural/FOUNDATIONS_OF_THE_SIDE_PROGRAMME.md', 232, 'The 167-year delay of RH was structural'),
        ('pp', 'phase1.5/structural/FOUNDATIONS_OF_THE_SIDE_PROGRAMME.md', 485, 'machine-checkable end-to-end'),
        ('pp', 'phase1.5/structural/FOUNDATIONS_OF_THE_SIDE_PROGRAMME.md', 161, 'formally verified in Lean 4'),
        ('pp', 'phase1.5/structural/FOUNDATIONS_OF_THE_SIDE_PROGRAMME.md', 161, '22 theorems'),
        ('k', ('SIDE-compression', 'main', 'SIDECompression/ChainLength.lean'), 39, 'theorem compression'),
        ('k', ('SIDE-compression', 'main', 'SIDECompression/Basic.lean'), 153, 'theorem xi_compression'),
        ('k', ('SIDE-compression', 'main', 'SIDECompression/Basic.lean'), 165, 'theorem xi_chain_length_seven'),
        ('k', ('SIDE-explicit-formula', 'v0.47', 'SIDEExplicitFormula/Seam.lean'), 101, 'theorem h2_sign_iff_rh'),
        ('pp', 'internal/CONVERGENCE.md', (11664, 11700), 'r = +0.3385'),
        ('pp', 'internal/CONVERGENCE.md', (11664, 11700), '(n=56)'),
        ('pp', 'internal/CONVERGENCE.md', (11664, 11700), '-0.21'),
        ('pp', 'internal/CONVERGENCE.md', (11664, 11700), '879'),
        ('pp', 'internal/CONVERGENCE.md', 35884, '879 L-functions'),
        ('pp', 'internal/CONVERGENCE.md', (35884, 35885), 'r = +0.42'),
        ('keys', 'P3', None, ('L-392', 'L-393', 'L-394', 'L-395', 'L-396'))],
    P4=[('pp', REG, 85, '| d1-3 |')],
    P5=[('pp', REG, 84, '| d1-2 |')],
    P6=[('pp', REG, 86, '| d1-4 |'),
        ('pp', 'day1/Spectral_Inertness.md', 57, 'ProductFormula.conservation_of_spectra'),
        ('pp', 'day1/Spectral_Inertness.md', 113, '`conservation_of_spectra` states (1 : ℚ)^s = 1')],
    P7=[('pp', REG, 87, '| d1-5 |'),
        ('pp', 'day1/Seven_Mechanism_Classes.md', 155, 'conservation_of_spectra states (1 : ℚ)^s = 1')],
    P8=[('pp', REG, 89, '| d1-7 |'), ('pp', REG, 89, '10 systems'),
        ('pp', 'day1/Silence_of_Foundations.md', 70, 'product formula and distributive law')],
    P9=[('pp', REG, 88, '| d1-6 |')],
    P10=[('pp', REG, 503, '| 1.5a-5 |'), ('pp', PATHS_SRC, 43, 'THE FIVE-DOOR STATE'), ('pp', PATHS_SRC, 425, 'holonomy concentration at σ=½'),
         ('pp', ARCH_OT2, 1278, 'DOOR-INDEX (standing pointer, filed 2026-07-19)'),
         ('pp', CATALOGOS, 442, 'The Holonomy Concentration Theorem (TRIVIUM §8.5)'),
         ('pp', TIS, 359, 'Theorem 8.5 (Holonomy Concentration)'), ('pp', TIS, 361, 'The involution s ↦ 1−s has fixed-point locus'),
         ('pp', TIS, 363, 'Corollary 8.6'), ('pp', TIS, 607, '(Theorem 8.5)'), ('pp', TIS, 711, 'Cor. 8.6'), ('pp', TIS, 801, '(Theorem 8.5)'),
         ('errata', ERR, None, 'E-2026-09-27-1')],
    P11=[('pp', REG, 509, '| 1.5a-6 |'), ('pp', OT, 19517, 'phase1.5/proofs/THE_UNCONDITIONAL_SURROUND.md'), ('pp', OT, 14452, '`W-ORD-PROSE-PINS`'),
         ('errata', ERR, None, 'E-2026-11-25-3')],
    P12=[('pp', REG, 146, '| 1.5a-7 |'), ('pp', OT, 19735, 'INDEX_ARITY_AT_THE_CRITICAL_LINE.md'), ('pp', OT, 18627, '`W-ORD-LI-INDEX`'),
         ('pp', OT, 19597, '`W-ORD-LI-INDEX`'), ('errata', ERR, None, 'E-2026-11-30-4')],
    P13=[('pp', REG, 905, '| 1.5a-8 |'), ('pp', OT, 13443, 'W-ORD-PREMISE-NONTRIVIALZEROEXISTSINSTRIP'), ('file', HELD, None, HELD_SHA16),
         ('pp', 'phase1.5/method/THE_LOAD_BEARING_MAP.md', 71, 'HELD_RESIDUE_v1_1'), ('edition', None, None, ('T4', 'T6', 'T8', 'R1'))],
    P14=[('pp', REG, 483, '| 1.5c-16 |'), ('pp', REG, 189, '| 1.5d-4 |'), ('pp', REG, 1092, '| 1.5c-18 |'), ('pp', REG, 1093, '| 1.5c-19 |'),
         ('pp', OT, 19519, 'phase1.5/spectral/GRH_CASCADE.md'), ('pp', OT, 19817, 'phase1.5/spectral/BALANCE_AND_POSITIVITY.md'),
         ('errata', ERR, None, 'E-2026-11-25-4'),
         ('pp', GRH, 147, 'concludes that all non-trivial zeros of $L(s, \\chi)$'), ('pp', GRH, 213, 'These four facts together close the cascade'),
         ('pp', GRH, 244, 'concludes GRH for every Dirichlet character'),
         ('k', ('SIDE-lv-conservation', 'v0.13.0', 'SIDELvConservation/PartialPositivity.lean'), 140, 'theorem partialPositivity_finiteRange'),
         ('k', ('SIDE-grh-transfer', 'v0.5.1', 'SIDEGRHTransfer/GRHBridge.lean'), 5, 'typed but unused (chi, chibar) parameters')],
    P15=[('pp', REG, 157, '| 1.5b-6 |')] + [('pp', OT, n, 'SIMPLICITY_OF_RIEMANN_ZEROS.md') for n in (19517, 19737, 19739, 19811, 19813)]
        + [('errata', ERR, None, 'E-2026-11-30-5')],
    P16=[('pp', REG, 218, '| 1.5g-4 |'), ('pp', RCC, 172, 'Gamma floor'), ('pp', RCC, 174, 'is an identity, not an approximation')]
        + [('pp', OT, n, 'phase1.5/rcurve/R_CURVE_CRITERION.md') for n in (19513, 19515, 19821, 19825)]
        + [('errata', ERR, None, 'E-2026-11-25-%d' % i) for i in (1, 2, 3)],
    P17=[('pp', REG, 1019, '| 1.5e-7 |'), ('pp', 'phase1.5/deep-structure/TRIVIUM_FINDINGS.md', 171, 'these are the primes ≡ ±1 mod 24')],
    P18=[('pp', REG, 230, '| 1.5h-8 |'), ('pp', REG, 264, '| p2-4 |'),
         ('k', ('SIDE-kernel', 'v1.8', 'Kernel/Cascade/SieveCeiling.lean'), 298, 'theorem e_difficulty'),
         ('k', ('SIDE-kernel', 'v1.8', 'Kernel/Cascade/InvarianceBarrier.lean'), 39, 'theorem invariance_barrier'),
         ('k', ('SIDE-kernel', 'v1.8', 'Kernel/Cascade/InvarianceBarrier.lean'), 60, 'theorem derivability_barrier'),
         ('pp', ARCH_OT2, 2307, 'W-ORD-FACE-E-INDISTINGUISHABILITY'), ('pp', ARCH_OT2, 1989, 'W-ORD-FACE-E-INDISTINGUISHABILITY'),
         ('pp', ARCH_OT2, 2325, 'W-ORD-KAPPA-DISTRIBUTIVE'), ('pp', ARCH_OT2, 1987, 'W-ORD-KAPPA-DISTRIBUTIVE'),
         ('pp', ARCH_OT2, 1988, 'W-ORD-E-DIFFICULTY-DICHOTOMY'), ('file', 'phase2/method/THE_EULER_SPECIFICATION.md', None, None)],
)
# ### text [18]'s three orders the v1.4 edition names: (name, its latest line in the archive of 24 August, its own row there -- the last line
# ### opening with its name in bold); read 2026-12-02T15:36:11Z over every tracked file at HEAD (scratch ppgrep775.py): :2307 a cross-link
# ### and :1989 its status line; :2325 another order's line naming it and :1987 its row; :1988 its row alone
ARCHIVED = (('W-ORD-FACE-E-INDISTINGUISHABILITY', 2307, 1989), ('W-ORD-KAPPA-DISTRIBUTIVE', 2325, 1987), ('W-ORD-E-DIFFICULTY-DICHOTOMY', 1988, 1988))
ARCH_NAMES = tuple(a[0] for a in ARCHIVED)
# ### items each text names that take no line here, for the closing (served by the edition, or another route's)
CLOSING = dict(
    P10=['ERRATA E-2026-09-27-1 is served by the edition (text [10] :22); no line is ordered for it.',
         'LAYER 0-bis, the session-start reading protocol the archived index of doors names (its :1278), stands in no file the papers track '
         'and in nothing this act writes; for the author`s hand.'],
    P11=['The fact item of ERRATA E-2026-11-25-3 (OPEN_TRAILS :19517) and the rows of W-ORD-PROSE-PINS (:14452) naming this paper are served '
         'by the edition (text [11] :31); no line is ordered for them.',
         'One clause of A Place to Stand`s Chapter 16 is offered a rewording to the author beside text [11] and is not changed by it.',
         'BIBLIOGRAPHY: Platt and Trudgian (2021), by the bibliography`s own route.'],
    P12=['The fact item of OPEN_TRAILS :19735 with ERRATA E-2026-11-30-4 and W-ORD-LI-INDEX (:18627, :19597) are served by the edition '
         '(text [12] :17); no line is ordered for them.', 'BIBLIOGRAPHY: Rodgers and Tao, by the bibliography`s own route.'],
    P14=['The fact items of OPEN_TRAILS :19519 (ERRATA E-2026-11-25-4) and :19817 are served by the edition (text [14] :17).',
         '(T)(3): the terminal table`s rows for partialPositivity_finiteRange, certifiedPartialInhabitant and residue_irreducible take the '
         'grade by the table`s own route, read before any write (data/b775_misses.txt (6)); not this tool`s.'],
    P15=['The fact items of OPEN_TRAILS :19517, :19737, :19739, :19811 and :19813 are served by the edition (text [15] :17).',
         'BIBLIOGRAPHY: Mazur and Wiles, Stark, Connes, Consani and Moscovici, Garunkstis (2019), by the bibliography`s own route.'],
    P16=['The fact items of OPEN_TRAILS :19513, :19515, :19821 and :19825 are served by the edition (text [16] :23).',
         'BIBLIOGRAPHY: Lagarias (1999), by the bibliography`s own route.'],
    P17=['SIDE-fano-darkness has no tag: by the author`s word on data/b775_put_1.json (no tag, the commit cited), the rows cite the commit '
         '0f6ce5b ((T)(5)), and the act writes nothing to SIDE-fano-darkness.'],
    P18=['(T)(7): the three orders the v1.4 edition names have their latest lines printed here for the author, each with its own row beside '
         'it where that is another line (the archive :2307 and :1989; :2325 and :1987; :1988), and the author gives each a condition '
         'or retires it.'],
)
# ### PART 2'S [T] LINES (data/b775_clauses.txt, its lines; each read, its first and last words checked, each once)
T8_ORDER = ((191, 203), 'W-ORD-CORRELATION-STUDY-DATA ENTERED', 'Nothing of the study enters the deposit.')
T9_NOTE = ((206, 211), 'REGISTRY: row 1.5f-4 takes a dated note and no new file: ', 'The file stays unedited.')
T9_ERRATUM = (213, 227)
T9_ORDER = ((228, 234), 'W-ORD-SILENCE-ACROSS-FIELDS ENTERED', 'deposit of Phases 1.1 to 1.5.')
T1_REG = ((85, 90), 'REGISTRY. Row 1.5c-16 takes the new file', 'No file of the four is removed.')
T1_TITLE = "Balance and Positivity: What the Euler Product's Symmetry Gives and What the Explicit Formula Asks"
T2_ERRATUM = (93, 106)
T3_ORDER = ((108, 115), 'W-ORD-FINITE-RANGE-PREMISE ENTERED', 'take the grade at this act.')
T4_FACTS = ((117, 120), 'FACT ITEMS, one line each: ', 'for The {2,3} Substrate and the Trivium.')
T5_REG = ((122, 128), "REGISTRY's row 1.5e-7 is re-pointed", 'both earlier files stay unedited.')
T5_FACT = ((122, 128), 'the primes that split in all seven fields', 'not to plus or minus 1.')
T6_ORDER = ((130, 143), 'W-ORD-PAIR-TWO-THREE-REACH ENTERED', 'enters the deposit of Phases 1.1 to 1.5.')
T6_PIECE = ((145, 152), 'A FURTHER PIECE OF W-ORD-PAIR-TWO-THREE-REACH', 'Same trigger as the order.')
T7_REG = ((154, 158), "REGISTRY's row 1.5h-8 takes the new file", 'see the ERRATA entry of this clause.')
T7_SUBTITLE = 'Six Tools on Which xi and an Epstein Zeta Function Agree'
T7_ERRATUM = (160, 175)
T7_FACTS = ((176, 181), 'FACT ITEMS, one line each: ', 'a condition or retires it.')
T7_EULER = ((182, 187), 'the finite product over the primes up to a bound', 'what it lacks is a functional equation.')
# ### the papers' untracked files standing before this act's editions, each by its path and the opening of its sha256 (scratch
# ### ppstatus775.py, 2026-12-02T14:47:24Z); any other entry of the working tree but the edition's new file holds the write
STANDING_UNTRACKED = {'.githooks/pre-push.b304-backup': 'bf112af62a679bef', 'internal/BLOB_SENSITIVITY_2026-08-29.md': '8078d26feabf637d'}


def rel(p):
    return os.path.join(RELAY, *p.split('/'))


def standing_sha(p):
    f = os.path.join(PP, *p.split('/'))
    return E.sha(open(f, 'rb').read())[:16] if os.path.isfile(f) else None


def relay_committed(p):
    b = open(rel(p), 'rb').read()
    return E.git(RELAY, 'show', 'HEAD:' + p, raw=True) == b, b


# ================================================================================ PART 2, THE QUESTIONS AND THE DELIVERED ERRATUM
def clauses():
    ok, b = relay_committed(CLAUSES)
    if not ok or E.sha(b)[:16] != CLAUSES_SHA16 or b'\r' in b:
        E.die('%s NOT ITS BANKED BYTES (committed %s, sha256 %s)' % (CLAUSES, ok, E.sha(b)[:16]))
    return b.decode('utf-8').split(NL)


def joined(CL, a, b):
    return ' '.join(l.strip() for l in CL[a - 1:b] if l.strip())


def t_line(CL, spec):
    (a, b), start, end = spec
    j = joined(CL, a, b)
    i = j.find(start)
    if i < 0 or not j.endswith(end) or j.count(start) != 1:
        E.die('PART 2 :%d-:%d DOES NOT READ "%s" ... "%s"' % (a, b, start, end))
    return j[i:]


def t_span(CL, spec):
    """the words from <start> to <end> within part 2's lines a to b joined across their wraps, each of the two standing there once."""
    (a, b), start, end = spec
    j = joined(CL, a, b)
    i = j.find(start)
    k = j.find(end, i + 1) if i >= 0 else -1
    if i < 0 or k < 0 or j.count(start) != 1 or j.count(end) != 1:
        E.die('PART 2 :%d-:%d DOES NOT READ "%s" ... "%s", EACH ONCE' % (a, b, start, end))
    return j[i:k + len(end)]


def t_items(CL, spec):
    """'FACT ITEMS, one line each: a; b; c.' -> ['a.', 'b.', 'c.']"""
    s = t_span(CL, spec)[len(spec[1]):]
    out = [x.strip() for x in s.split('; ')]
    return [x if x.endswith('.') else x + '.' for x in out if x]


def t_note(CL, spec):
    (a, b), start, end = spec
    j = joined(CL, a, b)
    if not j.startswith(start) or not j.endswith(end):
        E.die('PART 2 :%d-:%d DOES NOT OPEN "%s"' % (a, b, start))
    return j[len(start):]


def t_fields(CL, a, b):
    """the labelled lines of an erratum in part 2: [(label, words joined across the wraps)], each label once and in LABELS' order."""
    out = []
    for l in CL[a - 1:b]:
        m = re.match(r'^  (%s): (.*)$' % '|'.join(re.escape(x) for x in LABELS), l)
        if m:
            out.append([m.group(1), m.group(2).strip()])
        elif l.startswith('    ') and out:
            out[-1][1] += ' ' + l.strip()
        elif l.strip():
            E.die('PART 2 :%d-:%d: A LINE OF NO LABEL AND NO WRAP (%s)' % (a, b, l[:40]))
    if [x for x, _w in out] != list(LABELS):
        E.die('PART 2 :%d-:%d: THE LABELS READ %s' % (a, b, [x for x, _w in out]))
    return [(x, w) for x, w in out]


def t_raw(CL, a, b):
    return [l[2:] if l.startswith('  ') else l for l in CL[a - 1:b]]


def put_questions(path):
    ok, b = relay_committed(path)
    if not ok:
        E.die('%s NOT COMMITTED AT THE RELAY`S HEAD' % path)
    return json.loads(b.decode('utf-8'))['questions']


def put_option(path, header, label_start, qstart, qend):
    """the words a question's first option gives whole, between its quotation marks: from <qstart> to <qend>, each once."""
    qq = [x for x in put_questions(path) if x.get('header') == header]
    if len(qq) != 1 or not qq[0]['options'][0]['label'].startswith(label_start):
        E.die('%s: THE QUESTION "%s" OR ITS FIRST OPTION NOT READ' % (path, header))
    d = qq[0]['options'][0]['description']
    i = d.find("'" + qstart)
    k = d.find(qend + "'", i + 1) if i >= 0 else -1
    if i < 0 or k < 0 or d.count("'" + qstart) != 1:
        E.die('%s: THE WORDS OF "%s" NOT FOUND BETWEEN THEIR QUOTATION MARKS' % (path, header))
    return d[i + 1:k + len(qend)]


def put7_widths():
    """the first option of the seventh question's second question, parsed by its labels into the erratum's fields and the dated line."""
    qq = [x for x in put_questions(PUT7) if x.get('header') == 'Widths entry']
    if len(qq) != 1 or not qq[0]['options'][0]['label'].startswith('These words'):
        E.die('%s: THE WIDTHS QUESTION OR ITS FIRST OPTION NOT READ' % PUT7)
    return parse_widths(qq[0]['options'][0]['description'])


def parse_widths(desc):
    labs = list(LABELS) + ['The dated line beneath :493']
    pos, at = [], 0
    for lab in labs:
        i = desc.find(lab + ": '", at)
        if i < 0:
            E.die('THE WIDTHS OPTION: THE LABEL "%s" NOT FOUND IN ITS PLACE' % lab)
        pos.append((lab, i))
        at = i + len(lab)
    out = []
    for n, (lab, i) in enumerate(pos):
        v = desc[i + len(lab) + 3:(pos[n + 1][1] if n + 1 < len(pos) else len(desc))].rstrip()
        v = v[:-2] if v.endswith("'.") else (v[:-1] if v.endswith("'") else v)
        out.append((lab, v))
    return out


def word_7b(text=None):
    """the author's word on 7b: (the option's sentence, the sentence that replaces it), each read whole between the word's own quotation
    marks in the preseal bank, the word's line found once in its form."""
    t = text if text is not None else io.open(rel(PRESEAL), encoding='utf-8').read()
    L = [x for x in t.split(NL) if x.startswith(W7B_OPEN)]
    if len(L) != 1 or L[0].count(W7B_MID) != 1 or L[0].count(W7B_END) != 1:
        E.die('%s: THE WORD ON 7b NOT READ ONCE IN ITS FORM' % PRESEAL)
    old, rest = L[0][len(W7B_OPEN):].split(W7B_MID)
    return old, rest[:rest.index(W7B_END)]


def change_widths(W, old, new):
    """the widths option with the sentence of the word on 7b replaced in What the lines say alone, every other word standing."""
    lab = 'What the lines say'
    d = dict(W)
    if not old or not new or sum(v.count(old) for _l, v in W) != 1 or d.get(lab, '').count(old) != 1 or any(new in v for _l, v in W):
        E.die('THE WIDTHS OPTION: THE SENTENCE OF THE WORD ON 7b NOT ONCE IN ITS FIELD, OR ITS REPLACEMENT ALREADY STANDING')
    return [(l, v.replace(old, new) if l == lab else v) for l, v in W]


def find_e85(indir):
    """the delivered erratum and fact item for Theorem 8.5, found by its size and the opening of its sha256 within two folders of <indir>."""
    base = os.path.abspath(indir)
    for root, dirs, files in os.walk(base):
        if root[len(base):].count(os.sep) >= 2:
            dirs[:] = []
        for f in sorted(files):
            p = os.path.join(root, f)
            try:
                if os.path.getsize(p) != E85_SIZE:
                    continue
                b = open(p, 'rb').read()
            except OSError:
                continue
            if E.sha(b)[:16] == E85_SHA16:
                return b.decode('utf-8')
    return None


def parse_e85(text):
    """([E] block lines, [F] line): the ERRATA block between its two markers, blank lines at its ends dropped, and the one fact item line."""
    L = text.replace('\r', '').split(NL)
    ie = [i for i, l in enumerate(L) if l.startswith('---- [E]')]
    jf = [i for i, l in enumerate(L) if l.startswith('---- [F]')]
    if len(ie) != 1 or len(jf) != 1 or not ie[0] < jf[0]:
        E.die('THE ERRATUM FOR THEOREM 8.5: ITS [E] AND [F] MARKERS NOT READ ONCE EACH, [E] FIRST')
    eb = L[ie[0] + 1:jf[0]]
    while eb and not eb[0].strip():
        eb = eb[1:]
    while eb and not eb[-1].strip():
        eb = eb[:-1]
    fl = [l for l in L[jf[0] + 1:] if l.strip()]
    if not eb or not eb[0].startswith('## E-<date>-<n> -- ') or len(fl) != 1 or not fl[0].startswith('FACT ITEM, '):
        E.die('THE ERRATUM FOR THEOREM 8.5: ITS HEADING OR ITS ONE FACT ITEM NOT READ')
    return eb, fl[0]


def fill(s, date, n):
    return s.replace('<date>', date).replace('<n>', str(n)).replace('<act>', ACT).replace('<ruling>', '`(R385)`(6)')


def kernels_of(key):
    ok, b = relay_committed(RJSON)
    if not ok:
        E.die('%s NOT COMMITTED AT THE RELAY`S HEAD' % RJSON)
    out = set()
    for r in json.loads(b.decode('utf-8'))['rows']:
        if r.get('key') == key:
            out.update(tuple(k) for k in r.get('kernels', []))
    return sorted(out)


# ================================================================================ THE PIECES
def errata_number(base_e, date):
    ns = [int(m.group(1)) for m in re.finditer(r'(?m)^## E-%s-(\d+)\b' % re.escape(date), base_e)]
    return (max(ns) if ns else 0) + 1


def erratum_errata_form(fields, date, n):
    d = dict(fields)
    L = ['## E-%s-%d -- %s' % (date, n, d['Heading'])]
    for lab in LABELS[1:]:
        L += ['', '**%s.** %s' % (lab, d[lab])]
    return NL.join(L)


def erratum_as_written(raw, date, n):
    return NL.join(['## E-%s-%d' % (date, n), ''] + raw)


def erratum_by(CL, rng, ans, date, n):
    return erratum_errata_form(t_fields(CL, *rng), date, n) if ans.get('errata_form') == 'errata' else erratum_as_written(t_raw(CL, *rng), date, n)


def widths_erratum(W, date, n):
    d = dict(W)
    head = d['Heading'].replace('<date>', date).replace('<n>', str(n))
    if not head.startswith('## E-%s-%d -- ' % (date, n)):
        E.die('THE WIDTHS HEADING DOES NOT OPEN WITH ITS NUMBER')
    L = [head]
    for lab in LABELS[1:]:
        L += ['', '**%s.** %s' % (lab, d[lab].replace('<date>', date).replace('<n>', str(n)))]
    dated = d['The dated line beneath :493'].replace('<date>', date).replace('<n>', str(n))
    return NL.join(L), dated


def fact_line(target, where, words):
    return 'A FACT ITEM%s, entered at b775 under `(R385)`(6), %s: %s' % ((' FOR ' + target) if target else '', where, words)


def reg_cells(line):
    c = [x.strip() for x in line.split('|')]
    return c[1:-1] if len(c) >= 3 else []


def row_at(reg, ln, pid, anchor):
    L = reg.split(NL)
    c = reg_cells(L[ln - 1]) if 1 <= ln <= len(L) else []
    if len(c) < 4 or c[0] != pid or c[2] != anchor:
        E.die('REGISTRY :%d IS NOT ROW %s WITH ITS FILE CELL %s' % (ln, pid, anchor))
    return c


def version_line(text, version):
    rx = re.compile(r'(?<![\w.])%s(?![\w]|\.\d)' % re.escape(version))
    for i, l in enumerate(text.split(NL), 1):
        if rx.search(l):
            return i
    return None


def title_of(text):
    for l in text.split(NL):
        if l.startswith('# '):
            return l[2:].strip()
    return None


def subtitle_of(text):
    L = text.split(NL)
    for i, l in enumerate(L):
        if l.startswith('# '):
            for m in L[i + 1:i + 4]:
                if m.startswith('## '):
                    return m[3:].strip()
            return None
    return None


def section4(text):
    for l in text.split(NL):
        if re.match(r'^#{2,3}\s+4(\.|\s)', l):
            return l.lstrip('#').strip()
    return None


def words_of(text):
    return len(text.split())


def reg_block(key, date, parts, notes, ed):
    """parts: [(ID, line, cells)] the rows updated; notes: [(ID, words)] beneath; ed: dict(source, new_path, version, title, vline).
    The table's first cell is the row's line, never its ID ((R355)(2)(i), defect (p))."""
    named = [p[0] for p in parts]
    ids = ', '.join(named + [n[0] for n in notes if n[0] not in named])
    tag = '<!-- b775 (R385)(4)(e) ROW UPDATE, %s, TEXT [%s] -->' % (date, key[1:])
    what = []
    if parts:
        what.append('the edition written beside its file')
    if notes:
        what.append('the text\'s and part 2\'s words on its rows' if key != 'P3' else '(T)(9)\'s dated note')
    six = ' and (6)' if key in ('P3', 'P14', 'P17', 'P18') else ''
    L = [tag, '', '## Row update — %s (%s; b775, under the author\'s ruling `(R385)`(4)(e)%s: %s; fold into %s table at next hand edit)' % (
        date, ids, six, ' and '.join(what), 'their' if len(set(named + [n[0] for n in notes])) > 1 else 'its'),
        '', 'Appended; **no row above is edited.** The edition is a new file beside its source; neither the source nor the file the row\'s '
        'File cell names is edited; the new cells are read from the edition\'s own head. Bank: relay `data/b775_lines.json`.' if parts else
        'Appended; **no row above is edited.** Bank: relay `data/b775_lines.json`.']
    if parts:
        L += ['', '| row | ID | File and Version cells as they stand | the source the edition is written from | the edition: version and file '
                  '| the edition\'s title | the edition\'s version line |',
              '|:--|:--|:--|:--|:--|:--|:--|']
        for pid, ln, c in parts:
            L.append('| `REGISTRY.md:%d` | %s | %s, %s | `%s` | %s (`%s`) | %s | `%s:%d` |' % (
                ln, pid, c[2], c[3], ed['source'], ed['version'], ed['new_path'], ed['title'].replace('|', '\\|'), ed['new_path'], ed['vline']))
    for _nid, words in notes:
        L += ['', words]
    L += ['', tag, '', '*Appended by b775. No row above is edited. Nothing deposits.*']
    return NL.join(L)


def ot_head(key, date, n_ot, items):
    """items: [(what, where it is read from)]"""
    return ('**Dated head, %s, b775, `(R385)`(4)(e) and (6), with the edition of text [%s]: its lines for OPEN_TRAILS**, appended at the end '
            'of the file (its last line :%d), so that no line before them moves: %s.' % (
                date, key[1:], n_ot, '; '.join('%s (%s)' % (w, s) for w, s in items)))


def insert_beneath(text, ln, dated):
    L = text.split(NL)
    return NL.join(L[:ln] + ['', dated] + L[ln:])


def doors_line(date, ed, sec4):
    return ('Dated line, %s, b775 under `(R385)`(4)(g), with the edition of Paths to the Critical Line: the five-door table that %s :43-:51 '
            'keeps at a fixed address (its block "THE FIVE-DOOR STATE", section I-bis) is section 4 of the edition, `%s` (%s), headed '
            '"%s" (text [10] :22); the source is not edited. This line is the new address: the index of doors (%s :1278) points to the '
            'earlier place and is not edited, and the session-start list it names (LAYER 0-bis) stands in no file the papers track.' % (
                date, PATHS_SRC, ed['new_path'], ed['version'], sec4, ARCH_OT2))


def doors_beneath(date, ed, sec4):
    return ('Dated line, %s, b775 under `(R385)`(4)(g): the five-door state this pointer names stands as section 4 of `%s` (%s), headed "%s", '
            'the edition of Paths to the Critical Line; the source is not edited.' % (date, ed['new_path'], ed['version'], sec4))


def held_line(date, ed):
    """the author's word on data/b775_put_8.json, 8.2: the file neither moved nor edited; one dated line at OPEN_TRAILS' end."""
    return ('Dated line, %s, b775 under `(R385)`(4)(e), with the edition of The Residue of the Riemann Hypothesis (`%s`), on the author\'s '
            'word of %s (8.2): %s (sha256 opening %s) is neither moved nor edited at this act. Its five changes stand in the source, and its '
            'move to the archive waits for an act whose tool has a route for a move, committed and tested before it runs.' % (
                date, ed['new_path'], date, HELD, HELD_SHA16))


# ================================================================================ THE READ
def read_named(src, rows, texts, base, ed):
    out = []
    for where, path, ln, anchor in rows:
        if where == 'relay':
            L = open(rel(path), encoding='utf-8').read().split(NL)
            ok = relay_committed(path)[0]
            a, b = ln if isinstance(ln, tuple) else (ln, ln)
            t = ' '.join(L[a - 1:b]) if 1 <= a <= b <= len(L) else None
            v = ('AGREES', 'exactly, the bank committed') if (t is not None and anchor in t and ok) else (
                ('NOT AS NAMED', 'the anchor not in the line or the bank not committed') if t is not None else ('NOT FOUND', 'the line beyond the bank'))
            out.append(dict(where=where, path='relay ' + path, line=list(ln) if isinstance(ln, tuple) else ln, anchor=anchor, verdict=v[0],
                            how=v[1], line_text=None if v[0] == 'AGREES' else t))
        elif where == 'keys':
            b = texts.get(path)
            if b is None:
                out.append(dict(where=where, path='the delivered text ' + path, line=None, anchor=' '.join(anchor), verdict='NOT FOUND',
                                how='the text not found by its size and digest', line_text=None))
                continue
            K_ = E5.keys_of(E5.parse(b))[0]
            have = set(k['id'] for k in K_)
            miss = [a for a in anchor if a not in have]
            out.append(dict(where=where, path='the delivered text ' + path + '`s keys', line=None, anchor=' '.join(anchor),
                            verdict='AGREES' if not miss else 'NOT AS NAMED', how='each key read by the composer`s parse' if not miss else
                            'keys not read: %s' % ', '.join(miss), line_text=None))
        elif where == 'errata':
            n = len(re.findall(r'(?m)^## %s(?:\s|$)' % re.escape(anchor), base[ERR]))
            out.append(dict(where=where, path=ERR, line=None, anchor=anchor, verdict='AGREES' if n == 1 else ('NOT FOUND' if n == 0 else 'NOT AS NAMED'),
                            how='its heading once in ERRATA at HEAD' if n == 1 else 'its heading %d times' % n, line_text=None))
        elif where == 'file':
            b = E.git(PP, 'show', 'HEAD:' + path, raw=True)
            ok = bool(b) and (anchor is None or E.sha(b)[:16] == anchor)
            out.append(dict(where=where, path=path, line=None, anchor=anchor or 'present', verdict='AGREES' if ok else ('NOT FOUND' if not b else 'NOT AS NAMED'),
                            how=('at HEAD, %d bytes, sha256 %s' % (len(b), E.sha(b)[:16])) if b else 'not at HEAD', line_text=None))
        elif where == 'edition':
            t = (ed or {}).get('text') or ''
            miss = [lab for lab in anchor if not re.search(r'(?m)^\|\s*%s\s*\|' % re.escape(lab), t)]
            out.append(dict(where=where, path='the edition`s tables', line=None, anchor=' '.join(anchor),
                            verdict='AGREES' if t and not miss else ('NOT FOUND' if not t else 'NOT AS NAMED'),
                            how='each label a row of a table in the edition' if t and not miss else ('no edition read' if not t else
                                                                                                     'labels not read: %s' % ', '.join(miss)), line_text=None))
        else:
            v, how, t = E.read_row(src, 'pp' if where == 'pp' else 'k', path, ln, anchor, 's')
            p = path if where == 'pp' else '%s@%s:%s' % path
            out.append(dict(where=where, path=p, line=ln if not isinstance(ln, tuple) else list(ln), anchor=anchor, verdict=v, how=how, line_text=t))
    return out


# ================================================================================ THE COMPOSITION OF ONE KEY
def compose_key(key, ans, date, base, CL, X, ed):
    """the pieces for one key: dict(reg, err, ot, dated, orders, skipped, closing, checks); base: {path: text at HEAD}."""
    pieces = dict(reg=None, err=[], ot=None, dated=[], orders=[], skipped=[], closing=list(CLOSING.get(key, [])), checks=[])
    parts, notes = [], []
    text = (ed or {}).get('text') or ''
    for pid, ln, anchor, gate, words in ROWS.get(key, []):
        if gate and ans.get(gate) != 'appended':
            pieces['skipped'].append('%s: row %s not written, by the answer %s=%s' % (key, pid, gate, ans.get(gate)))
            continue
        parts.append((pid, ln, row_at(base[REG], ln, pid, anchor)))
        if words:
            notes.append((pid, words))
    for pid, ln, anchor in NOTE_ROWS.get(key, []):
        row_at(base[REG], ln, pid, anchor)
    n = errata_number(base[ERR], date)
    ot_lines, ot_items = [], []
    if key == 'P2' and ans.get('widths') in ('words', 'changed'):
        ent, dated = widths_erratum(X['W7'], date, n)
        if ans.get('widths') == 'changed':
            o7, n7 = X['W7B']
            pieces['checks'].append(('the widths erratum`s What the lines say with the sentence of the author`s word on 7b in place of the '
                                     'option`s, every other word as the option gives it', o7 not in ent and ent.count(n7) == 1))
        pieces['err'].append(('E-%s-%d' % (date, n), 'text [2]`s widths erratum', ent))
        pieces['dated'].append((FINDS, 493, dated))
        n += 1
    elif key == 'P2':
        pieces['skipped'].append('P2: the widths erratum and its dated line held, by the answer widths=%s' % ans.get('widths'))
    if key == 'P3':
        notes.append((T9_NOTE_ROW[0], '**%s, a dated note** (`REGISTRY.md:%d`, its File cell %s), by `(R385)`(6), part 2\'s (T)(9) as written: '
                                      '%s' % (T9_NOTE_ROW[0], T9_NOTE_ROW[1], T9_NOTE_ROW[2], t_note(CL, T9_NOTE))))
        pieces['err'].append(('E-%s-%d' % (date, n), '(T)(9)`s erratum', erratum_by(CL, T9_ERRATUM, ans, date, n)))
        n += 1
        ot_lines += [t_line(CL, T8_ORDER), t_line(CL, T9_ORDER)]
        ot_items += [('(T)(8)\'s order on the correlation study\'s data', 'relay data/b775_clauses.txt :191-:203'),
                     ('(T)(9)\'s open trail for Phase 2', 'relay data/b775_clauses.txt :228-:234')]
        pieces['orders'] = ['W-ORD-CORRELATION-STUDY-DATA', 'W-ORD-SILENCE-ACROSS-FIELDS']
    if key == 'P10':
        eE, eF = X['e85']
        pieces['err'].append(('E-%s-%d' % (date, n), 'the delivered erratum for Theorem 8.5 of The Trivium Identity Subspace',
                              NL.join(fill(l, date, n) for l in eE)))
        ot_lines.append(fill(eF, date, n))
        ot_items.append(('the fact item for Theorem 8.5 of The Trivium Identity Subspace', 'the delivered text, its [F], as written'))
        if ans.get('catalogos') == 'words':
            pieces['dated'].append((CATALOGOS, 442, fill(X['catalogos'], date, n)))
        else:
            pieces['skipped'].append('P10: the dated line beneath %s :442 held, by the answer catalogos=%s' % (CATALOGOS, ans.get('catalogos')))
            pieces['closing'].append('The dated line beneath internal/CATALOGOS.md :442 is owed (the answer catalogos=held).')
        n += 1
        sec4 = section4(text)
        if ans.get('doors') in ('end', 'beneath'):
            ot_lines.append(doors_line(date, ed, sec4))
            ot_items.append(('the line of (4)(g), the five-door table\'s new place', 'data/b775_put_8.json question 1, the answer %s' % ans['doors']))
            if ans['doors'] == 'beneath':
                pieces['dated'].append((ARCH_OT2, 1278, doors_beneath(date, ed, sec4)))
            pieces['checks'].append(('section 4 of the edition, which the line of (4)(g) names: "%s"' % (sec4 or 'NOT FOUND'), bool(sec4)))
        else:
            pieces['skipped'].append('P10: the line of (4)(g) held, by the answer doors=held')
            pieces['closing'].append('(4)(g): neither pointer takes a line at this act (the answer doors=held); both are named here.')
    if key in ('P11', 'P13'):
        pid, ln = ('1.5a-6', 509) if key == 'P11' else ('1.5a-8', 905)
        c = row_at(base[REG], ln, pid, ROWS[key][0][2])
        w = words_of(text)
        s = '**%s, its word count%s** (text [%s] :%d): the edition\'s words, {:,} by a whitespace split of its file (this tool); the row\'s Words cell reads %s.'.format(w) % (
            pid, ' and its kernel cell' if key == 'P11' else '', key[1:], 31 if key == 'P11' else 29, c[6] if len(c) > 6 else '-')
        if key == 'P11':
            s += (' Its kernel cell at the three tags, the kernels the edition\'s Correspondence cites by the act\'s row tool (relay '
                  '`data/b775_rows.json`): %s.' % '; '.join('%s %s = `%s`' % (k, r, h[:7]) for k, r, h in X['kernels']))
        notes.append((pid, s))
        pieces['checks'].append(('the edition`s words counted: %d' % w, w > 0))
    if key == 'P13':
        ot_lines.append(held_line(date, ed))
        ot_items.append(('the line on the held residue file, which stays where it is', 'text [13] :29 and the author\'s word on '
                                                                                         'data/b775_put_8.json question 2'))
        if ans.get('premise') == 'line':
            ot_lines.append(X['premise'].replace('<date>', date).replace('<its file>', ed['new_path']))
            ot_items.append(('the line on W-ORD-PREMISE-NONTRIVIALZEROEXISTSINSTRIP', 'text [13] :29 and data/b775_put_8.json question 4, the answer line'))
        else:
            pieces['skipped'].append('P13: the line on W-ORD-PREMISE-NONTRIVIALZEROEXISTSINSTRIP not written, by the answer premise=none')
            pieces['closing'].append('W-ORD-PREMISE-NONTRIVIALZEROEXISTSINSTRIP: the edition rests its rows T4, T6, T8 and R1 on the premise '
                                     '(text [13] :29); no line, by the answer premise=none.')
    if key == 'P14':
        notes.append(('1.5c-16', '**Part 2\'s (T)(1), as written** (relay `data/b775_clauses.txt` :85-:90; rows 1.5d-4 `REGISTRY.md:189`, 1.5c-18 '
                                 '`REGISTRY.md:1092` and 1.5c-19 `REGISTRY.md:1093`, each read by its ID and File cell): ' + t_span(CL, T1_REG)))
        pieces['err'].append(('E-%s-%d' % (date, n), '(T)(2)`s erratum', erratum_by(CL, T2_ERRATUM, ans, date, n)))
        n += 1
        ot_lines.append(t_span(CL, T3_ORDER))
        ot_lines += [fact_line(None, 'part 2\'s (T)(4) as written', w) for w in t_items(CL, T4_FACTS)]
        ot_items += [('(T)(3)\'s order on the finite-range premise', 'relay data/b775_clauses.txt :108-:115'),
                     ('(T)(4)\'s fact items, one line each', 'relay data/b775_clauses.txt :117-:120')]
        pieces['orders'] = ['W-ORD-FINITE-RANGE-PREMISE']
        pieces['checks'].append(('the edition`s title is (T)(1)`s: "%s"' % (title_of(text) or 'NOT READ'), title_of(text) == T1_TITLE))
    if key == 'P16':
        c = parts[0][2]
        notes.append(('1.5g-4', '**1.5g-4, its title** (text [16] :9): the edition\'s title, %s, with the earlier one beside it: %s (the row\'s '
                                'Title cell as it stands at `REGISTRY.md:218`).' % (ed['title'], c[1])))
        if ans.get('display172') == 'words':
            ot_lines.append(X['display172'])
            ot_items.append(('the fact item for the display at the source\'s :172', 'text [16] :15, :23 and data/b775_put_8.json question 3, the answer words'))
        else:
            pieces['skipped'].append('P16: the fact item for the display at :172 not written, by the answer display172=navigator')
            pieces['closing'].append('The fact item for the display at phase1.5/rcurve/R_CURVE_CRITERION.md :172 waits for the navigator`s words.')
    if key == 'P17':
        notes.append(('1.5e-7', '**Part 2\'s (T)(5), its REGISTRY sentences as written** (relay `data/b775_clauses.txt` :122-:126): ' + t_span(CL, T5_REG)))
        ot_lines.append(fact_line('phase1.5/deep-structure/TRIVIUM_FINDINGS.md :171', 'part 2\'s (T)(5) as written', t_span(CL, T5_FACT)))
        ot_lines += [t_span(CL, T6_ORDER), t_span(CL, T6_PIECE)]
        ot_items += [('(T)(5)\'s fact item', 'relay data/b775_clauses.txt :127-:128'),
                     ('(T)(6)\'s open trail for Phase 2 and its further piece', 'relay data/b775_clauses.txt :130-:152')]
        pieces['orders'] = ['W-ORD-PAIR-TWO-THREE-REACH']
    if key == 'P18':
        notes.append(('1.5h-8', '**Part 2\'s (T)(7), its REGISTRY sentences as written** (relay `data/b775_clauses.txt` :154-:158; row p2-4 '
                                '`REGISTRY.md:264`, read by its ID and File cell): %s The act\'s number for that erratum: ERRATA E-%s-%d.' % (
                                    t_span(CL, T7_REG), date, n)))
        pieces['err'].append(('E-%s-%d' % (date, n), '(T)(7)`s erratum', erratum_by(CL, T7_ERRATUM, ans, date, n)))
        n += 1
        f7 = t_items(CL, T7_FACTS)
        three = sorted(ARCH_NAMES)
        pieces['checks'].append(('(T)(7)`s second fact item names the three orders of the archive of 24 August, its first none',
                                 len(f7) == 2 and all(nm in f7[1] and nm not in f7[0] for nm in three)))
        if ans.get('archived') == 'as_written':
            ot_lines += [fact_line(None, 'part 2\'s (T)(7) as written', w) for w in f7]
            pieces['orders'] = three
            what7 = ('(T)(7)\'s two fact items, one line each, the second entering by the roster\'s rule the three orders it names, and the fact '
                     'item of the edition\'s section 5')
        else:
            ot_lines.append(fact_line(None, 'part 2\'s (T)(7) as written', f7[0]))
            pieces['skipped'].append('P18: (T)(7)`s second fact item, naming the three orders, not written, by the answer archived=held')
            pieces['closing'].append('(T)(7)`s second fact item is owed: the author`s word gives each of the three orders a condition or retires '
                                     'it, their latest lines printed here (the answer archived=held).')
            what7 = '(T)(7)\'s first fact item and the fact item of the edition\'s section 5'
        ot_lines.append(fact_line('THE NEXT EDITION OF phase2/method/THE_EULER_SPECIFICATION.md', 'part 2\'s (T)(7), the edition\'s section 5, as written',
                                  t_span(CL, T7_EULER)))
        ot_items.append((what7, 'relay data/b775_clauses.txt :176-:187 and data/b775_put_10.json'))
        sub = subtitle_of(text)
        pieces['checks'].append(('the edition`s subtitle is (T)(7)`s, xi read for ξ: "%s"' % (sub or 'NOT READ'),
                                 bool(sub) and sub.replace('ξ', 'xi') == T7_SUBTITLE))
    if ot_lines:
        pieces['ot'] = [ot_head(key, date, len(base[OT].split(NL)) - 1, ot_items)] + ot_lines
    if parts or notes:
        pieces['reg'] = reg_block(key, date, parts, notes, ed)
    return pieces


def apply_pieces(pieces, base):
    new = {}
    if pieces['reg']:
        new[REG] = base[REG] + NL + pieces['reg'] + NL
    if pieces['err']:
        new[ERR] = base[ERR] + NL + (NL + NL).join(e for _n, _w, e in pieces['err']) + NL
    if pieces['ot']:
        new[OT] = base[OT] + NL + (NL + NL).join(pieces['ot']) + NL
    for path, ln, dated in pieces['dated']:
        new[path] = insert_beneath(new.get(path, base[path]), ln, dated)
    return new


def composed_text(pieces):
    t = []
    if pieces['reg']:
        t.append(pieces['reg'])
    t += [e for _n, _w, e in pieces['err']]
    t += pieces['ot'] or []
    t += [d for _p, _l, d in pieces['dated']]
    return NL.join(t)


# ================================================================================ THE ROUTE
def ids():
    import b775_address_scan as SC
    import project_set as PS
    return [x for x in (SC.author_name(), SC.author_orcid(), SC.previous_address(), SC.previous_username(), PS.owner()) if x]


def load_answers(path, relay_only, key):
    p = os.path.abspath(path)
    if relay_only and os.path.normcase(p) != os.path.normcase(os.path.abspath(rel(ANSWERS))):
        E.die('THE WRITE ROUTE TAKES ITS ANSWERS FROM %s ALONE' % ANSWERS)
    if relay_only and not relay_committed(ANSWERS)[0]:
        E.die('%s NOT COMMITTED AT THE RELAY`S HEAD' % ANSWERS)
    a = json.load(io.open(p, encoding='utf-8'))
    raw = dict(a.get('answers', a))
    vals = {}
    for k, opts in OPTIONS.items():
        if k not in raw:
            continue
        v = raw[k]
        v = v.get('value') if isinstance(v, dict) else v
        if v not in opts:
            E.die('THE ANSWER %s READS %r, NOT ONE OF %s' % (k, v, opts))
        vals[k] = v
    for k in ('versions',) + NEEDS.get(key, ()):
        if k not in vals:
            E.die('TEXT %s: THE ANSWER %s NOT GIVEN' % (key, k))
    return vals


def sources_of(texts):
    out = set()
    for b in texts.values():
        s = E5.parse(b)['source']
        if s:
            out.add(s['path'])
    return out


def edition_info(key, ans, texts, mode, edition_file):
    want = E5.wanted()
    src = (E5.parse(texts[key])['source'] or {}).get('path') if key in texts else None
    version = VERSIONS[ans['versions']][key]
    if mode == 'write':
        J = json.load(io.open(rel(EJSON), encoding='utf-8')) if os.path.isfile(rel(EJSON)) else dict(rows={})
        r = J['rows'].get(key)
        if not r or r.get('verdict') != 'WRITTEN':
            E.die('TEXT %s: ITS EDITION NOT WRITTEN BY data/b775_editions.json (%s)' % (key, (r or {}).get('verdict')))
        p = os.path.join(PP, *r['new_path'].split('/'))
        b = open(p, 'rb').read()
        if E.sha(b) != r['edition']['sha256']:
            E.die('TEXT %s: THE EDITION`S BYTES ARE NOT THE BANK`S' % key)
        text, new_path, version = b.decode('utf-8'), r['new_path'], r['version']
    else:
        if src is None:
            E.die('TEXT %s: ITS SOURCE NOT READ FROM THE DELIVERED TEXT' % key)
        stem = re.sub(r'(_v\d+(_\d+)*)?\.md$', '', src)
        new_path = '%s_%s.md' % (stem, version.replace('.', '_'))
        text = io.open(edition_file, encoding='utf-8').read() if edition_file else ''
    return dict(source=src, new_path=new_path, version=version, title=title_of(text) or want[key][2],
                vline=version_line(text, version) or 0, text=text)


def extras(key, ans, indir):
    X = {}
    if key == 'P2' and ans.get('widths') in ('words', 'changed'):
        X['W7'] = put7_widths()
        if ans.get('widths') == 'changed':
            X['W7B'] = word_7b()
            X['W7'] = change_widths(X['W7'], *X['W7B'])
    if key == 'P10':
        t = find_e85(indir)
        if t is None:
            E.die('THE ERRATUM FOR THEOREM 8.5 NOT FOUND BY ITS SIZE AND DIGEST (%d bytes, %s)' % (E85_SIZE, E85_SHA16))
        X['e85'] = parse_e85(t)
        if ans.get('catalogos') == 'words':
            X['catalogos'] = put_option(PUT9, 'Catalogos', 'These words', 'Dated line, <date>, b775', 'This paragraph is not rewritten.')
    if key == 'P11':
        X['kernels'] = kernels_of('P11')
    if key == 'P13' and ans.get('premise') == 'line':
        X['premise'] = put_option(PUT8, 'Premise rows', 'A line at the end', 'W-ORD-PREMISE-NONTRIVIALZEROEXISTSINSTRIP',
                                  'beside distinctFromInput_discharged.')
    if key == 'P16' and ans.get('display172') == 'words':
        X['display172'] = put_option(PUT8, 'Display :172', 'These words', 'FACT ITEM, THE LEVEL CURVES', "from text [16]'s :15 and :23.")
    return X


def archived_latest(base):
    """text [18]'s three orders: for each, the latest line and own row named beside the archive's last line naming it and its last line
    opening with its name in bold, whether the live ledger names it, and the two lines' texts."""
    A = base[ARCH_OT2].split(NL)
    out = []
    for nm, latest, own in ARCHIVED:
        hits = [i + 1 for i, l in enumerate(A) if nm in l]
        rows = [i + 1 for i, l in enumerate(A) if l.startswith('- **`%s`' % nm)]
        txt = lambda n: A[n - 1] if 1 <= n <= len(A) else ''  # noqa: E731
        out.append(dict(name=nm, latest=latest, own=own, last_hit=hits[-1] if hits else None, last_row=rows[-1] if rows else None,
                        live=nm in base[OT], latest_text=txt(latest), own_text=txt(own)))
    return out


def run(mode, key, indir, ans_path, edition_file=None):
    if key not in COMPOSED:
        E.die('TEXT %s IS NOT ONE OF THE EIGHTEEN (texts [1] to [18])' % key)
    ans = load_answers(ans_path, mode == 'write', key)
    want = E5.wanted()
    texts, _seen = E5.find(indir, want)
    if key not in texts:
        E.die('TEXT %s NOT FOUND BY ITS SIZE AND DIGEST' % key)
    date = E.today()
    pp_head = E.git(PP, 'rev-parse', 'HEAD').strip()
    CL = clauses()
    X = extras(key, ans, indir)
    ed = edition_info(key, ans, texts, mode, edition_file)
    paths = [REG, ERR, OT, FINDS, CATALOGOS, ARCH_OT2]
    base = dict((p, E.at_head(p)) for p in paths)
    pieces = compose_key(key, ans, date, base, CL, X, ed)
    new = apply_pieces(pieces, base)
    src = E.source()
    rows = read_named(src, READS.get(key, []), texts, base, ed)
    text = composed_text(pieces)
    I = ids()
    idn = E.idcount(text, I)
    scr, wr = E.screened(text) if text else (0, 'READ')
    fields_left = sorted(set(re.findall(r'<(?:date|n|act|ruling|tail|its file)>|‹[^›]+›', text)))
    ticks = [l[:40] for l in text.split(NL) if l.count('`') % 2]
    srcs = sources_of(texts)
    touched = sorted(new)
    from standing import orders as O
    ob = dict(O.read(base[OT].split(NL)))
    oa = dict(O.read(new.get(OT, base[OT]).split(NL)))
    moved = sorted(x for x in set(ob) | set(oa) if (ob.get(x) or {}).get('status') != (oa.get(x) or {}).get('status'))
    want_moved = sorted(pieces['orders'])
    rid = [(p,) + r for p in (REG, ERR) if p in new for r in RID.refusals(base[p], new[p])]
    dirty = [l for l in E.git(PP, 'status', '--porcelain', '--untracked-files=all').split(NL) if l.strip()]
    standing = [l for l in dirty if l.startswith('?? ') and STANDING_UNTRACKED.get(l[3:].strip()) == standing_sha(l[3:].strip())]
    rest = [l for l in dirty if l not in standing]
    ed_dirty_ok = len(standing) == len(STANDING_UNTRACKED) and (rest == [] if mode == 'dry' else rest == ['?? ' + ed['new_path']])
    ctl = [('the papers` path the worklist`s and b773_errata`s alike', E.PP == K.PP),
           ('each file the key may write is at HEAD in its working bytes (tools/b773_errata.py at_head): %s' % ', '.join(paths), True),
           ('no file the key writes or moves is one of the eighteen sources (%d read from the delivered texts): %s' % (
               len(srcs), ', '.join(sorted(set(touched) & srcs)) or 'none'), not (set(touched) & srcs) and len(srcs) == len(texts)),
           ('each ledger`s bytes at HEAD a prefix of its new bytes (N3): %s' % (', '.join(p for p in (REG, ERR, OT) if p in new) or 'none written'),
            all(new[p].startswith(base[p]) for p in (REG, ERR, OT) if p in new)),
           ('each dated line inserted beneath its named line, every line of the file kept in its order: %s' % (
               ', '.join('%s :%d' % (p, l) for p, l, _d in pieces['dated']) or 'none'),
            all(new[p].split(NL)[:l] == base[p].split(NL)[:l] and new[p].split(NL)[l + 2:] == base[p].split(NL)[l:] for p, l, _d in pieces['dated'])),
           ('the orders by tools/standing/orders.py`s rule: moved %s ; wanted %s, each absent before and OPEN after' % (
               ', '.join(moved) or 'none', ', '.join(want_moved) or 'none'),
            moved == want_moved and all(x not in ob and (oa.get(x) or {}).get('status') == 'OPEN' for x in want_moved)),
           ('the (R355) row-ID rule over the ledgers the key writes (tools/standing/rowid.py refusals): %d added rows refused%s' % (
               len(rid), (' -- ' + '; '.join('%s :%d %s' % (p, l, i) for p, l, i, _w in rid)) if rid else ''), not rid),
           ('no field left in the composed text (%s)' % (', '.join(fields_left) or 'none'), not fields_left),
           ('each composed line`s backticks paired (odd: %d)' % len(ticks), not ticks),
           ('the author`s identifiers, the account and a host`s address in the composed text: %d (%d read, never printed)' % (idn, len(I)),
            idn == 0 and len(I) >= 4),
           ('the card`s screens over the composed text: %d ; the [Q] word %s' % (scr, wr), scr == 0 and wr == 'READ'),
           ('the edition`s title and version line read: "%s" at :%d' % (ed['title'], ed['vline']),
            bool(ed['title']) and (ed['vline'] > 0 or not pieces['reg'] or mode == 'dry')),
           ('the papers` working tree: the %d standing untracked files by their digests (%d found) and %s (other entries %d)' % (
               len(STANDING_UNTRACKED), len(standing), 'the edition`s new file alone' if mode == 'write' else 'nothing else in the dry', len(rest)),
            ed_dirty_ok)]
    ctl += pieces['checks']
    arch = archived_latest(base) if key == 'P18' else []
    if arch:
        ctl.append(('text [18]`s three orders: each one`s latest line in the archive of 24 August at %s and its own row at %s, none named in '
                    'the live ledger' % (', '.join(':%s' % a['last_hit'] for a in arch), ', '.join(':%s' % a['last_row'] for a in arch)),
                    all(a['last_hit'] == a['latest'] and a['last_row'] == a['own'] and not a['live'] for a in arch)))
    bad = [r for r in rows if r['verdict'] != 'AGREES']
    ok = all(o for _w, o in ctl) and not bad
    nothing = not new
    need = ('versions',) + NEEDS.get(key, ())
    Wl = ['%s -- (R385)(4)(e), (4)(g) AND (6): THE LINES OF TEXT %s, %s by tools/b775_lines.py %s; the papers` repository at HEAD %s' % (
        ACT, key, E.utc(), mode, pp_head[:8]), '',
          '## THE ANSWERS THIS TEXT READS: ' + ' ; '.join('%s=%s' % (k, ans[k]) for k in need), '', '## THE CONTROLS']
    Wl += ['  %-150s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    Wl += ['', '## THE NAMED LINES: file | line | the anchor | verdict, how']
    for r in rows:
        ln = r['line']
        lns = '-' if ln is None else (':%d-:%d' % tuple(ln) if isinstance(ln, list) else ':%d' % ln)
        Wl.append('  %s | %s | "%s" | %s, %s' % (r['path'], lns, r['anchor'], r['verdict'], r['how']))
        if r['line_text'] is not None:
            nn, _w = E.screened(r['line_text'])
            Wl.append('     THE LINE AS IT STANDS: %s' % ('<withheld: the screens flag it>' if nn or E.idcount(r['line_text'], I) else r['line_text'][:300]))
    if arch:
        Wl += ['', '## TEXT [18]`S THREE ORDERS, EACH ONE`S LATEST LINE IN THE ARCHIVE AND ITS OWN ROW THERE WHERE THAT IS ANOTHER LINE, '
                   'PRINTED FOR THE AUTHOR ((T)(7)`s second fact item)']
        for a in arch:
            for lab, ln, t in (('its latest line', a['latest'], a['latest_text']), ('its own row', a['own'], a['own_text'])):
                if lab == 'its own row' and ln == a['latest']:
                    continue
                nn, _w = E.screened(t)
                Wl.append('  %s, %s, %s :%d: %s' % (a['name'], lab, ARCH_OT2, ln, '<withheld: the screens flag it>' if nn or E.idcount(t, I) else t))
    if pieces['skipped']:
        Wl += ['', '## NOT WRITTEN BY AN ANSWER'] + ['  ' + s for s in pieces['skipped']]
    if pieces['closing']:
        Wl += ['', '## FOR THE CLOSING'] + ['  ' + s for s in pieces['closing']]
    Wl += ['', '### ### **THE LINES OF TEXT %s: REGISTRY %s ; ERRATA %s ; OPEN_TRAILS %s ; DATED LINES %d ; THE NAMED LINES READ %d, AGREE %d ; '
           'CONTROLS %d OF %d AS WANTED ; %s.**' % (
               key, 'ONE BLOCK' if pieces['reg'] else 'NONE', ', '.join(n for n, _w, _e in pieces['err']) or 'NONE',
               '%d LINES' % len(pieces['ot']) if pieces['ot'] else 'NONE', len(pieces['dated']), len(rows),
               sum(1 for r in rows if r['verdict'] == 'AGREES'), sum(1 for _w, o in ctl if o), len(ctl),
               ('NOTHING TO WRITE' if nothing else ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN')) if ok else 'HELD')]
    print(NL.join(Wl))
    if idn == 0 and text:
        print('')
        print('## THE COMPOSED LINES')
        print(text)
    if mode == 'dry' or nothing:
        return 0 if ok else 1
    if not ok:
        E.die('A CONTROL NOT AS WANTED OR A NAMED LINE NOT AGREEING')
    for p, t in new.items():
        E.put(os.path.join(PP, *p.split('/')), t)
        with open(os.path.join(PP, *p.split('/')), 'rb') as f:
            if f.read().decode('utf-8') != t:
                E.die('%s: THE WRITTEN FILE IS NOT THE COMPOSED BYTES (THE PAPERS` FILE WRITTEN; READ IT)' % p)
    row = dict(key=key, at=E.utc(), pp_head=pp_head, answers=dict((k, ans[k]) for k in need), edition=ed['new_path'],
               files=dict((p, dict(lines_before=len(base[p].split(NL)) - 1, lines_after=len(t.split(NL)) - 1, sha256=E.sha(t))) for p, t in new.items()),
               errata=[n for n, _w, _e in pieces['err']], orders=want_moved, dated=['%s :%d' % (p, l) for p, l, _d in pieces['dated']],
               pieces_sha256=E.sha(text), reads=rows,
               controls=[[w, o] for w, o in ctl], skipped=pieces['skipped'], closing=pieces['closing'],
               printed=[dict(order=a['name'], latest=a['latest'], own=a['own'], latest_sha256=E.sha(a['latest_text'])[:16],
                             own_sha256=E.sha(a['own_text'])[:16]) for a in arch])
    J = json.load(io.open(rel(LJSON), encoding='utf-8')) if os.path.isfile(rel(LJSON)) else dict(act=ACT, rows={})
    if key in J['rows']:
        E.die('TEXT %s`S LINES STAND IN %s ALREADY (THE PAPERS` FILES WRITTEN; READ THEM)' % (key, LJSON))
    J['rows'][key] = row
    J['at'] = E.utc()
    E.put(rel(LJSON), json.dumps(J, ensure_ascii=False, indent=1) + NL)
    B = ['b775 -- (R385)(4)(e), (4)(g) AND (6): THE LINES EACH EDITION BRINGS TO THE OTHER DOCUMENTS, by tools/b775_lines.py write (%s); the '
         'lines themselves stand in the papers` repository at the commit that takes each edition' % J['at'], '']
    for k in sorted(J['rows'], key=lambda x: int(x[1:])):
        r = J['rows'][k]
        B.append('  %-4s %s | %s | errata %s | orders %s | dated %s | reads %d, agree %d | %s' % (
            k, r['at'], ' ; '.join('%s %d -> %d (%s)' % (p, f['lines_before'], f['lines_after'], f['sha256'][:16]) for p, f in r['files'].items()),
            ', '.join(r['errata']) or 'none', ', '.join(r['orders']) or 'none', ', '.join(r['dated']) or 'none', len(r['reads']), sum(1 for x in r['reads'] if x['verdict'] == 'AGREES'), r['edition']))
    B += ['', '### ### **THE LINES WRITTEN FOR %d TEXT(S).**' % len(J['rows'])]
    E.put(rel(LBANK), NL.join(B) + NL)
    print('')
    print('written %s in the papers` repository; %s and %s' % (', '.join(sorted(new)), LBANK, LJSON))
    return 0


# ================================================================================ THE CONTROLS
def plant_reg(rows, n=None):
    """a planted REGISTRY: {line: (ID, File cell)} at their lines, 'x' elsewhere."""
    m = n or max(rows) + 2
    L = ['x'] * m
    for ln, (pid, anchor) in rows.items():
        L[ln - 1] = '| %s | A Title | %s | v1 | - | R | ~1,000 | a note |' % (pid, anchor)
    return NL.join(L) + NL


def plant_base(reg_rows):
    return {REG: plant_reg(reg_rows), ERR: '# E\n\n## E-2026-12-02-1 -- a\n', OT: '# T\n\n`W-ORD-PREMISE-NONTRIVIALZEROEXISTSINSTRIP` ENTERED at b1.\n',
            FINDS: '\n'.join(['f'] * 495) + '\n', CATALOGOS: '\n'.join(['c'] * 445) + '\n', ARCH_OT2: '\n'.join(['a'] * 1280) + '\n'}


def controls():
    res = []

    def case(name, f):
        try:
            ok = bool(f())
        except SystemExit as e:
            ok, name = False, name + ' (exit: %s)' % str(e)[:80]
        except Exception as e:  # noqa: BLE001
            ok, name = False, name + ' (%s: %s)' % (type(e).__name__, str(e)[:80])
        res.append((name, ok))

    src = {('pp', 'X.md'): ['alpha', 'the widths from 34 to 60 here', 'gamma']}

    def s(where, path):
        return src.get((where, path))
    case('(1) a named line holding its anchor AGREES; one lacking it reads NOT AS NAMED (planted); a line past the file NOT FOUND (planted)',
         lambda: E.read_row(s, 'pp', 'X.md', 2, 'from 34 to 60', 's')[0] == 'AGREES' and E.read_row(s, 'pp', 'X.md', 2, 'from 34 to 61', 's')[0]
         == 'NOT AS NAMED' and E.read_row(s, 'pp', 'X.md', 9, 'alpha', 's')[0] == 'NOT FOUND')
    base_e = '# E\n\n## E-2026-12-02-1 -- a\n\n## E-2026-12-02-2 -- b\n\n## E-2026-12-01-7 -- c\n'
    case('(2) the erratum`s number after the date`s highest (planted: two of the date, one of another date): 3 ; a date with none: 1',
         lambda: errata_number(base_e, '2026-12-02') == 3 and errata_number(base_e, '2026-12-03') == 1)
    CLs = ['x'] * 4 + ['  Heading: one two', '    three', '  Filed: by this act', '  What the lines say: a', '  What is true: b',
                       '  The correction: c', '    c2', '  Scope: d', '  Status: e']
    f = t_fields(CLs, 5, 13)
    ent = erratum_errata_form(f, '2026-12-02', 4)
    case('(3) an erratum of labelled lines in ERRATA`s form: the heading after the number, its wrap joined, each field bold, every word kept',
         lambda: ent.split(NL)[0] == '## E-2026-12-02-4 -- one two three' and '**Filed.** by this act' in ent and '**The correction.** c c2' in ent
         and ent.endswith('**Status.** e'))
    case('(4) the same as written: the labels and line breaks kept beneath the number',
         lambda: erratum_as_written(t_raw(CLs, 5, 13), '2026-12-02', 4).split(NL)[:3] == ['## E-2026-12-02-4', '', 'Heading: one two'])

    def bad_labels():
        t_fields(['  Heading: a', '  Status: b'], 1, 2)
    case('(5) PLANTED: an erratum missing its middle labels refused', lambda: _exits(bad_labels))
    Wd = put7_widths()
    went, dated = widths_erratum(Wd, '2026-12-02', 5)
    case('(6) the widths option of data/b775_put_7.json read by its labels: eight fields, the heading numbered, the dated line naming the number',
         lambda: len(Wd) == 8 and went.startswith('## E-2026-12-02-5 -- The Epstein Control Object v0.2 :242') and '**Status.** Corrected by the '
         'edition; the files stand unedited.' in went and dated.startswith('Dated line, 2026-12-02, b775') and dated.endswith('ERRATA E-2026-12-02-5.')
         and '"for widths from 34 to 60"' in went)

    def c6b():
        o7, n7 = word_7b()
        Wc = change_widths(Wd, o7, n7)
        went_c, dated_c = widths_erratum(Wc, '2026-12-02', 5)
        rest = lambda W: [x for x in W if x[0] != 'What the lines say']  # noqa: E731
        return (o7.endswith(' :493.') and n7.endswith(' "negative beyond its bound from width 34 to 60".') and o7 not in went_c
                and went_c.count(n7) == 1 and rest(Wc) == rest(Wd) and went_c.replace(n7, o7) == went and dated_c == dated
                and _exits(lambda: change_widths(Wc, o7, n7)) and _exits(lambda: word_7b('no word of that form\n')))
    case('(6b) the author`s word on 7b read whole from the preseal bank: its sentence in place of the option`s in What the lines say alone, '
         'every other field and the dated line as the option gives them; PLANTED: the change sent again where the sentence no longer '
         'stands, and a bank without the word, each refused', c6b)
    txt = 'l1\nl2\nl3\n'
    new = insert_beneath(txt, 2, 'D')
    case('(7) a dated line inserted beneath line 2: the lines above and below kept in order, the file`s closing newline kept',
         lambda: new == 'l1\nl2\n\nD\nl3\n')
    CL = clauses()
    case('(8) part 2`s (T)(8) and (T)(9) orders read from their names to their clauses` ends, (T)(9)`s note and erratum by their labels',
         lambda: t_line(CL, T8_ORDER).startswith('W-ORD-CORRELATION-STUDY-DATA ENTERED under this ruling') and t_line(CL, T9_ORDER).endswith(
             'deposit of Phases 1.1 to 1.5.') and t_note(CL, T9_NOTE).startswith('the paper is a synthesis of six papers') and
         [x for x, _w in t_fields(CL, *T9_ERRATUM)] == list(LABELS))
    from standing import orders as O
    trail = ['# trail', '', '`W-ORD-OLD-ONE` ENTERED at b1.', '']
    after = trail + [t_line(CL, T8_ORDER), '', t_line(CL, T9_ORDER), '']
    ob, oa = dict(O.read(trail)), dict(O.read(after))
    mv = sorted(x for x in set(ob) | set(oa) if (ob.get(x) or {}).get('status') != (oa.get(x) or {}).get('status'))
    case('(9) the roster over a planted trail with the two order lines appended: exactly the two moved, each OPEN',
         lambda: mv == ['W-ORD-CORRELATION-STUDY-DATA', 'W-ORD-SILENCE-ACROSS-FIELDS'] and all(oa[x]['status'] == 'OPEN' for x in mv))
    regl = '| d1-8 | One-Page Proof (supplement) | `day1/ONE_PAGE_PROOF.md` | v1.0 | ● | READY | 547 | note |'
    ed = dict(source='day1/ONE_PAGE_PROOF_v2_0.md', new_path='day1/ONE_PAGE_PROOF_v3_0.md', version='v3.0', title='T', vline=5, text='')
    blk = reg_block('P1', '2026-12-02', [('d1-8', 90, reg_cells(regl))], [], ed)
    case('(10) a row block: the row by its line and then its ID, its cells as they stand, the source and the edition beside, its markers '
         'paired, the closing line',
         lambda: '| `REGISTRY.md:90` | d1-8 | `day1/ONE_PAGE_PROOF.md`, v1.0 | `day1/ONE_PAGE_PROOF_v2_0.md` | v3.0 (`day1/ONE_PAGE_PROOF_v3_0.md`) '
         '| T | `day1/ONE_PAGE_PROOF_v3_0.md:5` |' in blk and blk.count('<!-- b775 (R385)(4)(e) ROW UPDATE') == 2
         and blk.endswith('Nothing deposits.*') and not [l for l in blk.split(NL) if l.count('`') % 2])
    blk3 = reg_block('P3', '2026-12-02', [('d1-1', 83, reg_cells(regl.replace('d1-8', 'd1-1')))], [('1.5f-4', 'N')], dict(ed))
    case('(10b) a block with a row and another row`s note names both IDs in its heading',
         lambda: '(d1-1, 1.5f-4; b775' in blk3 and blk3.count('\nN\n') == 1)
    case('(11) the version line read as a version alone: v3.0 found at line 2, not in v3.0.1 or v13.0',
         lambda: version_line('a v3.0.1 b\nv3.0, 2026-12-02\nv13.0', 'v3.0') == 2)
    case('(12) PLANTED: a key outside texts [1] to [18] refused', lambda: _exits(lambda: run('dry', 'P19', '.', ANSWERS)))
    a_none = dict(versions='major', rows_unnamed='none', widths='held', errata_form='errata')
    b0 = plant_base({90: ('d1-8', '`day1/ONE_PAGE_PROOF.md`')})
    pz = compose_key('P1', a_none, '2026-12-02', b0, CL, {}, ed)
    case('(13) text [1] with rows_unnamed=none: no block composed, the row named as not written by the answer',
         lambda: pz['reg'] is None and not apply_pieces(pz, b0) and pz['skipped'] and 'rows_unnamed=none' in pz['skipped'][0])
    b2 = plant_base({180: ('1.5c-24', '`phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v0_2.md`')})
    a_w = dict(versions='major', rows_unnamed='none', widths='words', errata_form='errata')
    p2 = compose_key('P2', a_w, '2026-12-02', b2, CL, dict(W7=Wd), dict(ed, new_path='phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v1_0.md', version='v1.0'))
    n2 = apply_pieces(p2, b2)
    case('(14) text [2] with widths=words on planted ledgers: one block, the erratum numbered after the date`s planted one (-2), the dated '
         'line beneath :493, each ledger`s old bytes a prefix of its new',
         lambda: p2['reg'] and [n for n, _w, _e in p2['err']] == ['E-2026-12-02-2'] and n2[FINDS].split(NL)[493:495] == ['', p2['dated'][0][2]]
         and all(n2[p].startswith(b2[p]) for p in (REG, ERR)) and 'ERRATA E-2026-12-02-2.' in p2['dated'][0][2])
    b2bad = dict(b2, **{REG: b2[REG].replace('THE_EPSTEIN_CONTROL_OBJECT_v0_2', 'THE_EPSTEIN_CONTROL_OBJECT_v0_9')})
    case('(15) PLANTED: the row`s File cell not the one named refuses the composition',
         lambda: _exits(lambda: compose_key('P2', a_w, '2026-12-02', b2bad, CL, dict(W7=Wd), ed)))
    I = ids()
    case('(16) the identifiers read (four or more, never printed); PLANTED: a composed text carrying the first counted',
         lambda: len(I) >= 4 and E.idcount('x ' + I[0] + ' y', I) >= 1 and E.idcount(composed_text(p2), I) == 0)
    # ---------------------------------------------------------------- the second form's cases
    case('(17) part 2`s [T] lines of the second form, each read once: (T)(1) with its title, (T)(3), (T)(4) three items, (T)(5) two spans, '
         '(T)(6) and its further piece, (T)(7) with its subtitle, two items and section 5`s; (T)(2) and (T)(7)`s errata by their labels',
         lambda: T1_TITLE in t_span(CL, T1_REG) and t_span(CL, T3_ORDER).startswith('W-ORD-FINITE-RANGE-PREMISE ENTERED under this ruling.')
         and len(t_items(CL, T4_FACTS)) == 3 and t_span(CL, T5_REG).endswith('stay unedited.') and t_span(CL, T5_FACT).startswith('the primes')
         and t_span(CL, T6_ORDER).startswith('W-ORD-PAIR-TWO-THREE-REACH ENTERED under this ruling') and t_span(CL, T6_PIECE).endswith('order.')
         and T7_SUBTITLE in t_span(CL, T7_REG) and len(t_items(CL, T7_FACTS)) == 2 and t_span(CL, T7_EULER).endswith('functional equation.')
         and [x for x, _w in t_fields(CL, *T2_ERRATUM)] == list(LABELS) and [x for x, _w in t_fields(CL, *T7_ERRATUM)] == list(LABELS))
    w_prem = put_option(PUT8, 'Premise rows', 'A line at the end', 'W-ORD-PREMISE-NONTRIVIALZEROEXISTSINSTRIP', 'beside distinctFromInput_discharged.')
    w_172 = put_option(PUT8, 'Display :172', 'These words', 'FACT ITEM, THE LEVEL CURVES', "from text [16]'s :15 and :23.")
    w_cat = put_option(PUT9, 'Catalogos', 'These words', 'Dated line, <date>, b775', 'This paragraph is not rewritten.')
    case('(18) the words the eighth and ninth questions` first options give whole, each read between its quotation marks: the premise line '
         '(its date and file to fill), the fact item for :172, the line beneath CATALOGOS :442 (its date and number to fill)',
         lambda: w_prem.startswith('W-ORD-PREMISE-NONTRIVIALZEROEXISTSINSTRIP (OPEN_TRAILS :13443), dated <date>') and '<its file>' in w_prem
         and w_172.startswith('FACT ITEM, THE LEVEL CURVES OF THE REAL PART OF XI') and w_172.endswith(':15 and :23.') and "Re(ξ'/ξ)" in w_172
         and w_cat.startswith('Dated line, <date>, b775') and 'ERRATA E-<date>-<n>' in w_cat and w_cat.endswith('not rewritten.'))
    trail2 = ['# trail', '', '`W-ORD-PREMISE-NONTRIVIALZEROEXISTSINSTRIP` ENTERED at b1.', '']
    f7c = t_items(CL, T7_FACTS)
    three = sorted(ARCH_NAMES)
    lines2 = [t_span(CL, T3_ORDER), t_span(CL, T6_ORDER), t_span(CL, T6_PIECE),
              w_prem.replace('<date>', '2026-12-02').replace('<its file>', 'x.md'), held_line('2026-12-02', dict(new_path='x.md')),
              fact_line(None, 'part 2\'s (T)(7) as written', f7c[0])] + [
        fact_line(None, 'part 2\'s (T)(4) as written', w) for w in t_items(CL, T4_FACTS)]

    def mvd(lines):
        ob, oa = dict(O.read(trail2)), dict(O.read(trail2 + [x for l in lines for x in (l, '')]))
        return sorted(x for x in set(ob) | set(oa) if (ob.get(x) or {}).get('status') != (oa.get(x) or {}).get('status')), oa
    mv2, oa2 = mvd(lines2)
    mv3, oa3 = mvd(lines2 + [fact_line(None, 'part 2\'s (T)(7) as written', f7c[1])])
    two = ['W-ORD-FINITE-RANGE-PREMISE', 'W-ORD-PAIR-TWO-THREE-REACH']
    case('(19) the roster over a planted trail holding the premise order, with (T)(3), (T)(6), its further piece, the premise line, the held '
         'residue line and the fact items of (T)(4) and (T)(7)`s first appended: exactly the two orders (T)(3) and (T)(6) enter, each OPEN; with '
         '(T)(7)`s second fact item, the three orders it names besides, each OPEN (the roster`s first mention outside a quotation); moved read '
         '%s / %s' % (', '.join(mv2) or 'none', ', '.join(mv3) or 'none'),
         lambda: mv2 == two and all(oa2[x]['status'] == 'OPEN' for x in mv2) and mv3 == sorted(two + three)
         and all(oa3[x]['status'] == 'OPEN' for x in mv3))
    breg = plant_base({90: ('d1-8', '`day1/ONE_PAGE_PROOF.md`')})[REG]
    a_app = dict(a_none, rows_unnamed='appended')
    pr = compose_key('P1', a_app, '2026-12-02', plant_base({90: ('d1-8', '`day1/ONE_PAGE_PROOF.md`')}), CL, {}, ed)
    nreg = breg + NL + pr['reg'] + NL
    old_shape = breg + NL + '| d1-8 | `REGISTRY.md:90` | `day1/ONE_PAGE_PROOF.md`, v1 | x | y | z | w |' + NL
    case('(20) the (R355) row-ID rule (tools/standing/rowid.py refusals): the block of this form adds no held ID; PLANTED: the first form`s '
         'row, its ID first, refused (defect (p))',
         lambda: RID.refusals(breg, nreg) == [] and len(RID.refusals(breg, old_shape)) == 1)
    e85t = NL.join(['head', '', '---- [E] for ERRATA.md, one entry', '', '## E-<date>-<n> -- a heading', '', '**Filed.** <date>, by <act>, under '
                    '<ruling>, x.', '', '**Status.** FILED.', '', '---- [F] for OPEN_TRAILS.md, one line, a fact item', '',
                    'FACT ITEM, X: re-cut by ERRATA E-<date>-<n>. Entered by <act> under <ruling>.', ''])
    eE, eF = parse_e85(e85t)
    case('(21) the delivered erratum`s form read on a planted text: its block from its heading to its last field, its one fact item, each field '
         'filled and none left; PLANTED: a text with no [F] refused',
         lambda: eE[0] == '## E-<date>-<n> -- a heading' and eE[-1] == '**Status.** FILED.' and fill(eF, '2026-12-02', 3) ==
         'FACT ITEM, X: re-cut by ERRATA E-2026-12-02-3. Entered by b775 under `(R385)`(6).' and '<' not in fill(NL.join(eE), '2026-12-02', 3)
         and _exits(lambda: parse_e85(e85t.replace('---- [F]', '---- [G]'))))
    tmp = tempfile.mkdtemp(prefix='b775lines_')
    try:
        os.makedirs(os.path.join(tmp, 'e85'))
        with open(os.path.join(tmp, 'e85', 'x.md'), 'wb') as f:
            f.write(b'x' * E85_SIZE)
        e85_none = find_e85(tmp) is None
    finally:
        # ### only the folder this control made: directly under the temp folder, by its own prefix
        if os.path.normcase(os.path.dirname(tmp)) == os.path.normcase(os.path.abspath(tempfile.gettempdir())) and \
                os.path.basename(tmp).startswith('b775lines_'):
            shutil.rmtree(tmp, ignore_errors=True)
    case('(22) PLANTED: a file of the delivered erratum`s size and another digest not taken for it; the held residue`s one answer stays, the '
         'tool holding no route that moves a file (the author`s word on data/b775_put_8.json, 8.2)',
         lambda: e85_none and OPTIONS['held_residue'] == ('stays',) and 'move_file' not in globals())
    a14 = dict(versions='major', errata_form='errata')
    b14 = plant_base({483: ('1.5c-16', '`phase1.5/spectral/BALANCE_AND_POSITIVITY.md`'), 189: ('1.5d-4', '`phase1.5/spectral/GRH_CASCADE.md`'),
                      1092: ('1.5c-18', '`THE_CLAUSE_AND_ITS_COMPILED_FACES.md`'), 1093: ('1.5c-19', '`THE_CLAUSE_AT_THE_DIRICHLET_INSTANCE.md`')})
    e14 = dict(ed, text='# ' + T1_TITLE + '\n', title=T1_TITLE)
    p14 = compose_key('P14', a14, '2026-12-02', b14, CL, {}, e14)
    case('(23) text [14] on planted ledgers: one block for 1.5c-16 with (T)(1) as written beneath, (T)(2)`s erratum numbered -2, the head, '
         '(T)(3)`s order and three fact items, the order wanted, the title check holding',
         lambda: p14['reg'] and '| `REGISTRY.md:483` | 1.5c-16 |' in p14['reg'] and 'No file of the four is removed.' in p14['reg']
         and [n for n, _w, _e in p14['err']] == ['E-2026-12-02-2'] and len(p14['ot']) == 5 and p14['orders'] == ['W-ORD-FINITE-RANGE-PREMISE']
         and all(o for _w, o in p14['checks']) and not RID.refusals(b14[REG], apply_pieces(p14, b14)[REG]))
    a18 = dict(versions='major', errata_form='as_written', archived='as_written')
    b18 = plant_base({230: ('1.5h-8', '`phase1.5/method/INVARIANCE_BARRIERS.md`'), 264: ('p2-4', '`phase2/method/E_DIFFICULTY_THEOREM.md`')})
    e18 = dict(ed, text='# Invariance Barriers in Analytic Number Theory\n\n## Six Tools on Which ξ and an Epstein Zeta Function Agree\n')
    p18 = compose_key('P18', a18, '2026-12-02', b18, CL, {}, e18)
    p18h = compose_key('P18', dict(a18, archived='held'), '2026-12-02', b18, CL, {}, e18)
    case('(24) text [18] with errata_form=as_written and archived=as_written: the block carrying (T)(7)`s REGISTRY sentences and the '
         'erratum`s number, the erratum as written, the head, two fact items and section 5`s, the three archived orders wanted, the subtitle '
         'read with xi for ξ; with archived=held, the second fact item not written, no order wanted, the item named for the closing',
         lambda: p18['reg'] and 'ERRATA E-2026-12-02-2.' in p18['reg'] and p18['err'][0][2].startswith('## E-2026-12-02-2\n\nHeading: ')
         and len(p18['ot']) == 4 and p18['orders'] == sorted(ARCH_NAMES) and all(o for _w, o in p18['checks'])
         and 'THE_EULER_SPECIFICATION.md' in p18['ot'][3] and len(p18h['ot']) == 3 and p18h['orders'] == []
         and 'archived=held' in p18h['skipped'][0] and all(o for _w, o in p18h['checks']) and 'THE_EULER_SPECIFICATION.md' in p18h['ot'][2])
    b10 = plant_base({503: ('1.5a-5', '`phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE.md`')})
    e10 = dict(ed, text='# Paths\n\n## 4. The five doors\n', new_path='phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_0.md', version='v1.0')
    p10h = compose_key('P10', dict(versions='major', doors='held', catalogos='held'), '2026-12-02', b10, CL, dict(e85=(eE, eF)), e10)
    p10b = compose_key('P10', dict(versions='major', doors='beneath', catalogos='words'), '2026-12-02', b10, CL, dict(e85=(eE, eF), catalogos=w_cat), e10)
    n10 = apply_pieces(p10b, b10)
    case('(25) text [10]: with doors=held and catalogos=held, the erratum and its fact item alone, both held lines named; with doors=beneath '
         'and catalogos=words, the line of (4)(g) at the end naming section 4, and dated lines beneath CATALOGOS :442 and the archive :1278, '
         'the number filled',
         lambda: [n for n, _w, _e in p10h['err']] == ['E-2026-12-02-2'] and len(p10h['ot']) == 2 and not p10h['dated'] and len(p10h['skipped']) == 2
         and len(p10b['ot']) == 3 and '"4. The five doors"' in p10b['ot'][2] and sorted(p for p, _l, _d in p10b['dated']) == sorted([CATALOGOS, ARCH_OT2])
         and 'ERRATA E-2026-12-02-2:' in n10[CATALOGOS].split(NL)[443] and n10[ARCH_OT2].split(NL)[1279].startswith('Dated line, 2026-12-02'))
    b13 = plant_base({905: ('1.5a-8', '`phase1.5/proofs/THE_RESIDUE_OF_RH.md`')})
    e13 = dict(ed, text='# R\n\n| T4 | a |\n| T6 | b |\n| T8 | c |\n| R1 | d |\n', new_path='phase1.5/proofs/THE_RESIDUE_OF_RH_v2_0.md')
    p13l = compose_key('P13', dict(versions='major', held_residue='stays', premise='line'), '2026-12-02', b13, CL, dict(premise=w_prem), e13)
    p13n = compose_key('P13', dict(versions='major', held_residue='stays', premise='none'), '2026-12-02', b13, CL, {}, e13)
    case('(26) text [13]: the held residue line in the author`s words of 8.2 (neither moved nor edited, its move waiting for a tool with a '
         'route for one), naming the edition; with premise=line, the premise line with its date and file filled; with premise=none, the held '
         'line alone and the premise line named as not written; the word count noted; no order wanted',
         lambda: len(p13l['ot']) == 3 and 'is neither moved nor edited at this act' in p13l['ot'][1]
         and p13l['ot'][1].endswith('a route for a move, committed and tested before it runs.') and 'THE_RESIDUE_OF_RH_v2_0.md' in p13l['ot'][1]
         and 'THE_RESIDUE_OF_RH_v2_0.md' in p13l['ot'][2] and '<' not in p13l['ot'][2] and 'its word count' in p13l['reg']
         and len(p13n['ot']) == 2 and 'premise=none' in p13n['skipped'][0] and p13l['orders'] == [] and 'move' not in p13l)
    b16 = plant_base({218: ('1.5g-4', '`phase1.5/rcurve/R_CURVE_CRITERION.md`')})
    p16 = compose_key('P16', dict(versions='major', display172='words'), '2026-12-02', b16, CL, dict(display172=w_172), dict(ed, title='New'))
    b11 = plant_base({509: ('1.5a-6', '`phase1.5/proofs/THE_UNCONDITIONAL_SURROUND.md`')})
    p11 = compose_key('P11', dict(versions='major'), '2026-12-02', b11, CL, dict(kernels=[('SIDE-kernel', 'v1.9', '4705c562')]), dict(ed, text='a b c'))
    case('(27) text [16]: the title note with the earlier one beside it, the fact item for :172 as given; text [11]: the word count (3) and '
         'the kernel cell noted',
         lambda: 'with the earlier one beside it: A Title' in p16['reg'] and p16['ot'][1] == w_172 and 'the edition\'s words, 3 by a whitespace '
         'split' in p11['reg'] and 'SIDE-kernel v1.9 = `4705c56`' in p11['reg'])
    W = ['b775 -- tools/b775_lines.py controls (%s), each case naming what it plants' % E.utc(), '']
    W += ['  %-160s %s' % (n, 'AS WANTED' if o else 'NOT AS WANTED') for n, o in res]
    W += ['', '### ### **THE LINES TOOL`S CONTROLS: %d OF %d AS WANTED.**' % (sum(1 for _n, o in res if o), len(res))]
    print(NL.join(W))
    return 0 if all(o for _n, o in res) else 1


def _exits(f):
    try:
        f()
    except SystemExit:
        return True
    return False


def main(argv):
    a = list(argv)
    opt = {}
    for flag in ('--in', '--answers', '--edition'):
        if flag in a:
            i = a.index(flag)
            opt[flag] = a[i + 1]
            del a[i:i + 2]
    if a == ['controls']:
        return controls()
    if len(a) == 2 and a[0] == 'dry' and '--in' in opt and '--answers' in opt:
        return run('dry', a[1], opt['--in'], opt['--answers'], opt.get('--edition'))
    if len(a) == 2 and a[0] == 'write' and '--in' in opt and '--answers' not in opt and '--edition' not in opt:
        return run('write', a[1], opt['--in'], rel(ANSWERS))
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
