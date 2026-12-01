import Init

set_option warningAsError true

/-!
# Arithmetic of adding a power of the base

The carry entering column `j` is the quotient of the total by `p ^ j` minus
the sum of the individual quotients. Columns are numbered from zero.
-/

namespace CarryCore

/-- The carry entering column `j` in the base-`p` addition of `xs`. -/
def carryAt (p : Nat) (xs : List Nat) (j : Nat) : Nat :=
  xs.sum / p ^ j - (xs.map (fun x => x / p ^ j)).sum

/-- The sum of the carries entering columns 1 through `j`. -/
def carryThrough (p : Nat) (xs : List Nat) : Nat → Nat
  | 0 => 0
  | j + 1 => carryThrough p xs j + carryAt p xs (j + 1)

/-- The total carry. For `p ≥ 2`, every column above `xs.sum` has zero carry. -/
def carryCount (p : Nat) (xs : List Nat) : Nat :=
  carryThrough p xs xs.sum

private theorem sum_div_le_div_sum (xs : List Nat) (d : Nat) :
    (xs.map (fun x => x / d)).sum ≤ xs.sum / d := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    simp only [List.map_cons, List.sum_cons]
    exact Nat.le_trans (Nat.add_le_add_left ih _) Nat.div_add_div_le_add_div

private theorem sum_div_mod (xs : List Nat) (d : Nat) :
    xs.sum = d * (xs.map (fun x => x / d)).sum + (xs.map (fun x => x % d)).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    simp only [List.map_cons, List.sum_cons, Nat.mul_add]
    calc
      x + xs.sum = (d * (x / d) + x % d) +
          (d * (xs.map (fun y => y / d)).sum + (xs.map (fun y => y % d)).sum) := by
            rw [Nat.div_add_mod, ← ih]
      _ = d * (x / d) + d * (xs.map (fun y => y / d)).sum +
          (x % d + (xs.map (fun y => y % d)).sum) := by omega

/-- Each column's carry is exactly the quotient of the sum of the lower residues. -/
theorem carryAt_eq_div_sum_mod {p : Nat} (hp : 0 < p) (xs : List Nat) (j : Nat) :
    carryAt p xs j = (xs.map (fun x => x % p ^ j)).sum / p ^ j := by
  have hquot := congrArg (fun x => x / p ^ j) (sum_div_mod xs (p ^ j))
  rw [Nat.mul_add_div (Nat.pow_pos hp)] at hquot
  unfold carryAt
  rw [hquot, Nat.add_sub_cancel_left]

private theorem carryAt_zero_of_sum_lt {p j : Nat} {xs : List Nat}
    (h : xs.sum < p ^ j) : carryAt p xs j = 0 := by
  simp [carryAt, Nat.div_eq_of_lt h]

private theorem carryThrough_eq_of_le_of_sum_lt {p j t : Nat} {xs : List Nat}
    (hp : 0 < p) (h : j ≤ t) (hs : xs.sum < p ^ (j + 1)) :
    carryThrough p xs t = carryThrough p xs j := by
  induction h with
  | refl => rfl
  | @step t h ih =>
    have hpow : p ^ (j + 1) ≤ p ^ (t + 1) :=
      Nat.pow_le_pow_right hp (Nat.succ_le_succ h)
    rw [carryThrough, ih, carryAt_zero_of_sum_lt (Nat.lt_of_lt_of_le hs hpow), Nat.add_zero]

/-- Any column cutoff with zero carries beyond it gives the same total carry. -/
theorem carryCount_eq_through_of_sum_lt {p t : Nat} {xs : List Nat}
    (hp : 1 < p) (hs : xs.sum < p ^ (t + 1)) :
    carryCount p xs = carryThrough p xs t := by
  unfold carryCount
  rcases Nat.le_total t xs.sum with h | h
  · exact carryThrough_eq_of_le_of_sum_lt (by omega) h hs
  · symm
    apply carryThrough_eq_of_le_of_sum_lt (by omega) h
    exact Nat.lt_of_lt_of_le (Nat.lt_pow_self hp) (Nat.pow_le_pow_right (by omega) (by omega))

