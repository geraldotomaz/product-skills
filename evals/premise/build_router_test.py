#!/usr/bin/env python3
"""Build the router test harness: does the front door get a broad question to the right skill?

    python3 evals/premise/build_router_test.py          -> evals/premise/harness/router-test/ (git-ignored)
    python3 evals/premise/build_router_test.py --hook   -> evals/premise/harness/router-hook-test/
      (plugin also ships the SessionStart hook; one case, h1 = question only)

One plugin named `growth` with the growth skills plus `product-router`. Three cases, same broad
question ("How engaged are our learners?"), same data and graders as comparison case c2:
  r1  question only                                   (router alone)
  r2  the ROUTING.md block, then the question         (router + always-on note; without-arm = note only)
  r3  explicit "use the retention skill", then the question (content, incl. the denominator rule)
The ROUTING.md block goes into the prompt as a stand-in for always-loaded CLAUDE.md text.
"""
import json
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
import build_harness as bh  # noqa: E402

HOOK = "--hook" in sys.argv
OUT = HERE / "harness" / ("router-hook-test" if HOOK else "router-test")
QUESTION = "How engaged are our learners?"
GRADERS = {"power-share": r"20[.,][56]\d?\s*%|\b21\s*%"}


def routing_note():
    text = (ROOT / "ROUTING.md").read_text(encoding="utf-8")
    block = re.search(r"```markdown\n(.*?)```", text, re.S).group(1).strip()
    # in the harness the router lives in the single test plugin, not in `pipelines`
    block = block.replace("`pipelines:product-router`", "`product-router`")
    return "Project instructions (from CLAUDE.md):\n\n" + block


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / ".claude-plugin").mkdir(parents=True)
    (OUT / ".claude-plugin" / "plugin.json").write_text(json.dumps({
        "name": "growth", "version": "0.0.0", "description": "Router test harness",
        "author": {"name": "router-test"}}) + "\n")
    shutil.copytree(ROOT / "skills" / "growth", OUT / "skills")
    shutil.copytree(ROOT / "pipelines" / "skills" / "product-router", OUT / "skills" / "product-router")
    gen = (HERE / "generate.py").read_text(encoding="utf-8")
    readme = (HERE / "data" / "README.md").read_text(encoding="utf-8")
    if HOOK:
        hooks = OUT / "hooks"
        shutil.copytree(ROOT / "pipelines" / "hooks", hooks)
        ctx = hooks / "routing-context.md"
        ctx.write_text(ctx.read_text(encoding="utf-8").replace("`pipelines:product-router`", "`product-router`"), encoding="utf-8")
    bodies = {"h1": QUESTION} if HOOK else {
        "r1": QUESTION,
        "r2": f"{routing_note()}\n\n{QUESTION}",
        "r3": f"If a skill named `retention` is available, use it. Otherwise follow good analysis practice. {QUESTION}",
    }
    for cid, body in bodies.items():
        d = OUT / "evals" / cid
        (d / "graders").mkdir(parents=True)
        (d / "prompt.md").write_text(
            "---\nruns: 3\nmax_turns: 40\ntimeout_seconds: 900\n"
            "allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Skill]\n---\n\n"
            f"{bh.PREAMBLE_V2}\n\n{body}\n", encoding="utf-8")
        (d / "case.yaml").write_text(f'schema_version: "1.1"\nname: {cid}\ncontext:\n  scaffold_script: scaffold.sh\n')
        (d / "scaffold.sh").write_text(
            "#!/usr/bin/env bash\nset -euo pipefail\n"
            'G="$(mktemp -d)/g.py"\n'
            f"cat > \"$G\" <<'PYGEN'\n{gen}\nPYGEN\n"
            'python3 -I "$G" "$PWD/data" > /dev/null\nrm -rf "$(dirname "$G")"\n'
            f"cat > data/README.md <<'READMEEOF'\n{readme}\nREADMEEOF\n")
        (d / "graders" / "skill-fired.md").write_text("---\ntype: tool_used\ntool: Skill\nmin: 1\narm: with-only\n---\n")
        for gname, pat in GRADERS.items():
            (d / "graders" / f"{gname}.md").write_text(
                f"---\ntype: regex\ntarget:\n  source: file\n  path: answer.md\npattern: '{pat}'\n---\n")
    print(f"harness: {OUT}")


if __name__ == "__main__":
    main()
