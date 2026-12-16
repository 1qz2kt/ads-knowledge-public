# 06 — Creative and assets

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (13 statements that said something was not known corrected from platform pages) · Corrected on: 2026-12-16 (three sub-sections moved; see section 8)

**Where this sits:** This module covers what you hand to Google Ads for people to see: the text, images, videos and extra links. The earlier modules explain how the auction and bidding decide whether an ad shows. This one is about the material that ad is made from.
**Read first:** [01 — Auction and delivery](01-system-model.md), [03 — Campaign types and structure](03-campaign-structure.md)
**After this you can:**
- Build a responsive search ad with headlines, descriptions and pins that meet the length and count rules.
- Read an Ad Strength rating and decide which asset to add next, without treating the rating as a result.
- Supply image, logo and video assets in the right shapes and sizes for Performance Max, Display and Demand Gen.
- Choose which automatic and AI-generated text and assets to allow, and check them before and after they serve.
- Switch text customization and Final URL expansion on or off, and know what else changes when you do.

## 1. The idea in plain words

Imagine you run a small shop and you want to put up a sign. In the old days you wrote one sign, finished and fixed, and put it in the window. Google Ads mostly no longer works like that. Instead you hand over a box of pieces: several short headlines, a few longer lines of description, some pictures in different shapes, a logo, perhaps a video, and a handful of extra links. Google then builds the ads people actually see, choosing a different mix for each search, each device and each viewer.

That changes your job. You are no longer polishing one perfect ad. You are making a good, varied box of pieces, and keeping an eye on which pieces help. If every headline says the same thing, the system has nothing to choose between. If you give it only one picture shape, some places on the page cannot be filled well. If you leave a gap, Google may fill it for you, with text it writes from your website or a video it builds from your photos, and that is where you need to stay alert.

The order of work follows from this. First you learn the pieces and their limits: how long a headline may be, what shapes of image each campaign type wants, which extra links can show beside an ad. Then you learn the rating Google shows you, Ad Strength, which is a quick check of how complete and varied your box is. Next come the shapes and rules for pictures and video, and the differences between campaign types, since a limit that is right for one can be wrong for another. Last come the automatic helpers: AI that writes extra text, tools that generate images, and a setting that can send a click to a different page on your site.

Why should a beginner care? Because most rejected uploads, "my asset does not show" puzzles and surprise ad wording come from the same few causes: a limit that was missed, a more specific setting that quietly took over, or an automatic feature nobody checked. This module gives you the numbers and the checks so that you build the box once, correctly, and know where to look when something looks wrong.

### Key terms used in this module