private theorem carryAt_le_through {p j t : Nat} {xs : List Nat}
    (hj : 0 < j) (h : j ≤ t) : carryAt p xs j ≤ carryThrough p xs t := by
  induction h with
  | refl =>
    cases j with
    | zero => omega
    | succ j => simp [carryThrough]
  | @step t h ih =>
    exact Nat.le_trans ih (by simp [carryThrough])

/-- The carry into any column is bounded by the total carry. -/
theorem carryAt_le_carryCount {p : Nat} (hp : 1 < p) (xs : List Nat) (j : Nat) :
    carryAt p xs j ≤ carryCount p xs := by
  cases j with
  | zero => simp [carryAt]
  | succ j =>
    by_cases h : j + 1 ≤ xs.sum
    · exact carryAt_le_through (by omega) h
    · rw [carryAt_zero_of_sum_lt
        (Nat.lt_of_lt_of_le (Nat.lt_pow_self hp) (Nat.pow_le_pow_right (by omega) (by omega)))]
      exact Nat.zero_le _

/-- If each summand is below a column's place value, its carry is the total quotient. -/
theorem carryAt_eq_quotient_of_summands_lt {p j : Nat} {xs : List Nat}
    (h : ∀ x ∈ xs, x < p ^ j) : carryAt p xs j = xs.sum / p ^ j := by
  have hsum : (xs.map (fun x => x / p ^ j)).sum = 0 := by
    apply List.sum_eq_zero_iff_forall_eq_nat.mpr
    intro y hy
    obtain ⟨x, hx, rfl⟩ := List.mem_map.mp hy
    exact Nat.div_eq_of_lt (h x hx)
  simp [carryAt, hsum]

/-- The extra carry into a column when adjoining `a` is the carry from adding
`a` to the old sum in that column. -/
theorem carryAt_cons {p : Nat} (hp : 0 < p) (a : Nat) (xs : List Nat) (j : Nat) :
    carryAt p (a :: xs) j = carryAt p xs j +
      (if p ^ j ≤ a % p ^ j + xs.sum % p ^ j then 1 else 0) := by
  have h := sum_div_le_div_sum xs (p ^ j)
  simp only [carryAt, List.sum_cons, List.map_cons, Nat.add_div (Nat.pow_pos hp)]
  omega

private theorem carryAt_cons_pow_below {p m j : Nat} (hp : 0 < p) (xs : List Nat)
    (h : j ≤ m) : carryAt p (p ^ m :: xs) j = carryAt p xs j := by
  rw [carryAt_cons hp, Nat.mod_eq_zero_of_dvd (Nat.pow_dvd_pow p h), Nat.zero_add]
  simp [Nat.not_le_of_lt (Nat.mod_lt xs.sum (Nat.pow_pos hp))]

private theorem carryThrough_cons_pow_below {p m t : Nat} (hp : 0 < p) (xs : List Nat)
    (h : t ≤ m) : carryThrough p (p ^ m :: xs) t = carryThrough p xs t := by
  induction t with
  | zero => rfl
  | succ t ih =>
    rw [carryThrough, carryThrough, ih (by omega), carryAt_cons_pow_below hp xs h]

private theorem sum_lt_of_quotient_le {p t n : Nat} (hp : 1 < p)
    (hq : n / p ^ t ≤ p - 2) : n < (p - 1) * p ^ t := by
  apply (Nat.div_lt_iff_lt_mul (Nat.pow_pos (by omega))).mp
  omega

private theorem add_sub_one_mul_eq {p : Nat} (hp : 0 < p) (n : Nat) :
    n + (p - 1) * n = p * n := calc
  _ = (1 + (p - 1)) * n := by simp [Nat.add_mul]
  _ = _ := by rw [show 1 + (p - 1) = p by omega]

