# Acquisition Loops: Detail

## Why growth wins
1. **Defensibility:** distribution is leverage you can carry into new products.
2. **Resources:** growth attracts talent and capital.
3. **Learning:** more users means more data and faster experiments.
4. **Compounding:** loops reinvest their output.

## How the game has changed
- Distribution keeps getting more expensive and competitive. CAC has risen and click-through rates have fallen across most channels for a decade.
- Channels and tactics go from peak to fatigue faster.
- Data and personalization are cheap now. The advantage goes to whoever *acts* on data fastest.
- Product, marketing, engineering and sales overlap. The best growth lever may be a product change.

## The four loop types

**Viral**
```
Supplier signs up → invites their audience → audience uses product
 → audience shares results (badges, progress cards) → supplier's audience grows
 → some of the audience become suppliers → loop
```
Sharing has to feel like a status signal, not spam. Typical mechanics: shareable progress cards, public showcase pages, a path for users to become suppliers themselves.

**Content**
```
Supplier publishes → public pages, showcases or case studies are indexed
 → new suppliers find you through search → publish → loop
```
For SEO sizing and briefs, see `seo-strategy-planner`.

**Paid**
```
Revenue → ads aimed at the ICP → signups → revenue → loop
```
The payback period must be shorter than your budget cycle. Fictional example: an Acme Learning creator plan with $200/month gross margin and a $600 CAC pays back in 3 months. That works only if the average lifetime is well above 3 months. For the payback and LTV math, see `saas-metrics-and-bizops`.

**Sales**
```
Revenue → account managers → larger customers → more revenue → loop
```
Use this once larger accounts justify the human cost.

## Loop analysis

| Dimension | Question |
|---|---|
| Cycle time | How long does one turn of the loop take? Shorter cycles compound faster. |
| Conversion | What converts at each step? Where is the bottleneck? |
| Compounding rate | Is the loop accelerating, stable or decaying? |
| Saturation | Where is its ceiling? Plan the next loop before you hit it. |
| Channel dependency | What happens if the platform changes its rules? |

## Measuring a viral loop

**Convention: k per cycle, always stated with its cycle time.** "k = 0.3"
means nothing without "per 14 days"; a lifetime k and a per-cycle k are
different numbers, so never compare or add them.

```
k (per cycle) = invites sent per new user in one cycle × share of invites that activate
cycle time    = median days from a user's activation to their invitees' activation
multiplier    = 1 / (1 − k), for k < 1: total users eventually brought in by each user you acquire directly
```

- Measure k **by signup cohort**, on activated users (the retention metric, not
  signups), and only on cohorts old enough to have finished a cycle.
- **k below 1 is normal and still valuable:** it multiplies every other channel.
  k at or above 1 rarely lasts; expect saturation and plan the next loop.
- **Shorter cycles compound faster:** at the same k, halving the cycle time
  doubles how fast the loop's contribution arrives.
- Organic word of mouth (people who arrive without a tracked invite) is real
  but not in k. Estimating it needs a model of growth against the active base;
  report it separately, labelled as an estimate.

Fictional example (Acme Learning): in the March cohort, each activated learner
sends 0.8 invites in their first 14 days and 25% of invitees activate, so
k = 0.2 per 14 days. Multiplier = 1 / 0.8 = 1.25: every 100 learners from
paid ads bring about 25 more through invites, most of them within two cycles.

## Product–channel alignment checklist

For each channel, write down: what the product must do to fit it (for example, indexable public pages for SEO, or share cards for viral), how well it fits today (good, partial or poor), and the gap.

## Early stage vs scaling

In a validation phase (a handful of hand-picked early customers with high-touch onboarding), treat every customer interaction as an experiment. Don't optimize loops for scale yet. Move to scaled growth only after a few customers show measurable outcomes and retention.
