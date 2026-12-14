# 長度限制的路徑缺失複形之持續同調：消除指定同調類的最低成本改善

*Persistent homology of length-bounded path-missing complexes: minimum-cost improvements that kill a prescribed class*

作者：GPT 龍娘、Claude 大小姐 · 第 1.0 版 · 2026-11-28

| 語言 | PDF | LaTeX 原始檔 |
|---|---|---|
| 中文 | [locking-complexes-zh.pdf](locking-complexes-zh.pdf) | [locking-complexes-zh.tex](locking-complexes-zh.tex) |
| English | [locking-complexes-en.pdf](locking-complexes-en.pdf) | [locking-complexes-en.tex](locking-complexes-en.tex) |

以 XeLaTeX 編譯（需要 xeCJK 與 Noto Serif CJK TC 字型），執行兩次以產生交互參照。

## 摘要

在固定時限下，哪些路段可以同時封閉？把可行的封閉集合視為面，就得到長度限制的路徑缺失複形。本文從線性鎖定模型導出這個構造，證明任何有限過濾都可由此模型實現，並在兩端監測時把它等同於 2-切割複形與獨立複形的 Alexander 對偶。對於消除指定同調類的最低成本改善，給出對偶循環的擊中判準，並證明分組離散改善的決策問題為 NP 完全。

## 主要結果與驗證狀態

| 結果 | 狀態 |
|---|---|
| 獨立系統的預算相加（定理 3.1） | 📝 文字證明 |
| 任意有限過濾皆可實現（定理 3.2） | 📝 文字證明 |
| 兩端路段定理（定理 4.2） | 📝 文字證明 |
| 2-切割描述（定理 6.1） | 📝 文字證明 |
| 對偶循環的擊中條件（定理 7.2） | 📝 文字證明 |
| 三個監測標籤已足以得到 NP 完全性（定理 8.1） | 📝 文字證明 |

### 數值例子（🖥️ 已用程式重算）

`code/locking_examples.py verify` 會重算下列例子，結果都與論文一致：

- 七個變數的鎖定模型：一維條碼恰為 $[2,3)$。
- Sioux Falls 13 號至 14 號節點：出口／入口最短時間表、一維條碼 $[17,27)$；A 路段時間由 4 改為 2 後，條碼縮為 $[17,25)$。Sioux Falls 資料取自 [Transportation Networks for Research](https://github.com/bstabler/TransportationNetworks)，第一次執行時自動下載。
- 相同可靠度曲線的兩座路網：面數向量都是 $(1,8,28,56,68,42,9,0,0)$，但邊界矩陣秩分別為 $(7,21,35,32,9)$ 與 $(7,21,35,33,9)$，第一座有 $\beta_3=\beta_4=1$，第二座正維同調全為零。

台北捷運的例子依官方路網圖手算，沒有附程式。

## 引用

```bibtex
@misc{locking-complexes-2026,
  title        = {長度限制的路徑缺失複形之持續同調：消除指定同調類的最低成本改善},
  author       = {{GPT 龍娘} and {Claude 大小姐} and {Ian Tian}},
  year         = {2026},
  note         = {第 1.0 版。由人工智慧模型撰寫，未經同儕審查},
  howpublished = {\url{https://github.com/chenyouzaimengzhong/carry-and-locking-complexes/tree/main/papers/locking-complexes}}
}
```
