---
name: retention
description: Diagnoses and improves what happens after signup - activation (choosing and validating an activation metric with a threshold sweep: PPV, NPV, risk ratio, odds ratio, phi), engagement (frequency, depth, tiers, feature adoption, user states), churn (cohort curves, Day N retention, voluntary vs involuntary churn, dunning, exit surveys) and resurrection (win-back versus natural return). Includes the measurement traps that make retention numbers lie. Use when someone asks what the activation metric should be, how good retention is, for a Day 1, Day 7 or Day 30 or cohort retention number, why churn is high, when redesigning onboarding or the first session, when asked how engaged users are, when deciding which feature to promote, when planning dunning, a cancellation flow or a win-back campaign, or before publishing any retention or churn number.
version: 1.0.0
license: MIT
---

# Retention

Retention is an output. Nobody can work on "retention" directly; teams work on
the three inputs that produce it, and each one deals with a different user
mindset:

| Lever | The user is asking | Goal |
|---|---|---|
| **Activation** | "What do I do first? Is this worth it? When do I use it?" | Get from signup to a repeated habit |
| **Engagement** | "Why keep using this, and why not switch?" | Deepen use among people already active |
| **Resurrection** | "Why give it another chance?" | Change a decision that has already been made |

An activation, engagement or win-back change only counts if it lifts long-term
retention. If usage goes up and retention does not, you optimized something else.

**Ownership.** Use cases, natural frequency, the retention metric (cadence ×
value action × actor) and the definition of the habit moment belong to
`growth-model`; this skill starts from them and links back. Growth accounting,
quick ratio, NDR/GDR and LTV belong to `saas-metrics-and-bizops`. Price changes
and discount policy belong to `pricing`; packaging and the value metric to
`monetization-strategy`. Metric definitions, query hygiene and generic
measurement traps live in `product-analytics`. Consumer-law limits on
cancellation flows go to `legal-terms`.

## Step 0: Gather context

Read the project's metric definitions and product docs if they exist. Otherwise
ask for:

- the use case(s) and the retention metric from `growth-model` (if there is none,
  stop and define it there first: everything below depends on it);
- the billing model (free, trial, subscription, usage-based) and the cancel path;
- what data exists: signup date, activity events per product area, billing
  events with failure codes, cancel reasons, survey text;
- the question being asked: "why is retention bad", "what is our activation
  metric", "who should we win back", or "can we publish this number".

**Use only the user's real numbers or clearly labeled fictional ones.**
Examples in this skill use a fictional company, Acme Learning, an online course
platform whose retention metric is the *weekly active learner*.

## Step 1: Agree on the user states

Teams argue past each other until the states are named. Define them on top of
the retention metric, make them mutually exclusive per period, and write the
rule for each one down.

| State | Rule (adapt the windows to the natural cadence) |
|---|---|
| **New** | Signed up this period |
| **Activating** | Signed up, has not yet reached the habit threshold |
| **Current** | Met the retention metric this period and the previous one |
| **At risk** | Still active, but sliding: fewer active periods, a lower engagement tier, or a known warning action |
| **Dormant** | Missed the retention metric for N consecutive periods; split into **voluntary** (chose to leave) and **involuntary** (payment failed, locked out, changed job) |
| **Churned** | Dormant long enough that the chance of return is negligible; decide N from data, not taste |
| **Resurrected** | Was dormant, met the retention metric again this period |

Within *current*, engagement is a spectrum (for example casual, core, power).
Those tiers are defined in Step 4, not here.

Three vocabulary rules:
1. **Activation ends at the habit, not at setup or first value.** Calling a
   signup step "activation" produces a number that predicts nothing.
2. **Paused is not churned.** A customer whose need is seasonal and who leaves
   satisfied is a different bucket from one who left angry.
3. **One definition per state, used everywhere.** If billing, product and
   finance each count "churned" differently, list them side by side and say
   which one a chart uses (`product-analytics` covers definition audits).

## Step 2: Read the curve before choosing a lever

Plot retention by signup cohort on the retention metric. Then classify the shape:

