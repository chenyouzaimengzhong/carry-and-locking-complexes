import CarryLifetime

/-!
# 公理檢查（FinalCheck）

`lake build` 會編譯這個檔案。每個 `#guard_msgs` 都固定了主要定理的公理依賴；
只要有定理多用了 `sorry`、自訂 `axiom` 或 `native_decide`（會出現 `sorryAx`、
自訂公理名或 `Lean.ofReduceBool`），輸出就會改變，建置因此失敗。

允許的公理只有 Lean 的三條標準公理：`propext`、`Classical.choice`、`Quot.sound`。
-/

/-- info: 'CarryCore.carryAt_eq_div_sum_mod' depends on axioms: [propext, Quot.sound] -/
#guard_msgs in
#print axioms CarryCore.carryAt_eq_div_sum_mod

/-- info: 'CarryCore.carryCount_eq_digitSums' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms CarryCore.carryCount_eq_digitSums

/-- info: 'CarryCore.carryCount_cons_pow_eq_of_summands_lt' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms CarryCore.carryCount_cons_pow_eq_of_summands_lt

/-- info: 'CarryCore.carryCount_cons_pow_le_add_one_of_summands_lt' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms CarryCore.carryCount_cons_pow_le_add_one_of_summands_lt

/-- info: 'CarryCore.lifeBase_le_carryCount' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms CarryCore.lifeBase_le_carryCount

/-- info: 'CarryCore.carryCount_cons_pow_lt' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms CarryCore.carryCount_cons_pow_lt

