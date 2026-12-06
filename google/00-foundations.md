# 00 — Foundations

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (5 statements that said something was not known corrected from platform pages)

**Where this sits:** This is the first module in the chain. It gives you the vocabulary, the permissions and the arithmetic that every later module on Google advertising assumes.
**Read first:** Nothing. Start here.
**After this you can:**
- Name every level of a Google Ads setup and say which decisions are made at each one.
- Decide who gets which access level, and explain why one person should not hold the only Admin role.
- Read the core metrics, from impression to ROAS, and show how each one is calculated from the others.
- Work out break-even ROAS and the most you can pay for one conversion before you spend anything.
- Explain what an automated rule can do, and the safety habits that keep it from running away.

## 1. The idea in plain words

Imagine you are about to run ads on Google for an online shop. Before you write a single ad, you have to decide where everything will live. Google Ads is built like a set of nested boxes. At the top, an agency might keep one box that looks after many shops. Inside it sits your shop's own workspace, and inside that sit campaigns, each with its own money and reach. Inside each campaign are small groups of ads built around one idea. The ads are put together from reusable pieces such as lines of text and images. Knowing which box owns which decision tells you where to go when something behaves strangely.

Next comes the question of who is allowed in. Every change to the account is made by some person, so the safest plan is to give each person only the access they need, and to remove people when they leave. Google adds extra protection on top: a second person may have to approve risky changes, and sign-in can ask for a second proof of identity.

Then you connect the account to the other tools that see what happens after the click, so the two sides can share what they know.

After that you learn to read the numbers. An ad is shown, someone clicks, some of those people buy. Each step has a rate or a price attached, and the steps chain together, so a cheaper click or a better-converting click both lower what a sale costs you. Reading them one at a time can mislead you. Reading them as a chain tells you what is really going on.

The last step is the one beginners skip, and it is the most important. Before spending, work out how much one sale actually earns you after your own costs. That tells you the line between losing money and making it, and every target you set later should be measured against that line, not against someone else's average. You also meet the tools that make changes on your behalf, such as saved rules, and learn why small, capped changes are safer than big ones.

### Key terms used in this module

