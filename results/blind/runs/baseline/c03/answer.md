VERDICT: FIX THE TEST FIRST

Short answer: I can't say whether the widget is better, because the export shows the split itself is broken.

**What's wrong**
- The file has 10,000 rows but only 6,324 distinct users. Some users show up as many as 6 times.
- **1,541 users (about 24% of all users) appear in both control and variant.** In a working 50/50 test, each user stays in one group for the whole test. These people saw both pages, so their revenue can't be credited to either one. It also means the tool may be assigning per visit or session instead of per user, or the export is mixing things up. Either way, the "control vs variant" comparison isn't clean.
- Revenue is very spread out: one control row of $196 makes up about 30% of all control revenue. Results built on so few buyers (about 1.5% of rows) can swing a lot from a single order.

**What the numbers say anyway (for information only, not a decision)**
- Raw rows: control $0.129 vs variant $0.070 revenue per row.
- Keeping only users who stayed in one group (2,390 control, 2,393 variant; revenue summed per user): control $0.197 vs variant $0.075 per user. The difference is not significant (Welch t-test p = 0.16, Mann-Whitney p = 0.21) and stays non-significant without the $196 order.
- So there's no sign the widget helps, and the leftover "clean" users aren't a random sample either.

**What to do**
1. Check how the tool assigns users. Assignment should be sticky per user (for example, a hashed user ID or cookie), so a user can never be in both groups.
2. Make sure the export has one row per user, with revenue summed over the whole test period.
3. Rerun the test, and check the per-user split is about 50/50 before reading any results. Revenue per user is very noisy with about 1.5% buyers, so plan a large enough sample. Also decide up front how to handle extreme orders (for example, capping at the 99th percentile).

Until then, keep the current page. There's no evidence the widget earns more.
