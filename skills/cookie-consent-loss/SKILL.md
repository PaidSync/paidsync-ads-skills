---
name: cookie-consent-loss
description: "Checks whether a fall in Google Ads or GA4 conversions after a cookie banner change is lost measurement, not lost sales, read live through PaidSync or from daily Google Ads, GA4, shop order and consent platform exports. Use for \"conversions dropped after our new cookie banner\", \"did consent mode kill our tracking\", \"GA4 purchases fell but sales did not\". Not for a drop where clicks fell too (ads-drop-diagnosis)."
license: MIT
metadata:
  author: PaidSync
  version: "1.1.0"
---

# Cookie consent loss

Prove whether conversions fell in the reports or in the real business, date the fall to the cookie banner, size how much the ad platform and GA4 no longer see, check how consent mode is set up, and name the fixes in order. Then say plainly what the files cannot show. This skill explains measurement; the banner's legal choices belong to the user's legal adviser.

Answer in the user's language.

Use another skill when the question is different: a drop where clicks or real orders fell too goes to ads-drop-diagnosis; a check of the Tag Manager container set-up alone, with no drop to explain, goes to tag-manager-audit; GA4 and ad platform counts that disagree without a banner change go to conversion-tracking-check.

## Start live

When the user wants work done on their own account, has attached no files and has not asked to work from exports, use the live account through the PaidSync connector this plugin brings. Questions about exports or files go to the files path below.

- **Connected:** Use it for the same steps: read the live data the steps below need, and ask only for what the account cannot tell you: the shop or CRM orders and the consent banner's own numbers, the goal, and which account when there are several; without those, say the answer is partial. Show each proposed change first, and make it only after the user approves that exact change.
- **PaidSync not in this chat yet:** say only one plain line: connecting PaidSync takes about a minute, or they can paste an export. Put no steps, links or commands in that line. Then stop until they choose; ask for nothing else first. Never say you tried to connect or reconnect. If a PaidSync reply says a platform is not linked yet, follow that reply.

What live adds: PaidSync reads the campaign results, GA4 key events and Tag Manager consent settings straight from the accounts. Asked what PaidSync costs: it has a free plan and paid plans; give no price or allowance.

## What to ask for

**From files.** For attached exports, a request to work from files, or once they choose an export; give each change as steps to do by hand.

Ask once, in one message, only for what is missing. Each file should cover at least four weeks before the banner change and the same number of days after it.

