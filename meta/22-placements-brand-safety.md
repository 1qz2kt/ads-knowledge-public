# 22 — Placements and brand safety

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (1 statement that said something was not known corrected from platform pages)

**Where this sits:** Module 03 explained how a campaign is built; this module zooms into one setting of the ad set, where the ad is allowed to run, and into the controls that keep ads away from places a brand does not want. It sits beside the creative and policy modules and feeds the reporting and diagnostics work.
**Read first:** [00 — Foundations](00-foundations.md), [01 — The system model](01-system-model.md), [03 — Campaign structure](03-campaign-structure.md)
**After this you can:**
- Choose between Advantage+ placements and manual placements, and say what each choice changes.
- Check which placements and formats an objective allows, and fix a placement that is missing or greyed out.
- Set an inventory filter, a block list or a topic exclusion at the right level.
- Read a delivery report and turn what it shows into a block list.
- Explain why a filter is never a guarantee, and what it costs in reach.

## 1. The idea in plain words

Imagine you hire someone to hand out flyers for your shop. You could say "go wherever you think people will read them", or you could say "only stand outside these three doors". The first gives the helper the most chances to find a good spot at a low price. The second gives you control, but fewer chances, so the same money may buy less.

Meta ads work the same way. Every time an ad has a chance to be shown, the delivery system looks at the places it is allowed to use: Facebook, Instagram, Messenger, Threads and partner apps. Those places are called placements. You choose them once for each group of ads, and either you let Meta pick among them or you pick them yourself.

Now suppose a few of those places worry you. Maybe your ad would sit beside a heated debate, a live video you cannot check, or a small game app you have never heard of. Meta gives you several dials. One sets how sensitive the surrounding content may be. Another is a list of publishers, which are the owners of those places, where your ads must never appear. Another keeps your ads away from whole subjects. Meta also gives you a report that shows where your ads actually went, so you can check what happened rather than guess.

Every dial has the same trade. Each place you remove is a place the system can no longer use. So stricter settings can shrink reach and raise costs, and none of them is a promise. Learning this module means learning when the trade is worth making, where each dial lives, and how to look at the evidence afterwards.

For a beginner this matters for two reasons. First, one wrong tick in the placement area can quietly move money to places you did not intend, or stop spending altogether. Second, brand safety is a place where people expect certainty, and the honest answer is that these tools reduce risk and show you results, and no more.

### Key terms used in this module

