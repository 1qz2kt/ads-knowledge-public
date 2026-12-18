# 22 — Placements and brand safety

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-18 (module consistency sweep, see the 15 changelog); earlier: 2026-12-05 (4 statements that said something was not known corrected from platform pages)

**Where this sits:** This module comes after you know how a campaign is built and who it targets. It decides where your ad is allowed to appear, and what content may sit next to it.
**Read first:** [03 — Campaign structure](03-campaign-structure.md), [05 — Audiences](05-audiences.md), [06 — Creative](06-creative.md)
**After this you can:**
- Choose between Automatic and Select placement, and know when a placement cannot be switched off.
- Decide whether to run on the TikTok Ad Network, and how to exclude it.
- Set the inventory filter, category exclusion and exclusion lists, and know which level overrides which.
- Tell Pulse, Reach & Frequency and the Reach Estimator apart, and know their booking limits.
- Predict which edits to a live ad send it back to review, and how to read iOS 14 campaign reports.

## 1. The idea in plain words

Think of your ad as a poster. Before you print it, two questions come up. In which buildings may it hang? And which posters may hang next to it?

The first question is about placements. TikTok's own feeds are the obvious home. But the platform can also show your ad in other apps, such as Lemon8, and on partner apps and sites outside TikTok. You can let the system choose among all the places that suit your goal and country. Or you can tick the places yourself. Some automated campaign types do not let you pick at all, so the choice you make when you create the campaign matters.

The second question is about the neighbors. On TikTok people watch videos made by strangers, so you cannot know which video plays just before or after your ad. The platform gives you a few dials. One is a three-level filter that decides how strict the neighborhood should be. Another lets you exclude whole subject areas. A third lets you name particular videos, profiles or partner apps to avoid. A fourth, called Pulse, flips the idea: you buy the slot right after videos that are already trending and checked.

None of these dials is a promise. The platform says it makes reasonable efforts, and each strict setting shrinks the supply of places your ad can run. Fewer places can mean fewer views or a higher price. Outside companies can measure how well it worked, but they cannot see every placement.

There is one more practical thing. Once an ad is live, some changes (the video, the targeting) send it back for review and can pause the whole ad group. Others (budget, bid) do not. For iPhone app campaigns, Apple's privacy rules also delay and limit the numbers you see, so you need patience before judging results.

A beginner should care because this is where money leaks quietly. A forgotten automatic setting, a filter that is too tight, or a rushed edit can cost more than a bad headline.

### Key terms used in this module

