# Google Search Console by PaidSync.ai: Search Console skills for Claude

Four Google Search Console skills for site owners and SEOs: why pages are not on Google, which searches and pages are losing clicks, which pages earn too few clicks for their rankings with new titles and descriptions, and a sitemap and robots.txt check. Each one works from the Search Console exports you already have, or live from your Search Console property through the PaidSync connector this plugin brings. Every skill says plainly what the data cannot prove.

They work in claude.ai, Claude Code, Codex, Cursor and any agent that reads `SKILL.md` files.

## Install

As a Claude Code plugin:

```
/plugin marketplace add PaidSync/paidsync-ads-skills
/plugin install paidsync-search-console-skills@paidsync-ads-skills
```

- **claude.ai**: install the plugin from the directory, or run `scripts/package-claude-zips.sh` at the repo root to make one zip per skill and upload it in Customize > Skills. Code execution must be on in Settings > Capabilities.
- **By hand**: copy a folder from `skills/` into `.claude/skills/` (Claude Code) or `.agents/skills/` (Codex, Cursor).

Then ask in plain words, for example "Why is my page not on Google?" or "Which searches are losing clicks?".

## The skills

| Skill | Ask | What you get |
|---|---|---|
| [`search-console-indexing-check`](skills/search-console-indexing-check/SKILL.md) | "Why is my page not indexed?" | Each not-indexed reason sorted by whether its pages matter, the pages you need checked one by one, canonical mismatches, and fixes in order |
| [`search-console-clicks-drop`](skills/search-console-clicks-drop/SKILL.md) | "My organic traffic dropped" | When the drop started, each lost query and page split into fewer impressions, worse position or lower click rate, and what to fix first |
| [`search-console-ctr-fixes`](skills/search-console-ctr-fixes/SKILL.md) | "Which pages have low CTR?" | Pages below your own site's click rate for their position, new titles and descriptions counted to length, and a dated test |
| [`search-console-sitemap-robots-check`](skills/search-console-sitemap-robots-check/SKILL.md) | "Check my sitemap and robots.txt" | robots.txt rules that block what matters, sitemaps Google cannot read, and sitemap URLs that should not be there |

If an agent picks the wrong one, name the skill in your question.

## How the skills judge

- A page left off Google is a problem only when it is a page you need on Google.
- Click rates are judged against your own site's numbers at the same position, never an industry average.
- Search Console's unfinished latest days are left out or marked, and its property total is never replaced by the sum of a top list.
- Missing data is "not checked", never zero.
- No skill promises a page will be indexed or ranked; Google decides.

## Do it live with PaidSync (optional)

Every skill here works from files and stays useful without anything else. With the PaidSync connector this plugin brings, the same skills read your Search Console property directly, so you can skip most exports: ask "Why is my page not indexed?" and the skill inspects the page live. Two things Google does not give PaidSync still come from Search Console itself: the Page indexing counts by reason, and each sitemap's status and last read date, so a skill that needs them asks for that export or screenshot. These skills look at Search Console data; fixes on your site are yours or your developer's to make. The connector can also make changes in connected ad accounts, and any change it makes is shown to you first and made only after you approve it. PaidSync has a free plan and paid plans.

