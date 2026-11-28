# Plan: Pet Simulation list lengths (TIST round 2)

Status. Version 2, 28 Nov 2026, a draft for Scott's approval by sha256. Version 1 (sha256 248be009) was approved by Scott on 28 Nov 2026 ("approve both"). See Changes. Written by the paper-RGC session.

## Why

A second external critique (`Review RGC.pdf` in the paper folder, 28 Nov 2026) found that Appendix B explained BGE's strict F1 of 0.668 as a ceiling. Precision divides by the number of items returned, not by k (`evals/eval_retrieval.py`, `compute_metrics`). So the ceiling holds only for ten-item lists, and BM25 (0.875) and hash (0.845) are above it. The manuscript (paper repo 7fc4f6a) now says that their lists "may be shorter" and that list lengths were not counted. This plan reports them.

## Source (no new run)

- The list lengths are already in Scott's run of 16 Nov 2026. `evals/eval_governance_ablation.py` writes a `token_efficiency` block. For each backend, `compute_token_efficiency` retrieves the 60 standard queries with `make_retriever(corpus, key, ["safety"])` and records the mean of `len(result)` as `instructions`.
- That is the full-governance setting of the Appendix B F1 values. It uses the same corpus, mandatory tags, k = 10, threshold 0.3 and priority weight 0.3, with BEAR 0.4.2.
- The values are `token_efficiency["BEAR + <backend>"]["instructions"]` in the three saved files `assembled/results/v042/v042/gov_ablation_{lex,dense,q4b}/governance_ablation_*.json`. Between them these cover BM25, hash, BGE, BGE-M3, Qwen3-Embedding-0.6B and Qwen3-Embedding-4B.
- Scott's numbers file of job 90 (`numbers/numbers.json`) lists every value of these files, so the six numbers are already on his record.

## What the paper reports

- Appendix B. The mean number of items returned under full governance on the 60 standard queries, for each of the six backends, to one decimal. This is a sentence, or a column in Table 19 if six numbers read better that way.
- The Appendix B sentences that now say "may be shorter" and "were not counted" are replaced by what the means show, whichever way they come out. If BM25's and hash's lists are not shorter, the text says so and drops the list-length explanation.
- Section 4.4. The sentence on BM25's lead is changed to match.
- There is no CI, because the saved value is a mean over the queries without the per-query counts.

## Kit

- `reproduce/collect.py` names the six values with their source, so the paper's map points to them.
- `reproduce/MANIFEST.md` gains a row for them.

## Not in this plan

No run, and no new corpus, query, backend or setting. No reported F1 changes. Precision and recall beside the list lengths are left out, since the saved files hold neither per backend and level.

## Changes

- Version 2 (28 Nov 2026). Version 1 said the saved Table 19 files hold mean F1 only and that the retrievals had to run again. That was wrong. The session had not read `compute_token_efficiency`, which records the mean list length in the same run and setting. Version 2 reads those values and drops the rerun, its reproduction check, the per-query records, and precision and recall. Nothing had been built or run under version 1.
