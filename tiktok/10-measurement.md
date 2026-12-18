# 10 — Measurement

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-18 (T-02 part 4: 32-day default window confirmed on the supported dimensions page, 180-day metric list, Native Growth windows and SKAN wording added; earlier: consistency sweep part 2: split-test level scoped to Experiment manager; repeated SAN sentence replaced by a pointer); earlier: 2026-12-18 (T-02 part 3: reporting API counting times and windows, engaged view definition and SKAN metric set added from the developer report pages; T-14: a short section on media mix modeling added at the end of 2.1; T-11: page dates added to the three flagged wording differences; modeled web and SKAN conversions, Google Analytics causes and AdAttributionKit added at the end of sections 2.5 and 2.6; earlier on 2026-12-05: 2 statements that said something was not known corrected from platform pages) · Corrected on: 2026-12-17 (§2.8 said no Conversion Lift page exists; the page About Conversion Lift Study exists and is cited in §5; its facts are now in §2.8)

**Where this sits:** Signals (module 02) feed conversions into TikTok, and bidding and delivery (modules 01 and 04) act on them. This module asks the next question: how much of what the reports show did your ads actually cause, and why do different reports disagree?
**Read first:** [01 — How delivery works](01-system-model.md), [02 — Signals](02-signals.md)
**After this you can:**
- Choose click, view and engaged-view attribution windows for an ad group and read the conversions each setting produces.
- Explain why TikTok Ads Manager, an MMP, Google Analytics and Seller Center show different numbers for the same sales.
- Read SKAN 4.0 postback timing and know when the data is ready.
- Set up a fair split test and a holdout comparison, and work out the lift from the result.
- Use a post-purchase survey as a second opinion on where customers found you.

## 1. The idea in plain words

Imagine you run a small shop and you pay for an ad. A week later, a customer buys. Did the ad bring that customer in? Maybe. Or maybe that customer had heard of you from a friend and was coming anyway, and the ad just happened to be on their screen the day before.

Advertising reports work like a clerk with a rulebook. The clerk looks at each sale, checks whether the buyer saw or tapped one of your ads recently, and writes the ad's name on the sale. The rulebook says how recent "recently" is, and what kind of contact counts: a tap, a glance, or a proper watch. Change the rulebook and the same sales get different names written on them. That is why TikTok, your app tracking partner, your website analytics and your shop dashboard rarely agree. Each has its own clerk and its own rulebook, and none of them is lying.

But there is a bigger catch. Even a perfect clerk only tells you who bought after an ad. It cannot tell you who would have bought anyway. To learn that, you need a different kind of test: show the ad to one group of people, hold it back from a similar group, and compare. The gap between the two groups is the real effect of the ad.

So measurement has two jobs that beginners often mix up. The first is reading the clerk's reports correctly: knowing the rules, matching the settings, and understanding why numbers differ. The second is running proper tests when you need to know what the ad truly added. You can also ask customers directly, with a short survey after they buy, which gives a third view that does not depend on tracking at all.

A beginner should care because budget decisions follow these numbers. If you treat the clerk's count as proof of cause, you may pour money into ads that mostly take credit for sales that were already happening, or cut ads that quietly start the journey for sales credited elsewhere. This module gives you the habits to avoid both mistakes.

### Key terms used in this module

