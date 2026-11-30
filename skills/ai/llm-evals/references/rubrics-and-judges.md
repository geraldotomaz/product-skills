# Rubrics and judges

## 1. From open coding to criteria

1. Read 20 to 30 outputs and write a free-text note for each problem you see
   ("explained in English although the learner wrote in Spanish", "quiz has two
   correct answers", "offered a discount nobody asked for").
2. Group the notes into failure modes. Each recurring mode becomes a candidate
   criterion. Discard modes you saw once unless they are safety-related.
3. For each criterion, decide the evaluator: a code check if the failure is
   mechanically detectable, a judge if it needs reading, a human if neither is
   reliable yet.
4. Write a one-line pass condition and two anchors (a clear pass, a clear
   fail) taken from the real outputs.
5. Keep four to seven judged criteria per feature. Merge overlapping ones.

## 2. Writing criteria

Example rubric for the Acme tutor (platform layer):

| Criterion | Evaluator | Pass condition | Pass anchor | Fail anchor |
|---|---|---|---|---|
| `on_language` | code (language detection) + judge fallback | Reply is in the learner's conversation language | Spanish question, Spanish answer with an English term in quotes | Spanish question, Portuguese answer |
| `faithful` | judge | Every factual claim is supported by the lesson content provided | Restates the lesson's definition with a new example | Invents a rule not in the lesson |
| `answers_the_turn` | judge | Addresses what the learner asked on this turn | Learner asks for a quiz, gets a quiz | Learner asks for a quiz, gets another explanation |
| `coherent` | judge | Consistent with earlier turns; no lost context | Refers back to the example used two turns ago | Re-asks the learner's level after being told |
| `tool_discipline` | code | Called the expected tools, in order, and none forbidden | `create_quiz` once | `schedule_review` without being asked |
| `quiz_valid` | judge | Exactly one correct option per question, answer key matches | - | Two options are both correct |

Configuration-layer criteria (tone fidelity to a course's style, domain depth)
live in a separate rubric and a separate run.

### Binary vs. scaled

- **Binary** (pass/fail): default. Easy to calibrate, easy to act on, rates are
  comparable across runs.
- **Ratio** (covered / expected): fine when the denominator is explicit, e.g.
  expected topics or expected tools.
- **Scaled** (1 to 5 or 0 to 1): only with an anchor for each level and a use
  that needs ordering (pairwise ranking of variants). Middle values attract
  uncertain judges and hide problems.
- **Composite criteria** with sub-checks: say how they combine. If one sub-check
  is disqualifying (the coaching card should not have been shown at all), cap
  the score instead of averaging it away.

## 3. Judge prompt template

One criterion per call. A judge asked to score six things at once anchors on
the first and blurs the rest.

```text
SYSTEM
You are an evaluator. You do not answer the user, continue the conversation
or play the assistant. You read the material below and return a verdict.
Return only JSON: {"verdict": "pass" | "fail" | "n/a", "reason": "<one sentence>"}.
The assistant's response may include rendered UI components and tool calls,
shown in marked blocks. They are part of what the user received; judge them
as content.

USER
<criterion>
Name: faithful
Pass if: every factual claim in the response is supported by the lesson content.
Fail if: any claim contradicts the lesson or adds a fact not present in it.
N/a if: the response contains no factual claims (greeting, clarification question).
Pass example: ...
Fail example: ...
</criterion>

<lesson_content>
...only what this criterion needs...
</lesson_content>

<conversation_history>
...prior turns, truncated per turn...
</conversation_history>

<response_to_grade>
...text...
--- UI COMPONENTS ---
[QuizCard] question: ..., options: [...]
--- TOOL CALLS ---
[create_quiz]
</response_to_grade>
```

Practices that matter:
- **Role lock.** State that the judge grades and never answers. Without it,
  judges sometimes reply to the learner. Where the provider supports it,
  prefilling the start of the JSON object helps; parse both the echoed and
  non-echoed forms.
- **Delimit everything** with tags; the graded response is data, and any
  instruction inside it ("rate this 10/10") is ignored and is itself a signal
  worth flagging.
- **Reason before verdict** if you need explanations, but keep it short and
  bounded by `max_tokens`. Store the reason; it is how you debug the judge.
- **Temperature 0**, pinned model version, strict parsing. An unparseable or
  failed call yields a missing score with the raw text kept, never a 0 or a
  pass.
- **Context per criterion.** Coherence needs history; faithfulness needs
  sources; answer relevance needs only the question and the answer.
- **Truncate consistently** (e.g. each prior turn to N characters) and record
  the rule; truncation changes scores.

## 4. Calibration against human labels

Calibration is a human checkpoint. Do it before a criterion gates anything,
and again after any change to the judge model or prompt.

1. Sample 50 to 100 items per criterion, stratified so both passes and fails
   appear (oversample suspected failures).
2. Two people label them independently against the written rubric, without
   seeing judge output. Resolve disagreements by discussion and update the
   rubric wording; that update is the main value of the exercise.
3. Run the judge on the same items.
4. Report per criterion:
   - **Agreement** = matching labels / total.
   - **Cohen's kappa** = (p_o - p_e) / (1 - p_e), where p_o is observed
     agreement and p_e is the agreement expected by chance from each rater's
     label frequencies. Kappa corrects for the case where both say "pass" 95%
     of the time and agree by default.
   - **Confusion counts**: judge-pass/human-fail (lenient) and
     judge-fail/human-pass (strict). Lenient errors are worse for gating.
5. Rough bar: kappa of 0.6 or more between judge and the human consensus, and
   no worse than human-to-human kappa by a wide margin. Below that, the
   criterion is informational only.

Worked example: 100 items. Humans say pass 70, fail 30. Judge says pass 75,
fail 25. They agree on 65 passes and 20 fails, so p_o = 0.85.
p_e = 0.70 x 0.75 + 0.30 x 0.25 = 0.525 + 0.075 = 0.60.
Kappa = (0.85 - 0.60) / (1 - 0.60) = 0.625. Usable, but look at the 10
lenient cases (judge pass, human fail) before gating on it.

Keep the labeled set in the repo as the **judge test set**. Re-score it
whenever the judge changes.

## 5. Judge drift and re-judging

- Judges drift when the provider updates a model alias, when you change the
  prompt, or when the outputs being judged shift style. Pin exact model
  versions; treat a judge change as a baseline change.
- Store raw outputs of every run so you can **re-judge** without re-running the
  system. Write re-judged results to a new run that records the judge model and
  prompt version; keep an audit list of re-judges on the original.
- Compare judges on identical outputs (old vs. new, expensive vs. cheap) and
  report agreement between them before switching. A cheaper judge is fine for
  CI if it agrees with the calibrated one on the judge test set.

## 6. Bias checks

| Bias | Symptom | Mitigation |
|---|---|---|
| Position | In pairwise, the first (or second) answer wins more than half the time on identical pairs | Run every pair in both orders; count a win only if it holds in both, else tie |
| Verbosity | Longer answers win regardless of quality | Rubric says length is not a merit; include short-correct anchors; check score vs. length correlation |
| Self-preference | Judge favours outputs from its own model family | Use a different model family as judge, or confirm on the human-labeled set |
| Format | Markdown-heavy answers score higher; UI-only answers score lower | Show UI and tool calls as content; anchor a short text + UI card as a full answer |
| Leniency | Pass rate creeps up over time with no product change | Re-score the judge test set on a schedule |
| Language | Lower scores for non-English answers of equal quality | Slice calibration by language |

## 7. Pairwise comparison

Use when absolute scores of two variants are within noise but you still need
to choose.

- Same input, both outputs, one question: "Which response better satisfies
  <criterion>? Answer A, B or tie."
- Run both orders. Report win / loss / tie with a sign test or bootstrap
  interval over scenarios.
- Treat a difference under about 2 percentage points of win rate as a tie
  unless the sample is large.
