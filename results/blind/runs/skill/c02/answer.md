VERDICT: DON'T SHIP

Don't ship the one-page checkout as it is. It does sell more, but it breaks the guardrail you set: the share of users contacting support rose by about 60%, and that rise is clearly not chance.

**Results (40,000 users, 2 full weeks, analysed by the ab-test-analyst skill)**

| Metric | Control (3 steps) | Treatment (one page) | Change | 95% interval | p |
|---|---:|---:|---:|---|---:|
| Purchase conversion (primary) | 5.04% | 5.75% | +0.71 points (+14.1% relative) | +0.27 to +1.16 points (+5.1% to +23.9% relative) | 0.0016 |
| Contacted support (guardrail, lower is better) | 1.98% | 3.17% | +1.19 points (+60.2% relative) | +0.88 to +1.50 points (+41.5% to +81.4% relative) | <0.0001 |
| Order value per user (secondary) | 3.72 | 4.03 | +8.2% | -1.9% to +19.3% | 0.11 |

**Why DON'T SHIP**

1. **The guardrail failed clearly.** You said support contacts must not go up. They went from about 2 in 100 users to about 3 in 100, and even the most favourable end of the interval is a rise of about 0.9 points (+41% relative). Your support team would get roughly 60% more contacts from checkout users.
2. **The extra contacts aren't just extra buyers asking questions.** Users who did *not* buy contacted support more often with the new page too (3.2% vs 2.0%). So the new layout seems to confuse people, not just bring in more orders. There are more extra contacts (+1.19 per 100 users) than extra purchases (+0.71 per 100 users).
3. **The conversion gain is real, but it may be smaller than your bar.** The +0.71-point lift is significant. It even passes the stricter "peeking-proof" p-value (0.039). But the interval runs from +0.27 to +1.16 points, so the true gain could be below the +0.5 points you said you'd need.

**The test itself is sound:** the split was 50.06% / 49.94% (p = 0.81, fine). It ran exactly 2 full weeks. Each user appears once. Nobody stopped it early.

**This is a trade-off, and the business has to make the call.** You gain about 0.7 purchases per 100 checkout visitors and lose about 1.2 extra support contacts per 100. If a sale is worth far more than a support contact *and* support can absorb the load, there is a case for shipping. But that goes against the guardrail you set before the test, so it shouldn't be decided quietly after seeing the numbers.

**Recommended next step:** find out why people contact support with the new page (ticket topics: payment errors, delivery fields, confusion over order review?). Fix that, then re-test the one-page checkout with the same guardrail.

Note: order value per user is skewed (a few large orders), so treat that row as rough. It is not significant either way.
