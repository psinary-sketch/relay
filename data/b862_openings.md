THE OPENINGS OF THE READMES OF THE EIGHTEEN KERNELS, FOR ACT b862. One block a kernel, between a line that begins '==== BEGIN ' and a line that begins '==== END '. The block's head line gives, parted by ' | ': the repository; the tag the opening was written at, which is the tag deposited; the tag this act cuts; the licence file (STANDS where the tree holds one, ADD MIT where it holds none); and the change to the present text's own lines, or NONE. The text between the head line and the END line is the opening, to stand as the README's first lines, whole and unaltered, with each occurrence of the written tag left as written.

==== BEGIN SIDE-archimedean | v0.1.1 | v0.1.2 | ADD MIT | NONE
# SIDE-archimedean

**The archimedean route.** It runs from the squares n² through θ to the functional equation ξ(s) = ξ(1 − s), whose reflection fixes Re s = 1/2. This kernel compiles the step that identifies the fixed value.

## What this kernel proves, and how to check it

Each statement is a theorem at tag `v0.1.1`. Build at the tag, open the file at the line, and run `#print axioms` on the name.

| Statement | Declaration | File and line | Standing |
|---|---|---|---|
| The reflection's fixed value is 1/2. | `archimedean_forces_half` | `SIDEArchimedean/Reflection.lean` :56 | derived for a rational σ; the reading as ξ's reflection is written in the paper |

**The paper.** *Paths to the Critical Line* sets this route beside the others, each with its standing. Deposited at Zenodo; the monograph's record for all versions is 10.5281/zenodo.19675355.
==== END SIDE-archimedean

==== BEGIN SIDE-bijection | v0.2.1 | v0.2.2 | ADD MIT | NONE
# SIDE-bijection

**Stage by stage.** An assignment that is injective and surjective at each stage is a bijection. This kernel compiles that schema.

## What this kernel proves, and how to check it

Each statement is a theorem at tag `v0.2.1`. Build at the tag, open the file at the line, and run `#print axioms` on the name.

| Statement | Declaration | File and line | Standing |
|---|---|---|---|
| An assignment that is injective and surjective at each stage is a bijection. | `identity_formation_bijection` | `SIDEBijection/Theorem.lean` :137 | derived as a schema: the stagewise properties are its hypotheses |

**The paper.** *A Place to Stand* cites it (row B2). Deposited at Zenodo; the monograph's record for all versions is 10.5281/zenodo.19675355.
==== END SIDE-bijection

==== BEGIN SIDE-class-number-anomaly | v0.2.1 | v0.2.2 | ADD MIT | IN THE SECTION HEADED License, CC-BY 4.0 BECOMES MIT
# SIDE-class-number-anomaly

**The one field of the seven with class number 2.** Write each of the seven d as a product of a subset of {−1, 2, 3}. Three use one generator, three use two, and one, d = −6, uses all three; that field is also the one field of the seven with class number 2. This kernel compiles the count.

## What this kernel proves, and how to check it

Each statement is a theorem at tag `v0.2.1`. Build at the tag, open the file at the line, and run `#print axioms` on the name.

| Statement | Declaration | File and line | Standing |
|---|---|---|---|
| Of the seven d, three use one of the generators −1, 2, 3, three use two, and −6 uses all three. | `three_weight_1`; `three_weight_2`; `unique_diagonal` | `SIDEClassNumberAnomaly/Basic.lean` :95, :99, :103 | derived |
| −6 is the one d of the seven with class number 2, three generators and discriminant of size 24. | `triple_identification_diagonal` | same file :196 | derived from the class numbers, which the kernel holds as a table of the classical values |

**The paper.** *The Pair {2, 3} and the Seven Quadratic Fields of Conductor Dividing 24* develops it. Deposited at Zenodo; the monograph's record for all versions is 10.5281/zenodo.19675355.
==== END SIDE-class-number-anomaly

==== BEGIN SIDE-compression | v0.2.0 | v0.2.1 | ADD MIT | IN THE SECTION HEADED License, CC-BY 4.0 BECOMES MIT
# SIDE-compression

**The exclusion syllogism for a catalogue of N classes.** Over any type of objects, with the conclusion for every object at once: the number of checks is N, however many objects there are. This kernel compiles that form, with the covering as its hypothesis.

