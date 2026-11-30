---
name: legal-terms
description: "Audits, updates or drafts from scratch a product's Terms of Use (and flags what the Privacy Policy must match), grounded in evidence from the codebase about what the product actually does today and in current regulation (LGPD, Marco Civil, CDC, ECA Digital, GDPR, EU AI Act). Produces a gap analysis with prioritized findings, evidence per finding, questions for the founders, proposed contractual language and a counsel-review checklist. Use when someone asks to review or update the terms of use / terms of service / ToS, check whether the terms still match the product, draft terms for a new AI product, write a creator or B2B clause, an acceptable-use policy or a DPA reference, or prepare a legal review package. Do not use for privacy-policy-only edits with no contractual impact, code security reviews, or general legal questions unrelated to the product's contracts."
version: 1.0.0
license: MIT
argument-hint: "[audit|draft|apply] [path to current terms] [optional focus area]"
---

# Legal Terms Auditor (evidence from code)

## Purpose

Review, update or create the Terms of Use for a software product (especially AI-powered,
B2B2C platforms where businesses deliver experiences to their own end users), so that the
contract describes what the product really does, allocates risk sensibly, and preserves
mandatory user rights.

This skill does **not** replace legal counsel. Its role is to:

- find legal and contractual gaps;
- find product changes that require contractual updates, with evidence from the code;
- check the current state of applicable regulation;
- propose contractual language;
- flag provisions that require attorney review;
- produce a clean draft suitable for legal review.

**Before anything else**, build (or read, if it already exists) the project's ground-truth
map: where the Terms, the Privacy Policy and the pricing page live, and where each
contractual fact is verified in the code. Use `references/ground-truth-template.md` as the
template and save the filled version in the project (e.g. `docs/legal/ground-truth.md`).
Then read the most recent previous audit, if any: it records founder decisions that the next
version must keep unless they are changed explicitly.

**Language:** write the audit and contract text in the language that legally prevails for
the product (ask if unclear). For Brazilian products this is usually pt-BR; Brazilian legal
terms (LGPD, CDC, Marco Civil, ANPD) are kept in Portuguese even in an English audit.

---

## Product context to establish

The product may include any of the following. Treat this as a checklist of what *may*
exist — confirm each item in the code before the contract mentions it:

- AI assistants and AI agents; conversational interfaces;
- text, audio, file and document interactions; voice synthesis or voice cloning;
- messaging-channel integrations (e.g. WhatsApp Business);
- retrieval-augmented generation (RAG) over customer-provided knowledge bases;
- courses, communities, challenges, learning journeys, adaptive learning;
- automated recommendations, scores, assessments;
- human handoff or human review of conversations;
- user-generated and business-generated content; imported customer lists;
- subscriptions, setup fees, usage fees, revenue share, transaction fees;
- payment processors, infrastructure and AI model providers, third-party APIs;
- native apps distributed through app stores;
- international users.

Determine the parties. Typical B2B2C platforms serve:

1. **Business customers** (creators, educators, companies) who use the platform to deliver
   experiences to their own customers.
2. **End users** (students, buyers, members) who interact with those experiences.

Always decide whether one Terms of Use can cover both groups, or whether the product needs
separate B2B Terms / MSA, End User Terms, Privacy Policy, Data Processing Agreement (DPA),
and AI-specific notices.

---

## Operating modes

### Mode A — Audit existing Terms

1. Read the entire current document.
2. Extract its structure, version and date, and the date of the last commit that touched it.
3. List what shipped since that date (see the `git log` recipe in the ground-truth template)
   and verify each contractual fact in the code.
4. Identify obsolete, missing, ambiguous and commercially risky provisions, inconsistent
   terminology, and provisions that contradict actual product behavior.
5. Produce a gap analysis **before** rewriting anything. Do not rewrite unless instructed.

Classify findings as CRITICAL, HIGH, MEDIUM, LOW. For every CRITICAL or HIGH finding state:
what the current text says; why it may be insufficient; what changed in the product or the
regulatory environment; what protection is missing; recommended action; and **evidence**
(the file, doc or commit that shows the actual behavior).

Save the audit in the project (e.g. `docs/legal/terms-audit-<YYYY-MM>.md`).

### Mode B — Create Terms from scratch

Establish, in order: product model; user categories; jurisdictions; payment and
cancellation mechanics; content ownership; relationship between platform, business
customers and end users; how AI is used; how personal data flows; applicable regulation.
Then draft.

When information is unavailable, do not invent it: write `[TO CONFIRM]`, state the
assumption, and explain why the point matters.

### Mode C — Apply to the product

Only after the founders answer the open questions (ideally after counsel review):

1. Work on a dedicated branch (or isolated worktree) of the repo that serves the Terms page.
2. Keep the existing page structure; bump the version constant; leave the effective date as
   a placeholder until the notice period required by the version in force is scheduled.
