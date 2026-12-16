# 24 — Reporting and brand measurement

Verified on: 2026-12-05 · Corrected on: 2026-12-16 from Robyn's documents (sections 1, 2.12, 4 and 5; see section 8) · Tags: see [README](README.md#evidence-tags)

**Where this sits:** This module comes after the modules on signals, structure, bidding, measurement and diagnostics, and turns what those modules produce into reports you can read and share. It also covers the two bigger studies, Brand Lift and marketing mix modelling, that go beyond a normal report.
**Read first:** [02 — Signals](02-signals.md), [03 — Campaign structure](03-campaign-structure.md), [04 — Bidding and budget](04-bidding-budget.md), [10 — Measurement](10-measurement.md), [11 — Diagnostics](11-diagnostics.md)
**After this you can:**
- Build, save and schedule a report in Ads Manager and Ads Reporting, choosing breakdowns that fit the question.
- Pull numbers through the Insights API and know which limits and removed windows will return empty data.
- Read the common error codes and decide whether to retry, shrink the request or use an asynchronous job.
- Check whether a Brand Lift study is possible for your budget and countries, and say what its result means.
- Explain what marketing mix modelling and Robyn are for, and what you would need to prepare.

## 1. The idea in plain words

Imagine you have been running ads for a month. Someone asks, "How did it go?" The raw record is huge: every impression, every click, every cost. Reporting is the work of turning that record into a table small enough to read.

You start in the web tools. You open a chart for one campaign, then build a report of your own, pick the numbers you care about, and split them by something useful, such as day, age or placement. You save it and have it emailed each week, so you do not rebuild it every time.

If you need the same numbers inside a spreadsheet or a dashboard, a program can ask for them instead. That program sends a question, waits, and receives rows. Small questions are answered at once. Large ones can time out, so you submit them as jobs and collect the result later. Meta also changes what this interface will give you, and some old requests now return nothing at all, with no warning. A dashboard that shows zeros may be broken rather than quiet.

Sometimes a report cannot answer the question. A report tells you what happened among people who saw the ad. It cannot tell you what the ad caused. For that you need a comparison with a similar group who did not see it. One way is a Brand Lift study, which asks people short survey questions. It has a minimum budget, so you check that first. Another is marketing mix modelling, which looks at weeks of spend and sales across all channels together and works out what each contributed.

A beginner should care because a wrong number does not announce itself. Knowing where numbers come from, how far back they go and what quietly stopped working lets you trust a report, or doubt it, for the right reasons. It also saves money, since reporting problems are generally not refunded.

### Key terms used in this module

