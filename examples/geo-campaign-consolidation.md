# geo-campaign-consolidation: example run

**Question typed:** We run one Google Ads campaign per town we cover and most of them only get a few leads a month. Should we merge them, and how? The exports and our branch list are in exports/harbourline. A lead is worth about £75 to us.

**Data:** the made-up files in `samples/home-services/harbourline/`, copied into a folder named `exports/harbourline/`.

---

Yes, merge them, one region at a time. You have **24 town campaigns** (23 running, Rochdale paused on 14 Oct) and one brand campaign. In November the median running town campaign got **3 conversions**, none reached 30, and 18 of the 23 got 4 or fewer, so most bidders have almost nothing to learn from. Start with a shared portfolio bid strategy this week, then pilot one regional campaign for West Yorkshire.

## Today (1 Sep to 30 Nov, GBP)

**Conversions per running town campaign, 1 to 30 Nov:**

| Conversions | Campaigns | Which |
|---|---|---|
| 0 | 1 | Harrogate |
| 1 to 4 | 17 | Bradford, Wakefield, Huddersfield, Halifax, York, Hull, Rotherham, Doncaster, Barnsley, Salford, Stockport, Bolton, Oldham, Wigan, Birkenhead, Warrington, Blackburn |
| 5 to 9 | 1 | Preston |
| 10 to 29 | 4 | Leeds, Sheffield, Manchester, Liverpool |
| 30 or more | 0 | |

Over the full 91 days the 23 running campaigns got 360 conversions, a median of 9 each.

**Budget stuck in the wrong boxes:**
- **Limited by budget:** Sheffield loses 31.6% of impressions to budget and uses 99% of its £25 a day, at £43.29 per conversion. Liverpool loses 22.3% and uses 97% of £30 (£60.02). Bradford loses 12.4% and uses 86% of £15 (£90.81).
- **Underspending:** Harrogate uses 44% of its £10 a day, Salford 59% of £12, Halifax 62% of £10, Oldham 65% of £10, Birkenhead 67% of £10.

**Bidding:** 21 running campaigns each run their own Maximize conversions, and Leeds and Manchester each run their own Target CPA. None of them share what they learn.

**Looks bad, is fine:** Harrogate had no conversions in November, but it spent only £126.70 then. At £75 a lead that buys about 1.7 leads, so a zero says nothing yet.

## Quick win, nothing rebuilt

Put the 23 running town campaigns into **one Maximize conversions portfolio** now. Each keeps its budget, ads, call number and history; the bidding learns from all of them together. Expect a short learning period after the switch. Leeds and Manchester have their own targets, and the target values are not in the export: tell me what they are before they move, since a portfolio without a target would drop them. Once regions are merged, give each region its own portfolio.

## The grouping

By branch, because each branch already has its own phone number and towns in your branch list:

| Region (branch) | Campaigns | Cost | Conv. | Per conv. | Conv. a week |
|---|---|---|---|---|---|
| Leeds (West Yorkshire call centre) | 5 | £7,380.10 | 95 | £77.69 | 7.3 |
| Sheffield | 4 | £4,682.20 | 81 | £57.80 | 6.2 |
| Manchester (incl. paused Rochdale) | 7 | £8,240.25 | 81 | £101.73 | 6.2 |
| Liverpool | 3 | £4,372.00 | 56 | £78.07 | 4.3 |
| York | 3 | £2,748.35 | 28 | £98.16 | 2.2 |
| Preston | 2 | £1,735.85 | 20 | £86.79 | 1.5 |

Inside each regional campaign, one ad group per service (Emergency, Boiler, Plumber, Drains, as today). No product split: nothing in the files says a service needs its own budget.

## The pilot: West Yorkshire

It has the most conversions a week (7.3), so 2 to 3 weeks give about 15 to 22 to judge, and all five towns already share one number, 01632 960100.

| Old campaign | Budget a day | Cost | Conv. | Per conv. | Bidding |
|---|---|---|---|---|---|
| Search \| Plumber \| Leeds | £45.00 | £3,890.40 | 58 | £67.08 | Target CPA |
| Search \| Plumber \| Bradford | £15.00 | £1,180.55 | 13 | £90.81 | Maximize conversions |
| Search \| Plumber \| Wakefield | £12.00 | £902.30 | 9 | £100.26 | Maximize conversions |
| Search \| Plumber \| Huddersfield | £12.00 | £845.10 | 11 | £76.83 | Maximize conversions |
| Search \| Plumber \| Halifax | £10.00 | £561.75 | 4 | £140.44 | Maximize conversions |

**New campaign, built paused:** Search \| Plumber \| West Yorkshire.
- **Ad groups:** Emergency, Boiler, Plumber, Drains, with the best ads and keywords copied from the five campaigns. Town names in ads through location insertion.
- **Targeting:** Leeds, Bradford, Wakefield, Huddersfield and Halifax as town targets, people in or regularly in them. This replaces the Leeds campaign's 25-mile radius, which spent £505.75 in Selby and Skipton, where no branch works, with no conversions.
- **Assets:** call 01632 960100 (Bradford has no call asset today) and the Leeds branch location.
- **Budget:** £94 a day, the sum of the five.
- **Bidding:** Maximize conversions. If you want a target, use the region's real £77.69 or higher, not £75. A target below what the region actually costs starves it.

## The changes, one approval each

1. Confirm conversion tracking counts each lead once. No conversion actions file was given, so I could not check it.
2. Create the portfolio and move the 23 running town campaigns into it.
3. Build the West Yorkshire campaign, paused, and show you the preview.
4. On your yes: enable it, then pause the five old campaigns. Nothing is deleted.
5. Read it after 7 days for early signs, decide after 14 to 21 days, then do the next region (Sheffield or Manchester, at 6.2 a week).

## The scorecard

Baseline: the 21 days before the switch, 10 to 30 Nov in these files.

| 10 to 30 Nov | Cost per click | Click rate | Conv. rate | Conv. | Per conv. |
|---|---|---|---|---|---|
| The five West Yorkshire campaigns | £4.99 | 8.02% | 5.54% | 19 | £90.09 |
| All other running town campaigns | £4.92 | 7.73% | 5.39% | 55 | £91.18 |

Success after 2 to 3 weeks: the pilot's cost per conversion below its £90.09 baseline, at least as many conversions a day (19 in 21 days), and a better result than the other regions on the same dates. Late November ran above the 91-day average of £77.69, which is why the pilot is compared with the other regions over the same days and not only with its own past.

## What these files cannot tell you

- Whether tracking is right, and which conversions are calls or forms (no conversions by action file).
- Lead quality and how calls are answered.
- The Leeds and Manchester target values.
- How long the learning period will hold results back.

You can also run this on the live account without exporting anything by connecting PaidSync; ask if you want the steps.
