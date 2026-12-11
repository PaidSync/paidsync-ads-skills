# cookie-consent-loss: example run

**Question typed:** Our Google Ads and GA4 conversions fell by about a third from late October, but the shop doesn't feel any quieter. We put a new cookie banner live around then, with a Reject all button. Is that it, and what do we do? The exports are in exports/consent.

**Data:** the made-up Larchfield Linen files in `samples/consent/` (UK store, all money in GBP), copied into a folder named `exports/`.

---

Yes. The sales are still there; Google Ads and GA4 stopped seeing about a third of them. From 20 October, the day the new banner went live, the share of visitors who accept all fell from 83.3% to 54.8%. Google Ads conversions per day fell 34.0% and GA4 purchases 34.8%, while clicks fell 2.2% and the shop's own orders 0.8%. About 22.5 Google Ads conversions a day are now not measured.

**Measured against real** (per day, 28 days on each side: 22 Sep to 19 Oct, and 20 Oct to 16 Nov):

| Per day | Before | After | Change |
|---|---|---|---|
| Google Ads clicks | 2,245.6 | 2,195.2 | -2.2% |
| Google Ads conversions | 68.7 | 45.4 | **-34.0%** |
| GA4 purchases | 176.6 | 115.1 | **-34.8%** |
| Shop orders (store platform) | 212.5 | 210.9 | -0.8% |
| Shop orders with utm_source=google | 79.1 | 78.1 | -1.3% |
| Shop sales | £21,456 | £21,247 | -1.0% |

Traffic and real orders held. Both tags fell by the same share on the same day, which is what lost consent looks like, not lost demand.

**When.** Google Ads counted 86 conversions per 100 Google-tagged shop orders on 19 October and 55 on 20 October. GA4 went from 85 to 55 purchases per 100 shop orders the same day. In the consent platform's stats, the accept all share went from 83.0% to 54.2% and reject all from 2.0% to 30.8% between those two days. Week on week, Google Ads went from 84.8 per 100 Google-tagged orders (13 to 19 Oct) to 58.3 (20 to 26 Oct).

Banner views jumped to 14,969 on 20 October, against 6,977 a day before the change. That is not extra traffic: returning visitors were asked again by the new banner, and views settled back to 6,935 a day from 24 October.

**One drop that is not consent.** Shopping | Duvet covers | UK had no clicks at all on 3, 4 and 5 November, so it was paused or stopped serving. Its conversions fell 47.1% (378 to 200), against 27.5% to 33.4% in the other three campaigns. The pause cost about 1,753 clicks and 24 measured conversions, and real Google-tagged orders dipped with it: 61.7 a day on those three days, against 80.1 on the other days after the change. So of the 654 fewer Google Ads conversions, about 24 came from the pause and about 630 from consent. Per click, the campaign fell 40%, close to the 28% to 34% of the other three, so the rest of its fall is consent too. The pause itself is a separate question: check its change history.

**Size:**
- Accept all: 83.3% of banner views before, 54.8% after. Reject all: 2.0% to 31.9%. Custom: 5.1% to 4.0%, and the export does not say which purposes those people allowed. No action: 9.6% to 9.4%; your tags wait for consent, so these count as no.
- Google Ads now sees 58.1 conversions per 100 Google-tagged shop orders, down from 86.8, so **33.1% of what it used to see is not measured**. GA4 now sees 54.6 purchases per 100 shop orders, down from 83.1, so 34.3% is not measured.
- At the old rate, Google Ads would have counted about 1,899 conversions after the change; it counted 1,270. That is about **629 conversions not measured in 28 days (22.5 a day)**, roughly £2,258 a day of conversion value at £100.56 per counted conversion. GA4 is missing about 1,685 purchases (60.2 a day).
- The fall in what Google Ads sees (33.1%) matches the fall in accept all (34.2%), so nothing else appears to have broken.

**Set-up found** (Tag Manager consent overview, GTM-LFLSAMPLE):
- **Two of the four signals are missing.** The consent defaults tag sets ad_storage and analytics_storage to denied, but not ad_user_data or ad_personalization. Google needs all four for visitors from the UK and the EEA.
- **Basic consent mode.** Every Google tag (Google tag, Conversion Linker, Google Ads - Purchase, GA4 - purchase, Google Ads - Remarketing) carries "Additional consent required", so nothing is sent for people who decline and Google can only add a general estimate for them.
- **Enhanced conversions are off.** Google Ads - Purchase has "Include user-provided data" set to No.
- The Meta pixel tags wait for ad_storage, as expected.
- The file cannot show what the banner sends when someone clicks, or whether the defaults load before the tags. Check both in Tag Assistant preview.

**Fixes, in order:**
1. **Advanced consent mode**, only if your legal adviser agrees: remove "Additional consent required" from the Google tags and keep the defaults at denied. Google tags then send cookieless pings, and Google models the conversions of people who declined. This recovers the most. Your legal adviser decides.
2. **Add ad_user_data and ad_personalization** to the defaults and to the update the banner sends on each choice. Your developer or agency can do this; the defaults should follow the same choices your adviser agreed.
3. **Turn on enhanced conversions** on the purchase tag. This improves matching for people who said yes; it does not bring back people who declined.
4. **Server-side tagging or offline conversion import** of shop orders into Google Ads, within what the consent rules allow. Your adviser decides what may be sent.
5. **Banner wording** that explains what accepting does, with equal-weight choices and nothing hidden or made harder. The banner's legal choices are for your legal adviser.

**Bidding: reset now.** Measured CPA went from £20.93 to £30.94 and measured ROAS from 467% to 325% on the same sales. Smart Bidding judges against the old counts, so it will start cutting bids on traffic that still sells. Multiply any target ROAS by about 0.67 (the share Google Ads still sees), or raise any target CPA by about 1.50 times. Change them back step by step once a fix brings the counts up. Don't use a data exclusion: this is a lasting change, not an outage.

**What these files cannot tell you:**
- Whether advanced consent mode or any banner change is allowed for you: that is a legal question.
- Which purposes the 4.0% who chose custom allowed.
- How many conversions Google may still model and add later; the counts above are what was reported.
- The EU store (EUR), which is not in these files. Run the same check on its own exports.

You can run this same check on the live accounts without exporting anything by connecting PaidSync; the steps are below if you want them.