## What this kernel proves, and how to check it

Each statement is a theorem at tag `v0.2.0`. Build at the tag, open the file at the line, and run `#print axioms` on the name.

| Statement | Declaration | File and line | Standing |
|---|---|---|---|
| The syllogism for N classes over any type of objects: from a covering catalogue and a check of each class, the conclusion at every object. | `Compression.compression` | `SIDECompression/ChainLength.lean` :39 | derived in general form; that the catalogue covers is the theorem's hypothesis `Exhaustive` |

**The paper.** *Exhaustive Enumeration as a Mathematical Method* develops the method; *The Exclusion Argument for ξ(s), Step by Step* applies it at ξ, where the covering is the located statement. Deposited at Zenodo; the monograph's record for all versions is 10.5281/zenodo.19675355.
==== END SIDE-compression

==== BEGIN SIDE-cosmo | v0.3.1 | v0.3.2 | STANDS | NONE
# SIDE-cosmo

**The seven columns.** The check matrix of the Hamming code of length 7 has as its columns the seven nonzero triples of bits, which are the seven quadratic fields written by their exponents of −1, 2 and 3. This kernel compiles the property of those columns that the papers use.

## What this kernel proves, and how to check it

Each statement is a theorem at tag `v0.3.1`. Build at the tag, open the file at the line, and run `#print axioms` on the name.

| Statement | Declaration | File and line | Standing |
|---|---|---|---|
| The seven columns of the Hamming parity-check matrix are distinct and nonzero. | `knill_laflamme_t1` | `SIDECosmo/SteaneExemplar.lean` :69 | derived |

**The paper.** *The Third Identity Element of Arithmetic* cites it (row I10). Deposited at Zenodo; the monograph's record for all versions is 10.5281/zenodo.19675355.

**The kernel's other files** belong to the programme's work on formation counts beyond number theory, whose papers are in preparation.
==== END SIDE-cosmo

==== BEGIN SIDE-dirichlet-mod-24 | v0.2.0 | v0.2.1 | ADD MIT | IN THE SECTION HEADED License, CC-BY 4.0 BECOMES MIT
# SIDE-dirichlet-mod-24

**The units modulo 24.** The group of units modulo 24 has order 8 and each unit squares to 1; the modulus 24 is the largest with that property. The seven nontrivial characters modulo 24 are the characters of the seven quadratic fields generated by −1, 2 and 3. This kernel compiles the arithmetic of the units and of the seven discriminants.

## What this kernel proves, and how to check it

Each statement is a theorem at tag `v0.2.0`. Build at the tag, open the file at the line, and run `#print axioms` on the name.

| Statement | Declaration | File and line | Standing |
|---|---|---|---|
| There are eight units modulo 24. | `phi_24_eq_eight` | `SIDEDirichletMod24/Basic.lean` :62 | derived |
| Each unit modulo 24 squares to 1. | `all_units_order_two_or_one` | same file :82 | derived |
| The units modulo 24 form (ℤ/2)³, and each of the seven discriminants divides 24. | `units24_iso_signs`; `disc_divides_24` | `SIDEDirichletMod24/Units.lean` :61; `Basic.lean` :145 | derived |

**The paper.** *The Pair {2, 3} and the Seven Quadratic Fields of Conductor Dividing 24* develops it. *The Third Identity Element of Arithmetic* cites it. Deposited at Zenodo; the monograph's record for all versions is 10.5281/zenodo.19675355.
==== END SIDE-dirichlet-mod-24

==== BEGIN SIDE-explicit-formula | v0.63 | v0.64 | STANDS | THE PRESENT FIRST PARAGRAPH, WHICH THE OPENING HOLDS, IS NOT REPEATED BENEATH
# SIDE-explicit-formula

**The criterion kernel of the PLACE TO STAND programme.** Over Mathlib and the vendored explicit formula for ζ it compiles Weil's criterion as an equivalence with the Riemann Hypothesis, the same criterion at Dirichlet L-functions and in Li's form, and its detection at a control: an Epstein zeta function with a functional equation, no Euler product and a zero off the line.

## What this kernel proves, and how to check it

Each statement below is a theorem of this repository at tag `v0.63`. Each depends on the axioms `propext`, `Classical.choice` and `Quot.sound` and on no other; no file uses `native_decide`, and no print below lists `sorryAx`. To check one: build at the tag, open the file at the line, and run `#print axioms` on the name. `SIDEExplicitFormula/OnePageStatement.lean` gathers the statements in one file.

