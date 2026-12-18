# 21 — Traffic and engagement

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-18 (Bid Cap dated, T-08; see section 8); earlier: 2026-12-17 (catch-all blocks folded into their topics, no statement changed; see section 8); earlier: 2026-12-05 (1 statement that said something was not known corrected from platform pages)

**Where this sits:** This module covers the Consideration objectives, the middle of the funnel, where the goal is to get people to visit a page you own or to join your TikTok account, rather than to buy straight away. It builds on how campaigns and bids are set up and leads into creators, branded content and reporting.
**Read first:** [03 — Campaign structure](03-campaign-structure.md), [04 — Bidding and budget](04-bidding-budget.md)
**After this you can:**
- Choose between Traffic, Community Interaction and neighbouring objectives for a given business goal.
- Set up a Traffic campaign, pick clicks, landing page views or engaged sessions as the goal, and read the cost at each step.
- Tag ad links with UTM parameters correctly so your analytics shows which ad sent each visit.
- Run a follower or profile-visit campaign with Spark Ads and measure follower growth.
- Upgrade an account to an Organization Account and give team members the right roles without breaking anything.

## 1. The idea in plain words

Imagine you own a small online shop and you want more people to look at it. Selling directly is one option, but many shoppers are not ready to buy the first time they see you. They need to arrive, look around, and come back. So you ask TikTok for a different kind of result: not purchases, but visitors.

You build a Traffic campaign and tell TikTok where the visitors should go. Then you choose what the system should hunt for. It can look for people who tap the ad, for people whose page actually opens, or for people who really stay and look around. Each choice is stricter than the last, so each costs more per result but brings in a more serious visitor. A good habit is to compare them with a small test rather than guess.

Meanwhile you want the shop's TikTok account to have an audience of its own. For that you run a different kind of campaign that promotes an existing post and aims at followers or profile visits. It can only use posts that already exist, so the ad you run is really your best organic content given extra reach.

Behind both sit some practical chores that decide whether the numbers can be trusted. The links in your ads need labels so your analytics tool can tell TikTok visitors from everyone else. The account running the posts may need to belong to the company instead of one person, with the right team members holding the right roles. And a few rules about what you may and may not promote shape what you can run at all.

If these chores are skipped, the campaign still spends money, but you cannot tell what it produced. This module shows you how to choose the goal, how the money is charged, how to label visits, and how to set up the accounts so you can read the results with confidence.

### Key terms used in this module

