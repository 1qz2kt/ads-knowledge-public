# 09 — App promotion

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-18 (module consistency sweep, see the 15 changelog); earlier: 2026-12-05 (4 statements that said something was not known corrected from platform pages)

**Where this sits:** This module applies the signal, structure and bidding ideas from the earlier modules to one special goal, getting people to install and use a mobile app. It also leads into how reports are compared and what privacy rules allow.
**Read first:** [01 — How delivery works](01-system-model.md), [02 — Signals and events](02-signals.md), [03 — Campaign structure](03-campaign-structure.md), [04 — Bidding and budget](04-bidding-budget.md)
**After this you can:**
- Register an app, generate its TikTok App ID and connect a measurement partner.
- Choose between install, in-app event and value goals, and set a sensible bid.
- Explain why iPhone results arrive late or incomplete, and plan iOS campaigns around that.
- Set up retargeting for people who already have the app.
- Compare TikTok's app numbers with your partner's and spot why they differ.

## 1. The idea in plain words

Imagine you have built a shopping app and you want TikTok users to use it. A person scrolls past your ad, taps it, lands in the App Store, installs the app, opens it and, a few days later, buys something. That story passes through three different places: TikTok, the app store and your own app. None of them sees the whole story on its own.

So you need a go-between. A measurement company sits in the middle. Your app tells it what people do, TikTok tells it who saw or tapped the ads, and it works out which ad deserves the credit and reports that back to TikTok. Before any of this works you have to introduce your app to TikTok, give it an identity, and decide which actions inside the app are worth reporting.

Why does it matter? TikTok's system learns from the results you report. If it only hears about installs, it finds people who install. If it also hears about purchases, it can look for people who buy. The more meaningful the signal, the better the system can aim.

Then there is the iPhone. Apple lets people say no to being tracked, and many do. For those people Apple sends back a small, late and sometimes blank message instead of a detailed record. Campaigns for iPhones therefore follow their own rules, need enough daily volume for Apple to share anything, and show results days after the fact.

Finally, once people have your app, you can bring them back with ads aimed at existing users. Throughout, remember that your reports will not match perfectly, and that is normal to understand rather than a reason to panic.

### Key terms used in this module