**The test class.** `classK` (`H2Sign.lean` :24): the even, twice continuously differentiable, compactly supported functions k of the form k = h ⋆ h̃ for a twice continuously differentiable, compactly supported h. *Weil positivity* (`h2_sign`, :29) is the statement that for every k in the class, 0 ≤ P(k) − Σ(k) + A(k): the pole term, less the sum over prime powers, plus the archimedean term of the explicit formula.

| Statement | Declaration | File and line |
|---|---|---|
| Weil positivity on the test class holds if and only if the Riemann Hypothesis does, the Hypothesis as Mathlib defines it (`RiemannHypothesis`). Both directions are proved, with no hypothesis. | `h2_sign_iff_rh` | `OnePageStatement.lean` :65 |
| The same for L(s, χ), χ a primitive Dirichlet character other than the trivial one. | `h2_sign_chi_iff_grh_chi` | `OnePageStatement.lean` :69 |
| Li's criterion: λₙ ≥ 0 for every n if and only if the Riemann Hypothesis. | `li_nonneg_iff_rh` | `OnePageStatement.lean` :78 |
| **The control.** For the Epstein zeta function of x² + xy + 6y² (discriminant −23), which has a functional equation and no Euler product, positivity fails: there is a k in the test class, vanishing outside [−log 1024, log 1024], at which the same expression with the control's coefficients has negative real part. The proof uses the control's coefficients and no zero: k is the autocorrelation of an explicit cubic spline with integer data, each constant of the arithmetic side is bounded on a rational interval, and the sign is a comparison of rational numbers (`arith_num`, `Window/ArithJoin.lean` :188). | `controlFailureExists` | `Window/ArithNeg.lean` :31; stated at `ControlFailureExists.lean` :23 |
| The control has a zero off the line Re s = 1/2 (after Davenport and Heilbronn, 1936). | `zq_offline_zero` | `OnePageStatement.lean` :111 |
| Where the control differs from ζ, in two facts: its prime-side coefficient at 6, which is no prime power, is 2 log 6; and its coefficients are not all nonnegative (the one at 48 is negative), where ζ's are Λ(n) ≥ 0. | `cQ_six`, `cQ_not_nonneg` | `Schema/ZQ/Mechanism/CoeffSign.lean` :247, :291 |
| At the class character ψ of the same field, whose L-function has an Euler product, the criterion is again an equivalence. | `psi_criterion` | `Schema/Field23/Psi/Criterion.lean` :42 |
| From the Riemann Hypothesis and the same hypothesis for every Dirichlet L-function, positivity follows at ζ and at each family member. The two premises are named in the theorem's signature. | `positivity_of_premises` | `Composition.lean` :41 |

**Where the Hypothesis rests.** The inequality W(k) ≥ 0 on the test class is the located statement: the one statement at which the Hypothesis rests. At ζ this kernel holds the equivalence with no premise and the inequality on the two named premises; and the same criterion, run at a function with a functional equation of the same kind and no Euler product, returns a compiled negative. Every equivalence above and every statement at the control holds with no premise.

**How the inequality was located.** By exhaustive enumeration of the specification n² → θ → ξ, which determines ξ and is read as seven instructions, each with its own compiled condition on σ. That work is in the kernels SIDE-kernel and SIDE-lv-conservation, and *Weil positivity is equivalent to the Riemann Hypothesis* sets it beside the criterion.

**Where the prints are kept.** The relay's bank `data/b855_rows_in_prints.txt` holds, for each row of each paper's Correspondence table, the axiom print at this tag. The papers are deposited at Zenodo; the monograph's record for all versions is 10.5281/zenodo.19675355.
==== END SIDE-explicit-formula

==== BEGIN SIDE-fano-darkness | v0.1.0 | v0.1.1 | ADD MIT | NO PRESENT TEXT: THE OPENING IS THE WHOLE README
# SIDE-fano-darkness

**The seven lines.** Call three of the seven d a line when the product of two is the third up to a square. There are seven lines; each of the seven d lies on three of them, and each pair on exactly one: the Fano plane, with the seven d as its points. This kernel compiles those counts and two identities of sums over the lines.