- [**objective**](14-glossary.md#objective): the one outcome you tell Ads Manager a campaign should produce; it limits every later choice, and the platform groups objectives into Awareness, Consideration and Conversion. [M]
- [**Traffic**](14-glossary.md#traffic): a Consideration objective that sends people to a destination on your website or in your app. [M]
- [**Community Interaction**](14-glossary.md#community-interaction): a Consideration objective with two optimizations, Follower and Page visit, which runs only on Spark Ads. [M]
- [**optimization goal**](14-glossary.md#optimization-goal): the specific event the delivery system tries to find more of for your budget, such as clicks or engaged sessions. [M]
- [**bidding method**](14-glossary.md#bidding-method): the rule that decides what you are charged for (impressions, clicks or views); it is separate from the bid strategy. The platform lists CPM, oCPM, CPV and CPC. [M]
- [**oCPM**](14-glossary.md#ocpm): optimized CPM; you are billed per 1,000 impressions, but delivery is aimed at people likely to take your target action. [M]
- [**CPC**](14-glossary.md#cpc): cost per click; delivery aims for a cost per click as close as possible to your bid. [M]
- [**CPV**](14-glossary.md#cpv): cost per view; a charge can occur on a view of at least 6 seconds or an interaction within the first 6 seconds. [M]
- [**Maximum Delivery**](14-glossary.md#maximum-delivery): a bid strategy needing no bid amount; it spends the ad group budget to get as many results as possible, and TikTok recommends it to start Traffic campaigns. [M]
- [**Bid Cap**](14-glossary.md#bid-cap): a bid strategy where you set the highest cost per result you will bid, which limits what the system can spend per result. [M]
- [**landing page view**](14-glossary.md#landing-page-view): a visitor whose browser actually loads the destination page, not merely someone who clicked. [I]
- [**engaged session**](14-glossary.md#engaged-session): a visit where the person stays on a page at least 10 seconds or takes another action such as clicking or moving to another page. [M]
- [**UTM parameter**](14-glossary.md#utm-parameter): a short label added to a web address, as a key/value pair after a "?", so an analytics tool can tell which ad or platform sent a visit; values are case-sensitive. [M]
- [**deeplink**](14-glossary.md#deeplink): a link that opens a specific screen inside an app; a deferred deeplink does the same after the person installs the app. [M]
- [**preloading**](14-glossary.md#preloading): the visitor's browser starts downloading your site's content before the visitor opens it; TikTok does not charge for traffic it produces. [M]
- [**Spark Ads**](14-glossary.md#spark-ads): ads that run an existing organic TikTok post, your own or an authorized creator's, instead of a new ad-only video. [M]
- [**follower**](14-glossary.md#follower): a TikTok user who chose to follow your account, so your future posts appear in their Following feed. [I]
- [**profile visit**](14-glossary.md#profile-visit): a view of your account's profile page. [I]
- [**Business Account Audience**](14-glossary.md#business-account-audience): a group of people who interacted with your organic profile, usable for retargeting; TikTok recommends at least 10,000 followers before using it. [M]
- [**Organization Account**](14-glossary.md#organization-account): an account type owned by a company rather than a person, with member roles; after the 15-day trial the update cannot be undone. [M]
- [**Instant Page**](14-glossary.md#instant-page): a fast-loading page that opens inside TikTok after a click. [M]
- [**comment rate**](14-glossary.md#comment-rate): the share of ad views that produce a comment. [M]

## 2. Mechanics

### 2.1 Choosing between Traffic, Community Interaction and others

#### What an objective is and how the options are grouped
An advertising **objective** is the single outcome you tell TikTok Ads Manager (the TikTok web tool where you build and manage ads) you want a campaign to produce. Every later choice, such as what the system optimizes for, how you are charged and what creative formats are offered, depends on it. The help pages say Ads Manager sorts objectives into three categories: Awareness, Consideration and Conversion. [M]

The objectives that matter for this module, as the help pages describe them as of December 2026: [M]

| Objective | Category | What it is for (platform wording, paraphrased) |
|---|---|---|
| Reach | Awareness | Show the ad to the largest number of people. |
| [**Traffic**](14-glossary.md#traffic) | Consideration | Send people to a destination on your website or in your app. |
| Video views | Consideration | Get more views and engagement on video ads. |
| [**Community Interaction**](14-glossary.md#community-interaction) | Consideration | Grow followers, get profile visits, get page visits, or promote a LIVE stream. |
| Branded Mission | Consideration | Get more engagement through collaborative solutions. |
| Sales | Conversion | Sell products from a TikTok Shop, website or app. |
| App promotion | Conversion | Get people to install the app and take actions in it cost-effectively. |

Sources: F15–F18, F65, F131–F132, F313

#### Optimization goals available under the two objectives this module covers
An **optimization goal** is the specific event the delivery system tries to find more of for a given budget. The help pages list these: [M]

| Objective | Optimization goals named on the help pages |
|---|---|
| Traffic, website destination | Clicks, landing page views, engaged sessions (the three are covered in 2.2 and 2.4). |
| Traffic, app destination | You decide whether to include people who already have the app. Previous app installers can be targeted as a Custom Audience in the Audience section of the ad group. |
| Community Interaction | Two optimizations: Follower and Page visit. |

Sources: F7, F19, F38, F354

Page visit optimization has its own list of target pages. One help page lists Profile, Hashtag, Playlist and Music Pages for it; a second page lists those four plus Branded Effect and Instant Pages. The two pages differ and neither says which is current, so check the options your Ads Manager account shows. [M]

Sources: F134, F314

#### When to pick which
The help pages do not give a single decision table, so the following is assembled from what each objective is defined to do. The mapping itself is explanation [I]; the individual statements are platform statements [M].

| Your business goal | Objective to consider | Why (mechanism) |
|---|---|---|
| People should visit a page you own (website, store page, app) | Traffic | The objective is defined as sending people to a website or app destination. [M] |
| People should leave contact details in a form | Lead Generation with the Web Form option | TikTok's own case study recommends this pairing to drive traffic, engage leads and increase conversions. [M] |
| Grow your TikTok account's followers or profile visits | Community Interaction | The two optimizations are Follower and Page visit. [M] |
| Maximum people seeing the ad | Reach | Reach is defined by maximum exposure. [M] |
| Purchases from a catalog or shop | Sales | Sales is the Conversion objective for selling products. [M] |

Two more points from the help pages:
- Traffic campaigns can run alongside lower-funnel conversion campaigns, which can potentially lead to higher ROAS (return on ad spend: revenue divided by ad cost). The page says "potentially"; it gives no measured lift. [M]
- Set up the TikTok Pixel (a small piece of code on your website that reports visitor actions back to TikTok) to measure website traffic and to build custom and lookalike audiences. [M]

Sources: F1, F2, F12, F17, F18, F19

#### Features that are limited to some objectives
- **Story Selection** (an interactive add-on): available for Reach (Reach and Frequency, and Auction), 6-second Focused View, and, by allowlist only, Traffic and App Promotions. [M]
- **Creative Selection** (a flow that recommends creative groups): supports App, Lead, Sales and Traffic objectives and Brand Auction objectives including Reach, Video views, Community interaction and Brand consideration. [M]
- **Dynamic CTA** (the system picks the call-to-action button text): used by Auction Reach, manual Video views and Traffic campaigns. [M]
- **Deeplinks** (links that open a specific screen inside an app): the rules differ by operating system and are in 2.2. [M]

Sources: F3, F5, F20, F40, F41

#### Lead delivery troubleshooting
Three integrations send form leads onward, and all follow one rule: only leads collected after the integration was completed are delivered; earlier leads are not synced. [M]
- LeadsBridge: the bridge must be Active for leads to arrive. [M]
- Webhook: to find missing leads, compare when they were collected with the form's subscription time. [M]
- Zapier: the Zap must be switched On. The Zapier panel (an iframe) should be loaded in Google Chrome, and it can take more than 10 seconds to load. [M]

Sources: F424–F432

#### Common mistakes
- Treating Community Interaction as a Traffic variant: it is a separate objective that runs only on Spark Ads (see 2.5 and 2.7). [M]
- Picking Traffic for a purchase goal. Traffic is a Consideration objective; Sales is the Conversion objective. [M]
- Assuming every objective is available everywhere. Consideration objectives are Ads Manager only (see 2.8). [M]

Sources: F18, F32, F133

### 2.2 Traffic campaigns

#### What a Traffic campaign does and how it is built
A Traffic campaign sends people from the ad to a destination you name. The help pages describe a destination as a website or an app. For website traffic, a Smart+ Campaign option (TikTok's automated campaign setup, where the system makes more of the choices for you) can automate campaign creation. [M]

TikTok sets these controls at the ad group level (an ad group is the middle layer of a campaign, between the campaign and the individual ads): placements, ad details, audience, budget, schedule, bidding method and delivery type. [M] The Campaign tab in Ads Manager then reports results for campaigns, ad groups and ads. [M]

Sources: F39, F78, F80

#### How the system optimizes: clicks, landing page views, engaged sessions
The same ad budget can be pointed at three different events, each further along the visitor's path. The help pages recommend a split test (running the same ads against each other with only one thing changed) between clicks, landing page views and engaged sessions to learn which works best for you. [M]

| Optimization goal | What it counts | Starting-point guidance from the help pages |
|---|---|---|
| Clicks | People who click the ad link. | Start here for a short consideration cycle, with efficiency as the goal. |
| [**Landing page view**](14-glossary.md#landing-page-view) | A visitor whose browser actually loads the destination page, not just someone who clicked. The help pages' use of the term is consistent with this; the definition here is plain-language explanation [I]. | Start here for a short consideration cycle, aiming for a low bounce rate (visitors who leave without doing anything) and deep engagement. |
| [**Engaged session**](14-glossary.md#engaged-session) | A visit where the person stays on a page at least 10 seconds or takes another action such as clicking or moving to another page (details in 2.4). | Start here for a long consideration cycle, aiming for a low bounce rate and deep engagement. |

The help pages' wording puts both Clicks and Landing page views under "short consideration cycle" and Engaged sessions under "long consideration cycle". The reason is not given on the pages. The reading that fits is that a longer buying decision rewards visitors who spend time, while a quick decision mostly needs people to arrive [I]. [M]

Sources: F6, F7, F127, F128

#### Worked example: cost per landing page view
Every click does not become a landing page view. A visitor can click and leave before the page loads, so the cost of a loaded page is higher than the cost of a click. The numbers below are invented for illustration [I].

1. Spend: $500. Impressions: 20,000. CPM (cost per 1,000 impressions) = 500 / 20,000 × 1,000 = $25. [I]
2. Clicks: 400. CTR (click-through rate, clicks divided by impressions) = 400 / 20,000 = 2%. CPC (cost per click) = 500 / 400 = $1.25. [I]
3. Landing page views: 300. Landing page view rate = 300 / 400 = 75% of clicks. Cost per landing page view = 500 / 300 = about $1.67. [I]
4. Engaged sessions: 180. Engaged rate = 180 / 300 = 60% of landing page views. Cost per engaged session = 500 / 180 = about $2.78. [I]

Reading the example: the same $500 gives a $1.25 click, a $1.67 loaded page and a $2.78 engaged visit. Cost rises at each step because fewer people pass each step. Comparing campaigns by cost per click alone would hide the 25% of clicks that never loaded the page. [I]

#### Recommended starting settings
The help pages' best-practice list for new Traffic campaigns: [M]
1. Begin with the Maximum delivery auto-bidding strategy (explained in 2.3).
2. Mix static image and video creatives.
3. Where eligible, let a promotion show in the call-to-action button so the offer is visible in the first frame.
4. Run the campaign for the full duration of any promotion.
5. Manual bid adjustments can sometimes worsen CTR and raise CPC, so start with an automated strategy.

Sources: F8, F9, F10, F11, F88

#### Promotional offers on Smart+ Traffic ads
A promotional offer is a discount shown on the ad. The help pages give these rules (as of December 2026): [M]

| Rule | Detail |
|---|---|
| Availability | Only eligible Smart+ Traffic ads with a website destination. |
| Offer types | Percentage off, cash off, free shipping, discount range; varies by market. |
| Format | Image ads are not yet fully supported, so use video. |
| Limits | Cannot be combined with multi-link ads or product tags from a connected store. Up to 35 offers can be selected for one ad. |
| Eligibility for delivery | Only offers you manually select are eligible. TikTok may also pull in offers previously set for the same destination URL. |
| Where to add | In the Ad Creative section, click Add in the Add Promo Code or Offer section. |
| Shared offers | One offer can serve several campaigns, so editing or deleting it can change ads already using it. After editing, confirm that it still fits every ad that uses it. |
| Shopify | With an authorized Shopify integration, Shopify discount information may pre-fill the offer module. |
| Preview | The ad preview may use a generic template, so final delivery can look different after review and format selection. |

Sources: F52–F60, F152, F265, F334

#### Deeplinks and tracking links
A **deeplink** sends someone straight to a specific screen inside an app instead of the app's home screen. A **deferred deeplink** does the same for a person who does not yet have the app: they go to the app store first, and then to the specific content page after installing. [M] Support depends on the phone's operating system: [M]
- Android and iOS 14 or lower, dedicated campaigns: deeplinks are supported for Reach, Video Views, Traffic (App destination, and website Traffic only for CPC), App Retargeting, and catalog-based Product Sales for App Retargeting.
- iOS 14.5 and later, dedicated campaigns: deeplinks are supported only for website Traffic at CPC.

Sources: F40, F41, F324

#### Instant Pages
An Instant Page is a fast-loading page that opens inside TikTok after a click. The help pages' best practices: videos should auto-play and should not repeat the ad's video; each carousel image should carry a landing page link; pin the call-to-action button to the bottom so it stays visible; the recommended carousel image size is 612 x 408 px; the ideal video is two minutes or less, with a maximum file size of 100 MB. Video gallery is an Instant Page type that is rolling out in phases. [M]

Sources: F66, F72, F73, F74, F279, F346

#### Landing page rules and preloading
- Advertisers must disclose all data collection, sharing and use on their landing page through a privacy policy. [M]
- **Preloading** means a visitor's browser starts downloading your site's content before the visitor opens it, which shortens load time. TikTok does not charge for traffic produced by this service. The help page expects it to add only about 10 extra visits per day, and the traffic still comes from the ad group's targeted locations. A large rise from other regions may not be caused by preloading. [M]

Sources: F27–F30, F67, F316

#### Placements and keyword quality
- Following Feed is added automatically when For You Feed is selected, and you cannot opt out in Ads Manager. [M]
- The TikTok Ad Network (Pangle) placement is chosen when the ad group is created and cannot be changed later. Playable Ads run only on Pangle. A Block List excludes specific media placements on Pangle. [M]
- Targeting (audiences, demographics, interests and behaviors, device) is set at the ad group level. [M]
- For search ads, the keyword quality search volume label has three values: High, Medium and Low. If no label shows for your industry, aim for at least 1 million monthly searches per ad group. When the label is Medium or Low, add at least 20 relevant keywords and avoid vague or irrelevant ones. Broad match is the suggested default match type. [M]

Sources: F359, F360–F363, F400, F408–F410

#### Common mistakes
- Comparing campaigns on cost per click when they optimize for different events: the cost per result is only comparable for the same event. [I]
- Changing manual bids early: the help pages warn this can lower CTR and raise CPC. [M]
- Stopping a Traffic campaign before a promotion ends. [M]

Sources: F11, F88

### 2.3 Bidding methods

#### What a bidding method is
A **bidding method** is the rule that decides what you are charged for: impressions, clicks or views. It is separate from the bid strategy (how the system treats your bid amount). The help pages list four bidding methods in Ads Manager: CPM, oCPM, CPV and CPC. [M]

| Method | What you pay for | How the bid works |
|---|---|---|
| CPM (cost per mille) | Impressions, per 1,000 | Your bid is the price per 1,000 impressions. Listed for the Reach objective. |
| oCPM (optimized CPM) | Impressions, per 1,000 | Your bid is still a price per 1,000 impressions, but delivery is aimed at people likely to take your target action. |
| CPC (cost per click) | Clicks | Delivery aims for a cost per click as close as possible to your bid. |
| CPV (cost per view) | Focused views | Charged on total focused views when one of the listed trigger events happens first: a view of at least 6 seconds, or an interaction in the first 6 seconds. |

Sources: F63, F79, F89–F93, F101

#### Which method for which objective
| Objective | Methods the help pages list |
|---|---|
| Reach | CPM |
| Conversions and App install | oCPM is the default method |
| Shop purchases, Product sales, Conversions, App install, Lead generation | oCPM is listed |
| Traffic | CPC is listed; website Traffic deeplinks are supported at CPC |
| Shop purchases, Product sales, Conversions, App install | CPC is also listed |
| Community interaction, profile visits | CPC is listed |
| Video views | CPV applies to focused views; the Video Views objective optimizes for 2-second or 6-second views |

The oCPM help text in the material I have reads as a list that is cut off after Lead generation, so whether oCPM is listed for Traffic or Community interaction is not confirmed. The CPV list of objectives is also not given in full. See the unknown list. [M]

The mechanism for oCPM, which most beginners find confusing: you are always billed per 1,000 impressions, but the system chooses which impressions to buy by predicting who will take your goal action. A worked example [I]: bid $20 per 1,000 impressions; the system shows 10,000 impressions and spends $200; if 100 of them lead to the goal action, your cost per result is $2. If the same $200 reached people less likely to act and only 50 did, cost per result would be $4, even though the CPM stayed the same.

Sources: F13, F14, F40, F41, F63, F93, F129

#### Bid strategies (not the same as bidding methods)
- **Maximum Delivery**: needs no bid amount. It uses the available ad group budget to get as many results as possible, so the budget can always be spent. TikTok recommends it to start Traffic campaigns. [M]
- **Bid Cap**: you enter the maximum cost per result you are willing to bid, and delivery is optimized against that figure. It sets a ceiling on what the system can spend to achieve a specific result. [M] This is the glossary entry (November 2025). The 2026 strategy pages read (August and September 2026) do not name Bid Cap and the developer `bid_type` field has no Bid Cap value; no page says it was removed, none read covers the Click goal of app install, and Ads Manager was not read, so check the label shown in the campaign being built; see 04 section 2.2. [M]
- On TikTok Ad Network (the placement that shows ads in third-party apps), oCPM supports four strategies: Cost Cap, Maximum Delivery, Hybrid Bidding and Target ROAS. The network also offers CPC, CPM and oCPM pricing models, and two delivery types, Standard and Accelerated. [M]

Where it appears: bidding method, delivery type and strategy are ad group settings. [M] The Following Feed placement supports the same objectives and bidding methods as the Profile Feed placement. [M]

Decision it drives: start with Maximum Delivery to learn what results cost, then consider a cost target only when you have a known acceptable cost per result (Target Cost per Result is the current name of the average target; whether Bid Cap is a separate per-result ceiling is not stated). [I] The second half is explanation [I]; the help pages say only to start automated. [M]

Sources: F8, F76, F77, F80, F85, F88, F96–F100, F438, F439, F440

#### Cost per view and the budget types
Under cost per view (CPV) bidding, a charge can occur when someone interacts with your ad within its first 6 seconds. [M] A campaign budget can be daily, lifetime or no limit. [M]

Sources: F378, F423

#### Common mistakes
- Setting a Bid Cap below the market price: the budget then may not be spent, because the system will not bid above the cap. [I]
- Confusing the bidding method with the optimization goal: oCPM is how you are charged; Clicks or Landing page views is what the system looks for. [I]

### 2.4 Engaged Session and UTM tracking

#### What the Engaged Session event measures
An [**engaged session**](14-glossary.md#engaged-session) is a visit in which the visitor stays on a page for at least 10 seconds, or takes other actions such as clicking or navigating to another page. The 10-second baseline can be raised, either to more seconds or to a set number of page visits, through a TikTok representative. [M]

Why it exists: a click or a page load can happen by accident or be abandoned in a second. By requiring time or action, the event filters visits that likely read the page, and the system then looks for more people who behave like that. The reason is explanation [I]; the definition is [M].

Sources: F106, F107

#### Setup steps
1. Install or use an existing TikTok Pixel on the site; the help pages say this gives the most accurate measurement and reporting. [M]
2. Without a pixel, Engaged Session is available only in select regions. [M] In that case, pick Engaged Session metrics that carry a TikTok label. [M]
3. In the Traffic ad setup, under Bidding and optimization, choose Engaged session as the Optimization goal. [M]
4. View the metrics under Analytics in the top toolbar. [M]
5. For better matching of site visitors to TikTok users, TikTok recommends adding the Advanced Matching code to each event on the website. [M]
6. Keep audience targeting fairly broad so TikTok can find users likely to complete the optimization event. [M]

Sources: F108–F112, F113, F114

#### UTM parameters
A [**UTM parameter**](14-glossary.md#utm-parameter) is a short label added to the end of a web address so your analytics tool (for example Google Analytics) can tell which ad, campaign or platform sent a visit. Technically, URL parameters are key/value pairs added after a "?" and separated by "&" or ";". [M]

Example [I]: `https://shop.example/sale?utm_source=tiktok&utm_medium=paid&utm_campaign=spring_sale`. Here the key `utm_source` has the value `tiktok`.

What the help pages recommend: [M]
- Tag ads with UTM parameters always.
- Turn on UTM auto attach (the option that adds UTM parameters to your ad URL automatically), so important parameters are not missed.
- Use the URL parameter builder tool in Ads Manager, and use a URL builder tool if you are unsure how to format a URL.
- After setup, preview the ads and run test clicks to check the URL and landing page.
- Do not repeat utm_source in one URL: analytics tools may keep only the last value.
- Values are case-sensitive: "TikTok" and "tiktok" may be counted as different sources.

Decision it drives: pick one naming convention (all lower case) before you launch, so reports from different campaigns can be added together. The convention advice is explanation [I].

Common mistakes: mixed capitalization, duplicate parameters, and never testing the final link. [M]

Sources: F42, F116–F122, F287

#### Landing-page links, UTM and deeplinks
A **UTM parameter** is a tag added to a web address so your analytics tool can tell which ad sent a visit. One formatting rule matters: the "#" character is not accepted in ad URL links, and anything written after a "#" in a URL is dropped. So never put UTM tags after a "#". [M]

A **deeplink** is a link that opens a specific screen inside an app instead of a web page. Deeplinks are mainly for people who already have the app installed, so use them to engage and re-engage existing app users. [M]

Sources: F433–F436

#### Related tracking settings
Playback Events Tracking measures viewer behavior at specific video points, usually at 2 seconds and 6 seconds. [M]

Sources: F115

### 2.5 Community Interaction

#### What it optimizes
Community Interaction is a Consideration objective with two optimizations: **Follower** and **Page visit**. [M] A [**follower**](14-glossary.md#follower) is a TikTok user who chose to follow your account, so your future posts appear in their Following feed. A [**profile visit**](14-glossary.md#profile-visit) is a view of your account's profile page. [I] The plain-language wording is explanation; the two optimizations are [M].

Key rule: Community Interaction campaigns run only on Spark Ads (ads built from organic posts, see 2.7), launched from the account you want to grow. [M]

Page visit can target Profile (the default), Hashtag, Playlist and Music Pages, and, per a second page, Branded Effect and Instant Pages. Before a Page Visit campaign, set up an internal page that the optimization supports. Music Pages can use only music that has copyright. [M]

Bidding: CPC is listed for Community interaction profile visits. [M]

Sources: F19, F71, F129, F132–F134, F250, F314, F315

#### Follower measurement
- Paid followers counts new followers gained within 1 day of a user seeing a paid ad. Paid likes uses the same 1-day window. [M] Example [I]: a user sees your ad Monday at 10:00 and follows Tuesday at 09:00: counted as paid. Follows after Tuesday 10:00 are not.
- Web Business Suite (the free web dashboard for a business account) shows on its Homepage new followers, likes, profile visits and video views for the last 7, 30 or 90 days. Analytics Overview covers Reach, Engagement, Conversion and Followers for the last 7, 28 or 60 days or a custom range. [M]
- A Business Account is verified by supplying business information and qualifications in the Web Business Suite Settings tab. TikTok recommends converting your profile to a Business Account. [M]

Sources: F135, F136, F138, F183, F239, F284

#### Business Account Audience
A Business Account Audience is a group of people who interacted with your organic profile, usable for retargeting (showing ads to people who already engaged). Rules from the help pages: [M]
- Retargeting is available only if your organic profile has completed one of the listed events.
- The Follow event has no lookback window; the 2-second video view event uses a 7, 14 or 30 day lookback.
- It includes paid and organic followers regardless of how they were acquired.
- It can be shared across ad accounts within the same Business Center, and across Business Centers only after allowlisting through a GBS representative. One page also says audiences cannot be shared with other accounts for compliance and privacy reasons; the two statements are about different sharing scopes and the pages do not reconcile them.
- To create one, link your TikTok for Business account first (log in by phone, email, username or QR code). If the linked TikTok account is not a Business Account, click Upgrade. Only the linked Business Account can create the audience.
- TikTok recommends at least 10,000 followers before using it.

Sources: F171–F177, F182, F185–F189

#### Comments on ads and Blocked Words
A **comment rate** is the share of ad views that produce a comment (see [**comment rate**](14-glossary.md#comment-rate)). Three help-page statements explain why it can read low or differ between ads:
- The "comment on" feature must be turned on for your ads. If the comment rate is low, check this first. [M]
- Comments made on an organic post before it was turned into an ad are not counted in the ad's comment rate. So a post with many older comments can still show a low ad comment rate. [M]
- Comment rates differ between video ad types, so compare like with like. [M]

**Blocked Words** is a list of words that hide any comment containing them. To open it, hover over Tools in Ads Manager and click Comments or Comments Manager. Deleting a word from the list makes comments that contain it public again. To manage many words at once, tick the checkbox beside each word; the bulk actions are Delete and Export. [M]

Sources: F356–F358, F394–F396

#### Limits
- Creator Accounts and Spark Ads accounts, with or without creator consent, cannot create Business Account Audiences, and Business Account Audience does not support them. [M]
- Frequency Capping lets you raise the limit on how many times one user account sees your ad in a set period; Reach counts unique user accounts and is estimated. [M]
- TikTok recommends building organic presence and a following before relying on paid content. [M]

Sources: F241, F242, F249, F251, F325

### 2.6 Organization Accounts and permissions

#### What an Organization Account is
An [**Organization Account**](14-glossary.md#organization-account) is a TikTok account type owned by a company rather than a person: control passes from the creating user to the organization, and members get roles. [M] It replaces Personal and Business Account types for that profile. The update is available in the TikTok app and, in certain regions only, in Seller Center (TikTok Shop's seller dashboard). [M]

Sources: F170, F224, F227

#### Upgrade process and the 15-day trial
1. In the app: agree to the conversion; in Seller Center: open the Use an existing account pop-up, choose Update to an Organization Account, click Continue, tick the acknowledgement, then finish in the TikTok app by scanning the QR code. [M]
2. A 15-day trial starts. Seller Center's Official account tab shows "Trial ends in 15 days". You are logged out and must log back in with a username and a verification code from the relevant business platforms; old login methods stop working. [M]
3. During the trial, withdraw or use remaining funds and certain digital items such as TikTok Coins, so the account holds no personal funds. [M]
4. At the end of the trial: if the account has no personal funds, it permanently becomes an Organization Account. If not eligible, the update does not happen and past login methods return. [M]

Eligibility blockers: the update does not happen if Promote funds remain, Promote activities are ongoing, or $1 USD or more of available LIVE rewards remain. At trial end, LIVE rewards under $1 USD and Coins under 100 are forfeited. [M]

Reversibility: you can opt out at any time during the trial (in the app or Seller Center). After the update it cannot be turned back into a Personal or Business Account. There are no fees. [M]

Sources: F153–F160, F229–F233, F271, F335, F336

#### Converting to an Organization Account
When a personal or business account is converted to an Organization Account, the help page lists these consequences: personal social contacts (contact book information and Facebook friends) are scheduled for deletion; restoring chat history may fail when it holds several thousand entries; and sounds from the General Music Library in current posts are muted, because only the Commercial Music Library can be used afterwards. [M] Check your existing posts for muted sounds after converting.

Sources: F373–F375

#### What changes and what is kept
| Item | Result |
|---|---|
| Login data, personal social contact information, autofill data | Scheduled for deletion after a successful update |
| Posts, profile, settings | Kept |
| Connected apps such as CapCut | Keep working |
| TikTok family apps such as Lemon8 and TikTok Now | Cannot be logged in with this account |
| Chat history | Depending on region and local law, you choose keep or delete. Kept chats become visible to every organization member who can access the account. Deleted chats cannot be restored unless the update is cancelled in the trial. In other regions, chat stays and can be deleted in the app any time. |
| User-generated content | Account holder can use it commercially; users must hold appropriate copyright licenses to keep using previously posted content |
| PIN | Users manage their PIN in the TikTok app |

Sources: F151, F161–F169, F291

#### Creating, inviting, deactivating
- Only an Admin of an existing Organization Account sees the option to create a new one, and the existing one must not be in its update trial. China-based organizations must choose another operating region, since China is not an option. [M]
- Inviting members: you must be an Admin; invite by phone number or email in the TikTok app; the invitee gets a notification. The Admin role gives full access, including sensitive actions, settings, role assignment and permission granting. [M]
- Deactivating requires Admin; it hides the account from the public and is reversible by logging back in. Permanently leaving TikTok requires deleting the account. Only an Admin can reactivate, by logging in and tapping Reactivate, which restores visibility and previous content. [M]

Sources: F21, F190, F191, F193–F196, F207–F210, F219–F221

#### Organization Accounts and TikTok Shop
- Each TikTok Shop can link only one official account; one account cannot be both official and marketing account of the same shop. Linking a TikTok account upgrades it automatically to a Business Account. Shop name changes also change the official account name. [M]
- You can change a shop's official account up to three times, and must wait 24 hours before unlinking. Unlinking an Organization Account needs 24 hours since linking and fewer than 3 prior unlinks; afterwards you cannot log in with a Seller Center verification code unless you re-link. Seller Center Organization Accounts exist only in certain regions. [M]

Sources: F213–F218, F222–F226

#### Roles and permissions in Business Center
Business Center is TikTok's shared workspace for managing ad accounts, assets and people. It uses predefined roles so each member gets only the access needed. [M]
- TikTok account admin: controls all account features, including adding or removing users. Analyst: views all performance data and analytics, cannot edit. Operator: handles day-to-day tasks, cannot manage other users. [M]
- After a TikTok account is added, Web Business Suite Analytics and Leads manager become available in Business Center. [M]
- Editing permissions needs Business Center Admin access, and the account must already be linked for ad delivery or account management. For ad-delivery-linked accounts you can add permissions but not remove them. For account-management-linked accounts you can adjust Publish and manage new videos, choose Only show as ads or Show on TikTok profile and as ads, or enable account sharing; an existing sharing permission cannot be disabled while shared (remove the account and relink). When changing the Only show as ads setting, Message ads permissions must be deselected. [M]
- Organization Accounts created in Business Center cannot have their permissions edited. A member's access can only include permissions the Business Center already holds. To link by QR code, the account user scans it in the app to approve. [M]
- Cross-entity authorization (letting another organization use your account): requires admin access to the Organization Account; admin access obtained through another organization's cross-entity authorization does not qualify; the account must not be flagged at-risk; up to 20 relationships at once. [M]

Sources: F130, F178–F181, F197–F206, F235–F238

#### Common mistakes
- Starting the update with funds, Promote activity or rewards pending: the update will not complete. [M]
- Keeping chat history without checking who can read it afterwards. [M]
- Expecting to undo the update after the trial. [M]

Sources: F158, F160, F167, F336

### 2.7 Spark Ads for engagement

#### What Spark Ads are
**Spark Ads** are ads that run an existing organic TikTok post, from your own account or from a creator who authorizes it, rather than a new ad-only video. [M] TikTok recommends using them to boost proven popular organic posts. [M]

#### How engagement is counted
Because the ad is the post, a Spark Ad keeps the post's existing likes, comments and shares, and new engagement from the campaign adds to the original post. This is a creator-video explanation of the platform's own description (see Hypotheses). For measurement, paid likes and paid followers count actions within 1 day of a user seeing a paid ad. [M]

Sources: F248, F262, F284, F138

#### Rules and limits
| Rule | Detail |
|---|---|
| Video specifications | Organic videos have no limits on ratio, resolution, file type, duration, bitrate or file size. |
| Capacity | Up to 10,000 Spark Ads per Ads Manager account. |
| Text | Display name and text come from the post and cannot be edited at ad creation. Account tags, emoji and hashtags are allowed in captions. |
| Translation | Some Spark Ads cannot support translation and caption components for technical reasons. |
| Deleting | A video must be un-authorized as a Spark Ad before it can be deleted from the organic account. |
| Other creators | Their posts can be used only with their authorization. |
| Community Interaction | These campaigns run only on Spark Ads. |

Sources: F250, F256–F262

#### Spark Ads eligibility
A video can be sparked only if it is 10 minutes or shorter. Organic posts that TikTok has banned are rejected in Ads Manager. [M]

Sources: F406, F407

#### Steps and permissions
1. Turn on Existing posts and TikTok posts permissions for the account (Business Center). [M]
2. For a member to deliver Spark Ads, turn on Existing posts and Publish and manage new videos. [M]
3. Members given Only show as ads cannot turn that setting off in Ads Manager; members given Show on TikTok profile and as ads can switch it on or off. [M]
4. The Only show as ads permission makes the videos get paid traffic only and hides them from organic traffic. [M]

Sources: F23, F252–F255

### 2.8 E-commerce platform publishing

#### What it is
Some e-commerce platforms include a TikTok channel (an add-on that connects your store to TikTok). You must set up the channel before publishing TikTok ads from your store. [M] The ad creation function there supports only a limited number of objectives and tools. Reach and the consideration objectives (Traffic, App Install, Video Views, Community Interaction) are available only in Ads Manager, not in the e-commerce channel. [M]

Steps and notes from the help page: [M]
1. Set up the TikTok channel. If no payment method exists on the ad account, click Finish set up.
2. For a Single Product campaign, choose the product from your TikTok Catalog. For a first campaign, TikTok recommends a hero product, bestseller or exciting launch.
3. Keep audience targeting fairly broad.
4. Smart Video style options are Dynamic or Peaceful.
5. Unchecking Run continuously limits the ad to a date range.
6. The ad goes live only after a payment method is set up and TikTok approves it.

Sources: F31–F34, F114, F137, F240, F281–F283, F348

#### Publishing through an e-commerce partner platform
When you publish ads through a partner platform, the help page states: for a Website promotion type you enter the website URL; a daily or lifetime budget must be at least $20; and the first-week budget should be at least 50 times the target cost per action (CPA). Example [I]: with a target CPA of $4, the first-week budget should be at least 50 x $4 = $200. Ticking Run continuously makes the ad run indefinitely after its scheduled start. The Reporting tab in Ads Manager is where you export performance data. [M]

Sources: F401–F405

#### Creative Selection flow
Creative Selection is available globally for Smart+ campaigns. [M] To start, enter the destination URL or products in the What to promote section. Creative sources depend on the campaign objective. Each Recommended Group has one automation setting: Auto-add, Review before adding or Don't add; review it for each group. [M]

Sources: F266–F270

#### Call-to-action options
CTAs can appear in four locations: in-feed ads, comment panel, video endlayer and Search Ads. With the CTA enhancement toggle on, the system can generate extra CTA texts without your selection. By default about 10 to 20 CTA options are pre-selected from a candidate list of 20 to 40. For Performance Ads, the CTA module is set automatically in advanced settings, where you can delete or add CTAs; Performance Ads other than GMV Max can use Dynamic CTA and AIGC CTA. [M]

Sources: F272–F274, F344, F345

#### Other creation tools
The video editor crop options are custom, 9:16, 1:1 or 16:9. Avatar size, shape and background are set in the Mask options panel. Creative Hub ranks trending videos by views, comments or shares over 1, 7, 15 or 30 days. Identity controls the profile image, display name and creative used when posting an ad. To keep ads out of Creative Center, do not tick the checkbox in the ad setup. [M]

Sources: F275, F276, F278, F280, F285

### 2.9 Branded effects and adult content limits

#### Branded Effect triggers
A Branded Effect is an interactive camera effect sponsored by a brand. A **trigger** is the action by the user that makes elements appear. [I] The help pages' guidance: [M]
- Facial triggers: perform at 0.3 m to 0.5 m from the camera. Other triggers: 0.3 m to 1.5 m. Do not place triggers directly in front of the face.
- Accuracy depends on distance, lighting and device performance. In TikTok's testing, expression-based facial triggers worked only 55% of the time (so about 11 in 20 attempts [I]).
- Hand gestures may be unstable when hands move quickly and need a clear difference between body and background. Single-hand triggers must use one hand; two hands might not work, and two-hand tracking is not stable. The single-hand-appears trigger works when one hand enters after none was visible.
- A face-disappears trigger needs a face to leave the screen. A hand trigger shows elements only after the gesture is performed correctly.
- Collision Detection is only in Gamified Branded Effect and Special Effect. Clicking 2D assets is only in Special Effect.
- The conditions and demos for facial triggers 13 to 19 are for reference only.
- In certain markets, sponsor marks are required. A normal effect's mark disappears when it is unselected, the panel closes or shooting starts. A selected IE-produced Gamified Branded Effect shows its mark bottom left and hides it when unselected or when shooting starts.

Sources: F105, F292–F312

#### Adult content limits
Advertisers are responsible for following all advertising regulations for adult sexual content ads. Not allowed (as of December 2026): [M]
- Sexually explicit text, audio or terms describing specific sexual activity, body parts or products.
- Sexual services, including strip clubs, escort services, prostitution, erotic massages and webcam adult streaming.
- Services that create sexual-purpose content, such as AI Nudify Apps.
- Sexually suggestive content emphasizing sensitive body parts; swimsuits, lingerie or clothing that exposes or implies exposure of intimate areas.
- Dating app ads must link to Google Play, Apple App Store or a website landing page. Dating apps designed purely for casual sex, and sugar dating, are not allowed. Live chat app ads need explicit permission through a TikTok Sales Representative. In listed markets, Promote is the only paid ad form allowed and dating and live chat app ads are not allowed.

Related: ads may not give material support to violent or hateful advertisers; war creative may show soldiers only respectfully and not politically; suicide and self-harm prevention education may be allowed only from fully vetted organizations. [M]

Sources: F37, F81, F82, F139, F286, F83, F317–F323, F349, F350

#### Content restrictions
| Topic | Rule |
|---|---|
| Dating apps | Where allowed: audience 18 and older only; requires working with a TikTok Sales Representative; no models who appear 21 or younger; banned in Bahrain, Iraq, Jordan, Kuwait, Lebanon, Morocco, Oman, Qatar and Saudi Arabia |
| Sexual products | Not allowed: pornographic material, sex toys, fetish or fantasy costumes; also products said to enhance sexual performance, pleasure or body appearance (for example enlargement products) |
| Suicide and self-harm | Ads that promote, depict or document it are prohibited (zero tolerance) |
| Dangerous activities | No dangerous activities, challenges or violence; approved easy-to-copy stunt or extreme-sport depictions must be restricted to ages 18+ and may need a warning such as "Do not try this at home" |
| War and conflict | May not be used to promote, glorify or advocate war, armed conflict, hostilities or uprising |
| Promote-only markets | Only the Promote paid form is allowed in: Albania, Brunei, El Salvador, Ethiopia, Honduras, Kyrgyzstan, Laos, Libya, Mali, Mauritius, Monaco, Myanmar, Nicaragua, Senegal, Tanzania, Uganda |

All rows [M]. Separately, advertisers must follow the platform's data standards when collecting and distributing user data, and may not distribute malicious, undisclosed, hard-to-remove software, or software that sends user information without the user knowing. [M]

Sources: F381–F385, F411–F417, F418–F422

### 2.10 LIVE GMV Max best practices and case studies

#### Pointer to module 07
LIVE GMV Max (TikTok's automated LIVE-stream shopping campaign type) is covered fully in module 07; only the help page's headline guidance is repeated here. [M]
- Run a campaign at least three days, not necessarily continuously. A strong profile has about $1,000 gross revenue in the last 7 days.
- Budget: use the system recommendation, or two to three times your historical LIVE ad budget. The budget will not be fully spent unless the campaign can approximately meet the target ROI.
- Creative: at least 50 to 70 exploration videos each time, or 5 to 10 new creatives daily; up to 10 Preferred videos prioritized.
- LIVE sessions of 3 hours or more generally see faster single-session GMV growth; separately, a page recommends streaming more than 8 hours a day for a larger single-session increase. The two figures come from different help pages; use the page that matches your context.
- Viewer Boost runs without cost control, and its start time cannot be changed once it has passed.
- Measurement: LIVE Shopping metrics are in the Campaign tab. Video views apply only to Video-to-LIVE creatives. Product GMV Max ROI and cost per order include organic traffic, so they do not show ad effectiveness alone; do not remove products or videos only because their ad spend is higher. In one example, video A cost $200 with ROI of 5 and a cost per order of $2.

Sources: F51, F75, F84, F104, F150, F337–F343, F347, F351–F353

#### LIVE GMV Max extras
Viewer Boost has its own extra budget, separate from and running beside the Target ROI campaign, and it is not eligible for ROI protection. A Viewer Boost with an end time stops at that time even if a daily duration is set. If spending is slower than expected one day after launch, consider lowering the ROI target in campaign settings. [M] Planning Inspiration benchmarks are for reference only and guarantee neither results nor accuracy. [M]

Sources: F364–F367, F376, F399

#### Case study: Stepful (Lead Generation)
Stepful used Lead Generation with the Web Form option and its own interest form, optimized for the Submit Form event, excluded existing leads, and built a lookalike audience from site traffic. Reported results: over 85K submissions, a 9.6% form submission rate, over 183M impressions and 887K clicks; cost per lead fell from $23 to $13.29. [M] Check [I]: 887K / 183M = about 0.48% CTR; 85K / 887K = about 9.6%, matching the stated rate; (23 − 13.29) / 23 = about 42%, consistent with "more than 40%". The page credits scaling daily spend and monthly invoicing for lower cost per lead. [M]

Sources: F326–F333

#### Case study: Glams Jewel (Community Interaction)
Glams Jewel ran Spark Ads with the Community Interaction objective to grow followers, reporting 3.6K+ new followers, 92K+ impressions and CTR above 11.2% in 8 days. [M] Implied clicks: at least about 10,300 [I]. TikTok states, from internal data, that brand accounts with at least 1M followers have a 15% higher engagement rate than smaller ones. [M] The case study does not report spend, so cost per follower cannot be calculated.

Sources: F140–F142

## 3. Practitioner evidence

#### Traffic and engagement benchmarks (practitioner and vendor)
Practitioner evidence in this part is thin and concerns cost and frequency, not Traffic setup.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Trade press analysis (EMARKETER), March 2026 | Recommends testing frequency thresholds and monitoring engagement and sentiment to avoid ad fatigue | Opinion; no test data [P] | Frequency capping exists as a platform control (2.5); no platform page gives a threshold |
| Triple Whale (ecommerce analytics vendor), report dated March 2026 | CPMs down 32% year over year [P] | Sample over 6,000 Triple Whale ecommerce brands; period Nov 1, 2025 to Oct 31, 2026 as stated on the page, though the article is dated March 2026, so the period stated is unclear | No official benchmark exists to compare |

Sources: F143–F145

## 4. Field hypotheses (untested)

#### Creative-video claims to test [S]
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video, community interaction tutorial | Community Interaction is the last objective listed | Open Ads Manager and check order | Platform pages list objectives by category, not order |
| Same video | Ad copy and creative should invite follow or profile visit; a YouTube link on the profile can send visitors out | Split test copy; check profile link CTR | Not covered by platform pages |
| Video, traffic tutorial 2026 | Traffic sends to a website, landing page, app, Instagram DM or TikTok DM; manual setup is better than Smart+ for control | Run manual versus Smart+ with equal budget | Platform lists Smart+ as optional automation; no comparison published |
| Same video | Optimization locations are website, app and TikTok Shop | Check the setup screen | Partly supports the platform's description |
| Same video | Destination URLs can be WhatsApp profiles, WhatsApp groups or Telegram channels | Test review approval | No platform page found says this |
| Same video | Use one or at most two explicit CTA buttons; turn off dynamic CTA with 10 automated options | A/B dynamic against fixed CTA | Platform recommends Dynamic CTA for Traffic; this contradicts it in spirit |
| Same video | Website goals are Clicks, Landing page view, Engaged session; Landing page view needs a pixel; with Clicks and no pixel, link clicks are tracked | Install pixel, compare reports | Consistent with platform's goals; the pixel need is not stated outright |
| Video, Spark Ads | Landing page view goal focuses on users who load the site; choose a "follow now" CTA to grow the brand | Compare CTA variants on follower cost | Not stated by platform |
| Video, Spark Ads | Spark Ads keep existing likes, comments and shares | Compare engagement counts before and after boost | Supports platform description |
| Video, follower targeting | Custom audiences can use followers, view length, profile visits, likes, shares or comments; need at least 1,000 people in the country; Ads Manager blocks audiences under 1,000 | Build a small audience and attempt launch | Platform names events (see 2.5) but gives no minimum in these pages |
| Video, exclusion lists | Excluded accounts are blocked only from profile feed placements | Exclude an account and check delivery reports | Not stated by platform |
| Video, awareness tutorial | Keep comments, downloads and sharing enabled | Compare engagement with them on and off | Not stated by platform |
| Video, community interaction | Run it when a client asks for followers or profile visits and has a branded business | Check follower cost against organic | Consistent with platform's purpose |

Sources: F43–F50, F123–F126, F146–F149, F246, F247, F264, F288, F289

#### Comments
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video "The NEW way to run TikTok Ads in 2026" (via NotebookLM summary, [S]) | Turning off ad comments, downloading and sharing in placement settings stops troll comments from disrupting purchases | Run two matched ad groups, one with these settings off; compare conversion rate and comment count | The platform's pages describe the comment setting and Blocked Words but do not say it protects purchases; a part-supported opinion |

Sources: F437

## 5. What is not known

- Whether oCPM is listed for Traffic or Community interaction: the list on the bidding methods page is cut off in the material available.
- Which objectives CPV applies to is not stated in full.
- No platform page found says how much a landing page view costs relative to a click, what the typical landing page view rate is, or what counts as a good engaged session rate.
- The reason the Traffic best practices tie landing page views and clicks to short cycles and engaged sessions to long cycles is not explained.
- The minimum audience for a follower-based custom audience is a creator-video claim only (1,000); the help pages give a 10,000-follower recommendation for Business Account Audience.
- The streaming-length guidance for LIVE GMV Max differs (3 hours or more versus more than 8 hours a day); the pages do not say which applies when.
- Two help pages were reported to disagree on whether Business Account Audiences can be shared with other accounts; one page states that sharing of a Business Account Audience is not supported, for compliance and data privacy reasons [M] ([source](https://ads.tiktok.com/resources/help/article/how-to-create-a-business-account-audience-in-tiktok-ads-manager?lang=en)); the other page's scope is not reconciled.
- The two lists of Page visit target pages differ (four versus six types).
- Where the Instant Page, Branded Effect and Story Selection allowlists are published is not given.
- Cost per follower and cost per profile visit benchmarks are not published on the pages used; the Glams Jewel page gives no spend.
- No platform page found says how a low comment rate affects delivery or cost.
- The reasons behind the 50x-CPA first-week budget and the $20 minimum are not published.
- Benchmarks in Planning Inspiration carry no stated sample size or date.

## 6. Check yourself

1. A shop owner wants more people to look at the shop's website, not to buy yet. Which objective fits, and in which category does it sit?
   **Answer:** Traffic, a Consideration objective that sends people to a website or app destination. Sales is the Conversion objective for purchases.
2. Why can the cost of a landing page view be higher than the cost of a click, and what does that mean when comparing campaigns?
   **Answer:** Some people click and leave before the page loads, so fewer people pass each step and cost rises from click to landing page view to engaged session. Comparing only on cost per click hides the clicks that never loaded the page, and cost per result is comparable only for the same event.
3. What counts as an engaged session, and how do you make sure it is measured as accurately as possible?
   **Answer:** The visitor stays on a page at least 10 seconds or takes another action such as clicking or moving to another page. Install or use an existing TikTok Pixel, which the help pages say gives the most accurate measurement.
4. With oCPM, what are you billed for and what does the system choose? Why can the cost per result change while the CPM stays the same?
   **Answer:** You are billed per 1,000 impressions, but the system chooses which impressions to buy by predicting who will take your goal action. If the same spend reaches people less likely to act, fewer results come in, so cost per result rises even though CPM is unchanged.
5. What is the difference between a bidding method and a bid strategy, and which strategy does TikTok recommend for starting a Traffic campaign?
   **Answer:** The bidding method decides what you are charged for (impressions, clicks or views); the bid strategy governs how the system treats your bid amount. TikTok recommends Maximum Delivery to start, and the help pages warn that manual bid adjustments can sometimes worsen CTR and raise CPC.
6. A teammate tags ad links with `utm_source=TikTok` in some ads and `utm_source=tiktok` in others, and puts the tags after a "#". What goes wrong?
   **Answer:** Values are case-sensitive, so the two spellings may be counted as different sources. Anything written after a "#" in a URL is dropped, so the tags would be lost. Pick one lower-case convention, do not repeat utm_source in one URL, and test the final link.
7. Why can you not run Community Interaction with a brand-new ad-only video, and what are its two optimizations?
   **Answer:** Community Interaction campaigns run only on Spark Ads, which use an existing organic post, launched from the account you want to grow. The two optimizations are Follower and Page visit.
8. A user sees your ad on Monday at 10:00 and follows on Tuesday at 09:00, then another user follows two days later. Which follows count as paid followers?
   **Answer:** The first follow counts, because paid followers are new followers gained within 1 day of seeing a paid ad. The follow two days later does not.
9. A company wants to switch its TikTok profile to an Organization Account. What blocks the update, and can it be reversed?
   **Answer:** The update does not happen if Promote funds remain, Promote activities are ongoing, or $1 USD or more of available LIVE rewards remain. You can opt out during the 15-day trial, but after the update the account cannot be turned back into a Personal or Business Account.
10. Your ad shows a very low comment rate even though the original post has many comments. Give two things to check.
    **Answer:** Check that the "comment on" feature is turned on for your ads. Remember that comments made on the organic post before it became an ad are not counted in the ad's comment rate. Also compare only like video ad types, since rates differ between them.

## 7. Connects to

- [03 — Campaign structure](03-campaign-structure.md): the objective, ad group and ad layers that Traffic and Community Interaction settings sit in.
- [04 — Bidding and budget](04-bidding-budget.md): bid strategies and budgets, which this module applies to Traffic and follower campaigns.
- [06 — Creative](06-creative.md): the creative formats and tools used by the ads in this module, including Spark Ads.
- [07 — Catalog and commerce](07-catalog-commerce.md): LIVE GMV Max and shop campaigns, which this module only points to, and how Traffic can run alongside Conversion campaigns.
- [23 — Creators and branded content](23-creators-branded-content.md): using a creator's authorized post as a Spark Ad and Branded Effects.
- [24 — Reporting and brand measurement](24-reporting-brand-measurement.md): reading the metrics, from engaged sessions to follower growth, in reports.

## 8. Changelog

What changed in this module after its first check, newest first. The same rows, with those of the other modules, are in [15 — Sources and changelog](15-sources-changelog.md), section 7.

### 2026-12-18: Bid Cap dated and the cost-target decision line reworded (T-08)

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| 21, section 2.3, Bid strategies | Bid Cap given as a current strategy without a date | Dated: the glossary entry is November 2025; the 2026 strategy pages read do not name Bid Cap and `bid_type` has no such value; no page says it was removed; Ads Manager not read | FF438, F439, F440 |
| 21, section 2.3, decision line | "consider Bid Cap only when you have a known acceptable cost" | A cost target (Target Cost per Result, the current name of the average target); whether Bid Cap is a separate per-result ceiling is not stated [I] | FF439 |

### 2026-12-17: catch-all sub-sections moved to their topics (T-15)

No sentence, number or tag changed; only headings did, where shown. No section number changed, and the link `15-sources-changelog.md` uses into this module (`#5-what-is-not-known`) still works.

| Where | Earlier place | Now | Source |
|---|---|---|---|
| 21: Comments on ads and Blocked Words (next to 2.5 Community Interaction) | 2.11 Supplementary rules and settings that apply across this module | Section 2.5, after "Business Account Audience"; heading now "Comments on ads and Blocked Words" | none: moved, text unchanged |
| 21: Cost per view and the budget types (next to 2.3 Bidding methods) | 2.11 Supplementary rules and settings that apply across this module | Section 2.3, after "Bid strategies (not the same as bidding methods)"; heading now "Cost per view and the budget types" | none: moved, text unchanged |
| 21: Landing-page links, UTM and deeplinks (next to 2.4 Engaged Session and UTM tracking) | 2.11 Supplementary rules and settings that apply across this module | Section 2.4, after "UTM parameters"; heading now "Landing-page links, UTM and deeplinks" | none: moved, text unchanged |
| 21: Converting to an Organization Account (next to 2.6) | 2.11 Supplementary rules and settings that apply across this module | Section 2.6, after "Upgrade process and the 15-day trial"; heading now "Converting to an Organization Account" | none: moved, text unchanged |
| 21: Spark Ads eligibility (next to 2.7) | 2.11 Supplementary rules and settings that apply across this module | Section 2.7, after "Rules and limits"; heading now "Spark Ads eligibility" | none: moved, text unchanged |
| 21: Publishing through an e-commerce partner platform (next to 2.8) | 2.11 Supplementary rules and settings that apply across this module | Section 2.8, after "What it is"; heading now "Publishing through an e-commerce partner platform" | none: moved, text unchanged |
| 21: Lead delivery troubleshooting (applies to lead forms in 2.1) | 2.11 Supplementary rules and settings that apply across this module | Section 2.1, after "Features that are limited to some objectives"; heading now "Lead delivery troubleshooting" | none: moved, text unchanged |
| 21: Placements and keyword quality (next to 2.2) | 2.11 Supplementary rules and settings that apply across this module | Section 2.2, after "Landing page rules and preloading"; heading now "Placements and keyword quality" | none: moved, text unchanged |
| 21: LIVE GMV Max extras (next to 2.10) | 2.11 Supplementary rules and settings that apply across this module | Section 2.10, after "Pointer to module 07"; heading now "LIVE GMV Max extras" | none: moved, text unchanged |
| 21: Content restrictions (next to 2.9) | 2.11 Supplementary rules and settings that apply across this module | Section 2.9, after "Adult content limits"; heading now "Content restrictions" | none: moved, text unchanged |
