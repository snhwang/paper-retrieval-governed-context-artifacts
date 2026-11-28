#!/usr/bin/env python3
"""The 128-schema condition against all 3,225 schemas, on the same queries (evals/cap128/PLAN.md).

    python reproduce/derive/cap128_same_queries.py --e2e-long DIR --out DIR/cap128_same_queries.json

Reads the per-query arrays of three end-to-end runs of evals/eval_toolbench_e2e.py with
Mistral-Nemo, from DIR/<part>/evals/results/toolbench_e2e_scores_partial.json:
  monolithic              all 3,225 schemas, tag mistral-nemo-131k (job 456, 22 Nov 2026)
  monolithic-cap128-131k  the first 128 schemas, tag mistral-nemo-131k (the plan's Part 1)
  monolithic-cap128       the first 128 schemas, tag mistral-nemo-32k (23 Nov 2026)
Every run scores the same 1,100 queries in the same order (load_toolbench_data), so index i
is one query in all three. The check below that the two 128-schema runs have the same recall
array tests that alignment.

Query set: the queries whose recall is 1 in the 131k run of 128 schemas, so every gold API is
in the prompt (the rule of collect.py). Primary: exact accuracy with 128 schemas against all
3,225 on that set, with an exact McNemar test (two-sided binomial test on the discordant
pairs). Secondary: tool accuracy, the same way. Check, not for the paper: how many of the
1,100 queries score differently in the 32k and 131k runs of 128 schemas.
No model, no server.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

from _common import provenance, write

SCORES = Path("evals/results/toolbench_e2e_scores_partial.json")
PARTS = {"all_3225": "monolithic", "cap128_131k": "monolithic-cap128-131k", "cap128_32k": "monolithic-cap128"}
N_QUERIES = 1100


def arrays(path: Path) -> dict[str, list[float]]:
    d = json.loads(path.read_text(encoding="utf-8"))
    conds = d["scores"]
    if len(conds) != 1:
        raise SystemExit(f"{path}: expected one condition, found {len(conds)}")
    c = conds[0]
    out = {m: [float(x) for x in c[f"_{m}_scores"]] for m in ("exact", "tool", "recall")}
    for m, v in out.items():
        if len(v) != N_QUERIES:
            raise SystemExit(f"{path}: _{m}_scores has {len(v)} values, not {N_QUERIES}")
    return out


def mcnemar_exact(with128: list[float], with3225: list[float]) -> dict:
    """Two-sided exact McNemar test. n10: right with 128 and wrong with 3,225. n01: the reverse."""
    n10 = sum(1 for a, b in zip(with128, with3225) if a == 1.0 and b == 0.0)
    n01 = sum(1 for a, b in zip(with128, with3225) if a == 0.0 and b == 1.0)
    n = n10 + n01
    p = 1.0 if n == 0 else min(1.0, 2 * sum(math.comb(n, i) for i in range(min(n10, n01) + 1)) / 2 ** n)
    return {"n10_right_with_128_only": n10, "n01_right_with_3225_only": n01, "p_two_sided": p}


def on(subset: list[int], v: list[float]) -> dict:
    k = sum(1 for i in subset if v[i] == 1.0)
    return {"correct": k, "n": len(subset), "accuracy": k / len(subset) if subset else None}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--e2e-long", type=Path, required=True, help="the folder that holds the three parts")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    paths = {k: a.e2e_long / p / SCORES for k, p in PARTS.items()}
    missing = [str(p) for p in paths.values() if not p.exists()]
    if missing:
        raise SystemExit("missing: " + ", ".join(missing))
    r = {k: arrays(p) for k, p in paths.items()}

    aligned = r["cap128_131k"]["recall"] == r["cap128_32k"]["recall"]
    if not aligned:
        raise SystemExit("the two 128-schema runs have different recall arrays, so the query order is not shown to match")
    subset = [i for i, x in enumerate(r["cap128_131k"]["recall"]) if x >= 1.0]
    subset_32k = [i for i, x in enumerate(r["cap128_32k"]["recall"]) if x >= 1.0]

    out = {
        "plan": "evals/cap128/PLAN.md",
        "query_set": {"rule": "recall 1 in the 128-schema run on mistral-nemo-131k", "n": len(subset),
                      "indices": subset, "same_as_32k_run": subset == subset_32k},
        "primary_exact": {"with_128": on(subset, r["cap128_131k"]["exact"]),
                          "with_3225": on(subset, r["all_3225"]["exact"]),
                          "mcnemar": mcnemar_exact([r["cap128_131k"]["exact"][i] for i in subset],
                                                   [r["all_3225"]["exact"][i] for i in subset])},
        "secondary_tool": {"with_128": on(subset, r["cap128_131k"]["tool"]),
                           "with_3225": on(subset, r["all_3225"]["tool"]),
                           "mcnemar": mcnemar_exact([r["cap128_131k"]["tool"][i] for i in subset],
                                                    [r["all_3225"]["tool"][i] for i in subset])},
        "check_window_32k_vs_131k": {
            "queries": N_QUERIES,
            "exact_differs": sum(1 for x, y in zip(r["cap128_32k"]["exact"], r["cap128_131k"]["exact"]) if x != y),
            "tool_differs": sum(1 for x, y in zip(r["cap128_32k"]["tool"], r["cap128_131k"]["tool"]) if x != y),
            "note": "not for the paper (plan, Part 2)",
        },
    }
    if subset != subset_32k:
        out["query_set_32k"] = {"n": len(subset_32k), "indices": subset_32k}
    out["_provenance"] = provenance("reproduce/derive/cap128_same_queries.py", list(paths.values()))
    write(a.out, out)


if __name__ == "__main__":
    main()