## What this kernel proves, and how to check it

Each statement is a theorem at tag `v0.1.0`. Build at the tag, open the file at the line, and run `#print axioms` on the name.

| Statement | Declaration | File and line | Standing |
|---|---|---|---|
| Seven lines among the 35 triples of seven points; each point lies on 3 lines, and each pair of points on 1. | `counts`; `point_line_count`; `pair_line_count` | `FanoTwoDarkness.lean` :61, :67, :72 | derived |
| Assign any integers to the seven points. Let L be the sum, over the seven lines, of the sum of the three values on the line, and N the same over the 28 triples that are not lines. Then N = 4L, and the same holds with each sum of three values replaced by its square. | `first_moment`; `second_moment` | same file :101, :110 | derived |

**The paper.** *The Pair {2, 3} and the Seven Quadratic Fields of Conductor Dividing 24* develops it. Deposited at Zenodo; the monograph's record for all versions is 10.5281/zenodo.19675355.
==== END SIDE-fano-darkness

==== BEGIN SIDE-frobenius | v0.1.0 | v0.1.1 | ADD MIT | NONE
# SIDE-frobenius

**The pair {2, 3} and the indicial root.** This kernel compiles the property that singles out the pair {2, 3}, the two relations of the modular group's generators, and the step of the route through the indicial equation at a regular singular point.

## What this kernel proves, and how to check it

Each statement is a theorem at tag `v0.1.0`. Build at the tag, open the file at the line, and run `#print axioms` on the name.

| Statement | Declaration | File and line | Standing |
|---|---|---|---|
| ab − a − b = 1 at (a, b) = (2, 3). | `g_two_three` | `SIDEFrobenius/Indicial.lean` :65 | derived |
| ab − a − b ≥ 2 at every other pair 2 ≤ a < b: the Frobenius number is 1 at (2, 3) alone. | `g_two_three_minimal` | same file :68 | derived |
| S² = −1 and (ST)³ = −1 in SL₂(ℤ). | `S_squared`, `ST_cubed` | same file :95, :98 | derived |
| For the quadratic r² + r + 1/4 = 0, −r = 1/2. | `indicial_forces_half` | same file :54 | derived for a quadratic; the reading as an indicial equation is written in the paper |

**The paper.** *The Pair {2, 3} and the Seven Quadratic Fields of Conductor Dividing 24* develops it. *The Third Identity Element of Arithmetic* and *Paths to the Critical Line* cite it. Deposited at Zenodo; the monograph's record for all versions is 10.5281/zenodo.19675355.
==== END SIDE-frobenius

==== BEGIN SIDE-grh-transfer | v0.5.1 | v0.5.2 | STANDS | NONE
# SIDE-grh-transfer

**The seven conditions with characters as parameters.** The seven conditions on a real number σ of the account for ζ are compiled here with a pair of Dirichlet characters as parameters: they are statements about σ, the same at every character.

## What this kernel proves, and how to check it

Each statement is a theorem at tag `v0.5.1`. Build at the tag, open the file at the line, and run `#print axioms` on the name.

| Statement | Declaration | File and line | Standing |
|---|---|---|---|
| The seven conditions on σ, with two characters as parameters, hold at no σ other than 1/2; with Ostrowski's classification. | `grh_structural_exhaustiveness_proved` | `SIDEGRHTransfer/GRHBridge.lean` :139 | derived; the conditions are statements about σ and the characters enter as parameters |

**The paper.** *Balance and Positivity* cites it (row T1). The criterion at L(s, χ) itself, an equivalence for every primitive character other than the trivial one, is compiled in SIDE-explicit-formula (`h2_sign_chi_iff_grh_chi`). Deposited at Zenodo; the monograph's record for all versions is 10.5281/zenodo.19675355.
==== END SIDE-grh-transfer

==== BEGIN SIDE-kernel | v1.13 | v1.14 | STANDS | NONE
# SIDE-kernel

**The kernel of the catalogue.** The completed zeta function is built by a specification, n² → θ → ξ, with no free parameter. This kernel reads that specification as seven instructions, named by their objects: the real coefficients, the Euler product, the functional equation, the theta function's law, the spectral reading, the Cauchy–Riemann equations and the Hadamard product. It compiles the condition each carries on a real number σ, the classification of the places of ℚ that closes the list at its middle stage, and the exclusion principle by which a closed catalogue is used.

