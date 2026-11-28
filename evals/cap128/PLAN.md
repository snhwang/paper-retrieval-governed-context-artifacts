# Plan: the 128-schema condition on the monolithic row's tag, scored on the same queries (TIST round 2)

Status. A draft for Scott's approval by sha256. Written 28 Nov 2026 by the paper-RGC session.

## Why

Section 4.2 sets the 128-schema run (83% exact accuracy on the 24 queries whose gold APIs are all among the first 128 schemas) against the full monolithic row (18.1% on all 1,100 queries). A second external critique (`Review RGC.pdf` in the paper folder, 28 Nov 2026) noted that the two figures come from different queries.

The two runs also used different Ollama tags of the same weights.

| Run | Tag | num_ctx | Date |
|---|---|---|---|
| 128 schemas | `mistral-nemo-32k` (tag digest d79a1e80980f) | 32,768 | 23 Nov 2026 |
| All 3,225 schemas, Table 10 monolithic row | `mistral-nemo-131k` (tag digest 70fa1233bae2) | 131,072 | 22 Nov 2026, job 456 |

Both have base digest e7e06d107c6c, Ollama 0.40.16, the same template and stop tokens, temperature 0 and no seed (their `serving.json`). So scoring the same queries from these two runs would still change two things, the number of candidates and the window. Under Scott's rule of 12 Nov ("Re-run anything questionable"), the 128-schema condition is run again on the 131k tag, so that only the number of candidates differs.

## Part 1. Run (GPU, Scott)

- A new part of `reproduce/56_e2e_long_context.sh`, `monolithic-cap128-131k`. It is the part `monolithic-cap128` (`evals/eval_toolbench_e2e.py --backends none --monolithic-cap 128`) on `mistral-nemo-131k`, the tag of the monolithic row. It goes through `evals/e2e_rerun/run_guarded.py` like every run part.
- It needs the Qwen3.8 server stopped, in a window booked through the model-server session, as job 456 did. It runs on Ollama on the workstation, the host of both earlier runs. The 23 Nov run took about 2 minutes. Loading the 131k tag adds a few minutes.
- It writes to `$REPRO_OUT/e2e_long/monolithic-cap128-131k/`.

## Part 2. Analysis (CPU, Scott)

A new script, `reproduce/derive/cap128_same_queries.py`, reads the per-query arrays of three runs. These are the monolithic row (job 456), the new 128-schema run on the 131k tag, and the 23 Nov 128-schema run on the 32k tag.

- **Query set.** The queries whose `_recall_scores` is 1 in the new 128-schema run, so every gold API is among the 128 schemas. This is the rule `collect.py` uses now, and about 24 queries are expected. If the set differs from the 23 Nov run's set, both are reported.
- **Primary.** On that set, exact accuracy with 128 schemas against exact accuracy with all 3,225, as counts out of n, with an exact McNemar test (two-sided binomial test on the discordant pairs).
- **Secondary.** Tool accuracy, the same way.
- **Check, not for the paper.** On all 1,100 queries, whether the 32k and 131k runs of the 128-schema condition give the same per-query tool and exact scores, reported as the number of queries that differ.

## What the paper reports

- Section 4.2's diagnostic paragraph. The 128-schema figures come from the 131k run. The same queries' accuracy with all 3,225 schemas, and the McNemar p, replace the contrast with 18.1% on all 1,100 queries.
- The caveat that the queries are a small, selected subset stays.
- The paragraph's wording follows the result, whichever way it comes out.
- 18.1% stays as Table 10's monolithic row.
- `reproduce/collect.py` and `reproduce/MANIFEST.md` gain the new run and the analysis.

## Not in this plan

No change to Table 10. No other model, tag or query set.
