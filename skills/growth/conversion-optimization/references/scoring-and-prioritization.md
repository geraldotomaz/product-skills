# Scoring and prioritization

## 1. Issue scoring

| Score | Severity (heuristic) | Evidence |
|---|---|---|
| 0 | n/a | Opinion only |
| 1 | Polish: minor effort or style issue | A recognized heuristic or best practice |
| 2 | Causes hesitation, confusion or extra effort for a noticeable share of visitors | One data source points to it (funnel data, recordings, poll, tickets) |
| 3 | Blocks, misleads or loses many visitors at a high-volume step | Two or more independent sources agree, or a past test in this product |

Triage by severity × evidence (0–9):

| Product | Action |
|---|---|
| 6–9 | Hypothesis for the backlog, or fix now if it's a bug |
| 3–4 | Hypothesis, but gather one more piece of evidence first if cheap |
| 1–2 | Batch into a polish pass; don't spend test traffic on it |
| Severity 3, evidence 0–1 | Research task first (recordings, a five-person usability check, a poll) |

## 2. Impact × confidence ÷ effort

Each on a 1–5 scale.

**Impact**
| Score | Guide |
|---|---|
| 5 | Biggest-leak step, high volume, plausible lift could move the overall goal noticeably |
| 3 | Meaningful step or a major segment (e.g. all mobile traffic) |
| 1 | Low-volume step or a small segment |

Estimate: visitors reaching the step per month × plausible relative lift × value
per conversion. Write the estimate down so it can be checked later.

**Confidence**
| Score | Guide |
|---|---|
| 5 | Evidence score 3 and a similar change worked before in this product |
| 3 | Evidence score 2 |
| 1 | Heuristic only |

**Effort**
| Score | Guide |
|---|---|
| 1 | Copy or configuration change, under a day, readable sample within two weeks |
| 3 | Design and front-end work, a sprint, or needs a month of traffic |
| 5 | Cross-team build, legal review, or traffic too low to read within a quarter |

Priority = impact × confidence ÷ effort. Ties go to the hypothesis closest to
the biggest leak.

## 3. Worked example (fictional: Acme Learning signup funnel, mobile)

Funnel (four weeks, mobile, all sources):

| Step | Entrants | Step conversion | Lost |
|---|---|---|---|
| Landing view | 40,000 | 22% click CTA | 31,200 |
| Signup form start | 8,800 | 48% submit | 4,576 |
| Submit → verified | 4,224 | 70% verify | 1,267 |
| Verified → first lesson | 2,957 | 55% | 1,331 |

Desktop converts 35% at the landing step and 66% at the form. Biggest absolute
loss is the landing view; biggest gap versus desktop is the form.

| # | Issue | Dimension | Sev | Evid | Hypothesis | I | C | E | Priority |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Hero headline is a slogan; poll answers say "what is this?" | Value prop | 3 | 2 | Outcome headline + product screenshot raises CTA clicks | 5 | 3 | 1 | 15 |
| 2 | Paid-social ads promise "5-minute lessons"; page never mentions it | Relevance | 3 | 2 | Message-matched variant for paid social | 4 | 3 | 2 | 6 |
| 3 | Form asks for phone and job title; field analytics show 30% abandon at phone | Friction | 3 | 3 | Remove both fields from signup | 4 | 5 | 1 | 20 |
| 4 | Verification email arrives late; first lesson blocked until verified | Friction | 2 | 2 | Let users start a lesson before verifying | 3 | 3 | 3 | 3 |
| 5 | CTA button below the fold on small phones | Mobile | 3 | 3 | Fix now (layout bug), no test | — | — | — | fix now |
| 6 | Testimonial carousel autoplays | Trust | 1 | 1 | Polish pass | — | — | — | batch |

Order: fix #5 now (with approval), test #3, then #1, then #2. #4 needs an
engineering estimate and a check with `product-analytics` on whether verified
status predicts retention before deciding.

## 4. Backlog hygiene

- Keep one backlog per funnel, with status (idea, researching, ready, in test,
  won, lost, flat, shipped).
- Re-score after every test: results change the confidence of related ideas.
- Archive losses and flat results with the learning, so they aren't re-run
  blindly six months later.
