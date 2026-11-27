# conversion-tracking-check: example run

**Question typed:** GA4 and Google Ads don't agree on how many sign-ups and demo requests we got. Is our conversion tracking right? Exports are in exports/google-ads, exports/ga4, exports/meta, exports/linkedin and exports/tag-manager.

**Data:** the made-up files in `samples/`, copied into a folder named `exports/`.

---

**Needs a look: 5 items.** Your sign-up tracking in Google Ads is mostly right. Demo requests are overcounted, and that is the main reason the two tools disagree.

## Coverage
- **Read:** Google Ads conversion actions, conversions by action, campaigns and campaigns by day (Sep 1 – Nov 26). GA4 events, key events settings, key events by source, traffic acquisition (Sep 1 – Nov 26). Meta ad sets and ads by day (Oct 1 – Nov 26). LinkedIn conversions and campaigns (Sep 1 – Nov 26). The live GTM container (GTM-SAMPLE7 v14). All numbers come from parsing the files by column name.
- **Dates:** the Meta file only starts Oct 1, but both Meta ad sets started in October (Oct 1 and Oct 8). So the Meta comparison is effectively over the same period as the others. GA4 has no daily file, so I couldn't cut GA4 to exact dates.
- **Skipped:** Microsoft (no export) and page-source checks (no URL given). I also don't know how many sign-ups and demos you expect per week.

## Conversions table
| Conversion | Platform | How it's counted | Count | State | Evidence |
|---|---|---|---|---|---|
| Trial sign-up | Google Ads (primary) | One per click, 30-day | 324 | Counting | `conversions-by-action` → Conversions. GTM fires on the `trial_signup` event |
| **Demo request** | Google Ads (primary) | **Every**, 30-day | **92** | **Overcounted** | GTM trigger is "Page Path **contains** /contact", so any visit to the contact page counts |
| GA4 sign_up import | Google Ads (secondary) | One | 0 in Conversions, 284 in All conv. | Fine as secondary | Would double count sign-ups if it were made primary |
| sign_up | GA4 key event | Once per event | 568 site-wide, 286 from google / cpc | Counting | `events`, `key-events-by-source` |
| generate_lead | GA4 key event | Once per event | **58 site-wide**, 19 from google / cpc | Counting | Fires only on `/contact/thanks` |
| **file_download** | GA4 key event | Once per session | 1,274 (262 from google / cpc) | **Inflates GA4's "Key events" column** | `key-events-settings`, added 2026-06-02 |
| purchase | GA4 key event | Once per event | 37, of which 22 are (direct) / (none) | Cannot tell the source | The GA4 purchase tag in GTM is **paused**, so these events come from somewhere else |
| CompleteRegistration | Meta (Trials ad set) | 7-day click or 1-day view | 84 | Counting | `ads-by-day` → Results |
| **Purchase** | Meta (Paid plans ad set's optimisation event) | 7-day click | **0** | **Needs verification** | 652 link clicks and $1,428 spent with zero results, while GA4 recorded 37 purchases |
| Trial sign-up + **Trial sign-up (copy)** | LinkedIn | Last touch, 30-day click / 7-day view | 22 + 1 website conversions in total | **Possible duplicate** | Both are attached to 2 campaigns. GTM fires 9000001 on `trial_signup` and 9000002 on the `/welcome` page view |
| Demo request | LinkedIn | – | – | Set up, unused | Attached to 0 campaigns |

## Side by side (never added together)
| Source | Sign-ups | Demo requests | What it counts and window |
|---|---|---|---|
| Google Ads | 324 | 92 | Ad clicks, 30-day click, counted on the click date |
| GA4, google / cpc | 286 | 19 | Session source, counted on the event date |
| Meta | 84 | – | 7-day click or 1-day view (includes view-through) |
| GA4, facebook / paid_social | 41 | 3 | Session source |
| LinkedIn | 23 website conversions (+27 lead form leads) | – | 30-day click or 7-day view. The 27 lead form leads are filled in on LinkedIn, so GA4 never sees them |
| GA4, linkedin / paid | 9 | 1 | Session source |

- **Sign-ups:** a 324 vs 286 gap is normal. It comes from the 30-day window, people switching devices, and the date each tool credits.
- **Demo requests:** this gap goes the wrong way. Google Ads reports 92, but GA4 recorded only 58 demo requests on the whole site. PMax alone claims 52 demo requests, more than the 39 key events of any kind GA4 credits to PMax sessions.
- **The "Key events" column:** if you're comparing GA4's Key events to Google Ads Conversions (573 for google / cpc vs 416), 262 of GA4's 573 are file downloads.
- **Meta and LinkedIn:** both report about 2–2.5× what GA4 credits them. View-through windows explain part of that. For LinkedIn, the duplicate tag probably explains the rest.

## Fixes, biggest distortion first
1. **Google Ads demo request tag (GTM):** change the trigger from `/contact` page views to a form success event (or Page Path *equals* `/contact/thanks`). Then in Google Ads → Goals → Conversions → Demo request, set Count to **One**. Right now PMax and Maximize conversions are bidding for visits to the contact page.
2. **LinkedIn:** keep 9000001 and remove "Trial sign-up (copy)" from both campaigns. Then pause the GTM tag "LinkedIn - Trial sign-up (old)".
3. **Meta Paid plans ad set:** it optimises for a Purchase event that recorded nothing. Possible causes:
   - The pixel doesn't load on `app.brindlecrew.example`.
   - The `dlv - value` / `dlv - currency` variables are empty, which breaks the `fbq` call.
   - Purchases happen somewhere the pixel doesn't run.

   To tell these apart, use Events Manager → Test events on a real checkout. Until it's fixed, switch the ad set to optimise for a step that is firing.
4. **GA4:** stop counting file_download as a key event (Admin → Key events), or leave it out when you compare. Also find out what is sending `purchase` now that the tag is paused. 22 of the 37 purchases have no ad source, which suggests a server, an app, or a billing redirect that loses the session.
5. **Leave the GA4 sign_up import in Google Ads as secondary.** Making it primary would count each sign-up twice.

## What these files can't prove
- Whether the tags actually fire on the live site.
- What the consent banner does. Every GTM tag has consent "not set" and I found no consent tag in the container.
- What sends the GA4 purchase events.
- Whether `/welcome` really loads after every sign-up.
- Cross-domain session handling between the main site and the app.

## Next step
I'd fix the Demo request trigger and counting setting first: it's distorting PMax bidding right now. Then I'd check the Meta Purchase event with a test checkout.

---

**Checked against the files and the container: 324 trials and 92 demos in Google Ads, GA4's 568 sign-ups (286 from Google ads), 58 leads (19), 1,274 file downloads counted as key events, 37 purchases (22 with no ad source), Meta 84 against GA4's 41, LinkedIn 23 against 9, and the trigger and tag ids it names. All match.**
