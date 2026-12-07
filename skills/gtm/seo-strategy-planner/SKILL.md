---
name: seo-strategy-planner
description: Plans SEO as a business investment. Sizes the organic opportunity top-down from a set of competitors, builds a topic-cluster plan from existing topical authority, writes 10-part content briefs, diagnoses existing pages, and adds an AI-search layer (brand co-occurrence, citation-worthy content, retrieval-friendly structure, share of voice in AI answers). Use when sizing what SEO could be worth, choosing which topics to write about, writing a content brief for a writer, fixing an underperforming article, planning a 12-month SEO roadmap, or improving visibility in ChatGPT, Perplexity or Google AI answers.
version: 1.0.0
license: MIT
---

# SEO Strategy Planner

Ground SEO in data, topical authority and business value. Work with topics rather than keywords, size the opportunity before you produce content, and aim to beat competitors' pages rather than match them.

## Step 0: Gather context

Read the project's brand guide (tone), ICP, positioning and competitive docs. If they don't exist, ask for: the domain, the primary market and language, the ICP, the main competitors, and the analytics you can reach (Search Console, a traffic-estimation tool). SEO content must still sound like the brand. Never write generic SEO filler.

**Data honesty:** traffic, Domain Authority and volume numbers come from tools or exports the user provides. If none are available, leave labeled placeholders. Don't estimate them from memory. The thresholds below (the 0.5 intent discount, the 10–15 point authority gap, 50% keyword overlap, the 500-searches floor, the three-year ramp) are adjustable defaults, not evidence: state the ones you used.

## Step 1: Size the opportunity (top-down)

Bottom-up sizing makes you predict rank and CTR for thousands of keywords, or traffic for each article, and both are unreliable. Top-down sizing benchmarks against organic traffic that competitors *already get*.

1. **Competitor set:** 10 or more domains (at least 5 direct product competitors and 5 indirect ones that rank for your queries). Drop massive horizontal sites. Test: "Could we realistically reach their traffic in 3 years?"
2. **Traffic:** for each domain, non-branded organic = total × % organic × % non-branded.
3. **Refine:** drop competitors that are below you, keep those with roughly 50% or more keyword overlap and a Domain Authority within about 10–15 points of yours. Take the median for direct competitors and the median for the full set. That range is your **target**.
4. **Revenue:** upside = (target − current) × (historical conversion rate × 0.5, to discount less-intent traffic) × customer LTV. Annualize it and adjust for seasonality.
5. **Timeline:** about 0 in the first quarter, a linear ramp through quarters 2–4, full realization around year 3, with everything else held constant.

## Step 2: Plan topical authority

A **topic** is a cluster of keywords that share one search intent. Write one comprehensive page per topic, not one page per keyword variation. Topic volume is the sum of the cluster.

Each new page builds on the next: existing authority → adjacent topics → new pages rank more easily → more traffic → broader authority.

1. **Pull your top queries** from Search Console: clicks, impressions, CTR, position.
2. **Find your authority themes** by mining recurring n-grams in non-branded, high-click queries. Keep the top 3 themes. Drop topics under about 500 searches per month and topics owned by much stronger domains.
3. **Brainstorm 5–10 adjacent topics** from your strongest theme. Look for **information gain**: what the current top results are missing.
4. **Prioritize** by potential traffic (the traffic of the top-ranking URL), closeness to your authority (1–5) and business value (1–5). Start with topics high on all three. Drop the ones low on traffic and authority.

**New domain** (no Search Console history, no authority yet): start from the topics that the closest competitors rank for and the questions the ICP asks, prefer long-tail topics with weak results, and set the sizing target at the low end of the range until the first pages rank.

## Step 3: Write the content brief

Principles: cover the intent completely with 4–6 secondary keywords. There is no magic word count (800–2,000 words as a guide). Add information gain rather than rewriting competitors.

The brief has ten parts: target keyword · title tag (50–60 characters, keyword near the front, modifier + topic + hook) · 4–6 secondary keywords (not mere variants of the target) · audience and funnel stage · a pitch of 3 sentences or fewer · word count from the SERP average · 3 editorial competitor URLs · an H2/H3 outline that maps to the secondary keywords, with information-gain points · 3–5 internal links · a link to a content-scoring tool.

There are four kinds of information gain: **first-hand experience**, **domain expertise**, **interviews or quotes** and **a contrarian view**. The full template, content types and page types are in `references/briefs-and-optimization.md`.

## Step 4: Optimize existing pages

Diagnose in this order: current rank → coverage of secondary keywords → freshness → technical health (speed, mobile, schema) → engagement. Then apply fixes in order of impact (the table is in `references/briefs-and-optimization.md`).

## Step 5: Add the AI-search layer

AI answer engines answer directly and often don't link. There are two goals: **be in the answer**, and **be cited as the source**. The detail is in `references/ai-search.md`.

- **Co-occurrence:** get the brand mentioned alongside its target topics across sources the models learn from and retrieve: guest posts, forums, partner sites, social, video transcripts.
- **Citation-worthy content:** comprehensive, original (your own data or frameworks), up to date, and clearly structured.
- **Retrieval-friendly content:** answer specific questions, use clear entity language (name the brand next to the problem), and add schema markup (FAQ, HowTo, Organization, Product, Article).
- **Measure it:** share of voice in AI answers, citation frequency, and the inclusion rate across a fixed list of 20–30 target questions, audited monthly.

## Step 6: Roadmap

- **Months 1–3:** size the opportunity, audit the current state, find your authority themes, plan 3–5 pillar clusters (problem-aware, solution-aware, category, "alternative to X", use-case).
- **Months 3–6:** 2–4 briefed articles per month, internal linking, weekly Search Console checks, monthly reports, then double down or cut.
- **Months 6–12:** adjacent clusters, programmatic pages (directories, showcases, niche landing pages), link earning through PR and partnerships, and additional languages in market-priority order.

## Deliverables

Opportunity sizing (target range, revenue upside, ramp), topic plan (themes, clusters, priorities), content briefs (the ten parts above), page diagnosis with fixes, and a 12-month roadmap. Templates and tables are in `references/briefs-and-optimization.md` and `references/ai-search.md`.

## Approval gate

This skill plans and drafts. Publishing pages, submitting guest posts, posting on forums, or doing outreach under the brand's name needs human approval. Forum participation must be disclosed and genuinely useful, never astroturfing.

<!-- provenance: ported from DuoAI agent seo-strategist.md, scrubbed 2026-11-29 -->
