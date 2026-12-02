# Flows, forms, onboarding and microcopy

## Flow mapping template

```
Flow: Resume a course (Acme Learning, mobile web)
User: returning learner, 2–5 spare minutes, on a phone
Job: "Get back into my course without figuring out where I was"
Entry points: push reminder, home screen, email link
Success: user is inside the next unfinished lesson

1. Open app from reminder          → system: deep-link to course, not home
2. See where they left off         → system: show last lesson + % done
3. Start next lesson               → one primary button
   ├─ Lesson deleted by creator    → explain, offer next available lesson
   ├─ Offline                      → show downloaded lessons only
   └─ Subscription expired         → explain, keep progress visible, offer renew
4. Finish lesson                   → feedback + next step (continue / stop for today)

Points of no return: none
Open questions: should reminders adapt to the time the learner usually studies?
```

## State matrix template

| Screen | Empty | Loading | Partial | Error | Success |
|---|---|---|---|---|---|
| Course list | First run: suggest 3 beginner courses | 3 card skeletons | Cards without progress, retry inline | "Couldn't load. Progress is safe." + Retry | Sorted by last studied |
| Lesson player | n/a | Thumbnail + spinner after 1 s | Video OK, transcript failed: link to retry | Offline: download prompt | Playing, progress saved |

## Forms

**Before adding a field, ask:** do we need it now? Can we infer it? Can we ask later?

Layout and behavior:
- Single column; group related fields with a short heading.
- Labels visible above fields. Placeholders show format examples only.
- Mark optional fields ("optional"), not required ones, when most are required.
- Use the right input type (`email`, `tel`, `number` only for quantities) and `autocomplete` tokens so browsers and password managers can fill them.
- Validate on blur or submit. Do not show errors while the user is still typing the first time.
- Inline errors directly under the field, in text plus icon, linked with `aria-describedby`. On submit, move focus to an error summary that links to each field.
- Never clear what the user typed after an error.
- Disable the submit button only while submitting (with a visible busy state), not as a hidden validation signal.
- Long forms: show steps and allow saving progress.

Error message formula: **what's wrong + how to fix it**.
- Bad: "Invalid input."
- Good: "Enter a date after today, like 12/03/2027."

## Onboarding

Principles:
1. **Time to first value** is the main metric. Define the value moment (Acme Learning: completing a first short lesson) and remove everything between sign-up and that moment that isn't essential.
2. **Ask questions that change the experience.** "What do you want to learn?" (changes recommendations) yes; "How did you hear about us?" during onboarding no.
3. **Learn by doing,** not by tours. Coach marks on the real interface beat a five-slide carousel.
4. **Allow skipping** every optional step; remember where the user stopped.
5. **Empty states are onboarding.** Every first-run empty state teaches the next action.
6. **Checklists** work for products with several setup steps (creators setting up a course): 3–5 items, the first one already done, each item a real action.
7. Treat behavioral nudges (reminders, streaks, commitment devices) as a separate design: never punish absence, and let people turn them off.

## Microcopy

| Element | Rule | Example |
|---|---|---|
| Buttons | Verb + object; say what happens | "Start lesson", "Save draft" |
| Headings | Say what the screen is for | "Pick up where you left off" |
| Empty states | What, why, next action | "No notes yet. Highlight text in a lesson to save a note." |
| Errors | What happened, is data safe, what to do | "We couldn't save your answer. It's kept on this device; we'll retry when you're back online." |
| Confirmations | Name the object and the consequence | "Remove 'Intro to SQL' from your library? Your progress will be deleted." / "Remove course" / "Keep" |
| Success | Brief, then the next step | "Lesson complete. Next: Joins (5 min)" |
| Loading | Say what is happening if > 2 s | "Building your study plan…" |

Voice: plain words, second person, short sentences, no jokes in errors, no blame ("You entered it wrong"). Use terms users used in research, and keep one term per concept across the product (don't mix "course", "class" and "program").

Localization: leave room for text 30–40% longer; avoid concatenating sentence fragments; don't put text in images.
