# Free Google Ads and Meta Ads skills for Claude Code, Codex, Cursor and claude.ai

Twenty free PPC skills that audit, fix and build Google Ads, Meta Ads, LinkedIn, GA4 and Tag Manager on your live accounts through the PaidSync connector this plugin brings, or from the exports you already have: wasted spend, search terms to block, creative fatigue, conversion tracking gaps, which conversions should count, call and offline conversions, cookie consent losses, location campaigns, sister sites bidding against each other, an agency's weekly client check, budget pacing, a results report and a full Search campaign build. No connection? Give the agent a CSV and it answers with the numbers behind every finding.

They work in Claude Code, Codex, Cursor, Gemini CLI, claude.ai and any agent that reads `SKILL.md` files. Every skill says plainly what the data cannot prove. Sample exports and a full example answer for each skill (the new campaign build excepted, its example is to follow) are in this repo, so you can see the result before you install anything.

## Install

One command, from the folder you work in:

```bash
npx skills add PaidSync/paidsync-ads-skills
```

Pick skills and agents when asked, or install them all for every agent in one go:

```bash
npx skills add PaidSync/paidsync-ads-skills --skill '*' -a claude-code -a codex -a cursor -a gemini-cli -y
```

In a project, Claude Code reads them from `.claude/skills/`; Codex, Cursor and Gemini CLI read `.agents/skills/`. Add `-g` to install them for every project.

As a Claude Code plugin (all skills, updated with the repo):

```
/plugin install paidsync-ads-skills --marketplace PaidSync/paidsync-ads-skills
```

On older Claude Code versions, add the marketplace first: `/plugin marketplace add PaidSync/paidsync-ads-skills`, then `/plugin install paidsync-ads-skills@paidsync-ads-skills`.

As a Gemini CLI extension:

```bash
gemini extensions install https://github.com/PaidSync/paidsync-ads-skills
```

Other ways:

- **claude.ai**: run `scripts/package-claude-zips.sh` to make one zip per skill, then go to Customize > Skills, click +, choose Create skill, then Upload a skill. Code execution must be on in Settings > Capabilities.
- **Claude Code by hand**: copy a folder from `skills/` into `.claude/skills/` in your project, or `~/.claude/skills/` for every project.
- **Codex, Cursor or Gemini CLI by hand**: copy a folder into `.agents/skills/` in your project. For every project, use `~/.agents/skills/` (Codex), `~/.cursor/skills/` (Cursor) or `~/.gemini/skills/` (Gemini CLI).

Then ask in plain words, for example "Where am I wasting money? The exports are in exports/". The agent picks the skill.

Google Search Console skills (indexing check, queries and pages losing clicks, page CTR fixes, sitemap and robots.txt check) are a separate plugin in this repo, Google Search Console by PaidSync.ai: `/plugin install paidsync-search-console-skills@paidsync-ads-skills`. See [plugins/google-search-console](plugins/google-search-console/README.md).

## The skills

