# Skill audit: design (`ux-research`, `ux-designer`, `ui-designer`, `design-system`)

Static review, 2026-12-07, same method as `SKILL-AUDIT-growth.md`. **None of these skills has test evidence**; every judgment is [untested]. Scores are reviewer judgment (0 / 1 / 2), not a validated metric.

## Scores

| Dimension | `ux-research` | `ux-designer` | `ui-designer` | `design-system` |
|---|---|---|---|---|
| Format valid | 2 | 2 | 2 | 2 |
| Description: what and when | 2 | 1 (two phrases belong to other skills) | 2 | 2 |
| Body delivers the description | 2 | 2 | 2 | 2 |
| Concrete details | 2 | 2 | 2 | 2 |
| Flow from input to output | 2 | 2 | 2 | 2 |
| Inputs and outputs explicit | 2 | 2 | 2 | 2 |
| Failures and edge cases | 2 (no decision, ethics, contradicting evidence) | 2 (branches, five states, AI failure) | 1 (only "no system yet") | 2 (hard vs soft gate) |
| Size | 136 lines | 122 lines | 120 lines | 116 lines |

The strongest category so far. Each skill states concrete thresholds, covers edge cases and has a human approval section that says exactly what needs sign-off.

## Must-know content vs textbook

| Skill | Likely must-know | Likely textbook |
|---|---|---|
| `ux-research` | "What would change our mind" written before fieldwork; questions about past episodes, not hypotheticals; a disconfirming segment in recruiting; confidence grades with explicit criteria; no percentages from 10 people; consent before AI transcription | Method descriptions |
| `ux-designer` | Five states per screen with a minimum for each; points of no return need confirmation or undo; WCAG 2.2 criteria added in 2.2 (focus not obscured, target size, dragging, redundant entry, accessible authentication); AI output as an editable proposal | Recognition over recall, progressive disclosure |
| `ui-designer` | Use the existing system before inventing; the list of "AI-looking" defaults to avoid (a case where the skill must override what a model tends to produce); stress tests with real content | Hierarchy, type scale basics |
| `design-system` | Product code uses semantic tokens only; hard vs soft violations with a three-way verdict; pin versions, never `@latest`; add to the system only after reuse in two places | Token tiers as a concept |

## Findings

**Two owners for "chat or structured UI".** `ux-designer` Step 5 and `ai-product-manager` Step 3 both decide between chat, structured UI and a hybrid, and both descriptions trigger on it ("should this be a chat or a form" vs "choosing between chat and structured UI"). The content agrees, but the repo rule is one owner per concept. Suggested split: `ux-designer` owns the interaction pattern; `ai-product-manager` keeps whether the feature should use AI at all and links to `ux-designer` for the interface.

**`ux-designer` triggers on a data question.** "why do users drop here" in its description is the job of `conversion-optimization` (locate the leak with data) and `product-analytics` (why a metric moved). `ux-designer` comes after the leak is found. Keep "audit this flow" and drop the drop-off phrase.

**`ui-designer` has little failure guidance.** It covers "no design system yet" but not conflicting brand guidance, missing real content (it forbids placeholder copy but does not say what to do when none exists), or a design system that itself fails contrast. Minor; listed, not proposed.

**Consistent conventions.** Severity is Critical / Major / Minor / Cosmetic in both `ux-designer` and `ui-designer`; target size (24 px minimum, 44 px recommended) and contrast thresholds match across the three skills that state them; `ux-designer` points to `ui-designer` for contrast detail instead of repeating it.

**Content rules:** examples use Acme Learning. Tools are named only as options (Notion, Dovetail, Radix, shadcn/ui, Storybook), with versions pinned and a warning not to copy them blindly. No course names or secrets.

## Proposed changes (each needs the owner's OK)

| # | Skill | Change | Why |
|---|---|---|---|
| 26 | `ai-product-manager`, `ux-designer` | `ux-designer` owns chat vs structured UI; `ai-product-manager` Step 3 links to it and drops the phrase from its description | One owner per concept; trigger overlap |
| 27 | `ux-designer` | Drop "why do users drop here" from the description | Trigger belongs to `conversion-optimization` and `product-analytics` |

Applied 2026-12-07: 26 and 27. Not retested. `plan-initiative` and `feature-strategic-review` also point to `ux-designer` for the interface choice.