- [**app install**](14-glossary.md#app-install): the moment a person downloads the app and opens it for the first time; the basic result an app campaign can aim for. [I]
- [**app event**](14-glossary.md#app-event): an action a person takes inside the app after installing, such as registering, adding to cart or buying, which the app reports so the system can learn which ads lead to valuable users. [I]
- [**SDK**](14-glossary.md#sdk): a block of code from a company that your developers add to the app; the TikTok App Events SDK lets the app send events to TikTok. [I]
- [**mobile measurement partner**](14-glossary.md#mobile-measurement-partner) (MMP): an independent company whose software records installs and events from all your ad sources and tells each ad platform which ones it should get credit for; the help pages list Adjust, Airbridge, AppsFlyer, Branch, Kochava, Singular and Tenjin. [M]
- [**SAN**](14-glossary.md#san): a self-attributing network does its own attribution; on TikTok it is the name of the newer MMP integration type that all new apps must use. [I]
- [**SKAdNetwork**](14-glossary.md#skadnetwork) / [**SKAN**](14-glossary.md#skan): Apple's privacy-preserving system that tells ad networks an install happened on iOS without identifying the person. [I]
- [**conversion value**](14-glossary.md#conversion-value): a small code, set by the app or the MMP, that SKAN carries back to the ad network to summarize what the new user did. [I]
- [**postback**](14-glossary.md#postback): an automatic message one system sends another when something happens; an event postback is the app or MMP telling TikTok about an install or event, and a SKAN postback is the message Apple sends. [I]
- [**App Tracking Transparency**](14-glossary.md#app-tracking-transparency) (ATT): Apple's prompt asking iOS users whether an app may track them across other companies' apps and sites; the reason iOS needs special campaign types. [I]
- [**retargeting**](14-glossary.md#retargeting): showing ads to people who already have, or have used, your app, to bring them back. [I]
- [**deep link**](14-glossary.md#deep-link): a link that opens a specific screen inside an app; a deferred deep link also works when the app is not yet installed, sending the person to the store first and then to the intended screen after install. [I]
- [**TikTok App ID**](14-glossary.md#tiktok-app-id): the identifier that ties your app to your TikTok ad account; only Admins can generate it, and every connection method checks it. [M]
- [**App Event Optimization**](14-glossary.md#app-event-optimization) (AEO): a goal that looks for people likely to trigger a chosen in-app event, such as Purchase, rather than only installing. [M]
- [**Value-based Optimization**](14-glossary.md#value-based-optimization) (VBO): a goal that looks for people likely to bring the most purchase or ad-revenue value. [M]
- [**unattributed events**](14-glossary.md#unattributed-events): events from users not credited to TikTok (organic users and users from other networks); they must be turned on in the MMP to reach TikTok. [I]

## 2. Mechanics

### 2.1 What app promotion optimizes and what is needed first

#### The words you need first
These plain-language definitions are used through the whole module. Each is explained in more detail where it matters. [I]

- An [**app install**](14-glossary.md#app-install) is the moment a person downloads your app from the App Store (Apple) or Google Play (Android) and opens it for the first time. It is the basic result an app campaign can aim for. [I]
- An [**app event**](14-glossary.md#app-event) (also called an in-app event) is an action a person takes inside the app after installing it, such as registering, adding an item to a cart or buying something. Your app reports these actions so the ad system can learn which ads lead to valuable users. [I]
- An [**SDK**](14-glossary.md#sdk) (software development kit) is a block of code supplied by a company that your developers add to the app. The TikTok App Events SDK, for example, lets the app send events to TikTok. [I]
- A [**mobile measurement partner**](14-glossary.md#mobile-measurement-partner) (MMP) is an independent company (the help pages list Adjust, Airbridge, AppsFlyer, Branch, Kochava, Singular and Tenjin) whose software records installs and events from all of your ad sources and tells each ad platform which installs it should get credit for. [M] The plain-words part of this definition is explanation. [I]
- A [**SAN**](14-glossary.md#san) (self-attributing network) is an ad network that does its own attribution (deciding which ad gets credit for an install) rather than leaving the decision wholly to the MMP. On TikTok, "SAN" is the name of the newer MMP integration type that all new apps must use (details in 2.3). [I]
- [**SKAdNetwork**](14-glossary.md#skadnetwork) ([**SKAN**](14-glossary.md#skan)) is Apple's privacy-preserving system for telling ad networks that an install happened on iOS, without identifying the person. [I] The details are in 2.6.
- A [**conversion value**](14-glossary.md#conversion-value) is a small code, set by the app or the MMP, that SKAN carries back to the ad network to summarize what the new user did. [I]
- A [**postback**](14-glossary.md#postback) is an automatic message one system sends to another when something happens. An "event postback" is the app or MMP telling TikTok that an install or event occurred. A "SKAN postback" is the message Apple sends. [I]
- [**App Tracking Transparency**](14-glossary.md#app-tracking-transparency) (ATT) is Apple's prompt that asks iOS users whether an app may track them across other companies' apps and sites. [I] It is the reason iOS needs special campaign types (2.7).
- [**Retargeting**](14-glossary.md#retargeting) shows ads to people who already have, or have used, your app, to bring them back. [I]
- A [**deep link**](14-glossary.md#deep-link) is a link that opens a specific screen inside an app instead of just the app's front page. A "deferred" deep link also works when the app is not yet installed: the person is sent to the store first, and after installing, the app opens the intended screen. [I]

#### What app promotion optimizes
App promotion campaigns use the App Promotion objective, with a campaign type of App Install (to find new users) or App Retargeting (to bring back existing users). [M] Three kinds of optimization goal exist, each asking the system to find a different kind of person:

| Goal | What the system looks for | Where covered |
|---|---|---|
| Installs | People likely to install | 2.5 |
| App Event Optimization (AEO) | People likely to trigger a chosen in-app event, such as Purchase or Achieve Level, rather than only install [M] | 2.5 |
| Value-based Optimization (VBO) | People likely to bring the most purchase or ad-revenue value; available for Android and iOS app campaigns with the app promotion objective [M] | 2.5 |

For retargeting the goals are In-app Event and Value. [M] Retargeting objectives are App Promotion and Product Sales (app); the Product Sales (app) version was in beta. [M]

Why events matter: the system learns from the results you tell it about. An install is an early, cheap signal; a purchase is a later, rarer, more valuable one. Choosing a deeper event lets the system seek users who do that deeper action, but it needs enough of those events to learn from. [I] For this reason TikTok advises that, when optimizing for in-app events, the first goal should be an early-funnel event such as Registration. [M]

#### What must exist before the first campaign
Work through this checklist in order; each item is explained in the section named.

1. Access: you need access to TikTok Ads Manager before connecting an app. [M]
2. A TikTok Admin role: only Admins of the TikTok ad account can generate the TikTok App ID. [M] (2.2)
3. Registered app and App ID: app attribution must be set up in Ads Manager before you can track the app's performance. [M] TikTok App ID verification is required for the MMP, SDK and Events API connections. [M] (2.2)
4. A measurement source: before app activity can be measured, the app must be integrated through an MMP, the App Events SDK or the App Events API. [M] (2.3, 2.4)
5. SAN integration for new apps: SAN integration is mandatory for all new apps. [M] Apps still on the older ("legacy") MMP integration after March 31, 2025 lose in-app event sharing and attribution for TikTok campaigns. [M] (2.3)
6. In-app events configured in the MMP: conversion data is not measured until the in-app events are configured there. [M] Without a third-party measurement service the app can be created but only app-store traffic, not conversion data, is measured. [M]
7. For iOS: an MMP that supports SKAdNetwork and a verified app for dedicated iOS campaigns. [M] (2.6, 2.7)
8. Child-directed apps: an age gate is required if the app is primarily marketed to children. [M] (2.4)

Common mistake: creating the Ads Manager campaign first and discovering afterwards that the in-app events were never configured in the MMP. The campaign can then only be judged on installs, and event optimization cannot work. [I]

#### Measuring app activity when the campaign is not an app promotion campaign
Ads in other objectives can also record app activity. In the ad's Tracking section, select your app next to App events. [M] The app must already be integrated through an MMP, the SDK or the App Events API. [M] Only one app, Android or iOS, can be selected per ad; if one ad targets both operating systems, some data may be lost, so create separate ad groups for iOS and Android. [M]

#### Where this appears in the product
App Events is opened from Assets, then Events, in TikTok Ads Manager. [M]

Sources: F2, F4, F5, F6, F11, F12, F13, F14, F15, F25, F26, F34, F35, F39, F41, F53, F54, F59, F60, F102, F112, F124, F125, F126, F163, F164, F179, F226, F234, F337

### 2.2 Generating an App ID and registering an app

#### The TikTok App ID
The TikTok App ID is the identifier that ties your app to your TikTok ad account. Every connection method (MMP, SDK, Events API) checks it. [M]

Requirements and rules:
- Only Admins of the ad account can generate it. [M]
- It is used for the MMP, SDK and Events API connections, and each connection must be verified. [M] Each connection is verified separately, and a pending verification must be completed before moving to the next connection. [M]
- The MMP dashboard has one TikTok App ID input box per operating system. Enter the iOS TikTok App ID for the iOS app and the Android TikTok App ID for the Android app. [M]
- If the same app is used in several TikTok ad accounts, enter all their TikTok App IDs as comma-separated values in the MMP field. [M]
- With the SDK (from version 1.3.1) multiple TikTok App IDs can be passed at initialization. [M]
- For Events API 2.0 (eAPI, the server-to-server way of sending events), the TikTok App ID is the `event_source_id` for app events. [M] Currently the eAPI connection supports only one TikTok App ID. [M]
- The ID must match your app, or the SDK will not initialize; an Events API request is rejected if the TikTok App ID and the app ID or access token do not match. [M]
- The SDK connection shows Verified after live SDK events arrive; test-mode events do not count. [M]
- With the App ID, unattributed events (events from users TikTok did not bring) can be used to build App Activity custom audiences for retargeting. [M] (2.3, 2.8)
- Unattributed events and iOS 15 dedicated campaigns: see 2.7.

#### Registering the app in Ads Manager
1. Open the app attribution set-up in TikTok Ads Manager and click Create New App from the App Event Manage screen. [M]
2. Enter the app store link. Have the App Store or Play Store link ready first. Parameters such as language may be included in the link. [M]
3. Choose your mobile measurement partner. Supported MMPs for app attribution are Adjust, Airbridge, AppsFlyer, Branch, Kochava, Singular and Tenjin. [M]
4. Enter the partner-specific identifier. See the table below. Depending on the MMP you may need click or impression URLs, a partner token, or no configuration. [M] The click tracking URL and impression tracking URL are optional during app attribution set-up. [M]
5. Ads Manager detects your app vertical (for example gaming or e-commerce) and shows the in-app events it supports and recommends for that vertical. You do not have to set up every recommended event. [M]
6. Configure the same events in the MMP; until you do, conversion data is not measured. [M]

| MMP | Where to find the identifier or what to do |
|---|---|
| Kochava | The App GUID is shown under the app title and in the detail section of the Kochava dashboard. [M] |
| Branch | The Branch Key is on the Profile page under Account Settings in the Branch dashboard. [M] |
| Tenjin | The App Integration Key is under Tracking, after creating a campaign for your TikTok account in the Tenjin dashboard. [M] |
| Adjust (SAN) | Copy the link token from the TikTok for Business [SAN] Links view at Network level; link tokens contain at least 6 alphanumeric characters. [M] |
| Adjust (legacy) | Copy the Click URL and Impression URL from the TikTok for Business (Legacy) module in the Adjust dashboard. [M] |
| Airbridge | Create a Tracking Link with the TikTok For Business option selected to generate the impression and click URLs. [M] |

For new apps, enter the app's store URL when adding the app data connection in Events. [M]

#### Common mistakes
- Entering the Android App ID in the iOS box or the reverse. The two operating systems are separate boxes for a reason. [M][I]
- Letting a non-Admin try to generate the ID: the option will not be available. [M][I]
- Enabling the SDK's automatic purchase log without checking it matches your business: confirm the auto-logged purchase postback fits your requirements first. [M]

Sources: F25, F26, F27, F28, F29, F30, F31, F54, F55, F56, F57, F58, F77, F78, F79, F80, F87, F98, F116, F117, F124, F126, F157, F158, F167, F275, F277, F320, F323, F338, F339, F340, F345, F346, F347, F348, F357

### 2.3 Mobile measurement partners and TikTok Ad Network SAN

#### What an MMP does here
When a person sees a TikTok ad, installs the app and later buys something, that story spans TikTok, the app store and the app. The MMP sits in the middle: the app reports to it, TikTok sends it ad clicks and views (through links or trackers), and it matches them and posts the result back to TikTok. [I] Tracking in-app events requires creating the app in TikTok Ads Manager and connecting it to an MMP. [M] The MMPs supported for app attribution are Adjust, Airbridge, AppsFlyer, Branch, Kochava, Singular and Tenjin. [M] Dfinery also has a TikTok for Business entry under Ad Partner Settings for postbacks. [M] App retargeting is supported with AppsFlyer, Adjust, Branch, Singular and Kochava. [M]

TikTok also lists third-party measurement services for impressions and clicks. These are for auction clients only. [M] Double Click, Flashtalking, Adform and Sizmek can track impressions and clicks but not in-app events. [M] Adform and FlashTalking are usable only for impression and click tracking of landing-page campaigns, not app install campaigns. [M]

#### SAN: the required integration type
SAN integration is mandatory for all new apps, and all new apps can only use the SAN MMP integration. [M] Before integrating, set up all required events correctly in the SAN module of your MMP. [M] In the Adjust SAN integration all installs are sent to TikTok by default, including organic and other-network data. [M] In the Branch TikTok For Business SAN module all events, including unattributed events, are shared by default. [M]

Steps for a new app (the exact fields depend on the MMP; see the table in 2.2):
1. Have the app-store link ready and Admin access to the ad accounts. [M]
2. In Events, add the app data connection and enter the store URL. [M]
3. Select the MMP and enter its identifier, token or URLs. Tenjin, Kochava or Branch need a partner token configured in the SAN integration. [M]
4. Configure the required events in the MMP's SAN module. [M]
5. For help, use your MMP's help article or contact both your TikTok sales representative and your MMP representative. [M]

If the SAN option cannot be selected, the app is probably tied to an older ad account on legacy MMP integration. [M] Then:
- If you still have access to the old ad account, migrate the app to SAN there first (this requires Admin access); afterwards the app can use SAN in the new ad account. [M]
- If you no longer have access to the old account, keep the legacy integration in the new account and migrate to SAN right away. [M]
- If your MMP does not have the TikTok legacy module, use the example links in the help article to finish the legacy integration. [M]

#### Migrating an existing app to SAN
Apps still on the legacy integration after March 31, 2025 lose in-app event sharing and attribution for TikTok campaigns. [M] New campaign and ad group creation is suspended until the app fully migrates to SAN. [M] Before migrating, all required events must be set up in the SAN module within the MMP. [M]

You can start the migration from any of four places: the Migrate to SAN pop-up in the ad creation flow; the Migrate to SAN now banner under Tools, Events, Data sources; the status tooltip's Migrate to SAN now; or the SAN migration task under Tasks on the Events Home page. [M]

Steps once started:
1. Check that the MMP displayed is the right one; if not, correct it with Edit. [M]
2. If you are setting up SAN events for the first time, wait for data to arrive, which may take a few hours. If the SAN module is already set up in the MMP, the event verification step can be skipped. [M]
3. Click Next once TikTok receives events from the MMP. [M]
4. Migration applies to the whole app, so the status updates across all TikTok ad accounts integrated with that app. [M]

#### Switching from one MMP to another
1. Finish the app set-up in the new MMP first, including the TikTok App ID configuration and event set-up. [M]
2. Pause all active ad groups and ads at both levels. [M]
3. When switching to Adjust, Tenjin or Airbridge, configure impression and click trackers. [M]
4. For iOS apps, disable SKAN event mapping in the old MMP and enable it in the new one. [M]
5. Create new ads. Existing campaigns, ad groups and ads do not use the new MMP settings and do not track correctly. [M]

#### Unattributed events
Normally the MMP posts back only events it credited to TikTok. Unattributed events are events from users not credited to TikTok (organic users and users from other networks). [I] They must be turned on in the MMP dashboard to reach TikTok. [M] TikTok uses them in its optimization models to refine campaign performance, and they can be used for app retargeting and for dynamic product ad re-engagement. [M] Other media platforms can share optimization data with TikTok through the MMP. [M]

Before turning them on, verify app ownership with your TikTok App ID, add your TikTok unique code in the MMP dashboard, and (for Adjust) make sure your TikTok for Business account is integrated with Adjust. [M] Per-MMP setting:

| MMP | Setting that sends unattributed events |
|---|---|
| Adjust | TikTok partner setting set to Data from all attribution sources [M] |
| Airbridge | Under Post Settings and Delivery Rules, choose which events are sent as postbacks [M] |
| AppsFlyer | Choose Default postbacks or In-app events postbacks, and select All media sources, including organic [M] |
| Branch | Tick All Events under the TikTok for Business postback config [M] |
| Kochava | Delivery method set to All [M] |
| Singular | Tick Send all in Events Postbacks [M] |
| Tenjin | Leave the Marketing Channels section empty [M] |
| Dfinery | Search TikTok for Business under Ad Partner Settings to set up postbacks [M] |

#### Catalog-related MMP set-up
For Video Shopping Ads (catalog sales, creatable only by managed accounts in launched markets) add three events in your MMP and postback them to TikTok, enable full event data transmission, and give TikTok read permission on your MMP or send a screenshot to your TikTok sales representative. [M] For Smart+ Catalog App campaigns choose an app signal strategy (MMP or eAPI) first; with the MMP strategy the MMP identifies attribution, and re-engagement attribution must be enabled in an MMP such as Branch or Kochava. [M]

#### Macros
Macros are placeholders in tracking links that TikTok fills with real values at click time. [I] TikTok supports IDFA, GAID, IP, SL, UA, PLACEMENT, CALLBACK_PARAM or CALLBACK_URL, CAMPAIGN_NAME, CAMPAIGN_ID, AID_NAME, AID, CID_NAME and CID. [M] They are written with double underscores at the beginning and end and single underscores in the middle. [M]

Sources: F40, F43–F51, F59, F90–F97, F101–F105, F107–F115, F117–F122, F124, F127–F140, F153, F165, F166, F193, F235, F254, F296, F310, F324, F338, F353

### 2.4 App Events SDK and event postback

#### The TikTok App Events SDK
The App Events SDK needs a TikTok ad account and a TikTok App ID. [M] Supported SDKs are Native iOS, Native Android and Unity. [M]

Verification before release (from SDK version 1.5.0): a token-based test events mode and a manual debug mode. [M] Events generated with these tools go through a test pipeline and cannot be used for reporting. [M] Enabling debug mode before release lets you check in system logs what is sent to TikTok. [M] If you use manual debug mode, turn it off before releasing. [M]

Auto-logged events: the SDK logs some events itself. 2DRetention fires when the app is opened again on the day after first open. [M] The SDK can also auto-log purchases; confirm the postback fits your business first. Use a manual purchase postback instead if you need more properties or parameters, or do not use Apple or Google native payments. [M]

#### Supported events
Support for event optimization (AEO, App Event Optimization) and for app retargeting, for the events a TikTok help page lists:

| Event | AEO | App retargeting |
|---|---|---|
| Achieve Level | Yes | Yes |
| Add Payment Info | Yes | Yes |
| Add to Cart | Yes | Yes |
| Add to Wishlist | No | Yes |
| Checkout | Yes | Yes |
| Complete Tutorial | Yes | Yes |
| Create Group | No | Yes |
| Join Group | Yes | Yes |
| Loan Apply | Yes | Yes |
| Loan Approval | Beta | Yes |
| Start Trial | Yes | Yes |
| Unlock Achievement | No | Yes |
| View Content | Yes | Yes |

All cells [M]. Other events (Purchase, Registration, Subscription, Search, Login) appear in the iOS 14+ list in 2.5. [M]

#### Event postback and the MMP route
Instead of the SDK, events can reach TikTok through the MMP's postbacks (the MMP sends the events it records). Beyond the required events you may send as many postback events as you like. [M] TikTok lists the Adjust events that can be mapped to TikTok events in a table on its page for Adjust. [M] Day 7 in-app-ad (IAA) value-based optimization needs the latest TikTok SDK and ad-revenue postbacks that include currency parameters. [M]

#### Enhanced data postback
Enhanced data postback is currently in limited closed testing. [M] It collects page data only if the SDK is version 1.4.0 or later and the toggle in Events Manager is on. [M] To opt out, switch it off in Events Manager settings; you can opt back in at any time. [M] For the Unity plugin only, in-game content such as engine text and asset filenames is also collected. [M]

#### Children's apps
An age gate is required if the app is primarily marketed to children. For child-directed apps the SDK must not be initialized and no data sent until the age gate is passed. [M] Data from or about children must never be transferred to TikTok for Business. [M]

#### One SDK reports the conversion value
In the SKAN environment only one SDK should report conversion values. [M] Choose which one:

| Who updates the conversion value | TikTok SDK SKAdNetwork support | Schema |
|---|---|---|
| The MMP's SDK, using the MMP's SKAN schema | Off (call `disableSKAdNetworkSupport()`) | Do not upload to TikTok |
| Another non-MMP SDK | Off | Upload a schema to TikTok Events Manager |
| The TikTok SDK | On | Upload a schema to TikTok Events Manager |

All cells [M]. Why: two SDKs writing a conversion value for the same install would conflict. [I]

#### Postback delay
On dedicated iOS campaigns postback data delay is expected to be heavy because of the ATT framework. [M]

Sources: F32, F33, F79, F146–F152, F154, F156, F159, F160–F162, F170, F228–F233, F279–F291, F321, F352

### 2.5 Optimizing for installs, events and value

#### The three optimization goals and what each needs
Optimization means telling the system which result to hunt for, and it bids more for people who look likely to produce that result. [I]

| Goal | What it finds | What you must have |
|---|---|---|
| Install | People likely to install | App registered and an attribution source (2.1–2.4) |
| App Event Optimization (AEO) | People likely to trigger a valuable in-app event such as Purchase or Achieve Level, instead of only installs [M] | The event postbacked to TikTok and, on iOS dedicated campaigns, unlocked (below) |
| Value-based Optimization (VBO) | People likely to generate value; offered for Android and iOS app campaigns using the app promotion objective [M] | Purchase value or ad-revenue value postbacked as a data input [M] |

At ad group level a Playable campaign (2.10) can use Mobile App Install, AEO or VBO. [M]

Advice from TikTok for the first event goal: pick an early-funnel event such as Registration. [M] Do not use limited or narrow targeting during the test period. [M] Reason: a rare event gives the system too few examples to learn from, and narrow targeting shrinks the pool further. [I]

#### AEO on iOS dedicated campaigns: eligibility
- iOS 14 or later dedicated campaigns support 15 standard events used with Install with In-App Event: Purchase, Registration, Add to Cart, Subscription, Achieve Level, View Content, Checkout, Start Trial, Search, Login, Loan Application, Loan Approval (labelled Alpha on this page), Join Group, Complete Tutorial and Add Payment Info. [M]
- An event unlocks automatically once at least one corresponding SKAN event has been recorded at the TikTok App ID level, and it stays unlocked after that. [M]
- Separately, a campaign needs more than 90 installs per day to meet the SKAN privacy threshold for in-app event postbacks (see 2.6). [M]
- Dedicated campaign installs with in-app event optimization are available only on the TikTok Ad Network single placement; with auto-placement, traffic is delivered to TikTok. [M]
- A different help page lists 26 in-app events as required to set up app event optimization. [M] The two lists are not reconciled in the pages gathered (see What is not known).

#### Bid strategies
A bid strategy says how the system spends your budget to reach the goal. [I]

| Strategy | What it does | Notes |
|---|---|---|
| Maximum Results | Lets the system control the bid to maximize results and use the daily ad group budget [M] | Supported for in-app event optimization [M] |
| Target Cost per Result | You set a bid for AEO conversions to keep costs close to it [M] | Use the historical cost per action (CPA) for that event as the guide [M] |
| Highest Value or Target ROAS | The two VBO strategies for apps [M] | ROAS means return on ad spend |
| Retargeting | Maximum Results and Target Cost per Result [M] | |

Where the strategy is available on iOS dedicated campaigns, the pages gathered disagree:
- The page "Available Bid Strategies for App Event Optimization" says AEO on iOS regular campaigns and Android allows Target Cost per Result or Maximum Results, while iOS dedicated campaigns use Maximum Results only. [M]
- The page "About Bidding & Optimization Considerations for iOS 14+" says Maximum Results and Target Cost per Result are the supported strategies for in-app event optimization, but that for install with in-app events Target Cost per Result is the only strategy offered and only on cost per install. [M]
- Both pages mention the App Profile Page option (under the iOS 14 or later Dedicated Campaign toggle): Target Cost per Result for AEO on iOS dedicated campaigns is not yet available for it, and you must uncheck App Profile Page at campaign creation for the option to appear at ad group level. [M]

Because the pages disagree, check the options Ads Manager actually shows for your campaign.

Changing bids: do not change the bid by more than 10% during the Learning Phase (the early period when the system is still learning); afterwards adjustments should be minor and should never exceed 50% (App event optimization page, August 2026). [M] Other campaign types have other bid-change figures, for example up to 15% every 2 days for Smart+ Web; see the statement in 04 section 2.2. [M]
Worked example: your Purchase CPA history is $20, so you set Target Cost per Result to $20. During learning you may move it only between $18 and $22; later, a single change should stay within $10 to $30 of the then-current $20. [I]

Budget advice for dedicated iOS in-app-event campaigns: add enough budget to minimize the impact of null conversion values in SKAN postbacks. [M]

#### Value-based Optimization
VBO needs the app to postback In-App Purchase value or In-app Ad revenue value. [M] For TikTok in-app-ad (IAA) revenue, VBO can optimize toward Day 0 ROAS (ad revenue on the install day) or Day 7 ROAS (ad revenue within 7 days after install). [M] Results appear as Purchase ROAS and Ad Revenue ROAS columns in Ads Manager; you may need to customize columns to see them. [M]
Worked example of ROAS: return on ad spend = revenue ÷ spend. If a campaign spends $250 and installs generate $500 of purchases, ROAS is 500 ÷ 250 = 2.0. [I]
Day 7 IAA VBO needs the latest SDK and ad-revenue postbacks with currency parameters. [M] 
#### Custom events and custom conversions
| | Custom event | Custom conversion |
|---|---|---|
| Where created | Selected directly in Ads Manager during campaign setup [M] | Set up in Events Manager, then selected in Ads Manager [M] |
| Optimization supported | AEO [M] | AEO; VBO only for Purchase and Ad Revenue [M] |

A custom conversion needs an App Source connected to your account and edit permission on the App Source. [M] It can have up to 10 rules, and all rules must be met (AND logic). [M] Example: a Purchase rule with value greater than 100 counts only purchases above $100. [M] Rules cannot be edited; create a new custom conversion to change them. [M] A selected custom conversion is used for delivery and optimization. [M]

#### Loan Approval
Loan Approval is an in-app event for finance apps. It is available for App Promotion campaigns that use the in-app event goal, with campaign type App Install or App Retargeting, and only on the TikTok Ad Network placement (select only that placement at ad group level). [M] To set it up, choose the in-app event goal and Loan Approval from the dropdown. [M] TikTok claims it is more accurate than AEO Purchase optimization for cost per loan. [M] If it does not appear, your account may not be categorized as Finance; contact your sales representative or customer support. [M]

#### Using unattributed events
TikTok uses unattributed events (2.3) in optimization models to refine campaign performance. [M]

#### Cost per View Content
One help page counts a view of at least 6 seconds (including an accelerated view of an original at least 6 seconds long) as the View Content event for "Cost per View Content". [M] Whether this refers to the in-app View Content event is not stated (see What is not known).

Sources: F7, F11, F12, F13, F14, F15, F16, F17, F21, F52, F60, F72, F73, F74, F89, F100, F178, F179, F180, F181, F182, F183, F184, F185, F188, F189, F190, F191, F192, F193, F194, F195, F196, F175, F176, F177, F197, F198, F200, F201, F202, F203, F225, F264, F270, F278, F292, F38, F39, F4, F356, F170, F266, F380

### 2.6 Measuring on iOS: SKAN

#### SKAN from zero
On iPhones, an app must ask permission (via App Tracking Transparency, ATT) before tracking a person across other companies' apps and sites. Many people decline, so the usual user-level matching of ad click to install often is not possible. [I] Apple's alternative is SKAdNetwork (SKAN): after an install Apple itself sends the ad network a small, delayed [**postback**](14-glossary.md#postback) that says an install from a campaign happened, with no personal identifiers. [I] The app (or the MMP's SDK) can also set a [**conversion value**](14-glossary.md#conversion-value), a short code summarizing what the user did after install, and this rides on the postback. [I] The rules for how the code is built are the conversion value schema: a map that says which in-app events produce which code. [I]

Consequences you can see in reports:
- Delay: SKAN postbacks arrive late. For dedicated iOS 14+ campaigns SKAN 3.0 postbacks can be up to 72 hours late, and SKAN 4.0 has an even longer delay of 4 days. [M]
- Withheld values: when too few installs occur, Apple withholds the conversion value (a null value) for privacy. A campaign needs more than 90 installs per day to meet the SKAN privacy threshold for in-app event postbacks, and the recommended daily target is 90 or more installs per iOS 14+ campaign. [M] Even with SKAN 4.0 Crowd Anonymity, the lowest tier still withholds some conversions, so the amount is reduced but not zero. [M]
- Worked example: at $3 cost per install, 90 installs per day needs about $270 per day for one campaign. [I] If your budget is $100 a day, expect about 33 installs, below the threshold, so many installs would arrive with no conversion value. [I]
- Monitoring: the App Install SKAN Privacy Withhelds metric on the Ads Manager dashboard shows installs with no conversion value posted back. [M] Use it to track the percentage of AEO installs posted with null conversion values. [M]
- Limit campaign changes during the first 7 days so SKAN deep conversions have time to be attributed and posted back (Best practices for in-app event optimization using Pangle placement, read 2026-12-05). [M] The Performance and reporting considerations page (August 2026) gives a shorter period: no adjustments in the first 72 hours after launch and after each later adjustment, then another 72 hours before judging. [M] The pages differ; when unsure, wait 7 days before substantive changes. [I]

#### SKAN 4.0 windows and delays
SKAN 4.0 sends up to three postbacks per install:

| Postback | Window after install | Random delay | Maximum delay from install |
|---|---|---|---|
| 1 | 0-2 days | 1-2 days | 4 days |
| 2 | 3-7 days | 1-6 days | 14 days |
| 3 | 8-35 days | 1-6 days | 41 days |

All cells [M]. Example: a user installs on day 0 and buys on day 20. The purchase falls in the third window, so it can arrive no later than day 41. [I] After moving to SKAN 4.0, performance stabilizes after the transition period and the full benefit of the 35-day attribution window appears within 41 days. [M]

#### Moving to SKAN 4.0
Eligibility depends on having a SKAN 4.0 schema and on your MMP. [M]
1. Confirm with your MMP that its SDK version is SKAN 4.0 ready; upgrade if not. [M]
2. In the MMP's SKAN conversion studio, confirm an updated Fine-Grained conversion schema and an updated Coarse-Grained schema for all three postbacks. Most MMPs carry the SKAN 3.0 schema over to Fine-Grained, but this is not guaranteed and must be confirmed. [M]
3. In Ads Manager, when launching a campaign that targets iOS 14+ users, select Transition to SKAN 4.0 and click Confirm. [M]
4. In Events Manager, select Upgrade to SKAN 4.0 to complete the transition. [M]
5. Expect a 4-5 day transition with some volatility; keep a steady budget similar to the pre-transition budget for 1 week, then 3-4 more days to analyze performance; review data daily, focusing on performance and the volume of withheld installs. [M]
6. Revisit the conversion value schema design and measurement window to make sure they are set up correctly. [M]

#### What iOS reports can and cannot show
- Traffic objective campaigns give incomplete conversion event data for iOS 14 traffic. [M]
- Events from test-event or debug tools cannot be used for reporting. [M]
- The page that said campaigns with 2 ad groups use modeled SKAN reporting at ad group level is an older rule: the limit has since been raised to 5 ad groups (2.7). [M]
- Dedicated campaigns for iOS apps require an MMP that supports SKAdNetwork and a verified app. [M]

Sources: F42, F154, F190, F207, F258, F210, F211, F212, F213, F214, F215, F216, F217, F219, F220, F221, F226, F227, F233, F236, F237, F238, F239, F240, F241, F242, F243, F244, F245, F358, F381, F382, F383, F384

### 2.7 iOS dedicated campaigns

#### Why they exist
Since the ATT framework took effect, iOS 14.5+ users can only be reached by dedicated iOS 14.5+ campaigns when using the App Installs or Catalog Sales objective. [M] A dedicated campaign is built around SKAN (2.6) and is a separate campaign type, not a setting you can leave off. [I] Targeting up to iOS 14.4 is possible only when you do not create a dedicated campaign. [M] The Traffic objective delivers to iOS 14.5+ devices without a dedicated campaign, but with incomplete conversion event data. [M]

#### Requirements
- Only two objectives are supported: App promotion with App install, or Product sales with Catalog. [M]
- An MMP that supports SKAdNetwork and a verified app. [M]
- To reach iOS 14.0 or later users, turn on the iOS dedicated campaign toggle at ad group level for all app campaigns. [M]
- Sending unattributed events to TikTok may be required for accounts that want to run iOS 15 dedicated campaigns. [M]
- For Product sales app retargeting, do not turn the toggle on even when targeting iOS traffic. [M]

#### Limits
- Each iOS app (SKAN 3.0 and 4.0) is limited to 15 active dedicated iOS 14+ campaigns, with 5 ad groups per campaign (as of August 2026 per the iOS 14+ bidding page and the Performance and reporting considerations page). An older page said 2 ad groups. [M] A different page, About iOS 14 dedicated campaign quota updates (September 2026), says up to 30 dedicated campaigns per app in total, up to 15 for TikTok placement and up to 15 for TikTok Ad Network, and gives no ad group number. [M] No page says which figure applies when; plan on 15 campaigns and 5 ad groups per app until you see otherwise in the account. [I] (module 22 section 2.7 has the placement detail)
- After a dedicated campaign ends, wait at least 72 hours before its slot can be reused. [M]
- Split tests (A/B tests) are unavailable for dedicated campaigns unless you are beta-testing the feature; with it, up to 2 split tests are available and count toward the 15-campaign quota. [M]
- One page says dedicated iOS 14.5+ App Installs and Catalog Sales campaigns count toward an "11 limit"; the page gathered does not explain it (see What is not known). [M]
- The recommended daily target is 90 or more installs per campaign (2.6). [M]

#### Creating one
1. Check availability: in Events Manager or while creating an ad group; the status of an app's limits is shown under Tracking Settings in Events Manager. Dedicated iOS campaigns can be checked when the objective is App promotion, App install, or Product sales, Catalog. [M]
2. Create the campaign with one of the two objectives above. [M]
3. When building the ad group, turn on the iOS 14.5+ dedicated campaign toggle. [M]
4. Choose a bid strategy: the pages gathered disagree on whether Target Cost per Result is available (2.5). [M]
5. Dedicated campaigns' postback data delay is expected to be heavy (2.4, 2.6). [M]

The pages gathered contain no steps for copying or deleting dedicated campaigns beyond the 72-hour slot rule above.

#### Deferred deep links
The pages disagree. "About Deferred Deeplinks" says deferred deep links are supported for App Promotion/App Installs, AEO, VBO and catalog sales for App Prospecting on Android campaigns and iOS 14 or lower dedicated campaigns, that they are not supported for iOS 14.5+ dedicated campaigns, and that the feature is in Beta needing account team approval. [M] "About Bidding & Optimization Considerations for iOS 14+" says deferred deep links are available for dedicated iOS 14 or later campaigns. [M]

#### Common mistakes
- Forgetting the ad-group toggle, so iOS 14.5+ users are not reached. [M][I]
- Reusing a just-ended campaign's slot before 72 hours have passed. [M]
- Expecting same-day results: SKAN data arrives late (2.6). [I]

Sources: F1, F12, F18, F22, F154, F210, F217, F218, F226, F256, F257, F258, F259, F260, F262, F264, F265, F267, F268, F269, F271, F272, F273, F274, F275, F276, F351, F381, F382

### 2.8 App retargeting

#### What it is and what it supports
App retargeting shows ads to people who already have your app, to bring them back to act. [I]

| Capability | Detail |
|---|---|
| Objectives | App Promotion, and Product Sales (app) in beta [M] |
| Optimization goals | In-app Event and Value [M] |
| Bid strategies | Maximum Results and Target Cost per Result [M] |
| Deep link types | Scheme, App Link and Universal Link [M] |
| Audiences | All audience types in Audience Manager [M] |
| MMPs | AppsFlyer, Adjust, Branch, Singular, Kochava [M] |
| Operating systems | All Android versions; iOS 14.5 and below all eligible; iOS 14.5+ opt-in users only [M] |

For iOS, AEO and VBO cover all iOS traffic, with VBO in beta. [M] All the in-app events in the 2.4 table are supported for retargeting; Add to Wishlist, Create Group and Unlock Achievement work for retargeting but not for AEO. [M]

#### Set-up steps
1. Enable re-engagement/retargeting in your MMP (for Smart+ Catalog campaigns, re-engagement attribution in an MMP such as Branch or Kochava) or in Events Manager. [M]
2. Activate retargeting in Events Manager. This cannot be reversed once turned on. [M] Afterwards you can publish app retargeting ads and see retargeting event statistics. [M]
3. Create a Customer File or App Activity custom audience. [M] App Activity audiences can be built from unattributed events (2.3). [M]
4. Create the campaign: App promotion objective [M], or Product sales objective with Catalog as the product source. [M]
5. For app promotion retargeting, select the Customer File or App Activity custom audience under the Content exclusions tab. [M] Choose the events to include or exclude and the timeframe in which they occurred. [M]
6. For Product sales retargeting, click Retarget Audience under the Audience targeting tab. [M] Do not turn on the iOS dedicated campaign toggle. [M]
7. For Smart+ Catalog App retargeting the optimization goal allows only the Retargeting Audience. [M]

Worked example of an audience: include people who triggered Add to Cart in the last 14 days and exclude those who triggered Purchase in the same period, to reach people who may have abandoned a cart. [I]

Sources: F5, F6, F31, F35, F36, F37, F90, F97, F99, F222, F263, F266, F276, F279–F291, F292, F293, F294, F296, F297, F298, F299, F300, F301

### 2.9 Catalog ads for apps and offsite events from instant pages

#### Catalog ads for apps
A catalog is a product feed. Apps can use it to show products from the feed in ads that open or promote the app. [I]

Connecting a catalog to an app event source:
1. Before connecting, link your app to Adjust, AppsFlyer, Branch or Singular and configure the postback event conditions. [M]
2. Make sure the three mandatory events (View Content, Add to Cart and Purchase) are passed back; each event source card shows their volume. [M] You may send as many other events as you want. [M]
3. Choose a goal. Retarget Audience shows products to people who already interacted with them in your app; Find Prospective Customers shows products relevant to people who have not. [M]
4. When using app event sources, content IDs must match your catalog item IDs, which for O2O catalogs are the listing_id values. [M]

Smart+ Catalog app ads for retargeting: the iOS and Android app IDs must be ready through eAPI or the MMP; primary funnel metrics (view content, add to cart, purchase) must be passed back; an ad can feature up to 20 products chosen from the catalog; the ads and their products are submitted for review before optimization begins. [M]

Catalog types and fields:
| Catalog | Key fields |
|---|---|
| Generic | item_id is mandatory (create one if you have none); price is optional and can display; custom_label_0 to 2 are optional labels that can display; clear titles and high-quality images help [M] |
| O2O (online to offline) | Available only for App Promotion campaigns (availability varies by market and account; not open to all, ask your account manager). Not for web or lead advertisers or verticals with their own catalog type. [M] Mandatory fields: listing_id (unique, not displayed), image_link (primary image, can display), availability (in stock, available for order, preorder, out of stock, discontinued). [M] Optional: condition (new, refurbished, used), availability-area fields that TikTok may use for geo delivery. [M] |

Catalog Insights: Trending Products and Trending Categories are ranked 1 to 50 by engagement and purchase intention; accurate ranking requires the catalog to be connected to pixel/app events; products can be filtered by stock status; categories export as CSV; the Category field uses the Google Category from your catalog by default; creating a campaign from Trending Products makes a catalog ad campaign with a product set of the top 50. [M]

#### Offsite app events from Instant Pages
An Instant Page is a TikTok-hosted landing page. It measures the actions people take on it automatically; to attribute in-app actions to it, prepare offsite measurement in advance. [M]
1. Set up the app in TikTok Ads Manager and configure a supported MMP. [M]
2. Make sure links in the page redirect to the correct app download pages. [M]
3. Copy the app's Default Impressions Tracking URL and Tracking URLs from its Tracking Settings module and paste them into the Third party setting module on the ad creation page. [M]
4. Measure in-app activity attributed to the ad in the Campaign and Reporting tabs. [M]

Sources: F3, F8, F9, F10, F19, F20, F24, F95, F96, F156, F173, F174, F186, F187, F208, F209, F223, F224, F295, F304, F305, F306, F307, F308, F309, F310, F311, F312, F313, F314, F315, F316, F317, F318, F319, F326, F327, F328, F349, F350, F354, F355, F261, F106

### 2.10 Playable ads for apps

A playable ad lets the viewer try a short interactive demo of the app (for example a mini game) inside the ad. [I] For general creative rules, see module 06.

Requirements and steps:
1. Campaign: App Promotion objective with App Install as the promotion type. [M]
2. Placement: Playable is available only for the TikTok placement; select TikTok to serve there only. [M]
3. Ad group optimization: Mobile App Install, App Event Optimization or Value-Based Optimization. [M]
4. Audience: at least Fairly Broad. [M]
5. Creative: at least 6 video assets and one Playable ad per ad group. [M]
6. Check: Ads Manager checks technical requirements but does not test safe zones or playability. During QA, use the allowlisted safe zone overlays to check that key elements do not overlap the TikTok interface. [M]
7. Reporting: data for campaigns mixing video and Playable ads is aggregated at ad group level; no per-Playable breakdown exists, so multiple Playable ads in one ad are not recommended. [M]

#### Resso app-install ads
Resso (a music app) ads follow separate specs; placements are available in Indonesia and Brazil. [M]
| Item | Rule |
|---|---|
| Download links | Direct to App Store or Google Play (tracking-partner rewritten links unsupported); two links, iOS (https://itunes.apple.com or https://apps.apple.com) and Android (https://play.google.com); one link may cause redirect problems [M] |
| App name | Taken automatically from the store; cannot be typed [M] |
| Account name | One line; max 10 characters (CN/JP/KR) or 20 (others); 2-5 / 4-10 recommended; no emojis or { }; full-width CN/JP/KR characters count as 2 [M] |
| Profile photo | Optional, recommended 98x98px square; .jpg, .jpeg, .png; under 50 KB [M] |
| Caption | Max 50 (CN/JP/KR) or 100 (others) characters; white font only; no emojis, { }, # or links; @ allowed but not linked [M] |
| CTA | Default Learn more; 22 supported; text auto-translated, otherwise English; background colour automatic; not customizable, so select a CTA only for non-impression ads [M] |
| Video | 16:9 or 1:1 (9:16 converted to square with black border); resolution 720 x 1280; Topview mp4, mov, mpeg, avi, within 30 s, within 500MB, bitrate at least 516 kbps; 5-60 s recommended; skippable at 0 s manually, auto-skip after 5 s [M] |
| Images | 16:9 or 1:1 (crop function); jpg, jpeg, png; within 100MB; single image: 1; carousel: 2-10 [M] |
| Landing page | http or https; no in-app URLs; no pre-loading or auto-play; no camera, gallery or microphone access; no collecting user information without permission; after approval, content cannot be changed (editing takes the ad down without compensation) [M] |
| Well-known persons | Client must provide proof of endorsement, authorization or third-party reports [M] |

Sources: F23, F75, F81, F82, F83, F84, F85, F86, F123, F168, F169, F197, F199, F246, F247, F248, F249, F250, F251, F252, F253, F302, F303, F322, F329, F330, F331, F332, F333, F334, F335, F336, F341, F342, F343, F344, F359, F360, F361, F362, F363, F364, F365, F366, F367, F368, F369, F370, F371, F372, F373, F374, F375, F376, F377, F378

## 3. Practitioner evidence

No practitioner evidence was found for this module.

## 4. Field hypotheses (untested)

#### Claims from creator videos and AI-assistant notes (to test, not to follow)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video on app install ads (own test) [S] | Choose specific in-app events, such as subscriptions or feature usage, per campaign and ad set | Run two ad groups with different events; compare cost per event | Consistent with AEO (2.5) |
| Same video [S] | Test organic videos for 1 to 2 weeks to find winners before paying for app installs | Post candidates; promote the top performer; compare cost per install against untested creative | Not covered by platform pages |
| Same video, account data [S] | $20 daily budget per ad set, one creative per ad set, no interest targeting; average cost per install $0.78 on $800 spend | Repeat with your own app and country; compare average install cost over the same spend | Not covered; the platform says not to use narrow targeting in tests |
| Same video [S] | Wait 2 to 3 days before judging low-budget campaigns | Check results at day 1, 3 and 7 | The platform says limit changes for the first 7 days on iOS dedicated campaigns |
| Same video, account data [S] | App Store Connect showed noticeably more downloads than the TikTok ad account | Compare store, MMP and Ads Manager counts per day | Not explained; attribution differences are plausible [I] |
| Same video [S] | AppsFlyer connects via Tools > Events > App Events with a partner key; requires app store URL, developer key and SDK; test on a designated device | Follow and verify events | Partly consistent with 2.2 |
| MMP explainers [S] | Retention shows return rate on days after install; Day 0 is install day, Day 1 the next | Compare retention by channel | Not covered by platform pages |
| MMP explainers [S] | Event postbacks send events, values and revenue to ad platforms; MMPs track installs, sign-ups, uninstalls, re-attribution and revenue for ROAS; custom and grouped events possible | Check your MMP's event list | Partly consistent with 2.3 and 2.4 |
| MMP explainer [S] | AppsFlyer counts iOS and Android versions as separate apps; OneLink routes by device | Inspect your MMP dashboard | Consistent with separate IDs per OS (2.2) |
| MMP explainer [S] | Lookback windows (e.g. 7-day click, 1-day view) set the maximum time for install credit | Read your MMP's window settings | Not covered; TikTok pages gathered do not state a window |
| Creator video 2025 [S] | App Install campaigns can use manual setup or Smart+ automation; $2 CPI bid cap for game downloads; linking the app is the first step; install tracking needs TikTok Events Manager | Compare manual and Smart+ results at equal budget | Not covered in detail |
| Video on MMPs [S] | Running TikTok app install ads requires an MMP or SKAN | Check whether your account permits other set-ups | Consistent with 2.1 |

Sources: F61, F62, F63, F64, F65, F66, F67, F68, F69, F71, F88, F141, F142, F143, F144, F171, F172, F204, F205, F206, F255, F325, F379

## 5. What is not known

- Whether the 26 in-app events on the requirements page and the 15 standard events for iOS 14+ AEO describe the same list, and how they relate.
- Loan Approval status: one page labels it Alpha, another Beta for AEO.
- The "11 limit" for dedicated iOS 14.5+ campaigns, and how it relates to the 15-campaign limit.
- Target Cost per Result on iOS dedicated campaigns: a platform page states that App Event Optimization on iOS dedicated campaigns uses Maximum Results only, while iOS regular campaigns and Android allow Target Cost per Result or Maximum Results [M] ([source](https://ads.tiktok.com/resources/help/article/available-bid-strategies-for-app-event-optimization?lang=en)).
- Deferred deep links on iOS 14.5+ dedicated campaigns: a platform page states they are not supported [M] ([source](https://ads.tiktok.com/resources/help/article/about-deferred-deeplinks?lang=en)).
- No page found gives the crowd anonymity tier thresholds, the conversion value bit layout, or the date SKAN 3.0 stops being used.
- No page found explains why store download counts exceed Ads Manager install counts.
- A platform page defines Cost per View Content as a view of the ad of at least 6 seconds, including accelerated view of an original at least 6 seconds long [M] ([source](https://ads.tiktok.com/resources/help/article/in-app-events?lang=en)); the page does not say how this relates to the in-app View Content event.
- Enhanced data postback is in limited closed testing; eligibility and rollout are not stated.
- Whether Resso placements exist outside Indonesia and Brazil.
- A platform page states that deleting a campaign or ad group in an iOS 14.5+ dedicated campaign works the same way, with the same requirements, as in regular campaigns [M] ([source](https://ads.tiktok.com/resources/help/article/about-deleting-an-ios-14-5-dedicated-campaign?lang=en)); no page found gives steps for copying dedicated iOS campaigns.

## 6. Check yourself

1. Why does a measurement partner sit between the app, the app store and TikTok?
   **Answer:** The ad click, the install and the later purchase happen in different places. The partner records the app's actions, receives clicks and views from TikTok, matches them, and posts the result back to TikTok.
2. A colleague without Admin rights cannot find the option to generate the TikTok App ID. Why?
   **Answer:** Only Admins of the TikTok ad account can generate it.
3. You have an iOS and an Android version of the same app. What goes in the partner dashboard?
   **Answer:** One TikTok App ID box exists per operating system, so enter the iOS ID for the iOS app and the Android ID for the Android app, and use separate ad groups for each system.
4. What happens to an app still on the older partner integration after March 31, 2025?
   **Answer:** It loses in-app event sharing and attribution for TikTok campaigns, and new campaign and ad group creation is suspended until it migrates to SAN.
5. Why is it advised to start with an early event such as Registration instead of Purchase?
   **Answer:** A rare event gives the system too few examples to learn from. An early-funnel event happens more often, and narrow targeting during the test would shrink the pool further.
6. Your Purchase cost per action history is $20 and you use Target Cost per Result. How far may you change the bid during learning, and later?
   **Answer:** No more than 10% during learning, so between $18 and $22. Afterwards changes should be minor and never exceed 50%.
7. Why do many installs on a dedicated iOS campaign arrive with no conversion value?
   **Answer:** Apple withholds the value when too few installs occur, for privacy. A campaign needs more than 90 installs per day to meet the threshold, so at a $3 cost per install a $100 daily budget (about 33 installs) falls well short.
8. A user installs on day 0 and buys on day 20 under SKAN 4.0. When can the purchase be reported at the latest?
   **Answer:** It falls in the third window (days 8 to 35), so the postback arrives no later than day 41.
9. Only one SDK should report the conversion value. If your MMP's SDK does it, what must you do with the TikTok SDK?
   **Answer:** Turn off its SKAdNetwork support by calling `disableSKAdNetworkSupport()`, and do not upload a schema to TikTok.
10. What must you do before app retargeting ads can run, and what cannot be undone?
    **Answer:** Enable re-engagement in your MMP or Events Manager, then activate retargeting in Events Manager, which cannot be reversed once on. Then create a Customer File or App Activity audience and select it in the campaign.

## 7. Connects to

- [02 — Signals and events](02-signals.md): the same idea of sending clean events; here the events come from the app through an MMP or SDK instead of the Pixel.
- [03 — Campaign structure](03-campaign-structure.md): App Promotion is one objective, and the iOS dedicated toggle is set at ad group level.
- [04 — Bidding and budget](04-bidding-budget.md): Maximum Results, Target Cost per Result and learning-phase bid limits apply to app goals too.
- [10 — Measurement](10-measurement.md): why TikTok and partner reports differ, and how SKAN delays shape what you can read.
- [13 — Policy and privacy](13-policy-privacy.md): ATT, child-directed app rules and data sharing limits.
