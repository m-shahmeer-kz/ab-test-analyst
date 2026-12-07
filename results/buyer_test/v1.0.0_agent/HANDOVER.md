# HANDOVER - shop checkout A/B test (ab-test-analyst skill)

## Session note
The session was **interrupted once** by a server restart, after answer.md had been written and while this file was still to be written. When I resumed, I checked /home/claude/buyer14/work/. answer.md (with both edits), customers.csv, prep/aggregate.py and the .abtest/ outputs from the final run were all there and consistent, so I did not rerun anything. I then wrote this file.

## Assumptions (the customer could not be asked)
- Planned split 50/50, control = "A - current checkout" (from the message).
- Primary metric = customer placed an order. Guardrail = refunds, where lower is better (from the message).
- MDE = +10% relative ("We'd be happy with a +10% lift").
- Peeking = yes (the dashboard was checked every Monday, and they want to stop early because B is ahead).
- No planned sample size was given. The planned duration was 4 weeks from 7 September.

## Commands, in order (cwd /home/claude/buyer14/work unless stated)
1. `find . -type f; cat ab-test-analyst/SKILL.md` (from /home/claude/buyer14)
2. `cat ab-test-analyst/references/data-formats.md; head -5 work/shop_checkout_test_export.csv; wc -l ...`
3. An inline Python profile of the CSV, to look at columns, distinct values, customers with several sessions or both groups, and dates.
4. `python3 -I ../ab-test-analyst/scripts/abtest.py --help`, `inspect --help`, and reading references/stats-guide.md.
5. `python3 -I ../ab-test-analyst/scripts/abtest.py inspect shop_checkout_test_export.csv --split 50/50 --primary order_placed --guardrail refunded --lower-is-better refunded --mde 0.10 --relative --peeking yes` (on the raw export)
6. `cat .abtest/spec.json && python3 -I ../ab-test-analyst/scripts/abtest.py run` (raw export: NOT ENOUGH EVIDENCE, +14.2%, always-valid p = 0.1994)
7. `cat .abtest/report.md`, and grep plus sed on scripts/abtest.py to read the number parsing, date parsing and duplicate handling.
8. An inline Python check of the date distribution and of how order, refund and order value fit together.
9. `python3 -I prep/aggregate.py shop_checkout_test_export.csv customers.csv` (data prep, see below)
10. `python3 -I ../ab-test-analyst/scripts/abtest.py inspect customers.csv --split 50/50 --primary order_placed --guardrail refunded --lower-is-better refunded --mde 0.10 --relative --peeking yes --unit-col customer_id --time-col first_session_start --control "A - current checkout" --drop-metric sessions --drop-metric orders`
11. `python3 -I ../ab-test-analyst/scripts/abtest.py run` (customer level, uncapped)
12. `sort ... customers.csv | head` to find the outlier, and reading results.json.
13. Editing spec.json with Python to set `"cap": 0.999` on order_value, then `abtest.py run` again. **This is the final result.**
14. grep and sed for the novelty check code and the trend values in results.json, plus the daily view in report.md.
15. `sed -n 590,640p scripts/abtest.py` to read how `drop-mixed` works.
16. `abtest.py plan --baseline-rate 0.0307 --mde 0.10 --relative --daily-traffic 2398` to estimate the remaining run time.
17. An inline Python count of refunds per ordering customer for each group.
18. Writing answer.md (two small edits to fix the run-time numbers), then this file after the restart.

Final outputs: `.abtest/spec.json`, `.abtest/report.md`, `.abtest/results.json` and `.abtest/plan.json` (all in work/).

