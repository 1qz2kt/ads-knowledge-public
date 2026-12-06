# 00 — Foundations: what Meta advertising is, how an account is organised, and how to read the numbers

Verified on: 2026-11-30 · Tags: see [README](README.md#evidence-tags)

**Where this sits:** This is the first module. It assumes nothing. It explains what advertising on Meta is, who owns what inside an advertising account, how a campaign is built from three levels, what each screen and number in Ads Manager means, and the small amount of arithmetic needed to tell whether a number is good or bad for a business. Every later module uses the words defined here.
**Read first:** nothing. Start here.
**After this you can:**
- Explain what a campaign, an ad set and an ad each decide, and name the six objectives and the three this knowledge base covers.
- Say who owns what (business portfolio, ad account, Page, Instagram account, Pixel, dataset, catalog) and which role can do what.
- Find your way around Ads Manager: level tabs, columns, breakdowns, date ranges, charts, tools.
- Calculate cost per 1,000 impressions (CPM), click-through rate (CTR), cost per click (CPC), cost per result, return on ad spend (ROAS) and frequency from raw counts, say which version of each metric you are looking at, and check the result against a worked example.
- Turn a product's price and margin into a break-even ROAS and a target cost per acquisition, so that Meta's numbers can be judged against the business's own.

## 1. The idea in plain words

Imagine you sell ceramic mugs from a small online shop. Hundreds of millions of people spend time every day on Facebook and Instagram, and a few of them would love one of your mugs without knowing you exist. Meta, the company behind both apps, lets you pay to put a short advertisement in front of the people it thinks are most likely to want what you sell. You do not buy a fixed slot the way you would buy a billboard. You tell Meta what you want to happen (for example, "get people to buy a mug"), who may see the ad, where it may appear and how much you are willing to spend each day. Meta then decides, moment by moment, whether to show your ad to a particular person who is scrolling past.

Everything is set up and watched in one tool called Ads Manager. Inside it, your work is organised in three layers. At the top you pick the goal. In the middle you pick who sees the ads, where, and for how much. At the bottom you build the ad itself: the picture or video, the words, the button. Behind the scenes, you also connect your shop to Meta, so that when someone clicks the ad and later buys a mug, Meta hears about it. Without that link Meta can count how many people saw or clicked your ad, but it cannot know which ones bought.

Ads Manager then fills a table with numbers: how many times the ad was shown, how many people saw it, how many clicked, how many bought, how much you paid. Each number has a precise definition, and several look alike but count different things. A beginner who reads "clicks" and assumes it means visits to the shop will be wrong in a way that costs money.

The last piece is the one Meta cannot give you: whether a result is good depends on what you earn from a mug, not on what Meta reports. A purchase that costs you more in advertising than the profit you make from it is a loss, however well the campaign appears to be performing. This module teaches the structure, the vocabulary and that arithmetic, in that order.

### Key terms used in this module

Each term is given in plain words first, then precisely. Where a term has more than one common wording in Meta's own pages, the difference is noted in section 2.

**Advertising basics.** An [**advertiser**](14-glossary.md#advertiser) is, in plain words, the business or person who pays to show ads. Precisely, it is the party that holds the ad account, accepts Meta's advertising rules and is responsible for the ads `[M]` (Meta states that advertisers must understand and comply with its Advertising Standards (Meta's published rules on what an ad may contain), Terms of Service and local law). An [**ad**](14-glossary.md#ad) is, in plain words, one piece of advertising that a person sees: the picture or video, the text and the button. Precisely, it is the lowest of the three levels of an Ads Manager campaign (the three levels are defined below), where the format, the creative and the identity (which Facebook Page and Instagram account represent the business) are chosen `[M]`. A [**placement**](14-glossary.md#placement) is, in plain words, a place inside Meta's apps where an ad can appear, for example the Facebook feed or Instagram Stories. Precisely, placements are an ad set setting, "where ads appear" `[M]`. An [**audience**](14-glossary.md#audience) is, in plain words, the group of people an ad set is allowed to reach; precisely, it is defined at ad set level by demographics, interests, behaviours or custom audiences (lists and groups the advertiser builds from its own data) `[M]`; later modules cover it in depth.

An [**impression**](14-glossary.md#impression) is, in plain words, one showing of an ad on a screen. Precisely, it is counted each time an instance of the ad first appears on a screen, with invalid (non-human) traffic excluded `[M]`.

**The assets.** A [**business portfolio**](14-glossary.md#business-portfolio) is, in plain words, the folder that holds everything the business owns on Meta. Precisely, it is the container that brings an organisation's Facebook Pages, Instagram profiles, ad accounts, apps and Meta pixels together, managed with Meta Business Suite `[M]`. An [**ad account**](14-glossary.md#ad-account) is, in plain words, the account that owns the campaigns and receives the bills. Precisely, it is the object that holds campaigns, billing and the people who have a role on it `[M]`. A [**Page**](14-glossary.md#page) (Facebook Page) is, in plain words, the business's public profile on Facebook; an [**Instagram account**](14-glossary.md#instagram-account) is its profile on Instagram. Precisely, the Page and the Instagram account are the identity an ad is shown as, and an ad account needs permission to use them `[M]`. A [**role**](14-glossary.md#role) is, in plain words, what a person is allowed to do. Precisely, on an ad account the three roles are Admin, Advertiser and Analyst `[M]`.

[**Ads Manager**](14-glossary.md#ads-manager) is, in plain words, the web tool where campaigns are created, edited and read. Precisely, it is Meta's campaign tool; it presents campaigns, ad sets and ads as three levels of one table `[M]` `(UI)`. [**Events Manager**](14-glossary.md#events-manager) is, in plain words, the tool where the business connects and checks the data it sends Meta about what happens on its site or app `[M]`.

A [**conversion**](14-glossary.md#conversion) is, in plain words, a valuable thing a person does after seeing or clicking an ad, such as buying, signing up or installing an app. Precisely, a conversion is an action that a data source records and sends to Meta; a standard event is one of the action types Meta names (for example Purchase, Lead, Add to cart) `[M]`. A [**data source**](14-glossary.md#data-source) is, in plain words, anything that reports such actions to Meta. Precisely, it is an object that tracks actions people take on a website, mobile app or in a shop `[M]`. The [**Meta pixel**](14-glossary.md#pixel) (Pixel) is, in plain words, a small piece of code on the website that tells Meta what visitors do. Precisely, it is one of the tools that connect website event data to Meta, alongside the [**Conversions API**](14-glossary.md#conversions-api) (a way for the business's own server to send the same events directly to Meta) `[M]`. A [**dataset**](14-glossary.md#dataset) is, in plain words, the container that receives those events. Precisely, datasets and pixels connect and manage event data from a website, an app and a physical shop `[M]`; module [02-signals](02-signals.md) gives the full definition and how events are matched. A [**catalog**](14-glossary.md#catalog) is, in plain words, the product list a business uploads so that ads can show its products. Precisely, it is one of the data sources in a portfolio, holding the items (each with an ID, title, price, link and image) that product ads draw on `[M]`; see [07-catalog-commerce](07-catalog-commerce.md).

**The structure.** A [**campaign**](14-glossary.md#campaign) is, in plain words, the top box: one goal and its overall settings. Precisely, it is the top level of the three-level hierarchy, where the objective and the buying type are set `[M]`. An [**ad set**](14-glossary.md#ad-set) is, in plain words, the middle box that decides who sees the ads, where, when and for how much. Precisely, it is the middle level, where audience, placements, budget and schedule are set `[M]`. The [**objective**](14-glossary.md#objective) is, in plain words, the overall result you want from a campaign. Precisely, it is the campaign-level setting, chosen from six: Awareness, Traffic, Engagement, Leads, App promotion and Sales `[M]`. The [**conversion location**](14-glossary.md#conversion-location) is, in plain words, where the person is meant to take the action, for example a website or a messaging app; the [**performance goal**](14-glossary.md#performance-goal) is, in plain words, the specific outcome that delivery is steered toward. Precisely, the performance goal is the outcome the delivery system bids on in the auction, and it is set per ad set `[M]`.

A [**funnel**](14-glossary.md#funnel) is, in plain words, the usual path from a stranger noticing a business to a customer buying, drawn as a funnel because each step has fewer people than the one before. Precisely, it is a way of thinking, not a Meta setting `[I]`. [**Lower funnel**](14-glossary.md#lower-funnel) means, in this knowledge base, campaigns optimised for a conversion: Sales, Leads and App promotion. This is our definition `[I]`: Meta names six objectives and does not label any of them as lower funnel, apart from stating that Awareness is not `[M]`.

**The counting words.** [**Reach**](14-glossary.md#reach) is, in plain words, how many people saw the ads. Precisely, it is the number of Accounts Centre accounts (the Meta account identities that Meta counts as "people") that saw the ads at least once; it is estimated and based on sampled data `[M]`. [**Frequency**](14-glossary.md#frequency) is how many times each person saw the ads on average; precisely, impressions ÷ reach `[M]`. [**CPM**](14-glossary.md#cpm) is the cost of showing the ad 1,000 times; precisely, amount spent ÷ impressions × 1,000 `[M]`. A [**click**](14-glossary.md#click) (the metric "Clicks (all)") is, in plain words, any tap on the ad; precisely, the number of clicks, taps or swipes on an ad, including clicks on links, reactions, comments, shares and clicks to expand media `[M]`. A [**link click**](14-glossary.md#link-click) is, in plain words, a tap that sends the person to where the ad points; precisely, a click on a link within the ad that led to a destination or experience, on or off Meta's apps `[M]`. An [**outbound click**](14-glossary.md#outbound-click) is a click that takes the person out of Meta's apps `[M]`. A [**landing page view**](14-glossary.md#landing-page-view) is a click after which the destination page or app actually loaded `[M]`. [**CTR**](14-glossary.md#ctr) (click-through rate) is, in plain words, the share of showings that produced a click; precisely, clicks ÷ impressions, in a "(all)" version and a link-click version `[M]`. [**CPC**](14-glossary.md#cpc) (cost per click) is, in plain words, what each click cost; precisely, amount spent ÷ clicks, in the same two versions `[M]`.

A [**result**](14-glossary.md#result) is, in plain words, one count of what the ad set was set up to achieve. Precisely, it is the number of times an ad achieved the outcome selected by the objective and settings, counted under the ad set's attribution setting `[M]`. [**Cost per result**](14-glossary.md#cost-per-result) is amount spent ÷ results `[M]`; [**result rate**](14-glossary.md#result-rate) is results ÷ impressions `[M]`. A [**purchase**](14-glossary.md#purchase) is, in plain words, a sale credited to the ads; the [**purchase conversion value**](14-glossary.md#purchase-conversion-value) is the money value of those sales `[M]`. [**ROAS**](14-glossary.md#roas) (return on ad spend) is, in plain words, how many dollars of sales came back for each dollar spent; precisely, conversion value ÷ amount spent `[M]`. A [**video play**](14-glossary.md#video-play) is a counted start of a video, and a [**ThruPlay**](14-glossary.md#thruplay) is a video played to completion or for at least 15 seconds `[M]`. [**Attribution**](14-glossary.md#attribution) is, in plain words, the rule that decides which sales are credited to an ad; its settings and their 2026 changes are the subject of [10-measurement](10-measurement.md), and here it is only the rule that sits behind the word "results" `[M]`.

**Money.** A [**budget**](14-glossary.md#budget) is, in plain words, how much you are willing to spend. Precisely, it is the amount you allocate to display ads, a cost-control tool set at campaign or ad set level `[M]`; a [**daily budget**](14-glossary.md#daily-budget) is an approximate average per day over a week, and a [**lifetime budget**](14-glossary.md#lifetime-budget) is a total for the whole run `[M]`. [**Amount spent**](14-glossary.md#amount-spent) is the approximate total spent so far `[M]`. A [**spending limit**](14-glossary.md#spending-limit) is a ceiling on total spend for a campaign or an account `[M]`. The [**payment threshold**](14-glossary.md#payment-threshold) is the amount Meta lets accrue before it charges you `[M]`. For judging the numbers, four terms of ours: [**average order value**](14-glossary.md#average-order-value) (AOV, the average amount a customer pays per order), [**gross margin**](14-glossary.md#gross-margin) (the share of the price left after the direct cost of the product), [**break-even ROAS**](14-glossary.md#break-even-roas) (the ROAS at which ad spend exactly equals the gross profit it brought) and [**target cost per acquisition**](14-glossary.md#target-cost-per-acquisition) (the most you can pay per customer and still make the profit you want) `[I]`.

**Review.** [**Ad review**](14-glossary.md#ad-review) is, in plain words, Meta checking an ad against its rules before and while it runs; precisely, a mostly automated check against the Advertising Standards, with manual review in some cases `[M]`. A [**delivery status**](14-glossary.md#delivery-status) is, in plain words, the label in Ads Manager that says whether an item is running, waiting or blocked `[M]`.

**Other terms used in this module.** An [**auction**](14-glossary.md#auction) is, in plain words, the contest Meta runs for each chance to show an ad; precisely, Meta runs an auction among eligible ads and shows the one with the highest total value `[M]`. [**Advantage+**](14-glossary.md#advantage) is, in plain words, Meta's family of automated settings; precisely, a Sales, Leads or App promotion campaign is labelled Advantage+ when Advantage+ campaign budget, Advantage+ audience and Advantage+ placements are all on `[M]`. The [**learning phase**](14-glossary.md#learning-phase) is, in plain words, the start-up period in which an ad set is still finding its audience; precisely, an ad set usually leaves it after about 50 results in the 7 days after its last significant edit `[M]`. A [**bid strategy**](14-glossary.md#bid-strategy) is, in plain words, how the advertiser tells Meta to bid; precisely, one of the set of rules such as highest volume, cost per result goal, ROAS goal or bid cap `[M]`. A [**buying type**](14-glossary.md#buying-type) is, in plain words, how Meta charges and delivers for a campaign; precisely, the auction buying type is the usual one, and reservation is the reach-and-frequency type `[M]`. [**Business Tools**](14-glossary.md#business-tools) are, in plain words, Meta's measurement products for websites and apps; precisely, the Pixel, the SDK and the Conversions API `[M]`. The [**Advertising Standards**](14-glossary.md#advertising-standards) are, in plain words, Meta's published rules on what an ad may contain; precisely, the policy that ad review checks against `[M]`. [**Accounts Centre accounts**](14-glossary.md#accounts-centre) are, in plain words, the Meta account identities that Meta counts as people; precisely, the unit used for reach and frequency `[M]`.

## 2. Mechanics

### 2.1 What advertising on Meta is, and where ads appear

**What it is.** Advertising on Meta means paying to have ads shown inside Meta's apps. Meta's own billing page names four places where ad costs accrue: Facebook, Messenger, Instagram and the Audience Network `[M]`. Threads, Meta's text-based app, has also become an ad surface: video ads on Threads were announced on 15 August 2025, and app ads became available for Threads on 17 February 2026 `[M]`. The sources read for this knowledge base name the Audience Network as a place where costs accrue but do not define it (section 5). The advertiser does not choose each showing. It chooses a goal, an audience, places, a budget and an ad, and Meta's delivery system decides which individual people see the ad and when; the contest that makes this choice is the subject of [01-system-model](01-system-model.md).

**Why the system works this way.** There are far more people and moments to advertise into than any advertiser could manage by hand, so Meta asks the advertiser for goals and limits and lets software choose the moments `[I]`. That is why almost every number you set in Ads Manager is a goal or a limit rather than a command, and why the same setting can lead to different delivery on different days.

**Placements.** A placement is a place where an ad can appear. The ad set holds the placement choice, and all ads in an ad set share it `[M]`. Meta recommends Advantage+ placements, with which the delivery system divides the ad set's budget across all default placements according to performance `[M]`. Advantage+ placements is the name for letting Meta choose; the alternative is listing placements by hand. For Sales, Leads and App promotion ad sets, the manual placement option has been removed in a rollout whose date Meta's page does not give; Awareness, Traffic and Engagement keep it `[M]`. Advertisers can still exclude devices, platforms and individual placements; any exclusion turns the Advantage+ label off, and a setting, "Allow limited spending to excluded placements", can let up to 5% of budget reach excluded placements when Meta expects better results `[M]`; Meta does not say whether it is on by default, and it was off in the one account observed `(UI, 1 December 2026)` (see [03-campaign-structure](03-campaign-structure.md) for what this changes in practice).

The set of placements changes often. The dated changes below are all Meta's own, and none should be assumed to be the full list. Several rows name a version of the Marketing API. An API (application programming interface) is a way for one piece of software to give instructions to another; the Marketing API is the one developers and ad tools use to create and manage Meta ads without opening Ads Manager. Meta releases it in numbered versions (v24.0, v25.0 and so on), and its published change list is the most precisely dated record of when a feature was added or removed, which is why the versions appear as dates throughout this knowledge base `[M]`.

| Date | Change | Source type |
|---|---|---|
| 15 August 2025 | Threads ads support video; Threads appears as a placement choice in placement asset customisation | `[M]` changelog |
| 8 October 2025 (API v24.0) | Facebook video feed placement deprecated; delivery stops and spend moves to other placements; Facebook Reels is the recommended replacement | `[M]` changelog |
| 9 October 2025 (applies from 11 November 2025) | The Messenger Inbox placement can no longer be selected when creating an ad | `[M]` changelog |
| 17 February 2026 | App ads are available for Threads ads | `[M]` changelog |
| March 2026 | The Facebook Feed placement includes the Facebook Friends tab | `[M]` Help Centre note |
| 29 July 2026 (API v26.0) | Instagram Explore Feed no longer available through the API; the Messenger Stories placement is removed, and campaigns that used it have it removed automatically; Advantage+ placements need no action | `[M]` changelog |
| 6 October 2026 (gradual rollout) | Video ads in Instagram search results for eligible accounts | `[M]` changelog |

**Where you see it.** In Ads Manager at ad set level, the placements section; in reporting, the Breakdown menu's Placement and Platform options (section 2.6) `[M]`. Placement values in reports are estimated `[M]`.

**What decision it drives.** Whether to leave placements to Meta (the default recommendation) or restrict them, and how to read results that are split by placement. A placement that looks cheap in a report is not automatically a good place to move money, because placements differ in who is reached and what they do `[I]`; the reasoning is developed in [01-system-model](01-system-model.md) (section on placement breakdowns).

**Common mistakes.** Treating a placement list from an old tutorial as current; assuming a removed placement (for example Facebook video feed or Messenger Stories) can still be selected; assuming Advantage+ placements means every possible surface, when it means the default placements `[M]`.

Sources: T00 official#F143, F180, F182, F220; changelog#F36, F50, F53, F58, F70, F73; rulings (General: manual placements).

### 2.2 The funnel, and what "lower funnel" means here

**What it is.** The funnel is a way of describing the path from not knowing a business to buying from it. A simple version has three stages: people become aware of the business, they consider it (visit, read, compare), and some of them act (buy, sign up, install) `[I]`. It is called a funnel because each stage has fewer people than the one before. The words "upper", "middle" and "lower" funnel are common in marketing but are not Meta's terms: Meta names six objectives and does not label any of them as lower funnel. The one statement it does make is that Awareness is not a lower-funnel objective `[M]`. Meta's own advice frames the same idea in time: first build awareness and acquire customers, and later encourage purchases or event sign-ups; and choose the most crucial action customers can take for the current goal `[M]`.

**Our definition.** In this knowledge base, **lower-funnel campaigns are campaigns optimised for a conversion: Sales, Leads and App promotion** `[I]`. A conversion is a recorded action by a person after seeing the ad: a purchase, a lead form filled in, an app installed or used. These objectives are the ones that need the business to send Meta information about what people do afterwards (section 2.3), which is why so much of the knowledge base is about that information.

**Why the distinction matters.** The three kinds of objective ask Meta to find different people. An awareness campaign is built to reach many people who are likely to remember the ad `[M]`. A conversion campaign is built to find people likely to take a specific action `[M]`. Because delivery steers toward whatever you ask for, asking for the wrong thing (for example, clicks when you want sales) produces more of the wrong thing at a lower price `[I]` (the mechanism is in [01-system-model](01-system-model.md)).

**What decision it drives.** Choosing the objective, and with it the metrics to judge by: reach and CPM for awareness, results and cost per result for conversions (section 2.7).

**Common mistakes.** Looking for Meta's definition of "lower funnel" and finding none; assuming Traffic or Engagement are conversion objectives because their results include clicks and reactions; mixing the funnel idea with Meta's setting names.

Sources: T00 official#F37, F47, F172; rulings (T0: "Lower funnel" is not Meta's term).

### 2.3 The assets and how they relate

**What it is.** Before any ad runs, a business needs several objects, each doing one job. The list below shows them in the order a beginner meets them.

| Asset | What it is for | Who can act on it | Key facts |
|---|---|---|---|
| Business portfolio | Holds all the business's assets and the people who manage them | A person with full control of the portfolio | Contains Facebook Pages, Instagram profiles, ad accounts, apps, Meta pixels; managed in Meta Business Suite; an asset can belong to only one portfolio `[M]` |
| Ad account | Owns the campaigns, billing and reports | People with a role on it (Admin, Advertiser, Analyst) | The owner automatically has Admin; only people with active Facebook accounts can be given roles `[M]` |
| Facebook Page | The business's public identity on Facebook; the "who" of a Facebook ad | A person with full control or partial access (Ads) to the Page | Advertising from a Page requires that access `[M]` |
| Instagram account | The business's identity on Instagram | A professional (Business or Creator) Instagram account | See below on whether a connected Page is required `[M]` |
| Meta pixel and dataset | Receive information about what visitors do on the site, app or in a shop | Whoever manages data sources | Data sources are added in Meta Business Suite settings, by someone with full control of the portfolio `[M]` |
| Catalog | The product list used by product ads | Whoever manages data sources | One of the data sources in a portfolio; see [07-catalog-commerce](07-catalog-commerce.md) `[M]` |

**Business portfolio.** A portfolio is created in Meta Business Suite (business.facebook.com, the drop-down under Home, "Create a business portfolio") `[M]`. Its name should match the public name of the business and cannot contain special characters `[M]`. A person can personally create up to two portfolios, with no limit on how many portfolios they may belong to `[M]`. After creation you can add a Page, an Instagram profile, an ad account, an app owned by your organisation and a Pixel `[M]`. Permissions granted at portfolio level override all other permissions `[M]`. If a partner such as an agency shares an asset with your organisation, you are limited to the permissions the partner assigned, which can prevent you from giving anyone full control of that asset `[M]`. New portfolios and ad accounts may not have every advertising feature at once: Meta grants some only after the advertiser meets requirements, which can be checked in Business Support Home `[M]`.

*Deleting a portfolio is permanent.* It erases its event source groups, asset library and projects, and removes your access to other businesses' assets (Pages, ad accounts, Pixels) shared with you; connected WhatsApp business profiles must be removed first; the business is "pending deletion" for 24 hours, after which it cannot be reopened `[M]`. Pages that were in a deleted portfolio revert to the personal profile of their owner (or of the person who shared access) `[M]`.

**Adding people.** To add people and assign assets you need full control of the portfolio: Settings in Meta Business Suite, People, Invite people; people receive basic access by default and Meta recommends assigning only the access they need `[M]`. Invitations to a Facebook account must use the email address of that account (managed Meta accounts can be searched for instead); invitees must accept, and features can take a few days to become available `[M]`. Assigning an Instagram account requires being logged in to that account `[M]`. Granting someone ad account permission does not let them log in as you or see what you have not shared `[M]`. If an ad account is not in a portfolio, an admin adds people in Ad account settings, Add people in Ad account roles, but only Facebook friends can be added there, and access is immediate `[M]`.

**Ad account roles.**

| Ability | Admin | Advertiser | Analyst |
|---|---|---|---|
| View ads, campaigns and reports | Yes | Yes | Yes |
| Create and edit ads | Yes | Yes | No |
| View payment methods | Yes | Yes | Not stated |
| Change the payment method | Yes | No | No |
| Add or remove other people's access | Yes | No | No |

`[M]` (a typical Advertiser is a marketing team member or an agency; Analyst is view-only). Sharing one personal account between several people, or one person managing a profile on behalf of several others, is against Meta's terms `[M]`.

**Pages and Instagram.** To advertise from a Facebook Page you need full control of it or partial access for ads `[M]`. For Instagram, the person also needs an Admin or Advertiser role on the ad account, assigned by an admin `[M]`. Meta's pages are not consistent on whether a connected Facebook Page is required for an Instagram account: one says a professional Instagram account must be connected to a Page; another says a professional account can run ads from the Instagram account and that connecting a Page is recommended `[M]`. The safe reading is that an Instagram professional account can run ads, that Meta recommends connecting a Facebook Page, and that some tools require it. Missing Page or Instagram permissions are a frequent cause of Ads Manager errors such as 1443121 (the Page does not appear in the drop-down) and 1487194 (an object is not visible or restricted to certain account types) `[M]`.

**Pixel, dataset, Conversions API (introduction only).** A data source is an object that tracks actions people take on a website, mobile app or in a shop; Meta lists catalogs, datasets and pixels, offline event sets, custom conversions, shared audiences and business creative folders among the data sources of a portfolio `[M]`. The Pixel is code on the website; the Conversions API is a server-to-server alternative; both send events to a dataset, and for website events the Pixel's ID is used as the dataset ID `[M]`. Why this exists, in two steps `[I]`: Meta's apps can see who was shown an ad and who clicked, but cannot see what happens on your website or in your shop unless you tell it; and what you tell it is what the delivery system is later trained to find more of. That second step is why event quality is a full module, [02-signals](02-signals.md). Some performance goals, such as optimising for conversion value, need a Pixel or app SDK to pass event data back to Meta `[M]`.

**Where you see it.** Business settings and Meta Business Suite for portfolios, people and data sources; Ads Manager's ad account settings for roles when no portfolio is used; Events Manager for datasets and Pixels (see 2.6 on the tools menu) `[M]`.

**What decision it drives.** Who gets which role (give the least that works); where assets live (an asset can sit in one portfolio only, so decide before agencies are involved); and whether the business has a way to tell Meta about conversions before it chooses a conversion objective.

**Common mistakes.** Creating the ad account personally and later wanting it in a portfolio, then finding that partner-shared assets limit what you can do; giving everyone Admin; sharing a login; deleting a portfolio without realising it removes access to partner assets and cannot be undone.

Sources: T00 official#F1–F2, F7–F14, F17–F20, F147–F151, F184, F189–F198; rulings (T2: dataset and Pixel ID); rulings (T0: Instagram identity).

### 2.4 The campaign → ad set → ad hierarchy

**What it is.** Ads Manager organises every advertising effort in three levels. A campaign holds one or more ad sets; an ad set holds one or more ads `[M]`. Each level is where a specific kind of decision is made, so knowing the level tells you where to look when something needs changing.

| Level | What is decided here | Examples | Applies to |
|---|---|---|---|
| Campaign | The overall goal and how Meta charges and delivers | Objective; buying type (how Meta charges and delivers; most advertisers use the auction buying type, in which ads compete in Meta's auction for each opportunity); optionally a campaign-level budget (Advantage+ campaign budget); A/B test setup | Every ad set and ad inside it |
| Ad set | Who sees the ads, where, when and for how much | Conversion location; performance goal; audience (demographics, interests, behaviours, custom audiences); placements; budget (daily or lifetime) and schedule (start date, end date, time of day); bidding approach | Every ad inside it: all ads in an ad set share the same audience, placement, budget and schedule |
| Ad | What the person sees and who it appears to come from | Format (single image or video, carousel, collection); creative (images, videos, text, headlines, links); identity (Facebook Page and Instagram account); destination and tracking | That one ad |

`[M]` (Meta's pages describe the conversion location as set per campaign; in the creation flow it appears in a "Conversion" section during campaign setup, before budget and audience).

**Why the system is built this way.** The three levels separate three questions that change at different speeds `[I]`. The objective rarely changes: it says what success is. The ad set's audience, placements and budget are the levers that decide where the money goes, and they are shared by every ad inside so that Meta can compare the ads against each other under the same conditions. The ad is the item people actually see and the one most often replaced. Meta's own testing example shows the logic: one campaign with the Traffic objective and two ad sets, one targeting ages 18–30 and one 31–50, each with different ads, to learn which combination performs best `[M]`.

**Objective, conversion location and performance goal are three separate choices.** The objective is the overall result you want. The conversion location is where people take action (website, messaging app and so on). The performance goal is the specific outcome the delivery system optimises for and bids on in the auction, set per ad set, and it may differ from the campaign objective: Meta's example is a Sales objective with a link-clicks performance goal `[M]`. The reader should think of the objective as the category and the performance goal as the actual instruction to the delivery system `[I]`. Some performance goals (for example, optimising for value) need a Pixel or SDK (software development kit) to pass web or app event data back to Meta `[M]`. Simplified "ad goals" offered in Facebook Ad Centre, Meta Business Suite or Instagram (for example "Get more messages") are packages that set the objective, conversion location and performance goal automatically; in Ads Manager you choose all three yourself `[M]`.

**Where the budget sits.** A budget can be set at campaign level (called Advantage+ campaign budget, also "Campaign budget") or at ad set level `[M]`. With a campaign budget, Meta distributes one budget in real time to the ad sets with the best opportunities; it suits campaigns with at least two ad sets, can be daily or lifetime, and may spend unequally across ad sets, so results should be read at campaign level `[M]`. Ad set budgets give more control over delivery within an ad set, and are useful when optimisation goals or bidding approaches differ, or when audience sizes differ a lot `[M]`. Which to choose, and everything about Advantage+ campaigns, is in [03-campaign-structure](03-campaign-structure.md) and [04-bidding-budget](04-bidding-budget.md).

**Status across the three levels.** Each level has its own on/off switch and status. A campaign can show as on (blue toggle) while an ad set or ad under it is off, in which case the Delivery column shows "Ads off" or "Ad set off"; a grey toggle means off `[M]`. Meta recommends checking all three levels when delivery has problems `[M]`.

**Where you see it.** The tabs Campaigns, Ad sets and Ads above the table in Ads Manager (section 2.6); creation follows the same order. Meta's creation path for an app ad, for example, runs: Create, choose the objective, then campaign details (A/B test, Advantage+ campaign budget if needed), then the conversion section, budget and schedule, audience, placements, then ad setup (creative, destination, language, tracking), then Publish; the campaign is then submitted for review `[M]`.

**What decision it drives.** Which level to edit: change the audience, placements or budget at the ad set, the creative at the ad, the goal at the campaign. Editing at the wrong level either has no effect or changes more than intended, because ad set settings apply to every ad in the set `[I]`.

**Common mistakes.** Putting two very different audiences into one ad set and being unable to tell which one the results came from `[I]`; judging an ad set by spend when a campaign budget is moving money between sets `[M]`; changing a setting without checking whether it restarts the learning phase (the period after an ad set starts or is significantly edited, when delivery is less stable; see [01-system-model](01-system-model.md)); assuming a campaign that looks "on" is delivering when an ad set below it is off.

**What is not stated.** Which of these settings can be changed after creation (the objective, the buying type, the budget type, the conversion location) is not answered by any page read for this knowledge base; section 5 lists it.

Sources: T00 official#F21–F29, F39–F40, F54, F180, F183–F184, F200–F201, F205; rulings (T0).

### 2.5 The six objectives

**What they are.** Ads Manager lists six simplified campaign objectives: Awareness, Traffic, Engagement, Leads, App promotion and Sales `[M]`. This is the "outcome-driven" (ODAX) set. From version 21.0 of Meta's Marketing API (the interface developers use to manage ads), which took effect on 2 October 2024, new campaigns, ad sets and ads cannot use the older, non-ODAX objectives; existing campaigns on older objectives kept running at that date `[M]`. Older tutorials mention objectives such as Conversions, Messages, Video views, Brand awareness, Reach, Lead generation, App installs, Catalogue sales and Store traffic; they have been folded into the six (table below) `[M]`.

| Objective | What it is built to find | Typical destinations or performance goals | Older objectives folded into it | Covered in this knowledge base? |
|---|---|---|---|---|
| Awareness | The largest number of people most likely to remember the ad (maximise reach, meaning accounts that see the ads at least once, or impressions) | Reach, impressions, ThruPlay, ad recall lift | Brand awareness, Reach, Video views (in part), Store traffic | No: Meta states it is not a lower-funnel objective `[M]` |
| Traffic | People most likely to click to a destination | Website, app, Messenger, WhatsApp, business phone, Facebook Page, Instagram shops | Traffic; Messages (Messenger or WhatsApp destination) | No: it optimises for clicks, not conversions `[I]` |
| Engagement | People most likely to engage online, start a message, or take actions on the ad or Page | Promote a Page or event, boost a post, share videos, messages on Messenger, Instagram or WhatsApp | Engagement, Video views (in part), Messages, Conversions (in part) | No `[I]` |
| Leads | People likely to leave contact details or start a conversation | Instant form (tap the ad, fill in a form), call to the business, a conversation in Instagram Direct, Messenger or WhatsApp, or a website sign-up | Lead generation; Messages and Conversions (in part) | Yes (lower funnel `[I]`) |
| App promotion | People on mobile devices likely to install the app or take a specific action in it (for example a purchase or trying a feature) | App installs, in-app events | App installs | Yes (lower funnel `[I]`) |
| Sales | People likely to purchase goods or services (for example on an e-commerce site); can also optimise for other actions, such as adding an item to the basket | Website, app, Messenger or WhatsApp; for catalog sales the catalog is chosen during setup | Conversions, Catalog sales | Yes (lower funnel `[I]`) |

`[M]` for the descriptions and the mappings. The "Covered?" column is our choice and not Meta's `[I]`.

Details a beginner should know about the mapping:

- The old **Conversions** objective was split across Engagement (website or app), Leads (website or app) and Sales (website, app, Messenger or WhatsApp); the old **Messages** went to Traffic, Engagement, Leads (Messenger) or Sales depending on the conversion location `[M]`.
- The old **Video views** went to Awareness with a ThruPlay or two-second video goal, or to Engagement with the conversion location "On your ad"; the old **Brand awareness** went to Awareness with the ad recall lift goal; the old **Reach** went to Awareness with reach or impressions; the old **Store traffic** went to Awareness with the Store locations feature turned on `[M]`. Meta's own page lists the old Video views objective under two new objectives, which is why the same old name can lead to different places `[M]`.
- Leads is the only objective on Facebook that allows instant forms, which can request names, emails and other information, and whose leads can be downloaded or sent to a customer-management system `[M]`. Messenger lead ads cannot be created through the API (from API v24.0, 8 October 2025) but can still be created in Ads Manager `[M]`.
- For Awareness reservation campaigns, optimising for impressions is no longer available; optimise for reach instead. This is a buying type (reach and frequency buying was renamed "reservation" in October 2023); metric definitions did not change `[M]`.
- Meta recommends Advantage+ catalog ads for Sales catalog campaigns, with the catalog chosen during setup `[M]`. The current objective name in the Marketing API is Sales (`OUTCOME_SALES`); `PRODUCT_CATALOG_SALES` is the legacy name `[M]`.
- App ads without the App promotion objective exist: a Traffic app ad is optimised to reach people who already installed the app and are likely to open it; an Engagement app ad aims at in-app actions such as purchases or reaching a level `[M]`.

**Why the system works this way.** Each objective tells the delivery system which behaviour to predict and find (the mechanism is in [01-system-model](01-system-model.md): the system estimates how likely each person is to take the action you ask for). Asking for a click finds people who click; asking for a purchase finds people who purchase `[I]`.

**Which objectives are lower-funnel.** Meta does not say. The Help Centre labels only Awareness as not lower funnel, and the performance goals per objective are listed on its "About performance goals" page (see [03-campaign-structure](03-campaign-structure.md)) `[M]`. Our choice of Sales, Leads and App promotion rests on the definition in 2.2 `[I]`.

**What decision it drives.** The objective determines which performance goals are offered, what the "Results" column counts (section 2.7) and what the system is trained to find.

**Common mistakes.** Using Traffic when the business wants sales (it optimises for clicks and will find clickers); expecting an old objective name to match the new menu; assuming an older campaign still on a legacy objective will keep running indefinitely (Meta says only "for now").

Sources: T00 official#F30–F47, F172–F179, F185; changelog#F2, F8, F42, F58, F67; rulings (T7: objective name; T0: lower funnel).

### 2.6 A tour of Ads Manager

Everything in this section was observed in one account in Ads Manager on 30 November 2026 `(UI)`, plus Meta's Help Centre steps. Layout and the metrics offered vary by account, and Meta's own page says some features roll out gradually and may not show in every account `[M]`.

**The table and its tabs.** The Campaigns, Ad sets and Ads tabs sit above the table: each switches the level shown. Above them are saved-view tabs ("All ads", "Actions", "Had delivery", "Active ads", "See more") and a "Create a view" button. A filter bar accepts a plain-language search ("Describe what you're looking for"). The title bar carries an Opportunity score drop-down, a refresh button ("Updated N minutes ago") and "Review and publish" `[M]` `(UI)`.

**The toolbar,** left to right: Create, Duplicate, Edit, Analyse (with an AI icon), A/B test, More. On the right: the date-range picker, Columns, Breakdown, Grouping, Reports, Export and "View charts". Duplicate and Edit stay greyed out until a row is ticked. Hovering over a campaign row shows quick actions (Charts, Edit, Compare) `[M]` `(UI)`. Reports, Export and Grouping were visible but not opened, so this knowledge base does not describe them (section 5).

**Columns.**

- *What a column is.* Each column is one metric or setting shown for every row. The Columns drop-down lists "Customise columns", a "Recently used" list, "See more" (the full list of presets), "Compare attribution settings" and "Conditional formatting" `(UI)`.
- *Presets.* A preset is a saved set of columns. The default "Performance" preset in the observed account has 18 columns: On/Off, Campaign name, Delivery, Actions, Attribution setting, Results, Cost per result, Budget, Amount spent, Impressions, Reach, Ends, Bid strategy, plus Schedule, Last significant edit, Quality ranking, Engagement rate ranking, Conversion rate ranking and Ad set name where they apply at a level `(UI)`. Other presets include Delivery, Performance and clicks, Traffic, Engagement, Video engagement, App promotion, Messaging engagement, Messaging conversions, Sales, Setup, Offline conversions and Conversion process `(UI)`. The Sales preset holds Delivery, Actions, Amount spent, Budget, Impressions, CPM, Reach, Frequency, CTR (all), Link clicks, CPC (all), Purchase ROAS, Attribution setting, Results and Cost per result `(UI)`.
- *Customising.* In "Customise columns" there is a search box and five tabs: Key metrics, Supporting metrics, Ad settings, Advanced and Custom (empty at first, with a "Create custom metric" option for formulas built from existing metrics). A right-hand list shows the columns chosen, can be reordered by dragging, and the footer offers "Cancel" and "Save a copy" `(UI)`. Meta's Help Centre calls the save step "Save as a column preset"; the observed footer wording differs `[M]`. You need administrator, advertiser or analyst access to the ad account `[M]`.
- *Standard events grid.* Under Key metrics, Conversions, a "Standard events" grid lists one row per standard event (for example Purchases, Leads, Adds to cart, App installs, Landing page views and so on) with columns Total, Value, Cost, Profit and pLTV; Profit and pLTV are greyed out for most rows. Tooltips for these rows were not available, so the sources give no definitions for Profit and pLTV `(UI)`.
- *The Ad settings tab* is where setting-type columns live: Delivery, Attribution setting, Last significant edit, Bid strategy, Budget, Budget remaining, Buying type, Conversion location, Objective, Performance goal, audience age, gender and location, and URL parameters, among others `(UI)`.
- *Ad relevance diagnostics* (Quality ranking, Engagement rate ranking, Conversion rate ranking) are in the Supporting metrics tab; a fourth, "Creative diversity", appeared there marked as in development `(UI)`. They are explained in [11-diagnostics](11-diagnostics.md).
- *What was not found.* In the observed account a metric search for "overlap", "learning" and "first-time" returned "No metrics found": no auction overlap rate, ad set learning status column or first-time impression ratio column was available there `(UI)`.

**Breakdowns.** A breakdown splits each row's numbers by a second dimension, for example by day or by placement. In Ads Manager you select the item, click the Breakdown icon (it sits beside Columns), and pick a breakdown; the table updates `[M]`. In the account observed, the drop-down had a "Popular" block (Day, Age, Placement, Country, Platform) and the groups Time (Day, Week, 2 weeks, Month), Demographics (Age, Gender, Age and gender, Audience segments), Geography (Country, Region, Business locations and so on), Delivery (Placement, Platform, Reels trending topic, Time of day, Media type), Action (for example Conversion device, Carousel card, Destination, Video view type), Creative (Flexible format, Related media) and Attribution (Attribution settings, Conversion count). A "Value rules" checkbox is offered for ads and ad sets only `(UI)`. Meta's Help page describes three groups (By time, By delivery, By action) and lists age, gender, country, impression device, platform, platform and device and placement under "By delivery" for offsite conversions; the observed menu shows age, gender and country under Demographics and Geography instead, so the Help page is older than the screen or the menus differ by campaign type `[M]` `(UI)`. Breakdowns may use statistical modelling where conversion data are missing or partial, and placement, platform and device values are estimated `[M]`. Time of day is shown in the ad account's time zone and is available for the last 13 months `(UI)`.

**Date ranges.** The picker offers presets: Today, Yesterday, Today and yesterday, Last 7 days, Last 14 days, Last 28 days, Last 30 days, This week, Last week, This month, Last month, Maximum and Custom, a two-month calendar and a Compare checkbox with its own dates. Dates are shown in the ad account's time zone, and the default range in the observed account was Last 30 days `(UI)`. Some data limits apply to the underlying reporting interface: hourly breakdowns and unique-count fields are limited to 13 months, and reach is not returned for breakdown queries starting more than 13 months back, among other limits `[M]`.

**Charts.** "View charts" opens a panel with the tabs Performance, Budget and Actions, a date picker and a Performance overview list; with no results it says there is nothing to show for the date range `(UI)`.

**The All tools menu** (left rail) groups Meta's tools: Shortcuts (Ads Manager, Billing and payments, Audiences, Business settings, Events Manager, Commerce Manager); Manage (Business support home, Business settings, Media Library and others); Analyse and report (Ads Reporting, Insights, Creative Reporting, Experiments and others); Sell products and services (Commerce Manager and others); Advertise (Ad account settings, Advertising settings, Audiences, Automated rules, Reach Planner, Instant Forms, Events Manager and others); Engage audience; Page posts; with a link to Meta Business Suite and a search box `[M]` `(UI)`. The menu is a map of where later modules' tools live: Events Manager ([02-signals](02-signals.md)), Commerce Manager ([07-catalog-commerce](07-catalog-commerce.md)), Experiments ([10-measurement](10-measurement.md)) `[I]`.

**Where you also see it.** Ads Manager also exists as a mobile app, in which, for example, budgets can be edited through Campaign, Edit, Budget `[M]`. Facebook Attribution, an older tool, was retired on 25 August 2021 and its atdmt.com tags lost support on 1 October 2022; Meta directs users to Ads Manager, Business Suite and Events Manager instead `[M]`.

**What decision it drives.** Which level to look at first (the Campaigns tab for budget, the Ads tab for creative), which columns to keep in your working view (the metrics in section 2.7 plus the setting columns that explain them), and which breakdown can answer a specific question without drawing a wrong conclusion (see [01-system-model](01-system-model.md) and [11-diagnostics](11-diagnostics.md)).

**Common mistakes.** Reading a column without checking its exact name (section 2.7 shows how many near-identical names exist); comparing two date ranges of different lengths; treating a breakdown value as exact when Meta labels it estimated; looking for a column that is not offered in the account and concluding the metric does not exist.

Sources: T00 ui#UI3-F1–F10, F18–F21, F36–F41; official#F140–F146, F237; changelog#F27, F54.

### 2.7 The core metrics

**How this section works.** Every metric below is given the same way: what it counts, Meta's definition, the formula, a worked example, where it appears, the decision it informs and its common traps. All the worked examples use one consistent set of invented numbers `[I]`, so that you can see how the metrics relate. Where Meta's Help Centre, the Ads Manager tooltip and the developer reference word a metric differently, the Help Centre definition is used and the difference is stated in one line.

**The example.** A shop sells ceramic mugs. For one week it runs one Sales campaign with one ad set, in US dollars. Ads Manager shows these raw counts `[I]` (invented):

| Raw count | Value |
|---|---|
| Amount spent | USD 500.00 |
| Impressions | 50,000 |
| Reach | 20,000 |
| Clicks (all) | 1,500 |
| Link clicks | 1,000 |
| Outbound clicks | 900 |
| Landing page views | 700 |
| Results (purchases, the optimised event) | 25 |
| Purchases conversion value (sum of the order values) | USD 1,500.00 |
| 3-second video plays (the ad is a video) | 12,000 |
| ThruPlays | 2,000 |

Everything in the rest of this section is arithmetic on this table.

#### 2.7.1 Delivery: impressions, reach, frequency, CPM, amount spent

**Impressions.** *What it is.* The number of times ads were on screen. An impression is counted each time an instance of an ad first appears on screen; scrolling away and back counts once, two separate on-screen occasions in a day count as two, and a video does not need to start playing to count `[M]`. Impressions from invalid traffic that Meta detects, such as bots, are not counted; where on-screen status cannot be determined (the page's example is feature phones), the impression is counted when the ad is delivered to the device; some placements' impressions are accredited by the Media Rating Council `[M]`. *Why it matters.* Impressions are what you are usually billed on: Meta charges on impressions unless another billing event, such as link clicks, was chosen at creation `[M]`. *Worked example.* 50,000 impressions. *Where.* The Impressions column. Ads Manager also offers a separate column, "Gross impressions", which includes invalid impressions from non-human traffic `(UI)`; make sure the one you compare against is the one you mean. *Trap.* Impressions differ from reach because they can include multiple views by the same people `[M]`.

**Reach.** *What it is.* The number of Accounts Centre accounts, Meta's unit for people, that saw the ads at least once; it is estimated and based on sampled data `[M]`. Meta's Help page words it as "people" and counts it over the campaign's lifetime; the Ads Manager tooltip says "Meta accounts" and flags the metric as estimated; reach can be affected by bid, budget and audience targeting `[M]` `(UI)`. *Worked example.* 20,000 accounts. *Why you cannot add it.* If one person sees the ad on Monday and again on Tuesday, a Monday reach plus a Tuesday reach counts that person twice, while reach for the whole period counts them once `[I]`. So reach for two ad sets, or for two days, cannot be summed; read it for the period and level you care about. *Where.* The Reach column (it is in the default Performance preset). *Decision.* In awareness campaigns the objective is reach itself (2.5); in conversion campaigns reach shows how many different people the spend touched.

**Frequency.** *What it is.* The average number of times each account saw the ad. Formula: **frequency = impressions ÷ reach**; it is estimated and uses sampled data `[M]`. Meta's Help page says "each person"; the developer reference and the tooltip say "each Meta Account" `[M]`. *Worked example.* 50,000 ÷ 20,000 = **2.5** impressions per account. *Why it matters.* Meta says to watch frequency together with results and the ad relevance diagnostics so that no account sees the ads too often, and that if performance falls as frequency rises the audience may be experiencing ad fatigue, which changing the creative or targeting may help `[M]`. Meta says frequency may average one to two per ad set or be much higher, depending on budget, audience size and schedule, and gives no limit `[M]`. *Trap.* An average hides the spread: a frequency of 2.5 can mean everyone saw the ad two or three times or that a few accounts saw it very many times and many saw it once `[I]`. In reservation buying only, a frequency cap exists (default two impressions every seven days, adjustable) `[M]`.

**CPM.** *What it is.* The average cost of 1,000 impressions. Formula: **CPM = amount spent ÷ impressions × 1,000**; Meta's own example is £50 spent and 10,000 impressions giving £5 `[M]`. *Worked example.* 500 ÷ 50,000 × 1,000 = **USD 10.00**. *Why it matters.* CPM is the price of attention, before anything is done with it, and Meta presents it as a way to compare cost-effectiveness across publishers and campaigns `[M]`. It rises when the auction for your audience is more expensive (the mechanism is in [01-system-model](01-system-model.md)). *Where.* The column "CPM (cost per 1,000 impressions)" `(UI)`. *Trap.* A low CPM is not a good result: it says only that attention was cheap, not that it led anywhere `[I]`.

**Amount spent.** *What it is.* The approximate total spent on a campaign, ad set or ad during its schedule `[M]`. Final charges, fees and taxes are in Billing and payments, not in this column `[M]`. *Worked example.* USD 500.00. *Trap.* The figure is approximate and the bill can differ because it includes all ads and any location fees (section 2.9) `[M]`.

#### 2.7.2 Clicks and traffic

Four click counts exist, and each has different boundaries. The example's counts are nested for clarity: link clicks are a subset of clicks (all), and outbound clicks are a subset of link clicks `[I]` (invented).

| Metric | What it counts | Example |
|---|---|---|
| Clicks (all) | Every click, tap or swipe on the ad: link clicks, clicks to the Page profile or profile picture, reactions, comments, shares, clicks to expand media, and clicks that take the campaign's action (such as liking a Page) `[M]` | 1,500 |
| Link clicks | Clicks on links within the ad that led to destinations or experiences, on or off Meta's apps; for Instagram profile-view ads also clicks on the header or comments that led to the profile `[M]` | 1,000 |
| Outbound clicks | Clicks that lead people off Meta's apps (Facebook, Instagram and so on): links in the displayed ad and in extended experiences such as Instant Experience, collections and Facebook forms; destinations are websites, the app in an app store and app deep links `[M]` | 900 |
| Landing page views | Clicks after which the destination page loaded successfully, or the app opened `[M]` | 700 |

Meta says outbound clicks estimate traffic actually sent off the platform more closely than link clicks `[M]`. A single-image ad with a call-to-action button to a website can report the same click as both a link click and an outbound click; inside an Instant Experience, a click on a link that goes off Meta's apps is reported only as an outbound click `[M]`. Wording differences: one Help page says outbound clicks leave "Facebook properties" and the Ads Manager tooltip says "outside Meta technologies", which differ only in wording `[M]` `(UI)`. In Instagram app versions 10.14 and older, every click on an ad link counts as outbound regardless of destination `[M]`.

**Landing page views.** A landing page view is the click that really arrived. Meta's definition: a click on an ad that resulted in the destination web page, or mobile app, loading successfully `[M]`; the tooltip adds "or shop on Meta technologies" and says the metric may be estimated `(UI)`. For Instant Experience ads Meta states a Pixel is required, counting when the Pixel fires PageView, PixelInitialised or ViewContent `[M]`. Background knowledge, not confirmed by a Meta page read here: on a website the count relies on the Pixel firing on the landing page, so it undercounts where the Pixel is missing or blocked `[K]`. *Why it matters.* The gap between link clicks and landing page views is the people who clicked and left before the page loaded `[I]`. *Worked example.* 700 ÷ 1,000 = 70% of link clicks arrived (Ads Manager has a column "Landing page views rate per link clicks"; the formula is the obvious one from its name `[I]`). *Decision.* A low arrival rate points at page speed or tracking, not at the ad `[I]`.

**CTR (click-through rate).** *What it is.* The percentage of impressions on which a click occurred. Two versions exist, and you must always say which: **CTR (all) = clicks (all) ÷ impressions** and **CTR (link click-through rate) = link clicks ÷ impressions** `[M]`. *Worked example.* CTR (all) = 1,500 ÷ 50,000 = **3.00%**; CTR (link) = 1,000 ÷ 50,000 = **2.00%**. *Trap.* Quoting "a CTR of 3%" without the version: the same ad has 3.00% or 2.00% depending on the column `[I]`. Unique CTR (all), Unique CTR (link), Unique outbound CTR and Outbound CTR are named in the interface but defined on no page read for this knowledge base (section 5).

**CPC (cost per click).** *What it is.* The average cost of a click, again in two versions: **CPC (cost per link click) = amount spent ÷ link clicks** and **CPC (all) = amount spent ÷ clicks (all)** `[M]` (the CPC (all) definition is from Meta's developer reference; the tooltip says "the average cost for each click (all)"). *Worked example.* CPC (all) = 500 ÷ 1,500 = **USD 0.33**; CPC (link) = 500 ÷ 1,000 = **USD 0.50**. *Cost per landing page view* is amount spent ÷ landing page views `[M]`: 500 ÷ 700 = **USD 0.71** (and may be labelled estimated). *Decision.* For a traffic goal, the cost per landing page view is closer to "what a visit cost" than CPC `[I]`. *Trap.* The "(all)" version includes reactions, shares and expansions, so a post that attracts reactions can show a cheap CPC (all) while few people go anywhere `[I]`.

*Unique and inline variants.* "Unique" metrics count each account once (reach-based) `[I]`; most "unique" action metrics were removed from the reporting interface on 30 October 2024, leaving only four action types (link click, first messaging reply, total messaging connection, outbound click) `[M]`. "Inline link clicks" are link clicks with a fixed one-day click attribution window `[M]`.

Sources: T00 official#F66–F67, F69–F74, F86, F92, F114–F123, F130–F136, F188, F238–F246; ui#UI3-F19, F22–F31, F33; changelog#F7; T00 official#F84.

#### 2.7.3 Results and conversions

**Results.** *What it is.* The number of times an ad achieved an outcome, based on the objective and settings you chose; Meta may estimate results and third-party APIs may report them `[M]`. For an ad set optimised for purchases, results are purchases; for a Page-engagement goal, Page likes `[M]`. *Why it matters.* "Results" is the one column whose meaning changes with the ad set, so a table of ad sets with different goals shows results that cannot be added together `[I]`. Results use Meta's default attribution setting, which the Help page names as 7-day click, 1-day view and 1-day engagement `[M]`, and practitioners report the same default `[P]`; if an ad set uses another setting, results follow that one, and statistical modelling may estimate results where data are partial or missing `[M]`. (Meta now calls the 1-day engagement window engage-through; what these windows count changed in 2026, and the full story is in [10-measurement](10-measurement.md).) For iOS 14 and later app campaigns measured with Apple's SKAdNetwork (Apple's own system for telling ad platforms that an app install or in-app action happened, without naming the person; explained in [09-app](09-app.md)), results come from Apple's reports `[M]`. Results in Ads Manager can differ in number and type of events from Events Manager `[M]`. They also need not match billing: results may count purchases while the ad is billed on impressions `[M]`. *Worked example.* 25 results (purchases). *Where.* The Results column, with a sub-label naming the result type `(UI)`; the Optimisation events column (Advanced tab) shows the event the ad set optimised for `(UI)`.

**Cost per result.** The average cost per result: **cost per result = amount spent ÷ results** `[M]`. Worked: 500 ÷ 25 = **USD 20.00**. Meta lists what affects it: the auction bid, target audience, optimisation type, ad creative and messaging, and schedule; use it to compare campaigns and to decide bids for future ad sets `[M]`. For ads delivered to iOS 14 or later devices, the Help page defines it as amount spent in the period ÷ results reported by Apple's SKAdNetwork (the iOS measurement system) API in the same period `[M]`; the developer and tooltip wording omit that rule.

**Result rate.** The percentage of results out of impressions: **result rate = results ÷ impressions** `[M]` (the developer reference says "all views of the ads" for the generic result rate and "impressions" for the objective result rate; the tooltip says impressions). Worked: 25 ÷ 50,000 = **0.05%**. The funnel columns "Results rate per link clicks" and "Purchases rate per link clicks" exist in the Advanced tab `(UI)`; on their names, 25 ÷ 1,000 link clicks = 2.5% `[I]`.

**Purchases.** The number of purchase events attributed to the ads, from one or more connected Business Tools (Meta's measurement tools, such as the Pixel and Conversions API) or occurring directly on Meta's apps `[M]`. Meta lists what is counted: (a) purchase events tracked by a business tool such as the Pixel or the Conversions API; (b) purchases on Meta's apps (Marketplace, Instagram Shopping, checkout from ads); (c) Instagram orders marked ordered, paid or shipped; (d) Messenger, WhatsApp or third-party orders marked paid; (e) purchases Meta automatically detects in conversations from keywords and phrases, which Meta notes may differ from how other platforms track purchases `[M]`. The count may not include purchases from messaging ads delivered to and from Europe and Japan `[M]`. The narrower **website purchases** counts only purchase events tracked by the Pixel or Conversions API on the website; counting requires a purchase standard event on the site `[M]`. Counts follow the attribution setting `[M]`. *Trap.* The three names ("Purchases", "Website purchases", "Meta purchases") are not the same; "Meta purchases" appears in the Messaging conversions preset and the sources do not say how it differs from "Purchases" `(UI)`. Cost per purchase, cost per lead, cost per add to cart, cost per checkout initiated and cost per app install are conversion metrics for website Pixel or mobile SDK conversions, not offline ones `[M]`.

**Purchase conversion value.** *What it is.* The total money value of the purchases attributed to the ads. Meta's Help page defines "website purchases conversion value" as the sum of the value parameters set on the purchase standard event on the website `[M]`; the developer reference defines "purchase conversion value" as the total value of all conversions attributed to the ads; and the Help page "total conversion value" is the sum of conversion value from conversions attributed to the ads, which may include conversions from different sources `[M]`. These three differ in scope; the Ads Manager presets show both "Purchases conversion value" and "Purchase conversion value" without a definition `(UI)`. *Worked example.* USD 1,500.00 over 25 purchases. *Why it depends on you.* The value is only what the business sends with each event, so a Pixel that fires without a value produces purchases with no money attached `[I]` (how to send it is in [02-signals](02-signals.md)).

**ROAS (return on ad spend).** *What it is.* Dollars of attributed sales per dollar spent. **Website purchase ROAS = website purchases conversion value ÷ amount spent**, using purchase events recorded by the Pixel or the Conversions API and attributed to the ads `[M]`. The developer reference also defines **purchase ROAS** across one or more connected business tools (website, app and offline), a **website purchase ROAS**, and a **mobile app purchase ROAS** based on the value assigned when the app event was set up `[M]`; Meta's Help Centre has a page only for the website version, and the all-sources definition comes from the developer reference. The Sales preset shows "Purchase ROAS", and some accounts also show "Results ROAS" and "Results ROAS with value rules", which are not defined on any page read `(UI)`. *Worked example.* 1,500 ÷ 500 = **3.00**, meaning USD 3.00 of attributed sales for each USD 1.00 spent. *Trap.* ROAS is revenue, not profit; whether 3.00 is good is answered by the break-even ROAS in 2.8 `[I]`. It is also only as good as the attribution behind it, which [10-measurement](10-measurement.md) examines.

#### 2.7.4 Video metrics

Video metrics describe how an ad is watched. Meta's definitions, from Ads Manager tooltips `(UI)`: a **3-second video play** is a video played for at least three seconds, or for nearly its full length if it is shorter than three seconds, counted separately for each impression and excluding time spent replaying; a **ThruPlay** (column "15-second ThruPlays") is a video played to completion or for at least 15 seconds `[M]`. Other columns exist: 2-second continuous video plays, Video plays, Video average play time (marked in development, and including replays for a single impression), and Video plays at 25%, 50%, 75%, 95% and 100% `(UI)`; the sources give no definition for these beyond the names. *Worked examples* (`[I]`, using the table above and assuming for this example that the whole USD 500 bought this one video ad): the column "3-second video plays rate per impressions" suggests 12,000 ÷ 50,000 = 24%; cost per ThruPlay = 500 ÷ 2,000 = **USD 0.25**; ThruPlay share of 3-second plays = 2,000 ÷ 12,000 ≈ 16.7%. The latter two formulas are ours. "Hook rate" and "hold rate" are practitioner ratios, with more than one formula in use; they are not Meta metrics `[P]`.

*Decision.* Video metrics help diagnose a creative: many 3-second plays but few ThruPlays suggest the opening works and the rest does not `[I]` (creative diagnosis is in [06-creative](06-creative.md)).

#### 2.7.5 Which version am I looking at? A checklist

| If you see | Ask | Why |
|---|---|---|
| CTR or CPC | "(all)" or link-click version? | They differ by the count in the numerator (3.00% against 2.00% in the example) |
| Clicks | All, link or outbound? | Three different boundaries |
| Reach, frequency | Which date range and which level? | Not additive across days or ad sets |
| Results | Which goal does this ad set optimise? | Results of ad sets with different goals cannot be combined |
| Purchases, ROAS | All sources or website only? Which attribution setting? | Definitions differ in scope; values depend on attribution |
| Impressions | Impressions or Gross impressions? | The second includes invalid traffic |
| Any ratio | Has Meta labelled it estimated? | Reach, frequency, landing page views, ROAS and others may be estimated or modelled |

`[M]` `[I]`

Sources: T00 official#F75–F81, F125–F129, F137–F139, F241–F242, F247–F252; ui#UI3-F8–F9, F11, F16, F32, F34–F35; changelog#F7, F54; rulings (T0: metric definitions; clicks, results, ROAS).

### 2.8 Unit economics: judging Meta's numbers against the business's own

Everything in this section is arithmetic of our own, marked `[I]`. Meta publishes no definition of "a good ROAS" or "a good cost per result", because the answer depends on the business. The terms below are standard accounting ideas, defined here from scratch so that the beginner can reach a verdict without outside help.

**The four quantities.**

| Term | Plain meaning | Formula |
|---|---|---|
| Average order value (AOV) | What a typical order is worth, in money | Purchases conversion value ÷ purchases |
| Gross margin | The share of the price left after the direct, per-order costs of what you sold | (price − direct cost per order) ÷ price |
| Gross profit per order | Money left from one order, before advertising | AOV × gross margin |
| Break-even ROAS | The ROAS at which ad spend exactly equals the gross profit the ads brought | 1 ÷ gross margin |
| Break-even cost per acquisition (CPA) | The most you can pay for one purchase without losing money | AOV × gross margin |
| Target CPA | The most you can pay for one purchase and still make the profit you want | AOV × gross margin − profit wanted per order |

*Direct cost* here means whatever each order costs you apart from advertising: the product, packaging, shipping you pay, payment-processing fees and expected refunds. Include everything that rises with each order, and nothing that you pay regardless of sales (rent, salaries) `[I]`. If direct costs are underestimated, every verdict below is too optimistic.

**Why break-even ROAS is 1 ÷ margin.** One dollar of sales leaves `margin` dollars of gross profit. To pay back USD 1.00 of advertising you need USD 1.00 of gross profit, so sales must be 1 ÷ margin times the spend. At a 40% margin, 1 ÷ 0.40 = 2.5: each dollar of ads must bring USD 2.50 of sales just to break even `[I]`.

**Worked example, continuing the mug shop (2.7).**

1. AOV = USD 1,500 ÷ 25 purchases = **USD 60.00**.
2. Suppose the direct cost of an order is USD 36.00, so the gross margin is (60 − 36) ÷ 60 = **40%** `[I]` (an assumption).
3. Gross profit per order = 60 × 0.40 = **USD 24.00**.
4. Break-even ROAS = 1 ÷ 0.40 = **2.50**; break-even CPA = **USD 24.00**.
5. The campaign's actual ROAS is 3.00 (1,500 ÷ 500), which is above 2.50. Its actual cost per purchase is USD 20.00 (500 ÷ 25), which is below USD 24.00. These are two views of the same fact, because ROAS = AOV ÷ CPA when every order has the same value: 60 ÷ 20 = 3.00.
6. Profit after advertising = gross profit − ad spend = (1,500 × 0.40) − 500 = 600 − 500 = **USD 100.00**; per order, USD 24.00 − USD 20.00 = USD 4.00, and 25 × 4.00 = 100.
7. Target CPA, if the business wants USD 6.00 of profit per order after advertising: 24.00 − 6.00 = **USD 18.00**. The ROAS that corresponds is AOV ÷ target CPA = 60 ÷ 18 = **3.33**.

**The same campaign at a thinner margin.** At a 25% margin the break-even ROAS is 1 ÷ 0.25 = 4.00, break-even CPA is 60 × 0.25 = USD 15.00, and the same campaign makes (1,500 × 0.25) − 500 = 375 − 500 = **USD −125**. The reported numbers did not change; only the business's cost structure did `[I]`. This is why advice such as "aim for a ROAS of 3" is meaningless without the margin behind it.

**Where you apply it.** The target CPA is the number to compare with the Cost per result column; break-even ROAS is the number to compare with the Purchase ROAS column. They also feed the bidding settings (a cost per result goal or a ROAS goal, covered in [04-bidding-budget](04-bidding-budget.md)), where Meta's advice is to start from the average of the last 30 days (10–20% above the average cost per result for a cost per result goal, 10–20% below the average ROAS for a ROAS goal) rather than from the break-even figure `[M]`.

**What decision it drives.** Whether a campaign is profitable, how much each result is worth, and how much budget is worth risking per learning week (the arithmetic of how many results a budget buys is in [01-system-model](01-system-model.md) and [11-diagnostics](11-diagnostics.md)).

**Limits of the method.** (1) It credits the whole sale to the ads; part of it might have happened anyway (the question of what the ads caused is in [10-measurement](10-measurement.md)). (2) It ignores repeat purchases: a first order that does not pay back may still be worth it if the customer returns, in which case use the expected profit over the customer's lifetime instead of a single order `[I]`. (3) Reported conversion value depends on the attribution setting and on the business sending accurate values (2.7.3). (4) It uses averages; an average order value hides that some products have much higher margins than others.

**Common mistakes.** Calling ROAS profit; using revenue margin where costs are not fully counted; comparing Meta's attributed ROAS with the store's total revenue ÷ total ad spend without knowing the two measure different things.

Sources: arithmetic and definitions are ours `[I]`; the inputs from Meta are the definitions of conversion value and ROAS in T00 official#F78, F80, F250–F252, and rulings (T0: purchase value and ROAS).

### 2.9 Budgets and billing basics

**What a budget is.** A budget is the amount you allocate to display ads. It is a cost-control tool for a campaign or ad set and works somewhat like a bid strategy in managing cost per result `[M]`. Two kinds exist:

| | Daily budget | Lifetime budget |
|---|---|---|
| Meaning | The approximate average amount per day over a calendar week (Sunday to Saturday) | The total over the whole run of the ad set |
| Hard cap? | No: an average, not a hard cap | Yes: a hard cap, not an average |
| Spend pattern | Meta aims to spend evenly across the ad's duration unless Accelerated delivery is chosen; some days it may spend more | Meta tries to spread the amount evenly across the selected period; works best when daily spend can vary |
| Where set | Campaign (Advantage+ campaign budget) or ad set | Campaign (Advantage+ campaign budget) or ad set |

`[M]`.

**Daily spend rules.** On some days Meta may spend up to 75% over the daily budget when better opportunities arise, and on other days it may spend less `[M]`. Meta's day limit is that spending for each day ending at midnight does not exceed 175% of the daily budget, and its week limit is that spending for each week ending Saturday at midnight does not exceed seven times the daily budget (for a campaign shorter than seven days, the daily budget times the campaign's duration) `[M]`. The flexibility rose from 25% to 75% on 8 October 2025 (Marketing API v24.0); weekly spend did not change and cannot exceed seven times the daily budget `[M]`. The Help Centre says some accounts are still gradually receiving the larger flexibility `[M]`; so the earlier 25% figure that older tutorials and some assistants repeat is out of date for daily overspend.

*Worked example (Meta's own numbers).* A USD 100 daily budget: spend in one calendar week will not exceed USD 700; on some days Meta may spend up to USD 175; on others, less than USD 100 `[M]`. Our reading `[I]`: if Monday spends USD 175, the other six days average (700 − 175) ÷ 6 = USD 87.50 at most, so a day's spend that looks "over budget" is later offset, and reading a single day against the daily budget is misleading.

*Ad set budget sharing.* It is optional and applies when turned on. Meta may share up to 20% of an ad set's daily budget with other ad sets in the campaign, so one ad set can reach up to 210% of its daily budget on a day, and the weekly cap rises to 7 × 1.2 (USD 840 for a USD 100 daily budget) `[M]`. The Marketing API changelog says that from 8 October 2025 (v24.0) the sharing field must be sent whenever a budget is set at ad set level, and Meta recommends setting it to true; the Help page's "if turned on" wording is not reconciled with that (section 5) `[M]`.

*Mid-week changes.* Starting an ad set mid-week or changing the daily budget mid-week prorates spending for the rest of the week, with a small margin that lets the remaining spend rise by up to 25% of the daily budget `[M]`. This is a separate rule from the daily 75%.

**Minimum budgets.** Meta requires a minimum budget when a campaign or ad set is created, so that ads can be delivered consistently; the minimum depends on business vertical, budget type, buying type, bid strategy (the rule Meta uses to bid for results, such as a cost per result goal or a ROAS goal), optimisation, currency and schedule, and varies by country and objective `[M]`. An alert appears if the budget is below the minimum; a recommendation (not an alert) appears if the budget meets the minimum but may be too low for good results `[M]`. For a lifetime budget the requirement is the daily minimum times the number of days `[M]`. Beyond the technical minimum, Meta gives two practical rules of thumb for different cases, and both are Meta's `[M]`:

| Rule | Applies to | Meta's example | Our example `[I]` (mug shop, cost per purchase USD 20) |
|---|---|---|---|
| Daily budget at least 5 × the cost per result goal | The cost per result goal bid strategy | USD 5 goal, so at least USD 25 | USD 20 goal, so at least USD 100 |
| Daily budget at least 10 × the average cost of the chosen performance goal | General recommendation | A link click at USD 5, so at least USD 50 | Purchases at USD 20, so at least USD 200 |

Meta also notes that some events are harder and cost more, so a purchase goal needs more budget than a landing page view goal `[M]`. Why these multiples exist (the system needs enough results per week to learn) is explained in [01-system-model](01-system-model.md) and the arithmetic in [11-diagnostics](11-diagnostics.md).

**Lowering and editing.** A lifetime budget cannot be lowered below the amount already spent plus 10% of the amount spent in the past two days (Meta's example: USD 300 spent, of which USD 100 in the past two days, gives a minimum of USD 310) `[M]`. Cutting a daily budget late in the day can leave too little time to apply it, so spend may already exceed the new figure `[M]`. Budgets can be edited on the Ads Manager mobile app through Campaign, Edit, Budget `[M]`.

**Spending limits.** A *campaign spending limit* is an overall ceiling on a campaign's spend: it does not change how delivery works, but when it is reached all ad sets and ads in the campaign stop, and Meta notifies you; campaign lifetime budgets replace it when Advantage+ campaign budget is on `[M]`. An *account spending limit* is a lifetime limit on what the ad account can spend on all campaigns; when reached, ads pause; only an ad account admin can set or change it, and it cannot be set on an account paying with available funds `[M]`. A change takes about 15 minutes to apply and the amount already spent counts toward the new limit `[M]`. It does not reset by itself, unless the automatic monthly reset option is set `[M]`. Do not confuse either with the daily spending limit that Meta sets (175%), or with the payment threshold `[M]`.

**Charging and payment.** Meta usually charges on impressions, unless a different billing basis such as link clicks was chosen at creation `[M]`. Ad costs accrue as ads run on Facebook, Messenger, Instagram and the Audience Network, and are charged when they reach the **payment threshold** `[M]`:

- *Automatic billing* (PayPal and most credit and debit cards): you are charged when accrued costs reach the payment threshold, and again on the monthly bill date for remaining costs, so there can be several charges a month, or one after ads stop; no bill is issued on the bill date if no costs are outstanding or accrued costs are under USD 1.00 `[M]`.
- *Payment threshold:* the amount you can spend before Meta charges you. Meta sets a small one for a new advertiser (the page's example is USD 25: costs reaching USD 25 trigger a USD 25 charge) and it rises with successful payments up to a final amount; you can set a maximum; a lower value applies immediately, a higher value needs Meta's approval `[M]`.
- *Available funds:* you add money in advance and Meta deducts from the balance as ads run, up to once a day; payment thresholds do not apply; auto-reload can be set up `[M]`.
- *Direct debit or manual payment* (no threshold): charged up to once a day for ads that ran; smaller campaigns are invoiced when charges reach USD 25 or after seven days; a billable day is a 24-hour period, not a calendar day `[M]`. Meta's example: a campaign that runs from 9:00 on 1 January to 21:00 on 2 January with a USD 10 daily budget can be charged up to USD 15, because the end runs past a 24-hour period `[M]`.
- *Pay now:* an early payment, available only when an amount is due, to ad account admins with a default payment method; the method is charged immediately, and ads resume `[M]`.
- *Location fees:* Meta adds fees to impressions delivered in specific jurisdictions to cover digital service taxes and other fees; they appear on the invoice `[M]`.
- *Ad credits:* a payment form for eligible ad costs, at account level (any campaign) or campaign level (only designated campaigns, used first); expired credits cannot be reactivated; daily spend never exceeds the daily budget even with credit, so use a spending limit to stop spend above the credit `[M]`.
- *Pausing and the bill:* pausing an ad stops further charges; a bill may still arrive for costs accrued before it stopped `[M]`.
- *Mismatch between screen and bill:* Ads Manager shows total clicks and impressions an ad receives; the receipt shows the clicks and impressions you are charged for, and the two can differ `[M]`. The final bill can also exceed one ad's budget because it covers all ads and location fees `[M]`.

**Where you see it.** Budget and schedule at ad set (or campaign) setup; the Budget, Amount spent and Bid strategy columns; Billing and payments in the All tools menu; Payment settings for the threshold, the account spending limit and Pay now `[M]` `(UI)`.

**What decision it drives.** How large a daily budget an ad set needs to do its job (2.9 minimums and [11-diagnostics](11-diagnostics.md)), whether to use a campaign budget or ad set budgets (2.4), and how to prevent spend beyond what the business can pay (spending limits).

**Common mistakes.** Reading one day's spend as a breach of the daily budget; assuming the 25% figure still applies; setting a budget far under the minimum for the chosen goal and wondering why delivery is poor; confusing the payment threshold with a spending limit; assuming an ad credit stops spend at the credit's value.

Sources: T00 official#F84–F101, F152–F162, F186–F187, F199–F225; changelog#F37, F45, F46; rulings (T0: budgets; T1 C18).

### 2.10 Ad review and delivery statuses

**What ad review is.** Review starts automatically when an ad is created or edited, and before it runs; the status while pending is "In review", visible in the Delivery column. Most ads are reviewed within 24 hours, some take longer, and ads can be re-reviewed while live `[M]`. The review relies mainly on automated tools, with manual review in some cases, and checks images, video, text, targeting information and the landing page or other destinations against the Advertising Standards, including special ad category requirements and advertiser permissions; the outcome is rejected or allowed to run `[M]`. A scheduled ad is reviewed at submission but does not deliver until its start date `[M]`. Review cannot be assumed to catch every violation: ads stay subject to review at any time, and Meta also investigates advertiser behaviour and may restrict accounts `[M]`. Lower-quality ads that do not break the rules may still see reduced performance, which is not a rejection `[M]`. The advertiser remains responsible for complying with the Advertising Standards, Terms of Service, local law and applicable self-regulatory codes `[M]`; the policy side is in [13-policy-privacy](13-policy-privacy.md).

**What starts a new review.** For a scheduled or running ad, edits to targeting, creative (images, text, links, videos), optimisation or billing event start a new review; changes to the bid amount, budget or ad set schedule do not `[M]`. A rejected ad that is edited is resubmitted automatically, and a new or edited ad is treated as a new ad `[M]`. Significant edits also send an ad back to the status Preparing (see the table below) `[M]`.

**Rejection and appeal.**

1. Reasons Meta gives: the ad does not comply with the laws of the advertiser's jurisdiction; it discriminates against a group; it uses deceptive or misleading practices meant to scam people out of money or personal information; or the advertiser does not follow the Community Standards, Advertising Standards, Commerce Policies or other policies `[M]`.
2. You get an email notification and a link to Business Support Home, where the reason is shown `[M]`.
3. You can edit the ad (it is then re-reviewed automatically), create a new ad, or request another review if you believe the rejection was wrong `[M]`.
4. To request review: in Business Support Home, select the account or catalog with the rejected ads, select the ads, ad sets or campaigns, click Request review, then Submit; Meta aims to decide within 48 hours `[M]`.
5. If the rejection is reversed, the ad takes the status of its campaign; if the ad is rejected again it stays rejected and cannot be sent for another review; requesting a review does not harm your standing `[M]`.

Two cautions: deleting a rejected ad may lose your ability to request another review `[M]`; and editing or deleting an ad rejected for violating the Advertising Standards does not remove the violation from your account, and severe or repeated violations can restrict your business account, ad account, Page or user account `[M]`. The 24-hour and the 48-hour figures describe different processes (an initial review, and a requested re-review, which relies more heavily on human reviewers); they are not alternatives `[M]`. Meta's pages name two routes: Business Support Home for rejected ads (see above), and Account Quality for account-level restrictions. Use the route named in the rejection email or restriction notice `[M]`.

**Restrictions.** A restriction can limit daily spend, lower the payment threshold, remove payment or advertising features, or end the ability to advertise. Triggers include not following Meta's standards or policies, compromised business assets, not meeting two-factor authentication requirements, unusual payment or account activity, and high failed or disputed payments `[M]`. A restricted business portfolio cannot advertise; a restricted ad account has ads and some assets disabled; a restricted Page cannot advertise `[M]`. An ad account disabled for a policy violation is ineligible for reinstatement for six months, unused prepaid services may be forfeited where the law allows, and after six months it cannot be reinstated `[M]`.

**Delivery column.** The Delivery column shows each campaign's, ad set's and ad's status and any problem; hover over an error or warning for detail and actions `[M]`. Five icons: ERROR (cannot run at all; a problem needs attention), WARNING (limited delivery; fixing it may improve performance), PENDING (not running yet, usually in review or scheduled), ACTIVE (on and running as expected), INACTIVE (not running, usually completed or switched off higher up) `[M]`.

| Status | Meaning |
|---|---|
| Rejected | The ad cannot run because it does not comply with the Advertising Standards |
| In review | The ad is being checked; after review it becomes active and runs as scheduled |
| Processing | The ad is being updated with your changes; usually a few minutes, but some updates can take up to 8 hours |
| Preparing | The ad passed review and delivery is matching it to the right bid and audience; after at least one impression it enters learning or becomes active; significant edits send it back here |
| Scheduled | The ad set will run at a future date; edit it to change the schedule |
| Active | The item is running normally (for a campaign or ad set: at least one ad is) |
| Learning | The ad set and its ads are in the learning phase: the system explores and optimises, performance is less stable and cost per result is usually worse (the phase is explained in [01-system-model](01-system-model.md)) |
| Learning limited | The ad set did not generate enough results to exit the learning phase; delivery continues; this is not a penalty `[I]` |
| No ads | The campaign or ad set has no published ad |
| Completed | The item stopped because its end date passed |
| Update required | An issue prevents delivery; it is shown as "Ad set errors" for a campaign, "Ad error" for an ad set and "Rejected" for an ad; it differs from an ad rejection |

`[M]`. *Update required in practice.* The fix is to correct the error and then manually turn the ad set back on, because the status does not clear itself; if you reactivate without fixing, the ad may look active but will not deliver `[M]`. The errors Meta lists include a post that cannot be promoted or no longer exists, a shared post (boost the original), an expired offer, an unpublished Page, an ended event, a missing product ID and an empty or too small product set `[M]`.

**Where you see it.** The Delivery column; email and Business Support Home for rejections; Account Quality or Business Support Home for restrictions `[M]` `(UI)`.

**What decision it drives.** First check, whenever results look wrong: is the item actually delivering? Check status at all three levels before changing anything else `[M]`. Plan launches so that review time does not delay a start; avoid edits to targeting or creative on a running ad unless wanted, since they trigger a new review `[I]`.

**Common mistakes.** Deleting a rejected ad before requesting review; treating "Learning limited" as an error; ignoring a campaign that is "on" but whose ad set is off; assuming a changed budget triggers a new review (it does not, although it can matter for other reasons covered in [01-system-model](01-system-model.md)).

Sources: T00 official#F48–F64, F104–F112, F163–F171, F226–F236, F254–F257; rulings (T0: ad review and appeals).

## 3. Practitioner evidence

The sources read for this module are Meta's own pages and the Ads Manager screens, because this module defines Meta's terms, structure and metrics rather than testing how they behave. They contain no practitioner, agency or vendor material about foundations. Practitioner findings on how these numbers behave (for example, how frequency relates to fatigue, or what ranges of CPM or ROAS are seen) are in the later modules: [01-system-model](01-system-model.md) for delivery and cost, [04-bidding-budget](04-bidding-budget.md) for bidding and benchmarks, [06-creative](06-creative.md) for creative, and [11-diagnostics](11-diagnostics.md) for diagnosis.

Two practitioner-originated items appear in section 2 and are labelled there: "hook rate" and "hold rate" as video ratios with no single formula (2.7.4). The break-even arithmetic in 2.8 is our own reasoning `[I]`, not a practitioner source.

## 4. Field hypotheses (untested)

### 4.1 Social posts and creator videos `[S]`

None in the sources read for this module.

### 4.2 AI-assistant answers `[A]`

None in the sources read for this module. One assistant-sourced figure that circulates, that daily spend can exceed the daily budget by 25%, is not repeated as fact: Meta's current page says 75% (2.9), and 25% was the earlier figure.

## 5. What is not known

**Not published, or not found in Meta's pages read for this module**

- **Roles beyond the ad account.** Only ad account roles and portfolio basic access are documented in the pages read. How roles work for Pages, Instagram accounts, Pixels or datasets, catalogs, partners and system users (non-human accounts used for integrations) is not answered here.
- **Which settings can be changed after creation.** No page read says whether the objective, buying type, budget type or conversion location can be edited once a campaign exists.
- **Which objectives are lower funnel.** Meta labels only Awareness as not lower funnel. The performance goals per objective are listed on Meta's "About performance goals" page (see [03-campaign-structure](03-campaign-structure.md)); the dedicated Sales and App promotion objective pages were not found. "Lower funnel = Sales, Leads and App promotion" is our definition (2.2), not Meta's.
- **Audience Network.** Named as a place where ad costs accrue; not defined in the pages read.
- **Parts of Ads Manager.** The Reports, Export and Grouping buttons and the "View charts" panel in use were not opened; no Help page was found describing the date range picker beyond the presets seen; metric availability was confirmed in one account only. Breakdown menus were observed at campaign level with the campaigns off, so the menu at ad set and ad level should be checked in the live account.
- **Metric definitions without a page.** No Help definition of CPC (all) was located (the developer reference defines it); Unique CTR (all), Unique CTR (link), Unique outbound CTR, Unique outbound clicks, Unique link clicks and Outbound CTR are unread; the definition of "Leads" and "App installs" counts, "Cost per purchase", "Purchases rate per landing page view" and the generic "Purchase ROAS" were not found on a Help page; 2-second continuous video plays, video plays and the 25/50/75/95/100% plays have no definition beyond their names; the tooltip for "Cost per 1,000 Meta accounts reached" has no definition; the difference between "Purchases" and "Meta purchases" in the Messaging conversions preset is not stated; the "Profit" and "pLTV" columns have no definition.
- **Impressions and frequency detail.** The full Help definition of impressions was only partly read; no reach and frequency guidance for objectives other than reservation was found.
- **Billing.** Whether ads that receive no impressions or clicks are charged is not confirmed by any page read (a search snippet said they are not, and the page was not captured); Meta's pages on how budgets, spending limits and payment thresholds differ, and on charges for ads without impressions, were not read; minimum budgets in currencies other than USD are not given.
- **Review and statuses.** The article on why some ads are approved and later rejected, the detail of the In review and Preparing labels, are not available; the Learning limited threshold is about 50 optimisation events in the week after the last significant edit (see [01-system-model](01-system-model.md)).
- **Landing page views and the Pixel.** Meta's general definition states no Pixel requirement; the background statement that website counts depend on the Pixel `[K]` was not confirmed on a page.

**Where Meta's own pages disagree (shown as found)**

| Topic | One page | Another page | Status |
|---|---|---|---|
| Reach wording | People who saw the ads, over the campaign's lifetime (Help) | "Meta accounts" (tooltip); Accounts Centre accounts (this module's wording) | Wording differences; no numeric conflict |
| Frequency wording | Each person (Help) | Each Meta Account (developer reference, tooltip) | Wording |
| Cost per unique click | Help title says "unique click", the text says "unique link click" | The interface lists "Cost per unique click (all)" and "Cost per unique link click" separately | Not reconciled; confirm the column before using it |
| Website purchase ROAS | Value of purchase events recorded by the Pixel or the Conversions API (Help) | Value of all conversions recorded by the Pixel (developer reference) | Scope differs |
| Cost per result on iOS 14+ | Amount spent ÷ results reported by Apple's SKAdNetwork (Help) | Amount spent ÷ results, with modelling possible (generic definition, tooltip) | The Help text adds a rule the other wordings omit |
| Result rate | Results ÷ all views (generic developer wording) | Results ÷ impressions (tooltip, objective result rate) | Wording |
| Breakdown menu | Three groups: By time, By delivery, By action (Help) | Seven groups, with age, gender and country elsewhere (observed screen, 30 November 2026, campaign level) | The screen is newer; verify at ad set and ad level |
| Instagram and a connected Page | Required (one Help page) | Recommended (another page) | Recommended, with some tools requiring it |
| Where to appeal a rejected ad | Business Support Home, Request review (Help) | Account Quality (Transparency Centre) | Not reconciled |
| Review timing | Typically within 24 hours (initial review) | 48 hours (requested re-review) | Two processes, not a conflict |
| Update required status | Absent from the main status list | Documented on a separate status page | Listed as its own status |
| Ad set budget sharing | Optional ("if turned on", Help) | Required field when a budget is set at ad set level, recommended true (API v24.0 changelog) | Not reconciled |
| Minimum daily budget | At least 5 × the cost per result goal (cost per result goal strategy) | At least 10 × the average cost of the performance goal (general) | Different cases; both Meta's |
| Daily overspend | Up to 75% (Help; from 8 October 2025) | 25% (the older figure) | 75% is current |

**Items waiting for verification**

- Whether the 25% mid-week proration margin and the 75% daily flexibility interact as described in section 2.9 in every account, given that the Help page says some accounts are still receiving the larger flexibility.
- Whether Meta's current default attribution setting for Results matches the Help page wording quoted in 2.7.3, given the 2026 changes covered in [10-measurement](10-measurement.md).

## 6. Check yourself

**Q1. A campaign has a Sales objective, but one ad set is optimised for link clicks. Which setting names that choice, and at which level is it set?**
*Answer.* The performance goal, set per ad set. The objective is the campaign's overall category; the performance goal is the outcome the delivery system actually bids on, and it can differ from the objective (2.4).

**Q2. An ad set shows 80,000 impressions, a reach of 32,000 and USD 640 spent. Give frequency and CPM.**
*Answer.* Frequency = 80,000 ÷ 32,000 = 2.5. CPM = 640 ÷ 80,000 × 1,000 = USD 8.00 (2.7.1).

**Q3. An ad has 90 clicks (all), 60 link clicks and 50,000 impressions. Is its CTR 0.18% or 0.12%, and what must you add when you quote it?**
*Answer.* Both are correct for different columns: CTR (all) = 90 ÷ 50,000 = 0.18%; CTR (link) = 60 ÷ 50,000 = 0.12%. State which version you quote; the two differ because clicks (all) include reactions, shares, expansions and profile clicks as well (2.7.2).

**Q4. Daily reach was 10,000 on Monday and 10,000 on Tuesday. Is weekly reach 20,000?**
*Answer.* Not necessarily. Reach counts each account once for the period, so anyone who saw the ad on both days is counted once; the period reach is at most 20,000 and is usually lower, which is why reach cannot be summed (2.7.1).

**Q5. A store has a 30% gross margin and an average order value of USD 80. What are its break-even ROAS and break-even cost per acquisition? If the ads show a ROAS of 3.0, are they profitable?**
*Answer.* Break-even ROAS = 1 ÷ 0.30 = 3.33; break-even CPA = 80 × 0.30 = USD 24.00. A ROAS of 3.0 is below 3.33, so each dollar of spend returns less than a dollar of gross profit (3.0 × 0.30 = USD 0.90) and the campaign loses about USD 0.10 per dollar spent, on these attributed numbers (2.8).

**Q6. Your daily budget is USD 40. On Tuesday Ads Manager shows USD 68 spent. Is something wrong?**
*Answer.* Not necessarily. Meta may spend up to 75% over the daily budget on a day (USD 70 here) and keeps the week at no more than 7 × USD 40 = USD 280; USD 68 is within the allowance (2.9).

**Q7. A rejected ad is deleted so that a new one can be created. Why can that be a mistake?**
*Answer.* Deleting it may remove Meta's access to the information needed to review it, so a request for another review may no longer be possible; and the violation remains on the account anyway (2.10).

**Q8. A campaign "is on" but delivers nothing. Name three places to check.**
*Answer.* The status of every level (an ad set or ad may be off, shown as "Ad set off" or "Ads off"); the Delivery status of the ad (for example In review, Rejected or Update required); and whether the budget meets the minimum for the chosen goal (2.4, 2.9, 2.10).

**Q9. "Our ROAS is 4, so we are profitable." Which two missing facts make this sentence impossible to judge?**
*Answer.* The gross margin (break-even ROAS is 1 ÷ margin, so a 20% margin needs a ROAS above 5, while 4 only breaks even at a 25% margin and is profitable above it) and the attribution behind the ROAS, because the number counts sales credited to the ads under a setting, not necessarily sales the ads caused (2.7.3, 2.8, and [10-measurement](10-measurement.md)).

## 7. Connects to

- [01-system-model](01-system-model.md): takes the campaign, ad set and ad hierarchy, the objective and performance goal, impressions, reach, frequency, CPM, results and the daily budget as given, and explains how an ad is chosen, paced and learned.
- [02-signals](02-signals.md): takes the Pixel, dataset, Conversions API, conversion and standard event as given, and explains how events are sent, matched and checked.
- [10-measurement](10-measurement.md): takes results, attribution, conversion value and ROAS as given, and explains attribution windows, incrementality and why platform and store numbers differ.
- [03-campaign-structure](03-campaign-structure.md): takes the three levels, the objectives, ad set and campaign budgets, and placements as given, and explains how to organise accounts and what Advantage+ campaigns change.
- [04-bidding-budget](04-bidding-budget.md): takes the budget rules (2.9), the target CPA and break-even ROAS (2.8) as given, and explains bid strategies and scaling.
- [14-glossary](14-glossary.md): every defined term in section 1 is linked there.
