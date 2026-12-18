# 12 — Playbooks

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (1 statement that said something was not known corrected from platform pages) · Corrected on: 2026-12-18 (2.7: the 20% budget rule is now given as the geo experiments page's rule, next to the page that says budget changes never trigger Learning; see 15, section 7) and 2026-12-17 (the order of 2.10 made the same as in 11 and 17; see 15, section 7)

**Where this sits:** This is the practical module. It takes the mechanisms explained in modules 00 to 11 and turns them into ordered recipes for the jobs you do most often in Google Ads.
**Read first:** [00 — Foundations](00-foundations.md), [01 — System model](01-system-model.md), [02 — Signals and conversion tracking](02-signals.md), [04 — Bidding and budget](04-bidding-budget.md)
**After this you can:**
- Check that an account, tag and feed are ready before any money is spent.
- Launch a Search lead, Performance Max shop, Demand Gen or App campaign in a sensible order.
- Connect lead outcomes from a CRM back to bidding.
- Leave a new campaign alone for the right amount of time, and plan for known events.
- Run a weekly review and a valid test, and work through a drop in results from the likeliest cause to the least likely.

## 1. The idea in plain words

Imagine you are about to open a shop and hire a very fast, very literal assistant to find customers for you. The assistant learns only from what you tell it. If you tell it nothing about who bought, it will happily spend your money and learn nothing. So the first job is never "start the ads". The first job is to check that the shop can see its own customers: the counting is switched on, the tag is on the right pages, and the product list or the app is connected.

Once that is done, each kind of campaign has its own order of steps. A lead campaign starts with deciding what a lead is and how it will be captured. A shop campaign starts with linking the product list, because a wrong link cannot be fixed later. An app campaign starts with the way installs and in-app actions will be reported back. In every case the steps come in a fixed order because each one depends on the one before it.

Then comes the part many beginners skip: waiting. The assistant needs time to learn, and each time you change something large it partly starts again. So the first weeks are mostly about restraint, planning for sales or holidays, and not reacting to early noise.

After that you settle into a routine. Once a week you look at the same things in the same order: is counting still working, is money being spent where you expect, what did people actually search, how are competitors behaving, what is Google suggesting. You write down what you changed. When you want to know whether a change really helps, you run a proper test instead of guessing. And when results drop, you check the cheap and likely causes first, such as broken counting or your own recent changes, before you blame the market.

A playbook does not replace understanding. It saves you from forgetting a step, and each step points to the module that explains why it works.

### Key terms used in this module

- [**playbook**](14-glossary.md#playbook): a ready-made recipe for one common job; each step says what to do, why, and which module explains the mechanism behind it. [I]
- [**readiness check**](14-glossary.md#readiness-check): the list of things that must be true before the first dollar is spent: the account measures the outcome you want, the tag fires on the right pages, and for shops and apps the feed or app measurement is connected. [I]
- [**conversion tracking**](14-glossary.md#conversion-tracking): the setup that records outcomes you care about (a purchase, a form, a call) and reports them back to the account. [M]
- [**Smart Bidding**](14-glossary.md#smart-bidding): bid strategies where Google's models set the bid for each auction, such as Target CPA, Target ROAS and Maximize conversions; it requires conversion tracking. [M]
- [**primary action**](14-glossary.md#primary-action): a conversion action included in the Conversions column and used for bidding when the campaign optimizes toward its goal; others appear only in All conv. [M]
- [**GCLID**](14-glossary.md#gclid): the Google click identifier that auto-tagging adds to the landing-page URL of each ad click, required for Google Ads website conversion tracking. [M]
- [**lead form asset**](14-glossary.md#lead-form-asset): a form that opens inside the Google ad, so the person never leaves Google. [M]
- [**match type**](14-glossary.md#match-type): the setting that controls how closely a search must relate to your keyword; broad is the default. [M]
- [**negative keyword**](14-glossary.md#negative-keyword): a term that tells Google not to show your ad for searches containing it. [M]
- [**responsive search ad (RSA)**](14-glossary.md#responsive-search-ad): an ad where you supply several headlines and descriptions and Google assembles the combinations. [M]
- [**Performance Max**](14-glossary.md#performance-max): a campaign type where you give goals, assets and a budget and Google's automation decides where ads show across its channels. [M]
- [**audience signal**](14-glossary.md#audience-signal): a hint about who is likely to convert; a starting point for the system, not a limit. [M]
- [**Lookalike segment**](14-glossary.md#lookalike-segment): a Demand Gen audience of people similar to a seed list such as your customers. [M]
- [**lead quality loop**](14-glossary.md#lead-quality-loop): capture the lead with an identifier, follow it in your CRM, upload the outcome to Google, and let bidding learn from outcomes instead of raw form fills. [I]
- [**learning period**](14-glossary.md#learning-period): the stretch after a campaign starts or changes significantly when automated bidding adjusts its models to incoming data. [M]
- [**search terms report**](14-glossary.md#search-terms-report): the report showing the exact words people searched when your ad showed. [M]
- [**optimization score**](14-glossary.md#optimization-score): a ranked list of recommendations from the Recommendations tab, each showing how much it could change the score. [M]
- [**weekly review**](14-glossary.md#weekly-review): a fixed routine run once a week in the same order, so changes are deliberate and comparable. [I]
- [**test**](14-glossary.md#experiment): a comparison of a change against a control, so you learn whether the change caused the result. [I]

## 2. Mechanics

### 2.1 Before spending: readiness checklist

#### What a playbook and a readiness check are
A [**playbook**](14-glossary.md#playbook) is a ready-made recipe for one common job (launching a campaign type, reviewing a week, finding why results dropped). Each step in this module says what to do, why, and which other module explains the mechanism behind it. A playbook does not replace understanding; it saves you from forgetting a step. A [**readiness check**](14-glossary.md#readiness-check) is the list of things that must already be true before the first dollar is spent: the account measures the outcome you want, the tag fires on the right pages, and (for shops and apps) the product feed or app measurement is connected. The reason it comes first: Google's bidding systems learn from the conversions they are told about, so a campaign started without correct measurement spends money while learning from nothing (see module 02, signals, and module 04, bidding and budget) [I].

#### Step 1: conversion tracking exists, at the right level
A **conversion action** is one outcome you tell Google Ads to count (a purchase, a form submission, a call). [**Conversion tracking**](14-glossary.md#conversion-tracking) is the setup that records those outcomes and reports them back to the account. It is not optional in practice. The platform's help pages say conversion tracking is mandatory for some campaign types, that Performance Max campaigns should use it, that [**Smart Bidding**](14-glossary.md#smart-bidding) (bid strategies where Google's models set the bid for each auction, such as Target CPA, Target ROAS and Maximize conversions) requires it to be enabled, and that value bidding (bidding on how much each conversion is worth) requires conversion tracking with conversion values [M]. Conversion tracking and offline conversion tracking together can help optimize the quality of conversions, not only their number [M].

The level matters. If you use a manager account (called an MCC, a "my client center": one login that oversees many client accounts), you can set conversion tracking at the manager level or at the child account level. Offline conversion tracking should be set up at the same level as the existing online conversion tracking, and mixed-level conversion tracking is not supported [M]. A mix breaks because conversions may be recorded in one place while the campaign reads from another [I].

#### Step 2: mark the right actions as primary
Each conversion action is either **primary** or **secondary**. A [**primary action**](14-glossary.md#primary-action) is included in the Conversions column and used for bidding when the campaign optimizes toward the goal that action belongs to [M]. When the campaign does not optimize toward that goal, the primary action is not used for optimization and appears only in the All conv. (all conversions) column [M]. A conversion action must be marked primary to be included in Conversions reporting and used for bidding [M]. Defaults can surprise you: YouTube channel subscriptions default to Primary action, and the YouTube follow-on views setting must be set to Primary action if you want to optimize for it [M].

Common mistake: marking every action primary. The bidding system then treats a newsletter sign-up as equal to a sale. Which actions to mark primary is a decision about what the business pays for; module 10 (measurement) covers how to choose [I].

#### Step 3: the tag fires on every page that matters
The **Google tag** is a snippet of code on your site that sends events (page views, purchases, form submits) to Google products. **Google Tag Manager (GTM)** is a separate tool that holds and fires tags for you. Two tools check them.

**Tag coverage summary.** It lists the pages where your Google tag was found and also lists pages where other tags are found [M]. It can include up to 10,000 pages [M]. Pages with no tagging signals for 60 days are removed from it automatically [M]. After you install the Google tag or a GTM container, it can take up to 24 hours to update [M]. To add pages, enter URLs one per line and click Add; the Overwrite option replaces all URLs in the summary with the contents of an uploaded CSV file [M]. To skip a page, hover over its row and click Ignore; ignored pages do not appear in Tag diagnostics [M]. In GTM, open Admin at the top of the Google tag and find Tag coverage under Tools [M].

**Tag Diagnostics.** It monitors tag activity in real time across the top domain and the subdomains where the Google tag or GTM snippet is installed [M]. To open it, go to the Google tag settings and, under Your Google tag in the Tag quality section, select View diagnostics [M]. You choose which domains send you alerts and can stop monitoring irrelevant ones and re-enable them later [M]. It reports a critical issue named "Tag found too low on page" when the tag sits too low in the page code [M]. Tag Assistant and Tag Diagnostics both warn when an event is sent to a Google product without the matching destination tag or Google tag firing first [M]. The help pages describe the quality ratings in two ways: one page lists four (excellent, good, needs attention, urgent), another lists five by adding "no recent data" [M]. With very low traffic or few conversions, tracking alerts can be false positives [M].

Practical order: install the tag, wait up to 24 hours, open the coverage summary, confirm your checkout, thank-you and form pages are listed, then open Diagnostics and clear anything rated urgent [I].

Sources: F1–F7, F8–F19, F23–F25, F27, F35, F36, F39, F40, F44, F45, F478, F2–F5

#### Step 4: the click identifier and enhanced conversions
**Auto-tagging** is an account setting that appends a unique code to the landing-page URL of each ad click. That code is the [**GCLID**](14-glossary.md#gclid) (Google click identifier). The GCLID is required for Google Ads website conversion tracking [M]. Without it Google cannot tie a later conversion back to the click that caused it (module 02 explains the signal chain) [I].

**Enhanced conversions** add a second matching path. With enhanced conversions for web, first-party customer data (email, name, home address or phone number) is captured by your conversion tag, so conversions can still be matched when the click identifier is missing [M]. Facts to know before enabling it:
- It supplements your existing conversion tags; it does not replace them [M].
- Enabling it requires confirming compliance with Google Ads policies and that the Data Processing Terms apply, and accepting the customer data terms in account settings [M].
- There are three setup routes: Google Tag Manager, the Google tag, or the Google Ads API [M]. Before using EC Assist (a guided setup helper), enhanced conversions for web must already be set up with GTM or the Google tag [M].
- Its diagnostics report appears about 72 hours after implementation on one help page and about 48 hours on another; plan for the longer one [M][I].
- If a conversion lacks enhanced data, one documented cause is that the enhanced conversions parameter was not sent when the conversion tag fired [M].
- To turn it off account-wide, clear the checkbox in the Enhanced conversions for web panel and save [M].
- From April 2026, enhanced conversions for web and for leads are one combined setting [M]. Conversion actions that use only enhanced conversions for web are not yet part of the initial rollout of the "uplift" card, which compares your setup with a standard website tag [M].

Sources: F20–F22, F26, F29–F34, F42, F43, F47, F276

#### Step 5: feed and app prerequisites
- **Shop:** Merchant Center feeds are used by retailers and require Google Merchant Center [M]. Section 2.3 gives the full setup.
- **App:** conversion tracking must be enabled before the App campaign conversion flow is set up [M]. In the App advertising hub, the Conversion tracking setup section is where you start [M]. Web to app first-conversion reporting requires bidding on at least one in-app event marked primary [M]. During onboarding you can opt out of conversion tracking by selecting Remove in the Conversion tracking box; do not do this for a campaign you want to optimize [M][I]. Section 2.5 gives the full setup.
- **Phone calls:** a video claim about call conversions is listed in the Hypotheses part at the end of this file.

#### The checklist in one table
| Check | Why it matters | Done when | Module |
|---|---|---|---|
| Conversion tracking on, same level as offline | Smart Bidding and value bidding need it [M] | At least one primary action records test conversions | 02, 10 |
| Primary vs secondary set | Only primary actions drive bidding [M] | Each action's role matches a business outcome | 10 |
| Google tag on key pages | Missing tag means missing conversions [M] | Coverage summary lists them, Diagnostics not urgent | 02 |
| Auto-tagging on | GCLID needed for website conversions [M] | URLs carry the identifier | 02 |
| Enhanced conversions decided | Recovers matches when click ID is missing [M] | Terms accepted, diagnostics clean after 48 to 72 hours | 02, 13 |
| Feed or app measurement connected | Shop and app campaign types depend on it [M] | Merchant Center linked, or Firebase or attribution partner live | 07, 09 |

Sources: F2, F5, F19, F27, F44, F47, F48, F37, F41, F46

### 2.2 Launch a Search lead campaign

A Search lead campaign shows text ads when someone searches, and counts a lead (a form submission, a call or a lead form) as the conversion. Prerequisites: everything in 2.1. Structure and keyword logic come from module 03 (campaign structure); lead handling from module 08 (leads).

#### Step 1: decide what a lead is, and how it will be captured
You have two capture routes. A landing-page form on your own site is measured through your conversion tag. A [**lead form asset**](14-glossary.md#lead-form-asset) is a form that opens inside the Google ad, so the person never leaves Google. Rules for lead form assets:
- Only one lead form asset can be added at the account level; it can be attached at account level for Search or Performance Max campaigns [M].
- To show only the lead form (no website visit), add the lead form asset at campaign or account level [M].
- Email notification for each lead is set by entering addresses in the Notifications section while setting up the asset [M].
- Lead form audiences need a campaign with a lead form asset to exist first [M].
- Lead form assets must be removed before a campaign can be migrated [M].
- To edit a saved asset, open the Assets page, hover over it and click the pencil icon [M]. Whether the form questions can be changed after saving is not stated on any platform page found; see Hypotheses.

To improve lead quality at capture, the help pages suggest qualifying questions, reCAPTCHA (a bot check) on the landing page or forms, and server-side validation (checking submissions on your own server before accepting them) [M].

#### Step 2: build keywords and match types
A **keyword** is the word or phrase you want ads to show for. A [**match type**](14-glossary.md#match-type) controls how closely a search must relate to the keyword. Broad match is the default: if you choose none, a keyword defaults to broad match, because it is the most comprehensive [M]. The platform says 62% of advertisers using Smart Bidding use broad match as their primary match type, and that you do not need to split keywords by match type to improve Smart Bidding [M]. Why: Smart Bidding sets the bid per auction using signals about the individual search, so separate buckets per match type add little [I]. The mechanism is in module 04.

Editing rules that trip people up:
- The keyword text and match type of an existing keyword cannot be edited in a bulk upload [M].
- You can edit match type of existing keywords to broad, phrase, exact or negative [M].
- Bulk edit can change bid strategy, bid, budget or match type across all selected items [M].
- In Google Ads Editor, the Fix prompt converts selected BMM (broad match modifier) keywords to any match type [M].
- Terms matched to Dynamic Search Ads or Shopping targets show no keyword and show Exact as the match type [M]. The AI Max filter in the search terms report may show lower numbers for AI Max when filtered by match type [M].

#### Step 3: add negative keywords
A [**negative keyword**](14-glossary.md#negative-keyword) tells Google not to show your ad for searches containing that term, which filters out irrelevant searches [M]. In Search campaigns you choose a negative's match type with symbols; in Display and Video campaigns every negative is broad and cannot be changed [M]. Where to find them:
- Account level: Settings, then Account Settings, then Negative Keywords; each can be set to broad, phrase or exact with the Match type column, and filtered by text or match type with Add Filter [M].
- Campaign level: Keywords in the page menu, then Negative keywords [M].
- Lists: enter one negative per line [M]. A campaign can have at most 10,000 negative keywords [M].
- To change a negative's match type, use the drop-down in the edit view [M].

A lead campaign starts with a negative list built from obvious non-buyers (jobs, free, DIY, for example) and grows from the search terms report each week (section 2.8) [I].

#### Step 4: build the responsive search ad
A [**responsive search ad (RSA)**](14-glossary.md#responsive-search-ad) is an ad where you supply several headlines and descriptions and Google assembles combinations. Facts:
- Every ad group should have at least one RSA [M]. One page says an RSA is required only when text ads are selected for the ad group (this matters for some travel formats) [M].
- An RSA will not serve if its ad group has no keywords [M].
- Headlines and descriptions can appear in any order unless you pin them to positions [M].
- Each RSA should have its own unique, relevant final URL [M]. A new RSA has its asset fields pre-filled from the URL of another RSA in the same ad group or campaign [M].
- A text disclaimer can be added only after the RSA exists, not during campaign creation [M].
- Reports (combinations report, asset report, search terms insights) need an existing RSA; for search terms insights open the RSA and click View asset details at the bottom [M].
- Adding at least 2 images to an RSA helps call assets perform [M].
- An ad variation (a test of ad text, section 2.9) must use the RSA ad type [M].

#### Step 5: launch checklist and what to expect
1. Conversion tracking recorded a test lead (2.1).
2. Broad or mixed keywords, plus a starter negative list.
3. One RSA per ad group with a unique final URL.
4. Lead form asset (if used) has notification emails set.
5. Bid strategy chosen from module 04, then follow 2.7 (do not touch for two weeks).

Sources: F55, F56, F57, F59, F60, F62, F63, F65–F68, F69–F72, F73, F75, F76, F78–F85, F87, F90–F99, F52, F54, F260, F64

### 2.3 Launch Performance Max for a shop

[**Performance Max**](14-glossary.md#performance-max) (PMax) is a campaign type where you give Google goals, assets and a budget, and its automation decides where ads show across Google's channels. Here "shop" means a retailer selling products listed in a product feed. The mechanisms live in module 07 (catalog and commerce), module 04 (bidding and budget) and module 05 (audiences).

#### Step 1: link Merchant Center before you create the campaign
**Google Merchant Center** is the tool where you upload your product data (the **feed**: one row per product with title, price, image, availability). Shopping ads need product information set up in Merchant Center and a Performance Max or Shopping campaign in Google Ads [M]. Shopping and Performance Max with a feed require a Merchant Center account and a Google Ads account, linked together [M]. The Google Ads account must be linked to Merchant Center before you create the campaign, and the Merchant Center account cannot be changed after the campaign is created [M]. So check that the right Merchant Center account is linked before you click create; a mistake here means building a new campaign [I].

Other points:
- Performance Max campaigns should have products added to the linked feed for Shopping ads; a campaign can be built from your Merchant Center products, and retailers attach a feed to serve Shopping ads [M].
- Product issues appear for Performance Max only when a Merchant Center account is linked to the campaign [M]. Check them before launch.
- A feed can be linked to an account that runs no Shopping or Performance Max ads [M].
- Shop platforms add conditions. For GoDaddy, you connect your Marketplaces to Merchant Center and to Google Ads first; for Loja Integrada, the business must comply with Merchant Center guidelines before activation [M].
- When a local inventory feed exists in Merchant Center, local inventory ads serve by default in Shopping, Performance Max and Demand Gen campaigns [M].
- Performance Max campaigns are measured through a Merchant Center product feed [M].

#### Step 2: assets
An **asset** is one creative piece: an image, headline, logo or video. Assets are grouped into an **asset group**. With a feed, the feed supplies material: a video may be generated from Merchant Center text and images, using feed product images as inputs [M]. A Performance Max campaign can include only up to 20 images, which may limit imports from Merchant Center [M]. Page feeds cannot be used in Performance Max campaigns that have Merchant Center attached [M]. Performance Max and Demand Gen campaigns with a feed are eligible for Shorts image ads [M]. Module 06 (creative) covers asset quality.

Copying an asset group linked to Merchant Center does not copy its listing groups (the product subsets in the group), so rebuild them [M]. Performance Max campaigns with value-based bidding (Target ROAS or Maximize conversion value) are not eligible to be copied through pre-fill [M].

#### Step 3: choose the target and bid strategy
**Target ROAS** (return on ad spend) is a bid strategy that aims for a stated amount of conversion value per unit of cost. Formula: ROAS = conversion value / cost. Worked example: a campaign spends 2,000 USD and records 10,000 USD of purchase value, so ROAS = 10,000 / 2,000 = 5.0, which is 500% [I]. A target ROAS of 500% asks the system to keep roughly that ratio. **Maximize conversion value** instead spends the budget to get as much value as possible, with no ratio set.

Facts to use:
- Performance Max optimizes across the whole campaign toward goals such as Target ROAS, and measures targets across the whole campaign, not per channel [M]. Do not set expectations per channel [I].
- The Average target ROAS column is supported only for Performance Max, Search and Shopping campaigns [M].
- Retailers using Performance Max in beta countries are advised to set a target ROAS value to keep performance consistent while traffic ramps up [M].
- For advertisers with store visits, Target ROAS is the recommended Performance Max bid strategy; with local actions, Target ROAS or Maximize conversion value is recommended [M].
- Performance Max supports bid strategies with campaign total budgets [M].
- The Value-Based Bidding lever (an optimization-score recommendation) applies to Search and Performance Max using Maximize conversions or Target CPA, except retail Performance Max with a feed [M].
- Conversion value rules (adjustments applied to conversion values) also feed Target ROAS, Maximize conversion value and Performance Max [M]. Value bidding needs conversion values (2.1) [M].

#### Step 4: exploration
**Smart Bidding Exploration** is a setting that lets the system test traffic it would not normally bid on. Search, Shopping and Performance Max campaigns are eligible [M]. Without a feed, Performance Max gets exploration on Search traffic only; with a feed, one toggle turns it on for both Search and Shopping traffic [M]. For standard Shopping and retail Performance Max with a feed, exploration must be managed in Google Ads, not Search Ads 360 [M].

#### Step 5: audience signals
An [**audience signal**](14-glossary.md#audience-signal) is a hint about who is likely to convert. It gives the system a starting point and is not a limit. Consented first-party data from previous purchasers, shared via Customer Match, is the most valuable signal [M]. A saved audience you choose appears under Audience signal in campaign setup [M]. Ads may serve to people outside the signal if Google's AI predicts it will help reach the goal [M]. For hotels, Google AI automatically selects a travel-specific signal for each new asset group [M].

#### Step 6: overlap with Standard Shopping
Google allows Standard Shopping and Performance Max on the same products, and Ad Rank (the auction score that decides which ad serves) decides which one serves, but Google advises avoiding overlap [M]. Practitioner views on how to run both are in the Hypotheses part below.

#### Other facts
Uplift experiments work with Performance Max campaigns not linked to Merchant Center, and A/B experiments can compare them with Shopping campaigns [M]. Local customer optimization cannot be used with online goals or with Performance Max using Merchant Center products [M]. Customer retention for loyalty members works with Performance Max with a linked Merchant Center and with Shopping [M]. Vehicle data sources can be uploaded to Merchant Center after enabling and used in Performance Max or Standard Shopping [M]. Performance Max for store goals optimizes only to offline conversions [M].

Sources: F19, F101, F102, F103, F104, F105, F107, F110–F115, F117, F118, F119, F120, F121, F122, F123, F124, F125, F126, F127, F128, F129, F130, F131–F139, F141, F143, F145, F148, F297

### 2.4 Launch Demand Gen

**Demand Gen** is a Google Ads campaign type that runs image and video ads, including on the YouTube Home and Watch Next feeds [M]. Google suggests running it to capture even more conversions [M]. Audience logic is in module 05, creative in module 06.

#### Step 1: assets and requirements
- A business logo is required [M].
- Assets that do not meet Demand Gen ad requirements will not run until they are fixed [M].
- Video ads can run without sound, so design the video to be understood muted [M][I].
- Video enhancements apply to Video and Demand Gen campaigns [M].
- Sitelink extensions and promotion assets are supported [M].
- The Demand Gen guidance panel checks up to 6 core categories, based on the campaign objective and attached feeds [M].

#### Step 2: channels, frequency, bidding, reporting
You can set Google channels and Google Display Network priorities, but Demand Gen supports channel prioritization and not budget allocation [M]. Channel reporting is available for every Demand Gen campaign [M]. Frequency capping (limiting how often one person sees the ad) is not supported [M]. Per-action (CPA) bidding applies to Demand Gen and video-only Demand Gen [M]. A Bid Simulator exists for Demand Gen and works only for Demand Gen [M]. Use Reach Planner, not Performance Planner, to forecast new Demand Gen campaigns [M].

#### Step 3: Lookalike segments
A **seed list** is an existing audience list, for example your customers. A [**Lookalike segment**](14-glossary.md#lookalike-segment) finds people similar to the seed.
- Reach options: narrow aims to populate with 2.5% of users in the ad's target location, balanced 5%, broad 10% [M]. Example: in a location with 4,000,000 users, narrow aims for about 100,000, balanced about 200,000, broad about 400,000 [I].
- A segment can be created from up to 10 existing audience lists, and everyone in the seed lists is automatically excluded [M].
- Create a separate ad group for each Lookalike segment [M].
- The segment must be created during Demand Gen campaign creation, in the audience section of the ad group settings page. In Audience Manager you can view but not delete or edit it [M]. Insights are in Audience manager under Your data segments [M]. It is reported like other audience segments [M].
- New or updated audience lists may take 24 to 72 hours before audience size is accurate [M]. A failed seed list requirement can take up to 3 days to show on the segment and stop its targeting [M].
- Do not combine New Customer Acquisition goals with Lookalike segments in one campaign; layering them can sharply reduce reach [M].
- In sensitive categories, avoid first-party data, custom segments and Lookalike segments, because personalized advertising policies restrict them [M]. Module 13 covers policy.
- The default is changing to **suggestion mode**, where the segment guides targeting instead of strictly limiting it. Lookalikes on Demand Gen default to suggestion mode unless the ad group opted out; opting out keeps the original behaviour as a Targeting Constraint [M]. With Lookalike segments, Audience expansion does not effectively broaden reach, whether enabled or not [M].
- The help pages differ on where Lookalikes work: several say only Demand Gen, while two say Demand Gen and Video brand campaigns. For Video brand campaigns Google recommends disabling Audience expansion [M].

#### Step 4: measurement and testing
When Demand Gen is viewed in isolation, credit goes to the last click first, then the last engaged view, then the last view [M]. Experiments can only use Demand Gen campaigns for this type, A/B testing through Demand Gen experiments is supported, and Conversion Lift measurement is supported (see 2.9) [M]. Brand Lift measurement is not supported for the Google Display Network in Demand Gen [M].

Sources: F121, F139, F151–F158, F160–F174, F176–F182, F185, F187–F192, F195–F198, F200, F175, F183, F193

### 2.5 Launch an App campaign

An **App campaign** promotes a mobile app. There are three types: App Campaign for Installs (ACi), App Campaign for Engagement (ACe, which targets people who already have the app) and App Campaign for Pre-registration (ACpre), which is Android-only [M]. The setup is mostly measurement: Google must be told when installs and in-app events happen. Measurement is covered in module 09 (app) and module 10.

#### Step 1: choose the measurement route
Campaigns must track conversions with **Firebase** (Google's app development platform; its analytics product is Google Analytics for Firebase) or a supported **App Attribution Partner (AAP)**, a third-party measurement company approved by Google [M]. An integration with Google Analytics for Firebase or a Mobile Measurement Partner is needed to measure App campaign performance [M]. Rules by route:
- Target ROAS bidding within app campaigns is available only through Firebase, and requires the Google Analytics for Firebase SDK (a software development kit: library code inside the app) [M]. Account-level tROAS on web campaigns can include non-Firebase AAP app conversion events [M].
- Google Ads automatically creates and enables app conversion actions when it receives data from a third-party AAP [M]. The automatic conversion action update applies only to AAP conversions sent through ACAPI, not to Firebase conversions [M].
- Advertisers already using a Google-approved AAP should use GA4 as a complementary measurement solution [M].
- Installs from app stores other than Google Play are recommended to be tracked with Firebase [M].
- Web to App Connect requires a native app tracking SDK such as Firebase or a listed AAP [M].

#### Step 2: install and link Firebase
1. The Firebase SDK must be implemented and updated; version 6.32.2 or newer is required [M]. For Android, remove all firebase-core dependencies and use firebase-analytics version 17.2.0 or newer in build.gradle [M].
2. For Android, add Firebase to the project and enable Google Analytics in the Firebase project [M].
3. To link a Firebase project, the Google account must be an owner of that project [M]. When connecting a product in Data manager, choose Google Analytics or Firebase as the data source [M]. Firebase links migrate automatically when a Firebase project is upgraded to a GA4 property [M].
4. When importing GA4 conversions, choose App (Firebase) or Web from the dropdown [M].
5. Link effects to know: Firebase audience segments cannot be used in Google Ads unless the accounts are linked; segments created in Firebase are managed by Firebase; and unlinking stops ad groups that target Firebase segments [M]. Manager accounts with Firebase data access can share it with managed accounts [M]. Linking sorts Firebase users into four virtual users by highest permission, and the assignment persists until the link is deleted [M]. For remarketing with Firebase, conversion event data must be shared from both Firebase and Google Ads [M].

#### Step 3: iOS measurement
SKAdNetwork is Apple's privacy-preserving install attribution; a conversion value schema (a mapping from user actions to a coded number) can be set up in Google Analytics 4, through a Google-approved AAP, or directly in the Google Ads API [M]. On-device measurement is not compatible with Firebase audience-triggered events [M]. If you use a server-to-server integration, you must pass the on-device measurement info string to your AAP [M]. For iOS traffic, expect reported offline conversions imported from clicks to decrease for impacted traffic (section 2.6) [M].

#### Step 4: deep links
A **deep link** opens a specific screen inside the app instead of the app's front page. A **deferred deep link** does this even if the app had to be installed first. Deferred deep linking must be enabled in the measurement SDK (Google Analytics for Firebase or a supported AAP) [M]. A deep link only works with a valid app ID [M]. Firebase Dynamic Links are not supported as the primary deep link in Google Ads [M]. To set an ad group deferred deep link, enter the in-app page URL in the App URL field under Advanced options of the App campaign assets; its performance is reported as an asset with impressions and clicks [M]. Test with the Deep link validator, which can check a Custom Scheme for Android or one specific deep link for Android or iOS; the validator and the Deep link impact calculator are separate tabs in the App advertising hub [M]. One app deep link click in the past 28 days counts as qualifying app activity [M].

#### Step 5: engagement campaigns and exclusions
An App campaign for engagement requires a defined audience, deep links, audience lists, mobile app conversion tracking and conversions from Firebase or an AAP; the campaign must exist before its settings can be changed [M]. For installs campaigns, supported audience exclusion lists include AAP and Firebase rule-based segments, plus Device ID and Contact Info Customer Match lists, and bidding on Firebase is no longer required to use audience exclusions [M]. A Hotel Center feed in an App campaign needs an active Hotel Center account and an active App campaign for installs [M]. The App campaign Bid Simulator works only for App campaigns [M]. For short-term offers the Google playbook suggests a dedicated ad group with a generous daily budget and tCPI or tCPA bidding (target cost per install or per action), plus a temporary seasonality adjustment (2.7) [M].

Sources: F201–F205, F206–F208, F209–F215, F216–F220, F221–F234, F235–F250, F251, F301

### 2.6 Lead quality loop

A lead is only worth what it later becomes. The [**lead quality loop**](14-glossary.md#lead-quality-loop) is the cycle of: capture the lead with an identifier, follow it in your CRM (customer relationship management system, your record of leads, sales stages and revenue), upload the outcome (qualified, sale, value) back to Google, and let bidding learn from outcomes instead of raw form fills. The mechanism is in module 08 (leads) and module 10. Why it matters: Google's models can only favour the kind of lead they are told is good (module 04) [I].

#### Step 1: pick the method
Offline conversions can be shared through enhanced conversions for leads, enhanced conversions, or offline conversion imports [M].
- **GCLID-based offline conversion import (OCI):** you store the GCLID with the lead and later upload that GCLID with the outcome. Auto-tagging must be enabled first, the backend must store the GCLID with the prospect's information, and any system between the web form and your CRM must pass it through [M]. Offline imports through the legacy API match only to GCLID clicks and do not support matching on personal data [M].
- **Enhanced conversions for leads:** hashed customer data (email, phone) is matched to the same data on the website to attribute offline conversions to the campaign [M]. It does not require changing lead forms or CRM systems to store the GCLID [M] and is the recommended measure for offline conversions from a website lead or visitor [M]. For Salesforce it needs at least one of GCLID, email or phone numbers in the connection [M].
- Pick one per action: you can use either enhanced conversions for leads or regular GCLID import, not both in one action [M]. A GCLID-only template used while enhanced conversions for leads is active can cause upload errors; teams uploading only GCLID conversions should consider turning enhanced conversions for leads off [M]. Existing offline conversion users can upgrade to enhanced conversions for leads to import user-provided data alongside the GCLID [M]. If matching issues occur, try uploading only hashed user-provided data without the GCLID [M].

#### Step 2: set up capture
1. Turn on auto-tagging [M].
2. For enhanced conversions for leads: in Conversions, Settings, expand the Enhanced conversions for leads section and tick the box to turn it on; configuration is 2 steps [M]. Data Manager is Google's fastest and easiest way to set up or upgrade [M]. It accepts only Google Ads Data Manager files [M]. Its diagnostic flags when under 1% of offline imports carry personal data without a GCLID, which suggests non-GCLID conversions are being filtered out [M].
3. For Salesforce with GCLID: create a custom field (API name GCLID__c) on both the lead and the opportunity objects, and map the lead field to the opportunity field so the GCLID carries over when a lead converts [M]. In the legacy integration, Google Ads pulls data only for leads and opportunities that have a value in the GCLID field [M].
4. Transaction IDs can track both online and offline conversions; offline conversions without an order ID can be adjusted using the GCLID and conversion time [M].

#### Step 3: upload on time, through the right door
Google Ads keeps a GCLID for 90 days only, and offline conversions uploaded more than 90 days after the associated last click are not imported [M]. Standard reporting and Smart Bidding record uploaded conversions within the action's configured window, up to 90 days for GCLID [M]. Worked example: a click on 1 March can have a conversion imported until about 30 May (1 March plus 90 days) [I]. So if your sales cycle runs longer than about three months, the later sales cannot be matched by GCLID, and you need the leads-based method or shorter proxy stages (such as "qualified") [I].

As of December 2026, since June 15, 2026, offline conversion import and enhanced conversions for leads uploads run through the Data Manager API and are blocked in the Google Ads API; developer tokens with no requests from January to June 2026 get no legacy access [M]. To avoid interruption, use the Data Manager API for current and future uploads [M].

#### Step 4: close the loop in bidding
Once outcomes flow back, mark the qualified-lead or sale action primary (2.1) and use it for bidding; upload a value for each outcome so that bidding can favour higher-value leads (an account example is in the Evidence part) [I]. Channel-level conversions per store cannot be seen; offline conversions for each store are summed into the total conversion column [M]. Performance Max for store goals optimizes only to offline conversions [M]. VTC (view-through conversion) optimization does not currently support offline conversions, store visits or OCI [M]. If a booking happens on a partner site or needs post-booking steps, you can upload offline conversions with Conversion Import when using ECPC or Target ROAS [M].

#### Calls and spam
Call recordings are used to evaluate lead quality, monitor spam and fraud, and improve reporting accuracy; if recording is off, AI cannot judge lead quality and conversions fall back to call duration [M]. Google assesses lead quality continuously over a 30-day period [M]. Manual lead disputes are no longer supported for pay-per-lead campaigns [M].

Sources: F251–F296, F298, F270, F271, F274, F275, F297, F268, F267

### 2.7 The first weeks

The goal of the first weeks is to let the bidding system gather data, and to avoid changes that reset it. Mechanism: module 04 (bidding and budget) and module 11 (diagnostics).

#### What the learning period is
A [**learning period**](14-glossary.md#learning-period) is the stretch after a campaign starts, or after a significant change, when automated bidding adjusts its models to the data coming in. Maximize conversions and Target CPA need one after campaign changes [M], and all Maximize conversions strategies have one while models adjust to accumulating data [M]. Brand campaigns such as Video Reach and Video View have none [M]. Smart Bidding Exploration has no learning period, but bidding may take time to learn valuable traffic sources because of conversion delay [M]. Campaigns with total budgets need no new learning period when account goal settings are used [M].

How long:
- The bid strategy status "Learning" never lasts more than 7 days [M]. Find it under Bid strategies in the Tools menu [M].
- A new campaign needs about 50 or more conversions to get through its initial learning period [M].
- Google's guidance still says to leave the campaign unchanged for at least 2 weeks during the initial learning period [M]. The two do not conflict: the status label measures one thing (models are catching up), and the two-week rule is a safety margin for data to settle [I].
- A shorter conversion window shows results faster but misses part of the conversion impact [M].
- Enhanced conversion data is included in reporting only after the conversion action's learning period ends [M].
- Evaluate omnichannel performance over at least 4 to 6 conversion cycles after the learning period ends [M]. A conversion cycle is the typical time from click to conversion [I].

#### Do not touch
During the learning period avoid changes to conversion settings, high-performing assets, bids, optimization goals, location targeting and app events, and avoid major geographic targeting changes [M]. Do not make any changes to a Smart Bidding campaign during its initial learning period [M]. A page on Performance Max campaigns (answer 11385582, read 2026-12-05) advises avoiding frequent changes to budget, bid strategy or campaign status in a new campaign's first weeks, because they can restart learning (see 2.10) [M]. It speaks of Performance Max, not of the Learning status label, so it does not settle the disagreement below [I]. The geo experiments setup page (answer 18073432, read 2026-12-18, no date shown) says any budget change over 20% needs a new learning period and bid modifiers under 20% can be applied without a severe reset, but it says this for the campaigns of a geo experiment [M]. The Smart Bidding learning page (answer 13020501, read 2026-12-05, no date shown) says budget changes never trigger the Learning status [M] (see 01, 2.5). None of the pages read says which applies to an ordinary campaign, so move budgets in small steps and wait before the next one [I]. A page on App campaigns' Maximize conversions strategies (answer 16550675) says significant budget changes may adjust the learning period and delay full budget use [M]. Duplicating a campaign starts a new learning period, because the copy has no history while the original keeps its own [M]. Experiment note: for a recently created experiment, check whether bid strategy status is Learning [M].

Example: a campaign at 100 USD per day moved to 130 USD per day is a 30% rise, over the 20% line of the experiment page, so it may start a new learning period; moving to 115 USD (15%) stays under it [I].

#### What to watch
Bid strategy status "Limited" means the set daily budget may limit the strategy; it is caused by one of 4 factors [M]. New campaigns need a fair wait before judging performance, because the ad is being optimized [M]. Before primetime events, run an evergreen ad on a lower budget so the campaign passes learning [M].

#### Planned events: seasonality adjustments and data exclusions
A **seasonality adjustment** tells Smart Bidding a short, known change in conversion rates is coming (a holiday, a sale), so bids move for the event. It can be applied when you expect a significant change in conversion rates [M]. Create it for an ad group at least 2 business days before the promotion starts [M]. No negative adjustment is needed after the promotion ends [M]. Its scope can be all campaign types or selected types, and client accounts added to a manager account after an adjustment is applied do not inherit it [M].

A **data exclusion** tells Smart Bidding to ignore a period of bad data, such as a tracking outage. It can target individual campaigns or the whole account, and start and end times use the account's time zone [M]. A set exclusion for future dates typically takes effect within one day [M]. Backfilling for reporting after an exclusion is possible only at least 5 days after it was applied, and the exclusion must not be removed afterwards [M]. After a temporary bid drop from an exclusion, readjust Target ROAS to prevent overspend [M]. During a conversion outage with an exclusion you may turn off Smart Bidding Exploration until performance stabilizes [M].

Sources: F301–F311, F312–F338, F339–F343, F485

### 2.8 Weekly review

A [**weekly review**](14-glossary.md#weekly-review) is a fixed routine you run once a week, always in the same order, so changes are deliberate and comparable. A week is long enough for new data and short enough to catch problems; but do not act on first-two-week data in a new campaign (2.7) [I]. Each step names the report and what the number means.

#### Step 1: confirm measurement is alive
Add the All conversions column and compare with Conversions if numbers look wrong (2.10) [M]. Check Tag Diagnostics (2.1). Reason: every later conclusion depends on conversions being counted [I].

#### Step 2: spend, budget and bid status
- Budget report: only for campaigns with average daily budgets, the campaign's date range must include the current month, and ad schedules are not reflected in its forecast [M].
- Bid strategy status: Limited means the budget may be holding the strategy back (2.7) [M].

#### Step 3: search terms
The [**search terms report**](14-glossary.md#search-terms-report) shows the exact words people searched when your ad showed [M]. It is under Insights and reports in the Campaign menu [M]. Use it to add negatives (2.2). For Performance Max, data is available only from March 2023 onward, and store visits and store sales conversions are not shown [M]. DSA data is in the DSA search terms report [M]. The AI Max search terms report highlights extra reach from Final URL expansion [M]. For Performance Max the Insights page is refreshed daily and is recommended for reviewing performance [M].

#### Step 4: competition
**Auction insights** compare you with others in the same auctions. It is available for Search, Shopping and Performance Max; it shows nothing when your impression share is below 10%, and appears only for campaigns, keywords and ad groups with enough activity [M]. Search provides six statistics (impression share, overlap rate, outranking share, position above rate, top of page rate, absolute top of page rate); Shopping provides three (impression share, overlap rate, outranking share) [M]. **Impression share** is the share of eligible impressions you received. Example: 6,000 impressions at 40% impression share means about 15,000 were eligible (6,000 / 0.40) [I]; that estimate fails below 10%, where the share is not shown [M]. Competitive metrics typically update once a day and search click share has a 3-day delay [M]. Auction insights and Performance Planner are not available for Search campaigns for travel [M]. For ad group and keyword impression share, enable the Impression share column [M]. Target impression share counts only the Google Search Network, excluding Search Partners [M].

#### Step 5: recommendations and optimization score
The [**optimization score**](14-glossary.md#optimization-score) lists recommendations you can apply from the Recommendations tab, ranked by potential impact using historical performance, auction simulations and Google AI [M]. Each recommendation shows how much it could change the score [M]. It is shown at campaign, account and manager level and recalculated in real time [M]. Applying or dismissing a recommendation changes the account score [M]; applying all recommendations of a type with a 7 percent uplift raises the account score by 7 percent [M]. Account Optimization Headroom is the percentage still possible toward 100% [M]. Brand recommendations are not currently scored and are under Recommendations in the Campaign menu [M]. The manager account Recommendations page shows all managed accounts [M]. In the mobile app, it is on the Recommendations page in the bottom navigation bar [M]. A high score is not the goal: review each recommendation against your goal before applying (module 11) [I].

#### Step 6: write down
Record what you changed and why, so next week's review can separate your changes from outside effects [I].

Sources: F351–F398, F456

### 2.9 Testing

A [**test**](14-glossary.md#experiment) compares a change against a control, so you learn whether the change caused the result. Design rules: change one thing, run long enough, and do not judge during learning [I].

#### Pick the test type
| Test | What it compares | Key rules |
|---|---|---|
| Campaign experiment | Original campaign vs a copy with one change | Convert a draft to an experiment; one campaign experiment at a time per campaign; ending stops it by end of that day [M] |
| Custom experiment | Treatment arm vs control, can span campaigns | Up to 100 original campaigns in a multi-campaign experiment, each with its own sync rules; Consent Mode must be active for EEA traffic; deprecated ad types cannot be created [M] |
| Ad variation | Modified ad text vs original | Applies to all campaigns or one; split by cookie; see below [M] |
| Conversion Lift | Incremental conversions with and without ads | Needs an account representative; see below [M] |
| Video Testing | Video ads vs video ads | ACi only; see below [M] |
| Value-based bidding test | Value bidding vs current | You can launch immediately or test first with a small campaign experiment [M] |

Other facts: Sitelink text can be tested with different versions [M]. Retail Performance Max with brand guidelines enabled is currently incompatible with the Assets for retail experiment type [M]. Campaigns using a shared budget, portfolio bid strategy or campaign experiment are not eligible for the Value-Based Bidding or Performance Max Ad Strength levers [M]. Experiments can only use Demand Gen campaigns (for that type) and support A/B testing [M].

#### Timing
Allow 7-14 days for the treatment arm of a custom experiment to stabilize [M]. Exclude the learning period from the final analysis; duplicating a campaign starts one, and heavy-up tests have a typical learning period of 4-5 days that must fall fully inside the test period [M]. Duplicates start learning because they have no history [M].

#### Ad variations step by step
1. Choose the setup route (there are two) and whether it applies to all campaigns or one [M].
2. Define the change with find-and-replace; rules are case sensitive [M]. Example: replacing "Buy" does not change "buy" [I].
3. Pick a start date; it starts automatically on that date [M].
4. The ad variation and original ads are split by assigning cookies, so a user may see only one version [M].
5. After creation you can edit only name, start and end dates; others need a new variation. A started variation's start date, and an ended, expired or applied one's end date, cannot change [M].
6. A stopped variation can be re-run with Restart [M]. Applying a variation creates new ads and stops the variation; after applying, performance data covers only the modified ads [M].

#### Conversion Lift
**Conversion Lift** measures how many conversions happened because of ads, not just after them. Not available for every account; contact a Google account representative [M]. Requirements: at least one compatible conversion action; advanced consent mode v2 (basic is not enough) when targeting EEA, UK and DMA regions; do not mix web API, web tag and app conversions on one action (all data is dropped); do not import BRAIDs for those actions [M]. It uses raw event values and does not apply conversion value rules [M]. Studies need minimum spend and conversion volume, though tests now work at lower levels than before (December 2025) [M]. Geo-based needs a higher budget than user-based [M]. Reporting includes projected conversions where available, and for Demand Gen-only studies includes delayed incremental conversions by default [M]. VTC optimization is expected to have no effect on lift tests [M]. In the Performance by stage card, Conversions and Conversion Lift include only biddable conversions [M]. Conversion Lift measurement is supported in Demand Gen [M].

#### Video Testing
Works currently only for App campaigns for installs, on Android and iOS [M]. The campaign cannot already be in another experiment [M]. The test campaign runs video ads only, and the test aims for an even impression split across arms [M]. There is no strict recommended duration or budget [M].

Sources: F156, F181, F401–F448, F429

### 2.10 When results drop

Work from the cheapest cause to confirm to the least, and check what changes nothing in the account before what changes something. This order is [I]: no help page gives an order for diagnosing a drop. The only step whose reason is a platform statement is the first, because conversions are reported by impression date and the newest days are incomplete [M]; putting it first is still our choice [I]. The same sequence, with the reasons for each step, is in [11, 2.8](11-diagnostics.md#28-diagnostic-order) (its Step 7 holds checks 10 and 11 together, and its Step 8, "I cannot make the change", is not a cause of a drop) and in [17, 2.9](17-project-runbook.md#29-incident-playbooks); each check below cites the help-page facts behind it. Module 11 (diagnostics) goes deeper. If clicks and spend are steady and only conversions fell, go straight to check 9.

1. **Is the drop real, and what do Google's own tools say?** Compare complete days with equally long earlier days: conversions are reported by impression date, so the newest days are incomplete [M], and the help pages say to leave out recent days where less than 90% of conversions have been reported [M]. Then open Explanations, which identifies reasons for large performance changes in one click [M], and the notifications ([11, 2.8](11-diagnostics.md#28-diagnostic-order), Steps 0 and 1). Putting this check first is our choice [I].
2. **Payment: can the account be charged?** Google may fail to process a debit authorization if the document is illegible, data is missing or information is incorrect [M].
3. **Status of the campaign and ads.** An Eligible (Limited) status caused by policy must be fixed by editing ads or targeting to comply [M] ([11, 2.8](11-diagnostics.md#28-diagnostic-order), Step 3).
4. **Feed and product status.** Products with many Google tag visits are reviewed first; low-traffic products may take longer. Preview errors can come from missing feed attributes such as price or image [M].
5. **Is the budget limiting?** Limited budgets make fluctuations more likely in Performance Max, Search, Smart and other campaigns, including those with channel budget allocations [M].
6. **Location settings.** The default Location options setting targets people who are in, regularly in, or have shown interest in the included locations [M] ([11, 2.8](11-diagnostics.md#28-diagnostic-order), Step 5).
7. **Is targeting too narrow?** Very narrow audience, location, language or keyword targeting makes fluctuation more likely [M].
8. **Did competition change?** Check Auction insights (2.8) [M].
9. **Is measurement broken?** Add the All conversions column to troubleshoot missing data [M]. Google tags in a Shopify custom pixel can cause data discrepancies and features to stop working [M]. Google does not consider credits for reporting errors or missing data caused by system bugs [M]. With very low traffic, tracking alerts can be false positives [M]. If a real outage happened, apply a data exclusion (2.7) and expect fluctuations to begin stabilizing after a few days; if a week or more of clicks is affected, they may last 1-2 conversion cycles [M].
10. **Did you change something?** For Performance Max, frequent changes to budget, bid strategy or campaign status during learning can reset learning and cause swings [M] (other pages differ on budgets alone; see the first-weeks section of this module). Changing conversion actions within bidding goals can cause short-term fluctuations [M]. Do not pause all creative assets in an ad group at once [M]. Low-performing assets can be replaced after 3-4 weeks, but frequent changes cause fluctuations [M].
11. **Is the system still learning?** Automated bidding may show swings or spend changes while it learns [M]. Performance Max Smart Bidding can fluctuate as it optimizes [M]. Sudden changes in conversions or conversion value under conversion-based bidding can cause fluctuations [M].

Mitigation: adjust budget and targets to reduce fluctuations [M]. Note: Keyword Planner data can differ in the same child account depending on whether you logged in directly or via the manager account [M].

Sources: F450–F479, F324, F310, F331, F477, F480–F484

## 3. Practitioner evidence

#### Lead quality and value bidding (relates to 2.6)
One vendor account example describes using lead quality to set conversion values. It is a single account, so treat it as an illustration, not a benchmark.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| WebFX consultant (a vendor, an agency that sells services), blog dated 24 June 2026 | Switched one account to value-based bidding by setting dynamic conversion values from lead quality and bidding toward the highest-value leads [P] | One account; vertical and region not given | Consistent with the platform's description of value bidding needing conversion values, and of uploading outcomes with offline conversions (2.1, 2.6); no platform page says it would work in every account |

Sources: F300

#### Learning period and conversion volume (relates to 2.7)
Practitioner and trade-press sources give shorter or different numbers than a simple reading of the help pages.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Brandon Ervin, Google search ads product manager, as reported by PPC Land, February 2026 (page dated 23 September 2026) | Merging similar ad groups or campaigns should not require much of a learning period [P] | Trade-press report of a Google statement | New to the help pages here; the help pages say duplicating a campaign starts a new learning period (2.7), which is a different action from merging |
| Google guidance on AI Max for Search, as reported by PPC Land | A learning period of one to two weeks and a 50 USD per day budget floor [P] | AI Max for Search only | Matches the two-week "leave it alone" advice in general terms; the budget floor is not stated in the help pages used here |
| Vendor author (groas.ai), 17 November 2025 | Target ROAS needs at least 50 conversions per month; fewer make the learning period too long [P] | Opinion from a vendor | Google's Display Smart Bidding page says switching to Target ROAS typically needs at least 15 conversions in 30 days, sooner for some advertisers with relevant history; for new campaigns the help pages say about 50 conversions to pass initial learning. Both numbers are scoped: 15 in 30 days is for Display switching, about 50 is for a new campaign |

Sources: F347, F348, F349, F328

## 4. Field hypotheses (untested)

#### Claims from creator videos [S] (to test, not advice)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "LIVE Google Ads Conversion Tracking Tutorial (Phone Calls + Lead form)", via NotebookLM | A call-from-ads conversion action should be primary, count 1 conversion per click and use data-driven attribution [S] | Create the action that way, compare call lead counts with the call log for two weeks | Platform pages say primary actions drive bidding (2.1); the "1 per click" and attribution setting are not covered in the pages used here |
| Video "Google Ads Lead Form Assets (Formerly Lead Form Extensions)", via NotebookLM | Form fields cannot be edited after a lead form asset is saved; changing fields means a new asset [S] | Open a saved asset in a test account and look for editable question fields | The platform's pages show the pencil icon to open a saved asset but do not say whether questions can change; unresolved |
| Video "Stop Wasting 20% of Your Google Ads Budget (Ecom Audit)", account data via NotebookLM | Standard Shopping and Performance Max on identical products with the same network spend and Target ROAS cannibalize each other; a feed-only PMax alongside Standard Shopping at equal Target ROAS does the same [S] | Run an experiment splitting traffic between the two setups and compare total conversion value | Official: both may run on the same products, Ad Rank decides, and Google advises avoiding overlap; the cannibalization claim is partly supported |
| Same video | Standard Shopping can run with Performance Max only if PMax targets Search, or Shopping uses a significantly higher Target ROAS [S] | Test one campaign pair under each condition | Opinion; the platform sets no such condition |
| Video "The PMax Lie: Why Audience Signals Feel Like Control (But Aren't)" | Target ROAS makes PMax optimize for highest value return per unit cost instead of cheap conversions [S] | Compare cost per conversion and ROAS before and after a target is set | Consistent with how Target ROAS is described (2.3) in principle |
| Video "Google Ads Performance Max Audience Signals & Search Themes EXPLAINED" | PMax serves ads based on conversion tracking and bid strategy goals and overrides audience signal suggestions [S] | Add a narrow signal and check whether impressions stay inside it | The platform says ads may serve outside the signal if AI predicts it helps (2.3) |
| Same video as the Shopping claim | Editing smart bidding settings requires two to three weeks of learning to evaluate trends [S] | Compare outcome after two and three weeks | The help pages say leave unchanged for at least 2 weeks (2.7) |

Sources: F50, F100, F146, F147, F148, F149, F150, F350

#### Claims from AI-assistant answers [A] (to test)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google advisor answer (not an official page) | Enhanced conversions for web requires accepting customer data terms in conversion settings [A] | Look for the terms prompt in settings | Same as the platform's help pages (2.1) |
| Google advisor answer | GCLID-matched offline conversions must be uploaded within 90 days of the click [A] | Attempt an upload at 91 days in a test account [I] | Same as the platform's pages (2.6) |
| Google advisor answer | The visible Smart Bidding Learning label lasts up to seven days and often clears in three to four days [A] | Note start and clear dates over several launches | Seven days matches the help page; "three to four days" is not stated there |
| Same | Ads keep serving during learning and do not pause [A] | Watch impressions during a launch | Not stated in the pages used here |
| Same | Only three kinds of major structural change restart learning [A] | Make one small change and watch the status | Help pages list several changes to avoid (2.7); the count of three is not stated |
| Google advisor answer | Optimization score runs 0% to 100% and estimates how well an account is set up versus Google's automated recommendations [A] | Read the score details | Matches the platform's range; see module 11 |
| Google advisor answer | Use Auction insights to check whether new competitors or aggressive bids reduced impression share [A] | Compare impression share and overlap rate by week | Consistent with Auction insights' purpose (2.8) |
| Google advisor answer | Create a Conversion Lift study via the plus button, then Conversion Lift, then Based on users, or geography if eligible [A] | Follow it in the Experiments Lift studies tab | Matches the geo and user options in the help pages (2.9) |

Sources: F49, F299, F344, F345, F346, F399, F400, F449

## 5. What is not known

- Whether lead form questions can be changed after the asset is saved: the platform's pages only describe opening a saved asset with the pencil icon; a video says it needs a new asset.
- Enhanced conversions diagnostics timing: help pages say both about 72 hours and about 48 hours; no page found reconciles them.
- Tag Diagnostics quality statuses: one page lists four ratings and another lists five (adds "no recent data").
- Where Lookalike segments can run: several pages say Demand Gen only; two say Demand Gen and Video brand campaigns.
- No platform page found gives a minimum conversion count or budget for starting each campaign type in this module (only the new-campaign figure of about 50 conversions and the Display figure of 15 in 30 days).
- Not stated in the pages used: which factors cause a "Limited" status (the pages say there are 4 but not which) and how many weeks to review a Search lead campaign. Platform pages state that major structural changes such as creating or launching a new campaign or bid strategy trigger a temporary Learning status of up to 7 days [M] ([source](https://support.google.com/google-ads/answer/15137812?hl=en), [source](https://support.google.com/google-ads/answer/7382633?hl=en)); the three structural changes that restart learning are still not stated.
- Whether the AI assistant's "three to four days" for the Learning label is true is waiting for verification.
- Setting the exact symbols for negative match types in Search is not given in the facts used here.

## 6. Check yourself

1. Why does the readiness check come before any campaign is launched?
   **Answer:** Google's bidding systems learn from the conversions they are told about. A campaign started without correct measurement spends money while learning from nothing.

2. Your account has a newsletter sign-up and a sale, and both are marked primary. What goes wrong, and how do you decide which should be primary?
   **Answer:** Bidding then treats a sign-up as equal to a sale. Only primary actions drive bidding, so each action's role should match what the business actually pays for (module 10 covers how to choose).

3. What does enhanced conversions for web add, and what does it not do?
   **Answer:** It captures first-party customer data in the conversion tag so conversions can still be matched when the click identifier is missing. It supplements existing conversion tags and does not replace them.

4. Why must you check the linked Merchant Center account before creating a Performance Max campaign for a shop?
   **Answer:** The Google Ads account must be linked before the campaign is created, and the Merchant Center account cannot be changed afterwards. A mistake means building a new campaign.

5. A campaign spends 2,000 USD and records 10,000 USD of purchase value. What is its ROAS, and what does a target ROAS of 500% ask for?
   **Answer:** ROAS is conversion value divided by cost, so 10,000 / 2,000 = 5.0, which is 500%. A 500% target asks the system to keep roughly that ratio.

6. A lead is clicked on 1 March and the sale closes five months later. Can GCLID import still credit it, and what can you do?
   **Answer:** No. Google Ads keeps a GCLID for 90 days, so the sale after about 30 May cannot be matched by GCLID. Use the leads-based method (enhanced conversions for leads) or shorter proxy stages such as "qualified".

7. A campaign at 100 USD per day is raised to 130 USD per day. Is a new learning period likely, and what about 115 USD?
   **Answer:** 130 USD is a 30% rise, over the 20% line, so expect a new learning period. 115 USD is 15%, which stays under it.

8. The bid strategy status says "Learning" for no more than 7 days, yet Google advises leaving a new campaign unchanged for at least 2 weeks. How do both hold?
   **Answer:** The status label measures one thing, whether the models are catching up. The two-week rule is a safety margin for data to settle. A new campaign also needs about 50 conversions to get through initial learning.

9. Auction insights show nothing for one of your campaigns. What is one likely reason, and what can you not do with an impression share figure in that case?
   **Answer:** Your impression share is below 10%, where auction insights show nothing. That also means you cannot estimate eligible impressions from it (with 40% share, 6,000 impressions imply about 15,000 eligible).

10. Results drop. In what order do you check, and why does the order matter?
    **Answer:** Is the drop real (complete days, Explanations), then payment, status, feed and product status, budget, location and narrow targeting, competition, then measurement, your own changes and learning. Cheap checks that change nothing in the account come first, so you do not rebuild a strategy over a billing problem [I].

## 7. Connects to

- [00 — Foundations](00-foundations.md): the account and campaign basics every playbook assumes.
- [01 — System model](01-system-model.md): how delivery works, which explains why the order of steps matters.
- [02 — Signals and conversion tracking](02-signals.md): the tag, GCLID and enhanced conversions behind the readiness check.
- [03 — Campaign structure](03-campaign-structure.md): keyword and structure logic for the Search lead campaign.
- [04 — Bidding and budget](04-bidding-budget.md): the mechanism behind bid strategies, learning periods and budget changes.
- [05 — Audiences](05-audiences.md): audience signals and Lookalike segments for Performance Max and Demand Gen.
- [06 — Creative and assets](06-creative.md): asset quality for ads, Performance Max asset groups and Demand Gen.
- [07 — Catalog and commerce](07-catalog-commerce.md): the feed and Merchant Center setup behind the shop playbook.
- [08 — Leads](08-leads.md): lead handling and the lead quality loop.
- [09 — App campaigns](09-app.md): app measurement, Firebase and deep links.
- [10 — Measurement and attribution](10-measurement.md): choosing primary actions and reading results.
- [11 — Diagnostics](11-diagnostics.md): the deeper version of the weekly review and the "when results drop" checks.
