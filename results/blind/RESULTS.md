# Blind test results (frozen v1.0.0)

Labels sealed before any analyst ran (sha256 fea8c2c2f1ae7665... in LABELS_HASH.txt). Scored with score.py,
committed before the cases existed.

| | Correct verdicts | False wins (SHIP when not right) |
|---|---|---|
| AI agent with the skill (v1.0.0) | **12 / 12** | **0** |
| AI agent without the skill (Python + scipy/statsmodels) | 11 / 12 | 1 (c06) |

Cases: 4 real public datasets unchanged (Cookie Cats, marketing_AB, AB_Test_Results, Hillstrom), 4 real datasets
with one planted problem, 4 simulations with a known effect. Verdicts expected: FIX THE TEST FIRST 4, DON'T SHIP 3,
SHIP 3, NOT ENOUGH EVIDENCE 2. No case was marked borderline.

The one difference: c06 (Hillstrom, 7.5% of customers exported under both groups). The analyst without the skill
reasoned that the lift held under every way of handling the duplicates and said SHIP; the protocol (more than 5% of
users in both groups = FIX THE TEST FIRST) and the skill say fix the export first.

Honest notes
- The baseline is strong: a careful agent with scipy/statsmodels got 11/12. The skill's measured advantage here is
  one case (and no false win), not a large gap.
- The skill arm needed manual help with v1.0.0: naming the group column (--variant-col) in c06, c10, c11, c12;
  dropping pre-test columns that inspect took as metrics (c05, c06, c10, c11); writing c07's numbers into a summary
  CSV; its guardrail (unsubscribes) in that summary file was not read. Fixed in v1.0.3 (group detection for
  'segment'/'No E-Mail' style labels, unnamed index columns, several count columns in summary files, guidance on
  pre-test columns). These fixes came after the test and are not blind-tested.
- One skill analyst's file check used a wildcard that printed the first lines of the other skill analyst's c07-c09
  answers after all its own answers were written. It did not affect any verdict.
- c11: both arms said FIX THE TEST FIRST (split changed from 50/50 to about 20/80 on day 8 with nothing in the brief
  explaining it). The day-by-day estimate shows a real gain if the change was deliberate; both answers say so.
