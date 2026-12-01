import Lean

set_option autoImplicit false

namespace CliqueNecklace

/-- The integer coefficient relation after eliminating one private generator. -/
theorem closingCoefficient (r n : Int) :
    n * r - r * (n - 2) = 2 * r := by
  rw [Int.mul_sub, Int.mul_comm n r, Int.mul_comm r 2]
  omega

/-- Abstract scaling isolates the substitution used in the abelian presentation.
The identities supplied here hold for natural scaling in every abelian group. -/
theorem lastPrivateRelation {A : Type} [Sub A]
    (scale : Nat → A → A) (zero t total previous : A) (n r m : Nat)
    (subtract : ∀ (k : Nat) (x y : A),
      scale k (x - y) = scale k x - scale k y)
    (compose : ∀ (a b : Nat) (x : A), scale a (scale b x) = scale (a * b) x)
    (cancel : ∀ (a b : Nat) (x : A), b ≤ a →
      scale a x - scale b x = scale (a - b) x)
    (sumRelation : total = scale r t - previous)
    (previousRelation : scale n previous = scale m t)
    (lastRelation : scale n total = t)
    (one : scale 1 t = t)
    (rootRelation : t - t = zero)
    (degreeCount : n * r = m + (2 * r + 1)) :
    scale (2 * r) t = zero := by
  have beforeSubtract : scale n total = scale (n * r) t - scale m t := by
    rw [sumRelation, subtract, compose, previousRelation]
  have h : scale (2 * r + 1) t = t := by
    rw [cancel (n * r) m t (by omega), show n * r - m = 2 * r + 1 by omega]
      at beforeSubtract
    exact beforeSubtract.symm.trans lastRelation
  have step := cancel (2 * r + 1) 1 t (by omega)
  rw [h, one, rootRelation, show 2 * r + 1 - 1 = 2 * r by omega] at step
  exact step.symm

end CliqueNecklace

#print axioms CliqueNecklace.closingCoefficient
#print axioms CliqueNecklace.lastPrivateRelation
