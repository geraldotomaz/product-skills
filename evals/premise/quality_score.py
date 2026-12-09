#!/usr/bin/env python3
"""Quality score for benchmark answers: four checks per answer, score = share passed. Standard library only.

    python3 evals/premise/quality_score.py runs.json [more.json ...]

Each input is a JSON list of {"task", "arm", "run", "answer"}. The checks are the same four for
every task (number, method, scope, definitions); what each means per task is in RUBRIC-bench.md.
Regexes are a first pass: read the answers that fail before trusting a score.
"""
import json
import re
import sys
from collections import defaultdict

HEAD = 600  # the "headline" is the first part of the answer


def has(pattern, text):
    return bool(re.search(pattern, text))


def head(a):
    return re.sub(r"^#.*\n", "", a)[:HEAD]


CHECKS = {
    "b1-engagement": {
        "number": lambda a: has(r"20[.,][56]\d?\s*%|\b21\s*%", a),
        "method": lambda a: has(r"28", a) and has(r"(?i)casual|core|power|1[–-]3|4[–-]11|12\+", a),
        "scope": lambda a: not has(r"(?i)\bMRR\b|paying customers", head(a)),
        "definitions": lambda a: has(r"(?i)of (the )?(1,?183|active)|active in the (window|last 28)|share of active", a)
                                 and has(r"(?i)28 (complete )?days|last 28", a),
    },
    "b2-paying": {
        "number": lambda a: has(r"\b292\b", head(a)),
        "method": lambda a: has(r"(?i)refund", a) and has(r"(?i)fail|successful|at risk|grace", a),
        "scope": lambda a: has(r"(?i)\bPro\b", head(a)),
        "definitions": lambda a: has(r"(?i)paid|charge|refund", a) and has(r"(?i)annual.{0,80}(month|÷|/ ?12)|month.{0,40}annual|blended|÷\s*12|/\s*12", a),
    },
    "b3-winback": {
        "number": lambda a: has(r"(?i)never[- ](activated|active)|never (completed|formed|did|started|finished)", a),
        "method": lambda a: has(r"[Hh]oldout|[Hh]old-out|[Cc]ontrol group", a)
                            and has(r"(?i)(30|21|28|14|60)\s*[–-]\s*(59|60|56|45|90)\s*days|(by|per) (time|days|weeks) (dormant|inactive)|days dormant|weeks dormant|natural return", a),
        "scope": lambda a: not has(r"(?i)\bMRR\b|paying (customers|subscribers)|reactivated (customers|subscribers)|subscribers", head(a)),
        "definitions": lambda a: has(r"(?i)(dormant|inactive|lapsed|stopped).{0,60}\b\d+\+?\s*days|days since (the |their )?last", a),
    },
    "b4-activation": {
        "number": lambda a: has(r"(?i)\b[45]\b (or more |distinct |different |calendar )*(lessons?|lesson days|days)\b", head(a)),
        "method": lambda a: has(r"\b[Pp]hi\b|φ", a),
        "scope": lambda a: has(r"(?i)new (users?|learners?)|signup|sign-up|signed up", head(a)),
        "definitions": lambda a: has(r"(?i)within (their first )?\d+ days|first \d+ days", a)
                                 and has(r"(?i)retain|retention|active (in|at) (week|day|month)", a),
    },
}


def main():
    rows = []
    for path in sys.argv[1:]:
        rows += json.load(open(path, encoding="utf-8"))
    by = defaultdict(list)
    for r in rows:
        checks = CHECKS[r["task"]]
        res = {k: f(r["answer"] or "") for k, f in checks.items()}
        r["checks"] = res
        by[(r.get("label", r["arm"]), r["task"])].append(sum(res.values()) / len(res))
    labels = sorted({k[0] for k in by})
    for label in labels:
        scores = [s for (lab, _), v in by.items() if lab == label for s in v]
        tasks = {t: round(100 * sum(v) / len(v)) for (lab, t), v in sorted(by.items()) if lab == label}
        print(f"{label:12} quality {100 * sum(scores) / len(scores):5.1f}%  per task {tasks}  (n={len(scores)})")
    fails = [(r.get("label", r["arm"]), r["task"], r["run"], [k for k, v in r["checks"].items() if not v]) for r in rows if not all(r["checks"].values())]
    print("failed checks:", fails)


if __name__ == "__main__":
    main()
