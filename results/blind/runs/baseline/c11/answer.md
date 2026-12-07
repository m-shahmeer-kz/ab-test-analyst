VERDICT: FIX THE TEST FIRST

**Short answer: the test data is broken — the control group is mostly missing in the second week — so the overall result can't be trusted as is. The part of the test that looks clean is encouraging, but fix/explain the problem before deciding.**

What's wrong:
- The split was supposed to be 50/50, but the file has 21,307 email vs 14,395 no-email customers (p ≈ 10^-295 — not chance).
- Day by day: Mar 2–8 is a clean ~50/50 split (12,153 vs 12,147). From Mar 9–15 the no-email group shrinks to ~20% of each day's sends (9,154 email vs only 2,248 no-email). About 7,000 control customers are missing from week 2.
- Sends were also ordered by customer type: week 1 went to lapsed customers (5–12 months since last purchase), week 2 to recent ones (1–4 months), who convert much more. Because control is missing mostly from week 2, the pooled control group is skewed toward lapsed, low-value customers. That alone makes the email look better than it is (raw comparison: 1.25% vs 0.47%).

What the clean part says (week 1, lapsed customers only, balanced on recency and history):
- Conversion: 1.00% with email vs 0.38% without, +0.62 pts (p < 0.0001). Visits and spend are also higher.
- Week 2 within-week numbers also favour the email (1.59% vs 0.93%), but there we have no idea *why* 80% of control is missing, so those remaining control customers may not be representative.

What to do:
1. Ask whoever ran the sends why control customers disappeared from Mar 9 onwards (logging/export bug, control customers accidentally mailed and dropped, a different targeting rule, etc.). If the missing records can be recovered, re-run the analysis — I'd then compare within each send day and combine.
2. If they can't be recovered, the week-1 result is solid evidence that the email works for lapsed customers, but it doesn't tell you about recent customers. Re-test on recent customers with a verified 50/50 split before sending to everyone.

Also not in the data: unsubscribe/complaint rates, which you'd want before mailing the full base.
