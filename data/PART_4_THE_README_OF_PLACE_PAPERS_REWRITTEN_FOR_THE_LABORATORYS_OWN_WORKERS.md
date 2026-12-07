# PLACE-papers

*SIDE Door research laboratory. The working repository of the papers, the ledgers and the registry. Private.*

This page is for people and sessions working inside the laboratory. It says what is here, who writes what, and where to read before touching anything. It is not the public front page, and it makes no claim of its own: the papers claim, the Lean kernels prove, and the ledgers record.

## Where the work stands, in four sentences

Weil positivity on a class of test functions is proved in Lean 4 to be equivalent to the Riemann Hypothesis, with the same theorem at Dirichlet characters and in Li's form. The criterion detects at a control, an Epstein zeta function with a functional equation, no Euler product and a zero off the critical line, and the detection is compiled from the control's coefficients alone. So a proof of positivity at ζ must use a property the control lacks. Where the Hypothesis itself stands is said once, in the criterion paper, and in no other paper.

Start with two papers: *Weil Positivity Is Equivalent to the Riemann Hypothesis* (the criterion, on a page, with every compiled statement in its Correspondence) and *The Epstein Control Object at Discriminant −23*. Each other paper on the criterion develops one sentence of those two and says which in its Placement section.

## Who writes what

| Seat | What it does here |
|:--|:--|
| The author | Decides every claim, every ruling and every deposit. Nothing deposits, and no paper enters the gated repository, without the author's word. |
| The navigator | Reads the record, prepares rulings and the wording of papers as keys, and answers the executor's questions with a recommendation. It writes nothing in this repository directly. |
| The executor | Carries out an act under a ruling: writes editions, ledger lines and banks, pushes, and reports from what it banked. |

An act is one ruling carried out. Its banks are in the relay repository (`data/b<act>_*`), and its closing bank says what it did.

## Read these before any work

| File | What it is | How to use it |
|:--|:--|:--|
| `REGISTRY.md` | One row for each paper: its file, its version, its standing. It names the copy of record. | If anything disagrees with it, it governs. Read a paper's row together with the dated notes beneath the tables. |
| `OPEN_TRAILS.md` | The orders and items waiting on a condition, each with the condition written. | Before proposing work, search it: the order may exist. When an act makes an event, check which waiting items that event fires. |
| `FINDINGS.md` | Results as they were banked, dated, between the kernels and the papers. | A finding here is banked, not yet a paper's sentence. |
| `ERRATA.md` | What a deposited or pushed text said, what is true, and where the correction lands. | Read every entry that names the paper you are about to touch. |
| `BIBLIOGRAPHY.md` | Each outside source with how far it was read. | A source read at an abstract does not support a sentence in a paper. |
| `SPIRAL_MAP.md` | The map of the Lean kernels and the subject clusters. | For which kernel holds which mathematics. |
| `EMERGING_RESEARCH_PROGRAMMES.md` | Seeds: questions the work suggests and does not claim, each with what would promote it. | A seed is closed or restated by a dated line, never rewritten. |
| `FACES_LEDGER.md`, `VERIFICATION_LOOM.md` | The ledger of the criterion's equivalent forms; the dated verification record. | Reference. Both are appended to, not rewritten. |

Nothing that carries a date is rewritten. It is annotated by a later dated line.

## Three orderings, and which answers which question

- **Where a file lives** is the tree below. REGISTRY's sections follow the tree.
- **When the work was done** is the phase. Phase 1 is the monograph *A Place to Stand* and its companions (`day1/`). Phase 1.2 is the routes to the critical line. Phase 1.5 is what follows from and around the criterion. Phase 2 applies the method to other problems, and nothing in Phase 2 inherits Phase 1's verification.
- **What a paper is about** is its subject cluster, in `SPIRAL_MAP.md`, and its own Placement section, which names its neighbours and its kernels.

What has passed the gate is a fourth thing, kept in its own repository, Leveled-Foundations-Safe. A paper is there when it has been re-cut, its statements read against the kernels, its sources read, and the author has said "Enter".

## The tree

| Folder | Holds |
|:--|:--|
| `day1/` | *A Place to Stand*, the criterion paper and the six companions, each in its editions; `diagrams/`. |
| `phase1.5/` | `proofs/`, `simplicity/`, `spectral/`, `structural/`, `method/`, `experiments/`, `rcurve/`, `deep-structure/`, `simulators/`. |
| `phase2/` | `formation/`, `philosophy/`, `method/`, `physics/`, `physics-speculative/`, `quantum/`, `empirical/`, `notes/`. |
| `clusters/` | Source records of a subject cluster read from outside work. |
| `internal/` | Working references and bench scripts. Not for publication. |
| `archive/` | Earlier forms of files, by the date they were set aside. Read as history. |
| `outputs/` | The deposited files at their deposited bytes. Never edited. |
| `protocols/`, `kernel-docs/`, `meta/`, `heritage/` | Standing clauses; notes on the kernels; deposit metadata; early documents. |

## Editions

A new edition is a new file with its version in its name, written beside the earlier ones, which stay unedited. So a file with no version in its name can be an older edition. Before reading, quoting or re-cutting a paper, list every copy of it and take the copy of record from REGISTRY. One paper to a file. A version number, never "final" or "latest".

## How a claim is checked

Each paper closes with a Correspondence table: the claim, the Lean declaration, the kernel and tag, the file and line, a grade and a status. To check a row, open the file at the tag and print the axioms of the name. The grade is read from the statement, never from its name, its axioms or the fact that it compiles:

- **DERIVES**: the statement establishes the claim.
- **INTERFACES**: it takes a named premise, and the row names it.
- **ENCODES-CONCLUSION or SHELL**: it assumes or stipulates what it concludes. An order, not a citation.
- **NOT THE CLAIM**: sound, and weaker than the claim set beside it.

Three grades of knowledge are kept apart everywhere: compiled in Lean, banked in the record, and a seat's workspace.

## What is public, and what is not

- This repository is private. So are Leveled-Foundations-Safe and the private method library.
- The Lean kernels and the relay are public. Nothing written there carries the author's personal details or a host path.
- The Zenodo deposits are fixed versions and are older than the editions here. A deposited description is not evidence of where a result stands now.

## Standing rules

1. REGISTRY is the source of truth for which file is a paper. Update it in the same act that writes an edition.
2. Nothing deposits, no tag moves, no push is forced and nothing is deleted without the author's word.
3. Search the record before calling anything new, missing or owed.
4. Read a paper whole, at its copy of record, before any sentence about what it says or lacks.
5. A result that lands is written into the papers it bears on, through a ruling, in the same wave.

## History of this page

The earlier README grew by dated additions from August to November 2026: the document-class notes, the kernel line at each tag, the dated sentences on what was and was not supportable, the deposit note and the reconciliation note of 24 August. That text is kept whole and unedited at `meta/README_through_2026-12-06.md`.
