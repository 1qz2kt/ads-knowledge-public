# 24 — Reporting

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (3 statements that said something was not known corrected from platform pages) · Corrected on: 2026-12-17 (G-09 legacy goal-value page found in an archive); earlier on 2026-12-16 (duplicate sub-sections merged; legacy and dated lines marked; see section 8)

**Where this sits:** This module comes after you know how Google Ads is built, how tracking sends data back, and how conversions are measured. It turns that data into tables, reports and dashboards you can read, and shows what to do when a number is missing or two numbers disagree.
**Read first:** [00 — Foundations](00-foundations.md), [02 — Signals](02-signals.md), [10 — Measurement](10-measurement.md)
**After this you can:**
- Build and adjust a statistics table with the right columns, segments and date range.
- Write a custom column with a formula and pick a data format that shows the result correctly.
- Build a report in the Report Editor, schedule it, and put the key numbers on a dashboard.
- Work out whether a missing or odd number is by design, still arriving, measured differently, or a tracking gap.
- Find the specialist reports (change history, store visits, call reporting and others) and know their limits.

## 1. The idea in plain words

Imagine you run a small shop and every morning you want to know how yesterday went. You could walk around counting by hand, or you could have a sheet that lists each product in a row, with columns for how many were sold, what they cost, and what you earned. Google Ads gives you that sheet. Almost every page in the account is a grid of rows and columns, and most of the work in this module is learning to change which rows, which columns and which breakdown you see.

Sometimes the standard sheet is not enough. You might want to split the numbers by device, or by day, to see where a total comes from. You might want a column the platform does not offer, such as conversions per impression, so you build one with a formula. When you need the same view again and again, you build it once as a report, and you can ask Google Ads to send it to you on a schedule so nobody has to rebuild it. When you want the whole picture on one screen, you collect small views into a dashboard.

Then comes the part that surprises most beginners. The numbers are not always final when you look at them. A sale can happen days after the click, so recent days look weaker than they really are. A column can be blank because a breakdown does not fit it, not because nothing happened. Two screens can show different totals because they use different date ranges or count different things. And sometimes data is missing because tracking was never set up properly, or the ad never ran at all.

A beginner should care because good decisions depend on reading the right number at the right time. Pausing a campaign on an unfinished number, or trusting a report that was filtered without you noticing, costs real money. This module teaches you to build the views you need, and, just as important, to ask a few simple questions before you believe a number or panic about a missing one.

### Key terms used in this module

