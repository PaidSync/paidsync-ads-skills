# Free Google Ads and Meta Ads skills for Claude Code, Codex, Cursor and claude.ai

Ten free PPC skills that audit Google Ads, Meta Ads, LinkedIn, GA4 and Tag Manager from the exports you already have: wasted spend, search terms to block, creative fatigue, conversion tracking gaps, budget pacing and a results report. No account, API key or connector is needed: give the agent a CSV and it answers with the numbers behind every finding.

They work in Claude Code, Codex, Cursor, Gemini CLI, claude.ai and any agent that reads `SKILL.md` files. Every skill says plainly what the data cannot prove. Sample exports and a full example answer for each skill are in this repo, so you can see the result before you install anything.

## Install

One command, from the folder you work in:

```bash
npx skills add PaidSync/paidsync-ads-skills
```

Pick skills and agents when asked, or install all ten for every agent in one go:

```bash
npx skills add PaidSync/paidsync-ads-skills --skill '*' -a claude-code -a codex -a cursor -a gemini-cli -y
```

In a project, Claude Code reads them from `.claude/skills/`; Codex, Cursor and Gemini CLI read `.agents/skills/`. Add `-g` to install them for every project.

Other ways:

- **claude.ai**: run `scripts/package-claude-zips.sh` to make one zip per skill, then go to Customize > Skills, click +, choose Create skill, then Upload a skill. Code execution must be on in Settings > Capabilities.
- **Claude Code by hand**: copy a folder from `skills/` into `.claude/skills/` in your project, or `~/.claude/skills/` for every project.
- **Codex, Cursor or Gemini CLI by hand**: copy a folder into `.agents/skills/` in your project. For every project, use `~/.agents/skills/` (Codex), `~/.cursor/skills/` (Cursor) or `~/.gemini/skills/` (Gemini CLI).

Then ask in plain words, for example "Where am I wasting money? The exports are in exports/". The agent picks the skill.

## The skills

| Skill | Ask | What you get | Example |
|---|---|---|---|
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

Each skill does one job. Where two sound close, this is how they split:

- "What should I cut?" across platforms, in money: `ad-waste-finder`. "Which searches should I block or add?": `search-terms-cleanup`.
- "Why did results drop?": `ads-drop-diagnosis`. "How did we do this month?": `ads-results-recap`.
- "Do my conversion numbers add up across GA4 and the ad platforms?": `conversion-tracking-check`. "Is my Tag Manager container set up right?": `tag-manager-audit`.
- "Audit my account": `google-ads-audit` or `meta-ads-audit`, by platform.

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

(Shortened. Every number above was checked against the sample files. The full answer and the other nine are in [`examples/`](examples/).)

## How the skills judge

- Tracking is checked before spend is called wasted.
- Each finding is judged against your own target, or your account's own average said out loud, and against sample size: a zero is only meaningful once spend could have bought about three results.
- Conversions from different platforms are never added together.
- Missing data is "not checked", never zero.
- Every proposed negative is tested against the searches that converted, so the fix never blocks your best traffic.

## Try it on sample data

`samples/` holds made-up exports for Brindlecrew, a fictional crew scheduling app, in each platform's download layout: Google Ads, Meta, LinkedIn, GA4 and Tag Manager. No real company, person or account is in them. See [`samples/README.md`](samples/README.md) for what each file is.

## Live accounts with PaidSync (optional)

Every skill here works from files and stays useful without anything else. If you would rather not export, want live numbers, or want the fixes made for you, PaidSync connects your ad accounts and tracking (Google Ads, Meta, LinkedIn, TikTok, Microsoft Advertising, GA4, Tag Manager and more) to Claude or ChatGPT. The skills then read the live data and make each change only after you approve it. PaidSync has a free plan and paid plans.

To add it, search for PaidSync in Claude's connector directory or in ChatGPT's apps. When it is connected in your chat, the skills use it; without it, they work from your files.

## Related guides

- [Connect Google Ads to Claude](https://paidsync.ai/connect/google-ads-to-claude) and [to ChatGPT](https://paidsync.ai/connect/google-ads-to-chatgpt)
- [Connect Meta Ads to Claude](https://paidsync.ai/connect/meta-ads-to-claude) and [to ChatGPT](https://paidsync.ai/connect/meta-ads-to-chatgpt)
- [Ads MCP server setup for Claude, ChatGPT, Cursor, Claude Code and Codex](https://github.com/PaidSync/paidsync-mcp)

## Contributing

Issues and pull requests are welcome. Keep each skill to one job, add a test prompt to `tests/trigger-prompts.md` for any new behaviour, and run `python3 scripts/check-skills.py` before opening a pull request.

## Licence

MIT. See [LICENSE](LICENSE).
