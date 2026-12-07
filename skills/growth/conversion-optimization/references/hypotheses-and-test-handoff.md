# Hypotheses and test handoff

## 1. Hypothesis quality bar

A hypothesis is ready when it has:

- [ ] **Evidence:** what was observed, where, and for which segment
- [ ] **Change:** one concrete change that a designer could build from the description
- [ ] **Mechanism:** why it should work, tied to one audit dimension
- [ ] **Metric:** the primary metric (defined with numerator, denominator and window) and the expected direction and rough size
- [ ] **Guardrails:** what must not get worse (refunds, cancellations, support contacts, downstream activation, revenue per visitor)
- [ ] **Falsifiable:** a result that would make you drop it

Weak: "A better headline will increase conversions."
Ready (fictional): "Because a five-second test with five first-time visitors
produced five different descriptions of the product, we believe replacing the
slogan headline with 'Learn a new skill in 5-minute lessons' will raise
landing-to-signup-start rate for new visitors by about 10% relative, because the
value proposition becomes clear. Guardrail: 7-day activation of the resulting
signups."

Measure past the click. A change that brings more but lower-intent signups can
lose downstream. Include the next funnel step or activation as a guardrail.

## 2. Is a test feasible?

Rough sample size per variant for a two-variant test on a conversion rate
(significance 5% two-sided, power 80%):

```
n per variant ≈ 16 × p × (1 − p) / (p × MDE_relative)²
```

where `p` is the baseline conversion rate and `MDE_relative` the smallest
relative lift worth detecting. Fictional example: baseline 4%, MDE 10% relative
→ 16 × 0.04 × 0.96 / (0.004)² ≈ 38,400 visitors per variant. Use a proper
calculator or the experimentation platform for the final number.

Duration = total sample ÷ eligible daily traffic, rounded **up to whole weeks**
to cover weekday effects. If it runs longer than about 4–6 weeks:

- test a bolder change (larger expected effect),
- move the test to a higher-traffic step or a broader audience,
- use a higher-volume proxy metric only if it is shown to predict the real goal,
- or validate qualitatively and ship with before/after monitoring against
  process limits (see `product-analytics`).

## 3. Test brief template

```
Test name:
Owner:                          Approver (human):
Hypothesis:                     (full sentence from the backlog)
Variant(s):                     (what changes, screenshots or mockups)
Control:                        (current experience)
Audience / eligibility:         (device, source, new vs returning, locale)
Allocation:                     (e.g. 50/50), exclusions (staff, bots, existing customers)
Primary metric:                 (spec: numerator, denominator, window, unit = visitor/account)
Guardrail metrics:
Secondary metrics (diagnostic only):
Baseline and MDE:
Sample size per variant:        Expected duration (whole weeks):
Stopping rules:                 fixed horizon, no peeking decisions; stop early only for guardrail harm or a bug
Interactions:                   other tests or campaigns on the same audience
QA checklist:                   variants render on all devices; events fire in both arms; assignment is sticky
Decision rules:                 win → ship to 100% (approval needed); flat → keep simpler option, log learning; loss → revert, log learning
```

## 4. Reading results

- Check **sample ratio mismatch** first: if a 50/50 split came out materially
  uneven, the assignment or tracking is broken and the result is not readable.
- Read only the pre-registered primary metric for the decision. Segment cuts are
  for generating new hypotheses, not for rescuing a flat test.
- Watch for **novelty or primacy effects**: compare the first and last weeks.
- Report the effect with its confidence interval and the absolute impact per
  month at current traffic.
- Check guardrails and the downstream step before calling a win.
- Log every result in the backlog, including losses and flat tests.

## 5. Handoff map

| Need | Go to |
|---|---|
| Metric specs, tracking QA, data-quality checks, analysis of results | `product-analytics` |
| Flow redesign, states, error handling, accessibility | `ux-designer` |
| Usability tests, interviews, five-second and first-click tests | `ux-research` |
| Headline and messaging alternatives | `positioning-and-messaging` |
| Price levels and price tests | `pricing` |
| Packaging and value metric | `monetization-strategy` |
| Loop-level growth experiments across the growth model | `growth-model` |

Launching the test, changing allocation and shipping the winner each need
human approval.