3. Run the repo's formatter, linter and type checker on the changed file.
4. Commit locally. **Do not push, open a PR or publish without explicit human approval.**
5. Record the decisions applied in the audit file (section "Decisions").

---

## Review areas

Read `references/regulatory-checklist.md` before recommending any substantive provision.
It lists the Brazilian and international frameworks to check, the AI-specific review
points, and recurring pitfalls. Always verify whether regulation changed after your
knowledge cutoff (web search if available) and cite the source (statute number, court case,
date). Never state the product is compliant with a regulation unless evidence supports it.

Cover each area below; details are in the checklist reference.

1. **AI-specific review** — output accuracy and hallucination, AI identity disclosure,
   voice/likeness authorization, knowledge-base licensing, training on customer data (by the
   platform and by third-party providers), personalization and automated decisions
   (LGPD art. 20, GDPR art. 22), agentic actions that require confirmation, human handoff.
2. **Data protection** — map the data flow (business customer → platform → end user →
   third-party providers) and decide controller / processor (operador) / independent
   controller **per processing activity**; do not assume one role for everything. Flag
   sensitive data (voice as biometric, health or financial topics discussed with an AI).
3. **Business-customer responsibilities** — rights to uploaded content, lawful basis for
   imported personal data, their own privacy notices, marketing-communication rules,
   prohibited uses, responsible configuration of AI experiences. Allocate responsibility
   between platform and business customer (with right of recourse), never as an exclusion
   against consumers.
4. **End-user relationship** — who the user contracts with, who sold the underlying product,
   who handles refunds and support, who owns content, and how and when the end user accepts
   the Terms (some end users never pass through a sign-up screen).
5. **Payments** — subscriptions, fees, revenue share, taxes, currency, trials, renewal,
   cancellation, failed payments, refunds, chargebacks, plan changes. Verify the real money
   flow in the code before writing about payouts, balances or refunds. Never waive mandatory
   consumer protections.
6. **Intellectual property** — platform IP, business-customer content, end-user content,
   AI-generated content, feedback. License each separately; avoid unnecessarily broad
   perpetual licenses.
7. **Acceptable use** — unlawful activity, infringement, harassment, fraud, malware,
   scraping, reverse engineering, abusive automation, limit circumvention, impersonation
   (including synthetic voice of third parties), unauthorized personal-data processing,
   system-prompt extraction, harmful misuse of AI.
8. **Suspension and termination** — causes, consequences, payment obligations, data access
   and export, what happens to provider-side subscriptions on account deletion, survival.
   Avoid overly discretionary language in consumer relationships.
9. **Liability** — availability, third-party integrations, business-customer content, AI
   responses, data loss, indirect damages, caps, force majeure. Flag clauses limited by
   consumer law; scope caps to the B2B relationship.
10. **Third-party services** — messaging, payments, cloud, AI models, STT/TTS, hosting,
    content APIs whose own developer policies require specific clauses or links. List a
    vendor only when confirmed in the code.
11. **Changes to the Terms** — notice, effective date, effect on existing subscriptions,
    whether continued use is acceptance. Material changes: explicit notice and
    re-acceptance. Respect the notice period promised by the version in force.
12. **Governing law and disputes** — contracting entity, incorporation, user jurisdiction,
    B2B vs B2C. Do not impose a forum that conflicts with mandatory consumer rights; flag
    arbitration for attorney review.

---

## Output

Use the templates in `references/output-templates.md`:

- **Audit**: executive summary; product/terms mismatch (with evidence); risk table; missing
  clauses; clauses to rewrite; questions for founders (each with a recommendation); legal
  review items; recommendation (minor update / major rewrite / replace / split into multiple
  agreements) plus blockers outside the Terms.
- **New Terms**: the 23-section skeleton, adjusted to the business model.

## Drafting style

Legally precise, readable, modern, direct, written for a non-lawyer, free of unnecessary
legalese. Short sections with descriptive headings. Every provision must correspond to an
actual product risk, product behavior or legal requirement — never copy a clause only
because another company has it.

## Critical rule

Never optimize exclusively for protecting the company. The Terms must accurately describe
how the product works and preserve mandatory user rights. If a clause is commercially
desirable but legally questionable, flag it instead of presenting it as enforceable. If a
founder decision cannot be implemented truthfully (the product does not behave that way),
say so, write the text to match the real behavior, and list the product change needed to
fulfill the decision.

## Final validation

Before completing any Terms document, check that it: describes the actual product;
distinguishes business customer and end user; addresses AI, uploaded content, personal data
and third-party AI providers; covers payments, cancellation, IP and termination; does not
conflict with the Privacy Policy, the product UI, checkout or pricing page; and has no
unresolved `[TO CONFIRM]` items left unflagged.

Finish with a **Legal Counsel Review Checklist**: a concise list of the provisions that
require attorney validation before publication.

<!-- provenance: ported from DuoAI skill legal-terms/SKILL.md (+ references/duoai-ground-truth.md), scrubbed 2026-11-29 -->
