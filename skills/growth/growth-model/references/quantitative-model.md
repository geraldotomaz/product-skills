# Quantitative growth model: projecting active users by cohort

Use this when someone asks to project or forecast active users (DAU, WAU, MAU,
active learners, active customers), to size the effect of a retention or loop
change, or to set a target that depends on growth.

The model is a **layer cake**: each period adds a new cohort of activated
users, and every cohort decays along a retention curve by its age. Active users
in a period are the sum of what is left of every layer.

---

## 1. The structure

```
signups(t)    = fixed channels(t) + loop signups(t)
loop signups  = actives(t−1) × invites per active × invite conversion      (loops read the previous period)
activated(t)  = signups(t) × activation rate
active(c, t)  = activated(c) × r(t − c)                                     (r = retention by cohort age, r(0) = 1)
actives(t)    = existing base × s(t) + Σ over cohorts c ≤ t of active(c, t)
```

- **The existing base decays.** Users active at the start are a mix of old
  cohorts; give them their own survival curve s(t) (for example s(t) = q^t).
  Adding the starting base back in full every period is the classic modeling
  error: the projection then grows forever even with zero new users.
- **Loops read the previous period.** Using actives(t) to produce signups(t)
  makes the model circular.
- **No rounding inside the model.** Round only the reported numbers.

## 2. Estimating the inputs from data

1. **Period:** use the retention metric's cadence (weekly for a weekly product).
2. **Retention by age r(a):** build cohorts by signup period and measure the
   share active at each age, using only cohorts old enough to observe that age.
   Average across cohorts weighted by cohort size. Fit a curve with a floor
   (for example r(a) = floor + (1 − floor) × decay^a); a curve without a floor
   assumes everyone eventually leaves.
3. **Activation rate:** share of signups that ever become active in their first
   period (or the activation metric, if one exists).
4. **Signups:** recent run rate per channel, not the all-time average. Check
   the most recent period is complete before using it.
5. **Loops:** only if the data shows them (invites, shares, referrals with a
   source field). Otherwise set them to zero and say so.
6. **Starting base:** actives in the last complete period, split by cohort if
   possible (then project each cohort on its own curve instead of using s(t)).

## 3. Calibrate before projecting

Run the model over the last 4–8 observed periods starting from an earlier base
and compare with actuals. If the error is more than a few percent, fix the
inputs (usually the retention floor or the signup run rate) before projecting
forward. Report the backtest error.

## 4. Report

- A table of projected actives per period, plus new, retained-from-base and
  retained-from-new-cohorts layers.
- The inputs with their source (measured, assumed) and the backtest error.
- **Scenarios:** base, and one change at a time (retention floor +5 points,
  signups +20%, activation +10 points), so the reader sees which lever matters.
- **Sensitivity:** which input moves the end number most.
- Say the horizon where the projection stops being useful (typically a few
  multiples of the backtest window).

## 5. Variants

- **Key-action model:** project the core action, not users: active users by
  cohort × actions per active user by cohort age (often ramps up to a plateau).
- **Engagement-state model:** split actives into tiers (casual, core, power)
  with their own retention and invite rates; useful when loops come mostly from
  one tier.
