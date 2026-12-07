VERDICT: FIX THE TEST FIRST

I can't give you a trustworthy answer from this file yet. The data shows two problems with how customers were assigned or exported, and either one is enough to make the comparison unreliable. Please sort out the data before deciding on a regular send.

**What I found (analysed with the ab-test-analyst skill)**

1. **3,196 customers (7.5%) are in both groups.** The file has 45,889 rows but only 42,693 distinct customer ids. Each of these 3,196 customers appears exactly twice: once as "Womens E-Mail" and once as "No E-Mail", with identical profiles *and* identical outcomes (same visit, conversion and spend). That doesn't look like real behaviour. It looks like rows were copied or relabelled during the export or a join. A few percent of such cases is usually cookie noise. 7.5% means the file can't be taken at face value.
2. **The split isn't 50/50.** You said the list was split in half. Even after removing the doubled customers, the groups are 18,110 (No E-Mail) vs 21,387 (Womens E-Mail): 45.9% / 54.1%. With almost 40,000 customers, chance can't produce that (p < 0.0001; a broken split is anything below p = 0.001). In the raw file it's 46.4% / 53.6%. About 3,300 customers seem to be missing from the no-email group, or extra ones were added to the email group. The imbalance is about the same in every channel, area and spend band. That suggests a general loss in logging or export, not one bad segment, but the cause has to be found before the numbers can be trusted.

**For context only (not a result to act on):** in the cleaned file, 15.14% of emailed customers visited vs 10.76% of the others, about +4.4 points against your 1-point bar. Conversion and spend were also higher. That gap is large and may well survive a clean analysis. But when customers have gone missing from one group, the result can be biased in either direction by an unknown amount, so I can't confirm it from this file.

**What to check**
- Where did the extra rows come from? Look at how the file was built, for example a join between the send log and the customer table that duplicated customers, or a customer id reused across two lists.
- Find the original assignment list (who was *meant* to get the email) and check that it has one row per customer and is close to 50/50. Then check which customers from it are missing in this file, and why. For example: were bounced or unsubscribed emails dropped from one side only? Were people who had no activity left out of the no-email group?
- If the original list is clean, re-export with one row per customer and its assigned group, and re-run the analysis. If the split is then fine, the decision should be quick: the size of the gap seen here suggests the test is easily big enough for your 1-point bar.

Assumptions: "Womens E-Mail" vs "No E-Mail" is the full test (the file has no other groups), the planned split was 50/50, and nobody looked at results during the test (you didn't mention it).
