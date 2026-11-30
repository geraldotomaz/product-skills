# Templates

Fill with the user's real numbers or clearly labeled fictional ones. Every
number carries its source (query, dashboard, survey, estimate) and date.

---

## 1. Retention Diagnosis

```
Product / use case:            Retention metric (from growth-model):
Natural cadence:               Data sources checked for coverage: [list each product area + where it logs]
Period analysed:               Cohorts excluded (too young / data issues):

TOP LINE
  Curve shape:                 [decays to zero | flattens low | slow slope | smile]
  Retention where it flattens: __% (period __)
  Time to habit (median):      __ days
  Quick ratio / waterfall:     [link to saas-metrics-and-bizops output]
  Required retention:          [scenario grid: market share × retention → revenue]

TRENDS
  Shift (newer vs older cohorts, early vs late):
  Slope in the flat part (rising / falling):
  Outliers and calendar events (diagonal bands):

SEGMENTS (one row per cut)
  | Cut | Segment | n | Flattens at | Time to habit | Shift | Note |

CHURN SPLIT
  Voluntary __% | Involuntary __% (payment __%, product-caused __%) | Unknown __%

TRAPS CHECKED
  [ ] survivorship  [ ] mix shift  [ ] calendar vs cohort  [ ] small n shown
  [ ] right censoring  [ ] coverage  [ ] billing status vs payment

DIAGNOSIS:    which lever (activation / engagement / involuntary / win-back) and why
CONFIDENCE:   high / medium / low, and what would change it
NEXT STEP:
```

## 2. Activation Metric Validation

```
Success point predicted:  [e.g. active in month 3]     Eligible signups: [date range, n]
Moment being validated:   [habit | first value | setup]  Target: [retention | habit metric | first-value metric]

| Candidate | n met | Correlation | PPV | NPV | Note |
|-----------|-------|-------------|-----|-----|------|
| ≥1 day in 28 |   |             |     |     |      |
| ≥2 days in 28 |  |             |     |     |      |
| ...       |       |             |     |     |      |

Inflection at:
Chosen metric (one sentence):
Why this over the runner-up:
Experiment to test causality:  [change, audience, holdout, success measure, duration]
```

## 3. User State Definitions

```
| State | Rule (on the retention metric) | Window | Source | Owner |
| New | | | | |
| Activating | | | | |
| Current (casual / core / power) | | | | |
| At risk | | | | |
| Dormant – voluntary | | | | |
| Dormant – involuntary | | | | |
| Churned | | | | |
| Resurrected | | | | |

Validation of tier boundaries vs long-term retention:
Other teams' definitions that differ, and which one this uses:
```

## 4. Engagement Opportunity Brief

```
Transition:            [from tier/state] → [to tier/state, or feature X adopted]
Mindset(s) involved:   [from interviews]
Why people slip back:  [moved-and-stayed vs moved-and-slipped comparison]
Eligibility signal:    [data rule]
Pool size:             n = __     Value per transition: __ (retention lift, revenue)
Priority score:        pool × value = __
Placement:             [end of flow | home | transactional message | ...]
Message (the why):
First-use path:        [mini activation steps; no empty state]
Frequency cap / conflicts with other opportunities:
Measure:               share of exposed users who formed the new habit, vs holdout
Approval:              [name/role, date] — required before launch
```

## 5. Churn Reason Taxonomy and Exit Survey

```
Survey moment:     [in cancel flow | email after N days dormant]
Required question: "What is the main reason you are leaving?"
  ( ) I got what I needed / finished
  ( ) Pausing for now, plan to return
  ( ) It does not do what I need
  ( ) It did not deliver what was promised
  ( ) Hard to keep up with / not enough time
  ( ) Too expensive for what I get
  ( ) Switching to another product
  ( ) Billing or account problem
  ( ) Other: ________
Optional: "What would have made you stay?" ________

Coding of free text:  [who, how often, into which buckets]
Response per reason:  [see churn-diagnosis.md §4.3]
```

## 6. Dunning Plan

```
Payment methods offered and failure rate by method:
Before expiry:     [notice timing, channels, backup method prompt]
At failure:        [banner, one-click update link, grace period length, access during grace]
Retry schedule:    [day offsets, decline codes not retried]
Card updater:      [enabled? confirmed with payment provider on date]
Recurring flag:    [confirmed?]
Checks reviewed:   [address match, others]
Backup routing:    [yes/no]
Final notice and downgrade rule:
Metrics:           recovery rate by reason and day, revenue recovered, involuntary share of churn
Approval:          [name/role, date] — required before any change ships
```

## 7. Win-back Campaign Brief

```
Gate passed?          curve shape: __ (source, date)
Audience rule:        [dormant since, ever activated, reason bucket, excluded segments]
Pool math:            inactive → activated → recent → response → habit → minus natural return
Reason addressed:     [taxonomy bucket]
Offer:                [what is new | new use case | incentive (cost, duration) | seasonal moment]
Trigger:              [activity | sequence from dormancy | calendar]
Channels and caps:    [external channels, opt-out handling, max messages per person]
Re-onboarding path:   [what returning users see first; blockers fixed: credits, plan, invoice, login]
Holdout:              __% random, same eligibility
Success metric:       re-established habit for N periods, treatment minus control
Side effects tracked: unsubscribes, complaints, refunds, support contacts
Stop rule:
Approval:             [name/role, date] — nothing is sent or scheduled before this
```