- [**asset**](14-glossary.md#asset): one building block of an ad, such as a headline, description, link, call button, image, video or piece of location information; Google assembles the ads people see from the assets you supply. [M]
- [**headline**](14-glossary.md#headline): a short line of ad text shown in large type, up to 30 characters in a responsive search ad. [M]
- [**description**](14-glossary.md#description): a longer supporting line of ad text, up to 90 characters in a responsive search ad. [M]
- [**responsive search ad**](14-glossary.md#responsive-search-ad): a Search ad built from lists of headlines and descriptions, which Google Ads tests in combination to learn which perform best. [M]
- [**pinning**](14-glossary.md#pinning): fixing a headline or description to a chosen position so it always appears there and blocks other text from that position. [M]
- [**Ad Strength**](14-glossary.md#ad-strength): a rating of how complete and varied an ad's assets are, on five levels from Incomplete to Excellent; it is a checklist of inputs, not a measurement of results. [M]
- [**Ad Rank**](14-glossary.md#ad-rank): the score the auction uses to decide whether and where an ad shows; additional assets show only after an ad reaches a minimum Ad Rank. [M]
- [**sitelink**](14-glossary.md#sitelink): an extra link with its own short text, shown under the ad and pointing to a specific page of your site. [M]
- [**callout**](14-glossary.md#callout): a short text phrase that highlights something about the business. [I]
- [**structured snippet**](14-glossary.md#structured-snippet): a list of values, such as types or services, shown under a heading. [I]
- [**aspect ratio**](14-glossary.md#aspect-ratio): the width-to-height shape of an image or video; 1.91:1 and 16:9 are wider than tall, 1:1 is square, 4:5 and 9:16 are taller than wide. [M]
- [**responsive display ad**](14-glossary.md#responsive-display-ad): an ad you do not lay out yourself; you supply images, logo, headlines, a long headline, descriptions and a business name, and Google assembles them to fit the space available. [M]
- [**asset group**](14-glossary.md#asset-group): in Performance Max, a set of text, image, logo and video assets built around one theme or audience, which Google combines into ads for each surface. [M]
- [**Smart Bidding**](14-glossary.md#smart-bidding): the bidding strategies that use machine learning to set a bid for every auction, using signals such as device and location at that moment. [M]
- [**in-stream ad**](14-glossary.md#in-stream-ad): a video that plays before, during or after other YouTube videos, skippable after 5 seconds in the skippable format. [M]
- [**in-feed video ad**](14-glossary.md#in-feed-video-ad): a thumbnail with a headline and up to 2 lines of text, shown where people browse for videos rather than inside a video. [M]
- [**bumper ad**](14-glossary.md#bumper-ad): a very short in-stream video that cannot be skipped. [M]
- [**YouTube Shorts**](14-glossary.md#youtube-shorts): YouTube's vertical short-video feed, where ads can be up to 60 seconds, with vertical 9:16 recommended. [M]
- [**Masthead**](14-glossary.md#masthead): the large premium placement at the top of the YouTube Home feed, bought by CPM or CPH, sometimes through a Google sales representative. [M]
- [**engagement**](14-glossary.md#engagement): a viewer action on a video ad, such as watching at least 10 seconds (thresholds differ by format); the whole ad if it is shorter than 10 seconds. [M]
- [**view**](14-glossary.md#view): a stricter, longer watch than an engagement, used by view-based pricing and metrics, for example 30 seconds in-stream or a click to the website. [M]
- [**companion banner**](14-glossary.md#companion-banner): a small image shown beside a video ad, on desktop computers only. [M]
- [**generative AI**](14-glossary.md#generative-ai): software that produces new text, images or video from inputs such as your landing page, existing assets, product photos or a prompt, instead of only choosing among things you already wrote. [M]
- [**creative enhancement**](14-glossary.md#creative-enhancement): an automatic change to an asset you supplied, such as resizing or shortening a video, adding motion to an image or re-laying-out an image; generation makes new material, enhancement reshapes yours. [I]
- [**text customization**](14-glossary.md#text-customization): a setting that lets Google AI write extra headlines and descriptions from your domain, landing pages, existing ads, keywords and assets; formerly called automatically created assets. [M]
- [**final URL expansion**](14-glossary.md#final-url-expansion): a setting that lets Google send the click to a different page on your domain that it judges more relevant, and generate matching headlines and descriptions. [M]

## 2. Mechanics

### 2.1 Assets: types and use

#### What an asset is
An [**asset**](14-glossary.md#asset) is one building block of an ad: a headline, a description, a link, a call button, an image, a video or a piece of location information. [M] Google Ads does not always show you one finished ad that you wrote by hand. In asset-based formats you supply the pieces, and the system assembles the ads people actually see. [M] You can upload several assets of each type, for example several headlines, logos, videos and images. [M]

Why the platform works this way: the same set of pieces can be combined differently for each search, each device and each viewer, so one upload can produce many different ads. The rest of this module explains the pieces one type at a time. [I]

Sources: F209, F357, F362

#### Where assets are attached: levels and associations
An asset can be attached ("associated") to the whole account, to a campaign, or to an ad group. [M] The **Associations** view in Google Ads lists these links. It supports the creative assets and these upgraded asset types: App, Call, Callout, Dynamic image, Image, Lead form, Price, Sitelink and Structured snippet. [M] One asset can have several associations, so you can create a sitelink once and attach it to several campaigns. [M]

Rules that decide which attached copy serves:

| Situation | What happens |
|---|---|
| App assets exist at several levels | The most specific level is used. [M] |
| Location asset settings differ between campaign and account | The campaign-level setting overrides the account-level one. [M] |
| A campaign-level lead form asset and an account-level lead form asset both exist | The campaign-level one overrides, unless it is disapproved; then the account-level one serves. [M] |
| You remove sitelinks at ad group level | The default returns: campaign-level sitelinks are used. [M] |

Language and location targeting can be set only at the campaign level or the ad group level, not on an individual asset. [M]

Headlines and descriptions for responsive search ads can be set at the ad level or the campaign level. [M]

Common mistake: creating an asset at the account level and forgetting that a more specific level silently takes over. When an asset "does not show", check the levels first. [I]

Sources: F83, F86, F90, F74, F19, F122, F123, F370

#### Asset types and which campaign types use them
No single page lists every asset type by campaign type, so the table below only states what the help pages say. Text limits for each campaign type are in the last table of this section.

| Asset family | What the help pages say |
|---|---|
| Headlines and descriptions | Required for responsive search ads. [M] Also used in Performance Max asset groups, Demand Gen, App campaigns and other formats (limits below). [M] |
| Images, logos, videos | Part of asset groups and Demand Gen. Demand Gen asset types are Headline, Description, Image, Video and Logo. [M] |
| Sitelink, callout, structured snippet, price | Extension-style assets, covered in section 2.4. Sitelinks are optional at account level; 6 or more are recommended and the maximum is 20. [M] |
| Call, message, lead form | Call assets are added to responsive search ads by choosing More Asset Types. [M] Lead form assets are available globally for mobile devices and tablets. [M] When the message button shows, no other asset types such as calls or lead forms appear. [M] |
| App | Needs a mobile app live in Google Play or the Apple App Store, and the Package Name (Android) or App ID (iOS). [M] Available globally for Android and iOS mobile devices, including tablets. [M] Only one app asset can show per text ad. [M] |
| Price | Each service tier needs a description with further guidance on that tier. [M] Headers and descriptions can each be up to 25 characters, and mobile may shorten them. [M] |

Sources: F24, F34, F56, F57, F84, F85, F99, F114, F115, F312, F364, F369

#### Asset-specific details
**Sitelinks.** A [**sitelink**](14-glossary.md#sitelink) is an extra link, with its own text, shown under a Search ad. [M] Sitelinks appear in Search ads at the top and bottom of Google search results. [M] Sitelink descriptions are required to unlock certain ad formats, and Google recommends at least 6 sitelinks with descriptions for high-volume ad groups, asset groups and campaigns. [M] Google Ads can auto-generate sitelink descriptions only if the account has opted into dynamic sitelinks. [M] Section 2.4 covers sitelinks in full.

**App assets.** They are free to add, and you pay only for clicks. [M] A click on an app asset costs the same as a click on the ad headline. [M] App assets can carry custom tracking parameters and start and end dates. [M]

**Lead form assets.** A lead form opens a form inside Google instead of sending the person to a website. To show only the lead form, the lead form asset must be added at campaign or account level. [M] An outside guide agrees that lead forms are applied at account or campaign level only, not to individual ads or ad groups; see the evidence block below. Which campaign types support lead forms is covered under "Lead forms and responsive search ads" in section 2.2.

**Call assets.** Add at least 2 images to a responsive search ad to help call assets perform. [M] When you replace an old call ad, remove it only after the new or modified responsive search ad is approved and performing. [M]

Sources: F34, F305, F306, F307, F309, F87, F88, F89, F75, F74, F234, F233

#### Account-level automated assets
Google can add assets to your ads on its own, without you uploading them. These are **account-level automated assets**. [M] They are found in the Assets section of Google Ads. [M] They appear only when they are predicted to improve text ad performance. [M] Most can show with all ad types, but a few show only on desktop and laptop computers. [M]

Where the controls are: the account-level automated assets report opens from the three-dot "More" icon at the top right of the Assets table. [M] Settings open from the three-dot menu on the right of the Associations table, and advanced settings open from a second three-dot menu. [M] Turning one off requires selecting a reason. [M] To remove one automated asset, open the Edit dropdown beside its name under Assets and choose Remove. [M]

A related feature is **suggested assets**: Google proposes assets for you to review. They are available to all Google Ads advertisers by default, with no opt-in. [M] An asset you reject is not suggested again for the same campaign. [M] For new Google AI asset types that have no optimization control, Google suggests them for review but does not serve them automatically. [M] Suggestions sit in a new tab of the asset reporting table inside a campaign's asset group. [M] In the setup wizard, suggested assets come pre-selected so you can deselect any you do not want, and an Apply All button saves all suggestions for an asset type. [M]

Google's default is to auto-generate assets, and a campaign can launch without assets. [M] Dynamic image assets added by Google AI are reported under Assets, in the Image summary card, filtered by "Added by Google AI". [M]

Decision this drives: if brand safety or legal review matters, check the automated and suggested assets regularly rather than assuming only your uploads serve. [I] The generative tools behind these suggestions are covered in section 2.9.

Sources: F7, F42, F58, F59, F60, F61, F65, F66, F93, F100, F103, F104, F105, F106, F107, F48, F1

#### Cost: assets are free, clicks are not
Adding assets costs nothing. [M] You are charged as usual for clicks on the ad and for certain asset interactions, including clicks on headlines, sitelinks and images. [M] Google Ads charges for no more than 2 clicks per impression on each ad and its assets. [M]

Worked example: your ad is shown once with a sitelink. A person clicks the headline (cost-per-click $1.20) and then returns and clicks the sitelink ($1.20). You pay at most for those 2 clicks, $2.40 [I]. A third click on that same impression would not be charged. [I]

Sources: F101, F102, F108, F109, F110, F368

#### When assets show: Ad Rank, positions and eligibility
Additional assets show with an ad only after the ad reaches a minimum **Ad Rank**, and the assets are counted when Ad Rank is calculated. [M] (Ad Rank is the score the auction uses to order ads; it is defined in the bidding module.) Ads in lower positions generally get fewer assets than ads in higher positions. [M] A combination of assets cannot give an ad more expected click-through rate than a higher ad position can. [M]

Eligibility details:
- An ad asset marked **Eligible** appears only when it is relevant and its ad is also eligible to run. [M]
- The campaign and the assets must be Enabled or Active, not Paused or Disapproved. [M]
- Read-only asset types are not displayed or counted in the interface but may still serve. [M]
- Only active ads and active assets take part in "enhanced flexibility", the feature that lets assets be shared across ads. [M] Sensitive verticals are not eligible for asset sharing. [M]
- Supported assets can be scheduled to show only at specific times of day or in a specific time frame. [M] For the campaign-level asset schedule, a start date of None begins on the current date, and an end date of None continues indefinitely. [M]
- Asset previews exist for almost all standard business categories except adult content. [M]

Google recommends adding 4 or more asset types to an ad. [M] Why: each extra type is another way to qualify for space on the page, but only if the ad ranks high enough to earn that space. [I]

Sources: F4, F7, F14, F15, F16, F91, F111, F112, F116, F117, F118, F119, F120, F121

#### Asset reporting
There are three places to look at asset performance in Search.

1. **Ad-level asset report.** Open the campaign's Ads menu and select View asset details on the ad. [M] The ad must exist first; for responsive search ads, select View asset details at the bottom of the ad. [M]
2. **Campaign-level asset report.** It lets you check assets from all your responsive search ads in one place on the Assets page. [M] For a single Search campaign, pick it from the top Campaigns drop-down. [M] The report is generated only if you have one or more responsive search ads. [M]
3. **Multi-campaign asset report.** Default columns: asset name, used by, asset type, clicks, CTR, impressions, all conversion value and view-through conversions. [M] It can be downloaded as CSV, TSV, PDF or a Google Sheet. [M]

How to read the numbers safely:
- Asset data updates daily, so changes in a multi-campaign report do not appear in real time. [M] Assets of a paused campaign may still appear until the next update. [M]
- Asset-level metrics are counted per served instance, so summed asset figures may not match asset group totals. [M] Total rows exclude duplicate field types, so they may not equal the sum of the rows above. [M]
- Asset-level CTR, CPC, CPA and ROAS are directional indicators only and do not reflect one asset in isolation. [M] The reason is that an asset is always shown together with others. [I]
- For campaigns that use product feeds, performance may be credited to product images rather than to ad-level assets. [M]
- In App campaigns you cannot check individual ads one by one; asset-level performance appears in the Campaigns table, and the report shows which assets perform poorly and should be replaced. [M]
- The Asset coverage table lets you change the date range to see a specific period. [M]
- Asset-level reporting for enhanced videos is available in asset group, campaign asset and Performance Max channel-level reporting. [M]
- Text customization reporting at scale is best reached through campaign-level asset reporting. [M]

Common mistakes: removing an asset in the asset report and then trying to add it back from the same page (you cannot) [M]; and removing a customized text asset without noticing that the removal is permanent, which is why the interface asks for confirmation [M].

Sources: F22, F162, F134, F135, F436, F437, F445, F26, F27, F25, F132, F127, F92, F128, F21, F97, F131, F46, F41, F63, F64, F23, F62

#### Using every asset type, and when to replace assets
Google's guidance across the pages:
- Each asset group should include text, image and video assets. [M] Excellent asset groups include every asset type, including optional ones that improve performance without affecting inventory. [M]
- Add new assets to a paused ad so they get policy approval before a busy period ("primetime"); run an evergreen ad on a lower budget beforehand so the campaign passes its initial learning period; at primetime pause the evergreen ad, raise the budget and unpause the new assets. [M]
- If an asset gets zero impressions for several weeks, consider replacing it. [M]
- Replace low-performing assets with assets similar to the high-performing ones in the asset report. [M]
- Wait 2–3 weeks after editing assets before deciding to replace more. [M]
- Avoid changing high-performing assets while the campaign is learning [M]; removing high-performing assets or audience segments disrupts predictive models [M].

Mechanism: the system needs time and impressions to learn which combinations work, so edits restart some of that learning. Replacing too fast removes the data you would need to judge the replacement. [I]

Sources: F2, F45, F68, F69, F70, F20, F133, F32, F39, F31, F9

#### Text limits by campaign type
Different campaign types accept different text. The values below are those stated by the help pages as of December 2026. Compare them before copying an ad between campaign types.

| Campaign type or format | Headlines | Long headlines | Descriptions |
|---|---|---|---|
| Responsive search ad | 1 to 15, up to 30 characters [M] | Not used | 1 to 4, up to 90 characters [M] |
| Performance Max asset group | 3 to 15, up to 30 characters, 11 or more recommended [M] | 1 to 5, up to 90 characters, 2 or more recommended [M] | 2 to 5, up to 90 characters, 4 or more recommended [M]; up to 4 additional long descriptions, not supported in local formats [M] |
| Demand Gen | 1 to 5, up to 40 characters, 5 recommended [M] | Not stated | 1 to 5, up to 90 characters, 3 recommended [M] |
| Demand Gen single image ad | Up to 5, up to 40 characters; at least 3 unique [M] | Not stated | Up to 5, up to 90 characters; at least 3 unique [M] |
| Responsive display ad | 1 to 5, up to 30 characters [M] | Not stated here | 1 to 5, up to 90 characters [M] |
| App campaign | 1 to 5, up to 30 characters, 5 recommended [M] | Not used | 1 to 5, up to 90 characters, 5 recommended [M] |
| Video action campaign | Up to 30 characters [M] | Up to 90 characters [M] | Up to 90 characters [M]; call-to-action up to 10 characters [M] |
| In-feed video ad (YouTube) | 2 lines of 40 characters [M] | Not used | 2 lines of 35 characters [M] |

Two details apply to all text: in Korean, Japanese or Chinese each character counts as 2 toward the limit [M]; and text asset length limits are the same in every language [M]. Worked example: a Japanese headline of 12 characters counts as 24 and fits the 30-limit; a 16-character one counts as 32 and does not. [I]

Pages disagree in places. For Performance Max, the page "How asset groups work" and "About text assets for Performance Max campaigns" state a minimum of 2 descriptions, while "Best practices for text assets in Performance Max campaigns" lists 3. The table uses 2 as the minimum and reports the discrepancy so you can plan for 3 or more. [M] Because 4 or more is recommended anyway, writing 4 satisfies every page. [I]

Sources: F143, F146, F147, F148, F149, F211, F212, F213, F214, F215, F216, F217, F218, F226, F227, F228, F229, F254, F255, F257, F258, F262, F263, F264, F265, F266, F268, F269, F270, F274, F275, F277, F278, F447

### 2.2 Responsive search ads

#### What a responsive search ad is
A [**responsive search ad**](14-glossary.md#responsive-search-ad) (RSA) is a Search ad you build from lists of [**headlines**](14-glossary.md#headline) and [**descriptions**](14-glossary.md#description). A headline is a short line of ad text shown in large type, up to 30 characters; a description is a longer supporting line of up to 90 characters. [M] You enter several of each, and Google Ads tests combinations over time and learns which perform best. [M] Headlines and descriptions are the required assets. [M]

Why the system works this way: a searcher's words, device and context differ every time, so the platform picks the pieces rather than showing one fixed text. More unique headlines and descriptions give it more chances to match customer searches. [M] Saved RSAs are reviewed for content, formatting and policy compliance before they show. [M]

Practical requirements:
- Every ad group should have at least one RSA. [M]
- An RSA will not serve if its ad group has no keywords. [M]
- Each RSA should have its own unique final URL that is relevant to that ad. [M] (The final URL is the page a click leads to.)
- Google recommends 2 to 4 different ads in an ad group, each with varying text. [M]

Sources: F276, F295, F362, F369, F401, F400, F399, F448, F334, F367

#### Counts, lengths and what shows
| Item | Rule |
|---|---|
| Headline length | Up to 30 characters. [M] |
| Description length | Up to 90 characters. [M] |
| URL path fields | 15 characters each. [M] |
| Headlines per ad | Up to 15. [M] |
| Descriptions per ad | Up to 4. [M] |
| Shown at one time | At most 3 headlines and 2 descriptions, in changing combinations and orders. [M] |

Text customization (generated text, covered below) assets do not count toward the 15-headline and 4-description limit. [M]

The minimums are described differently by different help pages, as of December 2026:
- A specification page lists 1 to 15 headlines and 1 to 4 descriptions. [M]
- One help page says an ad rated Incomplete lacks the minimum of 2 headlines and one description, and another page says text assets require a minimum of 2 headlines and 1 description. [M]
- For mobile app responsive search ads, at least 3 headlines (up to 15) and at least 2 descriptions (up to 4). [M]
- Using location insertion or a countdown requires at least 3 headlines without that feature, or default text. [M]
The pages disagree, and no platform page found says which number the Google Ads interface enforces for a standard Search RSA. Supply at least 3 headlines and 2 descriptions to satisfy every page. [I]

Recommended counts: provide at least 8 to 10 headlines. [M] (For asset groups, a different page recommends 11 or more headlines; see 2.1.) Include at least 5 unique headlines that do not repeat the same or similar phrases, at least 2 that include a keyword, and at least 3 that do not contain your keywords; provide at least 2 unique descriptions. [M]

Width and language details:
- Characters in double-width languages (Korean, Japanese, Chinese) count as 2 toward the limit. [M]
- With most Latin languages, keep the combined character count of the headlines that show together to 33 characters or less to avoid headlines that are too wide. [M]
- Headlines show separated by a vertical pipe, and may display differently depending on the device. [M]
- Advertisers can write up to 15 headline variations, though current formats show only 3 headlines in a single ad. [M]
- Up to two RSA headlines can serve in the sitelink space when predicted to improve performance, from February 20, 2025. [M]

Worked example for length: "Free Shipping on Orders Over $50" is 32 characters (4 + 1 + 8 + 1 + 2 + 1 + 6 + 1 + 4 + 1 + 3, counting spaces) and exceeds 30. "Free Shipping Over $50" is 22 and fits. [I]

Sources: F274, F275, F326, F447, F177, F412, F149, F194, F205, F244, F225, F224, F235, F444, F419, F423, F424, F348, F440, F144, F328, F329, F330, F331, F414

#### Where the unused text goes: link-based assets and campaign-level text
Headlines you leave unused in an ad can still be used. Up to 2 unused headlines in the same ad can serve as link-based assets pointing to the ad's final URL. [M] Unused headlines and descriptions from another RSA in the same ad group can serve as link-based assets pointing to that RSA's final URL. [M]

You can also set campaign-level headlines and descriptions: up to 3 headlines and 2 descriptions applied to all enabled RSAs in the campaign. [M] Rules for them:
- They cannot be edited directly yet. [M]
- Each goes through policy review when created. [M] That review does not change the review status of the RSAs themselves. [M]
- If a pinned campaign-level asset fails policy, other creative and campaign-level assets are used instead. [M]
- A campaign-level asset with the same text as an RSA-level asset in the same campaign shares that asset's performance statistics. [M]

Sources: F178, F179, F371, F372, F176, F180, F17, F181, F182, F18

#### How combinations are chosen and reported
By default, headlines and descriptions can appear in any order. [M] Worked example of what that means: with 15 headlines and 4 descriptions, the number of ordered ways to fill 3 headline slots and 2 description slots is 15 × 14 × 13 × 4 × 3 = 2,730 × 12 = 32,760 [I]. That is the upper bound of different ads one RSA can in principle form; the platform does not say how many it actually tests. [I]

Because an RSA can enter more auctions than a fixed ad, ad-level clickthrough and conversion rates do not show the full performance picture. [M] Google internal data: going from one to two RSAs in an ad group gave a 6.6% average conversion increase at a similar cost per conversion, and going from two to three gave 3.7%. [M]

The **combinations report** shows which assets were shown together. A responsive search ad must exist first. [M] Open it by finding the RSA, clicking View assets details under the ad's name, then the Combinations tab in the top menu. [M] Do not use it to build static copies of RSAs: the copies are not guaranteed to perform the same. [M]

Sources: F425, F443, F339, F167, F168, F162, F164, F6, F163, F447, F412

#### Pinning
[**Pinning**](14-glossary.md#pinning) means fixing a headline or description to a chosen position so it always appears there. A pinned asset always appears in its chosen position and blocks other text from that position. [M]

| Position | Guarantee |
|---|---|
| Headline position 1, headline position 2, description position 1 | Always shows. [M] |
| Headline position 3, description position 2 | Not guaranteed to show. [M] |

Costs of pinning, from the mechanism: pinning headlines and descriptions reduces the number of ad combinations that can be created. [M] Pinning also reduces the text that can match searches, so it is not recommended for most advertisers. [M] If every available position is pinned, unpinned text does not show at all. [M]

Worked example [I]. Starting from the 32,760 ordered combinations above, pin one headline to position 1. The other two headline slots are filled from the 14 remaining headlines: 14 × 13 = 182, times 12 description orderings = 2,184 combinations. That is about 7% of the unpinned figure (2,184 ÷ 32,760 = 6.7%).

Guidance:
- Pin headlines only when a campaign has specific goals that need consistent messaging; for general campaigns do not pin. [M]
- Pin only 1 or 2 essential headlines and leave the rest unpinned. [M]
- Pin 2 or 3 headlines or descriptions to each position to keep flexibility in testing. [M]
- Do not pin several identical or highly similar headlines to the same position: it blocks A/B testing and lowers Ad Strength. [M] ([**Ad Strength**](14-glossary.md#ad-strength) is a rating of how complete and varied your ad text is; section 2.3 covers it.)
- Legally required text that must appear in every ad has to be pinned to headline position 1, headline position 2 or description position 1. [M]
- Pinned RSA assets are not used when URL inclusions or Final URL expansion are on. [M] (Section 2.11 covers URL expansion.)
- Pinning an asset protects it from AI updates in Asset Studio. [M]

Related: an approved disclaimer takes priority over assets pinned to description line 1 in the same campaign, so those pinned assets do not serve; if the disclaimer is removed or disapproved, the pinned description serves again. [M]

Sources: F428, F426, F438, F125, F337, F429, F427, F336, F450, F430, F449, F129, F219, F223, F302, F71, F72, F13, F308, F332

#### Writing guidance from the help pages
- Include text from the keywords that get the most traffic in your ad group. [M] Include at least one keyword in your headlines. [M] Including keywords shows people the ad is relevant to their search. [M]
- Headlines should get most of the testing attention. [M]
- Avoid generic messaging, all caps, click-bait and excessive exclamation points. [M] Each ad must meet editorial standards: no extra spaces, odd capitalization or unclear URLs. [M]
- Any use of trademarks must follow the Google Ads Trademarks policy. [M]
- Google recommends pairing RSAs with Smart Bidding and broad match keywords. [M] (Smart Bidding sets bids automatically per auction; broad match lets keywords match related searches; both are covered in earlier modules.) Use a mix of match types and check the search terms report to add negative keywords. [M]
- Search ads can be shown above, below or within AI Overviews on Search. [M]
- Replace low-performing headlines and descriptions with new ones based on your best performers after reviewing campaign-level asset reporting. [M]
- For new RSAs aim for a Good or Excellent Ad Strength by adding more unique headlines and descriptions. [M]

Common mistake: stacking near-duplicate headlines to hit the count. The pages ask for unique headlines that do not repeat the same phrases, because the system gains nothing from testing near-identical text. [I]

Sources: F324, F431, F248, F327, F297, F415, F73, F351, F335, F353, F338, F325, F165, F328

#### Dynamic text inside RSAs
Three features insert changing text into an RSA. For each, the RSA must still be valid without it.

**Keyword insertion.** It automatically puts one of your keywords into headlines, descriptions or URL paths when it matches a user's search. [M] In the manual method you write {keyword:default text} where the keyword goes. [M] The capitalization of the placeholder sets the capitalization of the inserted keyword; lower case leaves every letter uncapitalized. [M] Default text must be short enough to keep the ad within the character limits. [M] A keyword too long to fit is replaced by the default text. [M] Trademarks restricted under the Trademarks policy are not inserted. [M] Worked example: with a 30-character limit and the keyword "waterproof hiking boots for men" (31 characters), the default text appears instead. [I]

**Location insertion.** It allows 1 location per headline and up to 2 locations per description. [M] Long headlines may leave no room for longer location names, which then fail to insert. [M] To pin a location headline, the ad needs at least 3 headlines. [M] The State level does not work with equivalents in other countries, such as provinces or regions. [M] Target location was replaced by Location Insertion, which works only in RSAs. [M]

**Countdown.** Countdown customizers work in RSAs, text ads and Dynamic Search Ads. [M] The days-before value counts midnights. [M] The Account time zone option counts to the end time in the account's time zone; the Ad viewer's time zone option uses each viewer's own. [M] The countdown language cannot be changed in RSAs; it is detected from the ad's language. [M] Syntax is COUNTDOWN with date-time and daysBefore arguments in braces. [M]

**Ad customizers.** Customizers also pull values from attributes you define. For RSAs you must first create the customizer attributes, even if text-ad customizers exist, and define attribute details before uploading content. [M] They do not support target location, location restriction, device preferences, scheduling, StartTime, EndTime, Daypart, MobilePreferred or a countdown in business data. [M] In upload files, remove the word Target from the targeting column headers. [M] An IF function inserts specific text when a device or audience condition is met, and can insert default text. [M] Display URL path customization works with RSA business data and location customizers but not with RSA countdowns. [M] When using customizers through Search Ads 360, business data must be correctly configured in the linked Google Ads account. [M]

Customizers for expanded text ads: from June 30, 2022 they can no longer be created or edited, and existing ones serve only until May 31, 2024. [M]

Sources: F333, F358, F359, F98, F360, F313, F361, F439, F442, F441, F130, F160, F343, F344, F345, F346, F347, F348, F349, F158, F321, F322, F159, F161, F341, F317, F320, F374, F375, F440

#### Text customization (AI-generated text)
With **text customization** on at the campaign level, Google AI generates extra headlines and descriptions to combine with your own. [M] It takes extractive snippets from landing page titles, descriptions and meta tags. [M] Generated text assets serve only when predicted to perform better than your uploaded text. [M] Given a final landing page URL, Google AI generates a sample of up to 10 example headlines and descriptions for preview. [M] You can check generated content in the ad-level asset report. [M] Keep writing your own text: it serves alongside Google's customized assets. [M] These assets do not count toward your 15-headline and 4-description limit. [M]

Sources: F145, F207, F153, F154, F155, F157, F156, F235

#### Lead forms and responsive search ads
A lead form can open from an RSA. When the conversion goal is only "Submit lead form", the RSA headline opens the form. When other conversion goals are also selected, the headline opens the website and the lead form shows as an asset. [M] In Search campaigns, lead forms can appear on desktop and mobile devices. [M]

Which campaign types work: the platform's pages are not fully consistent. One help page says lead form assets are available only for responsive search ads. [M] Two newer pages, "About lead form assets" and "How to use lead forms in responsive search ads and campaigns", say they work in Search campaigns, opening from RSA headlines, and in Performance Max campaigns. [M] Other pages still list Display campaigns; this is not confirmed. Plan for Search and Performance Max. [I]

Sources: F249, F250, F251, F252

#### Text disclaimers
A **text disclaimer** is text you must show in every ad, such as legal wording. An approved text disclaimer is guaranteed to show in the description line of RSAs. [M] It can have at most 90 characters, and it can be added only after the RSA exists, not during campaign creation. [M] It is available to all advertisers worldwide. [M] If it is disapproved, the RSA keeps serving with other description lines or the pinned description line 1. [M] Text that must appear in every ad requires a Search campaign. [M]

Sources: F236, F237, F238, F239, F240, F373, F124

#### Ad variations (testing RSA text)
An **ad variation** is a built-in test that modifies RSA text across many ads at once. It must use the responsive search ad type. [M] Scope can be the entire account, a specific campaign, or a custom scope. [M] Choose details such as an end date and the percent of traffic that sees the modified ads. [M] Ad variations suit testing one change across multiple campaigns or the whole account; custom experiments suit several changes at smaller scale. [M]

Setup:
1. Create the variation; there are two ways to start one in Google Ads. [M]
2. Choose Responsive search ads as the target ad type, then all campaigns or one campaign. [M]
3. Add filter rules: ads can be matched by headlines, descriptions, display paths and final URLs. [M]
4. Choose the variation type; "Update text" lets you add, remove or pin headlines and descriptions. [M] Find-and-replace rules are case sensitive. [M]
5. Set the Experiment split, the percentage of the campaign budget allocated to the variation. [M] Worked example: a $100 daily budget with a 30% split gives $30 to the variation. [I]
6. It starts automatically on the start date. [M] The original and modified ads are split by assigning cookies to users, so one user may see only one version. [M]

After creating: you can edit only the name, start date and end date; other changes need a new variation. [M] The start date cannot change once started. [M] The end date cannot change once the variation has ended, expired or been applied. [M] A stopped variation can be re-run with Restart in the Actions column; expired variations cannot be re-run, and ones no longer running or removed cannot be edited. [M] You need not apply it until it has finished and the results satisfy you. [M] Applying means replacing the existing ads or creating new ads with the variations. [M] After applying, shown performance covers only the modified ads, and other ads in the campaign may not change. [M]

Sources: F376, F377, F378, F379, F380, F381, F382, F383, F384, F385, F386, F387, F388, F389, F390, F391, F392, F393, F394, F395, F396, F397, F398

#### Search terms insights for RSAs
Search terms insights group the searches that triggered your RSA into categories. They look back over the past 56 days. [M] Categories include search terms not shown in the search terms report for privacy reasons. [M] Terms with lower spend or no identifiable category are grouped as "other". [M] The card reports categories monthly, showing by default conversions and search volume. [M] To find it, open the RSA, click View asset details at the bottom, then View more on the Insights bar above the asset table. [M]

Sources: F169, F170, F171, F172, F173, F174, F175

#### Building an RSA in the Google Ads app or with AI help
In the mobile app, you enter a campaign name, budget and focus; an RSA there requires a final URL, display URL, headlines and descriptions. [M] In eligible accounts a conversational experience can be used when creating Search campaigns, ad groups or RSAs, only in English, French, Spanish or German. [M] A new RSA can have its asset fields pre-filled from the URL of another RSA in the same ad group or campaign. [M] Regenerating from the Asset generation panel clears the chat content. [M] A multi-asset prompt project in Asset Studio generates 9 headlines of up to 30 characters, 9 long headlines of up to 90 characters and 9 descriptions of up to 90 characters. [M] Section 2.9 covers these tools.

Sources: F151, F152, F195, F196, F197, F198, F35, F301

#### Retired and legacy ad types
- **Expanded text ads.** From June 30, 2022, they can no longer be created or edited; existing ones can still be paused, resumed or removed. [M] Business data for them can no longer be uploaded or edited from that date. [M] Google strongly encourages moving to RSAs. [M]
- **Standard text ads.** No longer supported on the Search or Display Network; existing ones may still run. Google recommends removing them and creating RSAs. [M] A text ad had 3 headlines up to 30 characters and 2 descriptions up to 90. [M] They showed above and below Google search results. [M]
- **Dynamic Search Ads upgrade.** After an upgrade, legacy DSAs keep running while the new RSAs are generated and policy reviewed; if the new RSAs fail checks, the legacy DSAs keep serving; once the new RSAs are active, the upgraded DSAs are paused automatically and set to view-only. [M] Active RSAs with static Final URLs and manual sitelinks pointing to an excluded URL still serve unless updated or removed. [M]
- **Smart campaign text ads.** A separate, simplified format with 3 to 15 headlines (under 30 characters each) and 2 to 4 descriptions (under 90). [M] Each ad shows at most 3 headlines and 2 descriptions, which can appear in any order, so each must make sense alone or in combination. [M]

Sources: F402, F403, F340, F241, F291, F292, F293, F243, F245, F247, F220, F221, F222, F230, F404, F405, F406, F408, F409, F418

### 2.3 Ad Strength

#### What Ad Strength is
[**Ad Strength**](14-glossary.md#ad-strength) is a rating that Google Ads shows next to an ad (or, for Performance Max, next to an asset group) to tell you how complete and varied its [**assets**](14-glossary.md#asset) are. An asset is one piece of ad material: a headline, a description, an image, a video, a sitelink and so on. Precisely: the rating scores an ad on the relevance, quality and diversity of its assets and returns a label, and the labels differ slightly by place. During creation and editing the labels are Poor, Average, Good or Excellent, and the label Incomplete appears when the minimum requirements are missing, so the overall scale has five levels: Incomplete, Poor, Average, Good, Excellent [M]. The rating is recalculated whenever you change keywords, assets or account structure, and it moves while you create or edit an ad [M]. After you edit assets, the help pages say to wait a few days for the rating and the asset group status to update [M]. Each campaign type has its own requirements and best practices, so a "Good" in one campaign type is not the same checklist as a "Good" in another [M]. For responsive display ads the rating is described as based on the quantity and diversity of assets [M]. Ad Strength is not available for App pre-registration campaigns [M].

Why the system works this way: the ad systems build many ads by combining your assets, and an asset is shown with an ad only when it, or a combination of assets, is predicted to improve that ad's performance [M]. More assets that are different from each other give the system more combinations to choose from. Ad Strength is a quick count of how much choice you have supplied. It is a checklist of inputs, not a measurement of results.

Sources: F612, F614, F622, F628, F639, F632, F508, F611, F624, F785

#### What the rating is based on
The help pages name these inputs for a responsive search ad ([**RSA**](14-glossary.md#responsive-search-ad), an ad built from several headlines and descriptions that Google mixes and matches):

| Input | What the help pages say | Source type |
|---|---|---|
| Minimum to avoid Incomplete | At least 2 headlines and 1 description; a missing final URL (the web address the ad leads to) also leaves the rating Incomplete | [M] |
| Keywords | A keyword must sit entirely inside one headline to help; it cannot be split across two headlines. If broad keywords make keyword relevance hard to improve, split the ad group into tightly themed ad groups | [M] |
| Sitelinks | To reach Good or better, provide at least 6 sitelinks counted across ad group, campaign and account levels. Both advertiser-uploaded and dynamic (Google-generated) sitelinks count | [M] |
| Images | For best performance, include at least 4 unique, relevant image assets in addition to a Good or better rating | [M] |
| Text customization | When you create a new campaign or RSA, the rating uses only your own assets until Google's text customization assets are added. Google suggests opting in to text customization to help the rating | [M] |
| Campaign-level headlines and descriptions | Do not currently count toward Ad Strength | [M] |
| Text disclaimers | Do not change the score | [M] |

Text customization is a setting that lets Google generate extra headline and description text for your ad from your site and assets. For Performance Max (a campaign type that serves across Google channels from one asset group), Ad Strength counts every asset in the group, and when text customization is on it counts advertiser-provided and Google-generated text assets equally [M]. Text customization can raise the rating, but the help pages still tell advertisers to fill the remaining gaps themselves [M]. Google also states that an added (Google-suggested) asset is not deleted automatically even when the asset it was based on is removed, and that added assets count toward the asset quantity limits of the asset group or ad [M].

Sources: F638, F634, F631, F510, F629, F630, F635, F637, F475, F600, F482, F553, F503, F467, F538, F692

#### Requirements by ad type
The help pages give different ladders for different ad types. Read the row for the ad type you build.

| Ad type | Rating | What the page says is needed | Type |
|---|---|---|---|
| Performance Max asset group | Incomplete | Lacks the minimum assets needed to serve. If the primary conversion goal is call or lead, the group is also listed Incomplete unless it has call assets or lead assets | [M] |
| Performance Max asset group | Poor | Only the minimum assets to launch, so the group serves on only some inventory | [M] |
| Performance Max asset group | Excellent | At least 6 sitelinks; its own horizontal, square and vertical videos; all 15 headline slots and all 5 description slots filled for text diversification | [M] |
| Image and video ads (page on image and video ad strength) | Average | For image ads, a horizontal or square image plus a vertical image | [M] |
| Image and video ads | Good | Full coverage of horizontal, square and vertical videos and images; for video, at least one horizontal, one vertical and one square video | [M] |
| Image and video ads | Excellent | Three assets of each format; at least 3 images in each of the three aspect ratios; each video 3 minutes or less | [M] |
| Demand Gen | Incomplete | Avoided only if at least one headline is 30 characters or fewer | [M] |
| App campaigns | Target | Aim for Good or Excellent to maximize reach and lower costs | [M] |

An [**aspect ratio**](14-glossary.md#aspect-ratio) is the width-to-height shape of an image or video: horizontal is wider than tall (for example 16:9), square is 1:1, vertical is taller than wide (for example 9:16). Adding video and image assets in all recommended aspect ratios is said to help ad strength and eligibility [M]. The asset report shows an alert when an asset update lowers ad strength [M]. Ad Strength scores can also drop later as Google surfaces new ways to optimize the asset mix, so a score that fell without a change from you is possible [M].

Video facts you need when working toward the higher ratings: a Performance Max campaign can take up to 5 videos, with formats chosen according to where the ads run, and Google resizes uploaded videos automatically [M]. One help page says videos longer than 10 seconds are required; another says Performance Max videos should be between 10 and 60 seconds long [M]. If you upload none, Performance Max may create videos automatically, though uploading your own is recommended [M].

Sources: F498, F499, F660, F663, F496, F497, F488, F485, F487, F486, F489, F490, F557, F511, F625, F491, F501, F518, F522, F523, F460, F533, F466

#### What Ad Strength does not measure, and whether it affects delivery
Ad Strength does not measure external factors such as landing page quality or what you offer [M]. It is also not used to calculate [**Ad Rank**](14-glossary.md#ad-rank) (the score that decides whether and where an ad shows in an auction), Quality Score or auction wins, and it does not directly affect whether an ad is eligible to serve [M]. Google says that Ad Strength updates by themselves will not change campaign results, although it found a correlation between higher Ad Strength and performance [M]. The help pages also say Google's rating matters less than your own business metrics [M].

The help pages disagree on one point. A help page on limited impressions (answer 12092760) says low Ad Strength can reduce Ad Rank and limit impressions [M]; the Ad Strength pages (answer 9921843) say it is not used in Ad Rank and does not affect eligibility [M]. Both are stated as of December 2026. The safe reading that fits both is: assets you add can give the auction more relevant combinations to pick from, but the label itself is not an auction input. That reading is my reconciliation, not a statement from either page [I].

Google also publishes averages from its own data, and the numbers differ by page:

| Claim | Number | Page scope | Type |
|---|---|---|---|
| RSA from Poor to Excellent | 15% more clicks and conversions on average | one page | [M] |
| RSA from Poor to Excellent | 12% more clicks and conversions on average | another page | [M] |
| Performance Max to Excellent | about 6% more conversions on average | several pages | [M] |

The 15% and 12% figures both describe the same move on responsive search ads, and no page found says why they differ, so treat the gain as "about 12 to 15%". Worked example [I]: an ad group converting 200 times a month would, at those averages, move to about 224 to 230; a Performance Max campaign at 100 conversions would move to about 106. These are averages across advertisers, not a promise for one account.

Common mistakes: chasing Excellent by filling slots with near-duplicate text (the rating counts diversity, and the pages say quality over quantity once you reach Excellent across thematically distinct ads) [M]; treating a low rating as a policy problem (a separate Policy issues message means non-compliance) [M]; judging a new campaign too early (allow a learning period) [M].

Sources: F633, F627, F626, F502, F597, F468, F474, F507, F504, F545, F568, F552, F616, F601

#### How to raise it, and where to look
1. Open the Ads page and find the Ad strength column; add the column to ad reporting if it is missing [M].
2. Click the rating in the Ads table to see feedback and improvement suggestions, and use the Ad Strength action items or the "Improve your responsive search ads" recommendation [M].
3. Make sure each ad group has at least one RSA rated Good or Excellent. Google recommends at least two RSAs rated Good or Excellent per ad group, each with a unique final URL; another page says create 2 to 3 per ad group [M].
4. Add relevant keywords, headlines and assets; put the keyword whole into a headline; add sitelinks up to 6 [M].
5. For Performance Max, check the Asset coverage table. For example, if the campaign has 2 descriptions, the table may suggest adding 2 more to reach Excellent. Recommended assets can be applied only while the group is not yet Excellent [M]. If the asset group list says Incomplete but the ad editor says Average or higher, trust the ad editor, which gives the most accurate score [M].
6. Before replacing or refreshing assets, aim for Excellent by adding diverse assets up to the maximum allowed [M].
7. Opt in to text customization to help the rating [M].

A Performance Max Ad Strength wizard exists, but as of December 2026 it is an experiment available only to a limited number of advertisers. It opens only when the account is in the experiment and the user acts on a Performance Max Ad Strength recommendation, by selecting View or Get Started on the card; if the rating is still not Excellent afterward, it links back to add more required assets [M]. Recommended images are optional and help reach Excellent [M]. Performance Max also offers animated clips: the Animated clips field opens the media picker, where the Generate tab creates them; deleting the original static image does not delete saved clips [M].

Decision it drives: Ad Strength tells you which assets to add next. It should not override your own conversion data [M].

Sources: F540, F596, F636, F595, F598, F473, F506, F509, F599, F610, F607, F512, F513, F500, F620, F475, F544, F546, F547, F548, F555, F549, F550, F551, F597

### 2.4 Extension-style assets

#### What they are
Extension-style assets are assets that attach to an ad to add information beside its main text. Sitelinks, callouts and structured snippets are the most common. Precisely: a [**sitelink**](14-glossary.md#sitelink) is a link to a specific page of your site shown under the ad with its own short text; a [**callout**](14-glossary.md#callout) is a short text phrase that highlights something about the business; a [**structured snippet**](14-glossary.md#structured-snippet) is a list of values (such as types or services) shown under a heading [I]. A platform page states that callout assets are short snippets of 25 characters or fewer, and advises at least 4 snippets for each structured snippet header [M] ([source](https://support.google.com/google-ads/answer/12073962?hl=en)), but it does not define the two in full, so treat those two plain-words definitions as my explanation.

Rules that apply to all of them:
- An asset shows with the ad only when it, or a combination of assets, is predicted to improve the ad's performance, so adding one does not guarantee it appears [M].
- Removing an asset from one campaign does not remove it from other campaigns [M].
- The asset report shows policy violation or limitation information for an asset when one applies, and turning on the Policy details column shows why an asset is disapproved or limited [M].
- Asset-level scope matters: by default an ad group or asset group uses the sitelinks of its campaign and account [M]; campaign-level promotion assets override account-level ones [M].
- The preview panel shows how ads appear in eligible formats and devices [M].

Sources: F785, F608, F657, F735, F711, F652, F654

#### Table of assets, limits and when they show

| Asset | Limits and requirements | When it shows | Cost to you | Type |
|---|---|---|---|---|
| Sitelink | Text up to 25 characters (12 in double-width languages such as Chinese, Japanese, Korean). Needs at least 2 sitelinks on desktop and 2 on mobile to show. Up to 6 show on desktop, up to 8 on mobile (Search and Performance Max). Can have start and end dates | Search and Performance Max ads; Demand Gen sitelinks with the same or similar text do not serve together | Free to add; you pay for clicks, no more than 2 clicks charged per ad impression | [M] |
| Dynamic sitelink | Google-generated; a removed one cannot be re-enabled in ads | Search and Performance Max | Not stated | [M] |
| Callout | Optional text phrases; bulk edit and upload supported. Character limits not found | With eligible ads when predicted to help | Not stated | [M] |
| Dynamic callout | Google-generated; removing one deletes it so it cannot serve again; pausing or removing individual ones is available only after callouts are upgraded | As above | Not stated | [M] |
| Structured snippet (dynamic) | Pausing stops serving but keeps it available; removing deletes it permanently; pause or remove of individual ones is available only after the upgrade. Usually does not stop other assets showing | With eligible ads | Showing is free; normal charges apply to clicks on the ad | [M] |
| Call asset | Optional; 1 recommended, maximum 1 per goal (Performance Max). Phone number field has no character limit. Business hours can be set so calls arrive only in business hours | Devices that can make phone calls; ad must win the auction. Google reports call assets can increase click-through rate by 4-5% | Not stated | [M] |
| Message asset | Serves on Android and iOS. Tapping the message button starts a conversation; tapping the headline goes to the website | With eligible ads | Not stated | [M] |
| Price asset | Needs at least 3 items. Available in English, Dutch, French, German, Italian, Japanese, Polish, Portuguese, Spanish and Swedish (not every language and currency). Prices may be shortened on mobile (for example $12,345.67 may show as $12.4K). Header types: event (relates to a specific event), location, neighborhood (a sub-region or district), product tier (levels or sizes), service (types of services), service tier (levels of services) | With eligible ads | A click costs the same as a click on the ad's title or display URL; no more than 2 price asset clicks charged per impression; clicks on the mobile drop-down that expands the carousel are not charged | [M] |
| Promotion asset | Shows either a monetary or a percentage discount; up to 2 lines of detail text. Occasion-specific ones must be created or edited within 6 months of the occasion start date; ones not modified for 6 months are paused automatically. Occasion assets are preferred over non-occasion ones at the same level | Search, Performance Max; for Performance Max for Store Goals, can also appear in Maps on mobile | Free to add; a click costs the same as a headline click; at most 2 promotion clicks charged per impression | [M] |
| Location asset | Needs a correctly linked Google Business Profile and approved locations; one location asset type per account; data comes from Google Maps and Google Business Profile | Any Search, Display or Video ad in the account once verified; on Display only in Local Campaigns or Performance Max with store goals; on video ads by default unless you opt out | Local clicks (location details, directions, mobile click-to-call, website) each charged a standard cost-per-click | [M] |
| Store rating (automated) | Needs 3.5 or higher to display on text ads; most merchants need about 100 or more eligible reviews; rating shows only if the ad's visible URL domain matches the rated domain | Text ads; unpaid listings can show ratings below 3.5 | No extra charge; usual price for clicks | [M] |
| Lead form asset | Optional creative option; the facts do not give limits | Not stated | Not stated | [M] |
| App asset | Choose the Android or iOS version; enter the call-to-action link text | If the goal is downloads, app promotion ads may fit better | Not stated | [M] |

Worked example [I] (price asset cost): if a click on the ad title costs $1.50 for your auction, a click on a price asset costs the same $1.50; because no more than two price asset clicks are charged per impression, one impression can cost at most $3.00 in price asset clicks. Sitelinks follow the same "no more than 2 clicks" rule (up to 2 clicks charged per ad impression) with prices set by the auction.

Sources: F569, F570, F571, F572, F573, F710, F713, F712, F740, F741, F796, F757, F758, F743, F744, F745, F746, F748, F662, F765, F687, F700, F762, F763, F783, F690, F691, F769, F770, F771, F772, F773, F774, F775, F776, F777, F778, F779, F780, F781, F786, F787, F788, F789, F790, F791, F793, F794, F609, F646, F717, F718, F719, F730, F731, F738, F575, F576, F577, F579, F714, F643, F587, F715, F716, F692

#### Store ratings in more detail
A store rating is a star rating for your store, calculated by weighting data from several sources, including Google Customer Reviews and third-party aggregators [M]. Google does not change existing ratings, but calibrates them and filters out untrustworthy or questionable reviews [M]. Reviews count only in the country where the customers are [M]. Once a store has a rating in a country, it shows on ads and listings there by default; but having a rating for your domain does not guarantee it shows, because serving depends on auction dynamics [M]. Performance reporting is only available for text ads, in the Account-level automated assets report [M]. You can edit the country code in the rating lookup URL to view ratings for other countries [M].

Sources: F585, F584, F578, F583, F580, F581, F582, F586

#### Location assets in detail
Location data comes straight from Google Maps and Google Business Profile, so address or phone errors must be fixed in Google Maps [M]. An account can use only one type of location asset [M]. Declaring the wrong location type (Our locations or Affiliate locations) can cause disapproval, and linked Google Maps locations must belong to the advertiser or they may be disapproved [M]. Global Location Groups work by applying location groups over affiliate location assets [M]. Phone numbers used with location assets go through verification [M]. Temporarily or permanently closed locations stop showing, and a location that is not Active in Google Business Profile stops location assets from syncing [M]. Chain location changes can take up to 1 day to appear in Google Ads [M]. Linking Google Ads and Google Business Profile automatically makes store locations eligible [M]. If you add no locations, Google Ads may match your business to known locations and create location assets automatically [M]. Merchant photos from Business Profile can be opted out of through Location Manager [M]. Removing all location assets stops business-location targeting, bidding and store visit conversion tracking, and Google does not recommend it [M]. Enabling call reporting is recommended, and viewing it needs account-level reporting turned on [M]. To get calls for a local business, use location assets instead of call assets [M].

Troubleshooting steps: check that location assets are turned on under Campaigns then Assets and look for filters; check the location is Active in Business Profile [M].

Sources: F719, F717, F728, F729, F647, F724, F720, F694, F721, F726, F782, F727, F732, F722, F723, F737, F695

#### Call assets and the call-only ad retirement
Call-only ads (ads made only of a phone number, shown on devices that can make calls) and call ads are being retired. As of December 2026, the options to create new call-only or call ads were removed in February 2026, and existing ones stop receiving impressions in February 2027 [M]. Google strongly recommends replacing them now with responsive search ads that have call assets [M].

Setup steps for call assets in an RSA:
1. Add all relevant phone numbers as call assets, in compliance with policy [M].
2. Set the conversion action linked to the call asset to Primary. The "call from ads" conversion action is included by default under the Phone call lead conversion goal; if it is Secondary, open it, select Edit settings and set action optimization to Primary [M].
3. To get only phone-call leads, remove all other goals from campaign settings [M].
4. Add business hours to the call assets so calls come only during business hours [M].

Where calls come from: call-only ads and call assets show against the keyword set you give the campaign, so a general keyword can bring unqualified, unwanted calls; the asset can be disabled to stop them [M]. Call ads are set at campaign level, so you can switch campaigns between call assets and call ads to test which works best (until the retirement date), and call campaigns may need different language, budget and time-of-day settings [M]. If you are unsure of the value of calls and already have a mobile website, start with call assets; if you prioritize site clicks, call assets let users call while the headline stays the main call to action [M]. If ad text says to call, the landing page must show the business phone number [M].

Sources: F679, F680, F681, F682, F683, F759, F760, F761, F684, F685, F686, F687, F688, F689, F804, F805, F806, F752, F753, F755, F756, F817

#### Sitelink, callout, snippet and promotion tasks
Sitelinks: editing a sitelink does not reset its performance statistics [M]. Bulk work: editing and uploading many callout assets in bulk saves time, the preview shows how they will look before saving, and removal starts by completing steps 1 to 4 of the bulk edit path [M]. For structured snippet assets, bulk editing starts from Edit in the blue bar above the table, and removal uses the Associations view, then Remove from the Edit drop-down [M]. Performance and pause or remove controls for dynamic structured snippets are on the structured snippet summary card header on the Assets page [M].

Promotions: for local store-goal promotions, Google recommends including the expiration date, redemption method and conditions [M]. Promotion text should not run longer than about 6 months; use a short headline for always-on text [M]. Automated promotions show only on eligible Search and Performance Max campaigns that have location assets attached and no manual promotions running; each can serve for less than 24 hours, and may be re-enabled afterward only while Google can verify it is still visibly available on the website [M]. Broader campaign performance may improve even when direct clicks on a promotion look low [M]. To measure how customers interact with promotions, segment campaign reports by click type [M]. The ad preview shows a fixed countdown, not a live one [M].

Call to action: Performance Max needs one call to action per asset group, automated by default or chosen from a list [M]. For Search ads the call to action is automated and optional [M]. Google's guidance is to add an intentional call to action tied to a specific objective [M]. In Demand Gen, call-to-action button text is system-generated and cannot be customized, and ad content may be cropped or modified [M].

Common mistakes: expecting a sitelink to show with fewer than 2 on a device; letting a promotion lapse past 6 months without editing it; linking a Business Profile that is not Active; setting a call conversion as Secondary and wondering why bidding ignores it (the page says to set Primary) [M][I].

Sources: F574, F796, F797, F798, F799, F800, F801, F747, F795, F766, F705, F706, F707, F709, F566, F751, F645, F659, F661, F698, F664, F802, F571, F790, F694, F685, F689

### 2.5 Image assets and display specs

Every image you give Google Ads has a shape and a size. The shape is its [**aspect ratio**](14-glossary.md#aspect-ratio): the width divided by the height, written as two numbers with a colon. A 1:1 image is a square; 1.91:1 is a wide rectangle (landscape); 4:5 and 9:16 are taller than they are wide (vertical, or portrait). The size is the pixel count, plus a file-size limit in kilobytes (KB) or megabytes (MB). Each campaign type accepts different shapes and sizes, and an image that misses a minimum or breaks a content rule is rejected at upload or disapproved after review. This section lists the numbers, then the rules that cause most rejections. The reasoning behind how many images to supply, and how the system picks among them, is in the sections on Performance Max (2.8) and Demand Gen (2.10).

As of December 2026 the numbers below come from the platform's help pages. Where two pages give different numbers, both are shown with the scope in which each is true.

#### Image specifications by campaign type

"Recommended" is the size the platform asks you to aim for; "minimum" is the smallest it accepts. Larger recommended files give the system more pixels when it crops or scales the image to fit a slot. [M]

| Campaign type and slot | Aspect ratio | Recommended | Minimum | Count | Max file size |
|---|---|---|---|---|---|
| Performance Max asset group: landscape image | 1.91:1 | 1200 x 628 | 600 x 314 | 4 or more required, up to 20 | 5120 KB |
| Performance Max asset group: square image | 1:1 | 1200 x 1200 | 300 x 300 | 4 or more required, up to 20 | 5120 KB |
| Performance Max asset group: vertical image (optional) | 4:5 | 960 x 1200 | 480 x 600 | 2 or more, up to 20 | not stated on that page |
| Performance Max asset group: square logo (required) | 1:1 | 1200 x 1200 | 128 x 128 | 1 required, up to 5 | 5120 KB |
| Performance Max asset group: horizontal logo (optional) | 4:1 | 1200 x 300 | 512 x 128 | 1, up to 5 | 5120 KB |
| Search image assets: square image (required) | 1:1 | see note | see note | up to 20 | 5 MB for uploads |
| Search image assets: landscape image (optional, recommended) | 1.91:1 | see note | see note | up to 20 | 5 MB for uploads |
| Responsive display ad: landscape image | 1.91:1 | 1200 x 628 | 600 x 314 | up to 15 images in total across 3 ratios | 5120 KB |
| Responsive display ad: square image | 1:1 | 1200 x 1200 | 300 x 300 | (as above) | 5120 KB |
| Responsive display ad: square logo (optional) | 1:1 | 1200 x 1200 | 128 x 128 | up to 5 logos | 5120 KB |
| Responsive display ad: landscape logo (optional) | 4:1 | 1200 x 300 | 512 x 128 | (as above) | 5120 KB |
| Demand Gen: horizontal image | 1.91:1 | 1200 x 628 | 600 x 314 | at least 3 per ratio recommended | 5 MB |
| Demand Gen: vertical image | 4:5 | 960 x 1200 | 480 x 600 | (as above) | 5 MB |
| Demand Gen: square logo | 1:1 | 1200 x 1200 | 128 x 128 (144 x 144 for single-image and video ads) | 1 to 5, 1 recommended | 150 KB |
| Uploaded Display ad (image files) | sizes such as 300x250, 336x280, 728x90 | not stated | not stated | up to 20 per ad | 150 KB each |
| App campaign | images, .jpg or .png | not stated | not stated | up to 20 each of images, videos and HTML5 assets per ad group | 5 MB |

Note for the Search rows: the help pages found for Search image assets state which shapes are required and that you may upload up to 20 images, and that images which are not 1:1 or about 1.9:1 must be cropped before use. They do not give pixel minimums in the pages used for this section; the page that lists the 128 x 128 logo minimum is for logos only. [M]

Three points about the table need reconciling.

1. **Which shapes are required depends on the campaign type.** Performance Max asset groups require both 1.91:1 and 1:1 images, with 4 or more of each recommended and up to 20. For Search image assets only the square image is required, and the landscape image is optional but recommended. [M]
2. **The logo is required in some places and optional in others.** The Performance Max specification marks the square logo as required. The responsive display ad page marks logos as optional, up to 5. The Search business-information page requires one 1:1 logo. A separate specification table lists the 1:1 and 4:1 logos as "1-5 images, 1 recommended, not required"; read that as the responsive display ad table, which sits on the same page as the responsive display headline limits. [M] [I]
3. **Demand Gen logos have two minimums.** One page gives 128 x 128 for the square logo; the same family of pages gives 144 x 144 for the square logo on single-image ads and on video ads. Both are true, each for its own ad format. The Demand Gen logo file limit is 150 KB, far below the 5120 KB limit for Performance Max and responsive display logos. A 3 MB logo that is fine for Performance Max is therefore rejected in Demand Gen. [M] [I]

Aspect ratio tolerance: one page states that images may be uploaded in any ratio up to 5 MB and then cropped to 1:1, 1.91:1 or 4:5, and that the deviation from the target ratio must not exceed 1%. A 1200 x 628 image is 1.911:1, which is within 1% of 1.91:1; a 1200 x 600 image is 2:1, about 4.7% above 1.91:1, so it must be cropped. [M] [I]

Sources: F835–F836, F870–F875, F883–F887, F892, F902–F903, F905–F911, F916, F919–F921, F925, F927–F929, F945–F946, F963–F967, F972, F979–F981, F983, F990 (with its ruling), F993, F1073, F1108–F1109, F1117–F1118, F837

#### Search image assets: eligibility and rules

An image asset for Search is a picture that can appear next to a text ad on Google Search. Google states that image assets shown with Search ads average a 6% increase in click-through rate (the share of impressions that become clicks), and that Search ads showing a logo and business name average 8% more conversions at a similar cost per conversion. These are the platform's own averages and do not tell you what your account will see. [M]

To use image assets the account must meet all of these conditions:

- It has been open for at least 60 days.
- It has a good policy compliance history.
- It has active text ads and Search spend above 0 in the last 30 days.
- Its vertical (industry category) and sub-vertical are not sensitive; sexual content is the platform's example of an ineligible vertical. [M]

Rules when you create them:

- Creating image assets confirms that you own the legal rights to each image and may share it with Google for advertising. [M]
- You can select or upload up to 20 images, which should be high quality and relevant to your keywords. [M]
- Uploaded images must contain no digitally added text, logos or graphic overlays. An image with these is disapproved. [M]
- Images that are not 1:1 or 1.9:1 must be cropped first. [M]
- Creating the assets at ad group level gives the strictest relevance match, provided the account is well structured (each ad group covers one tight theme). [M]
- Image assets cannot be edited in bulk. [M]

Google also recommends at least 4 unique image assets in a campaign that uses responsive search ads, and recommends showing the business logo and name with Search ads. [M]

Sources: F880–F881, F956–F958, F984–F995, F1011

#### Dynamic image assets

A dynamic image asset is an image Google picks for your ad automatically, instead of one you upload. You opt in at account level: in Account-level automated assets, open Advanced settings and set Dynamic image assets to On. Opting in confirms that you own all legal rights to the images and permit Google to use them in ads. [M]

Eligibility needs a good policy history, an eligible vertical or sub-vertical, and an account open for more than 60 days. Google advises using your own image assets together with dynamic ones, and both can serve. A click on a dynamic image asset is charged the same cost per click (CPC) as a click on a text headline, so choosing the image does not change the price of the click. [M]

On mobile, the layout is 3 square images side by side or one square image. On desktop it is one square, one landscape, 5 squares, 2 landscape plus one square, or one landscape plus 3 squares side by side. The practical result is that you cannot predict which crop a user sees, so every image must still read well when cropped to square. [M] [I]

Sources: F822–F831

#### Logos, padding and brand identity

A logo is a business symbol shown with the ad; "brand name" is your business name. For responsive display ads Google asks for a clear, simple logo in 1:1 or 4:1 and a clear, simple business name; both ratios are recommended. White space or padding around the logo may not exceed 1/16th of the logo size. Worked example: a 400 x 400 pixel logo may have padding no wider than 400 / 16 = 25 pixels per side. [M] [I]

Other logo rules:

- Upload logos as square images, and avoid a mostly white logo on a transparent background, which is hard to see on light backgrounds. [M]
- Logos should not have unsupported aspect ratios, extra decoration or colorful backgrounds. [M]
- Do not overlay a logo on an image. A logo that is part of the photo itself (for example on a product) is allowed. [M]
- Google recommends not including a logo in the images used for responsive display ads, because the logo asset is shown separately. [M]
- A logo or business name previously used for the same domain may be prefilled, based on the most recent use; check it before accepting. [M]
- Brand guidelines let you upload a brand font, brand colour, business name and 1 to 5 business logo images once per campaign. [M]
- In Gmail, a square logo may be shown as a circle. About 21.46% of the square is then cropped, roughly 5.36% at each of the 4 corners (21.46 / 4 = 5.365). Keep key marks away from the corners. [M] [I]
- For YouTube formats in Demand Gen, only the square logo uploaded in the ad is used; the YouTube channel logo is no longer the default. [M]

Sources: F889–F890, F875–F876, F887, F912, F924, F926, F930–F931, F937, F972–F974, F999–F1002, F1000

#### Upscaling and enhancement of images

If an uploaded image is too small, Google Ads uses AI to upscale and sharpen it so it meets the campaign minimum. It does not upscale an image that already meets the minimum for at least one campaign type, and images uploaded to the Asset library before the feature launched are not currently eligible. Image enhancements (automatic improvements to your own images) need high-quality, sharp images with no exposure or cropping problems; a poor source stays poor. When Google generates an image from an input image, the product or service should be the main focus, with little or no text or logo overlay. In the asset wizard, placeholders show which aspect ratios are still missing, for example landscape or square. [M]

Assets can be uploaded as individual images or videos from your device, as whole folders, or from Google Drive or Dropbox. Asset studio is the central place to create, edit, manage and share assets, and every user in an account can open the account-level Asset library. Generative tools and their checks are covered in 2.9. [M]

Sources: F867, F877–F879, F888, F898–F899, F1055–F1056

#### Responsive display image content rules

The guidance for responsive display images, which the platform calls best practices but which must also respect Google Ads policy, says: [M]

- The main image should show a physical setting with a real background and organic shadows and lighting.
- Blank space should not exceed 80% of the image.
- Keep image edges square and borders transparent so the image fills the full aspect ratio.
- Acceptable main image ratios are 1.91:1, 1:1 and 9:16, with 9:16 optional.
- Use sentence case in the text and avoid all capitals.

Sources: F938–F939, F997–F998, F1116, F1120

#### Uploaded Display ads and HTML5 bundles

Responsive display ads (2.6) are assembled by Google from your assets. An uploaded display ad is the opposite: a finished creative you build outside Google Ads, for example in Google Web Designer, and upload as a .zip file. Display ads on the Display Network may be image ads, and Text ads may look different there. [M]

Image ads: one page says image ads must be static JPG or PNG files, or animated GIF graphics. The specification page for uploaded Display ads says that uploaded Display ads allow up to 20 non-animated .jpg, .png or .gif image assets per ad, max 150 KB each, and that animations are not supported. The two pages disagree about animation, and no page found says which applies to which ad format, so check the upload screen before building an animated file. Recommended sizes include 300x250, 336x280 and 728x90, plus others listed on the specification page. [M]

The landing page and the display URL must share the same domain. Display URL paths are optional, at most 15 characters each, with 1 to 2 allowed. Avoid special characters such as é in the display or landing page URL. [M]

Bulk edits to image ads are advised only when image size or template is similar. [M]

Sources: F834, F869, F901, F916–F919, F935–F936, F954, F961–F962, F968, F1012

#### HTML5 assets: size limits, structure and common rejections

HTML5 here means an interactive creative packaged as a .zip bundle. The rules below are the ones the platform lists; each is also a common reason for an upload error or disapproval. [M]

**Limits.** The .zip may be up to 5 MB and contain no more than 512 files; folders do not count toward the 512. You can upload up to 20 HTML5 .zip files per ad group. For interstitial sizes 320x480 and 480x320 the cap is 5.2 MB, and larger assets are rejected immediately. Validate the .zip with the Google Ads HTML5 Validator before uploading. [M]

**Structure.**

1. The bundle needs a primary .HTML file with an ad.size meta tag inside the head section.
2. Folder and file names may contain only letters, numbers, periods, hyphens and underscores. A space or other character can cause an upload error.
3. Only these file types are supported: .CSS, .GIF, .HTML, .JPEG, .JS, .PNG and .SVG. Files such as .MPEG or .FLA cause an upload error.
4. Every local file referenced in the HTML must be in the .zip, or the file is rejected.
5. Invalid tags such as `<path><path />` are not accepted. SVG tags outside the supported groups (container, gradient and graphics elements) cause an unsupported-feature error and must be deleted.
6. A Google Web Designer asset must be published locally in Google Web Designer before upload. A manually zipped source file that is still editable after unzipping cannot be uploaded. For a custom clickable area in a Google Web Designer creative, use the Tap Area component instead of ExitAPI.
7. Enabler.js is not supported in custom (non-Google Web Designer) bundles, and its references must be removed. [M]

**External references.** External file references are blocked except for listed libraries and fonts: createjs, cssplugin, easeljs, easepack, Google Fonts, Google-hosted CreateJS, Greensock and jQuery, timelinelite, timelinemax, tweenjs, tweenlite and tweenmax. [M]

**Expected disapprovals.** HTML5 assets are expected to be disapproved if they have a video tag without src, an undetected external reference, non-Google embedded fonts, frame tags (frameset, frame or iframe), or AMP or Google Web Designer elements. Fonts embedded in the file and not loaded from fonts.googleapis.com cause disapproval, except fonts in .dfont, .eot, .otf, .tte, .ttf, .woff or .woff2 format. [M]

**Preview problems.** The preview will not load if a resource violates the Content Security Policy (the browser rule that limits what a page may load). HTML5 ads run in a sandboxed iframe (an isolated frame) with only the allow-scripts flag, so images drawn into a canvas must be loaded with crossorigin set to anonymous. [M]

**Orientation and App campaigns.** For a portrait HTML5 ad the recommended tag is ad.orientation set to portrait; an ad supporting both uses portrait,landscape; a portrait ad may instead use ad.size with width 320 and height 480. An interstitial asset with a set size must still be responsive, because the slot has a banner that can vary in size. App campaign HTML5 assets should be responsive, may include sound and video, and do not support feed-based dynamic HTML5: the productType and vertical meta tags must be removed from index.html. [M]

Sources: F837–F859, F1003–F1010, F1040–F1041

#### Video file specifications and aspect ratios for display-type placements

Video creative is explained in 2.7; the file-level specifications that sit beside the image rules are: [M]

- Accepted formats include WMV, AVI, MOV, FLV, MPEG-1, MP4, MPEGPS, 3GPP, WebM, DNxHR, ProRes, CineForm and HEVC (h265); MPG is recommended.
- Five videos are recommended and at least one is accepted; each different aspect ratio counts as a separate video.
- The aspect-ratio attribute in creative guidance needs an ad group with at least one horizontal 16:9, one vertical 9:16 and one square 1:1 video. A prominent brand logo in the first 5 seconds meets the brand-logo attribute.
- Aspect ratios between the recommended ones are allowed; the YouTube app adjusts the player to any ratio between 16:9 and 9:16. When a viewer scrolls related content under a square or vertical video, the player can compress to 1:1 and crop top and bottom, so keep key content centred.
- Vertical 9:16 video suits the Shorts format and performs better than landscape assets, according to the platform. For App and Video campaigns, upload different versions of several videos across the recommended ratios, each with a different message.
- App campaign and Demand Gen video ads, and Connected TV video, cannot use an offline file: upload to YouTube first. Maximum file size is 256 GB for a Demand Gen video. Gmail and Google Display Network video ads are muted and play automatically by default.
- A vertical image can satisfy the requirement with 4:5 or 9:16. Carousel images must not be duplicated and must all use the same aspect ratio; they show in upload order and cost the same as single-image ads (you pay for interactions or clicks).
- If you upload no video, Google may auto-generate one from your other assets. [M]

Sources: F832–F833, F863–F866, F904, F914–F915, F921, F923, F928, F932–F933, F975–F978, F891, F913

#### Active View and display ads

Active View is the system that measures whether a display ad was seen. An ad counts as viewable when at least 50% of its pixels are in view for at least one continuous second. Large display ads over 242,500 pixels use a 30% in-view threshold, supported on all desktop platforms. Non-viewable impressions also occur when a display ad is in view for under one second, or a video ad for under 2 seconds. If the ad cannot be measured, for example because the user disabled image loading so pingbacks (small signals sent back to Google) cannot be sent, Active View reports it as unmeasurable and stops monitoring it. Display ads on YouTube sites and apps are fully supported. [M]

Worked example [I]: a 300 x 250 ad has 75,000 pixels, below 242,500, so it needs 50% of its pixels, 37,500, in view for one second. A 970 x 250 ad has 242,500 pixels, which is not over 242,500, so the 50% rule still applies; a 970 x 500 ad (485,000 pixels) uses the 30% rule, 145,500 pixels.

Sources: F940–F944, F1076

#### Common mistakes

- Treating Search, Performance Max and responsive display requirements as one list; the required shapes and logo rules differ.
- Uploading images with added text, logos or overlays for Search image assets, which are disapproved.
- Sending a Demand Gen logo over 150 KB.
- Putting a space in a file name inside an HTML5 .zip, or leaving a referenced file out.
- Leaving a mostly white transparent logo, or heavy padding, on a logo upload.
- Relying on upscaling for an image that already meets one campaign's minimum: it is not upscaled for the others. [M] [I]

Sources: F879, F910, F992, F840, F844, F875, F973

### 2.6 Responsive display ads

#### What a responsive display ad is

A [**responsive display ad**](14-glossary.md#responsive-display-ad) is an ad you do not lay out yourself. You supply separate pieces (images, a logo, headlines, a long headline, descriptions, a business name) and Google assembles them into ads that fit the space available. It is used in Display campaigns and generates ad combinations automatically from the uploaded assets. Responsive ads are available in both Search and Display campaigns. For the Display Network, responsive display ads are the default ad type; the help pages say they replaced the earlier "responsive ads" as the default. They adjust size for mobile, tablet and desktop and can fill almost any ad space on the network. [M]

Why it works this way: the Display Network has a very large number of differently shaped ad spaces. Google states its display ads can appear on over 3 million websites and over 650,000 apps. Rather than ask you to build a creative for each shape, the system keeps your parts separate and combines them at the moment a space is available, in what the help page describes as thousands of possible layouts. Because the combination is chosen per auction, you do not control which headline, image and description appear together, and not every uploaded asset is shown. [M] [I]

Display campaigns only serve through Ad Manager inventory (Google's publisher ad-serving system), so traffic can rise or fall with changes in premium auctions and reservations that you cannot see. [M]

Sources: F996, F969, F1071–F1072, F1075, F1094–F1097, F1107

#### Assets and limits

| Part | Count | Limit | Required |
|---|---|---|---|
| Headlines (short) | 1 to 5 | 30 characters each | at least 1 |
| Long headline | 1 | 90 characters | yes |
| Descriptions | 1 to 5 | 90 characters each on one help page; 80 on another (see below) | at least 1 |
| Business name | 1 | 25 characters | yes |
| Call to action | 1 | chosen automatically | yes (automated) |
| Marketing images | up to 15 in total, across 3 ratios (landscape, square, portrait) | 5120 KB each | not stated; see 2.5 for shapes |
| Logos | up to 5 | 1:1 and 4:1 both recommended | optional |
| Final URL | 1 | must be the complete URL | yes |
| Display URL paths | 0 to 2 | 15 characters each | optional |

A character is one letter, digit, space or symbol. A 30-character headline such as "Free shipping on all orders" (27 characters) fits; one with 33 characters does not. [I]

**The description limit is disputed.** One help page says responsive display ads allow up to 5 descriptions of up to 90 characters each; a second page, the responsive display ad guidelines, gives an 80-character limit for descriptions. No page found explains the difference, so write descriptions at 80 characters or fewer, which satisfies both. [M] [I]

Further points:

- Asset review typically takes up to 24 hours. [M]
- Use sentence case and avoid all capitals. [M]
- Add many unique creative assets: responsive display ads perform best that way, according to the platform. Because one asset can be combined with any other in the group, more distinct pieces give the system more combinations to learn from. A rough illustration [I]: 5 headlines and 5 descriptions give 5 x 5 = 25 text pairings, before images and logos multiply them.
- Animated clips can serve directly as standalone assets in responsive display placements. [M]
- To auto-generate a video from a responsive display ad you need at least one landscape image, one headline and one description. If you upload no video, Google can create one from your images, logos and text. [M]
- Adding a product feed to a responsive display campaign makes ads show in both dynamic and static formats. [M]
- Create 3 to 4 ads per ad group, each with a different message and different images, so you can see which performs best. [M]
- Controls let you steer the AI's creative output or switch off particular kinds of creative automation, in campaign or creative settings. [M]

In Performance Max, the assets in an asset group are combined in the same way into ads on Search, Maps, Display, YouTube, Gmail, Discover and partner sites, and audience signals are optional hints that help guide its machine learning. That behaviour is covered in 2.8. [M]

Sources: F1015–F1017, F1052–F1053, F1061, F1065–F1068, F1071–F1075, F1090–F1095, F1108–F1112, F1117–F1124, F1116

#### Best practices with Smart Bidding

[**Smart Bidding**](14-glossary.md#smart-bidding) is the group of bidding strategies that use machine learning to set a bid for every auction, using signals such as device and location that exist at that moment. A display campaign using it needs enough conversion data to learn what a good auction looks like. The platform gives these rules: [M]

1. **Keep conversion tracking accurate and active.** Inactive tracking hinders Smart Bidding, and incorrect tracking or too little data can limit ad serving. Remove conversion goals that conflict with what the strategy is meant to achieve. [M]
2. **Give it time.** Campaigns using automated bidding need about 1 to 2 weeks to optimize and sometimes up to 6 weeks, according to one help page. Another page says to allow 1 to 2 business days or longer after a change. Performance Max campaigns that get no impressions after 3 business days should be checked against the troubleshooting guide. The pages differ, so plan around the longer 1 to 2 week figure. [M] [I]
3. **Avoid frequent or large changes** to budget, bidding strategy or targeting during the learning period. After changing bids, budgets or strategy, wait at least 1 to 2 conversion cycles (the usual time between a click and a completed conversion) before judging results. Smart Bidding keeps learning in the background after the Learning status ends. [M]
4. **Leave headroom in the budget.** Set the daily budget at 10 to 50 times the target cost per acquisition (target CPA, the average you want to pay per conversion). Worked example [I]: with a target CPA of 20 dollars, the daily budget range is 20 x 10 = 200 to 20 x 50 = 1,000 dollars. This guidance appears on a page for a specific campaign type, so check that it applies before using it on Display.
5. **Starting point.** For new campaigns, or ones with limited conversion data, Google suggests starting with Maximize Clicks to collect performance data. [M]
6. **Remarketing lists** (lists of past visitors) need more than 100 active users in the last 30 days and at least one new user in the last 2 days for best coverage. [M]

Sources: F1018–F1022, F1028–F1032, F1054, F1059–F1060, F1098–F1099, F1102, F1113

#### Testing creative without breaking learning

- A creative asset must have had at least 14 days to ramp up before you remove or replace it. [M]
- Allow 3 to 4 weeks for asset performance to develop before optimizing the creative mix (this is the platform's guidance for Performance Max online-sales campaigns). [M]
- For campaigns that run for a limited period (flighted), create a new campaign for new creative to maximize exploration and speed optimization. When you generate many new assets, test them in bulk in a new campaign, then move top performers into evergreen or existing campaigns. [M]
- To change the pin or schedule of a campaign-level asset, create a new asset with the same text, which replaces the old one; changing the text requires removing the asset and creating a new one. [M]

The reasoning: a change to creative resets what the system knows about that combination, so frequent swaps keep the system in a state of re-learning. [I]

Sources: F1044–F1046, F1062–F1064

### 2.7 Video assets and video ad creative

This section covers the video side of creative: what a video asset is, where video ads appear, which shapes (orientations) and sizes to supply, what text goes with a video, how Google counts a person's interaction with a video, and what the platform's help pages say about creative principles and automatic video tools. Facts are as of December 2026 unless a date is given.

#### What a video asset is and where it comes from
A **video asset** is a video that lives on YouTube and is linked to your Google Ads account, so that campaigns can use it in ads. You do not upload the file into Google Ads: you add the full YouTube URL of the video, or use the plus Videos button in the asset editor, and the asset library (the gallery of all your assets: images, text, sitelinks and YouTube videos) then lists it. [M] Video files uploaded to YouTube must be smaller than 256 GB, and audio-only files (MP3, WAV, PCM) are not accepted. [M] If you work with channels owned by others or by an agency, the rights needed on the channel are granted through channel permissions in YouTube Studio. [M]

For an in-feed ad the YouTube video must be public or unlisted and must meet advertising policies. [M] Uploaded creative must also meet the YouTube and Discover Feed ad requirements to be approved. [M]

Sources: F1179, F1322, F1337, F1433, F1142, F1300, F1201, F1178

#### The video ad formats and where each runs
Google sells video through several formats. Which one a viewer sees depends partly on what you pick and partly on where the ad goes when clicked: when traffic goes to the ad's own YouTube video page, the ad is placed in-feed as a thumbnail; when traffic goes to an external website, the ad is placed in-stream. [M]

| Format | What it is | Facts that matter for creative |
|---|---|---|
| [**In-stream ad**](14-glossary.md#in-stream-ad) | A video that plays before, during or after other YouTube videos. | The viewer can skip after 5 seconds. [M] Some non-skippable in-stream ads and bumper ads may appear on YouTube TV, depending on eligibility. [M] In-stream ads cannot play offline in the IMA SDK (a Google tool that lets apps show video ads) or the YouTube web player. [M] |
| [**In-feed video ad**](14-glossary.md#in-feed-video-ad) | A thumbnail with a headline and up to 2 lines of text, shown where people browse for videos rather than inside a video. | Appears above relevant YouTube search results (desktop, YouTube mobile app, TV) and in the YouTube Home feed (desktop, mobile, TV). [M] On mobile it sits at the top of the Home feed when no Masthead ad is served, or between videos, and also as the first recommended video in the subscription feed on mobile and tablet. [M] It appears only on YouTube. [M] |
| [**Bumper ad**](14-glossary.md#bumper-ad) | A very short in-stream video. | The specification table lists 6 seconds for bumpers. [M] |
| [**YouTube Shorts**](14-glossary.md#youtube-shorts) ad | An ad in YouTube's vertical short-video feed. | Can be up to 60 seconds. [M] Sound is on and the ad auto-plays by default. [M] Also served on tablets, mobile and desktop web, and on connected devices such as streaming devices, game consoles and TVs. [M] |
| [**Masthead**](14-glossary.md#masthead) | The large placement at the top of the YouTube Home feed, sold through a Google sales representative for some deals. | See the Masthead part below. |
| Discover feed video ad | A video in Google's Discover feed. | Muted by default and auto-plays over WiFi. [M] |
| Connected TV ad | A video shown on television screens through YouTube. | Takes 1 to 5 videos, in horizontal, square or vertical orientation; videos shorter than 10 seconds will not serve on YouTube in-stream. [M] |

Where an ad shows as short-form or long-form video depends on the ad format chosen. [M] To buy Shorts ads, a Video view or Video reach campaign has YouTube Shorts ticked under Ad formats. [M]

A Video action campaign (a campaign type that aims at conversions, that is, valuable actions on your site) runs on YouTube and on Google's video partners, and on mobile, desktop and TV within one campaign, without separate bids and budgets for each inventory source. [M] Its ads can use a call-to-action (CTA) button, a short and a long headline, and a description. [M] Contextual targeting by keyword, topic and placement works for skippable in-stream ads but not for in-feed ads in the YouTube Home feed. [M] Content targeting can no longer be added to new or existing video conversion campaigns, starting in the coming months. [M] Only one creative option can serve at a time in a single Video action campaign, and adding assets or other creative options may change how its ads look or work. [M]

A video ad group can contain only one video ad format, so running a skippable in-stream ad and an in-feed ad ("in-display" in older wording) at the same time needs two separate ad groups. [M]

Sources: F1156, F1157, F1198, F1318, F1268, F1294, F1295, F1297, F1299, F1319, F1249, F1317, F1264, F1225, F1263, F1265, F1266, F1281, F1168, F1134, F1135, F1136, F1137, F1133, F1144, F1138, F1430, F1431

#### Orientation: why vertical, square and horizontal all matter
An **[aspect ratio](14-glossary.md#aspect-ratio)** is the width-to-height proportion of a video: 16:9 is horizontal (landscape), 1:1 is square, 9:16 is vertical (portrait). [M] Different places on YouTube and Google have differently shaped slots. A slot that is tall (for example the Shorts feed) shows a vertical video filling the screen; a horizontal video must be shrunk or cropped to fit. This is why the platform asks for all three shapes: with only one shape, some slots cannot be filled well or at all.

What the help pages say about each shape:
- A vertical video in the YouTube app appears larger than a horizontal one and covers 75% of the screen, with organic content beneath it; in fullscreen with the phone held in portrait it covers 100%. [M] If the phone is then rotated to landscape after a vertical ad has played, the ad shows with black bars on both sides. [M]
- Vertical ads for Performance Max, App and Demand Gen campaigns can appear in-stream, in-feed and on Shorts, on mobile, desktop or TV. [M] Video reach and Video view campaigns can show vertical ads on all of those surfaces except in-feed. [M]
- Vertical 9:16 video is recommended for Shorts ads. Horizontal and square are supported on Shorts, but vertical is prioritised in Video campaigns. [M]
- Adding at least one landscape video can show the ad in more places. [M]
- Google recommends horizontal 16:9, vertical 9:16 and square 1:1 for Video and App campaigns. [M] For App campaigns, square and vertical video is recommended to engage mobile users. [M] One page lists landscape 16:9, portrait 2:3 and square 1:1; another lists vertical as 9:16, so check the page for your campaign type. [M]

Google's own figures, quoted as the platform's claims rather than guarantees:
- Including one video of each orientation gave 20% more YouTube conversions than horizontal videos alone (stated on two pages, the second for Performance Max, as "up to 20% more conversions on YouTube alone"). [M] As a worked reading [I]: if horizontal-only creative produced 100 YouTube conversions at a given budget, the stated figure corresponds to about 120 with all three shapes, under whatever conditions Google measured; the page does not publish those conditions.
- Adding a vertical video asset to a Demand Gen campaign increased conversions on Shorts by more than 35%. [M]
- Adding a vertical video to a landscape-only ad group in Video view campaigns raised view-through rate (VTR, the share of impressions that become views) on Shorts by over 40%. [M]
- In Video reach campaigns the same step raised Shorts viewability by over 45% and average watch time by 20%. [M]

A measurement caution: for square and vertical videos, Viewable Rate and Viewable Impressions measure the video player's viewability, which may change those figures meaningfully compared with horizontal. [M]

Resizing by Google: with video enhancements on, a single horizontal video can produce square and vertical formats for a Good score. [M] Google may resize landscape videos to square or portrait for YouTube in-stream and Shorts, and advertisers who do not want resizing must contact Google support to opt out. [M] Horizontal videos may be adjusted to serve in square or vertical formats. [M] Uploading your own videos in several aspect ratios reduces reliance on auto-generated ones. [M]

Common mistake: uploading only a horizontal video and relying on resizing. The platform says to upload at least one video of each orientation and still to upload at least one video yourself. [M]

Sources: F1193, F1194, F1274, F1166, F1167, F1326, F1327, F1328, F1329, F1330, F1331, F1332, F1333, F1334, F1335, F1336, F1345, F1160, F1341, F1177, F1153, F1154, F1214, F1211, F1197

#### Technical specifications
In-feed video, as listed on the platform's help page:

| Item | Recommended | Accepted minimum |
|---|---|---|
| Resolution, horizontal | 1920 x 1080 px (1080p) | 1280 x 720 px (720p) |
| Resolution, vertical | 1080 x 1920 px | 720 x 1280 px |
| Resolution, square | 1080 x 1080 px | 480 x 480 px |
| Standard-definition (SD) minimum | not applicable | 640 x 480 px horizontal and 480 x 640 px vertical |
| Aspect ratios | 16:9 horizontal and 1:1 square | 4:3 SD horizontal, 9:16 vertical and 2:3 SD vertical |
| File format | MPG (MPEG-2 or MPEG-4) | WMV, AVI, MOV, FLV, MPEG-1, MP4, MPEGPS, 3GPP, WebM, DNxHR, ProRes, CineForm, HEVC |

[M] Another page states the same minimum resolutions (1280x720 horizontal, 720x1280 vertical, 480x480 square) and the same SD figures. [M] Arithmetic check [I]: 1920 divided by 1080 equals 16:9, so 1920 x 1080 is 16:9; 1080 x 1080 is 1:1; 1080 x 1920 is 9:16.

Length and count by use, as listed on different help pages (each page covers its own campaign type; the lists do not agree with one another, and a page for one campaign type does not bind another):

| Where listed | Video shape and length | Count |
|---|---|---|
| Performance Max asset group (page "How asset groups work") | Horizontal 16:9, square 1:1 and vertical 9:16, each 10 to 60 seconds, all optional | 1 of each recommended; up to 15 videos across all types |
| Performance Max video asset list (a second page) | Horizontal and square: no minimum | 1 recommended; maximum 15 across all types; separately recommends at least 3 videos including one vertical and one square |
| Performance Max overview (a third page) | Vertical, square and horizontal | Up to 5 video assets |
| App campaigns | Square 1:1, 10 to 60 seconds | Up to 20 videos |
| A specification table for square 1:1 and vertical 2:3 | Any length, 30 seconds preferred | 1 to 5 videos, 2 recommended, not required |
| Video action | At least 10 seconds (horizontal 1920 x 1080 row; same length for vertical and square) | not stated |
| Video reach, Efficient Reach | Vertical 1080 x 1920 and square 1080 x 1080, 6 to 60 seconds | not stated |
| Video reach, horizontal 1920 x 1080 | 15 seconds for skippable in-stream and in-feed; 6 seconds for bumper | not stated |
| In-feed video ads on YouTube | Horizontal 1920 x 1080 or square 1080 x 1080, recommended length 15 seconds | not stated |
| Demand Gen animated product-feed video | Minimum 5 seconds | 1 to 5 videos per ad |
| Videos in an ad group | not stated | Maximum 20 |

[M] Two more length rules: a video ad must be at least 12 seconds long to build remarketing lists and use YouTube Analytics, and connected-TV videos under 10 seconds will not serve in-stream. [M] If you add no videos, Google Ads may create a video ad from your campaign assets and app-store listing. [M]

Image assets used alongside videos have their own limits. Square 1:1 images are required in the asset-group list: 1200 x 1200 recommended, 300 x 300 minimum, maximum file size 5120 KB (kilobytes), 4 or more recommended; vertical 4:5 images are optional: 960 x 1200 recommended, 480 x 600 minimum, 2 or more recommended. [M] For App campaigns the recommended 4:5 size is 1200 x 1500 (minimum 320 x 400) and square 1200 x 1200 (minimum 200 x 200), up to 20 images each. [M] Demand Gen 9:16 images must be at least 600 x 1067 px, with 1080 x 1920 recommended for Shorts. [M] A Demand Gen vertical 9:16 video is recommended at 1080 x 1920. [M] A carousel ad needs 2 to 10 images, one per card, in horizontal, square or optional vertical orientation. [M]

HTML5 interstitial assets: only two sizes are supported, 320 x 480 (portrait) and 480 x 320 (landscape). Other sizes must be changed or declared with the `ad.orientation` meta tag, which accepts portrait, landscape, or both written as a pair. If both `ad.size` and `ad.orientation` are declared, `ad.orientation` is used. An asset with no or an incorrect orientation tag is not rejected at upload but renders only in portrait. For landscape interstitials `ad.size` should be width=480,height=320. [M]

Sources: F1304, F1305, F1306, F1307, F1139, F1140, F1141, F1150, F1151, F1196, F1191, F1192, F1222, F1223, F1221, F1273, F1253, F1239, F1240, F1246, F1247, F1248, F1249, F1241, F1242, F1259, F1486, F1308, F1266, F1347, F1148, F1149, F1251, F1252, F1255, F1257, F1262, F1256, F1161, F1162, F1163, F1164, F1165

#### Text that goes with a video
| Text element | Limit | Where it is used |
|---|---|---|
| Headline, in-stream (Video action) | 30 characters | In-stream inventory [M] |
| Headline, skippable in-stream | 40 characters | Skippable in-stream format [M] |
| Long headline | 90 characters; at least 3 unique long headlines must be uploaded | In-feed video ads on Discover and YouTube [M] |
| In-feed video headline (in-feed video ad format) | 100 characters; text over 25 characters may be shortened on some devices | In-feed [M] |
| In-feed video description | Up to 2 lines of 35 characters each | In-feed [M] |
| Masthead headline | 40 characters or fewer recommended | Masthead [M] |
| Masthead description | 60 characters or fewer recommended | Masthead [M] |
| Business name | At most 25 characters, one per ad | Single image ads and animated product-feed image ads [M] |

The platform's help pages disagree on the in-stream headline limit (30 on the Video action page, 40 on another page). Check the limit in the ad editor for your campaign type. In the in-feed ad the channel name, when clicked, takes the viewer to the ad's landing page or website rather than the YouTube channel or watch page. [M] You choose one of 4 thumbnails taken from the video; "play rate" measures engagement with the opening image of click-to-play ads or the chosen thumbnail of YouTube-specific formats, and a low play rate is a cue to try a more engaging opening image or thumbnail with a clear call-to-action. [M] In-feed video ads allow bulk edits of the text portion only. [M]

Voice-overs: a video can have up to 5 voice-overs, each message up to 150 characters, and the finished voice-over video is uploaded to a YouTube channel. [M]

Sources: F1136, F1143, F1436, F1260, F1267, F1302, F1303, F1244, F1245, F1434, F1435, F1298, F1301, F1462, F1463, F1348, F1158, F1159

#### How Google counts watching: engagements and views
Billing and reporting depend on what counts as an interaction. Two terms need exact definitions. An **[engagement](14-glossary.md#engagement)** is a viewer action on an ad, such as watching a video ad for at least 10 seconds; a **[view](14-glossary.md#view)** is a stricter, longer watch used by view-based pricing and metrics. [M]

| Ad type | Engagement counts when | View counts when |
|---|---|---|
| YouTube in-stream (Demand Gen traffic report) | 10-second watch, or click to website | 30-second watch, watching to the end, or click to website |
| YouTube feed or Shorts (Demand Gen traffic report) | 5-second watch, click to the video watch page, or click to website | 10-second watch, watching to the end, or click to website |
| Discover video (Demand Gen traffic report) | 5-second watch, click to expand, or click to website | not stated |
| In-stream, video app promotion and Shorts (general definition) | At least 10 seconds of the video | not stated |
| In-feed and masthead (general definition) | At least 10 seconds of the muted video | not stated |

[M] If the ad is shorter than 10 seconds, the viewer must watch the whole ad to count as an engagement. [M] The two pages differ for Shorts (5 seconds in the Demand Gen report page, 10 seconds in the general definition page); the platform does not say which one applies where they overlap.

Worked example [I]: a viewer watches 12 seconds of a 45-second skippable in-stream ad and then skips. By the Demand Gen report definitions that is an engagement (10-second threshold met) and not a view (30 seconds not reached, no click). A viewer who watches all of a 6-second bumper counts as an engagement, because the ad is shorter than 10 seconds and the whole ad was watched.

In-feed billing differs: autoplay in the feed does not count as a view, and Google does not charge until a viewer visits the YouTube watch page. [M] Video campaigns that use sitelinks (for example TrueView for Action) are billed per 1,000 impressions (CPM). [M]

Active View is Google's viewability measurement. An in-stream ad counts as viewable only when at least 50% of it is in view for at least 2 seconds of continuous playback. [M] It reports autoplay and click-to-play views together without separating them. [M] It needs JavaScript on desktop, mobile web and mobile apps, except inside YouTube in-app environments, and in-stream ads played offline in YouTube mobile clients are not eligible for it. [M]

Reporting views: the Ads data view measures how a video performed when used as an ad, and is available quickly after serving with no extra action; the Organic data view needs the video's YouTube channel linked to the Google Ads account. [M] To see per-second watch time for Shorts, choose Shorts as the format in the Audience retention card under Videos Analytics. [M] For video ads, metrics show how the video performs at different points in time after play starts. [M] Average impressions frequency per user (7 or 30 days) is the average number of times one person sees a video ad from the campaign in that period. [M] Engaged-view conversions can be used in Display campaigns that include video assets. [M] The Where ads showed report lists, for Shorts, the video URL shown before the ad, and Demand Gen traffic can be split by ad format with the segment-by-ad-format option. [M]

Sources: F1287, F1172, F1173, F1174, F1175, F1176, F1288, F1289, F1290, F1293, F1276, F1437, F1438, F1270, F1269, F1284, F1285, F1286, F1282, F1342, F1320, F1170, F1171

#### Sitelinks, companion banners and end screens on video
- Sitelinks (extra links under an ad) in Video campaigns need at least 2 to show, show up to 4, appear only on mobile devices, and do not appear when the campaign runs on Google video partners. [M] Sitelinks work with Search, YouTube video, AdSense for Search, Performance Max and Demand Gen campaigns and can be added at account, campaign, asset group or ad group level. [M] Only sitelinks within the same branch can appear together, and Google recommends at least 4 account-level sitelinks relevant to all campaigns and ad groups. [M]
- A **[companion banner](14-glossary.md#companion-banner)** is a small image shown beside a video ad. It is supported for skippable in-stream, non-skippable in-stream and bumper ads and appears only on desktop computers, not on mobile, connected TV or other YouTube devices. [M] Google recommends autogenerating it from the YouTube channel banner. [M] Performance Max campaigns cannot use a custom-uploaded companion banner image. [M]
- Auto end screens appear by default after eligible video ads. [M]
- Video previews: in-stream video ads can be previewed on desktop, mobile and connected TV; in a connected-TV preview the spacebar pauses or resumes. [M]

Sources: F1277, F1278, F1279, F1280, F1441, F1442, F1443, F1444, F1313, F1314, F1315, F1471, F1316, F1343, F1344

#### Masthead and Immersive layouts
The **Masthead** is a premium placement at the top of the YouTube Home feed. Two buying methods appear in the help pages: CPM (cost per thousand impressions) and CPH (cost per hour). CPH Masthead, and Masthead ads for categories allowed with limitations, require contacting a Google sales representative. [M] Campaigns with sensitive-category content need your own targeting restrictions, and Masthead assets must meet the ad requirements for YouTube and Discover Feed. [M] Once CPM Masthead is available in the account, Masthead with Content Shelf needs no additional allowlist (an approved-advertiser list). [M]

- **Immersive** is the default video layout. It supports an optional content shelf of 2 to 5 unique videos on TV screens: you leave 0 supporting videos or add 2 to 5. [M]
- Supporting videos cannot duplicate the primary video or each other, and cannot be Shorts, livestreams, Premieres or private videos; they are unavailable when the primary video is a livestream. [M]
- Supporting description text shows on TV screens but no longer shows on the YouTube mobile Home feed. [M]
- After editing in the Masthead Preview Tool, import the new URL into the campaign in Google Ads. [M]
- Upload creative at least 2 to 3 business days before launch and keep a paused standard Masthead ad as a backup in the same ad group. [M]
- CPM Masthead campaigns can have serving gaps when CPH Masthead campaigns run in the same period. [M]

Sources: F1181, F1182, F1183, F1184, F1185, F1186, F1187, F1188, F1189, F1190, F1382

#### Creative principles: Attention, Branding, Connection, Direction
Google's guidance for YouTube video ads is four principles, abbreviated ABCD: Attention, Branding, Connection and Direction. [M] The page states they can deliver up to a 30% short-term sales lift and a 17% long-term brand contribution lift. [M] Reading these as arithmetic [I]: on a baseline of 1,000 sales, a 30% lift would be 300 extra, to 1,300; the page does not give the conditions behind the figure, so treat it as the platform's claim rather than an expected result.

For Shorts the page gives these specific pointers:
- Connection: let talent show the product in the Shorts style, and give real people a platform to share their own point of view. [M]
- Branding: coordinate how visuals and audio represent the product. [M]
- Direction: include a clear, intentional and relevant call to action. [M]

The ad editor also offers creative guidance: to open it, select the video ad in the Analytics tab drop-down menu. [M] The Brand guidelines feature (brand colours and fonts) is followed by suggested image and video assets. [M]

Sources: F1202, F1203, F1204, F1205, F1206, F1207, F1378, F1231

#### Automatic video tools and enhancements
Google provides tools that create or alter videos. They matter because they can change what your ad looks like without your approval of each variation.

| Tool | What the help pages say |
|---|---|
| Video builder | Makes horizontal or vertical video ads in Google Ads without editing software. [M] Animated clips can be used as ingredients to make complete video ads. [M] Input images must be high quality, not blurry, without borders and not a collage; vertical input images must be at least 600 x 1067 px; at most 5 animated clips can be saved to an asset group per session. [M] |
| Asset Library templates | To make a video in Google Ads, choose a template and upload branding, images and video-friendly messaging. [M] Three pre-generated video templates are suggested: horizontal, vertical and square. [M] |
| Video enhancements | Make shorter versions only of existing video assets longer than 15 seconds. [M] A one-click A/B experiment that tests a campaign with or without a video enhancement, using the existing budget, is described as something Google Ads will offer. [M] Performance Max has campaign-level controls over automated video assets. [M] |
| Auto-generated videos | If no video is added, Google may auto-generate one from the asset group's assets. [M] They may show a different product than the landing page. [M] |
| Multi-asset prompt project | Generates 15 images in square 1:1, horizontal 1.91:1 and vertical 4:5 ratios, and 3 video concepts from which you choose 1 to turn into a full video. [M] The generated-video upload destination can be changed from the default linked YouTube channel to a video ad storage channel. [M] |

Video assets added to a Performance Max campaign can serve on Search, Image Search, Google Shopping and the Discover feed. [M] One help page states that new video ads for Search, Image Search and Google Shopping through Performance Max video assets are rolling out soon in the US and Canada [M] ([source](https://support.google.com/google-ads/answer/16290177?hl=en)).

Sources: F1230, F1235, F1234, F1426, F1427, F1409, F1212, F1208, F1209, F1210, F1361, F1355, F1271, F1439, F1272, F1229, F1228

#### Testing and changing video creative
- Video experiments: find results under Campaigns, Experiments, then Video experiments. Results can be viewed while running (directional) or after completion (conclusive). The click-through-rate (CTR) winner has no minimum action requirement. [M]
- Adding new assets: place them in an existing ad only if they are on-message and visually, conceptually and stylistically aligned; otherwise use a new ad. [M]
- Volume: a large number of new creatives in a short time may not perform well or give reliable test results, because more assets need more budget to be explored. [M]
- Top-performing evergreen assets may be removed or replaced only if they meet the stated criteria, including ramp-up time and underperforming the campaign goal; for evergreen campaigns change only a small portion of total assets periodically. [M]
- Recommendations: "Add video asset" appears when a campaign has no video assets attached; "add video bumper" may appear for Video reach campaigns or Engaged-view conversions. [M]
- Each ad group should have approved text, image and video assets. [M]

Common mistakes the pages point to: relying on automatic resizing alone; using one orientation; changing many assets at once, which clouds test results; trusting 5-second thresholds when the viewing definition on a given page says 10; and assuming a vertical ad will show in-feed, which Video reach and Video campaigns do not do.

Sources: F1145, F1146, F1147, F1236, F1237, F1238, F1428, F1233, F1232, F1180, F1332

### 2.8 Performance Max asset best practices

A Performance Max campaign (a campaign that serves across Google's channels from one set of assets and goals) takes its creative from **[asset groups](14-glossary.md#asset-group)**. An asset group is a set of creative assets (text, images, logos, videos) built around one theme or audience, which Google combines into ads for each surface. How asset groups are structured within a campaign is covered in module 03; this section covers what to put in one. Facts are as of December 2026.

#### What must be in an asset group, and what only helps
No assets are required to launch a Performance Max campaign: by default Google auto-generates assets, but the pages recommend adding your own so the campaign can serve across surfaces and perform optimally. [M] Adding assets can encourage users to act on the ad. [M] Two limits apply to that statement: a campaign with no assets and no attached product feed will not serve, and an asset group rated Incomplete lacks the minimum assets needed to serve. [M] With a Merchant Center feed (product data) attached, assets are generated from the feed and extra assets are optional. [M] Keep at least one approved asset of each asset type. [M]

Counts the help pages list:

| Asset | Limit or minimum | Notes |
|---|---|---|
| Images in an asset group | Up to 20 on one page; up to 15 on two other pages | Pages disagree (see below). |
| Logos | Up to 5 | Same on three pages. |
| Square 1:1 image | Required; 1200 x 1200 recommended, 300 x 300 minimum | 4 or more recommended. |
| Horizontal 1.91:1 image | Required alongside square | 4 or more of each recommended, up to 20. |
| Vertical 4:5 image | Optional | 960 x 1200 recommended, 2 or more recommended. |
| Videos | None required | Pages recommend 1, one per orientation, or at least 3 (see below). |
| Business name | One, up to 25 characters | Stated for single-image formats. |

[M] Why the required shapes: ads appear in slots of different proportions, and Google can only fill a slot if you have supplied a picture of that proportion. Square 1:1 images are the baseline: one page says to add at least one square image so the ad can fit anywhere. [M] Advertisers cannot control which image format serves, because the choice depends on the auction. [M] Keep important image content in the centre 80% of the image, since edges may be cropped. [M] Worked example [I]: on a 1200 x 1200 square, 80% is a centre area of 960 x 960 px, leaving 120 px on each side where cropping can happen.

Total counts also include suggested assets: assets added from suggested assets (select + Add) count toward the maximum in a single asset group. [M] Suggested image and video assets follow the brand colours and fonts set up in Brand guidelines. [M]

Where the help pages disagree on counts:
- Images per asset group: one page caps total images at 20; two other pages say up to 15. The platform's own pages disagree. [M]
- Videos: one page says a Performance Max campaign can include up to 5 video assets; another allows up to 15 across all video types. The platform's own pages disagree. [M]
- Videos recommended: at least 1 per asset group; at least 3 including one vertical and one square; one of each orientation. These are recommendations that differ in strictness, and the page for "no minimum" confirms none is required. [M]

Sources: F1403, F1404, F1358, F1424, F1485, F1213, F1367, F1359, F1360, F1399, F1405, F1406, F1148, F1149, F1346, F1489, F1488, F1420, F1421, F1231, F1273, F1150, F1222, F1221, F1375, F1193, F1434, F1494, F1495

#### Automatic assets: what Google does when you leave gaps
- If no video is added, Google may auto-generate one or more videos from the asset group's assets. [M] Auto-generated videos can show a different product than the landing page; restrict the landing page or use product filters to limit the products in asset groups to those matching the most relevant landing page. [M]
- The Asset generation step appears after the Bidding and Campaign settings steps in a new campaign; in an existing campaign, add an asset group with the plus icon on the Asset groups page and the panel appears at the top. Skipping the step means no assets are prefilled. [M] A video asset can be created during setup through the Need a new video option. [M]
- Google customised text assets: performance metrics are available for them. Google removes one when it predicts poor performance, when it is labelled Low performance, or when its source changes. [M]
- Assets are also recommended because they add useful business information and actions below the ad (sitelinks and similar). [M] A lead form asset can be attached at account level for Search or Performance Max campaigns. [M]
- Performance Max supports only an account-level or campaign-level tracking template; lower-level templates such as ad group or product group are removed automatically. [M]

Sources: F1388, F1361, F1355, F1401, F1356, F1410, F1385, F1386, F1387, F1390, F1422, F1423, F1408, F1432, F1393, F1396

#### Structuring and maintaining asset groups
1. Create one asset group before launch; more can be added after the campaign is published. [M]
2. Separate asset groups by content category, theme, language or target audience, as you do with ad groups. [M]
3. Use product filters so that products match the landing page. [M]
4. Consolidating Performance Max campaigns is recommended for best performance. [M]
5. Wait at least 2 to 3 weeks before judging asset performance. [M] Low-performing assets can be replaced after 3 to 4 weeks, but frequent changes can cause performance fluctuations. [M]

Reading the asset report: it is available only after the campaign is set up, can be filtered by enabled state, asset type and performance, and at campaign level shows only active assets that had impressions in the last 30 days. [M] Compare assets only within the same type, because a rating for an image or video is not comparable to a headline rating. [M] Do not add up clicks across asset types: if a headline and an image each get five clicks from the same five clicked ads, adding them double counts, giving 10 when there were 5 clicked ads [I]. The Performance label column is deprecated because full statistics are now available for each asset. [M]

Common mistakes: judging assets after a few days; replacing assets constantly; leaving videos empty and accepting auto-generated ones that show the wrong product; mixing unrelated themes in one asset group; adding sitelink-like or non-aligned assets to an ad that does not match.

Sources: F1353, F1354, F1380, F1379, F1376, F1389, F1402, F1410, F1425, F1381, F1377, F1357, F1374, F1490, F1373, F1372, F1487

### 2.9 Generative AI for assets

#### What the term means here

[**Generative AI**](14-glossary.md#generative-ai) is software that produces new text, images or video from inputs such as your landing page, your existing assets, product photos or a written prompt, instead of only choosing among things you already wrote. In Google Ads, the platform's help pages say its text feature combines extractive techniques (pulling wording that already exists on your site or in your ads) with generative AI (writing new wording) to make assets that match search queries. In some cases it uses generative AI for this. [M]

A [**creative enhancement**](14-glossary.md#creative-enhancement) is a different thing: an automatic change to an asset you supplied (for example resizing a video, shortening it, adding motion to an image or re-laying-out an image). Generation makes new material; enhancement reshapes your material. Both are controlled by separate settings, so you need to know which one you are looking at before you switch it on or off. [I]

Sources: F1506, F1541

#### The tools and where they live

| Tool | What it does | Where you meet it |
|---|---|---|
| Text customization | Generates headlines and descriptions from your site, existing ads, keywords and assets; refreshes them at least every 48 hours [M] | Search (through AI Max) and Performance Max; see 2.11 |
| Generative AI in Performance Max | Creates assets, including images with adults only and no minors or prominent likenesses [M] | Performance Max asset creation; rolling out gradually, so some advertisers may not have it yet [M] |
| Asset studio | One place to prompt, generate, review and share assets, then save and deploy them to existing or new campaigns [M] | Tools icon, Asset studio, then Asset library [M] |
| Image-to-Animation | Turns enhanced images into short silent clips [M] | Image enhancement settings; see below |
| Auto-generated and pre-generated video | Builds extra video ads from your images, text and logo when none is supplied or when eligible [M] | Demand Gen and Performance Max video settings; see 2.10 |
| Conversational assistant ("Ask Advisor") | Suggests assets, including images that come from your landing page or are generated by Google AI [M] | Google Ads assistant |
| Suggested assets | A review space listing Google-optimized assets before they appear in ads [M] | Suggested assets tab |

Sources: F1506, F1507, F1526, F1530, F1531, F1542, F1522, F1568, F1553, F1570, F1574

#### How availability is decided

The system generates or enhances an asset only when it sees an opportunity for a high-quality one, so a suggestion is never guaranteed. A landing page with little content gives it little to work from and produces fewer generated text assets. A recently published URL is not eligible for automatic asset generation yet. [M]

Several eligibility limits apply, and the help pages give them for different tools, so check the one you use:

| Limit | Applies to | Detail |
|---|---|---|
| Interface language | Generative asset creation in Performance Max | The Google Ads interface must be set to one of seven languages (the page excerpt does not list them) [M] |
| Prompt language | Images generated from your own prompts | Google Ads must be used in English [M] |
| Asset language | Generated assets in Performance Max | Follows the language of the landing page; to change it, change the page [M] |
| English assets only | Generative-AI customized text assets | Only advertisers with English assets are eligible [M]; another page narrows generative text to English assets in the US and UK [M] |
| Election verification | Generative asset creation | Accounts that completed Election Advertising Verification are not eligible [M] |
| Image count | Generated images for one ad | You can select up to 20 [M] |
| Access | Asset studio prompt feature | Needs general access to Google Ads generative AI features [M] |

The pages differ on how many languages text customization covers: one says it supports all languages, one says only English assets qualify for the generative part, and one says English in the US and UK. The pages do not say whether these describe different features or different dates. As of December 2026, treat English as the safe case and check your own account. [M]

Sources: F1576, F1581, F1781, F1527, F1559, F1529, F1583, F1619, F1759, F1528, F1607, F1558

#### Working in Asset studio

1. Open the tool: Tools icon, Asset studio, then Asset library. [M]
2. Give the prompt box its inputs. The unified prompt box accepts optional text prompts, product images, documents and brand guidelines; you can add up to 5 product images and up to 2 PDF creative briefs or guidelines. [M]
3. For product imagery, a separate "Generate product imagery" function needs one or two product images. The pages give 5 for the prompt box and 1 or 2 for this function, so the two limits belong to different functions. [M]
4. Check that the product is rendered faithfully. For product images you add manually, the tool keeps the product's physical identity, colour and texture accurate in generated scenes. [M]
5. Share a review link. Shareable links let people without Google Ads review and comment on assets. [M]
6. Save and deploy. Finalized assets can be saved and deployed to existing or new campaigns. A generated project is kept in history for 55 days before removal. [M]

The conversational assistant may sometimes give responses that are not accurate or relevant, so treat its output as a draft. [M]

Sources: F1522, F1707, F1609, F1734, F1567, F1610, F1566, F1568, F1608, F1849, F1525

#### Image-to-Animation

Image-to-Animation adds motion to images you have already run through image enhancement. Its limits, as of December 2026: [M]

| Item | Rule |
|---|---|
| Input file type | PNG or JPG |
| Minimum landscape input | 600 x 314 pixels |
| Not accepted | Stock images; any image with an identifiable human face (it is rejected to protect privacy) |
| Selection | Between 1 and 4 enhanced images |
| Output | Up to 2 clips for each selected image; each clip is silent and 4 seconds long |
| Prompts | No text prompt to guide the animation |
| Custom clips | GIF or MP4 uploads are not allowed for now; clips can only come from this tool |
| Saving | Exiting before you click Save saves no clips |

Worked example: you pick 3 enhanced product photos. The tool can return up to 3 x 2 = 6 clips, each 4 seconds, so up to 24 seconds of silent footage in total. [I]

A related setting, animated images (Beta), adds motion effects and currently applies only to images shown on the Display network. [M]

Sources: F1585–F1595, F1556

#### Labels, disclosures and rights

Several jurisdictions require ads with certain AI-generated or edited assets to carry a disclosure or label saying so. The help pages say this applies "in the listed regions" but the excerpts do not list them. An AI label added through the platform's settings does not count as a violation of the policies against text overlays and watermarks. [M] Subject to its policies and terms, Google does not limit the use of AI-generated content outside its own ecosystem. [M]

Inside the account, assets Google creates automatically at account or campaign level are labelled Google AI in the asset report when you are opted in, and automated promotions carry the same label in the Added by column. Assets you add yourself from the suggested assets tab count as advertiser-created, not Google AI. [M]

Sources: F1548, F1549, F1632, F1633, F1545, F1638, F1611, F1575

#### Review and policy checks

The platform states plainly that generated assets are not guaranteed to pass policy review. Its requirements for you: [M]

1. Review every generated asset for accuracy, misleading content and policy or legal compliance before publishing; you keep full editorial control.
2. Do not rely on the generative features for medical, legal, financial or other professional advice.
3. Remember that website content used for text customization must itself be accurate, not misleading and compliant.
4. Allow time for review: new or edited ads take one to two days (24 to 48 hours for Performance Max) to be checked, and editing an ad or asset while it is under review restarts the review.
5. Check the Status column: disapproved ads and assets do not serve, and a disapproved asset must be edited and resubmitted.
6. Some policies (for example Online Gambling and Election Ads) require certification before ads can serve.

The tools are designed to limit the creation of faces, children, branded items and opinion or advice responses. Generating people and faces is currently limited to adults, and images in sensitive categories (minors, prominent likenesses) are not allowed. [M]

Sources: F1532, F1533, F1534, F1569, F1544, F1758, F1510, F1513, F1628, F1514, F1511, F1629, F1515, F1543, F1530, F1531

#### Where generated output can go wrong, and what to do

| Problem | Why it happens | Control |
|---|---|---|
| Wrong claims or wrong tone | Text is built from your site and existing ads, so errors on the page are copied | Fix the page; use text guidelines (2.11); review before publishing [I] |
| Off-brand or unwanted image | Images come from your landing page or are generated | Give feedback, hide AI-generated images, remove individual system-generated assets while keeping creative automation [M] |
| Wrong images in Performance Max | Landing page images or account-level automated assets are enabled | Check those settings and consider disabling them [M] |
| Unwanted automatic assets (for example dynamic sitelinks) | Account-level automation | Switch off in the Account-level automated assets menu [M] |
| Image rejected for policy | Button graphics that promise play, download or close, which are not clickable | Remove the fake buttons; extra white space and background noise should also be avoided [M] |
| Expected assets never appear | No opportunity found, thin page, new URL | Add your own assets; suggestions are not guaranteed [M] |
| Review of suggestions is skipped | Assets from opted-in controls (text customization, image enhancements) are added automatically and do not show in suggested assets | Look for them in the asset report, where Google AI assets are labelled [I] |

Google recommends opting into full asset optimization for the most real-time benefit, and you can still review each suggested asset before it appears even if you opted out of fully automated optimization. Bulk add, dismiss or download from the review space is listed as coming soon. [M]

Sources: F1546, F1547, F1642, F1572, F1639, F1640, F1620, F1573, F1576, F1857, F1577, F1574, F1578

### 2.10 Demand Gen creative

#### What a Demand Gen ad is built from

A Demand Gen campaign is a campaign type for image and video ads that can serve across several Google surfaces from one campaign. Google AI decides where each creative runs. Depending on the goal and settings, ads can appear on YouTube, Gmail, Maps, Discover or the Google Display Network. [M]

Campaign goals are Sales, Leads, Website Traffic, YouTube reach, views and engagements, or no goal guidance. Image and Video creative types are selected by default in a Demand Gen ad; leaving both unselected makes a product-only ad. Google recommends one creative theme per ad (for example one offer or one product story), so that each asset in the ad supports the same message. [M]

Sources: F1519, F1677, F1681, F1682, F1684, F1683

#### Required and optional assets

| Asset | Rule | Required? |
|---|---|---|
| Business name | 1 name, maximum 25 characters; must exactly match your domain name or legally verified business name | Required |
| Call to action | 1, set automatically | Required |
| Final URL | 1 URL, maximum 2,048 characters | Required |
| Horizontal 1.91:1 image | 1 to 20; 3 recommended | Required |
| Square 1:1 image | 1 to 20; 3 recommended | Required |
| Vertical 4:5 image | 1 to 20; 3 recommended | Not required |
| Videos (16:9, vertical 9:16 or 4:5, square 1:1) | 3 videos recommended per format, recommended length 10 to 60 seconds | Not required |

[M] The logo rules for Demand Gen are in 2.5. Demand Gen ads show up to 4 sitelinks. [M] Watch-While Ads, which run on the YouTube Watch Page in Demand Gen, Performance Max and App campaigns for installs, can be closed at any time and disappear after 30 seconds of inactivity. [M]

Sources: F1711, F1712, F1880, F1664, F1713–F1718, F1737, F1720, F1883

#### Image and video specifications

An image must meet the campaign's minimum size (for a square Demand Gen image, at least 300 x 300 pixels). Recommended sizes give the system more detail when it crops. [M]

| Format | Aspect ratio | Recommended | Minimum |
|---|---|---|---|
| Horizontal image | 1.91:1 | 1200 x 628 | 600 x 314 |
| Square image | 1:1 | 1200 x 1200 | 300 x 300 |
| Vertical image | 4:5 | 960 x 1200 | 480 x 600 |
| Horizontal video | 16:9 | 1920 x 1080 (HD) | not stated |
| Square video | 1:1 | 1080 x 1080 (HD) | not stated |
| Vertical video | 4:5 | 1080 x 1350 (HD) | not stated |

Video rules: the video must be MPG (MPEG-2 or MPEG-4) and at least 5 seconds long; videos under 10 seconds cannot serve on YouTube In-stream. Demand Gen video ads can run without sound. Square videos are still recommended for App, Demand Gen and Performance Max campaigns. [M]

Worked check of the arithmetic: 1200 / 628 = 1.91, a 1.91:1 image; 960 / 1200 = 0.8 = 4:5; 1080 / 1350 = 0.8 = 4:5. A 1000 x 1000 file has the right 1:1 shape and exceeds the 300 x 300 minimum, but is below the recommended 1200 x 1200 pixels. [I]

Sources: F1713–F1715, F1719, F1723–F1731, F1535, F1744, F1726

#### Video format preferences

By default a Demand Gen video ad serves on all formats when you have not changed creative preferences, and a video ad with only one video serves that video on all formats. A video that does not meet a format's requirements cannot be selected for that format. Editing ads that carry format preferences in Google Ads Editor or the API removes the preferences and resets all videos to all formats, so re-check them after a bulk edit. To see how the ad looks per format, switch the preview from By Property to By Format with the toggle at the top right. [M]

Sources: F1692, F1693, F1538, F1539, F1786

#### Creative principles and feedback tools

- Branding: introduce the brand or product from the start and keep that presence; audio brand mentions improve the performance of on-screen brand visuals. [M]
- Add new creative assets before removing or replacing existing ones, for better coverage and asset diversity. [M] Google also recommends accurate tracking, clear business goals, diverse creative assets and time to learn. [M]
- Creative guidance: Google AI assesses all video ads against creative best practices and flags missing ones; a running video ad is assessed within 72 hours. [M]
- Use the in-platform preview, because the mock-ups in help pages are only examples. Live preview on Shorts ads is currently unavailable for Demand Gen and Performance Max. [M]
- Carousel formats cannot be used with a Merchant Center product feed in Demand Gen. [M]

Sources: F1695, F1696, F1709, F1612, F1520, F1521, F1618, F1722, F1671, F1721

#### Enhancements and automatically generated video

Video enhancements are on by default for new Demand Gen campaigns and can be turned off in ad settings; one bundled control switches off all video enhancements at once. The creative optimizations ticked by default are shorter videos, resized videos, landing page previews and generated text. [M]

| Enhancement | Rule |
|---|---|
| Auto-generated video | Extra video ads in horizontal, square and vertical orientations when eligible; on by default for new campaigns |
| Pre-generated videos | Created only when minimum assets exist (at least 2 generic texts, including 1 headline and 1 description); all 3 suggestions are selected by default; you can edit colour and font before accepting |
| Video enhancement length | With enhancements enabled, each video should be longer than 5 seconds |
| Image enhancements | Adaptive layouts and animated images checkboxes are checked by default; images are not always enhanced; new assets only show on the selected channels of that ad group |
| Landing page previews | Screenshots are manually reviewed and serve automatically once approved; only approved previews are used; turn off by unchecking the box in the Final URL card |

[M] Why a video may not be created: blurred images, too much text, text or logos close to the border, and duplicate or very similar images can each prevent an auto-generated video. [M] To opt out of an auto-generated video, upload your own video during campaign construction or at launch; Google still recommends uploading at least one video yourself. [M]

Sources: F1699, F1697, F1698, F1553, F1554, F1700, F1552, F1550, F1551, F1689, F1555, F1557, F1789, F1560, F1788, F1643–F1645, F1562, F1780

#### Brand guidelines and brand controls

Business names and logos for Performance Max are managed through brand guidelines. Brand logos and business information are set once per campaign, so keep them grouped consistently across the campaign's asset groups. [M]

A Brand list in the account can be applied to a Performance Max campaign to stop its ads showing for brand searches, including misspellings. Brand inclusions can be set at campaign and ad group level (the ad group setting overrides the campaign for that ad group only), while brand exclusions can be set only at campaign level. One page says campaign-level brand exclusions or inclusions are available for Search campaigns only. Start with minimal brand-safety exclusions and read performance over 2 conversion cycles or 2 weeks, whichever is longer. [M]

Sources: F1663, F1702, F1701, F1703–F1706, F1735, F1736

#### Budget, bidding and targeting

| Setting | Rule |
|---|---|
| Minimum budget | $5 USD average daily; below it you cannot publish a new draft or save budget updates |
| Total budget | Spread evenly across the campaign duration and not exceeded |
| Bid strategies | Maximize conversion value, Target ROAS, Maximize Conversions, Target CPA, Maximize Clicks |
| Scaling | If the campaign spends its full budget, Google suggests raising it |
| Targeting | Device targeting at campaign level; once published, language and location targeting cannot return to ad group level |
| Optimized targeting | Google recommends keeping it on; it also turns on demographic expansion (sensitive content must still follow age restrictions) |

[M] Worked example: a $5 daily budget over a 30-day campaign allows up to 5 x 30 = $150 of spend in a month at the minimum. [I]

Sources: F1672–F1676, F1678–F1680, F1773, F1774

#### Reporting and testing

- Channel reporting is available for every Demand Gen campaign; split reports with the segment by network option. [M]
- Summed asset clicks for an ad may be higher than the ad's actual clicks. A multi-campaign asset report exists only if you have one or more Demand Gen ads, and assets from dynamic product ads are not in asset reports. [M]
- The Viewable rate column shows "--" in the unsegmented view for Demand Gen and most Video campaigns; apply the Ad Format segmentation to see it. [M]
- Video experiments: conversion metrics need at least 100 conversions before differences between arms are calculated (Absolute Brand Lift excepted); click and view metrics have no minimum. Directional results can be seen from 70% confidence. [M]
- Uploading a video asset needs Editor, Editor (Limited), Manager or Owner rights on the YouTube channel, which must be connected to a Brand Account. [M]

Sources: F1685–F1688, F1775, F1741, F1742, F1661, F1662, F1501, F1540, F1694

#### Common mistakes

1. Supplying only one aspect ratio, so the system crops, when 1.91:1, 1:1 and 4:5 are all specified. [I]
2. Uploading a video under 10 seconds and expecting In-stream delivery. [M]
3. Editing in Editor or the API and unknowingly resetting format preferences. [M]
4. Stacking several themes in one ad against the one-theme recommendation. [M]
5. Treating summed asset clicks as ad clicks. [M]

Sources: F1713–F1715, F1727, F1539, F1683, F1687

### 2.11 Text customization and URL expansion

#### What text customization does

**Text customization** (formerly called Automatically created assets) is a setting that lets Google AI write extra headlines and descriptions for your ads. It builds them from the ad's own context: content from your domain, landing pages, existing ads, keywords and assets. Google customized text assets are generated from the ad-level final URL. They are checked and refreshed at least every 48 hours and can serve once generated. [M]

Why it behaves this way: the system can only rewrite what it can read. A landing page with limited content yields fewer generated assets, and a keyword-level final URL can still have the setting on but generation may be limited. A keyword-level final URL takes priority over the final URL set on the ad. [M]

It is not available for Shopping ads; shopping assets are created automatically only when a Merchant Center feed is attached. [M]

Sources: F1797, F1752, F1866, F1507, F1584, F1581, F1867, F1895, F1961, F1795

#### Where it is switched on and off

| Surface | How it is controlled |
|---|---|
| Search | Part of AI Max: text customization requires opting in to AI Max, and sits under the Asset optimization panel. It is enabled by default when AI Max asset optimization is opted in [M] |
| Performance Max | With text customization on, Performance Max may auto-generate assets when Google AI predicts better performance [M] |
| Legacy "automatically created assets" | A separate older setting; once disabled it cannot be turned back on and you must opt in again through AI Max [M] |

To turn it on or off in an existing Search campaign: [M]
1. Turn on the "Optimize your campaigns with AI Max" toggle in the AI Max panel (needed for an existing campaign).
2. Under Asset optimization, select the Text customization checkbox to enable it, or deselect it to turn it off.
3. Select Save.

It can be turned on or off during campaign creation or after, and you can view asset previews without opting in. [M] Previews are available in English, Spanish, Portuguese, Italian, French, German, Japanese and Dutch; most previews generate in under 30 seconds. [M] For the legacy setting on an existing campaign, use Edit, then Change automatically created assets settings, and select Off to use only assets you provide. [M]

Google recommends keeping text customization on in Search and Performance Max. [M]

Sources: F1757, F1859–F1862, F1798, F1561, F1749, F1753, F1783, F1869, F1870, F1873, F1872, F1761, F1762, F1760, F1508

#### What switching it off does

Turning off text customization automatically turns off Final URL expansion. Affected assets show as Removed and stop serving. Turning off the legacy feature also stops any assets it generated. [M] If you want fewer generated assets but not none, there are finer controls (below). [M]

Sources: F1801, F1805, F1871, F1579

#### Controls short of switching it off

- Text guidelines (a feature in a pilot) let you exclude terms, set a tone of voice and avoid concepts. If the guidelines block all potential assets, the preview prompts you to adjust or remove rules. [M]
- Remove customized assets in bulk from Assets in the Campaigns menu, filtered by Added by: Google AI. Customized assets carry a Google AI designation in Added by. Individual text assets can be paused, deleted or edited with the pencil icon in the asset report. One page says removal is possible only from asset group reporting; the pages differ by campaign type. [M]
- Combination reports show whether a combination contains Google customized text assets. [M]
- In custom experiments, remove these assets in the base campaign (removals sync to the treatment campaign if Sync is on); you cannot remove them directly in the treatment. In AI Max Experiments they can be removed directly. [M]

Sources: F1579, F1666, F1667, F1580, F1582, F1750, F1776, F1787, F1868, F1863–F1865

#### Final URL expansion

A **final URL** is the landing page people reach after a click. [**Final URL expansion**](14-glossary.md#final-url-expansion) is a setting that lets Google send the click to a different page on your domain, if the system judges that page more relevant to the search, and generate matching headlines and descriptions. [M]

Rules:

- It is an opt-in setting per campaign, available through AI Max for Search, and is on by default when you opt in to AI Max. [M]
- It needs text customization: it can only be used if text customization is on. [M]
- It needs a conversion-based Smart Bidding strategy (a bidding strategy that sets bids by predicted conversions) to work effectively, as do search term matching and text customization. [M]
- It is not supported when the only goals are store goals (store visits, contacts, direction clicks). [M]
- If AI Max is already on but expansion is off, tick the Final URL expansion checkbox under Asset optimization. [M]
- For Travel, the landing page is still the one in the feed. [M]

Tracking: before turning on AI Max, check that a dynamic landing page works with your tracking template. Use the plain lpurl tag when the URL has no tracking parameters so AI Max can use the dynamic page; a static tracking URL with no lpurl tag can send users to that static URL instead. [M] With a product feed attached, the campaign Final URL should match the Merchant Center account URL. [M]

Sources: F1751, F1755, F1785, F1794, F1837, F1833, F1832, F1763, F1800, F1796, F1790, F1793, F1835, F1846, F1820–F1822, F1874

#### URL inclusions and exclusions

| Control | What it does | Needs |
|---|---|---|
| URL exclusions | Block landing pages that expansion selects automatically (Campaigns, Settings, AI Max) | AI Max on, text customization and Final URL expansion on |
| URL inclusions | Add URLs that expansion did not capture; with inclusions alone the ad group uses only the specified URLs as dynamic landing pages | Search term matching, text customization and Final URL expansion on |
| Both on | The chosen URLs plus URLs Google expects to perform best can be used | As above |

[M] "URL Contains" rules in AI Max match exact words, not partial strings. If AI Max is turned off, existing inclusions and exclusions are ignored. After upgrading to AI Max, legacy page title and page content URL rules become read-only. [M] Custom labels in a page feed select feed URLs: with expansion off, use them for ad-group inclusions; with expansion on, for campaign-level exclusions or ad-group inclusions. Page feeds require text customization to be on. [M]

Sources: F1826, F1806, F1807, F1840–F1843, F1803, F1804, F1808, F1809, F1810, F1811, F1814, F1844, F1845, F1791, F1503

#### Pinning conflict

Pinned assets (assets locked to a position in a responsive search ad) are not used when expansion picks a more relevant URL, and not used when URL inclusions are enabled. To always use pinned assets, turn off both Final URL expansion and URL inclusions. [M]

Worked example: an ad pins headline 1 to "Official Store". With expansion on and a query that sends a click to another page, that pin is ignored; with expansion and inclusions both off, headline 1 always shows. [I]

Sources: F1802, F1818, F1838, F1839

#### Account-level automated assets

Separately, Google creates assets such as dynamic sitelinks, dynamic callouts, dynamic structured snippets and automated promotions only when predicted to improve results. [M]

| Asset | Behaviour | How to turn off |
|---|---|---|
| Dynamic sitelinks | Show only when expected to boost performance, alongside or instead of manual sitelinks; not charged when shown, only on click-through | Account-level automated assets, Advanced settings, Dynamic sitelinks card, Off, Save. This turns off all dynamic sitelinks in the account; a paused one can be re-enabled |
| Dynamic callouts | Created automatically, no setup, shown when expected to help | Advanced settings |
| Dynamic structured snippets | Appear only if the ad is eligible and the landing page has a matching category | Opt out is possible, not recommended |
| Automated promotions | Sourced from active website deals; labeled Google AI in Added by | Set the Automated promotions dropdown to Off |

[M] Exclusions in Dynamic App Links do not stop sitelinks or Final URL expansion traffic; those are managed separately in Google Ads. Adding assets often costs less per extra click than moving up an ad position. [M]

Sources: F1936, F1938, F1572, F1898, F1897, F1900, F1901, F1899, F1916, F1917, F1909–F1911, F1886–F1888, F1611, F1856, F1940

#### Ad customizers and keyword insertion (text you control)

Customizers change any part of ad text except the URL, and automatic customizer text updates do not reset performance data. They cannot be used in the Final URL field. An account can create at most 40 ad customizer attributes. Files must be correctly formatted (CSV or UTF-8) with all required fields. To add dynamic text type a brace { and choose a type. Keyword insertion can correct misspellings or show default text; a landing page URL must support dynamic text or keyword insertion must be left out. [M]

Sources: F1902, F1903, F1927, F1764, F1739, F1913, F1929, F1930

#### Common mistakes

1. Switching text customization off to remove a few bad assets, which also disables Final URL expansion; use text guidelines or remove assets individually. [M]
2. Expecting pins to hold while expansion or inclusions are on. [M]
3. Using a static tracking URL with no lpurl tag. [M]
4. Not checking Added by after launch. [I]

Sources: F1801, F1579, F1802, F1818, F1838, F1822, F1582

### 2.12 Further creative rules and limits from related help pages

The help pages used for the earlier sections of this module also state a number of smaller rules that fit no single section: text limits for some ad formats, video length definitions, customizer and countdown mechanics, promotion dates, lead forms and assistant tools. They are collected here so nothing a learner needs is lost. Where a rule belongs to a topic covered earlier (video, text customization, extension-style assets, generative tools), the topic is named so you can read it alongside that section.

#### Text and logo limits stated on separate pages

The help pages give these character limits and image rules. Several limits come from pages that describe one specific ad format; where the page does not make clear which format, this is noted so you do not apply the limit to every ad.

| Item | Limit or rule | Notes |
|---|---|---|
| Short description | Up to 60 characters; you add one [M] | The page does not name the campaign type in the material available |
| Long headline | 90 characters or fewer [M] | The page lists it as a long headline limit |
| Headline 1 and Headline 2 | 30 characters each, or 15 for double-width languages [M] | A **double-width language** is one whose characters take twice the space of Latin letters, such as Chinese, Japanese or Korean; the limit is halved because each character is wider [I] |
| Business name | 25 characters, or 12 for double-width languages [M] | Must be spelled and capitalized exactly as you want it, because it is shown exactly as entered [M] |
| Description line 1 and line 2 | 90 characters each, or 45 for double-width languages [M] | The page that lists these does not name the format in the material available |
| Headline and description as two lines | Headline up to 2 lines of 40 characters; description up to 2 lines of 35 characters [M] | The page that lists this does not name the format in the material available |
| Logo | Must be easy to recognize and read at small sizes [M]; a logo with a transparent background may appear on a white background in most ads [M] | Check the logo on white before uploading |
| Product images | Avoid showing products over digital composite backgrounds, including plain white ones [M] | |
| Video length (general) | Ideally under 20 seconds [M] | A recommendation on the page about video creative, not a limit |

A limit counted in characters is not a limit counted in words, and the double-width halving matters when you translate copy for those languages [I].

Sources: F2074, F2210, F2192–F2196, F2213, F2182, F2178, F2047, F2268, F2177

#### Extension-style assets: sitelinks, promotions and automated promotions

**Sitelinks** (extra links under an ad that go to other pages of your site) are optional. The help pages say 6 or more are recommended and up to 20 are allowed [M]. To customize sitelinks for individual campaigns, aim for at least 6 sitelinks per campaign [M]. One page states that raising sitelinks per campaign to 6 can give up to 3.5% more conversions on average at a similar cost per conversion [M]. That is the platform's own average, not a promise for any one account.

When an ad is assembled from several text pieces, at least one headline and one description are selected for every combination that is shown [M]. Google also recommends specific calls to action over generic ones, and says a promotion or product named in an ad should also appear on the landing page [M]. The ad description should match the headline so the ad reads as one message, and the landing page should show the promoted products or offers and be easy to navigate [M]. For mobile landing pages, an offer promised in the ad should be prominent [M].

#### Promotions: occasions and date ranges

A **promotion** asset shows a sale or offer, such as a percentage off, with its dates. When you attach an **occasion** (a named event such as Black Friday), you can narrow the date range but cannot choose dates outside the occasion's own range [M]. The following occasions have no fixed range ("Any"): Back to school, Mother's day, Father's Day, Independence Day, National Day, End of Season, Winter Sale, Summer Sale, Fall Sale, Spring Sale, Ramadan, Eid al-Fitr and Eid Al Adha [M]. The others are fixed:

| Occasion | Allowed range |
|---|---|
| New Year's | Dec 1 to Feb 28 |
| Boxing Day | Dec 15 to Jan 15 |
| Epiphany | Dec 15 to Jan 31 |
| Chinese New Year | Jan 15 to Mar 1 |
| Valentine's Day | Jan 15 to Feb 28 |
| Carnival | Feb 1 to Mar 31 |
| Women's day | Feb 15 to Mar 31 |
| Passover | Feb 15 to May 1 |
| Easter | Mar 1 to Apr 30 |
| Songkran (Thai only) | Mar 15 to May 1 |
| Parent's Day | Apr 15 to Aug 1 |
| Labor Day | Apr 15 to Sep 15 |
| Rosh Hashanah | Aug 15 to Nov 1 |
| Diwali | Sep 1 to Dec 1 |
| Navratri | Sep 15 to Oct 31 |
| Halloween | Oct 1 to Nov 15 |
| Singles Day | Oct 15 to Nov 30 |
| Black Friday | Oct 15 to Dec 15 |
| Cyber Monday | Oct 15 to Dec 15 |
| Christmas | Nov 1 to Jan 15 |
| St. Nicholas Day | Nov 1 to Dec 31 |
| Hanukkah | Nov 15 to Jan 31 |
| Year-end Gift (Japanese only) | Nov 1 to Dec 31 |

All ranges above are from the help page as of December 2026 [M]. Labor Day is not available in Dutch, Norwegian, Hebrew or Japanese, and Halloween is not available in Malay, Polish or Hebrew [M]. Worked example: a Black Friday promotion can start no earlier than Oct 15 and end no later than Dec 15, so a sale running Nov 20 to Nov 30 is allowed and one ending Dec 20 is not [I].

**Automated promotions** let the system create promotion assets for you. They require that no manual promotions are running on the campaign, and the campaign must comply with the standard advertising policies [M]. The system skips any campaign with a manual promotion running [M]. To opt in, set the Automated promotions dropdown under Advanced settings to On, which the page recommends [M]. If you need exact content, such as set start and end dates, upload promotions manually instead [M]. Promotions in a campaign should also appear on your website [M].

Sources: F2052, F2048, F2164, F2224, F2173, F2174, F2185, F2184, F2222, F2226–F2252, F2131–F2135, F2255

#### Ad customizers, countdowns and keyword insertion

These are the text-customization tools that complement section 2.11.

**Ad customizers** replace parts of an ad's text with values taken from data you upload, such as a price or product name. The Ad customizer option appears only after business data has been added to the account [M]. Feeds are uploaded through the Business Data section or Bulk Actions, and a feed stored in Google Sheets must be shared so Google can read it, for example with Google's service account or by public sharing [M]. Always start from the latest Google Ads template [M].

Rules for the customizer spreadsheet [M]:

1. Put attribute rows before customizer value rows.
2. In the template, leave rows 8 through 12 in columns A through C blank.
3. Name each custom attribute column `Customizer:` followed by the attribute name, without the data type.
4. When uploading, choose Preview to see how ads will change before you save.

**Countdowns** show the time left until an event. Type a brace in the text and choose Countdown from the dropdown [M]. If you leave the start blank, the countdown begins to show 5 days before the end date [M]. Use GLOBAL_COUNTDOWN when the event happens at one moment worldwide, such as the start of a sports match, so that every viewer sees the same end time [M].

**Keyword insertion** puts the searcher's matched keyword into your ad text. It works the same way on every match type [M]. Title case capitalizes the first letter of every inserted word; sentence case capitalizes only the first letter of the first inserted keyword [M]. The ad must still follow advertising policies after the keyword is inserted, and this applies also to keywords added from the add new keywords recommendation [M]. Keyword insertion cannot be used for Healthcare or Sexual Content [M].

**Tracking in URLs.** Tracking information goes in the tracking template field [M]. If the template uses the landing-page placeholder (lpurl), the parameters must be correct when lpurl is followed by `?`, `&` or `#`, which are the recommended forms; less common forms can cause 404 errors [M]. Note that a feed used for personalization must comply with the personalized advertising policy, and the products shown in preview mode are illustrative only [M].

Sources: F2176, F2165, F2166, F2167, F1977–F1980, F2179–F2181, F2146, F2207, F2208, F2206, F2145, F2209, F2168, F2075, F2076, F2211, F2212

#### Video formats, lengths and creative principles

This adds detail to section 2.7.

| Format | Length and behavior | Notes |
|---|---|---|
| Skippable in-stream | Viewer can skip only after 5 seconds [M] | |
| Non-skippable in-stream | 15 seconds or less on most inventory; 16 to 30 seconds only on Connected TV (the help page for non-skippable ads states the 30-second case); uses Target CPM bidding [M] | Both values are true, under different conditions |
| Bumper | Described as under 7 seconds on one page and 6 seconds or less on another; cannot be skipped [M] | The two wordings are close but not identical; the shorter figure is the safer one to design for [I] |
| Connected TV | Videos longer than 15 seconds are recommended for maximum reach [M] | |

**Shortform** videos are under 10 minutes and **longform** videos over 10 minutes [M]. Adding videos in different orientations gives better ad coverage [M]. The format that serves is decided by the auction, so you cannot choose it [M]. Where a skip button shows on certain TV ads, a QR code appears only when the Skip Ad button is shown, and only some TVs support this ad [M]. Connected TV ad previews must be viewed on a desktop device [M]. Auto end screens are currently available only for in-stream ads in mobile app install campaigns [M]. For interactive ads, clicks on certain parts of the ad are free [M]; a click that is rapidly repeated by the same viewer counts as a second click and is not charged [M].

**View rate.** TrueView view rate is views divided by impressions. Example from the help page: 5 views out of 1,000 impressions is 0.5% [M]. Impressions from bumper and non-skippable in-stream ads are not counted [M]. Audience retention data for bumper and non-skippable in-stream ads exists from April 2018 onward and shows only when certain data thresholds are met [M].

**Creative principles.** The help pages group video advice under three principles [M]:

- Attention: get to the story quickly, use engaging pacing and tight framing, and keep visuals bright, high-contrast and suited to all devices.
- Connection: feature people to tell the product story, keep the message simple and focused, and use emotional levers such as humor, surprise and intrigue.
- Direction: reinforce the on-screen call to action with voice-over so the next step is clear.

By objective: for awareness, use audio to get attention; for full-funnel, hook with audio, start with a mix of branding elements, finish with the product, and use calls to action throughout, becoming more direct as the ad goes on [M].

**Companion and thumbnail images** for audio and video content: thumbnails must be horizontal 16:9 at 1280 x 720 pixels (minimum 1280 x 640), in JPG, GIF or PNG, under 2MB for videos and under 10MB for podcasts; companion banners must be horizontal 5:1 at 300 x 60 pixels, in JPG, GIF or PNG, and under 150KB [M].

**HTML5 creatives.** A Google Web Designer ad whose environment is gwd-genericad or gwd-dv360 is rejected, and ExitAPI is not supported in Google Web Designer creatives [M].

**Masthead.** CPM Masthead (a reserved, high-visibility placement bought on a cost per thousand impressions basis) may require the account to be allowlisted, so contact your Google representative; after allowlisting the status can take time to become active [M]. Delivery may not be even across the flight days [M]. Over-delivered impressions are not charged, and if the budget is not fully spent you pay only for impressions served [M]. To guarantee delivery in a specific hour, use CPH Masthead [M]. A quote can be held for 14 days instead of being accepted immediately [M]. You can target specific devices but Device Models are unavailable [M].

Sources: F2189, F2190, F2191, F2095, F2112, F2139, F2097, F1967, F1968, F2267, F2188, F2144, F2225, F2186, F2187, F2171, F2172, F2053–F2062, F2110, F2111, F2006, F2007, F2039–F2046, F2041, F2042

#### Viewability (Active View)

**Active View** is Google's measurement of whether an ad could actually be seen. A regular ad is non-viewable when under 50% of its pixels are in view, and a large-size ad when under 30% [M]. Ads playing in an inactive tab or in picture-in-picture mode are reported as occluded (hidden), but overlapping windows cannot be detected because of operating system restrictions [M]. To see Active View metrics, add the Active View columns to your tables [M]. The viewable impression distribution is not the viewability rate [M], and you cannot calculate viewable CTR yourself because measurable impressions and clicks are not shown in the tables [M]. Raw viewability data is kept for 30 days [M]. Measurement through OMID (an industry standard for apps) works only if the ad or request declares OMID capability, and appears in MRC-accredited reports only with an IAB Tech Lab certified partner ID [M].

Sources: F2129, F2127, F2128, F2214, F2215, F2216, F2116, F2113, F2114

#### Seller ratings, store ratings and site visits

Clicks on seller ratings are not charged; clicks on the ad itself are charged as usual [M]. Store ratings may be withheld when the feedback is unrelated to the advertised product or ad [M]. Site visits (links to parts of the site shown with the ad) carry no charge, but ordinary charges apply to clicks on ads that show them [M]. They require a domain with at least 10,000 clicks in the last 30 days, an account with no policy violations, and a single-tenant domain or a unique subdomain that represents the business [M]. Meeting these does not guarantee site visits show [M].

Sources: F2217, F2223, F2138, F2083–F2087

#### Lead forms

A **lead form** is a form shown inside the ad so a person can give contact details without visiting your site. A campaign can have only one lead form [M]. The default optimization, More volume, uses fewer steps and may produce more leads with lower interest; More qualified uses more steps and may produce fewer leads with higher interest, and the choice can change cost per lead and lead count [M]. To make a campaign show only the lead form, choose Leads as the advertising objective and make Submit lead form (Google hosted) the only conversion goal; removing that goal stops lead form formats from serving [M].

Sources: F2103–F2109

#### App campaign creative behavior

App campaigns do not translate ads, so the language you target must match the ad language [M]. They use automated targeting and run ads in several formats across several networks [M]. Content you provide may be dropped, cropped or modified during serving, and original content may be added to or removed depending on placement [M]. Content pulled from a website is limited to pages with universal or app links to the app [M]. Recommendations are optional and need not be applied before publishing [M]. Custom details pages are currently only for App campaigns for installs that promote Android apps [M].

Sources: F2197–F2202, F2261, F2094, F2269

#### Generative and assistant tools

The conversational experience (the chat-style campaign builder) is still under development, cannot help with sensitive domains such as political content, celebrity endorsements, sexual content or gambling, and you remain responsible for checking that adopted suggestions are accurate and relevant before the campaign goes live [M]. Ask Advisor is a chat assistant opened from an icon marked Beta in the top-right bar; as of December 2026 it appears only for eligible accounts, is not available in manager (MCC) accounts, may have limitations, and can be asked to make changes such as setting a daily budget; always verify billing status, identity documents and appeal outcomes in Account Settings instead [M]. Ads in AI Overviews run only in English, on mobile and desktop, in the 12 listed countries; Google also recommends specific calls to action and landing pages that match the ad [M]. Google reports that shoppers who use AI platforms or features have 2.8x more touchpoints than those who do not, and that the average shopper had 10 touchpoints on the path to purchase in 2025 (a survey figure) [M].

Sources: F2049, F2050, F2051, F2077–F2082, F2175, F2173, F2174, F2136, F2137

#### Previewing creative

Landing page preview is on by default for new campaigns [M]. Copy link creates an encrypted preview link you can share with stakeholders [M].

Sources: F2066, F2012

## 3. Practitioner evidence

#### Assets and lead forms
Practitioner evidence in this section is thin: one opinion piece and one tool-neutral how-to guide.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Search Engine Journal, rundown article (opinion, no account data; date not stated) [P] | Platform ROAS figures may or may not include shipping and tax costs, so check how the number is calculated before reporting it. | An opinion, not a test; no account data. | No platform page found says what shipping or tax treatment applies; treat as something to verify in your own account. |
| Zapier, how-to blog post (vendor; date not stated) [P] | Lead forms are applied at the account level or campaign level only, not to individual ads or ad groups. | Describes the lead form extension. | Agrees with the platform's help page on lead form levels. [M] |

Sources: F139, F140, F74

#### Ad Strength
No practitioner facts for this section were found in the sources for this part.

#### Extension-style assets
Practitioner material is thin: one trade-press author gives advice after a Better Business Bureau callout removal, and one vendor walkthrough estimates setup time for lead forms. Neither includes account data.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Trade press author (Search Engine Journal), opinion after the Better Business Bureau (BBB) callout removal [P] | Advises adding at least six other structured callouts in the Assets tab to keep standing out | Opinion; no data; date not given in the source | An official page states that to replace BBB callouts you should select at least 6 other structured callouts in the campaign's assets tab [M] ([source](https://support.google.com/google-ads/answer/17213585?hl=en)); the pages also say assets show when predicted to help |
| Zapier (a software vendor) blog walkthrough [P] | Estimates a Google lead form extension takes about five minutes to set up | Opinion; walkthrough with no account data | No official page found gives a setup time; it is "new" information |

Sources: F820, F821

#### Smart Bidding and conversion setup for responsive display campaigns
The practitioner material in this part is a single trade-press article (Search Engine Journal) on bidding and tracking. It mostly repeats platform statements; its two numeric claims are opinion with no test data shown, so treat them as rules of thumb.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Search Engine Journal rundown, as of December 2026 | Smart Bidding's learning phase typically runs 7 to 14 days after a strategy change, longer for low-volume campaigns | Author's opinion; no test data shown | Partly consistent with the platform's 1 to 2 weeks, and up to 6 weeks |
| Same article | Smart Bidding's data threshold is typically 30 to 50 conversions in a 30-day window, varying by strategy | Author's opinion; no test data shown | No platform page found gives a conversion count threshold |
| Same article | Conversion events imported from GA4 (Google Analytics 4) into Google Ads default to secondary and must be promoted to primary to be used for bidding | Applies to imported GA4 events; the article quotes the platform | Supported in part by platform statements about primary and secondary goals |
| Same article | A secondary conversion action added to a custom goal is used for bidding in any campaign assigned that goal, overriding its secondary tag | Practitioner claim, not verified against Google documentation | An official fact says the same in substance; verify in your account |
| Same article | After Local Services moved into Google Ads, manual bidding and per-category target cost per lead are removed, leaving one campaign-level target CPA | Local Services campaigns only; quotes the platform | Not about display; relevant only if you run Local Services |

Sources: F1126–F1130

#### Generative AI for assets: measuring whether it helped
Practitioner commentary on measurement is thin. One trade-press piece describes a general method for proving a change had an effect, which applies to any generated-asset switch.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Trade press (Search Engine Journal), opinion, undated | Run incrementality tests: isolate campaigns to specific geographies and compare them with similar regions, or compare two time periods [P] | Method only; no test results given | The platform's reporting shows the impact of generated assets in the Added by column [M]; whether that impact is causal is not something that column settles [I]; no platform page found says an incrementality test is required |

Sources: F1660, F1509

#### Lead forms and Local Services callouts
The practitioner pages used here mostly repeat what the platform says. Treat the cost figure as an opinion with no data behind it.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Automation vendor blog (Zapier) [P] | Lead forms are shown only to users signed in to Google; verticals related to alcohol, gambling, healthcare and politics are not eligible; a form can include up to 10 questions | Quotes platform behavior; no date given | A platform page states that sensitive verticals and sub-verticals are not eligible for lead forms [M] ([source](https://support.google.com/google-ads/answer/9423234?hl=en)); no platform page used here states the signed-in rule or the 10-question limit, so check the current lead form policy before relying on them |
| Same source [P] | Cost per click for lead form ads may range from a few cents to several dollars | Opinion; no account data; varies by industry and competition | Not covered by any platform statement |
| Trade press (Search Engine Journal) [P] | Callouts from the Better Business Bureau are no longer supported for Local Services campaigns after they move into Google Ads | Quotes the platform; Local Services moves start in August 2026 for select US home and storefront service advertisers, with non-US accounts and remaining categories scheduled for 2027 | Agrees with the platform statement it quotes |

Sources: F2295, F2296, F2297, F2298, F2289, F2285, F2286

## 4. Field hypotheses (untested)

#### Writing copy for asset-based ads
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google AI advisor answer (AI assistant, date not stated) [A] | Distinct value propositions, calls to action and audience solutions work better than repeating keywords across assets. | Build two ad versions in an ad variation: one with varied angles, one with keyword-repeating text; compare conversions after the test period. | Partly supported: the help pages ask for headlines that do not repeat the same or similar phrases (see 2.2). |

Sources: F138

#### Ad Strength and text rules (AI-assistant answers)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google AI advisor answer (AI assistant, date not stated) [A] | Ad Strength recalculates when headlines, descriptions or keywords are added or edited, but ignores real-time bids, user context and landing page quality. | Note the rating, change one headline, and see whether the rating changes; separately, compare a Poor-rated and Excellent-rated ad's conversion rates in the same ad group. | Partly supported: the help pages say to aim for Good or Excellent by adding unique text, but no page found says what the rating leaves out. |
| Google AI advisor answer (AI assistant, date not stated) [A] | Supplying many distinct headlines and descriptions lets Google AI test more combinations across search terms. | Compare impression counts per asset in the asset report before and after adding 5 distinct headlines. | Agrees with the help pages. [M] |
| Google AI advisor answer (AI assistant, date not stated) [A] | Performance Max asset groups need at least 3 headlines (up to 15, 30 characters), 1 long headline (up to 5, 90 characters), and at least 2 descriptions (up to 5, 90 characters). | Open a new asset group and see which counts the editor accepts. | The headline and long headline numbers agree with the help pages. The description claim was first stated as 2; the platform's pages differ (2 or 3), see the text-limits table in 2.1. |

Sources: F454, F455, F456, F457, F458, F228

#### Ad Strength: AI-assistant answers
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google AI advisor answer, as of December 2026 [A] | Ad Strength does not directly affect ad delivery, serving eligibility, Quality Score or Ad Rank in live auctions; it is diagnostic guidance | Run two RSAs in the same ad group, one Poor and one Good, with similar assets quality otherwise; compare impression share and click-through rate (CTR, clicks divided by impressions) over the same dates | Matches the Ad Strength help pages; conflicts with the limited-impressions page |
| Google AI advisor answer, as of December 2026 [A] | A Performance Max asset group cannot reach Excellent without high-quality native video uploaded in several orientations | Build one group with its own horizontal, square and vertical videos and one without; compare the rating | The help pages require own horizontal, square and vertical videos for Excellent; the "high-quality" wording is not on those pages |

Sources: F641, F642, F496, F626, F627, F468

#### Call-only campaign migration
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google AI advisor answer, unverified, before February 2027 [A] | Affected call-only campaigns must move to responsive search ads paired with call assets | Check the campaign list for remaining call-only ads and rebuild them as RSAs with call assets before the date | Matches the help pages on call-only deprecation |

Sources: F819, F679, F681, F682

#### Creative testing and asset groups
Both claims come from creator videos found through NotebookLM, an AI notebook tool; they are claims to test, not advice.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "Search Themes Best Practices For Pmax Audience Signals", as of December 2026 | Testing audience data segments across duplicate asset groups for two weeks finds the top-performing customer segments | Run two or more duplicate asset groups that differ only in audience signal; record conversions per group at 2 weeks and again at 4 weeks; see whether the ranking changes | Contradicts the platform's guidance, which says to allow 3 to 4 weeks before optimizing the creative mix |
| Video "The PMax Lie: Why Audience Signals Feel Like Control (But Aren't)", as of December 2026 | Create a new asset group only when you have distinct creative assets, since one set of assets needs only one asset group | Compare an account with one pooled asset group against split groups that use the same assets; check whether the split groups spend and learn more slowly | No platform page found says this directly; the platform does say new creative for a limited-period campaign should go in a new campaign |

Sources: F1131 (with its ruling), F1132

#### Video creative and asset counts (AI-assistant answers)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google AI advisor, 2026 | Unique, intent-aligned copy improves expected click-through rate and ad relevance, which feed Ad Rank. [A] | Run two ads in one ad group, one with generic copy and one matched to the search intent, and compare CTR after the 2 to 3 week wait. | Partly supported; the platform has not published it as a rule. |
| Google AI advisor, 2026 | At least 15 images (5 landscape, 5 square, 5 portrait) plus at least 2 logos in square 1:1 and landscape 4:1. [A] | Compare an asset group at that count with one at the recommended minimum, one theme at a time. | Partly supported: the pages give image and logo caps and recommend 4 or more per required shape, not this total; the advisor itself calls it a recommendation, not a minimum. |
| Google AI advisor, 2026 | Cover vertical 9:16, horizontal 16:9 and square 1:1 video orientations. [A] | Add one missing orientation to a single ad group and compare Shorts and in-stream conversions. | Partly supported; the official recommendation is the same. |
| Google AI advisor, 2026 | Structure video creative around Attention, Branding, Connection, Direction. [A] | Score existing videos against the four principles, then compare watch rates. | Matches the official page. |
| Google AI advisor, 2026 | Performance Max asset groups require 1 business name up to 25 characters; at least 1 square image, up to 20. [A] | Check the asset group editor for the requirement and error messages. | Matches the single-image business-name limit; the image rule matches the official statement that square images are required. |
| Google AI advisor, 2026 | A minimum of 1 landscape image (1.91:1), up to 20. [A] | Create an asset group with square only and see whether it is accepted. | Conflicts with nothing once scoped: Performance Max asset groups require horizontal 1.91:1 and square 1:1 images, 4 or more of each recommended, up to 20; for Search image assets only square is required and landscape is optional but recommended. |
| Google AI advisor, 2026 | Uploading video is optional to launch but highly recommended. [A] | Launch two asset groups, one without video, and compare serving surfaces. | Matches the official statement that no assets are required. |
| Google AI advisor, 2026 | At least 5 native videos per asset group. [A] | Compare an asset group with 5 videos against 1 to 3. | Not a published rule; the pages recommend 1, 3 or one per orientation, and the advisor labels it a recommended standard. |

Sources: F1349, F1350, F1351, F1352, F1493, F1494, F1495, F1496, F1497

#### Creative structure and Demand Gen (video-creator claims)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video on asset-group audience signals (account data via a notebook summary) [S] | Several asset groups with identical creative and different audience signals waste money through duplication | Run two asset groups with identical assets and different signals against one asset group; compare cost per result over equal periods | No platform page found says this; the platform recommends diverse creative assets [M] |
| Creator video, own test (via a notebook summary) [S] | Image and video creative in Demand Gen can reach users searching for low Quality Score keywords outside active search | Compare Demand Gen conversions on a query-aligned audience with a control that excludes it | No platform page found says Demand Gen reaches such users |

Sources: F1746, F1747, F1612

#### Ad Strength and assistant answers
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google AI advisor answer (AI assistant) [A] | An ad rated Poor or Average is not penalized or restricted from entering or winning auctions | Run two ad versions with different ratings in one ad group for several weeks and compare impression share and conversion rate, using your own data | Matches the platform's explanation of Ad Strength as a guide, as described in section 2.3 |
| Google AI advisor answer (AI assistant) [A] | Provide at least one short description of up to 60 characters | Add one, then check the Ad Strength message and asset report | The 60-character short description limit is stated on a help page |

Sources: F2283, F2284, F2074

## 5. What is not known

- For standard Search RSAs, the minimum counts differ between pages (1 headline and 1 description; 2 headlines and 1 description; 3 headlines for mobile app RSAs). No platform page found says which one the interface enforces.
- One help page gives an 80-character description limit with sentence-case advice, while others give 90; the 90 figure is used throughout, and the 80 figure may be an older text ad rule.
- One page lists "Search ad" headlines of at most 25 characters (1 to 20 required, 4 recommended) in a business-information context; no page found explains what format that describes, so it is not used.
- No platform page found says how many combinations an RSA actually tests, or how it ranks them; the 32,760 figure is only the arithmetic upper bound.
- No platform page found says which exact number of RSAs per ad group the interface allows beyond the recommendation of 2 to 4 and the Google internal data on 1 to 3 ads.
- Whether lead forms also work in Display or video campaigns: a platform page states that lead forms can be added to Search, Video and Display campaigns [M] ([source](https://support.google.com/google-ads/answer/2453998?hl=en)); whether newer pages that do not list Display change this is unconfirmed.
- No platform page found says whether a pinned asset can also appear in another position.
- No platform page found lists every asset type for every campaign type in one table; the table above is assembled from separate pages.
- No platform page found gives the minimum Ad Rank at which additional assets begin to show, or how many assets each position receives.
- No platform page found says how many days "several weeks" of zero impressions should be before an asset is replaced, beyond the 2–3 weeks to wait after editing.
- No platform page found explains how shipping and tax are treated in ROAS columns; one practitioner says it may vary.
- Performance Max description minimum: the platform's own pages disagree (2 on "How asset groups work" and "About text assets for Performance Max campaigns"; 3 on "Best practices for text assets in Performance Max campaigns").
- The Demand Gen page for single image ads lists a row labelled "headlines" for the description limit of 90 characters; the 90-character figure is therefore taken as the description limit. [I]
- No page found says how Ad Strength is computed (weights, thresholds) beyond the inputs listed above.
- The help pages disagree on whether low Ad Strength reduces Ad Rank and impressions (answer 12092760 says yes; answer 9921843 says no); unresolved.
- Poor-to-Excellent gain on RSAs is given as 15% on one page and 12% on another; no page explains the difference.
- Video length for Performance Max: one page says longer than 10 seconds is required, another says 10 to 60 seconds; the 3-minute figure belongs to the page on image and video ad strength.
- Which ad types the image and video ladder page covers is not stated in the facts available.

**Extension-style assets (2.4):**

- No page found gives character limits for callouts or the list of structured snippet headers.
- No page found says which asset types are charged beyond the sitelink, price, promotion, local click and structured snippet statements above (call, message and callout cost wording not found).
- The pages found do not say how many assets of each type may sit at each level (account, campaign, ad group), except the sitelink and call asset counts above.
- A platform page states that to get an email notification for every lead you enter one or more email addresses under the Notifications section during lead form asset setup [M] ([source](https://support.google.com/google-ads/answer/17051188?hl=en)); lead form asset limits and the other setup steps are not in the sources for this part; only the practitioner estimate of five minutes.
- The date on which Google removed the Better Business Bureau callout is not given in the source found.
- Whether low-rated sites or fewer than 100 reviews can still earn a store rating is not stated beyond "most merchants ... about 100".
- The responsive display description limit: one help page says 90 characters, another says 80, and no page found explains the difference.
- How long automated bidding needs to learn: help pages give 1 to 2 weeks (up to 6), 1 to 2 business days or longer, and 1 to 2 conversion cycles; no page found says which applies to Display campaigns.
- A help page states a Smart Bidding campaign needs at least 50 conversions to build a foundational understanding of successful impressions [M] ([source](https://support.google.com/google-ads/answer/16797388?hl=en)).
- No platform page found says how Google chooses among combinations of responsive display assets, or how many layouts a single ad produces.
- The 10 to 50 times target CPA budget guidance was found on a page for a different campaign type; no Display-specific figure was found.
- Uploaded Display ads accept only non-animated .gif images (along with .jpg and .png), up to 20 image assets per ad and 150 KB each, so animated GIF image ads are not allowed [M] ([source](https://support.google.com/google-ads/answer/17140672?hl=en)) (see 2.5).
- No platform page found gives pixel minimums for Search image assets.
- The help pages do not agree on the in-stream headline limit (30 versus 40 characters), the engagement threshold for Shorts (5 versus 10 seconds), the image cap per Performance Max asset group (15 versus 20) or the video cap (5 versus 15). No page found says which applies where they overlap.
- The page listing square 1:1 and vertical 2:3 video with "any length, preferred 30 seconds, 1 to 5 videos" does not say, in the material available, which campaign type it covers.
- The SD minimum of 640 x 480 horizontal and 480 x 640 vertical does not match the stated SD vertical ratio of 2:3 (480 x 640 is 3:4) [I]; no page found explains this.
- The page that mentions uploading a vertical video so it can be eligible for Shorts gives an unclear length ("less than 10 to 60 seconds"); the exact rule is not known.
- No page found defines each of the four ABCD principles beyond their names and the Shorts pointers; the evidence behind the 30% and 17% lift figures and the 20%, 35%, 40% and 45% figures is not published with conditions.
- The sentence that video ads across Google surfaces are available only in the US and Canada is not scoped to a product.
- The one-click video-enhancement A/B experiment is described as upcoming; its availability as of December 2026 is not confirmed.
- The "coming months" timing for removal of content targeting in video conversion campaigns is not dated.
- A help page states generative asset creation requires the Google Ads interface set to English, Dutch, French, German, Italian, Portuguese or Spanish [M] ([source](https://support.google.com/google-ads/answer/14150602?hl=en)); no platform page found lists the regions where AI labels are legally required.
- Pages disagree in scope on which languages text customization covers (all languages, English assets only, English in the US and UK); the pages do not explain whether these are separate features.
- The pages give 5 product images for the Asset studio prompt box and 1 or 2 for Generate product imagery; whether the second is a subset of the first is not stated.
- No page found says which campaign types accept Image-to-Animation clips.
- The conversational assistant's accuracy is not quantified.

**Demand Gen creative (2.10):**

- No platform page found gives a minimum video resolution for Demand Gen, only recommended sizes.
- A help page states the available brand controls differ between Performance Max and AI Max for Search because different campaign types have different scopes [M] ([source](https://support.google.com/google-ads/answer/18176902?hl=en)).

**Text customization and URL expansion (2.11):**

- Pages disagree in scope on where customized assets can be removed (Assets menu filtered by Added by, the asset report, asset group reporting only); the pages do not say which applies to each campaign type.
- For Search ads, a help page states the final URL is optional for responsive search ads, with a limit of 2,048 characters [M] ([source](https://support.google.com/google-ads/answer/17092074?hl=en)).
- No platform page found states how often generated text is rewritten per query, only that it is refreshed at least every 48 hours.
- The help pages used here give different character limits that belong to different ad formats: responsive Search ads use 30-character headlines, 90-character descriptions and 15-character URL path fields [M] ([source](https://support.google.com/google-ads/answer/6167114?hl=en)); skippable in-stream video headlines are 40 characters [M] ([source](https://support.google.com/google-ads/answer/17141078?hl=en)); in-feed video long headlines are 90 characters and the business name is 25 characters [M] ([source](https://support.google.com/google-ads/answer/17141078?hl=en)); it is still not clear which format uses the 35-character limit. Check the format's own page before writing copy.
- Bumper ads are described as under 7 seconds on one page and 6 seconds or less on another; a help page states bumper ads are 6 seconds or shorter, so a 6.5-second video exceeds the limit [M] ([source](https://support.google.com/google-ads/answer/14442864?hl=en)).
- No platform page found states the lead form limits cited by the practitioner source (signed-in users only, excluded verticals, 10 questions), nor any typical cost per click for lead form ads.
- The conversational experience and Ask Advisor are described as under development or in beta; their features and eligibility may change after December 2026.

## 6. Check yourself

1. A teammate says an account-level sitelink "does not show" on one campaign, although it is enabled. Where do you look first, and why?
   **Answer:** Check the levels. An asset can be attached to the account, a campaign or an ad group, and a more specific level takes over silently; for example, if sitelinks are set at ad group level the campaign and account ones are not used until the ad group ones are removed. Also check that the asset and campaign are Enabled, that at least 2 sitelinks exist for the device, and that the ad reaches the minimum Ad Rank, since assets show only when predicted to help.

2. You pin one headline to position 1 in a responsive search ad with 15 headlines and 4 descriptions. What does that do to the number of possible combinations, and when is pinning justified?
   **Answer:** The ordered combinations fall from 32,760 to 2,184, about 7%. Pinning reduces the combinations and the text that can match searches, so it is not recommended for most advertisers. Pin only 1 or 2 essential headlines when a campaign needs consistent messaging, or when legally required text must appear in every ad (pin it to headline position 1, headline position 2 or description position 1).

3. An ad is rated Poor. Does that rating stop it from entering auctions, and what should you do about it?
   **Answer:** The Ad Strength pages say the rating is not used in Ad Rank or Quality Score and does not directly affect eligibility, so it is a guide, not a penalty. One other help page says low Ad Strength can reduce Ad Rank and limit impressions, so the pages disagree. The safe reading is that more varied assets give the auction more combinations to pick from. Use the rating to see which asset to add next (unique headlines and descriptions, at least 6 sitelinks, at least 4 unique images), but judge by your own conversion data.

4. Why should you avoid filling headline slots with near-duplicate text to reach Excellent?
   **Answer:** The rating counts diversity, and the pages ask for unique headlines that do not repeat the same or similar phrases. Near-duplicates give the system nothing to test, and the pages say quality matters more than quantity once you reach Excellent across distinct ads.

5. You upload a 3 MB square logo that works in Performance Max. What happens in Demand Gen, and why?
   **Answer:** It is rejected. The Demand Gen logo file limit is 150 KB, far below the 5120 KB limit for Performance Max and responsive display logos. Specifications differ by campaign type, so check each one before reusing a file.

6. Why does the platform ask for vertical, square and horizontal video, and what is the risk of uploading only a horizontal one?
   **Answer:** Slots on YouTube and Google have different shapes, and a slot can only be filled well with a matching shape. With only horizontal video, some slots such as Shorts cannot be served well. Google may resize a landscape video, but the platform says to upload at least one video of each orientation and still upload at least one video yourself. Google also reports that adding one video of each orientation gave up to 20% more YouTube conversions than horizontal alone; this is the platform's own average, not a promise.

7. After switching text customization off to get rid of a few poor generated headlines, a Search campaign's landing pages change and pins behave differently. What went wrong?
   **Answer:** Turning off text customization automatically turns off Final URL expansion, and affected assets show as Removed and stop serving. To remove only some assets, use text guidelines or remove individual customized assets (filtered by Added by: Google AI). Separately, pinned assets are not used while Final URL expansion or URL inclusions are on; to always use pins, turn off both.

8. A new Performance Max asset group has no video and you do not check it. What can Google do, and what is the check?
   **Answer:** Google may auto-generate one or more videos from the asset group's assets, and these can show a different product than the landing page. Upload your own videos in several orientations, restrict the landing page or use product filters so products match, and review automatically added assets in the asset report, where Google AI assets are labelled in Added by.

9. A headline reads "Free Shipping on Orders Over $50" and a Japanese headline has 16 characters. Which fit a 30-character headline limit?
   **Answer:** The English one has 32 characters and does not fit; "Free Shipping Over $50" at 22 does. In Korean, Japanese and Chinese each character counts as 2, so the 16-character Japanese headline counts as 32 and does not fit, while a 12-character one counts as 24 and does.

10. You edited several low-performing assets yesterday and want to replace more today. What do the pages advise?
    **Answer:** Wait. The pages say to wait 2 to 3 weeks after editing assets before deciding to replace more, and to give creative several weeks (3 to 4 for Performance Max) to develop. Avoid changing high-performing assets while the campaign is learning, because replacing too fast removes the data you need to judge the replacement. Asset-level numbers are also only directional, since an asset always shows with others.

## 7. Connects to

- [01 — Auction and delivery](01-system-model.md): Ad Rank decides whether extra assets show at all, and Ad Strength is not an input to it.
- [03 — Campaign types and structure](03-campaign-structure.md): asset groups, campaign types and the structure the assets sit in.
- [04 — Bidding and budget](04-bidding-budget.md): Smart Bidding and conversion tracking set how well automatic text and URL features can work.
- [05 — Targeting](05-audiences.md): keywords and match types feed keyword insertion and the keywords in your headlines; audience signals sit beside asset groups.
- [07 — Commerce](07-catalog-commerce.md): a product feed generates assets and affects which images and promotions serve.
- [09 — App campaigns](09-app.md): app assets, image and video requirements and App campaign creative behaviour.
- [11 — Diagnostics](11-diagnostics.md): recommendations and troubleshooting for assets that do not show or perform.
- [20 — Awareness and reach](20-awareness-reach.md): video formats, creative principles and measures of watching carry over to reach campaigns.

## 8. Changelog

What changed in this module after its first check, newest first.

| Date | What changed | Where |
|---|---|---|
| 2026-12-16 | Sub-sections 2.4, 2.10 and 2.11 sat after section 5; moved back into section 2. Their "not known" bullets stay in section 5 under the sub-section name. The move reworded nothing | 2.4, 2.10, 2.11, 5 |
