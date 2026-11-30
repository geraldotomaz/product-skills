# UX audit scorecard

Ten dimensions, each scored 0–3. Total out of 30. Score what you can observe; if a dimension can't be assessed (no AI in the flow, for example), mark it N/A and scale the total.

| Score | Meaning |
|---|---|
| 0 | Broken: blocks users or is missing entirely |
| 1 | Poor: works with significant friction or for some users only |
| 2 | Good: works well, minor issues |
| 3 | Excellent: nothing meaningful to improve |

## Dimensions

| # | Dimension | What a 3 looks like | Common failures |
|---|---|---|---|
| 1 | **Job fit** | Flow matches how users actually do the job; no step exists only for the system's sake | Steps that serve internal data needs; wrong mental model |
| 2 | **Clarity** | On every screen, the user knows where they are, what it's for and what to do next | Ambiguous headings, competing primary actions, jargon |
| 3 | **Efficiency** | Minimum steps; smart defaults; no re-entry of known data | Redundant fields, unnecessary confirmations, deep navigation |
| 4 | **State coverage** | Empty, loading, partial, error and success are all designed | Blank screens, infinite spinners, raw errors |
| 5 | **Error prevention and recovery** | Constraints prevent errors; recovery keeps input; undo exists | Lost input, vague errors, no way back |
| 6 | **Cognitive load** | Progressive disclosure; recognition over recall; choices limited | Walls of options, hidden info needed to decide |
| 7 | **Copy** | Specific, consistent, plain-language, user's vocabulary | "Submit", inconsistent terms, blame in errors |
| 8 | **Accessibility** | Meets WCAG 2.2 AA: keyboard, focus, labels, contrast, target size, motion | Unlabeled icon buttons, focus traps, color-only meaning |
| 9 | **Trust and control** | Consequential actions confirmed; no dark patterns; data use explained | Pre-checked upsells, hidden cancellation, surprise charges |
| 10 | **AI behavior** (if present) | Right interface choice; uncertainty shown; proposals editable; failures recoverable | AI acts silently, fake confidence, chat-only for structured tasks |

Score bands: **26–30** ship-ready · **20–25** fix majors before launch · **12–19** needs redesign of weak areas · **< 12** rethink the flow.

Any **Critical** finding blocks launch regardless of total score.

## Severity

| Severity | Definition |
|---|---|
| Critical | Prevents task completion, loses data, excludes a group of users (e.g. keyboard-only), or causes unintended consequential actions |
| Major | Causes errors, significant delays or confusion for many users |
| Minor | Noticeable friction; users recover on their own |
| Cosmetic | Polish; no effect on task success |

## Audit procedure

1. Define the user, job and success criteria for the flow.
2. Walk the flow as a first-time user, then a returning user, then keyboard-only, then with a screen reader if possible, then on a small phone and a slow network.
3. Force the unhappy paths: empty data, invalid input, server error, offline, permission denied, AI failure.
4. Log every finding in the table below.
5. Score each dimension after the walk, not during.
6. Pick the top three fixes by severity × frequency × effort.

## Report template

```
UX audit: <flow name>         Date:         Auditor:
User and job:
Platforms tested:

Scorecard
| Dimension | Score | Note |
| 1 Job fit | 2 | … |
...
Total: 21 / 30 → fix majors before launch

Findings
| # | Where (screen / step / file:line) | Finding | Dimension | Severity | Fix |
| 1 | Checkout step 2 | Card errors clear all fields | 5 | Critical | Keep input; inline error per field |

Top 3 fixes
1.
2.
3.

Untested assumptions → suggested research (see ux-research):
```

## Example (Acme Learning, course enrollment flow)

- Job fit 2 · Clarity 2 · Efficiency 1 (asks for country twice) · State coverage 1 (no empty state for "no courses match") · Errors 2 · Cognitive load 2 · Copy 2 · Accessibility 1 (price filter is a drag-only slider) · Trust 3 · AI 2 (recommendations unexplained).
- Total 18/30 → needs redesign of efficiency, states and accessibility.
- Top fixes: add a keyboard-operable alternative to the price slider (Critical, 2.5.7); remove duplicate country field; design "no matching courses" state with filter reset.
