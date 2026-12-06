# 27 — Recent changes

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags)

**Where this sits:** This module is a dated change log that sits on top of the rest of the knowledge base. It records what moved between 5 November and 4 December 2026 and points each change back to the module it updates.
**Read first:** [00 — Foundations update](00-foundations-update.md), [10 — Measurement update](10-measurement-update.md), [13 — Policy and privacy update](13-policy-privacy-update.md)
**After this you can:**
- Say which ad, measurement, app-ad, AI-tool and regulatory changes were reported in the period, and which module each one updates.
- Judge how sure a report is, and tell a confirmed rule from a trade-press report, a proposal, a preliminary finding or an opinion.
- Avoid comparing results across a changed setting, such as 6-second versus 15-second ThruPlay or the 7-day versus 28-day value window.
- Name the settings you cannot fully control, and the ones to check in your own account before acting.
- Tell which pending decisions (website-crawling terms, EU scam-ad findings, the Italian fine) could matter to an advertiser later.

## 1. The idea in plain words

Imagine you run a small shop's ads and you go on holiday for a month. When you come back, the buttons are in different places. One screen now lets you put several of your posts into a single ad, and the system, not you, decides which one each person sees. A shopping setting may be adding discounts to your ads that you never wrote. A video setting has a shorter "counts as watched" bar, so your cost per view looks better even though nothing about the ad improved. A new assistant called Muse has appeared, and it can plan a basket and pay for it inside a chat.

Meanwhile, away from the screens, regulators and courts have been busy. Meta's plan to change its business terms, including letting it read websites to train AI, was paused after complaints and court orders. In Europe, the Commission said Meta has not done enough about scam ads, and a large fine was handed down in Italy over photo access in the Android app.

This is the order in which a beginner should think about it. First, find what changed and when. Second, ask how the report reached us: almost everything here comes from trade press or practitioners quoting a screen or a notice, and very little from a Meta help page. Third, ask which of your campaigns it touches, and whether the change alters how your old and new results compare. Fourth, check your own Ads Manager before you act, because a report that one account saw something is not proof that yours shows it.

Why care? Because a change in a setting can look like a change in performance. If you do not note the date a rule moved, you may credit or blame your ads for something the counting did. And because several of these items are proposals or preliminary findings, acting on them as if they were final rules would be a mistake in the other direction. This module helps you keep a dated list, keep the uncertainty attached, and know where in the knowledge base the fuller explanation lives.

### Key terms used in this module

