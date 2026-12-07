# A/B test report

**Verdict: FIX THE TEST FIRST**

The data has a problem that makes any result untrustworthy.

- Users who saw more than one version: 3,196 users (7.49%) appear in more than one group. They were removed. That is a lot: the assignment or the logging is broken, so the comparison is not trustworthy.
- Traffic split (sample ratio mismatch): The split is 45.85/54.15% but the plan was 50/50% (p = <0.0001, threshold 0.001). Something in assignment or logging lost users from one group, so the groups are no longer comparable. Do not trust the result until the cause is found.

## Groups

| Group | Users |
|---|---:|
| No E-Mail (control) | 18,110 |
| Womens E-Mail | 21,387 |

## Checks

| Check | Result | Detail |
|---|---|---|
| Users who saw more than one version | FAIL | 3,196 users (7.49%) appear in more than one group. They were removed. That is a lot: the assignment or the logging is broken, so the comparison is not trustworthy. |
| Users with several rows | info | 3,196 users had more than one row; only their first row was used (change 'duplicates' in spec.json to 'keep-all' if rows are separate visits that should count). |
| Traffic split (sample ratio mismatch) | FAIL | The split is 45.85/54.15% but the plan was 50/50% (p = <0.0001, threshold 0.001). Something in assignment or logging lost users from one group, so the groups are no longer comparable. Do not trust the result until the cause is found. |
| Split off in segment history_segment = 1) $0 - $100 | WARNING | In 'history_segment = 1) $0 - $100' the split is 45.8/54.2% (p = <0.0001): assignment or logging may be broken for this segment. |
| Split off in segment history_segment = 2) $100 - $200 | WARNING | In 'history_segment = 2) $100 - $200' the split is 46.6/53.4% (p = <0.0001): assignment or logging may be broken for this segment. |
| Split off in segment history_segment = 3) $200 - $350 | WARNING | In 'history_segment = 3) $200 - $350' the split is 45.3/54.7% (p = <0.0001): assignment or logging may be broken for this segment. |
| Split off in segment history_segment = 4) $350 - $500 | WARNING | In 'history_segment = 4) $350 - $500' the split is 45.2/54.8% (p = <0.0001): assignment or logging may be broken for this segment. |
| Split off in segment history_segment = 5) $500 - $750 | WARNING | In 'history_segment = 5) $500 - $750' the split is 45.8/54.2% (p = <0.0001): assignment or logging may be broken for this segment. |
| Split off in segment zip_code = Rural | WARNING | In 'zip_code = Rural' the split is 45.6/54.4% (p = <0.0001): assignment or logging may be broken for this segment. |
| Split off in segment zip_code = Surburban | WARNING | In 'zip_code = Surburban' the split is 45.8/54.2% (p = <0.0001): assignment or logging may be broken for this segment. |
| Split off in segment zip_code = Urban | WARNING | In 'zip_code = Urban' the split is 46.0/54.0% (p = <0.0001): assignment or logging may be broken for this segment. |
| Split off in segment channel = Multichannel | WARNING | In 'channel = Multichannel' the split is 46.4/53.6% (p = <0.0001): assignment or logging may be broken for this segment. |
| Split off in segment channel = Phone | WARNING | In 'channel = Phone' the split is 45.5/54.5% (p = <0.0001): assignment or logging may be broken for this segment. |
| Split off in segment channel = Web | WARNING | In 'channel = Web' the split is 46.0/54.0% (p = <0.0001): assignment or logging may be broken for this segment. |
| 'spend' is very skewed | WARNING | A few very large values dominate 'spend' (skewness 26.1). The normal approximation needs about 240,954 users per group (Kohavi's rule 355 x skewness^2); there are 18,110. Treat its p-value with care, or cap extreme values (set "cap": 0.999 on the metric in spec.json). |

## Metrics

| Group | Metric | Role | Control | Treatment | Lift | 95% CI | p | p (adjusted) |
|---|---|---|---:|---:|---:|---|---:|---:|
| Womens E-Mail | visit | primary | 10.76% | 15.14% | 40.7% | 33.5% to 48.3% | <0.0001 | <0.0001 |
| Womens E-Mail | conversion | secondary | 0.59% | 0.88% | 51.0% | 19.1% to 91.4% | 0.0006 | 0.0012 |
| Womens E-Mail | spend | secondary | 0.6843 | 1.077 | 57.4% | 14.3% to 116.8% | 0.0042 | 0.0042 |

## Peeking and sequential testing

Peeking reported: **no**. The always-valid p-value (mixture sequential test, tau from MDE) stays valid no matter how often the results were checked or when the test was stopped. It is used for the verdict when peeking = yes.

- Womens E-Mail: fixed-horizon p = <0.0001, always-valid p = <0.0001, power at the minimum effect = 88%

## Segments (exploratory - never a reason to ship on their own)

| Group | Segment | Users (c / t) | Lift | p | p (Holm) |
|---|---|---:|---:|---:|---:|
| Womens E-Mail | history_segment = 1) $0 - $100 | 6,454 / 7,634 | 55.3% | <0.0001 | <0.0001 |
| Womens E-Mail | history_segment = 2) $100 - $200 | 4,128 / 4,727 | 41.3% | <0.0001 | <0.0001 |
| Womens E-Mail | history_segment = 3) $200 - $350 | 3,439 / 4,155 | 25.8% | <0.0001 | 0.0002 |
| Womens E-Mail | history_segment = 4) $350 - $500 | 1,804 / 2,188 | 28.8% | 0.0004 | 0.0015 |
| Womens E-Mail | history_segment = 5) $500 - $750 | 1,405 / 1,662 | 60.3% | <0.0001 | <0.0001 |
| Womens E-Mail | history_segment = 6) $750 - $1,000 | 516 / 593 | 28.5% | 0.0487 | 0.0975 |
| Womens E-Mail | history_segment = 7) $1,000 + | 364 / 428 | 26.9% | 0.1015 | 0.1015 |
| Womens E-Mail | zip_code = Rural | 2,664 / 3,181 | 17.8% | 0.0051 | 0.0154 |
| Womens E-Mail | zip_code = Surburban | 8,164 / 9,650 | 47.9% | <0.0001 | <0.0001 |
| Womens E-Mail | zip_code = Urban | 7,282 / 8,556 | 45.4% | <0.0001 | <0.0001 |
| Womens E-Mail | channel = Multichannel | 2,231 / 2,579 | 41.0% | <0.0001 | <0.0001 |
| Womens E-Mail | channel = Phone | 7,902 / 9,454 | 48.8% | <0.0001 | <0.0001 |
| Womens E-Mail | channel = Web | 7,977 / 9,354 | 35.2% | <0.0001 | <0.0001 |

## Method

Two-sided tests at alpha = 0.05. Conversion metrics: two-proportion z-test (pooled) with an unpooled 95% interval; relative lift interval by the delta method on the log ratio. Continuous metrics: Welch's t-test. Ratio metrics: delta method. Traffic split: chi-square goodness-of-fit, threshold 0.001. Several treatment groups, secondary metrics, guardrails and segments: Holm correction within each family. Generated by ab-test-analyst 1.0.0.
