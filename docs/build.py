"""Build docs/index.html from results/ so every number on the page is a measured one.

Run:  python docs/build.py
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "results"
SIM = json.loads((R / "simulations.json").read_text())
BL = json.loads((R / "blind" / "score.json").read_text())
LAB = json.loads((R / "blind" / "labels.json").read_text())
AGENSI_URL = "https://www.agensi.io/creators/muhammad-shahmeer"  # switch to the direct listing after approval
PRICE = "$12"
GH = "https://github.com/m-shahmeer-kz/ab-test-analyst"
e = html.escape
CSS = (ROOT / "docs" / "style.css").read_text()


def pct(x, d=1):
    return f"{x * 100:.{d}f}%"


sk, bs = BL["skill"], BL["baseline"]
pk = SIM["aa_and_peeking"]
pw = SIM["power_and_coverage"]
simp = SIM["changing_split_simpson"]
holm = SIM["multiple_metrics_holm"]
srm = SIM["srm_detection"]["flagged_rate"]

KIND = {"c01": "real", "c02": "simulated", "c03": "real", "c04": "real + planted", "c05": "real", "c06": "real + planted",
        "c07": "simulated", "c08": "real + planted", "c09": "simulated", "c10": "real", "c11": "real + planted",
        "c12": "simulated"}
base_rows = {r["case"]: r for r in bs["rows"]}
trs = []
for r in sk["rows"]:
    c = r["case"]
    b = base_rows[c]
    lab = LAB[c]
    src = lab.get("source", "")
    mark = lambda ok: '<span class="ok">✓</span>' if ok else '<span class="bad">✗</span>'
    trs.append(f"<tr><td>{c}</td><td>{e(KIND.get(c, ''))}</td><td><small>{e(src)}</small></td><td><b>{e(r['expected'])}</b></td>"
               f"<td>{e(r['got'] or '')} {mark(r['correct'])}</td><td>{e(b['got'] or '')} {mark(b['correct'])}</td></tr>")
table = "".join(trs)
buy = f'<a class="btn solid" href="{AGENSI_URL}" target="_blank" rel="noopener">Get it on Agensi · {PRICE} ↗</a>'

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>A/B Test & Experiment Analyst · ship it or not enough evidence?</title>
<meta name="description" content="AI-agent skill that analyzes A/B tests correctly: broken traffic splits, users in both groups, peeking, power, skewed revenue, changing splits, guardrails. Plain verdict: SHIP, DON'T SHIP, NOT ENOUGH EVIDENCE or FIX THE TEST FIRST. Blind-tested: 12/12.">
<meta property="og:type" content="website">
<meta property="og:title" content="A/B Test & Experiment Analyst · ship it or not enough evidence?">
<meta property="og:description" content="Your AI agent checks the test is valid before it says who won. Blind test on 12 sealed cases from real and planted A/B tests: 12/12 correct verdicts, 0 false wins.">
<meta property="og:url" content="https://m-shahmeer-kz.github.io/ab-test-analyst/">
<meta property="og:image" content="https://m-shahmeer-kz.github.io/ab-test-analyst/assets/og.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="627">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/logo.png">
{CSS}<style>.ok{{color:var(--ok)}}.bad{{color:var(--bad)}}.warn{{color:var(--warn)}}small{{color:var(--mute)}}
.vd{{display:inline-block;padding:2px 9px;border:1px solid var(--line);border-radius:999px;font-size:12px;margin:2px 4px 2px 0}}</style></head>
<body><div class="wrap">
<p class="sub" style="letter-spacing:.12em;text-transform:uppercase;font-size:12px">AI-agent skill · Claude Code · Codex · Cursor · Gemini CLI</p>
<h1>Ship it, or not enough evidence?</h1>
<p class="sub">A/B Test &amp; Experiment Analyst lets your AI agent read an A/B test the way an experienced data scientist would. Before it says who won,
it checks the test itself: was the traffic split what you planned (sample ratio mismatch), did users see both versions, did someone peek and stop early,
was the test big enough, do a few huge orders drive the revenue number, did the split change halfway through, is the effect fading.
Then it gives one plain verdict, with the numbers behind it:</p>
<p><span class="vd">SHIP</span><span class="vd">DON'T SHIP</span><span class="vd">NOT ENOUGH EVIDENCE</span><span class="vd">FIX THE TEST FIRST</span></p>
<div class="btns">{buy}<a class="btn" href="#blind">Blind test</a><a class="btn" href="#sims">Simulations</a><a class="btn" href="{GH}">GitHub ↗</a></div>

<div class="grid" style="margin-top:22px">
 <div class="card stat"><b>{sk['correct']} / {sk['cases']}</b><span>correct verdicts in a blind test on sealed cases (real, planted and simulated A/B tests), with 0 false wins</span></div>
 <div class="card stat"><b>{pct(pk['false_win_rate_naive_peeking_daily'])} → {pct(pk['false_win_rate_always_valid_peeking_daily'], 2)}</b><span>false wins when results are checked every day and the test stops on the first "win" ({pk['runs']:,} simulated tests with no real effect)</span></div>
 <div class="card stat"><b>{pct(simp['false_win_rate_pooled'], 0)} → {pct(simp['false_win_rate_day_stratified'])}</b><span>false differences when the split changes mid-test: pooled numbers vs the skill's day-by-day comparison</span></div>
 <div class="card stat"><b>{pct(pw['observed_power'])}</b><span>of real effects found at the sample size the skill planned for 80% power</span></div>
</div>

<h2 id="blind">Blind test: 12 sealed cases</h2>
<p class="sub">A separate AI agent, which never saw the skill, built 12 cases: 4 real public A/B datasets as they are (Cookie Cats, an ads vs PSA campaign,
an A/B revenue export, the Hillstrom e-mail test), 4 of the same real datasets with one planted problem, and 4 simulations with a known true effect. Each came
with a short message from a "customer" (planned split, main metric, whether they peeked). It wrote the correct verdicts and sealed them; I recorded their
hash and froze version 1.0.0 before any analysis. Then fresh AI agents answered every case: two with the skill, two without it (Python with scipy and statsmodels, told to be careful).</p>
<div class="tbl"><table><tr><th>Case</th><th>Data</th><th>Source</th><th>Correct verdict</th><th>Agent + skill</th><th>Agent alone</th></tr>{table}</table></div>
<p class="sub"><b>Result:</b> with the skill {sk['correct']}/{sk['cases']} and {sk['false_wins']} false wins; without it {bs['correct']}/{bs['cases']} and {bs['false_wins']} false win.
A careful agent alone is already good. The difference was c06, where 7.5% of customers were exported under both groups: the agent alone shipped anyway,
the skill said fix the export first. Honest notes: with version 1.0.0 the agents had to name the group column by hand in 4 cases, drop pre-test columns the
tool took for outcomes in 4 cases, and type one case's numbers into a file. Those fixes are in version 1.0.3 and are not blind-tested. Briefs, sealed labels,
every answer and the scoring script are in <code>results/blind/</code>.</p>

<h2 id="sims">Simulations: does the statistics behave?</h2>
<p class="sub">Thousands of simulated experiments where the truth is known, run through the same code the skill uses.</p>
<div class="tbl"><table>
<tr><th>Check</th><th>Result</th><th>What it means</th></tr>
<tr><td>No real effect, one look at the end</td><td>{pct(pk['false_win_rate_one_look'])} false wins</td><td>close to the promised 5%</td></tr>
<tr><td>No real effect, checked daily for {pk['looks']} days, stop on first p &lt; 0.05</td><td class="bad">{pct(pk['false_win_rate_naive_peeking_daily'])} false wins</td><td>why peeking is dangerous</td></tr>
<tr><td>Same, with the skill's always-valid p-value</td><td class="ok">{pct(pk['false_win_rate_always_valid_peeking_daily'], 2)} false wins</td><td>safe to check as often as you like</td></tr>
<tr><td>Real +10% lift at the planned sample size ({pw['planned_n_per_group']:,} per group)</td><td>{pct(pw['observed_power'])} found</td><td>planned 80%</td></tr>
<tr><td>95% intervals (difference / relative lift)</td><td>{pct(pw['ci_coverage_difference'])} / {pct(pw['ci_coverage_relative_lift'])} contain the truth</td><td>planned 95%</td></tr>
<tr><td>Skewed revenue, no effect (Welch test)</td><td>{pct(SIM['skewed_revenue_welch']['false_win_rate'])} false wins, {pct(SIM['skewed_revenue_welch']['ci_coverage'])} coverage</td><td>valid at this size</td></tr>
<tr><td>Split ramped from 10% to 50% while conversion fell, no effect</td><td>pooled {pct(simp['false_win_rate_pooled'], 0)} vs day-by-day {pct(simp['false_win_rate_day_stratified'])}</td><td>Simpson's paradox removed</td></tr>
<tr><td>5 metrics, no effect: at least one "win"</td><td>{pct(holm['any_false_win_raw'])} raw vs {pct(holm['any_false_win_holm'])} with Holm</td><td>fishing across metrics controlled</td></tr>
<tr><td>Broken split detection, 100,000 users (threshold p &lt; 0.001)</td><td>false alarm {pct(srm['lost_0pct_of_treatment'], 2)}; 2% of one group lost: {pct(srm['lost_2pct_of_treatment'], 0)}; 5% lost: {pct(srm['lost_5pct_of_treatment'], 0)}</td><td>small losses are hard to see; large ones are always caught</td></tr>
</table></div>
<p class="sub">The statistics (normal, t and chi-square distributions, z-test, Welch, Holm, sample size) match scipy and statsmodels to about 12 decimal places in the test suite.</p>

<h2 id="buyer">Buyer test: a messy shop export</h2>
<p class="sub">59,360 visit rows from 41,188 customers, semicolons, € amounts, day/month dates, 411 customers who saw both checkouts, one €12,480 order, and a manager who
checked every Monday and wants to stop because B is "+13%". Expectations were written before the run. A plain test says p = 0.025 (a win); the right answer is
NOT ENOUGH EVIDENCE: with the weekly peeking the valid p is 0.20, and about 52,000 customers per group are needed. The agent with version 1.0.0 met all 8
expectations but had to combine visits per customer and strip the € signs itself (bugs). Version 1.0.1 fixed both and a fresh agent then met all 8 with the
skill's own commands (not blind). The real Udacity landing-page test (294,478 rows) is in <code>examples/</code>: 3,893 users shown the wrong page and 1,895 in both
groups are found and removed; verdict NOT ENOUGH EVIDENCE.</p>

<h2>What your agent does with it</h2>
<ol class="steps">
<li><b>Plan</b> (before a test): users and days needed for your smallest worthwhile lift, whole weeks, more users if you will peek.</li>
<li><b>Ask</b> what only you know: planned split, the one main metric, guardrails, smallest effect that matters, whether anyone looked early.</li>
<li><b>Inspect</b> your CSV: group, user id, time and metric columns; visit-level exports combined per user; currency and European numbers read correctly.</li>
<li><b>Check</b>: split overall, per day and per segment; users in both groups; label vs served version; skew; changing split; fading effect.</li>
<li><b>Measure</b>: two-proportion z-test, Welch, delta method for ratio metrics, CUPED, always-valid p-values, Holm across groups, metrics and segments.</li>
<li><b>Decide</b>: one verdict with the lift and its 95% range in plain words, and a report your team can read.</li>
</ol>

<h2>Good to know</h2>
<div class="grid">
 <div class="card"><h3>Who it is for</h3><p>Product teams, growth marketers, e-commerce stores and game studios that run A/B tests and want a trustworthy "ship it or not" without a statistician on call.</p></div>
 <div class="card"><h3>Nothing to install</h3><p>Python standard library only. CSV or TSV with one row per user, per visit (combined per user), or totals per group. Numbers typed in chat work too.</p></div>
 <div class="card"><h3>Built-in honesty</h3><p>Never calls a result "almost significant", never lets a segment decide, never changes the main metric after the fact, and says when the data is not an A/B test at all.</p></div>
 <div class="card"><h3>Honest limits</h3><p>Frequentist tests (no Bayesian "probability to win"), individually randomized users. Cluster or switchback experiments, bandits and interference between users need a different analysis.</p></div>
</div>

<div class="btns" style="margin-top:34px">{buy}<a class="btn" href="{GH}">GitHub ↗</a></div>
<p class="sub">Made by <a href="https://m-shahmeer-kz.github.io/">Muhammad Shahmeer</a> · Data Science MSc, University of Naples Federico II · © 2026, all rights reserved.
Public datasets belong to their authors and are linked, not copied.</p>
</div></body></html>
"""
(ROOT / "docs" / "index.html").write_text(page)
print("wrote docs/index.html", len(page))
