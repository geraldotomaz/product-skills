# BizOps Templates

## Growth Accounting Report
```markdown
## Growth Accounting: [Unit] for [Period]
### States and transitions
### Waterfall
| Component | Count | Type |
| Starting | | Base |
| + New | | Inflow |
| + Upgrade | | Inflow |
| + Resurrected | | Inflow |
| − Downgrade | | Outflow |
| − Churned | | Outflow |
| = Ending | | Base |
| Net change | | |
### Dimensional breakdown
| Dimension | New | Upgrade | Churn | Net |
### Cohort view
### Insights: biggest inflow driver, biggest outflow driver, trend direction
```

## PLG Funnel Report
```markdown
## PLG Funnel: [Period]
| Stage | Count | Conversion | vs target | Trend |
| Signups | | — | | |
| Activated | | | | |
| Paid | | | | |
| Expansion | | | | |
| Retained (M3) | | | | |
### Unit economics: LTV, CAC, LTV:CAC, payback, Magic Number
### Bottleneck and hypothesis
### Recommendations by stage
```

## Investor Dashboard
```markdown
## Investor Dashboard: [Period]
### Revenue: ARR, MRR, YoY ARR growth, recognized revenue
### Retention: GDR, NDR, customer churn, end-user churn
### Efficiency: CAC, LTV, LTV:CAC, payback, Magic Number, Rule of 40
### Market: TAM / SAM / SOM, with method
### Pipeline (if sales-assisted): generated, conversion, deal size, cycle length
### Forward-looking: RPO, contracted-not-live ARR, waitlist
### Estimates flagged: [list every figure that is not an actual]
```

## Financial Plan
```markdown
## Financial Plan: [Period]
### Revenue target → implied paid customers → implied activations → implied signups per month
### Expense budget
| Category | Budget | % of revenue | Notes |
| Headcount | | | |
| Marketing | | | |
| Infrastructure and AI inference | | | |
| Software | | | |
| Other | | | |
### Investment priorities (top 3)
### Key assumptions
### Risks and mitigations
```
