# Event taxonomy and tracking plans

Works with any event pipeline (a customer data platform, GA4, Amplitude, Mixpanel,
or events written straight to the warehouse).

## 1. Naming conventions

| Element | Convention | Example |
|---|---|---|
| Event | Object + past-tense verb, Title Case | `Lesson Completed`, `Checkout Started` |
| Property | snake_case, a noun | `course_id`, `lesson_type`, `plan_interval` |
| Property values | lowercase, from a fixed list where possible | `video`, `quiz`, `reading` |
| Screen views | One `Screen Viewed` event with a `screen_name` property | not one event per screen |

Pick one convention and enforce it. Mixed styles (`lesson_complete`,
`LessonCompleted`, `Completed Lesson`) split the same behavior across names.

## 2. Event, property, trigger

Every row in the plan states all three:

- **Event:** what happened.
- **Properties:** how it happened, with type and allowed values.
- **Trigger:** the precise action that fires it, client or server side.
  "When the server confirms the lesson record is saved", not "when the user
  finishes learning". Never define a trigger as an outcome.

Fire business-critical events (payments, subscriptions, completions) from the
server. Client events are lost to ad blockers, closed tabs and flaky networks.

## 3. Intent, success and failure

For each core action, track the three kinds:

| Kind | Example | Answers |
|---|---|---|
| Intent | `Checkout Started`, `Quiz Opened` | How many tried |
| Success | `Subscription Created`, `Quiz Submitted` | How many made it |
| Failure | `Payment Failed` (with `reason`), `Quiz Abandoned` | Why they didn't |

Without intent and failure events you can count outcomes but cannot explain them.

## 4. Diverge, then converge

1. **Diverge:** walk the main user journey, positive and negative paths, and list
   every moment worth knowing about.
2. **Converge:** merge events that serve the same user job into one event with a
   property. `Video Lesson Completed`, `Quiz Lesson Completed` and
   `Reading Lesson Completed` become `Lesson Completed` + `lesson_type`.
3. **Budget:** a first version per product area of roughly 20–25 events and
   about 50 properties. Every event has a cost in implementation, data volume,
   QA and readability.

## 5. Tracking plan template

| Event | Trigger (exact) | Side | Properties (type, allowed values) | Question it answers | Owner | Status |
|---|---|---|---|---|---|---|
| `Lesson Completed` | Server saves completion record | server | `course_id` (string), `lesson_type` (video/quiz/reading), `duration_sec` (int) | Activation, engagement depth | Learning squad | live since 2026-03-02 |
| `Checkout Started` | User lands on payment step | client | `plan_interval` (month/year), `entry_point` (string) | Checkout funnel | Growth squad | planned |

Also record user/account traits (plan, signup date, acquisition channel) as
identify-style properties, and the identity rules: how anonymous visitors are
stitched to accounts across web and app. Without a shared identity, site and app
funnels cannot be joined.

## 6. QA before trusting an event

- [ ] Fires once per action (no double fires on re-render or retry)
- [ ] Fires on every platform that has the action
- [ ] Properties populated with allowed values; nulls rare and explained
- [ ] Event count reconciles with the domain table within an agreed tolerance
      (e.g. `Subscription Created` versus new rows in subscriptions)
- [ ] Property reflects the actual choice, not a screen default (a plan name read
      from the page before the user picks can be wrong for everyone using a promo link)
- [ ] Start date recorded; earlier periods are "not tracked", not zero
- [ ] Renamed or deprecated events mapped, so old and new series can be joined
- [ ] No personal data (emails, names, free text) in event properties

## 7. Instrument before launch

Data that was not collected does not exist retroactively. For any new solution,
ship at least the scorecard events (adoption, repeat use, value, team metric)
with the feature. Add finer instrumentation once the first days show whether the
problem is awareness or usage.
