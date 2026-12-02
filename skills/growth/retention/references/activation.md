# Activation: validating the metric and building the path

Read this when defining or checking an activation metric, or when redesigning
onboarding, the first session, or any screen between signup and habit.

The use case, natural cadence, retention metric and the meaning of the habit
moment are owned by `growth-model`. This file assumes they exist.

---

## 1. The three moments, defined backwards

| Moment | Plain description | What its metric must predict |
|---|---|---|
| **Habit** | The user repeats the core action at the natural cadence | Long-term retention |
| **First value** | The user experiences the value proposition for the first time | The habit metric |
| **Setup** | The user has done what the product needs to deliver first value | The first-value metric |

Work from the retained user back to setup. Defining forwards tends to stop at
the first easy-to-move step and call it activation.

Common confusion: a setup step mistaken for first value. "Followed five topics"
is setup; "read a lesson that felt relevant" is first value. If a step is
something the product needs from the user, it is setup.

**First value can depend on someone else.** For a product where a learner
invites a study partner, first value may be the partner joining, not the invite
being sent. Design and measure for the moment that actually delivers value.

**First value should include a quality signal when possible.** "Finished a
lesson" predicts less than "finished a lesson and rated it useful", because
the moment is about it working, not just happening.

---

## 2. Validating the activation metric

### 2.1 Define success

Choose a point on the **flat part** of the retention curve to predict: far
enough from the habit window to mean something, close enough that enough
cohorts have reached it.

| Natural cadence | Typical success point |
|---|---|
| Daily | Active around day 28 |
| Weekly | Active around month 3 |
| Monthly | Active around months 6-9 |

Only include users who signed up long enough ago to reach that point, and
long enough ago that the whole success window is observed (if the data ends
mid-day, the last complete day is the day before). Users who cannot be
observed yet are excluded, not counted as lost.

Before counting anything, check for duplicate events (a second tracker,
a replayed import, the same event id twice). Duplicates inflate exactly the
counts the thresholds are built on.

State the day convention: "day N" is either the calendar day N days after the
signup date (signup date = day 0) or the N-th 24-hour window after the signup
time. Either works; pick one, write it down, and use it for both the threshold
window and the success window.

### 2.2 Build the table

One row per user. A `retained` column (1/0 at the success point). One column per
candidate threshold, each 1/0:

| user | retained | ≥1 day in 14 | ≥2 days in 14 | ≥2 days in 28 | ≥3 days in 28 | ≥4 days in 28 |
|---|---|---|---|---|---|---|
| u_001 | 0 | 1 | 1 | 1 | 0 | 0 |
| u_002 | 1 | 1 | 1 | 1 | 1 | 1 |

(fictional rows)

Fix the candidate unit and windows before sweeping, and state them: by default
candidates are "core action on at least N **distinct days** within the first D
days", with D chosen from the natural cadence (7 for a daily product, 14 for a
weekly one) and N from 1 upward. Raw event counts ("5 lessons") are a
comparison, not the default, because one long session should not look like a
habit. Explore a second window only after the first sweep.

When asking a data team for this, bring the business question, the exact table
shape, the period, and what the result will decide. A precise shape turns a
long negotiation into a short request.

### 2.3 Score each candidate

For each candidate build the 2×2 table and compute the scores below.

|  | Retained | Not retained |
|---|---|---|
| **Met threshold** | a | b |
| **Missed threshold** | c | d |

| Measure | Formula | Question it answers |
|---|---|---|
| **Reach** | a + b, and c + d | Is each group big enough to act on? |
| **Positive predictive value (PPV)** | a / (a + b) | Of those who met it, how many retained? |
| **Negative predictive value (NPV)** | d / (c + d) | Of those who missed it, how many did not retain? |
| **Risk ratio (RR)** | [a / (a + b)] / [c / (c + d)] | How many times more likely to retain if met |
| **Odds ratio (OR)** | (a · d) / (b · c) | Same direction, on the odds scale |
| **Phi (correlation)** | (a·d − b·c) / √[(a+b)(c+d)(a+c)(b+d)] | How well the threshold separates retained from not retained |

95% confidence intervals, on the log scale:
- RR: exp[ln(RR) ± 1.96 · √(1/a − 1/(a+b) + 1/c − 1/(c+d))]
- OR: exp[ln(OR) ± 1.96 · √(1/a + 1/b + 1/c + 1/d)]

An interval that includes 1 means the threshold does not separate the groups.
A huge OR with a wide interval usually means one cell is tiny; read it next to
reach.

**Default selection rule** (state it in the answer, and deviate only with a
reason): among candidates where both groups have at least 30 users, pick the
highest phi. Treat phi below 0.3 as not predictive. If two candidates are
within about 0.01 phi, prefer the one with more reach or the simpler sentence.

Both predictive values matter. High PPV alone can simply mean most people
retain anyway; a tiny window often has great PPV and poor NPV because many who
missed it retained regardless.

A quick visual alternative: draw the overlap between "met the threshold" and
"retained". You want a big overlap, little of the threshold outside retained,
and a threshold circle that is not tiny.

### 2.4 Decide

1. Drop candidates below the phi floor (0.3) or with a group under 30 users.
2. Look for the **inflection**: the count where correlation jumps. Beyond it,
   gains are small and the sample shrinks.
