VERDICT: NOT ENOUGH EVIDENCE

Don't roll out gate 40 on this result. The "significant" moment you stopped on is what repeated checking produces, and once that is accounted for, the evidence that gate 40 is better isn't there.

**What the data shows (6,500 players over 4 days, analysed with the ab-test-analyst skill)**

| Metric | gate_30 | gate_40 | Change | Plain p | Peeking-proof p |
|---|---:|---:|---:|---:|---:|
| 1-day retention (primary) | 43.00% | 45.74% | +2.7 points (+6.4% relative, interval +0.7% to +12.3%) | 0.026 | **0.31** |
| 7-day retention | 18.23% | 19.60% | +7.5% relative (-2.8% to +18.9%) | 0.16 | - |
| Game rounds per player | 50.65 | 53.59 | +5.8% relative (-4.2% to +16.8%) | 0.26 | - |

**Why NOT ENOUGH EVIDENCE**

1. **Your stopping rule inflates false wins.** You checked about every 500 installs and planned to stop the first time the difference hit p < 0.05. A p-value of 0.05 means "a 5% false-alarm chance" only if you look once, at a sample size fixed in advance. Check ten-plus times and stop on the first good-looking moment, and the chance of a false "win" when nothing really changed rises to roughly 20% or more. The plain p = 0.026 here is the number at the exact moment you stopped, so it is not valid.
2. **The peeking-proof p-value is 0.31.** I used an "always-valid" p-value, which stays correct however often you looked and whenever you stopped. At 0.31 the result is fully consistent with gate 40 making no difference to 1-day retention. The cumulative table shows the lift moving around (+6.4%, +4.1%, +4.4%, +6.4%), and the plain p only crossed 0.05 on the last day.
3. **The test ran only 4 days.** Player behaviour differs by weekday and weekend, so a test should cover at least one full week. Also, the 7-day retention of players who installed in the last few days can't be fully known yet. Treat that row with caution.

The split itself was fine (49.45% / 50.55%, p = 0.37), so there's no sign of broken assignment.

**What to do next**
- Decide in advance the smallest 1-day retention lift worth acting on (for example, +1 or +2 points). You didn't give one, so I couldn't say whether this test was big enough. Then size the test for it (I can run a sample-size plan), and run it for whole weeks to the planned size without stopping early.
- If you want to keep watching a live dashboard, use the always-valid p-value as the stopping signal instead of the plain one. It allows checking as often as you like, but needs more players to reach a decision.
- Consider making 7-day retention the deciding metric, with 1-day retention as the early-warning check. Gate placement mostly affects whether players stick around longer, and 1-day retention can move differently.
