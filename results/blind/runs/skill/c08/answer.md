VERDICT: FIX THE TEST FIRST

Don't make a ship decision on this data yet. The two groups are not the same size in the way a 50/50
split should produce, and the data shows why. The gate_40 numbers look better, but they can't be trusted.

**What's wrong**

- **Broken split:** gate_30 has 44,700 players and gate_40 has 43,432 (50.72% / 49.28%). With 88,132 players,
  a 50/50 assignment would almost never miss by this much by chance (p < 0.0001, against a 0.001 threshold for a broken test).
  About 1,300 players are missing from gate_40.
- **Likely cause:** in gate_30, 1,937 players have 0 game rounds (installed, never played). In gate_40 there are
  **zero** such players. Both groups should have about the same share of players who never played. The
  version can't affect them, because they never reached a gate. So the warehouse pull, or a filter
  somewhere in the pipeline, seems to have dropped players with no rounds from gate_40 only. Those are exactly the
  players who are never retained.
- **Why that matters:** removing non-retained players from one group raises that group's retention.
  The tool's raw numbers show day-1 retention 44.82% (gate_30) vs 46.22% (gate_40), about +1.4 points. That
  "gain" is just what you'd expect from the dropped players, so it is not evidence that gate 40 helps. Day-7
  retention looks flat (19.02% vs 19.03%), and that number is just as unreliable.
- No user appears twice, and you didn't peek, so those are not the issue. The test itself was big enough: it had
  85% power to detect your 1-point change.

**What to do**

1. Find where the zero-round gate_40 installs went. Check the warehouse query and any filter on
   `sum_gamerounds`, any join to a gameplay events table, and whether gate_40 logs installs differently.
2. Re-pull the data with the same rules for both versions, so that zero-round players are included in both. Then
   check that the split is close to 50/50 again, and send it back. I'll rerun the analysis. Day-1 retention stays
   the deciding metric and day-7 retention the guardrail.
3. Don't fix it by deleting zero-round players from gate_30 to "balance" things. That only hides the problem
   and can bias the result in either direction.
