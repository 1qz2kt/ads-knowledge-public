# 03 — Campaign structure

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (11 statements that said something was not known corrected from platform pages) · Corrected on: 2026-12-17 (G-09 experiment and Conversion Lift minimums; the 1 June 2026 pacing sentence made exact; the relevance step of the serving rules; see section 8); earlier on 2026-12-16 (five sub-sections moved, priority rules, bidding update and ad-schedule pacing corrected; see section 8)

**Where this sits:** This module comes right after the one on how delivery works and before bidding, keywords, creative and feeds. It answers the first build decision: which kind of campaign to create, and how to arrange campaigns, asset groups and budgets so the system has something clear to work with.
**Read first:** [01 — How delivery works](01-system-model.md)
**After this you can:**
- Match a business goal to a campaign type and know what that type asks the system to do.
- Explain why a campaign type cannot be changed later and what to do instead.
- Describe how Performance Max, Search, Standard Shopping and Demand Gen differ in control, targeting and budget.
- Read the rules that decide which campaign, ad group or asset group serves when several could.
- Set up budgets, lifecycle goals and experiments with their documented limits, and judge a forecast sensibly.

## 1. The idea in plain words

Imagine you are opening a shop and hiring a helper to find customers. Before the helper does anything, you must say what kind of job it is. Do you want people who are searching for exactly what you sell? Do you want someone to show pictures to people who might like it? Do you want phone calls from local customers? Google Ads asks you this question first, and your answer is the campaign type. It is a one-way door. Once a campaign exists, its type is fixed, so a wrong choice means building again.

Next you tell the helper what counts as success, which is the campaign goal. The goal narrows which types are offered and which ways of bidding you can use.

Then you decide how much control to keep. With a Search campaign you write the keywords and the structure yourself. With the more automated types, you hand over a goal, a set of creative pieces and some hints about who your customers are, and the system decides where and when to show what. The creative pieces are grouped, the groups are tied to parts of your product list, and you give the whole campaign a budget. The helper moves money around inside that budget, and you judge it as a whole instead of channel by channel.

Sometimes two of your campaigns could answer the same search. Google has rules for which one speaks, so you can arrange your account to avoid making your own campaigns compete.

You can also tell the system which customers matter most, such as people who have never bought from you. You can test a change on half your traffic before committing, and you can ask a planning tool what a different budget might do.

A beginner should care because most early mistakes here are structural. A wrong type, a tiny budget, overlapping campaigns or a wrong expectation of control cannot be fixed by tweaking later. Knowing the choices up front saves rebuilding, and it tells you what the system will and will not do for you.

### Key terms used in this module

