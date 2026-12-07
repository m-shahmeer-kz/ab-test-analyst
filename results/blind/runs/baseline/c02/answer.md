VERDICT: DON'T SHIP

Short answer: the new checkout raises conversion, but it fails your support guardrail by a wide margin. Shipping it as it is would put a lot more load on your support team.

**Data checks (all fine)**
- 40,000 users: 20,024 control and 19,976 treatment. The split is consistent with 50/50 (p = 0.81). No duplicate users, no missing values.
- The test ran for two full weeks (Oct 5–18), with even daily traffic in both groups. Order values are consistent with purchases: everyone with an order value bought, and nobody without one did.

**Results (treatment − control)**

| Metric | Control | Treatment | Difference | 95% CI | p-value |
|---|---|---|---|---|---|
| Purchase conversion (primary) | 5.04% | 5.75% | **+0.71 pts** | +0.27 to +1.16 pts | 0.002 |
| Contacted support (guardrail) | 1.98% | 3.17% | **+1.19 pts (+60% relative)** | +0.88 to +1.50 pts | < 0.0001 |
| Order value per buyer | €73.8 | €70.0 | −€3.9 (n.s.) | | |
| Revenue per user | €3.72 | €4.03 | +€0.30 | | p = 0.11 |

- **Conversion:** a real lift, and the best estimate (+0.71) is above your +0.5 bar. The interval still includes values below +0.5, though, so clearing the bar isn't certain.
- **Support contacts:** up by about 60%, which is about 12 more contacts per 1,000 users. This is very unlikely to be noise. It also isn't explained by "more buyers, so more questions": the increase is almost entirely among people who **didn't** buy (1.99% → 3.19%). That suggests the one-page layout is confusing some users.
- Your guardrail was that support share must not go up. It went up clearly, so the rule says don't ship.

**Recommendation:** don't ship this version. Find out what these users are contacting support about (for example, support ticket tags for treatment users). Fix that, then re-test with the same plan. The conversion gain looks real, so a fixed version has a good chance of passing both checks.
