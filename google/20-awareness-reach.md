# 20 — Awareness and reach

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (7 statements that said something was not known corrected from platform pages) · Corrected on: 2026-12-17 (G-09 Brand Lift formulas, response table and interval wording); earlier on 2026-12-16 (video frequency cap corrected; see section 8)

**Where this sits:** This module covers the top of the funnel on Google: video campaigns on YouTube that aim to make people know a brand (awareness) or think about it (consideration), rather than click or buy right away. It builds on the campaign types, bidding and creative modules, and hands off to measurement and placement controls.
**Read first:** [03 — Campaign structure](03-campaign-structure.md), [04 — Bidding and budget](04-bidding-budget.md), [06 — Creative](06-creative.md)
**After this you can:**
- Choose a video objective, campaign subtype and ad format that match an awareness or consideration goal.
- Pick the unit you pay for (impressions or views) and work out what a budget buys.
- Set and read reach and frequency, including frequency caps and Target frequency.
- Forecast a plan in Reach Planner and decide between auction and reservation buying (YouTube TV, Masthead).
- Set up a Brand Lift or Search Lift study and read its result honestly.

## 1. The idea in plain words

Imagine you sell a new drink. Nobody has heard of it, so nobody searches for it, and nobody can click an ad for something they have never imagined wanting. Before sales comes a quieter job: getting the right people to see the brand, remember it, and start to think of it as an option.

On YouTube that job is done with video. You decide first what you want: as many different people as possible to see the ad, or fewer people to see it several times, or people to actually watch it. That choice matters more than any later setting, because it decides which campaign types, ad formats and ways of paying the setup screen will offer you. Some ads you pay for by the thousand showings, whether or not anyone watches. Others you pay for only when a viewer chooses to stay.

Once the ads run, two numbers pull against each other. One is how many different people saw the ad. The other is how many times each of them saw it. With a fixed budget, every repeat showing to someone who already saw the ad is a showing you did not give to someone new. Too few showings and the message may not register; too many and you pay to annoy people. Much of the craft is steering between the two, with caps, targets and a planning tool that estimates the result before you spend.

Then comes the awkward question: did it work? A view count or a reach number says people saw something. It does not say anyone remembers the brand. So the platform offers surveys that compare people who saw your ads with similar people who did not, and lets you check whether people went on to search for you. These studies have budget and timing rules, and they can fail quietly if you change the campaign at the wrong moment.

Finally, there are premium spots, such as the big banner at the top of the YouTube home page and ads on YouTube TV, that you book in advance instead of winning in an auction. You gain certainty and lose flexibility. A beginner should care because awareness money is easy to waste: the wrong unit, a crowded audience or a changed setting mid-flight can make a campaign look busy while it achieves little.

### Key terms used in this module

