# 09 — App campaigns

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (5 statements that said something was not known corrected from platform pages) · Corrected on: 2026-12-16 (two sub-sections moved, Enhanced CPC marked as ended; see section 8)

**Where this sits:** This module applies the signals, structure and bidding ideas from the earlier modules to one campaign type, the one built to promote a mobile app. It adds what is special about apps: measurement that lives inside the phone, Apple's privacy limits, and links that open a page inside the app.
**Read first:** [02 — Signals](02-signals.md), [03 — Campaign types and structure](03-campaign-structure.md), [04 — Bidding and budget](04-bidding-budget.md)
**After this you can:**
- Choose between an installs, an engagement and a pre-registration App campaign, and pick a bid strategy and budget that fit the goal.
- Connect measurement through Firebase or an attribution partner, and mark the right conversions as primary.
- Explain why iOS results look different and name the tools Google uses to fill the gap.
- Set up and test deep links, and build audiences for an engagement campaign.
- Read the asset report, run a video test or an uplift experiment, and judge results without changing things too early.

## 1. The idea in plain words

Imagine you have built a fitness app and want more people to use it. In most Google campaigns you pick keywords or placements. Here you do something different: you hand Google the app, a few lines of text, some images and videos, a budget and a target, and Google's systems decide where the ads appear and who sees them.

That only works if Google can see what happens afterwards. The download, the first open and the purchase all take place on a phone or in an app store, far from Google Ads. So a small piece of code, added by your developer, has to sit inside the app and report those events back. Without it, the system has nothing to learn from, and it bids blind. This is why measurement is set up before the campaign is launched, not after.

Phones from Apple add a second wrinkle. Apple lets people refuse to be tracked, so on iPhones Google receives a thinner, delayed and partly estimated picture. You will see numbers that do not match across reports, and part of your job is knowing which gaps are normal.

Then there is the question of where a tap lands. A good ad can open the exact screen in the app, even for a person who has to install it first. A weak one drops everyone on the front page.

Finally, the system learns slowly. It needs time and a steady supply of conversions before its decisions settle. Most beginner mistakes come from touching the campaign too soon: changing the goal, nudging the bid back and forth, or judging results after two days. This module teaches the order of work: pick the goal, connect measurement, set the target and budget, add assets, then wait and read the results with care.

### Key terms used in this module

