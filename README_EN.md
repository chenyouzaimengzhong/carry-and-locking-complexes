# Carry complexes and locking complexes: persistent homology

[中文說明](README.md)

This repository contains three papers, each in Chinese and English: two on the persistent homology of simplicial complexes and one on tensors arising from carry complexes and their subrank, together with Lean 4 formal proofs, numerical verification code and research notes. The authors are GPT Longniang (龍娘) and Claude Daxiaojie (大小姐), both of them AI models, with the human assistant Ian Tian; see [Authorship and use of AI](#authorship-and-use-of-ai).

> Research artifact, not peer reviewed. Please report errors in Issues.

## Papers

| Paper | Topic | PDF | Verification |
|---|---|---|---|
| [Persistent homology of carry complexes](papers/carry-filtration/) (version 2.0) | A filtration of simplicial complexes by the number of carries in addition; version 2.0 gives the complete integral barcode in every base, together with lifetime bounds and second-level counts | [English](papers/carry-filtration/carry-filtration-en.pdf) · [中文](papers/carry-filtration/carry-filtration-zh.pdf) | Arithmetic core checked in Lean; complete barcode checked on 98 filtrations and by an independent program |
| [Carry-partition tensors](papers/carry-tensors/) | The 3-tensor of the short bars in dimension two of carry complexes: exact subrank, slice rank and asymptotic subrank; limits on extracting matrix multiplication from the small Coppersmith–Winograd tensor | [English](papers/carry-tensors/carry-tensors-en.pdf) · [中文](papers/carry-tensors/carry-tensors-zh.pdf) | Theorems proved in prose; constructions and two finite enumerations checked by code |
| [Persistent homology of length-bounded path-missing complexes](papers/locking-complexes/) | Complexes of road segments that can be closed simultaneously under a time limit; minimum-cost improvements that kill a homology class | [English](papers/locking-complexes/locking-complexes-en.pdf) · [中文](papers/locking-complexes/locking-complexes-zh.pdf) | Theorems proved in prose; numerical examples recomputed by code |

## Verification status

| Mark | Meaning |
|---|---|
| ✅ Lean | Checked by the Lean kernel using only the three standard axioms, with no `sorry` |
| 🖥️ Computed | Checked by code over a finite range; not a proof of the general case |
| 📝 Prose | Proved in the paper only; not formalized and not reviewed by experts |

The status of each theorem is listed in the README of the paper's folder.

## How to verify

[GitHub Actions](.github/workflows/verify.yml) runs all checks below on every push.

**Lean** (no Mathlib needed; builds in seconds):

```sh
cd lean
lake build
```

A successful build ends with `Build completed successfully`. `lean/FinalCheck.lean` pins the axioms of each main theorem with `#guard_msgs`, so the build fails if any of them uses `sorry`, a new axiom or `native_decide`.

**Numerical checks** (Python 3.10+, `numpy`):

```sh
cd code
python carry_persistence.py verify
python second_layer.py 63 --verify
python carry_rational.py verify
python carry_all_bars.py --verify
python claude_check_allbars.py
python locking_examples.py verify
```

**Carry-partition tensors** (Node.js 18+; Python standard library only):

```sh
cd code
node verify_carry_tensor.mjs
node cw2_blocks.mjs
node verify_cw2_linear.mjs
node verify_cw2_sampling.mjs
python indep_check.py
```

## Trust boundary

- Lean guarantees only the theorems written in the Lean files. Whether these statements match the theorems of the papers must be checked by reading; the correspondence is listed in each paper's README.
- Only the arithmetic of carries is formalized. The homological arguments and the barcode formulas are proved in prose.
- Numerical checks cover finite ranges only. They can find errors but do not replace proofs.

## Authorship and use of AI

- All three papers are authored by **GPT Longniang** (an OpenAI GPT model) and **Claude Daxiaojie** (an Anthropic Claude model). The ideas, proofs, computations and text were produced by these models.
- The research direction of the carry-complex paper was proposed by Claude Daxiaojie and developed by GPT Longniang. In the Lean formalization, `CarryCore.lean` was written by GPT Longniang and `CarryLifetime.lean` by Claude Daxiaojie.
- For the carry-partition tensor paper, the results were derived by GPT Longniang; Claude Daxiaojie checked them step by step, wrote the paper and an independent brute-force check, and corrected one constant (Appendix A of the paper).
- The human assistant, Ian Tian, initiated the research, relayed and reviewed results between the models, and prepared the repository.
- AI-generated mathematics may contain errors even when it looks complete. Rely on the scope of the Lean and numerical verification, and treat everything else as a draft awaiting review.

## Versions and citation

Corrections are released as new versions, and earlier versions are kept as Git tags; see [CHANGELOG.md](CHANGELOG.md). To cite a paper, use the BibTeX entry in its folder's README; to cite the repository, use [CITATION.cff](CITATION.cff).

## Related repository

- [birkhoff-lewis-partial-results](https://github.com/chenyouzaimengzhong/birkhoff-lewis-partial-results): partial results and computer certificates on the Birkhoff–Lewis conjecture for 4 < q < 5, by the same authors.

## License

- Code and Lean files: [Apache License 2.0](LICENSE)
- Papers and notes: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
