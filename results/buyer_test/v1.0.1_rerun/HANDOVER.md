# HANDOVER - shop checkout A/B test (A current vs B one-page)

## Commands run (in order, all from /home/claude/buyer14b/work/)

1. `ls -R ab-test-analyst work` and `cat ab-test-analyst/SKILL.md`, `references/data-formats.md`, `references/stats-guide.md` (reading).
2. `head -5 shop_checkout_test_export.csv; wc -l ...` (check the format: `;`-separated, dd/mm/yyyy dates, one row per session, `yes/no` orders, `€` values, `0/1` refunds).
3. `python3 -I ../ab-test-analyst/scripts/abtest.py inspect shop_checkout_test_export.csv --split 50/50 --primary order_placed --guardrail refunded --lower-is-better refunded --mde 0.10 --relative --peeking yes`
4. `cat .abtest/spec.json; python3 -I ../ab-test-analyst/scripts/abtest.py run` -> **NOT ENOUGH EVIDENCE**
5. `cat .abtest/report.md`
6. Read-only checks of the raw CSV with small inline Python scripts (value counts, value formats, date range, duplicate session ids, the extreme order, per-customer recount). These were for checking only. Nothing was fed back into the skill.
7. `sed -n` on `scripts/abtest.py` (to_float, time parsing, load_units) to understand the "empty rows" note and the date range of the daily table.
8. `cp -r .abtest .abtest_main` (keep the main run's report before re-running).
9. `python3 -I ../ab-test-analyst/scripts/abtest.py plan --baseline-rate 0.0307 --mde 0.10 --relative --daily-traffic 2400` (how long the test must run. 2,400 = new customers per day measured from the export).
10. `python3 -I ../ab-test-analyst/scripts/abtest.py inspect ... (same flags) --cap order_value:0.999` then `run` (a sensitivity check for the secondary revenue metric only. Same verdict).

Outputs: main report `work/.abtest_main/report.md` and `results.json` (uncapped run). `work/.abtest/` holds the capped re-run, which overwrote the first one, and `plan.json`.

## Assumptions (customer not available)

- Split 50/50, control = A (from the message).
- Primary = `order_placed` ("whether more customers place an order"). Guardrail = `refunded`, lower is better. MDE = +10% relative ("happy with +10%").
- Peeking = **yes**. They checked every Monday and want to stop early because B looks good.
- Planned end = 4 weeks from 7 Sep (4 Oct). The skill has no flag for the planned end date or planned sample size. `planned_n_per_group` stayed null.
- Randomization unit = customer (`customer_id`). The skill detected this and aggregated sessions to customers.

## Data preparation

None. The skill read the file directly: `;` delimiter, `yes/no`, `€1,234.56` and dd/mm/yyyy dates were all handled. I did not modify the CSV.

## Problems, confusing moments, observations about the skill

1. **Misleading "Empty metric values" note.** The report says "order_value: 27,452 **rows** were empty and counted as 0". The raw file has **58,017** empty `order_value` rows. 27,452 is a count of *customers after aggregation*. Customers with several rows get their summed value written as `"0.0"`, so they don't count as empty. The number and the word "rows" are wrong and confusing. The analysis is unaffected (empty = no order = 0 is correct here).
2. **inspect's column profile is from a sample** (`session_id distinct: 5000`, `order_value missing: 4890`), which isn't stated anywhere. It's harmless, but it looks wrong next to 59,360 rows.
3. **Daily table ends on 23 Sep although the file has sessions to 30 Sep.** This is correct behaviour, not a bug. Days are the customer's *first* session, and no new customers appear after 23 Sep (only 1,100 return visits from 24-30 Sep). The skill doesn't say this, and "data covers 17 days" could mislead someone who sees later dates in the file. My reading: new customers stopped entering the test after 23 Sep, or the export only includes customers first seen by then. I could not ask which.
4. **One extreme order (€12,480, B, 7 Sep)** made `order_value` skewness 139 and showed B +44.6% on revenue (not significant). The skill warned correctly and suggested `--cap`. Capping at 99.9% gives +11.0% (CI -1.7% to +25.5%). Because `--cap` is an inspect flag, re-running inspect overwrites spec.json and the run overwrites the report. To keep both I had to copy `.abtest` by hand.
5. **`plan` vs `run` sample size differ slightly** (51,958 vs 51,707 per group) because I passed a rounded baseline (0.0307) to `plan`. That's not a bug. I quoted the `run` number to the customer.
6. **The planned sample size or end date can't be given.** SKILL.md step 1 asks for "the planned sample size or end date", but neither `inspect` nor spec.json has a documented flag for it (`planned_n_per_group` exists in spec.json but isn't documented). I left it null.
7. **The refund guardrail is measured per customer (any refund), not per order.** That's fine as the skill's default. I also checked per ordering customer myself (A 5.2%, B 5.9%), which matches the same picture. Refunds lag behind orders, and the skill has no notion of refund maturity, so I flagged it in the answer by hand.
8. The customer's claim that "B was ahead the whole time" is contradicted by the skill's cumulative daily table (B behind on 8-10 Sep). I used this in the answer.

## What I could not do

- Ask the customer whether new-customer entry stopped on 23 Sep, whether the €12,480 order is genuine, or why 411 customers saw both versions.
- Judge refund maturity: there's no refund date in the export.
- Give an always-valid sample size plan. `plan` is fixed-horizon, and with continued peeking the required size is larger than 51,700 per group.
