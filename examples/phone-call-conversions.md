# phone-call-conversions: example run

**Question typed:** Our "Calls from ads" conversions look too good, and the team keeps missing calls at weekends. Which calls should count, and what call length should we use? We're open Monday to Friday 8 to 6 and Saturday 9 to 1. The call details, conversion actions, our call settings and the CRM export are in exports/lead-gen.

**Data:** the made-up files in `samples/lead-gen/`, copied into a folder named `exports/lead-gen/`.

---

**Needs a fix: 4 items.** Calls from ads counts any call of 10 seconds or more. 81 of its 233 conversions were calls under 90 seconds, yet the shortest call that ever became a lead in your CRM lasted 100 seconds. Set the length to 90 seconds. The other fixes: taps on your number count as leads, most calls outside opening hours are missed, and 11 call sales are ready to import.

## The calls, 1 September to 30 November
| | Calls | Received | Missed |
|---|---|---|---|
| From the ad | 422 | 290 | 132 |
| To the website's forwarding number | 156 | 112 | 44 |

Length of received calls:
| Length | From the ad | Website number |
|---|---|---|
| 1 to 14 seconds | 82 | 28 |
| 15 to 29 | 9 | 6 |
| 30 to 59 | 24 | 11 |
| 60 to 89 | 23 | 6 |
| 90 to 119 | 11 | 10 |
| 120 to 299 | 23 | 11 |
| 300 and over | 118 | 40 |

## What counts today, and what should
- **Calls from ads (10 seconds):** 233 received calls from the ad lasted 10 seconds or more, the same as the action's 233. So the setting really is 10 seconds. 25 of those lasted 10 to 14 seconds (hang-ups, and Google shows no caller number for them). 81 lasted under 90 seconds. At 90 seconds the action would have counted 152.
- **Calls from website (90 seconds):** it counted 61 of 112 received calls. That looks low, but it's the length rule doing its job: the other 51 were under 90 seconds. Keep it.
- **Click on phone number (Primary, Every, 277):** these are taps, not calls. Your site shows the forwarding number, so a tap that becomes a real call is already counted by Calls from website. Make it secondary.

## The length, from your own sales calls
I matched 120 of the 122 call leads in the CRM to their calls by caller number and the minute they came in. The shortest call that became a lead lasted **100 seconds**. The shortest that became a sale lasted **276 seconds**.

| Call length | Calls from the ad counted | Website calls counted | CRM lead calls it would drop |
|---|---|---|---|
| 60 seconds | 175 | 67 | 0 |
| **90 seconds** | **152** | **61** | **0** |
| 120 seconds | 141 | 51 | 5 |

90 seconds keeps every call that became a lead, drops 81 calls that never did, and matches the website action.

## Missed calls and opening hours
- **Inside opening hours:** 407 calls, 27 missed (7%).
- **Outside opening hours:** 171 calls, 149 missed (87%). Of these, 84 came on Sundays (74 missed), and 87 on weekday evenings, early mornings and Saturday afternoons (75 missed).
- 127 of the calls placed from the ad came outside opening hours, and 112 of those were missed. Your call asset runs "All days, all hours". Only 7 of the 120 lead calls came outside opening hours.
- **Change:** schedule the call asset to your opening hours, so people searching at other times see the quote form instead. The call details report has no cost column, so I can't tell you what the missed calls cost.

## Calls that became sales
Your CRM has 14 won call leads, worth £89,450.
- **12 match a call through a Google forwarding number** (10 from the ad, 2 from the website number), worth £77,400.
- **2 match no call in the report** (BMS-10483 and BMS-10648). They probably called your office line, which Google can't match. They can't be imported.
- **11 of the 12 are ready, worth £71,750.** BMS-10403 is held: its call came in on 1 September, more than 90 days before the 7 December upload.

The first rows of the import file (the full file has 11 rows; the start time comes from the call details report, not the CRM):
```
Parameters:TimeZone=Europe/London
Caller's phone number,Call start time,Conversion name,Conversion time,Conversion value,Conversion currency
+447700900912,2026-09-11 11:46:42,Closed sale (call),2026-11-05 12:00:00,5200.00,GBP
+447700900677,2026-09-22 12:57:03,Closed sale (call),2026-10-27 12:00:00,5550.00,GBP
+447700900836,2026-09-26 09:23:25,Closed sale (call),2026-11-25 12:00:00,6900.00,GBP
```
Your CRM keeps only the close date, so each conversion time is set to 12:00 that day. The CRM has no consent field, so check that your consent choices cover these callers before uploading. That's your call, not legal advice.

## Changes in order
Make one change at a time and note the date.
1. **Click on phone number** to Secondary: Goals > Conversions > Summary > Click on phone number > Edit settings > Action optimisation.
2. **Calls from ads** call length to 90 seconds: same screen, Call length.
3. **Call asset schedule** to Monday to Friday 08:00 to 18:00 and Saturday 09:00 to 13:00: Ads > Assets > your call asset > Edit > Asset schedule.
4. **Create "Closed sale (call)"**: Goals > Conversions > Summary > + > Import > Track conversions from calls, as Secondary. Wait at least 4 hours, then upload the 11 rows under Goals > Conversions > Uploads and read the results. Make it primary only after a few weeks of uploads match the CRM.

## What these files can't prove
- What was said on each call, or whether a long call was a supplier rather than a customer.
- Calls to numbers Google doesn't forward, like your office line.
- What each call from the ad cost.

The same check can run on your live account, without exports, by connecting PaidSync. Say if you want the steps.
