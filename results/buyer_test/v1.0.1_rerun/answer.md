VERDICT: NOT ENOUGH EVIDENCE

Hi,

Short answer: **don't ship B yet.** The data doesn't show that B gets more customers to place an order. It also doesn't show that refunds stayed flat. B may well be better. The test just hasn't collected enough customers to show it, and the +13% on the dashboard is less solid than it looks.

## What the data shows

I treated each customer as one unit. The export has one row per visit, so I combined each customer's visits into one row. 411 customers (1%) saw both checkouts, so I left them out. That leaves 20,257 customers in A and 20,520 in B. The traffic split is fine (49.7 / 50.3, normal for 50/50). The data covers customers who joined the test between 7 and 23 September (17 days).

| | A (current) | B (one-page) | Difference |
|---|---:|---:|---|
| Customers who placed an order (main metric) | 3.07% | 3.46% | +12.9% (95% range +1.5% to +25.5%) |
| Customers with a refund (must not go up) | 0.16% | 0.20% | +29.6% (95% range -18% to +105%), unclear |

## Why +13% is not enough to ship

1. **The dashboard was checked every Monday, and the plan is to stop because B looks good.** If you check repeatedly and stop on a good day, you get far more false wins than the usual 5%. A one-time test gives p = 0.025, but that number assumes nobody looked before the end. A p-value that stays valid however often you looked is **p = 0.20**. At that level the +13% could easily be luck.
2. **B was not ahead the whole time.** Counting from the start, B was behind on 8, 9 and 10 September (-3% to -6%). It only pulled ahead after the first week. That's what normal random swings look like with order rates around 3%.
3. **The test is too small for the +10% you care about.** With ~20,000 customers per group, the test has only a 42% chance of detecting a real +10% lift. You need about **51,700 customers per group (about 31,450 more per group)**. At your current rate of about 2,400 new customers a day, that means running until about mid-October. The 4 weeks you planned (to 4 October) would not be enough either. If you can, let it run 7 full weeks (to about 25 October) so every weekday counts equally, and decide once at the end.
4. **Refunds can't be cleared yet.** Refunds are a bit higher in B (32 vs 42 customers with a refund). That difference is too small to call real, but it's far too uncertain to say refunds didn't go up. Refunds also come in late, so recent orders haven't had time to show them. Check them again with a few weeks of delay before you decide.

## Other things worth knowing

- **Order value:** one order of **EUR 12,480** (B, 7 September, desktop) is about 57 times the next largest order (about EUR 218). Without capping it, B looks +45% better on revenue, which is misleading. I capped the most extreme 0.1% of values at the same level for both groups. With that cap, revenue per customer is +11% for B (95% range -1.7% to +25.5%), so not proven either. Please check whether that order is real (B2B, fraud, a test order).
- **1% of customers saw both checkouts.** That's small, and I removed them, but ask your developer why it happened (cookies, logged-in vs logged-out, several devices).
- **Mobile looks stronger (+17.5%) than desktop (+5.5%).** With this many comparisons that difference is not reliable (p = 0.08 after correction). Treat it as an idea for the next test, not a reason to ship.

## What I recommend

- Keep the 50/50 test running. Agree now on one end date (about mid- to late October, or when you reach ~51,700 customers per group) and decide then, not on a Monday when it looks good.
- Re-check refunds a few weeks after the last order in the test.
- Look into the EUR 12,480 order and why 1% of customers saw both versions.

If B still leads at the end, with refunds not clearly higher, you can roll it out with confidence. Right now, a +13% lift and "no effect" both fit the data.
