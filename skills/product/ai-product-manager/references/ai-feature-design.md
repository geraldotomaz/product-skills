# AI Feature Design and Architecture

Read this when deciding **how** an AI feature should work. The examples use the fictional Acme Learning.

## Why plain chat often falls short

| Problem | Why it matters |
|---|---|
| No clear beginning or end | Users don't know what to ask, when they're done, or when to start over |
| Translation work | Users have to describe in words what they could do directly by manipulating objects |
| Poor context retention | Every new chat starts from zero |
| Isolation | Chat sits apart from the user's real workflow |

Chat works for exploration, open-ended Q&A, brainstorming and getting started. It fails for structured workflows, repetitive tasks, visual manipulation and work that needs persistent context.

**Hybrid pattern:** some jobs are conversational by nature, such as tutoring and coaching. For those, use chat as the container and render interactive components inside it (quizzes, flashcards, schedulers, tables). Text alone would fail.

## The translation-work spectrum

```
SOFTWARE-SHAPED ────────────────────────────────────────────  INTENT-SHAPED
buttons, forms     dashboards, timelines     natural language,     voice, gesture,
dropdowns          canvases                  context-aware UI      ambient
```

Traditional software makes users translate what they want into clicks. AI lets the interface move to the right. Examples: editing video by editing text, search by asking follow-up questions, learning by conversation and practice instead of watching and ticking a checkbox.

## Finding AI opportunities: three areas of friction

1. **Physical load:** clicks and inputs per task, wait times, repetitive actions, re-entering the same data.
   - Example: a creator writes a coaching prompt from scratch. Instead, generate a first draft from the creator's own material.
2. **Cognitive burden:** switching context, holding things in memory, making decisions with too little information, steep learning curves.
   - Example: a learner asks "what should I study today?". Suggest an answer based on their progress and weak areas.
3. **User workarounds:** spreadsheets, side channels (messaging apps), defaults users always change, repeated support questions, self-made documentation.
   - Example: creators track student progress in a spreadsheet. That is a signal for a native progress view.

**Prioritize by:** frequency × severity × strategic alignment × technical feasibility.

## Five principles

1. **Start from the user's natural workflow, not from what the AI can do.** How do users describe the task? What would they do if they had an expert human assistant?
2. **Balance structure and flexibility.** Experts get flexibility. Occasional users get structure. Complex tasks get structured flows with AI at key decision points. Creative tasks get suggestions, not rigid paths.
3. **Build feedback loops on quality.** Make quality visible (sources, confidence, alternatives). Collect explicit feedback (ratings) and implicit feedback (edits, abandonment). Close the loop by showing users that their feedback changed something.
4. **Plan for failure and recovery.** Detect likely failures, offer fallbacks that keep the user's progress, make it easy to edit or reject the output, and set expectations. Example: when the AI doesn't know something, it says so and points to the creator's relevant material instead of guessing.
5. **Choose cost, quality and speed per feature.** Real-time features → speed. Content generation → quality. High-volume operations → cost.

## The building-block approach

Anti-pattern: `input → [giant black box] → output`. It is hard to debug, hard to improve and feels bolted on.

Pattern:

```
input → [understand intent] → [retrieve context] → [generate] → [render UI] → [track outcome] → output
```

Each block can be improved, swapped or tested on its own, and failures stay contained.

### The three elements of an AI feature
1. **AI capabilities:** models and algorithms. Everyone has access to these.
2. **Your data:** proprietary context. This is your moat.
3. **Your functionality:** existing product features. This is your UX.

### The four interactions between them

| Interaction | Direction | Example |
|---|---|---|
| Context | data → AI | Retrieved course transcripts ground the answer |
| Output | AI → data | Learning events from a session update progress |
| Orchestration | product → AI | Product logic decides when to call a tool or force a search |
| Tool use | AI → product | The model calls "render quiz" or "fetch course outline" |

### Example pipeline (Acme Learning)

```
Learner asks a question
 → intent classification (greeting / question / continuation / command)
 → retrieval over the creator's material
 → generation grounded in the creator's method and the retrieved context
 → tool selection (interactive component? search? voice?)
 → render component or synthesize speech
 → record learning event → update progress → surface insight to creator
```

### Capability catalog (assemble before you build)
- **Text:** prompted generation, retrieval-augmented answers, summarization, classification, sentiment, translation
- **Voice:** speech-to-text, text-to-speech, voice cloning (with consent)
- **Visual and interactive:** components rendered from structured model output, image generation, PDF generation
- **Data:** embeddings, vector search, pattern recognition, recommendations

### Good combinations
- Solve a clear user need with measurable impact.
- Use your unique data and functionality, so the result is more than what a general assistant offers alone.
- Keep quality consistent, and balance cost against speed for the use case.

Example: a quiz built from the creator's own lesson combines retrieval, generation, an interactive component and event tracking. No single block can do that.

## Design checklist

**Interface**
- [ ] Chat, structured UI or hybrid has been chosen on purpose.
- [ ] If chat: the interactive components that improve on plain text are identified.
- [ ] The design reduces translation work (users state intent; the product does the clicking).

**Opportunity**
- [ ] The physical load being reduced is named.
- [ ] The cognitive burden being reduced is named.
- [ ] Real user workarounds confirm the need.

**Principles**
- [ ] The design starts from the user's workflow.
- [ ] The balance of structure and flexibility fits the user type.
- [ ] Explicit and implicit feedback loops exist.
- [ ] Every failure mode has a recovery path.
- [ ] The cost, quality and speed trade-off is written down.

**Architecture**
- [ ] The feature is composed of identifiable blocks.
- [ ] Each block can be replaced on its own.
- [ ] Existing capabilities are reused.
- [ ] The design uses proprietary data and functionality, so a general-purpose chatbot can't copy it.
- [ ] Integration points feel native.
