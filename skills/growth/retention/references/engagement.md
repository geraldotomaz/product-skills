# Engagement: depth, loops, feature adoption and moving users between tiers

Read this when choosing an engagement metric, defining engagement tiers,
deciding which feature to promote to whom, or designing in-product
recommendations.

Retention is breadth (active or not). Engagement is depth. Deeper engagement
pays off in four places: people stay longer, they touch acquisition loops more
often (sharing, inviting), they create more monetization moments, and switching
costs rise.

---

## 1. Three dimensions

| Dimension | Question | Example measure (Acme Learning, fictional) |
|---|---|---|
| **Frequency** | How often within the natural cadence? | Learning days per week |
| **Depth / intensity** | How much per session? | Lessons or minutes per learning day |
| **Breadth** | How much of the product? | Distinct feature areas used in 28 days (courses, quizzes, notes, study groups) |

Pick the **strategy** before the metric, because the ratio you track depends on it:

| Strategy | Typical engagement ratio | Watch out |
|---|---|---|
| Add a use case | Share of actives with 2+ use cases | Expensive; it is core product work |
| Raise frequency | Daily actives / weekly actives (or weekly / monthly) | Above the natural cadence it becomes spam and a reason to leave |
| Broaden features | Top-tier actives / all actives | Unused features feel like paying for clutter |
| Raise intensity | Time, spend or actions per session | Wrong goal for productivity tools: more time can mean it failed |

Most products have one natural strategy per use case; two use cases of the same
product can need different ones.

## 2. Measure on three levels

1. **Total engagement** across the active base in the window.
2. **Engagement per active user**, plotted on the same chart as the active base
   with a trend line. The base can grow while depth falls; only this view shows
   it.
3. **Engagement tiers**, the actionable buckets. This is the only level that
   becomes a scoreboard.

## 3. Defining tiers

Three mistakes:
1. **Defining tiers from today's distribution.** Calling the top decile "power"
   describes what the product achieved, not what the problem requires. If the
   natural cadence is weekly and most users are monthly, that gap is work, not
   the definition of core.
2. **No link to business value.** For each transition ask what moving someone
   from casual to core is worth. If it raises usage but not long-term
   retention, it is the wrong boundary.
3. **Assuming three tiers.** There may be two or five.

### 3.1 The natural-frequency histogram (do this first)

1. Pick a window of **28 complete days** ending on the last complete day of
   data (if the export stops mid-day, that day is excluded).
2. Include users who signed up before the window started (so everyone could
   be active on all 28 days) and who were active at least once in the window.
3. For each user count **distinct active days** on the core action in the
   window (de-duplicate events first; count days, not events).
4. Plot the histogram of 1–28 active days with counts, and read its shape:
   one hump near the natural cadence, a long low tail, or two humps (two use
   cases or two user types).
5. Starting cuts for a weekly product: **casual 1–3, core 4–11, power 12+**
   active days in 28 (less than weekly; weekly to about three times a week;
   more). For a daily product move the cuts up; for a monthly product use a
   longer window. Then validate the cuts as below and report the share and
   count in each tier, with users active in the window as the denominator;
   report eligible users with zero active days as a separate line.

Method: anchor **core** on the natural cadence; set hypotheses one step above
(power) and below (casual); correlate each with long-term retention and move
the lines to where the data bends. Report how many users are in each tier and
the flow between tiers each period.

## 4. Engagement loops

Every loop is trigger, action, reward, reinforcement.

- **Strengthen the core loop first.** Products with high frequency usually have
  one core loop and several supplementary ones around it (for a learning
  product: a reminder of a streak, a peer finishing the same module, a new
  lesson in a followed topic). Supplementary loops without a working core have
  nothing to supplement.
- **Each supplementary loop uses a trigger type:** time (with a consequence, not
  just elapsed days), change (new content, new data about the user), peer
  (someone they know did something), recommendation (the system noticed a
  relevant next step).
