#!/usr/bin/env python3
"""Mine Reddit through the Arctic Shift archive API.

Modes (all driven by config.json -> "reddit"):
  full_subs     top threads by engagement from dedicated communities
  keyword_subs  keyword sweep across generalist communities
  brands        competitor-mention hunt

Usage: python3 reddit_mine.py config.json [full|keywords|brands]   (default: all)
Writes JSON per mode to <out_dir>/reddit/ and a _summary.json at the end.
Respect the archive's rate limits: never run two collections in parallel.
HTTP 403 or 429 stops the run (a block or a rate limit is a "no"); results saved so far are kept.
"""
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://arctic-shift.photon-reddit.com/api"


def load_config():
    if len(sys.argv) < 2:
        sys.exit("usage: reddit_mine.py config.json [full|keywords|brands]")
    with open(sys.argv[1], encoding="utf-8") as f:
        return json.load(f)


CFG = load_config()
R = CFG.get("reddit", {})
AFTER = CFG["after"]
UA = CFG.get("user_agent", "market-mining-research/1.0")
OUT = os.path.join(CFG.get("out_dir", "./corpus"), "reddit")
MODES = sys.argv[2:] or ["full", "keywords", "brands"]


def get(url, retries=6):
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=50) as r:
                data = json.load(r)
            if data.get("error"):
                raise RuntimeError(data["error"])
            return data
        except urllib.error.HTTPError as e:
            if e.code in (403, 429):
                sys.exit(f"stopped: HTTP {e.code} from the archive. Do not retry around a block or rate limit; "
                         "wait, check the archive's terms, and resume later.")
            wait = 15 * (attempt + 1)
            print(f"  retry {attempt + 1} in {wait}s (HTTP {e.code})", file=sys.stderr, flush=True)
            time.sleep(wait)
        except Exception as e:  # noqa: BLE001 - timeouts, 5xx bodies, archive errors: back off
            wait = 15 * (attempt + 1)
            print(f"  retry {attempt + 1} in {wait}s ({e})", file=sys.stderr, flush=True)
            time.sleep(wait)
    return None


def posts_page(**params):
    d = get(f"{BASE}/posts/search?{urllib.parse.urlencode(params)}")
    return (d or {}).get("data") or []


def all_posts(sub):
    posts, after = [], AFTER
    while True:
        batch = posts_page(subreddit=sub, after=after, limit=100, sort="asc")
        posts.extend(batch)
        if len(batch) < 100:
            return posts
        after = str(int(max(p["created_utc"] for p in batch)) + 1)
        time.sleep(0.6)


def top_comments(post_id, keep):
    d = get(f"{BASE}/comments/search?{urllib.parse.urlencode({'link_id': post_id, 'limit': 100})}")
    cs = [c for c in (d or {}).get("data") or [] if c.get("body") not in (None, "", "[removed]", "[deleted]")]
    cs.sort(key=lambda c: c.get("score", 0), reverse=True)
    return [{"body": c["body"][:2500], "score": c.get("score", 0)} for c in cs[:keep]]


def slim(p, **extra):
    return {
        "id": p["id"], "subreddit": p.get("subreddit"), "title": p.get("title", ""),
        "selftext": (p.get("selftext") or "")[:4000], "score": p.get("score", 0),
        "num_comments": p.get("num_comments", 0), "created_utc": p.get("created_utc"),
        "url": f"https://reddit.com{p.get('permalink', '')}", **extra,
    }


def rank(items):
    return sorted(items, key=lambda t: t["num_comments"] * 3 + t["score"], reverse=True)


def attach(threads, keep):
    for i, t in enumerate(threads):
        t["comments"] = top_comments(t["id"], keep) if t["num_comments"] else []
        if (i + 1) % 25 == 0:
            print(f"  comments {i + 1}/{len(threads)}", file=sys.stderr, flush=True)
        time.sleep(0.6)


def save(name, data):
    with open(os.path.join(OUT, f"{name}.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)


os.makedirs(OUT, exist_ok=True)
summary = {}
keep_c = R.get("comments_per_thread", 40)

if "full" in MODES:
    for sub, keep in R.get("full_subs", {}).items():
        print(f"== full {sub}", file=sys.stderr, flush=True)
        posts = [slim(p) for p in all_posts(sub) if p.get("title")]
        threads = rank(posts)[:keep]
        attach(threads, keep_c)
        save(f"full_{sub}", threads)
        summary[f"full_{sub}"] = {"posts_in_window": len(posts), "kept": len(threads)}

if "keywords" in MODES and R.get("keywords"):
    print("== keyword sweep", file=sys.stderr, flush=True)
    seen, hits = set(), []
    for sub in R.get("keyword_subs", []):
        for kw in R["keywords"]:
            for p in posts_page(query=kw, subreddit=sub, after=AFTER, limit=100):
                if p["id"] not in seen and p.get("title"):
                    seen.add(p["id"])
                    hits.append(slim(p, matched_keyword=kw))
            time.sleep(0.6)
    threads = rank(hits)[: R.get("keep_keyword_threads", 150)]
    attach(threads, keep_c)
    save("keyword_sweep", threads)
    summary["keyword_sweep"] = {"unique_matches": len(seen), "kept": len(threads)}

if "brands" in MODES and R.get("brands"):
    print("== brand mentions", file=sys.stderr, flush=True)
    subs = R.get("keyword_subs", []) + list(R.get("full_subs", {}))
    results, seen = {}, set()
    for brand in R["brands"]:
        hits = []
        for sub in subs:
            for p in posts_page(query=brand, subreddit=sub, after=AFTER, limit=100):
                if p["id"] not in seen and p.get("title"):
                    seen.add(p["id"])
                    hits.append(slim(p))
            time.sleep(1.5)
        hits = rank(hits)
        attach(hits[: R.get("brand_threads_with_comments", 25)], 30)
        results[brand] = hits
        save("brand_mentions", results)  # incremental
        print(f"  {brand}: {len(hits)} posts", file=sys.stderr, flush=True)
    summary["brand_mentions"] = {b: len(v) for b, v in results.items()}

with open(os.path.join(OUT, "_summary.json"), "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2)
print(json.dumps(summary, indent=2))
