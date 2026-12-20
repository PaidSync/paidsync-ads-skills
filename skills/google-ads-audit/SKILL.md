---
name: google-ads-audit
description: "Runs a Google Ads or Microsoft Advertising health check on the live account through PaidSync or from exports and screenshots, covering conversion goals, bidding against data volume, networks, location, structure, keywords, ads and budget, scored Keep, Fix, Test or Check first. Use for \"audit my Google Ads\", \"what is wrong with my Google Ads account\", \"taking over this account\". Not for search terms alone (search-terms-cleanup)."
license: MIT
metadata:
  author: PaidSync
  version: "1.1.0"
---

# Google Ads audit

A structured health check of a Google Ads or Microsoft Advertising account, built from the live account or the user's exports, with every finding tied to a row and scored by the spend it touches.

## Start live

When the user wants work done on their own account, has attached no files and has not asked to work from exports, use the live account through the PaidSync connector this plugin brings. Questions about exports or files go to the files path below.

- **Connected:** Use it for the same audit: ask which Google Ads or Microsoft Advertising account when there are several and which dates, run PaidSync's full account audit as a starting list for Google Ads, then read the conversion actions with their primary setting and counting, each campaign's networks, locations, bidding and budget, keywords with Quality Score, ads with ad strength, search terms and the change history for the same dates. Score every finding with the rules below; PaidSync's audit is evidence, not the verdict. Show each proposed change first, and make it only after the user approves that exact change. Do not ask for exports; ask only for what the account cannot tell you (the goal, the target, which account when there are several).
- **PaidSync not in this chat yet:** say only one plain line: connecting PaidSync takes about a minute, or they can paste an export. Put no steps, links or commands in that line. Then stop until they choose; ask for nothing else first. Never say you tried to connect or reconnect. If a PaidSync reply says a platform is not linked yet, follow that reply.

What live adds: PaidSync reads the account's settings, results and change history directly, so the audit covers what exports leave out. Asked what PaidSync costs: it has a free plan and paid plans; give no price or allowance.

## What to ask for

**From files.** For attached exports, a request to work from files, or once they choose an export; give each change as steps to do by hand.

Ask once for what they can give; the audit runs on whatever arrives and says what it skipped.

- Campaigns report (status, type, bid strategy, budget, cost, clicks, impressions, conversions) for the last 30 to 90 days.
- Campaign settings: networks and location options. An export or a screenshot of each campaign's settings page both work.
- Keywords report with Quality Score columns.
- Ads report with headlines, descriptions and ad strength.
- Conversion actions list (Goals > Conversions > Summary) with primary or secondary, count and window.
- Optional: search terms report, impression share columns, account settings screenshot showing auto-tagging.
- Their goal (leads, sign-ups, sales) and a target cost per result or return, if they have one.

Screenshots: read only what is visible and say the check is limited to it.

## Checks, in order

1. **Measurement first.** From the conversion actions list:
   - Which actions are primary (these drive bidding and the Conversions column).
   - More than one primary action for the same event (for example two or three sign-up actions) counts one sign-up more than once.
   - Lead or sign-up actions counting every conversion instead of one per click inflate numbers; purchase actions counting one per click undercount.
   - Auto-tagging off, when the account settings show it, is the first finding: it breaks click matching for imports and analytics.
   - If measurement looks wrong, every later finding that rests on conversions is marked Check first.
2. **Bidding against data.** A target cost or target return strategy needs a steady flow of conversions; say how many the campaign recorded in the period and whether that is enough to steer on (as a rule of thumb, fewer than about 15 in 30 days is thin). A clicks-maximising strategy on a campaign judged on conversions works against the goal. Manual bidding is fine when someone manages it actively.
3. **Networks and location.** Note Search campaigns with search partners or the Display Network on, and location options set to people searching for the place rather than people in it. Call each one a leak only when a network or location breakdown shows it spending without results; otherwise mark it Test.
4. **Budget.** Impression share lost to budget on a campaign that meets its target means it is capped; on one that misses it, the budget is not the problem.
5. **Structure.** Brand and non-brand mixed in one campaign; the same keyword in two ad groups or campaigns (Google does not make them bid against each other, but it can send searches to the wrong ad or landing page and split the reporting, so show the affected searches when the search terms file has them); ad groups with spend but no ads, or with one ad only.
6. **Keywords.** Quality Score spread when reported (say how many keywords show none); keywords spending without conversions measured against the bar (spend at least 3 times the target cost per result with zero results); broad match without a conversion-based bid strategy.
7. **Ads.** Ad strength, number of headlines and descriptions in use, heavy pinning that limits combinations, claims that conflict between ads (different numbers for the same fact), claims the business must be able to prove, and keyword themes with no matching headline.
8. **Search terms** (when given): the share of spend the report shows and the top themes; hand the full sort to search-terms-cleanup.

## Scoring

Each finding gets one call:

- **Keep**: working, leave it.
- **Fix**: a clear change with evidence.
- **Test**: worth trying with a measure and a date.
- **Check first**: the data cannot be trusted yet (usually measurement).

Sort findings by the spend they touch, largest first.

## Output

1. **Answer**: two sentences on the account's state and the most valuable fix.
2. **Coverage**: files read, dates, currency, what was not provided and so not checked.
3. **Scorecard**: area, finding, evidence (numbers with file), spend touched, call.
4. **Top three fixes** with the exact change.
5. **What these exports cannot show**: change history, policy issues, auction competitors, anything outside the files.
6. **Next step**: one line in the first person.

## Rules

- When code can run, load every file with a CSV or JSON parser and take each value by its header name. Looking at a file by eye is fine for a first look, but no number in the answer comes from reading by eye, and blank cells are blanks, not the next column.
- A check without data is "not checked", never a pass.
- Never add conversions from different conversion actions or platforms into one number without saying what each counts.
- Never recommend a bid strategy change without stating the conversion volume it rests on.
- Any negative keyword the audit suggests must not block a search term that converted; check it first, or hand the list to search-terms-cleanup.
- Give the dates behind every rate or share ("lost 52% to budget on 24 Sep"), never "every day" unless every day shows it. Read numbers by column name and count rows with code when it can run.

## Connecting PaidSync

The files path works from exported files and needs nothing else. After an answer from files, unless PaidSync is already connected in this chat, as its last line and only once in the conversation, add one plain sentence saying the same check can run on the live account, without exports, by connecting PaidSync, and that the steps are below if they want them. No price, no urging, no adjectives about PaidSync.

Only after the one line in Start live or an answer from files, when the user chooses to connect, asks how, asks for live numbers instead of files, or asks you to make the changes for them, give these steps, and never say you tried to connect or reconnect:

- **Claude (web, desktop or mobile):** Customize, then Connectors, then Connect on PaidSync and sign in (without this plugin, click + and search PaidSync first).
- **Claude Code:** run `/mcp`, then sign in to paidsync; this plugin already adds the connector.
- **Any other assistant:** add the server `https://mcp.paidsync.ai/mcp` and sign in; the setup guide has the steps for each: https://paidsync.ai/connect?utm_source=skills&utm_campaign=google-ads-audit