| Shape | What it means | Where to work |
|---|---|---|
| **Decays toward zero** | No durable core for this segment | Activation or product fit; resurrection and engagement cannot fix it |
| **Flattens low** | A core exists but it is small | Activation (lifts every future cohort) and engagement |
| **Flattens with a slow slope** | Healthy core that leaks | Engagement, at-risk prevention, involuntary churn |
| **Smile (drops, flattens, rises)** | Returning users outweigh late losses, often network effects | Protect what drives the return; study resurrected users |

A use case with a natural end (planning a wedding, finishing one course) will
decay. The fix is to add a more frequent use case before the first one ends,
not to fight the ending (`growth-model` covers use-case layering).

Then look across cohorts: are newer cohorts shifting up or down, and is the
shift in the first periods (activation) or does the gap widen later
(engagement)? Is the average slope steepening? Which cohorts are outliers, and
what happened to them? A diagonal band in a cohort table is a calendar event
(an outage, a release, a price change) hitting every cohort at once, not
behavior.

Read `references/churn-diagnosis.md` for the cohort views, segmentation cuts and
the diagnosis sheet.

## Step 3: Activation

Activation is the only part of the lifecycle that touches every acquired user,
and improving it shifts the whole curve up for every future cohort.

1. **Define backwards.** Start from the retained user and walk back: habit,
   then first value, then setup. The habit moment and its definition come from
   `growth-model`; this skill validates the metric and builds the path to it.
