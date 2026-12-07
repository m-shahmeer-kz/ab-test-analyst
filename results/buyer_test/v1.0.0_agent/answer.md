VERDICT: NOT ENOUGH EVIDENCE

Hi,

**Short answer: not yet. The data doesn't show B is better, so I wouldn't roll it out to everyone on this result.** B may well be better, but this test can't tell a real +10% from luck yet.

## What I did with your export

The export has one row per **visit** (59,360 visits), but the test splits **customers**: each customer keeps the same checkout. So I first turned it into one row per customer (41,188 customers). A customer counts as "placed an order" if any of their visits ended in an order, and as "refunded" if any of their orders was refunded. Your dashboard's +13% is calculated per visit (2.12% vs 2.40%). That treats a customer's repeat visits as independent, which makes the result look more certain than it is.

Assumptions (taken from your message, since I couldn't ask):
- Planned split 50/50, control = A.
- Main metric: customer placed an order. Guardrail: refunds must not go up.
- Smallest lift worth having: +10% (relative).
- Peeking: **yes**. The dashboard was checked every Monday, and you'd now stop early because B is ahead.

## The results

| | A (current) | B (one-page) |
|---|---:|---:|
| Customers | 20,257 | 20,520 |
| Customers who ordered | 621 (3.07%) | 710 (3.46%) |
| Customers with a refund | 32 (0.16%) | 42 (0.20%) |

- **Orders:** B is +12.9% higher (95% range: +1.5% to +25.5%). That would look significant in a one-off test (p = 0.025). But the results were checked every week, and the plan is to stop because B is ahead. Checking repeatedly and stopping on a good day makes false wins much more likely. A p-value built to stay valid under repeated checking gives **p = 0.20**, which could easily be noise. Your weekly looks would also have caught B *behind* A: counted by customer, A was ahead on 8–10 September.
- **The test is too small for your goal.** At its current size it has only a 42% chance of detecting a real +10% lift. To reliably detect +10% you need about **52,000 customers per group**. You have about 20,400 now, so you need about 31,000 more per group. At your current traffic (about 2,400 new customers a day, so about 1,200 per group) that's roughly **4 more weeks**. That makes about 43 days in total, which rounds up to 7 whole weeks (until about 26 October). Even the original 4-week plan was too short to reliably detect +10%.
- **Refunds:** 0.16% → 0.20% of customers (+30%, range −18% to +105%, p = 0.27). Among customers who ordered, 5.2% asked for a refund in A and 5.9% in B. That isn't proof refunds went up, but it is moving in the wrong direction. With so few refunds the test can't rule out a real increase.
- **Order value (secondary):** revenue per customer is +10.8% for B (range −1.8% to +25.0%, not significant). One B order of **€12,480** is about 60 times larger than any other order in the test. Please check whether it's real or a test or B2B order. I limited extreme values the same way in both groups so this one order doesn't decide the result.

## Checks that passed or need a look

- Traffic split is fine: 49.7% / 50.3%, consistent with 50/50.
- The effect doesn't fade over time (no sign of a novelty effect).
- **411 customers (1%) saw both checkouts.** I removed them, which is the standard fix. It's worth asking your developers why it happened: cookies being cleared, logging in on a second device, or a bug.
- The data covers 17 days of new customers (7–23 September) and doesn't divide into whole weeks, so some weekdays count more than others.
- On mobile B looks stronger (+17.5%) than on desktop (+5.5%). That's an idea to test next time, not a reason to ship.

## What I'd recommend

1. **Keep the test running** with 50/50 traffic until about 52,000 customers per group (7 whole weeks from 7 September, so about 26 October), then decide once. If you keep checking weekly, that's fine as long as you judge it by the "always-valid" number, not the dashboard's.
2. Watch refunds in particular. If B's refund rate stays higher, weigh it against the order gain before you roll out.
3. Check the €12,480 order and why 1% of customers saw both checkouts.
4. If you can't wait, rolling out B is a business decision, not one the data backs up. The honest summary is "probably not worse for orders, maybe better, refunds unclear."
