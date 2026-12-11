# agency-weekly-check: example run

**Question typed:** Monday check. Which of our clients need us this week? The MCC weekly export, our targets sheet, the disapproved ads export and Meta for Copperleaf and Kestrel Ridge are in exports/agency.

**Data:** the made-up Northwind Paid Media files in `samples/agency/`, copied into a folder named `exports/`.

---

Two accounts need someone today: **Copperleaf Coffee Co** stopped recording conversions, and **Kestrel Ridge Roofing** is spending at 136% of its budget. Three need work this week (Fernvale Outdoor, Pinecrest Legal, Oakhurst Home Care), one to watch (Riverside Pet Supplies), and two are fine.

**What I read:** Google Ads weekly results for 8 accounts, 5 weeks from 2 Nov to 6 Dec 2026 (4 accounts in GBP, 4 in USD), the targets sheet (Google Ads budgets only), the disapproved and limited ads for the week of 30 Nov, and Meta weekly exports for Copperleaf (GBP) and Kestrel Ridge (USD). "Last week" below is 30 Nov to 6 Dec; "before" is the four weeks from 2 Nov. Weekly allowance = monthly budget x 12 / 52.

| # | Account | Tier | What | Evidence | Next step |
|---|---|---|---|---|---|
| 1 | Copperleaf Coffee Co | **Act today** | Tracking break | 0 conversions last week on 5,017 clicks; before: 411.5 a week on 5,025 clicks. Meta recorded 72 purchases last week (72.75 a week before) | Check the purchase conversion action and its tag today; until it is fixed, Smart Bidding is learning from zeros |
| 2 | Kestrel Ridge Roofing | **Act today** | Overspend | $6,288.40 last week, 136% of the $4,615.38 weekly allowance; run-rate $27,250 a month against $20,000 | Bring daily budgets back today, or get the client's yes to the higher spend |
| 3 | Fernvale Outdoor | **This week** | 6 disapproved ads | 5 in Search \| Knives & Multitools (Dangerous products or services (Weapons)), 1 in Search \| Camping Stoves (Destination not working). Clicks 6,120 against 7,441 a week before (-17.8%) | Fix the broken landing page; rewrite or appeal the knife ads within the weapons policy |
| 4 | Pinecrest Legal | **This week** | Underspend | 55% of the weekly allowance last week, 54% and 56% the two weeks before; run-rate $8,276 a month against $15,000. Clicks 156, down from 292 in the week of 2 Nov | Find what cut delivery from the week of 16 Nov in the change history |
| 5 | Oakhurst Home Care | **This week** | CPA up three weeks in a row | £50.03, £56.11, £64.41, £74.96 against a £60 target, on flat spend (£1,799.10 last week); conversions 36 down to 24 | Look at search terms and landing page for the last three weeks |
| 6 | Riverside Pet Supplies | **Watch** | One week under target ROAS | 331% last week against 350%; 397% over the four weeks before, no three-week trend | Look again next Monday |
| 7 | Larkspur Dental | Fine | | CPA £40.99 against £45; 98% of allowance | |
| 8 | Summit Payroll | Fine | | CPA $78.03 against $90; 98% of allowance | |

**Client sentences** (drafts for the account manager):
- **Copperleaf Coffee Co:** "Google Ads recorded no sales last week even though clicks held at about 5,000 and Meta kept recording sales as normal, so we're checking your purchase tracking today and will confirm once it's counting again."
- **Kestrel Ridge Roofing:** "Google Ads spent $6,288 last week, ahead of the $20,000 monthly budget, so we're bringing it back in line today unless you'd like to keep the higher spend, which brought 53 leads at $118.65 each."
- **Fernvale Outdoor:** "Google has stopped 6 of your ads, five for its rules on knives and one because the camping stoves page didn't load, so we're fixing the page and reworking the knife ads this week."
- **Pinecrest Legal:** "Spend has run at about half of your $15,000 monthly budget for three weeks, so we're finding out why this week and will come back with options to reach more people."
- **Oakhurst Home Care:** "Your cost per enquiry has risen three weeks running to £74.96 against our £60 target, so we're reviewing the searches and the page this week to bring it back down."
- **Riverside Pet Supplies:** "Return on ad spend dipped to 331% last week against your 350% target after four strong weeks, and we're keeping a close eye on it."

**Looks bad, is fine:**
- Summit Payroll: the week of 23 Nov had 17 conversions at $100.14 and 74% of allowance. That is US Thanksgiving week (inferred from the dates), and last week was back to 29 at $78.03.
- Larkspur Dental: two ads are Approved (limited) for Health in personalized advertising. They still served (4,120 and 2,875 impressions); the limit stops personalised audiences, which is normal for dental ads.
- Riverside Pet Supplies: one ad is Approved (limited) for Trademarks in ad text and still served 1,930 impressions.
- Kestrel Ridge Roofing on Meta: 60 leads last week against 59.75 a week before. The overspend is Google only. Meta's budget is not in the sheet, so its pace was not checked.

**What these files cannot tell you:**
- Why Copperleaf's tracking broke (a site or checkout change, a tag edit): open the conversion action's status and the site.
- Whether Kestrel Ridge or Pinecrest budgets were changed by agreement outside the sheet.
- Last week's lead counts may still rise a little as late conversions arrive.
- Meta pace and targets for all clients, and any platform not exported.

You can run this same check on the live accounts without exporting anything by connecting PaidSync; the steps are below if you want them.
