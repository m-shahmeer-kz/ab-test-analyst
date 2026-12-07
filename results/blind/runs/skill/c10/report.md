# A/B test report

**Verdict: SHIP**

Ship Mens E-Mail: it beats No E-Mail on conversion.

- conversion: 118.8% (95% CI 76.8% to 170.9%), p = <0.0001 (below 0.05).
- Note: 'spend' is very skewed.
- Note: 'spend' is very skewed.

## Groups

| Group | Users |
|---|---:|
| No E-Mail (control) | 21,306 |
| Mens E-Mail | 21,307 |
| Womens E-Mail | 21,387 |

## Checks

| Check | Result | Detail |
|---|---|---|
| Traffic split (sample ratio mismatch) | OK | Split 33.29/33.29/33.42% vs planned 33.33/33.33/33.33% (p = 0.9037): fine. |
| 'spend' is very skewed | WARNING | A few very large values dominate 'spend' (skewness 26.4). The normal approximation needs about 246,779 users per group (Kohavi's rule 355 x skewness^2); there are 21,306. Treat its p-value with care, or cap extreme values (set "cap": 0.999 on the metric in spec.json). |
| 'spend' is very skewed | WARNING | A few very large values dominate 'spend' (skewness 26.4). The normal approximation needs about 246,779 users per group (Kohavi's rule 355 x skewness^2); there are 21,306. Treat its p-value with care, or cap extreme values (set "cap": 0.999 on the metric in spec.json). |

## Metrics

| Group | Metric | Role | Control | Treatment | Lift | 95% CI | p | p (adjusted) |
|---|---|---|---:|---:|---:|---|---:|---:|
| Mens E-Mail | visit | secondary | 10.62% | 18.28% | 72.1% | 64.0% to 80.6% | <0.0001 | <0.0001 |
| Mens E-Mail | conversion | primary | 0.57% | 1.25% | 118.8% | 76.8% to 170.9% | <0.0001 | <0.0001 |
| Mens E-Mail | spend | secondary | 0.6528 | 1.423 | 117.9% | 62.8% to 191.6% | <0.0001 | <0.0001 |
| Womens E-Mail | visit | secondary | 10.62% | 15.14% | 42.6% | 35.6% to 50.0% | <0.0001 | <0.0001 |
| Womens E-Mail | conversion | primary | 0.57% | 0.88% | 54.3% | 23.0% to 93.6% | 0.0002 | 0.0002 |
| Womens E-Mail | spend | secondary | 0.6528 | 1.077 | 65.0% | 21.8% to 123.6% | 0.0011 | 0.0011 |

## Peeking and sequential testing

Peeking reported: **no**. The always-valid p-value (mixture sequential test, tau from 5% of the control value) stays valid no matter how often the results were checked or when the test was stopped. It is used for the verdict when peeking = yes.

- Mens E-Mail: fixed-horizon p = <0.0001, always-valid p = 0.0944

- Womens E-Mail: fixed-horizon p = 0.0002, always-valid p = 0.4890

## Segments (exploratory - never a reason to ship on their own)

| Group | Segment | Users (c / t) | Lift | p | p (Holm) |
|---|---|---:|---:|---:|---:|
| Mens E-Mail | history_segment = 1) $0 - $100 | 7,612 / 7,724 | 118.7% | 0.0002 | 0.0034 |
| Mens E-Mail | history_segment = 2) $100 - $200 | 4,836 / 4,691 | 116.5% | 0.0035 | 0.0612 |
| Mens E-Mail | history_segment = 3) $200 - $350 | 4,044 / 4,090 | 122.5% | 0.0003 | 0.0058 |
| Mens E-Mail | history_segment = 4) $350 - $500 | 2,124 / 2,097 | 77.3% | 0.0223 | 0.2228 |
| Mens E-Mail | history_segment = 5) $500 - $750 | 1,652 / 1,597 | 152.9% | 0.0146 | 0.1757 |
| Mens E-Mail | history_segment = 6) $750 - $1,000 | 622 / 644 | 415.1% | 0.0034 | 0.0612 |
| Mens E-Mail | history_segment = 7) $1,000 + | 416 / 464 | 64.4% | 0.3178 | 0.9745 |
| Mens E-Mail | zip_code = Rural | 3,139 / 3,243 | 63.8% | 0.0427 | 0.3417 |
| Mens E-Mail | zip_code = Surburban | 9,625 / 9,501 | 149.0% | <0.0001 | <0.0001 |
| Mens E-Mail | zip_code = Urban | 8,542 / 8,563 | 118.2% | <0.0001 | <0.0001 |
| Mens E-Mail | channel = Multichannel | 2,606 / 2,577 | 147.2% | 0.0008 | 0.0152 |
| Mens E-Mail | channel = Phone | 9,327 / 9,240 | 101.9% | <0.0001 | 0.0007 |
| Mens E-Mail | channel = Web | 9,373 / 9,490 | 125.0% | <0.0001 | <0.0001 |
| Womens E-Mail | history_segment = 1) $0 - $100 | 7,612 / 7,634 | 90.1% | 0.0027 | 0.0509 |
| Womens E-Mail | history_segment = 2) $100 - $200 | 4,836 / 4,727 | 89.3% | 0.0190 | 0.2093 |
| Womens E-Mail | history_segment = 3) $200 - $350 | 4,044 / 4,155 | -9.6% | 0.7092 | 0.9745 |
| Womens E-Mail | history_segment = 4) $350 - $500 | 2,124 / 2,188 | -19.1% | 0.4807 | 0.9745 |
| Womens E-Mail | history_segment = 5) $500 - $750 | 1,652 / 1,662 | 187.2% | 0.0041 | 0.0655 |
| Womens E-Mail | history_segment = 6) $750 - $1,000 | 622 / 593 | 179.7% | 0.1108 | 0.7759 |
| Womens E-Mail | history_segment = 7) $1,000 + | 416 / 428 | 78.2% | 0.2436 | 0.9745 |
| Womens E-Mail | zip_code = Rural | 3,139 / 3,181 | 40.4% | 0.1803 | 0.9015 |
| Womens E-Mail | zip_code = Surburban | 9,625 / 9,650 | 51.7% | 0.0235 | 0.2228 |
| Womens E-Mail | zip_code = Urban | 8,542 / 8,556 | 64.3% | 0.0059 | 0.0889 |
| Womens E-Mail | channel = Multichannel | 2,606 / 2,579 | 102.1% | 0.0124 | 0.1611 |
| Womens E-Mail | channel = Phone | 9,327 / 9,454 | 32.2% | 0.1328 | 0.7967 |
| Womens E-Mail | channel = Web | 9,373 / 9,354 | 59.6% | 0.0064 | 0.0896 |

## Method

Two-sided tests at alpha = 0.05. Conversion metrics: two-proportion z-test (pooled) with an unpooled 95% interval; relative lift interval by the delta method on the log ratio. Continuous metrics: Welch's t-test. Ratio metrics: delta method. Traffic split: chi-square goodness-of-fit, threshold 0.001. Several treatment groups, secondary metrics, guardrails and segments: Holm correction within each family. Generated by ab-test-analyst 1.0.0.
