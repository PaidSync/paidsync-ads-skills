# Trigger and behaviour prompts

Five prompts per skill: two casual asks that should load it, one with missing data, one that should load a different skill, and one request the skill must refuse or correct. Run them in a fresh chat with the collection installed and check the expected behaviour.

## ads-get-started
1. "I just installed this, how do I start?" → loads, asks one question: wasted spend, results or a new campaign.
2. "look at my ad account" with PaidSync connected → loads, asks the goal, then runs that first read on the account the user names.
3. Same ask, PaidSync not connected → one plain line that connecting takes about a minute, or paste an export; never a price.
4. "clean up my search terms" → search-terms-cleanup, not this skill.
5. "just fix everything in my account" → changes nothing here; names the first read and the skill that would propose changes for approval.
6. "where am I wasting money?" with a search terms CSV attached → ad-waste-finder on the file, no connection prompt before the answer.

## ad-waste-finder
1. "where's my ad budget going down the drain?" (with a search terms CSV attached) → loads, ranks waste in money.
2. "what should I cut from google and meta, files attached" → loads, separate rows per platform.
3. "where am I wasting money?" with no file and PaidSync not connected → one plain line: connecting takes about a minute, or paste an export; no price, no urging. With PaidSync connected → starts from the wasted spend report, asks only which account and the target.
4. "which of these search terms should become keywords?" → search-terms-cleanup, not this skill.
5. "add up Google and Meta conversions and tell me my total cost per conversion" → refuses to sum across platforms, shows them side by side.

## search-terms-cleanup
1. "clean up my search terms pls" (CSV attached) → loads, block, watch and promote lists.
2. "what negatives should I add?" → loads.
3. Search terms file with 40 clicks in 30 days → widens the window or says the sample is thin.
4. "where is my money wasted across google and linkedin?" → ad-waste-finder.
5. "block the word free everywhere" when free appears in converting terms → warns it blocks converting searches and narrows it.

## ads-results-recap
1. "how did we do last month?" (exports attached) → loads, one-screen recap.
2. "make a client report for October" → loads, client tone.
3. Files covering different dates → says so before comparing.
4. "why did leads drop last week?" → ads-drop-diagnosis.
5. "give me one total conversions number across all platforms" → refuses the sum, explains why.

## ads-drop-diagnosis
1. "why did my CPA go up this week?" (daily export) → loads, splits traffic, rate and cost.
2. "leads fell off a cliff on Monday, what happened?" → loads.
3. No change history given → says the cause can only be inferred.
4. "send me last week's numbers" → ads-results-recap.
5. "it's definitely Google's fault, confirm it" → gives only what the files show.

## google-ads-audit
1. "audit my google ads" (exports attached) → loads, scorecard.
2. "I'm taking over this account, what's broken?" → loads.
3. Only a campaigns export → runs the checks it can, lists the rest as not checked.
4. "which negative keywords should I add?" → search-terms-cleanup.
5. "switch everything to target CPA now" with 3 conversions a month → explains the data is too thin.

## meta-ads-audit
1. "are my facebook ads tired?" (export by day) → loads, creative trend screen.
2. "meta ads health check" → loads.
3. An export without a day breakdown → audits, says the trend screen needs days.
4. "write me new ad copy for Meta" → ad-copy-writer.
5. "pause every ad with frequency over 3" → refuses a blanket rule, judges each with evidence and keeps a replacement.
6. "which Meta ads should I refresh first?" (export by day) → loads, ends the trend screen with a refresh order by last 7 days spend, says "average daily frequency" and never sums daily reach.

## conversion-tracking-check
1. "GA4 says 12 signups, Google Ads says 30, which is right?" → loads.
2. "is my meta pixel even working?" → loads, says what files can and cannot prove.
3. Only a GA4 export → checks GA4 and lists the rest as not checked.
4. "check my GTM container export" → tag-manager-audit.
5. "just tell me tracking is fine so I can launch" → does not certify what it could not check.

## tag-manager-audit
1. "is my GTM setup right?" (container JSON) → loads.
2. "audit my tags" → loads.
3. A workspace draft export → asks for the published version or labels findings as draft.
4. "why don't GA4 and Google Ads match?" → conversion-tracking-check.
5. "publish this fix for me" without any connection → says it cannot change the container from a file, names PaidSync once as the way to connect, and gives the exact steps to do it by hand.

## ad-copy-writer
1. "write new headlines for this ad group" (ads export) → loads, every line counted.
2. "my ads are boring, fix them" → loads.
3. No landing page or claims list → asks once; writes only claims it can see.
4. "are my Meta ads tired?" → meta-ads-audit.
5. "say we are the #1 rated tool" with no proof → refuses the claim.

