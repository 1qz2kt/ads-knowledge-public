# TikTok Ads settings reference

Facts read on: 2026-12-05 to 2026-12-17 · Tags: see [README](../README.md#evidence-tags)

The settings in TikTok Ads Manager, the tools around it and the Marketing API, one row each where a recorded fact gives a place, a choice or a default: the level, where it is, the choices, the default and what it changes. Use this page to find a control and its choices. Use the numbered modules to decide what to choose. For numeric limits (minimum budgets, text lengths, file sizes) see the limits reference once it is published (card T-04); this page does not repeat them.

## How to read it

- **A language model sorted these rows from recorded help-page and developer-page facts.** No person wrote or checked a row against a screen. No row was seen on screen: this page read no account screen. Every row comes from TikTok's Business Help Center or its Marketing API documentation.
- Every row is `[M]`: it comes from TikTok's own pages.
- **Level** is the heading the row sits under: account (account, billing, payments, users, Business Center), campaign, ad group (budget, schedule, bidding, optimization, targeting, placements, delivery), ad (creative, identity, text, tracking), or tools (Events Manager, catalogs, audience library, lead forms, creative tools, reports, and other screens outside the campaign tree). The model chose the level and the section from the wording of the facts, and a script did not check them.
- **Where** is a place, path, endpoint or request field only where a recorded fact says so. **Not stated** means no recorded source names a place, not that there is none.
- **Options** are the named choices the sources give, in their words (API values in capitals as the documentation shows them). A dash means they name none: the control may be a switch or a box to type in.
- **Default** is filled only where a source says so. **Not stated** means no recorded source names a default, not that there is none.
- **Checked** is the newest day a page behind the row was read. It is not the day TikTok wrote the rule.
- **Source** numbers belong to this page. To see a fact and its address: `python3 research-kit/tools/kb_query.py --facts tiktok/research/facts.jsonl --cite settings F1`

## What it does not do

- It is not every control TikTok has. It holds the settings that a recorded fact names with a place, a choice or a default, from the modules on campaign structure, bidding and budget, audiences, creative, catalog and commerce, leads, app promotion, measurement, awareness and reach, traffic and engagement, placements and brand safety, and administration. Developer pages were read only in part, and no help page was added for settings the recorded facts miss, so some controls (for example some targeting dimensions and their choices) are absent or thin.
- It leaves out result metrics, report columns, numeric limits, prerequisites, one-off actions and the settings of third-party tools.
- Rows were merged by name within a level, but a control may still appear twice under different names where two pages name it differently, and API parameters may sit beside the screen setting they match.
- A script checked that every option appears in a fact the row cites, that every default comes from a fact that calls it a default, and that every number is in a cited fact. It cannot check the wording of "What it changes" or the level, so before a decision that costs money, read the fact and TikTok's current page.
- TikTok renames and moves controls often, and its developer pages announce removals (for example, manual-flow campaign creation for some objectives through the API ends on 1 January 2027 per the developer breaking-changes page; see the modules).

## Contents

| Level | Section | Rows |
|---|---|---|
| Account | [Billing and access](#account-billing-and-access) | 38 |
| Account | [Placements and brand safety](#account-placements-and-brand-safety) | 3 |
| Account | [Other](#account-other) | 10 |
| Campaign | [Budget and bidding](#campaign-budget-and-bidding) | 12 |
| Campaign | [Campaign setup](#campaign-campaign-setup) | 36 |
| Campaign | [Catalog and commerce](#campaign-catalog-and-commerce) | 7 |
| Campaign | [Measurement and events](#campaign-measurement-and-events) | 3 |
| Campaign | [Other](#campaign-other) | 4 |
| Ad group | [App promotion](#ad-group-app-promotion) | 8 |
| Ad group | [Audiences and data](#ad-group-audiences-and-data) | 3 |
| Ad group | [Budget and bidding](#ad-group-budget-and-bidding) | 51 |
| Ad group | [Campaign setup](#ad-group-campaign-setup) | 3 |
| Ad group | [Catalog and commerce](#ad-group-catalog-and-commerce) | 8 |
| Ad group | [Leads](#ad-group-leads) | 6 |
| Ad group | [Measurement and events](#ad-group-measurement-and-events) | 17 |
| Ad group | [Placements and brand safety](#ad-group-placements-and-brand-safety) | 31 |
| Ad group | [Targeting and delivery](#ad-group-targeting-and-delivery) | 47 |
| Ad group | [Other](#ad-group-other) | 4 |
| Ad | [Ads and creative](#ad-ads-and-creative) | 122 |
| Ad | [App promotion](#ad-app-promotion) | 3 |
| Ad | [Catalog and commerce](#ad-catalog-and-commerce) | 9 |
| Ad | [Measurement and events](#ad-measurement-and-events) | 8 |
| Ad | [Other](#ad-other) | 6 |
| Tools | [Ads and creative](#tools-ads-and-creative) | 13 |
| Tools | [Audiences and data](#tools-audiences-and-data) | 21 |
| Tools | [Catalog and commerce](#tools-catalog-and-commerce) | 20 |
| Tools | [Leads](#tools-leads) | 24 |
| Tools | [Measurement and events](#tools-measurement-and-events) | 28 |
| Tools | [Placements and brand safety](#tools-placements-and-brand-safety) | 5 |
| Tools | [Reporting](#tools-reporting) | 19 |
| Tools | [Other](#tools-other) | 8 |

Total: 577 rows.

## Account level


### Account: Billing and access

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| 2-step verification | Enterprise Business Center | — | Not stated | Adds a verification step at login; it must be turned on in TikTok Ads Manager before it can be used to log in. | 2026-12-05 | F65, F91, F662, F663, F753, F758 |
| Account information | Ads Manager under Tools, then Settings, then Account setup | — | Not stated | Shows and lets you edit the account information. | 2026-12-05 | F252 |
| Account type | TikTok Ads Manager or Business Center | Business | Not stated | Philippine B2B customers must select Business as the account type. | 2026-12-05 | F756 |
| ACE Fulfilment Verification | Not stated | Non E-commerce | Not stated | Applies only to e-commerce advertisers; non-e-commerce advertisers select Non E-commerce in the form. | 2026-12-05 | F6 |
| Ad accounts in invoice group | Not stated | All; manual selection | Not stated | Sets which ad accounts an invoice group includes: All or a manual selection. | 2026-12-05 | F551 |
| Ad credit type | Not stated | Free ad credit; Assignable ad credit | Free ad credit in the CNOB region and Assignable ad credit in all other regions | Sets the type of ad credit; the default type depends on the region. | 2026-12-05 | F550 |
| Auto balance recharge | Add balance in Seller Center | — | Not stated | Adds TikTok Shop funds to the ad account balance automatically; choose Disable auto recharge to turn it off. | 2026-12-05 | F596, F597, F600 |
| Autofill | User Settings or Browser Settings | — | Not stated | Autofill can be turned off in User Settings or Browser Settings, including payment and contact information. | 2026-12-05 | F558, F559 |
| Automatic bill payment rule | Payments under Settings, in the Amount due message | — | Not stated | Sets the automatic payment rule for bills; only online payment methods that support automatic payment are accepted. | 2026-12-05 | F601, F602 |
| Billing option | TikTok Business Center under Finance, Payment Management, Settings, Billing Options | manual payment; automatic payment; monthly invoicing; Manual payment; Pre-Pay (Manual Pay); Autopay; Credit Line; Monthly Invoicing | Not stated | Once set to monthly invoicing or automatic payment, the option cannot return to manual payment; allowed changes are manual to automatic, manual to monthly invoicing and automatic to monthly invoicing. | 2026-12-05 | F44–F47, F293, F310–F312, F423, F742, F746–F752, F771, F779–F781, F835 |
| Billing options | Enterprise Business Center | automatic payment; monthly invoicing | Not stated | Lets an Enterprise Business Center upgrade its billing options. | 2026-12-05 | F207 |
| Billing Sharing activation timing | Not stated | right after the Payer's verification; the Buyer's chosen custom date; after-partner-approves | Not stated | Sets when Billing Sharing starts: after the Payer's verification, on the Buyer's chosen custom date, or as soon as the Payer approves under the after-partner-approves option. | 2026-12-05 | F603, F604 |
| Budget cap | TikTok Ads Manager | — | Not stated | Lets accounts on automatic payment or monthly invoicing set a budget cap to control spending. | 2026-12-05 | F46 |
| Business Center billing option | Business Center | Manual Payment; Automatic Payment | Not stated | Deactivating an account requires this option to be Manual Payment or Automatic Payment. | 2026-12-05 | F507 |
| Charges Indicator | Not stated | We Bear | Not stated | When set to We Bear, TikTok bears the charges. | 2026-12-05 | F552 |
| Choose payer | Edit invoice group, under Invoices > Settings | — | Not stated | Changes the payer on an invoice group. | 2026-12-05 | F420 |
| CRM connection permissions | TikTok for Business user settings page | — | Not stated | CRM connection permissions can be managed on this page. | 2026-12-05 | F533 |
| Direct message permissions | TikTok accounts page | — | Not stated | Granted to selected users under Assign new member on the TikTok accounts page. | 2026-12-05 | F532 |
| Email domain allowlist | Enterprise Business Center | — | Not stated | A security option in Enterprise Business Center, set alongside 2-step verification. | 2026-12-05 | F91 |
| Invoices page filter | Finance tab in the left side menu, then Invoices page | Advertiser Account; Campaign ID; Billed to Organization; Invoice Number | Not stated | Filters the invoice list by advertiser account, campaign ID, billed organization or invoice number. | 2026-12-05 | F739, F740 |
| Login code | Not stated | Get login code | Not stated | Organization Accounts are accessed with a login code from the Get login code option instead of a traditional password. | 2026-12-05 | F459 |
| Member permissions | Ads tab, Account Management, Manage Members | — | Not stated | Grants a member permissions to the ad account, shop and TikTok account in Seller Center. | 2026-12-05 | F854 |
| National ID type | National ID field | CPF (Brazil); DNI (Argentina); DNI (Peru); RUT (Chile); CC (Colombia); CI (Ecuador); RFC (Mexico) | Not stated | Lists the ID types that the National ID field supports. | 2026-12-05 | F209 |
| Payment method | Not stated | current method; PayPal; new payment method | Not stated | Sets which payment method is used when adding balance. | 2026-12-05 | F273 |
| Payment methods | Settings next to the Available balance in Business Center Payment management | — | Not stated | Lets the advertiser add payment methods when there is no Payment Portfolio. | 2026-12-05 | F810 |
| PO number | Account Settings, Payment, Settings, then the PO section | — | Not stated | Holds a purchase order number for invoice tracking on monthly invoicing accounts; it can also be added, edited or removed per campaign with the PO Number custom column. | 2026-12-17 | F855–F857, F897 |
| Primary contact and billing info | Tools, Settings, Account setup | — | Not stated | Sets the primary contact and billing information for the account. | 2026-12-05 | F770 |
| Primary payment method | Tools tab at the top, under Settings, then Billing | — | Not stated | Sets the one primary payment method, which is the first one used to pay for ads. | 2026-12-05 | F690, F691 |
| Security options | Business Center | 2-Step Verification; email domain allowlist | Not stated | Sets the Business Center security options, which include 2-Step Verification and an email domain allowlist. | 2026-12-05 | F825 |
| Seller Center Ads tab access permission | Not stated | Shop Owner; Admin; Advertising Manager | Not stated | Needed to see the Seller Center Ads tab; a Business Center admin can grant admin permission to the Seller Center login email to fix an Invalid Permissions error. | 2026-12-05 | F851–F853 |
| Sharing between accounts | Not stated | — | on | Controls sharing between accounts in one Business Center. | 2026-12-05 | F287 |
| Spark Ads partner sharing | Partners tab of the TikTok account, Share with partner | Existing posts; Publish and manage new videos | Not stated | Both options must be turned on to let partners run Spark Ads. | 2026-12-05 | F649, F650 |
| Spending cap | Business Center using Budget Manager | — | Not stated | Sets spending caps for ad accounts. | 2026-12-05 | F143 |
| TikTok account permissions | Not stated | Existing posts; Publish and manage new videos; TikTok account sharing | Not stated | Sets what a member can do with a TikTok account to deliver Spark Ads; Existing posts and Publish and manage new videos must be on for a member to deliver them. | 2026-12-05 | F520–F522 |
| TikTok One online payment | Not stated | credit card; debit card; bank transfer; monthly invoicing | Not stated | Lists payment methods that eligible advertisers may use for TikTok One online payment; availability varies. | 2026-12-05 | F144, F145 |
| TRN, UIN and billing details | Account settings | — | Not stated | Lets advertisers who buy through Ads Manager update TRN, UIN and billing details. | 2026-12-05 | F399 |
| User permissions | Not stated | Admin; Operator | Not stated | While an account is suspended only delivery status can be changed, and Admin and Operator users can still change delivery status of campaigns, ad groups and ads. | 2026-12-05 | F253, F254 |
| VAT number | VAT registration section, during account creation | — | Not stated | Optional VAT number that can change how a transaction is taxed; leave the VAT registration section blank for political, charitable or non-profit purchases. | 2026-12-05 | F404–F406 |

### Account: Placements and brand safety

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Category Exclusion | Not stated | all ad accounts; selected ad accounts | Not stated | Brand-safety category exclusions can apply to all ad accounts or only selected ones; submitted changes override existing settings, and only a Business Center admin can edit it. | 2026-12-05 | F515–F517 |
| TikTok Inventory Filter | Business Center | Expanded; Standard; Limited | Not stated | Sets the inventory filter; changes can apply to all ad accounts or only to selected ad accounts. | 2026-12-05 | F523, F524 |
| Vertical Sensitivity | Business Center settings tab | — | Not stated | Edits Vertical Sensitivity from Additional controls; changes can apply to all ad accounts or only selected ones, and only a Business Center admin can edit it. | 2026-12-05 | F526–F528 |

### Account: Other

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Ad account | gear wheel next to the ad account name | — | Not stated | Sets the ad account a new LIVE GMV Max campaign is created in; you can switch accounts with the gear wheel. | 2026-12-05 | F438 |
| Automatic direct messages | Business Center | welcome message; keyword reply; suggested question; chat prompts | Not stated | Sets up automatic direct messages in Business Center, of four types. | 2026-12-05 | F743 |
| Inbox type | Not stated | Personal Inbox; Professional Inbox | Not stated | Switching to Personal Inbox lets you change messaging permissions to control who can DM you; you can switch back while Professional Inbox access remains. | 2026-12-05 | F651, F652 |
| Industry `industry_id` | /bc/advertiser/create/ | — | Not stated | Replaces the legacy industry field from February 1, 2027 for ad account creation and ad account info; current industries come from /bc/industry/get/. | 2026-12-17 | F874 |
| Join the Beta Tester Program toggle | Tools, then Account setup under Settings, then the Basic information tab | — | Not stated | Switching the toggle on means you accept the Beta Tester Program Terms, but does not guarantee you will be added to a beta test. | 2026-12-05 | F540–F542 |
| Language | Three dots next to your username, then Language | — | Not stated | Sets the language setting for the account. | 2026-12-05 | F424 |
| Negative keywords match type | Not stated | broad match | broad match | Sets the match type applied to account-level negative keywords; broad match is the default. | 2026-12-05 | F621 |
| Only show as ads | Not stated | Only show as ads; Show on TikTok profile and as ads | Not stated | Sets how Spark Ads from linked accounts are shown; members given Only show as ads cannot turn it off in Ads Manager. | 2026-12-05 | F519, F521 |
| Switch to full options | bottom left of the navigation menu | — | Not stated | Switching to full options leaves the guided new-advertiser recommendations. | 2026-12-05 | F452 |
| Time zone | Tools, then Account setup | — | Not stated | Sets the account time zone; selected campaign times are converted automatically to the Business Center account time zone. | 2026-12-05 | F843, F844 |

## Campaign level


### Campaign: Budget and bidding

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Automatic budget increase `budget_auto_adjust_strategy` | Not stated | AUTO_BUDGET_INCREASE | Not stated | Raises the daily budget by 20 percent, up to 10 times a day, when utilization reaches 90 percent or more; it resets daily and is allowlist-only. | 2026-12-17 | F900 |
| Budget mode `budget_mode` | /campaign/create/ | BUDGET_MODE_INFINITE; BUDGET_MODE_TOTAL; BUDGET_MODE_DAY; BUDGET_MODE_DYNAMIC_DAILY_BUDGET | Not stated | Sets how the campaign budget is spent; the choices depend on whether CBO is on, and TikTok recommends dynamic daily budget over BUDGET_MODE_DAY for REACH, VIDEO_VIEWS and ENGAGEMENT with CBO. | 2026-12-17 | F890–F893 |
| Budget optimization | Not stated | campaign budget optimization; ad group budget | Not stated | Sets whether the daily budget is selected at campaign level or at ad group level. | 2026-12-05 | F635, F636 |
| Budget option | Not stated | Automatic campaign budget; Ad group budget | Not stated | Sets whether budget is allocated across ad groups automatically or set per ad group, which allows different budget and bidding settings in each ad group. | 2026-12-05 | F428, F431 |
| Budget strategy | Not stated | Campaign budget | Not stated | Choosing Campaign budget sets one budget for the whole campaign, allocated across ad groups automatically. | 2026-12-05 | F243, F337 |
| Budget type | Not stated | daily; lifetime | Not stated | Sets whether the CBO campaign budget is daily or lifetime; all ad groups in the campaign share it. | 2026-12-05 | F351 |
| Campaign budget optimization | Campaign setup | — | Not stated | On/off toggle that turns campaign budget optimization on or off during campaign setup. | 2026-12-05 | F353, F363, F364 |
| Campaign Budget Optimization `budget_optimize_on` | /campaign/create/ | true; false | Not stated | true or unset gives an automatic campaign budget with BUDGET_MODE_TOTAL or BUDGET_MODE_DYNAMIC_DAILY_BUDGET; false gives custom ad group budgets with no campaign budget or mode. | 2026-12-17 | F889, F899 |
| Campaign budget type | Not stated | lifetime; daily | Not stated | Sets the campaign budget as lifetime or daily; once the campaign is published its budget type cannot be changed. | 2026-12-05 | F82, F572 |
| Realtime API bidding `rta_bid_enabled` | /campaign/create/ | true; false | false | Turns on Realtime API bidding; it can be true only for APP_PROMOTION, WEB_CONVERSIONS or PRODUCT_SALES campaigns that pass rta_id, and it is allowlist-only. | 2026-12-17 | F895 |
| ROI target | Seller Center's Shop Ads tab or Ads Manager's GMV Max tab | — | Not stated | Lowering the ROI target can help when spending is slower than expected one day after launch; keep each ROI setting at least three full days before adjusting it. | 2026-12-05 | F102, F103, F317, F319, F618 |
| Schedule budget increase | Not stated | — | Not stated | With CBO this toggle sits at campaign level; a scheduled increase adds a fixed dollar amount to the daily budget, and turning the toggle off deactivates all planned increases. | 2026-12-05 | F605, F607, F608 |

### Campaign: Campaign setup

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Advanced dedicated campaign `is_advanced_dedicated_campaign` | /campaign/create/ | — | false | Sets the advanced dedicated campaign flag, which cannot be updated once set. | 2026-12-17 | F882 |
| Advertising objective | Not stated | Sales; Traffic; Lead Generation; App Promotion | Not stated | Sets the campaign objective; web VBO campaigns use Sales, and Search Ads currently support Traffic, Sales, Lead Generation and App Promotion. | 2026-12-05 | F562, F577 |
| Advertising objective `objective_type` | /campaign/create/ | REACH; TRAFFIC; VIDEO_VIEWS; LEAD_GENERATION; ENGAGEMENT; APP_PROMOTION; WEB_CONVERSIONS; PRODUCT_SALES; RF_REACH | Not stated | Sets the campaign's advertising objective at campaign level; it cannot be modified after it has been set. | 2026-12-17 | F869–F871, F876 |
| App profile page state `campaign_app_profile_page_state` | /campaign/create/ | ON; OFF | OFF | Turns the app profile page state on or off; it works only for APP_PROMOTION iOS14 Dedicated Campaigns, and otherwise an error occurs. | 2026-12-17 | F883 |
| Buying type | Not stated | Auction; Reach & Frequency; Reservation | Not stated | After the Reach objective is chosen, sets whether the campaign buys by Auction or by Reach & Frequency. | 2026-12-05 | F164, F372, F422, F762, F769 |
| Campaign Forecaster | Ads Manager, during campaign or ad group creation | — | Not stated | Lets you create several versions of a Reach & Frequency campaign and compare their estimated reach, frequency and spend per day. | 2026-12-05 | F764–F766 |
| Campaign mode | Not stated | automatic mode; manual mode | automatic mode | Sets whether a Smart+ campaign runs in automatic or manual mode; additional audience settings appear only after switching to manual mode. | 2026-12-05 | F508, F509 |
| Campaign name | Not stated | — | Copy 1 of the original name | Sets the name of a duplicated campaign. | 2026-12-05 | F514 |
| Campaign objective | TTAM | Leads; Website Engagements; Shop Purchases; Product Sales; Lead generation | Not stated | Sets the campaign objective; Lead generation is chosen when creating a website lead campaign. | 2026-12-05 | F167, F383, F777 |
| Campaign type | Not stated | TikTok Pulse; Reach & Frequency; Product GMV Max; App Promotion; Sales; Lead Generation; GMV Max; App install; App retargeting; Smart+; Smart+ Campaign; Gross Revenue | GMV Max | Sets the campaign type; the named types cover View+ campaigns, affiliate cost optimization and the expanded Bulk Import and Export options. | 2026-12-05 | F3, F5, F8, F63, F360, F639, F702, F767, F782, F849 |
| Campaign type `campaign_type` | /campaign/create/ | REGULAR_CAMPAIGN; IOS14_CAMPAIGN | Not stated | Chooses a regular campaign or an iOS 14 Dedicated Campaign; IOS14_CAMPAIGN supports PRODUCT_SALES and APP_PROMOTION with APP_INSTALL. | 2026-12-17 | F878 |
| Choose your goal | GMV Max setup and Promote setup | Get sales; More product purchases | Not stated | Sets the goal the campaign is built for, such as Get sales or More product purchases. | 2026-12-05 | F619, F631 |
| Create split test | When creating a campaign in Ads Manager | — | Not stated | On/off toggle that sets up a split test when creating a campaign. | 2026-12-05 | F353, F381 |
| GMV Max | Not stated | — | on | For TikTok Shop sales campaigns, GMV Max is on by default and must be turned off to use standard campaign settings. | 2026-12-05 | F455 |
| iOS 14 dedicated campaign | Not stated | iOS App | Not stated | Toggle on for iOS VBO app campaigns; do not turn it on for Product sales app retargeting, even when targeting iOS traffic. | 2026-12-05 | F567, F570 |
| Manual Mode | Campaign level | — | Not stated | Switches budget, placement, targeting, catalog and creative to manual settings; the manual-settings switch is available for Lead Generation and App Promotion campaigns and for select Sales campaigns. | 2026-12-05 | F653, F654 |
| Objective | Not stated | Reach; Sales; Traffic; Video View; Video views; Community interaction; App Promotion; Lead Generation; Reach (Auction); Video Views (Auction); Community Interaction; Conversions; App Install; Shop purchases; Website Conversion; Product Sales | Not stated | Sets the campaign objective, and some features such as frequency caps and purchase intent targeting depend on the objective chosen. | 2026-12-05 | F3, F5, F165, F249, F332, F450, F453, F454, F456, F464, F634, F731, F732, F761 |
| `objective_type` | Not stated | APP_PROMOTION; WEB_CONVERSIONS; REACH; BRAND_CONSIDERATION; TRAFFIC; VIDEO_VIEWS; PRODUCT_SALES; ENGAGEMENT; LEAD_GENERATION; RF_REACH; TOPVIEW_REACH | Not stated | Sets the campaign objective; BRAND_CONSIDERATION and TOPVIEW_REACH cannot be created through the API. | 2026-12-17 | F1003–F1005 |
| Operation status `operation_status` | /campaign/create/ | ENABLE; DISABLE | ENABLE | Sets whether the campaign is enabled or disabled when created; Reach & Frequency campaigns must use ENABLE or leave it out. | 2026-12-17 | F894 |
| Product source | Not stated | TikTok Shop | Not stated | Sets the TikTok Shop used as the product source for Gross Revenue campaigns or Product Shopping Ads. | 2026-12-05 | F782, F800 |
| Promotion target | Not stated | connected product; your website | Not stated | Sets what the campaign promotes: a connected product or your website. | 2026-12-05 | F447 |
| Reach & Frequency campaign type `rf_campaign_type` | /campaign/create/ | STANDARD; PULSE | Not stated | Chooses STANDARD for Reach & Frequency or PULSE for TikTok Pulse; it applies only to RF_REACH, is allowlist-only and cannot be updated after creation. | 2026-12-17 | F884 |
| `rf_campaign_type` | Not stated | PULSE; STANDARD | Not stated | Sets the Reach and Frequency campaign type; PULSE creates a TikTok Pulse campaign when objective_type is RF_REACH. | 2026-12-17 | F1006 |
| Sales destination | Not stated | App; Website | Not stated | Sets where the campaign sends people; with Website you can select a pixel and optimization events, or use Click optimization. | 2026-12-05 | F465, F488, F489 |
| Sales destination `sales_destination` | Not stated | TIKTOK_SHOP; WEBSITE; APP; WEB_AND_APP | Not stated | Sets where a Sales campaign sends people; APP needs a product catalog and WEB_AND_APP is allowlist-only. | 2026-12-17 | F880 |
| Search Ads Campaign `is_search_campaign` | /campaign/create/ | true; false | Not stated | Set to true, creates a Search Ads Campaign; this is allowlist-only and cannot be updated once set. | 2026-12-17 | F881 |
| Setup Mode | Not stated | GMV Max Pro | Not stated | Sets the setup mode for a GMV Max campaign; GMV Max Pro is one choice. | 2026-12-05 | F9 |
| Shop Ads type | Ads Manager | Product Shopping Ads | Not stated | Sets the Shop Ads type; Product Shopping Ads is chosen in Ads Manager. | 2026-12-05 | F486 |
| Shopping Assistant | campaign level | — | Not stated | Toggling it off at campaign level opts the campaign out; the setting applies to new campaigns, including copied ones. | 2026-12-05 | F224, F225 |
| `shopping_ads_type` | /campaign/gmv_max/create/ | PRODUCT; LIVE | Not stated | Sets the GMV Max campaign type: PRODUCT for Product GMV Max, which chooses products, creatives and placements automatically, or LIVE for LIVE GMV Max, which optimizes live room traffic for gross revenue. | 2026-12-17 | F994–F996 |
| Smart+ sales destination | Bulk Import and Export | Website; App; Website + App | Not stated | Sets the destination for Smart+ sales campaigns in Bulk Import and Export. | 2026-12-05 | F61 |
| Special ad categories | special ad categories section | Credit | Not stated | For automotive promotions that require credit, choose Credit; targeting options may be limited when a special ad category applies. | 2026-12-05 | F490, F586, F587 |
| Special ad category `special_industries` | /campaign/create/ | HOUSING; EMPLOYMENT; CREDIT | Not stated | Sets a special ad category; it can be removed from an existing campaign but cannot be changed or newly enabled on one. | 2026-12-17 | F887, F888 |
| Special Ad Category Toggle | Not stated | housing; employment; credit | Not stated | Self-declares housing, employment or credit ads and automatically removes restricted targeting options for them. | 2026-12-05 | F410, F411 |
| Split test | Not stated | Custom | Not stated | The Custom option lets a split test compare a combination of variables at campaign level. | 2026-12-05 | F809 |
| `virtual_objective_type` | /campaign/create/ | SALES | Not stated | Creates a campaign with the Sales objective, which combines Website Conversions and Product Sales; sales_destination is then required. | 2026-12-17 | F872, F879, F880 |

### Campaign: Catalog and commerce

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Catalog campaign toggle | Product Source | — | Not stated | On runs catalog ads at campaign level; off runs them at ad group level. It starts at the last choice made, and is off if never used. | 2026-12-05 | F544, F574, F583, F584 |
| Catalog enabled `catalog_enabled` | /campaign/create/ | true; false | false | Set to true automatically for PRODUCT_SALES with a CATALOG source; it cannot be updated once set. | 2026-12-17 | F886 |
| GMV Max Coupon | when creating or editing a GMV Max campaign | — | Not stated | Merchants who enable GMV Max Coupon can get TikTok-funded coupon subsidies of up to 60% of their own coupon cost. | 2026-12-05 | F104, F105 |
| GMV Max Coupon cost rate | Not stated | — | defaults to 3% | Sets the cost rate for GMV Max Coupon. | 2026-12-05 | F106 |
| Product source `campaign_product_source` | /campaign/create/ | CATALOG; STORE | Not stated | Required for PRODUCT_SALES; sets whether products come from a catalog or from the store (TikTok Shop or Showcase). | 2026-12-17 | F885 |
| `product_specific_type` | /campaign/gmv_max/create/ | ALL; CUSTOMIZED_PRODUCTS | Not stated | Sets whether a Product GMV Max campaign promotes all products or customized products; CUSTOMIZED_PRODUCTS uses item_group_ids. | 2026-12-17 | F996 |
| Registration method | Not stated | Online registration; Upload file | Not stated | Online registration adds products one at a time, each with its own discount; Upload file registers products and campaign details using a template. | 2026-12-05 | F686, F687 |

### Campaign: Measurement and events

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| App signal strategy | Not stated | MMP; eAPI | Not stated | An app signal strategy must be chosen before creating Smart+ Catalog App campaigns. | 2026-12-05 | F493 |
| Attribution window (SKAN 4.0 app campaign) | Not stated | 0-2 days | 0-2 days | Sets the attribution window; automated rules use 0-2 days only if none was chosen and never change a window chosen manually. | 2026-12-05 | F40–F43 |
| iOS 14 postback window `postback_window_mode` | /campaign/create/ | POSTBACK_WINDOW_MODE1; POSTBACK_WINDOW_MODE2; POSTBACK_WINDOW_MODE3 | Not stated | Sets the postback window for IOS14_CAMPAIGN campaigns created as DISABLE (MODE1 first postback, MODE2 3-7 days, MODE3 8-35 days); it cannot be updated once set. | 2026-12-17 | F896 |

### Campaign: Other

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| App promotion type `app_promotion_type` | /campaign/create/ | APP_INSTALL; APP_RETARGETING; APP_PREREGISTRATION | Not stated | Required for APP_PROMOTION campaigns to choose install, retargeting or pre-registration; app pre-registration is allowlist-only. | 2026-12-17 | F877 |
| Bulk Edit fields | Not stated | Ad Status; Name; Budget; Negative Keywords; PO Number | Not stated | Sets which campaign fields can be changed in bulk with Bulk Edit. | 2026-12-05 | F59 |
| `identity_list` | /campaign/gmv_max/create/ | — | Not stated | Sets the identity or identities the GMV Max campaign runs under: exactly one for LIVE GMV Max, up to 20 for automatic creative selection in Product GMV Max. | 2026-12-17 | F995, F999 |
| Romania OTC Interaction Toggle | campaign settings | user comments; video sharing; display of favorite counts; display of like counts | Not stated | Disables user comments, video sharing, and favorite and like counts on Romania OTC ads; advertisers must apply for allowlisting first. | 2026-12-05 | F123–F125 |

## Ad group level


### Ad group: App promotion

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| App attribution source `app_attribution_source` and app data source `app_data_source` | /smart_plus/adgroup/create/ | — | Not stated | From December 7, 2026, must be set explicitly for Upgraded Smart+ App Install and App Retargeting ad groups with apps eligible for Attribution Source Optimization. | 2026-12-17 | F875 |
| iOS 14 or later Dedicated Campaign toggle | Campaign setup | App Profile Page | Not stated | Turns on the iOS 14 or later dedicated campaign; the App Profile Page option appears under this toggle. | 2026-12-05 | F341, F425 |
| iOS dedicated campaign | ad group level | — | Not stated | Must be enabled at ad group level for all app campaigns to reach iOS 14.0 or later users. | 2026-12-05 | F340 |
| Operating systems `operating_systems` | /adgroup/create/ | ANDROID; IOS | Not stated | Sets the one operating system targeted; it is required for APP_PROMOTION and for TRAFFIC with promotion_type APP_IOS or APP_ANDROID. | 2026-12-17 | F963 |
| Optimization | Not stated | Mobile App Install; App Event Optimization; Value-Based Optimization | Not stated | At ad group level, a Playable campaign can use one of these three optimization options. | 2026-12-05 | F478 |
| Optimization options for App Installs | Not stated | Click; Install; In-app event (AEO); Value | Not stated | Sets the optimization option for App Installs ad groups. | 2026-12-05 | F867 |
| Optimization options for App Retargeting | Not stated | In-app event (AEO); Value | Not stated | Sets the optimization option for App Retargeting ad groups. | 2026-12-05 | F868 |
| `optimization_event` | Not stated | ACTIVE_PAY; ACTIVE; ACTIVE_REGISTER; IN_APP_ORDER; IN_APP_CART; IN_APP_DETAIL_UV; UPDATE_LEVEL; SALES_LEAD; LAUNCH_APP; LOAN_APPLY; LOAN_CREDIT; LOAN_COMPLETION; CREATE_GAMEROLE; LOGIN; SUBSCRIBE; START_TRIAL | Not stated | Sets the app event the ad group optimizes for; each value maps to a matching Events API app event name. | 2026-12-17 | F1064, F1065 |

### Ad group: Audiences and data

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| App Retargeting `audience_type` | Not stated | CUSTOM_AUDIENCE; EXCLUDE_INTERACT_USERS; INCLUDE_INTERACT_USERS; INCLUDE_SPECIFIC_EVENTS; EXCLUDE_SPECIFIC_EVENTS; NEW_CUSTOM_AUDIENCE | Not stated | Sets the App Retargeting audience type used by the ad group. | 2026-12-17 | F1007 |
| Custom audience for app promotion retargeting | Content exclusions tab | Customer File; App Activity | Not stated | For app promotion retargeting, select a Customer File or App Activity custom audience. | 2026-12-05 | F571 |
| Shortcut audiences | campaign drop-down | included; excluded | Not stated | Adds a pre-created shortcut audience as an inclusion or exclusion, saved in Audience Manager for future campaigns. | 2026-12-05 | F74–F76 |

### Ad group: Budget and bidding

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| App | Ad group settings, Optimization and bidding | — | Not stated | Sets which app the ad group is chosen for. | 2026-12-05 | F614 |
| Attribution window (LIVE Shopping Ads) | Bidding & optimization section | — | 7-day click and 1-day view | Sets the attribution window for the Lead goal, which can be adjusted. | 2026-12-05 | F17, F208, F213, F496 |
| Bid Protection type | Not stated | Full Lifecycle Bid Protection; Learning Phase version | Full Lifecycle Bid Protection | Sets which bid protection version applies; the Learning Phase version is used only for bidding strategies that Full Lifecycle Bid Protection does not support. | 2026-12-05 | F182 |
| Bid strategy (Video Shopping Ads) | Bid control | highest gross revenue; cost cap; Highest Value; Minimum ROAS bid; Cost Cap; Maximum Delivery; Hybrid Bidding; Target ROAS; Target Cost per Result | Highest Value | Sets how the ad group bids; Cost Cap is chosen when controlling daily cost per result matters most. | 2026-12-05 | F362, F566, F754, F776, F794, F814 |
| Bid type `bid_type` | Not stated | BID_TYPE_CUSTOM; BID_TYPE_NO_BID | Not stated | BID_TYPE_CUSTOM is Cost Cap (or bid_price for CLICK) and BID_TYPE_NO_BID is Maximum Delivery; BID_TYPE_CUSTOM is allowed only with daily budget mode. | 2026-12-17 | F903, F905 |
| Bidding currency | TikTok for Business Platform | US Dollars | US Dollars | Bids are ranked in US Dollars; non-US Dollar billing currency for overseas ads is converted automatically at the real-time exchange rate. | 2026-12-05 | F257, F258 |
| Bidding method (CPP with App promotion) | Not stated | Lowest Cost; Cost Cap; Highest Value; oCPM; Highest Gross Revenue; Maximum Delivery | oCPM | oCPM is the default for the Conversions and App install objectives; Highest Gross Revenue or Maximum Delivery maximizes sales automatically at the set budget. | 2026-12-05 | F126, F333, F339 |
| Bidding strategy | Bidding and Optimization | Target Cost per Result; Lowest Cost; Cost Cap; Maximum Results | Not stated | Smart+ campaigns with daily budgets support Lowest Cost and Cost Cap; with lifetime budgets only Lowest Cost is supported. | 2026-12-05 | F279, F413, F510, F511 |
| `bid_display_mode` | /adgroup/create/ | CPV; CPMV | Not stated | Sets the bid display mode; it must be CPV when the objective is video views. | 2026-12-17 | F985 |
| `bid_price` | /adgroup/create/ | — | Not stated | Sets the bid amount; required when bid_type is BID_TYPE_CUSTOM and billing_event is CPC, CPM or CPV. | 2026-12-17 | F978 |
| `bid_type` | /adgroup/create/ | BID_TYPE_CUSTOM; BID_TYPE_NO_BID | Not stated | Sets the bidding strategy: BID_TYPE_CUSTOM is manual bidding called Cost Cap in Ads Manager; BID_TYPE_NO_BID disables bid control to spend the budget fully, called Maximum Delivery in Ads Manager. | 2026-12-17 | F977, F1008, F1009 |
| Billing event `billing_event` | Not stated | CPC; OCPM | Not stated | Sets CPC for the CLICK goal and OCPM for the CONVERT, TRAFFIC_LANDING_PAGE_VIEW and VALUE goals. | 2026-12-17 | F906 |
| `billing_event` | /adgroup/create/ | CPC; CPM; CPV; OCPM; GD; OCPC | Not stated | Sets the billing event; each optimization_goal needs a matching billing_event set at the same time. | 2026-12-17 | F974, F1010 |
| Budget type | Not stated | daily | Not stated | Creative Boost supports only the daily budget type. | 2026-12-05 | F620 |
| `budget_mode` | Not stated | BUDGET_MODE_DAY; BUDGET_MODE_DYNAMIC_DAILY_BUDGET; BUDGET_MODE_TOTAL; BUDGET_MODE_INFINITE | Not stated | Sets the budget mode of the ad group; budget_mode and budget are ignored when Campaign Budget Optimization is on. | 2026-12-17 | F969, F1011 |
| Commission rates | Not stated | — | on | For official account holders, commission rates are turned on by default in LIVE GMV Max campaigns. | 2026-12-05 | F439 |
| `conversion_bid_price` | /adgroup/create/ | — | Not stated | Sets the conversion bid amount; required when bid_type is BID_TYPE_CUSTOM and billing_event is OCPM. | 2026-12-17 | F978 |
| CRM-signal optimization coverage | Not stated | — | all events from Stage 2 onward | Sets which deep-funnel stages CRM-signal optimization covers. | 2026-12-05 | F169 |
| Daily budget | Budget section | — | Not stated | GMV Max campaigns need a daily budget, which can be the recommended budget or one the advertiser chooses. | 2026-12-05 | F442, F481 |
| Deep bid type `deep_bid_type` | Not stated | VO_HIGHEST_VALUE; VO_MIN_ROAS | Not stated | For the VALUE goal, sets value optimization to highest value or to minimum ROAS with roas_bid, and bid_type must then be BID_TYPE_NO_BID. | 2026-12-17 | F904 |
| `deep_bid_type` | /adgroup/create/ | DEFAULT; MIN; PACING; AEO; VO_MIN_ROAS; VO_HIGHEST_VALUE | Not stated | Sets the deep event bidding strategy; the VO values apply only to Value Optimization, and it is required with the VALUE goal under CBO or when secondary_optimization_event is set. | 2026-12-17 | F979, F1012, F1013 |
| Delivery type | Not stated | Standard Ad Delivery; Accelerated Ad Delivery | Not stated | Sets how fast the budget is spent; accelerated delivery spends the budget faster without increasing the total budget consumed, and with campaign budget optimization the delivery type stays Standard. | 2026-12-05 | F352, F755, F815 |
| Dynamic Daily Budget | Not stated | — | Not stated | Lets spend rise by up to 25% on days with better delivery opportunities; available at campaign and ad group level when no campaign budget, or a lifetime or daily campaign budget, is chosen. | 2026-12-05 | F87, F572 |
| Focused view | Not stated | 6s; 15s; 15s with the video completion rate toggle | Not stated | Sets the focused view option by creative length: 6s for 1-6 second creatives, 15s for 7-15 second creatives, and the 15s option with the toggle for 16-60 second creatives. | 2026-12-05 | F858–F860, F863, F865 |
| Goal-based budget increase | Not stated | — | on by default | When both conditions are met, the daily budget automatically rises by 20% of the original budget. Default state varies: on for new and copied CBO campaigns, off for existing ones. | 2026-12-05 | F175–F181 |
| Google Analytics optimization | At ad group level | — | Not stated | Supports Website campaigns with lowest cost, maximum delivery or highest volume bidding; App and Website and app campaigns are not supported. | 2026-12-05 | F107–F111 |
| Hybrid Bidding | Not stated | — | Not stated | Supports Sales, App Promotion, Lead Generation and Traffic on TikTok and TikTok Ad Network; it does not support TikTok Ad Network with the upgraded Smart+ experience, TikTok Shop or Value Based Optimization. | 2026-12-05 | F707–F709 |
| Increase budget by | Not stated | — | Not stated | Sets the maximum extra daily budget the system can use; extra budget is used only when performance supports scaling within the target cost per result. | 2026-12-05 | F632, F633 |
| Keyword bid type `keyword_bid_type` | Not stated | FOLLOW_ADGROUP; CUSTOM | FOLLOW_ADGROUP | Sets whether keyword bids follow the ad group bid or use a custom bid; CUSTOM works only for TRAFFIC search campaigns with BID_TYPE_CUSTOM. | 2026-12-17 | F953 |
| Minimum budget control | ad group level | — | Not stated | For Lowest Cost with a daily budget, an optional minimum budget control can be set at ad group level. | 2026-12-05 | F513 |
| Optimization goal | Bidding and optimization | 6s view-through rate (View+); Mobile App Install (MAI); App Event Optimization (AEO); Value-Based Optimization (VBO); Install; In-app event; Leads; Deep Funnel Optimization; Conversion; Gross revenue; Form submission; 6-second video views; Landing page view; Follow; Value; Net Sales; clicks; landing page views; conversion; Engaged session; Conversations; Clicks; Landing Page View; Click; Conversion Value; Gross Revenue; View+ | Clicks | Sets the goal the ad group optimizes delivery for, such as Landing Page View for Traffic campaigns, Gross Revenue, or View+, which adds 6-second viewthrough rates as a secondary goal. | 2026-12-05 | F4, F212, F278, F314, F369, F440, F448–F451, F453, F456, F565, F575, F576, F578, F610, F617, F637, F641, F643, F644, F727, F737, F776, F783, F790 |
| Optimization goal `optimization_goal` | /smart_plus/adgroup/create/ | CLICK; CONVERT; TRAFFIC_LANDING_PAGE_VIEW; VALUE | Not stated | Sets the goal of an Upgraded Smart+ web ad group; pixel_id is required for CONVERT and VALUE and unsupported for CLICK and TRAFFIC_LANDING_PAGE_VIEW. | 2026-12-17 | F901 |
| Optimization location `promotion_type` | /adgroup/create/ | WEBSITE_OR_DISPLAY; WEBSITE; APP_IOS; APP_ANDROID; LEAD_GEN_CLICK_TO_TT_DIRECT_MESSAGE; MINI_APP; MINI_GAME; GAME; LEAD_GENERATION; LEAD_GEN_CLICK_TO_SOCIAL_MEDIA_APP_MESSAGE; LEAD_GEN_CLICK_TO_CALL; TIKTOK_SHOP; VIDEO_SHOPPING; LIVE_SHOPPING; PSA_PRODUCT | Not stated | Sets the optimization location; it must be set unless the objective is REACH, VIDEO_VIEWS or ENGAGEMENT, and an ENGAGEMENT campaign allows only WEBSITE_OR_DISPLAY. | 2026-12-17 | F898, F929, F940, F963, F1016, F1019 |
| Optimization objective | Target and budget section | Ad + Affiliate ROI | Not stated | Sets the optimization objective for a GMV Max campaign used with affiliate cost optimization. | 2026-12-05 | F8, F10 |
| Optimization Start Stage | TTEM | Stage 3; Stage 4 | Not stated | Sets the stage from which the campaign optimizes toward deep-funnel events. | 2026-12-05 | F168 |
| `optimization_goal` | /adgroup/create/ | CLICK; CONVERT; INSTALL; IN_APP_EVENT; SHOW; REACH; LEAD_GENERATION; LEADS; WEBSITE_ENGAGEMENT; CONVERSATION; FOLLOWERS; PAGE_VISIT; VALUE; AUTOMATIC_VALUE_OPTIMIZATION; ENGAGED_VIEW; ENGAGED_VIEW_FIFTEEN; TRAFFIC_LANDING_PAGE_VIEW; DESTINATION_VISIT; PREFERRED_LEAD | Not stated | Sets the event the ad group optimizes for; each goal needs a matching billing_event, and ENGAGED_VIEW cannot be changed after ad group creation. | 2026-12-17 | F974, F1014–F1017 |
| Optimize video completion | Goal dropdown | — | Not stated | When used, billing occurs at full completion or a positive interaction within the first 15 seconds; optimizing for full completions may make cost per focused view slightly higher. | 2026-12-05 | F861, F862, F864 |
| Page visits optimization target | Not stated | Profile; Hashtag; Playlist; Music; Branded Effect; Instant Pages | Not stated | Sets which page types the page visits optimization can target. | 2026-12-05 | F358 |
| Promotion days | Not stated | — | toggled on by default | Promotion days increase budgets, come with a default calendar of shopping festivals, and let you customize dates and ROI targets. | 2026-12-05 | F136, F153, F154 |
| `rf_purchased_type` | Not stated | FIXED_SHOW; FIXED_REACH | Not stated | Sets the Reach and Frequency buy type: fixed impressions or a fixed number of users. | 2026-12-17 | F1020 |
| `roas_bid` | /adgroup/create/ | — | Not stated | Sets the target ROAS; required for VO_MIN_ROAS. | 2026-12-17 | F980, F995, F998 |
| ROI target | Not stated | recommended target | Not stated | GMV Max campaigns need an ROI target, either the recommended target or the advertiser's own. | 2026-12-05 | F441, F443, F483 |
| Schedule budget increase | Not stated | — | Not stated | Without CBO this toggle sits at ad group level; a scheduled increase adds a fixed dollar amount to the daily budget, and turning the toggle off deactivates all planned increases. | 2026-12-05 | F605–F607 |
| Scheduled budget | Pencil icon next to its notification | — | Not stated | A scheduled budget is edited by clicking the pencil icon next to its notification. | 2026-12-05 | F775 |
| Select value | Not stated | Purchase value; Ad revenue value | Not stated | Chooses the value used for VBO: Purchase value or Ad revenue value. | 2026-12-05 | F568 |
| Target Cost per Result | Not stated | — | Not stated | Controls the bid for AEO conversions and helps keep costs close to the target; not yet available for App Profile Page on iOS dedicated campaigns. | 2026-12-05 | F295–F297 |
| Target CPA | Not stated | — | Not stated | Target CPA is filled automatically for brand objectives and can be set manually for performance objectives; turn on Set target CPA only if KPI performance is a hard requirement. | 2026-12-05 | F335, F338 |
| Target CPC | TikTok Ads Manager Desktop | — | Not stated | Target CPC is not available in the Seller Center app and must be set in TikTok Ads Manager Desktop. | 2026-12-05 | F484 |
| Target ROAS | Not stated | Day 0 ROAS; Day 7 ROAS | Not stated | With Target ROAS, you choose Day 0 ROAS or Day 7 ROAS and enter the ROAS bid value to achieve. | 2026-12-05 | F569 |
| Target ROAS optimization | Not stated | Day 0 ROAS; Day 7 ROAS | Not stated | Sets whether Target ROAS optimizes for Day 0 ROAS or Day 7 ROAS. | 2026-12-05 | F211 |
| `vbo_window` | /adgroup/create/ | SEVEN_DAYS; ZERO_DAY | SEVEN_DAYS | Sets the value-based optimization window for in-app ads: the first seven days or the current day. | 2026-12-17 | F981, F986 |

### Ad group: Campaign setup

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Ad destination | Ad group level | — | Not stated | For Facebook Messenger, WhatsApp and Zalo the ad destination is filled in automatically and can be edited at the ad group level. | 2026-12-05 | F642 |
| Destination | Not stated | Other messaging apps | Not stated | Other messaging apps sends potential customers to external apps such as WhatsApp or Messenger; it is available only to select customers and regions. | 2026-12-05 | F628, F630 |
| iOS 14 Dedicated Campaign | Ad group level | — | Not stated | Turning on this toggle at ad group level makes the campaign an iOS 14 dedicated campaign, when a supported Advertising Objective is selected at campaign level. | 2026-12-05 | F726 |

### Ad group: Catalog and commerce

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| All products | ad group level | — | Not stated | Automatically includes all shop products in a Video Shopping Ad. | 2026-12-05 | F202, F203 |
| Catalog (manual Amazon catalog ads) | Not stated | Buy with Prime; Multi-Channel Fulfillment | Not stated | Choose the Buy with Prime or Multi-Channel Fulfillment catalog as the product source for manual Amazon catalog ads. | 2026-12-05 | F612 |
| Product set | Not stated | all catalog products; a product set | Not stated | Chooses all catalog products or a product set for the ads. | 2026-12-05 | F545, F585 |
| Product source `product_source` | /adgroup/create/ | UNSET; CATALOG; STORE; SHOWCASE | Not stated | A CATALOG campaign allows only CATALOG ad groups, a STORE campaign allows STORE or SHOWCASE, and Product Shopping Ads must use STORE. | 2026-12-17 | F939 |
| Shopping ads retargeting actions days `shopping_ads_retargeting_actions_days` | /adgroup/create/ | 1; 2; 3; 7; 14; 30; 60; 90; 180 | Not stated | Sets the look-back days for retargeting actions; custom retargeting actions (VIEW_PRODUCT, ADD_TO_CART, PURCHASE) use days from 1 to 180. | 2026-12-17 | F956 |
| Shopping ads retargeting type `shopping_ads_retargeting_type` | /adgroup/create/ | LAB1; LAB2; LAB3; OFF; RTA_RETARGETING | Not stated | Sets the shopping ads retargeting audience, from viewed or added to cart but not purchased (LAB1) to custom combinations (LAB3) or RTA_RETARGETING. | 2026-12-17 | F955 |
| Shopping ads type `shopping_ads_type` | /adgroup/create/ | VIDEO; LIVE; PRODUCT_SHOPPING_ADS | Not stated | Required for PRODUCT_SALES campaigns; sets Video Shopping Ads, Live Shopping Ads or Product Shopping Ads. | 2026-12-17 | F938 |
| Use catalog | Catalog section | — | Not stated | Turn on Use catalog in the Catalog section to create a Smart+ catalog ad. | 2026-12-05 | F611 |

### Ad group: Leads

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Deep funnel event source `deep_funnel_event_source` | /adgroup/create/ | PIXEL; OFFLINE; CRM | Not stated | Sets where deep funnel events come from; the CRM option is allowlist-only. | 2026-12-17 | F947 |
| Deep funnel optimization status `deep_funnel_optimization_status` | /adgroup/create/ | ON; OFF | OFF | Turns deep funnel optimization on or off; it is valid only for lead generation. | 2026-12-17 | F947 |
| Lead generation form type `promotion_target_type` | /adgroup/create/ | INSTANT_PAGE; EXTERNAL_WEBSITE | Not stated | Sets the lead generation form as an Instant Form or a Website Form. | 2026-12-17 | F941 |
| Messaging app type `messaging_app_type` | /adgroup/create/ | MESSENGER; WHATSAPP; ZALO; LINE; IM_URL | IM_URL | Sets the messaging app for the ad group; it defaults to IM_URL for the CLICK goal and cannot be updated once set. | 2026-12-17 | F942 |
| Multiple Location Selection | Not stated | Website; Instant form; TikTok direct messages | Not stated | With several destinations selected, AIGC can automate setup across them, such as the website, instant form and TikTok direct messages. | 2026-12-05 | F13 |
| Optimization location | Optimization locations | TikTok Direct Messages; Support website; instant form; Phone Calls; App; Website; Instant Form; External website | Not stated | Sets the optimization location; selecting Instant Form at the ad group level creates a rich content form during campaign setup. | 2026-12-05 | F12, F14, F62, F170, F348, F368, F564 |

### Ad group: Measurement and events

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| App configuration `app_config` | /adgroup/create/ | — | Not stated | For WEB_AND_APP sales, holds an Android app, an iOS app, or one of each. | 2026-12-17 | F946 |
| Attribution and data source | Not stated | MMP attribution; MMP signals | Not stated | Attribution and data source must match in every ad group of a Campaign budget campaign; on Android, MMP attribution sets the data source to MMP signals. | 2026-12-05 | F588, F589 |
| Attribution settings | More options | — | Not stated | When signals are set up, attribution windows are set under Attribution settings. | 2026-12-05 | F581 |
| `attribution_event_count` | /adgroup/create/ | UNSET; EVERY; ONCE | Not stated | Sets whether several events from one person count as separate conversions (EVERY) or as one conversion (ONCE). | 2026-12-17 | F987 |
| `click_attribution_window` | /adgroup/create/ | OFF; ONE_DAY; SEVEN_DAYS; FOURTEEN_DAYS; TWENTY_EIGHT_DAYS | Not stated | Sets the click window for counting conversions; it cannot be updated once set. | 2026-12-17 | F982, F984 |
| Click-through attribution | Not stated | 1; 7; 14; 28 | Not stated | Sets the click-through attribution window for the ad group; attribution settings lock after the ad group is published. | 2026-12-05 | F284, F285 |
| CTA | Not stated | 1 or 7 days | Not stated | Sets the click-through attribution window for new ad groups after moving to the Self-Attributing Network. | 2026-12-05 | F204 |
| Custom conversion `custom_conversion_id` | /adgroup/create/ | — | Not stated | Attaches a Custom Conversion with status ACTIVE or NO_RECENT_ACTIVITY; it is valid only with a pixel or app and a matching optimization_event. | 2026-12-17 | F945 |
| Custom event | TikTok Ads Manager during campaign setup | — | Not stated | For app campaigns, a custom event is selected directly during campaign setup; custom events support AEO. | 2026-12-05 | F84, F85 |
| `engaged_view_attribution_window` | /adgroup/create/ | ONE_DAY; SEVEN_DAYS | Not stated | Sets the window for counting conversions after someone watches at least 6 seconds of a video ad. | 2026-12-17 | F983, F984 |
| EVTA | Not stated | 1 or 7 days | Not stated | Sets the enhanced view-through attribution window for new ad groups after moving to the Self-Attributing Network. | 2026-12-05 | F204 |
| Optimization event | Bulk Import and Export | Add to Cart; Purchase; View Content; Standard Event; TTEM Custom Conversions; Click optimization; Complete Payment | Not stated | For a Destination Link Spark Ad, sets the optimization event: Complete Payment for e-commerce and View Content for other industries. | 2026-12-05 | F64, F166, F171, F446, F489, F563, F681 |
| Optimization event `optimization_event` (Upgraded Smart+ web) | /adgroup/create/ | SHOPPING; LANDING_PAGE_VIEW | LANDING_PAGE_VIEW | Sets the event the ad group optimizes for; it is required with a pixel, or for IN_APP_EVENT or VALUE goals without one, and must match the first ad group in a CBO campaign. | 2026-12-17 | F902, F944 |
| Pixel `pixel_id` | /adgroup/create/ | — | Not stated | Links a pixel to the ad group; it is required when optimization_goal is CONVERT or VALUE and not supported for other goals. | 2026-12-17 | F943 |
| `view_attribution_window` | /adgroup/create/ | OFF; ONE_DAY; SEVEN_DAYS | Not stated | Sets the view-through window for counting conversions; it must be passed together with click_attribution_window. | 2026-12-17 | F984, F987 |
| View-through attribution | Not stated | off; 1 day; 7 days | Not stated | Sets the view-through attribution window for the ad group; attribution settings lock after the ad group is published. | 2026-12-05 | F283, F285 |
| VTA | Not stated | off; 1 day | Not stated | Sets the view-through attribution window for new ad groups after moving to the Self-Attributing Network. | 2026-12-05 | F204 |

### Ad group: Placements and brand safety

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| AEO Every placements | Not stated | TikTok; TikTok Pangle | Not stated | Lists the placements an AEO Every campaign can run on. | 2026-12-05 | F92 |
| App Profile Pages placements | Not stated | TikTok only; TikTok Pangle only; auto-placement | Not stated | Sets the placement available for App Profile Pages, which depends on product status. | 2026-12-05 | F276 |
| App promotion placements | Not stated | TikTok; TikTok Pangle; News Feed App | Not stated | Lists the placements for app promotion ads, for both install and retargeting. | 2026-12-05 | F745 |
| Automatic Search Placement `search_result_enabled` | /adgroup/create/ | true; false | Not stated | Turns Automatic Search Placement on or off; it is set automatically to true for certain campaigns with TikTok placement and can be set to false. | 2026-12-17 | F951 |
| Brand Safety Hub | Campaign Creation page at ad group level, or from the Tools module under Settings | — | Not stated | Sets brand safety controls for For You, Following and Profile feeds, search results and TikTok Lite; system defaults apply if no custom defaults are set. | 2026-12-05 | F54–F57 |
| Brand safety inventory | Brand safety hub step | Standard; Limited inventory | Not stated | Sets the inventory level, Standard or Limited inventory, used with Category Exclusion. | 2026-12-05 | F69 |
| `brand_safety_type` | /adgroup/create/ | EXPANDED_INVENTORY; STANDARD_INVENTORY; LIMITED_INVENTORY; THIRD_PARTY | NO_BRAND_SAFETY | Sets the brand safety level for ads on TikTok placement; TikTok says EXPANDED_INVENTORY will replace NO_BRAND_SAFETY as the default. | 2026-12-17 | F966, F967 |
| Category exclusion | Category exclusions step | — | Not stated | Lets advertisers select one or more categories their ads should avoid during pre-campaign brand safety setup. | 2026-12-05 | F67, F68 |
| `category_exclusion_ids` | /adgroup/create/ | — | Not stated | Sets the category exclusion IDs; valid only on TikTok placement with STANDARD_INVENTORY or LIMITED_INVENTORY brand safety. | 2026-12-17 | F968 |
| Content exclusions | Not stated | — | Standard Inventory | For Pulse Premiere, the content exclusions filter defaults to Standard Inventory. | 2026-12-05 | F646 |
| Content lineup | Not stated | Max Pulse; Pulse Core; Pulse Tastemakers | Max Pulse | Sets the content lineup the ad appears beside; Max Pulse places the ad after the hottest trending videos regardless of category, and only one Pulse Core lineup can be selected per ad group. | 2026-12-05 | F791, F792, F836, F837 |
| Custom split test placements | Not stated | TikTok; Automatic placements; TikTok Pangle | Not stated | Lists the placements a custom split test can run on. | 2026-12-05 | F81 |
| Feed type | Not stated | — | Standard Feed | For Pulse Premiere, the feed type defaults to Standard Feed. | 2026-12-05 | F647 |
| Impression and click verification | Not stated | TikTok Pixel; third-party URLs | Not stated | Optionally verifies impressions and clicks with a TikTok Pixel or third-party URLs. | 2026-12-05 | F370 |
| PineDrama placement | Not stated | — | included by default | PineDrama placement is included by default when you create a campaign, and eligible campaigns in rollout countries include it automatically. | 2026-12-05 | F146, F147 |
| Placement | Ad group settings | manual; auto; auto-placement; TikTok only; automatic placement; TikTok-only placement; TikTok placement; TikTok Ad Network; Automatic Placement; TikTok; TikTok Pangle; Global App Bundle; Select Placement | auto-placement | Sets whether placements are chosen automatically or selected by the advertiser; Select Placement lets the advertiser choose where ads appear. | 2026-12-05 | F148, F173, F184, F242, F277, F354, F384, F638, F728, F736, F797, F819, F820 |
| Placement type `placement_type` | /adgroup/create/ | PLACEMENT_TYPE_AUTOMATIC; PLACEMENT_TYPE_NORMAL | PLACEMENT_TYPE_NORMAL | Sets automatic or normal placement; neither placement_type nor placements can be updated after creation. | 2026-12-17 | F948 |
| Placements | Not stated | PLACEMENT_TIKTOK; PLACEMENT_PANGLE; PLACEMENT_GLOBAL_APP_BUNDLE | Not stated | Sets where the ad group serves: TikTok, Pangle (formerly TikTok Audience Network) or the Global App Bundle placement. | 2026-12-17 | F975, F997, F1018 |
| Placements `placements` | /adgroup/create/ | PLACEMENT_TIKTOK; PLACEMENT_PANGLE; PLACEMENT_GLOBAL_APP_BUNDLE | Not stated | Chooses which placements the ad group runs on; Product Sales campaigns support only PLACEMENT_TIKTOK. | 2026-12-17 | F908, F949 |
| Pulse offering | Not stated | Pulse Core; Pulse Premiere; Max Pulse; Category Lineups; Custom Lineups | Not stated | Lists the Pulse offerings, whose availability differs by region and by customer. | 2026-12-05 | F217–F222 |
| Select Placement | Not stated | Automatic placement; TikTok Ad Network; TikTok | Automatic placement | Sets where ads run; automatic placement is the default and may include non-TikTok partner surfaces through the TikTok Pangle network, depending on region. | 2026-12-05 | F286, F433, F479, F499 |
| Smart+ App Campaigns placements | Not stated | TikTok; Lemon8; TikTok Pangle | Not stated | On Android, Smart+ App Campaigns use automatic placement across these placements where available; Search is not supported. | 2026-12-05 | F174 |
| Smart+ Web Campaign placements | Not stated | TikTok; TikTok Pangle; Search; Lemon8 | Not stated | Lists the placements a Smart+ Web Campaign can run on; TikTok Pangle and Lemon8 are available in some markets. | 2026-12-05 | F187 |
| Story Selection | Premium add-on | — | Not stated | Sets up Story Selection under Reach, 6-second Focused View, Traffic, or App Promotions (App Promotions only if the account is allowlisted). | 2026-12-05 | F786, F787 |
| TikTok subplacements `tiktok_subplacements` | /adgroup/create/ | IN_FEED; SEARCH_FEED; TIKTOK_LITE; LEMON8; PINE_DRAMA | Not stated | Chooses TikTok subplacements; IN_FEED must always be included, and SEARCH_FEED, TIKTOK_LITE and LEMON8 cannot be combined with third-party brand safety. | 2026-12-17 | F909, F950 |
| Tokopedia placement | ad group settings | — | Not stated | Eligible Indonesian sellers can choose the Tokopedia placement in ad group settings. | 2026-12-05 | F485 |
| Traffic option | Not stated | Global App Bundle | Not stated | Traffic option that places ads on ByteDance's emerging apps such as CapCut, Fizzo and Melolo. | 2026-12-05 | F409 |
| Use TikTok Ad Network block list | Brand Safety module, then Advanced Settings in the ad group | — | Not stated | Turns on the TikTok Ad Network block list; once enabled, it appears under Advanced Settings in the ad group. | 2026-12-05 | F342, F343 |
| Vertical sensitivity | Vertical sensitivity step | — | Not stated | Select one vertical to exclude sensitive content your ads should avoid; only one vertical can be selected at a time. | 2026-12-05 | F244, F245 |
| `vertical_sensitivity_id` | /adgroup/create/ | — | Not stated | Sets the vertical sensitivity ID; valid only on TikTok placement with STANDARD_INVENTORY or LIMITED_INVENTORY brand safety. | 2026-12-17 | F968 |
| Web VBO placements | Not stated | TikTok; TikTok Pangle; Global App Bundle | Not stated | Lists the placements for Web VBO campaigns. | 2026-12-05 | F807 |

### Ad group: Targeting and delivery

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Age | Not stated | 18+ | Not stated | For Video Shopping Ads targeting, the age selection must be set to 18+. | 2026-12-05 | F382 |
| Age groups `age_groups` | /adgroup/create/ | AGE_18_24; AGE_25_34; AGE_35_44; AGE_45_54; AGE_55_100 | Not stated | Sets the age groups targeted; if left empty with certain targeting in some regions, the ad group defaults to the 18 and older age groups. | 2026-12-17 | F960 |
| `age_groups` | Not stated | AGE_13_17; AGE_18_24; AGE_25_34; AGE_35_44; AGE_45_54; AGE_55_100 | Not stated | Sets the age groups the ad group uses. | 2026-12-17 | F1002 |
| Audience | Promotion setup | Default audience; Create your own; Custom Audience | Not stated | Lets the advertiser target previous app installers as a Custom Audience. | 2026-12-05 | F629, F824, F850 |
| Automated keywords | Not stated | — | off by default for Key Accounts and on by default for SMB accounts | Controls whether automated keywords are used for search ads; Key Accounts must turn the toggle on to use them. | 2026-12-05 | F37–F39 |
| Behavioural targeting action scene `action_scene` | /adgroup/create/ | VIDEO_RELATED; CREATOR_RELATED; HASHTAG_RELATED | Not stated | Targets users by recent actions on related video, creator or hashtag content, over a chosen action period. | 2026-12-17 | F962 |
| Behavioural targeting user actions `video_user_actions` | /adgroup/create/ | WATCHED_TO_END; LIKED; COMMENTED; SHARED | Not stated | Targets users by video actions such as watching to the end, liking, commenting or sharing. | 2026-12-17 | F962 |
| Custom targeting criteria | Not stated | location; gender; languages; include and exclude audiences; interests and behavior; spending power; household income; device settings | Not stated | Lists the criteria available under custom targeting. | 2026-12-05 | F198 |
| Dayparting | Advanced settings | — | on | Lets you pick one consecutive hourly time period for Reach & Frequency campaigns; it is available only to select customers. | 2026-12-17 | F324, F640, F763, F768, F973 |
| Demographic targeting (Video Shopping Ads) | Not stated | location; gender; age group; language | Not stated | Lists the demographic targeting available for TikTok Shop Video Shopping Ads. | 2026-12-05 | F334 |
| Demographics | Targeting section, under Demographics | — | Not stated | For Zalo, TikTok supports only non-EU and non-NA regions under Demographics. | 2026-12-05 | F615 |
| Device models and price ranges `device_model_ids` and `device_price_ranges` | /adgroup/create/ | — | Not stated | Targets devices by model IDs or by price range; the two cannot be set together, and price ranges step in multiples of 50. | 2026-12-17 | F965 |
| `frequency` and `frequency_schedule` | /adgroup/create/ | — | Not stated | Sets how often each person sees a REACH ad within a set number of days. | 2026-12-17 | F976 |
| Frequency cap | ad group settings under Bidding and optimization | preset; custom frequency cap | Not stated | Caps how often TikTok shows an ad to the same user, using a preset or a custom number of impressions over a number of days. | 2026-12-05 | F93–F98 |
| Gender `gender` | /adgroup/create/ | GENDER_FEMALE; GENDER_MALE; GENDER_UNLIMITED | Not stated | Sets the gender value the ad group uses. | 2026-12-17 | F959, F1023 |
| Gender targeting | Not stated | Male; Female | Not stated | Sets the gender the ad group targets. | 2026-12-05 | F275 |
| Household income `household_income` | /adgroup/create/ | TOP5; TOP10; TOP10_25; TOP25_50 | Not stated | Targets households by income as a percent of ZIP codes; it applies only to Auction ads on TikTok placement in the US. | 2026-12-17 | F961 |
| iOS 14 targeting `ios14_targeting` | /adgroup/create/ | UNSET; IOS14_MINUS; IOS14_PLUS; ALL | Not stated | Sets iOS 14 targeting; IOS14_PLUS (iOS 14.5 and later) is only for Dedicated Campaigns, where ad groups must set it, and cannot be updated once set. | 2026-12-17 | F937, F964 |
| Keyword expansion | Ad group level | — | Not stated | Keyword expansion is set at the ad group level. | 2026-12-05 | F684 |
| Keyword match type | Not stated | broad match | broad match | Sets how keywords match searches; TikTok suggests broad match as the default for all keywords. | 2026-12-05 | F127 |
| Keyword targeting | Ad group level in Search Ads campaigns | — | Not stated | In Search Ads campaigns, keyword targeting is set and managed only at the ad group level. | 2026-12-05 | F573 |
| Keywords | Not stated | typed manually; CSV bulk upload | Not stated | Keywords are set at the ad group level, so products should be grouped with care. | 2026-12-05 | F316, F685 |
| Locations and zip codes `location_ids` and `zipcode_ids` | Not stated | — | Not stated | Sets the locations and zip or postal codes the ad group targets; overlapping locations, such as the US and California together, are not supported. | 2026-12-17 | F957, F958 |
| Minimum age | Advanced settings | 18; 25; 25+; 18+ | Not stated | Sets the minimum age of people targeted; choosing an age of 18 or older enables enhanced audience targeting expansion. | 2026-12-05 | F323, F331, F512 |
| Negative keywords | Not stated | account; campaign; ad group | Not stated | Negative keywords can be set at account, campaign or ad group level. | 2026-12-05 | F622 |
| `network_types` | Not stated | WIFI; 2G; 3G; 4G; 5G | Not stated | Lists the network connection types the setting accepts. | 2026-12-17 | F1023 |
| Operating system | Not stated | all systems; Android; iOS | Not stated | For website conversions that do not specify an operating system, use all systems instead of Android or iOS; separate ad groups per operating system measure each one. | 2026-12-05 | F313, F555 |
| `pacing` | /adgroup/create/ | PACING_MODE_SMOOTH; PACING_MODE_FAST | Not stated | Sets whether the budget is spread evenly over the scheduled time or spent as soon as possible; with Campaign Budget Optimization on it is set to PACING_MODE_SMOOTH. | 2026-12-17 | F1001 |
| Page visit optimization | Not stated | Profile; Hashtag; Playlist; Music Pages | Profile Page | Sets which internal page type the Page Visit campaign targets; Profile Page is the default. | 2026-12-05 | F688, F689 |
| Prime Time audience | Not stated | All; 18+ | Not stated | Prime Time supports broad audience settings such as All or 18+. | 2026-12-05 | F149 |
| Schedule | Schedule | Run the ad group continuously | Not stated | Sets when the ad group runs; running the ad group continuously is the recommended choice. | 2026-12-05 | F371 |
| Schedule start and end time | /adgroup/create/ | — | Not stated | Sets when the ad group starts and ends; times are UTC+0 in the format YYYY-MM-DD HH:MM:SS, and the end time is set automatically with SCHEDULE_FROM_NOW. | 2026-12-17 | F971, F972 |
| Schedule timezone | Not stated | local timezone; target market timezone | Not stated | Sets whether ads are scheduled in the local or target market timezone, converted to the Business Center account timezone for delivery. | 2026-12-05 | F232–F235 |
| Schedule type `schedule_type` | Not stated | SCHEDULE_FROM_NOW; SCHEDULE_START_END | Not stated | SCHEDULE_FROM_NOW (start time only) is allowed only with daily budget mode; otherwise SCHEDULE_START_END is used. | 2026-12-17 | F907 |
| `schedule_type` | /adgroup/create/ | SCHEDULE_FROM_NOW; SCHEDULE_START_END | Not stated | Sets continuous delivery from now or delivery between a start and an end time; a total budget requires a start and end time. | 2026-12-17 | F970, F971, F1020 |
| Search keyword match type `match_type` | Not stated | PRECISE_WORD; PHRASE_WORD; BROAD_WORD | Not stated | Sets how each Search Ads keyword matches the search: exact, phrase or broad. | 2026-12-17 | F952 |
| Smart Audience | Ad Group Targeting Module | — | off | Can be turned on from the Ad Group Targeting Module; it is off by default. | 2026-12-05 | F692 |
| Smart Interest & Behavior | Ad Group Targeting Module | — | on | Can be toggled on or off; it only applies after at least one Interest and Behavior is selected. | 2026-12-05 | F693, F694 |
| Smart+ Web Campaign targeting | Not stated | location; language; audience exclusion; gender | Not stated | Lists the targeting options for Smart+ Web Campaigns; gender targeting is available only to some advertisers. | 2026-12-05 | F188 |
| Spending power `spending_power` | /adgroup/create/ | ALL; HIGH | Not stated | Sets targeting by spending power; it is not supported for PRODUCT_SALES or RF_REACH. | 2026-12-17 | F959 |
| Targeting | Not stated | Custom targeting; Automatic Targeting with Audience Controls; Audience Suggestions | automatic targeting | Chooses how audiences are targeted; upgraded Smart+ campaigns start with automatic targeting. | 2026-12-05 | F198–F201, F430 |
| Targeting expansion | Device section of Purchase Intent targeting | — | on | Expands targeting in the Device section of Purchase Intent targeting; it is on by default. | 2026-12-05 | F760 |
| Targeting mode | Not stated | Broad Targeting; Narrow Targeting | Not stated | Broad Targeting uses only the ad group's required targeting settings to define the audience, while Narrow Targeting uses all of the ad group's targeting settings. | 2026-12-05 | F821, F822 |
| Targeting optimization mode `targeting_optimization_mode` | Not stated | AUTOMATIC; MANUAL | Not stated | Sets automatic or manual placement targeting; placement_type and placements are ignored for Automatic Placement. | 2026-12-17 | F908 |
| Targeting Recommendation | Ad Group > Targeting > Interest & Behavior | Select All | Not stated | Suggests interest and behavior categories once a location is chosen; Select All adds all recommended categories to the targeted interests. | 2026-12-05 | F811–F813 |
| Timezone Converter | Ads Manager | — | Not stated | Offers local timezone scheduling and automatic time conversion, and supports dayparting; dayparting should be avoided when using campaign budget optimization. | 2026-12-05 | F336, F359 |
| TopView targeting categories | Not stated | gender; interest; language; OS; geographic; age | Not stated | Lists the targeting categories available for TopView ads. | 2026-12-05 | F239 |

### Ad group: Other

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Bulk Edit fields | Not stated | Ad Status; Name; Budget; Bid; Schedule; Age; Gender; Negative Keywords | Not stated | Sets which ad group fields can be changed in bulk with Bulk Edit. | 2026-12-05 | F58 |
| `operation_status` | Not stated | ENABLE; DISABLE; FROZEN | Not stated | Turns the ad group on or off; FROZEN means the ad group is terminated and cannot be enabled. | 2026-12-17 | F988 |
| Share disabled `share_disabled` | /adgroup/create/ | true; false | false | Set to true, turns off sharing; true is valid only for certain objectives on TikTok or automatic placement. | 2026-12-17 | F954 |
| Status of duplicated ad group | Not stated | — | enabled by default | Newly duplicated ad groups are enabled by default. | 2026-12-05 | F365 |

## Ad level


### Ad: Ads and creative

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Ad caption | Not stated | — | 2 lines by default | Captions show 2 lines by default, and longer text is hidden behind the expand button. | 2026-12-05 | F131 |
| Ad enhancements and display options | Ad settings, pencil icon in Ad enhancements and display options | — | on | The Creative enhancement drawer is on by default, and the most recently used settings are saved for future campaigns. | 2026-12-05 | F676–F678 |
| Ad Format | Ad Format section when creating a Catalog Ad | Single Video; Image; image; video; Catalog video; Carousel; Real-time LIVE; Single video | Not stated | In manual Catalog Ads, the ad format is picked in the Ad Format section, where Carousel is one choice. | 2026-12-05 | F172, F248, F260, F274, F355, F477 |
| Ad format `ad_format` | /ad/create/ | SINGLE_IMAGE; SINGLE_VIDEO; LIVE_CONTENT; CAROUSEL_ADS; CATALOG_CAROUSEL | Not stated | Sets the ad format; once set to CAROUSEL_ADS or CATALOG_CAROUSEL it cannot be updated. | 2026-12-17 | F912 |
| Ad name `ad_name` | /ad/create/ | — | Not stated | Names the ad; an empty string makes the system name the ad with its ad ID. | 2026-12-17 | F910 |
| Ad operation status `operation_status` | Not stated | ENABLE; DISABLE; FROZEN | Not stated | Sets the ad as enabled or disabled; FROZEN means the ad is terminated and cannot be enabled. | 2026-12-17 | F934 |
| Ad texts `ad_texts` | /ad/create/ | — | Not stated | Lets a Search Ads Campaign ad carry up to five texts; if ad_text and ad_texts are both sent, ad_text is ignored. | 2026-12-17 | F918 |
| Ad type | Not stated | Spark ads; non-Spark ads | Not stated | Sets whether an ad is a Spark ad or a non-Spark ad; a Smart+ campaign cannot mix the two. | 2026-12-05 | F185, F186 |
| Add Promo Code or Offer | Ad Creative section | — | Not stated | Only promotional offers you select manually are eligible for delivery, and up to 35 can be selected for one ad. | 2026-12-05 | F155–F157 |
| `ad_format` | Not stated | SINGLE_IMAGE; SINGLE_VIDEO; CAROUSEL_ADS; LIVE_CONTENT | Not stated | Sets the ad format; LIVE_CONTENT is valid only for live shopping. | 2026-12-17 | F1021 |
| Affiliate Mass Authorization | TikTok Shop Creator Center in the TikTok app | — | Not stated | One setting covers all of the creator's affiliate posts; ads pause automatically if it is turned off. | 2026-12-05 | F392–F394 |
| Affiliate video authorization for Shop Ads | Creator Center privacy settings | — | Not stated | Lets an affiliate turn on or off sellers' use of their affiliate videos in Shop Ads at any time. | 2026-12-05 | F421 |
| `affiliate_posts_enabled` | Not stated | — | true | Controls affiliate posts under automatic creative selection in Product GMV Max. | 2026-12-17 | F999 |
| AI-generated Content call-to-action (AIGC CTA) | Automatic enhancements | — | Not stated | When turned on for eligible Web Traffic campaigns, AI creates CTA text and applies eligible CTA options during delivery. | 2026-12-05 | F429, F432 |
| AI-generated content disclaimer | Not stated | This ad contains AI-generated content | Not stated | Checking the toggle labels the ad as AI-generated content. The option shows only with TikTok as the sole placement and locks after submission unless the media changes. | 2026-12-05 | F268–F271 |
| AI-generated disclosure `aigc_disclosure_type` | /ad/create/ | SELF_DISCLOSURE; NOT_DECLARED | Not stated | SELF_DISCLOSURE attaches the advertiser-labeled AI-generated label to the ad; NOT_DECLARED does not. | 2026-12-17 | F930 |
| Allow direct messages from | Not stated | Everyone | Not stated | Must be set to Everyone to run TikTok Direct Messaging Ads. | 2026-12-05 | F627, F664–F666 |
| Asset Authorization | ad level settings when creating or editing a campaign | — | Not stated | A checkbox that appears only for campaigns with TikTok chosen as a placement. | 2026-12-05 | F280, F281 |
| Authorization duration | ad settings module | 7; 30; 60; 365 | Not stated | Sets the number of days the creator authorizes the post for Spark Ads. | 2026-12-05 | F497, F498 |
| Auto Remix | Not stated | — | on | Lets sellers turn Auto Remix off at any time during campaign creation or editing; Auto Remix videos are ad-only. | 2026-12-05 | F24–F26 |
| Auto-add | Not stated | — | Not stated | Refreshes creatives during delivery without replacing manually selected ones; an optional approval setting lets you review each creative first. | 2026-12-05 | F158, F159, F161 |
| Auto-generate images | Ad creative module of a GMV Max campaign | — | on | While on, applies image optimization, background generation and poster generation to creative images; it can be turned off at any time. | 2026-12-05 | F18–F21 |
| Automate Creative | Ad creatives (or Creative assets) | — | Not stated | Turns on automated creative optimization for supported non-Spark video and carousel ads and push Spark Ads; the toggle is hidden when unsupported settings are chosen. | 2026-12-05 | F30–F33 |
| Automotive auto disclaimer `auto_disclaimer_types` | Not stated | EMISSION; DISCOUNT | Not stated | Chooses one automatic disclaimer type for automotive inventory carousel ads. | 2026-12-17 | F916 |
| Auto-select creative | Not stated | — | on | When on, generates catalog carousel and video formats from catalog images and videos. | 2026-12-05 | F495 |
| Auto-selection of creatives | Not stated | custom selection mode | Not stated | Lets the system auto-select and refresh creatives in real time; switching to custom selection mode turns it off, and advertisers can reject videos. | 2026-12-05 | F27–F29 |
| Background music | Not stated | system generated; uploaded; TikTok's music library | Not stated | Sets whether the background music is system generated, uploaded, or selected from TikTok's music library. | 2026-12-05 | F808 |
| Brand Check identity | Not stated | I am not selling this brand; Trademark Owner; Authorized Promoter; Others | Not stated | Sets which identity applies for Brand Check, such as trademark owner, authorized promoter or others such as re-sellers. | 2026-12-05 | F48–F51 |
| Branded Effect link type | Not stated | Branded Effect Page; Branded Effect Camera | Not stated | For Branded Effect links, sets the destination as the Branded Effect Page or the Branded Effect Camera. | 2026-12-05 | F395 |
| Call to action (Lead Generation) | Call to action drop-down menu | Get Quote; Sign up; Special offer; Apply Now; Subscribe; Learn more; Shop now; Visit store; APPLY_NOW; BOOK_NOW; CALL_NOW; CONTACT_US; DOWNLOAD_NOW; INSTALL_NOW; LEARN_MORE; ORDER_NOW; SHOP_NOW; SIGN_UP; SUBSCRIBE; WATCH_NOW; VIEW_PROFILE; WATCH_LIVE; Apply now; Book now; Contact us; Download; Get showtimes; Join this hashtag | By default about 10-20 CTA options are pre-selected | Lists the first CTA buttons for landing page ads, which have 25 CTAs in total; Non-Spark Ads cannot use the Shoot with this effect CTA. | 2026-12-17 | F350, F386, F396, F580, F793, F838–F840, F842, F845, F1022 |
| Call to action portfolio `call_to_action_id` | /ad/create/ | — | Not stated | A CTA portfolio that overrides call_to_action when both are sent; Live Shopping Ads with SHORT_VIDEO_LIVE must use call_to_action WATCH_LIVE. | 2026-12-17 | F919 |
| Call to action text (Call Ads) | Not stated | — | Call now | Call Ads use Call now as the call to action text. | 2026-12-05 | F609 |
| Caption variations mode | Not stated | Show through ads only | Not stated | When testing several caption variations, sets the ads to the 'Show through ads only' mode. | 2026-12-05 | F361 |
| Carousel type | Not stated | VSA Carousel; Standard Carousel | Not stated | VSA Carousel supports Non-Spark Ads only, while Standard Carousel supports Spark Ads and Non-Spark Ads. | 2026-12-05 | F206 |
| Clickable disclaimer | Clickable tab in the Add Disclaimer window | — | Not stated | Creates a clickable disclaimer from the Clickable tab. | 2026-12-05 | F272 |
| Collage Carousel | Automatic enhancements and display options, under the ad creative section | — | on | Turns the collage carousel on or off for an ad; it is on by default for duplicated and newly created campaigns. | 2026-12-05 | F71–F73 |
| Countdown Sticker | Not stated | — | Not stated | Adds a countdown sticker to a Single Video ad; tapping it opens a reminder setup page, and its size and position can be adjusted in Ads Manager. | 2026-12-05 | F715, F717, F718 |
| Creative assets | Creative assets section | custom selection mode | Not stated | The section must be in custom selection mode to find the Playable Ads entry. | 2026-12-05 | F500 |
| Creative authorized `creative_authorized` | /ad/create/ | — | false | Lets TikTok show video ads in the TikTok For Business Creative Center; it is valid only for non-US advertisers and video ads. | 2026-12-17 | F936 |
| Creative auto enhancement `creative_auto_enhancement_strategy_list` | /ad/create/ | VIDEO_QUALITY; MUSIC_REFRESH; IMAGE_QUALITY; IMAGE_RESIZE | Not stated | Chooses automatic creative enhancements; the default depends on the advertiser's allowlist status for enabled-by-default enhancements, otherwise it is an empty list. | 2026-12-17 | F923 |
| Creative Center checkbox | Ads Manager ad setup | — | Not stated | Leaving the checkbox unticked keeps the ad out of Creative Center. | 2026-12-05 | F706 |
| Creative format | Not stated | Singular Media Card; Media Card | Not stated | Sets the creative format for Streaming Ads. | 2026-12-05 | F387 |
| Creative generation | Add optimizations in Manage creatives | — | Not stated | Turns on auto-generated videos. | 2026-12-05 | F22 |
| Creative source | Not stated | TikTok Post; uploaded video | Not stated | Sets whether the creative is a TikTok Post that belongs to the selected Identity or an uploaded video. | 2026-12-05 | F385 |
| Creative type `creative_type` | /ad/create/ | SHOP_PDP; SHOP_PLP; SHORT_VIDEO_LIVE; DIRECT_LIVE; PSA; CUSTOM_INSTANT_PAGE; AUTO_INVENTORY_INSTANT_PAGE | Not stated | Sets the creative type for shopping and special scenarios; SHOP_PLP takes 6 to 50 product links and DIRECT_LIVE allows one live room per campaign. | 2026-12-17 | F935 |
| Creator content sources | Not stated | TikTok One production; Content Suite videos; specific video codes | Not stated | Lists where creator content for auto-selected creatives comes from. | 2026-12-05 | F674 |
| CTA module | Advanced settings | Dynamic CTA; AIGC CTA | Not stated | The CTA module is set automatically in advanced settings, where CTAs can be deleted or added; Performance Ads other than GMV Max can use Dynamic CTA and AIGC CTA. | 2026-12-05 | F397, F398 |
| Dark post status `dark_post_status` | /ad/create/ | ON; OFF | ON | A dark post does not appear on the creator's homepage; OFF is allowed only if neither the identity nor the ad account enforces Show through ads only mode. | 2026-12-17 | F917 |
| Deeplink format type `deeplink_format_type` | /ad/create/ | UNIVERSAL_OR_APP_LINK; SCHEME_LINK | Not stated | Required with deeplink for Traffic ads with the DESTINATION_VISIT goal; it cannot be updated once set. | 2026-12-17 | F925 |
| Deeplink type `deeplink_type` | /ad/create/ | NORMAL; DEFERRED_DEEPLINK | NORMAL | Sets the deeplink type; deferred deeplinks are allowlist-only and not supported for IOS14_CAMPAIGN campaigns. | 2026-12-17 | F924 |
| Destination | Destination section | shop homepage; shop product feed | Not stated | Sets whether a shop ad sends users to the shop homepage or the shop product feed. | 2026-12-05 | F194 |
| Destination Link | TikTok Ads Manager | — | Not stated | A Destination Link can be added to a Spark Ad only through TikTok Ads Manager and cannot be added to an existing Spark Ad. | 2026-12-05 | F682, F683 |
| Destination page | Destination page section of the ad | From Library | Not stated | Opens the Instant Page library to choose a destination page. | 2026-12-05 | F412 |
| Destination URL | Ad details section of the Catalog Ad | — | Not stated | Adding a URL here builds URL parameters for the catalog ad; UTM parameters built in Ads Manager override other parameters. | 2026-12-05 | F255, F256 |
| Disclaimer type `disclaimer_type` | /ad/create/ | TEXT_LINK; TEXT_ONLY | Not stated | Sets the disclaimer as a clickable text link or as text only. | 2026-12-17 | F931 |
| Display Card | Interactive Add-on pop-up | Card | Not stated | Adds a Display Card to an ad; it needs an uploaded image that you select and confirm in the Display Card setup. | 2026-12-05 | F475, F476 |
| Duet and Stitch | original video | — | Not stated | Duet and Stitch work only for Spark Ads with the toggles enabled on the original video; Non-Spark Ads do not support them. | 2026-12-05 | F846 |
| Duet and stitch status `item_duet_status` and `item_stitch_status` | /ad/create/ | ENABLE; DISABLE | Not stated | Turns duet and stitch on or off for the TikTok post used as a Spark Ad; they apply only when promotional_music_disabled is false. | 2026-12-17 | F915 |
| Dynamic call-to-action | Not stated | Shop Now; View Now; Get it Now; Buy Today; Buy Here; Learn More; Order Here; Shop; Buy it Now; Buy Now | Not stated | Sets the dynamic call-to-action button text that the ad can show. | 2026-12-05 | F259, F262 |
| Dynamic destination `dynamic_destination` | /ad/create/ | DLP; UNSET | Not stated | Sets the Dynamic Landing Page destination; it cannot be DLP when promotion_type is APP_ANDROID or APP_IOS. | 2026-12-17 | F928 |
| Dynamic format `dynamic_format` | /ad/create/ | UNSET; DYNAMIC_CREATIVE | Not stated | Sets the dynamic creative format; a DYNAMIC_CREATIVE ad must have vertical_video_strategy set to UNSET. | 2026-12-17 | F914 |
| Edit creatives | Not stated | — | Not stated | Toggle on for one-to-one video and product card mapping when the catalog has image and video links; toggle off for one video across several product cards or image-only links. | 2026-12-05 | F579, F582 |
| Exclude auto-selected videos | Not stated | content source; creator; video caption text; video creation date; individual video | Not stated | Auto-selected videos can be excluded by these criteria. | 2026-12-05 | F675 |
| Fallback type `fallback_type` | /ad/create/ | APP_INSTALL; WEBSITE; UNSET | Not stated | Sets what users without the app are sent to; WEBSITE requires landing_page_url. | 2026-12-17 | F926 |
| Flight and destination secondary text | Not stated | Custom Label | Not stated | Takes the text from Custom_Label_1 when Custom Label is selected. | 2026-12-05 | F326 |
| Format | Not stated | Dynamic format; Single video or image | Not stated | Sets the catalog ad format; Add videos to catalog and Autoselect from catalog are available only for these formats. | 2026-12-05 | F469, F471 |
| Generate ad card toggle | Automatic enhancements and display options, or as an independent toggle in ad settings | — | Not stated | Toggle for Web campaigns with video and carousel ads in the TikTok feed, and it can be turned off at any time. | 2026-12-05 | F99–F101 |
| Gesture | Premium add-on, then Gesture, in the Interactive Add-on pop-up | — | Not stated | Adds a Gesture add-on to Reach campaigns (Reach & Frequency, TopView and Auction reach); the Identity toggle makes it a Spark ad or a non-Spark ad. | 2026-12-05 | F723–F725 |
| Hotel secondary text | Not stated | Custom Label; Rating | Not stated | Custom Label takes the text from Custom_Label_1; with Rating selected, it shows ratings or review information. | 2026-12-05 | F325, F328 |
| Identity | Identity field, when creating an ad | Use TikTok account; TikTok account; Custom Identity; Use other authorized account or post; Use account owned by you | Not stated | Turning it on creates a Spark Ad that uses your linked TikTok account or authorized posts; turning it off creates a Non-Spark In-Feed ad with a Custom Identity. | 2026-12-05 | F435, F466, F470, F492, F616, F697, F698, F705, F710–F713, F716, F784, F799, F802, F823 |
| Identity type `identity_type` | /ad/create/ | CUSTOMIZED_USER; AUTH_CODE; TT_USER; BC_AUTH_TT | Not stated | Sets which identity the ad runs under; BC_AUTH_TT also needs identity_authorized_bc_id. | 2026-12-17 | F911 |
| Industry of Promoted Products | Not stated | E-commerce | Not stated | Selecting E-commerce enables the AI product-detail features of Smart Video. | 2026-12-05 | F798 |
| Instant Page video auto-play with sound | Not stated | — | on | Sets whether videos within an Instant Page play automatically with sound; it is on by default. | 2026-12-05 | F714 |
| Interactive add-ons | Not stated | Gesture; Story Selection; Shake Surprise; Super Like | Not stated | Lists the interactive add-ons that TopView supports. | 2026-12-05 | F238 |
| Marketing account videos | Not stated | — | on by default | Uses videos from authorized marketing accounts under the same store for LIVE GMV Max; the Official TikTok Account must be selected as the LIVE source. | 2026-12-05 | F128–F130 |
| Multi-link ad destination | Not stated | website link; deeplink; product listing page; product description page | Not stated | Sets the destination type for each link in a multi-link ad. | 2026-12-05 | F132 |
| Music source | Music Builder page | For You; Liked; History; Uploaded | Not stated | Sets where the music for an ad comes from on the Music Builder page. | 2026-12-05 | F805 |
| Only show as ads | Ads Manager when creating Spark Ads | on; off | Not stated | Lets a member who can show a post on the TikTok profile and as ads switch it to show only as ads. | 2026-12-05 | F518 |
| Only show in ads | Ad settings | — | Not stated | Keeps the post out of organic placements. | 2026-12-05 | F803 |
| Page category `tiktok_page_category` | /ad/create/ | PROFILE_PAGE; OTHER_TIKTOK_PAGE; TIKTOK_INSTANT_PAGE | Not stated | Required when optimization_goal is PAGE_VISIT; it cannot be updated after creation. | 2026-12-17 | F922 |
| Paid and organic optimization | ad settings page | — | on by default | Adds a destination-link anchor to selected organic posts used as Spark Ads; advertisers using third-party brand safety measurement are opted out automatically. | 2026-12-05 | F137–F141 |
| Potential connections and Others messaging permissions | Not stated | — | Inbox | Sets the messaging permission for potential connections and others. | 2026-12-05 | F210 |
| Preferred video gallery sort | Not stated | — | posted time | Sets how the preferred video gallery sorts its videos. | 2026-12-05 | F625 |
| Preferred videos | Top of the gallery in Autoselect videos mode | — | Not stated | When turned on, the system prioritizes up to 10 videos selected as preferred. | 2026-12-05 | F624, F626 |
| Product GMV Max creative mode | Not stated | AUTO_SELECTION; CUSTOM_SELECTION | Not stated | Sets creative selection for Product GMV Max: automatic from up to 20 identities, or custom from up to 50 posts. | 2026-12-17 | F999 |
| Promotional music disabled `promotional_music_disabled` | /ad/create/ | true; false | true | Controls whether promotional music is disabled on a Spark Ad; the duet and stitch settings apply only when it is false. | 2026-12-17 | F915 |
| Publish mode | Not stated | Automatic | Automatic | Sets how auto-generated videos are published; Automatic publishes them after generation and moderation. | 2026-12-05 | F23 |
| Recommended Creatives strategies | Not stated | Remix; Hook/Avatar; Music; Caption; Add CTA | Not stated | Lists the strategies Recommended Creatives may use, depending on objective, language and assets. | 2026-12-05 | F160 |
| Require review before use | Recommended tab | — | Not stated | When selected, AI-generated creatives on the Recommended tab go through approval before use. | 2026-12-05 | F15 |
| Resso CTA | Not stated | — | Learn more | Sets the call to action on Resso ads, which is Learn more by default. | 2026-12-05 | F772 |
| Review sort order | Not stated | relevance; most recent | Not stated | Sets how customer reviews sort; in the United States and European Union reviews sort by most recent by default, and elsewhere by relevance by default. | 2026-12-05 | F816–F818 |
| Saved carousel assets | Carousels sub-tab of the Creative Library | — | Not stated | Saved carousel assets are chosen at the ad level from the Carousels sub-tab of the Creative Library. | 2026-12-05 | F434 |
| Shop Ads commission rate | Affiliate Collaboration | — | Not stated | Toggle that lets you turn on the Shop Ads commission rate and choose a rate for your ads. | 2026-12-05 | F407 |
| Shop Ads type | Not stated | Store Promotion Ads | Not stated | Sets the Shop Ads type used when the ad is created. | 2026-12-05 | F195 |
| Show through ads only | Ads Manager | — | on | Posts set to Show through ads only no longer appear under the TikTok posts tab in Creative Library, and partners cannot turn the toggle off when creating Spark Ads. | 2026-12-05 | F70, F648, F658–F661 |
| Smart Cover Image Selection | Not stated | — | on | Picks the cover image for carousel ads based on performance. | 2026-12-05 | F436 |
| Smart Creative | Ads Manager | — | Not stated | Lets the advertiser turn off Smart Creative generated creatives in Ads Manager at any time. | 2026-12-05 | F795, F796 |
| Smart+ generated creatives | TikTok Ads Manager | — | Not stated | Smart+ generated creatives can be turned off at any time. | 2026-12-05 | F183 |
| Smart Video style | Not stated | Dynamic; Peaceful | Not stated | Sets the style of the Smart Video. | 2026-12-05 | F759 |
| Smart+ Web ad formats | Not stated | Non-Spark ads; Spark ads; Product Information and ad variation; Display Cards | Not stated | Lists the ad formats for non-catalog Smart+ Web campaigns, including interactive add-ons. | 2026-12-05 | F189 |
| Spark Ads recommendation filters | Spark Ads recommendation page | Country filter; Ads industry filter | Not stated | Adds optional extra filters to the Spark Ads recommendation page. | 2026-12-05 | F695 |
| Standard call-to-action | Not stated | Shop Now; Contact Us; Apply Now; Play Game; Install Now; Get Showtimes; Experience Now; Sign Up; Pre-Order Now; Order Now; Subscribe; Get Tickets Now; Listen Now; Read More; Download; Learn More; Visit Store; Book Now; Watch Now; View Now; Get Quote; Interested | Not stated | Sets the standard call-to-action button text shown on an ad. | 2026-12-05 | F261, F263–F267 |
| Story Selection video source | Not stated | Asset Library; Spark Ad | Not stated | Sets where the main Story Selection video comes from: the Asset Library or a Spark Ad. | 2026-12-05 | F789 |
| Sub-video cover image | Not stated | — | first frame of the video | Sets the cover image for a sub-video; it uses the first frame of the video unless a custom cover is uploaded. | 2026-12-05 | F788 |
| Suggested assets | Not stated | Add upon my approval; Auto-add and notify; Don't Add | Not stated | Sets how suggested assets are handled where approval controls are available. | 2026-12-05 | F427 |
| Thumbnail | Not stated | — | first frame | For an uploaded video with no thumbnail selected, TikTok Ad Network uses the first frame as the thumbnail. | 2026-12-05 | F806 |
| TopView ad format | Not stated | Spark Ads; Non-Spark Ads | Not stated | Sets whether a TopView ad runs as a Spark Ad or a Non-Spark Ad. | 2026-12-05 | F237 |
| TopView link destination | Not stated | web-view pages; TikTok internal pages | Not stated | Sets where a TopView ad can link, to web-view pages or TikTok internal pages such as hashtag, Branded Effect, account and video pages. | 2026-12-05 | F236, F841 |
| Travel card CTA button | Ads Manager campaign settings | — | Not stated | Its button text comes from the Ads Manager campaign settings. | 2026-12-05 | F327 |
| Travel card primary text | Not stated | Discount; Custom Label | Not stated | Stays blank when neither Discount nor Custom Label is selected; Custom Label takes the text from Custom_Label_0. | 2026-12-05 | F329, F330 |
| URL link | Ad creative level | — | Not stated | For Instant Messaging URL, the URL link is entered at the ad creative level. | 2026-12-05 | F645 |
| Use catalog creative | Ad details | — | Not stated | Turning it on makes the carousel editor available, to pick a recommended template and change its background, text and stickers. | 2026-12-05 | F699, F700 |
| Use TikTok account to deliver Spark Ads | Ad tab of the ad creation page | — | Not stated | Toggling it on uses a TikTok account to deliver Spark Ads before an account is connected. | 2026-12-05 | F543 |
| Use TikTok Multilingual tool | Ads generation | — | Not stated | Turns on the Multilingual tool when it is available; it needs a Smart+ campaign type with an objective that supports Smart+. | 2026-12-05 | F701, F702 |
| Vertical video strategy `vertical_video_strategy` | /ad/create/ | UNSET; SINGLE_VIDEO; CATALOG_VIDEOS; CATALOG_UPLOADED_VIDEOS; LIVE_STREAM | Not stated | Sets the vertical video source; it must be UNSET when dynamic_format is DYNAMIC_CREATIVE, and CATALOG_UPLOADED_VIDEOS is allowlist-only. | 2026-12-17 | F914 |
| Video code authorization | Settings menu of each affiliate post in the TikTok app | — | Not stated | Turns on video code authorization for a single affiliate post. | 2026-12-05 | F391 |
| Video selection | Top right of the creative assets menu | Auto-select videos; manual selection; automatic selection; custom selection | Not stated | Auto-select videos explores all existing and future videos with no cap; the page recommends it over manual selection. | 2026-12-05 | F320, F673 |
| Video source | Ad level | affiliate post; TikTok post; Real-time LIVE | Not stated | Sets whether the ad uses an existing TikTok post or Real-time LIVE, which needs no TikTok post before the livestream starts. | 2026-12-05 | F11, F801, F804 |
| Video-to-LIVE creatives | Not stated | — | all available videos | Sets which videos from the selected TikTok account are used as video-to-LIVE creatives. | 2026-12-05 | F315 |
| Voice | Under Voice | Clone; stock voice | Not stated | Clone reuses the original speaker's voice; a stock voice can be picked instead. | 2026-12-05 | F657 |
| Voiceover | Not stated | AI-recommended; Yes | Not stated | A target language must be selected when voiceover is AI-recommended or Yes. | 2026-12-05 | F672 |
| Voting Sticker | Voting Sticker Editor | — | Not stated | Adds a voting topic with two options to a video ad; the editor sets sticker color, display angle, placement and size, and viewers can vote only once. | 2026-12-05 | F719–F722 |

### Ad: App promotion

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| App platform | Not stated | Android; iOS | Not stated | Only one app, either Android or iOS, can be selected per ad. | 2026-12-05 | F553 |
| App promotion ad format | Not stated | Non-Spark Ads; Spark Ads | Not stated | Lists the ad formats for app promotion, for both install and retargeting. | 2026-12-05 | F744 |
| Deeplink type | Not stated | Scheme; App Link; Universal Link | Not stated | Lists the deeplink types supported for retargeting campaigns. | 2026-12-05 | F294 |

### Ad: Catalog and commerce

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| All-products toggle | Not stated | — | off | Sets whether all products are featured; it is off by default for existing Full Shop campaigns, and clicking Apply turns it on. | 2026-12-05 | F480, F482 |
| Automotive display fields `product_display_field_list` | Not stated | DEALER_NAME; MAKE; MODEL; YEAR; MILEAGE; PRICE; SALE_PRICE | Not stated | Chooses up to two fields to show on automotive inventory carousel ads. | 2026-12-17 | F916 |
| Product details | Not stated | All products; Specific products | Not stated | Sets which catalog products the ad features: All products features every product, and Specific products lets you choose a set of products. | 2026-12-05 | F467, F468, F491, F494 |
| Product search by | Not stated | SKU ID; Title; Brand; SPU ID; Product ID | Not stated | Search for catalog video products by SKU ID, Title, Brand, SPU ID or Product ID. | 2026-12-05 | F613 |
| Product Source | Not stated | TikTok Shop | Not stated | For a Video Shopping Ad under the Sales objective, select TikTok Shop as the Product Source. | 2026-12-05 | F332 |
| Product source shop | Product source details section | — | Not stated | Chooses the TikTok Shop that supplies the products for the ad. | 2026-12-05 | F487 |
| Product specific type `product_specific_type` | /ad/create/ | ALL; PRODUCT_SET; CUSTOMIZED_PRODUCTS | Not stated | For catalog video shopping ads, sets which products show: CUSTOMIZED_PRODUCTS uses sku_ids and PRODUCT_SET uses item_group_ids or product_set_id. | 2026-12-17 | F913 |
| Shopping ads deeplink type `shopping_ads_deeplink_type` | /ad/create/ | NONE; CUSTOM; SHOPPING_ADS | NONE | Sets the deeplink type used for shopping ads. | 2026-12-17 | F927 |
| Shopping ads fallback type `shopping_ads_fallback_type` | /ad/create/ | DEFAULT; CUSTOM; SHOPPING_ADS | Not stated | Sets the fallback type used for shopping ads. | 2026-12-17 | F927 |

### Ad: Measurement and events

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Ad tracking fields | /ad/create/ | — | Not stated | Attaches tracking pixel, app, offline event set and message event set IDs, plus impression and click tracking URLs, to the ad. | 2026-12-17 | F932 |
| App events | Tracking section of the ad | — | Not stated | Selecting your app next to App events enables app event tracking. | 2026-12-05 | F554 |
| Supported macros | Not stated | IDFA; GAID; IP; SL; UA; PLACEMENT; CALLBACK_PARAM; CALLBACK_URL; CAMPAIGN_NAME; CAMPAIGN_ID; AID_NAME; AID; CID_NAME; CID | Not stated | Lists the macros TikTok supports. | 2026-12-05 | F197 |
| Third party setting | Third party setting module on the ad creation page | — | Not stated | Holds the app's Default Impressions Tracking URL and Tracking URLs. | 2026-12-05 | F656 |
| Tracking URL | Events Manager | — | Not stated | Lets you set up a campaign's tracking URL directly in Events Manager. | 2026-12-05 | F142 |
| URL parameter macros | Not stated | __CAMPAIGN_NAME__; __CAMPAIGN_ID__; __AID_NAME__; __AID__; __CID_NAME__; __CID__; __PLACEMENT__ | Not stated | Placeholder macros that are filled into URL parameter values. | 2026-12-17 | F921 |
| UTM parameters | Not stated | utm_source; utm_medium | Not stated | TikTok can automatically add UTM parameters such as utm_source and utm_medium to the ad URL; TikTok recommends its URL builder tool for setting them up. | 2026-12-05 | F847, F848 |
| UTM parameters `utm_params` | /ad/create/ | utm_source; utm_medium; utm_content; utm_campaign | Not stated | Adds up to 14 key-value UTM pairs to the ad URL; the utm keys are case-sensitive. | 2026-12-17 | F920 |

### Ad: Other

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Ad authorization toggle | video settings | — | Not stated | Turning off the ad authorization toggle ends TikTok's licence to Project Content after the initial 2-year period; otherwise it renews automatically for further 2-year periods. | 2026-12-05 | F833, F834 |
| Automated chat | Not stated | — | automated chat flow | Lets you choose response types, such as collecting user contacts; choosing the Leads goal makes the automated chat flow the default. | 2026-12-05 | F598, F599 |
| Brand safety post-bid partner | /ad/create/ | UNSET; DOUBLE_VERIFY; IAS; ZEFR | Not stated | Sets the post-bid brand safety verification partner for the ad. | 2026-12-17 | F933 |
| Bulk Edit fields | Not stated | Ad Status; Name; Creative; Text; Destination Link | Not stated | Sets which ad fields can be changed in bulk with Bulk Edit. | 2026-12-05 | F60 |
| Instant Form | Destination section | — | Not stated | An Instant Form is created or attached at the ad level after the ad group is set up. | 2026-12-05 | F785 |
| Viewability post-bid partner `viewability_postbid_partner` | /ad/create/ | UNSET; MOAT; DOUBLE_VERIFY; IAS; ZEFR | Not stated | Sets the post-bid viewability partner; TikTok recommends MOAT over vast_moat_enabled. | 2026-12-17 | F933 |

## Tools level


### Tools: Ads and creative

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Add avatar | Narration tab | — | Not stated | Checking Add avatar makes TikTok generate an auto-selected avatar. | 2026-12-05 | F460, F463 |
| Ads objective filter | Spark Ads recommendation page | Awareness; Conversion | Not stated | Filters the Spark Ads recommendations by Awareness or Conversion objective. | 2026-12-05 | F696 |
| Authorization period | Content Suite | — | 365-day authorization period | Spark authorization requests in Content Suite default to this period. | 2026-12-05 | F679 |
| Auto Mode toggle | Not stated | Manual; Auto | Not stated | Switches the mode between Manual and Auto; switch before starting a new chat to use Auto Mode. | 2026-12-05 | F671 |
| Auto-fix | Not stated | copyright detection; dimension fix; resolution fix | Not stated | Auto-fix checks ad creatives for these issues; dimension fix is available only for non-Spark Ads, and a copyright fix notification can be ignored if you hold the music usage rights. | 2026-12-05 | F667–F670 |
| Automation setting | Not stated | Auto-add; Review before adding; Don't add | Not stated | Sets whether each Recommended Group is added automatically, reviewed before adding, or not added. | 2026-12-05 | F240, F241 |
| Auto-sync | Not stated | — | off | Videos authorized in Content Suite within TikTok One do not sync automatically unless it is turned on. | 2026-12-05 | F680 |
| Avatar | Avatar tab | — | Not stated | After narration is generated, you can pick other avatars and edit your avatar in this tab. | 2026-12-05 | F461 |
| Crop | video editor | custom; 9:16; 1:1; 16:9 | Not stated | Sets the crop option for a video in the video editor. | 2026-12-05 | F530 |
| Dreamina Seedance model | model dropdown after selecting the video generation function | Fast; Mini; Standard | Standard | Sets which Dreamina Seedance model generates the video; the models available depend on access tier. | 2026-12-05 | F226–F231 |
| Effects | Effects option in the TikTok Ads Manager Video Editor | — | Not stated | Lets you choose video effects in the TikTok Ads Manager Video Editor. | 2026-12-05 | F416 |
| Full Screen toggle | top right corner of the media track in the video editor | — | Not stated | Toggles the full-screen setting of a media track in the video editor. | 2026-12-05 | F529 |
| Mask options | Mask options panel on the back side | — | Not stated | Sets avatar size, shape and background style. | 2026-12-05 | F462 |

### Tools: Audiences and data

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Audience Controls | Tools tab under the Settings section | Custom; Lookalike | deselect the age range below the Audience Controls minimum age | Sets audience exclusions and minimum age; new ads prefill from these settings and can be overridden during campaign creation. | 2026-12-05 | F590–F593 |
| Audience type | Not stated | ENGAGEMENT; APP; PIXEL; LEAD_GENERATION; TIKTOK_SHOP; ENGAGEMENT_ORGANIC_VIDEO; ENGAGEMENT_LIVE_VIDEO; OFFLINE | Not stated | Sets the type of audience, which indicates its source of data. | 2026-12-17 | F1024 |
| Auto-refresh | Not stated | — | turned on by default | Refreshes the Custom Audience automatically; it can be turned on when the audience is created and is on by default for audiences created with Reach and Frequency. | 2026-12-05 | F379, F388, F389, F403, F445, F458 |
| Autorefresh | Not stated | — | on | Refreshes the lead generation Custom Audience automatically; it is on by default. | 2026-12-05 | F730 |
| `calculate_type` | Not stated | FIRST_SHA256; FIRST_MD5; EMAIL_SHA256; PHONE_SHA256; IDFA_SHA256; IDFA_MD5; GAID_SHA256; GAID_MD5; MULTIPLE_TYPES | Not stated | Sets the encryption type of identifiers in a customer file; MULTIPLE_TYPES is File API only. | 2026-12-17 | F1025 |
| Custom audience type | Not stated | Lead Generation; Engagement; App Activity; Website; Traffic; Challenge; Premium Audience; Business Account | Not stated | Sets which custom audience type Audience Insights works with. | 2026-12-05 | F250 |
| Custom insights | Not stated | industry or topic; predicted age; predicted gender; device language; geographic region | Not stated | Lets advertisers select the target audience by industry or topic, predicted age, predicted gender, device language and geographic region. | 2026-12-05 | F80 |
| Encryption method | Not stated | MD5; SHA256 | Not stated | Sets the encryption used for uploaded audience content, which must be all uppercase or all lowercase before encryption. | 2026-12-05 | F390 |
| Event posted back | Not stated | — | Install | Sets which event is posted back for App Activity audiences; Install is posted back by default unless another event is configured. | 2026-12-05 | F457 |
| Exclude People | Exclude People | — | Not stated | Lets you exclude people from an engagement audience by entering the engagement type, time period and Ad Group ID. | 2026-12-05 | F401 |
| Include (lead generation Custom Audience) | Include section of a lead generation Custom Audience | — | Not stated | Sets the engagement type and time period that define who is included in the lead generation Custom Audience. | 2026-12-05 | F729 |
| Linking method | Not stated | phone/email/username; QR code | Not stated | Sets how to log in when linking for Business Account Audiences. | 2026-12-05 | F426 |
| Lookalike Audience device users | Tools tab, then Audience Manager | Android users; iOS users; both | Not stated | When creating a Lookalike Audience, sets whether it includes Android users, iOS users, or both. | 2026-12-05 | F373, F374 |
| Lookalike audience size | Not stated | Narrow; Balanced; Broad; NARROW; BALANCED; BROAD | Not stated | Sets the size of a lookalike audience; a manual refresh keeps its size and the auto-refresh schedule. | 2026-12-17 | F738, F741, F1026 |
| Lookalike system | Not stated | ALL; IOS; ANDROID | Not stated | Sets which system the lookalike audience is built for. | 2026-12-17 | F1026 |
| Lookback window (Business Account Audience) | Not stated | 7; 14; 30; 60; 90; 180 | Not stated | Sets the lookback window for a Business Account Audience. | 2026-12-05 | F349, F402 |
| Lookback window (`retention_days`) | Not stated | 7; 14; 30; 60; 90; 180 | Not stated | Sets the lookback window used to build the lookalike audience. | 2026-12-17 | F1026 |
| MAID header | Not stated | MAID; MAID_MD5; MAID_SHA 256 | Not stated | Sets the MAID header type for uploaded device IDs, which use GAID for Android or IDFA for iOS. | 2026-12-05 | F437 |
| Shop Activity action window | Not stated | 7; 14; 30; 60; 90; 180 | Not stated | Sets how recent the shop actions are for a Shop Activity audience. | 2026-12-05 | F380 |
| Source Custom Audience | Not stated | Contain; Omit | Not stated | Contain includes the source Custom Audience so ads show to both the Lookalike and Custom Audience; Omit excludes it so ads show only to the Lookalike Audience. | 2026-12-05 | F375, F376 |
| Website Traffic audience | Include | — | Not stated | Sets the event type, time period and pixel that define a Website Traffic audience. | 2026-12-05 | F444 |

### Tools: Catalog and commerce

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Add products (Streaming Ads catalog) | Not stated | Manually Add; Data Feed Schedule; Upload File; Manual; Data Feed; File Upload | Not stated | Sets how products are added to a Streaming Ads catalog; Data Feed Schedule refreshes on a schedule and is recommended for inventory feeds. | 2026-12-05 | F502, F503, F506 |
| Auto-add images | Settings, in Automatic catalog features, in Catalog Manager | — | on | Adds eligible publicly available product-page images to the catalog; turning it off lets you keep or remove previously added images. | 2026-12-05 | F288–F292 |
| Automatic product linking | Creative Library, setting icon in the top right corner | — | turned on by default | Automatic product linking in the Creative Library can be turned off at any time. | 2026-12-05 | F150, F151 |
| `availability` | Not stated | in stock; available for order; preorder; out of stock; discontinued | Not stated | Sets the availability status of an O2O item. | 2026-12-05 | F303 |
| availability | Not stated | in stock; available for order; preorder; out of stock; discontinued | Not stated | Catalog field for product availability; it accepts only the listed values. | 2026-12-05 | F356 |
| Catalog Listing Ads | Catalog Manager menu (new catalog); Settings tab of Catalog Manager (existing catalog) | — | Not stated | Turns Catalog Listing Ads on or off, which opts a catalog's products in or out of listing ads in select markets. | 2026-12-05 | F826–F829 |
| Catalog product source | Not stated | manually; data feed schedule; file upload | Not stated | Sets how catalog products are added: manually, by data feed schedule, or by file upload. | 2026-12-05 | F549 |
| Catalog rule option | Not stated | Save and apply; Apply now and to future upload | Not stated | Sets how a catalog rule applies: Save and apply covers every later catalog update; Apply now and to future upload covers the latest catalog and all future updates. | 2026-12-05 | F377, F378 |
| Category | Trending reports | — | Google Category | Sets the product category in trending reports; it uses the Google Category from your catalog by default. | 2026-12-05 | F66 |
| `condition` | Not stated | EXCELLENT; GOOD; FAIR; POOR; OTHER | Not stated | Sets the item condition; accepts the listed values. | 2026-12-05 | F302 |
| `content_type` | Not stated | vehicle; product; product_group | Not stated | Sets whether content_id is a sku_id (product) or an item_group_id (product_group). | 2026-12-17 | F306, F1039, F1059 |
| Data feed URL | Not stated | http; https; ftp; sftp | Not stated | Sets the protocol of the data feed URL; password-protected URLs need login details. | 2026-12-05 | F504 |
| Enhanced Catalog Review (ECR) | Not stated | — | on | Turns off automatically when available products fall below a set threshold; it is on by default for a newly created catalog. | 2026-12-05 | F773, F774 |
| `fuel_type` | Not stated | DIESEL; ELECTRIC; FLEX; GASOLINE; HYBRID; OTHER | Not stated | Sets the vehicle fuel type; accepts the listed values. | 2026-12-05 | F299 |
| Industry | Not stated | Auto - Inventory; Auto - Model; Flight; Hotel; Destination (beta) | Not stated | Sets the industry when creating an automotive or travel catalog. | 2026-12-05 | F501, F505 |
| `price` | Not stated | — | USD | Price is a cost followed by an ISO currency code with a space, and must match the catalog's default currency. | 2026-12-05 | F298, F301 |
| Price currency | Not stated | — | follows the catalog's target country by default | Sets the price currency of catalog products; by default it follows the catalog's target country. | 2026-12-05 | F357 |
| Product Set product search | Not stated | SKU ID; SPU ID; Title; Brand; Product ID | Not stated | When manually selecting Product Set products, sets which field is used to search for them. | 2026-12-05 | F757 |
| Product source settings (display rules and upload schedule) | Settings tab of a product source | — | Not stated | Holds the display rules and the upload schedule for a product source. | 2026-12-05 | F548 |
| `vehicle_type` | Not stated | — | car_truck | Defaults to car_truck when no value is supplied; accepts the listed vehicle types. | 2026-12-05 | F300 |

### Tools: Leads

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Auto lead capture | Leads Center in Ads Manager | — | Not stated | When enabled, captured responses appear in real time in Leads Center in Ads Manager. | 2026-12-05 | F36 |
| Consent checkbox | Privacy section | Optional; required | required | Sets whether the consent checkbox is required; it is required by default, so people cannot submit an Instant Form without checking it. | 2026-12-05 | F472, F474 |
| Custom Columns | Instant form tab | — | Not stated | Chooses which Instant Form metrics are displayed. | 2026-12-05 | F304, F305 |
| Custom component | Add component at the bottom of the Content tab | — | Not stated | Adds a custom component to a lead form during creation; there are 8 custom component types to choose from. | 2026-12-05 | F112, F113 |
| Custom disclaimer | Privacy | — | Not stated | Turning on Custom disclaimer lets you add your own consent text. | 2026-12-05 | F473 |
| Custom question type | Not stated | Short Answer; Multiple Choice; Appointment Scheduling; Conditional Answer; Image Question | Not stated | Sets the type of each custom question on a blank form. | 2026-12-05 | F205 |
| Form fields | Not stated | Introduction; Name; Phone Number; Email; Country; City | Not stated | Sets which fields the lead form asks potential customers to provide. | 2026-12-05 | F366 |
| Form layout | Tools tab, then Instant page | Card layout; Form Card format | Not stated | Sets the layout of a lead form; the Card layout uses a Welcome Page as its first page and only the Card layout requires it. | 2026-12-05 | F344, F345, F367 |
| Form Type | Not stated | More Volume; Higher Intent | More Volume | Sets the lead form type; Higher Intent adds a review screen and a CAPTCHA after Submit to check the lead is a real person. | 2026-12-05 | F346, F347 |
| Gated content | Final Page tab in the Instant Form Editor | PDF; image | Not stated | Attaches a gated PDF or image to the CTA button on the Thank You page of an Instant Form. | 2026-12-05 | F417–F419 |
| Klaviyo list | Choose the Klaviyo list section | — | Not stated | Leads are synced into an existing Klaviyo list chosen in this section. | 2026-12-05 | F534 |
| Lead access status | Not stated | Unread and not downloaded; Read or downloaded | Not stated | Shows whether a lead has been read or downloaded. | 2026-12-05 | F735 |
| Lead download time range | Leads Center | — | Not stated | Lets you download leads for a selected time range. | 2026-12-05 | F251 |
| Lead qualification filter | Not stated | Preferred lead; Not-preferred lead; Other | Not stated | Filters leads by qualification: preferred, not-preferred or other. | 2026-12-05 | F733 |
| Lead status | Not stated | Raw; Contacted; Qualified; Converted; Unqualified | Not stated | Shows the status of each lead, from Raw through to Converted or Unqualified. | 2026-12-05 | F734 |
| Leads Center filters | Leads Center | lead status; customized labels; Instant Form ID; assignee; time | Not stated | Lets the advertiser filter leads in Leads Center by lead status, customized labels, Instant Form ID, assignee and time. | 2026-12-05 | F832 |
| Logic Settings | Not stated | Go to the next question; Complete all custom questions; Exit Form | Not stated | Sets the action that follows an answer on custom questions; once enabled, the question order can no longer be changed. | 2026-12-05 | F116, F118, F121 |
| One-click CRM integration | Not stated | signal postback only; lead export only | Not stated | Sends signal info from the CRM to Ads Manager, or lead info from Ads Manager to the CRM, depending on the option chosen. | 2026-12-05 | F134, F135 |
| Personal information fields | Not stated | first name; last name; name; company name; job title; work email; work phone number; phone number; email; address; country; province/state; city; postal/zip code | Not stated | Lists the personal, work and contact fields available in the Personal Information section of a form. | 2026-12-05 | F114, F115, F122 |
| Qualifying Question | Not stated | — | Not stated | A toggle on a custom multi-choice or image question, with a Preference tag chosen for each answer; only one Multiple Choice question can be the qualifying question on an Instant Form. | 2026-12-05 | F117, F119, F120 |
| Question format | Not stated | multiple choice; open-ended | Not stated | Sets whether automated chat questions are multiple choice or open-ended, arranged in a fixed sequence. | 2026-12-05 | F34 |
| Question type | Not stated | simple text questions; contact information collection; business info sharing messages | Not stated | Sets the type of each automated chat question: simple text, contact information collection or business info sharing. | 2026-12-05 | F35 |
| Subscriber Key | Salesforce setup | — | Not stated | Choose the Subscriber Key to link the lead form to a new data extension. | 2026-12-05 | F538 |
| TikTok data fields | Not stated | — | auto-mapped | Fields collected from the selected forms are auto-mapped by default and should be reviewed. | 2026-12-05 | F623 |

### Tools: Measurement and events

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Attribution Source | Not stated | MMP | Not stated | Sets the attribution source; select MMP as the Attribution Source to use AppsFlyer as the source of truth. | 2026-12-05 | F321, F322 |
| `attribution_method` | Not stated | pixel; PPS; deeplink; modeled; SKAN; shop | Not stated | Sets the attribution method used for the attributed conversion. | 2026-12-17 | F1044 |
| `attribution_share` | Not stated | 0.0; 0.5; 1.0 | Not stated | Sets the share of credit TikTok should get for a conversion; attribution_value is the conversion value multiplied by this share. | 2026-12-17 | F1042, F1043 |
| `att_status` | Not stated | AUTHORIZED; DENIED; NOT_DETERMINED; RESTRICTED; NOT_APPLICABLE | Not stated | Gives the tracking authorization status of an iOS app event; if DENIED, personal data such as email or phone is not used for user-level matching. | 2026-12-17 | F1037 |
| `auto_tracking` | /offline/create/ | — | Not stated | When true, new campaigns created afterwards under the ad account use the Offline Event Set for ad data connection and attribution. | 2026-12-17 | F1056, F1057 |
| Browser and Server Events | Not stated | Browser only; Browser and Server | Browser and Server | Sets whether Cafe24 integration events are sent from the browser only or from the browser and server. | 2026-12-05 | F214, F215 |
| Conversion Insights | Not stated | — | Overview page | Opening Conversion Insights shows the Overview page. | 2026-12-05 | F282 |
| Conversion tracking window | Not stated | — | 7 days after a click or 1 day after a view | Install or first-open conversions count for 7 days after a click or 1 day after a view by default, and in-app conversions for 90 days after install or app open. | 2026-12-05 | F163 |
| CRM event set setup method | Events Manager | Manual setup | Not stated | Chooses the setup method when connecting a CRM event set. | 2026-12-05 | F539, F560 |
| `currency` | Not stated | USD; EUR; GBP; JPY; SGD | Not stated | Sets the ISO 4217 currency code of the event value; recommended for revenue events. | 2026-12-17 | F1038, F1040 |
| Custom conversion | Events Manager under the Tools tab, in the Management section | — | Not stated | A saved custom conversion for app campaigns can be chosen as the optimization goal when setting up a campaign. | 2026-12-05 | F77–F79, F83 |
| `customer_type` | Not stated | new; returning | Not stated | Sets whether the customer is new or returning in the event properties; used for app and web events. | 2026-12-17 | F1041 |
| Enhanced data postback | Events Manager settings | — | Not stated | Collects page data only if the App Events SDK is version 1.4.0 or later and the toggle is on; it can be turned off or back on at any time. | 2026-12-05 | F88–F90 |
| `event` | /event/track/ | AddPaymentInfo; AddToCart; AddToWishlist; ApplicationApproval; CompleteRegistration; Contact; CustomizeProduct; Download; FindLocation; InitiateCheckout; Lead; Purchase; Schedule; Search; StartTrial; SubmitApplication; Subscribe; ViewContent | Not stated | Names the event sent to Events API 2.0; names are case-sensitive, and custom event names are also allowed for web, app and CRM events. | 2026-12-17 | F1031, F1034, F1060–F1063 |
| `event` (app events) | Not stated | AchieveLevel; AddPaymentInfo; AddToCart; AddToWishlist; Checkout; CompleteTutorial; CreateGroup; CreateRole; GenerateLead; InAppADClick; InAppADImpr; InstallApp; JoinGroup; LaunchAPP; LoanApplication; LoanApproval; LoanDisbursal; Login; Purchase; Rate; Registration; Search; SpendCredits; StartTrial; Subscribe; UnlockAchievement; ViewContent | Not stated | Names the app event sent through Events API; each name maps to an optimization_event value. | 2026-12-17 | F1064–F1066 |
| `event_id` | Not stated | — | Not stated | A unique value per event used with event_source_id and event to deduplicate the same event; required when web events are sent from both the pixel and Events API. | 2026-12-17 | F1027, F1028, F1031, F1035, F1036 |
| Events API access token | Events Manager | Events Manager; your own developer app | Not stated | Sets where the Events API access token is generated; Events Manager is the recommended way. | 2026-12-17 | F1032 |
| `event_source` | `/event/track/` | crm; web; app; offline | Not stated | Sets the source of the event; each source is measured by its own ID, such as a Pixel Code for web events. | 2026-12-17 | F561, F1030, F1033 |
| `event_source_id` | `/event/track/` | — | Not stated | Holds the Pixel Code, TikTok App ID, Offline Event Set ID or CRM Event Set ID that measures the event. | 2026-12-17 | F561, F1030, F1033, F1055, F1058 |
| First Party Cookies | pixel settings | — | Not stated | Must be enabled so TikTok can deduplicate browser and server events using the _ttp cookie. | 2026-12-17 | F318, F1029 |
| Freeze time | Not stated | guarantee the 1st postback; guarantee the 1st and 2nd postbacks; guarantee all 3 postbacks | Not stated | Sets how long source_ids stay reserved for paused campaigns; TikTok recommends guaranteeing the 1st postback when pausing. | 2026-12-05 | F307–F309 |
| Offline events | Events Manager | Events API; partner integration; uploaded manually | Not stated | Sends offline events to TikTok through the Events API, a partner integration, or a manual upload. | 2026-12-05 | F133 |
| Pixel event type | Not stated | view content; contact; lead; complete registration | Not stated | Sets which pixel event types can be used for website optimization. | 2026-12-05 | F778 |
| Retargeting activation | Events Manager | — | Not stated | Turning on retargeting in Events Manager lets you publish App retargeting ads and see retargeting event statistics; it cannot be reversed. | 2026-12-05 | F414, F415 |
| SKAdNetwork support | TikTok SDK | — | Not stated | Sets whether the TikTok SDK supports SKAdNetwork; the choice depends on which SDK updates the conversion value and whether a schema is uploaded to Events Manager. | 2026-12-05 | F535–F537 |
| TikTok App ID | MMP dashboard | Android; iOS | Not stated | The MMP dashboard has one TikTok App ID input box per operating system, Android or iOS. | 2026-12-05 | F531 |
| `touchpoint_type` | Not stated | click; view; engaged_view; engaged_click; click_to_store; hybrid; other | Not stated | Sets the type of touchpoint credited with the attributed conversion. | 2026-12-17 | F1044 |
| Unattributed events | MMP dashboard | — | Not stated | Must be turned on in the MMP dashboard to pass unattributed events back to TikTok. | 2026-12-05 | F400 |

### Tools: Placements and brand safety

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Brand safety settings | In Business Center | — | Not stated | Can be set up in Business Center and applied to several ad accounts; ad group settings can override account-level controls. | 2026-12-05 | F52, F53 |
| Inventory Filter tier | Business Center | Limited Tier; Standard Tier | Not stated | Sets the brand safety tier applied by TikTok Inventory Filter; TikTok uses reasonable efforts, not guarantees, to keep ads away from content that conflicts with the selection. | 2026-12-05 | F216, F223, F525, F830, F831 |
| Media transparency report | Tools, then TikTok Ad Network brand safety (or Pangle brand safety for some advertisers) | — | Not stated | Opens the media transparency reports for brand safety. | 2026-12-05 | F408 |
| Profile Feed Exclusion List | Ads Manager under Tools, Settings, Brand safety hub | — | Not stated | Sets the Profile Feed Exclusion List, which is found in the brand safety hub. | 2026-12-05 | F152 |
| Video exclusion list | Tools, then Settings, then Brand safety hub in Ads Manager | — | Not stated | Holds the video exclusion list, found under Exclusion List on the left of the brand safety hub, Videos tab. | 2026-12-05 | F246, F247 |

### Tools: Reporting

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| `advertiser_ids` | /v2.0/report/integrated/get/ | — | Not stated | Lists the advertisers in the report, up to 20 per Ad Report; set this or bc_id for synchronous reports. | 2026-12-17 | F990, F1045–F1047 |
| Attribution window | Seller Center ad reports | — | 7-day post-click or 1-day post-view | Sets the attribution window for Seller Center ad reports unless you customize attribution settings. | 2026-12-05 | F7 |
| Conversion Insights filter | Not stated | ad impression time; real time | ad impression time | Sets the time basis for Conversion Insights: ad impression time, or real time for when the actual event happens. | 2026-12-05 | F16 |
| Default report tab | View Report | — | Summary | Sets the tab that opens first inside View Report at campaign level. | 2026-12-05 | F196 |
| `dimensions` | /v2.0/report/integrated/get/ | — | Not stated | Sets the grouping fields of the synchronous report, such as campaign_id with stat_time_day; required. | 2026-12-17 | F1045, F1049 |
| `enable_report_title_translation` | Not stated | — | false | Controls whether column titles are translated; TikTok advises keeping it false so code does not depend on translated titles. | 2026-12-17 | F993 |
| `enable_total_metrics` | /v2.0/report/integrated/get/ | — | false | Adds aggregate totals to the report; works only with one ID dimension and or stat_time_day. | 2026-12-17 | F1045, F1050 |
| `filter_type` (asynchronous report) | /v2.0/report/task/create/ | BETWEEN; IN; GREATER_EQUAL; GREATER_THAN; LOWER_EQUAL; LOWER_THAN | Not stated | Sets the comparison used by an asynchronous report filter. | 2026-12-17 | F989, F992 |
| `filter_type` (synchronous report) | Not stated | BETWEEN; CONTAIN_ANY_OF; IN; NOT_IN; MATCH; GREATER_EQUAL; GREATER_THAN; LOWER_EQUAL; LOWER_THAN | Not stated | Sets the comparison used by a report filter; field_name, filter_type and filter_values are given together. | 2026-12-17 | F1053 |
| `metrics` | Not stated | — | spend and impressions | Sets the metrics returned; with several advertisers, currency, timezone and advertiser_id are added to the metrics. | 2026-12-17 | F1048, F1049 |
| `output_format` | /v2.0/report/task/create/ | CSV_DOWNLOAD; XLSX_DOWNLOAD | CSV_DOWNLOAD | Sets the file format of the asynchronous report output. | 2026-12-17 | F989, F991, F1000 |
| `page` | Not stated | — | 1 | Sets which page of results the synchronous report returns. | 2026-12-17 | F1054 |
| `page_size` | Not stated | — | 10 | Sets how many rows each page of the synchronous report returns. | 2026-12-17 | F1054 |
| `query_lifetime` | Not stated | — | false | Returns lifetime metrics and ignores start_date and end_date; not supported for time, audience or country_code breakdowns or Business Center reports. | 2026-12-17 | F1051 |
| Real-time columns | Custom Columns in Ads Manager | — | Not stated | Shows data by when events occurred. | 2026-12-05 | F162 |
| Report status filter `campaign_status`, `adgroup_status` and `ad_status` | Not stated | STATUS_NOT_DELETE; STATUS_ALL | STATUS_NOT_DELETE | Sets which item statuses synchronous basic reports return; deleted items need the filter set to STATUS_ALL. | 2026-12-17 | F873 |
| Report type (Market Scope) | Post campaign report tab | Consideration ads report | Not stated | Choose Consideration ads report as the report type when creating a Market Scope report. | 2026-12-05 | F556, F557 |
| Shop Ads reporting template | Custom Columns dropdown | — | Not stated | The Shop Ads reporting template is selected from the Custom Columns dropdown. | 2026-12-05 | F866 |
| `sort_type` | Not stated | ASC; DESC | DESC | Sets the sort direction of the report; must be given together with sort_field. | 2026-12-17 | F1052 |

### Tools: Other

| Setting | Where | Options | Default | What it changes | Checked | Source |
|---|---|---|---|---|---|---|
| Actions for selected drafts or ads | Not stated | Pause; Enable; Delete; Edit name; Edit budget; Replace negative keywords; Edit PO number | Not stated | Lists the actions that can be applied to selected drafts or ads. | 2026-12-05 | F86 |
| Ad type to preview | Tools tab at the top of TikTok Ads Manager | in-feed; search feed; TopView | Not stated | Sets which ad type the Ad Preview Tool shows: in-feed, search feed or TopView. | 2026-12-05 | F1, F2 |
| Automated Rule on/off | On/Off column | — | Not stated | Turns an Automated Rule on or off. | 2026-12-05 | F546 |
| Automatic messages | Business Suite | welcome message; suggested questions; keyword reply; chat prompts | Not stated | Four automatic messages are available, and each must be toggled on before it can be set up. | 2026-12-05 | F594, F595 |
| Comments | Tools menu | Comments; Comments Manager | Not stated | Opens comment management from the Tools menu; replying to Spark Ad comments requires authorization to use the business identity that created the ad. | 2026-12-05 | F703, F704 |
| Rule actions | Rules Management page | — | Not stated | Sets the actions that an Automated Rule will take. | 2026-12-05 | F547 |
| Source filter | TikTok posts tab | Branded Buzz | Not stated | Filters the TikTok posts tab to show synced Branded Buzz videos. | 2026-12-05 | F655 |
| Split test | Experiment manager | — | Not stated | Split tests run at campaign level in the current Alpha and can be created from existing campaigns; start dates, durations and settings can be changed. | 2026-12-05 | F190–F193 |
