# sister-sites-overlap: example run

**Question typed:** We own Harbourline and FlowFix, and each brand's Google Ads account keeps showing the other in auction insights. How much are we bidding against ourselves, and how should we split the searches? Both accounts' exports are in exports/.

**Data:** the made-up files in `samples/home-services/harbourline/` and `samples/home-services/flowfix/`, copied into `exports/`.

---

**Overlap found: £2,609 per 30 days on searches both sites buy** (£7,914.70 from 1 Sep to 30 Nov: Harbourline £4,441.20, FlowFix £3,473.50). In Harbourline's auction insights, flowfix.example shows in 47.60% of the same auctions and ranks above Harbourline in 51.30% of them; in FlowFix's, harbourline.example shows in 55.90%. The numbers favour a split by service: FlowFix takes emergency searches, Harbourline takes boiler searches.

## What I read

- **Harbourline** (account 000-000-1101): campaigns £29,671.15; the search terms report shows £20,476.64 of it (69%), 114 rows.
- **FlowFix** (000-000-1202): campaigns £11,663.30; search terms £5,650.70 (48%), 25 rows.
- Auction insights and campaign location targets for both, 1 Sep to 30 Nov 2026, GBP.

Shared searches are 21.7% of Harbourline's search terms spend and 61.5% of FlowFix's. Hidden searches are not in either report, so the real overlap is at least this.

## Searches both sites buy, in the same places

| Search | Harbourline | FlowFix |
|---|---|---|
| emergency plumber manchester | 112 clicks, £772.80, 4 conv. | 95 clicks, £560.50, 10 conv. |
| emergency plumber leeds | 96, £595.20, 5 | 88, £492.80, 9 |
| emergency plumber near me | 70, £448.00, 3 | 64, £364.80, 6 |
| emergency plumber sheffield | 58, £330.60, 6 | 30, £171.00, 4 |
| emergency plumber bradford | 41, £262.40, 2 | 37, £199.80, 4 |
| emergency plumber stockport | 29, £185.60, 2 | 21, £119.70, 2 |
| 24 hour plumber leeds | 22, £143.00, 1 | 31, £176.70, 4 |
| boiler repair manchester | 71, £383.40, 6 | 52, £322.40, 2 |
| boiler repair leeds | 64, £320.00, 8 | 40, £248.00, 2 |
| boiler repair sheffield | 47, £230.30, 8 | 22, £138.60, 1 |
| boiler repair near me | 44, £224.40, 4 | 39, £222.30, 1 |
| boiler service leeds | 38, £167.20, 5 | 18, £97.20, 0 |
| plumbers near me (Harbourline's row reads "plumber's near me") | 33, £181.50, 1 | 28, £148.40, 1 |
| harbourline plumbing | 210, £155.40, 28 | 14, £58.80, 0 |
| flowfix | 9, £41.40, 0 | 250, £152.50, 31 |

**Same words, different places (left out of every total):** "emergency plumber" (Harbourline Leeds £104.40, FlowFix Lincoln £208.00) and "boiler repair" (Harbourline Doncaster £72.00, FlowFix Lincoln £130.00). FlowFix's Lincoln campaign targets only Lincoln, where Harbourline does not advertise, so these never meet in one auction.

**Cost per click, brand names left out:** Harbourline pays £5.85 on shared searches against £4.80 on searches only it buys; FlowFix £5.77 against £5.05. That gap is what bidding against each other looks like, though some of it is simply that emergency searches cost more.

## Groups

| Group | Harbourline | FlowFix | Winner |
|---|---|---|---|
| Emergency (emergency plumber, 24 hour plumber) | 428 clicks, £2,737.60, 23 conv., £119.03 each | 366 clicks, £2,085.30, 39 conv., £53.47 each | **FlowFix** |
| Boiler (repair, service) | 264 clicks, £1,325.30, 31 conv., £42.75 each | 171 clicks, £1,028.50, 6 conv., £171.42 each | **Harbourline** |
| "plumbers near me" | £181.50, 1 conv. | £148.40, 1 conv. | Too thin: test |
| Brand names | Its own name: 28 conv. | Its own name: 31 conv. | Each its own |

By region the gap is small: in Yorkshire, Harbourline £65.70 a conversion and FlowFix £62.96; in the North West, £102.81 and £85.83. By service it is two to four times. Conversions are shown side by side, not added, because the accounts may count leads differently.

## The split

1. **Recommended, by service:** FlowFix owns emergency searches, Harbourline owns boiler searches, each owns its brand name.
2. **By region:** the numbers do not favour it; neither site is clearly better in either region.
3. **Main site:** Harbourline takes all generic searches and FlowFix only its brand name. That would hand Harbourline the emergency searches FlowFix converts at less than half the cost.

## Negative lists, ready to approve

**Harbourline, list "Given to FlowFix", on every town campaign:**
- `"emergency plumber"`, `"24 hour plumber"`, `"burst pipe"`, `flowfix`
- Covers £2,883.40 and 24 conversions from 1 Sep to 30 Nov. Those emergency leads move to FlowFix, which converts the same searches at £53.47.
- Tested against every Harbourline search kept: no boiler, plumber, drains or brand search is blocked.

**FlowFix:**
- **Pause** FF \| Search \| Boiler Repair \| Yorkshire (£1,512.80, 9 conv.) and FF \| Search \| Boiler Repair \| North West (£1,450.20, 8 conv.), £174.29 a conversion together. Every search they buy is a boiler search in Harbourline's towns, so a negative list would empty them anyway. Pause, do not delete.
- **List "Given to Harbourline"** on the two Emergency Plumber campaigns: `"boiler repair"`, `"boiler service"`, `harbourline`. Today it catches "harbourline plumbing", £58.80 and no conversions; the rest stops boiler searches drifting in.
- **Not on FF \| Search \| Lincoln:** it would block "boiler repair" there, 2 conversions, in a town Harbourline does not serve.

**"plumbers near me":** leave it with both for now. To test, give it to one site in Manchester only for 3 weeks.

## The policy question

Google's unfair advantage policy stops one business from showing more than one ad in the same auction through several accounts or sites it controls. Ask your Google representative whether Harbourline and FlowFix count as one business under it, and what that allows. I can't answer that from the files.

## The 2-week check

- flowfix.example's overlap rate in Harbourline's auction insights, today 47.60%, and harbourline.example's in FlowFix's, today 55.90%: both should fall.
- Spend on shared searches, today £2,609 per 30 days: should fall.
- Cost per click on the searches each site keeps, today £5.85 at Harbourline and £5.77 at FlowFix: should drop.
- FlowFix emergency conversions (39 on shared searches) and Harbourline boiler conversions (31) should hold or rise, side by side.

## What these files cannot tell you

- Searches the reports hide: 31% of Harbourline's spend and 52% of FlowFix's.
- Whether Google already treats the two accounts as one business.
- Margins per site, and whether a customer who saw both ads would have booked either way.

You can also run this on the live accounts without exporting anything by connecting PaidSync; ask if you want the steps.
