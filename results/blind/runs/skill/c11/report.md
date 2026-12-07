# A/B test report

**Verdict: FIX THE TEST FIRST**

The data has a problem that makes any result untrustworthy.

- Traffic split (sample ratio mismatch): The split is 40.32/59.68% but the plan was 50/50% (p = <0.0001, threshold 0.001). Something in assignment or logging lost users from one group, so the groups are no longer comparable. Do not trust the result until the cause is found.

## Groups

| Group | Users |
|---|---:|
| No E-Mail (control) | 14,395 |
| Mens E-Mail | 21,307 |

## Checks

| Check | Result | Detail |
|---|---|---|
| Traffic split (sample ratio mismatch) | FAIL | The split is 40.32/59.68% but the plan was 50/50% (p = <0.0001, threshold 0.001). Something in assignment or logging lost users from one group, so the groups are no longer comparable. Do not trust the result until the cause is found. |
| Split was off on some days | WARNING | 7 of 14 days had an unbalanced split (e.g. 2026-03-09). Check deployments or bot traffic on those days. |
| The split changed during the test | WARNING | The share of users in each group changed from day to day. If conversion also changes by day, the pooled result can be misleading (Simpson's paradox); a day-by-day comparison is shown. |
| Split off in segment history_segment = 1) $0 - $100 | WARNING | In 'history_segment = 1) $0 - $100' the split is 42.2/57.8% (p = <0.0001): assignment or logging may be broken for this segment. |
| Split off in segment history_segment = 2) $100 - $200 | WARNING | In 'history_segment = 2) $100 - $200' the split is 42.1/57.9% (p = <0.0001): assignment or logging may be broken for this segment. |
| Split off in segment history_segment = 3) $200 - $350 | WARNING | In 'history_segment = 3) $200 - $350' the split is 39.9/60.1% (p = <0.0001): assignment or logging may be broken for this segment. |
| Split off in segment history_segment = 4) $350 - $500 | WARNING | In 'history_segment = 4) $350 - $500' the split is 37.9/62.1% (p = <0.0001): assignment or logging may be broken for this segment. |
| Split off in segment history_segment = 5) $500 - $750 | WARNING | In 'history_segment = 5) $500 - $750' the split is 36.1/63.9% (p = <0.0001): assignment or logging may be broken for this segment. |
| Split off in segment history_segment = 6) $750 - $1,000 | WARNING | In 'history_segment = 6) $750 - $1,000' the split is 31.2/68.8% (p = <0.0001): assignment or logging may be broken for this segment. |
| Split off in segment history_segment = 7) $1,000 + | WARNING | In 'history_segment = 7) $1,000 +' the split is 25.8/74.2% (p = <0.0001): assignment or logging may be broken for this segment. |
| Split off in segment zip_code = Rural | WARNING | In 'zip_code = Rural' the split is 38.9/61.1% (p = <0.0001): assignment or logging may be broken for this segment. |
| Split off in segment zip_code = Surburban | WARNING | In 'zip_code = Surburban' the split is 40.9/59.1% (p = <0.0001): assignment or logging may be broken for this segment. |
| Split off in segment zip_code = Urban | WARNING | In 'zip_code = Urban' the split is 40.2/59.8% (p = <0.0001): assignment or logging may be broken for this segment. |
| Split off in segment channel = Multichannel | WARNING | In 'channel = Multichannel' the split is 36.8/63.2% (p = <0.0001): assignment or logging may be broken for this segment. |
| Split off in segment channel = Phone | WARNING | In 'channel = Phone' the split is 41.0/59.0% (p = <0.0001): assignment or logging may be broken for this segment. |
| Split off in segment channel = Web | WARNING | In 'channel = Web' the split is 40.5/59.5% (p = <0.0001): assignment or logging may be broken for this segment. |
| Duration | OK | 14 days (2 whole weeks). |
| 'spend' is very skewed | WARNING | A few very large values dominate 'spend' (skewness 27.5). The normal approximation needs about 268,259 users per group (Kohavi's rule 355 x skewness^2); there are 14,395. Treat its p-value with care, or cap extreme values (set "cap": 0.999 on the metric in spec.json). |
| Pooled result replaced by the day-by-day result | WARNING | Because the split changed, the groups are compared day by day: difference +0.63 percentage points (+134.9% relative) (p = <0.0001). The pooled numbers would say +0.79 percentage points (+169.2% relative) (p = <0.0001). |

## Metrics

| Group | Metric | Role | Control | Treatment | Lift | 95% CI | p | p (adjusted) |
|---|---|---|---:|---:|---:|---|---:|---:|
| Mens E-Mail | visit | secondary | 9.36% | 18.28% | 95.3% | 84.3% to 107.0% | <0.0001 | <0.0001 |
| Mens E-Mail | conversion | primary | 0.47% | 1.25% | 134.9% | 93.3% to 176.4% | <0.0001 | <0.0001 |
| Mens E-Mail | spend | secondary | 0.5569 | 1.423 | 155.4% | 78.6% to 265.3% | <0.0001 | <0.0001 |

## Peeking and sequential testing

Peeking reported: **no**. The always-valid p-value (mixture sequential test, tau from 5% of the control value) stays valid no matter how often the results were checked or when the test was stopped. It is used for the verdict when peeking = yes.

- Mens E-Mail: fixed-horizon p = <0.0001, always-valid p = 0.1471

Daily view for Mens E-Mail (cumulative):

| Day | Users (control / treatment) | Cumulative lift | p (plain) | always-valid p |
|---|---:|---:|---:|---:|
| 2026-03-02 | 1,732 / 1,743 | 322.3% | 0.0046 | 0.9728 |
| 2026-03-03 | 3,547 / 3,466 | 138.8% | 0.0035 | 0.9522 |
| 2026-03-04 | 5,297 / 5,257 | 145.3% | 0.0002 | 0.8839 |
| 2026-03-05 | 7,003 / 7,022 | 108.8% | 0.0004 | 0.8604 |
| 2026-03-06 | 8,726 / 8,728 | 148.5% | <0.0001 | 0.7036 |
| 2026-03-07 | 10,481 / 10,417 | 152.8% | <0.0001 | 0.5947 |
| 2026-03-08 | 12,147 / 12,153 | 162.9% | <0.0001 | 0.4687 |
| 2026-03-09 | 12,457 / 13,401 | 155.2% | <0.0001 | 0.4323 |
| 2026-03-10 | 12,783 / 14,747 | 161.7% | <0.0001 | 0.3601 |
| 2026-03-11 | 13,081 / 16,094 | 164.9% | <0.0001 | 0.3024 |
| 2026-03-12 | 13,415 / 17,415 | 154.2% | <0.0001 | 0.2863 |
| 2026-03-13 | 13,712 / 18,721 | 161.6% | <0.0001 | 0.2272 |
| 2026-03-14 | 14,066 / 20,024 | 177.6% | <0.0001 | 0.1583 |
| 2026-03-15 | 14,395 / 21,307 | 169.2% | <0.0001 | 0.1471 |

Day-by-day (stratified) difference: 0.006278, 95% CI 0.004344 to 0.008212, p = <0.0001.

## Segments (exploratory - never a reason to ship on their own)

| Group | Segment | Users (c / t) | Lift | p | p (Holm) |
|---|---|---:|---:|---:|---:|
| Mens E-Mail | history_segment = 1) $0 - $100 | 5,634 / 7,724 | 146.6% | 0.0002 | 0.0013 |
| Mens E-Mail | history_segment = 2) $100 - $200 | 3,410 / 4,691 | 177.6% | 0.0016 | 0.0096 |
| Mens E-Mail | history_segment = 3) $200 - $350 | 2,717 / 4,090 | 198.9% | <0.0001 | 0.0008 |
| Mens E-Mail | history_segment = 4) $350 - $500 | 1,278 / 2,097 | 156.0% | 0.0052 | 0.0262 |
| Mens E-Mail | history_segment = 5) $500 - $750 | 903 / 1,597 | 107.3% | 0.1036 | 0.2072 |
| Mens E-Mail | history_segment = 6) $750 - $1,000 | 292 / 644 | 262.7% | 0.0633 | 0.1898 |
| Mens E-Mail | history_segment = 7) $1,000 + | 161 / 464 | 27.2% | 0.7078 | 0.7078 |
| Mens E-Mail | zip_code = Rural | 2,068 / 3,243 | 87.1% | 0.0323 | 0.1292 |
| Mens E-Mail | zip_code = Surburban | 6,573 / 9,501 | 214.0% | <0.0001 | <0.0001 |
| Mens E-Mail | zip_code = Urban | 5,754 / 8,563 | 171.4% | <0.0001 | <0.0001 |
| Mens E-Mail | channel = Multichannel | 1,499 / 2,577 | 219.9% | 0.0013 | 0.0090 |
| Mens E-Mail | channel = Phone | 6,427 / 9,240 | 139.8% | <0.0001 | 0.0002 |
| Mens E-Mail | channel = Web | 6,469 / 9,490 | 179.5% | <0.0001 | <0.0001 |

## Method

Two-sided tests at alpha = 0.05. Conversion metrics: two-proportion z-test (pooled) with an unpooled 95% interval; relative lift interval by the delta method on the log ratio. Continuous metrics: Welch's t-test. Ratio metrics: delta method. Traffic split: chi-square goodness-of-fit, threshold 0.001. Several treatment groups, secondary metrics, guardrails and segments: Holm correction within each family. Generated by ab-test-analyst 1.0.0.