The seven are one specification, held together: ξ is the function that all seven determine, and its zeros are where the seven together leave them. Leave an instruction out and the rest specify another function, whose zeros are placed by the instructions it keeps.

## What this kernel proves, and how to check it

Each statement is a theorem at tag `v1.13`. To check one: build at the tag, open the file at the line, and run `#print axioms` on the name. Each depends on `propext`, `Classical.choice` and `Quot.sound` and on no other, and the exclusion principle on no axiom.

| Statement | Declaration | File and line |
|---|---|---|
| The instructions form a type of seven members. | `seven_classes` | `Bridge/TheBridgeComplete.lean` :25 |
| Each instruction's condition on σ: for six it holds at σ = 1/2 alone, and the seventh's is constant in σ. No instruction's condition holds at another σ. For the real coefficients, the Euler product, the functional equation and the theta function's law the condition is the equation σ = 1 − σ, derived; for the Cauchy–Riemann equations it is derived from a count of active real constraints, one on the line and two off it; for the spectral reading and the Hadamard product it is the condition's definition. | `none_produce` | `Bridge/TheBridgeComplete.lean` :198 |
| Ostrowski's classification: every nontrivial absolute value on ℚ is equivalent to the real one or to the p-adic one for exactly one prime p. No further kind of place exists. | `ostrowski_exhaustive` | `Bridge/OstrowskiBridge.lean` :94 |
| The three together: the seven, their conditions, and the classification of places. | `structural_exhaustiveness_proved` | `Bridge/TheBridgeComplete.lean` :249 |
| The exclusion principle: if a catalogue covers every instance of a property and no class of it produces the property at a point, the property does not hold there. | `techne_kernel.SIDE_exclusion` | `Kernel/Layer1.lean` :30 |
| An interface that acts identically on every configuration lets no measurement that factors through it tell two configurations apart. | `SilenceTheorem.silence_universal` | `Kernel/SilenceTheorem.lean` :74 |
| The product formula: for a nonzero rational q, \|q\| · ∏ \|q\|_p = 1. | `ProductFormula.product_formula_rat` | `Kernel/ProductFormula_Clean.lean` :132 |

**Where this meets the criterion.** The conditions above are statements about a real σ, the same at every function that carries the instruction. That the catalogue covers, at ξ, is the located statement: the one statement at which the Hypothesis rests, compiled as equivalent to the Riemann Hypothesis in this kernel (`structural_exhaustiveness_iff_rh`, `Kernel/Integration.lean` :236) and, on the test functions, as Weil positivity in SIDE-explicit-formula (`h2_sign_iff_rh`). The control there keeps the functional equation and leaves out the Euler product: it is a specification with one instruction removed, compiled in SIDE-explicit-formula with its zero off the line.

**The papers.** *The Instructions in the Specification of ξ(s), Stage by Stage* develops the enumeration; *The Exclusion Argument for ξ(s), Step by Step* gives the steps one by one; *A Place to Stand* is the whole. Each is deposited at Zenodo; the monograph's record for all versions is 10.5281/zenodo.19675355.
==== END SIDE-kernel

==== BEGIN SIDE-li-map | v0.1.1 | v0.1.2 | ADD MIT | NO PRESENT TEXT: THE OPENING IS THE WHOLE README
# SIDE-li-map

**The Li map.** The map from a coefficient stream to its Li coefficients. This kernel compiles two of its properties: it is additive, and it carries a nonnegative stream to nonnegative coefficients.

## What this kernel proves, and how to check it

Each statement is a theorem at tag `v0.1.1`. Build at the tag, open the file at the line, and run `#print axioms` on the name.

| Statement | Declaration | File and line | Standing |
|---|---|---|---|
| The map from a coefficient stream to its Li coefficients is additive. | `LiLinearMap.lam_add` | `LiLinearMap.lean` :55 | derived, for streams of integers |
| A nonnegative stream gives nonnegative Li coefficients. | `LiLinearMap.lam_nonneg_of_nonneg` | `PrimeLedgerPositivity.lean` :70 | derived |

