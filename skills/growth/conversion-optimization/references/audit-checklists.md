# Audit checklists

Use the dimension checks on any page, then the page-type checklist. Mark each
item pass / fail / not applicable and attach evidence (screenshot area, metric,
recording timestamp, poll quote) to every fail.

## Part A: checks per dimension

### 1. Value proposition clarity
- [ ] Headline states the outcome for the visitor, not the company's slogan
- [ ] Sub-headline says how it works or for whom, in plain words
- [ ] A first-time visitor can answer "what, for whom, why this" within five seconds (test with 3–5 people who don't know the product)
- [ ] The primary visual shows the product or the result, not decoration
- [ ] Benefits are specific (numbers, examples, before/after), not adjectives
- [ ] Differentiation from the visitor's real alternative is explicit
- [ ] One primary CTA, visible without scrolling on desktop and mobile
- [ ] CTA label says what happens next ("Start my free week", not "Submit")
- [ ] Jargon and internal names removed

### 2. Relevance to traffic source
- [ ] Headline and offer echo the ad, email or search query that brings most traffic
- [ ] Each major campaign or keyword cluster lands on a page that matches its intent (pricing intent → pricing; problem intent → explanation)
- [ ] Offer, price and promo code shown in the ad appear on the page and in checkout
- [ ] Audience in the ad (e.g. teams vs individuals) matches who the page addresses
- [ ] Returning visitors and logged-in users are not shown first-visit content

### 3. Friction
- [ ] Number of steps and fields is the minimum needed now; everything else deferred until after signup
- [ ] No competing CTAs or navigation that leads away on focused pages
- [ ] Inline validation with helpful messages; errors keep the entered data
- [ ] Correct input types and autocomplete attributes; no forced formatting
- [ ] Social or passwordless sign-in where the audience uses it
- [ ] Load time acceptable on a mid-range phone on a mobile network
- [ ] No surprise requirements late in the flow (account creation, phone number, card for a "free" trial without saying so upfront)
- [ ] Progress indicator for multi-step flows

### 4. Trust and anxiety
- [ ] Credible social proof near the decision point: real testimonials with specifics, ratings with source, recognizable customers (only with permission)
- [ ] Risk reversal stated plainly: free trial terms, cancellation, refund or guarantee
- [ ] Total price, taxes and renewal terms visible before the payment step
- [ ] Security and privacy reassurance next to sensitive fields, in plain words
- [ ] Contact or help option visible; real company information available
- [ ] Visual polish consistent; no broken images, typos or placeholder text
- [ ] Objections from support tickets and sales calls answered on the page (FAQ near the CTA)

### 5. Motivation and urgency
- [ ] The cost of not acting is clear (the problem continues, an outcome is missed)
- [ ] Any deadline, limited quantity or price change is real and verifiable
- [ ] Benefits are framed for the visitor's segment and stage
- [ ] Incentives (trial, discount, bonus) are easy to understand and don't overshadow value
- [ ] Next step after conversion is shown, so the commitment feels small and clear

### 6. Mobile and accessibility
- [ ] Primary CTA reachable with the thumb; sticky CTA on long pages where helpful
- [ ] Tap targets at least about 44 × 44 px; spacing prevents mis-taps
- [ ] Text readable without zoom; contrast meets WCAG AA
- [ ] No horizontal scroll; tables and plan comparisons adapt
- [ ] Correct mobile keyboards per field (email, numeric, tel)
- [ ] Pop-ups and banners don't cover content or the CTA on small screens
- [ ] Works with screen readers: labels on fields, errors announced, focus order logical

## Part B: page-type checklists

### Landing page
- [ ] One goal, one audience, one primary CTA
- [ ] Message match with the main traffic sources (Part A, 2)
- [ ] Order follows the visitor's questions: what is it → why care → how it works → proof → objections → CTA again
- [ ] Above the fold carries headline, sub-headline, CTA and a product visual
- [ ] Below the fold earns the scroll; each section ends near a CTA
- [ ] Separate pages or dynamic sections for intents too different to share one page

### Pricing page
- [ ] Plans named by who they're for; recommended plan highlighted with a reason
- [ ] Differences between plans readable in seconds; the full comparison table is secondary
- [ ] Price shown in the visitor's currency with billing period, taxes and renewal terms clear
- [ ] Annual versus monthly toggle shows the saving honestly; the default is a deliberate choice
- [ ] The free or trial option and its limits are explicit
- [ ] Questions about seats, limits, upgrades, downgrades and cancellation answered on the page
- [ ] A path for buyers who need a sales conversation or an invoice, if that segment exists
- [ ] Packaging and price-level questions routed to `monetization-strategy`

### Signup
- [ ] Only the fields needed to deliver first value; profile questions moved after the first success
- [ ] Clear account-creation choice (email, social, single sign-on) with no dead ends
- [ ] Password rules shown before the error, or passwordless
- [ ] Email verification doesn't block first value unless required
- [ ] Error states tested: existing account, typo in email, weak password, network failure
- [ ] Post-signup screen leads directly to the first valuable action

### Checkout
- [ ] Order summary (item, period, total, renewal) visible through the payment step
- [ ] Guest or minimal-account path where the model allows
- [ ] Local payment methods that the audience expects
- [ ] Card errors explained in plain words with a way to retry or switch method
- [ ] Coupon field doesn't send people off to search for codes (collapsed link, or applied automatically from the campaign)
- [ ] No unexpected cost in the last step
- [ ] Confirmation page and email state what was bought and what happens next

### Long forms (lead, application, onboarding questionnaires)
- [ ] Every field justified by a use; optional fields marked or removed
- [ ] Grouped into short steps with progress shown; easy questions first
- [ ] Save and resume for forms over a few minutes
- [ ] Field-level analytics reviewed: which field has the highest abandonment or correction rate
- [ ] Sensitive questions explain why they're asked
