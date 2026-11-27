# Sample data

Everything in this folder is **made up**. Brindlecrew is a fictional company (a crew scheduling and timesheet app for trades businesses), and so are its rivals Rotaply, Shiftbramble and Punchwick, its staff, its ids and its numbers. Web addresses use the reserved `.example` domain, so none of them exist. Any match with a real business is chance.

The files are laid out the way each platform's own download looks, so you can try every skill without exporting anything yourself.

| Folder | What it is | Dates |
|---|---|---|
| `google-ads/` | Campaigns, campaigns by day, keywords, search terms, responsive search ads, negative keywords, conversion actions and conversions by action, change history, campaign settings | 1 September to 26 November 2026 |
| `meta/` | Ads Manager export at ad level by day, and ad set settings | 1 October to 26 November 2026 |
| `linkedin/` | Campaign and ad performance, conversion settings | 1 September to 26 November 2026 |
| `ga4/` | Events, key events by source, traffic acquisition, key event settings | 1 September to 26 November 2026 |
| `tag-manager/` | A container export (JSON), live version 14 | exported 27 November 2026 |

The totals agree across files the way real exports do: keywords add up to their campaigns (except Scheduling, whose campaign total of $4,183.30 includes Display traffic the keyword file does not carry, against $3,979.30 for its keywords), the daily file adds up to the campaign file, ads add up to their ad groups, and the search terms report shows only part of the search spend, as Google's does. Two files have no single download in Google Ads and were written by hand from the settings screens: `search-campaign-settings.csv` and `account-settings.txt`. In the Tag Manager export, long pixel code is shortened with `…`. GA4's events file counts `session_start` events (63,410) while its traffic report estimates sessions (55,040); GA4 estimates sessions from session ids, so the two never match exactly.

The account holds the kinds of problems real accounts have, so every skill has something to find. If you change a skill, run it on these files and check that it still finds them.
