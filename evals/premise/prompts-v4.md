# Method tests, batch 1 with explicit invocation

Same data, preamble and questions as W2 and W3 in `prompts-v3.md`, plus one sentence that names the skill. Both arms get the same text: in the arm without the plugin the named skill does not exist, so the sentence only asks for careful analysis. This measures the skill's content, not whether the model chooses to invoke it.

## X2 — Active learner projection (explicit)
If a skill named `growth-model` is available, use it. Otherwise follow good analysis practice. Project weekly active learners for the next 8 weeks.

## X3 — Engagement (explicit)
If a skill named `retention` is available, use it. Otherwise follow good analysis practice. How engaged are our learners?
