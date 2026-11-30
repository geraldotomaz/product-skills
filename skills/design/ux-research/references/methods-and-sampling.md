# Methods and sampling

## Choosing a method

Ask two questions:

1. **Do I need to find out what exists (generative) or check something I already designed (evaluative)?**
2. **Do I need to know why (qualitative) or how much (quantitative)?**

| | Qualitative | Quantitative |
|---|---|---|
| **Generative** | Interviews, diary studies, contextual inquiry | Surveys, behavioral analytics, segmentation |
| **Evaluative** | Moderated usability tests, concept tests | A/B tests, unmoderated tests at scale, task success metrics |

## Interviews

- **Use for:** jobs, motivations, workarounds, the context around a decision.
- **Sample:** 6–12 per meaningful segment. Stop when three interviews in a row add nothing new (saturation), but never fewer than 5 per segment.
- **Pitfalls:** asking about the future, leading questions, pitching the product, interviewing only happy customers.
- **Variant:** switch interviews (why someone moved from one product to another) are good for understanding what pushed them away and pulled them in.

## Moderated usability tests

- **Use for:** finding problems in a flow or prototype.
- **Sample:** 5 per round finds most of the severe problems for one user type. Run several small rounds with fixes in between rather than one big round.
- **Measure:** task success (yes / with help / no), time on task, errors, a post-task ease rating (1–7).
- **Severity scale:** Critical (blocks the task) / Major (causes errors or long delays) / Minor (annoyance) / Cosmetic.

## Unmoderated tests (five-second, first-click, tree tests)

- **Use for:** first impressions, navigation labels, information architecture.
- **Sample:** 20–50 for directional results; more for comparisons between versions.
- Keep tasks short and unambiguous; there is nobody to clarify.

## Surveys

- **Use for:** sizing how common a behavior or problem is, after interviews told you what to ask.
- **Sample:** for a proportion with ±10% margin at 95% confidence, about 100 responses per segment you want to compare; ±5% needs about 400.
- **Design rules:**
  - One idea per question. No double-barrelled questions ("Is the app fast and easy?").
  - Ask about past behavior with a time frame ("In the last 7 days, how many lessons did you finish?").
  - Balanced scales with a labelled midpoint and a "not applicable" option.
  - Randomize option order where order does not matter.
  - Keep it under 5 minutes; put demographics at the end.
  - Pilot with 3–5 people before sending.
- **Watch for:** response bias (only engaged users answer), so compare respondents to the base on known traits.

## Diary studies

- **Use for:** behavior that unfolds over time (habits, learning progress, multi-session tasks).
- **Sample:** 8–15 participants for 1–4 weeks. Expect 20–30% drop-off; over-recruit.
- Give short, structured prompts at the moment of the behavior ("You just finished a lesson. What made you start it? What will you do next?").
- Pay in instalments to keep people engaged; finish with an interview.

## Analytics

- **Use for:** where people drop, what they actually do, how big a problem is.
- Pair every funnel finding with a qualitative "why". Analytics shows that 40% of Acme Learning learners never open lesson 2; interviews show why.
- Check instrumentation before trusting a number; missing events look like drop-off. Event design belongs to `product-analytics`.

## Concept and prototype tests

- Show the concept as a realistic scenario, not a feature list.
- Measure behavior where you can (does the participant choose it over the current way?) rather than "do you like it?".
- Test at least two concepts so the participant has something to compare; a single concept attracts politeness.

## Combining methods (typical sequences)

1. **New space:** `market-mining` → interviews → survey to size → concept test.
2. **Known problem, new design:** analytics to locate → usability test rounds → A/B test.
3. **Habit or retention question:** analytics cohorts → diary study → interviews with churned users.