| Skill | Ask | What you get | Example |
|---|---|---|---|
| [`ads-get-started`](skills/ads-get-started/SKILL.md) | "How do I start?" | One question about your goal, then a first read of your live account (or an export) and the skill to ask next | example to follow |
| [`ad-waste-finder`](skills/ad-waste-finder/SKILL.md) | "Where am I wasting money?" | Spend that brought nothing back, ranked in dollars, with paste-ready negatives and pauses | [example](examples/ad-waste-finder.md) |
| [`search-terms-cleanup`](skills/search-terms-cleanup/SKILL.md) | "Clean up my search terms" | Every search sorted into block, watch or add as a keyword, with each negative tested against your converting searches | [example](examples/search-terms-cleanup.md) |
| [`google-ads-audit`](skills/google-ads-audit/SKILL.md) | "Audit my Google Ads account" | A health check of Google Ads or Microsoft Advertising, each finding marked Keep, Fix, Test or Check first | [example](examples/google-ads-audit.md) |
| [`meta-ads-audit`](skills/meta-ads-audit/SKILL.md) | "Audit my Meta ads" or "Are my ads tired?" | A Facebook and Instagram health check with a creative fatigue screen: which ads are slipping, by how much, and which to refresh first | [example](examples/meta-ads-audit.md) |
| [`conversion-tracking-check`](skills/conversion-tracking-check/SKILL.md) | "Why does GA4 show fewer conversions than Google Ads?" | Which gaps between GA4 and the ad platforms are real and which come from counting rules | [example](examples/conversion-tracking-check.md) |
| [`tag-manager-audit`](skills/tag-manager-audit/SKILL.md) | "Check my GTM container" | Tags on the wrong trigger, double counting and missing consent settings in a Tag Manager export | [example](examples/tag-manager-audit.md) |
| [`ads-drop-diagnosis`](skills/ads-drop-diagnosis/SKILL.md) | "Why did my results drop?" | The drop split into traffic, conversion rate and cost, then the likely cause named | [example](examples/ads-drop-diagnosis.md) |
| [`ads-results-recap`](skills/ads-results-recap/SKILL.md) | "Write this month's ads report" | A one-screen report across platforms for an owner, a boss or a client | [example](examples/ads-results-recap.md) |
| [`ad-budget-pacing`](skills/ad-budget-pacing/SKILL.md) | "Will we overspend this month?" | Where spend lands by month end and the daily budget moves that keep you on target | [example](examples/ad-budget-pacing.md) |
| [`ad-copy-writer`](skills/ad-copy-writer/SKILL.md) | "Write new ads from what works" | New ad text built from what already wins in the account, every line counted against the platform limit | [example](examples/ad-copy-writer.md) |
| [`geo-campaign-consolidation`](skills/geo-campaign-consolidation/SKILL.md) | "We have a campaign per town, should we merge them?" | How thin each campaign's data is, a portfolio bid strategy quick win, then a paused pilot region with its budget, bid target and a 2 to 3 week scorecard | [example](examples/geo-campaign-consolidation.md) |
| [`multi-location-ads`](skills/multi-location-ads/SKILL.md) | "Which of our branches are working?" | Results per town and branch against your cost target with sample-size warnings, spend where no branch serves, overlapping targets, and missing or wrong call and location assets | [example](examples/multi-location-ads.md) |
| [`sister-sites-overlap`](skills/sister-sites-overlap/SKILL.md) | "Are our two brands bidding against each other?" | The searches both of your sites buy, the spend exposed, which site should own each group of searches, and a negative list per site | [example](examples/sister-sites-overlap.md) |
| [`lead-gen-conversion-goals`](skills/lead-gen-conversion-goals/SKILL.md) | "Which conversions should Google bid on?" | For businesses that close sales by phone: which conversion actions are primary and which secondary, with duplicates, phone taps and dead actions found and the before and after count | [example](examples/lead-gen-conversion-goals.md) |
| [`phone-call-conversions`](skills/phone-call-conversions/SKILL.md) | "Are my call conversions right?" | Which calls count, the call length set from your real sales calls, missed and out-of-hours calls, and the calls that became sales ready to import | [example](examples/phone-call-conversions.md) |
| [`offline-conversion-import`](skills/offline-conversion-import/SKILL.md) | "Send our closed sales back to Google Ads" | A checked upload file built from your CRM export, with every held row and the reason, plus the import action set-up | [example](examples/offline-conversion-import.md) |
| [`cookie-consent-loss`](skills/cookie-consent-loss/SKILL.md) | "Did our new cookie banner cut our conversions?" | Whether the drop is lost measurement or lost sales, how much Google Ads and GA4 no longer see, the consent mode set-up and the fixes in order | [example](examples/cookie-consent-loss.md) |
| [`google-ads-campaign-build`](skills/google-ads-campaign-build/SKILL.md) | "Build me a Google Ads campaign" | A complete Search campaign: settings, ad groups, exact and phrase keywords from searches that already convert, ads with every line counted, tested negatives and assets, ready to paste or to build paused | example to follow |
| [`agency-weekly-check`](skills/agency-weekly-check/SKILL.md) | "Which clients need me this week?" | Every client account in one table ranked Act today, This week, Watch or Fine, with the number behind each call and a sentence to send each flagged client | [example](examples/agency-weekly-check.md) |

Each skill does one job. Where two sound close, this is how they split:

- "What should I cut?" across platforms, in money: `ad-waste-finder`. "Which searches should I block or add?": `search-terms-cleanup`.
- "Why did results drop?": `ads-drop-diagnosis`. "How did we do this month?": `ads-results-recap`.
- "Do my conversion numbers add up across GA4 and the ad platforms?": `conversion-tracking-check`. "Is my Tag Manager container set up right?": `tag-manager-audit`.
- "Audit my account": `google-ads-audit` or `meta-ads-audit`, by platform. "Build a new campaign": `google-ads-campaign-build`.
- "Which conversions should count as leads?": `lead-gen-conversion-goals`. "Which calls should count, and how long?": `phone-call-conversions`. "Send our CRM sales back to Google": `offline-conversion-import`.
- "Conversions fell after our cookie banner change, but sales did not": `cookie-consent-loss`. Conversions fell and clicks fell too: `ads-drop-diagnosis`.
- "Should we merge our town campaigns?": `geo-campaign-consolidation`. "How is each branch or town doing?": `multi-location-ads`. "Do our own sites bid against each other?": `sister-sites-overlap`.
- "Which of my clients need me this week?": `agency-weekly-check`. "Write this month's report for one client": `ads-results-recap`.

