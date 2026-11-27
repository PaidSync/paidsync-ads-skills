# ad-waste-finder: example run

**Question typed:** I put our Google Ads, Meta and LinkedIn exports in the exports folder. Where are we wasting money? We sell Brindlecrew, a crew scheduling and timesheet app for trades businesses, and a trial sign-up is worth about $80 to us.

**Data:** the made-up files in `samples/`, copied into a folder named `exports/`.

---

I found **$4,338 of spend that brought no trial sign-ups and is a clear cut**. That's out of **$34,027** total spend: $23,727 on Google, $3,876 on Meta and $6,425 on LinkedIn. Almost all of it is on Google. Two bigger items, about $7,700 together, I can't call yet because their conversion tracking is wrong, so I've listed them separately.

I used your $80 per trial sign-up as the bar. Expected sign-ups for a row = spend ÷ $80.

## What I read
- **Google:** Sep 1 – Nov 26, USD: campaigns, keywords, search terms (119 rows), negatives, conversion actions and change history. The search terms report covers $16,904 of $18,855 search spend (90%). The other $1,951 is hidden, and Performance Max ($4,871) isn't in that report at all.
- **Meta:** Oct 1 – Nov 26, 2 ad sets, 5 ads.
- **LinkedIn:** Sep 1 – Nov 26, 3 campaigns, 6 ads.
- **Also:** GA4 and the Tag Manager container, used to check tracking.
- The range ends yesterday, so a few late sign-ups may still come in.

## Tracking
- **Google Ads:** Trial sign-ups are counted (324 across 4 campaigns). **"Demo request" is overcounted.** Its tag fires on any page whose address contains `/contact`, not only the thank-you page. Google Ads shows 92 demo requests, while GA4's thank-you event (`generate_lead`) shows 58 from all sources combined. Below I only use trial sign-ups.
- **Meta:** Registrations are counted (93). **Purchase has never been recorded** (0 in every row), even though GA4 shows 37 purchases.
- **LinkedIn:** Likely double counting. Two "Trial sign-up" conversions are switched on, both are attached to 2 campaigns, and two tags fire them (one on the sign-up event, one on the `/welcome` page). LinkedIn reports 23 conversions; GA4 shows 9 sign-ups from LinkedIn.

## Waste, ranked by money
| # | What | Spend | Sign-ups | Expected at $80 | Call | Why |
|---|---|---|---|---|---|---|
| 1 | Template, calculator and how-to searches (broad-match searches in the Timesheet App ad group, Timesheets US) | $1,851.80 | 0 | 23 | **Cut** | People want a free template, not an app |
| 2 | Competitors campaign (whole) | $1,599.20 | 0 | 20 | **Cut** | No conversions in 87 days, bidding to maximise clicks at $7–9 a click. Includes $364 of "rotaply login" or "shiftbramble customer service" searches from the competitors' own customers |
| 3 | Airline, flight, pilot, cabin and film crew searches (Scheduling) | $516.70 | 0 | 6.5 | **Cut** | Not trades crews |
| 4 | "brindlecrew login", "sign in" and "support" (Brand) | $196.31 | 0 | 2.5 | **Cut** | Existing customers trying to log in |
| 5 | Job-seeker searches like "crew scheduling jobs" (Scheduling) | $105.60 | 0 | 1.3 | **Cut** | Job seekers |
| 6 | "timesheet app login" (Timesheets US) | $68.40 | 0 | 0.9 | **Cut** | People logging in to another app |
| 7 | Performance Max | $4,871.35 | 21 trials (+52 demos from the faulty tag) | 61 | **Fix → Check** | $232 per trial. It is learning from the faulty demo count |
| 8 | LinkedIn "Website conversions" campaign | $2,804.10 | 22 by LinkedIn's count, 9 by GA4's | 35 | **Check first** | Over the bar even by LinkedIn's own, likely doubled, count |
| 9 | Meta "Lookalike 1% \| Customers" ad set | $1,427.54 | 0 purchases, 9 registrations | – | **Fix** | Optimises for Purchase, which Meta has never recorded, so it can't learn |
| 10 | LinkedIn Lead gen | $3,020.40 | 27 form leads ($112 each) | – | **Check first** | These are form leads, not trials. How many became trials? |
| 11 | Timesheets CA (started Nov 2) | $223.20 | 0 | 2.8 | **Watch** | Becomes a Cut at about $240 with still no sign-up |