- [**manager account**](14-glossary.md#manager-account): A login-level container that sits above other accounts so one person or agency can work across many of them; the help pages also call it an MCC account. Precisely, an account whose job is to manage other accounts rather than run ads itself. [M]
- [**account**](14-glossary.md#account): One advertiser's Google Ads workspace, called a client account when it sits under a manager. Precisely, the top-level container that holds an advertiser's campaigns, where time zone, currency, access and billing are set. [M][I]
- [**campaign**](14-glossary.md#campaign): A group of ad groups that share the same settings. Precisely, the level at which budget, language, location, network distribution, bid strategy and start date are set. [M]
- [**ad group**](14-glossary.md#ad-group): A set of ads and keywords built around one idea. Precisely, a container that exists only inside one campaign and holds ads and targeting for one theme. [M]
- [**ad**](14-glossary.md#ad): The thing a person actually sees. Precisely, one version of the message, reviewed before it can run. [M]
- [**asset**](14-glossary.md#asset): One reusable piece such as a line of text, an image, a video, a callout or a structured snippet. Precisely, a single component that can be attached at more than one level and combined into ads. [M][I]
- [**callout**](14-glossary.md#callout): A short extra phrase shown alongside the text of a Search ad. It is an asset, and it can be set at account, campaign or ad group level. [M][I]
- [**structured snippet**](14-glossary.md#structured-snippet): An asset that shows a category header followed by a list of values that fit it, for example the header "Brands" with a list of brand names. [M][I]
- [**access level**](14-glossary.md#access-level): The permission label a person holds on one account. It decides which screens and actions that person can use. [M]
- [**multi-party approval**](14-glossary.md#multi-party-approval): A rule that makes a second administrator confirm a risky user change, such as adding or removing a user, before it completes. It applies only when the account has more than 3 administrators. [M]
- [**Security Agent**](14-glossary.md#security-agent): An automated reviewer inside Google Ads that watches account access, checks email domains, flags unusual user activity and shows suggestions. [M]
- [**product linking**](14-glossary.md#product-linking): Connecting your Google Ads account to another Google or partner product so data can flow between them. The person linking needs rights in both places. [M]
- [**impression**](14-glossary.md#impression): One time your ad is shown. [I]
- [**click**](14-glossary.md#click): One time someone clicks the ad. [I]
- [**CTR**](14-glossary.md#ctr): Click-through rate, the share of impressions that become clicks. Precisely, clicks divided by impressions. [I]
- [**CPC**](14-glossary.md#cpc): Cost per click, the average price paid per click. Precisely, cost divided by clicks. [I]
- [**conversion**](14-glossary.md#conversion): A customer action you count as valuable, such as a purchase, signup, page visit or lead. [M]
- [**conversion rate**](14-glossary.md#conversion-rate): The share of clicks that become conversions. Precisely, conversions divided by interactions. [M]
- [**cost per conversion**](14-glossary.md#cost-per-conversion): The average cost of one conversion. Precisely, cost divided by conversions, which also equals CPC divided by conversion rate. [I]
- [**conversion value**](14-glossary.md#conversion-value): The money value you assign to conversions. If no value is passed, Google treats it as zero. [M]
- [**average order value**](14-glossary.md#average-order-value): The average amount one order brings in. Precisely, revenue divided by orders, or conversion value divided by conversions. [I]
- [**ROAS**](14-glossary.md#roas): Return on ad spend, the conversion value earned per unit of cost. Precisely, conversion value divided by cost. [I]
- [**margin**](14-glossary.md#margin): The share of a sale's price left after the direct costs of that sale. Precisely, (order value minus direct costs) divided by order value. [I]
- [**break-even ROAS**](14-glossary.md#break-even-roas): The ROAS at which ad spend uses up the whole margin and leaves zero profit. Precisely, 1 divided by margin. [I]
- [**automated rule**](14-glossary.md#automated-rule): A saved instruction that makes Google Ads change something in your account, or email you, when conditions you chose are met, on a schedule you chose. It does not learn. [M][I]
- [**location group**](14-glossary.md#location-group): A named set of your business locations that you attach to a campaign or ad group instead of attaching all of them. Locations come from a location source such as your Google Business Profile. [M]

## 2. Mechanics

### 2.1 The account hierarchy

Everything you build in Google Ads sits inside a chain of containers. Each container holds the one below it, and each one is where certain decisions are made. If you know which level owns which decision, you know where to look when something behaves unexpectedly, and where to change it. The chain, from top to bottom, is: manager account, account, campaign, ad group, ad. A sixth item, the asset, is not a container in the same chain: it is a building block that ads and several levels draw on. Assets are explained in section 2.2.

#### The levels at a glance

| Level | Plain words | What is decided here | Precise definition |
|---|---|---|---|
| [**Manager account**](14-glossary.md#manager-account) | A login-level container that sits above other accounts so one person or agency can work across many of them. The help pages also call it an MCC account. | Which accounts are linked beneath it, which people may act across them, shared labels, bulk uploads and scripts that touch many accounts. | An account whose job is to manage other accounts rather than to run ads itself. [M] |
| [**Account**](14-glossary.md#account) | One advertiser's Google Ads workspace. When it sits under a manager it is called a client account, child account or sub-account. | Time zone, currency, display language, who has access, billing. | The top-level container that holds an advertiser's campaigns. [M][I] |
| [**Campaign**](14-glossary.md#campaign) | A group of ad groups that share the same settings. | Budget, language, location and network distribution, plus the campaign type, the bid strategy and the start date. | The level at which the money and the audience reach are set. [M] |
| [**Ad group**](14-glossary.md#ad-group) | A set of ads and keywords built around one idea. | Which keywords or audiences the ads go with, and which ads compete inside the group. | A container that exists only inside one campaign and holds ads and targeting for one theme. [M] |
| [**Ad**](14-glossary.md#ad) | The thing a person actually sees. | The words, images or video shown and the web address the click goes to. | One version of the message, reviewed before it can run. [M] |
| [**Asset**](14-glossary.md#asset) | One reusable piece: a line of text, an image, a video, a callout, a structured snippet. | What the pieces say, and the level (account, campaign, ad group) they apply at. | A single component that can be attached at more than one level and combined into ads. [M][I] |

The campaign-level settings come straight from the help pages: budget, language, location and Google Network distribution [M]. The ad group rule is that each group holds closely related keywords aimed at a single idea that differs from every other group [M]. An ad group cannot exist outside a campaign, and one campaign can contain several ad groups [M].

Sources: F11, F30, F53, F77, F92, F107, F115, F130, F183, F199, F201, F242, F302

#### A worked picture of the chain

This example is illustrative only [I]. An agency, "Northwind", has a manager account. Under it sits a client account for an online shoe shop, created with an Australian dollar currency and an Australian time zone. In that account there are two campaigns:

- "Search – Running shoes": daily budget AUD 40, location Australia.
- "Search – Hiking boots": daily budget AUD 25, location Australia.

The running-shoes campaign has two ad groups, "trail running shoes" and "road running shoes". Each group holds at least 3 ads, so the campaign holds at least 2 × 3 = 6 ads [I]. Each ad is built from assets (headline lines, description lines, perhaps images). If the shop later wanted a lower budget for one city, it would need a separate campaign, because budget and location belong to the campaign and not to the ad group (see the next concept).

Sources: F46, F201, F203

#### Campaign or ad group: where to draw the line

The rule of thumb in the help pages is about settings. Use one campaign when all the ads should share a budget and target the same locations. Create a separate campaign when you need different campaign settings such as a different budget or different location targeting [M]. Inside a campaign, split ad groups by idea: each group should hold closely related keywords for one theme [M]. A Search campaign should have very specific ad groups [M].

Each ad group should hold at least 3 ads; the pages repeat this several times and call them quality ads [M]. One page pairs the 3-ads advice with a setting called optimized ad rotation [M]. Ads inside one ad group must all use the same website domain in their display URLs (the web address shown in the ad), and a second page says the same of all URLs in the group [M]. The practical consequence is that a business with two websites needs two ad groups (or more), not one.

Prices can also be set more finely than the ad group: you can give an individual keyword its own price within an ad group [M]. Before saving a significant bid or targeting change to an ad group, the pages offer Save as experiment so the change can be tested against the original setup [M].

Common mistakes:
- Putting unrelated keywords in one ad group, so one set of ads has to serve several different ideas.
- Splitting campaigns when nothing about budget or location differs. This spreads budget and learning across more containers for no gain [I].
- Mixing two domains in one ad group.

Sources: F46, F58, F122, F123, F197, F198, F199, F200, F201, F202, F203, F204

#### Where a setting lives and what overrides what

Some settings can be placed at several levels. The levels then follow an order of specificity, and the more specific one wins. This matters because a change made at the wrong level appears to "do nothing".

| Setting | Levels it can sit at | Which wins | Notes |
|---|---|---|---|
| Tracking template (a web address pattern that adds tracking details to the click) | Account, campaign, ad group, keyword, sitelink (URL options); ad level too | Most to least specific: keyword, ad, ad group, campaign, account | Changes at ad group, campaign or account level can be made without resubmitting ads for approval. [M] |
| Callouts | Account, campaign, ad group | The more granular level blocks the higher levels | Callouts added to an ad group replace campaign-level callouts for that group's ads. [M] |
| Structured snippets | Account, campaign, ad group | Same blocking rule as callouts | Explained in section 2.2. [M] |
| Location bid adjustments | Campaign only | Not applicable | One help page says they can be edited only at campaign level. [M] |
| Device and audience bid adjustments | Campaign or ad group | Not stated in the pages | The same page says all other bid adjustments are made at ad group level only. [M] |
| Labels | Keywords, campaigns, ad groups, ads | Labels do not inherit | A label on a campaign does not pass to its ad groups or keywords; each needs its own. [M] |

Two special cases show how the levels interact with manager accounts. Smart Campaigns do not support tracking templates set at customer (whole-account) level [M]. Tracking templates for Mastheads must be applied at ad level, not campaign level [M].

Sources: F7, F8, F156, F157, F169, F170, F171, F172, F173, F211, F212, F312, F313, F314, F400, F416, F417

#### Manager account versus standard account

A standard account runs ads. A manager account exists to look after other accounts. What a manager account can do, according to the help pages [M]:

- Create campaigns from its Campaigns page, for its own accounts and for accounts under its sub-managers (a sub-manager is a manager account that sits under another manager).
- Change the status, budget and name of existing campaigns from that page. A status change (Enabled, Paused, Removed) is saved automatically when you select it. A daily budget is changed with Edit, then Change budgets. A name is changed with the pencil icon in the Campaign column, then Save.
- Upload one spreadsheet that changes any group of accounts beneath it, but only accounts inside that manager's own hierarchy.
- Run scripts that change several linked accounts. A script must be authorized before it can be previewed or run, and it times out after 30 minutes (60 minutes for certain manager account scripts).
- Create labels and apply them to child accounts or across all campaigns. Account labels can only be seen from a manager account; they do not exist at individual account level.
- Run one performance report across all its managed video accounts.

What it cannot do from the Campaigns page: copy and paste in the Edit menu, and bid strategies, are available in individual accounts but not from the manager account Campaigns tab [M]. For very large manager accounts the Campaigns page may fail to show campaign data in the default all-accounts view [M]. When a client account's cost data is in a different currency from the manager's, a Converted Currency layer can be applied to see the values converted [M].

Two views of the same structure exist. By default the Accounts and Campaigns tables show only accounts directly linked to your manager account (list view) [M]. In Sub-account settings, opened from the Accounts icon, a toggle above the table turns on hierarchy view, which also shows accounts linked through sub-managers; a Level filter can limit the table back to directly linked accounts [M]. The account map shows what is structured below you: any manager account can open it, but if you are logged in to a sub-manager you see only the direct chain above it and no sibling accounts [M].

To create a manager account you supply a name, a usage plan, a time zone and a currency [M]. The mobile app cannot create an account at all; the first account must be created in a desktop browser [M]. To rename a manager account, open Preferences in the Admin menu, then Account name [M]. The Related managers tab in a manager account lists client accounts that are also linked to managers outside your hierarchy, by that other manager's customer ID (CID), with no further detail about the other hierarchy [M].

Decisions this drives: use a manager account when you run more than one account or hand an account to an agency; use the manager Campaigns page for quick status, budget and name changes; make deep edits (bid strategies, copy and paste) inside the client account.

Sources: F10, F11, F36, F107, F108, F109, F163, F166, F168, F183, F184, F185, F186, F187, F188, F246, F247, F248, F249, F250, F255, F256, F257, F258, F259, F260, F265, F273, F321, F322, F323, F327, F328, F329

#### Limits on how accounts can be linked

These limits shape what hierarchies are possible. As of December 2026:

| Limit | Value |
|---|---|
| Pending linking invitations a manager account can have at one time | 20 |
| Active accounts a manager can link | Depends on combined monthly spend over the last 12 months; total cap 85,000 accounts including inactive ones |
| Managers a manager account can sit directly under | 1 |
| Managers linked directly to one client account | At most 3 |
| Depth of a manager hierarchy | At most 5 manager levels |
| Times one account can be linked inside the same hierarchy | Once |

All six rows come from the help pages [M]. The account limit is simply the most client accounts a manager can be linked to at one time [M]. Two managers that share a client account cannot be linked to each other until one of them is unlinked from that client [M]. Every account must keep either an administrative user or an administratively owning manager account [M]; administrative access (the top [**access level**](14-glossary.md#access-level), covered in section 2.3) is needed to send or accept linking requests and to remove users [M].

One apparent conflict: the page on unlinking says an account can have only one direct manager account, and a related error message says an account or its parent is already managed by a manager directly above it [M]. The page on limits says a client account can have up to 3 managers linked directly [M]. No page found reconciles these. A plausible reading [I] is that the one-parent rule applies to manager accounts (a manager can sit under only one other manager) while client accounts may have several direct managers. Treat the exact rule as unconfirmed.

Sources: F220, F221, F336, F337, F338, F339, F340, F341, F342, F344, F345, F346

#### Ownership: who controls a client account

A manager that links a client account does not automatically control it. Ownership is a separate switch [M]. A manager that creates a new account becomes its owner automatically; a manager that links an existing account does not [M]. A client account can have only one owner, and ownership passes up the hierarchy, so managers above an owner manager also have ownership [M]. For a linked manager to become an owner, a user with administrative access to the client account must enable it, and this cannot happen while another manager already owns the account [M].

Why it matters: several manager actions need ownership. Managing user access on a sub-account from the manager needs the manager to be its owner [M]. A manager must own a client account before it can cancel it [M]. Critical actions such as unlinking other managers or accepting link requests also need ownership plus administrative access on the manager account [M]. The client account keeps ownership of its own data and can always remove an owner's access by unlinking that manager [M]. The pages advise making a manager an owner only if the manager needs these privileges [M]. Full detail on unlinking and transfers is in section 2.4.

Sources: F224, F230, F231, F232, F233, F234, F236, F243, F267, F335, F343

#### Settings fixed at account level

Some choices made when an account is created are hard to change later, so decide them on purpose.

| Setting | What the pages say |
|---|---|
| Time zone | Fixed when the account is set up and cannot be updated later. Time zones offset by a quarter hour from GMT are not supported, so pick another. If no local time zone is chosen at setup, the account defaults to Pacific time. [M] |
| Currency | Fixed when the account is set up and cannot be updated. [M] |
| Display language | Defaults to the Google Account language. [M] |
| Manager account time zone | Google can reset it only once; the change may only go eastward (for example from GMT to IST); only an Admin user may request it; after a reset it cannot be changed again. [M] |

Reports and statistics follow the account time zone [M]. Billing pages always show times in Pacific Standard Time, whatever the account time zone is [M]. Worked example [I]: an account's time zone is 8 hours ahead of Pacific. A click that costs money at 03:00 on 6 December in the account's time zone is counted in the report for 6 December, but a billing page shows it at 19:00 on 5 December. A daily report total and a billing date can therefore differ by a day with nothing being wrong.

Common mistake: choosing a time zone or currency casually when creating the account. Because neither can be edited afterwards, a wrong choice cannot be fixed by editing the account. [I]

Sources: F88, F89, F90, F91, F92, F110, F353, F354, F355, F356, F357, F358, F359

#### Enabling, pausing and removing

Campaigns, ad groups, ads and keywords each carry a status that says whether they can run. The help pages name three states you set yourself for a campaign: Enabled, Paused and Removed [M]. In the Google Ads mobile app the status appears in the Status column, on the Overview page or on the edit page, and tapping an underlined or boxed status shows more detail [M].

| Status | What it means | Notes |
|---|---|---|
| Pending | A campaign with a start date in the future waits in this status until that date. | Ads can start serving at 12:00 AM on the start date. The start date can be changed at any time before it is reached. [M] |
| Enabled | The campaign can run. | Set from the manager Campaigns page or inside the account. [M] |
| Paused | You stopped it, and it can be switched back on. | Google suggests pausing ads rather than removing them so they can be compared later. [M] |
| Paused (due to low activity) | Google paused the ad group or keyword automatically. | Ad groups show this wording and are also visible in Google Ads Editor. Keywords show status Paused with the secondary status "Keyword paused due to low activity". [M] |
| Removed | You deleted it. | A removed ad cannot be recovered and no longer appears in the campaign; removed ads are hidden by default; its performance can still be reviewed by setting the Ad status filter to All. [M] |

Why pausing beats removing: a paused item keeps its history and can be turned back on; a removed ad cannot be recovered, and the only trace is the performance view with the status filter set to All [M]. A help page states that a removed campaign is stopped permanently and cannot be resumed or restored [M] ([source](https://support.google.com/google-ads/answer/2404259?hl=en)); whether a removed ad group can be restored is not known (see "What is not known").

Editing an ad has its own rule: saving an ad group edit creates a new version of the ad that is sent for review [M]. Plan edits so that the live ad is not replaced by an untested one at a bad moment [I].

To see who changed what, select a campaign or ad group in the table and click Change History on the blue menu bar to view changes for a date range. Change history covers account, campaign and ad group changes for the past 2 years only; older data is not available [M]. The Status column can be narrowed with filters, whose options depend on whether you are looking at keyword, ad, ad group or campaign tables [M].

Common mistakes:
- Removing an ad to "fix" it, then discovering that it cannot be recovered.
- Assuming which time zone the 12:00 AM start uses. Reports follow the account time zone [M], and a page on reservation campaigns states that the start and end times are based on the account's time zone [M] ([source](https://support.google.com/google-ads/answer/16072972?hl=en)).
- Leaving a campaign Pending and expecting delivery before its start date.

Sources: F5, F6, F37, F50, F51, F52, F56, F57, F59, F91, F111, F112, F113, F114, F115, F116, F117, F118, F185

#### A hierarchy dependency that stops delivery: shared bid strategies

A bid strategy is the rule that decides how the system sets your bids. A strategy can be shared by several campaigns and owned by a manager account (a portfolio bid strategy). If a campaign used a manager-owned portfolio bid strategy and that manager account is then unlinked, the strategy becomes invalid, and a campaign with an invalid bid strategy stops serving until a valid one is assigned [M]. To fix it, select the campaign, choose Edit, then Change bid strategy, and assign a new one [M]. Before unlinking a manager, check which campaigns depend on its shared strategies; otherwise ads can stop without any change in the campaign itself [I].

Sources: F1, F2, F3, F4

### 2.2 Ads and assets in plain words

#### An ad versus an asset

An [**ad**](14-glossary.md#ad) is what a person sees: one finished message in one format. An [**asset**](14-glossary.md#asset) is one piece that can go into that message or sit beside it: a line of text, an image, a video, a callout, a structured snippet [M][I]. The difference is easiest to see in how they behave. A shared callout, for example, can be used by several ad groups and campaigns, and editing it changes its text everywhere it is used [M]. That could not be true of a finished ad, which belongs to one ad group. Assets are therefore stored once and attached where needed; ads are assembled from them [I].

The help pages recommend text ads with a strong, clear call-to-action and suggest considering rich-media formats such as image or video ads [M]. Detailed format rules are in module 06.

Where assets can attach, as stated in the pages [M]:
- Callouts: account, campaign or ad group.
- Structured snippets: account, campaign or ad group.
- Performance Max (a campaign type) groups its assets into asset groups; assets can also exist at campaign or account level. In a report of these, a Level column shows where each asset sits, and by default appears only when asset-group-level assets exist without campaign- or account-level assets.

Sources: F174, F172, F376, F388, F416

#### Why Google combines assets automatically

The platform does not show a single fixed ad to everyone. Responsive search ads automatically test combinations of ads [M]. Google Ads also shows better-performing ads more often by default [M]. One page pairs its advice of at least 3 ads per ad group with optimized ad rotation [M]. The mechanism, in plain steps [I]:

1. You supply several different pieces (for example several headlines and several descriptions).
2. For each search the system assembles a combination from the pool.
3. Over many searches it records which combinations perform better.
4. It then shows the better combinations more often.

This is why feeding the system more varied pieces helps: more distinct pieces means more possible combinations to test [I]. The help pages state the practical rule directly: to improve performance, first aim for an Excellent Ad Strength by adding a diverse range of assets up to the maximum allowed [M]. Ad Strength is a label shown in Google Ads for an ad's asset variety; Excellent is its top level [M][I]. The pages do not publish how the label is calculated, or the maximum number of assets (see "What is not known").

Reports that show the results:

| Report | What it shows | Caution |
|---|---|---|
| Combinations report | The 6 best combinations in each category (text, image, video), shown as 18 tiles in all (3 categories × 6) [M][I] | Shows leaders only, not the full list. |
| Asset group report | Assets in a Performance Max campaign; filter by type, policy approval status and performance [M] | Requires a Performance Max campaign. [M] |

Conversions by asset are not split across ad components, so asset totals will not equal campaign total conversions [M]. Worked example [I]: a single sale (one [**conversion**](14-glossary.md#conversion), an action you count as valuable, such as a purchase) came from an ad using one headline and one image. Both assets can show that sale, so the two rows add to 2 while the campaign counts 1. Never add asset rows to get a total. The pages also advise continuing to evaluate performance at campaign level, because bidding optimizes against conversion objectives [M].

Sources: F48, F49, F376, F377, F378, F379, F380, F381, F389, F202, F414

#### Changing assets safely

Assets are changed while ads are live, and the system learns from their history. The Display creative page gives rules that protect that history [M]:

- Do not pause all creative assets in an ad group at once, because this causes performance fluctuations.
- If you must pause creative assets, raise bids by 20%. Example [I]: a bid of $1.50 becomes $1.50 × 1.20 = $1.80.
- Do not lower bids at the same time you add new creative assets to an ad group.
- Removing all assets from an ad group can cause a significant loss of performance history.

For App campaigns, changing an active campaign before it reaches 100 conversions can disrupt learning and lower performance [M]. During that learning period do not change the campaign focus or targeted events, and keep top-performing ad assets active and unedited [M]. The pages also say to follow all Display campaign creative best practices [M].

Common mistakes: replacing a whole set of assets in one edit; cutting bids on the same day that new assets go live, so a result change cannot be traced to its cause [I].

Sources: F9, F205, F206, F368, F369, F370, F371, F428

#### Callouts

A [**callout**](14-glossary.md#callout) is a short extra phrase shown alongside the text of a Search ad [M][I]. It is an asset.

- Where: Search Network campaigns, and Search Network campaigns that have opted into the Display Network. Ads with callouts can appear at the top and bottom of Google search results. [M]
- How many: up to 10 can show alongside the ad text, depending on character spacing, browser and device. Shorter text lets more show. [M]
- Layout: on computers they appear on one line separated by dots; on mobile and tablets they wrap as paragraphs. [M]
- Levels: account, campaign or ad group. A callout created at a more granular level blocks higher-level callouts from serving, so an ad group with its own callouts replaces the campaign's callouts for that group's ads. [M]
- Who chooses: Google selects which eligible callouts to show, aiming to maximize ad performance. Keeping dynamic callouts enabled gives the system more chances to show assets with your ads. Callout assets created with Google AI can be paused or removed individually. [M]
- Scheduling and editing: callouts can be scheduled by date, day of the week or time of day (use Add Schedule for more windows). They can be edited without resetting performance statistics. [M]
- Where to find them: listed in a table under the Associations tab of the Assets page. [M]

Rules of thumb in the pages: add account-level callouts first if they suit all campaigns and ad groups, because that reaches optimal coverage sooner; a callout that applies to only some campaigns should be added only to those campaigns [M]. Worked example [I]: an account has 8 account-level callouts. An ad group in one campaign receives 2 ad-group callouts. For that group's ads only the 2 can serve; the 8 are blocked. A common mistake is adding a couple of ad-group callouts and unknowingly switching off the account-wide set for that group.

Sources: F172, F173, F174, F398, F399, F400, F401, F402, F403, F404, F405, F406, F407, F408, F409, F410, F411, F412

#### Structured snippets

A [**structured snippet**](14-glossary.md#structured-snippet) is an asset that shows a header (a category label) followed by a list of values that fit it, appearing with ads on the Google Ads Search Network [M][I]. Example [I]: header "Brands", values "Nike, Adidas, Asics, Brooks".

- Header must come from a predefined list of 13: Amenities, Brands, Courses, Degree programs, Destinations, Featured hotels, Insurance coverage, Models, Neighborhoods, Service catalog, Shows, Styles and Types [M].
- Header and values must match; a mismatch is the most likely reason for disapproval [M].
- Aim for at least 4 values per header [M].
- On a computer up to 2 headers can show at a time; on mobile and tablet only 1 [M].
- Levels: ad group, campaign or account; a more granular one blocks higher ones from serving [M]. Create account-level snippets first if they suit all campaigns and ad groups [M].
- Eligibility does not guarantee display [M].
- Cost: adding structured snippet assets is free, but normal click charges still apply [M].
- Scheduling: the pages say snippets can be scheduled by date, day of week or time of day, and also that for upgraded structured snippet assets, device preferences, start date, end date and ad schedules are being deprecated. They give no date. [M]
- Google Ads can generate snippets automatically if the account is opted into dynamic structured snippets [M].

Sources: F415, F416, F417, F418, F419, F420, F421, F422, F423, F424, F425, F426, F427

#### Testing assets and special cases

Testing is covered later; three points belong here. A Video Testing experiment can compare up to 20 groups of videos; the test campaign runs video ads only, so a campaign that is not video-only switches to video-only when the experiment is created; it needs exactly one active ad group with the mandatory assets and at least 2 test videos [M]. Ideally the test targets an area excluded from the main campaigns; if it shares the area, keep the default Maximize conversions bid strategy or bid more competitively so it gets traffic [M]. In an Asset A/B experiment the treatment campaign copies the control and starts with the same daily budget, and control changes carry over except budget changes [M]. Custom store listing assets are not shown automatically in its ads, so similar assets must be uploaded to those ad groups [M]. For commerce media campaigns, text customization and Final URL expansion under Asset optimization must stay unchecked [M].

Sources: F43, F44, F71, F72, F73, F74, F75, F382, F384, F387

### 2.3 Access levels and account security

A Google Ads account holds your money-spending power, so who may sign in, and what they may change, is a safety question as much as a convenience one. This section covers the permission levels, the approval step that protects user changes, the extra identity checks, and the automated reviewer called the Security Agent.

#### Access levels: who may do what
An [**access level**](14-glossary.md#access-level) is the permission label a person holds on one account. It decides which screens and actions that person can use. A person needs a Google Account to be invited, and can create one during the invitation if they have none [M]. One Google Account can have direct access to up to 20 Google Ads accounts; manager accounts count in that limit [M]. The Access level column in Access and security (under the Admin menu) shows each user's level [M].

| Level | What the help pages say it can do | What it cannot do |
|---|---|---|
| Admin | Invite users, give access, change other users' levels, cancel invitations [M]. See each user's sign-in method and last login time [M]. Add allowed email domains [M]. Cancel and reactivate the account [M]. Link the account to Google Analytics to import conversions [M]. Complete every step of advertiser verification [M]. Is required for an invited user who will apply for monthly invoicing or a credit line [M]. | Cannot grant a level higher than its own; only an Admin can grant Admin [M]. |
| Standard | Create conversions from Google Analytics events and key events [M]. Add, edit or remove notes on campaign and ad group pages (any user with account access can) [M]. | Cannot invite users or make the user-management changes an Admin can [M]. Cannot reactivate a canceled account and must ask an Admin [M]. |
| Read-only | The name implies view-only access [I]; adding this role needs no multi-party approval [M]. | Does not count toward the certifications requirement for Google Partners [M]. |
| Billing | Can change payments profile information even if not a payments profile user [M]. | The help pages found do not list further limits. |
| Email-only | Receives account email notifications without signing in [M]. | Does not count toward the certifications requirement [M]. |

You can only grant a level up to your own, and only an Admin can grant Admin [M].

Why the system works this way: every action in the account is done as some user, so the safest design is that each person holds the smallest level that lets them do their job. Google's pages repeat this as a rule: give each user only the minimum access needed, and audit who has access regularly [M]. A leaver is the classic failure: users who have left or no longer work on the account can still sign in and make changes until someone removes them [M].

Procedures from the help pages:
1. To invite: open Access and security, add the person's email, choose a level. They accept the invitation with a Google Account [M].
2. To cancel an invitation not yet accepted: click Revoke in the Actions column [M].
3. To remove a user: find them in Access and security and choose Remove access in the Actions column [M].
4. If someone signs in with an alternate email address, they need the password of their primary Google account [M].

Common mistakes and risks:
- Having only one Admin. If that person becomes unavailable you may lose access to the account's tag, so add at least one more Admin to keep tag management uninterrupted [M].
- Never telling people who owns what. Conflicting changes are possible when several users edit, so the pages advise telling all users their roles and responsibilities [M].
- Forgetting email notification settings. Notification emails go to users who have access; with several users, at least one must choose all or only critical notifications [M]. Notification preferences can currently be managed only on desktop, not in the mobile app [M]. The Google Ads Expert guidance email preference applies to your address across all accounts you can reach [M]. For Reports emails you can receive all available reports or only the ones you created [M]. For customized help and newsletters you choose all emails or none [M]. New users can opt in to marketing emails at signup by selecting Yes when confirming business information [M].

Sources: F445, F451–F453, F489, F491–F494, F498–F499, F505–F506, F508, F519–F524, F529, F531, F540, F544–F547, F594, F614, F620, F649, F730–F731, F846, F873, F442, F588–F589

#### Multi-party approval for user changes
**Multi-party approval** is a rule that makes a second person confirm a risky change before it happens. The risk it covers: one stolen or misused Admin login could add attacker accounts. Under this rule, adding or removing a user, or changing user roles, needs approval from a second administrator before it completes [M]. Linking an existing independent account to a manager account also needs secondary administrator approval [M].

When it applies and when it does not:
- It applies only when the account has more than 3 administrators [M]. Worked example: an account with 4 Admins is covered; an account with 3 Admins is not [I].
- Read-only roles and API users do not need approval [M].
- If the account drops to a single admin, the feature pauses and all pending requests are canceled; it switches back on automatically once more admins are added [M].

How a request moves:
1. One administrator starts a change. All eligible administrators in the hierarchy receive an approval email, sent to the address tied to each person's Google Ads login [M]. Suspended accounts do not receive these emails [M].
2. A reviewer opens Admin > Access and security > Security requests tab, passes a Confirm it's you security challenge, then approves or rejects [M].
3. The change takes effect only after another administrator accepts it [M]. The statuses are Complete, Denied and Expired [M].
4. If nobody acts within 20 days the request expires, counts as rejected, and must be restarted from the beginning [M].

Other details: only the administrator who started a request can revoke it, and only before someone else approves or denies it [M]. Direct administrators and owner managers of the requester get a separate notification per request; others in the hierarchy get a combined digest [M]. Google Ads Support cannot approve, deny or bypass a request for you [M], so administrators need access to their registered verification methods or requests may expire [M].

Reminder timing: the same help article gives two different reminder schedules. One passage says a pending approval triggers a single reminder email after 3 days; another says reminders for pending actions go out every 6 hours [M]. The help page itself disagrees, so plan on at least one reminder and do not rely on either schedule.

Sources: F461–F471, F472–F477, F467, F578–F582

#### Confirm it's you, 2-Step Verification and the manager-level setting
**2-Step Verification** asks for a second proof of identity after the password. Google strongly encourages it for all advertisers [M]. The second step can be a call, the Google Authenticator app, a Google prompt, a security key, or an SMS text [M]. To turn it on: Access and security, Security tab, the Verification during sign-in section, then Turn on [M]. Keep recovery options (phone number, recovery email) current [M]. If you change phones, move your Google Authenticator codes to the new one or you lose access [M]. A strong password mixes numbers, characters and case-sensitive letters [M].

**Confirm it's you** is an extra challenge inside the account. Google Ads may ask you to complete it once in 24 hours, after sensitive actions [M]. Options include a phone prompt, text code, phone call, Android device code, screen lock or fingerprint, and a security key [M]. Creating ads with a URL domain not previously used in the account can trigger it [M].

Manager admins also have an Authentication setting that can require users on sub-accounts to turn on 2-Step Verification or Advanced Protection [M]. A security mandate can limit the email domains of users invited into its hierarchy [M]. Allowed domains stop people outside your organisation being invited [M]; only Admins can add them, under Access and security > Security tab [M].

When you contact Google Ads support, use the email linked to the account and have the 10-digit customer ID ready [M].

Sources: F445–F450, F454–F456, F502–F504, F555–F557, F744–F745, F447

#### The Security Agent and moving users to business emails
The **Security Agent** is an automated reviewer inside Google Ads that watches account access and shows suggestions. It checks the email domains used on the account and flags users whose activity is unusual for them [M]. It can suggest downgrading an Admin to Standard if that person never does anything needing admin rights [M]. It asks for a passkey (a phishing-resistant sign-in method stored on your device) before big account changes [M]. Passkeys plus 2-step verification are the recommended way to secure an account [M].

Using it: open Access and security in the Admin menu and read the Security insights section [M]. Accept a recommendation, or change it when a domain or user should not be flagged [M]. Google advises checking it at least once a month [M]. Also deactivate dormant accounts that are no longer in use [M].

Moving users from personal addresses to business ones: no help page found here gives a step-by-step. The pieces the pages do describe are allowed email domains (stops invitations to outsiders), the Security Agent domain check, and the monthly access audit [M]. A workable sequence built from them is: add the business domain as allowed, invite each person with their business email, remove the personal-address user, and re-check the Security insights [I].

Scam awareness: Google never sends unsolicited messages asking for your password or sensitive information, and contacts you only from an @google.com domain [M]. Before clicking a suspicious link, copy its address and check where it goes [M]. Problems with third-party companies selling Google Ads services can be reported through a form [M].

Sources: F481–F490, F587, F500–F501, F598, F507, F503, F445

### 2.4 Linking, ownership and transfers

#### How a manager account links to client accounts
A [**manager account**](14-glossary.md#manager-account) lets one login oversee many [**accounts**](14-glossary.md#account). Linking is the act that connects a client account to a manager. Linking an existing independent account to a manager account needs secondary administrator approval when multi-party approval applies [M].

What you can see and do from the manager:
- The Related managers tab (Admin icon, then Access and security) lists managers connected to your account, but it does not show users who have access to other managers linked to your client accounts [M].
- You can hide accounts in the manager's table. Hidden accounts appear in a lighter colour alongside unhidden ones, and sub-manager accounts cannot be hidden [M].
- Canceled accounts that are no longer eligible for reactivation after an extended period do not appear in the Management page table [M].
- An account's map (accounts and sub-accounts in one tree, with clicks, impressions, costs and conversions) opens by clicking the tree icon beside the account on Sub-account settings or the Accounts page [M].
- The manager Overview Accounts card shows the 5 highest and 5 lowest performing accounts for a chosen metric [M].
- Users with access to a client account can change that client account's name, not only the manager [M].
- In very large managers the default all-accounts Campaigns view may not display and you may be asked to narrow your selection [M].

Manager-level bulk upload: a spreadsheet uploaded to many accounts at once needs a Customer ID column to say which sub-account each row affects [M]. Choose Accounts only when the sheet creates new accounts; otherwise choose Campaigns [M].

Sources: F467, F535, F625–F627, F637, F642, F847, F871, F622, F621, F549–F550

#### Ownership of a client account
Ownership says which manager has the final say over a client account. To make a manager the owner, open Managers under Access and security, use the dropdown in the Owner column and select Yes [M]. When ownership is transferred you choose one manager as the single owner, or remove all owners [M]. Only a user with administrative access to an owner manager can turn off ownership [M].

Common mistake: assuming any linked manager can take ownership away. The page says only an administrator of the owner manager can [M].

Sources: F528, F618, F619

#### Transferring a client to an agency
When a business moves from one agency to another, the account and its billing both change hands. The help page describes these rules (as of December 2026):
1. Only the previous agency, as the current paying manager, can start a Change Who Pays request [M].
2. The receiving agency can decline: select Decline and enter a reason, which the previous agency can see [M].
3. A request not actioned by its expiry date is canceled automatically [M].
4. After submission, a request is approved within 48 hours if Google Support finds no issue [M].
5. The moved account can join an existing consolidated billing setup or go into a new standalone one [M]. An agency with Sequential Liability can create new billing setups with Sequential Liability for new accounts [M].
6. Payments profiles on Loi Sapin must be handled through Google Ads support [M].

Related rule for ending your own use: only Admins can cancel an account; Standard users must ask an Admin to reactivate one [M]. Cancelation stops all ads within 24 hours [M]. Copying campaigns to a new account does not copy historical data [M].

Sources: F560–F567, F508, F499, F791, F729

#### Creating accounts: time zone, currency, and what cannot be changed later
Two settings are fixed once you create the account, so choose before spending:
- **Time zone:** used for reports, statistics and billing [M]. In standard serving accounts it cannot be changed; use a new account for a different zone [M]. Manager accounts can change their time zone once in their lifetime, and only eastward [M]. Time zones must be offset from GMT by whole or half hours [M].
- **Currency:** to pay in another currency you must create a new account and set the currency at creation [M].

Because a new account starts with no history (see copying above), picking wrongly costs you the learning data of the old account [I].

Currency reports: for managers with clients in different currencies, cost in another currency is converted at the average monthly rate for each month in the date range; a partial month uses the average of only the available days [M]. With the Converted Currency layer, converted values show below local-currency values in every cost column [M]. Converted amounts for client accounts on a single day may not always be accurate [M].

Sources: F586, F595–F596, F646–F647, F777, F872, F616, F729, F842–F844

#### Canceling an account and what happens afterward
- Cancel: Admins only [M]. Reactivate: Admins only, Standard users ask an Admin [M].
- Remarketing lists of the account are set to Closed (no new users) after cancelation [M]. About a month later their membership duration is set to one day, which removes all users; lists shared with other accounts then stop working for those accounts [M].
- A canceled account cannot be reached through the API until reactivated [M]. Its data can still be viewed by logging in, but after a long time it may become inaccessible [M].
- Money owed: postpay accounts owe the amount under Balance; monthly invoicing accounts owe the amount under Amount due; prepay accounts owe nothing [M].
- Refunds: card or direct debit refunds are typically processed within 2 weeks, then may take about 10 further business days to arrive [M]. Bank transfer refunds may take longer and some countries need an extra form [M]. If 4 weeks pass after the request, contact Google Support [M].
- Canceling one inactive account does not affect your other active accounts [M]. An account canceled for inactivity stays hidden in linked managers unless you choose to unhide canceled accounts [M]. Ads Grant accounts must have all campaigns removed before Google can cancel for you [M].

Sources: F498–F499, F508–F511, F533–F534, F633–F635, F630–F632, F530, F628–F629, F599, F687, F511, F627

#### Linking and unlinking errors
- If your email lacks admin access on an account you try to unlink, sign in with an admin account, or ask an existing admin to grant admin rights or unlink for you [M].
- If a Salesforce link error persists after fixing the cause, wait 24 hours or unlink and relink the accounts [M]. Lead conversions cannot be imported from Salesforce if the leads lack the GCLID column [M].
- After linking locations, syncing can take 24 to 28 hours to show [M].
- Shared audience segments can take up to 48 hours to appear in linked sub-accounts [M]. Segment owners choose which accounts can use their segments from the Audiences page in the Shared library [M]. Video, Floodlight-based and licensed segments cannot currently be shared [M]. Share only where the owning accounts have permitted it and no agreement is broken [M].
- The Google Play account link request must be approved from the Google Play Developer account [M].

Sources: F617, F558, F748, F551, F606, F518, F695, F605, F577

### 2.5 Product linking

[**Product linking**](14-glossary.md#product-linking) connects your Google Ads account to another Google or partner product so data can flow between them. The links below are the ones the help pages describe. For every link, check which permission you need first, because the person doing the linking needs rights in both places.

#### Permissions and data flow at a glance

| Link | Permission needed | Data into Google Ads | Data out of Google Ads |
|---|---|---|---|
| Google Analytics 4 (GA4) and Firebase | Edit permission on the GA4 property; owner of the Firebase project [M]. Admin on the Google Ads account to import conversions [M]. | Web or app key events as conversions; GA audiences; GA columns in reports [M]. | Click and cost data become available in Analytics [M]. |
| Google Analytics via a manager | Link through the manager account [M]. | Managed accounts see data for properties linked to their manager [M]. | Same as above [M]. |
| YouTube channels | Data collection must be on while linking [M]. | YouTube viewer segments, usable once they have at least 100 viewers [M]. | None stated. |
| Google Marketing Platform (GMP) organization | Admin on the Google Ads account and member access on the GMP organization [M]. | None stated. | User lists for a combined user audit report [M]. |
| Google Play | Request approved from the Google Play Developer account [M]. | Not stated in the pages found. | Not stated. |
| Skillshop | Link from the Skillshop account holding the certifications [M]. | None. | Counts certifications toward Partner requirements [M]. |

Sources: F699, F701, F707–F710, F715–F717, F719, F730, F704–F705, F638, F641, F577, F645, F727, F608, F717

#### Google Analytics 4 and Firebase
Why link: Analytics sees what people do on your site after the click, while Google Ads sees the click and cost. Linking joins the two. Linking makes Google Ads click and cost data available in Analytics, and makes Analytics goals and transactions (older Universal Analytics terms) available in Google Ads [M]. For GA4 properties you measure web or app key events, and Google Ads can create conversions from those key events once linked [M].

Steps to link GA4 [M]:
1. In Data manager, click + Connect Product. Users with Edit access to GA properties, or who own Firebase projects, see a list of available properties and projects.
2. Pick the property and confirm.
3. Switch on the toggle if you want GA audiences published to the linked Google Ads account; this setting can be changed any time in Google Analytics.
4. Later, manage the link from Connected products via Manage & link.

What to expect: GA data usually imports in under an hour, longer for larger accounts [M]. To see GA data in Google Ads reports, add GA4 columns [M]. The app and web metrics toggle imports GA app and web metrics [M]. Creating conversions from Google Analytics may not be available for every property [M]. Firebase links migrate automatically when a Firebase project is upgraded to GA4 [M], and Google Ads accounts stay linked when a GA account administrator moves a property to another Analytics account [M].

Permissions detail: the property permissions must show Edit for the email tied to the Google Ads account [M]. The admin and Edit permissions are needed only for the linking step and can be removed after the link exists [M]. Imported Analytics data is subject to the Google Ads terms of service [M].

Linking through a manager: once a managed account is linked through the manager, remove direct Analytics links except in listed exceptions [M]. Individual accounts under a manager link can still change which Analytics view they import site stats from, and can import goals and transactions directly after linking [M]. Removing the direct link of an account that owns an Analytics remarketing list would close that list [M]. Display impressions in Multi-Channel Funnels are not supported when linking through the manager [M].

Unlinking has costs: remarketing lists based on the link close [M]; goals and transactions stop importing [M]; new sessions from Google Ads clicks then show as (not set) in reports [M].

Google reports that linked customers show a 23% conversion increase and 10% lower cost per conversion; the page presents this as a correlation, not proof that linking causes it [M]. Choosing one Analytics view for site engagement metrics is recommended but optional [M].

Sources: F699–F702, F707–F719, F845, F648, F623–F624, F608–F612, F697–F698, F813–F814, F815–F817, F730–F731

#### Audience data segments and the tag
A **data segment** is a list of people (for example, website visitors) that you can use to target or adjust bids. Facts from the help pages:
- The data segment tag goes on every page of the site [M]. If the Google tag is not implemented correctly, visitors are not added to segments, which may limit or stop ads [M].
- A website-visitor or app-user segment needs at least 1,000 cookies before it can tailor Search ads [M]. Membership is capped at 540 days [M].
- Example: raise a Search bid 25% for visitors who visited in the last 30 days [M]. A case study on the page reports a 161% conversion rate increase and a 22% sales increase after targeting past visitors with Search ads [M]; it is one advertiser's result.
- YouTube segments need your channels or videos linked first; they can be pre-filled with users who matched selected actions in the past 30 days, or start empty; they become usable at 100 viewers [M].
- Combining many targeting methods can restrict impressions heavily, so keep targeting broad [M].

Sources: F693, F696, F691, F690, F692, F803, F615, F525, F705, F839

#### Google Marketing Platform organization link
Linking a Google Ads account to a GMP organization needs admin access on the Google Ads account and member access on the GMP organization [M]. The linked organization automatically gets administrative ownership of the Google Ads account [M]; the manager permission level can only be lowered by unlinking [M]. Users on the linked account join the organization with the User role [M]. GMP user admins can view and revoke Google Ads user access, but not add users [M]; they can revoke access to both GMP and Google Ads from one place [M]. Linking also allows a user audit report across both [M]. Unlinking any product from an organization needs admin access to that product [M]. To unlink inside Google Ads: Linked accounts, Manage and link under Google Marketing Platform, then Unlink [M].

Sources: F536–F538, F638–F641, F725–F726

#### Skillshop and Partner requirements
Linking Google Ads and Skillshop accounts is the only way individual certifications count toward a company's Google Partners requirements [M]. One Skillshop account can link to several Google Ads emails but only one set of certifications counts [M]; a second Skillshop user cannot link to an already linked address until the first link is removed [M]. A user with several Skillshop accounts links from the one with the certifications [M]. Certifications are one requirement of the Partner badge [M]. If you stop meeting requirements you have 60 days before losing benefits [M]. Partners benefits are not available in every country [M]; to receive all of them set Newsletters, Performance reporting and Special offers to Receive all [M].

Sources: F539–F543, F643–F645, F727, F728, F848, F849

#### What order to link in
No help page found gives a required order. Reasoning from the permissions: (1) make sure the people who will link hold Edit or owner rights on the other product, since those rights are needed only at link time [M]; (2) link at manager level before individual accounts so direct links are not duplicated [I]; (3) link Analytics before creating conversions from its key events, because those conversions appear only after linking [M]; (4) check that conversions carry values before relying on value-based bidding, since a conversion with no value is treated as zero value [M].

Sources: F610, F608, F715, F852

### 2.6 Core metrics and formulas

All the metrics below chain from one another, so this section uses a single set of numbers throughout. These are invented round numbers for teaching, not benchmarks [I].

**Worked data set:** an online shop's Search campaign in one week: 10,000 impressions, 400 clicks, cost $320, 20 conversions, total conversion value $1,800 [I].

#### The chain from impression to ROAS

| Metric | Plain meaning | Formula | With the data set [I] |
|---|---|---|---|
| [**Impression**](14-glossary.md#impression) | One time your ad is shown | counted by the platform | 10,000 |
| [**Click**](14-glossary.md#click) | One time someone clicks the ad | counted by the platform | 400 |
| [**CTR**](14-glossary.md#ctr) (click-through rate) | Share of impressions that become clicks | clicks / impressions | 400 / 10,000 = 4% |
| [**CPC**](14-glossary.md#cpc) (cost per click) | Average price paid per click | cost / clicks | $320 / 400 = $0.80 |
| [**Conversion**](14-glossary.md#conversion) | A customer action you count as valuable | counted by conversion tracking | 20 |
| [**Conversion rate**](14-glossary.md#conversion-rate) | Share of clicks that become conversions | conversions / clicks | 20 / 400 = 5% |
| [**Cost per conversion**](14-glossary.md#cost-per-conversion) | Average cost of one conversion (CPA) | cost / conversions | $320 / 20 = $16 |
| [**Conversion value**](14-glossary.md#conversion-value) | Money value you assign to the conversions | sum of values sent | $1,800 |
| [**Average order value**](14-glossary.md#average-order-value) (AOV) | Average value per conversion | conversion value / conversions | $1,800 / 20 = $90 |
| [**ROAS**](14-glossary.md#roas) (return on ad spend) | Conversion value earned per unit of cost | conversion value / cost | $1,800 / $320 = 5.63, or 563% |

Defining the terms: conversions are customer actions you consider valuable, such as purchases, signups, page visits or leads [M]. The help pages define conversion rate as conversions divided by interactions, with the example of 50 conversions from 1,000 interactions giving 5% [M]. The platform's help pages found do not spell out the formulas for CTR, CPC, ROAS or AOV, and the plain definitions of impression and click are also not given; the formulas above are standard arithmetic [I]. One of the platform's recommended video-testing metrics is named "conversion value per cost", which is ROAS under a different label [M].

Why the numbers are linked: cost per conversion equals CPC divided by conversion rate. Check: $0.80 / 0.05 = $16 [I]. So cost per conversion falls when clicks get cheaper or when more clicks convert. The help pages show this: a conversion rate of 2% can still give a lower cost per conversion of $5 if clicks are much cheaper [M]; the implied CPC is 0.02 x $5 = $0.10 [I]. This is why conversion rate alone does not tell you whether performance improved, and why a conversion rate can look worse after switching to Target CPA (an average across all clicks, including the extra ones it buys) [M]. Judging ads by CTR or conversion rate alone can mislead; look at incremental impressions, clicks and conversions for whole ad groups and campaigns [M].

Where they appear: as columns in the account's tables. Common mistakes: reading ROAS as profit (it ignores your costs of goods; see section 2.7), and comparing CPC across campaigns of different types without looking at conversion rate [I].

Sources: F495, F800, F776, F829–F831, F810, F809, F782

#### Conversion value and why it needs to be real
Each conversion's value should be greater than the amount you spent to get it [M]. If no value is passed for a conversion, Google treats it as zero [M], which pulls ROAS toward zero and starves value-based bidding of information [I]. Hotel campaigns, for example, need purchase values for the full booking amount and the 'value' and 'currency' parameters in the tag [M].

#### Counting method: One versus Every
The conversion counting setting decides how many conversions a single click can produce. With One, only one conversion value is counted even if the customer converts again [M]. With Every, each one counts. Google recommends Every for transaction-specific values with Smart Bidding such as ROAS [M].

Worked example: one click leads to two purchases, $50 then $70 [I]. Every records 2 conversions worth $120; One records 1 conversion with a single value [I].

This is also why conversion rate can exceed 100%: when more than one conversion action is tracked or every conversion is counted, it can pass 100% [M]. Example: 30 clicks with 33 counted conversions gives 110% [I].

Conversions versus all conversions: the help pages found do not state the exact difference between the Conversions column and an "all conversions" column; see "What is not known".

Sources: F746–F747, F801, F852, F858, F860, F782

#### Modeled conversions
Not every conversion can be observed (for example, when a person declines tracking). Google separates ad interactions into those with a clear observable link to a conversion and those without one [M]. Modeled conversions count toward total reported conversions only when Google has high confidence the ad led to the conversion [M]. Google does not provide modeling when there is not enough data to model confidently [M]. To keep the model accurate it uses holdback validation: a subset of observed conversions is compared against the model's output [M]. Google tests modeling changes in experiments before rollout and says it communicates when advertiser data are significantly affected [M].

Sources: F553, F739–F741, F661–F662

#### Conversion delay and reading time windows
Conversion delay is the gap between a click and the conversion it causes. Rules from the help pages:
- Analyse a time range at least as long as the conversion delay, then drop the most recent click data, which is likely missing conversions [M]. Example: if buyers usually convert within 7 days, a 3-week window should end 7 days ago [I].
- For rules based on conversions, use long lookback ranges because conversions can take up to 30 days to appear [M].
- Set a new Target ROAS from the previous 4 weeks of historical ROAS, excluding conversion delay [M]. Using the data set, if all 4 weeks looked like this week, the starting target is about 563% [I].
- Change targets gradually; larger moves may be justified when conversion rate and volume differ a lot [M]. After a goal change, Smart Bidding adjusts over the next one to two conversion cycles [M].
- For Target ROAS campaigns, success is average ROAS meeting the target; if it does not, the target may be set too high [M]. For budget-limited campaigns, reduce the daily budget to cap spend, not the target [M].
- Wait for at least 100 conversions before judging cost per conversion in App campaigns [M]. Experiment results need at least 100 data points for conversion metrics and 50 conversions per arm for conversion-based bidding [M].
- Give Maximize clicks a few days or weeks before judging [M].

Sources: F834–F835, F794, F756–F759, F837–F838, F836, F832, F752–F753, F824

#### Currency in reports
See the currency conversion rules in section 2.4: costs in other currencies use the average monthly rate, so a ROAS built from converted values can differ slightly from the local-currency one [M][I].

Sources: F842–F844, F616

### 2.7 Unit economics `[I]`

Unit economics means working out, before you spend, how much one sale earns you and therefore how much you can afford to pay to get it. The platform's help pages do not teach this arithmetic; they only give the settings that consume its results (bid targets, bid adjustments, commission bids). The arithmetic below is our own reasoning from plain definitions `[I]`, and each setting it feeds is taken from the platform's pages.

#### Average order value
**Average order value** ([**AOV**](14-glossary.md#average-order-value)) is the average amount of money one order brings in: total revenue divided by the number of orders `[I]`.

Formula: AOV = revenue ÷ orders.

Worked example `[I]`: a shop takes 120 orders worth $9,600 in a month. AOV = $9,600 ÷ 120 = $80 per order.

Where it appears: Google Ads does not show a column called AOV in the pages we have; you derive it from conversion value (the money amount you assign to a conversion) divided by conversions `[I]`. Decision it drives: AOV sets the ceiling on what one order can pay for ads (see below). Common mistake: using the price of your best-selling item instead of the average across all orders.

#### Margin
**Margin** (gross margin) is the share of each sale's price that is left after the direct costs of the sale (product cost, packaging, shipping, payment fees) `[I]`.

Formula: margin = (order value − direct costs) ÷ order value.

Worked example `[I]`: an $80 order with $48 of direct costs leaves $32. Margin = $32 ÷ $80 = 0.40, or 40%.

Common mistake: counting revenue as if it were profit. Revenue is what customers pay; margin is what remains to pay for ads and everything else.

#### Break-even ROAS and maximum cost per conversion
**ROAS** (return on ad spend) is conversion value divided by ad cost. **Break-even ROAS** ([**break-even ROAS**](14-glossary.md#break-even-roas)) is the ROAS at which the ad spend uses up the whole margin, leaving zero profit on the sale `[I]`. The **maximum cost per conversion** is the most you can pay for one conversion without losing money `[I]`.

Why it works: if ads cost $1 and you want to break even, the $1 of ad cost must equal the margin earned on the revenue it produced. With margin m, each $1 of revenue earns m, so you need revenue of $1 ÷ m per $1 of ad cost `[I]`.

Formulas `[I]`:
- break-even ROAS = 1 ÷ margin
- maximum cost per conversion = AOV × margin

Worked example `[I]`, using the order above (AOV $80, margin 40%):
1. Break-even ROAS = 1 ÷ 0.40 = 2.5. Every $1 of ad cost must return $2.50 of conversion value.
2. Maximum cost per conversion = $80 × 0.40 = $32.
3. Check: 100 conversions at $32 each cost $3,200 and bring $8,000 of value. $8,000 ÷ $3,200 = 2.5, and the margin on $8,000 is $3,200, so profit is $0.

A different margin changes the answer a lot: at 25% margin, break-even ROAS = 1 ÷ 0.25 = 4.0 and the maximum cost per conversion falls to $80 × 0.25 = $20 `[I]`.

Limits of this calculation `[I]`: it ignores repeat purchases, refunds and fixed costs. Treat the result as the break-even line, not the target; a target above the line is what leaves profit.

Reading ROI the platform's way: in the platform's own ROI example, a 50% return means $1.50 comes back for every $1 spent `[M]`. If ad cost is the only cost counted, that is a ROAS of 1.5 `[I]`.

#### Where the numbers feed the product
- **Bid adjustments for information ROAS misses.** The platform says to use bid adjustments only for information a ROAS calculation misses, such as profit margin `[M]`. A bid adjustment is applied on top of the maximum CPC bid limit `[M]`, so margin differences between products can be encoded this way.
- **Target CPA and target ROAS.** The maximum cost per conversion above is the natural ceiling for a target CPA (target cost per action), and break-even ROAS the floor for a target ROAS `[I]`. If the target CPA is far below the campaign's historical average CPA, the platform says to raise it, because it may be unreachable with reasonable traffic `[M]`. If the budget is too low for the target, increase the budget or lower the target `[M]`.
- **Changing strategy.** When moving from Target CPA to Target ROAS, the platform says to keep Target CPA for about 1 to 2 conversion cycles while Smart Bidding trains, and that Smart Bidding adjusts to a new target over the next 1 to 2 conversion cycles `[M]`. A platform blog says advertisers moving from target CPA to target ROAS could on average raise conversion value by 14% at the same return on ad spend, based on Google internal data (Global, February 2023) `[M]`.
- **Few creative changes.** If you change all creatives weekly in an ad group, the platform says to use Maximize conversions instead of Target CPA or Target ROAS `[M]`.
- **Commission bidding (hotels).** A commission bid is a percentage of booking value. The 'value' parameter sets the amount used to compute the commission cost of each conversion `[M]`. Example: a 12% commission bid on a $450 USD booking costs $54 USD when the traveler books `[M]`. With a 10% cancellation rate and a goal to spend 12% of booking value, the commission bid should be 10.8% `[M]`; the arithmetic is 12% × (1 − 0.10) = 10.8% `[I]`. Commission costs are billed as of the date of the query `[M]`, conversion adjustments can restate or retract conversion values `[M]`, and the platform advises against changing the commission bid more than once every few weeks `[M]`.

#### Common mistakes with unit economics
- Judging ROAS on the most recent days. Google Ads credits a conversion to the day of the ad click, so recent data is likely missing later conversions `[M]`.
- Mixing currencies. The Converted Currency layer in reports cannot be used with All time or any date before May 2003 `[M]`. In the platform's example, the March average conversion rate of 1.1 is applied to 40 GBP of March cost `[M]`, giving 44 in the converted currency `[I]`.
- Letting the conversion setup drift. New conversion actions should not be marked primary or account default until they are created, reporting correctly and verified `[M]`. To change the conversion goal, set the new goal as the account level default or change which actions are primary `[M]`. If conversion tracking is removed, ads in campaigns using Target CPA bidding stop running until tracking is enabled again `[M]`.
- Optimizing to shallow conversions when you have enough data for deeper ones: for enough conversions, the platform suggests target CPA or maximize conversions optimized to shallow conversions `[M]`.

Sources: F902, F903, F907–F911, F918, F931, F933, F934, F943–F945, F966–F968, F973, F993, F1030, F1047, F1179, F1279

### 2.8 Benchmarks and cost trends

A **benchmark** is a published average of a metric across many advertisers. The platform's help pages found for this module publish no industry benchmarks for cost per click ([**CPC**](14-glossary.md#cpc)) or [**conversion rate**](14-glossary.md#conversion-rate); every benchmark below comes from a third party.

#### Why a benchmark is not a target
A benchmark averages advertisers with different margins, products and conversion definitions `[I]`. A business whose break-even ROAS is 2.5 gains nothing by matching an industry average that was earned at a different margin `[I]`. Use a benchmark only to ask whether your number is unusual, then use your own unit economics (section 2.7) to set the target `[I]`.

Three platform facts also limit any benchmark comparison:
- Google Ads credits a conversion to the day of the ad click, so any window that includes recent days is incomplete `[M]`.
- Smart Bidding adjusts bids by device, local time of day, day of week, browser, operating system, interface language, location down to city level and the actual search query text `[M]`, so average CPC differs by many hidden dimensions.
- Conversion modeling uses calculations from observed data across dimensions such as location, time and browser `[M]`, so some reported conversions are modeled rather than counted `[M]`.

#### Numbers the platform publishes that are floors, not benchmarks
- Commerce media campaigns: the platform recommends a minimum daily budget of $40+ USD `[M]`. This guidance does not cover ordinary Performance Max campaigns; the platform's page is scoped to commerce media only `[M]`. App promotion and local store visits and promotions objectives cannot be used for commerce media campaigns `[M]`.
- Keyword Planner forecasts refresh daily using data from the last 7 to 10 days, adjusted for seasonality `[M]`.

Sources: F966, F978, F998, F1056, F1057, F1165, F1202–F1206, F1248

### 2.9 Automated rules

An **automated rule** ([**automated rule**](14-glossary.md#automated-rule)) is a saved instruction that makes Google Ads change something in your account, or email you, whenever conditions you chose are met, on a schedule you chose `[M]`. It acts on your behalf without you opening the account.

Do not confuse it with automated bidding. Smart Bidding is the platform's machine-learning bid system that sets a bid for each auction (the platform says more than 80% of advertisers use automated bidding) `[M]`; it learns at the search query level, not only by where a keyword sits in your structure `[M]`. An automated rule is a simple if-then you write yourself and it does not learn `[I]`.

#### Where rules live and their limits
- Create and manage rules from the tools icon under Bulk Actions, then Rules `[M]`. You can also click the 3-dot icon on a page and select Create an automated rule `[M]`; for a label rule, click the 3-dot icon above the statistics table `[M]`.
- A manager account allows 100 active automated rules per user, and rules can run on up to 1,000 accounts `[M]`. A rule counts as active only if it is enabled and is not a one-time rule that has already run `[M]`.
- A rule across several accounts must use one currency; once a currency is picked, accounts in other currencies cannot be selected for that rule `[M]`.
- With more than 500 accounts in a manager account, you must filter the Campaigns page to the accounts holding the campaigns you want to change `[M]`.

#### Conditions, actions and timing
A rule has three parts `[I]`: what it applies to (campaigns, ad groups, keywords, ads), the condition (for example cost over a threshold), and the action (pause, raise or lower a bid or budget, change a final URL, apply a label, or send an email) `[M]`. Examples the platform gives: a keyword rule can run daily at any time using the previous 30 days of data `[M]`; for a final URL rule you choose whether the change applies to URLs on all devices or only the mobile final URL `[M]`.

Timing: rules usually run within 2 hours after their conditions are triggered, so a rule set for 9 a.m. may run any time until 11 a.m. `[M]`.

#### Common recipes
1. **Email alert when cost passes a threshold.** Set the rule to send an email when campaign cost passes your number; the platform's example uses frequency Daily at 12:00 PM with data from the same day `[M]`.
2. **Budget by day of week.** Rules can raise or lower campaign budgets by day of week `[M]`. To return to the original value you must reverse the change by the correct percentage: raise 50% on Tuesday and lower 33.3% on Wednesday `[M]`. Check: 1.50 × 0.667 ≈ 1.00 `[I]`. Lowering by the same 50% would leave only 75% of the original: 1.50 × 0.50 = 0.75 `[I]`.
3. **Bid by time of day.** Raise a bid 25% at about 6:00 PM and lower it 20% at about 10:00 PM to return to the original value `[M]`; check: 1.25 × 0.80 = 1.00 `[I]`.
4. **Hold an average position range.** To target positions 3 to 5, one daily rule raises bids when average position drops below 5 and another lowers bids when it rises above 3 `[M]`.
5. **Bid only for good keywords.** Consider raising bids only for keywords with a good Quality Score, for example 6 or higher `[M]`.

#### Safety habits the platform recommends
- Set a maximum bid when raising bids to the top-of-page CPC, or for high-converting audience groups, and a maximum budget when increasing budgets automatically `[M]`. Without a cap a rule that runs daily compounds: three 25% raises give 1.25 × 1.25 × 1.25 ≈ 1.95 times the starting bid `[I]`.
- Make small changes, such as 5% increases or decreases, and watch performance before larger ones `[M]`.
- Daily rules that change bids across a whole account need careful setup `[M]`.
- Use Preview first: it only verifies the rule, shows scheduled run times and changes for the first selected account, and makes no permanent changes `[M]`.
- Set appropriate limits so rules act on enough data, and review the logs occasionally `[M]`. Monitor rules often and refine them `[M]`.
- Every run adds an entry to the logs table (Rule History under Tools, Bulk actions, Rules) `[M]`.

#### Related tools that also change accounts
| Tool | What it does | Limits |
|---|---|---|
| Scripts | Saved code that can be scheduled once, daily, weekly or monthly at a chosen hour `[M]` | Changes made by your scripts cannot be undone `[M]`; to turn one off click Options then Disable `[M]` |
| Bulk upload | Spreadsheet changes to many items `[M]` | A scheduled upload is not processed until its schedule runs, and can take up to one hour `[M]`; details are viewable only for uploads from the past 90 days `[M]`; download with Editable columns for Bulk Upload checked, keep a copy of the original, and note a download may omit some editable fields `[M]` |
| Bulk edits in the interface | For example Edit can change description, headline, display path or final URL of expanded text ads `[M]` | Use Preview, then Apply, for budget changes `[M]`; Recent bulk edits shows the last 90 days `[M]` |
| Google Ads mobile app | Pause, enable or edit budgets or bids for campaigns, ad groups and keywords `[M]` | Can send custom alerts such as low budgets or disapproved ads `[M]` |
| Change history | Shows who changed what; the User column shows the email of the person who changed it in the interface `[M]` | Keep changes to fewer than 2,000 entities to see all details `[M]` |

#### Common mistakes
- Changing things the learning period depends on. During the learning period, do not change conversion windows or counting options, targeted app install or in-app event settings, or make major geographic targeting changes `[M]`.
- Stacking multiple large manual bid increases on an already high base keyword bid, which can produce unreasonably high bids `[M]`.
- Setting CPC bid limits too low, so the bid strategy may not reach its goal `[M]`.
- Replacing creatives too often: changing creatives can cause a temporary performance shift while new ads build history `[M]`. Resume paused creatives instead of uploading the same one again, and do not delete ads you plan to relaunch `[M]`. An ad that has been edited cannot go back to its original version, and a removed ad cannot be re-enabled `[M]`.
- Editing with an old Google Ads Editor: use version 12.4 or higher or it may delete some earlier URL and parallel tracking changes `[M]`.
- Reorganizing an account after many campaigns and ad groups exist, which can wipe out accumulated data and hurt performance `[M]`.
- Changing a shared segment without checking who uses it: any change is applied in every account that uses it, and only the owner can edit it `[M]`.
- Using labels carelessly: labels can be customized and changed any time `[M]`; a label filter uses up to 3 labels and by default shows items with any of them, or you can filter for all or none `[M]`; removing a label entirely takes it off all accounts and deletes it permanently `[M]`.

Sources: F982, F1004, F1007, F1008, F1009, F1010–F1019, F1020–F1022, F1023, F1024, F1025, F1026, F1029, F1031, F1032, F1035, F1038, F1039–F1045, F1070, F1074, F1102, F1159, F1002, F1003, F1174, F1189, F1190, F1250–F1252, F1253, F1261–F1263, F1265, F1000, F1151, F1249, F904, F983, F1192, F1193, F1099, F1100, F925–F929, F984, F1069, F976, F1101

### 2.10 Location groups and business data

A **location group** is a named set of your business locations that you attach to a campaign or ad group, instead of attaching all of them `[M]`. Locations come from a **location source**: your Google Business Profile (the free listing of your business on Google Maps and Search), chain stores, or Google Maps itself `[M]`.

#### How a location group is built
1. Link a location source so that location assets (the stored location records the account can show in ads) are enabled and locations are syncing `[M]`. Google recommends linking the source at account level and using location groups at campaign or ad group level `[M]`.
2. Open Location Manager, found under the Shared library drop-down in the Tools menu `[M]`.
3. Create the group and choose how locations enter it `[M]`:
   - **All locations** associates every location in Location manager with the selected campaign or ad group.
   - **Business name filter** syncs only listings whose business name matches exactly, so the exact name must be typed.
   - **Label filter** limits synced locations to up to 3 labels; multiple labels combine with OR, so a location with either label or both syncs. Labels must already exist on the Business Profile locations. A label change in Business Profile syncs to Google Ads, and locations that lose the label are removed from the group.
   - **Attributes filter** automatically includes future locations that match the selected attributes.
4. Alternatively create groups in bulk from a .CSV or .xlsx file; for address rows, state, postal code and phone number are optional `[M]`.

Business Profile filters can be added later only in Location Manager once the profile is linked at account level `[M]`.

#### Linking limits
- Linking Google Maps locations is capped at 10 locations at a time `[M]`.
- To add chain stores, select the countries where the chain exists, select the chain and save; affiliate locations allow Chains with either Auto or General Retailers `[M]`.
- Requesting access to another Business Profile manager account requires that account's owners to approve the link in Google Business Profile `[M]`.

#### Mistakes and consequences
- Deleting a location group affects every campaign that uses it `[M]`.
- Typing a business name that differs slightly means nothing syncs `[M]`; applying labels in Google Ads before they exist in Business Profile does nothing `[M]`.
- Bid adjustments by location need a targeted location to exist first `[M]`. Smart Bidding can adjust bids down to the city level even if location is set higher `[M]`.
- Hotel Ads campaigns can target and exclude whole countries and areas within a country, such as regions, states, cities or postal codes, but cannot be targeted by radius `[M]`; hotel state can subdivide hotels only after they are subdivided by country or region `[M]`.
- Maps placements serve only when a non-affiliated location extension is enabled on the account `[M]`.
- 'Your data' audiences in Search campaigns target people who previously interacted with the business `[M]`.

Sources: F922, F1053–F1055, F1056, F1058, F1059, F1067, F1077–F1093, F1195–F1197, F1280, F1282, F1283

### 2.11 Planning and account tools

This section is a tour of tools you will meet outside daily campaign management. Each paragraph says what it is for and the limits the platform states.

#### Where the tools are
- Bid strategies are in the Tools menu `[M]`; a strategy can show as invalid for three reasons, one being that it is no longer available `[M]`.
- Audience manager is under the Tools icon, then the Shared library drop-down `[M]`; audience reporting with demographics, segments and exclusions is under Audiences in the Campaigns menu `[M]`.
- Keyword Planner and Performance Planner are under Planning; App advertising hub is in the Planning drop-down and opens on the App Connect tab `[M]`.
- Report editor sits in the Campaigns menu and opens the Report Generator `[M]`.
- In the mobile app the navigation menu at the top of the home screen holds billing and payments, settings and help; on the Campaigns, Ad groups, Ads, Keywords or Opportunities screens swipe right from the far-left side `[M]`. Paused campaigns have a grey background there `[M]`.

#### Keyword Planner
A tool for finding keyword ideas and forecasts `[M]`.
- Basic features such as Get ideas for new keywords require completed account setup with billing information `[M]`.
- Each keyword must be 80 characters or fewer and no more than 10 words; an uploaded file needs one column headed Keyword `[M]`.
- Forecasts refresh daily from the last 7 to 10 days of data, adjusted for seasonality; Google recommends planning keywords weekly when markets change `[M]`.
- Entering a keyword and a URL can return more ideas than a URL alone; text inside hyperlinks on a website is not used `[M]`.
- Sensitive categories such as health or finance are often blocked by Google's advertising and privacy policies `[M]`.
- Data can differ within one child account depending on whether you logged in directly or through the manager account `[M]`.
- Google suggests tightly themed keyword lists of 20 to 30 terms `[M]`. Ideas can be filtered by bid, for example to those where bids under $1 may reach the top of the page `[M]`. Auto-organized ad groups are not applied until you upload them `[M]`.

#### Performance Planner
Builds plans that forecast results `[M]`. Only campaigns that can be forecasted can be added; conversion rates cannot be adjusted in a plan; the Compare button compares the forecast with previous periods `[M]`.

#### Report Generator
Builds a report from a written prompt using Google AI, considering more than 500 metrics `[M]`. It works only in English `[M]`. Manager-account support is limited, allowing prompts that span multiple accounts `[M]`. Tips: include a date range and list the metrics wanted; follow-up questions update existing reports; changes can be rolled back or re-applied one step at a time `[M]`. Prompts can be rejected as invalid, for example if inappropriate or unrelated to Google Ads `[M]`.

#### Experiments and testing
- Create experiment campaigns with the same start date, pick campaigns that differ in only one variable, and use a 50% traffic split for the best comparison `[M]`. A custom experiment starts with 2 arms and can have up to 10 `[M]`.
- Testing budget as a variable is not recommended at this time; after a significant winner you can pause the other arms and move all budget to the winner `[M]`. End an experiment from the Experiments page by hovering over it and clicking End experiment; unpaused campaigns in a non-ended experiment may keep serving on restricted traffic `[M]`.
- Experiments can only use Demand Gen campaigns here, and A/B sync does not update Demand Gen budgets `[M]`. Video enhancements do not always produce new videos `[M]`.
- Test only a few elements at a time, keep variations similar, record findings and do not repeat tests completed six months ago `[M]`.
- Video Testing aims for an even impression split across arms; one arm is chosen at random for each auction; it currently works only for App campaigns for installs on Android and iOS `[M]`.

#### Demand Gen channels
Demand Gen optimizes for the best channels, so some may serve at lower than expected volumes `[M]`. Including the Google Display Network lets it reach over 90% of the global internet population across more than 3 million sites and apps `[M]`. Manual channel selection offers YouTube, YouTube in-stream, YouTube in-feed, YouTube Shorts, Discover, Gmail, Maps and Google Display Network `[M]`. YouTube Engagement campaigns run only on YouTube even when all Google channels are selected `[M]`.

#### Data segments and YouTube audiences
When adding a data segment to ad groups or campaigns choose Smart default, Targeting or Observation `[M]`. A YouTube-user segment has a maximum membership duration of 540 days; with 30 days, users stay for at most 30 days `[M]`. Channels or videos made for kids or with sensitive content are not eligible; segments from linked creator videos cannot be shared with other accounts `[M]`.

#### Creator partnerships
YouTube Creator Partnerships (Tools menu, Overview tab) offers Creator Search, Overview and Lists to all active accounts registered in a country where the YouTube Partner Program is available `[M]`. The Overview may show creators labeled Mention your brand, whose videos may be sponsored or organic `[M]`. You must obtain rights to use a creator video as an ad, which may need a separate agreement `[M]`. Shared codes work for public and unlisted videos but not private ones, and creators must generate and distribute them one-to-one per video `[M]`. Linked videos and requests are checked in Data Manager `[M]`. Minimum spend requirements and Large Customer Sales or Google Customer Solutions assignment no longer apply to these features `[M]`.

#### App tools
Custom store listings not rolled out to 100% of the target audience are not compatible `[M]`. Ads-targeted listings currently serve only on the Google Display Network, with no granular reporting, take priority over country-targeted ones by default, and for video ads serve only if the entire video is watched `[M]`. After Google Play approval a listing can take up to 6 hours to appear; if it shows None, check the Google Play developer profile ID matches the linked account `[M]`. For deep links, host Android assetlinks.json at https://yourdomain.com/.well-known/assetlinks.json; the iOS apple-app-site-association file may be at either listed path, must be served as application/json, must not be gzipped, and can take up to 48 hours to propagate `[M]`.

#### Tracking templates and URLs
A tracking template is optional and used only when you use tracking; most advertisers do not need one `[M]`. Use https:// in it; redirects must be server-side; cross-domain redirects with Upgraded URLs go in the tracking template field, not the Final URL `[M]`. Changes take 24 to 48 hours to show in serving and tracking set at ad, keyword or sitelink level goes through review `[M]`. The Final URL is required for every ad `[M]`; policy requires display URL and landing page within the same website `[M]`. Parallel tracking is optional for hotel campaigns `[M]`. Third-party serving tools limit the data Google can see and optimize toward `[M]`.

#### Carbon Footprint report
A report of estimated emissions from your advertising, requestable by advertisers using DV360, CM360, SA360 or Google Ads `[M]`.
- Limits: 5 requests per day per advertiser and 10,000 per day across all advertisers; if any one account ID is wrong or lacks access, the whole report is not generated; if it does not arrive within 10 days after a second request, contact Customer Support `[M]`.
- Data: updated monthly (a request on the 20th includes the previous full month); for Google Ads location-based data starts January 2024 and market-based data July 2024, and for DV360, SA360 and CM360 both start July 2024 `[M]`.
- Method: GHG Protocol Scope 2 location-based (hourly grid factors, ignoring Google's renewable and carbon-free contracts) and market-based (annual factors, scaling factor refreshed yearly); Customers building annual Scope 3 inventories will likely find market-based most useful `[M]`. Missing Electricity Maps data falls back to IEA country annual averages; CDN locations use an industry average PUE (power usage effectiveness, a data-center efficiency ratio) `[M]`. Active machine power is split by each service's share of CPU use that hour; equipment embodied emissions spread over 4 years, facilities over 20; onsite fuel updated yearly `[M]`.
- Output: monthly figures per account ID in kgCO2e with Scope 1, 2 and 3 totals `[M]`.
- Limits of meaning: not third-party verified; method updates can change current and previous figures; excludes data transmission, media production, end-user devices, ISP networks and grid-facility embodied emissions; zero-emission claims for clean energy apply only when generated and used in the same region within a reasonable timespan `[M]`.

#### Referral program
You must be an active customer in good standing, not flagged for fraud, and billing country must match the referee's account country `[M]`. Not every advertiser can earn credit, and some accounts can refer but not receive credit `[M]`. Credit is added 30 days after the referred customer begins spending, with a minimum spend in some markets `[M]`. You can earn up to 10 credits per year across all your accounts; credits cannot be transferred and expire 60 days after being granted `[M]`. A pending referral not meeting requirements is removed from the dashboard `[M]`.

#### Google Partners and Skillshop
Partner or Premier Partner status is optional, judged on Performance, Spend and Certifications `[M]`; requirements are checked daily and the badge or Skillshop certification can take up to 48 hours to update `[M]`. Signing up enrolls you as a Member; company details must be completed `[M]`. Using the badge without status violates guidelines and can lead to termination `[M]`. Directory listing is for Partner and Premier Partner companies, opt-in by default with opt-out any time, showing Premier Partners by default `[M]`. Each user should have their own Skillshop account, using a personal email linked to a corporate email so certifications stay with them; syncing can take up to 48 hours `[M]`. The program is active in over 60 countries in 43 languages `[M]`.

#### Account housekeeping
| Topic | What the platform says |
|---|---|
| Notes | Edit with pencil, delete with trash; history shows who and when; filterable by date `[M]` |
| Notifications | Email settings under Notifications in Admin `[M]`; low-activity notice opens from the Notifications icon, and in Editor filter by Paused by system reason `[M]` |
| Time zone | Does not change where ads show; cannot be changed on a serving account `[M]` |
| Copying / transferring | Copied campaigns carry no history `[M]`; Change Who Pays is in beta, works only with Master Service Agreements, budget can be specific or unlimited and start on or after the transfer date `[M]` |
| Security | 2-Step Verification needs admin access to turn off and does not turn off Confirm it's you challenges; recovery info changes can take up to 7 days `[M]`. Give each user their own Google Account `[M]` |
| Payments profile | Billing and Admin access can edit forms of payment; Google Ads users cannot change payments profile users directly `[M]`; Read-only, Standard and Admin can view campaigns and use planning tools, Email-only and Billing cannot `[M]` |
| Cancellation | No spend for more than 15 months leads to automatic cancellation `[M]`; canceling refunds typically take 4 to 12 weeks, exclude promotional amounts, and set remarketing lists to Closed `[M]`; reactivation may need verification documents reviewed within 48 hours, and pausing before reactivating prevents immediate serving `[M]` |

Sources: F906, F912–F917, F915, F919–F921, F923, F930, F942, F946–F948, F953–F957, F959, F960–F965, F966, F1005, F1046, F1048, F1065, F1094–F1097, F1105–F1127, F1128–F1149, F1154–F1156, F1161–F1172, F1177, F1178, F1183, F1186, F1187, F1208–F1213, F1216, F1219–F1224, F1226–F1247, F1254, F1255, F1264–F1273, F1275–F1278, F1284–F1286, F955, F997, F1001, F958, F962, F989–F992, F1107–F1109, F937–F939, F1071, F1072, F1098

## 3. Practitioner evidence

#### Campaign structure and reporting level
One practitioner analysis of contractor accounts is relevant to how the hierarchy affects what you can conclude from data. It is a single source and should be read as a caution, not as a rule.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| A trade newsletter on Substack about home-service advertising, published 2025-12-05 [P] | Their analysis of cost trends mixes branded and unbranded Google Ads campaigns, so results are not split by campaign type. | Account data from HVAC and plumbing contractors, 2023 to 2025; region not stated. | The platform's pages place budget, location and network at campaign level, so campaigns are the natural unit for splitting results. Pooled figures hide differences between campaigns [I]. No platform page says how to split branded from unbranded. |

Sources: F363, F201

#### Conversion counting and what a "conversion" means (2.6)
One public analysis of home-service contractor accounts shows how the counting choice changes the story. The author sells analysis, so treat the framing as a vendor view.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Substack analysis of HVAC and plumbing contractor accounts, December 2025 [P] | A conversion counts every contact, so one customer who submits a form and also calls counts as two conversions [P] | Account data, 2023 to 2025; conversions include forms, calls, bookings and chats | Consistent with the official Every counting model, where each conversion is counted [M] |
| Same source [P] | A "unique lead" counts distinct people who contacted the business by phone, form or chat in the period [P] | Same sample | Not an official metric; it is the author's de-duplicated view, which avoids the counting inflation described above |

Sources: F874, F548, F746–F747

#### Cost per result trends, same sample (2.6)
The author reports cost per result at four depths of the funnel. All figures are for HVAC and plumbing contractors; region not stated; the sample is $214.27 million of total spend for 2023 and 2024; the 2025 figures run January to 4 December [P].

| Who and when | What they found | Conditions | Relation to official rules |
|---|---|---|---|
| Same author, December 2025 [P] | Cost per conversion: $90.17 (2023), $93.88 (2024), $85.83 (2025) | Account data | Matches the platform formula cost / conversions; value depends on what is counted |
| Same [P] | Cost per unique lead: $122.84, $129.22, $118.84 | Same | Not an official metric |
| Same [P] | Cost per booked customer: $308.16, $308.14, $282.94 | Same | Not an official metric |
| Same [P] | Cost per paying customer: $642.67, $658.85, $597.67 | Same | Not an official metric |
| Same [P] | Cost per conversion fell by $4.34 from 2023 to 2025; times 1.5 million conversions is about $6.51 million | Author's own calculation; $90.17 - $85.83 = $4.34 and $4.34 x 1.5 million = $6.51 million, which checks out [I] | Plain arithmetic |

Sources: F875–F883, F877

#### ROAS definitions and results, same sample (2.6)
| Who and when | What they found | Conditions | Relation to official rules |
|---|---|---|---|
| Same author, December 2025 [P] | "ROAS potential" (revenue opportunity, not closed revenue) stayed consistent over three years; in 2024, the weakest year, it was still above 10x; in 2025 it was only 0.01 higher than 2023 despite lower costs | Branded and unbranded campaigns combined | The official ROAS is conversion value / cost [I]; this "potential" figure depends on how the contractor values leads |
| Same [P] | Closed ROAS (closed revenue / spend) rose by 0.42x from 2023 to 2025, which the author calculates as $54.18 million more closed revenue | Author's own calculation | Differs from the in-platform ROAS because revenue is measured after the sale |
| Same [P] | Blended average ticket fell from $3,061.59 (2023) to $3,051.88 (2025) | Service and install tickets | AOV in the table above is the same idea |
| Same [P] | ROAS depends on business operations and marketing strategy, not only on Google Ads | Author caveat | Consistent with official advice to judge by the value you pass in |

Sources: F884–F890

#### Industry benchmark (2.6)
| Who and when | What they found | Conditions | Relation to official rules |
|---|---|---|---|
| WordStream 2026 benchmark (page updated 16 September 2026) [P] | Median conversion rate rose year over year in 87% of industries | 13,474 US search campaigns, 1 April 2025 to 31 March 2026, 23 industries; the publisher sells a tool | No official benchmark found; use as a rough comparison only |

Sources: F891

#### Unit economics: what counts as a customer (2.7)
One analysis of home-service contractors shows how much the unit you divide by changes the answer. It comes from a newsletter, and its data cannot be checked here.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Data-driven trades newsletter, December 2025 `[P]` | The sample covers $214.27 million of Google Ads spend and $2.25 billion of revenue opportunity, 2023 through 4 December 2025 | HVAC and plumbing contractors; branded and unbranded campaigns; full 2023, full 2024, January to 4 December 2025 | Not covered by platform pages |
| Same source `[P]` | Cost per paying customer is spend divided by the number of individuals with a sold or closed job in the period | Same sample | Not covered; the platform's cost per conversion counts whatever you define as a conversion |
| Same source `[P]` | A unique lead is not the same as a bookable lead; a booked customer (someone who booked an appointment) is not the same as a paying customer | Same sample | Not covered; shows why a lead-count conversion can overstate how many sales follow |

Sources: F949, F950, F1287, F1288

#### Benchmarks (2.8)
One 2026 vendor study gives a conversion-rate benchmark. The vendor sells advertising software, so read it as marketing research, not neutral data.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| WordStream (vendor), page last updated 16 September 2026 `[P]` | Median Google Ads conversion rate across all industries was 8.18% | 13,474 US search campaigns, 1 April 2025 to 31 March 2026, all industries; averages are medians | No platform page found publishes an industry average; the figure depends on how each advertiser defines a conversion, so it is not a target |

Sources: F978

## 4. Field hypotheses (untested)

#### Campaign and account structure
These are claims from creator videos, summarized through a notebook tool. Treat each as something to test, not as advice.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video "Google Ads Q&A: Scaling ROAS, Campaign Structure & Landing Pages" (date not stated) [S] | A simple starter structure is one Search campaign with one ad group using exact match keywords. | Start one account this way; after a fixed period compare cost per conversion with a version that has several ad groups. Keep the budget identical. [I] | Platform pages say each ad group should hold closely related keywords for one idea and at least 3 ads. They name no minimum structure. A single ad group is consistent with the first rule only if all keywords share one idea. |
| Creator video "Stop Wasting 20% of Your Google Ads Budget (Ecom Audit)" (date not stated) [S] | Optimization and data learning happen at four levels: account, campaign, ad group or asset group, and ad. | Compare what changes in results when you edit at each level, one level at a time. [I] | One help page says Smart Bidding uses query-level conversion data across the account, and across the manager account with cross-account conversion tracking. Another says to keep evaluating at campaign level because bidding optimizes against conversion objectives. The four-level wording itself is not on a page found. |
| Creator video "The Easiest Way to Scale Google Ads (profitably)" (date not stated; creator's own test) [S] | "Horizontal scaling": split under-spending areas into separate campaigns by product category or location to force budget to be spent there. | Pick one product category that under-spends. Give it its own campaign and budget. After 2 to 4 weeks compare spend and cost per conversion with the old combined campaign. [I] | Consistent with the platform's rule that budget and location are campaign settings, so a separate campaign is the way to give them different values. The "force budget allocation" effect is not stated by any platform page. |
| Creator video "Achieving 31% Google Ads Return On Ad Spend (ROAS) Increase In 2.5 Months" (date not stated; account data) [S] | One account ran 2 remarketing campaigns at $20/day each, 1 brand campaign at $15/day, 1 popular-products Standard Shopping campaign at $120/day, and 1 Performance Max campaign at $110/day. | Compare your structure against this one for spend shares. Total per day: 2 × 20 + 15 + 120 + 110 = $285; Performance Max is 110 / 285 ≈ 39% and Standard Shopping 120 / 285 ≈ 42%. [I] | Shows one real campaign mix. No platform page recommends a mix. The 31% result is the creator's own claim and no verification is available here. |

Sources: F12, F13, F49, F199, F201, F364, F365, F366, F367

#### Asset audience signals
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video "$383k Generated With A 5.2x ROAS For This Supplement Brand (Google Ads Case Study Breakdown)" (date not stated; creator's own test) [S] | Performance Max audience signals are prioritized as remarketing lists first, then custom search term segments and purchase intent audiences. | Run two asset groups with the same assets but different audience signal lists, and compare conversions after the same period. [I] | No platform page in this part gives a priority order for audience signals, so the claim is unverified. |

Sources: F441

#### Account structure and scaling (2.4, 2.5)
Creator-video claims, to test, not to follow:

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| YouTube agency video, own test via NotebookLM [S] | Scale new client budgets by 20% increases for the first three months | Raise budget 20% at fixed intervals on a test campaign; compare cost per conversion before and after each step | Official pages found do not give a scaling percentage |
| Same video [S] | Starter management is aimed at small businesses with $1,000 to $5,000 monthly budgets | Check whether budgets in that range can reach the conversion thresholds listed in section 2.6 (for example 50 conversions per arm) | No official statement |
| Q&A video [S] | Accounts with zero conversion history should begin with Search or Shopping, not Performance Max | Start two comparable accounts or periods, one each way, and compare time to reach 50 conversions | No official page found says this |
| "Easiest way to scale" video [S] | Performance Max needs enough volume and high-quality historical conversion data before launch | Launch only after the account has steady tracked conversions; compare to a launch without history | Partly consistent with official advice to use accurate conversion data |
| Supplement case-study video [S] | Run Standard Shopping at medium priority alongside Performance Max to collect product data | Compare product-level data with and without it | The official pages say Standard Shopping and Performance Max can target the same products with Ad Rank deciding which serves, and another page advises avoiding overlapping Shopping campaigns; the medium-priority tactic is a practitioner method |

Sources: F650, F651, F732–F734

#### Metrics and bidding claims (2.6)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Supplement case study video, account data via NotebookLM [S] | An account reached $7.90 cost per acquisition and 5.22 lifetime ROAS | Not testable without account access; treat as one example | None |
| Same video [S] | Judge deactivation of zero-conversion or low-ROAS keywords over more than 30 days | Compare a 30-day versus 60-day rule on the same keywords | Consistent in spirit with the official 30-day conversion delay note |
| Q&A video [S] | An artificially high ROAS target such as 2,000% can shrink traffic or pause spend | Raise the target in small steps in a test campaign and watch impressions | Partly consistent: the official pages say a target set too high may stop meeting its goal |
| Ecom audit video, account data [S] | Cutting Target ROAS from 200% to 180% made average CPC jump 50% to 70% and clicks fall sharply | Repeat a small target change and record CPC and clicks daily | Official advice is gradual changes; no CPC effect is published |
| Same video [S] | After reverting a Target ROAS change, wait 14 days to see recovery | Revert and measure at 7 and 14 days | Official pages give one to two conversion cycles for adjustment |
| Same video [S] | Standard Shopping should use a portfolio bid strategy to see average Target ROAS trends | Compare reporting with and without a portfolio strategy | Partly consistent |
| Same video [S] | Standard Shopping and Performance Max with identical products and target cannibalize each other | Compare overlapped versus separated product sets | Partly consistent with official advice to avoid overlap |
| Same video [S] | Do not put Target ROAS, budgets or dates in campaign names | Not testable; a naming convention | No official statement |
| "Easiest way to scale" video [S] | A 20% budget increase can raise CPC by 30% to 35%, called CPC resistance | Raise budget 20% and compare CPC after one week | No official statement |
| Supplement video [S] | Restrict Standard Shopping to 5 top SKUs to build conversion frequency, while Performance Max keeps all SKUs | Split SKUs and compare conversion volume | No official statement |

Sources: F892–F901

#### Unit economics and benchmarks (2.7, 2.8) — creator-video claims
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator case-study video, supplement brand `[S]` | Average order value for the brand was about $51 | Compute revenue ÷ orders for your own store over a full month | Not covered by platform pages |
| Creator audit video (Ecom Audit) `[S]` | Underindex products consumed 20% of ad spend ($9,000 over 90 days) while returning only $27 | List spend and conversion value per product for 90 days and total those below your break-even ROAS | Not covered; consistent with the platform's advice to use bid adjustments for margin |
| Same audit video `[S]` | A tool, Product Labelizer, sorts products into five buckets (Overindex, Index, Near Index, No Index, Under Index) against KPI benchmarks | Build the same buckets in your product report using your break-even ROAS | Not covered |
| Creator case-study video `[S]` | Google Ads campaigns alone generated over 27% of the brand's total revenue | Compare ad-attributed revenue with total store revenue | Not covered |
| Creator video on scaling `[S]` | Search and Shopping target bottom-of-funnel; Performance Max, Video and Dynamic Search Ads middle; Demand Gen and Display top | Compare cost per conversion by campaign type over the same period | Not covered |
| Creator video on a 31% ROAS increase `[S]` | Shopping budget split of 70% Standard Shopping and 30% Performance Max | Run both splits in separate periods or experiments and compare ROAS | Not covered |

Sources: F951, F952, F979, F980, F981, F1289

#### Budget scaling (2.9) — creator-video claims
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator case-study video `[S]` | Category Performance Max campaigns launched at $30 daily and were scaled by $2 to $5 per interval | Start a test campaign at a similar level and step it, recording results after each step | Both can be true: the platform's $40+ USD daily minimum is for commerce media campaigns only, not ordinary Performance Max |
| Creator video on scaling `[S]` | Safe vertical budget scaling reaches 50% to 65% search impression share (ad appearances per 100 searches) | Track impression share while raising budget | Impression share is a platform metric; the 50% to 65% ceiling is not in platform pages |
| Same video `[S]` | Do not raise budget more than 20% every 5 to 7 days, to avoid disrupting machine learning | Raise by 20% and by 50% on matched campaigns and compare | The platform says not to change learning-period settings; it gives no percentage |
| Same video `[S]` | Alternate 3-to-4-month cycles of volume expansion and profitability tightening | Compare a full cycle with steady spend | Not covered |

Sources: F998, F1050–F1052, F1290

## 5. What is not known

- No page found defines an "asset" in one sentence; the definition above is built from how the pages use the word (callout assets, text, image and video assets, asset groups).
- The two help pages on unlinking and on manager-account limits disagree: one says an account has only one direct manager, the other allows a client account up to 3 directly linked managers. Not reconciled.
- A help page states that the highest total monthly spend of the client accounts in the last 12 months sets the maximum number of active accounts a manager account can be linked to, and that if total monthly spend never reaches $10,000 USD over 12 months the limit drops back to 50 [M] ([source](https://support.google.com/google-ads/answer/7526520?hl=en)); the exact formula from spend to account count is not given; only the 85,000 total cap is.
- The pages name a "usage plan" choice when creating a manager account but do not say here what the options are.
- Whether a removed campaign or ad group can be restored is not stated (only removed ads are stated to be unrecoverable).
- The thresholds and reasons for automatically pausing low-activity ad groups and keywords are not given here.
- The 12:00 AM campaign start date uses the account's time zone: a page on reservation campaigns states that the default start (12 AM on the start date) and end (11:59 PM on the end date) times are based on the account's time zone [M] ([source](https://support.google.com/google-ads/answer/16072972?hl=en)).
- How Ad Strength is calculated, and the maximum number of assets of each type, are not given in these pages.
- The system's rule for choosing a combination of assets for each search is not published here.
- No end date is given for the deprecation of schedule and device settings on upgraded structured snippet assets.
- No platform page found says whether a callout set at ad-group level should repeat account-wide callouts you want to keep; only that the more granular level blocks the higher ones.
- No platform page found defines exact match keywords or the effect of one-ad-group starter structures; those are only creator claims.
- No help page found lists every action an Admin, Standard, Read-only, Billing and Email-only user can take; the table in section 2.3 includes only what individual pages state.
- The list of actions that trigger a Confirm it's you challenge is not in the pages found beyond the examples given.
- The help article on multi-party approval gives two reminder schedules (one reminder after 3 days; reminders every 6 hours); the page disagrees with itself.
- No page found gives a step-by-step for moving users from personal to business email addresses.
- No page found gives a required order for linking products, or the data flowing each way for the Google Play link.
- The exact difference between Conversions and all conversions columns is not stated in the pages found.
- Formulas for CTR, CPC, ROAS and AOV, and plain definitions of impression and click, are not stated in the pages found; section 2.6 gives them as standard arithmetic.
- Practitioner figures in the contractor and benchmark tables have no official benchmark to compare against.
- No platform page found publishes industry benchmarks for cost per click or conversion rate; the one benchmark here is a vendor median from US search campaigns.
- No platform page found explains how to compute margin, break-even ROAS or maximum cost per conversion; the formulas in section 2.7 are our own reasoning.
- The platform gives no hard percentage limit for how much a budget or bid may be raised at once; only "small changes, such as 5%" are suggested for rules, and one help page recommends keeping future bid or budget changes within a +/- 15% range to limit disruption [M] ([source](https://support.google.com/google-ads/answer/14713361?hl=en)).
- Whether Performance Max has a published minimum daily budget is not stated by any platform page found; the $40+ USD figure applies to commerce media campaigns only.
- No platform page found gives the exact time a conversion cycle lasts for the 1 to 2 cycles guidance; it depends on your conversion delay.

## 6. Check yourself

1. Your shop wants a lower daily budget for one city than for the rest of the country. Do you change an ad group or something else, and why?
   **Answer:** You need a separate campaign. Budget and location are campaign settings, not ad group settings, so they cannot differ between ad groups in one campaign.
2. A business runs two websites. Can it keep all of its ads in one ad group?
   **Answer:** No. Ads in one ad group must all use the same website domain, so two websites need at least two ad groups.
3. Why is pausing an ad usually better than removing it?
   **Answer:** A paused ad keeps its history and can be switched back on. A removed ad cannot be recovered; the only trace is the performance view with the status filter set to All.
4. An ad group has 8 account-level callouts available, and you add 2 callouts to that ad group. Which callouts can serve for its ads, and what is the lesson?
   **Answer:** Only the 2 ad-group callouts. A callout set at a more granular level blocks the higher-level ones, so adding a couple at ad group level can silently switch off the account-wide set for that group.
5. Why can asset rows in a report add up to more than the campaign's conversions?
   **Answer:** Conversions by asset are not split across ad components. One sale from an ad with one headline and one image can show on both asset rows, giving 2, while the campaign counts 1. Never add asset rows to get a total.
6. Your account has 3 Admins. Does multi-party approval protect user changes, and what changes at 4?
   **Answer:** No, it applies only when the account has more than 3 administrators. With 4 Admins, adding or removing a user or changing roles needs a second administrator's approval.
7. A shop had 400 clicks costing $320 and 20 conversions worth $1,800 in a week. What are its CPC, conversion rate, cost per conversion and ROAS, and how do the first three relate?
   **Answer:** CPC is $0.80, conversion rate is 5%, cost per conversion is $16, and ROAS is about 5.63. Cost per conversion equals CPC divided by conversion rate: $0.80 / 0.05 = $16.
8. Why can a conversion rate of 2% still be better than one of 5%?
   **Answer:** Cost per conversion also depends on the price of the click. If clicks are much cheaper, a 2% conversion rate can give a lower cost per conversion. Conversion rate alone does not show whether performance improved.
9. An $80 order carries $48 of direct costs. What are the margin, break-even ROAS and maximum cost per conversion, and what happens at a 25% margin?
   **Answer:** Margin is $32 / $80 = 40%. Break-even ROAS is 1 / 0.40 = 2.5, and the maximum cost per conversion is $80 x 0.40 = $32. At a 25% margin break-even ROAS rises to 4.0 and the maximum falls to $20.
10. An automated rule raises a bid by 25% every day with no cap. What goes wrong, and what does the platform advise?
    **Answer:** The raises compound: three of them give about 1.95 times the starting bid. The platform advises setting a maximum bid or budget, making small changes such as 5%, previewing first, and reviewing the logs.

## 7. Connects to

- [01 — How delivery works](01-system-model.md): The account levels and the metric chain from this module are the pieces that delivery acts on.
- [02 — Signals and conversion tracking](02-signals.md): Conversions, conversion value and counting choices from here are what conversion tracking sets up properly.
- [03 — Campaign structure](03-campaign-structure.md): Unit economics and the planning tools (Performance Planner, section 2.13) are used when setting budgets and goals.
- [04 — Bidding and budget](04-bidding-budget.md): Break-even ROAS and maximum cost per conversion become the ceilings and floors for bid targets.
- [05 — Audiences](05-audiences.md): Data segments, linking and the access rules carry over into how audiences are built and shared.
- [10 — Measurement and attribution](10-measurement.md): The one-change-at-a-time habit and the conversion thresholds feed into how experiments and lift tests are judged.
- [24 — Reporting](24-reporting.md): The metric formulas and the conversion delay warning shape how results are read.
