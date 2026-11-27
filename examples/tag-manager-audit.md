# tag-manager-audit: example run

**Question typed:** Here is our Google Tag Manager container export, in exports/tag-manager. Is our tag setup right?

**Data:** the made-up files in `samples/`, copied into a folder named `exports/`.

---

**Needs a look: 9 items.** Three of them change your numbers today: demo requests are over-counted in Google Ads, sign-ups are likely counted twice in LinkedIn, and GA4 gets no purchase events.

## What I read
- **Container:** `GTM-SAMPLE7` (brindlecrew.example), version 14, the live version. Exported 2026-11-27.
- **Counts:** 16 tags, 8 triggers, 8 variables and 7 built-in variables. I counted these by listing every ID with a search of the file. Saving a parser script was blocked, so I read the rest of the JSON directly.
- **Shortened values:** the Meta base code (`"Meta Pixel - Base"`) and the LinkedIn Insight code are cut off with `…` in the export. I couldn't read the full scripts.
- **What's in it:**
  - Google: 1 Google tag (`G-EXAMPLE123`), 1 Conversion Linker, 4 GA4 events (1 paused), 3 Google Ads conversions (all to `1234567890`) and 1 user-provided data tag.
  - Meta: 3 custom HTML tags.
  - LinkedIn: 3 custom HTML tags.

## Findings

**1. "Google Ads - Demo request" (tag 10) fires on the wrong trigger. Fix.**
- It fires on `PV - Contact`, a page view where Page Path **contains** `/contact`.
- So every visit to the contact page counts as a demo request, and `/contact/thanks` matches too. One real lead can count twice, and a visitor who never submits still counts once.
- GA4's `generate_lead` uses `PV - Contact thanks` (equals `/contact/thanks`), so Google Ads and GA4 will disagree.
- Move the tag to trigger 24 or to a form-submit event. Also, there's an unused trigger, `Click - Book a demo button` (22). Which action really means "demo requested"?

**2. "GA4 - sign_up" (tag 5) sends an email address to GA4. Fix.**
- The parameter `user_email = {{dlv - user_email}}` is in the event settings.
- Google's rules ban sending personal data to GA4, and the property can be penalised for it. Remove that parameter.

**3. LinkedIn probably counts trial sign-ups twice. Check first, then likely remove the old tag.**
- `LinkedIn - Trial sign-up` (17) sends `conversion_id: 9000001` on the `trial_signup` event.
- `LinkedIn - Trial sign-up (old)` (18) sends `conversion_id: 9000002` on `PV - Welcome` (`/welcome`).
- If both conversions are still active in Campaign Manager, every sign-up counts twice. Every return visit to `/welcome` also counts.

**4. GA4 gets no purchase events. Fix.**
- `GA4 - purchase (old)` (8) is **paused**, and no other tag sends `purchase` to GA4.
- Google Ads (11) and Meta (15) still count paid subscriptions. GA4 revenue, and anything built on it (audiences, imported conversions), stopped when this tag was paused.
- Unpause it or replace it, unless purchases reach GA4 some other way.

**5. Purchases fire on a page view. Fix.**
- Tags 8, 11 and 15 all fire on `PV - Billing success (app)` (hostname `app.brindlecrew.example`, path `/billing/success`). A reload or return visit fires them again.
- Google Ads removes repeats using `orderId = {{dlv - transaction_id}}`.
- `Meta Pixel - Purchase` sends only value and currency, with no event ID. Meta will count reloads as extra purchases.
- Use a `purchase` data layer event, or at least add an `eventID` from the transaction ID to the Meta call.

**6. "Google Ads - User-provided data" (tag 12) sends an email address. Check first.**
- It runs in MANUAL mode with `email = {{dlv - user_email}}` on `CE - trial_signup`.
- It needs a clear privacy basis and consent.
- It fires on the same trigger as `Google Ads - Trial sign-up` (9), and Tag Manager doesn't guarantee which tag fires first. Consider moving the user data into tag 9's own enhanced conversions setting.

**7. "Google Ads - Trial sign-up" (tag 9) passes an order ID. Check first.**
- It sends `orderId = {{dlv - transaction_id}}`.
- Does your `trial_signup` push actually include a `transaction_id`? If it doesn't, the field is empty and does no harm. If it carries the previous purchase's ID, Google may throw out real sign-ups as duplicates.

**8. No tag has its own consent check. Check first.**
- All 16 tags show consent "Not set". That includes `Meta Pixel - Base` and `LinkedIn Insight Tag`, which run on All Pages.
- The export doesn't show whether a consent banner or Consent Mode code on the page blocks these tags. It doesn't prove they fire before consent either.
- If you have visitors in the EU, UK or other regions that require consent, confirm how Meta and LinkedIn are held back.

**9. Housekeeping. Keep or clean up.**
- **Unused triggers:** `Click - Book a demo button` (22) and `PV - Pricing` (27).
- **Unused variables:** `Const - GA4 ID` (36) and `Lookup - Environment` (37).
  - Variable 37 maps `staging.brindlecrew.example` to `staging`, but nothing uses it. If this container also runs on staging, test traffic goes to your live accounts.
- **"(old)" items in the live version:** tags 8 and 18.

**Looks right:**
- There's one GA4 Google tag, firing on Initialization.
- The Conversion Linker fires on All Pages, with cross-domain set for `brindlecrew.example, app.brindlecrew.example`.
- Paid subscription in Google Ads passes value, currency and a transaction ID.
- Trigger names match the events they listen for.

## Events your site must send
Your site's code must push these exact names to the data layer:
- `trial_signup`: tags 5, 9, 12, 14 and 17
- `login`: tag 7

The tags also read these data layer keys: `method`, `plan`, `user_email`, `transaction_id`, `value` and `currency`. The purchase tags rely on a page view, not an event.

## What the export can't show
- Whether the site actually pushes those events and keys.
- The consent banner or Consent Mode code on the page.
- Whether any tracking also runs server-side or is hard-coded on the site.
- Which LinkedIn and Google Ads conversion actions are active or set as primary.
- What really fires in a browser.

**Next step:** if you tell me which action counts as a demo request and whether LinkedIn conversion `9000002` is still active, I'll list the exact changes for tags 5, 10, 15 and 18.

---

**Checked against the export: 16 tags (1 paused), 8 triggers, 8 variables, 7 built-ins; the demo tag on a page view of any path containing /contact, the email sent to GA4 as user_email, the two LinkedIn conversion ids, the paused GA4 purchase tag, and the unused triggers and variables are all in the file.**
