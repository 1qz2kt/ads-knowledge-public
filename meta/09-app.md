# 09 — App campaigns: getting installs, in-app actions and in-app value

Verified on: 2026-11-30 · Updated on: 2026-12-05 from later platform pages (sections 1, 2.1 to 2.8, 2.12, 3, 4, 5, 6 and 7; what changed is in section 8) · Tags: see [README](README.md#evidence-tags)

**Where this sits:** This is the app branch of the lower-funnel chain. [07-catalog-commerce](07-catalog-commerce.md) covers selling products from a website and [08-leads-messaging](08-leads-messaging.md) covers collecting leads; this module covers the third conversion destination, a mobile app, where the "conversion" happens on a phone, inside an app store or inside the app itself, and where Apple's privacy rules change how results are measured.
**Read first:** [00-foundations](00-foundations.md), [01-system-model](01-system-model.md) (auction, optimisation event, learning phase), [02-signals](02-signals.md) (events, Conversions API, datasets), [10-measurement](10-measurement.md) (attribution settings, windows), [03-campaign-structure](03-campaign-structure.md) (Advantage+ campaigns) and [04-bidding-budget](04-bidding-budget.md) (bid strategies, budget arithmetic).
**After this you can:**
- List what must exist before an app campaign can optimise for anything other than clicks (a registered app, an SDK or measurement partner, app events), and check each item.
- Choose between optimising for installs, an in-app event, or in-app value, and say which Meta eligibility rules and which volume arithmetic apply to each choice.
- Explain, from zero, why iOS results are measured differently, what SKAdNetwork and Aggregated Event Measurement each do, and what each can and cannot show in a report.
- Explain why Ads Manager (Meta's campaign set-up and reporting screens), a measurement partner, the app store and your own database give four different install counts, and which differences are structural.
- Separate what Meta documents for app campaigns from what practitioners report, what is only a hypothesis, and what nobody has published.

## 1. The idea in plain words

You have a phone app and you want more people to use it. A person sees your ad in Facebook or Instagram, taps it, is taken to the app store, downloads the app and opens it. Days later they may sign up, reach a level, subscribe or buy something inside it. Each of those steps happens somewhere Meta cannot see by default: the app store is run by Apple or Google, and the app is your code, not a web page that Meta's tracking script can read.

So an app campaign starts with plumbing. You register the app with Meta, put a small piece of Meta's code (or a partner's) inside the app, and decide which in-app actions the app will report back. Only then can Meta learn which people tend to install, and which of them go on to do the thing you value. If the plumbing is missing, Meta can still show your ad, but all it can optimise for is clicks, and clicks are not installs.

Then you choose what to ask Meta to find: people likely to install, people likely to take a particular action after installing, or people likely to bring in the most value. Each deeper choice is more useful and needs more data, because the system learns from the actions it sees.

The hard part is iPhones. Since Apple introduced a permission prompt in 2021 `[K]`, most people do not allow apps and advertisers to follow them from ad to install. Apple built its own reporting system for that situation, which is delayed, coarse and capped. Meta built a second system on top. A campaign for iPhone users uses one or the other, and each has rules about how many campaigns, events and ad sets you can have, and what you can see afterwards. On Android the picture is simpler and faster.

Finally, the numbers will not match. Meta, your measurement partner, the app store and your own analytics each count installs by different rules, over different windows and on different dates. Learning which differences are expected, and which mean something is broken, is a large part of running app campaigns well.

### Key terms used in this module

Each term is given in plain words first, then precisely.

An [**app install**](14-glossary.md#app-install) is, in plain words, someone putting your app on their phone because of your ad. Precisely, Meta's "Mobile app installs" metric counts attributed installs only if the app is registered with Meta, the software kit described below is correctly implemented and the app is connected to the ad account; if any of the three is missing, the campaign optimises for link clicks and the install metric shows zero `[M]`. How Meta decides that an install has happened (first open, store confirmation) is not stated in the sources read.

An [**app event**](14-glossary.md#app-event) is, in plain words, something a person does inside your app that you want to count, such as buying, finishing a tutorial or reaching a level. Precisely, Meta defines app events as actions in an app, such as a purchase or a level achieved `[M]`. They come in three kinds: standard events (names Meta predefines), custom events (names you choose) and automatically logged events; Meta's kit logs installs, app launches and in-app purchases unless you disable that `[M]`.

An [**SDK**](14-glossary.md#sdk) (software development kit) is, in plain words, a bundle of ready-made code from another company that your developer places inside your app so the app can talk to that company's service. Precisely, here it means the Facebook SDK for iOS or Android (also called the Meta Business SDK), which records app events and sends them to Meta; Meta requires version 8.0 or later for iOS 14+ campaigns that use SKAdNetwork `[M]`. The plain-words explanation of what an SDK is comes from us `[I]`.

A [**mobile measurement partner**](14-glossary.md#mobile-measurement-partner) (MMP) is, in plain words, an independent company whose software sits in your app and counts installs and in-app actions across all the networks you advertise on, not only Meta. Precisely, Meta recommends measuring with a Meta Business Partner of this kind, because it works from click- and impression-level data with timestamps `[M]`; Meta's pages say an MMP can be used instead of, or alongside, Meta's own SDK to send app events `[M]`.

[**App Tracking Transparency**](14-glossary.md#app-tracking-transparency) (ATT) is, in plain words, the permission pop-up Apple made apps show on iPhones, asking whether the app may follow the person across other companies' apps and websites. Precisely, Meta says Apple's policy prohibits certain data collection and sharing unless the person gave ATT permission, which can limit ad personalisation and performance reporting for app and web conversion events `[M]`. Meta's pages tie its iOS changes to people on iOS 14.5 and later `[M]`.

[**SKAdNetwork**](14-glossary.md#skadnetwork) (SKAN) is, in plain words, Apple's own way of telling an ad network that an install came from its ad, without saying which person it was. Precisely, it is Apple's attribution interface; for iOS 14+ app campaigns that use it, results come from Apple's SKAdNetwork reports, and Meta documents that each app is limited to 63 events in it `[M]`. The mechanism, in Apple's design as trade press describes it, is in section 2.6.

A [**postback**](14-glossary.md#postback) is, in plain words, the small message Apple sends to the ad network some time after an install to say "an ad of yours led to this install, and here is a coarse note about what the person did next". Precisely, it is the report SKAdNetwork delivers; its contents depend on how many people were in the same bucket (Apple's "crowd anonymity" rule, which hides details when too few people share the same bucket) `[P]`. Meta's pages read for this module do not define it.

A [**conversion value**](14-glossary.md#conversion-value) is, in plain words, the one small number the app writes into Apple's system to summarise what that person did after installing, for example "reached level 5" or "bought something". Precisely, in SKAdNetwork 4 (the fourth version of Apple's system) the fine conversion value is a 6-bit integer from 0 to 63 that the advertiser maps to events, plus a coarse value with three states (low, medium, high) `[P]`. This is different from the monetary "conversion value" metric in Ads Manager, which is the sum of the `value` sent with events `[M]`; the two are never the same thing.

[**Aggregated Event Measurement**](14-glossary.md#aggregated-event-measurement) (AEM) is, in plain words, Meta's own privacy-limited way of measuring conversions from people on iOS 14 and later (tied to the iOS 14.5 tracking prompt) who did not allow tracking. Precisely, it measures web and app events from those people; for apps it is integrated through the Facebook SDK for iOS `[M]`. An iOS 14+ campaign uses either AEM or SKAdNetwork as its attribution method, not both `[M]`. Its rules have changed over time: for web, the eight-event prioritisation is no longer required for conversion optimisation, the Aggregated Event Measurement tab was removed from Events Manager (Meta's tool for pixels, app events and data sources), and domain verification is not required for event configuration; and it now also covers app promotion campaigns, in a gradual rollout `[M]`.

A [**deep link**](14-glossary.md#deep-link) is, in plain words, a link that opens a particular screen inside your app instead of just opening the app. Precisely, Meta describes it as sending people to specific content in the app so that the first in-app landing is relevant to the ad `[M]`.

A [**deferred deep link**](14-glossary.md#deferred-deep-link) is, in plain words, a deep link for someone who has not installed the app yet: it remembers where they were going, sends them to the store, and after install and first open takes them to that screen. Precisely, deep links are for people who already have the app, deferred deep links for people who do not, and Meta uses them for install ads `[M]`.

A [**value set**](14-glossary.md#value-set) is, in plain words, a group of price bands that lets Meta see roughly how big a purchase was when it cannot see exact amounts. Precisely, it is at least four distinct purchase ranges, each with a minimum and a maximum value `[M]` (2.4).

[**AEM view-through**](14-glossary.md#aem-view-through) is, in plain words, crediting an install to an ad that someone saw but did not tap. Precisely, view-through attribution counts events within 1 day after an impression of your ad `[M]`, and a partner states Meta supports up to 1 day of view-through for install events under AEM `[P]` (2.7).

The [**App Events API**](14-glossary.md#app-events-api) is, in plain words, Meta's older programming interface that lets an app's server send in-app events to Meta, instead of the app's code doing it. Precisely, Meta's page says it is no longer recommended for new integrations `[M]` (2.1).

Six further terms are defined where they first matter:
- [**App promotion**](14-glossary.md#app-promotion) is the objective for getting people to install an app or take an in-app action.
- A [**conversion location**](14-glossary.md#conversion-location) is the place where the desired action happens.
- A [**performance goal**](14-glossary.md#performance-goal) is the outcome delivery is optimised for.
- [**App event optimisation**](14-glossary.md#app-event-optimisation) (AEO) asks Meta to find people likely to take a chosen in-app action.
- [**Value optimisation**](14-glossary.md#value-optimisation) asks Meta to find the people who will bring the most monetary value.
- An [**iOS 14+ campaign**](14-glossary.md#ios-14-campaign) is an app promotion campaign that targets people on iOS 14 or later.

## 2. Mechanics

No Ads Manager screen was observed for this topic; every Ads Manager path below comes from Meta's Help Centre text, not from a live account, so labels may differ in your account.

### 2.1 What has to exist before a campaign can optimise for installs

**What it is.** Four things must be in place: the app registered with Meta, Meta's code (or a partner's) inside the app, the app events you want measured, and, for iOS, the extra steps in 2.6.

**Why the system needs them.** Meta can show an ad and count a tap on it, but the install happens in an app store and the later actions happen in your app. The only way those outcomes reach Meta is that code inside the app reports them `[I]`. The estimated action rate that drives the auction (see [01-system-model](01-system-model.md)) is a prediction of the action the ad set is optimised for; with no reported installs or events, there is nothing to predict `[I]`. This is why Meta's own pages describe a fallback: without registration and an SDK, app promotion ads still run, but they optimise for link clicks and installs are not tracked `[M]`.

**The steps, as Meta documents them** `[M]`:
1. Create the app in the Meta developer centre and select "Run ads". The advertiser needs a Facebook profile, a Meta for Developers account and a Facebook Page for the app to be registered.
2. Implement the SDK and set up app events so installs and in-app purchases can be measured. Meta's "Get started" guide for Android or iOS has steps; completing at least the first two is required to optimise for installs, measure installs, or run traffic or engagement app ads. Pre-campaign preparation also names deep linking as a third piece (see 2.8).
3. Review which ad accounts may run app promotion in Advertising settings → Apps.
4. Verify the setup. Meta's App Ads Helper checks app setup and verifies events and deep links. You enter the app ID and submit; a full green circle next to the app name means the app is registered and available to all users; check each platform (iOS and Android) separately. Its "Test App Events" tool shows events in real time; for the catalogue events the expected names are FB_MOBILE_CONTENT_VIEW, FB_MOBILE_ADD_TO_CART and FB_MOBILE_PURCHASE, and Events Manager shows recent events.

**Ways to send app events** `[M]`: (a) through a mobile measurement partner integration; (b) through the Facebook SDK for Android or iOS (manual code, app event suggestions, or a codeless event set-up tool); (c) through the Conversions API. Meta says optimising for app events requires outcome data to reach Meta through the App Events application programming interface (API), a Meta Business Partner or the Facebook SDK, and that deep-link tracking alone does not enable optimisation. For the Conversions API in general, see [02-signals](02-signals.md).

**The App Events API.** Meta's page says the App Events API is "no longer recommended" for new integrations, that the Conversions API now supports app, web and offline events, and that development of the App Events API is discontinued while existing users may continue; no date is given `[M]`. Meta's pages disagree on whether the App Events API or the Conversions API is preferred for app-event optimisation; check the current page before choosing a route. Legacy install logging through it posts to the app's activities endpoint with the event MOBILE_APP_INSTALL, reports one install per user and must de-duplicate `[M]`. It carries a flag, `advertiser_tracking_enabled`, that says whether the person allowed ad tracking on iOS 14.5+ (0 = disabled, 1 = enabled); the app must return it so Meta can decide whether ad tracking may be used for optimisation `[M]`.

**Common mistakes.**
- Running an App Installs campaign before the SDK is in the app. Meta says no installs are tracked until the SDK is present; after implementing it, create a new App Installs campaign `[M]`.
- Assuming an app with a long history always optimises for installs: an app with no installs in the last 28 days cannot optimise an App Installs campaign for installs and is optimised for link clicks until an install happens `[M]`.
- Sending sensitive personal data in app events; Meta's Business Tools Terms forbid it `[M]`.
- Using a URL where an app ID is required; see section 4.

**Limits and privacy rules on the App Events API**

Meta no longer recommends the App Events API for new integrations; these rules matter to anyone running or inheriting it.

**Limits and privacy rules on the App Events API.**

- **Event-name cap.** An app can have at most 1,000 different event names. When the cap is reached, no new event types are logged and logging can return an invalid-parameter error `[M]`. Why this matters: every free-text event name you invent (for example one per product or per screen) uses one of the 1,000 for good, so keep names few and put variable detail in parameters `[I]`.
- **Ad-tracking opt-out.** Each event must carry `advertiser_tracking_enabled` (1 = person allows ad tracking on iOS 14.5+, 0 = not). The app must fetch the person's setting and send it so Meta can decide whether the data may be used for optimisation or conversions. An in-app opt-out must persist across app launches. For an opted-out person, Meta uses the install or conversion event for reporting only, not for optimising delivery `[M]`. Meta also says it uses partner event data for ad reporting, fraud detection and product improvement but does not use data about an opted-out individual to personalise that person's ads `[M]`. Older iOS versions (before iOS 6) default the flag to 1 `[M]`.
- **Server rules.** Before calling the API you need the advertiser ID (Android advertising ID or Apple IDFA). The app access token must stay on the server, never in the client app. Server-to-server calls must send the device's IP address in the `X-Forwarded-For` header `[M]`. Conversion events use `event=CUSTOM_APP_EVENTS`, and every individual event sets `advertiser_tracking_enabled` `[M]`.
- **Which campaigns receive the claims.** Cross-campaign app-event claims are sent unless the campaign objective is mobile app install or mobile app engagement `[M]`.
- **Install de-duplication.** Report only one install per user and de-duplicate at ID and user level. De-duplication of events uses `event_id` together with `event_name`; an inaccurate `event_id` can cause real conversions to be dropped as duplicates `[M]`.
- **Hashing and formats.** All user data must be SHA256-hashed (a one-way scrambling that turns text into a fixed code) or Meta ignores it. Normalise before hashing: phone digits only with country and area code; first name lower-case letters; gender `f` or `m` or blank; birth date digits as year, month, day; city lower-case with spaces removed; state a lower-case two-letter code; ZIP digits only; country a lower-case two-letter code. `external_id` can be any unique advertiser ID such as a loyalty or user ID `[M]`.
- **Device information (`extinfo`).** If used, all values are required, comma-separated in the indexed order; the version value is `a2` for Android and `i2` for iOS `[M]`. Mobile cookies must not be used for retargeting, and the attribution parameter that carries a mobile cookie works only for Android and iOS earlier than iOS 6 `[M]`.
- **Purchase and subscription fields.** `fb_mobile_purchase` uses item count, content type, content ID and currency, with the purchase price as the value to sum; Subscribe uses order ID and currency with the subscription price. Currency is required whenever a value to sum is sent, and must be an ISO 4217 code such as EUR, USD or JPY `[M]`. A product object inside `fb_content` needs `id` and `quantity` `[M]`. `fb_payment_info_available` is 1 for yes, 0 for no `[M]`.

Worked example of the cap: an app that logs one custom event per product page, with 1,200 products, would hit the cap after 1,000 products and fail to log the other 200 `[I]`. Logging one `ViewContent` event with the product ID as a parameter uses a single name.

**Testing events**

**Testing events.** Open Events Manager, click Data sources (left side), pick the data source by name and ID, click Test events, and for an app select the App channel; then open the app on a phone and use it so the events appear in the Test events tab `[M]`.  The tool checks that app and browser events are configured and received correctly `[M]`. See 2.12 for how long test data stays and what clearing it does.

**Event slots and priority IDs**

**Event slots and priority IDs.** Up to 63 individual or bundled app conversion events can be configured, each defined by a priority ID from 1 to 63; the cap is 8 events per domain on the web side `[M]`. A value set (2.4) consumes at least four of the 63 slots. A purchase event with five value ranges counts as five events, not six, because the purchase event itself is not counted `[M]`. The worked example in 2.4 (10 events + 5 ranges = 15 slots) matches this rule.

**Catalogue ("product media") ads in apps**

**Catalogue ("product media") ads in apps.** Ads that show products need: a catalogue in Commerce Manager (inside a business portfolio) holding the products to advertise; a Meta pixel on the website with the required events; and, for a mobile app, the Meta SDK with the required app events. The pixel or SDK must be connected to the catalogue `[M]`. Three app events are required: view a product, add to basket, purchase. Their SDK names are `FBSDKAppEventNameViewedContent`, `FBSDKAppEventNameAddedToCart`, `FBSDKAppEventNamePurchased` on iOS and `EVENT_NAME_VIEWED_CONTENT`, `EVENT_NAME_ADDED_TO_CART`, `EVENT_NAME_PURCHASED` on Android `[M]`. The `FB_MOBILE_*` names used by the testing tool are listed in the steps above; the two sets are the code constants versus the event names the tool displays `[I]`. If you use a measurement partner, it must pass these events on to Meta `[M]`.

If registration, SDK or ad-account connection requirements are not met, the ad optimises for link clicks and the install metric shows zero results `[M]` (the same fallback as in the common mistakes above).

Sources: F1–F25; F26; F449–F451, F469–F472, F474–F478, F480–F484, F486–F488, F490, F491, F495–F497, F541, F542, F571, F617–F641, F681

### 2.2 The App promotion objective: objective, conversion location, performance goal

**What it is.** App promotion is the objective for getting people on mobile devices to install an app or take a specific in-app action; the older "App installs" objective maps to it with no changes `[M]`. In Ads Manager the settings are three separate choices: the campaign **objective** (overall result), the **conversion location** (where the action happens) and the **performance goal** (the outcome delivery is optimised for) `[M]`. The Help Centre article that lists the performance goals for App promotion was not read for this knowledge base, so the full current list of goals, and the conditions on each, is not recorded here (see section 5). What the sources do establish is below.

**Which objectives can serve an app** `[M]`. Meta's pages list app promotion, traffic, engagement, sales and leads as objectives that app ads can use. The split in practice:
- To **find new users**, use the app promotion objective (the person downloads from the preferred store).
- To **re-engage people who already have the app**, use traffic, engagement, leads or sales with "App" as the conversion location, targeting people who installed the app or a custom audience built from app activity (2.9).

**Placements.** App promotion ads run across Facebook, Messenger, Instagram and Audience Network (Meta's network of partner apps and sites) `[M]`. App ads also became available on Threads on 17 February 2026 `[M]`. For Sales, Leads and App promotion campaigns, the manual placement option has been removed from ad sets in a rollout (no date on Meta's page), while Awareness, Traffic and Engagement keep it `[M]`. A 5% "soft opt-out" that lets Sales and Leads campaigns spend up to 5% of budget on excluded placements (API v24.0, 8 October 2025) is stated only for Sales and Leads; whether it applies to App promotion is not stated `[M]`.

**API names.** The legacy objectives APP_INSTALLS, LINK_CLICKS and CONVERSIONS are still named in the App Ads developer page; the newer name is OUTCOME_APP_PROMOTION `[M]`. From v21.0 (2 October 2024) new campaigns, ad sets and ads cannot use non-"outcome-based" objectives; existing campaigns keep running `[M]`. App ads need a `promoted_object` on the ad set (which names the app), `user_os` in the mobile targeting and mobile device platforms `[M]`.

**Billing.** Install optimisation and app event optimisation are both charged per impression `[M]`. Cost Per Action billing is not available for SKAdNetwork campaigns `[M]`.

**Targeting forced by the objective.** From API v19.0 (rules from 23 January 2024; all versions from 22 April 2024), conversion, value, app install and app event optimisations are forced into Advantage detailed targeting (Meta's broader audience expansion for that optimisation) with no opt-out: the API sets `targeting_as_signal` automatically for them `[M]`. In plain words, interests and similar choices you enter act as suggestions, not limits `[I]`; the audience model is in [05-audiences](05-audiences.md). New ad sets created through the API default to Advantage+ audience from v23.0 (29 May 2025), with opt-out `[M]`.

**Performance goals and their conditions.** A Meta page states the goals are app events, app installs, value of conversions (in-app purchases, or in-app ad impressions on Android only) and link clicks `[M]` ([source](https://www.facebook.com/business/help/355670007911605)). Another states that Advantage+ app campaigns offer four goals with targeting conditions and primary KPIs: installs (broad targeting), link clicks, app events and value of conversions (any targeting) `[M]` ([source](https://www.facebook.com/business/help/675259936395308)).

**Decision it drives.** Which objective you pick decides whether Meta looks for strangers (app promotion) or people who already have the app (traffic, engagement, sales, leads with the app conversion location).

**Common mistake.** Treating "App promotion" and "iOS 14+ campaign" as two campaign types. The second is the same objective aimed at a group of people, with extra rules (2.6).

Sources: F27–F34; F35, F36; F37–F42; F43–F46.

### 2.3 Advantage+ app campaigns and what remains manual

**What it is.** In Ads Manager, choosing the sales, app promotion or leads objective shows the Advantage+ set-up; manual features remain available, and Meta advises the broadest settings when Advantage+ is off `[M]`. Meta's own description is that Advantage+ app campaigns are designed to maximise app promotion performance with less effort: they deliver creative variations to relevant audiences and placements, optimise across creative, audience and optimisation type, and sustain performance as budget grows `[M]`. That is Meta's claim; no independent test of it is in the sources (section 3). The developer page's technical wording is that machine learning drives the app results the advertiser values, while the only dynamic element is the creative `[M]`. An AI-assistant answer that the aim is simply to maximise installs conflicts with that page `[A]`.

**What makes a campaign "Advantage+".** A Sales, Leads or App promotion campaign is labelled Advantage+ when three automations are on together: Advantage+ campaign budget, Advantage+ audience and Advantage+ placements; turning any one off removes the label and the campaign continues as a manual campaign `[M]`.

**The retirement of the older campaign type.** The name "Advantage+ app campaign" (formerly Automated App Ads) described a separate campaign type. Meta retired it in stages `[M]`:

| Date | What changed |
|---|---|
| 29 May 2025 | Streamlined creation flow begins |
| 8 October 2025 (API v24.0) | Creating, duplicating or updating legacy Advantage+ shopping and app campaigns is blocked on that API version |
| 18 February 2026 (API v25.0) | Creating them is an error; applied to all API versions from 19 May 2026 |
| 29 July 2026 (API v26.0) | Edits and migration of remaining legacy campaigns blocked; those that still use the existing-customer budget cap are paused |

Whether other legacy campaigns were paused is not stated. The developer pages that describe "one ad set per Advantage+ app campaign" and "one fixed optimisation choice" were written about the older type or the iOS 14.5+ rules; the sources do not say whether they still describe the unified Advantage+ campaign (section 5).

**What stays manual for iOS 14.5+.** For iOS 14.5+ app promotion, Meta's Help Centre says manual set-up is not supported and only the Advantage+ set-up is available `[M]`. Each iOS 14.5+ campaign has one optimisation type `[M]`. Practitioner advice to "start manual" therefore predates this, or concerns Android or lower spend (section 3).

**Budget and ad schedule.** Ad scheduling through the API (start and end times on ads) became available for Manual sales, Manual app and Advantage+ app campaigns on 24 June 2024 `[M]`. Meta's consolidation guidance for iOS 14+ campaigns is a list of Help Centre headings (use Advantage+ app campaign ads, use the Advantage+ campaign budget, identify top-performing combinations, group campaigns and ad sets, use the existing product catalogue, avoid audience overlap, test creative on other campaigns, use placement asset customisation, work with Meta business partners, understand delivery statuses); only the titles were read `[M]`. The reasoning behind consolidation, that fewer ad sets each need fewer results to learn, is in [01-system-model](01-system-model.md) and [03-campaign-structure](03-campaign-structure.md).

**Reporting.** Creative-level results for Advantage+ app campaigns: choose the app's ad account, select the campaign, open the Ads tab, then set columns (a preset or Customise columns); saved column sets can be saved as custom reports `[M]`.

**Decision it drives.** For iOS 14.5+ there is no decision between manual and Advantage+ to make; elsewhere the choice is yours and the only comparisons available are practitioner reports (section 3).

**Threads app ads: API rules**

**Threads app ads: API rules.**

1. In the ad set, include both `instagram` and `threads` under `publisher_platforms` and use the `threads_stream` placement. The Instagram stream placement must also be selected `[M]`.
2. In the creative's `object_story_spec`, include both `instagram_user_id` and `threads_user_id` `[M]`.
3. A successful creation request returns the new ad creative ID `[M]`.

What is supported: mobile app install and app engagement ads; not desktop app install ads. Playable app ads (interactive demo ads) are not supported on Threads and are shown as video ads instead `[M]`. Decision it drives: if your app campaign includes a playable creative, expect its Threads delivery to be video, so make sure the video version is a good ad on its own `[I]`.

Sources: F47–F50, F32, F33, F51; F52; F53–F57; F501–F505, F616

### 2.4 Optimising for installs, app events or value

**Three depths.** Meta offers a ladder. Each rung asks for a rarer outcome and needs more data `[I]`.

| Performance goal | What Meta says it does | Meta's stated position |
|---|---|---|
| Link clicks | Finds people likely to tap | "Not recommended"; a fallback for small advertisers without the SDK `[M]` |
| App installs | Finds people likely to install | Recommended when the aim is the most people at the lowest cost per new install `[M]` |
| App events | Shows install ads to people likely to take a chosen in-app action, so it also acquires users who may perform that event `[M]` | Meta's claim: can raise installs and in-app actions in one campaign `[M]` |
| Value (maximise value of conversions) | Finds people likely to bring the most purchase value `[M]` | Eligibility rules below |

**Why deeper goals behave differently.** The system predicts the probability of the action the ad set is optimised for and then delivers to people for whom that probability is high (see [01-system-model](01-system-model.md)). Ask for installs and it finds likely installers; ask for purchases and it finds likely purchasers. Those groups overlap but are not the same `[I]`. This is also why Meta advises, when an ad set cannot reach enough of the intended event, optimising for a more frequent event, and why practitioners report that this can lower the quality of what is delivered (section 3); the cause is that the system finds people likely to do the event you ask for, not the one you want `[I]`.

#### App events (AEO)

- **Where it is set.** In Ads Manager, under Optimization for Ad Delivery choose "App Events", then pick an event from the App Events list; the same optimisation is available through the API `[M]`.
- **Requirements** `[M]`: the Facebook SDK installed or an MMP connected; standard or custom app events set up; the app eligible for AEM or SKAdNetwork. With SDK v8.0+ on iOS, no extra SDK requirement applies to iOS 14+ campaigns that use AEM. Use SDK v8.0 or above for AEO. Meta recommends sending all conversion events when running app event optimisation.
- **Standard events Meta lists as optimisable** (15 in the developer table; the Help Centre says 14, which is likely out of date): Achieve Level, Add Payment Info, Add to Cart, Add to Wishlist, Complete Registration, Content View, Initiate Checkout, Purchase, Rate, Search, Spend Credits, Start Trial, Subscribe, Tutorial Completion, Unlocked Achievement. Other standard events are not supported `[M]`. Meta's API enum also lists LEAD as an event type, but LEAD is not in the Ads Manager list; it is unverified for app event optimisation `[M]`.
- **Custom events** can be optimised; if a custom event matches a standard one, Meta recommends optimising for the custom event. They cannot be optimised for value because they carry no value parameter `[M]`. A Meta page states the original App installs objective maps to App promotion with no changes `[M]` ([source](https://www.facebook.com/business/help/1438417719786914)), and another states custom events are usable for app promotion or sales objectives `[M]` ([source](https://en-gb.facebook.com/business/help/235457266642587)).
- **Required parameters** `[M]`: for Purchase, currency and value; for Advantage+ catalog ads, content IDs, content type and contents; for Add to Cart, Initiate Checkout and Search, value, currency and content IDs are recommended.
- **API form** `[M]`: `optimization_goal` OFFSITE_CONVERSIONS, `billing_event` IMPRESSIONS, `promoted_object` carrying `custom_event_type` (one event at a time); for a custom event, type OTHER plus `custom_event_str` with the event name. `bid_amount` is what you pay for a user to install and perform the event at least once.

#### Value optimisation

**What it is.** Asking Meta to find people who will bring the most total purchase value, not the most purchases.

**Why the system behaves this way.** The system weighs each person's predicted probability of purchasing by the value the purchase would carry, so one predicted large purchase can outrank several predicted small ones `[I]`. Meta's example, as relayed by trade press: 10 purchases of USD 9.99 are favoured over 15 purchases of USD 1.99 `[P]` (section 3.1). The arithmetic: 10 × 9.99 = USD 99.90 against 15 × 1.99 = USD 29.85 `[I]`.

**Eligibility, as recorded from Meta's Help Centre** `[M]`:
- A purchase event that sends a value and currency; or, for ad-monetised apps, ad revenue sent to the AdImpression event (through the Facebook SDK, the Conversions API for app events or an MMP, without aggregating or filtering the revenue).
- At least 15 in-app purchases with values in the last 7 days, or at least 15 in-app ad impressions with at least 2 distinct values in the last 28 days.
- In Ads Manager the choices are In-app purchase (iOS and Android) or In-app ad impression (Android; the page showed iOS as open beta).
- Through the API, value optimisation for apps is limited to partners and allow-listed advertisers; others contact their Meta representative.

**Eligibility by event type**

**Eligibility numbers by event type.**

| Goal | Minimum, as Meta states | Window |
|---|---|---|
| Website conversions (standard and custom events), value optimisation | At least 100 conversion events with at least 5 distinct values (recommended) | Past 14 days |
| Website conversions, predicted lifetime value (pLTV) | At least 100 conversion events per week with at least 5 distinct values | Past 28 days |
| In-app purchase value | At least 15 in-app purchases with values | Last 7 days |
| In-app ad impression value | At least 15 impressions with at least 2 distinct values | Last 28 days |
`[M]`. pLTV has its own separate requirements. App events must be configured in Events Manager with maximise value turned on, and the conversion event must send both value and currency `[M]`. After the requirements are met, it can take a few weeks before the maximise-value goal can be selected `[M]`. An active integration is required: Conversions API, Meta pixel, Facebook SDK or a mobile measurement partner `[M]`. Reported conversions in Ads Manager may look as if they meet the thresholds before the system has enough usable data, because events with partial or missing data may not count `[M]`. To keep optimising for value on iOS 14.5+ people, switch it on in the SKAdNetwork event configuration `[M]`.

**Pages disagree on three points; each version is given below and should be checked in a live account.**
- *Attribution windows.* The API page says 1-day or 7-day click. The Help Centre says 1-day, 7-day and 28-day click, with 28-day for in-app purchases only and used for return on ad spend (ROAS) from day 14 `[M]`.
- *Signal source.* One page says the app SDK must send purchase events with values; another says the Conversions API (with the Meta pixel) is required for value signals. A later Meta page settles it: value optimisation needs an active integration (Conversions API, Meta pixel, Facebook SDK or a mobile measurement partner) plus a conversion event that sends value and currency `[M]` ([source](https://en-gb.facebook.com/business/help/571188993373447)).
- *Other optimisations* (predicted lifetime value, profit) need set-up periods of about two weeks and one week respectively `[M]`.

**Value sets.** A value set is a group of purchase-value ranges. It needs at least four distinct ranges (for example GBP 10–15, 15–20, 20–25, 25–30), and a purchase event with five ranges counts as five events against the limit `[M]`. For SKAdNetwork, "maximise value" is switched on in Events Manager after an integration sends purchase events with values, and Meta sets value sets automatically unless customised, using at least four event slots `[M]`. For AEM, no maximise-value toggle and no value set is needed in Events Manager; value campaigns are created in Ads Manager and ROAS appears in the reporting table `[M]`.

**Value sets, completed.** The rules in full:

| Rule | Value |
|---|---|
| Minimum ranges | 4 distinct ranges; custom value sets need at least 4 ranges per event, event bundle and currency |
| Shape | Consecutive and not overlapping |
| Web events | Range count can be adjusted from 4 up to 8 per event; the ranges themselves cannot be customised |
| App events | Ranges can be customised, but only if the SKAdNetwork app event configuration is customised; otherwise they are set automatically |
| Slots | Each range uses one event slot; a value set takes at least four of the 63 priority IDs |
| Where available | Website purchase events prioritised in the AEM configuration; app purchase events prioritised in the SKAdNetwork configuration; value sets need not be enabled for app events sent through AEM |
| Reuse | The same range can be used across purchase events or bundles, but then falls in different value sets |
`[M]` for all rows. More ranges may make measurement more precise `[M]`, at the cost of slots `[I]`.

**Why this affects ROAS reporting.** If value optimisation is off, Meta may be unable to report return on ad spend (ROAS) for people who may not have given App Tracking Transparency (ATT) permission; if it is on, Meta may be able to report ROAS for events on all iOS 14 devices `[M]`. Using maximise value of conversions for an event outside the iOS 14.5 priorities, without turning it on, may stop reaching people who did not give ATT permission `[M]`. For SKAdNetwork, the steps are: turn maximise value on in Events Manager, enable a value set per purchase event to maximise, and also turn it on in the app event configuration for SKAdNetwork; events sent through AEM do not need it `[M]`. It needs at least four value ranges and an eligible integration so Meta has data to set a value set; results then show in the ROAS column `[M]`.

Worked example: a purchase event with five ranges plus three other bundled events uses 5 + 3 = 8 of 63 slots `[I]`.

**Worked example: event slots.** Suppose an iOS app configures 10 standard events plus a Purchase event with five value ranges under SKAdNetwork. Slots used: 10 + 5 = 15 of 63, leaving 48 `[I]` (the 63 limit and the counting rule are Meta's).

**Value rules.** Meta has a separate "value rules" feature; the Meta page was not read for app campaigns, and what is known about it for apps is practitioner-only (section 3, section 5). For general value rules see [04-bidding-budget](04-bidding-budget.md).

#### Bid strategies for app campaigns

Meta's general bid strategies are in [04-bidding-budget](04-bidding-budget.md). App-specific statements `[M]`: for iOS 14+ campaigns, use lowest cost (highest volume) with an optional bid cap; if a cost cap (cost per result goal) is used, schedule ad sets for at least three days. The target-cost strategy is not available for SKAdNetwork campaigns with Campaign Budget Optimization, nor for SKAdNetwork ad sets. General starting values from the bidding module: a cost per result goal 10–20% above the average cost per result of the last 30 days; a ROAS goal 10–20% below the average ROAS `[M]`. Worked example: if your average cost per install over the last 30 days was USD 2.00, a starting goal is USD 2.20–2.40; if your average ROAS was 1.5, a starting ROAS goal is 1.20–1.35 `[I]`.

#### Learning and volume arithmetic

Meta's general statement is that an ad set usually leaves the learning phase after about 50 results in the week after its last significant edit, and shows "Learning" in the Delivery column during that period `[M]` ([01-system-model](01-system-model.md)). No Meta page read for this topic states a separate app threshold; the figure is shared by practitioners for app campaigns (section 3). Meta's formula for how many ad sets a budget supports is weekly budget ÷ (cost per result × 50) `[M]`.

**Worked example.** An app's cost per install is USD 2 and the weekly budget is USD 1,400 (USD 200 a day): 1,400 ÷ (2 × 50) = 14 ad sets could each reach 50 installs in a week. Optimise for purchases at USD 40 each with the same budget: 1,400 ÷ (40 × 50) = 0.7, so even one ad set cannot reach 50 purchases a week `[I]`. One ad set at USD 40 per purchase needs about 7.14 × 40 ≈ USD 286 a day `[I]`. The practical consequence is that rarer events need either bigger budgets, fewer ad sets, or a more frequent event; the choice of a more frequent event has a cost, described in section 3.

**Common mistakes.** Optimising for a rare event with a small budget and then splitting it across several ad sets; sending value-less purchase events to a value goal; expecting 28-day windows on events that do not support them.

**Where the numbers come from, and the 30-day endpoint**

**Where the numbers come from, and the 30-day endpoint.** The attribution endpoint (the server interface that returns installs and conversions) returns results based on ad clicks within 30 days `[M]`. Ads Manager reports use a 1-day view through 28-day click model, so figures can differ between the two `[M]`. Setting `consider_views=TRUE` returns view-through attribution for installs within 1 day of an impression `[M]`. For iOS 14+ install campaigns using Meta's attribution, reporting uses 1-day or 7-day click, depending on the setting `[M]`. Installs are attributed only if the app is registered with Meta and connected to the ad account `[M]`.

Sources: F58, F1, F59–F72, F6, F73–F75, F7, F76–F89; F35; F90; F452, F453, F458, F489, F510–F525, F528–F535, F543, F546, F554, F605, F686–F692, F695, F696

### 2.5 Why iOS is different

**What happened.** Apple's privacy policy prohibits certain data collection and sharing unless a person allows it through the ATT prompt `[M]`. For Meta's tools this means Meta Pixel, Conversions API and Facebook SDK for iOS (and the App Events API) needed set-up changes for iOS 14.5+ people `[M]`; Meta's own 2021 announcement of these changes is listed in section 4. Changes apply to people on iOS 14+; they do not apply to Android users or to iOS 13.7 or earlier `[M]`.

**The consequence for a campaign.** Meta can no longer reliably link, for people who declined tracking, an ad view or tap to an install or later in-app action. Two measurement methods exist, and each iOS 14+ campaign uses one `[M]`: Apple's SKAdNetwork or Meta's Aggregated Event Measurement. The API field `campaign_attribution` takes the values `SKADNETWORK` or `AEM`.

**AdAttributionKit.** No Meta page read for this module mentions Apple's AdAttributionKit, Apple's newer attribution framework. Whether, when and how Meta supports it is not stated in any Meta page read for this module; section 5.

**What the pages now say**

**What the pages now say.**

- For website conversion campaigns aimed at iOS 14.5 or later, no setup steps are needed to use AEM. Older advice to configure AEM to keep iOS delivery is outdated `[M]`. This module is about apps; if you read older guides for a mixed web-and-app business, this changes the web half.
- As more devices update to iOS 14 or later, audiences built from app activity, and website and app connections, may shrink. Suggested alternatives: a broad inclusion audience or targeting expansion. Creating an iOS 14+ campaign may require changes to ad accounts, campaigns and ad sets `[M]`.
- `advertiser_tracking_enabled`: the rules are in 2.1. Meta's developer page on the flag adds that an opted-in iOS 14.5+ event should carry it, true when ATT permission is granted and false when not, and that Meta may restrict use of events without it `[M]` ([source](https://developers.facebook.com/documentation/app-events/guides/advertising-tracking-enabled.md)).
- AdAttributionKit (Apple's newer attribution framework): Meta's support is still not stated in any page read (above). One vendor (Singular, March 2026) says there is no meaningful production adoption of Apple's AdAttributionKit yet, and that SKAdNetwork 4 is still the main Apple attribution framework for most advertisers and networks `[P]`.

Sources: F91–F95; F541, F543–F546, F567, F693, F694, F739

### 2.6 SKAdNetwork, explained from zero

**Meta's side** `[M]`:
- iOS 14 App Ads can only be created on ad sets under SKAN campaigns; `promoted_object` is mandatory; the ad account needs permission to advertise the app; the app must run at least Meta Business SDK v8.0 (and an MMP SDK, if used, must also be updated).
- An optimisation event must be added to the SKAN event configuration in Events Manager before it can be selected in Ads Manager. The SKAdNetwork API limits each app to 63 events; configure app events in Events Manager to use SKAN for app event optimisation, value optimisation and installs with app events.
- Restrictions: an app already promoted in one ad account cannot be promoted by an SKAN campaign in another ad account; once a SKAN campaign is live its promoted object and SKAN flag cannot be edited; the buying type must be auction; reservation buying is unavailable; Cost Per Action billing is not available; billing event and optimisation goal cannot both be APP_INSTALLS.
- For iOS 14+ campaigns, `user_os` must include at least iOS 14; an invalid value stops the ad set being created; with the default targeting string, delivery is filtered to iOS 14+ eligible devices. Bundle ID, iPhone Store ID and iPad Store ID cannot be changed while one or more iOS 14+ campaigns are running.
- Reporting: iOS 14 campaign results can only be queried with the default or the unified attribution setting, because they rely on SKAN attribution logic. Non-inline conversion metrics (installs, purchases) cannot be aggregated across iOS 14 and non-iOS 14 campaigns; the query returns no data; inline metrics (impressions, link clicks, video views) can still be aggregated.

**How many iOS 14+ campaigns.** Meta's pages give two figures, neither dated. The developer SKAdNetwork page: 9 SKAN campaigns per Meta App ID (across up to 9 ad accounts), each with up to 5 ad sets for iOS 14+ users. The Help Centre: up to 24 campaigns per app for iOS 14.5+ campaigns `[M]`. The lower figure is probably the older SKAdNetwork-era limit `[I]`, but no page says so. A figure for AEM campaigns that is not a SKAdNetwork limit is not published in the sources (section 5).

**Apple's mechanism, from the trade press and measurement-partner descriptions that the sources contain.** Meta's pages read for this module do not describe it; the following is Apple's design as described by third parties, and is tagged accordingly `[P]`:
1. A person sees or taps an ad. The decision on which ad network gets credit is made on the device, not on a server. Up to six impressions are considered per conversion; a click beats a view, then recency decides. Click-through installs have a 30-day window; view-through installs 24 hours. From SKAdNetwork 3, up to five losing networks receive a postback with a flag saying they did not win.
2. After the install, the app updates one number, the **fine conversion value**, an integer from 0 to 63 (6 bits; 2⁶ = 64 states `[I]`) that the advertiser has mapped to what happened. SKAdNetwork 4 adds a **coarse value** with three states (low, medium, high).
3. SKAdNetwork 4 has three conversion windows (days 0–2, 3–7 and 8–35 after first launch). Only the first window can carry a fine value. Each window ends with a postback delivered after a random delay: 24–48 hours for the first window and 24–144 hours for the others. In days: the later postbacks can arrive 1 to 6 days after a window ends `[I]` (the source states the delay range, not what it is counted from).
4. What a postback contains depends on **crowd anonymity** tiers 0–3. Tier 3 carries the full source identifier, fine value, source app ID and, where the country's crowd is large enough, a country code. Tier 2 drops the country code and source app ID. Tier 1 gives two digits of the source identifier and the coarse value. Tier 0 gives two digits and no conversion value, and no second or third postback.
5. The ad network, here Meta, receives the postbacks and reports them, for the campaign, in aggregate.

**Illustration of a conversion-value map** (invented numbers, to show how six bits are used `[I]`). An app with a subscription could use value 0 for "installed only", 1–10 for "completed onboarding step n", 11–20 for "started a trial on day n" and 21–63 for "bought, banded by purchase size". The advertiser decides the map; the fine value can be set to a higher number only while its window is open.

**What this means for what you can see.**
- Results arrive late and coarse. Meta's SKAdNetwork reporting page states delays of at least 24 hours (below) `[M]`; Apple's randomised delays (above) are described by third parties and are not Meta's `[P]`.
- Results are aggregated at campaign level and thresholded by crowd size; small advertisers, tightly targeted campaigns and small markets fall into the lower tiers more often (section 3).
- Meta's page implies that SKAN campaigns carry conversion metrics (installs, purchases) that cannot be mixed with other campaigns' (above); a Meta page lists delivery information for SKAN campaigns (reach, impressions, clicks and spend) and no results figure `[M]` ([source](https://www.facebook.com/business/help/1153577308409919)), and an AI answer said they show only those four `[A]`. What a live account shows is not known (section 5).

**What Meta says about SKAdNetwork reporting**

**What Meta says about SKAdNetwork reporting.**

| Topic | What Meta says | Tag |
|---|---|---|
| Delay | Reporting has delays of at least 24 hours | `[M]` |
| Dating of results | Results are dated by when they reach Meta, not when they occurred | `[M]` |
| Level | Apple reports to Meta aggregated at campaign level; statistical modelling may be used to estimate results at ad set and ad level | `[M]` |
| Modelling limits | Modelling is not used when the campaign has only a single ad or ad set; creative-level reporting is not supported when an ad has more than one creative element | `[M]` |
| Attribution windows | SKAdNetwork does not support 1-day, 7-day or 28-day click or view windows, so results use the SKAdNetwork window | `[M]` |
| Version 4.0 | Meta is rolling out SKAdNetwork 4.0 gradually, so some accounts may not have it | `[M]` |
| A/B tests under 4.0 | Only at campaign level, not ad set or ad level | `[M]` |
| Postbacks in Ads Manager | Only the first 4.0 postback, which carries a fine conversion value, is included. The first postback with a coarse value, and the second and third postbacks, are not | `[M]` |
| Postbacks in the Insights API | Events received in the second and third postback windows are reported as coarse conversion values in Meta's Ads Insights API | `[M]` |
| What it does not touch | Reporting for Android and iOS 13 and below does not depend on SKAdNetwork data; limits do not apply to impressions and link clicks or to AEM campaigns. Limits do apply to installs and other app events for iOS 14+ SKAdNetwork campaigns | `[M]` |

The two postback rows can look contradictory. They concern different surfaces: Ads Manager excludes the second and third postbacks, while the Insights API (the reporting interface for scripts) reports those windows as coarse values ([source](https://www.facebook.com/business/help/584603712214119)). The pages do not explain further, so check both surfaces in your account `[I]`. What the reader should do differently: do not judge a SKAdNetwork 4.0 campaign's later-stage events in Ads Manager (only first-window fine values appear there), and give results at least a day before reading them. The advice above not to judge a campaign on its first two days stands, now with a Meta-stated floor of 24 hours `[I]`.

**Set-up and slots.** To use SKAdNetwork for iOS 14+ app promotion, prepare the app setup first, then configure SKAdNetwork in Meta Events Manager `[M]`. Each value range uses one event slot, so turning on value optimisation uses at least four `[M]`. Value set ranges are set automatically unless the SKAdNetwork app event configuration is customised `[M]`. The conversion event must send both a value and a currency `[M]`. Under SKAdNetwork the attribution setting for iOS 14+ install campaigns is reported as From Apple's SKAdNetwork `[M]`. Value sets are available for app purchase events prioritised in the SKAdNetwork configuration `[M]`.

**Campaign ID limit.** A Meta AI answer says the figure of 9 is Apple's SKAdNetwork campaign ID limit per app, separate from Meta's Ads Manager limit `[A]`; this section already gives Meta's developer-page figure of 9 SKAdNetwork campaigns per app ID, and the new answer is explanation, not confirmation.

**Common mistakes.** Judging a SKAN campaign on its first two days; changing the conversion-value map or promoted object mid-flight; defining the same event name differently in SKAN and AEM, which makes the two sets of numbers differ `[A]` (a Meta AI answer; consistent with the idea that definitions must match but not confirmed by a Meta page).

Sources: F96–F107, F91, F108–F111, F75, F112–F114, F92–F95, F115, F48, F49, F116, F117; F118–F123; F459–F461, F493, F494, F548–F562, F578, F698, F699

### 2.7 Aggregated Event Measurement for apps

**What it is.** Meta's own protocol for measuring events from iOS 14.5+ people who opted out of app tracking; it is integrated through the Facebook SDK for iOS `[M]`. For app campaigns, choosing AEM on an iOS 14+ app promotion campaign gives 7-day click attribution settings and delivery to Audience Network `[M]`.

**Set-up** `[M]`: build the development environment through Step 5 of Get Started – iOS; support iOS Universal Links; then connect the App Delegate and Scene Delegate. For Facebook SDK iOS v14.0.0 and later, the app calls the SDK from its continue-user-activity method; with custom URLs, pass the deep link URL to the SDK even on a cold start. Add the events to track by following Get Started – iOS from Step 7 onward. Deep links must be verified for AEM, and an app's iOS Universal Link set-up also enables AEM.

**Event limit.** For apps the documented limit is 63 events per app under AEM; value-set ranges count as events `[M]`. The eight-per-domain figure on some pages is a web requirement that Meta no longer requires for web conversion optimisation, and the same figure on older pages is out of date for apps `[I]`.

**Value optimisation under AEM.** See 2.4.

**Custom events under AEM.** An AI answer says AEM does not support custom event optimisation `[A]`; no Meta page read restricts custom-event optimisation to SKAdNetwork or to any measurement method `[M]`.

**Speed.** No Meta page read states how quickly AEM data appears in Ads Manager; AI answers say it is near real-time and faster than SKAN `[A]`. For the separate, newer on-device web setting see [02-signals](02-signals.md).

**Campaign types, attribution choice and reporting**

**Campaign types, attribution choice and reporting.**

- For iOS 14+ app promotion campaigns the attribution method is either AEM or Apple's SKAdNetwork `[M]`. If Meta finds the app eligible for AEM, AEM appears as the default option when creating campaigns (a vendor's description of Meta's flow) `[P]`.
- For iOS 14+ app **re-engagement** campaigns (ads to people who already have the app) using AEM, reporting uses 1-day attribution `[M]`. The first setup step is to check whether the app is eligible for AEM; an eligible app can run iOS 14+ re-engagement and app promotion campaigns `[M]`. Reporting for these campaigns can differ from other campaign types, and some campaign types do not offer every attribution setting `[M]`. SKAdNetwork's limitations do not apply to AEM campaigns `[M]`.
- Partner descriptions of coverage `[P]`: mobile app install campaigns on the app promotion objective are included; mobile app engagement campaigns are covered only when the destination is a mobile app (sales with catalogue on or off, leads and engagement), and need deep linking configured in the app.
- What Meta uses data for: reporting, fraud detection and product improvement, not personalising ads for opted-out individuals `[M]`.

**Engaged views, from 4 November 2026**

**Engaged views, from 4 November 2026.** Meta began labelling previously unlabelled view-through claims as **engaged views** on 4 November 2026 for iOS app installs measured through AEM, expecting to finish by the end of November 2026 `[P]`. The partner's definition: a video view of at least five seconds followed by an app conversion with no click `[P]`. Meta does not expect the relabelling to change Ads Manager reporting `[P]`. A shift from "view-through" to "engaged view" in reports does not by itself mean more or fewer conversions, and an engaged view is not a click `[P]`. How it relates to module 10: [10 — Measurement](10-measurement.md) records that "engage-through" (1 day, a video played for 5 seconds or an interaction with no link click) replaced the name "engaged-view" from March 2026. The 4 November relabelling is a separate step reported only by a partner for app installs; the pages read do not say whether it uses the same rule as the engage-through definition `[I]`. What the reader should do: when an iOS install report moves some results from view-through to engaged view, do not treat it as a performance change. Check totals first.

**Set-up with a measurement partner (vendor guidance)**

**Set-up with a measurement partner (vendor guidance).**

- Meta must enable AEM on its side for the account before AEM can be activated in the partner's dashboard; enable it in Meta first or event data shows Ineligible `[P]`.
- Setting install and post-install events to the same preferred connection method in Meta (for example MMP) can improve AEM eligibility `[P]`.
- Allow up to 24 hours for event configuration changes to propagate, and 24 to 48 hours after the first AEM campaign for meaningful data `[P]`.
- Selecting AEM when creating a campaign is not required for the partner Singular to show AEM reporting `[P]`.
- On speed (see Speed above), a vendor says AEM reporting is significantly faster than SKAdNetwork's 24 to 72 hour delay, with no test data `[P]`; Meta's own SKAdNetwork page says delays of at least 24 hours (2.6).

**Common mistakes.** Not testing deep link verification; treating AEM and SKAN as complementary in one campaign (a campaign uses one); relying on the old eight-event limit when configuring.

Sources: F124, F125, F74, F111, F126, F117, F127–F129, F84, F88; F455, F463–F466, F571–F583, F585–F590

### 2.8 Measurement partners, and why numbers differ

**What Meta says** `[M]`: measure with a Meta Business Partner (MMP). It uses click- and impression-level data with timestamps. Deep links alone are not a measurement tool: Meta says not to use them to measure app ads because they do not attribute installs or app events accurately, cover only seven days of data, count clicks only (so view-then-install is lost) and cannot attribute cross-device installs, which an MMP can. MMP reports can differ from Ads Manager, typically because each app event uses a different attribution window; work with the MMP to find the cause. Meta also states that its attribution window is generally larger than most MMPs', which can explain higher install counts in Ads Manager `[M]`; the structural reasons practitioners give are in section 3.

**Why they must differ** `[I]`, using only facts above: Meta reports with its own attribution setting (see [10-measurement](10-measurement.md)), an MMP applies its own window and winner-takes-credit rules, and Apple's SKAN adds delay and thresholding. Three different rule sets applied to the same installs cannot be expected to give the same count.

**Changes to Meta's reporting API (Insights API) that affect reporting scripts** `[M]`: from 12 January 2026 the 7-day view and 28-day view windows return no data in Ads Insights (announced 13 October 2025); this is a change to API reporting, not to the attribution setting itself. Most "unique" action metrics were removed on 30 October 2024. From 6 August 2026 impression-device breakdowns and frequency breakdowns require enablement per ad account (announced 8 May 2026).

**Duplicate events when both Meta's SDK and an MMP send events.** The practitioner check for duplicate events when both send is in section 3.

**Attribution models and settings**

**Attribution models and settings.**

- Meta currently supports standard and incremental attribution models when creating an ad set; attribution settings can be chosen only with the standard model; not all settings are available for every campaign type `[M]`. Some campaign types do not offer every setting for iOS 14.5+ ads `[M]`.
- Click-through attribution counts events within 1 or 7 days after a link click; engage-through counts events within 1 day after a non-link click action, and for video also a play of 5 seconds (97% if the video is shorter than 5 seconds); view-through counts events within 1 day after an impression `[M]`. Custom attribution lets you share granular data from an external analytics tool with Meta `[M]`.
- App results can be measured in Ads Manager or with an MMP. Results, Reach and Cost are available for every app ad; the app-specific metrics depend on app category, objective and optimisation settings, and are added via Columns, then the App engagement column group `[M]`.
- **Retention windows.** Mobile app D2 retention (people still active two days after install) is available only with the 7-day and 28-day attribution windows; D7 retention only with the 28-day window `[M]`.
- **Reattribution and exclusion.** Meta's page says Advantage+ app campaigns use a 90-day exclusion window automatically: people who installed or opened the app in the past 90 days are not shown ads. A trade report says Adjust and Singular users get 180 days by default, and AppsFlyer users can set a reattribution window from 0 to 180 days that Meta applies; no Meta page confirms the 180-day default `[P]`. Meta says extending exclusion from 90 to 180 days led to 20% fewer acquired users who did not meet the advertiser's new-user definition `[P]` (Meta's internal result, via trade press).
- Android attribution mobile cookie: a random 22-character alphanumeric string `[M]`.

Sources: F17, F130–F135; F136–F138; F456, F457, F592–F606, F682–F685, F737, F738

### 2.9 Deep links and deferred deep links

**What they are and why they exist.** An ad tapped on a phone can open the store, the app's home screen or a specific screen. A deep link is for people who already have the app. A deferred deep link is for people who do not: it must survive the detour through the app store, install and first open `[M]`. Deep links re-engage people in traffic or engagement ads; deferred deep links are used for install ads `[M]`.

**Requirements** `[M]`:
- Enable Install Tracking before using deep links; create the app in the developer centre and select "Run ads".
- Supported formats: universal links and Android app links (recommended); custom URL schemes; Facebook app links. They are set at ad level in Ads Manager (destination section, deep link field), in the catalogue's app-link URL fields, or in the Marketing API template links.
- Deferred deep linking is optional, requires the Facebook SDK for iOS or Android, works on iOS only with ads (not app invites) and needs advertiser ID collection enabled. It is needed when targeting people who have not installed; it is not needed when targeting only existing installs. On Android the SDK's App Links product handles it; in Ads Manager, a deferred deep link can be added only when the objective is App Installs.
- Android set-up: Dashboard → Settings → Android, with the class name from the launch activity in the Android manifest. iOS set-up: Dashboard → Settings → iOS, with the URL scheme suffix (not required below iOS 16) and the App Store ID.
- The deep link should be validated before use; verify with the App Ads Helper.
- App link as a call-to-action value: `app_link` carries the deep link; `link` is required (App Store, Google Play or Facebook Canvas URL).

**Deferred deep links on iOS 14+: Meta's pages disagree** `[M]`. The developer SKAdNetwork page says they are not available for new iOS 14+ SKAN campaigns and cannot be set on SKAN ads through the API. The Help Centre says they are supported for iOS 14.5+ campaigns with Facebook SDK for iOS 18.0.3 or later and used for install ads. Neither page is dated. A 2022 measurement-partner source says they were not available then (section 3). Check Ads Manager when planning.

**Common mistakes.** Using deep links to attribute installs; forgetting that a deferred deep link needs the SDK; skipping deep link verification where AEM needs it.

Sources: F104, F139–F149, F125, F150–F153, F14, F126, F133, F135, F154, F155; F156, F157.

### 2.10 Re-engagement, catalogue ads for apps, web-to-app

**Re-engagement.** Use the traffic, engagement, leads or sales objective with App as the conversion location; target people who installed the app (install-state section) or a custom audience built from the app `[M]`. Custom audiences from app events can be built on actions such as app opened, session completed, purchase completed, or combinations such as achieved a level and made a purchase; options are limited for people under 18. The identifiers used are Apple's advertising ID, the Android advertising ID and Facebook app user IDs retrievable through the SDK `[M]`. Meta's targeting guidance for install ads is a standard audience of at least 100,000 people; tools include device-level and operating-system targeting, custom audiences, lookalikes, and connections targeting to exclude people who already installed `[M]`. App-activity audiences keep people 1 to 180 days after their last matching event (developer page; the Help Centre page gives no maximum, see [05-audiences](05-audiences.md)).

**Advantage+ catalogue ads for apps.** They are set up with the Facebook SDK for iOS or Android; Meta recommends deep and deferred deep linking so people reach the relevant app content `[M]`. The app must send three events, ViewContent, AddToCart and Purchase (through an MMP the names are `fb_mobile_content_view`, `fb_mobile_add_to_cart` and `fb_mobile_purchase`, each needing a content ID array and a content type of `product` or `product_group`; value and currency optional, sent on purchase) `[M]`. A per-creative setting, `applink_treatment`, chooses what a tap does: `web_only` (always the web URL), `deeplink_with_web_fallback` (app if installed, else the web) or `deeplink_with_appstore_fallback` (app if installed, else the store); Meta's default is the web URL, because product pages usually matter more than installs `[M]`. The ad set's `promoted_object` gained a `variation` field on 31 October 2024 (v21.0) with the options PRODUCT_SET_AND_APP, PRODUCT_SET_AND_WEBSITE, PRODUCT_SET_AND_IN_STORE and PRODUCT_SET_AND_OMNICHANNEL; each needs its matching pixel, omni-channel object or app ID, plus the product set `[M]`. The catalogue itself is explained in [07-catalog-commerce](07-catalog-commerce.md). Performance evidence for catalogue ads on apps is not in the sources.

**Web-to-app.** Meta's pages read describe nothing on web-to-app flows (an ad sends people to a web page, which sends them on to the app or store); everything known comes from vendors and posts (sections 3 and 4).

Sources: F158–F162, F33, F34, F163–F165; F166–F174; F175; F176.

### 2.11 Creative for app ads

Meta's statements `[M]`: mobile install ads support photo, video, carousel and Playable; mobile engagement ads support photo, video and carousel (not Playable). Meta recommends using the maximum number of creatives: up to 50 unique images or videos at a time, up to 5 primary texts and up to 5 headlines, and bulk creation of up to 50 ads. Meta recommends changing creative 2–4 times a month to sustain performance. Guidance for install ads: show the device, show numbers and statistics, show what the app does, use a clear call to action, test video against images. Call-to-action types for apps include INSTALL_MOBILE_APP, USE_MOBILE_APP, DOWNLOAD, SHOP_NOW, LEARN_MORE and SIGN_UP. The 50-ads-per-ad-set limit and the creative testing mechanics are in [06-creative](06-creative.md).

Sources: F177, F139, F178–F180; F181, F156, F182.

### 2.12 Automotive ad events

Meta published a guide for **automotive ads**: ads that show vehicles to people who showed interest on your site or in your app. It requires three events, sent by the Meta pixel on a website or the SDK in an Android or iOS app: Search, ViewContent and AddToWishlist, each with code samples `[M]`. If a measurement partner is used, it must pass these events to Meta `[M]`. The `event_name` parameter is required for all three `[M]`.

**Before you start**

**Before you start.** The pixel setup assumes the Facebook pixel is already installed. The pixel base code must load before any event fires; with a tag manager, the tag containing the pixel code must be on every page, and the base tag must come before the tag with the event code. Meta Ads Data Advisor is the recommended tool to validate the pixel setup `[M]`.

**When each event fires**

**When each event fires.**

| Event | Fires on | `content_ids` |
|---|---|---|
| Search | Search results page for vehicle or inventory searches | Recommended |
| ViewContent | Pages where key content is tracked: vehicle detail, model, offer or incentive pages | Required; on pixel an array of vehicle IDs; on Android the content id of the vehicle shown |
| AddToWishlist | When a vehicle is added to a wishlist | Required; on Android the content id of the vehicle added |
`[M]`. `content_ids` is an array of strings. If `content_type` is sent in a pixel event its value must be `vehicle`; it is recommended for all three events `[M]`.

**Parameters and their allowed values**

**Parameters and their allowed values.**

| Parameter | Rule |
|---|---|
| `price` | Recommended; up to 2 decimal places |
| `preferred_price_range` | A minimum,maximum pair of floats with up to 2 decimals; one page line calls it optional and another recommended, so treat it as optional-to-recommended |
| `currency` | Required if price and preferred price range are used; the same for both; ISO 4217 such as USD |
| `country` | Full name, no abbreviations, for example United States |
| `mileage.value` | Vehicle mileage in km or miles; 0 for new vehicles |
| `mileage.unit` | `MI` for miles or `KM` for kilometres |
| `state_of_vehicle` | Recommended: New, Used or CPO |
| `transmission` | Automatic, Manual or Other |
| `body_style` | One of the listed styles, from Convertible to Other |
| `fuel_type` | Diesel, Electric, Flex, Gasoline, Hybrid or Other |
| `drivetrain` | AWD, FOUR_WD, FWD, RWD, TWO_WD or Other |
| `condition_of_vehicle` | Optional: Excellent, Good, Fair, Poor or Other |
| `vin` | Recommended string, at most 17 characters |
`[M]`. Send multiple values as a JSON-encoded array, not comma-joined text. On Android, if a recommended parameter is not used, remove it from the code rather than leave it empty `[M]`.

**Testing with the test events tool**

**Testing with the test events tool.** The test events tool in Events Manager checks that app and browser events are configured and received correctly, shows which web events are processed and which are deduplicated, and detects unusual activity. Steps: Data sources, select the source by name and ID, click Test events. For web, enter the site URL and click Open website; web activity is recorded only while the test events page is open. For apps, open the app on your phone and use it. Use the filter icon to choose activity types and filter by URL, parameters, active errors and warnings `[M]`. Click Clear activity when finished; cleared test activity still appears in Events Manager, Ads Reporting and Audience Creation results, so test with care `[M]`. Test information stays 24 hours or until cleared. Data may take 30 minutes or more to appear in analytics, so use the tool in the meantime. If events do not show, troubleshoot the error messages `[M]`. A Meta Technical Pro may be available for step-by-step help `[M]`.

Sources: F454, F478–F482, F594, F609–F615, F642–F680

## 3. Practitioner evidence

Most sources below are measurement partners, agencies or tool vendors, which sell products that benefit from app advertisers spending more or measuring more; "vendor" marks that. Almost none publish their method or sample. No source is an independent controlled test of Advantage+ app campaigns in 2025 or 2026, and Meta publishes no app cost benchmark; the sources report only that they found none.

### 3.1 Figures Meta gave that reached us through trade press

Meta's figures as reported by trade press and vendors; Meta's own page for each was not found, and no method was published.

| Who and when | What they report | Conditions | How it relates to section 2 |
|---|---|---|---|
| Meta announcement of 3 November 2025, as relayed by trade press | Value optimisation in app campaigns delivers 29% higher ROAS than optimising for conversion volume, up from a 12% gap earlier in 2025 | Meta's claim; no baseline, sample or period; the base for the 12% is not given | Adds to 2.4. A single Meta claim; do not average it with other sources |
| Same announcement, as relayed | 10 purchases at USD 9.99 are favoured over 15 at USD 1.99 | Illustrative example | Agrees with the mechanism in 2.4 |
| Same announcement, as relayed | Selected advertiser testimonials: a gaming UA manager reports value optimisation over 20% better than volume after a year; a studio put 85% of its Meta UA budget into value optimisation for 90 days | Chosen by Meta; no control group | Anecdote only |
| Trade press relaying a Meta announcement, November 2025 | App-campaign delivery aligned with the MMPs Adjust, Airbridge, AppsFlyer, Branch, Kochava, Singular and Tenjin; AppsFlyer applies the advertiser's own reattribution window (0 to 180 days); Adjust and Singular users get a 180-day exclusion window | No Meta page found | Adds; no Meta page read lists supported MMPs |
| Same, as relayed (Adapty) | New-user exclusion window extended from 90 to 180 days; about 20% fewer acquired users who did not meet the advertiser's new-user definition, on average | Meta's average; no method | Unconfirmed on a Meta page; an AI answer gives 90 days `[A]` |
| An agency citing "Meta's own data", no link | Ads running beyond 3–4 weeks without a refresh see cost per thousand impressions (CPM) up to 30% higher and click-through rate (CTR) up to 35% lower | Source not located | Compare Meta's own advice to refresh 2–4 times a month (2.11) |
| Trade press relaying Meta (the requirement is attributed to Meta by Adapty) | Advertisers sending predicted lifetime value must meet conversion-volume and prediction-quality requirements, and predictions must differ meaningfully between customers | Vendor-relayed | Adds to the "other optimisations" line in 2.4 |
| Trade press, June 2025, relaying Meta | Value rules launched with the value-optimisation expansion; placement-specific bidding control added July 2025 | Needs official check | Adds; the Meta page for value rules was not read |

Sources: F183–F190; F184 merged with U28, U29.

### 3.2 Advantage+ app campaigns versus manual

Evidence amounts to vendor playbooks and a few experiments, none of them recent and app-specific at once. Where it points, it points in different directions, and none of it can settle a question for your account.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Admiral Media (agency), 2023 | Advantage+ app campaign versus manual with age and gender limits; success meant at least 10% lower cost per install; Advantage+ did not reach 10%; the manual campaign had 6.25% higher CPM | One client, 7-day A/B test, outside the 2025–2026 window; vendor | Disagrees with Meta's efficiency claim; old product version |
| Admiral Media, 2023 | In one Advantage+ campaign for a maternal-health app aimed at women 24–38, 15.6% of budget reached men | Single account | Matches the fact that interests are suggestions (2.2) |
| Haus (incrementality vendor), reported by AdExchanger, 29 October 2025 | 640 geo tests over 18 months: Advantage+ (shopping type) beat manual in 42% of tests and lost in 58%; where it won, incremental ROAS was 12% lower at 18% lower daily spend | Mostly ecommerce, not app; no app split; the study did not account for Andromeda enhancements | Adds a non-app data point; not transferable |
| Wicked Reports (attribution vendor), 10 June 2025 | Average new-customer acquisition cost on Advantage+ campaigns rose from USD 257 (May 2024) to USD 528 (May 2025) while manual acquired more cheaply | Ecommerce order data, not app | Adds a non-app data point |
| Linkrunner (MMP vendor), April 2026 | Manual at about INR 5–10 lakh a month of Meta spend (Advantage+ lacks learning volume at that size); a hybrid with 60–70% Advantage+ at INR 25–50 lakh a month; at least 10 active creatives before Advantage+ (fewer than 8 reported inconsistently); at least 150 weekly conversions on the proven event | No test data | Advice on structure; for iOS 14.5+ Meta says only Advantage+ set-up is available (2.3) |
| Adapty (vendor), February–March 2026 | In creative discovery start with manual install campaigns; test about 200 creatives on Android install campaigns, then about 10 winners on iOS | Playbook; no results shown | Consistent only for Android or low-spend cases |
| Adapty Q3 2026 report | Has an Advantage+ versus manual section | Numbers not in the public preview | Gap |
| Admiral Media (agency), 2026 framework | Baseline stage: two Advantage+ App Campaigns at EUR 300 to 1,000 per day each, with 4 to 6 creative concepts per campaign | Opinion; no sample or period | Meta gives no such figures |
| Admiral Media, 2026 | Scale stage: 70% of budget in Advantage+ App Value campaigns with minimum-ROAS bidding from month 4; elsewhere 60 to 80% of total budget in Advantage+ once proven, manual Value campaigns taking the rest | Opinion; no sample | Meta advises gradual change for ROAS-goal campaigns (see 2.4) |
| Meta announcement, 3 November 2025, relayed by trade press (PPC Land) | Value optimisation gave 29% higher ROAS than optimising for conversion volume; Meta says the 29% comes from internal experiments and similar results are not guaranteed. An earlier 4 June 2025 expansion was reported at 12% | Meta internal result; app and gaming advertisers, global | 3.1 already records the 29% and the 12%; the addition is Meta's own caveat |
| FunPlus UA manager and Banditos Studio, quoted in the same announcement | FunPlus said value optimisation was over 20% better than volume; Banditos put 85% of its Meta user-acquisition budget into value optimisation over 90 days for one RPG title | Single advertisers, not controlled tests | Illustrative only |
| Same article | Value optimisation does not support campaigns already using ROAS goals, bid caps, or maximise-value goals alongside other manual bid strategies | Meta documentation as cited by the article; not checked against a Meta page | Unverified here; check the live page before relying on it |

Sources: F191–F206; F207; F506–F508, F539, F566, F731, F733–F736

### 3.3 Optimisation depth, event choice and volume

Practitioners agree with Meta's general direction: pick the deepest event with enough volume. They disagree on what "enough" is, and none of the thresholds is a Meta app figure.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Airbridge (MMP), March 2026, updated 5 November 2026 | About 50 optimisation events in 7 days per ad set to exit learning; below that "Learning Limited"; per ad set, not per account | Vendor | Agrees with Meta's general learning figure (2.4) |
| RocketShip (agency), March 2026 | Same 50 in 7 days, "learning phase only", not a required wait per creative; separately about 30 conversions a day ideal, 10 good, 2–3 only where cost per conversion is about USD 400–500; daily budget = cost per conversion × conversions per day | Agency rule of thumb | Compare with Meta's formula in 2.4: at USD 40 per purchase, 10 a day is USD 400 a day, against about USD 286 a day for 50 a week |
| Adapty (vendor), June 2026 | About 50 conversion events a week per ad set; below that consolidate ad sets or move to a more frequent event; frequent edits reset learning | Vendor | Agrees; the "more frequent event" advice is Meta's too |
| Adapty (vendor), September 2026 | At USD 100K+ monthly Meta spend, an operating rule of about 10 optimisation events a day per ad set | Author's rule | Slightly above 50 a week (10 × 7 = 70) `[I]` |
| Airbridge worked example (vendor) | A fitness app with 200 trial starts a week and a Subscribe event at about 70 a week spread over 4 ad sets gives 17 a set, below 50; suggests a "Qualified Trial" event (about 140 a week after filtering about 30% impulse cancellers) for 2–3 ad sets | Low confidence | Illustrates the budget arithmetic in 2.4 |
| Adapty (vendor), June 2026 | If trial cancellation exceeds 30%, delay the trial-start event and send it only for users who have not cancelled; trade-off is fewer events for a better signal | Author's rule of thumb | Adds; consistent with the "event you ask for" mechanism |
| Adapty (vendor) | Progression: install campaigns to learn cost per install, then maximise purchase, then value optimisation; an overly aggressive cost goal or bid cap delivers little or no spend | Playbook | Consistent with Meta's sequence advice in [04-bidding-budget](04-bidding-budget.md) |
| Airbridge (vendor) | Value optimisation tier needs at least 30 attributed purchases with 5 or more distinct values, stated once as "over 14 days" and once "per week" | Vendor; internally inconsistent | Disagrees with Meta's 15 purchases in 7 days with at least two values; use Meta's figure |
| RocketShip (agency), March 2026 | ROAS goal: start 10–20% below recent ROAS; with no history start with highest value; wait at least 7 days after an adjustment; access to value optimisation can take a few weeks after thresholds are met | Agency; the first part is Meta's guidance relayed | Agrees with 2.4 |
| RocketShip and Adapty, 2026 | Scale about 20% every 1–3 days when numbers have been stable 3–7 days; or 50–100% a week when cohort economics hold; seven consecutive 20% steps multiply budget by about 3.58 | Rule of thumb; arithmetic checked: 1.2⁷ ≈ 3.58, so USD 100 becomes about USD 358 `[I]` | Meta publishes no step size (see [11-diagnostics](11-diagnostics.md)) |
| Vendors relayed by a trade site (PPC Land), page dated 23 September 2026; the vendor reports are from June 2024 | Meta's learning threshold fell to 10 events for purchase and app install campaigns | Vendor reports; Meta published no documentation for it | Disagrees with Meta's figure of about 50 results in the week after the last significant edit (2.4). Treat 10 as unconfirmed. |
| Admiral Media (agency), 2026 | Moving from install bidding to value optimisation typically needs 30 to 50 weekly purchase or subscription events per campaign; below roughly 30 to 50 weekly conversions per ad set, value optimisation without a ROAS floor usually beats Target ROAS | Opinion; the same article also says 30 to 50 per ad set elsewhere | Meta's app minimum is 15 purchases in 7 days to select value; Meta gives no separate Target ROAS figure |
| Same | Target ROAS can follow value optimisation once cohort ROAS has been steady for 21 days; exit test: hit or beat target ROAS at current spend for 14 consecutive days | Opinion | No Meta equivalent |
| Same | Raise spend 20 to 30% every 4 to 7 days on winners, watching cohort ROAS not blended ROAS; apply increments to ad sets, not campaigns | Opinion | Both true under different conditions: Meta advises, for ROAS-goal campaigns, a budget that does not limit delivery, at least three weeks before scaling, gradual raises and bid changes only after one week |
| Same | Exiting learning (30 to 50 events per ad set) typically takes 3 to 10 days at a proper budget; CPI and D7 ROAS stabilise around weeks 2 to 3; baseline can advance when CPI stays within plus or minus 15% week over week; CPI should not rise more than 15 to 25% as budget scales | Opinion | Meta says ad sets usually exit learning after about 50 results in the week after the last significant edit; value optimisation learning typically lasts at least a week. The agency's 3 to 10 days is its own estimate |
| Same | Benchmarks after learning, Tier 1 Western markets (US, UK, Germany, France), blended Advantage+ and manual: eCommerce apps CPI EUR 2 to 6, D7 ROAS 0.50 to 1.20, D30 ROAS 1.30 to 2.50; health and productivity subscription CPI EUR 3 to 8, D7 0.15 to 0.30, D30 0.45 to 0.70; dating CPI EUR 2 to 6, D7 0.20 to 0.40, D30 0.55 to 0.85; casual gaming CPI EUR 1 to 4, D7 0.10 to 0.25, D30 0.35 to 0.55; mid-core gaming CPI EUR 4 to 12, D7 0.15 to 0.35, D30 0.55 to 0.90; fintech CPI EUR 5 to 20 (focus on cost per lead, no D7 target) | Agency analysis of live campaigns | Meta publishes no category benchmarks. D7 means return after 7 days, D30 after 30 `[I]` |
| Same | Meta blended CPI about 20 to 35% below Google UAC in most Western markets (subscription and consumer apps); Meta takes 40 to 70% of paid install volume for most such apps | Agency portfolio data; period and region not given | No official comparison |
| Same | Creative: test one variable per ad set; retire the bottom 25% of creatives weekly; 40 to 80 new variants a month at EUR 30K to 250K spend, 150 to 300 at EUR 500K+; top 20% of creatives drive 80% of cost-efficient installs; fatigue after 10 to 14 days on frequent placements; creative-stage exit test: at least three creatives with CPI 30% below baseline, stable over 14 days | Opinion; the 80/20 split comes from analysis across 150+ mobile brands, period not given | Meta gives no creative volume rule |
| Same | Quarterly incrementality tests separate true Meta lift from organic and retargeting overlap | Opinion | Not covered by Meta's pages read |
| Singular (vendor) webinar Q&A, 24 March 2026 | Meta's Ads Manager reports modelled conversions from its own attribution logic, while MMPs measure cross-channel installs and downstream events | Vendor; Meta and MMP differences | Agrees with 2.8 |

Sources: F208–F214, F189, F215–F227; F499, F531, F536–F538, F540, F702–F713, F719–F730, F732

### 3.4 iOS measurement, SKAdNetwork and what the reports can show

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Singular (MMP), 29 September 2025 | 44% of Meta's SKAN postbacks in Singular's dashboard were SKAdNetwork 4 rather than 3, the first majority across the ecosystem | Singular dashboard, not Meta | Adds adoption data |
| Singular, March 2026 | SKAdNetwork 4 is still the primary Apple framework for most advertisers; combine Meta's internal signals with SKAN and modelled attribution; SKAN is for validation, trends and cross-channel comparison | Vendor | Agrees that SKAN data is aggregate |
| Singular | SKAdNetwork 4 postbacks run for up to about 35 days with a more granular source identifier and coarse values; SKAN data is delayed and thresholded; teams add modelling for revenue cohorts | Vendor | Agrees with the Apple mechanism in 2.6 |
| PPC Land citing Singular | Network SKAN adoption 43% (February 2024); Meta 52% (July 2023), then fell after a conversion-value reset bug; still enabling SKAdNetwork 4 account by account through a manual toggle in Events Manager in June 2025 | Trade press; needs official check | Adds; Meta's pages do not mention the toggle |
| Kochava Foundry survey, June 2026, via PPC Land | 33% of iOS marketers had not implemented SKAN; 11% fully implemented and optimising; 67% had met reporting gaps from privacy thresholds; SKAN was 11% of iOS attributions against 36% for Apple Ads | Vendor survey | Adds |
| Trade press on SKAN postbacks | Six bits cannot express lifetime value; postbacks arrive too late to optimise bids; three postbacks from one install cannot be linked; Tier 0 penalises small advertisers, tightly targeted campaigns and small markets | Critique, not Meta | Explains the limits in 2.6 |
| Adapty (vendor), June 2026 | Even with AEM, 30–60% of iOS conversions can be invisible to Meta's attribution depending on iOS share and ATT opt-in; widened after iOS 17/18 link-tracking protection | No method shown | Adds; compare the click-ID section in [02-signals](02-signals.md) |
| Adapty | Judge iOS installs by filtering App Store Connect by referrer (Facebook, Instagram) against Meta installs; Meta can undercount on iOS, sometimes about 50% on some days (anecdotal); judge over 7–30 days | Anecdote | Gives a store-side check |
| AppsFlyer, 2022, dated | AEM allowed up to eight prioritised events per domain, each received by Meta in the past 90 days; deferred deep linking not available for iOS 14+ install campaigns | Dated; web-era rules | Superseded in part by the notes in 2.7 and 2.9 |
| Airbridge, October 2024 | Provided AEM attribution data for events collected on or after 10 October 2024; with AEM on, both SKAN and AEM data are collected and Meta iOS campaigns may show higher reported performance | MMP integration date, not a Meta change | Adds |
| Admiral Media (agency), 2026 | IDFA (Apple's advertising ID) opt-in hovers around 25% in 2026 | Opinion; no source cited | This module has only 2021 opt-in figures (historical); Meta publishes no 2026 opt-in rate |
| Admiral Media, no period given | Scaling iOS in the United States: +1,253% iOS revenue and +824% iOS active subscriptions | Agency case study; one client | Illustrative; cannot be generalised |
| Singular (vendor), 24 March 2026 | SKAdNetwork 4 still main framework; AdAttributionKit has no meaningful production adoption | iOS apps | Meta says nothing on AdAttributionKit in pages read |
| Admiral Media (agency), 2026 | Exit test for a measurement set-up: conversion-value mapping should match server-side revenue within 5% | Opinion; no sample | Meta gives no such test |
| Admiral Media, 2026 | Advertisers who configure AEM priority events, SKAdNetwork value mapping and server-side APIs usually recover 70 to 90% of pre-ATT measurement accuracy | Opinion; no sample | No Meta figure |
| Singular (vendor), 24 March 2026 | SKAdNetwork 4 is still the main Apple framework for most advertisers and networks | iOS apps | Consistent with Meta rolling out 4.0 |
| Branch (MMP, vendor), 9 November 2026 | Engaged-view labelling from 4 November; eligibility, set-up and delay guidance as in 2.7 | Vendor help page; iOS AEM | Meta's own page for this labelling was not found |
| Singular (vendor), 21 October 2025 | Began view-through results for AEM-eligible iOS app promotion on 27 October 2025; Meta supports up to 1 day of view-through for installs under AEM | Vendor blog quoting Meta | Consistent with Meta's 1-day view-through definition |

Sources: F228–F242, F122, F123, F243; F547, F565, F567, F739, F563, F564, F567, F463–F467, F579–F590

### 3.5 Why Meta's, the MMP's and your own numbers differ

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Singular (MMP) | Meta reports modelled conversions from its own attribution logic; MMPs report attributed installs and downstream events; differences come from windows, view-through, modelling and deduplication | Vendor | Agrees with 2.8 |
| Airbridge (MMP) | Meta credits a conversion to Meta whenever any Meta ad was interacted with inside the window; an MMP picks one winning touchpoint across channels; this is the main structural reason for gaps | Vendor describing Meta's model | Adds; Meta's pages do not say this |
| Airbridge | Meta reports by impression or click date, an MMP by event timestamp by default; time zones differ; conversion events reach Meta by postback with hours of delay; Airbridge refreshes the past 7 days of Meta SKAN data daily at 16:00 UTC | Vendor | Adds; compare the date rule in [10-measurement](10-measurement.md) |
| Airbridge | An MMP applies fraud rules; Meta has no fraud validation rule | Vendor | Adds |
| Airbridge | Duplicate-event check: Events Manager → Data Sets → the app → Integration value; if "Multiple", export; a non-zero `facebook_sdk_received_count` means Meta's SDK also collected the event, to be compared with `mmp_received_count` | Vendor; set-up path unverified | Adds |
| Adapty (vendor), 2026 | Attributed ROAS (Meta, by its window) differs from blended ROAS (total revenue divided by total spend); a 10–20% gap between Meta, MMP and store data is normal; over 20% call for checking event set-up, Conversions API configuration and MMP deduplication | Author's rule of thumb | Meta publishes no acceptable gap |
| AppsFlyer, 2022 | An MMP that supports SKAN interoperability uses event mapping in Ads Manager; switching MMPs needs app event forwarding turned off in the old MMP to avoid duplicate charging | Dated; vendor | Adds |

**Worked example of the gap rule** `[I]`: Meta reports 500 installs and the MMP 430. The gap is (500 − 430) ÷ 500 = 14%, inside the 10–20% range that one vendor calls normal; at 400 the gap would be 20%, the edge of the range. This is not a Meta tolerance.

Sources: F233, F234, F244, F245, F235, F246–F250, F239, F240, F251; F246.

### 3.6 Costs, benchmarks and subscription-app economics

No Meta benchmark exists in the sources. The vendor figures below use different samples and periods and must not be treated as "the" benchmark.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Adapty Q3 2026 (July–September 2026), 5,000 subscription apps in 45 countries | Cost per trial USD 20.28 when optimising for Start Trial; Subscribe-optimised campaigns cost more per trial but buy paying users at USD 42.77 against USD 57.32 (text); the chart shows USD 82.23 per payer for Start Trial | Gated report; text and chart disagree; installs Meta-reported, trials and payers from Adapty day-7 (D7) cohorts; vendor | Illustrates deeper-event optimisation; unreconciled |
| Adapty Q3 2026 | Median D7 ROAS by optimisation event: Subscribe 75%, Start Trial 45%, Purchase 34%; headline medians CPM USD 8.87, cost per paying user USD 64.93, D7 ROAS 39% | D7 ROAS = gross revenue in first 7 days after install ÷ spend; excludes later trial conversions and renewals; chart labels garbled | Adds |
| RocketShip (agency), March 2026 | Found no current Meta-published cost-per-install table for the US, Canada or Australia; never blend iOS and Android targets; judge Meta on cost per conversion for the deepest event with enough volume, then work back to payback | Agency | Agrees: no Meta benchmark |
| RevenueCat 2026, quoted by RocketShip | 35-day download-to-paid 10.7% (hard paywall) and 2.1% (freemium); median trial-to-paid 25.5% (trials of 4 days or less), 37.4% (5–9 days), 42.5% (17–32 days) | Association only | Context for event choice |
| Adapty, June 2026 | Apple takes 15–30% of subscription revenue (30% standard; 15% via the Small Business Program or after the first paid year); Google Play 15% from day one (possibly changing by region mid-2026); break-even on a weekly subscription is 4–5 weeks instead of 3–4 | Vendor; store terms not checked | Adds |
| Adapty, September 2026 | At USD 100K+ monthly Meta spend the common pattern is a lifetime value (LTV) ratio of about 2:1 to 3:1 before scaling | Author | Adds |
| Liftoff and Singular, 2025 (cross-network, not Meta), via RocketShip | Mobile game cost per install 907% higher on iOS than Android, as stated | Implausibly large; original not checked | Not used in this module |
| AppsFlyer 2025 via RocketShip (not Meta) | Shopping apps had a 39% higher first-time purchase rate on iOS than Android | Second-hand | Adds |

**Worked example of the commission effect** `[I]`: a USD 10 subscription payment nets USD 7.00 after a 30% commission and USD 8.50 after 15%; the same ad cost therefore returns about 21% more at the lower rate (8.50 ÷ 7.00 = 1.21).

Agency CPI and ROAS benchmarks for 2026 and a Meta-versus-Google CPI comparison are in the table in 3.3.

Sources: F252–F256, F207, F257–F262, F216, F263, F225, F264, F227, F265, F266.

### 3.7 Web-to-app

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Admiral Media (agency) | Web-to-app sends the click to a mobile web page before the store, while direct install sends it to the store; the web route can let a publisher bill some revenue on the web and avoid in-app purchase commission; the higher the price point and the longer the payback window, the more web-to-app earns its place; web-to-app campaigns "often exit Meta's learning phase faster" because the pixel and Conversions API signal fires sooner than a SKAN postback | No numbers; vendor | Meta's pages are silent; consistent with 2.6 on SKAN delay |
| RevenueCat (vendor product) | For paid web-to-app, start without an MMP if web purchase is the main conversion; add an MMP when cross-network attribution, deferred deep linking, re-engagement or cross-channel comparison would change a decision; web purchases are reported through the pixel and Conversions API | Vendor | Adds |
| Adapty (vendor), March 2026 | Web-to-app flows exist that can give better attribution than AEM | No test or data | Unverified |
| Admiral and RevenueCat | Run web and app routes in parallel with a holdout | Neither publishes results | Method suggestion |

Sources: F267–F270.

### 3.8 Creative and operating rules of thumb for app advertisers

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Adapty, Q3 2026 | 5% of ads took 81% of spend across the sample; testing volume therefore decides how often a winner is found | General creative context, not app-only; vendor | Adds to the volume advice in 2.11 |
| Adapty, June 2026 | Most Meta creatives last about 2–3 weeks at typical spend; signs are falling click-through rate, flat or rising CPM, prospecting frequency above 2.5–3 and rising cost per acquisition | Vendor | Meta's own advice is 2–4 changes a month (2.11) |
| Adapty, June 2026 | Allow 5–7 days before judging after changes; after a few hundred dollars with zero purchases, check cost per install, paywall and onboarding | Rule of thumb | Meta's learning figure is the only anchor (2.4) |

Agency creative-volume, retirement and fatigue rules of thumb are in the table in 3.3.

Sources: F256, F224, F190.

## 4. Field hypotheses (untested)

Everything here is a claim to test, not advice. Where a claim contradicts a Meta page, the Meta page is named. Three kinds of source appear, kept apart: social posts and vendor announcements without data (`[S]`), answers from Meta's own AI business assistant (`[A]`), and AI summaries of creator videos, in which the AI summary sits on top of a creator's opinion (`[A]` over `[S]`). Every fact from video came through such a summary.

### 4.1 Social posts and vendor announcements `[S]`

| Who and when | Claim | How to test it | Relation to Meta's statements |
|---|---|---|---|
| AppsFlyer, 10 October 2024 (updated 13 November 2025) | A unified iOS attribution for Meta app promotion campaigns, built with Meta, covers users who did not opt in to ATT | Compare MMP-reported iOS installs with and without the integration over 4 weeks, against App Store Connect referrer data | Meta's pages read do not mention it |
| Analyst post, 17 June 2025 | Meta updated its Advanced Mobile Measurement terms, in effect reinstating the programme | Read the live terms | Not on a Meta page read |
| Analyst post, 2025 | Meta has little incentive to support SKAN or AdAttributionKit because AMM gives it user-level iOS attribution | Not testable by an advertiser; watch Meta's pages for AdAttributionKit | No Meta statement either way (section 5) |
| Post, June 2025 ("now rolling out") | ROAS optimisation now works beyond Purchase (subscriptions, first purchases, content views, wishlist adds); a non-purchase event needs a value parameter | Try a value goal on a non-purchase event in Ads Manager and note whether it is offered | Meta's page: value optimisation for apps uses in-app purchase or in-app ad impression events (2.4); narrower |
| Post, November 2025 | The "Incremental" attribution setting now supports value-based goals (cost per result and ROAS goals) | Look for it in the ad set attribution setting | See [10-measurement](10-measurement.md); unconfirmed on a Meta page |
| Subscription founders, 2025–2026 | Send only trial-start and annual-subscriber events because cost per result on monthly subscribers was too high to optimise on (3–4 days of data); a custom audience of high-converting users as a suggestion audience did not lead to most downloads converting | A/B test the event choice at equal budget | Agrees with 2.4 (the event asked for is the event found) |
| Post | No learning phase was needed because the author's own funnel analytics had identified likely converters | Run one ad set with a narrow event and a matched control; compare days to stable delivery | Disagrees with Meta's learning-phase description |
| Post | Early weeks are unrepresentative while conversion events build up; install optimisation gave better data than traffic optimisation | Compare cost per install and install-to-event rate for the two goals | Agrees with 2.1 |
| Post | Campaigns optimised on landing-page traffic return clicks that never install | Check installs per click against App Store Connect | Agrees with the link-click fallback in 2.1 |
| Post | Recommended sequence: SDK campaigns first, an MMP alongside to collect data, then MMP-optimised campaigns | Follow it and compare duplicates with the check in 3.5 | Adds |
| Post | Send a custom App Install event through the Conversions API when an install webhook fires | Compare the count in Events Manager | Meta recommends the Conversions API for new app integrations (2.1); the exact workaround is not Meta guidance |
| Post | Subscription apps send ads to web registration pages to avoid store commission; most AllTrails ads in the ad library link to the web (observed, no counts) | Count a competitor's ad destinations in the Ad Library | Adds; Meta's pages silent |
| Posts, 2024–2026 (Shopify forum) | For Shopify app installs: the application ID, not a URL, is needed in tracking specs (error 1634031 seen); fbclid must be captured before install or it cannot be recovered afterwards; Shopify webhooks do not appear to include fbclid; listing-level events can take up to 24 hours; surface_type separates search from paid search per Shopify staff (2023) while another developer could not attach it | Check Shopify's current documentation | Not Meta guidance; the two surface_type reports conflict |
| Posts, 2026 | Threads ads rolled out worldwide in January 2026 with initially low delivery; app ads on Threads reuse Instagram or Facebook creative | Check the placement breakdown for Threads | Meta's changelog confirms only that app ads are available on Threads from 17 February 2026 |
| Post | A new ad account needs 3–5 days of clean activity before running app conversion ads | Compare two new accounts | Meta publishes no such rule |
| Posts | Raise a winning ad set's budget about 20% every 48 hours; run two or more similar winners when vertical scaling raises cost per action; judge ads by spend, not days running, and use account-wide cost per action as the baseline; use ad-set budgets to test creative, then a campaign budget | Step budget in matched ad sets and compare cost per result after 7 days | Meta publishes no step size; Meta's advice is to group changes (see [11-diagnostics](11-diagnostics.md)) |
| Post, March 2025 | One marketer's cost per install fell from 10,000 to 200 won | Cannot be tested; teaser without method | Unverified |
| Branch (vendor), 2021 (historical, not current) | Effective tracking rate 25.6% (September 2021), opt-in 31.9% for apps showing the prompt, 89% of iOS devices on 14.5+ by 22 September 2021 | Not applicable | Historical; opt-in figures are not comparable across months |
| Recorded Meta announcement, February 2021 | Meta announced changes to its Marketing API, Ads Insights API, SDKs and ad platform to align with Apple's tracking prompt, with separate guidance for app advertisers and developers | Read Meta's page | Meta's own announcement, recorded in a post |

Sources: F271–F317.

### 4.2 Answers from Meta's AI business assistant `[A]`

These are answers to questions put to Meta's AI assistant on 30 November 2026. None cited a Meta page. Where a Meta page says something different, the page is named.

| Who and when | Claim | How to test it | Relation to Meta's statements |
|---|---|---|---|
| AI assistant, 30 Nov 2026 | Advantage+ app campaigns aim to maximise installs, with AI optimising bidding, audiences and placements | Check which performance goals the creation flow offers | Conflicts with the developer page (app results the advertiser values) |
| Same | Setup asks only for country, language and app store; at creation, targeting is limited to operating system, countries and language; exclusions, interests, demographics, device, gender and custom or lookalike inclusions cannot be added; minimum age 18 (21 in some countries) is changed in Advertising settings; sub-country locations, custom audience exclusions and attribution settings are in Advertising settings | Start a creation flow and write down each field | Not confirmed by a Meta page; compare 2.3 |
| Same | Traffic, engagement, leads and sales objectives cannot be used for these mobile app ads | Create a Sales campaign with App as conversion location | Conflicts with Meta pages listing those objectives for app ads |
| Same | People who installed or opened the app in the last 90 days cannot see the ad | Look for the exclusion setting; run a test with a seed list of installers | Unconfirmed; a vendor relays a Meta announcement extending it to 180 days (section 3.1) |
| Same | An iOS 14.5+ app is limited to 9 active campaigns; one must be paused or deleted to add another; elsewhere the answer says no per-app count is published | Add campaigns until Ads Manager refuses | Meta's pages give 9 and 24 (2.6); the "none published" answer is wrong |
| Same | Several Advantage+ app campaigns can run for one app because they are designed not to compete for the same audience | Run two with different events and check delivery | Meta says same-advertiser overlap is handled by the auction (see [01-system-model](01-system-model.md)); this specific claim is unconfirmed |
| Same | For iOS, Meta uses AEM as its attribution, not SKAdNetwork or AdAttributionKit directly | Compare the "campaign_attribution" field of live campaigns | Conflicts with Meta's page that a campaign uses AEM or SKAN |
| Same | AEM removes identifiers, adds differential privacy and aggregates data; AEM now covers the App promotion objective without SKAN events configured; not supported for custom event optimisation | Set up AEM-only and try a custom event | Partly consistent with Meta's gradual-rollout statement; custom-event limit unconfirmed |
| Same | AEM reporting has been sent to MMPs since 9 October 2024 | Ask the MMP for its integration date | An MMP says 10 October 2024 for its own integration (section 3.4); no Meta page gives a date |
| Same | AEM is near real-time; SKAN has at least a 24-hour delay; allow a few days for stability | Compare daily installs against App Store Connect for a week | Plausible against the trade-press description of Apple's delays (2.6); no Meta page gives one |
| Same | AEM windows: install events 1-, 7- or 28-day click; app-event and value events 1- or 7-day click | Read the attribution setting on the ad set | Conflicts with the Help Centre's 28-day click for in-app-purchase value goals |
| Same | SKAN install attribution counts a click to the store and an install within 30 days | See Apple's rule in 2.6 | Matches the trade-press description |
| Same | If the same event is defined differently in AEM and SKAN, the numbers differ; other causes of gaps are low volume, integration method and statistical modelling annotated in Ads Manager | Align event definitions and re-compare | Plausible; not on a Meta page |
| Same | SKAN campaigns show reach, impressions, clicks and spend only; only the first postback with a fine value appears; AEM campaigns support eight breakdowns (age, gender, age and gender, country, impression device, platform, platform and device, placement); Columns → Compare attribution settings shows SKAN beside AEM | Open the columns panel on a live iOS campaign | Conflicts with Meta's page on conversion metrics for iOS 14 campaigns (2.6) |
| Same | For value optimisation use at least 8 value ranges when 50–70% of budget is on Maximise Value and 16 when 70% or more | Check Events Manager's value-set screen | Meta's page gives a minimum of four ranges; the 8/16 figures are unconfirmed |
| Same | Advantage+ app campaigns cannot be filtered in Ads Manager, so name them clearly | Try the filter | Unconfirmed |
| Meta AI answer `[A]` | Deferred deep linking requires Facebook SDK integration and is used for Mobile App Install ads | Open the Meta help article on app deep links and compare | Consistent with 2.9 on deep links; not independently verified |
| Meta AI answer `[A]` | App promotion campaigns no longer need SKAdNetwork event configuration and get near real-time reporting with 1-day and 7-day click attribution | Check Events Manager for the SKAdNetwork configuration page and the reporting delay | Disagrees with Meta's SKAdNetwork pages in 2.6 (configuration in Events Manager, at least 24 hours delay, no 1-day or 7-day windows). The 1-day and 7-day click figures resemble the AEM rules in 2.7, so the answer may be describing AEM `[I]` |

Sources: F318–F348; F349, F350; F500, F462

### 4.3 AI summaries of creator videos `[A]` over `[S]`

These come from AI summaries (NotebookLM or a video "Ask" feature) of creator videos, and the account figures they quote were not checked. Use them as hypotheses only.

| Who and when | Claim | How to test it | Relation to Meta's statements |
|---|---|---|---|
| Creators, via AI summary, 2026 | Keep targeting broad; narrow audiences raise cost; go broad when the budget is limited. Another creator advises avoiding automated audience targeting to keep control | Split-test a broad ad set against a narrow one at equal budget for two weeks | Meta treats audience inputs as suggestions for these optimisations (2.2) |
| Same | Optimise for deeper events such as purchases, not installs; value optimisation is harder to scale and more volatile than app-event optimisation; strict cost caps are difficult in app promotion; a cost cap below the real install price causes limited delivery | Run install, event and value ad sets in parallel | Agrees with the volume arithmetic in 2.4; cost caps are described in [04-bidding-budget](04-bidding-budget.md) |
| Same | Do not optimise for clicks; cheap clicks often come from accidental taps; a high cost per install with cheap clicks indicates a broken store page; judge placements by installs, not click volume | Compare click-to-install rate by placement | Agrees with Meta's "not recommended" for link clicks (2.4) |
| Same | Test at least 10 video creatives per ad set; spend at least USD 100 per creative before turning it off; test at least 25 new ads a week when starting; one concept per ad set; viral content lacks conversion | Compare cost per install by creative against these rules | Meta gives a 50-ad limit and a recommendation to use many creatives, not these figures |
| Same | Deactivate Advantage+ creative enhancements to keep ads consistent (one creator); enable image generation, text enhancements and translations (another) | Run the same creative with enhancements on and off | Opposing views; see [06-creative](06-creative.md) |
| Same | Native SDKs can double-claim events across Facebook and another network; or alternatively, run native SDKs and an MMP at the same time; an MMP offers independent multi-channel attribution but costs more; one MMP is called the easiest and cheapest (vendor bias) | Run the duplicate check in 3.5 | Meta recommends an MMP; says nothing on running both |
| Same | Meta suggests its SDK over a server-side subscription tool for initial tests; one tool's Conversions API integration is "currently broken"; server events are ignored when standard client-side parameters are missing; new customers receive a Facebook anonymous ID | Check Events Manager for the events; contact the tool vendor | Not on a Meta page read |
| Same | AEM uses probabilistic attribution (identifier for vendor (IDFV) and IP address) and reports in real time; Android uses the Android advertising ID and install referrers with real-time reporting; SKAN results are delayed 24 to 144 hours and reported by the time Meta receives the data, not install time | Compare daily installs by platform against store consoles | Meta's pages state no delays; Apple's range is in 2.6 |
| Same | Meta ad console numbers are deflated compared with reality because of attribution | Compare Ads Manager installs with store referrer installs (3.4) | Agrees with the structural reasons in 3.5 |
| Same | Turn off Messenger, Threads and Audience Network placements; set the daily campaign budget at least USD 50; prefer ad-set budgets; separate campaigns for iOS and Google Play | Compare cost per install with placements on and off for 2 weeks | Meta removed the option to select placements for App promotion ad sets (2.2) but still allows excluding platforms and placements under Show more settings (this turns the Advantage+ label off; if the 5% allowance setting is on, up to 5% may still be spent on excluded placements); check the placement controls on screen |
| Same | Paid app ads initially run unprofitably while Meta gathers user data; break-even windows run 60–365 days for consumer apps; net ROAS should subtract value-added tax (VAT) and store commissions; target a cost-to-lifetime-value ratio of about 1:3 for subscription apps | Track cohort payback | Adds; agrees with the vendor LTV rule in 3.6 |
| Creator case, via AI summary | A subscription app: about USD 283,273 revenue from about USD 112,000 ad spend; store fee 15% leaves "about USD 224,000"; cost per install USD 0.34–0.50 against USD 1.00–1.50 lifetime value per install | Re-derive from the creator's data | 15% of 283,273 is 42,491, leaving 240,782, not 224,000 `[I]`; the summary does not explain the USD 16,782 difference |
| Creator test, via AI summary | A USD 400 pay-per-click test: about 300,000 impressions, 150,000 unique users over two weeks, about 7,000 link clicks, 2,400 installs, four in-app purchases worth USD 40 in total, USD 20 of extra ad revenue | Re-derive | `[I]` USD 400 ÷ 7,000 = about USD 0.057 per link click; USD 400 ÷ 2,400 = about USD 0.17 per install; revenue USD 60 against USD 400 spend |
| Creators, via AI summary | Meta ads did not perform well for hobby apps; Apple Search Ads and Google Ads beat Meta at small budgets | Compare channels over the same period | Cross-platform comparison; no Meta statement |
| Creator, via AI summary | Target tier-1 countries (US, Canada, UK, Australia, New Zealand); US traffic is the most expensive on Meta and TikTok | Compare cost per install by country | Meta publishes no country benchmark |
| Creator, via AI summary | Apple's tracking prompt should appear at the first app open | Not testable through Meta | An Apple rule |
| Creator video (How to connect app to Meta ad account in 2026), via NotebookLM `[S]` | To track app performance, assign app assets in Events Manager and link the ad account before launching | In Events Manager, check the app is listed and linked to the ad account before the campaign | Meta's pages say the app must be registered with Meta and connected to the ad account for installs to be attributed (see 2.4) |
| Creator video (Copy This Meta Ads Campaign Setup for App Installs), via NotebookLM `[S]` | Manual app campaigns can exclude ages under 25 at ad-set level, while Advantage+ campaigns need account-level app settings (minimum age) | Open the ad set targeting for each type and look for the age control | Both true under different conditions: Meta's page for iOS 14.5+ app promotion says manual set-up is not supported there, so the manual age control can apply only outside iOS 14.5+ |
| Same video `[S]` | Starting manual app install campaigns with 3 to 5 creatives per ad set is ideal because Meta concentrates spend on one or two | Run 3 to 5 creatives and read spend share per ad | Meta gives no creative count for app ad sets |
| Creator video (Copy This Meta Ads Campaign Setup for App Installs) `[S]` | Meta recommends 50 conversion events per ad set per week for the algorithm to work well | Count weekly events per ad set against 50 | Matches Meta's general 50-results learning figure |
| Same `[S]` | An initial setup with a USD 10K budget should consolidate into one campaign and one ad set; add ad sets only at enough volume, such as 100 trials per week per ad set at USD 20 per trial | Compare one versus split structure on the same total budget | Consistent with Meta's consolidation advice; the numbers are the creator's |
| Same `[S]` | Meta optimises for only one event and has visibility only up to that milestone | Check the single optimisation event in the ad set | Consistent with the one-event API form in 2.4 |
| Same `[S]` | Optimising for cheap cost per trial often targets 18 to 24 year olds who convert poorly for USD 60 to 70 a year products; tracking 3 to 5 early-funnel signals is enough as a value proxy | Break down results by age against paid conversion | Account data from one source |
| Same `[S]` | Video creatives scale on Instagram Reels with younger users; static images on Facebook Feed with older users | Placement and age breakdown by creative format | No Meta statement |
| Creator video (Copy This Meta Ads Campaign Setup for App Installs) `[S]` | On iOS, deep-funnel events such as trial-to-paid cannot be tracked in Ads Manager because of SKAdNetwork limits | Look in Ads Manager for the later event on an iOS SKAN campaign; compare with your MMP | Partly supported: Meta says SKAdNetwork limitations apply to installs and other app events on iOS 14+ |
| Creator video (Copy This Meta Ads Campaign Setup for App Installs), account data via NotebookLM `[S]` | SKAdNetwork under-reports app trials by 40% or more against the actual uplift in product analytics | Compare Ads Manager trial counts with your product analytics for the same iOS cohort | Meta says only that results are delayed, aggregated and sometimes modelled |
| Same `[S]` | Even with Meta's modelling, under-reporting is still 10 to 20% | Same test; compare before and after modelled results | Meta does not publish error rates |
| Same `[S]` | Deep-funnel events such as trial-to-paid cannot be tracked in Ads Manager on iOS | See 2.5 | Partly supported |
| Creator video (Copy This Meta Ads Campaign Setup for App Installs) `[S]` | For subscription apps, the trial start is the main in-app event to track when launching initial Meta campaigns | Compare cost per trial start to paid conversion in your product analytics | Meta lists Start Trial among optimisable events (2.4) but gives no priority advice |
| Creator video (How to connect app to Meta ad account in 2026), via NotebookLM `[S]` | To connect an app, start in Meta Business settings, open the app section, enter the app ID and verify the connection on Meta's developer platform | Follow the steps and look for the app in Events Manager | Meta says the app must be registered and connected to the ad account (see 2.4) |

Sources: F351–F448; F43–F46; F498, F468, F509, F740–F746, F494, F568–F570, F591, F607, F608

## 5. What is not known

### 5.1 What Meta does not publish (in the pages read for this knowledge base)

- **A learning threshold for app campaigns.** No Meta page read for this topic gives a threshold for install, app-event or value optimisation of its own; the only app-specific Meta thresholds are the value-optimisation purchase counts (2.4). The general figure, about 50 results in the 7 days after the last significant edit, is Meta's and is used as the best available anchor.
- **Whether manual app campaigns still exist outside iOS 14.5+.** Only the iOS 14.5+ restriction is documented; no page read after 2025 covers manual app set-up. Whether the "one ad set, one optimisation type" structure applies to unified Advantage+ app promotion campaigns is also not stated.
- **AdAttributionKit.** No Meta page read mentions it. Meta's support, and any timeline, is unknown.
- **Reporting delays.** Meta's SKAdNetwork reporting page states delays of at least 24 hours (2.6), but no Meta page gives how late AEM data appears in Ads Manager. The longer delay figures in 2.6 are Apple's mechanism as third parties describe it.
- **Meta-side reasons for gaps with an MMP.** Meta says its window is generally larger than most MMPs' and that windows differ by app event (2.8); the other reasons come from vendors (3.5).
- **Meta's supported MMP list and the event-mapping steps in Ads Manager.** Only vendors describe them.
- **Conversions API and App Events API details for app events.** The App Events API limits and privacy rules are in 2.1 and the ad-tracking flag in 2.5; the other app-event specifics belong to [02-signals](02-signals.md).
- **Retention window for app-activity custom audiences.** 1 to 180 days on the developer page; the Help Centre page gives no maximum (see [05-audiences](05-audiences.md)).
- **Advantage+ catalogue ads for apps.** Setup facts only; no performance evidence.
- **Web-to-app flows.** No Meta page found; vendor and creator opinion only.
- **Creative testing for app ads.** No controlled test; only playbooks and creator views.
- **iOS versus Android cost.** No Meta figure and no source that states its conditions.
- **Subscription events.** Meta gives no guidance on trial-start versus subscribe events; practitioner playbooks only.
- **Value rules for app campaigns.** Practitioner and press only (3.1); Meta's value-rules page was not read for this topic.
- **How Meta decides an install happened** (first open versus store confirmation) is not stated.
- **Ads Manager screens.** No account was observed for this topic, so every Ads Manager path comes from Help Centre text and may differ from what you see.

**Open points from later platform pages**

- No Meta page read gives a date for the 1,000 event-name cap, the SKAdNetwork reporting wording or the Threads app-ad rules, so the changelog table in section 8 cannot say when they took effect.
- Whether the 4 November 2026 engaged-view labelling uses the same rule as the March 2026 engage-through definition; only a partner page was found.
- Whether the SKAdNetwork 4.0 rollout has reached all accounts; Meta says only "gradually".
- No Meta page confirms a 180-day exclusion default for Adjust or Singular users; Meta's page says 90 days for Advantage+ app campaigns.
- Meta has published no documentation for a 10-event learning threshold; the vendor claim stays unverified.
- A developer page lists the minimum-ROAS bid strategy (LOWEST_COST_WITH_MIN_ROAS) as for value optimisation only, so a ROAS goal is not excluded [M] ([source](https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/overview/bid-strategy.md)); whether value optimisation excludes campaigns with bid caps is still not stated there.
- Meta AI's claim that SKAdNetwork configuration is no longer needed has no matching Meta page.
- Whether `preferred_price_range` is optional or recommended in the automotive guide (the page says both).

### 5.2 Where Meta's own pages disagree, or sources conflict, and nothing settles it

| Question | Side 1 | Side 2 | State of play |
|---|---|---|---|
| How many iOS 14+ campaigns per app | 9 campaigns per Meta App ID across up to 9 ad accounts, 5 ad sets each (developer page) | Up to 24 campaigns per app for iOS 14.5+ (Help Centre) | Neither page is dated; the lower figure is probably older `[I]`; an AI answer says "9" `[A]` and elsewhere says none is published `[A]` |
| Deferred deep links on iOS 14+ SKAN campaigns | Not available (developer page) | Supported with SDK 18.0.3 or later (Help Centre) | Undated; a 2022 vendor says unavailable then |
| Event limit under AEM for apps | 8 per web domain (older page) | 63 per app, ranges count as events (Meta's page for apps) | A Meta page states eight events per domain and 63 per app, each value-set range counting as one slot `[M]` ([source](https://www.facebook.com/business/help/378857770047703)); 63 is the app limit |
| Standard app events for optimisation | 15 (developer table) | 14 (Help Centre) | The developer table is more specific |
| Custom-event optimisation | Only in the older "App Installs" objective | Usable for app promotion | Settled: the App installs objective maps to App promotion with no changes, and custom events are usable for app promotion or sales objectives (2.4) `[M]` |
| Value optimisation attribution window | 1-day or 7-day (API page) | 1-, 7- and 28-day click; 28-day for in-app purchases only, ROAS from day 14 (Help Centre) | Help Centre probably newer; undated |
| Value optimisation signal source | SDK sends purchase events with values | Conversions API with pixel required | Settled: value optimisation needs an active integration (Conversions API, Meta pixel, Facebook SDK or MMP) plus a conversion event with value and currency (2.4) `[M]` |
| Conversion metrics for iOS 14 campaigns in Ads Manager | Installs and purchases exist but cannot be aggregated with non-iOS-14 campaigns (Meta page) | SKAN campaigns have delivery information for reach, impressions, clicks and spend, with no results figure listed (Meta page, 2.6; first an AI answer `[A]`) | The page lists no results figure; what a live account shows is still not known |
| Recent-installer exclusion | 90 days (Meta page, Advantage+ app campaigns, 2.8) `[M]` | 180 days (vendor relaying Meta, November 2025) | The 180-day default is on no Meta page read |
| Which of Meta's two Advantage+ statements describes the current product | Developer page: one ad set, one fixed optimisation, creative as the only dynamic element | Help Centre: Advantage+ set-up on the App promotion objective with manual features still available | Different products or different dates; not settled |
| Value optimisation beyond purchases | Post: rolled out June 2025 to subscriptions, content views, wishlist adds | Meta page: in-app purchase or in-app ad impression only | Meta's page is narrower; unconfirmed |
| Developer route to register an app | Developer centre, then "Run ads" (Help Centre) | Business portfolio settings, API option `[A]` | Confirm in the live account |
| 7-day and 28-day view windows | Vendor says Meta removed them in 2026 | Meta changelog: Insights API returns no data from 12 January 2026 | Two different things: the API reporting change is official; a change to the ad-set attribution setting for apps is not documented |

### 5.3 Waiting for verification

- Whether the "Advanced Data Sharing" setting, the SKAdNetwork 4 account toggle in Events Manager and the Meta MMP alignment of November 2025 exist as described.
- Whether the 29% value-optimisation claim and the 20% exclusion-window claim have Meta pages with methods.
- Whether value rules are available for app campaigns in the form practitioners describe. A Meta page says maximise value of conversions can also optimise app promotion campaigns for purchase values `[M]` ([source](https://www.facebook.com/business/help/296463804090290)), and another says the 28-day click window is for in-app purchases only and used for ROAS from day 14 `[M]` ([source](https://www.facebook.com/business/help/330074040129013)).
- Whether 28-day click applies to other app campaigns, and whether the Incremental setting applies to app campaigns. A Meta page states iOS 14+ app install campaigns using Meta attribution report 1-day or 7-day click, and iOS 14+ re-engagement campaigns report 1-day attribution depending on the setting `[M]` ([source](https://www.facebook.com/business/help/460276478298895)).

## 6. Check yourself

1. **Your app campaign shows zero installs, yet link clicks are rising. Name the three things to check, in order, and what the campaign is doing meanwhile.**
   Check that the app is registered with Meta (developer centre, "Run ads"), that the SDK (or a partner) is correctly implemented, and that the app is connected to the ad account. If any is missing the campaign optimises for link clicks and the install metric shows zero `[M]` (2.1).

2. **An app's cost per purchase is USD 40 and the weekly budget is USD 1,400. Can one ad set optimised for purchases leave the learning phase? What would you change?**
   No. 1,400 ÷ (40 × 50) = 0.7 ad sets: the budget cannot buy 50 purchases a week. An ad set needs about USD 286 a day. Options are a bigger budget, one ad set only, or a more frequent event such as add to cart or trial start, accepting that the system will then find people likely to do that event, not the purchase `[M]` `[I]` (2.4).

3. **Why can an ad set optimised for "Subscribe" cost more per trial but less per paying user than one optimised for "Start Trial", according to one vendor? What kind of evidence is it?**
   Because the system finds people likely to do the event you ask for: Start Trial finds people who start trials, Subscribe finds those who pay. The figure comes from one vendor's report, whose text and chart disagree, and is vendor evidence, not a Meta statement `[I]` `[P]` (2.4, 3.6).

4. **What is the difference between SKAdNetwork and Aggregated Event Measurement, and can one iOS 14+ campaign use both?**
   SKAdNetwork is Apple's system: delayed, coarse, thresholded postbacks with a 63-event limit. AEM is Meta's own privacy-limited measurement, integrated through the Facebook SDK. A campaign uses one or the other (`campaign_attribution` is `SKADNETWORK` or `AEM`) `[M]` (2.5–2.7).

5. **An iOS 14+ SKAN campaign shows few results after two days. Is it failing? Give two reasons it may not be.**
   Not necessarily. Apple's design delays postbacks by 24–48 hours (first window) or up to 144 hours (later windows) and thresholds data by crowd size, so early data is incomplete. Meta's own SKAdNetwork reporting page states delays of at least 24 hours `[M]`; the Apple delays above are the mechanism as third parties describe it `[P]` (2.6).

6. **Meta shows 500 installs, your measurement partner 430, the app store 410. What is the first thing to establish before deciding which is right?**
   That the three count by different rules (attribution windows, view-through credit, winner-takes-credit across networks, dates, time zones), so a gap is expected; then check for duplicate event logging if both the SDK and the partner send events `[M]` `[P]` (2.8, 3.5). A 14% gap between Meta and the partner is inside the range one vendor calls normal, which is not a Meta tolerance `[I]`.

7. **A colleague says "just start with a manual campaign for the iPhone launch". What does Meta's Help Centre say, and what does the colleague's advice most likely refer to?**
   For iOS 14.5+ app promotion, manual set-up is not supported; only Advantage+ set-up is available `[M]`. The advice most likely predates that, or refers to Android or smaller budgets, where practitioners still describe manual campaigns (3.2).

8. **Your tracking deep link gives you install counts. Why does Meta advise against measuring with it?**
   It does not attribute installs or app events accurately, covers only seven days, counts clicks only (so view-then-install is lost) and cannot attribute cross-device installs `[M]` (2.8).

9. **Which statements in this module come from Meta's AI assistant or from AI summaries of videos, and how should you treat them?**
   Those in section 4.2 and 4.3. They are unverified answers, some of which conflict with Meta's pages (for example the claim that traffic, engagement, leads and sales objectives cannot be used for app ads). Treat them as hypotheses to test.

10. **What is the maximum number of different event names an app can have under the App Events API, and what happens at the cap?**
   1,000. After that no new event types are logged, and logging can return an invalid-parameter error. Keep names few and put variable detail in parameters.

11. **What is a value set, and how many event slots does it use?**
   At least four distinct, consecutive, non-overlapping purchase ranges, each with a minimum and maximum. Each range uses one of the 63 priority-ID slots, so a value set uses at least four.

12. **What did Meta begin doing on 4 November 2026 for iOS app installs measured through AEM?**
   It began labelling previously unlabelled view-through claims as "engaged views" (a video view of at least 5 seconds followed by an app conversion with no click). A partner reports Meta does not expect this to change Ads Manager reporting.

13. **Which SKAdNetwork 4.0 postback does Ads Manager show, and where do later windows appear?**
   Only the first postback, which carries a fine conversion value. Events from the second and third postback windows are reported as coarse conversion values in the Ads Insights API.

14. **What is the minimum delay Meta states for SKAdNetwork reporting, and how are results dated?**
   At least 24 hours, and results are dated by when they reach Meta, not when they occurred.

15. **Which three events do automotive ads require?**
   Search, ViewContent and AddToWishlist, sent by the Meta pixel on a website or the SDK in an Android or iOS app.

## 7. Connects to

- [02-signals](02-signals.md): app events travel through the Conversions API, the SDK or an MMP; the 2.1 route choice and the event quality ideas there apply. The on-device web setting there is separate from app measurement. Later changes to signals and event sending are recorded there too.
- [03-campaign-structure](03-campaign-structure.md): the Advantage+ definition and the staged retirement of the legacy campaign types carry over to App promotion.
- [04-bidding-budget](04-bidding-budget.md): bid strategies, the goal-based starting values and the learning arithmetic apply to app optimisation with the iOS 14+ constraints in 2.4. Later changes to bidding and budget that bear on value optimisation are recorded there.
- [05-audiences](05-audiences.md): audience suggestions versus controls; custom audiences from app events (2.10).
- [06-creative](06-creative.md): creative testing and fatigue; app-specific formats in 2.11.
- [07-catalog-commerce](07-catalog-commerce.md): the catalogue used by Advantage+ catalogue ads for apps.
- [10-measurement](10-measurement.md): attribution settings, the dates conversions are reported on, incrementality tests and why view windows changed. The engage-through definition, which bears on the engaged-view labelling in 2.7, is recorded there too.
- [11-diagnostics](11-diagnostics.md): waiting times, scaling steps and reading gaps between systems.
- [13-policy-privacy](13-policy-privacy.md): ATT and Apple's rules in the wider consent and data-use picture; sensitive data in app events.
- [14-glossary](14-glossary.md): the terms defined in section 1.

## 8. Changelog

What changed in this module after its first check, newest first. A statement the module no longer makes is listed with what replaced it, the date of the page reading that replaced it and its source (F numbers are resolved in `research/source-maps/09-app.json`).

### 2026-12-05: later platform pages

**Statements replaced**

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| 2.2, 5.1 | Performance goals, listed on Meta's "About performance goals" page: "the conditions on each were not read"; whether every goal is offered inside Advantage+ app campaigns was left to a separate Help page covered in 03 | A Meta page lists the goals (app events, app installs, value of conversions, link clicks); another gives Advantage+ app campaigns four goals with targeting conditions and primary KPIs | Meta Help Centre pages linked in 2.2 |
| 2.4, 5.2 | Value optimisation signal source: "Both may apply to different integrations" | Value optimisation needs an active integration (Conversions API, Meta pixel, Facebook SDK or MMP) plus a conversion event that sends value and currency | Meta Help Centre page linked in 2.4 |
| 2.4, 5.2 | "Whether custom-event optimisation is limited to the older "App Installs" objective or open to App promotion is a point where Meta's pages differ" | The App installs objective maps to App promotion with no changes; custom events are usable for app promotion or sales objectives | Meta Help Centre pages linked in 2.4 |
| 2.4 | Heading "Value sets (SKAdNetwork only)" | Value sets also exist for website purchase events prioritised in the AEM configuration; app purchase events use the SKAdNetwork configuration, and value sets need not be enabled for app events sent through AEM | F510–F525, F528–F535 |
| 2.6, 5.1, 6 | "Meta's pages give no delay figure for Ads Manager"; "Meta states no delay of its own" | Meta's SKAdNetwork reporting page states delays of at least 24 hours and dates results by when they reach Meta | F459–F461, F548–F562 |
| 2.6, 5.2 | Meta's page implies SKAN campaigns carry conversion metrics that cannot be mixed with other campaigns'; an AI answer says SKAN campaigns show only reach, impressions, clicks and spend; "The two are not reconciled" | A Meta page lists delivery information (reach, impressions, clicks and spend) for SKAN campaigns and no results figure; what a live account shows is still not known | Meta Help Centre page linked in 2.6 |
| 2.8, 5.1 | "Meta's pages describe no further Meta-side reasons (section 5)" for gaps with an MMP | Meta states that its attribution window is generally larger than most MMPs', which can explain higher install counts in Ads Manager | F593 |
| 2.1, 2.5, 5.1 | "Only the opening sections of the SDK pages were read", so Conversions API and App Events API details for app events were not covered | App Events API limits and privacy rules are in 2.1 and the ad-tracking flag rule in 2.1 and 2.5; other app-event details are still not known | F449–F451, F541; Meta page linked in 2.5 |
| 5.2 | Event limit under AEM for apps: "the scope of the 8 is not reconciled" | A Meta page states eight events per domain and 63 per app, each value-set range counting as one slot | Meta Help Centre page linked in 5.2 |
| 5.2 | Recent-installer exclusion of 90 days rested on an AI answer `[A]` | A Meta page says Advantage+ app campaigns apply a 90-day exclusion window automatically; the 180-day default is still on no Meta page | F592–F606 |
| 5.3 | "Whether ROAS goals and value rules are available for app campaigns" in the form practitioners describe | Maximise value of conversions can optimise app promotion campaigns for purchase values; value rules for apps in the form practitioners describe are still not known | Meta Help Centre pages linked in 5.3 |
| 5.3 | "Whether 28-day click windows and the "Incremental" attribution setting apply to app campaigns" | iOS 14+ app install campaigns using Meta attribution report 1-day or 7-day click, and iOS 14+ re-engagement campaigns report 1-day attribution; 28-day click for other app campaigns and the Incremental setting are still not known | Meta Help Centre page linked in 5.3 |

**Added**

Meta's pages and the trade sources below were read again on 2026-12-05. Most Meta pages carry no change date, so the table says "not dated" rather than guessing. An item listed here was not recorded before; that does not prove Meta changed the page after 1 December 2026.

| Date | What changed | Where it matters (section) | Tag |
|---|---|---|---|
| 27 October 2025 | A measurement partner (Singular) began rolling out **view-through** results for iOS app promotion campaigns that qualify for Aggregated Event Measurement (AEM), reporting up to 1 day of view-through for install events. | 2.7 | `[P]` |
| 4 November 2026 (expected finished by end of November 2026) | Meta began labelling view-through claims that had no label as **engaged views** for iOS app installs measured through AEM. A qualifying engaged view is a video view of at least 5 seconds followed by an app conversion with no click. Meta does not expect the relabelling to change Ads Manager reporting. A partner (Branch) reported this on 9 November 2026. | 2.7 | `[P]` |
| Not dated | An app can have at most 1,000 different app event names; after that no new event types are logged. | 2.1 | `[M]` |
| Not dated | The app's own ad-tracking opt-out setting must persist across launches; for opted-out users the install or conversion event is used for reporting only, not for optimisation. | 2.1, 2.5 | `[M]` |
| Not dated | Meta is rolling out support for SKAdNetwork version 4.0 gradually, so some accounts may not have it. With 4.0, A/B tests are available only at campaign level, and Ads Manager shows only the first postback. | 2.6 | `[M]` |
| Not dated | SKAdNetwork reporting delays are at least 24 hours, and results are dated by when they reach Meta. | 2.6 | `[M]` |
| Not dated | Meta states that its attribution window is generally larger than most mobile measurement partners', which can explain higher install counts. | 2.8 | `[M]` |
| Not dated | API rules for app ads on Threads (placements, creative fields, unsupported formats). | 2.3 | `[M]` |
| Not dated | A new page lists three required events for automotive ads (Search, ViewContent, AddToWishlist). | 2.12 | `[M]` |
| Not dated | A Meta AI answer says app promotion campaigns no longer need SKAdNetwork event configuration and get near real-time reporting. No Meta page read says this, and the SKAdNetwork pages in 2.6 say it is configured in Events Manager. | 2.6 | `[A]` |

Sources: F449–F451, F459, F460, F462–F465, F467, F501, F558, F559, F579, F589, F593, F609
