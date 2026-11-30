# Generation architecture

How to split AI generation of learning paths into calls, allocate videos, and
insert one new lesson into a path that already has learner progress.

---

## 1. Two-phase generation

**Phase 1: skeleton** (one short call). Decides the GLOBAL pedagogical
structure: learner profiles (dimensions), path themes, sections, the step
outline (title, section, step type, estimated minutes), the video assigned to
each step, and a one-line brief per step for phase 2. Kolb between steps,
video allocation and distribution guardrails live here. Small output, so it's
fast and can't be truncated.

**Phase 2: content** (one call per path, in parallel). Fills each step with
5-8 content objects following Gagne. Receives the path's skeleton and only the
videos assigned to it (with transcript excerpts). It MUST NOT change the
structure: titles, sections, order and video URLs are fixed.

Keep a single-call version only as a baseline for your eval corpus.

**Mapping changes:** path-level (themes, allocation, sequencing, dimensions) ->
skeleton prompt; step-level (event sequence, object mix, voice in quizzes and
practices) -> content prompt.

**Path ordering.** The skeleton's path order IS the learner's home order (an
admin may reorder later). First path = entry point; intermediate next;
specialized last.

---

## 2. Video allocation

### Coverage contract (invariant)

Every video in the inventory appears in at least one path. The inventory gives
numbered references (V1, V2, ...) with module/title, URL, duration if known and
a ~300-character transcript excerpt. If a video fits no proposed theme, adjust
the themes; never discard a video. Back this with a reconciliation check in
code: orphaned videos trigger a fallback placement call.

### Video-first design

Derive paths from the videos. The failure it prevents: a step titled after an
invented theme, anchored by a video about something else.

1. Read every video's title and excerpt; group them into coherent themes; the
   groups become paths and sections.
2. Each video anchors ONE lesson step whose title derives from that video's
   actual subject.
3. Path names describe what their videos actually teach.

Every lesson step has a video when an inventory exists. Steps without video are
limited to the challenge step plus at most one synthesis/review step per path;
log a warning when the skeleton exceeds that budget.

### Video as anchor, not container

- Max 1 video per step. Before it: hook or prior-knowledge activation. After
  it: guidance, practice, assessment, transfer.
- Over ~12 minutes: use a chaptered interactive video, or split into two
  steps. With no duration metadata, assume long.

### Reuse across paths

Allowed only with pedagogical differentiation (basic path: video + recall
quiz; advanced path: same video + reflective practice + complex challenge).
Reusing a video with identical surrounding objects is flat repetition.

### Distribution guardrails

- Suggested path count when the caller doesn't specify:
  `max(3, min(10, ceil(video_count / 7)))`, targeting ~7 videos per path.
- If one path absorbs >70% of the videos while others get 1-2, subdivide the
  overloaded one into levels (basic / intermediate / advanced) rather than
  inventing filler paths.
- Asymmetry is fine when themes genuinely differ in depth.

### Compact example (fictional)

Inventory: 8 videos on public speaking: body language (V1, V2), vocal variety
(V3-V5), storytelling (V6, V7), crisis communication (V8).

Good: Path 1 "Presence and Voice": V1-V5. Path 2 "Story": V6-V8, reusing V3 in
a storytelling context.
Caught by reconciliation: Path 1 has V1-V7, Path 2 only V6, V8 missing -> V8 is
flagged as orphan and placed by a fallback call.

---

## 3. Incremental insertion (one new lesson into a live path)

A different problem from full generation: the expert adds ONE new video
(often a recurring live-session recording) to a path that already has learner
progress. Other steps' content, titles, order and IDs must not change
(progress is keyed to step IDs).

Use cases:
1. **New lesson** on an uncovered topic: needs a placement decision.
2. **Re-recording** replacing an existing lesson: keep the step ID so progress
   survives; rewrite title and content from the new video.
3. **Chronological append** (a weekly series): the path is a log; the new
   recording goes last. Mark such paths with an append mode so code forces the
   placement deterministically.

