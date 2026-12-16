# 22 — Placements and brand safety

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (1 statement that said something was not known corrected from platform pages) · Corrected on: 2026-12-16 (Enhanced CPC marked as ended; see section 8)

**Where this sits:** This module comes after you know how campaigns are structured, who they target and what the ads look like. It answers a different question: once an ad is live, where does it actually show, what is it shown next to, and are you paying for real attention? It then points ahead to reach and awareness work, where these controls matter most.
**Read first:** [03 — Campaign structure](03-campaign-structure.md), [05 — Audiences](05-audiences.md), [06 — Creative and assets](06-creative.md)
**After this you can:**
- Choose between targeting a place and excluding a place, and apply either at the right level.
- Set content suitability for an account and say what each control can and cannot guarantee.
- Read the placement and suitability reports without over-trusting them, including for Performance Max.
- Explain what happens to invalid traffic before and after the bill, and where to see the credit.
- Say what viewability means and how it changes what you pay with viewable CPM bidding.

## 1. The idea in plain words

Imagine you hire a billboard company. You tell them who you want to reach, and they put your poster up wherever those people walk past. Most spots are fine. A few are next to things you would rather not be associated with, and a few are places where nobody really looks.

Google's ad network works a bit like that, except the "billboards" are millions of websites, apps and videos owned by other people. When you run Display or video ads, your ad can land on any of them. Sometimes you pick the spots yourself. Often the system picks them for you, because that is how it finds people who might buy.

So the work in this module is about keeping some control. You can name places you want, or name places you never want. You can tell the account how cautious to be about the content around your ads: a bank might want a very quiet neighbourhood, while a game studio might not mind a louder one. Every restriction has a price, because fewer allowed places means fewer people to reach and often a higher cost to reach them.

Then comes the checking. Google gives you reports on where ads ran, but those reports have gaps, and one of them is built for brand safety only, not for judging results. Google also filters out clicks it decides are not genuine, and credits you if it finds more later, though the credit shows up in billing rather than in your campaign screens.

Last, there is the question of whether anyone could have seen the ad at all. An ad at the bottom of a page that nobody scrolled to has still been "served". Google has a rule for what counts as a fair chance to be seen, and one bidding option lets you pay only for ads that meet it.

A beginner should care because this is where money quietly leaks: into places that do not fit the brand, clicks that were never real, and impressions that were never seen. None of it is obvious from a campaign's headline numbers.

### Key terms used in this module