private theorem pow_add_sub_one_mul_pow {p t : Nat} (hp : 1 < p) :
    p ^ t + (p - 1) * p ^ t = p ^ (t + 1) := by
  rw [add_sub_one_mul_eq (by omega), Nat.pow_succ']

/-- If the old total divided by `p ^ (m + 1)` is at most `p - 2`,
adding `p ^ m` increases the total carry by either zero or one. The increment
is one exactly when the lower residues at column `m + 1` cross its place value. -/
theorem carryCount_cons_pow_eq {p m : Nat} (hp : 1 < p) (xs : List Nat)
    (hq : xs.sum / p ^ (m + 1) ≤ p - 2) :
    carryCount p (p ^ m :: xs) = carryCount p xs +
      (if p ^ (m + 1) ≤ p ^ m + xs.sum % p ^ (m + 1) then 1 else 0) := by
  have hm : p ^ m < p ^ (m + 1) := Nat.pow_lt_pow_succ hp
  have hnew : (p ^ m :: xs).sum < p ^ (m + 1 + 1) := calc
    _ < p ^ (m + 1) + (p - 1) * p ^ (m + 1) :=
      Nat.add_lt_add hm (sum_lt_of_quotient_le hp hq)
    _ = p ^ (m + 1 + 1) := pow_add_sub_one_mul_pow hp
  have hold : xs.sum < p ^ (m + 1 + 1) :=
    Nat.lt_of_le_of_lt (by simp) hnew
  rw [carryCount_eq_through_of_sum_lt hp hnew, carryCount_eq_through_of_sum_lt hp hold]
  rw [carryThrough, carryThrough, carryThrough_cons_pow_below (by omega) xs (Nat.le_refl _)]
  rw [carryAt_cons (by omega), Nat.mod_eq_of_lt hm, Nat.add_assoc]

/-- If each original summand is below `p ^ (m + 1)` and the initial total
carry is at most `p - 2`, adding `p ^ m` adds at most one unit of carry. -/
theorem carryCount_cons_pow_le_add_one_of_summands_lt {p m : Nat} {xs : List Nat}
    (hp : 1 < p) (hxs : ∀ x ∈ xs, x < p ^ (m + 1)) (hk : carryCount p xs ≤ p - 2) :
    carryCount p (p ^ m :: xs) ≤ carryCount p xs + 1 := by
  have hcolumn := carryAt_le_carryCount hp xs (m + 1)
  rw [carryAt_eq_quotient_of_summands_lt hxs] at hcolumn
  rw [carryCount_cons_pow_eq hp xs (Nat.le_trans hcolumn hk)]
  split <;> omega

/-- If each original summand is below `p ^ m`, the same carry budget ensures
that adding `p ^ m` leaves the total carry unchanged. -/
theorem carryCount_cons_pow_eq_of_summands_lt {p m : Nat} {xs : List Nat}
    (hp : 1 < p) (hxs : ∀ x ∈ xs, x < p ^ m) (hk : carryCount p xs ≤ p - 2) :
    carryCount p (p ^ m :: xs) = carryCount p xs := by
  have hcolumn := carryAt_le_carryCount hp xs m
  rw [carryAt_eq_quotient_of_summands_lt hxs] at hcolumn
  have hnew : (p ^ m :: xs).sum < p ^ (m + 1) := calc
    _ < p ^ m + (p - 1) * p ^ m :=
      Nat.add_lt_add_left (sum_lt_of_quotient_le hp (Nat.le_trans hcolumn hk)) _
    _ = p ^ (m + 1) := pow_add_sub_one_mul_pow hp
  have hold : xs.sum < p ^ (m + 1) :=
    Nat.lt_of_le_of_lt (by simp) hnew
  rw [carryCount_eq_through_of_sum_lt hp hnew, carryCount_eq_through_of_sum_lt hp hold]
  exact carryThrough_cons_pow_below (by omega) xs (Nat.le_refl _)

private theorem sum_map_add (xs : List Nat) (f g : Nat → Nat) :
    (xs.map (fun x => f x + g x)).sum = (xs.map f).sum + (xs.map g).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    simp only [List.map_cons, List.sum_cons, ih]
    omega

/-- The digit in zero-indexed column `j` of `n`. -/
def digitAt (p n j : Nat) : Nat := n / p ^ j % p

/-- The sum of the digits in columns 0 through `j - 1`. -/
def digitSumThrough (p n : Nat) : Nat → Nat
  | 0 => 0
  | j + 1 => digitSumThrough p n j + digitAt p n j

/-- The total base-`p` digit sum. For `p ≥ 2`, the first `n` digits suffice. -/
def digitSum (p n : Nat) : Nat := digitSumThrough p n n

/-- Column balance for ordinary long addition. -/
theorem digitAt_carryAt_balance (p : Nat) (xs : List Nat) (j : Nat) :
    (xs.map (fun x => digitAt p x j)).sum + carryAt p xs j =
      digitAt p xs.sum j + p * carryAt p xs (j + 1) := by
  have hxs := sum_div_mod (xs.map (fun x => x / p ^ j)) p
  simp only [List.map_map] at hxs
  change (xs.map (fun x => x / p ^ j)).sum =
    p * (xs.map (fun x => x / p ^ j / p)).sum +
      (xs.map (fun x => x / p ^ j % p)).sum at hxs
  simp only [Nat.div_div_eq_div_mul, ← Nat.pow_succ] at hxs
  have htotal := Nat.div_add_mod (xs.sum / p ^ j) p
  rw [Nat.div_div_eq_div_mul, ← Nat.pow_succ] at htotal
  simp only [Nat.succ_eq_add_one] at hxs htotal
  have hprev := sum_div_le_div_sum xs (p ^ j)
  have hnext := Nat.mul_le_mul_left p (sum_div_le_div_sum xs (p ^ (j + 1)))
  unfold digitAt carryAt
  rw [Nat.mul_sub_left_distrib]
  omega

private theorem digitSumThrough_balance {p : Nat} (hp : 0 < p) (xs : List Nat) (j : Nat) :
    (xs.map (fun x => digitSumThrough p x j)).sum =
      digitSumThrough p xs.sum j + carryAt p xs j + (p - 1) * carryThrough p xs j := by
  induction j with
  | zero =>
    have hzero : (xs.map (fun _ => 0)).sum = 0 := by
      apply List.sum_eq_zero_iff_forall_eq_nat.mpr
      simp
    simp [digitSumThrough, carryAt, carryThrough, hzero]
  | succ j ih =>
    have hcolumn := digitAt_carryAt_balance p xs j
    simp only [digitSumThrough, carryThrough, sum_map_add, ih, Nat.mul_add]
    rw [← add_sub_one_mul_eq hp (carryAt p xs (j + 1))] at hcolumn
    omega

private theorem digitSumThrough_eq_of_le_of_lt {p n j t : Nat} (hp : 0 < p) (h : j ≤ t)
    (hn : n < p ^ j) : digitSumThrough p n t = digitSumThrough p n j := by
  induction h with
  | refl => rfl
  | @step t h ih =>
    have hz := Nat.div_eq_of_lt (Nat.lt_of_lt_of_le hn (Nat.pow_le_pow_right hp h))
    simp [digitSumThrough, digitAt, hz, ih]

private theorem le_sum_of_mem {x : Nat} {xs : List Nat} (hx : x ∈ xs) : x ≤ xs.sum := by
  induction xs with
  | nil => simp at hx
  | cons y xs ih =>
    simp only [List.mem_cons, List.sum_cons] at *
    rcases hx with rfl | hx
    · omega
    · have := ih hx
      omega

/-- The quotient formulation agrees with the digit-sum definition of total carry. -/
theorem carryCount_eq_digitSums {p : Nat} (hp : 1 < p) (xs : List Nat) :
    carryCount p xs = ((xs.map (digitSum p)).sum - digitSum p xs.sum) / (p - 1) := by
  have hmap : xs.map (fun x => digitSumThrough p x xs.sum) = xs.map (digitSum p) := by
    apply List.map_congr_left
    intro x hx
    exact digitSumThrough_eq_of_le_of_lt (by omega) (le_sum_of_mem hx) (Nat.lt_pow_self hp)
  have hbalance := digitSumThrough_balance (by omega : 0 < p) xs xs.sum
  rw [hmap, carryAt_zero_of_sum_lt (Nat.lt_pow_self hp), Nat.add_zero] at hbalance
  change (xs.map (digitSum p)).sum = digitSum p xs.sum + (p - 1) * carryCount p xs at hbalance
  rw [hbalance, Nat.add_sub_cancel_left, Nat.mul_div_cancel_left _ (by omega)]

end CarryCore

example :
    CarryCore.carryCount 2 [4, 1, 6] ≤ CarryCore.carryCount 2 [1, 6] + 1 := by
  exact CarryCore.carryCount_cons_pow_le_add_one_of_summands_lt
    (p := 2) (m := 2) (xs := [1, 6]) (by decide) (by decide) (by decide)
