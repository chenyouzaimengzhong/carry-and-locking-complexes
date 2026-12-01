import CarryCore

set_option warningAsError true

/-!
# Uniform lifetime bound for carry filtrations

Extends `CarryCore`. Proves the arithmetic core of the uniform lifetime bound
`K_k → K_{k + R_p(k)}` in the draft *進位複形的持續同調*.
-/

namespace CarryCore

/-! ## Uniform lifetime bound

Adjoining `p ^ m` to summands below `p ^ (m + 1)`. If this creates `r` new
carries, the original total carry is already at least
`lifeBase p r = Σ_{i=1}^{r-1} (p ^ i - 1)`.
-/

/-- `lifeBase p r = Σ_{i=1}^{r-1} (p ^ i - 1)`. -/
def lifeBase (p : Nat) : Nat → Nat
  | 0 => 0
  | r + 1 => lifeBase p r + (p ^ r - 1)

/-- New carries in columns `1, …, t` when `a` is adjoined to summands with sum `N`. -/
def extraThrough (p a N : Nat) : Nat → Nat
  | 0 => 0
  | j + 1 => extraThrough p a N j +
      (if p ^ (j + 1) ≤ a % p ^ (j + 1) + N % p ^ (j + 1) then 1 else 0)

/-- `quotSum p m N s = Σ_{i=1}^{s} N / p ^ (m + i)`. -/
def quotSum (p m N : Nat) : Nat → Nat
  | 0 => 0
  | s + 1 => quotSum p m N s + N / p ^ (m + s + 1)

theorem carryThrough_cons {p : Nat} (hp : 0 < p) (a : Nat) (xs : List Nat) (t : Nat) :
    carryThrough p (a :: xs) t = carryThrough p xs t + extraThrough p a xs.sum t := by
  induction t with
  | zero => rfl
  | succ t ih =>
    rw [carryThrough, carryThrough, extraThrough, ih, carryAt_cons hp]
    omega

theorem carryThrough_mono (p : Nat) (xs : List Nat) {s t : Nat} (h : s ≤ t) :
    carryThrough p xs s ≤ carryThrough p xs t := by
  induction h with
  | refl => exact Nat.le_refl _
  | step _ ih => exact Nat.le_trans ih (by simp [carryThrough])

/-- The total carry after adjoining `a` is the old total plus the new carries. -/
theorem carryCount_cons {p : Nat} (hp : 1 < p) (a : Nat) (xs : List Nat) :
    carryCount p (a :: xs) = carryCount p xs + extraThrough p a xs.sum ((a :: xs).sum) := by
  have hnew : (a :: xs).sum < p ^ ((a :: xs).sum + 1) :=
    Nat.lt_of_lt_of_le (Nat.lt_pow_self hp) (Nat.pow_le_pow_right (by omega) (Nat.le_succ _))
  have hold : xs.sum < p ^ ((a :: xs).sum + 1) :=
    Nat.lt_of_le_of_lt (by simp) hnew
  rw [carryCount_eq_through_of_sum_lt hp hnew, carryCount_eq_through_of_sum_lt hp hold,
    carryThrough_cons (by omega)]

private theorem not_new_carry_of_le {p m j N : Nat} (hp : 0 < p) (h : j ≤ m) :
    ¬ (p ^ j ≤ p ^ m % p ^ j + N % p ^ j) := by
  rw [Nat.mod_eq_zero_of_dvd (Nat.pow_dvd_pow p h), Nat.zero_add]
  exact Nat.not_le_of_lt (Nat.mod_lt N (Nat.pow_pos hp))

/-- A new carry into column `j + 1` forces a new carry into column `j`, for `j > m`. -/
private theorem new_carry_step {p m j N : Nat} (hp : 1 < p) (hj : m < j)
    (h : p ^ (j + 1) ≤ p ^ m % p ^ (j + 1) + N % p ^ (j + 1)) :
    p ^ j ≤ p ^ m % p ^ j + N % p ^ j := by
  have hmj : p ^ m < p ^ j := Nat.pow_lt_pow_right hp hj
  have hmj1 : p ^ m < p ^ (j + 1) := Nat.lt_trans hmj (Nat.pow_lt_pow_succ hp)
  rw [Nat.mod_eq_of_lt hmj1] at h
  rw [Nat.mod_eq_of_lt hmj]
  have hs : N % p ^ (j + 1) % p ^ j = N % p ^ j :=
    Nat.mod_mod_of_dvd N (Nat.pow_dvd_pow p (Nat.le_succ j))
  have hdecomp := Nat.div_add_mod (N % p ^ (j + 1)) (p ^ j)
  have hq : N % p ^ (j + 1) / p ^ j < p := by
    apply (Nat.div_lt_iff_lt_mul (Nat.pow_pos (by omega))).mpr
    rw [Nat.mul_comm, ← Nat.pow_succ]
    exact Nat.mod_lt _ (Nat.pow_pos (by omega))
  have hpow : p ^ (j + 1) = p ^ j * p := by rw [Nat.pow_succ]
  have hmul : p ^ j * (N % p ^ (j + 1) / p ^ j) + p ^ j ≤ p ^ j * p := by
    rw [← Nat.mul_succ]
    exact Nat.mul_le_mul_left _ hq
  rw [hs] at hdecomp
  omega