- [**statistics table**](14-glossary.md#statistics-table): the grid of numbers on most Google Ads pages, where each row is one item (account, campaign, ad group, ad, keyword) and each column is one measure of it, such as clicks. Items default to the order Account, Campaign, Ad group (Asset groups for Performance Max). [I] [M]
- [**segment**](14-glossary.md#segment): a breakdown applied to a statistics table so each row is split into several rows, one per value (for example one row per device). It is a different thing from an audience (data) segment, which is a group of people you can target. [I] [M]
- [**custom column**](14-glossary.md#custom-column): a column you define with a formula built from other columns, constants, functions and filters, calculated in real time inside Google Ads. [M]
- [**Report Editor**](14-glossary.md#report-editor): the Google Ads tool for building your own tables and charts (Table, Line, Column, Bar, Scatter or Pie) from any rows, columns and segments, found under Insights and reports. [M]
- [**scheduled report**](14-glossary.md#scheduled-report): a saved report that Google Ads runs on a repeating schedule and emails in a chosen file format, with a start time that depends on where you created it. [M]
- [**dashboard**](14-glossary.md#dashboard): one screen built from three card types (scorecards, reports and notes) that gathers several views of the account at a glance. [M]
- [**Insights page**](14-glossary.md#insights-page): a page of automatically generated observations about an account or campaign, such as performance changes, search trends and pacing; a type shows only when something qualifies. [M]
- [**conversion lag**](14-glossary.md#conversion-lag): the gap between a click and the conversion it leads to, which can be days, so recent days show incomplete conversion numbers. [I] [M]
- [**change history**](14-glossary.md#change-history): a log of edits made to your campaigns that lets you review changes over the last 2 years and undo most of them within 30 days. [M]
- [**custom variable**](14-glossary.md#custom-variable): a conversion-tracking field you define yourself and then report on by segmenting; it is not a custom column. [I] [M]
- [**store visit**](14-glossary.md#store-visit): a counted visit to a physical store after an ad interaction such as a text ad click or video view; a view-through store visit follows a view without an interaction. [M]
- [**store sales**](14-glossary.md#store-sales): in-store purchases that follow ad interactions, measured from uploaded transaction data; reporting is offered on invitation. [M]
- [**branded searches**](14-glossary.md#branded-searches): searches for your brand within a lookback window (default 7 days, 1 to 30) after someone views eligible YouTube or Demand Gen ads, used for reporting only. [M]

## 2. Mechanics

### 2.1 Statistics table and columns

#### What a statistics table is
A [**statistics table**](14-glossary.md#statistics-table) is the grid of numbers that most Google Ads pages show: each row is one item (an account, campaign, ad group, ad, keyword and so on) and each column is one measure of that item, such as clicks or average cost per click. [I] The items sit in a hierarchy: by default Account, then Campaign, then Ad group; Performance Max campaigns use Account, then Campaign, then Asset groups instead. [M] Almost everything in this module is a way of changing which rows, which columns, and which breakdown of the numbers you see in this grid, so it is worth learning the grid first.

Some columns only exist for some campaign types. For example, the Avg. CPC column (average cost per click, which is total cost divided by clicks [I]) is shown in Campaigns. [M] No platform page found states in general terms which columns each campaign subtype offers; see the hypotheses block below.

Sources: F13, F50

#### Choosing, hiding and saving columns
In the statistics table you can show or hide any column inside a category. [M] You open the column picker with Modify columns, which is also where you add columns such as Value adjustment (Modify columns, expand Conversion options, tick Value adjustment, then Apply). [M] A customized set of columns can be saved under a name, so you can switch between, say, a "traffic" set and a "conversions" set instead of rebuilding each time. [M]

Three behaviours often surprise new users:
- Google Ads remembers the columns you selected per campaign context, so a different campaign type can show a different set from the one you left. [M]
- Some columns are hidden by default. The Quality Score column is hidden by default in the statistics tables of new accounts, and the Keyword, Ad Group or Campaign columns are hidden by default in the paid and organic report, but both can be added. [M]
- If you are a manager account user and drill down into a sub-manager or client account and change columns there, those column preferences apply to all other accounts under the manager account you logged into. Your interface preferences reappear the next time you sign in to the same manager account. [M] Because the preference is attached to the manager login, not to the client you were looking at, a change made while looking at one client can alter what you see for every other client.

Common mistake: assuming a missing number means no data. A column that does not fit the segment you applied (see 2.2) shows a blank value. [M] A column that is not in your set is simply not shown, and a saved column set is the only way to bring back exactly the same view later.

Sources: F27, F37, F41, F44, F51, F56, F68, F17, F274

#### Recommended columns
Google Ads can add a recommended column to your statistics table by itself when it recommends one. [M] The mechanics are:
1. The recommended column appears automatically at the bottom of your column set, below a divider. [M]
2. To keep it, drag it above the divider so it becomes a permanent column. [M]
3. To dismiss one column, select the X icon next to it in the column list. [M]
4. To stop all column recommendations, turn off the toggle called Show recommended columns in your table. [M]

Adding or removing a recommended column changes only your own preferences; other users of the same account keep seeing it until they change it themselves. [M] This matters when two people compare screenshots of the same account and see different columns.

Sources: F62, F63, F64, F65, F66

#### Columns that depend on context
Several columns change meaning with the ad type or the setup, so read the column header together with the campaign type.

**Interactions** is a single column that counts a different action depending on the ad type: [M]

| Ad type | What Interactions counts |
|---|---|
| Auto-generated video ads | Clicks and engagements |
| TrueView video ads | Video views |
| Video app promotion ads | Engagements |
| TrueView for action ads | Engagements |

Other context-dependent columns:
- **Suggested changes** column of a plan shows suggested daily budget and bid target changes. [M]
- **Status** column for ads: when ads are not delivering, check it first to see whether they were disapproved. [M]
- **Account labels** column (manager accounts) sorts client accounts by the custom labels you created. [M]
- **Converted currency layer**: when applied in a manager account, converted values appear below the local-currency values in cost columns and can be sorted and filtered. [M]
- **Value adjustment** column is added through Modify columns, Conversion options. The Conversion value column includes both the original purchase conversion value and the extra segment value you set for customer-segment value. [M]
- **Credited and adjusted metric columns** are added by default to the Invalid Activity Credit Report, which is available only for Search and Performance Max campaigns. [M]
- **Google Analytics columns** are chosen from the Google Analytics drop-down in the column options. Imported Google Analytics data and columns usually appear in Google Ads within an hour, but can take longer for larger accounts. [M] Google signals must be activated to import cross-device conversions from Google Analytics. [M] Some Google Analytics metrics cannot be segmented by dimensions such as device inside Google Ads. [M] Linking lets you see click and cost data alongside Analytics engagement data. [M]
- **Manager account Campaigns page** shows the full performance statistics of client campaigns for the selected date range. [M]

Sources: F11, F33, F348, F349, F17, F18, F21, F22, F39, F40, F166, F167, F175, F43, F45, F46, F47, F48

#### Sorting, filtering and time handling
- **Sorting.** A down arrow in a column header means high to low and an up arrow means low to high. [M] When you sort several columns in turn, the last column sorted decides how the others are ordered. [M] In practice that means sort by the secondary column first, then the main one.
- **Filters hide data.** If an admin cannot see performance data, first check whether active filters are hiding it. [M]
- **Time zone.** Google Ads statistics always reflect local time in the time zone chosen for the account, including daylight saving shifts. [M] The time zone is shown in the Time zone section of Preferences. [M] An account can be set to GMT year-round so it does not move for Summer Time. [M] The option to reset the account time zone exists only in manager accounts; the request must come from an Admin user of a manager account; the reset may only move the time zone eastward; and it can be done only once, after which the zone cannot be changed again. [M]
- **Explanations.** Hover over underlined metrics and click View explanations to open the explanations for that metric. [M] They appear only if the two periods compared are within the past 90 days, equal in length and back to back. [M]
- **Compare.** When Compare is on, the default comparison is the previous period; you can also choose the previous year or a custom date range. [M]

Worked example for the Explanations rule [I]: comparing 1 to 14 November with 18 to 31 October (both 14 days, back to back, inside the last 90 days) qualifies. Comparing 1 to 14 November with 1 to 10 October fails twice: the periods differ in length (14 versus 10 days) and are not back to back.

Sources: F58, F59, F25, F28, F136, F137, F138, F139, F140, F141, F142, F133, F146, F339

#### Charts above the table
A chart can show at most 2 metrics at the same time. [M] Its time interval is set with the Adjust icon above the chart to hourly, daily, weekly, monthly, quarterly or yearly. [M]

Sources: F180, F181

#### Downloading and sharing a table
A statistics table can be downloaded as a report in Excel CSV, TSV, PDF, XLSX, XML or Google Sheets format. [M] Performance data can be downloaded, scheduled as recurring reports, emailed, or exported in several formats. [M] More options in the download menu lets you add segments, compress file sizes and include extra data. [M] Scheduling is covered in 2.5.

Sources: F30, F34, F132

#### Automated rules that use columns
Rules (automated rules) that use columns or column values not supported in the new Google Ads experience stop working and are marked invalid. Filter the Rules table by Rule validity = Invalid to find them. [M]

Sources: F368, F369

#### Common mistakes in this section
- Comparing columns from two accounts without checking each account's time zone and columns preferences. [I]
- Reading a blank cell as zero. Blank means the segment does not fit the column. [M]
- Forgetting that recommended-column changes affect only you, so a colleague's view will differ. [M]

Sources: F37, F63, F28

### 2.2 Segments
The word "segment" has two unrelated meanings in Google Ads. A **reporting segment** splits the numbers in a table. An **audience (data) segment** is a group of people you can target or exclude. Both appear in this section, and the first one is the definition used in the rest of the module.

#### Reporting segments
A [**segment**](14-glossary.md#segment) is a breakdown applied to a statistics table: each existing row is split into several rows, one per value of the segment (for example one row per device), so you can see where the totals come from. [I] You apply one with the Segment icon above the table, and you remove it by opening the Segment icon and choosing None. [M]

Rules that apply to every reporting segment:
- Some segments appear on every tab while others appear only on particular tabs, and some segments can only be applied by downloading a report. [M]
- If a segment does not fit a column, that column shows a blank value. [M]
- The Conversion action and Conversion lag segments (and other conversion-based segments) work only with conversion columns such as Conversions, All conv. and Conversion value. [M] So if you segment by Conversion action while only Clicks and Impressions are shown, you will see blanks, not an error. [I]
- Segmenting by Day is possible only when the date range is 16 days or less. [M] Example [I]: a 30-day range cannot be split by Day (30 is more than 16), but a 14-day range can; for 30 days use Week instead.

Segment types named in the help pages:

| Segment | What it splits | Conditions and notes |
|---|---|---|
| Time | Day of the week, day, week, month, quarter, year, hour of day [M] | Day only for ranges of 16 days or less [M] |
| Device | Campaign data by device (Segment icon, then Device) [M] | Device bid adjustments for device campaigns are made under Where and when ads showed, then Devices [M] |
| Click type | Clicks by type, for example calls split by call type; Travel assets click type for Travel Feeds in Search ads [M] | On Campaigns, Ad groups, Ads or Keywords tabs; if no rows appear, no clicks of that type were received; a downloaded report shows -- instead of summary total rows; the Travel assets click type report is not available for Performance Max or Performance Max for Travel Goals; in Report editor add Click type as a row [M] |
| Conversion name, category, source | Conversions by what was counted [M] | Works with conversion columns only [M] |
| Conversion lag / Days to conversion | Conversion columns split by how many days passed; up to 19 rows [M] | Conversion columns only [M] |
| Ad format | Results by format [M] | Available for Demand Gen and most Video campaigns, excluding Video Action Campaigns; the Viewable Rate column shows data only after the format segment is applied [M] |
| Network | Results by network [M] | Some Play Store video placements may be reported under the Search network [M] |
| Ad destination | Where the ad sends people [M] | On the Campaigns page click the Segment icon and choose Ad destination; its sub-segments can filter reports [M] |
| Time, Device, Organic and paid (analytics table) | Analytics table rows [M] | Chosen with the Segment icon [M] |
| Custom variable | Data you define in your conversion tag (see 2.3) [M] | Click the Segment icon above the table; add conversion columns such as All conv. or All conv. value first [M] |
| Value rules (Audience, Location, Device or No Condition) | Net adjustment from value rules [M] | The Google Ads UI shows the maximum value determined at bidding time [M] |
| SKAdNetwork conversion value | Apple's iOS install-attribution reporting (SKAN) [I] | Conversion values can have only 64 possible values; the redistributed fine conversion value segment replaces the original in the default SKAN view, the original remains accessible, and Google recommends replacing the original with the redistributed one; null values are redistributed only when SKAdNetwork attribution credit equals Won, otherwise they stay Unavailable [M] |

Sources: F125, F126, F127, F131, F134, F135, F147, F148, F149, F150, F151, F152, F153, F154, F16, F37, F112, F113, F114, F115, F116, F117, F118, F128, F174, F179, F256, F257, F258, F325, F326, F330

#### Reach metrics as a special case
Reach metrics (how many different people saw your ads) can only be segmented by week or month. [M] The cross-device statistical models behind total ad reach are calculated at the country level. [M] If the timeframe is longer than 92 days, or the table is segmented by quarter or year, the reach table shows a hyphen instead of a value. [M] Worked example [I]: a 120-day range shows hyphens, so split the work into ranges of 92 days or less (for example 90 days) and read each separately.

Sources: F122, F123, F124

#### Conversion timing segments
Conversions are recorded some days after the click, so recent days look incomplete. The Days to conversion segment splits the conversion columns into up to 19 rows by days passed. [M] Bid simulator conversion estimates may not appear when customers take a long time to convert. [M] Conversion and conversion value estimates are shown on the Bid Strategy report and the campaign tables. [M]

Sources: F177, F178, F179

#### Audience (data) segments
These are lists of people, not breakdowns of numbers. They are created and managed in Audience manager, opened from the Tools icon, then the Shared library menu, then Audience manager; it opens on the Your data segments page by default. [M] The Audience segments table shows at most 50 data segments at a time. [M]

Types and how they are filled:

| Type | How members get in | Notes |
|---|---|---|
| Website visitors | A website visitors segment can be created only after the Google tag is added to the website [M] | Rules use custom parameters in the tag (below) [M] |
| App users | Based on in-app actions; the Any Action window defaults to 30 days and can be set to a maximum of 540 days [M] | Needs conversion tracking that sends in-app action data to Google Ads; must still meet size requirements to run in Search, Google Display Network, YouTube and Demand Gen; combining actions with AND gives users who did both A and B, usually a smaller group than A or B; they become eligible for ads while users run other apps on the Display Network [M] |
| Customer lists | Uploaded customer data [I] | Minimum 100 active users in the last 30 days for Search and for customer lists [M] |
| Caller segments | Generated automatically; individual members cannot be added or removed [M] | Open in Audience manager or on the Audiences page [M] |
| Custom combination | Links two or more existing segments with AND logic [M] | |
| Combined segments | Intersect attributes such as detailed demographics, affinities, life events or your data segments to form audience personas [M] | See below |
| YouTube data segments | People who viewed, subscribed, liked or added to a playlist [M] | Link the YouTube channel first; sharing data no longer used; not created from bumper or non-skippable in-stream views [M] |
| User ID segments | Built from a top-level user_id parameter in the global site tag [M] | See below |
| Starter and default segments | Created automatically from users who previously interacted with your ads or business, or by the tag (All visitors, Shopping cart abandoners) [M] | Automatically created segments cannot be edited or removed [M] |
| Hotel ad audiences | App user audiences, Website visitors, Similar segments, Custom combination or Customer lists [M] | |

Size and timing rules:
- Google Ads shows ads only to data segments with more than 100 users. [M] Data segments targeting the Display Network, the Search Network, and customer lists need at least 100 active visitors or users in the last 30 days. [M]
- A newly created data segment or custom combination can take up to 24 hours before a campaign reports impressions. [M]
- A combined segment with 1,000 or fewer members is not served, and campaigns or ad groups targeting it are automatically paused. [M] Worked example [I]: a combined segment of exactly 1,000 members does not serve; at 1,001 it can.
- Reach estimates for a combined segment ignore campaign-specific settings. [M]

Managing segments:
- Pausing a segment suspends it from the ad group or campaign it is linked to, but a paused segment keeps adding users. [M] A removed segment is labeled removed and leaves the main table while it keeps that label. [M]
- Segments used to generate other in-use segments cannot be removed. [M] Manually created segments can be changed; automatically created ones cannot. [M]
- On the Display Network, a changed membership duration applies only to visitors added after the change. [M]
- Segments can be enabled, paused or removed from the Show table view of the Audience segments card. [M] In Audiences, the blue Edit menu can pause, enable, remove or automate segments and change bid adjustments or maximum CPC and CPM bids (CPM is the price per thousand impressions [I]). To remove an exclusion, tick its checkbox and click Remove in the blue menu bar. [M]
- To add segments to targeting, use Edit audience segments in the Audiences segment module, tick the checkbox and click Save. [M] Google suggests audience ideas from large amounts of aggregated advertising data. [M] In Google Ads Editor open Keywords and targeting in the type list and select Audiences. [M]
- You can create several lists per channel but cannot use one list on several channels. [M]
- An App campaign for engagement requires a defined audience. [M]

Sources: F155, F156, F157, F164, F165, F168, F169, F170, F171, F172, F184, F185, F211, F223, F224, F225, F226, F227, F229, F230, F231, F232, F233, F234, F235, F241, F243, F244, F245, F250, F251, F255, F267, F268, F269, F270, F271, F272, F275, F81, F82, F158, F159, F160, F161, F340, F345

#### Combined segments in detail
Combined segments can be created as a list, accessed from the audience picker, edited, removed, or reused across campaigns and ad groups, including Display and Search campaigns. [M] A combined segment must include at least one audience segment before any exclusion can be added, and exclusions affect only that combined segment, not other audiences in the campaign or ad group. [M] Targeting mode narrows campaign reach to the selected segments and allows bid adjustments. [M] The combined segment report shows impressions and views for each one; find it through Tools, Shared library, Audience manager, then Combined segments in the top bar and Apply. [M] Apple's App Tracking Transparency (ATT) policies may affect data segments and Customer Match segments on iOS 14 traffic, including exclusions. [M]

Sources: F246, F247, F248, F249, F252, F253, F254, F265, F266

#### Website segments and the Google tag
The exact custom parameter names and values in the global site tag decide who lands in each data segment, and they must be used exactly as in the templates, not translated. [M] If the tag is set up, Google Ads creates default segments such as All visitors and Shopping cart abandoners; they cannot be deleted, but you can add them to ad group targeting or build your own rule-based segments. [M] The Google Ads optimized segment needs at least one data source on the Audience sources page or the data segment construction flow. [M]

To use your own parameters: add them to the global site tag first; if an event snippet already exists, add them to it; check that Segment members is set to Visitors of a page; add AND conditions with the AND button to the right of the parameter; choose parameters from the URL drop-down with an operator such as contains, equals or starts with. [M] The parameter event_id cannot be used as a custom parameter for audiences (use custom_event_id in the dataLayer). [M]

Page-type values that fill the default segments, by industry: [M]

| Industry | Segment | Tag value required |
|---|---|---|
| Education | General visitors | edu_pagetype on all pages; excludes people already in program searchers, program viewers, conversion abandoners or past converters |
| Education | Program viewers | edu_pagetype = program on course or program pages |
| Education | Conversion abandoners | edu_pagetype = lead on form pages |
| Education | Past converters | edu_pagetype = complete on conversion pages |
| Flights | Flight viewers | flight_pagetype = offerdetail on flight details pages |
| Flights | Conversion abandoners | flight_pagetype = cart on checkout pages |
| Flights | Past converters | flight_pagetype = purchase on booking confirmation pages |
| Hotels and rentals | General visitors | excludes property searchers, property viewers, conversion abandoners, past converters |
| Hotels and rentals | Property viewers | hrental_pagetype = offerdetail on hotel and rental pages |
| Hotels and rentals | Conversion abandoners | hrental_pagetype = conversionintent on booking pages |
| Hotels and rentals | Past converters | hrental_pagetype = conversion on confirmation pages |
| Jobs | Job viewers | job_pagetype = offerdetail on job description pages |
| Local deals | Deal viewers | local_pagetype = offerdetail on deal and offer pages |
| Retail | General visitors | excludes product viewers, shopping cart abandoners, past buyers |
| Retail | Shopping cart abandoners | ecomm_pagetype = cart on cart pages |
| Retail | Past buyers | ecomm_pagetype = purchase on purchase confirmation pages |
| Real estate | General visitors | excludes listing searchers, listing viewers, conversion abandoners, past converters |
| Real estate | Listing viewers | listing_pagetype = offerdetail on listing pages |
| Travel | Listing viewers | travel_pagetype = offerdetail on travel option pages |
| Travel | Conversion abandoners | travel_pagetype = conversionintent on booking form pages |
| Travel | Past converters | travel_pagetype = conversion on booking confirmation pages |
| Custom | General visitors | excludes searchers, product or service viewers, conversion abandoners, past converters |

Common mistake [I]: the Education General visitors segment is filled only if edu_pagetype is on all pages, so a missing tag on some pages silently shrinks it. [M]

Sources: F184, F185, F186, F187, F188, F189, F190, F191, F192, F193, F194, F195, F196, F197, F198, F199, F200, F201, F202, F203, F204, F205, F206, F207, F208, F209, F210, F220, F221, F222, F355, F360, F361, F362, F363, F364

#### User ID segments
Segments that use User ID cannot be used for Display campaigns, but can target across Google properties including Search, Shopping and YouTube, and extend coverage to signed-out traffic on Search and YouTube. [M] They need a top-level user_id parameter in the global site tag with a non-PII value (PII is personally identifiable information such as a name or email [I]); the advertiser must generate user_id values that stay the same for each user across sessions, browsers and devices. [M] Only account owners or administrators can upload user_ids data files through the Google Ads API. [M] The parameter can also support cross-device linking. [M]

Sources: F259, F260, F261, F262, F263, F264, F371

#### YouTube data segments
Besides what the table above says, YouTube channel and Masthead data segments do not populate new memberships for ads on non-Google websites. Reporting for them shows 0 under Size: Display in Audience insights. [M] For the channel subscribers segment, non-artist channel subscribers are automatically added to subscriber events on the Official Artist Channel; if a video's channel info shows the non-artist channel, existing data segments keep working as before. [M]

Sources: F162, F163, F237, F238

#### Audience reports and insights
The audience report has five key modules. [M] The Demographics page shows audience statistics even when no demographic targeting is added, and demographic reports are reached from the Audiences, keywords, and content drop-down in the section menu, then Audiences. [M] Persona audience insights and asset audience insights appear only with enough impressions, interactions and unique converters to identify segments. [M] To compare audience sizes with Google Ads, check the Advertising segment in GA4 (Google Analytics 4). [M]

Sources: F395, F32, F213, F76, F77, F228

#### Customer segment value
The customer segment value you set is used by default in all campaigns that optimize for customer acquisition or retention. [M] The guidance Google gives for these values is directional only and must be set to fit each business. [M] The extra value you set shows up in the Conversion value column (see 2.1). [M]

Sources: F119, F331, F18

#### Migrating app audience segments to GA4
Applies to engagement campaigns moving from third-party or Firebase events to GA4. For best performance, also replace audience segments from other sources with GA4-based segments. [M] Do not run a new Firebase-event campaign against a third-party-event campaign when they attract the same users, because they can bid against each other. [M]

Procedure:
1. Check that both the app attribution partner and GA4 are directly linked to the account where you verify segments. [M]
2. For each targeted segment, create a duplicate and a Firebase-sourced copy, both with 7-day membership durations. Only App Users segments need to be recreated and validated. [M]
3. Wait 7 days for them to populate, then compare membership in Audience manager with the date range set to the last 7 days. [M]
4. Flip the campaigns to GA4 first: in the campaign bidding settings click the x to remove the third-party event, then click the GA4 event to add it. Monitor performance for one week. [M]
5. If there are no major issues, flip the audience segments one week after the campaigns; the originals change source, because the validation segments are not used for targeting. [M]

Constraints: each segment to migrate must be targeted only by campaigns that are also migrating; a segment shared with non-migrating campaigns needs a new GA4 segment for the migrating campaign. [M] If segment rules are lost after skipping a step, click cancel instead of save and start over; the original rules remain. [M] For a custom conversion report, filter Conversion Source to Third-party app analytics and set the date range to the last 30 days. [M] Worked timeline [I]: segments created day 0, compared day 7, campaigns flipped day 7, segments flipped day 14 if no issues appear.

Sources: F12, F90, F91, F92, F93, F94, F95, F96, F97, F98, F99, F100, F101, F102, F324, F400

### 2.3 Custom columns

#### What a custom column is
A [**custom column**](14-glossary.md#custom-column) is a column you define yourself with a formula built from other columns, constants, functions and filters, instead of picking a ready-made metric. Google Ads lets you use spreadsheet-style functions directly inside the product, and the calculation is made in real time. [M] Custom columns can be filtered, sorted, downloaded and used in the performance summary chart like standard columns. [M] Manager account (MCC) users can create custom columns and apply them to child accounts or to all campaigns, and can also create one on the Performance page. [M] You add and manage columns through Modify columns (see 2.1). [M]

Why this matters: standard columns cannot answer every question, for example "conversions per impression" or "value from one particular conversion action only". A formula answers it without exporting to a spreadsheet. [I]

Sources: F342, F343, F344, F341, F291, F17

#### Writing the formula
The formula editor has a visual mode and a text mode. [M]
- **Columns.** In visual mode a column must be picked from the dropdown so it becomes an oval. [M] In text mode, column names are case-insensitive but must match the listed column name exactly. [M]
- **Operators.** An operator such as * must sit between each column, constant, function and parenthetical expression; two columns side by side with no operator are an error. [M]
- **Numbers.** Use a period as the decimal separator in both modes (five-and-a-half is 5.5) and no thousands separator (three thousand twenty is 3020). [M]
- **Quotes.** Text values must be wrapped in double quotes; numbers, standard columns and true/false values must not be, because quotes turn the value into text. [M]
- **Fixed text values.** Columns with a fixed set of text values, such as Enabled, always return English text in a formula. [M]
- **Filters.** A filter narrows a column to some of its values. In text mode you add one by typing a period straight after the column name, with no space, then the filter name. A filter category with nothing selected does not filter the metric. [M] Columns that are not numeric or have no applicable filters, such as Campaign Name, cannot be filtered in a formula. [M]
- **Filters that do not fit.** A Conversion Source filter on a Clicks column makes the custom column show a dash, because Clicks cannot be filtered by Conversion Source. [M]

Sources: F7, F8, F9, F10, F293, F294, F295, F296, F297, F303, F311, F320, F321, F322

#### Data format
The Data format tells Google Ads how to display the result. [I]

| Format | What it does |
|---|---|
| Number (default) | Shown to 2 decimal places [M] |
| Percent | Multiplies the result by 100 and shows a percent symbol with 2 decimal places [M] |
| Currency | Shows the currency symbol of the row's data, even if the formula is not really a currency value [M] |
| Text, True/False, Date | Available as data formats; these columns cannot be selected in a chart [M] |

After a custom column is first saved its Data format cannot be changed; to switch among Number, Percent and Currency copy the formula into a new custom column. [M] Editing a formula so the output type changes between number, text, true/false or date prompts you to save it as a new custom column. [M]

Worked examples [I]:
1. **Conversions per impression, Percent format.** Conversions = 12, Impressions = 4,000. The formula Conversions / Impressions gives 12 / 4000 = 0.003. Percent multiplies by 100, so the cell shows 0.30%. In Number format the same cell would show 0.00, which hides the value, so choose Percent.
2. **Value per click, Currency format.** Conversion value = 600.00 and Clicks = 300. The formula gives 600 / 300 = 2.00, shown with the row's currency symbol, for example 2.00 in the account's currency.
3. **Summary rows.** Values in summary rows are calculated across that row horizontally. [M] Campaign A has 10 conversions on 500 impressions (2.00%) and Campaign B has 30 on 3,000 (1.00%). The summary row computes (10 + 30) / (500 + 3,000) = 40 / 3,500 = 1.14%, not the 1.50% you would get by averaging the two row percentages. [I] A custom column containing a non-addable column in its formula, such as Campaign Name, has no value in summary rows. [M]

Sources: F298, F299, F300, F304, F305, F306, F307, F308, F323

#### Referencing other custom columns
A custom column can only reference other custom columns owned by the same account. [M] It cannot be removed while another custom column references it. [M] It may directly reference no more than 5 other custom columns, references may not form a chain longer than 4, and they may not reference each other in a cycle. [M]

Sources: F292, F309, F317, F318, F319

#### Limits
| Limit | Value |
|---|---|
| Custom columns owned by one account | 1,000 at most [M] |
| Formula length in text mode | 10,000 characters at most [M] |
| Different filter types in one formula, across all its columns | 2 at most [M] |
| Values per filter | No limit [M] |
| Other custom columns referenced directly | 5 at most [M] |
| Reference chain length | 4 at most [M] |

Sources: F313, F314, F315, F316, F317, F318

#### Saving, errors and where a column can be used
A custom column can be saved only if it has a valid name, a valid formula and a Data format that matches the formula. [M] If it will not save, look for a red error message below the formula area or under the column name. [M] A column shows a dash in a row where the formula has no valid value for that row. [M] A custom column cannot be added to a table if its formula uses columns or filters the table does not offer. [M]

Common mistakes:
- Wrapping a number in quotes, which makes it text. [M]
- Typing a decimal comma or a thousands separator. [M]
- Filtering a metric by something it cannot be filtered by, which gives dashes. [M]
- Choosing Currency for a ratio and getting a currency symbol on a non-money number. [M]
- Expecting to change the format later. [M]

Sources: F301, F302, F310, F312, F303, F293, F294, F311, F300, F305

#### Custom variables (a different feature)
Custom variables are conversion-tracking fields you define yourself and then report on by segmenting; they are not custom columns, though the two can be combined. [I] The reporting side is described in 2.2 (Segment icon, plus a conversion column such as All conv.). [M] The rules:
- Set up the conversion tracking tag on your website before setting up custom variables in it. Creating the variable in Google Ads first is optional; a variable added to the tag appears automatically for activation. [M]
- Custom variable columns in an offline conversion file must already be defined and activated before upload, and their names in the import column names must be lowercase. [M]
- Names and values must not include personally identifiable information (PII), or you may receive a warning. [M]
- Strings are limited to 100 characters; each conversion event snippet may contain only one value per custom variable. [M]
- Values beyond the first 100,000 for any custom variable are not recorded; if more are needed, create new variables. [M]
- Custom variables cannot be adjusted after an offline conversion upload (currently not supported), and a later upload of the same conversion with the same variable type overwrites the earlier value. [M]

Sources: F372, F373, F374, F375, F376, F377, F378, F379, F380, F381, F382, F16, F330

#### Custom parameters and labels
Custom parameters, used in URLs and tags, are separate from custom columns. You can create up to 8 custom parameters at any account level except the account level itself; a name can be up to 16 alphanumeric characters; a value can be up to 250 characters and may include ValueTrack parameters. [M] When custom parameters share a name, Google Ads uses the most specific one, for example an ad-level parameter over an ad-group one. [M] Labels can be applied to keywords, campaigns, ad groups and ads to filter and review data. [M]

Sources: F351, F352, F353, F354, F347

### 2.4 Report Editor

#### What the Report Editor is
The [**Report Editor**](14-glossary.md#report-editor) is the Google Ads tool for building your own tables and charts from any rows, columns and segments, instead of the fixed tables on each page. It can build Table, Line, Column, Bar, Scatter or Pie reports. [M] You reach it from the Insights and reports drop-down in the section menu. [M] To create a custom report, select Campaigns, then Insights & reports. [M] Predefined reports (dimensions) now sit under Insights and reports, then Report editor, to the right of the blue plus button. [M] One help page says store visit reports are found in the Campaigns menu, so the pages are not worded the same way as of December 2026 (see the unknown list). [M]

Sources: F443, F403, F442, F399, F404, F450

#### Building a report
1. Open Report editor and either start a blank report or pick a predefined report or template from the Template gallery. [M]
2. Pick the report type (table or chart). [M]
3. Add attributes and metrics by dragging tiles onto the blue highlighted areas of the canvas; the list of attributes is on the right side menu. [M]
4. Add filters. Entire-report filters cannot filter on a specific value like fewer than 10 clicks; such filters go on individual columns. A column filter on Impressions can, for example, show only ads with more than 1,000 impressions. [M]
5. Optionally add conditional formatting, which works only on numerical metrics such as clicks, conversions and impressions. [M]
6. Save it. A customized predefined report can be viewed later only if you select Save. [M]

Further behaviour:
- With more than one account selected, the canvas shows a preview with some data greyed out. [M]
- A report can compare two chosen date ranges with the Compare toggle in the date range selector. [M]
- Hierarchical tables and charts have no limit on the number of rows and columns. [M] Chart drilldown hierarchy is supported only by bar, column and pie charts; default hierarchy is Account, Campaign, Ad group (Asset groups for Performance Max). [M] Drilldown state is not kept when the report is saved. [M]
- Reports can be downloaded or emailed in a choice of formats. [M]
- The report date range defaults to the available period of the selected campaigns and can be narrowed (reach report). [M]

Sources: F392, F404, F410, F412, F357, F358, F359, F431, F444, F448, F176, F49, F50, F436, F460, F459, F461, F109

#### Saved reports and manager accounts
- Saved reports are visible to everyone who has access to the account. [M] A saved report not accessed for more than 18 months is automatically removed. [M]
- Reports saved from downloads on pages other than the Report Editor do not work the same way as Report Editor reports. [M]
- Manager account (MCC) users can create, edit, save and apply reports to specific child accounts or all campaigns; predefined reports opened in a manager account include extra Account and Customer ID columns. [M] From a manager account you can create, download and manage account-level and campaign-level reports for all client accounts, including sub-manager linked accounts. [M]
- When the manager account Reports page reaches its storage limit, new reports replace the old ones. [M]
- Level filters such as Directly linked do not limit the report, which still includes non-directly linked customers. [M]
- Sign in with the Google account that has access to the account you want to report on. [M]

Scheduling is covered in 2.5. The start times depend on where the schedule was created: Report editor schedules start at 3 AM account time (3 AM Pacific if the account has no time zone), while reports scheduled from statistics tables start at 1 AM (individual accounts) or 5 AM (manager accounts), Pacific time without a time zone. [M] Both are true under their own conditions.

Sources: F420, F421, F430, F432, F433, F434, F435, F446, F447, F449, F453, F143

#### Data freshness and what gets removed
Clicks in reports update about every hour, impressions every few hours, and some reports only once a day; the paid and organic report is updated once a day. [M] Google Ads filters invalid clicks from reports automatically. [M] Report Editor removes rows with 0 clicks or impressions from a downloaded report. [M] To see complete conversion data, set the date range to end at least 30 days ago, or longer if the conversion window is longer. [M] Worked example [I]: with a 45-day conversion window and today being 5 December 2026, end the range on 21 October 2026 or earlier; with a 30-day window, 5 November. A retracted conversion, or one adjusted to a value of 0, is removed from reports and later adjustments are not processed. [M] Use standard campaign reports, not placement reports, to verify billing and total delivery. [M]

Sources: F416, F417, F425, F419, F418, F437, F452, F456

#### Common reports and where to find them
| Report | Where and conditions |
|---|---|
| Distance | Report editor template gallery under When and where ads showed, or Predefined reports, then Locations, then Distance; available only for Search Network and Shopping campaigns; with location assets shows performance at varying distances from the business [M] |
| Hotel Destination | Report Editor, Hotel group; choose Destination in the page menu to show all Hotel destination categories; the initial Travel Category report is only for advertisers with Hotel campaigns [M] |
| Hotel attributes | Report Editor builds custom reports with hotel attributes; Hotel group metrics cannot be viewed, but Hotel ID metrics can; audience reports for hotel ads can be built here or via the Google Ads API [M] |
| Landing page | Report editor, Predefined reports, then the Basic Landing page card [M] |
| Stores | Under Insights and reports, only when location assets are set at account level; after a store asset is upgraded, historical store data appears in the report editor tab [M] |
| Call details | Report editor, Call Details under Assets (Legacy); call recording is set up and managed only by users with Administrative access; call details cannot be viewed for Performance Max when Ad group is a column; unanswered calls after business hours do not appear without voicemail or a call service and are not billed [M] |
| Invalid Activity Credit Report | Template gallery in Report Editor; Search and Performance Max only; the original click stays in its month and its credit is applied to the following month; Click Quality Form for investigating invalid clicks, poor-quality form submissions, clicks outside location targeting or sudden cost increases [M] |
| Full value of web and app - Awareness | Template gallery, Performance summary section; the web campaign can be Search, Performance Max, Shopping or Display [M] |
| Reach (Digital Video, Digital Video plus Traditional TV) | Demographic defaults to Female and Male aged 18-99 and can be narrowed; reach percentage uses the selected country's census population; TV parameters are only in the report using licensed third-party TV data; Digital Video and TV periods should be as close in length as possible, overlap as much as possible, ideally identical start and end dates [M] |
| Placement (App campaigns) | Created from Report editor in the Insights and reports menu [M] |
| Paid and organic | Organic traffic cannot be filtered to a subset of the linked domains; updated once a day [M] |

Legacy asset data remains accessible in the Reports page after migration. [M] Avoid comparing Search and Hotel performance directly; check other factors first. [M]

Sources: F392, F445, F218, F428, F402, F405, F401, F458, F461, F462, F463, F464, F415, F398, F454, F455, F466, F465, F61, F451, F412, F21, F120, F121, F410, F19, F406, F407, F408, F110, F457, F425, F426, F394, F14

### 2.5 Scheduled reports

#### What a scheduled report is
A [**scheduled report**](14-glossary.md#scheduled-report) is a saved report that Google Ads runs by itself at a repeating time and then delivers, so that nobody has to open the account and rebuild the table by hand. Precisely: when you save a report you choose how often it is sent (for example daily or weekly) and in what file format, and the platform emails it to you or to other users of the account at those times. [M] The same help pages say the file format can be CSV, XML or PDF depending on the screen you schedule from; downloads in general are offered as .csv, .xml and other formats. [M] A scheduled report also refreshes the data in the connected sheet on the chosen schedule, in addition to sending the email. [M]

Why it exists: a number you read once is a snapshot; a decision such as "pause this campaign" needs the same table, built the same way, on a regular rhythm. The schedule fixes the table so that the rhythm does not depend on a person remembering to build it.

#### Two places to create one, and two start times
You can schedule a report from two places, and the platform's help pages give a different start time for each. Both are true, under different conditions. [M]

| Where you schedule it | Account type | When the run starts | If the account has no designated time zone |
|---|---|---|---|
| A statistics table (the table of campaigns, ad groups and so on) | Individual account | 1 A.M. in the account's time zone | Pacific Time |
| A statistics table | Manager account | 5 A.M. in the account's time zone | Pacific Time |
| The Report Editor ("Create and manage reports") | Individual account | 3 A.M. in the account's time zone | 3 A.M. Pacific Time |

Worked example [I]: an individual account's time zone is Central European Time. A daily report scheduled from its Campaigns table starts at 01:00 Central European time; the same report built in the Report Editor starts at 03:00. A manager account's table report starts at 05:00. The starting time is when the run begins, not when the email is guaranteed to be in an inbox, so plan for the email to arrive some time after it. [I]

What this drives: do not build a morning routine around a report that starts at 3 A.M. and a second one that starts at 1 A.M. as if they used the same data cut-off; check which of the two routes made the report. [I]

Where the settings appear: the **Reports** page is where you review, edit, delete or create reports, including their frequency and recipients; new reports start with the plus button in its upper left corner; you can show all saved reports or only the ones you created. [M] When you schedule from a statistics page, any campaign or ad group filter on that page is carried into the scheduled report. [M] Deleting a report removes its configuration from the report configuration tab. [M]

Common mistake: scheduling a report from a table with a filter you later forget about. Because the filter travels with the report, the emailed numbers cover only the filtered rows, not the whole account. [I]

#### Manager accounts and several accounts in one report
A manager account's Reports page stores all scheduled reports plus up to 100 non-scheduled ones. [M] Manager reports can be downloaded as .csv, .tsv, .xml, .csv.gz, .pdf or .xml.gz, and Excel is also offered. [M] In a manager report the accounts can be listed by account name or by account label. [M]

When a report covers several selected accounts, the on-screen preview shows grayed-out data; the full data for every selected account appears only in the downloaded file. [M] For a very large amount of data a table may also ask you to download a report instead of displaying it. [M] Email-only users of a manager account receive a report only when it is shared with all account users who can view reports. [M]

Sorting a table only reorders rows; it never removes or hides data, so a sorted report and an unsorted one contain the same rows. [M]

#### Downloads, formats and the Report Editor
The Report Editor lets you sort, filter, download, save and share reports. [M] Performance reports can be downloaded as Excel, csv, tsv, pdf, xlsx, xml or Google Sheets. [M] A date range you choose applies across the whole account until you change it, and the default Campaigns view shows the last 30 days. [M]

#### Handing over a report when people change
A new user who takes over an account should be added to any scheduled reports, because a schedule is tied to its recipient list, not to the account's job titles. [I] [M] To move scheduled scripts to a new user, the old email account must disable the scripts first. [M] Admins can download the list of unmanaged users from the Review unmanaged users section. [M] A scheduled solution (a script run on a schedule) must be authorized so the script can make changes on the advertiser's behalf, and its frequency and time frame are chosen from the Schedule drop-down menus. [M]

#### Do not confuse report scheduling with ad scheduling
"Ad schedule" is a campaign setting that controls the days and hours ads can show; it is not a report schedule. It appears in the same help area because the Ad schedule, Devices and Locations reports moved to Insights and reports, under When and where ads showed, on a horizontal tab. [M] Ad scheduling bid adjustments require a campaign that uses the Maximize clicks bid strategy; when the scheduled adjustment ends, normal campaign bids return unless other adjustments are set. [M] In the help page's example, the maximum bid then falls to $1.20 USD with the +20% location adjustment still applied. [M] Smart campaigns allow ad scheduling by day and time, and a temporary pause that resumes automatically; neither is available for the video goal. [M] Settings you can change for several campaigns at once include status, location targeting, budget, campaign end date, ad rotation, delivery method, language and ad schedule. [M] Campaign drafts do not support the Ad schedule report or scheduled email reports. [M]

Sources: F474, F477–F478, F481–F483, F490–F496, F498–F503, F507–F518, F520, F555, F572, F665, F714, F841–F842, F845, F855, F884

### 2.6 Dashboards

#### What a dashboard is and where it lives
A [**dashboard**](14-glossary.md#dashboard) is one screen that gathers several small views of your account (numbers, tables and notes) so you can read the state of the account at a glance instead of opening several tables. Precisely: a Google Ads dashboard is built from three card types: scorecards, reports and notes. [M]

Where it appears depends on which layout your account shows (as of December 2026):
- Older layout: dashboards are in the Reports menu at the top of the account. [M]
- New layout: dashboards move to Insights and reports > Dashboards, on the left-hand side, with updated scoping features. To create one, open the Campaigns icon, choose Insights and reports, then Dashboards. [M]

#### The three card types
| Card | What it holds | Detail the help pages give |
|---|---|---|
| Scorecard | One headline metric | Can show a sparkline (a tiny trend line), the percent change and the absolute change [M] |
| Report | A table or chart | Built like any report, with its own filters if you set them [M] |
| Note | Free text | For labels or explanations for whoever reads the dashboard [M] |

Worked example [I]: a scorecard for Conversions, last 7 days against the 7 days before. This week 120, last week 100. Absolute change = 120 − 100 = +20 conversions. Percent change = 20 ÷ 100 = +20%. The scorecard shows both so a small account (+20 on a base of 100) is not mistaken for a large one.

Filters can be applied to the whole dashboard or to individual cards in edit mode. [M] If a card behaves differently from the others, check whether it has its own card-level filter before assuming the data is wrong. [I]

#### Building one: steps
1. Open Insights and reports > Dashboards (or the Reports menu in the older layout). [M]
2. On your first visit to the starter dashboard, select Save As before you edit it. [M]
3. Add scorecards, report cards and notes; set filters for the whole dashboard or per card. [M]
4. Save, then share or download it (see below). [M]

Manager account users can create dashboards and apply them to specific child accounts or across all campaigns, and can build scorecards that show data across accounts. [M]

#### Who can see it and how to share it
Dashboards can be viewed by anyone with access to the account, except people with email-only access, and can be shared with anyone who has access to the account. [M] Users with email-only access can still receive a dashboard that is shared by email. [M] To share with people who have no account access, download it: downloading produces a single PDF of the whole dashboard. [M] A PDF is a snapshot; it does not update. [I]

#### AI Dashboards (closed beta)
AI Dashboards are available only to selected advertisers in a closed beta. [M] They can generate a dashboard from one prompt and refine it over several turns. [M] Their Dashboards link sits alongside Campaigns and Goals in the account. [M] They visually highlight a KPI change above a threshold that the page describes as tentatively 10 percent. [M]

The platform's page contradicts itself on actions: one passage says AI Dashboards can pause or resume campaigns and ad groups and edit budgets directly; another says that currently they cannot export data, save reports, or edit entity statuses and budgets. [M] Treat editing from an AI Dashboard as unconfirmed until you see it in your own account. [I]

Common mistakes: building a dashboard in the starter without Save As; sharing a dashboard link with someone who has email-only access and expecting them to open it in the account; reading a PDF as live data. [I]

Sources: F505–F506, F532, F541–F546, F562–F568, F876–F878

### 2.7 Insights page

#### What it is
The **Insights page** is a page in Google Ads that lists automatically generated observations about an account or campaign (a change in performance, a trending search, a budget that is pacing too fast) so you do not have to find them by comparing tables yourself. In the older layout, reach it from the Insights and reports drop-down in the section menu under the Campaigns icon; under the new layout, Insights is the first page in that drop-down. [M] Insights update daily and new ones may appear over time. [M] A drop-down at the top right switches them between the last 7 days and the last 28 days. [M] Insights can be viewed at account level or at single-campaign level, but some insight types exist at only one level for certain campaign types. [M]

#### The insight types and when each shows
| Insight | What it tells you | When it does not show |
|---|---|---|
| Performance insights | Significant changes in campaign goal-aligned metrics over the past 7 or 28 days [M] | When no significant change is found (also true of performance shifts, auction insights and change history insights) [M] |
| Search terms | Search terms that triggered your ads in the past 28 days, grouped into categories and subcategories [M] | When there is not enough search query data in the date range, or no business-related category is significantly trending [M] |
| Search trends | Rising search interest for business-relevant categories [M] | When there is not enough historical query data for those categories [M] |
| Demand forecasts | Products and services that may see rising search interest within the next 180 days, from historical data [M] | When no business-relevant category is estimated to grow significantly [M] |
| Budget pacing | Whether spend is on track against the daily budget [I] | Shown only for active campaigns with a set average daily target that have run long enough [M] |
| Target pacing | Progress against your target [I] | Only if the campaign uses Target CPA or Target ROAS [M] |
| Persona audience insights | Who the audience is [I] | Available only for Video Action Campaigns [M] |
| Diagnostic insights | Why a new campaign is getting nothing | Appear after creation if the campaign has received no traffic or conversions [M] |

An insight type also will not show if the account has no campaign compatible with it. [M] "I see no insight" therefore usually means "nothing qualified", not "something is broken". [I]

#### Reading search trends
Search trends are listed in the Search trend table. Week over week trends compare the last 7 days of search volume with the previous 7 days. [M] The trend value runs from 0 to 100, where 100 marks the most popular period and 50 means that period was half as popular as the peak. [M]

Worked example [I]: a category shows 100 in the peak week and 50 this week. This week's interest is 50 ÷ 100 = half of the peak. The number is relative to that category's own peak, so a 50 in one category cannot be compared with a 50 in another as raw volume.

#### Reading demand forecasts
Demand forecasts are found by opening the Insights and trends drop-down and clicking Insights. They appear in the Predicted trend table at account or campaign level. [M] The search terms behind a trend can be reviewed over the last 7 or 28 days. [M] Forecast data is updated daily and predictions are replaced with real data when it is available. [M] In a manager account, forecasts combine data from all accounts but can be separated by account, and are shown in a table titled Trending in the next 90 days. [M] The platform's pages describe the forecast window as 180 days in one place and name the manager table "next 90 days" in another; no page found explains the difference. [I]

Manager accounts show two tables on the Insights page, and search volume in their columns includes searches from all countries within the account. [M]

#### What to do with them
A search-terms insight can lead to adding irrelevant terms that triggered your ad as negative keywords, so the ad stops showing for them. [M] A search term that does not fit your business can also be turned off and later turned back on. [M] A budget or target pacing insight leads to a bid or budget review; a diagnostic insight leads to a settings check. [I]

#### Branded searches
**Branded searches** count the searches people make for your brand within a lookback window after viewing eligible ads. [M] Facts to know before relying on them:
- They are available only for YouTube and Demand Gen campaigns, are always on, and do not need a Search Lift experiment. [M]
- The lookback window defaults to 7 days and can be set from 1 to 30 days; attribution is last-click view-through, so the last ad viewed gets the credit. [M]
- Brand mapping must be configured (set up through your sales representative), and after that branded searches can take up to 7 days to appear. [M]
- They are for reporting only: they cannot be used for bidding optimization, and they do not appear in the Conversions column, which holds only conversions used in bidding. The conversion action is Primary, but the Consideration goal cannot be added to a campaign for optimization. [M]

#### Audience insights thresholds
A segment with at least 100 users is shown in Audience insights; a caller segment becomes eligible after it reaches 1,000 members. [M] A short membership duration can stop a data segment from collecting enough cookies. [M]

Common mistakes: reading the 7-day and 28-day views as the same thing; expecting a pacing insight on a campaign that does not use Target CPA or Target ROAS; expecting branded searches to appear immediately. [I]

Sources: F575–F591, F592, F595–F599, F609–F618, F627, F633, F654, F661, F675, F680, F685–F686, F743–F747, F598, F602, F811

#### How the comparisons are made

The [**Insights page**](14-glossary.md#insights-page) is a screen in Google Ads that shows automatically generated observations about your account, such as which metrics moved and which products or services people are starting to search for. You do not build it; the system fills it. This part covers only what the platform's help pages say about how the comparisons are made.

#### Insight types appear and disappear
An insight type may not appear for every account or campaign at every moment [M]. The reason is not published; a plausible reading is that each type needs a certain pattern in your data before it can be shown [I]. Decision it drives: an empty or missing insight is not an error and is not proof that nothing changed; check the standard tables instead.

#### Trend comparison windows
Trend insights compare two fixed windows of 28 days each [M].

| Trend type | Current window | Compared with |
|---|---|---|
| Month over month | The last 28 days | The previous 28 days [M] |
| Year over year | The last 28 days | The same 28 days one year earlier [M] |

Worked example [I]: if the last 28 days produced 2,800 clicks and the previous 28 days produced 2,500 clicks, the month-over-month change is (2,800 − 2,500) ÷ 2,500 = +12%. A "month" here is 28 days, not a calendar month, so a trend never lines up exactly with a calendar-month report. Common mistake: setting your own date range to a calendar month and expecting the same percentages as the Insights page.

#### Upcoming trends
The upcoming trends section lists products and services where demand is forecast to rise significantly within the next 180 days [M]. It looks forward; the month-over-month and year-over-year trends look backward.

#### Unclassified queries
Some search queries cannot be assigned to a category and stay unclassified [M]. Any report that groups queries by category will therefore have a remainder that belongs to no group [I].

Sources: F951, F952, F953, F973, F1007

### 2.8 Missing data and discrepancies

When a number is missing or two numbers disagree, work through four questions in this order. Each question has a different cause and a different fix. [I]

#### Question 1. Should this row or column exist at all?
Many "missing" numbers are by design.
- A keyword appears in a report only if it received at least one impression in the reporting period. [M]
- Conversion actions appear in campaign-level reporting only if they are Primary and added to the campaign's Marketing Objective. [M]
- Columns show no value when an incompatible segment is applied; Clicks, Impressions and Cost show a blank when a conversion-based segment is applied. [M] The ad destination segment is not compatible with every metric, for example view-through conversions for video and app campaigns, and view-based metrics such as Views and VTR do not apply to image ads. [M]
- Only enabled custom variables can be used for reporting; after a paused variable is re-enabled, reports show only data recorded after that point, which leaves a data gap. [M]
- Placements below the reporting limits are grouped into the Total: other category, and placement-level reports can show lower totals than the main interface because low-activity placements are excluded for privacy. App campaign placement reports currently offer impressions as the only performance metric. [M]
- For very large accounts the default all-accounts view on the Campaigns page may not display data, and a manager report across several accounts shows grayed-out data until downloaded. [M]
- Impressions can be fractions such as 1.1 or 51.8 when eligible impressions are split between campaigns, and estimated frequency in the Reach and frequency view uses sample group data, so unique users and clicks can be decimals. [M] Google Ads registers only one ad impression per search because browsers cache results pages. [M]

#### Question 2. Has the data finished arriving? (delay)
A conversion can happen days after the click that led to it. [I] That gap is [**conversion lag**](14-glossary.md#conversion-lag). The platform's help pages give these timings:

| Data | Delay or behaviour |
|---|---|
| Conversion reporting | Can lag by 15 to 48 hours, especially for non-last-click attribution models [M] |
| Conversions after the click | Can be reported up to 90 days after the click, depending on the chosen conversion window [M] |
| Recent days with conversion adjustments | Estimates may be lower if the period is affected by conversion delay and adjustments were used [M] |
| Google Analytics import | Usually under one hour, longer for larger accounts; site conversion data can be viewed after 24 hours following Analytics setup [M] |
| Store visits | Standard reporting delay: the past 5 days may show 0 conversions; reported on the date of the ad interaction, not the visit [M] |
| Demand forecasts | Updated daily; predictions replaced by real data [M] |

For which day a conversion is dated to (click or conversion) and a worked bridge from orders to reported conversions, see the [attribution maths page](maths/attribution.md). [I]

Where to see lag in the product: hover over a campaign in the Conversions column of the Campaigns table; open Segment > Conversions > Days to conversion; or use the scoreboard hovercards. Annotations appear when the chosen date range is affected by conversion lag, and recent data is affected more than old data. Smart Bidding users see conversion delay in bid strategy reports when more conversions may arrive. [M] Use the Days to conversion segment to decide how long to wait before reading a day's conversion numbers. [M]

Worked example [I]: yesterday a campaign shows 4 conversions. If the Days to conversion segment shows that, historically, about half of conversions arrive after day 3, then yesterday's 4 is likely well under its final figure. Waiting past the typical lag, rather than pausing the campaign today, avoids reacting to an incomplete number.

Common mistake: comparing this week's partial conversions with last month's finished conversions and concluding performance fell. [I]

#### Question 3. Are the two numbers measuring different things?
| Situation | Why the numbers differ |
|---|---|
| Adjusted CTR lower than first reported | Invalid clicks found after the billing period can lower it [M] |
| Monthly credit totals off by a tiny amount | Rounding at the minimum billable unit [M] |
| TV cost | Only an estimate from a third-party data provider; may not match actual media spend [M] |
| Organic and paid traffic in the YouTube Creator Partnerships Analytics tab lower than YouTube watch page figures | Reporting delays [M] |
| Store report counts not matching campaign totals | Removed locations are hidden by default; show them through the 3-dot menu [M] |
| Store visits at manager level | With manager-level conversion tracking, each visit counts once, so manager store visits should equal the sum of the client accounts [M] |
| App SKAN conversion values | Actual conversion values can be missing when postback data has not passed the privacy tier threshold, leaving unavailable fields; use the original SKAdNetwork conv. value segment to avoid discrepancies with other SKAN reports; some unavailable conversions may remain even after redistribution [M] |
| Google Ads versus an app analytics partner (AAP) | Aligning conversion windows is not mandatory but can reduce discrepancies [M] |
| App migration comparison | Migrate only campaigns whose conversion discrepancies have passed your acceptable threshold; after changes, wait another 7 days before checking membership changes [M] |

#### Question 4. Is the tracking itself incomplete?
- Google Analytics imports: pages not tagged for Analytics leave gaps, so imported data will be incomplete; data collected before May 2016 is not available in Google Ads (as of October 2019); data can be imported from only one view per property and a maximum of 10 properties. [M] A "view" is a Universal Analytics term, so read the view rule as legacy [I]: standard Universal Analytics properties stopped processing data on 1 July 2023, and 360 properties with the one-time extension on 1 July 2024. [M]
- Custom variable data containing private customer data such as email addresses or phone numbers triggers a Private data found warning and must be removed. [M]
- App ad destination data on iOS appears only if app_open_source is correct; if it is missing or wrong, iOS app deep link data will not appear. [M]
- Data lists created in Google Analytics can be edited only in Google Analytics. [M]
- To undo a retraction of conversion data, reupload it with slightly different timestamps, such as a few seconds later. [M]
- To exclude a disrupted period from bidding, use Tools > Budgets and bidding > Adjustments, then Exclusions (Seasonal is the neighbouring option for a seasonality adjustment). They are not in account settings. [M]

#### Upload errors
After a bulk upload, find errors by clicking Download results on the report row. [M] If an upload reports conflicting changes, make sure no one else is editing the account and retry. [M] After a timeout, download the results, remove completed rows, and start a new upload with the unfinished rows. [M] No Undo button means the bulk action cannot be reverted or an undo was already performed. [M] For failed offline conversions, the reason each conversion failed is listed in the Results column of the downloaded error spreadsheet. [M]

Sources: F472–F473, F496, F516, F529–F530, F608, F620, F634, F686, F688–F689, F691, F693, F695, F697–F699, F700–F702, F705–F710, F712, F716, F718, F720, F722–F723, F765, F784, F788, F839–F840, F843, F856–F857, F864, F870–F872, F901, F918, F920–F921, F924–F927, F628, F701, F709, F783, F859, F939, F1270

#### The same problem, sorted by cause

Two numbers that should match often do not. Almost every case falls into one of five causes: the screens use different scopes or date ranges, the data was changed after it was first counted, another system counts differently, the data never arrived because tracking is broken, or the ad never served. This section goes through each cause with the facts the platform publishes.

#### Cause 1: scope and date range differ between screens
- **Below-country breakdowns do not add up.** Metrics shown below country level may not add up to campaign totals, because some impressions only match at country level [M]. Example [I]: a campaign with 10,000 impressions may show 9,200 when you add up its cities; the other 800 are impressions the system could place only in the country.
- **Hotel breakdowns are nested.** Hotel state can be reported only after subdividing by country or region, and hotel city only after subdividing by country and state [M]. Travel Promotion Ad traffic has no price bucket and shows UNSPECIFIED in the Google Ads API [M]. A restricted budget reduces the number of eligible impressions [M].
- **The date range follows you.** Google Ads saves each user's viewing preferences separately for that user [M]. In a manager account, changing the date range in one account changes it for all accounts under that manager [M]; the platform began saving viewing preferences at manager account level in October 2019 [M]. If a colleague's number differs from yours, compare date ranges first [I].
- **Comparing ranges.** The chart can compare two date ranges side by side [M].
- **Selection too large.** If a selection of accounts is too large to display, Google asks you to narrow it to fewer accounts [M]. The account picker shows All accounts with a count, for example 3 accounts [M].
- **Ratio arithmetic.** The help pages give two reference examples: 10 interactions on 1,000 impressions is an interaction rate of 1% [M], and interactions costing $0.30 and $0.40 USD average $0.35 USD [M]. Use them to check a column you doubt: rate = interactions ÷ impressions, average cost = total cost ÷ interactions [I].
- **A conversion column with no actions chosen.** A conversion metric with no conversion actions selected is not filtered [M]; it counts everything, so it can be larger than a column that selects specific actions [I].
- **Long ranges and Analytics.** Comparing long date ranges can include periods when Google Ads and Google Analytics accounts were not linked [M].

#### Cause 2: data is changed after the fact
- **Credited clicks.** Google issues credits for invalid activity found after an invoice, where appropriate and possible [M]. *Credited clicks* are clicks credited back for invalid activity found after the billing period ended; *credited amount* is the money credited back [M]. You pay only for valid clicks and interactions [M]. Clicks near the end of a billing cycle may be identified as invalid right after it closes, creating a timing mismatch [M]. Worked example [I]: 4,000 clicks at an average $0.50 USD show $2,000 USD of cost in the report; if 40 clicks are found invalid after the cycle closes, 40 credited clicks and $20 USD credited amount appear later, so the invoice is $1,980 USD while the report you exported earlier still shows $2,000 USD.
- **Retracted conversions.** Re-adjusting a conversion that was already retracted gives no error, but the adjustments are ignored [M]. Undoing a retraction by reupload requires the conversion counting option to be set to every conversion [M].
- **Ad edits create a new ad.** Saving an ad-level URL option change sends the ad for review and removes the old ad [M]. The old ad's history therefore stays with the removed ad, not the new one [I]. Applying an ad variation creates new ads and stops the variation from running [M].
- **Copies start empty.** A copied campaign does not carry over any campaign, keyword or ad history [M].

#### Cause 3: another system counts differently
- **Ad attribution platforms (AAPs).** AAPs typically credit a single ad for each conversion, so Google and AAP reported numbers can differ [M].
- **Imported Google Analytics metrics.** Each relevant Analytics property must be linked to Google Ads; four websites need four linked properties [M]. Mobile app property metrics cannot be imported from Analytics into Google Ads [M]. Imported Analytics metrics are visible to everyone who uses the Google Ads account [M]. Unlinking or editing an existing Universal Analytics link needs only administrative access to the Google Ads account [M]; after unlinking, Analytics goals or transactions are no longer imported into Google Ads [M]. Universal Analytics was the default property type for websites before October 14, 2020 [M]. Google Analytics 4 has since replaced it: standard Universal Analytics properties stopped processing data on 1 July 2023, and 360 properties with the one-time extension on 1 July 2024 [M].
- **Mixed-level conversion tracking is not supported** [M]. Do not combine tracking set at different levels and expect the totals to reconcile.
- **Analytics goal values (legacy).** Goals are how Universal Analytics defined results, so read these rules as history: the help page they came from ("[UA] Create, edit and share goals") returns 404 on its live address, but an Internet Archive copy captured on 13 April 2026 holds the same rules, so the rules stood on 13 April 2026 [M]; whether the page was withdrawn after that date is not known [I]. Goal templates are only available after an Industry Category is selected in the account property [M]. Every goal type except Smart Goals can be given a monetary value during setup [M]. An Event goal has an empty goal value if no Event value was defined [M]; to use the Event value as the goal value, set the goal value option to YES [M]. For Ecommerce goals the goal value comes from the transaction value in the Ecommerce tracking code [M], so leave the goal value blank when the goal is also tracked as an Ecommerce transaction or purchase [M]. Mistake to avoid: filling in a goal value for an Ecommerce goal can count the same revenue twice [I]. The archived page also says a view holds at most 20 goals [M]. It is about Universal Analytics, not Google Analytics 4 [M].
- **Call reports.** The caller phone number is shown for most calls longer than 15 seconds, except in India and Japan [M]. Call recordings stay available for 30 days after the call date [M]; MCC and direct users with Admin or Standard access can play them once recording is enabled [M]. Recording currently works only for ads using US-based phone numbers [M], and call ads and assets with an unverified domain cannot be played back even when recording is on [M]. Reported calls appear in the Smart campaigns dashboard only when the campaign's phone number has a Google forwarding number assigned [M], do not work for ads on Google Maps [M], and do not change how often an ad is shown or its position [M]. A missing caller number or recording is usually one of these limits, not lost data [I].

#### Cause 4: tracking never delivered the data
1. **Tag placement.** The Google tag snippet must be pasted above the closing head tag of the site code [M].
2. **Tag string.** The tag string must match the variable name used in your conversion tag [M].
3. **Consent.** The consent default code must be placed at the very top of the head tag, before the consent management platform (CMP) script [M]; this order is critical for the CMP to work [M]. The consent script URL placeholder must be replaced with your actual website domain [M].
4. **Auto-tagging.** GCLID and GBRAID (the click identifiers Google adds to landing page URLs) require auto-tagging to be turned on in Google Ads settings [M]. On a manager account, auto-tagging is turned on under Admin > Manager account settings [M].
5. **iOS app events.** For consented users, session_start events with a GCLID are used; for unconsented users, session_start events must include a valid GBRAID [M]. The Firebase or third-party analytics account must be linked to the Google Ads account [M].
6. **User ID uploads.** Every user must have a unique User ID [M]. Personally identifiable information must not be passed in the user_id [M]. Uploaded IDs must match exactly the IDs sent through the global site tag [M], and the tag must belong to the Google Ads account (or a linked manager account) that uploads them [M].
7. **Page-type parameters.** Dynamic remarketing needs a page-type parameter in the global site tag that matches your business type: edu_pagetype for education, flight_pagetype for flights, hrental_pagetype for hotels and rentals, job_pagetype for job listings, local_pagetype for local deals, ecomm_pagetype for ecommerce or retail, listing_pagetype for real estate, travel_pagetype for travel [M]. Sites that fit none use dynx_pagetype [M].
8. **Conversion data on SKAdNetwork.** SKAdNetwork installs counts the postbacks or tracked events Apple attributes to the app where the postback sequence equals 0 [M].
9. **Migrating app analytics.** Before migrating to GA4, GA4 must be linked with every Google Ads account linked to third-party app analytics, the app must already use the Google Analytics for Firebase SDK, and every event you plan to bid on must be implemented in the app [M]. Note which account-level conversion actions are Primary and which GA4 events replace them; then set third-party primary goals to secondary and GA4 secondary goals to primary [M].

#### Cause 5: the ad never served
Work from the top; an ad can fail at several levels at once [I].

| Check | What the help pages say |
|---|---|
| Structure | A Google Ads account has three levels: account, campaigns and ad groups [M]. |
| Status | An ad is Not eligible and does not serve when its campaign or ad group is paused, removed, ended, pending or incomplete [M]. A removed campaign cannot be resumed or restored [M]. |
| Resume gaps | Resuming a campaign enables only the campaign level; paused ad groups and keywords inside it must each be resumed manually [M]. |
| Budget | If an enabled campaign is not delivering, check that its daily budget is not used up or set to $0 USD [M]; its keywords must also be enabled [M]. |
| End date | You set an end date for each campaign and all its ads stop when it is reached [M]. |
| Review | Google reviews most ads within one business day; complex reviews may take longer [M]. Under review means the ad can serve only if it complies with policy [M]. A disapproved ad receives no impressions [M]. Eligible (limited all locations) means policy restrictions and targeting settings stop the ad running in targeted locations [M]. Minor edits can start a new review [M]. |
| Paused items | Paused ads are still reviewed against policy [M], but a paused campaign can stop its assets from being reviewed [M]. |
| Drafts | Creatives in draft campaigns are not reviewed, so they stay Under Review until the draft is applied [M]. |
| Keywords | Keywords with no impressions for a 90-day period will eventually be disabled [M]. |
| New Display | New GDN campaigns take 12 hours before approved ads start serving [M]. |
| Silence over 24 hours | If it has been longer than 24 hours without impressions, check that the ads are not classified as sexual content [M]. |
| Policy detail | Advertisers on Smart Mode must switch to Expert Mode to see full policy information [M]. |
| Lists | A remarketing list that does not meet the minimum active user thresholds will not serve ads [M]; video campaigns cannot serve when targeting or excluding closed or removed remarketing lists [M]. |
| Limited audiences | Combining two or more audience criteria with AND can greatly reduce audience reach [M]. Excluding the unknown demographic category may also exclude part of your target audience [M]. |
| Ad suggestions | No ad suggestions are created when any of your ads have limited approval or are disapproved [M]; trademark-only limited approval is still eligible [M]. |

Customer list thresholds depend on upload date. The requirement of 100 active users applies only to lists uploaded or refreshed after February 1, 2024; lists uploaded before that date must still have at least 1,000 matched users [M]. Conversion-based customer lists appear only after the Turn on conversion-based lists box is checked [M].

Sources: F1271, F1191, F1240, F1241, F1238, F1239, F1245, F1246, F1247, F1159, F1153, F1181, F1154, F1155, F982, F1120, F1046, F1047, F1048, F1049, F1211, F1212, F1167, F1203, F1096, F1040, F1149, F1150, F1148, F1056, F1057, F1058, F1025, F954, F957, F958, F959, F960, F961, F1222, F1265, F1266, F1267, F1268, F1250, F1251, F1252, F1147, F1269, F1041, F1042, F1043, F1054, F1067, F1052, F1053, F1055, F1232, F1233, F1234, F1235, F1168, F1169, F1170, F1171, F1172, F1173, F1174, F1175, F1176, F1026, F994, F995, F996, F997, F1110, F1099, F1123, F1124, F1130, F1126, F1127, F1004, F1098, F1102, F1101, F1100, F1105, F1103, F1104, F1108, F1117, F1119, F1146, F1106, F1201, F1144, F1221, F1121, F1224, F1225, F1198, F1199, F1202, F1270

### 2.9 Other reports

This section covers the specialist reports. For each, the points are what it measures, where it is, and what limits it.

#### Where the common reports are
- Ad schedule, Devices and Locations reports: Insights and reports > When and where ads showed. [M] That page lists all placements, including automatic targeting such as keywords, topics, remarketing and audiences; long or private placement URLs may be shortened and partly stripped, so they can lead to a different page. [M]
- Cross-campaign columns: filter by campaign type with the Views bar at the top of the Campaigns page. There are 3 cross-campaign reporting columns, including Interactions and Interaction rate; Interactions counts clicks for text ads. [M]
- Removed campaigns: a removed campaign cannot be edited or resumed, but its history can be viewed; show it from the filter menu > Attributes > Status. [M]
- A manager account's Performance page shows account-level data for all client accounts; spend totals are hidden for client accounts in a different currency unless the Converted Currency layer is applied. Date range, page size, home page and some table settings sync across accounts in a manager account, and column preferences sync by table and campaign type. [M]
- Legacy assets: after migration, upgraded asset reporting stays in the assets table; historical stats for legacy assets are viewable only in Reports under Assets (legacy). [M]
- Call recordings can be played only in the Google Ads interface and cannot be downloaded. [M]

#### Location and distance reports
The Targeted locations view shows performance by the locations you targeted; the Matched locations view shows performance by where your ads appeared (open it from Campaigns > Insights & reports > When and where your ads showed). Location reports show only location target types within the country you target; when targeting the United States they can break data down to postal code, university, airport or congressional district. [M] Distance reports require location assets, and the distance can exceed the targeting radius because it is measured to the store shown in the ad. [M]

Worked example [I]: you target a 10 km radius around Store A, but the ad shows Store B, 14 km from the user. The distance report records 14 km, which is larger than the radius, because it measures to the store in the ad.

#### Demographics
Demographic tabs are Age, Gender, Household Income, Parental Status and Combination. The Demographics module can be set to Campaign view, Ad Group view or Account view; "Show table" displays conversions, impressions and cost per segment, charts can show clicks, conversions or impressions, and extra metrics can be added through Columns. To change demographic targeting, select the relevant tab and edit it. [M]

#### Paid and organic
This report needs a Search Console account for your website linked to Google Ads, and is opened from Insights and reports within the Campaigns menu. It counts only text ads (not Shopping or click-to-download ads). Organic data starts from the date you began importing it, and is based on all domains linked to the account with no way to filter to a subset. Ads are limited to the languages and locations you target, but organic listings are not limited by targeting, and paid spend does not change organic ranking. [M]

#### Store visits
A **store visit** is a counted visit to a physical store after an ad interaction such as a text ad click or video ad view; a view-through store visit follows a view without an interaction. [M]
- Eligibility: the conversion action is created automatically once the account meets the requirements, Google cannot guarantee eligibility, locations must be verified in the Business Profile, location assets must be enabled for all campaigns, and each sub-account must meet requirements on its own, not the manager account. [M]
- Where counted: by default under All conversions; to appear in Conversions the goal must be an account-default goal. Store visit columns exist only in campaign, ad, ad group and keyword reports and are not available for some campaign types, including Video. Segmenting by Conversion source shows a Store visits segment. [M]
- Timing: reported on the date of the ad interaction; the past 5 days may show 0; recent values keep changing, so check only after the conversion window has passed. [M]
- Cost per store visit includes only interactions that could lead to store visits, so interactions without conversion tracking or through search partners are excluded from the value-divided-by-cost figure. [M]
- Diagnostics: a store visits conversion action must exist before you can open the Diagnostics page; its Data thresholds check shows whether privacy thresholds are met and the Conversion value check shows whether a custom value was added. [M]
- Store report: shows in-person visits per location, with local actions and store visits by default; counts all conversions for the location, not only the Conversions column; can include conversions from ads for nearby locations; local actions use last-click attribution; call clicks do not show whether calls connected or their length; removed or outdated locations appear only through the 3-dot menu. [M]

#### Store sales
**Store sales** are in-store purchases that follow ad interactions, measured from uploaded transaction data. Reporting is offered on invitation; check eligibility with a Google representative first. [M]
- Reporting covers Search, Shopping, Video, Display, Demand Gen and Performance Max; the default conversion window matches store visits (30 days), and changing it changes both. Conversions can take 2 to 7 days to appear after allowlisting, and up to 7 days after an approved upload. [M]
- Columns appear automatically at campaign or ad group level once allowlisted; for a custom column tick Store sales under Filter conversions by. Store sales conversions and value flow into All conv. and All conv. value automatically; the account-level report exists only at the account where the file was uploaded. [M]
- Uses: omnichannel measurement, customer list integration and Smart Bidding; the data can also create Customer Match lists. A third-party data partner can submit hashed data for you. [M]
- Upload format: parameters and headers in English (data in any language); columns separated by commas and values by single semicolons; required columns Conversion Name, Time, Value and Currency; at least one user identifier; Parameters row without quotation marks; split files that time out. For SFTP "File not found", check the URL, name and password. [M]
- Upload status is shown in the Status column of the Uploads page under Conversions (direct uploads only, not the API); errors are downloaded with Download errors in the Actions column. An upload can fail if average transaction value differs strongly from the 90-day average, the currency code mismatches history, there are too few transactions, or too few are matched to customers. [M]

#### Call reporting
Reported calls show the caller's full number only for calls longer than 15 seconds, when possible. In countries without Google forwarding number support, reported calls are unavailable and call metrics show as call clicks. Reported calls currently exclude Google Maps, search terms with low volume may not receive a forwarding number, and the forwarding number appears only on ads shown on mobile or desktop Google search. Showing ads to callers requires 1,000 calls in the last 30 days at account level; previous callers' numbers cannot be viewed or targeted. [M]

#### Custom variables and custom columns for conversions
Each variable in the conversion event snippet appears as a row on the custom variables page. Only core conversion metrics can be segmented by custom variables; ratio metrics such as conv. rate or Cost/conv. cannot. A custom column can still show cost per conversion for one action as Cost divided by Conversions filtered to that action. [M] Example [I]: cost $300, Booking-action conversions 12, so $300 ÷ 12 = $25 per booking. Conversion value rule reporting covers all conversions, not only those in the Conversions column. [M]

#### Search campaigns for Travel and Hotel
Google's pages, as read on 16 December 2026, still give Travel campaigns as migrating to new Search campaigns for Travel from Q3 2026 and Hotel campaigns from Q4 2026, with a manual switch possible earlier; no page read says the Q3 step has happened. Impressions can be split by ad format (Text, Travel Promotion Ads, Booking Links); standard impression share uses eligible impressions capped at 1 per auction; Search top impression share is unavailable for Travel Promotion Ads and Booking Links; impression share is not shown below 10%. Price bucket and Hotel price difference % remain for Booking Links only. Bid adjustments run from -100% to +900%; the CPC bid is no longer multiplied by nights booked. [M]

#### App and creator reports
SKAN install and in-app event reporting is the SKAdNetwork conversions custom report, opened under Reports > Goals and conversions > SKAdNetwork conversions. [M] View-through conversions (VTC) are counted when a conversion request matches a view within 24 hours; optimization is currently available only for Android app campaigns; VTCs for targeted conversions on eligible inventory are reported in the Conversions column, while the VTC column keeps ineligible inventory and non-targeted events. [M] Ad destination reporting requires connector pings to Google, with app conversions set as primary for most metrics. [M] YouTube Creator Partnerships Analytics shows one combined view of linked creator videos, with a Linked videos performance tab and a Creators with sponsored content tab; Unique Reach uses YouTube Analytics' method. [M]

Sources: F489, F496, F521–F523, F525, F539, F558, F540, F592, F666–F674, F685, F702–F703, F729–F742, F752–F753, F776–F787, F789–F790, F793–F806, F812–F818, F821–F822, F823–F830, F834–F854, F862–F867, F881–F894, F911–F918, F928–F935, F936–F938, F941, F948, F475–F476, F524, F528, F553, F629–F630, F713, F882–F883

#### Change history, explanations and other screens

Besides the statistics table and the Report Editor, Google Ads has several special-purpose screens. Each answers one narrow question.

#### Change history
[**Change history**](14-glossary.md#change-history) is a log of edits made to your campaigns; it lets you review changes over the last 2 years [M]. It does not track password changes [M]. Use it when performance moved and you need to know who changed what and when [I].
- **Undo.** Most types of changes can be undone only within 30 days of being made [M]. Some cannot be undone, for example when an associated item was removed [M]. In bulk undo, Undo creates a new bulk change that tries to revert the earlier changes [M]; items that cannot be reverted, such as deleted items, return an error [M].
- **Recommendations.** If an undone change is reapplied automatically, check Auto-apply settings so the recommendation does not recur [M].
- **Bulk uploads.** The first row of an uploaded file must contain the headers [M]; remove non-standard characters such as ! @ % , and * from keywords [M]; items must follow Editorial guidelines [M]; preview changes on upload before applying them [M].

#### Explanations and diagnostic details
Explanations are not available for every campaign type or bid strategy type [M]. The campaign type selector appears only when the account has more than one campaign type [M], and a type can be chosen only if the account contains it [M]. Diagnostic details appear on the Overview when one campaign is selected and no ad group is selected [M].

#### Rewards dashboard
Rewards points come from two goal categories: Account Goals and Personal Goals [M]. Each goal has an expiration date and all requirements must be met before it to earn points [M]. If several users contribute, only the practitioner taking the last required action gets the points [M]. Status labels: Not maintained means requirements after initial adoption, such as keeping the feature, were not met [M]; Completed by another user means another practitioner on the same account finished it [M]. Points expire 12 months after issue [M], and progress and points can take up to one week to appear [M].

#### YouTube best in ads dashboard
The dashboard shows example video ads and refreshes them every 30 days [M]. As of November 2024 it covers examples from the US, UK, Canada, India, Australia and New Zealand only [M]. It can be filtered by region, industry, marketing goal and ad format [M]. Only a limited number of ads are analyzed every 30 days, so it can run out of results [M].

#### Brand Lift, reach and video reports
- **Brand Lift.** This survey-based measurement is not available for every account; without a Google account representative it cannot be used [M]. Question types are Ad recall, Awareness, Consideration, Favorability and Purchase Intent [M].
- **Unique reach** can only be calculated for a timeframe of up to 92 days [M]. The Analytics feature for creator videos is enabled only after the videos are successfully linked [M].
- **Effective frequency** defaults to 1+, so a person must be exposed at least once to count as reached [M].
- **Views** shows how often your video ad was viewed and is only available for the Get more views and engagement on YouTube goal [M].
- **Placement videos** that are no longer available show the display name Video no longer available [M].

#### Google Ads add-on for Google Sheets
As of December 2026 the help pages say it works only in English-language Sheets and only in the United States [M]. Each spreadsheet can be linked to only one Google Ads account [M].

Sources: F1133, F1137, F1134, F1135, F967, F968, F1136, F969, F970, F972, F971, F1114, F1111, F1112, F991, F1059, F1060, F1061, F1062, F1063, F1064, F1065, F1027, F1028, F1029, F1030, F1131, F1132, F1050, F1051, F1008, F1189, F1223, F1216, F1217

## 3. Practitioner evidence

No practitioner evidence was found for this module.

## 4. Field hypotheses (untested)

#### Columns and custom columns (creator videos and AI answers)
These are claims to test, not rules. Each one is partly or wholly unconfirmed by a platform page found.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video "Custom Columns Tutorial: How to Create Custom Columns in Google Ads" (date not given) | Columns > Modify columns lets you pick preset metrics or build custom reporting columns | Open Modify columns in a table and see whether both options are offered | Partly supported: help pages confirm Modify columns is the place to add columns |
| Creator videos "Google Ads Custom Columns" and "Custom Columns For Google Ads Tutorial" | Path: Columns > Modify columns > Custom columns; Add a custom column for a specific conversion | Follow the path and check you reach the formula editor | Partly supported; no platform page found gives this exact click path |
| Creator videos "Google Ads Frequency Capping in 2025" and "Google Ads frequency capping how to use (full guide 2026)" | Video campaign reach reporting has 7-day and 30-day columns and frequency distribution columns for minimum counts of 1, 2, 3, 4, 5 and 10; sequence tracking needs the All video ad sequence impressions column via Modify columns > Performance | Look for these column names under Modify columns in a Video campaign | Partly supported: platform says reach metrics exist and columns depend on campaign type |
| Same frequency-capping video | Available columns depend on enabled features and campaign subtype | Compare the column picker between two campaign types | Partly supported only |
| Creator video "Custom Columns For Google Ads Tutorial" | A custom column needs a name, an optional description, a formula and a data format; example: conversions divided by impressions in percentage format | Recreate worked example 1 above | Consistent with help pages on name, formula and data format |
| Creator video "Custom Columns For Google Ads Tutorial" | Conversion filter by conversion name isolates one action such as subscriptions | Build the column with a conversion name filter and compare to the conversion action table | Consistent with the platform's conversion-name segmenting |
| Creator video "Google Ads Custom Columns" | Header names are limited to 40 characters; hovering the header shows the description; formats are number, percentage or currency; metrics can come from Performance, Conversions, Average Position and Brand Lift studies (if a study was run); columns can be added at campaign tables and ad group ad copy testing tables; custom metrics can be segmented by conversion action, source, device, network and placement | Type a 41-character name; hover the header; try a Brand Lift metric in an account with a study | Mostly not covered by platform pages found (format list is consistent) |

Sources: F70, F71, F72, F73, F74, F75, F280, F383, F384, F385, F386, F387, F388, F389, F390, F391, F17

| Who and when | Answer | How to test it | Relation to the platform's statements |
|---|---|---|---|
| AI advisor answer, "Google Ads performance evaluation" (date not given) | Evaluate performance over a 30-day window that leaves out recent days within your typical conversion lag | Compare a window ending 30 days ago with one ending yesterday | Agrees with the help page advice to end the range at least 30 days ago |
| AI advisor answer, campaign tables | Segment by Conversions > Days to conversion to see days between click and action | Apply it and check you get rows up to 19 | Agrees with the help pages |
| AI advisor answer, reporting | The Conversions (by conv. time) column shows transactions on the day they occurred, not the click date | Compare it with Conversions for one day | Partly supported only |
| AI advisor answer, campaign tables | Metrics with blue dotted underline can be hovered, then View explanation gives an automated diagnosis | Hover an underlined metric | Partly supported: the help page names View explanations and its conditions |
| AI advisor answer, bid strategy reports | Hovering metrics shows the estimated conversion delay lag | Hover in the Bid Strategy report | Agrees with help pages on conversion estimates there |

Sources: F69, F277, F278, F279, F467, F437, F179, F133, F146, F178

#### Segments (creator videos)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video "Google Ads Reklam Verme Egitimi (2026): Segmentlerle Performans Yonetimi" (title as given, Turkish, 2026) | Segments break campaign data down by hour of day, day of week or year, and by device (computers, mobile phones, tablets) | Apply Time and Device segments | Consistent with help pages |
| Same video | A segment compares Top versus Other, showing whether ads appeared at the top of the page or elsewhere | Look for it in the Segment menu | No platform page found lists it |
| Creator video "Google Ads Tutorial: How To Exclude Display Network Placements" | Placement report tables show location, type (site or mobile app), clicks, impressions, CTR, CPC and total cost; opened by See where your ads appeared in an ad group's placements section | Open the ad group placement section | No platform page found describes these columns; CTR is click-through rate, clicks divided by impressions [I] |
| Creator video "How to See & Exclude Display Placements in Google Performance Max Campaigns" | Performance Max display placement reports are under Insights & Reports > Report Editor > Performance Max campaigns placement | Open the Report Editor and look | Partly consistent: placement reports live in Report editor |
| Frequency-capping video (2026) | To check frequency capping delivery, read metrics over a time frame matching the cap window | Set the date range equal to the cap window | Opinion only |

Sources: F281, F282, F283, F284, F285, F468, F469

#### Report exports, placements and frequency columns (creator video claims)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video, "Google Ads Placement Exclusions Lists Tutorial" (undated) | Placement reports export as CSV through download, then download as CSV [S] | Open Where ads showed, download, check the file type | Partly matches the official list of download formats [S] |
| Same video | Display and video placement reports are under Insights & Reports > When and where ads showed > Where ads showed; show site, YouTube channel and app placements next to performance data [S] | Open the path in your account | Partly matches the official page on that report [S] |
| Video, "How to See & Exclude Display Placements in Google Performance Max Campaigns" | Performance Max placement reports include Search partner sites alongside display and Google-owned inventory [S] | Compare the placement list with your campaign's networks | No official page found says this [S] |
| Same video | Performance Max placement reports group Google-owned inventory in one bucket and show impressions but cannot add conversion count, revenue or value [S] | Try adding conversion columns | Partly supported only [S] |
| Video, "Google Ads Frequency Capping in 2025" | Frequency distribution columns fill only when the date range is 31 days or less; they show total users, counting higher frequencies cumulatively inside lower threshold columns [S] | Run 31-day and 60-day ranges and compare [I] | A platform page states that frequency distribution data can be viewed in the table only if the date range is 31 days or less [M] ([source](https://support.google.com/google-ads/answer/2472714?hl=en)); the cumulative counting is not stated in the facts seen [S] |
| Video, "Google Display Ads Moving to Demand Gen" | Demand Gen placement reporting groups YouTube placements into one YouTube.com row [S] | Open a Demand Gen placement report | No official page found says this [S] |
| Video, "Custom Columns For Google Ads Tutorial" | Standard reports show clicks, impressions, CTR, average CPC, conversions, conversion rate and cost per conversion [S] | Open the Columns menu | Partly matches [S] |
| Video, "How to Create Custom Columns for Specific Conversions" | Custom cost per conversion divides total cost by all conversions filtered for one booking action [S] | Build both versions (Conversions and All conv.) | Differs: the official page uses the Conversions metric [S] |

Sources: F526–F527, F726–F727, F944–F950

#### Diagnosing drops and delays (AI-assistant answers)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| AI advisor answer (Google Ads) | Check the change history page for bid, budget, landing page or tracking tag changes that line up with a conversion drop [A] | Compare change dates with the drop date | Partly matches |
| AI advisor answer | Use Auction insights to check whether new competitors reduced search impression share [A] | Compare competitor overlap across two periods | Partly matches |
| AI advisor answer | The most recent 7 to 14 days of conversion data will look soft because buyers take days or weeks [A] | Plot the same period again later | Partly matches the official 15 to 48 hour and up to 90 day statements |
| AI advisor answer | Invalid-click filtering and duplicate removal can change conversion data for up to 30 days [A] | Re-export a period after 30 days | Partly matches |
| AI advisor answer | Standard conversions take 3 to 24 hours to appear; non-click metrics such as view-through up to 48 hours [A] | Time a test conversion | Not covered by an official page found; official page says 15 to 48 hours |

Sources: F678–F679, F724–F725, F942–F943

## 5. What is not known

- No platform page found lists, in general, which columns each campaign type or subtype offers; the column picker in the account is the only source.
- The help page says conversion statistics and basic metrics such as clicks and impressions cannot be in the same report table, but it does not say in which report or when this applies.
- Platform pages state that the Report editor is reached from the Campaigns menu, then Insights and reports, then Report editor [M] ([source](https://support.google.com/google-ads/answer/14594955?hl=en), [source](https://support.google.com/google-ads/answer/2472708?hl=en)), so the page that says the Campaigns menu describes the same path.
- The storage limit of the manager account Reports page is not stated.
- No platform page found confirms the 40-character limit on custom column header names, the Top versus Other segment, or the placement report column list.
- A platform page states that data segments targeting the Google Search Network, and customer lists, need a minimum of 100 active visitors or users in the last 30 days [M] ([source](https://support.google.com/google-ads/answer/7558048?hl=en)); the page that says "more than 100 users" is not reconciled with this.
- Scheduled reports: no page found states how long after the start time an email is delivered, or how many scheduled reports one account may hold (the manager page gives only the 100 non-scheduled limit).
- Dashboards: the AI Dashboards page says both that they can edit budgets and statuses and that they cannot; no later page resolves it. The 10 percent highlight threshold is stated as tentative.
- Insights: the forecast window is stated as 180 days and the manager table is titled "next 90 days"; no page explains the difference.
- Missing data: no platform page found gives a number of days after which conversion lag is complete for all accounts; the Days to conversion segment must be read per account.
- Frequency distribution columns and Performance Max or Demand Gen placement behaviour rest on creator video claims only.
- No platform page found says which metrics or thresholds trigger each Insights page insight type, or why a type is missing at a given moment; only that types may not always appear.
- The help pages do not say why metrics below country level fail to match campaign totals beyond "some impressions only match at country level", nor how large the gap normally is.
- The help pages give no standard delay for how long after a billing period invalid activity may still be found and credited; they say only "after the billing period ended".
- Brand Lift availability is described only as depending on a Google account representative; no eligibility threshold is published.
- The Google Ads add-on for Sheets restriction (English, United States) is stated as current; no end date is published.

## 6. Check yourself

1. You apply the Conversion action segment while only Clicks and Impressions are shown. What do you see, and why?
   **Answer:** Blank values, not an error. Conversion-based segments work only with conversion columns such as Conversions, All conv. and Conversion value, and a column that does not fit a segment shows a blank.

2. You want to split a 30-day table by day. What happens, and what can you do?
   **Answer:** Segmenting by Day works only for date ranges of 16 days or less, so 30 days cannot be split by day. Use Week instead, or shorten the range.

3. A custom column Conversions / Impressions shows 0.00 for 12 conversions on 4,000 impressions. What went wrong?
   **Answer:** The data format is Number, which shows 2 decimal places. The true value is 0.003, so Percent should be chosen, which shows 0.30%. The format cannot be changed after the first save, so copy the formula into a new custom column.

4. Campaign A has 10 conversions on 500 impressions and Campaign B has 30 on 3,000. Why does the summary row of a conversions-per-impression column show 1.14% and not 1.50%?
   **Answer:** Summary rows are calculated across the row horizontally: (10 + 30) / (500 + 3,000) = 1.14%. Averaging the two row percentages would give 1.50%, which is not how the summary is computed.

5. A daily report scheduled from a Campaigns table and a daily report built in the Report Editor, both for the same individual account, start at different times. Which, and why?
   **Answer:** A report scheduled from a statistics table starts at 1 A.M. account time (5 A.M. for a manager account), while a Report Editor schedule starts at 3 A.M. Both are true under their own conditions, so check which route made the report.

6. You scheduled a report from a table with a campaign filter, then forgot about it. What do the emails contain?
   **Answer:** Only the filtered rows, because a campaign or ad group filter on the page is carried into the scheduled report.

7. A colleague wants the dashboard but has email-only access. What are the options?
   **Answer:** People with email-only access cannot view a dashboard in the account, but can receive one shared by email. To share with people who have no account access, download it, which produces a single PDF snapshot that does not update.

8. Yesterday a campaign shows 4 conversions, and the Days to conversion segment shows about half of conversions arrive after day 3. How should you read the 4?
   **Answer:** It is probably well below its final figure. Wait past the typical lag rather than acting on an incomplete number, such as pausing the campaign.

9. A keyword you expected is missing from a report. Which "by design" causes should you check first?
   **Answer:** A keyword appears only if it had at least one impression in the period. Also check whether a segment is incompatible with the columns, and whether conversion actions are Primary and added to the campaign's Marketing Objective.

10. An ad is enabled but gets no impressions. Name three checks from the "ad never served" list.
    **Answer:** For example: the campaign, ad group or ad is paused, removed, ended or pending; the daily budget is used up or set to 0; the ad is under review or disapproved. Resuming a campaign also does not resume paused ad groups and keywords inside it.

11. Performance moved and you need to know who changed what. Where do you look, and how long can you undo?
    **Answer:** Change history, which covers the last 2 years. Most changes can be undone only within 30 days, and some cannot be undone, for example when an associated item was removed.

## 7. Connects to

- [00 — Foundations](00-foundations.md): the account hierarchy of account, campaign and ad group is the row structure of every statistics table.
- [02 — Signals](02-signals.md): tags, auto-tagging and consent set-up decide whether data arrives at all, which is cause four of missing data.
- [10 — Measurement](10-measurement.md): conversion actions, windows and attribution decide which conversion numbers the columns and reports can show.
- [11 — Diagnostics](11-diagnostics.md): the reporting habits here, such as checking conversion lag, change history and serving status, feed into diagnosing why performance changed.

## 8. Changelog

What changed in this module after its first check, newest first.

| Date | What changed | Where |
|---|---|---|
| 2026-12-17 | Card G-09 closed the open item on the legacy Analytics goal-value rules (help article 1032415, 404 on 16 December 2026). An archived copy from 13 April 2026 holds the same rules, so the sentence that the rules may have been withdrawn is replaced by the archive reading; the 20-goals-per-view limit is added | 2.8 |
| 2026-12-17 | Read against Google's conversion-date and modelling pages (G-08); no statement was wrong. Added a link to the attribution maths page | 2.8 |
| 2026-12-16 | Numbers 2.7, 2.8 and 2.9 each appeared twice with different text. Each pair is now one sub-section: the first copy, then the second, with a sub-heading between | 2.7–2.9 |
| 2026-12-16 | Rules about Universal Analytics views, links and goals were shown as current. They are now marked as legacy, with the dates processing stopped | 2.8 |
| 2026-12-16 | The Travel and Hotel campaign migration is now marked as still written as upcoming on Google's pages on 16 December 2026 | 2.9 |
