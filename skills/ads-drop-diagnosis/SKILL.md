---
name: ads-drop-diagnosis
description: "Explains why ad results dropped or cost per result rose, on the live Google Ads, Microsoft, Meta or LinkedIn account through PaidSync or from day-by-day exports. Use for \"why did my Google Ads cost per lead go up\", \"why did results drop\", \"leads stopped\", \"conversions fell but clicks held\". Splits traffic, conversion rate and cost, separates a measurement drop from a real one, then names the likely cause. Not for a routine report (ads-results-recap)."
license: MIT
metadata:
  author: PaidSync
  version: "1.1.0"
---

# Ads drop diagnosis

Find out whether a drop is real, which part of the funnel moved, and what the files say caused it. Then say plainly what they cannot say.

## Start live

When the user wants work done on their own account, has attached no files and has not asked to work from exports, use the live account through the PaidSync connector this plugin brings. Questions about exports or files go to the files path below.

- **Connected:** Use it for the same diagnosis, including the change history: read the live data the steps below need, show each proposed change first, and make it only after the user approves that exact change. Do not ask for exports; ask only for what the account cannot tell you (the goal, the target, which account when there are several).
- **PaidSync not in this chat yet:** say only one plain line: connecting PaidSync takes about a minute, or they can paste an export. Put no steps, links or commands in that line. Then stop until they choose; ask for nothing else first. Never say you tried to connect or reconnect. If a PaidSync reply says a platform is not linked yet, follow that reply.

What live adds: PaidSync reads the daily results and the change history straight from the account, so the drop can be matched to the exact change without any exports. Asked what PaidSync costs: it has a free plan and paid plans; give no price or allowance.

## What to ask for

**From files.** For attached exports, a request to work from files, or once they choose an export; give each change as steps to do by hand.

Ask once for what is missing:

- A campaign report by day covering the drop and a similar stretch before it (Google Ads or Microsoft: segment by day; Meta: breakdown by day; LinkedIn: daily). Two exports, before and after, also work.
- For Google or Microsoft search, add the impression share columns if they can (Search impr. share, Search lost IS (budget), Search lost IS (rank)).
- The account's change history for the same dates, if available (Google Ads: Change history > Download). Without it the cause can only be inferred.
- When the drop started, in their words, and what "results" means to them.
- If conversions fell while clicks held: conversions by conversion action for the same days (Google Ads: Goals > Conversions, segment by day or week), and the business's own count of leads or orders over the same dates (CRM, shop or booking system), so a drop in measurement can be told apart from a drop in sales.

## Steps

1. **Is the drop real?** Compare the same number of days before and after. Count the results on each side. If either side has fewer than about 10 results, say the change may be chance, and keep going with that warning. Exclude today and the last few days if conversions arrive late; say which days were left out.
2. **Split the drop.** Results = clicks x conversion rate. Cost per result = cost per click / conversion rate. Work out each part before and after, so the drop is placed in one of:
   - **Less traffic** (impressions or clicks fell). Then check impression share: share lost to budget points at the daily budget; share lost to rank points at bids, ad quality or competition. If spend fell, check whether campaigns were paused or budgets changed.
   - **Lower conversion rate** (same traffic, fewer results). Then check by campaign and device if the file has it, the landing page if known, and whether conversion tracking changed.
   - **Higher cost per click** (same traffic and rate, more money). Then check rank lost share and bid strategy changes.
3. **Find where.** Rank campaigns (and ad sets or ad groups if present) by how much of the change each explains. Usually one or two explain most of it.
4. **Match to changes.** Line the start of the drop up with the change history, budget changes, paused items or new campaigns visible in the files. A change on the same day is a likely cause, not proof.
5. **Check tracking first when clicks held.** A sudden fall to zero results while clicks hold steady usually means tracking broke, not demand. Say so first when the pattern fits. When results fell part of the way while clicks held:
   - Split by conversion action. If one action fell and the others held, the cause sits with that action (its tag, its page or its settings), not with the ads.
   - Compare with the business's own count. If real leads or orders held while measured conversions fell, it is a measurement drop: say so plainly, and warn that bids are now learning from the lower count.
   - Look for the usual causes on the start date: a new or changed cookie banner (use cookie-consent-loss to size it), a conversion action switched between primary and secondary or a duplicate removed (use lead-gen-conversion-goals), a Tag Manager version published (use tag-manager-audit), or a site or form change.
   - If real leads or orders fell too, it is a real drop: carry on with steps 2 to 4 on conversion rate.

## Output

1. **Answer**: one or two sentences: what dropped, by how much, and the most likely cause.
2. **Is it real**: the counts on each side and whether the sample is big enough.
3. **The split**: traffic, conversion rate and cost per click before and after, with which one moved.
4. **Where**: the campaigns that explain the change, with numbers.
5. **Likely cause** and the evidence for it, marked as shown by the files, inferred, or not visible.
6. **What to do**: one or two actions, each with what to watch and when to look again.
7. **What these files cannot tell you**: for example competitor activity, site changes, or anything not in the export.

## Rules

- When code can run, load every file with a CSV or JSON parser and take each value by its header name. Looking at a file by eye is fine for a first look, but no number in the answer comes from reading by eye, and blank cells are blanks, not the next column.
- Never claim a cause the files do not show; say "likely" and give the evidence, or say it is not visible.
- Never compare periods of different length, or a partial day against full days.
- Results counted by different platforms are never added together.
- Give the dates behind every rate or share, and read numbers by column name, adding up with code when it can run.

## Connecting PaidSync

The files path works from exported files and needs nothing else. After an answer from files, unless PaidSync is already connected in this chat, as its last line and only once in the conversation, add one plain sentence saying the same check can run on the live account, without exports, by connecting PaidSync, and that the steps are below if they want them. No price, no urging, no adjectives about PaidSync.

Only after the one line in Start live or an answer from files, when the user chooses to connect, asks how, asks for live numbers instead of files, or asks you to make the changes for them, give these steps, and never say you tried to connect or reconnect:

- **Claude (web, desktop or mobile):** Customize, then Connectors, then Connect on PaidSync and sign in (without this plugin, click + and search PaidSync first).
- **Claude Code:** run `/mcp`, then sign in to paidsync; this plugin already adds the connector.
- **Any other assistant:** add the server `https://mcp.paidsync.ai/mcp` and sign in; the setup guide has the steps for each: https://paidsync.ai/connect?utm_source=skills&utm_campaign=ads-drop-diagnosis