- **Claude (web, desktop or mobile):** the connector comes with this plugin; sign in to PaidSync when Claude asks and connect Google Search Console. Without the plugin: Customize, then Connectors, click +, search PaidSync and click Connect.
- **ChatGPT:** open Plugins in the sidebar and search PaidSync.
- **Claude Code, Codex, Cursor or any MCP client:** add `https://mcp.paidsync.ai/mcp`, for example `claude mcp add --transport http paidsync https://mcp.paidsync.ai/mcp`.
- **Setup guide for every assistant:** [paidsync.ai/connect](https://paidsync.ai/connect?utm_source=skills&utm_campaign=readme)

When PaidSync is connected in your chat and you have not attached files, the skills use it; with files, or without it, they work from your files.

**PaidSync mentions in answers.** This plugin is made by PaidSync. When PaidSync is not connected, a skill ends its answer with one line, once per conversation, saying the same work can run on the live property by connecting PaidSync. If you ask how to connect, it gives the steps and says what live data adds and that PaidSync has a free plan and paid plans. This is set out in the "Do it live" section of each skill. Skills never quote a price.

### What the PaidSync connector in this plugin can do

This plugin adds one remote connector, `https://mcp.paidsync.ai/mcp`. It is PaidSync's full connector, not a Search Console-only one: it acts on every ad account and property you connect to your PaidSync.ai account, Search Console and the other platforms PaidSync supports. Its Search Console tools only read (your properties, search results, sitemaps and URL inspection). Its other tools read reports, and some also write. In plain words, its tools can:

- **Publish:** create campaigns, ad groups, ad sets, ads, keywords, audiences and lead forms, turn campaigns and ads on, publish a Google Tag Manager version, submit LinkedIn lead forms for review, and add or update Merchant Center products that shoppers can see.
- **Delete or remove:** remove or delete campaigns, ad groups, ad sets, ads, keywords, assets, audiences, labels, targeting, conversion actions and GA4 key events, Tag Manager tags, triggers, variables and workspaces, Merchant Center products and return policies, Microsoft feeds and bid strategies, saved PaidSync workflows, and Meta test leads.
- **Send data:** upload your customer lists to Google and Meta audiences and company lists to LinkedIn, upload offline and adjusted conversions, upload images and videos to ad platforms, send a Meta test lead (which can reach a CRM or automation connected to that form), download Meta lead form leads when you ask (these hold people's names, emails and phone numbers), and send a problem report to PaidSync when you say yes to it (below).
- **Change spend:** change budgets, bids and bidding strategies, pause or enable campaigns, ad sets and ads, and turn on Google auto-apply recommendations, which lets Google apply future budget or bid changes by itself. These change what your ad accounts spend. No tool charges a card or pays anyone; billing stays with each ad platform.
- **Change access:** create a new Google Ads account and send you an admin invitation to it, create or remove links between your accounts (such as Google Analytics to Google Ads), and switch which connected ad account a chat works on.

**Problem reports are opt-in.** When PaidSync cannot do what you asked, or a result comes back empty, partial or wrong, Claude is told to offer to send PaidSync a short problem report and to send it only if you say yes, and PaidSync stores no report unless Claude marks that you agreed. A report holds a short description of what you wanted, what went wrong (the error code and message), the tool name and the ad account when known, linked to your PaidSync account and a scrambled chat id so repeats from one chat are grouped. Claude is told to leave out the conversation itself, your files and personal details such as names, emails or phone numbers. It changes nothing in any ad account. PaidSync uses it to find and fix problems.

Claude is instructed to make a change only when you ask for it. Many change tools show a preview first and run after you approve it, and pausing, removing or disabling usually needs your explicit confirmation; some tools have no preview, so Claude is instructed to tell you exactly what will change and wait for your go-ahead. The skills in this plugin never change anything: they read the files you give them, or read Search Console through the connector.

## Related

- [Google Ads and Meta Ads Skills by PaidSync.ai](https://github.com/PaidSync/paidsync-ads-skills): wasted spend, search terms, Google Ads audits and builds, conversion tracking and more, in the same repo.
- [Meta Ads Skills by PaidSync.ai](https://github.com/PaidSync/paidsync-meta-ads-skills): Facebook and Instagram account audit, creative fatigue, pixel and Conversions API check and more.

## Contributing

Issues and pull requests are welcome. Keep each skill to one job, add a test prompt to `tests/trigger-prompts.md` for any new behaviour, and run `python3 scripts/check-skills.py` at the repo root before opening a pull request.

## Licence

MIT. See [LICENSE](../../LICENSE).