- [**Display Network**](14-glossary.md#display-network): the big pool of websites, videos and apps owned by many publishers where Google Ads can place ads; Google's pages give several different sizes for it, so treat the counts as marketing figures. [M]
- [**placement**](14-glossary.md#placement): a specific site, video, channel, app or app category where an ad can appear. [M]
- [**targeting setting**](14-glossary.md#targeting-setting): the mode that restricts an ad group so ads show only on, or to, the criteria you selected. [M]
- [**observation setting**](14-glossary.md#observation-setting): the mode that leaves reach unchanged and only reports how the selected criteria perform. [M]
- [**exclusion**](14-glossary.md#exclusion): an instruction that stops ads from matching a placement, topic or keyword; it can be set at account, campaign or ad group level, with account level overriding the others. [M]
- [**placement exclusion list**](14-glossary.md#placement-exclusion-list): a saved list of exclusions you apply to many campaigns or accounts instead of re-entering them. [M]
- [**content suitability**](14-glossary.md#content-suitability): the account settings that control which kinds of content your ads may appear next to; brand safety is the floor, suitability is the brand-specific level above it. [M]
- [**inventory type**](14-glossary.md#inventory-type): the broadest content suitability setting, named Maximum, Moderate or Limited for Video and Display. [M]
- [**Performance Max**](14-glossary.md#performance-max): a campaign type that spreads one set of assets across several Google channels, so places cannot be chosen up front. [M]
- [**Demand Gen**](14-glossary.md#demand-gen): Google's campaign type that runs ads across YouTube, Discover, Gmail, Maps and the Display Network, and the one that new Display campaigns are being moved into. [M]
- [**video partners**](14-glossary.md#video-partners): websites and apps outside YouTube that show Google video ads, listed in settings as Video partners on the Display Network. [M]
- [**Search Partner Network**](14-glossary.md#search-partner-network): a set of non-Google sites that can show search ads next to search results. [M]
- [**bid adjustment**](14-glossary.md#bid-adjustment): a percentage by which a bid is raised or lowered, for example for a device, location or placement. [M]
- [**invalid traffic**](14-glossary.md#invalid-traffic): clicks, impressions or other interactions that Google decides should not be paid for; the full detection rules are confidential. [M]
- [**viewability**](14-glossary.md#viewability): whether an ad had a fair chance of being seen, not whether anyone looked; for Display, at least 50% of its area on screen for at least 1 second. [M]
- [**Active View**](14-glossary.md#active-view): the name this module uses for Google's viewability measurement. [I]
- [**viewable CPM (vCPM)**](14-glossary.md#vcpm): a bid on each 1,000 viewable impressions, where you are not charged for impressions that were not viewable. [M]

## 2. Mechanics

### 2.1 Display campaigns

#### What the Display Network is
A **Display campaign** shows ads on websites, videos and apps that are not Google Search results pages. The pool of those places is called the [**Display Network**](14-glossary.md#display-network) (also written Google Display Network, GDN): a group of websites, videos and apps owned by many different publishers, where Google Ads can place ads. Each individual site, video, channel, app or app category where an ad can appear is a [**placement**](14-glossary.md#placement). [M]

Google's help pages give several different sizes for this pool, so treat the numbers as the platform's own marketing figures rather than a fixed count. One page says the Display Network is more than 2 million websites, videos and apps and reaches over 90% of internet users worldwide. Another says Display campaigns can reach people across 35 million websites and apps. A third, about Demand Gen, says Demand Gen image inventory on the Display Network spans more than 3 million sites and apps and reaches over 90% of the global internet population. The pages do not explain how each count is made, so they cannot be reconciled. [M]

What the Display Network is made of:
- Websites, including sites that show ads through AdSense (Google's publisher program), and mobile websites visited from high-end mobile devices. [M]
- Mobile apps, which count as part of the Display Network; Display campaigns show ads in apps by default when the placement matches the campaign targeting. [M]
- Video inventory: when a campaign is opted into video partners, video formats can appear in-stream, in-feed, in-article or in-app across Display Network video partners. [M]
- Error pages: campaigns opted into the Display Network can have ads appear on error sites. [M]
- Ad formats allowed: text, image, video or rich media, placed with Google Ads or with an approved third-party ad server. [M]

Display ads appear only on the Display Network and not on search results pages. Display performance does not affect Quality Score, cost per click (CPC) or ad position on Google Search or other Search Network pages, so a weak Display result cannot damage the Search side of an account. [M]

Google also publishes two research figures about how Display fits with Search: the median advertiser's Display cost per acquisition (CPA, the cost of one conversion) is within about 2% of its Search CPA when both are used, and the Display Network drives nearly 20% of total conversions for the median advertiser. For example, if Search CPA is $50.00, "within about 2%" means a Display CPA of roughly $49.00 to $51.00 [I]. These are medians across Google's advertisers, not a promise for any one account. [M]

Sources: F7, F8, F30, F35, F37, F38, F40, F47, F51, F72, F79, F80, F81, F90, F94, F102, F117

#### Ad formats and uploaded sizes
Display ads are responsive by default unless you use uploaded Display ads. A responsive display ad takes assets (images, headlines, descriptions) and Google assembles them into formats that fit each placement. Google's advice is to use a diverse set of creatives across ad formats. Responsive display ads are replacing the older "responsive ads" as the default ad type. Responsive display ads and image ads keep running and can still be created and edited. Older responsive ads keep running too, but editing one migrates it automatically to a responsive display ad. For dynamic ads, responsive display ads with a feed attached and dynamic HTML5 uploads are still possible. [M]

An **uploaded display ad** is built outside Google Ads and uploaded as a file. [M]

| Upload type | File rules |
|---|---|
| Image | GIF, JPG or PNG; you must upload the image file to your account [M] |
| HTML5 or AMPHTML | Must be uploaded as a ZIP file; a ZIP can hold at most 40 files [M] |

Size rules and tips:
- Common and recommended sizes are 300x250, 336x280, 728x90, 970x90, 160x600, 300x600 and 320x50 pixels. Some sizes show only in certain regions. [M]
- Google's advice is to upload an image ad in as many sizes as possible, because a size you do not supply cannot fill the inventory slots of that size [I]. [M]
- Uploaded HTML5 ads can be made responsive by specifying how they resize across the Display Network, and HTML5 assets should use responsive design because they render at many full-screen sizes. HTML5 assets must also include an ad orientation meta tag in the head (for example ad.orientation set to portrait). [M]
- Optional brand controls (primary and secondary colors and font) apply to auto-generated YouTube videos and responsive display ad formats on the Display Network. [M]
- A regular text ad becomes a text overlay ad when targeted to show with online videos on the Display Network, and this happens automatically if the campaign appears across the network without changing network settings. [M]
- Expanded text ads can serve on both the Search and Display Networks, but they can no longer be created in Display campaigns; an existing one can be copied from a Search campaign. [M]

Sources: F12, F22, F49, F54, F93, F108, F109, F110, F111, F112, F113, F114, F115, F116, F118, F119, F122, F128, F32, F98, F99, F253, F257, F333

#### Ad rotation and ad count
**Ad rotation** decides which of the ads in an ad group is shown in each auction. It has two settings, Optimize and Do not optimize, and is available in Shopping, Search and Display campaigns. Optimize favours the ads expected to get clicks in each auction, using signals such as keywords and devices. Campaigns using Smart Bidding use Optimize automatically, and Google does not recommend Do not optimize for most advertisers. Keep at least 3 ads in each ad group so the system has messages to choose between. [M]

Sources: F1, F2, F3, F4, F5, F46

#### How Display campaigns are set up by default
- Optimized targeting is the default targeting method for Display campaigns; keywords or audiences you add become optional signals (see 2.2). [M]
- New Display campaigns default to suggested settings that include AI capabilities, and recommend a Smart Bidding strategy based on your advertising goal; you can decline the suggestion. For a conversion goal, Google recommends starting with target CPA (tCPA) or Maximize Conversions so the system learns from conversion data from the start. [M]
- Bidding options for Display campaigns are CPC, CPM (cost per thousand impressions), tCPA, target ROAS (tROAS) or enhanced CPC (e-CPC). With Target CPA you can pay for conversions instead of clicks, set under Pay for in the Bidding section. [M] Enhanced CPC ended for Search and Display campaigns in the week of 31 March 2025. [M]
- Maximize Clicks is not available for Display Network campaigns with the Engage with content objective. [M]
- Older help pages describe Conversion Optimizer and Display Campaign Optimizer, the earlier automatic tools, as needing at least 15 conversions per month in the campaign; these tool names come from older help pages and the current pages describe Smart Bidding instead. [M]
- Display Network ads are priced by auction: the market sets prices and advertisers pay only what an impression is worth to them. Position on a Display page is strongly influenced by Quality Score and bid. Most Display sites show only a few ads per page, so ads do not always show. [M]
- Popular sites or videos can require higher bids to get impressions. [M]
- If a campaign runs on both Search and Display Networks, you can set a separate bid for Display placements; the older advice was to start the Display bid at the same level as the search bid. [M]
- Google recommends judging Display placement performance by conversion tracking and CPA, not by click-through rate (CTR, clicks divided by impressions). [M]

Common mistake: judging a placement by CTR. A banner on a game site may show a 3% CTR from accidental taps yet produce no conversions; CPA exposes that, CTR does not [I].

Sources: F24, F36, F42, F48, F50, F63, F71, F73, F74, F75, F82, F84, F9, F10, F92, F1091

#### Reporting and timing facts
- Changes to bids, budget or targeting can take 12–24 hours to apply on the Display Network. [M]
- Publisher click segments are available only at campaign level and only in Display campaigns. [M]
- A Display campaign must be set up before the asset report can be viewed. [M]
- Smart campaign ads on the Display Network do not appear in the predefined Automatic placements (group) report. [M]
- Reach estimates use historical data and ignore seasonal trends and recent changes in available sites and pages. [M]
- Google reports that in its test of interest-based ads with privacy-preserving signals, Display Network spending fell 2–7% compared with third-party cookies. [M]

Sources: F13, F18, F33, F52, F67, F126

#### Display is being replaced by Demand Gen
Google's help pages say that Display campaigns were to become the only Display campaign type, replacing Smart Display campaigns (dated 1 August 2022). A later page says new Google Display campaigns can only be created in Demand Gen and remaining eligible campaigns will be migrated automatically. From June 2026, eligible advertisers can voluntarily move existing Display campaigns into Demand Gen with a migration tool. No platform page found gives the final date on which new Display campaigns can no longer be created (see the test list below for a creator-video claim). [M]

**Demand Gen** is Google's campaign type that runs ads across YouTube (including Shorts), Discover, Gmail, Maps and the Display Network. What matters for this module:
- Channel controls let you choose where ads appear across YouTube, Discover, Gmail and the Display Network, and you can opt out of the Display Network at any time. [M]
- Ad groups opted into the Display Network with video assets keep serving on its video inventory; Display Network reporting for video ads was to expand to include image ads from April 2025. [M]
- Demand Gen ads in sensitive categories generally serve only on YouTube and cannot serve on Gmail or the Display Network. [M]
- Topic and placement exclusions are not generally available at campaign or ad group level in Demand Gen; the account-level controls in 2.3 apply. [M]
- Audience manager does not filter segments by campaign type, so some segments shown while creating a Demand Gen campaign work only for Display. [M]
- Google recommends the image enhancement and landing page image controls to optimize image assets. [M]

Sources: F11, F19, F20, F21, F25, F26, F27, F28, F29, F31, F307, F314

#### Opting out of the Display Network and ad-group-level controls
- New campaigns show ads across the entire network by default. You can stop ads showing on Display Network partners by opting out of the Display Network. When creating a campaign you choose the Search Network, the Display Network, or both. [M]
- A Display Network bid marked Off means the ad group has opted out. [M]
- To make up lost Display impressions and clicks, Google suggests a Display Network only campaign. [M]
- Smart campaigns run across Google Search, Maps, YouTube, partner sites and the Display Network. Advertisers concerned about irrelevant clicks can ask Google Ads support to opt out of the Display or Search Partner networks, or file an opt-out form; requests are typically processed weekly. [M]
- Device targeting for display text, image or video ads is set in a Display Network only - All features campaign under Settings. [M]
- Content labels apply to all campaigns on the Display Network, including app inventory (see 2.3). [M]

Sources: F14, F15, F27, F43, F44, F68, F77, F89, F101, F105, F106, F123, F124

### 2.2 Targeting and Observation

#### Targeting versus Observation
Every audience, topic or placement you add to a Display ad group is applied in one of two modes. [**Targeting**](14-glossary.md#targeting-setting) restricts the ad group so ads are shown only to (or only on) the selected criteria. [**Observation**](14-glossary.md#observation-setting) leaves reach exactly as it was and only reports how the selected criteria perform, so you can later adjust bids or promote a criterion to Targeting. [M]

Why the system behaves this way: Targeting is a filter on the auction (an ad group that is not eligible for an impression does not enter), while Observation is a label attached to impressions that already qualified. Because the label does not change eligibility, reach, who can view the ads and where they can show stay the same. [I]

| Point | Targeting | Observation |
|---|---|---|
| Effect on reach | Narrows to selected criteria | None |
| Google's recommendation | Recommended for Display campaigns; Google recommends Targeting for all advertisers in Display | Recommended for all Search campaigns and for advanced advertisers' Display campaigns |
| Default when no active audience segment exists | Video and Display Network campaigns | Search Network and Shopping campaigns |
| Display Network methods | Display/video keywords, placements, topics | Placements and topics |
| At ad group creation | No stated limit | An observation method cannot be added when you first create an ad group |

[M]

How to change the mode in a Display campaign: open the ad group's pencil icon, choose Edit topics, then select Targeting (recommended) or Observation. Targeting and observations for existing ad groups are also set on the Edit all targeting page. When you paste data segments, the Smart default (recommended) option keeps the current mode of existing segments; you can override it to Observation or Targeting by hand. [M]

Reading Observation data:
- Data is reported only for ads that meet the criteria selected for both observation and targeting; observation data appears only where the observed criteria overlap with your existing targeting. [M]
- For campaigns using Smart Bidding, first-party audience segments added under Observation are used as signals for Smart Bidding. [M]
- Google recommends setting up targeting based on observation results to maximize the results of actual targeting. [M]

Worked example [I]: an ad group targets the topic "Autos & Vehicles" and observes three audience segments. The report shows segment A converting at a CPA of $40.00 against $60.00 for the ad group as a whole. You then raise the bid for segment A by 20%, so a $1.00 base bid becomes $1.20 for that segment. Nothing about who can see the ads changed at any point; only the price you offer for segment A did.

Common mistake: choosing Targeting on a data segment to "see how it performs". Targeting restricts reach to segment members, so a small segment can starve the ad group of impressions; Observation answers the question without that risk. [I]

Sources: F64, F103, F144, F145, F176, F189, F201, F227, F228, F229, F230, F231, F232, F240, F241, F242, F243, F244, F245, F246, F247, F248, F250, F251

#### Optimized targeting
Optimized targeting is the default targeting method for Display campaigns. With it, keywords or audiences you add are optional signals rather than limits, and the system looks beyond them for people likely to convert. [M]

Sources: F48, F146, F190

#### How layers combine: narrowing versus widening
Two rules pull in opposite directions and are easy to mix up:
1. Adding more items within one targeting type broadens reach (more keywords, or more placements, means more places to show). [M]
2. Adding another targeting layer generally narrows the possible reach (for example, adding an audience on top of keywords [I]). Reach estimates can flag overly restrictive targeting, such as too many targeting methods in one ad group. [M]

Content targeting methods (placements, topics, keywords) inside the same ad group work as an either-or: ads can show on content matching any one of the selected methods, which gives a broader audience than any one method alone. [M]

Other combination rules:
- When a campaign targets both a location and a remarketing list, only users in both are targeted, because location targeting works as an intersection. [M]
- Limiting demographic targeting to certain segments can reduce how many people see your ads. Demographic targeting can be added to Search, Display, Video and Gmail ad groups and uses information Google estimates or gets from publishers or Google profiles. [M]
- Combined segments take their settings from the campaign targeting and cannot be edited inside an ad group. [M]
- You can switch data segments between campaign level and ad group level, but adding a segment at campaign level skips any campaign that already holds the segment at ad group level, because of the conflict. [M]
- To limit who sees ads by place, set location targeting to only the specified area, or include location names in the ad text. [M]
- Language targeting uses the user's language, mainly from browser settings, not the language of the site or video. [M]

Reach estimates (the forecast shown while you build targeting) use location, language, devices, ad scheduling, frequency capping, keywords, site category options, placements, mobile app categories and topics. They do not use budget, bid, Quality Score, ad extensions, radius-based location targeting or automated targeting. For example, an estimate cannot show you that a $5.00 daily budget will cap your reach [I]. [M]

Sources: F143, F188, F194, F196, F200, F203, F204, F205, F209, F213, F214, F215, F216, F256, F378, F379, F142, F163

#### Content targeting methods in Display
All content targeting types (topics, placements, Display or Video keywords, and exclusions) are managed on one Content page, found under Audiences, keywords, and content in the Campaigns menu. The Edit content window changes placements, topics or keywords for a specific ad group. [M]

**Display keywords.** In Display Network campaigns every keyword is used for targeting and all keywords are treated as broad match, so a keyword does not mean the same as in Search. Contextual targeting applies when an ad group has keywords or topics and its campaign shows ads on the Display Network: the system matches ad group keywords to page content. Depending on the keyword setting, ads may instead show to audiences based on recent browsing or other factors rather than page content. [M]
- Pick keywords that fit the whole ad group, not just one ad. [M]
- Google's pages give different keyword counts per ad group: 5 to 20 (two to three word phrases preferred), 5 to 50. Both are guidance, not enforced limits, and the pages do not say which is current. [M]

**Topics.** Topic targeting is available in Display Network and Video campaigns. Targeting a top-level topic also targets all of its subtopics; Google recommends adding the top-level topic as well as its subtopics, because adding only subtopics can miss some pages. Topic targeting is priced like other targeting types, using your bid or an automated strategy, and also applies to non-skippable in-stream and bumper ads on YouTube TV in auction campaigns. [M]

**Placements.** Detailed in 2.3.

**Video campaigns.** App and app category targeting is not supported for Video campaigns, and each targeting method added to a Video campaign narrows reach. For conversion-focused Video campaigns, content targeting can no longer be added to new or existing campaigns, and existing content targeting was removed, so keep targeting broad. [M]

**Device targeting** covers computers, smartphones, mobile devices and TV screen devices such as Chromecast; mobile and tablet targeting is under Advanced settings in the Settings tab, Device section, and advanced device targeting can use operating system, device model and wireless network provider. [M]

History: existing ad groups without targeting were automatically paused as of 18 January 2017, as a one-time exception. [M]

Sources: F70, F107, F183, F187, F191, F192, F193, F195, F197, F199, F206, F207, F217, F218, F219, F233, F234, F235, F237, F238, F239, F252, F254, F363, F364, F403, F211

#### Bids attached to targeting
- An ad group default bid (max CPC, the highest price you will pay per click) sets bids for all keywords at once; a keyword's own max CPC can override it. [M]
- On the Display Network, ad group bid adjustments can apply to topics or placements. A bid adjustment raises or lowers a bid by a percentage; for ad group-level targeting methods the range is −90% to +900%. For example, on a $1.00 bid, −90% gives $0.10 and +900% gives $10.00 [I]. [M]
- Each ad group can have custom bids on only one targeting method. Bid adjustments cannot be set on keywords in any campaign type; keywords use custom or default bids. [M]
- Campaign-level adjustments apply to times, days and locations; ad group-level adjustments apply to individual targeting methods. [M]
- When an ad is eligible for the Display Network, Google Ads looks for a relevant custom bid first and falls back to the default bid. [M]
- With ECPC and manual bidding, "smart pricing" may automatically lower or adjust CPC bids in Display campaigns and Search campaigns with Display Expansion. [M] Enhanced CPC has since ended for Search and Display campaigns, in the week of 31 March 2025. [M]
- With manual CPC you set one maximum CPC for the whole ad group and can set separate bids per keyword or placement. [M]

Sources: F184, F185, F186, F220, F221, F222, F331, F370, F371, F86, F87, F1091

#### Audience and Demand Gen targeting advice
- Distinct targeting strategies and creatives deserve separate ad groups per audience; for similar audiences, Google recommends consolidating into fewer ad groups to broaden targeting without reducing ad relevance. [M]
- For custom segments, Google recommends 10 to 15 search keywords capturing interests, purchase intent or conversion intent; to re-engage people already searching for you, add your top 10–15 performing Google keywords. [M]
- Contextual targeting in Demand Gen shows ads on content matching targeted topics, placements or keywords across the Display Network and YouTube channels. [M]
- To target only new customers, exclude first-party data (website visitors, app users, customer lists); the Your data exclusion removes users who have interacted with your business. [M]
- Audience insights estimate settings default to all campaign types, languages and locations. [M]

Sources: F153, F168, F169, F170, F171, F172, F310, F311

#### Content exclusions set at the account level (overview)
[**Content suitability**](14-glossary.md#content-suitability) means controlling which kinds of content your ads can appear next to. The settings are covered in full in 2.5; the pieces that interact with targeting are:
- Content keyword exclusions: up to 1,000 per account; they match exact spelling only, and a word blocks all content related to it, even in a different context. [M] A page also says dynamic app or web content is more likely to include undetected policy violations. [M]
- Excluded content categories include "Sensational and shocking", which covers footage of disasters, accidents or death. [M]
- YouTube content that breaks Google's content guidelines is automatically ineligible for ads. Excluded themes avoid topics across videos. More than 90% of Video campaigns exclude 10 or fewer topics, and Video campaigns excluding more than 10 topics see CPMs over 40% higher than those excluding 10 or fewer; for example, a $10.00 CPM would rise above $14.00 [I]. [M]

Sources: F148, F149, F150, F151, F152, F154, F164, F165, F166, F167

#### Automated rules on Display
A rule can only change the bidding dimension customized for that campaign. Rules cannot change automatic placements, genders or ages in Display Network campaigns, but can change manual placements; in campaigns targeting both Search and Display they can only monitor search keywords and search-eligible remarketing lists. A rule stops running when its creator loses access to the account. Email updates stop when you change the rule's email settings, pause it or remove it. [M]

Sources: F69, F208, F365, F366, F367

### 2.3 Placements and exclusions

#### Two directions: choosing places and blocking places
A **placement** (defined in 2.1) can be used in two opposite ways. Used as targeting, you name the places where you want ads. Used as an [**exclusion**](14-glossary.md#exclusion), you name places, categories or content where you do not want ads; the system skips them in the auction. Placement targeting lets you pick specific websites, videos, channels, apps and app categories on YouTube and the Display Network. A place must be part of YouTube or the Display Network for ads to show there. [M]

#### Adding placements as targeting
1. Placements can be added in the Content section when creating a campaign, and edited later on the Content page. [M]
2. To add YouTube placements to a Display ad group, use Add content or Edit content in the Content card. [M]
3. The Websites placement type and YouTube channel placements require a search in the placement box before they can be added. App category placements can run in apps from the Apple App Store and Google Play. [M]
4. Placements set up in one ad group can be copied to others in Display campaigns, and can be paused, enabled, removed, edited or have bids changed from the Placements page. [M]
5. The info card for placements shows top audience and top YouTube categories. [M]

Two settings change what "adding a placement" does, and mixing them up is a common mistake:
- By default, when placements are added to a Display ad group, ads show only on those placements. [M]
- The alternative option lets ads show on all eligible placements based on your other targeting, with bids on your placements raised to improve the chance there. [M]
- Placements can be combined with topic or keyword targeting, so ads show on content matching either method. [M]
- Google can choose automatic placements for you based on your keywords or other targeting methods. To keep ads out of automatic placements, use placement targeting exclusively so ads show only on chosen websites. [M]
- In Display-only campaigns using a targeting method other than targeted placements, ads can show on Display Network websites automatically. [M]
- Adding Display Network placements does not stop ads running in all eligible YouTube locations; if Video partners on the Display Network is selected and only Display Network placements are added, ads may still show on YouTube. [M]
- Placements that promote hatred, intolerance, discrimination or violence toward an individual or group cannot be targeted. [M]
- Apps: Display campaigns show ads in apps by default when the placement matches the targeting; currently showing apps are under Display campaigns, Content, then Placements. Google Ads no longer supports targeting app inventory by device settings or the adsenseformobileapps.com placement; impressions from that name are reported under Automatic placement when the campaign uses keyword, topic or audience targeting. [M]

Managed placements are the sites you pick. Fewer managed placements can raise impression share, but the total pool of impressions shrinks. [M] Example [I]: restricting from 1,000 eligible sites to 50 can lift the share of available impressions you win, while the number of impressions you could possibly win falls.

What to do with performance: if ads perform well on certain placements, consider raising their bid; a few days after launch, check the Content tab and exclude poor placement matches. [M]

Sources: F40, F41, F58, F59, F62, F65, F127, F180, F181, F223, F327, F328, F353, F355, F356, F357, F358, F359, F360, F361, F362, F369, F373, F380, F381, F383, F417, F418, F125

#### Adding exclusions
Exclusions can be set at account, campaign or ad group level, and account-level exclusions override the lower levels. A campaign-level exclusion applies to every ad group in that campaign unless you choose otherwise. Excluded placements can reduce targeting reach and how much your ads are seen. [M]

Procedure for individual placements:
1. Start in the Tools tab of the account (account level), or open Excluded placements under Advanced settings, or for YouTube placements open Edit exclusions in the Exclusions card and choose Campaign or Ad group. [M]
2. Add placements by Browse or Enter; Enter lets you add several at once. [M]
3. Enter the URL without "www." so the exclusion also covers subdomains, subsites and subpages. [M]
4. Check the result in Change history at account level. New exclusions typically take effect within 12 hours. [M]

What an exclusion can name:
| Target | Rule |
|---|---|
| Site | A domain, subdomain, path or individual page, but not a multi-level domain; each country domain needs its own exclusion [M] |
| iPhone app | Enter mobileapp:: followed by 1- and the app's iTunes ID [M] |
| Android app | Enter mobileapp::2- then paste the Google Play Store URL [M] |
| YouTube channel or video | Specific channels, videos or video IDs; a channel in the placement report can be blocked at account level [M] |
| Category | Placement categories (such as sensitive or violent content) and content labels (such as gambling or alcohol) [M] |
| Google domains | URLs on Google domains cannot be added directly; you cannot exclude all of youtube.com at campaign level, especially for Performance Max [M] |

A category exclusion is not absolute. In Google's tests, excluding a category reduced exposure to related Display Network pages by approximately 90 percent, but 100 percent exclusion is not guaranteed. Likewise, removing a placement does not fully stop ads appearing there if the ad group has matching keywords, topics or phrases. [M]

Subdomain, subsite and subpage exclusions do not work on the Search Partner Network. Placement exclusions at account or manager level also apply to Search Partner websites. [M]

Sources: F56, F57, F202, F289, F291, F292, F293, F295, F296, F297, F334, F335, F336, F337, F338, F349, F350, F351, F354, F387, F390, F391, F392, F395, F396, F397, F398, F399

#### Limits (as of December 2026)
| Limit | Number | Notes |
|---|---|---|
| Placement exclusions per account | 65,000 | Applies to YouTube, Display, Google Video Partner and Search Partner Network inventory [M] |
| Entered at one time | 20,000 | [M] |
| Placement exclusions per campaign | 10,000 | [M] |
| Exclusions in one shared list | 65,000 | One page; see unresolved note below [M] |
| Lists in a manager account | 3 | A manager account's list can hold up to 250,000 exclusions, per another page [M] |
| Lists in a client account | 20 | [M] |
| Account-level negative keywords | 1,000 | Content keywords [M] |

The pages disagree on how big a shared list can be: one page says each shared list holds at most 65,000 exclusions, while a page on manager-account lists says up to 250,000. No platform page found says which applies in which situation. Advertiser accounts also have additional limits depending on targeting use. [M]

Sources: F268, F274, F339, F340, F352, F393, F394, F404, F405

#### Placement exclusion lists
A **placement exclusion list** is a saved list of exclusions you apply to many campaigns or accounts instead of re-entering them. [M]
- Lists are created in a manager account (not in child accounts) and applied to linked child accounts; they are managed in the Shared library. Client accounts can also hold lists, applied to selected campaigns, while manager-account lists apply to selected accounts. [M]
- A single exclusion made at account level applies to the whole account, unlike a list; account-level lists cannot be added to individual campaigns, and lists cannot be applied to sub-manager accounts. [M]
- A list cannot be removed while applied to one or more accounts, and edits apply to every account the list is added to. [M]
- To apply lists: Edit drop-down, then Add Placement exclusion lists, or use the Sub-account settings tab for many accounts at once. Files can be uploaded to add placements. [M]

Scheduled lists: create under Exclusion lists in the Tools menu, and link a file in a supported format. The file can contain sites, mobile apps, YouTube channels and YouTube videos. A Google Sheet source must be public, or shared with the Google Ads account named when you link it. Frequency and Time set how often the file is uploaded and applied; while scheduled, every exclusion in the file keeps being uploaded, so make permanent changes in the source file, not in Google Ads. A new list can take up to 10 minutes to appear. [M]

Sources: F276, F277, F341, F342, F343, F344, F345, F346, F347, F348, F389, F406, F407, F408, F409, F410, F411, F412, F413, F414, F415

#### Which exclusions work where (inventory types)
An [**inventory type**](14-glossary.md#inventory-type) is the platform's name for a content-suitability setting that decides which kind of content your ads may run next to; section 2.5 covers its levels. Different surfaces support different exclusion types:

| Surface | Supported | Not supported |
|---|---|---|
| YouTube Shorts | Inventory types, placements, themes | Content type, label or keyword exclusions |
| Google Play | Keyword exclusions only (set in Account Settings) | Others |
| Search and Search Partner Network | Content type exclusions, placements, keywords | Inventory types, themes |

[M] Keyword exclusions for Play, Search and Search Partner are applied in Account Settings. [M]

Also relevant:
- Excluded types and labels in Account settings apply to all Display campaigns in the account; content labels apply to all Display Network campaigns including app inventory. [M]
- The below-the-fold exclusion covers page sections people must scroll to view, for Display campaigns only. [M]
- Content exclusions may give only limited coverage of Mobile and Connected TV inventory on the Display Network and Google Video Partner Network. [M]
- The profanity exclusion removes content with infrequent or mild profanity, or profanity used in entertainment, comedy, satire or music, in addition to heavy usage. [M]
- Video campaign content exclusions are set at the account level. [M]
- Negative keyword exclusions for Search Partner are managed in Account Settings, and the full Search Partner Network placement report is opened from Report editor, When and where ads showed, then Content suitability. [M]

Sources: F14, F15, F16, F17, F104, F267, F269, F270, F271, F272, F324, F325, F401

#### Performance Max
Performance Max (PMax) campaigns respect all account-level and manager-level placement exclusions. PMax placement exclusions are managed at account level, not campaign level, and placements are only relevant for certain PMax inventory, so some campaigns show no placement data. Google Owned & Operated placements are sites owned by Google, such as Gmail, Play, Discover and YouTube. [M] 

Sources: F264, F265, F275, F388

#### YouTube TV and channel-level exclusions
- Non-skippable in-stream, skippable in-stream and bumper ads from auction campaigns and reserved placements may be eligible to serve on YouTube TV cable networks. [M]
- Up to 10 YouTube TV network channels can be excluded at account level, and for auction and reservation buys up to 10 channels or networks can be opted out at channel ID level. YouTube TV cannot be excluded at network or channel level, or at program level, for Reserve buys. [M]
- Up to 200 programs or TV shows can be excluded at advertiser level. Show-level exclusions are added by a Google representative and available only in direct reservation buys. Episode-level exclusion is not possible, in auction or reservation. [M]
- Channel exclusions cannot be applied at ad group or campaign level; ask your sales team for the full lineup list to add channel exclusions during setup. [M]

Sources: F278, F290, F294, F298, F299, F300, F301, F302, F303, F304, F326, F400

#### Where ads showed reporting
The Where ads showed report is opened from Campaigns, then Insights and reports. It tells you where ads appeared, with these limits:
- It is not a complete placement list and not an accurate billing record; use billing invoices for billable impressions. Placements with very few impressions may be left out, and placements appear only when they meet minimum impression or interaction thresholds. [M]
- It is not regularly updated and may include [**invalid traffic**](14-glossary.md#invalid-traffic) (clicks or impressions that do not come from genuine interest; the platform's handling is covered in 2.6), unlike most other reports. Conversion metrics in it are very unlikely to have invalid clicks removed. [M]
- Google advises against over-optimizing based on it because that can limit available inventory. [M]
- Where Ads Showed and Content suitability reports should not be compared, because their methods differ. [M]
- YouTube placements are reported only for ads on the Watch page (in-stream and watch next) and on Shorts. YouTube ads not on the watch page, such as the Home feed, are reported as one youtube.com row; video-level rows are available for YouTube auction and reservation campaigns on watch-page placements meeting minimum views or interactions. [M]
- Google TV placement reporting is not supported; all of it is grouped under tv.google.com. [M]
- Publishers can no longer stay de-identified; the exact placement URL is shown, a change that affects reporting only, not bidding, targeting or conversion settings. [M]
- You can see which Display partners showed ads by reviewing automatic and managed placements. [M]

Worked example [I]: a report row lists a site with 300 impressions and 0 conversions. Because the report may include invalid traffic and may omit low-volume placements, exclude it only after checking billing and conversion data, not on this row alone.

Sources: F255, F280, F281, F282, F283, F284, F285, F286, F287, F288, F317, F318, F319, F320, F330, F416

#### IP exclusion and Demand Gen location
The IP address exclusion tool gives extra control over where ads appear, but it applies only to ads, so a click in web logs may come from organic search results. [M] In Demand Gen, location or language can be set at campaign level or ad group level, never both, and edits are made where they were set; the radius can only be set at campaign level; country, region, metro, geo or proximity targeting is available at both levels. [M]

Sources: F305, F306, F308, F309, F321, F322

### 2.4 Placement reports for Performance Max

#### What the report is for

A [**placement**](14-glossary.md#placement) is a specific website, app, or YouTube channel or video where an ad appeared. [**Performance Max**](14-glossary.md#performance-max) is a campaign type that spreads one set of assets across several Google channels, so an advertiser cannot choose placements up front the way they can in a Display campaign. The **Performance Max placement report** is the after-the-fact list of where the ads actually ran.

The help pages are firm about its purpose: the report is meant as a brand safety tool, and it should not be used to judge performance, because it leaves out some channels. [M] The pages repeat the point in another form: the report is not comprehensive and should be used only for brand safety concerns. [M] The reasoning follows from the omission. If a channel is missing from the list, then comparing the placements you can see tells you nothing reliable about the ones you cannot see, so a "best" or "worst" placement in this report is not a safe basis for cutting or boosting spend. [I]

#### Where to find it and how to build it

1. Open **Insights and reports**, then **Report editor**. Custom reports are built there. [M]
2. Create a custom placement report that uses **Performance Max placement** as the row attribute and **Impr.** (impressions) as the column performance metric. [M]
3. The Performance Max placement column is shown by default. The **Performance Max placement type** column is not shown by default and must be added manually. [M]

Help pages add three details about what appears in placement reports:

- A site appears only if, in the selected date range, it had 5 or more impressions, or more than 0 clicks, video views or conversions. [M] A site with 4 impressions and no clicks, views or conversions would therefore be absent. [I]
- If the YouTube video an ad ran in or next to was later made private, deleted or is unknown, the line is labelled "Video no longer available". [M] If a serving video is later deleted or removed, a related report shows it as **Unknown Channel**, with impressions still counted. [M] So a long list of "unknown" rows is not necessarily a sign of hidden bad content; it can simply mean the video has since gone. [I]
- The **Content** section of the account menu appears only if the account has a Video, Display, Demand Gen, Search, Performance Max or App campaign. [M]

#### Related reports: Full Placement Reporting

**Full Placement Reporting** is a separate report. It shows where ads ran on domains in the Search Partner Network (see 2.5) for Performance Max, Search, Shopping and App campaigns. [M]

#### What you can control in Performance Max

Because the report cannot steer performance, the controls that matter are the exclusions you set:

| Control | What it does | Limits |
|---|---|---|
| Brand list applied as a **brand exclusion** | Keeps brand-name traffic out of a Performance Max campaign. You build a brand list and apply it to the campaign. [M] | Not supported by Hotel Ads campaigns (Free booking link, Travel Promotion Ads) in Performance Max for travel goals. [M] |
| Negative keywords | Block search terms. [M] | Apply only to Search and Shopping inventory, not to the other channels. [M] Not supported by the Hotel Ads campaigns above. [M] |
| Not supplying video assets | Google suggests this to reduce Performance Max serving on YouTube. [M] | It is a reduction, not a guarantee. [I] |
| Account-level content suitability | Inventory type, content types, themes, keywords and placement exclusions (see 2.5). | Described in 2.5. |

Common mistake: treating a negative keyword as a way to keep a Performance Max ad off a bad website. Negative keywords only touch Search and Shopping inventory, so they do nothing for Display or YouTube placements. [I]

Sources: F437–F443, F446, F451–F453, F479, F495, F496, F676, F681, F701

### 2.5 Content suitability

#### The idea

[**Content suitability**](14-glossary.md#content-suitability) (also called brand suitability) is the set of account settings that decide which kinds of content your ads may sit next to. It is not the same as brand *safety*. Brand safety is the floor: content so objectionable that nobody should advertise on it. Suitability is the level above the floor, where one brand finds content fine and another does not. The help pages describe this structure: inventory modes are the base of brand suitability, and further controls are added on top. [M]

The controls fall into five groups:

1. **Inventory type**: a broad setting for how conservative the whole account is.
2. **Excluded content types**: whole categories of format, such as live streams and embedded videos.
3. **Excluded content themes**: subject areas, such as religion or politics.
4. **Excluded content keywords**: account-level negative keywords that avoid specific videos.
5. **Placement exclusions**: named sites, apps, YouTube channels or videos.

Where to find them: the Content suitability page is in the **Tools** menu. [M] Excluded content themes are under **Advanced settings** on that page. [M] Brand safety controls for Display and Video campaigns are set at account level, [M] and for Demand Gen, the core settings (inventory type, content types and labels) are not available at campaign level; content exclusions and keyword exclusions are managed on the account-level Content suitability page, with keywords under **Excluded content keywords**. [M]

Account-level control has been the direction of travel. The pages say content exclusions can no longer be added to new campaigns and are available only at account level; [M] Video campaigns created before 2022 can still reach content exclusions under Content suitability. [M] Older help pages still describe choosing exclusions inside a Display or Video campaign, and one says account-level control is available only in the new Google Ads experience. [M] Treat those as describing the earlier layout.

#### Inventory types

[**Inventory type**](14-glossary.md#inventory-type) is the broadest suitability dial. Google's wording for Video and Display is Maximum, Moderate and Limited. [M]

| Inventory type | What it allows | Notes |
|---|---|---|
| **Maximum** | Ads across all available inventory, subject to Google content policies. [M] On YouTube and Google video partners, all videos that meet monetization standards. [M] | Aims at maximum reach and performance. [M] |
| **Moderate** | Excludes content with repeated strong profanity, strong sexual content or graphic violence. [M] | Content about sensitive events from authoritative news sources that follows the advertiser-friendly guidelines can run here. [M] |
| **Limited** | Only videos that meet heightened requirements for inappropriate language and sexual suggestiveness. [M] | Recommended only for brands with strict suitability requirements, because it may limit reach and performance. [M] |

What Limited removes beyond Moderate, as the page lists it: [M]

- Videos with moderate profanity, or a music video with frequent profanity; comedy, documentary, news or education videos with strong profanity throughout or at the very beginning.
- Videos with limited clothing in sexual settings, sensual dancing, or moderate sexually suggestive behavior; blurred nudity, sexual body-part focus, or discussion of sex acts.
- Videos focused on blood, gore or excessive violence, including serious injury or blood in medical procedures.
- Drug consumption, fabrication and distribution in music, comedy, news, education or documentary content.
- News, documentary or education content with biased or hateful words against a group.

**Which inventory type is the default?** The pages disagree. One help page says YouTube and Display ads default to Maximum inventory in the content suitability settings. [M] Another says Moderate is the default inventory type for all Google Ads accounts. [M] A third page recommends standard inventory for most brands and calls inventory modes the base of brand suitability, without saying which is preselected. [M] Check the setting in your own account (Tools, then Content suitability) instead of relying on a default. [I]

**Content excluded whatever the inventory type.** Some content is excluded under every inventory type: [M]

- Video with profanity in the title or thumbnail, or used repeatedly or throughout.
- Video with full nudity, exposed nipples, animal mating, sexual abuse or sexual thumbnails.
- Video showing abusing, buying, making, selling or finding drugs.
- Content discussing terrorism or sensitive current events such as war, death or tragedy. Sensitive-event content from authoritative news sources can still run in Moderate inventory. [M]

Google also says it automatically excludes the most controversial content, such as terrorist acts, nudity and recent sensitive events, on YouTube and Google video partners. [M]

Exceptions: inventory type settings do not apply to App or YouTube Sponsorship campaigns. [M] YouTube Sponsorship campaigns (bought on a reservation basis through a Google representative) [M] bypass all account-level content suitability exclusions, run on Moderate inventory, and do so even if Limited is selected. [M] Sensitive content exclusions also do not apply to them. [M]

#### Content types, labels, themes and keywords

- **Content types.** You can exclude live streams and embedded videos so ads avoid them. [M] These exclusions apply only to certain inventory sources, and not to YouTube Sponsorship. [M] Google states that live streams and embedded videos can be excluded even though they are counted inside its 99% brand safety effectiveness figure for YouTube ads (stated for in-stream, live stream, Shorts and Watch Next and Home feed content). [M]
- **Digital content labels.** These are age-style ratings (see the hypotheses section for what a practitioner video says they look like). Since September 2024, YouTube ads no longer use digital content labels from the Brand Safety settings. [M] Content suitable for families (CSF) continues to exist. [M] If you select every content label, the campaign will not run. [M] In-stream video supports all content suitability settings except label exclusions, which fits the change. [M] Labels remain relevant to Display campaigns. [I]
- **Content themes.** Excluded content themes keep ads away from themes such as religion or politics on auction buys. [M] They replace topic exclusions: topics are deprecated in Google Ads and themes are suggested instead. [M] Themes are not yet offered for direct reservation or Display and Video 360 buys. [M] One YouTube-only theme, "Health (source undetermined)", covers health content from sources that are less commonly cited. [M]
- **Keywords.** Use account-level negative keywords to avoid specific videos. [M]

#### Where each setting applies

Not every surface supports every control. As of December 2026, the help pages give this: [M]

| Surface | Settings supported |
|---|---|
| In-stream video | All content suitability settings except content label exclusions |
| YouTube Home feed | Inventory type only |
| Google Display ads | All settings |
| Mobile app | All settings; themes apply except News themes |
| Discover feed | Inventory types and content themes only |
| Gmail | None |
| Main video on the YouTube watch page | Settings apply to it |

Coverage can be limited for in-feed ads on YouTube, YouTube Shorts and Discover, and for web inventory behind login walls, in unsupported languages or in unsupported video formats. [M] Google may evaluate dynamic app or web inventory to decide suitability, or categorize an app by its main function. [M] The Content suitability report supports YouTube in-stream, Watch Next feed host video, YouTube Shorts, Google video partners and mobile app placements. [M]

A separate point: content exclusions are applied on a best-effort basis, and Google does not guarantee that all related content will be excluded. [M] Plan for some leakage and review placement data. [I]

**YouTube TV.** Topic or category exclusions enabled on an overall Auction campaign apply automatically to YouTube TV. [M] YouTube TV cable inventory does not correspond to Moderate or Limited inventory, and choosing Limited does not change where ads appear on YouTube TV. [M] The pages state there is currently no product solution for competitive separation on YouTube TV inventory. [M]

#### Placement exclusions

An [**exclusion**](14-glossary.md#exclusion) is an instruction that stops ads from matching something, whether a placement, a topic or a keyword. Points from the help pages:

- You can exclude sites, opt in or out of networks, or set channel priority tiers in account or campaign settings. [M]
- Content suitability can also exclude placements at account level; the help page says these apply to all campaigns in the account, including App campaigns. [M]
- Excluding a multi-level subdomain such as www.placement.example.com is not recommended, because it blocks only that exact subdomain. [M] (Excluding the registered domain is the broader option. [I])
- To show ads on parked domains, opt in through the content suitability settings in a new account. [M]
- Multiple exclusion types can be combined, and ads in the ad group will not match any of the selected excluded content. [M]
- Campaign placement exclusions are edited on the Content exclusions page under the Campaigns menu. [M]
- YouTube content can be excluded only reactively, after videos or channels underperform or do not fit the brand. [M]
- Error sites can be excluded from a campaign if the advertiser does not want ads there. [M]

#### The suitability report

The **Content suitability report** appears for every campaign type except Search. [M] Watch Next feed adjacency and YouTube Home feed are not supported, and unsupported YouTube formats are reported under youtube.com. [M] Its impression counts do not match the impressions you are billed for, so use billing invoices as the source of truth for billable impressions. [M] The same placement data is available in the Google Ads API through the detail and group content suitability placement views. [M]

#### Search Partner Network pre-screening

The **Search Partner Network (SPN)** is a set of non-Google sites that can show search ads next to search results; text ads reach hundreds of non-Google websites plus some Google sites. [M] A pre-screen program covers SPN brand suitability:

1. Google shares the full SPN domain list with three partners every week. [M]
2. The partners place unsafe or unsuitable domains into a recommended exclusion list, categorized low, medium or high risk. [M]
3. The classification is done by an AI engine aligned with industry safety and suitability standards. [M]
4. The program is available worldwide for all SPN inventory, and is for brand suitability, not performance optimization. [M]

Content Suitability Center lets advertisers exclude placements across Display, YouTube and SPN. [M]

#### How to choose settings

1. Set one overall suitability strategy for your brand before adding controls. [M]
2. Use only the controls you need. Over-use can limit reach and raise CPMs (cost per thousand impressions). [M]
3. One or two content exclusions often make sense for many advertisers. [M]
4. Estimate how exclusions affect inventory, impressions and CPM before deciding. [M]
5. Manage choices with account-level settings so they stay consistent across platforms and reduce human error. [M]

Illustration [I]: an advertiser pays a $10 CPM. If excluding a set of content shrinks available inventory enough that the CPM rises to $12, 100,000 impressions cost $1,200 instead of $1,000, a 20% increase. The figures are made up, but the mechanism is the one Google describes.

Sources: F447–F449, F459–F462, F477–F479, F506–F534, F540–F543, F546–F552, F554–F563, F566–F568, F570–F573, F576, F578, F579–F582, F584, F586, F595, F603–F608, F609–F627, F629–F634, F703, F704, F734–F737

### 2.6 Invalid traffic

#### What it is and why it matters

[**Invalid traffic**](14-glossary.md#invalid-traffic) is traffic that Google decides should not be paid for: clicks, impressions or other interactions it identifies as invalid. [M] The help pages do not give a full definition, and Google keeps its detection details confidential to protect ad spend and platform security. [M] A consequence: you cannot audit the rules, only the outcomes. [I]

Google filters invalid clicks automatically, with no action needed from you. [M] Publishers that show high levels of invalid traffic may be suspended or removed. [M]

#### Before the bill and after the bill

| When Google detects it | What happens |
|---|---|
| Before the billing cycle ends | Removed from campaign metrics and billing; you are not charged, and no refund is needed. [M] The cost is restored to the campaign budget for valid clicks. [M] |
| After the billing cycle ends | Credited in the next billing cycle when appropriate and possible. [M] The credit appears on the invoice but does not change campaign data in Google Ads. [M] |

Google can also reclassify a large volume of recent traffic as invalid, which results in an invalid activity credit. [M]

Worked example [I], illustrative numbers. A campaign gets 2,000 clicks in a month at an average $0.50. Gross cost would be $1,000. If filters catch 80 clicks before month end, the bill is $960, and the $40 is put back in the budget. If later review finds 100 more, the next invoice carries a $50 credit, but the campaign's click and cost columns in Google Ads stay as they were.

#### Where to see it

- Add the **Invalid clicks** column (or **Invalid interactions**) to the campaigns data table; these show traffic Google filtered before billing. [M]
- **Credited cost** is the amount credited back for past invalid activity detected after the billing period ended. [M]
- Credits show as **Invalid activity** under the Adjustments dropdown in the Month card in Billing Summary. [M]
- The **Invalid Activity Credit Report** in the Report Editor shows campaign data with credits applied. [M]
- An **Invalid traffic card** is rolling out gradually and may not be in every account. [M]

#### Why other tools disagree

Google Ads removes filtered invalid clicks from reports, while website analytics may still record the visit. [M] Third-party tools may also flag as invalid traffic that Google already filtered and excluded from the bill. [M] So a gap between Ads clicks and analytics sessions does not by itself mean you were overcharged. [I]

#### Conversions and lead forms

Invalid conversions are removed if they come from invalid traffic or remain invalid for longer than 13 months. [M] Bots or users can still submit lead forms even when Google identifies the interaction as invalid, so a double opt-in process, which confirms a real person with a valid email address, can help. [M] Enhanced conversions are recommended to measure actions accurately. [M]

#### Investigation requests

If you suspect invalid activity that was not filtered:

1. Gather the exact dates when you noticed the suspicious activity; the request needs them. [M]
2. Submit through the **Click Quality Form**, for activity within the last 60 days. [M]
3. Expect several business days. [M]
4. Note that an investigation cannot confirm whether specific clicks were marked valid or invalid. [M]

#### IP exclusions

Google cannot guarantee that an excluded IP address will never click your ad, and some ISPs rotate users' IP addresses, so an excluded IP may still register a click. [M]

Common mistakes: expecting credits to appear in campaign reports; treating the analytics gap as proof of fraud; relying on IP blocks as a complete defense. [I]

Sources: F435, F436, F647–F672, F678–F680

### 2.7 Video partners

#### What they are

**Google video partners** are websites and apps outside YouTube that show Google video ads. In settings they are listed as **Video partners on the Display Network** under Networks. [M] They are separate from the Search Partner Network in 2.5, which carries search ads. [I]

#### Defaults and how to turn them on

| Campaign type | Default |
|---|---|
| Most Video campaigns | Included by default. [M] |
| Demand Gen (new and existing, as of September 2024) | Off by default; turn on in setup. [M] |

To add them to a Video campaign, tick **Video partners on the Display Network** in Networks settings and save. [M] Consequence: an image-only Demand Gen campaign with video partners disabled will not start serving on the Google Display Network in April (as stated on that page). [M]

#### What the placements support

- Devices: computers, tablets, mobile web, mobile apps and TV screens. [M]
- Formats: skippable in-stream, non-skippable in-stream, bumper and in-feed video. [M]
- Goals: Sales, Leads, Website traffic, Product and brand consideration, and Brand awareness and reach. [M]
- A skippable in-stream ad watched on video partners also adds to the view count of the YouTube video. [M]

#### Suitability on video partners

Mature and unlabeled content is excluded by default. [M] Maximum inventory shows ads on all YouTube and video partner videos that meet monetization standards. [M] Content Suitability supports Google video partners. [M] Note the page's mention of "unlabeled" sits beside the September 2024 label change on YouTube; whether it still applies to partners is not clarified.

#### Google's performance claims

Google states, as of December 2026, that adding video partners can give up to 20% additional reach for a given budget, [M] average viewability of 90% for video ads on video partners, [M] and that Video action campaigns with Target CPA bidding gained over 10% more conversions and over 20% lower CPAs. [M] These are Google's claims, with no conditions shown. [I]

#### YouTube TV and lineups

- Google has sales rights only for cable networks on YouTube TV, not broadcast; [M] some cable inventory may not be available at launch. [M]
- Ads are billed on the first frame, and a viewer who skips the whole ad is unlikely to be charged. [M]
- Approval needs 2 business days before launch, with the same timing and guidelines as YouTube Select. [M]
- Ads can run on sports programming on cable networks; the YouTube TV Sports Lineup is recommended for live sports. [M]
- The NFL lineup is offered in the US only, for non-skippable in-stream, skippable in-stream and bumper ads. [M]
- Conversion tracking must be enabled to track conversions from YouTube TV. [M]

#### Placement quirks

The YouTube app cannot be targeted directly, but youtube.com can be entered manually as a placement. [M] Display image ads do not serve on YouTube. [M] A YouTube channel or video placement set needs at least 10 channels or videos, or the campaign cannot be saved. [M]

Sources: F553, F703, F712, F717–F720, F724–F727, F730–F731, F732, F734, F742, F743, F746, F752, F755–F769

### 2.8 Display bidding

#### How you pay

Bids can be placed on a cost-per-click (**CPC**) or cost-per-thousand-impressions (**CPM**) basis. [M] With CPC you pay only for clicks, not impressions. [M] The auction winner pays the minimum needed to outrank the next advertiser. [M] The amount charged per click is often below the maximum. [M] CPM suits branding rather than traffic. [M] Max. CPM is no longer available as a bid strategy. [M]

#### Manual CPC

Manual CPC lets you set a maximum price per click. [M] Raising it generally raises the chance of appearing, because Ad Rank is partly based on it. [M] Worked example: 23 clicks at a $0.25 max. CPC cost no more than $5.75 (23 × 0.25). [M] If a seller earns US$10 per sale and 1 in 10 clicks converts, then each click is worth US$1 on average, so the max. CPC should stay below US$1 to profit. [M][I] If unsure, Google suggests starting at US$1. [M]

#### Default bids and overrides

The ad group default bid is the maximum you pay per click for any keyword or placement without its own bid. [M] A bid on a specific keyword or placement overrides it. [M] Example: with a $0.50 default, a keyword raised to $0.60 uses $0.60. [M] Placement targeting can set a unique bid for a specific webpage. [M] With automated bidding other than Enhanced CPC, the default bid cannot be edited. [M] (Enhanced CPC has since ended for Search and Display campaigns. [M])

#### Bid adjustments

A **bid adjustment** raises or lowers bids by a percentage, for device, location, or day and time. [M] Adjustments apply on top of max. CPC bids, [M] multiple adjustments multiply, [M] and a targeting method cannot have both an adjustment and a custom bid. [M] Examples: US$1 with +20% location becomes US$1.20; [M] a $1 custom bid with +20% demographic and +10% location is $1.32 (1 × 1.2 × 1.1). [M] Only device adjustments accept -100%, which excludes the device. [M] Actual bid can exceed max. CPC with Enhanced CPC, manual bidding for Search Partners, or adjustments. [M] Not all adjustments work with every campaign type. [M]

#### Automated options

- **Maximize Clicks** sets max CPC bids automatically to get the most clicks within the daily budget. [M] A bid limit can steer budget but may restrict position and clicks. [M]
- **Target CPA** (tCPA) aims at a cost per action. [M] Google recommends a daily budget of at least 10 times the target CPA; with a $20 target, that is $200 [I]. Do not set the target far below the historical average. [M]
- **Target ROAS** (tROAS): a target set 20% lower means the bid is effectively 20% higher; after learning, change in steps of plus or minus 10%. [M]
- **New Customer Acquisition** either targets only new users or bids higher for them. [M]

#### Demand Gen bidding

Options are Clicks, Conversions and Conversion Value. [M] Billing is mixed: CPM or CPC depending on the surface and format; [M] with VTC (view-through conversions) on Discover all formats bill at CPM, [M] and otherwise Discover video bills CPC or EV (engaged view: 10 seconds or more plus a click). [M] On Gmail, billing is per Teaser Click, the first click; the later click to the site is not charged. [M] Google recommends starting with Maximize Conversions and moving to tCPA or tROAS after at least 50 conversions. [M] Maximize Clicks has no minimum budget and does not allow a manual Max. CPC. [M] Frequency cannot be controlled. [M]

#### Viewable CPM (vCPM)

With **vCPM** you set the maximum for each 1,000 viewable impressions, [M] and are not charged for impressions that were not viewable. [M] It works only with CPM bidding on a Display Network only campaign; [M] ads incompatible with it will not run. [M] The bid may need to be higher than a standard CPM bid to keep spend and traffic. [M]

Worked example [I]: a $5 vCPM and 1,000 served impressions of which 600 are viewable cost $3.00. Keeping $5 of spend per 1,000 served at 60% viewability needs about $8.33 (5 ÷ 0.6).

Sources: F484, F486, F489, F637, F677, F779, F781–F795, F798–F811, F813, F816–F858, F863–F869, F882, F1091

### 2.9 Viewability

[**Viewability**](14-glossary.md#viewability) is whether an ad had a fair chance of being seen, not whether anyone looked. Google's thresholds: [M]

| Ad | Counts as viewable when |
|---|---|
| Display | At least 50% of its area is on screen for at least 1 second |
| Large display, 242,500 pixels or more | At least 30% visible for at least 1 second |
| Video | At least 50% of its area visible while playing for at least 2 seconds |

Worked example [I]: a 300 × 250 banner is 75,000 pixels, so 37,500 pixels must show for a second. A 970 × 250 banner is exactly 242,500 pixels, so the large-ad rule applies and about 72,750 pixels (30%) suffice. A likely reason for the lower bar is that half of a very large ad may not fit on a small screen. [I]

[**Active View**](14-glossary.md#active-view) is the name this module uses for Google's viewability measurement [I]; the help pages summarized here give the thresholds above but do not explain how the measurement works (see the list of unknowns). With vCPM you pay only for impressions measured as viewable. [M]

Sources: F763, F830, F837, F852, F859–F861, F891

## 3. Practitioner evidence

No practitioner evidence was found for this module.

## 4. Field hypotheses (untested)

#### Display campaigns and Demand Gen (creator-video claims)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video, "Google Display Ads Moving to Demand Gen", date not given [S] | New Display campaigns cannot be created starting January 2027, and remaining display campaigns migrate to Demand Gen in 2027 | Check the campaign-type list when creating a campaign after January 2027 | Partly supported: platform pages say new Display campaigns can only be created in Demand Gen and a voluntary migration tool opens from June 2026, but give no January 2027 date |
| Same video [S] | Demand Gen runs on YouTube, Discover, Gmail, Display Network and Maps by default | Open channel controls on a new Demand Gen campaign | Consistent with the platform's channel controls |
| Same video [S] | Selecting only Display Network and deselecting other channels targets only Display | Create the campaign, check serving reports by network | Partly consistent with channel controls and opt-out |
| Same video [S] | Custom display image assets made for traditional display can be uploaded to Demand Gen | Upload an existing asset set | Not stated on the pages found |
| Same video [S] | Demand Gen placement reporting shows all YouTube placements in one youtube.com row, not video rows | Open placement report on a Demand Gen campaign | Only partly true: Google says non-watch-page placements such as Home feed are one youtube.com row, while watch-page placements meeting minimum views or interactions get video-level rows in auction and reservation campaigns |
| Creator video on Target frequency, date not given [S] | Target frequency campaigns show ads on YouTube and video partner sites on the Display Network | Check network report | Part supported by the video partner pages in 2.7 |

Sources: F136, F137, F138, F139, F140, F430

#### Reporting and frequency (creator-video claims)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video, Custom Columns, date not given [S] | Custom columns can split metrics by network (Search, Search Partners, Display) and filter click data for GDN placements | Build a column with a network filter, compare to the standard network segment | Network split consistent; placement filtering not stated |
| Creator video, Frequency Capping in 2025 [S] | Display frequency capping cannot be set while creating the campaign; set it afterward in settings | Try to find the cap field in the creation flow | Not stated on the pages found |
| Same video [S] | Caps apply per ad, ad group or campaign, one level only | Set a cap, then try a second level | Not stated |
| Same video [S] | Average impression frequency per user is the only reach metric column for display | Open the column picker | Not stated |
| Creator video, Segments (Turkish), 2026 [S] | Top vs. Other segment shows whether ads appeared on top of search, elsewhere, or on Display | Segment by Top vs. Other | Not stated beyond a help page listing allowed values |

Sources: F129, F130, F131, F132, F133, F135

#### Exclusions and placement tips (creator-video claims)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video, Placement Exclusions Lists tutorial, date not given [S] | Display often runs on low-quality gaming sites that you can filter with a placement contains "game" filter (own test) | Filter the placement report, compare CPA and conversions | Not stated by platform |
| Same video [S] | Report is at Insights & Reports, When and where ads showed, Where ads showed; lists are in Tools, Shared Library, Exclusion lists | Follow the path | Consistent |
| Same video [S] | A list can hold up to 5,000 placements added at one time | Upload 5,001 [I] | Conflicts with platform limits of 20,000 at once and 65,000 per list; trust platform |
| Same video [S] | Lists can be applied directly to active display and video campaigns | Apply to a live campaign | Consistent with applying lists to campaigns |
| Creator video, Exclude Display Placements, date not given [S] | Display placements can be excluded at ad group or campaign level, one or many | Add exclusions at both levels | Consistent |
| Same video [S] | Excluded placements appear in the Exclusions tab; removing them lets ads run there again | Remove one, watch impressions | Plausible; not stated directly |
| Same video [S] | Blocking all mobile app placements needs Google Ads Editor | Try the web interface | Not stated |
| Creator video, Content Suitability, date not given [S] | Excluded placements can block full YouTube channels, videos, domains, apps and app categories | Add each type | Consistent |
| Creator video on content suitability [S] | Sensitive content exclusions block tragedy and conflict, sensitive social issues, profanity, suggestive and sensational content; keyword exclusions cap at 1,000 | Review account settings | Consistent with content keywords limit |

Sources: F134, F260, F261, F422, F423, F424, F425, F426, F427, F428, F429

#### Performance Max placements (creator-video claims)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video, PMax placements, date not given [S] | PMax runs across Google-owned inventory and external display | Open the placement report | Consistent |
| Same video [S] | The report is at Insights & Reports, Report Editor, PMax placement report | Follow the path | Not stated exactly |
| Same video [S] | The report lists display sites including those with zero impressions, but omits conversions and value | Open report, check columns | Not stated; compare with platform note that placements are relevant for only some PMax inventory |
| Same video [S] | PMax exclusions are account level only | Try campaign level | Consistent |

Sources: F141, F431, F432, F433, F434

#### AI-assistant answers
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google's AI advisor, date not given [A] | Sensitive content exclusions block tragedy and conflict, social issues, profanity, suggestive and sensational topics on Display and Video Partners | Compare with account settings | Partly consistent |
| Same [A] | You can exclude up to 1,000 exact-match keywords account-wide | Add 1,001 keywords [I] | Consistent |
| Same [A] | Content type exclusions can block live streams, embedded YouTube videos and below-the-fold placements | Check the content type options | Below-the-fold consistent; the rest not found on pages |
| Same [A] | An account can hold up to 65,000 excluded placements | Count entries | Consistent |
| Same [A] | PMax has no campaign-level exclusions, so account-level lists are the main way | Try campaign level | Consistent |

Sources: F258, F259, F419, F420, F421

#### Content suitability and placement exclusions: practitioner video claims (to test)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video, "Google Ads Content Suitability: How to Protect Your Brand from Bad Placements" (date not given) [S] | Content suitability offers three inventory levels: expanded, standard and limited. [S] | Open Tools, then Content suitability, and read the option names shown in your account. | The help pages name the levels Maximum, Moderate and Limited. The video's names may be an older or different wording. |
| Same video [S] | Limited inventory blocks profanity, suggestive content and violence references but also limits total ad impressions. [S] | Run the Content suitability report before and after a change and compare impressions and CPM over equal periods. | Matches the platform's warning that Limited may limit reach and performance. |
| Same video [S] | "Excluded types and labels" lets you pick content labels G, PG, T, MA, or not-yet-labeled, plus content types such as games. [S] | Check which label options your Display campaigns offer. | Platform says labels no longer apply to YouTube since September 2024. Whether the labels apply to Display is not confirmed in the pages used here. |
| Same video [S] | Excluded content types can include live streams, embedded YouTube videos below the fold on Display, and parked domains. [S] | Confirm each type in the Content suitability page and check the report afterwards. | Platform names live streams, embedded videos and parked domains; "below the fold" is not stated there. |
| Same video [S] | Excluded content themes can block fighting games, recent news, politics and religion. [S] | Open the themes list. | Platform names religion and politics as examples; the others are not named. |
| Creator video, "How to See & Exclude Display Placements in Google Performance Max Campaigns" (date not given) [S] | Performance Max display placement exclusions should be limited to brand safety or compliance reasons, to avoid restricting performance. [S] | Compare conversion rate and cost per conversion before and after adding exclusions in a test window. | Consistent with the platform's view that the report is for brand safety, not performance. |

Sources: F503, F642–F646

#### Content suitability: AI-assistant answers (to test)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google advisor assistant, answer GA029 (date not given) [A] | Content suitability controls set content maturity and exclude unwanted domains, apps or video channels. [A] | Compare against the Content suitability page. | Partly supported. |
| Same answer [A] | Standard inventory is the default and excludes strong profanity, intense violence or explicit sexual themes. [A] | Look at the selected option in a fresh account. | Platform pages disagree on the default (see 2.5), so this cannot settle it. |
| Same answer [A] | "Expanded" inventory shows ads on all monetization-eligible content including mature themes or mild profanity. [A] | Read the option text in your account. | Resembles the platform's Maximum, under another name. |
| Same answer [A] | Limited inventory restricts serving to a conservative, family-friendly subset. [A] | As above. | Consistent with the platform's description of Limited. |
| Same answer [A] | Global suitability settings can be viewed and changed on the account settings page. [A] | Look in account settings and in Tools. | The platform points to the Tools menu. |
| Same answer [A] | Inventory type settings apply to YouTube, the Display Network and Google video partners; account-level placement exclusions are enforced across YouTube, Display, video partners and Search Partner Network. [A] | Add a test exclusion and check each channel's report after a few days. | Consistent with the platform pages, which also exempt App and YouTube Sponsorship. |

Sources: F501, F502, F639–F641, F775, F776

## 5. What is not known

- Why the platform's pages give different Display Network sizes (2 million, 3 million, 35 million) and how each is counted.
- The date new Display campaigns can no longer be created and when all remaining ones migrate (only a creator claim of January 2027).
- Which of 65,000 or 250,000 applies to a placement exclusion list in which context.
- Which keyword-per-ad-group guidance (5–20 or 5–50) is current.
- The Display Network placement reporting for image ads after April 2025: no page found confirms the rollout.
- No platform page found says which inventory type is the default: one page says Maximum for YouTube and Display, another says Moderate for all accounts.
- No platform page found gives the full definition of invalid traffic or how it is detected; Google says details are confidential.
- No page found explains how the viewability measurement (Active View) works, which reports show viewability, or whether the thresholds were accredited by an outside body.
- Older pages describe selecting content exclusions inside campaigns; newer pages say they are account-level only. The date of the switch is not given beyond Video campaigns created before 2022 and the September 2024 label change.
- A platform page states that mature and unlabeled content is excluded from Video campaigns by default on video partners [M] ([source](https://support.google.com/google-ads/answer/7166933?hl=en)); it is still unclear whether this still applies after digital content labels stopped applying on YouTube.
- Which Performance Max channels the placement report omits is not listed.
- Google's video partner figures (20% reach, 90% viewability, 10% conversions, 20% lower CPA) come without sample size, period or conditions.
- Whether Display and Video 360 and direct reservation will get excluded content themes is stated only as "not yet".
- No platform page found in the supplied material covers anything that belongs to a section of this part; sections 2.1 to 2.9 of this module are written in the other two parts.
- Reach figures: the platform's help pages describe reach estimates as general guidance for comparing locations, not exact audience counts, and say they do not include all advertiser information. [M]
- Location accuracy: the platform does not guarantee location accuracy in every situation, and ads can show outside a targeted area when a search query includes the targeted location name. [M]
- Parked domains: new Google Ads accounts do not serve ads on parked domains by default. [M]
- Clicks that cannot be classed as organic or purchased are called publisher unknown clicks. [M]
- Investigating suspicious clicks: a request should include the IP addresses that generate repetitive clicks or clicks without conversions. Campaign metrics are frozen at month end so they match the monthly invoice. [M]

Sources: F898, F899, F900, F915, F962, F973, F982, F983

## 6. Check yourself

1. A Display ad group has Observation selected on three audience segments. Does that change who can see the ads, and what is it for?
   **Answer:** No. Observation leaves reach exactly as it was and only reports how the selected criteria perform, so you can adjust bids or move a criterion to Targeting later. Targeting, by contrast, restricts the ad group to the selected criteria.
2. You exclude a placement at campaign level, but the account has a different exclusion set. Which one wins, and when does a new exclusion usually start working?
   **Answer:** Account-level exclusions override the lower levels. New exclusions typically take effect within 12 hours.
3. Why should you enter an exclusion URL without "www."?
   **Answer:** Without it, the exclusion also covers subdomains, subsites and subpages. Excluding a multi-level subdomain blocks only that exact subdomain.
4. Does excluding a category guarantee your ads never appear on matching pages?
   **Answer:** No. In Google's tests a category exclusion reduced exposure to related Display Network pages by approximately 90 percent, but 100 percent is not guaranteed. Content exclusions are also applied on a best-effort basis.
5. A colleague wants to cut Performance Max spend on the "worst" sites in the placement report. Why is that unsafe, and what would a negative keyword do here?
   **Answer:** The report is meant only as a brand safety tool and is not comprehensive, because it leaves out some channels, so ranking visible placements is not a safe basis for spend decisions. Negative keywords apply only to Search and Shopping inventory, so they do nothing for Display or YouTube placements.
6. What is the difference between brand safety and content suitability, and what does choosing Limited inventory cost you?
   **Answer:** Brand safety is the floor, content so objectionable that nobody should advertise on it. Content suitability sits above it, where one brand finds content fine and another does not. Limited is recommended only for brands with strict requirements because it may limit reach and performance, and over-using controls can raise CPMs.
7. Google detects invalid clicks before the billing cycle ends in one case and after it in another. How does each show up?
   **Answer:** Before the cycle ends, the clicks are removed from campaign metrics and billing and the cost is restored to the budget. After it ends, the amount is credited in the next billing cycle when appropriate and possible; the credit appears on the invoice, not in campaign data.
8. Your Ads clicks are lower than your website analytics sessions. Does that prove you were overcharged?
   **Answer:** No. Google Ads removes filtered invalid clicks from reports while analytics may still record the visit, and third-party tools may flag traffic Google already filtered out of the bill.
9. A 970 x 250 banner is 242,500 pixels. How much of it must be visible to count as viewable, and for how long?
   **Answer:** It counts as a large display ad, so at least 30% must be visible for at least 1 second. A standard display ad needs 50% for 1 second, and video needs 50% while playing for 2 seconds.
10. You bid $5 vCPM and 600 of 1,000 served impressions are viewable. What do you pay, and what happens if you want to keep the same spend per 1,000 served?
    **Answer:** You pay $3.00, because only viewable impressions are charged. Holding $5 of spend per 1,000 served at 60% viewability would need a bid of about $8.33, so the bid may need to be higher than a standard CPM bid.

## 7. Connects to

- [03 — Campaign structure](03-campaign-structure.md): campaign types decide which networks and placements are in play, and where exclusions and content settings can be applied.
- [05 — Audiences](05-audiences.md): audience segments are applied in Targeting or Observation mode, and layering them changes reach.
- [06 — Creative and assets](06-creative.md): uploaded sizes and responsive assets decide which inventory slots an ad can fill.
- [20 — Awareness and reach](20-awareness-reach.md): video partners, viewability and suitability settings shape reach and cost in awareness campaigns.

## 8. Changelog

What changed in this module after its first check, newest first.

| Date | What changed | Where |
|---|---|---|
| 2026-12-16 | Display bidding lines showed Enhanced CPC as a current option. It ended for Search and Display campaigns in the week of 31 March 2025 | 2.1, 2.2, 2.8 |
