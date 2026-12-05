/-!
# Euclid's enumeration of the regular convex polyhedra, as an instance of the exclusion template

q regular p-gons meet at each vertex. The interior angle of a regular p-gon is (1 - 2/p) * pi, and
q of them sum to less than 2 * pi exactly when (p - 2) * (q - 2) < 4. This file proves that the
condition has exactly five solutions with p, q >= 3, the Schlafli symbols of the five solids.

It states the arithmetic of Euclid's argument (Elements XIII). It does not construct a polyhedron
and does not define one.

Vanilla Lean 4, no imports. DRAFT, NOT COMPILED: written in the navigator's workspace on
29 November 2026; no toolchain was available there.
-/
namespace Euclid

/-- The vertex condition: at least three sides, at least three faces at a vertex, angle sum below a full turn. -/
def admissible (p q : Nat) : Prop := 3 ≤ p ∧ 3 ≤ q ∧ (p - 2) * (q - 2) < 4

/-- The five Schlafli symbols: tetrahedron, octahedron, cube, icosahedron, dodecahedron. -/
def solid (p q : Nat) : Prop :=
  (p = 3 ∧ q = 3) ∨ (p = 3 ∧ q = 4) ∨ (p = 4 ∧ q = 3) ∨ (p = 3 ∧ q = 5) ∨ (p = 5 ∧ q = 3)

/-- The search is bounded: an admissible pair has both entries at most 5. -/
theorem admissible_le_five {p q : Nat} (h : admissible p q) : p ≤ 5 ∧ q ≤ 5 := by
  obtain ⟨hp, hq, hlt⟩ := h
  constructor
  · apply Nat.le_of_not_lt
    intro hp6
    have h1 : 4 * 1 ≤ (p - 2) * (q - 2) := Nat.mul_le_mul (by omega) (by omega)
    omega
  · apply Nat.le_of_not_lt
    intro hq6
    have h1 : 1 * 4 ≤ (p - 2) * (q - 2) := Nat.mul_le_mul (by omega) (by omega)
    omega

/-- The list is complete and correct: the vertex condition holds exactly at the five symbols. -/
theorem admissible_iff_solid (p q : Nat) : admissible p q ↔ solid p q := by
  constructor
  · intro h
    obtain ⟨hp5, hq5⟩ := admissible_le_five h
    obtain ⟨hp, hq, hlt⟩ := h
    have hp' : p = 3 ∨ p = 4 ∨ p = 5 := by omega
    have hq' : q = 3 ∨ q = 4 ∨ q = 5 := by omega
    rcases hp' with rfl | rfl | rfl <;> rcases hq' with rfl | rfl | rfl <;>
      first
        | (unfold solid; decide)
        | (exfalso; revert hlt; decide)
  · intro h
    unfold solid at h
    rcases h with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;>
      (unfold admissible; decide)

/-- The exclusion, in the template's form: an admissible pair outside the list does not exist. -/
theorem no_sixth (p q : Nat) (h : admissible p q) (hne : ¬ solid p q) : False :=
  hne ((admissible_iff_solid p q).mp h)

end Euclid
