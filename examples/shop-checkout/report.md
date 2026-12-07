# A/B test report

**Verdict: NOT ENOUGH EVIDENCE**

No version is proven better. Do not ship on this result.

- B - one-page checkout vs A - current checkout on order_placed: 12.9% (95% CI 1.5% to 25.5%), always-valid p = 0.2035: could be noise.
- A plain test gives p = 0.0250, but the results were looked at during the test, and with repeated looks that p-value is not valid. The always-valid p-value is too high.
- The test was too small to see an effect of +0.31 percentage points (+10.0% relative) (power 42%). About 51,707 users per group are needed (31,450 more).

## Groups

| Group | Users |
|---|---:|
| A - current checkout (control) | 20,257 |
| B - one-page checkout | 20,520 |

## Checks

| Check | Result | Detail |
|---|---|---|
| Empty metric values | info | order_value: 27,452 users had no value in any of their rows and were counted as 0 (no conversion / no revenue). If empty means 'not measured', fix the export instead. |
| Extreme values capped | info | order_value: 13 values above 178.8 were set to that value (both groups, same cap). |
| Users who saw more than one version | WARNING | 411 users (1.00%) appear in more than one group. They were removed. Removing them is the usual fix, but find out why it happened. |
| Several rows per user combined | info | 12,403 users had several rows (visits or events). Each user was counted once: a yes/no metric is yes if any row is yes, numbers are summed, the time is the first one. |
| Traffic split (sample ratio mismatch) | OK | Split 49.68/50.32% vs planned 50/50% (p = 0.1928): fine. |
| Not whole weeks | info | The data covers 17 days; some weekdays count more than others. |
| 'order_value' is still skewed after capping | WARNING | Even after capping at the 99.9th percentile, 'order_value' has skewness 8.1 (Kohavi's rule wants about 23,461 users per group; there are 20,257). This is normal when most users have 0; read its p-value as approximate and do not decide on this metric alone. |
| Effect stable over time | OK | No sign that the difference for B - one-page checkout fades or grows over the days (trend p = 0.7459). |

## Metrics

| Group | Metric | Role | Control | Treatment | Difference (95% CI) | Relative lift (95% CI) | p | p used |
|---|---|---|---:|---:|---|---|---:|---:|
| B - one-page checkout | order_placed | primary | 3.07% | 3.46% | +0.39 pts (+0.05 to +0.74) | 12.9% (1.5% to 25.5%) | 0.0250 | 0.2035 |
| B - one-page checkout | order_value | secondary | 1.798 | 1.996 | +0.1984 (-0.03296 to +0.4298) | 11.0% (-1.7% to 25.5%) | 0.0928 | 0.0928 |
| B - one-page checkout | refunded | guardrail | 0.16% | 0.20% | +0.05 pts (-0.04 to +0.13) | 29.6% (-18.2% to 105.1%) | 0.2679 | 0.2679 |

p = plain test for this metric. p used = the number the verdict uses: for the primary metric the always-valid p when peeking = yes, then Holm-corrected across treatment groups; for secondary metrics and guardrails the plain p Holm-corrected within its family.

## Peeking and sequential testing

Peeking reported: **yes**. The always-valid p-value (mixture sequential test, tau from MDE) stays valid no matter how often the results were checked or when the test was stopped. It is used for the verdict when peeking = yes.

- B - one-page checkout: fixed-horizon p = 0.0250, always-valid p = 0.2035, power at the minimum effect = 42%

Daily view for B - one-page checkout (cumulative, by each user's first exposure day; later visits count toward that day):

| Day | Users (control / treatment) | Cumulative lift | p (plain) | always-valid p |
|---|---:|---:|---:|---:|
| 2026-09-07 | 1,052 / 1,066 | 15.1% | 0.5648 | 1.0000 |
| 2026-09-08 | 2,378 / 2,324 | -2.8% | 0.8573 | 1.0000 |
| 2026-09-09 | 3,432 / 3,325 | -5.5% | 0.6668 | 1.0000 |
| 2026-09-10 | 4,700 / 4,695 | -2.5% | 0.8235 | 1.0000 |
| 2026-09-11 | 5,919 / 5,917 | 2.6% | 0.7954 | 1.0000 |
| 2026-09-12 | 7,000 / 6,958 | 7.3% | 0.4392 | 1.0000 |
| 2026-09-13 | 8,380 / 8,295 | 7.2% | 0.4126 | 1.0000 |
| 2026-09-14 | 9,744 / 9,620 | 11.0% | 0.1903 | 0.9443 |
| 2026-09-15 | 10,798 / 10,745 | 10.5% | 0.1883 | 0.9443 |
| 2026-09-16 | 11,775 / 11,790 | 10.9% | 0.1515 | 0.8640 |
| 2026-09-17 | 13,043 / 13,118 | 13.5% | 0.0615 | 0.5402 |
| 2026-09-18 | 14,069 / 14,149 | 12.8% | 0.0640 | 0.5402 |
| 2026-09-19 | 15,400 / 15,510 | 13.8% | 0.0369 | 0.3981 |
| 2026-09-20 | 16,566 / 16,735 | 14.8% | 0.0203 | 0.2736 |
| 2026-09-21 | 17,669 / 17,924 | 15.4% | 0.0130 | 0.2035 |
| 2026-09-22 | 18,968 / 19,269 | 14.4% | 0.0158 | 0.2035 |
| 2026-09-23 | 20,257 / 20,520 | 12.9% | 0.0250 | 0.2035 |

## Segments (exploratory - never a reason to ship on their own)

| Group | Segment | Users (c / t) | Lift | p | p (Holm) |
|---|---|---:|---:|---:|---:|
| B - one-page checkout | device = desktop | 6,388 / 6,516 | 5.5% | 0.5362 | 0.8352 |
| B - one-page checkout | device = mobile | 12,661 / 12,766 | 17.5% | 0.0270 | 0.0809 |
| B - one-page checkout | device = tablet | 1,208 / 1,238 | 19.9% | 0.4176 | 0.8352 |

## Method

Two-sided tests at alpha = 0.05. Conversion metrics: two-proportion z-test (pooled) with an unpooled 95% interval; relative lift interval by the delta method on the log ratio. Continuous metrics: Welch's t-test. Ratio metrics: delta method. Traffic split: chi-square goodness-of-fit, threshold 0.001. Several treatment groups, secondary metrics, guardrails and segments: Holm correction within each family. Generated by ab-test-analyst 1.0.3.