- [**campaign type**](14-glossary.md#campaign-type): the kind of ads you run, chosen when you create the campaign. Technically a fixed property: each type has its own targeting, formats, setup and best practices, and it cannot be changed after creation. [M]
- [**campaign goal**](14-glossary.md#campaign-goal): the outcome you tell Google Ads you want (shown as the objective), chosen at the first step. It decides which campaign types are offered and which bid strategies are available. [M]
- [**Search campaign**](14-glossary.md#search-campaign): a campaign that shows text ads when people search. You set up keywords, match types and ad groups yourself. [M]
- [**match type**](14-glossary.md#match-type): a rule for how closely a search must resemble a keyword. Keywords written without symbols use broad match by default. [M]
- [**search partners**](14-glossary.md#search-partners): other sites that show Google search results ads; one of the channel settings a campaign can use, and not counted in impression share. [M]
- [**Performance Max**](14-glossary.md#performance-max): a campaign type that runs across many Google channels from one set of assets, using Google's AI and Smart Bidding toward your goals. It uses only optimized targeting. [M]
- [**Smart Bidding**](14-glossary.md#smart-bidding): automated bidding that sets each auction's bid from predicted outcomes, such as the chance and value of a conversion. [M]
- [**asset group**](14-glossary.md#asset-group): the Performance Max unit that takes the place of an ad group. It holds creative, a final URL, an optional audience signal and, with a feed, the products it covers. [M]
- [**listing group**](14-glossary.md#listing-group): a slice of your product feed that an asset group is allowed to advertise, for example one brand or one custom label. The Shopping name for the same idea is product group. [M]
- [**Ad Rank**](14-glossary.md#ad-rank): the auction score from bid, quality and expected impact; when ties remain between campaigns, the higher Ad Rank serves. [M]
- [**Standard Shopping**](14-glossary.md#standard-shopping): product ads built from a Merchant Center feed, with product groups, manual bids and a campaign priority setting of Low, Medium or High. [M]
- [**Demand Gen**](14-glossary.md#demand-gen): a campaign type built around pictures and video that uses audience and customer signals to show personalized, visual ads on YouTube, Discover, Gmail and the Display Network. [M]
- [**Smart campaign**](14-glossary.md#smart-campaign): a simplified campaign type created only in Smart Mode, where Google AI generates keywords from themes you pick and manages bidding within your budget. [M]
- [**pay-per-lead**](14-glossary.md#pay-per-lead): a Performance Max format in which you are charged when a customer contacts the business through the ad, not for website clicks. It has no keyword targeting. [M]
- [**AI Max**](14-glossary.md#ai-max): an opt-in set of AI features for Search campaigns that adds keywordless matching and text customization. Negative keywords still apply. [M]
- [**lifecycle goal**](14-glossary.md#lifecycle-goal): a setting that tells bidding which kind of customer you most want, using lists of people you already know. [M]
- [**new customer acquisition**](14-glossary.md#new-customer-acquisition): a lifecycle goal that tells the bid strategy to value people who have not bought from you before, either by bidding higher for them or by bidding only for them. [M]
- [**Performance Planner**](14-glossary.md#performance-planner): a tool that forecasts what campaigns could achieve at different budgets and targets, using the last 7 to 10 days of data adjusted for seasonality. [M]
- [**consolidation**](14-glossary.md#consolidation): combining campaigns or ad groups so fewer, larger units share the same data and budget. The pages give no rule for how many to run, so the link between structure and learning is an inference. [I]

## 2. Mechanics

### 2.1 Campaign types and goals

#### What a campaign type is and why it matters
A [**campaign type**](14-glossary.md#campaign-type) is the choice you make when you create a campaign that decides which kind of ads you run and which settings you get. Technically, it is a fixed property of the campaign: each campaign type has its own targeting options, its own ad formats, its own setup steps and its own best practices. [M] Mobile ad formats follow the same rule: they depend on the campaign type and can be text, image, video, call-only or app and digital content. [M]

The type is permanent. A campaign's type cannot be changed after it is created, so using a different type means making a new campaign. [M] If a feature you want is not available for the current type, the help pages say to create a new campaign of the right type and move the ad groups over with Google Ads Editor (Google's desktop tool for bulk edits). [M] The practical consequence is that the type decision comes before everything else in this module: a wrong choice cannot be fixed by editing, only by rebuilding.

Some inputs to that decision are shown in the product while you build the campaign. A table on a help page shows which campaign types get performance estimates during campaign construction, and the estimates depend on the campaign type and the settings you pick. [M] The Budget options dropdown is not available for every campaign type. [M]

Sources: F13–F15, F88, F98–F101

#### What a campaign goal is and how it steers the setup
A [**campaign goal**](14-glossary.md#campaign-goal) (shown in the product as the objective) is the outcome you tell Google Ads you want, chosen at the first step of creating a campaign, for example Sales, Leads, or Local store visits and promotions. The goal decides which campaign types are offered and which bid strategies are available. Two help-page statements show this:

- [**Performance Max**](14-glossary.md#performance-max) (a campaign type that runs across many Google channels from one set of assets; section 2.3 explains it) is offered as a campaign type only when the objective is Sales, Leads, or Local store visits and promotions. [M]
- If the bid strategy you want is missing from the list, you may need to change the campaign goal or the campaign type. [M]

Goals also connect to conversion goals, the actions you count as success. Your account's conversion goals are filled in automatically during setup, and you can remove some or add others for the campaign. [M] A Search campaign needs at least one conversion goal even if you skip the goal guidance. [M] A hotel campaign is created by choosing Hotel as the campaign type after selecting a campaign without a goal's guidance. [M] A Search campaign built for messages uses the goal option Messages from your ads. [M]

Table: goal and type pairings that the help pages state (as of December 2026). Other pairings are covered in sections 2.2 to 2.12.

| What you want | Goal or setting to choose | Campaign type | Condition stated |
|---|---|---|---|
| Sales, leads or store visits with automation across channels | Sales, Leads, or Local store visits and promotions | Performance Max | Performance Max is offered only for these three objectives |
| Store visits and local conversions | Local store visits and promotions | Performance Max | Enables local customer optimization; cannot be used with online campaign goals or with Performance Max campaigns that use products from Merchant Center (Google's product-data service) |
| Engagement on YouTube | Create the campaign with Demand Gen | [**Demand Gen**](14-glossary.md#demand-gen) (a campaign type for visual, discovery-style ads; section 2.7) | Stated for optimizing YouTube engagements |
| Hotels in Performance Max | Hotels under "What are you advertising?" | Performance Max | Choose Performance Max as the type first |
| Hotels in a Hotel campaign | Hotel | Hotel | Selected after choosing a campaign without a goal's guidance |
| Conversations from ads | Messages from your ads | Search | A message asset needs a WhatsApp or SMS number, or a URL for Facebook Messenger or Zalo, plus a starter message shown with the ad |

Sources: F5, F6, F17, F24, F51, F52, F67, F68, F76–F78, F189, F238

#### Where each type can show ads (channel settings)
A campaign's channel settings choose where ads may appear: Google Search, [**search partners**](14-glossary.md#search-partners) (other sites that show Google search results ads), and the Google Display Network (a set of partner websites, apps and Google properties that show display ads). The help pages list the priorities each type can set: [M]

| Campaign type | Channel priorities you can set |
|---|---|
| Search | Google Search, search partners, Google Display Network |
| Shopping | Google Search and Google search partners |
| Performance Max | Google channels, Google search partners, Google Display Network |
| Demand Gen | Search partners and Google Display Network each get their own priority level (the same is stated for Performance Max) |

To override the account's channel defaults for one campaign, choose "Use campaign-level settings" in that campaign's Settings. [M] For Performance Max, the asset group report can be segmented by Network (with search partners), which tracks individual asset performance across YouTube, Display, Search, Discover, Gmail and Maps. [M]

Sources: F163, F164, F203–F206, F86

#### Budgets and bidding settings made at creation
A budget is the amount you allow the campaign to spend. Four statements from the help pages describe how budget settings behave:

- Changing the average daily budget also changes the daily spending limit. [M]
- The campaign total budget feature tries to hit the spend goal by the set end date. [M]
- With demand-led budgeting, you can set higher daily budgets, but they will not be spent in full every day. [M]
- Once the start date of a copied campaign is selected (the default is today), its budget type cannot be changed. [M]

Google's help page on the bidding update of 17 August 2026 (section 2.7) says it changes only bidding, not the Google Ads auction mechanisms, and that the effect is the same across campaign types, although spend allocation across channels may change. [M]

For portfolio bid strategies (one strategy shared by several campaigns), every campaign in the portfolio must be linked to a shared budget that includes every campaign using that strategy; portfolio campaigns that are not linked this way are ineligible. [M] To appear in the conversion goal drop-down in the forecasting tool, conversion actions under a goal must be set to primary and added to forecastable campaigns. [M]

Target ROAS (return on ad spend, the revenue you want per unit of cost) aims to hit your stated ROAS on average over time, not every day. [M] Worked example: with a goal of 400% (4 units of revenue per 1 unit of cost), a day at 300% followed by a day at 500% averages to the goal, and neither day by itself is a failure of the strategy. [I]

After major changes such as creating a new campaign or bid strategy, the status can show Learning for up to 7 days. [M] Campaign changes are saved automatically as a draft while you create the campaign. [M]

Sources: F3, F4, F44, F45, F48, F72–F74, F112–F114, F117, F2219

#### Location and language settings
- Very small locations or radius targets may cause ads to show only intermittently or not at all, because small targets may not meet targeting criteria. [M]
- You can exclude locations so ads do not show there. Locations of interest cannot be locations that are excluded at the campaign level. [M]
- Location targeting cannot guarantee 100% accuracy in every situation. [M]
- In Shopping campaigns, location targeting uses a chosen city or state plus a selected radius. [M]
- Ads can show in a language other than the search language when Google is confident the user understands the ad's language. [M]

Common mistake: choosing a tiny radius to be "precise", then seeing little or no delivery. The help pages name the small target itself as a reason.

Sources: F11, F82–F84, F96, F97, F102

#### Reading results: impression share and related numbers
**Impression share** is the share of eligible auctions in which your ad appeared. Precisely, it counts auctions where your ad showed and auctions where it was competitive enough to show. [M] Search partners are not included in impression share data. [M] Shopping impression share and click share come only from Search Network traffic, not Display or Search Partners traffic. [M] Competitive metrics such as impression share and auction insights are typically updated once per day, and search click share has a 3-day delay. [M] Asset data updates daily, so report changes such as paused campaigns can take a day to appear. [M] Performance explanations do not show when the date range includes today. [M]

For clicks, Google states that Dynamic Search Ads and AI Max clicks are not part of Media Rating Council (MRC, an industry body that accredits ad measurement) accreditation for Search campaigns. [M]

Sources: F16, F20, F92, F214–F216, F225, F244

#### Testing a change with experiments
An experiment compares a changed copy of a campaign (the treatment) with the original (the control). Setup steps: select a test type and an eligible campaign as the control arm. [M] The experiment needs campaigns with enough volume for healthy Experiment Power, and the arm needs enough traffic for conclusive results. [M] Applying an experiment copies the treatment changes into the base campaign. Ending an experiment stops it without applying any changes. [M] An auto-apply option, when switched on, applies the changes if the treatment arm wins. [M] The default success metric is chosen from the experiment's campaign. [M] The Uplift experiment traffic split defaults to 50%. [M] The automatically chosen comparable campaign list appears one day after the experiment starts and can be edited until it ends. [M]

For trial campaigns, changes made to the base campaign sync automatically, typically within 15 minutes. After a sync error, syncing stops for the rest of the trial and base changes must be synced manually. [M] Avoid changing base campaigns during an experiment unless sync is on. [M] For the feed-only test, choose the Assets for retail campaigns subtype. [M] Ad group-level changes such as disabling Search Term Matching or adding URL inclusions cannot be made during initial experiment setup, though they can be edited later in the new campaign. [M]

Sources: F8–F10, F28, F29, F49, F50, F53–F57, F63, F64, F103, F157

### 2.2 Search campaigns

#### What a Search campaign is
A [**Search campaign**](14-glossary.md#search-campaign) shows text ads when people search on Google, and in the other places you allow. Unlike the automated types, it requires you to set up keywords, [**match types**](14-glossary.md#match-type) (rules for how closely a search must resemble a keyword) and their ad groups manually. [M] You also choose whether ads show on Google search, search partners and Google display ads. [M] Keywords themselves are covered in module 05.

Network settings are changed by opening the campaign, choosing Settings and expanding Networks. [M] Unchecking Include Google search partners limits ads to Google search pages in the Search Network. [M] The report table can be split with the Segment button by time, conversions, device or Networks. [M]

Sources: F203, F226, F228–F230, F239

#### Setup steps
1. In a new account, Google Ads may first ask for your business name and URL. [M]
2. Choose a goal. A Search campaign needs at least one conversion goal even if you skip the goal guidance. [M]
3. Choose whether to include Google search partners (see above). [M]
4. Add keywords. Keywords written without match-type symbols use broad match by default; a minus sign before a keyword excludes matching searches. [M]
5. Write the ad. A Search ad has 1 to 3 headlines shown as blue text at the top. By default only the domain of the final URL appears in the ad text. [M]
6. Changes are saved automatically as a draft during creation. [M]

Sources: F12, F117, F238–F243

#### Text asset rules
Headlines are limited to 30 characters, at least one must be 15 characters or less, and headlines are required. Between 3 and 15 headlines are used, and 11 or more are recommended. [M] Worked example: "Free Shipping" is 13 characters including the space, so it meets the 15-character rule and is far under the 30-character limit; a set of 3 headlines needs at least one such short one. [I]

Sources: F145

#### How Search campaigns compete with other campaigns for a search
When several keywords or campaigns could match a search term, Google applies priority tiers before the auction. [M]

1. First tier: an exact match keyword identical to the search term is prioritized over broad or phrase keywords and over Performance Max campaigns. [M]
2. Second tier: phrase and broad match keywords (including AI Max) or search themes identical to the search term. [M]

Keywords targeting the same domain that are eligible for the same search term do not compete with each other in the auction. [M] Relevance (AI relevance) is judged from the search term's meaning, all keywords in an ad group and the ad group's landing pages. [M] Example from the help page: for the search "skydiving certifications near me", only the Skydiving License ad group enters the auction, because its keywords are more related to the search. [M] Keywords with low search volume status are temporarily inactive and do not trigger ads. [M]

Negative keywords still apply when [**AI Max**](14-glossary.md#ai-max) (an opt-in feature set that extends Search campaigns with AI-driven matching and text) is turned on. [M]

Sources: F211, F219–F224

#### AI-driven text: text customization and Final URL expansion
**Text customization** lets Google AI generate new headlines and descriptions. **Final URL expansion** (FUE) lets Google AI swap your final URL for a more relevant landing page based on the search query and the user's intent, and generate dynamic headlines, descriptions and other assets. [M] The two use separate checkboxes under Asset optimization (turn on, then Save); Final URL text customization cannot be on unless Text assets is also selected. [M] FUE cannot be used if the advertiser has opted out of text automation. [M] To have Google AI write headlines and descriptions for Final URLs, you must opt into automatically created assets (ACA) for Final URL expansion. [M]

How it appears in the product: Google-customized text assets appear in the Added by column, labeled Google AI; pages chosen by FUE show Automatically selected in the Selected by column. [M] Controls: Final URL expansion can be turned off by unchecking its box during setup or in campaign settings; URL exclusion rules can block an entire category of pages. [M] To stop unwanted auto-generated text or images, disable Text Customization and possibly Landing page images. [M] Google customized assets can be removed, but removal is permanent, and disabling text customization marks them Removed and stops them serving. [M] Google says to keep text customization on to increase Search reach, because it selects landing pages dynamically. [M] Text ads can include the FUE opt-in and serve AI-driven headlines and descriptions. [M] By default, experiment setup turns on Text Customization, Final URL Expansion and Search Term Matching in the treatment campaign. [M]

Sources: F39, F71, F133–F140, F146, F155, F158–F162, F167, F190, F191, F195

#### Text guidelines (beta)
Text guidelines are written rules that limit what Google AI generates. They are an experimental beta with possible limits, need Text customization set to ON, support all languages, and can be viewed and edited in Google Ads Editor and through the API. [M] For Search, an AI Max opt-in with Text customization is required; copying works for Performance Max and for Search campaigns with AI Max. [M]

Rules of use: write direct requirements (conditional wording like "if possible" is not accepted), split multi-requirement guidelines into separate ones, and know that they do not set audiences or keyword targeting and cannot set audience-specific messages (use a separate ad group or campaign). [M] Risks: non-compliant Google-optimized assets can stop serving and be marked removed; inefficient or counterintuitive guidelines can remove many good assets and lower performance; Google cannot guarantee a specific ROI. [M] Where to find them: in Asset optimization, tick Customization for Text, then Add text guidelines; in an existing Performance Max campaign, under Brand identity in Brand guidelines settings. For a new Performance Max campaign, term exclusions and messaging restrictions go in the Text guidelines panel. [M] Copied guidelines are independent of the source and, if the target already has some, you choose to replace or add. [M]

Sources: F169–F187

#### Brand controls
Brand inclusions restrict ads to queries related to the specified brands, so ads do not show on queries without a brand name; negative keywords matching the inclusion terms may reduce performance. [M] Search brand exclusions were limited to select users during rollout, with wide availability expected later in 2024. [M] Brand guidelines add business name and logo through campaign settings; they require logos, up to 5 images; are stored per campaign; are inferred from the final URL the first time you use it; and can be changed during or after construction. [M] Business name and logo are not guaranteed to serve in every impression, and not every creative type supports rendering with them. [M] Moving to campaign-level brand guidelines may lose some data. [M]

Sources: F40, F43, F141–F144, F149–F153, F156

#### AI-generated images and videos
Generated images are based on the campaign's text assets or the landing page; those you create stay in the Asset library for 14 days unless used in a campaign. [M] Edits other than the listed tools are made by prompting in the freeform box. [M] Up to 15 videos can be added per orientation, and Google creates videos automatically when possible if none are added; each enhancement is reviewed before publishing. [M] For videos without voice-over, Google AI can turn one text asset into a voice-over. [M]

Sources: F129–F132, F147, F148

#### Localisation tool and language
The AI campaign localization tool supports Search campaigns only, with English (US) as the original source language. [M] Every asset and keyword in the original campaign must be in a supported source language. [M] Election-verified customers cannot use it. [M] It creates a new independent campaign and never changes the original. [M] Start by ticking an eligible campaign in the Campaigns table or from an Optiscore recommendation that Google Ads triggers when it finds opportunities; you can add global instructions such as keeping the brand name or a formal tone. [M] The Google tag needs installing only once per account. [M] From September 2026, Search campaigns no longer use a campaign-level language setting; ads match based on the language of the ads. [M]

Sources: F79–F81, F196–F201

#### Reporting, tests and related tools
- Ad variations test text ads, responsive search ads or a single change across campaigns and are available only for Search campaigns. [M]
- Search terms insights metrics include Search and Search Partner Network data, except search volume (Google Search only), and now include all categories and subcategories, not only the top 1000. [M]
- Google recommends portfolio bid strategies with shared budgets mainly for a collection of Search campaigns. [M]
- For single-item ads such as text ads, one impression counts for the campaign and one for the item. [M]
- Review summaries on Search ads are available only on Search campaigns, English-language ads in the US, Australia, UK and India, and not for sensitive categories such as pharmaceuticals; Google shows one only when predicted to help performance. [M]
- Travel formats and feed-based features require a Search campaign with AI Max on and a data feed selected (Hotel Center linked); each ad group in a Search campaign for travel can have no more than 1 item group; Booking Links are targeted only by item group and ignore keywords. Paid booking links carry an Ads badge and charge per click; free ones do not. Experiments cannot compare a Hotel campaign with a Search campaign for travel. [M]
- Map suggest ads need a Performance Max for store goals, Smart, or Search campaign; map search ads require location assets. [M]
- A Search campaign's feed data sharing setting can override the account-level selection. [M]

Sources: F87, F125–F128, F154, F165, F166, F192, F207–F210, F212, F213, F232–F237

### 2.3 Performance Max

#### What Performance Max is and what it asks the system to do
**[Performance Max](14-glossary.md#performance-max)** is a campaign type that runs ads across many Google channels from a single campaign, instead of one campaign per channel. The help pages say one campaign covers YouTube, Display (the network of partner websites and apps), Search, Discover (the Google feed shown on phones), Gmail and Maps [M]. For travel goals the list also includes a Travel channel [M]. The campaign uses Google's AI and **[Smart Bidding](14-glossary.md#smart-bidding)** (automated bidding that sets each auction's bid from predicted outcomes) to work toward the goals you choose [M].

Why it behaves this way: you do not pick channels, keywords or bids per placement. You hand the system three things, namely a goal (a conversion goal and a bid strategy with its target), a set of assets (headlines, images, videos and so on) and optional hints about audiences. The system then decides, auction by auction, which channel, which format and which asset combination to show. The help pages say bids are set from the advertising objective chosen for the campaign and adjust dynamically with the expected probability of a conversion and its value [M]. The bid strategy and its targets define the performance goals [M]. The channel mix is not fixed: it changes with your assets, customer demand and competition [M].

Google's own results claims, as of December 2026: advertisers using Performance Max saw an average 18% increase in total incremental conversions at a similar cost per action (CPA, the cost of one conversion) [M]; a separate Google internal study reports an average 27% increase in conversions or conversion value at a similar CPA or ROAS (return on ad spend, conversion value divided by cost) [M]; and a Nielsen marketing-mix-model meta-analysis commissioned by Google reports 8% higher ROAS and 10% higher sales effectiveness than Search-only strategies [M]. These are the platform's statements about itself, not independent measurements, and the pages do not give the conditions.

Sources: F271, F272, F279, F283, F286, F292, F293, F373, F405, F412, F453

#### Setting up the campaign: objective, goal and basic structure
A Performance Max campaign can be created with a Sales, Leads, Website traffic or Local store visits and promotions objective, or without a goal [M]. When you create the campaign manually you choose whether it optimizes for conversion value or for conversions [M]. If you set an end date on a manually created campaign, it is automatically set to 12 weeks after the start date [M].

There are no ad groups in the usual sense. In Search, an ad group collects related ads that share the same targeting; Shopping and Performance Max are the exceptions [M]. In Performance Max the equivalent unit is the asset group, covered in section 2.4.

Targeting is different too. All campaign types except Performance Max can use manual targeting, whereas Performance Max uses only **optimized targeting** [M]. That means audience selections are signals that help the machine-learning model, and ads may reach people outside them [M]. You cannot restrict Performance Max to one age range or a remarketing list; the help pages tell you to use audience signals instead [M]. Adding audience signals is optional [M], and Performance Max can show ads to people outside the signals when they are likely to convert [M]. Each campaign and each asset group can include only one audience at a time, though that audience can hold several segments [M]. Signals can be built from previous-purchaser data and from custom segments of keywords, URLs and apps [M].

Common mistake: treating audience signals as a filter. The pages say they are hints, so a tight signal list does not stop delivery to others [M][I].

Performance Max and AI Max for Search both use keywordless targeting (no manual keyword list) rather than manual keywords, and the available controls differ between the two [M]. A search theme is the closest thing to a keyword: Performance Max search themes behave like phrase or broad match keywords in Search campaigns [M].

Other setup facts, as of December 2026:
- Without a website you can create a Google Business Profile landing page for Performance Max [M].
- Performance Max campaigns can be copied, but listing groups are not copied [M].
- After the third-party-interface change, Performance Max campaigns are managed at ads.google.com rather than through third-party interfaces, and that third-party platform supports only creating them [M].
- To target each language separately, create one Performance Max campaign per language [M].
- Automated rules (scheduled actions such as changing status, budget or bids) are available [M].
- Performance Max and Search campaigns need 1-2 weeks to adjust to significant campaign changes [M].

Sources: F269, F270, F300, F301, F302, F308, F309, F334, F335, F375, F394, F468, F469, F501, F502, F503, F504, F510, F512, F548, F666, F314

#### Channels, billing and what "judge at campaign level" means
Performance Max has no startup costs, and it charges only for the performance an ad earns [M]. How you are billed depends on where the ad ran, not on the bid strategy [M]:

| Where the ad runs | Billed on |
|---|---|
| YouTube instream | CPM (cost per thousand impressions) |
| Image ads on Discover, YouTube home feed or watch next feed | Clicks to the website |
| Search or Shopping | Clicks |
| Display | Clicks or engagements, depending on ad format |

Sources: F396, F397, F398, F399, F400, F401, F402

Because the system moves money between channels, Google says to judge results at the campaign level, not channel by channel [M]. Placement reports exist for brand-safety checks, not for judging performance [M]. YouTube Shorts placements are included automatically, but you cannot buy Shorts ads separately inside Performance Max [M].

Sources: F403, F404, F411

#### Budgets: average daily budget, spending limits and total budgets
The campaign budget is the amount you are willing to spend on the campaign [M]. Under an **average daily budget** the system may spend more or less than the figure on a given day; over a month it averages out to the figure you entered [M].

The limits behind that (as of December 2026, for most campaigns):
- Daily spending limit = 2 × average daily budget [M].
- Monthly charges are capped at 30.4 × average daily budget (30.4 is the average number of days in a month) [M].
- If you set different budgets for a day, the daily limit uses the highest average daily budget you chose for that day [M].
- With ad scheduling, the monthly limit stays at 30.4 × the average daily budget [M]. If the schedule turns off whole days and leaves 15 or fewer, the daily cap means the month can cost at most daily budget × 2 × scheduled days. Since 1 June 2026 pacing aims at the full 30.4 times the daily budget however many days the campaign runs, so with 15 days or fewer it is the daily limit that holds spend down: in Google's example a $100 budget on 10 scheduled days paces toward $3,040 but can spend at most $2,000 [M]. Google says campaigns scheduled for 15 days or fewer and limited by budget typically spend the maximum daily amount, though reaching it depends on inventory, competition and bid targets [M]. Pay-for-conversions campaigns and Performance Max campaigns with pay-per-lead goals have no daily limit, only the monthly one [M].
- If you change the budget mid-month, the rest of the month paces to the new daily budget times the calendar days left in the month, and daily spend on active days still does not exceed twice the new daily budget [M].

Worked example [I]: average daily budget $100. The daily limit is 2 × $100 = $200. The monthly cap is 30.4 × $100 = $3,040. On the 21st of a 30-day month you raise the budget to $120; 10 calendar days remain, so the rest of the month paces to 10 × $120 = $1,200, and no active day should exceed 2 × $120 = $240.

A **campaign total budget** is the alternative: you give one amount for a whole flight and the system adjusts daily spend to try to spend it by the end date [M]. Details:
- The minimum period is 3 days; start and end dates can match an event lasting 3 to 90 days [M].
- Performance Max supports these bid strategies with campaign total budgets [M]. Total budgets also maximize use of the budget over the date range unless the campaign is target-constrained (held back by its Target CPA or Target ROAS) [M].
- You are billed no more than the total entered, even if more traffic is served [M]. Example from the help pages: a 2-week flight with a $10,000 USD total can be billed at most $10,000 USD [M]; the implied average is about $714 per day [I].
- There is no daily limit under a total budget. A day can spend more than twice the daily average when early-flight underspend is significant; after a high-utilization day the system spreads the rest at a lower level and never exceeds the total [M].
- Copying a campaign keeps a total budget only if the original already used one [M].
- In a new campaign, changing the end date or raising the budget suddenly can cause uneven spend and performance shifts [M].

Where it appears: the budget field in campaign settings; the budget health check note tells you to raise the budget to reach more people and get more conversions, or to raise the bid to use more of the budget, naming the bid that could maximize it [M]. Campaigns with a limited budget are more likely to have performance fluctuations [M].

Sources: F257, F258, F259, F260, F261, F262, F263, F264, F265, F266, F267, F268, F275, F276, F296, F336, F359, F360, F361, F362, F363, F364, F459, F549, F550, F2221, F2222, F2223, F2224, F2225, F2226

#### Channel prioritization and budget allocation
**Channel prioritization** lets you mark each channel (for example Search, YouTube, Display) as High or Low priority. Help pages say Search, Shopping, Performance Max and Demand Gen campaigns (rolling out) allow this, and give Low-priority channels an optional best-effort daily budget allocation percentage; spend within those limits stays automated [M]. Limits as of December 2026:

- Every channel is High priority by default [M]. The AI aims to spend on Low channels only after High channels [M].
- With Target CPA or Target ROAS, High channels are spent within your target before any remaining budget goes to Low channels [M]. If such a campaign is not limited by budget, prioritization does not change how budget is spent [M]; if it is limited by budget, budget moves to Low channels when High-channel spend would exceed the target [M].
- With Maximize Conversions, Maximize Conversion Value, Maximize Clicks, Manual CPC and Target Impression Share, unspent budget goes to Low channels [M].
- The allocation is a percentage of the average daily budget. Example: 5% of a $1,000 daily budget aims to keep a channel at or below $50 per day [M]. It is best-effort, so a channel may occasionally exceed it [M]; it resets every day and unspent or overspent amounts do not carry over [M].
- Setting a Low channel's allocation to 0% stops Google spending on it [M]. Without a budget limit, priorities have no effect, but any allocation you set still applies [M].
- Demand Gen supports prioritization but not budget allocation [M]. Campaign total budgets work with prioritization only for Demand Gen; for other types, prioritization does not apply to campaigns using total budgets [M].
- Scope: an account-level default applies to every eligible campaign of that type unless overridden at campaign or shared-budget level [M]. For a shared budget the allocation covers all campaigns sharing it, and they must be the same campaign type [M]. It cannot be set from a manager account (MCC) [M]; manage it directly in Google Ads or Search Ads 360 [M]. Multi-campaign shared budgets are not supported in custom experiments, and all experiment channels share one priority tier [M].
- Search campaign priorities set before February 2027 apply right away and replace Display Expansion budget behavior; to keep the current Display Expansion setup, set Google Display Network to Low with a 50% allocation [M].

Why this matters: it is the closest the platform offers to a per-channel budget, and it is soft, not a cap [I].

Sources: F470, F471, F472, F473, F474, F475, F476, F477, F478, F479, F480, F481, F482, F483, F484, F485, F486, F487, F488, F489, F490, F491, F492, F493, F494

#### Final URL expansion, text customization and landing page images
**Final URL expansion** lets the system send traffic to pages on your site other than the Final URL you entered, and generate matching headlines. It is on by default [M], and Google recommends keeping it on for the maximum performance benefit [M]. With it on, ads may serve to additional URLs on the Final URL domain [M]; it sends traffic only to URLs that are query relevant and themed to the ad group [M]. With it off, ads serve only to the Final URL plus Merchant Center product URLs in listing groups [M], or to URLs in the page feed and asset groups [M]. It is not supported when a campaign runs for store goals only [M].

Controls and warnings:
- URL Contains rules in asset group settings can include all URLs containing a path such as /shoes; overly broad rules can significantly limit the AI's ability to find relevant traffic [M].
- To include page-feed URLs, attach a page feed to the campaign and select them with custom labels in asset group settings [M]. Page feeds can be used only when text customization is on, meaning the Text assets with Final URL setting [M].
- For campaigns linked to Merchant Center, the asset group Final URL should match the domain verified in the Merchant Center account [M]. Marketplace, multi-business and multi-domain advertisers may see mismatched headlines with expansion on [M].
- Removing an expanded Final URL asset removes it from the whole campaign, across all ad groups and URLs [M].
- If the campaign uses a tracking template, verify that a dynamic landing page from expansion works before enabling AI Max [M].
- Campaign priority applies only to shopping formats and affects text customization, not Final URL expansion [M].

**Text customization** (Google AI writing ad text from your landing page) sits under Asset Optimization in campaign settings (reached from the gear icon on the Campaigns page) [M] and is currently served only on Search inventory [M]. **Landing page images** lets the AI extract visuals from your landing page when it predicts better performance; it can be switched per campaign, in the Images tile under text customization when creating or in the Asset optimization menu of an existing campaign [M].

Google's help page, still worded as upcoming when read on 16 December 2026, says that from September 2026 the Performance Max campaign-level language setting no longer applies to Google Search Network ads. Language settings still apply to YouTube, Display, Discover and Gmail, and Shopping ads are not affected [M]. On the Search Network, ad candidates are prioritized by AI in the most relevant languages for the user [M]. With several language targets, the first language entered is used for automatic text assets [M]. Starting from the older setting, negative location targets can no longer be PRESENCE_OR_INTEREST for Search, Display, Performance Max or Shopping; the default is PRESENCE, and using the removed value returns a SettingError [M].

Sources: F281, F282, F303, F304, F310, F318, F319, F320, F418, F419, F420, F421, F422, F423, F435, F450, F451, F463, F464, F465, F466, F467, F592, F593, F598, F600, F601, F602, F603, F624, F646, F647, F652, F653, F660

#### Brand controls
Performance Max infers brand elements (name, logos) from your final URL, which you can review and fine-tune [M]. Brand guidelines support one business name and up to 5 logos per campaign [M]. After mid-April 2025 Google uses the business name and logos from the top-performing asset group for each campaign; with different names or logos across asset groups the AI prioritizes the best-performing assets [M]. Accounts not updated by that change used the business name and logos of the top asset group automatically [M]. To upgrade an asset group, open Edit assets and choose Update brand guidelines [M].

**Brand exclusions** stop the campaign taking searches for named brands. They are compatible with Performance Max [M]. They cover Search, Shopping and YouTube search inventory, and Shopping ads can optionally still appear for excluded brands [M]. The AI Max upgrade of brand exclusions does not affect Performance Max [M]. **Brand settings** (a brand list plus inclusions) direct branded traffic to Search and Performance Max campaigns; a brand list must exist first [M]. An existing campaign serving non-brand queries may see lower performance once brand inclusions are added [M]. Ad group-level brand inclusions take priority over campaign-level ones, and campaign-level ones still apply to ad groups without their own [M].

Negative keywords: Performance Max supports campaign-level negative keywords and negative keyword lists, up to 10,000 per campaign, applying to Search and Shopping inventory [M]. Older text saying they are unavailable is outdated [M].

Sources: F321, F322, F323, F324, F342, F357, F358, F378, F555, F604, F605, F620, F621, F622, F623

#### Assets and automated creative
Performance Max accepts image, video, text and these extension-type assets: Location, Affiliate location, Callout, Call, Sitelink, Structured snippet, Lead form and Price [M]. Message assets can be set up in new and existing Search and Performance Max campaigns [M]. Image rules [M]:

| Image type | Recommended | Minimum | Max file size |
|---|---|---|---|
| Horizontal 1.91:1 | 1200 x 628 | 600 x 314 | 5120 KB |
| Square 1:1 | 1200 x 1200 | 300 x 300 | 5120 KB |
| Square logo 1:1 | 1200 x 1200 | 128 x 128 | 5120 KB |
| Horizontal logo 4:1 | 1200 x 300 | 512 x 128 | 5120 KB |

HTML5 ads for Performance Max must include the listed meta tags, productType dynamic and vertical RETAIL [M]. Include a video asset at least 10 seconds long [M]. If you upload no video, Google AI generates one from the campaign's existing assets, and creates extra versions to improve performance [M]; with a Merchant Center feed, feed text and product images are the inputs [M]. When you upload your own videos, auto-generated videos are disabled [M]. The first auto-generated video also creates a Google-owned channel to hold them; they preview in Asset Group details, labeled "Automatically created" [M]. There are no dedicated companion banners; the YouTube channel banner or gray triangles are used [M].

**Sourced videos** are on by default in all new Performance Max campaigns [M]: the AI finds videos only from approved sources (social platforms, the landing page, the linked YouTube channel) [M] and uploads them to a Google-owned channel branded with your logo and business name [M]. Campaigns need a daily budget above $5 USD [M]. Up to 10 crawled videos can be added to an asset group [M]. The option sits in the Asset group section [M]. Videos must be on a YouTube channel before they can serve; your own channel needs upload permission for the Google Ads account, and videos in a brand channel can only be removed by signing into that channel [M].

Other creative features: added voiceover is for now available only in Performance Max [M]; the Enhancement checkbox in the Video dropdown of Asset optimization turns asset enhancement on or off [M]; both orientation models are supported, controlled at campaign level [M]; for image extraction the campaign-level control overrides the account-level setting [M]; account-level automated assets are managed from the account-level automated assets page via More in the Association table report [M]. Automated promotions serve within Search and Performance Max campaigns that use location assets [M]. Google recommends following Ad Strength guidance until it reaches Excellent [M]. AI label status shows in the "AI label" column in the Asset library and reporting [M].

Sources: F305, F306, F307, F327, F328, F329, F330, F331, F332, F333, F413, F414, F415, F416, F417, F426, F429, F430, F431, F434, F442, F443, F444, F445, F446, F514, F599, F632, F643, F650, F651, F316, F317, F325, F655

#### What Performance Max is and is not compatible with
The help pages list these as not compatible with Performance Max (as of December 2026) [M]:
- Ad schedule bid adjustments, device bid adjustments and location-based bid adjustments.
- Portfolio bid strategies (a bid strategy shared by several campaigns) and shared budgets. Portfolio strategies in general work only with Search, Display and Shopping and cannot optimize across channels.
- Similar audiences, and manager-account (MCC) level audience lists for audience signals.
- App assets; Brand Lift and Search Lift studies; the Bulk tool; Campaign manager; the testing tracking template; the viewable impressions column.
- URL expansion inheriting assets from Search campaigns.

Partly compatible or compatible: ad destination segmentation works only partially because not all channels are compatible; brand exclusions and placement exclusions are compatible (placement exclusions are set at account level); uplift experiments work with Performance Max campaigns that do not link to Merchant Center, and A/B experiments can compare those with Shopping campaigns [M]. Feed data sharing is set at account level (On is recommended, so Search, Performance Max and Performance Max for Travel Goals receive feed data by default); a campaign-level setting is not available for these types [M]. Location groups for stores are set under store locations in campaign settings [M].

Decision it drives: if your account relies on device or location bid adjustments, those levers do not exist here; change the target or split campaigns instead [I].

Sources: F294, F295, F340, F341, F342, F343, F344, F345, F346, F347, F348, F349, F350, F351, F352, F353, F354, F355, F356, F370, F371, F528

#### Bidding and Smart Bidding Exploration
Performance Max bids use Google AI and are set from the campaign's advertising objective [M]. Search, Shopping and Performance Max campaigns are eligible for **Smart Bidding Exploration** (a setting that lets the system test more, possibly lower-return, auctions to find new conversions) [M]. Details [M]:
- Performance Max campaigns without a Merchant Center feed get exploration on Search traffic only; with a feed, one toggle turns it on for both Search and Shopping traffic.
- Shopping and Performance Max campaigns must use campaign-level bid strategies; moving them to a portfolio strategy turns exploration off, and portfolio bidding is currently not supported while exploration runs.

Pre-fill (copying settings from an existing Performance Max campaign when creating a new one) imports targeting audience settings, recommends a slightly higher CPA than the existing campaign, and pre-fills only the top 5 asset groups by previous 30-day spend when there are more than 5 [M]. Campaigns using value-based bidding (Target ROAS or Maximize conversion value) are not eligible to be copied through pre-fill [M].

Judging results: daily ROAS should not be used because of natural day-to-day fluctuation [M]; wait 1-2 conversion cycles before judging actual performance in the bid strategy report [M]; the Conversions column in the asset report is what Performance Max optimizes [M]. Another feature's eligibility list for Search, Standard Shopping and Performance Max requires no bid strategy change in the last 7 days, at least 3 clicks, at least 10 impressions, at least 1 conversion or conversion value, and spend above 0 in the last 17 days [M]; the help page snippet available does not say which tool it gates (see "What is not known").

Sources: F279, F372, F366, F455, F456, F460, F495, F496, F497, F498, F499, F500, F537, F538, F539, F540, F541, F654

#### Store goals, local, re-engagement and new customers
**[New customer acquisition](14-glossary.md#new-customer-acquisition)** (NCA) means telling the bid strategy to value people who have not bought from you before. Google recommends Bid higher for new customers if you worry about performance under exclusive bidding, because it does not limit reach [M]. Performance Max for store goals (promoting physical stores) can only use the New Customer Only mode [M].

Re-engagement targets previously inactive customers. For now it exists only in Performance Max, is planned for Shopping later, and requires purchase conversion goals plus NCA in the New Customer Value setting [M]. Google recommends raising the budget by at least 20 percent initially when focusing on previously inactive customers [M]. Worked example [I]: a $100 daily budget becomes at least $120.

Store and omnichannel guidance [M]:
- Store goals need a minimum of 10 business locations spread across a wide distribution of stores.
- To optimize only for offline sales, use a dedicated Performance Max for store goals campaign with local inventory ads; keep geo-targeting at all countries and use listing groups to target stores.
- For omnichannel goals, align geo-targeting with offer eligibility at country level. If the account is not yet eligible for store visits or sales, an omnichannel campaign can cover both local and online success.
- With Performance Max for Retailers, online and local inventory both serve unless listing groups are filtered to one. To target only local offers, subdivide listing groups by channel and select local stores; the channel dimension can be added in Report Editor or as a column in the listing groups tab.
- The Local customer optimization toggle is available only when a new campaign optimizes only to offline goals; to return to standard store goals, disable it and Save.
- Promoted pins show your logo in a store-goals campaign, and placesheet ads are served by Travel or Performance Max for store goals campaigns.
- Store Visits columns can be added to review store visit performance.

Sources: F313, F315, F337, F338, F339, F427, F428, F461, F462, F515, F523, F524, F525, F526, F527, F529, F692, F693

#### Performance Max for travel goals and Comparison Shopping Services
Performance Max for travel goals promotes hotels. Facts from the help pages [M]: ad previews show placeholder prices, because specific pricing cannot be shown; the campaign aims for maximum third-party price coverage without guaranteeing it; it can use smart targeting of property terms on Search and Travel Made for you Audience Hints. Setup: the data feed chosen at setup cannot be changed; set up conversion measurement on your site and booking-engine confirmation pages; Sales is the recommended objective (Sales and "Create a goal without guidance" both show the hotel selection module); use only purchase goals; store visit goals cannot be used; if the "What are you advertising?" section does not appear the account lacks prerequisites; up to 100 hotels per campaign; one language per campaign; wait at least 6 weeks before assessing performance. Running it with a standard Performance Max campaign on the same location and language is technically possible but strongly discouraged because they compete; different locations or languages are fine. Itinerary conversion value rules affect both reporting and bidding in Hotel and Performance Max for Travel Goals campaigns.

In countries in the Comparison Shopping Service (CSS, a partner site that lists your products) program, Performance Max can be used with any CSS you work with; those ads appear on general search results pages and on surfaces the CSS has opted into [M].

Sources: F284, F285, F289, F290, F297, F299, F383, F384, F385, F386, F387, F388, F389, F391, F392, F393, F410, F379, F380, F381, F382, F395, F516

#### Overlap with Search and Standard Shopping
When several Performance Max campaigns in one account target the same products, the one with the highest **[Ad Rank](14-glossary.md#ad-rank)** (the auction score from bid, quality and expected impact) serves [M]. Google's Performance Max guidance advises confirming Performance Max is not running alongside overlapping Shopping campaigns, to avoid bidding in unwanted auctions; Google's Shopping onboarding guide says that if both target the same products, Ad Rank decides which serves [M]. The two official pages therefore point in slightly different directions: the Performance Max page advises avoiding overlap, while the Shopping page treats shared products as allowed and settled by Ad Rank [M]. Running Standard Shopping next to Performance Max to gather product data or keyword ideas is a practitioner tactic, not an official recommendation. For Search overlap, see section 2.4 below: when a search term matches both a Search keyword and a Performance Max search theme and neither is identical, the higher Ad Rank wins [M].

Sources: F365, F374, F672, F675

#### Reading the Performance Max reports
**Channel performance report.** It breaks results down by channel and, for Shopping inventory, identifies Shopping inventory through the Ads using product data segmentation [M]. Time series charts require active campaigns using channel performance reporting [M]. The expanded reporting may cause a one-time rise in impressions and clicks, for Performance Max only [M]. The Listing groups tab reports only at product level, so its metrics can differ from the Campaign tab [M]. Because the mix shifts with demand and competition, read channel shares as outcomes, not settings [I].

**Asset reports.** Open from the Assets item in the Campaigns menu; an asset report requires a campaign to be set up first [M]. Default asset-level metrics are conversions, conversion value, impressions, clicks and costs [M]. Conversions and Conv. value show by default and also appear in the Asset Associations report [M]. Some uploaded assets never serve even when eligible, so many show 0 conversions [M]. Ratio metrics (CTR, CPC, CPA, ROAS) are directional only; evaluate at asset-group or campaign level [M]. Each asset gets a rating label compared with same-type assets (Low means one of the lowest performers; Unrated means too few assets to rank) [M]; a cross-campaign report lists only assets in active ads with impressions in the last 30 days [M]. Reports cover single assets, asset groups, campaigns or several campaigns [M].

**Other reports and tools** [M]: search terms insights (Search, Performance Max and Shopping); the product titles report (a sample of AI-created titles shown); the expanded final URL assets report; the cart cross-sell report (Template gallery, Performance summary section); Report Editor under the Campaigns menu, with Table, Line, Column, Bar, Scatter or Pie charts, and Ad format as a row or column (other campaign types drop out when you filter by Ad format); item reporting (one impression to the campaign and one to each item when an ad shows several); click share, available for Performance Max at campaign level and shown as "--" when clicks are too few; conversion lag reporting; and the Performance summary card with AI summaries. Ask Advisor is in beta. Performance explanations cover only the last 90 days and some campaign types. Only the Video Viewability Report is submitted for MRC accreditation of video metrics; other dashboards are not [M]. Comparable Performance Max campaigns appear on the Report page only after comparable campaign reporting is enabled [M]. Impression share is available at campaign, ad group, product group and keyword level [M]; eligible impressions are estimated from targeting, approval status and quality [M].

Sources: F273, F274, F277, F280, F312, F311, F366, F367, F368, F369, F424, F425, F436, F437, F438, F440, F441, F447, F448, F449, F450, F452, F453, F505, F506, F507, F519, F520, F530, F547, F565, F579, F580, F581, F638, F639, F640, F648, F649, F668, F669, F287, F288

#### Testing Performance Max
Experiments run 2-12 weeks for custom, Performance Max, ad variation and Shopping tests [M]. Control and test groups should use the same settings [M]; a 50/50 split is suggested for faster results [M]. Campaign Guidance is available for all Performance Max experiments [M]. Asset tests use one campaign with traffic split [M]; a video test needs video assets and gives control no user-uploaded or auto-generated videos [M]; a feed-only test needs a campaign with at least one paused feed-only asset group [M]. For upgrade-eligible control campaigns the only treatment is a new Performance Max campaign [M]. The results table shows whether the data is conclusive [M]. You can also run an A/B experiment on asset group changes with Save and test under Edit assets [M].

Sources: F376, F377, F406, F407, F408, F409, F522, F629, F630, F631, F641, F691

### 2.4 Asset groups and priority

#### What an asset group is
An **[asset group](14-glossary.md#asset-group)** is the Performance Max unit that replaces the ad group. It holds the creative (images, logos, videos, headlines, descriptions), a final URL, optional audience signals and, if the campaign uses a Merchant Center feed, the products it covers. You can add one asset group when building a campaign and more to existing campaigns [M]. Google AI assembles an asset group's assets into all applicable ad formats for the campaign goal [M]. Assets are measured in reports for one asset, an asset group, a campaign, or several campaigns [M].

Each asset group may carry one audience [M], chosen under the asset group's Audiences section as an existing audience or a new one [M]. Made for you audiences can be saved, edited and reused; saving under a new name limits edits to one campaign or group [M]. Age and gender show by default; household income and parental status come through Additional demographics [M].

Sources: F565, F567, F568, F586, F587, F588, F589, F613

#### How many asset groups, and how to divide products
Give each asset group a different set of products to avoid listing group overlap [M]. Use product filters to limit an asset group's products to the most relevant landing page [M]. Copying an asset group linked to Merchant Center does not copy its listing groups [M]; removed campaigns, ad groups and asset groups cannot be restored or copied [M]. Disapproved ads should be removed before copying an ad group [M]. For a Performance Max for travel goals campaign, asset groups equal properties: at most 100 [M], built from an existing or new hotel feed but not copied from another campaign [M]; three options exist to add them [M]; a new hotel group gets an automatic travel audience signal [M]; publishing can fail at maximum asset counts (for example 20 images and 50 videos across 100 hotels), so split into smaller campaigns [M].

Minimum content: at least 7 image assets including one 1200 x 1200 [M]. Another page says add 4 or more unique images at the ad group level [M]; the two pages give different counts and neither explains the difference. Wait about 2-3 weeks after upload before checking Ad strength and Asset group status, then replace low performers [M]. Upload new assets at least 3 days before a sale, ideally 1-2 weeks ahead, so the group can ramp up [M].

Sources: F567, F583, F584, F585, F606, F608, F609, F610, F611, F612, F619, F625, F626, F627, F628, F709, F710, F711, F712, F713

#### Listing groups
A **[listing group](14-glossary.md#listing-group)** is a slice of your product feed that an asset group is allowed to advertise, such as one brand or one custom-label value. Each asset group can hold up to 1,000; more is not recommended because performance may suffer [M]. Rules [M]:
- Product type can be subdivided up to 5 levels deep.
- Category subdivision works only in 12 listed countries.
- Up to 5 custom labels can be set in product data; Google recommends grouping items with custom labels and targeting those labels.
- The Brand attribute must be clearly visible on the product packaging.
- To exclude a subdivision, click the green circle next to its name and select Exclude.
- Use the URL contains rule to let an asset group use all eligible domain URLs; use page-feed custom labels for page-feed URLs.

Sources: F569, F570, F571, F572, F573, F574, F575, F576, F592

#### Managing assets inside a group
Assets cannot currently be removed or paused one at a time at ad or asset group level [M]; removal requires acknowledging permanence and clicking Confirm [M]. Do not remove assets unless you reach the upload limit [M]. Adding or changing assets or an asset group sends them back for policy review [M]. Asset studio is under Tools, then Asset library [M]. Image upscaling works only for asset groups and responsive display ads and saves to the Asset library [M]; edited images become new assets in a named folder and originals are untouched [M]. Auto-generated video appears only when an asset group has no active user-uploaded video [M]. Asset group URL options (found at asset group level) include tracking template, Final URL suffix and custom parameters, using the ValueTrack parameters available in Performance Max [M]. When tracking templates exist at several levels, the most specific wins [M]. Asset group rule creation uses a drawer with Name, Owner, Action, Apply to, Conditions, Frequency and Email results [M]. A translation table shows each asset back in English before publishing [M].

Reading asset numbers: when an ad earns a conversion, every asset in the ad gets the credit, so values cannot be summed to the group total [M]. Example from the help pages: one conversion on an ad with a headline, description and image credits all three assets [M]; so asset totals can exceed the group total. Each served asset is counted once for its own metrics [M], and summed impressions, clicks or costs may not match group totals [M].

Sources: F513, F594, F595, F596, F597, F614, F616, F617, F618, F632, F633, F634, F635, F636, F637, F642, F656, F667, F577, F578, F694, F716

#### How Google decides which ad group or asset group serves
When more than one ad group or asset group could show for a search, the help pages describe these rules [M]:

1. Disapproved: an ad group whose creatives or landing pages are all disapproved cannot match; a keyword cannot serve outside the ad group's targeted location.
2. First tier: an exact match keyword identical to the search term comes before broad or phrase keywords and before Performance Max campaigns. "Identical" includes a spell-corrected search, but not a plural or a synonym.
3. Second tier: phrase and broad match keywords (including AI Max) or search themes that are identical to the search term.
4. If nothing is identical, AI prioritization by relevance picks only the most relevant ad groups; this applies to keyword-based Search campaigns, including AI Max ad groups with keywords, and to Performance Max asset groups with search themes. Relevance comes from the meaning and context of the search, all keywords in the ad group and its landing pages. Google says searches of this kind (Lens, AI Mode, AI Overviews, auto-complete) are not considered technically identical to a keyword, so keywords may not automatically be prioritized and AI relevance prioritization applies. These preference rules do not apply to Shopping or other Google inventory, so a Shopping ad may show beside an exact match ad.
5. Ties: when several have equal priority, the highest Ad Rank wins.
6. Dynamic Search Ads, AI Max ad groups without keywords and asset groups without search themes are selected on highest Ad Rank against other ads in the account.

The Ad preview and diagnosis tool shows whether AI prioritization rejected your ad group [M]. In a budget-restricted campaign a keyword may not trigger an ad even if it would otherwise be preferred [M].

Worked example [I], illustrative: Search campaign A has the phrase keyword "running shoes" and Performance Max campaign B has the search theme "running shoes". A search for "running shoes" is identical to both, so Ad Rank decides. A search for "trail running shoes sale" is not identical to either; AI prioritization narrows to the most relevant ad groups and Ad Rank breaks any remaining tie. If campaign B has no search themes at all, it competes only by Ad Rank.

For bids across campaigns: the auction selects the campaign with the highest effective bid when several target the same traffic [M]. Combined bid adjustments may raise a base bid by up to 10x [M]. Bid adjustments apply unless their campaign or ad group is paused; campaign-level ones apply to every ad group; an ad group device adjustment overrides the campaign one [M].

Sources: F551, F672, F673, F674, F675, F676, F677, F678, F697, F698, F699, F700, F701, F717, F219, F220, F2220, F2227, F2228, F2229

#### Campaign priority in Standard Shopping
**[Standard Shopping](14-glossary.md#standard-shopping)** campaigns (product ads from a Merchant Center feed, with product groups and manual bids) have a setting called campaign priority: Low, Medium or High [M]. It matters only when several Shopping campaigns promote the same product [M]:
- The highest-priority campaign places the bid, even if a lower-priority campaign has a larger bid [M].
- When it runs out of budget, the next lower-priority campaign bids [M].
- With equal priority, the highest bid among them is used [M].
- Budget is spread through the day, so a High campaign may sit out an auction to save funds even when budget remains [M].
- Google recommends high priority only for a subset of products, such as sale items [M]; for a flighted (time-limited) campaign use High and put the evergreen campaign on Medium or Low [M].

Worked example [I]: campaign Sale (High, $2 bid) and campaign Always-on (Low, $5 bid) both include shoe X. Sale places the bid ($2) while it has budget; if it has spent its daily budget, Always-on bids its $5.

Ad groups within a Shopping campaign share the campaign name, merchant account, country of sale, inventory filter and priority [M]. In bulk uploads, a new "Everything else" product group with no previous bid uses the default ad group bid; removing a subdivision removes its product groups; "Everything else" can only be removed by deleting its parent subdivision [M].

Sources: F615, F679, F680, F681, F682, F683, F684, F685, F686, F687, F688, F689, F690

#### Travel-campaign limits at ad group level
For hotel (travel) campaigns: each ad group can have one item group with up to 20,000 rules, and up to 20,000 manual bids across item bids, keyword bids and bid adjustments [M]. Each Item ID counts as one rule; a Location City rule counts once however many items match [M]. New feed items are matched to item groups automatically [M]. Booking Links serve only in ad groups with an item group [M]. A hotel group bid overrides an ad group bid (1% CPC beats 2% CPC); bids are set at ad group level and for CPC% a maximum effective bid limit is set at campaign level [M]. Max. CPC of 0 in a hotel group report errors; use Excluded [M]. Each ad group can hold up to 20,000 hotel group bids [M].

Sources: F543, F544, F545, F662, F663, F664, F665, F702, F703, F704, F705, F706, F707, F708

### 2.5 Performance Max with pay-per-lead goals

#### What it is
A [**pay-per-lead**](14-glossary.md#pay-per-lead) Performance Max campaign is a Performance Max campaign whose bill is based on contacts, not clicks. Most Google Ads campaigns charge when someone clicks. Here the advertiser is charged only when a customer contacts the business through the ad, and not for website clicks. [M] A "lead" is therefore the unit of billing as well as the unit of measurement. This format is the route by which advertisers who used Local Services Ads (the older, separate Google product that charges per lead for local service businesses) are being moved into Google Ads. [M] As of December 2026 the platform's help pages describe it as in an initial launch phase and the list of eligible business categories as changing over time. [M]

Why it behaves this way: because the system is paid per lead and not per click, it has no keyword list to bid on. These campaigns have no keyword targeting. [M] Targeting comes from business data (categories, service areas, a business profile) and not from search terms the advertiser chooses. [M] [I]

Sources: F725, F770, F775, F785, F791

#### Who can run it
- The business must be located and operate in the United States. [M] Local Services ads in general are available only in the United States. [M]
- A verified Google Business Profile (the free listing that shows a business on Google Search and Maps) is required. [M] Selecting a Business Profile in the campaign creates an account-level link, and pay-per-lead campaigns require that link. [M]
- The business must fall in an eligible storefront or home-services category. [M]
- Extra verification and background checks may apply, depending on category and location. [M]
- During the migration from Local Services Ads, businesses in advanced-verification categories or in unsupported regions must keep managing their campaigns in the old Local Services Ads portal. [M]
- Target locations must be in the same country as the linked Business Profile. [M]

Sources: F725, F777, F778, F779, F782, F785, F786, F793

#### How a lead is defined and charged
A **direct phone call conversion** is required. It counts answered calls, voicemails and return calls to missed connections. [M] Phone calls are a required primary conversion goal, and phone calls must be selected as a conversion action. [M] Only phone leads that meet a minimum call duration are charged. [M] No help page found gives that minimum duration as a number.

The campaign offers 3 local conversion goals, which define how customers can contact the business. [M] Phone calls are one of them, and the others cover message contacts. [M] [I] For message leads, the customer's name, ZIP code and requested job details are shared with the business. [M] Pay-per-lead goals must use these verified local service goal configurations, unlike standard campaigns, which allow custom conversion actions. [M] Practical consequence: an advertiser cannot redefine a "lead" to mean something else, such as a form fill on the website. [I]

Google replaces the customer's phone number with a forwarding number and a unique per-lead extension code. [M] This lets the system recognise each call as one lead and measure its duration. [I]

Three mechanisms protect the advertiser from paying for poor leads:
1. The **Charge Status** column shows whether each lead is charged, in review, or automatically credited by spam and duplicate filtering. [M]
2. Billed cost is the amount actually paid, after adjustments such as those for invalid activity. [M]
3. Manual lead disputes are no longer supported for pay-per-lead campaigns, so the credit happens through the automatic filtering and review, not through a request from the advertiser. [M] [I]

Call recordings and sensitive conversation history stay in the Lead Manager (the screen where leads are listed) for up to 30 days. [M]

Worked example, with invented numbers [I]. A plumber's campaign receives 10 calls in a week. Two calls are the same customer calling twice, and one is below the minimum duration. If the filter credits the duplicate and the short call is not billable, 8 leads are charged. Each charge follows the lead price for the category and location, which the help pages found do not publish.

Sources: F771, F772, F783, F801, F802, F803, F804, F805, F806, F807, F808, F809, F722

#### Budget
Pay for Conversions campaigns and Performance Max campaigns with pay-per-lead goals have no daily spending limit, only a monthly limit. [M] This differs from an ordinary average daily budget, where the daily charge is capped at 2 times the average daily budget for most campaigns. [M] Example [I]: a normal campaign with a $50 average daily budget can be charged up to $100 on one day. A pay-per-lead campaign has no such daily figure. The monthly limit is the ceiling instead.

Sources: F721, F723

#### Targeting and settings
- **Prefill.** A new campaign prefills its targeting from the Business Profile. [M] Location targeting comes from the service areas in the profile. [M] The settings can be edited at any time in campaign settings. [M]
- **Independence after setup.** Once set up, targeting is independent of the Business Profile. Changes in Google Ads do not change the profile, and the reverse. [M] Business name and address still come from the profile and must be edited there. [M]
- **Categories.** A campaign must have between 1 and 10 business categories. [M] With several eligible categories you may choose a custom subset of 1 to 10. [M] Each active category needs at least one service type enabled. [M]
- **Callouts.** Up to 6 callouts per category. [M]
- **Ad schedule.** The ad schedule controls the days and hours when ads can run. [M] It defaults to running all the time, and can optionally be synced to business hours so ads show only when the business is open. [M]
- **Creative.** No manually supplied headlines, descriptions, videos or sitelinks are required. [M]
- **Direct Business Search.** When this option is active, the advertiser's ad is the only local ad eligible on brand searches (searches for the business by name), and the advertiser pays only for leads from new customers. [M] Leads from callers or messagers who say they are returning customers are not charged. [M]

Sources: F773, F774, F776, F781, F784, F789, F790, F792, F794, F795, F796, F797, F798, F799, F800

#### Best practices and common mistakes
- Run pay-per-lead campaigns alongside Search, Performance Max and Demand Gen campaigns. [M]
- Keep the business name and address correct in the Business Profile, because they are not editable in the campaign. [M]
- Do not expect keyword controls or manual dispute requests. Neither exists in this format. [M]
- Support for migrating Local Services Ads advertisers is available by phone, +1-844-205-0011, Monday to Friday, 9:00 AM to 8:00 PM EST. [M]

Sources: F776, F775, F780, F787, F788, F804

### 2.6 Standard Shopping campaigns

#### What it is
A [**Standard Shopping**](14-glossary.md#standard-shopping) campaign shows product ads built from a product feed (a file of product data uploaded to Google Merchant Center, covered in module 07), instead of from text written by the advertiser. A Merchant Center account and a product feed upload are required before creating a Shopping campaign. [M] The advertiser chooses which products to bid on and how much, and the system matches products to searches. Performance Max with a feed (section 2.3) also shows these products, but with automation across more of Google's surfaces. The differences are in the table below.

Why Shopping works this way: in a Shopping auction, the impression opportunity goes to the advertiser's highest-ranked Shopping ad. [M] An advertiser therefore competes with their own products as well as with other advertisers, and structure decides which of the advertiser's own products and bids are used. [I]

| Topic | Standard Shopping | Performance Max with a feed |
|---|---|---|
| Control | Product groups, bids and campaign priority are set directly [M] | Asset groups and the automated system (sections 2.3 and 2.4) |
| Number of products | No minimum or maximum number of SKUs [M] | See section 2.3 |
| Keyword rules | Keyword preference rules do not apply to Shopping campaigns [M] | A page states that the preference rules do not apply to any Shopping campaign or other parts of Google inventory [M] ([source](https://support.google.com/google-ads/answer/2756257?hl=en)) |
| Reporting | Product information at account level is available only for Standard Shopping and Performance Max campaigns [M] | Same |

Sources: F835, F952, F889, F916, F958

#### Creating a campaign and its structure
A Shopping campaign must be set up before any ad group can be created. [M] A **product group** (also called a [**listing group**](14-glossary.md#listing-group): a set of products from the feed that share a bid) lives inside an ad group. [M] [I] A new subdivision of a product group starts with one item that covers everything else. [M] Type, Status and, where allowed, Max. CPC and URL Options can be edited for a subdivision, and Max. CPC and URL Options apply to Shopping campaigns only. [M]

Rule for bids: if a product is in several ad groups of one Shopping campaign, only the highest bid set across the campaign is used. [M] Example [I]: product X sits in ad group A at a $0.40 maximum CPC and in ad group B at $0.65. The system uses $0.65 for product X, so the $0.40 setting has no effect. Splitting one product across ad groups therefore does not give separate bids to test.

Settings that matter at creation:
- **Country.** Ads show only to people in the country selected as where products are sold and shipped. [M]
- **Budget type.** A campaign's budget type cannot be changed after it is created. [M]
- **Priority.** Shopping campaigns default to Low priority and can be changed to Medium or High. [M] A higher-priority campaign can be limited to a product subset with an inventory filter in campaign settings. [M] The help pages found do not describe in detail how priority orders campaigns that contain the same product.
- **Overlap.** Reduce campaign and product feed overlap between campaigns where possible. [M]
- **Promotions.** Add promotions to all product feeds targeted by promotional campaigns. [M]
- **Negative keywords.** You generally do not need negative keywords in the Shopping campaign for terms you already target in Search. [M]
- **Brand exclusions.** Checking "Allow Shopping ads" keeps Shopping ads showing on searches for brands excluded in a Search campaign. [M] The same option exists in bulk editing for selected campaigns. [M]

Sources: F831, F832, F833, F873, F874, F880, F881, F926, F961, F962, F963, F964, F980

#### Budgets, bidding and delivery
- Average daily budgets cap the daily charge at 2 times the average daily budget for most campaigns. [M] If served costs exceed a daily or monthly limit, Google covers the difference, so billed cost stays within the limit. [M]
- A campaign created mid-month paces to the remaining calendar days in the month, whatever its ad schedule. [M]
- **Campaign total budgets** (one budget for a whole date range with set start and end dates) are available for Standard Shopping, Search, Performance Max, Demand Gen and YouTube campaigns. [M] They have no daily spending limit and never charge more than the total. [M] They cannot use accelerated delivery and instead spread spend over the campaign. [M] The recommended minimum is 3 days and the maximum is 90 days for Search, Standard Shopping and Performance Max. [M] If the budget is changed mid-campaign, overdelivery is calculated on spend within the original budget first, and then on the new budget. [M] Example [I]: a $3,000 total budget over 30 days averages $100 a day, but the spread need not be even.
- For Standard Shopping, Google recommends consolidating sales campaigns by including all inventory with sale pricing. [M]
- Campaigns that are limited by budget and use a target-based bid strategy now aim more consistently at the bid target, even when the budget changes. [M]
- To change a bid strategy, open Bidding in the campaign's Settings and select Change bid strategy. [M] "Save as experiment" compares new settings with the original campaign before applying them. [M]
- Bid simulator estimates do not account for bid changes other advertisers might make. [M] Over-limit bids produce no error message, so stay within the limit. [M]

Sources: F723, F829, F830, F885, F886, F887, F888, F890, F923, F974, F975, F999, F822, F724

#### Bulk changes
Bulk editing needs an existing campaign. [M]
1. Open Bulk actions from the section menu and upload the file. [M]
2. Save the spreadsheet as .xlsx, .tsv or .csv. [M]
3. Check upload errors by downloading them or by viewing the Details screen from the bulk actions table. [M]

Cautions:
- A submitted bulk upload cannot be cancelled or reversed automatically. [M] Keep a copy of the original.
- Tracking templates and custom parameters can be bulk-edited only on product groups that are not subdivided, and not on those marked Excluded. [M]
- Product group reports segmented by device, click type or day of week cannot be used for bulk editing. [M]
- Campaign ID is editable in the bulk report only if the campaign name is also changed. [M]
- You can keep up to 5 incomplete bulk editing sessions, and unsaved sessions are stored for 14 days. [M]
- Bulk domain update changes URLs with a find-and-replace rule, for example from example.com/en to example.com/fr. [M]

Sources: F901, F902, F932, F965, F966, F967, F968, F969, F970, F971, F972

#### Tracking
Tracking templates can be set at account, campaign, ad group and product group level. [M] For Shopping campaigns, tracking templates and custom parameters are added under Campaign URL options in additional settings. [M] Custom parameters can be defined only at campaign and ad group level. [M] For local inventory ads, only a small group of approved click measurement providers can measure ad interactions. [M] The provider limit applies to Product Shopping ads, local inventory ads and Model Automotive ads. [M] Merchants using unapproved providers for local inventory ads are automatically opted out of all local inventory campaigns, and must re-enable Local Shopping in campaign settings to restore them. [M] Previously created impacted ads are paused unless the account has been authorized to keep running them. [M] Clicks to Final URLs remain trackable by third-party trackers. [M]

Sources: F811, F826, F953, F954, F956, F957, F988, F989, F990

#### Local inventory in Shopping campaigns
Advertisers with physical stores who want to promote in-store or local pickup products should use local inventory ads or free local listings. [M] The help page said local inventory ads would soon run by default in Shopping campaigns, and advised advertisers who want separate online and local budgets to review settings and update inventory filters before August 2026. [M] No later page was found, so check current settings. Product groups can split inventory by channel, and selecting local stores targets only local offers. [M] Campaigns can be segmented by click type to separate local inventory ad and Shopping ad performance. [M] An "All products" campaign is suggested to surface all active products in the local feed. [M]

Sources: F976, F977, F978, F979, F981, F982

#### Moving from Standard Shopping to Performance Max
Google offers an experiment to measure the incremental uplift of moving from Standard Shopping to Performance Max for online sales. [M] Rules for the Shopping vs Performance Max experiment:
- The chosen Shopping campaign must not already be in another experiment. [M]
- Automatic creation of the Performance Max campaign may be unavailable if the Shopping campaign has more than 100 ad groups or an ad group with more than 1000 product groups. [M]
- When optimizing for conversion value, the Target ROAS (target return on ad spend) in the new campaign should match the one in the Shopping campaign. [M] If you create the campaign manually, the recommended budget derives from the Shopping budget and the chosen traffic split, and the recommended target ROAS equals the Shopping one. [M]

Example [I]: Shopping campaign at $200/day with a 50% traffic split gives a recommended Performance Max budget of about $100/day. The exact formula is not given.

If both campaign types target the same products, Ad Rank decides which serves, and Google advises avoiding overlapping Shopping campaigns alongside Performance Max. [M] (A practitioner's tactical use of both is in the hypotheses below.)

General experiment mechanics:
- Experiment sync copies changes only from the base campaign to the trial, one direction; changes made directly in the trial are ignored. [M]
- Sync is on by default for a new custom experiment. [M] If sync is off at creation, later base changes must be applied to the trial by hand. [M]
- A bulk upload of ads changes both trial and base even when sync is off. [M]
- After evaluating, apply the settings to the base campaign or run the trial as a new independent campaign. [M]

Sources: F836, F837, F838, F839, F840, F843, F866, F867, F869, F870, F871, F960, F1001, F1003

#### Reading the results
- From June 2026 product reporting expanded. Before that, cost and conversions were only shown for products in Performance Max ads on Search and Standard Shopping campaigns. [M]
- Product-level cost and conversions are only the share from ads that served products from the Merchant Center feed, so they can be lower than campaign totals. [M]
- To find top revenue products, sort the Products tab by Conversion Value. [M]
- Clicks high but conversions low: check that feed price and availability match the website and that the page is mobile-friendly. [M]
- Low impressions on high-margin products: check feed disapprovals first, then consider raising bid or budget if the feed is healthy. [M]
- Wait 1 to 2 conversion cycles after regular setting changes before judging performance. [M] Frequent changes can hurt performance because the system must relearn. [M]
- Conversion lag can make CPA look inflated and ROAS look deflated in reported numbers. [M] Some reports are computed once a day on Pacific Standard Time, so today's data shows the next day. [M] Small click share fluctuations do not necessarily need a change, since click share is an estimate. [M]

Sources: F915, F919, F920, F921, F922, F894, F950, F993, F998, F973

### 2.7 Demand Gen

#### What Demand Gen is and where it runs
[**Demand Gen**](14-glossary.md#demand-gen) is a campaign type built around pictures and video. The platform's help pages say it uses audience and customer signals (information about who a person is likely to be, such as the lists you upload and the interests you choose) to show personalized, visual ads [M]. It does not start from a typed search; the system looks for people who resemble the audience you describe, then shows them a creative [I].

The pages name these surfaces [M]:

| Surface | What the help pages say |
|---|---|
| YouTube, including Shorts | Demand Gen runs across YouTube including Shorts. A campaign cannot be bought for Shorts only. |
| Discover | The Google Discover feed. |
| Gmail | Ads in Gmail. |
| Google video partners | Named alongside YouTube, Discover and Gmail. |
| Google Display Network (GDN) | A channel covering ads on the Display Network, which has 2 million websites and apps and excludes Gmail and YouTube. |

You can set priorities between the Google channels and the GDN [M]. To serve classic display ads you must tick Google Display Network under the "Let me choose channels" drop-down [M].

An **uploaded display ad** is a finished image or HTML5 ad you build yourself instead of letting the system assemble one from assets. Demand Gen accepts them so that it can serve classic image and HTML5 ads on the GDN [M]. Accepted files are GIF, JPG and PNG images, and HTML5 and AMPHTML assets uploaded as .ZIP files; the option appears only when the GDN is the selected channel [M]. Their results appear under the asset type "Classic display image" in the asset details table [M]. HTML5 ads in Demand Gen serve only on the GDN, never on YouTube, Discover, Maps or Gmail [M]. For Display Network image ads in general, the file limit is 150KB for animated and non-animated images, in GIF, JPG or PNG [M].

Common mistake: uploading only an HTML5 ad and expecting YouTube or Gmail delivery. That ad can reach only the GDN, so the other surfaces need image or video assets [I].

Sources: F1013, F1076, F1077, F1084, F1127–F1131, F1171–F1174, F1176, F1179

#### Moving Video action and Display campaigns into Demand Gen
Demand Gen replaces older campaign types rather than adding a separate product line. As of December 2026 the help pages say:

- From June 2026, eligible advertisers can voluntarily move existing Display campaigns to Demand Gen with a migration tool [M].
- Only upgrade-eligible, running campaigns that are not already in an experiment can be selected for testing the move [M].
- Some formats differ by type: the co-branded partnership ad format is not available for Video action campaigns but is available for Demand Gen In-Feed and Shorts [M].
- Display campaigns already use the newer target-based bidding behavior described below [M].

No page found describes how a Video action campaign is converted into Demand Gen, or what an advertiser must do. Practitioner account data on the effect of the migration is in the evidence block below.

Sources: F1063, F1071, F1072, F1135

#### Setting up a campaign
1. **Choose a campaign goal.** During creation you receive guidance on targeting, bidding, budget and other settings [M]. To skip that goal guidance, pick the no-goal option as the campaign objective [M].
2. **Resolve blocking issues.** A campaign cannot be published until any issue that prevents publishing is fixed [M].
3. **Set budget and bid.** Performance estimates appear in the right-hand panel once budget and bid settings are in; a percentage slider under the Budget options drop-down previews how metrics change at other budgets [M].
4. **Pick audiences, locations, devices, creatives.** Covered in the sections below.

**Budget size.** Demand Gen generally needs a higher budget than other types: at least 10 times the target CPA as a daily budget for target bid strategies, or a $100 per day minimum for Maximum bid strategies [M]. Worked example: with a target cost per acquisition (CPA, the average cost you accept for one conversion) of $40, the daily budget should be at least 10 × $40 = $400, which is about $12,000 over 30 days [I]. With a Maximize strategy (no target), the floor is $100 per day, about $3,000 over 30 days [I]. The reasoning is that the system needs enough daily spend to collect conversions to learn from [I].

**Total budgets.** For Demand Gen and YouTube campaigns with a total budget (one amount for the whole run instead of a daily amount), the recommended minimum is 7 days and the maximum is one year [M]. Script-based bulk support for total budgets is currently available only through Google Ads Editor, for Demand Gen [M]. The page on time-bound budgets also gives up to 1 year for Demand Gen and YouTube [M].

**Share of budget.** Google says advertisers that put 20% to 50% of their budget into Demand Gen often get higher conversions and impressions while keeping return on ad spend (ROAS, conversion value divided by cost) [M]. Worked example: on a $20,000 monthly account budget that range is $4,000 to $10,000 [I]. This is an average claim, not a guarantee for a given account.

Sources: F1009, F1016, F1017, F1020, F1021, F1061, F1062, F1073, F1138, F1180

#### Bidding and conversion signals
- **Bid strategy.** The help pages cover Target CPA and Target ROAS (target return on ad spend) in most campaign types, and Target CPC (target cost per click) for Demand Gen [M]. Explanations in the bid strategy report exist for Max conversion value, with or without Target ROAS, in Demand Gen, Video, Search, Performance Max and Display, covering Cost and Conversion value [M].
- **Which conversions count.** Demand Gen can use click-through and engaged-view conversions, and with view-through optimization turned on it can also use view-through conversion signals [M]. An engaged-view conversion counts a viewer who watched enough of a video ad without clicking (defined in 2.8). The default engaged-view lookback window for Demand Gen is 1 day [M]; see "What is not known" for a conflicting default on another page.
- **Judging results.** For Target CPA, judge mainly on CPA, because the system does not optimize secondary metrics such as cost per click or impression volume [M]. A sudden change in how often a conversion tag fires can reduce serving and spending for campaigns using Smart Bidding (automated bidding that sets bids per auction) [M].
- **Forecast conditions.** A help page about forecasts and default efficiency targets lists conditions for Demand Gen campaigns: no bidding-strategy change in the past 7 days; for Target CPA, Maximize conversions or Maximize clicks, at least 14 impressions in the past 7 days; for Target ROAS or Maximize conversion value, at least 5 conversions in the past 7 days; not in an experiment; not a flighted campaign; no mixed bidding strategy [M]. The same page lets you move a slider to change the default efficiency targets [M]. Forecasts are covered in 2.13.

#### The August 2026 bidding behavior update
A help page dated 17 August 2026 describes an update to target-based bidding for listed campaign types managed in Google Ads or Search Ads 360, and Demand Gen managed in Display & Video 360 [M]. It covers Target CPA and Target ROAS in most campaign types, and Target CPC for Demand Gen [M]. App campaigns, Video reach and Video view campaigns keep the previous behavior [M]. The update targets budget-limited campaigns with targets, so Smart Bidding Exploration is generally not affected [M]. Daily and monthly budget limits are still respected [M].

What the pages tell you to do:
1. Compare actual CPA or ROAS over the previous month, leaving out the conversion delay period (the days between a click and the conversion being reported), and set the target to that figure if you want stable results [M].
2. After a budget increase, wait 1 to 2 conversion cycles before judging whether the target is met; advertisers with long delays should do the same [M].
3. Expect performance within about 15% of the effective target when assessed over 1 to 2 conversion cycles [M]. Example: a $50 target CPA allows roughly $42.50 to $57.50 [I].
4. If the budget is strictly fixed and ROI may fluctuate, switch to Maximize conversions or Maximize conversion value, which spend the full budget with no target, so CPA or ROAS will move as budget changes [M].
5. Do not add data exclusions or new bid limits only because of this update [M].

Google does not calculate a recommended target for campaigns with fewer than 7 conversions [M]. The update affects all conversion types, online and offline [M].

Sources: F1008, F1022, F1059, F1134, F1135, F1150, F1151, F1207, F1209–F1215, F1281, F1282, F1315–F1322, F1329, F1385–F1387

#### Pre-fill from a Performance Max campaign
**Pre-fill** copies settings from an existing Performance Max campaign into a new Demand Gen campaign so you do not enter them again. You reach it through the "Add a Demand Gen campaign" recommendation on the Recommendations page [M]. Selecting pre-fill overwrites changes made earlier; changes made afterward are kept [M].

| Item | What happens |
|---|---|
| Audience settings | Carry over from Performance Max [M] |
| Bid strategy | Generally defaults to the reference campaign's strategy [M] |
| Demographic exclusions, locations, languages, audience signals | Move from campaign level to ad group level [M] |
| Brand exclusions | Not eligible on Demand Gen, so the campaign may serve on YouTube searches for brands you excluded [M] |
| Negative keywords | Not eligible, so ads may serve in contexts excluded in Performance Max [M] |
| Product feed filters | Not copied; re-apply by hand [M] |
| Store sales, sitelinks, promotions, prices, calls, structured snippets, lead forms, callouts | Not pre-filled (other features do not block pre-fill) [M] |
| Creatives | If the source has no image or video assets, upload them before the campaign can run [M] |
| Budget | A new budget or unspent Performance Max budget is recommended; this does not change the Performance Max campaign's spend [M] |

Pre-fill does not guarantee better performance than manual setup [M]. AI-assisted pre-fill is available for Search Ads 360 but not Display & Video 360 at this time [M]. Mistake to avoid: assuming brand and negative-keyword protections carry over, since they do not [I].

Sources: F1136, F1137, F1139–F1149

#### Audiences, data segments and Lookalike segments
**Audience segments** are the groups of people you target. You choose them from the "Your data", "Interests & detailed demographics" and "Search themes" modules [M]. Exclusions can be added only for data segments (and custom segments), not for every audience segment [M]. **Data segments** can reach people across their devices on over 2 million websites and apps [M]. Customer Match, one kind of data segment, uses contact information customers gave you, uploaded as segments [M]. "Made for you" audiences are available only for Performance Max and Demand Gen [M]. The Reimagined Audience Workflow supports Demand Gen, YouTube, App campaign installs, Display, Search, App and Performance Max [M]. Asset audience insights are available for Search, Performance Max, Demand Gen, Video and App campaigns; persona audience insights also cover Shopping, Video action, Display and App [M]. Lead form segments: lead forms can be added only to Search and Performance Max campaigns; the data segments page still lists Video and Display and appears outdated [M].

A **seed list** is the existing audience (for example a customer list or website visitors) from which Google builds a lookalike. A **Lookalike segment** is a new audience of people who resemble that seed list [M]. Seed lists come from first-party data such as a Customer Match list or people who interacted with your website, app or YouTube channel; up to 10 existing audience lists can be combined [M]. Creator video data segments can also seed lookalikes in Demand Gen [M]. Google recommends high-intent seeds, such as people who engaged with your brand externally or recent converters [M], and a companion custom segment built from the 10-15 top converting search terms [M].

**Reach options.** Narrow aims to fill the segment with 2.5% of users in the ad's target location, balanced (the default) 5%, and broad 10%, with less similarity to the seed [M]. Worked example: if the target location has 8 million users, the aims are 200,000, 400,000 and 800,000 users [I]. These are aims, not guarantees.

**Suggestion mode versus constraint.** After a change, the reach slider no longer acts as a targeting constraint, and the old 100-user minimum seed size no longer applies [M]. Lookalike segments default to suggestion mode: the segment is a signal that helps performance, not a fence, and a signal tag appears next to the segment row [M]. Advertisers who want the earlier behavior, a Targeting Constraint, opt out through a form [M]. The change applies only to Lookalike segments attached to Demand Gen, not to other campaign types or Display & Video 360 [M]. With Lookalike segments, Audience expansion does not effectively widen reach whether on or off [M].

**Rules and status.**
- Create the segment in the audience section of the ad group settings during Demand Gen creation; it can be viewed but not edited or deleted in Audience Manager [M].
- Create the campaign and segment 2-3 days before you want ads to serve [M]. If a seed requirement fails, the segment becomes unavailable, and the failure can take up to 3 days to show and stop targeting [M].
- Status values in the Your data segments tab: Populating, Complete, Seed list too small, Inactive [M]. Insights break the segment down by affinity and in-market categories, age, gender, geography, devices and more, and are viewed in Audience Manager [M].
- Performance appears in the Lookalike segment row, reported like other audience segments [M].

Sources: F1031–F1043, F1066, F1102–F1115, F1153–F1163, F1018, F1019, F1181–F1184, F1326

#### Creative assets and AI enhancements
**Images.** The image editor crops one image into three sizes matching the recommended landscape, portrait and square ratios for Performance Max and Demand Gen [M]. Generated edits use the "Describe your edits" field in Asset studio, and you must press Apply to confirm [M]. The Google AI image editor works for Performance Max, Demand Gen, App, Search and Display [M]. Logos with transparent backgrounds may display on a white background in most ads [M].

**Image enhancements.** They are on by default in Demand Gen and App campaigns and can be turned off [M]. In new Demand Gen campaigns they are campaign-level checkboxes on the Creative optimizations card of the Review page; in existing ones, "Adaptive layouts" and "Animated images" are checked by default [M]. The control is called Adaptive Layouts in Demand Gen and Asset Enhancements in Display and Performance Max [M]. The animated-image enhancement (Beta) currently applies only to Display network images [M].

**Video.** Allowed ratios are 16:9 horizontal, 9:16 vertical, 1:1 square; recommended is one video per orientation, minimum 1, maximum 15 [M]. Video enhancements serve only when the source video is public or unlisted [M]. Uploaded video assets must be at least 10 seconds [M]. Demand Gen video crop supports 16:9, 1:1 and 9:16, and trim allows any length from 5 to 300 seconds; a video must be at least 5 seconds to be cropped or trimmed [M].

**Enhancements.** Versions run automatically only if they pass a quality review [M]. In Demand Gen review, Shorter videos, Resized videos, Landing page previews and Generated text are each set campaign-wide; after publishing you can manage them per ad [M]. Model 2 for orientation uses generative AI to extend the video into new aspect ratios [M]. Auto-generated video ads can be switched on or off per ad, use brand color and font as inputs, arrive in horizontal, square and vertical forms, and show "Advertiser" in the Source column of Assets reporting [M]. Images can become 10-second clips with image-to-video AI [M]. Auto-generated ads are disabled once you upload your own videos, and enhancements do not apply to auto-generated videos [M]. Font and color brand controls apply to autogenerated YouTube videos and responsive display formats on the GDN [M].

**Creator videos.** Creator videos can be added to Demand Gen, Video action, Video view, Video reach, App and Performance Max [M]. You must secure sufficient rights [M]. A test uses one regular video plus one creator video [M]. Suggested videos can be reviewed for organic metrics, then boosted or requested for Brand Partner Access [M]. Creator videos are accepted automatically once the creator starts the link [M].

Sources: F1044–F1052, F1055–F1058, F1060, F1065, F1067–F1070, F1078–F1083, F1085–F1097, F1152, F1371

#### Devices, location, connected TV and shopping surfaces
- **Devices.** Advanced device options are available for Demand Gen, Display and Video; TV screens targeting is only for Display and Video [M].
- **Location.** For Demand Gen the default and recommended setting targets people in or frequently visiting the location plus people interested in it [M].
- **Connected TV (CTV) QR codes.** Google generates QR codes automatically for Demand Gen and Performance Max campaigns that target CTV, bought in Google Ads or Display & Video 360 [M]. Do not embed your own QR code in a video [M]. A generic QR code without logo needs an unlisted source video [M]. For product feeds with QR codes, link Merchant Center, attach the feed to the campaign and do not opt out of CTV [M]. Non-skippable ads are not supported in Demand Gen or Performance Max [M].
- **Local inventory.** With a local inventory feed in Merchant Center, local inventory ads serve by default in Shopping, Performance Max and Demand Gen [M].
- **YouTube engagement goal.** Link the Ads account to the promoted YouTube channel first [M]. It serves only on YouTube inventory in Demand Gen [M], can be measured only or used as a biddable goal [M], and uses the channel or playlist URL as landing URL [M].

Sources: F1024–F1027, F1116–F1124, F1164–F1168, F1202, F1203

#### Reporting and measurement
- Asset reports: cross-campaign asset reports show account-level asset performance across Search, Display, App, Demand Gen and Performance Max, but apply only to select Display campaigns [M].
- At campaign level, product stats exist for Video, App and Demand Gen [M]. Ad format segmentation returns rows only for Video, Demand Gen and Search [M].
- Gmail: the common path is two clicks, teaser then expanded ad; reporting counts the teaser click [M]. One-click ads count if the user later converts [M].
- AI-powered bidding and measurement for Demand Gen are not part of Media Rating Council (MRC) accreditation for clicks or video [M]; Demand Gen Display campaigns were added to the audit scope as of Q2 2025 [M].
- An account-level IP exclusion applies to Demand Gen and all other campaigns [M].

Sources: F1028, F1029, F1074, F1126, F1133, F1185, F1186, F1189, F1291–F1293

### 2.8 Video campaigns for conversions
This section covers video campaigns that are built and judged on conversions (sales, leads, sign-ups). Awareness-focused video is in module 20. For new campaigns, the objective once called "Awareness and consideration" is now named "YouTube reach, views, and engagements" with the same features [M].

#### How video earns conversions: engaged views
A video ad is often watched without a click, so click-only counting would miss its effect. An **engaged-view conversion** is a conversion credited to a video ad because the person watched a meaningful part of it, even without clicking [I]. The help pages define the qualifying engagement for several formats [M]:

| Format | What counts |
|---|---|
| Skippable video on the Google Display Network | Watching at least 5 seconds after the ad becomes skippable |
| Non-skippable rewarded ad on the GDN | Watching it |
| Shorts ads | Clicking the call-to-action button; liking, commenting or sharing the ad |

**Conversion window.** This is the longest time allowed between viewing the ad and completing the conversion, and each conversion action can have its own [M]. Set it in the conversion action's settings, in the "Engaged-view conversion window" drop-down [M]. Google Analytics windows are changed under Goals > Conversions > Summary [M]. Defaults: 3 days for web conversions, offline conversion import, and store visits or store sales; 1 day for Video action, Demand Gen, Performance Max and in-app actions through App Connect [M].

**Offline upload limit.** Offline conversion events must be uploaded within 14 days of the conversion for engaged views to match. Past 14 days no engaged-view conversion is recorded, even if the window is longer or the conversion fell inside it [M]. Worked example: a 30-day window, a view on 1 March, a sale on 5 March uploaded on 25 March (20 days later): the engaged view is not recorded [I].

**In reports.** Engaged-view conversions appear in both Conversions and All conversions; to split them from click-through conversions use the Ad event type segment, where engaged views appear under Interactions [M]. Conversions are not split across parts of an ad; each asset involved is credited with the full conversion [M]. So asset-level conversions add up to more than the campaign total [I]. Conversion data is not yet available for some asset types [M].

Sources: F1007, F1231–F1243, F1244, F1269, F1284, F1285, F1008, F1235, F1236

#### Setting up conversion tracking
1. Conversion tracking is mandatory for some campaign types [M]. If you see a conversion-not-set-up notice, it is usually one of three statuses: Not recording - Unverified, Not recording - No recent conversions, or Needs attention - Tag inactive [M].
2. To use Google Analytics events as conversions, mark them as key events in Analytics, then import them into Google Ads as conversion actions; you need administrative permission in both [M]. Imported conversions can be kept out of other campaigns' Smart Bidding by unchecking "Include in Conversions" [M], the setting that decides whether a conversion appears in the Conversions column [M].
3. When several conversion goals are set, Google AI optimizes for the goals with the highest ROAS [M].
4. Conversion data is reported by query date, so the latest days look incomplete [M]. Most metrics refresh hourly; conversion tracking data typically appears within 3 hours for last-click conversions; metrics can change days later [M].
5. A page that loads slowly loses conversions: Google reports a retail case where a 1-second mobile delay affected mobile conversions by up to 20 percent [M].
6. To measure incremental conversions, visits and actions, run a Conversion Lift study or a Geo-experiment [M].
7. In the Performance by stage card, Conversions and Conversion Lift include only biddable conversions; video impressions in paths appear for web conversions, but imported Analytics conversions are not included [M]. The Include in Conversions, Count and cross-device settings change those numbers [M].

For app promotion, Google states that Web to App Connect for YouTube gives on average a 2x increase in overall conversion rates [M]. The conversion setup page groups app events with matching web events and shows nudges to optimize toward in-app events [M]. The App Connect card appears only if the account has a website and a mobile app and has deep link clicks or in-app conversions in the past 28 days [M].

Sources: F1246, F1261, F1286, F1306, F1307, F1305, F1314, F1330, F1343–F1345, F1346–F1348, F1349, F1358, F1360–F1362, F1417

#### Optimizing for YouTube engagement and follow-on views
A **YouTube engagement conversion** counts actions such as subscriptions or follow-on views (further views of your channel's videos) as the result a campaign aims for [I].
- Link your YouTube channel to the Ads account first; new engagement conversion actions then appear in the account [M].
- To optimize for follow-on views, go to Conversions Summary > Engagements > Edit goal > YouTube follow-on views and set it to Primary action. If it stays Secondary, the campaign only reports those views [M]. A Primary YouTube Engagement conversion appears in the Conversions column [M].
- Goals optimizing for subscriptions or follow-on views do not serve on Google video partners or to signed-out viewers [M].
- Use Maximize Conversions for the first 14 days; after 14 days with enough volume (about 50 conversions) you can switch to Target CPA [M]. Worked example: with 5 conversions a day, 50 conversions takes about 10 days, so the 14-day wait is the binding limit; at 2 a day it takes 25 days [I].
- Subscription data exists only from 14 September 2022 or from the channel link date if later [M].

Sources: F1254–F1259, F1299–F1302

#### Video files, formats and Shorts
| Item | Requirement |
|---|---|
| Aspect ratios | 16:9 horizontal, 9:16 vertical, 1:1 square [M] |
| Minimum resolution | 1280 x 720 px horizontal, 720 x 1280 px vertical, 480 x 480 px square [M] |
| Format | MPG (MPEG-2 or MPEG-4); audio-only files (MP3, WAV, PCM) not accepted [M] |
| File size | Up to 256 GB [M] |
| Thumbnails | 1280 x 720 px recommended (minimum 1280 x 640), 16:9, JPG, GIF or PNG [M] |
| Shorts eligibility | Vertical video of 10-60 seconds [M] |

Google AI may flip horizontal uploads into square or vertical versions so they can serve on Shorts and in-stream [M]. Enhancements can also pick key moments with Gemini to make shorter versions, keeping the original message [M]. They apply to Video and Demand Gen; in Video campaigns the "Get vertical versions" box is on by default [M]. Enhancements serve only if the video is public or unlisted [M]. With a House channel you cannot access YouTube Analytics for the video or build remarketing lists from it [M]. A video removed from its source platform is removed from Google Ads; you must approve the sources in your portfolio before sourced videos are used [M]. When you upload from Google Ads, a question asks whether AI was used, to follow YouTube's disclosure rules [M]. Reservation campaigns with Shorts ads are available only with YouTube Select Shorts [M].

Final URLs: YouTube treats iOS and Android as mobile, so mobile clicks go to the mobile URL if set; desktop and tablet go to the normal final URL either way [M]. The final mobile URL cannot be set through the API for video campaigns [M]. On YouTube Select non-skippable in-stream ads, a QR code appears after 5 seconds [M].

Sources: F1055, F1056, F1057, F1262–F1268, F1270, F1271, F1275–F1280, F1294, F1295, F1296, F1311, F1313, F1323, F1030, F1132, F1260, F1368, F1369, F1046, F1047

#### Lookalike segments, experiments and billing
A Lookalike segment on Video campaigns must be created during campaign creation [M]; it is built from first-party seeds [M]. Google recommends turning Audience expansion off with Lookalike segments on Video brand campaigns [M]. The Demand Gen rules for lookalikes are in 2.7.

**Video experiments** compare video ads on YouTube, only in Video campaigns [M]. They have 2 to 4 arms, each with a different video [M]; success is measured by Brand lift or Conversions [M]. Videos are suppressed for the control arm and served to the treatment arm [M]. If results cannot yet be determined, Google recommends running at least 4 to 6 weeks [M].

**Billing and viewability.** With TrueView views the advertiser pays when a viewer watches 30 seconds (or the whole video if shorter) or interacts, whichever comes first [M]. A video impression is viewable when at least 50% of the creative is in view for 2 continuous seconds [M]. As of Q2 2026, Shorts on Video campaigns are accredited for impressions, invalid impressions and general invalid traffic impressions [M]. Clicks on Video and App campaigns are not part of MRC click accreditation [M].

Sources: F1014, F1015, F1075, F1114, F1188, F1195, F1196, F1250, F1251, F1325, F1326, F1331

### 2.9 Smart, Local and Maps campaigns

#### Smart campaigns
A [**Smart campaign**](14-glossary.md#smart-campaign) is a simplified campaign type where you give a few inputs and Google AI runs most of the rest. Facts from the help pages [M]:

- It can be created only in Smart Mode (the simplified interface).
- Google AI generates the keywords from the keyword themes you pick.
- It manages bidding for you inside your campaign budget, to drive value such as clicks or calls.
- It supports at most one landing page per campaign, while Search campaigns support several.
- Billing happens when someone clicks, or watches 30 seconds of a video ad (or all of it if shorter), whichever comes first.
- In a Smart campaign the promoted pin on Maps shows the business type or a generic icon for that type.
- When you sign up for Google Ads you can choose Business Profile as the ad destination if you have one.

Compared with Search, the pages found state two limits: one landing page per campaign, and creation only in Smart Mode [M]. Keywords come from themes you choose, with Google AI generating the keywords [M]. Whether a Smart campaign offers other controls (negative keywords, assets) is not in the pages found.

**Analytics link and conversions.** Linking one Smart campaign to Google Analytics links all other Smart campaigns [M]. Importing and enabling Smart campaign conversions can change bidding for other campaign types that use Smart Bidding [M]. A destination goal added in Analytics also appears in the Smart campaign dashboard [M]. Mistake to avoid: treating the import as local to the Smart campaign, since it can alter other campaigns [I].

Sources: F1378, F1408, F1418–F1425

#### Local campaigns and business setup
Local campaigns can show Google Maps ads as Promoted pins, Map search ads or Map suggest ads [M]. For store-goal campaigns, business locations come from your Business Profile account or from linked location or affiliate location assets [M]. Local customer optimization directs budget to locally tailored ads on Maps, Waze and local Search formats [M]. Setup facts from the Business Profile-based flow [M]:

1. If you have several verified profiles, choose which one to advertise at creation.
2. The business phone number is prefilled from the profile and editable in campaign settings.
3. If the profile has no service areas, location targeting may be prefilled from the business address.
4. With one eligible business category, it is selected automatically and cannot be turned off in setup.
5. The ad schedule is not limited by the profile's opening hours.
6. Direct Business Search is switched on or off in campaign settings under Profile and Budget.
7. Bookings are on by default only if the business is in an eligible vertical and has an active booking integration on its profile.

Businesses that serve customers at their location without a storefront should set up the profile as a service area business [M]. Customers hear a pre-recorded notice right before a recorded call connects [M]. The Phase 1 table lists eligible verticals such as Auto, Beauty, Home Services, Lawyer, Pet Care and Wellness, with sub-verticals [M].

Sources: F1177, F1178, F1388, F1389, F1391–F1397, F1411, F1415

#### Google Maps placements
To show ads on Maps you need a business location, an eligible campaign and compliance with Google Ads policies [M]. Active, approved location assets at account or campaign level are the primary requirement; link a verified Google Business Profile or select chain locations to enable them [M]. Ads may not show if the profile is unlinked or unverified, or the Location Extension is inactive or unapproved [M].

| Point | What the pages say [M] |
|---|---|
| Number of ways | Currently 4 ways to advertise on Maps |
| Named formats | Promoted pins, Map search ads, Map suggest ads; branded logo pins for Performance Max with store goals (typically billed per thousand impressions or on a viewable basis) |
| Campaign types | Map search ads in Search, Performance Max for store goals, Smart and Shopping; Maps also serves Demand Gen, Performance Max, Smart Search and Search with location assets |
| Map suggest | Only in the Google Maps mobile app |
| Local inventory ads | Can show on Maps |
| Exclusivity | Ads cannot currently be served only on Maps |
| Clicks | A click on a sponsored suggestion counts as an in-unit click |

Sources: F1374–F1377, F1379–F1383, F1409, F1411–F1414, F1416

#### Smart Bidding Exploration
This feature is listed with this material in the pages. **Smart Bidding Exploration** lowers your Target ROAS by up to a tolerance you choose, so the system can accept auctions it would otherwise skip [M][I]. Tolerance can be 5% to 30% [M]. Worked example: a 200% target with 10% tolerance gives an effective target of 180% [M]; at 30% tolerance it is 140%, at 5% it is 190% [I].

Requirements: Target ROAS bidding; the campaign should not be limited by budget, and it may be paused temporarily when it hits its limit [M]. It does not expand broad match keywords or reach outer targeting limits [M]. Portfolio bid strategies work with it only for Search campaigns [M].

Related: the one-campaign broad match experiment needs a Smart Bidding strategy and is unavailable for campaigns in a portfolio bid strategy, with shared budgets, targeting the Display Network, using legacy features or with active trials [M]. Set Smart Bidding targets that are realistic given history so reach is not limited [M].

Sources: F1398–F1405, F1410

### 2.10 AI-powered Search surfaces and AI Max variants

This section covers four things: where ads can appear in AI-powered Search, how to test [**AI Max**](14-glossary.md#ai-max) with an experiment, how AI Max appears in Shopping and travel campaigns, and the reporting and labelling rules that come with these features. AI Max for Search itself is explained in module 05.

#### Where ads can appear in AI-powered Search
The platform's help pages say very little about the AI-powered Search surfaces themselves. Two statements are available. First, chosen campaigns may serve on several surfaces automatically, so you do not pick each surface one by one. [M] Second, searches made through Google Lens (search by camera), AI Mode, AI Overviews or auto-complete (the suggestions that appear as you type) may not automatically give priority to your keywords, because these searches are not technically identical to the keyword you bought. [M]

What this means in practice: with ordinary keyword matching, a search is compared with your keyword. These AI-powered searches are formed differently, so the keyword comparison is less direct. The pages do not say how ads are chosen for them beyond that. [I]

The **Networks** setting is separate. For Search, Video and Shopping campaigns it controls where the ad can appear. [M] The **observation** setting on audiences is also separate: it only lets you watch performance for an audience and does not change who sees the ads or where. [M]

Sources: F1455, F1486, F1490, F1431

#### Experiments: the tool for testing AI Max
An **experiment** runs two versions of a campaign at the same time, a **control** (your current setup) and a **treatment** (the same campaign with one change), so that you can compare results from the same period. Set experiments up from the **Experiments** item in the left menu of Google Ads. [M] The Experiments page lists four experiment types: campaign features and settings, assets, campaign types, and custom. [M]

A **custom experiment** is the general-purpose type: you build the trial copy yourself and choose what differs. Custom experiments are available for App, Search and Display campaigns. [M] Rules that apply to experiments in general:

| Rule | What the help pages say |
|---|---|
| Sync | Experiment sync works only for custom experiments in Search and Display campaigns. [M] Ad edits made in the control campaign appear in the treatment campaign immediately, whatever the sync setting is. [M] |
| Several campaigns at once | In a multi-campaign experiment, a change to one original campaign syncs only to its own trial copy. [M] |
| Comparable campaigns | If you do not choose comparable campaigns manually during the experiment, Google chooses them automatically. [M] |
| Duration | Run an experiment for a minimum time that depends on campaign volume and traffic; no fixed number of days is given. [M] |
| Dates | The end date can be extended at any time, up to 12 weeks from the current date. [M] The start date cannot be edited once the campaign is running (status In Progress). [M] After an experiment ends it cannot be resumed and its end date cannot be edited. [M] |
| Removal | Removing an experiment is supported only for custom experiments. [M] |
| Uplift experiments | Only active campaigns can be selected. [M] |

Common mistakes the pages warn about: changing campaign assets after the experiment has started; changing the bid type or its rules during the test, because this can start a new learning phase and distort results; and changing more than one variable at a time, because then the result cannot be attributed to one cause. [M]

Sources: F1436, F1488, F1435, F1432, F1433, F1845, F1775, F1452, F1816, F1817, F1818, F1489, F1442, F1784, F1879, F1881

#### Setting up an AI Max experiment
An AI Max experiment is a one-campaign test: it splits the current campaign 50/50 instead of copying it. [M] Half of the traffic goes to the control (AI Max off) and half to the treatment (AI Max on), so both halves share the same history, budget and keywords. [I]

Steps, assembled from the setup pages:
1. Open Experiments from the left menu and choose the AI Max experiment for an eligible Search campaign. [M]
2. By default, the treatment switches on **Search Term Matching** and **Asset Optimization** at campaign level. [M] You can deselect features in the granular controls; a deselected feature is disabled only in the treatment half, not in the control half. [M]
3. Let it run for at least the minimum duration. New AI Max experiments have a reduced ramp-up time; trial campaigns built through the custom experiment flow may need a longer ramp-up and run time. [M]
4. When it ends, apply the results from the Experiments table. [M] If no brand controls were in use before the experiment, brand controls added during it are removed at the end. [M]

Who cannot use this flow: the AI Max experiment setup cannot be used if the campaign has text customization enabled, targets the Display network, is in a Portfolio Bidding Strategy, uses Shared Budgets, uses bidding exploration, or already has an active experiment. [M] New AI Max experiments are not available for Search campaigns that target the Display network, but custom experiments are. [M] Apart from the Display network limit, the same setup limits apply to AI Max experiments created through the custom experiment flow. [M]

For Search campaigns for travel (see below), set up AI Max tests with custom experiments; AI Max experiments are not used there for now. [M]

Sources: F1434, F1436, F1457, F1791, F1461, F1459, F1793, F1792, F1460, F1458, F1456, F1480

#### What the AI Max features do to where traffic lands
Three AI Max behaviours matter when you choose settings:

- **Final URL expansion** lets ads send traffic to any page on your site that you have not excluded. [M] It requires **text customization** to be on, so the ad copy can match the landing page. [M] If you want traffic to go to one specific page, keep text customization on and turn Final URL expansion off. [M]
- **Text customization** can be turned off from Edit on the campaign by setting the text customization option to Off. [M]
- **Asset optimization** can be turned off at any time in campaign settings, or by removing the website URL. [M]

Google also advises keeping Final URL expansion on to maximize reach and conversions on relevant queries, and using URL exclusion rules to keep specific pages from receiving traffic. [M] AI Max may reuse existing ad copy when it is relevant to the query and URL. [M]

Sources: F1780, F1865, F1554, F1779, F1808, F1633, F1634, F1873

#### Brand controls and the brand upgrade
**Brand controls** limit which brand names trigger your ads. Brand lists are opened from the Shared library drop-down in the Google Ads menu, after clicking the Tools icon. [M] Brand exclusions let you name exact brands your ads must not appear alongside, at campaign level. [M] If you remove a brand that is still under review, you also cancel the request to add it to the Google Ads brand library. [M]

From May 27, 2025, brand inclusions began upgrading into AI Max for Search campaigns. [M] If you choose Do nothing, existing brand settings keep working outside AI Max, and you can still remove brands or add them to existing lists. [M]

Sources: F1725, F1466, F1445, F1446, F1726

#### AI Max for Shopping
AI Max for Shopping brings the AI Max approach to Shopping campaigns. Google states that retail advertisers who activate it typically see 5 percent more conversions or conversion value at a similar CPA (cost per acquisition) or ROAS (return on ad spend). [M] This is Google's own statement, not independent measurement.

Controls available with it: brand settings, brand exclusions, URL exclusions, text guidelines and improved retail-centric reporting. [M] Wait at least 2 weeks after enabling it before making changes such as adding text guidelines, so the system has data to work with. [M] Smart Bidding Exploration (a bidding option that lets the system test wider bids) is fully compatible with Search and Shopping campaigns that run AI Max. [M]

Worked example of the claim: if a campaign had 200 conversions per month at a CPA of $25, a 5 percent lift at similar CPA would mean about 210 conversions at about $25 each. [I]

Sources: F1465, F1467, F1466, F1468, F1473

#### Location targeting: Presence or interest
Location targeting decides whether people physically in an area, people interested in it, or both can see your ads. Google reports that Travel, Real Estate and Education advertisers who switched from Presence to Presence or Interest saw 5% more conversions on Search; this is Google's internal data. [M] In the Google Ads API, positive geo target type can no longer be SEARCH_INTEREST for Search, Display or Shopping campaigns, and its default is PRESENCE_OR_INTEREST. [M] These location changes affect Search, Display, Performance Max, Shopping and Hotel campaigns only. [M]

Sources: F1470, F1471, F1472, F1603

#### Reporting, insights and measurement around AI features
| Item | What it does |
|---|---|
| Performance explanations | Appear only for metrics the campaign is optimizing towards. [M] |
| Ad format segment | Only formats on which your campaigns actually served appear in reports. [M] The segment values are Audio, Bumper, In-feed, Masthead, Non-skippable in-stream, Skippable in-stream, Shorts, Other (for example Organic), Pause, Text, Booking link and Travel promotion. [M] |
| Search terms insights | Can be opened at account level or for one campaign. [M] Can be viewed for any custom time range after March 2023. [M] |
| Web to App Acquisition (from September 5, 2025) | Reports app installs and first in-app conversions driven by web campaigns such as Search and Shopping. [M] The Google Ads homepage has a combined overview card comparing web and app performance. [M] |
| Conversion Lift and Geo-experiments | Need minimum spend and conversion volume: for user-based Conversion Lift, at least $5,000 USD and 1,000 observed conversions a month, with a quality minimum of 150 treatment-group and 65 control-group conversions; geo-based studies show a feasibility label and a minimum detectable iROAS with no number [M]. See module 10 (2.6) and the [lift tests maths page](maths/lift-tests.md). |

Sources: F1437, F1464, F1591, F1846, F1770, F1463, F1585, F1475, F2230, F2231, F2232, F2233

#### AI labels, review summaries and generated creative
- **AI labels**: Using the AI label setting does not by itself guarantee legal compliance. [M] Google may add AI labels itself, for example where law requires it, and labels applied by Google cannot be overwritten. [M] A label you apply yourself does not violate the policies on text overlays and watermarks; keep it away from image corners and edges so it is less likely to be trimmed. [M]
- **Review summaries** shown on Search ads contain only positive content drawn from customer reviews, and advertisers cannot edit or customize the text. [M]
- **Image generation**: You can use your own prompts only if the account is active, has run ads for at least 30 days, has a history of policy compliance and is not in a sensitive vertical such as sexual or political ads. [M] Newer accounts may still see automatically suggested generated images when creating certain campaigns. [M] Review generated or suggested assets for accuracy, misleading content and policy or legal problems before publishing. [M] Generated images must be saved to your asset library within 14 days to be kept permanently. [M] Bulk editing with the AI image editor handles up to 100 images per session; with 5 active incomplete sessions you cannot start a new one. [M]
- **Image rules**: Keep image content in the center 80% so it is not cut off on any device. [M] Creating an image asset confirms you own the legal rights and may share the image with Google for advertising. [M]
- **Auto-generated video and localization**: Deleting or editing the original assets deletes the auto-generated video, and the system generates a new one from the newest assets. [M] Eligible campaigns can be localized into ten language variants (Dutch, French, French (Canada), German, Italian, Polish, Portuguese (Brazil), Portuguese (Portugal), Spanish (Spain) and Spanish (Latin America and Caribbean)); a campaign with any unsupported language cannot be localized. [M] AI translation gives you a code snippet to paste on your website that translates the landing page when a user clicks the ad. [M]

Sources: F1462, F1469, F1802, F1555, F1599, F1600, F1474, F1810, F1551, F1552, F1581, F1850, F1854, F1855, F1856, F1553, F1583, F1786, F1787, F1788, F1556, F1557, F1790, F1803, F1804, F1866

#### Travel variants: Search campaigns for travel and Travel Feeds in Search Ads
Travel advertisers have two AI Max-based variants. **Search campaigns for travel** are Search campaigns that must have AI Max enabled. [M] They follow the same account limits as regular Search campaigns. [M] AI Max automatically uses Search Term Matching, Text Customization and Final URL Expansion across travel formats. [M] Hotel campaigns will move to this campaign type, with advance notice before any change to the account. [M] Travel campaigns will be migrated to new Search campaigns for Travel starting Q3 2026, and you may move them manually before then. [M] Check account notifications and email for the exact dates. [M]

**Travel Feeds in Search Ads** show hotels, activities, vacation rentals and booking links inside Search ads, using your Hotel Center or Actions Center feed data (the product feeds where hotels and activities are listed). [M] Search, Performance Max and Performance Max for Travel Goals campaigns become eligible once a feed is linked to the Google Ads account. [M] Price and landing page come automatically from the feed. [M] Requirements and facts:
- The price accuracy of the feed account must be Poor or higher. [M]
- It is available in 21 listed countries and 12 listed languages. [M]
- Google states that advertisers using the full range of Travel Feeds in Search Ads formats see up to a 20% click-through rate increase. [M]
- Google recommends URL parameters to tell apart clicks from different travel ad formats. [M]

Ad formats by vertical (as of December 2026; formats vary by vertical, market and beta participation): [M]

| Vertical | Text ads | Travel Promotion Ads | Booking Links |
|---|---|---|---|
| Hotels | Yes | Yes | Yes |
| Things to do | Yes | Yes | No |
| Car rentals | Yes | Not available (pilot) | Not available (pilot) |
| Vacation rentals | Yes | Pilot only | Not available |
| Flights | None of the listed formats | None | None |

Each ad group needs at least one format enabled; text ads, Travel Promotion Ads and Booking Links are all selected by default. [M] Travel-specific features need a linked feed: Hotel Center for hotels and vacation rentals, Actions Center for things to do and events. [M]

Differences from regular Search: enhanced CPC and commission-based CPC% bidding are not available; [M] bid adjustments listed for these campaigns cannot be set at campaign level; [M] auction insights are not available; [M] item groups created in an experiment draft are not copied to the base campaign when promoted and must be added by hand. [M]

Impression counting for **Travel Promotion Ads (TPA)**: before the planned logging update, without a travel key TPA impressions count only the cards viewed, and with a travel key they count all carousel cards; after the update all cards count either way. [M] Historical data can be seen by adding a travel key segment next to the Impression column. [M]

Sources: F1478, F1479, F1476, F1619, F1440, F1441, F1438, F1655, F1561, F1560, F1562, F1559, F1449, F1450, F1448, F1451, F1477, F1613, F1614, F1615, F1616, F1617, F1618, F1612, F1621, F1492, F1494, F1620, F1482, F1483, F1484, F1485

### 2.11 Hotel, travel and other specialist campaigns

This is a specialist area. It matters only if you advertise hotels, vacation stays or bookable activities, and it depends on product feeds that most advertisers never build. The sections below give an overview of what the help pages say, not a full set-up guide.

#### Hotel campaigns: what they need
A **hotel campaign** advertises specific hotels with live prices in the Google Hotel ads booking results. Requirements:
- Room prices and availability must reach Google through a price feed, supplied directly or through an integration partner. [M] The prices must give pricing and availability for a room for a chosen itinerary (dates and guests). [M]
- You need a landing page where customers can book the property online. [M]
- Hotel ads need separate Google Ads and **Hotel Center** accounts (Hotel Center is the Google tool that holds the hotel list and rates), linked before you create campaigns. [M] New advertisers must set up a hotel list and rates in Hotel Center, or link a Hotel Center account made by an integration partner. [M]
- When creating the campaign, choose the rate source "I have a hotel center" and pick the linked account. [M]
- Hotel campaigns run only on the Google Search Network. [M]
- Hotel campaigns can use only Presence location targeting, and cannot use radius targeting. [M]
- Advertisers wanting direct integration with Google must check eligibility in the Hotels onboarding guide. [M]
- One Hotel Center account can link up to 200 Google Ads accounts. [M] A single Google Ads account can hold up to 5 million hotel group level bids. [M]

Sources: F1531, F1643, F1644, F1532, F1525, F1646, F1527, F1602, F1604, F1645, F1662, F1663

#### Hotel groups: how bids are organized
A **hotel group** is a set of hotels that share one bid, the hotel counterpart of a Shopping product group. The default group, **All hotels**, targets every hotel you can advertise from the linked Hotel Center account. [M] You can subdivide a group by country, region, state, city, hotel ID, or the Everything else group. [M] If you save a subdivision without editing bids, the parent group's bid applies. [M] No pencil icon beside a subdivision means it cannot be edited directly; edit the subdivision above it. [M]

Hotel status in a group:
| Status | Meaning |
|---|---|
| Excluded | The hotel is shown only after you set a bid in the group's Max. bid column. [M] |
| Rate source pending (short wait) | Usually goes live 2-4 weeks after campaign creation, once rates are available. [M] |
| Campaign removed | The campaign is not serving; a removed campaign cannot be resumed. [M] |

Bulk uploads of hotel groups can subdivide by hotel ID only, and the All hotels (root) group must already be subdivided by hotel ID. [M] Hotel Ads honors up to 100 bids per hotel across all Google Ads accounts linked to one Hotel Center account, and this limit applies to Hotel campaigns only. [M] Bids above the limit may not be evaluated in the auction, and no error message is shown, so a silent loss of eligibility is possible. [M]

Sources: F1526, F1660, F1661, F1834, F1528, F1529, F1530, F1656, F1657, F1665, F1666, F1667

#### Hotel bidding: fixed CPC, CPC% and adjustments
Hotel campaigns use either **Manual CPC (fixed)** or **CPC%** (a bid set as a percentage of the booking price, so the commission model), chosen at campaign level. [M] A group-level CPC bid can be set only under these two strategies. [M] The **base bid** is the auction bid before any adjustments. [M]

Two multiplication rules differ between campaign types: Hotel campaigns multiply the base bid by the itinerary length automatically, but Search campaigns for travel do not, so they need length-of-booking adjustments. [M]

Worked example, fixed CPC (illustrative numbers): a base bid of $1.00 per night on a 3-night itinerary gives a maximum bid of $3.00 before other adjustments. [I]

Worked example, CPC%: the help pages give a 1.4% bid on nights priced $100, $90 and $80, costing at most $3.78 before bid multipliers. [M] Check: the stay total is $270, and 1.4% of $270 is $3.78. [I]

Adjustments available:
| Adjustment | Rule |
|---|---|
| Ad group level | Applies to every hotel group in that ad group. [M] |
| Advance booking window | Covers up to 330 days, maximum 10 adjustments. [M] |
| Excluding traffic | Enhanced CPC can be combined with -100% adjustments to exclude traffic from a Hotel campaign. [M] |
| Audience lists | -90% to +200%; the list must be owned by the Google account linked to Hotel Center, and you need administrative access to accept the link. [M] If a customer is on several targeted lists, the highest adjustment applies. [M] Setting one lets you vary the landing page for that list. [M] |
| Maximum effective bid | If you set a limit, base bid plus adjustments cannot exceed it. [M] |

Raising a group's bid can bring enough traffic to reach the campaign budget limit, so you may need a larger budget. [M] The **bid simulator** estimates the effect of bid changes using the previous 7 days of hotel ad auction data; a hotel group needs at least 100 impressions first; it opens from the simulator graph icon beside the bid in the Max. CPC or Max. CPC% column. [M] CPC bid simulation is also available through the Google Ads API at hotel group level. [M]

Sources: F1658, F1659, F1833, F1650, F1832, F1647, F1648, F1649, F1653, F1651, F1652, F1764, F1654, F1831, F1766, F1680, F1681, F1683, F1682

#### Itinerary conversion value rules
**Itinerary conversion value rules** change the value recorded for a booking depending on its itinerary, so bidding can favor more valuable stays. They can optimize Google Hotel Ads and Performance Max for Travel goals campaigns. [M] For hotel campaigns: the advance booking window rule ranges from 0 to 1095 days (3 years) before arrival; the length of travel rule takes up to 360 travel days; the travel start day rule uses the weekday the guest arrives and allows several selections. [M] For Search campaigns for travel, the advance booking rule has the same 0 to 1095 day range, and timeframe rules apply to Travel Promotion Ads and Booking Modules but not to text ads. [M] A rule set at campaign level applies only to that campaign; an account or manager-account level rule applies to all campaigns under it. [M]

Sources: F1575, F1576, F1577, F1578, F1453, F1579, F1853

#### Booking links, tracking and reporting for hotels
Only hotel advertisers (through Hotel campaigns or Search campaigns for travel) can bid on **booking links**, paid links that send travelers to your booking page. [M] Paid booking links can be bought through Hotel campaigns or through the Booking Links format in AI Max for Search. [M] Travelers can filter prices by nightly price, nightly total or stay total. [M] Hotel price lists can be set to change prices based on what the traveler searches. [M]

Tracking details: if an LPURL (landing page URL) is set in Hotel Center, it is always the base final URL instead of the URL element. [M] To use the new ValueTrack features, define a new LPURL tag in the point of sale feed. [M] Custom parameters are not supported at hotel group level. [M] The ValueTrack parameters feeditemid, matchtype, devicemodel, placement and adposition are not supported for hotel campaigns; hotel_id, hotel_partition_id, hotel_adtype and hotelcenter_id are. [M] Parallel tracking can be switched on or off in account settings and applies only to Hotel campaigns. [M]

Reporting: **click share** (the estimated share of all achievable clicks you may have received) is available only for Performance Max, Search, Shopping and Hotel campaigns. [M] For hotels it can be broken down by Hotel ID, advance booking window, length of stay, price bucket and other attributes. [M] Hotel impression share depends on where the ad appears in the booking module. [M] For travel impression share, only the highest-ranked Travel Promotion Ad gets an impression and an eligible impression, while every carousel card receives an impression in the impression count. [M] Hotel competitive data for Sunday is ready at 4:00 PM Wednesday PST (12:00 AM Thursday GMT, 9:00 AM Thursday JST). [M] Conversion tracking data usually appears within 15 hours when conversions use attribution models other than last click. [M]

Sources: F1640, F1668, F1669, F1765, F1671, F1673, F1672, F1674, F1675, F1639, F1635, F1636, F1637, F1623, F1625, F1624, F1677, F1678

#### Performance Max for travel goals
A **Performance Max for travel goals** campaign is a Performance Max campaign built for travel advertisers. It serves across 7 Google surfaces, including Search, YouTube, Gmail and the Hotel Ads channel, and can show the same ad formats as hotel campaigns when prices are available. [M] Rules:
- A Google Ads account must be linked to Hotel Center first. [M] Property lists can be made in Google Ads or taken from the linked Hotel Center account. [M]
- Up to 100 Hotel Center properties can be linked for one campaign; if the account has more, select no more than 100 or it cannot be used. [M] To link more than 100, use the Google Hotel API. [M]
- One Google Ads account can connect to several Hotel Center accounts, but not to the same one twice. [M]
- Google adds audience hints for each hotel automatically from location, amenities and star rating. [M]
- Hotel ads here use the booking link URL from the Hotel Center feed, not the URL in the asset group. [M]
- **Promotion mode** needs start and end dates, and can raise spend quickly, which may lower return on ad spend. [M]
- If ROAS declines after the 6-week learning period, contact Google support, since wrong conversion measurement may be the cause. [M]
- When Hotel Center or Actions Center is linked, Google enriches Performance Max, Performance Max for Travel Goals and Search campaigns with prices and images. [M]

Sources: F1522, F1521, F1537, F1523, F1564, F1565, F1534, F1535, F1536, F1566, F1567, F1524, F1568, F1571, F1569, F1570, F1572, F1558

#### Things to do
**Things to do** are bookable activities and tickets shown on Google. A partner can integrate directly after approval by signing a content license agreement and naming a designated technical contact, and must first meet the Things to do development requirements. [M] Google requires SSH keys as upload credentials; it then creates one Things to Do Center account and 2 SFTP endpoints (one development, one production). [M] Product feeds must be JSON, each file a complete ProductFeed object, optionally compressed (ZIP, TAR or GZIP); each file in a multi-file feed needs the correct FeedMetadata field. [M] Products are monitored on the Products page in three status columns. [M] Google prefers that a point of interest is identified by its Place ID; the Find location matches tool returns one from a name or address. [M]

Price policy (the main source of rejections):
| Rule | Detail |
|---|---|
| Total price | Must match the total on the booking page, be prominent, and include all fees and taxes, matching final checkout. [M] |
| Currency | Landing pages default to the user's preferred currency from Google, their location's default, or the activity's destination currency. [M] |
| Which ticket | The price must be a standard adult ticket for a single adult; off-peak tickets and prices limited to groups such as residents, children, seniors or veterans are not allowed; group-size pricing is not supported. [M] Discounts open to everyone are allowed. [M] |
| Multiple tickets | If more than one ticket is required, send the minimum transaction cost for a group of adults; if a child ticket is needed, the minimum group price with the child ticket and one standard adult. [M] |
| Availability | Bookings are generally made within 1 week and rarely more than 4 weeks ahead. [M] Prices not bookable within 7 days are not allowed; if nothing is available in 7 days, the price must be easy to identify and available within 120 days. [M] Date and time selection is not yet supported for activities listed directly. [M] |
| Free options | Shown as Free. [M] |
| Geography | Products must be purchasable globally unless country restrictions are in the feed. [M] |
| Consequences | Inaccurate prices hurt placement and participation; serious issues can lead to suspension. [M] |

Partners using a third-party platform may find some price instructions do not apply. [M] Support routing: Google-owned UI and ads-related questions go to Google Ads support through Contact Us; backend and installation issues on third-party platforms go to that partner. [M] Google may suspend a partner's Actions Center content for policy failures, poor user experience, unlawful content, unresponsiveness or other data issues; after a failed appeal the violations must be fixed before the suspension is lifted. [M] An appeal needs clear and convincing evidence, and egregious violations can lead to immediate suspension. [M]

Sources: F1500, F1501, F1539, F1540, F1541, F1542, F1543, F1545, F1773, F1544, F1502, F1505, F1504, F1510, F1512, F1514, F1515, F1513, F1516, F1517, F1507, F1508, F1509, F1506, F1503, F1511, F1518, F1519, F1520, F1546, F1547, F1586, F1587, F1860, F1859

#### Other specialist items
Commerce media (ads sold with retail partners) requires advertising partners to complete set-up and integration with listed Google products, a Google Merchant Center account for each brand or seller's product data, and a Google Ads account to manage campaigns. [M]

Sources: F1593, F1594, F1864

### 2.12 Customer lifecycle goals

#### What a lifecycle goal is
A [**lifecycle goal**](14-glossary.md#lifecycle-goal) tells the system which kind of customer you most want, so that bidding can favor that group. It is set on top of your normal bidding and uses lists of people you already know (your customers, site visitors, app users). Google uses customer lifecycle goals to prioritize specific customer segments in Performance Max, Search, Shopping and Demand Gen campaigns, to help grow customer lifetime value. [M] Updating several campaigns at once with lifecycle goals is available only for customer acquisition. [M]

There are three goal families in the pages:
| Goal | Question it answers | Where it works |
|---|---|---|
| [**New customer acquisition**](14-glossary.md#new-customer-acquisition) (NCA) | "Show ads to, or bid more for, people who have not bought from me before." | Performance Max, Search, Shopping, Demand Gen [M] |
| Customer retention / re-engagement | "Win back lapsed customers." | Performance Max and Shopping campaigns meeting listed criteria [M] |
| Loyalty | "Serve and bid for members of my loyalty program." | Performance Max and Shopping, as stated for now [M] |

Sources: F1696, F1708, F1743, F1744, F1727, F1730

#### New customer acquisition: the modes
New customer acquisition has two bidding behaviours: bid higher for new customers, or bid only for new customers. [M] The pages name several modes:

| Mode | What it does | Notes |
|---|---|---|
| New Customer Value Mode | Bids higher for new customers without excluding existing ones. [M] | Existing-customer lists can come from CRM and CDP connectors, the Google Ads API, conversion-based lists, GA4 audiences, direct upload or tag-based remarketing lists. [M] |
| New Customer Only Mode | Serves only to new customers; the setting "Only bid for new customers" must be checked in campaign settings. [M] | Some traffic may still come from returning customers when new-versus-returning status was uncertain. [M] The uncertainty can come from Apple ITP and ATT technical limits. [M] For store goals with offline events it serves only to new customers identified from past online purchases or labelled lists. [M] |
| High Value New Customer Mode (Beta) and High Value Re-engagement Mode | Use the same "High value existing customers" list, so setting up one applies it to the other once enabled. [M] | Lists can only be uploaded through the listed methods; autodetection, tag-based remarketing lists and other Customer Match options cannot be used. [M] |

**Autodetection** is Google's own way of telling new from existing customers. It is used automatically, and by default, when the new customer acquisition goal is selected. [M] With purchase conversion tracking it can build a customer list from up to the last 540 days of campaign activity and tracked purchases. [M] It is the easiest method but less complete, because users can remove cookies and opt out. [M] Google recommends adding Customer Match lists to autodetection for the most accurate detection, and strongly recommends using both website or app remarketing lists and Customer Match first-party lists for all lifecycle goals. [M] Autodetection lists are used automatically to exclude existing customers from acquisition campaigns. [M]

Why it works this way: the system must decide, for each auction, whether the person is new. It can only do so by matching the person to lists. Without lists, it relies on its own observation, which cookie removal and opt-outs weaken. [I] That is why a stronger list gives a more accurate split.

Sources: F1689, F1705, F1487, F1697, F1690, F1707, F1443, F1550, F1444, F1698, F1699, F1700, F1701, F1776, F1777, F1719, F1720, F1718

#### Customer lists: sources, sizes and limits
Supported list types for lifecycle goals are Customer Match, Web visitor, App user, Google Analytics and YouTube user lists. [M] Custom segments and custom combination segments are not supported. [M] YouTube user lists work with NCA only if labelled with the Purchasers customer type; to label a list, open Audience Manager, select Customer type from the dropdown and choose Purchasers. [M] You can select up to 100 audience lists per lifecycle goal. [M]

Customer Match lists can arrive through CRM and CDP connectors in Google Ads Data Manager, the Google Ads API, conversion-based lists, Google Analytics audiences or direct upload. [M] Google recommends Data Manager or the Data Manager API rather than the Google Ads API for new Customer Match integrations. [M]

Size thresholds (the pages give different numbers, so use the stricter one for NCA):
- A list needs at least 100 active members in at least one network before it can be used in lifecycle goals. [M]
- For the NCA bidding option, an audience segment needs at least 1,000 active members in at least one network. [M] A list with fewer than 1,000 may hurt NCA enablement. [M]

**Match rate** is the percentage of people matched between your first-party Customer Match list and Google users, after removing opted-out users. [M] Worked example: if you upload 10,000 customers and 6,500 are matched after opted-out users are removed, the match rate is 65%. [I]

Non-retail advertisers need purchase conversions from the last 30 days or an existing customer user list to enable NCA. [M] To set NCA goals, provide a data source such as a Customer Match list or conversion-based customer lists. [M]

Manager accounts: with cross-account conversion tracking managed by a manager account (MCC), lifecycle goals and lists must be configured in that manager account, and continuous audience sharing must be on when lists are used at manager level. [M]

Lookalike segments: seed lists can be website visitors, app users, customer lists, Google Analytics audiences and YouTube audiences, up to 10 seed lists; combined they must have more than 100 active matched people or the segment is not available. [M] You can combine a Lookalike with a custom segment built from 10-15 of your top converting search terms. [M] Use relevant audience lists as signals to speed up ramp-up. [M]

Sources: F1713, F1712, F1714, F1715, F1703, F1716, F1695, F1717, F1709, F1688, F1702, F1692, F1691, F1751, F1710, F1711, F1747, F1748, F1746, F1749, F1799, F1742

#### Setting up: the order of steps
The pages refer to a five-step set-up but the steps are not listed in the material available. The order below is assembled from the individual statements and is not the page's own numbering. [I]
1. Prepare data: for loyalty, add and maintain loyalty benefits in the Merchant Center feed; for NCA, have a data source (list or conversion tracking). [M]
2. Label lists in Audience Manager (for example Customer type: Purchasers; loyalty tiers must match the Merchant Center labels from step 1). [M]
3. Assign lists to goals in Conversions within the Goals menu. [M]
4. Choose behaviour at campaign level (bid higher, or bid only for new customers). [M]
5. Give values to customer types and measure (see below). [M]

For member pricing annotations, Tier 1 in Merchant Center should be the loyalty tier with the lowest barrier, such as free to join, and each tier needs its own Customer Match list. [M]

Sources: F1738, F1714, F1715, F1723, F1704, F1690, F1740, F1721, F1722

#### Retention and loyalty
- **Re-engagement** needs at least one Customer Match list containing lapsed customers. [M] Multiple lists can be uploaded for finer targeting. [M] Retention requires the Performance Max campaign to optimize toward the NCA goal in the New Customer Value setting. [M]
- You set a value for a **lapsed customer**, reflecting what that customer is worth. It should usually fall between the typical new customer value and the existing customer value. [M] Worked example (illustrative): if a new customer is worth $50 and an existing customer $120, a lapsed value of $80 sits between them. [I] Assign realistic values to new, existing and lapsed loyalty customers so bidding can optimize. [M]
- **Loyalty program members**: "Bid higher" lets the campaign bid more competitively for members; Google recommends it because nurturing members is always-on, but choose it only if you want to optimize toward members. [M] "Show member benefits" shows benefits such as price and shipping on Shopping ads in eligible countries and is recommended as a default for all campaigns. [M] You can select both options or only the benefits option. [M]

Sources: F1729, F1739, F1728, F1731, F1732, F1740, F1733, F1734, F1735, F1736, F1737, F1745

#### Measuring lifecycle goals
- Reporting covers only Purchase conversions; other conversions are reported as Additional conversions. [M]
- Conversions recorded before lifecycle goals were enabled are reported as Unknown. [M]
- Add the new_customer parameter to the conversion tag so reports separate new customers from repeat buyers. [M]
- Expect higher cost: new customers often cost more to acquire than repeat buyers, so increase budget for new-customer growth. [M]
- The re-engagement ratio can be calculated in your analytics platform or from the re-engaged customer column once enabled. [M]
- Incremental impact can be measured with Google Ads experiments or third-party incrementality platforms. [M]
- The goal uses your customer lists and a customer acquisition value to optimize toward new customers. [M]

Common mistakes: using a list under the size thresholds; expecting New Customer Only Mode to be exact; reading non-purchase conversions in lifecycle reports.

Sources: F1693, F1694, F1752, F1753, F1741, F1754, F1760, F1443, F1702

### 2.13 Performance Planner and forecasting

#### What Performance Planner is
[**Performance Planner**](14-glossary.md#performance-planner) is a Google Ads tool that forecasts what your campaigns could achieve at different budgets and targets, and suggests settings. A plan can include up to 10,000 campaigns and is available for manager accounts. [M]

How Google describes the method: it simulates relevant ad auctions over the last 7 to 10 days, including seasonality, competitor activity and landing page. [M] Forecasts refresh daily and use the last 7-10 days of data adjusted for seasonality. [M] Search query data is usually updated every 24 hours. [M] It includes conversion delay estimates for Search (the time between a click and the conversion being recorded) and impact estimates for Performance Max. [M]

Why this matters: the forecast is built from a short recent window. A budget scenario therefore assumes the next weeks look like the last 7-10 days after seasonal adjustment. [I] If a sale, a stock-out or a competitor change falls outside that window, the forecast does not see it. [I]

Sources: F1821, F1823, F1820, F1822, F1825

#### Building a plan
1. Open Performance Planner and, if the account has eligible campaigns, review a suggested plan: use See campaigns to inspect the included campaigns, then click Create Plan to reach the forecast page. [M]
2. Performance Planner groups forecastable campaigns by campaign type and simulates scenarios to find the settings that maximize return for each group. [M]
3. After generating a forecast, click the blue Apply suggested changes button in the top-right corner to apply them. [M]

When no suggestions appear: the account has no campaigns eligible for forecasting; or campaigns are already optimally set up for their current settings; or, in a manager account, the plan includes portfolio bid strategies not fully owned by one sub-account. [M]

Eligibility limits: campaigns that changed bid strategy in the last 7 days (10 days for App campaigns) are ineligible; so are campaigns that are part of an experiment. [M] Performance estimates may be unavailable when the budget is set too low. [M]

Reading the output: the tool may propose a $0 budget for some campaigns or portfolios, which can mean it advises pausing them. [M]

Demand Gen: a Demand Gen plan with tCPA, Max Conversions, tROAS or Max Conversion Value cannot use Clicks as the Key Metric. [M] By default Demand Gen efficiency targets are set 30% less restrictive than Search, Shopping or Performance Max targets. [M] Worked example, one reading: if a Search target CPA is $20, a 30% looser CPA target is $26 (20 x 1.3). [I]

In the campaign builder: forecasts appear in the far-right column and update as you build. [M] A draft campaign can start serving at any time once its settings issues are addressed. [M] Budget and bid forecasts were stable again after a rollout completed on August 27, 2026. [M]

Sources: F1794, F1795, F1826, F1796, F1797, F1798, F1829, F1830, F1771, F1824, F1827, F1828, F1768, F1769, F1801

#### The limits of any forecast
The pages do not publish an accuracy figure. Reasons a forecast can differ from results, from the mechanism: the 7-10 day window; conversion delay, so recent days under-count conversions; changes to bidding mid-plan, which restart learning. [I]

### 2.14 Account structure and consolidation

#### What consolidation means and what the pages say
[**Consolidation**](14-glossary.md#consolidation) means combining campaigns or ad groups so fewer, larger units share the same data and budget. The help pages found for this section give no number for how many campaigns or ad groups to run, and no page found states a consolidation rule. What they do show is how learning and settings attach to a campaign, which is the reason structure choices matter:
- When you copy a campaign, only its structure, settings, ads, keywords and targeting transfer; performance history and bid strategy learning do not. [M]
- Changing bid type or rules mid-test can start a learning phase that affects results. [M]
- Campaigns with total budgets need no new learning period when account goal settings are used. [M]
- Assets carry a Learning status until enough data exists for a performance label. [M]

Reading this together: learning belongs to the campaign that collected it, so splitting one campaign into two gives each half less data and a fresh start, and merging gives more data to one set of settings. [I] This is an inference, not a Google statement.

Sources: F1884, F1879, F1844, F1852, F1847

#### Budgets and structure
- If a campaign starts mid-month, the monthly spending limit counts only the days it was running. [M]
- Keep the daily budget comfortably above the average daily spend to avoid restricting the campaign. [M] Give top high-value products the maximum possible budget and bidding support so they are not limited by "out of budget" status at peak times. [M]
- Target CPA and Target ROAS campaigns that are not budget-constrained keep their current behavior, as do campaigns using campaign total budgets. [M] Setting a more efficient target will likely lower daily spend. [M] The pages do not state in this material what changed for budget-constrained campaigns.
- A hybrid Shopping Ads and Local Inventory Ads structure, paired with omnibidding, is Google's recommendation for omnichannel performance. [M]
- Product group bulk edits: a product group with subdivisions cannot be bid on; subdivisions only structure bidding. [M] If a bulk upload contains only units, the system creates the needed subdivisions. [M] Save a copy of the original downloaded report before any bulk upload. [M]
- Tracking templates and final URL suffixes can be set at account, campaign and ad group level; for Dynamic Search Ads a template can also be set at Dynamic ad target level. [M] Enable auto-tagging so Analytics data flows. [M]
- Select several campaigns and use Edit to change the same setting for all at once. [M]

Worked example for the monthly limit: if the limit is $3,000 a month and a campaign runs only 10 of 30 days, the page says the limit counts only those running days; a pro-rata reading is $1,000 (3,000 x 10/30). [I] The exact proportional formula is not given.

Sources: F1843, F1595, F1592, F1596, F1597, F1598, F1876, F1878, F1761, F1877, F1882, F1890, F1883, F1811

#### Copying campaigns safely
1. Copy and paste the campaign (or ad groups, keywords) in the interface. Only structure, settings, ads, keywords and targeting transfer; history and bid learning do not. [M]
2. A campaign can be pasted only into an account with the same currency as the original, or the paste fails. [M]
3. From a manager account, you can copy ads, ad groups, keywords and campaigns across linked accounts, but only for Search campaigns. [M]
4. Pasted keywords use the budget of the campaign they land in; copying keyword bids and landing page URLs is optional. [M]
5. Leave "create duplicate" unchecked to avoid copying ads that already exist in the destination. [M]
6. If you get copy errors, convert expanded text ads (ETAs) in ad groups that have only ETAs to responsive search ads. [M]

When an experiment draft is applied to the base campaign, item groups from the ad groups are not copied and must be added manually. [M]

Sources: F1884, F1886, F1885, F1888, F1889, F1835, F1887, F1857, F1620

#### Account maturity gates
Some features depend on how old and how clean the account is:
| Feature | Requirement |
|---|---|
| Own-prompt image generation | Active account, ads run for at least 30 days, policy compliance history. [M] |
| HTML5 creatives | Account open more than 90 days, good policy history, and more than $9,000 USD lifetime spend; the same page mentions an additional criterion of more than $1,000 USD lifetime spend. [M] Meeting the requirements does not guarantee access. [M] |

Sources: F1850, F1854, F1855, F1868, F1869, F1870, F1871, F1872, F1609

### 2.15 Product announcements and changes

This section is meant to be a dated list of what Google announced at Google Marketing Live 2025 and in its 2025 highlights, with what each item changes for campaign choice. No platform page found in this research gives such a dated list, so that list cannot be written here (see "What is not known" at the end). What the platform's help pages do document is a set of newer tools and settings that touch campaign choice and structure. They are described below, grouped by what they change. Where a help page gives no date, none is given here; treat all of it as the state of the help pages as of December 2026.

#### Marketing objective at campaign creation
When you create a campaign, the marketing objective choices are Sales, Leads, Website traffic or No goal [M]. If you pick Sales, you must also say whether traffic goes to your own website or to a partner's website [M]. The objective is the first decision in the flow described in section 2.1; it narrows which campaign types are offered afterwards.

Audiences set during creation have two documented rules. An audience can have only one age range, though that range can be as wide as you like [M]. An audience of the "Made for you" kind (an audience Google builds for you) is saved to your Audience library automatically once you select or edit it and save [M].

Sources: F1896, F1973, F1964, F1965

#### Total budgets for a fixed flight
A **total budget** is one amount of money for a whole date range (a "flight"), instead of an average daily amount. Total budgets are available only for new campaigns, and an existing campaign cannot currently be switched from an average daily budget to a total budget [M]. If a day underspends, the campaign counts that underspend in the rest of the flight and spreads spend evenly over the remaining days [M]. Automated rules work with both daily and total budgets [M].

Worked example [I]: a 30-day flight with a total budget of $3,000 averages $100 per day. If day 1 spends only $60, $2,940 remains for 29 days, which is about $101.38 per day.

Related guidance on editing: avoid frequent edits to a campaign because they can disrupt optimization, and if a campaign is limited by its target (for example a strict cost or return target), spend stays limited, so relaxing the target is recommended [M].

Sources: F1943, F1944, F2016, F2017, F1945, F1946

#### Customer lifecycle bidding settings
A **lifecycle goal** asks the bidding system to bid higher for a certain kind of customer. Three settings are documented; each sets which customer type is prioritized and which list type is used [M].

| Setting | Prioritizes | Customer list type used | Google autodetection |
|---|---|---|---|
| Bid higher for new customers | New customers | Existing customers | Included |
| Bid higher for high-value new customers | High value new customers | High value existing customers | Not included |
| Bid higher for lapsed customers | Lapsed customers | Lapsed customers | Not included |

Autodetection means Google builds an audience list itself, using up to the last 540 days of campaign activity and tracked purchases [M]. The customer type you assign to a list must match the real type of customers in it [M]. Without purchase conversion tracking, you must upload a Customer Match list (a list of your own customer contacts) by hand and designate it as the lapsed customer list [M]. In the Edit goal box, you can find an uploaded audience list by typing its name and selecting it [M].

Common mistakes: labelling a list with a type that does not match its contents, and expecting autodetection for the high-value and lapsed settings, which do not include it [M]. Audience manager (the place where segments are managed) shows a segment as populating, complete, seed list too small or inactive; a seed list cannot be a Mobile Device ID customer list [M].

Sources: F1899, F1900, F1901, F1902, F1903, F1914, F1898, F1917, F1918

#### AI Max, brand controls and Final URL expansion
**AI Max** is the set of AI features for Search campaigns covered in section 2.10. The help pages describe these related controls:

- Brand lists: adding a new brand list to a campaign requires turning on AI Max for that campaign [M]. Campaign brand inclusions are set by choosing an existing brand list or creating a new one [M]. Brands with several names, such as Google and YouTube, need each alternative name in the list [M]. A brand that is both a company and a product or service is categorized by choosing Product or Service in the Category section [M]. Rejected brands show the status Not eligible [M].
- Adding a brand to the Google Ads brand library requires a request, answered within 3 to 6 weeks [M]. A brand under review can be used in a campaign but its reach may be limited; a brand that is not approved cannot be used [M].
- **Final URL expansion** lets Google swap your chosen landing page for a more relevant one [M]. It can be switched on or off only at campaign level [M]. Turning it off can prevent unexpected URLs [M]. URL exclusions (which stop given URLs from serving as landing pages, at campaign level) can be added only when expansion is on [M]. Exact URL is an exclusion-only control, meant for blocking single non-commercial or low-value pages [M]. The landing page must be reachable by Google's crawlers, and robots.txt must not block Google AdsBot [M].
- The AI Max search terms report highlights extra reach that came from Final URL expansion [M].
- If legacy brand controls were used before an experiment, the campaign reverts to its original state with those controls applied [M].

One help page states that Final URL expansion is only available with a Target ROAS bid strategy [M]. The other pages above do not repeat this condition, so check it in your account before relying on it.

Sources: F1912, F1913, F1909, F1910, F1911, F1997, F1998, F1999, F2000, F1952, F1958, F1995, F2059, F2060, F2061, F2075, F1996, F1924, F2044, F2072

#### Generative image and text assets
Asset studio is the Google Ads area for creating and editing ad assets. Newer tools described on the help pages:

- Product-based image generation starts from the Create product images option in the For you tab of Asset studio [M]. Style references and outputs should not contain logos, watermarks or product images; a style reference generation takes up to 5 reference images [M].
- The image editor shows one main image plus 3 versions in other sizes; edits to the main image carry over [M]. Replacing a background with AI gives up to 4 backgrounds [M]. Generating an image from a prompt can return up to 8 images [M]. When you save, only the main image appears in Asset studio; other aspect ratios appear in the media selector [M]. Images that failed to generate (for example because of a policy check) are outlined in red [M]. Pressing Stop keeps only images finished by then; leaving the editor lets generation continue in the background [M].
- Language limits: your own prompts need the interface set to one of eight languages (English, French, Spanish, Dutch, Portuguese, German, Italian, Japanese), and prompts must be written in one of those too [M]. Google AI voiceover is available only for English accounts and English assets [M].
- Limits on content: generating people and faces is limited to adults; minors and prominent likenesses are not allowed; generated images are not automatically suggested for political or pharmaceutical ads [M]. Generative features should not be relied on for medical, legal, financial or other professional advice [M].
- Once a generated image is used in a campaign it can no longer be hidden or given feedback [M]. Generated images carry markup that identifies them as generated [M]. Some regions require ads with certain AI-generated or edited assets to carry AI disclosures or labels [M]. One page advises opting out of image enhancements because they can crop your own AI label [M].
- Google AI can enhance uploaded images (crop, uncrop, animate, blur, filters) and pull images from your landing pages, but may supply none if no image meets quality standards [M]. Enhanced images must be sharp and free of exposure or cropping problems [M]. Auto-generated videos are not visible in App campaigns [M].
- Brand identity: Google AI infers a font and colors from your Final URL and recommends them, but you must confirm or edit them yourself [M].
- Text controls: up to 25 term exclusions per campaign, not case sensitive and applying only to the language entered; up to 40 messaging restrictions per campaign, which also apply to assets written in other languages [M]. Term exclusions cannot stop assets with prices from being generated; use a messaging restriction for prices [M].

Sources: F1904, F1905, F1988, F1906, F1907, F1990, F1908, F1915, F2040, F2041, F1982, F1983, F2038, F2039, F1972, F1984, F1985, F1986, F1987, F1989, F1993, F2042, F2045, F2081, F2033, F2034, F2035, F2046, F2043, F2014, F2015, F2047, F2048, F2049, F2050, F2051

#### Localized campaigns
Google Ads can copy a campaign into another language ("localizing"). You choose the target language from a supported list, and the localized campaign is published paused by default so you can review it first [M]. Only active or paused original campaigns can be localized; removed, draft, experiment and shadow campaigns cannot [M].

Sources: F1926, F1927, F2082

#### Experiments
An experiment runs a changed copy of a campaign beside the original to compare results. Documented rules:

- A single multi-campaign experiment can include up to 100 original campaigns, each with its own sync rules; experiment sync (copying later edits from the original into the trial) will be on by default for new trials and can be turned off during creation [M].
- The initial end date must be 2 to 12 weeks after the start; you can stop earlier with End now [M]. Currently the start date can only be today [M]. Choose one or two success metrics before starting [M].
- **Experiment Power** is an estimate of how likely the test is to detect a real difference: 0 to 49% is Low, 50 to 79% Medium, 80 to 99% High [M]. It is an estimate, a longer duration raises it, and hovering shows the factors behind it [M]. Google's statistics page says experiments split eligible auctions before targeting, use 20 buckets per arm and test two-tailed at 95%; the FAQ recommends at least 4 to 6 weeks and the first 7 days of data are discarded [M]. The formula behind the power figure is not published; see the [lift tests maths page](maths/lift-tests.md).
- Comparable campaigns cannot be added or removed after the experiment ends, and they are excluded from reporting by default [M].
- If auto-apply is turned off, the treatment arm is paused [M].

Sources: F2234, F2235, F2236, F2237, F1290, F1949, F1950, F1947, F1948, F2157, F2158, F2032, F2160, F2023, F2024, F2025, F2026, F2027, F2028, F1974, F1975, F2020

#### Shopping, TV and product-level reporting
- Shoppable TV needs enough high-resolution product images; older TVs get no QR codes or Shoppable TV; the QR code position and display time cannot be changed [M].
- A product impression is counted per product shown: one ad showing 5 products produces 5 product impressions, so product-report interaction totals can exceed campaign totals [M]. Worked example [I]: 1,000 ad impressions each showing 5 products give 5,000 product impressions. Campaign-level product insights can be narrowed with the Campaigns filter [M]. Charts can be segmented by product data or video in ads, and statistics tables can be segmented by Ad format [M].
- The blended view rate across all formats will no longer be shown in reports; Viewable Rate shows -- unless Ad format segmentation is applied [M].
- In cross-campaign reach, people exposed to both campaigns are counted only in the Overlap bucket [M].
- Commerce media suite is available only to participating merchants [M].
- Standard Shopping details (section 2.6): a new ad group's bid applies to its first product group, All products; MaxCPC is blank once a group is subdivided; creating a new subdivision on an already subdivided group deletes its existing child subdivisions [M]. If no product category is submitted, Google may assign one [M]. Product images should fill 75% to 90% of the frame with white space around the product [M]. Dynamic tracking for Shopping ads needs the ads_redirect attribute [M].
- Hotel campaigns: a hotel list must include name, address and attributes of every property to show, and a hotel with a long-wait rate source pending status usually goes live over a month after campaign creation [M].

Sources: F1919, F2065, F2064, F1922, F1923, F1921, F1925, F1920, F2066, F2067, F1936, F2070, F1932, F1933, F1897, F1894, F1930, F1928, F1938, F1895

#### Bidding update and suggested changes
Google's help pages on the bidding update of 17 August 2026 (section 2.7) state that Google does not change your bid targets or budgets automatically, that you must review and adjust them yourself, that manual CPC and Target Impression Share strategies are not affected, and that the change does not directly increase spend [M]. Separately, applying suggested changes (recommendations) updates live campaigns immediately; you can monitor and undo them in the Bulk actions UI [M].

Sources: F2071, F2078, F2079, F2080, F1937, F2219

## 3. Practitioner evidence

#### Search and broad match experiments
Practitioner sources describe how Google's broad match experiment works and report account benchmarks; a vendor sells the benchmark tool.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| PPC Land, June 2025 (trade press) [P] | In a broad match experiment the control keeps the original keywords on a set share of the campaign's traffic and budget; the treatment gets the rest, with originals and their broad versions. [P] | Search campaigns; global | Agrees in part with the help pages on experiment structure |
| PPC Land, June 2025 [P] | Advertisers can choose automatic application of changes if results are favorable. [P] | Search campaigns | Matches the official auto-apply option |
| PPC Land timeline entry [P] | On December 26, 2024, Google investigated reports that broad match turned on automatically during bidding strategy changes. [P] | Reported by PPC Land | No official page found says this |

Sources: F119, F120, F251, F252

#### Benchmarks and test results
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Optmyzr (vendor), May 2026 [P] | CTR (click-through rate) rose every quarter from 1.83% in Q1 2025 to 2.22% in Q1 2026, a 21% gain. [P] Check: (2.22 − 1.83) / 1.83 ≈ 21%. [I] | 21,425 accounts; all verticals; region not stated | No official page found gives this |
| Optmyzr (vendor), May 2026 [P] | Search had the highest CTR of any campaign type, at 12.15%. [P] | Same accounts; period not stated | No official page covers it; it is far above the 2.22% overall figure and the source does not say why. Not reconciled |
| PPC Hero author, July 2021 [P] | Over 14 days, cost per lead was 64% below the forecasted goal of 2x search CPA (cost per acquisition). [P] With a search CPA of 100, the goal is 200 and the result about 72. [I] | One secondary-education client; prospecting and remarketing audiences | Old, one account; no official page covers it |
| PPC Hero author, July 2021 [P] | Video was linked to a 204% lift in leads and a 181% lift in incremental site visits for the search program. [P] | Same test; attribution method not stated | Not covered by official pages |
| PPC Hero author, July 2021 [P] | Prospecting audiences outperformed remarketing, which the author links to the smaller remarketing audience. [P] | Same test | Not covered by official pages |

Sources: F119–F123, F253, F254

#### 2.3 Performance Max: bidding and learning guidance as reported by trade press
Two trade-press items (PPC Land, a news site, quoting platform guidance) describe changes to how Smart Bidding and the learning period are explained. A third item is an older practitioner test of lead-form budgets on YouTube, a channel inside Performance Max.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| PPC Land, 23 September 2026 | Smart Bidding Exploration, expanding to Performance Max and Shopping, is an explicit setting with a ROAS tolerance of 5% to 30% | Performance Max and Shopping; reported secondhand from Google | The help pages confirm that Search, Shopping and Performance Max are eligible for exploration, with a Performance Max toggle; they give no tolerance range in the facts available here |
| PPC Land citing Search Engine Land, report of 22 September 2026 (published 23 September 2026) | Google reframed learning-period guidance for Search, Shopping and Performance Max around conversion volume, not elapsed time | Search, Shopping, Performance Max | The help pages say to allow 1-2 weeks after significant changes and 1-2 conversion cycles before judging; no page found gives a conversion-volume threshold |
| Author of a PPC Hero post, 20 July 2021 | A YouTube lead-form test used a budget of 10x the Target CPA, with Target CPA set at 2x the search CPA, for 2 weeks | One secondary-education client; prospecting and remarketing audiences; region not stated; predates Performance Max | No official page gives a budget-to-target ratio; official pages only say limited budgets increase fluctuation |

Sources: F556, F557, F558, F336, F314, F460, F495

#### Lead form assets (related, but not the pay-per-lead format)
One practitioner guide covers lead forms on YouTube, a different feature that collects a lead inside the ad instead of through a call. The two sources do not agree on field lengths, so the official page should be checked when building one.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Practitioner blog author, July 2021 [P] | After pulling back spend and continuing the campaign, YouTube lead forms ended 29% cheaper per lead than their search ads. | Own test; same secondary-education client; after a 14-day test with pulled-back spend; region not stated | No official page found reports a comparison. Treat it as one account's result. |
| Same author, July 2021 [P] | Lists a 30-character headline, a 25-character business name and a 200-character description for the lead form. | Author's 2021 description of the lead form extension; region not stated | Both values are true under different conditions. The platform's lead form best-practice page gives a 30-character headline and a 30-character call-to-action description, and the form description is a separate, longer field. The 25-character business name and 200-character description come from the 2021 guide. |

Sources: F827, F828

#### 2.7 Demand Gen
Practitioner data shows Demand Gen results improving while Video and Display shifted around it, and trade press reports a Google no-change instruction for value-based bidding.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| PPC Land, 23 Sep 2026 [P] | Google asks Demand Gen advertisers on value-based bidding to avoid bid and creative changes for 14 days after reaching 50 conversions with value in 35 days | Reported guidance, quotes platform | A help page recommends no bid or creative changes for the first 14 days after switching to value bidding [M] ([source](https://support.google.com/google-ads/answer/12398131?hl=en)); the facts shown do not name Demand Gen or the 50-conversions-in-35-days condition. The only other 14-day rule in the help pages is for YouTube engagement campaigns (2.8) |
| PPC Land, 23 Sep 2026 [P] | App campaigns get the same 14-day instruction | As above | No help page found states it |
| Optmyzr, 13 May 2026 (21,425 accounts) [P] | Demand Gen CPA fell from $8.59 to $7.35 (about 14% lower [I]) as Video campaigns migrated into it | 2025 to Q1 2026, region not stated | No official equivalent |
| Optmyzr, 13 May 2026 [P] | Demand Gen's best quarter was Q3 2025: $5.50 CPA and 224.7% ROAS | Same study | No official equivalent |
| Optmyzr, 13 May 2026 [P] | Campaign volume grew 15.7% for Performance Max and 53.2% for Demand Gen year over year | Same study | No official equivalent |
| Optmyzr, 13 May 2026 [P] | Display accounts still running saw CPA fall from $4.53 to $3.22 (about 29% lower [I]) and CVR (conversion rate) rise from 5.06% to 6.99%, with Display volume down 17.3% | Only accounts still running Display are counted, so advertisers who left are absent [I] | No official equivalent |

Sources: F1222, F1223, F1225–F1228

#### 2.8 Video campaigns for conversions
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Optmyzr, 13 May 2026 [P] | Video campaign CPA rose from $25.97 to $227.95 (about 8.8 times [I]) and ROAS fell from 144% to 13.5%, with volume down 31.6% | Year over year, region not stated; author attributes it to migration and attribution loss | Official pages describe engaged-view and window rules but not this effect |
| Optmyzr, 13 May 2026 [P] | Legacy Video campaigns stopped recording conversions accurately after migration, inflating CPAs | Same study; author's reading | Official pages do not state this |
| PPC Hero, 20 Jul 2021 [P] | A YouTube lead form can have up to 10 questions, including pre-fillable name, location and work fields; 14 call-to-action options | Author's 2021 description of the lead form extension; may be out of date | Official pages found say lead forms can be added only to Search and Performance Max |
| PPC Hero, 20 Jul 2021 [P] | Make video creative specifically for a YouTube campaign | Opinion from one test in secondary education | No official equivalent |

Sources: F1224, F1229, F1230, F1364, F1365

#### 2.9 Smart, Local and Maps campaigns
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| PPC Land, 30 Jun 2025 [P] | Broad match experiments work only with Smart Bidding; portfolio bid strategies are not supported | Search, global | Incomplete: the official page also excludes shared budgets, Display Network targeting, legacy features and active trials |

Sources: F1430, F1405

#### Testing AI Max and broad match through experiments
Practitioner press reports that Google moved broad match testing into single-campaign experiments, with results shown in several places in the interface. The same article reports a lower minimum for incrementality tests.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| PPC Land (trade press), 30 June 2025 | New broad match experiments report in the Experiments platform and on the Keywords page. [P] | Search campaigns; global | No official page in this section describes broad match experiment reporting; treat as unconfirmed beyond the article. |
| PPC Land, 30 June 2025 | Custom broad match experiments report through Experiments, the Campaigns page, the report editor and the Keywords page. [P] | Search campaigns; global | Same: no official page here covers it. |
| PPC Land, 30 June 2025 | The broad match experiment is available worldwide through the Recommendations and Experiments sections. [P] | Global | The official pages confirm that custom experiments exist for Search; they do not describe this broad match flow. |
| PPC Land, 30 June 2025 (article dates the change to 25 May 2025) | Google reduced incrementality testing minimums to $5,000 using Bayesian methodology. [P] | Global | Google's 11 November 2025 page confirms a $5,000 minimum spend for incrementality testing; the set-up page gives 1,000 observed conversions a month [M]. |

Sources: F1496, F1497, F1498, F1838, F1475, F2238, F2231

#### Account benchmarks for context
Optmyzr (a vendor that sells PPC tools) published a benchmark study of 21,425 Google Ads accounts. Benchmarks describe averages in other accounts, not what your plan will deliver, and region is not stated.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Optmyzr, 13 May 2026 | Enterprise accounts spending $50K or more a month saw ROAS fall from 391% to 377% and CPA rise from $14.26 to $16.00 across five quarters. [P] | Q1 2025 to Q1 2026; $50K+ monthly | No official figure compared. |
| Optmyzr, 13 May 2026 | Mid-market accounts ($10K-$50K a month) peaked at 610% ROAS in Q4 2025, the highest of any tier. [P] | Q4 2025 | Seasonal peak; fits Google's note that forecasts adjust for seasonality. |
| Optmyzr, 13 May 2026 | Small accounts (under $10K a month) had the highest CTR of any tier, 2.42%. [P] | Period not stated | No official figure compared. |
| Optmyzr, 13 May 2026 | Travel had the largest CTR increase of any vertical, +49% year over year. [P] | Travel vertical | Not an official statement. |

Worked example: a CPA that rises from $14.26 to $16.00 is an increase of $1.74, about 12% (1.74 / 14.26). [I]

Sources: F1767, F1839, F1840, F1841

#### Experiments and account benchmarks
A trade article from mid-2025 repeats the platform's route for turning a recommendation into an experiment. A 2026 study of 21,425 Google Ads accounts (its publisher is not named in the record) gives year-over-year account data; it is not an official benchmark.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| PPC Land article, 30 June 2025 | From the Recommendations page, click the three-dot icon beside the campaign and choose Apply as an experiment | Search campaigns; global | Quotes the platform; consistent with official experiment pages |
| Study of 21,425 accounts, 13 May 2026 | Impressions fell from 45.9 billion (Q1 2025) to 40.25 billion (Q1 2026) [P], about 12.3% lower [I] | All verticals; region not stated | No official figure; description only |
| Same study | Average ROAS 430.9% in Q1 2026 [P]; at $10,000 to $50,000 monthly spend 566%, at $50,000 or more 377% [P] | Spend tiers per month; all verticals | No official figure; ROAS is return on ad spend, so 430.9% means about $4.31 of conversion value per $1 spent [I] |
| Same study | CVR (conversion rate) 6.20% in Q1 2026, down 0.96% (not stated whether points or percent); CPA (cost per action) $13.27, up 4.41% [P] | Q1 2026 vs Q1 2025 | No official figure |
| Same study | Real estate ROAS rose from 182.9% to 250.1% [P] | Real Estate vertical | No official figure |
| Same study | Health and Fitness had the steepest CPA rise, 20.8%, with CVR down 11.8%; Tech and Computing had the highest CVR (14.26%) and lowest CPA ($5.57) of seven verticals [P] | Period for Tech not stated | No official figure |

Sources: F2210, F2211, F2212, F2213, F2214, F2215, F2216, F2217, F2218

## 4. Field hypotheses (untested)

#### Search priority and negative keyword limits (AI-assistant answers)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google AI assistant, no date [A] | An exact-match Search keyword always beats Performance Max for the same search term, regardless of Ad Rank. [A] | Run both on one account with an identical term, check search terms and campaign split | The help pages say exact match identical to the term is prioritized over Performance Max, but do not use the words "always" or "regardless of Ad Rank" |
| Google AI assistant, no date [A] | An account has one account-level negative keyword list holding up to 1,000 negative keywords. [A] | Add entries in the list until the limit | The answer was checked against an official page which agrees; the page is not quoted here |
| Google AI assistant, no date [A] | Up to 20 shared negative keyword lists in the Shared Library, each up to 5,000 negative keywords. [A] | Same | Same |
| Google AI assistant, no date [A] | To block competitor or brand searches in Performance Max, use brand exclusions with general negative keywords. [A] | Compare the search terms report before and after | Partly supported; no page found spells out this combination |
| Google AI assistant, no date [A] | Search terms insights group search intent into themes and subcategories. [A] | Open the insights page for a campaign | Partly supported by the help page on search terms insights |

Sources: F246–F250

#### 2.3 Performance Max: structure and budget claims from creator videos
These are claims from videos, summarised through a notebook tool. Treat each as something to test on your own account, not as a rule. No video date was available.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "$383k Generated With A 5.2x ROAS For This Supplement Brand", own test, date not stated | Two Performance Max campaigns for private product categories were started with a $30 daily budget | Launch the same split at a small budget and compare ROAS after the learning period | No official page recommends a starting budget; official pages say limited budgets fluctuate more |
| Video "Google Ads Q&A: Scaling ROAS, Campaign Structure & Lan...", opinion, date not stated | E-commerce accounts with no conversion history should start with Search or Shopping before Performance Max | Run Search/Shopping first for a period, then add Performance Max and compare | No official page found says this |
| Video "The Easiest Way to Scale Google Ads (profitably)", opinion | Budget caps apply strictly at campaign level, so scaling under-spending categories needs separate campaigns | Put an under-spending category into its own campaign and compare spend | Partly true: budgets are per campaign or shared; the help pages add that a shared budget setting applies to all campaigns sharing it, and that channel low-priority settings exist. Both are true under different set-ups |
| Same video, own test | Pairing a Search and a Performance Max campaign per product category allows independent budget scaling | Compare category spend before and after splitting | Consistent with per-campaign budgets; no official statement about this layout |
| Same video, own test | State-based location campaigns push budget into smaller geographic markets | Split one national campaign by state and compare spend by state | No official statement found |
| Same video, opinion | Performance Max needs high volume and quality historical conversion data | Compare results at low versus high conversion volume | Partly consistent with the help pages: bidding learns from conversions and recommends waiting 1-2 weeks after changes; no minimum is published here |
| Video "Stop Wasting 20% of Your Google Ads Budget (Ecom Audit)", quoting the platform | Learning and optimization happen across four structural levels: account, campaign, ad group or asset group, and ad | Check which settings in your account sit at each level and whether you change them often | Not stated in the help pages available here |

Sources: F559, F560, F561, F562, F563, F564, F719, F492

#### 2.3-2.4 Performance Max and search overlap: answers from the Google Ads AI assistant
These are answers from Google's own assistant inside Google Ads, no date stated. Each is tagged [A]; test before relying on it.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google Ads assistant, no date | When a search term matches a phrase or broad keyword in Search or a Performance Max search theme, the higher Ad Rank wins | Use the Ad preview and diagnosis tool for a sample query | Supported in part by the help pages, which add AI prioritization and identical-match rules |
| Same, no date | A broad or phrase keyword identical to the search term beats a non-identical query | Same tool | Agrees with the help pages |
| Same, no date | Brand exclusions stop cross-channel campaigns from taking brand traffic that should go to Search | Add a brand exclusion and watch the search terms report | Agrees with the help pages |
| Same, no date | Each Performance Max asset gets a relative label of Low, Good, Best or Learning compared with same-type assets | Open asset groups table view, then View details | Supported in part: help pages define Low and Unrated; they do not list Good, Best or Learning in the facts available here |
| Same, no date | Asset ratings are seen by opening the asset groups table view and selecting View details | Follow the path in an account | Supported in part by the help pages |
| Same, no date | Performance Max negative keywords only filter Search and Shopping traffic, not YouTube, Display, Discover, Gmail or Maps | Add a negative keyword and check channel-level impressions | No page found says this directly, but the help pages say the limit applies to Search and Shopping inventory |
| Same, no date | A campaign can hold up to 10,000 negative keywords | Add a list near the limit | Confirmed by Google's help material; older text saying negatives are unavailable is outdated |

Sources: F551, F552, F553, F554, F555, F717, F718

#### Standard Shopping alongside Performance Max [S]
These are creator-video claims, to test, not advice. The video claims below come from creators who describe their own tests or accounts.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video, case study of a supplement brand [S] | Standard Shopping at medium priority alongside Performance Max increases Google Shopping placement exposure. | Run the campaigns on the same products; compare impressions and share of Shopping placements for 2 to 4 weeks, with priority as the only change. | Not covered by an official page found. Pages say Ad Rank decides when both target the same products. |
| Same creator [S] | Standard Shopping alongside Performance Max gives product performance data and surfaces new keywords for Search. | Compare the Standard Shopping products and search terms reports against the Performance Max reports for the same products. | Partly contradicts: Google advises confirming Performance Max isn't running alongside overlapping Shopping campaigns. Using Standard Shopping as a data source is a practitioner tactic. |
| Creator video on an ecommerce audit, account data [S] | Running a feed-only Performance Max campaign alongside Standard Shopping for identical products at equal Target ROAS causes cannibalization. | Split products so each campaign gets different ones, or use an experiment with a traffic split, then compare conversion value. | Partly consistent: Google advises avoiding overlap. |
| Same creator, opinion [S] | Both can run together only if Performance Max targets Search or Standard Shopping uses a significantly higher Target ROAS. | Test both conditions in separate experiments. | Contradicts: Google allows both on the same products, with Ad Rank deciding which serves. The conditions are practitioner opinion. |
| Creator video on a 31% ROAS increase [S] | Daily spend should be split 70% Standard Shopping, 30% Performance Max. | Run the split for two conversion cycles against a baseline, keeping Target ROAS constant. | Not covered by an official page found. |
| Same creator [S] | In one test Standard Shopping was limited to five top SKUs while Performance Max kept all SKUs for remarketing. | Compare Standard Shopping-top-five against all-SKU Performance Max on the same budget. | Not covered. Standard Shopping has no minimum or maximum number of SKUs. |
| Same creator, one example account [S] | An account ran two remarketing campaigns at $20/day each, a brand campaign at $15/day, popular-products Standard Shopping at $120/day, and a Performance Max at $110/day. | Treat as an illustration only. Total is $305/day [I]. | Not covered. One account, no result stated. |

Sources: F1000, F1001, F1002, F1003, F1004, F1005, F1006

#### 2.7 Demand Gen
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google AI assistant answer, no date [A] | On shared YouTube, Discover and Gmail placements, Performance Max and Demand Gen ads are chosen only by Ad Rank (a score from bid and quality that decides which ad wins an auction) | Run both types against the same audience and compare impression share by channel | Partly consistent with official pages on shared surfaces; no help page found states the "only by Ad Rank" wording |

Sources: F1221

#### Search terms insights
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google AI assistant answer (Performance Max search terms insights; no date) | Search terms insights cover long-tail queries too rare to appear in individual search term reporting. [A] | Compare the total clicks in the insights view with the sum of clicks in the individual search term report for the same dates; a gap points to hidden rare queries. | The platform pages found confirm the insights view exists and can be opened per account or campaign, but do not say how rare queries are handled. |

Sources: F1495, F1846, F1770

#### Performance Max diagnostics
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google AI assistant answer (Performance Max channel diagnostics; no date) | Channel diagnostics flag a channel as limited when creative assets such as portrait video or certain image aspect ratios are missing. [A] | Note which channels are flagged as limited, add the missing asset formats, and check after the learning period whether the flag clears. | No platform page found here describes channel diagnostics. |

Sources: F1684

#### Funnel-based structure and keeping Performance Max out of Search
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video "The Easiest Way to Scale Google Ads (profitably)", via NotebookLM (opinion) | A funnel-based structure maps Search/Shopping to bottom-of-funnel, PMax/Video/Demand Gen to middle-of-funnel, and Demand Gen/Video/Display to top-of-funnel. [S] | Run the funnel layout on a matched set of products or regions against your current layout for at least one full conversion cycle; compare cost per new customer, not just ROAS. | The platform pages found give no funnel mapping. |
| Same video | Segment Performance Max to keep it from taking high-intent converting terms from Search and Shopping. [S] | Run a campaign-level experiment, or compare Search impressions on branded and converting terms before and after separating the campaigns. | The platform pages found do not describe this overlap. |

Sources: F1892, F1893

## 5. What is not known

- No platform page found in the material gives a complete table of every campaign type, where its ads show and what each needs; the table above is built only from separate statements.
- No page read says when demand-led budgeting (section 2.1) was introduced.
- With average daily budgets, a page states that you are never charged more than the daily spending limit on any one day, which is 2 times the average daily budget for most campaigns [M] ([source](https://support.google.com/google-ads/answer/10486938?hl=en)).
- Why Optmyzr's Search CTR of 12.15% differs so much from its overall CTR of 2.22% is not explained, and its period and region are not stated.
- The assistant's claims about negative keyword list sizes are marked as agreeing with an official page, but that page was not among the material used here.
- No page found gives the Ad Rank formula or its weights for choosing between asset groups, ad groups and campaigns; the pages say only that the higher Ad Rank wins.
- One help page lists eligibility criteria (no bid strategy change in 7 days, at least 3 clicks, at least 10 impressions, at least 1 conversion, spend in the last 17 days) for Search, Standard Shopping and Performance Max, but the part of the page available does not say which tool they gate.
- Pages disagree in emphasis on overlap: the Performance Max guidance advises avoiding overlapping Shopping campaigns, while the Shopping onboarding guide says both can target the same products with Ad Rank deciding.
- Two pages give different minimum image counts: at least 7 images with a 1200 x 1200 for asset groups, and 4 or more unique images at the ad group level. No page found explains the difference.
- No page found gives a recommended number of asset groups per campaign, only limits (1,000 listing groups per asset group; 100 properties in a travel campaign).
- No page found gives the conversion-volume threshold behind "learning" guidance, or the conditions and sample size behind Google's reported uplift figures.
- The February 2027 wording for Search campaign channel priorities and the "rolling out" status for Demand Gen prioritization may change; check as of December 2026.
- Whether a shared budget lets an under-spending category scale without a separate campaign is not tested in official material; the practitioner video says it requires a campaign of its own.
- The minimum call duration that makes a phone lead chargeable is not published on any help page found.
- No help page found gives the price per lead or how it is set by category or location.
- The list of eligible categories is said to change over time, and no stable list was found.
- The pages found do not say when the "initial launch phase" ends or when migration from the legacy Local Services Ads portal completes.
- The names of the 3 local conversion goals other than phone calls are not listed in the pages found; the description of the others as message-type is inferred.

**Standard Shopping campaigns (2.6):**

- A help page states that when shared-product campaigns have the same priority, the campaign with the highest bid for that product takes part in the auction [M] ([source](https://support.google.com/google-ads/answer/6275296?hl=en)); how priority (Low, Medium, High) orders Shopping campaigns that contain the same product is not described in the help pages found for this section.
- A help page states that when a local inventory feed is set up in Merchant Center, local inventory ads serve by default in Shopping, Performance Max and Demand Gen campaigns [M] ([source](https://support.google.com/google-ads/answer/7232982?hl=en)); whether this changed with the August 2026 date is not confirmed in any page found.
- The exact formula for the recommended Performance Max budget in the Shopping vs Performance Max experiment is not given.
- No platform page found sets a share of budget between Standard Shopping and Performance Max; the 70/30 split is a creator claim only.
- A help page states that as of September 2025, accounts with Video action campaign spend in 2025 had all their Video action campaigns upgraded to Demand Gen [M] ([source](https://support.google.com/google-ads/answer/15110871?hl=en)); how the upgrade works, and what makes a Display campaign "eligible" for the migration tool, is not explained by any page found.
- Lookalike scope: one page says Lookalike segments work only in Demand Gen, another says Demand Gen and Video brand campaigns, and another says they are created during Video campaign creation. The platform's pages disagree.
- The pages say the 100-user minimum seed no longer applies, yet mention a failed seed requirement and a "Seed list too small" status; the current threshold is not published.
- Uploaded video assets must be at least 10 seconds long [M] ([source](https://support.google.com/google-ads/answer/15624794?hl=en)); a separate Demand Gen video trim feature lets an uploaded video be set to any length from 5 to 300 seconds [M] ([source](https://support.google.com/google-ads/answer/16098228?hl=en)). Which campaign types the 10-second minimum covers is not stated.
- One page lists engaged-view default lookback by type: 1 day for Video Action, Demand Gen, Performance Max and in-app actions through App Connect, and 3 days for web conversions and offline conversion import [M] ([source](https://support.google.com/google-ads/answer/10048752?hl=en)); how they combine when both a campaign type and a conversion type apply is not stated.
- No help page found describes a learning period for Demand Gen; the 14-day instruction comes from trade press.
- The four Maps ad formats are not listed together on any page found; Smart campaign controls beyond those listed (negative keywords, assets) are not documented in the pages found.
- A platform page states that existing Search, Shopping and Performance Max campaigns are automatically eligible to show ads in AI Overviews and AI Mode, and that guardrails such as negative keywords and asset pinning still apply there [M] ([source](https://support.google.com/google-ads/answer/18826097?hl=en)); no platform page found explains how ads are selected for Lens or auto-complete searches beyond the statement that keywords may not be prioritized automatically.
- The minimum run time for an experiment: the AI Max experiment page ties it to campaign volume and traffic and gives no number, while the experiments FAQ recommends at least 4 to 6 weeks; the two pages differ and neither says why.
- No page found defines Search Term Matching in plain terms.
- The exact dates of the hotel-to-Search-campaigns-for-travel migration are not given; the pages say to check account notifications and email. Only "starting Q3 2026" is stated for travel campaigns.
- The date of the planned TPA logging update is not stated.
- The minimum spend and conversion thresholds for user-based Conversion Lift are $5,000 USD and 1,000 observed conversions a month; geo-based studies state no number (a feasibility label and a minimum detectable iROAS only).
- Whether the broad match experiment flow described by trade press is still the current flow is unconfirmed by any platform page found.

**Hotel, travel and other specialist campaigns (2.11):**

- No platform page found gives the Hotel campaign to Search campaign for travel migration date; only notifications and email carry it.
- The Things to do status columns are said to be three, but their names are not listed.
- No commission rates or fee levels are published in the pages found.
- It is not stated whether the 100-property limit for Performance Max for travel goals will change.

**Customer lifecycle goals (2.12):**

- The five set-up steps are referred to but not enumerated in the pages found.
- The pages give 100 and 1,000 as minimum list sizes without saying which applies to which feature in every case.
- The formula for the re-engagement ratio is not stated.
- The loyalty countries where benefits show ("eligible countries") are not listed in the material.
- The effective date of the High Value modes beyond "Beta" is not stated.

**Performance Planner and forecasting (2.13):**

- No accuracy or error range for Performance Planner forecasts is published in the pages found.
- A platform page states that bidding and budget impact estimates reflect conversion delay for Search and Performance Max campaigns [M] ([source](https://support.google.com/google-ads/answer/3416396?hl=en)); what these estimates otherwise measure is not explained.
- What caused the forecast instability before August 27, 2026 is not described in the material.

**Account structure and consolidation (2.14):**

- No platform page found sets a recommended number of campaigns or ad groups per account.
- No page found states why fragmentation hurts learning in Google's own words; the explanation above is inference.
- The reason a $1,000 USD spend criterion appears beside the $9,000 criterion for HTML5 creatives is not given.
- A platform page states that the budget-constrained change covers Target CPA and Target ROAS in most campaign types, and Target CPC for Demand Gen campaigns [M] ([source](https://support.google.com/google-ads/answer/17125145?hl=en)); the effective date and other details are not in the material found.
- No platform page found in this research lists the Google Marketing Live 2025 announcements or the 2025 highlights with dates, so a dated announcement list and its effect on campaign choice cannot be given.
- Most help pages above carry no effective date; when each tool launched, and in which countries, is not stated here.
- Final URL expansion: one page says it needs a Target ROAS strategy; other pages do not mention this condition. Unresolved.
- The 2026 account study does not name its publisher, regions or the period for some figures, and does not say whether the CVR change is in points or percent.

## 6. Check yourself

1. A colleague created a Search campaign and now wants Performance Max features in it. What should they do, and why?
   **Answer:** Create a new campaign of the right type. A campaign's type cannot be changed after creation, so a wrong choice is fixed by rebuilding, not by editing.

2. Which objectives make Performance Max available as a campaign type?
   **Answer:** Only Sales, Leads, or Local store visits and promotions.

3. You add a tight audience signal to a Performance Max asset group and expect ads to reach only those people. Is that right?
   **Answer:** No. Performance Max uses only optimized targeting, so audience signals are hints for the machine-learning model, and ads can reach people outside them when they are likely to convert.

4. A search term is identical to an exact match keyword in a Search campaign. Which campaign is prioritized, and what happens if the term only loosely matches several keywords and search themes?
   **Answer:** The identical exact match keyword is prioritized over broad or phrase keywords and over Performance Max. When terms are not identical, AI prioritization narrows to the most relevant ad groups, and ties go to the highest Ad Rank.

5. Your average daily budget is 100. What are the daily and monthly limits for most campaigns, and how does a campaign total budget differ?
   **Answer:** The daily spending limit is 2 times the average daily budget, so 200, and the monthly charge is capped at 30.4 times the daily budget, so 3,040. A total budget covers a whole flight with no daily limit and is never billed above the total.

6. Two Standard Shopping campaigns include the same shoe. One is High priority with a lower bid, the other Low priority with a higher bid. Which one bids?
   **Answer:** The High priority campaign places the bid, even with the lower bid. The Low campaign bids only if the High campaign runs out of budget.

7. Why might a lookalike or pre-fill from Performance Max leave a new Demand Gen campaign less protected than the old one?
   **Answer:** Pre-fill does not carry over brand exclusions or negative keywords, because Demand Gen is not eligible for them, so ads may serve in contexts you had excluded in Performance Max.

8. What is the difference between New Customer Value mode and New Customer Only mode, and why is the second not exact?
   **Answer:** The value mode bids higher for new customers without excluding existing ones. The only mode serves only to new customers, but some returning customers can still get through when new-versus-returning status was uncertain, for example because of Apple ITP and ATT limits.

9. What is Performance Planner built from, and what does that imply for a forecast?
   **Answer:** It simulates auctions over the last 7 to 10 days, adjusted for seasonality, competitors and landing page. A sale, stock-out or competitor change outside that window is not seen, and no accuracy figure is published.

10. Why is it a mistake to judge a Performance Max campaign by individual channels or by a single day's ROAS?
    **Answer:** The system moves budget between channels, so Google says to judge results at the campaign level. Target ROAS aims at the goal on average over time, and daily ROAS swings naturally, so wait 1 to 2 conversion cycles.

## 7. Connects to

- [01 — How delivery works](01-system-model.md): the auction and Ad Rank logic that decide which of your campaigns serves.
- [04 — Bidding and budget](04-bidding-budget.md): bid strategies, targets and budget behavior that the campaign goal and type narrow down.
- [05 — Audiences](05-audiences.md): keyword matching, negatives and AI Max for Search, which this module places inside campaign choice.
- [07 — Catalog and commerce](07-catalog-commerce.md): the Merchant Center feed behind Standard Shopping, listing groups and Performance Max with a feed.
- [20 — Awareness and reach](20-awareness-reach.md): awareness-focused video, which this module leaves out in favor of conversion video.

## 8. Changelog

What changed in this module after its first check, newest first.

| Date | What changed | Where |
|---|---|---|
| 2026-12-17 | Card G-09 corrected experiment lines that called Google's figures unknown: user-based Conversion Lift needs $5,000 and 1,000 observed conversions a month (quality minimum 150 and 65); the trade-press $5,000 claim is confirmed by Google's page; the experiments FAQ gives at least 4 to 6 weeks while the AI Max page gives no number; the experiment statistics (20 buckets, jackknife, 95% two-tailed) added | 2.1, 5 |
| 2026-12-17 | The rules for which ad group serves now say that relevance covers AI Max ad groups with keywords and what it is built from. Added that Google says searches on Lens, AI Mode, AI Overviews and auto-complete are not considered technically identical to a keyword, and that the rules do not apply to Shopping | 2.4 |
| 2026-12-17 | Said that from 1 June 2026 pacing tries to spend up to the monthly figure on a reduced schedule. Pacing aims at 30.4 times the daily budget; with 15 days or fewer the daily limit holds spend lower. Google's $100, 10-day example added | 2.3 |
| 2026-12-16 | Added the June 2026 rule for ad schedules that turn off whole days beside the monthly cap | 2.3 |
| 2026-12-16 | Sub-sections 2.6 and 2.11 to 2.14 sat after section 5; moved back into section 2. Their "not known" bullets stay in section 5 under the sub-section name. The move reworded nothing | 2.6, 2.11–2.14, 5 |
| 2026-12-16 | The rules for which ad group serves now follow the order on Google's page. This replaces a garbled line, sourced to an AI assistant, saying a broad or phrase keyword identical to the search term beats a non-identical query. Added that a spell-corrected search counts as identical, while plurals and synonyms do not | 2.4 |
| 2026-12-16 | Said in places that a bidding update was unnamed, undated or undescribed. It is the 17 August 2026 change (section 2.7). What stays unknown is when demand-led budgeting started | 2.1, 2.15, 5 |
| 2026-12-16 | The September 2026 language-setting change is now marked as Google's wording, still written as upcoming when read on 16 December 2026 | 2.3 |
