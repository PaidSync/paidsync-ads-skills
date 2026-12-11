# multi-location-ads: example run

**Question typed:** Which of our branches and towns are working? Our target is £75 a lead. The Google Ads exports and our branch list are in exports/harbourline.

**Data:** the made-up files in `samples/home-services/harbourline/`, copied into a folder named `exports/harbourline/`.

---

**Sheffield and Liverpool bring leads well under £75 and are both held back by budget. Manchester takes the biggest share of spend, 14.4%, for 11.4% of the leads at £102.75 each.** £1,550.02 went to towns no branch serves, £841.87 of it with no leads at all, and four campaigns show a missing or wrong phone number or address.

## What I read

Campaigns, user locations by campaign, call and location assets, location targets and your branch list, 1 Sep to 30 Nov 2026, GBP. 24 town campaigns (Rochdale paused since 14 Oct) cost £29,158.75 for 361 conversions, £80.77 each. The brand campaign is left out of the per-town numbers. The user locations rows add up exactly to the campaign totals.

## Per town

| Town | Cost | Share of spend | Conv. | Share of conv. | Per conv. | Lost to budget | Call |
|---|---|---|---|---|---|---|---|
| Manchester | £4,212.70 | 14.4% | 41 | 11.4% | £102.75 | 0.80% | **Over** |
| Leeds | £3,890.40 | 13.3% | 58 | 16.1% | £67.08 | 4.10% | On target |
| Liverpool | £2,640.90 | 9.1% | 44 | 12.2% | £60.02 | 22.30% | **Under** |
| Sheffield | £2,250.95 | 7.7% | 52 | 14.4% | £43.29 | 31.60% | **Under** |
| York | £1,240.80 | 4.3% | 17 | 4.7% | £72.99 | 5.60% | On target |
| Bradford | £1,180.55 | 4.0% | 13 | 3.6% | £90.81 | 12.40% | **Over** |
| Warrington | £1,120.40 | 3.8% | 5 | 1.4% | £224.08 | 9.80% | **Over, even on small numbers** (14.9 expected at £75) |
| Preston | £1,030.55 | 3.5% | 14 | 3.9% | £73.61 | 4.80% | On target |
| Stockport | £1,010.85 | 3.5% | 13 | 3.6% | £77.76 | 3.40% | On target |
| Doncaster | £980.25 | 3.4% | 12 | 3.3% | £81.69 | 5.10% | On target |
| Huddersfield | £845.10 | 2.9% | 11 | 3.0% | £76.83 | 2.80% | On target |
| Rotherham | £760.40 | 2.6% | 10 | 2.8% | £76.04 | 4.20% | On target |

**Too few to call (12 towns, under 10 conversions each):** Hull 8 (£138.17 each), Wakefield 9, Bolton 9, Barnsley 7, Birkenhead 7, Blackburn 6, Wigan 6, Salford 6, Oldham 5, Halifax 4, Harrogate 3, and Rochdale 1 (paused). Hull and Halifax lean over target; another month will tell.

## By branch

| Branch | Cost | Share of spend | Conv. | Share of conv. | Per conv. |
|---|---|---|---|---|---|
| Manchester | £8,240.25 | 28.3% | 81 | 22.4% | £101.73 |
| Leeds | £7,380.10 | 25.3% | 95 | 26.3% | £77.69 |
| Sheffield | £4,682.20 | 16.1% | 81 | 22.4% | £57.80 |
| Liverpool | £4,372.00 | 15.0% | 56 | 15.5% | £78.07 |
| York | £2,748.35 | 9.4% | 28 | 7.8% | £98.16 |
| Preston | £1,735.85 | 6.0% | 20 | 5.5% | £86.79 |

Sheffield and Manchester bring the same 81 leads; Manchester spends £3,558.05 more to get them.

## Spend where no branch serves

| Town | Campaign | Cost | Conv. | Why it showed there |
|---|---|---|---|---|
| Chorley | Manchester, Preston | £377.34 | 4 | Manchester's 20-mile radius; people regularly in Preston |
| Selby | Leeds | £272.33 | 0 | Leeds' 25-mile radius |
| London | Warrington | £246.49 | 0 | "Presence or interest" option |
| Skipton | Leeds | £233.42 | 0 | Leeds' 25-mile radius |
| Chester | Liverpool | £158.45 | 3 | Liverpool's 15-mile radius |
| Goole | Hull | £110.53 | 1 | People regularly in Hull |
| Birmingham | Warrington | £89.63 | 0 | "Presence or interest" option |
| Lancaster | Preston | £61.83 | 1 | People regularly in Preston |

Selby, Skipton, London and Birmingham: £841.87, no leads. Chorley, Chester, Goole and Lancaster brought 9 leads for £708.15: do your teams cover them? If yes, add them to the branch list; if not, exclude them.

## Overlapping targets

Three radius campaigns reach towns that have their own campaign. Google shows one ad per advertiser per search, so they do not bid against each other, but the neighbour's budget, ads and number answer those searches and blur each town's numbers.
- **Manchester** (20-mile radius): Salford, Stockport, Oldham and Bolton, £1,600.83 and 15 conversions. Only 55% of Manchester's spend (£2,316.98) is in Manchester.
- **Leeds** (25-mile radius): Bradford, Wakefield and Harrogate, £972.60 and 16 conversions.
- **Liverpool** (15-mile radius): Birkenhead, £316.91 and 5 conversions.
- **Warrington** also reaches Liverpool and Manchester, £134.45 and none.

## Assets

Campaigns with a problem spent £4,002.05 together.
1. **Bradford** has no call asset. Add 01632 960100, the West Yorkshire call centre.
2. **Hull** shows 01632 960400, the Sheffield number. Your list says York serves Hull: use 01632 960310.
3. **Stockport** shows 01632 960250, which is on no branch list. Use 01632 960200, the Manchester call centre, or tell me what that number is.
4. **Blackburn** has no location asset. Add the Preston branch.

**Looks wrong, is fine:** one number on several campaigns (01632 960100 on Leeds, Wakefield, Huddersfield and Halifax, and the same for the other call centres) matches your branch list.

## What to do

1. **Fix the four assets.** No money moves. Check the asset report again in a week.
2. **Warrington:** switch the location option to "people in or regularly in". That stops the £336.12 spent in London and Birmingham. Look again in two weeks.
3. **Leeds radius:** exclude Selby and Skipton (£505.75, no leads), or move Leeds to a town target.
4. **Budget, your call:** Sheffield and Liverpool lose 31.60% and 22.30% of impressions to budget at £43.29 and £60.02 a lead. Manchester has budget to spare at £102.75. Moving some of Manchester's daily budget to them is the change worth the most; I will show the exact amounts before anything changes.
5. **Overlaps:** exclude the neighbouring towns from the Manchester, Leeds and Liverpool radius campaigns, or merge each branch's towns into one campaign (geo-campaign-consolidation does that).

## What these files cannot tell you

- Whether calls were answered, and lead quality per branch.
- Your Business Profile listings themselves.
- Searches the reports hide, and whether a lead from a neighbour campaign was booked by the right branch.

You can also run this on the live account without exporting anything by connecting PaidSync; ask if you want the steps.
