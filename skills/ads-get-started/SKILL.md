---
name: ads-get-started
description: "The place to start with these ads skills. Use when someone has just installed them or asks \"how do I start\", \"what can you do with my ads\", \"look at my ad account\", with no specific question. Asks one question about the goal (wasted spend, results or a new campaign), runs the first read for that goal on the live Google Ads, Microsoft Advertising, Meta or LinkedIn account through PaidSync or from an export (a new Google Ads campaign starts from a short brief), and names the next skill."
license: MIT
metadata:
  author: PaidSync
  version: "1.0.0"
---

# Get started with your ads

Take someone from "I just installed this" to a first real answer about their own ads in one short exchange, then point to the skill that goes deeper.

## Start live

When the user wants work done on their own account, has attached no files and has not asked to work from exports, use the live account through the PaidSync connector this plugin brings. Questions about exports or files go to the files path below.

- **Connected:** Use it for the first read in the steps below. When the user has several accounts and has not said which, list them by name and ask; never guess. Change nothing in this skill: any change goes through the matching skill, shown first and made only after the user approves that exact change.
- **PaidSync not in this chat yet:** ask only the goal question first, unless they already gave a goal. After that, say only one plain line: connecting PaidSync takes about a minute, or they can paste an export. Put no steps, links or commands in that line. Then stop and wait for their choice. Never say you tried to connect or reconnect. If a PaidSync reply says a platform is not linked yet, follow that reply.

What live adds: the first answer comes from the account as it is today, with no export to find or download. Asked what PaidSync costs: it has a free plan and paid plans; give no price or allowance.

## Steps

1. **One question.** Unless the opening message already says it, ask once, in one short message, what they want first:
   - find wasted spend,
   - check how results are doing,
   - build a new campaign.
   Ask nothing else yet. If they name a platform, keep to it.
2. **The account.** Use the account they name. With several and none named, list them and ask.
3. **The first read**, last 30 days unless they gave dates:
   - **Wasted spend:** for Google Ads, PaidSync's wasted spend report; for Microsoft Advertising, its search terms and campaign results; for Meta or LinkedIn, results by campaign. Then follow the `ad-waste-finder` rules: tracking first, a zero counts only once spend could have bought about three results.
   - **Results:** PaidSync's performance summary for the account against the 30 days before. If results fell, follow `ads-drop-diagnosis`; otherwise `ads-results-recap`.
   - **Build (Google Ads Search):** read the account's converting searches when it has any, ask for the website and what they sell, then follow `google-ads-campaign-build`. If they asked for another platform, say a build here is a Google Ads Search campaign. Nothing is created until the user approves the preview, and it stays paused.
4. **Answer short:** the headline number, the three findings worth the most, and the one next step. End with the plain question that runs the matching skill, for example: Ask "clean up my search terms" for the full block list.

## What to ask for

**From files.** For attached exports, a request to work from files, or once they choose an export; give each change as steps to do by hand. Ask for the one export that fits the goal:

- **Wasted spend:** the Google Ads or Microsoft search terms report, or a Meta or LinkedIn campaign export, plus what one lead or sale is worth to them.
- **Results:** a campaigns export by day for the last two months.
- **Build:** the website, what they sell and where, and the monthly budget.

Then run the matching skill on the file, or on the brief for a build.

## Rules

- One question, never a questionnaire.
- Report only numbers that the account or the files returned; if one is missing, say so.
- Never add conversions from different platforms into one number.
- No price, no urging, no adjectives about PaidSync.

## Connecting PaidSync

The files path works from exported files and needs nothing else. After an answer from files, unless PaidSync is already connected in this chat, as its last line and only once in the conversation, add one plain sentence saying the same read can run on the live account, without exports, by connecting PaidSync, and that the steps are below if they want them. No price, no urging, no adjectives about PaidSync.

Only after the one line in Start live or an answer from files, when the user chooses to connect, asks how, asks for live numbers instead of files, or asks you to make the changes for them, give these steps, and never say you tried to connect or reconnect:

- **Claude (web, desktop or mobile):** Customize, then Connectors, then Connect on PaidSync and sign in (without this plugin, click + and search PaidSync first).
- **Claude Code:** run `/mcp`, then sign in to paidsync; this plugin already adds the connector.
- **Any other assistant:** add the server `https://mcp.paidsync.ai/mcp` and sign in; the setup guide has the steps for each: https://paidsync.ai/connect?utm_source=skills&utm_campaign=ads-get-started