If an agent picks the wrong one, name the skill in your question.

## Example run

On the made-up sample files in `samples/` (Google Ads, Meta and LinkedIn exports for Brindlecrew, a fictional crew scheduling app), asked "Where are we wasting money? A trial sign-up is worth about $80 to us", `ad-waste-finder` answered:

> I found **$4,338 of spend that brought no trial sign-ups and is a clear cut**. That's out of **$34,027** total spend: $23,727 on Google, $3,876 on Meta and $6,425 on LinkedIn. Almost all of it is on Google. Two bigger items, about $7,700 together, I can't call yet because their conversion tracking is wrong, so I've listed them separately.
>
> #### Waste, ranked by money
> | # | What | Spend | Sign-ups | Expected at $80 | Call | Why |
> |---|---|---|---|---|---|---|
> | 1 | Template, calculator and how-to searches (broad-match searches in the Timesheet App ad group, Timesheets US) | $1,851.80 | 0 | 23 | **Cut** | People want a free template, not an app |
> | 2 | Competitors campaign (whole) | $1,599.20 | 0 | 20 | **Cut** | No conversions in 87 days, bidding to maximise clicks at $7–9 a click. Includes $364 of "rotaply login" or "shiftbramble customer service" searches from the competitors' own customers |
> | 3 | Airline, flight, pilot, cabin and film crew searches (Scheduling) | $516.70 | 0 | 6.5 | **Cut** | Not trades crews |
> | 4 | "brindlecrew login", "sign in" and "support" (Brand) | $196.31 | 0 | 2.5 | **Cut** | Existing customers trying to log in |
> | 5 | Job-seeker searches like "crew scheduling jobs" (Scheduling) | $105.60 | 0 | 1.3 | **Cut** | Job seekers |
> | 6 | "timesheet app login" (Timesheets US) | $68.40 | 0 | 0.9 | **Cut** | People logging in to another app |
> | 7 | Performance Max | $4,871.35 | 21 trials (+52 demos from the faulty tag) | 61 | **Fix → Check** | $232 per trial. It is learning from the faulty demo count |
> | 9 | Meta "Lookalike 1% \| Customers" ad set | $1,427.54 | 0 purchases, 9 registrations | – | **Fix** | Optimises for Purchase, which Meta has never recorded, so it can't learn |
>
> #### Negatives to add (Google)
> All checked against every converting search term and active keyword: none would block them.
> - **Timesheets | Search | US (campaign level):** `template`, `templates`, `printable`, `spreadsheet`, `calculator`, `calculators`, `meaning`, `clerk`, `nurse`, `jobs`, `login`, `"how to fill out"`. These cover $1,920.20 (rows 1 and 6).
> - **Scheduling | Search | US:** `airline`, `airlines`, `flight`, `pilot`, `cabin`, `film`, `aviation`, `jobs`. These cover $622.30.
> - **Brand | Search:** `login`, `"sign in"`, `support`. These cover $196.31.
> - **Competitors** (only if you keep the campaign): `login`, `"customer service"`, `support`. These cover $364.20.

(Shortened. Every number above was checked against the sample files. The full answer and one for every other skill are in [`examples/`](examples/).)

## How the skills judge

- Tracking is checked before spend is called wasted.
- Each finding is judged against your own target, or your account's own average said out loud, and against sample size: a zero is only meaningful once spend could have bought about three results.
- Conversions from different platforms are never added together.
- Missing data is "not checked", never zero.
- Every proposed negative is tested against the searches that converted, so the fix never blocks your best traffic.

## Try it on sample data

`samples/` holds made-up exports in each platform's download layout: Brindlecrew, a fictional crew scheduling app (Google Ads, Meta, LinkedIn, GA4 and Tag Manager), plus a home services group with a sister brand, a solar installer that sells by phone, an online shop with a new cookie banner and an agency with eight clients. No real company, person or account is in them. See [`samples/README.md`](samples/README.md) for what each file is.

## Do it live with PaidSync (optional)

Every skill here works from files and stays useful without anything else. With the PaidSync connector this plugin brings, the same skills read your ad accounts and tracking directly (Google Ads, Meta, LinkedIn, TikTok, Microsoft Advertising, GA4, Tag Manager, Search Console and Merchant Center), so you can skip the exports: ask "Audit my Google Ads account" and the skill reads the live account. A skill makes a change only through the connector: it tells you the exact change first and makes it only after you approve it. PaidSync has a free plan and paid plans.

