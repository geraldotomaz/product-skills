# Discovery tests

Read this for Step 6: what each test can and cannot tell you, how many people
it needs, and what to do so it is fair to the people in it. Every test that
reaches real people needs human approval before launch.

## 1. Which test for which assumption

| Test | Tells you | Does not tell you | Typical cost |
|---|---|---|---|
| Commitment interview | Whether people will give time, an intro, data or a pilot slot | How many people in the segment would | Days |
| Fake door | Whether people reach for the feature when they meet it in context | Whether they would keep using it | Days, a button and an event |
| Landing page + sign-up | Whether the promise attracts the segment from a channel | Retention; often reaches people outside the segment | Days, plus traffic |
| Pre-order, letter of intent | Willingness to pay or commit | Long-term use | One to two weeks |
| Concierge | Whether the outcome is worth it to them when delivered by hand | Whether software can deliver it at the same quality | Weeks of a person's time |
| Wizard of Oz | Whether they use a product-shaped version repeatedly | Feasibility and unit cost | Weeks; a person behind the surface |
| Prototype test | Whether they understand and can use the design | Whether they want it | Days; 5 people per round |
| Feasibility spike | Whether it can be built with our stack | Whether anyone wants it | Days of engineering |
| Offline AI eval (`llm-evals`) | Whether the model reaches the quality bar on real inputs, at what cost | Whether users trust it | Days; 30–100 labelled examples |

Stack them: a fake door answers "do they reach for it", a concierge answers "is
the outcome worth it", a spike answers "can we". Each answers only its own
question.

## 2. Commitment interviews

Opinions are cheap; commitments are evidence. After learning about the problem
(see `ux-research` for the guide), ask for something with a cost:

- time: "can we set up 30 minutes next week to try an early version?";
- reputation: "who else on your team has this problem? Could you introduce us?";
- money or a slot: "would you join a paid pilot?" or a letter of intent.

Count how many agree and follow through, not how many say it sounds great.

## 3. Fake door

Put the entry point where the need arises (a button, a menu item, a plan
option) for the real feature that does not exist yet. On click, show at once:
"This isn't ready yet. Want us to tell you when it is?" Count clicks per
person who saw the door, and how many leave an address.

- **Baseline:** compare with the click rate of a comparable existing entry
  point in the same place, not with a number from elsewhere.
- **Sample:** to tell a 2% click rate from 5% you need about 200 people who
  saw the door; 1% from 2%, about 800 (one-sided 5% error, 80% power). Below
  that, report counts and call it directional.
- **Exposure:** show it only to the target segment; keep it up for whole weeks
  so every weekday counts; take it down when the threshold is reached.
- **Fairness:** say it is not ready immediately on click; never ask for
  payment details; do not show the door to the same person for weeks; log
  who saw it so they can be told when it ships.

## 4. Landing page and ads

Good for a new segment or a new product. Track: visitors from the intended
channel, sign-up rate, and the share of sign-ups that match the segment.
Traffic bought from a broad audience inflates sign-ups with people who will
never be customers; filter to the segment before reading. Spending on ads
needs approval with a budget cap.

## 5. Concierge and Wizard of Oz

- **Concierge:** the team delivers the outcome by hand, openly ("we'll do this
  for you this month"). Good for learning what "done" means to the customer.
- **Wizard of Oz:** the customer sees a product-like surface and a person does
  the work behind it. Good for learning whether they come back.
- Keep it small (5–20 customers), time-boxed, and say in the card when it
  stops. People's data is handled under the same privacy rules as the product.
  For an AI feature, record the inputs and the good outputs: they become the
  first eval set.

## 6. Thresholds

Write three zones before the test:

- **Continue** if at least X (e.g. "6 of 10 concierge learners finish a lesson
  on 4 or more commute days in two weeks").
- **Kill** if at most Y (e.g. "2 or fewer").
- **In between:** what sharper test follows.

Set X from what the bet needs to pay off, not from what would be pleasant to
see. At small n, prefer counts. If the decision is costly, say what a larger
test would cost and let a person choose.

## 7. Reading the result

- Compare with the thresholds on the card. If the card was not written first,
  say so and treat the result as exploratory.
- Look at who responded. A strong result from outside the target segment is a
  finding about another segment.
- Separate stated from observed: sign-ups are not use; use in week one is not
  retention.
- Record the result in the discovery log, including tests that killed ideas.
