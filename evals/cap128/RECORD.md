# Record: the 128-schema condition on the monolithic row's tag

What was decided and done under `PLAN.md` in this folder. The plan itself is not edited, so its hash stays fixed.

## Approval

- 28 Nov 2026, 02:52 EST. Scott, in the paper-RGC session: "approve both". He was answering the session's request to approve this plan, sha256 `f6c40c4b17d273a9e7992c038039d740ee6b43380a85a48cb034beba9d00f905` (committed in fc67a47), together with the list-length plan.

## Built (28 Nov 2026, paper-RGC session)

- `reproduce/56_e2e_long_context.sh` has the part `monolithic-cap128-131k`. It is the part `monolithic-cap128` on `mistral-nemo-131k`, and its preflight requires tag digest 70fa1233bae2. The dry run prints the 23 Nov command with only the tag changed.
- `reproduce/57_e2e_night.sh` accepts the part, so a booked night can run it.
- `reproduce/derive/cap128_same_queries.py` is Part 2. It was tested on made-up arrays only (24 selected queries, known answer), and its exact McNemar p matched scipy's binomial test. It has not read the real runs.
- `reproduce/70_assemble.sh` runs it in the derived part once the night has copied the part's outputs, and skips it with a warning before that.
- `reproduce/slurm_submit.sh` names this plan's hash in the night job's comment when the night runs this part, and rgc-70 waits for the night job.
- Checks. `bash -n` on the four scripts. Dry runs of the part, of `57_e2e_night.sh`, and of `slurm_submit.sh --only "00update 70 90"`. Ollama lists `mistral-nemo-131k` with digest 70fa1233bae2 and `mistral-nemo` with e7e06d107c6c.

## Still to do

- The model-server session books a window with the Qwen3.8 server stopped.
- Scott pastes the job block, which names that reservation. It runs `00update`, the night job with this part, `70` and `90`.
- After the runs, the paper text, `collect.py` and `MANIFEST.md` follow the plan.
