# Record: Pet Simulation list lengths

What was decided and done under `PLAN.md` in this folder. A plan's text is not edited after approval. A change is a new version with its own hash.

## Approval of version 1

- 28 Nov 2026, 02:52 EST. Scott, in the paper-RGC session: "approve both". He was answering the session's request to approve version 1, sha256 `248be00961d39ca5c51f47dd81453565669c2d8a1926230bf9ad3c1f639f8a73` (committed in fc67a47), together with the cap128 plan.

## Version 2, waiting for Scott's approval

- While building version 1, the session read `compute_token_efficiency` in `evals/eval_governance_ablation.py`. In the same run and setting as the Appendix B F1 values, it records the mean list length per backend (`token_efficiency["BEAR + <backend>"]["instructions"]`). Version 1 had said that the saved files hold mean F1 only and that a rerun was needed. That was wrong.
- Version 2 reads the six saved values from Scott's run of 16 Nov 2026 and runs nothing. sha256 `7b37aacdc25794ab78cb41c2e4c4d230a8d858b6877746a05b37744059c98106`.
- The session checked that the six keys exist in the three saved files, and did not read their values. Nothing was built or run under version 1.
