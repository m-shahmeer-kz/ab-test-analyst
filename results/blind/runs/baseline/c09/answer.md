VERDICT: NOT ENOUGH EVIDENCE

**Short answer: B's average is higher, but the difference is well within what chance plus a handful of big furniture orders can produce. I can't tell you B is better, and I certainly can't confirm the +5% you want.**

Data checks: 12,000 visitors (5,967 A / 6,033 B — consistent with a 50/50 split), no duplicates, no missing or negative values, daily traffic balanced over the three weeks (Nov 2–22). The data looks clean.

Results:

| | Visitors | Buyers (conv. rate) | Revenue/visitor | Median order |
|---|---|---|---|---|
| A | 5,967 | 379 (6.35%) | €4.92 | €42 |
| B | 6,033 | 392 (6.50%) | €5.98 | €41 |

- Revenue per visitor is +€1.06 (+22%) for B, but the 95% CI is **−€0.67 to +€2.79** per visitor (roughly −10% to +65% relative); p ≈ 0.23. A bootstrap gives the same picture.
- The gap is driven by a few large orders: the two biggest orders in the test (€2,008 and €2,388) both happened to land in B. Capping orders at €1,000 shrinks the lift to +14% (p ≈ 0.32); at €500, +9% (p ≈ 0.43).
- Conversion rate (6.35% vs 6.50%) and typical order size (median ~€41–42) are essentially identical — no sign that B changes how people buy everyday items.

Why this is hard: with revenue this spiky (most visitors €0, a few €1,000+), detecting a 5% change in revenue per visitor reliably would need on the order of 600,000 visitors per version — far beyond what a three-week test at your traffic can deliver.

Suggestions:
- If B is cheap to keep and you like it, switching is a judgement call — the data doesn't show it's worse — but don't expect a proven 5% gain.
- For future tests, judge on metrics that are less dominated by rare big tickets: conversion rate, add-to-cart rate, or revenue with large orders capped (e.g. at €500). These can detect real changes with your traffic.
