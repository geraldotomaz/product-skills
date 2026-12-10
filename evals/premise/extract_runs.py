#!/usr/bin/env python3
"""Pull each run's final answer and its cost from a `claude plugin eval` results folder.

    python3 evals/premise/extract_runs.py <aggregate-result.json> [more ...] > runs.json

Needs the runs' traces (`--keep-temp`). The answer is the last version of `answer.md` the agent
wrote: a Write call, an Edit applied to it, or a shell heredoc. Standard library only.
"""
import json
import re
import sys

HEREDOC = re.compile(r"cat\s*>+\s*['\"]?[^\s'\"]*answer\.md['\"]?\s*<<-?\s*['\"]?(\w+)['\"]?\n(.*?)\n\1\s*$", re.S | re.M)


def answer_from_trace(path):
    text, model, skills, scripts = None, None, [], 0
    usage = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            o = json.loads(line)
            if o.get("type") == "system" and "model" in o:
                model = o["model"]
            if o.get("type") == "result":
                usage = o.get("usage", {})
            if o.get("type") != "assistant":
                continue
            for c in o["message"].get("content", []):
                if c.get("type") != "tool_use":
                    continue
                name, inp = c.get("name"), c.get("input", {})
                fp = str(inp.get("file_path") or inp.get("path") or "")
                if name == "Skill":
                    skills.append(inp.get("skill") or inp.get("command"))
                elif name == "Write" and fp.endswith("answer.md"):
                    text = inp.get("content", inp.get("file_text", ""))
                elif name == "Edit" and fp.endswith("answer.md") and text is not None:
                    old, new = inp.get("old_string", ""), inp.get("new_string", "")
                    text = text.replace(old, new) if inp.get("replace_all") else text.replace(old, new, 1)
                elif name == "Bash":
                    cmd = inp.get("command", "")
                    if "retention_metrics.py" in cmd:
                        scripts += 1
                    m = HEREDOC.search(cmd)
                    if m:
                        text = m.group(2)
    return text, model, skills, scripts, usage


def main():
    out = []
    for agg in sys.argv[1:]:
        d = json.load(open(agg))
        for case in d["cases"]:
            for arm, runs in case["arms"].items():
                for i, r in enumerate(runs, 1):
                    text, model, skills, scripts, usage = answer_from_trace(r["tracePath"])
                    out.append({"task": case["name"], "arm": arm, "run": i, "cost": r["costUsd"],
                                "secs": r["durationSeconds"], "out": usage.get("output_tokens"),
                                "model": model, "skills": skills, "script": scripts, "error": r["error"],
                                "answer": text})
    json.dump(out, sys.stdout, indent=1)
    missing = [f"{x['task']}/{x['arm']}/{x['run']}" for x in out if not x["answer"]]
    print(f"{len(out)} runs, {len(missing)} without an answer {missing}", file=sys.stderr)


if __name__ == "__main__":
    main()
