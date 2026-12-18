# 03 — Campaign structure

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-18 (consistency sweep part 2: catalog turn-on scope in 2.3); earlier: 2026-12-18 (module consistency sweep, see the 15 changelog); earlier: 2026-12-18 (ROI protection definition and example, converting a campaign to Smart+, T-09); earlier: 2026-12-05 (9 statements that said something was not known corrected from platform pages)

**Where this sits:** This is the module where you turn "what do I want?" into a campaign you can actually build. It comes after the modules on how delivery works and on signals, and it feeds the modules on bidding, audiences, creative, catalog and commerce, leads and apps, which each go deeper on one part of the setup.
**Read first:** [00 — Foundations](00-foundations.md), [01 — How delivery works](01-system-model.md), [02 — Signals](02-signals.md)
**After this you can:**
- Choose an objective and match it to a conversion location, an optimization goal and the event that reports the result.
- Decide between a Manual and a Smart+ campaign, and say what Smart+ and GMV Max automate and what stays with you.
- Explain the budget protection features, what triggers each one and what makes a day ineligible.
- Set up Search Ads, copy ad groups and ads, and avoid the setup mistakes that block or change a campaign.
- Tell platform rules apart from vendor opinion when reading studies on structure.

## 1. The idea in plain words

Imagine you are opening a small shop and you hire a very fast helper to find customers. Before the helper starts, you have to say what you want: people who walk in and look around, people who leave their phone number, or people who buy. That first choice is the objective, and everything after it hangs on it. The place where you want the result to happen (your website, an app, a form inside TikTok) and the exact action you want more of must agree with it. The helper can only learn if the result is reported back, so each of those choices needs a way to be measured.

Next you decide how much of the work you do yourself. In a Manual campaign you pick placements, audiences and each ad group's budget and bid. In a Smart+ campaign you hand over your videos, your texts, your goal and where and in what language to advertise, and the system assembles the ads, shifts money to what works and chooses where to show them. Some of its choices cannot be overridden: you cannot pick placements inside Smart+, for example, so if you need that control you build a different campaign.

Money has its own rules. Daily budgets bend a little from day to day. Some features raise a budget on their own when results are good, and some give part of the cost back as ad credit when results are worse than the target you set. Each has conditions, and a single careless edit can cancel a day's protection.

Creative also has automation. The system can combine your videos and texts, suggest new ones, pick existing videos for you, or polish what you upload. These features have different names, different limits and different switches, and some cannot be changed once you publish.

Finally there are the parts around the edges: searching for keywords instead of feeding the For You page, copying an ad group to test one change, the tracking code that tells the system what happened, and the automated Shop campaigns that run on a seller's catalog. A beginner should care because most early mistakes are structural. Picking a location with no tracking, or a goal your data cannot supply, leaves the system with nothing to learn from. A wrong setup choice made before publishing can be impossible to undo later.

### Key terms used in this module