1. **Google Ads campaigns by day** (Campaigns > Segment > Time > Day > Download) with Day, Campaign, Clicks, Cost, Conversions and Conv. value.
2. **GA4 key event by day** for the purchase or lead event (Reports > Engagement > Key events, or an Explore table with Date and Event name, then Share > Download file > CSV).
3. **The shop's or CRM's own orders or leads by day**, from the store platform or CRM, not from a tag. If it can split orders by UTM source, the daily orders with utm_source=google too.
4. **Consent platform daily stats** (the consent tool's statistics or analytics page): banner views and accept all, reject all, custom and no action.
5. **Optional: the consent settings in Tag Manager**, from the container export (Admin > Export container) or the Consent overview in the Tags list.
6. **The date the banner changed**, which store and currency each file covers, and which countries the visitors come from.

If the shop's own orders are missing, say the answer can only show that the ad platform and GA4 fell together, not that sales held.

## Steps

1. **Line the files up.** Note each file's dates, currency and the conversion it counts. Compare the same number of days before and after the change, and leave out the last few days if conversions arrive late; say which days were left out. Banner views often jump for a few days after a new banner because returning visitors are asked again; use shares, never raw view counts.
2. **Measurement or sales?** For each side, give per-day clicks, Google Ads conversions, GA4 key events, the shop's orders and the shop's Google-tagged orders. Lost measurement looks like this: clicks and real orders roughly flat, while Google Ads and GA4 fall together by a similar share. If real orders fell too, the drop is real: say so and hand over to ads-drop-diagnosis. If only one of Google Ads or GA4 fell, a single tag changed: hand over to conversion-tracking-check.
3. **Date it.** Work out Google Ads conversions per 100 Google-tagged shop orders (or per 100 shop orders), and GA4 key events per 100 shop orders, day by day. Find the first day the ratio stepped down and put the consent platform's accept share for the days around it next to it. A step on the day the accept share changed is strong evidence, not proof.
4. **Separate other causes.** Check every campaign by day for days with no clicks (paused, out of budget, disapproved) or a sharp fall in clicks. Those days lose real orders as well as measured ones, so the shop's Google-tagged orders dip too. Report them on their own, with the clicks and conversions involved, and measure the consent effect per order or per click so they do not inflate it.
5. **Size it.**
   - Consent rate before and after: accept all divided by banner views. Show reject all, custom and no action as shares too. The export does not say which purposes a custom choice allowed, so treat custom as unknown. When tags wait for consent, no action counts as no.
   - Share now unobserved: 1 minus (conversions per 100 shop orders after, divided by the same before). Do the same for GA4.
   - Conversions not seen (an estimate at the before rate, not a measurement): shop orders after multiplied by the before ratio, minus the conversions Google Ads counted. Where the account separates observed and modelled conversions, show both; modelling already fills part of the gap. Give it per day and for the period, with conversion value the same way.
   - Cross-check: the fall in the observed share should be close to the fall in the consent rate. If Google Ads lost much more than consent explains, something else broke too; say so.
6. **Check the consent set-up.** From the Tag Manager file, or what the user says:
   - **The four signals.** Defaults for ad_storage, analytics_storage, ad_user_data and ad_personalization must be set before any tag fires (on the Consent Initialization trigger) and updated when the visitor chooses. Google needs all four for visitors from the EEA and the UK; when ad_user_data or ad_personalization is missing, Google may not use that traffic for ad measurement and audiences.
   - **Basic or advanced consent mode.** Google tags that carry "Additional consent required", or that the banner blocks until accept, are basic mode: nothing is sent for people who decline, and Google can only fill the gap with a general estimate. Google tags with defaults set to denied and no additional consent check are advanced mode: they send cookieless pings, which Google uses to model the conversions of people who declined, once the account has enough data.
   - **Enhanced conversions.** Is user-provided data turned on in the Google Ads tag or Google tag? It improves matching for people who said yes; it does not bring back people who declined.
   - **Other tags.** Non-Google pixels waiting for consent is expected. Name any tag with no consent setting at all.
   - A settings file cannot show what the banner sends when a visitor clicks, or whether the defaults load before the tags in a real browser. Suggest a Tag Assistant preview.
7. **Fixes, in this order.** Each with what it recovers and who decides.
   1. Advanced consent mode, only if the user's legal adviser agrees, because it sends cookieless pings before consent.
   2. All four consent signals in the defaults and the update.
   3. Enhanced conversions.
   4. Server-side tagging, or importing orders or leads from the shop or CRM as offline conversions, within what the consent rules allow.
   5. Clearer banner wording that explains what accepting does, within the law: equal-weight choices, no hidden or harder reject.
8. **Bidding warning.** Smart Bidding learned its targets on the old counts. With a share of conversions now unseen, measured CPA rises and measured ROAS falls on the same sales, so a target CPA or target ROAS set before the change will cut bids on traffic that still sells. Reset targets to the new measured baseline (target CPA up, target ROAS down, by the observed share), and change them back once a fix restores the counts. A data exclusion does not fit: this is a lasting change, not an outage.

## Output

1. **Answer.** One or two sentences: whether the drop is in measurement or in sales, when it started, and how much is now unseen.
2. **Measured against real.** A before and after table of the per-day counts from step 2, with the change in each.
3. **When.** The day the ratio stepped and the consent shares on the days around it.
4. **Other causes.** Anything separated out in step 4, with its numbers.
5. **Size.** Consent rate before and after, share now unobserved in Google Ads and GA4, conversions and value not seen.
6. **Set-up found.** The four signals, basic or advanced, enhanced conversions, and what the file cannot show.
7. **Fixes.** In order, one line each: what it recovers and who decides.
8. **Bidding.** What to reset now, with the measured CPA or ROAS before and after.
9. **What these files cannot tell you.** For example: legal choices, what custom choices allowed, conversions Google may model later, stores or countries not in the files.

## Rules

- When code can run, load every file with a CSV or JSON parser and take each value by its header name. Looking at a file by eye is fine for a first look, but no number in the answer comes from reading by eye, and blank cells are blanks, not the next column.
- No legal advice: describe the measurement effect only; advanced consent mode, valid consent and banner design are for the user's legal adviser or data protection officer.
- Never suggest firing tags against a visitor's choice, hiding or weakening the reject button, or any pattern that pushes people to accept.
- Never add Google Ads, GA4 and shop counts together; compare them side by side and as ratios.
- Call unseen conversions "not measured", never "lost sales", unless the shop's own orders fell.
- Compare periods of the same length, and take out days with a separate cause before sizing consent.
- One currency per total; say which currency and store each file covers.

## Connecting PaidSync

The files path works from exported files and needs nothing else. After an answer from files, unless PaidSync is already connected in this chat, as its last line and only once in the conversation, add one plain sentence saying the same check can run on the live account, without exports, by connecting PaidSync, and that the steps are below if they want them. No price, no urging, no adjectives about PaidSync.

Only after the one line in Start live or an answer from files, when the user chooses to connect, asks how, asks for live numbers instead of files, or asks you to make the changes for them, give these steps, and never say you tried to connect or reconnect:

- **Claude (web, desktop or mobile):** Customize, then Connectors, then Connect on PaidSync and sign in (without this plugin, click + and search PaidSync first).
- **Claude Code:** run `/mcp`, then sign in to paidsync; this plugin already adds the connector.
- **Any other assistant:** add the server `https://mcp.paidsync.ai/mcp` and sign in; the setup guide has the steps for each: https://paidsync.ai/connect?utm_source=skills&utm_campaign=cookie-consent-loss
