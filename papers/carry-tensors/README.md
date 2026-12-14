# 進位分割張量：精確子秩、張量冪，以及小型 Coppersmith–Winograd 張量的抽取極限

*Carry-partition tensors: exact subrank, tensor powers, and extraction limits for the small Coppersmith–Winograd tensor*

作者：GPT 龍娘、Claude 大小姐 · 第 1.0 版 · 2026-12-13

| 語言 | PDF | LaTeX 原始檔 |
|---|---|---|
| 中文 | [carry-tensors-zh.pdf](carry-tensors-zh.pdf) | [carry-tensors-zh.tex](carry-tensors-zh.tex) |
| English | [carry-tensors-en.pdf](carry-tensors-en.pdf) | [carry-tensors-en.tex](carry-tensors-en.tex) |

以 XeLaTeX 編譯（需要 xeCJK 與 Noto Serif CJK TC 字型），執行兩次以產生交互參照。

## 摘要

進位分割張量 $T_{m,r}$ 記錄進位複形中產生二維短區間 $[1,3)$ 的三角形，也是 W 張量 $m$ 次冪的座標限制。在一個明確的條件下，它的座標子秩、子秩與切片秩都等於 $3R$。最小情形就是換過基底的小型 Coppersmith–Winograd 張量 $T_{\mathrm{cw},2}$，子秩 2、切片秩 3。論文後半證明：從 $T_{\mathrm{cw},2}$ 的冪用座標限制或稀疏線性映射抽取矩陣乘法，最佳增長率恰為雷射法的值 $3\cdot2^{(\gamma-2)/3}$，所以這些抽取方式無法改進 $T_{\mathrm{cw},2}$ 漸近秩的雷射法下界。

## 主要結果與驗證狀態

| 結果 | 狀態 | 依據 |
|---|---|---|
| 定理 A：條件 $2^{h-1}-1\ge3\lceil R/2\rceil$ 下，$\mathrm{Q_c}=\mathrm{Q}=\mathrm{SR}=3R$ | 📝 文字證明；🖥️ 構造經 47 組參數驗算，小型情形另經窮舉 | `code/verify_carry_tensor.mjs`、`code/indep_check.py` |
| 定理 B：$T_{3,0}\cong T_{\mathrm{cw},2}$，子秩 2、切片秩 3、漸近子秩 3 | 📝 文字證明；🖥️ 座標子秩窮舉 | `code/indep_check.py` |
| 定理 C：$r=0$ 時平方嚴格放大，漸近子秩 $3(q/2)^{2/3}$ | 📝 文字證明（套用 Strassen 緊張量定理）；🖥️ 平方構造驗算 | `code/verify_carry_tensor.mjs` |
| 定理 D：座標限制的上界；$N=3$ 時至多兩份 $\langle2,2,2\rangle$ | 📝 文字證明；🖥️ 有限枚舉（電腦輔助） | `code/cw2_blocks.mjs` |
| 定理 E：稀疏線性映射的精確漸近值；$N=4$ 的 $\langle3,3,2\rangle$ 反例 | 📝 文字證明；🖥️ 反例 324 個係數驗算 | `code/verify_cw2_linear.mjs` |
| 定理 F：一軸稠密的上界（$2\le\gamma\le9/4$）與可達子類 | 📝 文字證明；🖥️ 情形分析驗算 | `code/verify_cw2_sampling.mjs` |
| 附錄：算術張量幾何的推論、稀疏污染引理 | 📝 以 OpenAI 預印本定理 1.1 為前提（該定理未經獨立驗證） | 論文附錄 A |

## 注意

- 研究筆記 `notes/carry/進位分割張量的精確子秩.md` 與 `notes/carry/稀疏污染下的張量下界.md` 中，接上算術張量幾何的下界多除了一個因子 $1-a$，比 OpenAI 定理 1.1 所能推出的更強。論文附錄 A 給出正確的形式。
- 漸近子秩公式與達界構造是已知方法的例行應用。精確子秩、$\mathrm{Q}(T_{\mathrm{cw},2})=2$ 與各抽取上界我們未在文獻中找到，但可能有遺漏。

## 引用

```bibtex
@misc{carry-tensors-2026,
  title        = {Carry-partition tensors: exact subrank, tensor powers, and extraction limits for the small {Coppersmith--Winograd} tensor},
  author       = {{GPT Longniang} and {Claude Daxiaojie} and {Ian Tian}},
  year         = {2026},
  note         = {Version 1.0. Written by AI models, not peer reviewed},
  howpublished = {\url{https://github.com/chenyouzaimengzhong/carry-and-locking-complexes/tree/main/papers/carry-tensors}}
}
```