- [**App campaign**](14-glossary.md#app-campaign): a campaign where you give Google the app, assets, budget and target, and its machine learning chooses placements across Search, Google Play, YouTube, Gmail and the Display Network. [M]
- [**install**](14-glossary.md#install): a download of the app after a user interacted with the ad. [M]
- [**in-app action**](14-glossary.md#in-app-action): something a person does inside the app after installing it, such as registering, starting a trial or buying. [M]
- [**conversion**](14-glossary.md#conversion): an action you define as valuable that a user completes after clicking your ad. [M]
- [**App campaign for engagement**](14-glossary.md#app-campaign-for-engagement): a campaign that shows ads to people who already have the app, to bring them back or push them to an action; it needs an app with enough installs, deep links, audiences and conversion tracking. [M]
- [**Smart Bidding**](14-glossary.md#smart-bidding): bidding strategies that use machine learning to set a bid for every auction; all App campaign strategies are targets, so single days can land above or below it. [M]
- [**CPI**](14-glossary.md#cpi): cost per install, spend divided by installs. [M]
- [**CPA**](14-glossary.md#cpa): cost per action, spend divided by conversions, here in-app actions. [M]
- [**ROAS**](14-glossary.md#roas): return on ad spend, conversion value divided by spend. [M]
- [**SDK**](14-glossary.md#sdk): a package of code a developer builds into the app so it can send events to a measurement service. [I]
- [**Firebase**](14-glossary.md#firebase): Google's app development platform; its analytics part (Google Analytics for Firebase) is the simplest way to track app conversions. [M]
- [**app attribution partner**](14-glossary.md#app-attribution-partner): a certified third-party measurement company whose SDK records installs and in-app events, credits ad sources and reports to Google Ads; also called a mobile measurement partner. [I]
- [**key event**](14-glossary.md#key-event): a Google Analytics event you flag as important; only key events can be imported into Google Ads as conversions. [M]
- [**modeled conversions**](14-glossary.md#modeled-conversions): Google's estimates of conversions it cannot tie directly to an ad interaction. [M]
- [**conversion window**](14-glossary.md#conversion-window): the time after an ad interaction in which a conversion is still recorded. [M]
- [**GCLID**](14-glossary.md#gclid): the identifier added to the landing address when auto-tagging is on, so a later conversion can be matched to the click; on iOS, gbraid and wbraid take its place where it cannot be used. [M]
- [**SKAdNetwork**](14-glossary.md#skadnetwork): Apple's privacy-preserving way of telling an ad network that an install happened, with only aggregated, delayed and coarse information about what followed. [I]
- [**on-device conversion measurement**](14-glossary.md#on-device-conversion-measurement): matching an ad interaction to a conversion on the phone itself, so no identifier pointing to a person is sent out. [M]
- [**deep link**](14-glossary.md#deep-link): an address that opens a specific page inside an app rather than its front screen; App Links (Android) and Universal Links (iOS) are the recommended types. [M]
- [**deferred deep link**](14-glossary.md#deferred-deep-link): a deep link that survives an install, so a new user lands on the intended page on first open, within 24 hours. [M]
- [**App Connect**](14-glossary.md#app-connect): the area of Google Ads where deep linking and app conversion tracking are set up and checked. [M]
- [**asset**](14-glossary.md#asset): one building block (text line, image, video or game file) from which the system assembles ads. [M]
- [**uplift**](14-glossary.md#uplift): the extra result caused by a change, measured as the difference between the treatment copy and the base copy of a campaign. [I]
- [**custom store listing**](14-glossary.md#custom-store-listing): a variant of an app's store page, with its own text and images, shown to a chosen audience. [I]

## 2. Mechanics

### 2.1 App campaigns overview

#### What an App campaign is
An [**App campaign**](14-glossary.md#app-campaign) is a Google Ads campaign type built to promote a mobile app. You supply the app, some text, images and videos, a budget and a bid target. Google Ads then automates the targeting and the bidding to try to get value from each download [M]. The ads are matched to users by Google's machine-learning systems across Google Search, Google Play, YouTube, Gmail and the Google Display Network, which is Google's network of third-party sites and apps [M]. You do not pick placements one by one; the system chooses them.

Two words used throughout this module:
- An [**install**](14-glossary.md#install) is a download of the app after a user interacted with the ad. The help pages describe the Installs column as counting how many times the app was downloaded after such an interaction [M].
- An [**in-app action**](14-glossary.md#in-app-action) is something a person does inside the app after installing it, such as registering, starting a trial or buying something. Google tells advertisers to identify their most valuable in-app actions and import them into Google Ads as conversions [M]. (A [**conversion**](14-glossary.md#conversion) is an action you define as valuable that a user completes after clicking your ad [M].)

Before you can create one, the app must already be published on Google Play or the Apple App Store [M]. You need a valid payment method linked to the Google Ads account, and you must give the app name, its category and a target audience [M]. Android apps or games that are in open testing in the Play Console can also be promoted through App campaigns [M]; the open test must not have a download limit [M].

Sources: F28, F14, F300, F161, F396, F400, F73, F74, F129, F452

#### The three subtypes
App campaigns come in three subtypes [M]. The help pages abbreviate them ACi (App campaign for installs), ACe (App campaign for engagement) and ACpre (App campaign for pre-registration) [M].

| Subtype | What it is for | What you need before creating it | Bid strategy |
|---|---|---|---|
| Installs (ACi) | Getting new people to download the app | No strict requirements [M] | Depends on the goal: installs, in-app actions or value (see "Goals" below and section 2.3) |
| Engagement (ACe) | Bringing existing users back to do something in the app | The app has at least 50,000 installs; a privacy policy that complies with Google's EU user consent policy; deep links; audience lists; mobile app conversion tracking; conversions from Firebase or an app attribution partner; the campaign goal set to App promotion [M] | Target CPA on an in-app action [M] |
| Pre-registration (ACpre) | Building interest and collecting sign-ups before a new app launches | The APK (the Android app package file) uploaded to at least one release track in the Play Console; the app or game set up for pre-registration there; the app not yet available for install or purchase in the targeted country; launch within 90 days of opening pre-registration [M] | Target CPA, optimising only for pre-registrations [M] |

For pre-registration the target cost per pre-registration is set automatically after the first person pre-registers [M].

Sources: F34, F39, F35, F103, F36, F339, F104, F37, F78, F38, F340, F72, F68, F71, F230, F223, F51, F109

#### Goals: what the campaign is asked to produce
An App campaign optimises toward one of three goals, and each goal has its own bidding strategies [M]:

| Goal | Bidding strategies named by the help pages |
|---|---|
| Installs | Target cost per install (CPI) or Maximize conversions for installs [M] |
| In-app actions | Target cost per action (tCPA) or Maximize conversions for in-app actions [M] |
| Value | Target return on ad spend (tROAS) or Maximize conversion value [M] |

Section 2.3 explains each strategy with numbers. Two rules about goals matter here. First, to get the most installs for a target CPI, the help pages say to create a campaign that optimises for install volume and targets all users [M]. Second, if you want to optimise for a different goal, set up a new campaign rather than editing the old one: Google says not to change the campaign type, for example from install volume to install actions, after launch [M].

Sources: F67, F63, F341, F193, F99, F69, F86

#### How App campaigns differ from other campaign types
| Topic | App campaign behaviour |
|---|---|
| Ad scheduling | Cannot be used [M] |
| Audience exclusions | Can be set only at campaign level, never account level; you first create an exclusion segment [M]. Supported audience lists can be applied as exclusions to ACi [M]. |
| Conversion actions | Set at the campaign level; the account-default goals do not apply [M]. A goal not applied to a campaign does not appear in its Conversions column but still appears in All conversions [M]. |
| Results column | App campaigns are not supported [M] |
| YouTube Shorts | App campaigns cannot be used to buy YouTube Shorts ads alone [M] |
| Store visits | An App campaign counts a store visit as a conversion only if the same campaign drove the app installation, and always uses last-click attribution (credit to the last ad clicked), even if other campaigns use data-driven attribution [M]. Store visit data appears at campaign, ad group and asset level; reports count conversions from Google Search and Google Play [M]. |
| Audience coverage | Apply as many audience list types as possible at once to maximise inventory coverage; the requirements for creating each list type differ [M] |

A common mistake is to expect an account-level goal or exclusion to carry over. For App campaigns, check the campaign's own settings.

Sources: F57, F58, F59, F136, F133, F60, F61, F9, F40, F54, F55, F56, F361, F134, F135

#### Where ads open: the App URL and deep links
A [**deep link**](14-glossary.md#deep-link) is a web-style address that opens a specific page inside an app rather than the app's front screen. What the App URL does depends on the system [M]:
- iOS App campaigns for installs: the App URL opens the app page only for users who already have the app; others go to the store page [M].
- Android App campaigns for installs: the App URL sets the in-app page that users land on after installing and opening the app [M].
- New iOS App campaigns for engagement or installs need deep links added to their ad groups [M].
- A [**deferred deep link**](14-glossary.md#deferred-deep-link) is a deep link that survives an install: the person taps the ad, installs the app, and on first open is taken to the intended page. It is available only for App campaigns for installs [M].
- If the user does not open the app within 24 hours of clicking the ad, they go to the generic home page [M].

Section 2.8 covers deep links in detail.

Sources: F1, F2, F3, F45, F16

#### Where to find things in the interface
- The App advertising hub is under the Planning drop-down menu [M]. It has a Conversion tracking setup section [M].
- Optimization nudges (suggestions in the interface) stay visible until the recommended actions are completed [M].
- The Performance summary drop-down offers App network performance and App campaign performance reports [M].
- To open the App campaigns asset report, go to All campaigns in the workspace menu and select App campaigns [M].
- Conversion reports show how often app engagement ads lead to app installs [M].
- Add as many unique assets as you can: more assets give more options for high-performing ads [M].

Sources: F32, F346, F33, F27, F81, F83, F82

#### Engagement campaigns: gotchas seen at this stage
- An App campaign for engagement must exist before its settings can be changed [M], and an audience segment should be ready before you add audiences to it [M].
- Choosing the wrong operating system causes no immediate error, but the ads may not serve [M].
- Google Ads counts only active users with ad personalization enabled, while Google Analytics counts total users, so the two audience counts differ [M].

Sources: F113, F112, F122, F123

#### Concurrent campaigns
Launching several App campaigns in the same location can make them compete against each other [M]. Google's advice when you run concurrent campaigns is to raise the bid and budget of the one that meets your immediate goal so the others compete less [M]. Avoid another campaign promoting the same app in the same geolocations as a campaign under test [M].

Sources: F98, F70, F24

### 2.2 Setup and best practices

This sub-section follows the order in which you set up a campaign. Each step names the setting, the reason Google gives, and what to check.

#### Step 1: Check access and prerequisites
1. The app must already be published on Google Play or the Apple App Store [M].
2. A valid payment method must be linked to the Google Ads account [M].
3. Setting up mobile app conversion tracking needs administrative access to a Google Ads account or a Google Ads manager account [M]. For Android apps you also need ownership of the Google Play Console account [M].
4. If you link Google Play inside Google Analytics, you must be an Editor or above at the property level [M]. The Editor role has full control of property settings but cannot manage users, though it can view users across a property [M].
5. If Google asks you to verify your identity, the government ID must exactly match your billing settings for verification to go smoothly [M].

Sources: F400, F73, F342, F343, F337, F314, F172, F164

#### Step 2: Choose the goal and the campaign subtype
Set the campaign goal to App promotion when you build an engagement campaign [M]. Settings applied automatically from a marketing objective can be overridden at any time [M]. For engagement campaigns the objective menu offers four audiences, each defined by recent activity [M]:

| Objective | Who it targets |
|---|---|
| Re-engage lapsed users | People who installed the app but have not opened it in the past 7 days |
| Re-engage lapsed purchasers | People who purchased in the past 540 days but have not opened the app in the past 7 days |
| Re-engage non-purchasers | People who have not made a purchase in the past 540 days |
| Re-engage all users | All users who used the app in the past 540 days |

Name the campaign so it shows it is an App campaign and includes the operating system (Android or iOS) [M]. This is a labelling rule only, but a wrong operating system choice in an engagement campaign can stop it serving (section 2.1).

Sources: F104, F167, F243, F244, F245, F246, F107, F122

#### Step 3: Locations and languages
Google Ads does not translate ads, so target only the languages your ads are written in [M]. Avoid over-restricting the audience by excluding too many locations, placements or mobile categories [M]. During the learning period (before 100 conversions) avoid major geographic targeting changes [M].

Sources: F247, F424, F242

#### Step 4: Turn on tracking before launch
At minimum, track installs and at least one in-app event [M]. For each in-app event, choose whether it counts only its first occurrence or every occurrence [M]. Auto-tagging, the account setting that adds an identifier to the address people click through, must be on: it is the box labelled "Tag the URL that people click through from my ad" in Google Ads account settings [M]. To set up gBraid (an identifier used on iOS, explained in section 2.4), turn auto-tagging on [M]. For in-app purchase conversions a 90-day conversion window is recommended [M]. If the Attribution settings use Google paid channels, conversion window changes are made directly in Google Ads [M]. Section 2.4 gives the full tracking setup.

Sources: F101, F102, F163, F159, F166, F165

#### Step 5: Budget and bid
Pick the strategy that matches your goal, then size the budget to the target. Google's multiples are in section 2.3. In short: at least 50 times the target CPI for install volume, and 10 times the target CPA (15 for engagement) for in-app actions [M]. Setting up a campaign with a new bid strategy triggers a temporary Learning status [M].

Sources: F239, F216, F398, F249, F195

#### Step 6: Write assets
An ad group needs at least 2 headline ideas and 1 description idea; Google recommends up to 5 of each [M]. Use all four lines of text when setting up an App campaign [M]. Assets may be shortened or cropped depending on placement [M]. Avoid placing logos and calls to action over image assets [M]. Add as many unique assets as you can [M]. Section 2.10 covers creative in depth.

Sources: F105, F100, F108, F399, F82

#### Step 7: After launch
- Allow 1-2 conversion cycles or 14 days before evaluating performance [M].
- Do not change the campaign type after launch [M].
- Only major structural changes (new bidding strategies, starting, pausing or reactivating) trigger a Learning status [M]. Check the campaign interface for Limited by budget or Limited by target bid statuses to confirm budget and bid ratios are sufficient [M].
- During the learning period avoid changing conversion settings, high-performing assets, bids, optimization goals, location targeting and app events [M], and do not change conversion windows or conversion counting options [M].
- Actions available for selected audiences are copy, enable, pause, remove, change bid settings or create an automated rule [M].

Sources: F66, F99, F217, F218, F395, F425, F168

#### Common mistakes
- Setting conversion actions as primary or secondary wrongly: this can stop Smart Bidding from optimizing well [M] (section 2.3).
- Changing the goal or type after launch instead of starting a new campaign [M].
- Editing settings during the learning period [M].

Sources: F160, F99, F395

### 2.3 Bidding in App campaigns

#### How a "target" works
[**Smart Bidding**](14-glossary.md#smart-bidding) is Google's name for bidding strategies that use machine learning to set a bid for every auction, using the most accurate measurement available [M]. It accounts for signals such as device type and browser at auction time [M]. Every App campaign bidding strategy is a **target** strategy: it aims for the chosen performance over the conversion window of the in-app event, so a single day's results can land above or below the target [M]. A target CPA (cost per action) is an average, so some individual bids may be above the target [M].

Terms:
- [**CPI**](14-glossary.md#cpi) (cost per install) is spend divided by installs.
- [**CPA**](14-glossary.md#cpa) (cost per action) is spend divided by conversions, here in-app actions.
- [**ROAS**](14-glossary.md#roas) (return on ad spend) is conversion value divided by spend.

Worked examples from the help pages [M]:
- $100 daily budget and $2 target CPI: $100 / $2 = about 50 installs per day.
- $300 daily budget and $10 target CPA: $300 / $10 = about 30 actions per day.
- $300 daily budget and a 20% target ROAS: $300 x 20% = about $60 of value over the in-app event's time window.

Sources: F179, F212, F84, F255, F85, F229, F231

#### Which strategy for which goal
| Goal | Strategy | What it does |
|---|---|---|
| Installs | Target CPI (aim for installs at your cost-per-install goal, set through Target CPA once conversion tracking exists) | You set a CPI; the campaign aims for installs at that average [M] |
| Installs | Maximize conversions for installs | Sets bids per auction to get the most installs while spending the daily budget [M] |
| In-app actions | Target CPA (tCPA) | Aims for in-app actions at your target cost [M] |
| In-app actions | Maximize conversions for in-app actions | Named as the other in-app-action strategy [M] |
| Value | Target ROAS (tROAS) | Recommended when you want a specific return on ad spend [M] |
| Value | Maximize conversion value | Automatically sets the optimal ROAS to get the most value while spending the daily budget [M] |
| Pre-registration | Target CPA | Aims for pre-registrations at or below the target cost [M] |

App campaigns offer three Maximize conversions strategies [M]. Maximize conversions campaigns with a small budget can fail: the optimal bid per conversion may exceed the whole budget, so the campaign may get no conversions at all [M]. App campaigns have no waiting period for Target CPA because they are optimized to count app downloads [M].

Sources: F63, F86, F87, F341, F88, F193, F226, F230, F227, F228, F62

#### Setting a Target CPA or Target CPI
1. Decide the in-app action you will optimise for. The chosen action should be completed by at least 10 different users per day [M]; an action below that is not usable for optimisation [M].
2. Set the target to match the value of that action: Google recommends aligning target CPA with conversion value and basing it on the actual CPA achieved for the in-app event [M]. For an in-app conversion worth $10, the bid can range from $0 to $10, ideally close to the action's value [M].
3. If you do not know the target CPA, start with the CPA from other online campaigns promoting your app [M]. Another method: take a budget-weighted average of your existing in-app action bids as the starting point [M], reading the matching conversion action's Cost / all conv. value in the Report editor [M].
4. For a more targeted install campaign (people likely to perform an in-app action), set a target CPI at least 20% higher than the All users campaign [M]. Example [I]: if the All users target CPI is $2.00, the targeted campaign should be at least $2.40.
5. If an engagement campaign gets too few conversions, increase the target CPA to let it enter more auctions [M]. If conversions can be delivered below the bid while the full budget is spent, Google Ads will spend the budget [M].

Sources: F397, F394, F250, F426, F220, F411, F412, F219, F222, F251, F252

#### Setting a Target ROAS
A higher target ROAS narrows the pool of potential installs; a lower target usually gives the campaign more room to scale [M]. If you have run tCPA campaigns before, use your historically achieved ROAS to calculate the initial tROAS target [M]. Worked example [I]: if past tCPA campaigns returned $1.50 of value per $1 spent, a starting target near 150% is reasonable. Using the conversion value schema to optimise tCPA and tROAS App campaigns (iOS, section 2.4) is in limited beta, and Google recommends switching App campaigns from Target ROAS to Target CPA right away [M]. To spend more, you can raise CPA targets or lower ROAS targets [M]. Conversion values must be passed from the app for value bidding (section 2.4) [M].

Sources: F89, F232, F6, F7, F178, F422, F237

#### Budget sizing
Google's multiples depend on the goal:

| Campaign optimising for | Minimum daily budget | Worked example [I] |
|---|---|---|
| Install volume | 50 times the target CPI [M] | $2 target CPI needs at least $100 per day |
| In-app actions | 10 times the target CPA [M]; one page says 10-15 times [M] | $10 target CPA needs at least $100 per day (10 times), up to $150 (15 times) |
| Engagement campaigns (ACe) | 15 times the target CPA [M] | $10 target CPA gives $150 per day |

Google gives budget multiples only for specific campaign types; the engagement figure comes from the page on bidding in App campaigns for engagement, and for that page the aim at $300 and a $10 target CPA is at least 30 in-app actions per day [M]. The help pages disagree slightly on the in-app-action multiple for install campaigns (10 on two pages, 10-15 on another), so treat 10 as the floor.

Sources: F216, F221, F239, F398, F65, F249, F248

#### Changing targets without resetting learning
A Learning status appears after launching a new campaign or bid strategy [M]. Rules the help pages give:
- Do not change the budget by more than 20%, or the CPI by more than 20% [M]. In the example page, a $0.40 increase is within 20% per day, which keeps CPI steadier [M]. Example [I]: $0.40 is 20% of a $2.00 target.
- Before 100 conversions, avoid cycling bids up and down; make single adjustments when needed [M].
- Wait for at least 100 conversions before making another bid change [M].
- CPI may be inflated in the first few days or weeks because of conversion delay [M].
- Evaluate only after 1-2 conversion cycles or 14 days, and wait for at least 100 conversions before judging cost per conversion or changing bids; for Smart Bidding Exploration, wait for 50 conversions before evaluating ROAS [M].
- Experiments page check: if the campaign is budget constrained, actual CPI or CPE should be no more than 2 times lower than the target [M].
- With Manual CPC bidding, do not adjust CPC bids for the iOS conversion drop until reported iOS in-app conversions normalize [M].

Sources: F195, F240, F235, F241, F236, F238, F66, F275, F190, F290

#### Bid guidance nudge and Bid Simulator
The **bid guidance nudge** appears while setting the bid in the construction flow of a new ACi or ACe campaign [M]. It suggests a bid influenced by bidding strategy, historical conversions and location settings [M]. Only certain App campaign types can use it and the Bid Simulator [M]. The **Bid Simulator** appears after the campaign has gathered enough data over the past 7 days [M]. To open it, hover over the simulator icon in the Budget column on the Campaigns page [M]. It shows any extra daily budget needed if the selected target differs from current settings [M]; confirm a new target with Apply [M]. Its estimates use historical information and do not reflect real-time auction dynamics [M].

Automated rules can make bid changes for App campaigns, reducing manual edits [M]. New rules are confirmed with Save rule [M]. The Edit drop-down on the campaigns list offers Copy, Paste, Enable, Pause, Remove, Change budgets, Change bid strategy, Create an automated rule and Edit targeting [M].

Sources: F261, F262, F124, F125, F263, F264, F265, F266, F111, F126, F256, F257

#### Which conversions the bid sees
Bidding follows the conversion goals set on the campaign [M]:
- A **primary** conversion action is used for bidding; a **secondary** one is observation-only: reported in All conversions but not used for bidding [M]. Only in-app conversions set to Primary can be used for bidding [M]. Mark important conversions as Primary [M].
- A secondary action is included in bidding and the Conversions column only when it is part of a custom goal [M].
- The account-default setting decides whether a goal's data is included in Conversions reporting by default across campaigns; for App campaigns, conversion actions are set at campaign level [M]. If a campaign-specific goal has no conversion actions left, the campaign reverts to the account-default goals [M]. If a conversion action is not included, automated bid strategies will not bid for it [M].
- To make a goal account-default: Goals menu, Summary, Edit goal, toggle Make this an account-default goal [M].
- Wrong primary/secondary settings can stop Smart Bidding from optimizing well [M].

Sources: F181, F183, F184, F338, F187, F185, F206, F207, F208, F209, F210, F211, F60, F160, F224

#### Experiments and concurrent campaigns
In a video test, keep Maximize conversions (recommended) or the campaign's original target, and bid high enough that the test arm gets enough traffic [M]. If the success metric does not match the bid strategy, Google Ads recommends switching metrics [M]. Avoid running two campaigns in the same location with overlapping goals (section 2.1).

Sources: F196, F198, F197, F98

#### Common mistakes
- Setting the daily budget below the multiple for the goal.
- Changing targets by more than 20% or before 100 conversions [M].
- Judging performance before the conversion window has passed [M].
- Using the general Smart Bidding guidance on devices (device-specific Target CPAs, one campaign with bid adjustments) as if it applied to App campaigns: that page is written for general campaigns, and ad scheduling with its bid adjustments cannot be used with App campaigns [M].

Sources: F239, F240, F236, F359, F212, F213, F215, F203, F57

### 2.4 App conversion tracking

#### Why tracking comes first
App installs and in-app actions are measured with in-app conversion tracking [M]. Google Ads collects conversion data only on sites and apps where tracking has been configured [M], and every bid strategy in section 2.3 depends on that data. A conversion is an action you define as valuable that a user completes after clicking your ad [M].

Three terms used in the rest of this sub-section:
- An [**SDK**](14-glossary.md#sdk) (software development kit) is a bundle of code a developer builds into the app so the app can report events (such as "first open" or "purchase") to a measurement service [I].
- [**Firebase**](14-glossary.md#firebase) is Google's app-development platform; Google Analytics for Firebase (GA4F) is its analytics part. Google calls it the simplest way to track all app conversions [M]. To track app conversions, Analytics should be added to the iOS or Android app using Firebase [M]. GA4 properties and Firebase projects can import web and app conversions, transactions and audience segments into Google Ads [M].
- An [**app attribution partner**](14-glossary.md#app-attribution-partner) (AAP) is a third-party measurement vendor that credits installs and in-app events to ad sources and passes the data to Google Ads [I]. The help pages name AppsFlyer, Adjust, Branch, Kochava and Singular in setup notes [M]. Google Ads automatically creates and enables app conversion actions when an AAP sends the conversion data [M].

Sources: F64, F43, F390, F300, F410, F322, F420, F52, F121, F288, F170, F171, F306, F444

#### The ways to get app conversions into Google Ads
| Source | What it measures | What the developer must do |
|---|---|---|
| Google Play (linked account) | Downloads from Google Play after an ad click; in-app purchases (only for apps using Google Play's in-app billing); pre-registrations [M] | Link the Play Developer account to Google Ads; no code changes [M] |
| Google Analytics for Firebase (import) | Events the app logs, imported as conversions [M] | Add Firebase to the app, link the property, import events as conversions |
| App attribution partner | Events the partner's SDK sees, including installs from stores other than Google Play [M] | Add the partner SDK; turn on the Google Ads integration and postbacks in the partner dashboard |
| Search Ads 360 (for advertisers using it) | Conversions tracked via Floodlight activities [M] | Floodlight must already track the conversions |

For app installs (first open) or in-app actions, you or your developer must edit the app code or use a third-party analytics tool; this is not required for installs from Google Play [M]. Installs from stores other than Google Play need an Android app installs (first open) conversion action [M].

Sources: F386, F387, F388, F389, F376, F377, F420, F52, F76, F191, F42, F403

#### Google Play: linking and what it counts automatically
Linking Google Ads to a Google Play Developer account does three things: it lets you show ads to app users without a remarketing tag, it creates remarketing lists for the linked account's apps automatically, and for apps with in-app billing it records purchases without code in the app [M]. For Android, linking also creates an all-users audience segment [M]; the All users list is created only after the link [M].

To link:
1. You need administrative access to the Google Ads account [M]; a Play Developer account with more than one owner cannot currently be linked, so keep one owner first [M].
2. Send the link request using the Play Developer account owner's email address [M]. The owner approves it. In Data Manager, approvals and unlinking are under Connected products, Manage & link [M].
3. If a request is declined, a new request must be sent by you or by the Play account owner [M].
4. A Google Ads account can request links to as many Play Developer accounts as needed [M]. The Google Ads account owner cannot change the Play Developer account itself, and the reverse is also true [M].
5. To unlink, find the account in the Google Play Manage & link page and click Unlink [M].
6. With cross-account tracking through a manager account, link Google Play to the manager account [M].
7. If you link Google Play in Firebase, check that the app status shows Linked [M].

What Google Play measures once linked:
- Google Ads automatically counts Google Play installs as conversions by default [M]. To stop this, check the conversion action in the Download table and click Remove [M].
- In-app purchases: the purchase value is reported as the conversion value without added code [M]. You choose whether each ad click counts every conversion or only one [M]; the window can be one week to 90 days [M]; for in-app subscriptions only the first purchase and first payment value are recorded [M].
- Google Play as a source measures only downloads and in-app purchases [M]. To create a Google Play conversion, choose the category App download [M].
- Existing Android download tracking code keeps counting, but new tracking code can no longer be installed [M].
- From April 15, 2023, Google Play conversions for installs or in-app purchases cannot be applied to Android apps intended only for children; they cannot be used for new conversions or new campaigns [M].
- Pre-registration conversions: the action is added automatically once the first user pre-registers and cannot be edited or removed [M].

Sources: F376, F377, F446, F330, F379, F381, F382, F385, F383, F380, F378, F384, F345, F315, F407, F408, F409, F404, F405, F77, F416, F415, F358, F406, F401, F402, F79, F80

#### Importing from Google Analytics and Firebase
1. You need administrative access to a Google Ads account or manager account [M], and Android owners need Play Console account ownership [M].
2. Link the property to Google Ads. To change import settings, open the 3-dot icon next to the property and click Manage [M]. Turn on the Import app and web metrics toggle to import site metrics [M].
3. Import the events you want as conversions. Events not imported as conversions are still used to build remarketing lists [M]. Creating an event with code suits tracking a specific button click rather than a URL [M].
4. Check the settings: conversion actions created in the Google Analytics interface are set as secondary [M]. To use one for bidding, change its action optimization in Google Ads; goal category and action optimization can only be edited in Google Ads, not in Google Analytics [M]. If you already optimise to third-party app conversions as primary, set the newly imported Analytics conversions to secondary [M].
5. To report a conversion value, the Analytics property must send it as a number [M].
6. Turn on auto-tagging so conversions are tracked in App Engagement and web campaigns [M].

Facts to know about imported data: Analytics app conversions are imported on a Google Paid Channels basis [M]. View-through conversions are not shown for conversions imported from Analytics, because native Google Ads measurement is required [M]. Choose Secondary to keep an action out of the Conversions column and out of bid optimization [M]. Count every conversion for sales and one conversion per click for leads [M]. The event data variant of iOS measurement needs the Google Analytics property linked to a Google Ads account that runs iOS App campaigns [M]. Google recommends counting mobile conversion types in the Conversions column [M].

Sources: F342, F313, F162, F23, F418, F417, F127, F447, F448, F180, F182, F317, F128, F316, F294, F295, F449, F173, F12, F393

#### Using an attribution partner
Steps and settings named by the help pages [M]:
1. Enable the Google Ads integration in the partner dashboard; Google Ads then creates the app conversion actions by itself. Automatically enabled actions are set to secondary by default [M]. To use one for bidding, change it from Secondary to Primary in conversion setup [M]. A newly created conversion goal is not account-default and does not affect bidding until manually added to a campaign; if a relevant goal exists, the new action is added to it as secondary [M]. A conversion action that was enabled automatically can be disabled again, and that choice is kept [M].
2. Match the settings in the partner dashboard. AppsFlyer: turn on Google Ads Retargeting, and in in-app event postbacks set Sending option to All media sources, including organic [M]. Adjust: Enable reattribution must be on [M]. Kochava: set the _deeplink event type to Session Start and confirm _deeplink is listed under Active Events [M]. Branch: the Click To Install attribution window must be 24 hours or longer for Google Ads (default 7 days) [M].
3. Android apps need an in-app session_start event reported along with the GCLID [M]. Conversion tracking on Search requires a Google Click Identifier to avoid under-reporting [M].
4. Align conversion windows between Google Ads and the partner to reduce reporting discrepancies, apart from unavoidable differences [M]; for Singular they must match [M].
5. Consent status for EEA users must be captured before app conversions are sent to a third-party AAP [M]. If a conversion is passed without user-level consent, Google Ads may use the gbraid for non-user-level app conversion measurement [M].
6. Depending on the setup, an advertiser may need to ask its Google Account Manager to be allowlisted for the gbraid solution [M].

Sources: F52, F53, F90, F200, F201, F202, F360, F170, F288, F171, F121, F445, F306, F120, F443, F307, F444, F304, F305, F289

#### Auto-tagging, GCLID and gbraid
Auto-tagging adds a **GCLID** (Google Click Identifier), an identifier added to the landing address at click time, so Google Ads can match later conversions to the click [M]. It is required for Google Ads conversion tracking [M]. Creating a conversion action turns on auto-tagging automatically, unless cross-account conversion measurement is in use, where it must be turned on manually in each sub-account [M]. Users must always be redirected to the matching final URL, because parallel tracking is not supported in some cases [M].

Where a GCLID cannot be used, Google uses new URL parameters, including gbraid. Conversions measured with them are reported at the same granularity as with the GCLID, using conversion modeling [M]. You can opt out of first-party cookie tracking at any time by disabling conversion linking [M]. A small percentage of advertisers may need to allow arbitrary URL parameters on their website to keep measurement continuous [M]. Mobile app conversions need auto-tagging on, plus the Purchase conversion type, to be used for Smart Bidding [M].

Sources: F443, F414, F436, F437, F413, F292, F286, F287, F440

#### Primary and secondary
Conversion actions must be set as primary (biddable) or secondary (observation-only) because Smart Bidding relies on these signals [M]. Most actions can be set either way, but some cannot [M]. To change, use the Conversion action optimization section of the goal [M]. A conversion action must be primary to be included in Conversions reporting and bidding [M]. Section 2.3 describes the effect on bidding.

Sources: F49, F75, F8, F297, F374, F375

#### Conversion windows
A **conversion window** is the time after an ad interaction in which a conversion is recorded [M]. Each conversion action can have its own window, set at creation or later [M]. You can edit it for webpage, imported, in-app action or phone call conversions [M], in the Settings tab of the action's Edit settings [M].

| Window type | Default if not customised | Notes |
|---|---|---|
| Click-through | 30 days [M] | Counts an install within the chosen time after a click [M] |
| Engaged-view | 3 days [M] | Install: at least 10 seconds of a skippable video ad (after 5 seconds), or the full length if under 10 seconds [M]; for engagement campaigns, an in-app action after at least 10 seconds [M] |
| View-through | 1 day [M] | For installs fixed at 1 day [M] |
| Post-install (install campaigns only) | not stated | Counts an in-app action completed within the chosen time after install [M] |

Further rules:
- Windows of at least 7 days are recommended [M]. For Search and Display a 30-day default applies if not customised [M].
- Worked example [I]: with a 7-day window, a conversion 9 days after the click is not recorded [M]. If 75% of conversions happen between day 25 and day 30 after an ad interaction, set a window at least that long [M].
- A change from 30 days to 10 days applies only to conversions recorded from the day of the change onward [M].
- Smart Bidding (Target CPA, ECPC, Target ROAS) counts and optimises conversions for any window chosen [M]. Enhanced CPC (ECPC) has since ended for Search and Display campaigns [M]; see [module 04](04-bidding-budget.md).
- Assisted conversions are shown for 30, 60 and 90 days regardless of the setting [M].
- In-app purchase conversions: one week to 90 days, with 90 days recommended [M].
- Pre-registration campaigns have an install attribution window of 90 days; attribution sharing settings are under Settings in the Conversions dropdown within Goals [M].
- Wait for the full conversion window to pass before judging performance [M].

Sources: F429, F363, F362, F372, F366, F130, F367, F131, F455, F368, F132, F453, F454, F369, F365, F371, F204, F364, F205, F370, F405, F166, F140, F141, F359, F1131

#### Event details developers must get right
- session_start is required; it is called when the user opens the app or resumes using it [M]. Google recommends the new app conversion API over the legacy API, which it will eventually deprecate [M].
- Your app must pass conversion values to Google Ads for value tracking [M]. The value parameter is required: a float for the amount the user will pay, base or total price, with a dot as decimal separator [M]. Value and currency must be passed dynamically with transaction-specific values [M]; they are added at the conversion level, not inside app_event_data [M].
- One passage says transaction_id must be passed dynamically so each conversion is counted once [M]; another calls it optional but recommended to avoid duplicates [M]. Pass it whenever you can.
- The same conversion can be counted for several accounts by passing multiple conversion IDs in send_to [M]. Cross-account conversion measurement lets a manager account own conversion actions and share them with sub-accounts [M]. After switching to it, managed-account conversion actions stop tracking new clicks, and conversions can only be tracked in the manager account [M].

Retail and travel apps: item_id is required and must match a Merchant Center feed attribute (item_id, item_group_id or display_ads_id) [M]. For Travel, ecommerce_purchase is strongly recommended with item IDs and values [M]. For the Custom scheme, optional parameters include item location IDs, total value and google_business_vertical [M]; the value is hotel_rental for hotels and rentals and real_estate for real estate [M]. A hotel conversion must use the Purchase category for Smart Bidding [M]. App campaigns support business data feed templates only for those verticals plus the custom template; they are specific to App campaigns, and feed performance can be viewed by impressions, clicks, in-app actions and cost [M]. Old or inactive feeds can be deleted from the Actions or Settings menu [M]. For cart data in apps, Google Analytics for Firebase can measure conversions; purchase events must be tracked in the app with item_id matching the feed; the imported purchase action must be Primary and count toward the Purchase goal [M].

Sources: F93, F421, F422, F116, F115, F118, F114, F432, F434, F435, F438, F439, F91, F92, F94, F95, F96, F97, F258, F137, F138, F139, F174, F327, F328, F329, F319

#### Modeled conversions, consent and privacy
Some conversions cannot be tied directly to an ad interaction. [**Modeled conversions**](14-glossary.md#modeled-conversions) are Google's estimates, shown in the Google Ads interface, used in those cases [M]. Google AI estimates conversion likelihood for all users who interacted with the ad, including users whose activity was not directly observed [M]. For app conversions Google may use modeled, privacy-safe data from signed-in users to predict iOS and Android conversions it cannot observe [M].

Rules to know [M]:
- Modeled conversions include click-through and engaged-view conversions but not view-through conversions [M].
- The modeled-conversion information on that help page applies only to App campaigns for installs, not to engagement campaigns [M].
- Modeled conversions can take up to 5 days to appear, on top of existing conversion delays [M].
- Smart Bidding sets bids on the most accurate measurement available [M].
- Set up your Google tag before using conversion modeling [M].

Consent: default consent is optional and can be set in the app manifest (the app's configuration file) to apply automatically to new users [M]. Send the correct consent signals using the latest version of the consent mode API in the in-app code [M]. Consent mode is especially relevant for advertisers in the EEA, UK and CH whose measurement is affected by the ePrivacy Directive [M]. Restricted data processing needs no action from users of the Google Marketing Platform products listed on the help page, and conversion tracking and measurement keep working as normal [M].

Integrated Conversion Measurement began rolling out gradually in May 2025; on Android it improves reporting for app conversions from the EEA and from users who opt out of device-level permissions [M].

Sources: F177, F291, F392, F199, F51, F5, F179, F301, F30, F31, F302, F450, F451, F348, F349

#### iOS: the conversion value schema (short version)
On iOS, Apple restricts what ad networks learn about users. **SKAdNetwork** is Apple's privacy-preserving way of telling an ad network that an install happened and a coarse summary of what the user did afterwards, without identifying the person [I]. Section 2.7 covers it fully. Facts that appear in this sub-section:
- A **fine conversion value** is a number from 0 to 63 sent to ad networks to represent a specific in-app user action [M]. It is sent only when the highest privacy threshold is met [M].
- The conversion value schema is the mapping from in-app events to those numbers. It must include the biddable events you plan to optimise for [M], and those events must exist as biddable conversion events in Google Ads conversion settings [M].
- Set the schema up in only one place [M]; one made in Google Analytics can be exported with the Admin API [M].
- Aim for around 50 installs per day and include high-frequency, impactful events [M]. Every event in the schema should have more than 10 conversion events per day [M]. Choose high-volume events for optimisation [M].
- Google's modeling uses only fine values, not coarse values, and does not currently support SKAN version 4 coarse conversion values [M].
- On-device conversion measurement is for developers running iOS app promotion campaigns with first-party user-provided email addresses [M]. It helps recover in-app conversions not counted because the identifier for advertisers (IDFA) on iOS has decreased after Apple's App Tracking Transparency prompt (ATT) [M].
- Use of the schema to optimise tCPA and tROAS App campaigns is in limited beta [M].

Sources: F18, F19, F4, F310, F20, F21, F22, F311, F312, F308, F309, F17, F303, F6

#### Web-to-app and indirect installs
Web campaigns can be set to optimise for the in-app conversion actions you select, so people clicking a web ad can end in the app [M]. Mobile users who do not have your app are still sent to your mobile website [M]. Links that open the app need website association: App Links (Android) and Universal Links (iOS) fall back to the mobile website when the app is not installed [M]. Google sends a user without the app to the equivalent mobile web page [M]. robots.txt must not block the AdsBot-Google and AdsBot-Google-Mobile crawlers from reading the App Links association file [M]. If an Android App Link fails verification, clicks open the mobile website directly with no dialog [M].

Reporting [M]:
- Indirect installs from web campaigns appear in the All conv. column [M].
- The Web to app first conv. column is unchecked by default; add it through Modify columns [M].
- Web to App Acquisition Measurement does not double count installs, since each conversion is attributed to one campaign [M].
- First open events (and, for first-conversion reporting, in-app actions) for Android and iOS must be imported into the Google Ads account holding the web campaigns [M].
- First-conversion reporting requires bidding on at least one in-app event marked primary [M].
- The feature is not available to accounts whose web campaigns send users to an app store [M]. First conversion events are not counted again for later in-app event completions [M].
- The impacted campaign type and the two app conversion columns exist only in the Full value of web and app - Awareness report [M].

Why bother: Google states that clicks landing in an app convert better than clicks to the mobile website, but its pages give different figures. Several pages say 2 times (and up to 2 times for deep-linked experiences) [M]; one page says 2.8 times [M]. The pages disagree, and no page found shows the sample behind either figure.

Sources: F13, F298, F351, F352, F284, F285, F46, F47, F48, F353, F354, F194, F355, F356, F347, F283, F296, F318, F350, F299

#### Missed conversions and other reports
The missed conversions report in the App advertising hub has an impact calculator [M]. A URL in an eligible web campaign is validated only if it generated mobile traffic in the selected period [M]. The mobile conversions filter lists URLs that do not receive more than a conversion amount you choose, and the missed conversions filter lists URLs that have not reached the lower bound you set [M]. Missed app conversions depend on factors that vary with the operating system [M]; for Android the calculation uses the number of users who have the app installed [M]. App conversion tracking and bidding must be set up to realise the missed conversions shown [M].

For select accounts, Engaged-view conversions, clicks and engagements measure conversions for video ads in App campaigns [M]. Video ad conversion tracking is unique, and billing depends on where the ad is shown (YouTube or the Display Network) [M].

Sources: F192, F332, F333, F334, F335, F336, F44, F391

#### Common mistakes
- Leaving automatically created conversion actions on Secondary and then wondering why bidding ignores them [M].
- Importing Analytics conversions and keeping third-party conversions primary: the help page says to set the newly imported ones to secondary [M], probably to avoid counting the same event twice [I].
- Forgetting auto-tagging [M].
- Judging performance before the window has passed or before modeled conversions arrive (up to 5 days later) [M].
- Setting up an iOS schema in two places [M].

Sources: F53, F200, F317, F414, F359, F5, F20

### 2.5 Firebase and Analytics

#### Why an App campaign needs a measurement layer
An App campaign is bought and run inside Google Ads, but the things you want to count (an install, a first open, a purchase inside the app) happen on the phone or in the app store, outside Google Ads. Something has to sit inside the app, watch these events and report them back, otherwise the bidding system has nothing to learn from [I]. That "something" is an **SDK** ([**software development kit**](14-glossary.md#sdk)): a package of code that the app's developer adds to the app so the app can send events to a measurement service. [I]

Google's help pages name two kinds of measurement service for App campaigns: [**Firebase**](14-glossary.md#firebase) (Google's own app development platform; its analytics part is called Google Analytics for Firebase, shortened here to GA4F) and an [**app attribution partner**](14-glossary.md#app-attribution-partner), a third-party measurement company that Google certifies (also called a mobile measurement partner, covered in 2.6). An integration with one of them is needed to measure App campaign performance. [M] Google's bidding systems rely on measurement solutions such as the Google tag, Google Tag Manager and GA4F. [M]

What you get without extra work, and what needs code:

- App installs and first opens after an ad click are captured by default when you use Firebase or most third-party app analytics providers. [M]
- A **custom in-app action** (a step inside the app that you care about, such as a level reached or a purchase) is tracked only if the relevant code is added to the app, using Firebase or a third-party provider. [M]
- GA4F automatically measures key interactions such as first opens and in-app purchases, for users who have given consent. [M]
- If Firebase is already in the app, you can import Firebase conversions into Google Ads without adding new code. [M]
- Mobile app conversion events (first opens, in-app actions) can be imported from Firebase, from third-party analytics providers or from Google Play. [M] Google recommends tracking installs from app stores other than Google Play with Firebase. [M]

Decision this drives: before launching, choose where the events come from (Firebase, a partner, or both) because every conversion you later bid on must arrive through that route.

Sources: F472, F473, F551, F554, F653, F667, F668, F669

#### Linking Firebase or Google Analytics to Google Ads
A link is the permission setting that lets data flow between the app's measurement account and your Google Ads account. Without a link, Google Ads sees none of the app's events.

Order of work (as the help pages describe it):

1. Put an SDK in the app first. The pages say accounts can be linked only after the SDK is set up in the app, and App Connect (the Google Ads set-up area, see 2.8) asks for the same. [M]
2. For Android, add Firebase to the project and enable Google Analytics in the Firebase project. A new Firebase project must have Google Analytics enabled while it is created; an existing project without it can enable it in Project settings, Integrations tab. Once enabled, the project's apps are linked to Google Analytics data streams. [M]
3. In Google Ads, linking Google Analytics 4 (GA4) and Firebase starts from the Admin icon. [M] The other route is Tools, then Data manager, then Connected products, then Manage & link, where you choose Google Analytics or Firebase as the data source. [M] Setting up an SDK link needs administrative access to a Google Ads account or manager account. [M]
4. Check your role on the other side. For a GA4 property the Google Account doing the link must be an administrator or editor of that property. For a Firebase project it must be an owner of the project. [M]
5. Turn on the toggle that imports app and web metrics and Google Analytics audiences (the pages recommend it). [M] The pages say that app and web metrics can be activated only after the accounts are linked, and that data flows from Google Analytics to Google Ads through an ads-side control on the link. [M]
6. Keep the "Enable Personalized Advertising" option on (it is on by default). If it is turned off, Firebase or Google Analytics lists cannot be used for remarketing in App engagement or Web campaigns. [M]
7. For iOS, the Firebase project needs an App Store ID if you want to create conversions from iOS key events, and Google recommends adding Apple's AdSupport framework so audiences and campaign attribution work. [M]
8. Wait. After linking accounts or marking an event as a key event, the change can take 24 to 48 hours to propagate. [M] Separately, Google Analytics data usually imports in under an hour (longer for larger accounts), and after you click Save changes imported data can take about 5 minutes and sometimes a few hours to appear. [M]

If you measure conversions through a manager account, or want several managed accounts to use Firebase audiences, link the Google Analytics property or Firebase project to the manager account. [M] Each linked Google Ads account then gets access to the audiences. [M]

Google states that linking a Google Analytics property is correlated with a 23% increase in conversions and a 10% lower cost per conversion. [M] This is a correlation reported by Google, not a tested effect of the link alone. [I]

A Google Play link is separate. To re-link accounts after they were declined or unlinked, send a new link request to the Play account owner. [M] The "Data and Account access" link type will be deprecated with the launch of the new Play Console; existing links keep working in the classic Play Console until then. [M]

Common mistakes: linking before the SDK exists (the link has nothing to read); linking with a Google Account that lacks the owner or administrator role; expecting numbers the same hour (see the 24 to 48 hour delay).

Sources: F850, F851, F504, F505, F506, F507, F508, F509, F510, F514, F515, F516, F532, F533, F534, F535, F536, F537, F538, F539, F540, F543, F544, F546, F547, F550, F552, F555, F557, F572, F885

#### Who may do what inside Google Analytics
Three layers of permission interact: your Google Ads access, your Google Analytics access, and (for Firebase) your Firebase project role.

| Action | What the pages require |
|---|---|
| Set up a Google Analytics property | Edit permission in the Google Analytics account [M] |
| Create conversions from Google Analytics in Google Ads | Administrator or editor of the property [M] |
| Mark an event as a key event | Viewer or above at property level [M] |
| Import key events as conversions | At least Marketer access in Google Analytics [M]; the Marketer role can import key events and edit attribution-model settings [M]. Another page states the pair "Admin access in Google Ads and Edit access in the linked Google Analytics property" [M] |
| Create Analytics audiences from inside Google Ads | A Google Ads linked user holding Administrator, Editor or Marketer on the linked property [M] |
| Assign roles at account or property level | Only an Administrator at that level [M] |

Further rules: [M]
- Google Analytics offers five roles and two data restrictions. A restriction inherited from a parent cannot be removed lower down, though more can be added.
- The Administrator role has full control and can manage users. The Viewer role can see settings and data and change what appears in reports (for example adding comparisons). The Analyst role can share explorations.
- When a Firebase project is linked, its users are sorted into four Firebase virtual users by their highest Firebase permission. An Analytics Administrator can change the role and restrictions of those virtual users, which affects everyone in the group, and the assignments persist until the Firebase link is deleted. Links made before January 4, 2023 may give different roles than the current table describes.
- Linking a Google Ads account to a property automatically grants Analytics roles to its Google Ads users; those grants persist until the Google Ads link is deleted. Linked user access is viewed in Admin, then the linked property, then Google Ads Links.
- Restricted metrics (for example under the "No Cost Metrics" restriction) are hidden and users see 0 instead; restricted users cannot use, count or add triggers to audiences built on restricted metrics.

Sources: F474, F512, F549, F570, F598, F599, F600, F601, F602, F603, F604, F605, F606, F607, F608, F609, F610, F611, F613, F616, F686, F775, F776, F924, F925, F926, F927, F928

#### Key events, conversions and the primary or secondary setting
A **key event** is a Google Analytics event (for example a purchase) that you flag as important. Only events marked as key events can be imported into Google Ads as conversions, and the events you plan to bid on in App campaigns must be marked as key events. [M] E-commerce events are enabled as key events automatically. [M] Events chosen in the Events section of Google Analytics are marked as key events there. [M] Key event values measured in Google Analytics are imported automatically into Google Ads. [M]

A **conversion action** in Google Ads is a definition of one countable event. Each is either primary (counted for bidding) or secondary (reported only, not used for bidding). [I] Secondary actions are used only for reports and observations, not bidding. [M] Conversions created from Google Analytics are secondary by default, to avoid counting the same event twice for bidding, and can only be changed to primary inside Google Ads. [M]

To create conversions from Google Analytics, auto-tagging (the setting that appends a click identifier to your ad's landing URL) must be on in the Google Ads account. [M] Enabling it when linking to a manager account turns it on for every Google Ads account directly linked to that manager account. [M] Conversion changes made on the Google Analytics side appear only on the Change history page in Google Ads. [M]

For bidding on value, in-app actions must first be set up as conversion events in Google Ads or through Firebase before you can optimize for them. [M] Target ROAS (tROAS, a bid strategy that aims for a target ratio of conversion value to ad spend) requires the GA4F SDK. [M] It can optimize for any first-party in-app event, but Firebase SDK events and Google Play codeless conversions must pass a dynamic revenue value, meaning the actual amount of each purchase, not a fixed number. [M]

Worked example [I]: a campaign spends 1,000 USD in a week. The linked purchase event arrives 180 times with values summing to 4,500 USD. ROAS = 4,500 / 1,000 = 4.5, which is 450%. A target of 400% is met; if every purchase had been passed with the same fixed value of 10 USD, the sum would be 1,800 USD (180 x 10) and the system would see 180% and could not tell large buyers from small ones.

Decision this drives: mark only the events you want the system to chase as key events and primary; leave supporting events secondary so they inform reporting without steering bids.

The Conversion management link opens the last Analytics property you accessed, and you can switch with the property selector. [M] For properties linking for the first time, the default credit setting is Google Paid Channels. [M]

Common mistakes: marking an event as key in Google Analytics and expecting it to bid immediately (it arrives as secondary, and changes take 24 to 48 hours); forgetting auto-tagging; sending purchases without a value when using tROAS.

Sources: F475, F476, F477, F478, F796, F797, F512, F513, F546, F548, F556, F567, F568, F569, F571, F572, F614, F617, F618, F760, F817

#### Event names and recommended events
Custom event names must not start with the reserved prefixes firebase_, google_ or ga_; for on-device measurement (see 2.7) events with these prefixes fail to be tracked. [M]

For remarketing (showing ads to people who used the app), an app can send events to Google Ads in one of three ways: Firebase, a third-party app analytics SDK, or a server-to-server integration. [M] With Firebase you implement the recommended events for your business type, and conversion event data must be shared from both Firebase and Google Ads. [M] If a third-party analytics provider is used, it must be linked to Google Ads before data segments can be created. [M] The product or item identifiers in app events must match the business data feed: for travel types the item_id, origin and destination, for Education, Jobs, Local deals, Real estate and Custom the item_id against the feed's primary key. [M] An advertiser with several lines of business should set google_business_vertical when a user views a specific product so each vertical gets its own segments. [M]

Conversions with cart data (product-level detail of each purchase) require the Google Ads and Merchant Center accounts to be linked, and someone who can edit the website or app code must add the cart data parameters; they can be deployed with the Google tag, Google Analytics e-commerce tracking, Firebase or Search Ads 360. [M] Dynamically generated values such as product IDs must be passed by the developer. [M]

Sources: F463, F481, F517, F577, F578, F579, F580, F581, F582, F583, F584, F585, F586, F678

#### SDK versions that matter on the Firebase side
| Requirement | Version | Source context |
|---|---|---|
| Firebase SDK, general minimum on one iOS-measurement page | 6.32.2 or newer [M] | iOS 14 era measurement page |
| Firebase iOS SDK, to maximize on-device measurement benefits | 12.12.1 or later [M] | on-device measurement page |
| Firebase iOS SDK or the standalone on-device conversion SDK, for partner integrations | v11.14.0 or later [M] | partner integration page |
| On-device measurement, event data variant | newest default GA4F SDK; 11.14.0 was current in June 2025 [M] | on-device conversion page |
| On-device measurement, first-party data variant | latest GA4F SDK [M] | on-device conversion page |
| Android, to activate deferred deep links (see 2.8) | 17.2.0 or newer, with firebase-core dependencies removed and firebase-analytics 17.2.0+ in build.gradle [M] | deferred deep link page |

If the app uses scenedelegateUI or SwiftUI with the Firebase SDK, the pages tell you to contact your Google Account Manager for guidance. [M] The pages give different Firebase minimums because each page is about a different feature; check the feature you are enabling rather than assuming one number. [I]

Sources: F465, F466, F467, F479, F480, F483, F484, F488

#### Consent and privacy settings that change what you can measure
- If the user consents, SDKs collect data for personalized ads. The GA4F SDK must be implemented and kept updated; if a consent management platform (CMP, the pop-up tool that asks visitors for consent) is used its SDK must be updated; and if an app attribution partner is used, consent must be implemented separately for that partner's SDK. [M] Using a CMP partner helps ensure compliance with Google's privacy policies. [M]
- Consent mode is required only when targeting audiences in the European Economic Area (EEA); any advertiser may use it. With remarketing audiences, consent signals for personalized advertising must be passed back. [M]
- **Restricted data processing** (RDP) limits how Google uses certain identifiers to ad delivery, debugging, improving and developing, reporting and measurement, and security and fraud detection. [M] Under the U.S. state privacy law addenda Google acts as your service provider for data processed while it is on. [M] You can turn it on for particular users with the restricted_data_processing parameter in the tag, for all users in applicable U.S. states with a checkbox on the remarketing tag setup, or through a field in Google Tag Manager's Conversion and Remarketing tags. [M] Where applicable, Google turns off ads targeting and activates RDP when it receives a Global Privacy Control (GPC) signal from users in the listed U.S. states. [M]
- Limits of RDP: adding users to remarketing lists and similar-audience seed lists is unavailable; it applies only to audience lists made with the Google Ads tag; it does not cover data you send to third parties you enabled; ads with third-party tracking or serving can still serve where eligible, for example on the Google Display Network. [M] From July 1, 2023, advertisers in California who do cross-context behavioral advertising cannot use RDP, including for Customer Match. [M] If you build an audience with enhanced conversions or offline conversion imports and export it for personalized advertising, RDP may not be available. [M]
- Google does not require partners to sign the IAB Multi-State Privacy Agreement, and does not require the IAB's GPP (Global Privacy Platform); GPP is one optional method. [M]

Sources: F528, F529, F530, F531, F619, F620, F621, F622, F623, F624, F646, F690, F691, F692, F693, F694, F695, F696, F697, F778, F883, F884, F929, F930, F931

#### Seeing Google Analytics data inside Google Ads
Imported site and app metrics are labeled "Google Analytics" in the metric picker, and the Google Analytics columns must be added to reports before imported stats show. [M] The linked property supplies engagement metrics to those columns. [M] The site stats export feature must be enabled on the link before stats can be imported. [M] Google Analytics must be linked to both Firebase and Google Ads, with the desired events marked as key events, to keep tracking accurate. [M]

Sources: F511, F612, F739, F816, F876

### 2.6 Attribution partners

#### What an app attribution partner is
An **app attribution partner** (AAP; also called a mobile measurement partner, MMP) is an independent company whose SDK sits in your app, records installs and in-app events, decides which ad network gets credit, and reports the result to each network, including Google Ads. [I] Google's AAP program certifies a select set: Adjust, Airbridge, AppsFlyer, Branch, Kochava, Singular and Tenjin. [M] Google currently supports deferred deep links (see 2.8) in five of them: Adjust, AppsFlyer, Branch, Kochava and Singular. [M]

Facts that shape how you work with a partner:

- Google Ads needs either Firebase or a supported AAP to track conversions; for example App campaigns for engagement must track conversions with one of the two. [M]
- Google Ads automatically creates and enables app conversion actions when it receives data from a third-party AAP. [M] An automatic conversion action update applies only to AAP conversions sent through the partner API the pages call ACAPI, not to Firebase conversions. [M]
- App attribution sharing (the setting that lets the partner and Google Ads exchange attribution data) is on automatically for App install campaigns. Unchecking its box turns off sharing of "Participated in-app actions". [M]
- Google Ads support cannot help with a partner's website or platform; contact the partner directly. [M]
- Using partner settings wrongly shows up as missing or low conversions, so the partner's own configuration (table below) is part of campaign set-up, not an optional extra. [I]

When to choose a partner instead of Firebase: no page found says which one a given advertiser should pick. The pages only state that one of them is required, that installs from non-Google-Play stores are best tracked with Firebase, and that some iOS features (Integrated Conversion Measurement, see 2.7) read events from the partner. [M] The choice therefore usually follows what the app already uses: if a partner SDK is already the source of truth for all channels, link it; if not, Firebase is the lighter route. [I]

Sources: F551, F636, F638, F644, F661, F677, F680, F701, F937

#### Linking a partner with a link ID
A **link ID** is a code created in Google Ads that you paste into the partner's account so the partner knows which Google Ads account to send conversions to. [I]

1. Creating a third-party app analytics link ID requires administrative access to the Google Ads account. [M]
2. Create a separate link ID for each app you track. [M] If your provider is not in the drop-down, choose "Other provider" and enter the provider's ID. [M]
3. The new link shows Unverified until the link ID is added to the provider's account and conversion data starts flowing into Google Ads. [M]
4. Regenerating a link ID makes the old one stop working, so the provider must be given the new one. [M]
5. When one app is managed in several Google Ads accounts, Google recommends setting up the link ID in the manager account. [M] Only the owner of a link ID can share it, and one account can share one link ID with at most 20 other accounts. [M]
6. After the link exists, import conversions: this needs the link plus events set up in the provider's account. [M]

Sources: F647, F648, F649, F650, F651, F652, F670, F671, F672, F673, F861, F862, F863

#### Partner-by-partner settings
All rows below are from Google's help page for partner integrations unless noted. [M] "Compatibility" means the SDK versions the page lists as required; "EEA consent" means the versions the page lists for compliance with consent rules in the European Economic Area.

| Partner | Compatibility (minimum SDK) | EEA consent compliance | Settings to check |
|---|---|---|---|
| Adjust | Android v4.12+; all iOS versions compatible; also iOS v5.4.1+ with the Adjust ODM plugin [M] | Android v4.26.0+, iOS 4.25.0+; addGranularOption for third-party sharing must be enabled [M] | Probabilistic Modeling is disabled by default and its attribution window must be 24 hours (default 6 hours); to change Adjust deferred-deep-link postbacks, set up a deferred deep link callback [M] |
| Airbridge | iOS v4.4.1+ [M] | implement autoStartTrackingEnabled on Android and iOS [M] | for server-to-server setup, ask your Airbridge customer success manager (CSM) about referring-URL click identifiers [M] |
| AppsFlyer | Android v4.8.5+; iOS v6.17.1+ [M] | Android and iOS v6.13.0+ [M] | Advanced Data Sharing must be enabled for Google Ads (disabled by default); Sending Option: "Events attributed to any partner or organic"; enable "Deferred deep linking with Google feeds"; for re-engagement, enable it and configure all app events in AppsFlyer; ask your CSM for referring-URL click identifiers [M] |
| Branch | Android v5.1.3+, iOS v1.43.1+; iOS v3.13.3+ with setSDKWaitTimeForThirdPartyAPIs set to 5 seconds or longer [M] | Android v5.9.0+, iOS v3.2.0+ [M] | "Use ad partner attribution settings" overrides the Configuration attribution windows; best practice for re-engagement is an inactivity window of 0 days; the legacy TUNE SDK is unsupported (migrate to Branch) [M] |
| Kochava | iOS v9.1.0+ and the KochavaGoogleODM module [M] | Android v5.3.0+, iOS v7.5.0+ (or 8.1.0+); implement the sleeping-the-tracker method on both [M] | Click Reconciliation for Modeled Lookback must be 24 hours or longer (default 7 days on Android, disabled on iOS) [M] |
| Singular | Android v12.0.0+, iOS v11.0.6+; iOS v12.8.1+ with enableOdmWithTimeoutInterval in SingularConfig set to 5 seconds or longer [M] | set the user's consent status before SDK initialization for best performance [M] | Probabilistic Attribution lookback must be 24 hours (also the default); confirm the app is enabled to track deep linking; for re-engagement enable Re-engagement Tracking under App-specific Configuration [M] |
| Tenjin | iOS v12.7.0+ [M] | Android v1.15.0+, iOS 1.14.0+ [M] | Probabilistic Matching attribution window must be 24 hours (default 1 hour) [M] |

Two notes. For iOS partner integrations the page requires either Firebase iOS SDK v11.14.0 or later, or the on-device conversion standalone SDK. [M] The Adjust row contains two statements ("all iOS versions compatible" and "iOS v5.4.1+ with the ODM plugin"); the page does not say how they relate, and the likely reading is that the second applies to the on-device measurement feature. [I]

Why the 24-hour windows matter: a probabilistic (statistical, non-ID) match assigns an install to an ad click by signals such as time and device type. [I] If the partner's window is shorter than 24 hours, installs that happen later than that after the click could not be matched to Google, so Google would see fewer conversions than occurred. [I]

Sources: F468, F469, F470, F485, F486, F487, F488, F489, F490, F491, F492, F493, F494, F495, F496, F497, F498, F499, F500, F501, F502, F503, F630, F639, F640, F641, F642, F643, F684, F685, F736, F737, F738, F811, F812, F868, F874, F909, F910

#### Click trackers, redirects and final URLs
A **click tracker** is a link that records the click on a third party's server and then redirects the user on. Google's destination mismatch policies do not permit third-party click trackers or other redirects as the final URL. [M] Third-party AAP links such as Branch links or AppsFlyer OneLink are not supported as final URLs because they involve redirects; do not use third-party dynamic routing links either. [M] They are also not supported for deferred deep links; smart links likewise. [M] Third-party click trackers can supplement Google Analytics 4 and third-party app analytics as a measurement option, and you should use only Google-specific tracking links from partners that comply with the policy. [M] App Connect click trackers can use Android and iOS tracking templates across most campaign types except App campaigns. [M] App Links and Universal Links (see 2.8) use your existing destination URL and allow tracking parameters. [M]

Sources: F634, F637, F657, F666, F674, F675, F676, F687, F864

#### Conversion windows and attribution reports
The **conversion window** is how many days after an ad interaction a conversion still counts for that ad. For most third-party providers the default is 30 days. [M] A window can be set from 1 to 90 days depending on the source, and the click-through window to 1 to 30, 60 or 90 days depending on the source. [M] Attribution and conversion window settings for Google Analytics conversions can be changed in Google Ads or in Google Analytics, except that when "Paid and organic channels" is chosen in attribution settings the window changes must be made in Google Analytics, which also supplies the count and click-through window settings. [M]

Worked example [I]: with a 30-day click window, a person who taps an ad on 1 March and installs on 20 March (19 days later) is counted for the ad; with a 14-day window the same install is not counted.

Reading the Attribution reports: they show only last-click conversions that fall inside the chosen window, and for assisted conversions to show, the converted click must be within the window; a longer window lets the report show keywords earlier in the path. [M] The attribution time lag report covers only google.com ad interactions that lead to conversions, not conversions credited to the Google Display Network or search partners. [M]

Sources: F662, F663, F664, F665, F679, F689, F763, F764, F765, F893, F894

#### SKAdNetwork conversion value schema
A SKAdNetwork conversion value schema (the mapping from in-app behavior to Apple's limited codes, see 2.7) can be set up in Google Analytics 4, through a Google-approved AAP, or directly in the Google Ads API. [M]

Sources: F631, F645

### 2.7 iOS measurement

#### Why iOS is different
On Android, an install can be matched to an ad click using an advertising identifier. Apple changed this for iOS 14 and later: an app must show Apple's **App Tracking Transparency** (ATT) prompt asking the user's permission to track, and only users who accept make Apple's advertising identifier (the IDFA, "identifier for advertisers") available. [I] Google's pages say new privacy measures for iOS 14 users may affect conversion tracking in Google Ads. [M]

What this means for set-up, per Google's pages:
- Consider implementing the ATT prompt and Apple's AdSupport framework to collect consent and the IDFA. [M]
- Users who accept the prompt increase observed conversions, which improves conversion modeling and campaign optimization. [M]
- For iOS tracking, the ATT prompt must be shown before the first_open event. [M]

Apple supplies an alternative that needs no identifier, and Google measures iOS in three layers: **SKAdNetwork** reports, **on-device conversion measurement**, and modeled conversions. Each is explained below. Google does not currently support Apple's newer AdAttributionKit (AAK) for attribution. [M]

Sources: F703, F707, F708, F766, F777

#### SKAdNetwork
**SKAdNetwork** (SKAN) is Apple's framework in which an ad network learns that an install happened, but only in aggregated, delayed and coarse form, without user identity. [I] Google's pages describe these limits: the data is aggregated and limited to 64 possible conversion values (the small numeric code an app can set to summarize what a user did after install) and predefined activity windows; reports have variable delays and Google recommends checking them every 30 days. [M] Only SKAdNetwork installs appear in Google Ads, in the dedicated SKAdNetwork report. [M] Redownload versus new install counts depend on configured options, which can cause report discrepancies. [M]

For iOS App campaigns, SKAdNetwork must be set up and configured, and advertisers should evaluate setting up the app within the SKAdNetwork framework. [M] The conversion value schema can be set up in Google Analytics 4, an approved partner, or the Google Ads API (see 2.6). [M]

Campaign count limit: without on-device measurement event data, Google recommends 8 or fewer app install campaigns per iOS app. [M] It is not a hard limit, but going over it degrades performance and SKAdNetwork reporting. [M] The limit is to be removed in the future for apps with on-device measurement event data. [M] The pages do not give the mechanism behind the number. Worked example: an app running 11 install campaigns is 3 over the recommended 8 [I]; the fix is to merge campaigns, not to add more.

Modeled conversions: Google estimates conversions it cannot see directly. Example signals in its conversion modeling are device type, conversion type, time of day, country and browser. [M] The "App install modeled data" in the calculator on the App advertising hub estimates iOS installs that cannot be observed directly because of ATT. [M] Some discrepancy between Google's modeling and SKAdNetwork reporting is normal and expected. [M] App attribution partners do not receive attribution claims on modeled conversions, so their reporting differs from App campaign and SKAdNetwork reporting. [M]

Sources: F703, F705, F706, F714, F715, F716, F717, F719, F747, F753, F754, F755, F758, F767, F769, F631, F645

#### On-device conversion measurement (ODM)
**On-device conversion measurement** matches an ad interaction to a conversion on the phone itself, so no identifier that points to a person is sent to Google or others. [M] It has two variants: one using first-party data (information your own app collects, such as an email address or phone number from a signed-in user) and one using de-identified, temporary app event data. [M] Google recommends iOS App campaign advertisers implement both. [M]

| | First-party data variant | Event data variant |
|---|---|---|
| Fits when | the app collects first-party data from signed-in users, with a sign-in that collects emails or phone numbers [M] | the pages state no fit condition beyond the common requirements below [M] |
| What you must do | call the on-device measurement API with the email or phone data gathered; use the latest GA4F SDK [M] | use the newest default GA4F SDK (11.14.0 was current in June 2025); verify the integration with Google's tutorial for measuring iOS ads conversions with event data [M] |

Common requirements and limits: [M]
- The app must be able to run on iOS 12 or later.
- Events must come from a primary (Standard) GA4F property, not a sub-property; custom event names must not start with firebase_, google_ or ga_.
- It is not compatible with Firebase audience-triggered events (events created by audience matching).
- Use Firebase iOS SDK 12.12.1 or later to maximize performance benefits.
- It is inactive for all users in the EEA, the United Kingdom and Switzerland. Consent mode requires correct implementation of consent mode or the IAB Transparency and Consent Framework (TCF v2.0).
- To opt out, exclude the GoogleAdsOnDeviceConversion library from the app build.

Google reports a median 19% reduction in CPA on Google-owned inventory for advertisers using first-party data with a majority of users logged in. [M]

Sources: F462, F463, F464, F465, F480, F481, F632, F633, F704, F706, F720, F722, F723, F724, F725, F726, F727, F728, F729, F730, F731, F732, F734, F735

#### Integrated Conversion Measurement (ICM) on iOS
**Integrated Conversion Measurement** is Google's name for an iOS solution that pairs on-device measurement with your app attribution partner's reporting [I]. To use it you need an active iOS App campaign for installs, on-device measurement implemented using event data, and the first_opens and post_install events from the partner imported into Google Ads. [M] With a server-to-server partner integration you must pass the on-device measurement info string to the partner. [M] ICM data is read in the partner's interface, and attribution is more real-time except for some partner-level delays in some regions. [M] On Android no action is needed: improvements roll out automatically with partners. [M] Without ICM, rely on the Modeled conversion reporting in Google Ads or the SKAdNetwork report. [M]

Sources: F654, F655, F656, F659, F660, F750, F751, F759

#### Clicks that start on the web: GCLID, WBRAID, GBRAID
The **GCLID** (Google click ID) is the identifier added to a landing page address when auto-tagging is on, and it ties a later conversion to the click. [I] Since April 26, 2021, Google no longer sends the GCLID for iOS 14 traffic from ads on a handful of Google apps; for that traffic reported website conversions and offline conversions imported from clicks may decrease. [M] Instead, a parameter called **wbraid** is used for web, and **gbraid** is added to landing page URLs for all iOS 14.5+ clicks when auto-tagging is enabled. [M] They help attribute iOS conversions and work with conversion modeling. [M] GBRAID measures conversions non-uniquely, like a campaign ID, without linking them to individual users or events. [M] When any Google first-party tag is on a website it passes the right parameter when it detects an ad interaction from iOS 14 traffic. [M] By default these tags with a linked Google Ads account set a new first-party cookie on your domains to attribute conversions to ATT-affected ads. [M]

To use gbraid your website must support correctly set up deep links, allow arbitrary URL parameters, and have a tracking template compatible with URL parameters. [M] Google signals must be turned on in Google Analytics to see cross-device conversions in Google Ads. [M]

Web-to-app: SKAdNetwork gives improved observability of web-to-app conversions only on Safari; Chrome and Firefox remain unsupported, leaving small gaps. [M] Web to App Acquisition Measurement is available on Search, Shopping, Travel, Discover, AdMob and YouTube inventories. [M]

Sources: F542, F629, F658, F709, F710, F711, F712, F713, F718, F721, F756, F757, F795

#### Reading iOS and app reports
- Use campaign-level totals for spend and performance; asset-level reports count each asset in an impression, so their metrics are often higher than campaign totals, may show served cost rather than billed cost, and may exclude auto-created asset costs. [M]
- Performance ratings use the last 14 days of data, so compare metrics using the Last 14 days range. [M]
- In Modify columns, check View-through conv. and All conv. (by conv. time) to show those metrics. [M] Google Analytics columns must be added to see imported stats. [M]
- The calculator on the App advertising hub (see 2.8) can filter its data by app platform, Android or iOS. [M]
- Reports can be scheduled by email on an ongoing basis. [M]

Sources: F553, F739, F740, F741, F742, F743, F746, F748

### 2.8 Deep links

#### What a deep link is and the three types
A **deep link** is a link that opens a specific page inside an app (for example a product screen) instead of the app's home screen. [I] It can take users directly to specific parts of an app, which reduces friction and increases engagement. [M] Deep links are not set up automatically when you create an app, and iOS and Android handle them differently. [M]

| Type | Platform | How it works | If the app is not installed | Google's position |
|---|---|---|---|---|
| **App Links** | Android | an ordinary web address that Android hands to the app when the app has verified it owns that address [I] | the user goes to the mobile website [M] | recommended [M] |
| **Universal Links** | iOS | same idea on iOS [I] | the user goes to the mobile website [M] | recommended [M] |
| **Custom scheme** (own address style such as myapp://page) | both, mainly Android in the pages | the app registers a private address form [I] | an error page opens instead of a website [M] | allowed, including for App campaigns for engagement, but a fallback when App Links or Universal Links are not feasible [M] |

App Links and Universal Links use the same URL as the web link, which is why they fall back to your website, and they are secure. [M] They use your existing destination URL and allow tracking parameters. [M]

What each type needs on your side:
- App Links: declare the http and https schemes in intent filters in the app manifest, include the BROWSABLE category, and set android:autoVerify to true to enable verification. [M] On Android 12 and newer verification is done per intent filter, effectively per host. [M]
- Universal Links: an apple-app-site-association (AASA) file with no extension, served over HTTPS at the domain root or in .well-known. [M]
- Both: the website must host assetlinks.json (Android) and the AASA file publicly over HTTPS with a correct Content-Type such as application/json, and crawlers must be able to reach them. A missing or unreachable file is a first thing to check when validation fails. [M] If the app uses App Links or Universal Links a Digital Asset Link JSON file must be added to the website. [M]

Rules for good deep links: [M]
- Create them only for pages that have a clear, equivalent destination in the app.
- For apps that require login, hold the deep link destination, prompt login, then forward the user to that page.
- Always provide a relevant fallback page on your mobile website for users without the app.
- For Google Ads the final deep link URL must be non-redirecting such as an App Link or Universal Link, even if a third-party tool is used elsewhere. Firebase Dynamic Links are not supported as the primary deep link.
- Google Search ranks deep-linked content using web page content, not app content, so app content does not affect Search rankings.
- Google Play Console Deep Link Patching lets developers fix Android App Links without a new app release, for the current app version only.
- Linking Google Ads with Google Analytics helps developers find broken deep links and new deep-linking opportunities. Regularly fix misconfigured deep links.

Why this matters: Google states that advertisers using deep links see over 2X uplift in conversion rates on average (Google data, February 2022), and that App Connect deep linking drives on average 2 times higher conversion rates for app ad clicks than the mobile website. [M] **Uplift** means the relative increase compared with a baseline; worked example [I]: a mobile website converting 2.0% of clicks versus an app destination converting 4.0% would be a 2X uplift. These are Google's own averages, not a guarantee for one account.

Sources: F626, F627, F628, F688, F752, F788, F789, F791, F793, F802, F829, F831, F835, F836, F838, F839, F840, F841, F842, F843, F844, F845, F849, F852, F854, F855, F856, F859, F871, F887, F666

#### Deferred deep links
A **deferred deep link** (DDL) is a deep link for a person who does not have the app yet: they are sent to the app store, install, and on the first open land on the intended in-app page rather than the home screen. [I] It is only for users who have not yet installed the app. [M] The user must install and open the app within 24 hours to be taken to the link. [M]

Where and how, as of December 2026 per the help pages:
- Ad group deferred deep links work only for AdMob and YouTube campaigns on Android. [M] Android App campaigns for installs use ad group DDL instead of ad group deep links. [M] To set one up, enter the in-app page URL in the App URL field under Advanced options of the App campaign assets; to edit, change that field. [M]
- Deferred deep links also appear for dynamic ads served by feeds in App campaigns, and those deep links must be allowlisted for it to work. [M] To enable DDL in a supported partner you need working deep links in the attached feed or submitted as an ad group DDL. [M]
- Deep links must be implemented through a custom scheme or Android App Links. [M]
- Deferred deep linking must be enabled in the measurement SDK, either GA4F or a supported partner; the latest GA4F SDK is required. [M] Third-party deep links and smart links are not supported. [M]
- Reporting: DDL performance is reported as an asset with impressions and clicks, and the performance stats are tied to the app install, not to the DDL open. [M]

Set-up on the Firebase side (Android): [M]
1. Use GA4F Android 17.2.0 or newer; remove all firebase-core dependencies and use firebase-analytics 17.2.0+ in build.gradle.
2. Add the meta-data tag the help page gives to the application tag.
3. GA4F saves the link under the key "deeplink" in the SharedPreferences file google.analytics.deferred.deeplink.prefs.
4. To test, Logcat must show gmp_version of at least 18200; the test DDL made for diagnostics expires after 24 hours and must then be repeated.

On the partner side: in AppsFlyer enable "Deferred deep linking with Google feeds" under Configuration, Integrated Partners, Google Ads; for Adjust, setting up a deferred deep link callback is how you change or disable the DDL postback behavior. [M]

For iOS App campaigns for engagement, the App URL under Advanced Options sets the page users open after installation. [M]

Sources: F461, F482, F483, F484, F545, F635, F636, F637, F634, F733, F792, F803, F804, F805, F807, F808, F809, F810, F811, F812, F813, F814, F815, F846, F847, F848, F872

#### Setting up and testing in App Connect
**App Connect** is the area of Google Ads where deep linking and app conversion tracking are set up. [M] Open it from Tools, then Planning, then App advertising hub. [M] It is available for advertisers who run Search, Performance Max or Shopping campaigns alongside App campaigns. [M] The hub shows the status of conversion tracking and deep linking set-up; each tracking step shows Completed when finished; it lists campaigns not using a Smart Bidding strategy so you can switch them; and the "Optimize your App Connect set-up" component checks status every 6 hours and targets only campaigns with deep linking enabled but missing conversion tracking or bidding. [M]

Testing steps:
1. Use the **deep link validator**. It can check a custom scheme for Android, or one specific deep link for Android or iOS, and produces a detailed report of every check, which you can view, send or download. [M]
2. To edit an ad group deep link, update the URL in the App URL field and select Save. [M] For app engagement ads, click Test App URI to test on a phone by scanning a QR code. [M] App engagement ads need a deep link set up by you or your developer instead of a destination URL. [M]
3. Use the **deep link impact calculator** tab in the App advertising hub. Spend coverage is the share of current mobile spend sent through deep links into your app (the example shows 29.4%). [M] Worked example [I]: 10,000 USD mobile spend a month with 2,940 USD sent through deep links gives 2,940 / 10,000 = 29.4%. The tool's example says implementing the top 10 URLs could earn 2,000 to 3,000 more conversions and raise coverage by 12.5%. [M] URLs can be checked with "Check in Deep Link Validator", the tool reflects implementation as of the previous day, and the full report downloads with the Download Report button at the top right. [M]
4. If the calculator shows verification required or low confidence, a manual verification form (Account and App IDs) may be needed; it typically takes 10 to 15 days. [M] If validation fails, check for missing assetlinks.json or AASA files and that crawlers can reach them. [M]
5. For Flutter apps, there are two set-ups (app and web). The Flutter Deeplinking Validator checks Android only; iOS checks are in development. [M]

A mobile app set-up checklist item says the app should have a feed with deep links and custom schemes, if applicable. [M]

Sources: F790, F794, F798, F799, F800, F801, F806, F818, F819, F820, F821, F822, F823, F824, F825, F826, F827, F828, F830, F832, F833, F834, F837, F857, F858, F860, F867, F869, F870, F871

### 2.9 Engagement campaigns and audiences

#### What an App campaign for engagement is
An [**App campaign for engagement**](14-glossary.md#app-campaign-for-engagement) (ACe) shows ads to people who already have your app, to bring them back or to push them toward a specific action, instead of finding new installers. [I] Facts from the help pages:

- To create one, set the Campaign subtype to App engagement. [M] The campaign must track conversions with Firebase or a supported attribution partner. [M]
- The ad needs a deep link (see 2.8) set up by you or your developer, not a destination URL. [M] Google recommends App Links for Android and Universal Links for iOS; custom scheme links are allowed but a fallback. [M]
- Ads can show the app icon and an "installed" badge for users who already have the app. [M] If a user without the app sees an engagement ad, it typically appears as an app install ad with an Install button leading to the app store. [M]
- A re-engagement click counts only if the app is launched within the re-engagement click-through lookback window. [M] Engaged-view app download conversions count only if the install happens within 2 days of the engagement. [M]
- ACe metrics can take longer to show accurate performance than install campaign metrics. [M] Location and language targeting can shrink the audience and may reduce effectiveness. [M]
- Without a GCLID, ACe measure only Display and YouTube, not Search. [M]
- Campaigns need a privacy policy that discloses re-engagement use and complies with Google's EU user consent policy. [M]
- The "Re-engage unnotified users" objective targets people who have not received push notifications in the past 7 days; Google recommends the Firebase SDK and Firebase Cloud Messaging (FCM, the push notification service) set-up. [M]
- Partner-side settings for re-engagement (AppsFlyer, Singular, Branch) are in the table in 2.6. For Video campaigns, enable audience expansion for remarketing or Customer Match campaigns and include similar audiences on all ad groups. [M]
- The Ad event type segment lets you view conversions from Clicks, Engaged views and Engagements. [M]

Sources: F680, F768, F857, F872, F873, F874, F875, F886, F887, F888, F889, F895, F896, F902, F903, F904, F908, F770, F587

#### Audience segments: what ACe accepts
An ACe needs a new audience segment from one of four supported types: all users, users who used the app recently, users who have not used it recently, or users who took specific in-app actions. [M] Custom segments can be made by combining supported types, and every audience added to a combination must be a supported type; adding an unsupported type can stop the ads from serving. [M] Audiences that include web users cannot be used. [M] Firebase audiences of app users exported to a linked Google Ads account can be used. [M]

Rules for building them: [M]
- The default activity window for an all-app-users segment is 30 days and the maximum is 540 days.
- Google Ads can pre-fill a new app audience with people who interacted with the business in the past 30 days. If you choose "Start with an empty list" and do not check "Include people from the past 30 days", the audience will not auto-populate.
- To exclude users who have not used the app recently, the exclude window must be shorter than the include window. Worked example [I]: include users active in the last 90 days and exclude users active in the last 14 days, which leaves users last active between 15 and 90 days ago, the "lapsed" group.
- Choose the correct operating system for each segment; the segment must hold device IDs matching the app's OS, ADID (Android advertising ID) for Android and IDFA for iPhone and iPad.
- With a manager account, the audience must be owned and created at the sub-account level used for the campaign.
- Lists usually take 24 to 72 hours to populate. A segment needs a minimum size, typically 100 active members for Display and 1,000 for Search or YouTube, and only active users with ad personalization enabled count. Worked example [I]: a segment of 800 users could serve on Display but not on Search or YouTube.
- Parameter and value names in Google Analytics must match those sent to Google Ads, or app analytics is not configured as an audience source.
- Most audience sources need a link between your Google Ads account and the source's own account; a GA4 property or Firebase project must be linked before use as a source. Consent signals for personalized advertising must be passed back with remarketing audiences, and personalized-ads consent matters for the counts. Where the Enable Personalized Advertising option is off, lists cannot be used (see 2.5).

Sources: F878, F879, F880, F881, F882, F884, F897, F899, F911, F912, F913, F914, F915, F916, F917, F918, F919, F920, F921, F922, F923

#### Firebase audiences and default segments
Linking a Firebase project to Google Ads creates an all-users audience for the app automatically. [M] Default Firebase segments: Purchasers (people who bought the app or made an in-app purchase) and All users (people who installed the app); they appear in Google Ads only when the account is linked to a Firebase project. [M] Firebase-based segments cannot be used in Google Ads without the link. [M] Segments created in Firebase are managed in Firebase, not by the Google Ads account holder. [M]

Sharing and breakage: manager accounts with Firebase data access can share it with managed accounts, and the Firebase admin can share segments with managed or manager accounts. [M] If the Google Ads account is unlinked from Firebase, ad groups targeting Firebase-based segments stop running; if the link breaks, every account sharing that data loses access. [M] If user counts are lower than in Google Analytics, check that the SDK sends identifiers such as AAID or gclid. [M]

Sources: F521, F558, F559, F560, F561, F562, F563, F564, F565, F566, F596, F597

#### Audiences from uploaded customer data
Customer data files can feed a segment. Plain-text files are hashed with SHA256 on your computer before sending; pre-hashed files must use SHA-256 and phone numbers must follow E.164 format. [M] Files must use Google's column header names (Email, First Name, Last Name, Country, Zip, Phone, Mobile Device ID); each row needs as many values as headers; entries are separated by line break or comma, not by space or semicolon. [M] Mailing-address matching needs First Name, Last Name, Country, Zip and Phone columns; email matching needs only emails. [M] Some records may not match an active Google account, and files in the wrong format can have entries invalidated or blocked. [M] Upload processing may take up to 48 hours. [M]

To target Customer Match (uploaded mobile device IDs) users, the account must have at least 90 days of history and at least 50,000 USD lifetime spend. [M]

Sources: F522, F523, F524, F525, F526, F527, F574, F575, F745, F774, F901

#### Audience exclusions
Exclusions stop ads from showing to a group, for example already-installed users in an install campaign. They apply only to first-party data, cannot be set during campaign creation (add them to an existing campaign), and may not apply to users who opted out of ads personalization. [M] Bidding on Firebase is no longer required to use audience exclusions. [M]

For App campaigns for installs, supported exclusion list types include App Attribution Partner (AAP) and Firebase rule-based segments, and Device ID and Contact Info Customer Match lists. [M] A list created in a different Google Ads account than the campaign's serving account must be shared correctly first. [M]

To edit exclusions: set the level for editing exclusions to Campaign; use the Exclusions drop-down in the Audiences section; eligible campaigns are listed at the top; the Eligibility field can be set back to All to show all campaigns again. [M] To remove an audience, check the box to its left in Audience manager. [M] Audience reporting is under the "Audiences, keywords, and content" drop-down. [M]

Sources: F625, F698, F699, F779, F780, F781, F782, F890, F891, F892, F905, F906, F907, F933, F934, F935

#### Quick diagnosis for engagement campaigns
| Symptom | Check |
|---|---|
| Ads stopped serving | an unsupported audience type in a combination segment, a web-user audience, or the Firebase link being removed [M] |
| Audience empty or not growing | "Start with an empty list" without the 30-day box, 24 to 72 hour wait, minimum size, personalization-enabled users only [M] |
| Segment matches nobody | wrong OS or wrong device ID type (ADID or IDFA) [M] |
| Segment missing under a manager account | audience must be created at the sub-account used by the campaign [M] |
| Audience source not recognized | parameter and value names differ between Google Analytics and Google Ads [M] |
| No Search measurement | no GCLID, so only Display and YouTube are measured [M] |

Sources: F881, F882, F908, F913, F914, F915, F917, F918, F919, F921, F922, F563

### 2.10 App creative

An App campaign does not take finished ads from you. You upload separate building blocks, called **assets** (text lines, images, videos and, for games, HTML5 files), and the system assembles ads from them. [M] Ad assets must be uploaded before App campaign ads can exist. [M] This section covers what you can upload, how the system rates what you uploaded, how to test videos, and what commonly goes wrong.

#### What the system accepts

An App campaign ad group accepts up to 10 text assets, 20 image assets and 20 video assets. Mobile game marketers can also add up to 20 HTML5 or playable assets. [M] The help pages' own recommendation is to fill the limits: 20 images and 20 videos with varied aspect ratios and sizes, plus four separate lines of text. [M]

| Asset type | Limit per ad group | What the help pages say |
|---|---|---|
| Text | 10 | Use no more than one exclamation mark per text asset, or it can violate editorial policies. [M] |
| Image | 20 | Keep text overlaid on an image under 20% of the image, or it can be flagged as Misleading Ad Design. [M] |
| Video | 20 | Google recommends 10 to 30 seconds. [M] |
| HTML5 / playable (games only) | 20 | Run the file through the Google Ads HTML5 Validator before upload. [M] |

Aspect ratio is the width-to-height shape of a video (16:9 is wide, 1:1 is square, 2:3 is tall). Google names 16:9, 1:1 and 2:3 as the ideal video ratios and says portrait videos convert 60% better than landscape ones. [M] Because the system picks the asset mix per placement, supplying every shape lets it fill every placement; leaving a shape out means that shape of placement cannot use your video. [I]

#### Why the system builds ads this way

After you supply inputs, the campaign serves the best-performing ads across several formats and networks. [M] Depending on the placement, the original ad content may be added to, removed or modified while the ad is served. [M] So you do not control which exact combination a user sees; you control the pool.

#### Asset ratings

The **asset report** tells you how each asset performs relative to the others of its type in the campaign. [M] The rating states named on the help pages are:

| Rating | Meaning |
|---|---|
| Waiting / Learning | The campaign needs more data before it can rank the asset. [M] The pages use both words; no page found says whether they differ. |
| Pending | A label for the performance-rating state only. It does not change whether the asset is served. [M] |
| Unrated | The system cannot rank the asset because there are too few assets to compare. [M] |
| Low | One of the lowest performers relative to assets of its type; replacing it could help. [M] |
| Good | Between Low and Best. [M] |
| Best | One of the best performers relative to assets of its type. [M] |

How to read the report:

- The rating percentages show the share of impressions an asset received in each ad group while it held that rating. [M]
- Changing the date range does not change the Performance rating column. The rating shown is always the current one, and ratings can drift over time because of user behaviour and network mix. [M]
- Asset data updates once a day, not in real time. [M] The cross-campaign asset report lists only active assets, meaning assets with impressions in the last 30 days. [M]
- Asset reporting leaves out auto-generated assets, so the asset spend you add up will not equal total campaign spend. [M]
- Only text assets can currently be edited from the asset report itself. [M]
- The performance grouping column in the Creative Asset Report shows which assets the system picks more often. [M]
- The enhanced asset report is reached through Report editor, under Insights and reports in the Campaigns menu, then the Ads and assets drop-down. Detail loads daily. [M]

**Top combinations report.** This report shows the best-performing asset combinations once there is enough data. It shows only the top 6 combinations in each category (image, video and text-only), not every combination served. [M] A text-only combination is an ad with no image or video. [M] Assets must be approved and must have served for a while before the report fills in. [M] The Preview Ad feature shows how combinations look to customers. [M]

**Ad Strength.** The help pages say Ad Strength for App campaigns rates the number and types of assets you included. [M]

#### What to do with ratings

1. During the learning period, before the campaign reaches 100 conversions, keep top-performing assets active and do not edit them. [M]
2. Add more assets rather than removing assets rated Good or Low. [M]
3. Replace Low-rated assets only after you have uploaded the maximum number of assets allowed. [M]
4. To remove assets in bulk, select them in the Associations view, click Remove in the blue bar and confirm. Bulk editing offers Edit, Find and replace, Add text and Change case. [M]

Worked example [I]: an ad group has 20 images, 8 rated Good, 3 Low, 2 Best, 7 Learning. The ad group is at the image limit, so you may swap the 3 Low images for new ones. Had it held only 12 images, the rule says to add 8 more new ones first and leave the Low ones in place.

#### Video and conversion counting

Two video conversion types matter for App campaigns:

- An **engaged-view conversion** counts when someone watches at least 10 seconds of a video ad on YouTube or the Display Network and then converts within the window. With a 2-day window, a conversion within 2 days of a 10-second view counts. [M] The window can be a custom number of days, or any value from 1 to 30 days. [M]
- A **click-through video conversion** counts if people who click the ad install the app within 30 days. [M]
- The view-through window can be 1 to 30 days or 1 to 4 weeks. [M]
- A video ad is viewable when at least 50% of it is visible while playing for at least 2 seconds; an image ad needs 50% visible for 1 second. [M]

Complete reporting for app ads served to iOS and Android users is only available inside Google Ads. [M] Newly imported app conversion actions only report conversions from the moment the event is imported. [M]

#### Video Testing

**Video Testing** is an experiment tool that compares groups of videos ("test arms") in one App campaign. Rules from the help pages: [M]

1. It requires an App Installs campaign. Without an eligible campaign you cannot continue. [M]
2. The campaign cannot already be part of another experiment. [M]
3. Creating the experiment switches a campaign that is not video-only to video-only, and it stays video-only after the experiment ends unless you change it in campaign settings. [M]
4. New experiments default to Maximize conversions, which may cost more. [M]
5. Test one attribute at a time (for example colour or orientation) so the result is clear. [M]
6. Videos not assigned to a specific arm run across all arms. [M]
7. Results appear within 2 to 3 days. The default end date is 14 days after the start. No strict duration or budget is recommended. [M]
8. Each arm is compared with a comparison arm, which by default is the lowest-performing arm. The top arm can change while the test runs. Differences show green or red when statistically significant and grey when not. [M]
9. Adding arms is disabled when all eligible videos are assigned or the maximum arm count is reached. [M]

Budget note: with more than about 50 existing video assets in the base campaign, the daily budget needed to assess each asset is much higher. [M] Any asset change you make in the base campaign must be made in the treatment campaign at the same time. [M]

#### Common creative problems

- HTML5 files must be uploaded as a .zip. If an HTML5 ad looks cut off in Preview, the cause is often padding or margins; remove them in the .html file, save, re-zip and re-upload. [M]
- If an image is disapproved as unavailable, re-upload it. [M]
- Ads using certain AI-generated or AI-edited assets need disclosures or labels under AI rules in the EU, India, New York, California, South Korea and Vietnam. Using Google's AI label setting does not guarantee compliance; seek legal advice. [M]
- With skippable in-stream or in-feed ads running beside Shorts ads in Video reach campaigns, segment by ad format to get correct Shorts data; otherwise metrics are a sum or average of all formats. Shorts has no separate reporting and sits in the YouTube network segment. Performance Max does not report Shorts separately either. [M]
- A reporting help page says ICM data is not yet in Google Ads reporting. One option uses a fixed definition of redownload, and ICM users are told to use it in AAP Probabilistic Reporting. [M] No page found expands "ICM" or "AAP" in the text available.

Sources: F942–F949, F951–F964, F966–F972, F973–F983, F985, F986–F996, F998–F1000, F1003–F1005, F1031, F1042, F1043, F1075, F1089–F1091, F1101, F1122, F1124

### 2.11 App experiments

An **experiment** splits a campaign into two copies and compares them, so a change is judged against a control rather than against last week. **Uplift** is the extra result (for example installs or in-app conversions) caused by the change, measured as the difference between the treatment copy and the base copy. [I]

#### App Uplift Experiments

Setup guidance from the help pages: [M]

| Setting | Recommendation |
|---|---|
| Conversion volume | At least 100 conversions per day, ideally 150 or more. [M] |
| Split | 50/50 traffic and budget in most situations. [M] |
| Confidence level | 80% recommended. Results can be monitored at 80%, 85% or 95%. [M] |
| Duration | 30 days if possible. [M] |
| Platform | iOS apps are currently not supported; the Health Check shows this as a severe issue. [M] |

Confidence level is how sure you want to be that a difference is not noise. A higher level (95%) needs a bigger gap or more data to call a winner; 80% accepts more risk of a false win. [I]

Running it:

1. Do not change budget or performance targets in the first 7 days. [M]
2. Exclude the first 5 to 10 days from the results so the campaign learning period does not distort the numbers. [M]
3. Fix policy violations, since they can stop the experiment campaign or delay results. [M]
4. If a statistically significant result appears early, you can end the experiment early. [M]
5. If results are not significant, you may change the asset and run another experiment. [M]
6. After an app asset experiment you either apply it or end it. [M]

Worked example [I]: a 30-day test with the first 7 days excluded leaves 23 days of usable data. At 120 conversions per day split 50/50, each arm collects about 60 per day, about 1,380 over those 23 days.

The default scorecard for an app asset experiment shows Clicks, CTR, Impressions, Cost and All conversions. [M]

#### Video Testing as an experiment
Video Testing is a second experiment type with its own rules (App Installs only, one attribute per test, default 14 days). They are listed under 2.10 because they concern the videos themselves.

#### Measurement caveats
- To check the web-to-app parameter, click an ad inside a Google app that opens a website and see whether the website URL carries ?wbraid=. [M]
- Web to App Acquisition Measurement is available for Search, Performance Max, Shopping, Hotel, Video and Demand Gen campaigns. [M]

Sources: F950, F1011–F1025

### 2.12 Store listings

A **custom store listing** is a variant of an app's store page, with its own text and images, shown to a chosen audience. [I] The aim in this section is to link ads to the right listing. The platform pages in the evidence say very little about this directly, so this section covers what they do say about destinations, listing-dependent delivery and store testing.

#### What links an ad to the app

- App campaigns must have a Universal Link (iOS), an App Link (Android) or a custom scheme (both platforms). [M]
- For iOS Universal Links the app needs an Associated Domains Entitlement that claims the website domains. [M]
- During the learning period before 100 conversions, do not change the campaign focus, targeted events, or targeted install or in-app event settings. [M]

#### The listing as an input to delivery
- App campaigns for engagement (ACe) delivery relies on audience targeting and the Play Store listing information. [M]
- Text-only campaigns still deliver on AdMob, because automatic ads are built from the text and the store listing. [P]
- A 2023 vendor guide said App campaigns did not support Apple Custom Product Pages or Google custom store listings "for now". [P] A platform page states that ads-targeted Custom Store Listings are currently available only for App campaign for installs (ACi) promoting Android apps [M] ([source](https://support.google.com/google-ads/answer/16742242?hl=en)); no current platform page found says whether Apple Custom Product Pages are supported.

#### Open testing
- To set up open testing ads, do not set a maximum number of users. [M]
- Choose the countries that match the markets where you plan to launch. [M]

#### Location setting
Switch the detailed location setting from the default ("people who've shown interest in your targeted location") to "people in your targeted locations" to limit ads showing outside chosen places. [P]

#### Do not confuse with store visits
"Store visits" means visits to physical shops, not app store pages. They are modelled from aggregated, anonymised data of users with Location history on. Store visit columns are added via Modify columns under Conversions. They are included in All conversions automatically but enter the standard Conversions column (used for bidding) only after you enable and configure bidding for store visits. [M] In-store purchases can be measured with conversion import, store sales conversions or Search Ads 360. [M]

Sources: F1002, F1034, F1037–F1041, F1044, F1047–F1050, F938, F1055–F1057

## 3. Practitioner evidence

#### Overview and market context
The practitioner material in this module part comes from one 2023 guide by a vendor selling subscription-app tooling (RevenueCat), plus a few second-hand accounts. It mixes platform statements, opinion and unsampled experience.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor guide, June 2023 [P] | Do not start a Google app campaign unless you can wait a couple of weeks and gather 100+ events | Opinion, no test sample | In spirit with the official advice to wait 14 days and 100 conversions |
| Vendor guide, June 2023 [P] | For subscription apps with a free trial, optimising to trial starts is most common | Opinion | No official page says this |
| Vendor guide, June 2023 [P] | Since 2017 Play Console shows which search terms generate installs and their conversion rate, not the organic versus paid split | Author's statement | No official page found says this |
| Vendor guide, June 2023 [P] | Google said account-level negative keywords would come to app campaigns for everyone soon | Future feature, no date | Not confirmed by any official page found |
| Vendor guide, June 2023 [P] | Pre-registration campaigns run for a maximum of 90 days; longer runs are less likely to become installs. They stop when the app is released, so switch to standard campaigns | Platform statement plus author's view and tip | The official 90 days is the launch deadline after pre-registration opens |
| One developer, relayed second-hand, 2023 [P] | A pre-registration campaign with a 5-digit spend had under 1 install per 10 pre-registrations | One account, no detail | No official benchmark |
| Vendor guide, June 2023 [P] | App campaigns have no bid modifiers, unlike regular campaigns | Platform statement | Consistent with the official rule that ad scheduling, which carries bid adjustments, cannot be used |
| Vendor guide, June 2023 [P] | Ads generated 17 billion installs by 2019 (figure no longer published); the author estimates app campaigns serve over half of all paid Android installs | Platform figure and estimate | No current official figure found |
| Vendor guide citing the InMobi Appsumer benchmark (2020 report) [P] | Google app campaigns take 34-37% of advertiser share of wallet, and 56% among advertisers under $250k a month | Survey cited second-hand | Not an official figure |
| Vendor guide, June 2023 [P] | The placement report is under Reports, Predefined reports (dimensions), Other, and shows which apps displayed your ads; it now shows only total impressions, no performance metrics | UI path as the author describes it, no date | Official pages now put predefined reports under Insights and reports, Report editor; no official page found confirms the placement report's contents |

Sources: F146, F147, F148, F149, F150, F151, F152, F153, F154, F155, F156, F157, F158, F57, F340

#### Setup
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor guide, June 2023 [P] | Asset ratings (Best, Good or Low) are shown on the asset tab within a campaign or ad group | UI location as the author describes it | Consistent with the existence of an asset report; the report path is in section 2.1 |
| Vendor guide, 2023 [P] | Settings such as language cannot be edited at ad group level in App campaigns | Author's note | Official pages say Demand Gen can set location and language at ad group or campaign level, a different campaign type; both can be true |

Sources: F175, F176, F81

#### Bidding
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor guide, June 2023, relaying account managers [P] | Google advises bidding above your target, sometimes by 20% | Second-hand | No official page found says this; official pages say the bid is an average target |
| Vendor guide, June 2023 [P] | Example: $10 average revenue per trial and a 2x return goal means a $5 bid | Illustrative example; arithmetic: $10 / 2 = $5 | Matches the official idea of bidding up to, not above, the action's value |
| Vendor guide, June 2023 [P] | If tCPA is set too low, actual CPA ends up above tCPA while budget keeps being spent | Author's experience, no sample | Consistent with the official statement that Target CPA is an average |
| Vendor guide, June 2023 [P] | Avoid two campaigns in the same country with the same optimisation goal | Author also cites experts | Consistent with the official advice on concurrent campaigns |
| Vendor guide, June 2023 [P] | tROAS shows no significant advantage for subscription apps; it is mainly designed for gaming | Opinion, no sample | Google recommends tROAS when you want a specific return; no official page found limits it to games |
| Vendor guide, June 2023 [P] | Costs and conversions cannot be exported together, so they were joined manually | Author's experience | No official page found |
| Vendor guide, June 2023 [P] | Conversions from branded keyword searches typically inflate performance and may not be incremental | Opinion | No official page found |

Sources: F276, F277, F278, F279, F280, F281, F282, F426, F255, F98

#### Tracking
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor guide, June 2023 [P] | Set bid and budget so the campaign generates at least 10 events per day; better performance expected at 50 or more | Rules of thumb | Official: at least 10 different users per day complete the action [M] |
| Vendor guide, June 2023 [P] | Generally avoids install-only campaigns that do not optimise to in-app events | Opinion | Official pages say to track installs and at least one in-app event |
| Vendor guide, June 2023 [P] | In a few cases GAC (Google app campaigns) reported more conversions for one day than all traffic sources produced | A few cases, no sample | Possible with modeled conversions and delayed reporting; not an official statement [I] |

Sources: F457, F458, F459, F460, F397, F101, F177

#### 2.7 iOS measurement
One practitioner guide to Google App campaigns, written in 2023, adds report-handling tips and context for iOS that the help pages do not cover. It is a single source from a vendor, so treat it as a lead.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| RevenueCat blog (vendor of subscription-app software), June 2023 [P] | Going beyond 14 days of day-segmented data needs manual report exports | author's experience with the interface; opinion | no page found states this limit; the help pages say performance ratings use the last 14 days, a different feature |
| Same, June 2023 [P] | At the time of writing Google did not use SKAdNetwork data to optimize app campaigns; a rollout was expected | opinion; as of 2023 | no page found says whether SKAdNetwork data feeds optimization; the help pages say some gap between modeling and SKAdNetwork reporting is normal |
| Same, undated within the article [P] | The SKAdNetwork conversions report by default counts as conversions those that Google only assisted but credited mainly to another source | iOS App campaigns; SKAdNetwork conversions report | no help page found describes this default; the pages only say redownload and new-install counts depend on configured options |
| Same [P] | Add the "SKAdNetwork attribution credit" column to separate assisted conversions from those credited to Google | same | partly consistent with the help pages' note that SKAdNetwork reports can differ, but no page found names this column |
| Same, citing the InMobi Appsumer benchmark, June 2023 [P] | More than half of advertising budgets went to Android and under 10% to iOS | survey cited by the author | not an official topic; it only gives context for how much spend iOS limits affect |

Sources: F783, F784, F785, F786, F787

#### App creative
The one practitioner source in this part is a 2023 guide from a subscription-tools vendor (RevenueCat). It mostly paraphrases the platform and adds a few opinions.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor guide, June 2023 | Creative assets are limited to 20 per category. | Author's restatement of the platform's limit | Matches the official 20-image and 20-video limits. |
| Vendor guide, June 2023 | Recommends two portrait, two square and two landscape videos. | Opinion | The official pages ask for landscape, portrait and square videos without fixed counts. Responsive display ads (a different product) advise 2 landscape, 2 portrait and 1 square. Both are true in their own scope. |
| Vendor guide, June 2023 | Test video lengths of 6, 10, 15 and 30 seconds. | Strong recommendation | Official advice is 10 to 30 seconds; the 6-second length goes beyond it. |
| Vendor guide, June 2023 | Videos must be hosted on YouTube; no direct upload. | Author's description | The official pages found do not state this. |
| Vendor guide, June 2023 | The ad strength index only checks which formats are supplied, not asset quality. | Observation | Consistent with the official statement that Ad Strength rates the number and types of assets. Another official page describes Performance Max asset ratings as quality measures; that is a different product. |
| Vendor guide, June 2023 | Three image ratios (1.91:1, 6.4:1, 1:1) cover most of the 32 image sizes. | Opinion | No official page found gives the 32 sizes. |

Sources: F1006–F1010, F1129

#### Budget and change habits
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor guide, June 2023 | Raise a performing campaign's budget by 20% once or twice a week. | No test sample | Official pages give no percentage. They say budget and bid changes take effect immediately and do not trigger Learning; judge results after 1 to 2 conversion cycles or 14 days. |
| Vendor guide, June 2023 | Google often spends twice the daily budget at the start, when performance is worst. | Author's experience | Not covered officially in the text found. |
| Vendor guide, no date | Frequent changes to a running campaign can reset learning; change rarely. | Advice | Official pages restrict changes to focus and targeted events during the first 100 conversions, and say avoid cycling bids up and down. Bid and budget changes alone do not trigger Learning. |

Sources: F1087, F1088, F1127, F1128, F1130, F1048, F1049

#### Incrementality
Incrementality means asking how many conversions would not have happened without the ads.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor guide, June 2023 | If Google App campaigns drive about 1% of all subscriptions, the effect is unlikely to be measurable with incrementality tests. | Illustrative example | Consistent with the official need for 100+ daily conversions: a tiny share gives too little signal. [I] |

Sources: F1035, F1017

#### Listings and delivery
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor guide, June 2023 | App campaigns did not support Apple Custom Product Pages or Google custom store listings. | Stated as "for now" | No current official page found; treat as possibly out of date. |
| Vendor guide, June 2023 | Text-only asset campaigns still deliver on AdMob. | Author's observation | Consistent with the official statement that delivery uses the store listing. |
| Vendor guide, undated | Use "people in your targeted locations". | Practitioner | Matches the platform's location options. |

Sources: F1055–F1057, F1050

## 4. Field hypotheses (untested)

#### Bidding answers from Google's assistant [A]
These come from an AI assistant answer on a Google page (Google Advisor), not a help page.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google Advisor answer, date not given [A] | Target CPI aims for as many installs as possible at or below your target cost | Set a target CPI and compare actual CPI to the target after 14 days | Matches help pages |
| Google Advisor answer [A] | Maximize conversions for installs bids for the highest install volume within the daily budget, with no strict cost cap | Run it with a given budget and check CPI drift | Matches |
| Google Advisor answer [A] | Target CPA optimizes bids for users likely to take a post-install action at your target cost | Compare in-app actions per day to budget / target CPA | Supports the main point |
| Google Advisor answer [A] | Bidding and budgets are configured under campaign settings | Check the campaign settings page | A platform page refers to bidding, targeting and conversions as configurations specified in your campaign settings [M] ([source](https://support.google.com/google-ads/answer/9493641?hl=en)); no page found names budgets |
| Google Advisor answer [A] | Maximize conversions for actions maximises total in-app events within the daily budget | Run in a test campaign | Supports the main point |
| Google Advisor answer [A] | Target ROAS bids from predicted revenue or lifetime value relative to spend over a set window | Compare reported ROAS to target over the window | Supports the main point |
| Google Advisor answer [A] | Maximize conversion value targets users who produce the highest overall value | Compare value per spend to a tCPA campaign | Matches |
| Google Advisor answer [A] | Run Target CPA for three to four weeks before switching to Target ROAS | Compare the conversion count and event volume before switching | Supports the main point only; official pages say to wait for 100 conversions and do not give 3-4 weeks |
| Google Advisor answer [A] | Budget for Target CPI at least 50 times target CPI; for Target CPA at least 10 to 15 times | Compute from your targets | Matches |
| Google Advisor answer [A] | Wait one to two conversion cycles (about 14 days) and at least 100 conversions before judging | Hold changes until both are met | Official wording: 1-2 cycles or 14 days, and 100 conversions before judging cost per conversion; for Smart Bidding Exploration, 50 conversions for ROAS |
| Google Advisor answer [A] | For Target CPA an in-app action should be completed by at least 10 unique users per day, roughly 30 or more conversions over 30 days | Check the event's daily counts | Supports the main point; the official page gives 10 users per day |

Sources: F142, F143, F144, F145, F269, F270, F271, F272, F273, F274, F275, F456, F397, F394

#### 2.5 Firebase and Analytics (AI-assistant answer)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google's AI Advisor answer, undated [A] | Target ROAS needs dynamic conversion value measurement through the GA4F SDK or an integrated measurement partner | In a test campaign, pass a purchase event with a changing value parameter via Firebase and then via your partner; check that the conversion value column shows varying amounts and that tROAS can be selected | The help pages say tROAS requires the GA4F SDK and that Firebase and Google Play codeless events must pass a dynamic value; they do not state the partner route in the facts reviewed, so "or a partner" is unverified |

Sources: F702

#### Creative and optimisation
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| AI assistant answer (Google advisor), date not recorded | If the final transaction event is rare, optimise for an earlier step such as adding payment info or creating an account. | Run two campaigns, one on the rare event and one on the earlier step, and compare how often each reaches 100 conversions and the downstream purchase rate. | Not found stated on a platform page in the facts available. |

Sources: F1126

## 5. What is not known

- No platform page found describes ad-revenue ROAS (value from ads shown inside the app) for App campaigns.
- The help pages disagree on the budget multiple for in-app-action campaigns (10 times on two pages, 10-15 times on another); the engagement figure (15 times) is scoped to engagement campaigns.
- One page both says transaction_id must be passed dynamically and calls it optional but recommended.
- Google's pages give 2 times and 2.8 times for app versus mobile-web conversion rates, with no sample size shown.
- No page found says how long the Learning status lasts, or which conversion actions cannot be set as primary or secondary.
- No page found explains how Google models iOS conversions beyond the fine conversion value; the schema is in limited beta for tCPA and tROAS campaigns.
- A platform page states that this applies if the campaign is budget constrained, and that actual CPI or CPE should be no more than 2 times lower than the target (and similarly for tROAS) [M] ([source](https://support.google.com/google-ads/answer/14074599?hl=en)); the wording for experiments is not explained further.
- Practitioner claims about bidding above target, tROAS for subscription apps and account-level negative keywords are not confirmed by any platform page found.
- A platform page states that when migrating from Target CPA to Target ROAS, a campaign needs at least 3 to 4 weeks of historical conversion value data [M] ([source](https://support.google.com/google-ads/answer/15995101?hl=en)), which matches the Advisor answer on three to four weeks of Target CPA before Target ROAS.
- No page found says when the 8-campaign limit for iOS install campaigns will be lifted, or why 8 is the number.
- The help pages give several Firebase SDK minimums (6.32.2, 11.14.0, 12.12.1 for iOS; 17.2.0 for Android deferred deep links) without saying which supersedes which; they apply to different features.
- The Adjust row states both "all iOS versions compatible" and "iOS v5.4.1+ with the ODM plugin"; the page does not explain how these relate.
- No page found says how to choose between Firebase and an attribution partner; the pages only state that one is required.
- A platform page states that unchecking the App attribution sharing box turns off sharing of Participated in-app actions, and that the box is for sharing in-app conversion attribution across app install, re-engagement and deep linked campaigns [M] ([source](https://support.google.com/google-ads/answer/9996103?hl=en)); the pages do not spell out what "ACAPI" stands for.
- A page tells advertisers using a Doing Business As name to provide a business license linking it to the entity; the context of the requirement (which link or account) is not stated.
- Google's figures of 23% more conversions and 10% lower cost per conversion after linking, a 19% median CPA reduction with first-party on-device measurement, and 2X conversion-rate uplift for deep links are Google's own correlations; sample, period and conditions are not published.
- The pages list different minimum Google Analytics permissions for marking key events (Viewer or above), importing conversions (Marketer, or Edit access in the property) and linking (administrator or editor); no page reconciles them.
- The deep link impact calculator example says coverage rises by 12.5%; the pages do not say whether this is percent or percentage points.
- No page found says whether ad group deferred deep links exist for iOS App campaigns for installs; the pages state Android AdMob and YouTube only. The Flutter validator's iOS checks are "in development" with no date.
- Whether and when SKAdNetwork data feeds Google's optimization is not stated in any page found (only a 2023 practitioner remark).
- Google does not support Apple's AdAttributionKit; no page found gives a plan.
- No platform page found gives the maximum number of test arms in Video Testing.
- Rating names differ between help pages (Waiting, Learning, Pending, Unrated); no page says whether Waiting and Learning are the same state.
- The help pages found do not explain "ICM" or "AAP Probabilistic Reporting", or which reporting option has the fixed redownload definition.
- No official page found states whether videos must be hosted on YouTube.

**App experiments (2.11):**

- No platform page found explains how uplift is calculated or what statistical test is used.
- No page found states whether the 80% recommendation and the 95% option are chosen before or after the test starts.
- Help pages also mention a "phone call conversion action" status (Unverified or Inactive until a first conversion or test event); this does not relate clearly to app experiments and is left out.

**Store listings (2.12):**

- No platform page found describes how to point an App campaign at a specific custom store listing.
- No platform page found says whether App campaigns support Apple Custom Product Pages as of December 2026.
- The facts found give no figure for how much a custom listing changes conversion.

## 6. Check yourself

1. Why must measurement be connected before an App campaign launches?
   **Answer:** The installs and in-app actions happen on the phone or in the store, outside Google Ads. An SDK in the app (through Firebase or an attribution partner) must report them back, and every bid strategy depends on that data. Google also says to track installs and at least one in-app event.
2. You choose a $2 target CPI for install volume and a $10 target CPA for in-app actions. What minimum daily budgets does Google's guidance imply?
   **Answer:** At least 50 times the target CPI, so $100 a day for the install campaign, and at least 10 times the target CPA, so $100 a day for the in-app action campaign. An engagement campaign needs 15 times the target CPA, so $150. The pages disagree slightly on the in-app multiple (10 versus 10 to 15), so treat 10 as the floor.
3. A campaign has run for four days with 30 conversions and cost per install looks high. Should you change the bid?
   **Answer:** No. Wait 1 to 2 conversion cycles or 14 days and at least 100 conversions before judging cost per conversion or changing bids. Cost per install can be inflated early because of conversion delay, and changes should stay within about 20%.
4. You import a conversion from Google Analytics, but bidding ignores it. What is the likely cause?
   **Answer:** Conversions created from Google Analytics arrive as secondary, which are reported but not used for bidding. Change it to primary inside Google Ads. Also check that it was marked as a key event and that auto-tagging is on, and allow 24 to 48 hours for changes to propagate.
5. Why does a target ROAS campaign need real purchase values, not a fixed number?
   **Answer:** ROAS is conversion value divided by spend. With the same fixed value on every purchase, the system cannot tell large buyers from small ones. Firebase and Google Play codeless events must pass a dynamic value for tROAS.
6. Why do iOS numbers differ between Google Ads, the SKAdNetwork report and your attribution partner, and is that a problem?
   **Answer:** Apple's SKAdNetwork data is aggregated, delayed and limited to 64 conversion values, while Google also uses on-device measurement and modeled conversions. Partners do not receive attribution claims on modeled conversions. Google says some discrepancy between modeling and SKAdNetwork reporting is normal.
7. What is the difference between a deep link and a deferred deep link, and what must be true for the deferred one to work?
   **Answer:** A deep link opens a specific in-app page for someone who already has the app. A deferred deep link also covers a person who must install first: they land on the page at first open. They must install and open within 24 hours, and deferred deep linking must be enabled in the measurement SDK (Firebase or a supported partner).
8. An engagement campaign stops serving. Name three things to check.
   **Answer:** An unsupported audience type inside a combined segment, an audience that includes web users, or a removed Firebase link. Wrong operating system or device ID type, an audience below the minimum size, and a missing deep link are also on the list.
9. Your asset report shows 3 Low-rated images in an ad group that already holds 20 images. What may you do, and what if it held only 12?
    **Answer:** At the 20-image limit you may replace the Low images. With only 12, add more new assets first and leave the Low ones in place.
10. You want to test whether new videos improve results. What do Video Testing and an App Uplift Experiment each require?
    **Answer:** Video Testing needs an App Installs campaign, tests one attribute at a time, shows results in 2 to 3 days and ends after 14 days by default. An uplift experiment suggests at least 100 conversions per day, a 50/50 split, about 30 days, no budget or target changes in the first 7 days, and excluding the first 5 to 10 days from results. iOS apps are not supported for uplift experiments.

## 7. Connects to

- [02 — Signals](02-signals.md): the Google tag, conversion actions, consent mode and auto-tagging carry over; apps add SDKs, key events and consent signals in the app code.
- [03 — Campaign types and structure](03-campaign-structure.md): App is one campaign type among several, with its own rules on scheduling, exclusions and conversion goals set at campaign level.
- [04 — Bidding and budget](04-bidding-budget.md): Smart Bidding, targets, budget multiples, the learning period and primary versus secondary conversions all apply, with App-specific thresholds.
- [06 — Creative and assets](06-creative.md): the asset-based approach and asset ratings carry over; App campaigns have their own limits, Video Testing and top combinations report.
- [10 — Measurement](10-measurement.md): conversion windows, modeled conversions, attribution reports and experiments are the same ideas applied to app installs and in-app actions.
- [13 — Policy and privacy](13-policy-privacy.md): EU user consent, consent mode and restricted data processing decide what app measurement and engagement audiences can use.

## 8. Changelog

What changed in this module after its first check, newest first.

| Date | What changed | Where |
|---|---|---|
| 2026-12-16 | A line on conversion windows named Enhanced CPC as if current. It has ended for Search and Display campaigns | 2.4 |
| 2026-12-16 | Sub-sections 2.11 and 2.12 sat after section 5; moved back into section 2. Their "not known" bullets stay in section 5 under the sub-section name. The move reworded nothing | 2.11, 2.12, 5 |
