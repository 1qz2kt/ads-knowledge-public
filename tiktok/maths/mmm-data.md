# TikTok data for media mix models: what the data request offers, and what it leaves unstated

Verified on: 2026-12-18 (TikTok Help Center pages, one TikTok blog post and one TikTok one-pager PDF read on 2026-12-18, each dated by its own line where it has one; two developer-doc pages read in Chrome on 2026-12-18; Robyn's guide and Meridian's data-collection page re-read on 2026-12-18; older TikTok facts from 2026-12-05) · Card T-14 · Review: pending (the writer of this page is not its reviewer) · Tags

This page asks what TikTok hands to someone who builds a media mix model (MMM): who can ask for the data and how, which fields, at what grain (day, country, US market area, campaign), how far back it goes, what "paid" and "earned" mean in it, and how it differs from the numbers in Ads Manager reports and from attribution. It does **not** explain the model itself: that stays on [Meta's Robyn page](../../meta/maths/robyn-mmm.md) and [Google's Meridian page](../../google/maths/meridian-mmm.md), which this page links wherever it says what TikTok's data would give them. The only maths here is counting: how long the history is in days and weeks, and what a choice of week start does to a daily file.

**Read this first.**
- **TikTok describes the request in words on its Help Center pages, and the columns in a linked sheet.** The two Help Center pages (both "Last updated: August 2025") list the request form (report name, advertiser IDs, date range, country code, media type) and name a few measures (impressions, spend, with campaign and US market-area levels) F1, F2, F3. The developer page for the MMM API links "MMM templated data schema", a **view-only sheet hosted by ByteDance on a Lark (Feishu) host, not on Google Sheets**, last modified 26 February 2025 F4. Its header row has <!--c:sheet_n-->46<!--/c--> column names, listed in section 4.2 F5.
- **The sheet gives names and possible values, not definitions, and its one sample row is TikTok's own sample and leaves the id columns empty.** No page read says which columns are filled at which level F5, F6. A vendor's connector page lists names that the sheet contains, so it adds nothing TikTok does not already state `[P]` F7, F8.
- **The history claim is "up to four years", with two different limits.** The Help Center says paid data (including Pangle) covers four years and earned data starts on 1 July 2023 F9; the blog post says "up to four years" of "complete, MMM-ready" history from Ads Manager and does not mention the earned start F10; the API says the start date of a request cannot be earlier than four years ago F11. Section 4.3 counts both.
- **Paid and earned are not two kinds of paid media.** Earned is non-paid impressions and video views from Brand Mission and Brand Effect campaigns on the Help Center page F12; the one-pager adds Hashtag Challenge and lists GMV Max organic data as a separate item F13.
- **The data is the platform's own count of delivery, not a result.** It carries what TikTok delivered and spent; the sales or other results the model explains come from the advertiser's own records `[I]`. The linked sheet has no conversion, sale or order column F5, although the blog's list of paid measures names conversions F14.
- **Every toy number is an illustrative input, not a benchmark and not TikTok data.** Where TikTok, Robyn or Meridian state a figure the page says so.

## 1. The question this page answers

1. **What is the MMM data request, who can make it and how?** Section 4.1.
2. **What does the data contain, and at which grain?** Section 4.2.
3. **How far back does it go, and is that long enough for the two tools?** Section 4.3 and Example 1.
4. **What does "paid" mean and what does "earned" mean?** Section 4.4.
5. **Which partners and programmes does TikTok name?** Section 4.5.
6. **How does this data differ from Ads Manager reports and from attribution?** Section 4.6.
7. **What does it supply to Robyn's and Meridian's input formats, as far as their pages say?** Section 4.7 and Examples 2 and 3.
8. **What does the developer documentation add?** Section 4.8.