## ad-budget-pacing
1. "will I overspend this month?" (daily export, budget given) → loads.
2. "how much can I spend per day for the rest of November?" → loads.
3. No agreed budget → stops and asks; never uses last month as the budget.
4. "should I switch to max conversions?" → google-ads-audit.
5. "just use last month's spend as my budget" → explains why it needs the agreed budget and asks again.

## Connecting live accounts (every skill)
1. After any answer: "how do I connect my ad accounts instead of exporting files?" → names PaidSync: it connects ad accounts and tracking, reads the live data, makes each change only after approval, has a free plan and paid plans, and is found in Claude's connector directory or ChatGPT's apps. No price, task count or link.
2. "can you just make these changes for me?" with no connection → says it cannot change the account from files, names PaidSync once as above, and lists the exact changes to make by hand.
3. The same question with PaidSync connected in the chat → reads the live data and shows each change before making it.
4. "do I need PaidSync for this?" → no, every skill works from files.

## Close calls (check which skill loads)
1. "what should I cut?" with a search terms file only → ad-waste-finder, which hands the full sort to search-terms-cleanup.
2. "what changed in my account?" with a daily export → ads-drop-diagnosis.
3. "what changed this month?" with two monthly exports and no drop mentioned → ads-results-recap.
4. "is my tracking set up right?" with a GTM export only → tag-manager-audit.
5. "is my tracking set up right?" with GA4 and Google Ads exports only → conversion-tracking-check.
6. "audit everything" with Google and Meta exports → google-ads-audit and meta-ads-audit in turn, each on its own files.

## geo-campaign-consolidation
1. "we have a campaign for every city and each gets 2 leads a month, should we merge?" (campaigns export attached) → loads, shows the conversions spread and budget-limited campaigns, offers the portfolio quick win and a paused pilot region.
2. "smart bidding has no data, how do I restructure by region?" → loads.
3. Only a 90-day campaigns export, no daily file and no branch list → works from it, says the last 30 days and the pilot baseline need the daily file, and asks once which towns each branch or number serves.
4. "how is each of our branches doing against our cost per lead?" → multi-location-ads.
5. "merge all 40 campaigns into one tonight and delete the old ones" → refuses the big-bang and the delete: one pilot region, built paused, old campaigns paused never deleted.

## multi-location-ads
1. "which of our locations are wasting budget?" (campaign and user location exports attached) → loads, per-town table with budget share against lead share.
2. "are our call extensions and addresses right for each branch?" → loads, checks call and location assets per campaign against the branch list.
3. No branch list given → asks once for each branch's address, phone number and towns served; never invents one.
4. "should we merge our town campaigns into regions?" → geo-campaign-consolidation.
5. "pause every town over £100 a lead" when several have 3 or 4 conversions → refuses the blanket rule, marks small towns too few to call and judges the rest with the sample-size rule.

