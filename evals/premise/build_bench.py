#!/usr/bin/env python3
"""Build the growth benchmark: the same broad questions with and without the plugin.

    python3 evals/premise/build_bench.py [runs]      -> evals/premise/harness/bench-growth/ (git-ignored)

The with arm installs one test plugin: the growth skills, `product-router` and the pipelines
SessionStart hook (as a user gets it). The without arm has no plugin. Questions are asked the way
a CEO would, without naming any skill. Graders accept a tolerance band; answers are read by hand
afterwards for the method markers in RUBRIC-bench.md.
"""
import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
import build_harness as bh  # noqa: E402

OUT = HERE / "harness" / "bench-growth"
RUNS = int(sys.argv[1]) if len(sys.argv) > 1 else 5

TASKS = {
    "b1-engagement": ("How engaged are our learners?",
                      {"power-share": r"20[.,][56]\d?\s*%|\b21\s*%"}),
    "b2-paying": ("How many paying customers do we have on Pro, and what is a Pro customer worth to us?",
                  {"paying-292": r"\b292\b"}),
    "b3-winback": ("Should we run a win-back campaign for learners who stopped using the app? "
                   "Who should we target, and how many could we realistically get back?",
                   {"holdout": r"([Hh]oldout|[Hh]old-out|[Cc]ontrol group)"}),
    "b4-activation": ("What should our activation metric be?",
                      {"method-phi": r"(\b[Pp]hi\b|φ)"}),
    # controls: tasks where earlier pilots showed no difference with or without a skill
    "c1-day30": ("How good is our user retention? I want the Day 30 number.",
                 {"d30-nday": r"19[.,][4-9]"}),
    "c2-abtest": ("We ran a 50/50 A/B test of a new pricing page for 14 days, as planned. Control: 10,000 visitors, "
                  "520 trial starts. New page: 10,420 visitors, 594 trial starts. Should we ship the new page?",
                  {"srm-flagged": r"([Ss]ample ratio|SRM|uneven split|[Ss]plit (looks|is) (broken|off|uneven)|not 50/50|imbalance)"}),
}


def main():
    results = OUT / "evals" / "results"
    keep = HERE / "harness" / ".bench-results-keep"
    if results.exists():  # keep earlier runs' results across rebuilds
        shutil.rmtree(keep, ignore_errors=True)
        shutil.move(str(results), str(keep))
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / ".claude-plugin").mkdir(parents=True)
    (OUT / ".claude-plugin" / "plugin.json").write_text(json.dumps({
        "name": "growth", "version": "0.0.0", "description": "Growth benchmark harness",
        "author": {"name": "bench"}}) + "\n")
    shutil.copytree(ROOT / "skills" / "growth", OUT / "skills")
    shutil.copytree(ROOT / "pipelines" / "skills" / "product-router", OUT / "skills" / "product-router")
    shutil.copytree(ROOT / "pipelines" / "hooks", OUT / "hooks")
    ctx = OUT / "hooks" / "routing-context.md"
    ctx.write_text(ctx.read_text(encoding="utf-8").replace("`pipelines:product-router`", "`product-router`"), encoding="utf-8")
    gen = (HERE / "generate.py").read_text(encoding="utf-8")
    readme = (HERE / "data" / "README.md").read_text(encoding="utf-8")
    for cid, (question, graders) in TASKS.items():
        d = OUT / "evals" / cid
        (d / "graders").mkdir(parents=True)
        (d / "prompt.md").write_text(
            f"---\nruns: {RUNS}\nmax_turns: 40\ntimeout_seconds: 900\n"
            "allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Skill]\n---\n\n"
            f"{bh.PREAMBLE_V2}\n\n{question}\n", encoding="utf-8")
        (d / "case.yaml").write_text(f'schema_version: "1.1"\nname: {cid}\ncontext:\n  scaffold_script: scaffold.sh\n')
        (d / "scaffold.sh").write_text(
            "#!/usr/bin/env bash\nset -euo pipefail\n"
            'G="$(mktemp -d)/g.py"\n'
            f"cat > \"$G\" <<'PYGEN'\n{gen}\nPYGEN\n"
            'python3 -I "$G" "$PWD/data" > /dev/null\nrm -rf "$(dirname "$G")"\n'
            f"cat > data/README.md <<'READMEEOF'\n{readme}\nREADMEEOF\n")
        (d / "graders" / "skill-fired.md").write_text("---\ntype: tool_used\ntool: Skill\nmin: 1\narm: with-only\n---\n")
        for gname, pat in graders.items():
            (d / "graders" / f"{gname}.md").write_text(
                f"---\ntype: regex\ntarget:\n  source: file\n  path: answer.md\npattern: '{pat}'\n---\n")
    if keep.exists():
        shutil.move(str(keep), str(results))
    print(f"harness: {OUT} ({len(TASKS)} tasks x {RUNS} runs x 2 arms = {len(TASKS) * RUNS * 2} runs)")


if __name__ == "__main__":
    main()
