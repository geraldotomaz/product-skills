# Regulatory checklist and review points

Read this before recommending any substantive provision. Regulation moves: verify each item
against current sources and cite statute number, court case and date.

## Brazil (evaluate at minimum)

- **LGPD** (Lei 13.709/2018) — legal bases, data-subject rights, art. 20 (review of
  automated decisions), art. 14 (children and adolescents; note that art. 14 §1 parental
  consent applies to *children*, not adolescents), international transfers, ANPD
  regulations and guidance (incl. the dosimetry and international-transfer regulations).
- **Marco Civil da Internet** (Lei 12.965/2014) — including the STF ruling of June 2025 on
  art. 19 (Temas 987 and 533), which narrowed the platform safe harbor. Do not rely on the
  old "only after a court order" reading; design a notice-and-takedown procedure.
- **CDC** (Lei 8.078/1990) — art. 49 (7-day withdrawal right for purchases made outside the
  physical establishment), art. 51 (abusive clauses, incl. art. 51 I on exclusion of
  liability), and **Decreto 7.962/2013** (e-commerce information duties).
- **Código Civil** where relevant — incl. art. 20 (image and voice).
- Electronic contracting rules; subscription and recurring-payment rules.
- **ECA Digital** (Lei 15.211/2025) if minors can use the product.
- Status of AI regulation (**PL 2338/2023**) — report status, do not treat as in force
  unless it is.

## International (when users or customers are abroad)

- **GDPR** / EU data-protection rules; **EU AI Act** transparency duties (users must know
  they are interacting with an AI system; labelling of synthetic audio/video content).
- UK GDPR.
- U.S. state privacy statutes (e.g. California CCPA/CPRA) where thresholds are met.
- Consumer-protection rules of other LatAm countries where the product has customers.
- International data-transfer requirements (SCCs, adequacy).
- Platform policies that bind in practice: messaging-platform business policies, content
  API developer policies (some require linking their ToS and privacy policy), app-store
  minimum EULA terms and in-app account deletion requirements.

## AI-specific review points

- **AI outputs** may contain errors, are not professional advice, and may need human review.
  Avoid disclaimers so broad they conflict with mandatory consumer rights.
- **Hallucination**: plain-language notice that generative AI may produce inaccurate,
  incomplete or unexpected information.
- **AI identity**: if an assistant speaks with a person's name, style or synthesized voice,
  the user must be told they are talking to an AI, and the person must authorize use of
  their voice and likeness.
- **Knowledge bases**: who owns uploaded materials; what license the platform receives;
  whether content is processed by AI systems; uploader responsible for having the rights.
- **Training**: state explicitly whether customer content trains the platform's models,
  is sent to third-party AI providers, and whether those providers may retain or train on
  it. Never invent this — check the latest founder decision, the provider contracts and the
  Privacy Policy (an STT or other provider may be allowed to train).
- **Personalization**: profiles, recommendations, learning paths, scores, assessments,
  automated decisions. If they materially affect users, analyze transparency and LGPD
  art. 20 / GDPR art. 22.
- **Agentic actions**: if an AI assistant executes actions on a customer's account, state
  that actions require confirmation and the customer is responsible for what they approve.
- **Human handoff**: if humans can read or take over conversations, users must be informed;
  check role-based visibility (anonymized vs identified) in the code.

## Data-protection mapping

Map: business customer → platform → end user → infrastructure / AI / messaging / payment
providers. For each processing activity decide controller, processor (operador) or
independent controller. Typical split: the platform is processor when serving the business
customer's experience, and controller when it uses interaction data for its own analytics,
product improvement or marketing. Check whether a DPA must be referenced.

Data categories to evaluate: account data, conversation history, audio, documents, prompts,
outputs, analytics, payment data, imported user lists, messaging-channel data, support data,
behavioral data, learning progress, community profiles and contact data shared between
members. Flag sensitive data.

## Recurring pitfalls (generalized from real audits)

- **Auditing a stale checkout** — fetch the latest default branch of every repo that holds
  legal pages before reading them.
- **Claiming no provider trains on user data** when the Privacy Policy says one may.
- **Describing a money flow the platform does not have** — payouts, minimum payout,
  chargebacks "deducted from balance", the platform issuing consumer refunds when the
  business customer is the seller of record.
- **Promising refunds or withdrawal handling the platform cannot execute** — if the seller
  executes refunds through their own provider, the platform can only forward requests.
- **Wrong legal citations** — verify article and paragraph numbers.
- **Liability caps and "not responsible" clauses applied to consumers** — CDC art. 51 I;
  scope caps to the B2B relationship.
- **Relying on the old Marco Civil art. 19 safe harbor** after the 2025 STF ruling.
- **Promising capabilities that may not exist** (e.g. data export within N days) — verify.
- **Features behind flags** still need coverage if they can be turned on; mark as beta.
- **Notice period** — the version in force may require advance notice before a new version
  takes effect; the effective date depends on when that notice goes out.
- **Untranslated legal pages** — localized routes may render the source language; check
  which language legally prevails and say so in the Terms.
- **Broken links** — the app may link to a Terms route that only exists on the marketing
  site.