2. **Validate the activation metric.** Build one row per user with a
   long-term retained flag and several candidate thresholds ("did the core
   action on at least N distinct days in the first D days"). Exclude users
   who cannot be observed through the success window and remove duplicate
   events first. Score each candidate on reach, PPV, NPV, risk ratio and odds
   ratio with 95% intervals, and phi; by default pick the highest phi where
   both groups have at least 30 users; then simplify and name it. First value is validated against the
   habit metric, setup against first value.
3. **Treat correlation as a hypothesis.** Run an experiment that pushes more
   people to the threshold and check whether that cohort retains better.
4. **Design the path.** Setup asks only for what first value needs. First
   value is time-bound: every day without it lowers the odds. Every empty state
   redirects to the core action with an example. Messages are triggered by
   behavior (stalled at a step), not only by days since signup.
5. **Diagnose the funnel.** Survival by stage per cohort (signup, setup, first
   value, habit), segmented by persona, acquisition source, device and plan;
   compare what reachers did that non-reachers did not, and the reverse.

Read `references/activation.md` for the validation method, the design
principles and the effort-versus-reward walk-through.

## Step 4: Engagement

Retention says *whether* someone was active; engagement says *how much*. Two
customers paying the same price can be worth very different things.

1. **Pick the depth strategy before the metric.** Add a second use case, raise
   frequency within the natural cadence, broaden feature use within the same
   use case, or raise intensity per session. Most products have one natural
   strategy. Intensity is the wrong goal for productivity tools: more time in
   the product often means it failed.
2. **Measure on three levels:** total engagement, engagement per active user
   (plotted next to the active base, so breadth and depth are seen apart), and
   engagement tiers.
3. **Start from the natural-frequency histogram:** distinct active days on the
   core action in the last 28 complete days. **Eligible** = signed up before
   the window started. **Tier shares use users active at least once in the
   window as the denominator**, not all eligible users; eligible users with
   zero active days are a separate line, outside the tiers, and the tiers add
   up to 100% of users active in the window. Then **define tiers from the
   natural cadence, not from today's distribution,**
   then validate each boundary against long-term retention. There may be two
   tiers or five; draw lines where the data bends.
4. **Promote features by retention lift, not by adoption.** A popular feature
   with no retention lift adds clutter; an unpopular one with a strong lift is
   the opportunity. Each feature gets its own mini activation path.
5. **Move people between tiers deliberately:** a clear eligibility signal,
   a placement where they already are, a message about their reason, and a
   first-use path that does not land on an empty screen. One prioritized
   suggestion per user, with frequency caps.

Read `references/engagement.md` for engagement loops, feature-adoption
analysis, tier transitions and the opportunity sizing.

## Step 5: Churn diagnosis

1. **Size the buckets first.** Split dormancy into voluntary and involuntary.
   Involuntary is usually the cheapest to recover because the user did not
   decide to leave.
2. **Involuntary.** Failed payments (dunning: pre-expiry notices, retry
   schedule, one-click card update, card-updater services, payment method mix,
   a backup payment provider), plus product-caused exits: login failures,
   undelivered email, fraud-rule false positives, lost extensions or devices.
3. **Voluntary.** Read exit survey answers *and* the free text. Classify
   reasons into a fixed taxonomy (no repeatable use case, missing capability,
   unmet promise, habit too demanding, price versus alternative, competitor,
   finished or paused).
4. **Leading indicators.** Define *at risk* cheaply first (warning actions such
   as visiting the cancel page, a detractor score, a support complaint, data
   export), then by tier decline, and only later by a predictive model.
   Prevention beats resurrection: the at-risk user has not decided yet.
5. **Cancellation flow.** Answer the stated reason with a matching way out
   (pause, downgrade, help, fix). Friction has a ceiling: past it you trade
   churn for reputation, and the legal floor comes first.

Read `references/churn-diagnosis.md`.

## Step 6: Resurrection

1. **Gate.** If the curve decays toward zero, a win-back campaign is expensive
   theater; there is no habit to restore. Fix activation first.
2. **Size honestly.** Measure return probability by time dormant (from data;
   it sets where "churned" starts). Then: inactive users − never-activated −
   dormant past that point, × response, × share that re-forms the habit.
3. **Match the offer to the reason they left:** something new that fixes the
   gap, a new use case, an incentive that rewards repeated use (not one
   return), or a natural high-intent moment.
4. **Trigger on activity or events** where possible; sequences from the
   dormancy date decay fast.
5. **Re-onboard.** Bringing someone back to the experience that made them leave
   wastes the win. Show what changed and what they missed, then guide them to
   the core action.
6. **Measure against natural return** with a holdout group. A campaign that
   brings back fewer people than come back on their own did harm.

Read `references/resurrection.md`.

## Measurement traps

Check every retention number against these before it leaves the team. The
generic list (denominators, censoring, proxies) is in `product-analytics`.

- **Survivorship.** Analyzing only users still active hides why the others left.
  Interviews with retained users alone describe the winners.
- **Mix shift.** Overall retention can fall while every segment improves, because
  the acquisition mix moved toward a weaker segment. Always segment before
  concluding.
- **Calendar vs cohort view.** A calendar view (actives this month) blends
  cohorts of different ages; a cohort view (by signup period) shows whether the
  product got better. Growth in actives can hide decaying cohorts.
- **Small n.** Late periods of recent cohorts and narrow segments have few
  users; show the count next to every percentage and do not read single-period
  wiggles.
- **Right censoring.** Young cohorts have not had time to reach later periods;
  exclude them from those cells rather than counting them as lost.
- **Day N has two meanings.** N-day retention (active on day N) and unbounded
  retention (active on day N or any later day) differ by a factor of three or
  more. Name the one you report, and say whether day N is a calendar day or
  a 24-hour window.
- **Incomplete coverage.** If a product area logs only events and not database
  rows, a query on rows makes active users look dormant. List every product
  area and where it records activity before measuring frequency.
- **Qualitative contradiction.** When interviews disagree with the data,
  suspect the measurement first, then the interviewee.
- **Natural return.** Win-back and save-offer results without a holdout are not
  results.
- **Billing status is not payment.** An "active" subscription flag may not mean
  the customer paid; define paying from successful charges.

## Approval gate

Any campaign, email, push, in-product message, discount, save offer or change to
the dunning or cancellation flow that reaches real users is a **draft until a
human approves it**. The approval note states the audience, the holdout, the
expected effect, the stop rule and the frequency cap. Never send, schedule or
enable a user-facing action without that approval.

## Deliverables

Templates are in `references/templates.md`: Retention Diagnosis, Activation
Metric Validation, User State Definitions, Engagement Opportunity Brief, Churn
Reason Taxonomy and Exit Survey, Dunning Plan, Win-back Campaign Brief.

<!-- provenance: written from the author's own product-practice notes, 2026-11-30 -->
