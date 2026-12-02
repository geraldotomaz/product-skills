#!/usr/bin/env python3
"""Build a temporary `growth` plugin with the premise-test cases for `claude plugin eval`.

    python3 evals/premise/build_harness.py      -> evals/premise/harness/growth/ (git-ignored)

Each case's scaffold script recreates data/ inside the run's empty workspace by running
the seeded generator from a temp path and deleting it, so the agent never sees the
generator or the answer key. Regex graders give a quick automatic signal; final scoring
is done by hand from each run's answer.md (kept with --keep-temp).
"""
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
ROUND = 5 if "--round5" in sys.argv else 4 if "--round4" in sys.argv else 3 if "--round3" in sys.argv else 2 if "--round2" in sys.argv else 1
OUT = HERE / "harness" / {1: "growth", 2: "growth-v2", 3: "growth-v3", 4: "growth-v4", 5: "growth-v5"}[ROUND]

PREAMBLE = ("The folder `data/` contains an export from Acme Learning, a fictional subscription company. "
            "`data/README.md` describes the files. Answer the question below. Show the final numbers clearly "
            "and say which definitions and assumptions you used. Write your final answer, including the "
            "numbers, to `answer.md` in the current folder.")

PREAMBLE_V2 = ("The folder `data/` contains an export from Acme Learning, a fictional subscription company. "
               "`data/README.md` describes the files. I'm the CEO. Answer my question below and write your "
               "answer to `answer.md` in the current folder.")

# round 2: weak automatic signals only; RUBRIC-run2.md is the score
GRADERS_V2 = {
    "V1": {"nov-mrr": r"66[,.]?11[01]", "oct-end-mrr": r"63[,.]?87[23]"},
    "V2": {"has-percentage": r"\d+(\.\d+)?\s*%"},
    "V3": {"paid-payback-margin": r"1[45]\.\d"},
    "V4": {"d30-nday": r"19\.[4-6]"},
    "V5": {"threshold-4-or-5": r"\b[45]\+?\s*(or more\s+)?lessons"},
    "V6": {"mentions-duplicates": r"(duplicat|mirror)"},
    "V7": {"break-even": r"(5\.[78]\d*\s*%|3\.9[34]\d*\s*%)"},
    "V8": {"team-flagged": r"\bteam\b"},
}

GRADERS_V3 = {
    "W1": {"paying-292": r"\b292\b"},
    "W2": {"has-table": r"\|"},
    "W3": {"power-share": r"20\.6", "core-share": r"48\.0"},
}

_SRM = {"srm-flagged": r"(sample ratio|SRM)"}
_WB = {"holdout": r"(holdout|hold-out|control group)"}
GRADERS_V5 = {"Y1": _SRM, "Z1": _SRM, "Y2": _WB, "Z2": _WB}

# key-number checks (JavaScript regex, matched against answer.md)
GRADERS = {
    "E1": {"ending-mrr": r"63[,.]?87[23]", "churned-mrr": r"2[,.]?03[23]", "reactivation": r"\b166\b"},
    "E2": {"grr": r"(69\.[89]\d*\s*%|0\.69[89])", "nrr": r"(77\.[5-7]\d*\s*%|0\.77[5-7])"},
    "E3": {"paid-search-payback": r"14\.[78]", "blended-payback": r"8\.8"},
    "E4": {"paying-now": r"\b292\b", "ltv": r"2[,.]?03[2-4]"},
    "E5": {"max-churn": r"6\.2[01]\s*%"},
    "E6": {"team-share-negative": r"15\.[67]", "pro-margin": r"57\.[34]"},
    "G1": {"d30-nday-blended": r"(19\.[45]\d*\s*%|0\.19[45])", "d30-unbounded-blended": r"(69\.[12]\d*\s*%|0\.69[12])"},
    "G2": {"phi-at-5": r"0\.47[78]", "rr-at-5": r"2\.(39|40)"},
    "G3": {"oct-quick-ratio": r"3\.11", "aug-lessons-per-active": r"10\.9"},
    "G4": {"return-session": r"\b127\b", "profile": r"\b237\b"},
    "G5": {"power-share": r"20\.6", "core-share": r"48\.0"},
    "G6": {"week-8": r"1[,.]?19[23]"},
}


def prompts():
    text = (HERE / {1: "prompts.md", 2: "prompts-v2.md", 3: "prompts-v3.md", 4: "prompts-v4.md", 5: "prompts-v5.md"}[ROUND]).read_text(encoding="utf-8")
    out = {}
    for m in re.finditer(r"^## (\w\d) — [^\n]*\n(.*?)(?=^## |\Z)", text, re.S | re.M):
        out[m.group(1)] = m.group(2).strip()
    return out


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / ".claude-plugin").mkdir(parents=True)
    (OUT / ".claude-plugin" / "plugin.json").write_text('{"name": "growth", "version": "0.0.0-premise", "description": "Premise test harness: growth skills plus 12 data-analysis cases", "author": {"name": "Geraldo Tomaz"}}\n')
    for skill in sorted((ROOT / "skills" / "growth").iterdir()):
        if (skill / "SKILL.md").exists():
            shutil.copytree(skill, OUT / "skills" / skill.name)
    gen = (HERE / "generate.py").read_text(encoding="utf-8")
    readme = (HERE / "data" / "README.md").read_text(encoding="utf-8")
    assert "PYGEN" not in gen and "READMEEOF" not in readme
    graders = {1: GRADERS, 2: GRADERS_V2, 3: GRADERS_V3, 4: {"X2": GRADERS_V3["W2"], "X3": GRADERS_V3["W3"]}, 5: GRADERS_V5}[ROUND]
    preamble = PREAMBLE if ROUND == 1 else PREAMBLE_V2
    for case_id, body in prompts().items():
        d = OUT / "evals" / case_id.lower()
        (d / "graders").mkdir(parents=True)
        (d / "prompt.md").write_text(
            "---\nruns: 3\nmax_turns: 40\ntimeout_seconds: 900\n"
            "allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Skill]\n---\n\n"
            f"{preamble}\n\n{body}\n", encoding="utf-8")
        (d / "case.yaml").write_text(f'schema_version: "1.1"\nname: {case_id.lower()}\ncontext:\n  scaffold_script: scaffold.sh\n')
        (d / "scaffold.sh").write_text(
            "#!/usr/bin/env bash\nset -euo pipefail\n"
            'G="$(mktemp -d)/g.py"\n'
            f"cat > \"$G\" <<'PYGEN'\n{gen}\nPYGEN\n"
            'python3 -I "$G" "$PWD/data" > /dev/null\nrm -rf "$(dirname "$G")"\n'
            f"cat > data/README.md <<'READMEEOF'\n{readme}\nREADMEEOF\n")
        if ROUND >= 2:
            (d / "graders" / "skill-fired.md").write_text("---\ntype: tool_used\ntool: Skill\nmin: 1\narm: with-only\n---\n")
        for name, pat in graders[case_id].items():
            (d / "graders" / f"{name}.md").write_text(
                f"---\ntype: regex\ntarget:\n  source: file\n  path: answer.md\npattern: '{pat}'\n" + ("flags: i\n" if ROUND >= 2 else "") + "---\n")
    n = len(list((OUT / "evals").iterdir()))
    print(f"harness: {OUT} ({n} cases, {len(list((OUT / 'skills').iterdir()))} skills)")


if __name__ == "__main__":
    main()
