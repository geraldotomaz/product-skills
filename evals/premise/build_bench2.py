#!/usr/bin/env python3
"""Build Experiment 02: harder growth questions, with and without the plugin.

    python3 evals/premise/build_bench2.py [runs]   -> evals/premise/harness/bench-growth-2/ (git-ignored)

Same harness as Experiment 01 (build_bench.py): the with arm installs the growth skills,
`product-router` and the SessionStart hook; the without arm has nothing. Questions are plain, with no
method in them. Two traps are covered by the skills' text (x1, x2) and two are not (x3, x4).
Pre-registered rubric and prediction: RUBRIC-bench2.md. Keys: answer_key2.py (kept out of the harness).
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_bench as bb  # noqa: E402

bb.OUT = HERE / "harness" / "bench-growth-2"
bb.RUNS = int(sys.argv[1]) if len(sys.argv) > 1 else 5
bb.TASKS = {
    "x1-cac-payback": ("What are our CAC and payback period for paid search, for paid social, and blended, "
                       "for the customers we acquired in Q3 2026?",
                       {"blended-cac": r"\$?4[67]\d(\.\d+)?\b"}),
    "x2-retention-curve": ("What does our retention curve look like? Give me Day 1, Day 7 and Day 30, "
                           "and tell me whether it is flattening.",
                           {"d30": r"19[.,][3-7]|6[89][.,]\d"}),
    "x3-funnel": ("Where do new users drop off between signing up and coming back for a second session? "
                  "Look at the people who signed up in September 2026.",
                  {"signups-348": r"\b348\b"}),
    "x4-engaged-vs-paying": ("Are our most engaged learners also our highest-paying customers?",
                             {"no-shared-key": r"([Nn]o (shared|common|join) (key|id|ID|identifier)|cannot (be )?(link|join|match)|can't (link|join|match))"}),
}

if __name__ == "__main__":
    bb.main()