**The paper.** *The Residue of the Riemann Hypothesis* and *Balance and Positivity* use the map; *A Place to Stand* cites it. Li's criterion itself, as an equivalence with the Riemann Hypothesis, is compiled in SIDE-explicit-formula (`li_nonneg_iff_rh`). Deposited at Zenodo; the monograph's record for all versions is 10.5281/zenodo.19675355.
==== END SIDE-li-map

==== BEGIN SIDE-lv-conservation | v0.19.0 | v0.19.1 | ADD MIT | NONE
# SIDE-lv-conservation

**The kernel of the determination.** The specification n² → θ → ξ leaves one function at its middle stage, and this kernel compiles that. It also compiles the Mellin factorization through which the specification reaches ξ, and the statement that the zeros on the half-plane of convergence depend on that one function alone.

## What this kernel proves, and how to check it

Each statement is a theorem at tag `v0.19.0`; build at the tag and run `#print axioms` on the name.

| Statement | Declaration | File and line |
|---|---|---|
| **The determination.** A function Φ on the positive reals whose Mellin transform has no zero on a half-plane, which satisfies the theta function's law, and which is the heat trace of a nonnegative spectrum, equals Σ_{n≥1} e^(−πn²t) at every t > 0. The theorem takes Hecke's theorem for the theta group as a named premise (`HeckeThetaUnique`, :42). | `couplings_determine_Phi` | `SIDELvConservation/DeterminationAtPhi.lean` :294 |
| The growth that Hecke's theorem asks follows from the law and the heat trace, with no premise. | `C4_C5_growth` | same file :165 |
| The theta function's law alone does not determine the function. | `C4_alone_does_not_determine` | same file :369 |
| The theta function satisfies the law: there is F holomorphic on the upper half-plane with F(it) = 2Φ(t) + 1, F(τ + 2) = F(τ) and F(−1/τ) = (−iτ)^(1/2) F(τ). | `C4_modularity_at_Phi` | `SIDELvConservation/CouplingsAtPhi.lean` :290 |
| The Mellin factorization: for Re s > 1 the completed zeta function is the Mellin transform at s/2 of a fixed function Φ defined without reference to s. | `T1_completedRiemannZeta_factors_through_mellin` | `SIDELvConservation/T1_MellinFactorization.lean` :36 |

**What the determination gives.** At the stage where the places of ℚ act, the instructions leave nothing to choose: three of them fix the function. So no further instruction enters at that stage, which is the theorem that closes the middle summand of the catalogue's count (*The Instructions in the Specification of ξ(s)*, row C15).

**The one pinned declaration.** The general passage from "a witness for each condition separately" to "one witness for all" is stated in `T3_StepNineBridge.lean` with a pinned `sorry`, and the kernel proves that it does not hold in general (`T3doubleprime_general_commutation_fails`, :120). The determination above is what holds in its place: at this specification the witness is one function.
==== END SIDE-lv-conservation

==== BEGIN SIDE-meta | v0.3 | v0.4 | ADD MIT | IN THE SECTION HEADED License, THE SENTENCE AFTER "MIT." IS REMOVED, THE SECTION THEN READING "MIT."
# SIDE-meta

**The four conditions as one structure.** The method has four conditions: Symmetry, Independence, Determination and Exhaustiveness. When all four hold, the exclusion principle follows as a theorem, compiled in SIDE-kernel (`SIDE_exclusion`). This kernel defines the four as the fields of one structure.

## What this kernel proves, and how to check it

Each statement is a theorem at tag `v0.3`. Build at the tag, open the file at the line, and run `#print axioms` on the name.

| Statement | Declaration | File and line | Standing |
|---|---|---|---|
| The four conditions as the fields of one structure, each in skeleton form. | `SIDEMeta.SIDESystem` | `SIDEMeta/Meta/SIDESystem.lean` :99 | a definition; the instance at ξ is the work of the papers |

**The paper.** *A Place to Stand* cites it (row M2); *Exhaustive Enumeration as a Mathematical Method* states the conditions in ordinary mathematics. Deposited at Zenodo; the monograph's record for all versions is 10.5281/zenodo.19675355.
==== END SIDE-meta

==== BEGIN SIDE-rcurve | v0.1.1 | v0.1.2 | ADD MIT | NONE
# SIDE-rcurve

**The route by level curves.** Along a smooth arc of a curve on which Re ξ vanishes, Im ξ is strictly monotone, so the arc carries at most one zero of ξ. This kernel compiles the abstract step and the algebraic steps the paper's proofs use.

