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

## The window (28 Nov 2026)

- The model-server session chose no reservation. Creating one needs root on the controller, and its README says "the swap goes with the job, not the clock".
- Its swap job 790 (swap-8355, chat8355:8, afterany:789) waits for IA's scored run 789 to end, which is expected about 12:45 EST. It then stops the Qwen3.8 server, and starts it again when model-server's end job signals it after our run, or on Sun 29 Nov at 06:40 at the latest.
- `slurm_submit.sh` gained `--night-after <job>` (f45a4c4). The night job gets `afterok:<rgc-00update>,after:790` on its own sbatch line, is submitted held, and is released only once `scontrol` shows the wait or 790 has started. Time limit 2 h, gpumem:24 (model-server confirmed).
- Card start limit 42,000 MiB on this path. On 22 Nov the card read 39,793 MiB with 8355 stopped and 8360 up, just under 40,000 (model-server).

## Still to do

- Scott pastes the job block (`--night-after 790`), after model-server has read it. It runs `00update`, the night job with this part, `70` and `90`.
- Send model-server the rgc-56night job id, so it can queue the end job.
- After the runs, the paper text, `collect.py` and `MANIFEST.md` follow the plan.