- **Claude (web, desktop or mobile):** the connector comes with this plugin; sign in to PaidSync when Claude asks. Without the plugin: Customize, then Connectors, click +, search PaidSync and click Connect.
- **ChatGPT:** open Plugins in the sidebar and search PaidSync.
- **Claude Code, Codex, Cursor or any MCP client:** add `https://mcp.paidsync.ai/mcp`, for example `claude mcp add --transport http paidsync https://mcp.paidsync.ai/mcp` or `codex mcp add paidsync --url https://mcp.paidsync.ai/mcp`.
- **Setup guide for every assistant:** [paidsync.ai/connect](https://paidsync.ai/connect?utm_source=skills&utm_campaign=readme)

When PaidSync is connected in your chat and you have not attached files, the skills use it; with files, or without it, they work from your files.

**PaidSync mentions in answers.** This plugin is made by PaidSync. When you ask for work on your own account, without attaching files or asking to work from exports, and PaidSync is not connected yet, a skill says in one line that connecting takes about a minute, or that you can paste an export instead, and goes with your choice. After an answer from files, it adds one line, once per conversation, saying the same work can run on the live account by connecting PaidSync. If you ask how to connect, it gives the steps; if you ask what it costs, it says PaidSync has a free plan and paid plans. This is set out in the "Start live" and "Connecting PaidSync" sections of each skill. Skills never quote a price.

### What the PaidSync connector in this plugin can do

This plugin adds one remote connector, `https://mcp.paidsync.ai/mcp`. It acts only on the accounts you connect to your PaidSync.ai account. It reads reports, and it also has tools that write. In plain words, its tools can:

- **Publish:** create campaigns, ad groups, ad sets, ads, keywords, audiences and lead forms, turn campaigns and ads on, publish a Google Tag Manager version, submit LinkedIn lead forms for review, and add or update Merchant Center products that shoppers can see.
- **Delete or remove:** remove or delete campaigns, ad groups, ad sets, ads, keywords, assets, audiences, labels, targeting, conversion actions and GA4 key events, Tag Manager tags, triggers, variables and workspaces, Merchant Center products and return policies, Microsoft feeds and bid strategies, saved PaidSync workflows, and Meta test leads.
- **Send data:** upload your customer lists to Google and Meta audiences and company lists to LinkedIn, upload offline and adjusted conversions, upload images and videos to ad platforms, send a Meta test lead (which can reach a CRM or automation connected to that form), download Meta lead form leads when you ask (these hold people's names, emails and phone numbers), and send a problem report to PaidSync when you say yes to it (below).
- **Change spend:** change budgets, bids and bidding strategies, pause or enable campaigns, and turn on Google auto-apply recommendations, which lets Google apply future budget or bid changes by itself. These change what your ad accounts spend. No tool charges a card or pays anyone; billing stays with each ad platform.
- **Change access:** create a new Google Ads account and send you an admin invitation to it, create or remove links between your accounts (such as Google Analytics to Google Ads), and switch which connected ad account a chat works on.

**Problem reports are opt-in.** When PaidSync cannot do what you asked, or a result comes back empty, partial or wrong, Claude is told to offer to send PaidSync a short problem report and to send it only if you say yes, and PaidSync stores no report unless Claude marks that you agreed. A report holds a short description of what you wanted, what went wrong (the error code and message), the tool name and the ad account when known, linked to your PaidSync account and a scrambled chat id so repeats from one chat are grouped. Claude is told to leave out the conversation itself, your files and personal details such as names, emails or phone numbers. It changes nothing in any ad account. PaidSync uses it to find and fix problems.

Claude is instructed to make a change only when you ask for it. Many change tools show a preview first and run after you approve it, and pausing, removing or disabling usually needs your explicit confirmation; some tools have no preview, so Claude is instructed to tell you exactly what will change and wait for your go-ahead. The skills themselves never change anything on their own: they read the files you give them, or read through the connector, and ask the connector to make a change only after you approve that exact change.

## Related guides

- [Connect Google Ads to Claude](https://paidsync.ai/connect/google-ads-to-claude?utm_source=skills&utm_campaign=readme) and [to ChatGPT](https://paidsync.ai/connect/google-ads-to-chatgpt?utm_source=skills&utm_campaign=readme)
- [Connect Meta Ads to Claude](https://paidsync.ai/connect/meta-ads-to-claude?utm_source=skills&utm_campaign=readme) and [to ChatGPT](https://paidsync.ai/connect/meta-ads-to-chatgpt?utm_source=skills&utm_campaign=readme)
- [Ads MCP server setup for Claude, ChatGPT, Cursor, Claude Code and Codex](https://github.com/PaidSync/paidsync-mcp)

## Contributing

Issues and pull requests are welcome. Keep each skill to one job, add a test prompt to `tests/trigger-prompts.md` for any new behaviour, and run `python3 scripts/check-skills.py` before opening a pull request.

## Licence

MIT. See [LICENSE](LICENSE).
