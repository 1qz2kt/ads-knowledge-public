# TikTok Ads settings reference

Every TikTok Ads setting that a recorded fact names with a place, a choice or a default, one row each. The rows cover TikTok Ads Manager, the tools around it and the Marketing API. Each row gives the level, where it is, the choices, the default and what it changes.

Facts read on: 2026-12-05 to 2026-12-18 · Tags: see [README](../README.md#evidence-tags)

Use this page to find a control and its choices. Use the numbered modules to decide what to choose. For numeric limits (minimum budgets, text lengths, file sizes) see the limits reference, which sits beside this page once published; this page does not repeat them.

## How to read it

- **A language model sorted these rows from recorded help-page and developer-page facts.** No person wrote or checked a row against a screen. No row was seen on screen: no account screen was read. Every row comes from TikTok's Business Help Center or its Marketing API documentation. **Coverage is thin:** 521 of 680 rows (77%) have no default stated, 256 have no place, and 242 name no options. Most rows come from facts recorded before this page; this page added 25 facts from 12 help pages and one developer page (the ad group reference), a second pass on 2026-12-18 added 80 more facts from 15 developer pages, and a third pass on 2026-12-18 added 35 of its 36 new facts from the GMV Max create and update developer pages (23 rows for GMV Max request parameters, marked Business API in the Where column, and two existing rows extended).
- Every row is `[M]`: it comes from TikTok's own pages.
- **Level** is the heading the row sits under: account (account, billing, payments, users, Business Center), campaign, ad group (budget, schedule, bidding, optimization, targeting, placements, delivery), ad (creative, identity, text, tracking), or tools (Events Manager, catalogs, audience library, lead forms, creative tools, reports, and other screens outside the campaign tree). The model chose the level and the section from the wording of the facts, and a script did not check them.
- **Where** is a place, path, endpoint or request field only where a recorded fact says so. **Not stated** means no recorded source names a place, not that there is none.
- **Options** are the named choices the sources give, in their words (API values in capitals as the documentation shows them). A dash means they name none: the control may be a switch or a box to type in.
- **Default** is filled only where a source says so. **Not stated** means no recorded source names a default, not that there is none.
- **Checked** is the newest day a page behind the row was read. It is not the day TikTok wrote the rule.
- **Source** numbers belong to this page. To see a fact and its address: `python3 research-kit/tools/kb_query.py --facts tiktok/research/facts.jsonl --cite settings F1`

## What it does not do

- It is not every control TikTok has. It holds the settings that a recorded fact names with a place, a choice or a default, from the modules on campaign structure, bidding and budget, audiences, creative, catalog and commerce, leads, app promotion, measurement, awareness and reach, traffic and engagement, placements and brand safety, and administration. Developer pages were read only in part. The carrier, operating-system, device-model and ISP lists are returned by the Marketing API tool endpoints (the choices are not printed on the pages), and the 2026-12-18 pass read the create pages for campaigns, Upgraded Smart+ campaigns, ad groups and ads, the pixel create and update pages, and the Brand Safety Hub pages. Other developer pages, and every help page not recorded, were not read, so some controls, especially targeting choices, are absent or thin.
- It leaves out result metrics, report columns, numeric limits, prerequisites, one-off actions and the settings of third-party tools.
- Rows were merged by name within a level, but a control may still appear twice under different names where two pages name it differently, and API parameters may sit beside the screen setting they match.
- A script checked that every option appears in a fact the row cites, that every default comes from a fact that calls it a default, and that every number is in a cited fact. It cannot check the wording of "What it changes" or the level, so before a decision that costs money, read the fact and TikTok's current page.
- TikTok renames and moves controls often, and its developer pages announce removals (for example, manual-flow campaign creation for some objectives through the API ends on 1 January 2027 per the developer breaking-changes page; see the modules).

## Contents

| Level | Section | Rows |
|---|---|---|
| Account | [Billing and access](#account-billing-and-access) | 39 |
| Account | [Placements and brand safety](#account-placements-and-brand-safety) | 3 |
| Account | [Other](#account-other) | 10 |
| Campaign | [Budget and bidding](#campaign-budget-and-bidding) | 28 |
| Campaign | [Campaign setup](#campaign-campaign-setup) | 50 |
| Campaign | [Catalog and commerce](#campaign-catalog-and-commerce) | 12 |
| Campaign | [Measurement and events](#campaign-measurement-and-events) | 4 |
| Campaign | [Other](#campaign-other) | 4 |
| Ad group | [App promotion](#ad-group-app-promotion) | 8 |
| Ad group | [Audiences and data](#ad-group-audiences-and-data) | 3 |
| Ad group | [Budget and bidding](#ad-group-budget-and-bidding) | 56 |
| Ad group | [Campaign setup](#ad-group-campaign-setup) | 7 |
| Ad group | [Catalog and commerce](#ad-group-catalog-and-commerce) | 8 |
| Ad group | [Leads](#ad-group-leads) | 7 |
| Ad group | [Measurement and events](#ad-group-measurement-and-events) | 24 |
| Ad group | [Placements and brand safety](#ad-group-placements-and-brand-safety) | 40 |
| Ad group | [Targeting and delivery](#ad-group-targeting-and-delivery) | 70 |
| Ad group | [Other](#ad-group-other) | 8 |
| Ad | [Ads and creative](#ad-ads-and-creative) | 126 |
| Ad | [App promotion](#ad-app-promotion) | 3 |
| Ad | [Catalog and commerce](#ad-catalog-and-commerce) | 10 |
| Ad | [Measurement and events](#ad-measurement-and-events) | 8 |
| Ad | [Other](#ad-other) | 9 |
| Tools | [Ads and creative](#tools-ads-and-creative) | 13 |
| Tools | [Audiences and data](#tools-audiences-and-data) | 21 |
| Tools | [Catalog and commerce](#tools-catalog-and-commerce) | 20 |
| Tools | [Leads](#tools-leads) | 27 |
| Tools | [Measurement and events](#tools-measurement-and-events) | 36 |
| Tools | [Placements and brand safety](#tools-placements-and-brand-safety) | 6 |
| Tools | [Reporting](#tools-reporting) | 9 |
| Tools | [Other](#tools-other) | 11 |

Total: 680 rows.

## Account level


### Account: Billing and access

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| 2-step verification | Enterprise Business Center | — | Not stated | Adds a verification step at login; it must be turned on in TikTok Ads Manager before it can be used to log in. | 2026-12-05 | F77, F103, F673, F674, F765, F770 |
| Account information | Ads Manager under Tools, then Settings, then Account setup | — | Not stated | Shows and lets you edit the account information. | 2026-12-05 | F263 |
| Account type | TikTok Ads Manager or Business Center | Business | Not stated | Philippine B2B customers must select Business as the account type. | 2026-12-05 | F768 |
| ACE Fulfilment Verification | Not stated | Non E-commerce | Not stated | Applies only to e-commerce advertisers; non-e-commerce advertisers select Non E-commerce in the form. | 2026-12-05 | F19 |
| Ad accounts in invoice group | Not stated | All; manual selection | Not stated | Sets which ad accounts an invoice group includes: All or a manual selection. | 2026-12-05 | F563 |
| Ad credit type | Not stated | Free ad credit; Assignable ad credit | Free ad credit in the CNOB region and Assignable ad credit in all other regions | Sets the type of ad credit; the default type depends on the region. | 2026-12-05 | F562 |
| Auto balance recharge | Add balance in Seller Center | — | Not stated | Adds TikTok Shop funds to the ad account balance automatically; choose Disable auto recharge to turn it off. | 2026-12-05 | F606, F607, F610 |
| Autofill | User Settings or Browser Settings | — | Not stated | Autofill can be turned off in User Settings or Browser Settings, including payment and contact information. | 2026-12-05 | F568, F569 |
| Automatic bill payment rule | Payments under Settings, in the Amount due message | — | Not stated | Sets the automatic payment rule for bills; only online payment methods that support automatic payment are accepted. | 2026-12-05 | F611, F612 |
| Billing option | TikTok Business Center under Finance, Payment Management, Settings, Billing Options | manual payment; automatic payment; monthly invoicing; Manual payment; Pre-Pay (Manual Pay); Autopay; Credit Line; Monthly Invoicing | Not stated | Once set to monthly invoicing or automatic payment, the option cannot return to manual payment; allowed changes are manual to automatic, manual to monthly invoicing and automatic to monthly invoicing. | 2026-12-05 | F56–F59, F305, F322–F324, F435, F754, F758–F764, F783, F791–F793, F848 |
| Billing options | Enterprise Business Center | automatic payment; monthly invoicing | Not stated | Lets an Enterprise Business Center upgrade its billing options. | 2026-12-05 | F218 |
| Billing Sharing activation timing | Not stated | right after the Payer's verification; the Buyer's chosen custom date; after-partner-approves | Not stated | Sets when Billing Sharing starts: after the Payer's verification, on the Buyer's chosen custom date, or as soon as the Payer approves under the after-partner-approves option. | 2026-12-05 | F613, F614 |
| Budget cap | TikTok Ads Manager | — | Not stated | Lets accounts on automatic payment or monthly invoicing set a budget cap to control spending. | 2026-12-05 | F58 |
| Business Center billing option | Business Center | Manual Payment; Automatic Payment | Not stated | Deactivating an account requires this option to be Manual Payment or Automatic Payment. | 2026-12-05 | F519 |
| Business Center role | Business Center | Admin; Standard; Finance Analyst; Finance Manager | Not stated | Admin and Standard are the basic roles; Finance Analyst and Finance Manager are advanced roles added on top of Admin access. | 2026-12-17 | F1 |
| Charges Indicator | Not stated | We Bear | Not stated | When set to We Bear, TikTok bears the charges. | 2026-12-05 | F564 |
| Choose payer | Edit invoice group, under Invoices > Settings | — | Not stated | Changes the payer on an invoice group. | 2026-12-05 | F432 |
| CRM connection permissions | TikTok for Business user settings page | — | Not stated | CRM connection permissions can be managed on this page. | 2026-12-05 | F545 |
| Direct message permissions | TikTok accounts page | — | Not stated | Granted to selected users under Assign new member on the TikTok accounts page. | 2026-12-05 | F544 |
| Email domain allowlist | Enterprise Business Center | — | Not stated | A security option in Enterprise Business Center, set alongside 2-step verification. | 2026-12-05 | F103 |
| Invoices page filter | Finance tab in the left side menu, then Invoices page | Advertiser Account; Campaign ID; Billed to Organization; Invoice Number | Not stated | Filters the invoice list by advertiser account, campaign ID, billed organization or invoice number. | 2026-12-05 | F751, F752 |
| Login code | Not stated | Get login code | Not stated | Organization Accounts are accessed with a login code from the Get login code option instead of a traditional password. | 2026-12-05 | F471 |
| Member permissions | Ads tab, Account Management, Manage Members | — | Not stated | Grants a member permissions to the ad account, shop and TikTok account in Seller Center. | 2026-12-05 | F867 |
| National ID type | National ID field | CPF (Brazil); DNI (Argentina); DNI (Peru); RUT (Chile); CC (Colombia); CI (Ecuador); RFC (Mexico) | Not stated | Lists the ID types that the National ID field supports. | 2026-12-05 | F220 |
| Payment method | Not stated | current method; PayPal; new payment method | Not stated | Sets which payment method is used when adding balance. | 2026-12-05 | F285 |
| Payment methods | Settings next to the Available balance in Business Center Payment management | — | Not stated | Lets the advertiser add payment methods when there is no Payment Portfolio. | 2026-12-05 | F822 |
| PO number | Account Settings, Payment, Settings, then the PO section | — | Not stated | Holds a purchase order number for invoice tracking on monthly invoicing accounts; it can also be added, edited or removed per campaign with the PO Number custom column. | 2026-12-17 | F868–F870, F910 |
| Primary contact and billing info | Tools, Settings, Account setup | — | Not stated | Sets the primary contact and billing information for the account. | 2026-12-05 | F782 |
| Primary payment method | Tools tab at the top, under Settings, then Billing | — | Not stated | Sets the one primary payment method, which is the first one used to pay for ads. | 2026-12-05 | F702, F703 |
| Security options | Business Center | 2-Step Verification; email domain allowlist | Not stated | Sets the Business Center security options, which include 2-Step Verification and an email domain allowlist. | 2026-12-05 | F837 |
| Seller Center Ads tab access permission | Not stated | Shop Owner; Admin; Advertising Manager | Not stated | Needed to see the Seller Center Ads tab; a Business Center admin can grant admin permission to the Seller Center login email to fix an Invalid Permissions error. | 2026-12-05 | F864–F866 |
| Sharing between accounts | Not stated | — | on | Controls sharing between accounts in one Business Center. | 2026-12-05 | F299 |
| Spark Ads partner sharing | Partners tab of the TikTok account, Share with partner | Existing posts; Publish and manage new videos | Not stated | Both options must be turned on to let partners run Spark Ads. | 2026-12-05 | F659, F660 |
| Spending cap | Business Center using Budget Manager | — | Not stated | Sets spending caps for ad accounts. | 2026-12-05 | F155 |
| TikTok account permissions | Not stated | Existing posts; Publish and manage new videos; TikTok account sharing | Not stated | Sets what a member can do with a TikTok account to deliver Spark Ads; Existing posts and Publish and manage new videos must be on for a member to deliver them. | 2026-12-05 | F532–F534 |
| TikTok One online payment | Not stated | credit card; debit card; bank transfer; monthly invoicing | Not stated | Lists payment methods that eligible advertisers may use for TikTok One online payment; availability varies. | 2026-12-05 | F156, F157 |
| TRN, UIN and billing details | Account settings | — | Not stated | Lets advertisers who buy through Ads Manager update TRN, UIN and billing details. | 2026-12-05 | F411 |
| User permissions | Not stated | Admin; Operator | Not stated | While an account is suspended only delivery status can be changed, and Admin and Operator users can still change delivery status of campaigns, ad groups and ads. | 2026-12-05 | F264, F265 |
| VAT number | VAT registration section, during account creation | — | Not stated | Optional VAT number that can change how a transaction is taxed; leave the VAT registration section blank for political, charitable or non-profit purchases. | 2026-12-05 | F416–F418 |

### Account: Placements and brand safety

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Category Exclusion | Not stated | all ad accounts; selected ad accounts | Not stated | Brand-safety category exclusions can apply to all ad accounts or only selected ones; submitted changes override existing settings, and only a Business Center admin can edit it. | 2026-12-05 | F527–F529 |
| TikTok Inventory Filter | Business Center | Expanded; Standard; Limited | Not stated | Sets the inventory filter; changes can apply to all ad accounts or only to selected ad accounts. | 2026-12-05 | F535, F536 |
| Vertical Sensitivity | Business Center settings tab | — | Not stated | Edits Vertical Sensitivity from Additional controls; changes can apply to all ad accounts or only selected ones, and only a Business Center admin can edit it. | 2026-12-05 | F538–F540 |

### Account: Other

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Ad account | gear wheel next to the ad account name | — | Not stated | Sets the ad account a new LIVE GMV Max campaign is created in; you can switch accounts with the gear wheel. | 2026-12-05 | F450 |
| Automatic direct messages | Business Center | welcome message; keyword reply; suggested question; chat prompts | Not stated | Sets up automatic direct messages in Business Center, of four types. | 2026-12-05 | F755 |
| Inbox type | Not stated | Personal Inbox; Professional Inbox | Not stated | Switching to Personal Inbox lets you change messaging permissions to control who can DM you; you can switch back while Professional Inbox access remains. | 2026-12-05 | F661, F662 |
| Industry `industry_id` | /bc/advertiser/create/ | — | Not stated | Replaces the legacy industry field from February 1, 2027 for ad account creation and ad account info; current industries come from /bc/industry/get/. | 2026-12-17 | F887 |
| Join the Beta Tester Program toggle | Tools, then Account setup under Settings, then the Basic information tab | — | Not stated | Switching the toggle on means you accept the Beta Tester Program Terms, but does not guarantee you will be added to a beta test. | 2026-12-05 | F552–F554 |
| Language | Three dots next to your username, then Language | — | Not stated | Sets the language setting for the account. | 2026-12-05 | F436 |
| Negative keywords match type | Not stated | broad match | broad match | Sets the match type applied to account-level negative keywords; broad match is the default. | 2026-12-05 | F631 |
| Only show as ads | Not stated | Only show as ads; Show on TikTok profile and as ads | Not stated | Sets how Spark Ads from linked accounts are shown; members given Only show as ads cannot turn it off in Ads Manager. | 2026-12-05 | F531, F533 |
| Switch to full options | bottom left of the navigation menu | — | Not stated | Switching to full options leaves the guided new-advertiser recommendations. | 2026-12-05 | F464 |
| Time zone | Tools, then Account setup | — | Not stated | Sets the account time zone; selected campaign times are converted automatically to the Business Center account time zone. | 2026-12-05 | F856, F857 |

## Campaign level


### Campaign: Budget and bidding

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Automatic budget increase `budget_auto_adjust_strategy` | Not stated | AUTO_BUDGET_INCREASE | Not stated | Raises the daily budget automatically when budget use reaches a set share; it resets daily and is allowlist-only. The figures are in the limits reference. | 2026-12-17 | F913 |
| Budget mode `budget_mode` | /campaign/create/ | BUDGET_MODE_INFINITE; BUDGET_MODE_TOTAL; BUDGET_MODE_DAY; BUDGET_MODE_DYNAMIC_DAILY_BUDGET | Not stated | Sets how the campaign budget is spent; the choices depend on whether CBO is on, and TikTok recommends dynamic daily budget over BUDGET_MODE_DAY for REACH, VIDEO_VIEWS and ENGAGEMENT with CBO. | 2026-12-17 | F903–F906 |
| Budget optimization | Not stated | campaign budget optimization; ad group budget | Not stated | Sets whether the daily budget is selected at campaign level or at ad group level. | 2026-12-05 | F645, F646 |
| Budget option | Not stated | Automatic campaign budget; Ad group budget | Not stated | Sets whether budget is allocated across ad groups automatically or set per ad group, which allows different budget and bidding settings in each ad group. | 2026-12-05 | F440, F443 |
| Budget strategy | Not stated | Campaign budget | Not stated | Choosing Campaign budget sets one budget for the whole campaign, allocated across ad groups automatically. | 2026-12-05 | F254, F349 |
| Budget type | Not stated | daily; lifetime | Not stated | Sets whether the CBO campaign budget is daily or lifetime; all ad groups in the campaign share it. | 2026-12-05 | F363 |
| Campaign budget optimization | Campaign setup | — | Not stated | On/off toggle that turns campaign budget optimization on or off during campaign setup. | 2026-12-05 | F365, F375, F376 |
| Campaign Budget Optimization `budget_optimize_on` | /campaign/create/ | true | Not stated | In /campaign/create/ the field takes only the value true, which gives an automatic campaign budget. | 2026-12-17 | F902 |
| Campaign Budget Optimization `budget_optimize_on` (Upgraded Smart+) | /smart_plus/campaign/create/ | true; false | true | true or unset gives an automatic campaign budget (CBO) with BUDGET_MODE_TOTAL or BUDGET_MODE_DYNAMIC_DAILY_BUDGET; false gives custom ad group budgets with no campaign budget or mode. | 2026-12-18 | F912, F1094 |
| Campaign budget type | Not stated | lifetime; daily | Not stated | Sets the campaign budget as lifetime or daily; once the campaign is published its budget type cannot be changed. | 2026-12-05 | F94, F582 |
| GMV Max automatic budget increase `auto_budget_enabled` (inside auto_budget) | Business API: /campaign/gmv_max/create/ and /campaign/gmv_max/update/ | true; false | false | Turns on automatic budget increase on non-promotion days: the daily budget can rise when the campaign has reached at least 90 percent of its ROI target and used at least 80 percent of its budget, and it resets each day. The create page states false as the default; the update page states none. A separate top-level auto_budget_enabled is to be deprecated and is ignored when auto_budget is also sent. | 2026-12-18 | F1160, F1161, F1162, F1183 |
| GMV Max automatic budget increase limit `increase_limit` (inside auto_budget) | Business API: /campaign/gmv_max/create/ and /campaign/gmv_max/update/ | — | 10 | Sets how many automatic budget increases are allowed per day on non-promotion days (range in the limits reference). 10 is the create page default; the update page states none. | 2026-12-18 | F1160, F1161 |
| GMV Max automatic budget increase size `budget_increase_percentage` (inside auto_budget) | Business API: /campaign/gmv_max/create/ and /campaign/gmv_max/update/ | — | 50 | Sets the percentage of each automatic budget increase on non-promotion days (range in the limits reference). 50 is the create page default; the update page states none. | 2026-12-18 | F1160, F1161 |
| GMV Max bid strategy `deep_bid_type` | Business API: /campaign/gmv_max/create/ | VO_MIN_ROAS | Not stated | Required on create; the only value is VO_MIN_ROAS (minimum ROAS, bid with an ROI target). The update request does not list it. | 2026-12-18 | F1150, F1152 |
| GMV Max custom promotion days `custom_schedule_list` | Business API: /campaign/gmv_max/create/ and /campaign/gmv_max/update/ | — | Not stated | Lists your own promotion days as start_date and end_date pairs (YYYY-MM-DD, ad account time zone): at least one pair is needed when auto_schedule_enabled is false, and the list is optional when it is true (maximum in the limits reference). | 2026-12-18 | F1155, F1156, F1157 |
| GMV Max daily budget `budget` | Business API: /campaign/gmv_max/create/ and /campaign/gmv_max/update/ | — | Not stated | Sets the daily budget of a GMV Max campaign: required on create and optional on update; the page says to take the recommended budget from /gmv_max/bid/recommend/. | 2026-12-18 | F1149, F1150 |
| GMV Max optimization goal `optimization_goal` | Business API: /campaign/gmv_max/create/ | VALUE | Not stated | Required on create; the only value is VALUE (gross revenue). | 2026-12-18 | F1152 |
| GMV Max promotion days budget increase `budget_increase_percentage` (inside promotion_days) | Business API: /campaign/gmv_max/create/ and /campaign/gmv_max/update/ | — | 50 | Sets how much the budget rises on promotion days when an automatic increase triggers; 50 means a 50 percent increase (range in the limits reference). 50 is the create page default; the update page states none. | 2026-12-18 | F1159, F1160 |
| GMV Max promotion days increase limit `increase_limit` (inside promotion_days) | Business API: /campaign/gmv_max/create/ and /campaign/gmv_max/update/ | — | 10 | Sets how many automatic budget increases are allowed per day on promotion days; 10 means up to 10 (range in the limits reference). 10 is the create page default; the update page states none. | 2026-12-18 | F1159, F1160 |
| GMV Max promotion days ROI cut `roas_bid_multiplier` | Business API: /campaign/gmv_max/create/ and /campaign/gmv_max/update/ | 90; 80; 70 | 90 | Sets the target ROI index on promotion days: 90 cuts the target ROI by 10 percent, 80 by 20 percent and 70 by 30 percent. 90 is the default the create page states; the update page lists the values without a default. | 2026-12-18 | F1158 |
| GMV Max promotion days schedule `auto_schedule_enabled` | Business API: /campaign/gmv_max/create/ and /campaign/gmv_max/update/ | true; false | Not stated | Chooses whether to use the TikTok Shop promotion days schedule; valid only when is_enabled is true, and set to true automatically when is_enabled is true. | 2026-12-18 | F1154, F1183 |
| GMV Max promotion days switch `is_enabled` (inside promotion_days) | Business API: /campaign/gmv_max/create/ and /campaign/gmv_max/update/ | true; false | false | Turns promotion days on, to optimize the campaign for higher GMV on high-intent shopping dates; sending promotion_days sets it to true automatically. false is the default the create page states; the update page states none. This is the API request default; the help pages describe promotion days as on by default in Ads Manager (see the Promotion days row). | 2026-12-18 | F1150, F1153, F1183 |
| GMV Max ROI target `roas_bid` | Business API: /campaign/gmv_max/create/ and /campaign/gmv_max/update/ | — | Not stated | Sets the ROI target: required on create only when deep_bid_type is VO_MIN_ROAS, kept to up to one decimal place (examples 3.2 and 3), with the recommended value from /gmv_max/bid/recommend/. | 2026-12-18 | F1149, F1151 |
| Realtime API bidding `rta_bid_enabled` | /campaign/create/ | true; false | false | Turns on Realtime API bidding; it can be true only for APP_PROMOTION, WEB_CONVERSIONS or PRODUCT_SALES campaigns that pass rta_id, and it is allowlist-only. | 2026-12-17 | F908 |
| ROI target | Seller Center's Shop Ads tab or Ads Manager's GMV Max tab | — | Not stated | Lowering the ROI target can help when spending is slower than expected one day after launch; keep each ROI setting at least three full days before adjusting it. | 2026-12-05 | F114, F115, F329, F331, F628 |
| Schedule budget increase | Not stated | — | Not stated | With CBO this toggle sits at campaign level; a scheduled increase adds a fixed dollar amount to the daily budget, and turning the toggle off deactivates all planned increases. | 2026-12-05 | F615, F617, F618 |
| Upgraded Smart+ budget mode `budget_mode` | /smart_plus/campaign/create/ | BUDGET_MODE_DYNAMIC_DAILY_BUDGET; BUDGET_MODE_DAY; BUDGET_MODE_TOTAL; BUDGET_MODE_INFINITE | BUDGET_MODE_DYNAMIC_DAILY_BUDGET (when budget_optimize_on is true or not specified); BUDGET_MODE_INFINITE (when budget_optimize_on is false) | With CBO on the default is dynamic daily budget; with CBO off the budget is a limit across the ad groups and the default is no limit (BUDGET_MODE_INFINITE). | 2026-12-18 | F1089 |
| Upgraded Smart+ budget strategy `budget_auto_adjust_strategy` | /smart_plus/campaign/create/ | AUTO_BUDGET_INCREASE; SCALE_BUDGET; UNSET | Not stated | AUTO_BUDGET_INCREASE is goal-based budget increase and SCALE_BUDGET is safe budget increase; both are allowlist-only. | 2026-12-18 | F1090 |

### Campaign: Campaign setup

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Advanced dedicated campaign `is_advanced_dedicated_campaign` | /campaign/create/ | — | false | Sets the advanced dedicated campaign flag, which cannot be updated once set. | 2026-12-17 | F895 |
| Advertising objective | Not stated | — | Not stated | Sets the campaign objective; web value-based optimization campaigns use Sales, and Search Ads support the Traffic, Sales, Lead Generation and App Promotion objectives. API values are in the `objective_type` row. | 2026-12-05 | F572, F587 |
| Advertising objective `objective_type` | /campaign/create/ | REACH; TRAFFIC; VIDEO_VIEWS; LEAD_GENERATION; ENGAGEMENT; APP_PROMOTION; WEB_CONVERSIONS; PRODUCT_SALES; RF_REACH | Not stated | Sets the campaign's advertising objective at campaign level; it cannot be modified after it has been set. | 2026-12-17 | F882–F884, F889 |
| App profile page state `campaign_app_profile_page_state` | /campaign/create/ | ON; OFF | OFF | Turns the app profile page state on or off; it works only for APP_PROMOTION iOS14 Dedicated Campaigns, and otherwise an error occurs. | 2026-12-17 | F896 |
| Buying type | Not stated | Auction; Reach & Frequency; Reservation | Not stated | After the Reach objective is chosen, sets whether the campaign buys by Auction or by Reach & Frequency. | 2026-12-05 | F176, F384, F434, F774, F781 |
| Campaign Forecaster | Ads Manager, during campaign or ad group creation | — | Not stated | Lets you create several versions of a Reach & Frequency campaign and compare their estimated reach, frequency and spend per day. | 2026-12-05 | F776–F778 |
| Campaign mode | Not stated | automatic mode; manual mode | automatic mode | Sets whether a Smart+ campaign runs in automatic or manual mode; additional audience settings appear only after switching to manual mode. | 2026-12-05 | F520, F521 |
| Campaign name | Not stated | — | Copy 1 of the original name | Sets the name of a duplicated campaign. | 2026-12-05 | F526 |
| Campaign objective | TTAM | Leads; Website Engagements; Shop Purchases; Product Sales; Lead generation | Not stated | Sets the campaign objective; Lead generation is chosen when creating a website lead campaign. | 2026-12-05 | F179, F395, F789 |
| Campaign type | Not stated | TikTok Pulse; Reach & Frequency; Product GMV Max; App Promotion; Sales; Lead Generation; GMV Max; App install; App retargeting; Smart+; Smart+ Campaign; Gross Revenue | GMV Max | Sets the campaign type; the named types cover View+ campaigns, affiliate cost optimization and the expanded Bulk Import and Export options. | 2026-12-05 | F16, F18, F20, F75, F372, F649, F714, F779, F794, F862 |
| Campaign type `campaign_type` | /campaign/create/ | REGULAR_CAMPAIGN; IOS14_CAMPAIGN | Not stated | Chooses a regular campaign or an iOS 14 Dedicated Campaign; IOS14_CAMPAIGN supports PRODUCT_SALES and APP_PROMOTION with APP_INSTALL. | 2026-12-17 | F891 |
| Choose your goal | GMV Max setup and Promote setup | Get sales; More product purchases | Not stated | Sets the goal the campaign is built for, such as Get sales or More product purchases. | 2026-12-05 | F629, F641 |
| Create split test | When creating a campaign in Ads Manager | — | Not stated | On/off toggle that sets up a split test when creating a campaign. | 2026-12-05 | F365, F393 |
| GMV Max | Not stated | — | on | For TikTok Shop sales campaigns, GMV Max is on by default and must be turned off to use standard campaign settings. | 2026-12-05 | F467 |
| GMV Max campaign name `campaign_name` | Business API: /campaign/gmv_max/create/ and /campaign/gmv_max/update/ | — | Not stated | Names the GMV Max campaign: required on create and optional on update. | 2026-12-18 | F1163 |
| GMV Max end time `schedule_end_time` | Business API: /campaign/gmv_max/create/ and /campaign/gmv_max/update/ | — | Not stated | Required when schedule_type is SCHEDULE_START_END and not supported when it is SCHEDULE_FROM_NOW; format YYYY-MM-DD HH:MM:SS (UTC+0), with the latest allowed time on create in the limits reference. | 2026-12-18 | F1166, F1167 |
| GMV Max schedule type `schedule_type` | Business API: /campaign/gmv_max/create/ and /campaign/gmv_max/update/ | SCHEDULE_FROM_NOW; SCHEDULE_START_END | Not stated | Required on create. SCHEDULE_FROM_NOW runs the campaign continuously after the scheduled start time; SCHEDULE_START_END runs it between the start and end time. | 2026-12-18 | F1150, F1164 |
| GMV Max start time `schedule_start_time` | Business API: /campaign/gmv_max/create/ | — | Not stated | Required on create; format YYYY-MM-DD HH:MM:SS (UTC+0), with the earliest and latest allowed times in the limits reference. The update request does not list it. | 2026-12-18 | F1150, F1165 |
| iOS 14 dedicated campaign | Not stated | iOS App | Not stated | Toggle on for iOS VBO app campaigns; do not turn it on for Product sales app retargeting, even when targeting iOS traffic. | 2026-12-05 | F577, F580 |
| Manual Mode | Campaign level | — | Not stated | Switches budget, placement, targeting, catalog and creative to manual settings; the manual-settings switch is available for Lead Generation and App Promotion campaigns and for select Sales campaigns. | 2026-12-05 | F663, F664 |
| Objective | Not stated | Reach; Sales; Traffic; Video View; App Promotion; Lead Generation | Not stated | Sets the campaign objective in Ads Manager; some features depend on it. The API values are in the `objective_type` row. | 2026-12-05 | F16, F18, F177, F260, F344, F462, F465, F466, F468, F476, F644, F743, F744, F773 |
| `objective_type` | Not stated | APP_PROMOTION; WEB_CONVERSIONS; REACH; BRAND_CONSIDERATION; TRAFFIC; VIDEO_VIEWS; PRODUCT_SALES; ENGAGEMENT; LEAD_GENERATION; RF_REACH; TOPVIEW_REACH | Not stated | Sets the campaign objective; BRAND_CONSIDERATION and TOPVIEW_REACH cannot be created through the API. | 2026-12-17 | F1019–F1021 |
| Operation status `operation_status` | /campaign/create/ | ENABLE; DISABLE | ENABLE | Sets whether the campaign is enabled or disabled when created; Reach & Frequency campaigns must use ENABLE or leave it out. | 2026-12-17 | F907 |
| Product source | Not stated | TikTok Shop | Not stated | Sets the TikTok Shop used as the product source for Gross Revenue campaigns or Product Shopping Ads. | 2026-12-05 | F794, F812 |
| Promotion target | Not stated | connected product; your website | Not stated | Sets what the campaign promotes: a connected product or your website. | 2026-12-05 | F459 |
| Reach & Frequency campaign type `rf_campaign_type` | /campaign/create/ | STANDARD; PULSE | Not stated | Chooses STANDARD for Reach & Frequency or PULSE for TikTok Pulse; it applies only to RF_REACH, is allowlist-only and cannot be updated after creation. | 2026-12-17 | F897 |
| Reach objective buying type | Campaign, Reach objective | Reach & Frequency; Auction | Not stated | Chooses fixed-CPM reservation or auction buying; Reach & Frequency may not be available to every account. | 2026-12-17 | F11 |
| `rf_campaign_type` | Not stated | PULSE; STANDARD | Not stated | Sets the Reach and Frequency campaign type; PULSE creates a TikTok Pulse campaign when objective_type is RF_REACH. | 2026-12-17 | F1022 |
| Sales destination | Not stated | App; Website | Not stated | Sets where the campaign sends people; with Website you can select a pixel and optimization events, or use Click optimization. | 2026-12-05 | F477, F500, F501 |
| Sales destination `sales_destination` | Not stated | TIKTOK_SHOP; WEBSITE; APP; WEB_AND_APP | Not stated | Sets where a Sales campaign sends people; APP needs a product catalog and WEB_AND_APP is allowlist-only. | 2026-12-17 | F893 |
| Search Ads Campaign `is_search_campaign` | /campaign/create/ | true; false | Not stated | Set to true, creates a Search Ads Campaign; this is allowlist-only and cannot be updated once set. | 2026-12-17 | F894 |
| Setup Mode | Not stated | GMV Max Pro | Not stated | Sets the setup mode for a GMV Max campaign; GMV Max Pro is one choice. | 2026-12-05 | F21 |
| Shop Ads type | Ads Manager | Product Shopping Ads | Not stated | Sets the Shop Ads type; Product Shopping Ads is chosen in Ads Manager. | 2026-12-05 | F498 |
| Shopping Assistant | campaign level | — | Not stated | Toggling it off at campaign level opts the campaign out; the setting applies to new campaigns, including copied ones. | 2026-12-05 | F235, F236 |
| `shopping_ads_type` | /campaign/gmv_max/create/ | PRODUCT; LIVE | Not stated | Sets the GMV Max campaign type: PRODUCT for Product GMV Max, which chooses products, creatives and placements automatically, or LIVE for LIVE GMV Max, which optimizes live room traffic for gross revenue. | 2026-12-17 | F1011–F1013 |
| Smart+ sales destination | Bulk Import and Export | Website; App; Website + App | Not stated | Sets the destination for Smart+ sales campaigns in Bulk Import and Export. | 2026-12-05 | F73 |
| Special ad categories | special ad categories section | Credit | Not stated | For automotive promotions that require credit, choose Credit; targeting options may be limited when a special ad category applies. | 2026-12-05 | F502, F596, F597 |
| Special ad category `special_industries` | /campaign/create/ | HOUSING; EMPLOYMENT; CREDIT | Not stated | Sets a special ad category; it can be removed from an existing campaign but cannot be changed or newly enabled on one. | 2026-12-17 | F900, F901 |
| Special Ad Category Toggle | Not stated | housing; employment; credit | Not stated | Self-declares housing, employment or credit ads and automatically removes restricted targeting options for them. | 2026-12-05 | F422, F423 |
| Split test | Not stated | Custom | Not stated | The Custom option lets a split test compare a combination of variables at campaign level. | 2026-12-05 | F821 |
| `virtual_objective_type` | /campaign/create/ | SALES | Not stated | Creates a campaign with the Sales objective, which combines Website Conversions and Product Sales; sales_destination is then required. | 2026-12-17 | F885, F892, F893 |
| Upgraded Smart+ objective `objective_type` | /smart_plus/campaign/create/ | APP_PROMOTION; WEB_CONVERSIONS; LEAD_GENERATION | Not stated | Chooses the objective of an Upgraded Smart+ campaign (app, web or lead). | 2026-12-18 | F1083 |
| Upgraded Smart+ app promotion type `app_promotion_type` | /smart_plus/campaign/create/ | APP_INSTALL; APP_RETARGETING; MINIS | Not stated | Required for an APP_PROMOTION campaign; MINIS promotes a TikTok Mini, Series or mini game. | 2026-12-18 | F1083 |
| Upgraded Smart+ sales destination `sales_destination` | /smart_plus/campaign/create/ | WEBSITE; APP; WEB_AND_APP | Not stated | Required for WEB_CONVERSIONS; sets where sales are driven, and cannot be updated once set. | 2026-12-18 | F1083 |
| Upgraded Smart+ operation status `operation_status` | /smart_plus/campaign/create/ | ENABLE; DISABLE | ENABLE | Sets whether the campaign is on when created; a disabled campaign does not use up campaign quota. | 2026-12-18 | F1084 |
| Upgraded Smart+ Search Ads Campaign `is_search_campaign` | /smart_plus/campaign/create/ | true; false | false | Creates a Search Ads Campaign; it is allowlist-only and cannot be updated once set. | 2026-12-18 | F1085 |
| Upgraded Smart+ campaign type `campaign_type` | /smart_plus/campaign/create/ | REGULAR_CAMPAIGN; IOS14_CAMPAIGN | REGULAR_CAMPAIGN | Chooses a regular campaign or an iOS 14 Dedicated Campaign. | 2026-12-18 | F1086 |
| Promotion campaign settings `is_promotional_campaign` | /smart_plus/campaign/create/ | true; false | false | Turns on promotion campaign settings for new releases, events and time-bound offers; some uses are allowlist-only. | 2026-12-18 | F1087 |
| Gaming advertiser compliance agreement `gaming_ad_compliance_agreement` | /smart_plus/campaign/create/ | ON; OFF | OFF | Agrees to the Compliance Assurance Policy for Gaming Advertisers; it is allowlist-only. | 2026-12-18 | F1088 |
| Upgraded Smart+ app profile page state `campaign_app_profile_page_state` | /smart_plus/campaign/create/ | ON; OFF | OFF (valid only for an App Promotion iOS Dedicated Campaign without a catalog) | Turns the app profile page on or off for delivery; ON needs the page_id of an App Profile Page. | 2026-12-18 | F1088 |

### Campaign: Catalog and commerce

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Catalog campaign toggle | Product Source | — | Not stated | On runs catalog ads at campaign level; off runs them at ad group level. It starts at the last choice made, and is off if never used. | 2026-12-05 | F556, F584, F593, F594 |
| Catalog enabled `catalog_enabled` | /campaign/create/ | true; false | false | Set to true automatically for PRODUCT_SALES with a CATALOG source; it cannot be updated once set. | 2026-12-17 | F899 |
| GMV Max chosen products `item_group_ids` | Business API: /campaign/gmv_max/create/ and /campaign/gmv_max/update/ | — | Not stated | Product SPU IDs for CUSTOMIZED_PRODUCTS (maximum in the limits reference); get them from /store/product/get/ with ad_creation_eligible set to GMV_MAX, picking status AVAILABLE and gmv_max_ads_status UNOCCUPIED. | 2026-12-18 | F1171, F1172 |
| GMV Max Coupon | when creating or editing a GMV Max campaign | — | Not stated | Merchants who enable GMV Max Coupon can get TikTok-funded coupon subsidies of up to a set share of their own coupon cost (see the limits reference). | 2026-12-05 | F116, F117 |
| GMV Max Coupon cost rate | Not stated | — | defaults to 3% | Sets the cost rate for GMV Max Coupon. | 2026-12-05 | F118 |
| GMV Max shop Business Center `store_authorized_bc_id` | Business API: /campaign/gmv_max/create/ | — | Not stated | Required on create: the ID of the Business Center that is authorized to access the TikTok Shop (store_id). | 2026-12-18 | F1168, F1170 |
| GMV Max TikTok Shop `store_id` | Business API: /campaign/gmv_max/create/ | — | Not stated | Sets the TikTok Shop the campaign promotes; take a shop from /gmv_max/store/list/ where is_gmv_max_available is true. | 2026-12-18 | F1168, F1169 |
| Product source `campaign_product_source` | /campaign/create/ | CATALOG; STORE | Not stated | Required for PRODUCT_SALES; sets whether products come from a catalog or from the store (TikTok Shop or Showcase). | 2026-12-17 | F898 |
| `product_specific_type` | /campaign/gmv_max/create/ | ALL; CUSTOMIZED_PRODUCTS | Not stated | Sets whether a Product GMV Max campaign promotes all products or customized products; CUSTOMIZED_PRODUCTS uses item_group_ids. | 2026-12-17 | F1013 |
| Registration method | Not stated | Online registration; Upload file | Not stated | Online registration adds products one at a time, each with its own discount; Upload file registers products and campaign details using a template. | 2026-12-05 | F698, F699 |
| Catalog type `catalog_type` (Upgraded Smart+) | /smart_plus/campaign/create/ | ECOMMERCE; TRAVEL_ENTERTAINMENT; MINI_SERIES; GENERIC; ONLINE_TO_OFFLINE | Not stated | Needed when catalog_enabled is true; the values allowed depend on the objective, and some catalog ad types are allowlist-only. | 2026-12-18 | F1091 |
| Customer Lifecycle Strategy `customer_lifecycle_strategy` | /smart_plus/campaign/create/ | ALL_AUDIENCE; ACQUIRE_NEW_CUSTOMERS | Not stated | Sets whether conversions come from all audiences or from new customers; it is allowlist-only and cannot be updated once set. | 2026-12-18 | F1092 |

### Campaign: Measurement and events

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| App signal strategy | Not stated | MMP; eAPI | Not stated | An app signal strategy must be chosen before creating Smart+ Catalog App campaigns. | 2026-12-05 | F505 |
| Attribution window (SKAN 4.0 app campaign) | Not stated | 0-2 days | Not stated | Sets the attribution window; automated rules fall back to 0-2 days only if none was chosen and never change a window chosen manually. | 2026-12-05 | F52–F55 |
| iOS 14 postback window `postback_window_mode` | /campaign/create/ | POSTBACK_WINDOW_MODE1; POSTBACK_WINDOW_MODE2; POSTBACK_WINDOW_MODE3 | POSTBACK_WINDOW_MODE1 (when not passed, for an iOS 14 campaign created as DISABLE with SKAN 4.0 enabled) | Sets the postback window for IOS14_CAMPAIGN campaigns created as DISABLE (MODE1 first postback, MODE2 3-7 days, MODE3 8-35 days); when it is not passed for an app with SKAN 4.0 enabled it defaults to MODE1; it cannot be updated once set. | 2026-12-18 | F909, F1095 |
| Upgraded Smart+ Realtime API bidding `rta_bid_enabled` and `rta_product_selection_enabled` | /smart_plus/campaign/create/ | true; false | false | Turns on RTA bidding or RTA product selection; both are limited to set objectives and need an rta_id. | 2026-12-18 | F1093 |

### Campaign: Other

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| App promotion type `app_promotion_type` | /campaign/create/ | APP_INSTALL; APP_RETARGETING; APP_PREREGISTRATION | Not stated | Required for APP_PROMOTION campaigns to choose install, retargeting or pre-registration; app pre-registration is allowlist-only. | 2026-12-17 | F890 |
| Bulk Edit fields | Not stated | Ad Status; Name; Budget; Negative Keywords; PO Number | Not stated | Sets which campaign fields can be changed in bulk with Bulk Edit. | 2026-12-05 | F71 |
| `identity_list` | Business API: /campaign/gmv_max/create/ | — | Not stated | Sets the identity or identities the GMV Max campaign runs under: exactly one for LIVE GMV Max, several for automatic creative selection in Product GMV Max (counts are in the limits reference). On create it is required for LIVE and optional for Product GMV Max with AUTO_SELECTION; with no identities, product images are used as the creatives, and each entry needs identity_id and identity_type. | 2026-12-18 | F1012, F1016, F1180, F1181 |
| Romania OTC Interaction Toggle | campaign settings | user comments; video sharing; display of favorite counts; display of like counts | Not stated | Disables user comments, video sharing, and favorite and like counts on Romania OTC ads; advertisers must apply for allowlisting first. | 2026-12-05 | F135–F137 |

## Ad group level


### Ad group: App promotion

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| App attribution source `app_attribution_source` and app data source `app_data_source` | /smart_plus/adgroup/create/ | — | Not stated | From December 7, 2026, must be set explicitly for Upgraded Smart+ App Install and App Retargeting ad groups with apps eligible for Attribution Source Optimization. | 2026-12-17 | F888 |
| iOS 14 or later Dedicated Campaign toggle | Campaign setup | App Profile Page | Not stated | Turns on the iOS 14 or later dedicated campaign; the App Profile Page option appears under this toggle. | 2026-12-05 | F353, F437 |
| iOS dedicated campaign | ad group level | — | Not stated | Must be enabled at ad group level for all app campaigns to reach iOS 14.0 or later users. | 2026-12-05 | F352 |
| Operating systems `operating_systems` | /adgroup/create/ | ANDROID; IOS | Not stated | Sets the one operating system targeted; it is required for APP_PROMOTION and for TRAFFIC with promotion_type APP_IOS or APP_ANDROID. | 2026-12-17 | F976 |
| Optimization | Not stated | Mobile App Install; App Event Optimization; Value-Based Optimization | Not stated | At ad group level, a Playable campaign can use one of these three optimization options. | 2026-12-05 | F490 |
| Optimization options for App Installs | Not stated | Click; Install; In-app event (AEO); Value | Not stated | Sets the optimization option for App Installs ad groups. | 2026-12-05 | F880 |
| Optimization options for App Retargeting | Not stated | In-app event (AEO); Value | Not stated | Sets the optimization option for App Retargeting ad groups. | 2026-12-05 | F881 |
| `optimization_event` | Not stated | ACTIVE_PAY; ACTIVE; ACTIVE_REGISTER; IN_APP_ORDER; IN_APP_CART; IN_APP_DETAIL_UV; UPDATE_LEVEL; SALES_LEAD; LAUNCH_APP; LOAN_APPLY; LOAN_CREDIT; LOAN_COMPLETION; CREATE_GAMEROLE; LOGIN; SUBSCRIBE; START_TRIAL | Not stated | Sets the app event the ad group optimizes for; each value maps to a matching Events API app event name. | 2026-12-17 | F1074, F1075 |

### Ad group: Audiences and data

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| App Retargeting `audience_type` | Not stated | CUSTOM_AUDIENCE; EXCLUDE_INTERACT_USERS; INCLUDE_INTERACT_USERS; INCLUDE_SPECIFIC_EVENTS; EXCLUDE_SPECIFIC_EVENTS; NEW_CUSTOM_AUDIENCE | Not stated | Sets the App Retargeting audience type used by the ad group. | 2026-12-17 | F1023 |
| Custom audience for app promotion retargeting | Content exclusions tab | Customer File; App Activity | Not stated | For app promotion retargeting, select a Customer File or App Activity custom audience. | 2026-12-05 | F581 |
| Shortcut audiences | campaign drop-down | included; excluded | Not stated | Adds a pre-created shortcut audience as an inclusion or exclusion, saved in Audience Manager for future campaigns. | 2026-12-05 | F86–F88 |

### Ad group: Budget and bidding

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| App | Ad group settings, Optimization and bidding | — | Not stated | Sets which app the ad group is chosen for. | 2026-12-05 | F624 |
| Attribution window (LIVE Shopping Ads) | Bidding & optimization section | — | 7-day click and 1-day view | Sets the attribution window for the Lead goal, which can be adjusted. | 2026-12-05 | F29, F219, F224, F508 |
| Bid Protection type | Not stated | Full Lifecycle Bid Protection; Learning Phase version | Full Lifecycle Bid Protection | Sets which bid protection version applies; the Learning Phase version is used only for bidding strategies that Full Lifecycle Bid Protection does not support. | 2026-12-05 | F194 |
| Bid strategy (Video Shopping Ads) | Bid control | highest gross revenue; cost cap; Highest Value; Minimum ROAS bid; Cost Cap; Maximum Delivery; Hybrid Bidding; Target ROAS; Target Cost per Result | Highest Value | Sets how the ad group bids; Cost Cap is chosen when controlling daily cost per result matters most. | 2026-12-05 | F374, F576, F766, F788, F806, F826 |
| Bid type `bid_type` | Not stated | BID_TYPE_CUSTOM; BID_TYPE_NO_BID | Not stated | BID_TYPE_CUSTOM is Cost Cap (or bid_price for CLICK) and BID_TYPE_NO_BID is Maximum Delivery; BID_TYPE_CUSTOM is allowed only with daily budget mode. | 2026-12-17 | F916, F918 |
| Bidding currency | TikTok for Business Platform | US Dollars | US Dollars | Bids are ranked in US Dollars; non-US Dollar billing currency for overseas ads is converted automatically at the real-time exchange rate. | 2026-12-05 | F268, F269 |
| Bidding method (CPP with App promotion) | Not stated | Lowest Cost; Cost Cap; Highest Value; oCPM; Highest Gross Revenue; Maximum Delivery | oCPM | oCPM is the default for the Conversions and App install objectives; Highest Gross Revenue or Maximum Delivery maximizes sales automatically at the set budget. | 2026-12-05 | F138, F345, F351 |
| Bidding strategy (App Profile Page and new ad group) | Bidding and Optimization | Maximum Results; Target Cost per Result | Not stated | For App Profile Pages the allowed strategies are Maximum Results or Target Cost per Result; for a new ad group, Target Cost per Result takes a target CPA in the bid field. | 2026-12-05 | F291, F425 |
| Bidding strategy (Smart+ campaigns) | Bidding and Optimization | Lowest Cost; Cost Cap | Not stated | Smart+ campaigns with daily budgets support Lowest Cost and Cost Cap; with lifetime budgets only Lowest Cost is supported. | 2026-12-05 | F522, F523 |
| `bid_display_mode` | /adgroup/create/ | CPV; CPMV | Not stated | Sets the bid display mode; it must be CPV when the objective is video views. | 2026-12-17 | F998 |
| `bid_price` | /adgroup/create/ | — | Not stated | Sets the bid amount; required when bid_type is BID_TYPE_CUSTOM and billing_event is CPC, CPM or CPV. | 2026-12-17 | F991 |
| `bid_type` | /adgroup/create/ | BID_TYPE_CUSTOM; BID_TYPE_NO_BID | Not stated | Sets the bidding strategy: BID_TYPE_CUSTOM is manual bidding called Cost Cap in Ads Manager; BID_TYPE_NO_BID disables bid control to spend the budget fully, called Maximum Delivery in Ads Manager. | 2026-12-17 | F990, F1024, F1025 |
| Billing event `billing_event` | Not stated | CPC; OCPM | Not stated | Sets CPC for the CLICK goal and OCPM for the CONVERT, TRAFFIC_LANDING_PAGE_VIEW and VALUE goals. | 2026-12-17 | F919 |
| `billing_event` | /adgroup/create/ | CPC; CPM; CPV; OCPM; GD; OCPC | Not stated | Sets the billing event; each optimization_goal needs a matching billing_event set at the same time. | 2026-12-17 | F987, F1026 |
| Budget type | Not stated | daily | Not stated | Creative Boost supports only the daily budget type. | 2026-12-05 | F630 |
| `budget_mode` | Not stated | BUDGET_MODE_DAY; BUDGET_MODE_DYNAMIC_DAILY_BUDGET; BUDGET_MODE_TOTAL; BUDGET_MODE_INFINITE | Not stated | Sets the budget mode of the ad group; budget_mode and budget are ignored when Campaign Budget Optimization is on. | 2026-12-17 | F982, F1027 |
| Commission rates | Not stated | — | on | For official account holders, commission rates are turned on by default in LIVE GMV Max campaigns. | 2026-12-05 | F451 |
| `conversion_bid_price` | /adgroup/create/ | — | Not stated | Sets the conversion bid amount; required when bid_type is BID_TYPE_CUSTOM and billing_event is OCPM. | 2026-12-17 | F991 |
| CRM-signal optimization coverage | Not stated | — | all events from Stage 2 onward | Sets which deep-funnel stages CRM-signal optimization covers. | 2026-12-05 | F181 |
| Daily budget | Budget section | — | Not stated | GMV Max campaigns need a daily budget, which can be the recommended budget or one the advertiser chooses. | 2026-12-05 | F454, F493 |
| Deep bid type `deep_bid_type` | Not stated | VO_HIGHEST_VALUE; VO_MIN_ROAS | Not stated | For the VALUE goal, sets value optimization to highest value or to minimum ROAS with roas_bid, and bid_type must then be BID_TYPE_NO_BID. | 2026-12-17 | F917 |
| `deep_bid_type` | /adgroup/create/ | DEFAULT; MIN; PACING; AEO; VO_MIN_ROAS; VO_HIGHEST_VALUE | Not stated | Sets the deep event bidding strategy; the VO values apply only to Value Optimization, and it is required with the VALUE goal under CBO or when secondary_optimization_event is set. | 2026-12-17 | F992, F1028, F1029 |
| Delivery type | Not stated | Standard Ad Delivery; Accelerated Ad Delivery | Not stated | Sets how fast the budget is spent; accelerated delivery spends the budget faster without increasing the total budget consumed, and with campaign budget optimization the delivery type stays Standard. | 2026-12-05 | F364, F767, F827 |
| Dynamic Daily Budget | Not stated | — | Not stated | Lets daily spend rise above the daily budget on days with better delivery opportunities; available at campaign and ad group level when no campaign budget, or a lifetime or daily campaign budget, is chosen. The rise cap is in the limits reference. | 2026-12-05 | F99, F582 |
| Focused view | Not stated | 6s; 15s; 15s with the video completion rate toggle | Not stated | Sets the focused view option by creative length: 6s for 1-6 second creatives, 15s for 7-15 second creatives, and the 15s option with the toggle for 16-60 second creatives. | 2026-12-05 | F871–F873, F876, F878 |
| Goal-based budget increase | Campaign (with CBO on) or ad group (CBO off) | — | on by default | When both conditions are met, the daily budget automatically rises by a set share of the original budget (see the limits reference). Default state varies: on for new and copied CBO campaigns, off for existing ones. | 2026-12-05 | F187–F193 |
| Google Analytics optimization | At ad group level | — | Not stated | Supports Website campaigns with lowest cost, maximum delivery or highest volume bidding; App and Website and app campaigns are not supported. | 2026-12-05 | F119–F123 |
| Hybrid Bidding | Not stated | — | Not stated | Supports Sales, App Promotion, Lead Generation and Traffic on TikTok and TikTok Ad Network; it does not support TikTok Ad Network with the upgraded Smart+ experience, TikTok Shop or Value Based Optimization. | 2026-12-05 | F719–F721 |
| Increase budget by | Not stated | — | Not stated | Sets the maximum extra daily budget the system can use; extra budget is used only when performance supports scaling within the target cost per result. | 2026-12-05 | F642, F643 |
| Keyword bid type `keyword_bid_type` | Not stated | FOLLOW_ADGROUP; CUSTOM | FOLLOW_ADGROUP | Sets whether keyword bids follow the ad group bid or use a custom bid; CUSTOM works only for TRAFFIC search campaigns with BID_TYPE_CUSTOM. | 2026-12-17 | F966 |
| Keyword bid type `keyword_bid_type` | /adgroup/create/ | FOLLOW_ADGROUP; CUSTOM | FOLLOW_ADGROUP | FOLLOW_ADGROUP uses the ad group bid_price as the keyword bid; CUSTOM uses keyword_bid. | 2026-12-17 | F1004 |
| Minimum budget control | ad group level | — | Not stated | For Lowest Cost with a daily budget, an optional minimum budget control can be set at ad group level. | 2026-12-05 | F525 |
| Optimization goal | Bidding and optimization | 6s view-through rate (View+); Mobile App Install (MAI); App Event Optimization (AEO); Value-Based Optimization (VBO); Install; In-app event; Leads; Deep Funnel Optimization; Conversion; Gross revenue; Form submission; 6-second video views; Landing page view; Follow; Value; Net Sales; clicks; landing page views; conversion; Engaged session; Conversations; Clicks; Landing Page View; Click; Conversion Value; Gross Revenue; View+ | Clicks | Sets the goal the ad group optimizes delivery for, such as Landing Page View for Traffic campaigns, Gross Revenue, or View+, which adds 6-second viewthrough rates as a secondary goal. | 2026-12-05 | F17, F223, F290, F326, F381, F452, F460–F463, F465, F468, F575, F585, F586, F588, F620, F627, F647, F651, F653, F654, F739, F749, F788, F795, F802 |
| Optimization goal `optimization_goal` | /smart_plus/adgroup/create/ | CLICK; CONVERT; TRAFFIC_LANDING_PAGE_VIEW; VALUE | Not stated | Sets the goal of an Upgraded Smart+ web ad group; pixel_id is required for CONVERT and VALUE and unsupported for CLICK and TRAFFIC_LANDING_PAGE_VIEW. | 2026-12-17 | F914 |
| Optimization location `promotion_type` | /adgroup/create/ | WEBSITE_OR_DISPLAY; WEBSITE; APP_IOS; APP_ANDROID; LEAD_GEN_CLICK_TO_TT_DIRECT_MESSAGE; MINI_APP; MINI_GAME; GAME; LEAD_GENERATION; LEAD_GEN_CLICK_TO_SOCIAL_MEDIA_APP_MESSAGE; LEAD_GEN_CLICK_TO_CALL; TIKTOK_SHOP; VIDEO_SHOPPING; LIVE_SHOPPING; PSA_PRODUCT | Not stated | Sets the optimization location; it must be set unless the objective is REACH, VIDEO_VIEWS or ENGAGEMENT, and an ENGAGEMENT campaign allows only WEBSITE_OR_DISPLAY. | 2026-12-17 | F911, F942, F953, F976, F1032, F1035 |
| Optimization objective | Target and budget section | Ad + Affiliate ROI | Not stated | Sets the optimization objective for a GMV Max campaign used with affiliate cost optimization. | 2026-12-05 | F20, F22 |
| Optimization Start Stage | TTEM | Stage 3; Stage 4 | Not stated | Sets the stage from which the campaign optimizes toward deep-funnel events. | 2026-12-05 | F180 |
| `optimization_goal` | /adgroup/create/ | CLICK; CONVERT; INSTALL; IN_APP_EVENT; SHOW; REACH; LEAD_GENERATION; LEADS; WEBSITE_ENGAGEMENT; CONVERSATION; FOLLOWERS; PAGE_VISIT; VALUE; AUTOMATIC_VALUE_OPTIMIZATION; ENGAGED_VIEW; ENGAGED_VIEW_FIFTEEN; TRAFFIC_LANDING_PAGE_VIEW; DESTINATION_VISIT; PREFERRED_LEAD | Not stated | Sets the event the ad group optimizes for; each goal needs a matching billing_event, and ENGAGED_VIEW cannot be changed after ad group creation. | 2026-12-17 | F987, F1030–F1033 |
| Optimize video completion | Goal dropdown | — | Not stated | When used, billing occurs at full completion or a positive interaction within the first 15 seconds; optimizing for full completions may make cost per focused view slightly higher. | 2026-12-05 | F874, F875, F877 |
| Page visits optimization target | Not stated | Profile; Hashtag; Playlist; Music; Branded Effect; Instant Pages | Not stated | Sets which page types the page visits optimization can target. | 2026-12-05 | F370 |
| Promotion days | Not stated | — | toggled on by default | Promotion days increase budgets, come with a default calendar of shopping festivals, and let you customize dates and ROI targets. This is the Ads Manager screen behaviour on the help pages; the API request field is_enabled is a separate default (false on the create page, see the GMV Max promotion days switch row). | 2026-12-05 | F148, F165, F166 |
| Reach & Frequency purchasing basis | Ad group, reservation and purchase | Reserve using Fixed Budget; Reserve using Fixed Impressions; Reserve using Fixed Reach or Fixed Reach Percentage | Not stated | Chooses which value you fix; the page predicts the other metrics from it. | 2026-12-17 | F12 |
| `rf_purchased_type` | Not stated | FIXED_SHOW; FIXED_REACH | Not stated | Sets the Reach and Frequency buy type: fixed impressions or a fixed number of users. | 2026-12-17 | F1036 |
| `roas_bid` | /adgroup/create/ | — | Not stated | Sets the target ROAS; required for VO_MIN_ROAS. | 2026-12-17 | F993, F1012, F1015 |
| ROI target | Not stated | recommended target | Not stated | GMV Max campaigns need an ROI target, either the recommended target or the advertiser's own. | 2026-12-05 | F453, F455, F495 |
| Schedule budget increase | Not stated | — | Not stated | Without CBO this toggle sits at ad group level; a scheduled increase adds a fixed dollar amount to the daily budget, and turning the toggle off deactivates all planned increases. | 2026-12-05 | F615–F617 |
| Scheduled budget | Pencil icon next to its notification | — | Not stated | A scheduled budget is edited by clicking the pencil icon next to its notification. | 2026-12-05 | F787 |
| Select value | Not stated | Purchase value; Ad revenue value | Not stated | Chooses the value used for VBO: Purchase value or Ad revenue value. | 2026-12-05 | F578 |
| Target Cost per Result | Not stated | — | Not stated | Controls the bid for AEO conversions and helps keep costs close to the target; not yet available for App Profile Page on iOS dedicated campaigns. | 2026-12-05 | F307–F309 |
| Target CPA | Not stated | — | Not stated | Target CPA is filled automatically for brand objectives and can be set manually for performance objectives; turn on Set target CPA only if KPI performance is a hard requirement. | 2026-12-05 | F347, F350 |
| Target CPC | TikTok Ads Manager Desktop | — | Not stated | Target CPC is not available in the Seller Center app and must be set in TikTok Ads Manager Desktop. | 2026-12-05 | F496 |
| Target ROAS | Not stated | Day 0 ROAS; Day 7 ROAS | Not stated | With Target ROAS, you choose Day 0 ROAS or Day 7 ROAS and enter the ROAS bid value to achieve. | 2026-12-05 | F579 |
| Target ROAS optimization | Not stated | Day 0 ROAS; Day 7 ROAS | Not stated | Sets whether Target ROAS optimizes for Day 0 ROAS or Day 7 ROAS. | 2026-12-05 | F222 |
| `vbo_window` | /adgroup/create/ | SEVEN_DAYS; ZERO_DAY | SEVEN_DAYS | Sets the value-based optimization window for in-app ads: the first seven days or the current day. | 2026-12-17 | F994, F999 |
| Upgraded Smart+ bidding strategy `bid_type` and `deep_bid_type` | /smart_plus/adgroup/create/ | BID_TYPE_NO_BID; BID_TYPE_CUSTOM; DEFAULT; AEO; VO_MIN_ROAS; VO_HIGHEST_VALUE | Not stated | BID_TYPE_NO_BID is Maximum Delivery and BID_TYPE_CUSTOM is Cost Cap (or Target CPA); deep_bid_type sets the in-app event strategy. | 2026-12-18 | F1117 |
| Upgraded Smart+ optimization goal `optimization_goal` | /smart_plus/adgroup/create/ | CLICK; INSTALL; IN_APP_EVENT; VALUE; CONVERT; TRAFFIC_LANDING_PAGE_VIEW; CONVERSATION; LEAD_GENERATION; LEADS; WEBSITE_ENGAGEMENT | Not stated | Sets the result to drive; billing_event is CPC when the goal is CLICK and OCPM otherwise. | 2026-12-18 | F1118 |

### Ad group: Campaign setup

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Ad destination | Ad group level | — | Not stated | For Facebook Messenger, WhatsApp and Zalo the ad destination is filled in automatically and can be edited at the ad group level. | 2026-12-05 | F652 |
| Destination | Not stated | Other messaging apps | Not stated | Other messaging apps sends potential customers to external apps such as WhatsApp or Messenger; it is available only to select customers and regions. | 2026-12-05 | F638, F640 |
| iOS 14 Dedicated Campaign | Ad group level | — | Not stated | Turning on this toggle at ad group level makes the campaign an iOS 14 dedicated campaign, when a supported Advertising Objective is selected at campaign level. | 2026-12-05 | F738 |
| Upgraded Smart+ ad group status `operation_status` | /smart_plus/adgroup/create/ | ENABLE; DISABLE | ENABLE | Sets whether the ad group is on when created. | 2026-12-18 | F1107 |
| Gaming advertiser compliance agreement (ad group) | /smart_plus/adgroup/create/ | ON; OFF | OFF | Agrees to the Compliance Assurance Policy for Gaming Advertisers; it is allowlist-only. | 2026-12-18 | F1108 |
| Promotion type `promotion_type` (Upgraded Smart+) | /smart_plus/adgroup/create/ | APP_ANDROID; APP_IOS; WEBSITE; MINI_APP; MINI_GAME; NATIVE_SERIES; LEAD_GENERATION; LEAD_GEN_CLICK_TO_TT_DIRECT_MESSAGE; LEAD_GEN_CLICK_TO_SOCIAL_MEDIA_APP_MESSAGE; LEAD_GEN_CLICK_TO_CALL; LEAD_GENERATION_MULTI_DESTINATION | Not stated | Sets where you promote; the allowed values depend on the campaign objective. | 2026-12-18 | F1109 |
| Lead optimization location `promotion_target_type` | /smart_plus/adgroup/create/ | INSTANT_PAGE; EXTERNAL_WEBSITE | Not stated | For Lead Generation, INSTANT_PAGE is an Instant Form and EXTERNAL_WEBSITE is a Website Form; the lead optimization_event takes ON_WEB_REGISTER, CONSULT, FORM or ON_WEB_SUBSCRIBE. | 2026-12-18 | F1110 |

### Ad group: Catalog and commerce

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| All products | ad group level | — | Not stated | Automatically includes all shop products in a Video Shopping Ad. | 2026-12-05 | F213, F214 |
| Catalog (manual Amazon catalog ads) | Not stated | Buy with Prime; Multi-Channel Fulfillment | Not stated | Choose the Buy with Prime or Multi-Channel Fulfillment catalog as the product source for manual Amazon catalog ads. | 2026-12-05 | F622 |
| Product set | Not stated | all catalog products; a product set | Not stated | Chooses all catalog products or a product set for the ads. | 2026-12-05 | F557, F595 |
| Product source `product_source` | /adgroup/create/ | UNSET; CATALOG; STORE; SHOWCASE | Not stated | A CATALOG campaign allows only CATALOG ad groups, a STORE campaign allows STORE or SHOWCASE, and Product Shopping Ads must use STORE. | 2026-12-17 | F952 |
| Shopping ads retargeting actions days `shopping_ads_retargeting_actions_days` | /adgroup/create/ | 1; 2; 3; 7; 14; 30; 60; 90; 180 | Not stated | Sets the look-back days for retargeting actions; custom retargeting actions (VIEW_PRODUCT, ADD_TO_CART, PURCHASE) use days from 1 to 180. | 2026-12-17 | F969 |
| Shopping ads retargeting type `shopping_ads_retargeting_type` | /adgroup/create/ | LAB1; LAB2; LAB3; OFF; RTA_RETARGETING | Not stated | Sets the shopping ads retargeting audience, from viewed or added to cart but not purchased (LAB1) to custom combinations (LAB3) or RTA_RETARGETING. | 2026-12-17 | F968 |
| Shopping ads type `shopping_ads_type` | /adgroup/create/ | VIDEO; LIVE; PRODUCT_SHOPPING_ADS | Not stated | Required for PRODUCT_SALES campaigns; sets Video Shopping Ads, Live Shopping Ads or Product Shopping Ads. | 2026-12-17 | F951 |
| Use catalog | Catalog section | — | Not stated | Turn on Use catalog in the Catalog section to create a Smart+ catalog ad. | 2026-12-05 | F621 |

### Ad group: Leads

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Deep funnel event source `deep_funnel_event_source` | /adgroup/create/ | PIXEL; OFFLINE; CRM | Not stated | Sets where deep funnel events come from; the CRM option is allowlist-only. | 2026-12-17 | F960 |
| Deep funnel optimization `deep_funnel_optimization_status` | /adgroup/create/ | ON; OFF | OFF | Valid for lead generation ad groups; ON optimizes for deeper funnel events as well as the primary event. | 2026-12-17 | F1003 |
| Deep funnel optimization status `deep_funnel_optimization_status` | /adgroup/create/ | ON; OFF | OFF | Turns deep funnel optimization on or off; it is valid only for lead generation. | 2026-12-17 | F960 |
| Lead generation form type `promotion_target_type` | /adgroup/create/ | INSTANT_PAGE; EXTERNAL_WEBSITE | Not stated | Sets the lead generation form as an Instant Form or a Website Form. | 2026-12-17 | F954 |
| Messaging app type `messaging_app_type` | /adgroup/create/ | MESSENGER; WHATSAPP; ZALO; LINE; IM_URL | IM_URL (for the CLICK goal) | Sets the messaging app for the ad group; it defaults to IM_URL for the CLICK goal and cannot be updated once set. | 2026-12-18 | F955 |
| Multiple Location Selection | Not stated | Website; Instant form; TikTok direct messages | Not stated | With several destinations selected, AIGC can automate setup across them, such as the website, instant form and TikTok direct messages. | 2026-12-05 | F25 |
| Optimization location | Optimization locations | TikTok Direct Messages; Support website; instant form; Phone Calls; App; Website; Instant Form; External website | Not stated | Sets the optimization location; selecting Instant Form at the ad group level creates a rich content form during campaign setup. | 2026-12-05 | F24, F26, F74, F182, F360, F380, F574 |

### Ad group: Measurement and events

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| App configuration `app_config` | /adgroup/create/ | — | Not stated | For WEB_AND_APP sales, holds an Android app, an iOS app, or one of each. | 2026-12-17 | F959 |
| Attribution and data source | Not stated | MMP attribution; MMP signals | Not stated | Attribution and data source must match in every ad group of a Campaign budget campaign; on Android, MMP attribution sets the data source to MMP signals. | 2026-12-05 | F598, F599 |
| Attribution settings | More options | — | Not stated | When signals are set up, attribution windows are set under Attribution settings. | 2026-12-05 | F591 |
| `attribution_event_count` | /adgroup/create/ | UNSET; EVERY; ONCE | Not stated | Sets whether several events from one person count as separate conversions (EVERY) or as one conversion (ONCE). | 2026-12-17 | F1000 |
| `click_attribution_window` | /adgroup/create/ | OFF; ONE_DAY; SEVEN_DAYS; FOURTEEN_DAYS; TWENTY_EIGHT_DAYS | Not stated | Sets the click window for counting conversions; it cannot be updated once set. | 2026-12-17 | F995, F997 |
| Click-through attribution | Not stated | 1; 7; 14; 28 | Not stated | Sets the click-through attribution window for the ad group; attribution settings lock after the ad group is published. | 2026-12-05 | F296, F297 |
| CTA | Not stated | 1 or 7 days | Not stated | Sets the click-through attribution window for new ad groups after moving to the Self-Attributing Network. | 2026-12-05 | F215 |
| Custom conversion `custom_conversion_id` | /adgroup/create/ | — | Not stated | Attaches a Custom Conversion with status ACTIVE or NO_RECENT_ACTIVITY; it is valid only with a pixel or app and a matching optimization_event. | 2026-12-17 | F958 |
| Custom event | TikTok Ads Manager during campaign setup | — | Not stated | For app campaigns, a custom event is selected directly during campaign setup; custom events support AEO. | 2026-12-05 | F96, F97 |
| `engaged_view_attribution_window` | /adgroup/create/ | ONE_DAY; SEVEN_DAYS | Not stated | Sets the window for counting conversions after someone watches at least 6 seconds of a video ad. | 2026-12-17 | F996, F997 |
| EVTA | Not stated | 1 or 7 days | Not stated | Sets the enhanced view-through attribution window for new ad groups after moving to the Self-Attributing Network. | 2026-12-05 | F215 |
| Optimization event | Bulk Import and Export | Add to Cart; Purchase; View Content; Standard Event; TTEM Custom Conversions; Click optimization; Complete Payment | Not stated | For a Destination Link Spark Ad, sets the optimization event: Complete Payment for e-commerce and View Content for other industries. | 2026-12-05 | F76, F178, F183, F458, F501, F573, F693 |
| Optimization event `optimization_event` (Upgraded Smart+ web) | /adgroup/create/ | SHOPPING; LANDING_PAGE_VIEW | LANDING_PAGE_VIEW (when optimization_goal is TRAFFIC_LANDING_PAGE_VIEW) | Sets the event the ad group optimizes for; it is required with a pixel, or for IN_APP_EVENT or VALUE goals without one, and must match the first ad group in a CBO campaign. | 2026-12-17 | F915, F957 |
| Pixel `pixel_id` | /adgroup/create/ | — | Not stated | Links a pixel to the ad group; it is required when optimization_goal is CONVERT or VALUE and not supported for other goals. | 2026-12-17 | F956 |
| `view_attribution_window` | /adgroup/create/ | OFF; ONE_DAY; SEVEN_DAYS | Not stated | Sets the view-through window for counting conversions; it must be passed together with click_attribution_window. | 2026-12-17 | F997, F1000 |
| View-through attribution | Not stated | off; 1 day; 7 days | Not stated | Sets the view-through attribution window for the ad group; attribution settings lock after the ad group is published. | 2026-12-05 | F295, F297 |
| VTA | Not stated | off; 1 day | Not stated | Sets the view-through attribution window for new ad groups after moving to the Self-Attributing Network. | 2026-12-05 | F215 |
| Upgraded Smart+ deep funnel optimization `deep_funnel_optimization_status` | /smart_plus/adgroup/create/ | ON; OFF | OFF (valid only for Lead Generation) | Valid only for Lead Generation; when ON, the event source is PIXEL, OFFLINE or CRM. | 2026-12-18 | F1111 |
| Value window `vbo_window` | /smart_plus/adgroup/create/ | SEVEN_DAYS; ZERO_DAY | SEVEN_DAYS | Sets the time window of the bidding strategy for value-based optimization: the first seven days or the current day; it cannot be updated once set. | 2026-12-18 | F1112 |
| Engaged-view attribution window `engaged_view_attribution_window` | /smart_plus/adgroup/create/ | OFF; ONE_DAY; SEVEN_DAYS; FOURTEEN_DAYS; TWENTY_EIGHT_DAYS | OFF | Sets the engaged view-through window; FOURTEEN_DAYS and TWENTY_EIGHT_DAYS are valid only in Upgraded Smart+ Ads with Website and App Optimization. | 2026-12-18 | F1113 |
| Click and view attribution windows `click_attribution_window` and `view_attribution_window` | /smart_plus/adgroup/create/; /tool/attribution_window/ | OFF; ONE_DAY; SEVEN_DAYS; FOURTEEN_DAYS; TWENTY_EIGHT_DAYS | Not stated | Click window takes all five values and view window takes OFF, ONE_DAY or SEVEN_DAYS; if you pass none of the attribution settings, default settings, if any, are used, and /tool/attribution_window/ lists the allowed and default values. | 2026-12-18 | F1114 |
| Attribution event count `attribution_event_count` | /smart_plus/adgroup/create/ | UNSET; EVERY; ONCE | Not stated | EVERY counts multiple events from someone as separate conversions and ONCE counts them as one. | 2026-12-18 | F1115 |
| App attribution and data source (Upgraded Smart+) | /smart_plus/adgroup/create/ | MMP; SAN; EVENT_SDK; EVENT_API | Not stated | app_attribution_source takes MMP or SAN and app_data_source takes MMP, EVENT_SDK or EVENT_API; neither can be updated once set. | 2026-12-18 | F1116 |
| Deep funnel optimization `deep_funnel_optimization_status` (legacy ad group) | /adgroup/create/ | ON; OFF | OFF (valid only for Lead Generation) | Turns deep funnel optimization on or off for the ad group. | 2026-12-18 | F1111, F1136 |

### Ad group: Placements and brand safety

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| AEO Every placements | Not stated | TikTok; TikTok Pangle | Not stated | Lists the placements an AEO Every campaign can run on. | 2026-12-05 | F104 |
| App Profile Pages placements | Not stated | TikTok only; TikTok Pangle only; auto-placement | Not stated | Sets the placement available for App Profile Pages, which depends on product status. | 2026-12-05 | F288 |
| App promotion placements | Not stated | TikTok; TikTok Pangle; News Feed App | Not stated | Lists the placements for app promotion ads, for both install and retargeting. | 2026-12-05 | F757 |
| Automatic Search Placement `search_result_enabled` | /adgroup/create/ | true; false | Not stated | Turns Automatic Search Placement on or off; it is set automatically to true for certain campaigns with TikTok placement and can be set to false. | 2026-12-17 | F964 |
| Brand Safety Hub | Campaign Creation page at ad group level, or from the Tools module under Settings | — | Not stated | Sets brand safety controls for For You, Following and Profile feeds, search results and TikTok Lite; system defaults apply if no custom defaults are set. | 2026-12-05 | F66–F69 |
| Brand safety inventory | Brand safety hub step | Standard; Limited inventory | Not stated | Sets the inventory level, Standard or Limited inventory, used with Category Exclusion. | 2026-12-05 | F81 |
| Brand safety type `brand_safety_type` | /adgroup/create/ | NO_BRAND_SAFETY | NO_BRAND_SAFETY | Valid only when placements is PLACEMENT_TIKTOK; NO_BRAND_SAFETY means no brand safety solution and full inventory. | 2026-12-17 | F1006 |
| `brand_safety_type` | /adgroup/create/ | EXPANDED_INVENTORY; STANDARD_INVENTORY; LIMITED_INVENTORY; THIRD_PARTY | NO_BRAND_SAFETY | Sets the brand safety level for ads on TikTok placement; TikTok says EXPANDED_INVENTORY will replace NO_BRAND_SAFETY as the default. | 2026-12-17 | F979, F980 |
| Category exclusion | Category exclusions step | — | Not stated | Lets advertisers select one or more categories their ads should avoid during pre-campaign brand safety setup. | 2026-12-05 | F79, F80 |
| Category exclusion | Placements and brand safety, Brand safety and suitability, Brand safety hub, Category exclusions | Youth content; Gambling and lotteries; Violent video games; Combat sports | Not stated | Keeps ads away from the chosen content categories; the page lists no default selection. | 2026-12-17 | F2 |
| `category_exclusion_ids` | /adgroup/create/ | — | Not stated | Sets the category exclusion IDs; valid only on TikTok placement with STANDARD_INVENTORY or LIMITED_INVENTORY brand safety. | 2026-12-17 | F981 |
| `comment_disabled` and `video_download_disabled` | /adgroup/create/ | true; false | Not stated | Disable comments, or video downloads, on the ads in the ad group. | 2026-12-17 | F1005 |
| Content exclusions | Not stated | — | Standard Inventory | For Pulse Premiere, the content exclusions filter defaults to Standard Inventory. | 2026-12-05 | F656 |
| Content lineup | Not stated | Max Pulse; Pulse Core; Pulse Tastemakers | Max Pulse | Sets the content lineup the ad appears beside; Max Pulse places the ad after the hottest trending videos regardless of category, and only one Pulse Core lineup can be selected per ad group. | 2026-12-05 | F803, F804, F849, F850 |
| Custom split test placements | Not stated | TikTok; Automatic placements; TikTok Pangle | Not stated | Lists the placements a custom split test can run on. | 2026-12-05 | F93 |
| Feed type | Not stated | — | Standard Feed | For Pulse Premiere, the feed type defaults to Standard Feed. | 2026-12-05 | F657 |
| Impression and click verification | Not stated | TikTok Pixel; third-party URLs | Not stated | Optionally verifies impressions and clicks with a TikTok Pixel or third-party URLs. | 2026-12-05 | F382 |
| Inventory filter tier | Brand safety hub; /tiktok_inventory_filters/update/ | Expanded Inventory; Standard Inventory; Limited Inventory | Not stated | Sets how mature the content next to your ad may be; content that breaks TikTok rules is excluded in every tier, and neither the help page nor the Brand Safety Hub API pages name a default tier. | 2026-12-18 | F844, F1130, F1133 |
| PineDrama placement | Not stated | — | included by default | PineDrama placement is included by default when you create a campaign, and eligible campaigns in rollout countries include it automatically. | 2026-12-05 | F158, F159 |
| Placement | Ad group settings | manual; auto; auto-placement; TikTok only; automatic placement; TikTok-only placement; TikTok placement; TikTok Ad Network; Automatic Placement; TikTok; TikTok Pangle; Global App Bundle; Select Placement | auto-placement | Sets whether placements are chosen automatically or selected by the advertiser; Select Placement lets the advertiser choose where ads appear. | 2026-12-05 | F160, F185, F196, F253, F289, F366, F396, F648, F740, F748, F809, F831, F832 |
| Placement type `placement_type` | /adgroup/create/ | PLACEMENT_TYPE_AUTOMATIC; PLACEMENT_TYPE_NORMAL | PLACEMENT_TYPE_NORMAL | Sets automatic or normal placement; neither placement_type nor placements can be updated after creation. | 2026-12-17 | F961 |
| Placement type `placement_type` | /adgroup/create/ | PLACEMENT_TYPE_AUTOMATIC; PLACEMENT_TYPE_NORMAL | PLACEMENT_TYPE_NORMAL | Automatic lets the system pick the combination of apps; normal lets you choose the apps. It cannot be updated after creation. | 2026-12-17 | F1002 |
| Placements `placements` | /adgroup/create/ | PLACEMENT_TIKTOK; PLACEMENT_PANGLE; PLACEMENT_GLOBAL_APP_BUNDLE | Not stated | Chooses which placements the ad group runs on; Product Sales campaigns support only PLACEMENT_TIKTOK. | 2026-12-17 | F921, F962, F988, F1014, F1034 |
| Pulse offering | Not stated | Pulse Core; Pulse Premiere; Max Pulse; Category Lineups; Custom Lineups | Not stated | Lists the Pulse offerings, whose availability differs by region and by customer. | 2026-12-05 | F228–F233 |
| Select Placement | Not stated | Automatic placement; TikTok Ad Network; TikTok | Automatic placement | Sets where ads run; automatic placement is the default and may include non-TikTok partner surfaces through the TikTok Pangle network, depending on region. | 2026-12-05 | F298, F445, F491, F511 |
| Smart+ App Campaigns placements | Not stated | TikTok; Lemon8; TikTok Pangle | Not stated | On Android, Smart+ App Campaigns use automatic placement across these placements where available; Search is not supported. | 2026-12-05 | F186 |
| Smart+ Web Campaign placements | Not stated | TikTok; TikTok Pangle; Search; Lemon8 | Not stated | Lists the placements a Smart+ Web Campaign can run on; TikTok Pangle and Lemon8 are available in some markets. | 2026-12-05 | F199 |
| Story Selection | Premium add-on | — | Not stated | Sets up Story Selection under Reach, 6-second Focused View, Traffic, or App Promotions (App Promotions only if the account is allowlisted). | 2026-12-05 | F798, F799 |
| TikTok subplacements `tiktok_subplacements` | /adgroup/create/ | IN_FEED; SEARCH_FEED; TIKTOK_LITE; LEMON8; PINE_DRAMA | Not stated | Chooses TikTok subplacements; IN_FEED must always be included, and SEARCH_FEED, TIKTOK_LITE and LEMON8 cannot be combined with third-party brand safety. | 2026-12-17 | F922, F963 |
| Tokopedia placement | ad group settings | — | Not stated | Eligible Indonesian sellers can choose the Tokopedia placement in ad group settings. | 2026-12-05 | F497 |
| Traffic option | Not stated | Global App Bundle | Not stated | Traffic option that places ads on ByteDance's emerging apps such as CapCut, Fizzo and Melolo. | 2026-12-05 | F421 |
| Use TikTok Ad Network block list | Brand Safety module, then Advanced Settings in the ad group | — | Not stated | Turns on the TikTok Ad Network block list; once enabled, it appears under Advanced Settings in the ad group. | 2026-12-05 | F354, F355 |
| User comment (Allow comments) | Ad group editor, Placements, Advanced settings | — | Not stated | Turns comments on the ads in the ad group on or off; turning off needs a confirmation, and TikTok recommends keeping comments on. | 2026-12-17 | F668 |
| Vertical sensitivity | Vertical sensitivity step | — | Not stated | Select one vertical to exclude sensitive content your ads should avoid; only one vertical can be selected at a time. | 2026-12-05 | F255, F256 |
| `vertical_sensitivity_id` | /adgroup/create/ | — | Not stated | Sets the vertical sensitivity ID; valid only on TikTok placement with STANDARD_INVENTORY or LIMITED_INVENTORY brand safety. | 2026-12-17 | F981 |
| Web VBO placements | Not stated | TikTok; TikTok Pangle; Global App Bundle | Not stated | Lists the placements for Web VBO campaigns. | 2026-12-05 | F819 |
| Upgraded Smart+ ad comments `comment_disabled` | /smart_plus/adgroup/create/ | true; false | false | true disallows comments on your ads on TikTok; it does not apply if the creator has organic or ad comments turned off, and keeping comments on may help increase impressions and conversions. | 2026-12-18 | F1121, F1122 |
| Upgraded Smart+ organic comments `organic_comment_disabled` | /smart_plus/adgroup/create/ | true; false | false (valid only with automatic placement, or normal placement that includes PLACEMENT_TIKTOK) | true disallows organic comments; valid only with automatic placement or normal placement that includes PLACEMENT_TIKTOK, and it does not apply to Spark videos or if the creator has comments off. | 2026-12-18 | F1123 |
| Upgraded Smart+ ad sharing `share_disabled` | /smart_plus/adgroup/create/ | true; false | false | true disables sharing of the ad to third-party platforms. | 2026-12-18 | F1121 |
| Upgraded Smart+ video downloads `video_download_disabled` | /smart_plus/adgroup/create/ | true; false | false | true disallows downloading your video ads on TikTok. | 2026-12-18 | F1121 |

### Ad group: Targeting and delivery

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Age | Not stated | 18+ | Not stated | For Video Shopping Ads targeting, the age selection must be set to 18+. | 2026-12-05 | F394 |
| Age groups `age_groups` | /adgroup/create/ | AGE_18_24; AGE_25_34; AGE_35_44; AGE_45_54; AGE_55_100 | Not stated | Sets the age groups targeted; if left empty with certain targeting in some regions, the ad group defaults to the 18 and older age groups. | 2026-12-17 | F973 |
| Age groups `age_groups` | /adgroup/create/ | — | AGE_18_24; AGE_25_34; AGE_35_44; AGE_45_54; AGE_55_100 | Where targeting options not supported for ages 13-17 are used in the listed regions and age_groups is left empty, these adult groups apply. | 2026-12-17 | F1007 |
| `age_groups` | Not stated | AGE_13_17; AGE_18_24; AGE_25_34; AGE_35_44; AGE_45_54; AGE_55_100 | Not stated | Sets the age groups the ad group uses. | 2026-12-17 | F1018 |
| Audience | Promotion setup | Default audience; Create your own; Custom Audience | Not stated | Lets the advertiser target previous app installers as a Custom Audience. | 2026-12-05 | F639, F836, F863 |
| Automated keywords | Not stated | — | off by default for Key Accounts and on by default for SMB accounts | Controls whether automated keywords are used for search ads; Key Accounts must turn the toggle on to use them. | 2026-12-05 | F49–F51 |
| Automated keywords `automated_keywords_enabled` | /adgroup/create/ | true; false | false | For Search Ads, lets the system generate keywords after ads are added. | 2026-12-17 | F1004 |
| Behavioural targeting action scene `action_scene` | /adgroup/create/ | VIDEO_RELATED; CREATOR_RELATED; HASHTAG_RELATED | Not stated | Targets users by recent actions on related video, creator or hashtag content, over a chosen action period. | 2026-12-17 | F975 |
| Behavioural targeting user actions `video_user_actions` | /adgroup/create/ | WATCHED_TO_END; LIKED; COMMENTED; SHARED | Not stated | Targets users by video actions such as watching to the end, liking, commenting or sharing. | 2026-12-17 | F975 |
| Custom targeting criteria | Not stated | location; gender; languages; include and exclude audiences; interests and behavior; spending power; household income; device settings | Not stated | Lists the criteria available under custom targeting. | 2026-12-05 | F209 |
| Dayparting | Advanced settings | — | on | Lets you pick one consecutive hourly time period for Reach & Frequency campaigns; it is available only to select customers. | 2026-12-17 | F336, F650, F775, F780, F986 |
| Demographic targeting (Video Shopping Ads) | Not stated | location; gender; age group; language | Not stated | Lists the demographic targeting available for TikTok Shop Video Shopping Ads. | 2026-12-05 | F346 |
| Demographics | Targeting section, under Demographics | — | Not stated | For Zalo, TikTok supports only non-EU and non-NA regions under Demographics. | 2026-12-05 | F625 |
| Device models and price ranges `device_model_ids` and `device_price_ranges` | /adgroup/create/ | — | Not stated | Targets devices by model IDs or by price range; the two cannot be set together, and price ranges step in multiples of 50. | 2026-12-17 | F978 |
| Device targeting `network_types`, `carrier_ids`, `isp_ids` | /adgroup/create/ | — | Not stated | Targets connection types, carriers (which must match the targeted locations; /tool/carrier/ lists them), ISPs and device price ranges. | 2026-12-17 | F1008 |
| `frequency` and `frequency_schedule` | /adgroup/create/ | — | Not stated | Sets how often each person sees a REACH ad within a set number of days. | 2026-12-17 | F989 |
| Frequency cap | ad group settings under Bidding and optimization | preset; custom frequency cap | Not stated | Caps how often TikTok shows an ad to the same user, using a preset or a custom number of impressions over a number of days. | 2026-12-05 | F105–F110 |
| Gender `gender` | /adgroup/create/ | GENDER_FEMALE; GENDER_MALE; GENDER_UNLIMITED | Not stated | Sets the gender value the ad group uses. | 2026-12-17 | F972, F1039 |
| Gender targeting | Not stated | Male; Female | Not stated | Sets the gender the ad group targets. | 2026-12-05 | F287 |
| Household income `household_income` | /adgroup/create/ | TOP5; TOP10; TOP10_25; TOP25_50 | Not stated | Targets households by income as a percent of ZIP codes; it applies only to Auction ads on TikTok placement in the US. | 2026-12-17 | F974 |
| iOS 14 targeting `ios14_targeting` | /adgroup/create/ | UNSET; IOS14_MINUS; IOS14_PLUS; ALL | Not stated | Sets iOS 14 targeting; IOS14_PLUS (iOS 14.5 and later) is only for Dedicated Campaigns, where ad groups must set it, and cannot be updated once set. | 2026-12-17 | F950, F977 |
| Keyword expansion | Ad group level | — | Not stated | Keyword expansion is set at the ad group level. | 2026-12-05 | F696 |
| Keyword match type | Not stated | broad match | Not stated | Sets how keywords match searches; TikTok suggests broad match as a tip, not a system default, for some search-volume labels. | 2026-12-05 | F139 |
| Keyword targeting | Ad group level in Search Ads campaigns | — | Not stated | In Search Ads campaigns, keyword targeting is set and managed only at the ad group level. | 2026-12-05 | F583 |
| Keywords | Not stated | typed manually; CSV bulk upload | Not stated | Keywords are set at the ad group level, so products should be grouped with care. | 2026-12-05 | F328, F697 |
| Locations and zip codes `location_ids` and `zipcode_ids` | Not stated | — | Not stated | Sets the locations and zip or postal codes the ad group targets; overlapping locations, such as the US and California together, are not supported. | 2026-12-17 | F970, F971 |
| Minimum age | Advanced settings | 18; 25; 25+; 18+ | Not stated | Sets the minimum age of people targeted; choosing an age of 18 or older enables enhanced audience targeting expansion. | 2026-12-05 | F335, F343, F524 |
| Negative keywords | Not stated | account; campaign; ad group | Not stated | Negative keywords can be set at account, campaign or ad group level. | 2026-12-05 | F632 |
| `network_types` | Not stated | WIFI; 2G; 3G; 4G; 5G | Not stated | Lists the network connection types the setting accepts. | 2026-12-17 | F1039 |
| Operating system | Not stated | all systems; Android; iOS | Not stated | For website conversions that do not specify an operating system, use all systems instead of Android or iOS; separate ad groups per operating system measure each one. | 2026-12-05 | F325, F567 |
| `pacing` | /adgroup/create/ | PACING_MODE_SMOOTH; PACING_MODE_FAST | Not stated | Sets whether the budget is spread evenly over the scheduled time or spent as soon as possible; with Campaign Budget Optimization on it is set to PACING_MODE_SMOOTH. | 2026-12-17 | F1017 |
| Page visit optimization | Not stated | Profile; Hashtag; Playlist; Music Pages | Profile Page | Sets which internal page type the Page Visit campaign targets; Profile Page is the default. | 2026-12-05 | F700, F701 |
| Prime Time audience | Not stated | All; 18+ | Not stated | Prime Time supports broad audience settings such as All or 18+. | 2026-12-05 | F161 |
| Reach & Frequency frequency control | Ad group | Frequency capping; Target frequency | Not stated | Frequency capping sets a maximum number of views per user; target frequency sets the number of views to optimize for. | 2026-12-17 | F11 |
| Schedule | Schedule | Run the ad group continuously | Not stated | Sets when the ad group runs; running the ad group continuously is the recommended choice. | 2026-12-05 | F383 |
| Schedule start and end time | /adgroup/create/ | — | Not stated | Sets when the ad group starts and ends; times are UTC+0 in the format YYYY-MM-DD HH:MM:SS, and the end time is set automatically with SCHEDULE_FROM_NOW. | 2026-12-17 | F984, F985 |
| Schedule timezone | Not stated | local timezone; target market timezone | Not stated | Sets whether ads are scheduled in the local or target market timezone, converted to the Business Center account timezone for delivery. | 2026-12-05 | F243–F246 |
| Schedule type `schedule_type` | Not stated | SCHEDULE_FROM_NOW; SCHEDULE_START_END | Not stated | SCHEDULE_FROM_NOW (start time only) is allowed only with daily budget mode; otherwise SCHEDULE_START_END is used. | 2026-12-17 | F920 |
| `schedule_type` | /adgroup/create/ | SCHEDULE_FROM_NOW; SCHEDULE_START_END | Not stated | Sets continuous delivery from now or delivery between a start and an end time; a total budget requires a start and end time. | 2026-12-17 | F983, F984, F1036 |
| Search keyword match type `match_type` | Not stated | PRECISE_WORD; PHRASE_WORD; BROAD_WORD | Not stated | Sets how each Search Ads keyword matches the search: exact, phrase or broad. | 2026-12-17 | F965 |
| Smart Audience | Ad Group Targeting Module | — | off | Can be turned on from the Ad Group Targeting Module; it is off by default. | 2026-12-05 | F704 |
| Smart audience and Smart interests & behaviors | /adgroup/create/ | true; false | Not stated | smart_audience_enabled and smart_interest_behavior_enabled turn the Smart targeting features on; languages left empty means no language limit. | 2026-12-17 | F1009 |
| Smart Interest & Behavior | Ad Group Targeting Module | — | on | Can be toggled on or off; it only applies after at least one Interest and Behavior is selected. | 2026-12-05 | F705, F706 |
| Smart+ Web Campaign targeting | Not stated | location; language; audience exclusion; gender | Not stated | Lists the targeting options for Smart+ Web Campaigns; gender targeting is available only to some advertisers. | 2026-12-05 | F200 |
| Spending power `spending_power` | /adgroup/create/ | ALL; HIGH | Not stated | Sets targeting by spending power; it is not supported for PRODUCT_SALES or RF_REACH. | 2026-12-17 | F972 |
| Targeting | Not stated | Custom targeting; Automatic Targeting with Audience Controls; Audience Suggestions | automatic targeting | Chooses how audiences are targeted; upgraded Smart+ campaigns start with automatic targeting. | 2026-12-05 | F209–F212, F442 |
| Targeting dimensions | Ad group, during campaign creation | Demographics; Audience Targeting; Advanced Targeting; Device type; Smart targeting | Not stated | Groups the targeting controls; selections within one dimension use OR logic and selections across dimensions use AND logic. | 2026-12-17 | F279 |
| Targeting expansion | Device section of Purchase Intent targeting | — | on | Expands targeting in the Device section of Purchase Intent targeting; it is on by default. | 2026-12-05 | F772 |
| Targeting mode | Not stated | Broad Targeting; Narrow Targeting | Not stated | Broad Targeting uses only the ad group's required targeting settings to define the audience, while Narrow Targeting uses all of the ad group's targeting settings. | 2026-12-05 | F833, F834 |
| Targeting optimization mode `targeting_optimization_mode` | Not stated | AUTOMATIC; MANUAL | Not stated | Sets automatic or manual placement targeting; placement_type and placements are ignored for Automatic Placement. | 2026-12-17 | F921 |
| Targeting Recommendation | Ad Group > Targeting > Interest & Behavior | Select All | Not stated | Suggests interest and behavior categories once a location is chosen; Select All adds all recommended categories to the targeted interests. | 2026-12-05 | F823–F825 |
| Timezone Converter | Ads Manager | — | Not stated | Offers local timezone scheduling and automatic time conversion, and supports dayparting; dayparting should be avoided when using campaign budget optimization. | 2026-12-05 | F348, F371 |
| TopView targeting categories | Not stated | gender; interest; language; OS; geographic; age | Not stated | Lists the targeting categories available for TopView ads. | 2026-12-05 | F250 |
| Upgraded Smart+ targeting mode | Audience targeting module | automatic targeting; custom targeting | automatic targeting | Automatic targeting is used unless you switch to custom targeting, which may limit delivery and then offers Location, Age, Gender, Languages, Include Audience, Exclude Audience, Interest & Behavior, Spending Power, Household income and Device settings. | 2026-12-17 | F6 |
| Carriers `carrier_ids` (choices from /tool/carrier/) | /adgroup/create/; /tool/carrier/ | — | Not stated | The carrier choices are not a fixed list: /tool/carrier/ returns them per country or location, each with a carrier_id, a name and an in_use flag that says whether it can be targeted, plus its HNI IDs (also with an in_use flag). | 2026-12-18 | F1008, F1077, F1078 |
| Operating system versions (choices from /tool/os_version/) | /tool/os_version/ | ANDROID; IOS | Not stated | Lists the operating system versions; you choose the os_type (ANDROID or IOS) and each version comes back with an os_id, os_type, version and name. | 2026-12-18 | F1079 |
| Device model levels (choices from /tool/device_model/) | /tool/device_model/ | BRAND; SERIES; MODEL | Not stated | Lists the device models by brand, series and model for Android and iOS; only models marked active (is_active) can be targeted. | 2026-12-18 | F978, F1080 |
| Internet service providers `isp_ids` (choices from /tool/targeting/list/) | /adgroup/create/; /tool/targeting/list/ with scene ISP | — | Not stated | ISP choices are returned per country or region location ID, up to a set number of IDs per call; a returned tag is ENABLED or DISABLED, and a disabled one gives the reason OFFLINE or NOT_SUPPORTED. Pass the returned IDs as isp_ids. | 2026-12-18 | F1081, F1082 |
| Minimum Android version `min_android_version` | /adgroup/create/; /smart_plus/adgroup/create/ | NONE; 4.0 to 13.0 | Not stated | Sets the lowest Android version to reach; the values are NONE (no limitation) or a version from 4.0 up to 13.0, and /tool/os_version/ gives the latest list. | 2026-12-18 | F1096, F1097 |
| Minimum iOS version `min_ios_version` | /adgroup/create/; /smart_plus/adgroup/create/ | NONE; 8.0 to 16.4 | Not stated | Sets the lowest iOS version to reach; the values are NONE (no limitation) or a version from 8.0 up to 16.4, and /tool/os_version/ gives the latest list. | 2026-12-18 | F1097, F1098 |
| Operating systems `operating_systems` (enumeration) | Enumerations | ANDROID; IOS; PC | Not stated | The operating system values; the same field as the `operating_systems` row for /adgroup/create/ in this section, and PC is marked deprecated. | 2026-12-18 | F1099 |
| Upgraded Smart+ device targeting | /smart_plus/adgroup/create/ | — | Not stated | Operating systems, minimum OS versions, device models, connection types, carriers, ISPs and device price ranges are available only under custom targeting; automatic targeting without suggestions allows operating_systems among its audience controls. | 2026-12-18 | F1097, F1100, F1101 |
| Upgraded Smart+ targeting mode `targeting_optimization_mode` | /smart_plus/adgroup/create/ | AUTOMATIC; MANUAL | AUTOMATIC | AUTOMATIC is automatic targeting and MANUAL is custom targeting, which may limit delivery and campaign performance. | 2026-12-18 | F1102 |
| Audience suggestions `suggestion_audience_enabled` | /smart_plus/adgroup/create/ | true; false | false | Turns audience suggestions on or off for automatic targeting; it cannot be true if RTA is enabled at campaign level. | 2026-12-18 | F1103 |
| Upgraded Smart+ audience age `spc_audience_age` | /smart_plus/adgroup/create/ | ALL; OVER_EIGHTEEN; OVER_TWENTY_FIVE | OVER_EIGHTEEN | Sets the age group the ad group targets: all ages, 18+ or 25+; ALL is allowlist-only and needs the campaign's smart_plus_adgroup_mode to be MULTIPLE. | 2026-12-18 | F1104, F1144 |
| Shopping ads retargeting `shopping_ads_retargeting_type` | /smart_plus/adgroup/create/ | LAB1; LAB2; LAB3; OFF | OFF (valid only for e-commerce catalog Website Conversions campaigns with custom targeting) | Sets the retargeting type: LAB1 viewed or added to cart but did not buy, LAB2 added to cart but did not buy, LAB3 custom combination, OFF no retargeting; with app_targeting_type PROSPECT it can only be OFF. | 2026-12-18 | F1104, F1145 |
| App install status `app_install_status` | /smart_plus/adgroup/create/ | ALL; NOT_INSTALLED | ALL (valid only for e-commerce catalog Website Conversions campaigns sold to an app, with custom targeting) | Targets people by whether they have installed your app: ALL shows ads either way, NOT_INSTALLED targets people who have not installed it; needs app_targeting_type PROSPECT. | 2026-12-18 | F1104, F1146 |
| App targeting type `app_targeting_type` | /smart_plus/adgroup/create/ | PROSPECT | PROSPECT (optional, for e-commerce catalog campaigns sold to a website, or website and app) | Optional with the default PROSPECT for e-commerce catalog campaigns sold to a website or to website and app; iOS 14 dedicated campaigns can use only PROSPECT. | 2026-12-18 | F1105 |
| HFSS and LHF flags `is_hfss` and `is_lhf_compliance` | /smart_plus/adgroup/create/ | true; false | false (is_hfss applies only with custom targeting) | Mark an ad as promoting high fat, salt or sugar products and as meeting the UK Less Healthy Foods regulations. | 2026-12-18 | F1106 |
| Upgraded Smart+ operating systems `operating_systems` | /smart_plus/adgroup/create/ | ANDROID; IOS | ANDROID (when promotion_type is APP_ANDROID); IOS (when promotion_type is APP_IOS) | Sets the one operating system targeted; it is ignored and set from promotion_type for app promotion types. | 2026-12-18 | F1148 |

### Ad group: Other

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Bulk Edit fields | Not stated | Ad Status; Name; Budget; Bid; Schedule; Age; Gender; Negative Keywords | Not stated | Sets which ad group fields can be changed in bulk with Bulk Edit. | 2026-12-05 | F70 |
| `operation_status` | /adgroup/create/ | ENABLE; DISABLE; FROZEN | ENABLE | Turns the ad group on or off; FROZEN means the ad group is terminated and cannot be enabled. | 2026-12-18 | F1001, F1136 |
| Share disabled `share_disabled` | /adgroup/create/ | true; false | false | Set to true, turns off sharing; true is valid only for certain objectives on TikTok or automatic placement. | 2026-12-17 | F967 |
| Status of duplicated ad group | Not stated | — | enabled by default | Newly duplicated ad groups are enabled by default. | 2026-12-05 | F377 |
| Instant messaging app type `messaging_app_type` | /smart_plus/adgroup/create/ | MESSENGER; WHATSAPP; ZALO; LINE; IM_URL | IM_URL (when optimization_goal is CLICK) | Sets the messaging app for an Instant Messaging ad group; the default IM_URL applies when optimization_goal is CLICK. | 2026-12-18 | F1119 |
| Search keyword match type and automated keywords | /smart_plus/adgroup/create/ | PRECISE_WORD; PHRASE_WORD; BROAD_WORD | Not stated | match_type sets how a search keyword matches your ad. | 2026-12-18 | F1120 |
| Creative material mode `creative_material_mode` | /adgroup/create/ | CUSTOM | CUSTOM | Sets the strategy for delivering creatives; only CUSTOM is named. | 2026-12-18 | F1139 |
| Upgraded Smart+ automated keywords `automated_keywords_enabled` | /smart_plus/adgroup/create/ | true; false | false (valid only for Search Ads Campaigns) | Lets the system find extra relevant keywords to expand reach. | 2026-12-18 | F1120 |

## Ad level


### Ad: Ads and creative

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Ad caption | Not stated | — | 2 lines by default | Captions show 2 lines by default, and longer text is hidden behind the expand button. | 2026-12-05 | F143 |
| Ad enhancements and display options | Ad settings, pencil icon in Ad enhancements and display options | — | on | The Creative enhancement drawer is on by default, and the most recently used settings are saved for future campaigns. | 2026-12-05 | F687–F689 |
| Ad Format | Ad Format section when creating a Catalog Ad | Single Video; Image; image; video; Catalog video; Carousel; Real-time LIVE; Single video | Not stated | In manual Catalog Ads, the ad format is picked in the Ad Format section, where Carousel is one choice. | 2026-12-05 | F184, F259, F271, F286, F367, F489 |
| Ad format `ad_format` | /ad/create/ | SINGLE_IMAGE; SINGLE_VIDEO; LIVE_CONTENT; CAROUSEL_ADS; CATALOG_CAROUSEL | Not stated | Sets the ad format; once set to CAROUSEL_ADS or CATALOG_CAROUSEL it cannot be updated. | 2026-12-17 | F925 |
| Ad name `ad_name` | /ad/create/ | — | Not stated | Names the ad; an empty string makes the system name the ad with its ad ID. | 2026-12-17 | F923 |
| Ad operation status `operation_status` | /ad/create/ | ENABLE; DISABLE; FROZEN | ENABLE | Sets the ad as enabled or disabled; FROZEN means the ad is terminated and cannot be enabled. | 2026-12-18 | F947, F1137 |
| Ad texts `ad_texts` | /ad/create/ | — | Not stated | Lets a Search Ads Campaign ad carry up to five texts; if ad_text and ad_texts are both sent, ad_text is ignored. | 2026-12-17 | F931 |
| Ad type | Not stated | Spark ads; non-Spark ads | Not stated | Sets whether an ad is a Spark ad or a non-Spark ad; a Smart+ campaign cannot mix the two. | 2026-12-05 | F197, F198 |
| Add Promo Code or Offer | Ad Creative section | — | Not stated | Only promotional offers you select manually are eligible for delivery; how many can be selected per ad is in the limits reference. | 2026-12-05 | F167–F169 |
| `ad_format` | Not stated | SINGLE_IMAGE; SINGLE_VIDEO; CAROUSEL_ADS; LIVE_CONTENT | Not stated | Sets the ad format; LIVE_CONTENT is valid only for live shopping. | 2026-12-17 | F1037 |
| Affiliate Mass Authorization | TikTok Shop Creator Center in the TikTok app | — | Not stated | One setting covers all of the creator's affiliate posts; ads pause automatically if it is turned off. | 2026-12-05 | F404–F406 |
| Affiliate video authorization for Shop Ads | Creator Center privacy settings | — | Not stated | Lets an affiliate turn on or off sellers' use of their affiliate videos in Shop Ads at any time. | 2026-12-05 | F433 |
| `affiliate_posts_enabled` | Business API: /campaign/gmv_max/create/ and /campaign/gmv_max/update/ | — | true | Controls affiliate posts under automatic creative selection in Product GMV Max. Valid only for PRODUCT with AUTO_SELECTION; the create page says true is the default, and the update page states none. | 2026-12-18 | F1016, F1182 |
| AI-generated Content call-to-action (AIGC CTA) | Automatic enhancements | — | Not stated | When turned on for eligible Web Traffic campaigns, AI creates CTA text and applies eligible CTA options during delivery. | 2026-12-05 | F441, F444 |
| AI-generated content disclaimer | Not stated | This ad contains AI-generated content | Not stated | Checking the toggle labels the ad as AI-generated content. The option shows only with TikTok as the sole placement and locks after submission unless the media changes. | 2026-12-05 | F280–F283 |
| AI-generated disclosure `aigc_disclosure_type` | /ad/create/ | SELF_DISCLOSURE; NOT_DECLARED | NOT_DECLARED (valid only when identity_type is CUSTOMIZED_USER) | SELF_DISCLOSURE attaches the advertiser-labeled AI-generated label to the ad; NOT_DECLARED does not; valid only when identity_type is CUSTOMIZED_USER. | 2026-12-18 | F943, F1138 |
| Allow direct messages from | Not stated | Everyone | Not stated | Must be set to Everyone to run TikTok Direct Messaging Ads. | 2026-12-05 | F637, F675–F677 |
| Asset Authorization | ad level settings when creating or editing a campaign | — | Not stated | A checkbox that appears only for campaigns with TikTok chosen as a placement. | 2026-12-05 | F292, F293 |
| Authorization duration | ad settings module | 7; 30; 60; 365 | Not stated | Sets the number of days the creator authorizes the post for Spark Ads. | 2026-12-05 | F509, F510 |
| Auto Remix | Not stated | — | on | Lets sellers turn Auto Remix off at any time during campaign creation or editing; Auto Remix videos are ad-only. | 2026-12-05 | F36–F38 |
| Auto-add | Not stated | — | Not stated | Refreshes creatives during delivery without replacing manually selected ones; an optional approval setting lets you review each creative first. | 2026-12-05 | F170, F171, F173 |
| Auto-generate images | Ad creative module of a GMV Max campaign | — | on | While on, applies image optimization, background generation and poster generation to creative images; it can be turned off at any time. | 2026-12-05 | F30–F33 |
| Automate Creative | Ad creatives (or Creative assets) | — | Not stated | Turns on automated creative optimization for supported non-Spark video and carousel ads and push Spark Ads; the toggle is hidden when unsupported settings are chosen. | 2026-12-05 | F42–F45 |
| Automotive auto disclaimer `auto_disclaimer_types` | Not stated | EMISSION; DISCOUNT | Not stated | Chooses one automatic disclaimer type for automotive inventory carousel ads. | 2026-12-17 | F929 |
| Auto-select creative | Not stated | — | on | When on, generates catalog carousel and video formats from catalog images and videos. | 2026-12-05 | F507 |
| Auto-selection of creatives | Not stated | custom selection mode | Not stated | Lets the system auto-select and refresh creatives in real time; switching to custom selection mode turns it off, and advertisers can reject videos. | 2026-12-05 | F39–F41 |
| Background music | Not stated | system generated; uploaded; TikTok's music library | Not stated | Sets whether the background music is system generated, uploaded, or selected from TikTok's music library. | 2026-12-05 | F820 |
| Brand Check identity | Not stated | I am not selling this brand; Trademark Owner; Authorized Promoter; Others | Not stated | Sets which identity applies for Brand Check, such as trademark owner, authorized promoter or others such as re-sellers. | 2026-12-05 | F60–F63 |
| Branded Effect link type | Not stated | Branded Effect Page; Branded Effect Camera | Not stated | For Branded Effect links, sets the destination as the Branded Effect Page or the Branded Effect Camera. | 2026-12-05 | F407 |
| Call to action (Lead Generation) | Call to action drop-down menu | Get Quote; Sign up; Special offer; Apply Now; Subscribe; Learn more; Shop now; Visit store; APPLY_NOW; BOOK_NOW; CALL_NOW; CONTACT_US; DOWNLOAD_NOW; INSTALL_NOW; LEARN_MORE; ORDER_NOW; SHOP_NOW; SIGN_UP; SUBSCRIBE; WATCH_NOW; VIEW_PROFILE; WATCH_LIVE; Apply now; Book now; Contact us; Download; Get showtimes; Join this hashtag | By default about 10-20 CTA options are pre-selected | Lists the first CTA buttons for landing page ads, which have 25 CTAs in total; Non-Spark Ads cannot use the Shoot with this effect CTA. | 2026-12-17 | F362, F398, F408, F590, F805, F851–F853, F855, F858, F1038 |
| Call to action portfolio `call_to_action_id` | /ad/create/ | — | Not stated | A CTA portfolio that overrides call_to_action when both are sent; Live Shopping Ads with SHORT_VIDEO_LIVE must use call_to_action WATCH_LIVE. | 2026-12-17 | F932 |
| Call to action text (Call Ads) | Not stated | — | Call now | Call Ads use Call now as the call to action text. | 2026-12-05 | F619 |
| Caption variations mode | Not stated | Show through ads only | Not stated | When testing several caption variations, sets the ads to the 'Show through ads only' mode. | 2026-12-05 | F373 |
| Carousel type | Not stated | VSA Carousel; Standard Carousel | Not stated | VSA Carousel supports Non-Spark Ads only, while Standard Carousel supports Spark Ads and Non-Spark Ads. | 2026-12-05 | F217 |
| Clickable disclaimer | Clickable tab in the Add Disclaimer window | — | Not stated | Creates a clickable disclaimer from the Clickable tab. | 2026-12-05 | F284 |
| Collage Carousel | Automatic enhancements and display options, under the ad creative section | — | on | Turns the collage carousel on or off for an ad; it is on by default for duplicated and newly created campaigns. | 2026-12-05 | F83–F85 |
| Countdown Sticker | Not stated | — | Not stated | Adds a countdown sticker to a Single Video ad; tapping it opens a reminder setup page, and its size and position can be adjusted in Ads Manager. | 2026-12-05 | F727, F729, F730 |
| Creative assets | Creative assets section | — | Not stated | Playable Ads are found in this section once it is in custom selection mode. | 2026-12-05 | F512 |
| Creative authorized `creative_authorized` | /ad/create/ | — | false | Lets TikTok show video ads in the TikTok For Business Creative Center; it is valid only for non-US advertisers and video ads. | 2026-12-17 | F949 |
| Creative auto enhancement `creative_auto_enhancement_strategy_list` | /ad/create/ | VIDEO_QUALITY; MUSIC_REFRESH; IMAGE_QUALITY; IMAGE_RESIZE | Not stated | Chooses automatic creative enhancements; the default depends on the advertiser's allowlist status for enabled-by-default enhancements, otherwise it is an empty list. | 2026-12-17 | F936 |
| Creative Center checkbox | Ads Manager ad setup | — | Not stated | Leaving the checkbox unticked keeps the ad out of Creative Center. | 2026-12-05 | F718 |
| Creative format | Not stated | Singular Media Card; Media Card | Not stated | Sets the creative format for Streaming Ads. | 2026-12-05 | F399 |
| Creative generation | Add optimizations in Manage creatives | — | Not stated | Turns on auto-generated videos. | 2026-12-05 | F34 |
| Creative source | Not stated | TikTok Post; uploaded video | Not stated | Sets whether the creative is a TikTok Post that belongs to the selected Identity or an uploaded video. | 2026-12-05 | F397 |
| Creative type `creative_type` | /ad/create/ | SHORT_VIDEO_LIVE; DIRECT_LIVE; PSA; CUSTOM_INSTANT_PAGE; AUTO_INVENTORY_INSTANT_PAGE | Not stated | Sets the creative type for shopping and special scenarios; DIRECT_LIVE allows one live room per campaign; the response also lists SHOP_PDP and SHOP_PLP (6 to 50 product links). | 2026-12-18 | F948 |
| Creator content sources | Not stated | TikTok One production; Content Suite videos; specific video codes | Not stated | Lists where creator content for auto-selected creatives comes from. | 2026-12-05 | F685 |
| CTA module | Advanced settings | Dynamic CTA; AIGC CTA | Not stated | The CTA module is set automatically in advanced settings, where CTAs can be deleted or added; Performance Ads other than GMV Max can use Dynamic CTA and AIGC CTA. | 2026-12-05 | F409, F410 |
| Dark post status `dark_post_status` | /ad/create/ | ON; OFF | ON | A dark post does not appear on the creator's homepage; OFF is allowed only if neither the identity nor the ad account enforces Show through ads only mode. | 2026-12-17 | F930 |
| Deeplink format type `deeplink_format_type` | /ad/create/ | UNIVERSAL_OR_APP_LINK; SCHEME_LINK | Not stated | Required with deeplink for Traffic ads with the DESTINATION_VISIT goal; it cannot be updated once set. | 2026-12-17 | F938 |
| Deeplink type `deeplink_type` | /ad/create/ | NORMAL; DEFERRED_DEEPLINK | NORMAL | Sets the deeplink type; deferred deeplinks are allowlist-only and not supported for IOS14_CAMPAIGN campaigns. | 2026-12-17 | F937 |
| Destination | Destination section | shop homepage; shop product feed | Not stated | Sets whether a shop ad sends users to the shop homepage or the shop product feed. | 2026-12-05 | F206 |
| Destination Link | TikTok Ads Manager | — | Not stated | A Destination Link can be added to a Spark Ad only through TikTok Ads Manager and cannot be added to an existing Spark Ad. | 2026-12-05 | F694, F695 |
| Destination page | Destination page section of the ad | From Library | Not stated | Opens the Instant Page library to choose a destination page. | 2026-12-05 | F424 |
| Destination URL | Ad details section of the Catalog Ad | — | Not stated | Adding a URL here builds URL parameters for the catalog ad; UTM parameters built in Ads Manager override other parameters. | 2026-12-05 | F266, F267 |
| Disclaimer type `disclaimer_type` | /ad/create/ | TEXT_LINK; TEXT_ONLY | Not stated | Sets the disclaimer as a clickable text link or as text only. | 2026-12-17 | F944 |
| Display Card | Interactive Add-on pop-up | Card | Not stated | Adds a Display Card to an ad; it needs an uploaded image that you select and confirm in the Display Card setup. | 2026-12-05 | F487, F488 |
| Duet and Stitch | original video | — | Not stated | Duet and Stitch work only for Spark Ads with the toggles enabled on the original video; Non-Spark Ads do not support them. | 2026-12-05 | F859 |
| Duet and stitch status `item_duet_status` and `item_stitch_status` | /ad/create/ | ENABLE; DISABLE | Not stated | Turns duet and stitch on or off for the TikTok post used as a Spark Ad; they apply only when promotional_music_disabled is false. | 2026-12-17 | F928 |
| Dynamic call-to-action | Not stated | Shop Now; View Now; Get it Now; Buy Today; Buy Here; Learn More; Order Here; Shop; Buy it Now; Buy Now | Not stated | Sets the dynamic call-to-action button text that the ad can show. | 2026-12-05 | F270, F273 |
| Dynamic destination `dynamic_destination` | /ad/create/ | DLP; UNSET | Not stated | Sets the Dynamic Landing Page destination; it cannot be DLP when promotion_type is APP_ANDROID or APP_IOS. | 2026-12-17 | F941 |
| Dynamic format `dynamic_format` | /ad/create/ | UNSET; DYNAMIC_CREATIVE | Not stated | Sets the dynamic creative format; a DYNAMIC_CREATIVE ad must have vertical_video_strategy set to UNSET. | 2026-12-17 | F927 |
| Edit creatives | Not stated | — | Not stated | Toggle on for one-to-one video and product card mapping when the catalog has image and video links; toggle off for one video across several product cards or image-only links. | 2026-12-05 | F589, F592 |
| Exclude auto-selected videos | Not stated | content source; creator; video caption text; video creation date; individual video | Not stated | Auto-selected videos can be excluded by these criteria. | 2026-12-05 | F686 |
| Fallback type `fallback_type` | /ad/create/ | APP_INSTALL; WEBSITE; UNSET | Not stated | Sets what users without the app are sent to; WEBSITE requires landing_page_url. | 2026-12-17 | F939 |
| Flight and destination secondary text | Not stated | Custom Label | Not stated | Takes the text from Custom_Label_1 when Custom Label is selected. | 2026-12-05 | F338 |
| Format | Not stated | Dynamic format; Single video or image | Not stated | Sets the catalog ad format; Add videos to catalog and Autoselect from catalog are available only for these formats. | 2026-12-05 | F481, F483 |
| Generate ad card toggle | Automatic enhancements and display options, or as an independent toggle in ad settings | — | Not stated | Toggle for Web campaigns with video and carousel ads in the TikTok feed, and it can be turned off at any time. | 2026-12-05 | F111–F113 |
| Gesture | Premium add-on, then Gesture, in the Interactive Add-on pop-up | — | Not stated | Adds a Gesture add-on to Reach campaigns (Reach & Frequency, TopView and Auction reach); the Identity toggle makes it a Spark ad or a non-Spark ad. | 2026-12-05 | F735–F737 |
| GMV Max chosen posts `item_list` | Business API: /campaign/gmv_max/create/ and /campaign/gmv_max/update/ | — | Not stated | Lists the authorized or customized TikTok posts to use: required on create for CUSTOM_SELECTION, and each entry needs item_id, spu_id_list, identity_info and video_info (maximum in the limits reference). | 2026-12-18 | F1172, F1175, F1176 |
| GMV Max customized posts `custom_anchor_video_list` | Business API: /campaign/gmv_max/create/ and /campaign/gmv_max/update/ | — | Not stated | Campaign-level customized posts; to be deprecated by January 15th, 2027. Remove a post from both this list and item_list to take it out (maximums in the limits reference). | 2026-12-18 | F1177, F1178, F1179 |
| GMV Max video selection mode `product_video_specific_type` | Business API: /campaign/gmv_max/create/ | AUTO_SELECTION; CUSTOM_SELECTION | Not stated | Required on create for Product GMV Max: AUTO_SELECTION autoselects videos and needs identity_list; CUSTOM_SELECTION needs item_list. UNSET can come back in a response. | 2026-12-18 | F1173, F1174, F1184 |
| Hotel secondary text | Not stated | Custom Label; Rating | Not stated | Custom Label takes the text from Custom_Label_1; with Rating selected, it shows ratings or review information. | 2026-12-05 | F337, F340 |
| Identity | Identity field, when creating an ad | Use TikTok account; TikTok account; Custom Identity; Use other authorized account or post; Use account owned by you | Not stated | Turning it on creates a Spark Ad that uses your linked TikTok account or authorized posts; turning it off creates a Non-Spark In-Feed ad with a Custom Identity. | 2026-12-05 | F447, F478, F482, F504, F626, F709, F710, F717, F722–F725, F728, F796, F811, F814, F835 |
| Identity type `identity_type` | /ad/create/ | CUSTOMIZED_USER; AUTH_CODE; TT_USER; BC_AUTH_TT | Not stated | Sets which identity the ad runs under; BC_AUTH_TT also needs identity_authorized_bc_id. | 2026-12-17 | F924 |
| Industry of Promoted Products | Not stated | E-commerce | Not stated | Selecting E-commerce enables the AI product-detail features of Smart Video. | 2026-12-05 | F810 |
| Instant Page video auto-play with sound | Not stated | — | on | Sets whether videos within an Instant Page play automatically with sound; it is on by default. | 2026-12-05 | F726 |
| Interactive add-ons | Not stated | Gesture; Story Selection; Shake Surprise; Super Like | Not stated | Lists the interactive add-ons that TopView supports. | 2026-12-05 | F249 |
| Marketing account videos | Not stated | — | on by default | Uses videos from authorized marketing accounts under the same store for LIVE GMV Max; the Official TikTok Account must be selected as the LIVE source. | 2026-12-05 | F140–F142 |
| Multi-link ad destination | Not stated | website link; deeplink; product listing page; product description page | Not stated | Sets the destination type for each link in a multi-link ad. | 2026-12-05 | F144 |
| Music source | Music Builder page | For You; Liked; History; Uploaded | Not stated | Sets where the music for an ad comes from on the Music Builder page. | 2026-12-05 | F817 |
| Only show as ads | Ads Manager when creating Spark Ads | on; off | Not stated | Lets a member who can show a post on the TikTok profile and as ads switch it to show only as ads. | 2026-12-05 | F530 |
| Only show in ads | Ad settings | — | Not stated | Keeps the post out of organic placements. | 2026-12-05 | F815 |
| Page category `tiktok_page_category` | /ad/create/ | PROFILE_PAGE; OTHER_TIKTOK_PAGE; TIKTOK_INSTANT_PAGE | Not stated | Required when optimization_goal is PAGE_VISIT; it cannot be updated after creation. | 2026-12-17 | F935 |
| Paid and organic optimization | ad settings page | — | on by default | Adds a destination-link anchor to selected organic posts used as Spark Ads; advertisers using third-party brand safety measurement are opted out automatically. | 2026-12-05 | F149–F153 |
| Potential connections and Others messaging permissions | Not stated | — | Inbox | Sets the messaging permission for potential connections and others. | 2026-12-05 | F221 |
| Preferred video gallery sort | Not stated | — | posted time | Sets how the preferred video gallery sorts its videos. | 2026-12-05 | F635 |
| Preferred videos | Top of the gallery in Autoselect videos mode | — | Not stated | When turned on, the system prioritizes the videos you select as preferred; the count is in the limits reference. | 2026-12-05 | F634, F636 |
| Product GMV Max creative mode | Not stated | AUTO_SELECTION; CUSTOM_SELECTION | Not stated | Sets creative selection for Product GMV Max: automatic from the campaign identities, or custom from selected posts (counts are in the limits reference). | 2026-12-17 | F1016 |
| Promotional music disabled `promotional_music_disabled` | /ad/create/ | true; false | true | Controls whether promotional music is disabled on a Spark Ad; the duet and stitch settings apply only when it is false. | 2026-12-17 | F928 |
| Publish mode | Not stated | Automatic | Automatic | Sets how auto-generated videos are published; Automatic publishes them after generation and moderation. | 2026-12-05 | F35 |
| Recommended Creatives strategies | Not stated | Remix; Hook/Avatar; Music; Caption; Add CTA | Not stated | Lists the strategies Recommended Creatives may use, depending on objective, language and assets. | 2026-12-05 | F172 |
| Require review before use | Recommended tab | — | Not stated | When selected, AI-generated creatives on the Recommended tab go through approval before use. | 2026-12-05 | F27 |
| Resso CTA | Not stated | — | Learn more | Sets the call to action on Resso ads, which is Learn more by default. | 2026-12-05 | F784 |
| Review sort order | Not stated | relevance; most recent | most recent (United States and European Union); relevance (elsewhere) | Sets how customer reviews sort; in the United States and European Union reviews sort by most recent by default, and elsewhere by relevance by default. | 2026-12-05 | F828–F830 |
| Saved carousel assets | Carousels sub-tab of the Creative Library | — | Not stated | Saved carousel assets are chosen at the ad level from the Carousels sub-tab of the Creative Library. | 2026-12-05 | F446 |
| Shop Ads commission rate | Affiliate Collaboration | — | Not stated | Toggle that lets you turn on the Shop Ads commission rate and choose a rate for your ads. | 2026-12-05 | F419 |
| Shop Ads type | Not stated | Store Promotion Ads | Not stated | Sets the Shop Ads type used when the ad is created. | 2026-12-05 | F207 |
| Show through ads only | Ads Manager | — | on | Posts set to Show through ads only no longer appear under the TikTok posts tab in Creative Library, and partners cannot turn the toggle off when creating Spark Ads. | 2026-12-05 | F82, F658, F669–F672 |
| Smart Cover Image Selection | Not stated | — | on | Picks the cover image for carousel ads based on performance. | 2026-12-05 | F448 |
| Smart Creative | Ads Manager | — | Not stated | Lets the advertiser turn off Smart Creative generated creatives in Ads Manager at any time. | 2026-12-05 | F807, F808 |
| Smart+ generated creatives | TikTok Ads Manager | — | Not stated | Smart+ generated creatives can be turned off at any time. | 2026-12-05 | F195 |
| Smart Video style | Not stated | Dynamic; Peaceful | Not stated | Sets the style of the Smart Video. | 2026-12-05 | F771 |
| Smart+ Web ad formats | Not stated | Non-Spark ads; Spark ads; Product Information and ad variation; Display Cards | Not stated | Lists the ad formats for non-catalog Smart+ Web campaigns, including interactive add-ons. | 2026-12-05 | F201 |
| Spark Ads authorization method | Content Suite | Video Request; Account Authorization; Off-Platform Authorization | Not stated | Names how a creator authorized the post for Spark Ads; Content Suite requests defaulted to a 365-day authorization period. | 2026-12-17 | F692 |
| Spark Ads recommendation filters | Spark Ads recommendation page | Country filter; Ads industry filter | Not stated | Adds optional extra filters to the Spark Ads recommendation page. | 2026-12-05 | F707 |
| Standard call-to-action | Not stated | Shop Now; Contact Us; Apply Now; Play Game; Install Now; Get Showtimes; Experience Now; Sign Up; Pre-Order Now; Order Now; Subscribe; Get Tickets Now; Listen Now; Read More; Download; Learn More; Visit Store; Book Now; Watch Now; View Now; Get Quote; Interested | Not stated | Sets the standard call-to-action button text shown on an ad. | 2026-12-05 | F272, F274–F278 |
| Story Selection video source | Not stated | Asset Library; Spark Ad | Not stated | Sets where the main Story Selection video comes from: the Asset Library or a Spark Ad. | 2026-12-05 | F801 |
| Sub-video cover image | Not stated | — | first frame of the video | Sets the cover image for a sub-video; it uses the first frame of the video unless a custom cover is uploaded. | 2026-12-05 | F800 |
| Suggested assets | Not stated | Add upon my approval; Auto-add and notify; Don't Add | Not stated | Sets how suggested assets are handled where approval controls are available. | 2026-12-05 | F439 |
| Thumbnail | Not stated | — | first frame | For an uploaded video with no thumbnail selected, TikTok Ad Network uses the first frame as the thumbnail. | 2026-12-05 | F818 |
| TopView ad format | Not stated | Spark Ads; Non-Spark Ads | Not stated | Sets whether a TopView ad runs as a Spark Ad or a Non-Spark Ad. | 2026-12-05 | F248 |
| TopView link destination | Not stated | web-view pages; TikTok internal pages | Not stated | Sets where a TopView ad can link, to web-view pages or TikTok internal pages such as hashtag, Branded Effect, account and video pages. | 2026-12-05 | F247, F854 |
| Travel card CTA button | Ads Manager campaign settings | — | Not stated | Its button text comes from the Ads Manager campaign settings. | 2026-12-05 | F339 |
| Travel card primary text | Not stated | Discount; Custom Label | Not stated | Stays blank when neither Discount nor Custom Label is selected; Custom Label takes the text from Custom_Label_0. | 2026-12-05 | F341, F342 |
| URL link | Ad creative level | — | Not stated | For Instant Messaging URL, the URL link is entered at the ad creative level. | 2026-12-05 | F655 |
| Use catalog creative | Ad details | — | Not stated | Turning it on makes the carousel editor available, to pick a recommended template and change its background, text and stickers. | 2026-12-05 | F711, F712 |
| Use TikTok account to deliver Spark Ads | Ad tab of the ad creation page | — | Not stated | Toggling it on uses a TikTok account to deliver Spark Ads before an account is connected. | 2026-12-05 | F555 |
| Use TikTok Multilingual tool | Ads generation | — | Not stated | Turns on the Multilingual tool when it is available; it needs a Smart+ campaign type with an objective that supports Smart+. | 2026-12-05 | F713, F714 |
| Vertical video strategy `vertical_video_strategy` | /ad/create/ | UNSET; SINGLE_VIDEO; CATALOG_VIDEOS; CATALOG_UPLOADED_VIDEOS; LIVE_STREAM | Not stated | Sets the vertical video source; it must be UNSET when dynamic_format is DYNAMIC_CREATIVE, and CATALOG_UPLOADED_VIDEOS is allowlist-only. | 2026-12-17 | F927 |
| Video code authorization | Settings menu of each affiliate post in the TikTok app | — | Not stated | Turns on video code authorization for a single affiliate post. | 2026-12-05 | F403 |
| Video selection | Top right of the creative assets menu | Auto-select videos; manual selection; automatic selection; custom selection | Not stated | Auto-select videos explores all existing and future videos with no cap; the page recommends it over manual selection. | 2026-12-05 | F332, F684 |
| Video source | Ad level | affiliate post; TikTok post; Real-time LIVE | Not stated | Sets whether the ad uses an existing TikTok post or Real-time LIVE, which needs no TikTok post before the livestream starts. | 2026-12-05 | F23, F813, F816 |
| Video-to-LIVE creatives | Not stated | — | all available videos | Sets which videos from the selected TikTok account are used as video-to-LIVE creatives. | 2026-12-05 | F327 |
| Voice | Under Voice | Clone; stock voice | Not stated | Clone reuses the original speaker's voice; a stock voice can be picked instead. | 2026-12-05 | F667 |
| Voiceover | Not stated | AI-recommended; Yes | Not stated | A target language must be selected when voiceover is AI-recommended or Yes. | 2026-12-05 | F683 |
| Voting Sticker | Voting Sticker Editor | — | Not stated | Adds a voting topic with two options to a video ad; the editor sets sticker color, display angle, placement and size, and viewers can vote only once. | 2026-12-05 | F731–F734 |

### Ad: App promotion

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| App platform | Not stated | Android; iOS | Not stated | Only one app, either Android or iOS, can be selected per ad. | 2026-12-05 | F565 |
| App promotion ad format | Not stated | Non-Spark Ads; Spark Ads | Not stated | Lists the ad formats for app promotion, for both install and retargeting. | 2026-12-05 | F756 |
| Deeplink type | Not stated | Scheme; App Link; Universal Link | Not stated | Lists the deeplink types supported for retargeting campaigns. | 2026-12-05 | F306 |

### Ad: Catalog and commerce

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| All-products toggle | Not stated | — | off | Sets whether all products are featured; it is off by default for existing Full Shop campaigns, and clicking Apply turns it on. | 2026-12-05 | F492, F494 |
| Automotive display fields `product_display_field_list` | Not stated | DEALER_NAME; MAKE; MODEL; YEAR; MILEAGE; PRICE; SALE_PRICE | Not stated | Chooses up to two fields to show on automotive inventory carousel ads. | 2026-12-17 | F929 |
| Product details | Not stated | All products; Specific products | Not stated | Sets which catalog products the ad features: All products features every product, and Specific products lets you choose a set of products. | 2026-12-05 | F479, F480, F503, F506 |
| Product search by | Not stated | SKU ID; Title; Brand; SPU ID; Product ID | Not stated | Search for catalog video products by SKU ID, Title, Brand, SPU ID or Product ID. | 2026-12-05 | F623 |
| Product Source | Not stated | TikTok Shop | Not stated | For a Video Shopping Ad under the Sales objective, select TikTok Shop as the Product Source. | 2026-12-05 | F344 |
| Product source shop | Product source details section | — | Not stated | Chooses the TikTok Shop that supplies the products for the ad. | 2026-12-05 | F499 |
| Product specific type `product_specific_type` | /ad/create/ | ALL; PRODUCT_SET; CUSTOMIZED_PRODUCTS | Not stated | For catalog video shopping ads, sets which products show: CUSTOMIZED_PRODUCTS uses sku_ids and PRODUCT_SET uses item_group_ids or product_set_id. | 2026-12-17 | F926 |
| Shopping ads deeplink type `shopping_ads_deeplink_type` | /ad/create/ | NONE; CUSTOM; SHOPPING_ADS | NONE | Sets the deeplink type used for shopping ads. | 2026-12-17 | F940 |
| Shopping ads fallback type `shopping_ads_fallback_type` | /ad/create/ | DEFAULT; CUSTOM; SHOPPING_ADS | Not stated | Sets the fallback type used for shopping ads. | 2026-12-17 | F940 |
| Catalog creative auto-selection `catalog_creative_toggle` | /smart_plus/ad/create/ | true; false | false (valid only when catalog_enabled is true at campaign level) | Turns on auto-selection of creatives from your catalog; valid only when catalog_enabled is true at campaign level. | 2026-12-18 | F1143 |

### Ad: Measurement and events

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Ad tracking fields | /ad/create/ | — | Not stated | Attaches tracking pixel, app, offline event set and message event set IDs, plus impression and click tracking URLs, to the ad. | 2026-12-17 | F945 |
| App events | Tracking section of the ad | — | Not stated | Selecting your app next to App events enables app event tracking. | 2026-12-05 | F566 |
| Supported macros | Not stated | IDFA; GAID; IP; SL; UA; PLACEMENT; CALLBACK_PARAM; CALLBACK_URL; CAMPAIGN_NAME; CAMPAIGN_ID; AID_NAME; AID; CID_NAME; CID | Not stated | Lists the macros TikTok supports. | 2026-12-05 | F208 |
| Third party setting | Third party setting module on the ad creation page | — | Not stated | Holds the app's Default Impressions Tracking URL and Tracking URLs. | 2026-12-05 | F666 |
| Tracking URL | Events Manager | — | Not stated | Lets you set up a campaign's tracking URL directly in Events Manager. | 2026-12-05 | F154 |
| URL parameter macros | Not stated | — | Not stated | Placeholder macros (for example __CAMPAIGN_NAME__, __CAMPAIGN_ID__, __PLACEMENT__) that are filled into URL parameter values. | 2026-12-17 | F934 |
| UTM parameters `utm_params` | /ad/create/ | — | Not stated | Adds UTM key-value pairs to the ad URL (for example utm_source and utm_medium); the utm keys are case-sensitive. Pair counts are in the limits reference. | 2026-12-17 | F860, F861, F933 |
| Pixel advanced matching on update `advanced_matching_fields` | /pixel/update/ | phone_number; email | true | Manual Advanced Matching on an existing pixel applies only to pixels generated through partner integrations, not to manually configured pixels. | 2026-12-18 | F1140 |

### Ad: Other

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Ad authorization toggle | video settings | — | Not stated | Turning off the ad authorization toggle ends TikTok's licence to Project Content after the initial 2-year period; otherwise it renews automatically for further 2-year periods. | 2026-12-05 | F846, F847 |
| Automated chat | Not stated | — | automated chat flow | Lets you choose response types, such as collecting user contacts; choosing the Leads goal makes the automated chat flow the default. | 2026-12-05 | F608, F609 |
| Brand safety post-bid partner | /ad/create/ | DOUBLE_VERIFY; IAS; ZEFR | Not stated | Sets the post-bid brand safety verification partner for the ad; the response also shows UNSET. | 2026-12-18 | F946 |
| Bulk Edit fields | Not stated | Ad Status; Name; Creative; Text; Destination Link | Not stated | Sets which ad fields can be changed in bulk with Bulk Edit. | 2026-12-05 | F72 |
| Instant Form | Destination section | — | Not stated | An Instant Form is created or attached at the ad level after the ad group is set up. | 2026-12-05 | F797 |
| Viewability post-bid partner `viewability_postbid_partner` | /ad/create/ | MOAT; DOUBLE_VERIFY; IAS; ZEFR | Not stated | Sets the post-bid viewability partner; TikTok recommends MOAT over vast_moat_enabled; the response also shows UNSET. | 2026-12-18 | F946 |
| Upgraded Smart+ ad status `operation_status` | /smart_plus/ad/create/ | ENABLE; DISABLE | ENABLE | Sets whether the ad is on when created. | 2026-12-18 | F1141, F1147 |
| Upgraded Smart+ AI-generated disclosure `aigc_disclosure_type` | /smart_plus/ad/create/ | SELF_DISCLOSURE; NOT_DECLARED | NOT_DECLARED (valid only when identity_type is CUSTOMIZED_USER) | Declares AI-generated content on the ad; NOT_DECLARED is the default. | 2026-12-18 | F943, F1141 |
| Ads-only mode `dark_post_status` | /smart_plus/ad/create/ | ON; OFF | ON (valid only for Spark Ads Push) | Valid only for Spark Ads Push; ON limits your posts to paid traffic. | 2026-12-18 | F1142 |

## Tools level


### Tools: Ads and creative

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Add avatar | Narration tab | — | Not stated | Checking Add avatar makes TikTok generate an auto-selected avatar. | 2026-12-05 | F472, F475 |
| Ads objective filter | Spark Ads recommendation page | Awareness; Conversion | Not stated | Filters the Spark Ads recommendations by Awareness or Conversion objective. | 2026-12-05 | F708 |
| Authorization period | Content Suite | — | 365-day authorization period | Spark authorization requests in Content Suite default to this period. | 2026-12-05 | F690 |
| Auto Mode toggle | Not stated | Manual; Auto | Not stated | Switches the mode between Manual and Auto; switch before starting a new chat to use Auto Mode. | 2026-12-05 | F682 |
| Auto-fix | Not stated | copyright detection; dimension fix; resolution fix | Not stated | Auto-fix checks ad creatives for these issues; dimension fix is available only for non-Spark Ads, and a copyright fix notification can be ignored if you hold the music usage rights. | 2026-12-05 | F678–F681 |
| Automation setting | Not stated | Auto-add; Review before adding; Don't add | Not stated | Sets whether each Recommended Group is added automatically, reviewed before adding, or not added. | 2026-12-05 | F251, F252 |
| Auto-sync | Not stated | — | off | Videos authorized in Content Suite within TikTok One do not sync automatically unless it is turned on. | 2026-12-05 | F691 |
| Avatar | Avatar tab | — | Not stated | After narration is generated, you can pick other avatars and edit your avatar in this tab. | 2026-12-05 | F473 |
| Crop | video editor | custom; 9:16; 1:1; 16:9 | Not stated | Sets the crop option for a video in the video editor. | 2026-12-05 | F542 |
| Dreamina Seedance model | model dropdown after selecting the video generation function | Fast; Mini; Standard | Standard | Sets which Dreamina Seedance model generates the video; the models available depend on access tier. | 2026-12-05 | F237–F242 |
| Effects | Effects option in the TikTok Ads Manager Video Editor | — | Not stated | Lets you choose video effects in the TikTok Ads Manager Video Editor. | 2026-12-05 | F428 |
| Full Screen toggle | top right corner of the media track in the video editor | — | Not stated | Toggles the full-screen setting of a media track in the video editor. | 2026-12-05 | F541 |
| Mask options | Mask options panel on the back side | — | Not stated | Sets avatar size, shape and background style. | 2026-12-05 | F474 |

### Tools: Audiences and data

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Audience Controls | Tools tab under the Settings section | Custom; Lookalike | deselect the age range below the Audience Controls minimum age | Sets audience exclusions and minimum age; new ads prefill from these settings and can be overridden during campaign creation. | 2026-12-05 | F600–F603 |
| Audience type | Not stated | ENGAGEMENT; APP; PIXEL; LEAD_GENERATION; TIKTOK_SHOP; ENGAGEMENT_ORGANIC_VIDEO; ENGAGEMENT_LIVE_VIDEO; OFFLINE | Not stated | Sets the type of audience, which indicates its source of data. | 2026-12-17 | F1040 |
| Auto-refresh | Not stated | — | turned on by default | Refreshes the Custom Audience automatically; it can be turned on when the audience is created and is on by default for audiences created with Reach and Frequency. | 2026-12-05 | F391, F400, F401, F415, F457, F470 |
| Autorefresh | Not stated | — | on | Refreshes the lead generation Custom Audience automatically; it is on by default. | 2026-12-05 | F742 |
| `calculate_type` | Not stated | FIRST_SHA256; FIRST_MD5; EMAIL_SHA256; PHONE_SHA256; IDFA_SHA256; IDFA_MD5; GAID_SHA256; GAID_MD5; MULTIPLE_TYPES | Not stated | Sets the encryption type of identifiers in a customer file; MULTIPLE_TYPES is File API only. | 2026-12-17 | F1041 |
| Custom audience type | Not stated | Lead Generation; Engagement; App Activity; Website; Traffic; Challenge; Premium Audience; Business Account | Not stated | Sets which custom audience type Audience Insights works with. | 2026-12-05 | F261 |
| Custom insights | Not stated | industry or topic; predicted age; predicted gender; device language; geographic region | Not stated | Lets advertisers select the target audience by industry or topic, predicted age, predicted gender, device language and geographic region. | 2026-12-05 | F92 |
| Encryption method | Not stated | MD5; SHA256 | Not stated | Sets the encryption used for uploaded audience content, which must be all uppercase or all lowercase before encryption. | 2026-12-05 | F402 |
| Event posted back | Not stated | — | Install | Sets which event is posted back for App Activity audiences; Install is posted back by default unless another event is configured. | 2026-12-05 | F469 |
| Exclude People | Exclude People | — | Not stated | Lets you exclude people from an engagement audience by entering the engagement type, time period and Ad Group ID. | 2026-12-05 | F413 |
| Include (lead generation Custom Audience) | Include section of a lead generation Custom Audience | — | Not stated | Sets the engagement type and time period that define who is included in the lead generation Custom Audience. | 2026-12-05 | F741 |
| Linking method | Not stated | phone/email/username; QR code | Not stated | Sets how to log in when linking for Business Account Audiences. | 2026-12-05 | F438 |
| Lookalike Audience device users | Tools tab, then Audience Manager | Android users; iOS users; both | Not stated | When creating a Lookalike Audience, sets whether it includes Android users, iOS users, or both. | 2026-12-05 | F385, F386 |
| Lookalike audience size | Not stated | Narrow; Balanced; Broad; NARROW; BALANCED; BROAD | Not stated | Sets the size of a lookalike audience; a manual refresh keeps its size and the auto-refresh schedule. | 2026-12-17 | F750, F753, F1042 |
| Lookalike system | Not stated | ALL; IOS; ANDROID | Not stated | Sets which system the lookalike audience is built for. | 2026-12-17 | F1042 |
| Lookback window (Business Account Audience) | Not stated | 7; 14; 30; 60; 90; 180 | Not stated | Sets the lookback window for a Business Account Audience. | 2026-12-05 | F361, F414 |
| Lookback window (`retention_days`) | Not stated | 7; 14; 30; 60; 90; 180 | Not stated | Sets the lookback window used to build the lookalike audience. | 2026-12-17 | F1042 |
| MAID header | Not stated | MAID; MAID_MD5; MAID_SHA 256 | Not stated | Sets the MAID header type for uploaded device IDs, which use GAID for Android or IDFA for iOS. | 2026-12-05 | F449 |
| Shop Activity action window | Not stated | 7; 14; 30; 60; 90; 180 | Not stated | Sets how recent the shop actions are for a Shop Activity audience. | 2026-12-05 | F392 |
| Source Custom Audience | Not stated | Contain; Omit | Not stated | Contain includes the source Custom Audience so ads show to both the Lookalike and Custom Audience; Omit excludes it so ads show only to the Lookalike Audience. | 2026-12-05 | F387, F388 |
| Website Traffic audience | Include | — | Not stated | Sets the event type, time period and pixel that define a Website Traffic audience. | 2026-12-05 | F456 |

### Tools: Catalog and commerce

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Add products (Streaming Ads catalog) | Not stated | Manually Add; Data Feed Schedule; Upload File; Manual; Data Feed; File Upload | Not stated | Sets how products are added to a Streaming Ads catalog; Data Feed Schedule refreshes on a schedule and is recommended for inventory feeds. | 2026-12-05 | F514, F515, F518 |
| Auto-add images | Settings, in Automatic catalog features, in Catalog Manager | — | on | Adds eligible publicly available product-page images to the catalog; turning it off lets you keep or remove previously added images. | 2026-12-05 | F300–F304 |
| Automatic product linking | Creative Library, setting icon in the top right corner | — | turned on by default | Automatic product linking in the Creative Library can be turned off at any time. | 2026-12-05 | F162, F163 |
| `availability` | Not stated | in stock; available for order; preorder; out of stock; discontinued | Not stated | Sets the availability status of an O2O item. | 2026-12-05 | F315 |
| availability | Not stated | in stock; available for order; preorder; out of stock; discontinued | Not stated | Catalog field for product availability; it accepts only the listed values. | 2026-12-05 | F368 |
| Catalog Listing Ads | Catalog Manager menu (new catalog); Settings tab of Catalog Manager (existing catalog) | — | Not stated | Turns Catalog Listing Ads on or off, which opts a catalog's products in or out of listing ads in select markets. | 2026-12-05 | F838–F841 |
| Catalog product source | Not stated | manually; data feed schedule; file upload | Not stated | Sets how catalog products are added: manually, by data feed schedule, or by file upload. | 2026-12-05 | F561 |
| Catalog rule option | Not stated | Save and apply; Apply now and to future upload | Not stated | Sets how a catalog rule applies: Save and apply covers every later catalog update; Apply now and to future upload covers the latest catalog and all future updates. | 2026-12-05 | F389, F390 |
| Category | Trending reports | — | Google Category | Sets the product category in trending reports; it uses the Google Category from your catalog by default. | 2026-12-05 | F78 |
| `condition` | Not stated | EXCELLENT; GOOD; FAIR; POOR; OTHER | Not stated | Sets the item condition; accepts the listed values. | 2026-12-05 | F314 |
| `content_type` | Not stated | vehicle; product; product_group | Not stated | Sets whether content_id is a sku_id (product) or an item_group_id (product_group). | 2026-12-17 | F318, F1055, F1069 |
| Data feed URL | Not stated | http; https; ftp; sftp | Not stated | Sets the protocol of the data feed URL; password-protected URLs need login details. | 2026-12-05 | F516 |
| Enhanced Catalog Review (ECR) | Not stated | — | on | Turns off automatically when available products fall below a set threshold; it is on by default for a newly created catalog. | 2026-12-05 | F785, F786 |
| `fuel_type` | Not stated | DIESEL; ELECTRIC; FLEX; GASOLINE; HYBRID; OTHER | Not stated | Sets the vehicle fuel type; accepts the listed values. | 2026-12-05 | F311 |
| Industry | Not stated | Auto - Inventory; Auto - Model; Flight; Hotel; Destination (beta) | Not stated | Sets the industry when creating an automotive or travel catalog. | 2026-12-05 | F513, F517 |
| `price` | Not stated | — | USD | Price is a cost followed by an ISO currency code with a space, and must match the catalog's default currency. | 2026-12-05 | F310, F313 |
| Price currency | Not stated | — | follows the catalog's target country by default | Sets the price currency of catalog products; by default it follows the catalog's target country. | 2026-12-05 | F369 |
| Product Set product search | Not stated | SKU ID; SPU ID; Title; Brand; Product ID | Not stated | When manually selecting Product Set products, sets which field is used to search for them. | 2026-12-05 | F769 |
| Product source settings (display rules and upload schedule) | Settings tab of a product source | — | Not stated | Holds the display rules and the upload schedule for a product source. | 2026-12-05 | F560 |
| `vehicle_type` | Not stated | — | car_truck | Defaults to car_truck when no value is supplied; accepts the listed vehicle types. | 2026-12-05 | F312 |

### Tools: Leads

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Auto lead capture | Leads Center in Ads Manager | — | Not stated | When enabled, captured responses appear in real time in Leads Center in Ads Manager. | 2026-12-05 | F48 |
| Consent checkbox | Privacy section | Optional; required | required | Sets whether the consent checkbox is required; it is required by default, so people cannot submit an Instant Form without checking it. | 2026-12-05 | F484, F486 |
| Custom Columns | Instant form tab | — | Not stated | Chooses which Instant Form metrics are displayed. | 2026-12-05 | F316, F317 |
| Custom component | Add component at the bottom of the Content tab | — | Not stated | Adds a custom component to a lead form during creation; there are 8 custom component types to choose from. | 2026-12-05 | F124, F125 |
| Custom disclaimer | Privacy | — | Not stated | Turning on Custom disclaimer lets you add your own consent text. | 2026-12-05 | F485 |
| Custom question type | Not stated | Short Answer; Multiple Choice; Appointment Scheduling; Conditional Answer; Image Question | Not stated | Sets the type of each custom question on a blank form. | 2026-12-05 | F216 |
| Form fields | Not stated | Introduction; Name; Phone Number; Email; Country; City | Not stated | Sets which fields the lead form asks potential customers to provide. | 2026-12-05 | F378 |
| Form layout | Tools tab, then Instant page | Card layout; Form Card format | Not stated | Sets the layout of a lead form; the Card layout uses a Welcome Page as its first page and only the Card layout requires it. | 2026-12-05 | F356, F357, F379 |
| Form Type | Not stated | More Volume; Higher Intent | More Volume | Sets the lead form type; Higher Intent adds a review screen and a CAPTCHA after Submit to check the lead is a real person. | 2026-12-05 | F358, F359 |
| Gated content | Final Page tab in the Instant Form Editor | PDF; image | Not stated | Attaches a gated PDF or image to the CTA button on the Thank You page of an Instant Form. | 2026-12-05 | F429–F431 |
| Instant Form custom question type | Instant Form builder | Short Answer; Multiple Choice; Appointment Scheduling; Image Select Question; Conditional Answer; Business Locator question | Not stated | Adds a custom question to the form; one Multiple Choice or Image Select question can be a Qualifying Question that sorts leads with a preference tag. | 2026-12-17 | F3 |
| Instant Form personal information category | Instant Form builder | Contact information; User information; Demographics; Work information; National ID number; Date of birth | Not stated | Chooses which kinds of personal information the form asks for. | 2026-12-17 | F5 |
| Instant Form template | Instant Form builder | Simple Form; Rich Content Form; Question Card; Blank Form | Not stated | Sets the form layout; Logic Settings let an answer lead to Go to the next question, Complete all custom questions or Exit Form. | 2026-12-17 | F4 |
| Klaviyo list | Choose the Klaviyo list section | — | Not stated | Leads are synced into an existing Klaviyo list chosen in this section. | 2026-12-05 | F546 |
| Lead access status | Not stated | Unread and not downloaded; Read or downloaded | Not stated | Shows whether a lead has been read or downloaded. | 2026-12-05 | F747 |
| Lead download time range | Leads Center | — | Not stated | Lets you download leads for a selected time range. | 2026-12-05 | F262 |
| Lead qualification filter | Not stated | Preferred lead; Not-preferred lead; Other | Not stated | Filters leads by qualification: preferred, not-preferred or other. | 2026-12-05 | F745 |
| Lead status | Not stated | Raw; Contacted; Qualified; Converted; Unqualified | Not stated | Shows the status of each lead, from Raw through to Converted or Unqualified. | 2026-12-05 | F746 |
| Leads Center filters | Leads Center | lead status; customized labels; Instant Form ID; assignee; time | Not stated | Lets the advertiser filter leads in Leads Center by lead status, customized labels, Instant Form ID, assignee and time. | 2026-12-05 | F845 |
| Logic Settings | Not stated | Go to the next question; Complete all custom questions; Exit Form | Not stated | Sets the action that follows an answer on custom questions; once enabled, the question order can no longer be changed. | 2026-12-05 | F128, F130, F133 |
| One-click CRM integration | Not stated | signal postback only; lead export only | Not stated | Sends signal info from the CRM to Ads Manager, or lead info from Ads Manager to the CRM, depending on the option chosen. | 2026-12-05 | F146, F147 |
| Personal information fields | Not stated | first name; last name; name; company name; job title; work email; work phone number; phone number; email; address; country; province/state; city; postal/zip code | Not stated | Lists the personal, work and contact fields available in the Personal Information section of a form. | 2026-12-05 | F126, F127, F134 |
| Qualifying Question | Not stated | — | Not stated | A toggle on a custom multi-choice or image question, with a Preference tag chosen for each answer; only one Multiple Choice question can be the qualifying question on an Instant Form. | 2026-12-05 | F129, F131, F132 |
| Question format | Not stated | multiple choice; open-ended | Not stated | Sets whether automated chat questions are multiple choice or open-ended, arranged in a fixed sequence. | 2026-12-05 | F46 |
| Question type | Not stated | simple text questions; contact information collection; business info sharing messages | Not stated | Sets the type of each automated chat question: simple text, contact information collection or business info sharing. | 2026-12-05 | F47 |
| Subscriber Key | Salesforce setup | — | Not stated | Choose the Subscriber Key to link the lead form to a new data extension. | 2026-12-05 | F550 |
| TikTok data fields | Not stated | — | auto-mapped | Fields collected from the selected forms are auto-mapped by default and should be reviewed. | 2026-12-05 | F633 |

### Tools: Measurement and events

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Attribution Source | Not stated | MMP | Not stated | Sets the attribution source; select MMP as the Attribution Source to use AppsFlyer as the source of truth. | 2026-12-05 | F333, F334 |
| `attribution_share` | Not stated | 0.0; 0.5; 1.0 | Not stated | Sets the share of credit TikTok should get for a conversion; attribution_value is the conversion value multiplied by this share. | 2026-12-17 | F1058, F1059 |
| `att_status` | Not stated | AUTHORIZED; DENIED; NOT_DETERMINED; RESTRICTED; NOT_APPLICABLE | Not stated | Gives the tracking authorization status of an iOS app event; if DENIED, personal data such as email or phone is not used for user-level matching. | 2026-12-17 | F1053 |
| `auto_tracking` | /offline/create/ | — | Not stated | When true, new campaigns created afterwards under the ad account use the Offline Event Set for ad data connection and attribution. | 2026-12-17 | F1066, F1067 |
| Browser and Server Events | Not stated | Browser only; Browser and Server | Browser and Server | Sets whether Cafe24 integration events are sent from the browser only or from the browser and server. | 2026-12-05 | F225, F226 |
| Conversion Insights | Not stated | — | Overview page | Opening Conversion Insights shows the Overview page. | 2026-12-05 | F294 |
| Conversion tracking window | Not stated | — | 7 days after a click or 1 day after a view | Install or first-open conversions count for 7 days after a click or 1 day after a view by default, and in-app conversions for 90 days after install or app open. | 2026-12-05 | F175 |
| CRM event set setup method | Events Manager | Manual setup | Not stated | Chooses the setup method when connecting a CRM event set. | 2026-12-05 | F551, F570 |
| `currency` | Not stated | USD; EUR; GBP; JPY; SGD | Not stated | Sets the ISO 4217 currency code of the event value; recommended for revenue events. | 2026-12-17 | F1054, F1056 |
| Custom conversion | Events Manager under the Tools tab, in the Management section | — | Not stated | A saved custom conversion for app campaigns can be chosen as the optimization goal when setting up a campaign. | 2026-12-05 | F89–F91, F95 |
| `customer_type` | Not stated | new; returning | Not stated | Sets whether the customer is new or returning in the event properties; used for app and web events. | 2026-12-17 | F1057 |
| Enhanced data postback | Events Manager settings | — | Not stated | Collects page data only if the App Events SDK is version 1.4.0 or later and the toggle is on; it can be turned off or back on at any time. | 2026-12-05 | F100–F102 |
| `event` | /event/track/ | AddPaymentInfo; AddToCart; AddToWishlist; ApplicationApproval; CompleteRegistration; Contact; CustomizeProduct; Download; FindLocation; InitiateCheckout; Lead; Purchase; Schedule; Search; StartTrial; SubmitApplication; Subscribe; ViewContent | Not stated | Names the event sent to Events API 2.0; names are case-sensitive, and custom event names are also allowed for web, app and CRM events. | 2026-12-17 | F1047, F1050, F1070–F1073 |
| `event` (app events) | Not stated | AchieveLevel; AddPaymentInfo; AddToCart; AddToWishlist; Checkout; CompleteTutorial; CreateGroup; CreateRole; GenerateLead; InAppADClick; InAppADImpr; InstallApp; JoinGroup; LaunchAPP; LoanApplication; LoanApproval; LoanDisbursal; Login; Purchase; Rate; Registration; Search; SpendCredits; StartTrial; Subscribe; UnlockAchievement; ViewContent | Not stated | Names the app event sent through Events API; each name maps to an optimization_event value. | 2026-12-17 | F1074–F1076 |
| `event_id` | Not stated | — | Not stated | A unique value per event used with event_source_id and event to deduplicate the same event; required when web events are sent from both the pixel and Events API. | 2026-12-17 | F1043, F1044, F1047, F1051, F1052 |
| Events API access token | Events Manager | Events Manager; your own developer app | Not stated | Sets where the Events API access token is generated; Events Manager is the recommended way. | 2026-12-17 | F1048 |
| Events Manager data source type | Tools > Events Manager > Get Started or Connect data source | For Web; For App; For Offline | Not stated | Chooses the kind of data connection to create; only one data source can be connected at a time. | 2026-12-17 | F13 |
| `event_source` | `/event/track/` | crm; web; app; offline | Not stated | Sets the source of the event; each source is measured by its own ID, such as a Pixel Code for web events. | 2026-12-17 | F571, F1046, F1049 |
| `event_source_id` | `/event/track/` | — | Not stated | Holds the Pixel Code, TikTok App ID, Offline Event Set ID or CRM Event Set ID that measures the event. | 2026-12-17 | F571, F1046, F1049, F1065, F1068 |
| First Party Cookies | pixel settings | — | true | Must be enabled so TikTok can deduplicate browser and server events using the _ttp cookie; /pixel/create/ sets it to true by default. | 2026-12-18 | F330, F1045, F1129 |
| Freeze time | Not stated | guarantee the 1st postback; guarantee the 1st and 2nd postbacks; guarantee all 3 postbacks | Not stated | Sets how long source_ids stay reserved for paused campaigns; TikTok recommends guaranteeing the 1st postback when pausing. | 2026-12-05 | F319–F321 |
| Offline events | Events Manager | Events API; partner integration; uploaded manually | Not stated | Sends offline events to TikTok through the Events API, a partner integration, or a manual upload. | 2026-12-05 | F145 |
| Pixel event type | Not stated | view content; contact; lead; complete registration | Not stated | Sets which pixel event types can be used for website optimization. | 2026-12-05 | F790 |
| Retargeting activation | Events Manager | — | Not stated | Turning on retargeting in Events Manager lets you publish App retargeting ads and see retargeting event statistics; it cannot be reversed. | 2026-12-05 | F426, F427 |
| SKAdNetwork support | TikTok SDK | — | Not stated | Sets whether the TikTok SDK supports SKAdNetwork; the choice depends on which SDK updates the conversion value and whether a schema is uploaded to Events Manager. | 2026-12-05 | F547–F549 |
| TikTok App ID | MMP dashboard | Android; iOS | Not stated | The MMP dashboard has one TikTok App ID input box per operating system, Android or iOS. | 2026-12-05 | F543 |
| Unattributed events | MMP dashboard | — | Not stated | Must be turned on in the MMP dashboard to pass unattributed events back to TikTok. | 2026-12-05 | F412 |
| Pixel name `pixel_name` | /pixel/create/ | — | Not stated | Names the pixel; the name must be unique, cannot contain emojis and has a character limit, and TikTok recommends a name that matches your website and one pixel per website. | 2026-12-18 | F1124 |
| Pixel category `pixel_category` | /pixel/create/ | ONLINE_STORE; FILLING_FORM; CONTACTS; LANDING_PAGE; CUSTOMIZE_EVENTS | CUSTOMIZE_EVENTS | Sets the pixel data connection category when passed; it no longer decides which events the pixel can measure and is to be deprecated. | 2026-12-18 | F1125 |
| Manual Advanced Matching `advanced_matching_fields` | /pixel/create/ | phone_number; email | true | Turns on matching with the phone number and email that your site sends; each takes true or false. | 2026-12-18 | F1126 |
| Automatic Advanced Matching `automatic_advanced_matching_fields` | /pixel/create/ | phone_number; email; name; address; external_id | false | Lets the pixel use customer details it collects, such as email, name and phone number, to improve match rates; each field takes true or false. | 2026-12-18 | F1127 |
| Expanded data sharing `enable_expanded_data_sharing` | /pixel/create/ | true; false | true | Lets the pixel collect page content, visitor actions and website performance data; you can see what is collected in TikTok Pixel Helper. | 2026-12-18 | F1128 |
| First party cookies `enable_first_party_cookies` | /pixel/create/ | true; false | true | Allows the system to share data from your website's first-party cookies with TikTok to improve measurement. | 2026-12-18 | F1129 |
| Brand Safety Hub settings (inventory filter tier) | /tiktok_inventory_filters/update/; /tiktok_inventory_filters/get/ | EXPANDED_INVENTORY; STANDARD_INVENTORY; LIMITED_INVENTORY; NO_BRAND_SAFETY | Not stated | Sets the account-level inventory filter tier for the For You, Following, Profile Page and Search feeds; the get call can also return NO_BRAND_SAFETY (full inventory), and neither page names a default tier. The settings apply to future Smart+ Campaigns but not to regular campaigns made with /campaign/create/. | 2026-12-18 | F1130, F1131, F1132, F1133 |
| Brand Safety Hub objectives `cover_all_ad_objectives` | /tiktok_inventory_filters/update/ | true; false | Not stated | true applies the settings to all objectives; false applies them only to Reach, Video Views and Community Interaction; once true it cannot be set back to false. | 2026-12-18 | F1134 |
| Category exclusion and vertical sensitivity `category_exclusion_ids` and `vertical_sensitivity_id` | /tiktok_inventory_filters/update/ | — | Not stated | Valid only with the Standard or Limited inventory tier; pass them together with brand_safety_type; vertical sensitivity is not available for some objectives. | 2026-12-18 | F1135 |

### Tools: Placements and brand safety

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Brand safety settings | In Business Center | — | Not stated | Can be set up in Business Center and applied to several ad accounts; ad group settings can override account-level controls. | 2026-12-05 | F64, F65 |
| Comments Manager | Tools > Comments, or Campaigns > ad group > three dots > Comments | — | Not stated | Lets you view, reply to, like, block, export, hide and filter comments on your ads; a Blocked Word list hides comments that contain the listed words. | 2026-12-17 | F10 |
| Inventory Filter tier | Business Center | Limited Tier; Standard Tier | Not stated | Sets the brand safety tier applied by TikTok Inventory Filter; TikTok uses reasonable efforts, not guarantees, to keep ads away from content that conflicts with the selection. | 2026-12-05 | F227, F234, F537, F842, F843 |
| Media transparency report | Tools, then TikTok Ad Network brand safety (or Pangle brand safety for some advertisers) | — | Not stated | Opens the media transparency reports for brand safety. | 2026-12-05 | F420 |
| Profile Feed Exclusion List | Ads Manager under Tools, Settings, Brand safety hub | — | Not stated | Sets the Profile Feed Exclusion List, which is found in the brand safety hub. | 2026-12-05 | F164 |
| Video exclusion list | Tools, then Settings, then Brand safety hub in Ads Manager | — | Not stated | Holds the video exclusion list, found under Exclusion List on the left of the brand safety hub, Videos tab. | 2026-12-05 | F257, F258 |

### Tools: Reporting

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Conversion Insights filter | Not stated | ad impression time; real time | ad impression time | Sets the time basis for Conversion Insights: ad impression time, or real time for when the actual event happens. | 2026-12-05 | F28 |
| `enable_report_title_translation` | Not stated | — | false | Controls whether column titles are translated; TikTok advises keeping it false so code does not depend on translated titles. | 2026-12-17 | F1010 |
| `filter_type` (synchronous report) | Not stated | BETWEEN; CONTAIN_ANY_OF; IN; NOT_IN; MATCH; GREATER_EQUAL; GREATER_THAN; LOWER_EQUAL; LOWER_THAN | Not stated | Sets the comparison used by a report filter; field_name, filter_type and filter_values are given together. | 2026-12-17 | F1064 |
| `metrics` | Not stated | — | spend and impressions | Sets the metrics returned; with several advertisers, currency, timezone and advertiser_id are added to the metrics. | 2026-12-17 | F1060, F1061 |
| `query_lifetime` | Not stated | — | false | Returns lifetime metrics and ignores start_date and end_date; not supported for time, audience or country_code breakdowns or Business Center reports. | 2026-12-17 | F1062 |
| Real-time columns | Custom Columns in Ads Manager | — | Not stated | Shows data by when events occurred. | 2026-12-05 | F174 |
| Report status filter `campaign_status`, `adgroup_status` and `ad_status` | Not stated | STATUS_NOT_DELETE; STATUS_ALL | STATUS_NOT_DELETE | Sets which item statuses synchronous basic reports return; deleted items need the filter set to STATUS_ALL. | 2026-12-17 | F886 |
| Shop Ads reporting template | Custom Columns dropdown | — | Not stated | The Shop Ads reporting template is selected from the Custom Columns dropdown. | 2026-12-05 | F879 |
| `sort_type` | Not stated | ASC; DESC | DESC | Sets the sort direction of the report; must be given together with sort_field. | 2026-12-17 | F1063 |

### Tools: Other

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Actions for selected drafts or ads | Not stated | Pause; Enable; Delete; Edit name; Edit budget; Replace negative keywords; Edit PO number | Not stated | Lists the actions that can be applied to selected drafts or ads. | 2026-12-05 | F98 |
| Ad type to preview | Tools tab at the top of TikTok Ads Manager | in-feed; search feed; TopView | Not stated | Sets which ad type the Ad Preview Tool shows: in-feed, search feed or TopView. | 2026-12-05 | F14, F15 |
| Automated rule notifications | Rule settings | Notify Me; Also notify me if conditions aren't met | Not stated | Emails Business Center members when the conditions are met, and optionally at every run; the timezone converter for Custom or Once defaults to the account's timezone. | 2026-12-17 | F9 |
| Automated Rule on/off | On/Off column | — | Not stated | Turns an Automated Rule on or off. | 2026-12-05 | F558 |
| Automated rule run frequency | Rule settings | Continuously; Custom; Once | Not stated | Continuously and Custom check every 30 minutes (Custom on chosen days and times); Once runs at a set date and time, then turns itself off. | 2026-12-17 | F8 |
| Automated rule template | Automated rules | Create a custom rule; Schedule delivery; Unlock potential; Enhance performance; Control budget; Control cpa; Get conversions; Boost high performing Maximum Results ads; Boost well performing Target Cost per Result ads | Not stated | Starts a rule from a template or from scratch; the rule then runs its conditions and an action. | 2026-12-17 | F7 |
| Automatic messages | Business Suite | welcome message; suggested questions; keyword reply; chat prompts | Not stated | Four automatic messages are available, and each must be toggled on before it can be set up. | 2026-12-05 | F604, F605 |
| Comments | Tools menu | Comments; Comments Manager | Not stated | Opens comment management from the Tools menu; replying to Spark Ad comments requires authorization to use the business identity that created the ad. | 2026-12-05 | F715, F716 |
| Rule actions | Rules Management page | — | Not stated | Sets the actions that an Automated Rule will take. | 2026-12-05 | F559 |
| Source filter | TikTok posts tab | Branded Buzz | Not stated | Filters the TikTok posts tab to show synced Branded Buzz videos. | 2026-12-05 | F665 |
| Split test | Experiment manager | — | Not stated | Split tests run at campaign level in the current Alpha and can be created from existing campaigns; start dates, durations and settings can be changed. | 2026-12-05 | F202–F205 |
