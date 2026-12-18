# 21 — Traffic and engagement: clicks, views, follows and event responses

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-18 (second sub-section headings renumbered, text unchanged); 2026-12-05 (6 statements that said something was not known corrected from platform pages)

**Where this sits:** This module covers the goals that come before or beside a sale: getting people to a page, to a profile, to a video, to a post or to an event. It builds on the objective and goal structure in module 03 and on the awareness goals in module 20.
**Read first:** [00 — Foundations](00-foundations.md), [03 — Campaign structure](03-campaign-structure.md)
**After this you can:**
- Choose the objective, conversion location and performance goal for clicks, video views, engagement, follows and event responses.
- Tell a link click from an outbound click and a landing page view, and explain why the three numbers differ.
- Say which formats, placements and calls to action each setting allows, and spot the common setup errors.
- Explain what changes when teens are in the audience.
- Use the troubleshooting table to find why traffic or engagement results look wrong.

## 1. The idea in plain words

Imagine you run a small shop and you put up a poster that says "Come and see our new range". Some people glance at it. Some walk to the door. Some step inside. Only a few reach the shelf you wanted them to see. Advertising to get traffic works the same way, and each step is counted differently.

When you build an ad, Meta first asks what you want. That choice tells the auction which kind of person to look for. If you ask for people who will tap a link, the system looks for people who tend to tap. If you ask for people who will watch a video, it looks for people who tend to watch. If you ask for people who react to a post, it looks for people who tend to react. These are different crowds. The same ad, budget and audience can give very different results depending on which one you pick.

That is why the first decision matters, and why a beginner should care. A cheap click is not a visitor, and a visitor is not a customer. A person can tap, change their mind and leave before the page opens. A tap can also keep someone inside Meta, for example in a full-screen experience, so it never reaches your site. A video can be watched by thousands of people who never click anything. A post can collect reactions that end on the post itself.

So this module follows the poster story in order. First it sets out how the goals are organised and which one fits which aim. Then it looks at the formats and places each goal allows, and at the different ways to count a click. After that come video, posts, follows, profile visits and events. The last parts cover buttons, messaging, setup through code, the rules for teen audiences and a table of fixes. By the end you should be able to pick the goal that matches what you actually want, and read the numbers without being fooled.

### Key terms used in this module

