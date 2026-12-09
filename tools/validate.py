#!/usr/bin/env python3
"""Validate skills, pipelines and the plugin marketplace. Standard library only.

Usage: python3 tools/validate.py        exit 1 on errors, 0 otherwise (warnings printed)

Optional: a local, untracked file .staging/banned-terms.txt (one term per line)
lists names that must never appear in published files.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "map"))
from build_map import parse_frontmatter  # noqa: E402

errors, warnings = [], []
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+(?:\.[A-Za-z]{2,})+\b")
ALLOWED_EMAIL = re.compile(r"(noreply|example\.(com|org)|anthropic\.com)", re.I)
SECRET_RE = re.compile(r"(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{30,}|AKIA[0-9A-Z]{16}|xox[bp]-[A-Za-z0-9-]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY)")
LINK_RE = re.compile(r"\]\(((?!https?:|#|mailto:)[^)\s]+)\)")


def err(where, msg):
    errors.append(f"{where}: {msg}")


def warn(where, msg):
    warnings.append(f"{where}: {msg}")


def skill_files():
    for base in ("skills", "extras"):
        yield from sorted((ROOT / base).glob("*/*/SKILL.md"))


names = set()
for path in skill_files():
    rel = path.relative_to(ROOT)
    text = path.read_text(encoding="utf-8")
    meta, body = parse_frontmatter(text)
    folder = path.parent.name
    name = meta.get("name", "")
    desc = meta.get("description", "")
    if not name:
        err(rel, "missing name")
    elif name != folder:
        err(rel, f"name '{name}' does not match folder '{folder}'")
    elif not NAME_RE.match(name) or len(name) > 64:
        err(rel, "name must be kebab-case, at most 64 characters")
    if name in names:
        err(rel, f"duplicate skill name '{name}'")
    names.add(name)
    if not desc:
        err(rel, "missing description")
    else:
        if len(desc) > 1024:
            err(rel, f"description is {len(desc)} characters (max 1024)")
        elif len(desc) > 950:
            warn(rel, f"description is {len(desc)} characters, close to the 1024 limit")
        if "Use when" not in desc:
            err(rel, "description must say when to use the skill ('Use when ...')")
    if not meta.get("license"):
        warn(rel, "missing license")
    lines = text.count("\n") + 1
    if lines > 300:
        err(rel, f"{lines} lines (max 300); move detail to references/")
    elif lines > 250:
        warn(rel, f"{lines} lines; consider moving detail to references/")
    for link in LINK_RE.findall(body):
        target = (path.parent / link.split("#")[0]).resolve()
        if link.split("#")[0] and not target.exists():
            err(rel, f"broken link {link}")

# pipelines
pipes = json.loads((ROOT / "map" / "pipelines.json").read_text(encoding="utf-8"))
cmds = [p.get("command") for p in pipes.get("pipelines", [])]
for c in cmds:
    if not c or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", c):
        err("map/pipelines.json", f"pipeline command '{c}' missing or not kebab-case")
    elif not (ROOT / "pipelines" / "commands" / f"{c}.md").exists():
        err("pipelines/commands", f"missing {c}.md; run python3 map/build_map.py")
if len(set(cmds)) != len(cmds):
    err("map/pipelines.json", "duplicate pipeline command names")
for p in pipes.get("pipelines", []):
    for step in p.get("steps", []):
        if isinstance(step, str) and step not in names:
            err("map/pipelines.json", f"pipeline '{p.get('name')}' uses unknown skill '{step}'")

# README catalog entries (map/catalog.json)
cat_path = ROOT / "map" / "catalog.json"
catalog = json.loads(cat_path.read_text(encoding="utf-8")).get("skills", {}) if cat_path.exists() else {}
for n in sorted(names - set(catalog)):
    err("map/catalog.json", f"no title and summary for skill '{n}'")
for n in sorted(set(catalog) - names):
    err("map/catalog.json", f"entry for unknown skill '{n}'")
for n, entry in catalog.items():
    if not entry.get("title") or not entry.get("summary"):
        err("map/catalog.json", f"'{n}' needs both title and summary")
    elif len(entry["summary"]) > 140:
        warn("map/catalog.json", f"'{n}' summary is {len(entry['summary'])} characters; keep it to one short line")

# front-door router lists every skill
router = ROOT / "pipelines" / "skills" / "product-router" / "SKILL.md"
if not router.exists():
    err("pipelines/skills/product-router", "missing; run python3 map/build_map.py")
else:
    rtext = router.read_text(encoding="utf-8")
    for n in sorted(names):
        if f":{n}`" not in rtext:
            err("pipelines/skills/product-router/SKILL.md", f"does not route to '{n}'; run python3 map/build_map.py")

hook_text = ROOT / "pipelines" / "hooks" / "routing-context.md"
if not hook_text.exists() or "product-router" not in hook_text.read_text(encoding="utf-8"):
    err("pipelines/hooks/routing-context.md", "missing or stale; run python3 map/build_map.py")

# marketplace
mp_path = ROOT / ".claude-plugin" / "marketplace.json"
if mp_path.exists():
    mp = json.loads(mp_path.read_text(encoding="utf-8"))
    covered = set()
    for plugin in mp.get("plugins", []):
        for d in plugin.get("skills", []):
            folder = (ROOT / d).resolve()
            if not folder.is_dir():
                err(".claude-plugin/marketplace.json", f"plugin '{plugin.get('name')}' points to missing {d}")
            covered.add(folder)
    for path in skill_files():
        if path.parent.parent.resolve() not in covered:
            err(".claude-plugin/marketplace.json", f"{path.parent.relative_to(ROOT)} is not in any plugin")
else:
    warn(".claude-plugin/marketplace.json", "missing")

# content safety across published text files
banned_file = ROOT / ".staging" / "banned-terms.txt"
banned = [t.strip().lower() for t in banned_file.read_text(encoding="utf-8").splitlines() if t.strip()] if banned_file.exists() else []
published = [p for p in ROOT.rglob("*") if p.is_file() and p.suffix in {".md", ".json", ".py", ".yaml", ".yml", ".html", ".txt", ".csv"}
             and not any(part in {".git", ".staging", "node_modules", "__pycache__"} for part in p.relative_to(ROOT).parts)]
for p in published:
    rel = p.relative_to(ROOT)
    t = p.read_text(encoding="utf-8", errors="ignore")
    if SECRET_RE.search(t):
        err(rel, "looks like it contains a secret")
    for e in set(EMAIL_RE.findall(t)):
        if not ALLOWED_EMAIL.search(e):
            err(rel, f"contains an email address ({e})")
    low = t.lower()
    for term in banned:
        if term in low:
            err(rel, "contains a banned term (see .staging/banned-terms.txt)")
            break

for w in warnings:
    print(f"warning  {w}")
for e in errors:
    print(f"ERROR    {e}")
print(f"{len(names)} skills checked: {len(errors)} errors, {len(warnings)} warnings")
sys.exit(1 if errors else 0)
