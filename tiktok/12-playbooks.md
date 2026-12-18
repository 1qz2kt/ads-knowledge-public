# 12 — Playbooks

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-18 (consistency sweep part 2: split-test level scoped to its setup flow); earlier: 2026-12-18 (module consistency sweep, see the 15 changelog); earlier: 2026-12-17 (deduplication field and window corrected from TikTok's developer page; 3 statements that said something was not known corrected from platform pages on 2026-12-05)

**Where this sits:** This module is where the earlier modules turn into action. Each recipe combines the mechanics of delivery, signals, structure, bidding, audiences, creative, commerce, leads and apps into an ordered list of steps.
**Read first:** [00 — Foundations](00-foundations.md), [01 — How delivery works](01-system-model.md), [02 — Signals](02-signals.md), [03 — Campaign structure](03-campaign-structure.md), [04 — Bidding and budget](04-bidding-budget.md)
**After this you can:**
- Run a readiness check on the account, the data connection and the catalog before spending anything.
- Launch a sales, GMV Max, lead generation or app campaign in the right order, knowing the reason for each setting.
- Get through the first 14 days and the learning phase without making changes that reset it.
- Run a weekly review, test creative one variable at a time, and raise spend in safe steps.

## 1. The idea in plain words

Imagine you are about to open a small shop and hire a very fast assistant to find customers for you. The assistant learns from what it sees. If you tell it every sale, it gets better at finding buyers. If you tell it nothing, or tell it the same sale twice, it learns the wrong lesson and spends your money on the wrong people.

That is why a good launch starts before the campaign exists. First you make sure the account is verified and that you, and any agency you work with, have the right access. Then you make sure the shop's sales, leads or app installs are actually reported back to TikTok. If you sell products, you also check that the product list is connected and readable. Only then do you build the campaign.

Each type of campaign has its own order of steps. A web sales campaign needs a goal, enough creative and a value on each purchase. A shop campaign built around a return target needs you to understand which orders it counts. A lead campaign needs a form and a place for the leads to go. An app campaign needs a measurement partner and, on iPhones, a plan for Apple's privacy rules.

After launch comes the hard part for most beginners, which is waiting. The first days are a learning period. Results swing, and the temptation to fix things is strong. Most of the recipes say the same thing in different words: leave it alone, change one thing at a time, and write down what you changed.

Once a campaign is stable, you check it on a schedule instead of whenever you feel anxious. You read the same report each week, test new creative against old creative one change at a time, and raise the budget in small steps.

You should care because most expensive mistakes are not clever mistakes. They are skipped checks, double-counted purchases, edits made too early and budgets raised too fast. A recipe that gives each step its reason, and points to the module that explains it, lets you follow it and also know when to depart from it.

### Key terms used in this module

- [**playbook**](14-glossary.md#playbook): A recipe you can follow in order. Precisely, a fixed, ordered list of steps for one goal, where each step comes with its reason and the module that explains the mechanism. [I]
- [**readiness check**](14-glossary.md#readiness-check): The checklist you finish before spending. Precisely, the first playbook, covering account, signal and catalog readiness; every later playbook assumes it is done. [I]
- [**Business Center**](14-glossary.md#business-center): The box that holds everything you advertise with. Precisely, the TikTok container that owns your ad accounts, pixels, catalogs and TikTok accounts and controls who can use them. [M]
- [**business verification**](14-glossary.md#business-verification): Proof that the business is real. Precisely, TikTok's check of the business behind the account, required once spend on a Business Center or Ads Manager account reaches a threshold the help pages do not state. [M]
- [**TikTok Pixel**](14-glossary.md#tiktok-pixel): A snippet on your website that reports what visitors do. Precisely, code that sends events such as page views, add to cart and purchase from the visitor's browser to TikTok. [M]
- [**Events API**](14-glossary.md#events-api): The same reporting, sent from your server instead of the browser. Precisely, a server-to-server connection (EAPI) that does not depend on the visitor's browser. [M]
- [**event deduplication**](14-glossary.md#event-deduplication): Making sure one purchase is not counted twice. Precisely, the step that links a browser event and a server event describing the same action, so that using Pixel and Events API together does not inflate conversions. [I]
- [**Advanced Matching**](14-glossary.md#advanced-matching): Sending customer details, such as a hashed email, so TikTok can match an event to a user more often. Precisely, a setting TikTok recommends in both manual and automatic form, for the Pixel and the Events API. [M]
- [**catalog**](14-glossary.md#catalog): Your product list. Precisely, the names, prices, images and links TikTok uses to build product ads; it must be owned by the same Business Center account as the pixel or app. [M]
- [**Smart+ Web campaign**](14-glossary.md#smart-plus-web-campaign): A website sales campaign where TikTok automates more of the delivery decisions. Precisely, the Sales objective with Website as destination, supporting Value, Conversion, Landing Page View and Click goals. [M]
- [**placement**](14-glossary.md#placement): Where an ad shows up. Precisely, the surface of delivery, for example TikTok, Pangle, Search or Lemon8 in available markets. [M]
- [**Spark Ads**](14-glossary.md#spark-ads): Ads built from a real post. Precisely, ads that boost a post from a TikTok account (yours or a creator's); in Smart+ Web they cannot be mixed with non-Spark ads. [M]
- [**Conversion**](14-glossary.md#conversion-optimization): Asking the system for the most completed actions. Precisely, optimization toward people likely to complete the chosen event, such as Complete Payment, at the lowest cost it can find. [M]
- [**Value-Based Optimization**](14-glossary.md#value-based-optimization): Asking the system for the most revenue, not the most orders. Precisely, optimization (VBO) that needs a purchase event with a numeric value and valid currency. [M]
- [**ROAS**](14-glossary.md#roas): How much revenue each unit of spend brings back. Precisely, return on ad spend: revenue divided by ad cost. [I]
- [**GMV Max**](14-glossary.md#gmv-max): TikTok's automated campaign type for Shop sellers. Precisely, a campaign built around an ROI target, in Product and LIVE forms, that counts organic and affiliate orders for the advertised products too. [M]
- [**lead generation**](14-glossary.md#lead-generation): A campaign that collects contact details instead of sales. Precisely, a campaign that can optimize for Website, Instant Form, TikTok Direct Messages or Instant Messaging Apps. [M]
- [**Instant Form**](14-glossary.md#instant-form): A form that opens inside TikTok. Precisely, a form the person fills in without leaving the app; once published its questions cannot be edited and it cannot be deleted. [M]
- [**CRM**](14-glossary.md#crm): Where your team keeps and follows up leads. Precisely, a customer relationship management system, connected so that new form leads are pushed in automatically. [I]
- [**app campaign**](14-glossary.md#app-promotion): A campaign that promotes a mobile app. Precisely, a campaign using Mobile App Install, App Event Optimization or Value-Based Optimization. [M]
- [**mobile measurement partner**](14-glossary.md#mmp): An outside company that counts installs and in-app actions for you. Precisely, an MMP, a third party connected to the app that reports attribution to TikTok. [M]
- [**SKAN**](14-glossary.md#skan): Apple's privacy-limited way of crediting installs. Precisely, SKAdNetwork; version 4.0 has three attribution windows (0-2, 3-7 and 8-35 days) and a 6-bit conversion value. [M]
- [**learning phase**](14-glossary.md#learning-phase): The early period when the system is still working out whom to show ads to. Precisely, the period for a new or significantly changed ad group in which results swing; about 50 conversions is the main sign of having passed it. [M]
- [**weekly review**](14-glossary.md#weekly-review): The same check on the same day each week. Precisely, a fixed checklist reading the same reports in the same order, so decisions rest on comparable numbers. [I]
- [**creative fatigue**](14-glossary.md#creative-fatigue): An ad wearing out. Precisely, a decline in results because the same audience has seen the ad too often. [I]
- [**split test**](14-glossary.md#split-test): A fair comparison of two versions. Precisely, versions run against each other on separate, non-overlapping audiences, testing one variable only. [I]
- [**scaling**](14-glossary.md#scaling): Spending more while keeping cost per result acceptable. Precisely, raising spend in limited steps, since each increase can send a campaign back into learning or raise cost. [I]

## 2. Mechanics

### 2.1 Before spending: account, signal and catalog readiness

A [**playbook**](14-glossary.md#playbook) is a fixed, ordered list of steps for reaching one goal (for example "launch a sales campaign"), where every step comes with the reason for it and the module that explains the underlying mechanism. A [**readiness check**](14-glossary.md#readiness-check) is the first playbook of all: a checklist you complete before you spend any money, so that the campaign has an account that is allowed to run, a data feed that tells the system what happened, and (for shops) a product list the system can read. Each later playbook in this module assumes the readiness check is done.

The reasoning is simple. TikTok's ad system learns from the events you report (a purchase, a lead, an app install). If the events never arrive, or arrive twice, or arrive without a value, the system optimizes on bad information. If the account is not verified or the assets are owned by the wrong Business Center, the campaign may not be able to run or to receive protections. Fixing these after money is spent costs more than fixing them first.

#### Step 1: Account and business verification

A [**Business Center**](14-glossary.md#business-center) is the TikTok container that owns your ad accounts, pixels, catalogs and TikTok accounts and controls who can use them. [**Business verification**](14-glossary.md#business-verification) is TikTok's check that the business behind the account is real. It becomes required once ad spend on a Business Center or Ads Manager account reaches a set threshold [M]. The help pages consulted do not state the threshold amount.

Two routes lead to a Verified Business Account: complete business verification through Web or Mobile Business Suite, or link your account to a verified Business Center [M]. An Organization Account created inside a Business Center is approved for business verification without further documents, but only when the Business Center itself has already completed verification covering company details and the legal representative's information [M]. The option to create an organization-owned TikTok account likewise needs a Business Center that has passed verification [M]. Where you hold several certificates and work with a partner Business Center, several verification certificates can be shared in one action [M].

For sellers who will use GMV Pay (TikTok's payment feature for Shop advertising), verification must be consistent across the Shop, the Business Center and the ad account [M].

Decision this drives: do verification first, because later steps (organization accounts, GMV Pay) depend on it.

Common mistake: verifying the Business Center but running the Shop under a differently verified entity, which breaks the consistency GMV Pay requires [I].

Sources: F1, F2, F5, F19, F20, F22, F24

#### Step 2: Ownership and access rights

The catalog and the pixel (or app) that you connect must be owned by the same Business Center account [M]. A partner (an agency) can be given access to your Business Center to share catalog and pixel or app access [M]. If an agency sets up an e-commerce platform integration for you, the agency must use TikTok Business Center and needs Admin rights on the connected ad account, catalog and pixel; the help pages state this for Wix, Cafe24, Haravan and VTEX alike [M]. Business Center pixel permissions can also be assigned per pixel, with separate switches for editing the pixel and for using it in ad delivery [M] (one video walkthrough describes this; see the hypotheses block).

Decision this drives: before an agency starts work, give Admin rights on the three assets, or the integration cannot finish.

Sources: F25, F27, F28, F34, F36, F38

#### Step 3: Data connection (Pixel and Events API)

The [**TikTok Pixel**](14-glossary.md#tiktok-pixel) is a snippet of code on your website that sends events (page views, add to cart, purchase) from the visitor's browser to TikTok. The [**Events API**](14-glossary.md#events-api) (EAPI) sends the same kind of events from your own server to TikTok instead. A browser can lose events (ad blockers, privacy settings, closed tabs); a server connection does not depend on the browser, so having both is more complete [I].

What the platform says, as of December 2026:

- Sending events from both the browser (Pixel) and the server (Events API) is the option that maximizes the number of events sent [M]. TikTok recommends using both for a more reliable connection, and recommends the Events API as a second channel next to the existing pixel [M].
- When you create a web pixel, choose the TikTok Pixel + Events API option [M]. The Google Tag Manager setup in Events Manager configures both by default [M]. On Haravan, the Events API is included and switched on during pixel setup [M].
- Pixel or Events API setup is a prerequisite for the Web Conversions objective in Ads Manager [M]. Smart+ Web campaigns also need both, and catalog adoption is recommended for web ads [M]. Travel Ads need the pixel and/or Events API to send at least three standard events [M].
- Pixel and Events API versions update automatically and need no action from you; this is stated for Haravan and Cafe24 integrations [M].
- Standard events (the fixed list of named events such as Complete Payment) work with both the Events API and the Pixel [M].
- Shopify and Salesforce Commerce Cloud are among the platforms with a supported integration; the Salesforce setup can create or link your TikTok For Business account, Ads Manager and Business Center, install the Pixel and Events API, and sync your catalog [M].
- The Events API access token (a secret key that proves requests come from you) is found in the Settings tab of the pixel, at the bottom under Events API [M].

[**Event deduplication**](14-glossary.md#event-deduplication) is the step that stops one real purchase being counted twice when both the browser and the server report it. If both channels send the same event and nothing links them, TikTok sees two purchases where one happened, so reported conversions, cost per result and the signal the system learns from are all distorted [I]. TikTok recommends using Pixel and Events API together with deduplication for web conversions [M]. Setting up both needs extra time to configure deduplication [M]. Deduplication is not needed when the Pixel and the Events API send different events with no overlap [M]. The field that links the two copies is the `event_id`: send the same value from the browser and the server for the same action, with the same event name and event source ID [M]. TikTok's developer page says the first copy received is kept, a later copy within 48 hours is discarded, and a copy arriving within 5 minutes is merged into the first (the Help Center page as rendered words the window differently, and TikTok may serve a second version of it; why: [02-signals, 2.7](02-signals.md)) [M].

[**Advanced Matching**](14-glossary.md#advanced-matching) means sending customer details (such as a hashed email) with an event so TikTok can match the event to a TikTok user more often. TikTok recommends both manual and automatic Advanced Matching, for the Pixel and the Events API [M]. First-party cookies can be passed through a dual Pixel and Events API setup to improve matching [M]. The Enhanced data-sharing level uses the Pixel, the Events API and Advanced Matching [M].

Decision this drives: choose "Pixel + Events API", plan the deduplication work, and only then build the campaign.

Common mistake: switching on both channels for the same events with no deduplication [I].

Sources: F3, F4, F6, F7, F8, F9, F12, F13, F14, F15, F16, F17, F18, F21, F23, F29, F31, F33, F35, F37, F40, F41, F42, F408, F409, F410, F411, F412

#### Step 4: Catalog readiness

A [**catalog**](14-glossary.md#catalog) is the product list (names, prices, images, links) that TikTok uses to build product ads. Before creating catalog listing ads, connect your Pixel to your Catalog in Catalog Manager inside Business Center [M]. For catalog listing ads the optimization event is Complete Payment [M]. If catalog match rates are low, the first thing to check is that catalog and pixel (or app) sit in the same Business Center account [M]. For app retargeting with catalog ads, the iOS and Android app_id must be ready through the Events API or a mobile measurement partner before setup [M].

Sources: F10, F11, F27, F211

#### Step 5: Other signal notes

Custom conversions (conversions you define yourself from events or page rules) can be shared between accounts only for web events from the Pixel, Events API or Image Pixel, not for app events [M]. Add to Cart intent events are measured through the Pixel, the web Events API, or a mobile measurement partner for apps [M]. A Search Ads web-conversion goal can be tracked through the Pixel, the Events API, or an instant page without a pixel [M]. Custom code with the Pixel and Events API is described as the recommended way to set up web events [M]; partner integrations exist so that you need not write that code yourself [I].

Sources: F26, F30, F32, F39

### 2.2 Launching a Smart+ Web sales campaign

A [**Smart+ Web campaign**](14-glossary.md#smart-plus-web-campaign) is TikTok's automated campaign type for driving sales on a website: you supply the goal, budget and creative assets, and the system handles more of the delivery decisions itself. This playbook lists the setup steps in order, with the reason for each setting. It assumes the readiness check in 2.1 is complete.

#### Step 1: Choose the objective and destination
To create a Smart+ Web campaign, choose the Sales objective and select Website as the Sales destination [M]. The destination matters because it tells the system which events to watch: a website sale is reported by the Pixel and Events API, an app sale by an app measurement setup (see 2.5) [I].

#### Step 2: Understand what the campaign can and cannot do
| Setting | What the platform says |
|---|---|
| Placements | TikTok, TikTok Pangle (in available markets), Search and Lemon8 (in available markets) [M] |
| Optimization goals | Value, Conversion, Landing Page View, Click [M] |
| Bidding strategies | All bidding strategies are supported [M] |
| Targeting | Location, language and audience exclusion; gender targeting only for some advertisers [M] |
| Ad types | Spark ads and non-Spark ads cannot be mixed in one campaign [M] |
| Suggested bid | Not supported at this time [M] |

[**Placement**](14-glossary.md#placement) means the surface where an ad appears. [**Spark Ads**](14-glossary.md#spark-ads) are ads that boost a post from a TikTok account (yours or a creator's) instead of an ad made only for advertising. The practical consequence of the no-mixing rule is that you decide on one type before uploading assets [I].

Sources: F61, F62, F63, F64, F65, F66

#### Step 3: Pick the optimization goal (Conversion or Value)
[**Conversion**](14-glossary.md#conversion-optimization) optimization asks the system to find people likely to complete the chosen event (for a shop, Complete Payment) at the lowest cost it can. [**Value-Based Optimization**](14-glossary.md#value-based-optimization) (VBO) asks it to find people likely to bring the most revenue, not the most orders. Web VBO optimizes toward complete payment events [M]. Use VBO when you judge the campaign by [**ROAS**](14-glossary.md#roas) (return on ad spend: revenue divided by ad cost; for example, 3,000 of revenue on 1,000 of spend is a ROAS of 3.0 [I]) [M].

Requirements for VBO to work:
1. Send the Complete Payment event with a value parameter [M]. The value must be a number, and it is required for ROAS and Value-Based Optimization [M].
2. Purchase postbacks must carry valid revenue and currency [M].
3. Product parameters sent with the pixel can unlock VBO and add ROAS to reporting; the help pages say this for Adobe Commerce, Haravan and Shoplazza integrations [M].
4. If you use the Events API Gateway, it supports In-feed and Spark Ads placements for Conversions and Web VBO objectives [M].

Why the value parameter is mandatory: without a number on each purchase, the system cannot tell a small order from a large one, so it has nothing to optimize toward [I].

Evidence from the platform's own case material (2022, a one-week test by a personalized skincare start-up using Highest Value bidding): 17% cheaper cost per acquisition (CPA, cost to get one conversion) and 35% higher ROAS than a Conversion-objective campaign [M]. This is one advertiser's result from 2022; it shows the direction of the effect, not what your account will get [I].

Bidding limits that affect the choice: Stabilized CPA Delivery does not support Click optimization or VBO [M], and Hybrid Bidding does not currently support TikTok Shop or VBO [M]. For Smart Performance Campaigns, the platform says to use VBO when you measure against ROAS [M].

Common mistakes: sending a purchase event without a value or currency; choosing VBO and then pausing the campaign (see step 5).

Sources: F51, F52, F59, F63, F67, F70, F71, F72, F73, F82, F83, F84, F86, F57

#### Step 4: Set bids and creatives
Add at least 6 creative assets when you create the campaign [M]. More assets give the automated system more combinations to test and more material to rotate when one tires (see 2.8) [I]. If you use Target CPA or Minimum ROAS bidding, the platform says to follow its separate bid recommendations [M]; the recommendation figures themselves are not in the material consulted. For VBO, one platform page says a relatively low ROAS bid helps the ad group pass the learning phase faster [M] (the learning phase is defined in 2.6).

Smart+ creative enhancements (automatic edits to your assets) are reached through a drawer that requires a Smart+ Lead, Smart+ Web or Smart+ App campaign first [M].

Sources: F76, F78, F81, F278

#### Step 5: Run it long enough and do not pause it
Run a Smart+ Web campaign for at least 7 days [M], and let VBO campaigns run at least seven days before judging results [M]. Pausing a VBO campaign for more than 24 hours sends it back to the learning phase when it restarts [M]. The reason is that the system has built up a model of who converts; a long pause makes that model stale [I]. Use split testing to measure the lift of Smart+ Web against your current setup [M] (see 2.8).

Value-based optimization for apps has its own rules, covered in 2.5.

Sources: F53, F54, F75, F77

### 2.3 Launching a GMV Max campaign

[**GMV Max**](14-glossary.md#gmv-max) is TikTok's automated campaign type for TikTok Shop sellers. GMV (gross merchandise value) is the total value of orders. You set a return-on-investment (ROI) target (revenue divided by ad cost), and the campaign is built around reaching it [I]. The help pages name two forms: **Product GMV Max**, which advertises products, and **LIVE GMV Max**, which is the livestream form [M]. This playbook covers the steps from the Seller Center link to the first review.

#### Step 1: Check where you can run it
| Surface | Markets where Product GMV Max is currently available (as of December 2026) |
|---|---|
| TikTok Ads Manager | Indonesia, Malaysia, the Philippines, Thailand, Vietnam, Singapore, United States [M] |
| Seller Center | United States, United Kingdom, Indonesia, Malaysia, the Philippines, Thailand, Vietnam, Singapore [M] |

Both lists are true for their own surface: the United Kingdom appears only for Seller Center [M]. Several add-ons are limited to some advertisers or markets: affiliate cost optimization (some advertisers using Product GMV Max in the US and Southeast Asia), auto-generated images (selected sellers), auto-generated videos (some advertisers), SNS Optimization Mode (selected US advertisers, newly created Product GMV Max campaigns only), and Growth autopilot (some advertisers in selected markets) [M].

Sources: F87, F89, F90, F100, F116, F120, F121

#### Step 2: Create the campaign and set the objective
Product GMV Max can be created in Seller Center or in TikTok Ads Manager [M]. To use affiliate cost optimization, create a new campaign and choose Product GMV Max as the campaign type [M]. To use Maximize Net Sales (a goal that optimizes toward net sales), choose Product GMV Max or LIVE GMV Max as the campaign type [M]. Maximize Net Sales does not need a daily budget or ROI protection settings; you set only the ROI target [M].

The step-by-step screens for linking a Shop to the ad account and creating the campaign are not described in the material consulted; see "What is not known".

Sources: F88, F94, F127, F121, F120

#### Step 3: Understand attribution before you read results
All orders for the advertised products, including organic and affiliate orders, are attributed to Product GMV Max [M]. That means GMV Max reports more orders than a paid-only view would [I]. Product GMV Max, Video Shopping Ads (VSA) and Product Shopping Ads (PSA) use different attribution, so their metrics should not be compared directly [M]. VSA and PSA count only paid performance, while Product GMV Max also counts organic GMV [M].

Worked example [I]: a product sells 100 orders in a day; 40 come from the ad itself and 60 from organic videos and affiliate posts. A paid-only report shows 40, GMV Max reports 100. Comparing 100 against another campaign's 40 would be unfair.

Interaction with other ad types: a Video Shopping Ad is paused if any of its products is in an active Product GMV Max campaign [M], and a creative asset is paused when its Shop publishes an active Product GMV Max campaign [M]. Plan the switch before launching, so you do not lose delivery you meant to keep [I].

Sources: F103, F117, F119, F122, F124

#### Step 4: Set the ROI target, protection and optional features
Use ROI achievement as the key indicator of Product GMV Max performance [M].

**ROI protection** is a TikTok incentive: when performance on an eligible day falls below the protection threshold, TikTok gives ad credit [M]. The conditions are strict:

| Condition | Rule |
|---|---|
| Minimum volume | More than 20 daily orders [M] |
| Raising the target (Product GMV Max) | Raising Target ROI manually, or lowering it more than once in a day, makes that day ineligible [M] |
| Live GMV Max | Manually adjusting Target ROI more than 2 times makes that day ineligible [M] |
| Pausing or deleting | Makes that day ineligible [M] |
| Product edits | Days on which campaign products are edited are not covered [M] |
| Viewer boost | The LIVE viewer boost budget is not covered, and Viewer Boost is not eligible [M] |
| New campaigns | A newly created campaign meeting the conditions is covered for its creation day, even before 24 hours [M] |
| Credit scope | Calculated per campaign, for the whole life of the campaign [M] |

Run GMV Max for at least a full day to get the most benefit from ROI protection [M]. The decision this drives: once the campaign is live, do not change the target repeatedly, edit products or pause it on days you want protection [I].

**Growth autopilot** (limited availability) is a Product GMV Max feature that optimizes product sales over a 7-day cycle; it supports product-level campaigns and not livestream campaigns [M]. Setup needs a 7-day ROI target, a 7-day budget and a Growth Investment tier chosen from the options offered [M]. The platform's example setup is a 7-day budget of 1,500, a Growth Investment of 100 and a 7-day ROI target of 5 [M]. Its ROI protection applies only when stability conditions are met and the final 7-day ROI is below the threshold [M], for eligible 7-day cycles [M]. The meaning of the Growth Investment tiers is not explained in the material consulted.

**Promotion days** is switched on when creating a LIVE GMV Max or Product GMV Max campaign in Seller Center, and works for both [M].

**Max Delivery** can be turned on for LIVE GMV Max campaigns or for individual products in a Product GMV Max campaign [M]. For Product GMV Max it is set per product (in Seller Center or TikTok Ads Manager, for products in an active campaign, and can be turned on again while the campaign stays active), whereas LIVE GMV Max applies it at campaign level [M].

Sources: F93, F94, F95, F96, F97, F98, F99, F100, F101, F102, F104, F105, F106, F107, F108, F109, F110, F111, F112, F113, F114, F118, F123, F128, F129, F130, F131

#### Step 5: Add creatives and tools
Creative exploration metrics and recommendations are currently available only in Product GMV Max [M]. Video Revenue and Orders per creative asset can be seen in Seller Center Data Compass [M]. All reporting metrics in Shop Creative Hub come only from Product GMV Max campaigns [M]. Bulk creative exclusion filters can exclude up to 200 videos from paid traffic in an autoselect-video Product GMV Max campaign [M]. Campaign Health labels are available only for active Product GMV Max and LIVE GMV Max campaigns [M].

Sources: F91, F92, F115, F125, F126

#### Step 6: First review
Judge the campaign by ROI achievement [M] against the target, not by comparison with VSA or PSA [M]. Check the Campaign Health label once the campaign is active [M]. Avoid the actions that void ROI protection (see step 4) during the review [I]. The recommended length of the first review window is not stated for GMV Max; use the learning guidance in 2.6 [I].

Sources: F92, F122, F123

### 2.4 Launching a lead generation campaign

A [**lead generation campaign**](14-glossary.md#lead-generation) collects contact details from interested people (leads) instead of sales. An [**Instant Form**](14-glossary.md#instant-form) is a form that opens inside TikTok so the person does not have to leave the app. A [**CRM**](14-glossary.md#crm) (customer relationship management system) is the tool where your team stores and follows up leads. This playbook goes from the form to the loop that sends leads into your CRM.

#### Step 1: Choose where the lead is collected
Lead Generation campaigns can optimize for Website, Instant Form, TikTok Direct Messages or Instant Messaging Apps [M]. The "optimization location" is where the conversion happens, and it decides which signal the system learns from [I]. For a lead generation campaign using an Instant Form, set the ad group's Optimization Location to Instant Form [M]; this is set at ad group level [M]. With an Instant Form, the goal is Form submissions and no pixel event is needed [M]; the optimization goal defaults to Form submission at the Instant Form location [M].

If you choose Website, the pixel/Events API from 2.1 is the signal source [I]. Smart+ Automotive Ads offer either Website or Instant Form as destination [M].

Sources: F147, F148, F151, F157, F158, F179

#### Step 2: Build the Instant Form
Two routes:
1. During campaign creation: select Instant Form as the Optimization Location at ad group level [M]. This is also how a Card form [M] or a rich content form [M] is created during setup.
2. From the Tools tab: go to Tools, choose Instant Page, click Create and select the Instant Form tab [M].

A form can be created without a live campaign [M]. To add gated content (content shown after the form is submitted), open the Final Page tab in the Instant Form Editor [M].

Rules to plan around:
- An Instant Form cannot be deleted once created [M].
- A form can be replaced or edited any time before it is published [M].
- A published form's content (questions, text) cannot be edited, so a new form is needed to change them [M]. Only the form name can be edited, in draft or published status, and ads show the new name after renaming [M].
- One help page (the lead generation FAQ) says edits to a live form must be resubmitted and reviewed [M], which does not match the pages above. The platform's pages disagree here; the safe plan is to treat a published form as final and replace it [I].
- Replacing a form on one ad creative does not change other ads; each must be replaced one by one [M]. Each form has its own page ID, so replacing it changes the campaign's page ID [M].
- Form reviews can take up to 24 hours during standard operating hours [M]. Build and submit the form before the planned launch date [I].

AI-generated forms (AIGC): in a Lead Generation campaign, select Instant form + Website or Instant Form as optimization locations to convert a website form [M]. After you enter a website URL, TikTok generates an Instant Form from it using AI [M]. Existing Instant Form users get their most recent form from the past 90 days attached automatically [M]. Converting a form to a direct message (DM) chat template needs Instant form and TikTok direct message as optimization locations [M]. New DM users with form history get a DM template made from their last used form, with Multiple Choice Questions moved into the chat flow [M]. To avoid that template, click Convert from form and choose a different form [M]. In end-to-end AIGC, TikTok builds the form from the website and then a DM chat flow from the form [M]. Check every generated question before launch, because the form cannot be edited once published [I].

Sources: F137, F138, F139, F140, F141, F142, F143, F150, F151, F152, F153, F154, F155, F156, F165, F171, F174, F175, F176, F177, F178, F180, F181, F182

#### Step 3: Connect the CRM loop
Before connecting any CRM or marketing tool, at least one Instant Form must exist in TikTok Ads Manager. The help pages state this for HubSpot, Salesforce Marketing Cloud, Salesforce Sales Cloud, Constant Contact, Klaviyo, Make and LeadsBridge [M]. Once saved, new leads from the form are automatically pushed to the connected Mailchimp audience [M]. You can edit the field mapping of an Instant Form CRM connection or delete it; deleting the connection disconnects the form and you stop receiving its leads [M]. A form created without a live campaign can be connected before launch [M].

Why it matters: a lead that waits in a download file goes cold, and without a CRM link you cannot report back which leads became customers [I].

Sources: F159, F160, F161, F162, F163, F164, F165, F166, F167, F168, F171, F173

#### Step 4: Send quality signals back (optional)
Lead quality optimization suits advertisers with longer sales funnels, several trackable events and a goal of deeper funnel conversions, and the platform says it does not guarantee results [M]. CRM signal postback (sending your CRM outcomes back to TikTok) accepts a .CSV file [M]. The help pages state multi-language signals in two ways: one says multi-language signals are accepted only for CRM signal postback, another says CRM signal postback accepts only multi-language signals [M]. Which of these is the intended reading is not settled by the material consulted.

Sources: F144, F145, F169, F170, F172

#### Step 5: Read the results
On the Instant form tab, use Custom Columns to choose which Instant Form metrics to display [M]. Lead Generation campaigns using a TikTok Instant Form or a Website form qualify for the new-advertiser rebate offer [M]; check its terms in Ads Manager.

Sources: F146, F149

### 2.5 Launching an app campaign

An [**app campaign**](14-glossary.md#app-promotion) promotes a mobile app. App campaigns can use Mobile App Install (MAI), App Event Optimization (AEO) or Value-Based Optimization (VBO) [M]. This playbook goes from app registration to the first optimization.

#### Step 1: Register the app and connect measurement
A [**mobile measurement partner**](14-glossary.md#mmp) (MMP) is a third-party company that records installs and in-app actions and reports them to TikTok. Measuring app attribution requires an app created in Events Manager and connected to an MMP [M]. App marketers are recommended to track performance with an MMP [M], although the Mobile Measurement Partner field in Events Manager is optional [M]. Connect your MMP to Ads Manager and pass back all relevant events [M]. The app must be configured with a supported MMP before Instant Page events can be measured [M].

The **TikTok App ID** is the identifier TikTok issues for your app:
1. Only Admins of the TikTok ad account can generate it [M].
2. Verification of the TikTok App ID is required for MMP, SDK and Events API connections [M].
3. The MMP dashboard has one TikTok App ID box per operating system; enter the iOS ID for the iOS app and the Android ID for the Android app [M].
4. The TikTok App ID must match your app ID or the SDK will not initialize [M].
5. For Events API 2.0 it is the event_source_id for app events, and a request is rejected if the App ID and app ID or access token do not match [M].
6. The Events API (eAPI) connection currently supports only one TikTok App ID [M].

Using the TikTok App Events SDK (software kit inside the app) for Android and iOS requires a TikTok ad account and a TikTok App ID [M]. Before switching MMP, finish the app setup in the new MMP, including App ID configuration and event setup [M]. App ownership must be verified with your App ID before turning on unattributed events [M]; unattributed events can then build App Activity custom audiences for App Retargeting campaigns [M]. For Video Shopping Ads (Catalog), three postback events must be added to the MMP [M].

Sources: F197, F198, F212, F213, F214, F215, F216, F217, F218, F219, F220, F221, F224, F225, F231, F232, F234, F236

#### Step 2: Choose the optimization goal
| Goal | What it does |
|---|---|
| Mobile App Install (MAI) | Optimizes for installs [M] |
| App Event Optimization (AEO) | Finds people likely to trigger valuable in-app events, such as Purchase or Achieve Level, not just installs [M] |
| Value-Based Optimization (VBO) | Optimizes toward purchase value; see below |

AEO unlocks automatically once the advertiser reaches a threshold of at least 1 corresponding SKAN event at the TikTok App ID level [M]; events stay unlocked once the threshold of one event at App ID level is reached [M]. The page on requirements for AEO lists 26 in-app events [M]. Custom events can only be used in AEO campaigns [M]. For install campaigns, the platform advises using AEO with the bid equal to target CPA [M]. AEO has two bid strategies: Target Cost per Result and Maximum Results [M].

Dedicated-campaign installs with In-App Event Optimization are available only on TikTok Ad Network single placement; with autoplacement, traffic goes to TikTok [M]. Add sufficient budget to such campaigns to minimize the effect of null conversion values in SKAN postbacks [M]. EDR (estimated delivery results) does not currently support AEO or Value Optimization ad groups [M]. App Profile Pages support two goals: Install and In-app event [M]. Instant Pages are not available for App promotion ad group types [M]. A Playable campaign can use MAI, AEO or VBO at ad group level [M]. Loan Approval is available for App promotion campaigns using the in-app event goal [M]. O2O Catalog is meant only for App Promotion campaigns [M]. App retargeting ads can be published with the App promotion objective [M].

Sources: F190, F192, F193, F195, F196, F199, F200, F204, F205, F206, F207, F208, F209, F210, F222, F223, F233

#### Step 3: VBO for apps
VBO for apps works for an app custom conversion only when based on the Purchase event [M]. It needs Purchase postbacks with valid revenue and currency [M]. The help pages disagree on availability. The page on available optimization objectives says app VBO is generally available on Android only and needs a threshold of Purchase events; the page on value-based optimization for apps says it is available for Android and iOS app campaigns using the app promotion objective [M]. Check your own Ads Manager.

Related options: Day 7 tROAS optimizes over longer post-install windows [M]; IAA (in-app ads) Value Based Optimization needs TikTok SDK integration [M]; CPP (Custom Product Pages) with app promotion supports Lowest Cost, Cost Cap and Highest Value bidding [M]; Growth Max Mini Games support Highest Value and Target ROAS in-app [M], with in-app advertising Day 0 optimization only toward ad revenue ROAS [M], and the IAP Day 0 type supports Target ROAS or Highest Value [M].

Results the platform published (2022): in an Indonesian finance test, the VBO campaign had 72% higher ROAS than the AEO campaign [M]; a gaming brand scaling across several countries saw 129% higher value per purchase with VBO than with AEO, after also testing Minimum ROAS bidding [M]. These are single-advertiser cases [I].

Sources: F56, F58, F60, F68, F69, F74, F79, F80, F83, F85, F187, F188

#### Step 4: iOS and SKAN
[**SKAN**](14-glossary.md#skan) (SKAdNetwork) is Apple's privacy framework for attributing installs on iOS. SKAN 4.0 has three attribution windows: 0-2 days, 3-7 days and 8-35 days, reporting up to 35 days [M]. The fine-grained conversion value is 6 bits with 64 combinations (2 to the power 6 [I]) and remains available [M].

Transition steps: confirm eligibility (needs a SKAN 4.0 schema and depends on your MMP) [M]; confirm with your MMP that the SDK version is SKAN 4.0 ready and upgrade if not [M]; select Upgrade to SKAN 4.0 in Events Manager [M]. No new ad account is needed, since the change applies at app level [M]. Expect a 4-5 day transition with volatility [M]. The three postbacks do not arrive at once [M]. Avoid budget changes for a full week and keep a steady budget similar to before [M].

Sources: F189, F191, F201, F202, F203, F226, F227, F228, F229, F230, F235

#### Step 5: First optimization
Pass all relevant events to Ads Manager [M], start on the goal that matches your event volume, and apply the 2.6 rules. Confirm which goal the account has unlocked before choosing [I].

Sources: F198, F208

### 2.6 The first 14 days and the learning phase

The [**learning phase**](14-glossary.md#learning-phase) is the early period in which a new or significantly changed ad group is still collecting results to work out whom to show ads to. Results swing widely during it. Volatility usually starts to decline after about 25 campaign results or 7 days in the learning phase [M]. Conversions campaigns often fluctuate before passing it, which may cause high CPM (cost per thousand impressions) [M].

The platform's help pages do not publish a day-by-day 14-day plan. The plan below is assembled from its separate rules and is marked as such [I].

#### What counts as having passed
| Signal | Source statement |
|---|---|
| About 50 conversions in 7 days | The main sign that an ad group has passed the learning phase [M]; a Smart Performance Campaign needs 50 conversions to pass without adjustments [M]; auction ads get a full 7 days to reach 50 before judging [M] |
| 50 installs or 20 deeper-funnel results | A CBO campaign (learning at campaign level); another 50 or 20 after each campaign adjustment [M] |
| Over 20 conversions in the first week | A Search Ads web conversion campaign [M] |
| 25 conversions | Aim for it as fast as possible in a flight shorter than 7 days [M] |
| About 40 conversions per TikTok Shop | One page says it takes about 40 conversions per TikTok Shop to exit the learning phase, for LIVE shopping ads; it is not the 40% budget step [M] |
| 25 results or 7 days | Volatility usually starts to decline [M] |
| About 5 days | Search ads learning phase length; avoid significant changes to a search campaign during it [M] |

Different campaign types therefore use different thresholds. Use the figure for your campaign type, and where none is given, use 50 conversions as a working number [I].

**One statement of the learning-phase thresholds (checked 2026-12-18; the statistics are on the [learning-phase statistics page](maths/learning-phase-stats.md)).** TikTok's pages give result counts by context and no single rule. About 50 conversions in 7 days is the figure for judging and passing in general conversion campaigns (the troubleshooting page, Smart Performance, Smart+ App "up to 50", app value-based optimization, the automotive page) [M]. For a CBO campaign, learning is defined at campaign level; the CBO FAQ page says to expect stable performance after 50 campaign results for Installs and 20 for deeper-funnel objectives, and to wait for another 50 or 20 conversions after each campaign adjustment, while the CBO page itself says to wait at least three days or at least 50 conversions before new adjustments; the two pages word it differently [M]. A Search Ads web conversion campaign aims for over 20 conversions in the first week [M]. About 25 campaign results or 7 days is where volatility usually starts to decline (the Learning Phase page, June 2026), and 25 conversions is the aim for flights shorter than 7 days [M]. About 40 conversions per TikTok Shop is the LIVE shopping figure, with a campaign budget of 40 times the historical average CPA (a page last updated March 2026, which says GMV Max is now the only supported TikTok Shop Ads campaign type, so it may be superseded) [M]; this is not the 40% budget step. The number 10 is stated as a conversion count once, in "enough budget to pass the Learning Phase and get 10 conversions"; the same page gives the budget to reach 50 conversions as 10 times the target CPA [M]. No page says one of these is the rule for every campaign type, and none of the pages read names a "Learning Limited" status; among the pages read, that label is found only on practitioner pages [I]. For a conversion campaign, 50 conversions in 7 days is the figure the most pages state, so use it as the planning figure when no page covers your type [I].

**One statement of the budget step sizes (checked 2026-12-18).** About Budget (July 2026): during learning raise the campaign budget by no more than 40% per adjustment, after learning no more than 30%, and no more often than every two days; it gives no limit for decreases [M]. Budget best practices (August 2026): in a conversion campaign optimized for conversion, no targeting, bid or budget change until it passes learning; after learning keep the budget within 50% of the previous budget; wait at least 2 days between changes [M]. Best practices for bidding strategies (August 2026): for Maximum Results, conversion events only, after learning, raise the ad group budget by at least 20% at a time, which is a minimum step and not a cap [M]. CBO budget adjustments: within 30% of the current daily budget [M]. Value-based optimization for web: within 50% per change [M]. The "at least 20%" (ad group budget, Maximum Results) and "no more than 30%" (campaign budget, About Budget) figures are for different budget levels and are not shown to conflict [I]. The 40% during learning against "no budget change until it passes", and the 30% against the 50% after learning, do differ and no page says which wins [I]. When unsure, use the smaller: no budget change in the first days of a conversion campaign, then no more than 30% per adjustment, no more often than every two days [I].

Sources: F413, F277, F276, F414, F415, F416, F417, F418, F271, F419, F420, F421, F422, F260, F423, F424, F267, F268, F425, F266, F426, F427, F428, F429, F430, F431, F432, F433, F434

Sources: F265, F271, F273, F274, F260, F276, F277

#### What to do and not do
Do not touch (the "first 7 days" rules differ slightly by page):

- Edits to ad settings in the first three days may affect whether the ad group passes [M]; changes during the first 7 days of the learning phase are not recommended for Smart+ Lead Generation [M]; edits to the bid, audience or creative in the first 7 days may affect Smart+ Web [M]. Before maintenance steps for a Smart+ App campaign, make sure it passed 7 days of the learning phase [M].
- Avoid negative adjustments during the learning phase [M], pausing campaigns or ad groups, edits that retrigger learning, and unreasonable budgets or creative volumes [M]. Pausing a GRO (gross revenue optimization) campaign for over 24 hours may send it back [M]. After a significant change, wait for the learning phase before further edits [M].
- Do not change the bid by more than 10% during the learning phase (stated for AEO bid strategies) [M]. The bid field for oCPC (optimized cost per click) learning phase must be left blank [M].
- Do not keep most ad groups in the learning phase at the same time; run an equal number of learning-phase and post-learning-phase ad groups on one account [M]. A very narrow audience may make ad groups struggle to exit and raise creative fatigue risk [M].

Budget changes (official ruling: About Budget page, July 2026): during the learning phase, raise the campaign budget by no more than 40% per adjustment; after exit, no more than 30%; adjust no more often than every two days [M]. Significant or sudden large increases may still send an ad group back into learning [M]. Another page, on budget best practices, says that after the learning phase you should keep the budget within 50% of the previous budget [M]; the pages differ and the 30% rule is the stricter one [I].

Worked example [I]: a campaign at 100 per day during learning. First raise: 100 x 1.40 = 140. Two days later, at most 140 x 1.40 = 196. After exit, at most 30%: 196 x 1.30 is about 255 on the first raise, then 255 x 1.30 is about 331 two days later.

If an ad group does not pass the learning phase: optimize the creative, broaden targeting or increase the bid [M]. A relatively low ROAS bid helps VBO pass faster [M]. After the learning phase, monitor CPA over three days [M].

Sources: F237, F238, F239, F255, F256, F257, F258, F259, F253, F254, F262, F263, F264, F266, F267, F268, F270, F272, F278, F279, F280, F261, F295

#### Bid protection while learning
Smart+ Bid Protection is a TikTok incentive program tied to Smart+ campaigns; the material consulted does not give the compensation amounts or formula. Facts as of December 2026: the incentive requires a Smart+ campaign and the Sales - Web objective [M]; it may not be available to every account for app installs and retargeting or for lead generation [M]. Full Lifecycle Bid Protection is the default, and only strategies it does not yet support use the Learning Phase version [M]. A status icon sits next to each ad group name, with a View history button for earlier updates [M]. For IAA tROAS, full-lifecycle protection needs the app bound to the TikTok SDK; for D0 without it only cold-start protection applies, and D7 campaigns cannot be created [M]. Compensation for IAA D0 and D7 tROAS is calculated at campaign level [M]. For IAA VBO Target ROAS, the latest SDK is required [M].

Sources: F240, F241, F242, F243, F244, F245, F246, F247, F248, F249, F250, F251, F252

#### Suggested 14-day sequence [I]
1. Day 0: launch with the readiness check done, enough assets (2.2), budget affordable for about 50 conversions in 7 days.
2. Days 1-7: no edits to bid, audience or creative; no pausing; only watch delivery and whether spend is happening.
3. Day 7: check conversions against the threshold in the table above.
4. Days 8-10: if passed, monitor CPA over three days before deciding anything.
5. Days 10-14: apply at most one change at a time, within the 30% budget rule, two days apart.

Sources: F260, F261, F264, F268, F276

### 2.7 Weekly review routine

A [**weekly review**](14-glossary.md#weekly-review) is a fixed checklist you run on the same day each week, reading the same reports in the same order, so that decisions rest on comparable numbers and not on whichever screen you opened last. The platform's pages describe the individual tools; the order below is assembled from them [I].

#### Build the tools once
1. **Custom report.** Open Custom reports from the Analytics menu at the top of TikTok Ads Manager [M]. Click Create report for a blank report, or use the dropdown arrow next to it and choose Start with a template [M]. Time ranges are yesterday, last 7 days, last 30 days or a custom date [M]. Choose Trend line in the Pivot table drop-down for a trend view [M]. Save with a name [M]. Export runs it immediately for download [M]. Use the Scheduled running button at top right to have it run automatically [M].
2. **Useful additions.** Add Custom Conversion Name or ID as a dimension to see each custom conversion separately [M]. For Landing Page View, create a report with Custom Columns, then Page Event, then Landing Page View; the metric can then be checked for all ad groups, not only those optimizing for it [M]. Instant Page metrics break out by Page ID or Component ID under Dimensions [M]. For search performance go to Dimensions, click Targeting, select Ad type and choose the custom report [M]. TopView and Top Feed breakdown: filter Buying type to TopReach and add Ad type as a dimension [M]. In TikTok One, custom reports let you add any metric to a video-level view [M]. A practitioner adds placement as a dimension so each placement gets its own row [P] (see evidence).
3. **Account Optimization Score.** It runs from 0% to 100% and shows how closely the account follows TikTok best practices [M]. It refreshes daily [M], appears on the Ads Manager dashboard or in the Recommendation center [M], and enrolled users get emails by default to the registered address [M]. TikTok client testing (Q2 to Q3 2024) linked a 10% score improvement to a 10% ROAS increase [M]; that is an association in the platform's own testing, not a guarantee [I].
4. **Ad Assistant Diagnosis** is listed as available for auction campaigns across all supported objectives [M].

#### The weekly checklist [I]
1. Open the saved custom report for the last 7 days; compare to the previous 7 [I].
2. Check which campaigns are still in the learning phase (2.6) and leave those untouched.
3. Read results by the metric that matches the objective: ROI achievement for GMV Max (2.3), CPA or ROAS for web (2.2), cost per lead and lead quality (2.4), cost per install or event (2.5).
4. Check the Account Optimization Score and Ad Assistant Diagnosis for flagged items.
5. Check creative age and fatigue (2.8): add a new creative to an ad group about once a week or when fatigue appears [M]; upload 2 to 5 more videos when raising budget or seeing fatigue [M]. Smart Creative is suggested as a hands-off way to manage fatigue [M] and pauses videos that show fatigue within the first 3-5 days, replacing them from a waiting list [M].
6. Check audience width: a very narrow audience may make ad groups struggle to exit learning and raise fatigue risk [M].
7. Decide at most one change per campaign; record it and the date (2.9).

Sources: F285, F286, F287, F288, F289, F290, F291, F292, F293, F294, F295, F296, F297, F298, F299, F300, F301, F302, F303, F304, F305, F306, F307, F308, F309, F310

### 2.8 Creative testing and refresh

[**Creative fatigue**](14-glossary.md#creative-fatigue) means an ad's results decline because the same audience has seen it too often. A [**split test**](14-glossary.md#split-test) runs two or more versions of one thing against each other on separate, non-overlapping audiences so that a difference in results can be traced to that thing [I].

#### Test plan (one variable)
1. **Choose one variable.** Each split test can test only one variable [M]. Test creative against creative with everything else equal; otherwise you cannot tell what caused the difference [I].
2. **Create the test.** Use the split test toggle when creating a campaign in Ads Manager [M]. Create split test and Campaign budget optimization are on/off toggles at campaign setup [M]. This toggle flow compares two ad groups (Create a Split Test page, January 2026) [M]. A separate flow, Experiment Manager, tests two campaigns: in the current Alpha it supports only campaign-level split testing (page last updated April 2026), you upload the Campaign IDs for Campaign A and Campaign B, both campaigns must be confirmed eligible before creating the test [M], and the estimated testing power must be sufficient before running it [M]. The About custom split testing page (January 2026) starts setup in the campaign list and says you can also view all split tests in Experiment Manager. [M] The pages do not say whether the Experiment manager Alpha flow (upload the Campaign IDs) is the same as the Custom option. [I] See [06](06-creative.md) section 2.10 and [10](10-measurement.md) section 2.7. Smart+ Traffic Campaigns support split testing through Experiment Manager and the Campaign List with a multi-variable test [M]. Targeting Split Test is available for App Promotion, Lead Generation and Sales campaigns [M].
3. **Do not change it mid-run.** Settings should not be changed after the test has started [M]; editing after it runs is generally not recommended because the system must relearn [M]. Start dates, durations and settings can be changed in Experiment Manager [M], which is meant for before the run [I].
4. **Read results.** Ongoing, recently completed and scheduled tests appear in Ads Manager, and all in Experiment Manager [M]. Experiment Manager results include both Smart+ split tests and custom split tests at campaign level [M].

Limitations: split tests cannot be used at campaign level with the Landing Page View goal [M]. An App Profile Page can be used in a campaign with a split test but cannot be the variable [M] (platform note dated March 2022). A campaign with split-test ad groups can be duplicated, but the copy is a normal campaign without the split test [M]; copying to Smart+ clears the split test [M]; an ad cannot be duplicated to or from a campaign running a split test [M].

Guidance on sample size: the platform's pages say only that the estimated testing power must be sufficient [M]; no minimum numbers are given in the material consulted. A case study recommends a split test to understand the effect of each placement [M].

Sources: F312, F317, F323, F326, F327, F328, F329, F330, F337, F342, F343, F344, F345, F346, F348, F349, F354, F356, F357, F448, F449, F450

#### Spark and non-Spark support
For creative planning, the pages state which formats allow both ad types. Both Spark Ads and non-Spark ads work in: Brand Safety Hub, Category Exclusion, Shake Surprise, Pulse Core, Pulse Premiere, TopView, Download Card, Pop-out Showcase, website conversion ad groups and app promotion install and retargeting [M]. Standard Carousel supports both, but VSA Carousel supports only non-Spark ads [M]. In Smart+ Web you cannot mix them in one campaign [M].

Sources: F66, F315, F316, F322, F338, F339, F340, F341, F351, F352, F353, F355

#### Refresh cadence
Add a new creative to an ad group about once a week or when fatigue appears [M]; add 2 to 5 videos when raising the budget or seeing fatigue [M]. Smart Creative is a hands-off option [M]. Smart Creative pauses videos that show fatigue within the first 3-5 days [M]. Use at least 6 assets in Smart+ Web [M].

Sources: F76, F296, F305, F309, F310

#### AI creative tools (Symphony)
Symphony Creative Studio is accessed on desktop with a TikTok for Business account [M] and is free for all advertisers [M]; credits display their cost before generation [M]. Symphony Gen AI can create videos to expand the asset library in Smart+ campaigns [M]. It has no direct connection with the TikTok algorithm [M], so a generated video gets no ranking advantage because of where it was made [I]. If automatic matching fails, submit the generated asset for review [M]. Symphony applies safety filters, and wrongly flagged content can be disputed with a TikTok representative; the appeal needs your Symphony user ID under the profile icon at top right [M]. Credit plan and Symphony Agent access follow the linked Ads Manager account with the highest spend [M]; remaining credits stay valid for other models after the Sora deprecation [M]. Seedance access is checked every Monday using the most recent 30-day spend and runs on either Symphony credits or BytePlus tokens [M]. A new showcase of AI-generated samples appears every 24 hours [M].

Sources: F313, F314, F318, F319, F320, F321, F324, F325, F331, F332, F333, F334, F335, F336, F347, F350

### 2.9 Scaling safely

[**Scaling**](14-glossary.md#scaling) means raising spend while keeping cost per result acceptable. Each increase can send the campaign back into learning or raise cost, so the platform gives step sizes and protection tools, each with conditions.

#### Step sizes (manual)
- Learning phase: at most 40% per adjustment; after exit at most 30%; no more often than every two days (About Budget page, July 2026) [M]. A separate best-practice page says to stay within 50% after learning [M]. These two differ and no page says which wins; when unsure use the smaller figure (see the one statement of the budget step sizes above). [I]
- Bid changes (the same figures as the one statement of bid-change figures in module 00, checked 2026-12-18): for app event optimization, no more than 10% during learning and never over a 50% change (August 2026) [M]; for Smart+ Web, up to 15% every 2 days after the first 7 days (April 2025) [M]; for Gross Revenue, no more than 20% every 2 days after 3 days (February 2025), the same 20% that a TikTok blog page dated 26 June 2022 gives for a Minimum ROAS bid [M]; do not raise a bid during the day above 5 times the bid at the start of that day (August 2026) [M]. These belong to different campaign types and no page reconciles them; when unsure use the smaller figure. [I]
- After a budget increase, observe ROAS for 2-3 days for stabilization [M].
- A budget increase can instead be a percentage of the daily budget [M].
- Scheduled budget increases cannot exceed 8 times (800%) of the base daily budget [M]. With CBO the Schedule budget increase toggle is at campaign level; without it, at ad group level [M].
- Low daily budgets can limit how far a campaign scales [M]. For search campaigns the pages differ: the Search Ads health module says the daily budget should be at least five times the bid, and the Search ads setup page recommends a budget 20 times the bid [M]; the auction pages say the same 20 times at ad group level (August 2026) [M]. This is a minimum, so when unsure plan on the larger figure. [I]

Worked example [I]: base daily budget 100; the 8x cap is 800. A schedule can raise a day to 800 at most.

Sources: F266, F267, F268, F361, F388, F389, F392, F395, F396, F397, F403, F256, F436, F437, F438, F439, F440, F441, F442, F443, F444, F445, F446, F447

#### Bid and bidding strategy choices
Maximum Results maximizes conversion volume within budget but has no cost controls, so CPA can fluctuate when scaling [M]; Target Cost per Result is recommended when CPA stability matters [M]. You can optionally set a target CPA or CPC cost cap if you prioritize performance over scale [M]. The platform suggests raising the bid of a cost cap campaign or ad group that shows strong scaling potential [M], defined partly as budget utilisation below 30% for Web or 60% for App and Lead [M]. If a campaign scales without issue, incrementally lower the target CPA bid [M]. Smart+ Android Target Cost per Result is intended to keep a target CPA while scaling [M]. Playable ads need an available audience at least Fairly Broad [M].

Sources: F359, F360, F381, F390, F391, F393, F269, F394

#### Automatic budget tools
| Tool | Rule | Conditions |
|---|---|---|
| GMV Max auto budget increase | Raises the daily budget by 50%, up to 10 times in the same day [M] | Applies only when ROI targets are met; daily budget must exceed current cost times 1.05 before turning on; switched on or off in Optimization Goal; the daily rule cannot be changed; can run with Promotion Day; off stops increases [M] |
| Goal-based budget increase (Smart+) | Works only with Target ROAS and Target Cost per Result bidding [M] | Smart+ Sales only for Website or App destination, plus Smart+ Lead Generation and Smart+ App Promotion; toggle at campaign level under CBO or ad group level; on by default for new and copied CBO daily-budget campaigns, off for existing ones; not yet available to every advertiser [M] |
| Safe Budget Increase | Adds extra daily budget to a Maximum Results campaign with a target cost per result for the extra spend [M] | Optional; may not be available to every account; needs base daily budget, extra daily budget and target cost per result; extra budget is used only when performance supports scaling within target [M] |

Worked example for the GMV Max check [I]: current cost 900 per day, 900 x 1.05 = 945, so a daily budget of 1,000 passes; a daily budget of 930 does not. For the 50% rule, the pages do not say whether each step is 50% of the original or of the current budget, so no total can be computed.

Safe Budget Increase details: protection covers every calendar day it is enabled, starting the day the campaign first uses it [M]; calculated separately per eligible day [M]. Non-CBO campaigns must include TikTok in placements; CBO campaigns can use all placements [M]. Supported goals are listed per objective: Click, In-app event or Install for app promotion; Click, Leads, Website engagements or Conversions for lead generation; Click, Conversion or Landing page view for website sales; Conversion for website plus app sales [M]. It does not work with scheduled budget increases or automated rules that change budget [M]; with CBO for App Promotion or Lead Generation, turn off Goal-based budget increase first [M]. If you already spent above base that day, some changes wait until the next day [M]. Ineligible days: turning it off, decreasing the increased or base budget, pausing or deleting the campaign, all creatives rejected, insufficient balance, risk control issues, account suspension or blocking, or other violation of the incentive terms [M]. Example: with a 1,000 base budget and 500 increase, spending only 900 means no use of the increased budget and no compensation, even if the billing ratio exceeds 1.2x [M]. Only qualifying campaigns receive Smart+ Bid Protection with it [M].

A case study credits scaling daily spend and switching to monthly invoicing with lowering overall cost per lead [M].

Sources: F358, F362, F363, F364, F365, F366, F367, F368, F369, F370, F371, F372, F373, F374, F375, F376, F377, F378, F379, F380, F382, F383, F384, F385, F386, F387, F398, F399, F400, F401, F402

#### Scaling checklist [I]
1. Confirm the campaign has passed learning (2.6) and results are stable for 3 days.
2. Check the scaling-potential signal (budget utilisation below 30% Web or 60% App and Lead).
3. Raise the budget by 30% or less, or use an automatic tool whose conditions you meet.
4. Observe 2-3 days; do not edit anything else.
5. Add 2 to 5 new creatives with the increase (2.8).
6. If cost per result rises beyond tolerance, step back through a tool or bid change, not by pausing, because a pause of over 24 hours can send some campaign types back into learning (2.2, 2.6).

Sources: F266, F268, F310, F360, F392, F261

## 3. Practitioner evidence

#### GMV Max (2.3)
One US TikTok Shop blog repeats the platform's ROI protection and attribution rules and adds a start date.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Pattern blog, November 2026 [P] | ROI protection also requires more than 20 daily orders that day | Product GMV Max, Target ROI campaigns, TikTok Shop US | Same as the platform rule |
| Pattern blog, November 2026 [P] | ROI protection has applied since February 25, 2026 | Target ROI campaigns, TikTok Shop US | The ROI protection page (December 2026) states the coverage start, 25 February 2026 [M] |
| Pattern blog, November 2026 [P] | Covers Target ROI campaigns but not Max Delivery campaigns | Product GMV Max, TikTok Shop US | Not stated on the help pages consulted |
| Pattern blog, November 2026 [P] | No protection on a day you raise the ROI target manually or lower it more than once | Product GMV Max, TikTok Shop US | Same as the platform rule |
| Pattern blog, November 2026 [P] | Reporting counts every order of an advertised product, including organic and affiliate orders | Product GMV Max dashboard, TikTok Shop US | Same as the platform rule |

Sources: F132, F133, F134, F135, F136, F435

#### Learning phase (2.6)
Practitioner opinion is mostly cautious, and one view conflicts with the official budget rule.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| agrowth.io blog, undated [P] | Do not increase the budget of an ad group still in learning | Opinion, no test data | Conflicts with the platform rule that allows up to 40% per adjustment during learning (About Budget, July 2026); follow the platform, and treat "no increase" as a more cautious personal choice |
| ecomdymedia blog, March 2026 [P] | About 50 conversions is a strong sign the campaign has passed learning | Agency blog, no account data, region not stated | Consistent with the platform's 50 conversions statement |
| Two Minute Reports (vendor) blog, October 2026 [P] | CPA is unreliable during learning, so wait before budget decisions | Author's recommendation, no test shown | Consistent in spirit with the platform's advice to avoid changes during learning |

Sources: F281, F282, F283

#### Weekly review reporting (2.7)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Tikadsuite (vendor) blog, December 2025 [P] | Add placement as a dimension so each placement shows on its own row | Author's how-to for Ads Manager custom reports | Matches the platform's custom-report dimensions in part; the placement step is not described on the pages consulted |

Sources: F311

#### Scaling (2.9)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Two Minute Reports (vendor) blog, October 2026 [P] | If CPC is more than 20% above your industry median over the last 30 days, do not scale yet | Author's recommendation, no test shown | No platform rule on this; treat as a personal screening rule |

Sources: F404

## 4. Field hypotheses (untested)

#### Events API setup (2.1), creator videos
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "How to Set Up TikTok Events API [Step-by-Step Guide]" [S] | Setup needs a Pixel ID, an access token from Pixel Settings and a Test Event Code; recommends web pixel plus server-side tracking with deduplication | Generate the token, send one event with the test code, confirm it shows in Events Manager | Token location and the dual setup agree with the platform; the test event code step is not on the pages consulted |
| Video "TikTok Events API Setup On Kajabi 2026" [S] | GTM route needs a browser GTM container with a GA4 tag, a server GTM container, a Pixel ID and a token | Follow the route and check events arrive | Platform says its GTM setup configures both channels; the GA4 tag requirement is not stated there |
| Video "TikTok Events API Setup: Get 30-50% More Conversions (Complete 2026 Guide)" [S] | Browser and server events fire together; token path is Business Center, Assets, Events, Web Events, Pixel Settings, Generate Token; claims 30-50% more conversions | Compare reported conversions before and after adding the Events API, with deduplication on | Dual tracking agrees with the platform; the menu path should be checked on screen; the 30-50% figure has no shown data |
| Video "TikTok Business Center Tutorial: How to Add Users & Assign Access (2026)" [S] | Pixel permissions can assign specific pixels with Edit Pixel and Pixel Ad Delivery switches | Create a test user, assign one pixel, check what they can do | Not described on the pages consulted |

Sources: F43, F44, F45, F46, F47, F48, F49, F50

#### Lead generation (2.4), creator videos
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "The NEW Way To Run TikTok LEAD Ads" [S] | Leads go to a website landing page or to an Instant Form with CRM integration | Build one campaign each way and compare cost per lead and lead quality | Agrees with the platform's lead generation locations |
| Video "How To Set Up TikTok Instant Form For Leads (Step-By-Step)" [S] | Lead objective at campaign level, Instant Form at ad group level, and Instant Form at ad level or via Tools > Instant Page | Follow the path in a draft campaign | Agrees with the platform's steps |
| Video "TikTok Ads Instant Form Tutorial (Lead Generation Setup Step-by-Step 2026)" [S] | A submitted instant form cannot be edited | Try to edit a published test form | Agrees with most platform pages; one platform FAQ page differs (see 2.4) |

Sources: F183, F184, F185, F186

#### Learning and scaling (2.6, 2.9), creator videos
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "How To Use TikTok Ads - TikTok Ads Tutorial (Cut Ad Spend in Half)" [S] | Do not pause campaigns during the 7-day learning phase because pausing can erase optimization data | Compare two similar campaigns, one paused for a day and one not (not on your best campaign) | Platform says pausing over 24 hours may send some campaign types back to learning; "erase" is the creator's wording |
| Video "How to Create Tik Tok Ads Lookalike Audiences + Testing Strategy" [S] (own test) | Put 3 to 4 winning creatives into lookalike ad groups and scale them with Cost Cap or manual bid; do not use lookalikes for creative testing | Duplicate winning creatives into a lookalike ad group and compare against your current scaling | Not stated by the platform pages consulted |
| Video "The NEW way to run TikTok Ads in 2026; How to Create TikTok Spark Ads..." [S] | A promotional deal gives 200 ad credit back for 200 spent, up to a 6,000 maximum credit | Check the offer terms in Ads Manager before relying on it | Not verified against a platform page here |

Sources: F284, F405, F406, F407

## 5. What is not known

- The spend threshold at which business verification becomes mandatory is not stated on the pages consulted.
- Event deduplication is configured by sending the same `event_id` from the Pixel and the Events API (section 2.7 of module 02). TikTok's Help Center page and developer page word the 5-minute window differently; the developer page covers the first 5 minutes [M] ([source](https://business-api.tiktok.com/portal/docs/event-deduplication/v1.3)).
- A catalog match rate target is stated only for Video Shopping Ads (keep it above 90%, the catalog event match rates page) and as an aim of an event match rate approaching 100% (best practices page) [M] (F446, F447); module 07 section 2.4 has the formula. No target is stated for other ad types.
- The Smart+ Web page (April 2025) says to set the target CPA or minimum ROAS according to similar campaigns that use maximum delivery [M] (F444); it gives no numeric values.
- Shop linking is described in module 07 ("Three ways to connect a shop to an ad account"); the screens for creating a GMV Max campaign are not described here, and neither is what the Growth Investment tiers mean in numbers, or a first-review window for GMV Max.
- Whether an edit to a live Instant Form is possible (resubmit and review) or impossible (replace) differs between help pages; one page states that replacing an Instant Form during a live campaign is not recommended because it pauses ad delivery and can raise cost per lead [M] ([source](https://ads.tiktok.com/resources/help/article/replace-an-attached-instant-form?lang=en)), but whether editing is possible is not settled. The scope of multi-language CRM signals is worded two ways.
- Value-Based Optimization for apps: one page states that it is available for Android and iOS app campaigns that use the app promotion objective [M] ([source](https://ads.tiktok.com/resources/help/article/value-based-optimization-app?lang=en)); the page that says Android only was not rechecked.
- The budget guidance after learning differs by page (30% per adjustment on one, within 50% on another); the "at least 20% at a time" for Maximum Results is a minimum step, not a cap.
- The 40-conversions-per-TikTok-Shop threshold is stated for LIVE shopping ads, per TikTok Shop, together with a campaign budget of 40 times the historical average CPA; no 14-day schedule is published.
- The auto budget increase rule (50%, up to 10 times a day) does not say whether each step applies to the original or current budget.
- No minimum sample size for creative split tests is published beyond "estimated testing power must be sufficient".
- A platform page states the Growth autopilot compensation as the larger of zero and (7-day actual total spend minus 7-day GMV divided by (7-day ROI target times 0.9) minus Growth Investment) [M] ([source](https://ads.tiktok.com/resources/help/article/about-product-gmv-max-growth-autopilot-roi-protection-and-compensation-rules?lang=en)); the ROI protection credit amount is not given in the material consulted.

## 6. Check yourself

1. Why does the readiness check come before any campaign is built, and what three things does it cover?
   **Answer:** The system learns from the events you report, so bad or missing events lead to optimizing on bad information, and fixing that after money is spent costs more. It covers the account (verification and access), the signal (Pixel and Events API) and, for shops, the catalog.
2. A shop sends each purchase through both the Pixel and the Events API with nothing linking them. What goes wrong, and what is the fix?
   **Answer:** One real purchase is seen as two, which distorts reported conversions, cost per result and the signal the system learns from. The fix is event deduplication; it is not needed only when the two channels send different events with no overlap.
3. Why must the Complete Payment event carry a numeric value if you choose Value-Based Optimization?
   **Answer:** Without a number on each purchase the system cannot tell a small order from a large one, so it has nothing to optimize toward. Valid revenue and currency are required in the purchase postbacks.
4. A product sells 100 orders in a day, 40 from the ad and 60 from organic videos and affiliates. What does GMV Max report, and why is comparing it with a Video Shopping Ad campaign unfair?
   **Answer:** GMV Max reports all 100 orders because it attributes all orders for the advertised products, organic and affiliate included. Video Shopping Ads and Product Shopping Ads count only paid performance, so they would show 40.
5. You want ROI protection on a GMV Max campaign. Name actions that make a day ineligible.
   **Answer:** Raising the target ROI manually or lowering it more than once in a day, pausing or deleting the campaign, and editing campaign products make that day ineligible. The campaign also needs more than 20 daily orders.
6. Why should you plan an Instant Form carefully before launch?
   **Answer:** It cannot be deleted once created, and a published form's questions cannot be edited, so a new form is needed to change them. Reviews can take up to 24 hours, so the form should be built before the launch date. One help page disagrees about editing live forms, so the safe plan is to treat a published form as final.
7. What is the first thing to confirm before running an app campaign, and why?
   **Answer:** That the app is registered in Events Manager, has a verified TikTok App ID and is connected to a mobile measurement partner. Without these, attribution cannot be measured; for example the App ID must match the app's ID or the SDK will not initialize.
8. You launched a campaign three days ago and results look poor. What do the rules say about editing it now?
   **Answer:** Do not. Edits to ad settings in the first three days may affect whether the ad group passes the learning phase, and edits to bid, audience or creative in the first 7 days may affect Smart+ Web. Pausing for more than 24 hours can also send some campaign types back to learning.
9. A campaign is at 100 per day and has passed learning. What is the largest budget raise the stricter rule allows, and how often?
   **Answer:** 30 percent per adjustment, so 130, and no more often than every two days. During learning the limit is 40 percent. A separate page allows staying within 50 percent after learning, but the 30 percent rule is the stricter one.
10. Why does a creative split test change only one variable, and what should you avoid once it has started?
   **Answer:** With one variable, a difference in results can be traced to that change. Settings should not be changed after the test has started, because the system must relearn.

## 7. Connects to

- [00 — Foundations](00-foundations.md): the account and Business Center ideas behind the readiness check.
- [01 — How delivery works](01-system-model.md): why the learning phase exists and why edits and pauses disturb it.
- [02 — Signals](02-signals.md): Pixel, Events API, deduplication and the events every playbook depends on.
- [03 — Campaign structure](03-campaign-structure.md): the objective, destination and structure choices made at the start of each launch.
- [04 — Bidding and budget](04-bidding-budget.md): bidding strategies, budget step sizes and the automatic budget tools used in scaling.
- [05 — Audiences](05-audiences.md): how audience width affects the learning phase and fatigue.
- [06 — Creative](06-creative.md): asset counts, Spark Ads and the refresh cadence used in creative testing.
- [07 — Catalog and commerce](07-catalog-commerce.md): the catalog and Shop setup behind the readiness check and GMV Max.
- [08 — Leads and messaging](08-leads.md): Instant Forms, direct messages and CRM connections for the lead playbook.
- [09 — App promotion](09-app.md): MMP, App ID and optimization goals behind the app playbook.
- [10 — Measurement](10-measurement.md): attribution and reporting that the weekly review reads.
- [11 — Diagnostics](11-diagnostics.md): what to do when a campaign does not pass learning or results drop.
- [13 — Policy and privacy](13-policy-privacy.md): the rules and privacy limits that apply to forms, data and ads.
- [25 — Admin and billing](25-admin-billing.md): verification, access rights and payment settings checked before spending.
