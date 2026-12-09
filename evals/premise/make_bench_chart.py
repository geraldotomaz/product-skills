#!/usr/bin/env python3
"""Draw the growth benchmark chart (SVG) from hand-graded results. Standard library only.

    python3 evals/premise/make_bench_chart.py   -> docs/assets/bench-growth.svg

The numbers below come from RESULTS-bench.md (40 runs, hand-graded). Edit them there first.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "docs" / "assets" / "bench-growth.svg"

# (task label, what "right" means, with plugin, without plugin), out of 5 runs each
ROWS = [
    ("Engagement", "28-day tiers, right denominator", 5, 0),
    ("Paying customers", "292, failed charges excluded", 5, 2),
    ("Win-back", "lapsed learners + holdout", 5, 1),
    ("Activation metric", "threshold by a stated rule", 5, 0),
]
COST, TIME = 126, 133  # with plugin as % of without (geometric mean of per-task medians)

SURFACE, INK, INK2, GRID = "#191919", "#efefef", "#9c9c9c", "#303030"
WITH, WITHOUT = "#338ced", "#e76624"
W, LEFT, BAR_MAX, BAR_H = 1200, 470, 560, 22
FONT = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


def bar(x, y, value, color, label):
    width = max(BAR_MAX * value / 5, 6)
    return (f'<rect x="{x}" y="{y}" width="{width:.0f}" height="{BAR_H}" rx="4" fill="{color}"/>'
            f'<text x="{x + width + 12:.0f}" y="{y + 16}" fill="{INK}" font-size="17">{label}</text>')


def main():
    parts, y = [], 250
    for name, right, w, wo in ROWS:
        parts.append(f'<text x="60" y="{y + 20}" fill="{INK}" font-size="20" font-weight="700">{name}</text>')
        parts.append(f'<text x="60" y="{y + 44}" fill="{INK2}" font-size="13">{right}</text>')
        parts.append(bar(LEFT, y, w, WITH, f"{w}/5"))
        parts.append(bar(LEFT, y + BAR_H + 6, wo, WITHOUT, f"{wo}/5"))
        y += 96
    total_w, total_wo = sum(r[2] for r in ROWS), sum(r[3] for r in ROWS)
    H = y + 150
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">
<title>Same agent, same broad questions: right answer and method in {total_w} of 20 runs with the growth plugin, {total_wo} of 20 without</title>
<rect width="{W}" height="{H}" rx="24" fill="{SURFACE}"/>
<text x="60" y="80" fill="{INK2}" font-size="16" letter-spacing="4">PILOT BENCHMARK · SONNET · 4 TASKS × 5 RUNS × 2 ARMS</text>
<text x="60" y="140" fill="{INK}" font-size="40" font-weight="700">Same agent, same questions.</text>
<text x="60" y="192" fill="{INK}" font-size="40" font-weight="700">The plugin gets <tspan fill="{WITH}">{total_w}/20</tspan> right, not {total_wo}/20.</text>
<line x1="{LEFT}" y1="236" x2="{LEFT}" y2="{y - 20}" stroke="{GRID}" stroke-width="1"/>
{''.join(parts)}
<rect x="60" y="{y + 4}" width="16" height="16" rx="4" fill="{WITH}"/><text x="86" y="{y + 18}" fill="{INK2}" font-size="16">with the growth plugin (router + hook)</text>
<rect x="520" y="{y + 4}" width="16" height="16" rx="4" fill="{WITHOUT}"/><text x="546" y="{y + 18}" fill="{INK2}" font-size="16">without</text>
<text x="60" y="{y + 62}" fill="{INK2}" font-size="14">Runs with the right answer and method, graded by hand; questions asked without naming any skill.</text>
<text x="60" y="{y + 84}" fill="{INK2}" font-size="14">The plugin costs more: cost {COST}%, time {TIME}% of the no-plugin arm (geometric mean of per-task medians).</text>
<text x="60" y="{y + 106}" fill="{INK2}" font-size="14">Fictional dataset, one model, 40 runs: a pilot, not a benchmark. evals/premise/RESULTS-bench.md</text>
</svg>
'''
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(svg, encoding="utf-8")
    print(f"chart: {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
