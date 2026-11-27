# ads-drop-diagnosis: example run

**Question typed:** The cost per conversion in our Timesheets | Search | US campaign jumped from mid-October. Why? The Google Ads exports, including the change history, are in exports/google-ads.

**Data:** the made-up files in `samples/`, copied into a folder named `exports/`.

---

The CPA jumped because of two changes Dana made on 14 Oct, four minutes apart. One added the broad-match keyword `timesheet`, and the other doubled the budget from $100 to $200 a day. The new keyword has spent heavily on people looking for free templates and calculators, and those searches almost never convert. The rest of the campaign costs the same per conversion as it did before.

**Is the change real?** Yes. I compared 30 days on each side:

| | 14 Sep – 13 Oct | 14 Oct – 12 Nov |
|---|---|---|
| Conversions | 77 | 92 |
| Clicks | 670 | 1,468 |
| Cost | $3,091 | $5,604 |
| Cost per conversion | **$40.14** | **$60.92** |

Both sides have plenty of conversions, so this isn't chance. The weekly numbers show a clean step in the week of 12 Oct. On 14 Oct itself, impressions went from 248 to 1,661 overnight.

**Which part moved:**
- **Traffic went up:** impressions rose almost 6× (6,486 → 38,387) and clicks 2.2×. Click-through rate fell from 10.3% to 3.8%, so the extra traffic is looser.
- **Conversion rate fell:** 11.5% → 6.3%. This is what drove the CPA up.
- **Cost per click fell:** $4.61 → $3.82, because the new traffic is cheap. It isn't the problem.

Performance Max also moved over the same dates: its cost per conversion rose from $56.59 to $86.95, so look at it next.

**The broad `timesheet` keyword** (it only ran from 14 Oct, so its whole-period numbers are all after the change):

| 14 Oct – 26 Nov | Clicks | Cost | Conv. | CPA |
|---|---|---|---|---|
| Broad `timesheet` only | 1,029 | $3,045 | 7 | **$435** |
| Everything else in the campaign | 1,093 | $5,044 | 126 | **$40.03** |
| 1 Sep – 13 Oct, whole campaign | 895 | $4,127 | 96 | $42.99 |

Without that keyword, the campaign's CPA would have stayed flat or improved slightly, and conversions per day rose from 2.2 to 2.9 thanks to the bigger budget. The keyword took 38% of spend after 14 Oct and brought in 5% of conversions. It also has a Quality Score of 4, the lowest in the campaign.

**What it's matching.** These are broad-match search terms from the search terms report, each with zero conversions:
- "timesheet template": $402
- "free timesheet template": $319
- "timesheet spreadsheet template": $283
- "timesheet calculator": $268
- "printable timesheet": $192
- Smaller ones: "biweekly timesheet calculator", "how to fill out a timesheet", "timesheet meaning", "timesheet clerk jobs", "nurse timesheet"

**How sure this is:**
- **Shown by the files:** both changes are dated 14 Oct in the change history, the step in the data starts the same day, and the keyword's own numbers explain the whole CPA gap.
- **Inferred:** the budget increase is what let the broad keyword spend this much. "Search lost IS (budget)" fell from 22% to 3%, so the budget stopped limiting how often the ads showed.
- **Ruled out:** nothing in the change history touches conversion tracking or bidding in this window. The conversion actions are unchanged, and both "Trial sign-up" and "Demo request" are counted, as before.

**What to do:**
1. **Pause the broad `timesheet` keyword**, or switch it to phrase match. If you keep any version of it, add negatives for `template`, `calculator`, `printable`, `spreadsheet`, `how to`, `meaning`, `jobs` and `nurse`. Over the next 7–14 days, CPA should go back toward about $40.
2. **Keep the $200 budget for now and watch "Search lost IS (budget)".** With the broad traffic gone, the phrase and exact keywords can use more of it. If they spend more without CPA going up, the budget increase is working. Check again in two weeks.

**What these files can't tell you:**
- Whether sign-ups from this keyword turn into paid customers. "Paid subscription" isn't counted in Conversions, and the keyword report isn't split by day.
- Competitor activity, and any site or landing page changes.
- Whether the last few days will gain more conversions as late ones come in. This doesn't change the conclusion, because the rest of the campaign is flat on CPA.

**Unrelated finding:** on 9 Sep an auto-applied recommendation turned on the Display Network for **Scheduling | Search | US**. You may want to check that, and to turn off auto-apply.

I couldn't save script files (writing them wasn't permitted), so I ran all the numbers in inline Python reading each column by its header. Nothing in the project was created or changed.

---

**Checked against the files: both 30-day windows ($40.14 and $60.92 per conversion, clicks, impressions, click and conversion rates), the broad keyword's $3,045 for 7 conversions, the rest of the campaign at $40.03, impressions 248 to 1,661 on 14 Oct, and lost share to budget 22% to 3%. One slip: it says the other campaigns barely moved; PMax's cost per conversion also rose, from $56.59 to $86.95, on fewer conversions.**
