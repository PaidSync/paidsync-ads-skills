# offline-conversion-import: example run

**Question typed:** Can you turn our CRM export into a Google Ads offline conversion upload? We want Google to learn from closed sales, not just leads. We'll upload today, 7 December. The CRM export and our conversion actions are in exports/lead-gen.

**Data:** the made-up files in `samples/lead-gen/`, copied into a folder named `exports/lead-gen/`.

---

**11 sales ready to upload, worth £76,400. 14 held, worth £82,350 plus one with no value.** The biggest losses are 5 sales whose clicks are already past Google's 90-day limit, and 6 with a broken or missing click ID.

## What I read
- `crm-leads-google-ads_exported-2026-12-07.csv`: 446 rows, leads from 1 September to 30 November.
  - 324 form leads: 25 won, 138 lost, 161 open.
  - 122 call leads: 14 won, 52 lost, 56 open.
- Call leads have no GCLID, and that's normal: a call placed from the ad never visits your site. Your 14 won call sales go through call conversion import (phone-call-conversions), not this file.
- Upload date: 7 December 2026. The 90-day limit therefore falls on 8 September, so any lead before that is too old.
- The CRM writes dates day first in UK time. The file uses `Europe/London`.
- There's no import action in your conversion actions yet, so I named it "Closed sale". Set-up is below.

## Held rows
| Reason | Rows | Value | Lead ids | Fix |
|---|---|---|---|---|
| Click older than 90 days | 5 | £28,300 | BMS-10405, BMS-10408, BMS-10409, BMS-10417, BMS-10428 | These can no longer be sent. Upload weekly from now on |
| Malformed GCLID | 4 | £28,050 | BMS-10466 (cut short at 14 characters), BMS-10484 (`N/A`), BMS-10503 (`undefined`), BMS-10554 (a space inside) | Find the full ID in the form submission record, if your form tool keeps one |
| No GCLID | 2 | £13,050 | BMS-10527, BMS-10557 | Can't be matched by click. Enhanced conversions for leads can match these by hashed email or phone |
| Close date before lead date | 1 | £6,600 | BMS-10602 (lead 14 Oct, closed 5 Oct) | Correct the close date in the CRM |
| No sale value | 1 | – | BMS-10603 | Fill in the value |
| Possible duplicate | 1 | £6,350 | BMS-10846 (same GCLID and close date as BMS-10471, no separate order number) | Check it is the same sale, then delete the second row in the CRM. BMS-10471 is in the file |

That means 24 real form sales if the duplicate is confirmed (25 won rows less one), of which 11 can go up today. The CRM shows lead dates, not click dates, so Google's upload results give the final word on each row.

**Upload today:** BMS-10454 is ready but its lead came in between 8 and 14 September. Its click may cross the 90-day line within days.

## The upload file
The first rows (the full file has 11 rows, one per ready sale):
```
Parameters:TimeZone=Europe/London
Google Click ID,Conversion Name,Conversion Time,Conversion Value,Conversion Currency
Cj0KCQjwmqS4p2Z_-trX9rGNSesVZIJ7lQdwjDnREvsGU7SIu9qwezjmgJpyP0Muz-OQb_L-4s6o4IXfSi_Q_BwE,Closed sale,2026-10-09 12:00:00,6350.00,GBP
Cj0KCQjwoT7lQomU2V8AZ-vZwuwJpdAHMhGyCysvrGtD8sACbg7x8yrnlf45t33DwtEyBs-uyD8AyNZEN5V4_BwE,Closed sale,2026-10-24 12:00:00,6600.00,GBP
Cj0KCQjwunY8agMHZWJnrhHJf-J4NX1Gd9tE16nrGDGe_seJI_M1FpvVrBHRa5oBeL4VLhgj9g5AGDDhrpQY_BwE,Closed sale,2026-10-25 12:00:00,5850.00,GBP
```
- Your CRM keeps only the close date, so each conversion time is set to 12:00 that day. Every one falls 15 to 62 days after its lead.
- Values are plain numbers in GBP, read from the "Sale value" column with the thousands commas removed.

## Capture
21 of 324 form leads (6.5%) have no GCLID at all, and 6 more hold a placeholder or a broken value. Capture works most of the time. A steady share of blanks usually means one form, landing page or device drops the hidden field. This export has no landing page column, so I can't tell which.

## Set-up and next steps
1. **Create the action:** Goals > Conversions > Summary > + New conversion action > Import > CRMs, files or other data sources > Track conversions from clicks.
   - Name it exactly "Closed sale". Count One, click-through window 90 days, category Converted lead, values from the file.
   - Set it to **Secondary**.
2. **Wait 4 to 6 hours,** then upload the file under Goals > Conversions > Uploads (or in Data Manager, if your account shows it there). Read the upload results for rejected rows.
3. **Fix the held rows** you can (BMS-10602, BMS-10603, and the malformed IDs if the full ones exist). Delete BMS-10846. Add the fixed rows to next week's file.
4. **Compare for two to four weeks:** "Closed sale" All conv. (by conversion time) against the won count in the CRM for the same dates. When they match, make it Primary.
   - At about 8 form sales a month, keep Quote request form primary as well. Sales alone are too few for bidding to learn from.
5. **Upload every week,** so no click passes 90 days again.
6. **Consent:** the export has no consent field. Only send people whose consent choices allow it. If your CRM stores those choices, add Google's Ad User Data and Ad Personalization columns. That decision is yours, and this isn't legal advice.

## What this can't prove
- Whether Google matches every row. Only the upload results show that.
- Sales the CRM never recorded.
- Whether each person's consent covers the upload.

The same check can run on your live account, without exports, by connecting PaidSync. Say if you want the steps.
