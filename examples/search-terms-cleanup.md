# search-terms-cleanup: example run

**Question typed:** Can you go through our Google Ads search terms in exports/google-ads and tell me which negative keywords to add, and which searches should become keywords? A trial sign-up is worth about $80 to us. We sell Brindlecrew, a crew scheduling and timesheet app for trades businesses like plumbers, electricians, cleaners and landscapers.

**Data:** the made-up files in `samples/`, copied into a folder named `exports/`.

---

I sorted all 119 search terms from 1 Sep to 26 Nov 2026 into three lists: searches to block, searches to watch and searches to add as keywords. I used **$80 per conversion as the target**, so a search with no conversions gets blocked once it has spent **$240** (3 × $80). Every number below came from parsing the CSVs with a script.

## Summary

| List | Items | Spend covered |
|---|---|---|
| **Block** | 26 negatives, catching 40 search terms | **$3,103** (18% of the spend in the search terms report) |
| **Promote** | 26 searches | $4,307 spent, 107 conversions (**$40 per conversion**) |
| **Watch / check first** | 2 items | ~$1,290 |
| Leave | ~53 terms | already keywords, converting well, or too small to judge |

**Coverage:** 119 rows in USD with 4,574 clicks and $16,904. That is 90% of the $18,855 your Search campaigns spent. PMax ($4,871) doesn't show up in this report.

**Caveat:** "Conversions" counts both **Trial sign-up and Demo request**, because both are set as Primary. The search terms report can't separate them, so any CPA figure here is trials plus demos.

## 1. Block list (paste-ready)

**New shared negative list, applied to all 5 Search campaigns:**
```
login
"sign in"
jobs
careers
clerk
meaning
"what is"
"how to"
"customer service"
```
- **Spend covered: $894**, mostly login searches ($546).
- **Login searches** are existing users or people looking for a competitor's login page. This includes `brindlecrew login` ($141 and 0 conversions in Brand) and `rotaply login`, `shiftbramble login` and `punchwick login`.
- **`jobs`** is currently blocked only in Brand, Competitors and CA, so job seekers are getting through in Timesheets US and Scheduling.
- **Plurals:** a broad negative `jobs` does **not** block "job", so `job site time tracking` and `job scheduling app` (both converting) are safe.

**Campaign level: Timesheets | Search | US and Timesheets | Search | CA**
```
template
spreadsheet
printable
calculator
form
format
example
codes
nurse
nannies
```
- **Spend covered: $1,727** (not counting searches the shared list already catches). These are people looking for a free spreadsheet, a calculator or a definition, not an app.
- `timesheet template`, `free timesheet template` and `timesheet spreadsheet template` alone cost $1,004 with 0 conversions.
- The calculator searches cost $413 and the printable ones $271.

**Campaign level: Scheduling | Search | US**
```
airline
flight
pilot
"cabin crew"
film
```
- **Spend covered: $469.** These are aviation and film crew searches, which Brindlecrew isn't for.

**Campaign level: Brand | Search**
```
"support phone number"
address
```
- **Spend covered: $13.** These are support lookups, not new trials.

**Overblocking check: passed.** I tested every negative, using its own match rule, against all 59 converting searches and all enabled keywords in the campaigns it would cover. Nothing was caught. I deliberately left out three words:
- **`free`:** free searches brought in 27 conversions at about $20–48 each.
- **`crew`:** it appears in most of your best searches.
- **`rotaply`:** `brindlecrew vs rotaply` converted in Brand.

## 2. Promote to keywords

All 26 have converted, aren't keywords yet, and cost less than $80 per conversion. Exact match is shown as `[ ]` and phrase match as `" "`.