## What this kernel proves, and how to check it

Each statement is a theorem at tag `v0.1.1`. Build at the tag, open the file at the line, and run `#print axioms` on the name.

| Statement | Declaration | File and line | Standing |
|---|---|---|---|
| A strictly monotone function has at most one zero. | `monotone_unique_zero` | `SIDERCurve/Criterion.lean` :26 | derived for an abstract function; its use on the arcs is proved on the page |
| α²/β + β = (α² + β²)/β for β ≠ 0. | `monotonicity_formula` | same file :32 | derived |
| The real part of (α + iβ)/(iV) is β/V. | `beta_V_re` | same file :37 | derived |

**The paper.** *The Level Curves of the Real Part of ξ* proves the statement on the arcs, with no premise, and the theorems around it; *Paths to the Critical Line* sets the route beside the others. Deposited at Zenodo; the monograph's record for all versions is 10.5281/zenodo.19675355.
==== END SIDE-rcurve

==== BEGIN SIDE-simplicity | v0.1.2 | v0.1.3 | ADD MIT | NONE
# SIDE-simplicity

**The dimension count.** A multiple zero is two real conditions on one real parameter along the line, so it is exceptional in the sense of a dimension count. This kernel compiles that count as arithmetic.

## What this kernel proves, and how to check it

Each statement is a theorem at tag `v0.1.2`. Build at the tag, open the file at the line, and run `#print axioms` on the name.

| Statement | Declaration | File and line | Standing |
|---|---|---|---|
| A curve of dimension 1 against a condition of codimension at least 2 has negative expected dimension. | `transversal_generic_empty` | `SIDESimplicity/Codimension.lean` :34 | derived, as integer arithmetic |

**The paper.** *Simplicity of Riemann Zeros* develops the argument and states what is proved of the proportion of simple zeros. Deposited at Zenodo; the monograph's record for all versions is 10.5281/zenodo.19675355.
==== END SIDE-simplicity

==== BEGIN SIDE-spinor | v0.1.2 | v0.1.3 | ADD MIT | NONE
# SIDE-spinor

**The spinor route.** It takes a vector v in ℂ⁷ built from square roots attached to the integers 2 and 3, the rank-one matrix v v†, and the quarter turn v ↦ iv. The matrix is unchanged along the orbit v, iv, −v, −iv, and the quarter turn fixes one point. This kernel compiles that step.

## What this kernel proves, and how to check it

Each statement is a theorem at tag `v0.1.2`. Build at the tag, open the file at the line, and run `#print axioms` on the name.

| Statement | Declaration | File and line | Standing |
|---|---|---|---|
| For a complex number w, i·w = w gives w = 0. | `spinor_forces_half` | `SIDESpinor/Spinor.lean` :74 | derived for a complex number; the reading that carries it to σ is written in the paper |

**The paper.** *Paths to the Critical Line* sets this route beside the others, each with its standing; *The Third Identity Element of Arithmetic* develops it. Deposited at Zenodo; the monograph's record for all versions is 10.5281/zenodo.19675355.
==== END SIDE-spinor

==== BEGIN SIDE-trivium | v0.1.2 | v0.1.3 | STANDS | NONE
# SIDE-trivium

**Seven and seven.** The specification of ξ is read as seven instructions. The primes 2 and 3, with the sign −1, generate seven quadratic fields, the fields of conductor dividing 24. This kernel compiles that the two sevens are in bijection as types.

## What this kernel proves, and how to check it

Each statement is a theorem at tag `v0.1.2`. Build at the tag, open the file at the line, and run `#print axioms` on the name.

| Statement | Declaration | File and line | Standing |
|---|---|---|---|
| The type of the seven instructions and the type of the seven quadratic fields each have seven members and are in bijection. | `Trivium.trivium_theorem` | `Trivium/Bijection.lean` :264 | derived, as a statement about two enumerated types; which instruction sits with which field is a choice of labelling |

**The paper.** *The Pair {2, 3} and the Seven Quadratic Fields of Conductor Dividing 24* develops it. *The Instructions in the Specification of ξ(s)*, *The Third Identity Element of Arithmetic* and *A Place to Stand* cite it. Deposited at Zenodo; the monograph's record for all versions is 10.5281/zenodo.19675355.
==== END SIDE-trivium
