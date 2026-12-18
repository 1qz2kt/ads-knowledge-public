# 24 — Reporting and brand measurement

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-18 (T-02 part 4: developer report dimensions, filters, Native Growth and SKAN fields and GMV Max endpoint limits added to the developer reporting API block; earlier: T-02 part 3: a block on the developer report types, formulas, latency, reach and gross revenue lines filled from the developer report pages; T-14: the two ways to pull MMM data, history, contents, earned data, partners and the developer documentation added at the end of 2.7, and two statements that said the columns, format and processing time were not listed corrected; T-11: modeled conversions entry given its scope, date and what the page leaves unstated; earlier on 2026-12-05: 2 statements that said something was not known corrected from platform pages)

**Where this sits:** This module turns the numbers your campaigns produce into reports you can build, schedule and read. It sits after the measurement and diagnostics modules and alongside the awareness and traffic modules, whose results you will report on.
**Read first:** [00 — Foundations](00-foundations.md), [10 — Measurement](10-measurement.md), [11 — Diagnostics](11-diagnostics.md)
**After this you can:**
- Build, save, export and schedule a custom report, and fix a failed download.
- Split results with breakdowns and dimensions, and explain why rows do not add up to totals.
- Read Audience Insights and the creative views, and know what each one cannot prove.
- Request media mix data for an MMM partner, and read Search Ads reporting limits.

## 1. The idea in plain words

Imagine you have run ads for a week. Someone asks, "Did it work?" You open Ads Manager and find that the answer is not on one page. Numbers live in several places: the campaign tables, a built-in report you open from them, an Analytics area for reports you design yourself, and separate screens for creators and shops.

So the first skill is knowing where to look. The second is choosing what to look at. You pick a few numbers, decide how to split them (by day, by country, by creative), and save that view as a report. You can then download it or have it emailed to you each morning, so you do not rebuild it every time.

The third skill is reading carefully. Some numbers arrive a day late. Some are estimates. Totals do not always equal the sum of their rows, because the same person can be counted in several groups and one conversion can match several rules. A beginner who adds up the rows and gets a different total often thinks something is broken. Usually nothing is.

Then there are the tools that describe people and creatives rather than spend: Audience Insights, which describes who is on the platform and who you reached, and the creative views, which show which videos, texts and moments hold attention. These help you plan and learn, but they describe patterns. They do not promise results.

Finally, there are larger questions: how much did TikTok contribute compared with TV or search? Here a partner builds a statistical model, and your job is to request the right data and give the right people access.

Along the way come practical rules: who needs access, how long a verification lasts, and why a schedule nobody opens quietly stops. Knowing them saves you from reports that never arrive.

### Key terms used in this module

