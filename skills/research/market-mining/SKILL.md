---
name: market-mining
description: End-to-end secondary market research at scale — mine Reddit (via the Arctic Shift archive), YouTube comments and app-store reviews to map an ICP's pains, jobs-to-be-done, competitors and exact language, then synthesize into source reports, a comparative synthesis and an atomic-research insight base with confidence levels. Use when someone wants to "map market pains", "mine Reddit", "do ICP research", "what is the market saying about X", "build a competitor map from mentions", "find voice-of-customer language for copy", or validate a new market before primary interviews.
version: 1.0.0
license: MIT
---

# Market mining: secondary market research at scale

A five-phase pipeline for turning public conversations into evidence a product team can act on. A full run typically covers a few thousand threads, reviews and comments, produces one report per source, a comparative synthesis and 40–60 atomic insights, and takes one to two days with collection running in the background.

```
1. DISCOVER   where the ICP talks (communities, channels, apps)
2. COLLECT    one script per source, in the background, sequenced
3. ANALYZE    one agent per corpus, in parallel, with a standard prompt
4. SYNTHESIZE canonical synthesis + atomic insight base
5. DELIVER    decisions, presentation, methods log
```

**Golden rule:** every phase writes its artifacts to disk (raw corpus, reports, insights). Nothing lives only in context. Long collections run in the background with incremental saves.

**Ground rules for collection:** use official APIs or public archives, respect each site's terms and rate limits, never work around a block (a 403 is a "no"), never collect private messages or personal data beyond what the analysis needs, and drop usernames from anything you publish.

---

**If a skill named here is not installed** (each plugin installs one category), say so, use the project's own equivalent if it has one, or do that step yourself and name the missing skill.

## Phase 1: Discover sources

**Reddit.** Reddit blocks unauthenticated access, so use the free **Arctic Shift** archive API (`https://arctic-shift.photon-reddit.com/api`) or Reddit's official API with your own app credentials.
- Find communities: `GET /api/subreddits/search?subreddit_prefix=<prefix>&limit=10` (try several prefixes and languages).
- Size before mining: `GET /api/posts/search?subreddit=X&after=YYYY-MM-DD&limit=100`. A full page of 100 means the community has volume.
- Non-US markets often have no dedicated community; the conversation lives in generalist ones. Use a keyword sweep (Phase 2B).

**YouTube.** Official Data API with `YOUTUBE_API_KEY` from your environment (free tier: 10k units/day; search = 100 units, a comment page = 1 unit, so roughly 60 searches plus thousands of comment pages per day). Three fronts work well:
1. reviews and comparisons of the incumbent tools;
2. aspirational "how to do X" content in the niche;
3. channels of the niche's experts (their comments are declared demand).

**App reviews.**
- iOS: public iTunes RSS, `https://itunes.apple.com/{country}/rss/customerreviews/id={ID}/sortBy=mostRecent/page={1..10}/json` (about 500 reviews). Find IDs with `https://itunes.apple.com/search?term=X&country=us&entity=software`.
- Android: the `google-play-scraper` package (about 1,500 reviews per app). Its `search()` can return an empty app id; look the package id up on the store page instead.
- The signal is in 1–2 star reviews: filter and sort by helpful votes.

**Complaint and review sites** (consumer-complaint portals, G2, Capterra, Trustpilot): use their official exports or APIs, or read and quote them manually. Do not scrape past a block.

**Usually not worth it:** X/Twitter (paid read API, loud-elite bias) and unstable Reddit mirrors.

---

## Phase 2: Collect

Scripts live in `scripts/` and read everything from one config file (copy `scripts/config.example.json`). Run them with `python3 scripts/<name>.py config.json`.

| Mode | Script | When |
|---|---|---|
| 2A Full community | `reddit_mine.py` (`full_subs`) | Dedicated communities exist. Paginate by `created_utc`, rank by `num_comments*3 + score`, keep the top 60–120 per community, then fetch up to 40 top comments per thread |
| 2B Keyword sweep | `reddit_mine.py` (`keyword_subs` × `keywords`) | No dedicated community. The archive needs a subreddit per query; dedupe by id, keep the top 100–150 |
| 2C Competitor mentions | `reddit_mine.py` (`brands`) | Map tools and sentiment. Search posts, then comments of the top 25 threads per brand |
| App reviews | `app_reviews.py` | Consumer or prosumer apps |
| YouTube | `youtube_comments.py` | Aspirational and expert-led markets |

