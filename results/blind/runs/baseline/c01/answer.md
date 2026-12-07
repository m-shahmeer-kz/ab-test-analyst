VERDICT: DON'T SHIP

Short answer: keep the gate at level 30. Moving it to level 40 made 7-day retention worse, and the drop is clearly bigger than random noise.

**What I checked first**
- 90,189 players, one row each, no duplicate IDs, no missing values.
- Split: 44,700 (gate_30) vs 45,489 (gate_40). That's 49.6% / 50.4%. A split this uneven would happen by chance only about 1 time in 115 (p = 0.009). That's worth a quick look at your assignment logging. But the imbalance is small (under 1 point), spread evenly over the user-ID range, and doesn't come from one kind of player (for example, people who never played). It is below the usual "the split is broken" level (p < 0.001), so I don't think it changes the result.
- One oddity: 29 players are marked retained at day 7 with 0 game rounds. That's too few to matter.

**Results**

| Metric | gate_30 (current) | gate_40 | Difference (40 − 30) | 95% CI | p-value |
|---|---|---|---|---|---|
| 7-day retention (primary) | 19.02% | 18.20% | **−0.82 pts** | −1.33 to −0.31 pts | 0.002 |
| 1-day retention (guardrail) | 44.82% | 44.23% | −0.59 pts | −1.24 to +0.06 pts | 0.07 |

- **7-day retention:** gate_40 loses about 0.8 points, which is roughly 4% of your 7-day retained players. The whole confidence interval is below zero, so a real gain is very unlikely. You said even half a point matters at your scale, and this is a loss of that size or more.
- **1-day retention:** also slightly lower for gate_40. That isn't statistically significant on its own, but it points the same way. Nothing suggests gate_40 helps early engagement.
- Leaving out players who never played a round gives the same picture (19.8% vs 19.0% at day 7).

**Assumptions:** one row per player, assigned at install. You looked only at the end, so a standard two-proportion test is valid.

**Recommendation:** don't move the gate to 40. If you want to keep exploring, testing an earlier gate (below 30) fits this data better than a later one.
