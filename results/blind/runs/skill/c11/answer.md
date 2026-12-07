VERDICT: FIX THE TEST FIRST

I can't give you a trustworthy yes or no yet. The test was meant to be 50/50, but it did not stay 50/50, and
nobody has explained why.

**What's wrong**

- **The split broke partway through:** overall, 14,395 customers got no email and 21,307 got the men's email
  (40.3% / 59.7%). With about 36,000 customers that can't be chance (p < 0.0001).
- **It happened on one day:** from 2 to 8 March the split was 50/50 every day (about 1,700 per group per day).
  From **9 March** onwards only about 20% of each day's customers were in the no-email group (about 320/day vs about 1,300/day).
  Total daily volume also roughly halved from that date. Something changed in the send setup on 9 March:
  a changed allocation, a change in which customers were scheduled, or no-email customers not being logged.
- **Why that matters:** the customers in the second week are different (more recent buyers with higher past spend, and
  higher conversion overall), and most of them are in the email group. The simple pooled comparison
  therefore mixes "email vs no email" with "week 2 vs week 1". That is Simpson's paradox. If no-email customers were
  dropped rather than reallocated, the remaining ones may not be comparable either.

**What the numbers say so far (not a final answer)**

- A day-by-day comparison, which removes the week-1/week-2 mix, gives **+0.63 percentage points** conversion for the
  email (95% interval +0.43 to +0.82 points, p < 0.0001). That is about 0.6 extra buyers per 100 customers emailed.
  The simple pooled comparison (1.25% vs 0.47%) overstates this (+0.79 points). By week: in week 1, 1.00% of the email
  group converted vs 0.38% of the no-email group. In week 2 it was 1.59% vs 0.93%.
- The email group was ahead within each week separately, and within each week the two groups look alike on past
  purchase behaviour. So the problem is probably the allocation change and not a bad comparison. But it is only
  safe to rely on this once someone confirms what happened on 9 March.
- Spend is very skewed, so treat any spend figure as rough.

**What to do**

1. Ask whoever set up the sends what changed on 9 March: the allocation setting, the customer list or the logging.
2. If it was a deliberate change to the allocation (for example, moving more customers to the email) and no customers
   were dropped from the no-email group, the day-by-day result above can be used. It would support sending the email.
3. If no-email customers were lost or filtered out, rerun the test with a split that stays fixed for the whole period.
   Don't try to rebalance the current data by removing customers.
4. Also confirm that customers sent in the second week were tracked for their full two weeks after the send.
