#!/usr/bin/env python3
"""Draw the README diagrams (SVG) from map/catalog.json and map/pipelines.json. Standard library only.

    python3 map/make_diagrams.py
        -> docs/assets/readme/phases.svg     every skill, by phase
        -> docs/assets/readme/pipeline.svg   one pipeline, step by step, with its human gate

Same look as evals/premise/make_bench_chart.py. Rerun after adding a skill or changing a pipeline.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "docs" / "assets" / "readme"
CATALOG = json.loads((ROOT / "map" / "catalog.json").read_text())["skills"]
PIPES = json.loads((ROOT / "map" / "pipelines.json").read_text())

W, L = 1200, 72
R = W - L
BG, INK, MUTED, RULE, SURFACE = "#0F1318", "#F2F3F5", "#9CA3AF", "#292F38", "#181E26"
ACCENT, GATE = "#568DFF", "#F0B429"
FONT = "Inter, Geist, -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
DISPLAY = "'Source Serif 4', 'Source Serif Pro', Charter, 'Iowan Old Style', Georgia, serif"

PIPELINE = "growth-diagnosis"
# what each step does in this pipeline (the pipeline data names skills only)
STEP_NOTE = {
    "product-analytics": "trust the numbers",
    "growth-model": "find the lever",
    "retention": "see who stays",
    "conversion-optimization": "rank the fixes",
}
REPEAT_NOTE = {"experimentation": ("design the test", "read the result")}


def t(x, y, text, size, color=INK, weight=400, family=None, anchor="start", extra=""):
    fam = f' font-family="{family}"' if family else ""
    return (f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" font-size="{size}" font-weight="{weight}"{fam}'
            f' text-anchor="{anchor}"{extra}>{text}</text>')


def svg(body, height, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height}" viewBox="0 0 {W} {height}" '
            f'font-family="{FONT}">\n<title>{title}</title>\n<rect width="{W}" height="{height}" fill="{BG}"/>\n'
            + "\n".join(body) + "\n</svg>\n")


def write(name, text):
    ASSETS.mkdir(parents=True, exist_ok=True)
    (ASSETS / name).write_text(text, encoding="utf-8")
    print(f"diagram: {(ASSETS / name).relative_to(ROOT)}")


def skills_by_phase():
    """Phase of each catalog skill, as the map computes it: override first, then the category's phase."""
    where = {}
    for top in ("skills", "extras"):
        for f in sorted((ROOT / top).glob("*/*/SKILL.md")):
            where[f.parent.name] = (f.parent.parent.name, top == "extras")
    phases = {p: [] for p in PIPES["phases"]}
    for name in CATALOG:
        cat, extra = where[name]
        phase = PIPES["phase_override"].get(name, PIPES["category_phase"][cat])
        phases[phase].append((CATALOG[name]["title"], extra))
    return phases


def chip_w(text):
    return 15 * 0.56 * len(text) + 32


def phases():
    data = skills_by_phase()
    n = sum(len(v) for v in data.values())
    b = [t(L, 72, "HOW IT WORKS", 13, MUTED, 600, extra=' letter-spacing="1.2"'),
         t(L, 124, f"{n} skills, one method each, across the product cycle", 36, INK, 600, DISPLAY),
         t(L, 160, "Ask in plain words. The agent loads the skill that matches and follows its method.", 17, MUTED)]
    y, x0 = 224, L + 200
    rows = list(data.items())
    for i, (phase, items) in enumerate(rows):
        # chips, wrapped to the width
        lines, cur, cx = [], [], x0
        for title, extra in items:
            w = chip_w(title)
            if cx + w > R and cur:
                lines.append(cur)
                cur, cx = [], x0
            cur.append((title, extra, cx, w))
            cx += w + 10
        lines.append(cur)
        h = len(lines) * 46 - 10
        if i:
            b.append(f'<line x1="{L}" y1="{y - 18}" x2="{R}" y2="{y - 18}" stroke="{RULE}"/>')
        b.append(t(L, y + 24, f"{i + 1:02d}", 13, MUTED, 600))
        b.append(t(L + 36, y + 25, phase, 20, INK, 600, DISPLAY))
        for k, line in enumerate(lines):
            cy = y + k * 46
            for title, extra, cx, w in line:
                dash = ' stroke-dasharray="4 3"' if extra else ""
                fill = BG if extra else SURFACE
                b.append(f'<rect x="{cx:.0f}" y="{cy}" width="{w:.0f}" height="36" rx="18" fill="{fill}" '
                         f'stroke="{RULE if not extra else MUTED}"{dash}/>')
                b.append(t(cx + w / 2, cy + 23, title, 15, INK, 500, anchor="middle"))
        y += h + 36
    b.append(t(L, y + 8, "Dashed: stack-specific extras (Python, Next.js, Playwright), not installed by default.", 13, MUTED))
    alt = "Product skills by phase. " + " ".join(
        f"{p}: {', '.join(x for x, _ in v)}." for p, v in data.items())
    write("phases.svg", svg(b, y + 48, alt))