- [**attribution**](14-glossary.md#attribution): the rulebook that decides which ad or channel gets credit for a conversion. It is bookkeeping and does not test whether the person would have converted anyway. [I]
- [**attribution window**](14-glossary.md#attribution-window): the longest time after an ad touch during which a conversion can still be credited to that ad, also called a lookback window; it is set per touch type and locked once an ad group is published. [M]
- [**click-through**](14-glossary.md#click-through): credit given when the person clicked the ad and then converted within the window (CTA). [I]
- [**view-through**](14-glossary.md#view-through): credit given when the person viewed the ad without clicking and then converted within the window (VTA). [M]
- [**engaged view**](14-glossary.md#engaged-view): a view where the person watched at least a minimum amount of the ad, at least 6 seconds or the full video if shorter; it is the basis of engaged view-through attribution (EVTA). [M]
- [**incrementality**](14-glossary.md#incrementality): the conversions that exist because of the ad, over and above what would have happened without it. [I]
- [**lift**](14-glossary.md#lift): the measured size of the incremental effect, found by comparing exposed people with a comparison group. [I]
- [**holdout**](14-glossary.md#holdout): the comparison (control) group that is kept from seeing the ad so the effect can be measured. [I]
- [**MMP**](14-glossary.md#mmp): mobile measurement partner, an independent third-party service that tracks app installs and in-app events and mostly credits the last click while removing duplicates across networks. [M]
- [**SKAN**](14-glossary.md#skan): SKAdNetwork, Apple's privacy-preserving system in which Apple sends the ad network a limited, delayed message (a postback) instead of showing who installed; SKAN 4.0 has three windows and three postbacks. [I]
- [**experiment**](14-glossary.md#experiment): a deliberate split of people or campaigns into groups where one thing changes and outcomes are compared; unlike an attribution view, it can show cause. [I]
- [**post-purchase survey**](14-glossary.md#post-purchase-survey): a short question shown to a customer right after buying, such as how they heard about you, which records their own answer rather than a tracker's guess. [I]

## 2. Mechanics

### 2.1 The measurement problem

#### Why a conversion after an ad view is not proof the ad caused it

A **conversion** is the action you want a person to take after meeting your ad: buying, installing an app, sending a contact form. Advertising platforms count conversions, but counting a conversion is a different job from knowing why it happened. [**Attribution**](14-glossary.md#attribution) is the rule a reporting system uses to decide which ad (or which channel) receives the credit for a conversion. Attribution is bookkeeping: it follows a rule, and the rule does not test whether the person would have converted anyway. [I]

Here is a plain example. [I] Suppose 1,000 people watch your ad in a week and 30 of them buy within seven days. A report that credits every purchase made after a view shows "30 conversions". Now suppose that, without the ad, 20 of those same 1,000 people would have bought anyway because they already knew the brand. Then the ad caused only 10 extra purchases (30 − 20 = 10), which is one third of what the report shows. The report is not wrong about what it counted. It answers "who converted after an exposure?", while the business question is "how many conversions happened that would not have happened otherwise?" Those are two different questions.

The second question is called [**incrementality**](14-glossary.md#incrementality): the conversions that exist because of the ad, over and above what would have happened without it. The measured size of that effect is the [**lift**](14-glossary.md#lift). To measure it, you compare people who could see the ad with a comparison group who were kept from seeing it. That comparison group is the [**holdout**](14-glossary.md#holdout) (also called a control group). The whole arrangement, where you deliberately split people or campaigns into groups, change one thing, and compare outcomes, is an [**experiment**](14-glossary.md#experiment). Sections 2.7 and 2.8 explain how the platform's own tools run experiments and lift studies. [I]

Sections 2.1 to 2.6 and 2.10 cover attribution: how the credit rule works, which settings change it, and why different reports disagree. They do not tell you about cause; they tell you what each system counted under its rule. [I]

#### How TikTok credits a conversion

TikTok reporting uses last-touch attribution: a conversion is credited to the last ad the user interacted with before converting. [M] A "touch" can be a click, a view, or (where available) an engaged view, and each conversion is credited to only one of those touch points. [M] Sections 2.2 and 2.3 define each touch type.

Last-touch hides earlier exposures. TikTok's attribution analytics therefore also shows assisted conversions, which are conversions where TikTok was a touchpoint but not the last interaction. In the sample view on the help page, about 302.8 thousand assisted conversions, about 15 percent, were not the last interaction. [M] Conversions where TikTok was the last interaction before the conversion are called Referred Conversions. [M] The same help page says Google recommends keeping or raising TikTok spend when assisted conversions are high, even if last-click results look lower. [M] (The page does not explain the reasoning behind that recommendation.)

#### Three systems, three ways of counting

The reports you compare in practice are produced by different systems with different rules, which is the root of most disagreements covered in 2.5:

| System | How it finds and credits a conversion |
|---|---|
| TikTok Ads Manager | Matches conversions to ads with many matching methods, including email, phone, IP address and user agent (UA, the text a browser or app sends to describe itself). [M] |
| Google Analytics | Uses cookies and UTM trackers (UTM parameters are labels added to a link's web address so an analytics tool knows the traffic source); some channels receive modeled conversions, meaning estimated ones. [M] |
| Mobile measurement partner (MMP) | An [**MMP**](14-glossary.md#mmp) (mobile measurement partner) is an independent third-party service that tracks app installs and in-app events for an advertiser. MMPs mostly credit the last click and remove duplicates across ad networks. [M] |

Sources: F1, F3, F6, F20, F21, F55, F92, F121

#### What you need in place before any of this works

- Website attribution needs a TikTok Pixel (a small piece of code) installed on the website. [M]
- App attribution needs an app created in Event Manager and connected to an MMP. [M] The help pages describe three app integration types: MMP integration, TikTok SDK integration (SDK means software development kit, code inside the app) and TikTok App Events API integration. [M]
- The Self-Attributing Network (SAN) is a newer setup in which TikTok itself records and credits app conversions, described in 2.2. An app on SAN integration shows a "SAN enabled" label in the data sources view. [M] On the day an app moves to SAN, conversions and clicks may fluctuate because attribution changes, and the help page says this is expected. [M]
- Install attribution is counted by activation time, which may not match the click time or the billing time. [M]
- For Shop Ads, orders are attributed through the Shop ID, not a product ID, and it does not matter whether the creator involved is an affiliate or not. [M]
- To use analytics parameters on catalog landing pages and ad-level URLs, turn on the Automatically add URL parameters option. [M] This option appears in the streaming ads setup, and the help page for it also says attribution windows are set under Attribution settings in More options. [M]

#### Settings lock and window comparison

Attribution settings are locked once an ad group is published. To use different windows or a different event count, you must create a new ad group. [M] You cannot go back and edit a live ad group to test a different window. [I]

TikTok strongly recommends turning on view-through attribution to give a fuller view of ad value and more conversion data for optimization. [M] To choose among windows, the Conversion Insights tool can compare performance across attribution windows for a campaign. [M]

#### Common mistakes

1. Treating "conversions attributed to the ad" as "conversions caused by the ad". [I]
2. Comparing TikTok with an MMP or analytics tool without making sure both use the same attribution model; the help page says the model should be the same in both. [M]
3. Changing the window mid-flight, which is not possible on a published ad group (see above) and, for existing events, does not update the past (see 2.2). [M]

#### Media mix modeling as a separate route
TikTok also offers data for media mix modeling, a statistical model that works on totals over time rather than on single conversions, so it sits beside attribution and lift tests and does not replace either. [I] The Help Center says paid and earned data capabilities are accessible only from the MMM pipeline, and gives paid history of 4 years and earned history since 1 July 2023. [M] The blog post of 7 October 2025 presents MMM as a way to measure beyond last-click attribution and suggests Assisted Conversions in attribution analytics as the first step for advertisers who rely mainly on TikTok, TikTok Shop and one other channel. [M] How to request the data is in [24, 2.7](24-reporting-brand-measurement.md#27-media-mix-modeling-data), and the maths page [TikTok data for media mix models](maths/mmm-data.md) lays out what the pages state and leave out. [I]

Sources: F4, F5, F10, F11, F12, F13, F14, F16, F17, F18, F19, F22, F23, F24, F370–F372

### 2.2 Attribution windows and settings

#### What an attribution window is

An [**attribution window**](14-glossary.md#attribution-window) (also called a lookback window) is the maximum time after an ad touch during which a conversion can still be credited to that ad. TikTok credits a conversion to an ad when the click or impression happened within the lookback window set on the platform. [M] With a 7-day click window, for instance, the user has 7 days from the click to complete the conversion. [M]

The window is per touch type. Three touch types matter:

- [**Click-through attribution**](14-glossary.md#click-through) (CTA): the person clicked the ad, then converted within the window. [I]
- [**View-through attribution**](14-glossary.md#view-through) (VTA): the person viewed a TikTok ad without clicking, then converted within the window. [M]
- Engaged view-through attribution (EVTA): the person watched at least a minimum part of the ad without clicking, then converted within the window. Defined fully in 2.3. [M]

Why windows exist: without a limit, any purchase ever made by anyone who once saw the ad would be credited to the ad. A short window credits only conversions soon after exposure; a long window credits more, including slower decisions, but also more conversions that would have happened regardless. [I] Neither is "correct". The choice should match how long your customers usually take to decide. [I]

#### Options by setting

Different help pages list different option sets, and no page explains the differences side by side. The table gives each as the page states it.

| Where | Click-through | View-through | Engaged view | Source page |
|---|---|---|---|---|
| Ad group level, general | 1, 7, 14 or 28 days | Off, 1 day or 7 days | Not listed on these pages | "Attribution settings at the ad group level"; "About attribution windows at the ad group level" |
| New ad groups after moving to the Self-Attributing Network (app) | 1 or 7 days | Off or 1 day | 1 or 7 days | "About the attribution window on TikTok Ads Manager" |
| App campaigns, engaged view | not stated | not stated | 1 day and 7 days | "About attribution windows at the ad group level" |
| Offline conversions | 28, 14, 7 or 1 day | 7 or 1 day | not stated | "About offline conversions" |
| Lead optimization goal (default) | 7 days | 1 day | not stated | "About the Lead optimization goal" |
| TikTok Shop Ads (orders) | within 7 days of a click | within 24 hours of a view | not stated | "About TikTok Shop Ads attribution" |
| Seller Center ad reports (default) | 7 days | 1 day | not stated | "About ads metrics in Seller Center" |
| Automotive web campaigns (recommended) | 28 days | 1 day | not stated | "Best practices for automotive ads" |

[M] The help pages do not say whether the 14- and 28-day click options are unavailable on SAN app ad groups or whether the pages describe different campaign types. Check the options that Ads Manager shows for your own ad group. [I]

The help pages also say you can customize the window (for example 1-day or 7-day) during campaign setup, [M] and that the window for an app campaign is changed in attribution settings in Ads Manager. [M] The window, once the ad group is published, is locked (2.1). [M] Changing a window does not update past TikTok events. [M]

#### How to set the window for an ad group

1. Create the campaign and open the ad group step in Ads Manager. [I]
2. Find Attribution settings. When signals (conversion data from your pixel or events) are set up, attribution windows are set under Attribution settings in More options. [M]
3. Pick the click-through window and the view-through window (and engaged view where offered) from the options in the table above. [M]
4. For app optimization, choose the event count method: Once counts only one event per ad interaction within the window, Every counts many events per ad click within the window. [M] Every is used for app event optimization (AEO) on the purchase event and for value-based optimization (VBO); Once is used for Install plus AEO on non-purchase events. [M]
5. Publish. The settings now cannot be changed; a new ad group is needed for different values. [M]

The event count methods can also be reviewed in Events Manager: go to Assets, click Event, then select Click on your App to view in-app events and set event statistic methods. [M]

#### Default values

- Install or first-open conversions: tracked for 7 days after a click or 1 day after a view; in-app conversions: 90 days after install or app open. [M]
- Lead optimization goal: 7-day click and 1-day view, adjustable. [M]
- Seller Center ad reports: 7-day post-click or 1-day post-view unless you customize. [M]
- Streaming and automotive: see 2.11.

#### Worked customer journeys

Each journey uses the 7-day click, 1-day view setting from the defaults above. [I] The dates are invented for illustration. [I]

1. Click, then purchase on day 5. The person clicks the ad on Monday and buys the next Saturday (5 days later). Inside 7 days, so it is credited as a click-through conversion. [I]
2. Click, then purchase on day 9. Same click, purchase 9 days later. Outside 7 days, so TikTok does not credit it. Under a 14-day click window the same purchase would be credited. [I]
3. View only, purchase 20 hours later. The person watches the ad, does not click, buys 20 hours later. Inside the 1-day view window, so it is credited as view-through. With view-through off, no credit. [I]
4. View, then click, then purchase. Each conversion is credited to only one touch point (2.1), and for Shop Ads clicks take precedence over views (2.11). [M]
5. Ad click on day 0, return and buy within 24 hours. A help page uses this case to explain that TikTok records a conversion in Ads Manager when the person returns and converts within 24 hours of the click. [M]

#### Windows in Conversion Insights

Conversion Insights (the attribution analytics area) filters by ad impression time by default; its real-time option uses the time the actual event happens. [M] Opening Conversion Insights shows the Overview page by default. [M] The GMV (gross merchandise value, total sales value) metric broken out by attribution window appears after you select a specific campaign; the account-level table shows only the current window. [M]

#### Windows set in outside tools

- Most MMPs let you set click-through lookback windows from 1 to 30 days and view-through windows from 1 to 48 hours (as stated on the page about reporting discrepancies). [M]
- The page on view-through attribution says most MMPs offer a view-through window of 1 to 24 hours. [M] These two pages disagree on the upper limit for view-through (48 hours versus 24 hours). The 48-hour page (reporting discrepancies) is dated April 2025 and the 24-hour page (view-through attribution) February 2025; neither says it replaces the other. [M]
- AppsFlyer view-through attribution can be enabled, including via probabilistic modeling, with the window optionally extended from 1 day to 7 days. [M]
- The Ads Manager attribution window should match the MMP window to reduce differences (see 2.5). [M]

#### Automated rules and the SKAN window

On SKAN app campaigns (2.6), automated rules use the 0-2 days window by default only when no window was previously selected, and they do not change a window you selected manually. [M] A longer window means the campaign takes longer to become available again after pausing. [M]

#### View-through advice and risk

TikTok recommends a 24-hour (1 day) view-through window to capture conversions within 24 hours of ad impressions. [M] Turning view-through off suddenly may cause performance swings for a few weeks while the system adapts to the changed signals. [M]

#### Where the window shows up in reports

- Ads Manager custom columns can split conversions into VTA, CTA and EVTA. [M]
- The VTA Conversions metric counts conversions attributed to an ad impression, based on impression time. [M]
- Assisted metrics use a fixed 28-day lookback: assisted add-to-cart counts shop add-to-cart actions attributed to your ads within 28 days before the action; assisted ROAS (return on ad spend, revenue per unit of spend) measures return for purchases attributed to your ads within 28 days before purchase; assisted purchases counts purchases from people exposed to your ads within 28 days before purchase. [M]
- Audience-based shop counts (shop buyers and visitors) use the same 28-day exposure lookback, with inactivity filters of 90 or 180 days: buyers inactive for 90 days who saw your ads within 28 days before purchase, and likewise for 180 days; visitors inactive for 90 or 180 days who saw your ads within 28 days before the visit. [M]

#### Counting times and windows in the reporting API (added 2026-12-18, T-02 part 3)
- Basic reports offer each conversion count twice: by ad impression time (for example conversion, result and app_install) and by the time the conversion happened (real_time_conversion, real_time_result and real_time_app_install) [M]. This matches the Ads Manager Real-time columns above.
- Without the minis_id dimension, basic report data defaults to a 32-day attribution window; with minis_id (synchronous mode only) some metrics use 180 days [M]. The 180-day list covers conversions, cost per conversion and conversion rate, plus TikTok paid purchase, checkout initiation, add to cart, launch and subscription fields [M]. The supported dimensions page states the 32-day figure only inside the minis_id entry and names no other default window [I]. That page describes minis_id only as "group by minis ID", so what a minis ID is stays unstated [I].
- Attribution metrics are split by touch type: vta_ (view-through, from an ad impression), cta_ (click) and evta_ (engaged view). EVTA fields work only with the dimensions advertiser_id, campaign_id, adgroup_id, ad_id and stat_time_day [M]. The view and click registration and in-app purchase counts are described as based on information from your measurement partner [M].
- On-site purchase value and ROAS fields count purchases within hours of the click: day 0 is 24 hours, day 1 is 48, day 2 is 72, day 6 is 168, day 13 is 336, day 29 is 720; separate "calendar day" fields run to the end of the day [M]. App day 0, 2 and 6 fields count 24, 72 and 168 hours from app install [M]. Native Growth purchase and ad revenue fields (with ROAS) and subscribe value fields reach further, to days 20, 27, 29 and 31 at 504, 672, 720 and 768 hours of a click [M].
- In DSA reports for Dynamic Showcase Ads, unique in-app events are counted by ad impression time but total counts are counted by when you were billed [M].

#### Common mistakes

- Assuming one window is right for every product. Longer-consideration purchases need a window that fits them (see the hypotheses section on a 7-day window). [I]
- Comparing results across ad groups that use different windows without noting it. [I]
- Forgetting that an ad group's window cannot be edited after publishing. [M]

Sources: F12, F16, F30, F31, F32, F33, F34, F35, F36, F37, F38, F39, F40, F42, F43, F48, F50, F51, F52, F53, F54, F56, F57, F58, F59, F63, F64, F73, F74, F75, F86, F92, F118, F119, F122, F123, F124, F223, F224, F225, F243, F261, F262, F263, F264, F270, F282, F23, F305, F343, F374, F375, F376, F377, F378, F379, F380, F381, F382, F389, F394–F395, F399–F402

### 2.3 Engaged view-through attribution

#### What it is

[**Engaged view**](14-glossary.md#engaged-view) means the person watched at least a minimum amount of the ad. Engaged view-through attribution (EVTA) credits an ad for a conversion when the user watched at least 6 seconds of the ad (or the full duration of videos shorter than 6 seconds), without clicking, and then converted within the attribution window. [M] The Self-Attributing Network page (April 2025) describes it as watching more than six seconds; the page about EVTA itself (November 2026) says at least 6 seconds. [M] Use "at least 6 seconds" as the more specific and newer statement. The reporting API defines its engaged_view metric (6-second focused views) more broadly: a play of at least 6 seconds, a full play if the video is shorter, or at least 1 engagement within the first 6 seconds [M]. The page does not say that this metric is what triggers EVTA credit, so the rule above stands; the EVTA help page read on 2026-12-18 does not mention the engagement alternative [I].

Why it exists: plain view-through attribution counts a "view" even when someone scrolled past in a moment. EVTA sets a minimum viewing time, so the credit goes only to people who watched. [I]

#### When it applies

- EVTA is available for app promotion, lead generation and sales objectives. [M]
- App promotion campaigns need the app to have transitioned to the Self-Attributing Network (SAN) first. [M] The transition itself adds engaged view-through attribution to the app's options. [M]
- For app campaigns, EVTA offers 1-day and 7-day windows. [M]

#### How the credit is counted

- EVTA conversions are counted in the Conversions column according to the attribution settings you set when creating a campaign. [M]
- Each conversion is credited to only one touch point: a click, a view, or an engaged view. [M]
- In MMP reporting, EVTA conversions appear as click-through conversions, because the MMP only recognizes click or view touchpoints. [M] This is one reason Ads Manager and MMP reports can show different splits.

Worked example. [I] With a 7-day EVTA window, a person watches 8 seconds of the ad on Monday, does not click, and installs the app on Thursday. Ads Manager shows this install under EVTA. The MMP, which has no "engaged view" category, shows the same install as a click-through install.

#### How to see EVTA numbers

Add the EVTA metric in Campaigns > Custom table > Custom columns, search EVTA, select the metrics and click Confirm. [M]

#### Limits

- Needs SAN for app promotion. [M]
- Click, view and engaged view share one credit per conversion. [M]
- Not a measure of cause (2.1). [I]

Sources: F46, F86, F87, F88, F89, F90, F91, F92, F93, F94, F344, F345, F373

### 2.4 Lead optimization goal and attribution

#### What the goal is

A **lead** is a person who has shown interest by giving contact details. The Lead optimization goal asks the delivery system to find more people likely to become leads, using lead signals as the conversion event. [I] Leads are reported as Conversions and Cost per Lead as Cost per Conversion in Ads Manager. [M]

Why attribution matters here: leads are reported with the same last-touch rule as other conversions. A lead is credited to the last ad the user interacted with. [M]

#### Requirements

1. Region: the goal is available only in certain regions. The TikTok account, the ad account and the campaign targeting countries must all be in the supported list. [M]
2. Auto lead capture must be turned on before the goal can be used. [M]

Supported countries as of December 2026, as the help page lists them: [M]

| Region | Countries and territories listed |
|---|---|
| Asia Pacific | Singapore, Malaysia, Philippines, Thailand, Vietnam, Indonesia, Cambodia, Japan, Australia, New Zealand, Taiwan, Hong Kong, Lao PDR, Myanmar |
| Latin America | Argentina, Brazil, Chile, Colombia, Peru, Ecuador, Bolivia, Guyana, Paraguay, Uruguay, Venezuela, Belize, Costa Rica, Dominican Republic, El Salvador, Guatemala, Honduras, Nicaragua, Panama, Mexico |
| METAP (Middle East, Turkey, Africa, Pakistan region) | Saudi Arabia, United Arab Emirates, Qatar, Oman, Kuwait, Lebanon, Jordan, Iraq, Israel, Egypt, Sri Lanka, Morocco, Kenya, Algeria, Nigeria, South Africa, Pakistan, Bangladesh, Afghanistan, Armenia, Azerbaijan, Georgia, Kazakhstan, Kyrgyzstan, Tajikistan, Uzbekistan, Bahrain, Palestine, Angola, Botswana, Central African Republic, Gabon, Ghana, Guinea, Equatorial Guinea, Comoros, Lesotho, Madagascar, Mali, Mauritius, Niger, Rwanda, Seychelles, Sudan, Eswatini, Tanzania, Zimbabwe, Turkey |
| North America | United States, Canada |
| Others | Other countries and territories, including Mongolia, Nepal, Kiribati, Marshall Islands and Vanuatu |

#### What counts as a lead signal

- With Auto Lead Capture on, a chat reply containing text in a common contact format is recorded as a lead. [M] Auto-detected contact types are Email, Phone, WhatsApp, Instagram, Facebook, Line, Facebook Messenger, Twitter/X, LinkedIn, Weibo, WeChat and Snapchat. [M]
- If the same user shares several contact details, only one lead is created. [M]
- Form submissions also count as lead signals. [M] For Direct Messaging Ads, adding a form lets customers submit contact details through a form button in the bottom left corner. [M]
- A contact can be labelled as a potential lead manually with Mark as Lead. [M]

#### How the goal and the window interact

- The default attribution window for the Lead goal is 7-day click and 1-day view, and it can be adjusted. [M] Setting it follows the window rules in 2.2. [I]
- A lead that follows an earlier Conversation ad interaction is reported under the Lead goal ad group. [M]
- Conversation and Lead goal conversions and cost per conversion are reported separately by optimization goal type. [M]
- Leads from chat and form sharing appear in Leads Manager, Business Center Direct Message and TikTok Leads Center, and can be downloaded from Ads Manager. [M] The inline notification that contact information was updated in Leads Center does not show in TikTok Direct Message within MMTs. [M]
- Because a lead may be qualified or unqualified, a separate quality check is needed. For automotive Instant Forms, you can optimize for Leads or add Deep Funnel Optimization to improve lead quality. [M] TikTok does not report here whether those leads become customers. [I]

#### Related: Custom Event Optimization for apps

Custom Event Optimization is an SDK-only product for optimizing on in-app actions beyond standard events. [M] It requires all 3 listed requirements: [M]

1. The ad account records ad spend every day for 9 days; spend from any campaign or optimization goal in the same ad account counts. [M]
2. The selected custom event has at least 10 attributed events within the past 9-day attribution window. [M]
3. The TikTok App Events SDK is integrated, with at least 1 valid SDK signal received in the past 90 days. [M]

Related: Day 7 tROAS value-based optimization lets you optimize over longer post-install conversion windows. [M] App campaigns can use Mobile App Install (MAI), App Event Optimization (AEO) or Value-Based Optimization (VBO). [M]

#### Other attributed-revenue metrics

In Seller Center, "Gross revenue attributed to both ads and affiliate" covers buyers who ordered after interacting with ads that used affiliate videos. [M]

#### Common mistakes

- Reading Lead goal counts as completed customers; they are contact signals only. [I]
- Comparing Conversation ad and Lead goal totals without noting they are reported separately. [M]

Sources: F3, F49, F50, F95, F96, F97, F98, F99, F100, F101, F102, F103, F104, F105, F106, F107, F108, F109, F110, F111, F112, F113, F114, F115, F116, F117, F125, F222, F253, F254, F255, F256, F274, F302, F303, F207

### 2.5 MMP tracking and why reports differ

#### Why two correct reports can still disagree

TikTok Ads Manager and an MMP, or Google Analytics, each follow their own rules. The differences are structural, not bugs. [I] Use the table to find the cause.

| Cause | What differs | Fix or check |
|---|---|---|
| Dating | Ads Manager dates conversions by the day of the ad click or impression; MMPs may date them by the day the conversion happened. [M] TikTok reports conversions by the impression time of the ad. [M] | Turn on Real-time columns through Custom Columns in Ads Manager to see data by when events occurred. [M] In Conversion Insights, use ad impression time to compare with Ads Manager. [M] |
| Date range and time zone | Different ranges or time zones change recorded metrics. [M] The TikTok reporting time zone cannot be changed because it is set when the ad account is created. [M] | Use the same date range and time zone in both. [M] |
| Attribution window | Windows differ between tools. TikTok credits within the window set on the platform. [M] The Ads Manager window controls only Ads Manager reporting, not MMP reporting. [M] | Keep the two windows the same. [M] |
| Attribution model | MMPs mostly credit last click and deduplicate across networks. [M] | Use the same model on both sides when comparing. [M] Do not compare MMP cross-publisher numbers with TikTok Ads Manager alone. [M] |
| Touch types | EVTA conversions appear as click-through conversions in MMP reporting. [M] | Read the split with this in mind (2.3). |
| Matching method | TikTok matches with email, phone, IP and UA; Google Analytics uses cookies and UTM trackers and may model some channels. [M] | Expect differences. [I] |
| UTM use | Third-party tools capture TikTok conversions only when UTM parameters are applied correctly to all landing page URLs. [M] | Add UTMs in the catalog, or use the ad-level UTM builder to append them to all catalog links. [M] |
| Event time vs impression time | MMP and TikTok reports differ because MMPs use event time while Ads Manager uses impression or click time. [M] | Same as above. |
| Event placement | Install events implemented in different places in the app can show mistimed events. [M] | Implement install events in the same place. [M] |
| Activation data | TikTok app activation data is fixed once the calendar day ends. [M] | Compare complete days. [I] |
| Referrer | TikTok always logs itself as the referrer for conversions from a TikTok ad click. [M] | Other tools may log a different source for the same visit. [I] |

#### Google Analytics comparison page

- The TikTok and third-party reporting comparison page requires a Google Analytics account connected in TikTok Events Manager. [M] It is currently available only for web purchase conversions at account and individual campaign level. [M] Availability is limited. [M]
- Only campaigns matched by utm_id are included in the Google Analytics breakdown. [M] Once connected, TikTok checks four UTM parameters: utm_source, utm_id, utm_medium and utm_campaign. [M] If utm_source coverage or accuracy is not 100 percent, review the setup so Google Analytics can identify TikTok ad traffic. [M] A correctly configured utm_id lets TikTok map data between Ads Manager and Google Analytics and affects chart visibility and Google Analytics event optimization eligibility. [M]
- If web tracking is not set up, results will not populate in third-party measurement tools. [M]

#### Using an MMP with TikTok

1. App marketers are recommended to track ad performance with an MMP. Without an MMP, TikTok recommends the Traffic objective and tracking clicks. [M] The MMP field in the app setup is optional. [M]
2. Pick the source of truth. To use AppsFlyer as source of truth, select MMP as the Attribution Source in Ads Manager. [M] Attribution Source Optimization lets the advertiser choose the preferred attribution source and recognized conversions. [M]
3. Configure AppsFlyer toggles: Advanced Data Sharing for iOS app campaigns; Reinstall Attribution if reinstall users count as valid conversions; Re-engagement Attribution (review its window) if re-engaged users count. [M]
4. When these are set and AppsFlyer is the source of truth, AppsFlyer and TikTok measurement are aligned. [M]
5. For SAN integration, grant TikTok Ad Network Permissions visibility on your MMP to help troubleshooting. [M] SAN integration improves conversion recognition and reporting in Ads Manager without changing the MMP's final attribution logic. [M] Attribution lookback windows can be adjusted directly in Ads Manager for SAN-integrated apps. [M]
6. Keep the legacy integration active for at least 60 days after the move to SAN. [M] Creation of new campaigns and ad groups is suspended until an app on legacy integration migrates to SAN, and new apps can connect only through SAN. [M] To check status, go to the Tools tab in Ads Manager and select Events; an app with no SAN enabled label and no SAN banner has not yet migrated. [M]
7. Switching MMPs requires re-configuring the app's tracking settings, including tracker links already used in campaigns. [M]

What TikTok receives: only the MMP conversion events that TikTok drove; MMPs send no other unrelated data. [M]

#### Value and revenue postbacks

A postback is a message from an MMP to TikTok reporting an event. For value-based optimization, the postback must carry the correct purchase value and currency. [M] Sending value and revenue for purchase and other in-app events is needed to enable VBO and ROAS calculation. [M] Settings by MMP: AppsFlyer, select Value & Revenue for the Purchase event postback; Singular, tick Include Revenue Value; Adjust, tick In-app revenue in Data Sharing Options. [M] For some MMPs, postbacks work automatically if revenue details are shared with the MMP. [M]

#### Required tracking-link parameters by MMP

| MMP | Required parameters |
|---|---|
| Adjust | gps_adid or idfa, ip_address, user_agent, tiktok_callback_param |
| Airbridge | click_id, gaid_raw, ifa_raw |
| AppsFlyer | GAID or IDFA, IP, user agent, clickid callback; for campaign, ad set and ad reporting, name and ID parameters for each |
| DFINERY (Adbrix) | m_idfa, m_gaid, cb_5 |
| Kochava | IDFA or GAID, user agent, IP, callback |
| Singular | aifa, idfa, cl callback, redirect=false |
| Tenjin | click_id, advertising_id (GAID on Android); links display only when Impression=true is included |

[M]

#### Event status in Events Manager

Recording event means events were recorded within the last 7 days; No recent event means none were recorded in that time, so check the event recovery status. [M] Previewing your ad lets you check tracking status without being charged; preview events come from that. [M] The App Event dashboard compares activity for different apps over a time period. [M]

#### Common mistakes

- Comparing different time zones or ranges. [M]
- Leaving UTM parameters off some landing pages. [M]
- Treating the MMP number as "true" and TikTok as "wrong", or the reverse. Each is a different rule applied to the same people (2.1). [I]

Sources: F1, F7, F8, F9, F19, F20, F21, F26, F27, F40, F41, F44, F45, F90, F126, F133, F135, F136, F137, F138, F139, F140, F141, F142, F143, F144, F145, F146, F147, F148, F149, F150, F151, F152, F153, F154, F155, F156, F157, F158, F159, F160, F161, F162, F163, F164, F202, F204, F208, F239, F240, F248, F249, F250, F251, F252, F260, F267, F268, F269, F271, F273, F313, F314, F315, F316, F317, F333, F335, F336, F22

#### Modeled conversions and other causes of a gap (added 2026-12-18, T-11)

- **Modeled web conversions.** For campaigns optimized for website events, TikTok may report modeled conversions when actual conversions are unobservable. [M] The page (last updated February 2025) says TikTok analyses ad interaction data and aggregated datasets to find additional conversions that were not observed, bases modeled figures on actual conversion data where the link to ad interactions is strong or the data partial, and refines the models against ground truth datasets. [M] A modeled conversion is reported only when confidence is high that it came from the campaign's interactions. [M] The page gives no number, threshold or confidence level, does not say how modeled conversions are labelled or separated from observed ones, and names no opt-out. [M]
- **Google Analytics differences, as the conversion-discrepancies page (April 2025) names them.** GA UTM tags are single-session while the TikTok Pixel is multi-session, and TikTok credits conversions completed within 24 hours of the click; clicks that open in TikTok's in-app browser can be logged by GA as organic or direct; GA measures all channels with last click as its default while TikTok measures only TikTok ads; ad blocking and browser settings can hide TikTok sessions from GA. [M] The page gives no size for any of these. [M]
- **The Google Analytics connection** (July 2026) compares attribution results between TikTok and GA for the purchase key event only. [M]
- **The Self-Attributing Network** (page of April 2025): the legacy MMP integration was discontinued from March 31, 2025; the MMP keeps final attribution, and the page does not describe how SAN deduplicates or how its counts differ from the MMP's. [M]
- A worked, script-checked version of these causes with toy numbers is in the [attribution maths page](maths/attribution.md). [I]

Sources: F348, F349, F350, F365, F351, F352, F353, F354, F355, F21, F366, F367, F368, F369

### 2.6 SKAN 4.0 measurement

#### What SKAN is and why it exists

[**SKAN**](14-glossary.md#skan) (SKAdNetwork) is Apple's privacy-preserving system for crediting app installs from iOS ads. Instead of the ad network and the MMP seeing which person installed, Apple sends the ad network a limited message, called a postback, after a delay. [I] "SKAN 4.0" is the fourth version. The help pages describe what it changes, as summarised below. [M]

#### What changed in SKAN 4.0

| Item | Before | SKAN 4.0 |
|---|---|---|
| Attribution window | A rolling 24-hour window | Three windows: 0-2 days, 3-7 days and 8-35 days [M] |
| Campaign identifier | Two-digit campaign identifier | Four-digit source_id [M] |
| Conversion value | Fine-grained value | The fine-grained value is 6 bits with 64 combinations and remains available; the coarse-grained value is the reporting method for the second and third windows [M] |

The coarse-grained conversion value is categorized as low, medium or high. [M] It is sent in the first attribution window when fine-grained sharing is restricted by crowd anonymity thresholds (limits that hide data when too few users are in a group). [M]

Worked example of why the fine value is limited. [I] Six bits give 2 to the power 6 = 64 possible values, so the app can encode at most 64 distinct states per install (for example combinations of purchase band and events completed). The coarse value has only 3 states: low, medium, high.

#### The three postbacks

| Postback | Window | Starts populating in Ads Manager | Reaches maturity |
|---|---|---|---|
| 1st | Days 0-2 | Day 3 | Day 4 |
| 2nd | Days 3-7 | Day 9 | Day 14 |
| 3rd | Days 8-35 | Day 36 | Day 41 |

[M] The three postbacks do not arrive at once; they take time to complete. [M] Ads Manager reports user events and values from Apple's postbacks by the end of each conversion window. [M] The postback sequence breakdown can be viewed at campaign, ad group and creative level. [M]

Worked example. [I] An install on day 1 falls in the 1st window; a purchase on day 5 falls in the 2nd window. The 1st postback data starts to appear on day 3 and is mature on day 4; the 2nd starts on day 9 and is mature on day 14. Reading first-window data on day 3 therefore shows partial numbers.

#### Choosing the SKAN 4.0 attribution window

- When a SKAN 4.0 app campaign is first turned off, you must choose its attribution window, or automated rules will choose 0-2 days. [M]
- If no window was chosen, automated rules that turn off SKAN 4.0 app campaigns select 0-2 days. [M]
- Once you confirm the window, it cannot be changed; to use a different window, create a new campaign. [M]
- When a campaign defaults to the 0-2 day window, only postback 1 (24-48 hours) data is shown and reporting takes 4 days to be released. [M]
- SKAN 4.0 Lockwindow can shorten attribution windows, but TikTok does not recommend widespread use because it may cause data gaps. [M]

#### Moving to SKAN 4.0

- Moving to SKAN 4.0 does not require a new ad account, because the change applies at the app level. [M]
- Performance may be volatile during the first 4-5 days after the transition, and TikTok advises avoiding budget changes for a full week. [M]

#### Source IDs, quota and freeze time

The source_id is the four-digit identifier. Only a limited number exist, so there is a quota (a cap on how many are active at once). [I]

- When a campaign is paused, TikTok temporarily freezes the Apple identifier linked to it for a set period. [M] Ads Manager lets you set the freeze time, which controls how long source_ids stay reserved for paused campaigns. [M]
- Three freeze options: guarantee the 1st postback; guarantee the 1st and 2nd postbacks; or guarantee all 3. [M] When pausing a campaign, TikTok recommends the first option. [M]
- If quota is limited and a new campaign is needed, TikTok reuses the source identifier and no longer guarantees 2nd or 3rd postbacks for the paused campaign. [M] With the first-postback freeze, TikTok can reuse the source_id for a new campaign, so quota is put ahead of the 2nd and 3rd postbacks. [M]
- Frozen identifiers are reused only after they have fully matured and left the frozen state. [M]
- All postbacks received until a campaign is paused appear in Ads Manager reporting. [M]

Decision it drives. [I] If you pause often and want complete 8-35 day data, choose a longer freeze, but it ties up more quota. If quota is tight, choose the first-postback freeze and accept incomplete later data.

#### Limits and common mistakes

- Expecting full SKAN data on day 1: windows mature on the schedule above. [M]
- Trying to change the window after confirming it: not possible. [M]
- Treating the coarse value as detailed: it has three categories. [M]

Sources: F2, F15, F47, F60, F134, F165, F166, F167, F168, F169, F170, F171, F172, F173, F174, F175, F176, F177, F178, F179, F180, F181, F182, F183, F184, F265, F266, F276, F307, F308, F309, F310

#### SKAN conversions are modeled and delayed (added 2026-12-18, T-11)

- On iOS 14 or later dedicated campaigns Ads Manager reports SKAN data only, so it can differ from MMP reports. [M] SKAN conversions for campaigns with more than one ad group are modeled from first-party ad engagement signals and statistical methods, only at ad group and ad level. [M] The page does not say how modeled figures are labelled. [M]
- SKAN conversions can be delayed by a random period of up to 72 hours and are reported when TikTok receives them; TikTok advises waiting 72 hours after launch and after each adjustment, and 72 more before judging overall performance. [M]
- SKAN view-through counts only impressions longer than 3 seconds and uses a fixed 24-hour window that cannot be changed. [M] The source_id data improves TikTok's modeling for ad groups and creatives. [M]
- The reporting API treats SKAN as its own metric set: SKAN metrics exist only for SKAN Dedicated Campaigns (they show 0 for regular and non-SKAN campaigns), there is no hourly data, click-time SKAN conversion rates use modeled event times, one metric counts installs withheld because of Apple's privacy threshold, and Business Center reports count SKAN events by when they are returned through the SKAdNetwork API, which can lag the real conversion [M]. The page says the SKAN click-time conversion rate calculation was to change to an impression basis from late October 2023 (it does not say whether it did; TikTok recommends the v2 field), and most SKAN in-app fields are described as possibly incomplete because of SKAdNetwork limits; SKAN unique rates are out of all app installs [M].
- Apple's AdAttributionKit is not mentioned on the SKAN 4.0 page (February 2025) or the iOS 14 dedicated-campaign page (August 2026), and a search of TikTok's help pages on 2026-12-18 found none that does. [M]

Sources: F356, F361, F362, F359, F360, F363, F364, F357, F358, F383, F384, F385, F386, F387, F388, F396–F397

### 2.7 Experiment Manager and split tests

#### Attribution tools versus experiments

Performance Comparison, in Conversion Insights, is an attribution view, not a randomized test. It is available at ad account, campaign and ad group level for web, offline, shops and lead gen campaigns. [M] Its lookback window is now 90 days, and data fills in accurately only after June 2 (the page, last updated November 2026, gives no year). [M]

An experiment is different. A split test divides the audience or delivery into separate groups that do not overlap, changes one variable, and compares results, so differences are not due to who was in each group. [I] Split Testing can compare targeting, bidding and optimization, and creative. [M]

#### What Experiment manager offers (as of December 2026)

- In the current Alpha (an early-access stage), Experiment manager supports only campaign-level split testing (page last updated April 2026): you create two campaigns first, turn on the toggle for both in Ads Manager (the page does not say which toggle), and upload their Campaign IDs as Campaign A and Campaign B. [M] This differs from the Ads Manager split test toggle ("Create a split test") set when creating a campaign, which compares two ad groups (Create a Split Test page, January 2026; see [06](06-creative.md) section 2.10). [M] The About custom split testing page (January 2026) starts setup in the campaign list and says you can also view all split tests in Experiment Manager. [M] The pages do not say whether the Experiment manager Alpha flow (upload the Campaign IDs) is the same as the Custom option. [I]
- Split tests can be created from existing campaigns without setting up new campaigns. [M]
- Results include both Smart+ split tests and custom split tests created at campaign level. [M]
- Start dates, durations and settings can be changed; what you can change depends on stage: schedule, name, ending or cancelling. [M]
- The test list can be filtered by status (scheduled, live or ended) and shows winner status, key metrics and statistical significance for ongoing and completed tests. [M]

#### How to create a campaign-level split test

1. Create two campaigns first in Ads Manager. [M]
2. Confirm both campaigns are eligible for a campaign-level split test. [M]
3. Turn on the toggle for both campaigns. [M]
4. In step 1 of creation, enter the Campaign IDs for Campaign A and Campaign B. [M]
5. Check that the estimated testing power is sufficient before running. [M]

Testing power is the chance a test detects a real difference of a given size. [I] The help page says it must be sufficient but gives no threshold. [M]

#### Sizing and reading a test

To compare A and B fairly, change one thing (for example the creative) and keep budget, audience and attribution window the same; otherwise you cannot tell which change caused the difference. [I] A test with few conversions has low power, so random variation can look like a difference. [I] No platform page found gives a minimum conversion count for split tests. A related delivery figure: reaching fewer than 50 conversions per ad group per week hurts performance because it misses the Learning Phase requirement. [M] Treat that as a delivery guide, not a split-test sample-size rule. [I]

Worked lift calculation (our inference, invented numbers). [I]
- Campaign A (current creative): 40,000 impressions, 200 conversions, spend $2,000.
- Campaign B (new creative): 40,000 impressions, 230 conversions, spend $2,000.
- Conversion rate per impression: A = 200 / 40,000 = 0.50 percent; B = 230 / 40,000 = 0.575 percent.
- Relative lift of B over A: (230 − 200) / 200 = 15 percent.
- Cost per conversion: A = $2,000 / 200 = $10.00; B = $2,000 / 230 = about $8.70.
Whether 15 percent is real or chance is what the tool's statistical significance and testing power indicators are for; a 30-conversion gap on a base of 200 could be noise. [I]

#### Other points

- Turning off VTA suddenly may cause performance swings for a few weeks, so changing attribution during a test can confuse results. [M]
- Changing the window does not update past events. [M]

Common mistakes. [I] Changing several variables at once; ending before power is sufficient; giving A and B different windows.

Sources: F61, F64, F187, F188, F189, F190, F191, F192, F193, F194, F195, F196, F197, F198, F199, F200, F201, F203, F347, F346, F390, F391, F392, F393

### 2.8 Conversion Lift and Brand Lift

#### What each measures

Conversion lift asks whether the ad increased conversions, by comparing exposed people with a holdout that did not see the ad (definitions in 2.1). [I] Brand lift asks whether the ad moved a brand perception such as awareness or consideration, measured with a survey. [I] A TikTok help page, About Conversion Lift Study (last updated April 2025), does exist. It says a Conversion Lift Study compares test and control groups to calculate the additional conversions the ads drove [M], that it is an exclusive managed service for eligible accounts [M], and that eligibility needs a minimum ad spend based on objectives and study scope, with no fixed amount [M]. It gives no minimum conversion count and no duration in days [M]. The statistics (confidence, power, size, duration) are in [split-test and lift-study statistics](maths/lift-tests.md). See "What is not known".

#### Brand Lift Studies

- Only your TikTok account manager can set up a Brand Lift Study. [M]
- It can run on one campaign or on all of your promoted content. [M]
- It creates randomized Exposed and Control groups from part of the campaign's target audience. [M] Randomized means people are assigned by chance, so the groups differ only by luck, not by who they are. [I]
- Give your account manager the Campaign IDs of recent campaigns so the Control Group has not seen your sponsored content. [M]
- Include all active TikTok campaigns in a Brand Lift Study. [M] Reason: if controls saw other TikTok campaigns, the gap between groups shrinks. [I]

How to read a result (illustrative). [I] Compare the exposed group's survey answers with the control group's. If 24 percent of exposed and 20 percent of control say they would consider the brand, absolute lift is 4 percentage points and relative lift is (24 − 20) / 20 = 20 percent.

#### Brand consideration and Market Scope

- Brand consideration ads and TikTok Market Scope are limited to select customers; contact your sales representative. [M] The brand consideration columns are available only to advertisers with access to the brand consideration objective. [M]
- Add the columns by choosing Brand consideration under Performance in the Custom table dropdown. [M]
- Market Scope consideration reports are created from the Post campaign report tab; choose Consideration ads report as the report type. [M]

Sources: F71, F209, F210, F214, F215, F216, F217, F226, F272, F318, F339, F340, F341, F342

### 2.9 Post-purchase surveys

#### What it is

A [**post-purchase survey**](14-glossary.md#post-purchase-survey) (PPS) asks a customer, right after buying, a short question such as "How did you hear about us?". Its value is that it records the customer's own answer rather than a tracking system's guess. [I] TikTok Post Purchase Surveys are free questionnaires shown to customers right after they buy on your website. [M]

Why it matters for measurement. A tracker can only credit touches it can see (clicks, views it matched). A person who watched a TikTok video, then later typed your name into a search engine and bought, shows up as a search or direct conversion in many tools, while the survey answer says TikTok. [I] The survey is therefore a second, independent view of the same sales. It is also self-reported, so people forget or answer loosely. [I]

#### Setup and what to expect

1. Choose a Post Purchase Survey partner. Cross-channel results come through KnoCommerce, accessed from Manage Survey on the PPS screen. [M] Other partners exist for the incentive program (below). [M]
2. After setup, allow 10 to 21 days for surveys to collect initial data. [M]
3. Review the data monthly or quarterly to see whether brand discovery sources change over time. [M]

The help pages found give no further step-by-step instructions; see "What is not known".

#### Reading the results

- Total Projected Conversions estimates the conversions if every purchaser completed the survey. [M] Worked example. [I] If 200 purchasers answered, 60 of them said TikTok, and 1,000 people bought in total, the answer share is 60 / 200 = 30 percent. Scaling to all purchasers gives 30 percent of 1,000 = about 300 projected conversions. That assumes responders look like non-responders, which the platform does not claim.
- If survey findings differ from analytics, adjust attribution windows or include view-through conversions. [M] For example, if the survey credits TikTok with far more sales than a 1-day view window reports, test a longer window (2.2). [I]
- If the share of surveyed customers who discovered you on TikTok is higher than your share of wallet (your share of marketing spend), consider boosting TikTok investment. [M] A low TikTok respondent share compared with share of spend may point to an optimization opportunity. [M]
- If surveys highlight Shop Ads as a discovery point, invest more there; if Web Ads dominate, focus on Web Ads. [M]
- If results show channels are under-credited, consider an attribution multiplier that adjusts internal analytics or marketing mix models. [M] An attribution multiplier is a factor you apply to a channel's tracked conversions to reflect the survey. [I]

Worked example of a multiplier. [I] If analytics credit TikTok with 100 conversions but the survey implies 150, the multiplier is 150 / 100 = 1.5.

#### PPS Incentive Program

- For a limited time, advertisers can earn up to $5,000 in ad credits to offset PPS costs by enrolling. [M] The amount varies by region, based on how TikTok categorizes the ad account's region. [M]
- Requirements: subscribe to one of the approved PPS partners; use the TikTok-approved survey template from the partner (it includes attribution questions); authorize data sharing to TikTok and make API keys available (Fairing customers must submit valid API keys through the enrollment form); actively advertise on TikTok during the calculation period. [M]
- Only one submission is allowed per brand. [M] The calculation period is based on the month you enrolled; to defer it to a later month, tell your PPS partner. [M]
- If the advertiser ID cannot be found from the enrollment form, the ad credit cannot be processed. [M]

Limits and common mistakes. [I] A survey measures stated discovery, not incrementality. Do not treat one survey wave as a window-setting rule without a second source.

Sources: F25, F129, F186, F205, F206, F212, F228, F229, F230, F231, F232, F233, F234, F235, F236, F237, F238, F329, F330, F331, F69

### 2.10 Shop and Seller Center metrics versus Ads Manager

#### The same sale, counted in different places

TikTok Shop sellers see numbers in Seller Center (the seller dashboard) and in Ads Manager. They differ for structural reasons.

| Reason | Detail |
|---|---|
| Which ads are included | In Indonesia, Malaysia, the Philippines, Singapore, Thailand and Vietnam, the Ads Dashboard shows only Product Shopping Ads created on Seller Center using the primary ad account. [M] In every region the Ads Dashboard does not include ads created in TikTok Ads Manager. [M] The Product Card report includes Product Shopping Ads from Seller Center and Ads Manager but excludes Video Shopping Ads and Live Shopping Ads. [M] |
| Day versus window | Seller Center reports same-day sales, while Ads Manager reports sales within the 7-day attribution window. [M] |
| Dating | A purchase made the day after a click is recorded on the day of the click in these reports. [M] |
| Window defaults | Seller Center ad reports use 7-day post-click or 1-day post-view unless you customize attribution settings. [M] |
| Matching rule | Orders are matched to ad clicks or views on the same Shop ID from the last 7 days. [M] |
| Placement | Shop Ads optimizes delivery across all available placements, including the video feed, Search and Shopping Center. [M] |
| Metric definition | Livestream PV (page views) counts views only after someone clicks into the liveroom, not in-feed views. [M] The Data Compass Video report shows purchases after people watched a video posted on your official or marketing TikTok accounts. [M] CPM (cost per thousand impressions) is the average amount spent per 1,000 impressions. [M] |

Worked example. [I] A buyer clicks a Shop ad on Monday at 11 pm and orders on Tuesday at 9 am. Seller Center, reporting same-day sales, does not count it on Monday as an ad sale; Ads Manager, using the 7-day window and dating by click, counts it on Monday. Totals for Monday differ for that reason, though both are consistent with their own rules.

#### Comparing in practice

- Use ad impression time in Conversion Insights to compare with Ads Manager. [M]
- The Ads Manager and Google Analytics comparison explains result differences, subject to availability. [M]
- Ads Manager dates conversions by the day of the ad click or impression, while MMPs may date them by the day the conversion happened. [M] Real-time columns show data by when events occurred. [M]
- For app campaigns: the Ads Manager window does not change MMP reporting. [M] For SAN integration, see step 5 of "Using an MMP with TikTok" above. [I]

Sources: F85, F221, F241, F242, F243, F244, F245, F246, F247, F248, F249, F250, F251, F252, F257, F258, F259, F300, F301

### 2.11 Streaming, automotive and Zalo measurement notes

#### Shop Ads (reminder)

TikTok Shop Ads attribute orders to a shop using its unique Shop ID across all ad formats and placements. [M] An order is attributed to a click if placed within 7 days of it and to a view if placed within 24 hours (1 day) of it. [M] A single order is never attributed to more than one Shop Ad. [M] If a buyer both clicks and views ads, the order goes to the most recent ad interacted with, and clicks take precedence over views. [M]

#### Streaming Ads

- Needs an entertainment catalog with product details connected or uploaded in Catalog Manager. [M] A product set must be configured in Catalog Manager before use; you need Catalog Management permission to create product sets; choose all catalog products or a product set through the Product set option. [M]
- Run catalog ads at ad group level by leaving the Catalog campaign toggle off; turn it on for campaign level. [M]
- Budgets must be entered in Daily format. [M] Daypart targeting is not recommended because it limits scale, unless there are strict requirements. [M]
- Measurement set-up: View Content, Search, Initiate Checkout and Purchase standard events are required for optimal performance. [M] Conversion is the recommended optimization goal when signals are set up and passed back; Click is recommended when no signals are shared. [M] Purchase, Subscribe, or the standard event used for new subscriptions is the recommended optimization event. [M]
- Use the Automatically add URL parameters option for analytics parameters (2.1). [M]
- Excluding historical subscribers or purchasers is recommended so most spend reaches new subscribers. [M] Choose a campaign time zone matching the target market when serving outside the account's time zone. [M]
- Creative notes: toggle Edit creatives on for one-to-one video and product card mapping when the catalog has image and video links, off for one video across several cards or image-only catalogs; only the Genre and Custom label fields fill Media Card labels; IMDb rating and review count can be hidden; use all 5 caption slots and do not make captions depend on the title; select as many relevant calls-to-action as possible; turn on Interactive add-ons for Media Card add-ons. [M]
- Product Set tools: you can search manually by SKU ID, SPU ID, Title, Brand or Product ID; build your own filters using custom labels; a SKU list upload accepts at most 5,000 SKUs per file; filters run automatically on each catalog update so products can enter or leave a set; too many filters on a large catalog can slow loading and cause page timeouts. [M]

#### Automotive Ads

- TikTok recommends the Smart+ campaign type and the Maximum Results optimization type. [M]
- For web optimization, start with an upper-funnel event such as View content; when moving to lower-funnel events, raise the budget so the campaign reaches 10 conversions per day. [M] Budget for at least 10 conversions per day per ad group. [M] Fewer than 50 conversions per ad group per week hurts performance because the Learning Phase requirement is missed. [M]
- Keep the audience as broad as possible during the first 30 days. [M]
- Attribution: 28-day click and 1-day view for web campaigns for best overall results. [M] The long click window fits long purchase decisions. [I]
- For Instant Forms: optimize for Leads or add Deep Funnel Optimization. [M]
- If web tracking is not set up, results will not populate in third-party tools. [M] Use UTMs in the catalog or the ad-level UTM builder. [M]
- Creative: a TikTok-native video of 15+ seconds that hooks viewers in the first 1-2 seconds. [M]

#### Zalo (instant messaging ads)

Zalo is a messaging app; the integration sends events back to TikTok as postbacks. [I]

- Before setup, create a Zalo Official Account (OA); the OA must be on the Trial, Advanced or Premium plan. [M]
- Choose Lead generation as the objective and the Smart+ campaign option; manual campaigns are not supported under the Conversations optimization goal. [M]
- Targeting is limited: under Demographics, TikTok supports only non-EU and non-NA regions. [M] The Zalo field in Ads generation is filled automatically and cannot be edited. [M]
- Attribution: the Zalo window is fixed and cannot be adjusted. [M] Conversation Started uses a 24-hour click window; lower-funnel events such as leads after that use a 72-hour window. [M] The window shown in Ads Manager does not apply to Zalo postback events. [M]
- If you cancel TikTok's authorization on Zalo, TikTok stops receiving postback events and ad delivery pauses automatically; re-authorize the integration in your Zalo OA settings to resume. [M] When the OA trial expires, postbacks stop and ads pause. [M] Paused Zalo ads show a notice in Ads Manager. [M]

Sources: F4, F61, F65, F66, F67, F68, F70, F72, F120, F125, F127, F128, F185, F202, F211, F213, F218, F227, F259, F275, F277, F278, F279, F280, F281, F282, F283, F284, F285, F286, F287, F288, F289, F290, F291, F292, F293, F294, F295, F296, F297, F298, F299, F305, F311, F312, F319, F320, F321, F322, F323, F324, F325, F326, F327, F328, F332, F334, F118, F119, F139

## 3. Practitioner evidence

#### Benchmarks and interpretation of TikTok-reported results
One vendor (Triple Whale, which sells analytics software) published account data on TikTok ROAS, and its author offered an opinion on what the number misses. The ROAS figures are platform-reported, so they inherit the attribution rules in 2.1 and 2.2.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Triple Whale (vendor), page dated 2026-03-24 | Median TikTok ROAS 1.46, meaning $1.46 attributed revenue per $1 spent. [P] | Over 6,000 ecommerce brands; period as stated on the page; platform-reported attribution | No official figure to compare. A ROAS is only as complete as the window used (2.2). |
| Triple Whale (vendor), same page | Apparel and Accessories had the highest median ROAS at 2.76, and only two industries cleared 2.0. Food and Beverage (0.14), Beauty (0.34) and Health and Wellness (0.34) had the lowest of 10 industries. [P] | Median by industry; same sample; period stated as Nov 2025 to Oct 2026, which is later than the page date, so the period label may be a typo | No official industry benchmark was found. |
| Triple Whale author, same page | Suggests TikTok ROAS may undercount revenue because last-click attribution misses organic lift and delayed purchases. [P] | Opinion; not measured in the benchmark | Consistent with the official fact that TikTok credits only the last touch and has limited windows (2.1, 2.2); the size of the undercount is not measured. |

Sources: F130, F219, F337, F338

## 4. Field hypotheses (untested)

#### Windows and credit
Claims below come from creator videos (quoting platform tools through NotebookLM, an AI notebook assistant) and should be tested, not adopted.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "Mobile Measurement Partner & App Analytics (AppsFlyer)" [S] | A click lookback window is the maximum time from ad click to app install that still earns credit; a lookback window is the maximum period after an impression or click. | Compare to the platform definition in 2.2. | Agrees with the official definition. |
| Same video [S] | AppsFlyer integrations can be set to 7-day click and 1-day view lookback windows; installs after a 7-day window expires are credited to organic. | Open the MMP settings and check; compare install counts for installs 8 or more days after a click. | Official pages give 7-day click and 1-day view as the install default, but say nothing about organic credit. |
| Video "TikTok Attribution Manager" [S] | Ads Manager defaults to 7-day click and 1-day view; click can be set to 1, 7, 14 or 28 days; view to off, 1 or 7 days. | Open Attribution settings on a new ad group. | Agrees with the official ad-group pages; the default is also official for the Lead goal and Seller Center. |
| Same video [S] | Click-through takes priority over view-through, so one action is not credited to both. | Look for a conversion that appears in both CTA and VTA columns. | Official pages say each conversion goes to one touch point, and for Shop Ads clicks take precedence. |
| Same video [S] | A 14- or 28-day click window suits form fills, registrations, payments or orders with longer decisions (opinion). | Run two ad groups with 7- and 28-day windows on the same audience and compare cost per conversion in Conversion Insights. | Official automotive guidance recommends 28-day click; no official statement for other verticals. |
| Video "Why a Seven Day Attribution Window Is Too Short" [S] | A 7-day window removes TikTok conversion credit because median buyer consideration is 8 days (own test). A joint Triple Whale case study found median time from first click or view to purchase is 8 days. | Export conversion paths; count purchases on days 8 to 28 after the first touch. | Not stated on platform pages; official options allow 14 or 28 days. |
| Video "How to Fix TikTok Ads vs. Third-Party Tracking Conversion Discrepancies" [S] | TikTok self-attributed conversions use first-party data and last-touch attribution within a defined window. | Compare against 2.1 and 2.5. | Agrees with official last-touch statements; the first-party data point is only partly covered. |

Sources: F28, F76, F77, F79, F80, F81, F82, F83, F84, F131, F132, F220

#### Assisted conversions
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "TikTok Ads: Neues Attributions-Feature" [S] | Attribution Analytics has an Assisted Conversions feature comparing direct referred last-click conversions with all conversions where TikTok was a touchpoint. | Open Conversion Insights in your account. | Agrees with the official assisted conversions page. |
| Same video [S] | In one account's data, 1.93 percent of conversions involving TikTok were credited as direct referred last-click conversions. | Compute the same ratio from your own Conversion Insights data; one account is a single data point. | The official sample shows about 15 percent assisted, a different measure and account. |

Sources: F6, F29, F78

## 5. What is not known

- A platform page on Conversion Lift Study states that eligibility requires meeting minimum ad spend based on your objectives and study scope, and gives no fixed amount [M] ([source](https://ads.tiktok.com/resources/help/article/about-conversion-lift-study?lang=en)); setup steps and minimum sizes are not known from the pages found.
- Experiment manager: no page found gives minimum conversion counts or the threshold for "sufficient" testing power, and it is described as an Alpha.
- The pages disagree on view-through options: the reporting-discrepancy page (April 2025) says most MMPs allow 1 to 48 hours, the view-through attribution page (February 2025) says 1 to 24 hours; neither says it replaces the other.
- Different pages list different window options for ad groups (click 1, 7, 14, 28; view off, 1, 7) and for SAN app ad groups (click 1 or 7; view off or 1; EVTA 1 or 7); a platform page states that after moving to the Self-Attributing Network, new ad groups can set click-through to 1 or 7 days, engaged view-through to 1 or 7 days, and view-through to off or 1 day [M] ([source](https://ads.tiktok.com/resources/help/article/about-the-attribution-window-on-tiktok-ads-manager?lang=en)); the pages do not state when the other options apply.
- The six-second rule is worded "more than six seconds" on the Self-Attributing Network page (April 2025) and "at least 6 seconds" on the EVTA page (November 2026); the reporting API's engaged_view definition (2026-12-18) adds a third variant, an engagement within the first 6 seconds, without saying how it relates to EVTA credit.
- The Performance Comparison page (last updated November 2026) says data is accurate only after June 2 without a year.
- No TikTok page read mentions Apple's AdAttributionKit or says how modeled web conversions are labelled in reporting, what share they make up, or whether they can be turned off.
- The assisted conversions page attributes a spend recommendation to Google without explaining it.
- Triple Whale benchmark: the period label (Nov 2025 to Oct 2026) is later than the page date of 2026-03-24; treat the period as unverified.
- Post-purchase surveys: no platform page found gives numbered setup steps for each partner, or the number of survey responses needed for reliable shares.
- SKAN 4.0: how long the "set period" for a freeze lasts is not stated in the pages used.
- Lead goal: no page found says how lead quality or later sales are measured beyond the signals listed.

## 6. Check yourself

1. A report credits 30 purchases to an ad. Why can the ad's real contribution still be much smaller?
   **Answer:** Attribution only follows a rule about who converted after an exposure. Some of those people would have bought anyway. In the example, 20 of the 30 would have bought without the ad, so the ad caused only 10 extra purchases. Measuring that needs incrementality testing with a holdout.
2. TikTok credits each conversion to one touch. Which touch, and what happens to earlier exposures?
   **Answer:** TikTok uses last-touch attribution: the last click, view or engaged view before converting. Earlier exposures are not credited, which is why assisted conversions are shown separately.
3. A person clicks your ad, then buys 9 days later. Is it credited under the default window, and under a 14-day click window?
   **Answer:** Under the 7-day click default it is not credited because 9 days is outside the window. Under a 14-day click window it would be credited.
4. Your ad group is live and you want to test a different attribution window. What must you do?
   **Answer:** Attribution settings are locked once an ad group is published, so you create a new ad group. Changing a window also does not update past events.
5. A person watches 8 seconds of your app ad, does not click, and installs three days later. How do Ads Manager and an MMP each report it?
   **Answer:** Ads Manager shows it as an engaged view-through (EVTA) conversion. The MMP only recognizes click or view touchpoints, so it shows the install as click-through. This is one reason the splits differ.
6. Name three structural reasons TikTok and an MMP or Google Analytics numbers differ, and the basic fix.
   **Answer:** Examples are dating (impression or click time versus event time), different date ranges or time zones, different attribution windows or models, and different matching methods. The fix is to use the same date range, time zone, window and model on both sides, and to turn on Real-time columns to see data by when events happened.
7. Why is reading SKAN 4.0 data on day 3 risky?
   **Answer:** The 1st postback starts populating in Ads Manager on day 3 and reaches maturity on day 4, so day-3 numbers are partial. The 2nd postback starts on day 9 and matures on day 14, and the 3rd starts on day 36 and matures on day 41.
8. Campaign A had 200 conversions and Campaign B had 230 on the same spend and impressions. What is the relative lift, and what should you check before trusting it?
   **Answer:** (230 − 200) / 200 = 15 percent. Check the statistical significance and testing power in Experiment manager, because a 30-conversion gap on a base of 200 could be noise. Also confirm only one thing differed and that both campaigns used the same window.
9. Why is a Seller Center sales figure different from the Ads Manager figure for the same shop?
   **Answer:** Seller Center reports same-day sales while Ads Manager reports sales within the 7-day attribution window. The tools also include different ads, and a purchase the day after a click is recorded on the day of the click.
10. What can a post-purchase survey tell you that a tracker cannot, and what are its limits?
    **Answer:** It records the customer's own answer about how they discovered you, so it can show TikTok influence that trackers file under search or direct. It is self-reported, so people forget or answer loosely, and it measures stated discovery, not incrementality.

## 7. Connects to

- [01 — How delivery works](01-system-model.md): delivery optimizes toward the conversions that attribution counts, so the window you choose shapes what the system learns from.
- [02 — Signals](02-signals.md): attribution only works if the Pixel, app events and parameters are in place and passing data correctly.
- [04 — Bidding and budget](04-bidding-budget.md): cost per conversion and ROAS targets are read through the attribution settings and windows chosen here.
- [09 — App promotion](09-app.md): MMP integration, SAN and SKAN 4.0 supply the app conversions this module teaches you to interpret.
- [11 — Diagnostics](11-diagnostics.md): when numbers look wrong, the causes of report differences here are the first things to rule out.
- [12 — Playbooks](12-playbooks.md): playbooks reuse these checks, such as matching windows and running a split test before a decision.
- [24 — Reporting and brand measurement](24-reporting-brand-measurement.md): custom reports and brand measurement build on the metrics, windows and lift tools defined here.
