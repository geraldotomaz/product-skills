# Diagnostic onboarding

The entry quiz is **entry-state assessment**: Gagne's step zero (find where
the learner starts) applied before the first path is assigned. Learner
profiles ("dimensions") are what the quiz discriminates between; each path
declares which dimensions it serves; a scoring step assigns the best match.

## Principles (non-negotiable in production prompts)

1. **Diagnostic, not a knowledge test.** Ask "where are you?" / "what's your
   situation?", never "what do you know?". A knowledge question here gates
   instead of welcoming.
2. **Every question differentiates.** If any learner could pick any option,
   the question is friction without signal. Each option pulls toward a
   different dimension.
3. **Full coverage.** Every dimension is reachable by at least one option, and
   every path through its dimensions. An unreachable dimension silently kills
   its paths; check coverage in code and surface warnings to the admin.
4. **Short, but sized by the dimensions.** 3-4 options per question. Question
   count is computed by the service and passed as an explicit target: each
   dimension must be reachable through >= 2 options in *different* questions,
   so one accidental answer never decides the profile. Roughly 2-3 dimensions
   -> 2-3 questions; 4-5 -> 4-5. Cap at 5 (it's a welcome, not a form); with
   more than ~6 dimensions, merge dimensions rather than add questions.
5. **Graduated weights, not one-hot.** A real answer is evidence for more than
   one profile. Each option gives a primary dimension weight of 1.0 and, when
   genuinely signalled, secondary weights of 0.3-0.5. All one-hot output
   degrades scoring to vote counting (ties and a systematic winner). Secondary
   weights are for real signal only, not scattered noise.
6. **Expert's voice everywhere.** Greeting and questions sound like the
   expert: inject the voice profile, the methodology and the same language
   directive used for path generation.

## Dimension importance (1-5), set at generation time

Each dimension carries a weight meaning "how determinant is this profile for
assignment". Decide it in the skeleton phase from evidence: a dimension backed
by many videos and central to the method scores 4-5; a niche or cross-cutting
one 1-2. Flat weights amplify assignment ties; treat flatness as a signal to
revisit the dimension design.

## LLM-as-judge review rubric

A separate review call grades the generated questions on exactly:

| Criterion | Pass when |
|---|---|
| DIAGNOSTIC | Asks about situation, not knowledge (principle 1) |
| DIFFERENTIATING | Options pull toward different dimensions (2) |
| CLEAR | Simple, unambiguous language |
| COVERAGE | Every dimension and path reachable (3) |
| DISCRIMINATING POWER | Enough questions for the dimension count; graduated weights where answers carry multi-profile signal (4-5) |

Output per criterion: pass/fail, reason, suggested fix. The review is an
optional layer: a failed review flags for a human and never blocks a valid
generation.

## Fictional example

A speaking-skills expert with three dimensions: *stage fright*, *structure*,
*advanced persuasion*.

Q1. "When you have to present, what happens first?"
- "My mind goes blank" -> stage fright 1.0
- "I know what to say but ramble" -> structure 1.0, stage fright 0.3
- "It goes fine, but I don't convince people" -> persuasion 1.0
- "I avoid presenting whenever I can" -> stage fright 1.0

Q2. "Which would change the most for you in 30 days?" ... (each dimension
appears again in a different question, satisfying principle 4).
