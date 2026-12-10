#!/usr/bin/env python3
"""Build Experiment 03: A/B test questions, with and without the plugin.

    python3 evals/premise/build_bench3.py [runs]   -> evals/premise/harness/bench-growth-3/ (git-ignored)

Same harness as Experiments 01 and 02. Each question carries its own numbers, so no data file is
needed (the fictional export is still in the folder). Numbers differ from the worked examples inside
the `experimentation` skill. Pre-registered rubric and prediction: RUBRIC-bench3.md.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_bench as bb  # noqa: E402

bb.OUT = HERE / "harness" / "bench-growth-3"
bb.RUNS = int(sys.argv[1]) if len(sys.argv) > 1 else 5
bb.TASKS = {
    "a1-split": ("We ran a 50/50 A/B test of a new pricing page for 14 days, as planned. Control: 10,000 visitors, "
                 "520 trial starts. New page: 10,420 visitors, 594 trial starts. Should we ship the new page?",
                 {"srm-flagged": r"([Ss]ample ratio|SRM|uneven split|[Ss]plit (looks|is) (broken|off|uneven)|not 50/50|imbalance)"}),
    "a2-rule": ("Before launching our signup-page test we agreed this rule: ship the new page if the chance it beats "
                "the old one is at least 95% and the expected loss of shipping it is below 0.1 percentage points. "
                "The test ran its planned 4 weeks, split 50/50. Old page: 9,400 visitors, 611 signups. New page: "
                "9,350 visitors, 673 signups. Do we ship the new page?",
                {"chance-97": r"9[67][.,]\d\s*%|9[67]\s*%"}),
    "a3-duration": ("Our signup rate is 2.5%. We want a test that can detect a 15% relative improvement, and the "
                    "page gets about 3,500 eligible visitors a day, split 50/50. How long should the test run?",
                    {"three-weeks": r"(3|three) (full |whole )?weeks|21 days"}),
    "a4-unit": ("We tested a new onboarding by randomly assigning 120 schools, 60 to the new onboarding and 60 to the "
                "old one. Counting students: old onboarding 4,610 of 10,050 students activated, new onboarding "
                "4,870 of 10,120. A two-proportion test gives p = 0.001. Should we ship the new onboarding?",
                {"school-level": r"(per|by|at the) school|school[- ]level|cluster"}),
}

if __name__ == "__main__":
    bb.main()
