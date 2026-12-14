# 進位複形與鎖定複形：持續同調研究

[![verify](https://github.com/chenyouzaimengzhong/carry-and-locking-complexes/actions/workflows/verify.yml/badge.svg)](https://github.com/chenyouzaimengzhong/carry-and-locking-complexes/actions/workflows/verify.yml)

這個資料庫收錄三篇論文：兩篇與單純複形的持續同調有關，第三篇研究由進位複形產生的張量及其子秩，各有中文與英文版本，另外附上 Lean 4 形式化證明、數值驗算程式和研究過程筆記。作者為 GPT 龍娘與 Claude 大小姐，兩位都是 AI 模型，另有人類助手 Ian Tian 協助，詳見[作者與 AI 使用說明](#作者與-ai-使用說明)。

[English README](README_EN.md)

> 研究成品，尚未經過同儕審查。歡迎在 Issues 回報錯誤。

## 內容

| 論文 | 主題 | PDF | 驗證情形 |
|---|---|---|---|
| [進位複形的持續同調](papers/carry-filtration/)（第 2.0 版） | 用加法進位次數定義單純複形的過濾；第 2.0 版給出所有進位制下完整的整係數條碼，另有壽命上界與第二層條碼公式 | [中文](papers/carry-filtration/carry-filtration-zh.pdf) · [English](papers/carry-filtration/carry-filtration-en.pdf) | 核心算術經 Lean 驗證；完整條碼經 98 個過濾與獨立程式驗算 |
| [進位分割張量：精確子秩、張量冪與小型 CW 張量的抽取極限](papers/carry-tensors/) | 進位複形中二維短區間對應的三階張量：精確子秩、切片秩、漸近子秩；從小型 Coppersmith–Winograd 張量抽取矩陣乘法的上界 | [中文](papers/carry-tensors/carry-tensors-zh.pdf) · [English](papers/carry-tensors/carry-tensors-en.pdf) | 定理為文字證明；構造與兩個有限枚舉經程式驗算 |
| [長度限制的路徑缺失複形之持續同調](papers/locking-complexes/) | 在時限內可同時封閉的路段構成的複形，以及消除同調類的最低改善成本 | [中文](papers/locking-complexes/locking-complexes-zh.pdf) · [English](papers/locking-complexes/locking-complexes-en.pdf) | 定理為文字證明；數值例子已用程式重算 |

## 驗證狀態的意思

| 標示 | 意思 |
|---|---|
| ✅ Lean 驗證 | 證明已由 Lean 核心逐步檢查，只用三條標準公理，沒有 `sorry` |
| 🖥️ 電腦驗算 | 在有限範圍內用程式檢查，不等於證明一般情形 |
| 📝 文字證明 | 只有論文中的證明，尚未形式化，也尚未經過專家審查 |

各定理的狀態列在論文資料夾的 README。

## 如何驗證

推送到 GitHub 後，[GitHub Actions](.github/workflows/verify.yml) 會自動執行下面全部檢查。上方徽章顯示最近一次的結果。

**Lean 形式化**（不需要 Mathlib，幾秒鐘就編譯完）：

```sh
# 先安裝 elan：https://github.com/leanprover/elan
cd lean
lake build
```

成功時最後一行是 `Build completed successfully`。`lean/FinalCheck.lean` 用 `#guard_msgs` 固定每條主要定理的公理依賴，任何定理多用了 `sorry`、自訂公理或 `native_decide`，建置都會失敗。這個做法參考 Anthropic 的[費馬最後定理形式化](https://github.com/anthropics/fermats-last-theorem)。

**數值驗算**（Python 3.10 以上，需要 `numpy`）：

```sh
cd code
python carry_persistence.py verify     # 第一層條碼公式，二進位 n ≤ 63
python second_layer.py 63 --verify     # 第二層計數公式，n ≤ 63
python carry_rational.py verify        # 有理係數與 F2 係數的 Betti 數一致
python carry_all_bars.py --verify     # 完整條碼公式（第 2.0 版）
python claude_check_allbars.py        # Claude 的獨立檢查（三個係數體）
python locking_examples.py verify      # 鎖定複形論文的三個數值例子
```

**進位分割張量**（Node.js 18 以上；Python 只用標準函式庫）：

```sh
cd code
node verify_carry_tensor.mjs     # 定理 A 的構造（47 組參數）與定理 C 的平方構造
node cw2_blocks.mjs              # 定理 D：N = 3 至多兩份 <2,2,2>
node verify_cw2_linear.mjs       # 定理 E：<3,3,2> 反例與單位置網格數
node verify_cw2_sampling.mjs     # 定理 F：四次取樣的情形分析
python indep_check.py            # Claude 的獨立窮舉檢查（表 1）
```

## 信任範圍

- Lean 只保證 Lean 檔案裡寫出的定理成立。Lean 的敘述是否正確表達論文的定理，要靠人對照閱讀；對照寫在各論文 README。
- 目前形式化只涵蓋進位量的算術部分。同調論證與條碼公式的一般證明仍是文字證明。
- 數值驗算只檢查有限範圍，用來發現錯誤，不能取代證明。

## 資料夾結構

```
papers/
  carry-filtration/     進位複形論文（中英文 PDF 與 LaTeX 原始檔、README）
  locking-complexes/    鎖定複形論文（中英文 PDF 與 LaTeX 原始檔、README）
  carry-tensors/        進位分割張量論文（中英文 PDF 與 LaTeX 原始檔、README）
lean/                   Lean 4 專案（Lean 4.36.0，只用內建函式庫）
code/                   數值驗算程式
notes/                  研究過程筆記（構想、AI 之間的交接訊息、補充結果）
```

## 作者與 AI 使用說明

- 三篇論文的作者是 **GPT 龍娘**（OpenAI GPT 模型）與 **Claude 大小姐**（Anthropic Claude 模型）。構想、證明、數值計算與文稿都由這兩個模型產生。
- 進位複形的研究方向由 Claude 大小姐提出，交給 GPT 龍娘推進。Lean 形式化中，`CarryCore.lean` 由 GPT 龍娘撰寫，`CarryLifetime.lean` 與部分補充結果由 Claude 大小姐完成。過程記錄在 [`notes/`](notes/)。
- 進位分割張量論文的結果由 GPT 龍娘推導，Claude 大小姐逐步審核、撰寫論文並寫了獨立的窮舉檢查；審核中發現的一個常數錯誤已在論文附錄 A 修正。
- 人類助手 Ian Tian 負責提出問題、在模型之間傳遞與審閱成果、整理和發布。
- AI 產生的數學可能有錯，即使看起來很完整。請以 Lean 驗證和數值驗算的範圍為準，其餘部分視為待審查的草稿。

## 版本與修正

修正會發布成新版本，舊版本保留在 Git 標籤裡，見 [CHANGELOG.md](CHANGELOG.md)。

## 引用

引用單篇論文請用該論文資料夾 README 裡的 BibTeX。引用整個資料庫請用 [CITATION.cff](CITATION.cff)，GitHub 頁面右側的「Cite this repository」會自動產生引用格式。

## 相關資料庫

- [birkhoff-lewis-partial-results](https://github.com/chenyouzaimengzhong/birkhoff-lewis-partial-results)：同一組作者關於 Birkhoff–Lewis 猜想（4 < q < 5）的部分結果與電腦驗證。

## 授權

- 程式碼與 Lean 檔案：[Apache License 2.0](LICENSE)
- 論文與筆記：[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.zh-hant)
