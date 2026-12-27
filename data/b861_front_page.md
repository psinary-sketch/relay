## SIDE Door research laboratory

### A Place to Stand

*Where the Riemann Hypothesis rests: Weil's criterion compiled and tested at a control.*

These repositories hold a monograph, its companion papers and the Lean 4 kernels in which their statements are compiled. Together they set out what acts on the zeros of the Riemann zeta function and where the Riemann Hypothesis rests.

**The criterion.** The Riemann Hypothesis is equivalent to one inequality, Weil positivity on a named class of test functions. Both directions are proved in Lean 4 against Mathlib's own statement of the Riemann Hypothesis, with no hypothesis (`h2_sign_iff_rh`). The inequality is the located statement: the one statement at which the Hypothesis rests.

**The control.** The Epstein zeta function of x² + xy + 6y², of discriminant −23, has a functional equation of the same kind as ζ's and no Euler product. The same criterion, run at it, detects a zero off the critical line from its coefficients (`Window.controlFailureExists`).

**What the criterion discerns.** The criterion discerns between the two functions, and a proof of the inequality at ζ must use a property of ζ that the control lacks. That property is the Euler product.

**Where to begin.**

- [*A Place to Stand: Zeta Mechanics*](https://doi.org/10.5281/zenodo.19675355). The whole: the monograph with its companions. This address opens the newest version.
- [*Weil positivity is equivalent to the Riemann Hypothesis: the criterion compiled in Lean, with a control it detects*](https://doi.org/10.5281/zenodo.25670924). The statement, the theorem, the control, the family.
- [*The Control at Discriminant −23*](https://doi.org/10.5281/zenodo.25670996). The function Z worked out in full.
- [*Which Structure Confines the Zeros? The Euler Product, the Class Zeta Functions at Class Numbers 2 and 3, and the Weil Form Beside the Dedekind Zeta*](https://doi.org/10.5281/zenodo.25670926). ζ beside the Epstein family.
- [*Paths to the critical line*](https://doi.org/10.5281/zenodo.25670911). The routes that single out σ = 1/2, each tried at the control.
- [*The Instructions in the Specification of ξ(s), Stage by Stage: Which Structures Bear on the Zeros and the Condition Each Carries*](https://doi.org/10.5281/zenodo.25670953). The catalogue.

**Where things are.**
- **Zenodo** holds what is deposited and is what to cite. Each paper and each kernel has a record of its own; the monograph's record names them all. The papers are read there.
- **The SIDE kernels**, public here, hold the Lean 4 source, each at its tags. The criterion and its control are in [SIDE-explicit-formula](https://github.com/<account>/SIDE-explicit-formula) at tag v0.63; `OnePageStatement.lean` holds the main statements together.

- [**relay**](https://github.com/<account>/relay) holds the working record of the programme's acts: rulings, banks and tools.

**To check a statement.** Open the file its paper's Correspondence names, at the tag it names, read the statement, and print its axioms.

**To write to us.** Peer review is open and appreciated. Readers who check a statement, extend a result or find a fault are invited to [open an issue here](https://github.com/<account>/<account>/issues). Each is read, and a correction that stands is entered at the paper's next edition.

<details>
<summary>Every deposited record</summary>

| Paper | Edition | Record |
|---|---|---|
| A Place to Stand: Zeta Mechanics. Where the Riemann Hypothesis rests: Weil's criterion compiled and tested at a control. | v2.0.0 | [10.5281/zenodo.25671095](https://doi.org/10.5281/zenodo.25671095) |
| Paths to the critical line | v1.34 | [10.5281/zenodo.25670912](https://doi.org/10.5281/zenodo.25670912) |
| Weil positivity is equivalent to the Riemann Hypothesis: the criterion compiled in Lean, with a control it detects | v3.23 | [10.5281/zenodo.25670925](https://doi.org/10.5281/zenodo.25670925) |
| Which Structure Confines the Zeros? The Euler Product, the Class Zeta Functions at Class Numbers 2 and 3, and the Weil Form Beside the Dedekind Zeta | v3.1.27 | [10.5281/zenodo.25670927](https://doi.org/10.5281/zenodo.25670927) |
| The Residue of the Riemann Hypothesis | v2.28 | [10.5281/zenodo.25670945](https://doi.org/10.5281/zenodo.25670945) |
| Balance and Positivity: What the Euler Product's Symmetry Gives and What the Explicit Formula Asks | v1.0.22 | [10.5281/zenodo.25670951](https://doi.org/10.5281/zenodo.25670951) |
| The Instructions in the Specification of ξ(s), Stage by Stage: Which Structures Bear on the Zeros and the Condition Each Carries | v5.20 | [10.5281/zenodo.25670954](https://doi.org/10.5281/zenodo.25670954) |
| Exhaustive Enumeration as a Mathematical Method | v3.15 | [10.5281/zenodo.25670957](https://doi.org/10.5281/zenodo.25670957) |
| The Exclusion Argument for ξ(s), Step by Step: Where Each Step Stands and What the Control at −23 Shows | v1.19 | [10.5281/zenodo.25670963](https://doi.org/10.5281/zenodo.25670963) |
| Spectral Inertness of the Product Formula | v3.15 | [10.5281/zenodo.25670969](https://doi.org/10.5281/zenodo.25670969) |
| The Silence of Foundations | v3.18 | [10.5281/zenodo.25670971](https://doi.org/10.5281/zenodo.25670971) |
| The Third Identity Element of Arithmetic | v4.19 | [10.5281/zenodo.25670973](https://doi.org/10.5281/zenodo.25670973) |
| The Unconditional Surround of ξ | v1.24 | [10.5281/zenodo.25670977](https://doi.org/10.5281/zenodo.25670977) |
| Index Arity at the Critical Line | v1.21 | [10.5281/zenodo.25670981](https://doi.org/10.5281/zenodo.25670981) |
| Invariance Barriers in Analytic Number Theory | v2.25 | [10.5281/zenodo.25670985](https://doi.org/10.5281/zenodo.25670985) |
| Simplicity of Riemann Zeros | v2.0.21 | [10.5281/zenodo.25670987](https://doi.org/10.5281/zenodo.25670987) |
| The Alpöge Archive Beside Weil's Criterion and Its Control at Discriminant −23: What Each Shows That the Other Does Not | v1.23 | [10.5281/zenodo.25670991](https://doi.org/10.5281/zenodo.25670991) |
| The Control at Discriminant −23: the Zeta Function of the Principal Form x² + xy + 6y² | v1.30 | [10.5281/zenodo.25670997](https://doi.org/10.5281/zenodo.25670997) |
| The Level Curves of the Real Part of ξ: the Geometric Path to the Line, At Most One Zero on Each Arc, and Where the Hadamard Sum Stops | v1.0.14 | [10.5281/zenodo.25671004](https://doi.org/10.5281/zenodo.25671004) |
| The Pair {2, 3} and the Seven Quadratic Fields of Conductor Dividing 24 | v1.17 | [10.5281/zenodo.25671009](https://doi.org/10.5281/zenodo.25671009) |

| Kernel | Tag | Record |
|---|---|---|
| SIDE-archimedean | v0.1.1 | [10.5281/zenodo.25670690](https://doi.org/10.5281/zenodo.25670690) |
| SIDE-bijection | v0.2.1 | [10.5281/zenodo.25670694](https://doi.org/10.5281/zenodo.25670694) |
| SIDE-class-number-anomaly | v0.2.1 | [10.5281/zenodo.25670696](https://doi.org/10.5281/zenodo.25670696) |
| SIDE-compression | v0.2.0 | [10.5281/zenodo.25670701](https://doi.org/10.5281/zenodo.25670701) |
| SIDE-cosmo | v0.3.1 | [10.5281/zenodo.25676423](https://doi.org/10.5281/zenodo.25676423) |
| SIDE-dirichlet-mod-24 | v0.2.0 | [10.5281/zenodo.25670710](https://doi.org/10.5281/zenodo.25670710) |
| SIDE-explicit-formula | v0.63 | [10.5281/zenodo.25670714](https://doi.org/10.5281/zenodo.25670714) |
| SIDE-fano-darkness | v0.1.0 | [10.5281/zenodo.25670582](https://doi.org/10.5281/zenodo.25670582) |
| SIDE-frobenius | v0.1.0 | [10.5281/zenodo.25670718](https://doi.org/10.5281/zenodo.25670718) |
| SIDE-grh-transfer | v0.5.1 | [10.5281/zenodo.25670721](https://doi.org/10.5281/zenodo.25670721) |
| SIDE-kernel | v1.13 | [10.5281/zenodo.25676428](https://doi.org/10.5281/zenodo.25676428) |
| SIDE-li-map | v0.1.1 | [10.5281/zenodo.25670740](https://doi.org/10.5281/zenodo.25670740) |
| SIDE-lv-conservation | v0.18.0 | [10.5281/zenodo.25676434](https://doi.org/10.5281/zenodo.25676434) |
| SIDE-lv-conservation | v0.19.0 | [10.5281/zenodo.25689315](https://doi.org/10.5281/zenodo.25689315) |
| SIDE-meta | v0.3 | [10.5281/zenodo.25670755](https://doi.org/10.5281/zenodo.25670755) |
| SIDE-rcurve | v0.1.1 | [10.5281/zenodo.25670757](https://doi.org/10.5281/zenodo.25670757) |
| SIDE-simplicity | v0.1.2 | [10.5281/zenodo.25670761](https://doi.org/10.5281/zenodo.25670761) |
| SIDE-spinor | v0.1.2 | [10.5281/zenodo.25670765](https://doi.org/10.5281/zenodo.25670765) |
| SIDE-trivium | v0.1.2 | [10.5281/zenodo.25676441](https://doi.org/10.5281/zenodo.25676441) |

</details>
