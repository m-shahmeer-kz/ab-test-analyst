# Notes: ab-test-analyst skill v1.0.0 on cases c01-c06

`S=/home/claude/blind14/skill_v100/ab-test-analyst/scripts/abtest.py`. Every command was run inside its case folder. I also ran small inline `python3 -c` checks (duplicates, absolute point differences and intervals, covariate balance) to verify the tool's output. They are listed per case.

## c01 - Cookie Cats, gate 30 vs 40, 7-day retention: DON'T SHIP
Commands:
- `python3 $S inspect data.csv --split 50/50 --control gate_30 --primary retention_7 --guardrail retention_1 --mde 0.005 --peeking no`
- `python3 $S run`
- Inline check: userid uniqueness (90,189 unique), absolute differences in points with an unpooled CI.

Problems:
- The report gives only *relative* lifts. The customer talks in points ("half a point"), so I had to compute absolute point differences and CIs by hand. Suggestion: show the absolute difference too.
- `spec.json` "columns.userid.distinct" says 5000 for 90k unique ids. This looks like a capped counter. It is harmless but misleading.
- The skewness warning quotes the control's skewness (163.7, driven by one extreme player). The treatment skewness is 6.0. The message doesn't say which group it refers to.
- SRM p = 0.0086 passes (threshold 0.001) and is reported as "fine". That is OK, but a note such as "borderline" might help.

## c02 - one-page checkout, guardrail support contacts: DON'T SHIP (guardrail trade-off)
Commands:
- `python3 $S inspect data.csv --split 50/50 --control control --primary purchased --guardrail contacted_support --lower-is-better contacted_support --mde 0.005 --peeking no`
- `python3 $S run`
- Inline check: absolute differences, and support-contact rate split by purchased / not purchased.

Problems:
- None blocking. Column detection was correct, including the time column, the 14-day duration and the direction of the guardrail.
- No absolute differences again (MDE was given in points: +0.5 pt). The tool does not compare the CI lower bound (+0.27 pt) with the MDE in the verdict text. I added that by hand.
- The verdict label "DON'T SHIP" plus "trade-off for the team to decide" is consistent with SKILL.md.

## c03 - recommendation widget, revenue per user: FIX THE TEST FIRST
Commands:
- `python3 $S inspect data.csv --split 50/50 --control control --primary REVENUE --peeking no`
- `python3 $S run`
- Inline check: 10,000 rows / 6,324 users, 1,541 in both groups, rows per user, revenue distribution.

Problems:
- With `duplicates: drop-mixed`, the tool keeps only the *first row* per user for users with several rows in the same group (2,660 users). For a revenue metric where the rows are visits or events, the correct per-user value is the *sum*. Neither option (`drop-mixed` = first row, `keep-all` = rows as units) aggregates. SKILL.md and data-formats.md say to aggregate first, but `inspect` doesn't warn that a revenue metric is being truncated to the first row.
- With no MDE, "tau = 5% of control mean" was used for the always-valid p. That is fine, but nothing tells the user that power was not computed.

## c04 - Cookie Cats, 1-day retention, peeking and stopping at significance: NOT ENOUGH EVIDENCE
Commands:
- `python3 $S inspect data.csv --split 50/50 --control gate_30 --primary retention_1 --peeking yes`
- `python3 $S run`

Problems:
- No MDE was given in the brief, so I did not invent one. The tool says it cannot judge power. That is correct.
- The "p (adjusted)" column for the primary metric silently shows the always-valid p (0.3125), not a Holm-adjusted plain p. Secondary metrics show Holm-adjusted plain p's (0.3199). Mixing the two in one unlabelled column is confusing.
- `--planned-n` was not used: the customer had no fixed sample size, only "stop at significance".
- The warning for less than a week (4 days) worked.

## c05 - display ads vs PSA holdout (96/4): SHIP
Commands:
- `python3 $S inspect data.csv --split 4/96 --control psa --primary converted --peeking no` (first try)
- `python3 $S inspect data.csv --split 4/96 --control psa --primary converted --peeking no --drop-metric "" --drop-metric "total ads" --drop-metric "most ads hour" --segments ""`
- `python3 $S run`
- Inline check: user-id uniqueness, absolute CI, mean and median "total ads" per group (balanced: 24.8 vs 24.8).

Problems:
- **Wrong detection:** the unnamed pandas index column (header "") was detected as a continuous *metric* with an empty name (`Metric : continuous`). It should be skipped as a row index. Dropping it needed `--drop-metric ""`, which is not documented.
- "total ads" and "most ads hour" (exposure descriptors, partly post-treatment) were detected as outcome metrics. "most ads day" was detected as a segment. Post-treatment or exposure columns shouldn't be outcomes or segments by default. A heuristic or a CONFIRM line would help.
- The "Users who saw more than one version" check didn't run or report anything (ids were unique). That is fine, but the report doesn't state that the check passed.

## c06 - Hillstrom-style women's email vs no email: FIX THE TEST FIRST
Commands:
- `python3 $S inspect data.csv --split 50/50 --control "No E-Mail" --primary visit --mde 0.01 --peeking no` failed with "could not find the column with the group/variant".
- `python3 $S inspect data.csv --variant-col segment --split 50/50 --control "No E-Mail" --primary visit --mde 0.01 --peeking no`
- `python3 $S inspect data.csv --variant-col segment --split 50/50 --control "No E-Mail" --primary visit --mde 0.01 --peeking no --drop-metric recency --drop-metric history --drop-metric mens --drop-metric womens --drop-metric newbie`
- `python3 $S run`
- Inline checks: group counts, group balance per covariate, the structure of duplicate customer rows (3,196 customers each appear exactly twice, once per group, with identical profile and identical outcomes).

Problems:
- **Detection failure:** a group column named `segment` (2 values) was not found automatically, so `--variant-col` was needed. The error message is clear, though.
- **Wrong detection:** pre-treatment customer attributes (`recency`, `history`, `mens`, `womens`, `newbie`) were detected as outcome *metrics*, with Holm correction applied over them. They should be covariates or segments. `history` / `recency` could be offered for CUPED-like adjustment, but `--covariate` expects the same metric measured before the test.
- After dropping those, they no longer appear as segments either (only `history_segment`, `zip_code` and `channel` remained as segments, which is fine).
- The SRM per segment produced 10 near-identical WARNING lines, which made the report noisy. The tool could summarise these as "imbalance is uniform across segments".
- (Side note, not a skill issue: `cut -d,` on this CSV miscounted because some values contain quoted commas, e.g. "6) $750 - $1,000". The skill's parser handled it correctly.)

## General
- SKILL.md says to ask the user several questions (split, MDE, peeking). The customers couldn't answer, so I took the answers from the briefs and stated the assumptions in each answer.md.
- The tool never reports absolute (percentage-point) differences, though briefs often state MDEs in points (c01, c02, c06).
- `inspect` is fast (588k rows in about 0.7 s) and the verdict logic matched SKILL.md in all six cases.
