# Notes c07-c12 (skill: ab-test-analyst 1.0.0)

`S=/home/claude/blind14/skill_v100/ab-test-analyst/scripts/abtest.py`. Every command was run inside the case folder.

## c07 - newsletter subject lines (summary numbers, 3 arms) -> SHIP (B)
Commands:
- `python3 $S quick --group A:615:15000 --group B:785:15000 --group C:627:15000 --split 33.33/33.33/33.34 --peeking no`
- `python3 $S quick ... --split 1/1/1 --peeking no` (to check that the split syntax works)
- `python3 $S quick --group A:53:15000 --group B:49:15000 --group C:43:15000 --split 1/1/1 --peeking no` (unsubscribes as a pseudo-conversion, to get a guardrail test)
- Wrote `summary.csv` (variant,users,clicks,unsubscribes), then `python3 $S inspect summary.csv --split 1/1/1 --control A --primary clicks --guardrail unsubscribes --lower-is-better unsubscribes --peeking no` and `python3 $S run` (this is the final .abtest/)
Problems:
- BUG: with summary format, inspect keeps only ONE count column. `--guardrail unsubscribes --lower-is-better unsubscribes` was silently ignored: no warning, and it is missing from spec.json and the report. Users reading the report would think the guardrail passed.
- `quick` has no guardrail option. The only way to test a guardrail was to run quick a second time with the guardrail as the "conversion". That run labels it "good = increase" and the verdict line says "NOT ENOUGH EVIDENCE ... no version is proven better", which reads wrongly for a lower-is-better metric. I used only the lift/CI/p numbers from that run.
- SKILL.md says nothing on how to handle a guardrail with summary-only data.

## c08 - Cookie Cats gate_30 vs gate_40 -> FIX THE TEST FIRST
Commands:
- `python3 $S inspect data.csv --split 50/50 --control gate_30 --primary retention_1 --guardrail retention_7 --mde 0.01 --peeking no`
- `python3 $S run`
- Ad-hoc python check: duplicates (0), and per group the count of players with `sum_gamerounds == 0` (gate_30 1,937, gate_40 0)
Problems:
- The SRM detection is correct (50.72/49.28, p<0.0001). The skill gives no help finding the cause. Here the cause was visible in the data (all zero-round players missing from gate_40 only), but I had to find it by hand. A check for "the minimum/zero-count share of a metric differs between groups" would help.
- In spec.json, `columns.userid.distinct` shows 5000. That looks like a capped count, not the real number (88,132 unique), and it is misleading if someone reads the spec.
- Minor: `--mde 0.01` without `--relative` was correctly read as 1 percentage point. SKILL.md only shows relative examples.

## c09 - lamp shop revenue per visitor -> NOT ENOUGH EVIDENCE
Commands:
- `python3 $S inspect data.csv --split 50/50 --control A --primary revenue_eur --mde 0.05 --relative --peeking no`
- `python3 $S run` (uncapped; report saved as .abtest/report_uncapped.md)
- Edited .abtest/spec.json to set `"cap": 0.999` on revenue_eur (as the skill suggests), then `python3 $S run` again (final report)
- Ad-hoc python: duplicates (0), buyers per group, largest orders, median order value
Problems:
- After capping, the skew warning still says "...or cap extreme values (set "cap": 0.999 ...)", even though the cap is already applied. It should note that the metric is capped.
- SKILL.md does not say which result (capped or uncapped) to quote as the main result. I reported both. Both gave the same verdict.

