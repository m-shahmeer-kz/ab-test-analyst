# Selection log (sealed)

Build: `python3 -I sealed/analysis/build_cases.py` -> `python3 -I sealed/analysis/labels.py` (writes `analysis/label_numbers.json`) -> `python3 -I sealed/analysis/write_labels.py` (asserts every verdict rule, writes `labels.json`).
Raw downloads kept untouched in `/home/claude/blind14/raw/`.

## Sources (exact URLs, sha256 of the file used)

| dataset | URL | sha256 |
|---|---|---|
| Cookie Cats (90,189 rows) | https://raw.githubusercontent.com/abusel9/Cookie_Cats_AB_Analysis/HEAD/cookie_cats.csv | 5ab54d76...c46bd |
| marketing_AB (588,101 rows, git-lfs) | https://media.githubusercontent.com/media/minitower/skillfactory_master_degree/HEAD/Внедрение%20моделей%20ML/data/marketing_AB.csv (URL-encoded in download) | de6ce8de...7f2 |
| AB_Test_Results (10,000 rows) | https://raw.githubusercontent.com/opseoul/AB-Test-Analysis/HEAD/AB_Test_Results.csv | ce0f06c1...d035e |
| Hillstrom MineThatData 2008 (64,000 rows, zipped git-lfs) | https://media.githubusercontent.com/media/jroessler/autoum/HEAD/autoum/datasets/data/hillstrom.csv.zip | csv 0e589332...aece |

Rejected: Laurenaylinb cookie_cats.csv and Maxmelon326 marketing_AB.csv (100/6,000-row non-original toy versions); WA_Marketing-Campaign.csv (store-level, cluster-randomised, verdict depends on market adjustment: too ambiguous); ab_data.csv excluded per instructions.

## Cases

| case | type | what was done | verdict |
|---|---|---|---|
| c01 | real | Cookie Cats byte-identical. gate_30 44,700 / gate_40 45,489 (SRM p=0.0086 > 0.001). retention_7 19.02% vs 18.20%, z=-3.16, p=0.0016. retention_1 p=0.074. | DON'T SHIP |
| c02 | simulated, seed 20261202 | 40,000 users, 50/50. True purchase 5.0%->5.8%, support contact 2.0%->3.1%. Observed purchase p=0.0016 (better), support p=5e-14 (worse). | DON'T SHIP |
| c03 | real | AB_Test_Results byte-identical. 1,541 of 6,324 users (24.4%) in both variants. | FIX THE TEST FIRST |
| c04 | planted (peeking) | Cookie Cats rows permuted with seed 33 (seed found by scanning 0-399 for a run where gate_40 crosses z>1.96 on retention_1 at looks every 500 from 2,000), first crossing at look 10 = 6,500 players; data truncated there; install_time added (seed 3301, 3.2 days, ordered). Final z=2.22, p=0.026; Pocock(K=10) nominal 0.0106, Bonferroni 0.005, mSPRT (normal mixture tau=0.02) always-valid p=0.32. Full population is actually -0.6 pt. | NOT ENOUGH EVIDENCE |
| c05 | real | marketing_AB byte-identical. ad 564,577 / psa 23,524 vs 96/4 p=0.9998. Conversion 2.555% vs 1.785%, z=7.37, p=1.7e-13. | SHIP |
| c06 | planted (contamination) | Hillstrom Womens+No E-Mail rows (42,693), customer_id added (seed 606), 15% of No E-Mail customers (3,196; random_state 607) duplicated as Womens E-Mail rows, shuffled (608). 7.5% of unique customers in both groups; row SRM p=8e-53. | FIX THE TEST FIRST |
| c07 | simulated, seed 707, summary counts in brief only | 3 x 15,000. True click A 4.0%, B 5.0%, C 4.2%; unsub 0.30%. Observed clicks 615/785/627, unsub 53/49/43. B vs A p=3.3e-6 (Holm 6.5e-6); C p=0.73; unsub B vs A p=0.69. | SHIP (B) |
| c08 | planted (dropped users) | Cookie Cats minus all 2,057 gate_40 rows with sum_gamerounds==0. 44,700 vs 43,432, SRM p=1.9e-5. Naive retention_1 "win" p=3e-5 is spurious; retention_7 flat. | FIX THE TEST FIRST |
| c09 | simulated, seed 9036 | 12,000 visitors, both arms identical: 6% buy, amount (Pareto(1.4)+1)*25. Seed chosen from 9000-9399 so that B looks +10-25% but n.s. Observed EUR 5.98 vs 4.92 (+22%), Welch p=0.23, MW p=0.74, bootstrap CI [-0.54, 2.85], conversion p=0.74. | NOT ENOUGH EVIDENCE |
| c10 | real | Hillstrom byte-identical (3 arms, 1/3 each, SRM p=0.90). Conversion: none 0.573%, womens 0.884% (Holm p=1.6e-4), mens 1.253% (Holm p=3e-13); mens > womens p=2e-4. | SHIP (Mens e-mail) |
| c11 | planted (split change + outcome shift) | Hillstrom Mens+No E-Mail, customer_id + send_date added (seed 1111). recency<=4 customers sent in week 2 (convert ~2x more) and 75% of their No E-Mail rows dropped -> week 1 50/50, week 2 ~80/20. Total 21,307 vs 14,395, SRM p~6e-293. Naive conv diff 0.79 pt vs week-1 0.62 pt / week-2 0.66 pt. | FIX THE TEST FIRST |
| c12 | simulated, seed 1212 | 16,000 sign-ups, 50/50. True activation 32%->29%. Observed 32.30% vs 29.21%, z=-4.23, p=2.3e-5. | DON'T SHIP |

## Notes on borderline-ness
All labelled borderline=false. Closest calls: c01 (SRM p=0.0086 is suspicious but above the 0.001 bar in the definitions); c11 (a week-stratified analysis would still show a real positive effect, but the brief states 50/50 and the deviation is unexplained, so per definitions it is FIX THE TEST FIRST); c04 (an analyst ignoring the peeking statement would say SHIP).