## Data preparation and why
- **The export is one row per session (59,360 rows, 41,188 customers), but customers are the randomization unit.** Only 411 customers (1%) have both labels, so assignment is clearly sticky per customer. Analyzing sessions as independent rows is the wrong unit (stats-guide section 9). The data-formats guide says to aggregate event logs to one row per user.
- `prep/aggregate.py` writes `customers.csv` with one row per customer:
  - order_placed = any session with an order
  - refunded = any refunded session
  - order_value = the sum of their orders, after removing the "€" prefix
  - first_session_start, in ISO format
  - device of the first session
  - sessions and orders as counts, which I dropped as metrics
- Customers who saw both checkouts are written once per label, so the skill's own `drop-mixed` check detects and removes them. I did not drop them myself.
- `"cap": 0.999` on order_value, as the skill suggests for skewed data. One order of €12,480 in B made the metric's skewness 139. With the cap, 41 values above €144.6 were capped in both groups.

## Result
NOT ENOUGH EVIDENCE.
- Orders: 3.07% vs 3.46% of customers, +12.9% (95% CI +1.5% to +25.5%). The plain p = 0.025, but the always-valid p = 0.2035 because of peeking.
- Power at +10% is 42%. About 51.7k customers per group are needed (31,450 more), which is about 4 more weeks, or 7 whole weeks in total.
- Refunds: 0.16% vs 0.20% (+29.6%, CI −18% to +105%, p = 0.27).
- SRM OK (p = 0.19). No novelty trend (p = 0.75). 411 customers (1%) saw both versions and were removed.
- Running on the raw session file gave the same verdict.

## Problems and confusing moments with the skill and scripts
1. **The default duplicate handling silently gives the wrong analysis for session logs.** On the raw file, inspect detected `customer_id` as the unit and `run` kept only each customer's *first row*. Orders placed in later visits were thrown away (12,814 customers had several rows). This only shows up as an "info" line in the report. inspect never warns that the file looks like an event or session log that needs aggregating. Also, "first row" means first in file order, not earliest time. It only worked here because the export is sorted by time.
2. **order_value was silently dropped.** Values like "€39.03" aren't parsed (`to_float` doesn't strip currency symbols), so inspect classed the column as non-numeric and left it out. Nothing in inspect's printed summary says so; you only find out from spec.json. A European format like "€1.234,56" would also be misread.
3. **inspect profiles only the first 5,000 rows** (spec.json shows distinct = 5,000 for session_id and missing = 4,873 for order_value). The skill doesn't say this.
4. **The date format is guessed from the first value that parses.** dd/mm/yyyy comes before mm/dd/yyyy in the list and there's no ambiguity check, so a US-format file whose first dates have day ≤ 12 would be parsed wrongly without any warning. It was correct here (dd/mm).
5. **The skew warning still says "cap extreme values (set cap: 0.999)" after the cap has been applied**, at skewness 7.8. That's confusing: it reads as if the cap didn't take effect. Per-customer revenue with about 97% zeros is inherently skewed, so the suggestion doesn't help at that point.
6. **The "Users with several rows" info message is misleading after aggregation.** It said "411 users had more than one row; only their first row was used", but those 411 are the mixed users who were *removed*, not reduced to their first row.
7. **A novelty check that passes leaves no trace in report.md.** I had to read the code and results.json (`sequential.trend`) to confirm it ran.
8. `plan` writes `.abtest/plan.json` into the same folder as the analysis. That's harmless, but not mentioned. Its sample size (51,958) differs slightly from run's (51,707) because the baseline is rounded.
9. The "Not whole weeks" check reports 17 days, based on first exposure. Return visits run until 30 September, which isn't mentioned. That's fine, but it needs explaining.
10. SKILL.md doesn't say what to do with a session-level export in step 1 or 2. The aggregation advice is only in references/data-formats.md.

## Could not do
- I couldn't ask the customer anything. Every answer in "Assumptions" was inferred from the message.
- I couldn't verify whether the €12,480 order is genuine, or why 1% of customers saw both versions. Both are flagged in answer.md.
- I didn't find out whether a refund in this export can happen after the export date. If it can, the refund numbers for late customers are incomplete in both groups.