- [**objective**](14-glossary.md#objective): the first choice you make in a campaign, saying in the platform's own categories what you want it to produce. Precisely, it decides which destinations, optimization goals and optional features are available for the rest of the campaign. [M]
- [**optimization goal**](14-glossary.md#optimization-goal): the specific action the delivery system is asked to find more of, for example landing page view, form submission, clicks, a purchase or the total value of purchases. [M]
- [**conversion location**](14-glossary.md#conversion-location): the place where you want the result to happen, such as a website, an app or a lead form inside TikTok. The locations offered depend on the optimization goal selected. [M]
- [**campaign type**](14-glossary.md#campaign-type): a campaign-level setting that decides how much of the setup you control and how much the system takes over. The two types in the help pages are Manual and Smart+. [M]
- [**Smart+**](14-glossary.md#smart-plus): the platform's automated campaign type. You supply KPIs, creative assets, and target geography and language, and the system assembles and delivers the ads. [M]
- [**automatic creative**](14-glossary.md#automatic-creative): any creative asset, text, format or enhancement that Ads Manager picks, builds or alters for you, as opposed to one you upload and fix. It covers several separate features with different names and controls. [I]
- [**budget protection**](14-glossary.md#budget-protection): any mechanism that either raises a budget automatically when results are good, or refunds part of the cost as ad credit when results are worse than your target. The platform does not use this as one product name; the grouping is this module's own. [I]
- [**Safe Budget Increase**](14-glossary.md#safe-budget-increase): an optional feature for advertisers on Maximum Results bidding, set with a base daily budget, an extra daily budget and a target cost per result, and paired with Smart+ Bid Protection. [M]
- [**ROI protection**](14-glossary.md#roi-protection): ad credit given back when a GMV Max campaign's ROI (gross revenue divided by ad cost) falls well below the daily target. [M]
- [**GMV Max**](14-glossary.md#gmv-max): TikTok's automated campaign type for TikTok Shop sellers, described as an AI sales-maximization product with target ROI strategies. GMV means gross merchandise value, the total sales value of orders. [M]
- [**Search Ads**](14-glossary.md#search-ads): ads shown in TikTok's search results, matched to what people type. You choose keywords instead of relying on the feed system to find viewers. [M]
- [**playable ad**](14-glossary.md#playable-ad): an ad that lets the viewer try a small interactive piece of an app, usually a game demo, before deciding to install. It is built as an HTML5 package. [I]
- [**copy**](14-glossary.md#copy): creating a new campaign object from an existing one so its settings carry over and you change only what differs. Also called duplicate. The pages describe it at ad group and ad level. [I]
- [**TikTok Pixel**](14-glossary.md#tiktok-pixel): a piece of tracking code on your website that reports what visitors do. A standard event is a named action it can report, such as View Content, Add to Cart or Complete Payment. [I]
- [**custom conversion**](14-glossary.md#custom-conversion): an event you define by rules on top of existing events, so the system can optimize toward a more specific action without new code. [M]
- [**catalog**](14-glossary.md#catalog): a feed of your products or offers that ad formats read from. [M]

## 2. Mechanics

### 2.1 Objectives and what each asks the system to do

#### What an objective is
An [**objective**](14-glossary.md#objective) is the first choice you make when you create a campaign: it states, in the platform's own categories, what you want the campaign to produce (visits to a page, form submissions, app installs, purchases, video views, and so on). Precisely, the objective decides which destinations, [**optimization goals**](14-glossary.md#optimization-goal) and optional features are available for the rest of the campaign. An optimization goal is the specific action the delivery system is asked to find more of, for example "landing page view" or "form submission". The platform's help pages say each objective must match a set destination, an optimization goal and, where it applies, an optimization event (the pixel or app event that reports the action). [M] Each objective also starts with its own default settings, which you may change before continuing. [M]

Why it behaves this way: the system can only look for people likely to do the action you named, and it can only learn whether it succeeded if the action is reported back. So the objective, the goal and the reporting event have to describe the same thing. [I]

The help pages use several names for what appears to be the same family of choices: "Sales", "Product Sales", "Web Conversions" and "Conversion" all appear. No page found says how these names map onto each other, so check the exact label in your own Ads Manager. [M]

Sources: F66, F106

#### Objectives named in the help pages
| Objective | What the pages say about the goal or destination | Notes |
|---|---|---|
| Reach (including Auction Reach, and Reach and Frequency) | No page found states a default goal. | Appears in feature lists only. [M] |
| Video views | Default optimization goal is 6-second video views. [M] | |
| Community interaction | Default optimization goal is Follow. [M] | |
| Traffic | Default goal is landing page view. A Traffic campaign to a website uses the Landing page views goal and no pixel event. [M] | A **landing page view** is counted when the page actually loads after the click. [I] |
| Lead generation | Can optimize for Website, Instant Form, TikTok Direct Messages or Instant Messaging Apps. [M] | See the lead generation table below. |
| Sales (Product Sales, Web Conversions) | Product Sales campaigns can optimize for Website or App. The Website conversion sales objective defaults to the Conversion goal and needs a pixel first. [M] | Shop Ads are created by choosing the Sales objective. [M] |
| App promotion | You choose between driving app installs and retargeting existing users, then set a budget and an optimization goal. [M] | Event tracking for the app must be set up in Ads Manager first; installs also need a third-party tracking service. [M] |
| Promote | The Promote "Website conversions" objective drives viewers to a website, online store, event or mailing-list sign-up. [M] | The help page suggests budget and targeting experiments to tune Promote campaigns. [M] |

The pages also split objectives into a brand family and a performance family. The Target CPA field (the average cost you want per result) is filled automatically for brand objectives and can be set by hand for performance objectives; Bid Control, a maximum-bid setting, applies to brand impact objectives. [M] Auctions are likewise split: on TikTok Lite, Brand Auctions support all objectives, while Performance Auctions support Traffic, Lead Generation, App Installs and Web Conversion. [M] From this, the performance family includes at least those four. [I] The Reach, Video Views and Community Interaction objectives are named in feature lists next to them but no page found states which family they belong to.

Sources: F23, F25, F37, F58, F69, F70, F72, F73, F100, F103, F104, F105, F122, F124, F125, F148, F24, F65, F301

#### Optimization goals and events by objective
The table below collects every goal and event name found, grouped by objective and location. Where a page writes an abbreviation without expanding it (MAI, AEO, VBO), it is kept as written.

| Objective and location | Optimization goal | Pixel or app event | Notes |
|---|---|---|---|
| Traffic to a website | Landing page views | None | [M] |
| Lead generation with a TikTok Instant Form | Form submissions (the default is Form submission at the Instant Form location) | None | [M] |
| Lead generation with a website form | Conversions (the default is Conversion at the Website location) | "Form on web register" pixel event | [M] |
| Website lead generation, event types | Conversions | Pixel event types available: view content, contact, lead and complete registration. A TikTok Pixel must be set up first. | The pages name the event differently in two places; both are given as published. [M] |
| Website sales | Conversion (default) | A pixel is needed first | [M] |
| App install | Click, Install, In-app event (AEO) or Value | App events | [M] |
| App retargeting | In-app event (AEO) or Value | App events | [M] |
| Smart+ lead generation, direct messages or messaging apps | The "Conversations" goal | None stated | [M] |

For a new e-commerce web-conversion advertiser, one help page gives an example in which an ad group with zero Add to Cart conversions optimizes for View Content instead. [M] Read this as: when the deeper action has no data, the page's example falls back to a shallower event. [I] The page does not state the exact threshold.

A **web measurement solution** has to exist before a Website campaign: the pages name the TikTok Pixel, the Events Web API or a Partner Integration. [M] A pixel is a snippet of code on your site that reports events such as page views and purchases back to the platform. [I]

Sources: F24, F42, F66, F67, F68, F91, F100, F101, F102, F103, F115, F142, F143, F149, F150, F301

#### Net Sales goal for Shop Ads
Under the Sales objective, Shop Ads can use an optimization goal called Net Sales (the "Maximize Net Sales" goal), selected under Optimization goal. [M] With it, the ad cost is paid only out of an order's value after a purchase, refunds are accounted for automatically, and the platform guarantees the Net Sales return on investment (ROI, revenue divided by ad cost) at the target. [M]

Formula the help page gives: ad cost = GMV × (1 ÷ Net Sales target ROI), where GMV (gross merchandise value) is the order value. [M] The page's example: with a target ROI of 5, you pay 20 USD for every 100 USD earned. [M]

Worked example: target ROI 4, orders worth 2,000 USD. Ad cost = 2,000 × (1 ÷ 4) = 500 USD. [I] One page states the guarantee as 100% and another as a guarantee of the target; no page found reconciles the wording. [M]

Common mistake: treating this as an ordinary spend-based goal. The cost is deducted from order value, so with no purchase there is no charge, per the pages. [M]

Sources: F22, F110, F111, F112, F113, F114

#### Lead generation: two different things share the name
1. **Lead generation campaigns in Ads Manager** (the table above): leads from a website form, an Instant Form, direct messages or messaging apps.
2. **Lead generation on a Verified Business Account**: a separate feature available only to Verified Business Accounts, not General TikTok Accounts. It lets you collect leads from TikTok videos and live streams with a video anchor or LIVE anchor, and supports the calls to action Get Quote, Sign up, Special offer, Apply Now and Subscribe. [M] It needs a lead generation form that sets the call to action, business introduction and questions, and you must meet the account requirements before creating it. [M] You choose fields such as Introduction, Name, Phone Number, Email, Country and City. [M] Review of a submitted form can take up to 24 hours in standard operating hours; a form is rejected if its Privacy Policy link is invalid or does not display the policy. [M] To edit the call to action or form of an approved form you must first toggle Get leads off. [M]

Advertisers running Lead Generation Ads must show a privacy policy on their landing page. [M] A welcome message template (used with direct-message ads) can contain only one lead form. [M] The Card layout for question forms is described as best for longer forms with two or more custom questions. [M]

Platform case study: Xpeng, a car maker, moved from an external landing page to the Instant Form, with a sales event offering limited-time deals. The page reports a cost per lead of 172 ILS, 8.7% lower than a leading alternative platform and a 132% improvement over its earlier TikTok campaigns, with 16 confirmed vehicle sales. [M] This is an advertiser success story published by the platform, with no stated test design, so treat it as an example of a setup, not as proof.

Sources: F1, F2, F3, F4, F5, F49, F74, F75, F76, F81, F82, F83, F84, F85, F86, F87, F90, F116

#### Which features work with which objectives
Many features are limited to some objectives. The list below is as published; "supports" means the page lists that objective.

| Feature | Objectives the page lists |
|---|---|
| Upgraded Smart+ experience | Traffic, Sales, Lead Generation, App Promotion [M] |
| Search Ads | Traffic, Sales, Lead Generation, App Promotion [M] |
| Automate Creative | Reach, traffic, video views, community interaction, app promotion, web conversion, lead generation [M] |
| Auto-selected creatives | App promotion (install, retargeting, pre-registration) and select lead generation customers [M] |
| Approving Creatives from TikTok | Eligible advertisers using the AI-generated auto-add toggle in Smart+ Sales or Smart+ Lead [M] |
| Smart Creative | Traffic, app promotion, conversion, lead generation [M] |
| Smart Targeting | Video views, community interaction, traffic, lead generation, app install, web conversion; auction bidding only [M] |
| Generate with AI | Product sales and Smart+ for web (one page); traffic, lead generation, web conversions, app promotion, or TikTok Shop product sales with Video Shopping Ads (another page) [M] |
| Dynamic Daily Budget (can spend up to 25% more on days with better delivery opportunities) | Traffic, Lead Generation, App Promotion, Web Conversions, Product Sales; Reach and Video Views with limited availability [M] |
| Automated keywords for Search Ads | Traffic, Lead Generation, Sales; Catalog varies by region [M] |
| Hybrid Bidding | Sales, App Promotion, Lead Generation, Traffic (on TikTok and TikTok Ad Network); not the Product Sales (Shop) objective [M] |
| Targeting Split Test | App Promotion, Lead Generation, Sales [M] |
| Purchase Intent targeting | Lead Generation, App Promotion, Website Conversion, Product Sales [M] |
| Display Card | Reach and Frequency, Auction Reach, Video Views, Traffic, App Promotion, Web Conversions, Lead Generation [M] |
| Carousel ads | Traffic, Web Conversions, App Promotion [M]. Standard Carousel also covers Lead generation and Reach (Auction); the Video Shopping Ads carousel is for Product Sales [M] |
| Info card | Web Traffic, Web Conversion, Product Sales (Video Shopping Ads for Catalog) [M] |
| Image editor | Traffic, web conversion, app promotion, Lead Generation, sales [M] |
| Disclaimer feature | Reach, Video Views, Traffic, Conversions, App Promotion, Lead Generation [M] |
| Friends feed placement | Reach, Video Views, Traffic, Conversion, App Installs, Lead Generation; not Sales [M] |
| Global App Bundle | Traffic, Website Conversions, App Promotion, Auction Reach, Video View [M] |
| Playable ads on the TikTok Ad Network | App install within app promotion only [M] |
| Multilingual tool | Needs a Smart+ campaign type; for app promotion, App install only (not retargeting or pre-registration) [M] |
| Instant Pages | Not available for App install or lead generation objectives [M] |
| Vertical Sensitivity controls | Do not apply to Traffic, App Promotion, Lead Generation or Sales [M] |
| Value goal (Purchase and Ad revenue) | Upgraded Smart+ experience, app retargeting and install campaigns [M] |
| TikTok Lite via Performance Auctions | Traffic, Lead Generation, App Installs, Web Conversion [M] |

Practical consequences, each from the pages above:
- Choosing the Sales objective with TikTok as the placement means ads do not show in the Friends feed. [M]
- A Shop-type objective cannot use Hybrid Bidding at present. [M]
- Brand objective ads are not shown in the TikTok Lite incentive placement or on its Task page. [M]
- Several lists of this kind change often; the dated statement here is as of December 2026.

Sources: F6, F7, F8, F9, F12, F13, F15, F16, F17, F18, F19, F45, F46, F51, F52, F55, F56, F58, F60, F61, F63, F88, F89, F93, F95, F97, F107, F109, F126, F131, F135, F137, F138, F141, F146, F171, F261, F47, F201

#### What this knowledge base covers
The help pages found give no list of which objectives this knowledge base covers. Sections 2.2 and 2.3 cover Smart+ for Traffic, Sales (web and catalog), Lead Generation and App Promotion; GMV Max, Search Ads, playable ads and other formats are in later sections of this module.

Sources: F61, F109

### 2.2 Upgraded Smart+ campaigns

#### What makes a campaign Smart+
A [**campaign type**](14-glossary.md#campaign-type) is a campaign-level setting that decides how much of the setup you control and how much the system takes over. The two types in the help pages are Manual (also called manual settings) and Smart+. [**Smart+**](14-glossary.md#smart-plus) is the platform's automated campaign type: you supply your KPIs (the results you are judged on), creative assets, and target geography and language, and the system does the rest of the assembly and delivery. [M] Why the design works this way: the system can test many combinations faster than a person can, but only if it is given raw material (videos, texts) and a clear result to chase, rather than a fixed recipe. [I]

What Smart+ automates, according to the help pages:

| Area | What the system does | What stays with you |
|---|---|---|
| Ad assembly | Generates ads from combinations of your videos and ad texts and delivers the high-performing ones. [M] | Supplying the videos, texts and, per ad, the destination URL and product set. [M] |
| Budget across creatives | Attempts to shift budget to the highest-performing creative and pause poor performers. [M] | Setting the budget and the KPI. [M] |
| Creative generation | Optional creative AI can add and remix music, hooks, formats and scripts to make variations. It can be turned off at any time. [M] | Deciding whether to leave it on. |
| Placement | Automatic placement is the default in the upgraded Smart+ ad group. Smart+ campaigns do not allow manual placement selection at present. [M] | Nothing: placement is not selectable. To exclude a placement you must leave Smart+ (see section 2.3). |
| Switching back | The Manual Mode button at campaign level switches budget, placement, targeting, catalog and creative to manual settings. [M] | The manual-settings switch is currently available for Lead Generation and App Promotion campaigns and for select Sales campaigns. [M] |

Smart+ also has features no manual campaign has. Paid & Organic Optimization is an exclusive feature of Smart+ campaigns linked to a TikTok account. [M] Smart+ organic anchor links are visible only to users aged 18 and older. [M] TikTok Playable ads are available only in the upgraded Smart+ experience. [M]

Sources: F121, F169, F195, F196, F197, F198, F199, F200, F207, F209, F252, F322

#### Legacy and upgraded Smart+
Before the upgrade, the automated type was the Smart Performance Campaign (SPC). The help page for it says it was supported only on TikTok's Android traffic, with more platforms planned. [M] It also reports that TikTok's own internal testing found automatic placement outperformed selected placement for these campaigns, without publishing numbers. [M] Smart+ App Campaigns on Android do not affect ongoing Smart Performance Campaigns. [M]

The **upgraded Smart+ experience** covers four objectives: Traffic, Sales, Lead Generation and App Promotion. [M] What the pages say changed:

| Item | Upgraded Smart+ |
|---|---|
| Creative section | Up to 50 asset groups. [M] |
| Each ad | Its own destination URL, product set and up to 50 creative assets. [M] |
| Reporting | Performance grouped by creative material ID (video, image, catalog, text). [M] |
| Bulk work | Multiple Smart+ campaigns, ad groups or ads can be created or edited from an Excel/CSV file with the Bulk Import & Export tool. [M] |
| Structure | A manual or upgraded campaign can hold several ads in one ad group. [M] |

Availability: the pages repeatedly say the upgraded experience, asset groups and the ad-level creative management view may not yet be available to every advertiser, and tell you to ask your account manager or support. [M] No page found says which advertisers have it. Creating ads from the TikTok channel (a store-connection flow) supports only a limited set of objectives and creation tools, and after setup TikTok automatically optimizes the Smart Performance Campaign. [M]

Smart Creative is a separate, older creative tool, not the campaign type. It first gives the most differentiated videos (judged by scene similarity) no more than 10% of the ad group budget while observing them for 3 to 5 days, then pauses videos that show fatigue in that window and replaces them with videos from a waiting list. [M] Worked example: with an ad group budget of 100 USD per day, the cap is 10 USD per day on those videos. [I] The page does not say whether the 10% applies to each video or to all of them together. It works with non-Spark and Spark ads, "pull only" (the page does not explain that phrase), and generated creatives can be turned off at any time. [M]

Sources: F61, F192, F205, F206, F208, F210, F221, F222, F225, F226, F227, F230, F238, F255, F256, F257, F258, F259, F260

#### Creating a Smart+ campaign
The pages describe the steps separately for each objective; the order below is assembled from them. [I]
1. Choose one of the four supported objectives. [M]
2. Turn on the Smart+ campaign toggle (App: choose App promotion, select App install, then turn it on; Lead: choose Lead generation, then turn it on). [M]
3. Provide the inputs: KPIs, creative assets, target geography and language. [M]
4. In the creative section add videos, images or asset groups and ad texts. Click "+ Add existing" or "Edit selections" to open the Select assets drawer. [M]
5. Leave placement on automatic (the default; it cannot be changed). [M]
6. For catalog campaigns, turn on Use catalog (section 2.3). [M]
7. Preview: the preview shows a sample creative and text combination, and you cannot choose which one. [M]
8. Submit. Creative review statuses are Disapproved, Pending, Active, Paused, Deleted and Canceled. [M]

If you are a new advertiser in the guided flow and want every option, click Switch to full options at the bottom left of the navigation menu. [M] Call Ads need the Lead generation objective with the Smart+ toggle off. [M]

Common mistake: expecting to choose which creative and text pair is shown in the preview, or expecting to force a placement. Both are unavailable by design. [M]

Sources: F36, F44, F96, F117, F186, F195, F207, F229, F239, F253, F254

#### Smart+ App campaigns
Smart+ App Campaigns run with automatic placement only. [M]

| | iOS | Android |
|---|---|---|
| Where ads run | TikTok and Lemon8 where available [M] | TikTok, Lemon8 and TikTok Pangle (now named the TikTok Ad Network) where available [M] |
| Search placement | Not supported [M] | Not supported [M] |
| Bidding strategies | Not stated on the page | Target Cost per Result and Maximum Results [M] |

Smart+ App Campaigns are recommended for iOS advertisers eligible for iOS real-time reporting. [M] You cannot mix Spark ads and non-Spark ads in one Smart+ App campaign. [M] Target Cost per Result is intended to keep a target cost per action (CPA) while the budget is scaled. [M] Worked example: if the target is 5 USD per install and the daily budget is 100 USD, the system aims for about 20 installs a day; if you scale the budget to 300 USD, it aims to hold 5 USD and reach about 60. [I] This is the intent, not a guarantee.

iOS dedicated campaigns: to make one, select a supported objective at campaign level, then turn on the iOS 14 Dedicated Campaign toggle at ad group level. [M] A dedicated ad account is not required for iOS 14.5+ app campaigns, and there is no limit on the number of ad accounts used for them. [M]

Reporting through mobile measurement partners (MMPs, the third-party tracking services used for app events [I]): ad-level name and data are not reported on MMPs for upgraded Smart+ campaigns; the page says upgraded Smart+ has four reporting levels against three on MMPs. [M]

Sources: F62, F139, F187, F188, F189, F190, F191, F192, F193, F194, F211

#### Smart+ Lead Generation campaigns
Created by choosing the Lead generation objective and turning on the Smart+ campaign option. [M] The page presents them as suited to performance-focused advertisers who want more leads cost-efficiently. [M] Location targeting reaches users located in, or regularly in, the selected location. [M] Audience suggestion is available only to allowlisted advertisers. [M] The Conversations goal applies to TikTok direct messages and instant messaging app locations. [M] Placement is automatic only. [M] The welcome message for direct-message ads is set at the ad level in manual campaigns and at the ad group level in Smart+ campaigns. [M]

Sources: F40, F41, F42, F43, F44, F200, F242

#### Smart+ campaign quota
TikTok limits how many Smart+ campaigns can be switched on in one ad account. The limit is based on the account's historical spending: the base quota is set by its highest monthly spend in the past 12 months. [M]

| Tier | Highest monthly spend | Base quota (active Smart+ campaigns) |
|---|---|---|
| 1 | $0 up to under $1,500 | 50 |
| 2 | $1,500 up to under $150,000 | 200 |
| 3 | $150,000 or more | 1,000 |

At 80% of the maximum, Ads Manager shows an in-store notification of remaining space; trying to switch on more after the limit is reached triggers a notification. To create more, raise your monthly spend. [M] Worked example: an account whose best month in the last year was 2,000 USD is in Tier 2 with 200 campaigns, and the 80% notice appears at 160 active campaigns (200 × 0.8). [I]

Sources: F14, F172, F173, F174, F175, F176, F177, F178, F179

#### Targeting helpers that appear next to Smart+
The pages describe these as targeting tools; they do not say they are exclusive to Smart+. [M]
- Smart Audience is off by default and can be turned on in the Ad Group Targeting Module. Smart Interest & Behavior is on by default and can be switched off; it applies only after at least one Interest and Behavior is selected. [M]
- Smart Targeting works only with auction bidding, for video views, community interaction, traffic, lead generation, app install and web conversion. It cannot be used for placements through Global App Bundle or TikTok Pangle, and it does not change other targeting such as age, gender or location. The audience size estimate does not update when it is enabled. An ad group launches with the exact settings you chose, and the expanded settings apply automatically only when the system judges that delivery to the expanded audience is more likely to perform. [M]
- Hybrid Bidding removes the need to create a new ad group to change bid strategy. It does not currently support the TikTok Ad Network when that uses the upgraded Smart+ experience. [M]

Sources: F247, F248, F249, F250, F251, F261, F262, F263, F264, F265, F266

#### Copying into Smart+ campaigns
Up to 30 ad groups can be copied to a Smart+ campaign (fewer if it already has ad groups), and up to 30 ads or asset groups can be copied into a Smart+ ad group. [M] Smart+ and manual items cannot go in the same action; duplicate them separately. [M] Full rules for copying are in section 2.6.

Sources: F215, F216, F217, F218

### 2.3 Smart+ Web, Traffic and Catalog campaigns

#### Overview of Smart+ types and their settings
| Smart+ type | How you get it | Goal or destination | Notes |
|---|---|---|---|
| Smart+ Web (Sales, website) | Choose the Website conversions objective and turn on Smart+ [M] | Website Sales destination supports only web conversion scenarios, not in-app conversion [M]; optimization goal defaults to Conversion and a pixel is needed first [M] | Goal-based budget increase is available for Smart+ Sales only when Website or App is the destination [M] |
| Smart+ Traffic | Traffic objective in the upgraded Smart+ experience [M] | Landing page views, no pixel event [M] | Multi-link ads are supported for Web Traffic globally only in upgraded Smart+ [M] |
| Smart+ Catalog Ads | Sales objective with a catalog (Use catalog toggle) [M] | Product-driven; creates a carousel automatically [M] | Also available for Traffic campaigns in the upgraded experience [M] |
| Smart+ Automotive Ads | Needs an Automotive Ads catalog with images and products [M] | Destination is Website or Instant Form [M] | Broad targeting recommended [M] |
| Smart+ Travel Ads | Signals and a catalog must be set up first [M] | Not stated | Default attribution window 7-day click and 1-day view; broad targeting recommended [M] |
| Smart+ with Amazon product sets | Integrations for the TikTok Ads account, the direct-to-consumer commerce platform and Amazon (Buy with Prime or Multi-Channel Fulfillment) completed first [M] | Catalog | At least 6 videos recommended [M] |

Whether the optimization goal for a given Smart+ Web campaign is Conversions or Value is covered only by creator video (see Hypotheses below).

Sources: F37, F50, F96, F100, F129, F168, F183, F233, F234, F236, F243, F301, F303, F310, F311, F312, F319

#### Smart+ Web and the website measurement requirement
A web measurement solution (TikTok Pixel, Events Web API or Partner Integration) must be set up before a Website campaign. [M] For new Pixel setups the pages say to use the Lead or Purchase event names instead of the legacy names; legacy names are converted automatically and show with the updated names in reporting, audience creation and optimization. [M] Manual campaigns can use a different optimization goal, event and bidding strategy in each ad group. [M] The Website campaign setup page (April 2025) says that, for Manual campaigns only, you can turn on your catalog to select products during ad creation; the note sits under the Manual option and does not mention Smart+. [M] A newer page, the Amazon product set catalog ads page (March 2026), tells you to turn on Use catalog in the Catalog section of a Smart+ campaign setup (see Smart+ Catalog Ads below). [M] The two pages differ; the newer one shows the toggle in Smart+, so check the Catalog section of your own setup. [I]

Placements: Smart+ campaigns cannot select placements. To exclude Pangle (now the TikTok Ad Network), create a non-Smart+ campaign and select placements by hand. Duplicating an ad group into a new campaign copies its objective and placements, which cannot be changed, so duplication is no workaround. [M]

Generate with AI for Smart+: choose the Website conversions objective and turn on Smart+. It works only for English content at present. If no AI-generated videos are listed, the content may not be compatible. AI-generated videos in Smart+ cannot be edited at this time. If the feature is unavailable for your account or settings, the button and Ads generation section do not appear. [M] Information imported from a product webpage can be changed by clicking Manually input. [M]

The creative enhancement drawer requires a Smart+ Lead, Smart+ Web or Smart+ App campaign first, is on by default and saves your most recent settings for future campaigns. You can edit enhancements under Ad settings by clicking the pencil icon in Ad enhancements and display options. CTA enhancement and AI-generated ad cards are supported only for App and Web campaigns. [M]

Sources: F77, F115, F128, F129, F130, F200, F223, F224, F241, F245, F246, F307, F323, F324, F325, F326, F327, F999, F1000

#### Smart+ Traffic
Traffic campaigns to a website use the Landing page views goal and no pixel event. [M] For eligible Traffic campaigns, AI-enhanced catalog creative can improve resolution, create backgrounds, add selling points, combine images or generate an ad card. [M] For eligible Web Traffic campaigns, AI-generated CTA (call to action) text creates CTA copy and applies eligible CTA options during delivery. [M] Catalog enhancements apply to all catalog content, and generated selling points cannot be edited. [M] Carousel ads are available in all regions where the performance auction is available; Smart Cover Image Selection is on by default for carousel ads and picks the cover image by performance. [M]

Sources: F183, F228, F285, F301, F302, F308, F309

#### Smart+ Catalog Ads
A catalog is a feed of your products or offers. For a Smart+ catalog ad, turn on Use catalog in the Catalog section (Amazon product set catalog ads page, March 2026; the older Website campaign setup page, April 2025, says the catalog toggle is for Manual campaigns only, see above). [M] The catalog setting starts at your last choice: on if it was last on, off if last off or never used. [M] Catalog Ads are available for campaigns using the Sales objective (Website and App sales destinations), for the Traffic objective in the upgraded Smart+ experience, and for Smart+ campaigns (About Catalog Ads page, last updated October 2026, re-read 2026-12-18) [M] (F998). Module 04 notes that other pages call the Catalog Sales objective sunset; the catalog ads page (October 2026) runs Catalog Ads under the Sales objective. [M]

How videos and products are paired: Smart+ Catalog Ads create a carousel automatically; TikTok recommends at least 6 videos in a Smart+ catalog campaign; when a campaign has more than 20 products, Catalog Manager tries to match the most relevant products to each video; View linked products shows the mapping and lets you confirm or edit it. [M] Worked example: 30 products and 6 videos means the matching step applies (30 is above 20), so review the mapping rather than accept it blindly. [I] Product-video linking is available to advertisers running Smart+ Catalog Ads with the Sales objective, and automatic product linking in the Creative Library can be turned off with the setting icon at the top right. [M]

Other catalog features: Collage Carousel (Sales objective with upgraded Smart+ Catalog campaigns); Automatic background (Sales, upgraded Smart+, Catalog Carousel ads with images only, TikTok feed placement). [M] Setting up a store connection includes syncing your ecommerce catalog. [M]

Catalog types by vertical:
- Generic Catalog works with the Lead Generation or Sales objective, suits itemized offerings (education, local, healthcare, professional, financial, real estate, telecom, utility services), and is not for verticals that have a dedicated catalog (e-commerce, travel, streaming, automotive, Mini Dramas). Products from sensitive or regulated industries may still be moderated at ad creation. [M]
- O2O Catalog is not open to every advertiser; the account must be eligible, and you need the right Business Center permissions to create catalogs. [M]
- Automotive: model catalogs can be created during the Automotive Ads creation flow; up to five caption options are accepted and Smart+ mixes them with creatives; if credit is required choose Credit in special ad categories; after approval the campaign begins optimizing toward the chosen goals. [M]
- Travel: up to five caption options. [M]

Common mistake: trying to use Generic Catalog for a vertical that has its own catalog type. [I]

Sources: F27, F28, F96, F98, F168, F170, F180, F231, F232, F235, F237, F240, F244, F286, F287, F303, F306, F313, F314, F315, F316, F318, F319, F320, F321, F998, F999, F1000

### 2.4 Smart+ budget protection and automatic increases

Handing spending decisions to the system raises two fears: that the system will spend too little on a campaign that works, and that it will spend too much at a bad price. TikTok's answer is a family of features. This module groups them under one name, [**budget protection**](14-glossary.md#budget-protection): any mechanism that either (a) raises a budget automatically when results are good, or (b) refunds part of the cost, as ad credit, when results come out worse than the target you set. The platform does not use "budget protection" as one product name. The help pages describe several separate features, and the grouping is this module's own [I].

Three vocabulary points are needed first. A **daily budget** is the amount you allow a campaign or ad group to spend per day. A **bid** here is the cost you tell the system you are willing to pay per result (for example a target cost per conversion). **Ad credit** is account balance you can spend only on ads in the same ad account; it cannot be withdrawn as cash or moved to another account [M].

#### How a budget is held: campaign level or ad group level

A campaign can hold its budget in one of two places [M]. With an automatic campaign budget (called CBO in some pages, short for campaign budget optimization) the campaign has one budget, and the system allocates it across the ad groups [M]. All ad groups must then use the same budget and bid strategies [M], and a campaign-level budget requires the same optimization location, goal, event and target cost per acquisition (CPA, the cost of one conversion) in every ad group [M]. Fully automated Smart+ campaigns follow the same rule: identical optimization goal, event and budget settings in all ad groups [M]. Manual campaigns instead use the ad group budget option, which allows different budget and bidding settings per ad group [M]. Which ad group budget options you see depends on the budget strategy chosen at campaign level [M]. In fully automated campaigns you may enter an optional spend target per ad group, but it is an aim, not a guarantee [M].

Why the rule exists: if the system moves money between ad groups, it can only compare them fairly when they are optimizing for the same thing at the same price. This is [I] explanation; the pages state the rule, not the reason.

Mistake to avoid: copying an ad group with a different goal into a campaign-level budget campaign. The setting must match, or the campaign cannot keep one shared budget [I].

Sources: F425, F426, F445, F535, F598, F599, F600, F738, F410

#### Dynamic daily budget: the daily number is not a hard daily cap

TikTok's page on dynamic daily budget says the amount spent on one day can differ from the daily budget you entered, as long as the week stays within a limit [M]. With a 50 USD daily budget, spend on a single day can range from 37.50 to 62.50 USD [M]. That is 25% below and above the entered figure (50 x 0.75 = 37.50; 50 x 1.25 = 62.50) [I]. Over seven days the average is 50 USD per day, and weekly spend cannot exceed 350 USD [M]. The week runs Sunday to Saturday, and the cap is seven times the daily budget [M].

Worked example: daily budget 50 USD. Monday a strong auction day: 62.50 USD. Tuesday weak: 37.50 USD. Both are allowed. If the first six days add up to 340 USD, only 10 USD is left under the 350 USD weekly cap for the seventh day [I].

Decision it drives: judge budget use over the week, not day by day, and do not read a 62.50 USD day as an overspend [I]. A platform page states Dynamic Daily Budget is available for Traffic, Lead Generation, App Promotion, Web Conversions, Product Sales, and, with limited availability, Reach and Video Views [M] ([source](https://ads.tiktok.com/resources/help/article/about-dynamic-daily-budget?lang=en)).

Sources: F340, F341, F342, F490

#### Goal-based automatic budget increase (Smart+)

This setting raises the daily budget by itself during the day when the campaign is doing well. It is not yet available to every advertiser [M]. It works only with Target ROAS and Target Cost per Result bidding [M]; the performance rule below also names Minimum ROAS [M]. (ROAS, return on ad spend, is revenue divided by ad cost.) The toggle sits at campaign level when CBO is used, or at ad group level [M].

Two conditions must both be true [M]:
1. Performance condition. For Target Cost per Result, actual CPA must be within the target bid [M]. For Minimum or Target ROAS, actual ROAS must meet or exceed the ROAS bid [M].
2. Budget condition. At least 90% of the daily budget must already be spent [M].

When both hold, the daily budget rises by 20% of the original budget [M]. Each automatic step is 20% of the original amount, not of the current amount [M]. The budget can rise up to 10 times in one day [M]. The next day the budget goes back to the last amount you entered manually [M].

Worked example [I]: daily budget 100 USD, Target Cost per Result 10 USD. By midday 90 USD is spent (90% of 100) at an average CPA of 9 USD (within 10). Both conditions are met, so the budget becomes 120 USD (100 + 20% of 100). Each further step adds another 20 USD. After 10 steps the budget is 300 USD, the most it can reach that day. Tomorrow it starts again at 100 USD.

Defaults [M]:

| Situation | Default |
|---|---|
| CBO on a daily budget, new campaign | On |
| CBO on a daily budget, copied campaign | On |
| CBO on a daily budget, existing campaign | Off; can be turned on during delivery |
| CBO off, budget at ad group level, new campaign | On |

Why it behaves this way: the 90% rule shows the campaign can actually use more money, and the CPA or ROAS rule shows more money is still bought at an acceptable price [I]. The size of each step and the daily cap keep one good hour from multiplying spend [I].

Mistake to avoid: leaving the toggle on and not noticing it is on for new and copied campaigns. A copied campaign can spend up to three times its entered daily budget on a good day [I].

Sources: F380, F381, F382, F383, F384, F385, F386, F387, F388, F389, F390, F391, F392, F582

#### Safe Budget Increase with Smart+ Bid Protection (Maximum Results)

**Maximum Results** is a bidding strategy where the system spends the budget to get as many conversions as it can, with no cost limit; this is why CPA can swing when you scale [M]. Leaving the Target CPA field blank selects Maximum Results [M].

[**Safe Budget Increase**](14-glossary.md#safe-budget-increase) is an optional feature for advertisers on Maximum Results [M]. It may not be available to every account, and availability depends on objective, campaign setup, budget strategy and optimization goal [M]. To turn it on you set three things: a base daily budget, an extra daily budget and a target cost per result [M]. The extra budget is the room the system may use on top of the base [I].

The protection that goes with it, called Smart+ Bid Protection, triggers on performance when actual costs exceed 1.2 times the bid [M]. It covers every calendar day on which Safe Budget Increase is enabled, starting the day the campaign first uses it [M]. The incentive is calculated separately for each eligible day [M]. The pages do not give a compensation formula for this feature; the only formula found is the lead generation one below. See "What is not known".

Placement condition: CBO campaigns can use all placements, and non-CBO campaigns must include TikTok among their placements [M].

Things that make a day ineligible [M]: turning off Safe Budget Increase; decreasing the increased budget or the base budget; pausing or deleting the campaign; all creatives rejected; insufficient balance; risk control issues; account suspension or blocking; or any other violation of the incentive terms. Eligibility is checked day by day, and such an action removes eligibility only on the day it happens; the campaign may qualify again on a later day [M]. Ad credits arrive automatically in the same ad account, and only when every requirement is met [M].

Worked example from the platform: base budget 1,000 USD and an increase of 500 USD. If the campaign spends only 900 USD, it did not use the increased budget, so there is no compensation, even if the billing ratio is above 1.2 [M]. The lesson is that the budget above the base must actually be used [I].

Where to look: open Campaigns in the left navigation. Non-CBO campaigns use the Ad group tab; CBO campaigns use the Campaign tab [M]. The status icon sits next to the ad group name, and the View history button lists earlier status updates [M].

Sources: F365, F366, F367, F368, F369, F370, F371, F372, F373, F374, F375, F376, F377, F378, F379, F434, F442, F641, F726, F727

#### Smart+ Bid Protection for cost-per-result and ROAS bids

If an eligible campaign misses certain CPA or Minimum ROAS thresholds, TikTok automatically repays part of the gap as ad credit in the same ad account [M]. Full Lifecycle Bid Protection is the default; only bidding strategies it does not support yet use the Learning Phase version [M]. The page says protection now covers the whole campaign duration, not only the first 3 days [M]. The "investment buffer" triggers automatically when actual costs exceed 1.2 times the bid [M]. For non-CBO campaigns, the incentive is calculated at ad group level, not campaign level [M].

Where to look: Campaigns tab, then Ad group; each ad group name shows a status icon, and View history opens a log of status changes and credit payouts [M].

Rules on credit [M]: credits are issued directly to the ad account; they can be used only for ads in that account and cannot be withdrawn or transferred; TikTok may revoke them if it detects unusual behavior, fraud or violations of its terms.

Lead generation version (not yet available to every advertiser, and offered in regions shown as Global in Ads Manager) [M]. Conditions: the ad group has run at least 3 full consecutive days from its first impression, has at least 2 conversions per day, and the daily billing ratio is above 1.2 times the Target Cost per Result bid [M]. The incentive is calculated for each day the campaign is online [M]. Decreasing the campaign or ad group budget, or changing the ad group minimum budget, cancels that day's incentive [M].

Formula [M]: incentive = budget consumed - (Target Cost per Result bid x 1.2 x conversions).

Worked example [I]: an ad group spends 600 USD in a day and gets 40 conversions on a bid of 10 USD. Actual CPA is 600 / 40 = 15 USD, which is 1.5 times the bid, above 1.2. The cost the system accepts is 10 x 1.2 x 40 = 480 USD. The incentive is 600 - 480 = 120 USD of ad credit. If the cost were 470 USD (ratio 1.175), the ratio would be under 1.2 and nothing would be paid.

The lead generation page and the general bid protection page word the time window differently (3 full days required to qualify, versus "whole campaign duration"). A platform page states bid protection was expanded from the first 3 days to the campaign's entire duration [M] ([source](https://ads.tiktok.com/resources/help/article/about-smart-plus-bid-protection?lang=en)), and the lead generation page requires the ad group to run at least 3 full consecutive days from its first impression [M] ([source](https://ads.tiktok.com/resources/help/article/about-smart-plus-bid-protection-lead-generation?lang=en)); no page found explains how the two combine.

Sources: F393, F394, F395, F396, F397, F398, F399, F400, F401, F402, F403, F404, F405, F406, F407, F408, F409, F410, F411, F728

#### ROI protection for GMV Max

GMV Max is TikTok's automated campaign type for TikTok Shop sellers. Here **ROI** means gross revenue divided by ad cost [I]. [**ROI protection**](14-glossary.md#roi-protection) gives ad credit back when a GMV Max campaign's ROI falls well below the daily target.

Eligibility [M]:
- ROI is below 90% of the daily target ROI.
- More than 20 daily orders.
- Only the most recent 60-day history is reviewed, in the ad account's time zone.
- For Product GMV Max, raising the Target ROI by hand, or lowering it more than once in a day, makes that day ineligible. For Live GMV Max, adjusting the Target ROI by hand more than 2 times does the same.
- Pausing or deleting the campaign makes the day ineligible.
- It does not apply when the shop, ad account or ads are suspended or stopped for any reason, to the boost budget for LIVE viewer boost, or on days when campaign products are edited.

Formula [M]: credit = total cost - total gross revenue / (daily ROI target x 0.9). I read this as total cost minus [revenue divided by (target x 0.9)] [I]. The second term is the cost at which the campaign would have hit 90% of the target, so the credit is the cost above that level [I]. If several ROI targets apply in the same hour, the lowest is used [M]. In Promotion day mode the Promotion day target ROI is used [M]. The credit is calculated per campaign, and the page says it applies for the whole life of the campaign [M].

Worked example [I]: daily target ROI 3.0; the campaign spends 1,000 USD and earns 2,000 USD gross revenue, so ROI is 2.0. The line is 0.9 x 3.0 = 2.7, and 2.0 is below it. With more than 20 orders, the credit is 1,000 - 2,000 / 2.7 = 1,000 - 740.74 = 259.26 USD.

Timing: run GMV Max for at least a full day for most benefit [M]. A newly created campaign that meets the conditions is covered for its creation day even if it has not run 24 hours [M]. The credits are subject to the TikTok Ad Credit Terms [M].

Mistake to avoid: changing the Target ROI repeatedly through the day to "help" the system. That is exactly what removes eligibility [I].

Sources: F349, F350, F351, F352, F353, F354, F355, F356, F357, F358, F359, F360, F361, F362, F363, F364

#### Other GMV Max budget settings

| Feature | What it does |
|---|---|
| Maximize Net Sales | Needs no daily budget or ROI protection settings; only the ROI target is set. If an order is returned or canceled, its ad cost is refunded to the billing account. [M] |
| Promotion days | Raises budgets by 50% by default and lowers the ROI goal by 10%, 20% or 30% during shopping events. The promotional ROI goal is the lower of the average ROI of the last 7 non-promotional days and the ROI you entered. A default calendar of shopping festivals comes with it; dates and ROI targets can be changed. [M] |
| SNS Optimization Mode | Excludes recurring orders from gross revenue and ROI. With the same ROI goal, delivery and ad cost may fall. Ads Manager may warn that the goal is too high; if recurring orders are a large share of revenue, lower the ROI goal to keep volume. [M] |
| Campaign health label "Limited" | ROI is strong but the campaign runs out of budget before the day ends. Consider raising the daily budget or topping up the balance. The label may lag after a change. [M] |

Promotion day worked example [I]: daily budget 200 USD, entered ROI target 4.0, recent 7-day non-promotional average ROI 3.2. The promotional ROI goal starts from the lower value, 3.2, and the budget rises by 50% to 300 USD. How the 10/20/30% reduction combines with the "lower of" rule is not explained on the page.

Sources: F336, F337, F338, F343, F344, F345, F346, F347, F412, F413, F414, F415, F500

#### Scaling a budget without breaking CPA

| Situation | What the help pages say |
|---|---|
| Maximum Results ad group, want more spend | Maximum Results has no cost controls, so CPA can fluctuate when scaling [M]. Either create additional ad groups with the same bid strategy rather than raising the budget [M], or first switch the ad group to Target Cost per Result using Hybrid Bidding, then raise the budget [M]. |
| After a CPA spike | Switch from Maximum Results to Target Cost per Result with Hybrid Bidding instead of pausing or ending the ad group [M]. |
| Existing Target Cost per Result ad group | Raising the budget keeps actual CPA aligned with the target bid at higher spend [M]. |
| Max Delivery (GMV Max) | Raise the budget gradually, by 30% a day [M]. In Target ROI mode, budget is spent only if the target ROI is met; sellers who need a stable ROI are advised to use it as an always-on strategy [M]. |
| Stable CPA preference | Target Cost per Result bidding is recommended for CPA stability [M]. For a new ad group, enter the target CPA in the bid field under Bidding and Optimization [M]. |

Hybrid Bidding lets an active ad group switch between Maximum Results and Target Cost per Result without a new ad group [M]. It does not currently support TikTok Shop or Value Based Optimization [M].

Stabilized CPA Delivery is a limited-availability mode inside Maximum Results that keeps daily CPA swings inside a range [M]. If it does not show up in Maximum Results, it is not available to you [M]. It does not support Click optimization or Value-Based Optimization, nor DC campaign types (the pages do not expand "DC") [M]. Right after a budget increase its costs are relatively lower than Maximum Results for a few days, and it controls CPA better as the budget grows [M].

Worked example of the 30% rule [I]: Max Delivery budget 100 USD. Day 1 raise to 130; day 2 to 169 (130 x 1.3); day 3 to about 220.

Starting budgets stated by the pages: at least 10 times average order value (AOV) per day for Max Delivery [M]; at least 30 USD daily ad group budget for a first e-commerce web conversion campaign, with APAC advertisers able to try about 20 USD [M]; a minimum budget that supports 10 conversions a day for Smart automotive ads [M]. Worked example [I]: AOV 25 USD gives a Max Delivery start of 250 USD a day. The pages say that the Recommendations tool offers performance-based suggestions for accounts, campaigns, ad groups and ads [M].

Sources: F348, F429, F430, F431, F432, F434, F435, F438, F439, F440, F441, F442, F443, F444, F455, F416, F417, F418, F419, F420, F421, F532, F542, F584, F596, F597, F601

#### TikTok's own ROI protection example (checked 2026-12-18)

The ROI protection page (last updated December 2026) works one example: a campaign runs from 10 a.m. to 12 p.m. with an ROI target of 10, gross revenue 200 and cost 10 in the first hour, and a target of 5, gross revenue 100 and cost 50 in the second. The daily ROI target is total gross revenue divided by the sum of each period's gross revenue over its target, which gives 7.5, and the credit is 60 minus 300 divided by 6.75, which is 15.56 [M]. The credit leaves the day's cost at the level that would have given 90% of the daily target [I]. Creative boost budgets and LIVE viewer boost budgets are not covered [M]. The recomputation is in [maths/gmv-max-smart-plus](maths/gmv-max-smart-plus.md).

Sources: F994, F993, F997

### 2.5 Automatic creatives and Automate Creative

A creative is the video, image or carousel a viewer sees, together with its text. Designing creatives is covered in module 06; this section covers what the system chooses, generates or changes on its own. An [**automatic creative**](14-glossary.md#automatic-creative) here means any creative asset, text, format or enhancement that Ads Manager picks, builds or alters for you, as opposed to one you upload and fix. The platform offers several separate features of this kind, with different names, eligibility and controls. They are easy to confuse, so the table comes first.

| Feature | What it does | Where it works | Can you control it? |
|---|---|---|---|
| Combining assets in Smart+ ads | Builds ads from combinations of your videos and texts and delivers high performers automatically [M] | Upgraded Smart+ ad creation [M] | Add one creative and one text per ad to fix the pair [M] |
| Recommended Creatives | Suggests, and can auto-add, AI-generated and website-derived assets [M] | Smart+ campaigns only; web and lead generation objectives only [M] | Approval options (see below) [M] |
| Auto-selected creatives | Picks existing videos with performance potential for your destination, refreshed in real time [M] | Smart+ only; all app and gaming advertisers and select lead generation advertisers [M] | Review and reject videos; switch to custom selection [M] |
| Automate Creative | Applies optimization features such as audio effects to your videos [M] | TikTok, TikTok Ad Network and Global App Bundle placements [M] | Set at creation; cannot be changed after publishing [M] |
| Auto-generated videos (Product GMV Max) | Makes videos for eligible products and adds them to delivery [M] | Product GMV Max [M] | Publish mode Automatic by default [M] |
| Generate with AI | Suggests up to 10 creatives [M] | Selected advertisers only [M] | Add or remove suggestions [M] |

Sources: F466, F467, F468, F469, F470, F471, F472, F473, F474, F475, F477, F478, F492, F493, F506, F507, F508, F537, F538, F557, F558

#### Combining assets in Smart+ ads
In the upgraded Smart+ flow an ad inside an asset group is a container that combines videos or images, text, music, call-to-action buttons, a URL and product sets [M]. The system forms ads from combinations of your videos and ad texts and delivers high-performing combinations automatically [M]. An ad supports up to 50 creatives and 5 texts [M]. If you want one fixed pair of creative and text, add only one creative and one text to that ad [M]. On the Campaign List page, asset groups can be edited, viewed, copied, renamed, previewed and logged, and creatives can be turned on or off or previewed, singly or in bulk [M].

Why it works this way: with 50 creatives and 5 texts the number of possible pairs is large (up to 250, 50 x 5) [I], and the system learns which pairs get results so you need not test each pair by hand [I]. The cost is control: you cannot read the result of one pair as a test unless you fix the pair.

Sources: F465, F537, F538, F606, F672

#### Recommended Creatives
When you add a destination URL, a Recommended tab appears in the Add creative window and suggests assets drawn from your website content and recent performance [M]. Rules [M]:
- Smart+ campaigns only, and only web and lead generation objectives. App promotion objectives get auto-selected creatives only for select customers.
- The URL must be a valid single-product URL; multi-product URLs are not supported yet.
- A URL used for the first time may need about 24 hours before AI-generated creatives are ready.
- Strategies used, depending on objective, language and assets: Remix, Hook/Avatar, Music, Caption and Add CTA (call-to-action).
- Some recommendations depend on related Creative Library assets and on TikTok for Business authorization.
- Music added or refreshed comes from commercially appropriate sources, such as the Commercial Music Library where applicable.
- Advertisers should review the final creatives before publishing.

Labels: creatives generated for you are labeled as AI-generated and carry watermarks, an invisible one and, where required, a visible label [M]. This is the Recommended Creatives page, about creatives TikTok generates for you; AI content you supply yourself falls under the disclaimer rules in [module 06, Labelling AI content](06-creative.md), where the AI-generated content disclaimer is described as mandatory for AI-generated, synthetic or manipulated media but applying to an ad when the page's listed conditions are all met (Add disclaimers page, read 2026-12-05) [M]. When unsure, label it. [I]

Approval and auto-add controls. Where approval controls are available, the options for suggested assets are Add upon my approval, Auto-add and notify, or Don't Add [M]. The auto-add approval setting is optional and lets you review each creative before it enters delivery; with it on, a daily batch summary lists creatives waiting for review [M]. Auto-add adds new creatives without replacing ones you selected manually, and paused or deleted creatives are not restored automatically [M]. The toggle refreshes creatives during delivery [M]. Replenishment depends on valid product information, related historical assets, account authorization and supported languages [M].

Approving Creatives from TikTok is a separate review flow. Its first version covers only auto-generated creatives, is still rolling out and may reach only some users [M]. It starts only when the "Auto-add AI-generated assets to live campaign" toggle is on and the "Require review before use" box is ticked on the Recommended tab [M]. An approved creative can be reused in other campaigns with the same destination URL [M]. Approvers can open the review page without an Ads Manager account [M].

Sources: F460, F461, F462, F463, F464, F506, F507, F508, F509, F510, F511, F512, F513, F514, F515, F516, F517, F518, F519, F520, F521, F528, F536, F539, F541, F605, F639

#### Auto-selected creatives
Auto-selected creatives are available only inside Smart+ campaigns [M], for all app and gaming advertisers and select lead generation advertisers [M]. Videos are chosen for performance potential for the ad destination [M] and refreshed in real time during the campaign [M]. Creator content sources are TikTok One production, Content Suite videos and specific video codes [M]. Controls: you can review and reject any auto-selected video [M] and exclude videos by content source, creator, caption text, creation date or individual video [M]. To turn the feature off, switch to custom selection from the top right of the creative assets menu [M].

Sources: F470, F471, F472, F473, F474, F557, F558, F559, F560, F561, F562

#### Automate Creative
Automate Creative applies AI enhancements to creatives you supply. Examples: it may insert audio effects at key selling points and major transitions within the first 15 seconds of videos [M]. Some other enhancements are being tested for only a portion of advertisers [M].

Support: TikTok, TikTok Ad Network and Global App Bundle placements [M]; non-Spark video and carousel ads, and push Spark Ads [M]. Split testing is not supported with it yet [M].

Steps to use it [M]:
1. Finish the ad group settings.
2. Under Ad creatives (or Creative assets), turn the Automate Creative toggle on.
3. To customize, select optimization features, using Select all or the box at each feature's corner, then Confirm.

The toggle is hidden when settings are unsupported, for example manual TikTok Ad Network or Global App Bundle placement without TikTok placement [M]. After a campaign is published, Automate Creative cannot be changed, including switching it on or off; use a new campaign for different settings [M]. This is the decision to make before publishing, not after [I].

Sources: F475, F476, F477, F478, F479, F480, F481, F482, F483, F484, F485

#### Automatic enhancements and generated assets
- Automatic AI-powered enhancements are recommended when you have limited creative assets or resources [M]. Default automatic backgrounds apply generative AI backgrounds to products with plain backdrops [M]. Automatic background requires the catalog creative setting to be Image [M].
- Collage Carousel (catalog ads) shows up to four images at once, applies only to the Carousel format on the TikTok placement, is on by default at ad level and can be switched off per ad [M]. Settings are under Automatic enhancements and display options, via the pencil icon [M].
- For travel catalogs, the auto-select creative toggle is on by default and generates carousel and video formats from catalog images and videos [M].
- In campaigns with 20 or fewer products, every SKU is mapped to each video automatically (Amazon product set catalog ads) [M].
- Generate with AI is rolling out to selected advertisers and appears only when available to you [M]. It picks up to 10 suggested creatives [M]. AI-generated videos are labeled as such; other recommended videos come from videos you uploaded before [M]. The URL you give must point to a page with at most one item or product [M].
- AI-generated content disclaimer: an ad needs it only when all of a list of conditions are met, including being a TikTok ad [M]; the option does not appear if any placement other than TikTok is selected [M].
- AI-generated call-to-action text is turned on with the AIGC CTA toggle under Automatic enhancements [M].
- The ad creative step of a Search Ads campaign offers three automations: recommended creative, auto creation and auto enhancement [M].

Multilingual tool: when on, ad audio and captions are translated for each user by their device language [M]. It supports every eligible placement except Search when all eligible placements are included, and only the TikTok feeds (For You and profile feed) with manual placement [M]. No changes to campaign, ad group or ad creative parameters are allowed during the campaign [M]. Supported languages are shown by hovering the tooltip next to the toggle and opening the demo link [M].

Sources: F422, F448, F489, F492, F493, F545, F548, F563, F564, F565, F566, F567, F568, F569, F576, F607, F608, F610, F676, F677, F678, F428, F529, F547, F730, F731

#### Identity: where automatic creatives appear
Ads can still use your own creatives, linked-account posts or authorized creator posts [M]. Turn on "Show through ads only" so new ad creatives do not appear on the organic profile [M]. Linking TikTok accounts through Business Center is recommended over linking in Ads Manager [M].

Sources: F486, F487, F488

#### GMV Max creative supply
For GMV Max the creative pool is videos tied to products. Shop Creative Hub includes videos posted with one of your product links [M]. Bulk upload accepts up to 50 videos at a time and 10,000 a month; product anchor linking can start for up to 200 videos per product [M]. For LIVE GMV Max, all available videos from the selected TikTok account are used by default as video-to-LIVE creatives [M]; up to 10 can be set as preferred videos, and the gallery sorts by posted time by default [M]. The best practice is to add at least 50 to 70 videos in "In queue" status [M]. Marketing account videos need the Official TikTok Account as the LIVE source; they are on by default, with all authorized marketing accounts under the store pre-selected, and an unauthorized account shows but cannot be chosen [M]. Product-video linking is limited to selected accounts and on by default in the Creative Library [M]; linked products are not guaranteed to show on product cards, and suggestions for new videos may take up to 48 hours [M].

Sources: F452, F497, F498, F499, F504, F505, F522, F523, F530, F531, F552, F635, F636, F640

### 2.6 Copying and duplicating campaigns

To [**copy**](14-glossary.md#copy) (also called duplicate) is to create a new campaign object from an existing one so that its settings carry over and you only change what differs. Copying exists at the ad group and ad levels in the help pages found. The pages do not describe a copy-campaign function or a conversion of an existing campaign to Smart+; see "What is not known".

#### Copying an ad group
Rules [M]:
- Only ad groups that have passed ad review can be duplicated.
- One ad group is duplicated at a time, with up to 20 copies per action.
- Duplicating to a manual campaign copies only manual ad groups.
- Copies and ads are auto-saved as drafts if you leave the creation flow before publishing.

Placement is set when the ad group is created and cannot be edited afterwards, according to an agency blog quoting the platform's placement page [P]. If that is right, copying is the route to a different placement; the placement page itself was not read directly [I].

Why copy at all: a copy keeps the audience, budget, bid and optimization settings, so you can test one change (a bid strategy, an audience) in a separate ad group without touching the one that works [I]. Scaling Maximum Results the platform's way is also by copying: it recommends creating additional ad groups with the same strategy instead of raising budgets [M].

Sources: F534, F585, F586, F587, F588, F443, F444, F603

#### Copying an ad
Rules [M]:
- Ads in review or rejected status cannot be duplicated.
- An ad cannot be duplicated to or from a campaign running a split test, and the split test feature cannot be turned on during duplication.
- Duplicated ads go into review; the original's performance is not affected.
- The destination can be a new or existing ad group, or a new or existing campaign.
- Duplicating into an ad group with a different placement can change settings and remove elements such as videos or images.

Limits: an ad group holds at most 50 ads, so if it already has 10, you can create up to 40 duplicates (50 - 10) [M]. A different page, about asset groups in Smart+, states that an ad group can have up to 30 unique ads [M]. The two pages disagree on the number or apply to different cases; the pages do not say which. Plan to the lower limit for Smart+ campaigns [I].

Sources: F575, F589, F590, F591, F592, F593, F594, F595

#### What copies carry in budget and bid settings
- New or copied campaigns with CBO on a daily budget start with the goal-based automatic budget increase toggle on [M], so a copy can raise its budget automatically (see 2.4).
- With CBO off and budget at ad group level, the toggle is on by default for new campaigns [M].
- The campaign-level budget rule applies to copies: same optimization location, goal, event and target CPA in every ad group [M].
- Manual campaigns use ad group budgets with different budget and bid settings per ad group; fully automated campaigns treat a per-ad-group spend target as an aim only [M].
- Starting budget guidance for a first campaign: at least 30 USD daily ad group budget [M].
- Bid strategy can change in place; Hybrid Bidding moves an active ad group between Maximum Results and Target Cost per Result without a new ad group [M]. The preferred scaling method for an existing Maximum Results ad group is to switch it to Target Cost per Result with Hybrid Bidding and then raise the budget [M]; after a CPA spike, switch rather than pause [M].

Sources: F383, F445, F582, F584, F596, F597, F598, F599, F601

#### Ad-level reporting and tracking after copying
In the upgraded Smart experience, ad-level data is not reported to mobile measurement partners (MMPs), because the structure is different [M]. The campaign-level URL macro for the campaign ID is __CAMPAIGN_ID__ [M]. New ad-level macros are __ADID_V2__ (ID) and __ADID_V2_NAME__ (name) [M]. Campaign and ad group structure cannot be bulk uploaded by file [M], so copying inside Ads Manager is the only bulk route found [I].

Automated rules can be applied to "objects" at different levels; in the platform's example, with five ad groups as objects and one shared rule, only the ad group whose lifetime cost reaches 100 USD is turned off [M]. The rest of the example (the rule's condition) is not in the material found.

Sources: F578, F579, F580, F581, F673

### 2.7 Playable ads and other ad formats in structure

An ad format is the shape of the ad the viewer sees. The objective and the optimization location (where the person is sent: website, app, TikTok Shop and so on) decide which formats are open to you. Exact creative specifications are in module 06; this section lists what each format needs from the campaign structure.

#### Optimization location by objective
Optimization location is where the conversion you want happens [I]. By objective [M]:

| Objective | Locations the pages list |
|---|---|
| Traffic | Website, App, TikTok Shop, TikTok Page, Instant Messaging Apps, Phone Call |
| Website Conversions | Website or TikTok Instant Page |
| Pre-register app promotion | Website or TikTok Instant Page |

Landing Page View is a Traffic optimization option using Cost Cap (Target CPA) with OCPM bidding [M]. Global App Bundle placement does not support TikTok Instant Page for Website Conversions [M].

Sources: F622, F623, F624, F456, F665

#### Playable ads
A [**playable ad**](14-glossary.md#playable-ad) lets the viewer try a small interactive piece of an app, usually a game demo, inside the ad before deciding to install [I]. It is built as an HTML5 package. The call-to-action button appears after a few seconds, inviting the user to play [M]. Performance data is available at creative and ad group levels [M]. TikTok Ad Network playable ads are available only where that placement exists, in Rewarded video and interstitial video formats [M]. Pangle playable mechanics are compatible with TikTok playables [M].

Technical requirements the help page lists [M]:

| Requirement | Detail |
|---|---|
| Package | A .zip file, under 5 MB after compression |
| Entry file | The main HTML file in the top-level directory named index.html |
| Config | A config.json file in the top-level directory |
| Orientation value (playable_orientation) | 0 landscape or portrait, 1 portrait only, 2 landscape only |
| Click-through | The material must authorize click-to-jump by giving access to the js-sdk front end; place the js-sdk script tag at the bottom of body, before your own JavaScript. Pangle calls the app store on conversion click, so js-sdk access is required |
| Devices | Must support several device types |
| Do not | Use mraid.js format; contain JS redirects; make any HTTP requests |
| Loading | TikTok recommends splitting the material into smaller pieces with accelerated parallel downloading |

Preview: playables can be checked only in preview, and jumping to the App Store is not supported there [M]. When previewing in a browser, material with video, audio or effects needs a click on the screen to play [M]. Content rules: execution should match the quality of your video creatives, gameplay must match your app, and download prompts must not be disguised [M].

Why the "no HTTP requests" rule: a playable must run from the one package without waiting on outside servers [I]; the page states the rule, not the reason.

Sources: F602, F651, F652, F680, F681, F682, F683, F684, F685, F686, F687, F688, F689, F690, F691, F692, F693, F694, F695, F696, F697, F698

#### Carousel and catalog formats
- Carousel ads can use automatic placement or TikTok-only placement; choosing automatic filters out TikTok Ad Network and Global App Bundle traffic [M]. Saved carousel assets come from the Carousels sub-tab of the Creative Library at ad level [M]. In a Video Shopping Ads carousel, each image can be tapped through a product tag to a product link [M].
- Catalog items need minimum fields: a Generic Catalog item needs name, image and item ID [M]; an O2O (online-to-offline) catalog item needs listing_id, title, description, availability and image_link [M].
- Buy with Prime and Multi-Channel Fulfilment do not support the Catalog Video format yet, so the auto-generated catalog video ad is deleted in manual setup [M].
- Smart automotive: up to 20 products per creative, for video and Carousel; dynamic ranking recommended when choosing specific products [M]. Deep funnel optimization (lead quality improved through CRM postback) can be toggled on with an Instant Form [M].

Sources: F437, F533, F540, F642, F667, F671, F674, F543, F544, F670

#### Product information variations and info cards
Product information ad variations appear only if the feature is available to your account, and do not yet support TikTok Shop or Travel and Entertainment catalogs for Sales objectives [M]. Fields: 1 to 10 product main image candidates (recommended 800 x 800 pixels), 10 to 15 selling point candidates, selling points limited to 10 entries of 0 to 25 characters; each field is optional [M]. If all are empty, the system generates them from the URL, Pixel and historic content, and shows them for your confirmation before activation [M]. Image, title and selling points can produce CTA, Anchor, Info card and Product card variations [M]. The system may change the display format based on performance [M]. Scan previews show one randomly chosen variation [M]. Review selling points regularly, especially after updating third-party platforms or your website [M].

Info cards: in testing, selected advertisers only [M]; recommended image 800 x 800 pixels [M]; titles up to 25 characters, longer ones cut off [M]; for Product Sales cards, product information is pulled automatically from the catalog [M].

Sources: F494, F495, F503, F612, F613, F625, F626, F627, F628, F629, F630, F631, F632, F633, F634

#### Instant Pages, multi-link ads, lead forms and message ads
- Instant Page builder: at ad or ad group level for Traffic, Website Conversions, Reach or Video Views campaigns [M]; not available within Newsfeed App Series manual placements [M]. Templates: Customize, Products for sale, Brand story, Introduction and Brand pitch, Trailer, Showtimes and Multi-Destination [M]. The header stays at the top and its size cannot be changed [M]. A button can be made the conversion event to optimize for with the add button click conversion toggle [M]. A carousel holds up to 10 images [M]. Coupon discount is entered as a percent off [M].
- Multi-link ads need account access granted by a TikTok representative [M]; 3 sub images, each with its own destination link (website link, deeplink, product listing or product description page) [M]; images 1:1 and at least 750 x 750 pixels [M]; only website URLs can be previewed [M]; multiple hero images only for carousel [M]; keep important visuals away from the bottom in video [M].
- Lead forms (Question/Card form): Card layout needs at least one personal information question, grouped on one page near the end [M]; a company name and privacy policy link [M]; a required Final Page [M]; Welcome Page title up to 50 characters, background JPG, JPEG, PNG or GIF up to 5 MB, logo recommended at 1080 pixels [M]. In the EEA and UK the privacy policy must explain the legal basis for using personal data [M]; explain consequences where data is needed for contractual or legal reasons [M]; local laws may require specific contact details [M].
- Direct Messaging Ads: the Leads goal needs auto lead capture on [M], which needs a privacy policy with company name, registered address and business email that passes review [M]. Leads is available only in Southeast Asia: both account and target countries must be among Indonesia, Singapore, Malaysia, the Philippines, Thailand and Vietnam [M]. "Only show as ad" keeps the creative off the profile page [M].
- Call Ads: the only optimization goal supported is Click; ads targeting US users need a US-based phone number [M].
- Reach and Frequency Display Card traffic can go to an internal TikTok page such as the profile [M].
- Android App Install: the Download Card is selected automatically and can be unchecked; Ads Manager picks the best combination of selected formats [M].

Sources: F450, F451, F453, F454, F553, F554, F555, F614, F615, F616, F617, F618, F619, F620, F621, F643, F644, F645, F646, F647, F648, F655, F656, F657, F658, F659, F660, F661, F662, F663, F664, F675, F679, F549, F550

#### Placements that come with other choices
| Placement | Rule |
|---|---|
| Automatic placement | The default; depending on region it may include non-TikTok partner surfaces via the TikTok Pangle (TikTok Ad Network) [M]. TikTok Ad Network cannot be used with the Value optimization goal [M] |
| Friends feed | Same format as For You page ads; included automatically with For You Feed; supports CPM, oCPM and CPC [M] |
| Profile Feed | Included automatically with For You Feed; certain account types' profiles are not eligible; a Profile Feed Exclusion List avoids specific profiles [M] |
| Mini Drama Feed | Included automatically with For You Feed; cannot be opted out; opens when a user taps a Mini Drama video [M] |
| PineDrama | Eligible campaigns in countries where it is rolled out include it automatically; ads run between episodes on the For You Page, Drama Tab Feed and Drama Content Feed [M] |
| Lemon8 | Included for eligible campaigns where Lemon8 has rolled out; runs in For You Feed, Search Results Page and Immersive Feed [M] |
| TikTok Lite (Japan and Korea) | Placements cannot be chosen; reporting is combined with others; available only in Japan and Korea; similar surfaces to the main app [M] |
| Multiple location selection | Not available to every advertiser; contact TikTok for access [M] |

Invalid traffic (IVT) protection by DoubleVerify and Integral Ad Science (IAS) is limited to specific placements: DoubleVerify to For You Feed and TikTok Ad Network; IAS to For You Feed, TikTok Ad Network, CapCut and Lemon8; both support in-feed, Top Feed, Spark ads, video shopping ads, Pulse suite and TopView formats [M]. The disclaimer option appears only if TikTok is the only placement [M].

Sources: F339, F447, F501, F502, F496, F525, F526, F527, F551, F609, F650, F718, F719, F720, F721, F722, F723, F724, F725, F732, F733, F734, F735, F736, F737, F583

### 2.8 Search Ads campaigns

[**Search Ads**](14-glossary.md#search-ads) are ads shown in TikTok's search results, matched to what people type. A Search Ads campaign is a separate campaign type in Ads Manager in which you choose keywords, instead of relying on the feed system to find viewers [M]. This is the main structural difference from feed ads: the audience is defined by keywords, not by interests or a broad audience signal [I].

#### Where Search Ads campaigns run and what they support
| Item | What the help pages say |
|---|---|
| Objectives | Web Conversion and Traffic, with Landing Page View optimization [M] |
| Placement | Ad groups are limited to the TikTok search result placement [M]. TikTok Lite (Japan and Korea) search runs only in Japan and Korea [M] |
| Formats | Search Ads Video, Carousel Image Ads and Search Catalog [M]; Search Catalog limited to Sales and Travel and Entertainment [M]. Creatives use standard In-Feed video dimensions, so no custom size is needed [M] |
| Markets | Targeting is limited to the listed countries, plus Rest-of-World advertisers targeting the United States [M]. Web Conversion and Traffic are each available in their listed countries [M] |
| Bulk work | Keywords can be bulk uploaded from an Excel file, using a blank sheet with keywords in column A or the Keyword Template [M]. Campaign and ad group structure cannot be bulk uploaded [M] |

The pages list markets in a table; the list is not reproduced here and may change, so check it in Ads Manager (as of December 2026) [I].

Sources: F673, F739, F741, F742, F743, F744, F748, F749, F750, F751, F754, F755

#### Objectives and optimization
- Web Conversion can be tracked through TikTok Pixel, Events API, or an Instant Page without a pixel [M].
- Traffic uses click-based optimization and needs no pixel or Instant Page [M].
- A Landing Page View counts only when a person clicks the ad and the landing page loads successfully [M]. Landing Page View optimizes with Cost Cap (Target CPA) with OCPM bidding [M].
- Catalog campaigns support E-commerce and Travel and Entertainment catalogs [M]. E-commerce catalog campaigns support clicks, landing page views and conversion as goals; travel catalog supports conversion only [M].
- Learning: for a web conversion campaign to pass the learning phase, aim for more than 20 conversions in the first week [M]; this is the Search Ads figure, and other campaign types use other figures (see the statement in module 01, section 2.6). After about 14 days of stability, consider a lower-funnel conversion event [M]. Reason (stated in the pages as a goal, expanded here): the system needs enough conversions to learn; a deeper event is worth optimizing for only once volume allows [I].

Worked example [I]: at 20 conversions in 7 days the campaign needs about 3 conversions a day (20 / 7 = 2.9). With a 10 USD target CPA, that is at least 30 USD a day spent on the campaign.

Sources: F456, F699, F700, F701, F745, F746, F747, F756, F757, F992

#### Budget and bid
TikTok recommends a budget 20 times higher than your bid [M]. Worked example [I]: bid of 0.50 USD per click gives a recommended budget of 10 USD (0.50 x 20). Ad group budget options depend on the budget strategy chosen at campaign level [M]. Before spending, the Search Ads Campaign Keywords Planner shows search volume, competition and performance prediction [M]. The Search Volume Estimator also counts potential volume from automated keywords once creatives are set [M].

Sources: F449, F600, F717, F729

#### Keywords
Keyword targeting is set and managed only at ad group level [M].

Automated keywords let the system add keywords beyond the ones you entered [M]:

| Point | Rule |
|---|---|
| Default | Off for Key Account holders (who must opt in); on for SMB account holders (who must opt out) [M] |
| Requirement | At least one manual keyword in the ad group before it expands [M] |
| Relation to manual keywords | They add to manual keywords and do not replace them [M] |
| Formats | Video, carousel image and catalog Search Ads [M] |
| Markets | US and all markets where Search Ads campaigns are available, including allowlist markets [M] |
| Notification | None when new automated keywords are added [M] |
| Reporting | One aggregated line for all automated keywords, plus a dropdown of the top 10 highest-spending automated keywords [M]. An ad matched on general relevance may show its search term as unknown [M] |

The platform suggests regularly reviewing search term reports [M]. Decision: because additions are silent and reporting is aggregated, the search term report is the only place to see what the system added; check it, and add wasteful terms as negatives where the product allows [I] (negatives are not covered by the pages found).

Interaction with automatic search placement: a Search Ads campaign works alongside automatic search placement without changing keyword targeting [M]. When a search query matches a keyword in a search campaign, that campaign takes priority over automatic search placement [M]. Multilingual translation does not apply to Search [M].

Sources: F704, F705, F706, F707, F708, F709, F710, F711, F712, F713, F714, F715, F716, F730, F740, F752, F753

### 2.9 Disclaimers, standard events and conversion locations

This section collects the setup details that sit between "I picked an objective" and "my campaign can run": where a disclaimer goes, which identity an ad uses, which events and locations the system optimizes toward, and how the naming of those events changed. Read it as a checklist of things that block or change a campaign if they are wrong.

#### Conversion location and optimization goal

A [**conversion location**](14-glossary.md#conversion-location) is the place where you want the result to happen: a website, an app, a lead form inside TikTok, and so on. An [**optimization goal**](14-glossary.md#optimization-goal) is the action the delivery system is told to find more of (for example clicks, a purchase, or the total value of purchases). The two settings are linked: the platform's help pages say the conversion locations offered depend on the optimization goal selected [M]. One help page defines "optimization location" as the place (website, app, Instant Form and so on) where Ads Manager directs optimization efforts [M]. The pages use "optimization location" and "conversion location" in similar roles; no page found says they are the same setting under two names, so treat them as closely related [I].

Why the system behaves this way: the delivery system needs a place where it can observe the result. For a website, the observation comes from tracking code you install; for an app, from the app's tracking code; for a lead form, from the form itself. If the location has no tracking, the system has nothing to learn from, which is why the pages keep tying a location to a data source [I].

What the help pages state for each setup:

| Setup (as named on the help page) | Location | Goals offered or required | Data source and notes |
|---|---|---|---|
| Website campaign | Website | Clicks, Conversion or Value [M] | TikTok Pixel, Events Web API and Advanced Matching can be used to optimize delivery and track performance [M]; a TikTok Pixel is required to run a website conversion campaign [M] |
| Website destination, general | Website | A pixel and optimization events, or Click optimization [M] | Chosen in the ad group setup [M] |
| App promotion | App | Installs or other in-app events [M] | Apps can be added to Events Manager or set during campaign creation [M] |
| App with a custom conversion | App | A saved custom conversion can be chosen as the optimization goal [M] | Built from existing App Standard events (see below) [M] |
| Collage Carousel (catalog) | Web, App, or Web & App [M] | Click, Conversion, Value [M] | Events: View Content, Add to Cart, Complete Payment [M] |
| Website lead campaign | Website (set Optimization to Website) [M] | Optimize for at least 3 event types [M] | Website form conversion [M] |
| Lead campaign with multiple location selection | Several conversion locations chosen together [M] | Options depend on the goal [M] | Delivered on a CPM basis (cost per thousand impressions), not per-channel spend or cost per lead [M] |
| Manual Amazon catalog ads | Pixel (set under Data connection) | Goal fixed to Conversion with a relevant pixel selected under Data connection [M] | See 2.10 [M] |
| TikTok Shop sales campaign | TikTok Shop | GMV Max on by default [M] | See 2.10 [M] |

As of December 2026, the pages found do not give one complete grid of every objective against every location; the table above lists only what individual pages state.

Where it appears in the product: the location and goal are chosen in the ad group setup, and some integrations make the choice mandatory. When creating a campaign through WooCommerce, or when creating ads through a partner store integration, you must choose an Optimization Event [M].

Decision it drives: the goal decides what the system learns from. A Click goal finds people likely to click; a Conversion goal finds people likely to complete the chosen event; a Value goal finds people likely to complete high-value events [I].

Common mistakes: choosing a location with no tracking installed; choosing a goal your data cannot supply; assuming a lead location list is fixed when it changes with the goal.

Sources: F774, F779, F780, F787, F761, F769, F789, F796, F806, F807, F814, F817, F826, F858, F870, F897

#### Website conversion campaigns: pixel, events and a first campaign

A [**TikTok Pixel**](14-glossary.md#tiktok-pixel) is a piece of tracking code placed on your website that reports what visitors do. A **standard event** is a named action (such as View Content, Add to Cart or Complete Payment) the pixel can report.

What the help pages say about starting out:

1. A TikTok Pixel is required to run a website conversion campaign [M].
2. New e-commerce advertisers should start with at least 3 pixel events [M].
3. For a first Website conversions campaign, the best-practice page recommends optimizing for Add to Cart [M].
4. The worked example on the new-advertiser FAQ page says that after 100 View Content events the advertiser can move on to optimizing for Complete Payment [M].
5. If Custom Targeting is used, keep the audience broad using the Audience Size Estimator [M].
6. Registering and running a first campaign works best on a desktop computer [M].
7. Most new ads are reviewed within 24 hours, and a new campaign is submitted for review after setup steps are completed [M]. An organic TikTok account is not required to run ads [M].

Why the order makes sense [I]: events lower in the purchase path (Add to Cart) happen more often than purchases, so the system receives more examples sooner. Once enough examples exist for an earlier event, you can move to a rarer, more valuable event. The pages give the numbers 3 events and 100 events; no page found explains why those numbers were chosen.

A separate terms appendix for a new-advertiser campaign program states that web conversion campaigns need a Website destination, a Conversions goal and the Purchase pixel event [M]. This differs from the Add to Cart recommendation above. The appendix describes conditions of that program, while the best-practice page gives general advice; no page found reconciles the two, so check which applies to your account.

Sources: F788, F789, F790, F791, F792, F795, F935, F942, F943, F949

#### Standard event name updates (ClickButton and PlaceAnOrder)

TikTok renamed some standard events. The platform's help page gives these dates and rules:

| Item | What the page says |
|---|---|
| Web, Offline and CRM name updates | Took effect on May 1, 2025 [M] |
| App name updates | Followed in the second half of 2025 [M] |
| ClickButton and PlaceAnOrder | Keep working until retired in 2027; described as soft-deprecated, removed from documentation in 2025 and sunset in 2027 [M] |
| Adoption | Optional; needed only to align with the new naming standard sooner [M]. Existing setups keep working and need no code renamed [M] |
| Existing events | Stay active; newly created events appear as separate entries in the event list [M] |
| History | Historical data cannot be transferred from ClickButton or PlaceAnOrder to the new events [M] |
| How to add new events | From the Pixel details page in Events Manager, using Custom Code or Event Builder [M] |
| Parameters | When creating new events, configure relevant parameters such as value and currency [M] |

What this means in practice [I]: because history does not carry over and new events appear as separate entries, an advertiser who switches creates a new data series that starts empty. A campaign optimizing on the new entry begins with no history on that entry. The pages say there is no deadline pressure before 2027, so the switch can be timed to a quiet period.

Sources: F797, F798, F799, F800, F801, F802, F803, F945, F946

#### Custom conversions for apps

A [**custom conversion**](14-glossary.md#custom-conversion) is an event you define by rules on top of existing events, so the system can optimize toward a more specific action without new code. For apps:

- It is built from existing App Standard events with no new app code [M].
- After the SDK (the tracking software inside the app) is implemented, custom conversions become available for all connected ad accounts linked to that app [M].
- Create it in Events Manager under the Tools tab, in the Management section [M].
- Reporting is available in Ads Manager and Events Manager [M].
- A saved custom conversion can be chosen as the optimization goal when setting up a campaign [M].
- Value-Based Optimization works for an app custom conversion only when it is based on the Purchase event [M].

Two parameters need care. `price` is the cost of one item and `value` is the total order price, so two items at 10.00 each give price 10.00 and value 20.00 [M]. The `status` parameter applies only to iOS devices [M].

`attribution_share` is a score per conversion. A rule of attribution_share greater than 0.5 on Purchase counts only purchases where TikTok contributed more than half [M]. Worked example [I]: if three purchases have scores 0.8, 0.5 and 0.3, only the first passes the rule, because 0.5 is not greater than 0.5.

Sources: F763, F764, F765, F766, F767, F768, F769, F909, F910

#### Identity: TikTok account and Custom Identity

An ad needs an identity, the profile name and picture shown with it. From January 2026, all new campaigns must be linked to a TikTok account instead of using Custom Identity, with listed exceptions [M]. The pages do not list those exceptions in the text available here.

Two ways of linking an account differ in who can use it. Accounts linked directly in Ads Manager are accessible only to the user who linked them and cannot be shared with team members or agencies [M]. Linking through Business Center allows multiple TikTok accounts to connect to multiple Ads Manager accounts with centralized permissions [M]. For a team or agency, the Business Center route is therefore the one that matches shared work [I].

Related identity rules in other formats:

- A Non-Spark carousel ad has the Identity toggle turned off; a Spark Ad (an ad that boosts an existing organic post) has it turned on [M].
- For a Download Card ad, choose a TikTok account or Custom Identity under Identity [M] (this page predates or sits beside the January 2026 rule; no page found reconciles them).
- A Shop can use a marketing account's posts and LIVE events in Shop Ads without paying direct affiliate commissions once the marketing account is authorized [M]. Any marketing account connected to the Shop can be used to promote products, and at least one must be connected before requesting authorization [M]. Authorization is requested from Manage account in Shop ads by clicking Get permission, which generates a QR code [M].

Sources: F760, F804, F811, F812, F907, F908, F952, F953, F954

#### Disclaimers

A **disclaimer** is a short statement attached to an ad (for example a legal or risk note). The help pages give these rules:

- A standard disclaimer typed in Ads Manager can be at most 90 characters [M].
- The feature may be unavailable to some advertisers and must be requested from the sales representative [M].
- Custom disclaimer text may be used only to provide disclaimer information [M].
- Misusing the feature causes the ad to be rejected in ad review [M].

Worked example [I]: a 95-character note must be cut by at least 5 characters to be accepted.

Related compliance setting: the Romania OTC (over-the-counter medicine) Interaction Toggle. In Romania, OTC advertisements are required to hide interactive metrics [M]. The toggle is supported only for Performance Ads at this time and is unavailable for Brand Ads [M]. It applies to TikTok video feed placements in video, image and carousel formats [M]. Advertisers must request to be added to the Romania OTC Management Allowlist in Admin Center first [M]. The favorite and like count toggles are not supported on TikTok Lite/Coin, GAB, Pangle or Live Room placements [M]. The advertiser alone is legally responsible for compliance with the Romania OTC rules [M].

Lead forms have a related disclosure duty: keep the privacy policy accurate and up to date, show when it was last updated, and explain how future changes will be communicated [M]. Local laws may require it to be presented in a particular way, so check them [M].

Sources: F784, F785, F786, F934, F770, F771, F772, F773, F912, F913, F914, F794, F941

#### Carousel and catalog formats in setup

A **carousel** is an ad with several swipeable images. Two types differ:

| Item | Standard Carousel | VSA Carousel (Video Shopping Ads) |
|---|---|---|
| Images per ad | 2 to 35, manually uploaded [M] (a carousel ad can contain up to 35 images [M]) | 2 to 20 catalog product images [M] |
| Spark Ads | Supports Spark and Non-Spark [M] | Non-Spark only [M] |
| Clicks | Only the call to action and the last image lead to the landing page; other images cannot be clicked [M] | Not stated |

An Image Catalog Carousel automatically pulls 2 to 10 cards from the product catalog [M]. In manual Catalog Ads you pick Carousel under the Ad Format section [M]. The Collage Carousel toggle is on by default for duplicated and newly created campaigns and can be turned off manually [M].

Sources: F761, F762, F775, F776, F777, F832, F850, F857, F948

#### Lead and message formats in setup

- **Multiple location selection:** you choose the budget strategy and click Continue, then confirm the conversion locations where leads will be collected [M]. Delivery is on a CPM basis [M]. Reporting shows one aggregated cost per lead (CPL) for the whole campaign and conversion counts per destination [M]. So you cannot read a CPL per channel [I].
- **Question card form:** more than 2 custom questions in a Card layout form is recommended [M].
- **Welcome message template (Direct Messaging Ads):** requires a TikTok Business Account [M]. The greeting is limited to 200 characters, up to 3 suggested questions are allowed, each question at most 70 characters, and each response at most 500 characters [M]. Every template must pass review before it is published, so it may activate later than the campaign go-live date [M].
- **Call Ads:** use "Call now" as the default call to action text [M].
- **Download Card:** the customized app description must be between 1 and 49 characters [M]; tags you do not want shown can be deselected [M]; setup requires access to TikTok Ads Manager [M].

Worked example [I]: a welcome message with 3 questions can hold at most 3 × 70 = 210 question characters plus a 200-character greeting.

Sources: F778, F814, F815, F816, F818, F893, F955, F956, F957, F958, F959, F960, F961, F962, F813

#### Other setup items that appear in the product

| Item | What the page says |
|---|---|
| Custom ad group budgets (Smart+) | Let you set a different budget and optimization settings for each ad group [M] |
| Auto-selected creatives after publishing | Creator content is added automatically as new TikTok One assets and Content Suite videos are approved [M]; new own-content videos are not added automatically, you must edit ad settings [M]; app store elements updated later are not refreshed in auto-selected video or carousel assets [M]; extra videos from other accounts can be added by linking accounts or entering video codes [M] |
| Multilingual tool | If available, the toggle is under Ads generation [M]; supports Spark and non-Spark Ads, but one campaign must be all Spark or all non-Spark [M] |
| Translate and dub | Works on English video and text captions only [M] |
| Image editor | Pre-made stickers can be added, or custom stickers uploaded [M] |
| Brand auction bidding | The suggested bid is pre-filled and the Reach Estimator is available [M] |
| Top Ads dashboard | Sort by Reach, CTR, 2-second Views Rate or 6-second Views Rate [M]; on desktop also by Conversion Rate and Likes [M] |
| TikTok Lite | Main-app campaigns can also show on TikTok Lite, only in Japan and Korea as of December 2026 [M]; Ads Manager does not split reporting, all placements are shown combined [M] |
| Lemon8 | Its performance is included in TikTok reporting, not a separate line [M] |
| Copied ad groups | A campaign can hold at most 999 published ad groups and 20 draft ad groups [M]; newly duplicated ad groups are enabled by default [M] |
| Section rename | "Creative enhancements" is now called "Ad enhancements and display options" [M] |
| Purchase Intent targeting | Targeting expansion is on by default in the Device section [M]; TikTok cannot guarantee a specific outcome [M]; if the audience gets too narrow, also include the parent category [M] |
| Smart+ bid protection incentive | Status is shown in the ad group reporting view or in the Payment section under the Tools tab [M] |

Sources: F783, F820, F821, F822, F823, F824, F924, F965, F781, F793, F825, F966, F782, F927, F915, F890, F938, F939, F895, F896, F973, F974, F889

### 2.10 GMV Max and catalog ads in structure

Detail on bidding, budgets and creative for these campaigns lives in module 07. This section shows where they sit in the account structure and which settings a beginner meets first.

#### What GMV Max is and where it is created

[**GMV Max**](14-glossary.md#gmv-max) is TikTok's automated campaign type for TikTok Shop sellers. GMV means gross merchandise value, the total sales value of orders [I]. The help pages describe it as an AI sales-maximization product with target ROI strategies [M]. ROI (return on investment) here means sales value per unit of ad spend [I]. Worked example [I]: a Target ROI of 4 means the system aims for about 4.00 in sales for every 1.00 spent, so 100.00 of spend aims at about 400.00 of sales.

Two campaign types exist under GMV Max:

| Type | What it promotes | Notes from the help pages |
|---|---|---|
| Product GMV Max | Products in the shop | Reporting in Shop Creative Hub comes only from Product GMV Max campaigns [M] |
| LIVE GMV Max | LIVE (livestream) rooms | Delivery depends on the seller being live (see below) [M] |

Structure points:

1. For TikTok Shop sales campaigns in Ads Manager, GMV Max is on by default and must be turned off to use standard campaign settings [M].
2. For Maximize Net Sales, choose Product GMV Max or LIVE GMV Max as the campaign type [M]. Start from the GMV Max tab in Ads Manager and click Create GMV Max ads [M].
3. A GMV Max authorized ad account must be assigned before running GMV Max [M].
4. Product-video linking supports only a strict 1:1 relationship between the Catalog and the Ad Account under the same Business Center [M].
5. Sellers in the U.S. reach Shop ads through the Marketing menu in Seller Center [M]; ROI target, budget and schedule can be adjusted in Seller Center's Shop Ads tab or in Ads Manager's GMV Max tab [M].

Choices the pages show the advertiser making: the campaign type, the ROI target, the budget and the schedule [M]. The exact split between automated and manual decisions is covered in module 07.

Sources: F882, F858, F864, F865, F884, F844, F848, F964, F836

#### Max Delivery and ROI protection

**Max Delivery** is a mode that prioritizes using the budget over holding the ROI target. It can be turned on for LIVE GMV Max campaigns or for individual products in a Product GMV Max campaign [M]. Behavior the pages describe:

- It is likely to raise ad spend and gross revenue while ROI fluctuates [M].
- Because it prioritizes budget use over ROI, its ROI may differ from Target ROI mode even at the same daily spend [M].
- When introducing a new shop or product, start with Max Delivery for the first 3-5 days [M].
- For promotion seasons, set the Max Delivery budget between 1 and 5 times the actual Target ROI spending at SPU level [M]. The pages do not expand "SPU".
- Above 5 times the Target ROI spending, ROI may drop sharply and incremental GMV may be poor [M].

Worked example [I]: if a product spends 200.00 per day under Target ROI, the suggested Max Delivery budget range is 200.00 to 1,000.00 per day; setting 1,500.00 (7.5 times) goes beyond the range the page warns about.

Campaigns whose products or LIVE rooms use Max Delivery are listed as ineligible for ROI protection [M]. The ROI protection page (December 2026) states the formula and a worked example; see the sub-section at the end of this section.

Sources: F851, F852, F853, F854, F855, F856, F847, F993

#### Campaign Health labels

Campaign Health labels are available only for active Product GMV Max and LIVE GMV Max campaigns [M]. The labels are Good, Average, Limited or Pending [M]. They are refreshed daily and generally reflect the previous day's data [M]. The signals behind them use different windows: the past 1 day, or 7-day or 30-day rolling windows [M]. A label does not automatically pause a campaign or guarantee future delivery, spend, GMV or ROI [M]. For Pending, no action is needed; keep the campaign running so data builds up [M].

Sources: F830, F831, F903, F904, F905, F906

#### GMV Max from the Open collaboration page

Open collaboration is a Seller Center feature for working with creative affiliates. A GMV Max campaign can be created directly from that page if you have or want an Open collaboration plan with a creative affiliate [M]. Products added on the page are automatically featured in the new campaign [M]. The Boost orders with GMV Max toggle adds a product to an automated GMV Max campaign with a suggested or custom Product ROI target [M].

Campaigns created this way:

- use a default budget, and the system spends from the ad account balance [M];
- have no end time [M];
- use all existing authorized affiliate videos as creative [M];
- are available only for a product not already running a GMV Max campaign [M];
- can have ROI target, budget and schedule adjusted afterwards in Seller Center or Ads Manager [M].

Sources: F833, F834, F835, F836, F837, F874, F875, F877

#### Creative for GMV Max

- **Auto-generated videos** are available only to some advertisers using Product GMV Max [M]. In Review first mode, they wait for the advertiser's approval before publishing [M].
- Each TikTok account used for Product GMV Max videos needs its permissions granted [M]. If the show-in-ads-only setting is active, product-anchored videos added to GMV Max campaigns do not appear on the TikTok profile [M]. To remove a video from a profile, first exclude it from active and paused campaigns [M].
- **Preferred video (LIVE GMV Max):** turn on the Preferred videos toggle at the top of the gallery in Autoselect videos mode [M]; you must be able to select an available TikTok identity [M].
- **Uploading videos for LIVE GMV Max:** you need an available TikTok identity, plus video upload and ad permissions [M]. Uploaded videos are validated automatically and you see which pass [M]. Up to 20 videos can be removed at one time [M]. Videos can be added from the three-dot menu in the LIVE room reporting Videos section, using Add to campaign [M].
- **Marketing account videos on an official account** need both accounts authorized and active LIVE rooms on the official account [M]. Specific marketing accounts can be deselected, but the official account cannot [M].

Sources: F829, F888, F862, F863, F963, F819, F876, F879, F880, F881, F878, F894, F916, F917

#### LIVE GMV Max delivery behavior

A LIVE GMV Max campaign is paused when the selected TikTok Identity is not livestreaming and the liveroom is offline [M]. It resumes delivery automatically when the seller restarts LIVE [M]. A common surprise for beginners is therefore a "paused" campaign that is not an error [I].

Sources: F885, F886

#### Offers, Pro, promotion days and limited features

| Feature | What the pages say |
|---|---|
| GMV Max offer center | Available offers, eligibility and reward progress can differ by account, shop, campaign settings and market [M]; to qualify you may need to change settings such as ROI or budget [M] |
| GMV Max Pro | Rolling out, available only to some advertisers in supported markets and scenarios [M]; building blocks depend on market, account eligibility, campaign setup and rollout stage [M]; eligible advertisers can unlock platform commission savings when requirements are met [M] |
| Promotion days | Switched on when creating a LIVE GMV Max or Product GMV Max campaign in Seller Center; works for both [M] |
| SNS Optimization Mode | Only for selected US advertisers, for newly created Product GMV Max campaigns [M] |

As of December 2026 these features are staged rollouts, so a reader's account may not show them.

Sources: F838, F839, F840, F841, F842, F845, F846, F849

#### Catalog ads in the structure

A [**catalog**](14-glossary.md#catalog) is a feed of your products that ad formats read from. The pages give these setup rules:

- Event IDs must match catalog IDs. For website or app event sources, Generic Catalog item IDs must match the content IDs in the event setup [M]. For app event sources in an O2O (online-to-offline) catalog, event content_ids must match the catalog's listing_id values [M]. If they do not match, the system cannot link an event to a product [I].
- Geography. The inventory locations in the catalog determine which countries can be targeted [M]. Catalog geo targeting for Locations requires availability-area information in the O2O Catalog [M].
- Info card. Upload an image with the same dimensions as the catalog product images [M].
- Links. With Website as the destination, clicks on product cards or carousel images default to the catalog product links [M]. UTM parameters (tags that label traffic sources) added with Build URL parameters are applied to all catalog product links and override manual or Catalog Manager UTM parameters [M].
- Store platforms. Setting up TikTok on Shopify means connecting accounts, installing a Pixel, selecting data sharing and syncing the product catalog [M]. On Ecwid, click Create Ad Campaign in the TikTok Ads section of the TikTok Overview page [M]. After the TikTok channel is set up on WooCommerce, ads can be published directly from the store [M].

Manual Amazon catalog ads:

1. TikTok auto-creates a product set named AMAZON_MCF or AMAZON_BWP depending on the integration [M].
2. Choose the Buy with Prime or Multi-Channel Fulfillment catalog and the matching product set as the source [M].
3. For a small set choose the whole set; for a large set choose specific videos or best-seller products within it [M].
4. Optimization goal is Conversion with a relevant pixel under Data connection [M]; new catalog ads accounts are recommended to use add to cart or view content [M].
5. Campaign length is 21 days and the start date must be at least 2 days ahead [M].
6. Uploading 5 video creatives with eligible products is recommended [M].

Sources: F805, F809, F808, F810, F843, F859, F860, F861, F883, F891, F892, F866, F867, F868, F869, F870, F871, F872, F873

### 2.11 Industry studies on structure

Published studies on campaign structure mix platform case studies and tool-vendor data. Platform-published evidence is listed here; third-party studies appear in the evidence block below with their conditions.

#### A platform case study: XPeng lead forms

TikTok's own inspiration page describes an electric-vehicle (EV) brand that was relatively new in the Israeli market and ran lead-form ads [M]. The campaign used real-time performance monitoring for continuous optimization to improve efficiency [M]. The page reports lead quality averaged 68.67% in this campaign [M]. The page text found does not say how lead quality was defined or what the comparison baseline was, so the figure cannot be used to predict another account's result. This is a platform-reported case, not an independent test [I].

Sources: F887, F901, F902

## 3. Practitioner evidence

#### Objective mix and cost by objective (section 2.1)
These figures come from one account-data study of TikTok ad accounts (global sample, 1 December 2023 to 29 February 2024) and from an article that cites the same study. They describe what advertisers in that sample did and paid, not what the platform recommends or what you will get. They are also older than December 2026.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Study sample, Dec 2023 to Feb 2024 [P] | Video views was the most-used objective: 1,219 campaigns, 26.1% of the sample. App Promotion was the least used: 43 campaigns, 0.9%. [P] Implied sample size is roughly 4,670 campaigns (1,219 ÷ 0.261). [I] | Account data, global | No platform page found publishes objective usage. |
| Same study [P] | Video views delivered 46.7% of all impressions and had the highest average investment per campaign ($2,537.94), followed by web conversion ($1,181.22). [P] | Account data, global | Not covered by any platform page found. |
| Same study [P] | Average CPM (cost per 1,000 impressions): video views $2.10, engagement $1.48, app promotion $1.75, traffic $0.98, lead generation $1.75, sales $1.24, web conversions $1.57, reach $0.89. [P] | Account data, global; one 3-month window | Not covered by any platform page found. CPMs differ by objective because the system prices the audience it is asked to find. [I] |
| Same study [P] | Video view campaigns had the highest average CPC ($6.08) and the highest CPM ($2.10). The same page says traffic had the lowest CPC. [P] | The CPC figure is "per campaign" as stated; the page's wording is unclear | Not covered. Treat the CPC figure with caution: a video views objective is not optimized for clicks. [I] |
| Same study [P] | The sample held 2,331,093 conversions in total. [P] | Account data | Not covered. |
| Article citing the study [P] | 56.9% of TikTok campaigns in the benchmark were traffic campaigns to a website, against 33.2% traffic and 27.3% sales campaigns on Meta. [P] | Period and region not stated | The two study figures (26.1% video views most used; 56.9% traffic) come from different cuts and do not agree on the most-used objective; the article does not explain. |

Sources: F151, F152, F153, F154, F155, F156, F157, F158, F159

#### Smart+ rules of thumb (section 2.2)
A vendor blog (a company that sells advertising software), dated 16 January 2026, offers opinions about Smart+ with no sample sizes shown.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor blog, 16 Jan 2026 [P] | Start with a budget that delivers at least 50 conversions per week; Smart+ needs at least 50 conversion signals per week to learn well, ideally per campaign. [P] | Opinion, no sample | Official pages found state no minimum conversion count for Smart+. They say Smart+ needs reliable KPIs and creative inputs. [M] |
| Vendor blog [P] | Smart+ can run on budgets as low as $20 per day. The author also tested $50 per day and saw steady learning. [P] | $20 claim: opinion; $50: own test, vertical and period not given | No official minimum budget found in these pages. |
| Vendor blog [P] | Smart+ ROAS (return on ad spend) up to 52% higher than manual bidding in tests; source, sample and period not stated. [P] | Unverifiable | No official comparison found. |
| Vendor blog [P] | Teams using Smart+ reduced manual work by 80%. [P] | Anecdote | No official figure. |
| Vendor blog [P] | Use Smart+ for broad reach and automation, manual campaigns for niche targeting or creative experiments. [P] | Opinion | Consistent with the official description that Smart+ takes over placement, targeting and ad assembly. [M] |

Sources: F160, F272, F273, F274, F275, F276, F277, F278, F195

#### Traffic campaign benchmarks (section 2.3)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Article citing the study; period not stated [P] | In traffic campaigns TikTok CPM was $0.32 versus $0.33 on Meta; cost per click $0.01 versus $0.05; click-through rate 4.93% versus 2.54%. [P] | Traffic campaigns only; region not stated | The same study's own table shows a traffic CPM of $0.98, so the two figures disagree and are not reconciled by the sources. |
| Article citing the study [P] | 74.8% of TikTok traffic campaigns produced at least one site visit, against 19.7% on Meta. [P] | As above | Not covered by official pages. |
| Study, Dec 2023 to Feb 2024 [P] | Traffic campaigns produced 13,498,264 clicks, 64.7% of all clicks in the sample. [P] | Account data, global | Not covered by official pages. |

Sources: F331, F332, F333, F334, F152

#### Budget and spend (2.4)
One vendor data study shows how advertisers split spend; it does not test budget protection.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Metricool (vendor of a social media tool), data from 1 Dec 2023 to 29 Feb 2024 | 5,037 campaigns with a total budget of 5,480,456.84 USD, 3,495,311,016 impressions and 24,390,191 clicks. Video view campaigns took 3,093,751.06 USD, 60.3% of spend [P] | Account data, global sample, currencies converted to USD | Describes spend mix only; no official page gives an objective split. Average cost per click of about 0.22 USD is [I] arithmetic (5,480,456.84 / 24,390,191) |
Sources: F457, F458

#### Automatic creatives (2.5)
One practitioner reports that automation can drift when its signals are poor.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Mobvista (vendor), January 2026 | A client with weak creative first performed well, then declined as optimization used poor signals [P] | One client, no figures, vertical not stated | No official page says this. It is consistent with the pages that tell advertisers to review creatives and use approval controls, but it proves nothing about cause [I] |
Sources: F574

#### Placement and copying (2.6, 2.7)
Two agency-blog statements restate platform pages.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Tikadsuite (agency blog), December 2025 | Placement is set when the ad group is created and cannot be edited afterward [P] | Quotes the platform's eligible placements page | Partly supported; the copy rules found say copies into a different placement can change settings |
| Tikadsuite, December 2025 | Interest targeting is not supported on TikTok Pangle and may not filter audiences there [P] | Quotes the platform's interest targeting page | The platform's page says the same, per the blog |
| Tikadsuite, December 2025 | Start on automatic placement when you have no placement data; move to Select placement once reports show one placement costing more per result than the others [P] | Opinion; no sample or vertical | Not covered by any official page; automatic placement is the platform's default |
Sources: F459, F573, F603

#### Search placement (2.8)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Tikadsuite (agency blog), December 2025 | Keep the search placement on unless search terms show wasted spend [P] | Opinion for sales, leads or traffic campaigns; no sample | Consistent with the platform's advice to review search term reports |
| Tikadsuite, December 2025 | To split search from in-feed results, add the Ad type dimension under Targeting and check the Search Terms report [P] | Quotes the Automatic Search Placement page | Partly supported; the page was not read directly |
Sources: F758, F759

#### Setup practice (conversion and creative upkeep)

Two practitioner articles give setup opinions. Neither shows test data.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Influencer Marketing Hub article, undated | Refresh TikTok ad angles every 7–10 days [P] | Opinion; no test data; region not stated | Platform pages found give no refresh interval for angles |
| Influencer Marketing Hub article, undated | Landing pages that receive TikTok mobile clicks should load in under three seconds with bold calls to action above the fold [P] | Opinion; no test data | Platform pages found do not state a load-time target |
| Agency blog (Tikadsuite), 11 December 2025 | In a custom report, add placement as a dimension so each placement gets its own row [P] | How-to for TikTok Ads Manager custom reports | Consistent with the platform reporting placements; the reporting page itself was not checked |

Sources: F827, F978, F828

#### Industry studies on structure

Two sources give numbers by campaign objective or country. The largest is a study by Metricool, a social media tool vendor. It reports averages across many accounts, not controlled tests, so it shows what advertisers paid, not what a structure choice caused.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Metricool (tool vendor), study undated; data 1 Dec 2023 to 29 Feb 2024 | Covered 730 accounts and 5,037 TikTok ad campaigns over 90 days [P] | Account data; global sample; all ad types; currencies converted to USD | No platform page found publishes a comparable sample |
| Same study | Average cost per click (CPC) per campaign $0.22 and cost per thousand impressions (CPM) $1.56 [P] | Same sample | No platform benchmark found |
| Same study | Traffic campaigns had the lowest average CPC, about $0.20 per campaign [P]. That is about 9% below the $0.22 overall average [I] | Same sample; average across campaigns | The platform's pages describe traffic and conversion goals but publish no cost benchmarks |
| Same study | Engagement campaigns had the lowest average investment, $302.91 per campaign [P] | Same sample | Not covered by platform pages found |
| Same study | The average campaign ran 26 days, 12 hours and 46 minutes [P] | Same sample | Not covered by platform pages found |
| Same study | Average CPC was $6.08 in the United States and $3.39 in Italy, both above the $0.22 overall average [P]. The study's own country table lists the United States at $6.35, so the document is not consistent [P] | Country level; same sample | Not covered by platform pages found |
| Same study | The United States was the only country with average CPM above the sample average, at $4 per 1,000 impressions [P] | Country level; same sample | Not covered by platform pages found |
| Same study vs the author's Facebook Ads study | Average CPC per campaign $0.22 on TikTok versus $0.075 on Facebook [P]; TikTok is about 2.9 times higher [I] | TikTok sample 90 days; Facebook sample 211,929 campaigns over 60 days. The author states the samples are not like-for-like | Not covered by platform pages found |
| Influencer Marketing Hub article citing Metricool data, period and region not stated | Cost per action $0.09 on TikTok and $0.17 on Meta [P]; TikTok about 47% lower [I] | Traffic campaigns; period and region not stated | Not covered by platform pages found |
| Influencer Marketing Hub article | An Adobe campaign of 30-second editing tutorials reached up to 100,000 users [P] | Reported brand case, not the author's own test; period and region not stated | Not covered by platform pages found |

Sources: F898, F899, F900, F980, F981, F982, F983, F984, F985, F986, F977, F979

#### Placement changes and reporting

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Agency blog (Tikadsuite), 11 December 2025 | Post-roll stopped serving brand auction reach and video view campaigns on March 31, 2026 [P] | The blog says it quotes the platform; date as cited on the blog | Confirmed by a platform page: from March 31, 2026, post-roll placement is no longer available for brand auction reach and video view campaigns [M] ([source](https://ads.tiktok.com/resources/help/article/about-tiktok-post-roll-placement?lang=en)) |
| Same blog | Lemon8 results are counted inside TikTok placement numbers, not on a separate line [P] | Cites the Lemon8 ads page | Matches the platform's own statement that Lemon8 performance is in TikTok reporting [M] |

Sources: F987, F988, F915

#### Budget and learning period for automated campaigns

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor blog (Mobvista XMP), 16 January 2026 | Campaigns under $100 per day often struggle to collect enough data [P] | Opinion; no sample given | The platform says low daily budgets can limit how far a campaign can scale [M]; it gives no dollar threshold |
| Same blog | Results usually stabilise after 7 to 14 days [P] | Opinion; no sample given | No platform page found gives a stabilisation period |
| Same blog | Treat the first 7 to 14 days as learning, avoid frequent edits and change things in controlled batches [P] | Opinion; no sample given | Partly supported: platform pages say to avoid changing bids, audiences or creatives during the first 7 days of delivery, as edits may disrupt the learning phase [M] ([source](https://ads.tiktok.com/resources/help/article/best-practices-for-streaming-ads?lang=en)); no page found states the 14-day window or the batching rule |

Sources: F989, F990, F991, F921

## 4. Field hypotheses (untested)

#### Creator-video claims about structure and settings (sections 2.1 to 2.3)
These come from creator videos as summarized through an AI notebook tool; they are claims to check in Ads Manager, not rules.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator walkthrough on Smart Performance Campaigns [S] | SPC is enabled under Custom Mode with the Website Conversions objective, in Campaign Type. [S] | Open campaign creation in Custom Mode, choose Website Conversions and look for a Campaign Type setting. | The official page found describes SPC as limited to Android traffic and says upgraded Smart+ is toggled in the flow; no official page found shows this path. [M] |
| Same creator series [S] | SPC can be requested through a support ticket or a TikTok representative. [S] | Ask your account manager whether the setting is visible to your account. | Consistent with official wording that new Smart+ features may not be available to every advertiser. [M] |
| Same creator series [S] | SPC optimization goals can be Conversions (lower CPA) or Value (higher average order value). [S] | Compare the goal list in the campaign with the Value goal described for app campaigns. | Officially, Value (Purchase and Ad revenue) is listed for upgraded Smart+ app retargeting and install campaigns; nothing found says this for web. [M] |
| Ads Manager set-up video [S] | You can pick a Brand, Sales or Lead campaign objective. [S] | Compare the objective list in your account. | Partial: official pages list more objectives (Traffic, App Promotion, Video views and others). [M] |
| Creator video on Sales [S] | The Sales objective can set the destination to Website, App, or both. [S] | Open a Sales campaign and check the destination options. | Matches official pages that list Website or App and a Website-plus-App goal. [M] |
| Same video [S] | The Sales objective has an optional Search Campaign toggle for top search placement. [S] | Look for the toggle in a Sales campaign. | Official pages say Search Ads support Sales; they do not mention this toggle. [M] |
| Lead ads video [S] | Lead Generation collects leads through a website landing page or an instant form. [S] | Check the location options in a lead campaign. | Matches official pages, which also list direct messages and messaging apps. [M] |
| Same video, own test [S] | Retargeting campaigns use the Website Conversions objective to drive warm audiences to complete registration. [S] | Build a custom audience of past visitors and run Website Conversions with a registration event; compare to the Promote objective's website option. | Official pages describe app retargeting under App Promotion; none found describe website retargeting this way. [M] |
| Spanish-language creator video [S] | Smart+ campaigns can combine up to 30 creative assets and 5 text options. [S] | Add assets in the creative section and count the limit. | The official page says each upgraded Smart+ ad can have up to 50 assets and the section supports up to 50 asset groups. The numbers differ; the pages and the video may reflect different dates or levels. [M] |
| Same video [S] | Smart+ campaigns show a distinct logo icon in Ads Manager. [S] | Compare a Smart+ and a manual campaign in the list. | No official page found mentions the icon. |

Sources: F161, F162, F163, F164, F165, F166, F279, F280, F281, F282, F335, F206, F208, F171, F109

#### Campaign setup (2.7)
Creator video claim (not official).
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "How To Set Up A TikTok Ads Manager & Business Center (in 2026)", via NotebookLM [S] | A website conversion campaign is created in Ads Manager by selecting the manual campaign structure | Open campaign creation as in the video and check whether the structure choice is offered and what it changes | The platform's pages describe manual campaigns as ad group budgets with separate settings; none found names this as the only route to a website conversion campaign |
Sources: F703

## 5. What is not known

- No platform page found says which objectives are in scope for this knowledge base, or how the names "Sales", "Product Sales", "Web Conversions" and "Conversion" map to one another.
- No page found states the default or the goal for the Reach objective, or whether Reach, Video Views and Community Interaction belong to the brand or performance family.
- A platform page expands the abbreviations: MAI is Mobile App Install, AEO is App Event Optimization and VBO is Value-Based Optimization [M] ([source](https://ads.tiktok.com/resources/help/article/about-the-tiktok-app-events-sdk?lang=en)).
- Lead generation with a website form: one page names the pixel event "Form on web register", another lists view content, contact, lead and complete registration as available events; the pages do not reconcile them.
- Net Sales goal: pages describe the ROI guarantee both as "100%" and as a guarantee of the target ROI; the relationship is not explained.
- The 10% cap in Smart Creative: not stated whether it applies per video or in total. The phrase "pull only" is not explained.
- Which advertisers have the upgraded Smart+ experience, asset groups and ad-level creative management: not published; ask an account manager.
- No page found gives the algorithm, learning thresholds or minimum budgets for Smart+, or what counts as a poor performer when it pauses creatives. The 50 conversions per week and $20 per day figures come only from a vendor blog.
- Smart+ quota: the pages call it "base quota" but do not say what raises it above base, other than higher monthly spend.
- Smart+ Travel Ads: no page found states the goal or destination.
- Creator claim of 30 creative assets versus the official 50 per ad: unresolved.
- Two traffic CPM figures from the same study ($0.98 and $0.32) are not reconciled; the study's CPC figure for video views is unclear.
- No page found says which campaign types use dynamic daily budget, or where the setting appears in Ads Manager.
- No compensation formula was found for Safe Budget Increase or for cost-per-result bid protection outside lead generation, and it is not stated whether the lead generation formula applies to them.
- A platform page shows a worked example where billing ratio is actual spend divided by bid times conversions ($500/($10*25) = 2), and ad credit applies when it is above 1.2 [M] ([source](https://ads.tiktok.com/resources/help/article/about-smart-plus-bid-protection-app-promotion-installs-retargeting?lang=en)). The ROI protection page (December 2026) writes the formula as total cost minus total gross revenue divided by (daily ROI target times 0.9) and works it with figures; the example recomputed as the reading in 2.4 gives 15.56 [M] [I]. (Sources: F994)
- Not stated: whether the 90% budget condition for automatic increases is rechecked after each step; how the Promotion day reductions (10%, 20%, 30%) combine with the "lower of recent average or entered ROI" rule.
- The general bid protection page (whole campaign duration) and the lead generation page (at least 3 full days) word the protection window differently.
- Several features are "not yet available to every advertiser" as of December 2026 (goal-based increase, Safe Budget Increase, lead bid protection, Stabilized CPA Delivery, Generate with AI, multi-link ads, info card, Approving Creatives from TikTok); no page found lists eligible accounts.
- Ad limit per ad group: 30 unique ads (Smart+ asset groups page) versus 50 ads (copy ad page); the pages do not reconcile this.
- Converting an existing campaign to Smart+ is described by the page on duplicating into Smart+ (October 2026): a Sales or app campaign is upgraded by default with its settings kept, lead generation gets a choice, and it is limited to select customers; the page does not say whether the original campaign changes [M]. (Sources: F995, F996)
- The Search Ads market lists are not reproduced; exact countries must be checked in Ads Manager. Platform pages state that negative keywords can stop ads showing for irrelevant or brand-harmful search terms [M] ([source](https://ads.tiktok.com/resources/help/article/about-automatic-search-placement?lang=en)), and that keyword match types set how closely a keyword must match a search query, with three types: broad, phrase and exact [M] ([source](https://ads.tiktok.com/resources/help/article/about-keyword-match-types-in-tiktok-ads-manager?lang=en)).
- The placement page itself (placement fixed after ad group creation) was seen only through an agency blog.
- No platform page found gives a complete grid of objectives against conversion locations and goals; the 2.9 table lists only what single pages state.
- A new-advertiser terms appendix requires the Purchase pixel event, while the best-practice page recommends Add to Cart for a first campaign; no page found says which applies to which account.
- The exceptions to the January 2026 Custom Identity rule are not listed in the text found, and the Download Card page still names Custom Identity as an option.
- No page found explains why 3 events and 100 View Content events are the suggested thresholds.
- Which advertisers can get the disclaimer feature is not published; it must be requested from the sales representative.
- GMV Max: "SPU" is not expanded and "ROI protection" is defined by a formula and example on the ROI protection page (December 2026). (Sources: F993) SNS Optimization Mode is available only to selected advertisers in the United States, for newly created Product GMV Max campaigns [M] ([source](https://ads.tiktok.com/resources/help/article/about-sns-optimization-mode-for-gmv-max?lang=en)). Availability of GMV Max Pro, auto-generated videos and offers varies by market and account and is not listed in full.
- No page found says how the XPeng case study defined lead quality (68.67%) or what it was compared with.
- The Metricool study has no publish date in the text found, and its US CPC figure ($6.08 versus $6.35) is internally inconsistent. One advertiser success story on a platform page reports that its Smart+ campaign had 76.83% more conversions, 22.99% lower CPA and 31.6% higher ROAS than its manual campaign [M] ([source](https://ads.tiktok.com/business/vi/inspiration/neonail-tiktok-success-story)); no broader study found compares campaign structures such as Smart+ against manual setup.
- The post-roll end date (March 31, 2026) comes only from an agency blog and is not confirmed by a platform page found.

## 6. Check yourself

1. Why must the objective, the optimization goal and the reporting event describe the same thing?
   **Answer:** The system can only look for people likely to do the action you named, and it can only learn whether it succeeded if that action is reported back. So the three have to match. [I]
2. Name three things Smart+ takes over and two things it will not let you do.
   **Answer:** It builds ads from combinations of your videos and texts, shifts budget toward the best creatives and pauses poor ones, and sets placement automatically. You cannot choose placements, and you cannot pick which creative and text pair appears in the preview. To exclude a placement you must leave Smart+ and build a non-Smart+ campaign. [M]
3. Your daily budget is 50 USD. Can one day's spend be 62.50 USD, and what limits the week?
   **Answer:** Yes. With dynamic daily budget, daily spend can run 25% above or below the entered figure, but the week (Sunday to Saturday) cannot exceed seven times the daily budget, here 350 USD. Judge budget use over the week, not day by day. [M]
4. A goal-based automatic budget increase is on for a campaign with a 100 USD daily budget. What two conditions must hold, how big is each step and what is the most the budget can reach in a day?
   **Answer:** The performance condition (CPA within the target bid, or ROAS at or above the ROAS bid) and at least 90% of the daily budget already spent. Each step adds 20% of the original budget, up to 10 times a day, so the most is 300 USD. Next day it returns to the amount you last entered. [M]
5. Under Safe Budget Increase, a base budget of 1,000 USD and an increase of 500 USD, the campaign spends only 900 USD. Is there compensation, and why?
   **Answer:** No. The campaign did not use the increased budget, so there is no compensation, even if the billing ratio is above 1.2. The budget above the base must actually be used. [M]
6. Why can changing the Target ROI over and over during the day cost you ROI protection in GMV Max?
   **Answer:** For Product GMV Max, raising the Target ROI by hand, or lowering it more than once in a day, makes that day ineligible. For Live GMV Max, adjusting it by hand more than 2 times does the same. [M]
7. You want to scale a Maximum Results ad group without CPA swinging. What do the help pages suggest?
   **Answer:** Maximum Results has no cost controls, so CPA can fluctuate when you scale. Either create additional ad groups with the same bid strategy instead of raising the budget, or switch the ad group to Target Cost per Result using Hybrid Bidding and then raise the budget. [M]
8. When should you decide whether to use Automate Creative, and why?
   **Answer:** Before publishing. After a campaign is published, Automate Creative cannot be changed, including switching it on or off; a new campaign is needed for different settings. [M]
9. How do Search Ads differ in structure from feed ads, and how do you see what automated keywords were added?
   **Answer:** The audience is defined by keywords, set at ad group level, instead of by interests or a broad audience signal. Automated keywords are added silently with no notification, and reporting shows one aggregated line plus the top 10 highest-spending ones, so the search term report is the place to check. [M] [I]
10. A vendor blog says Smart+ needs at least 50 conversions a week and works from 20 USD a day. How much weight should you give that?
   **Answer:** Treat it as opinion. Official pages found state no minimum conversion count and no minimum budget for Smart+. The figures come only from a vendor blog with no sample sizes. [P] [M]

## 7. Connects to

- [00 — Foundations](00-foundations.md): the basic vocabulary of accounts, campaigns, ad groups and ads that this module builds on.
- [04 — Bidding and budget](04-bidding-budget.md): Maximum Results, Target Cost per Result and Hybrid Bidding, and how budgets are scaled, carry on from the budget protection features here.
- [05 — Audiences](05-audiences.md): targeting choices that are limited or automated inside Smart+ are treated in full here.
- [06 — Creative](06-creative.md): the specifications and design of the creatives that the automatic creative features combine, suggest or enhance.
- [07 — Catalog and commerce](07-catalog-commerce.md): detail on GMV Max, catalogs and Shop campaigns, which this module only places in the structure.
- [08 — Leads](08-leads.md): lead forms, Instant Forms and message ads, and the lead generation campaign setups first met here.
- [09 — App](09-app.md): app promotion campaigns, Smart+ App setups, playable ads and event tracking for installs.
