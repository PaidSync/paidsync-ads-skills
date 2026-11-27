# ads-results-recap: example run

**Question typed:** Write a short recap of our paid ads results since 1 September for my co-founder. The Google Ads, Meta, LinkedIn and GA4 exports are in the exports folder.

**Data:** the made-up files in `samples/`, copied into a folder named `exports/`.

---

# Paid ads recap: 1 Sep to 26 Nov 2026

**Headline:** We spent **$34,027** across Google, Meta and LinkedIn. Google brought in most of the sign-ups and demos. About **$3,250** went to three campaigns that produced nothing. Meta trial sign-ups got noticeably more expensive in the last four weeks.

**Coverage:** Google Ads, LinkedIn and GA4 cover 1 Sep to 26 Nov. Meta covers 1 Oct to 26 Nov, which is its whole run because both Meta campaigns started in October. All figures are in USD. I had no earlier period to compare against and no targets, so changes are shown within this period only.

| Platform | Spend | What it counts | Results | Cost per result |
|---|---|---|---|---|
| Google Ads | $23,726.66 | Trial sign-ups + demo requests | 416 (324 trials, 92 demos) | $57.04 |
| Meta: Trials | $2,448.35 | Pixel registrations | 84 | $29.15 |
| Meta: Paid plans | $1,427.54 | Pixel purchases | 0 | none |
| LinkedIn: Lead gen | $3,020.40 | Lead form leads | 27 | $111.87 |
| LinkedIn: Website + Video | $3,404.10 | Site conversions | 23 | $148.00 |

Each platform counts results its own way and over its own attribution window, so the results can't be added into one total.

## What moved
- **Doubling the Timesheets US budget didn't double results.** On 14 Oct the budget went from $100 to $200 a day, and a broad "timesheet" keyword was added the same day. Before the change (1 Sep to 13 Oct) it cost $4,127 for 96 conversions, about $43 each. After (14 Oct to 26 Nov) it cost $8,089 for 133, about $61 each. Spend roughly doubled while conversions rose 39%.
- **Meta trials got more expensive.** From 1 to 28 Oct we got 52 registrations for $1,210, about $23 each. From 29 Oct to 26 Nov we got 32 for $1,238, about $39 each. The files don't show why.
- **Three campaigns spent money with no results:**
  - Competitors Search (Google): $1,599, 200 clicks, 0 conversions since it launched on 1 Sep.
  - Meta Paid plans: $1,428, 0 purchases since 8 Oct. GA4 also shows no purchases from Facebook.
  - Timesheets Canada (Google): $223, 0 conversions since 2 Nov.

## Site view (GA4, 1 Sep to 26 Nov)
| Paid source | Sessions | GA4 sign-ups | GA4 leads | What the ad platform reports |
|---|---|---|---|---|
| Google cpc | 10,407 | 286 | 19 | 324 trials, 92 demos |
| Facebook paid | 4,530 | 41 | 3 | 84 registrations |
| LinkedIn paid | 533 | 9 | 1 | 27 leads, 23 conversions |

GA4 gives each conversion to the last session's source, while each ad platform claims conversions with its own rules. They will never match exactly. Even so, the gaps for LinkedIn conversions (23 vs 9) and Google demos (92 vs 19) are too big to ignore.

## Next step
Pause Competitors Search, Meta Paid plans and Timesheets CA. Their budgets add up to $95 a day, and last week they actually spent about $48 a day, with no results (Meta Paid plans is set to optimise for Purchase and recorded none), and that money could go back to the campaigns that are producing sign-ups.

## Notes
- **LinkedIn may be counting sign-ups twice.** Its "Trial sign-up" action and a "Trial sign-up (copy)" are both active on the same 2 campaigns.
- **Google may be overcounting demo requests.** "Demo request" counts every submission, not one per person. The PMax campaign alone reports 52 demos, but GA4 shows only 19 leads from all of Google paid. Demo numbers from PMax are probably high.
- **GA4's "Key events" total includes PDF downloads,** so I used only the sign-up and lead events above.
- None of these numbers prove the ads caused the sign-ups, and none show which trials turned into paying customers. Paid subscriptions aren't tracked as a main result on any platform.
- Results from the last days of November may still go up as late conversions come in.

The recap is only in this chat; I didn't save a file. I tried to save my calculation script to a file and was refused, so I ran the totals inline instead. Every number was calculated from the export files by column name.

---

**Checked against the files: $34,027 total spend, $3,250 on three campaigns with no results, Google 416 conversions at $57.04, Meta 84 registrations at $29.15 with 52 and 32 by half, LinkedIn 27 leads and 23 conversions, and the GA4 table. Two slips: the $95 a day for the three campaigns to pause is their daily budgets; they actually spent about $48 a day last week. And Meta's Paid plans ad set does treat purchases as its main result.**
