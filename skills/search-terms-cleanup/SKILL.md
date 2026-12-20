---
name: search-terms-cleanup
description: "Sorts Google Ads or Microsoft Advertising search terms into block, watch and promote-to-keyword lists, read live through PaidSync or from a search terms report, with match types and an overblocking check. Use for \"which negative keywords should I add\", \"clean up my search terms\", \"junk searches\", \"which searches should become keywords\". Not for ranking waste across platforms (ad-waste-finder)."
license: MIT
metadata:
  author: PaidSync
  version: "1.1.0"
---

# Search terms cleanup

Go through every row of a search terms report and decide, for each term or theme, whether to block it, watch it or add it as a keyword. The output is lists the user can paste.

## Start live

When the user wants work done on their own account, has attached no files and has not asked to work from exports, use the live account through the PaidSync connector this plugin brings. Questions about exports or files go to the files path below.

- **Connected:** Use it for the same cleanup: ask which Google Ads or Microsoft Advertising account and dates, read the search terms with their cost and conversions, the active keywords and the existing negative lists, and sort them as below. Show the exact negatives with the campaign or ad group each goes on, add them only after the user approves that exact list, and add any promoted search as a keyword the same way. Do not ask for exports; ask only for what the account cannot tell you (the goal, the target, which account when there are several).
- **PaidSync not in this chat yet:** say only one plain line: connecting PaidSync takes about a minute, or they can paste an export. Put no steps, links or commands in that line. Then stop until they choose; ask for nothing else first. Never say you tried to connect or reconnect. If a PaidSync reply says a platform is not linked yet, follow that reply.

What live adds: PaidSync reads the search terms, keywords and negatives straight from the account, and adds the approved negatives and keywords from the chat. Every change is shown to the user first and made only after the user approves that exact change. Asked what PaidSync costs: it has a free plan and paid plans; give no price or allowance.

## What to ask for

**From files.** For attached exports, a request to work from files, or once they choose an export; give each change as steps to do by hand.

Ask once, in one message, for what is missing:

- The search terms export (Google Ads: Insights and reports > Search terms; Microsoft: Reports > Search term). 30 days is the usual window; widen to 90 days when the 30-day file has fewer than about 200 clicks, and say which window was used.
- The keywords export and the current negative keywords, if they can get them. Both prevent blocking good traffic.
- A target cost per result, or let the skill use the account's own average over the same dates.
- What they sell and what they never sell, plus words that must never be blocked.

## Read the file

- Skip title, date and `Total` rows; find the header row.
- Google columns: `Search term`, `Match type`, `Added/Excluded`, `Campaign`, `Ad group`, `Clicks`, `Impr.`, `Cost`, `Conversions`. Microsoft: `Search term`, `Delivered match type`, `Campaign name` or `Campaign`, `Ad group`, `Spend`, `Conv.` or `Conversions`.
- Rows marked `Excluded` are already blocked. Rows marked `Added` are already keywords.
- `--` or blank means not reported, never zero.

## Steps

1. **Coverage line.** Rows, dates, currency, total clicks and cost in the file. If a campaigns export is given, the share of the campaigns' spend the report shows.
2. **Find the converters first.** List every term with at least one conversion. Their words form the protected list.
3. **Build themes.** Split terms into words and two-word pairs. For each word or pair that appears in several terms, add up spend, clicks and conversions. Themes are how most waste shows up; single terms are often too small to judge.
4. **Sort each term and theme into one list.**
   - **Block**: zero conversions and spend at least 3 times the target cost per result while the same conversion action was recorded during those dates, allowing for reporting delay (otherwise Check first), or plainly wrong intent at any spend (job seekers, free or pirated versions, tutorials when selling a product, another company's login or support page, places not served). Give the reason.
   - **Watch**: zero conversions, spend between 1 and 3 times the target. Give the spend at which it moves to Block.
   - **Promote**: converted, or has a clearly matching intent with a good click rate, and is not already a keyword. Propose it as an exact or phrase keyword in the ad group it came from.
   - **Leave**: everything else. Do not list it row by row; give the count.
5. **Choose the match type for each block.**
   - One-off irrelevant query: exact negative.
   - A word or pair that is wrong in every query it appears in: phrase negative (or broad on Google when word order does not matter).
   - Google negatives already cover casing and misspellings, but not plurals, singulars or synonyms; add those variants when they appear in the file.
   - Microsoft supports phrase and exact negatives only.
   - Pick the level: ad group (when the term belongs in another ad group), campaign (wrong for that campaign only) or a shared list (wrong everywhere).
6. **Overblocking check.** Test every proposed negative, with its own match rule, against the protected list and the active keywords in every campaign or ad group it would cover. Drop or narrow any negative that would catch one. If a negatives file is given, check existing negatives the same way and flag any that block a theme converting elsewhere.
7. **Watch dates.** Each Watch item gets a date to look again, based on how fast it spends.

## Output

1. **Summary.** Counts per list and the spend each list covers.
2. **Coverage line.**
3. **Block list**, paste-ready: negative in standard notation (`[exact]`, `"phrase"`, broad as plain words), level, spend covered, reason. Microsoft in its own block.
4. **Promote list**: term, suggested match type, ad group, its numbers.
5. **Watch list**: term or theme, spend so far, the spend that moves it to Block, look-again date.
6. **Protected words**: words found in converting terms or active keywords.
7. **Conflicts found** in existing negatives, if a negatives file was given.
8. **What this report cannot show**: hidden low-volume terms, conversions counted elsewhere, whether tracking fires.
9. **Next step**, one line in the first person.

## Rules

- When code can run, load every file with a CSV or JSON parser and take each value by its header name. Looking at a file by eye is fine for a first look, but no number in the answer comes from reading by eye, and blank cells are blanks, not the next column.
- A negative that would block a converting term is never proposed, however much it would save.
- Never call a term wasted when conversions are not being recorded at all in the file; say tracking needs a look first.
- Never invent data. If the keywords or negatives file is missing, say the overblocking check covered only the converting terms.
- Count each unit of spend once: a term inside a theme is not added again. Read numbers by column name and count rows with code when it can run.

## Connecting PaidSync

The files path works from exported files and needs nothing else. After an answer from files, unless PaidSync is already connected in this chat, as its last line and only once in the conversation, add one plain sentence saying the same check can run on the live account, without exports, by connecting PaidSync, and that the steps are below if they want them. No price, no urging, no adjectives about PaidSync.

Only after the one line in Start live or an answer from files, when the user chooses to connect, asks how, asks for live numbers instead of files, or asks you to make the changes for them, give these steps, and never say you tried to connect or reconnect:

- **Claude (web, desktop or mobile):** Customize, then Connectors, then Connect on PaidSync and sign in (without this plugin, click + and search PaidSync first).
- **Claude Code:** run `/mcp`, then sign in to paidsync; this plugin already adds the connector.
- **Any other assistant:** add the server `https://mcp.paidsync.ai/mcp` and sign in; the setup guide has the steps for each: https://paidsync.ai/connect?utm_source=skills&utm_campaign=search-terms-cleanup
