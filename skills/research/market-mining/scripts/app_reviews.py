#!/usr/bin/env python3
"""Collect App Store reviews (public iTunes RSS) and Google Play reviews (optional
google-play-scraper package) for the apps listed in config.json -> "app_reviews".

Usage: python3 app_reviews.py config.json
Writes <out_dir>/app_reviews/{ios,gplay}_reviews.json and _summary.json.
"""
import json
import os
import sys
import time
import urllib.request

if len(sys.argv) < 2:
    sys.exit("usage: app_reviews.py config.json")
with open(sys.argv[1], encoding="utf-8") as f:
    CFG = json.load(f)
A = CFG.get("app_reviews", {})
COUNTRY, LANG = A.get("country", "us"), A.get("lang", "en")
UA = CFG.get("user_agent", "market-mining-research/1.0")
OUT = os.path.join(CFG.get("out_dir", "./corpus"), "app_reviews")
os.makedirs(OUT, exist_ok=True)


def fetch_ios(app_id):
    reviews = []
    for page in range(1, 11):  # the RSS feed caps at 10 pages of 50
        url = f"https://itunes.apple.com/{COUNTRY}/rss/customerreviews/id={app_id}/sortBy=mostRecent/page={page}/json"
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                entries = json.load(r).get("feed", {}).get("entry", [])
        except Exception as e:  # noqa: BLE001
            print(f"  ios {app_id} p{page}: {e}", file=sys.stderr)
            break
        if not isinstance(entries, list) or len(entries) <= 1:
            break
        for e in entries[1:]:  # the first entry is app metadata
            reviews.append({
                "rating": int(e.get("im:rating", {}).get("label", 0)),
                "title": e.get("title", {}).get("label", ""),
                "body": e.get("content", {}).get("label", "")[:2000],
                "version": e.get("im:version", {}).get("label", ""),
                "date": e.get("updated", {}).get("label", "")[:10],
            })
        time.sleep(0.5)
    return reviews


summary = {}
ios = {name: fetch_ios(app_id) for name, app_id in A.get("ios", {}).items() if app_id}
with open(os.path.join(OUT, "ios_reviews.json"), "w", encoding="utf-8") as f:
    json.dump(ios, f, ensure_ascii=False)
summary["ios"] = {k: len(v) for k, v in ios.items()}

if A.get("android"):
    try:
        from google_play_scraper import Sort, reviews as gp_reviews
    except ImportError:
        print("google-play-scraper not installed: skipping Android (pip install google-play-scraper)", file=sys.stderr)
    else:
        gplay = {}
        for name, pkg in A["android"].items():
            try:
                result, _ = gp_reviews(pkg, lang=LANG, country=COUNTRY, sort=Sort.NEWEST, count=1500)
                gplay[name] = [{"rating": r["score"], "body": (r["content"] or "")[:2000],
                                "date": str(r["at"])[:10], "thumbsUp": r["thumbsUpCount"]} for r in result]
            except Exception as e:  # noqa: BLE001
                print(f"  gplay {name}: {e}", file=sys.stderr)
        with open(os.path.join(OUT, "gplay_reviews.json"), "w", encoding="utf-8") as f:
            json.dump(gplay, f, ensure_ascii=False)
        summary["android"] = {k: len(v) for k, v in gplay.items()}

with open(os.path.join(OUT, "_summary.json"), "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2)
print(json.dumps(summary, indent=2))
