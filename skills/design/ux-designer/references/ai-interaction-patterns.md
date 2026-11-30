# AI interaction patterns

## 1. Chat, structured UI or hybrid

| Signal | Lean toward |
|---|---|
| Open question, unknown shape of answer, exploration | Chat |
| Same task repeated often, precise inputs, comparisons | Structured UI (forms, tables, filters) |
| Visual or spatial work (layouts, schedules, diagrams) | Structured UI with direct manipulation |
| Needs context that persists across sessions | Structured UI with saved objects; chat as an entry point |
| User doesn't know what's possible | Hybrid: chat with suggested prompts and structured results |

**Hybrid pattern:** the user asks in natural language; the AI answers with a structured component (a study plan card, a quiz draft, a table) that can be edited directly. Example: an Acme Learning learner types "I have 20 minutes a day for 3 weeks, help me learn SQL", and gets an editable plan card with days, lessons and durations, plus an "Add to my calendar" button that needs confirmation.

Avoid: a chat box as the only way to do something the UI could do with two taps.

## 2. Setting expectations

- Say what the AI can and can't do at the entry point, in one line, with 2–4 example prompts that show its range.
- Label AI-generated content as such where it matters for trust (grades, feedback, factual claims).
- Show latency honestly: stream text, or show steps ("Reading your notes… Drafting questions…").

## 3. Showing uncertainty

- **Ground claims:** cite sources the user can open (lesson, page, timestamp).
- **Say when unsure** in words, not invented percentages: "I couldn't find this in the course material; this answer is from general knowledge."
- **Offer alternatives** when the request is ambiguous ("Did you mean SQL joins or Python joins?") instead of guessing.
- **Differentiate visually** between verified data (from the database) and generated text.
- Never present a guess about a person (skill level, likely to churn) as a fact to that person or to others.

## 4. Proposals, not silent actions

Any AI output that would change data, content or settings arrives as a **proposal**:

```
[AI draft] 10 quiz questions for "Intro to SQL — Lesson 3"
  - Each question editable inline
  - Accept all / Accept selected / Regenerate / Discard
  - "Why these?" → shows which lesson sections they came from
```

- The user can edit before accepting.
- Partial acceptance is possible.
- Regeneration keeps the user's edits unless they choose otherwise.
- Nothing is published to learners until a human creator approves.

## 5. Confirming consequential actions

Consequential = costs money, contacts other people, deletes or overwrites, publishes, changes permissions, or can't be undone.

Confirmation must:
- Summarize exactly what will happen, with the objects and counts ("Send reminder email to 48 learners in 'SQL Cohort 3'").
- Show a preview where possible.
- Use a specific action label ("Send to 48 learners"), not "OK".
- Not be skippable by the AI itself; the human presses the button.

Don't over-confirm: routine, reversible actions use undo instead of a dialog.

## 6. Undo and recovery

- Reversible actions: act immediately, show a toast such as "Note deleted. Undo" for at least 5–10 seconds, keep version history for AI edits.
- Irreversible actions: confirmation plus, where possible, a delayed execution window ("Sending in 30 s. Cancel").
- Keep the previous version when the AI rewrites something; allow "restore previous".

## 7. Failure and refusal

- When the model errors, times out or refuses: say so plainly, keep the user's input, offer retry and a manual path.
- Never show raw model output that failed parsing; show a fallback.
- If content is blocked by safety filters, explain in general terms without lecturing.

## 8. Feedback loops

- Lightweight feedback on AI outputs (thumbs, "this was wrong because…") that is optional and close to the output.
- Tell users what feedback does ("Helps improve suggestions for your courses").
- Log accept / edit / reject rates per AI feature; they are better quality signals than thumbs.

## 9. Agents acting over several steps

- Show a plan before executing multi-step work; let the user edit or remove steps.
- Show progress and the current step; allow pause and stop at any time.
- Stop and ask at any consequential step (see section 5).
- End with a summary of what was done, with links to each change and an undo where possible.

## 10. Accessibility for AI surfaces

- Streaming text announced politely (`aria-live="polite"`), not character by character.
- Suggested prompts are real buttons.
- Generated components follow the same accessibility rules as hand-built ones.