- [**metric**](14-glossary.md#metric): a number the system measures, such as amount spent or impressions. [I]
- [**dimension**](14-glossary.md#dimension): an attribute used to separate rows, such as day, age or country. [I]
- [**breakdown**](14-glossary.md#breakdown): the setting that splits a metric by a dimension, so one total becomes several rows. [I]
- [**custom breakdown**](14-glossary.md#custom-breakdown): your own grouping of accounts, campaigns, ad sets and ads, using your own filters, such as a product line or a naming convention; it can be private or shared with the business. [M]
- [**data retention**](14-glossary.md#data-retention): how far back the platform keeps data you can still query; ads metrics are available for reporting for a maximum of 37 months. [M]
- [**attribution window**](14-glossary.md#attribution-window): the period after someone sees or clicks an ad within which a conversion can be credited to that ad. [I]
- [**Insights API**](14-glossary.md#insights-api): the interface through which a program asks for reporting numbers, the same numbers Ads Manager shows. [I]
- [**asynchronous report**](14-glossary.md#asynchronous-report): a job you submit, then check on for status, then fetch when ready; it suits large data. [I]
- [**batch request**](14-glossary.md#batch-request): one call that bundles several separate requests to the server. [I]
- [**rate limit**](14-glossary.md#rate-limit): a cap on how many requests an app may make in a period; going over means waiting. [I]
- [**lift study**](14-glossary.md#lift-study): a comparison of people who could see your ads with a similar group who could not, to measure what the ads caused. [I]
- [**Brand Lift**](14-glossary.md#brand-lift): the lift study that measures changes in brand attitudes by survey polls. [I]
- [**marketing mix modelling**](14-glossary.md#marketing-mix-modelling): an estimate of how much each marketing input, such as ad spend by channel, contributed to a result such as sales, using historical totals over time rather than individual user tracking. [I]
- [**Robyn**](14-glossary.md#robyn): Meta's open-source marketing mix modelling code. Meta Marketing Science's package, written in R, with a Python version in beta. [E]

## 2. Mechanics

### 2.1 Ads Manager reporting and Meta Ads Reporting

Reporting means turning the raw record of what your ads did (what they cost, who saw them, what people did next) into tables and charts you can read. Meta gives you three places to do this inside the web tools, plus an interface for programs (the Insights API, covered from 2.4). This sub-section covers the web tools. Three words appear throughout and are used precisely from here on. A [**metric**](14-glossary.md#metric) is a number the system measures, such as amount spent or impressions. A [**dimension**](14-glossary.md#dimension) is an attribute you use to separate rows, such as day, age or country. A [**breakdown**](14-glossary.md#breakdown) is the setting that splits a metric by a dimension, so one total becomes several rows. [I]

#### Where reporting lives

Meta's "All tools" menu groups its products by job. Under "Analyze and report" it lists Ads Reporting, Audience Insights, Insights, Branded Content, Consumer Trends, Creative Reporting, Customer experience insights, Experiments and the Traffic analysis report. Ads Manager itself, Automated rules, Reach Planner, Audiences and Events Manager sit under "Advertise". Other groups are Manage (Billing, Business settings, Invoices, Media Library and more), Engage audience, Sell products and services (Commerce Manager) and Monetization. [M] (as of December 2026)

The Ads Status page is a separate page that shows disruptions to ad services and issues affecting Ads Manager. Check it before concluding that a missing number is your own mistake. [M]

Sources: F1, F2

#### Ads Manager charts: the quick view

Ads Manager shows how each ad performs on Facebook, Instagram and other Meta technologies. [M] To open a quick chart view, hover over a campaign, ad set or ad and select the View charts link that appears beneath it; this opens the insights side pane. [M] The expanded view offers four charts: Performance, Demographics, Platform and Delivery. [M]

| Chart | What it shows | Notes |
|---|---|---|
| Performance | Results over time | The metrics shown can be changed with Customise metrics (top right) [M] |
| Demographics | Performance by age group and gender [M] | |
| Platform | Performance by placement, such as Facebook or Instagram; its drop-down shows where the ad appears on mobile and desktop devices [M] | |
| Delivery | Compares predicted and delivered values for reach, impressions and amount spent [M] | Only for reach and frequency ad sets [M] |

Reporting delays are normal. Performance data is not available instantly, and metrics in Ads Manager have a short delay. [M] No platform page found here gives a number of hours for this delay (see "What is not known").

Sources: F7–F13, F71, F72, F252–F254

#### Meta Ads Reporting: reports you build and keep

Ads Reporting is the tool for building your own reports. It lets you create, customise, export, share and schedule reports on ad performance with parameters you choose. [M] It provides the information needed to manage campaigns and can send recurring emailed reports; a recurring report can, for example, go weekly to you and colleagues. [M] You can build a custom report from scratch, or start from a report template: templates are chosen from the panel on the right-hand side, and a helpful template can be pinned to the main Ads Reporting page. [M] Breakdowns, filters, sorting and other advanced functions customise a report. [M] A report can be exported, or saved with its metrics and breakdowns so you can return to it. [M]

Procedure to build a recurring report:
1. Open Ads Reporting from All tools, under "Analyze and report".
2. Pick a template from the right-hand panel, or start a custom report.
3. Choose metrics and breakdowns (2.2) and add filters or sorting.
4. Save it; pin it if you will reuse it.
5. Schedule it by email if others need it regularly.

The Breakdown menu sits in Ads Manager between Columns and Reports. [M] Breakdowns are covered in 2.2.

Sources: F5, F6, F14–F16, F34, F51, F53, F257

#### Deleted ads and how long reporting data lasts

[**Data retention**](14-glossary.md#data-retention) means how far back the platform keeps data you can still query. Ads metrics data is available for reporting for a maximum of 37 months. [M] Once a campaign, ad set or ad is deleted it no longer appears in the default view of Ads Manager, Ads Reporting or the Ads Manager app. [M] Deleted items can still be found with search filters and can be duplicated, but cannot be restored. [M] If you deleted an ad more than 37 months ago you can still view the ad in Ads Manager, but without reporting data. [M]

Decision this drives: if you may reuse a campaign, ad set or ad, turning it off keeps it intact, whereas deleting is permanent. [M] Deleting inactive ads is recommended when a campaign has more than 200 ads, because it helps campaigns load faster. [M] Common mistake: deleting old ads to tidy an account and then expecting them in the default report view; use a filter that includes deleted items.

For the 37-month limit, note that some Insights API requests have shorter limits (2.2 and 2.4).

Sources: F17–F19, F258–F263

#### Using breakdowns instead of splitting audiences

To compare groups of people, use breakdowns in ads reporting instead of creating separate ad sets per group. [M] The reason is explained in 2.9. Breakdowns can show performance by age, gender, country, region, Comscore market or business locations. [M]

Sources: F3, F4

### 2.2 Breakdowns: platform, device, placement, hour and custom

A [**breakdown**](14-glossary.md#breakdown) splits each metric into rows by a dimension. Choosing a breakdown is a decision about what comparison you want to read, and it also decides which metrics remain available, because some metrics cannot be computed per slice.

#### The Breakdown menu in Ads Manager

Click Breakdown and the menu expands. [M] It has nine groups: Popular (Day, Age, Placement, Country, Platform), Time, Demographics, Geography, Delivery, Action, Creative, Attribution, and Value rules (ads and ad sets only). A search box sits at the top and a count shows how many breakdowns are chosen. [M] Metrics that are unavailable for your choice appear greyed out. [M]

Geography offers None, Country, Country and audience segments, Region, Business locations, and "Additional breakdowns" (for example Comscore markets). The Region help text says the data is by the state or province where people live or were located when they saw the ad, depending on location targeting, and that the values are estimated. [M] The only audience breakdowns available are age, gender, and age and gender combined. [M]

Delivery breakdowns show creative results by common delivery dimensions such as age, gender, platform, placement and device. [M] To see Audience Network results, set the breakdown to Platform. [M]

To see combined results for all campaigns, ad sets or ads in a view, select a breakdown first; some metrics cannot be viewed combined. [M]

Sources: F25, F26, F33, F35, F44, F52, F54, F194, F195

#### Platform and placement

A placement is a specific location where an ad can appear, such as Instagram Stories. In the Marketing API, to see Facebook and Instagram placements separately you add both the publisher_platform and platform_position breakdowns to the request. [M] The four Instagram values of platform_position are feed, instagram_explore, instagram_reels and instagram_stories. [M] For Threads, breaking down campaign insights by placement gives only one value, threads_feed. [M] With Advantage+ placements (recommended when creating ads across Meta technologies), the delivery system spreads the ad set budget by performance across all default placements, so a placement breakdown tells you where the money actually went. [M]

Sources: F28–F30, F248, F249

#### Combining breakdowns

Which breakdowns can be combined depends on where you ask.

| Where | What can be combined | Limit |
|---|---|---|
| Marketing API | publisher_platform with platform_position and impression_device; action_device with impression_device, publisher_platform and platform_position [M] | Not every pair works |
| Ads Reporting (as described by Meta's AI assistant, unverified) | Breakdowns from different categories can combine, for example Age with Day; two from one category generally cannot, with Age and Gender the exception; options such as "Platform and device" appear as single breakdowns; the Creator partner breakdown cannot combine with any other [A] | See hypotheses table |
| Ads CLI | The --breakdown option can be given more than once to add several dimensions [M] | |

Both rows are true under their own conditions: the API list is documented for the Marketing API, and the Ads Reporting rule is an assistant's description of that tool that no platform page found here states.

Offsite conversions (for example website purchases) are a special case. Breakdowns under Time or Dynamic creative asset combine with age, gender, age and gender, country, impression device, platform, platform and device, and placement. [M] The AI assistant also lists Audience segments; no platform page found confirms or rules that out. Other delivery breakdowns cannot be combined with Time or Dynamic creative asset breakdowns for offsite conversions. [A]

Sources: F21, F27, F56, F57, F58, F59, F60

#### Hourly breakdowns

An hourly breakdown shows results by hour of the day, useful for deciding when to schedule or whether performance is time-sensitive. In Ads Manager, click Breakdown, then By delivery, then pick Time of day; the hours can follow either the ad account's time zone or the viewer's time zone. [M] The report can be exported and combined with the day, week, two-week and month all-time breakdowns. [M] General metrics such as results, cost per result and amount spent are available. [M]

Limits of the hourly breakdown:

| Limit | Detail |
|---|---|
| Unique metrics unavailable | Reach, unique CTR and cost per 1,000 Meta Accounts reached cannot be shown [M] |
| No other delivery breakdowns | Cannot combine with age, gender or location [M] |
| No action breakdowns | Cannot combine with conversion device or carousel card [M] |
| History | No hourly data exists for impressions before 1 May 2015 [M] |
| API history | In the Insights API, hourly breakdowns for all fields are limited to 13 months [M] |

Why unique metrics fail by hour: a unique metric counts each account once across the period; adding up hourly figures would count the same account several times, so the platform withholds it. [I]

Worked example [I]: an advertiser spends USD 600 over a day. The hourly view shows USD 25 per hour on average. If the 8 pm hour shows 80 results at USD 5 and the 3 am hour shows 5 results at USD 20, the ratio of cost per result is 4 to 1 between those hours. The reach for the day cannot be split this way.

Common mistake: wanting hourly reach. Use the daily breakdown for reach and the hourly one for volume and cost.

Sources: F36–F43, F40, F193, F251, F32

#### Custom breakdowns

A [**custom breakdown**](14-glossary.md#custom-breakdown) lets you group accounts, campaigns, ad sets and ads using your own filters, for example grouping by product line or country naming convention. [M] Steps:
1. Open a report and select Columns.
2. Select the Breakdowns tab.
3. Click + Create to open the custom breakdown form. [M]
4. Choose whether to keep it private to you or share it with everyone in the business. [M]

Mistake to avoid: a private custom breakdown is not hidden if the report using it is shared; others in the business can see the report. [M]

Sources: F45–F50

#### Limits that apply to breakdowns in the Insights API

From 12 January 2026, for all versions: unique-count fields and their breakdowns are limited to 13 months; hourly breakdowns for all fields are limited to 13 months; frequency breakdowns are limited to 6 months; requests beyond these limits return no data. [M] From 12 January 2026, the 7-day view and 28-day view attribution windows return no data. [M] Marketing-mix-model breakdowns (breakdowns=mmm) are asynchronous only. [M] Details are in 2.3 and 2.5. If a query returns error 2 with subcode 1504041, no data exists for that combination of metrics and breakdowns; change them and retry. [M]

Since 6 August 2026 (announced 8 May 2026), breakdowns impression_device (and any combination containing it), hourly_stats_aggregated_by_audience_time_zone and frequency_value require enablement per ad account; see 2.5. [M]

Sources: F31, F32, F105

### 2.3 Metrics that were removed or changed

An [**attribution window**](14-glossary.md#attribution-window) is the period after someone sees or clicks an ad within which a conversion can be credited to that ad. For how windows are chosen and what they mean, read module 10; this sub-section only records what changed in the Insights API.

| Change (announced or effective) | Date | Effect |
|---|---|---|
| Unique metrics reduced | Announced 1 Aug 2024; effective 30 Oct 2024, all versions | unique_actions and cost_per_unique_action_type return only four action_type values: link_click, onsite_conversion_messaging_first_reply, onsite_conversion_total_messaging_connection, outbound_click. Breakdowns for purchase, lead, add_to_cart, initiate_checkout, view_content and similar are removed. actions, action_values and cost_per_action_type are unaffected [M] |
| Unique metrics that remain | 30 Oct 2024 | Reach, unique link clicks, conversions and conversion value remain available [M] |
| Ads Insights matches Ads Manager | Announced 10 Mar 2025; all versions from 10 Jun 2025 | use_unified_attribution_setting and action_report_time are ignored; responses mirror Ads Manager settings. Reach is no longer returned for breakdown queries with a start_date older than 13 months; use asynchronous jobs for that data [M] |
| instagram_profile_visits metric | 29 Oct 2025, all versions | Counts visits to the advertiser's Instagram profile resulting from an ad, from clicks on the call-to-action button, profile picture or username that lead directly to the profile; on campaign, ad set and ad insights [M] |
| View-through windows removed | Announced 13 Oct 2025; from 12 Jan 2026, all versions | 7d_view and 28d_view return no data [M] |
| Historical limits | From 12 Jan 2026 | Unique-count fields and breakdowns: 13 months. Hourly breakdowns: 13 months. Frequency breakdowns: 6 months. Beyond these, no data [M] |
| MMM breakdowns | From 12 Jan 2026 | breakdowns=mmm is asynchronous only [M] |
| Messenger Inbox placement | API v23.0 and higher immediately; all versions from 11 Nov 2025 | Placement can no longer be selected for targeting [P] |
| Nielsen DMA replaced | 22 Jun 2026 | Market-level requests with breakdowns=dma are no longer supported; use breakdowns=comscore_market. Also applies to ads targeting and reporting across Meta [M] |
| Per-account enablement | Announced 8 May 2026; all versions from 6 Aug 2026 | impression_device (and combinations), hourly_stats_aggregated_by_audience_time_zone and frequency_value need enablement per ad account [M] |

How to read this table: "announced" is when Meta published the notice; the effective date is when requests start to behave differently. The attribution windows still available afterwards, as reported by trade press, are 1-day click, 7-day click, 28-day click, 1-day engaged view and 1-day view. [P]

Important behaviour: removed windows and limits return empty data instead of an error, so a script can appear to work while reporting zeros. [P] Check for empty responses rather than relying on error messages. The retention limits do not apply to total (aggregate) values, which remain available for up to 37 months. [P]

Worked example [I]: a dashboard requests unique_actions with action_type=purchase. After 30 October 2024 the purchase row is gone; the dashboard should use actions (unaffected) for purchase counts. A separate dashboard requesting 28d_view on 15 January 2026 receives nothing; switch to 28d_click or 1d_view.

Practical rule: request only the metrics you need, because each metric triggers a separate scan, which raises the chance of timeouts. [M]

Sources: F32, F67–F70, F73, F74, F84, F85, F88–F92, F105

### 2.4 Insights API basics

The [**Insights API**](14-glossary.md#insights-api) is the interface through which a program asks for reporting numbers, the same numbers Ads Manager shows. A "request" is one question; a "response" is the rows returned.

#### What a request contains

An Insights request can include fields (which metrics to return), time_range (which dates) and filtering (which objects to keep). [M] Add a breakdowns parameter to split the rows (see 2.2). start_date is the first day included, in YYYY-MM-DD format in the business time zone, and it is inclusive. [M] (stated for the conversation insights endpoint; no page found says the main endpoint differs)

The same ideas appear as options in the Ads CLI, which is useful for learning because the options are named plainly:
- --date-preset chooses a preset range; --since with --until chooses a custom range, which needs both and replaces any preset. [M] Dates are YYYY-MM-DD. [M]
- --fields lists metrics; with none given, the CLI returns spend, impressions, clicks, CTR, CPC and reach. [M]
- --time-increment accepts all_days (default), daily, weekly or monthly. [M]
- --sort takes a metric plus _ascending or _descending, for example spend_descending. [M]
- --campaign-id, --adset-id or --ad-id filter the results. [M]

A beginner's request, in words: "For my ad account, for the last 30 days, give me spend, impressions, clicks and reach for each campaign, one row per day." Running the Ads CLI insights command with no options shows account-level metrics for the last 30 days. [M]

#### Response size and timeouts

The Ads CLI returns at most 50 rows by default. [M] A request over a large account or long period can time out: error 100 with subcode 1504018 or error 2 with subcode 1504038 means a synchronous request timed out; use a smaller date range, less data or asynchronous jobs. [M] For ad accounts with many ads, do not use the act_<account_ID>/adgroupstats call, because it causes timeouts. [M]

#### Rules that changed the answer

The effective rules for unique metrics, attribution windows, retention and hourly or frequency breakdowns are in 2.3. In short: aggregate metrics remain available for up to 37 months, while unique-count breakdowns and hourly breakdowns are limited to 13 months and frequency breakdowns to 6 months. [M][P] The limits apply to GET and POST requests on the ad account, campaign, ad set and ad endpoints. [P]

Sources: F27, F76–F79, F80, F81, F86, F91, F92, F106, F107, F120, F191, F226–F228

### 2.5 Asynchronous and batch requests

A synchronous request waits for the answer. An [**asynchronous report**](14-glossary.md#asynchronous-report) is a job you submit, then check on (poll) for status, then fetch when ready; it suits large data. [I] A [**batch request**](14-glossary.md#batch-request) bundles several separate requests into one call to the server.

#### When asynchronous jobs are required

MMM breakdowns can only be retrieved through asynchronous jobs: submit, poll for status, then retrieve results. [M][P] Reach for breakdown queries starting more than 13 months back is also obtained with asynchronous jobs. [M] Breakdowns impression_device, hourly_stats_aggregated_by_audience_time_zone and frequency_value need per-account enablement from 6 August 2026; without it, requests (synchronous or asynchronous) may return no results. Account administrators request access in Ads Manager. After enablement, asynchronous jobs return full history, subject to a throttle of min(10, number of ad groups) per 24 hours. [M] Worked example [I]: an account with 4 ad groups can run 4 such jobs per 24 hours; an account with 300 ad groups can run 10.

#### Async request sets

An async request set can have its name, notification_uri and notification_mode changed after creation, but the last two only before the notification is sent. [M] Setting notification_mode to ON_COMPLETE sends a notification when the whole set is complete. [M] The status filter combines initial, in_progress, success, error and canceled; is_completed=true returns only completed sets. [M] Unprocessed requests in a set can be cancelled together by calling the set's ID with DELETE; an individual request can be cancelled only while not yet processed. [M]

Failures: error -2 with subcode 2490547 means an async report failed to generate and should be retried later; error -3 with subcode 1504045 means an async report exceeded the data-per-call limit. [M] Error details for async insight sources are available only from Marketing API v25.0 onward. [M]

#### Batch requests

Each item in a Batch API call must be an HTTP POST given as a JSON array item with name, relative_url and body. [M]

| Limit | Value |
|---|---|
| Requests in one Batch API call | 1000 [M] |
| Requests in one batched request | 50 [M] |
| Ads in an ad creation batch | 10 or fewer [M] |
| Reach estimate requests in one batched request | up to 50 [M] |

Independent operations run in parallel; dependent operations run one after another. [M] Adding redownload=1 to a batched ad update's relative URL returns full ad details including the ad ID. [M] Ad creatives cannot be edited after creation, except for name and run status. [M]

Rate-limit note: conditional GET requests with If-None-Match still count against the app's rate limits even when they return no data. When ETag data has not changed the API returns status 304 Not Modified with no data. [M]

Sources: F32, F64, F65, F67, F95–F105, F108, F117, F209, F236–F240

### 2.6 Insights API errors and limits

A [**rate limit**](14-glossary.md#rate-limit) caps how many requests an app may make in a period; exceeding it means waiting. No platform page found here gives the rate-limit formula for Insights requests.

| Code (subcode) | Meaning | Fix |
|---|---|---|
| 2 (1504041) | No data for the chosen metrics and breakdowns | Change metrics or breakdowns and retry [M] |
| 2 (1504042) | A custom metric in the query is invalid | Correct the metric [M] |
| 100 (1504018) / 2 (1504038) | Sync request timed out | Smaller date range, less data, or async jobs [M] |
| 2 (1504043) | Temporary error | Retry later [M] |
| 100 (3191001) | Missing permissions for Ads Insights | Request the needed permissions [M] |
| 2 (1504044) | Unexpected sync error | Refresh or retry; contact Meta Support if it persists [M] |
| 4 (1504022 and 1504039) | App exceeded its API request limit | Wait before retrying [M] |
| -2 (2490547) | Async report failed to generate | Retry later [M] |
| -3 (1504045) | Async report exceeded data-per-call limit | Reduce data per call [M] |
| HTTP 429 | Hourly limit used up (conversation insights) | Wait for reset [M] |

Error details for async insight sources exist only from Marketing API v25.0. [M] Because removed windows return empty data rather than an error (2.3), "no error" does not mean "correct".

#### Ad volume fields

Ads running or in review count against a per-Page ad limit introduced in 2021. [M] The actor_id is the actor the limit is enforced against; currently always the Page ID. [M] The fields:

| Field | Meaning |
|---|---|
| ads_running_or_in_review_count_subject_to_limit_set_by_page | null when the Page owner set no limit; otherwise the count for the group of ad accounts [M] |
| future_limit_activation_date | Start date of a limit that takes effect later [M] |
| limit_on_ads_running_or_in_review | Current limit for an actor ID [M] |
| ad_limit_set_by_page_admin | Limit a Page admin sets for the business owning the ad account [M] |
| recommendations | zero_impression, learning_limited, top_campaigns_with_ads_under_cap, top_adsets_with_ads_under_cap [M] |

What counts as running or in review: effective_status 1 (active), or configured_status active with effective_status 9 (pending review) or 17 (pending processing). The ad account status must be active (1), pending settlement (8) or in grace period (9). [M] With day-parting, an ad counts for the whole day, not only the hours it runs. [M]

Sources: F31, F66, F81–F83, F103, F104, F109–F119, F122, F123, F241–F244

### 2.7 Ads CLI insights and other insights APIs

The Ads CLI insights command is the simplest way to see the options in practice (see 2.4 for the options). With no options it shows account-level metrics for the last 30 days. [M] Default rows: 50. [M] Tooling for automation is covered in module 26.

#### Conversation insights

A separate insights endpoint reports on conversations handled by an AI agent. The metrics parameter accepts only ai_handoffs or ai_threads, and returns both if omitted. [M] ai_threads counts conversations the AI agent replied in at least once in the date range, each counted once. [M] The date range spans at most 90 days, counting both the first and last day. [M] The endpoint allows 1,000 requests per hour per app and entity_id pair; after that it returns HTTP 429 until reset. [M]

Worked example [I]: 1,000 requests per hour is about 16.7 requests per minute; a 90-day backfill in single-day calls takes 90 requests, well inside the limit.

#### Threads ads insights

Threads delivery is intentionally low during the early testing phase, so expect low volume. [M] Approved-vendor view tags allowed on Facebook mobile campaigns are also allowed on Threads; third-party tags work but delivery is not optimised for them. [M] To track Threads ads in a third-party tool, set the ad creative url_tag field with utm_source=threads. [M] The only Threads placement value is threads_feed. [M]

#### Instagram insights

For an Instagram ad, the boost_ads_list field can be used from 3 June 2024 to trace past boost information. [M] Ad delivery is not optimised for third-party tracking tools with Instagram ads. [M]

#### Opportunity score

The ads_get_opportunity_score tool returns the ad account optimisation score on a 0 to 100 scale with recommendations. [M]

Sources: F28, F30, F120–F123, F191, F192, F229–F235, F245

### 2.8 Refunds and charge reporting

Module 25 covers billing. This sub-section records what Meta's help page says about refunds when something goes wrong with ads or reporting.

Refunds can be requested for ads paid by credit card, monthly invoicing or available funds. [M] Decisions are final, made case by case, at Meta's sole discretion and without admission of liability; you are notified if one is given. [M]

| Situation | Refund? |
|---|---|
| Poor ad performance or return on investment | No [M] |
| Ad services unavailable or disrupted | Not automatic [M] |
| Delivery significantly affected at a substantial rate over a significant period | May be considered [M] |
| Interruption unplanned and caused by a system bug | Required condition for consideration [M] |
| System bug causes overspend | May be considered [M] |
| Insights or reporting issues | Not typically [M] |
| Unable to create new ads, view results or optimise delivery | No [M] |
| Under-delivery of existing ads due to a system bug | No [M] |
| Blocked ad creation | No [M] |
| Interface outage preventing creation, viewing or optimising | No [M] |
| Obvious interface bugs advertisers can see and correct for | No [M] |
| Ad delivers consistently as shown in preview, or the problem affects only the preview | No [M] |

How to request: use the Get help link at the bottom of Payment settings, or the Ads payment support form. [M]

Decision rule: a reporting glitch (wrong or missing numbers) is generally not refundable, so document it and keep your own export (2.1). [I]

Sources: F124–F141, F250

### 2.9 Reducing audience fragmentation in measurement

Audience fragmentation means splitting similar targeting into many ad sets so that each has a smaller share of the audience. Meta's advice: use breakdowns in reporting instead of fragmenting audiences. [M] Splitting similar ad sets across segments can reduce performance because the total audience is divided among them. [M] Running too many ad sets at once gives each fewer chances to learn, so they spend longer in the learning phase. [M] Combining ad sets is presented as a way to get results faster and see stable results sooner. [M]

What Meta offers: when eligible, experimentally proven recommendations to combine ad sets appear in the opportunity score; an automated rule can combine ad sets automatically when fragmentation is detected; rules can send notifications on detection. [M] Learning is covered in module 03 and structure in module 04.

Worked example [I]: instead of 6 ad sets (one per age band), run one ad set and use the Age breakdown (2.2) to see six rows of results.

Sources: F3, F142–F146, F196

### 2.10 Brand Lift: requirements and design

A [**lift study**](14-glossary.md#lift-study) compares people who could see your ads with a similar group who could not, to measure what the ads caused. [**Brand Lift**](14-glossary.md#brand-lift) is the lift study that measures changes in brand attitudes, measured by survey polls. [I] In Ads Manager, Experiments offers "Create test" with two options: A/B Testing (compare up to 5 versions, quick tests) and Brand and Conversion Lift (measure incremental impact, for big investment decisions). A banner says Brand Lift and Conversion Lift now share one unified setup with save-anytime drafts, as of December 2026. [M]

#### How lift is expressed

Brand lift equals the number of Meta accounts reached multiplied by the brand lift per cent. [M] Example: 1,830,000 accounts reached with an 11.6-point lift gives about 212,000 additional accounts. [M] Check: 1,830,000 × 0.116 = 212,280. [I]

#### Minimum budget

The country or region chosen for the test sets the recommended survey language and the minimum budget. [M] A Brand Lift test in Experiments can run only if its associated campaigns meet the minimum for the audience's country or countries. [M] With several target countries, the country with the highest minimum spend applies. [M] Countries not listed have a default minimum of USD 15,000. [M] Minimums are stated in USD and converted to local currency, so Ads Manager amounts may differ slightly. [M] The figures are stated as of 15 September 2026 and may change. [M] A test can run on one campaign meeting the minimum, or across all the ad account's advertising if total spend meets it. [M] The page groups tables by region (including Europe, Middle East and Africa); the table figures are not in the text found here. [M]

| Requirement | Value |
|---|---|
| Default minimum, unlisted countries | USD 15,000 [M] |
| Multiple countries | Highest country minimum applies [M] |
| Scope | One qualifying campaign, or whole ad account if total spend qualifies [M] |
| Currency | Stated in USD, converted locally [M] |
| Date of figures | 15 September 2026 [M] |

Sources: F147–F163, F190

#### Other design requirements

Further requirements are described in practitioner and AI answers; see the evidence and hypotheses tables below (duration, poll count, response counts, audience age).

### 2.11 Reading Brand Lift results

Brand Lift results are read as the difference between the exposed group and the control group on survey answers, then converted to additional accounts with the formula in 2.10. [I] The platform's pages found here do not describe the results screen, significance thresholds or the metrics returned; see "What is not known".

Experiments has "View results", which lists completed tests with dates and a type filter. [M] When reading any combined results in Ads Manager, select a breakdown first; some metrics cannot be shown as combined results. [M] Results can be filtered by campaign, ad set or ad (--campaign-id, --adset-id, --ad-id in the CLI). [M] Combining ad sets is presented as a way to see stable results sooner. [M] Attribution questions go to module 10; conversion-based lift to module 20.

Sources: F147, F148, F190, F191, F194–F196

### 2.12 Marketing mix modelling and Robyn

[**Marketing mix modelling**](14-glossary.md#marketing-mix-modelling) (MMM) estimates how much each marketing input, such as ad spend by channel, contributed to a result such as sales, using historical totals over time rather than individual user tracking. [I] [**Robyn**](14-glossary.md#robyn) is Meta's open-source MMM code. [E] Its formulas, defaults, inputs and outputs are described by its own documents and code, and the maths page [Media mix modelling with Robyn](maths/robyn-mmm.md) works through them. [I]

What Meta's Help and business pages say about mix modelling in general is limited. A Facebook MMM taskforce lead suggested a six to twelve month time frame for models; this is expert opinion from 2019, not a Meta rule. [M] Shorter time frames lose statistical power, so the methodology must be adjusted. [M] Paid impressions are recommended as inputs for digital channels. [M] In the Insights API, MMM breakdowns (breakdowns=mmm) work only through asynchronous jobs (see 2.5). [M]

Robyn's own guide asks for at least two years of weekly data. [E] That is longer than the 2019 time frame above, which was not written about Robyn. [I]

Further details from Meta's AI assistant and a trade source appear in the tables below. Why "impressions": spend can be a poor stand-in because price per impression varies; impressions capture exposure. [I]

Sources: F32, F201–F203, F209, F264, F272, F273

### 2.13 Branded content and Instagram reporting notes

Branded content is organic or paid content in which a business partner is tagged. Module 22 and 23 cover creator and partnership ads.

Where insights are: in Meta Business Suite, click Monetisation, then select Branded Content. [M] You can see insights on all your own branded content posts and on posts where you are tagged, whether published or unpublished. [M] Audience insights are age, gender, and age and gender together. [M]

For the partner: a business partner is notified when tagged, only if Tagging approvals are on and you are on their approved partners list. [M] Clicking the notification opens Page Insights or Meta Business Suite, where the partner can approve or remove the tag and view insights. [M] A tagged sponsor sees insights on tagged content, including reach. [M] If you boost the post or run an ad with branded content, the partner sees extra insights in Business Suite, including CPM (cost per 1,000 impressions). [M] Worked example [I]: USD 200 spent for 80,000 impressions gives a CPM of 200 / 80 = USD 2.50.

Choosing a post to boost: account insights show which followers and which posts and stories performed well. [M] A post that performed well with your followers is likely to make a good Instagram ad. [M] Pick one that represents the business well and makes sense to a newcomer, since it may be a viewer's first contact. [M] For a new product, keep it the central focus of the image. [M] Ads suit announcing a sale, new products or services. [M]

Sources: F210–F224, F246, F247

## 3. Practitioner evidence

#### Insights API changes (2.3, 2.4, 2.5)
Trade press (PPC Land, 18 October 2025) reported Meta's developer announcements about attribution windows, retention and breakdowns. Its statements match the platform's change log on the main points; the extra detail below is the author's reading.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Trade press (PPC Land), Oct 2025 [P] | From 12 Jan 2026 the 7-day and 28-day view-through windows stop returning data; 1-day click, 7-day click, 28-day click, 1-day engaged view and 1-day view remain | All API versions | Matches the change log for the removed windows; the list of remaining windows is the author's report |
| Same [P] | Unique-count breakdowns return data only for the last 13 months; frequency breakdown queries with start dates older than six months return empty data; hourly_stats_aggregated_by_advertiser_time_zone only within 13 months | From 12 Jan 2026 | Agrees with the 13-month and 6-month limits |
| Same [P] | Retention limits do not apply to totals; aggregate metrics remain available for up to 37 months | Ads Insights API | Consistent with the 37 months in Ads Manager |
| Same [P] | breakdowns=mmm no longer works synchronously; MMM breakdowns only via asynchronous jobs | From 12 Jan 2026 | Agrees |
| Same [P] | Requests for deprecated windows return empty data instead of an error, so failures can go unnoticed | Author's reading of the notice | Not stated in the platform pages found |
| Same [P] | Limits apply to GET and POST requests on ad account, campaign, ad set and ad endpoints | | Partly supported (main point only) |
| Same [P] | August 2024: Meta deprecated more than 100 unique metrics | Background timeline | Consistent with the 30 Oct 2024 unique-metrics change |
| Same [P] | Meta launched Engaged-View attribution on 3 Feb 2024, counting conversions within 24 hours of 10-second video views | Background timeline | Not in the platform pages found here |
| Same [P] | Messenger Inbox placement (messenger_home) can no longer be selected for targeting; existing campaigns keep running, new campaigns or ad sets cannot target it; API v23.0 and above immediately, all versions from 11 Nov 2025 | | Agrees with the platform announcement as reported |
| Same [P] | Meta testing data reported a 46 percent increase in incremental conversions for advertisers using incremental attribution versus standard campaigns | Sample size, period and vertical not given | Treat as an unverified vendor-reported figure |
| Same [P] | Advertisers found that likes, shares and saves are counted as clicks for conversions within attribution windows, so engagement alone can get credit | Advertiser discovery, not a Meta test | Consistent with how click attribution is described; not documented as a test |

Sources: F24, F62, F63, F73, F74, F88–F94, F106, F209, F268–F271

#### Brand Lift design (2.10, 2.11)
A single guide from an analytics vendor (Tatvic, January 2026) reports Meta guidelines for India and its own advice. It disagrees with itself on response counts and duration, so treat numbers as approximate and check Experiments.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Tatvic (vendor), Jan 2026 [P] | Minimum budget for campaigns in India is USD 15,000 or INR equivalent; below it, the Brand Lift option is disabled | India | Same as the default USD 15,000 for unlisted countries |
| Same [P] | In a multi-region campaign including India, each region's budget must separately meet the minimum | Author's tip | Official page says the highest country minimum applies; "separately" is not confirmed |
| Same [P] | Primary poll language must be English (en_US) | India | Official page says country sets recommended language |
| Same [P] | Up to three poll questions at setup | | Matches the AI answer in the hypotheses table |
| Same [P] | Initial results appear after at least 250 completed responses; the author also calls 500 the significance benchmark and suggests extending to four weeks or 90 days to reach 500 | Page contradicts itself | No platform page found gives either figure |
| Same [P] | Full report within 10 business days after the test ends | | AI assistant says 48 hours for Meta-managed tests; these disagree |
| Same [P] | Minimum run time 14 days; the author recommends 2 weeks to 90 days (FAQ suggests 4 to 12 weeks) | | No platform page found; AI answer says end date at most 90 days away |
| Same [P] | Create a new campaign for the study instead of raising the budget of an old one | Reported as Meta advice | Not found on the platform pages |
| Same [P] | Keep the campaign active and unchanged in targeting, creatives and budget during the test | Author's opinion | Not found on the platform pages |
| Same [P] | Exclude the Brand Lift audience from other campaigns during the test and for 28 days after | Author's opinion | Not found on the platform pages |
| Same [P] | Show the official Page name clearly in the creative because it is subject to ad policies during the survey | Reported as Meta advice | Not found on the platform pages |
| Same [P] | Respondents under 18 are not polled, so the audience must be 18 or older | | Not found on the platform pages |

Sources: F75, F176–F189

## 4. Field hypotheses (untested)

#### Ads Reporting behaviour and data (2.1, 2.2, 2.3)
Answers from Meta's AI assistant in Ads Manager, not platform pages. Test each in your own account.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Meta AI assistant, Dec 2026 [A] | Breakdowns in the same category cannot be combined in Ads Reporting; Age and Gender combined is the exception; "Platform and device" appears as a single option | Try adding two Delivery breakdowns and see whether the menu blocks it | The Marketing API documents combinations (publisher_platform with platform_position, etc.); no page found states the Ads Reporting rule |
| Same [A] | Breakdowns from different categories can be combined, for example Age with Day | Add Age to a Day report | Consistent with the hourly rules in the help pages only for time with other breakdowns where allowed |
| Same [A] | The Creator partner breakdown cannot be combined with any other | Try combining it | Not stated in pages found |
| Same [A] | For offsite conversions only nine supported breakdowns combine with Time or Dynamic creative asset breakdowns, and others cannot | Add Audience segments to a Time breakdown on a purchase report | The platform list has eight; Audience segments is unconfirmed |
| Same [A] | Ads Reporting is near real-time with some delay; check results after 24 to 48 hours; delivery reports lag three to five days | Compare a report at 1 hour, 24 hours and 72 hours old | Platform says only that delays are normal |
| Same [A] | Missing or partial conversion data may be filled by statistical modelling, causing small adjustments | Compare same-day and later numbers | Not stated in pages found |
| Same [A] | Ads Manager shows 37 months of history; delivery reports are available 30 days at a time (download weekly to keep history); data for older boosts stays while the boost exists; deleted boosts appear through filters | Export weekly; filter for a deleted boost | The 37 months and deleted-item filter match the help pages; the 30-day export is not found there |
| Same [A] | Spend, impressions and reach by campaign or ad set over time can be exported from Ads Reporting or Experiments; Business Suite Insights offers organic and paid breakdowns | Export and compare with Ads Manager | Part supported |

Sources: F20–F23, F55–F57, F58–F61, F200, F225, F265–F267

#### Brand Lift (2.10, 2.11)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Meta AI assistant, Sept 2026 [A] | Example minimums: United States USD 175,000, Vietnam 29,000, United Kingdom 64,000, Germany 110,000; USD 15,000 for unlisted countries; updated 15 Sept 2026 | Open Experiments, select the country and read the minimum shown | The default of USD 15,000 and the date match the help page; the country figures are not in the text found |
| Same [A] | Needs a Facebook Page, Business Manager ID, ad account ID, targeting, creative and poll questions | Walk through the setup | Not found in pages |
| Same [A] | Media end date no more than 90 days away | Try a longer end date | Not found; Tatvic suggests up to 90 days |
| Same [A] | The test must be set up before delivery starts | Try creating one after launch | Not found |
| Same [A] | Self-serve in Experiments with no account team; the system blocks creation if minimums are not met; with a rep, Meta can create it; availability is not guaranteed | Create a test in a small account | Matches the rule that the test cannot run below the minimum |
| Same [A] | Can run on one boost or across all boosts if total meets the minimum | | Matches the help page for campaigns and ad accounts |
| Same [A] | Poll has one mandatory ad recall question plus up to two more; extra questions measure awareness, message association, consideration or intent | Check available questions at setup | Matches Tatvic's three questions; list not in pages found |
| Same [A] | In a Meta-managed test, Meta handles setup and edits until shortly before delivery and shares results within 48 hours after the poll ends | Ask your account rep | Conflicts with Tatvic's 10 business days |

Sources: F164–F175, F197–F199

#### Marketing mix modelling (2.12)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Meta AI assistant, Dec 2026 [A] | Robyn automates much of the work but analysts must still tune parameters and interpret results | Run Robyn on a sample dataset and compare models | Consistent with Robyn's guide: the user picks the final model [E] |
| Same [A] | With a third-party MMM vendor, the vendor handles discovery, data collection, modelling and recommendations; semi-automated tools are point-and-click and need less statistical expertise | Compare vendor proposals | Not on platform pages found |
| Same [A] | MMM needs time-series data on sales or the chosen KPI, media, non-media marketing and macroeconomic factors, collected, cleaned and reviewed | Audit your data | Consistent with impressions recommended as inputs |
| Same [A] | Robyn expects weekly data: media spend and impressions by channel, sales, and external factors like seasonality, price and promotions | Prepare a weekly sheet | Weekly data is what Robyn's guide calls best practice [E], but it asks for at least two years of it (about 104 weekly rows), far more than a six to twelve month window gives (26 to 52 rows) [I] |

Sources: F203–F208, F273–F275

## 5. What is not known

- Number of hours of reporting delay in Ads Manager; only "short" is stated (2.1).
- How the Ads Reporting menu handles combinations of two breakdowns from one category; no platform page found states it, and the AI assistant answer is unverified (2.2).
- Whether Audience segments combines with Time or Dynamic creative asset breakdowns for offsite conversions (2.2).
- The Insights API rate-limit formula and what ad volume has to do with it; only error codes and per-Page ad limit fields are documented here (2.6).
- Minimum Brand Lift budgets for named countries: the platform's table figures were not captured; US, UK, Germany and Vietnam values come only from an AI assistant (2.10).
- Duration, response counts (250 or 500), and report timing for Brand Lift: the practitioner source disagrees with itself and with the AI assistant; no platform page found settles them (2.10, 2.11).
- How Brand Lift significance is shown and which metrics the results screen returns (2.11).
- What Meta publishes on MMM in general beyond a 2019 article and the Insights API restriction. Robyn is described by its own documents and code; no Meta Help page on its methods was found (2.12). [I]
- Whether Tatvic's guidance (new campaign, audience exclusion, unchanged settings) comes from Meta documentation (2.10).

## 6. Check yourself

1. A colleague deleted last year's campaigns to tidy the account and now cannot find them in the default report. What happened, and what would you do?
   **Answer:** Deleted campaigns, ad sets and ads no longer appear in the default view of Ads Manager or Ads Reporting. They can still be found with search filters and can be duplicated, but not restored. Use a filter that includes deleted items. Turning an ad off, rather than deleting it, keeps it intact.
2. You want reach for each hour of the day. Why does Ads Manager refuse, and what do you use instead?
   **Answer:** Unique metrics such as reach, unique CTR and cost per 1,000 accounts reached cannot be shown in the hourly breakdown, because a unique metric counts each account once across the period and hourly figures would count the same account several times. Use the daily breakdown for reach and the hourly one for volume and cost.
3. A dashboard asked for purchases through unique_actions and stopped showing them after 30 October 2024. Another asked for the 28-day view window in January 2026 and got an empty table. What should each switch to?
   **Answer:** unique_actions now returns only four action types (link_click, onsite_conversion_messaging_first_reply, onsite_conversion_total_messaging_connection and outbound_click), so purchase counts should come from actions, which was unaffected. The 7-day and 28-day view windows return no data from 12 January 2026, so use a click window such as 28d_click, or 1d_view.
4. Why is "no error message" not proof that an Insights API script is working?
   **Answer:** Removed windows and limits return empty data instead of an error, so a script can appear to work while reporting zeros. Check for empty responses rather than relying on error messages.
5. A synchronous Insights request over a large account comes back with error 100, subcode 1504018. What does it mean and what are your options?
   **Answer:** The synchronous request timed out. Use a smaller date range, request less data, or use asynchronous jobs. Requesting only the metrics you need also helps, because each metric triggers a separate scan.
6. You are told to compare six age groups. Should you create six ad sets? Why or why not?
   **Answer:** No. Meta's advice is to use breakdowns in reporting, here the Age breakdown, instead of fragmenting audiences. Splitting similar targeting across many ad sets divides the audience, can reduce performance, and keeps each ad set longer in the learning phase.
7. Your team wants a Brand Lift study across two countries. What decides whether the test can run?
   **Answer:** The associated campaigns must meet the minimum budget for the audience's countries; with several countries, the highest minimum applies. Countries not listed have a default minimum of USD 15,000. Amounts are stated in USD and converted locally, and the figures were stated as of 15 September 2026, so check Experiments for the current number.
8. A report shows 1,830,000 accounts reached and an 11.6-point brand lift. How many additional accounts is that?
   **Answer:** Brand lift equals accounts reached multiplied by the lift per cent: 1,830,000 × 0.116, about 212,000 additional accounts.
9. What inputs does marketing mix modelling use, and why is it suggested to use impressions rather than spend for digital channels?
   **Answer:** It uses historical totals over time, not individual user tracking. Paid impressions are recommended as inputs for digital channels. Spend can be a poor stand-in because price per impression varies, while impressions capture exposure. A suggested time frame is six to twelve months, which is expert opinion from 2019 and not a Meta rule.
10. Ads Manager shows wrong numbers for a day because of a reporting problem. Can you expect a refund, and what should you do?
    **Answer:** Not typically; insights or reporting issues are generally not refundable. Document the problem and keep your own export of the data.

## 7. Connects to

- [02 — Signals](02-signals.md): the quality of conversion data sent through the Pixel and Conversions API decides what the reports can show.
- [03 — Campaign structure](03-campaign-structure.md): objectives, ad sets and placements set the levels you report on and why fewer, larger ad sets give steadier results.
- [04 — Bidding and budget](04-bidding-budget.md): learning and budget decide how fast an ad set gives readable results.
- [10 — Measurement](10-measurement.md): how attribution windows are chosen and why lift tests show causation that reports cannot.
- [11 — Diagnostics](11-diagnostics.md): breakdowns are the main tool for finding why results changed.
- [20 — Awareness and reach](20-awareness-reach.md): Brand Lift and ad recall lift are how awareness goals are judged.
- [22 — Placements and brand safety](22-placements-brand-safety.md): placement breakdowns show where the money actually went.
- [23 — Creators and branded content](23-creators-branded-content.md): partner and branded content insights sit alongside the reports described here.
- [25 — Admin and billing](25-admin-billing.md): refunds and charges, and who may open and request reports.
- [26 — AI tools and automation](26-ai-tools-automation.md): the Ads CLI and other tools read the same insights.

## 8. Changelog

What changed in this module after its first check, newest first. F numbers are resolved in `research/source-maps/24-reporting-brand-measurement.json`.

### 2026-12-16: Robyn statements corrected

**Statements replaced**

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| 1, 2.12 | That Robyn is Meta's mix modelling code rested on an AI answer | Meta's Robyn documentation says so | [Robyn documentation](https://facebookexperimental.github.io/Robyn/docs/welcome/) |
| 4 | Weekly data fits the six to twelve month suggestion | Robyn's guide asks for at least two years of weekly data | [analyst's guide](https://github.com/facebookexperimental/Robyn/blob/5915aa9d/website/docs/analysts-guide-to-MMM.mdx) |
| 5 | Robyn's methods and settings are not described by any platform page found | Robyn's own documents and code describe them | [maths page](maths/robyn-mmm.md) |

**Added**

- §2.12: that Robyn's guide asks for at least two years of weekly data, and a pointer to the maths page, [Media mix modelling with Robyn](maths/robyn-mmm.md).

Sources: F272–F275
