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

## 2. Sizing, brief and readout

Moved to `experimentation`: sample size and duration, the test brief, pre-launch
QA, the readout and the results log (`references/design.md` and
`references/readout.md` in that skill). Hand it the hypothesis from §1.

## 5. Handoff map

| Need | Go to |
|---|---|
| Test brief, sample size, duration, readout and results log | `experimentation` |
| Metric specs, tracking QA, data-quality checks | `product-analytics` |
| Flow redesign, states, error handling, accessibility | `ux-designer` |
| Usability tests, interviews, five-second and first-click tests | `ux-research` |
| Headline and messaging alternatives | `positioning-and-messaging` |
| Price levels and price tests | `pricing` |
| Packaging and value metric | `monetization-strategy` |
| Loop-level growth experiments across the growth model | `growth-model` |

Launching the test, changing allocation and shipping the winner each need
human approval.