Small ones not counted as waste:
- **LinkedIn video ($600):** it was bought for views, and got 17,900.
- **Meta trials ad set:** working well, at $29 per registration.

## Negatives to add (Google)
All checked against every converting search term and active keyword: none would block them.
- **Timesheets | Search | US (campaign level):** `template`, `templates`, `printable`, `spreadsheet`, `calculator`, `calculators`, `meaning`, `clerk`, `nurse`, `jobs`, `login`, `"how to fill out"`. These cover $1,920.20 (rows 1 and 6).
- **Scheduling | Search | US:** `airline`, `airlines`, `flight`, `pilot`, `cabin`, `film`, `aviation`, `jobs`. These cover $622.30.
- **Brand | Search:** `login`, `"sign in"`, `support`. These cover $196.31.
- **Competitors** (only if you keep the campaign): `login`, `"customer service"`, `support`. These cover $364.20.

## Pauses and fixes
1. **Pause the broad `timesheet` keyword** (Timesheets US, added Oct 14). It spent $3,044.85 for 7 conversions, about $435 each. Since Oct 14, when it was added and the budget doubled from $100 to $200 a day:
   - Campaign cost per conversion went from $43 to $61.
   - The extra $3,961 bought 37 extra conversions, about $107 each.
2. **Pause the Competitors campaign**, or rebuild it with only the "alternative" keywords and a conversion-based bid strategy.
3. **Fix the Demo request tag** in Tag Manager. Fire it on `/contact/thanks` only, and set it to count one per click. Then give PMax 2–3 weeks on clean data before judging it.
4. **Meta Purchase:** that tag only fires on the billing success page of `app.brindlecrew.example`. Check that the pixel is actually present there. Until it is, switch the ad set to optimise for Complete registration. Don't pause its ads before something replaces them.
5. **LinkedIn:** turn off the old `/welcome` tag and the "Trial sign-up (copy)" conversion, then judge the campaign again.
6. **Smaller items to check:**
   - Scheduling has had Display Network on since Sep 9, switched on automatically by an auto-applied Google recommendation. Turn it off and turn off auto-apply.
   - Timesheets US targets "presence or interest", so it can show to people outside the US. Change it to presence only.

## Do not block
These words appear in converting searches or active keywords: `free`, `job`, `app`, `software`, `contractor(s)`, `construction`, `crew`, `gps`, `small business`, `employees`, `plumbing`, `landscaping`, `cleaning`, and anything containing `brindlecrew`.

You already block `free` in Scheduling, Competitors and CA. In Timesheets US, "free" searches convert at $20–48 per recorded conversion, so consider removing that negative from Scheduling.

## What these files can't tell you
- What's in the $1,951 of search spend Google hides, and which searches PMax matched.
- Whether the Meta pixel is on the app host.
- Which LinkedIn and PMax leads turned into trials or paying customers.
- How many of the brand login clicks would have reached you through the organic result anyway.

## Next step
I'd pause the broad `timesheet` keyword and add the template and calculator negatives first. That keyword is costing about $69 a day at roughly 5× your $80 target.

---

**Checked against the files: $4,338 of Cut spend counted once across six rows, $34,027 total spend, 90% search terms coverage, $232 per PMax trial, the $1,920.20, $622.30, $196.31 and $364.20 the negatives cover, and the $3,961 that bought 37 extra conversions after 14 Oct. None of the negatives blocks a converting search. One slip: searches with "free" converted at $20 to $48 each, not $20 to $32.**