- [**advertising levels**](14-glossary.md#advertising-levels): the three layers of an ad account: the campaign (the objective), the ad set (audience, placements, budget, schedule) and the ad (the creative people see). Placements are set at the ad set, so every ad in it shares them. [M]
- [**objective**](14-glossary.md#objective): the overall goal of a campaign, set at campaign level. It decides which placements and formats are on offer. [M]
- [**placement**](14-glossary.md#placement): a specific place inside a Meta app or a partner app where an ad can appear, for example Facebook Feed or Instagram Stories. [M]
- [**Advantage+ placements**](14-glossary.md#advantage-placements): you let Meta's delivery system choose among all eligible placements. This is the name that replaced "automatic placements", and Meta recommends it. [M]
- [**manual placements**](14-glossary.md#manual-placements): you pick the placements yourself and everything else is off. [M]
- [**Audience Network**](14-glossary.md#audience-network): the set of partner apps outside Meta's own apps where Meta ads can also run. It cannot be used alone. [M]
- [**partner publisher**](14-glossary.md#partner-publisher): a publisher that signed up for monetisation and follows Meta's Partner Monetisation Policies. Ads can still appear next to non-partners in some cases. [M]
- [**publisher list**](14-glossary.md#publisher-list): the list of partner publishers that Meta shows in the Brand Safety and Suitability Centre, split by placement type. It holds only partners. [M]
- [**passback**](14-glossary.md#passback): the route by which an independent verification company sends its brand safety and suitability measurements back to Meta through an API, so they can be reported to the advertiser. [A]
- [**brand safety**](14-glossary.md#brand-safety): the baseline Meta applies to all ads. Community Standards and Monetisation Policies decide what content can carry ads at all. [M]
- [**brand suitability**](14-glossary.md#brand-suitability): the optional layer you adjust, covering content that is allowed to carry ads but may not fit your brand. [I]
- [**inventory filter**](14-glossary.md#inventory-filter): the control that sets how sensitive the surrounding content may be, at Expanded, Moderate or Limited. It does not block publishers. [M]
- [**block list**](14-glossary.md#block-list): a list of publishers or content where you do not want ads to appear. [I]
- [**publisher block list**](14-glossary.md#publisher-block-list): a block list of publisher URLs that you write as a .csv or .txt file or build from a delivery report. A separate content block list comes only through a Meta Business Partner. [M]
- [**delivery report**](14-glossary.md#delivery-report): a downloadable .csv file showing where ads appeared, with impressions per publisher. It lags by about 3 to 5 days. [M]
- [**topic exclusion**](14-glossary.md#topic-exclusion): a control that keeps ads away from content on chosen subjects. It covers four topics and applies only at ad account level. [M]
- [**in-stream**](14-glossary.md#in-stream): an ad that plays inside someone else's video, as opposed to sitting between posts. [M, I]

## 2. Mechanics

### 2.1 What a placement is and where ads can appear

#### Advertising levels: where placements are decided
Meta organises every ad account into three **[advertising levels](14-glossary.md#advertising-levels)**: the campaign, the ad set and the ad. The **campaign** holds the objective, the overall goal of the ads [M]. The **ad set** holds the audience, the placements, the budget and the schedule, and every ad inside one ad set shares those four settings [M]. The **ad** is the individual creative that people see [I]. The three-level structure exists so you can test audiences, budgets and creatives inside one objective [M].

The consequence for this module: placements are set once per ad set, not once per ad. If you want one video to run only in Instagram Reels and a different image to run only in Facebook Feed, they must sit in two different ad sets [I].

#### What a placement is
A **[placement](14-glossary.md#placement)** is a specific place, inside a Meta app or a partner app, where an ad can appear. Examples are Facebook Feed, Instagram Stories or a banner inside a third-party mobile game. When you create an ad you choose the placements on Meta platforms and on Audience Network, and you may opt out of specific placements if you do not want ads in those environments [M]. Ads made in Ads Manager (Meta's tool for creating and managing ads) can run on Facebook, Instagram, Messenger, WhatsApp and Meta Audience Network [M]; Threads is added as a further placement family (see 2.4).

Three things limit which placements you can actually pick:
- A placement is listed in Meta's documentation only if the API (the programming interface developers use to create ads automatically) supports it for all advertisers. Ads Manager and partner tools may not yet offer every API-supported placement [M].
- Some placements are still in development and are not available in some locations [M]. For example, a help page says Ads on Reels are not currently available in the UK [M].
- Some placements need an opt-in or a track record. Opening a placement for the first time may require opting in to it [M]. The Facebook profile feed placement becomes available only after you have consistently run ads that comply with advertising policies [M].

#### Table of placements
The table lists the position names used by the Marketing API (the programmatic interface) when Meta's documentation lists them, and what the help pages add. The position names are the values you would see in a campaign built by software; Ads Manager shows friendlier labels.

| App | Position values listed in the API documentation | What else the pages say |
|---|---|---|
| Facebook | feed, right_hand_column, marketplace, video_feeds, search, story, notification [M] | The video feeds placement was deprecated on 8 October 2025 (API v24.0): delivery stopped, spend moves to other placements automatically, and creating or updating a campaign with it returns an error; Facebook Reels is the recommended replacement [M]. Facebook Reels, in-stream reels and Facebook profile feed are named on help pages (see 2.7 and 2.8). Collection ads can use Facebook Feed, Marketplace, Stories and Reels [M]. |
| Instagram | stream, story, explore, explore_home, profile_feed, ig_search [M] | The Explore Feed placement is no longer available through the API as of API v26.0 (changelog dated 29 July 2026) [M]. The explore_home position works only with the single-image format [M]. Profile feed ads appear in public Instagram profiles of people aged 18 and up [M]. Search results can be chosen only at the ad set level [M]. From 6 October 2026, in a gradual rollout, eligible accounts can use single-video and carousel-video creatives in Instagram search results [M]. Collection ads can use Instagram Feed, Stories, Reels and Explore home [M]. |
| Messenger | sponsored_messages, story [M] | The Messenger Stories placement was removed in API v26.0 and campaigns using it have it removed automatically [M]. The Messenger Inbox placement (messenger_home) can no longer be targeted for ad creation; the change applies to all API versions from 11 November 2025 [M]. |
| WhatsApp | No position values appear in the pages found | Advantage+ placements can show ads and marketing messages on WhatsApp [M]. |
| Threads | threads_stream [M] | See 2.4. |
| Audience Network | classic, instream_video, rewarded_video [M] | Apps and sites outside Meta's own apps; see 2.5. |

Sources: F13–F19, F21–F24, F27, F55, F56, F60, F66–F68, F70, F74, F47, F82, F83, F129, F130, F170, F190, F309, F348.

#### Advantage+ placements and manual placements
**[Advantage+ placements](14-glossary.md#advantage-placements)** (the name replaced "automatic placements") means you let Meta's delivery system choose where the ad runs among all eligible placements [M]. **[Manual placements](14-glossary.md#manual-placements)** means you pick the specific placements yourself and everything else is off [M]. Meta recommends Advantage+ placements because they let the delivery system try to make the most of the budget [M]. A single Advantage+ placements setting covers Facebook, Instagram, Audience Network, Messenger and WhatsApp marketing messages [M].

Why the system behaves this way: each time an ad has a chance to be shown, the delivery system estimates the result it would get in each place that is allowed. With more places allowed, it has more chances to find a cheap result for the same budget [I]. Meta states that adding more placements does not by itself raise the cost of an ad, while restricting people and placement options can limit delivery and make ads more expensive [M]. Meta reports an average cost per acquisition (CPA, the cost of one desired result such as a purchase) improvement of 11.7% for ad sets using Advantage+ placements [M]. Worked example [I]: an account paying a CPA of $20.00 would, at that average, pay about $20.00 x (1 - 0.117) = $17.66. This is an average Meta reports, not a promise for any one account, and the page does not say what it was compared with.

Where it appears in the product: in the ad set, the Placements card shows an Advantage+ on/off label. Below it, "Show more settings" lists devices and operating systems, platforms, placements (with counts of Included, Allowed with limited spend and Excluded placements) and skippable ads [M]. The advertising settings page has a shortcut named Placement controls and a section named Account controls [M].

#### Excluding placements: ad set, account, and limited spend
Three controls interact:
1. **Ad set selection.** Switching to manual placements and unticking a placement removes it for that ad set only [I].
2. **Account controls.** The Placements card lists Account controls with Excluded placements; these apply across the advertising account rather than to one ad set [I].
3. **Allow limited spending to excluded placements.** This checkbox lets the system aim to spend up to 5% of budget on placements you excluded, when that is likely to improve performance [M]. The API parameter is placement_soft_opt_out, introduced on 8 October 2025 (v24.0); it works with the Sales and Leads objectives, and full placement opt-out is unchanged [M].

Worked example [I]: ad set budget $100 per day, Messenger Stories excluded, limited spend ticked. Up to $5.00 of that $100 may still go to the excluded placement. If you need zero spend there, untick the checkbox. A common mistake is to exclude a placement and forget this checkbox, then be surprised to see spend there.

Value rules (an Ads Manager feature that adjusts bids for matching groups) can use these criteria: AGE, GENDER, OS_TYPE, DEVICE_PLATFORM, LOCATION, PLACEMENT and AUDIENCE_LABEL. Rules are applied in order, the first matching rule wins, and non-matching users get an unadjusted bid [M]. The Placements card offers "Create a rule set" for placement value rules, described as adjusting bids for placements [M].

Decision this drives: choose Advantage+ placements unless you have a specific reason to exclude a place (brand risk, a creative that cannot be adapted, a policy). When you exclude, decide whether the exclusion should cover one ad set or the whole account, and decide on the limited spend checkbox.

Sources: F1, F2, F20, F25, F26, F27, F28, F57, F59, F75, F76, F77, F56, F55.

### 2.2 Placements and formats allowed per objective

Not every placement works with every **[objective](14-glossary.md#objective)**, and the choice of objective changes which placements and formats are on offer [M]. The pages found do not give one master table. The table below collects every rule the pages state, one row per rule.

| Objective | Placement | Format or condition |
|---|---|---|
| Awareness, Traffic, Engagement, App promotion, Leads or Sales | Video placements in general | A single video ad can use any of these six objectives; which video placements are available depends on the objective chosen [M]. |
| Engagement, Awareness, Leads or Sales | Boosting a live video | Live video can be boosted under these four objectives [M]. |
| Awareness | Showing a video to people most likely to remember it | Meta recommends Awareness for this goal; the best objective for a video may change with the metric that matters most to the organisation [M]. |
| Sales | Facebook Stories | Carousel image ads only, with at least three product images [M]. |
| Sales | Ads on Facebook Reels | Available only with the Website or Messaging apps conversion locations [M]. |
| Engagement | Instagram profile feed (video) | Only 4:5 tall and 1.91:1 wide videos [M]. |
| Engagement | Instagram Explore home (video) | Only 9:16 [M]. |
| App promotion | Instagram Explore home | Only 9:16 [M]. |
| Some objectives | Instagram Explore home | Only 1:1; the page does not list which objectives [M]. |
| Traffic, Engagement, Sales, App promotion | Flexible ad format | The help page lists these four. The Marketing API document for the flexible ad format supports only the sales and app promotion objectives (OUTCOME_SALES and OUTCOME_APP_PROMOTION). Both are true in their own scope: the help page is about Ads Manager, the API document is about building ads by code. Flexible media is a separate feature [M]. |
| Mobile app objectives (APP_INSTALLS or MOBILE_APP_ENGAGEMENT) | Audience Network, image ad for a mobile app | The ad set must include the Audience Network placement and its promoted object must be the app ID [M]. |
| LINK_CLICKS or CONVERSIONS | Audience Network, link ad | These are the two objectives named for a link ad [M]. |
| PRODUCT_CATALOG_SALES | Audience Network, Advantage+ catalog ad | The only objective named for this ad [M]. |
| One of a list of objectives | Audience Network, carousel ad | The documentation says the objective must be one of a list; the list is not in the pages found [M]. |

Reading the table: the Audience Network API documentation names objectives in capitals (LINK_CLICKS, CONVERSIONS, APP_INSTALLS, MOBILE_APP_ENGAGEMENT, PRODUCT_CATALOG_SALES), while the help pages use names such as Awareness, Traffic, Engagement, Leads, App promotion and Sales. The pages found do not map one naming style to the other, so treat each row as stated and do not assume a match [I].

#### What an invalid combination means
The pages found describe one explicit error case: creating or updating a campaign that uses the deprecated Facebook video feeds placement returns an error, and spend for existing delivery moves to other placements [M]. No page found lists the exact wording of other errors. A placement that is allowed by the API but not yet offered in Ads Manager or in a partner tool will simply not appear as a choice [M]. An invalid combination therefore shows up either as a missing option in the interface or as an error from the API [I]. Troubleshooting is covered in 2.14.

#### Format limits by placement
Collection ads appear only in mobile placements, not on desktop [M]. The lookbook Instant Experience template cannot be used with Instagram placements, and the digital circular template cannot be used with Instagram Reels [M]. Some in-stream placements support only collection video ads, and several Stories, Reels and status placements support only carousel image ads [M].

Mixed placements (one ad that appears on both Instagram and Facebook) have image crop rules: use crop spec 100x100 or 191x100 for Instagram and 100x100 for Facebook [M]. Instagram ignores the 191x100 crop spec in ordinary ad creative and uses it only through platform_customizations (see 2.3).

Sources: F7, F21, F59–F62, F66, F67, F73, F116–F128, F133, F141, F149–F151, F329, F333, F334.

### 2.3 Placement asset customisation

**Placement asset customisation** means giving different creative (image, video, text) to different placements inside one ad, so that a tall 9:16 video is used in Stories and a square image in Feed. Creative design itself is covered in module 06; this section covers only how the placement rules work.

#### How it works in the Marketing API
The ad uses an asset feed spec (a list of assets such as images, videos and texts) plus customisation rules. Each rule says which placements it applies to and which assets (marked by labels) are used there. The requirements are:
1. Every asset feed spec used for placement asset customisation must have more than one customisation rule [M].
2. Each rule needs a customization_spec, which lists the placements where the assets are displayed, and asset labels attached [M].
3. publisher_platforms is required and accepts facebook, instagram, messenger, audience_network or threads [M].
4. For every platform you select, you must set its positions field: facebook_positions, instagram_positions, messenger_positions, audience_network_positions or threads_positions [M].
5. Allowed values: facebook_positions are feed, right_hand_column, marketplace, video_feeds, search, story and notification; instagram_positions are stream, story, explore, explore_home, profile_feed and ig_search; messenger_positions are sponsored_messages and story; audience_network_positions are classic, instream_video and rewarded_video [M].
6. To select the threads_stream placement, publisher_platforms must include instagram with instagram_positions set to stream [M].
7. Only one link description can be provided, because link descriptions cannot be customised per placement [M].
8. When carousels are provided this way, every child attachment must be defined in the asset feed spec and referenced by labels; they cannot be defined inline [M].
9. This feature no longer works with existing posts through the API; that option exists only in Ads Manager [M].

Worked illustration [I]: an ad needs a 9:16 video for Stories and a 1:1 image for Feed. The asset feed spec holds both assets with labels "tall" and "square". Rule 1 has customization_spec with publisher_platforms [instagram] and instagram_positions [story], and the label "tall". Rule 2 has publisher_platforms [facebook, instagram] and positions feed and stream, and the label "square". Two rules satisfy the "more than one rule" requirement. A link description would be shared by both, because it cannot be customised.

#### The Instagram override for mixed placements
When one creative runs on both Facebook and Instagram, you can give Instagram a different image through the platform_customizations parameter. Inside the Instagram customisation you set an alternate image by image_url or image_hash, plus an optional image crop spec [M]. Instagram ignores the 191x100 crop spec elsewhere and uses it only through platform_customizations [M].

#### Aspect ratio limits by placement
Instagram Explore home supports only 1:1 in some objectives, only 9:16 in App promotion, and only 9:16 for video in Engagement [M]. In the API the explore_home position works only with the single-image format [M]. Because the Explore feed placement is no longer available through the API from v26.0, only explore_home remains relevant for new API-built campaigns [M, I].

Common mistakes: supplying a single rule; defining carousel cards inline; expecting a different link description per placement; expecting to reuse an existing post in the API [I].

Sources: F12–F19, F22, F116, F141–F151, F169, F170, F209–F211.

### 2.4 Ads in Threads

**Threads** is one of Meta's apps (see the family table in 2.1); ads in Threads are one more placement family. As of December 2026 the pages found describe it as follows.

#### How the Threads placement is added
- Campaigns run in Meta Ads Manager are opted in to ads on Threads by default [M]. The Threads feed placement is on by default for new campaigns using Advantage+ placements or manual placements (statement dated 23 April 2025) [M].
- Existing campaigns can be extended to Threads by checking a box in Ads Manager (announcement of 24 January 2025) [M].
- The Threads feed is available with Advantage+ placements or manual placements [M]. A duplicated campaign that used Advantage+ placements has the Threads feed on by default; the way to opt out is to switch to manual placements and deselect it [M].
- Requirements: an existing Meta advertising account, an active Instagram account or an active Threads account, and the Instagram feed placement selected [M]. Ads deliver on mobile only, not on desktop [M].
- Which account the ad is shown under: without a Threads account the ad uses the advertiser's Instagram account by default; if there is no Instagram account, the Facebook Page is used [M]. If an advertiser has a Threads account, ads are associated with it by default [M].
- The Marketing API supports the Threads feed placement [M]. In placement asset customisation, the position is threads_stream (see 2.3).

#### Formats and behaviour
- The Threads feed ad design currently has no explicit call-to-action button [M]. A call to action must still be selected for placements other than the Threads feed [M]. Tapping the headline or the media takes the user directly to the destination [M].
- Video ads: tapping the media expands the video into an immersive player that shows the call to action; audio is off by default and the user turns it on with the sound icon or by tapping the media [M].
- Carousel ads: a Threads carousel needs an ad creative with several child attachments under link_data for threads_stream, a threads_user_id, and only objectives supported in Threads ads [M]. At most 10 child attachments can be created inline [M]. Each attachment needs either a picture or an image_hash, and its image is not taken from link_data [M]. There is no call-to-action button; a headline or name on an attachment replaces the call-to-action text [M]. Carousel behaviour differs between Threads and Instagram only for the Threads placement, so one ad set with Facebook, Instagram and Threads placements may behave differently on Threads [M].

#### Safety, size and performance
- Content that violates Community Standards is not eligible to appear next to an ad, and Monetisation Policies apply on Threads (January 2025) [M]. The Feed inventory filter and content block lists also apply to Threads feed ads (see 2.8 and 2.9) [M].
- Size of the audience: over 300 million monthly active people when the ads test was announced (24 January 2025) and more than 400 million (12 August 2025) [M]. Three out of four people on Threads follow at least one business (January 2025) [M].
- Performance: Meta recommends conservative delivery expectations during the ramp-up period and recommends monitoring the placement breakdown report for delivery insights [M]. No page found publishes cost or conversion benchmarks for Threads.

Which objectives Threads supports is not stated in the pages found (only "objectives supported in Threads ads").

Sources: F3–F6, F29–F45, F85–F91, F152, F153, F306, F332, F335, F342.

### 2.5 Audience Network

**[Audience Network](14-glossary.md#audience-network)** is the set of partner apps, outside Meta's own apps, where Meta ads can also run: Meta's help pages list it as a separate destination next to Facebook, Instagram, Messenger and WhatsApp [M]. A publisher is the owner of such an app [I]. Audience Network shows the ad's image inside the destination app [M].

#### Rules that make it different
1. It cannot be used alone. Audience Network must be used together with another publisher platform such as facebook; an ad cannot be served only on Audience Network [M].
2. Delivery is switched on by setting publisher_platforms in the ad set targeting to include audience_network [M]. Its positions (for example classic and instream_video) are set in ad set targeting [M]. For carousel and Advantage+ catalog ads, the ad set targeting must include audience_network [M].
3. Formats: supported creative includes image, video, link, carousel and Advantage+ catalog ads [M]. Audience Network does not support IAB ad sizes (IAB is the advertising industry body whose standard banner sizes web ads often use) [M]. Some formats support only native and banner ads [M]. On carousels only the first two cards are displayed, in the order provided [M].
4. Bidding: Audience Network ads use specific combinations of bid type, billing event and optimisation goal [M].
5. For mobile app ads, the ad set must include the placement and the promoted object must be the app ID [M].

#### Table of Audience Network formats
| Format | What it is | Notes |
|---|---|---|
| Native, banner, interstitial | Ads that appear in apps in Audience Network [M] | Video ads are supported on these placements [M]. Publisher impression reports cover them [M]. |
| Rewarded video | Videos people watch in an app in exchange for a reward such as in-app currency [M] | Supports only carousel video ads in some objectives [M]. An AI assistant gave other specifications that official pages did not confirm (see the hypotheses table). |
| In-stream video (position instream_video) | A video position in ad set targeting [M] | Listed as an API position; the pages found do not describe it further. |
| Classic (position classic) | A position in ad set targeting [M] | Listed as an API position; the pages found do not map it to native, banner or interstitial. |
Preview formats in the API include MOBILE_BANNER, MOBILE_INTERSTITIAL, MOBILE_NATIVE and several Audience Network video and banner formats [M].

#### How Audience Network content is vetted
- Audience Network apps are reviewed and labelled by primary use or function [M]. Publishers pass through several review steps before their content can receive ad delivery [M]. Undisclosed publishers face the same checks and are screened for objectionable content [M].
- Partner Monetisation Policies apply at the account level, not per piece of content, and Content Monetisation Policies include prohibited formats, behaviours and restricted categories [M]. Listed content types are not allowed for monetisation on Meta platforms or on Audience Network [M].
- Misinformation flagged by third-party fact-checkers is excluded by default from Audience Network placements [M].
- A downloadable list of Audience Network publisher URLs shows where ads could appear (see 2.6) [M].
- The Audience Network inventory filter applies only to Audience Network [M]; on Audience Network the filters exclude apps rather than videos [M]. If you choose no separate Audience Network filter, the filter set for feed and in-content ads also applies to Audience Network [M].

#### Content inventory table for Audience Network apps
Apps are assigned to a category by primary use. The table shows which inventory filter level includes (I) or excludes (X) each type. Expanded, Moderate and Limited are explained in 2.9. The pages say the chart is a high-level overview and select content may deviate in practice [M].

| App type | Expanded | Moderate | Limited |
|---|---|---|---|
| Alcohol delivery apps | I | X | X |
| Streaming content sharing apps | I | I | X |
| C2C commerce or community buy/sell apps | I | I | X |
| User-generated content apps | I | I | X |
| Dating apps | I | I | X |
| Games with some violence that is not a focus | I | I | X |
| Non-streaming content sharing apps (pictures, text, memes) | I | I | I |
| Messaging apps | I | I | I |
| Lifestyle apps with no alcohol content | I | I | I |
| B2B commerce apps | I | I | I |

#### Other facts
- The insights endpoint can be queried with a breakdown by publisher_platform to see Audience Network performance [M].
- Where to turn it off and the arguments over whether to do so are in the hypotheses block below. In short, the official tools are manual placements and the account-level excluded placements control (see 2.1).

Sources: F7, F58, F69, F154–F164, F171–F173, F175–F186, F191, F202, F231, F232, F230, F375, F376–F381, F382, F357, F358, F117–F120, F159, F161, F170, F180, F189.

### 2.6 Publisher side tools: passback and partner-publisher lists

A **publisher** here is whoever owns the content or app that an ad sits next to: a Facebook Page, an Instagram account, a creator, or an app [I]. Meta publishes tools that show which publishers your ads could appear next to and how safe that content was.

#### Partner publishers and non-partner publishers
A **[partner publisher](14-glossary.md#partner-publisher)** is a publisher that signed up for monetisation (it chose to earn money from ads on its content) and follows Meta's Partner Monetisation Policies [M]. A **[publisher list](14-glossary.md#publisher-list)** (the partner-publisher list) names those publishers. The lists contain only partner publishers [M].

A **non-partner publisher** has not signed up for monetisation. Ads can still appear on content from non-partner publishers in some cases, for example next to Facebook Reels from publishers that have not signed up [M]. For in-stream reels, videos from non-partner publishers may have been labelled as copyrighted content by their owners [M]. On the Facebook in-stream video placement, ads can appear in organic live videos or in videos published by non-partners [M]. Why this matters: a partner publisher has agreed to the monetisation rules, so a list of partners is not a list of every place your ad can run [I].

Stopping ads on non-partner videos: this setting sits in Brand safety and suitability controls and applies at the ad account level, so it affects all existing and future campaigns in that account [M]. People creating ads in Ads Manager cannot change it [M]. Details for in-content ads are in 2.8.

Monetisation policies: Partner Monetisation Policies apply at the account level, not per piece of content [M]. Content Monetisation Policies set extra requirements for content to qualify for certain monetisation products [M]. Reviewed content gets a severity label: Do Not Monetise (DNM), severe, moderate, or mild/non-sensitive [M]. The labels connect to the inventory filter in 2.8.

#### Viewing and downloading the lists in the Centre
The **Meta Brand Safety and Suitability Centre** (the Centre) is the place in Meta Business Suite where these controls and lists live [M]. Steps:
1. Open the Centre from Meta Business Suite and choose Partner-publisher lists in the left menu [M]. Viewing the lists requires a business portfolio [M].
2. Choose a placement type; the lists are separated by placement type and updated daily [M]. The URL list is updated regularly, so check it often [M].
3. Narrow it: for Facebook and Instagram placements, filter by verified or unverified Pages using the All Pages and profiles menu; for Facebook placements, filter by follower count using the All followers menu; the All publishers selection can be narrowed to partner or non-partner publishers [M].
4. Search by Page, profile, app or URL in the search bar [M]. You can spot-check publishers in the interface without downloading the full list (see 2.7) [M].
5. Download with the Download this list button for the filtered view, or the Download publisher lists button in the top right corner for all placements or one placement [M]. For in-content placements a content list can be downloaded with Download content list [M].
6. Use it: chosen URLs from the downloaded list can be copied into block lists (see 2.8 and part 2 of this module) [M].

Columns and content: where available, reports list URLs or publisher names ordered by the number of impressions, and the creator status shows whether an ad appeared with a partner or a non-partner [M]. For in-stream Facebook Reels and ads on Facebook Reels, the list shows videos published in the last 7 days and median views per video over 28 days [M]. Some partner-publisher list features are rolled out gradually and may not yet be available to your account [M]. Audience Network apps and Pages can be seen by downloading the list of publisher URLs where ads could appear [M].

#### The partner-publisher lists API
Developers can read the same lists through an API. Required and useful parameters:
- The calling app needs the brand_safety_third_party_partners capability grant [M].
- platform is required and accepts only audience_network or facebook; position is required for Facebook and accepts instream_video or facebook_reels_overlay. Valid combinations are therefore audience_network, facebook with instream_video, and facebook with facebook_reels_overlay [M].
- Results default to 25 items per page and can be set to at most 5,000 [M]. The rate limit is 2,400 calls per hour, shared across all partner-publisher list endpoints [M].
- sort_by, if omitted, sorts by page_followers_asc for non-Audience Network placements and in any order for Audience Network [M].
- Audience Network results can be filtered with app_store_category_contains (text match on category), and the age_rating value 0 means Unrated and 1 means Everyone [M].
- ads_in_live_videos is true only if the Facebook Page is a select approved partner with a partner live stream in the past 90 days [M].

Worked example [I]: a list holds 12,000 Facebook in-stream publishers. At 5,000 per page you need 3 calls (5,000 + 5,000 + 2,000). The hourly limit of 2,400 calls is then not a constraint for this list, but it is shared with every other partner-publisher list call from the app.

#### Passback
**[Passback](14-glossary.md#passback)** is the route by which an independent verification company (a third party that measures where ads appeared) sends its brand safety and suitability measurements back to Meta through an API, so the results can be reported to the advertiser [A]; the technical parameters below are documented by Meta.

Technical rules from Meta's developer documentation [M]:
- The app must have the brand_safety_feed_verification capability grant.
- platform is required and accepts facebook, instagram or threads; position is required and accepts feed, reels, instream or reels_overlay. Each Content object needs a content_id.
- Scores: safety_score is required and equals impressions adjacent to brand-safe content (risk none, low, medium or high) divided by total ad impressions. no_risk_suitability_score is required and equals impressions adjacent to risk-none content divided by total ad impressions. category applies only when a score covers a single category. profile_settings is an optional map giving the advertiser's highest acceptable risk level for each category.
- For suitability scores, platform accepts facebook, instagram, threads or overall, and position accepts feed, reels, overall, instream or reels_overlay. Supplied impression counts are kept for global, ad account and ad set scores, including overall, platform and placement scores.

Worked example [I]: a verifier reports 1,000,000 ad impressions on Facebook Feed. Of these, 985,000 were adjacent to content classed risk none, low, medium or high (brand safe); 910,000 were adjacent to risk-none content. safety_score = 985,000 / 1,000,000 = 0.985; no_risk_suitability_score = 910,000 / 1,000,000 = 0.91. The gap shows impressions next to content that was acceptable but not risk-free.

Sources: F8–F11, F247, F48–F51, F165–F168, F172, F203–F208, F213–F216, F218–F227, F232, F233, F235–F239, F241, F242, F244, F253–F256, F259, F266, F272, F284, F302–F305, F345, F349, F352, F353.

### 2.7 Brand safety and suitability controls: how they work

#### Brand safety and brand suitability
**[Brand safety](14-glossary.md#brand-safety)** is the baseline that Meta applies to all ads: Community Standards and Monetisation Policies decide what content can carry ads at all [M]. Community Standards apply to all content on Facebook, Instagram, Messenger and Threads [M]. Content that breaks Community Standards, including misinformation flagged by third-party fact-checkers, is excluded by default [M], and content rated false by a third-party fact-checker is excluded at all three inventory filter levels [M]. Excessively controversial or offensive content, such as full nudity, is excluded from feed and in-content ads by default [M].

**[Brand suitability](14-glossary.md#brand-suitability)** is the optional layer that you adjust: content that is allowed to carry ads but may not fit your brand (for example strong language or a heated social debate) [I]. The controls are designed to help, but Meta states there is no guarantee that all content and publishers will meet an advertiser's standards [M]. Using them can lower reach and raise costs [M]. They are not needed by every business [M]. Brand suitability controls can be used together or separately [M].

Meta works with third-party human raters who review content against its monetisation policies [M]. Brand safety enforcement is not currently applied to ads within Facebook horizontal scroll pods [M].

#### The controls and where they apply
| Control | What it does | Covers |
|---|---|---|
| Inventory filter, Feed | Sets how sensitive the surrounding content may be (Expanded, Moderate, Limited) | Facebook and Instagram Feed ads, Reels feed ads, Threads feed ads [M] |
| Inventory filter, in-content | Same, for ads placed inside videos | Facebook in-stream reels and ads on Facebook Reels only [M] |
| Inventory filter, Audience Network | Same, for apps | Audience Network only [M] |
| Publisher block lists and content block lists | Stop ads from appearing with named publishers or content | Facebook in-stream reels, Facebook profile feed, Audience Network, Ads on Facebook Reels, Instagram profile feed (see 2.8) [M] |
| Content type exclusions | Stop ads in live videos, or in videos of non-partner publishers | In-content ads: Facebook in-stream reels, Facebook Reels and Instagram Reels (see 2.8) [M] |
| **[Topic exclusions](14-glossary.md#topic-exclusion)** | Stop ads from appearing in content about chosen topics | Facebook in-stream reels and Facebook Reels ads; four categories [M] |

The pages are not fully consistent on which kind of block list goes with which ad type: one page lists publisher block lists under Feed ads controls and content block lists under in-content controls, another says content block lists apply to Feed, Reels feed and Threads feed ads, and a third says publisher block lists are the way to block publishers for in-content ads. Use the Centre's own listing for your account when you set them (see 2.8 and 2.10).

#### Where and at which level they are set
- Brand suitability settings are managed in the Meta Brand Safety and Suitability Centre, reached from Meta Business Suite. Its Controls section shows the settings applied to the business portfolio and ad accounts [M].
- Levels: business level or ad account level in the Centre, and for each individual ad set in Ads Manager [M]. Another help page says the controls can be applied to the whole ad account or to specific campaigns [M]. The pages differ in wording, so check which levels your account shows.
- Topic exclusions are the exception: they can be applied only at ad account level, not to campaigns or ad sets, and only by someone with full control of the business portfolio [M].
- Excluding live videos in the Centre for the whole ad account automatically applies to all current and future campaigns, ad sets and ads, created by anyone in the account [M].
- Some features roll out gradually and may not yet be visible to every user [M]. Brand suitability controls work at both the publisher level (who) and the content level (what) [M].

Steps for topic exclusions: open the Centre (it opens on the Dashboard tab); in the Ad account settings tab under Topic exclusions, tick each topic to exclude; to edit later, hover over Topic exclusions and click Change [M]. Publisher block lists are reached in Settings under Brand safety and suitability, then Publisher block lists in the left menu [M].

#### Third-party verification
Verification means a separate company measures where ads appeared and reports it, independent of Meta's own numbers [I]. The dates the pages give:

| Date | Event |
|---|---|
| March 2023 | Third-party brand suitability verification launched for Facebook Feed [M] |
| 31 July 2023 | Extended to Instagram Feed; Meta began testing the inventory filter for Reels [M] |
| 10 October 2023 | Inventory filter and verification through Zefr on Facebook and Instagram Reels [M] |
| 17 January 2024 | Verification through DoubleVerify on Facebook and Instagram Feeds and Reels [M] |
| 5 February 2024 | Verification through Integral Ad Science on Facebook and Instagram Feeds and Reels [M] |
| 24 October 2024 | Verification through Adloox on Facebook and Instagram Feeds and Reels [M] |
Meta also received Media Ratings Council accreditation for its monetisation policies and brand safety controls applied to Facebook In-Stream Video [M]. Results reach Meta through the passback route described in 2.6.

#### What Meta measures and reports
- More than 99% of content next to ads in Facebook and Instagram Feed and Reels is brand safe [M]. In early testing with Zefr, less than one percent of Facebook Feed content fell into the high-risk category of the GARM Brand Suitability Framework (an industry classification of content risk levels; the page does not describe it further) [M].
- BSER, the error rate the help page uses for how often enforcement missed: below 1% for Facebook and Instagram Feed placements, and below 1% for in-stream reels as a rolling 60-day average [M]. For Facebook in-stream reels, 2,400 random content samples are generated each day for the calculation [M]. The figures were reported for the last 30 days as of 18 June 2025 [M]. Worked example [I], assuming BSER is the share of sampled content that was wrongly eligible: over 60 days, 2,400 x 60 = 144,000 samples; "below 1%" means fewer than 1,440 wrong samples in that window.

#### Help and limits
Anyone may ask the Meta brand safety team for support [M]. Advertisers can work with Meta Business Partners specialising in brand safety, who can review content options and where ads appear [M]. Brand Rights Protection also covers Shops content, Instagram posts, Facebook Marketplace posts and more [M]. Common mistakes: treating a filter as a guarantee; setting a topic exclusion at ad set level (not possible); forgetting that live-video exclusion in the Centre is account-wide; blocking too much and cutting reach [I].

Sources: F58, F79, F252, F257–F263, F264–F270, F273–F283, F285–F288, F290, F292–F294, F361, F362, F422, F320, F321, F324, F336, F346, F363, F78, F350, F351, F355, F279, F280, F332, F337, F344, F401, F402, F325–F327.

### 2.8 Content inventory tables for feeds and in-content ads

#### Three separate inventory filters
The **[inventory filter](14-glossary.md#inventory-filter)** is the control that sets how sensitive the content may be that your ad appears next to. It does not block publishers [M]. Meta's pages list three filters, each with its own scope [M]:

| Filter | Applies to | Notes |
|---|---|---|
| Feed ads | Facebook and Instagram Feed ads, Reels feed ads, and ads in the Threads feed | "Feed" here means the scrolling stream of organic posts [M] |
| In-content ads | Facebook in-stream reels and ads on Facebook Reels only | In-content placements are those two; **[in-stream](14-glossary.md#in-stream)** means the ad plays inside someone else's video, as opposed to sitting between posts [M, I] |
| Audience Network ads | Audience Network only | Filters apps, not videos [M] |

Some pages describe the filter loosely as covering "Feed and in-content ads" or "Feed, Reels, in-content and Audience Network ads"; the three-filter description above is the most specific one Meta gives, and where the pages differ it is the one to follow.

#### How content severity maps to the filter
Reviewed content receives a severity label: Do Not Monetise (DNM), severe, moderate, or mild/non-sensitive [M]. Which ads it can carry depends on the filter level the advertiser chose (the levels are explained in 2.9):

| Severity | Receives ads from advertisers using |
|---|---|
| Severe | Expanded only [M] |
| Moderate | Expanded or Moderate [M] |
| Mild or non-sensitive | Expanded, Moderate or Limited (all applicable ads) [M] |
| Do Not Monetise | By its name, not eligible for monetisation; the pages found do not give more detail [I] |

In Feed, what counts is the adjacent content: the content immediately before or after the ad (position -1 or +1) [M]. Worked example [I]: a user scrolls a Feed. Post A (moderate-severity) is followed by your ad, then post B (mild). Under Limited, your ad would not be placed in that slot because the post before it is moderate; under Moderate or Expanded it could be.

#### What each level includes: examples
Meta gives examples of content types. I = included at that level (ads may appear next to it), X = excluded. The page notes that the charts are a high-level overview and some content may deviate in practice [M].

| Content | Expanded | Moderate | Limited |
|---|---|---|---|
| Content depicting a distressing event or intentionally causing major distress | I | X | X |
| Minor distress (temporary situations, non-life-threatening injuries) | I | I | X |
| Debated social issue content using confrontational or controversial language or gestures | I | X | X [I: stricter level, not stated separately] |
| Content with few uses of strong language | I | I | X |
| Content with minor wounds that heal on their own | I | I | X |
| Live videos | Included, can be excluded by choice | Included, can be excluded by choice | Excluded by default |
| Content that breaks Community Standards, including content rated false by a third-party fact-checker | X | X | X |
| Excessively controversial or offensive content such as full nudity | X by default | X by default | X by default |

#### Partner, non-partner and live content in in-content placements
- On Facebook in-stream reels, ads can appear in organic live videos, in partner live streams and in videos published by non-partners [M].
- You can stop these placements from appearing in live videos, including currently and previously live ones, and in videos by non-partners [M]. Ads on Facebook Reels and Instagram Reels can also be stopped from appearing on reels of publishers that have not signed up for monetisation [M]. These are content type exclusions; they sit with the other brand suitability controls and can be set in Ads Manager or in the Centre [M].
- Topic exclusions for Facebook in-stream reels and Facebook Reels ads let advertisers exclude content in four categories; the pages found do not list the four [M].
- The inventory filter does not block publishers. To block publishers for in-content ads use publisher block lists [M].

#### Block lists in brief
A **[block list](14-glossary.md#block-list)** is a list of publishers (or content) where you do not want ads to appear [I]. Facts that apply to this section:
- Block lists apply to Facebook in-stream reels, Facebook profile feed, Meta Audience Network, Ads on Facebook Reels and Instagram profile feed; those are the placements affected by the block list limit [M]. Content block lists can also be applied to Feed ads and Reels feed ads on Facebook and Instagram and to Threads feed ads [M].
- To block a publisher on certain placements, include all its Facebook Page, Instagram account and app store URLs [M]. For the Facebook in-stream reels placement, add a Page as www.facebook.com/ followed by the Page ID [M]. Adding a publisher to a block list from a delivery report is optional and available for Facebook Feed, Ads on Facebook Reels and Audience Network [M].
- A limit warning does not stop the ad from running, but the ad cannot run on one or more of the affected placements [M]. Removing URLs does not help if those URLs are not part of Meta's network of placements; advertisers can download Meta's current list of apps and Pages where ads could appear to decide what to remove [M].
- A block list can be created in three ways: from partner-publisher lists, from delivery reports, or by downloading the partner-publisher list [M].
- Applying the list in the Centre is the recommended way to avoid human error when it should apply to every ad [M]. In Ads Manager, open Placements, then Show more options (or Show more settings) to reach block list settings [M].

Full procedures for block lists are in 2.10.

#### Delivery reports: seeing what content your ads appeared next to
A **[delivery report](14-glossary.md#delivery-report)** is a downloadable .csv file, available during or after a campaign, showing where ads appeared on Facebook in-stream reels, Ads on Facebook Reels and Meta Audience Network [M]. It can be viewed for those placements and for Audience Network rewarded videos and Audience Network native, banner and interstitial [M]. Publisher impressions are listed for each URL, ranked from most to fewest [M].

Limits and features:
- Facebook Feed and Facebook Reels feed reports cover only the top 100 posts by impressions for the last 15 days, not all ads [M]. Previews of the kind of content your ads appeared next to can be viewed by hovering over the images [M]. Worked example [I]: if your ads appeared next to 40,000 different posts in 15 days, the report shows at most 100 of them.
- For Ads on Facebook Reels and in-stream reels, hovering a row reveals a Content-level breakdown option [M]. Content delivery reports exist only for those two placements [M]. For Facebook in-stream reels, a Content type column shows whether the video was live or non-live [M].
- Creator status shows whether an ad appeared with a partner or non-partner publisher [M].
- An empty report can occur when the delivery system found no chance to show the ad on the selected placement, or if the placement was not selected [M].

Sources: F46, F52–F54, F71, F80, F81, F84, F212, F233, F236, F237, F284, F307, F308, F310–F320, F322–F327, F331–F338, F342, F344–F346, F354–F356, F359, F360, F403–F412.

### 2.9 Inventory filter

#### The three levels
The inventory filter has three settings: Expanded, Moderate and Limited [M]. Expanded is the default [M]; if you select nothing, the account runs at Expanded [A].

| Level | What it allows | Effect on reach and cost |
|---|---|---|
| Expanded | Ads next to content that adheres to Community Standards and meets monetisation eligibility criteria, in line with Meta's Content Monetisation Policies [M] | The most reach [M] |
| Moderate | Excludes highly sensitive content; in line with the GARM Brand Suitability Framework, it excludes content that may be considered high risk [M] | Lowers reach and may increase costs [M] |
| Limited | Excludes additional sensitive content and live videos; in line with GARM, it excludes content considered both high and medium risk [M] | Lowers reach and may increase costs [M] |

Live videos: under Limited all live videos are excluded by default; under Moderate or Expanded you can choose to exclude all live videos [M]. Live videos from all partners can be excluded in Ads Manager or in the Centre; in the Centre, for the whole ad account, the exclusion applies automatically to all current and future campaigns, ad sets and ads created by anyone in the account [M].

#### Why the filter changes reach and cost
The filter removes some slots from the pool your ad can win. Fewer eligible slots means fewer chances to show the ad, and the auction has less supply to price against, which is why Meta says reach falls and cost may rise [I]. Meta does not publish a percentage for the loss at any level. Worked example [I], with invented numbers: a budget of $1,000 at a CPM (cost per thousand impressions) of $10.00 buys 100,000 impressions. If a stricter setting raised the CPM to $11.00, the same budget buys about 90,909 impressions. If it removed so much supply that the budget could not be spent, reach would fall further. This is why the right level depends on how costly an inappropriate placement would be for the brand.

#### Where to set it
In Ads Manager (per ad set):
1. In the ad set, find the Placements section and open Show more options below it [M].
2. Open Inventory filter and select Edit [M].
3. Choose Expanded, Moderate or Limited for the Feed placements [M]; in-content placements (in-stream reels and Facebook Reels ads) can also be set to Expanded, Moderate or Limited [M]; the Audience Network placement can too [M].
4. If you opt out of some placements, the inventory filter options can be hidden [M].

In the Centre (per ad account):
1. Open the Brand Safety and Suitability Centre; the Dashboard tab shows by default [M].
2. Click Controls in the left menu, then open the Ad account settings tab [M].
3. Under Inventory filters, click the setting you want to edit and choose a level [M].
4. Click Save to keep changes, or Cancel to undo them [M].

Levels: the settings can be applied at business level, ad account level or ad set level in the Centre and Ads Manager [M] (an AI assistant describes the same three levels [A]). Account-level filters can be applied to Facebook and Instagram feed ads, Reels feed ads and Threads feed ads [M]. An Audience Network filter can be chosen separately; if none is chosen, the feed and in-content filter applies there too [M].

If you cannot see the option: the filter is being rolled out gradually; contact your Meta account representative for access [M].

#### Languages
The Feed filter is available in a list of languages that includes English, Arabic and Chinese [M]. The help page lists the full set in three alphabetical ranges (Arabic through Gujarati, Hebrew through Oriya, Punjabi through Vietnamese) but the ranges do not name every language between the endpoints [M]. Additions the pages date: 20 March 2024, Turkish, Japanese, Thai, Malay and Vietnamese; 30 April 2024, Polish, Italian, Swedish, Urdu, Hindi and 11 more languages spoken in India; 24 October 2024, Dutch, Hebrew, Indonesian, Korean, Romanian and Ukrainian [M]. As of 24 January 2025 the filter was available on Facebook and Instagram Feed and Reels in over 30 languages [M].

#### Decisions and common mistakes
- Pick the level by what the brand can tolerate next to its ads, knowing stricter levels lower reach and may raise cost [M, I].
- The filter does not stop specific publishers (use block lists) and does not guarantee outcomes [M].
- Setting the filter per ad set when you want it to apply to every ad leaves room for human error; the Centre applies account-wide [I].
- Opting out of placements can hide the control; check again after changing placements [M].
- The Audience Network setting is separate; forgetting it means Audience Network follows the feed and in-content setting [M].

Sources: F63, F64, F153, F277, F278, F331, F356–F358, F374, F383–F395, F397–F402, F408–F412, F414–F426, F364, F289, F291, F339–F343, F421, F427, F430.

### 2.10 Publisher block lists

#### What a block list is and why it exists
Meta sells ad space that sits on Facebook, Instagram and, through [**Audience Network**](14-glossary.md#audience-network), on apps and websites owned by other companies. An advertiser may not want its ad shown next to some of those owners or some of that content. A [**block list**](14-glossary.md#block-list) is the tool for saying "never deliver my ads there": a list that the delivery system checks before it places an ad, so that ads are not delivered to the listed places. [M] The help pages say block lists keep ads out of places the advertiser does not consider suitable for the brand or campaign. [M]

There are two kinds, and they are managed differently.

| Kind | What it lists | Who creates it | Where you see it |
|---|---|---|---|
| [**Publisher block list**](14-glossary.md#publisher-block-list) | URLs of publishers (the owners of the places where ads can appear) that you want to avoid | You, by writing a file or ticking publishers in a report | In the Meta Brand Safety and Suitability Centre; the Centre is currently the only place where you can see which lists are applied [M] |
| **Content block list** | Specific content to avoid | Only through a Meta Business Partner that specialises in brand safety and suitability; you contact the partner of your choice [M] | Can currently be viewed only when applied from the Centre; to review the actual content a list blocks, you ask the partner [M] |

The Meta Brand Safety and Suitability Centre (called "the Centre" below) is the page inside Meta Business Suite where block lists and delivery reports live. [M] The help pages also say Meta's brand suitability controls include publisher and content block lists, inventory filters (covered in 2.9) and live stream exclusions. [M] Third-party verification and third-party content block lists are listed among the advertiser controls. [M] A Meta Business Partner specialising in brand suitability can help with block list strategy. [M]

Why the list works the way it does: Meta's auction (the process that picks which ad is shown each time a space opens) works best when it has many options. A long block list removes options, so the help pages warn that too many blocked URLs leave the auction fewer places to choose from. [M] The related Help page on content restrictions adds that heavy restrictions can make it harder to spend the whole campaign budget. [M] The decision a block list drives is therefore a trade: lower brand risk against a smaller pool of places to deliver.

Sources: F435, F442, F450, F457, F458, F476–F480, F493, F629, F631

#### Preparing a publisher block list file
1. Decide what you are blocking. The help pages give two routes: copy publisher URLs into a file yourself, or build the list from your delivery reports (see 2.11). [M]
2. For the file route, paste one publisher URL per row into column A of a spreadsheet or text file. [M] Excel, Notepad or any software that can save as .csv or .txt will do. [M] To find a Facebook Page ID for a Facebook Page you want to block, visit the Page, open About and copy the Page ID. [M]
3. Keep the file under 10,000 lines. A publisher block list cannot contain more than 10,000 lines, and because of technical constraints a larger list should be split across several files. [M]
4. Give the list a name you will recognise later, such as "Q1 gaming apps". [M]

Worked example of the split rule: an advertiser has 25,000 URLs to block. At most 10,000 lines fit in a file, so the minimum is three files, for instance 10,000, 10,000 and 5,000 lines (25,000 / 10,000 = 2.5, rounded up to 3). [I]

Common mistake: assuming the file can hold any publisher. App publishers that come preinstalled by a phone maker (OEM apps) have no Play Store URL, so there is nothing to paste; see the defaults below. [M]

Sources: F437, F438, F439, F440, F618, F619, F444, F496

#### Uploading, applying and checking a list
A list does nothing until it is created, uploaded and applied, in that order. [M]

1. Open the Centre and choose Publisher block lists on the left. [M]
2. Click Create publisher block list at the top right. [M]
3. Enter a name and upload the file, which must be .csv or .txt. [M] Upload can take a few minutes. [M]
4. Apply the list to ad accounts. A list must be applied to ad accounts before it starts working. [M] Find the list, click Options on the right and choose Apply or remove. [M] You can apply it to all of the business's ad accounts or only selected ones. [M]
5. The option to apply to all ad accounts appears only for users with full control of the business portfolio. [M] To apply or remove for specific accounts, tick or untick the boxes next to them (the Select ad accounts option). [M] The Don't apply to ad accounts now option removes the list from every account it was applied to. [M]
6. Alternatively, hover over Publisher block lists in the left menu and click Change to apply or remove lists on ad accounts; the same menu shows tabs for Business settings and Ad account settings. [M]

Where the list takes effect depends on where you apply it:

| Where applied | Effect | Best for |
|---|---|---|
| In the Centre, to an ad account | Applied automatically whenever anyone creates an ad on that account; when a campaign is created in Ads Manager the list is applied to the ad set automatically [M] | Brand-wide rules; it also avoids human error because nobody has to remember to tick it [M] |
| In Ads Manager, on one ad | Open the expanded settings, find Publisher block lists, select Edit and choose the list from the drop-down (it has a search bar) [M] | An advertiser who wants the list on one specific ad only [M] |

Once the list is selected, the ad will not appear on the URLs the list blocks. [M] The list must already be created and uploaded before it can be chosen in Ads Manager. [M]

Where a list is applied is not visible in Ads Manager: at present the Centre is the only place to see which block lists are applied. [M] The Ads Manager Traffic permissions setting under Other Settings (an allow list or block list of website domains) is a separate feature and should not be confused with publisher block lists. [M]

Sources: F441, F459–F466, F481, F482, F484–F492, F497–F501, F431, F640, F651, F687, F458, F585

#### Defaults you get when you have a list
Two Audience Network defaults change as soon as any publisher block list exists:
- Low-volume (also called testing-size) Audience Network apps are blocked by default. [M]
- Preloaded OEM apps and games are blocked automatically. They cannot be blocked by adding URLs because they have no Play Store URLs. [M] (One help page words this as "cannot be blocked through publisher block lists" and another says they are blocked automatically once lists exist; the two statements fit together as "you cannot add them by URL, but having a list switches the block on".) [I]

Sources: F443, F444, F445, F495, F496

#### Limits and warnings
| Item | Limit or behaviour | Source basis |
|---|---|---|
| Lines in one publisher block list file | At most 10,000; split larger lists across files [M] | Help pages |
| File type | .csv or .txt [M] | Help pages |
| Limit check | When lists are applied, Meta's technology checks they are within its block list limits; exceeding them triggers a warning [M] | Help pages |
| Upload time | May take a few minutes [M] | Help pages |

The help pages do not publish the numeric block list limit that the warning refers to beyond the 10,000-line file limit. [M]

How to stay under the limits (the help pages' advice, with the reasoning):
1. If a limit warning appears, remove one or more lists, or some URLs from them, unless they are important. [M]
2. If a list is used for one campaign, consider blocking those URLs at the account or business level instead. [M] The reason is that an account-level list is applied once and automatically, rather than being attached ad by ad. [I]
3. Split lists that go over the line limit into several files. [M]
4. Review delivery reports and add only unwanted publishers that actually appeared, rather than guessing a large list in advance. [M] This keeps the list short, which also keeps more options for the auction. [I]

Sources: F438, F439, F452–F456, F463, F464, F446, F629

#### Sharing a list with a person or another business
Sharing a publisher block list means adding the person to the business portfolio, which may give more access than an advertiser wants to give. [M] Only people with full control of the business portfolio can give others access. [M]

1. Open Settings in Meta Business Suite and select the list. [M]
2. Choose to share with one person or with a whole business. [M]
3. For a person: select Assign people at the top right, choose the person and allow Apply or Manage publisher block list. [M]
4. For a business: select Assign partners, enter the partner's business portfolio ID and allow Apply or Manage publisher block list. [M]
5. If the person sharing lacks full control, someone with full control must first give them permission to apply or manage the list. [M]
6. Afterwards the person or business appears in the list of partners in Settings. [M]

Sources: F467–F474, F637

#### Publisher list in the Marketing API
Developers can query a publisher list through the Marketing API (the programming interface for advertising tools). Facts in the documentation: the search_query filter matches the URL, username and content_creator fields; start_date and end_date use the format YYYY-MM-DD; if both are omitted the query returns all available dates; the blue_verified filter accepts yes, no or all (default all); the follower_count filter accepts five follower-count ranges or all (default all); include_summary defaults to true and includes all summary fields; median_views_per_video_in_last_28_days is the median views per video uploaded in the last 28 days; each response shows relative quota use in the x-business-use-case-usage header. [M]

Sources: F434, F609–F615

### 2.11 Delivery reports

#### What a delivery report is
A [**delivery report**](14-glossary.md#delivery-report) lists where your ads actually appeared, such as which apps or sites, with impression counts (an impression is one time an ad is shown). [M] It is the evidence side of brand safety: block lists and filters set what should not happen; the report shows what did happen. Advertisers are advised to review reports to confirm they are comfortable with where ads appeared. [M] If a placement looks inappropriate, the advertiser can adjust inventory filters or block lists. [M]

Reports exist during and after a campaign and give publisher impressions for several placements, not all of them. [M] For some placements they also allow filtering, downloading and adding publishers to block lists. [M] Some features are being introduced gradually and may not be available to everyone yet. [M]

Sources: F519, F526, F532, F448, F449, F518

#### Where to find and download them
There are two routes:

| Route | Steps | Notes |
|---|---|---|
| Centre (inside Meta Business Suite) | Choose Delivery reports in the left column; select the ad account at the top right; change dates with the Calendar drop-down then Update (presets such as Last 7 days, Last 14 days); use the search bar to find a publisher [M] | Downloading here requires a business portfolio [M]. Available at business portfolio, ad account or specific campaign level, depending on placement [M]. Data for ad accounts becomes available about 1 to 2 days after opting in [M] |
| Ads Manager campaign reporting | In View chart choose Platform to see delivery as a bar chart; the Download reports button sits below it [M] | The button is disabled when no delivery information is available [M]. Reports can be viewed for campaigns or ad sets [M] |

Two download types exist, both as CSV: a publisher delivery report and a content delivery report. [M] A current CSV list of undisclosed publishers can be downloaded from the link in the CSV delivery report; that list may change over time. [M] You can add a publisher to a block list by hovering over its row in the report, or by ticking publishers and choosing Add to publisher block list, then picking a list and clicking Save. [M]

Sources: F509–F513, F517, F520–F523, F527, F530, F531, F436, F447, F528, F621–F625, F622, F644

#### How to read them: limits
| Property | What the help pages say |
|---|---|
| Delay | Information lags by about 3 to 5 days [M] |
| Retention | Available for up to 30 days only [M] |
| Accuracy | Approximate, reflecting what is available on the day you view it [M]; content delivery impressions are approximate per URL [M]; information for URLs with few ads may take longer to finalise [M] |
| What is not shown | Which creative version appeared where; only which placements ads appeared on [M] |
| Difference from Ads Manager | Delivery reports include impressions from Meta Advantage+ app campaigns, unlike Ads Manager reporting, so figures can differ [M] |

Worked example: if you open a report on 20 December, the newest data may be from about 15 to 17 December (3 to 5 days earlier), and the oldest from about 20 November (30 days earlier). [I] The help pages' own advice to cope with the 30-day limit is to download weekly so you build up a longer range yourself. [M] Use the last date for which your information became available to refresh your Ads Manager view. [M]

Common mistakes: judging a campaign that began yesterday by its report (the lag means it is empty or incomplete), and comparing report impressions to Ads Manager impressions without remembering the Advantage+ app campaign difference. [I]

Sources: F514–F516, F524, F525, F533–F536, F620, F626

#### What to do with what you find
1. Open the report during the campaign, not only at the end, since data lags. [M]
2. Look for apps or URLs you do not want. Add them to a block list. [M]
3. If something unsuitable still appeared, the Help Centre has a form to report it. [M] A bad delivery can result from upstream label changes, machine learning or human rater error, or adjacency (an ad next to unsuitable content). [M]
4. For a campaign boosted through Audience Network, the same tools apply (inventory filter, block lists, delivery reports). [A]

Sources: F446, F529, F581, F541

### 2.12 Disclaimers and ads about social issues, elections or politics

#### What a disclaimer is and why it exists
Ads about social issues, elections or politics may need a **disclaimer**: text, shown with the ad, that names who is responsible for it. The rules differ by country. [M] This section describes only the disclaimer mechanics; the policy on what counts as such an ad and who is authorised to run it belongs to module 13. The advertiser is responsible for being legally eligible to run ads and for complying with applicable law. [M]

#### Rules for the disclaimer text
| Rule | Detail |
|---|---|
| Accuracy | Must accurately name the entity or person responsible for the ad, and the information must stay accurate and valid at all times [M] |
| Wording | No profanity, objectionable language or unrecognisable words or phrases [M] |
| URLs and acronyms | None, unless they form the organisation's name, which must match the website [M] |
| Foreign leaders | Must not wrongly suggest a foreign leader paid for the ad [M] |
| Facebook's own wording | Must not copy the Paid for by wording that Facebook provides [M] |
| Location | The disclaimer entity's location must match the country targeted during authorisation and ad creation [M] |
| Candidates | Ads referencing a current or former candidate for public office must run with a disclaimer, even if the person is not running now [M] |

#### Review process
1. Disclaimers are reviewed within 24 hours. [M]
2. If disapproved, you can edit it or request another review. [M]
3. Editing sends it through review again, and new ads cannot be created with an edited disclaimer until it is approved. [M]

#### Where ads with a disclaimer cannot run
Ads with a Paid for by disclaimer are not available on Messenger, WhatsApp, the right-hand column, Marketplace, search, Facebook video feeds, Audience Network and desktop in-stream video (in-stream video is supported only on iOS and Android). [M] Dynamic product ads and boosted ambient live video are the only formats unsupported for ads with a disclaimer. [M] A shared version of an ad keeps its disclaimer and the available information about the ad. [M] The practical consequence: a political advertiser who selects Advantage+ placements should expect that the unsupported placements will not deliver. [I]

#### Topic exclusions (a brand suitability control that touches the same subjects)
A [**topic exclusion**](14-glossary.md#topic-exclusion) tells Meta to keep your ads away from content on a broad subject. Four content-level topics can be excluded: News, Politics, Gaming and Religious and spiritual (the help pages call the last one both "Religious and spiritual" and "Religion and spirituality"). [M] Click Save to keep changes or Cancel to undo them. [M] Settings apply to existing and future campaigns in the selected ad account, and nobody in the ad account, including the owner, can change topic exclusion settings for an individual ad set or campaign. [M] The decision it drives: set it once per account, as it is not a per-campaign dial.

Sources: F543–F560, F630, F645–F647

### 2.13 Meta recommendations and lead ad benchmark guidance

#### What Meta recommends
For placement choice, the help pages found give almost no numeric advice; they say that Ads Manager lets you view performance data for a specific campaign, ad set or ad, and that you can create and save reports. [M] The platform's recommendation on brand risk is the one in 2.11: review delivery reports and adjust filters or block lists. [M] Placement-level performance (whether a placement is worth keeping) is therefore a matter for your own breakdown reports in Ads Manager, not something the platform publishes as a benchmark. [I]

Sources: F561, F673, F674, F532, F448

### 2.14 Troubleshooting placement errors and unexpected delivery

#### Advertising levels: where each control lives
Meta organises advertising in three nested [**advertising levels**](14-glossary.md#advertising-levels). A campaign can contain one or more ad sets, and an ad set can contain one or more ads. [M]

| Level | What is set there | Placement-related controls |
|---|---|---|
| Campaign | Buying type (most advertisers use auction) [M]; objective | The objective decides which placements and conversion locations are available (see 2.2) [M] |
| Ad set | Audience (who sees the ads), budget (daily or lifetime) and schedule (start, end, time of day) [M] | Placements are chosen at this level (see 2.1); a publisher block list applied at the account level in the Centre is applied to the ad set automatically [M] |
| Ad | Creative: images, videos, text, headlines and links that people see [M] | A block list can be chosen for one ad only in Ads Manager's expanded settings [M] |
| Ad account or business | Account-wide settings | Publisher block lists applied in the Centre apply to every ad created in the account [M]; topic exclusions apply to all existing and future campaigns in the account and cannot be changed per ad set or campaign [M]; excluding live videos in Ads Manager applies only to that ad or ad campaign [M] |

Example from the help pages: two ad sets in one campaign split the audience into ages 18-30 and 31-50. [M]

Sources: F676–F685, F466, F492, F498, F499, F643, F646, F647

#### Symptom, cause and fix
| Symptom | Likely cause | Fix |
|---|---|---|
| A placement is greyed out or missing | The objective and conversion location combination does not allow it. Facebook Business Explore is unavailable with Calls in Traffic; with Messaging apps or Facebook Page in Engagement; with Maximise value of conversions in App promotion; and with Facebook donations or Calls in Sales. The Facebook right column is unavailable with Messaging apps in Engagement. Facebook Reels is unavailable with Messaging apps, On your ad or Facebook Page in Engagement [M] | Change the conversion location or objective, or accept that the placement is not available. The help article for error code 1487569 is the placement and format troubleshooting guide [M] |
| A Paid for by disclaimer ad never reaches a placement | Placement is on the unsupported list (see 2.12) [M] | Use supported placements; expect no delivery on the others [M] |
| Ads appeared on a publisher you did not want | The list was created but not uploaded or not applied; or it was applied to a different ad account [M] | Upload then apply; apply in the Centre so it applies automatically [M] |
| Ads appeared on a preloaded phone-maker app | OEM apps cannot be listed by URL [M] | Create any publisher block list: OEM apps are then blocked automatically [M] |
| Ads appeared on Audience Network testing or low-volume apps | No publisher block list exists, so they are not blocked by default [M] | Create and apply a list [M] |
| A limit warning appears when applying lists | The lists exceed Meta's block list limits [M] | Remove lists or URLs, move campaign-specific URLs to account level, split files over 10,000 lines [M] |
| Budget is not spending | Heavy restrictions reduce the places ads can serve [M]; too many blocked URLs limit auction options [M] | Relax filters or shorten block lists [I] |
| Delivery report is empty or Download reports is greyed out | No delivery information is available yet, or the data lags 3-5 days; older than 30 days is unavailable [M] | Wait, then download weekly [M] |
| Report impressions do not match Ads Manager | Delivery reports include Advantage+ app campaign impressions; they are also approximate [M] | Compare knowing this difference [M] |
| Cannot tell which creative ran where | Delivery reports show placements, not creative versions [M] | Use Ads Manager breakdowns at the ad level [I] |
| Publisher list API returns error 2349025 | The start_date is not earlier than the end_date [M] | Set start_date before end_date, in YYYY-MM-DD [M] |
| An ad appeared next to unsuitable content despite your settings | Upstream label changes, machine learning or human rater error, or adjacency [M] | Adjust filters or block lists; report through the Help Centre form [M] |

Sources: F573–F580, F557, F558, F443–F445, F452–F456, F465, F466, F495, F496, F499, F514, F515, F534, F535, F581, F529, F585, F609, F629, F631, F448

#### About errors in brand safety delivery
The help pages say a bad delivery can come from upstream label changes, machine learning or human rater error, or adjacency. [M] Content is classified by automated and/or human review, and Meta prioritises re-review by impression weighting, so content with more views is more likely to be flagged for re-review. [M] Meta states that it will update its brand safety disclosure if the error rate exceeds 1%, and that its error rate should be the dominant measurement. [M] To estimate the error rate, Meta samples ad impressions each day: 3,500 for Facebook Feed and 3,000 for Instagram Feed, with 2,400 daily samples chosen to give 95% confidence that the true error rate is within plus or minus 0.25%. [M] Content uploaded to Facebook and Instagram is not necessarily monetisable, and Do Not Monetise content is fully demonetised so ads do not appear next to it. [M]

Sources: F581–F584, F652–F659, F655, F656, F660, F661, F627, F628

## 3. Practitioner evidence

#### Placements and objectives (sections 2.1 and 2.2)
Two practitioner sources are thin: one agency case study reports the share of impressions by placement and one placement's engagement rate; one trade-blog article on lead-ads quality gives mixed benchmarks and opinions that concern objectives more than placements.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Strike Social agency case study; period not stated | Instream Video placements achieved a 28.35% engagement rate. Stories and Video Feed ads contributed 12% and 15% of impressions respectively | One global electronics brand; Australian consumers; Meta video campaign | Meta's pages do not publish placement-level engagement benchmarks. The Video Feed placement it mentions was deprecated on 8 October 2025, so the 15% share cannot be reproduced today |
| Leadgen Economy article (lead-generation trade blog), 26 April 2026 | In Traffic-objective campaigns across April 2024 to June 2025, click-through rate rose from 1.57% to 1.71% and cost per click fell 6.7% to $0.70 | Survey or benchmark; source panel not fully specified | Meta publishes no such benchmark; this is outside the official rules. By arithmetic [I], the earlier CPC was about $0.70 / (1 - 0.067) = $0.75 |
| Same article | Author states the lead-objective optimiser trains on a 7-day click attribution window regardless of the reporting window | Opinion, no test described | Not covered by Meta's pages found here; treat as unverified |
| Same article | Author says manual Sales-objective campaigns beat Advantage+ on cost per qualified opportunity by 18-35% | Agency claim; no sample or period | Meta says Advantage+ placements improve CPA on average by 11.7%; this is a different comparison (Advantage+ campaigns, not placements), so the two do not directly conflict |
| Same article | Author expects qualified-lead cost to be 25-40% below the lead-objective baseline by day 35 of a switch; recommends keeping lead-objective top-of-funnel campaigns at 20-30% of spend (B2B, 60-day switch) | Expectation, not a measured result | No official counterpart |
| Same article | Illustration: with a 22-28% qualification rate a $40 raw form fill becomes a $145-$180 qualified lead; a $58 raw lead at 55-65% qualification under a traffic-objective plus CRM-CAPI hybrid becomes $90-$105 | Illustrative calculation, lead generation | Plain arithmetic: $40 / 0.28 = $143 and $40 / 0.22 = $182 [I]; the author's figures are close to this |
Sources: F106, F371, F134–F140, F26.

#### Lead ad cost benchmarks (practitioner evidence)
Everything below comes from one practitioner blog about lead generation, which relays a panel (a benchmark collected by WordStream LocaliQ, reported through PPC.land) and the author's own opinions. None of it is Meta data. Figures marked as opinion are the author's expectation, not a measured result.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Panel from WordStream LocaliQ via PPC.land, as relayed in an April 2026 blog [P] | Cost per lead (CPL) for lead-objective campaigns rose 20.94%, from $22.87 to $27.66 [P]. Check: 27.66 − 22.87 = 4.79, and 4.79 / 22.87 = 20.9% [I] | More than 1,000 lead-objective campaigns, April 2024 to June 2025 | No platform page gives CPL benchmarks |
| Same panel [P] | 9 of 15 tracked industries (60%) saw CPL rise [P] | April 2024 to June 2025 | Not covered by platform pages |
| Same panel [P] | Highest 2025 CPL: dentists and dental services at $76.71; health and fitness $52.98; beauty and personal care $51.42 [P] | By vertical, 2025 | Not covered |
| Same panel [P] | Form-completion rate fell from 8.67% to 7.72%, an 11% relative decline [P]. Check: 0.95 / 8.67 = 11.0% [I] | April 2024 to June 2025 | Not covered |
| Visible Factors 2026 benchmark synthesis, as cited by the blog author [P] | Lead-objective cost per click was $1.92, nearly three times the traffic-objective figure [P] | No period or sample given | Not covered |
| Blog author's estimate [P] | At a 42% qualification rate, a $27.66 lead costs $65.86 per qualified lead [P]. Check: 27.66 / 0.42 = 65.86 [I] | 42% is an operator-reported cross-vertical estimate, not a test | Arithmetic only |
| Author, citing operators (no sample) [P] | Operators who excluded Audience Network and Reels mid-roll placements often saw CPL rise a further 15-25% [P] | Operator observation | Relevant to the choice between Advantage+ and manual placements: it suggests narrowing placements can raise CPL, but the platform's pages only say fewer options can mean less efficient delivery |
| Author, citing Smarketing Cloud and operator data [P] | 25-40% of pre-filled lead-form respondents did not recognise the brand at first sales contact [P] | No sample given | Not covered |
| Author's opinion [P] | Raw CPL expected to rise 30-50% in the first 14 days after switching from lead to traffic objective; operators accept a 45% higher raw CPL for a 60-70% reduction in cost per customer [P] | Expectation, not measured; no sample | Not covered |
| Author, citing agency data [P] | Qualification rates 50-70% for landing-page leads versus 22-35% for native lead forms in considered-purchase categories [P] | No sample or period | Not covered |
| Author, citing operators [P] | CRM-to-CAPI loops (feeding customer-system outcomes back to Meta through its Conversions API) reportedly give 15-30% lower effective CPL on qualified pipeline [P] | Operator-reported, no sample | Platform pages cover the Conversions API itself in other modules |
| Marketing Brew, April 2026, cited by the author [P] | Some unnamed agencies run 60-70% of Meta spend through Advantage+ [P] | Trade press, no sample | Describes how common Advantage+ placements and campaigns are, not their results |
| Meta claim reported by PPC.land [P] | Up to 32% lower CPA for advertisers who fully consolidate campaigns into Advantage+; the author calls this misleading for lead generation [P] | General platform claim, not lead-specific | A platform statement relayed second-hand |
| Author's decision rule (agency practice to Q1 2026) [P] | Use Advantage+ Leads only when CRM-CAPI fires 4+ event types at volume, the brand accepts AI-generated creative, and the account has 90+ days of clean closed-won data; operators with positive results had 40-50+ closed-won events a month; test 20-30% of budget in days 46-60 and compare cost per closed-won customer over 21 days [P] | Opinion with no sample | Not covered |

Agency case study (one global electronics brand, Australian consumers, Meta video campaign, period not stated): 71% of impressions came from Facebook Feed, and the agency says targeting Parenting and Shopping audiences drove stronger engagement [P]. This is a single account and an agency claim.

Sources: F562–F572, F568, F569, F695, F696, F697, F698, F704, F705, F706, F707, F710, F711, F720, F702

## 4. Field hypotheses (untested)

#### Audience Network (sections 2.1, 2.5)
Video claims (opinion or account data from creators; not advice):
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "How to Turn Off Audience Network in Meta Ads" (date not recorded) | Small or local advertisers with tight budgets should exclude Audience Network to avoid wasting money on low-quality placements | Run two identical ad sets, one with Audience Network and one without, with the same budget; compare cost per result and the quality of results after the same period using the placement breakdown | Not a platform statement; Meta recommends Advantage+ placements |
| Same video | Marketplace and the Facebook right column can optionally be excluded if they do not suit the campaign | Same split test per placement | Both are listed placements; exclusion is possible (partly supported) |
| Same video | Excluding Audience Network in account controls applies to the whole account; deselecting in ad set settings applies only to that ad set | Exclude in one place, then check the Placements card counts of excluded placements on a new ad set | Matches the account-controls versus ad set description in the platform pages for account controls |
| Same video | Account controls under advertising settings let you exclude Audience Network display banners and rewarded videos | Open advertising settings and check the listed options | Partly supported; the platform page lists Excluded placements under account controls |
| Video "Should Meta Advertisers Ever Use the Audience Network Placement?" (date not recorded) | Audience Network can produce low-quality, accidental and fraudulent clicks in traffic campaigns | Compare click quality (bounce, conversions) by placement in a placement breakdown | No official statement found; the AI assistant table below says Audience Network filters bots, which is also unverified |
| Same video | Keep Advantage+ placements enabled for conversion campaigns unless major issues appear | Hold Advantage+ as the control and exclude only after a measured problem | Consistent with Meta's recommendation of Advantage+ placements |
| Spanish-language video on Audience Network and campaigns in 2026 (date not recorded) | In mobile games Audience Network can inflate click-through rate up to 13.12% through forced reward clicks | Compare CTR with post-click conversion rate by placement; a high CTR with no downstream result is the pattern claimed | No official statement. Rewarded video exists as a format (a video watched for a reward) |
| Same video | Placement controls let you manually deselect third-party partner apps; disabling partner app placements requires deselecting the option that allows limited spend on excluded placements | Untick both, then check delivery by placement after a day | Consistent with the limited-spend checkbox documented by Meta (up to 5% of spend) |
| Video on Audience Network naming (date not recorded) | Audience Network is the name for third-party websites and apps where Meta ads run | None needed | Consistent with Meta's description |
Sources: F108–F115, F199–F201.

AI assistant answers (Meta AI in Ads Manager; answers recorded without a date). These are claims to check against the interface, not rules:
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Meta AI assistant | For Sales, Leads and App promotion, Advantage+ placements are required and the manual placement selector is removed from the ad set; Audience Network cannot be unchecked at ad set level for these objectives | Create a Sales campaign and look for the manual placements option | Not stated as a requirement on the pages found; the only related official note is that the limited-spend parameter works with Sales and Leads |
| Same | The way to exclude Audience Network then is the account-level Audience and placement controls | Exclude in account controls, then create a new Sales ad set and check the excluded placement counts | Consistent with the account controls on the Placements card |
| Same | Full manual control needs an objective that supports manual placements, such as Awareness, Traffic or Engagement | Create each objective and check the placement options | Consistent with objective-dependent options |
| Same | Audience Network supports image, video, carousel, playable and collection formats, depending on placement | Open the format list for each placement | Official documentation lists image, video, link, carousel and Advantage+ catalog ads; playable and collection are not in it |
| Same | Native, interstitial and rewarded video on Audience Network support all six goals | Create each objective and check | Official pages say rewarded video supports only carousel video ads in some objectives |
| Same | Native, banner and interstitial ads must be a single video, 9:16 to 16:9, 0-120 seconds, skippable at 3 or 6 seconds; rewarded video must be a single video, 9:16 to 16:9, 3-60 seconds, not skippable | Upload test videos at the boundaries and read the validation messages | Specs not confirmed by official pages found; the rewarded video spec conflicts with the official statement that rewarded video supports only carousel video ads in some objectives |
| Same | Apps must be approved before they can show an ad and follow policies; Audience Network filters bots and fake activity using the IAB list, blocks blank user-agents and caps activity per person per hour (cap not stated); impressions count only when the ad is first on screen, with viewability checks; supports third-party verification | Ask a verification vendor which checks they apply | Official pages describe review steps and labelling but not these filters |
| Same | Brand safety tools limit where ads appear but do not fully remove Audience Network as a placement | Exclude Audience Network and check delivery by placement | Official pages describe exclusion through placements, not through brand safety tools |
| Same | If people refuse Facebook's cookies across other sites and apps (European region, including UK), Meta will not serve targeted Audience Network ads to them, which may reduce performance | Compare Audience Network delivery by country | No official statement found here |
| Same | Facebook Right Column and Business Explore may be unavailable when the conversion location is messaging apps or calls; Instagram search results is available only when placements are chosen at the boost level; Advantage+ placements include Audience Network when it helps the goal | Change the conversion location and read the placement list | Instagram search results ad set level: consistent with the official statement |
| Same | Not every placement works with every objective; the flexible ad format is available only for Traffic, Engagement, Sales or App promotion | See 2.2 | Both-scope: the help page lists the same four goals, the API document supports only sales and app promotion |
| Same | The opportunity score is an account-level 0 to 100 score; recommendations are sorted by points; changes to targeting, creative, placement, optimisation event or a budget rise of over about 20% restart learning, while small edits or measurement fixes usually do not | Change one setting and watch the learning status | Not in the pages found; the 20 percent figure is the assistant's wording |
| Same | Value rules can change bids by up to 1,000% (increase) or 90% (decrease) for audience or conversion location, and up to 300% / 50% for placements (direction unclear in the source) | Create a rule and try values beyond the limits | Not stated in the pages found |
Sources: F92–F105, F132, F133, F192–F198, F297, F298, F104.

#### Publisher lists, block lists and brand safety controls (sections 2.6 to 2.9)
Video claims:
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "Facebook Ads Block Lists" (date not recorded) | The publisher lists download as a zip file holding 5 Excel files, one per placement type | Download and count | Meta says the button downloads the full list for all placements or one placement; the zip format is not stated |
| Same | Partner publisher lists in Ads Manager showed 743,000 in-stream placements and 977,000 reels placements; the downloaded Facebook reels list contained 977,695 placement lines | Download the lists today and count rows | Meta says the list is updated daily, so counts change; no official counts found |
| Same | The lists can be filtered by placement type, follower count, verified status, language and date added | Open the filters | Meta describes filters for verified status and follower count; language and date added are not in Meta's pages found |
| Same | Brand safety and suitability controls are under All Tools or Manage Business in Ads Manager | Look in Ads Manager | Meta says the Centre is reached from Meta Business Suite |
| Same | Blocking more placements limits reach, so advertisers balance safety against reach | Add a large block list to an ad set and compare reach | Consistent with Meta's statement that controls can lower reach and raise costs |
| Same | Block lists are applied at the ad set level under Brand Safety and Suitability in Ads Manager | Find the setting | Meta says Placements, then Show more options, and also recommends the Centre for account-wide use |
| Same | Block lists apply to Audience Network, Facebook in-stream videos, Facebook reels, Instagram reels and Instagram profile feeds | Check the placement list in the Centre | Meta's list differs: in-stream reels, Facebook profile feed, Audience Network, Ads on Facebook Reels, Instagram profile feed |
Sources: F107, F250, F251, F299–F301, F372, F373.

AI assistant answers:
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Meta AI assistant | Partner-publisher lists are updated daily, shown by placement, downloadable; viewing needs a business portfolio | Open the Centre | Same as the platform's pages |
| Same | Content-type exclusions filter live videos and non-partner content; topic exclusions stop Facebook in-stream reels and Ads on Facebook Reels appearing in on-demand videos about chosen topics | Open the controls | Same direction as the pages found |
| Same | Meta works with 3 certified brand suitability measurement partners that report via a passback API | Count the partners the Centre lists | Meta's pages name four partners across dates (Zefr, DoubleVerify, Integral Ad Science, Adloox); the assistant's count differs |
| Same | Publisher block lists are created in the Centre and applied in Ads Manager; brand safety controls are managed in the Centre or at ad set level | Follow the steps | Consistent |
| Same | The inventory filter can be set separately for feed ads, in-content ads and Audience Network, and at business, ad account or ad set level; default is Expanded; Limited lowers reach most | Open the filter | Same as the pages found |
| Same | Over 99% of content next to ads in Feed and Reels on Facebook and Instagram is brand safe per partners; Facebook Feed and Reels feed reports cover the top 100 posts over 15 days; in-stream reels reports show content type and creator status | Open reports | Same as the pages found |
Sources: F245–F249, F295, F296, F246, F365–F370, F427–F430, F367.

#### Block list file format and application (video claims)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video "Facebook Ads Block Lists" (undated), as quoted through a notebook tool | Block lists stop ads on placements judged unsuitable for a brand or campaign [S] | Compare the Centre's description with your own list's effect in a delivery report | Matches the help pages [S] |
| Same video | A list file is .txt or CSV and lists Facebook Pages, Instagram profiles, website domains or app store URLs [S] | Upload a test file containing one of each item type and see which are accepted | Help pages confirm .csv/.txt and URLs; they do not list all four item types, so the item types are unverified [S] |
| Same video | Each item is on its own line and there are no headers [S] | Upload with and without a header row and compare accepted counts | Help pages say URLs go in column A; they do not mention headers [S] |
| Same video | Uploading creates an unapplied placeholder that must be applied explicitly to accounts or ad sets [S] | Upload, then check delivery without applying | Matches the rule that a list must be applied before it works [S] |
| Same video | Lists can be applied to all ad accounts or selected accounts within a business [S] | Check the Apply or remove options | Matches the help pages [S] |

Sources: F504–F508

#### Block lists (Meta AI assistant answers)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Meta AI assistant, in-content ads question | Content block lists stop ads near unsuitable content and need a Meta business partner [A] | Ask a partner for a list and look in the Centre | Matches the help pages [A] |
| Same answer | In-content ads can be controlled with an inventory filter, content block lists, topic exclusions and content-type exclusions [A] | Check each control exists in your account | Consistent with the controls listed in the help pages [A] |

Sources: F502, F503

#### Delivery reports (video claim and AI assistant answers)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video "Facebook Ads Block Lists" (undated) | Delivery reports show only publisher placements where an account's ads have already served [S] | Create a new account and see whether any publishers appear before delivery | Consistent with the reports being delivery records, not forecasts [S] |
| Meta AI assistant | Reports show where ads appeared with impressions and can update block lists [A] | Compare the report to a block list update | Matches the help pages [A] |
| Meta AI assistant | Reports lag 3-5 days, are kept up to 30 days unless downloaded weekly, and can be filtered by business portfolio, ad account or boost [A] | Check the filters in your Centre | Lag and 30 days match; the "boost" filter is not stated in the help pages found [A] |
| Meta AI assistant | Download is in Ads Manager via View chart, then Platform, then Download reports [A] | Follow the path | Matches the help pages [A] |

Sources: F538, F539, F540, F542

## 5. What is not known

- The list of objectives allowed for carousel ads on Audience Network, and which objectives support Threads ads, are not in the pages found.
- No page found maps the Audience Network API objective names (LINK_CLICKS, CONVERSIONS and others) to the current objective names, and no page found gives the exact wording of errors for an invalid placement and objective combination.
- Which objectives require Advantage+ placements is described only by an AI assistant; no help page found states it.
- The four categories of topic exclusions are not named in the pages found.
- Meta publishes no percentage for how much reach is lost or how much cost rises at the Moderate and Limited filter levels.
- The pages differ in wording on the levels at which brand suitability controls apply (whole account or campaigns, versus business, ad account and ad set) and on which type of block list goes with which ad type.
- The partner-publisher lists are described as updated "daily" on some pages and "regularly" on another.
- The full list of languages for the Feed inventory filter is given only as alphabetical ranges.
- No page found defines the formula for BSER or what the GARM framework contains beyond its risk levels.
- The Audience Network rewarded video specifications given by an AI assistant (single video, 3-60 seconds, not skippable) are not confirmed by official pages.
- The number of certified verification partners: an AI assistant says 3, the pages name four (Zefr, DoubleVerify, Integral Ad Science, Adloox).
- Placement-level benchmarks for Threads ads, Audience Network and other placements are not published by Meta.
- The numeric block list limit that triggers the limit warning is not published beyond the 10,000-line file limit.
- The number of publisher block lists that can exist or be applied together is not published on any page found.
- A Meta page states that to block a publisher on certain placements, the list should include all its Facebook Page URLs, Instagram account URLs and any app store URLs [M] ([source](https://www.facebook.com/business/help/1314478651899918)); whether the file may contain domains, and whether headers are rejected, rests only on a creator video.
- Ads Manager does not show which lists are applied; only the Centre does, and the help pages say "at this time", so this may change.
- Which placements are covered by publisher impressions and which are not is not listed on any page found ("several placements").
- Delivery reports do not show creative versions; no page found says how to find that elsewhere.
- Whether a "boost" filter exists in delivery reports rests only on an AI assistant answer.
- Country-by-country disclaimer rules are not set out on the page found; the page says only that rules differ by country.
- Which authorisation steps precede a disclaimer is covered in module 13.
- No platform page found gives placement-level benchmark data or lead ad cost benchmarks; all numbers above are practitioner figures and several come with no sample.
- The 42% qualification rate and other operator-reported figures have no stated sample or period.
- No page found says how the 2,400 daily samples relate to the 3,500 (Facebook Feed) and 3,000 (Instagram Feed) samples.
- The full list of objective and placement combinations that trigger error 1487569 is only partly listed on the page; the table above lists the combinations stated.
- No page found says how long a newly uploaded block list takes to start affecting delivery after it is applied.

## 6. Check yourself

1. At which advertising level are placements chosen, and what follows from that if you want one video in Reels and a different image in Feed?
   **Answer:** Placements are set per ad set, and every ad inside the ad set shares them. The video and the image must therefore sit in two different ad sets.
2. Why does Meta recommend Advantage+ placements, and what caution applies to the 11.7% CPA improvement it reports?
   **Answer:** More allowed places give the delivery system more chances to find a cheap result for the same budget, and restricting placements can limit delivery and raise cost. The 11.7% is an average that Meta reports, not a promise for one account, and the page does not say what it was compared with.
3. You excluded Messenger Stories from an ad set but still see spend there. What is the likely cause?
   **Answer:** The "Allow limited spending to excluded placements" checkbox lets the system aim to spend up to 5% of budget on excluded placements when that may improve performance. Untick it for zero spend.
4. Can you run an ad on Audience Network only? How do you turn Audience Network on in the API?
   **Answer:** No. It must be used with another publisher platform such as Facebook. Delivery is switched on by including audience_network in publisher_platforms in the ad set targeting.
5. What is the difference between the inventory filter and a block list?
   **Answer:** The inventory filter sets how sensitive the surrounding content may be (Expanded, Moderate, Limited) and does not block publishers. A block list stops ads from appearing with named publishers or content.
6. Under which filter level can an ad run next to moderate-severity content, and under which can it not?
   **Answer:** Moderate-severity content receives ads from advertisers using Expanded or Moderate, so not from Limited. Severe content receives ads from Expanded only.
7. Why can a stricter filter or a long block list make a campaign spend less or cost more?
   **Answer:** Each setting removes places from the pool the ad can win, so the delivery system has fewer chances and the auction less supply. Meta says reach can fall and costs can rise, and heavy restrictions can make it harder to spend the whole budget.
8. You built a publisher block list file but ads still reach a blocked publisher. Name two likely causes.
   **Answer:** The list was created but not uploaded or not applied, or it was applied to a different ad account. A list does nothing until it is created, uploaded and applied. Applying it in the Centre makes it apply automatically to every ad in the account.
9. Why is a delivery report a poor tool for judging a campaign that began yesterday, and how do you work around its 30-day limit?
   **Answer:** The data lags by about 3 to 5 days, so a new campaign looks empty or incomplete. Reports are available for up to 30 days only, so the advice is to download weekly and build a longer range yourself.
10. Where can topic exclusions be set, and who can set them?
    **Answer:** Only at ad account level, never on a campaign or ad set, and only by someone with full control of the business portfolio. They apply to all existing and future campaigns in the account.

## 7. Connects to

- [00 — Foundations](00-foundations.md): the three advertising levels and the meaning of placement and impression carry over.
- [01 — The system model](01-system-model.md): the auction and delivery logic explains why fewer allowed places can mean higher cost.
- [03 — Campaign structure](03-campaign-structure.md): objectives, budgets and Advantage+ decide which placements are on offer.
- [06 — Creative](06-creative.md): placement asset customisation links the right creative to each placement.
- [11 — Diagnostics](11-diagnostics.md): unexpected delivery, missing placements and unspent budget are checked here first.
- [13 — Policy, privacy and account health](13-policy-privacy.md): the rules on social issue, election and political ads, and who may run them, sit there.
- [20 — Awareness and reach](20-awareness-reach.md): reach is what stricter placement and safety settings put at risk.
- [21 — Traffic and engagement](21-traffic-engagement.md): objective choice decides which placements and formats are available.
- [23 — Creators and branded content](23-creators-branded-content.md): partner and non-partner publishers and creator content tie into the same controls.
- [24 — Reporting and brand measurement](24-reporting-brand-measurement.md): placement breakdowns and delivery reports feed reporting and verification.