private theorem extraThrough_le {p m N : Nat} (hp : 0 < p) (t : Nat) :
    extraThrough p (p ^ m) N t ≤ t - m := by
  induction t with
  | zero => simp [extraThrough]
  | succ t ih =>
    rw [extraThrough]
    by_cases h : p ^ (t + 1) ≤ p ^ m % p ^ (t + 1) + N % p ^ (t + 1)
    · simp only [h, ↓reduceIte]
      have : m < t + 1 := Nat.lt_of_not_le (fun hc => not_new_carry_of_le hp hc h)
      omega
    · simp only [h, ↓reduceIte]
      omega

private theorem new_carry_down {p m N k : Nat} (hp : 1 < p) (hk : m < k) (d : Nat) :
    p ^ (k + d) ≤ p ^ m % p ^ (k + d) + N % p ^ (k + d) →
      p ^ k ≤ p ^ m % p ^ k + N % p ^ k := by
  induction d with
  | zero => exact id
  | succ d ih =>
    intro h
    exact ih (new_carry_step hp (by omega) h)

/-- At least `r ≥ 1` new carries force a new carry into column `m + r`. -/
private theorem new_carry_of_le_extra {p m N : Nat} (hp : 1 < p) (t : Nat) :
    ∀ r, r ≤ extraThrough p (p ^ m) N t → 0 < r →
      p ^ (m + r) ≤ p ^ m % p ^ (m + r) + N % p ^ (m + r) := by
  induction t with
  | zero =>
    intro r hr hr0
    simp [extraThrough] at hr
    omega
  | succ t ih =>
    intro r hr hr0
    rw [extraThrough] at hr
    by_cases h : p ^ (t + 1) ≤ p ^ m % p ^ (t + 1) + N % p ^ (t + 1)
    · simp only [h, ↓reduceIte] at hr
      have hmt : m < t + 1 :=
        Nat.lt_of_not_le (fun hc => not_new_carry_of_le (by omega) hc h)
      have hle := extraThrough_le (m := m) (N := N) (by omega : 0 < p) t
      have hd : t + 1 = m + r + (t + 1 - (m + r)) := by omega
      rw [hd] at h
      exact new_carry_down hp (by omega) _ h
    · simp only [h, ↓reduceIte, Nat.add_zero] at hr
      exact ih r hr hr0

private theorem quotSum_le_carryThrough {p m : Nat} {xs : List Nat}
    (hp : 0 < p) (hxs : ∀ x ∈ xs, x < p ^ (m + 1)) (s : Nat) :
    quotSum p m xs.sum s ≤ carryThrough p xs (m + s) := by
  induction s with
  | zero => simp [quotSum]
  | succ s ih =>
    have hlt : ∀ x ∈ xs, x < p ^ (m + s + 1) := fun x hx =>
      Nat.lt_of_lt_of_le (hxs x hx) (Nat.pow_le_pow_right hp (by omega))
    show quotSum p m xs.sum s + xs.sum / p ^ (m + s + 1) ≤
      carryThrough p xs (m + s) + carryAt p xs (m + s + 1)
    rw [carryAt_eq_quotient_of_summands_lt hlt]
    omega

private theorem quotSum_succ_left (p m N s : Nat) :
    quotSum p m N (s + 1) = N / p ^ (m + 1) + quotSum p (m + 1) N s := by
  induction s with
  | zero => simp [quotSum]
  | succ s ih =>
    rw [quotSum, ih, quotSum, show m + 1 + s + 1 = m + (s + 1) + 1 by omega]
    omega