## c10 - Hillstrom 3-arm email (Mens / Womens / No E-Mail) -> SHIP (Mens E-Mail)
Commands:
- `python3 $S inspect data.csv --split 1/1/1 --control "No E-Mail" --primary conversion --peeking no` -> ERROR, group column not found
- `python3 $S inspect data.csv --variant-col segment --split 1/1/1 --control "No E-Mail" --primary conversion --peeking no`, then `run` (used as a covariate balance check, because the pre-treatment columns were treated as metrics)
- `python3 $S inspect data.csv --variant-col segment --split 1/1/1 --control "No E-Mail" --primary conversion --peeking no --drop-metric recency --drop-metric history --drop-metric mens --drop-metric womens --drop-metric newbie --segments history_segment,zip_code,channel`, then `python3 $S run` (final)
- Ad-hoc python counts per group, then in `c10/mvw/`: `python3 $S quick --group "Womens E-Mail:189:21387" --group "Mens E-Mail:267:21307" --split 50/50 --peeking no` for the direct Mens vs Womens comparison (a first attempt used a mistyped 266; corrected to 267)
Problems:
- Group column named `segment` is not auto-detected.
- Pre-treatment covariates (recency, history, mens, womens, newbie) were auto-detected as secondary outcome metrics with "good = increase". This inflates the Holm family and would be misleading in the report. It needed 5 `--drop-metric` flags. Auto-detecting them as balance checks would be better.
- The skew warning for `spend` is printed twice (once per treatment arm) in the verdict notes, the warnings and the Checks table.
- With several treatment arms, the tool only compares each arm with the control. It never compares the treatments with each other, though "which one" is the user's question. I had to use `quick` on a pair, which is outside the Holm family.

## c11 - Mens email vs no email, sends spread over 2 weeks -> FIX THE TEST FIRST
Commands:
- `python3 $S inspect data.csv --split 50/50 --control "No E-Mail" --primary conversion --peeking no` -> ERROR, group column not found
- `python3 $S inspect data.csv --variant-col segment --split 50/50 --control "No E-Mail" --primary conversion --peeking no --drop-metric recency --drop-metric history --drop-metric mens --drop-metric womens --drop-metric newbie --segments history_segment,zip_code,channel`, then `python3 $S run` (final)
- Probe without `--split` in a temp subfolder (deleted afterwards): same FIX verdict, because the split is assumed equal
- Ad-hoc python: per-day split (50/50 for 2-8 Mar, about 20/80 from 9 Mar), per-week covariate balance and conversion
Problems:
- Design conflict: the skill has a changing-split (Simpson) correction, but any split change also makes the overall SRM vs the planned split fail. So SRM -> FIX THE TEST FIRST always wins, and the day-by-day result never reaches the verdict. The skill cannot tell "allocation deliberately changed" from "users lost". SKILL.md gives no guidance on this case. I kept the skill's FIX verdict and reported the stratified estimate as conditional.
- The per-segment SRM checks (13 warnings) are tested against the planned 50/50. Here they are all side effects of the time-based allocation change. The history_segment gradient (25.8/74.2 for $1,000+) comes from week-2 customers having higher spend history. The text "assignment or logging may be broken for this segment" is misleading. It would be better to test segments against the overall observed split, or within day.
- The "Split was off on some days" message suggests "deployments or bot traffic". The more useful observation is that the split changed on one specific date (9 March) and stayed changed.
- Group column `segment` not auto-detected. Covariates detected as metrics (same as c10).

## c12 - SaaS onboarding -> DON'T SHIP
Commands:
- `python3 $S inspect data.csv --split 50/50 --control old_onboarding --primary activated_7d --mde 0.02 --peeking no` -> ERROR, group column not found
- `python3 $S inspect data.csv --variant-col onboarding --split 50/50 --control old_onboarding --primary activated_7d --mde 0.02 --peeking no`, then `python3 $S run`
- Ad-hoc python: activation by sign-up day per group (to check 7-day censoring at the end and consistency), duplicates (0)
Problems:
- Group column `onboarding` not auto-detected (third case where `--variant-col` was needed). The detection seems to rely on a fixed name list. Falling back to "the only low-cardinality text column whose values look like arm names" would fix c10, c11 and c12.
- No novelty line appears in the report, although a time column exists. It's unclear whether the check ran and passed silently or was skipped. A "Novelty: OK" row would make that visible.
- The skill does not warn that a "within 7 days" metric needs every unit to have 7 days of follow-up (sign-ups in the last 7 days). I checked it by hand here, and there was no visible censoring.
