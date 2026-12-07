VERDICT: SHIP

Yes, the ads work. Users who saw your ads converted clearly more often than the holdout who saw a public-service announcement in the same slots, and the gap is far too large to be chance.

**Results (588,101 users, analysed with the ab-test-analyst skill)**

| Group | Users | Conversions | Conversion rate |
|---|---:|---:|---:|
| psa (holdout) | 23,524 | 420 | 1.79% |
| ad | 564,577 | 14,423 | 2.55% |

- **Lift: +0.77 percentage points, or +43% relative.** The 95% interval is +0.60 to +0.94 points (+30% to +57.5% relative), with p < 0.0001.
- So for every 100 people in the campaign audience, the ads produced roughly 0.6 to 0.9 extra purchases that would not have happened otherwise.

**Why I trust it**
- **Clean randomization.** The split came out exactly at the 4% / 96% you described (p = 0.9998), and every user appears once.
- **Fair holdout.** The PSA group got the same ad slots: on average both groups saw about 25 impressions (median 12-13). The difference comes from what was shown, not from how much.
- **Good test design.** A 4% holdout of 23,500 users is small next to the ad group but still large enough to give a tight interval here. You looked only at the end, so the standard p-value applies.

**"Is it worth keeping running?"**
The test proves the ads *cause* extra conversions. Whether that pays depends on cost, which isn't in the file. Across the ~565,000 users who saw ads, the lift means roughly **3,400 to 5,300 extra conversions** (central estimate about 4,300). Divide the campaign spend by that number to get your cost per *incremental* conversion, and compare it with the margin on a sale. If the margin is higher, keep the campaign running.

**Notes**
- I treated "converted" as the primary metric, as you said. I did not use "total ads", "most ads day" and "most ads hour" as outcomes: they describe ad exposure, not results. Exposure is also influenced by how active a user is, so splitting results by those columns would not be a fair comparison. The file's unnamed index column was ignored too.
- There's no date column, so I couldn't check whether the effect faded over the campaign.
- You gave no minimum worthwhile lift, so I didn't run a power calculation. With a result this clear, that doesn't change the answer.
- Keep a small holdout (like this 4%) in future flights, so you can keep measuring whether the ads still pay off.
