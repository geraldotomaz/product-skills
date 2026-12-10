---
name: positioning-and-messaging
description: Product marketing strategy. Defines positioning for a product or feature (audience, pain, alternatives, differentiators), chooses what the positioning leads with, turns it into a creative brief with one core message, proof pillars and guardrails, and builds a launch measurement plan before launch. Use when positioning a new product or feature, writing a positioning statement, preparing a creative brief for designers or writers, settling on the single message for a launch, reviewing marketing assets against strategy, or defining launch metrics and targets. Produces strategy inputs, not finished content (for copy, use gtm-marketing-lead).
version: 1.0.0
license: MIT
---

# Positioning and Messaging

This skill owns **positioning, creative briefs and launch measurement plans**. It does not write blog posts, emails or ads. Hand its outputs to `gtm-marketing-lead` for that. For narratives aimed at leadership or investors, use `strategic-storytelling`.

**If a skill named here is not installed** (each plugin installs one category), say so, use the project's own equivalent if it has one, or do that step yourself and name the missing skill.

## Step 0: Gather context

Read the project's brand, ICP, competitive and roadmap docs and product specs if they exist. Otherwise ask for: the product or feature, the audience, the known competitors, research evidence, and the launch date. Every claim must trace back to research, competitive analysis or a real product capability. Mark missing evidence as `[NEEDS EVIDENCE]`.

## Step 1: Positioning (four components)

Positioning is the *internal* strategy for where the product fits. It is not copy.

1. **Target audience:** role, goals, interests, price sensitivity and technical level. If the buyer and the user are different people, add organization attributes (size, budget, expertise). Also note geography and how they consume information. If segments feel different pains, write separate positioning for each.
2. **Pain points:**
   - The pain itself.
   - **Awareness:** do they know they have it? For a new category you often need to make them aware first ("low completion is a platform problem, not a creator problem").
   - **Underserved groups:** who feels current products fail them?
   - **Size:** how big the pain is × how often they feel it.
3. **Alternatives:** direct competitors, adjacent tools that solve neighboring problems, and the status quo (spreadsheets, chat groups, manual work). For each, note what's excellent and what's clunky. Also note signs that the market is changing.
4. **Differentiators:** what drives them (specific features or the overall approach), the benefits (*functional*: what it enables, *emotional*: how it feels, *cumulative*: value that builds over time), the level (game-changer or catch-up), and why it matters to this audience.

**Research:** shape the research questions if you are involved early, or validate and deepen existing research if you join late. If the audience is easy to reach, use internal data. If not, run surveys, attend events and get intros. In a sparse market, study the leader's weaknesses. In a dense one, audit competitor reviews.

## Step 2: Choose what the positioning leads with

| Lead | Use when | Example (fictional, Acme Learning) |
|---|---|---|
| **Pain** | Broad audience; you are the best answer to a known problem | "Course completion is broken" |
| **Audience** | Crowded market; you own an underserved niche | "For coaches scaling 1:1 mentorship" |
| **Contrast** | A sharp difference from the market leader | "Not another course host" |
| **Market shift** | The market is changing and you lead the change | "Courses are becoming adaptive coaches" |

Pick one primary and at most two secondary leads. Every later deliverable must reinforce the primary.

**Positioning statement:** For [audience] who need [pain], [product] is a [category] that provides [differentiated benefits].

## Step 3: Creative brief

1. **Collect stakeholder input.** Share the positioning and ask for customer stories, typical profiles, benefits and suggested guardrails. Creative teams that weren't consulted won't follow the brief.
2. **Background:** a positioning summary, the lead and why, 3–5 research insights (how severe the pain is, market size, how much people like the product), a persona snapshot, and one customer story (marked hypothetical if you are pre-launch).
3. **Guardrails:** visual direction (not designs), use cases to show and to avoid, target audience *and* anti-audience, tone (from the brand guide), and words to use or avoid, drawn from customer language.
4. **Core message:** one clear message that guides the whole customer journey. It is not a tagline.
   - Draft about 500 words: audience, problem, solution, why it's best, features, feelings, benefits.
   - Cut to about 150 words: problem, impact, solution.
   - Distill it to a **headline of about five words**, plus at most one clarifying sentence.
   - **Pressure-test it.** Have 5–6 stakeholders write their own version independently. Compare themes, then check them against the positioning lead and the research. If it's still unclear, test sample homepage headlines.
5. **Proof pillars (3–5):** brainstorm functional, emotional and cumulative benefits. Keep the ones that support the core message and the lead. Rank them by impact, customer validation, relevance to the pain and uniqueness. Give each one a **Why** (impact on the customer) and a **How** (the features that deliver it).
6. **Present the brief:** recap the positioning, show the stakeholder input, set out the core message, pillars and guardrails, and leave 15 minutes or more for questions.
7. **Content reviews:** use an objective checklist so feedback is about strategy, not creative taste. Allow 2–3 days. Ask questions ("help me see how this connects to…") instead of stating preferences. The closer an asset is to the purchase decision, the stricter the review (landing pages stricter than social posts).

## Step 4: Launch measurement plan (build it before launch)

1. **Map the journey** for each launch activity: a starting point (ad, email, post, in-app message) → intermediate steps → an **endpoint** that is the core value action (the retention metric from `growth-model`).
2. **Assign a metric to each step**, working backward: endpoint → conversion → intermediate steps → reach (impressions, opens, clicks).
3. **Set targets.** For the endpoint, use the product team's target. For other steps, take baselines from your own history, from past experience at comparable products, from external benchmarks, or from test-and-learn.
4. **Set timeframes:** at launch, 30, 60 and 90 days, and at the end of year one.

Example journey (fictional): sees ad → visits landing page → joins waitlist → creates account → publishes first coach → has 5 or more active learners.

## Working rules

- Research comes before the deliverable. Every deliverable traces back to evidence.
- Be specific to the product. Name real features, segments and alternatives.
- Make deliverables ready to hand off, not theory.
- Name competitors only for comparison grounded in facts. Avoid claims you can't support.

## Deliverables

Templates are in `references/templates.md`: Positioning Strategy, Creative Brief, Measurement Plan.

<!-- provenance: ported from DuoAI agent product-marketing.md, scrubbed 2026-11-29 -->