- [**Muse**](14-glossary.md#muse): Meta's AI assistant and agent app: software that does tasks such as planning a shop or buying, not only answering questions. Launched in the United States on 8 September 2026, for users aged 18 and over. [P]
- [**Digital Services Act**](14-glossary.md#digital-services-act): the EU law on online platforms. In this period it covers public ad repositories (Article 39), rules for reporting illegal content, and a fine ceiling of 6% of total worldwide annual turnover. Facebook and Instagram are each reported as a "very large online platform" (at least 45 million monthly EU users). [P]
- [**Digital Markets Act**](14-glossary.md#digital-markets-act): the EU law on very large platforms called gatekeepers, which here include Google, Meta and Amazon. It matters to advertisers because a Commission study looked at whether it opened up advertising data to them. [P]
- [**pay or consent**](14-glossary.md#pay-or-consent): a model where a platform asks people either to agree to personal data use for advertising or to pay for an ad-free version. [I]
- [**scam ad**](14-glossary.md#scam-ad): an advertisement placed to defraud the person who sees it, for example one that points to a scam, phishing or malware link. [I]
- [**copied ad**](14-glossary.md#copied-ad): read here as an ad reproduced from an existing ad or post. The report that uses the phrase does not define it, and no platform page found does either. [I]
- [**ThruPlay**](14-glossary.md#thruplay): Meta's counted video view for video-viewing goals; a person watching a video ad for the selected duration counts as one. The duration was 15 seconds, and a 6-second option was reported on 16 November 2026. [I]
- [**value optimisation**](14-glossary.md#value-optimisation): telling the delivery system to look for people likely to bring higher in-app purchase value, not just any purchase. A 28-day optimisation window was added beside the 7-day one. [I]
- [**optimisation window**](14-glossary.md#optimisation-window): the number of days after a person acts (for example installs the app) over which their purchase value is counted for optimisation. [I]
- [**ROAS**](14-glossary.md#roas): return on ad spend, meaning revenue divided by ad spend. [I]
- [**engage-through attribution**](14-glossary.md#engage-through-attribution): a rule that credits an ad after someone engaged with it; for video, by watching for a minimum time, reportedly cut from 10 seconds to 5 in March 2026. [I]
- [**Offer merchandising**](14-glossary.md#offer-merchandising): a settings area in Commerce Manager that controls which offers Meta may display automatically in ads leading to a shop or product browsing. [P]
- [**Meta Account**](14-glossary.md#meta-account): the planned replacement for Accounts Center, rolling out over about a year, which holds linked profiles and devices under one login with shared two-factor authentication. [P]
- [**robots.txt**](14-glossary.md#robots-txt): the public file on a website that tells crawlers what they may fetch; the documented way to block Meta's crawlers, with a delay of up to 24 hours. [P]
- [**preliminary findings**](14-glossary.md#preliminary-findings): a regulator's first view that a rule was broken; a fine follows only if the findings are confirmed. [P]

## 2. Mechanics

### 2.1 Ad formats, creative and copied ads

This module covers what changed between 5 November and 4 December 2026. A caution applies to the whole part: every item below reached us through trade press or practitioners' posts, usually quoting a Meta screen or notice. No Meta help page found says any of these things, so each is a report, not a confirmed rule. Treat the details as "as of December 2026" and check your own Ads Manager before acting. Modules these changes feed into: 06, 20 and 21.

#### The changes at a glance

| Change | Date reported | Where it applies | How solid the report is |
|---|---|---|---|
| An ad built from existing posts can hold up to five posts | 17 Nov 2026 | Ads Manager, Ad creative section, "Use existing posts" route | One practitioner quoting an Ads Manager notice; no rollout date, market list or eligibility given [P] |
| Detected offers can be added to ads, even with promotions turned off | 6 Nov 2026 | Commerce Manager, Settings, Offer merchandising | Practitioner post showing screens from one account [P] |
| Product browsing turned on in existing ads unless advertisers opted out | 28 Oct 2026 | Existing ads (region not stated) | Earlier trade-press report, cited second-hand [P] |
| 6-second ThruPlay option | 16 Nov 2026 | Awareness and Engagement video campaigns | LinkedIn post, as reported [P] (details in 2.2) |
| Threads feed placement on by default for new campaigns | Threads ads reached all users from the week of 26 Jan 2026 | New Advantage+ and manual placement campaigns | Trade-press report [P] |
| "AI-created media" checkbox that may add an AI info label | seen 17 Nov 2026 | Ad creative section | Seen as an adjacent setting in the same screens [P] |
| Page ad limit message saying the count is "no longer limited" | 22 Sep 2026 | One advertiser's Ads Manager | Single account; Meta announced no change; the same account still showed 36 ads over its limit [P] |

Sources: F12, F16, F17, F18, F19, F20, F21, F24, F25, F153, F165, F7, F8, F23

#### Several existing posts in one ad

Plain words first: an ad does not have to be built from scratch. Ads Manager has a route called "Use existing posts" that turns a post already published on your Facebook Page or Instagram account into an ad. Before the November change this route allowed only one post per ad, so promoting five posts meant building five ads [P]. A notice shown in Ads Manager, quoted by a practitioner, says an ad can now hold up to five posts [P].

Why the system behaves this way: Meta says it shows each person the one of the five posts that person is most likely to engage with [P]. So one ad becomes a small set of candidate creatives, and Meta's delivery system, not the advertiser, picks which candidate each person sees [I]. This is the same logic as other automated creative selection: you give the system options and it matches option to person.

Where it appears: in the Ad creative section, the Posts field shows a counter of selected posts out of a maximum of five. You add posts either with the Select posts button or by typing in a post ID [P].

Worked example [I]: a shop has five organic posts about autumn products. Before: five ads, each needing its own name, budget share and review. After: one ad with five posts, so the ad count for these five posts falls from 5 to 1. Whether that also counts as one ad against a Page's ad limit is not stated; the source leaves it open [P].

Decision it drives: whether to consolidate several similar posts into one ad. Common mistakes to avoid [I]: assuming you can force a particular post to a particular audience (Meta chooses per person), and assuming reporting will show results per post (the source does not say how reporting works for multi-post ads).

What is not confirmed: Meta did not announce the change in the source, and there is no rollout date, market list or account eligibility [P].

Sources: F16, F17, F18, F19, F21, F22

#### Offers added to copied ads (Offer merchandising)

A [**copied ad**](14-glossary.md#copied-ad) is, in plain words, an ad that reuses or duplicates content that already exists. The practitioner report that uses the phrase does not define it, and no platform page found defines it either, so read it here as "an ad reproduced from an existing ad or post" [I].

The report concerns a setting area called Offer merchandising, found in Commerce Manager (Meta's tool for managing a shop and product catalog) under Settings. It controls which offers Meta may display automatically on Facebook and Instagram for ads that lead to a shop or product browsing [P]. Three checkboxes are described:

| Checkbox | What it lets Meta do | Where listed |
|---|---|---|
| Detected offers | Display offers Meta detects from your website and your ads | Under the "All ads" heading, which is headed by a statement that Meta can automatically display detected offers in your ads [P] |
| Sale events | Show sale events detected from your ad creative text, for ads leading to shop or product browsing | Offer merchandising [P] |
| Seasonal event names | Show seasonal event names next to related offers, for ads leading to shop or product browsing | Offer merchandising [P] |

In the account shown in the post, the Detected offers box was ticked [P]. The headline finding is that Meta can add website offers to these ads even when the advertiser has promotions turned off [P].

Why this matters: an offer shown in your ad is a commercial claim made in your name. If the system reads a discount from your website and adds it to the ad, the ad can say something you did not write [I].

What is not known: the post does not show whether a running ad with promotions turned off can also pick up a detected offer (this is the author's open question, an opinion). It gives no Meta announcement, start date or default status for the Detected offers setting. It does not state whether every advertiser sees the Offer merchandising page or only those with a shop, catalog or Commerce Manager account [P]. The author advises disabling Detected offers to keep full control of offers in ads; that is the practitioner's opinion, not a Meta recommendation [P].

Related earlier change: Meta was reported to turn on product browsing in existing ads on 28 October 2026 unless advertisers opted out [P]. A figure cited from an earlier trade-press report gives a 3% average conversion gain from a Meta experiment across about 117,700 advertisers [P]; this is Meta's experiment result as reported, with no further method given.

Sources: F7, F8, F9, F10, F11, F12, F23, F87, F88, F89, F90, F152, F225

#### What advertisers cannot control

Collecting the reports above, these are the settings that, as of December 2026, advertisers reportedly could not fully control [P]:

1. Which of up to five posts in one ad a given person sees (Meta picks per person).
2. Offers the system detects and adds, unless the Detected offers box is cleared in Commerce Manager.
3. AI personalisation: REI said Meta auto-enrolled it in an AI personalization tool that altered a bicycle ad image, so advertisers must check that setting (reported 22 June 2026).
4. Threads feed placement, which is on by default for new Advantage+ and manual placement campaigns.
5. Page ad limits, whose rules were unclear after the 22 September message above.

Sources: F1, F16, F153, F165, F225

### 2.2 Measurement, views and reporting

This section covers changes to what counts as a view or a result. It points to modules 10 and 24, which hold the underlying measurement rules. All items are trade-press or practitioner reports as of December 2026.

#### What changed

| Metric | Old rule | New rule | Date |
|---|---|---|---|
| ThruPlay duration setting | One value: 15 seconds [P] | A dropdown with two values, 6 seconds and 15 seconds; 15 seconds stays the default [P] | Reported 16 Nov 2026 |
| Delivery target for videos shorter than 6 seconds | Not stated in the reports | Delivery aims at up to 97% completion instead of the 6-second mark [P] | Reported 16 Nov 2026 |
| Video threshold for engage-through attribution | 10 seconds [P] | 5 seconds [P] | March 2026 |
| Pixel conversion counting | Not stated | A Meta Pixel setting was reported to count more conversions from 12 Nov 2026 unless advertisers opt out; no detail given [P] | 12 Nov 2026 |
| Product-level reporting for catalog campaigns | Not stated | A panel with seven metrics was reported, as documented by a practitioner [P] | Reported 22 Oct 2026 |

Sources: F25, F42, F43, F44, F48, F138, F174

#### ThruPlay at 6 seconds

[**ThruPlay**](14-glossary.md#thruplay) is Meta's counted video view for video-viewing goals: a person watching a video ad for the selected duration is counted as one ThruPlay [I]. Until now the duration was 15 seconds. Meta added a 6-second option beside it, according to a LinkedIn post [P]. The dropdown offers 6 and 15 seconds, and 15 stays the default [P].

Where it appears: the setup uses the performance goal Maximize ThruPlay views in the ad set. The 6-second goal is offered only in the Awareness and Engagement objectives, for auction and reservation campaigns [P].

Why it behaves this way [I]: delivery is steered toward people likely to produce the chosen event. A shorter bar is reached by more viewers, so the system can find ThruPlays more easily and each one tends to cost less, though each one also represents less attention.

Formula: cost per ThruPlay = spend divided by ThruPlays. Worked example (invented numbers, for illustration only) [I]: spend 100 dollars. At the 15-second setting the ad earns 2,000 ThruPlays, so cost per ThruPlay is 100 / 2,000 = 0.05 dollars. At the 6-second setting the same spend earns 5,000, so cost per ThruPlay is 100 / 5,000 = 0.02 dollars. The second figure is lower because the event is easier to reach, not because the ad got better. A practitioner makes the same point: a cost per ThruPlay at 6 seconds and one at 15 seconds measure different things and are not directly comparable (opinion) [P].

Decision it drives: do not compare a campaign using 6 seconds with an older one using 15 seconds on cost per ThruPlay alone. Keep the duration the same within a test [I].

What is not known: the article says it is unknown whether the ThruPlay and cost per ThruPlay reporting columns follow the selected duration [P]. Whether old results are restated is also not stated.

Sources: F24, F25, F42, F43, F44, F45, F46, F47, F139

#### Engage-through attribution at 5 seconds

Attribution means deciding which ad gets credit for a later result. Engage-through attribution is a rule that credits an ad after someone engaged with it, for video by watching it for a minimum time [I]. In March 2026 Meta reportedly cut that video threshold from 10 seconds to 5 seconds [P]. Effect [I]: more conversions can be credited to video ads than under the old rule, so a month before and after March are not like for like.

Meta also claims, from its own unpublished research, that five seconds of attention accumulated over a week drove 32% more offline sales than one continuous five-second view [P]. No study was published, so this cannot be checked.

Sources: F48, F49

#### Comparing old and new results

Rules for comparison [I]: (1) note the date a setting changed and do not mix periods across it; (2) where possible, run old and new settings side by side rather than before and after; (3) for the Pixel setting reported to count more conversions from 12 November, expect a step up in counted conversions that is not a performance change. The Pixel report gives no detail beyond the date and the opt-out [P].

Sources: F174

### 2.3 App ads and value optimisation

This section covers the change to app campaign optimisation windows. It points to module 09, which explains app campaigns.

#### Terms

An app campaign promotes a mobile app. [**Value optimisation**](14-glossary.md#value-optimisation) tells Meta's delivery system to look for people likely to bring higher in-app purchase value, not just any purchase [I]. An optimisation window is the number of days after a person acts (for example installs the app) over which their purchase value is counted for that optimisation [I]. Return on ad spend (**ROAS**) is revenue divided by ad spend.

#### The change

Meta added a 28-day optimisation window to in-app purchase value optimisation, next to the existing 7-day window [P]. Advertisers who want the shorter view can keep the 7-day window [P]. Meta positions the 28-day window for apps where purchase value grows after day seven [P].

| Item | Detail |
|---|---|
| Android | Live for all eligible Android app campaigns as of 2 December 2026 [P] |
| iOS | Still in testing, no date given [P] |
| Test advice from Meta | Compare both windows on 28-day ROAS from one measurement source, such as a mobile measurement partner or internal reporting; test the two settings for at least 4 weeks [P] |
| Meta's own test | 28-day window gave over 4.7% higher 28-day ROAS than 7-day value optimisation; no test dates, sample size or method published; Android only [P] |
| Single advertiser | Playrix reported 37.6% lower cost per in-app purchase and 60% more in-app purchases versus its usual 7-day approach; test length and spend not stated [P] |
| Caveat from Meta | Results of the 28-day window are not guaranteed and may vary by advertiser, vertical and setup [P] |

Why a longer window can change delivery [I]: the system learns from the purchase values it observes. With a 7-day window it learns from what people spend in their first week, so it favours people who spend early. If a game's best players spend mostly in weeks 2 to 4, the 7-day signal misses them. A 28-day window lets the system see them.

Worked example (invented numbers) [I]: Player A spends 2 dollars on day 1 and 5 dollars over days 2 to 7, then 30 dollars over days 8 to 28. Under the 7-day window A's value is 2 + 5 = 7 dollars. Under the 28-day window it is 7 + 30 = 37 dollars. If you spent 10 dollars to acquire A, the 7-day ROAS is 7 / 10 = 0.7 and the 28-day ROAS is 37 / 10 = 3.7. This is why Meta says to judge both settings on 28-day ROAS: a 7-day number would hide the late spending.

Consistency check [I]: if spend is the same, 60% more purchases means cost per purchase falls to 1 / 1.6 = 0.625 of the old level, a 37.5% fall. That is close to the reported 37.6%, so the two Playrix figures agree with each other, assuming spend was equal.

Decision it drives: which window to choose per app. Reasonable reading of the statements [I]: keep 7 days where most value arrives in the first week; test 28 days where value builds later; do not call the test early, because a 28-day window needs at least 28 days of data to show its own result.

Common mistakes [I]: comparing the two settings on 7-day ROAS (this favours the 7-day setting by design); mixing measurement sources; ending a test before 4 weeks; assuming the Android result applies to iOS (still in testing).

Sources: F34, F35, F53, F54, F66, F67, F68, F69, F70, F71, F72

### 2.4 Commerce and Meta's AI assistant for shopping

This section keeps only what affects businesses. It points to modules 07 and 26. Everything here is trade-press reporting of Meta statements, partner posts and third-party estimates; no Meta page was found for the details, so figures are "as of December 2026".

#### What Muse is

[**Muse**](14-glossary.md#muse) is Meta's AI assistant and agent app. An agent here means software that does tasks for a person, such as planning a shop or buying, instead of only answering questions [I]. It is for users aged 18 and over [P]. Meta released it in the United States on 8 September 2026, through its own apps, muse.ai and WhatsApp [P].

| Market | Date | Notes |
|---|---|---|
| United States | 8 Sep 2026 | First launch [P] |
| US and Canada, small businesses | 29 Sep 2026 | Muse agent linked to Meta ad accounts and 15 outside business tools, including Shopify, Stripe, QuickBooks and Klaviyo [P] |
| US (voice and avatars) | 5 Nov 2026 | Canada left out at first; no date given for Canada at that time [P] |
| Everywhere Muse is available (spaces) | From 6 Nov 2026 | No countries, devices or subscription tiers named [P] |
| Canada | Voice rolling out from 18 Nov 2026; spaces from 18 Nov 2026 | See the date note under "What is not known" [P] |
| Australia | 17 Nov 2026 | Ten weeks after the US launch; nine named local connector partners [P] |
| United Kingdom | 24 Nov 2026 | Adults 18+ on iOS, Android, muse.ai and WhatsApp; 15 retail and travel launch partners [P] |

Check on "ten weeks" [I]: 8 September to 17 November is 70 days, which is ten weeks.

Sources: F100, F108, F119, F126, F133, F148, F149, F150, F156, F158, F160, F162, F166, F79, F86, F107, F118

#### What Muse does for shopping

Muse can plan, build a basket and check out inside the chat. Examples reported:

- Canada: meal planning, basket building and check-out, but only with participating Loblaw banners, which Meta does not name. Muse remembers brand preferences and details such as food allergies for later grocery planning [P].
- United States, Walmart (24 Nov 2026): shoppers find products, build a basket and pay inside the chat. Payment uses a card saved in the shopper's Walmart account, at the same prices as Walmart.com [P].
- United Kingdom: Muse can check out with Shop Pay at Shopify stores that support it, using details the shopper has already saved there [P]. For some partners a user can link a personal account so Muse can reorder shopping or retrieve bookings; for others Muse navigates the partner website, and Meta does not say which is which [P].
- Australia: connector features roll out progressively, some only after launch [P].

Approval: Muse asks the user before sensitive actions such as sending an email or making a purchase [P]. For small businesses, Meta said the Muse agent would not publish, send or spend anything without the owner's approval (29 September 2026) [P].

Sources: F82, F83, F84, F93, F96, F127, F128, F131, F132, F134, F76, F117

#### What merchants control

The Walmart example is the clearest published picture, and it shows a retailer-controlled design:

1. Product choice: for requests routed through the Walmart Agent Gateway, Walmart's own systems choose the matching products, not Muse [P]. Walmart says the gateway lets agents find Walmart products without sharing customers' wider purchase history with others; the post does not say what Meta sees of the conversation [P].
2. Spending approvals: the shopper sets up a Walmart Agent Profile the first time they add an item to the cart through Muse, inside the Walmart account, including a spending limit [P]. The setting offers approval for each order over 0, 50, 100 dollars or a custom amount [P].
3. Price: the same as Walmart.com [P].

Worked example [I]: a shopper picks the 50-dollar threshold. An order of 40 dollars goes through without an approval step; an order of 65 dollars triggers an approval request. At the 0-dollar threshold every order does.

Outside Walmart, what a typical merchant controls is not published: Meta has announced no merchant terms [P]. Note that Offer merchandising (section 2.1) is the setting area where a merchant chooses which offers Meta may display automatically [P].

How Muse picks products when it is not using a retailer feed: Profound found that 4 of Muse's 6 typical shopping picks came from two websites Muse browsed, not from Meta's catalog; another report describes it as a small exploratory sample [P]. Reading [I]: being visible on well-ranked third-party websites may matter as much as having a Meta catalog. The sample is too small to say how general this is.

Sources: F97, F98, F94, F95, F96, F87, F125, F136, F106

#### Fees, ads and data

- Transaction fee: on the third-quarter call (21 October 2026) Meta said it expects a fee based on transactions Muse helps complete, while Muse stays free for most people [P]. No fee level, start date or merchant terms have been published (the author's statement, as of 8 November) [P]. Formula [I]: fee = rate x order value. Illustration only, with an invented rate of 2%: on a 200-dollar order the fee would be 4 dollars. Meta has published no rate.
- Ads inside Muse: Meta announced none as of November 2026 (author's statement) [P]. Meta says Muse conversations and data in the Muse virtual machine are not shared with its advertising systems; this does not cover advertising inside Muse [P].
- Personalisation link: Zuckerberg described an optional link that would let Muse help personalise people's content and ads across Meta, with no launch date, mechanism or data details [P].

Sources: F99, F124, F106, F104, F193, F105, F191

#### Reach and traffic signals

Third-party estimates, not Meta figures [P]: Sensor Tower estimates 10 million US downloads in 40 days and 2.5 million US daily active users by 20 October 2026, 14-day retention of 23% for US September installers, and that 39% of Meta's October advertising spend went on promoting Muse. Check [I]: 2.5 million of 10 million is 25%, matching Zuckerberg's statement that about a quarter of users use it on a given day (US and Canada) [P]. Zuckerberg also said shopping is Muse's most common use, with over a quarter of users engaged in it and average purchases above 200 dollars [P].

Traffic to your site: in a DataDome sample, 99.3% of Muse requests came from cloud and content delivery networks rather than home broadband; HUMAN Security data for October put Muse at 59% of agentic traffic on the sites it protects, mainly in North America [P]. Reading [I]: if you analyse website traffic, Muse visits will look like automated cloud traffic, not like people on home connections.

Consumer trust: a YouGov poll for ACI Worldwide found 60% of UK adults would drop an AI shopping agent after one mistake, and 19% trusted AI to make everyday purchases within rules they set (sample size not stated) [P].

Sources: F109, F110, F111, F121, F112, F123, F135, F194, F74

#### Other Muse changes seen in the period

Muse share links were halted on 20 October 2026 after 6,800 of them appeared in public DNS records [P]. Muse spaces (consumer feature) are created by describing them in plain language; they can be placed in the sidebar or main tabs, hidden, or scheduled, and refresh in the background once apps are connected, at an unstated frequency [P]. Voice is customisable in the UK, with hundreds of options [P]. Muse is free for most use in the UK, with optional subscription plans; no plan names, prices or limits were published [P].

Sources: F120, F101, F102, F103, F161, F129

### 2.5 AI tools and automation for advertisers

This section covers AI features and third-party AI tools that change how Meta ads are made or run, with what is reported about control and reporting. It points to module 26. Items marked "(opinion)" are a writer's view, not a measured result. All items are reports as of December 2026.

#### Adoption and tools

| Item | What is reported | Date |
|---|---|---|
| Generative AI creative tools | Nearly 10 million advertisers used at least one generative AI creative tool in Q3 2026, up from more than 8 million in Q1 2026 (Meta CFO on the earnings call) [P] | 21 Oct 2026 |
| Ads AI Connectors | Opened in beta, letting agents create and edit campaigns [P] | 29 Apr 2026 |
| Muse agents | Zuckerberg said more than 10 million people in the US and Canada had set up Muse agents within about six weeks, no country split [P] | 21 Oct 2026 |
| Muse Image (developer page) | Priced at 0.01 dollars per image; the page lists ad variant generation, catalog imagery and per-user personalization among its uses; this is developer API pricing, not an advertiser ad rate [P] | 9 Nov 2026 |
| Muse Image features | Presets, reference to a user's uploaded photos, and a markup tool for edits [P] | 7 Jul 2026 |
| Advantage+ use | 48% of 50 surveyed EU advertisers had used Meta Advantage+ [P] | 5 Nov 2026 |

Worked example [I]: at 0.01 dollars per image, 1,000 generated images cost 10 dollars through the developer interface. This is not what an advertiser pays inside Ads Manager.

Sources: F142, F154, F147, F143, F151, F155, F157, F77, F75, F146

#### Control, disclosure and reporting

- Automatic enrolment: REI said Meta auto-enrolled it in an AI personalization tool that altered a bicycle ad image [P].
- Disclosure: the "AI-created media" checkbox in Ad creative may add an AI info label to the ad [P]. A Resemble AI scan found only 2 of 3,379 AI-flagged Meta ad files disclosed AI use [P]; arithmetic [I]: 2 / 3,379 is about 0.06%. An NYU Stern finding, cited by the IAB's August 2026 framework, found that disclosing generative AI involvement cut click-through by 31.5%; it concerns general display and social ads, not Meta specifically [P]. Reading [I]: advertisers face a trade-off between labelling AI use and possibly lower click-through; the Meta-specific effect is not known.
- Responsibility: a proposed Meta term making advertisers solely responsible for Meta's AI edits to their ads was reported on 22 October 2026, in one of the term sets paused on 5 November 2026; it is proposed, not in force [P] (see 2.6).
- Placement control: reports said some advertisers lost placement controls, with value rules capping bid cuts at 90%; these reports were cited by a practitioner and not confirmed by Meta [P].
- Muse for small businesses: Meta says it does not publish, send or spend anything without the owner's approval [P].
- Measuring what worked: see the evidence block below on AI creative and attribution.

Sources: F1, F20, F144, F145, F164, F263, F117

### 2.6 Terms, data and website crawling

This section covers Meta's business terms (including the website-crawling terms, now paused), account changes and data use. It points to modules 13 and 25.

#### Timeline of the business terms

| Date | Event | Status |
|---|---|---|
| 22 Oct 2026 | A proposed term making advertisers solely responsible for Meta's AI ad edits reported [P] | Proposed, not in force |
| 23 Oct 2026 | Meta moved the effective date of the Commercial Terms and Self-Serve Ad Terms to 20 November 2026, after publisher complaints (Meta spokesperson to Reuters) [P] | Superseded by the pause |
| 28 Oct 2026 | Andy Stone (Meta) said on X that Meta would delay implementing if its industry consultation ran past 20 November [P]; the same day a Norwegian district court (Oslo) temporarily blocked Meta's new terms after 10 media groups sued [P] | Interim order |
| 30 Oct 2026 | UK Competition and Markets Authority (CMA) investigation covers Meta's existing commercial terms and revisions, with an information-gathering phase running until January 2027 [P] | Open |
| 3 Nov 2026 | A Sao Paulo state court suspended the crawling clause for members of Brazil's three national media associations; fine of R$1m a day, capped at R$100 million, if Meta scrapes Brazilian media sites for AI [P] | Interim order, members only |
| 5 Nov 2026 | Meta paused the revised terms; existing terms stay in effect; Meta is consulting stakeholders and will publish an update only when it has more to share [P] | Paused |
| 18 Nov 2026 | Meta says it expects to engage news publishers, other stakeholders and regulators in early 2027 before rollout; account holders will be notified before any new terms take effect, with a review period of unstated length [P] | Paused into 2027 |

The Oslo and Sao Paulo orders last until the courts rule on the cases [P].

Scope: as drafted, the crawling clause applied to websites linked to any business using Meta's products, not only news sites; the clause is paused [P].

#### What the crawler rules say now

As read on 21 November 2026, Meta's crawler documentation lists five crawlers and does not mention the Commercial Terms [P]. It says to block a crawler by adding a disallow rule to robots.txt (the public file on a website that tells crawlers what they may fetch), and warns that crawlers may cache robots.txt for up to 24 hours [P].

Worked example [I]: you add a disallow rule at 09:00. A crawler that last read your file at 08:30 may keep using the old copy until about 08:30 the next day, so some visits can continue for up to a day after your change.

What it drives [I]: if you want to restrict Meta's crawlers, the documented method is robots.txt, and you should expect a delay of up to 24 hours before it takes effect. Whether blocking affects ad delivery is not stated by any page found.

Sources: F164, F186, F195, F185, F250, F187, F251, F262, F40, F184, F92, F197, F198, F196, F199, F39

#### Account changes: Meta Account

Meta says Accounts Center will be updated to a **Meta Account** automatically over a rollout of about one year, with users told after each change (post of 23 April 2026, as reported) [P]. Details from the help page "About Meta Accounts" (page dated 7 November 2026 in the report) [P]:

| Point | Detail |
|---|---|
| Availability | Only in some locations, not named |
| Contents | Every Meta Account must hold at least one profile or device; on first update it includes only the profiles and devices already added to the same Accounts Center |
| Security | Two-factor authentication applies to every profile and device in the same Meta Account |
| Number | A person can hold several Meta Accounts, for example one for Facebook and one for Instagram |
| Manages | Password, personal details and ad preferences in one place for its profiles |
| Gaps | Some features do not yet work for WhatsApp |

What it means for advertisers is not stated by any page found.

Sources: F176, F177, F178, F179, F180, F181, F182, F183

#### Data use

- Muse and ads: at launch (8 September 2026) Meta said Muse conversations and data are not shared with its ad systems, including data inside each user's Muse Secure VM (virtual machine) [P]. An analysis cited second-hand reports a commitment to the same effect [P]. The statement does not cover advertising inside Muse [P].
- Muse and training: Meta said users can opt out of having interactions used for model training; in the UK a user can switch this off at any time in Settings, and the setting is on by default when a user starts using Muse, under Data controls [P].
- Optional personalisation: users who opt in may connect Muse to personalisation of content and ads across Meta (stated plan, no mechanism) [P].
- Pixel: a Meta Pixel setting was reported to count more conversions from 12 November 2026 unless advertisers opt out [P].
- Proof standard in Italy: a company claiming data never leaves the device must prove it with architecture descriptions, traffic records or independent verification; screenshots were not enough [P] (see 2.7).

Sources: F173, F189, F188, F193, F190, F130, F192, F85, F191, F174, F175

### 2.7 Regulation and enforcement in the EU and elsewhere

This section lists regulatory decisions that could affect advertisers and marks what is final and what is only a proposal, opinion or preliminary view. It points to module 13. Sources are trade-press reports of the decisions; the original texts were not available, so wording is as reported, as of December 2026.

#### Terms used

- The [**Digital Services Act**](14-glossary.md#digital-services-act) (DSA) is an EU law on online platforms. In this period it appears in three ways: public ad repositories (Article 39), rules on how users report illegal content, and a fine ceiling of 6% of total worldwide annual turnover [P].
- The [**Digital Markets Act**](14-glossary.md#digital-markets-act) (DMA) is an EU law on very large platforms called gatekeepers, which here include Google, Meta and Amazon [P]. It matters to advertisers because a European Commission study looked at whether the DMA opened up advertising data to them.
- A [**scam ad**](14-glossary.md#scam-ad) is an advertisement that tries to defraud the people who see it, for example one that points to a scam, phishing or malware link [I].
- [**Pay or consent**](14-glossary.md#pay-or-consent) is a model in which a platform asks people either to agree to personal data use for advertising or to pay for an ad-free version [I]. The EU "pay or data" debate in this period is about whether a service that takes personal data can be called free [P].

Sources: F207, F258, F29, F27, F206, F167, F170

#### Decisions at a glance

| Decision | Who | Date | Status | What it could mean for advertisers |
|---|---|---|---|---|
| Scam ads: Meta failed to put enough measures in place | European Commission, under the DSA | 3 Dec 2026 | Preliminary findings; a fine, capped at 6% of worldwide annual turnover, follows only if confirmed [P] | Possible stronger advertiser verification and bulk reporting of suspicious ads [P] |
| Illegal-content reporting and appeals: seven commitments | European Commission | 30 Nov 2026 | Binding; four months to deliver; start date of the period not stated [P] | Easier reporting for users, including of fraud and scam ads [P] |
| Facebook Android gallery access | Italian data protection authority (Garante) | 13-14 Nov 2026 | Decision; appealable; 805 million euro fine [P] | Consent rules for device access; no ruling on advertising software [P] |
| Free Facebook case C-643/25 | Advocate General, Court of Justice of the EU | 19 Nov 2026 | Opinion only, not binding; no judgment date [P] | May affect whether data-funded services can be called free [P] |
| Digital Fairness Act | European Commission | 11 Nov 2026 | Proposal, not adopted law [P] | Fines of up to 6% of worldwide turnover if adopted [P] |
| DMA and ad data access | Study for the European Commission (AWO) | 5 Nov 2026 | Study findings, not a decision [P] | Limited advertiser access to Meta ad data [P] |
| Website-crawling terms | Courts in Oslo and Sao Paulo | 28 Oct and 3 Nov 2026 | Interim orders until courts rule [P] | See 2.6 |
| Digital ad code findings | ASCI (India) | 29 Nov 2026 | Industry-body report, Apr-Sep 2026 [P] | Brand and category exposure in India [P] |
| Account disablement appeals | Canada's privacy commissioner | 27 Nov 2026 | Voluntary compliance letter [P] | Meta committed to decide most appeals within 15 days [P] |

Sources: F201, F245, F202, F246, F252, F253, F249, F254, F230, F235, F56, F32, F204, F210, F205, F211, F27, F250, F251, F243, F52, F73

#### Scam ads: preliminary findings (3 December 2026)

The Commission says six example scam-ad measures are missing or weak at Meta, including advertiser verification and letting users easily report high volumes of suspected scam ads [P]. These are illustrative examples, not binding [P]. If the findings are confirmed, the penalty could reach 6% of worldwide annual turnover [P].

Worked example of the ceiling [I]: the Italian decision (below) gives a legal maximum of 6,841,395,745 euros for 4% of worldwide turnover, which implies turnover of about 171 billion euros (6.841 / 0.04). 6% of that is about 10.3 billion euros. This is an inference from Italy's figure, not a number the Commission gave; the financial year used is not stated.

Meta's own figures: it said it removed more than 159 million scam ads in 2025, and 92% of them were removed before anyone reported them [P]. Arithmetic [I]: 92% of 159 million is about 146 million. Gen Threat Labs research, cited in the EU study, found that 30.9% of 14.5 million ads shown on Meta platforms in the EU and UK pointed to a scam, phishing or malware link [P]; [I] 0.309 x 14.5 million is about 4.5 million ads. These are different measures from different sources and are not comparable.

DSA ad repositories: designated platforms, including Meta, do not list ads served through open-web intermediaries such as Meta Audience Network in their Article 39 ad repositories (the study's reading of platforms' interpretation) [P].

Sources: F201, F202, F203, F245, F246, F247, F206, F207, F231

#### Illegal-content reporting commitments (30 November 2026)

The Commission made seven Meta commitments on EU illegal-content reporting and appeals legally binding [P]. Key points [P]:

1. Reporting tools reachable within two clicks, down from 11 to 20 clicks; implementation within four months, with the start date not stated by the Commission.
2. Users pick a category (fraud, scam or illegal goods) instead of writing a legal explanation; unnecessary requirements removed; URL and name pre-filled for signed-in users.
3. Emotionally manipulative prompts removed, such as urging users to consult a lawyer first.
4. Illegal-content reports kept separate from reports of terms-and-conditions breaches.
5. The Commission will monitor compliance under DSA Articles 16(1), 25(1) and 20(3); breaking a binding commitment allows a fine of up to 6% of worldwide annual turnover.

Not covered: the investigation into deceptive advertisements and disinformation, and into political content visibility, remains open. The Commission has not said whether the redesigned flows reach users outside the EU [P]. Separately, the Commission preliminarily found on 29 April 2026 that Meta's under-13 reporting tool required up to seven clicks; that finding is not yet binding [P].

Sources: F248, F249, F252, F253, F254, F255, F256, F257, F258, F259, F36, F37, F38, F215

#### Italy: Facebook Android gallery decision (13-14 November 2026)

What happened: the Garante fined Meta Platforms Ireland Limited 805 million euros because the Facebook Android app read photos without specific consent [P]. The fine is payable within 60 days of notification unless the case is settled [P].

Numbers: starting amount 700 million euros, 10.2% of the legal maximum of 6,841,395,745 euros, raised to 805 million [P]; [I] 805 / 6,841 is about 11.8% of the maximum. The release says the fine equals about 0.47% of Meta's worldwide turnover [P]. Meta can settle by complying with the orders and paying half within the appeal period; the figure of 402.5 million euros is the press outlet's own calculation, not the decision's [P]. The Garante weighed four aggravating factors and one mitigating factor [P]. Italy estimated 18 to 22 million Italian Android users of the feature, because Meta gave no count [P].

Orders [P]: separate and specific consent for gallery access, not combined with the photo-publishing permission or other functions, explaining what the feature is for, that it accesses the gallery and how to disable it; feature off by default and switched on only after express choice; users who already granted the Android photo permission must be asked again; settings screen must match what the feature does in every app version used in Italy; report ongoing initiatives within 30 days, set consent and default-off within 60 days, and report fixes with technical documentation and the number of consenting users within 90 days. If Meta misses the 60 days, the feature may not run, and data from it may not be processed, without the required consent. The published text gives no notification date, so deadlines cannot be fixed from the public record.

Why: the Garante reads Article 122 of the Italian Privacy Code (which applies EU ePrivacy rules) to mean that any access to information on a smartphone needs free and informed consent, even if no data leaves the device or no harm results. Meta's contract and legitimate-interest bases could cover processing before and after the access, not the access itself. An app-wide Android permission granted to post a photo does not count as consent for a separate feature that scans the photo archive. On Android 14 one system prompt covered both photos and videos, though they are two separate permissions (test on one phone, one app version). The in-app tips option was preset as active before the system permission was granted [P].

Disputed or open: Meta says its flow changes were made after the complaint and the Garante counted them as mitigating but late, applying only to users who update the app [P]. Meta says it fixed the setting display in Facebook app version 581, but users who have not updated still see the old interface [P]. The Garante says the violation continues for users who have not updated and for users who already granted the permission; the English version mentions only the first group [P]. Meta says the settings page has been available since 2023 [P].

Limits: only the gallery access step, only Italian users, only Facebook on Android; the Irish Data Protection Commission keeps competence over processing before and after the access [P]. The decision does not rule on whether gallery content was used for AI training (Meta denies it was) nor on a 2026 cloud gallery feature, which Meta says launched in the EU in early 2026 after consulting the DPC [P]. It does not rule on advertising or measurement software [P]. Appeal goes to the ordinary court within 30 days of communication, or 60 days for an appellant resident abroad [P].

Why this matters to advertisers [I]: the consent logic (consent for the device access itself, regardless of later legal basis) could apply to other apps and SDKs; no page found says Meta ads were affected.

Sources: F56, F57, F58, F59, F60, F61, F62, F63, F64, F65, F13, F31, F32, F91, F216, F217, F218, F219, F220, F221, F222, F223, F224, F226, F227, F228, F229, F230, F231, F232, F233, F234, F235, F236, F237, F238, F239, F240, F241

#### "Free" Facebook and pay or consent (19 November 2026)

The Advocate General (an adviser to the EU's Court of Justice whose opinion is not binding) proposed in case C-643/25 against Meta Platforms Ireland that the cost of a free service includes handing over personal data, unless the data are processed only to supply the service or meet legal obligations [P]. Under that reading, businesses may offer data-funded services but may not call them free where personal data is required [P]. The Court has only started deliberating and no judgment date is set [P].

Context [P]: Meta's third Digital Markets Act compliance report says its Less Personalized Ads option rolled out to all European Economic Area users in January 2026. BEUC, a consumer group, argued in March 2026 that this consent flow still breached the DMA, the General Data Protection Regulation (GDPR) and the Unfair Commercial Practices Directive (UCPD); this is an opinion, not a decision. The proposed Digital Fairness Act (11 November 2026) would replace the UCPD, with fines of up to 6% of worldwide turnover, and still needs Parliament and Council agreement. A CNIL-commissioned French survey (December 2024) found 25% to 48% of users would pay 5.50 to 9 euros a month for ad-free services, depending on the service.

Sources: F167, F169, F170, F204, F210, F208, F209, F205, F211, F212

#### Elsewhere

- India: ASCI (Advertising Standards Council of India) counted 1,563 Meta ads that broke its code from April to September 2026, which is 73.4% of digital violations; 90% were paid sponsored ads rather than posts on brand handles; 41% of the sponsored ones promoted outright-prohibited categories, such as offshore and illegal betting; Facebook and Instagram are not split [P]. Arithmetic [I]: about 1,407 paid ads (0.9 x 1,563) and about 2,130 digital violations in all (1,563 / 0.734).
- Türkiye: bans accounts for under-15s from 1 November 2026 (regulation published 10 October 2026); new accounts are age-checked from 1 November, existing accounts must be verified by 31 March 2027; users aged 15 to 17 must get a segregated service with messages only to accounts they follow [P].
- UK: the CMA opened a form to report problems with Muse or other AI agents [P]; a regulator letter dated 23 October 2026 predates Muse's UK launch [P].
- Australia: the ACCC (Australian Competition and Consumer Commission) opened its third annual Black Friday and Cyber Monday advertising sweep on 10 November 2026, extended to promotional emails and social media [P].
- California: SB 1119 (Adam's Law), signed 10 September 2026, requires companion chatbot operators to assess child-related risks and submit findings to an independent auditor; it applies to operators generally, not only Meta [P].

Sources: F243, F33, F244, F214, F172, F171, F163, F264, F261, F265

### 2.8 Messaging and new apps

This sub-section covers messaging and app surfaces that changed or were tested between 5 November and 4 December 2026 (and a few earlier changes that the same reports mention). No platform page was found among the sources for this part. Every item below comes from trade-press reports, some of which quote Meta, so the detail sits in the evidence tables that follow, each tagged `[P]`. This opening only explains how to read them and where each item connects.

#### Why messaging surfaces matter to an advertiser
Many advertising formats end in a conversation: a person taps an ad and a chat opens in WhatsApp, Messenger or Instagram. So a change in who can be messaged, how a contact is identified, or how an AI assistant reads a person's accounts can change where leads come from and what a business may do with them. [I] The detailed mechanics of click-to-message ads and the WhatsApp Business Platform belong to module 08; the policy, privacy and age-protection side belongs to module 22. This sub-section only records what changed, where, and how sure the report is. [I]

#### Terms used in this sub-section
**Muse** is Meta's AI assistant, which Meta launched in the United States on 8 September 2026 and which could be reached on iOS, Android, the muse.ai site and directly inside WhatsApp. [P] See [**Muse**](14-glossary.md#muse). The **Digital Services Act** (DSA) is the European Union law that sets duties for online platforms, including the largest ones; the reports here say Facebook and Instagram are each designated a "very large online platform" (at least 45 million monthly EU users). [P] See [**Digital Services Act**](14-glossary.md#digital-services-act). A **scam ad** is an advertisement placed to defraud the person who sees it; the reports here treat knowing who is behind each ad as the first example of a measure against them. [P] See [**scam ad**](14-glossary.md#scam-ad).

#### How sure is each report
All items are reported by a trade-press site (PPC Land). Where the report quotes Meta, the evidence table says so; where it gives its own reading, the table says that too. Test-only features (such as Direct) apply only to the markets named. Treat an item as a "reported change", not as a rule on a Meta help page, until a Meta page confirms it. [I]

Sources: F288, F289, F284

## 3. Practitioner evidence

#### Creative, AI creative and disclosure (sections 2.1, 2.5)
Practitioner and trade-press evidence suggests many advertisers do not know which creative works, and that Meta's own AI-creative claims come without published methods. None of these is a controlled test of a Meta setting.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| EMARKETER and Perion survey, 15 Apr 2026 | 89.2% called creative important, but only 3.6% said creative performance was well understood and actively optimized; 72.1% waited for declines before changing creative | 111 US agency and marketing professionals | No platform page found addresses this |
| Kroger, Vidmob and MMA Global whitepaper, 30 Sep 2026 | About half of Kroger's investment went behind weaker-scoring creative | 1,934 Meta and DV360 ads scored by an external model; a single advertiser case; US presumed | Score comes from an outside model, not a Meta metric |
| Meta case study on UK agency Nest, reported Oct and Nov 2026 | Credited AI-made ads with 20% higher conversion rates than non-AI creative | No measurement period, baseline, method or control group stated; Meta's own case study | Platform claim, not independently checked |
| Meta white paper, 7 Oct 2026 | Partnership ads cut the median cost per incremental purchase by 45% | 20 EMEA conversion lift studies, 92% confidence; Meta's own claim | Platform claim; study details not published in the source |
| Resemble AI scan, reported Oct 2026 | Only 2 of 3,379 AI-flagged Meta ad files disclosed AI use | AI-flagged by the vendor's own detector; region not stated | Compare the "AI-created media" label in 2.1 |
| NYU Stern finding cited by the IAB framework, Aug 2026 | Disclosing generative AI involvement cut click-through by 31.5% | General display and social ads, not Meta-specific | No Meta statement on this |
| EU survey of 50 advertisers in six countries, 5 Nov 2026 | Facebook ranked first for ad fraud (named by 32.7%) and first for worst brand safety problem (named by 30.6%); 48% had used Meta Advantage+ | Small survey; answers are opinions of advertisers | Compare the Commission's preliminary scam-ad findings in 2.7 |

Sources: F2, F3, F26, F141, F41, F144, F145, F5, F28, F146

#### Measurement and costs (sections 2.2, 2.3)
Third-party and Meta-claimed figures give context for the ThruPlay and window changes but do not settle them.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Meta research claim, 15 Oct 2026 | Five seconds of attention accumulated over a week drove 32% more offline sales than one continuous five-second view | Study not published; region not stated | Context for Meta cutting the engage-through video threshold to 5 seconds |
| Lumen Research, 13 Oct 2026 | Purchase intent moved only after a median 47 seconds of cumulative attention | 270 cross-media campaigns, using Amazon Ads and Cint brand lift data | Points the other way: 6 seconds is short compared with 47 |
| Meta third-quarter results, 21 Oct 2026 | Average price per ad up 14% worldwide and 23% in the US and Canada; impressions up 10% | Meta's reported results | Arithmetic [I]: if the 10% is worldwide, impressions times price implies about 25% more ad revenue (1.14 x 1.10 = 1.254) |
| Meta for Business post, 21 Oct 2026 | Ad sets with fewer than about 50 conversions a week cost about 28% more per purchase | No sample or method disclosed | Platform claim, not independently checked |
| Meta test and Playrix, 2-3 Dec 2026 | See 2.3: over 4.7% higher 28-day ROAS; 37.6% lower cost per in-app purchase | Android only; sample, dates and method not published | Platform and partner claims; Meta itself says results are not guaranteed |
| AWO study for the European Commission, 5 Nov 2026 | Advertisers said they always had access to impression data (82%), conversions (46%), frequency (45%) and attribution data (18%) from Google, Meta and Amazon; only 58% said these gatekeepers provide raw data such as log-level data to verify results; Meta has not introduced placement transparency for Meta Audience Network like the placement reporting Google added | 50 advertisers in six countries; covers three gatekeepers together, not Meta alone | Study of the Digital Markets Act's effect; not a decision |

Sources: F49, F50, F51, F200, F54, F70, F71, F35, F29, F168, F27

#### Muse, commerce and reach (section 2.4)
The reach and traffic numbers for Muse are third-party estimates, and several come from a single source. They show scale and shopping behaviour but not results for advertisers.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Sensor Tower, 20 Oct 2026 | 10 million US downloads in 40 days; 2.5 million US daily active users; 14-day retention of 23% for US September installers; 39% of Meta's October ad spend went on promoting Muse | Estimates; US only | Zuckerberg's "about a quarter use it daily" is consistent (2.5 / 10 = 25% [I]) |
| Profound, reported Oct and Nov 2026 | 4 of 6 typical shopping picks came from two websites Muse browsed, not Meta's catalog | Small exploratory sample | No Meta statement on how Muse picks products outside partner feeds |
| DataDome, 15 Oct 2026 | 99.3% of Muse requests came from cloud and content delivery networks | Third-party sample, not UK-specific | Relevant to how merchants read traffic |
| HUMAN Security, October 2026 data | Muse was 59% of agentic traffic | Sites HUMAN protects, mainly North America | Same |
| YouGov for ACI Worldwide, 29 Jun 2026 | 60% of UK adults would drop an AI shopping agent after one mistake; 19% trusted AI to make everyday purchases within rules they set | UK adults; sample size not stated | Compare Muse's approval step before purchases |
| Meta-commissioned IPSOS survey, released Jun 2026 | Reels influences 81% of product discovery in India | Commissioned by Meta; reported 29 Nov 2026 | Platform-funded claim |

Sources: F109, F110, F111, F121, F125, F136, F135, F194, F74, F15

#### Instagram Direct, a stand-alone chat app (test)
In a test reported on 16 November 2026, Instagram's messaging was offered as a separate app called Direct, which does not require an Instagram account. The test is limited to Türkiye and Thailand. Meta has given no user numbers, no test length and no further markets, according to the report's own reading.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Trade press, 16 Nov 2026 | Direct runs on Android and iOS and works with or without an Instagram account. A new user signs up with an email address or phone number. | Türkiye and Thailand test only | No platform page found says this; the report is the only source here. |
| Trade press quoting Meta, 16 Nov 2026 | An existing Instagram user who logs in to Direct with the same username and password has existing chats synced across both apps. | Türkiye and Thailand test only | Quoted from Meta by the report; not confirmed on a platform page here. |
| Trade press quoting Meta, 16 Nov 2026 | Users who join without an Instagram account can only be messaged or added to groups by their contacts. Contacts are added by entering the exact username or scanning a QR code in person. | Türkiye and Thailand test only | Implication for businesses: a business is unlikely to reach such users unless they add it as a contact. [I] |
| Trade press quoting Meta, 16 Nov 2026 | Minimum age is 13. Suspected under-13 accounts that do not verify age are deleted. Teens who sign in through Instagram get the same messaging protections as in Teen Accounts. Parents can see who their teen messages, adjust safety settings and set daily time limits. Users can report, block, restrict or remove contacts at any time. | Türkiye and Thailand test only | Age and safety items quoted from Meta; see module 22. |
| Trade press, 16 Nov 2026 | Meta has not announced Direct user numbers, a test length or any further markets. | Opinion of the report | Not a Meta statement; it records a gap. |

Sources: F268–F279

#### Accounts, identity and age protection
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Trade press, 5 Nov 2026 | Meta moved users to a Meta Account, a single login covering linked Instagram, Facebook and Threads profiles, with no option to decline. | Region not stated | Reported change; no platform page found. |
| Trade press, 9 Nov 2026 | Instagram extended AI age detection worldwide, moving suspected 13 to 17 year olds into Teen Accounts regardless of stated birthday. | Worldwide | Reported change. Audience size for teen-excluded targeting is not stated. |
| Trade press, 8 May 2026 | Instagram stopped supporting its opt-in end-to-end encrypted chats after 8 May 2026, as stated in a March 2026 Help Centre update. | Regions where the opt-in was available | Quotes a Meta help-page update through the report. |
| Trade press, 29 Jun 2026 | WhatsApp opened username reservations on 29 June 2026, so new contacts no longer need a phone number and there is no searchable directory. A first-time recipient does not see the sender's phone number if the sender has set a username. | Global; the full username feature rolls out by country later | Reported change; relevant to how a business is identified in a first chat (module 08). |

Sources: F280–F283, F302

#### WhatsApp events, guest calls and business messaging
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Trade press quoting Meta, 5 Nov 2026 | Recipients of an event invite link can see details and RSVP without installing WhatsApp. Guests without a WhatsApp account see the event address only after they RSVP. | Global, no countries named | Quoted from Meta by the report. |
| Trade press quoting Meta, 5 Nov 2026 | Events Home is opened from Settings, then Events, and lists past and upcoming events. It includes custom reminders and an option to add a plus one. | Global | Quoted from Meta by the report. |
| Trade press, 5 Nov 2026 | The announcement does not say whether WhatsApp Business accounts can use Events Home, send links to non-users or export guest lists, and it gives no limit on guests per event. | Scope unknown | Gap in the announcement; see "What is not known". |
| Trade press quoting Meta, 5 Nov 2026 | Meta says personal messages and calls remain private and end-to-end encrypted. | Personal messages and calls only | Quoted from Meta by the report. |
| Trade press quoting Meta, 14 Oct 2026 | Guests without a WhatsApp account can join calls of up to 32 people by opening a link in a computer browser. Only WhatsApp account holders can create the link. A guest waits in a waiting room until the host admits them and can be removed at any time. | Global; computer browser only | Quoted from Meta by the report. |
| Trade press, 3 Jun 2026 | Meta Business Agent brought AI customer service to WhatsApp, Messenger and Instagram. | Global | Reported change; see module 08 for the business-messaging context. |
| Trade press, effective 13 Oct 2027 | WhatsApp marketing messages will move off the Cloud API (the interface businesses use to send WhatsApp messages from software) to a separate Marketing Messages API. | Global; a future effective date | Reported change; as of December 2026 this has not yet taken effect. |

Sources: F294–F301, F303, F304, F321, F322

#### Muse for people and small businesses
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Trade press, 8 Sep 2026 | Muse launched as a US-only rollout across iOS, Android, muse.ai and a WhatsApp chat surface. | US only | Reported launch. |
| Trade press, 29 Sep 2026 | Muse for Small Business also connects to Facebook Pages, Instagram professional account analytics and Meta ad accounts. | Muse for Small Business; region not given | Reported change; links Muse to advertiser data, so see module 22 for data use. |
| Trade press quoting Meta, 17 Nov 2026 | Muse connectors for Australian users include Instagram, alongside Gmail, Google Calendar and OpenTable. A connector links a user's account to Muse. | Australia | Quoted from Meta by the report. |
| Trade press quoting Meta's companion post, 24 Nov 2026 | Muse interactions containing private messages such as emails or Instagram Direct Messages are excluded from AI training; names, emails and phone numbers are removed from other training data. Facebook, Instagram and Threads accounts connect automatically when they share an Accounts Centre, and Muse sees only what the user can see on those apps. | United Kingdom | Quoted from Meta by the report; this is a statement about training data, not a confirmed audit. |
| Trade press quoting Meta, 6 Nov 2026 | Spaces in the Muse app are private for now, and Meta has not dated any sharing option. | Muse app; no date | Quoted from Meta by the report. |
| Trade press quoting Meta, 6 Nov 2026 | Meta reports a 2.4x reduction in forgetting critical information and a 67% improvement on everyday tasks with unexpected issues. | Self-reported; no baseline stated | Without a baseline the figures cannot be checked. [I] |
| Trade press, 10 Jul 2026 | Meta withdrew the Muse Image feature, which generated images from tagged Instagram accounts, three days after its launch. | Region not stated; Instagram | Reported change. |
| Trade press, 8 Oct 2026 | The UK Information Commissioner's Office (ICO, the UK privacy regulator) opened a call for evidence on agentic AI (AI that takes actions for a user) and set 20 November 2026 as the response deadline for firms. | United Kingdom; applies to firms generally, not only Meta | Regulator action reported; not a decision about Muse. |

Sources: F266, F287–F292, F314, F315, F320

#### Safety and scam-ad context reported alongside these changes
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Trade press, 3 Dec 2026 | Facebook and Instagram are each designated a very large online platform under the DSA (at least 45 million monthly EU users). The Commission's first example of a scam-ad measure is knowing who is behind ads, such as advertiser verification. | EU; illustrative example, not binding | Regulator decision as reported; detail belongs to the regulation sub-section and module 22. |
| Trade press quoting Meta, 11 Mar 2026 | Meta set a target for advertiser verification to cover 90% of its ad revenue by the end of 2026. | Global; Meta's own target | A target, not a measured result. |
| Trade press citing the FTC, 27 Apr 2026 | The US Federal Trade Commission found social media scams cost Americans $2.1 billion in 2025, with $794 million traced to Facebook and $234 million to Instagram. | US; 2025 losses | Third-party figures, not Meta's. |

Sources: F284–F286, F309

#### Reservation buying
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Trade press, 15 Oct 2026 | Ads Super Burst, a reservation product booking 3 to 24 hour windows on Facebook and Instagram, moved toward general availability on 15 October 2026. | Reservation buying; region not stated | Reported change. |
| Trade press, 16 Nov 2026 | Reservation buying is limited to Awareness and Engagement objectives and has a minimum reach of 200,000. | Existing rule, not new | Reported; no platform page found in the sources says it. |

Sources: F293, F319

## 4. Field hypotheses (untested)

None recorded.

## 5. What is not known

- Five-post ads: no Meta announcement, rollout date, markets or eligibility; whether five posts count as one ad toward a Page's ad limit; how reporting works per post.
- Detected offers: Meta's announcement, start date and default status; whether a running ad with promotions off can pick up a detected offer; which advertisers see Offer merchandising.
- Page ad limit: whether the 22 September message reflects an actual change.
- ThruPlay at 6 seconds: whether the reporting columns for ThruPlay and cost per ThruPlay follow the selected duration; whether older results are restated; the earlier delivery rule for videos of 6 to 14 seconds.
- Pixel setting from 12 November: what exactly it changes and where the opt-out sits.
- 28-day value window: iOS date; test dates, sample size and method behind the 4.7% result; Playrix test length and spend.
- Muse: transaction fee level, start date and merchant terms; any ad placement inside Muse; what Meta sees of conversations that run through partner gateways; which UK partners use account linking and which use website navigation; refresh frequency of spaces.
- Muse dates that do not line up: one report says Canadian voice rolls out from 18 November, another says Canadian spaces arrived on 18 November "a day after" voice launched, which implies 17 November. No report found settles which is right.
- Website-crawling terms: no date for relaunch beyond "early 2027"; length of the review period before new terms take effect.
- Meta Accounts: which locations; what changes for advertisers.
- Scam ads: the Commission's preliminary findings are not final; no fine amount or date; only two of the six example measures are named in the reports found (advertiser verification, bulk reporting).
- Illegal-content commitments: when the four-month period starts; whether redesigned flows reach users outside the EU.
- Italian decision: notification date (so the 30, 60 and 90 day deadlines cannot be fixed); whether any ruling follows on the separate cloud gallery feature; whether an appeal will be filed.
- Court of Justice case C-643/25: judgment date; the opinion is not binding.
- No platform page found says whether Direct will expand beyond Türkiye and Thailand, how many users it has, or how long the test lasts.
- Not stated: whether WhatsApp Business accounts can use Events Home, send event links to people without WhatsApp, or export guest lists; and any limit on guests per event.
- Not stated: the date for the full WhatsApp username feature in each country (it is described as rolling out by country).
- Not stated: whether and when Muse Spaces can be shared, and the baselines behind Meta's self-reported Muse figures (2.4x, 67%).
- Not stated: how the Meta Account change (no option to decline) affects business assets, Pages or ad-account permissions; and where it applies.
- Not stated: whether the Marketing Messages API change on 13 October 2027 alters pricing, templates or approval for businesses.
- Every item in this sub-section is a trade-press report; none was confirmed against a Meta help or newsroom page in the sources used, so treat all as reported as of December 2026.

## 6. Check yourself

1. Every change in this module reached us mainly through trade press or practitioners. What should you do before acting on one?
   **Answer:** Treat it as a reported change as of December 2026, not a confirmed rule, and check your own Ads Manager. A report that one account saw something does not show that yours does.

2. A campaign on the 6-second ThruPlay setting shows a lower cost per ThruPlay than an older 15-second campaign. Can you conclude the new ad is better?
   **Answer:** No. The 6-second event is easier to reach, so the cost falls without the ad improving. The two costs measure different things; keep the duration the same within a test.

3. Why does Meta advise judging the 28-day and 7-day value windows on 28-day ROAS?
   **Answer:** A 7-day ROAS hides purchases made in weeks 2 to 4 and so favours the 7-day setting by design. The test also needs at least 4 weeks, one measurement source, and the setting is live on Android only, with iOS still in testing.

4. Meta says 28-day optimisation gave over 4.7% higher 28-day ROAS and Playrix reports 37.6% lower cost per purchase. How much weight do these carry?
   **Answer:** They are claims from Meta and one advertiser, with no published dates, sample sizes or methods, and Meta itself says results are not guaranteed. They are context, not proof.

5. A Pixel setting was reported to count more conversions from 12 November 2026 unless advertisers opt out. How should that affect how you read your results?
   **Answer:** Expect a step up in counted conversions that is not a performance change. Note the date and avoid mixing periods across it, or run old and new settings side by side.

6. In an ad built from up to five existing posts, what can an advertiser not control?
   **Answer:** Which of the posts a given person sees, because Meta picks per person. Reporting per post and whether the ad counts once toward a Page's ad limit are not stated.

7. What does the Detected offers setting do, and why does it matter?
   **Answer:** It lets Meta display offers it detects from your website and ads, reportedly even with promotions turned off. An offer is a commercial claim in your name, so the ad can say something you did not write; the practitioner advises disabling it for full control.

8. Meta's revised business terms, including the website-crawling clause, are described as paused. What does that mean for today?
   **Answer:** Meta paused the revised terms on 5 November 2026 and the existing terms stay in effect, with engagement expected in early 2027 and notice before any new terms start. Courts in Oslo and Sao Paulo issued interim orders. To restrict Meta's crawlers now, use robots.txt and allow up to 24 hours.

9. The European Commission's scam-ad findings of 3 December 2026 are described as preliminary. What is and is not settled?
   **Answer:** Not settled: a fine of up to 6% of worldwide annual turnover follows only if the findings are confirmed, and no amount or date exists. The six example measures, such as advertiser verification, are illustrative and not binding.

10. Compare the Italian Garante decision with the Advocate General's opinion in case C-643/25. Which is binding?
    **Answer:** The Garante's 805 million euro fine is a decision, though appealable. The Advocate General's opinion is not binding and has no judgment date; it concerns whether data-funded services can be called free.

11. Is the Muse transaction fee known?
    **Answer:** No. Meta said on 21 October 2026 it expects a fee on transactions Muse helps complete, but no rate, start date or merchant terms are published; any rate shown in an example is invented.

## 7. Connects to

- [00 — Foundations update](00-foundations-update.md): the base rules that the dated changes here adjust.
- [06 — Creative update](06-creative-update.md): multi-post ads, AI-created media labels and Offer merchandising feed into creative choices.
- [07 — Catalog and commerce update](07-catalog-commerce-update.md): product browsing, offers and Muse shopping affect shop-based advertisers.
- [08 — Leads and messaging update](08-leads-messaging-update.md): WhatsApp, Direct and Muse changes affect where conversations and leads come from.
- [09 — App update](09-app-update.md): the 28-day value optimisation window and how to test it.
- [10 — Measurement update](10-measurement-update.md): ThruPlay at 6 seconds, engage-through attribution and the Pixel setting change how to compare results.
- [13 — Policy and privacy update](13-policy-privacy-update.md): business terms, EU decisions, the Italian fine and data use.
- [20 — Awareness and reach](20-awareness-reach.md): 6-second ThruPlay and reservation buying apply to Awareness campaigns.
- [21 — Traffic and engagement](21-traffic-engagement.md): the Engagement objective carries the new video goal and Threads placement.
- [22 — Placements and brand safety](22-placements-brand-safety.md): scam ads, advertiser verification and placement control.
- [24 — Reporting and brand measurement](24-reporting-brand-measurement.md): reporting gaps and comparing periods across setting changes.
- [25 — Admin and billing](25-admin-billing.md): Meta Account, Page ad limits and account-level changes.
- [26 — AI tools and automation](26-ai-tools-automation.md): AI creative, auto-enrolment, Muse agents and who is responsible for AI edits.
