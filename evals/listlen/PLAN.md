# Plan: Pet Simulation list lengths (TIST round 2)

Status. A draft for Scott's approval by sha256. Written 28 Nov 2026 by the paper-RGC session.

## Why

A second external critique (`Review RGC.pdf` in the paper folder, 28 Nov 2026) found that Appendix B explained BGE's strict F1 of 0.668 as a ceiling. Precision divides by the number of items returned, not by k (`evals/eval_retrieval.py`, `compute_metrics`). So the ceiling holds only for ten-item lists, and BM25 (0.875) and hash (0.845) are above it. The manuscript (paper repo 7fc4f6a) now says that their lists "may be shorter" and that list lengths were not counted. This plan counts them.

The saved Table 19 files (`assembled/results/v042/v042/gov_ablation_{lex,dense,q4b}/governance_ablation_*.json`, from Scott's kit run of 16 Nov 2026) hold mean F1 only, with no per-query lists. So the retrievals must be run again to count.

## What runs

- A new script, `evals/petsim_list_lengths.py`. It changes no existing script. It builds each retriever with `eval_governance_ablation.make_retriever`, on the same corpus, at the same three governance levels (full, mandatory only, none), with k = 10, threshold 0.3 and priority weight 0.3, on the same four query sets (standard, paraphrase, no-tag, complex).
- For each backend, level, query set and query it records the number of items returned, how many of those are mandatory items beyond k, the relevant items found, precision, recall and strict F1.
- Six backends, in the three lanes of Table 19's runs: lex (BM25, hash), dense (BGE, BGE-M3, Qwen3-Embedding-0.6B) and q4b (Qwen3-Embedding-4B).
- Host and environment as in Table 19's runs: the workstation, WSL, the kit's venv `~/.venvs/tist-repro` with BEAR 0.4.2, CPU only, under `tist-capped`. One lane at a time.
- Scott queues it as one Slurm job, from a block made with `jobspec.py`. Expected time is minutes per lane.

## Reproduction check (fixed before the run)

For every backend, level and query set, the mean strict F1 must equal the value in Scott's saved file to within 1e-9. If any cell differs, nothing goes into the paper, and the difference goes to Scott first.

## What the paper reports

- Appendix B. Under full governance on the 60 standard queries, the mean number of items returned for each of the six backends, with precision and recall beside it. This is a sentence, or a column in Table 19 if six numbers read better that way.
- The Appendix B sentences that now say "may be shorter" and "were not counted" are replaced by what the counts show, whichever way they come out. If BM25's and hash's lists are not shorter, the text says so and drops the list-length explanation.
- Section 4.4. The sentence on BM25's lead is changed to match.
- The other levels and query sets go in the artifacts only.

## Outputs

- `$REPRO_OUT/listlen/petsim_list_lengths_{lex,dense,q4b}.json`, each with a provenance block (host, user, BEAR version and path, commit, command, start and end time).
- Mean list lengths get 95% bootstrap CIs (10,000 resamples, seed 42), as elsewhere in the paper.
- `reproduce/collect.py` and `reproduce/MANIFEST.md` gain the new outputs.

## Not in this plan

No new corpus, query, backend or setting. No reported F1 changes.
