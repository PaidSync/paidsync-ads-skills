# Ads skills for AI agents

Ten free skills that turn the exports every advertiser already has into clear answers: where money is wasted, which searches to block, why results dropped, whether tracking counts right, and what to write next. They work in Claude Code, Codex, Cursor, Gemini CLI, claude.ai and any agent that reads `SKILL.md` files.

Every skill reads files you give it (CSV exports, a Tag Manager container, a screenshot). It shows the numbers behind each finding and says plainly what the data cannot prove. No account, key or connection is needed.

## Install

One command, from the folder you work in:

```bash
npx skills add PaidSync/paidsync-ads-skills
```

Pick skills and agents when asked, or install everything for Claude Code and Codex in one go:

```bash
npx skills add PaidSync/paidsync-ads-skills --skill '*' -a claude-code -a codex -y
```

Other ways:

- **claude.ai**: run `scripts/package-claude-zips.sh` to make one zip per skill, then go to Customize > Skills, click +, choose Create skill, then Upload a skill. Code execution must be on in Settings > Capabilities.
- **Claude Code by hand**: copy a folder from `skills/` into `.claude/skills/` in your project, or `~/.claude/skills/` for every project.
- **Codex by hand**: copy a folder into `.agents/skills/` in your project, or `~/.agents/skills/`.

## The skills

- [`ad-waste-finder`](skills/ad-waste-finder/SKILL.md): ranks the spend that brought nothing back, in dollars, with paste-ready negatives and pauses.
- [`search-terms-cleanup`](skills/search-terms-cleanup/SKILL.md): sorts a search terms report into searches to block, to watch and to turn into keywords.
- [`ads-results-recap`](skills/ads-results-recap/SKILL.md): writes a one-screen results recap across platforms for an owner, a boss or a client.
- [`ads-drop-diagnosis`](skills/ads-drop-diagnosis/SKILL.md): explains why results dropped or cost per result rose, split into traffic, conversion rate and click cost.
- [`google-ads-audit`](skills/google-ads-audit/SKILL.md): a health check of a Google Ads or Microsoft Advertising account, each finding scored Keep, Fix, Test or Check first.
- [`meta-ads-audit`](skills/meta-ads-audit/SKILL.md): a health check of Facebook and Instagram ads, with a screen for ads that may be tiring.
- [`conversion-tracking-check`](skills/conversion-tracking-check/SKILL.md): finds why GA4 and the ad platforms count conversions differently, and which gaps are real.
- [`tag-manager-audit`](skills/tag-manager-audit/SKILL.md): reviews a Tag Manager container export for tags on the wrong trigger, double counting and missing consent settings.
- [`ad-copy-writer`](skills/ad-copy-writer/SKILL.md): writes new ad copy from what already works, every line counted against the platform's limit.
- [`ad-budget-pacing`](skills/ad-budget-pacing/SKILL.md): projects where spend lands by month end and proposes daily budget moves to stay on target.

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
> | 1 | Template, calculator and how-to searches (Timesheets US, all from the broad `timesheet` keyword) | $1,851.80 | 0 | 23 | **Cut** | People want a free template, not an app |
> | 2 | Competitors campaign (whole) | $1,599.20 | 0 | 20 | **Cut** | No conversions in 87 days, bidding to maximise clicks at $7–9 a click. Includes $364 of "rotaply login" or "clockvane customer service" searches from the competitors' own customers |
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

Every skill here works from files and stays useful without anything else. If you would rather not export, want several accounts or platforms in one answer, or want the fixes made for you, PaidSync connects your ad accounts and tracking (Google Ads, Meta, LinkedIn, TikTok, Microsoft Advertising, GA4, Tag Manager and more) to Claude or ChatGPT. The skills then read the live data and make each change only after you approve it. PaidSync has a free plan and paid plans.

To add it, search for PaidSync in Claude's connector directory or in ChatGPT's apps. When it is connected in your chat, the skills use it; without it, they work from your files.

## Contributing

Issues and pull requests are welcome. Keep each skill to one job, add a test prompt to `tests/trigger-prompts.md` for any new behaviour, and run `python3 scripts/check-skills.py` before opening a pull request.

## Licence

MIT. See [LICENSE](LICENSE).
