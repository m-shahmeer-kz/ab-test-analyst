"""Buyer test data: a realistic, messy session export from an online shop (expectations in expected.json
were written before any agent ran). Truth: B (one-page checkout) really converts +10% relative, refunds
unchanged. The test was planned for 28 days but the export covers only the first 17 days, and the manager
looked every week."""
import csv
import datetime as dt
import json
import random

rnd = random.Random(140)
START = dt.datetime(2026, 9, 7)
DAYS = 17
USERS_PER_DAY = 2400
BASE = 0.031
LIFT = 0.10
rows = []
truth = {"users": {"A": 0, "B": 0}, "buyers": {"A": 0, "B": 0}, "both_groups_users": 0, "outlier_order_eur": 12480.0}
uid = 100000
for day in range(DAYS):
    for _ in range(rnd.randint(int(USERS_PER_DAY * 0.85), int(USERS_PER_DAY * 1.15))):
        uid += 1
        g = "A" if rnd.random() < 0.5 else "B"
        label = {"A": "A - current checkout", "B": "B - one-page checkout"}[g]
        device = rnd.choices(["mobile", "desktop", "tablet"], [0.62, 0.32, 0.06])[0]
        p = BASE * (1.25 if device == "desktop" else 0.9) * (1 + LIFT if g == "B" else 1)
        bought = rnd.random() < p
        truth["users"][g] += 1
        truth["buyers"][g] += bought
        sessions = 1 + int(rnd.expovariate(1.2))
        buy_session = rnd.randrange(sessions) if bought else -1
        t0 = START + dt.timedelta(days=day, seconds=rnd.randrange(86400))
        for s in range(sessions):
            ts = t0 + dt.timedelta(hours=s * rnd.uniform(2, 30))
            purchased = s == buy_session
            value = round(rnd.lognormvariate(3.9, 0.55), 2) if purchased else 0.0
            refund = purchased and rnd.random() < 0.06
            rows.append([f"s{len(rows) + 1:07d}", f"cust_{uid}", ts.strftime("%d/%m/%Y %H:%M"), label, device,
                         "yes" if purchased else "no", f"€{value:,.2f}" if purchased else "", "1" if refund else "0"])
# 1% of users also got the other checkout in a later session (cookie reset)
users = sorted({r[1] for r in rows})
leak = rnd.sample(users, k=len(users) // 100)
truth["both_groups_users"] = len(leak)
by_user = {}
for r in rows:
    by_user.setdefault(r[1], r)
for u in leak:
    r0 = by_user[u]
    other = "B - one-page checkout" if r0[3].startswith("A") else "A - current checkout"
    ts = dt.datetime.strptime(r0[2], "%d/%m/%Y %H:%M") + dt.timedelta(days=1)
    rows.append([f"s{len(rows) + 1:07d}", u, ts.strftime("%d/%m/%Y %H:%M"), other, r0[4], "no", "", "0"])
# one B2B order in B
b_buyer = next(r for r in rows if r[3].startswith("B") and r[5] == "yes")
b_buyer[6] = f"€{truth['outlier_order_eur']:,.2f}"
rows.sort(key=lambda r: dt.datetime.strptime(r[2], "%d/%m/%Y %H:%M"))
with open("shop_checkout_test_export.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["session_id", "customer_id", "session_start", "checkout_variant", "device", "order_placed",
                "order_value", "refunded"])
    w.writerows(rows)
truth["sessions"] = len(rows)
json.dump(truth, open("truth.json", "w"), indent=2)
print(truth)