- [**report**](14-glossary.md#report): a table or chart that turns the raw record of what ads did into numbers you can read; reports are spread across the Dashboard, Campaigns, Tools and Analytics tabs rather than kept in one place. [M]
- [**metric**](14-glossary.md#metric): one measured quantity, such as spend, impressions or clicks, counted over a chosen date range. [M]
- [**custom report**](14-glossary.md#custom-report): a report you design yourself by choosing metrics, dimensions and a date range, then save to run again, export or have emailed on a schedule. [I]
- [**export**](14-glossary.md#export): saving a report's data as a file (CSV, a plain-text table; or XLSX, a spreadsheet) so you can open it elsewhere. [I]
- [**dimension**](14-glossary.md#dimension): an attribute used to group results, such as day, country, ad type or creative. [I]
- [**breakdown**](14-glossary.md#breakdown): a report split by a dimension, so that one total becomes several rows. [I]
- [**View Report**](14-glossary.md#view-report): the built-in report you open for a campaign, ad group or ad; the tabs offered depend on the level you open it from. [M]
- [**reach**](14-glossary.md#reach): the number of unique user accounts that saw an ad impression at least once; it measures message exposure, not population size, and is a sampled estimate. [M]
- [**Custom Conversion**](14-glossary.md#custom-conversion): a conversion you define yourself in Events Manager with rules, so that only some events count. [I]
- [**Audience Insights**](14-glossary.md#audience-insights): the Ads Manager tool that describes groups of TikTok users (who they are, where they are, what they like); it covers users active in the last 30 days, and its attributes are estimates. [M]
- [**Creative Insights**](14-glossary.md#creative-insights): here, the group of Ads Manager and TikTok One views that show how creatives perform; no single product by that name was found. [I]
- [**media mix model**](14-glossary.md#media-mix-model): a statistical model that estimates how much each channel contributed to a business result, using aggregate data over time rather than individual tracking; an MMM partner builds it from TikTok's daily data. [I]
- [**Data Security Verification**](14-glossary.md#data-security-verification): a code check required to download ad and audience data from the Analytics tab; it stays active for 10 days. [M]

## 2. Mechanics

### 2.1 Reporting basics and metrics

#### What a report is and where reports live
A [**report**](14-glossary.md#report) is a table or chart that turns the raw record of what your ads did (shown, watched, clicked, bought) into numbers you can read. Each number is a [**metric**](14-glossary.md#metric): one measured quantity, such as spend, impressions or clicks, counted over a chosen date range. TikTok Ads Manager (the web tool where you build and run ads) has four main tabs in its top navigation bar: Dashboard, Campaigns, Tools and Analytics [M]. Reports are spread across these tabs rather than kept in one place:

| Where | What you find there |
|---|---|
| Dashboard | A page opened from the top navigation bar [M] |
| Campaigns tab | The campaign, ad group and ad tables with their metrics; View Report opens from here; enhanced Smart+ creative reporting opens from the Campaigns tab (it may not yet be available to every advertiser) [M] |
| Tools drop-down | Six options: Events, Creatives, Audiences, Catalogs, Comments and Instant Pages [M]. A separate MMM Data Request item sits in the Management section of the Tools tab (see 2.7) [M] |
| Analytics tab | Custom reports, Video Insights, and product-level Shop Ads reports [M] |
| TikTok One, Tools, then Reporting | Project Reporting for creator projects (a separate product with its own top menu) [M] |

#### View Report
View Report is the built-in report of Ads Manager that you open for a campaign, ad group or ad. It is available globally for Manual, Smart+ and Smart+ 2.0 campaigns using the Auction, Reach & Frequency and Reservation buying types; some tabs and features exist only for eligible accounts or campaign types [M]. The tabs you see depend on which level you open it from:

| Opened from | Opens on | Tabs offered |
|---|---|---|
| Campaign | Summary | Summary, Delivery, Creatives, Audience, plus eligible specialized tabs [M] |
| Ad group or ad | Delivery | Delivery, Creatives, Audience, plus eligible specialized tabs [M] |
| Creative asset | Delivery | Delivery only [M] |

Details that matter when reading it:
- The Summary tab exists at campaign level only. Its date range is chosen from 3 to 30 days, and its data has a T-1 delay (data is complete up to the day before today) [M]. You can pick up to 4 core metrics; Spend is always included and cannot be removed [M].
- The Delivery tab has a performance overview of metric cards; you can add, remove or reorder up to 20 of them [M].
- The Details table has a Custom columns control to choose its metrics, and a Download button that exports it as a CSV file [M]. To [**export**](14-glossary.md#export) means to save a report's data as a file (CSV, a plain-text table; or XLSX, a spreadsheet) so you can open it elsewhere [I].
- The Placement tab exists only at ad group level and not for Smart+ campaigns [M]. The Search tab shows performance by search term for Search campaigns at campaign and ad group level [M]. For reservation ads, a Pacing progress view compares budget and impression delivery with the campaign's targets at campaign and ad group level [M].
- Comparing several entities side by side in View Report is available for campaigns, and for ad groups and ads only for select customers [M]. A Compare toggle on the data page lets you choose two date ranges and compare the data between them [M].

#### Core metrics you will meet
- **Reach**: the number of unique user accounts that saw an ad impression at least once [M]. TikTok says its reach should not be compared directly with third-party audience reporting because the methods differ [M]. More on reach limits in 2.3.
- **CTR (click-through rate)**: in TikTok One, the percentage of viewers who clicked through to the landing page after seeing the project video [M]. Generally this is clicks divided by impressions; for example 300 clicks on 20,000 impressions is 300 / 20,000 = 1.5% [I]. The reporting API describes ctr as the percentage of impressions that resulted in a destination click out of all impressions, cpc as the average cost of each click to a specified destination, and cpm as the average amount spent per 1,000 impressions [M] (see the API block in this section).
- **CPC (cost per click) and CPM (cost per 1,000 impressions)**: the platform's cross-account help page groups Cost, CPC and CPM as "finance metrics" [M]. Cost divided by clicks gives CPC; cost divided by impressions times 1,000 gives CPM. For example, 60 USD spent for 20,000 impressions and 300 clicks gives CPC = 60 / 300 = 0.20 USD and CPM = 60 / 20,000 x 1,000 = 3.00 USD [I].
- **2-second video views** in TikTok One is the percentage of views lasting more than 2 seconds [M].
- **Conversions**: what counts depends on the optimization goal. For ads optimized for Gross Revenue or Purchases, Conversions count Purchases attributed to the ad; for ads optimized for Initiate Checkouts, they count Initiate Checkouts attributed to the ad [M]. Conversions are not reported for ads optimized for Product Clicks in LIVE, Viewer Retention or Clicks [M].
- **Modeled conversions**: TikTok may report modeled conversions (estimated, not directly observed) when actual conversions cannot be observed, and only when confidence is high that the conversion came from ad interactions [M]. The page covers campaigns optimized for website events and was last updated February 2025; it gives no number or threshold and does not say how modeled conversions are labelled in reporting [M]. See the [attribution maths page](maths/attribution.md).
- **Last-touch and assisted conversion**: last-touch gives 100% of conversion credit to the last touchpoint before the purchase; assisted conversion gives credit to every brand touchpoint before a purchase, not only the last [M]. Example: a shopper sees a brand ad, then a product ad, then buys. Last-touch credits the product ad with 1 conversion and the brand ad with 0; assisted conversion credits both [I].

#### Custom metrics
You can build your own metric from existing ones. The name is required and at most 45 characters; the description is optional and at most 180 characters; the format is Number, Percentage or Money [M]. Visibility is Only you or Everyone, and you can change it at any time; sharing with everyone also shows you as the creator [M].

#### Report types for specific products
| Report | Rules to know |
|---|---|
| TikTok One project reports | Show only projects and videos in your current region [M]. Overview and Ads performance update in real time; other project reports update daily or every seven days [M]. Displayed timestamps can lag by 24 to 48 hours [M]. Anchor reports are split by region, so you switch tabs [M]. Custom reports let you add any available metric to a video-level view [M] |
| Instant Pages | Component-level metrics (images, videos, buttons) appear only if each component was given a distinct name when the page was created [M] |
| Smart+ creative reporting | See 2.3 |
| Product-level Shop Ads reports | Need permission to view analytics and create custom reports [M]. Deleting or hiding a product in Seller Center does not remove it from the report [M] |
| Shop metrics for brand ads | Full-funnel Shop metrics appear in the reporting dashboard only after brand ads are connected to a TikTok Shop [M] |
| Cross-account reporting | Requires access to the Enterprise Business Center [M]. Finance metrics (Cost, CPC, CPM) can be viewed in one currency at a time [M]. The custom reports list there shows reports created by all users [M] |
| Top Ads library (TikTok One) | Sort ads by Video Views, CTR, Engagement Rate or 6-second View Rate [M]. Each selling point shows video views, CTR, 6-second view rate and engagement rate, with example videos [M]. Filters: Industry, Region, Selling point and Time range, one of each at a time [M] |
| Video Insights | Key frame metrics are estimates and can differ from home page summary metrics; iOS 14 policy is one reason [M] |

For Shop Ads, performance must be judged only with Shop events; using ad credits does not change the reported Shop Ads metrics; and a pixel is not required to see Shop Ads conversions [M].

#### Reports in the developer reporting API (added 2026-12-18, T-02 part 3)
The developer pages (the current API pages) split reporting into report types, and each has its own limits; the Ads Manager views above do not carry these rules [M].

- **Basic reports** group metrics by source: app, website, TikTok on-site, offline, messaging, Shop, attribution (view, click and engaged-view conversions), SKAN and Self-Attributing Network. App rates are out of app installs; website, offline and on-site rates are out of clicks. SKAN metrics show 0 for regular and non-SKAN campaigns [M].
- **Basic report dimensions**: a request can have only one ID dimension (such as advertiser, campaign, ad group or ad) and one time dimension [M], and some dimensions have their own grouping rules; for example the page lists stat_time_hour with country_code as an incorrect combination [M], and the dimensions room_id and post_id can only be grouped alone or with stat_time_day [M]. The ad_id_v2 dimension gives ad level data for Manual Ads and Smart+ Campaigns and asset group level data for Upgraded Smart+ Ads, while ad_id gives creative level data for Upgraded Smart+ Ads, and the two cannot be used together [M]. The image_id dimension supports only four metrics (clicks, impressions, impression rate and CTR for single images), and video_material_id does not support reach, live view or video_views_p100 metrics [M]. The 32-day default window is stated in the entry for the minis_id dimension (without minis_id, data defaults to a 32-day window; with it, some metrics use 180 days, in synchronous mode only) [M]. The page describes minis_id only as "group by minis ID" and does not say what a minis ID is [I]; it also names no other default window [I].
- **Native Growth and SKAN fields in basic reports**: Native Growth fields work only in synchronous basic reports through /report/integrated/get/, and cover purchase, ad revenue and subscription value by day (days 0 to 6, 13, 20, 27, 29 and 31, which count 24 to 768 hours from a click), plus launch and ad impression fields; ROAS by day is listed for purchase and ad revenue but not for subscribe [M]. SKAN fields work at campaign, ad group and ad level with no hourly data, only for SKAN Dedicated Campaigns (check that disable_skan_campaign is false in /campaign/get/); most are described as possibly incomplete because of SKAdNetwork limits [M]. The page says the SKAN click-time conversion rate calculation was to change to an impression basis from late October 2023 (it does not say whether it did), and TikTok recommends the v2 field [M]. Each SKAN in-app event has a unique count, cost, unique rate and total count and cost, where the unique rate is out of all app installs, and only some events also have a value field (for example purchase and subscribe, but not registration, login or search) [M].
- **Audience reports** are not real-time (the audience page says 10 to 12 hours of processing latency; the Data latency page gives 16 hours, 24 hours with behavior_id or purchase_intention, or 30 minutes by dimension), have no lifetime metrics in v1.3, and cannot filter by buying type [M].
- **Playable and DSA reports** work for auction ads; playable reports are synchronous only, and DSA reports for catalog Video Shopping Ads are asynchronous and allowlist-only [M]. Playable reports have two dimensions, playable_id and country_code (synchronous only), filters on playable IDs (up to 100), country, orientation, status, name and spend, and country_code reports carry the page, scene view and call-to-action click playable fields [M]. DSA reports for catalog ads group by catalog, product, SKU, brand or content category: a request needs at least one DSA dimension unless it uses one Brand dimension, and at most four dimensions are allowed per request; for Dynamic Showcase Ads a product set cannot be combined with a product or SKU dimension [M]. In asynchronous DSA reports only campaign, ad group and ad ID filters work, and label, promotion type, audience type and creation time filters are synchronous only [M].
- **Business Center reports** are synchronous only, cover up to 365 days, and give each ad account's currency and time zone [M]. They group by ad account (alone, by placement or by country) or by day, week or month; filters include account name, ID, registration area, platform (Ads Manager or Reservation Ads Platform), owner (this Business Center or shared), currency, account status and cost, where the cost filter is measured in USD for all accounts [M]. The cash, voucher, cashback and tax cost fields are listed for the time dimensions, and only cash, voucher and cashback for the country dimension; placement has none of them [M].
- **Product GMV Max and LIVE GMV Max ads created from TikTok Shop** are left out of synchronous Auction basic reports and of audience, playable and DSA reports; GMV Max has its own report endpoint [M].
- **GMV Max management endpoints** (developer pages): the campaign list needs a promotion type filter (Product or LIVE); campaign details return the ROI target, daily budget, promotion days and automatic budget increase settings, placements, identities and posts, and the update page sets the promotion days budget increase between 50 and 300 percent and 1 to 10 times a day; and the ROI protection status shows whether a campaign is in effect for an ad credit [M]. Max delivery and creative boost sessions use their own extra daily budget of at least 10 USD, one product (SPU, standard product unit) or video per session, and at most 100 boosted videos per Product GMV Max campaign [M]. Removing creatives takes up to 400 posts per request (10,000 in total for an API-created campaign, 2,500 for one created in Ads Manager) and the status can take 20 minutes to show [M]. A shop can have only one ad account with exclusive GMV Max authorization, and the shop, identity and occupancy endpoints show which shops, accounts and products can be used [M].
- **GMV Max report limits**: dates follow the ad account time zone; the range is up to 365 days, 30 days with a daily breakdown and one day with an hourly breakdown; campaign schedule times are in UTC+0; most order and revenue metrics start on 27 September 2024, and net cost on 1 September 2023 [M].
- **LIVE GMV Max** reports separate "current shop" orders and revenue from "all shops" figures, because one livestream can promote products from other shops [M].
- **Page inconsistencies**: the LIVE cost-per-view definition is worded in opposite directions at campaign and livestream level, so check the number against cost divided by views [M][I]. Other page inconsistencies: the GMV Max update page points to /campaign/status/update/ for the on or off status while the status page's endpoint is /campaign/gmv_max/status/update/, and on the SKAN list the Loan application field skan_loan_apply carries the same label (Unique loan approvals) as the loan approval field [M].

#### Reading the numbers: common mistakes
- Judging a campaign on View Report Summary for "today": the Summary has a T-1 delay, so today is not in it [M][I].
- Treating TikTok One timestamps as live: they can lag 24 to 48 hours [M].
- Comparing TikTok reach with another audience measurement; the methods differ [M].
- Expecting every ad group to carry the Landing Page View metric. After a custom report is set up, Landing Page View can be checked for all ad groups, not only those optimizing for it [M]. Landing Page View needs Auction buying; Split Test cannot be used at campaign level with this goal; the default goal for a website ad group is Clicks unless you change it [M].

Sources: F2–F9, F12–F23, F30–F46, F48–F49, F60–F64, F71, F97–F98, F124–F126, F172, F201, F210, F228–F230, F239, F265–F267, F285–F288, F306, F111, F313, F318, F319, F338, F339, F340, F341, F349, F350, F351, F346, F352, F353, F354, F355, F356, F357, F358, F359, F360, F361, F362, F363, F364, F365, F366, F367, F368, F369, F370–F425

### 2.2 Custom reports

A [**custom report**](14-glossary.md#custom-report) is a report you design yourself: you choose the metrics (the numbers), the dimensions (how to split them, see 2.3) and the date range, then save it so you can run it again, export it, or have it emailed on a schedule [I]. You need access to TikTok Ads Manager before you can create or download custom reports [M]. Creating a custom report that spans multiple ad accounts is limited to users with the analyst, operator or admin role [M].

#### Create, save and export a custom report
1. In TikTok Ads Manager, open Custom reports from the Analytics menu at the top [M].
2. Click Create report for a blank report, or use the dropdown arrow next to Create report and choose Start with a template to begin from a pre-defined template [M].
3. Choose the time range: yesterday, the last 7 days, the last 30 days, or a custom date [M].
4. Optionally view the result as a Trend line (a line chart over time) by choosing Trend line in the Pivot table drop-down menu [M].
5. Click Save and give the report a name [M].
6. To get the data now, use Export, which runs the custom report immediately for download [M]. To export ad performance data from the data page instead, use the three-dots menu at the top right and choose Export data [M].

Several reports take their starting point from this same tool: a search-performance view (Dimensions, then Targeting, then Ad type, then the custom report under Reporting) [M]; a TopReach breakdown (see 2.3) [M]; an Instant Page breakdown (see 2.3) [M]; and a Custom Conversion report (see 2.4) [M].

TikTok One has its own export: the Export report button at the top right gives CSV, XLSX or zip format [M].

#### Schedule a report
Scheduled running sends a custom report you have set up to people by email on a schedule, generated automatically [M]. Analytics custom reports can be scheduled to generate at a specific time [M]. Pivot Table reports can also be scheduled and emailed regularly [M].
1. Open the custom report and click the Scheduled running button at the top right [M].
2. Set the schedule and the recipients. A scheduled export can be sent to up to 5 email addresses [M].
3. Recipients must have access to TikTok Ads Manager to download the report [M].

Timing: the email is sent right after data processing, which typically takes about 5 to 6 hours [M]; scheduled report emails should arrive around 5 to 6 AM in the ad account's time zone [M]. Cancellation: a scheduled running is cancelled automatically if no recipient downloads its reports for 3 consecutive months [M]. So a schedule that nobody opens will quietly stop.

#### When a download fails
| Cause | What the help page says to do |
|---|---|
| No Ads Manager access | Get access first; it is required before creating or downloading custom reports [M] |
| Data too large | Large selections take longer or fail; choose dimensions and metrics selectively and use a shorter, selective timeframe with Run and Export [M] |
| Wide time range | Use Scheduled running so results arrive at set intervals and downloads do not overload [M] |
| Server busy | Retry the download after 30 minutes [M] |
| Several exports at once | Simultaneous exports can fail; export reports one at a time [M] |

Common mistakes: requesting a year of daily data split by many dimensions in one Export (fails for size; split it into scheduled runs); starting several exports at once; sharing a schedule with a recipient who has no Ads Manager access (they cannot download it) [M][I].

Sources: F68, F70–F91, F112, F197, F248, F268, F83, F84, F342, F343

### 2.3 Breakdowns and dimensions

A [**dimension**](14-glossary.md#dimension) is an attribute you use to group results, such as day, country, ad type or creative. A [**breakdown**](14-glossary.md#breakdown) is a report split by a dimension, so that one total becomes several rows [I]. Example: total spend of 900 USD becomes three rows of 300 USD each when broken down by week over three weeks [I].

#### Breakdown options and what each answers
| Breakdown or dimension | Where | What it answers |
|---|---|---|
| Day, week or month | Breakdown option in campaign data and on the data page [M] | How results change over time. If no breakdown is shown, you may need to select an active campaign, ad group or ad [M] |
| Custom Conversion | Breakdown by Custom Conversion in campaign reporting; Custom Conversion Name or ID as a dimension in a custom report [M] | Which of your own conversion rules produced results (see 2.4) |
| Page ID or Component ID | Dimensions in a Custom Report [M] | How each Instant Page, and each named component on it, performed [M] |
| Ad type, with Buying type filtered to TopReach | Custom report in the Analytics module [M] | The split between TopView and Top Feed (see TopReach below) |
| Creative, text, enhancement | Smart+ creative reporting [M] | Which creative, text and enhancement choices perform (below) |
| Age, Gender, Country, Interest | Post-campaign audience insights; Export All downloads to Excel [M] | Who was reached (see 2.5) |
| Event, date, touchpoints | Attribution analytics filters (below) | How people move toward conversion |

TopReach is a managed service for select advertisers, sold on a CPM basis first-come first-serve; it is designed to deliver a controlled frequency of one impression per user [M]. To see its TopView and Top Feed breakdown, create a custom report in the Analytics module, filter Buying type to TopReach and add Ad type as a dimension [M].

#### Smart+ creative reporting
This analyzes performance across 3 dimensions: creative, text and enhancement, and all three can be combined at once to define combinations [M]. A comparison chart compares creative combinations across 3 chosen metrics [M]. The creative dimension includes catalog video, catalog carousel and template catalog carousel formats [M]. Example: if you run 2 videos, 2 texts and 1 enhancement, there are up to 2 x 2 x 1 = 4 combinations to compare [I].

#### Attribution analytics: Touchpoints to Conversion and Time to Conversions
A touchpoint is one exposure to your marketing before a conversion [I].
- Touchpoints to Conversion: the Event Filter selects multiple events (select only Complete Payment to see reporting just for that event) [M]. The Date Filter sets the date range [M]. The Event Count filter offers two counting methods, Once or Every [M]. The Touchpoints filter offers All touchpoints or paths containing 20 or fewer touchpoints, a smaller subset of paths instead of all potential campaigns [M]. The column shows campaign-level paths and how often people were exposed before converting [M].
- Time to Conversions: an event filter (multiple events allowed) and a date filter [M]. It reports time to conversion separately after an ad click (CTA, click-through attribution) and after an ad view (VTA, view-through attribution) [M] and can be filtered to a single ad group [M]. The deepdive table shows the percentage of events captured on each day or hour after ad exposure [M]. Account recommendations on the page can be hidden to show the insights directly [M].

#### Reach in breakdowns
TikTok reach measures message exposure and should not be used to measure population size [M]. Reach numbers are estimates produced by sampling [M]. Reach summed across ad groups usually does not equal total campaign reach, because the same person can be in several ad groups [M][I]. Reach split by a dimension is a close estimate, not 100 percent precise, and its totals can differ slightly from campaign reach [M]. Example: ad groups reporting 40,000 and 35,000 reach add to 75,000, but the campaign might report about 62,000 unique accounts [I]. For campaigns using the Reach & Frequency buying type, the Frequency Breakdown Report shows exact reach instead of estimated reach [M]. Reach estimation differences do not change campaign performance [M]. In the reporting API, reach, frequency and cost per 1,000 reached come only from audience reports with an age, gender, country, province or language grouping, and Business Center reports call reach an estimate [M].

#### Video Insights comparisons
Video Insights opens from the Analytics tab drop-down [M]. Each video group can contain from one video to an unlimited number [M]. Video Key Frame Comparison compares only one pair of videos at a time [M].

#### Common mistakes
- Adding up per-row reach or per-row conversions and expecting the campaign total [M].
- Adding a breakdown and then not seeing rows because no active entity is selected [M].
- Judging component performance on an Instant Page where components were never given distinct names [M].

Sources: F7, F93–F106, F109, F110, F113–F121, F127, F128, F151, F289, F290, F293

### 2.4 Custom conversion reporting

A Custom Conversion is a conversion you define yourself in Events Manager with rules (so that, for example, only some purchases count) [I]. Custom Conversions are not available to every ad account, and at least one must be created in Events Manager before its reporting can be viewed [M]. To validate Custom Conversion events received from the data source, use Events Manager [M].

#### Where they appear
| Place | What it shows |
|---|---|
| Campaign reporting, Breakdown by Custom Conversion | Individual Custom Conversions [M] |
| Custom Reports | Start with Create Report or the Custom Conversion template [M]. Add Custom Conversion Name or ID as a dimension to see each one separately [M]. Use this to compare individual Custom Conversions across campaigns, ad groups or ads [M] |
| View Report, Details tab | Performance by Custom Conversion Name [M] |
| View Report, Metrics tab | Aggregate Custom Conversion figures only; with more than one rule, use Insights or Custom Reports for individual details [M] |

#### Why the rows do not add up
The aggregate Custom Conversions metric counts a conversion only once when it matches overlapping rules, so individual rows may not add up to the campaign's aggregate figure [M]. Worked example: rule A matches 100 conversions, rule B matches 80, and 30 of them match both. The rows show 100 + 80 = 180, but the aggregate counts each once: 180 - 30 = 150 [I]. Neither number is wrong; they answer different questions.

Custom Conversion Rate (Clicks) can be above 100 percent, and the page says this is expected [M]. The page explains that the rate is Custom Conversions divided by clicks, so it can exceed 100 percent [M] ([source](https://ads.tiktok.com/resources/help/article/how-to-view-custom-conversion-reporting?lang=en)). The rate compares conversions with clicks, so a value over 100 percent means more counted conversions than clicks; for example 130 conversions on 100 clicks is 130 percent [I].

#### Other conversion-reporting rules
- Search ads: partial conversions become available after 2 days, most after 3 days, so review keyword conversion reports about 3 days after the campaign flight [M]. If a search ad group has fewer than 5 conversions, optimize its settings and keywords to raise the count [M].
- Conversion data can only be read once there is data: an audience too narrow, or a daily budget too low, can leave too little to report (see 2.5) [M].
- Shop Ads conversions are described in 2.1 [M].

Sources: F47, F109, F129–F141, F169, F170

### 2.5 Audience Insights

[**Audience Insights**](14-glossary.md#audience-insights) is the Ads Manager tool that describes groups of TikTok users (who they are, where they are, what they like) so you can plan and judge targeting. It covers TikTok users active in the last 30 days, based on all paid and organic TikTok data [M]. Its attributes (demographics, location, interests, device, activity) are estimates, not exact data; they are not a guarantee of campaign results; and accuracy can vary with the information provided [M].

#### Tabs
| Tab | What it shows |
|---|---|
| Campaign Potential | Pre-campaign audience insights at the TikTok level [M] |
| Campaign Reach | Post-campaign audience insights that can be combined across campaigns, ad groups and ads [M]. Shows account-level aggregated data by default; filter by campaign, ad group or ad name or ID in the drop-down [M]. Choose dimensions such as Age, Gender, Country or Interest; Export All downloads to Excel [M] |
| Audience Overview | Age, gender, country, state, device OS, device prices (USD only), and top and bottom 10 interests [M] |
| Interests | Top hashtags and ad interest categories for the audience [M] |
| Audience Overlap | Compares a benchmark Custom Audience with up to four other Custom Audience segments [M] |
| Engagement | App opens, app minutes and views per day; daily video uploads, comments, likes and shares per user [M] |

#### Filters
- Location: up to 5 countries or regions, and at least one location is required [M].
- Demographics: age and gender [M].
- Devices: operating system (no limit, iOS or Android), OS version and device price [M]. There is no maximum number of languages in the language filter [M].
- Interests and Behaviors has four optional sub-filters. Three are described: Video Interactions (people who watched to the end, liked, commented on or shared videos), Created Interactions (the kind of creators they interacted with) and Hashtag Interactions (people who watched videos with a specific hashtag) [M]. The pages given here do not name the fourth.

Behavior targeting (setting an ad group to reach people by recent actions) is a related option in the interest and behavior section of the ad group [M]. It can reach users who followed and viewed home pages of a type of TikTok Creator in the past 90 days [M]. Video-related behavior counts only organic video engagement in the past 15 days [M]. Behavior targeting uses a recent window of 7 or 15 days and organic content only; interest targeting uses a remote (long-past) window and covers organic and paid content [M].

#### Other audience-related tools
- Comment Insights has 6 modules: comment trends graph, sentiment ratio chart, comment comparison chart, word cloud, comment audience and all comments table [M]. The trends graph lets you pick two metrics and see trends by day [M]. The sentiment score ranges from -100 to 100 and equals (average positive-comment probability minus average negative-comment probability) x 100 [M]. Example: average positive 0.60 and negative 0.25 gives (0.60 - 0.25) x 100 = 35 [I]. You can correct a comment's sentiment with the Edit icon [M]. In the word cloud, the top 40% of words are blue, 40-80% green and the remaining 20% red [M].
- Creative Center Trends: See Analytics shows a hashtag's trendline, related videos, audience insights, regional popularity and related hashtags [M]. You can search or filter hashtags by industry or time frame [M].
- Selling point insight shows the top 20 selling points within your industry, grouped into categories [M].
- In Market Scope, the Audience Analyst role can access the audience module to create audiences and view audience assets and personas [M]; all Analyst roles have full view and edit access to audience creation [M].

#### Limits that affect reading
A daily budget that is too low may not reach enough people to gather data; an audience that is too narrow or inaccurately defined may stop ads reaching relevant users [M]. Do not read Audience Insights as proof that a campaign will perform [M].

Sources: F27, F28, F107, F143–F171, F227, F280, F294–F298

### 2.6 Creative Insights and best practices

[**Creative Insights**](14-glossary.md#creative-insights) here means the group of Ads Manager and TikTok One views that show how creatives perform. No page found names a single product called Creative Insights, so this section describes the real tools under that heading [I].

#### What the tools show
- Creatives tab in View Report: for eligible videos, key frame analysis reviews engagement at moments such as hooks or end cards [M]. Key frame metrics are estimates and can differ from home page totals (iOS 14 policy is one reason) [M].
- Video Insights: compare video groups and key frames (see 2.3) [M].
- Smart+ creative reporting: creative, text and enhancement combinations (see 2.3) [M].
- Top Ads and selling point views in TikTok One (see 2.1) [M].
- Promote campaigns with several creatives: up to 5 video creatives per campaign; Promote for others, GMV Max and all LIVE ad goals cannot use multiple creatives; all creatives in one order share the same ad goal [M]. Goals that allow it include Boost account (more video views, followers, profile views), More leads (TikTok messages, phone calls, leads) and More sales (website visits, conversions) [M]. It starts from self-posted videos and the Promote Central Page in Business Suite or TikTok Studio [M]. The campaign starts when one video is approved; unapproved creatives are left out until approved; only videos that meet the general Promote requirements can be selected [M]. Creative-level results are on the Individual tab under Promotion results [M]. Creators active in the TikTok Shop Affiliate program can select all five videos, and selections cannot be mixed between the Your videos and Affiliate videos tabs [M].

A video that is not engaging may get little interaction and therefore no data [M].

#### Creative best practices (platform guidance)
| Topic | Guidance |
|---|---|
| Format | Sound, vertical 9:16, at least 720P, content inside the UI safe zone [M] |
| Structure | Hook in the first 6 seconds; content proposition in the first 3 seconds; 5 to 10 words per second of on-screen text [M] |
| Volume | 3 to 5 different creatives per ad group and 3 to 5 diversified ad groups per campaign [M] |
| Testing | Use creatives that differ widely from each other [M] |
| Refresh | Refresh when delivery shows a consistently declining trend or daily new users are low; add new creatives to the existing ad group rather than creating a new one [M] |
| Hands-off option | Smart Creative is suggested for managing creative fatigue [M] |

Mechanism, marked as explanation: a declining trend suggests viewers have already seen the creative, so new creatives give the system fresh material in an ad group that already has delivery history [I].

Sources: F29, F60, F61, F94–F96, F113, F176–F192, F195, F196, F262, F299–F301, F187

### 2.7 Media Mix Modeling data

A [**media mix model**](14-glossary.md#media-mix-model) (MMM) is a statistical model that estimates how much each channel (TikTok, TV, search and so on) contributed to a business result such as sales, using aggregate data over time rather than individual user tracking [I]. The platform's help pages define MMM in a sentence and do not describe how a model is built; they describe the data TikTok supplies and how an MMM partner (a company that builds the model for an advertiser) or an advertiser pulls it [M]. The data granularity is daily [M].

#### Access: two levels
| Level | Who grants it | To whom |
|---|---|---|
| Business Center level (Operator or Analyst) | You or your agency [M] | The MMM partner [M] |
| User level (Operator or Analyst) | The MMM partner's Business Center Admin [M] | Other accounts in the same Business Center [M] |

An advertiser ID missing from the MMM dropdown means you need at least analyst-level permission from the account admin [M].

#### Steps to request the data
1. In Ads Manager, open the Tools tab and click MMM Data Request in the Management section [M].
2. Name the report. The name cannot contain special characters or spaces [M].
3. Choose the advertiser ID or IDs and the date range [M].
4. Country code defaults to All; change it to specific countries if needed [M].
5. Media type defaults to All; you can choose Earned, Paid, or all media [M].
6. Submit. The request shows In progress while processing and Completed when the report is ready to download [M].

The Help Center pages do not list the columns, the file format or the processing time [M]; the developer documentation does (see the end of this section) [M].

#### Related timing facts
A brand-new campaign may show no results immediately because it needs time to gather data [M]. The Compare toggle compares two date ranges [M]. Scheduled report emails come after 5 to 6 hours of processing (see 2.2) [M].

#### Endpoints, history and contents of the data
MMM data can be pulled two ways: through the MMM API or through the Ads Manager interface described above. Both are open to all advertisers and partners with Ads Manager access [M]. A TikTok one-pager adds a third route, Partner Center, which it says is for selected partners, is to be deprecated and gives partial data [M].

The data includes impressions and spend at campaign level and at DMA level, which the Help Center calls US only [M]. On the Help Center page (last updated August 2025), paid data including Pangle covers 4 years and earned data starts on 1 July 2023 [M]. A blog post of 7 October 2025 says up to four years from Ads Manager and does not mention the earned start [M]. On the Help Center page earned data means non-paid impressions and video views from Brand Mission and Brand Effect campaigns [M]; the one-pager also lists Hashtag Challenge and, as a separate line, organic data from GMV Max [M]. The Help Center names Nielsen, MetricWorks and Sellforte as MMM providers TikTok works with, and the blog lists 15 badged MMM partners [M].

The developer guide page walks through three API endpoints (create a request, check its status, get a download link), and its sidebar lists a fourth page for the request history [M]. A new request takes up to 24 hours to process; the download is a compressed CSV file whose link is valid for seven days [M]. The API says the start date of a request cannot be earlier than four years ago [M].

The developer page links a view-only schema sheet, hosted by ByteDance on a Lark (Feishu) host and not on Google Sheets, with a header row of 46 columns (7 counts or costs, the rest ids, names, date, country, US market area, how the delivery was bought, targeting and product labels) and the possible values of the coded columns [M]. The sheet has no conversion, sale or order column [I].

What the pages state and leave out, with the history counted in weeks against Robyn's and Meridian's input rules, is on the maths page [TikTok data for media mix models](maths/mmm-data.md) [I].

Sources: F197–F210, F320–F335, F336–F337

### 2.8 Search Ads reporting

#### Placement and what is reported
When you create a new campaign, Automatic Search Placement is on by default; it does not guarantee delivery on the search results page, and it uses the in-feed auction campaign settings and assets [M]. Some metrics are not supported in its reporting and appear greyed out [M]. To review search performance in a custom report, go to Dimensions, click Targeting, select Ad type and choose the custom report under Reporting [M].

#### Levels and limits
- Search ads performance reporting is available at ad group, keyword and search term levels [M]. Advertisers cannot see creative-level search term or keyword breakdowns in Ads Manager reporting, including View Report tabs, custom reporting and the API [M].
- Match type keyword reporting is supported only for the Traffic search ads objective [M].
- Metrics have a latency of about 8 hours [M].
- Conversion metrics exist only for top conversion keywords; keywords and search terms with low conversions are not shown individually, so totals may not match [M]. Do the full analysis at ad group and campaign level, not keyword level [M].
- iOS 14 SKAN conversion, CPA and CVR data is currently not available for search ads (as of December 2026) [M].
- Brand safety reporting is available only for the TikTok app feed, not TikTok web [M].

#### Counting impressions
A search ad impression counts when at least one pixel of the ad is shown [M]. A click on a search ad in the results page counts as only one impression across the results page and the full-screen search feed ad [M]. If a user leaves and returns, the repeat showing counts as an extra impression [M]. Example: a user sees the ad, clicks, watches, leaves, comes back: 2 impressions [I].

#### Keywords and search terms
Keywords are set only at ad group level [M]. Each ad group allows at most 1,000 positive keywords and 10,000 negative keywords, with positive plus negative not above 11,000; TikTok suggests at least 20 keywords per ad group [M]. Example: 1,000 positive keywords leaves room for 10,000 negatives (1,000 + 10,000 = 11,000) [I]. The Keyword Suggestion Tool in the ad creation flow gives ideas [M]. Advertisers using automatic search placement can see a Search Terms report of organic queries matching their ads [M]. Review delivered search terms to find negative keywords, which stop ads showing for irrelevant or brand-harmful terms [M]. The View Report Search tab shows performance by search term (see 2.1) [M].

Sources: F53–F56, F68, F139–F141, F211–F216, F219–F225, F229, F231–F238

### 2.9 Account balance, tax and data security

#### Balance and tax
Ads Manager deducts tax from the account balance based on daily ad costs, following the region's tax policy [M]. Results can take up to 24 hours to process [M]. The balance shown is an estimate because tax rates float [M]. It uses one of two methods: top-up (tax is charged when money is added, depending on business region) or consumption (tax is deducted daily from daily ad spend) [M]. The help page's examples use a 20% rate and USD amounts that are illustrative only; the real rate and currency depend on region and setup currency [M]. Example under that illustrative rate: 100 USD of daily spend gives 100 x 20% = 20 USD of tax [I]. The page found does not say whether the tax is inside or on top of the spend figure.

Product-level reports use the ad account currency; if the shop currency differs, converted figures can vary with the exchange rate [M].

#### Data Security Verification
Data Security Verification is required to download ad and audience data from the Analytics tab [M]. Steps: sign in to the TikTok for Business account, open the Data Security page, turn it on, enter a phone number or email, click Send Code and enter the code [M]. A verification stays active for 10 days; after that you enter a new code to access advertising data again [M]. TikTok recommends adding both an email and a phone number [M]. The contact does not have to match the one used to sign up [M]. To change a contact, you must first verify the current one [M]. A TikTok One account must also be verified to access all features and reports [M].

Sources: F241–F247, F249–F256, F257, F258, F276, F277

### 2.10 Roles in Market Scope and shop CTA from branding ads

#### Market Scope roles
TikTok Market Scope is available only to select customers, who must contact a TikTok sales representative; some features are limited further [M].

| Role | Access |
|---|---|
| Admin | Full view and edit access to all modules and the account setting page [M] |
| Standard | View and edit all modules; view the account setting page [M] |
| Audience Analyst and all Analyst roles | Audience module: create audiences, view assets and personas [M] |
| Brand Perception Analyst | Brand perception module [M] |
| Merchandise Analyst | Merchandise module [M] |
| View Post-campaign review report | Can view post-campaign review reports [M] |

#### Shop CTA from a branding ad
A call to action (CTA) button that sends viewers to a TikTok Shop. Requirements and steps:
1. A TikTok Shop must be connected to your Business Center [M].
2. Use an existing Spark Ad as the creative for a product anchor link; it cannot point to multiple shops [M].
3. In the ad group, turn on the Call to action toggle for Reach, Video views, Community interaction or Brand consideration [M].
4. For a Traffic campaign with a Shop CTA, the optimization location is TikTok Shop, and placements are TikTok only with Global App Bundle and Pangle off [M].
5. A TikTok Shop deeplink is valid only if grey, and cannot be edited by hand; the link to the Products tab is only in select regions [M].
6. Audience must be aged 18 and over [M].
7. Click Publish all after the ad details [M].

#### Gross revenue versus GMV
When ad gross revenue exceeds shop GMV, Seller Center dashboards may exclude some platform discounts from GMV [M]. Revoking shop authorization does not delete data already in the product-level report [M]. The developer pages define GMV Max gross revenue as the amount the user pays plus all TikTok Shop platform subsidies provided to the user, and Product GMV Max ROI as paid and organic sales attributed to an active campaign, excluding LIVE orders, divided by total ad cost [M]. The basic report Shop gross revenue field is worded slightly differently: the amount people pay, less any sales taxes, plus any product discounts from the Shop platform [M]. At creative level the page warns that ROI mixes organic and paid sales, so high ad spend can lower ROI, and says to use total gross revenue to judge a video [M].

Sources: F58, F108, F193, F194, F261, F263, F264, F269–F275, F277–F282, F171, F344, F345, F346, F347, F348

## 3. Practitioner evidence

No practitioner evidence was found for this module.

## 4. Field hypotheses (untested)

#### Reporting basics and review timing (2.1, 2.4, 2.5, 2.8)
Creator-video claims, to test and not to follow as advice.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video creator, "How to Create TikTok Spark Ads That Actually Convert" [S] | Spark Ad performance is judged by cost per click, cost per add to cart and landing page view rate, tracked with UTM tags and pixels | Put the three metrics in one custom report and compare across Spark Ads for the same week | The platform's pages cover the metrics and custom reports but name no such trio [S] |
| Video creator, "My $20k/Day TikTok Ads *TESTING* Strategy" [S] | Judge test ad sets 9 to 24 hours after launch and keep or kill them | Run identical ad sets, judge half at 24 hours and half at 72 hours, compare final cost per result | Both are true in their own scope. The 9 to 24 hour check is a personal tactic, not TikTok guidance [M][S] |
| Video creator, "TikTok Ads Traffic Campaign Tutorial (Step-by-Step Beginner Guide 2026)" [S] | Landing page view tracking requires a tracking pixel on the destination page | Remove the pixel on a test page and check whether Landing Page View still records | Platform help says pixel tracking at the ad level is optional [M]; whether a page-level pixel is needed is not settled by the pages found |
| Same creator [S] | Review campaign metrics after 5 to 7 days before setting target CPA limits | Compare cost per result on days 1 to 3 against days 5 to 7 | No platform page found gives this number |
| Video creator, "TikTok Ads Awareness Campaign Tutorial (Reach & Brand Awareness 2026 Guide)" [S] | Running awareness for 5 to 7 days is enough to find the real CPM | Track daily CPM; see whether it stabilizes after day 5 | No platform page found gives this number |

#### Custom tables and audience size (2.2, 2.4, 2.5)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video creator, "The NEW way to run TikTok Ads in 2026" [S] | A custom column layout can be saved as a preset and picked from the custom table dropdown at login | Save a column set, log out and in, look for the preset | Partly matches saved custom reports and Custom columns [M]; presets by that name are not on the help pages found |
| Same creator [S] | Custom table columns are chosen in custom table settings (cost, CPM, CPC, CTR, purchases, add to carts) | Open the settings and check those metrics are offered | Consistent with the Custom columns control [M] |
| Video creator, "How to Target Your TikTok Followers with Ads" [S] | The audience manager shows a global size that drops when filtered to one country | Compare size before and after a country filter | Not covered by the pages found; Audience Insights filters need at least one location [M] |

#### Break-even rules of thumb (2.1)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video creator, "The NEW way to run TikTok Ads in 2026" [S] | Break-even point = selling price minus cost of goods; it is the most you can spend per sale. Example: price 40, goods 25, break-even 15 USD [I] | Compute per product | Platform pages do not discuss profit |
| Same creator [S] | Campaign is profitable only when cost per purchase is below break-even | Compare reported cost per purchase with the number above | Not a platform statement; ignores returns and other costs [I] |
| Same creator [S] | Add-to-cart cost is healthy within one-third of break-even (here 15 / 3 = 5 USD [I]) | Check whether such campaigns reach profit | Not a platform statement |
| Same creator [S] | Cut a product when cost per click is above one dollar and add-to-cart costs are outside the target range | Track what the cut products would have earned | Not a platform statement |

Sources: F65–F67, F92, F142, F174, F175, F240, F314–F317, F302

## 5. What is not known

- No platform page found lists the exact formula for CPM, CPC or CTR in Ads Manager; the developer reporting pages describe them in words only (CTR as destination clicks out of impressions, CPC as cost per destination click, CPM as cost per 1,000 impressions), and the formulas shown here are standard arithmetic [I].
- The page says Custom Conversion Rate (Clicks) can exceed 100 percent because it is calculated as Custom Conversions divided by clicks [M] ([source](https://ads.tiktok.com/resources/help/article/how-to-view-custom-conversion-reporting?lang=en)).
- The fourth sub-filter under Interests and Behaviors in Audience Insights is not named on the pages found.
- No page found defines a product called Creative Insights; the tools in 2.6 are the closest.
- Media mix modeling: the Help Center pages do not list the columns, file format or processing time of an MMM data file; the developer pages give the format, the API processing time and a column list (2.7). Still not found: a definition of each column, which columns are filled at which level, and the Ads Manager route's processing time.
- Account tax: the pages found do not say whether tax is included in or added to the spend figure, or which regions use top-up or consumption.
- Whether a pixel is needed for Landing Page View: platform page says ad-level pixel tracking is optional; a creator says one is needed on the destination page (see Hypotheses).
- Some View Report tabs, Custom Conversions, Market Scope, enhanced Smart+ reporting and ad group or ad comparison are limited to eligible or select customers; no page found lists the eligibility rules.
- The ranges for the T-1 delay and TikTok One timestamp lag differ by tool (T-1 for Summary; 24 to 48 hours for TikTok One; about 8 hours for Search ads). The developer page Data latency for reports gives a table for the reporting API: usually 30 minutes for most basic, audience, Business Center and GMV max ads report data, 16 hours for UV metrics, voucher and cash spend, playable and DSA reports and most audience targeting dimensions, 24 hours for audience reports with behavior_id or purchase_intention, and 48 hours for Business Center tax spend; a GMV Max Campaign report from /gmv_max/report/get/ can take up to 24 hours [M]. Other developer pages give different hours for the same reports (audience 10 to 12 hours, GMV Max cost up to 11 hours, Business Center cash, voucher and tax within 48 hours of day end), and no page reconciles them, so there is still no single latency rule across tools [M].

## 6. Check yourself

1. You open View Report Summary on Monday morning to judge "today". Why will today's results be missing?
   **Answer:** The Summary tab has a T-1 delay, so its data is complete only up to the day before today.
2. A teammate builds a custom report spanning a full year of daily data split by many dimensions, and the export fails. What went wrong and what are two fixes?
   **Answer:** The selection was too large. Choose dimensions and metrics selectively and use a shorter timeframe, or use Scheduled running so results arrive at intervals. Also export reports one at a time.
3. A scheduled report was set up three months ago and has stopped arriving. What is a likely cause?
   **Answer:** A scheduled running is cancelled automatically if no recipient downloads its reports for 3 consecutive months.
4. Ad groups report 40,000 and 35,000 reach, but the campaign reports about 62,000. Is something wrong?
   **Answer:** No. The same person can be in several ad groups, so per-group reach does not add up to campaign reach; reach is also a sampled estimate.
5. Custom Conversion rule A matches 100 conversions, rule B matches 80, and 30 match both. What do the rows show and what does the aggregate show?
   **Answer:** The rows show 100 and 80 (180 together); the aggregate counts each conversion once, so 180 - 30 = 150. Neither is wrong.
6. Audience Insights shows that your target group likes a certain interest. Does that prove a campaign aimed at them will perform?
   **Answer:** No. Its attributes are estimates, not a guarantee of results, and accuracy can vary with the information provided.
7. Why can a Smart+ creative report with 2 videos, 2 texts and 1 enhancement show several rows, and how many?
   **Answer:** The three dimensions (creative, text, enhancement) can be combined, giving up to 2 x 2 x 1 = 4 combinations to compare.
8. What does an MMM partner need before they can pull your TikTok data, and where do you request it?
   **Answer:** Business Center level access (Operator or Analyst) granted by you or your agency. The request is made in Ads Manager under Tools, then MMM Data Request in the Management section, where you name the report, choose advertiser IDs, dates, country and media type.
9. Why should you analyze Search Ads conversions at ad group or campaign level rather than by keyword?
   **Answer:** Conversion metrics exist only for top conversion keywords; keywords and search terms with low conversions are not shown individually, so keyword totals may not match.
10. Your team cannot download Analytics data a week after it worked. What should you check?
    **Answer:** Data Security Verification: it stays active for 10 days, after which a new code is needed to access advertising data again.

## 7. Connects to

- [00 — Foundations](00-foundations.md): the core metrics, account structure and roles that every report builds on.
- [10 — Measurement](10-measurement.md): attribution windows and why TikTok and other reports differ, which explains differences you see in these reports.
- [11 — Diagnostics](11-diagnostics.md): statuses and fix lists to use when a report shows delivery or cost problems.
- [20 — Awareness and reach](20-awareness-reach.md): reach, frequency and TopReach reporting for awareness campaigns.
- [21 — Traffic and engagement](21-traffic-engagement.md): landing page view and engagement results that you report on here.
