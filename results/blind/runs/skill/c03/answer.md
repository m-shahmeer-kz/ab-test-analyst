VERDICT: FIX THE TEST FIRST

I can't tell you whether the new widget is better, because the test data shows that group assignment broke. Please fix the test setup and run the test again before deciding.

**What I found (analysed with the ab-test-analyst skill)**

1. **A quarter of your users were in both groups.** The file has 10,000 rows but only 6,324 distinct users. Of those, **1,541 users (24.4%) appear in both "control" and "variant"**, so they saw both versions. A handful (under ~1-5%) can come from cookies being cleared or people switching devices. A quarter means the assignment isn't sticky or the logging is wrong. Their revenue belongs to neither version, and the users left over after removing them may no longer be a fair random comparison.
2. **Many users have several rows.** 2,660 users have more than one row (up to 6). So the export looks like one row per visit or event, not one row per user. Revenue per user should be computed by adding up all of each user's rows. Before analysing again, check what a row means in your tool.
3. **Revenue is very lumpy.** Only 152 of the 10,000 rows have any revenue. A single row of 196.01 is several times larger than the next biggest (58.63). With data like this, a few purchases swing the average a lot, and a test of this size can only detect very large changes.

**For context only (not a result to act on):** after dropping the mixed users, the variant averaged 0.065 revenue per user vs 0.155 for control. That difference is nowhere near reliable (p = 0.29, interval from -87% to +37%), and it rests on broken data, so please don't read it either way.

The traffic split itself looked fine (49.97% / 50.03%).

**What to do next**
- Check how users are assigned: the same user must always get the same version, for example by hashing a stable user id instead of using a per-session cookie. Also check whether the export joins events in a way that puts one user under both labels.
- Export one row per user: their group, their first exposure date and their total revenue. Then re-run the test.
- Decide up front the smallest revenue-per-user lift worth having. Size the test for it (I can run a sample-size plan). With mostly-zero revenue, expect to need far more than ~2,400 users per group.
- Assumption: you gave no minimum worthwhile effect, so I didn't compute power for this test.
