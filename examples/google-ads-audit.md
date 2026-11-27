# google-ads-audit: example run

**Question typed:** I'm taking over this Google Ads account. Can you audit it from the exports in exports/google-ads? The goal is trial sign-ups at about $80 each.

**Data:** the made-up files in `samples/`, copied into a folder named `exports/`.

---

## Audit: Brindlecrew Google Ads, Sep 1 – Nov 26, 2026

**Answer:** Overall you're already under target. $23,726.66 bought 324 trial sign-ups, about $73.23 each. But about $4,000 of that went to two things that produced almost nothing: the broad keyword `timesheet` (7 conversions for $3,044.85) and the Competitors campaign (0 conversions for $1,599.20). Pausing or cleaning those up is the most valuable fix. Separately, Performance Max looks fine in the Conversions column but costs **$232 per trial**, because 52 of its 73 conversions are demo requests.

### Coverage
- **Read:** all 11 exports in `exports/google-ads`. Amounts are USD, time zone is America/Chicago, auto-tagging is on, and a GA4 property is linked. I loaded each file with a CSV parser and every number below comes from code.
- **Search terms:** the report covers $16,904.01 of the $18,855.31 Search spend (90%). It has no Performance Max search terms.
- **Not checked:** network and location breakdowns, Performance Max asset groups and placements, and auction insights.

### Cost per trial by campaign (from conversions-by-action)
| Campaign | Cost | Trials | Demos | Cost per trial |
|---|---|---|---|---|
| Timesheets US | $12,215.65 | 206 | 23 | **$59.30** |
| PMax Trades | $4,871.35 | 21 | 52 | **$231.97** |
| Scheduling US | $4,183.30 | 50 | 10 | $83.67 |
| Competitors | $1,599.20 | 0 | 0 | none |
| Brand | $633.96 | 47 | 7 | $13.49 |
| Timesheets CA | $223.20 | 0 | 0 | none (started Nov 2) |

### Scorecard (largest spend first)
| Area | Finding | Evidence | Spend | Call |
|---|---|---|---|---|
| Measurement | Trial sign-up and Demo request are both primary, and Demo counts **every** conversion. Bidding treats a demo the same as a trial, and repeat demos inflate the count. Trial sign-up itself is set up correctly (counts once, GA4 `sign_up` is secondary and excluded). | conversion-actions.csv; 92 of 416 conversions are demos | All $23.7k | **Fix** |
| Budget + keywords | On Oct 14 the Timesheets US budget went from $100 to $200 and broad `timesheet` was added on the same day. Before: lost 21.9% impression share to budget on average, cost per conversion $42.99. After: lost 3.4%, cost per conversion $60.82. The extra ~$88 a day added about 35 conversions at roughly $110 each. | campaigns-by-day, change-history | $12.2k | Fix (below) |
| Keywords | Broad `timesheet` has Quality Score 4 and cost $3,044.85 for 7 conversions ($435 each). Its search terms are mostly people looking for free forms: template, calculator, printable, spreadsheet, "meaning", "clerk jobs". $1,851.80 of it brought zero conversions. | keywords, search-terms | $3,044.85 | **Fix** |
| PMax | 21 trials for $4,871.35. At 7 trials per 30 days there isn't enough data to set a target cost per trial. | conversions-by-action | $4,871.35 | **Fix** once goals are fixed |
| Scheduling: Display | Google turned on the Display Network itself on Sep 9 (an auto-applied recommendation). Since then, impressions went from 132 a day to 488 a day, and cost per conversion from $57.03 to $71.13. About 28,000 of the campaign's 39,621 impressions don't come from its search keywords. I can't see a network breakdown, so this isn't proven waste. | change-history, by-day, keywords | $3,841 | **Test**: turn Display off |
| Scheduling: searches | Searches for airline, flight, pilot, cabin and film crew scheduling cost $516.70 with 0 conversions. Searches with "jobs" in them cost another $105.60. | search-terms | $622 | **Fix** |
| Scheduling: budget | Lost ≥10% of impressions to budget on 64 of 87 days, yet averaged only $48 a day against an $80 budget. Cost per trial is $83.67, about at target. | by-day | $4,183 | Check first |
| Competitors | Uses Maximize clicks. $1,599.20 for 0 conversions, which is 20 times the $80 target. Quality Scores are 2–5, every ad group has one ad, and "login" searches cost $328.70. | campaigns, keywords | $1,599.20 | **Fix**: pause |
| Ads | One of the two ads in Timesheet App is rated Poor. It has 2 pinned headlines and claims "#1" and "Best", which you'd need to be able to prove. It's also the only ad saying "From $4 per User a Month", so check that price is correct. It costs $85.64 per conversion against $52.42 for the other ad in the same group. | RSA report | $3,168.68 | **Fix** |
| Ads | 7 of 10 ad groups have only one ad. Pinning is light, but Competitors and CA have only 3–5 headlines. | RSA report | – | Test |
| Networks / location | Timesheets US uses "presence or interest" location targeting and has search partners on. Scheduling also has search partners on. There's no breakdown to judge either. | settings | $16.4k | Test |
| Timesheets CA | Target cost per conversion of $70 with 0 conversions after 25 days and $223.20. The keywords have no Quality Score yet. | campaigns, keywords | $223.20 | Keep, review mid-Dec |
| Brand | $13.49 per trial. Login and sign-in searches from existing customers cost $183.11. | search-terms | $633.96 | Keep, add login negatives |

### Top three fixes
1. **Timesheets US:** pause broad `timesheet` and add `timesheet software` as a phrase keyword (3 conversions came from that search). If you'd rather keep broad, add these campaign negatives: `template`, `calculator`, `printable`, `spreadsheet`, `meaning`, `how to`, `clerk`, `nurse`. None of these words appears in any search that converted. Don't add `free`, because searches with "free" in them brought 27 conversions.
2. **Pause Competitors.** $1,599 brought no trials. The only competitor search that converted, "brindlecrew vs rotaply", already runs through Brand.
3. **Conversion goals:** set Demo request to count once per click, and either make it secondary or give it a lower value than a trial. Then judge PMax on trials and cut its budget from $60 to about $25 a day. This changes what every Maximize conversions campaign optimises for, so expect 1–2 weeks of unsettled results. After that, Timesheets US has enough trials (about 71 per 30 days) to move to a target cost per trial.

Also add negatives in Scheduling (`airline`, `flight`, `pilot`, `cabin`, `film`, `jobs`) and turn off auto-applied recommendations.

Together, the cuts in fixes 1 and 2 plus the Scheduling negatives come to about $2,000 a month, projected from the days the broad keyword has run.

### What these exports can't show
- Whether auto-apply is still on.
- Why Scheduling loses impressions to budget while underspending it.
- Performance Max channels and search terms, including whether it's taking brand searches.
- Policy issues, competitors in the auction, and how many trials become paying customers. "Paid subscription" is tracked but secondary, and I don't have a per-campaign export for it.

### Next step
If you want, I can run search-terms-cleanup on the full search terms report so you get the complete negative keyword list, checked so it doesn't block searches that convert.

---

**Checked against the files: $73.23 per trial overall, every campaign's cost per trial, the broad keyword's $3,044.85 for 7, Display's 132 to 488 impressions a day and $57.03 to $71.13 per conversion, 64 of 87 days losing share to budget, Quality Scores, ad strengths and 7 of 10 ad groups with one ad. One slip: the $1,370 a month saving spreads the broad keyword's waste over all 87 days, but it ran only from 14 Oct; at its real pace the cuts are nearer $2,000 a month.**