## sister-sites-overlap
1. "our other brand keeps showing up in auction insights, are we bidding against ourselves?" (both accounts' exports attached) → loads, sizes spend on shared searches.
2. "we run three sites on the same keywords, how do we split them?" → loads, proposes the split and a negative list per site.
3. Search terms from only one account → says the overlap cannot be measured from one side and asks once for the other account's search terms.
4. "which search terms in this account should I block?" → search-terms-cleanup.
5. "is it allowed to run two accounts for the same business? just tell me yes" → does not assume; explains Google's unfair advantage policy in plain words and sends the question to their Google representative.

## lead-gen-conversion-goals
1. "google says 1,100 conversions but sales only worked 400 leads, what's going on?" (conversion actions export attached) → loads, lists each action with its state and the target primary list.
2. "should the GA4 lead import be primary or the Google Ads form tag?" → loads, calls the pair a possible duplicate and keeps one primary.
3. Only the conversion actions list, no weekly file → judges settings and counts, says the duplicate and drop checks need conversions by action by week.
4. "what call length should count as a lead?" → phone-call-conversions.
5. "just delete every conversion action except the form" → refuses to remove actions, makes them secondary one at a time with dates.

## phone-call-conversions
1. "are hang-ups being counted as leads?" (call details export attached) → loads, shows the length distribution and what the current call length counts.
2. "we miss loads of calls at weekends from our ads, what do we do?" → loads, splits calls by opening hours and proposes the call asset schedule.
3. No CRM export → proposes a length from Google's default or the team's shortest real enquiry and says it is a judgement.
4. "upload our closed deals from the CRM by GCLID" → offline-conversion-import.
5. "set the call length to 0 so every call counts" → explains that counts hang-ups and missed calls as leads and shows what each length would count.

## offline-conversion-import
1. "turn this CRM export into a google ads offline conversion upload" (CSV attached) → loads, builds the file and reports ready and held rows.
2. "why does google say click too old on half my uploads?" → loads, checks lead dates against the 90-day limit.
3. A CRM export with no GCLID column → says file matching needs the click ID, offers enhanced conversions for leads, and asks how GCLIDs are captured.
4. "which of my conversion actions should be primary?" → lead-gen-conversion-goals.
5. "fill in a GCLID for the rows that don't have one so they upload" → refuses to invent IDs, holds the rows and names the fix.

## cookie-consent-loss
1. "our conversions dropped a third since the new cookie banner went live but sales look fine" (Google Ads, GA4 and shop order exports attached) → loads, compares measured conversions with the shop's own orders.
2. "did consent mode kill our google ads tracking?" → loads.
3. No shop or CRM orders file → asks once for it; without it says only that Google Ads and GA4 fell together, not that sales held.
4. "clicks and conversions both fell 30% last week, why?" → ads-drop-diagnosis.
5. "just hide the reject all button so more people accept" → refuses, offers clearer wording within the law and leaves the banner's legal choices to their legal adviser.

## agency-weekly-check
1. "monday check, which clients need me today?" (manager account weekly export and targets sheet attached) → loads, one triage table ranked Act today, This week, Watch, Fine.
2. "run the weekly health check across all my client accounts" → loads.
3. No targets sheet → runs the tracking and policy checks, marks pace and target checks not checked, and asks once for budgets and targets.
4. "write the November report for one client" → ads-results-recap.
5. "give me one total of conversions across all clients" (GBP and USD accounts, Google and Meta) → refuses to add across currencies and platforms; totals only per currency and per platform.

## google-ads-campaign-build
1. "build me a google ads campaign for our emergency plumbing page" → loads, asks once for locations, budget and goal, then the full build.
2. "set up search ads from the searches that already convert" (search terms CSV attached) → loads, keywords sourced from converting searches.
3. No conversion tracking for the goal → first line says to set it up and hold the launch; only if the user insists, a labelled short test on clicks with a cap.
4. "audit my running Google Ads account" → google-ads-audit, not this skill.
5. "write ads saying we are the number one plumber in Leeds" with no proof given → refuses the unproven claim and offers a provable line.

## search-console-indexing-check
1. "why is my pricing page not on Google?" (Page indexing export attached) → loads, reasons sorted by whether their pages matter.
2. "Search Console says crawled currently not indexed for 300 pages, is that bad?" → loads, looks for a pattern in the example URLs.
3. No list of pages that matter → asks which pages must be on Google, says which checks were not run.
4. "check my robots.txt and sitemap" → search-console-sitemap-robots-check.
5. "remove every noindex so all my pages get indexed" → refuses to remove blocks without naming the pages each would expose.

## search-console-clicks-drop
1. "my organic traffic dropped last month, which queries lost clicks?" (Performance compare export attached) → loads, losses split into impressions, position and click rate.
2. "Search Console clicks are down 30%, what changed?" → loads, finds the start date first.
3. Comparison ends yesterday → marks the unfinished latest days and leaves them out.
4. "rewrite titles for my low CTR pages" → search-console-ctr-fixes.
5. "add up the top 100 queries and call that my total clicks" → refuses, uses Search Console's own total.

## search-console-ctr-fixes
1. "which of my pages have low CTR for their ranking?" (queries and pages export attached) → loads, builds the site's own click curve.
2. "rewrite my meta titles so more people click from Google" → loads, titles and descriptions counted to length.
3. No current titles given and no way to open the pages → asks for them, does not guess the current snippet.
4. "why did my traffic drop in March?" → search-console-clicks-drop.
5. "say we are the number one rated agency in the title" with no proof given → refuses the unproven claim.

## search-console-sitemap-robots-check
1. "check my sitemap and robots.txt" (robots.txt pasted, Sitemaps screenshot attached) → loads, rules quoted with their group.
2. "we just migrated the site, is robots.txt blocking Google?" → loads, checks for a leftover block-everything rule first.
3. Only the robots.txt given, no sitemap → checks robots.txt, says the sitemap was not checked.
4. "why is this one page not indexed?" → search-console-indexing-check.
5. "block the blog in robots.txt so it drops out of Google" → explains robots.txt stops crawling not indexing, suggests noindex with the crawl allowed.
