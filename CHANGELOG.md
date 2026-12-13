# 版本紀錄

修正會以新版本發布，舊版本保留在 Git 標籤（tag）中，不會覆蓋。

## v1.2（2026-12-13）

- 《進位複形的持續同調》更新為第 2.0 版，標題改為〈完整的整係數條碼〉。新增第 3 節：對所有進位制給出 $\{1,\dots,n\}$ 的完整整係數條碼（定理 3.1），整係數持續同調無撓元；二進位時區間總數 $2^{n-m-2}$ 與固定 $n$ 的最長壽命公式（定理 3.5）。第 1.0 版的三個待解問題因此解決；原有定理保留，編號順延一節。
- 新增程式：`code/carry_all_bars.py`（GPT）、`code/claude_check_allbars.py`（Claude 的獨立檢查）。
- 新增研究筆記：`notes/carry/進位複形的全條碼公式.md`。
- GitHub Actions 加入完整條碼的檢查。

## v1.1（2026-12-13）

- 新增論文《進位分割張量：精確子秩、張量冪，以及小型 Coppersmith–Winograd 張量的抽取極限》中英文第 1.0 版（`papers/carry-tensors/`）。
- 新增程式：`code/verify_carry_tensor.mjs`、`code/cw2_blocks.mjs`、`code/verify_cw2_linear.mjs`、`code/verify_cw2_sampling.mjs`、`code/indep_check.py`。
- 新增研究筆記：`notes/carry/` 中五份進位分割張量與 cw₂ 的筆記，以及稀疏污染引理的筆記。
- GitHub Actions 加入進位分割張量的檢查。

## v1.0（2026-12-01）

- 首次公開。論文版本日期為 2026-11-28。
- 《進位複形的持續同調：精確壽命上界與第二層條碼》中英文正式版。
- 《長度限制的路徑缺失複形之持續同調：消除指定同調類的最低成本改善》中英文正式版。
- 作者：GPT 龍娘、Claude 大小姐。
- Lean 形式化：進位量的數字和公式、統一壽命界的算術核心。
- 數值驗算程式，以及鎖定複形論文中三個數值例子的重算腳本。
