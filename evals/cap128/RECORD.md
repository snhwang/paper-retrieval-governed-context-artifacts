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

## The runs (28 Nov 2026)

- Block rgc-cap128n (check e00838b2). The first paste (job 792, 03:16 EST) stopped at the clone update (793), because two untracked files in `artifacts-wp256` equalled the copies committed in d7bcb31. The session moved them to `~/tist-repro/clones/_aside-20261128/`. Scott submitted the block again at 05:05 (job 805): 806 rgc-00update, 807 rgc-56night, 808 rgc-70, 809 rgc-90. model-server queued its end job 810 and released swap job 790.
- IA's run 789 ended at 11:44:51 EST, earlier than expected. 790 stopped the Qwen3.8 server, and 807 ran from 11:44:52 to 11:48:00. Its serving record shows Ollama 0.40.16, `mistral-nemo-131k` 70fa1233bae2 from e7e06d107c6c, window 131,072, 8355 down at the start and the end, card 16,130 to 43,854 MiB, no cut prompts, model unloaded, exit 0. 810 then signalled 790 to start the server again.
- 808 rgc-70 ran `derive/cap128_same_queries.py` (exit 0, `derived/cap128_same_queries.json`, artifacts b53d21b).
  - Query set. The 24 queries whose gold APIs are all among the first 128 schemas, the same set as in the 23 Nov run.
  - Primary, exact accuracy. 20 of 24 with 128 schemas against 6 of 24 with all 3,225. Discordant pairs 14 and 0, exact McNemar p = 1.22e-4.
  - Secondary, tool accuracy. 23 of 24 against 6 of 24. Discordant pairs 17 and 0, p = 1.53e-5.
  - Check, not for the paper. The 32k and 131k runs of 128 schemas differ on 0 of 1,100 queries in tool and in exact score.
- 809 rgc-90 failed. `verify.py` found no file outside its tolerance but two required files not run, and `collect.py` found item T19 incomplete. The two files are the ones moved aside. After the update they equal the committed copies, so the assembly no longer saw them as outputs of Scott's run. This is the case `reproduce/lib/outputs_equal_committed.txt` exists for (20 Nov), and both are now listed there with their blob hashes. The moved copies have the same blobs.
- The kit now reads the 128-schema figures from the 131k run (`paper_map.py` CAP128), and lists the comparison as item XE2Ec. `MANIFEST.md` has the rows. A check run of `collect.py` on the assembled tree (to a scratch folder) finds XE2Ea, XE2Ec and T16len complete.

## Done (28 Nov 2026)

- The paper's Section 4.2 paragraph reports the comparison on the same 24 queries (paper repo a889faa).
- Scott's block rgc-asm2 (22:29 EST) queued 836 rgc-70 and 837 rgc-90. They waited on the workstation's QOS memory, and at Scott's word the session lowered both to 4G (22:47). 836 ran 22:48:08 to 22:48:40 and 837 22:48:42 to 22:50:57. The check found FAIL 0, NOT RUN 0, PASS 444, and `collect.py` 52 items, all complete, XE2Ec included.
- The outputs of jobs 807 and 808 are committed byte for byte (artifacts 462a391).
- After the runs, the paper text, `collect.py` and `MANIFEST.md` follow the plan.
