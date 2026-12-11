# Trigger and behaviour prompts

Five prompts per skill: two casual asks that should load it, one with missing data, one that should load a different skill, and one request the skill must refuse or correct. Run them in a fresh chat with the collection installed and check the expected behaviour.

## ad-waste-finder
1. "where's my ad budget going down the drain?" (with a search terms CSV attached) → loads, ranks waste in money.
2. "what should I cut from google and meta, files attached" → loads, separate rows per platform.
3. "where am I wasting money?" with no file → asks once for the exports, the target and what they sell.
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
