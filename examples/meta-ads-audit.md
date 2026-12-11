# meta-ads-audit: example run

**Question typed:** Audit our Meta ads please. Are any of the ads tired? Exports are in exports/meta. A trial sign-up is worth about $80 to us.

**Data:** the made-up files in `samples/`, copied into a folder named `exports/`.

---

**Answer:** One ad is slipping on every measure. "Video | Crew chaos 15s" went from $21.69 to $53.41 per trial sign-up between the first and second halves of the period, and it is the main reason the Interests ad set's cost per sign-up rose from $23 to $39. The bigger problem is the Lookalike ad set: it has spent $1,427.54 optimising for Purchases, and the export shows no purchases attributed to it at all.

## Coverage
- **Files:** `ads-by-day_2026-10-01_2026-11-26.csv` (236 rows, 5 ads, broken down by day) and `ad-sets.csv` (2 ad sets).
- **Dates and currency:** 1 Oct to 26 Nov 2026, in USD. Total spend was $3,875.89.
- **Target:** you value a trial sign-up at about $80, so I treat $80 as the most you can pay per sign-up and still break even.
- **Missing:** pictures of the ads, the value of a purchase, and learning or delivery status.
- **Caveat on frequency:** the file only has frequency per day, so "frequency" below means the average daily frequency. True frequency over the whole period would be higher.

## Scorecard
| Area | Finding | Evidence | Spend touched | Call |
|---|---|---|---|---|
| Signal | The Lookalike ad set optimises for **Purchase** and the export shows none attributed. Every cell in `Purchases` is blank and `Results` is blank on every row. | 0 purchases on $1,427.54. `Registrations completed` shows 9 sign-ups ($158.62 each, 7-day click). | $1,427.54 | **Check first**, then Fix |
| Signal | The Interests ad set optimises for Complete registration and gets about 10 a week. Meta says an ad set generally needs about 50 a week to finish learning. | 84 `Results` (= `Registrations completed`) in 57 days | $2,448.35 | Check first |
| Cost per result | Interests costs $29.15 per sign-up against your $80 value. That's good, but it's getting worse. | Oct 1–28: $23.27. Oct 29–Nov 26: $38.70. | $2,448.35 | Keep, and fix the creative |
| Attribution | The two ad sets use different windows: Interests is 7-day click or 1-day view, Lookalike is 7-day click only. | `Attribution setting` column | $3,875.89 | Fix (don't compare or add their results) |
| Budget | The Interests ad set gets $45 a day and the Lookalike ad set gets $30 a day. Both spend close to their caps ($42.95 and $28.55 a day). Almost 37% of spend goes to the ad set that isn't getting any conversions. | ad-sets.csv | $1,427.54 | Fix |
| Delivery | The Lookalike ad set has a higher CPM ($20.82 vs $18.37) and a lower click rate (0.95% vs 1.40%) than the Interests ad set. | Calculated from spend, impressions and link clicks | $1,427.54 | Test |

## Creative trend screen (first half vs second half of each ad's days)
| Ad | Reading | What moved |
|---|---|---|
| Video \| Crew chaos 15s (Interests) | **Needs a look** | Click rate fell 26% (1.68% → 1.24%). CPM rose 19% ($19.06 → $22.73). Daily frequency rose 22% (1.22 → 1.49). Cost per sign-up rose 146% ($21.69 → $53.41). Click rate dropped every single week, from 1.84% to 1.04%, and daily reach fell from about 1,340 to about 430. The last full week cost $114.94 per sign-up, but that's based on only 1 result. |
| Static \| Timesheets in two taps (Interests) | **Holding** | Everything moved by 7% or less. Cost per sign-up went from $26.25 to $27.95. |
| Carousel \| Payroll-ready exports (Interests, started 5 Nov) | **Holding** (early) | Over 22 days and 16,527 impressions, click rate is 1.58% → 1.52% and cost per sign-up is $48.41 → $34.98. That's only 7 sign-ups, so it's too early to judge. |
| Static \| Switch your crew in a day (Lookalike) | **Holding** on delivery | CPM and click rate moved by less than 4%. It has no purchases, so I can't judge it on results. |
| Video \| Owner story 30s (Lookalike) | **Holding** on delivery | Click rate is the lowest in the account (0.86%) and fell 5%. It has no purchases. |

**Refresh order:** 1. Video | Crew chaos 15s (Needs a look, the most spend in the last 7 days of any Interests ad). No other ad is Slipping or Needs a look, so nothing else is due for a refresh yet. The last 7 days can still gain sign-ups under the 7-day click window, so its latest cost per sign-up may come down a little.

Only Crew chaos is slipping, so this is a signal about one ad, not a pattern across the account. Its second half is still under $80 per sign-up overall, but the trend points over $80.

## Top fixes
1. **Lookalike ad set: confirm the Purchase event, then decide.** In Events Manager, check that the Purchase event fires, and check the ad set's delivery status.
   - If purchases really do happen but aren't tracked, fix the event before judging anything else.
   - If purchases are rare, switch the ad set to optimise for Complete registration, or move its $30 a day to Interests. Its last 14 days cost $79.07 per sign-up, which is right at your break-even.
   - Either change restarts learning, so make only one.
2. **Give Crew chaos a replacement before pausing it.** Add a new 15-second video to the Interests ad set, either a new hook or a recut. Once the new ad has had a week, cut Crew chaos's share of spend or pause it. Pausing it would still leave Timesheets and the Carousel running. Adding the new ad may send the ad set back into learning, so treat it as a test and make it the only change that week.
3. **Put both ad sets on the same attribution window,** so you can compare their cost per result fairly. Do it at the same time as fix 1, so that change only resets learning once.

## What these exports cannot show
- Meta's own creative fatigue flag and its quality, engagement and conversion rankings
- Whether the two audiences overlap
- Whether each ad set is still in learning
- How many trials turn into paid plans, which is what really decides whether $80 is the right number

## Next step
I'd start by checking the Purchase event in Events Manager, because $28 a day goes to that ad set and the export shows nothing coming back from it. Once you've confirmed whether the event fires, I can write the brief for the Crew chaos replacement video.

---

**Checked against the files: $3,875.89 spend, 84 and 9 registrations, $29.15 per sign-up rising from $23.27 to $38.70, the Crew chaos screen (click rate 1.68% to 1.24%, CPM $19.06 to $22.73, cost per sign-up $21.69 to $53.41, daily reach about 1,340 to 430), and the Lookalike ad set's $79.07 over its last 14 days. All match.**
