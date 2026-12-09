#!/usr/bin/env python3
"""Build map/index.html from the skills, agents and commands in this repo.

Usage: python3 map/build_map.py   (no dependencies; standard library only)

Reads:
  skills/<category>/<name>/SKILL.md
  extras/<category>/<name>/SKILL.md   (optional, stack-specific; marked "extra")
  agents/*.md
  commands/*.md
  map/pipelines.json   (phases, colours, curated pipelines)
"""
import json
import sys
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = json.loads((ROOT / "map" / "pipelines.json").read_text(encoding="utf-8"))


def parse_frontmatter(text):
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", text, re.S)
    if not m:
        return {}, text
    raw, body = m.group(1), m.group(2)
    meta, key, buf, block = {}, None, [], False
    for line in raw.splitlines():
        top = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if top and not line.startswith((" ", "\t")):
            if key:
                meta[key] = " ".join(buf).strip() if block else meta.get(key, "")
            key, val = top.group(1), top.group(2).strip()
            block = val in (">", "|", ">-", "|-", "")
            buf = []
            if not block:
                meta[key] = val.strip("\"'")
        elif key and block:
            buf.append(line.strip())
    if key and block:
        meta[key] = " ".join(buf).strip()
    return meta, body


def collect():
    items = []

    def add(path, kind, category, extra=False):
        meta, body = parse_frontmatter(path.read_text(encoding="utf-8"))
        name = meta.get("name") or (path.parent.name if kind == "skill" else path.stem)
        refs = path.parent / "references" if kind == "skill" else None
        items.append({
            "id": name,
            "name": name,
            "kind": kind,
            "category": category,
            "description": meta.get("description", ""),
            "version": meta.get("version", ""),
            "path": str(path.relative_to(ROOT)),
            "lines": body.count("\n") + 1,
            "references": sorted(p.name for p in refs.glob("*.md")) if refs and refs.is_dir() else [],
            "extra": extra,
            "_body": body,
        })

    for p in sorted((ROOT / "skills").glob("*/*/SKILL.md")):
        add(p, "skill", p.parent.parent.name)
    for p in sorted((ROOT / "extras").glob("*/*/SKILL.md")):
        add(p, "skill", p.parent.parent.name, extra=True)
    for p in sorted((ROOT / "agents").glob("*.md")) if (ROOT / "agents").is_dir() else []:
        add(p, "agent", "review" if "review" in p.stem else "engineering")
    for p in sorted((ROOT / "commands").glob("*.md")) if (ROOT / "commands").is_dir() else []:
        add(p, "command", "engineering")

    names = {i["id"] for i in items}
    for i in items:
        found = set()
        for other in names - {i["id"]}:
            if re.search(r"(?<![\w-])" + re.escape(other) + r"(?![\w-])", i["_body"]):
                found.add(other)
        i["links"] = sorted(found)
        i["phase"] = CONFIG["phase_override"].get(i["id"]) or CONFIG["category_phase"].get(i["category"], "Build")
        del i["_body"]
    return items


def catalog_rows(items):
    """README catalog: one section per phase, human title and one-line summary from map/catalog.json."""
    cat = json.loads((ROOT / "map" / "catalog.json").read_text(encoding="utf-8"))["skills"]
    order = list(cat)
    rows = []
    for phase in CONFIG["phases"]:
        group = [i for i in items if i["kind"] == "skill" and i["phase"] == phase]
        if not group:
            continue
        group.sort(key=lambda i: (i.get("extra", False), order.index(i["name"]) if i["name"] in order else len(order)))
        rows += ["", f"### {phase}", "", "| Skill | Use it to | Plugin |", "|---|---|---|"]
        for i in group:
            entry = cat.get(i["name"], {})
            title = entry.get("title", i["name"])
            summary = entry.get("summary") or re.split(r"(?<=\.)\s", i["description"], maxsplit=1)[0]
            plugin = "engineering-extras" if i.get("extra") else i["category"]
            summary = summary.replace("|", "\\|")
            rows.append(f"| [{title}]({Path(i['path']).parent}/) | {summary} | `{plugin}` |")
    return rows[1:]


def main():
    items = collect()
    data = {"config": CONFIG, "items": items}
    template = (ROOT / "map" / "template.html").read_text(encoding="utf-8")
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    out = template.replace("/*__DATA__*/null", payload)
    (ROOT / "map" / "index.html").write_text(out, encoding="utf-8")
    readme = ROOT / "README.md"
    if readme.exists():
        text = readme.read_text(encoding="utf-8")
        start, end = "<!-- catalog:start -->", "<!-- catalog:end -->"
        if start in text and end in text:
            rows = catalog_rows(items)
            text = text.split(start)[0] + start + "\n" + "\n".join(rows) + "\n" + end + text.split(end)[1]
            n = sum(1 for i in items if i["kind"] == "skill")
            text = re.sub(r"badge/skills-\d+-blue", f"badge/skills-{n}-blue", text)
            text = re.sub(r"\*\*\d+ skills\*\*", f"**{n} skills**", text)
            readme.write_text(text, encoding="utf-8")
    kinds = {}
    for i in items:
        kinds[i["kind"]] = kinds.get(i["kind"], 0) + 1
    print(f"map/index.html: {len(items)} items {kinds}")
    sys.path.insert(0, str(ROOT / "tools"))
    import build_commands
    build_commands.main()
    import build_router
    build_router.main()


if __name__ == "__main__":
    main()
