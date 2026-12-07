# A/B Test & Experiment Analyst

**Ship it, or not enough evidence?** A paid AI-agent skill (Claude Code, Codex, Cursor, Gemini CLI) that analyzes A/B tests the way an
experienced data scientist would: it checks the test is valid before it says who won, then gives one plain verdict:
**SHIP**, **DON'T SHIP**, **NOT ENOUGH EVIDENCE** or **FIX THE TEST FIRST**.

**[Get it on Agensi ($12)](https://www.agensi.io/skills/a-b-test-experiment-analyst-ship-it-or-not-enough-evidenc)** · **[Results page](https://m-shahmeer-kz.github.io/ab-test-analyst/)**

This repository is the public showcase: true results, the blind test, example reports. The skill itself is sold on Agensi.

## What it checks

- **Broken traffic split** (sample ratio mismatch), overall, per day and per segment
- **Users in both groups**, and group labels that disagree with the version actually served
- **Peeking and early stopping**: always-valid p-values (mixture sequential test) stay honest however often you looked
- **Power and sample size**: was the test big enough for the smallest effect you care about? How many more users?
- **Skewed revenue** (Kohavi's 355 x skewness^2 rule), with capping
- **Split changed mid-test** (Simpson's paradox): day-by-day comparison
- **Fading effect** (novelty), **guardrail metrics**, **several groups / metrics / segments** (Holm correction), **CUPED**
- Plans tests before they start: users and whole weeks needed, more if you will peek

## True results

| Test | Result |
|---|---|
| Blind test, 12 sealed cases (real, planted and simulated A/B tests), frozen v1.0.0 | **12/12** correct verdicts, **0** false wins (agent without the skill: 11/12, 1 false win) |
| Daily peeking, 4,000 simulated tests with no effect | false wins **21.3%** with plain p-values → **0.45%** with the skill |
| Split ramped 10% → 50% while conversion fell, no effect | false differences **100%** pooled → **5.4%** day-by-day |
| Real +10% lift at the planned sample size | **80.5%** found (planned 80%); 95% intervals cover the truth 94.7-94.9% |
| Buyer test: messy shop export (visits, € amounts, peeking boss) | 8/8 expectations; v1.0.0 needed 2 agent workarounds, fixed in 1.0.1 (rerun 8/8, not blind) |
| Real Udacity landing-page test, 294,478 rows | 3,893 wrong-page users and 1,895 in both groups found and removed; NOT ENOUGH EVIDENCE |

Honest notes: a careful agent without the skill already got 11/12. With v1.0.0 the agents had to name the group column by hand in 4
cases and drop pre-test columns in 4; those fixes are in v1.0.3 and are not blind-tested. All details: [`results/blind/RESULTS.md`](results/blind/RESULTS.md).

## Folders

- `results/blind/` - protocol, briefs, sealed labels and selection log (dataset URLs), every answer from both arms, scoring script, score
- `results/simulations.json` - calibration simulations
- `results/buyer_test/` - brief, expectations written first, data generator, both agent runs with their hand-over notes
- `results/freeze/` - file hashes of every frozen version
- `examples/` - real reports made by the skill (Udacity landing page test, shop checkout test)
- `docs/` - the results page (built from `results/` by `docs/build.py`)

Made by [Muhammad Shahmeer](https://m-shahmeer-kz.github.io/) · Data Science MSc, University of Naples Federico II.
Public datasets belong to their authors and are linked, not copied. © 2026, all rights reserved.