- **Build the brake with the first loop.** Frequency has an optimum, after
  which it degrades the experience. Give users controls, cap frequency per
  user across all teams, and warn when a person receives too much. If every
  team gets a new channel at once and nobody owns the cap, the product fills
  up with noise.

## 5. Continuation at end states

Find where flows end and where users exit, and put a useful next step there.
For productivity products the continuation must **finish the job faster**, not
stretch the session.

| Good continuation (fictional) | Session-stretching version |
|---|---|
| Finished a lesson → the quiz for that lesson, pre-loaded | "More courses you might like", unrelated |
| Finished a course → the certificate plus the next course in the path | Endless feed of short videos |
| Took notes → turn them into flashcards in one click | Generic search prompt |

## 6. Feature adoption

**Adoption is not value.** Rank features by retention lift, not by usage share.

1. For each feature, compare long-term retention of users who adopted it early
   against comparable users who did not (same signup period, same tier at the
   start). This is correlation; confirm with an experiment before investing.
2. Remove features with no lift from the promotion list before studying
   combinations.
3. Plot adoption (x) against lift (y). High lift with low adoption is the
   opportunity. High adoption with no lift should not be pushed.
4. Treat a feature to be promoted as a small product: its own problem, persona,
   natural cadence and first-value moment.

Broadening features works only when the features are **complementary** inside
one use case. Features that compete for the same time dilute each other.

## 7. Moving users between tiers

### 7.1 Find the opportunities

1. **Mindsets.** Within one tier there are several mindsets ("I only use it
   for exam prep", "I only use it on weekends"). Interview people who stayed in
   each tier for several periods: when did you last do X here, why, when did
   you do X elsewhere and why not here, what is this product good and bad for?
2. **Paths.** For each target transition, compare two groups most teams never
   separate: users who **moved up and stayed** versus users who **moved up and
   slipped back**. The second group holds the blocking belief. Log comparison
   shows what they touched; interviews show what they believed.
3. **Signal.** Translate each mindset into a data rule ("weekend only" =
   almost all activity on Saturday and Sunday). If it cannot be translated,
   estimate size with a sample survey. Do not skip sizing.
4. **Value.** `pool size × value of the transition`. A small pool with a
   valuable transition beats a large pool with a cheap one.

### 7.2 The move

Start from the destination and work back:

1. **Destination:** what success looks like for this feature or use case, at
   its own natural cadence.
2. **Eligibility signal:** who the person is, what they did, what they are
   doing now. Without it the same message goes to everyone, including people
   who already use the feature, which teaches them to ignore that space.
3. **Placement:** where you can reach them. Outside the product: dedicated
   messages, the transactional messages they already open (receipts,
   certificates, reminders), the website and login screen, cues inside tools
   they already use. Inside: the end of a flow, a highlight on the relevant
   control, shared surfaces like the home screen. The home screen is usually
   the widest-reaching placement, which is why it needs a per-user priority
   rule, not first come first served across teams.
4. **Message:** why this matters for this person, not the feature name.
5. **First-use path:** a mini activation flow (see `activation.md`) that never
   drops the user on an empty screen.

### 7.3 The feedback cycle

Signal → per-user priority list → placement and message → measure → back to
signal. Scoreboard: how many showed the signal, how opportunities ranked, how
many eligible users were exposed, and what share of exposed users formed the
new habit (not who clicked). Improve the cycle at two levels: better signals,
more mapped opportunities and better per-user ranking; then better use of each
placement, sharper messages and smoother first-use paths.

## 8. Traps

- Pushing the most-adopted feature instead of the highest-lift one.
- Skipping the eligibility signal and recommending what the user already uses.
- Prioritizing by pool size instead of value.
- One message per tier, ignoring the different mindsets inside it.
- Interviewing only people who succeeded.
- Optimizing supplementary loops before the core loop works, or without a brake.
- Treating continuation as screen time in a productivity product.
