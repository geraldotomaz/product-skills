# Ground-truth map (template)

The Terms must describe what the product actually does. Facts go stale fast, so this map
records **where** to verify each fact, not the fact itself. Re-check the source every audit;
never copy a fact from this file into a contract without verifying it.

Fill in the right-hand columns for your project and save the result in the repo
(e.g. `docs/legal/ground-truth.md`).

## The documents themselves

| Document | Location | Notes |
|---|---|---|
| Terms of Use | `<repo>/<path to terms page>` | How version/date are stored; which locales render which language. |
| Privacy Policy | `<repo>/<path>` | Owner of the document; fetch latest default branch before reading; Terms must not contradict it (subprocessors, training, consent, DPO contact). Propose privacy changes to its owner rather than editing it in a Terms change. |
| Pricing (source of commercial terms) | `<path to pricing copy or config>` | Plan names, prices, currency, revenue share, trial length, card requirement, usage limits. |
| Previous audits | `docs/legal/` | Founder decisions (D1…Dn) that must be kept. |

Find where the app links to the Terms, e.g. `grep -rn "/terms" <frontend dir>`, and check
the link resolves on every domain that uses it.

## Facts to verify, and where

| Question the contract depends on | Where to verify (fill in) |
|---|---|
| Who receives the end user's money? Does the platform hold, pay out or net anything? | payments architecture doc / payment integration modules |
| Platform fee on business-customer sales; is it actually charged? | fee configuration, ledger |
| Trial: length, card required, what happens at the end | trial config constants; compare against pricing FAQ |
| What end users lose when a business customer is suspended | suspension / billing-overlay logic |
| Does deleting an account cancel billing (per payment provider)? | cancellation logic per provider |
| How end users get an account and accept the Terms | sign-up, invite and webhook provisioning flows; acceptance records (`terms_version` or similar) |
| AI providers, STT/TTS, voice cloning | LLM and voice integration modules; observability vendors |
| Who can read end-user conversations (anonymized vs identified) | conversation-history API and role checks |
| Native apps and store distribution | separate app repos; in-app deletion |
| Messaging-channel behavior (opt-in, templates, media, limits) | channel integration; `git log --grep=<channel>` |
| Community / member directory data exposure | member profile model, consent fields, report/block/moderation endpoints |
| Third-party API terms that must appear in the Terms | integrations with content APIs whose policies require ToS links |
| What shipped since the last version | see recipe below |

## Recipe: what shipped since the last Terms version

```bash
git fetch origin
git log origin/main --since=<last terms date> --no-merges --format='%ad %s' --date=short \
  | grep -E '^.{10} feat'
```

Group by scope; for each feature ask "does the contract need to mention this?"

## Recurring pitfalls for this project

Add pitfalls found in each audit here (e.g. "pricing FAQ and trial constant disagreed"),
without copying confidential values.
