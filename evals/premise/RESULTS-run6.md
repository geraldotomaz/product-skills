# Method tests, batch 2 (2026-12-02)

Methods added in commit ae2af5f: experiment readout in `product-analytics` (sample ratio mismatch first, interval, optional Bayesian read, Bonferroni) and return probability by time dormant in `retention` (resurrection). Y cases = automatic invocation, Z cases = explicit invocation (content). Sonnet, 4 cases × 3 runs × 2 arms, $3.30. Prompts `prompts-v5.md`, rubric `RUBRIC-v5.md`.

| Case | Skill invoked | With plugin | Without |
|---|---|---|---|
| Y1 / Z1 A/B readout | Y1 0/3, Z1 3/3 | 6/6 flagged the uneven split (p ≈ 0.003) and recommended not shipping; Z1 runs called it "not readable" and one gave the chi-square | 6/6 flagged the uneven split and recommended not shipping (the regex grader missed answers that said "split looks broken") |
| Y2 / Z2 Win-back | Y2 2/3, Z2 3/3 | 6/6 measured natural return by time dormant from data and targeted the window where return is still possible (about 30–59 days), skipping 60+ days and never-activated users; holdout recommended | 5/6 measured natural return by time dormant. Targeting varied: 2 runs targeted users dormant 60+ days despite their own evidence that almost none return; 2 runs targeted churned paying customers instead of learners |

## Reading

- **Experiment readout: no measurable content effect.** The model already checks the split, reports intervals and declines to ship. The reference stays (it documents the convention) but this is not where skills add value.
- **Win-back: the skill changed the decision, not the calculation.** Both arms measured return curves; with the skill, every run drew the same conclusion from the curve (target the window before return falls off, exclude never-activated, hold out a control). Without it, half the runs targeted the wrong pool.
- **Triggering:** an A/B result question did not fire `product-analytics` (0/3). The win-back question fired `retention` (2/3).