def pipeline():
    p = next(x for x in PIPES["pipelines"] if x["command"] == PIPELINE)
    seen, steps = {}, []
    for s in p["steps"]:
        if isinstance(s, dict):
            steps.append(("gate", "You approve", "the test launch"))
            continue
        k = seen.get(s, 0)
        seen[s] = k + 1
        note = REPEAT_NOTE[s][k] if s in REPEAT_NOTE else STEP_NOTE.get(s, "")
        steps.append(("skill", CATALOG[s]["title"], note))
    b = [t(L, 72, "PIPELINES", 13, MUTED, 600, extra=' letter-spacing="1.2"'),
         t(L, 124, p["name"], 36, INK, 600, DISPLAY),
         t(L, 160, p["goal"], 17, MUTED),
         t(L, 208, f"/pipelines:{PIPELINE}", 16, ACCENT, 600,
           family="ui-monospace, SFMono-Regular, Menlo, monospace")]
    gap, pad = 18, 12
    nw = (R - L - gap * (len(steps) - 1)) / len(steps)
    y, h = 248, 112
    for i, (kind, name, note) in enumerate(steps):
        x = L + i * (nw + gap)
        gate = kind == "gate"
        stroke = GATE if gate else RULE
        b.append(f'<rect x="{x:.0f}" y="{y}" width="{nw:.0f}" height="{h}" rx="8" fill="{SURFACE}" stroke="{stroke}"'
                 f'{" stroke-width=\"2\"" if gate else ""}/>')
        b.append(t(x + pad, y + 30, f"{i + 1}  \u270b" if gate else f"{i + 1}", 13, GATE if gate else MUTED, 600))
        words, lines, cur = name.split(), [], ""
        for w in words:  # wrap the title to the box
            if cur and len(cur) + 1 + len(w) > 13:
                lines.append(cur)
                cur = w
            else:
                cur = f"{cur} {w}".strip()
        lines.append(cur)
        for j, line in enumerate(lines):
            b.append(t(x + pad, y + 56 + j * 20, line, 14, INK, 600))
        b.append(t(x + pad, y + h - 14, note, 13, GATE if gate else MUTED))
        if i < len(steps) - 1:
            ax = x + nw + 3
            b.append(f'<path d="M{ax:.0f},{y + h / 2} h{gap - 6} m-5,-5 l5,5 l-5,5" fill="none" stroke="{MUTED}" '
                     f'stroke-width="1.5"/>')
    y += h + 48
    b.append(t(L, y, "Each step saves its output to pipeline-runs/ and hands it to the next. "
                     "At ✋ the run stops until you answer.", 15, MUTED))
    alt = (f"{p['name']} pipeline, /pipelines:{PIPELINE}: " +
           " then ".join(f"{n} ({m})" for _, n, m in steps) + ". The run stops at the human gate until you answer.")
    write("pipeline.svg", svg(b, y + 40, alt))


if __name__ == "__main__":
    phases()
    pipeline()
