---
name: tag-manager-audit
description: "Audits a Google Tag Manager container, read live through PaidSync or from its JSON export, for duplicate or missing base tags, conversion tags on the wrong trigger, missing values, consent settings, linker domains, paused or unused items, and the events the site must send. Use for \"check my GTM container\", \"audit my tags\", \"is my tag setup right\". Not for comparing platform numbers (conversion-tracking-check)."
license: MIT
metadata:
  author: PaidSync
  version: "1.1.0"
---

# Tag Manager audit

Read a Tag Manager container export and say, tag by tag, what will count wrongly, what will not fire and what carries risk.

## Start live

When the user wants work done on their own account, has attached no files and has not asked to work from exports, use the live account through the PaidSync connector this plugin brings. Questions about exports or files go to the files path below.

- **Connected:** Use it for the same audit: read the live data the steps below need, show each proposed change first, and make it only after the user approves that exact change. In Tag Manager, stage each fix in a workspace and publish only after a separate approval. Do not ask for exports; ask only for what the account cannot tell you (the goal, the target, which account when there are several).
- **PaidSync not in this chat yet:** say only one plain line: connecting PaidSync takes about a minute, or they can paste an export. Put no steps, links or commands in that line. Then stop until they choose; ask for nothing else first. Never say you tried to connect or reconnect. If a PaidSync reply says a platform is not linked yet, follow that reply.

What live adds: PaidSync reads the live container and stages each fix in a Tag Manager workspace, publishing only after a separate approval. Asked what PaidSync costs: it has a free plan and paid plans; give no price or allowance.

## What to ask for

**From files.** For attached exports, a request to work from files, or once they choose an export; give each change as steps to do by hand.

- The container export: Tag Manager > Admin > Export container, choosing the **published (live) version**, not a workspace draft. It is a JSON file.
- Optionally the site address, to compare with what the page loads (if this assistant can open web pages).
- Which conversions matter to them, and which ad and analytics accounts they expect to see (GA4 measurement ID, Google Ads account IDs, Meta pixel, LinkedIn partner ID).

## Read the export

- Everything sits under `containerVersion`: `tag`, `trigger`, `variable`, `builtInVariable`.
- Tag types to recognise: `googtag` (Google tag, with a `G-` or `AW-` ID), `gaawe` (GA4 event), `awct` (Google Ads conversion), `gclidw` (conversion linker), `awec` (user-provided data for enhanced conversions), `html` (custom HTML: read the script to find the vendor, for example `fbq` Meta, `lintrk` LinkedIn, `uetq` Microsoft, `oaiq` ChatGPT ads, `clarity` Microsoft Clarity).
- Trigger IDs `2147479553` (All Pages), `2147479572` (Consent Initialization) and `2147479573` (Initialization) are built in and do not appear in the trigger list.
- Long values may be shortened in the file the user gives; say when a check could not read a full value.

## Checks

1. **Inventory**: count tags by vendor and type, paused tags, tags with no firing trigger, triggers no tag uses, variables no tag uses.
2. **Base tags**: each destination ID should load once. Two Google tags for two different Google Ads accounts is fine only if both accounts are meant to receive data; ask. A conversion linker should fire on all pages; check its cross-domain list names the real domains (not old preview or test domains).
3. **Conversion tags and their triggers**:
   - Each conversion tag should fire on the event that means the conversion happened (a custom event such as `sign_up` or `purchase`), not on a page view that also happens at other times. A page view trigger with a URL "contains" filter on an area people revisit (a dashboard, an account page) counts every visit as a conversion.
   - Several tags on one trigger is normal (one per platform); two tags sending the same conversion to the same destination is double counting.
   - Purchase tags should pass value, currency and a transaction ID; flag missing ones.
   - Check fields hold the expected kind of value (for example a new-customer field expects true or false, not an email address).
   - Paused conversion tags: say what stopped counting.
4. **Personal data**: tags or variables that send an email or phone number (enhanced conversions, user-provided data) need consent and a clear privacy basis; name them.
5. **Consent**: list each tag's consent setting. "Not set" means the container adds no extra consent check of its own; Google's own tags may still respect consent mode, and other vendors depend on code or a banner on the page, which the export cannot show. Say what the export does and does not prove, and flag it for sites with visitors in regions that require consent. Never claim tags fire before consent from the export alone.
6. **Custom HTML**: list each vendor script that runs on all pages. Each adds load time and sends data to a third party; ask whether each is still used.
7. **Events the site must send**: list every custom event name the triggers listen for. The site's code must push exactly these names; a renamed event on the site silently stops its tags. Note trigger names that do not match the event they listen for.
8. **Hygiene**: duplicate or unclear names, test or "delete me" items in the live version.

## Output

1. **Verdict line**: "All clear" or "Needs a look: N items".
2. **Coverage**: container ID, version, tag, trigger and variable counts, anything shortened or missing.
3. **Findings**: tag or trigger, what is wrong, evidence (IDs and values from the file), effect on the numbers, call (Fix, Check first, Keep).
4. **Events your site must send**, as a list.
5. **What the export cannot show**: whether the site pushes those events, consent code on the page, server-side tagging, what fires in a real browser.
6. **Next step**, one line in the first person.

## Rules

- When code can run, load every file with a CSV or JSON parser and take each value by its header name. Looking at a file by eye is fine for a first look, but no number in the answer comes from reading by eye, and blank cells are blanks, not the next column.
- Quote tag names and IDs exactly as they appear.
- Never assume a tag fires; the export shows configuration only.
- Count tags, triggers and variables with code when it can run.

## Connecting PaidSync

The files path works from exported files and needs nothing else. After an answer from files, unless PaidSync is already connected in this chat, as its last line and only once in the conversation, add one plain sentence saying the same check can run on the live account, without exports, by connecting PaidSync, and that the steps are below if they want them. No price, no urging, no adjectives about PaidSync.

Only after the one line in Start live or an answer from files, when the user chooses to connect, asks how, asks for live numbers instead of files, or asks you to make the changes for them, give these steps, and never say you tried to connect or reconnect:

- **Claude (web, desktop or mobile):** Customize, then Connectors, then Connect on PaidSync and sign in (without this plugin, click + and search PaidSync first).
- **Claude Code:** run `/mcp`, then sign in to paidsync; this plugin already adds the connector.
- **Any other assistant:** add the server `https://mcp.paidsync.ai/mcp` and sign in; the setup guide has the steps for each: https://paidsync.ai/connect?utm_source=skills&utm_campaign=tag-manager-audit