3. **Simplify and name.** Between near-equal options pick the one the team can
   say in one sentence and measure the same way every time ("4 learning days in
   the first 28" beats "3 learning days in 19"). Simpler is often also more
   predictive.
4. Repeat for first value (target: the habit metric) and setup (target: first
   value). Setup should use an action different from the core action.

Patterns that show up when reading results:
- **Flat and low across counts:** the action does not drive retention. Wrong action.
- **Flat and high:** doing it once is enough; repeating it adds nothing.
- **Rises then falls:** the common case. The peak is the balance point; the
  fall is the sample shrinking.

Fields that every user fills (variance near zero) cannot predict anything.
Profile completion is a frequent example of a mandatory step that predicts
little.

### 2.5 Prove it

Correlation is a hypothesis. Run an experiment that deliberately moves more
users to the threshold and check whether that cohort retains better. Without
it you may be optimizing a symptom of people who would have stayed anyway.

**Time to habit** (median days from signup to meeting the habit metric) is the
ruler for everything else: the first-value window must fit inside it, and any
activation intervention that lands after it is too late.

---

## 3. Building the path

### 3.1 Why activation flows fail

- **Moving the number without moving the behavior.** Choosing things on the
  user's behalf, or making a field mandatory, raises a metric and produces no
  durable user. Before celebrating a jump, ask whether behavior changed or only
  a form did.
- **Starting with add-ons.** A stack of tooltips announcing features teaches
  nothing.
- **Copying another company's flow.** Their users know and want different
  things. Use it as inspiration, never as a prescription.

### 3.2 Match the flow to what the user brings

Before signup the user has formed expectations. At every step they re-ask:
is this for me, does it do what I want, is it worth the effort now, do I know
how? Mismatches are drop-off points.

- **Audience:** language and visuals must keep confirming "this is for you".
- **Promise:** restate the promise from the ad or landing page during the flow,
  not only before it.
- **Intent:** a visitor from a broad paid ad is exploring; one from a referral
  is deciding. Acquisition source predicts intent.
- **Know-how:** the less the user knows, the more guided the flow should be.
  Heavy guidance frustrates experts; open-ended screens confuse novices.

Where these split into clear buckets and you have a signal (source, landing
page, plan, a single question), branch the flow. Where they are a gradient,
personalize within one flow. Asking the user is the most expensive signal.

### 3.3 Layers, in order

1. **Product** is the foundation: what version of the product the user gets
   (full, simplified, or a guided first task), what is visually pointed at,
   what the copy asks them to do (from open guidance to an exact suggestion),
   and only then motivators (progress bars, checklists, social proof).
   Motivators stacked on a weak foundation do not help.
2. **Messages** (email, push, in-product) optimize; they rarely change the step
   function. Each one has one target action, a deep link to the exact screen,
   a hook about the user's goal, and a trigger tied to behavior (stalled at
   setup, did first value but not again). Do not try to teach the behavior
   inside the message. Track unsubscribes and ignores, not only clicks.
3. **Incentives** (money, time-limited access, status) must match the user's
   core motivation, be meaningful, and be costed honestly: much of it goes to
   people who would have acted anyway.
4. **People** (onboarding calls, success managers) for research, for rescuing a
   bad first-value experience, and for complex products with the right user.
   Build it in support of the product, not as a substitute.

Heavier guidance converts more on the immediate step and teaches less. Use it
for one-time information collection (setup); use lighter guidance where you
want a repeated behavior.

### 3.4 Setup

One question: **what is the minimum the product needs to deliver first value?**
Information, permissions (notifications, integrations) and social (who else
must be there). Every extra field is a cost charged to every acquired user.
Ask for each item at the moment its payoff is visible.

### 3.5 First value

- Make the core action the obvious first move.
- **Pre-fill the first session** with something personal (their goal, their
  material, a relevant example) instead of a blank screen.
- Keep supporting actions that lead to the core action; remove distractions
  that the non-reachers did and the reachers did not.
- **Empty states** redirect to the core action with an example. A dead end is
  a drop-off.
- First value is time-bound. Do not keep nagging users whose window has long
  passed; it adds cost and annoyance.

### 3.6 Habit

The loop is trigger, action, reward, reinforcement. The natural trigger comes
from the user's problem; prompted triggers (time with consequence, a change in
their data, a peer action, a recommendation) accelerate it. Place cues where
the trigger actually happens, which is often outside the product (calendar,
inbox, browser). Offer anything that needs installation **after** first value,
not in setup. One well-fitted habit strategy beats two half-built ones.
`growth-model` covers loop types and trigger tapering.

### 3.7 Walk the flow forwards

Build backwards, then check forwards. Treat the user as having a limited
supply of energy. Each step either spends it (forms, decisions, unclear names,
signs the product is not for them) or refills it (signs it is for them, value
delivered, progress). Mark every step + or -. Where cumulative effort exceeds
the energy, people drop.

- Alternate asks and gives. For each ask, name what comes back.
- If an ask returns nothing, remove it (example: forced email verification
  before any value, without a security reason).
- Order matters: asking for an email first and the password later lets you
  re-engage people who drop in between.
- Invented names for familiar things cost energy to decode.

---

## 4. Diagnosing the funnel

1. **Qualitative comparison** between each pair of moments: what reachers did
   that non-reachers did not (emphasize), and the reverse (remove). Sources:
   session logs (a few dozen of each group already show patterns), a short
   survey sent near the drop point, recordings, moderated tests.
2. **Survival by cohort:** signup, setup, first value, habit, in counts and
   percentages, plus each cohort minus the average. Where do we lose most? Is
   it improving?
3. **Segmented survival:** persona, acquisition source, landing page, device,
   plan, notification opt-in, incentive received, human contact. State the
   question each cut answers. Users who arrive with a narrow specific intent
   often clear setup easily and then fail to form a habit: they solve one task
   and leave.

Example (fictional, Acme Learning): learners arriving from a single-course ad
reach setup faster than average but form the habit less often, while homepage
visitors struggle with setup yet retain better once through. The fix for the
first group is a second, recurring use case, not a faster setup.

Segmentation never proves cause. It produces hypotheses for research,
correlation work and experiments.