- [**awareness**](14-glossary.md#awareness): whether people know a brand or product exists and remember having seen its ad. The platform's survey tool, Brand Lift, measures the effect of YouTube campaigns on ad recall, association, awareness, consideration, favorability and purchase intent. [M]
- [**consideration**](14-glossary.md#consideration): the next step, where the person knows the brand and would think about choosing it. Brand Lift reports it as its own measure, separate from awareness. [M]
- [**reach**](14-glossary.md#reach): the number of different people (or devices) who saw the ad at least once, each counted once however many times they saw it. [M]
- [**unique reach**](14-glossary.md#unique-reach): Google's methodology that gives the absolute number of people reached; relative reach divides that number by the census population of the selected country. [M]
- [**frequency**](14-glossary.md#frequency): how many times, on average, each reached person saw the ad. Average frequency = impressions ÷ unique reach. [I]
- [**CPM**](14-glossary.md#cpm): cost per mille, the price paid for every 1,000 impressions. Cost = impressions ÷ 1,000 × CPM. [I]
- [**vCPM**](14-glossary.md#vcpm): cost per thousand viewable impressions; it counts only impressions that were viewable and suits campaigns that aim to raise brand awareness. [M]
- [**CPV**](14-glossary.md#cpv): cost per view, the price paid each time someone counts as a view of a video ad; the CPV you pay never exceeds your maximum bid. [M]
- [**view**](14-glossary.md#view): the billed unit in a views campaign (also called a TrueView view). A skippable in-stream ad counts at 30 seconds watched (or the whole ad if shorter) or an interaction; in-feed and Shorts autoplay count at 10 seconds. Bumpers and non-skippable in-stream ads never add TrueView views. Public view counts and Google Ads views are different counts. [M]
- [**impression**](14-glossary.md#impression): one showing of your ad to a person. [M]
- [**Target CPM**](14-glossary.md#target-cpm): a bid strategy where you set the average amount you will pay per 1,000 impressions; Google Ads tries to keep the campaign's average CPM at or below it. Available only for video campaigns. [M]
- [**Target CPV**](14-glossary.md#target-cpv): you tell Google the average amount you will pay for each view; it is the bid strategy of the Video views subtype, and individual views may cost more or less. [M]
- [**Maximum CPV**](14-glossary.md#maximum-cpv): the older control, the highest amount you will pay for one view; upgraded campaigns switch to target CPV set at the ad group's historical average. [M]
- [**automated bid**](14-glossary.md#automated-bid): a mode that lets a Video reach or Video views campaign start without a Target CPM or Target CPV; the system chooses the price. [M]
- [**video reach campaign**](14-glossary.md#video-reach-campaign): a campaign under the Brand awareness and reach goal that aims to show the ad to as many different people as possible within the budget, or a set number of times each. The auction subtypes are efficient reach, non-skippable reach, target frequency, ad sequence and audio reach. [M, I]
- [**in-stream ad**](14-glossary.md#in-stream-ad): an ad that plays inside another video, before, during or after it; skippable ones can be skipped after 5 seconds. [I, M]
- [**bumper ad**](14-glossary.md#bumper-ad): a non-skippable in-stream ad of 6 seconds or less, billed per impression under Target CPM. [M]
- [**multi-format ad**](14-glossary.md#multi-format-ad): a responsive video ad that can serve across in-stream, in-feed and Shorts; Google is moving older single-format video campaigns to it. [M]
- [**frequency cap**](14-glossary.md#frequency-cap): a limit on how many times one user can be shown your ad in a period; for Video it is set at campaign level only and applies to an identifier, so one person on several devices can exceed it. [M, I]
- [**Target frequency**](14-glossary.md#target-frequency): a campaign subtype where you set how many times you want each person to see the ad, per week or month, and the system bids to get them there. [M]
- [**video campaign group**](14-glossary.md#video-campaign-group): a set of campaigns managed together toward one goal, such as a weekly frequency target between 2 and 7 (Google recommends 3). [M]
- [**ad sequence**](14-glossary.md#ad-sequence): a campaign subtype that shows one viewer a planned series of 2 to 5 ads in order, using one ad format; with Target CPM it optimizes for sequence completions, not unique reach. [M, I]
- [**Reach Planner**](14-glossary.md#reach-planner): the Google Ads tool, opened from Planning in the Tools menu, that forecasts reach and frequency for a plan; its forecasts are estimates, not guarantees. [M]
- [**on-target reach**](14-glossary.md#on-target-reach): reach counted only among people in the target you chose, which is not the same as total unique reach. [M]
- [**GRP / TRP**](14-glossary.md#grp-trp): gross or target rating points, reach percentage × average frequency; 10% of the in-demo audience at frequency 1 is 10 TRPs. [I, M]
- [**Cross-Media Reach**](14-glossary.md#cross-media-reach): the measurement report that adds up separately defined video campaigns into one deduplicated reach figure. [M]
- [**reservation**](14-glossary.md#reservation): buying inventory in advance with guaranteed delivery, instead of competing in the auction; changes can be costly. [M, I]
- [**CPH**](14-glossary.md#cph): cost per hour, pricing time rather than impressions; for Masthead it means 100% share of voice during the reserved hours. [M, I]
- [**YouTube TV**](14-glossary.md#youtube-tv): a streaming television service from YouTube where ads can be placed, mainly by reservation; you cannot target specific channels or fully opt out. [M]
- [**Masthead**](14-glossary.md#masthead): the large ad slot at the top of the YouTube home feed on desktop, mobile and TV screens, sold on reservation at CPM or CPH pricing. [M]
- [**Brand Lift**](14-glossary.md#brand-lift): a survey study shown on YouTube that compares answers from people who saw the ads with answers from people who were eligible but did not; the result is the difference. [M]
- [**absolute lift**](14-glossary.md#absolute-lift): the gap between the exposed and baseline positive-response rates, in percentage points. [I]
- [**Search Lift**](14-glossary.md#search-lift): a study of whether people searched more for your brand or product terms after seeing your ads. [I, M]
- [**Conversion Lift**](14-glossary.md#conversion-lift): a study of whether ads caused more conversions, either users-based or geography-based. [M]
- [**video experiment**](14-glossary.md#video-experiment): a test that splits traffic between campaigns differing in one change, as a basic A/B test or a custom experiment of up to 10 arms. [M]
- [**third-party measurement**](14-glossary.md#third-party-measurement): measurement of the same ads by a vendor outside Google; for YouTube ads it is available only through Ads Data Hub. [M]

## 2. Mechanics

### 2.1 Video objectives

#### The vocabulary of this module
Before the settings, five plain-language ideas that the rest of the module relies on. They are explained here in everyday words first, then tied to the way Google Ads uses them.

- [**Awareness**](14-glossary.md#awareness) is whether people know a brand or product exists and remember having seen its ad. The platform's survey-based measurement tool, [**Brand Lift**](14-glossary.md#brand-lift), measures the effect of YouTube campaigns on ad recall, association, awareness, consideration, favorability and purchase intent [M]. Brand Lift gets its own section later in this module.
- [**Consideration**](14-glossary.md#consideration) is the next step: the person knows the brand and would think about choosing it. Brand Lift reports it as its own measure, separate from awareness [M]. A published Ounass study illustrates the difference: it counted 3.6 million more people with lifted awareness, 5.3 million who recalled the ads, and 3.9 million who moved into consideration, as three separate numbers [M].
- [**Reach**](14-glossary.md#reach) is the number of different people (or devices) who saw the ad at least once. Reach counts each person once, however many times they saw the ad. Efficient reach campaigns are described as optimizing for the lowest cost per unique user reached [M].
- [**Frequency**](14-glossary.md#frequency) is how many times, on average, each reached person saw the ad. Total impressions divided by reach gives average frequency [I]. Example: 500,000 impressions that reached 200,000 different people is an average frequency of 500,000 / 200,000 = 2.5 [I].
- [**CPM**](14-glossary.md#cpm) (cost per mille, meaning cost per thousand impressions) is a price you pay for every 1,000 times the ad is shown. Cost = impressions / 1,000 x CPM [I]. Example: a 4,000 USD budget at an 8 USD CPM buys 4,000 / 8 x 1,000 = 500,000 impressions [I]. A variant, vCPM (cost per thousand viewable impressions), counts only impressions that were viewable, and the platform says it suits campaigns that aim to raise brand awareness [M].
- [**CPV**](14-glossary.md#cpv) (cost per view) is a price you pay each time someone counts as a "view" of a video ad; what counts as a view differs by format and is explained in 2.2. The CPV you pay never exceeds your maximum bid, because the bid acts as a ceiling [M]. Example: 10,000 views at an average CPV of 0.05 USD cost 500 USD [I].

Sources: F40, F41, F64, F3, F133, F393

#### Objectives, goals and what each one runs
A Google Ads campaign starts with the advertiser picking an advertising objective [M]. For video, the platform's help pages name these goals and subtypes:

| Goal (as named on the help pages) | Campaign subtypes the pages name | Bidding the pages tie to it |
|---|---|---|
| Brand awareness and reach (aims to raise awareness and drive traffic or brand interaction) | Video reach campaign, or Ad sequence [M]. The reach auction has five subtypes: Efficient reach, Non-skippable reach, Target frequency, Ad sequence and Audio reach [M] | Target CPM is available [M]. Non-skippable in-stream ads can be used only under this goal [M] |
| Product and brand consideration | Get views, or Ad sequence [M] | Target CPM only in the Ad sequence subtype [M]. Cost-per-view (CPV) bidding is the usual pairing for views [M] |
| Leads, Sales, Website traffic (conversion-focused) | Video action campaigns are created under these goals [M] | Target CPA, or Maximize conversions for automatic bidding [M] |
| No goal guidance | Skippable in-stream ads can still be used [M] | Related videos are offered with CPV or tCPM bidding [M] |

Two naming points. First, the help pages use several names for the same area; for new campaigns the "Awareness and consideration" objective is renamed "YouTube reach, views, and engagements", and the page states that the objective itself is unchanged [M]. Second, the other objectives that accept conversion goals are Sales, Leads, Website traffic, Local store visits and Custom [M]; the pages in hand do not give a complete list of every objective, so the table above covers only the video-relevant ones.

Why the goal matters: the goal decides which subtypes, ad formats and bidding strategies the setup screen offers. Smart Bidding (automated bidding that optimizes toward conversions) suits campaigns whose aim is direct customer action on the site with conversion tracking in use; vCPM suits awareness [M]. Target CPA (cost per action: you set the average price you want to pay per conversion) requires conversion tracking turned on and is suited to intermediate and advanced users [M].

Best-practice video lengths on the help pages are 15 to 20 seconds for awareness and action goals and 2:00 to 3:00 minutes for consideration [M]. Also, shorter ads have higher TrueView view rates, so a 20-second version may be worth testing against a 30-second one [M].

Ads can run on YouTube, Google TV and, outside YouTube, on websites and apps of the Display Network, also called Google video partners [M]. A checkbox called Video partners on the Display Network (GVP) includes or excludes them for an ad format [M].

Sources: F4, F5, F6, F13, F14, F18, F19, F40, F41, F110, F130, F134, F136, F140, F141, F159, F224, F291, F348, F353

#### Conversion goals inside a video campaign
When the objective is Sales, Leads, Website traffic, Local store visits or Custom, you can attach conversion goals (the actions you want counted and optimized for) [M]. How they work:

1. Account-default goals are proposed as defaults for a new campaign. Suggested defaults added to a new campaign also apply to every other campaign that uses the account-level default list [M].
2. Google recommends account-default goals for most campaigns [M]. You can remove one from a campaign if that campaign should not optimize for it [M], and add other standard goals from the goals menu [M].
3. A campaign that uses goals other than the account defaults mainly optimizes for those specific goals [M]. To go back, click Use account goals in the campaign settings [M].
4. If conversion tracking is not set up, Google Ads prompts you to set it up after you select a goal [M].

Common mistakes: a single campaign cannot have multiple custom goals [M], and custom goals may be less relevant to the objective and may not optimize as well as account-default goals [M]. Frequent changes to targeting, bids or goals during the flight can hurt performance and slow optimization [M].

Sources: F19, F20, F21, F22, F23, F24, F25, F26, F27, F28, F29, F109

#### How to judge a video campaign by its goal
The help pages recommend measuring Video campaigns that are not reach campaigns mainly on their media objectives, together with conversion lift [M]. Reach campaigns that reach a broad audience or repeat the same people are recommended to be measured with Cross-Media Reach [M]. Brand Lift Surveys can measure brand awareness impact in the Shorts environment [M]. Conversion Lift based on users is offered in Google Ads for Video, Discovery and Demand Gen campaigns [M]. These tools are covered later in this module.

Sources: F61, F67, F104, F381

#### Published examples from the platform
- Arla, a food company, reported that a test with YouTube Shorts produced double the awareness lift of its business-as-usual campaigns, and its stated learning was that authenticity matters most in short-form video, since ads that feel out of place get skipped [M].
- Ounass reported using the Masthead (the large ad placement at the top of the YouTube home feed; see 2.8) together with video reach campaigns to reach 20 million unique people in Saudi Arabia and 6.1 million in the UAE [M].

These are advertiser case studies published by the platform, not general rules [M].

Sources: F1, F2, F3, F347

#### Upgrading older (legacy) video campaigns to multi-format ads
Older Google Ads video campaigns used one format per campaign (for example skippable in-stream only). The platform is moving them to **multi-format ads**, also called responsive video ads, which can serve across in-stream, in-feed and Shorts. A campaign built with the legacy single in-stream format cannot change its ad format type after creation [M], whereas campaigns built with multi-format ads can change the selected formats later in Campaign settings [M].

Two routes exist.

**Route 1: copy and paste.** When you copy a TrueView campaign you can select an option that changes its video ads to multi-format responsive ads [M]; for legacy non-skippable campaigns that option is pre-selected [M].
1. Copy and paste the campaign. A copy moved to Video view uses multi-format ads and can serve on in-stream, in-feed and Shorts [M].
2. Enter a headline and a description; they are required, and the description and long headline fields are blank by default [M]. Headline and description are mandatory even if in-feed and Shorts are not selected at first [M].
3. Check the label. Upgraded copies are labeled "Copied as multi-format (responsive)" in the Label column of the Campaigns table [M], and the ad group type is responsive video ad [M].
4. Pause or remove the original so both do not serve at once [M].

**Route 2: automatic upgrade.** The help page says Google starts automatically upgrading in-stream-only Video reach (Efficient reach) campaigns to multi-format ads from August 2026 [M], and that starting March 2027 (day not stated) it will automatically upgrade 15-second and 20-second standard non-skippable Video reach campaigns [M]. As of December 2026, the March 2027 step is therefore still ahead. In the automatic upgrade:
- The original in-stream-only ad group is paused for 7 days and cannot serve or be edited [M].
- Business name and logo are pre-filled from the last responsive ad or from the YouTube channel hosting the video [M].
- The campaign defaults to in-stream placements only [M]. Skippable in-stream is the only format on by default, and at least one inventory must be selected; Google recommends selecting all three (in-stream, in-feed, Shorts) [M].
- Ads serve only on in-stream until a headline and description are added; adding them is what lets the ads serve on in-feed and Shorts [M]. For migrated In-feed for Consideration campaigns, a description must be added to serve on Shorts [M].
- Upgraded ads go through policy review again, so their status can change [M].
- A campaign that used only skippable in-stream ads is upgraded to opt in to only skippable in-stream ads [M]. Accounts allowlisted for 20-second non-skippable ads in approved markets keep serving 20-second creatives after the upgrade [M].

Limits and exceptions:
- Campaigns that use a shared budget are not upgraded, keep serving, and cannot be edited or upgraded; Google recommends creating new campaigns to replace them [M].
- Videos of 5 seconds or less are not copied; Video view and Video reach ads need videos longer than 5 seconds [M].
- Multi-format non-skippable ads require a business name and logo, along with a video asset and destination URL [M].
- Headline limits: headline up to 30 characters and long headline up to 90 characters for Video reach [M]; the multi-format description is up to 90 characters and is used for In-feed and Shorts ads [M].
- The Multi-format video ads checkbox is checked by default for Video views campaigns [M]. If you opt out of multi-format ads, only skippable in-stream and in-feed ads can be used, and Shorts ads are unavailable [M].

Differences in view counting after migration: the "VVC in-feed" format counts an inline muted 10-second playback as a view, while the older "In-feed for Consideration" counts only clicks [M]. Google recommends adding headlines and descriptions and enabling in-feed and Shorts after the automatic upgrade [M].

Sources: F15, F34, F35, F47, F76, F77, F78, F79, F80, F81, F82, F83, F84, F85, F86, F87, F88, F89, F90, F91, F92, F93, F94, F95, F111, F112, F113, F114, F216, F231, F232, F233, F236, F237, F238, F240, F241, F270, F271, F272, F273, F384, F385, F386, F387, F400, F401

#### Related facts that apply to every video objective
- To change the business name or logo on an existing video ad, click the pencil icon next to that ad under Ads [M]. If no assets were supplied before, Google Ads suggests the name and logo of the YouTube channel of the video added to the campaign [M].
- Upload video to YouTube first; the source video should be public, because unlisted and private videos do not update public watch-page counters [M]. (Format and spec details are in 2.2.)

Sources: F108, F126, F269

<!-- 2.1 facts left out on purpose because other sections cover them: Reach Planner, YouTube TV, Brand Lift question wording, cross-media reports -->

### 2.2 Video ad formats

#### The formats at a glance
Video campaigns use the networks YouTube, Display Network video partners and Google TV [M]. Video ad formats are skippable in-stream, non-skippable in-stream, bumper and in-feed video [M], plus YouTube Shorts ads in multi-format campaigns [M].

| Format | What it is | Length | When it counts and what you pay | Notes |
|---|---|---|---|---|
| Skippable in-stream | Plays before, during or after other videos; viewer can skip after 5 seconds [M] | No minimum or maximum for the skippable format itself [M]; multi-format ads need videos over 5 seconds [M] | A viewer who chooses to watch is billed [M]. TrueView view at 30 seconds, or the end if shorter, or an interaction [M] | Remarketing is possible [M]. Usable without goal guidance [M] |
| Non-skippable in-stream | Cannot be skipped [M] | Standard 7 to 15 seconds [M]. Other limits depend on the product (see below) | Billed per impression under Target CPM [M]. Does not increment TrueView views [M] | Only under the Brand awareness and reach goal [M]. No remarketing from it [M] |
| Bumper | A non-skippable in-stream ad that plays before, during or after another video [M] | Up to 6 seconds [M]. One page says 5 to 6 seconds [M] | Does not increment TrueView views [M]. Measured as engaged-view conversions [M] | No remarketing from it [M] |
| In-feed video | Thumbnail and text shown in places such as YouTube search results and the home feed; the video plays after a click or autoplay [I] | Horizontal videos of at least 5 seconds [M] | TrueView view when the thumbnail is clicked, or on 10 seconds of autoplay, or to the end if shorter [M] | Vertical video does not serve in-feed [M] |
| YouTube Shorts | Ad in the vertical Shorts feed [M] | Up to 3 minutes; Google recommends under 60 seconds, and 10 to 60 seconds [M] | TrueView view after 10 seconds, or CTA click, or like, comment or share [M] | Only in multi-format campaigns [M] |

Plain-language terms used above. **In-stream** means the ad plays inside another video, as a pre-roll, mid-roll or post-roll [I]. **TrueView view** (the platform's name for a counted video-ad view) is defined step by step under "How a view is counted" below. **Engaged-view conversion** is a conversion credited when someone watched part of an ad without clicking and then converted later.

Sources: F167, F168, F177, F182, F184, F188, F200, F201, F219, F228, F229, F274, F288, F293, F294, F303, F83, F301, F300, F202, F224, F45, F249, F251, F44, F127

#### Skippable in-stream
Viewers can skip after 5 seconds and keep watching the video [M]. The ad is billed only when the viewer chooses to watch [M]. Skippable in-stream ads accept video of any length; the maximum file size is 256 GB [M]. All standard video metrics can be reported for them [M]. They are compatible with Demand Gen Video view, Video reach, Performance Max, Reservations and App install campaigns [M]. Where inventory is limited, for advertisers opted into Google video partners, a skippable in-stream ad may behave as an interstitial or rewarded ad [M].

Practical meaning of the skip point: because the viewer can leave at 5 seconds, the first 5 seconds carry the message if you pay per impression, and the message must hold attention if you pay per view [I].

Sources: F228, F229, F303, F299, F307, F312, F313, F314, F402

#### Non-skippable in-stream
Viewers cannot skip these [M]. Length limits differ by product:
- Standard non-skippable in-stream ads run 7 to 15 seconds [M], and the help pages say they should be 30 seconds or shorter overall [M].
- In Target frequency campaigns they run up to 20 seconds [M].
- In reserved placements the maximum is 15, 30 or 60 seconds [M]; typically 15 and up to 60 seconds on YouTube TV [M].
- 30-second non-skippable ads (16 to 30 seconds) show only on connected TV (TVs and set-top devices running the YouTube app), and must be horizontal; square or vertical 30-second assets will not run [M].
- To run 30- or 60-second ads in an auction campaign, tick the checkbox that marks the booking after selecting non-skippable in-stream [M].

The help pages disagree on a headline figure: one says non-skippable in-stream ads run 15 seconds or less, another allows 15 to 60 seconds depending on subtype. Both are true in different scopes as shown above [M].

Multi-format non-skippable campaigns can include 15-second standard ads (or 20 seconds in eligible markets for eligible customers), 30-second non-skippable ads and 6-second bumper ads [M]. A non-skippable mix can combine videos of 6, 15 and 30 seconds [M].

Non-skippable ads must follow both Google Ads policies and YouTube policies [M].

Sources: F178, F185, F186, F188, F189, F191, F194, F223, F226, F227, F270, F292

#### Bumper ads
Bumpers are non-skippable ads of 6 seconds or less that play before, during or after another video [M]. They are measured as engaged-view conversions, including on other inventory surfaces as they become available [M]. To include bumper ads for that purpose, check Include non-skippable video ad formats in the Conversions settings in Google Ads [M]. That checkbox currently applies only to bumper ads on in-stream YouTube and to AdMob rewarded and interstitial inventory [M]. Advertisers who opted in can opt out at any time [M]. Other shortform video ads are not bumper ads and are not controlled by the checkbox [M]. A different page says bumper ads can add to conversions only if the viewer clicked the ad [M]; the help pages give no wording that reconciles the two.

Only one bumper ad can be selected at a time when adding it to a campaign through Trim video [M].

Sources: F177, F200, F201, F202, F203, F204, F205, F206, F213, F283, F294

#### In-feed video
In-feed ads are charged when someone clicks to watch, or, in a Video View campaign, when the autoplay view lasts at least 10 seconds [M]. A click on the in-feed thumbnail is not counted as a click: the TrueView view is added only after the watch page loads [M]. In a Video action campaign, in-feed ads show two call-to-action buttons, one linking to the final URL and one to the video [M]. Vertical videos do not serve on in-feed inventory [M]; a campaign with only vertical videos may not serve at all, because vertical assets no longer serve in in-feed environments [M]. To run in-feed ads, tick In-feed ads in the Ad Formats dropdown during setup [M]. Copied, pasted or Ads Editor-duplicated campaigns must be manually opted in to Google TV in-feed ads [M].

Sources: F118, F182, F184, F214, F215, F295, F296, F305

#### YouTube Shorts ads
Shorts is YouTube's vertical short-video feed. How the platform describes Shorts ads:
- Available only in multi-format campaigns that also include in-stream and in-feed ads [M]. In multi-format Video view and Video reach campaigns you cannot restrict one video asset to one format such as Shorts only; you can only opt out of formats for the whole campaign [M]. Per-asset anchoring (Creative Preferences) is available only in Demand Gen campaigns [M].
- To buy them, tick YouTube Shorts in the Multi-format ads section during or after setup; the setting can be changed any time during the flight [M].
- Where they can be bought: the help pages disagree. One says Shorts ads can only be bought in Video reach campaigns with the Efficient reach goal [M]; others describe buying them through Video view campaigns [M]. One page contains both statements. The platform's own pages therefore disagree on this point.
- Creative: vertical 9:16 is recommended [M]. A video must first be uploaded to YouTube, public or unlisted [M]. Shorts ads show the advertiser's channel name and a description of up to 90 characters [M]. Mobile Shorts ads can show headline text in a call-to-action overlay card when a headline exists, and without an enabled CTA the overlay card cannot appear [M].
- Length: Shorts video ads can be up to 3 minutes long, but only the first 60 seconds play in the Shorts feed, and an overlay at 50 seconds invites the viewer to continue on the watch page [M]. Another page says only the first 3 minutes of a longer video play, then it loops from the start [M]. Pages disagree on the 60-second versus 3-minute playback limit. Google recommends under 60 seconds, around 10 to 60 seconds with varied messaging, and a variety of vertical videos [M].
- Orientation: when horizontal and vertical assets are mixed, vertical is prioritized for Shorts [M]. One page says horizontal videos serve on Shorts only when the ad group has no vertical video [M]; another says horizontal assets can serve in the vertical feed with blurred top and bottom areas [M].
- CTA: the CTA button appears 10 seconds into Video view and Video reach Shorts ads (3 seconds in Performance Max, App and Demand Gen) [M]. A click on a Shorts ad is a click on the CTA button; pausing does not count as a click [M].
- Social actions: likes increase the count and dislikes hide it; the share button works only on public videos [M]. Google Ads reports Shorts ad Likes, Shares and Comments in separate columns [M].
- Devices: Shorts ads bought through Video view campaigns can serve on all devices [M].
- Sound: Google says sound in Shorts ads has been shown to increase conversions by over 20%; this is Google's own figure and is not independently verified [M].
- Planning: Reach Planner can plan Shorts ads in Video view campaigns, except for the Shorts + In-feed mix [M].
- Published test: in one Arla campaign test, ad recall rose from a 3% lift with the business-as-usual setup to a 9% lift after native Shorts were added [M]; that is a gain of 6 percentage points, or three times the lift [I].

Sources: F44, F45, F46, F98, F99, F100, F101, F102, F166, F220, F235, F244, F245, F246, F249, F250, F252, F253, F254, F255, F256, F257, F258, F259, F260, F261, F262, F263, F264, F265, F266, F267, F268, F279, F280, F282, F390, F392, F189

#### How a view is counted
A "view" is the unit CPV bidding charges for, and its definition differs by format [M]:

| Format | A TrueView view is counted when |
|---|---|
| Skippable in-stream | The viewer engages or watches 30 seconds, or to the end if the ad is shorter [M] |
| In-feed | The thumbnail is clicked, or autoplay runs 10 seconds or to the end if shorter [M] |
| Shorts (CPV) | The viewer watches 10 seconds or to the end, clicks the CTA, or clicks Like, Comments or Share [M] |
| Bumper, non-skippable in-stream | Never; these formats do not increment TrueView views [M] |

Details that avoid common confusion:
1. If a TrueView view is already counted and a click follows, only the click is added, not a second view [M].
2. Shorts ads on CPV bidding are charged one TrueView view per impression even if several qualifying actions happen, and a looping creative is charged once per impression [M].
3. Each qualifying playback on a device is one view, so you do not pay for extra co-viewers [M].
4. A separate count exists: a YouTube public view counts when a video ad starts to play, for Shorts, skippable, non-skippable and bumper ads [M], and Shorts ads add to the public count as soon as playback starts or replays, with no minimum watch time [M]. A third count, "engagement": for in-stream ads under 10 seconds, watching the full video or clicking [M]; for Shorts, 5 seconds, a CTA click, or a like, comment or share [M].
5. Audience lists built from TrueView views get no users from bumper, non-skippable and in-stream ads under 11 seconds, since those do not increment views [M].
6. Invalid-traffic checks can take up to 30 days, so reported TrueView views may drop later [M].
7. "Video played to 100%" counts only when the whole video was watched [M].
8. An ad is viewable when at least 50% of its area is visible for 1 second in Display ads or 2 seconds in video ads [M]. For Shorts CPV the page words it as 50% on screen for two continuous seconds of playback [M].
9. Watch time is the total time spent on video ads, in seconds; each watch runs from start until the ad completes, is skipped or stops [M]. It is available for in-stream, non-skippable in-stream, bumper and Shorts, and in campaigns with several video formats it uses only in-stream, non-skippable in-stream and bumper impressions [M].
10. To compare with YouTube Analytics, compare Google Ads TrueView views only with YouTube Analytics "engaged views" from the YouTube advertising traffic source [M]. Google Ads data is delayed only a few hours, unlike YouTube Analytics [M]; YouTube Analytics reports in Pacific Standard Time and Google Ads in the account's time zone [M].

Conversions from video: video campaigns need a view, not a click, to get credit for a conversion [M]. An engaged-view conversion counts a viewer who watched 10 seconds of a skippable ad without clicking and then converted [M]; for Shorts it is 5 seconds or a CTA click [M].

Worked example: a skippable in-stream ad, CPV bid of 0.10 USD maximum. 20,000 viewers watch past 30 seconds (or interact) and 80,000 skip at 5 seconds. Only the 20,000 count as views; at an average CPV of 0.06 USD the cost is 1,200 USD [I]. The 80,000 skips are billed nothing as views [M], because skippable in-stream is billed only when the viewer chooses to watch [M].

Sources: F42, F43, F44, F117, F118, F119, F120, F121, F122, F123, F124, F125, F127, F128, F129, F133, F143, F144, F274, F275, F276, F277, F278, F284, F285, F286, F287, F297, F300, F301, F302, F303, F315, F316, F243, F42

#### Technical specs and files
- Resolution: recommended 1080p, i.e. 1920 x 1080 px horizontal, 1080 x 1920 px vertical, 1080 x 1080 px square [M]. Minimum HD: 1280x720 horizontal, 720x1280 vertical, 480x480 square [M]. Minimum SD: 640x480, 480x640, 480x480, and SD is not recommended [M].
- File formats accepted: WMV, AVI, MOV, FLV, MPEG-1, MP4, MPEGPS, 3GPP, WebM, DNxHR, ProRes, CineForm and HEVC (h265); recommended .MPG (MPEG-2 or MPEG-4) [M]. Audio-only files (MP3, WAV, PCM) are not accepted [M].
- The video must be uploaded to YouTube and set to public or unlisted before use [M]. An unlisted video does not show the channel logo, name or information in the ad [M]. It must comply with Google advertising policies [M].
- Recommended video set: at least one horizontal 60 to 180 second video, one horizontal 15-second video and one vertical 10 to 60 second video [M]. For efficient reach: horizontal 15-second and 6-second videos plus a vertical 6 to 60 second video [M]. For best performance, vertical videos for Shorts and horizontal for Feed [M].
- Multi-format reach ad fields: display URL up to 255 characters, CTA up to 10 characters, short CTA headline up to 15 characters, long headline up to 90 characters [M]. Companion banners in Video reach ads appear on computers only [M].
- Video enhancements (adding vertical versions of your videos) are on by default for new Video reach campaigns; untick the vertical versions checkbox to turn them off [M].
- Review creative best practices and format safe zones before launch [M].
- Ad formats can be seen in reports by using the Segment menu and selecting Ad format [M].

Sources: F30, F48, F49, F137, F138, F139, F182, F190, F192, F193, F199, F217, F218, F308, F309, F310, F356, F357, F358, F359, F360, F361, F363, F33, F60, F17

#### Trim video
Trim video is a Google Ads tool that cuts a longer source video into shorter ads [M]. The source must be between 7 and 300 seconds [M]. Steps:
1. Check that your YouTube channel is linked to the Google Ads account [M].
2. Choose the desired video duration under the Desired video duration section [M]. It can create 6-second bumpers, 10- and 15-second skippable ads and 15-second non-skippable ads [M].
3. Review up to 4 automatically generated trimmed videos per run [M]. Google AI recommends parts needing little or no editing to use as bumpers [M]. When editing a trimmed video you can select up to 2 segments of the original [M].
4. Save. Saved trims are shareable as a YouTube URL and cannot be edited after saving [M]; they must be uploaded to YouTube before use in a campaign [M], either to the storage channel YouTube creates or your own channel [M].

Sources: F36, F37, F38, F39, F207, F208, F209, F210, F211, F212, F213

#### Related videos
Related videos show below the video ad on mobile devices in the YouTube app [M]. They are offered under the Product and brand consideration and Brand awareness goals' subtypes, or in a goal-free Video campaign using CPV or tCPM bidding [M]. Rules: keep at least two videos in an existing list [M]; related videos must comply with Google advertising policies and the YouTube and Discover Feed ad requirements [M]. If a related video is Disapproved, edit the campaign to remove or fix it [M]; to get a fixed video re-reviewed, remove it, save, then add it back [M]. Editing a related video's title stops all related videos appearing until they are removed and added again [M]. Changes to related videos do not stop the primary ad from running [M].

Sources: F9, F10, F11, F12, F14, F172, F173, F174, F175

#### Mistakes to avoid
- Enabling several formats with a bid that is too low can stop ads serving in every selected format [M].
- Assuming vertical-only assets will serve everywhere: they may not serve in-feed [M].
- Expecting TrueView views from bumpers or non-skippable ads [M].
- Using a non-public source video and wondering why public counters do not move [M].

Sources: F120, F126, F176, F305

### 2.3 Video reach campaigns

#### What a reach campaign is
A video reach campaign is a campaign under the Brand awareness and reach goal whose aim is to show the ad to as many different people as possible within the budget, or to a set number of times each [I]. Auction reach campaigns have five subtypes: efficient reach, non-skippable reach, target frequency, ad sequence and audio reach [M]. They auto-select YouTube and Google TV as networks [M]; opting out of Google TV may limit the campaign's reach and impact [M]. In-feed ads serve on Google TV only when an Efficient reach Video reach campaign is opted in to both the in-feed format and the Google TV network [M].

The Target CPM bidding strategy (you set an average price per 1,000 impressions) is typically associated with Video reach campaigns optimized for efficient reach [M]. It supports skippable in-stream, non-skippable in-stream, bumper ads and combinations [M]. Ad sequence is covered later in this module.

Sources: F319, F348, F349, F371, F372, F382

#### The three main subtypes compared
| Subtype | What it optimizes | Formats | Lengths and specs |
|---|---|---|---|
| Efficient reach | Most reach for the budget, lowest cost per unique user [M] | Bumper, skippable in-stream, in-feed and Shorts [M]; the older form used bumpers, skippable in-stream or both [M]. Enabling multi-format adds in-feed and Shorts [M] | Any length for skippable in-stream, in-feed and Shorts; bumpers 6 seconds or less [M]. Videos over 5 seconds [M]. Horizontal serves skippable in-stream and in-feed [M] |
| Non-skippable reach | Reach with ads that cannot be skipped | Bumper and 15-second non-skippable in-stream [M]; options are 15-second, 30-second, or a mix of 6-second bumpers and 15-second ads, with the mix in beta [M] | 7 to 15 seconds (15-second ads), 16 to 30 seconds (30-second CTV ads), 6 seconds or less (bumpers) [M] |
| Target frequency | Reaching the same people a set number of times per week or month [M] | Bumper, in-stream, in-feed and Shorts [M]; multi-format ones include skippable in-stream, bumper, in-feed and Shorts by default [M]; non-skippable in-stream can be added in any mix [M] | Non-skippable in-stream must be horizontal and 7 to 20 seconds; horizontal bumpers 6 seconds or less [M] |

Auction reach campaigns can run a single 30-second ad or a mix of 6-, 15- and 30-second ads [M]. To create a non-skippable reach campaign, choose the Non-skippable reach subtype [M]. Recommended efficient-reach assets: a horizontal 15-second and 6-second video plus a vertical 6 to 60 second video [M]. Adding assets in different orientations and using multi-surface formats lets the AI optimize reach for the budget [M]. Video reach campaigns accept 6 to 60 second videos on Shorts, other types 10 to 60 [M].

Sources: F105, F169, F170, F171, F179, F180, F181, F182, F183, F185, F186, F197, F198, F363, F383, F391, F16

#### Setting up a reach campaign
1. Pick the Brand awareness and reach goal; then Video reach campaign as subtype (or Ad sequence) [M]. For non-skippable, choose Non-skippable reach [M].
2. Choose at least one ad format; a Video reach campaign must have one selected [M]. You can opt out of specific formats for the whole campaign but not per asset [M].
3. Choose networks (YouTube and Google TV auto-selected) [M].
4. Set audiences. Narrow audience and content targeting is not recommended for Video reach because it can restrict reach [M]. To reach new users, Google suggests Affinity, In-Market, Custom Segments, Detailed Demographics or Life Events [M]. Traffic served to users outside a chosen household income or parental status may occur [M]. Removing audience segments is a change to avoid, because those users can no longer be reached [M].
5. Add assets and ad fields: headline up to 30 characters, long headline up to 90 [M], and see the spec list in 2.2.
6. Set budget, Target CPM bid and frequency (next block). The Traffic Estimator shows reach and budget estimates on the right side of the screen during construction [M].
7. Use Audience expansion only if the goal is Brand awareness and reach or Product and brand consideration; extra reach depends on budget and audience size [M].

Sources: F160, F354, F355, F366, F367, F373, F384, F388, F389, F394, F409, F225, F353

#### Controlling frequency
Frequency caps limit how often one person sees your ads. Video frequency caps apply to signed-in users, or devices for signed-out users, and can only be set at campaign level [M]. One help page says in-feed, in-stream and bumper ads all count toward the campaign's cap [M]. Another says that when a person reaches the cap Google stops showing them the campaign, and that this applies only to in-stream and bumper ads in the auction [M]. Neither page mentions Shorts, or says which of these applies to in-feed ads in the auction, so do not treat a cap of 3 as a promise of at most 3 impressions [I]. Target frequency campaigns instead aim for a frequency you choose per week or month [M].

Budget timing matters: a large budget increase near the end of a campaign may leave too little time to reach frequency on new users, and a large decrease may leave too little budget to bring already-reached users up to the desired frequency [M]. With Audiences set, users are ensured to match the targeting criteria for their first frequency [M].

Sources: F306, F364, F368, F369, F370, F171, F578, F657

#### Campaign groups
When campaigns are grouped:
- For the best group-level optimization, include at least one optimizable subtype such as Efficient reach or Non-skippable reach [M].
- To optimize frequency across the whole group, use Efficient Reach or Non-skippable subtypes and set the frequency target at group level [M].
- Video reach campaigns using a Target Frequency solution optimize for their own goal, not the group goal [M].
- The Expand reach option optimizes the group to reach as many unique users as possible [M].

Sources: F396, F397, F398, F399

#### Testing video assets and reading reach data
The A/B test video assets option works only for Video reach (Efficient reach) and Video view campaigns [M]; other types need the Custom option [M]. In the basic test, the control arm must be one Video view or Efficient reach campaign [M]. Creative in the treatment arm changes through the Add videos step, the single variable tested [M]. Choosing Cost per conversion or Conversion rate as the success metric requires conversion tracking in the ad group [M]. Google reports reach data only after a minimum number of users is reached [M]. Ad destination is a campaign-level reporting segment showing where users go after clicking [M].

Sources: F7, F8, F350, F351, F352, F395, F403

### 2.4 Bidding for reach and views

A **bid strategy** is the rule that tells the ad auction what you are willing to pay and what you are paying for. In awareness and consideration campaigns the thing you pay for is not a click or a sale. It is either a block of 1,000 impressions or a counted view. Choosing the wrong unit is the most common reason a video budget behaves in a way the buyer did not expect, so this section starts with the units and then moves to the settings that use them.

#### The three units you can pay for

| Unit | Plain meaning | Where the platform's help pages say it applies |
|---|---|---|
| Impressions, priced per 1,000 | You pay each time your ad has been shown 1,000 times | Video reach campaigns and ad sequence campaigns; bumper ads [M] |
| Views | You pay when a viewer watches enough of the ad, or interacts with it | Video views campaigns (and, in older naming, TrueView campaigns for Consideration) [M] |
| Clicks or conversions | You pay when someone clicks (CPC) or you aim for a cost per conversion (Target CPA) | Traffic, sales and leads goals, not awareness goals [M] |

The help pages match each unit to a goal. Cost per click suits campaigns that want traffic to a website. Cost per thousand impressions suits video ads that aim to raise interactions with the ads. Cost per view suits video ads that aim to raise product or brand consideration [M]. Target CPA, which sets the average cost you want to pay per conversion, is available only for Video campaigns with the Sales, Leads or Website traffic goal [M]. Cost-per-view bidding is available only for Video campaigns with the Product and brand consideration goal [M]. To prioritise impressions on any network, the help pages say to pick a cost-per-thousand-impressions campaign rather than a cost-per-click one, because then you pay per impression [M].

#### Target CPM

**CPM** (cost per mille, "mille" being Latin for thousand) is the price of 1,000 impressions. An **impression** is one showing of your ad to a person. [**Target CPM**](14-glossary.md#target-cpm) (tCPM) is a bid strategy where you set the average amount you are willing to pay per 1,000 impressions [M]. Google Ads then tries to keep the campaign's average CPM at or below the number you set [M]. Target CPM is available only for video campaigns in Google Ads [M].

Why the system works this way: reach is a count of people, and you cannot buy people directly. You buy impressions at a price, and the auction spends your budget on the impressions it can win at or under your target average. Video reach campaigns are bought on Target CPM, so the advertiser pays for every 1,000 impressions [M]. Bumper ads (the six-second non-skippable format) are billed per impression under Target CPM bidding [M].

Formula and worked example [I]:

- Impressions bought = budget ÷ CPM × 1,000.
- With a budget of 4,000 USD and an average CPM of 8 USD, impressions = 4,000 ÷ 8 × 1,000 = 500,000 impressions.
- If those 500,000 impressions reach 200,000 different people, the average frequency is 500,000 ÷ 200,000 = 2.5 impressions per person (frequency is covered in 2.6).

An important exception to "optimize for reach": for video ad sequence campaigns (campaigns that show a planned series of videos in order), tCPM optimizes for sequence completions rather than unique reach [M]. The default settings of a sequence campaign therefore do not behave like a plain reach campaign.

#### Target CPV and Maximum CPV

A **view** is the unit counted for billing in a views campaign. The exact counting rules are in 2.5. For billing purposes the help pages say you pay when a viewer watches 30 seconds of the video, or the full video if it is shorter, or interacts with it, whichever comes first [M]. That is the rule for skippable in-stream ads under cost-per-view bidding [M]. In-feed and Shorts ads that play automatically count at a different point, 10 seconds (see 2.5) [M].

**CPV** (cost per view) is the price you pay for one view. [**Target CPV**](14-glossary.md#target-cpv) (tCPV) means you tell Google the average amount you are willing to pay for each view [M]. It is the bid strategy of the Video views campaign subtype [M]. When you create a Video views campaign, Target CPV is selected automatically in the Bid strategy section and you enter the average you want to pay [M]. Target CPV is available only for Video views campaigns [M]. Individual views may cost more or less than the target; the target describes the average [M].

[**Maximum CPV**](14-glossary.md#maximum-cpv) is the older control: the highest amount you will pay for one view. It was used by TrueView in-stream and in-feed campaigns for the Consideration goal [M]. When those campaigns are automatically upgraded to Video views campaigns, the bid strategy changes from maximum CPV to target CPV, and the new target is set to the ad group's historical average cost per view [M].

Formula and worked example [I]:

- Views bought = budget ÷ CPV.
- With a budget of 2,000 USD and an average CPV of 0.04 USD, views = 2,000 ÷ 0.04 = 50,000 views.
- You can compare a CPV buy with a CPM buy by converting. If viewers choose to watch (or interact) on 12 of every 100 impressions, 1,000 impressions produce 120 views, and a CPV of 0.04 USD equals an effective cost of 120 × 0.04 = 4.80 USD per 1,000 impressions. The 12% is an assumed example, not a platform figure. For context, the help pages call a TrueView view rate of about 10-15% average for in-stream ads across industries, with wide variation [M].

Two billing details change how you read results. First, with cost-per-view bidding you are billed per TrueView view in a Video views campaign [M]. Second, the cost-per-view figure in reporting counts only the cost that was eligible for views [M], so it will not necessarily equal total spend divided by views if part of the spend falls outside that definition [I]. Target CPV bidding bills only on TrueView views, which exclude TV co-viewing [M] (what co-viewing means is in 2.5).

#### Automated bid

Newer video reach and video views campaigns can launch without a number. **Automated bid** lets a Video reach or Video views campaign start without you entering a Target CPM or Target CPV [M]. A campaign on automated bidding shows the word Automated in the bid column of the ad group table [M]. A **target bid mode** is the alternative: the system aims for the most impressions or views while keeping the average cost at or below the Target CPM or Target CPV you set [M]. To set a manual target, you tick the Set a target checkbox in the ad group Bid section and enter the amount [M].

Why the distinction matters: with automated bidding the system chooses the price, so a very narrow audience combined with a high budget can push average CPM or CPV up [M]. The reason, in plain terms [I]: if the pool of eligible people is small and the budget is large, the system must keep buying from the same few people, and it will pay more to do so. A manual target puts a ceiling on that.

Other bid-related settings the help pages mention (viewable CPM, or vCPM, bidding is another unit: it charges for every 1,000 times an ad appears and is viewable, and its bids can be set at ad group level or for individual placements [M]):

- Follow the bid guidance shown in campaign construction for best results [M].
- When copy-pasting a video campaign, if you opt out of adjusting bids the bids are copied unchanged from the original [M].
- Audience expansion aims to increase campaign reach while keeping the bids at CPM and CPV [M].
- The help pages advise targeting the audience as widely as possible, since demographic-only campaigns have been shown to perform better [M].
- Turning off accelerated delivery or platform targeting, or adjusting ad rotation, may help raise view rate and lower TrueView CPV [M].
- Bulk upload templates map non-skippable campaign uploads to responsive non-skippable campaigns with type Video, Target CPM bidding and Responsive video ad groups; the automatic upgrade keeps campaign name, budget, Target CPM bid, flight dates, targeting and measurement unchanged [M].

#### Retired strategy: Maximize Lift

Maximize Lift bidding was deprecated as of March 31, 2022 [M]. It was expected to lower view-through rate compared with cost-per-view campaigns [M]. If you meet it in an old account or an old guide, treat it as history.

#### Guaranteed buying (reservation)

Auction buying means you compete for each impression. Reservation buying means you agree a quantity and a price in advance. Connect Reserve offers guaranteed impression buying for CPM and CPH (cost per hour) [M]. Display & Video 360 instant deals is a self-serve flow for guaranteed CPM and CPH impressions, and Google Ads instant reserve is a self-serve flow for guaranteed CPM impressions [M]. These are covered in more detail with Masthead and YouTube TV in 2.8.

#### Billing, reporting and public view counts are three different things

| Count | What it is | Rule |
|---|---|---|
| Billed views and impressions | What you pay for | Billing invoices, not reporting views, are the source of truth for billable impressions [M] |
| Google Ads reported views | Views counted in your campaign reports | Organic views do not appear in Google Ads reporting [M] |
| YouTube public view count | The number on the video's watch page | Not used to bill your campaign [M] |

Inline autoplay views of 10 seconds are billable in Google Ads but may not update the public counter one-to-one [M]. View-through conversions (conversions recorded after a user saw an impression but did not view or click the ad) are a separate count [M]. **Max. CPM** is the highest amount you are willing to pay per 1,000 impressions in the auction [M].

#### Common mistakes

1. Treating the target as a fixed price. Target CPV and Target CPM are averages, and individual views may cost more or less [M].
2. Comparing reporting views to invoices. Use invoices for billing questions [M].
3. Expecting a view-based setting on the wrong goal. Target CPV exists only for Video views campaigns, and cost-per-view bidding only for the Product and brand consideration goal [M].
4. Narrowing the audience while leaving the budget high under automated bidding, which can raise average CPM or CPV [M].
5. Expecting a reach-optimized result from a sequence campaign on tCPM, which optimizes for completions [M].

Sources: F416, F417, F421, F422–F427, F430–F432, F434, F438–F441, F443–F452, F454–F458, F460–F464, F466–F469, F475–F484, F492, F510, F523, F527, F540, F634

### 2.5 View metrics

The word "view" is used for at least five different counts on YouTube and in Google Ads. They follow different counting rules, are shown in different places and are not expected to match. A buyer who does not separate them will either overpay for the wrong number or distrust a report that is working correctly. This section lists each count, the rule behind it and where it appears.

#### The counts, side by side

| Count | Counted when | Billed to you? | Where it appears |
|---|---|---|---|
| **View** (ad view in a Video views campaign, also called a TrueView view) | In-stream ad: 30 seconds watched, or the full ad if shorter; in-feed or Shorts autoplay: 10 seconds; or a click or interaction [M] | Yes, under cost-per-view bidding [M] | Google Ads reporting |
| View interaction (ad sequence and tCPM contexts) | At least 30 seconds of the ad, or the whole ad if shorter [M] | Not on its own; it is an interaction type | Google Ads reporting |
| Engagement | After 10 seconds of viewership, unlike views [M] | No | Google Ads reporting |
| Earned view and organic view | After 10 seconds of watching, except on YouTube Shorts [M] | No (you are not charged for earned actions) [M] | Google Ads (earned only) and YouTube Analytics |
| YouTube public view count | Counted on the video's watch page on youtube.com; a video ad counts toward it only if the video is longer than 10 seconds [M] | No, public views are not used to bill your campaign [M] | The watch page |

Two scoping notes. First, the platform's help pages give two numbers for the billed view because the number depends on the ad type. In-stream ads count at 30 seconds (or the full ad if shorter) or an interaction, and in-feed and Shorts autoplay count at about 10 seconds, or on a click [M]. The page on skippable in-stream ads sets CPV billing at 30 seconds or an interaction [M]. Both are right for their own format. Second, inline autoplay views of 10 seconds are billable in Google Ads but may not update the public counter one-to-one [M].

#### Why the rules are different

A skippable in-stream ad starts playing because the viewer is waiting for the video they came to watch, so a 30-second threshold separates someone who chose to stay from someone who merely did not skip yet [I]. An in-feed or Shorts ad plays inside a scrolling feed and a viewer decides within a few seconds whether to stay, so 10 seconds is the threshold [I]. Engagements, earned views and organic views use 10 seconds across the board, which is why a single viewer can generate an engagement, but not yet a billed view, on the same ad [M, I].

On television screens, counting follows the room, not the device. On TV screens each co-viewer counts as a public view, while phone, computer and tablet playbacks count as one view [M]. Target CPV bidding bills only on TrueView views, which exclude TV co-viewing [M]. Separately, the impression (co-viewed) and unique-user numbers for video ads on Connected TV now count all the people watching, not only the targeted viewer [M]. A concrete example [I]: three people in a living room watch a TV-screen playback. The public count can rise by three, while the bill is for one view.

#### Metrics built on views

| Metric | Definition | Worked example [I] |
|---|---|---|
| View rate | Views divided by impressions. Help pages call about 10-15% TrueView view rate average for in-stream ads across all industries, though it varies a lot [M] | 12,000 views ÷ 100,000 impressions = 12% |
| Average CPV | What you pay when a viewer watches 30 seconds, or the full length if shorter, or engages [M]. In practice, total view-eligible cost divided by views | 480 USD ÷ 12,000 views = 0.04 USD |
| Average watch time per impression | The average seconds a person viewed a video ad per impression [M]. Unmeasured watch time, such as from a browser crash, is estimated from the average watch time of measured impressions [M] | 300,000 seconds ÷ 100,000 impressions = 3 seconds |
| Video played to 25%, 50%, 75%, 100% | The share of viewers who started the player that watched that far [M]. These quartiles are less accurate than view counting and only directional [M]. For Shorts they use the full video length, not just the 3 minutes served [M] | 100,000 players started, 40,000 reached the halfway point: 40% played to 50% |
| Conversion rate | Conversions divided by total ad interactions such as views, clicks or 10-second viewership [M] | 60 conversions ÷ 12,000 interactions = 0.5% |
| Earned action | A view, like, subscription, playlist addition or share on your linked channels after someone viewed your ad [M] | Free; repeat views by the same person count as one earned view [M] |

Earned action reporting requires the Engagement box to be checked when you link your YouTube account to Google Ads [M]. You are not charged for earned actions [M].

Some metrics are available only for ads that exist as YouTube videos. Some video metrics are available only when the video is hosted on YouTube, not uploaded directly to Google Ads, so the help pages say to host the video on YouTube for a Video campaign to get the most metrics [M]. Other limits: TrueView views, TrueView view rate and TrueView average CPV are not available for non-skippable in-stream ads [M]. Skip and View interaction types are available only with Target CPM bidding and skippable in-stream ads [M]. Cookie-based reach metrics are no longer available in Google Ads [M].

#### Why Google Ads and YouTube Analytics disagree

Different counts, different rules, different clocks. Differences in view counts between Google Ads and YouTube Analytics are currently expected [M]. Organic views do not appear in Google Ads reporting [M]. Earned views and organic views are counted after 10 seconds, except on Shorts [M], while a billed ad view in a Video views campaign follows the ad-view rule in the table. Billing invoices remain the source of truth for what you owe [M].

#### Setting up a Video views campaign

1. Choose the YouTube reach, views and engagements objective [M].
2. Choose the Video views goal and the Video campaign type [M]. Video views and YouTube subscriptions and engagements goals do not require choosing a campaign subtype [M].
3. Select at least one ad format inventory: in-stream skippable, in-feed or Shorts [M].
4. Add up to 5 videos [M]. Video view campaign ads require long headlines and descriptions [M].
5. Accept Target CPV in the Bid strategy section and enter the average you will pay per view [M].

Video views campaigns pay only for TrueView views [M]. You can also create a Video campaign without guidance, which instead asks you to choose a subtype [M]. Smart campaigns (the simplified campaign type) offer a goal called Get more brand awareness with video views, available only when creating a Smart campaign in Smart Mode [M].

#### Case studies from the platform's own pages

The Ounass YouTube campaign generated 89 million views across Saudi Arabia and the UAE, and its view-through rates reached 69% in the UAE and 50% in Saudi Arabia, which the case study says beat regional retail benchmarks [M]. These are advertiser results presented by the platform, not settings you can reproduce on request. In a best-practice note on short-form video, Arla Foods says view counts can be a misleading measure of impact [M]. In practice that means a campaign judged only on "views" can look successful without moving anything a business cares about [I]. The measurement tools that go beyond views (Brand Lift and Search Lift) are covered in 2.9.

#### Common mistakes

1. Quoting the public view count as ad delivery. It is not used for billing [M].
2. Reading quartile completion as a precise number. It is directional [M].
3. Judging non-skippable in-stream ads on TrueView view rate, which is not available for that format [M].
4. Expecting equal numbers from Google Ads and YouTube Analytics [M].

Sources: F415, F427, F428, F453, F454, F457, F458, F475, F485, F486, F503–F507, F509, F511–F513, F517, F521–F545, F547, F548

### 2.6 Frequency and unique reach

An awareness campaign is judged on two numbers that pull against each other: how many different people saw the ad, and how many times each of them saw it. Every control in this section moves one of those two numbers, so the section begins with definitions and the arithmetic that links them, then covers how to read the report columns, how to cap frequency, and how to aim for a frequency on purpose.

#### Reach, unique reach and frequency

**Reach** is the number of different people who saw your ad at least once. Google's **unique reach** methodology gives the absolute number of people reached; relative reach divides that number by the census population of the selected country [M]. **Frequency** is how many times a unique user saw your ad over a given time period; the help pages phrase it as the minimum number of times a unique user saw the ad [M]. **Average frequency** is the average across everyone reached. It is not stated as a formula in the help pages, but it follows from the definitions [I]:

- Average frequency = impressions ÷ unique reach.
- Relative reach = unique reach ÷ country population.

Worked example [I]: a campaign delivers 3,000,000 impressions to 1,200,000 unique people in a country of 24,000,000. Average frequency = 3,000,000 ÷ 1,200,000 = 2.5. Relative reach = 1,200,000 ÷ 24,000,000 = 5%.

Why the two numbers trade off: with a fixed budget, impressions are fixed. Every extra impression you give to someone who has already seen the ad is an impression you did not give to someone new. A high average frequency with a flat reach figure therefore means money is being spent repeating, not extending [I]. In the other direction, one exposure may be too little for the message to register. The platform's own recommended weekly frequency for its campaign groups is 3, which it says is based on its own research into optimal frequency for ROI and sales [M]. The Reach Planner help page gives 2.7 times per week as an example of an optimal average frequency on YouTube [M]. Both figures are starting points, and the pages do not publish the underlying studies.

#### Where reach and frequency appear in Google Ads

Reach and frequency data is available for Display, Demand Gen, Video and App campaigns [M]. You add the columns to a campaign table from the Reach and frequency metrics column group on the campaign page [M]. The columns cover unique users, average impression frequency per user (overall, 7-day and 30-day) and the frequency distribution from 1+ to 10+ [M].

The **frequency distribution** is a histogram: each bucket says how many reached users saw the ad at least that many times. The buckets are 1+, 2+, 3+, 4+, 5+ and 10+ [M]. Worked example [I]: of 1,000,000 people reached, 1+ is 1,000,000 (everyone who saw it), 2+ is 550,000, 3+ is 300,000 and 10+ is 20,000. That reads as: 45% saw the ad exactly once and 2% saw it ten or more times. The preferred metrics for measuring a frequency campaign are the average impression frequency per user over 7 days and the frequency distribution [M].

Reading limits to know before building a report:

| Limit | Rule |
|---|---|
| Date range for most reach and frequency metrics | 92 days or less [M] |
| Date range for frequency distribution | 31 days or less [M] |
| Data delay | Up to 3 days (the target frequency page says up to 72 hours), so the latest days may be incomplete [M] |
| Retention | Unique reach and frequency metrics are kept for only 3 years, so older data cannot be viewed [M]; the help pages also say a policy keeping these metrics for 3 years is about to start [M] |
| Cookie-based reach metrics | No longer available in Google Ads [M] |
| Small areas | Reach metrics may look inconsistent for campaigns that target small areas such as a single city or zip code [M] |
| Brand Report | At most 10,000 campaigns, and reach metrics for a date range of at most 92 days [M] |
| Several campaigns | Spend and impressions are summed while reach is deduplicated [M] |

Average weekly frequency is measured over all exposed users in a 7-day period, not only the users in the target demographic [M]. That means a campaign aimed at adults 25-44 reports an average that includes anyone else who happened to see the ad. [I]

Two reporting tools sit above the campaign table. Digital Video only reports show reach and frequency for Google Ads campaigns and are available in all countries, covering mid-flight monitoring of running campaigns and post-campaign reporting of historical campaigns [M]. The Brand report, opened from Insights and Reports on a campaign group, shows total impressions, CPM and reach [M]. Video campaigns optimized to maximize reach or reach frequency goals are the ones recommended for selection in these reports [M].

#### Frequency caps

A **frequency cap** is a limit on how many times one user can be shown your ad within a period. After a user reaches the cap, Google stops showing that Video campaign to that user [M].

| Campaign type | Where it is set | What it counts | Notes |
|---|---|---|---|
| Video | Campaign level only [M] | Impressions, views, or both, per day, week, month, or any combination; the value must be a whole number such as 4, not 4.5 [M] | In-feed, in-stream and bumper ads all count toward the campaign's cap [M] |
| Display | Campaign, ad group or ad level, and only after the campaign is created [M] | Viewable impressions only [M] | Google recommends letting Google Ads optimize how often Display ads show rather than setting your own cap [M]. Set it through Frequency management in the campaign's Additional settings [M] |
| Demand Gen | Not supported [M] | Not applicable | Reach Planner also has no frequency caps for Demand Gen or Target frequency campaigns [M] |
| Video ad sequence | Default one sequence per person in 7 days; can be changed to one sequence per person in 30 days [M] | Sequences, not single impressions | |

Mixed-use videos need care. One help page says that if the same video is used in other Video campaigns, only their in-stream and bumper impressions or views count toward the original campaign's cap [M]. Another says impressions and views from other Video campaigns that use the same videos count toward a campaign's cap [M]. The pages differ in how much of the other campaigns they count, so assume that sharing a video across campaigns lowers the number of impressions a single campaign can still deliver to the same user, and check the cap behavior in a small test before relying on it [I].

Identity is the second limit. One help page says YouTube currently supports frequency caps on cookies, and a cap applies per cookie, so one person across several devices can exceed the cap [M]. A different page says caps use Publisher-Provided IDs, Exchange-Provided IDs or Identifiers For Advertising when cookies are not available [M]. Display frequency capping uses third-party cookies by default and falls back to first-party cookies when they are unavailable [M]. The pages therefore describe the identity method differently; the consistent point is that a cap is applied to an identifier, and a person using several devices or browsers can look like several users [I].

#### Target frequency

**Target frequency** is a campaign type where, instead of capping the maximum, you set how many times you want each person in the audience to see the ad, and the system bids to get them there. After users receive the first impression they become eligible for the remaining impressions until the target is reached [M]. It is available on YouTube and Display & Video 360 [M]. Under "Create a campaign without guidance", Target frequency is chosen as the campaign subtype [M].

Choosing the target: a drop-down lets you pick a weekly or a monthly frequency [M]. The platform's pages state two different supported ranges. The Target frequency pages say weekly 2-7 and monthly 4-12 [M]. Reach Planner help pages say an average weekly target of 2-4 or an average monthly target of 4-8 [M]. No page found explains the difference, so check the range offered in the campaign you are building. The campaign group page also says the frequency-target option accepts a weekly target between 2 and 7 [M].

Cost arithmetic [I]: to give each of 1,000,000 people in the audience a weekly frequency of 3, you need about 3 × 1,000,000 = 3,000,000 impressions per week. At an average CPM of 8 USD that is 3,000,000 ÷ 1,000 × 8 = 24,000 USD per week, before waste on people outside the audience. Raising the target without raising the budget does not raise delivered frequency; it spreads the budget thinner.

Requirements and limits, as the help pages state them:

| Topic | Rule |
|---|---|
| Ad groups | Currently only one ad group [M] |
| Budget | Must not use shared budgets [M] |
| Buying | Auction and reserve; reserve only for non-mixed formats [M]. Also available in YouTube Select for US Consolidated Flow bookings [M] |
| Network | Does not work for Google Video Partners; the program is available for YouTube and Display & Video 360 [M] |
| Targeting supported | Google-built or custom audience segments; demographic targeting for age and gender in the Audience section [M] |
| Targeting not supported | Contextual targeting, topics and dynamic lineups, keywords, placements [M] |
| Sensitive content | Can run sensitive ads such as alcohol or gambling, but average frequency may be lower; custom segments must not be built from sensitive keywords or categories, or spending on those audiences is limited [M] |
| Demographics | Ads may be shown outside the selected demographic in order to reach the target frequency, although users outside the selected age or gender should not normally receive Target frequency traffic [M] |
| Legacy in-stream-only campaigns | Cannot add in-feed or Shorts, and may get less reach or a higher CPM [M] |
| Conversion | An existing campaign cannot be converted into a Target frequency campaign; a new one must be created. Setting up a Unique reach campaign and then shifting it to frequency is not recommended [M] |
| Single-surface delivery such as CTV | Not currently optimized, though it can be tested [M] |

Practices the pages recommend, with the reasons [M for the rule, I for the reason]:

1. Check the built-in bid suggestion so the bid is high enough for the frequency goal. A bid too low cannot win the repeat impressions [I].
2. Add at least as many creatives as the target number, or more, to avoid creative fatigue (viewers tiring of seeing the same ad). Creatives can be swapped at any point during the campaign.
3. Target broadly. Demographic-only campaigns have been shown to perform better, and the page recommends targeting the audience as widely as possible.
4. Keep negative targeting limited, because excessive brand-safety exclusions can harm performance. Using an ad schedule may also decrease performance.
5. Avoid large changes to the configuration mid-flight, because frequency builds over time. Pausing and resuming later makes it harder to keep growing frequency. Adding new audience segments less than a week before the campaign ends leaves too little time to reach the target.
6. Do not reuse the Target frequency creative in other campaigns, which can make reported average frequency look lower.
7. Allow for reporting delay. Reach and frequency reports can be delayed by up to 72 hours.

Measure Target frequency with the 7-day average impression frequency per user and the frequency distribution histogram [M].

The help pages also ask to check the bid suggestion, to follow the bid guidance in campaign construction, and to raise the budget if a higher bid hits the budget cap [M]. For reach-focused campaigns measured with a survey, set a frequency cap so that more viewers can view the ad and respond to the survey [M].

#### Video campaign groups

A **video campaign group** is a set of campaigns managed together toward one goal. To create one, open Campaign groups from the Campaigns menu [M]. Groups offer two optimization goals that control how the grouped campaigns work together [M]. The frequency-target option optimizes the group toward a weekly frequency target between 2 and 7, and Google recommends 3 [M]. The Campaign groups tab then shows group unique reach, average frequency, cost, impressions and average CPM [M]. Unique Reach reports can be built from the Reports section or from pre-made templates by choosing the group's campaigns and dates, then downloading [M].

A frequency cap on an individual campaign is a hard limit on how many times a user can be served ads from that campaign within a period [M]. Groups containing campaigns with their own caps may not reach the group's frequency goal, because the caps can restrict ad display, so the pages say to keep individual caps flexible [M]. VRC Target Frequency campaigns are not recommended inside a frequency-optimized group because they ignore the group target [M]. Video views and Demand Gen campaigns inside a group keep optimizing for their own goals, such as views or conversions [M]. Sponsorships, CPH Masthead, PA-Sensitive YouTube Select Lineups and DV360 Google Ad Manager and 3P Publisher Buys are not supported in video campaign groups [M].

#### Ways to widen unique reach

- Google recommends selecting all three Efficient reach ad formats to maximize unique reach [M].
- Adding exclusions may limit the reach of a video campaign [M]. Demographic groups targeting lets you choose age, gender and parental status, so each choice narrows the pool [M].
- Reach Planner's on-target reach is not the same as total unique reach [M] (see 2.7).

#### Common mistakes

1. Reading overall average frequency as a target-audience number. It covers all exposed users, not only the target demographic [M].
2. Pulling a frequency distribution for a quarter. The table shows it only for 31 days or less [M].
3. Judging a campaign on yesterday's reach figures when reports can lag up to three days [M].
4. Setting a Target frequency campaign with a bid too low, a tiny audience, an ad schedule or many exclusions, then expecting it to reach the target [M, I].
5. Expecting a cap to hold per person. Caps work on identifiers, so one person on several devices may exceed it [M].

Sources: F442, F470–F472, F516, F536, F554, F568–F579, F581, F582–F612, F615–F619, F622–F632, F635–F673, F677–F679, F580

### 2.7 Reach Planner

Before spending on a reach campaign you want to know what the money is likely to buy: how many people, how many times each, at what cost. **Reach Planner** is the Google Ads tool that forecasts this for a plan you describe. It is opened from Planning in the Tools menu [M]. It can forecast non-conversion metrics such as reach and frequency [M]. It produces a forecast only when there is enough data to model potential reach for the campaign settings [M].

#### Which planner for which job

| Situation | Tool the help pages name |
|---|---|
| A new Demand Gen campaign | Reach Planner, which can forecast it without signals about creatives, landing page or conversion type [M] |
| An existing Demand Gen campaign with history | Performance Planner, based on the campaign's historical data [M] |
| New YouTube video reach or views campaign, optionally with TV | Reach Planner [M] |

Reach Planner is not available in every region. Access is being expanded gradually to qualified Google Ads accounts [M]. Lists of supported countries exist for the Americas, Europe, the Middle East and Africa, and Asia-Pacific [M]. TV and YouTube population data may be missing from a forecast, depending on the country [M]. The video walkthroughs on the help pages show the tool as of 2024, so the pages say to check the tool itself for the latest changes [M].

#### What goes into a plan

| Input | Rule |
|---|---|
| Date range | 1 to 92 days [M]. A rate card campaign with a date range spanning 2 years does not return a forecast, and next year's rates may not be available yet [M] |
| Age | Must be 18 or older. Minors and the 13-17 bracket are not supported [M] |
| Parental status | Can include or exclude parents, non-parents, or people with unknown status [M] |
| Devices | Desktop, tablet, mobile or connected TV can be included or excluded [M] |
| Audiences | Affinity, custom segments, in-market, life events, or your data [M]. Lookalike segments are available only for Demand Gen in Reach Planner [M]. Audiences can be added only to YouTube line items, and this does not change who the plan is reported against [M] |
| Google video partners (GVP) | Included by default and can be changed on the forecast page [M]. To target only selected lineups, remove them from the plan page [M] |
| Ad formats, pricing, budget | The Create your own option lets you choose formats, pricing options and budgets yourself [M]. Pricing is Auction, Reservation or Rate-card, depending on the campaign type [M]. The custom product mix format drop-down offers CPV, CPM, reservation CPM and CPA formats [M] |
| Alcohol, gambling and food | Forecasts take into account the Alcohol, Gambling and games, and HFSS Food and non-alcoholic Beverages policies. A plan can target only countries where alcohol or gambling ads are allowed [M] |

Full-funnel product mixes offered by the tool are starting points and can vary with goals, budget, creatives and industry [M]. The tool assumes each campaign has one ad group and one ad format, so create a separate campaign for each ad format when implementing a plan [M].

A plan can also return no forecast. Targeting that is too narrow gives very few impressions and can stop Reach Planner from generating a forecast [M]. If Reach Planner reports keywords in a custom audience, remove those keywords from the audience to get an estimate [M].

#### Where the numbers come from

Reach Planner bases a forecast on recent data from a period as long as the plan's dates, up to 92 days, so a forecast cannot run beyond 92 days [M]. Reach Planner data is updated weekly [M]. Forecasts may change with the season when auction formats such as YouTube in-stream ads are in the plan [M]. Reach Planner forecasts are estimates and do not guarantee any performance or outcome [M].

Three population figures define the audience the forecast is measured against:

- **YouTube population**: the people in the target demographic reachable by YouTube ads in an average 30-day period; it is not shown for sub-locations or audiences [M].
- **Digital population**: people who reported using the internet in the last 30 days [M].
- **TV population**: people who reported watching TV in the last 30 days [M].

Changing the population size does not change how many people the plan can reach [M]. In other words the population is a denominator for percentages, not a lever [I]. On-target reach is not the same as total unique reach [M]: on-target reach counts only people who fall in the target you chose, while unique reach counts everyone who saw the ad.

#### Reading a forecast: a worked example

The following numbers are an invented illustration of the arithmetic, not a forecast from the tool [I]:

1. Budget 100,000 USD at an average CPM of 8 USD buys 100,000 ÷ 8 × 1,000 = 12,500,000 impressions.
2. At an average frequency of 2.5, those impressions reach 12,500,000 ÷ 2.5 = 5,000,000 people.
3. If the target audience (the denominator) is 20,000,000 people, on-target reach is 5,000,000 ÷ 20,000,000 = 25%.
4. Gross rating points (GRPs) and target rating points (TRPs) express this as reach % × average frequency: 25 × 2.5 = 62.5 points.

The help pages give the same relationship in one example: a media plan reaching 10% of the in-demo audience at frequency 1 gives 10 TRPs [M]. GRPs shown when selecting TV campaigns are based on adults 18+; GRPs for another demographic appear only when a target demo is selected [M].

The reach curve (reach on one axis, budget on the other) usually bends: each extra budget step buys fewer new people than the one before, because the easy-to-reach people have already been reached [I]. A saved media plan must have its forecast refreshed before the reach curve and TV viewer estimates can be reviewed [M].

#### Frequency suggestions and plan suggestions

- A **frequency suggestion** appears only when the forecast is below the vertical's weekly benchmark [M]. It uses your vertical, inferred from your Customer ID, combined with forecast modeling [M]. Without a vertical match, an average global frequency suggestion is shown instead [M]. Selecting Apply on the card updates the plan metrics immediately [M].
- Frequency suggestions cover all Reach Planner ad formats and campaign types except Target Frequency and Demand Gen [M]. Changing a line item's flight date stops the suggestion from appearing [M].
- Plan suggestion cards appear under the Total Budget input box and slider [M]. On the homepage they were rolling out in May 2026 to select users only [M]. They update bi-weekly and their metrics can differ slightly from the live plan, so check the Data as of label [M]. The suggested budget uses your historical data and the default Reach Planner settings for your country [M]. Audience suggestions on the plan page were available from July 2024 to select users only [M].
- Review AI-generated Reach Planner suggestions before use to check they fit your brand voice and audience [M].

#### Conversion rate inputs

For plans that include action-based goals, Reach Planner needs a conversion rate. It offers two fixed suggested rates, High and Low [M]. Plans without Action-based campaigns get a default conversion rate based on inventory-wide medians for each campaign type [M]. For VAC (an abbreviation the help page uses without expanding) and Demand Gen plans, the pages say to use a rate in line with past campaigns for similar conversion types [M]. Enter the rate at the budget you plan to spend, because it changes with budget [M]; the rate you enter stays fixed along the whole conversions curve and is not adjusted to budget [M]. Conversion forecasting is based on conversion measurement in Google Ads [M]. Reach Planner does not forecast conversion metrics from linear TV campaigns [M].

#### Planning TV and YouTube together

TV planning in Reach Planner is offered only in select countries [M]. TV in Reach Planner uses historical TV measurement data from a media measurement provider in the country where the plan originates [M]. It combines YouTube forecasts with historical TV data to calculate the predicted impact of a YouTube and TV campaign [M]. Reach Planner uses only the part of a historical TV campaign that matches the length of your plan [M]. By default it recommends a TV and YouTube budget split that maximizes total reach [M]. TV in Reach Planner measures mobile, desktop, tablet and connected TV usage in every country where YouTube is available [M], and its forecasts are estimates that do not guarantee performance [M]. The TV audience shown can be a superset, so actual targeting settings may not match the target audience displayed [M].

| Availability | Countries |
|---|---|
| Linear TV for all users | Argentina, Canada, Chile, Colombia, United States, France, Germany, Australia, India, Japan and Vietnam [M] |
| Linear TV for select clients and agencies | Argentina, Brazil, Chile, Colombia, Mexico, Netherlands, Indonesia, Malaysia, Philippines, South Korea and Thailand [M] |
| Connected TV data for all users | United States only [M] |

If the target market does not support TV planning, the YouTube and linear TV channel cannot be selected [M]. TV pricing can be changed by overwriting the CPM or cost per TRP or CPP (cost per rating point), or by adding a discount to the rate card cost [M].

#### Measuring what you actually delivered: Cross-Media Reach

**Cross-Media Reach** is the measurement report that adds up separately defined video campaigns into one deduplicated reach figure [M]. It is found under Measurement in Google Ads; if it is not listed, the account needs a Google representative to allowlist it [M]. Access may be restricted by third-party TV data licensing terms: in some countries licenses give any user unlimited access, while in others extra allowlisting is required [M]. It reports unique reach, on-target reach, effective reach, incremental reach, frequency, impressions and TRP, and spend and efficiency [M].

Limits [M]: it currently cannot measure a campaign across multiple countries; results are a percentage of the selected country's population; every available country gets national totals while selected countries also offer state, region or sub-location breakdowns; Search and Display campaigns cannot be measured; Video campaigns run entirely outside Google Ads, such as in Display & Video 360, cannot be measured; both report types require a selection of Digital campaigns; TV data naming may not match how agencies or advertisers name brands. Digital Video campaigns that ran in parallel with TV or were part of a cross-media flight are particularly suited to TV reports [M]. TV campaign reports stay on the Cross-media reach page, and there is no limit on how many campaigns can be added to a report [M].

#### Saving, sharing and exporting a plan

1. Select Save on the plan page and give the plan a name [M].
2. Opening a saved plan shows the forecast as it was when saved. After refreshing a plan with future dates, the forecast reverts to its previous version unless the plan is saved again [M]. Refreshing creates a new forecast that must be saved to be kept [M].
3. A plan with past dates is a read-only record of the original forecast [M]. Saving a copy keeps the forecast details for the selected date range [M]. Settings can be copied into a new plan with Make a copy in the More options menu [M].
4. Plans are private to their creator within a Customer ID by default, and in a manager account they exist only at the account level and cannot span accounts [M]. Sharing to all users gives view-only access to anyone who can access the account, set through Edit Sharing settings and then Share in Reach Planner (View-only access) [M].
5. Export options: a CSV file to the desktop, containing core plan details such as location, demographics, date ranges and ad formats and importable into Google Sheets [M]; a screenshot PNG [M]; or Google Slides, which emails you when the deck is ready [M]. A downloaded CSV keeps the last saved information and detailed metrics [M].

#### Common mistakes

1. Treating the forecast as a promise. The help pages call it an estimate [M].
2. Reading a TV audience as exact targeting. The TV audience is a superset [M].
3. Planning a flight longer than 92 days, or changing a line item's flight date and expecting a frequency suggestion to stay on screen [M].
4. Building one campaign with several formats from a plan that assumes one ad group and one format [M].
5. Using on-target reach where unique reach is meant [M].

Sources: F437, F490, F491, F549–F557, F673–F677, F693–F706, F708–F725, F730–F733, F737–F765, F766–F802, F878, F879

### 2.8 YouTube TV and Masthead

Most YouTube ad buying in earlier sections happens in an auction: you set a bid and compete for each impression. The premium formats in this section are mostly bought differently. You agree a placement, a price basis and a quantity ahead of time, which is called a **reservation**. The trade is certainty (the placement is guaranteed) against flexibility (changes can be costly). This section covers the buying routes, then YouTube TV placements, then the **Masthead**, the large ad slot at the top of the YouTube home feed.

#### Auction, reservation and rate-card buying

| Buying route | What it means | Notes from the help pages |
|---|---|---|
| Auction | You bid and win impressions case by case | When building a Video reach campaign you choose between Auction and Reservation [M] |
| Reservation | Inventory is booked in advance, with guaranteed delivery | Reservation campaigns are limited to some advertisers; others must contact a Google sales representative [M]. For YouTube TV placements, buying by reservation rather than the auction makes sure ads appear there [M] |
| Rate-card | Pricing set by a published rate | Pricing options are Auction, Reservation or Rate-card, depending on the campaign type [M] |

Formats available by reservation [M]:

- Premier reach reservation campaigns can use non-skippable, bumper, skippable, Shorts and pause ad formats.
- Standard reach reservation campaigns can use non-skippable, bumper and skippable ad formats.
- For Reservation campaigns in Google Ads, a skippable in-stream ad must be between 12 seconds and 6 minutes long.
- YouTube Select ad formats can only be bought as reservation.

Self-serve routes for guaranteed buying: Connect Reserve offers guaranteed impression buying for CPM and CPH, Display & Video 360 instant deals is a self-serve flow for guaranteed CPM and CPH impressions, and Google Ads instant reserve is a self-serve flow for guaranteed CPM impressions [M]. **CPH** (cost per hour) prices time on the page rather than impressions; the help pages describe it for Masthead as 100% share of voice during the reserved hours (see below) [M, I]. Reach Planner does not support some targeting and exclusion options that reservation campaigns offer [M], and lineups (the curated sets of channels or content in YouTube Select) do not apply to Demand Gen or Masthead campaigns, so Reach Planner has no lineup forecasts for them [M].

Reservation campaigns in video campaign groups: the supported ones are YouTube Select Lineups (In-Stream and Shorts), CPM Masthead and Pause Ads [M]. A Brand Lift study for a YouTube Reserve campaign must be configured during the initial campaign setup [M].

#### 30-second non-skippable ads

Non-skippable in-stream ads normally run 15 seconds or less. The 30-second non-skippable ad (a video of 16 to 30 seconds) is a separate format that shows only on Connected TV, uses Target CPM bidding, and can run by reservation or through the Google Ads auction [M]. Recommended lengths for CTV are 15 and 30 seconds; accepted lengths are 7 to 15 and 16 to 30 seconds; an ad of 6 seconds or less runs as a Bumper [M].

On YouTube TV the length rule is tighter: a 30-second YouTube TV ad must be between 29 and 31 seconds long, and ads outside the 1-second tolerance will not serve [M]. 30-second and 60-second formats are available in YouTube TV and YouTube Select Lineups through Google Ads Reservations and DV360 Instant Deals, and YouTube-hosted creatives and VAST tags (a standard format for supplying ads from an ad server) are supported for both lengths [M].

#### YouTube TV placements

**YouTube TV** is a streaming television service from YouTube, and ads can be placed on its channels. The pages describe what can and cannot be done.

Buying and eligibility [M]:

1. YouTube TV ad formats are booked on a reservation basis, for example through YouTube Select reserved media placement.
2. A 30-second non-skippable ad on YouTube TV can run by reservation or through the Google Ads auction. Buying by reservation rather than the auction makes sure ads appear there.
3. YouTube Select reservation campaigns and auction non-skippable campaigns may be eligible to serve on YouTube TV but are not guaranteed to. Eligibility does not guarantee that an ad will serve.
4. Ads eligible for YouTube TV are checked in creative review against Google and partner policies; an ad that fails a partner's guidelines will not serve on that partner's YouTube TV channel. The process follows YouTube Select. Most reviews finish within one business day, complex ones can take longer, and to be reviewed by a set date you should submit several days ahead.
5. Skippable ads cannot be bought for a YouTube TV-only lineup such as the YouTube TV lineup or YouTube TV Sports lineup. Skippable in-stream ads can run on YouTube TV through YouTube Select Run-of-Lineup and Content Lineup, tCPM, Video action and CPV campaigns.
6. To start using Branded Slates on YouTube TV, contact your Google Ads sales representative.

Controls and what is not available [M]:

| Available | Not available |
|---|---|
| Demographic targeting (gender, user language, parental status, age), affinity, geo and frequency capping | Targeting specific YouTube TV channels, and fully opting out of YouTube TV serving |
| Geo targeting at state, DMA (designated market area) and zip code level | Targeting specific ad pod positions; first position targeting does not apply |
| Excluding up to 10 YouTube TV channels at account level in Google Ads auction campaigns, under Content suitability in the Tools menu | Network or program targeting; specific shows can only be excluded in a direct reservation buy |
| Brand Lift measurement; Search Lift studies on reservation campaigns cover all creative lengths, including 6, 15, 30 and 60 seconds | Remarketing lists built from a YouTube TV ad to remarket the viewer on YouTube |

For YouTube TV geo targeting, use only broad demographics such as ages 18-49 and 25-54; affinity targeting and exclusion lists are not recommended there [M]. For short advertising periods, deliver assets earlier than the 48-hour turnaround requirement [M]. Changing YouTube TV periods, budgets, creative allocations or targeting makes the system release and re-forecast all inventory, risking loss of inventory [M]. The reason is that reserved inventory is held for specific plans, and a changed plan must be matched to inventory again [I].

#### Masthead

The **Masthead** is the ad slot at the top of the YouTube home feed, shown on desktop, mobile and TV screens. Masthead ads are sold on reservation at either CPM or CPH pricing [M]. CPH Masthead ads are available only on a reservation basis through a Google sales representative [M].

Illustration of the two pricing bases [I]: a CPM Masthead buy of 5,000,000 impressions at an agreed 10 USD CPM costs 5,000,000 ÷ 1,000 × 10 = 50,000 USD, and the quantity is the impressions. A CPH Masthead buy of 6 reserved hours at an agreed 20,000 USD per hour costs 6 × 20,000 = 120,000 USD, and the quantity is the time; impressions vary with traffic during those hours. Both prices are invented for the example.

| Pricing | Behavior | Availability |
|---|---|---|
| CPM Masthead | Priced per 1,000 impressions [M] | APAC: AU, JP, NZ, IN, KR, TW, TH, ID, VN and PH. EMEA: AT, BE, CH, DE, DK, ES, FI, FR, GB, IE, IT, NL, NO and SE [M]. The pages also say availability covers a growing list across AMER, APAC and EMEA [M] |
| CPH Masthead | 100% share of voice during the reserved hours bought, suited to tentpole events (big one-off events) [M] | Only the US, BR, MX, AU, IN, JP and UK [M] |

How each screen plays the ad [M]:

| Device | Behavior |
|---|---|
| Desktop | The featured video autoplays without sound for up to 30 seconds at the top of the YouTube Home feed; Standard 16:9 layout; up to 2 optional companion videos |
| Mobile | Autoplays without sound for its full duration at the top of the YouTube app or m.youtube.com Home feed; an external call-to-action appears after 5 seconds |
| TV | Immersive layout can optionally include a shelf of 2 to 5 supporting videos; a call-to-action cannot be added on TV screens |

Setup requirements and behavior [M]:

1. Masthead needs both a high-resolution video and an image.
2. Muted inline playback of the video is capped at 30 seconds; focused or immersive playback is not capped.
3. A campaign with a call-to-action (CTA) must include a Final URL web landing page. If you provide an app ID or deep link, you must also include a final URL web landing page. If no CTA is configured, the button shows Watch Now and opens the YouTube app to replay the video.
4. Masthead tries the app first and sends users to a website only when the app route is unavailable.
5. The app ID (also called the TV package name) is required for campaigns that target your app. To drive users to a YouTube channel on Google TV, use com.google.android.youtube.tv as the app ID and your YouTube URL as the deep link. Wrong Google TV app IDs or deep links stop users reaching content and stop conversion measurement. Adding &autoplay=true to a deep link is recommended to start content on open; the app developer controls this.
6. Using the AI label setting does not guarantee legal compliance, so seek legal guidance and meet local obligations.
7. Video view, Video reach and specific Reservation campaigns prompt you to add a business name and logo; with no suggestions you must enter them manually to continue.

Measurement: Masthead supports measurement for both brand and conversion-focused campaigns [M]. It measures view-through and click-through app conversions through Google Play Store app events [M]. Remarketing for Masthead works through YouTube audience lists and YouTube video views [M].

#### Common mistakes

1. Planning on an auction non-skippable buy and expecting YouTube TV delivery. Eligibility is not a guarantee [M].
2. Assuming any 16 to 30 second Connected TV creative will also serve on YouTube TV, where a 30-second ad must be between 29 and 31 seconds [M, I].
3. Changing budget or targeting mid-flight on reserved YouTube TV inventory [M].
4. Leaving the Masthead app ID or deep link wrong, which stops both the route to content and conversion measurement [M].
5. Expecting channel or program targeting on YouTube TV, which is not offered [M].

Sources: F430–F433, F514, F515, F613, F614, F803–F834, F835–F876, F858, F859

### 2.9 Brand Lift and Search Lift

Clicks and views tell you who saw or touched an ad. They do not tell you whether anyone now remembers the brand, prefers it, or went looking for it. Lift measurement fills that gap by comparing people who were exposed to your ads with people who were not. This section covers what the lift tools are, how to set up a study, how the budget and status rules work, and how to read the results.

#### What Brand Lift is and how it works

[**Brand Lift**](14-glossary.md#brand-lift) is a study: a short survey, shown on YouTube, that asks people a question about your brand and then compares the answers of people who saw your ads with the answers of people who did not. Once campaigns are running, the surveys appear on YouTube before a video starts [M]. They go to two groups: people who saw the ads, and people who were eligible to see the ads but were not shown them [M]. The Brand Lift result is the difference in responses between those two groups [M].

Why the design works this way: if you only surveyed people who saw the ad, you could not tell whether they already liked the brand. The second group (the control group) shows what answers look like without the ad, so any gap between the groups can be credited to the ads [I].

The report can show several figures, depending on how many survey responses came in: lifted users, cost per lifted user, absolute Brand Lift, headroom Brand Lift, relative Brand Lift, and the baseline and exposed positive response rates [M]. The baseline rate is the share of the unexposed group that gave the positive answer. The exposed rate is the same share among people who saw the ads. Google's metrics page defines them [M]: absolute lift is the exposed rate minus the baseline rate; relative lift is that difference as a share of the baseline; headroom lift is the difference as a share of the room left above the baseline; cost per lifted user is total campaign cost divided by lifted users, a sample estimate extended to the campaign's reach. Its example: a baseline of 20% and an exposed rate of 40% give an absolute lift of 20%, a headroom lift of 25% and a relative lift of 100%. The page does not print the headroom formula; the one that fits the example is absolute lift divided by 100% minus the baseline, 20 ÷ 80 = 25% [I].

Worked example [I]: suppose 20% of the unexposed group picks your brand as the preferred answer (baseline) and 23% of the exposed group does (exposed). Absolute lift = 23% − 20% = 3 percentage points.

You can create more than one survey, each measuring a different metric shown at a different time [M]. Exposed, baseline and all survey responses become available once the associated campaign begins running [M].

Where it works:

| Item | What the help pages say |
|---|---|
| Campaign types | A Brand Lift study needs a Video, audio or Demand Gen campaign before it can be set up [M]. Brand Lift can be run on YouTube Video campaigns and Demand Gen campaigns [M]. |
| Demand Gen | Prioritize video ads on YouTube, because measurement does not capture results from Gmail or Discover [M]. Demand Gen campaigns added to a study must run on channels that support Brand Lift [M]. |
| Connected TV (CTV, ads on internet-connected television sets) | Surveys on CTV devices turn on automatically with no advertiser action [M]. Google cannot guarantee enough Brand Lift results for CTV-only campaigns [M]. |
| Access | Brand Lift is not available for every Google Ads account, and you must contact your Google account representative to use it [M]. A Google sales representative must allowlist (approve in advance) the account first [M]. |
| Absolute Brand Lift | Not offered to every advertiser [M]. |

Common mistake: planning a study and then discovering the account has not been enabled. Contact the account representative before you plan flights around a study [M].

Sources: F1036, F1037, F1038, F1039, F1040, F1041, F973, F918, F974, F976, F931, F932, F1042, F1043, F963, F892, F1348

#### Search Lift and Conversion Lift

**Search Lift** measures whether people searched more for your brand or product terms after seeing your ads. You choose the search terms; the study then looks at searches for them [I]. The campaign types it works with are YouTube Video campaigns, and Demand Gen campaigns on several YouTube placements, Discover and Gmail [M].

Access and budget:
- Search Lift is not available for every account, and without a Google account representative you cannot use it [M].
- The minimum budget is the sum of the budgets of all active campaigns that measure the brand or product [M]. In the US the Search Lift requirement is $10,000 USD, the same as the US Brand Lift minimum [M].
- The Search Lift minimum equals the minimum needed to measure one Brand Lift question, so anyone eligible for one Brand Lift question is eligible for Search Lift at no extra budget [M].
- Budgets are not additive: measuring Brand Lift and Search Lift together still needs $10,000 USD, not $20,000 USD [M].
- Google recommends at least 1.5 million total impressions across the measured campaigns [M].
- A separate Search Lift page lists the same dollar minimums ($5,000, $10,000 and $15,000 USD for Country A, B and C) as a 28-day figure [M]. See "What is not known" for how this relates to the 10-day Brand Lift windows.
- One campaign cannot be measured against two different products or brands at the same time [M].

Study rules:
- A Search Lift study does not need a Brand Lift survey; it can include either or both, and it can run alone or alongside Brand Lift and/or Conversion Lift [M].
- When Search Lift runs with Brand Lift, the advertised product or brand name is always included as a search term [M].
- A study allows at most 5 search term groups, each with 1–3 relevant search terms [M]. Each group supports up to 10 keywords, but 1–3 are recommended [M]. Another help page recommends 1–5 per group [M]. The pages differ on 3 versus 5; staying at 3 or fewer satisfies both.
- Do not use many terms or too many groups, generic or irrelevant terms, or long sentences and multi-word phrases, because people rarely search for them exactly [M].
- Demand Gen campaigns chosen for Search Lift must run on channels that support Search Lift [M].

How to create one: open Experiments from the Campaigns menu, go to the Lift studies tab, tick Search lift on the Create your lift study page and select Continue [M]. Results are shown only on the lift measurement page, with detail on the Search Lift tab of the study details [M].

**Conversion Lift** (not a brand measure; it measures whether ads caused more conversions) comes in two forms [M]:
- Users-based: relies mostly on opt-in traffic, so measurement gaps can affect results [M]. Results can be broken out by conversion action, conversion category, age, gender and country [M].
- Geography-based: available for Video, Display, Discovery, Demand Gen, Search, Shopping, App and Performance Max campaigns [M]. It splits groups by region, is noisier, and its results cannot be broken down by demographic categories [M].

To measure lift across the full funnel, users-based Conversion Lift can be combined with Brand Lift and Search Lift [M].

Sources: F918, F919, F885, F938, F886, F890, F888, F889, F891, F887, F1199, F1258, F930, F939, F951, F944, F945, F946, F947, F948, F949, F950, F955, F954, F952, F953, F920, F921, F922, F926, F927

#### Setting up a Brand Lift study

Steps:
1. Confirm the account is enabled and has a qualifying Video, audio or Demand Gen campaign [M].
2. Open the Experiments page under the Campaigns menu and go to the Lift studies tab [M]. A second help page describes setup as starting from the Goals icon in the account [M].
3. Name the product or brand. The name should be specific, for example Google Pixel 4 rather than Pixel [M], and it must be the preferred answer in the survey [M].
4. Choose up to 3 metrics to measure [M]. Metrics allow multiple selections by default, except Purchase intent (single-select) and Custom metric (single or multi-select) [M].
5. Under Survey answers, enter your product or brand name plus up to 3 competitor names [M]. Confirm that the product or brand type matches the answer options, and that the final intended action matches the question and the answers [M].
6. Choose the survey language. A survey can be served in only one language [M]. It should match the language of the video or audio ad it measures [M], and the questions and answers must be in the same language as the survey language target [M]. Answer options should use the English alphabet or romanized text, or you should change the survey language to match them [M]. Targeting several languages or "All languages" is not recommended because it can give many viewers a poor experience [M].
7. Under Study settings, choose the study strength: Standard, Lift or Enhanced lift [M].
8. Check the eligibility message (see the budget block below), then submit. Surveys can take up to 48 hours to be approved [M]. An approved survey starts running automatically when its campaigns start running [M].

For a YouTube Reserve campaign (a pre-bought, fixed-price YouTube buy), add the Brand Lift product or brand under Lift Measurement in the campaign's Settings tab; you can accept the quote or hold it for 72 hours [M].

A new study automatically includes the current campaign when it begins [M].

Survey wording rules that cause rejection [M]:
- Misspelled answers can lead Google to reject the survey [M].
- Use only one opt-out answer, such as None of the above [M].
- Random numbers, emoji, letters, symbols and keyboard slams are not allowed [M].
- Answer options must be relevant to the question and make sense; each must be an actual brand or meaningful text [M].

Sources: F973, F975, F937, F977, F982, F1161, F979, F980, F1169, F1170, F934, F1114, F1116, F912, F978, F993, F1115, F1225, F981, F983, F984, F985, F986, F1052, F992, F935, F994, F995, F996, F997

#### Survey policy limits

- Brand Lift studies may not collect personally identifiable information, and surveys may not collect viewer feedback on sensitive topics [M].
- The sensitive list includes adult activities, sexual behavior or orientation, racial or ethnic information, political affiliation, union membership, religion, financial status, health information and status as a child under 13 [M]. Questions on demographics, age or hateful speech are also not allowed at Google's sole discretion [M]. Questions about interest in or participation in adult activities, including adult dating and pornography, are a restricted sensitive topic [M].
- A survey that breaks these rules may be suspended and can no longer be used with campaigns or new surveys [M]. Several or serious violations can lead to suspension of the whole Google Ads account, stopping all its ads [M].
- A reported survey question is removed only if it violates Google's Program Policies [M].

Sources: F987, F988, F989, F1313, F1314, F990, F991, F1044

#### Budget and eligibility rules

A study is only useful if enough people see the ads and answer the survey. The budget rule is how the platform checks that before the study starts.

Minimum Brand Lift budget across 10 days, in USD, by number of survey questions and by country group [M]:

| Questions | Country A | Country B | Country C |
|---|---|---|---|
| 1 | $5,000 | $10,000 | $15,000 |
| 2 | $10,000 | $20,000 | $30,000 |
| 3 | $20,000 | $60,000 | $60,000 |

How the rule works:
- Fewer questions lower the minimum; more questions raise it [M].
- The requirement is calculated in USD and converted to your account currency with exchange rates, refreshed four times a year, in January, April, July and October [M].
- If you target several countries in different groups, the highest group sets the requirement [M]. If no listed country is targeted, the highest group applies [M].
- Eligibility is based on the total campaign budget over a 10-day period, and your combined campaign budgets in that period must meet the requirement [M]. The required amount is what you must spend within 10 days after the study start date; the "Spend before" date is day 10 and is included [M].
- Days outside the study dates do not count toward eligibility [M].
- Actual spend, not only budget, must meet the minimums for results [M]. The Measurement eligibility calculator, by contrast, uses only campaign budgets and study dates, not spend to date [M].
- Campaigns that do not serve, or miss the minimum, can make the study fail [M]. Some Brand Lift countries may not be eligible for YouTube monetization, so campaigns there may not serve [M].
- Meeting the minimum improves the chance of results but does not guarantee them [M].

Daily budget arithmetic:
- With a campaign total budget, the study uses the total divided by the campaign's days as the daily budget; $50 USD over 10 days is $5 USD a day [M].
- For a campaign longer than 10 days, the eligible budget is the daily budget times 10 [M].
- Extending the end date of a campaign total budget can lower the daily budget and make the study ineligible [M].

Worked example [I]: a 1-question study in a Country B market needs $10,000 within 10 days, about $1,000 a day. A $14,000 campaign total budget over 14 days gives $14,000 / 14 = $1,000 a day, and 10 × $1,000 = $10,000, so it just qualifies. Extending the same $14,000 budget to 20 days gives $700 a day, 10 × $700 = $7,000, and the study becomes ineligible.

**Enhanced Lift** (a higher-strength study that collects more responses): requires 3 times the minimum budget for the matching question count in that country [M], and the campaign must run at least 9 to 14 days to collect the extra responses [M]. It improves the chance of detecting lift but does not guarantee positive results [M]. Example [I]: 1 question in Country A is $5,000, so Enhanced Lift is 3 × $5,000 = $15,000.

Statuses and what to do:
- The eligibility message shows whether the study will meet the minimum within 10 days [M]. The calculator refreshes in near real time, and the Lift measurement status column usually updates within a few hours after a change [M].
- Do not adjust budgets until the study reaches 100% of its spend requirement; if it reaches 100% early, you can adjust after that, even on day 2 [M].
- Cutting the budget so the study falls below the threshold pauses it, so it will not collect enough data [M].
- A status can revert unexpectedly to Not Eligible even after an update made it eligible [M].
- If a study was unintentionally ineligible at the start, it is best to start a new one [M]. To restart, stop the current study, then create a new one [M].
- Email notifications go to users with access to the account when a study completes or becomes ineligible; they are not sent to addresses where the performance reporting option is disabled [M].

Sources: F998, F999, F1000, F1001, F1008, F1002, F1003, F1200, F1316, F1011, F1006, F1009, F1010, F1315, F1015, F909, F1016, F1005, F1004, F1022, F1012, F1013, F1017, F1014, F1019, F1020, F1021, F1007, F1048, F1049, F1045, F1046, F1047, F1317, F1318, F1051, F1117, F1033, F1034, F1035

#### Timing, dates and re-measurement

- A Standard Lift study completes within 3 to 14 days, depending on how fast responses arrive [M]. Another page says studies usually collect data for 10 to 14 days [M], and a third that results usually keep coming in for less than 14 days because surveys follow impressions [M]. The pages give these ranges in different words; none gives a single fixed length.
- Google Ads allows up to 10 days for the study's budget eligibility to be met [M].
- A study often ends early once it reaches its target response count, for example about 4,100 responses per lift metric [M].
- A viewer receives at most one survey a day and 3 a week, and can give only one response for a product or brand within 14 days [M].
- Once a study has responses, its start date is locked to the date of the first response [M]. If the campaign start date is in the past it cannot be edited, so a future start date needs a new campaign and study [M].
- A study generally cannot be extended past its set duration. To continue, use a new flight or re-measurement; the existing study must be complete first [M]. Use re-measurement only at key moments, such as new creatives or a major media change [M].

Sources: F1018, F1029, F903, F902, F1030, F1025, F1026, F1027, F1028, F1031, F1032, F1196

#### Reading the results

Thresholds, as the help pages state them [M]:
- Lift results may first be viewed once surveys reach 2,000 responses.
- For high-performing campaigns, lift can be expected to be detectable at about 2,000 responses per lift metric. At the recommended budget minimum, about 4,100 responses per metric. If a campaign shows no lift after 16,800 responses per metric, lift may not be detectable.
- The smaller the absolute lift, the more responses are needed. Detecting a 0.75% absolute lift takes roughly 20,000 to 45,000 responses, which is also the range the page gives for a 1% lift; the page does not explain the match, and a smaller lift should need more responses [I]. The page's table of total responses runs from 1,200 to 2,800 for a lift above 4% to more than 180,000 for a lift below 0.5% [M]. Lift above 2% needs fewer responses before results are reported.

Result labels:
- At 100% study progress, lift is reported only if it is statistically significant and positive; otherwise "No lift detected" is shown [M].
- Between 50% and 100% progress, the same condition applies, but otherwise "Not enough data" is shown [M].
- Wait until the study is complete before using the final report, because results can change during the study [M].

Confidence: Lift results use 80% two-sided confidence intervals, meaning an 80% chance the true lift lies between the lower and upper bounds [M]. This also means a 90% chance the lift is above the lower bound [M]. A passage on the same page says the confidence interval is "usually 90%"; the page does not reconcile the two statements, and reading both as the same one-sided idea is our inference [I]. Results at 50% or higher certainty of lift give valuable, directional insight [M]. Search Lift certainty of lift is 1 minus the p-value and is shown only to accounts that have it; others see only results with more than 90% certainty [M]. The arithmetic behind these figures is on the [lift tests maths page](maths/lift-tests.md).

Worked example [I]: a result shows absolute lift between 1.0% and 5.0% at 80% confidence. There is an 80% chance the true lift is inside that range, a 10% chance it is below 1.0% and a 10% chance it is above 5.0%. So there is a 90% chance it is above 1.0%.

Where to look: Brand Lift data appears in most Google Ads tables such as Campaign, Ad Group and Demographics [M]. For one metric, use the segment icon and choose Brand lift type [M]. Reporting can be broken out by age, gender, video and campaign [M].

Setup choices that weaken results:
- Campaigns targeting audiences who already viewed the ad video currently get no control group [M].
- Studies ideally run at country level; smaller areas work if the viewer population is large enough [M].
- Too many campaigns or video experiment arms in the Lift Measurement Configuration give each fewer impressions [M].
- Avoid running YouTube Video campaigns alongside non-YouTube channels such as TV and other ad platforms, to limit creative contamination [M].

Frequency and flight: Brand Lift can measure the impact frequency has in a campaign [M]. For brand safety, Limited Inventory is the recommended setting for ideal performance [M]. Run for at least 7 days; flights of 2 to 4 weeks work best [M].

Sources: F900, F897, F898, F899, F908, F907, F904, F905, F906, F901, F913, F914, F915, F1023, F1024, F925, F910, F911, F1094, F1157, F916, F917, F1226, F1349, F1350, F915, F907, F1351

#### Platform case studies

Two platform-published case studies describe lift measurement. They are the platform's own marketing material, so read the figures as claims, not audited results.
- Arla Foods ran a series of A/B experiments with connected Brand Lift studies, covering several campaigns and markets, including Arla brands in Denmark and Norway and Starbucks Chilled Coffee in several markets [M]. In other Arla tests, ad recall figures were 2 to 4 times higher than the agency's earlier benchmarks [M]. The article also quotes a third-party figure that 47% of YouTube Shorts users are not on TikTok [M].
- The Ounass case study says over half of Saudi viewers searched for Ounass by name after seeing its ads [M].

Sources: F882, F883, F1198, F1073, F884

### 2.10 Third-party measurement and video experiments

#### Third-party measurement

**Third-party measurement** means a vendor outside Google (for viewability, brand safety, brand lift, reach or conversion attribution) measures the same ads independently. Rules, as of December 2026 unless dated:

- Third-party measurement for YouTube ads is available only through Ads Data Hub [M]. The same is stated for skippable in-stream ads [M].
- Google does not accept third-party tracking pixels for YouTube measurement or for YouTube inventory in Demand Gen campaigns [M].
- To use a vendor for video ads, you must enable measurement within the buying door (the Google Ads or DV360 buying interface); not doing so can disrupt measurement [M]. Advertisers must self-enable it in both DV360 and Google Ads [M].
- In account settings, select the measurement type and the vendor when adding a vendor [M]. Before enabling a type (viewability, brand safety, brand lift, reach or conversion attribution) you need the vendor client ID for it [M]. An account allows only one vendor-measurement-VCID combination [M].
- Each new campaign must have its measurement type and vendor selected, unless on-by-default enablement is set up; for on-by-default partners the client ID settings fill in at creation and can be removed [M].
- A vendor reporting ID is required for all reach and brand lift measurement on all campaigns, unless the vendor instructs otherwise. If a partner needs one, enter it in the reporting field of the campaign or line item settings [M].
- In Google Ads Editor, checking a box shares that row's selected campaign data with the vendor [M].
- YouTube Reserve campaigns bought in Google Ads follow the same process [M].
- The MOAT vendor was deprecated on September 30, 2024 [M].
- Click tracker certification: Google limits applications to one quarter per year. For 2023, applications were accepted until December 1, 2023 and not processed after. From 2024 on, applications open once a year, from September 1 until November 30 [M]. As of December 5, 2026 that window has closed for the year [I].
- Cookie phase-out: help pages say billable metrics for clicks, engaged views and views are not affected by the planned third-party cookie phase-out; conversion-based billable metrics will be supported through the Privacy Sandbox Attribution Reporting API; brand safety measures after the phase-out include content type, digital content labels, sensitive content and 3-tier exclusions [M].

Sources: F1093, F1111, F1121, F1122, F1123, F1125, F1126, F1061, F1062, F1063, F1060, F1064, F1059, F1058, F1338, F1127, F1124, F1228, F1229, F1230, F1231, F1102, F1103, F1101

#### Digital Video plus Traditional TV reports

These reports add licensed third-party TV data to Google Ads video data, for a combined view of digital video and TV [M].
- They are always post-campaign reports using historical data [M], available only in countries where TV data is licensed, and access may be restricted by license terms [M].
- The two data sets are not linked, so you must match the TV campaigns yourself [M]. Choose the TV campaign from your knowledge of the digital campaign, brand and category [M]. TV campaigns are not pre-populated [M]. A brand may be listed under a different name in the TV provider's taxonomy, so search alternate names [M].
- TV campaigns can be chosen only from the past 1.5 years of history [M]. The flighting chart of estimated TV spend helps selection, and the spend shown is an estimate used as context, not an exact figure [M].
- A campaign may be missing because TV data arrives at set intervals. Example: if data is available up to March 19, 2023, a campaign running March 20 to 31 may not appear on April 14 [M]. In some countries panel data comes only in fixed time increments, so date ranges cannot be chosen freely [M].
- TV data covers only traditional linear TV; CTV extensions, AVOD and BVOD are not included [M].
- To include Video campaigns in other accounts, change scope to a Manager Account (MCC) that covers them [M].
- One Rating Point equals 1% of the potential audience [M]. Example [I]: a campaign that reaches 12% of a 5,000,000-person potential audience earned 12 rating points, about 600,000 people.

Sources: F1097, F1098, F1099, F1100, F928, F1251, F929, F1057, F1252, F1255, F1253, F1254, F1256, F1159, F1174, F1342

#### Video experiments

A video experiment tests one change by splitting traffic between campaigns that differ in that change.

Types [M]:
- Basic A/B test: the control campaign is duplicated to make the treatment campaign. Apart from creatives, changes to the control's settings, such as budget and flight dates, are copied to the treatment during the experiment.
- Custom video experiment: needs one control campaign, and all campaigns must exist before setup. It starts with 2 arms and can have up to 10 arms, including the control. Test one variable at a time.
- Controlled experiments elsewhere in Google Ads split an eligible audience into two groups, by users or by geography. Find them under Experiments in the Campaigns menu, on the Experiments tab.

Running one:
1. Write a hypothesis tied to the campaign goal [M].
2. Create the experiment; warning boxes during setup flag issues to resolve before saving [M].
3. If Brand Lift is chosen, create a Brand Lift study in the control campaign before the experiment starts [M]. Brand Lift in an experiment requires a Google account representative [M].
4. Traffic divides evenly between campaigns; most two-arm experiments use 50% per arm [M].
5. Read directional results from as early as 70% confidence while it runs; waiting for 80% confidence is still directional. Conclusive results arrive at completion, at 95% confidence [M].
6. End the experiment manually; it does not end on its own [M]. End it before changing the campaigns [M]. Ending restores the previous traffic distribution [M].
7. When ending an A/B test, the first option replaces the control's assets with the treatment's; the second ends the experiment without applying them [M].

Too many arms or campaigns in the lift configuration gives each fewer impressions [M].

Sources: F1076, F1077, F1084, F1085, F1086, F1087, F1105, F1106, F1083, F1075, F894, F893, F1079, F1088, F1089, F895, F1090, F1091, F1078, F1080, F1081, F1202, F1082, F1094

#### Video enhancements

Video enhancements use Google AI to create extra 9:16 vertical versions of your video [M]. They are on by default for new campaigns and can be unticked [M].

Sources: F1092, F1095

### 2.11 Ad sequencing

**Ad sequencing** shows one viewer a planned series of ads in order, so each ad builds on the last (for example introduce, then explain, then prompt action) [I]. In Google Ads this is the Video ad sequence campaign subtype.

#### How a sequence is built

- Before building, link your YouTube account to Google Ads and use videos from your channel; a step cannot be created until a channel is linked [M].
- An automatic sequence lets Google Ads optimize the video order; a custom sequence lets you control it [M].
- A viewer moves to the next step based on impressions, views or skips, depending on step settings [M]. The Sequence path column shows each step, the interaction needed to move on, and the step's ad [M], and shows where each step sits in the ad groups view [M].
- Sequencing supports 2 to 5 steps for frequency building [M]. It supports only one ad format, and formats cannot be mixed [M].
- Google Ads offers 4 templates; the Engage and differentiate template uses 4 short video ads [M]. Templates appear only during setup, not in reporting or editing [M].

Worked example [I]: a 3-step custom sequence. Step 1, a short intro video, advances the viewer after 1 impression. Step 2 advances after a view. Step 3 is the call-to-action video. Whether a skip counts as progress depends on the step settings.

#### Targeting, bidding and reporting rules

- Sequences run only on YouTube and allow Audience and Demographic targeting [M]. Keywords, topics and placements cannot be targeted (they can be excluded at campaign level) [M]. Audience and Demographic targeting and exclusions can only be set at campaign level [M].
- Target CPM (a bid per thousand impressions) is the recommended bidding strategy, optimizing bids to show the whole sequence [M]. It is available only for Video reach or Video ad sequence campaigns [M].
- Traffic estimates are not available for sequences [M].
- A help page lists YouTube reach, views and engagements as the only supported objective, within the Video ad sequence subtype [M].
- The frequency cap can be edited after saving, but Google does not recommend it [M].
- A viewer must have at least one impression from the sequence before an outside impression counts toward sequence metrics [M]. A video ad seen in another campaign counts only if its targeting is the same in both campaigns [M].

#### Editing a running sequence

To edit: Settings, Additional settings, Sequence steps, Edit sequence steps [M]. Avoid it. Changing a running sequence can make some users unable to find it while others repeat it [M]. Changing a video causes eligibility, lift measurement and reporting issues, interrupts lift measurement and may make lift metrics inaccurate [M]. Removing an ad from a step, or unlinking its channel, means people likely will not progress past that step [M]. Bulk edits cannot copy, paste or delete a sequence ad group [M].

Common mistakes: mixing formats, adding keyword targeting, editing mid-flight, and starting a Brand Lift study on a sequence that will change.

Sources: F1144, F1145, F1146, F1141, F1142, F1151, F1153, F1152, F1140, F1053, F1139, F1136, F1132, F1137, F1138, F1135, F1130, F1134, F1129, F1133, F1131, F1143, F1150, F1147, F1054, F1055, F1149, F1148

### 2.12 Creator Partnerships

Within the material available, the only guidance on creator-made content is one best practice from the Arla case study: make Shorts content fast-paced, vertical and organic-looking, as if a creator had made it [M]. The help pages in hand do not describe a Creator Partnerships product, its setup or its measurement. See "What is not known".

Sources: F1155

### 2.13 YouTube Insights

These are the reporting and insight tools the help pages describe for video campaigns.

#### Brand Report

Brand Report is found under the Insights and reports menu [M]. Limits [M]:
- It shows data only for campaigns with more than 10,000 impressions.
- It does not support Search, Shopping or Performance Max campaigns.
- Data is available only per single account, not across multiple accounts or MCCs.
- Personally identifiable information is never used in direct reach measurement.

#### Earned actions and remarketing

- An earned action counts when someone who viewed your ad acts on a linked channel within 7 days of the first view [M]. If personalized ads are off on a linked YouTube channel, earned action reporting is not available [M].
- Linking your Google account lets you create remarketing lists from viewer interactions with your videos [M].
- Give YouTube Analytics at least 72 hours to update before comparing recent data [M].

#### Watch time and ad destination

- Watch time data appears only after an ad reaches a minimum number of measured impressions; otherwise the report shows a dash. Segment rows may not add up to the campaign total, because the minimum applies per segment [M].
- The Ad destination segment on the Campaigns page compares performance across its sub-segments [M]. It helps compare how users from different channels convert, to inform budget allocation, and compare web and app performance [M]. Destination "Unknown" covers miscellaneous clicks and traffic that cannot be attributed due to incorrect app measurement configuration [M].
- Impression share and click share columns show 0.0999 or empty when the true value is below 10%; lost impression share columns show 0.9001 when above 90% [M].

#### Competitor insights

Peerset competitor insights need a group of at least 5 similar advertisers, otherwise they do not appear [M].

#### Targeting restriction worth knowing

Specific YouTube TV channels cannot be targeted, but topic targeting is available for auction campaigns [M].

Sources: F1166, F966, F967, F968, F969, F1164, F1165, F1167, F964, F1297, F1298, F1266, F1162, F1163, F960, F1215, F1216, F1172, F1160

### 2.14 Optimization tips

#### Lift-aware optimization

- Meet the budget and flight rules before launch (section 2.9) and do not change budgets until the study reaches 100% [M].
- Allow about 1 week for the system to learn before judging performance [M].
- Wait 24 hours after launching an automated bid campaign before big audience or budget changes [M].

#### Reach and frequency optimization for groups

- Group-level reach and frequency optimization applies only to YouTube inventory [M]. Tick Optimize your campaign for reach and frequency to turn it on [M].
- Use newly created campaigns when adding to an optimized group, for clearest measurement from the start [M].
- Demand Gen campaigns in a group still prioritize conversions, while their reach and frequency data help the group [M].
- Allocate at least 50% of the group budget to optimizable tCPM campaigns [M].
- Use broader audience targeting such as demographic or affinity rather than restrictive contextual targeting [M].

#### Bidding

- Automated bid is a beta feature for eligible accounts, the default mode with no bid set, supporting YouTube, Google video partners and Google TV, with daily and total budgets [M]. Google recommends leaving the default [M]. Unticking Set a target in ad group settings returns the ad group to it [M].
- Bid recommendations during setup may be incorrect for Shorts-only Video view campaigns [M].
- A bid too low can stop a campaign performing and spending its full budget [M].

#### Creative and targeting

- Provide a 40-character headline and 90-character description in setup to optimize Shorts CTA results [M]. For action-oriented ads, use 10 to 30 second vertical videos [M].
- Custom Search Term segments and Infinite Taxonomy are not recommended for Shorts-only campaigns because they restrict serving [M].
- Restricting targeting raises auction competition [M]; to widen narrow targeting, remove Google audiences including custom affinity and custom intent [M].
- Rotate two or three ads in and out to avoid ad fatigue [M].

#### Automated rules

Automated rules can change ad status, budgets and bids automatically [M].
- Set minimum and maximum limits on bids and budgets [M]. Preview before saving [M]. Run once before scheduling recurring [M]. Do not schedule multiple rules on the same data at the same time [M].
- Use a long enough timeframe or an extra condition such as impressions greater than X [M].
- A rule runs within about 2 hours after its trigger; a rule scheduled for 9 a.m. may run between 9 a.m. and 11 a.m. [M].
- Changes appear in Change History [M]. Only the most recent changes by each rule can be undone, an undo cannot be redone, and removing a rule cannot be reversed [M].
- A rule that lowers bids when CTR is low can push the ad down and lower CTR further [M].

#### Re-measurement

Use it only at key moments, such as new creatives or a major media change [M].

Sources: F1046, F1271, F1192, F1182, F1183, F1184, F1185, F1269, F1270, F1186, F1187, F1188, F1189, F1190, F1191, F1175, F1209, F958, F1264, F959, F1291, F1341, F1288, F1176, F1177, F1178, F1179, F1180, F1265, F1181, F1193, F1279, F1195, F1281, F1283, F1194, F1104, F1196

## 3. Practitioner evidence

#### Awareness, CTV and spend patterns (2.1)
The practitioner evidence in this block comes from one vendor, Strike Social, which reports on its own managed campaigns. It is account data and opinion, not platform rules.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Strike Social (vendor), Q2 2025 report | Advises focusing living-room CTV ads mainly on awareness or consideration campaigns [P] | Opinion; connected TV | Official pages say 30-second CTV non-skippable ads exist and are horizontal-only; none says which goal CTV should serve [M] |
| Strike Social (vendor), data for 1 Jan to 30 Jun 2025 | Video ads of 16 to 30 seconds took 56.8% of spend and 61.7% of impressions [P] | US accounts using in-stream skippable data | No official page found gives such shares; the official length guidance is 15 to 20 seconds for awareness [M] |
Sources: F140, F163, F164, F178

#### Cost benchmarks and creative advice by format (2.2)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Strike Social (vendor), Q2 2024 vs Q2 2025 | Bumper CPM was 7% lower in Q2 2025 than in Q2 2024 [P]. Within Q2 2025, bumper CPM dipped 12% in April versus March, then rose 8% from April to June [P] | Mainly US campaigns aimed at people 18 and above; aggregated across verticals and objectives | No official page publishes CPM benchmarks; bumper length matches official rules [M] |
| Strike Social (vendor), Q2 2025 | Non-skippable in-stream CPM was about 30% lower year over year but 19% higher than Q1 2025 [P]; stayed within roughly -2% to +5% April to June [P] | US non-skippable in-stream campaigns | Non-skippable is billed per impression on Target CPM [M] |
| Strike Social (vendor), Q2 2025 | Observed that Demand Gen campaigns allowed to optimize across surfaces gave cheaper clicks but less steady click-through rate, while YouTube-only or Shorts-only campaigns had larger CTR swings [P] | US; after the late Q1 2025 Demand Gen update | Official pages say per-asset format anchoring exists only in Demand Gen [M] |
| Strike Social (vendor), Q2 2025 | Recommends separate segments and separate Target CPM goals for each non-skippable video length [P] | Opinion; US | Official pages allow mixes of 6-, 15- and 30-second ads in one campaign [M] |
| Strike Social (vendor), Q2 2025 and Q3 2025 playbook | Recommends branding in the first 2 seconds and a narrative shift around 5 seconds [P]; a later playbook says a hook within 3 seconds, and visual resets about 10 and 20 seconds [P] | Opinion; skippable ads | The official skip point is 5 seconds [M]; the two vendor reports differ (2 versus 3 seconds) |
Sources: F228, F336, F337, F338, F339, F340, F341, F342, F343, F344, F345, F101, F189, F293

#### Reach outcomes (2.3)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Strike Social (vendor), case study (period and region not stated) | A national digestive care brand's Video Reach campaign produced over 33 million impressions, 17 million unique users and a 68% view-through rate, with 64% of impressions seen by high-intent e-commerce shoppers [P] | One case study | Impressions / reach = 33 / 17, about 1.9 average frequency [I]; official pages do not define "view-through rate" or "high-intent" |
| Strike Social (vendor), Q2 2025 | Suggests 30-second ads for premium high-attention CTV moments and 15-second ads as efficient reach [P] | Opinion | Official pages: 30-second ads show only on CTV [M] |
Sources: F185, F412, F413, F414

#### Bidding for reach and views: cost benchmarks
The practitioner evidence in this part comes mostly from one vendor report (Strike Social, a company that sells media-buying services) covering US accounts in the first half of 2025. It gives direction and rough size for cost per view and view rate, not prices you can plan on, and the platform publishes no CPM or CPV price levels to compare against.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Strike Social vendor report, Q2 2025 | Video View Campaign cost per view improved 47% quarter over quarter and 64% versus Q2 2024 | US Video View Campaigns, account data | No official page publishes benchmarks. The official page says the CPV bid is an average and individual views may cost more or less |
| Strike Social, April 2025 | Skippable view costs were lowest in April 2025, 3% below the Q2 2025 average cost per view | US in-stream skippable campaigns | Consistent with the official view that auction prices move over time; not an official claim |
| Strike Social, Q2 2025 | Connected TV cost per view was 5.6% below the overall average and its view rate 3.2 points higher | US accounts using in-stream skippable data, flight 1 January to 30 June 2025 | No official counterpart. The official counting rule for TV co-viewing differs from phones and computers, which may affect comparisons |
| Strike Social, Q2 2025 | Mobile cost per view was 12% above average and view rate 9.6 points below average | Same sample | No official counterpart |
| Strike Social, Q2 2025 | Ads of 16 to 30 seconds had a cost per view 10.7% under average and a view rate 2.3 points higher; they were 52% of assets but produced 63.6% of views | Same sample | Official in-stream view counting is at 30 seconds or the full ad if shorter, so a 16 to 30 second ad can reach the billing threshold by being played in full. This is an inference, not stated by the source [I] |
| Strike Social, Q2 2025 | Demand Gen cost per click fell 8% quarter over quarter with a 1.80% click-through rate; click-through rate peaked in June at 2.24% | US Demand Gen campaigns | Different campaign type, bought on clicks; not a reach metric |

Sources: F497–F501, F562, F563, F566

#### View counting and view rate
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Strike Social, Q2 2025 report | Skippable CPV campaigns had a 12% cost-efficiency gain year over year and a 74.0% view rate; cost rose 7% quarter over quarter while view rate rose from 56% in Q1 to 74.0% in Q2 | US in-stream skippable campaigns; the report's section label says Q1 2025 while its text says Q2 2025 | The official pages call about 10-15% TrueView view rate average for in-stream ads. The two numbers are far apart and the report does not say how it defines view rate, so they should not be compared directly |
| Strike Social report, as describing the platform | Ad views in Video View Campaigns still require about 10 seconds watched, or the full ad if shorter | Video View Campaigns | Partly right. The official pages say 10 seconds applies to in-feed and Shorts autoplay, while in-stream ads count at 30 seconds (or the full ad if shorter) or an interaction |
| Strike Social report | In-feed autoplay that reaches about 10 seconds counts as a view | In-feed placement | Matches the official rule |
| Strike Social report, change dated 31 March 2025 | Shorts began counting a (public) view on start or replay with no minimum watch time | Organic Shorts view counts | Not an ad-billing rule. The official page says recent changes to organic Shorts view counts do not affect Shorts ads remarketing, which still needs 10 seconds |
| Strike Social report, mid-June 2025 | Repeats a YouTube statement that Shorts averages over 200 billion daily views | Report context, Q2 2025 | No official page in this set gives this figure |

Sources: F428, F527, F558–F561, F564, F565

#### Frequency
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Strike Social, Q3 2025 playbook (opinion) | Recommends auditing Demand Gen channel controls per ad group and splitting them by surface family | Demand Gen campaigns | No official page here covers it. Frequency capping is not supported in Demand Gen campaigns according to the help pages, so surface controls are the main lever [I] |

Sources: F649, F681

#### YouTube TV and premium placements
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Strike Social, June 2025 | Limited testing brought 30-second non-skippable ads into standard auctions beyond reservation | Limited test, not a general rollout | The official page says a 30-second non-skippable ad on YouTube TV can run by reservation or through the auction |
| Strike Social, Q2 2025 | Connected TV received 74.7% of spend and 75.8% of impressions | US accounts using in-stream skippable data, 1 January to 30 June 2025 (the source's date text is garbled) | No official counterpart; this is vendor account data and may not match other advertisers |

Sources: F825, F880, F881

#### Optimization tips (connected TV action)
One vendor report offers an observation on connected TV and a share-of-spend figure.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Strike Social (vendor, Q2 2025 report) | Moving from a CTV screen to a mobile device to act on an ad, even with QR codes, is still not seamless [P]. | Opinion, not a measurement | No help page in hand discusses this friction; the TV ad flow does use QR code or deep-link routes |
| Same report, Q2 2025 | Mobile took 17.9% of spend and 18.3% of impressions [P]. | US accounts using instream skippable data, January 1 to June 30, 2025 | No official figure covers this |

Sources: F1346, F1347

## 4. Field hypotheses (untested)

#### Statements from AI assistants to check against the product (2.1 to 2.3)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google's AI assistant in the Ads interface [A] | Bidding and delivery goals can be adjusted in campaign settings | Open an existing campaign, then Settings | Consistent with official pages on changing bidding |
| Same assistant [A] | Brand Lift measures ad recall, awareness, consideration, favorability and purchase intent | Check the metric list in a Brand Lift study | Consistent; the official list also includes association [M] |
| Same assistant [A] | Efficient reach combines 6-second bumpers with skippable in-stream, in-feed and Shorts and bids on Target CPM | Create an Efficient reach campaign and read the bidding and formats screens | Official pages agree on formats and the Target CPM link [M]; "6-second bumper" is partly stated |
| Same assistant [A] | Non-skippable in-stream reach ads run 15 or 30 seconds and bid on Target CPM | Check the length options in a Non-skippable reach campaign | Official pages say 15 seconds or less in general and 30 seconds on connected TV only; the 30-second claim is true only for CTV [M] |
| Same assistant [A] | Target frequency is available within Video reach campaigns and aims for an average number of impressions per user | Create the subtype and read the frequency setting | Consistent with official pages [M] |
Sources: F161, F162, F334, F335, F411

#### Creator-video claims (2.1 and 2.2)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "How To Create A Target Frequency Campaign In Google Ads!", as summarized by an AI notebook tool [S] | Target frequency campaigns are set up under the Awareness and consideration goal using video reach | Walk through setup and note the goal name | The goal was renamed YouTube reach, views, and engagements for new campaigns [M] |
| Same video [S] | Target frequency formats include skippable in-stream, bumper or non-skippable ads | Check the format options in the new campaign | Consistent; multi-format versions add in-feed and Shorts [M] |
Sources: F4, F165, F171, F197, F346

#### Target frequency and frequency caps (creator videos, [S])
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Nexa PPC Agency video "YouTube Target Frequency Ads Explained - Google Ads Course 2025" [S] | Target frequency campaigns use the Target CPM bidding strategy, which pays per 1,000 impressions | Open a draft Target frequency campaign and read the bid strategy section | Partly supported; the official page asks you to check the built-in bid suggestion, and the Target CPM description is consistent with it |
| Same video [S] | The weekly target ranges from 2 to 7 per user and the monthly target goes up to 12 | Open the target drop-down in a draft campaign | Matches the Target frequency page; the Reach Planner pages give narrower ranges (see Unknown) |
| Same video [S] | Target frequency campaigns run exclusively on YouTube, with Google TV and YouTube partner networks disabled; another source claims they serve on Google video partners | Check the Networks setting in a draft campaign | The Target frequency help page says it does not work for Google Video Partners, which supports the video |
| Creator video "How To Create A Target Frequency Campaign In Google Ads!" [S] | A weekly target can be set, for example 4 times per week per user | Set a target of 4 in a draft | Consistent with the 2-7 weekly range on the Target frequency page |
| Creator video "Google Ads Frequency Capping in 2025" [S] | Frequency capping is available only for display and video campaign types | Look for the cap setting in other campaign types | Matches; Demand Gen is documented as not supporting caps |
| Same video [S] | Display caps must be set after campaign creation, at ad, ad group or campaign level; they count only viewable impressions; they use third-party cookies, or approximate from first-party cookies and account averages when those are unavailable | Create a Display campaign and look for the setting afterward | Matches the official page, which states that third-party cookies are used by default and that first-party cookies are used to approximate impressions when they are not available [M] ([source](https://support.google.com/google-ads/answer/117579?hl=en)); the account-averages detail is not stated in the facts seen |
| Same video [S] | Video frequency caps can only be set at campaign level, for impressions or views, and both can be set together | Set both in a draft campaign | Matches the official pages |
| Same video [S] | For in-stream, a view for capping needs 30 seconds or the full ad; skips count only as impressions | Compare a capped campaign's skips against its views in reporting | Partly supported; the official page says cap is based on impressions, views or both, but does not state this counting detail |
| Same video [S] | Frequency distribution metrics for video campaigns need a date range of 31 days or less | Set a longer range in the table and see whether the columns disappear | Matches the official page |

Sources: F502, F567, F682–F692

#### Target CPV, Demand Gen bidding and target frequency (AI-assistant answers, [A])
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google AI advisor answer (date not given) [A] | Target CPV means you pay only when a viewer watches at least 30 seconds (or the full length if shorter) or interacts with an ad element | Check billing rules in a Video views campaign against an invoice | Matches the official pages |
| Same source [A] | Demand Gen campaigns support Maximize Clicks, Target CPC, Target CPA, Target ROAS or CPM bidding | Open Bid strategy in a draft Demand Gen campaign | Not stated in the pages used here; verify in the product |
| Same source [A] | With target frequency, Smart Bidding on Target CPM serves follow-up impressions to users who saw the first ad until the target is reached | Compare the frequency distribution of a Target frequency campaign to a standard reach campaign | Partly supported; the official page says users become eligible for the remaining impressions after the first |
| Same source [A] | A target frequency goal can be set from 2 to 7 per week or 4 to 12 per month | Open the target drop-down | Matches the Target frequency page and not the Reach Planner pages |

Sources: F493–F495, F680

#### Lift measurement and sequencing (video claims)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google Ads Custom Columns video, via NotebookLM account data | Brand Lift metrics in custom columns are only available after an official Brand Lift study has run [S]. | Build a custom column in an account with no study; then in one with a completed study | No help page in hand says this |
| Frequency capping video (2026 guide), as relayed by NotebookLM | Sequence exposure is evaluated by adding impressions from the "all video ad sequence performance metrics" category [S]. | Compare the sum against sequence-level reporting | Related to the rule that an outside impression counts only after one sequence impression |

Sources: F1072, F1154

#### Brand Lift (AI assistant answers)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google advisor assistant (GA028) | Brand Lift typically needs an assigned account representative to enable study management [A]. | Ask the account team | Matches the help pages |
| Same | Supported on Video, audio and Demand Gen campaigns; for Demand Gen prioritize YouTube video assets because surveys run only on YouTube [A]. | Create a Demand Gen study | Matches |
| Same | Up to three survey questions; each extra raises the budget requirement [A]. | Compare eligibility messages at 1, 2, 3 questions | Matches |
| Same | Eligibility is based on combined spend of all measuring campaigns over a 10-day window; Enhanced Lift needs three times the standard spend [A]. | Check calculator | The help pages describe budgets for eligibility and spend for results |
| Same | 10-day minimums: Tier A $5,000, $10,000, $20,000; Tier B $10,000, $20,000, $60,000; Tier C $15,000, $30,000, $60,000 for 1, 2, 3 questions [A]. | Compare to eligibility message | Same figures as the help-page table |
| Same | Experiment configurations can be monitored on the insights page under Experiments [A]. | Open the insights page in an experiment | No help page in hand states this |

Sources: F1065, F1066, F1067, F1068, F1069, F1070, F1071, F1343, F1344, F1345, F1128

## 5. What is not known

- No help page found gives a full list of every Google Ads objective in one place or says when each renaming took place beyond "new campaigns".
- Pages disagree on where Shorts ads can be bought (Video view versus Video reach with Efficient reach); a platform page states that YouTube Shorts ads are only available for Video reach campaigns with the Efficient reach goal [M] ([source](https://support.google.com/google-ads/answer/16042150?hl=en)). Pages still disagree on the Shorts playback limit (first 60 seconds versus 3 minutes then loop) and on whether horizontal video serves on Shorts. The page titles are not available to name here.
- A platform page on Efficient reach states that bumpers can be any length of 6 seconds or less [M] ([source](https://support.google.com/google-ads/answer/10581234?hl=en)); pages still disagree on whether the length is 5 to 6 seconds, and on whether bumpers can add conversions without a click.
- The exact day of the March 2027 automatic upgrade of non-skippable Video reach campaigns is not stated.
- The sound-in-Shorts figure (over 20% more conversions) is Google's own and has no independent check.
- No platform page found gives typical CPM or CPV values; only one vendor's trends exist.
- Whether the Strike Social figures hold outside the US or in later quarters is unknown.
- Target frequency ranges: the Target frequency help page says weekly 2-7 and monthly 4-12, and the Reach Planner help pages say weekly 2-4 and monthly 4-8. No page explains the difference. Confirm the range in the campaign you are building.
- Where the Target CPV bid is set: one help page says the target CPV bid applies at campaign level; a platform page states that for a manual target you tick the Set a target checkbox in the ad group Bid section and enter the target amount [M] ([source](https://support.google.com/google-ads/answer/18050227?hl=en)). No page reconciles the two.
- Bid strategy of ad sequence campaigns: one help page says ad sequence campaigns set bids on Target CPM, another says Get views and ad sequence campaigns use Maximum CPV, and a third says tCPM in sequences optimizes for sequence completions. The Maximum CPV wording may reflect older campaign names, but no page says so.
- Frequency cap counting across campaigns that share a video: one help page says only the other campaigns' in-stream and bumper impressions or views count, another says impressions and views from other Video campaigns with the same videos count.
- Frequency cap identity: one help page says YouTube frequency caps use cookies, another says caps use Publisher-Provided IDs, Exchange-Provided IDs or advertising identifiers when cookies are unavailable.
- No platform page found publishes typical CPM or CPV price levels, or benchmark frequencies by vertical. The weekly frequency of 3 is said to rest on Google research that is not published in these pages.
- The method behind Reach Planner forecasts, and the vertical benchmark used for frequency suggestions, are not described beyond the inputs listed above.
- The vendor report's 74.0% view rate cannot be reconciled with the platform's 10-15% average, because the vendor's definition is not given.
- Reach Planner country lists: a platform page lists the supported Americas countries as Argentina, Brazil, Canada, Chile, Colombia, Costa Rica, Dominican Republic, Ecuador, Guatemala, Honduras, Mexico, Nicaragua, Panama, Peru, Puerto Rico, the United States and Venezuela [M] ([source](https://support.google.com/google-ads/answer/9427120?hl=en)). The lists for EMEA and Asia-Pacific are not available here. Masthead availability in the AMER region is described only as a growing list.
- Masthead and YouTube TV prices, minimum commitments and lead times beyond the review times above are not published on the pages used.
- Whether the June 2025 limited test of 30-second non-skippable ads in auctions became general rollout is not stated; the official page only says both reservation and auction are possible.
- Cross-Media Reach depends on TV data licensing that varies by country; no page found lists which countries give unlimited access and which require allowlisting.
- Which countries fall into Country A, B and C for Brand Lift budgets; the help pages in hand give the dollar tiers but not the lists.
- Platform pages state that the Search Lift budget minimum equals the minimum needed to measure one Brand Lift question, and that in the US this is $10,000 USD for both [M] ([source](https://support.google.com/google-ads/answer/14716878?hl=en)). How the 28-day dollar minimums relate to the 10-day Brand Lift windows is still not stated.
- The help pages disagree in wording on study length (3 to 14 days, 10 to 14 days, under 14 days). On Search Lift terms per group, platform pages state a maximum of 5 search term groups, each with 1 to 3 search terms [M] ([source](https://support.google.com/google-ads/answer/14716878?hl=en)); the 1 to 5 wording is not confirmed.
- Formulas for lifted users, cost per lifted user, headroom and relative lift are not given. The study-strength option named "Lift" is not described separately from Standard.
- No page found describes Creator Partnerships: what it is, how to set it up, or how to measure it.
- Whether the third-party cookie phase-out changes have taken effect as of December 2026; help pages say "planned".
- Click tracker certification dates for 2025 and 2026 are not stated, beyond the annual September 1 to November 30 pattern from 2024.
- The context of the One Rating Point definition (which report or planner) is not given.

## 6. Check yourself

1. A campaign delivers 500,000 impressions to 200,000 different people. What is the average frequency, and what does it tell you if reach stops growing while frequency keeps rising?
   **Answer:** Average frequency is impressions ÷ unique reach, so 500,000 ÷ 200,000 = 2.5. If reach is flat while frequency rises, the budget is being spent repeating the ad to people who already saw it, not extending to new people.

2. You buy skippable in-stream ads on cost-per-view bidding. 100,000 people see the ad; 80,000 skip at 5 seconds and 20,000 watch past 30 seconds. How many views are billed, and why?
   **Answer:** 20,000. A skippable in-stream view counts at 30 seconds (or the full ad if shorter) or an interaction, and the ad is billed only when the viewer chooses to watch. The 80,000 skips are not billed as views.

3. Why can the same ad show different "view" numbers in Google Ads, on the YouTube watch page and in YouTube Analytics, and which one settles a billing dispute?
   **Answer:** They are different counts with different rules and clocks. Google Ads counts billed views by format rules; the public count is not used to bill you; earned and organic views count after 10 seconds. Billing invoices are the source of truth.

4. A buyer sets a weekly frequency cap of 3 on a Video campaign that uses in-stream, in-feed and Shorts. Is that person guaranteed to see no more than 3 impressions a week? Explain.
   **Answer:** No. One help page says in-feed, in-stream and bumper ads all count toward the cap, but another says that in the auction the stop at the cap applies only to in-stream and bumper ads, and neither mentions Shorts. Caps also apply to an identifier, so one person on several devices can look like several users.

5. When would you use Target frequency instead of a frequency cap?
   **Answer:** A cap sets a maximum; Target frequency sets how many times you want each person in the audience to see the ad, per week or month, and the system bids to get them there. Use it when repeat exposure is the goal. It needs a new campaign, a single ad group, no shared budget and a high enough bid.

6. Why should you not judge an ad sequence campaign on Target CPM as if it were a plain reach campaign?
   **Answer:** In ad sequence campaigns Target CPM optimizes for sequence completions, not unique reach, so the default behavior differs from a standard reach campaign.

7. A Reach Planner forecast shows 25% on-target reach. Can you promise the client that 25% of the market will see the ad? What else should you check?
   **Answer:** No. Forecasts are estimates and do not guarantee performance, and on-target reach is not the same as total unique reach. Check the plan's date range (up to 92 days), that it assumes one ad group and one format per campaign, and that the population shown is only the denominator for percentages.

8. A client wants guaranteed placement on YouTube TV. Which buying route fits, and what stays out of your control?
   **Answer:** Reservation. Auction non-skippable campaigns may be eligible but are not guaranteed to serve. You cannot target specific YouTube TV channels, target ad pod positions or fully opt out, and changing periods, budgets or targeting mid-flight makes the system release and re-forecast inventory.

9. A Brand Lift study needs $10,000 within 10 days. Your $14,000 campaign total budget runs 14 days. Does it qualify? What if you extend it to 20 days?
   **Answer:** At 14 days the daily budget is $1,000, and 10 × $1,000 = $10,000, so it just qualifies. At 20 days the daily budget is $700, giving $7,000 over 10 days, so the study becomes ineligible.

10. A Brand Lift result reads "absolute lift between 1.0% and 5.0% at 80% confidence". What can you say about the true lift, and when is the report final?
    **Answer:** There is an 80% chance the true lift is in that range and a 90% chance it is above 1.0%. Wait until the study is complete before using the final report, because results can change during the study. At 100% progress lift is reported only if it is statistically significant and positive, otherwise "No lift detected" is shown.

## 7. Connects to

- [03 — Campaign structure](03-campaign-structure.md): the video objectives and subtypes here are choices within the wider campaign-type map, and the goal decides which formats and bidding the setup screen offers.
- [04 — Bidding and budget](04-bidding-budget.md): Target CPM and Target CPV are bid strategies with their own rules, and budget timing and mid-flight changes affect frequency and lift eligibility.
- [06 — Creative](06-creative.md): video lengths, orientations, multi-format ads, Shorts and vertical assets decide where an awareness ad can serve.
- [10 — Measurement](10-measurement.md): Brand Lift, Search Lift, Conversion Lift, Cross-Media Reach and experiments belong to the wider question of proving what ads caused.
- [22 — Placements and brand safety](22-placements-brand-safety.md): exclusions, content suitability and viewability shape where reach is bought and how much of it counts.

## 8. Changelog

What changed in this module after its first check, newest first.

| Date | What changed | Where |
|---|---|---|
| 2026-12-17 | Card G-09: said the help pages give no formulas for lifted users, headroom or relative lift. Google's metrics page defines absolute, relative and headroom lift and cost per lifted user, with a 20% to 40% example (absolute 20%, headroom 25%, relative 100%). The sentence that the "usually 90%" wording describes the same one-sided reading as the 80% two-sided interval was Google's page stating both and our reading joining them; it is now tagged as our inference. The 0.75% response range is noted as identical to the 1% range, and the table of responses by lift is added | 2.9 |
| 2026-12-16 | Said in-feed and Shorts impressions fall outside a video frequency cap. One page counts in-feed toward the cap, another limits the stop at the cap to in-stream and bumper ads in the auction, and neither mentions Shorts | 2.3, 6 |
