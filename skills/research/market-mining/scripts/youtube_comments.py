#!/usr/bin/env python3
"""Mine YouTube comments with the official Data API v3.

The API key is read ONLY from the YOUTUBE_API_KEY environment variable.
Quota math: search = 100 units, one comment page = 1 unit (free tier 10k units/day).

Usage: YOUTUBE_API_KEY=... python3 youtube_comments.py config.json
Writes <out_dir>/youtube/<front>.json and _summary.json.
"""
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

KEY = os.environ.get("YOUTUBE_API_KEY")
if not KEY:
    sys.exit("Set YOUTUBE_API_KEY in your environment (never commit it or paste it in chat).")
if len(sys.argv) < 2:
    sys.exit("usage: youtube_comments.py config.json")
with open(sys.argv[1], encoding="utf-8") as f:
    CFG = json.load(f)
Y = CFG.get("youtube", {})
OUT = os.path.join(CFG.get("out_dir", "./corpus"), "youtube")
os.makedirs(OUT, exist_ok=True)
API = "https://www.googleapis.com/youtube/v3"


class QuotaExceeded(Exception):
    pass


def get(endpoint, params):
    query = urllib.parse.urlencode(params)
    req = urllib.request.Request(f"{API}/{endpoint}?{query}", headers={"x-goog-api-key": KEY})
    for _ in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (403, 429):
                raise QuotaExceeded(e.code) from e
            time.sleep(3)
        except Exception:  # noqa: BLE001
            time.sleep(3)
    return {}


def search(q, lang):
    d = get("search", {"part": "snippet", "q": q, "type": "video", "order": "relevance",
                       "maxResults": Y.get("max_videos_per_query", 6), "relevanceLanguage": lang})
    return [{"id": i["id"]["videoId"], "title": i["snippet"]["title"],
             "channel": i["snippet"]["channelTitle"]} for i in d.get("items", [])]


def comments(video_id):
    out, token = [], None
    for _ in range(Y.get("max_comment_pages", 4)):
        params = {"part": "snippet", "videoId": video_id, "maxResults": 100,
                  "order": "relevance", "textFormat": "plainText"}
        if token:
            params["pageToken"] = token
        d = get("commentThreads", params)
        for i in d.get("items", []):
            c = i["snippet"]["topLevelComment"]["snippet"]
            out.append({"likes": c.get("likeCount", 0), "text": (c.get("textDisplay") or "")[:1500],
                        "replies": i["snippet"].get("totalReplyCount", 0)})
        token = d.get("nextPageToken")
        if not token:
            break
        time.sleep(0.2)
    return out


summary, quota_hit = {}, False
for front, spec in Y.get("fronts", {}).items():
    data = []
    try:
        for q in spec.get("queries", []):
            for v in search(q, spec.get("lang", "en")):
                cs = sorted((c for c in comments(v["id"]) if len(c["text"]) > 40),
                            key=lambda c: c["likes"], reverse=True)
                data.append({**v, "query": q, "comments": cs[: Y.get("keep_comments_per_video", 80)]})
                time.sleep(0.3)
            print(f"{front} / {q!r}: {len(data)} videos so far", file=sys.stderr, flush=True)
    except QuotaExceeded:
        quota_hit = True
    with open(os.path.join(OUT, f"{front}.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)
    summary[front] = {"videos": len(data), "comments": sum(len(x["comments"]) for x in data)}
    if quota_hit:
        break

summary["quota_hit"] = quota_hit
with open(os.path.join(OUT, "_summary.json"), "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2)
print(json.dumps(summary, indent=2))
