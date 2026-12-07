VERDICT: FIX THE TEST FIRST

**Short answer: don't act on this export — the data is broken in a way that biases the result in favour of gate_40. When the bias is removed, gate_40 does not look better and actually hurts 7-day retention.**

What I found:

1. **Sample ratio mismatch.** Assignment was 50/50, but the file has 44,700 gate_30 players vs 43,432 gate_40 (p ≈ 0.00002 for a 50/50 split). Something removed ~1,300 players from one arm.
2. **The missing players are exactly the zero-activity installs, and only from gate_40.** 1,937 gate_30 players (4.3%) have `sum_gamerounds = 0`; gate_40 has **zero** such players (its minimum is 1). There's no way random assignment produces that — some filter in the warehouse pull (or event logging for gate_40) dropped players who never played a round, in one arm only.
3. **Why it matters:** players with 0 rounds almost never return (2.1% day-1, 0.8% day-7 retention). Removing them from only gate_40 mechanically inflates gate_40's retention.

Numbers as exported (biased):
- Day-1 retention: gate_30 44.8% vs gate_40 46.2% (+1.4 pts, p ≈ 0.00003) — this is the "win" you'd see, and it's an artifact.
- Day-7 retention: 19.0% vs 19.0%.

Like-for-like (excluding 0-round players from both arms, the closest fair comparison available):
- Day-1: gate_30 46.8% vs gate_40 46.2% (−0.5 pts, p ≈ 0.11) — no gain, certainly not the +1 pt you need.
- Day-7 (guardrail): gate_30 19.8% vs gate_40 19.0% (**−0.8 pts, p ≈ 0.003**) — the guardrail is breached.
- Even after this, the arm sizes are still slightly off (42,763 vs 43,432, p ≈ 0.02), so I can't be sure the filtering is the only problem.

What to do:
- Find out why 0-round installs are missing from gate_40 (warehouse query filter, event logging difference, a join on gameplay events, etc.) and re-pull the full assigned population for both arms.
- Re-run the analysis on the complete data. Based on the like-for-like comparison, I'd expect the answer to be "don't ship gate 40" (no day-1 gain and a likely day-7 drop), but that should be confirmed on clean data.
