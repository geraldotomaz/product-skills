# Pricing Research: Detail

Examples use **Acme Learning** (fictional): a platform where course creators offer an AI practice coach to their learners. The creator pays Acme; learners pay the creator.

## Choosing qualitative or quantitative research

| Situation | Leans qualitative | Leans quantitative |
|---|---|---|
| Access to customers | Low | High |
| Audience you can reach | Small | Large |
| Product maturity | Before product-market fit | Growth stage or later |
| Industry pricing norms | Established (you only need to fit in) | None yet (you must find them) |
| Research question | Open ("what do you value?") | Specific ("would you pay X for Y?") |

## Max-Diff setup

1. List 8–12 attributes, mixing features, usage limits and service. Example attributes for Acme (fictional):

| # | Attribute | Kind |
|---|---|---|
| 1 | Number of AI coaches I can publish | Feature |
| 2 | Number of active learners supported | Usage |
| 3 | Voice practice sessions | Feature |
| 4 | Learner insights dashboard | Feature |
| 5 | AI-moderated discussion rooms | Feature |
| 6 | Auto-indexing of my video library | Feature |
| 7 | Skills, challenges and badges | Feature |
| 8 | At-risk learner alerts | Feature |
| 9 | Priority onboarding and support | Service |

2. Show rotating sets of 3–5 attributes. In each set, the respondent picks the one they value most and the one they value least.
3. Estimate the relative utilities and segment them by use case, size, revenue tier and tenure.

## Van Westendorp setup

Ask four questions in this order:
1. At what price would it be so cheap that you'd doubt its quality?
2. At what price would it be a bargain?
3. At what price would it start to feel expensive, though you'd still consider it?
4. At what price would it be too expensive to consider?

Show the product and its value before asking, keep the question order fixed,
and drop respondents whose answers are out of order (too cheap ≤ bargain ≤
getting expensive ≤ too expensive must hold).

**Convention used here** (state it in the output, because a second convention
exists that intersects the raw "bargain" and "getting expensive" curves instead):

| Curve | Plotted as |
|---|---|
| Too cheap | Share who call price *p* too cheap (falls as *p* rises) |
| Not a bargain | 1 − share who call *p* a bargain (rises with *p*) |
| Not expensive | 1 − share who call *p* getting expensive (falls with *p*) |
| Too expensive | Share who call *p* too expensive (rises with *p*) |

- **Lower bound of the acceptable range:** too cheap ∩ not a bargain.
- **Upper bound:** too expensive ∩ not expensive.
- **Optimal price point:** too cheap ∩ too expensive (fewest people reject it either way).
- **Indifference point:** not a bargain ∩ not expensive.

Rules: run it **per segment** with at least about 100 valid answers each (*rule
of thumb*); report the range, not a single price; and treat it as stated
willingness to pay, which runs higher or lower than behaviour, so confirm the
chosen point with a price test (`pricing`, Step 6).

Fictional example (Acme Learning, creator plan, 140 valid answers): acceptable
range $29–$59 per month, optimal point $39, indifference point $45. The test
then compares $39 and $49 on new visitors.

## Natural frequency interview (input to the cadence decision)

1. What problem does the product solve for you?
2. When did you last have that problem?
3. How did you solve it then?
4. When did you last consider an alternative?
5. Did you have the problem before you knew about the product?

Then build a quantitative histogram: count the days each active customer was active in the last 28 days. Most customers active 15 or more days suggests daily use. Four to eight days suggests weekly.

## Segmentation lenses

- **Use case:** for example, a coach scaling mentorship has a different willingness to pay than a hobby teacher.
- **Firmographics:** an established business values time differently from a beginner.
- **Geography:** price sensitivity varies by region. Consider regional price points.

## Friction map example (fictional)

| Stage | Current | Ideal | Why |
|---|---|---|---|
| Signup | Low | Low | Never block entry |
| Connect content | Medium (manual setup) | Low (one-click) | Setup friction kills activation |
| First coach live | Medium | Low (auto-drafted from content) | Time to value under an hour |
| Free → paid | Low (long trial) | Medium (paid after a 14-day trial) | Capture value once it has been proven |
| Expansion | Not built | Low to medium (auto-suggest an upgrade at a usage threshold) | Expansion that happens on its own drives NDR |
