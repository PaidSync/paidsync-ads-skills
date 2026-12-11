# lead-gen-conversion-goals: example run

**Question typed:** We install solar panels and batteries. Most sales close on a survey call after someone fills in our quote form or calls from the ad. Google Ads says we got over a thousand conversions since September, but the sales team says that's nowhere near the leads they work. Which conversions should count? Exports are in exports/lead-gen.

**Data:** the made-up files in `samples/lead-gen/`, copied into a folder named `exports/lead-gen/`.

---

**Needs a fix: 4 items.** Of the 1,178 conversions Google Ads reported from 1 September to 30 November, 561 are not new leads: 284 are a GA4 copy of your quote form and 277 are taps on your phone number. Both are primary, so Google has been bidding on them as if they were leads.

## Current list
| Action | Today | Source | Count | All conv. | State |
|---|---|---|---|---|---|
| Quote request form | Primary | Website | One | 323 | Fine |
| Brightmere Solar (web) generate_lead | Primary | Website (Google Analytics 4) | Every | 284 | **Possible duplicate** of the quote form |
| Calls from ads | Primary | Call from ads | One | 233 | **Call length too short**: counts any call of 10 seconds or more |
| Calls from website | Primary | Calls from website | One | 61 | Fine, counts calls of 90 seconds or more |
| Click on phone number | Primary | Website | Every | 277 | **Not a lead**: a tap, not a call |
| Brochure download | Secondary | Website | Every | 105 | Fine as secondary |
| Survey booked (online calendar) | Primary | Website | One | 0 | **Never records** |

The weekly file adds up to the same All conv. for every action, and its Conversions column adds up to the 1,178 in the campaign report.

- **GA4 generate_lead.** In all 14 weeks it was at or below the quote form, between 75% and 96% of it, and 88% across the period (284 against 323). A GA4 copy of the same form looks exactly like this, since GA4 loses some visits to consent choices and blockers. I'm calling it a possible duplicate because these files can't show both firing for the same visitor, but there is no second form for it to count.
- **Click on phone number.** It counts every tap, and a tap is not a call. Your site shows a Google forwarding number on every page, so when a tap turns into a real call of 90 seconds or more, Calls from website counts it again.
- **Calls from ads.** The call length is set to 10 seconds, so hang-ups count as leads. How far to raise it is a job for phone-call-conversions with your call details report.
- **Survey booked (online calendar).** Zero across all 91 days, and it doesn't appear in the weekly file at all. Its status, "No recent conversions", doesn't say why. Either the booking confirmation tag is broken, or nobody books online. Book one test survey and see if it records within a few hours, and ask the team whether anyone has booked online since September.

**Looks like a crash but isn't:** the week of 30 November shows 15 conversions, against 76 to 111 in other weeks. That "week" is a single day (30 November) in this export. 15 in one day is above the 12.85 a day of the 12 full weeks. The first week (from 31 August) holds 6 days. No drop.

## Target list
- **Primary:** Quote request form, Calls from ads (once the call length is raised), Calls from website. Later, closed sales sent back from your CRM.
- **Secondary:** Brightmere Solar (web) generate_lead (copies the form), Click on phone number (taps, counted again as calls), Brochure download (already), Survey booked (until a test booking records; then primary if the team works every booking).

## Before and after, 1 September to 30 November
| | Conversions | Cost per conversion |
|---|---|---|
| Today's primary actions | 1,178 | £17.62 |
| Target list | 617 | £33.63 |

Same spend, £20,751.65, so the leads cost what they always did. The new number is closer to the truth. The 617 still includes calls from ads counted at 10 seconds, so it will drop further when the call length goes up.

**One sentence for your boss or client:** "From this week Google Ads will report about half as many conversions, because it has stopped counting each quote form twice and stopped counting taps on our phone number. The number of real leads hasn't changed."

## Changes in order
Make one change at a time and note the date. To change an action: Goals > Conversions > Summary > the action > Edit settings > Action optimisation.
1. Set **Brightmere Solar (web) generate_lead** to Secondary.
2. Set **Click on phone number** to Secondary.
3. Set **Survey booked (online calendar)** to Secondary, then run the test booking.
4. Raise the call length on **Calls from ads** (phone-call-conversions sets the number).
5. If any campaign bids to a target cost per conversion, reset it from the clean numbers. Never keep a target set on the old count.

## What these files can't prove
- Whether the quote form tag fires once per real submission. That needs a test on the live site.
- Which leads became sales. That needs your CRM, and sending those sales back is offline-conversion-import.
- That GA4 and the form tag count the same visitors. The weekly pattern points that way, but it's not event-level proof.

The same check can run on your live account, without exports, by connecting PaidSync. Say if you want the steps.
