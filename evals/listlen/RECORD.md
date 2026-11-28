# Record: Pet Simulation list lengths

What was decided and done under `PLAN.md` in this folder. A plan's text is not edited after approval. A change is a new version with its own hash.

## Approval of version 1

- 28 Nov 2026, 02:52 EST. Scott, in the paper-RGC session: "approve both". He was answering the session's request to approve version 1, sha256 `248be00961d39ca5c51f47dd81453565669c2d8a1926230bf9ad3c1f639f8a73` (committed in fc67a47), together with the cap128 plan.

## Version 2, waiting for Scott's approval

- While building version 1, the session read `compute_token_efficiency` in `evals/eval_governance_ablation.py`. In the same run and setting as the Appendix B F1 values, it records the mean list length per backend (`token_efficiency["BEAR + <backend>"]["instructions"]`). Version 1 had said that the saved files hold mean F1 only and that a rerun was needed. That was wrong.
- Version 2 reads the six saved values from Scott's run of 16 Nov 2026 and runs nothing. sha256 `7b37aacdc25794ab78cb41c2e4c4d230a8d858b6877746a05b37744059c98106`.
- The session checked that the six keys exist in the three saved files, and did not read their values. Nothing was built or run under version 1.

## Approval of version 2

- 28 Nov 2026, 03:00 EST. Scott, in the paper-RGC session: "ok to A". He was answering the request to approve version 2, sha256 `7b37aacdc25794ab78cb41c2e4c4d230a8d858b6877746a05b37744059c98106`.

## Done under version 2 (28 Nov 2026, paper-RGC session)

- `reproduce/lib/paper_map.py` has the item T16len, and `reproduce/collect.py` the extractor `list_lengths`, which lists the six values with their source. `reproduce/MANIFEST.md` has the row.
- `collect.py --only T16len` on Scott's assembled outputs (written to a scratch folder, not to his numbers file) gives these means. BM25 6.483, hash 6.967, BGE 9.800, BGE-M3 9.800, Qwen3-Embedding-0.6B 9.800, Qwen3-Embedding-4B 9.800. The same run's full-governance F1 on the standard queries is 0.875, 0.845, 0.668, 0.665, 0.665 and 0.668.
- So the lexical backends' lists are shorter. The manuscript (paper repo, after 7fc4f6a) now reports the means in Appendix B and Section 4.4. Appendix B adds that a list of 6.5 items holding all five relevant ones would have F1 0.87, so list length can account for the higher F1 of BM25 and hash. "May be shorter" and "were not counted" are gone.
- Scott's next rgc-90 writes the six values into his numbers file under T16len.
