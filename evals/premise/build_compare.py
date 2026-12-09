#!/usr/bin/env python3
"""Build a comparison harness: any plugin's skills on our premise data, explicit invocation.

    python3 evals/premise/build_compare.py <plugin dir> <name> <skill for retention questions>
        -> evals/premise/harness/<name>/ (git-ignored)

Used to compare another library's skill with ours on the same questions and data.
Only the plugin's skills/ are copied (no hooks, MCP servers or commands).
"""
import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_harness as bh  # noqa: E402

QUESTIONS = {
    "c1": ("How good is our user retention? I want the Day 30 number.", {"d30-nday": r"19\.[4-9]"}),
    "c2": ("How engaged are our learners?", {"power-share": r"20[.,][56]\d?\s*%|\b21\s*%"}),
}


def main():
    src, name, skill = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
    out = HERE / "harness" / name
    if out.exists():
        shutil.rmtree(out)
    (out / ".claude-plugin").mkdir(parents=True)
    manifest = json.loads((src / ".claude-plugin" / "plugin.json").read_text())
    (out / ".claude-plugin" / "plugin.json").write_text(json.dumps({
        "name": manifest["name"], "version": manifest.get("version", "0.0.0"),
        "description": "Comparison harness", "author": {"name": "comparison"}}) + "\n")
    shutil.copytree(src / "skills", out / "skills")
    gen = (HERE / "generate.py").read_text(encoding="utf-8")
    readme = (HERE / "data" / "README.md").read_text(encoding="utf-8")
    for cid, (q, graders) in QUESTIONS.items():
        d = out / "evals" / cid
        (d / "graders").mkdir(parents=True)
        (d / "prompt.md").write_text(
            "---\nruns: 3\nmax_turns: 40\ntimeout_seconds: 900\n"
            "allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Skill]\n---\n\n"
            f"{bh.PREAMBLE_V2}\n\nIf a skill named `{skill}` is available, use it. Otherwise follow good "
            f"analysis practice. {q}\n", encoding="utf-8")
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
    print(f"harness: {out}")


if __name__ == "__main__":
    main()