private theorem lifeBase_le_quotSum {p : Nat} (hp : 1 < p) (N : Nat) (s : Nat) :
    ∀ m, p ^ (m + s + 1) ≤ N + p ^ m → lifeBase p (s + 1) ≤ quotSum p m N s := by
  induction s with
  | zero => intro m _; simp [lifeBase, quotSum]
  | succ s ih =>
    intro m h
    have hm : p ^ m ≤ p ^ (m + 1) := Nat.pow_le_pow_right (by omega) (by omega)
    have h' : p ^ (m + 1 + s + 1) ≤ N + p ^ (m + 1) := by
      rw [show m + 1 + s + 1 = m + (s + 1) + 1 by omega]
      omega
    have hih := ih (m + 1) h'
    have hfirst : p ^ (s + 1) - 1 ≤ N / p ^ (m + 1) := by
      apply (Nat.le_div_iff_mul_le (Nat.pow_pos (by omega))).mpr
      have hsplit : p ^ (m + (s + 1) + 1) = p ^ (s + 1) * p ^ (m + 1) := by
        rw [← Nat.pow_add]
        congr 1
        omega
      rw [Nat.sub_mul, Nat.one_mul]
      omega
    rw [quotSum_succ_left, lifeBase]
    omega

/-- **Uniform lifetime bound, arithmetic core.** If every summand is below
`p ^ (m + 1)` and adjoining `p ^ m` creates `r` new carries, then the original
total carry is at least `lifeBase p r`. -/
theorem lifeBase_le_carryCount {p m : Nat} {xs : List Nat} (hp : 1 < p)
    (hxs : ∀ x ∈ xs, x < p ^ (m + 1)) :
    lifeBase p (carryCount p (p ^ m :: xs) - carryCount p xs) ≤ carryCount p xs := by
  rw [carryCount_cons hp]
  generalize hr : extraThrough p (p ^ m) xs.sum (p ^ m :: xs).sum = r
  rw [Nat.add_sub_cancel_left]
  cases r with
  | zero => simp [lifeBase]
  | succ s =>
    have hind := new_carry_of_le_extra (m := m) (N := xs.sum) hp ((p ^ m :: xs).sum)
      (s + 1) (by omega) (by omega)
    have hmr : p ^ m < p ^ (m + (s + 1)) := Nat.pow_lt_pow_right hp (by omega)
    rw [Nat.mod_eq_of_lt hmr] at hind
    have hmod := Nat.mod_le xs.sum (p ^ (m + (s + 1)))
    have hbound : p ^ (m + s + 1) ≤ xs.sum + p ^ m := by
      rw [show m + s + 1 = m + (s + 1) by omega]
      omega
    have hq := lifeBase_le_quotSum hp xs.sum s m hbound
    have hc := quotSum_le_carryThrough (by omega) hxs s
    have hbig : xs.sum < p ^ (m + s + xs.sum + 1) :=
      Nat.lt_of_lt_of_le (Nat.lt_pow_self hp) (Nat.pow_le_pow_right (by omega) (by omega))
    rw [carryCount_eq_through_of_sum_lt hp hbig]
    exact Nat.le_trans hq (Nat.le_trans hc (carryThrough_mono p xs (by omega)))

theorem lifeBase_mono (p : Nat) {r s : Nat} (h : r ≤ s) : lifeBase p r ≤ lifeBase p s := by
  induction h with
  | refl => exact Nat.le_refl _
  | step _ ih => exact Nat.le_trans ih (by simp [lifeBase])

/-- **Uniform lifetime bound.** If the original total carry is at most `k` and
`k < lifeBase p r`, then adjoining `p ^ m` adds fewer than `r` carries. With
`r = R_p(k) + 1` this is the statement `K_k → K_{k + R_p(k)}` used in the draft. -/
theorem carryCount_cons_pow_lt {p m k r : Nat} {xs : List Nat} (hp : 1 < p)
    (hxs : ∀ x ∈ xs, x < p ^ (m + 1)) (hk : carryCount p xs ≤ k)
    (hr : k < lifeBase p r) :
    carryCount p (p ^ m :: xs) < carryCount p xs + r := by
  have h := lifeBase_le_carryCount (m := m) hp hxs
  have hlt : carryCount p (p ^ m :: xs) - carryCount p xs < r := by
    apply Nat.lt_of_not_le
    intro hc
    have := lifeBase_mono p hc
    omega
  omega

end CarryCore

#print axioms CarryCore.lifeBase_le_carryCount
#print axioms CarryCore.carryCount_cons_pow_lt
