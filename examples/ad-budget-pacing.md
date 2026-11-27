# ad-budget-pacing: example run

**Question typed:** Today is 27 November 2026. Our Google Ads budget for November is $9,200 across all campaigns. Are we going to overspend? The day by day file and the campaigns export are in exports/google-ads.

**Data:** the made-up files in `samples/`, copied into a folder named `exports/`.

---

**Answer:** Yes, slightly, if nothing changes. At the current pace November lands around **$9,350, about $150 (1.6%) over** the $9,200 budget. If every campaign spent its full daily budget for the rest of the month, it would reach **$9,911, $711 (7.7%) over**. To stay inside $9,200 you can spend **$1,028.84 over the 4 days left (Nov 27–30), about $257 a day**. The last 7 full days averaged $295 a day.

**Coverage:** Google Ads only, USD, account time zone America/Chicago. The last full day is **Nov 26**, which was Thanksgiving, so that day's spend was low ($122). Today (Nov 27) is not in the export. Spend so far is **$8,171.16** over 26 days. All numbers below were added up from the files by column name.

| Campaign | Nov spend | Daily budget | 7-day avg/day | If current pace holds | If full budget is spent | Conv. / cost per conv. | What limits it (last 7 days) |
|---|---|---|---|---|---|---|---|
| Timesheets \| Search \| US | $4,706.37 | $200 | $173.13 | $5,399 | $5,506 | 75 / $62.75 | Rank: loses 48.8% of searches to rank, 3.9% to budget |
| PMax \| Trades \| US | $1,410.21 | $60 | $52.62 | $1,621 | $1,650 | 18 / $78.35 | No share data; spent up to $100.56 on one day (1.7× budget) |
| Scheduling \| Search \| US | $1,230.19 | $80 | $41.55 | $1,396 | $1,550 | 17 / $72.36 | Mostly rank (42.3%); budget 11.3% |
| Competitors \| Search \| US | $416.39 | $25 | $12.49 | $466 | $516 | **0** (0 since Sep 1, $1,599 spent) | Rank (75.3%) |
| Timesheets \| Search \| CA | $223.20 | $40 | $8.03 | $255 | $383 | **0** (started Nov 2) | Rank (53.5%) or too few searches |
| Brand \| Search | $184.80 | $30 | $7.19 | $214 | $305 | 23 / $8.03 | Too few searches (0% lost to budget) |
| **Total** | **$8,171.16** | **$435** | **$295.01** | **$9,351** | **$9,911** | | |

**Why the two projections differ:** most campaigns spend well under their daily budgets because rank or a lack of searches holds them back, not budget. So spending the full $435 a day is unlikely. But Google can spend up to 2× a daily budget on any single day (the general rule for most campaign types). That makes $9,911 a real possibility if demand rises, for example on Cyber Monday (Nov 30).

**Proposed changes** (cuts that bring the month in at about $9,190; you make the changes):

1. **Competitors | Search | US**: $25 → pause. About −$50. No conversions in 3 months for $1,599.
2. **Timesheets | Search | CA**: $40 → pause. About −$32. No conversions in its first 25 days, and its target cost per conversion is $70.
3. **PMax | Trades | US**: $60 → $40. About −$50. It has the highest cost per conversion of the campaigns that convert, and it often spends over its budget.
4. **Timesheets | Search | US**: $200 → $170. About −$30. This trims the busiest days only. It's the best non-brand campaign, and it's held back mainly by rank, so the cut costs little.
5. **Scheduling | Search | US**: $80 → $45. Saves little at the current pace ($41.55/day) but caps the chance of 2× spend days. Separately, a Google auto-applied recommendation turned on the Display Network for this campaign on Sep 9. Worth checking.
6. **Brand | Search**: keep at $30. It's cheap, converts well, and isn't held back by budget.

The new budgets add up to $285 a day. Brand will likely use only about $7 of its $30, so actual spend should be about $250–260 a day.

**What this can't know:** demand over Black Friday weekend and Cyber Monday, how much spend has already happened today, and any budget changes made since the export. Weekends in this account usually run about $180–220 a day, which would help. Weekdays run $330–490.

**Next step:** If you want, I can re-run this on Monday morning with a fresh export, so there's still time to adjust for the last day.

---

**Checked against the files: $8,171.16 spent to 26 Nov, the $9,351 and $9,911 projections, $1,028.84 left for 4 days, every campaign's November spend, conversions, last-7-day average and lost share. One loose range: it says weekends run $180 to $220 and weekdays $330 to $490; in November weekends ran $133 to $219 and weekdays $274 to $489, Thanksgiving aside.**