**Operational rules learned the hard way:**
1. **Hard timeouts always.** Connections can hang forever; every request has a timeout.
2. **Save incrementally** after each community or brand, so a crash loses nothing.
3. **Respect rate limits.** If the archive says to slow down, it is shedding load: never run two collections in parallel; sleep 0.5–1 s between requests, and back off 15–20 s × attempt on errors.
4. **Avoid full-text comment search** on the archive (it times out server-side); search posts, then fetch comments by thread id.
5. **Generic brand names produce false positives** (a fictional tool called "Bridge" matches every bridge): qualify the query ("bridge app" or its domain) and validate a sample before trusting volume.
6. **Background plus watcher:** run collections in the background and wait for the `_summary.json` file each script writes at the end.

---

## Phase 3: Analyze (one agent per corpus, in parallel)

Dispatch one analysis agent per corpus with the standard prompt in `references/analysis-prompt.md`. Each report covers:
- recurring pains with frequency and literal quotes;
- ICP vocabulary;
- competitors and sentiment;
- workarounds;
- jobs-to-be-done;
- implications for the product.

Critical instructions for every analyst:
- **Astroturf is data, not pain.** Founders pitching as users are a market signal (count them), but their quotes are not evidence of demand.
- **Literal quotes with social proof** (upvotes, likes) beat paraphrase.
- **Bias note at the top** of every report: source, date, method, known biases.

---

## Phase 4: Synthesize

**4A. Comparative synthesis** (two or more markets or segments). One synthesizer reads every report and writes:
- an executive summary where each conclusion carries an **evidence strength** (strong, medium or weak);
- universal pains, each with a quote from every side;
- divergences, as a table;
- personas and a JTBD matrix;
- implications for positioning, pricing, product and GTM;
- **limits of the evidence plus a primary-validation agenda**: weak hypotheses become interview guides about *past behavior*, never hypotheticals.

**4B. Atomic insight base.** Structure and templates are in `references/atomic-base.md`:
- `INDEX.md`
- `insights.md` (each insight carries confidence, market, persona, facts, insight, recommendation and source links)
- `open-questions.md`
- `competitors.md`
- `language-bank.md`

Rules:
- **Triangulate.** The same phenomenon in 2+ sources is one high-confidence insight.
- **The atom indexes the evidence; it does not replace it.** Always link the source report.
- **Absence of behavior is not absence of demand.** Mark it as a hypothesis.
- **Generate long bases in two passes**, because long outputs truncate. First write insights 1–12 and the INDEX. A second agent then completes the rest, using the INDEX as its contract.

Confidence levels:
- **High:** 3+ independent sources converge.
- **Medium:** 2 sources, or 1 strong source with volume.
- **Low:** a single signal, or an inference from absence.

---

## Phase 5: Deliver

- **Presentation (if asked).** A standalone HTML deck with a story arc. Pass it to `strategic-storytelling` if installed. Before calling it done:
  - escape `<` in text;
  - use show/hide navigation rather than transforms;
  - check that tags balance, and test in a browser;
  - make every slide fit the viewport.
- **Copy review.** A messaging reviewer checks:
  - fidelity to the evidence (every number and quote matches its source; a weak hypothesis is never stated as fact);
  - clarity;
  - vocabulary consistency;
  - tone.

  Validate the reviewer's notes before applying them.
- **Methods log.** A `RESEARCH-METHODS.md` with what worked and what failed per source, for the next round.
- **Memory.** A 10-line summary plus pointers in the project's notes.

**Human checkpoints:**
- Approve the source list and terms-of-use fit before collection.
- Spot-check 10 quotes against the raw corpus before synthesis.
- Approve which conclusions go into any external material.

## Structural biases to always declare

- **Self-selection:** the frustrated and the evangelists post.
- **Platforms filter profiles:** anonymous forums skew skeptical and YouTube skews hopeful. Mine both.
- **Retrospective bias:** pain outweighs quiet success.
- **Review sites skew** toward 1–2 stars.
- **Rising astroturf,** including bought engagement.
- **English is not global.**

## Reference timings

| Step | Time |
|---|---|
| 5 communities (about 500 threads and 10k comments) | ~40 min |
| Keyword sweep (about 20 terms × 10 communities) | ~1 h |
| Competitor hunt (about 20 brands × 15 communities) | 3–6 h; run it last |
| App reviews (4 apps, 2 stores) | ~10 min |
| Analysis | 4–10 min per agent, in parallel |
| Synthesis plus atomic base | ~30 min |

Pairs with `ux-research` for primary interviews, `positioning-and-messaging` for using the language bank, and `ai-product-manager` for turning insights into bets.

<!-- provenance: ported from the author's personal skill market-mining (built for DuoAI ICP research), scrubbed 2026-11-30 -->