- [**placement**](14-glossary.md#placement): the answer to "on which screens or apps may this ad appear?" It is a required ad group setting. The options you are offered vary by objective and country. [M]
- [**Smart+**](14-glossary.md#smart-plus): TikTok's family of automated campaign formats, where the platform's AI chooses more of the audience, creative and delivery. Smart+ Traffic always includes all eligible placements. [M]
- [**TikTok Ad Network**](14-glossary.md#tiktok-ad-network): the placement that shows your ads on partner apps and sites outside TikTok's own apps. [M]
- [**Pangle**](14-glossary.md#pangle): the former name of the TikTok Ad Network. The platform's pages still use both names. [M]
- [**inventory filter**](14-glossary.md#inventory-filter): the first-party tool with three tiers (Expanded, Standard, Limited) that sets how strict the content next to your ad must be. It is best effort, not a guarantee. [M]
- [**brand safety**](14-glossary.md#brand-safety): keeping ads away from harmful content. [I]
- [**brand suitability**](14-glossary.md#brand-suitability): the narrower question of whether the content next to your ad fits your own brand, which differs between advertisers. [I]
- [**category exclusion**](14-glossary.md#category-exclusion): a control that blocks up to 4 content categories on TikTok's own feeds and TikTok Lite. It does not work for product sales campaigns. [M]
- [**block list**](14-glossary.md#block-list): a list of up to 10,000 publisher apps, identified by bundle ID, that you remove from TikTok Ad Network delivery. It cannot control content inside the TikTok app. [M]
- [**Pulse**](14-glossary.md#pulse): contextual packages that place your ad in-feed right after top trending, brand-safe videos. It is limited to select customers. [M]
- [**Brand Safety Hub**](14-glossary.md#brand-safety-hub): the single place for first-party brand safety settings, in Ads Manager and in Business Center. Ad group choices can override account defaults. [M]
- [**Video Exclusion List**](14-glossary.md#video-exclusion-list): an account-level list of specific videos next to which your ads should not appear. A profile feed exclusion list does the same for profiles. [M]
- [**negative keyword**](14-glossary.md#negative-keyword): a term in a Search Ads campaign that blocks delivery to matching queries. It comes in broad, phrase and exact match types. [M]
- [**bundle ID**](14-glossary.md#bundle-id): the unique identifier of a publisher app, used to put it on the block list. [M]
- [**Pulse Score**](14-glossary.md#pulse-score): the platform's daily-refreshed ranking of videos, used to pick the top 4% for Pulse Core. [M]
- [**Reach & Frequency**](14-glossary.md#reach-and-frequency): a buying type for predictable reach, chosen with the Reach objective. It has flight-length and reach-rate limits. [M]
- [**Reach Estimator**](14-glossary.md#reach-estimator): a forecast tool for brand auction campaigns. It works only for reach and video view objectives and needs the cost cap bidding strategy. [M]
- [**Spark Ads**](14-glossary.md#spark-ads): ads built from an organic TikTok post. Brand safety controls support both Spark and non-Spark ads. [M]
- [**MMP**](14-glossary.md#mmp): a mobile measurement partner, a third-party tool that records installs and in-app events and attributes them to ads. [M]
- [**SKAdNetwork**](14-glossary.md#skadnetwork): Apple's privacy framework through which iPhone app results come back as a limited, delayed signal (SKAN). [M]
- [**Commercial Music Library**](14-glossary.md#commercial-music-library): TikTok's library of music cleared for business use. Its music plays only on TikTok, not on the network. [M]

## 2. Mechanics

### 2.1 Placements overview

#### What a placement is and where it is set
A [**placement**](14-glossary.md#placement) is the answer to the question "on which screens or apps may this ad appear?" Precisely, it is a required selection at ad group level that defines where ads run. [M] TikTok Ads Manager organizes work in three levels: campaigns, ad groups and ads. The campaign holds the objective, the name, the budgets and the optional split testing and budget optimization. [M] The placement therefore sits one level below the objective. This matters because the advertising objective cannot be edited after the campaign is created, [M] and the platform says that the placements you may choose vary by country and by campaign objective. [M] In practice: pick the objective first, and the list of placements you are offered is already narrowed by that choice and by where you advertise.

Sources: F110, F111, F51, F52

#### Automatic placement and Select placement
There are two ways to fill in the placement setting.

| Mode | What it does | Where it appears |
|---|---|---|
| Automatic (eligible) placement | The system may deliver to every placement that is eligible for your objective and country. Budgets across eligible placements are balanced so that no single placement receives 100% of the budget. [M] | Default in the upgraded Smart+ experience, where all eligible placements are included by default. [M] |
| Select placement | You tick the specific placements you want. [M] | Manual campaigns; in the upgraded Smart+ experience you choose the Select placement option for manual control. [M] |

Depending on region, the eligible Smart+ placements can include non-TikTok partner surfaces that are reached through the TikTok Ad Network (see section 2.2). [M] [**Smart+**](14-glossary.md#smart-plus) is the platform's automated campaign type; this section only covers what it implies for placements.

Two consequences follow from the budget-balancing rule. First, "automatic" does not mean "everything at once": the system spreads spend across the eligible placements so that none takes the whole budget. [M] Second, if you want to see what one placement does on its own, you cannot learn it from an automatic campaign alone; you need a comparison. The platform offers one:

- **Placement Split Test.** A Placement Split Test campaign defaults to auto-placement, and you can choose manual or auto instead. [M] It creates an auto-placement version from your manual-placement ad group or campaign, so the two can be A/B tested against each other. [M]
- **Case study: JazzCash.** JazzCash ran a split test in TikTok Ads Manager with the same creatives in two ad groups: TikTok placements only, and Automatic Placement including Pangle. [M] The page reports that the TikTok-only ad group reached 50% more users and had a 2.5 times higher conversion rate, [M] that TikTok placement drove 4 times higher awareness while Automatic Placement drove 2 times higher conversions, [M] and that Automatic Placement had a 44% lower cost per install than TikTok-only placement. [M] The page describes TikTok-only placement as the one that drove upper-funnel reach and higher consideration. [M] The page does not say what the "4 times" and "2 times" are measured against, and "higher conversion rate" (TikTok-only) and "higher conversions" (Automatic) are different measures, so the figures are not a contradiction but cannot be merged into one verdict either. The page's own recommendation is to run a split test to see the impact of each placement. [M]

Sources: F20, F21, F22, F54, F23, F24, F1, F2, F3, F4, F130, F320

#### The placements, one by one
The platform's pages name the following places where an ad can appear. The names are not all at the same level (some are feeds, some are apps, some are slots inside a feed), so read the table as a vocabulary list.

| Placement | What it is | Notes from the platform's pages |
|---|---|---|
| For You feed | The main recommendation feed of the TikTok app. | Selecting For You Feed automatically includes the post-roll placement (see below). [M] |
| Following feed | The feed of accounts the viewer follows. | Captions and translations for Spark Ads appear here and in the For You and Profile feeds. [M] |
| Profile feed | The feed on a creator or brand profile. | Same note as above. [M] |
| Search feed / search results | Ads in TikTok search results. | See "Search placements" below. |
| TikTok Lite | A lighter version of the TikTok app. | Brand Safety Hub settings and Category Exclusion cover For You, Following, Profile, search and TikTok Lite placements. [M] |
| In-feed, Detail Page, Post-roll, Story | The four placement names listed on the general "Advertising on TikTok Ads Manager" page. [M] | That page is undated in what the platform publishes; the post-roll placement has since been discontinued for some campaign types (below). |
| Shop Tab placements | Shop Ads (ads for TikTok Shop products) in the Shop Tab. | See "Shopping placements" below. |
| Lemon8 | A separate app that carries TikTok ads in some countries. | Where available; see below. |
| PineDrama | A partner app (the pages do not describe it further). | Only in the United States, Brazil, Mexico, Indonesia, Vietnam and Thailand. [M] |
| Global App Bundle | A package of emerging apps. | Includes CapCut and Fizzo; Fizzo is Indonesia-only. [M] |
| TikTok Ad Network | Partner apps and sites outside TikTok's own apps. | Section 2.2. |

Where the platform's help pages say "TikTok placement", they mean ads served on TikTok. [M] A line on the "TikTok placement" page says that TikTok placement is only for the Sales, Sales > Website conversions, Lead generation, Traffic and App promotion objectives, but the page does not say which placement in the list that line covers, so it cannot be applied to a single placement with confidence. [M] On the same page, TikTok placement includes Lemon8 only in the United States, Japan, Thailand, Singapore, Malaysia and Indonesia. [M] Lemon8 supports two advertising objectives for brand auction campaigns: Auction Reach and Video Views. [M]

The Smart+ Traffic Campaign, which is built under the Traffic objective, always includes all eligible placements and does not allow selecting specific ones. [M] Its eligible placements are TikTok, Lemon8 where available and the TikTok Ad Network where available. [M] You create one by choosing the Traffic objective and turning on the Smart+ campaign option, [M] and the page recommends it when optimizing for Landing Page View or Clicks. [M] Such campaigns optimize using TikTok's own first-party measurements, such as load metrics, rather than the content of the landing page or what users do on it. [M] They support split testing through Experiment Manager and the Campaign List using a multi-variable test. [M]

Sources: F37, F6, F7, F9, F33, F34, F16, F17, F18, F53, F111, F112, F113, F114, F323, F26, F27, F28, F136, F137, F258

#### Post-roll: a placement that was removed
A post-roll ad shows at the end of a video that is longer than 60 seconds, [M] and viewers are warned by a countdown during the last 5 seconds of the organic video. [M] Post-roll was supported for reach and focused-view objectives in regions where those objectives exist, [M] supported cost-per-view bidding on 6-second or 15-second focused views, [M] and supported the first-party brand safety tools (Inventory Filter and Category Exclusion) and third-party brand safety measurement. [M] From March 31, 2026 the post-roll placement is no longer available for brand auction reach and video view campaigns. [M] While it existed, choosing For You Feed automatically included post-roll and it could not be excluded in Ads Manager. [M] If you see post-roll in older notes or in the four-placement list above, treat it as historical for those campaign types as of December 2026.

Sources: F33, F367, F325, F182, F183, F324, F34

#### Shopping placements
Shop Ads can run in two named placements. The Recommendations placement shows Shop Ads to people likely to buy, in the "Recommended for you" section of the Shop Tab. [M] The Search Results placement shows Shop Ads in Shop Tab search results and in general TikTok search results. [M] Shop Ads may also appear in the For You and Following feeds in addition to the Shop Tab. [M]

Sources: F16, F17, F18

#### Search placements, TopSearch and Search Hubs
Search results can be bought in several ways, and the pages use similar names for different things.

- **Automatic Search Placement** lets search delivery be switched on as part of a campaign. No keyword-level control exists for it at this time, and turning it on does not guarantee search delivery. [M] The system matches ads to searches by learning from the app name, custom identity, video content, landing page URL and video title. [M]
- **Search Ads campaigns** use keywords you choose. Keyword-level bidding works only with the Search Ads Campaign Traffic objective. [M] Keywords are covered in section 2.4.
- **TopSearch** gives the first sponsored position for a keyword. An ad that wins the auction appears there. If it does not win the top position, it is not moved lower and is not shown for that query. [M]
- **Search Hub** is a reserved top search position that appears for the country, keyword list and flight (the booked period) that you purchased. [M] Search Hub types are available subject to market availability, account eligibility, inventory and policy review. [M] The E-Commerce Branded Search Hub is available to eligible TikTok Shop sellers and targets brand and brand-related terms. [M] The Category Search Hub gives one brand ownership of an approved category term in a country and campaign cycle; it is available to eligible customers subject to category availability, and commerce category limits vary by country. [M]

Third-party brand safety and viewability measurement on TikTok Search results may be limited, which can cause impression or rate discrepancies. [M]

Sources: F55, F56, F370, F91, F35, F36, F25, F179, F180, F214, F215, F256

#### Seeing where an ad will appear (preview and set-up checks)
- The **Ad Preview Tool** lets you choose the ad type to preview: in-feed, search feed or TopView. [M] It accepts video and image assets and then asks you to confirm Music, Identity, Text, CTA (call to action), Disclaimer and App language. [M]
- You can also preview with a TikTok user ID. The UID is shown by tapping the app version number repeatedly on your Profile settings page. [M] With Automatic Placement, a user ID preview can be viewed in any app available in TikTok Ads Manager. [M] Previews can look slightly different on devices other than the one used for the preview. [M]
- **View setup** shows campaign, ad group and ad settings such as status, budget, bid, placement, optimization goal, website URL and audiences. [M] An ad, ad group or campaign must exist before you can view its setup. [M] In View setup only mode you can edit settings to fix errors or optimize them; hover over a column and a pencil icon means that item can be edited. [M] You cannot add or remove columns there but can rearrange them. [M]
- **Bulk import.** When placements are set in a bulk upload file, multiple placements go in one Placement column, separated by English commas. [M] The file name in the template must exactly match how the asset appears in Creative Assets in Ads Manager. [M]

Sources: F5, F359, F89, F90, F302, F81, F268, F269, F80, F270, F120, F121

#### Seeing the placement in your own links
TikTok macros insert campaign or placement values into URLs dynamically, [M] and the list includes __CAMPAIGN_NAME__, __CAMPAIGN_ID__, __AID_NAME__, __AID__, __ADID_V2_NAME__, __ADID_V2__, __CID_NAME__, __CID__ and __PLACEMENT__. [M] A **UTM parameter** is a tag added to a web address so your analytics tool can tell where a visit came from. The platform recommends turning on automatic UTM parameters so that none are missed, [M] and several can be combined in one URL by separating them with &. [M] utm_medium identifies the marketing medium, such as cpm, cpc, banner or video. [M] Example: a link ending in `?utm_medium=cpc&utm_content=__PLACEMENT__` would, going by the macro list, report the placement name in your analytics tool. [I] The platform's pages list the macro but, in what was found, do not list the possible placement values it returns.

Sources: F118, F119, F169, F272, F395

#### Common mistakes in this section
1. Treating Automatic as "the best of everything": the budget is split across eligible placements by the system, so one weak placement can still take a share. [I]
2. Expecting to switch a placement off in a Smart+ Traffic Campaign; the platform says specific placements cannot be selected there. [M]
3. Expecting to exclude post-roll in a For You campaign; it was bundled with For You Feed and could not be excluded. [M]
4. Assuming a placement name seen in a video or old article still exists (see the post-roll history above).

Sources: F54, F26, F34, F324

### 2.2 TikTok Ad Network (formerly Pangle)

#### What it is
The [**TikTok Ad Network**](14-glossary.md#tiktok-ad-network) is the placement that delivers your ads outside TikTok's own apps, on partner surfaces. It was formerly called [**Pangle**](14-glossary.md#pangle), and the platform's pages still use both names ("TikTok Pangle", "Pangle brand safety") side by side. [M] In Smart+ delivery, the network is included by default. [M] Depending on region, eligible Smart+ placements may include non-TikTok partner surfaces through it. [M] Placing ads on it requires access in your region. [M]

The ads are mainly built from the campaign assets you already have in TikTok Ads Manager. [M] To make them fit each partner surface, the network may fill empty space with a colored background or a Gaussian blur effect. [M] For image ads, intelligent image size optimization automatically resizes the image to meet the ad specifications. [M] Vertical video templates work only for TikTok placements, whereas horizontal templates work for all placements, so a vertical-only template would not serve on the network. [M]

Sources: F32, F42, F43, F383, F76, F74, F21, F66

#### Ad formats on the network
| Format | What the platform says |
|---|---|
| Banner image | Available in several pixel sizes; the page lists them, but no size figures were available to this module. [M] |
| Icon ad | Shows only the app icon and app name. [M] |
| Interstitial and Rewarded video | For the US market, only Interstitial and Rewarded ads are currently available on the network. [M] |
| Endcard, Recommended Card, Animation Effects | Applied automatically based on each end user's preference. [M] Endcard is available only for Rewarded Video Ads and Interstitial Ads. [M] |
| Playable ad | A full-screen ad where people can play a preview of a game before downloading the app. [M] Applied only if you select it during campaign setup. [M] |

An **interstitial** ad is a full-screen ad shown between two screens of an app; a **rewarded** ad is one the user chooses to watch in exchange for something inside the app. [I]

Sources: F44, F45, F46, F47, F369, F144, F143

#### Playable ads: requirements and setup
A playable needs access to Pangle Playable Ads and a supported campaign type. [M] The Playable Ads entry requires the upgraded Smart+ campaign creation experience, and the Creative assets section must be in custom selection mode to find it. [M] If the Playable Ads tab is missing, a TikTok ad sales representative must enable it for the account. [M]

Technical rules for the playable material:
1. Upload as a .zip file smaller than 5MB after compression. [M]
2. The top-level directory must contain a .json file named config.json. [M] In it, `playable_orientation` set to 0 means either orientation, 1 portrait only and 2 landscape only. [M]
3. Do not use the mraid.js format. [M] Do not load dynamic materials from external networks. [M]
4. Support several device types. [M] Playable creators must allow access to the js-sdk so that the App Store call works. [M]
5. Preview is the only check allowed, and App Store jumps are disabled in preview. [M]
6. Each ad needs at least one video, image or carousel asset alongside the playable. [M] The paired video should run 10 to 25 seconds, with a 30-second maximum. [M]
7. In the upgraded Smart+ experience one ad can hold up to 5 playable assets; in manual campaigns each ad holds one. [M]
8. For manual campaigns, choose TikTok Ad Network only under Select placement, not automatic. [M]

After launch, the Playable view reports per-playable related ads, cost, CPM (cost per thousand impressions), impressions, clicks, conversion, CTR (click-through rate), CVR (conversion rate) and cost per result. [M]

Sources: F154, F155, F156, F157, F67, F68, F69, F158, F70, F159, F71, F72, F73, F163, F379, F160, F161, F162, F75, F195

#### What to know before enabling it
1. **Opt-out route.** To exclude Pangle (now the TikTok Ad Network), create a non-Smart+ campaign and select placements manually; duplicating an ad group to a new campaign copies its objective and placements, which cannot be changed, so duplication is no workaround. [M] Smart+ Traffic Campaigns always include all eligible placements. [M] When duplicating a campaign into Smart+, placements convert to TikTok Only when the advertiser ID is not on the allowlist. [M]
2. **Measurement is thinner.** Third-party measurement coverage may be limited for network inventory, [M] and if a measurement provider does not support a format or placement, its impressions or events may be missing from third-party reports. Auto-placements that include such placements carry the same limitations. [M]
3. **Fewer features.** Ad link history is available only in the TikTok app, not in TikTok Lite, Pro, GAB (Global App Bundle) or Pangle. [M] Captions and translations do not work for AI-generated creatives, TikTok Lite, GAB, Pangle or Live Room ads. [M]
4. **Targeting differs.** Interest Targeting is not supported on TikTok Pangle. [M] If you are unsure which categories to pick, Targeting Recommendation and Smart Targeting can help find the audience, [M] and selecting a first-tier interest category helps the system explore delivery to find the most relevant audience. [M]
5. **Bidding and objectives are restricted in places.**
   - Target ROAS (return on ad spend) for app value-based optimization: network placement is limited to select customers, who should contact a sales representative, [M] and automatic (eligible) placement for Target ROAS currently includes only TikTok inventory. [M]
   - AEO Every (an app-event optimization option) is only available for Android In-App Event campaigns optimizing for purchase events under an App Install objective, [M] and can run on TikTok or TikTok Pangle placement. [M]
   - Web value-based optimization (VBO) supports only the Sales Objective - Website advertising objective, with placements TikTok, TikTok Pangle and Global App Bundle. [M] It unlocks after at least 20 attributed unique purchase events with value and currency in any consecutive 7 days on the listed placements. [M]
6. **Data goes to your measurement partner.** With network placement, campaign and interaction data goes to the mobile measurement partner (MMP, the third-party app-tracking service) through the designated tracking URL. [M] The network supports both attributed and unattributed events for App Activity audiences. [M]
7. **Spend control.** The block list (section 2.4) is how you remove individual publishers. [M]

Sources: F138, F26, F77, F133, F10, F11, F131, F132, F165, F166, F225, F139, F181, F12, F134, F101, F167, F100, F19, F153, F146

#### App Profile Pages on TikTok versus the network
An App Profile Page is the page opened when someone taps the call-to-action button on an App Install ad; [M] TikTok collects onsite signals from it, such as clicking the download button, to optimize delivery. [M] It supports two optimization goals: Install and In-app event (App Event Optimization). [M] Split tests are supported with App Profile Pages, but the page itself cannot be the variable being tested. [M]

How it differs by placement:
- On TikTok the page is displayed on all traffic reached by the ad; on the network it is shown only when the system detects appropriate traffic. [M]
- Available placement depends on product status: TikTok only, TikTok Pangle only, or auto-placement when optimizing Merchant Acquisition and Incubation. [M]
- When optimizing App Event Optimization, placement must be TikTok only; selecting auto-placement launches a regular Dedicated Campaign without an App Profile Page on TikTok Pangle. [M] The same result is described for auto-placement with AEO optimization elsewhere. [M]
- Allowed bidding: Maximum Results or Target Cost per Result for TikTok App Install, Maximum Results for In-app event, and Maximum Results for TikTok Pangle App Install. [M]

Sources: F40, F41, F39, F38, F83, F84, F140, F141, F82, F142

#### Traffic quality on the network
The network uses automated and manual solutions to detect and filter invalid traffic. [M] Before an ad is served, the system validates device parameters and blocks bots, emulators and suspicious IPs. [M] Real-time filtering removes non-human click patterns, such as fixed-interval clicks or identical screen coordinates, from premium inventory. [M] Confirmed fraudulent sources are permanently banned, while suspicious cases are throttled and reviewed. [M] These are the platform's own descriptions; no platform page found gives rates of invalid traffic caught.

Sources: F32, F226, F196, F87

#### iOS 14 dedicated campaign quotas (overview)
On iOS 14.5 and later, dedicated campaigns (the campaign type used for iOS app promotion) offer TikTok, TikTok Ad Network or automatic placement, depending on campaign type and account eligibility. [M] TikTok and TikTok Ad Network dedicated-campaign quotas are counted separately for each app. [M] An automatic-placement campaign can deliver on both and consumes quota from both placement groups; one such campaign uses one quota on TikTok and one on the network. [M] Two pages give different campaign limits. The page "Best practices for campaign objectives for iOS 14.5" says standalone network campaigns count toward an 11-campaign limit and suggests Automatic Placement, [M] while "Performance reporting considerations for iOS 14 dedicated campaigns" gives a 15-campaign limit and recommends auto-placement for using it efficiently. [M] The pages disagree and no platform ruling resolves which number applies. Further advice on that page: optimizing toward a target CPI (cost per install) with Target Cost per Result bidding is likely to cause severe overbidding and traffic fluctuations, [M] and consolidating several countries into one campaign is recommended to increase reach and reduce Privacy Withheld Installs. [M]

Sources: F85, F13, F86, F14, F15, F48, F88, F197, F328

#### Duplicating a campaign into Smart+: budget and bidding
Smart+ campaigns with lifetime budgets support only the Lowest Cost bidding strategy; with daily budgets they support Lowest Cost and Cost Cap. [M] If the original used a campaign-level Cost Cap or Lifetime budget, the ad group gets no specific budget. [M] If the original used Lowest Cost with a daily budget, an optional minimum-budget control can be set at ad group level. [M]

Sources: F187, F188, F189, F190

#### App Activity audiences
The Install event is posted back by default for App Activity audiences unless another event is configured, and Auto-Refresh is on by default. [M] Before the audience works, turn on the in-app events option in your third-party tracking platform; the events you can track depend on that tracker. [M]

Sources: F64, F65, F264, F265

### 2.3 Inventory filter

#### What it is and why it exists
Ads on TikTok run in a feed of videos made by other people, so an advertiser has little say over which video appears just before or after the ad. [I] **Brand safety** is the practice of keeping ads away from harmful content; **brand suitability** is the narrower question of whether the content next to your ad fits your own brand, which differs from one advertiser to another. [I] The platform's first-party tool for this is the [**inventory filter**](14-glossary.md#inventory-filter), formally the TikTok Inventory Filter. It lets you choose one of three tiers. [M] See also [**brand safety**](14-glossary.md#brand-safety) and [**brand suitability**](14-glossary.md#brand-suitability).

Two baselines apply whatever tier you choose:
- Content that violates TikTok's Community Guidelines, Terms of Service or Intellectual Property Policy is automatically excluded from ad placement. [M]
- The filter is a best effort. TikTok uses reasonable efforts, not guarantees, to keep ads away from content that conflicts with your selection, [M] so the platform tells advertisers to weigh their brand risk tolerance before choosing a tier. [M]

Sources: F198, F109, F200, F201

#### The three tiers
The tiers are named Expanded, Standard and Limited. [M] Limited Inventory places ads only next to content without mature themes. [M] The platform's page describes each tier through a table of content topics, and the topics found include content that insensitively depicts military action or war crimes, [M] glamorized or gratuitous counterfeiting, infringement or brand misuse (partly excluded already by Community Guidelines), [M] glamorized or gratuitous tobacco, e-cigarette, vaping or smoking-gesture content, [M] and glamorized or gratuitous political support or opposition aimed at influencing a political outcome. [M] Which of those topics each tier removes is not stated on any platform page found. Reading the order in which the tiers are listed, Limited is the strictest and Expanded the widest; that order is an inference, not a platform statement. [I]

The expected trade-off, by plain reasoning: the stricter the tier, the fewer videos your ad may sit beside, so supply shrinks. Less supply can mean fewer impressions or higher cost. [I] The platform states this effect only for the block list (section 2.4), not for the filter. [M]

Sources: F198, F192, F199, F202, F203, F204, F205, F219

#### Where the filter can be set
| Level | How | Notes |
|---|---|---|
| Business Center (the shared account-management area for ad accounts) | Choose Expanded, Standard or Limited as the TikTok Inventory Filter and click Save. [M] | You must be an admin of the Business Center. [M] The change can apply to all ad accounts or only selected ones. [M] |
| Brand Safety Hub (account level) | Account-level defaults; if no custom defaults are set, the system defaults apply and can be edited. [M] | New account-level controls do not change existing ad groups. [M] Choices made at ad group level can override account-level controls. [M] |
| Ad group | Brand Safety Hub can be opened on the Campaign Creation page at ad group level or from Tools under Settings. [M] | See section 2.5. |
| Category Exclusion step | When setting Category Exclusion you choose Standard or Limited inventory in the Brand safety hub step. [M] | See section 2.4. |
| Pulse | Set by the product: Pulse Core checks the videos before and after your ad at the Limited tier. [M] Pulse Premiere checks the video after your ad at the Standard tier, and its content exclusions filter defaults to Standard Inventory. [M] | See section 2.6. |

Steps in Business Center:
1. Confirm you are an admin of the Business Center. [M]
2. Open the TikTok Inventory Filter setting and pick Expanded, Standard or Limited. [M]
3. Choose whether the change applies to all ad accounts or only to selected ad accounts. [M]
4. Click Save. [M]

Common mistake: assuming a Business Center change rewrites running ad groups. The platform says new account-level controls do not change existing ad groups, [M] so check any ad group already running. [I]

Sources: F191, F192, F193, F249, F250, F251, F253, F178, F184, F185, F194

#### What the filter is not
Brand safety settings are configured separately in the Brand Safety section, not in the placement settings. [M] Placement choice (section 2.1) and the filter are two independent decisions: placement decides where, the filter decides next to what.

Sources: F257

### 2.4 Block lists and category exclusion

This section covers four different exclusion tools. They act at different points, so the first job is to tell them apart.

| Tool | What it removes | Where it applies |
|---|---|---|
| [**Category exclusion**](14-glossary.md#category-exclusion) | Content in categories you choose (up to 4). | TikTok's own feeds and TikTok Lite. |
| Video Exclusion List (and a Profile Feed Exclusion List) | Specific videos or profiles you name. | Account level, for brand-safety-eligible placements. |
| [**Block list**](14-glossary.md#block-list) (TikTok Ad Network) | Specific publisher apps by bundle ID. | TikTok Ad Network only. |
| Negative keywords | Search queries that match your terms. | Search Ads campaigns; account, campaign or ad group level. |

#### Category exclusion
Category Exclusion lets you block up to 4 categories when you set up pre-campaign brand safety controls. [M] It applies to the For You, Following, Profile and Search feeds and to TikTok Lite placements. [M] It works for performance auction traffic, app promotion, web conversion and lead generation objectives, but not for product sales. [M] It supports both Spark Ads (ads built from an organic post) and non-Spark ads. [M]

Steps:
1. In the Brand safety hub step of ad group setup, choose Standard or Limited inventory. [M]
2. In the Category exclusions step, select one or more categories you want your ads to avoid, up to 4 in total. [M]
3. Measure afterwards with a third-party partner; Integral Ad Science, Zefr and DoubleVerify are available for post-campaign measurement of the new brand safety controls. [M]

Example of a category definition: the Combat sports category covers content showing a sport built around an encounter or fight using the head, foot, hand or other body parts. [M] The full category list is not reproduced in the material gathered for this module.

Common mistake: setting Category Exclusion on a product sales campaign and expecting it to work; the page lists that objective as unsupported. [M]

Sources: F209, F9, F212, F213, F178, F211, F254, F210

#### Video Exclusion List and Profile Feed Exclusion List
A **Video Exclusion List** names specific TikTok videos next to which your ads should not appear.
- Once set up, it applies at account level to all eligible current and future campaigns with compatible objectives. [M] Compatible buys include Reach & Frequency and auction campaigns with brand objectives such as reach, video view and community interaction. [M]
- Add videos by typing video IDs or uploading a CSV. [M] At most 200,000 videos can be added per upload or addition at one time. The platform states no total cap for the list. [M] A Profile Feed Exclusion List accepts up to 500 profiles at one time. [M]
- Where: Tools, then Settings, then Brand safety hub in Ads Manager; inside the hub, Exclusion List on the left, using the Videos tab. [M] The list can be seen during ad group setup but edited only in the hub. [M]
- IAS, DV (DoubleVerify) and Zefr can also manage the list for you through a managed service. [M]

Worked example: a brand wants to block 450,000 specific videos. One upload takes at most 200,000, so three additions are needed (200,000 + 200,000 + 50,000). [I]

Sources: F217, F327, F218, F216, F260, F261, F259, F262

#### TikTok Ad Network block list
The block list removes individual publisher apps, identified by **bundle ID** (the unique app identifier), from TikTok Ad Network delivery. It only manages network placements, not other in-app placements, and it holds up to 10,000 bundle IDs. [M] For brand-safe placements inside the TikTok app, the platform points to the Brand Safety Hub instead. [M]

Requirement: the ad group Placements must be Automatic Placement or must include TikTok Ad Network. [M]

Steps:
1. Find bundle IDs in the publisher list before a campaign or the delivery report after it. [M] The pre-campaign publisher list is a Top 100 list of publishers based on customizable historical impression data. [M] Media transparency reports are opened from Tools, then TikTok Ad Network brand safety (or Pangle brand safety for some advertisers). [M]
2. Open the block list in Ads Manager under Tools, then TikTok Ad Network brand safety. [M]
3. Turn on the Use TikTok Ad Network block list option in the separate Brand Safety module. [M]
4. For a bulk upload, put each bundle ID in its own row of an .xlsx file. [M]
5. Once enabled, the block list appears under Advanced Settings in the ad group. [M]

Managing the list:
- Checking Replace the current block list overwrites all existing bundle IDs with the newly entered list. [M]
- The displayed limit already counts the IDs already on the list. [M] Worked example: with 9,200 IDs already on the list, only 800 more fit under the 10,000 limit. [I]
- To remove entries, tick their boxes and click Delete, or click Delete beside a single ID. [M] The list can be exported as a list of bundle IDs. [M]
- Editing the Block List (Pangle) is supported and triggers a new review. [M]

Trade-off: using a block list may reduce impressions and may worsen performance because of less traffic. [M]

Common mistakes: using the block list to try to control content inside the TikTok app (it cannot); pasting a new list with Replace ticked and losing the old IDs. [I]

Sources: F145, F146, F263, F50, F150, F151, F152, F147, F148, F49, F149, F220, F221, F222, F223, F224, F219

#### Negative keywords (Search Ads)
Keywords are required for Search Ads campaigns; at least 20 per ad group is recommended, and the same figure is advised when first launching. [M] They can be applied only at ad group level [M] and can be added, removed or edited after the campaign is active. [M] After the learning phase, match types can move from broad to phrase or exact to narrow targeting. [M]

A **negative keyword** blocks delivery to queries that match it. [M] Unlike the positive keywords above, negative keywords can be set at account, campaign or ad group level, up to 10,000 at each of the campaign, ad group and ad levels and 30,000 in total; account-level ones are added as broad match by default, and they can be added only after the campaign is built and saved [M] (negative keywords setup page, read 2026-12-05). It uses the same three match types as regular keywords:

| Match type | How you type it | Blocking level | Blocks a search when... |
|---|---|---|---|
| Broad | No special formatting. [M] | High | It contains every word of the negative keyword, in any order, with extra words allowed. [M] |
| Phrase | Inside double quotation marks. [M] | Medium | It contains the phrase in the same order, with extra words only before or after. [M] |
| Exact | Inside square brackets. [M] | Low | It is identical, with no extra words and no change in word order. [M] |

Official example: adding [brown cat] as an exact negative blocks only the search "brown cat", while "brown kat" and "brown cats" remain eligible. [M] Applying the rules above to other cases: a broad negative `brown cat` would block "cute cat brown" and "brown cat videos"; a phrase negative "brown cat" would block "cute brown cat" but not "cat brown". [I]

Rules to remember: singular and plural forms, misspellings and synonyms are not blocked, so add each variation separately. [M] Capitalization variations are all blocked automatically. [M]

Sources: F228, F231, F227, F230, F232, F229, F233, F234, F235, F236, F237, F238, F239, F240, F241, F242, F652, F653, F654

### 2.5 Brand safety and suitability controls

#### Where the controls live
The **Brand Safety Hub** is the single place for first-party brand safety settings. It can be opened on the Campaign Creation page at ad group level, or from the Tools module under Settings. [M] In Business Center it is in the left-side menu, [M] where brand safety settings can be configured and applied to several ad accounts at once. [M] Business Center standard users can view an ad account's controls, but only Admins can change them; to change one, click View ad account, which opens its brand safety page in Ads Manager. [M]

Sources: F253, F274, F248, F273, F275

#### Which buys and placements it covers
- Available for brand auction reach, video view and community interaction buys, and for performance auction traffic, app promotion, web conversion and lead generation buys. [M] Account-level defaults cover reach, video views and community interaction objectives by default. [M]
- It supports Spark Ads and non-Spark ads. [M]
- Its settings apply to the For You feed, Following feed, Profile feed, search results and TikTok Lite placements. [M]

Sources: F322, F321, F252, F6

#### Order of precedence
1. If you set no custom defaults, the system default settings apply and can be edited. [M]
2. A new account-level control does not change existing ad groups. [M]
3. Settings chosen at ad group level can override the account-level controls. [M]

Worked example: an account default is Limited; one ad group is set to Standard when created. That ad group runs at Standard, because ad group choices can override the account default. [I] If you later change the account default to Expanded, the existing ad group is not changed. [I]

Sources: F249, F250, F251

#### The controls inside the hub
| Control | Purpose | Section |
|---|---|---|
| Inventory filter | Choose Expanded, Standard or Limited. | 2.3 |
| Category exclusion | Block up to 4 categories. | 2.4 |
| Video exclusion list, profile exclusion | Name specific videos or profiles to avoid. | 2.4 |
| TikTok Ad Network block list | Remove publisher apps on the network. A separate module with its own switch. | 2.4 |

Sources: F192, F209, F217, F148

#### Third-party verification
Independent companies can measure how often ads sat next to unsafe content. Integral Ad Science, Zefr and DoubleVerify are available for post-campaign measurement of the new brand safety controls. [M] They can also manage the Video Exclusion List through a managed service. [M] Limits:
- If a measurement provider does not support a format or placement, impressions or events may be missing from its reports. [M]
- Third-party coverage of TikTok Ad Network inventory may be limited. [M]
- Ad formats in CapCut and Lemon8 may not align with standard third-party measurement frameworks. [M]
- Third-party measurement on Search results can be limited; see section 2.1 (Search placements).

Practical meaning: if a vendor reports fewer impressions than Ads Manager, check whether part of the delivery ran on a placement the vendor cannot see before assuming a delivery problem. [I]

Sources: F254, F262, F10, F133, F255, F256

#### Limits to keep in mind
The platform does not guarantee the outcome of any of these settings (see section 2.3). [M] Block list and exclusion tools reduce traffic and can reduce results. [M] Brand safety is configured in its own section, not in placement settings. [M]

Sources: F200, F219, F257

### 2.6 Pulse (contextual packages)

#### What Pulse is
[**Pulse**](14-glossary.md#pulse) is a set of contextual packages: instead of targeting a person, you buy the position right after a chosen kind of video. TikTok Pulse places your ads in-feed immediately after top trending, brand-safe content. [M] It is limited to select customers; if the Pulse campaign type is missing, access must be requested through a TikTok sales representative. [M] Targeting recommendations come from the TikTok Pulse Planning Packet provided by your sales lead. [M]

The platform reports (its own figures, not independent tests) that Pulse ads watched over 75% drive 8%+ higher unaided ad recall than partially skippable ads, [M] that campaigns including Pulse average a +6.8% lift in awareness, [M] and a 99.9% average brand safety rate for content adjacent to Pulse ads, verified by three third-party vendors. [M] The platform does not say here how "brand safety rate" is defined.

Sources: F312, F294, F311, F317, F318, F319

#### The Pulse products
| Product | What it buys | Placement and format | Availability |
|---|---|---|---|
| Pulse Core | Ads next to the top 4% of user-generated content by Pulse Score. [M] | TikTok only, within the For You feed; in-feed Spark Ads or non-Spark Ads. [M] | Select customers in certain regions; differs by offering. [M] |
| Max Pulse (a Core lineup, the default) | Ad after the hottest trending videos regardless of category; top 4% of content by Pulse Score across all categories. [M] | As Pulse Core. | Asia-Pacific (Australia, Indonesia, Japan, Thailand), Europe (France, Germany, Italy, Netherlands, Poland, Spain, Sweden, United Kingdom), Latin America (Brazil, Mexico), Middle East and Africa (Saudi Arabia, Turkey, United Arab Emirates), United States and Canada. [M] |
| Category Lineups | A lineup offering; no platform page found defines it further. | As Core. | Same markets as Max Pulse. [M] |
| Seasonal Lineups | Ads next to top trending content during moments such as Thanksgiving and Holiday Season. [M] | As Core. | Depends on market and season; a TikTok sales representative confirms which moments get a dedicated lineup. [M] |
| Pulse Tastemakers | Ads next to organic videos from advertiser-selected eligible creators. [M] | | Select customers in the US only. [M] |
| Pulse Premiere | Your ad directly after videos from top publisher partners in sports, entertainment and lifestyle. [M] | TikTok only, within the For You Feed; in-feed Spark Ads and non-Spark Ads. [M] | Select advertisers in certain markets. [M] Self-serve setup only for North America and Europe. [M] |

**Pulse Score** is the platform's ranking of videos; it refreshes daily so ads appear next to current top trends. [M] If the top 4% is read literally, among every 100 videos ranked, the ad is placed only after the best 4. [I] The platform's internal data (US, September 2024) says Pulse Core content is posted 80% more recently, has 33 times more accumulated views and is liked, commented on or shared 44 times more than standard videos. [M]

For Pulse Core Reach campaigns you may add View+ as a secondary optimization goal that drives 6-second viewthrough rates. [M] Only one type of Pulse Core content lineup can be selected per ad group. [M] Targeting additional Pulse lineups requires a new TikTok Pulse campaign. [M]

Brand safety inside Pulse: for Pulse Core the videos before and after your ad are checked by the Inventory Filter at the Limited tier; [M] for Pulse Premiere the video after your ad is checked at the Standard tier. [M]

Sources: F279, F286, F287, F282, F305, F283, F284, F314, F326, F315, F316, F288, F290, F291, F289, F292, F313, F280, F281, F285, F304, F299, F184, F185

#### Setup and scheduling rules
1. Get access (see above). [M]
2. Pick the campaign and the lineup; Max Pulse is the default content lineup. [M]
3. Schedule. Delivery starts at 12:00 AM and ends at 11:59 PM every day, in the time zone of the country or region selected in Location. [M] It can be scheduled up to 225 days ahead of the current date, for a period between 1 and 90 days. [M] Pulse Premiere has the same limits. [M]
4. Create the ad group at least 1 day before delivery starts. [M]
5. Reserve. For Pulse Core, a tentative reservation is recommended only when booking more than 30 days before the start date. [M] For Pulse Premiere you can reserve without creative by clicking Just Submit Order. [M] Premiere can also be booked by a manual insertion order contracted through a managed service with a TikTok sales representative. [M]
6. Pulse Premiere: the feed type defaults to Standard Feed [M] and the content exclusions filter defaults to Standard Inventory. [M] Creative is a video, uploaded or chosen from your library; [M] a Spark Ad can be used. [M] Pixels or third-party impression or click-tracking URLs can be added. [M]

Worked example [I]: today is day 0. The latest start date is day 225. The longest run is 90 days, so the campaign can end at the latest on about day 315. For a start on day 10, the ad group must exist by day 9.

Sources: F305, F306, F307, F308, F295, F296, F309, F310, F298, F293, F297, F194, F300, F301, F266

### 2.7 Reach & Frequency and Reach Estimator

The full treatment of reach buying is in module 20. This section covers only what touches placements and brand safety. No platform page found says how choosing one placement or another changes a reach forecast; the facts below are the conditions and limits that are stated.

#### Placement and objective constraints on reach buys
- Brand Safety Hub is available for brand auction reach, video view and community interaction buys, and the Video Exclusion List applies to Reach & Frequency and auction campaigns with brand objectives such as reach, video view and community interaction. [M]
- Lemon8 supports Auction Reach and Video Views. [M]
- Post-roll was supported for reach and focused-view objectives and is no longer available for brand auction reach and video view campaigns from March 31, 2026. [M]
- Pulse Core Reach campaigns can add View+ as a secondary goal. [M]
- Consolidating several countries into one campaign is recommended to increase reach and reduce Privacy Withheld Installs (an iOS app-install reporting limitation, covered in section 2.2). [M]

Sources: F322, F327, F323, F325, F324, F285, F328

#### Reach Estimator (brand auction)
The **Reach Estimator** forecasts how many people a brand auction campaign might reach.
- The total reach forecast works only for reach and video view objectives and requires the cost cap bidding strategy. [M]
- Forecasts cover at most 90 days, only for campaigns ending within 225 days; with no end date it assumes a 30-day campaign. [M]
- To see a forecast the first time, the ad group in a new campaign needs location, budget, bid and start date filled in. [M] It cannot modify an existing campaign, [M] though once active it updates when supported settings change. [M]
- No forecast appears when the budget is too high or too low, or under certain ad group conditions; [M] selecting the 13-17 age demographic removes it; [M] a bid much lower than the suggested bid stops it. [M]
- Forecasts may differ from the actual audience and can change over time. [M] For more predictable reach, the platform recommends the Reach & Frequency buying type. [M]
- Availability is listed by region (Asia-Pacific, Europe, Middle East and Africa, North and South America); the pages name the countries, and they are not reproduced here. [M]

Sources: F329, F330, F331, F332, F333, F334, F335, F336, F337, F342, F343, F338, F339, F340, F341

#### Reach & Frequency campaigns
To create one, select Reach as the objective and Reach & Frequency as the campaign type. [M] Facts and limits:

| Item | What the platform says |
|---|---|
| Fixed Reach / Fixed Reach Percentage | Used when your KPI is a specific reach or reach percentage. [M] |
| Dayparting | Select customers only; one consecutive hourly time period. [M] |
| Ads per ad group | Maximum of 20. [M] |
| Mid-flight changes | Pausing or editing an ad group can make the rest of the campaign deliver out of sequence. [M] |
| Flight length | Run 3+ weeks and engage users 3 times a week; avoid short flights, especially single-day, which can cause underdelivery. [M] |
| Reserve early | Early reservation is recommended to secure a lower CPM and maximize reach on the same budget. [M] |
| Reach rate | 80% or higher can cause underdelivery. [M] |

Worked example [I]: a 3-week plan at 3 engagements a week means each person is targeted about 9 times in total. With an audience of 1,000,000 people, an 80% reach rate would be 800,000 people reached, the point at which the platform warns of underdelivery.

Sources: F344, F346, F345, F347, F348, F349, F350, F351, F352

#### Pulse reservations
The Pulse reservation purchase method is one of Budget, Impressions, Reach or Reach Percentage. [M] Reach and Reach Percentage cannot be selected with Seasonal Lineups. [M] Seasonal Lineups have a frequency cap of 4 times per 1 day, enforced when the order is booked. [M]

Sources: F353, F354, F355

#### Brand-safety defaults for reach buys
Account-level Brand Safety Hub defaults for these reach buys: see section 2.5, "Which buys and placements it covers".

Sources: F321

### 2.8 Carousel and video packages specs

#### Carousel ads
A carousel is one ad that shows a swipeable set of images with music.

| Spec | Value |
|---|---|
| Images required | Between 2 and 35 images; [M] minimum shown 2, maximum shown 20. [M] The page gives both figures without explaining the gap. |
| Resolution | Horizontal 1200x628 px, square 640x640 px, vertical 720x1280 px. [M] |
| File size | Suggested 100 KB or less per image. [M] |
| Music | Required; loops during playback. [M] |
| Caption and CTA | A standard carousel allows one caption and one call-to-action for all images. [M] |
| URL | Without a catalog, one URL for all images. [M] |

Creative Library carousels:
- Must contain at least 2 images, from the library or uploaded. [M] Music can be from the Commercial Music Library or your own. [M]
- Available globally to all TikTok Ads Manager advertisers and supported across all placements and all Smart+ campaigns. [M]
- To change images or music of a saved carousel, open its three-dot menu and choose Copy to create an editable version; renaming is done with Edit. [M]
- Saved carousels can be filtered by Date Range, Source or Status and sorted by Creation Time. [M]
- AI-generated carousels: Creative assets, Auto-generated tab, Generate new, Generate carousel. [M]

Music by placement (the main trap):

| Placement | Music source |
|---|---|
| TikTok | CML or uploaded; uploads up to 10M in MP3 format. [M] |
| TikTok Ad Network | Uploaded only, up to 10M in MP3. [M] CML options are disabled in Ads Manager. [M] |
| Mixed (History source) | Mixes CML music (TikTok only) with uploaded music (both placements). [M] |

CML music plays only on TikTok, so the ad is silent on the network. [M] To avoid silent carousel ads, upload your own music. [M] For a network carousel, select TikTok Ad Network only at ad group level and upload music at ad level. [M]

Sources: F385, F387, F388, F384, F386, F389, F390, F391, F362, F363, F8, F364, F365, F177, F366, F92, F93, F94, F96, F97, F95, F98, F99

#### Commercial Music Library (CML)
The TikTok Commercial Music Library is a global library of 1 million songs for businesses. [M] Music can be filtered by usable placements, themes, genre, mood and duration. [M] Choose the campaign region first to find music available there. [M] Business Accounts see only CML sounds when adding sound to a new video. [M] Commercial Sounds from the library can be used for both organic and paid content. [M]

Sources: F78, F79, F164, F382, F267

#### Global App Bundle video and profile specs
| Item | Spec |
|---|---|
| Vertical video | 9:16, 720*1280px or larger (recommended). [M] |
| Horizontal | 16:9, 1280*720px or larger. [M] |
| Square | 1:1, 640*640px or larger. [M] |
| File types | .mp4, .mov, .mpeg, .avi. [M] |
| Duration | 5 to 60 seconds; 21 to 30 recommended. [M] |
| Bitrate | At least 516 kbps recommended. [M] |
| File size | Within 500MB. [M] |
| Profile image | 1:1; .jpg, .jpeg or .png; under 50 KB. [M] |
| App name | 4 to 40 Latin letters or 2 to 20 Asian characters; no emojis. [M] |
| Brand name | 2 to 20 Latin letters or 1 to 10 Asian characters; no emojis. [M] |
| Description | 1 to 100 Latin letters or 1 to 50 Asian characters; no emojis or special characters. [M] |

Sources: F371, F372, F373, F374, F375, F376, F377, F57, F58, F59, F60, F61, F186, F62, F63

#### Video packages, templates and interactive elements
- Video Template tool: in the Creative Library or during ad creation; categories Recommended, Ecommerce, Gaming and Trending. [M] Vertical templates work only for TikTok placements; horizontal for all. [M]
- Stickers in video packages: modifiable ones let you change text, appearance time and placement; unmodifiable ones cannot have time or placement changed. [M] With the AE Creative Plug-in, any video can be used in the template, not only as opening or end scene. [M]
- The Gesture interactive pop-up cannot appear in the first 3 seconds or the last 5 seconds of the video. [M]
- Captions and translations (Spark Ads): shown in For You, Profile and Following feeds; when translation is on, title and description are translated for Video and Carousel ads, but text burned into the creative is not. [M] They do not work for AI-generated creatives, TikTok Lite, GAB, Pangle or Live Room ads. [M]

Sources: F380, F381, F76, F102, F103, F392, F378, F7, F360, F361, F132

#### General format rules that affect placements
- Ad videos must use a standard size: vertical 9:16, square 1:1 or horizontal 16:9. [M]
- Static images must not be the primary element and must not occupy more than 50% of the video. [M]
- The landing page must function properly on the network of the targeted market, [M] and may not require viewers to download programs or enter personal information to reach the main content. [M]
- Ads or landing pages that fail the format and functionality rules may be rejected, get fewer impressions or have a higher cost-per-impression. [M]
- The display name and app name must match the product, service or app name on the landing page. [M] Ads must not show buttons, gestures or text that portray functionality the ad does not support. [M]
- In listed select markets, ad content with QR codes leading to third-party websites, including social media pages, is not allowed. [M] Some countries require more e-commerce landing page information than the standard list; if an ad is rejected for insufficient information you get a notification to add it before approval. [M]

Sources: F393, F394, F104, F356, F105, F107, F108, F271, F168, F106

### 2.9 Changes that trigger review and bulk tools

Every ad on TikTok passes a review before it can deliver. This section covers what happens when you change an ad that is already approved, how to prepare ads before they go to review, how to create or edit many ads at once, and what changes when you copy a manual campaign into the automated Smart+ format.

#### Edits to an approved ad: which ones restart review

A **review** is the platform's check that an ad follows its advertising policies. Once an ad or [**ad group**](14-glossary.md#ad-group) (the level that holds targeting, budget, schedule and bidding) is approved, some edits send it back through review and others do not. The platform's help pages publish a field-by-field table. Review is triggered by edits to the things a policy check actually looks at (who sees the ad, what the ad shows, where it sends people, how it is tracked). Edits to money and timing settings do not need a policy check. [M]

| Field you edit | Can you edit it? | Triggers a new review? |
|---|---|---|
| Campaign name | Yes | No |
| User comment | Yes | No |
| Age, location or language targeting | Yes | Yes |
| Budget and schedule | Yes | No |
| Bidding and optimization | Yes | No |
| Ad video | Yes | Yes |
| Ad display name | Yes | Yes |
| Ad text | Not supported | Not applicable (no edit, so no review) |
| Call to action | Yes | No |
| Profile image | Yes | Yes |
| Ad tracking | Yes | Yes |
| Campaign buying type | Cannot be edited | Not applicable |

[M]

What a failed review does: if the review that an edit triggered fails, the ad group is paused. [M] The mechanism matters for the decision. If you change the video or the targeting of a live ad group, delivery can stop until a new approval arrives, and a rejection pauses the whole ad group. Changing budget, schedule, bid or optimization carries no such risk, so those are the safe levers for a live campaign. [I]

Common mistakes: assuming a text fix can be made in place (ad text cannot be edited, so a new ad is needed); and changing the profile image or ad display name as a "small" cosmetic edit without expecting a fresh review. [I]

Sources: F404, F405, F406, F407, F408, F409, F410, F411, F412, F413, F414, F415, F416, F526

#### Submitting, and checking settings and previews before delivery

New ads are sent to review by clicking Submit. [M] Before that, three tools let you check what you built.

1. **View setup** lets you review and edit common settings of campaigns, ad groups and ads before delivery. It works for draft and non-draft items and for all objectives, you need access to Ads Manager to use it, and the column order you set is saved for next time. [M]
2. **Ad Preview Tool** shows how an ad will look. It is reached from the Tools tab at the top of Ads Manager. [M] An ad can be previewed with a user ID (a specific TikTok account) only after it is approved, and that preview lasts 24 hours. [M] For Smart+ campaigns you cannot choose the creative and text combination; the preview shows a sample combination. [M]
3. **Shareable preview URL** lets you send a preview to someone without Ads Manager access. It can be viewed on a desktop computer for 30 days; it does not allow tapping the call-to-action button, clicking through to the landing page or commenting; previews are free; and anyone who has the URL can open it, because it is not password protected. [M] Do not post the link anywhere you would not post the unreleased creative. [I]

**Ad link history** is a separate record. It covers pages opened from ads in TikTok's in-app browser, is reached through the Extended menu (three dots on the top bar) and then History, and keeps the last 30 days. [M]

Sources: F397, F398, F431, F432, F433, F434, F493, F540, F541, F542, F543, F546, F547, F548, F563, F564

#### Bulk Import and Export

**Bulk Import and Export** lets you create and edit ads in bulk by filling in CSV (comma-separated text) or Excel template files instead of using the Ads Manager screens. [M] The platform publishes a troubleshooting list for failed imports. The rules fall into groups.

**File and template**

- CSV files must use the CSV UTF-8 format; TikTok recommends Excel 2016 or later for preparing the sheet. [M]
- The template must belong to the account you are importing into and must be the latest version. [M]
- Do not delete or rename template columns, and the template header language must match the language setting in Ads Manager. [M]
- To find missing required fields, hover over the Excel headers, or in a CSV UTF-8 file read row two. [M]

**IDs: new versus existing items**

- Creating a new campaign: leave the Campaign ID empty. Editing ads: do not change the Campaign ID. [M]
- Adding a new ad group to an existing campaign: leave the Ad Group ID empty. [M]
- Campaign names must be unique within the account, and so must ad group names. [M]

**Formatting of values**

- Fields are case-sensitive. The Objective field needs a capitalized first letter, and budget type accepts English only. [M]
- Remove extra spaces between words. Do not include currency symbols such as $. Punctuation must use English characters, for example a comma. [M]
- Accounts using USD enter budget and bidding amounts with two decimal places. [M]
- Campaign ID and other fields must follow TikTok's formatting requirements. [M]

**Timing**

- Set the ad group Start Time later than the time you import. Worked example from the help page: for an import at 11:30 a.m., set the Start Time to 12:00 p.m. [M] The reason is that a start time already in the past cannot be scheduled. [I]

Common mistake: retyping an ID "to be safe" when editing. The two ID rules point opposite ways, empty for new items and unchanged for existing ones, so a column filled the wrong way is a typical cause of a failed import. [I]

Sources: F435, F438, F439, F440, F441, F442, F443, F444, F445, F446, F447, F448, F449, F450, F642, F643, F644, F645, F646, F647, F648

#### Smart+ in brief, and duplicating a campaign into Smart+

**Smart+** is TikTok's family of automated campaign formats, in which the platform's AI chooses more of the audience, creative combination and delivery for you. Smart+ Traffic Campaigns drive website traffic at scale, need no pixel installation or extra setup, and suit advertisers who optimize for clicks or landing page views and accept flexible audience, targeting and creative choices. [M] A Smart+ campaign can use [**Spark Ads**](14-glossary.md#spark-ads) (ads built from an organic TikTok post) or non-Spark ads, but not both in the same campaign. [M] Promotional offers work only for eligible Smart+ Traffic ads with website destinations. [M]

A Smart+ Web Campaign is made by choosing the Sales objective and Website as the Sales destination. Its placements are TikTok, TikTok Pangle (in available markets), Search and Lemon8 (in available markets); optimization goals are Value, Conversion, Landing Page View and Click; all bidding strategies are supported; suggested bid is not supported at this time. [M] Its targeting covers location, language and audience exclusion, with gender targeting only for some advertisers. [M] Non-catalog formats are non-Spark ads, Spark ads, Product Information and ad variation, and interactive add-ons including Display Cards; catalog formats are product card, product tile, ad variations, diversion (non-Spark) ads, catalog carousel and template video. [M] In a Smart+ Catalog campaign you can add up to 30 extra videos or images to the catalog creative. [M] Target ROAS (a bid that aims at a return-on-ad-spend figure) is available for Smart+ App Campaigns. [M]

**Duplicating into Smart+.** The Duplicate feature can copy both Smart+ and manual campaigns, but copying a manual campaign into Smart+ is limited to select customers and is rolling out gradually (as of December 2026). [M] Because Smart+ is a different structure, some settings carry over and some are changed or dropped.

| Topic | What happens when you duplicate a manual campaign into Smart+ |
|---|---|
| Objective behavior | Sales and app objectives: the copy is upgraded to Smart+ by default and keeps its settings. Lead generation: a pop-up lets you upgrade to Smart+ or duplicate as a manual campaign. [M] |
| Name | The copy is named "Copy 1 of" plus the original name by default. [M] |
| Bidding in a campaign with campaign budget optimization (CBO, where one campaign-level budget is spread over ad groups by the system) | All ad groups must share the same bidding strategy, bid amount and optimization goal. [M] |
| Bidding without CBO | All ad groups must use the same bidding strategy. [M] |
| Budget | The campaign budget is removed only for non-CBO campaigns. A CBO campaign with several ad groups must have the same budget type in all ad groups, or an error appears. CBO settings are reset, so you must complete and review them. [M] |
| Optimization location | In a CBO campaign all ad groups must use the same one; otherwise the field is left blank. [M] |
| Age | If the manual minimum age is 25 or higher, Smart+ uses 25+; otherwise it defaults to 18+. [M] |
| Targeting structure | Prospect and Retarget structure is not available on upgraded Smart+ unless you switch to manual targeting. Additional audience settings appear only after you manually switch to manual mode. A Smart+ campaign stays in automatic mode by default. [M] |
| Split test | The split test setting is cleared. [M] |
| Instant Page | TikTok Instant Page ad groups are not copied. [M] |
| Catalog | If Use Catalog was on, the catalog stays the same. [M] |
| Tracking | Upgraded Smart+ campaigns have a different set of available macros (placeholders such as a campaign ID that TikTok fills in) and parameters for UTM tracking. [M] |

Worked example of the budget rule: a non-CBO manual campaign with a 50 USD daily budget per ad group loses its campaign budget when copied; a CBO campaign with one ad group on a daily budget and another on a lifetime budget fails with an error until both use the same budget type. [I]

What this drives: before duplicating, align bidding strategy (and for CBO also bid amount and optimization goal) across ad groups, and decide whether you need Prospect and Retarget, since you lose it unless you switch to manual targeting. [I]

Sources: F399, F400, F401, F402, F403, F417, F418, F419, F420, F421, F422, F423, F424, F425, F426, F427, F428, F429, F430, F437, F458, F459, F460, F461, F462, F463, F464, F465, F466, F467, F536, F537, F538, F539

### 2.10 iOS 14 performance and reporting

Since Apple's iOS 14.5 release, iPhone apps can measure ad results only through Apple's privacy framework, **SKAdNetwork** (SKAN): Apple, not the advertiser, sends back a limited, delayed install and conversion signal. TikTok therefore offers **iOS 14+ dedicated campaigns**, a campaign type built around SKAN reporting, with its own limits and its own metrics. Detail on app measurement sits in module 09; this section covers what an advertiser must know to run and read these campaigns. [M] [I]

#### Setup before launch

A **mobile measurement partner** ([**MMP**](14-glossary.md#mmp)) is a third-party tool that records installs and in-app events and attributes them to ads. For iOS 14+ dedicated campaigns:

1. Update your MMP SDK (the code library in your app) to a version that supports the SKAdNetwork API. [M]
2. Complete the conversion value configuration in the MMP's own interface. [M]
3. Send TikTok all data from your MMP, including unattributed data. [M]
4. For a campaign on the TikTok Ad Network (the placement formerly called Pangle), confirm that your measurement partner can support the required reporting setup, and check your available iOS dedicated campaign quota first. [M]
5. Use MMP tracking URLs, which TikTok recommends for understanding ad performance. When an MMP is used, click and view behavior is reported from data passed to the MMP through tracking URL integrations, and a campaign's tracking URL can also be set up directly in Events Manager. [M]

#### Campaign quota

The platform limits how many iOS dedicated campaigns one app can have, because SKAN allows only a small number of distinct campaign identifiers per app. [I]

- Each iOS app can have up to 30 iOS dedicated campaigns in total, and up to 15 of those can be for the TikTok placement. The quota is counted separately per iOS app, and it is limited per app, not per campaign. [M]
- Creating several campaigns for the same app, objective and placement can use up quota quickly. Pause or remove unneeded iOS dedicated campaigns before creating new ones. [M]
- To work within the limit, group countries together and consolidate similar audiences that have similar bids or performance. [M]
- The multi-ad group feature allows up to 5 ad groups per dedicated campaign. [M]

Worked example: with the 15-campaign cap for the TikTok placement, an app that already runs 15 TikTok-placement campaigns cannot create a sixteenth; and since only 15 of the 30 may be TikTok placement, at least 15 of a full quota of 30 must belong to other placements. [I]

The help page titled "Performance & reporting considerations for iOS 14 dedicated campaigns" (last updated August 2026) states a lower figure: up to 15 iOS 14+ dedicated campaigns with up to 5 ad groups each per iOS app. The page "About iOS 14 dedicated campaign quota updates" (last updated September 2026) states 30 in total with 15 for the TikTok placement and 15 for the TikTok Ad Network. [M] Neither the quota page nor the other states which applies in every case, so plan on the lower figure (15 campaigns, 5 ad groups) when unsure. [I] The two pages are worded differently; the quota page also states that one iOS dedicated campaign with automatic or eligible placement lowers the remaining quota for that app by one for TikTok and by one for TikTok Ad Network [M] ([source](https://ads.tiktok.com/resources/help/article/about-ios-14-dedicated-campaign-quota-updates?lang=en)). [M]

#### Bidding and timing

- TikTok recommends the Maximum Results strategy (spend the budget to get the most conversions) for the highest conversion volume within budget. Maximum Results does not optimize toward a target CPA (cost per action), because performance is expected to fluctuate. [M]
- SKAN conversions can be delayed by a random period of up to 72 hours before reporting. SKAN view-through attribution counts only impressions longer than 3 seconds, and its window defaults to 24 hours and cannot be changed. [M]
- SKAN 4.0 has 3 attribution windows, reporting up to 35 days. [M]
- Avoid campaign adjustments for the first 72 hours after launch and after each later adjustment. Then wait an additional 72 hours before judging overall performance, so all SKAN conversion post-backs arrive. [M]

Worked example [I]: launched Monday 09:00, no edits until Thursday 09:00; judging overall performance an additional 72 hours later is Sunday 09:00 (this assumes the extra 72 hours start when the first 72 end; the page does not say). Any edit on Thursday restarts the 72-hour no-adjustment period. Module 09 cites another page (best practices for in-app event optimization on Pangle) that says to limit changes for the first 7 days; the pages differ, and the longer wait is the safer choice when unsure. [I]

Common mistake: judging a campaign on day one from low SKAN counts. Part of the data has simply not arrived yet. [I]

#### Reading the reports

- Ads Reporting has three SKAN metrics for these campaigns: Conversion (SKAN), CPA (SKAN) and CVR (SKAN). They are available at account, campaign, ad group and ad level. SKAN conversions are modeled only at ad group and ad level. [M]
- Geo, gender, OS and age breakdowns of SKAN metrics are not available. [M]
- Dedicated campaign reporting in Ads Manager uses SKAN data only, so it can differ from MMP reports. [M]

#### Other items filed with this topic

- **Captions and translation for Spark Ads** are available for all campaign objectives. Ads already using Translate and Dub have the feature disabled. You can request an opt-out for specific ads (Ad Account ID plus the Ad IDs) or the whole account (Ad Account ID alone); requests are processed periodically and apply from the next campaign. [M]
- **App event optimization (AEO)**: AEO Once counts only the first purchase per person; AEO Every attributes all purchases by a person within a 7-day window. Cost Per Purchase and ROAS (return on ad spend: revenue divided by ad spend) are the primary KPIs for both. [M]
- **Web value-based optimization (VBO)** optimizes for the Purchase event, with the Value goal and bid strategies Highest Value and Minimum ROAS. It supports Android and iOS, campaign budget optimization, and is available in all markets with auction ads. [M]
- **Target ROAS (app)** lets you choose Day 0 or Day 7 ROAS, with conversion windows of 7-day click, 7-day engaged view or 1-day view, and suits advertisers who prioritize hitting a specific ROAS. Purchase Value and Ad Revenue Value Target ROAS are available globally by targeting location. [M]
- **Recommended Card**, an automatically generated end card, is available on iOS only. [M]
- Ad captions must match the image or video, with no spelling or grammar mistakes or incorrect symbols among letters. [M]
- TikTok for Web and TikTok Lite are available only in certain markets. [M]
- The Creative Library page holds videos, images, Spark Ads, Instant Forms and Add-ons with performance insights. [M]

Sources: F451, F452, F453, F454, F455, F456, F457, F468, F469, F470, F471, F472, F473, F474, F475, F476, F477, F478, F479, F480, F481, F482, F484, F485, F486, F487, F488, F483, F489, F490, F491, F492, F494, F495, F496, F497, F498, F500, F501, F508, F509, F512, F513, F514, F515, F525, F555, F556, F557, F558, F559, F560, F561, F562, F650, F651

## 3. Practitioner evidence

#### Placements (opinion from trade press)
One trade-press analysis (not a test) argues against always-on first-in-feed placement.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| EMARKETER, trade press, 2026-03-24 | Advises against making first-in-feed ad placement an always-on tactic because it can irritate users. | Opinion; no test data. | No platform page found discusses viewer irritation; the platform's Pulse and Reach & Frequency pages recommend reserving and limiting frequency in other ways (sections 2.6, 2.7). |

Sources: F122

## 4. Field hypotheses (untested)

#### Placement controls (creator video claims, to test)
These come from video creators' tutorials, relayed through an AI notebook tool; treat them as claims to check in your own Ads Manager.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video: "How To Turn Off Pangle On TikTok Ads (EASY 2025)" | Automatic placement is the default and includes Pangle; switching to manual lets you exclude network placements. | Open a new ad group and read the Placement setting. | Matches the platform's Smart+ and manual placement pages (section 2.2). |
| Same video | Unchecking Pangle under manual options stops ads running on that inventory. | After launch, read delivery by placement or the media transparency report. | Consistent with the official route (non-Smart+ campaign, manual placements); the exact click path is not on a page found. |
| Video: "How to Turn Off Pangle On TikTok Ads [2025 FULL GUIDE]" | Automatic includes Pangle by default, so switch to select placement. | As above. | Matches. |
| Same | The option to deselect Pangle may be hidden under advanced placement settings, depending on account region. | Check in accounts of different regions. | No platform page found says this. |
| Same | After editing a campaign, check the preview to confirm Pangle is still deselected. | Compare placement before and after an edit. | No platform statement; note that edits can trigger review. |
| Same | Disabling Pangle limits spend to TikTok-owned apps such as TikTok and CapCut. | Check delivery by app. | Partly conflicts in spirit with the platform listing CapCut inside Global App Bundle as a separate option; test. |
| Video: "The NEW way to run TikTok Ads in 2026" | You can select TikTok and turn off other platforms such as Lemon8. | Look for the Lemon8 option in the placement list. | Consistent with Lemon8 being a regional placement. |
| Same | Advanced placement settings can turn off or allow user comments, video downloads and sharing. | Look for these toggles under placement settings. | A platform page states that comments on an ad group are turned off with the User comment toggle in the Placements advanced settings [M] ([source](https://ads.tiktok.com/resources/help/article/how-to-turn-off-comments-for-an-ad-group?lang=en)); no page found lists the video download and sharing toggles. |
| Video: "TikTok Ads Awareness Campaign Tutorial (Reach & Brand Awareness 2026 Guide)" | Comments, downloads and sharing should generally stay enabled (opinion). | A/B test with them on and off, if available. | No platform statement. |
| Same | A Reach campaign placement can be set to TikTok only, not CapCut or Pangle. | Check the Reach campaign placement options. | Platform pages say eligible placements vary by objective and country. |
| Video: "TikTok Ads Traffic Campaign Tutorial (Step-by-Step Beginner Guide 2026)" | Automatic placement for traffic campaigns defaults to TikTok, Global App Bundle and Pangle; manual lets you deselect Pangle and CapCut/Fizzo. | Compare with the Smart+ Traffic Campaign page, which names TikTok, Lemon8 and the network. | Differs in wording from the Smart+ Traffic page, which lists Lemon8 and does not give Global App Bundle; the setups may differ. |
| Same | Global App Bundle options include CapCut and Fizzo. | Open the placement list. | Matches the platform's page. |

Sources: F123, F124, F170, F171, F172, F173, F206, F125, F126, F127, F128, F174, F175, F176, F129

#### Inventory filter and exclusion lists (creator video claims, to test)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video: "TikTok Ads Exclusion Lists" | The inventory filter has limited, standard and expanded levels. | Open the hub. | Matches. |
| Video: "TikTok Ads Awareness Campaign Tutorial" | Standard keeps ads away from adult content and policy-violating videos. | Review the tier table. | Platform removes policy-violating content at every tier. |
| Video: "TikTok Ads Exclusion Lists" | Exclusion list settings apply to the whole account across objectives. | Check a new campaign. | Matches. |
| Same | Vertical sensitivity controls block ads next to controversial or negative content in an industry, not the whole vertical. | Not directly testable. | A platform page states that in the Vertical sensitivity step you select a vertical to exclude sensitive content related to it that you want to avoid showing ads next to [M] ([source](https://ads.tiktok.com/resources/help/article/about-vertical-sensitivity?lang=en)); no page found says it does not block the whole vertical. |
| Same | Profile exclusions need usernames without the @ symbol. | Try both. | No platform page found says this. |
| Same | Changes must be saved with the save button at the bottom of the page. | Edit and leave without saving. | No platform statement. |
| Same | Exclusion lists live in Brand Safety Hub under tools and settings; you can upload a template or block channels and videos manually. | Follow the path. | Matches the Tools, Settings, Brand safety hub route. |
| Same | Video exclusions apply only to brand-safety-eligible placements across the account. | Compare placements. | Consistent with the placement coverage above. |
| Same | Video exclusions need the long numerical video ID from the video URL. | Copy from a video link. | Matches that lists take video IDs. |

Sources: F207, F208, F244, F245, F246, F247, F276, F277, F278, F396

#### Judging test results early
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| One practitioner (date not stated) [S] | Test ad groups can be judged to keep or kill 9 to 24 hours after launch. | Run identical test ad groups, note the early verdict at 9 to 24 hours, and compare with results after the full waiting period above. | A personal tactic, not TikTok guidance. TikTok advises no adjustments for 72 hours after launch or after each change for iOS 14+ dedicated campaigns. |

Sources: F480

## 5. What is not known

- Banner image sizes for the TikTok Ad Network are on the platform's page but were not captured here. [M]
- The per-tier content tables of the Inventory Filter (which topics each of Expanded, Standard and Limited removes), the default tier for auction campaigns, and any measured effect of each tier on reach or cost are not stated on any page found.
- Whether the "Advertising on TikTok Ads Manager" list of four placements (including Post-roll) is out of date is not stated; the post-roll page says it is gone for brand auction reach and video view campaigns from March 31, 2026.
- The line on the "TikTok placement" page about objectives does not name which placement it covers.
- The iOS dedicated campaign limit: one page says 11, another 15; a platform page states that dedicated iOS 14 or later campaigns are limited to 15 campaigns and 5 ad groups per campaign for each iOS SKAN 3.0 and 4.0 app [M] ([source](https://ads.tiktok.com/resources/help/article/bidding-optimization-considerations-ios14?lang=en)); the page giving 11 is not shown and the pages are not reconciled.
- The full category list for Category Exclusion, and any total-size cap on the Video Exclusion List, are not published on pages found (per-addition limits only).
- JazzCash figures: the baseline for "4 times" and "2 times" is not given; results come from one advertiser.
- How the choice of placement changes Reach Estimator forecasts is not published.
- Possible values returned by the __PLACEMENT__ macro are not listed.
- Pulse "brand safety rate" definition and measurement method are not given.
- Creator-video claims in the tables above are awaiting verification in a live Ads Manager account.
- No platform page found says whether a failed review after an edit can be resubmitted in place or needs a new ad, or how long a triggered review takes (no page gives a time specific to edit-triggered review; the general figure is most ads within 24 hours, see module 01).
- The two iOS quota pages differ (15 campaigns with 5 ad groups each, versus 30 in total with 15 for the TikTok placement); no page found says which applies when.
- No page found says whether the extra 72-hour wait before judging starts when the first 72-hour period ends or at launch.
- Duplicating into Smart+ is limited to select customers; no page found lists who qualifies or when it reaches all accounts.
- Smart+ preview cannot show a chosen creative and text combination, and no page found says how to preview every combination.

## 6. Check yourself

1. You create a Smart+ Traffic Campaign and want to remove the partner apps. Can you?
   **Answer:** No. A Smart+ Traffic Campaign always includes all eligible placements and does not allow selecting specific ones. To exclude the TikTok Ad Network, create a non-Smart+ campaign and select placements manually. Duplicating an ad group is no workaround.
2. What does "Automatic placement" not mean?
   **Answer:** It does not mean every placement at once. The system balances budget across eligible placements so no single placement gets 100% of it, so a weak placement can still take a share.
3. Why is the placement choice and the inventory filter described as two separate decisions?
   **Answer:** Placement decides where the ad runs. The filter decides what content sits next to it. Brand safety is set in its own section, not in placement settings.
4. Your account default is Limited, one ad group was set to Standard, and you later change the account default to Expanded. What does each ad group run at?
   **Answer:** The ad group set to Standard keeps Standard, because ad group choices can override account defaults. Existing ad groups are not changed by a new account-level control.
5. A brand wants to block 450,000 specific videos. How many additions does that need, and where is the list edited?
   **Answer:** Three (at most 200,000 per addition: 200,000 + 200,000 + 50,000). The list can be seen during ad group setup but is edited only in the Brand Safety Hub.
6. Why can the block list not protect you from unsuitable content next to your ad inside the TikTok app?
   **Answer:** It manages only TikTok Ad Network publisher apps, by bundle ID. For brand-safe placement inside TikTok the platform points to the Brand Safety Hub. Using it can also reduce impressions and performance.
7. A vendor reports fewer impressions than Ads Manager. What should you check before assuming a delivery problem?
   **Answer:** Whether part of the delivery ran on a placement the vendor cannot see, such as the TikTok Ad Network, CapCut, Lemon8 or Search. Third-party coverage there may be limited.
8. A carousel ad runs on the TikTok Ad Network with music chosen from the Commercial Music Library. What happens, and what is the fix?
   **Answer:** It plays silently, because that music plays only on TikTok. Upload your own MP3 music, and select TikTok Ad Network only at ad group level.
9. Which edits to an approved ad send it back to review, and which are safe on a live campaign?
   **Answer:** Age, location or language targeting, the ad video, display name, profile image and tracking trigger a new review. Budget, schedule, bidding and optimization, call to action and campaign name do not. A failed triggered review pauses the ad group.
10. You launch an iOS 14+ dedicated campaign on Monday at 09:00 and see few conversions on Tuesday. Is it failing?
    **Answer:** Not necessarily. SKAN conversions can be delayed by up to 72 hours, so the platform advises no changes for 72 hours and an additional 72-hour wait before judging overall performance.

## 7. Connects to

- [03 — Campaign structure](03-campaign-structure.md): placement is an ad group setting below the objective, and the objective cannot be changed after creation.
- [05 — Audiences](05-audiences.md): targeting differs by placement (for example, Interest Targeting is not supported on the network), and edits to targeting trigger review.
- [06 — Creative](06-creative.md): formats, carousel music and video specs depend on the placement.
- [09 — App](09-app.md): iOS 14 dedicated campaigns, SKAN reporting and MMP setup.
- [13 — Policy and privacy](13-policy-privacy.md): review rules and the policy checks behind edit-triggered review.
- [20 — Awareness and reach](20-awareness-reach.md): Reach & Frequency, the Reach Estimator and brand auction reach buys.
