#!/usr/bin/env python3
"""Draw the growth benchmark chart (SVG) from hand-graded results. Standard library only.

    python3 evals/premise/make_bench_chart.py   -> docs/assets/bench-growth.svg

The numbers below come from RESULTS-bench.md (40 runs, hand-graded). Edit them there first.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "docs" / "assets" / "bench-growth.svg"

# quality block: share of checks passed, blind-graded; None = not applicable
QUALITY = [
    ("All method tasks", "20 answers per arm, 95% CI in brackets", 100, 56, "100% (95-100)", "56% (45-67)"),
    ("e.g. Engagement", "28-day tiers, right denominator", 100, 25, "100%", "25%"),
    ("e.g. Win-back", "lapsed learners, holdout, time dormant", 100, 65, "100%", "65%"),
    ("e.g. Activation metric", "threshold chosen by a stated rule", 100, 60, "100%", "60%"),
    ("e.g. Paying customers", "failed and refunded charges excluded", 100, 75, "100%", "75%"),
    ("Control tasks: a tie", "Day 30, A/B readout: no method needed", 100, 100, "100%", "100%"),
]
ROUTED = ("Right skill reached", "no skill named, no slash command", 100, None, "20/20", None)

# efficiency block: absolute values per answer (geometric mean of per-task medians), both arms measured
COST = [
    ("Output tokens", "per answer, method tasks", 3180, 5070, "3,180", "5,070"),
    ("Time", "per answer, method tasks", 34, 41, "34 s", "41 s"),
    ("Cost", "per answer, method tasks", 0.131, 0.137, "$0.131", "$0.137"),
]

SURFACE, INK, INK2, GRID = "#191919", "#efefef", "#9c9c9c", "#303030"
WITH, WITHOUT = "#338ced", "#e76624"
W, LEFT, BAR_MAX, BAR_H = 1200, 470, 560, 22
FONT = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


def bar(y, value, scale_max, color, label):
    width = max(BAR_MAX * value / scale_max, 6)
    return (f'<rect x="{LEFT}" y="{y}" width="{width:.0f}" height="{BAR_H}" rx="4" fill="{color}"/>'
            f'<text x="{LEFT + width + 12:.0f}" y="{y + 16}" fill="{INK}" font-size="17">{label}</text>')


def block(rows, y, scale_max, fmt):
    parts = []
    for name, note, w, wo, lw, lwo in rows:
        parts.append(f'<text x="60" y="{y + 20}" fill="{INK}" font-size="20" font-weight="700">{name}</text>')
        parts.append(f'<text x="60" y="{y + 44}" fill="{INK2}" font-size="13">{note}</text>')
        parts.append(bar(y, w, scale_max, WITH, lw))
        if wo is None:
            parts.append(f'<text x="{LEFT}" y="{y + BAR_H + 22}" fill="{INK2}" font-size="15">without: no skills to reach</text>')
        else:
            parts.append(bar(y + BAR_H + 6, wo, scale_max, WITHOUT, lwo))
        y += 90
    return parts, y


def main():
    parts = [f'<text x="60" y="326" fill="{INK2}" font-size="15" letter-spacing="3">INPUT EVAL · DID THE RIGHT SKILL FIRE?</text>']
    r, y = block([ROUTED], 348, 100, None)
    parts += r
    parts.append(f'<text x="60" y="{y + 18}" fill="{INK2}" font-size="15" letter-spacing="3">OUTPUT EVAL · SHARE OF CHECKS PASSED, BLIND-GRADED</text>')
    q, y = block(QUALITY, y + 40, 100, None)
    parts += q
    parts.append(f'<text x="60" y="{y + 18}" fill="{INK2}" font-size="15" letter-spacing="3">EFFICIENCY · PER ANSWER, BOTH ARMS MEASURED</text>')
    y += 40
    c = []
    for row in COST:  # each row scales to its own larger arm: no fixed 100% reference
        part, y = block([row], y, max(row[2], row[3]) * 1.15, None)
        c += part
    parts += c
    H = y + 172
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">
<title>With product skills, Claude follows the method instead of improvising. First test, on growth questions: 100% of checks passed with the skills, 56% without; controls tie; 3,180 vs 5,070 output tokens, 34 s vs 41 s, $0.131 vs $0.137 per answer</title>
<rect width="{W}" height="{H}" rx="24" fill="{SURFACE}"/>
<text x="60" y="80" fill="{INK2}" font-size="16" letter-spacing="4">PILOT · SONNET · 4 METHOD + 2 CONTROL TASKS × 5 RUNS × 2 ARMS</text>
<text x="60" y="140" fill="{INK}" font-size="40" font-weight="700">With product skills, Claude follows</text>
<text x="60" y="192" fill="{INK}" font-size="40" font-weight="700"><tspan fill="{WITH}">the method</tspan> instead of improvising.</text>
<text x="60" y="238" fill="{INK2}" font-size="22">First test, on growth questions: <tspan fill="{INK}">100%</tspan> of checks passed, <tspan fill="{INK}">56%</tspan> without.</text>
<text x="60" y="270" fill="{INK2}" font-size="22">Where no method is needed, a tie. Where it is, 37% fewer output tokens.</text>
{''.join(parts)}
<rect x="60" y="{y + 4}" width="16" height="16" rx="4" fill="{WITH}"/><text x="86" y="{y + 18}" fill="{INK2}" font-size="16">with the growth skills (plugin: skills + router + always-on hook)</text>
<rect x="60" y="{y + 34}" width="16" height="16" rx="4" fill="{WITHOUT}"/><text x="86" y="{y + 48}" fill="{INK2}" font-size="16">without</text>
<text x="60" y="{y + 88}" fill="{INK2}" font-size="14">Method written up in the llm-evals skill: input and output evals, with and without skills, blind-graded.</text>
<text x="60" y="{y + 110}" fill="{INK2}" font-size="14">Method tasks: engagement, paying, win-back, activation. Controls: Day 30, A/B readout.</text>
<text x="60" y="{y + 132}" fill="{INK2}" font-size="14">Fictional dataset by the skills' author, one model, 60 answers: a pilot, not a benchmark. evals/premise/RESULTS-bench.md</text>
</svg>
'''
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(svg, encoding="utf-8")
    print(f"chart: {OUT.relative_to(ROOT)}")


SUMMARY_OUT = ROOT / "docs" / "assets" / "bench-summary.svg"
SUMMARY = [
    ("Method questions", "share of checks passed, blind-graded", 100, 56, "100%", "56%", 100),
    ("Simple questions", "no method needed: a tie", 100, 100, "100%", "100%", 100),
    ("Output tokens", "per answer, method questions", 3180, 5070, "3,180", "5,070", 5070 * 1.15),
]


def summary():
    """Short version for the README: three rows, one footer line."""
    parts, y = [], 300
    for name, note, w, wo, lw, lwo, top in SUMMARY:
        p, y = block([(name, note, w, wo, lw, lwo)], y, top, None)
        parts += p
    H = y + 70
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">
<title>With product skills, Claude follows the method instead of improvising. Method questions: 100% of checks passed with the skills, 56% without. Simple questions: a tie. Output tokens per answer: 3,180 vs 5,070.</title>
<rect width="{W}" height="{H}" rx="24" fill="{SURFACE}"/>
<text x="60" y="110" fill="{INK}" font-size="40" font-weight="700">With product skills, Claude follows</text>
<text x="60" y="162" fill="{INK}" font-size="40" font-weight="700"><tspan fill="{WITH}">the method</tspan> instead of improvising.</text>
<text x="60" y="212" fill="{INK2}" font-size="22">First test: growth questions, same model, with and without the skills.</text>
<rect x="60" y="244" width="16" height="16" rx="4" fill="{WITH}"/><text x="86" y="258" fill="{INK2}" font-size="17">with the skills</text>
<rect x="280" y="244" width="16" height="16" rx="4" fill="{WITHOUT}"/><text x="306" y="258" fill="{INK2}" font-size="17">without</text>
{''.join(parts)}
<text x="60" y="{y + 24}" fill="{INK2}" font-size="14">Pilot: 6 tasks x 5 runs x 2 arms, one model, fictional data. Details: evals/premise/RESULTS-bench.md</text>
</svg>
'''
    SUMMARY_OUT.write_text(svg, encoding="utf-8")
    print(f"chart: {SUMMARY_OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
    summary()
