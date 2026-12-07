VERDICT: NOT ENOUGH EVIDENCE

B is not proven better. The test is far too small to tell whether B makes 5% more per visitor, so I would not
switch on this result.

**Why**

- **Revenue per visitor:** A €4.92, B €5.98, so B is +21.6% on paper. But the 95% interval runs from **-10.8% to
  +65.8%** (p = 0.23). The real effect could be a loss, no change or a big gain, and this test can't tell which.
- **A few big orders drive the result:** about 6.4% of visitors buy, and the typical order is around €40. But a
  handful of furniture orders (up to about €2,400) move the averages a lot. Revenue is very skewed (skewness
  26.7). When I capped the 11 largest orders at €604.70, with the same cap for both versions, B's lead fell to **+10.1%
  (interval -12.1% to +37.9%, p = 0.40)**. Much of the apparent lead comes from a few large purchases.
- **Your 5% threshold needs a much bigger test:** with about 6,000 visitors per version, the test had only about 5%
  power to detect a +5% gain. Detecting it reliably would take roughly **240,000-370,000 visitors per version**. That's
  hundreds of thousands more than you have, which for a small shop would mean many months or years of traffic.
- **The test itself was fine:** the 50/50 split held (5,967 vs 6,033, p = 0.55), there are no duplicate
  visitors, it ran exactly 3 whole weeks, and you only looked at the end.

**What to do**

- Pick the version you prefer for other reasons (looks, ease of updating, mobile experience). The data
  doesn't show a meaningful difference either way, and it doesn't show B is worse.
- If you want a test that can answer the question, use a metric that is less driven by rare big orders. For example,
  **conversion rate** (did the visitor buy?) or revenue with very large orders capped. Decide on that metric before
  the test starts. Even then, a 5% change is hard to detect at your traffic. A larger change in the page is more realistic to test.
