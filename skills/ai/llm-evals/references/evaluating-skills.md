# Evaluating an agent skill

A skill (a `SKILL.md` folder that an agent loads when a request matches it) is
a prompt that changes the model's behaviour. Like any prompt change, it needs
an eval before it ships: a skill can fail to load, load for the wrong request,
or load and make answers worse. Skills an agent writes for itself without a
check often do not help and can hurt, so the eval is the gate, not a
formality.

A skill has two things to evaluate, and they fail independently:

| Eval | Question | Fails when |
|---|---|---|
| **Input (triggering)** | Does the right request load the right skill, and only that one? | The description is vague, overlaps a neighbour, or uses words users never type |
| **Output (answer)** | Once loaded, does the answer follow the method and get it right? | The body is long, ambiguous, buried in references, or fights the model's defaults |

Run the input eval first: an output eval on a skill that never loads measures
nothing.

## 1. Input eval: does it fire?

Write two prompt lists, in the words a user would actually type:

- **Should fire** (10 or more): plain requests that need the skill's method.
  Never name the skill, never use a slash command, never quote the
  description. "How engaged are our learners?" not "Run the retention skill".
- **Should not fire** (10 or more): near misses. Requests in a neighbouring
  skill's territory, requests that share a keyword but not the job, and
  general questions the model answers well alone.

Run each prompt in a fresh session with the skill installed and read the
transcript for which skill loaded (a skill tool call or its file being read).

Report:
- **Recall:** share of should-fire prompts that loaded the skill.
- **False fires:** share of should-not-fire prompts that loaded it.
- **Right neighbour:** when several skills are installed, share that loaded
  the intended one rather than a sibling.

Fixes, in order: put the user's own phrases in the description's "Use when";
split triggers a neighbour also claims; add a short always-on routing block
(a session-start hook or project instructions) when descriptions alone are
not enough. Re-run the same lists after each change.

## 2. Output eval: is it better than no skill?

The question is never "is the answer good?" but "is it better than the same
model without the skill?". Design for that comparison.

**Tasks.** Three to five **method tasks** where the skill's method matters
(the answer changes if you skip it), plus one or two **control tasks** that
need no special method. Controls tell you whether the skill gets in the way:
the right result on a control is a tie.

**Data and key.** Give every task the same fictional dataset and write the
answer key by computing it, not by asking a model. Have someone other than the
skill's author check the key: a wrong key makes a good skill look bad.

**Checks.** The same four binary checks for every answer keep grading
comparable across tasks:

| Check | Passes when |
|---|---|
| **Number** | The headline figure is inside a stated tolerance of the key |
| **Method** | The step the skill teaches was applied (e.g. the right window, the excluded cases) |
| **Scope** | The answer is about the population or decision asked, not a nearby one |
| **Definitions** | The answer states what it counted and over which window |

**Arms.** Run each task with and without the skill, the skill the only
difference, five times per arm at normal temperature. Same model, same
prompt, same data, fresh sessions.

**Grading.** Grade blind: strip anything that reveals the arm (skill names,
file paths, routing text), shuffle, and give the answers to a grader that did
not write them. A regex first pass is fine; read every failing check by hand
and loosen any check that rejected a right answer written another way.
Calibrate the grader against a human on a sample (see `rubrics-and-judges.md`).

**Cost and speed.** Record per answer and per arm, in absolute values: output
tokens (including hidden reasoning), cache reads and writes, wall time and
cost. A skill adds input tokens on every turn it stays loaded; it can still
save money when it cuts the model's trial and error.

## 3. Report and decide

Report quality per arm with a 95% interval (Wilson for shares), each method
task as its own row, controls on their own row, then the triggering numbers
and the absolute cost. Do not collapse method and control tasks into one
average: it hides both the gain and the overhead.

| Decision | When |
|---|---|
| **Ship** | Recall high and false fires low; method tasks better beyond the interval; controls not worse |
| **Iterate** | Gain inside the noise; controls slower or costlier; a neighbour steals triggers |
| **Block** | Controls worse; the skill lowers quality on any method task; it fires on unrelated requests |

## 4. Traps that inflate the result

- **The author wrote tasks, data, key and checks.** The checks then partly
  measure fit to the skill's own conventions. Say so in the report, and give
  the without arm credit when it passes a check in its own words.
- **Prompts that hint the method.** "Use 28-day windows to..." tests reading,
  not the skill. Ask as a busy colleague would.
- **One run per arm.** Answers vary run to run; one sample can flip the sign.
- **Everything at 100%.** Check that the controls and the without arm can
  pass; a test nobody can fail, or everyone passes, decides nothing.
- **Relative cost only.** "120% of baseline" hides that both arms cost cents.
  Show both absolute values.

## 5. From draft to shipped skill

A route for a product manager writing a new skill:

1. **Watch it fail first.** Ask the model five realistic questions without the
   skill and write down every mistake in plain words. Those mistakes are what
   the skill must fix; if there are none, the skill is not needed.
2. **Draft the skill** around those mistakes: the rule, the default, the
   answer format. Keep it short; long detail goes to references.
3. **Write the input lists** (should fire, should not fire) and the output
   tasks with a key and one control.
4. **Smoke test:** one run per arm on one task, to prove the plumbing.
5. **Estimate the cost** of the full run (tasks x runs x arms) and get a human
   OK before spending it.
6. **Run, grade blind, report** with the decision table above.
7. **Human checkpoint:** a person accepts the result, or sends the skill back
   to step 2 with the failures that remain.

## Worked example (fictional)

Acme Learning tested a retention and growth-metrics skill set on four method
tasks (engagement tiers, paying customers, win-back, activation threshold) and
two controls (day-30 retention, an A/B readout), five runs per arm, blind-graded:

| | With skills | Without |
|---|---|---|
| Input: right skill loaded, no skill named | 20/20 | n/a |
| Output: method tasks, checks passed | 100% (95-100) | 56% (45-67) |
| Output: controls, checks passed | 100% | 100% |
| Output tokens per answer, method tasks | 3,180 | 5,070 |
| Cost per answer, method tasks | $0.131 | $0.137 |
| Cost per answer, controls | $0.109 | $0.088 |

Decision: **iterate**. The method gain is far outside the interval and the
controls tie on quality, but the controls cost more with the skills loaded, so
the next change targets that overhead before calling it done.
