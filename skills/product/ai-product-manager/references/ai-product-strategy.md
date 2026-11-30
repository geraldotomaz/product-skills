# AI Product Strategy: Which AI Features to Build

Read this when deciding whether an AI feature deserves to exist. Examples use **Acme Learning**, a fictional SaaS where course creators offer an AI practice coach to their students.

## The four traps

### 1. AI as decoration
This means adding AI because you can, not because users need it. Users care about solving problems faster, better or cheaper, not about AI. Every new feature still has to clear the same adoption barriers: users must discover it, understand it, remember it, get enough value from it, and fit it into their workflow.

- **Pattern to avoid:** AI output tucked behind a "show more" that repeats what the page already says.
- **Pattern to follow:** products that rebuild the whole task around AI. For example, answer-first search with inline citations and natural follow-up questions.
- **How to avoid it:** start from clear pain points, repetitive or mentally taxing tasks, and workarounds users have built. Reimagine the flow by removing whole steps. Don't decorate it.
- **Check:** "Does this change the experience, or is it decoration on what we already do?"

### 2. Shipping the demo, skipping the last mile
A first version that looks impressive arrives fast, and that creates false confidence. The last mile (reliability, edge cases, control over output) is what turns a demo into something people rely on every day, and it often takes longer than everything before it.

- **Typical failure:** a generator whose output needs so much editing that users would rather start from scratch.
- **Why it happens:** teams confuse technical capability with product success, try to replace users instead of amplifying them, and underestimate edge cases.
- **Check:** "Would a real user use this output as-is every day, or keep fixing it?"

### 3. Mistaking hard problems for valuable ones
Today's models are already strong enough for many valuable problems. Innovation usually comes from applying existing capabilities in a new way (for example, editing video by editing its transcript), not from research.

- Don't confuse technical sophistication with value to the customer.
- Avoid the arms-race mindset: you are not competing with model labs.
- **Check:** "Can existing LLM capabilities, applied creatively, solve this?" They usually can.

### 4. Rebuilding the AI wheel
Building custom infrastructure "for strategic independence" pulls resources away from customer problems. Use platforms by default. Invest in custom models only for the narrow task where platform quality falls short and the difference matters. For example, fine-tune one specialized step and keep the general model for everything else.

- **Your moat** is user experience, workflow integration, proprietary data and domain tuning. Raw model performance is not a moat.
- **Check:** "Where does custom AI actually differentiate us, and where is a hosted model good enough?"

## Rule-based vs pattern-based problems

| Question | Rule-based | Pattern-based |
|---|---|---|
| Do humans solve it by intuition or pattern recognition? | No, there are clear steps | Yes, "I know it when I see it" |
| Can you write explicit rules? | Yes, completely | No, too many "it depends" |
| Is it easier to gather examples than to write rules? | No | Yes |
| Do the patterns change over time? | Rarely | Often |
| Is perfect accuracy required? | Usually | "Good enough" is often fine |
| How many edge cases are there? | Few | Many, and they keep changing |

- **Rule-based:** inputs + rules → output. Deterministic, quality is pass/fail, low marginal cost.
- **Pattern-based:** inputs + outputs → learned rules. Probabilistic, quality is a spectrum, higher marginal cost, risk of hallucination.

**Rule:** write rules where you can; use models only where you must.

Acme Learning examples:

| Feature | Type | Why |
|---|---|---|
| Purchase webhook → create account → grant course access | Rule-based | Fixed rules |
| Progress score from weighted events | Rule-based | Defined weights and thresholds |
| Choosing a quiz, flashcard or coaching card for this moment | Pattern-based | Depends on context |
| Adaptive difficulty | Pattern-based | Learned from learner behavior |
| Churn prediction | Pattern-based | Patterns in engagement data |
| Payment calculation | Rule-based | Must be exact |

## The three-lens scorecard

A feature that scores well on one lens and fails another will fail overall.

### 1. User value
- **Target user and job:** which task are they struggling with, and why is the current solution inadequate?
- **Capability stack:** which models or APIs, and does it need to run in real time or can it be asynchronous?
- **Quality threshold:** which accuracy level creates value? For example, quiz generation can tolerate variance, but progress tracking cannot.
- **AI quality metrics:** accuracy and relevance, consistency across inputs, user control (can users correct the output?), and the share of outputs that meet the threshold.

### 2. User alignment (trust, safety, privacy)
- **Guardrails:** which behaviors are acceptable? For example: the AI must never contradict the creator's method or invent advice outside the creator's material.
- **Bias:** test across segments, languages and dialects, and age groups.
- **Privacy:** which data is needed, how it is protected, and what control users have over it. Learner data is visible only to that learner's creator and never shared across tenants. Voice or likeness cloning needs explicit consent. Comply with the applicable law (GDPR, LGPD, CCPA).
- **Human review:** creators can review AI-generated material before learners see it.

### 3. Business value
- **Marginal cost:** the cost per use (tokens, transcription minutes, embeddings) and how it scales.
- **Monetization:** how the feature pays for itself, through retention, expansion or a price premium.
- **Cost, capability, speed:** pick two.

| Optimize for | You give up | Good for |
|---|---|---|
| Capability + speed | Cost | Real-time chat, voice |
| Capability + cost | Speed | Async generation, batch analytics |
| Speed + cost | Capability | Intent classification, routing |

Example model-selection table (fictional):

| Feature | Priority | Model choice |
|---|---|---|
| Live tutoring chat | Capability + speed | Mid-tier fast model |
| Course outline generation | Capability + cost | Top-tier model, async |
| Intent detection | Speed + cost | Small model or classifier |
| Embeddings | Speed + cost | Lightweight embedding model |
