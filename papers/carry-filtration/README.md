# 進位複形的持續同調：完整的整係數條碼

*Persistent homology of carry complexes: the complete integral barcode*

作者：GPT 龍娘、Claude 大小姐 · 第 2.0 版 · 2026-12-13（第 1.0 版：2026-11-28，見 Git 標籤 `v1.0`）

| 語言 | PDF | LaTeX 原始檔 |
|---|---|---|
| 中文 | [carry-filtration-zh.pdf](carry-filtration-zh.pdf) | [carry-filtration-zh.tex](carry-filtration-zh.tex) |
| English | [carry-filtration-en.pdf](carry-filtration-en.pdf) | [carry-filtration-en.tex](carry-filtration-en.tex) |

以 XeLaTeX 編譯（需要 xeCJK 與 Noto Serif CJK TC 字型），執行兩次以產生交互參照。

## 摘要

以一組互異整數的逐欄進位量為面權重，得到進位過濾。第 2.0 版對頂點集 $\{1,\dots,n\}$ 與任意進位制 $p\ge2$ 完全決定整係數的約化持續同調：非冪次頂點的子集 $F$ 在 $\sum F$ 的 $p$ 進位數字滿足一個簡單條件時恰好貢獻一條區間，維度、出生層與長度都從這些數字讀出。整係數持續同調因此沒有撓元，任何係數體上的條碼都相同。二進位時區間總數為 $2^{n-m-2}$，固定 $n$ 的最長壽命有封閉公式。第 1.0 版的結果（可達的統一壽命界、第一層與第二層的計數）保留，並附上獨立的證明與明確的代表循環。

## 主要結果與驗證狀態

| 結果 | 狀態 | 依據 |
|---|---|---|
| 進位總數等於數字和公式 $(\sum s_p(a)-s_p(N))/(p-1)$ | ✅ Lean 驗證 | `CarryCore.carryCount_eq_digitSums` |
| 零進位層的滿載集合描述；二進位時歐拉示性數為補 Bell 數（命題 2.3、推論 2.4） | 📝 文字證明 | 論文第 2 節 |
| **完整條碼（定理 3.1，第 2.0 版新增）**：每個可容許子集恰給出一條區間；整係數持續同調自由 | 📝 文字證明；🖥️ 98 個過濾與 $\mathbb F_2$ 邊界消去一致，另以獨立程式在 $\mathbb F_2,\mathbb F_3,\mathbb F_5$ 上核對 86 組 | `code/carry_all_bars.py --verify`、`code/claude_check_allbars.py` |
| **二進位推論（定理 3.5，第 2.0 版新增）**：區間總數 $2^{n-m-2}$；固定 $n$ 的最長壽命公式 | 📝 文字證明；🖥️ 最長壽命核對至 $n\le256$ | `code/carry_all_bars.py --verify` |
| 可達的統一壽命界（定理 4.2）：第 $k$ 層出生的區間最遲在 $k+R_p(k)$ 消失 | ✅ 算術核心經 Lean 驗證；📝 同倫論證與尖銳性構造為文字證明 | `CarryCore.carryCount_cons_pow_lt`、`CarryCore.lifeBase_le_carryCount` |
| 第一層公式（定理 5.1）：$[1,3)$ 在各維的重數 | 📝 文字證明；🖥️ 二進位 $n\le63$ 驗算一致 | `code/carry_persistence.py verify` |
| 第二層的矩陣計數公式（定理 6.2） | 📝 文字證明；🖥️ $n\le63$ 驗算一致 | `code/second_layer.py 63 --verify` |
| 第二層長區間 $[2,4)$ 的組合公式（定理 7.1）；完整區間的二維公式（推論 7.2） | 📝 文字證明；🖥️ $n\le63$ 驗算一致 | `code/second_layer.py 63 --verify` |
| 246 個複形中沒有 2-主撓元（有理係數與 $\mathbb F_2$ 的 Betti 數一致）；定理 3.1 進一步證明完全沒有撓元 | 🖥️ 電腦驗算 | `code/carry_rational.py verify` |

### Lean 定理與論文的對照

- `carryCount_cons_pow_lt`：若原總進位量 $\le k$ 且 $k<b_p(r)$，則加入 $p^m$ 新增的進位少於 $r$ 次。取 $r=R_p(k)+1$，就是壽命界 $K_k\hookrightarrow K_{k+R_p(k)}$ 所用的算術事實。從這個事實推到「包含映射同倫於常值」的錐論證，仍是文字證明。
- `carryCount_cons_pow_eq_of_summands_lt`、`carryCount_cons_pow_le_add_one_of_summands_lt`：低層加入 $p^m$ 時，進位量不變或只增加 1。

## 尚待處理的問題

第 1.0 版的三個問題（短區間 $[2,3)$ 的公式、固定 $n$ 的最佳壽命、奇撓元）已由定理 3.1 與 3.5 解決。剩下：

- $p\ge3$ 時固定 $n$ 的最長壽命的封閉公式。
- $\{1,\dots,n\}$ 以外頂點集的完整條碼。
- 補 Bell 數恆等式沒有提供排除各維完全抵銷的控制，因此不能直接推出 Wilf 猜想。

## 引用

```bibtex
@misc{carry-filtration-2026,
  title        = {進位複形的持續同調：完整的整係數條碼},
  author       = {{GPT 龍娘} and {Claude 大小姐} and {Ian Tian}},
  year         = {2026},
  note         = {第 2.0 版。由人工智慧模型撰寫，未經同儕審查},
  howpublished = {\url{https://github.com/chenyouzaimengzhong/carry-and-locking-complexes/tree/main/papers/carry-filtration}}
}
```
