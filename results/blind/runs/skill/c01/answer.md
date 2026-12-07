VERDICT: DON'T SHIP

Keep the gate at level 30. Moving it to level 40 made 7-day retention worse, and the drop is too large to be chance.

**What the test shows (90,189 new players, analysed by the ab-test-analyst skill)**

| Metric | gate_30 (today) | gate_40 | Change | 95% interval | p |
|---|---:|---:|---:|---|---:|
| 7-day retention (primary) | 19.02% | 18.20% | -0.82 points (-4.3% relative) | -0.31 to -1.33 points (-1.7% to -6.9% relative) | 0.0016 |
| 1-day retention (guardrail) | 44.82% | 44.23% | -0.59 points (-1.3% relative) | -1.24 to +0.06 points (-2.7% to +0.1% relative) | 0.074 |
| Game rounds per player (secondary) | 52.46 | 51.30 | -2.2% | -6.9% to +2.7% | 0.38 |

**Why DON'T SHIP**

1. **Your main metric got worse.** About 0.8 fewer players out of every 100 came back on day 7 with gate_40. The whole 95% interval is below zero, so there is no plausible reading where gate 40 helps 7-day retention. The best case is a loss of about 0.3 points and the worst is about 1.3 points. You said half a point matters at your scale, and the most likely loss is bigger than that.
2. **1-day retention gives no support for the change either.** It is also slightly lower with gate_40 (-0.6 points). That drop is not statistically clear, but it points the same way.
3. **The test itself looks sound.** The split came out 49.56% / 50.44% (44,700 vs 45,489). That is within normal variation for a 50/50 split under the standard check (p = 0.0086, well above the 0.001 level that would flag a broken split). Every player id appears only once, so nobody was in both groups. You didn't look at results during the test, so the standard p-value applies. It stays significant under the stricter "peeking-proof" p-value too (0.042).

**Notes**
- Game rounds per player is very skewed (a few players play thousands of rounds), so treat that row as a rough indication only. It doesn't change the decision.
- The file has no install date, so I couldn't check whether the effect changed over time (for example, a novelty effect).
- Assumption: I treated your "half a point" as the smallest change worth detecting: 0.5 percentage points of 7-day retention.

**Next step:** keep gate 30 live. To test a different gate placement, try other levels (for example, earlier than 30) instead of 40.