### Why two calls

Placement is a cheap structural decision over titles; writing the step is
expensive. Separating them lets a wrong placement be caught or overridden
*before* content is written. Cheaper to redo WHERE than WHAT.

- **Placement call** returns: path ID, section, after-step ID, replaces-step
  ID, new-path proposal, confidence, rationale. Input: path skeletons only.
- **Content call** writes the step's title, icon, minutes and objects, informed
  by its resolved neighbours.

### Neighbour context: titles are too little, full content too much

Experts title lessons generically ("Session 12", "Practice", "Lesson 3").
Full neighbour content reintroduces token bloat. Middle ground: a **one-line
theme per step derived from its existing content**: prefer the object whose
role is "objective" (already a one-sentence "after this you'll..."), fall back
to the first text/tip, truncated to ~150 characters. Pure string extraction, no
LLM call.

Bridging rules for the content call: a mid-path insertion references its
previous step by name in the prior-knowledge object and must not close with
path-ending language when a next step exists; an end-of-path append closes
normally.

### Replace vs add: asymmetric by design

A silent duplicate is recoverable (an admin merges later); a wrong replace
silently destroys a step learners completed. Default: when in doubt, add.
Operationalize it as checkable signals that must ALL hold before a replace:

1. Same path and same section as the resolved placement.
2. The candidate step's title names the same *specific* subject, not just the
   broad theme.
3. The new video's transcript itself signals a re-recording or update.

Any signal missing, or genuine uncertainty -> no replace. A replace also
requires confidence >= 0.7: a destructive action with low confidence is a
contradiction, not a medium score.

### Three outcomes: fit / new path / escalate

- **A. Fits** (common): path ID set, no new-path proposal.
- **B. Opens a new path**: no path ID, with a proposal (name, description,
  icon, first section). E.g. all paths are about sales, and the new video is
  wholly about bookkeeping.
- **C. Escalate**: no path ID, no proposal. A human decides. Narrow and
  degenerate, not the default for "no perfect fit".

Insertion never retunes an EXISTING path's theme to absorb a mismatched video;
a forced mismatch is worse than B or C.

### When a video earns its own path (B), and why it's rare

All three signals required:
1. **No defensible fit**: a learner would ask "why is this here?"
2. **Substantial**: the subject is the video's main content, not an aside.
3. **Nameable competency**: the model can name, in the expert's vocabulary,
   the one real-world ability the path builds. If only a bucket word comes to
   mind ("Misc", "Extras"), B is wrong.

Ask for no minimum lesson count: the model can't see future uploads (it would
confabulate), and a path starting with one lesson and growing is the intended
shape for recurring experts. Use the qualitative test instead: does this read
as a discipline the expert could keep teaching, or a one-off remark?

**Anti-fragmentation is load-bearing.** Under-constrained, the model proposes
a path whenever nothing is a perfect match and the learner's home becomes a
list of one-lesson paths. State the bias three times (the criterion, a
dedicated paragraph, the closing rules: "when torn, choose A").

### Naming rules for learner-facing titles

A new path's name becomes a permanent card on the learner's home:

- At most 5 words; no colon, dash or numbering ("Path 3", "Part 1:").
- No generic opener ("Module on...", "Intro to...", "Fundamentals of...").
- Name the result for the learner, in the expert's voice ("Speak without
  freezing", not "Communication and oratory module").
- Match the register of sibling path names; pass the voice profile and the
  language directive to the placement call too.
- Check the name isn't a rephrasing of an existing path: a near-duplicate means
  outcome A was missed. Code should also catch case/space-insensitive
  collisions, coerce to the existing path and log a warning; empty names
  escalate.

Keep the naming rule as one shared constant used by every generator and by an
eval checker; change all three together.

### Escalation never force-fits

Outcome C, and any accepted placement below a confidence floor, go to an admin
review queue, never "closest path anyway" or "create a path rather than ask".
Also assert in code that the step's video URL equals the input URL (the model
must never invent or drop it).
