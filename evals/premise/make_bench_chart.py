#!/usr/bin/env python3
"""Draw the growth benchmark charts (SVG) from the graded results. Standard library only.

    python3 evals/premise/make_bench_chart.py
        -> docs/assets/bench-summary.svg   short version for the README
        -> docs/assets/bench-growth.svg    full results by task

The numbers below come from RESULTS-bench.md. Edit them there first.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
ASSETS = ROOT / "docs" / "assets"

TITLE = ("With product skills, Claude follows", "the method instead of improvising.")
SUBTITLE = "First test: growth questions, same model, with and without the skills."

# (label, with, without, with label, without label, scale top)
SUMMARY = [
    ("Method questions", 100, 56, "100%", "56%", 100),
    ("Simple questions (a tie)", 100, 100, "100%", "100%", 100),
    ("Output tokens per answer", 3180, 5070, "3,180", "5,070", 5070),
]
FULL = [
    ("Quality on method questions", [
        ("All method questions", 100, 56, "100%", "56%", 100),
        ("Engagement", 100, 25, "100%", "25%", 100),
        ("Win-back", 100, 65, "100%", "65%", 100),
        ("Activation metric", 100, 60, "100%", "60%", 100),
        ("Paying customers", 100, 75, "100%", "75%", 100),
    ]),
    ("Simple questions: the skills stay out of the way", [
        ("Day 30 retention, A/B readout", 100, 100, "100%", "100%", 100),
    ]),
    ("Per answer, method questions", [
        ("Output tokens", 3180, 5070, "3,180", "5,070", 5070),
        ("Time", 34, 41, "34 s", "41 s", 41),
        ("Cost", 0.131, 0.137, "$0.131", "$0.137", 0.137),
    ]),
]

W, PAD = 1200, 64
LABEL_W, BAR_MAX, BAR_H, GAP = 330, 640, 16, 5
# dark, to sit on GitHub's dark page; the accent is lifted for a dark ground, the baseline stays neutral
BG, INK, MUTED, RULE = "#0d1117", "#f0f3f6", "#9198a1", "#30363d"
WITH, WITHOUT = "#4c8dff", "#4a5058"
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
DISPLAY = "Charter, 'Iowan Old Style', Georgia, serif"  # a display face, not the system face


def header():
    return [
        f'<text x="{PAD}" y="84" fill="{INK}" font-family="{DISPLAY}" font-size="36" font-weight="700">{TITLE[0]}</text>',
        f'<text x="{PAD}" y="130" fill="{INK}" font-family="{DISPLAY}" font-size="36" font-weight="700">{TITLE[1]}</text>',
        f'<text x="{PAD}" y="170" fill="{MUTED}" font-size="18">{SUBTITLE}</text>',
        f'<rect x="{PAD}" y="196" width="12" height="12" fill="{WITH}"/>'
        f'<text x="{PAD + 20}" y="207" fill="{INK}" font-size="15">with the skills</text>',
        f'<rect x="{PAD + 160}" y="196" width="12" height="12" fill="{WITHOUT}"/>'
        f'<text x="{PAD + 180}" y="207" fill="{INK}" font-size="15">without</text>',
    ]


def row(y, label, w, wo, lw, lwo, top):
    x0 = PAD + LABEL_W
    parts = [f'<text x="{PAD}" y="{y + BAR_H + 4}" fill="{INK}" font-size="17">{label}</text>']
    for i, (value, color, text) in enumerate(((w, WITH, lw), (wo, WITHOUT, lwo))):
        by = y + i * (BAR_H + GAP)
        width = max(BAR_MAX * value / top, 3)
        parts.append(f'<path d="{bar_path(x0, by, width)}" fill="{color}"/>')
        parts.append(f'<text x="{x0 + width + 10:.0f}" y="{by + 13}" fill="{INK}" font-size="14">{text}</text>')
    return parts, y + 2 * BAR_H + GAP + 30


def bar_path(x, y, w, r=2):
    """A bar square at the baseline, rounded only at the data end."""
    return (f"M{x},{y} H{x + w - r:.1f} Q{x + w:.1f},{y} {x + w:.1f},{y + r} "
            f"V{y + BAR_H - r} Q{x + w:.1f},{y + BAR_H} {x + w - r:.1f},{y + BAR_H} H{x} Z")


def svg(body, height, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height}" '
            f'viewBox="0 0 {W} {height}" font-family="{FONT}" style="font-variant-numeric: tabular-nums">\n<title>{title}</title>\n'
            f'<rect width="{W}" height="{height}" fill="{BG}"/>\n' + "\n".join(body) + "\n</svg>\n")


def write(name, text):
    out = ASSETS / name
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"chart: {out.relative_to(ROOT)}")


STATS = [  # (figure, smaller figure beside it, qualifier lines)
    ("100%", "vs 56%", ("of method checks passed", "with the skills, vs without")),
    ("Tie", "", ("on simple questions: the skills", "stay out of the way")),
    ("\u221237%", "", ("output tokens per answer,", "3,180 vs 5,070")),
]
EXAMPLES = [("Engagement", 100, 25), ("Win-back", 100, 65), ("Activation metric", 100, 60), ("Paying customers", 100, 75)]


def summary():
    """Infographic for the README: a stat row, then where the gap is."""
    body = [
        f'<text x="{PAD}" y="88" fill="{INK}" font-family="{DISPLAY}" font-size="36" font-weight="700">{TITLE[0]}</text>',
        f'<text x="{PAD}" y="134" fill="{INK}" font-family="{DISPLAY}" font-size="36" font-weight="700">{TITLE[1]}</text>',
        f'<text x="{PAD}" y="176" fill="{MUTED}" font-size="18">{SUBTITLE}</text>',
        f'<line x1="{PAD}" y1="214" x2="{W - PAD}" y2="214" stroke="{RULE}"/>',
    ]
    col = (W - 2 * PAD) / 3
    for i, (big, small, lines) in enumerate(STATS):
        x = PAD + i * col
        if i:
            body.append(f'<line x1="{x - 24:.0f}" y1="246" x2="{x - 24:.0f}" y2="392" stroke="{RULE}"/>')
        body.append(f'<text x="{x:.0f}" y="314" fill="{INK}" font-family="{DISPLAY}" font-size="68" font-weight="700">{big}'
                    + (f'<tspan fill="{MUTED}" font-size="26" font-weight="400" dx="12">{small}</tspan>' if small else "")
                    + "</text>")
        for j, line in enumerate(lines):
            body.append(f'<text x="{x:.0f}" y="{352 + j * 24}" fill="{MUTED}" font-size="17">{line}</text>')
    y = 424
    body.append(f'<line x1="{PAD}" y1="{y}" x2="{W - PAD}" y2="{y}" stroke="{RULE}"/>')
    body.append(f'<text x="{PAD}" y="{y + 50}" fill="{INK}" font-family="{DISPLAY}" font-size="24" font-weight="700">Where the method made the difference</text>')
    lx = W - PAD - 300
    body.append(f'<rect x="{lx}" y="{y + 36}" width="12" height="12" fill="{WITH}"/><text x="{lx + 20}" y="{y + 47}" fill="{INK}" font-size="15">with the skills</text>')
    body.append(f'<rect x="{lx + 160}" y="{y + 36}" width="12" height="12" fill="{WITHOUT}"/><text x="{lx + 180}" y="{y + 47}" fill="{INK}" font-size="15">without</text>')
    y += 84
    for label, w, wo in EXAMPLES:
        parts, y = row(y, label, w, wo, f"{w}%", f"{wo}%", 100)
        body += parts
    write("bench-summary.svg", svg(body, y + 16,
          "With product skills, Claude follows the method instead of improvising. 100% of method checks passed "
          "with the skills vs 56% without; a tie on simple questions; 37% fewer output tokens per answer "
          "(3,180 vs 5,070). By question, with vs without: engagement 100 vs 25, win-back 100 vs 65, "
          "activation 100 vs 60, paying customers 100 vs 75."))


def full():
    body, y = header(), 250
    for section, rows in FULL:
        body.append(f'<line x1="{PAD}" y1="{y}" x2="{W - PAD}" y2="{y}" stroke="{RULE}"/>')
        body.append(f'<text x="{PAD}" y="{y + 40}" fill="{INK}" font-family="{DISPLAY}" font-size="22" font-weight="700">{section}</text>')
        y += 66
        for r in rows:
            parts, y = row(y, *r)
            body += parts
    write("bench-growth.svg", svg(body, y + 20,
          "Growth benchmark by task. Method questions: 100% vs 56% of checks passed (engagement 100 vs 25, "
          "win-back 100 vs 65, activation 100 vs 60, paying customers 100 vs 75). Simple questions: a tie. "
          "Per answer on method questions: 3,180 vs 5,070 output tokens, 34 s vs 41 s, $0.131 vs $0.137."))


if __name__ == "__main__":
    summary()
    full()
