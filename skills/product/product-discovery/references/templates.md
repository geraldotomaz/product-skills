# Templates, with a worked example

All numbers below are fictional (Acme Learning, an imaginary learning app).

## Opportunity table

```
Outcome:  more adult learners still studying in week 4 (now 41% of a signup cohort)
Segment:  working adults learning a language on mobile
Rule:     largest reach × severity in the segment, confidence medium or better

| Opportunity (customer's words)              | Reach / month            | Severity, workaround                     | Outcome link        | Confidence | Source                                   |
|---------------------------------------------|--------------------------|------------------------------------------|---------------------|------------|------------------------------------------|
| Lessons don't fit my 10-minute gaps         | ~2,100 abandon mid-lesson | Gives up the lesson; no workaround       | +1 to +3 pts (est.) | High       | events, Nov; 9 of 14 interviews          |
| I don't know what to study next             | ~600 (est. 15–25%)        | Repeats old lessons                      | +0.5 to +1 pts      | Medium     | 6 of 14 interviews; 40 tickets           |
| Catching up feels impossible after a week   | ~900 return after a gap  | Quits; some restart the course           | +1 to +2 pts        | Medium     | events; 5 of 14 interviews               |
| I want to study offline on flights          | ~80 (est.)               | Downloads videos elsewhere               | <0.5 pts            | Low        | 12 requests from 9 accounts              |

Chosen:   Lessons don't fit my 10-minute gaps
Not now:  offline study (small reach in the segment); what-next (revisit after the gap work)
```

## Solutions for the chosen opportunity

```
1. 5-minute lessons: split every lesson into two halves with a save point
2. Resume anywhere: auto-save mid-lesson and reopen exactly there
3. No build: a "commute pack" playlist of the existing shortest lessons
Leading: 1, with 2 as a cheaper fallback
```

## Assumption board

```
| # | Risk        | Must be true that…                                          | Importance | Evidence | Test? |
|---|-------------|-------------------------------------------------------------|------------|----------|-------|
| 1 | Value       | Commuting learners will choose a 5-minute lesson when offered | High       | Low      | Yes   |
| 2 | Value       | Finishing short lessons keeps them studying in week 4        | High       | Low      | Next  |
| 3 | Usability   | They find the short option on the home screen                | Medium     | Medium   | Later |
| 4 | Feasibility | Content can be split without rewriting each lesson          | High       | Medium   | Spike |
| 5 | Viability   | Short lessons do not lower conversion to paid               | Medium     | Low      | After |
Riskiest: #1, then #2
```

## Test card

```
Assumption:   commuting learners will choose a 5-minute lesson when offered (#1)
Method:       fake door: a "5-minute lesson" button on the home screen, weekdays 6–10 am
Audience:     learners in the segment, active in the last 14 days, mobile
Sample:       2 whole weeks; ~1,500 expected to see the button
Metric:       share of people who saw the button and tapped it (per person, not per view)
Baseline:     the "Continue lesson" button in the same slot: 7% of viewers tap it
Continue if:  ≥ 6% tap it
Kill if:      ≤ 3% tap it
In between:   run a concierge week with 10 learners to see whether short lessons get finished
On tap:       "Short lessons are coming soon. Want a reminder when they're here?"
Cost:         1 day of engineering, 1 event
Owner:        PM of the learning team
Approval:     needed before launch (reaches real users)
```

## Discovery log

```
| Date       | Opportunity                       | Assumption        | Method     | n      | Result          | Decision  | Decided by |
|------------|-----------------------------------|-------------------|------------|--------|-----------------|-----------|------------|
| 2026-12-01 | Lessons don't fit 10-minute gaps  | #1 choose short   | Fake door  | 1,480  | 8.1% tapped     | Continue  | PM, design |
| 2026-12-15 | Lessons don't fit 10-minute gaps  | #2 keeps studying | Concierge  | 10     | 7 of 10 on 4+ days | Continue  | PM         |
| 2026-11-20 | Offline study                     | demand            | Requests   | 9 accts | Low reach      | Not now   | PM         |
```