| Keyword | Ad group | Clicks | Cost | Conv. | Cost/conv. |
|---|---|---|---|---|---|
| [contractor timesheet app] | Timesheet App | 64 | $316.80 | 9 | $35.20 |
| [timesheet app for employees] | Timesheet App | 96 | $393.60 | 8 | $49.20 |
| [best timesheet app for contractors] | Timesheet App | 47 | $253.80 | 6 | $42.30 |
| [best timesheet app] | Timesheet App | 61 | $280.60 | 6 | $46.77 |
| "construction crew timesheet app" | Timesheet App | 38 | $191.90 | 5 | $38.38 |
| [free timesheet app for small business] | Timesheet App | 41 | $141.45 | 5 | $28.29 |
| [timesheet app for subcontractors] | Timesheet App | 29 | $139.20 | 3 | $46.40 |
| "mobile timesheet app for field workers" | Timesheet App | 21 | $98.70 | 3 | $32.90 |
| [free timesheet app for contractors] | Timesheet App | 17 | $61.20 | 3 | $20.40 |
| [construction timesheet app free] | Timesheet App | 22 | $96.80 | 3 | $32.27 |
| "timesheet software" | Timesheet App | 46 | $188.60 | 3 | $62.87 |
| "timesheet app for construction workers" | Timesheet App | 24 | $93.60 | 2 | $46.80 |
| [time clock app for employees] | Time Clock App | 52 | $228.80 | 5 | $45.76 |
| "employee time clock app with gps" | Time Clock App | 24 | $122.40 | 4 | $30.60 |
| [free time clock app for small business] | Time Clock App | 33 | $122.10 | 4 | $30.52 |
| [employee time clock app free] | Time Clock App | 37 | $144.30 | 3 | $48.10 |
| "crew time tracking app" | GPS Time Tracking | 41 | $213.20 | 6 | $35.53 |
| [job site time tracking app] | GPS Time Tracking | 28 | $148.40 | 3 | $49.47 |
| "field employee time tracking software" | GPS Time Tracking | 21 | $113.40 | 3 | $37.80 |
| "landscaping crew time tracking" | GPS Time Tracking | 19 | $95.00 | 3 | $31.67 |
| "construction crew scheduling software" | Crew Scheduling | 37 | $236.80 | 5 | $47.36 |
| "crew scheduling app for contractors" | Crew Scheduling | 29 | $171.10 | 4 | $42.77 |
| "cleaning crew scheduling app" | Crew Scheduling | 18 | $102.60 | 3 | $34.20 |
| "landscape crew scheduling" | Crew Scheduling | 15 | $82.50 | 2 | $41.25 |
| [contractor job scheduling app] | Job Scheduling | 23 | $138.00 | 3 | $46.00 |
| "plumbing scheduling app" | Job Scheduling | 21 | $132.30 | 3 | $44.10 |

- The first 12 rows and the four Time Clock App rows go in **Timesheets | Search | US**. The last six go in **Scheduling | Search | US**.
- Trade-specific searches (cleaning, landscaping, plumbing, construction) convert at $31–47. That suggests a separate ad group per trade would be worth testing.
- I didn't promote the brand variants (`brindlecrew app`, `brindlecrew pricing`, etc.). Your phrase keyword `brindlecrew` already matches them.
- I also skipped `timesheet` ($316 per conversion) and `timesheet for employees` ($131 per conversion), because both are well over target.

## 3. Watch / check first

| Item | Spend so far | What next |
|---|---|---|
| **Competitors \| Search \| US**, the whole campaign | $1,087 after the login and customer service blocks, on 0 conversions | It has recorded no Google Ads conversion. GA4 shows 3 key events from it, of a type these files do not show. That's well over 3× target, but the cause is the keywords themselves (`rotaply` $327, `shiftbramble` $208, `punchwick` $97), not stray searches, so negatives can't fix it. I'd pause it, or rebuild it on a conversion-based bid strategy instead of Maximize clicks. |
| **Timesheets \| Search \| CA** | $205 (campaign total $223) on 0 conversions | **Check tracking first.** It has recorded no Google Ads conversion since it launched on 2 Nov; GA4 shows 1 key event from it, of a type these files do not show. It will pass $240 in about 2 days, so look again on **1 Dec**. |

## 4. Protected words
These appear in converting searches or active keywords, so they must not be used as negatives: free, crew, job, scheduling, time, tracking, clock, timesheet, app, software, construction, contractor(s), subcontractors, cleaning, landscape, landscaping, plumber, plumbing, field, gps, mobile, offline, phone, employee(s), small business, best, pricing, reviews, download, rotaply, brindlecrew, brindle.

## 5. Problems with your existing negatives
- **`free` (broad) is blocked in Scheduling | Search | US and Timesheets | Search | CA.** In Timesheets US, free searches brought in 27 conversions at $20–48 each. In CA, I'd remove it, since that campaign sells the same product as Timesheets US. In Scheduling, I'd test removing it.
- **`jobs`, `careers` and `nurse` are missing from some campaigns.** The shared list above fills the gap for jobs and careers, and the Timesheets block adds nurse.

## 6. Issues beyond search terms
- **The broad `timesheet` keyword**, added on 14 Oct, has spent **$3,045 for 7 conversions ($435 each)**. Most of the template and calculator junk comes in through it. The negatives will help, but I'd pause it and rely on the phrase keywords and the promoted terms above.
- **Display Network is on in Scheduling.** Google switched it on through an auto-applied recommendation on 9 Sep. Display clicks never show up in a search terms report, and they explain part of the $540 gap between the Scheduling campaign's spend and its search terms.

## 7. What this report can't show
- About 10% of Search spend went on low-volume searches Google doesn't list in the report.
- There's no search terms data for PMax.
- I can't tell trials from demos within these conversions.
- I can't confirm that tracking fires on the Canada and Competitors landing pages.

I'd start with the Timesheets US template, calculator and printable negatives plus the shared login and jobs list, since they cover the largest chunk of the $3,103 and none of them touches a converting search.

---

**Checked against the files: 119 terms, $16,904 of $18,855 search spend (90%), the $3,103 block total, all 26 promoted searches with their clicks, cost and conversions, and that no negative catches a converting search. Two slips: the four list amounts it gives add to $3,066, not its $3,103 total (the total is right), and it says it tested against 72 converting searches; the file has 59.**