- [**ODAX**](14-glossary.md#odax): the current set of six campaign objectives, short for Outcome-Driven Ad Experiences: Awareness, Traffic, Engagement, Leads, App promotion and Sales. [M]
- [**Traffic**](14-glossary.md#traffic): the objective for sending people to a destination. Its conversion location is Website, App or Messenger, and Instagram profile visits and calls are also set up under it. [M]
- [**Engagement**](14-glossary.md#engagement): the objective for getting people to interact with the ad or with a Meta destination. Its conversion location is usually "On your ad", with an engagement type such as Video views, Post engagement or Event responses. [M]
- [**Conversion location**](14-glossary.md#conversion-location): where the result is supposed to happen, such as a website, an app, a messaging app, your ad, a Page, a profile, calls or instant forms. [M]
- [**Performance goal**](14-glossary.md#performance-goal): the specific action the delivery system optimises for within a conversion location, such as Link clicks or Landing page views. In the API it is the optimisation goal, and it must match the campaign objective. [M]
- [**Link click**](14-glossary.md#link-click): a click on a link in the ad, whether the destination is on or off Meta technologies. It is counted at the tap, even if the page never loads. [M]
- [**Outbound click**](14-glossary.md#outbound-click): a click that takes people off Meta technologies such as Facebook and Instagram. Links inside an Instant Experience that lead off Meta are reported only as outbound clicks. [M]
- [**Landing page view**](14-glossary.md#landing-page-view): a click after which the destination actually loaded. It needs the Meta pixel on the site and may be partly estimated by modelling. Since June 2025 an Instant Experience no longer counts as one. [M]
- [**Video view**](14-glossary.md#video-view): a counted play of a video ad. The two goal types in the platform's setup pages are ThruPlay and 2-second continuous video views. Video views is no longer a standalone objective; it is chosen through Awareness or Engagement. [M]
- [**ThruPlay**](14-glossary.md#thruplay): the count of people who watched a video to a defined depth. A platform page states that ThruPlay is a goal at 6 seconds (counts 6 seconds watched, or 97% completion if the video is shorter; CPM billing only) or 15 seconds (counts 15 seconds, or 97% if shorter; CPM or ThruPlay billing) [M] ([source](https://www.facebook.com/business/help/2051461368219124)).
- [**Post engagement**](14-glossary.md#post-engagement): the performance goal that tries to get people to interact with the ad post itself rather than leave for a destination. The platform pages read do not list which interactions count. [M]
- [**Page like**](14-glossary.md#page-like): a person liking a Facebook Page. It is the result when the goal is Maximise number of Page likes, set under Engagement with the Facebook Page location. [M]
- [**Follow**](14-glossary.md#follow): a person choosing to see an account's future posts. The platform pages read do not define it and name no "follows" goal; the closest link is the Instagram goal "Visit your profile", described as best for gaining new followers. [I]
- [**Profile visit**](14-glossary.md#profile-visit): a person landing on your Instagram profile or Facebook Page after tapping the ad. It is the result when the goal is Profile visits, set under Traffic. [M]
- [**Event response**](14-glossary.md#event-response): a person marking Going or Interested on a Facebook event as a result of seeing your ad. Cost per event response is amount spent divided by event responses. [M, I]
- [**Call to action**](14-glossary.md#call-to-action): the button on the ad, such as Learn more or Shop now. Meta advises including an explicit one to improve results. [M]
- [**Instant Experience**](14-glossary.md#instant-experience): a full-screen experience that opens when someone taps an ad. Meta reports view time and view percentage for it. [M]

## 2. Mechanics

### 2.1 The ODAX objectives that cover traffic and engagement

#### What an objective is and why you must choose one
An ad **objective** is the business goal you tell the ad auction you want. The auction then looks for people on Facebook, Instagram and Messenger who are likely to take the action that objective stands for [M]. Meta's help pages say you must choose an objective for exactly this reason, so that the auction system knows your goal [M].

The current objective set is called [**ODAX**](14-glossary.md#odax), short for Outcome-Driven Ad Experiences. Ads Manager (the tool where you build and report on ads) has six objectives: Awareness, Traffic, Engagement, Leads, App promotion and Sales [M]. Meta described this as a gradual introduction [M]. Older ("original") objectives such as Video views, Post engagement or Link clicks are no longer separate choices in Ads Manager. Campaigns that still use an original objective can be edited or duplicated to move them to the simplified objective [M].

Two objectives matter most in this module:

- [**Traffic**](14-glossary.md#traffic) is the objective for sending people to a destination. Its conversion location (where the result happens) is Website, App or Messenger [M]. Instagram profile visits and calls are also set up under Traffic (see the table below and the ruling on calls) [M].
- [**Engagement**](14-glossary.md#engagement) is the objective for getting people to interact with the ad or with a Meta destination. Its conversion location is "On your ad", with an engagement type such as Video views, Post engagement or Event responses [M]. Engagement can also use other locations, such as Website, App, Messaging apps, a Facebook Page or calls (covered in 2.2 and 2.5) [M].

#### Three settings instead of one goal
Ads Manager does not ask for a single "ad goal". It asks for three separate settings [M]:

1. **Campaign objective**: the six choices above.
2. **[Conversion location](14-glossary.md#conversion-location)**: where the result is supposed to happen (a website, an app, a messaging app, your ad itself, a Page, a profile, calls, instant forms).
3. **[Performance goal](14-glossary.md#performance-goal)**: the specific action the delivery system optimises for within that location (for example Link clicks or Landing page views). In the API this is called the optimisation goal, and the goal you pick must match the objective set on the campaign [M].

The reason for the three-step structure is that one performance goal can appear under more than one objective [M]. Meta's own advice is that when a goal fits several objectives, you select the objective closest to your main marketing goal [M]. The Instagram app and other tools use plain-language "ad goals" instead, and those goal names can differ between tools such as Instagram promotions and the Facebook Ad Centre [M]. A single ad goal can correspond to more than one Ads Manager objective [M]. If you build an ad outside Ads Manager, the goal may default to "Automatic", where Meta chooses; Automatic is not available inside Ads Manager [M].

#### Goal-to-objective mapping
The table converts the plain-language ad goals into Ads Manager settings, using the help page that lists them.

| Ad goal (plain language) | Objective | Conversion location | Performance goal |
|---|---|---|---|
| Get more website visitors | Traffic [I] (the mapping line names the location and goal only) | Website | Link clicks |
| Attract more website visitors | Traffic [I] | Website (uses the Meta pixel) | Landing page views |
| Get more profile visits | Traffic | Instagram profile | Profile visits |
| Visit your profile (Instagram app goal) | Traffic | Instagram or Facebook profile | Profile visits |
| Get more calls | Traffic, Engagement, Leads or Sales | Calls | Calls |
| Get more messages | Traffic, Engagement, Leads or Sales | Messaging apps | Conversations |
| Get more WhatsApp messages | not stated | WhatsApp | Conversations |
| Get more post engagements | Engagement | On your ad | Post engagement |
| Get more video views | Engagement | On your ad | Video views |
| Get more Page likes | Engagement | Facebook Page | Page likes |
| Get more app installs | App promotion | App | Link clicks |
| Get more leads | Leads | Instant forms | Leads |
| Get more website purchases | Sales | Website | Conversions |
| Get more purchases through messages | Sales | Messaging apps | Conversions |

The Get more calls row reflects the platform's setup of the Calls location with the Calls goal for Traffic, Engagement, Leads or Sales campaigns [M]. Goals that mention the Meta pixel need the pixel set up on the website before they work [M].

#### Where results go
The Results column in Ads Manager shows only the actions that relate to the campaign objective [M]. Actions that appear in other report columns, for example Page Likes in a campaign that is not set to get Page likes, are not counted in Results [M]. This is the first reason two campaigns with the same spend can show very different "Results": each counts a different action.

Results are also affected by the **attribution setting**, the rule for how long after someone sees or clicks an ad an action is still credited to it. In the account the research examined, the default shown in the Attribution setting column was "7-day click, 1-day view or 1-day engagement". Results under the default are not the sum of the separate windows; the default counts one conversion once if any window credits it [M].

Worked example [I]: suppose 40 purchases are credited by the 7-day click window, 10 by the 1-day view window, and 6 of those are credited by both. The default counts each purchase once: 40 + 10 - 6 = 44, not 50.

#### Which objective for which goal: a decision guide
- You want people to open a web page: Traffic, with Link clicks or Landing page views (2.3).
- You want video watched: Engagement with the Video views location (2.4). Traffic, Leads, App promotion and Sales do not optimise for video views, though they can run video-format ads [M].
- You want reactions, comments or shares on a post: Engagement with Post engagement (2.5).
- You want Page likes: Engagement with a Facebook Page location (2.6). You want Instagram profile visits: Traffic with the Instagram profile location (2.6).
- You want event responses: Engagement (2.7).
- You want chats: Traffic, Engagement, Leads or Sales with a messaging location (2.9).
- You want a completed sign-up, install or purchase: Leads, App promotion or Sales, not Engagement. In click to WhatsApp setups, Leads-objective ad sets can optimise only for conversations [M] (see 2.9).

#### Where this appears in the Instagram API
Instagram placement guides still list objective names in the older style. Ads in the Instagram profile feed can use BRAND_AWARENESS, REACH, LINK_CLICKS, POST_ENGAGEMENT, APP_INSTALLS, VIDEO_VIEWS, MESSAGES, CONVERSIONS and STORE_TRAFFIC [M]. Reels ads can use BRAND_AWARENESS, REACH, LINK_CLICKS, APP_INSTALLS, VIDEO_VIEWS, MESSAGES and CONVERSIONS [M]. Not every Facebook objective can be used for Instagram ads [M]. Once an objective is set on a campaign, the API checks that each ad added to it has the correct objective [M]. The CLI accepts six values that start with OUTCOME_ [M], which correspond to the six objectives above [I].

#### Common mistakes
- Picking Traffic when the real aim is video watching, which Traffic does not optimise for.
- Comparing "Results" across campaigns with different objectives; each counts a different action.
- Treating "Instagram goal" names and "Ads Manager objective" names as the same list; they are not, and mapping tables exist for this reason.

Sources: F2, F3, F5, F9, F10, F13, F14, F15, F17, F18, F26, F28–F37, F38, F39, F47, F48, F151, F188, F190, F191, F213, F217–F219, F288, F290, F1

### 2.2 Supported formats and placements per objective

A **format** is the shape of the ad (single image, single video, carousel, and so on). A **placement** is the place the ad appears (for example Instagram Stories). Both depend on the objective and, inside the objective, on the conversion location and performance goal. Choosing a format that does not match the objective and settings can produce error code 1815159 [M].

#### Formats by objective and setting
Meta's help page lists five ad formats in total; the table records, for each setting, which are allowed.

| Objective and setting | Formats allowed |
|---|---|
| Traffic, all performance goals | All five formats [M] |
| Awareness with ad recall lift, reach or impressions goals | All five formats [M] |
| Awareness with store locations features on | All five formats [M] |
| Awareness with ThruPlay or 2-second continuous video views | Image, video and carousel only [M] |
| Engagement, Website or App location | All five formats [M] |
| Engagement, Messaging apps location | Image, video and carousel only [M] |
| Engagement, Calls location with Maximise number of calls | Image, video and carousel [M] |
| Engagement, Post engagement, Event responses, Facebook Page or Facebook group | Image and video only [M] |
| Engagement, Facebook group with the link clicks goal | Image and video only [M] |
| Engagement, Facebook Page with Maximise number of Page likes | Image and video only [M] |
| Engagement, Video views (ThruPlay or 2-second continuous) | Video only; a video creative is required [M] |
| Leads, Instant forms | Image, video and carousel only [M] |
| Leads, Website or App | All five formats [M] |
| App promotion | Does not support the collection format [M] |
| Sales, combined Website and app location | Image and video only [M] |

The five formats are not individually named in the sources read; the collection format is named in the app-promotion and catalogue-sales rules [M]. In catalogue sales, Instant Experience is supported only when the Collection format is selected [M].

#### Placement rules that touch traffic and engagement
- Audience Network in-stream video is not available for the Traffic objective and needs video media [M].
- All six objectives can run ads on Facebook, Instagram, Messenger, Audience Network and WhatsApp [M]. This describes the overall reach of the objectives, not a promise that every placement is open for every setting.
- Stories ads can use several objectives and so appear across Meta technologies. A help page holds a table of objectives by Instagram, Facebook and Messenger Stories placement [M]. For Engagement, which Stories are available depends on the engagement type chosen under Conversion at ad set level, and a separate table lists engagement types per Stories placement [M].
- The Instagram API placement values you can use in an ad set are stream, story, explore, reels, explore_home and ig_search [M]. To show ads in Explore home, placements must include both stream and explore [M]. To show ads in Instagram search results, placements must include stream [M]. Video ads in Instagram search results are still rolling out and may not be available on every ad account [M]. To show ads only in Stream or Stories, set instagram_positions to stream or story [M].
- Some Facebook creative formats do not work on Instagram [M].

Placement lists by older objective name:

| Instagram placement | Objectives listed |
|---|---|
| Profile feed | BRAND_AWARENESS, REACH, LINK_CLICKS, POST_ENGAGEMENT, APP_INSTALLS, VIDEO_VIEWS, MESSAGES, CONVERSIONS, STORE_TRAFFIC [M] |
| Reels | BRAND_AWARENESS, REACH, LINK_CLICKS, APP_INSTALLS, VIDEO_VIEWS, MESSAGES, CONVERSIONS [M] |
| Stories | BRAND_AWARENESS, REACH, LINK_CLICKS, APP_INSTALLS, VIDEO_VIEWS, LEAD_GENERATION, MESSAGES, CONVERSIONS, PRODUCT_CATALOG_SALES, STORE_TRAFFIC [M] |
| Explore | BRAND_AWARENESS, REACH, LINK_CLICKS, POST_ENGAGEMENT, APP_INSTALLS, VIDEO_VIEWS, LEAD_GENERATION, MESSAGES, CONVERSIONS, PRODUCT_CATALOG_SALES [M] |
| Web feeds (stream placement; desktop and mobile web) | BRAND_AWARENESS, REACH, LINK_CLICKS, POST_ENGAGEMENT, VIDEO_VIEWS, CONVERSIONS [M] |

How to read it: LINK_CLICKS is the older name behind the Traffic objective's link-click goal, and POST_ENGAGEMENT and VIDEO_VIEWS are older names behind the Engagement objective [I]. Reels ads do not list POST_ENGAGEMENT [M].

#### Instagram carousel limits
A carousel is one ad with several swipeable cards, each with one image or video and a call to action button [M]. Rules for Instagram:

| Item | Rule |
|---|---|
| Minimum cards | At least 3 child_attachments for MOBILE_APP_INSTALLS or MOBILE_APP_ENGAGEMENT; at least 2 for other objectives [M] |
| Maximum cards | If more than 5 attachments are provided, only the first 5 in creation order are used [M] |
| Required | instagram_user_id; only objectives supported in Instagram Ads; each attachment must have a link, the destination of the image click [M] |
| Ignored field | The description field of link_data and of each child attachment is ignored [M] |
| Image size | Crops may be 100x100 or auto-cropped; the final image must be at least 600x600 pixels [M] |
| Video card | Square, at least 600 pixels in each dimension, at most 60 seconds; a thumbnail image is required (matching the video size is recommended, not required) [M] |
| Mixed media | Cards may be images or videos up to 120 seconds each, and photos and videos can be mixed [M] |
| End card | multi_share_end_card has no effect on Instagram because end cards are not available there [M] |

Stories carousel: up to ten images or videos [M]. By default the number of cards shown is tailored for performance (carousel_delivery_mode optimal_num_cards, the default); choosing fixed_num_cards sets a fixed number [M]. For standalone Stories a fixed count can be chosen, with a maximum of 3 cards shown before Expand Story [M]. A fixed count may increase what you pay for results [M]. With a fixed count, standalone Stories carousel videos can be up to 15 seconds per card [M]. Standalone Stories carousels allow 9:16 and non-9:16 but not mixed aspect ratios; mixed or automatic placements have no 9:16 format [M]. Some carousel behaviours differ between Facebook and Instagram, and the differences apply only to the Instagram placement [M].

Why the warning on fixed counts: the system tailors the card number to results by default, so forcing a number removes a choice it would otherwise optimise [I].

#### Common mistakes
- Giving an Instagram carousel only one card, or an Instagram app-promotion carousel only two (it needs three).
- Choosing Messaging apps under Engagement and uploading a collection ad; the allowed list has no collection.
- Setting a fixed Stories card count and then comparing cost with automatic delivery without allowing for the platform's warning above.

Sources: F9–F11, F40–F43, F46, F67–F84, F85–F89, F90–F94, F115, F146, F148–F150, F184, F185, F186, F187, F192–F194, F220, F240, F293, F304, F316, F354–F356, F116

### 2.3 Link clicks, outbound clicks and landing page views

Four click-style numbers appear in Ads Manager, and they rarely match. This section defines each, shows why they differ, and walks through an example.

#### The four numbers
| Metric | What it counts | Notes |
|---|---|---|
| [**Link click**](14-glossary.md#link-click) | A click on a link in the ad. A help-page summary describes link clicks as covering destinations on or off Meta technologies [M]. | The link-click performance goal is the one paired with "Get more website visitors" [M]. |
| [**Outbound click**](14-glossary.md#outbound-click) | Only clicks that take people off Meta technologies such as Facebook and Instagram [M]. | For formats that open into a full-screen experience, outbound clicks may give more insight into ad performance [M]. |
| [**Landing page view**](14-glossary.md#landing-page-view) | A click after which the destination actually loaded (see below). | Needs the Meta pixel (see below) [M]. |
| Clicks (all) | Many kinds of interaction, not only link clicks [M]. | Do not use it as a traffic count. |

Plain words first: a link click is the tap; an outbound click is a tap that leaves Meta; a landing page view is a tap whose page arrived. Each one is a subset or stricter version of the one before it, in the normal case [I].

#### Why the numbers differ
Between the tap and the page appearing, several things can go wrong: the person taps and changes their mind, the page loads slowly and they leave, the page fails, or the tracking code never runs. A link click is registered at the tap; a landing page view is registered only when the page loads and the tracking code fires. The gap is lost people. Outbound clicks differ from link clicks wherever the link keeps the person inside Meta. In an Instant Experience (a full-screen experience that opens from the ad, see 2.8), a link to a website or other off-Meta destination is reported only as an outbound click [M].

#### Landing page view: what it needs and how it is counted
- Optimising for landing page views shows the ad to people most likely to click it and fully load the website [M].
- You must have a working web page or a shop on Facebook or Instagram [M].
- Reporting landing page views requires creating and installing a **Meta pixel**, a snippet of code on your site that reports visitor actions to Meta [M]. The pixel counts a landing page view when it fires a PageView, PixelInitialised or ViewContent event [M]. The "Attract more website visitors" goal uses the Meta pixel and the Landing page views performance goal [M].
- Where events cannot be counted directly because data is partial or missing, statistical modelling may estimate some landing page views [M].
- Starting in June 2025, Instant Experience no longer counts as a landing page view [M].
- Landing page view reporting for app or deep-link destinations was not found in the platform pages read; see What is not known.

#### Charges
Choosing link clicks as the charge basis means the ad is charged per link click, called cost per click (CPC) [M]. Under CPC pricing an ad that receives no link clicks is not charged [M]. Choosing impressions means charging per 1,000 impressions (CPM), and an ad with no impressions is not charged [M]. No platform page found states how landing page view optimisation is billed; see What is not known.

#### Worked example: click versus view drop-off [I]
A website-traffic ad set spends $400. `[I]` Ads Manager reports:

| Step | Count | How it is derived |
|---|---|---|
| Link clicks | 500 `[I]` | reported |
| Outbound clicks | 470 | reported; 30 clicks stayed inside Meta, for example opening an Instant Experience or profile |
| Landing page views | 410 `[I]` | reported |

- Cost per link click = $400 / 500 = $0.80.
- Cost per outbound click = $400 / 470 = $0.85.
- Cost per landing page view = $400 / 410 = $0.98.
- Drop-off from link click to landing page view = (500 - 410) / 500 = 18%, so 82% of clicks produced a loaded page.

What the numbers drive: if the drop-off were 50% rather than 18%, the page would be slow, the pixel missing, or many clicks accidental. Fix the page or the tracking first. The same drop-off can also come from a tracking problem rather than a real loss of visitors; look at the pixel before changing the ad (see the AI-assistant table below, which gives one heuristic).

#### Interaction with targeting expansion
For campaigns optimised for link clicks or landing page views, the API does not accept the targeting_optimization field. This rule applied from the version 19.0 change on 2024-01-23 and to all versions from 2024-04-22 [M]. See 2.10 for the full target-expansion rule.

#### Common mistakes
- Reading "link clicks" as visitors. A link click can end before the page loads.
- Expecting landing page views without a working pixel or without a working destination.
- Treating outbound clicks as a clean count of site visits. In full-screen formats, links inside the experience show up only as outbound clicks, so the counts depend on the format [M].

Sources: F95, F96, F101, F102, F103, F104, F106, F107, F110, F113, F117–F121, F239, F357, F358, F33

### 2.4 Video views and ThruPlay as a traffic-adjacent goal

#### What the video views goal is
A [**video view**](14-glossary.md#video-view) is a counted play of a video ad. Meta counts plays in more than one way, and the goal you choose decides which way the delivery system tries to maximise. The two goal types that appear in the platform's own setup pages are ThruPlay and 2-second continuous video views [M].

[**ThruPlay**](14-glossary.md#thruplay) is the count of people who watched a video to a defined depth. A Meta help page states that a 15-second ThruPlay is counted when someone watches at least 15 seconds of the video [M] ([source](https://www.facebook.com/business/help/2051461368219124)). The Meta AI assistant answer says a ThruPlay counts when someone watches at least 15 seconds, or to the end if the video is shorter than 15 seconds [A]. A platform goal page states that a shorter video counts at 97% completion, and that a 6-second ThruPlay option also exists [M] ([source](https://www.facebook.com/business/help/2051461368219124)).

A **2-second continuous video view** counts when the video plays for 2 continuous seconds or more, measured in real time on the player [A]. A practitioner paraphrase of Meta's definition adds that at least 50% of the video's pixels must be on screen for those seconds [P]. Neither is stated on a platform page found.

#### Where video views sit in the objective structure
- Video views is no longer a standalone objective. Video views optimisation is now chosen through the Awareness or Engagement objectives [M]. Traffic, Leads, App promotion and Sales do not optimise for video views, but can run video-format ads [M].
- In Engagement, set the conversion location to "On your ad" and the engagement type to Video views [M]. The goal "Get more video views" maps to Engagement, On your ad location and the Video views performance goal [M].
- Engagement video views with ThruPlay or 2-second continuous video views supports only the video format, and requires a video creative [M].
- Awareness with ThruPlay or 2-second continuous views supports image, video and carousel formats [M]. Awareness ThruPlay is covered in module 20.
- For Instagram API video-view ads, the description and video_data fields are optional, and either image_hash or image_url must be provided [M].
- Branding ads in Instagram Stories show only the advertiser's Instagram name and profile picture; message, title, link and caption cannot be set [M]. A Stories video_data object can be used for REACH, VIDEO_VIEWS or LINK_CLICKS [M].
- Video views is among the optimisation goals not available for teens (see 2.11) [M].

#### Why the choice matters (mechanism)
The delivery system finds people who are likely to take the action you chose. If the action is "watch", it favours people who tend to watch videos; if the action is "click", it favours people who tend to click. These are different groups, so the same video, budget and audience produce different results under each goal. That is why a views-versus-clicks experiment (Evidence below) shows far more views under one goal and far more clicks under the other [I].

#### Formula and worked example
Cost per ThruPlay = amount spent / number of ThruPlays [I].
Example: $200 spent and 8,000 ThruPlays gives $200 / 8,000 = $0.025 per ThruPlay [I].

#### When it is the wrong choice
- When the aim is website visits or conversions: the video-view goal does not optimise for clicks. Use Traffic or a conversion objective.
- When the audience is teens, because the goal is not available [M].
- When the platform does not allow it for your format: static images cannot use it in Engagement [M].

Sources: F47, F100, F143–F145, F147, F148–F151, F154, F156, F172, F189, F191

### 2.5 Post engagement and the engagement objective

#### What counts as engagement
[**Post engagement**](14-glossary.md#post-engagement) is the performance goal that tries to get people to interact with the ad post itself rather than leave for a destination. The platform pages read do not list which interactions are counted; see What is not known. The Engagement objective is wider than post engagement: it holds several conversion locations, each with its own performance goals [M].

#### Engagement conversion locations and what they optimise
| Conversion location | Engagement type or goal | Formats | Notes |
|---|---|---|---|
| On your ad | Video views, Post engagement or Event responses [M] | Video views: video only. Post engagement and Event responses: image and video only [M] | Goal "Get more post engagements" maps to Engagement, On your ad and Post engagement [M] |
| Website or App | Performance goals not listed on the platform pages read (see Hypotheses for an AI-assistant list) | All five formats [M] | |
| Messaging apps | In click to WhatsApp setups, ad sets can optimise for CONVERSATIONS or LINK_CLICKS [M] | Image, video and carousel only [M] | See 2.9 |
| Facebook Page | Maximise number of Page likes [M] | Image and video only [M] | See 2.6 |
| Calls | Maximise number of calls [M] | Image, video and carousel [M] | A campaign that includes call prompts must use the Engagement objective [M] |
| Facebook group | Link clicks [M] | Image and video only [M] | |

Ad set billing events (how you are charged) are one of seven allowed values in the CLI [M]; the billing event is determined by the optimisation goal you choose [M].

#### How call to action and default buttons behave for post engagement
For POST_ENGAGEMENT ads that use link_data, a call to action button is shown: yours, or the default LEARN_MORE [M]. When a message hyperlink is used with photo_data, or video_data has no call to action, a default LEARN_MORE button linked from the message is produced [M].

#### Limits of optimising for engagement
1. **It is not a conversion.** The system finds people who engage; engagement type "On your ad" ends on the ad itself, so nothing guarantees a visit, lead or sale [I]. This is why Results for an Engagement campaign count only the engagement action, and why other columns such as Page Likes are not in Results [M].
2. **Teens.** Post engagement and video views are among the goals not available for teen audiences; app events, leads and conversations are also on that list [M].
3. **Format limits.** Engagement locations other than Website, App and Messaging restrict you to image and video (and no carousel or collection) [M].
4. **Setup surfaces.** Engagement ad setup and reporting are available on desktop and in the Ads Manager app [M].
5. **Daily checks.** Meta advises that daily checks flag major drops in reach or engagement, but that you avoid immediate changes unless there is a critical issue [M].

#### Common mistakes
- Using Engagement to get sales; the Sales objective exists for that.
- Choosing a carousel with a Post engagement goal; the allowed formats are image and video.
- Changing settings on the first day of a dip; the platform's advice is to wait unless something is critical.

Sources: F20, F25, F26, F176, F178, F179, F181, F182, F186–F190, F192–F195, F213, F237

### 2.6 Page likes, follows and Instagram profile visits

#### Three goals, three definitions
- A [**Page like**](14-glossary.md#page-like) is a person liking a Facebook Page. It is the result when the performance goal is Maximise number of Page likes [M].
- A [**follow**](14-glossary.md#follow) is a person choosing to see an account's future posts. The platform pages read do not define it; no performance goal named "follows" appears in them [I]. The Instagram goal "Visit your profile" is described as best for overall brand awareness and gaining new followers, which is the closest official link between ads and follows [M].
- A [**profile visit**](14-glossary.md#profile-visit) is a person landing on your Instagram profile or Facebook Page after tapping the ad. It is the result when the performance goal is Profile visits [M].

#### How each is set up
| Aim | Where | Objective, location, goal |
|---|---|---|
| Page likes | Ads Manager | Engagement, Facebook Page location, Page likes goal; formats image and video only [M] |
| Instagram profile visits | Ads Manager | Traffic, Instagram profile location, Profile visits goal ("Get more profile visits") [M] |
| Instagram "Visit your profile" | Instagram app | Traffic, Instagram or Facebook profile location, Profile visits goal [M]; tapping the ad sends people to your Instagram profile [M] |

Why profile visits sit under Traffic and Page likes under Engagement: Page likes happen on the Facebook Page (an on-Meta action, counted as engagement), whereas a profile visit is a destination visit, which is Traffic's structure [I].

#### The five Instagram app goals
Instagram offers five primary ad goals when you create ads on instagram.com or in the app [M]. Choose from the ad's main objective, target audience and content [M]. The four whose descriptions were found:

| Instagram goal | Best for | Extra notes |
|---|---|---|
| Visit your website | Bookings and driving traffic to a web page [M] | |
| Visit your profile | Overall brand awareness and gaining new followers [M] | Tapping the ad opens your Instagram profile [M] |
| Mix of actions | Several goals at once, such as engagement and follows [M] | |
| Make a purchase | Sales through a Shopify store [M] | Needs a Shopify account with the Facebook and Instagram app enabled on Shopify; run it longer than other goals [M] |

Meta also advises including an explicit call to action such as Shop now or Learn more to improve results [M].

#### Account requirements
- A standard ad creative requires a Facebook Business Page ID as its ad identity [M].
- If the Instagram account is connected to a Page or is a Page-backed Instagram account, the creative must use that same Page [M]. Creatives for Instagram-only or mixed placements need both the Instagram account ID and a Facebook Page ID [M]. You must know your Instagram account ID before creating Instagram ads through the Marketing API [M].
- Campaigns, ad sets and ads for Instagram are created the same way as for Facebook; Instagram ads follow the same review policies [M]. The minimum spend budget for Instagram ads is the same as for Facebook self-serve ads, with limits that differ by currency and by bid_amount [M].
- Do not create WEBSITE_CLICKS ads that link to your Facebook Page or Instagram profile; this can cause an API error. To promote a Page, use PAGE_LIKES ads [M].

#### Profile visit ads in the Marketing API
Creating profile visit ads through the Marketing API is in limited availability and rolling out gradually [M]. They support image, video, carousel and slideshow creatives [M]. For each ad you choose the destination: Instagram profile, Facebook Page, or both [M].

#### Partnership ads
A partnership ad runs with a business partner's Page. You find the partner's Page by name or ID, or from a list, then click Done; the published ad displays as your Page with the partner's Page [M]. The branded content tag can be added through Page composer, Pages Manager app, Meta Ads Manager, Meta Business Suite, Facebook live videos or various APIs [M]. In Meta Business Suite you create the post from the Content tab with Create post at the top right, and choose the Page under Post to [M]. Under-18s in the EU, EEA and Switzerland may no longer take part in partnership ads [M] (see 2.11).

#### Common mistakes
- Pointing a Traffic website ad at your profile URL; use the profile visits goal, which exists for it.
- Reading Page likes in a Traffic campaign: they appear in other columns, not in Results [M].
- Expecting profile visits to equal follows; the conversion from visit to follow is yours to measure [I].

Sources: F198–F200, F201–F208, F209–F212, F213, F214–F216, F217–F220, F21, F22, F24, F108, F109, F267, F315, F318, F319, F320, F210, F215, F340

### 2.7 Event ads and event responses

#### What an event response is
An [**event response**](14-glossary.md#event-response) is a person marking Going or Interested on a Facebook event as a result of seeing your ad [M, I]. The metric that measures cost is simple: cost per event response = amount spent / number of event responses [M].

Worked example [I]: $150 spent and 60 event responses gives $150 / 60 = $2.50 per event response.

#### Which objectives can promote an event
Event ads can use three objectives: Engagement, Traffic or Sales [M]. The objective you choose determines which placements are available for the event ad [M].

| Objective | When it fits | Limits |
|---|---|---|
| Engagement | Events with or without tickets [M]. With Event responses as the engagement type, the goal is event responses [M] | Event responses supports image and video formats only [M] |
| Traffic | In-person events with tickets only [M] | Traffic and Sales require the single image or video ad format when creating the ad [M] |
| Sales | In-person events with tickets only [M] | Same format rule as Traffic [M] |

Why Traffic and Sales are limited to ticketed in-person events: both lead to a destination or purchase, so the event needs something to sell or visit [I].

#### Metrics and why they do not match
- The count of people marked Going or Interested on the Facebook event is usually higher than the ad's event responses, because people respond through the event page, through shares and organically, not only via the ad [M, I].
- The On-Facebook purchases metric is only available when event access is sold through the Facebook event page [M]. If you sell tickets on your own site, ticket sales appear through your tracking (the Meta pixel or Conversions API), not this metric [I].
- To validate that website events reach Meta, you can pass a test_event_code with test requests; the code is in Events Manager under Data Sources, then Your Pixel, then the Test Events tab [M].

#### Common mistakes
- Choosing Traffic for a free event; only ticketed in-person events qualify.
- Comparing "Interested" counts on the event page with ad event responses; they measure different things.
- Using a carousel for an Event responses goal; only image and video are allowed.

Sources: F44, F45, F195, F229, F230, F238, F240–F245

### 2.8 Calls to action, interactive elements and Instant Experience

#### Call to action
A [**call to action**](14-glossary.md#call-to-action) (CTA) is the button on the ad, such as Learn more or Shop now. Meta advises including an explicit one to improve results [M]. There are fourteen allowed button types in the CLI, and a dynamic creative (DCO, where the system assembles combinations of assets) accepts up to 5 CTA types [M]. Not every CTA type works for every ad, and the Ads Product Guide shows which type fits your objective [M].

#### Data and CTA requirements on Instagram (Marketing API)
| Situation | Rule |
|---|---|
| No call_to_action given with link_data | A default CTA appears: LEARN_MORE, with the link from link_data [M] |
| call_to_action set explicitly | Its link must match the link in link_data [M] |
| video_data used | A call_to_action is required [M] |
| App ads using link_data | The CTA link must match the link_data link [M] |
| App install or app engagement ads | call_to_action is required in link_data or video_data; links must point to an Apple App Store or Google Play URL; the overlay shows the Page name and View in App Store (iOS) or View in Play Store (Android) [M] |
| Stream LINK_CLICKS or CONVERSIONS | A CTA button can be set in link_data or video_data [M]; the Page name and display URL appear in a one-tap image overlay, which does not show for video creative [M] |
| POST_ENGAGEMENT with link_data | A CTA is shown, yours or default LEARN_MORE [M] |
| Carousel card | Each card has a CTA button; if none is given, Instagram defaults to Learn more with the card link [M] |
| Stories direct response ads | A CTA button is shown; if none is set in link_data, a Learn More button uses the link_data link [M] |
| Stories branding ads | A CTA button also appears when link is set in video_data [M] |
| Stories (any) | Donate, Donate Now, Save, Call Now and Get Directions are not supported [M] |
| Instagram Stories data types | photo_data for REACH only; link_data for LINK_CLICKS only; video_data for REACH, VIDEO_VIEWS or LINK_CLICKS [M] |

Using hashtags in the message of Instagram ads is recommended by Meta as a best practice [M].

#### Interactive elements: product tags
Product tags are added to Instagram ads through product_tag_spec inside interactive_components_spec [M]. Automated tagging picks matching catalog products for single-image or carousel-image ads you upload [M]. The position x and y values are required for image ads and optional for video ads [M].

#### Instant Experience
An [**Instant Experience**](14-glossary.md#instant-experience) is a full-screen experience that opens when someone taps an ad. Metrics Meta reports for it:
- **View time**: the average total time, in seconds, that people spent viewing it [M].
- **View percentage**: measured only for the first experience when several are linked, while view time covers all of them [M].
- A link inside it that leads to a website or other off-Meta destination is reported only as an outbound click [M].
- Since June 2025 it no longer counts as a landing page view [M].
- In catalogue sales it is supported only with the Collection ad format [M].

What this drives: if you compare Instant Experience traffic with a regular link-click ad, the outbound click count is the like-for-like measure [I].

#### Messaging CTA caution
For website ads that click to message, use a non-messaging CTA such as LEARN_MORE; messaging CTAs like WHATSAPP_MESSAGE, INSTAGRAM_MESSAGE and MESSAGE_PAGE are not compatible [M]. Only WhatsApp Flows meeting listed criteria can be used for a Flows CTA in a creative [M] (see 2.9).

#### Common mistakes
- Setting a CTA link that differs from the ad link; the API requires a match.
- Putting a Save, Donate or Get Directions CTA on Stories.
- Reading Instant Experience clicks as landing page views after June 2025.

Sources: F4, F66, F83, F98–F100, F103, F104, F112–F114, F116, F117, F142, F177–F180, F249–F267, F286, F287, F303, F349

### 2.9 Click to message from traffic goals

Messaging ads send people into a chat (WhatsApp, Messenger or Instagram Direct) instead of a web page. Module 08 covers messaging campaigns in full; this section covers only how Traffic and Engagement connect to them.

#### Which objectives and locations
- Click to WhatsApp campaigns accept four objectives: Engagement, Leads, Sales and Traffic [M]. A campaign that includes call prompts must use the Engagement objective [M].
- Website to WhatsApp ads support Sales, Traffic, Engagement, Leads and Awareness [M]. Website to Messenger ads support Sales, Traffic, Leads and Awareness [M]. Website to Instagram Direct ads support Sales, Traffic and Leads [M].
- Under Traffic, the conversion location is Website, App or Messenger [M]. "Get more messages" maps to Traffic, Engagement, Leads or Sales objectives, Messaging apps location and Conversations goal; "Get more WhatsApp messages" maps to WhatsApp location and Conversations goal [M].
- Engagement-objective ad sets can optimise for CONVERSATIONS or LINK_CLICKS; Leads-objective ad sets can optimise only for CONVERSATIONS [M].

#### Setup rules for click to WhatsApp ad sets
| Field | Rule |
|---|---|
| billing_event | Must be IMPRESSIONS; Meta bills when the ad is shown [M] |
| destination_type | Must be WHATSAPP for single-destination ad sets [M] |
| promoted_object | page_id required; whatsapp_phone_number optional and names the number tied to the ad set [M] |
| campaign_id | Must be a valid click to WhatsApp campaign [M] |
| Formats | Image, video, carousel or slideshow [M] |
| Greeting message | Customised in page_welcome_message under object_story_spec [M] |
| Flows | The flow_id must belong to the same WhatsApp Business account as the promoted phone number; if the message triggers Flows, work with your BSP (business solution provider) and agencies before updating it [M] |

Why impressions billing matters: you pay for showing the ad, not for chats started, so the cost per chat depends on how many people who see it start one [I].

#### Setup rules for website ads that click to message
- The ad set destination_type must be WEBSITE or UNDEFINED; MESSAGING_WHATSAPP, MESSAGING_MESSENGER and MESSAGING_INSTAGRAM_DIRECT must not be used [M].
- A Facebook Page must be linked to the messaging destination: a WhatsApp Business number, Messenger, or an Instagram Professional account [M].
- The message_extensions property in asset_feed_spec sets the channel: type whatsapp for Website to WhatsApp, type instagram_message for Website to Instagram Direct [M].
- Use a non-messaging CTA such as LEARN_MORE; WHATSAPP_MESSAGE, INSTAGRAM_MESSAGE and MESSAGE_PAGE are not compatible [M].
- An ad account with Marketing API access is required [M]. Publish by sending a POST to the ad ID with status ACTIVE [M].
- Tagging messages in the Facebook or Messenger channel is covered in a separate help article [M].

#### Common mistakes
- Using a messaging CTA on a website ad that clicks to message.
- Choosing the Leads objective for click to WhatsApp and expecting any goal other than conversations.
- Updating a welcome message that triggers Flows without checking the Flows owner.

Sources: F5, F6, F7, F31, F181, F182, F269–F287, F289, F290, F291, F305, F306

### 2.10 Setting up through the API and the Ads CLI

The Marketing API is Meta's programming interface for ads. The Ads CLI is a command-line tool on top of it. Module 26 covers tooling; this section lists where traffic and engagement settings appear.

#### Beginner command and field table
| What you do | Where | Rule |
|---|---|---|
| Sign in | Ads CLI | Uses a Meta admin system user access token [M] |
| Fetch extra fields | list and get commands | --fields passes fields to the Marketing API unchanged [M] |
| Create child objects | create commands | Parent ID given as a flag: --campaign-id for adset create, --adset-id for ad create [M] |
| Find the business | CLI | If no business ID is passed, it is found from the configured ad account [M] |
| Choose the Page | creative commands | --page-id takes IDs from page list [M] |
| Pixel or tracking | ad | An ad takes either a pixel ID or tracking specs, not both [M] |
| Campaign objective | campaign | Six OUTCOME_ values [M] |
| Optimisation goal | ad set | One of thirteen listed values; must match the campaign objective [M] |
| Billing event | ad set | One of seven values; determined by the optimisation goal [M] |
| Pacing | ad set | standard, no_pacing or day_parting; day_parting needs an ad set schedule [M] |
| Creative edits | creative | Some creative fields cannot be changed after creation; make a new creative [M] |
| Publish | ad | POST to its ID with status ACTIVE [M]; a creative set to PAUSED stays unpublished until an ad activates it [M] |
| Instagram positions | ad set | instagram_positions stream or story to limit placements [M] |
| Ad creative via API | creative | Creates an unpublished post on the Page [M] |

#### Change notice: target expansion
Change dated 2024-01-23 (version 19.0 rules; applies to all versions from 2024-04-22) [M]:
- targeting_optimization is not accepted for campaigns optimised for link clicks or landing page views [M].
- It is also not accepted for the optimisations previously forced into Advantage Detailed Targeting with no opt-out: conversions, value, app installs, app events, conversations. For those the API sets targeting_as_signal to 1 or 3 automatically [M].
- For impressions, video views, reach, engagement, ad recall lift or lead campaigns, targeting_as_signal must be null or 0, otherwise the call errors [M].

In plain words: targeting_as_signal controls whether the targeting you set is treated as a hint rather than a hard limit [I]. Your API call must set it the way each optimisation requires.

#### Webhook subscriptions (monitoring changes)
Ad account subscriptions notify your app of changes. The app must first subscribe to the subscriptions field on the ad_account object; then subscriptions are created with POST to the ad account subscriptions path [M]. Creating, updating or deleting needs the ads_management permission and write access; listing needs ads_read or ads_management [M]. Event types: OBJECT_CREATED (filtered by entity_type only), OBJECT_UPDATED (needs a field; no value and operator means any change), INSIGHTS_UPDATED (needs field, value and operator: GREATER_THAN, LESS_THAN, IN_RANGE or NOT_IN_RANGE), INSIGHTS_MILESTONE_REACHED (operator EQUAL only) [M]. Cost, spend and cost-per values are in the account currency's minor unit, such as cents [M]. A subscription can be enabled or disabled by PATCH [M]. Scheduling-only inputs such as time_preset, attribution_window, budget-pacing ratios, formula filters and recommendation-readiness flags cannot be used [M]. The objective field applies to campaigns only and accepts IN or NOT_IN [M]. Milestone conversion counts have a minimum of 1 [M].

#### Conversions API helpers
The Meta Business SDK must be installed before using the advanced Conversions API features [M]. In Python, set_request_context auto-fills fbc, fbp, event_source_url and referrer_url when empty [M]; client_ip_address is auto-filled in PHP and Node.js only [M]; in Node.js client_user_agent is not filled and you must set it [M]. It never overwrites values you set yourself [M].

Sources: F2, F8, F13, F97, F101, F183, F224, F225–F228, F231–F237, F251, F295–F302, F305, F307–F317, F350, F351, F176, F222

### 2.11 Teen advertising rules affecting engagement and traffic ads

"Teens" here means people under 18 in an ad's audience. The minimum age on Facebook and Instagram is 13, so ads target only people who are at least 13 [M]. Some places set a higher minimum age, such as 16 in Australia [M]. Module 13 covers policy in full.

#### What is unavailable when ads reach teens
Some audience and campaign options are unavailable when the audience includes people under 18 [M].

| Area | Rule for teen audiences |
|---|---|
| Audience options (worldwide) | Gender, language and lookalike audiences cannot be used [M] |
| Location | Targeting smaller than a city, such as postcode or pin drop, is unavailable [M] |
| Detailed targeting | Interests, behaviours and demographics are unavailable [M] |
| Custom audiences | Engagement custom audiences built from the listed sources are unavailable [M] |
| Optimisation goals | App events, video views, post engagement, leads and conversations are unavailable [M]; app installs, impressions, reach, link clicks and off-site conversions remain [M] |
| Product media | Ads with product media and certain optimisation goals are unavailable [M] |
| Bid strategy | Cost per result goal unavailable; bid cap remains [M] |
| Frequency | Target frequency unavailable; frequency cap remains [M] |
| Placements | Feed, right column, Stories, in-stream video (mobile), Explore, Reels and WhatsApp Status remain; Facebook Business Explore and Audience Network are unavailable [M] |
| Advantage+ app campaigns | Cannot be used to reach teens; the minimum audience age is automatically adjusted [M] |

Consequence for this module [I]: a Traffic ad with Link clicks can reach teens, but an Engagement ad optimising for Post engagement or Video views cannot, and engagement custom audiences built from the listed sources are also unavailable [M].

#### Measurement
Campaigns linked to Conversion Lift and/or Brand Lift tests deliver to teen audiences [M]. Conversion Lift includes teens in measurement and shows them as one cohort with no age breakdown [M]. Brand Lift polls do not reach teens, so teens are excluded from all Brand Lift results [M].

#### Regional rules
In the EU, EEA and Switzerland, ads with those locations cannot reach people under 18 [M]; ads with those locations still deliver to people 18 or over [M]. For under-18s in those regions, some ad capabilities may no longer be available [M], and they may no longer run ads or boost posts for an Instagram account [M] or take part in partnership ads [M]. At the time of the page, under-18s can still run some types of ads for a Page, but only if the Page is not linked to an under-18 Instagram account [M].

#### What changed in terms
Separately, a Meta newsroom post on its approach to updating commercial terms says Meta will revise the proposed changes after deeper consultation, in three phases (listening, considering feedback, further engagement before rollout), and will notify account holders before new terms take effect [M]. No platform page found says what the revised terms contain.

Sources: F216, F322–F348, F359, F189, F345, F346

### 2.12 Meta recommendations and practitioner playbooks

Meta's own guidance in the sources read is short and is gathered here, separated from practitioner advice (in Evidence and Hypotheses after 2.13).

#### What Meta recommends
1. Choose the objective that is closest to your main marketing goal when a goal fits several [M].
2. Pick the Instagram goal from the ad's main objective, audience and content [M].
3. Include an explicit call to action such as Shop now or Learn more [M].
4. Use hashtags in the message of Instagram ads [M].
5. Check results daily for major drops in reach or engagement, but do not make immediate changes unless there is a critical issue [M].
6. Run the Make a purchase goal for longer than other goals [M].

Meta's pages give no further reasoning for these in the sources read.

#### How to read the other voices
- Practitioner articles ([P]) report tests and opinions; they apply under stated conditions and can lag platform changes.
- Creator videos ([S]) and Meta AI answers ([A]) are claims to test.

Sources: F18, F22, F24, F25, F267, F349

### 2.13 Troubleshooting low delivery, charges and click mismatches

| Symptom | Likely cause | Fix |
|---|---|---|
| Error 1815159 when setting an ad | Format does not match the objective and settings [M] | Use a format allowed for that objective and location (2.2) |
| API error on a website-click ad that points at your Page or profile | WEBSITE_CLICKS ad linking to the Page or profile [M] | Use PAGE_LIKES for Pages or profile visits for Instagram [M] |
| API error on targeting fields | targeting_as_signal or targeting_optimization set against the 2024 rule [M] | See 2.10 |
| Optimisation goal rejected | Goal does not match the campaign objective [M] | Align goal and objective |
| No delivery in the EU | EU delivery requires a DSA beneficiary and a DSA payor [M] | Add both (DSA is the EU Digital Services Act) |
| Ad set not pacing as expected | Pacing set to day_parting without a schedule [M] | Add an ad set schedule, or use standard |
| Fewer results than expected under Engagement or Traffic | Teen audience, so goals or targeting unavailable [M] | Check 2.11 |
| Link clicks far above landing page views | People tap but the page does not load or the pixel does not fire [I] | Check page speed and pixel (2.3) |
| Outbound clicks below link clicks | Some clicks stayed inside Meta, for example in an Instant Experience [M] | Use outbound clicks for full-screen formats |
| Zero charge with no result | Under CPC an ad with no link clicks is not charged; under CPM an ad with no impressions is not charged [M] | Nothing to fix; check delivery |
| Stories carousel costing more | Fixed card count set [M] | Return to optimal_num_cards |
| Video ads missing from search placement | Rollout is not finished on every account [M] | Wait or use other placements |

Charges, restated: you are charged per link click when you choose link clicks, and per 1,000 impressions when you choose impressions; billing events are set by the optimisation goal [M]. Click to WhatsApp ad sets bill on impressions [M]. Module 11 covers delivery in depth.

Sources: F40, F101, F13, F106, F107, F117, F146, F102–F104, F199, F200, F237, F270, F325, F351–F353, F354–F356, F79, F357, F358

### 2.148 Calls to action, interactive elements and Instant Experience (continued: Instagram ad text, cards, product tags and partnership ads)

#### Text limits and links in Instagram ad text
An Instagram ad has several text fields. The **message** is the main caption. The **description** is secondary text. The **caption** field, in the Marketing API (the programming interface for building ads), is the field that sets the displayed web address. Each of these three fields can hold at most 2,200 characters [M]. A message can contain at most 30 hashtags [M]. A web address typed inside a message field is not clickable on Instagram [M].

Why this matters: because a typed address does nothing, the click has to come from the [**call to action**](14-glossary.md#call-to-action) button or the link overlay, not from the text [I]. Pasting a URL into the message therefore gives the viewer something to read but nothing to tap [I].

The caption field controls what the overlay shows. If you do not set it, the overlay shows the link URL itself [M]. If the link is not user friendly (for example a long address full of tracking codes), set the caption to a readable display address and that is shown instead [M].

Worked example [I]: a link that is 140 characters of tracking parameters would show as-is. Setting the caption to `shop.example.com/spring` shows only that short text in the overlay. A message of 2,150 characters is within the 2,200 limit. A message of 2,250 characters is 50 characters over and would be rejected.

Common mistakes: relying on a link inside the message to drive traffic; going past 2,200 characters in any of the three fields; using more than 30 hashtags.

Instagram Stories ad creatives may use only photo, video or link data types in the creative definition (photo_data, video_data or link_data) [M].

Sources: F452, F453, F454, F455, F448, F456

#### Carousel cards through the API
A **carousel** is one ad holding several swipeable cards, each with its own picture or video. When you build one through the API, nothing is filled in for you on image cards: each image card must set either picture or image_hash (a reference to an image already uploaded), because the image is not copied down from the main link data [M]. A video card uses video_id inside its child_attachment (the object that describes one card), and its thumbnail uses image_hash or picture in that same child_attachment [M]. The fixed-number-of-cards option is not supported for Catalog Sales [M].

Common mistake: leaving the image out of a card and expecting the ad's main image to be used [I].

Sources: F449, F450, F451

#### Product tags
A **product tag** is a label placed on an image or video that links a viewer to a product in your catalog (your uploaded list of products). A product must be approved before it can be tagged in an ad [M]. Two modes exist:

| Mode | How it works |
|---|---|
| Automated tagging | On by default. It also adds product tags when the ad's destination URL matches catalog items [M]. You opt a product item out by setting enroll_status to opt_out [M]. |
| Your own tags | You specify them in product_tag_spec. Doing so turns automated tagging off for that ad [M]. |

Setting enroll_status and product_tag_spec together returns an error [M]. Decision this drives: choose automated tagging when the destination URL already matches catalog items and you accept the system's choices; specify tags yourself when you need control over exactly which products are marked [I].

Sources: F443, F444, F445, F446, F447

#### Partnership ads (branded content)
A **partnership ad** promotes content published together with a business partner, so that the ad shows both your Page and the partner's Page. The branded content tag can be added only if you have access to the branded content tool [M]. Before publishing, provide all necessary disclosures, including ones showing the commercial nature of the content [M].

In Ads Manager:
1. In the Identity section, your Page is the Primary identity and the partner Page is the Partner identity [M]. The second identity is added with Select second identity [M].
2. Turn on the Partnership ad toggle, which sits below Identity, before publishing [M].

When posting from your Page, you choose the business partner by entering their Page name or URL [M]. In Post details, open More features, then click Tag brand to add the partner [M]. For a live video on a computer, choose Webcam or Streaming software as the video source in the Stream setup tab [M]. On mobile, open the menu in the bottom right and select Tag a brand partner [M]. Once the partner is added, the live video is tagged with the partner brand [M]. The help page notes that steps may differ slightly for some objectives [M].

Sources: F511, F512, F513, F515, F516, F517, F518, F519, F520, F523, F524, F525

### 2.159 Click to message from traffic goals (continued: API details)

#### Choosing messaging
For messaging campaigns, set the conversion location (the place where you want the result to happen) to messaging apps [M]. On the Instagram boost goal list, the Message you goal is described as best for building trust and connecting with potential customers through direct messages [M].

Sources: F501, F502

#### Click to WhatsApp ads through the API
Steps, in order:
1. Get a Page access token (a credential tied to a Facebook Page) from a person who can perform the ADVERTISE task on that Page [M].
2. Create the ad set. If you use a daily budget, set end_time to 0 or leave it empty so it runs with no end date [M]. bid_strategy accepts LOWEST_COST_WITHOUT_CAP, LOWEST_COST_WITH_BID_CAP or COST_CAP, and LOWEST_COST_WITHOUT_CAP is the default [M]. Ad set status defaults to ACTIVE if you give no status value [M]. Because of that default, set the status yourself if you do not want the ad set to be eligible to deliver as soon as an ad inside it goes live [I].
3. If the creative uses a WhatsApp Flow (an interactive screen opened inside the conversation), the Flow can have no more than 8 components on its screen and must be static, meaning it has no data exchange [M].
4. Publish. After publishing, the ad shows PENDING_REVIEW until Meta approves it, then it becomes ACTIVE automatically and is delivered [M].

Sources: F462, F457, F458, F459, F460, F461, F463

#### Website ads with a click-to-message destination
These need an access token that carries the ads_management permission [M]. Creating a standalone creative with message_extensions through POST /adcreatives is not supported and returns error code 3 [M]. Instead, pass the creative inline in the POST /ads request [M]. To go live, change the ad status from PAUSED to ACTIVE [M].

Common mistake: creating the creative first (the normal order for other ads) and then attaching it, which fails for this format [I].

Sources: F464, F465, F466, F467

### 2.166 Page likes, follows and Instagram profile visits (continued)
The profile visit ads guide says that when both destinations are chosen, Meta sends each person to the one they are most likely to engage with [M]. This means you do not control which destination an individual sees; you control only which options are allowed [I].

Sources: F468

### 2.170 Setting up through the API and the Ads CLI (continued)

#### How the API organises an ad
A campaign holds ad sets, and an ad set holds ads. Budget, billing and duration are set at the ad set level and apply to every ad in it [M]. All ads in one ad set should share the same targeting and optimization goal [M]. Create one ad set per target audience, because ads in a set share the same audience and bid [M]. Ad creatives hold only the visual elements and cannot be edited after creation [M]. The Ads CLI lets you change a creative's status to ACTIVE or PAUSED with update [M], so "cannot be edited" applies to the content, not the on/off state [I].

Sources: F496, F497, F498, F499, F402

#### Ads CLI: basics
The **Ads CLI** is a command-line tool for running Meta ads commands from a terminal. Commands follow the pattern meta ads, then resource, then action, then options [M]. The access token is saved by setting ACCESS_TOKEN in a .env file or as an environment variable [M]. `meta auth status` shows whether authentication works and displays a masked copy of the stored token [M]. The ad account ID can be set with --ad-account-id or the AD_ACCOUNT_ID environment variable, with or without the act_ prefix [M]. Output is a table by default; json and plain are also allowed [M].

List commands return a limited number of rows unless you ask for more:

| Command | Default rows returned |
|---|---|
| adaccount list | 25 ad accounts |
| page list | 25 Business Pages |
| campaign list | 10 campaigns |
| adset list | 10 ad sets |
| dataset list | 25 datasets |
| catalog list | 25 catalogs |
| study list | 25 studies (returns id, name, type, start_time and end_time by default) |

[M] Common mistake: assuming a list shows everything, then concluding a campaign "is missing" when it is the 11th [I].

Sources: F363, F364, F365, F366, F367, F368, F369, F370, F383, F404, F409, F422, F423

#### Ads CLI: campaigns
| Rule | Detail |
|---|---|
| New campaigns start paused | Created PAUSED unless --status ACTIVE is passed [M] |
| Budget units | Daily and lifetime budgets are entered in cents, so 5000 means $50.00 [M] |
| One budget level | A campaign daily or lifetime budget cannot be combined with each other or with any ad set budget [M] |
| Spend cap | A lifetime limit for the whole campaign, in cents [M] |
| Bid strategy default | LOWEST_COST_WITHOUT_CAP for CBO or flex campaigns; plain ABO sets it on the ad set [M] |
| Buying type | Defaults to AUCTION; RESERVED buying cannot use ad set budget sharing [M] |
| Pacing | Campaign-level pacing needs a campaign budget, and no_pacing needs the LOWEST_COST_WITH_BID_CAP bid strategy [M] |
| Updating | campaign update needs at least one option, and only the flags given change [M] |
| Status values | ACTIVE, PAUSED or ARCHIVED through update [M] |
| Deleting | Deleting a campaign also deletes all of its ad sets and ads [M] |

**Campaign budget optimization (CBO)** means the budget is set on the campaign and the system divides it between ad sets. **Ad set budget optimization (ABO)** means each ad set has its own budget [I]. **Flex** budget sharing needs a campaign with no campaign budget and ad sets that use daily budgets [M]. Pacing is how the system spreads spend over time [I].

Worked example [I]: to give a campaign a $50.00 daily budget, enter 5000. Entering 50 would set $0.50. A spend cap of 200000 is $2,000.00 lifetime for the whole campaign.

Mistakes to avoid: entering dollars where cents are expected; setting both a campaign budget and an ad set budget; deleting a campaign when pausing or archiving would keep its history [I].

Sources: F371, F372, F373, F374, F375, F376, F377, F379, F380, F381, F382

#### Ads CLI: ad sets
| Rule | Detail |
|---|---|
| Daily budget | In cents; set for ABO or flex campaigns, left out for CBO [M] |
| Lifetime budget | Allowed only for ABO ad sets and needs an end time [M] |
| End time | Required for lifetime budgets, including on every ad set under a campaign with a lifetime budget [M] |
| Bid amount | In cents; required for COST_CAP and bid-cap strategies [M] |
| Target countries | Comma-separated country codes [M] |
| Attribution window | Set as raw JSON; cannot be combined with incremental attribution [M] |
| Ad-level schedule | An ad-level schedule start time limits when that ad runs, separate from the ad set schedule [M] |

Worked example [I]: a lifetime budget of 70000 cents is $700.00. With an end time 14 days away it averages $50.00 per day, although the system may spend unevenly across days. A COST_CAP bid amount of 800 means an $8.00 cap.

Sources: F384, F385, F386, F387, F388, F389, F393

#### Ads CLI: creatives and ads
An ad needs an existing ad creative, so the creative must be created first [M]. A standard creative takes an image or a video, not both, and existing media can be reused by hash or ID [M]. A creative used by an active ad cannot be deleted [M]. Some options:

| Option | Rule |
|---|---|
| Dynamic creative (DCO) | **Dynamic creative optimization** tests combinations of your assets. It needs Dynamic Creative turned on in its ad set [M], a link URL and at least one image or video [M], and accepts up to 10 images, 5 headline variations and 5 primary text variations [M] |
| Contextual multi-ads | Can be opted in or out; unset uses the account default [M] |
| App link fallback | deeplink_with_appstore_fallback, deeplink_with_web_fallback or web_only [M] |
| Conversion domain | Required for OUTCOME_SALES and OFFSITE_CONVERSIONS ads [M]; the page does not name traffic ads [I] |

Sources: F391, F394, F403, F390, F398, F399, F400, F401, F397, F396, F392

#### Special ad categories and political ads
Special ad category values in the Ads CLI are HOUSING, EMPLOYMENT, CREDIT, FINANCIAL_PRODUCTS_SERVICES, ISSUES_ELECTIONS_POLITICS and ONLINE_GAMBLING_AND_GAMING [M]. The Marketing API lists the same values except ONLINE_GAMBLING_AND_GAMING and adds NONE [M]. Since 14 January 2025, US financial products and services campaigns use FINANCIAL_PRODUCTS_SERVICES [M]. Ads about social issues, elections or politics declare POLITICAL or POLITICAL_WITH_DIGITALLY_CREATED_MEDIA as their category [M].

Sources: F378, F395

#### Instagram placements and settings in the Marketing API
| Goal | Setting |
|---|---|
| Deliver ads to Instagram | The ad set must include instagram in publisher_platforms [M] |
| All Instagram placements | Leave instagram_positions out [M] |
| Explore tab | Placements must include both stream and explore [M] |
| Stories only | Use story alone in instagram_positions and instagram as the only publisher_platforms value [M] |
| Reach and Frequency ad set | The prediction's destination_ids must include the Instagram account ID [M] |
| App installs or conversions | An ad set with APP_INSTALLS or CONVERSIONS needs a promoted_object [M] |

Instagram ads are currently checked by human review, which filters out a small percentage of ads and gives improvement suggestions (as of December 2026) [M].

Sources: F491, F493, F492, F494, F490, F489, F495

#### Webhook subscriptions for ad changes
A **webhook** is a message the platform sends to a web address you run when something changes, so you do not have to keep checking. Setup order:
1. Create the app subscription. It is mandatory and must exist before any ad account subscription [M]. Meta sends a verification request to your callback URL, and it must return the challenge value first [M].
2. Create ad account subscriptions. The filters parameter is required, holds up to 20 conditions, and each condition is a field, a value and an operator [M]. Use the entity_type filter to scope to CAMPAIGN, ADSET or AD objects [M]. The status parameter is optional, defaults to ENABLED and can be DISABLED [M].

| Field | Applies to | Operators |
|---|---|---|
| name | ad, ad set, campaign | EQUAL, CONTAIN, NOT_CONTAIN [M] |
| optimization_goal | ad sets | IN, NOT_IN [M] |
| daily_budget | ad sets | GREATER_THAN, LESS_THAN, IN_RANGE, NOT_IN_RANGE [M] |
| spend_cap | campaigns | GREATER_THAN, LESS_THAN, IN_RANGE, NOT_IN_RANGE [M] |
| adlabel_ids | ads, ad sets, campaigns | ANY, ALL, NONE [M] |
| stop_time | ad sets, campaigns | GREATER_THAN, LESS_THAN only [M] |
| any insights metric | n/a | GREATER_THAN, LESS_THAN, IN_RANGE, NOT_IN_RANGE [M] |

Budget, spend cap and bid values use the account currency's minor unit, such as cents [M]. Time fields (start_time, stop_time, created_time, updated_time) are epoch seconds [M]. A milestone subscription fires at each multiple of its value, and value must be at least the listed minimum for that field [M]. Notifications go to the app's configured callback URL [M] and say only which object changed, so your app must read the object or its insights for details [M]. A successful delete returns success true [M].

Worked example: a daily_budget subscription with GREATER_THAN and value 1000 notifies when an ad set's daily budget goes above $10.00 [M]. For a milestone with value 500 on a count field, notifications would come at 500, 1,000, 1,500 and so on, provided 500 meets the field's minimum [I].

Common mistake: expecting the notification to contain the new budget or metric; it does not [M].

Sources: F469, F470, F471, F472, F473, F474, F475, F476, F477, F478, F479, F483, F480, F481, F482, F484, F485, F486, F487

### 2.181 Teen advertising rules affecting engagement and traffic ads (continued: terms update)
Meta expects to engage further with publishers, stakeholders and regulators in early 2027, before the updated commercial terms roll out [M].

Sources: F362

### 2.192 Meta recommendations and practitioner playbooks (continued: Meta's own guidance)
What the platform's help pages say, kept apart from practitioner advice:

| Topic | Meta's guidance |
|---|---|
| Auction goal | The auction aims to get the most results possible for your budget [M] |
| Make a purchase goal | Best for driving customers to buy directly from the ad; also available if a Meta pixel is enabled on Ads Manager [M] |
| Budget and duration | A low budget or short duration may stop Instagram from reaching the right audience [M] |
| Checking results | Check analytics regularly but avoid over-optimising [M] |
| Making changes | Wait for the algorithm to learn from the week's results before changing targeting, creative or budget [M] |
| New setup | For some options you may see a campaign score of 100 and Advantage+ switched on; manual options remain available [M] |
| Restrictions | Special ad category and pharmaceutical campaigns may not have access to all Advantage+ features [M] |
| Recommendations | Eligible advertisers can get experimentally proven recommendations in opportunity score [M] |

For sales campaigns, the help pages compare Advantage+ and manual. They say nothing about app campaigns.

Sources: F500, F503, F504, F505, F506, F507, F508, F509, F510, F514, F563

### 2.203 Troubleshooting low delivery, charges and click mismatches (continued)

#### An ad that has not started
A new ad goes through review before it delivers. Through the API it shows PENDING_REVIEW until Meta approves it, then becomes ACTIVE automatically [M]. Instagram ads currently get human review, which filters out a small percentage and gives suggestions [M]. If you see no delivery, check the ad status before the budget [I].

Sources: F463, F495

#### Budget too small, changes too early
A low budget or short duration may stop Instagram from reaching the right audience [M]. Changes to targeting, creative or budget should wait until the algorithm has learned from the week's results [M]. Over-optimising is a named risk [M].

Sources: F505, F506, F507

#### Charges and reporting delay
Whether an ad is charged depends on its goal and how it performs [M]. For many optimisation goals, the advertiser pays per impression [M]. Results can take up to 48 hours to be processed, so spend may be an estimate [M]. Practical consequence: a click total or spend figure checked soon after delivery can still change, so a small gap between two reports taken at different times is not by itself an error [I].

Sources: F521, F522, F529

#### What you see may differ by device
The detailed format compatibility information applies to Ads Manager on desktop; mobile format options may differ [M].

Sources: F527

## 3. Practitioner evidence

#### ODAX rollout and objective choice (2.1)
Practitioner articles from the ODAX launch period record how the change rolled out and offer opinions on which objective to pick. They are dated and reflect the early rollout.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Social Media Examiner (trade press), February 2022 | Meta announced ODAX in December 2021 after teasing it in the second half of 2021. In February 2022 the rollout was gradual, with completion expected in June 2022. [P] | Facebook Ads Manager; a timing expectation, not a guaranteed date | Platform pages say Meta is "gradually introducing" six objectives, consistent with a staged rollout [M]. |
| Social Media Examiner, February 2022 | Store traffic was not an option in ODAX; Meta said it intended to add it. [P] | Status as of February 2022 | Instagram placement guides still list STORE_TRAFFIC for some placements; no platform page found says how Store traffic is set up in the six-objective structure. |
| Social Media Examiner, February 2022 | Switching an account to ODAX does not change existing campaigns, which keep delivering normally. [P] | Opinion | A platform page says original-objective campaigns can be edited or duplicated to move to a simplified objective. |
| Social Media Examiner, February 2022 | When the goal is a completed conversion, use Leads, App promotion or Sales instead of Engagement. [P] | Opinion | Consistent with the help page that maps lead and purchase goals to Leads and Sales. |
| Vizup (practitioner blog), May 2026 | Meta now groups campaigns under six umbrella objectives with no standalone Video Views objective. [P] | Practitioner report | Matches the platform: video views is not a standalone objective and is chosen through Awareness or Engagement. |

Sources: F3, F48, F55, F56, F57, F58, F60, F64, F151

#### Video views versus clicks: one split test (2.3, 2.4)
GrowthMentor published a test of a video ad campaign optimised for views against one optimised for clicks. Both arms had the same budget. The results show the two goals produce very different outputs from the same money.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| GrowthMentor blog, December 2025 | Views arm: 3.1 million video views at about $0.005 per view, and 11,000 clicks. [P] | Own test; $15,500 spend per arm; B2B CPaaS (a communications-platform service); US, UAE and Singapore; period not stated | The platform says Traffic does not optimise for video views and video goals optimise for plays [M]; consistent. |
| Same | Clicks arm: 1.6 million video views and 660,000 clicks; nearly 30 times more landing-page users and sessions than the views arm. [P] | Same test | No platform page states the expected ratio. |
| Same | In the clicks arm, viewers dropped off quickly after the first quarter of the video; in the views arm up to 71% watched at least 25% of the video. [P] | Same test | Platform pages do not report retention norms. |
| Same | Cost per click, by arithmetic: views arm $15,500 / 11,000 = $1.41; clicks arm $15,500 / 660,000 = $0.023. Clicks ratio is 660,000 / 11,000 = 60, while landing-page users ratio is about 30. [I] | The "clicks" metric is not defined in the write-up | The 60-to-30 gap suggests many counted clicks did not become landing-page users, consistent with the click versus landing page view gap in 2.3. [I] |
| Same author's advice | Make the value proposition clear within the first 5 to 10 seconds of click-focused video; test a 15-second cut against full length; clicks optimisation is often more practical for growth marketers with limited budgets. [P] | Opinion from one B2B test | No platform page found says this. |

Sources: F128, F129, F130, F164, F165, F166, F167, F168, F169

#### Video views setup and practice (2.4)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vizup, May 2026 | For ThruPlay, set Engagement, conversion location On your ad, engagement type Video views, then Maximize ThruPlay views. For 2-second continuous views, pick the goal under Awareness. [P] | Author notes options vary by account, placement and buying type | Matches the platform: video views via Awareness or Engagement, location On your ad [M]. |
| Vizup, May 2026 | A 2-second continuous view needs two consecutive seconds with at least 50% of the video's pixels on screen. [P] | Author paraphrase of Meta's definition | A Meta page states that a 2-second continuous video play is a play of 2 continuous seconds or more, and that most such plays have at least 50% of the video pixels in view [M] ([source](https://en-gb.facebook.com/business/help/1792720544284355)); the page does not say 50% is required for every play. |
| Vizup, May 2026 | Run a low-cost video views campaign, then build a custom audience of people who watched 50% or more, and use it later for conversions. [P] | Opinion, no test data | No platform page found says this. |
| Vizup, May 2026 | Test 3 to 4 creative variations before committing serious budget; give more spend to the best retention and lowest cost per ThruPlay. [P] | Opinion, no sample | No platform page found says this. |
| Vizup, May 2026 | Start video views campaigns with Advantage+ Placements and narrow later once there is data. [P] | Opinion, no account data | No platform page found says this. |

Sources: F170, F171, F172, F173, F174, F361

#### Delivery and review (2.13)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Superads blog (vendor), April 2025 | Ad reviews usually take under 24 hours, with delays in high-traffic periods such as Black Friday and holidays; if an ad is stuck over 48 hours, contact Meta support to escalate. [P] | Opinion; no sample | No platform page found gives review times. |
| Superads blog (vendor), April 2025 | If ads do not reach 50 optimisation events per week, switch to a higher-funnel event such as add to cart or view content. [P] | Opinion; no test given | No platform page found gives the 50-event figure. |

Sources: F63, F248, F321

#### Video views versus clicks (supports 2.4)
One practitioner split test and one design recommendation. The test shows that optimizing for views and for clicks sends different visitor quality to the same site, in one business context.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Growth practitioner blog, December 2025 [P] | Put $31,000 into two identical campaigns, $15,500 each. Views-optimized visitors had a 65% bounce rate and sessions just over one minute. Clicks-optimized visitors had a 44% bounce rate and sessions averaging 92 seconds [P]. The bounce gap is 21 percentage points [I]. | Own test, one B2B communications-platform company, US, UAE and Singapore, only the optimization goal differed, period not stated | No platform page in this material tests it; consistent with the idea that a goal chooses who sees the ad, but one test cannot prove it [I] |
| Practitioner blog, May 2026 [P] | Recommends building video creative in 9:16 vertical format for mobile-first placements | Opinion, no sample or account data shown | No official fact in this material gives a ratio rule |

Sources: F559, F560, F561, F571

#### Playbooks and incrementality (supports 2.12)
The vendor (Haus, which sells an incrementality-testing platform) published figures from lift experiments (tests that compare people shown ads with a held-out group) on its own platform. All figures are the vendor's, for mostly sales-focused brands, period not stated.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor (Haus), August 2025 [P] | 640 incrementality tests analysed; Meta campaigns averaged a 19% lift to primary KPIs; 77 of Haus's 100 most successful lift experiments involved Meta [P] | Vendor test set, all industries | No official equivalent |
| Vendor (Haus), August 2025 [P] | About 32% of attributed impact for omnichannel brands happened outside direct-to-consumer sales; one brand saw a 23% lift in Amazon sales and a 21% lift in DTC sales [P] | Omnichannel brands; single-brand 2-cell lift test, vendor-published | No official equivalent |
| Vendor (Haus), August 2025 [P] | 93% of brands used Advantage+ campaigns, about 39% of Meta spend. At the experiment midpoint Advantage+ beat manual by about 9%; by the end, with lagged effects, it averaged 12% lower incremental return on ad spend (iROAS); post-campaign lift was 32% for manual versus 17% for Advantage+. A 50/50 split between manual and Advantage+ typically saw 18% lower incremental efficiency [P] | Vendor experiments, midpoint versus end and post-treatment window | Meta describes Advantage+ benefits for sales campaigns [M]; this is contrary on lagged effects |
| Vendor (Haus), August 2025 [P] | Mid-funnel campaigns (optimizing for adds-to-cart or product views) averaged 14% lower DTC iROAS at 85% lower daily spend than lower-funnel, offset by 9% higher post-treatment lift and larger retail halo effects; they worked particularly well for brands under 5,000 purchase events per week. The article suggests purchase-focused optimization often works for brands above about 5,000 weekly [P] | Vendor test set; threshold approximate | No official equivalent |
| Vendor (Haus), August 2025 [P] | Upper-funnel campaigns (traffic, reach, awareness) reached 81% new customers versus 67% for lower-funnel, with a 138% halo effect on non-DTC sales, and account for only 6% of budgets. For some upper-funnel tactics, $100 of in-platform reported revenue correlated with $600 of incremental business, especially brand awareness. One brand case (Mejuri): upper-funnel alone drove 11% of new revenue [P] | Vendor test set; single-brand case; test period not stated | No official equivalent |
| Vendor (Haus), August 2025 [P] | Meta's Incremental Attribution settings produced better outcomes than standard attribution in 43% of head-to-head tests; under 7-day click attribution, Meta under-reported incrementality by 15% on average for click-only performance [P] | Vendor tests; click-only advertisers | Meta is overhauling its attribution settings, including a new Incremental Attribution option (as of May 2026, summary from a vendor article listing) [P] |
| Vendor (Haus), August 2025 [P] | States that top-of-funnel creative sometimes drives 10x or more the incremental impact of lower-funnel assets, without showing the test [P] | Opinion, unsourced figure | No official equivalent |

Sources: F537, F538, F539, F540, F541, F542, F543, F544, F545, F546, F547, F548, F549, F550, F551, F552, F553, F554, F555, F556, F557, F558

A 2022 practitioner (Social Media Examiner) reported that for awareness campaigns, if no optional bid control is set at ad set level, Facebook uses the lowest-cost bid strategy [P]; the CLI help pages give the same default (LOWEST_COST_WITHOUT_CAP) for campaigns [M]. The same author said automated app campaigns suit higher reach and maximum install volume, while manual campaigns offer more creative options [P]; the platform's Advantage+ comparison covers sales campaigns only, so the two statements apply to different campaign types [M].

Sources: F562, F563, F374

#### Delivery troubleshooting (supports 2.13)
A practitioner blog that promotes its own tool, April 2025. All are opinion, no sample or test given.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Practitioner blog (vendor of an ad tool), April 2025 [P] | Submit ads at least 48 hours before the start date; any edit during review resets review and moves the ad to the back of the queue [P] | Opinion | Official pages say ads go through review [M], not the queue rule |
| Same blog [P] | A $5 daily budget is too small for an audience of 500,000; suggests $20–$50 per day [P]. Optimization needs at least 50 conversion events per week per ad set [P] | Illustrative example; restates a platform threshold without source | Official pages say a low budget may stop delivery [M]; the figures are not official |
| Same blog [P] | Meta may not send immediate alerts when an account-wide spending limit is reached if none was set before; campaigns can show Active while a spending limit blocks delivery until raised or removed [P] | Observed behaviour, no sample | No official fact in this material |
| Same blog [P] | Changing an ad account's time zone deactivates the existing account and creates a new one [P] | Unverified against platform documentation | No official fact in this material |

Sources: F564, F565, F566, F567, F568, F569, F570, F505, F495

## 4. Field hypotheses (untested)

#### Link clicks, landing page views and Audience Network [S]
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video "Link Clicks vs Landing Page Views (Meta Ads)" | A link click is counted at the tap even if the person exits before the page loads. [S] | Compare link clicks with landing page views in a campaign with a slow page. | Consistent with the platform's definitions in 2.3. |
| Same | A landing page view counts only when the page finishes loading 100%; the pixel must be on all pages of the target site. [S] | Check which pages carry the pixel and compare counts. | Platform pages say the page must load and a pixel is needed; "100%" and "all pages" are not stated. |
| Same | An active campaign's goal cannot be changed from link clicks to landing page views without pausing and duplicating. [S] | Try changing the performance goal in an active ad set. | No platform page found says this. |
| Same | Maximise link clicks when sending people to Messenger, WhatsApp, Instagram profiles or phone calls. [S] | Run link-click and conversation goals in a split test. | Platform pages map messages and calls to their own goals (Conversations, Calls), not Link clicks. |
| Creator video "NEW Meta Ads Tutorial 2026: Drive Maximum Website Traffic" | Landing page view goals direct delivery to actual website visitors; broad targeting with no demographic restrictions is recommended; Learn More gives higher engagement for website traffic. [S] | Split-test broad versus narrow targeting and CTAs, same budget. | Platform pages say landing page view optimisation favours people likely to load the site; the targeting and CTA claims are not on a page found. |
| Creator video "Should Meta Advertisers Ever Use the Audience Network Placement?" | Optimising for link clicks or landing page views causes most budget to go to Audience Network, with low-quality and accidental clicks. [S] | Break down results by placement; compare with Audience Network excluded. | The platform says Audience Network in-stream is unavailable for Traffic and is unavailable for teens; budget share is not stated. |
| Creator video on Audience Network and Andromeda (Spanish-language) | Mobile-game placements show inflated click-through rates up to 13.12% from forced reward clicks. Optimising for landing page views on Audience Network gave 3,570 visits but 95 WhatsApp group joins; excluding it cut landing page views to 686 and qualified leads rose to 142. [S] | Repeat with and without Audience Network and compare cost per qualified lead. | Not stated on any platform page found. By arithmetic, the landing page view drop is (3,570 - 686) / 3,570 = 81% [I]. |

Sources: F65, F132, F133, F134, F135, F136, F137, F138, F139, F140, F141, F268, F294

#### Follows and followers [S]
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video on a Kickstarter pre-launch campaign (2026) | At about $1.00 cost per link click, a 25% lead-to-follower conversion rate was achieved. [S] | Track clicks and follower gains for a fixed spend. | Platform says Visit your profile suits follower growth; no cost benchmarks. By arithmetic, $1.00 / 0.25 = $4.00 per follower [I]. |
| Same | Retargeting 3-second video viewers creates a real-time lookalike that can halve follower acquisition cost. [S] | A/B a cold audience against 3-second viewers. | Teens cannot use lookalike or some engagement audiences (2.11). Not on a platform page found. |
| Same | Under $1.20 per link click, a 20% to 30% landing page conversion into followers can stay profitable. [S] | Compute your cost per follower against value. | By arithmetic, $1.20 / 0.20 = $6.00 and $1.20 / 0.30 = $4.00 per follower [I]. |

Sources: F131, F175, F221

#### Meta AI assistant answers [A]
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Meta AI assistant, 2026 | ThruPlay counts at 15 seconds or the video's end if shorter. 2-second continuous view: 2 continuous seconds measured in real time, most with at least 50% of pixels in view, MRC-accredited; billing per qualifying play when it is the billing option; needs a video at least 2 seconds long; works for Awareness or Engagement. [A] | Check the Ads Manager metric definitions tooltip. | Platform pages name the goals but give no definitions in pages found. |
| Meta AI assistant, 2026 | Use ThruPlay when the message needs time, best for videos of 15 seconds or more. [A] | Compare cost per ThruPlay for 10-second and 20-second cuts. | No platform page found. |
| Meta AI assistant, 2026 | Engagement with Video views location offers Maximise ThruPlay views and Maximise 2-second continuous video views. [A] | Open the ad set and read the goal list. | Consistent with platform pages. |
| Meta AI assistant, 2026 | If the main goal is purchases, Sales with Maximise number of conversions is usually better. [A] | Compare on cost per purchase. | Consistent with the goal-mapping tables. |
| Meta AI assistant, 2026 | Landing page views count clicks after which the website, app or Shop loaded; need a working page or Shop; best tracked with the Pixel or the in-app browser; may use modelling. [A] | Check pixel health in Events Manager. | The platform says the same except the in-app browser option, which is not stated. |
| Meta AI assistant, 2026 | If link clicks are stable while landing page views and conversions drop sharply, suspect tracking loss, not a real decline. [A] | Test the pixel and server events before changing the ad. | Meta AI's own heuristic; no help page. |
| Meta AI assistant, 2026 | Engagement with Website location offers Maximise conversions, landing page views, link clicks, Reach and impressions; with messaging apps, Maximise conversations, leads through messaging, link clicks and impressions. [A] | Open the ad set and read the goal list. | Not on a platform page found. |
| Meta AI assistant, 2026 | Engagement locations: on your ad, messaging apps, website, app, Facebook Page, calls, group joins or reminders. [A] | Open the conversion location menu. | Partly consistent with platform pages (group joins and reminders not in pages found). |
| Meta AI assistant, October 2026 | Video engagement custom audiences were simplified from 7 options to 3 viewer options; only one can be chosen; "Engaged video viewers" includes people who watched 10+ seconds. All video viewers (3s) with a 180–365 day window can help a small audience reach minimum size. Video views on Audience Network may not count toward audience size. Awareness-built audiences can retarget in Sales. [A] | Create a video engagement audience and read the options. | Not verified against a help page. |
| Meta AI assistant, 2026 | An audience must reach about 1,000 Meta accounts before it can be used for delivery. [A] | Check the audience size indicator. | Not verified. |

Sources: F49, F50, F51, F52, F53, F54, F122, F123, F124, F125, F126, F127, F152, F153, F154, F155, F156, F157, F158, F159, F160, F161, F162, F163, F196, F246, F360

#### Retargeting video viewers (supports 2.4); AI-assistant answers [A]
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Meta AI advisor, custom audiences [A] | "All video viewers" includes people who watched at least 3 seconds and reaches the most people | In Ads Manager, build the audience and compare the estimated size to the "50%" option | Not checked against a help page here |
| Meta AI advisor [A] | "Highly engaged video viewers" includes people who viewed at least 50% of the video, including 75% or 95% viewers | Create it and compare the audience size to the 3-second option | Not checked here |
| Meta AI advisor [A] | Only one viewer option can be chosen per audience; broader options include the more engaged viewers, so separate audiences are needed for different levels | Try selecting two options in one audience | Not checked here |
| Meta AI advisor [A] | Retention window is 1 to 365 days after people watched or engaged; with many views, use 50% with a 7–30 day window for higher intent | Run two ad sets with 7-day and 30-day windows and compare cost per result | Not checked here |
| Meta AI advisor [A] | An audience can be created with as few as 100 accounts but will not deliver until it grows | Create a small audience and watch delivery status | Not checked here |
| Meta AI advisor [A] | To use the audience in a Sales boost, select the custom audience as the boost's audience | Follow in the boost flow | Not checked here |

Sources: F530, F531, F532, F533, F534, F535, F536

## 5. What is not known

- No platform page found defines ThruPlay, 2-second continuous video view, post engagement or follow in its own words; the definitions in 2.4 to 2.6 rest on Meta AI answers, practitioner paraphrase or plain explanation.
- A Meta page states that a landing page view is counted when a web page loads, or a mobile app opens, after an ad was clicked [M] ([source](https://www.facebook.com/business/help/646884317670110)); no platform page found says how landing page view optimisation is billed, or how views are counted for deep-link destinations.
- The five Instagram app goals: only four have descriptions in the pages read; the fifth is not named.
- Which interactions count as post engagement is not listed.
- Which engagement custom-audience sources are blocked for teens is not listed in the pages read.
- The five ad formats on the format-support page are not individually named in the pages read.
- Minimum spend figures for Instagram ads are not given (they vary by currency and bid_amount).
- Which creative fields cannot be changed after creation is not listed; the cause of error 1815159 beyond a format mismatch is not given.
- How Store traffic maps into the six-objective structure is not stated.
- What the revised commercial terms say is not published; the platform says it will notify account holders before they take effect.
- Practitioner and creator claims on Audience Network budget share, review times and the 50-events-per-week rule are untested against platform pages.
- The profile visit ads guide states that choosing both destinations means an Instagram profile and a Facebook Page, and that Meta then sends each person to the one they are most likely to engage with [M] ([source](https://developers.facebook.com/documentation/ads-commerce/marketing-api/ad-creative/profile-visit-ads.md)) (F468).
- No platform page found states how long review takes; the 48-hour advice and the review-queue claim come only from a practitioner blog.
- A Meta page states that choosing a new currency and time zone creates a new ad account [M] ([source](https://www.facebook.com/business/help/291404291014138)); whether changing only the time zone does so, and whether spending-limit alerts are skipped, is unverified against platform pages.
- The growth practitioner's views-versus-clicks test gives no test period and no result counts beyond budget and bounce figures, so it cannot be generalised.
- The vendor's incrementality figures state no period, and the Incremental Attribution overhaul is described only through a summary; its rules and dates are not in the material.
- The video viewer audience facts come only from AI assistant answers; no help page in the material confirms the 100-account minimum or the retention range.
- Commercial terms: Meta says engagement will continue in early 2027 before rollout, but no rollout date or final wording is given.
- Which Ads CLI options apply specifically to traffic or engagement ads (versus sales) is not stated beyond the conversion domain rule.

## 6. Check yourself

1. Ads Manager asks for three settings rather than one goal. Name them and say why a single performance goal can appear under more than one objective.
   **Answer:** The three settings are campaign objective, conversion location and performance goal. One performance goal can appear under several objectives, and Meta's advice is to pick the objective closest to your main marketing goal.
2. Two campaigns spend the same amount but show very different "Results". Give a reason from the platform's own rules.
   **Answer:** The Results column counts only the actions that relate to each campaign's objective. Actions shown in other columns, such as Page Likes in a campaign not set for Page likes, are not counted in Results. The attribution setting also affects the count.
3. A website ad set shows 500 link clicks and 410 landing page views. What explains the gap, and what should you check before changing the ad?
   **Answer:** A link click is counted at the tap, while a landing page view is counted only when the page loads and the pixel fires. People can tap and leave, the page can be slow or fail, or the tracking can be missing. Check the page speed and the pixel first.
4. Why can outbound clicks be lower than link clicks, and which count is the fairer comparison for full-screen formats?
   **Answer:** Some clicks keep people inside Meta, for example opening an Instant Experience. Links inside an Instant Experience that go to a website are reported only as outbound clicks, so outbound clicks are the like-for-like measure for those formats.
5. Your aim is for people to watch a video. Why is Traffic the wrong objective, and where do you set it up instead?
   **Answer:** Traffic does not optimise for video views, though it can run video-format ads. Use Engagement with the conversion location "On your ad" and the engagement type Video views (or the Awareness objective). This supports only the video format.
6. How do you set up Page likes and Instagram profile visits, and why do they sit under different objectives?
   **Answer:** Page likes use Engagement with the Facebook Page location and the Page likes goal. Profile visits use Traffic with the Instagram profile location and the Profile visits goal. Page likes happen on the Page as an on-Meta action, while a profile visit is a destination visit, which is Traffic's structure.
7. Which objectives can promote an event, and what limit applies to Traffic and Sales?
   **Answer:** Engagement, Traffic or Sales. Traffic and Sales fit in-person events with tickets only, and they require the single image or video format. Engagement works with or without tickets and, with Event responses, supports image and video only.
8. Why does the number of people marked Going or Interested on the event page usually exceed the ad's event responses?
   **Answer:** People also respond through the event page, through shares and organically, not only through the ad, so the two counts measure different things.
9. What happens to an Engagement ad that optimises for Post engagement or Video views when the audience includes teens?
   **Answer:** Those goals are unavailable for teen audiences, so the ad cannot reach them. Link clicks remain available, so a Traffic ad with Link clicks can reach teens.
10. A website ad is meant to click through to a message chat. Which call to action should it use?
    **Answer:** A non-messaging call to action such as LEARN_MORE. WHATSAPP_MESSAGE, INSTAGRAM_MESSAGE and MESSAGE_PAGE are not compatible with that setup.

## 7. Connects to

- [00 — Foundations](00-foundations.md): how an account is organised and how to read the numbers, including why Results and attribution settings change what a count means.
- [02 — Signals](02-signals.md): the Meta pixel and server events that make landing page views and event tracking work.
- [03 — Campaign structure](03-campaign-structure.md): the full objective, location and goal structure that this module applies to traffic and engagement.
- [04 — Bidding and budget](04-bidding-budget.md): how charges, billing events and budgets follow from the goal you choose.
- [06 — Creative](06-creative.md): formats, cards, calls to action and video creative that the goals here depend on.
- [08 — Leads and messaging](08-leads-messaging.md): click to message campaigns in full, picking up where Traffic and Engagement hand over to chats.
- [11 — Diagnostics](11-diagnostics.md): delivery, review and click mismatches, which build on the troubleshooting table here.
- [13 — Policy, privacy and account health](13-policy-privacy.md): the full policy picture behind the teen audience limits.
- [20 — Awareness and reach](20-awareness-reach.md): ThruPlay and 2-second video views under Awareness, the neighbouring goal set.
- [26 — AI tools and automation](26-ai-tools-automation.md): the Ads CLI and API tooling behind the setup rules listed here.