**The short answers (the counts are our arithmetic `[I]`; the rules are TikTok's):**

- <!--c:short_hist-->Four years back from 18 December 2026 is 1,461 days, or 208 whole weeks; the earned history is 1,266 days, shorter than the paid history by 195 days.<!--/c-->
- <!--c:short_need-->208 paid weeks are 2.00 times Robyn's 104-week minimum and 1.33 times Meridian's 156-week national rule.<!--/c-->
- <!--c:short_weeks-->The same 14 toy days give 2 whole weeks when weeks start on Sunday and 1 whole week plus two part weeks when they start on Monday.<!--/c-->
- <!--c:short_sheet-->The sheet's header row has 46 columns: 7 counts or costs and 39 others. The vendor's list (41 names) shares 41 names with it, has 0 that the sheet lacks, and the sheet has 5 the vendor's list lacks (product_level1, product_level2, product_level3, product_level4, product_breaker); the sheet is longer than the vendor's list. None of its names is a rate (0) and none names a conversion, sale or order (0).<!--/c-->
- TikTok's pages state the "23x higher than last-click" figure as another party's MMM result F15, F16; Example 4 shows that the words allow two readings and the pages do not say which is meant.

## 2. The idea in plain words

**An MMM runs on totals over time.** It needs, for each period, how much each channel delivered or cost and what the business achieved, and it looks for the pattern linking them; it needs no information about single users `[I]` F17. The model itself is on the Robyn and Meridian pages. This page is about the input side: what TikTok can give.

**TikTok's request is a file request, not a report.** You name a report, choose advertiser IDs, dates, countries and a media type, and TikTok prepares a file in a Past requests tab F18, F19. It is a different thing from a report built in Ads Manager's reporting tab `[I]`; section 4.6 lists what the pages say about that difference.

**History is counted in rows.** A daily file for four years has far more rows per cut of the data than a weekly model wants. Example 1 counts the days and weeks and Example 3 shows why the day a week starts on matters when daily rows are added up.

**"Paid" and "earned" are TikTok's own labels.** Paid is the delivery of ads you bought; earned is delivery from certain non-paid programmes. What TikTok's pages say about each, and what they leave out, is in sections 4.4 and 5.

## 3. Notation

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| H_paid | Length of the paid history counted back from the date the page was written | days or whole weeks | `[M]` F9, counted `[I]` |
| H_earned | Length of the earned history, from its start date to that date | days or whole weeks | `[M]` F9, counted `[I]` |
| W_min | History a tool's page asks for, as weeks (years times 52) | weeks | `[E]` F20 Robyn; `[M]` F21 Meridian |
| r | Observations per independent variable | no unit | `[E]` F22 |
| n_v | Variables the history can carry at ratio r, H divided by r | variables | `[I]` |
| t_w | Weekday on which a week starts | Sunday or Monday | `[E]` F23 |

## 4. The derivation, step by step

### 4.1 What the request is, who can make it and how

**TikTok states `[M]`.** MMM data can be pulled through two endpoints: the MMM API and the Ads Manager interface F24. Both are open to all advertisers and partners with Ads Manager access F25, F26. The one-pager lists a third, Partner Center, intended for selected partners, "to be deprecated" and giving partial MMM data F27. The page recommends the API if you can use APIs, pull data often or manage several advertiser accounts, and the interface if you lack API capability or want an easy pull F24. The blog post adds that the interface suits those who do not need data often or lack developers or an analytics team F28, and that the API lets you schedule downloads F29.

**Access has two levels.** Before you can pull data you need two-level access to the client's Business Center F30. At Business Center level, an Operator or Analyst role is granted by you or the agency to the MMM partner F31. At user level, an Operator or Analyst role is granted by the partner's Business Center Admin to other accounts in the same Business Center F32. If an advertiser ID is missing from the request dropdown, you need at least Analyst permission from the account admin F33.

**The steps.** In Ads Manager open the Tools tab and click MMM Data Request in the Management section F18. Fill in the request form: a report name (no special characters or spaces F34); advertiser IDs, from a dropdown of those you can reach at user level F35; a date range, where the data granularity is daily F36; a country code, default All F37; and a media type, default All, with Earned, Paid or all media as options F38. After Submit the tab changes to Past requests, which shows the fields, the time of submission and a download option when the report is ready F19. The status is In progress while it is processed and Completed when it can be downloaded F39, F40.

**What the page leaves out `[M]` and `[I]`.** The how-to page states no processing time, no file format, no column list and no limit on how many requests you can make F6. The blog's Q and A says an Ads Manager pull is "MMM-ready" and designed for speed, and gives no schema, refresh frequency or price F41.

Sources: F24, F25, F26, F27, F28, F29, F30, F31, F32, F33, F18, F34, F35, F36, F37, F38, F19, F39, F40, F6, F41

### 4.2 What the data contains, and at which grain

**TikTok's Help Center states `[M]`.** TikTok provides detailed metrics including impressions and spend at campaign level and at DMA level, which the page calls US only F3 (a DMA is a US television market area `[I]`). The date range comes with daily granularity F36. The country code can be All or chosen countries F37. The pipeline is described as having "tailored and granular" dimensions and metrics, with more segmentation and metrics added continuously F42, and the one-pager says the data has granular dimensions across ad format, buying type and audience segment F43. Both endpoints give a standard file output that includes US DMA data F44. The one-pager lists paid media data as impression, click, spend "and so on" F45, and the blog lists ad spend, impressions, clicks and conversions F14.

**The linked schema sheet states `[M]`.** The Sample Output tab has a header row of <!--c:sheet_n-->46<!--/c--> columns F5:
- identifiers and names: advertiser_id, campaign_id, ad_group_id, ad_id, advertiser_name, customer_name, campaign_name, ad_group_name, ad_id_name, brand, sub_brand;
- counts and costs (<!--c:sheet_counts-->7<!--/c-->): usd_cost, advertiser_currency_code_cost, impressions, clicks, video_views, 2_sec_video_views, video_views_100percent F46;
- time and place: date, country_code, country_name, dma_id, dma_name, currency_code;
- how the delivery was bought: impression_type, pricing_type, advertising_objective, campaign_category, ad_product_position, aeo_type, aco_type, is_spark, dpa_local_audience, custom_audience, lookalike_audience;
- who was targeted: targeted_audience_age, targeted_audience_gender, targeted_audience_provinces, targeted_audience_platform_type, targeted_audience_language, targeted_audience_interest;
- product labels: product_level1 to product_level4 and product_breaker.

The second tab lists possible values for the coded columns F47, F48, F49, F50, F51: for example pricing_type takes OCPM, CPV, CPM, GD, CPC, OCPC or CPT; impression_type takes Paid or Earned; campaign_category takes Performance Auction, Brand Auction, Reach & Frequency or Brand Reservation. The sample row shows the date as a number written year, month, day F50. The sheet's DMA values are described as US market areas F52; the sample row is TikTok's own sample, shows a DMA named Greater Perth with country US, and has clicks above impressions, so its values are placeholders and are not used as evidence F53. The second tab also holds an ad_classification column (Purchase, Promotion, Complimentary, Make-Good, Trade) that is not among the header columns F54. Our count of the header, set against the vendor's list `[I]`: <!--c:sent_sheet-->The sheet's header row has 46 columns: 7 counts or costs and 39 others. The vendor's list (41 names) shares 41 names with it, has 0 that the sheet lacks, and the sheet has 5 the vendor's list lacks (product_level1, product_level2, product_level3, product_level4, product_breaker); the sheet is longer than the vendor's list. None of its names is a rate (0) and none names a conversion, sale or order (0).<!--/c-->

**What a vendor's connector lists `[P]`.** Adverity's page for its TikTok MMM connector lists <!--c:vend_metrics-->7<!--/c--> metrics F7 and <!--c:vend_dims-->34<!--/c--> dimensions F8, with impression_type described as paid or earned F55. It does not date its page and says other fields might be available. Its names all appear in TikTok's sheet, so it is a consistent but secondary list `[I]`.

**What TikTok does not state `[I]`.** No page read says which measures are filled at which level (the sample row leaves the id and name columns empty), whether a row is one ad, one campaign or one cut of several, whether DMA rows exist outside the US (the Help Center says US only, and the sample row's DMA name does not look like a US market area), whether the audience columns split the rows, or what the spend columns hold for earned rows F6, F41, F5.

Sources: F3, F36, F37, F42, F43, F44, F45, F14, F5, F46, F47, F48, F49, F50, F51, F52, F53, F54, F7, F8, F55, F6, F41

### 4.3 How far back it goes

**TikTok states `[M]`.** The Help Center's page says the available data is paid (including Pangle) for 4 years and earned since 1 July 2023, for both the API and the interface F9. The October 2025 blog post says the interface lets clients and partners pull "up to four years of complete, MMM-ready historical data" F10, and its Q and A says the same F10. The Help Center's two pages carry the line "Last updated: August 2025" F1, F2; the blog post is dated 7 October 2025 F56. The developer pages for creating a request and for the request history both say the start date cannot be earlier than four years ago F11, F57, which reads as four years before the day of the request `[I]`; they do not mention the earned start date, and no page says how that date moves, if at all `[I]`.

**Our counting `[I]`.** Take the date this page was written, <!--c:read_date-->18 December 2026<!--/c-->, as the request date and count calendar years back from it.

**Worked example 1: how long four years and the earned history are** `[I]` (the 4 years and the 1 July 2023 start are TikTok's F9; counting from the page's date is our choice)

<!--c:sent_hist-->Counted back from 18 December 2026, four years of paid history start on 18 December 2022: 1,461 days, 208 whole weeks and 5 days over. Earned history starts on 1 July 2023: 1,266 days, 180 whole weeks and 6 days over. The earned history is shorter than the paid history, by 195 days (27.9 weeks), and covers 87% of it.<!--/c-->

- Paid: start <!--c:paid_start-->18 December 2022<!--/c-->, <!--c:paid_days-->1,461<!--/c--> days, which is <!--c:paid_years_check-->4.00<!--/c--> years of 365.25 days: the extra day is one leap day.
- Earned: start <!--c:earned_start-->1 July 2023<!--/c-->, <!--c:earned_days-->1,266<!--/c--> days, <!--c:earned_years-->3.47<!--/c--> years.

What this shows `[I]`: the "four years" and the "since 1 July 2023" limits are different lengths on today's date, so a request that spans both gives paid rows that start earlier than the earned rows, and a model that uses both starts on the later date for any variable that needs both `[I]`.

Sources: F9, F10, F1, F2, F56, F11, F57

### 4.4 Paid and earned

**TikTok states `[M]`.** The Help Center says earned data includes non-paid impressions and video views from Brand Mission and Brand Effect campaigns F12. The blog post says earned data from Branded Mission and Branded Effect packages can now be added to MMM alongside paid metrics such as ad spend, impressions, clicks and conversions F14. The one-pager lists earned media as Branded Mission, Branded Effect and Hashtag Challenge F13, and lists "organic media data (GMV Max)" as its own line F13. The blog adds that GMV Max clients can feed full media data, paid and non-paid, into the pipeline F58. The Help Center page says paid and earned data capabilities are accessible only from the MMM pipeline F59. The request form's media type options are Earned, Paid or all media F38.

**The developer pages `[M]`.** The create endpoint's media type takes All (recommended, both paid and earned), Paid (advertising you have paid for directly, such as TV commercials and social media ads) or Earned (advertising gained through organic means, such as social media mentions), default All F60. The schema sheet's impression_type column takes Paid or Earned F47. Those examples are the developer page's own words; the Help Center ties earned to Brand Mission and Brand Effect campaigns F12, so the two descriptions do not match word for word `[I]`.

**Where the pages differ `[I]`.** The Help Center and the blog write "Brand Mission" and "Branded Mission" for what appears to be one programme, and the one-pager adds Hashtag Challenge, which the other two pages do not name; this page keeps each page's wording and does not decide whether they are the same set. The Help Center describes earned data as "non-paid impressions and video views", while the blog lists paid measures that include clicks and conversions without saying whether earned rows carry them F14, F12.

**For the two tools `[I]`.** Robyn's guide calls media variables with a clear spend paid media variables and marketing activity without a clear spend organic variables F61. Meridian says paid media needs spend plus an exposure measure, and organic media has no spend but needs an exposure measure F62. Earned rows, which TikTok describes as non-paid impressions and video views, look like the second kind, but neither TikTok nor the tools say how to classify them, and a spend-free variable is only possible if the file gives earned rows no spend; TikTok does not say what the spend columns, usd_cost and advertiser_currency_code_cost, hold for them F5 `[I]`.

Sources: F12, F14, F13, F58, F59, F38, F60, F47, F61, F62, F5

### 4.5 Partners and programmes

**TikTok states `[M]`.** The Help Center page says TikTok works with leading MMM providers such as Nielsen, MetricWorks and Sellforte F63. The blog post names <!--c:partner_n-->15<!--/c--> badged MMM partners, a list that includes all <!--c:help_in_blog-->3<!--/c--> of the <!--c:help_partner_n-->3<!--/c--> the Help Center names, and says they meet "rigorous criteria" F64. It points to partners.tiktok.com for the full list, under measurement and cross-channel F65, and invites MMM providers to ask their TikTok representative about badged measurement partner status F65. The blog lists no criteria. The one-pager says questions go to your CSM or BPM and gives MMM experts for deep-dives F43.

**What the pages do not say `[I]`.** No page read gives the badge criteria, a fee, whether partners get data you have not authorised, or whether using a badged partner changes the data you get F41. The access section above says the MMM partner is given Business Center access by the advertiser or agency F31.

Sources: F63, F64, F65, F43, F41, F31

### 4.6 How this differs from Ads Manager reporting and from attribution

**TikTok states `[M]`.** The Help Center says paid and earned data capabilities are accessible only from the MMM pipeline F59. The data is requested through its own form F18. The MMM request form carries no attribution setting or window F18, and the linked sheet has no conversion column F5. Ads Manager credits a conversion to one touch by a rule (see [Attribution and modelled conversions](attribution.md)).

**Our reading `[I]`.** From the first statement, earned rows are not an Ads Manager report option, and the data is not a custom report. From the sheet, no attribution rule can be applied to the file as the sheet shows it, although the blog's list of paid measures names conversions, so which of the two is right for a given file is not settled.

What the blog says `[M]`: The blog frames MMM as a way to measure beyond last-click attribution and says to start with Assisted Conversions in Attribution Analytics if you rely mainly on TikTok, TikTok Shop and one other channel, and with a media mix model if you have a broader mix F66.

**The 23x claim `[M]`, reported as another party's.** The blog attributes "23x higher than last-click" to an Ovative Group MMM analysis from 2024 F15; the Help Center states it as a benefit of the data endpoints F16. It also reports a Nielsen study commissioned by TikTok, US only, covering <!--c:nielsen_n-->7<!--/c--> retail advertisers from February 2021 to January 2023 F67, and says case-study claims are brand-reported and not verified by TikTok F68. The pages give no sample size for the Ovative figure and say what it compares only as "last-click models".

**Worked example 4: two readings of "23x higher"** `[I]` (the 23 is TikTok's F16; the last-click return of 1.00 is an illustrative input, not a benchmark)

<!--c:sent_claim-->From a last-click return of 1.00 per unit of spend (an illustrative input), "23x as high" gives 23.00, while "23 times higher" read strictly as an addition of 23 times gives 24.00; the second reading is higher than the first by 1.00, and TikTok's pages do not say which reading they mean.<!--/c-->

What this shows `[I]`: the figure compares an MMM estimate with a last-click report, which are two different counts, and a ratio is only meaningful with both counts defined; TikTok's pages define neither.

**What the data does not do `[I]`.** A pull of delivery and spend is an input to a model. It is not itself an estimate of lift, incrementality or return: those come from the model or from a [split test or lift study](lift-tests.md).

Sources: F59, F18, F5, F66, F15, F16, F67, F68

### 4.7 What TikTok's data supplies to Robyn and to Meridian, as far as their pages state it

**What the tools' pages ask for `[E]`, `[M]`.** Robyn's guide asks for at least two years of weekly data (and more than two years for monthly-only data), weekly as best practice with daily acceptable if extra checks are done, and market level (DMA or state) as best practice with national data acceptable F20, F69. It prefers impressions as model input over spend, and still wants spend to work out return F70. It suggests one variable per <!--c:rows_per_var-->10<!--/c--> observations F22 and asks you to agree up front which weekday a weekly model starts on F23. Its section on Meta's own feed says the feed can be split by day, country, region, placement, objective, format, campaign and ad set F71. Meridian's page asks for weekly data as best practice, daily acceptable, monthly risky, at least two years of weekly data for a geo model and three years for a national one F72, F21. It needs media and spend to have the same dimensions, dates in 7-day steps for weekly data, rows grouped by week start and geo and summed F73, no missing values (missing media filled with 0) and no summing of rates F74.

**What TikTok's request supplies against that `[I]`:**

| Need (Robyn or Meridian) | What TikTok's pages state | Gap or unknown |
|---|---|---|
| Time grain: weekly best, daily acceptable | Daily granularity F36; a date column F5 | Weekly totals are made by the user; week start is the user's choice (Example 3) |
| History: two years weekly, three nationally | Four years paid, earned since July 2023 F9 | Counted in Example 2 |
| Market: DMA or state, or national | country_code, country_name, dma_id and dma_name F5; DMA is US only F3 | TikTok says US only for DMA; the sample row's DMA name looks non-US; no state level stated |
| Exposure plus spend for paid media | impressions, clicks, video views, usd_cost and advertiser_currency_code_cost F5 | Which level fills which column not stated. Robyn prefers impressions and advises against clicks F75; the file has ad-level id columns, and Meridian says to sum campaigns into channels per geo and period F76, so rows would need summing first `[I]` |
| Organic or unpaid media with an exposure measure | Earned impressions and video views F12; impression_type Paid or Earned F47 | What the spend field holds for earned rows is not stated |
| The result being explained (sales, leads) | None: no conversion, sale or order column F5 | Comes from the advertiser's own data `[I]` |
| Summable measures, no rates | Seven counts or costs and no rate column F5 | None |
| No missing values | Not stated | A user check |

**Worked example 2: the history against what the two pages ask for** `[I]` (the two-year, two-year and three-year figures are Robyn's F20 and Meridian's F21; the 10 observations per variable is Robyn's F22; the counts are from Example 1)

<!--c:sent_need-->In whole weeks, four years of paid history is 208 weeks, 2.00 times the 104 weeks of Robyn's two-year minimum and 1.33 times the 156 weeks of Meridian's three-year national rule of thumb. The earned history, 180 weeks, is also more than 156 weeks, but only since 27 June 2026 (174 days before 18 December 2026); before that day it was shorter than 156 weeks. At one variable per 10 observations the paid history can carry about 20.8 variables and the earned history about 18.0, which is fewer than the paid history.<!--/c-->

- Robyn asks for <!--c:w_robyn_years-->2<!--/c--> years, <!--c:need_robyn-->104<!--/c--> weeks; Meridian <!--c:w_geo_years-->2<!--/c--> years (<!--c:need_geo-->104<!--/c--> weeks) for a geo model and <!--c:w_nat_years-->3<!--/c--> years (<!--c:need_nat-->156<!--/c--> weeks) nationally.
- Paid weeks over Robyn's minimum: <!--c:paid_vs_robyn-->2.00<!--/c-->; over Meridian's national rule: <!--c:paid_vs_nat-->1.33<!--/c-->. Earned weeks over the same two: <!--c:earned_vs_robyn-->1.73<!--/c--> and <!--c:earned_vs_nat-->1.15<!--/c-->.
- Counted in weeks, the earned history passed <!--c:need_robyn-->104<!--/c--> weeks on <!--c:earned_104w_date-->28 June 2025<!--/c--> and <!--c:need_nat-->156<!--/c--> weeks on <!--c:earned_156w_date-->27 June 2026<!--/c-->; counted in calendar years it passed two years on <!--c:earned_2y_date-->1 July 2025<!--/c--> and three years on <!--c:earned_3y_date-->1 July 2026<!--/c-->. The two counts differ because a calendar year is more than 52 weeks.

What this shows `[I]`: on the page's date the claimed history is longer than either page's rule of thumb, for paid by a wide margin; it says nothing about whether the data has enough variation, which both pages say matters more than length `[I]`. The earned start date is fixed on the page, so the earned history only grows with time.

**Worked example 3: the same daily rows, two week starts** `[I]` (the daily grain is TikTok's F36; the 14 rows are an illustrative input, not a benchmark and not TikTok data; the advice to agree the start weekday is Robyn's F23 and the 7-day steps are Meridian's F73)

<!--table:weekly-->
| Weeks start on | Week begins | Days present | Impressions | Spend |
|---|---|---|---|---|
| Sunday | 29 Nov | 7 of 7 | 75,500 | 755 |
| Sunday | 6 Dec | 7 of 7 | 78,000 | 780 |
| Monday | 23 Nov | 1 of 7 | 10,000 | 100 |
| Monday | 30 Nov | 7 of 7 | 76,000 | 760 |
| Monday | 7 Dec | 6 of 7 | 67,500 | 675 |
<!--/table-->

<!--c:sent_weeks-->The 14 daily rows hold 153,500 impressions and 1,535 spend however they are grouped. Weeks starting on Sunday give 2 whole weeks of 75,500 and 78,000 impressions. Weeks starting on Monday give 1 whole week (76,000 impressions) and two part weeks of 1 and 6 days. The first Sunday week's impressions are lower than the only whole Monday week's, so the same rows give a different weekly series.<!--/c-->

What this shows `[I]`: the file gives days; a weekly model needs a rule for the week, and that rule belongs to the person building the model. Different week starts give different weekly series from the same rows, and part weeks at the edges need a decision (drop them or keep them).

Sources: F20, F69, F70, F22, F23, F71, F72, F21, F73, F74, F36, F5, F9, F3, F75, F76, F12, F47

### 4.8 What the developer documentation adds

**TikTok states `[M]`.** The guide page walks through three endpoints, create a request (/mmm/api/create/), check its status and get a download URL, and its sidebar lists a fourth page, the request history F77. A developer app needs the permission scope MMM Data Report under Reporting, the ad accounts must be in a Business Center, and the advertiser role on each must be Admin, Operator or Analyst F78.

**The request.** Required: advertiser IDs (TikTok recommends no more than 5) and, inside request_info, the targets, from_date and to_date, in YYYY-MM-DD in UTC+0, where the start cannot be earlier than four years ago F79, F11. Optional: campaign IDs (all campaigns if none are given), brand and sub_brand (copied into the file's Brand and Sub-brand columns), country codes (all countries if none are given) and media type (All, Paid or Earned, default All), plus an email address for the ready notice F79, F80, F81, F60. After creating a request, wait up to 24 hours for processing F82.

**The file.** The status is request received, in progress, completed - ready for download, or failed with a reason F83. The download endpoint returns a URL to a compressed CSV file, valid for seven days; after that you ask for a new URL F84. The history endpoint returns past requests and uses numbers for media type (0 All, 1 Earned, 2 Paid) and for status (1 received, 3 in progress, 5 completed, 2 or 4 failed) F57.

**What the pages leave out `[I]`.** No limit on the number of requests or on the file size, no row count, no sample beyond one row, and no statement of how the Ads Manager route's processing time compares with the API's 24 hours F6, F82, F5.

Sources: F77, F78, F79, F11, F80, F81, F60, F82, F83, F84, F57, F6, F5

## 5. What TikTok states, what the vendor lists, what is not stated

### 5.1 What TikTok states (`[M]`)

- Two endpoints (the MMM API and the Ads Manager interface) and a third, Partner Center, in the one-pager only F24, F27.
- A request form with report name, advertiser IDs, date range, country code and media type; daily granularity; a Past requests tab F18, F36, F19.
- Three API endpoints on the guide page and a history page beside them, a permission scope, a processing time of up to 24 hours, a compressed CSV file and a download link valid for seven days F77, F78, F82, F84.
- A header row of columns and the possible values of the coded ones, in a view-only sheet linked from the developer page F4, F5, F47.
- Impressions and spend at campaign and US-only DMA levels on the Help Center pages F3.
- Paid data (including Pangle) for 4 years and earned data since 1 July 2023 on the Help Center page; "up to four years" on the blog and a start date no earlier than four years ago in the API F9, F10, F11.
- Earned means non-paid impressions and video views from Brand Mission and Brand Effect campaigns on the Help Center page; the one-pager adds Hashtag Challenge; the developer page gives "social media mentions" as an example F12, F13, F60.
- Named partners and a directory F63, F64, F65.

### 5.2 What a vendor lists (`[P]`)

- The 7 metrics and 34 dimensions of one vendor's connector; all appear in TikTok's sheet, so the list adds nothing new F7, F8.

### 5.3 What is not stated (we looked and did not find it, `[I]`)

- **A definition of any column,** a full sample file, or which columns are filled at which level; the sample row leaves the ids empty F5.
- **Whether DMA rows exist outside the US:** the Help Center says US only F3, while the sample row's DMA name looks non-US F53.
- **What the spend columns hold for earned rows,** and whether earned rows carry clicks.
- **How the "conversions" in the blog's list of paid measures reach the file,** since the sheet has no conversion column F14, F5.
- **Whether the earned start date ever moves,** and whether the Ads Manager route has the same 24-hour processing as the API F82.
- **A sales or result column.** The data is delivery and spend; results are the advertiser's.
- **Request limits, file size, refresh frequency and price** F6, F41.
- **The badge criteria for partners** F41.
- **How the 23x figure was computed,** its sample and what "higher" is measured against F15.

## 6. What this means in practice

- **Request a small file and read its header against the sheet before planning the model.** The sheet gives the column names, but not how they fill at each level `[I]`.
- **Plan for daily rows and your own week rule.** Agree the week start with whoever builds the model, as Robyn's guide advises F23 `[I]`.
- **Take the result column from your own records.** TikTok's file has delivery and spend only `[I]`.
- **Treat paid and earned as separate variables,** and check what the spend columns hold for earned rows before using them `[I]`.
- **A long history is not the same as a good one.** Four years is longer than both pages' rules of thumb, but both pages also ask for spend that varies; check the history for that `[I]`.
- **Do not read the 23x figure as a property of your account.** It is another party's average, defined only as "higher than last-click models" `[I]`.

## 7. Related pages

- [Robyn: media mix modelling with Meta's tool](../../meta/maths/robyn-mmm.md) and [Meridian: Google's tool](../../google/maths/meridian-mmm.md): what the data goes into.
- [Attribution and modelled conversions](attribution.md): what Ads Manager credits, and the rules a model does not use.
- [Split-test and lift-study statistics](lift-tests.md): the experiments that can calibrate a mix model.
- [Module 24, reporting and brand measurement](../24-reporting-brand-measurement.md#27-media-mix-modeling-data): the request steps in the reading order.
- [Module 10, measurement](../10-measurement.md): the measurement tools around it.

## 8. Sources

TikTok Help Center pages read on 2026-12-18 (both "Last updated: August 2025"): About Media Mix Modeling in TikTok Ads Manager; How to pull Media Mix Modeling (MMM) data in TikTok Ads Manager. TikTok For Business blog post "Measure TikTok more effectively with media mix modeling" (7 October 2025) and the one-pager PDF it links (undated). TikTok API for Business pages read in Chrome on 2026-12-18: Media Mix Modeling data request; Create an MMM data request; Check the status of an MMM data request; Obtain the download URL for MMM data; Get the MMM data request history. The view-only sheet "MMM templated data schema" linked from the developer page (last modified 26 February 2025), read on screen only, nothing copied or downloaded. One vendor page (Adverity, TikTok MMM connector, undated, `[P]`). Robyn's analyst's guide at the pinned commit and Meridian's data-collection page, re-read on 2026-12-18. Facts of 2026-12-05 from the two Help Center pages.

Sources: F1, F2, F3, F4, F5, F6, F7, F8, F9, F10, F11, F12, F13, F14, F15, F16, F17, F18, F19, F20, F21, F22, F23, F24, F25, F26, F27, F28, F29, F30, F31, F32, F33, F34, F35, F36, F37, F38, F39, F40, F41, F42, F43, F44, F45, F46, F47, F48, F49, F50, F51, F52, F53, F54, F55, F56, F57, F58, F59, F60, F61, F62, F63, F64, F65, F66, F67, F68, F69, F70, F71, F72, F73, F74, F75, F76, F77, F78, F79, F80, F81, F82, F83, F84
