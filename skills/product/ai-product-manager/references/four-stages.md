# The Four Delivery Stages

Every feature moves through four stages in order: **Validate → Design → Build → Launch & Learn**.

## Stage 1: Opportunity validation

A feature is worth pursuing only when all three tests pass:

1. **Strategic fit:** it fits company, team and product strategy and the current roadmap phase, and leadership will back it.
2. **User value:** it solves a real, widespread problem that the user can perceive. In a multi-sided product, say which sides it serves.
3. **Business value:** it pulls a growth lever (acquisition, retention or monetization), its size can be estimated, and it has a clear metric.

**Process**
1. **Manager briefing.** Uncover the strategic context, the user hypothesis (who, what problem, how severe), the business-value hypothesis (which metric, what target), the constraints, and the **implicit** assumptions that need testing. Comparing opportunities and testing the riskiest assumption (fake door, concierge, Wizard of Oz) follow `product-discovery`.
2. **User research.** Interview users who represent the problem, not just power users. Organize questions around the evidence you need and avoid leading questions. Debrief after every interview and look for patterns. In a multi-sided product, interview each side separately.
3. **Business-value refinement.** Do a funnel analysis to find the biggest drop-off. Use proxy metrics from comparable data. If you were given a metric and a target, check feasibility. If you were given only a metric, set a target you can defend.
4. **Validate and communicate.** Run a product review with the core team, leadership and dependent teams covering fit, research, value estimate, risks and next steps. Update the PRD. The goal is to avoid rework during design and surprises late in the project.

## Stage 2: Feature design

1. **Explore inside the box.** Set the constraints first: scope, timeline, resources, technical limits, and what must be true for the feature to create business value. Then brainstorm freely within them. Without constraints, designers explore ideas that can't be built. With a PM who prescribes solutions, creativity dies.
2. **Narrow through tests.** Rank ideas by viability and feasibility. Prototype at the right fidelity: low-fi for concepts, mid-fi for usability, high-fi for approval. Decide what each test is for (usability, perceived value, comprehension), moderate without leading, and iterate until one design remains. The PM brings context; design leads the craft.
3. **Approval and alignment.** Hold a design review that presents the rationale and principles, and get explicit approval. Then update the PRD with final designs, flows, edge cases, acceptance criteria and dependencies.

## Stage 3: Build

The PM is accountable for on-time delivery that meets the requirements.

1. **Map the cross-functional work.**

| Workstream | Activities |
|---|---|
| Engineering | Architecture, implementation, review, tests |
| Design | Handoff, edge-case specs, visual QA |
| QA | Test plans, regression, triage |
| Data | Analytics events, dashboards, tracking validation |
| Marketing | Launch content, customer comms |
| Support | FAQ, known issues, training |
| Legal/Privacy | Data-handling and consent review |

   Include platform-specific work: prompt and tool-schema updates, schema migrations, background-worker deploys, event-tracking guards in CI.
2. **Prepare.** Define milestones as increments you can ship, estimate effort with the engineering lead, staff the work, and hold a kickoff covering why, approach, milestones, risks and communication cadence.
3. **Manage execution.** Unblock people proactively, update leadership on a regular schedule, coordinate dependencies, make scope trade-offs (cut, keep or defer), and protect the design intent.
4. **Manage risk and change.** Identify risks early, assess their impact, define mitigations and communicate changes before stakeholders find out on their own. Judge trade-offs against the three tests from Stage 1.

## Stage 4: Launch and learn

**Pre-launch checklist**
- [ ] Feature complete and QA'd
- [ ] Analytics events implemented and validated
- [ ] Docs updated
- [ ] Marketing and comms prepared (a human approves anything published)
- [ ] Rollback plan defined
- [ ] Success metrics and targets confirmed
- [ ] Platform-specific checks pass (CI guards, i18n strings, tracking)

**Execution:** coordinate the functions, monitor in real time, and report status.

**Measurement**
- Short term (1–2 weeks): adoption, bugs, feedback
- Medium term (30/60/90 days): engagement, impact on retention, targets
- Long term (6–12 months): business value realized
- Use funnel analysis to locate where users drop off.

**Iteration decision:** is the feature hitting its targets, and if not, where is the drop-off? Decide which feedback needs action now and what is good enough. Then **double down, iterate or sunset**.

**Communicate results:** what worked, what didn't, what was learned and what comes next. Update the roadmap.
