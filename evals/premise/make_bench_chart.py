#!/usr/bin/env python3
"""Draw the growth benchmark charts (SVG) from the graded results. Standard library only.

    python3 evals/premise/make_bench_chart.py
        -> docs/assets/bench-summary.svg   all-in-one version
        -> docs/assets/readme/hero.svg, numbers.svg   the README's top image and Numbers section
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
# design tokens (dark, for GitHub); spacing on an 8px grid
BG, INK, MUTED, RULE, SURFACE = "#0F1318", "#F2F3F5", "#9CA3AF", "#292F38", "#181E26"
WITH, WITHOUT = "#568DFF", "#555B65"
FONT = "Inter, Geist, -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
DISPLAY = "'Source Serif 4', 'Source Serif Pro', Charter, 'Iowan Old Style', Georgia, serif"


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


HERO = ("56%", "100%", "Accuracy score", "+44 percentage points")
SECONDARY = [("\u221237%", "output tokens"), ("\u221217%", "response time"), ("\u22124.4%", "cost per answer")]
DUMBBELL = [("Engagement", 25, 100), ("Activation metric", 60, 100), ("Win-back", 65, 100), ("Paying customers", 75, 100)]
# 95% Wilson intervals on 20 checks per question per arm (5 runs x 4 checks)
RANGE = {25: "11\u201347%", 60: "39\u201378%", 65: "43\u201382%", 75: "53\u201389%", 100: "84\u2013100%"}
TABLE = [("Output tokens", "5,070", "3,180"), ("Response time", "41 s", "34 s"), ("Cost per answer", "$0.137", "$0.131")]
FOOTER = (
    "Model: Claude Sonnet in Claude Code, December 2026. 4 method and 2 simple questions, 5 runs per arm, 60 answers, one fictional dataset.",
    "Score: share of four checks passed per answer (number, method, scope, definitions), graded blind. A pilot, not a benchmark.",
)


def t(x, y, text, size, color=INK, weight=400, family=None, anchor="start", extra=""):
    fam = f' font-family="{family}"' if family else ""
    return (f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" font-size="{size}" font-weight="{weight}"{fam}'
            f' text-anchor="{anchor}"{extra}>{text}</text>')


L, R = 72, W - 72
SUMMARY_ALT = (
    "Product Skills, experiment 01. Same model, better methodology: accuracy score 56% without "
    "product skills, 100% with them (+44 percentage points); 37% fewer output tokens, 17% less response "
    "time, 4.4% lower cost per answer. By question, without vs with: engagement 25 vs 100, activation "
    "60 vs 100, win-back 65 vs 100, paying customers 75 vs 100. No observed regression on two simple questions.")


def part_title(b, y=88):
    b += [t(L, y, "PRODUCT SKILLS / EXPERIMENT 01", 13, MUTED, 600, extra=' letter-spacing="1.2"'),
          t(L, y + 64, "Same model. Better methodology.", 52, INK, 600, DISPLAY),
          t(L, y + 112, "Evaluating Claude with and without product skills on growth questions.", 19, MUTED)]
    return y + 248


def part_hero(b, y):
    """The one result that matters, then the secondary metrics, smaller. y is the hero baseline."""
    b.append(t(L, y, f'<tspan fill="{MUTED}">{HERO[0]}</tspan><tspan fill="{MUTED}" dx="24">\u2192</tspan>'
                     f'<tspan dx="24">{HERO[1]}</tspan>', 104, INK, 600, DISPLAY))
    b.append(t(L, y + 48, HERO[2], 20, INK, 500))
    b.append(t(L + 176, y + 48, HERO[3], 20, WITH, 600))
    for i, (fig, label) in enumerate(SECONDARY):
        x = L + i * 248
        b.append(t(x, y + 136, fig, 36, INK, 600, DISPLAY))
        b.append(t(x, y + 168, label, 16, MUTED))
    return y + 240


def part_dumbbell(b, y, rule=True):
    """Per-question score, sorted by improvement. y is the top rule."""
    if rule:
        b.append(f'<line x1="{L}" y1="{y}" x2="{R}" y2="{y}" stroke="{RULE}"/>')
    b.append(t(L, y + 56, "Where the method made the difference", 26, INK, 600, DISPLAY))
    b.append(t(L, y + 88, "Score per question, without and with the skills, likely range (95% interval), sorted by improvement.", 16, MUTED))
    x0, x1 = 328, 936
    sx = lambda v: x0 + (x1 - x0) * v / 100
    y += 144
    b.append(t(sx(25), y - 8, "without", 13, MUTED, anchor="middle"))
    b.append(t(sx(100), y - 8, "with skills", 13, WITH, anchor="middle"))
    b.append(t(R, y - 8, "change", 13, MUTED, anchor="end"))
    y += 24
    for label, wo, w in DUMBBELL:
        b.append(t(L, y + 6, label, 17, INK))
        b.append(f'<line x1="{sx(wo):.0f}" y1="{y}" x2="{sx(w):.0f}" y2="{y}" stroke="{WITHOUT}" stroke-width="2"/>')
        b.append(f'<circle cx="{sx(wo):.0f}" cy="{y}" r="8" fill="{WITHOUT}"/>')
        b.append(f'<circle cx="{sx(w):.0f}" cy="{y}" r="8" fill="{WITH}"/>')
        b.append(t(sx(wo) - 16, y + 5, RANGE[wo], 15, MUTED, anchor="end"))
        b.append(t(sx(w) + 16, y + 5, RANGE[w], 15, INK))
        b.append(t(R, y + 6, f"+{w - wo} pp", 17, WITH, 600, anchor="end"))
        y += 56
    b.append(t(sx(50), y - 12, "Accuracy score: share of the four checks passed per answer (number, method, scope, definitions)",
               13, MUTED, anchor="middle"))
    return y + 40


def part_efficiency(b, y):
    """Efficiency table and the control note. y is the top rule."""
    b.append(f'<line x1="{L}" y1="{y}" x2="{R}" y2="{y}" stroke="{RULE}"/>')
    ty = y + 56
    b.append(t(L, ty, "Efficiency per answer, method questions", 17, INK, 600))
    c1, c2 = 448, 584
    b.append(t(c1, ty + 40, "Without", 13, MUTED, anchor="end"))
    b.append(t(c2, ty + 40, "With skills", 13, MUTED, anchor="end"))
    for i, (m, wo, w) in enumerate(TABLE):
        ry = ty + 80 + i * 40
        b.append(f'<line x1="{L}" y1="{ry - 28}" x2="{c2}" y2="{ry - 28}" stroke="{RULE}"/>')
        b.append(t(L, ry, m, 16, INK))
        b.append(t(c1, ry, wo, 16, MUTED, anchor="end"))
        b.append(t(c2, ry, w, 16, INK, 600, anchor="end"))
    nx, nw = 656, R - 656
    b.append(f'<rect x="{nx}" y="{y + 32}" width="{nw}" height="168" rx="4" fill="{SURFACE}"/>')
    b.append(t(nx + 32, y + 88, "No observed regression on simple questions.", 18, INK, 600))
    b.append(t(nx + 32, y + 124, "Day 30 retention and an A/B test readout:", 16, MUTED))
    b.append(t(nx + 32, y + 150, "100% with and without the skills.", 16, MUTED))
    b.append(t(nx + 32, y + 176, "Tested on these two questions only.", 14, MUTED))
    return y + 256


def part_footer(b, y):
    b.append(f'<line x1="{L}" y1="{y}" x2="{R}" y2="{y}" stroke="{RULE}"/>')
    for i, line in enumerate(FOOTER):
        b.append(t(L, y + 40 + i * 24, line, 13, MUTED))
    return y + 104


def summary():
    """All-in-one visual (kept for links): headline, hero, breakdown, efficiency, footer."""
    b = []
    y = part_hero(b, part_title(b))
    y = part_efficiency(b, part_dumbbell(b, y))
    write("bench-summary.svg", svg(b, part_footer(b, y), SUMMARY_ALT))


def hero():
    """README top image: headline and the result, nothing else."""
    b = []
    y = part_hero(b, part_title(b))
    write("readme/hero.svg", svg(b, y - 24,
          "Same model, better methodology. Accuracy score 56% without product skills, 100% with them "
          "(+44 percentage points); 37% fewer output tokens, 17% less response time, 4.4% lower cost per answer."))


def numbers():
    """README Numbers section: per-question breakdown, efficiency, method footer."""
    b = []
    y = part_efficiency(b, part_dumbbell(b, 8, rule=False))
    write("readme/numbers.svg", svg(b, part_footer(b, y),
          "Where the method made the difference, without vs with the skills, 95% intervals: engagement 11 to 47% "
          "vs 84 to 100%, activation 39 to 78% vs 84 to 100%, win-back 43 to 82% vs 84 to 100%, paying customers "
          "53 to 89% vs 84 to 100%. Per answer: 5,070 vs 3,180 output tokens, 41 vs 34 s, $0.137 vs $0.131. "
          "No observed regression on two simple questions."))


# Before / after: one engagement answer per arm from experiment 01, quoted from the run, trimmed.
BA_QUESTION = "How engaged are our learners?"
BA_WITHOUT = {
    "head": ["\u201cVery engaged. [\u2026] About three in four", "learners are active in any given month.\u201d"],
    "rows": [("Window", "calendar month (November)"),
             ("Active", "any session start or lesson"),
             ("Share of", "everyone who ever signed up"),
             ("Tiers", "none: one blended average")],
    "score": "25%",
}
BA_WITH = {
    "head": ["\u201cEngagement is healthy among learners who", "are active, but about 3 in 10 have gone quiet.\u201d"],
    "rows": [("Window", "last 28 complete days"),
             ("Active", "completed a lesson (the core action)"),
             ("Share of", "learners active in the window"),
             ("Tiers", "casual, core, power; inactive apart")],
    "score": "100%",
}
TIERS = [("Casual 1\u20133 days", 31.3, "#9DBEFF"), ("Core 4\u201311", 48.2, "#568DFF"), ("Power 12+", 20.5, "#2F63D6")]


def beforeafter():
    """README Before / after: the same question, answered without and with the skills."""
    b = [t(L, 72, "SAME QUESTION, SAME MODEL, SAME DATA", 13, MUTED, 600, extra=' letter-spacing="1.2"'),
         t(L, 128, f"\u201c{BA_QUESTION}\u201d", 40, INK, 600, DISPLAY)]
    gap, top = 32, 176
    cw = (R - L - gap) // 2
    for i, (arm, data, accent, label) in enumerate(((0, BA_WITHOUT, WITHOUT, "Without skills"),
                                                     (1, BA_WITH, WITH, "With the retention skill"))):
        x = L + i * (cw + gap)
        h = 512
        b.append(f'<rect x="{x}" y="{top}" width="{cw}" height="{h}" rx="6" fill="{SURFACE}"/>')
        b.append(f'<rect x="{x}" y="{top}" width="{cw}" height="4" rx="2" fill="{accent}"/>')
        b.append(t(x + 32, top + 48, label, 15, WITH if i else MUTED, 600))
        for j, line in enumerate(data["head"]):
            b.append(t(x + 32, top + 92 + j * 30, line, 21, INK, 600, DISPLAY))
        ry = top + 176
        for k, v in data["rows"]:
            b.append(f'<line x1="{x + 32}" y1="{ry - 26}" x2="{x + cw - 32}" y2="{ry - 26}" stroke="{RULE}"/>')
            b.append(t(x + 32, ry, k, 14, MUTED))
            b.append(t(x + 132, ry, v, 15, INK))
            ry += 44
        if i:  # the tiers it reported, as one stacked bar
            bx, bw, by = x + 32, cw - 64, ry - 6
            b.append(t(bx, by, "Share of active learners, by days active in 28", 13, MUTED))
            cx = bx
            for name, share, color in TIERS:
                w = bw * share / 100 - 2
                b.append(f'<rect x="{cx:.1f}" y="{by + 14}" width="{w:.1f}" height="14" rx="2" fill="{color}"/>')
                b.append(t(cx, by + 50, f"{name}", 13, INK))
                b.append(t(cx, by + 68, f"{share:.1f}%", 13, MUTED))
                cx += w + 2
        else:
            b.append(t(x + 32, ry - 6, "No breakdown: power users and casual users", 13, MUTED))
            b.append(t(x + 32, ry + 14, "are averaged together.", 13, MUTED))
        b.append(t(x + cw - 32, top + h - 32, f"{data['score']} of checks passed", 15, WITH if i else MUTED, 600, anchor="end"))
    y = top + 512 + 48
    b.append(t(L, y, "One of five answers per arm, quoted and trimmed. Score: share of the four checks passed across all five runs, graded blind.", 13, MUTED))
    write("readme/beforeafter.svg", svg(b, y + 40,
          "Same question, same model, same data: how engaged are our learners? Without skills: very engaged, "
          "about three in four active in a calendar month, counting any session over everyone who ever signed up, "
          "no tiers; 25% of checks passed. With the retention skill: healthy among active learners but about 3 in 10 "
          "have gone quiet; last 28 complete days, a completed lesson as the core action, shares over active learners, "
          "casual 31.3%, core 48.2%, power 20.5%, inactive reported apart; 100% of checks passed."))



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
    hero()
    numbers()
    beforeafter()
    full()
