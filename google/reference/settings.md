# Google Ads settings reference

Facts read on: 2026-12-05 to 2026-12-18 · Tags: see [README](../README.md#evidence-tags)

The settings in Google Ads and the tools around it (Merchant Center, Analytics, Tag Manager, Editor, the API), one row each where a recorded fact gives a place, a choice or a default: the level, where it is, the choices, the default and what it changes. Use this page to find a control and its choices. Use the numbered modules to decide what to choose, and [limits.md](limits.md) for the numbers Google sets, which are not repeated here.

## How to read it

- **A language model sorted these rows from recorded help-page facts.** No person wrote or checked a row against a screen. Almost every row (986 of 992) was not seen on screen: the only account available had no active campaign, so no campaign, ad group, keyword or ad settings page could be read. On 2026-12-18 a second pass fetched 51 Google Ads Help pages (creation flows and settings pages for Search, Performance Max, Demand Gen, Display, Video, Shopping and App, plus pages that call a value a default) and added 75 rows and 84 facts (fids `g12b-20261218-NNN`); it also merged 28 repeated rows and filled defaults only where a page calls the value a default. A third pass the same day (G-12 part 3) read 49 pages of the Google Ads API reference and guides (fids `g12c-20261218-NNN`), added 20 rows named "(Google Ads API)" and filled or extended defaults on 13 existing rows. Only 6 rows say a place was seen.
- Every row is `[M]`: it comes from Google's own help pages, policies or developer documentation.
- **Level** is the heading the row sits under: account, campaign, ad group (keywords, targeting and bids), ad (ads, assets and asset groups), or tools (Audience manager, goals, shared library, Merchant Center, Analytics, reports, experiments and other screens outside the campaign tree). The model chose the level and the section from the wording of the facts, and a script did not check them. Where a source names a campaign type, it is in the setting name or in "What it changes".
- **Where** is the path as a source names it. **Not stated** means no recorded source names it.
- **Options** are the named choices the sources give, in their words. A dash means they name none: the control may be a switch or a box to type in.
- **Default** is filled only where a source says so. **Not stated** means no recorded source names a default, not that there is none. **(API default)** after a value means a Google Ads API reference page calls it a default when the field is left out or an opt-in is not changed; **(API guide default)** means a Google Ads API guide page does. Either can differ from what the Google Ads screen preselects, so where a Help page gives a screen default too, the cell shows both, each labelled with its source (**Help page**, **API default** or **API guide default**). The API pages call few values a default: where a page only recommends a value or describes what happens when a field is unset without calling it a default, the Default cell says Not stated and the row text gives the page's words.
- **Screen** says whether a place was seen in Google's own screens, read only. Where it says a menu entry, page or tab was seen, only that place was seen: the choices on it were not read. **Not seen on screen** means only a help page shows the control, including settings that appear only while a campaign is being created.
- **Checked** is the newest day a page behind the row was read. It is not the day Google wrote the rule.
- **Source** numbers belong to this page. To see a fact and its address: `python3 research-kit/tools/kb_query.py --facts google/research/facts.jsonl --cite settings F1`

## What it does not do

- It is not every control Google has. It holds the settings that a recorded fact names with a place, a choice or a default. It leaves out result metrics and numeric limits (see [limits.md](limits.md); the limits that were first drafted as rows are listed at the end).
- Rows were cut by rule from a first draft of 1,833: rows with no place, choice or default were kept only if their effect text was at least 140 characters and cited two facts; rows with only a default were kept only if the effect text was at least 110 characters; report columns, prerequisites, navigation entries, one-off actions and the settings of third-party tools (Shopify, Kochava, AppsFlyer, Termly and similar) were dropped; rows for the same control were merged, keeping every cited fact.
- It describes the interface and its help pages, not the API's wire format, except where a page ties a field to a setting, and then the screen name comes first, and except rows named "(Google Ads API)", which come from the API reference and show the resource and field in the Where column.
- A script checked that every option and default appears in a fact the row cites, and that every number is in a cited fact. It cannot check the wording of "What it changes" or the level, so before a decision that costs money, read the fact and Google's current page.
- Some controls may still appear twice under different names where two pages name them differently. Where Google's pages give different defaults for one control (the engaged-view conversion window, for example), the rows are kept apart rather than merged. The 3-day sentence on answer 3123169 calls the window "click-through" and may be a typo.
- Google renames and moves controls often.

## Contents

| Level | Section | Rows |
|---|---|---|
| Account | [Billing and payments](#account-billing-and-payments) | 54 |
| Account | [Account settings](#account-account-settings) | 30 |
| Account | [Access and linked accounts](#account-access-and-linked-accounts) | 22 |
| Account | [Ads and assets](#account-ads-and-assets) | 7 |
| Account | [Brand safety and policy](#account-brand-safety-and-policy) | 10 |
| Account | [Audiences and data](#account-audiences-and-data) | 4 |
| Account | [Campaign automation](#account-campaign-automation) | 4 |
| Account | [Keywords and matching](#account-keywords-and-matching) | 3 |
| Account | [App, lead and video campaigns](#account-app-lead-and-video-campaigns) | 2 |
| Account | [Reporting, experiments and planners](#account-reporting-experiments-and-planners) | 3 |
| Account | [Other](#account-other) | 6 |
| Campaign | [Budget and bidding](#campaign-budget-and-bidding) | 62 |
| Campaign | [Targeting and delivery](#campaign-targeting-and-delivery) | 62 |
| Campaign | [Campaign setup](#campaign-campaign-setup) | 52 |
| Campaign | [Shopping and Performance Max](#campaign-shopping-and-performance-max) | 22 |
| Campaign | [Ads and assets](#campaign-ads-and-assets) | 27 |
| Campaign | [App, lead and video campaigns](#campaign-app-lead-and-video-campaigns) | 12 |
| Campaign | [Brand safety and policy](#campaign-brand-safety-and-policy) | 12 |
| Campaign | [Conversions and goals](#campaign-conversions-and-goals) | 9 |
| Campaign | [Creative formats](#campaign-creative-formats) | 7 |
| Campaign | [Keywords and matching](#campaign-keywords-and-matching) | 6 |
| Campaign | [Campaign automation](#campaign-campaign-automation) | 3 |
| Campaign | [Merchant Center and feeds](#campaign-merchant-center-and-feeds) | 5 |
| Campaign | [Reporting, experiments and planners](#campaign-reporting-experiments-and-planners) | 4 |
| Campaign | [Other](#campaign-other) | 2 |
| Ad group | [Targeting and delivery](#ad-group-targeting-and-delivery) | 34 |
| Ad group | [Keywords and matching](#ad-group-keywords-and-matching) | 7 |
| Ad group | [Shopping and Performance Max](#ad-group-shopping-and-performance-max) | 9 |
| Ad group | [Budget and bidding](#ad-group-budget-and-bidding) | 10 |
| Ad group | [Ads and assets](#ad-group-ads-and-assets) | 5 |
| Ad group | [Campaign setup](#ad-group-campaign-setup) | 6 |
| Ad group | [Audiences and data](#ad-group-audiences-and-data) | 6 |
| Ad group | [Other](#ad-group-other) | 2 |
| Ad | [Ads and assets](#ad-ads-and-assets) | 61 |
| Ad | [Creative formats](#ad-creative-formats) | 18 |
| Ad | [Shopping and Performance Max](#ad-shopping-and-performance-max) | 11 |
| Ad | [App, lead and video campaigns](#ad-app-lead-and-video-campaigns) | 5 |
| Ad | [Other](#ad-other) | 4 |
| Tools | [Conversions and goals](#tools-conversions-and-goals) | 127 |
| Tools | [Analytics and tagging](#tools-analytics-and-tagging) | 89 |
| Tools | [Reporting, experiments and planners](#tools-reporting-experiments-and-planners) | 61 |
| Tools | [Audiences and data](#tools-audiences-and-data) | 39 |
| Tools | [Merchant Center and feeds](#tools-merchant-center-and-feeds) | 22 |
| Tools | [Shared library and automation](#tools-shared-library-and-automation) | 9 |
| Tools | [Budget and bidding](#tools-budget-and-bidding) | 8 |
| Tools | [Campaign automation](#tools-campaign-automation) | 7 |
| Tools | [Campaign setup](#tools-campaign-setup) | 6 |
| Tools | [Targeting and delivery](#tools-targeting-and-delivery) | 4 |
| Tools | [Ads and assets](#tools-ads-and-assets) | 4 |
| Tools | [Brand safety and policy](#tools-brand-safety-and-policy) | 4 |
| Tools | [Other](#tools-other) | 4 |

Total: 992 rows.

## Account level


### Account: Billing and payments

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Account budget agreement | Not stated | Use master service agreement; Create budget service agreement | Not stated | Chooses the existing contract or a new agreement; the Payments contact must accept it to complete billing setup. | Not seen on screen | 2026-12-05 | F1, F2 |
| Account budget amount | Budget amount field | Unlimited | Not stated | Sets the maximum billed across all campaigns; budget can be added only while the account budget has not reached its end date. Variants named in the sources: Unlimited. | Not seen on screen | 2026-12-05 | F3–F5 |
| Automatic payment application (FIFO) | Payments profile > Settings > Automatically Apply Payments | On; Off | Oldest open invoices first | Applies incoming payments to the oldest open invoices first; the on/off toggle is not available in some countries. | Not seen on screen | 2026-12-05 | F6–F9 |
| Backup credit card | Billing tab > Settings | — | Not stated | Lets you assign a backup credit card for prepay or postpay accounts. | Not seen on screen | 2026-12-05 | F10 |
| Backup payment method | Settings > Billing | Set as backup payment method | Not stated | Set a payment method as backup from its Actions menu so ads keep running if the primary payment fails. | Not seen on screen | 2026-12-05 | F11–F13 |
| Bank account payment method | Settings > Billing > Payment methods section | — | Not stated | Bank accounts are added under the Payment methods section; setting one as primary can take a few days. | Not seen on screen | 2026-12-05 | F14, F15 |
| Bank account re-enable | Settings > Payment methods > Fix it | — | Not stated | Re-enables a bank account after its details are checked; the payment normally processes within 4 working days. | Not seen on screen | 2026-12-05 | F16–F19 |
| Bank money transfer and convenience store payment | Not stated | Bank money transfer; Convenience store payment | Not stated | Available only if chosen when the account was created. | Not seen on screen | 2026-12-05 | F20 |
| Bill-to address | Settings > Billing menu > Payments account section | — | Registered business address | Sets the address invoices are billed to; by default invoices show the registered business address. | Not seen on screen | 2026-12-05 | F21, F22 |
| Billing activity date range | Billing icon > Billing activity | — | Not stated | Sets the date range shown in Billing activity; the selector can cover up to a 3 month range. | Not seen on screen | 2026-12-05 | F23, F24 |
| Billing alert email preferences | Settings within the Billing menu | — | Not stated | Changes which billing alert emails the user receives. | Not seen on screen | 2026-12-05 | F25 |
| Business name and address | Billing Settings > Payer details section | — | Not stated | Changes the business address on billing documents; edits show on future statements, not on issued ones. | Not seen on screen | 2026-12-05 | F26–F28 |
| Card details (Payment methods) | Billing menu > Settings > Payment methods > Fix it | — | Not stated | Updates card details; correcting the information and saving retries a declined card. | Not seen on screen | 2026-12-05 | F29–F31 |
| Change who pays | Billing transfers | — | Not stated | Transfers billing for an existing account to another payer; the feature is in beta, so some options are not yet available. | Not seen on screen | 2026-12-05 | F32, F33 |
| Chile tax info | Chile tax info | Yes | Not stated | Select Yes if exempt from the additional tax. Variants named in the sources: VAT taxpayer; exempt from additional tax. | Not seen on screen | 2026-12-05 | F34, F35 |
| Colombia tax info (Regimen comun) | Colombia tax info | Yes | Not stated | Select Yes if registered under Regimen comun. | Not seen on screen | 2026-12-05 | F36 |
| Create or link advertiser payments profile | Billing transfers | Create or link an advertiser payments profile | Not stated | Creates or links an advertiser payments profile from the menu when it is not yet linked. | Not seen on screen | 2026-12-05 | F37 |
| Decline incoming billing transfer | Not stated | Decline | Not stated | Lets the receiving agency refuse a transfer by selecting Decline and entering a reason. | Not seen on screen | 2026-12-05 | F38 |
| Default invoice format (payments profile) | Invalid activity credits section | — | Not stated | Sets the default format for all invoices under a payments profile; changing it needs admin access and the manager account as Payments profile manager. | Not seen on screen | 2026-12-05 | F39–F41 |
| Electronic document delivery opt-out | Billing Settings > Electronic delivery | Opt out | Not stated | Stops electronic delivery of billing documents; the change takes effect the following month and can be reversed later. | Not seen on screen | 2026-12-05 | F42–F47 |
| Electronic-only delivery (DiaDoc) | Settings | — | Not stated | Makes monthly invoices electronic-only when the account is already registered with DiaDoc, by checking this box. | Not seen on screen | 2026-12-05 | F48 |
| Email invoice address | Settings | — | Not stated | Email-only invoices need mail addresses removed and an email invoice address added. | Not seen on screen | 2026-12-05 | F49 |
| How you pay | Not stated | Postpay; Prepay | Not stated | Chooses postpay or prepay when creating a new account's billing setup. | Not seen on screen | 2026-12-05 | F50, F51 |
| India tax info (GSTIN) | Billing & payments > Settings > India Tax info | — | Not stated | Other Indian advertisers enter their GSTIN in this section. | Not seen on screen | 2026-12-05 | F52 |
| Individual Entrepreneur status (Nepal) | Not stated | Individual Entrepreneur | Not stated | Individual-account users in Nepal who use services for business with a Nepal PAN select this status. | Not seen on screen | 2026-12-05 | F53 |
| Internal transfer effective date | Not stated | Pick an effective date; As soon as possible | Not stated | Sets when an internal transfer between accounts takes effect. | Not seen on screen | 2026-12-05 | F54 |
| Invoice delivery options and invoicing address | Billing Settings page | — | Not stated | On a consolidated billing account you can change invoice delivery options and the invoicing address. | Not seen on screen | 2026-12-05 | F55 |
| Invoice format settings (billing setup) | Billing setups table > Invoice format settings column (pencil icon) | No invalid activity details; In-line invalid activity details | Not stated | Sets the invoice format per billing setup; only Active setups can change, by invoicing accounts with admin, standard or billing access, before month-end. | Not seen on screen | 2026-12-05 | F56–F61 |
| Invoice name and address option | Not stated | Advertiser name/address; Bill-to name/address | Not stated | US agencies on Sequential Liability must use the advertiser option, not bill-to. | Not seen on screen | 2026-12-05 | F62 |
| Ireland tax info (VAT ID) | Billing > Settings > Ireland tax info > Manage tax info | — | Not stated | Change an Irish VAT ID by adding tax info and entering the VAT registration number. | Not seen on screen | 2026-12-05 | F63, F64 |
| Late invalid traffic credits display | Invalid activity credits section | No invalid activity details; In-line invalid activity details | Off | Sets how late invalid traffic credit details appear on the invoice; the default shows them as Off. | Not seen on screen | 2026-12-05 | F39, F59, F61, F65 |
| Mail invoice delivery address | Billing Settings > Google Payments account section > Mail invoice delivery | — | Not stated | Changes the mailing address used for invoices and other documents. | Not seen on screen | 2026-12-05 | F66 |
| New account billing setup | Not stated | Create a new setup with a different payment method | Not stated | From a manager account, sets billing for a new account with a different payment method. | Not seen on screen | 2026-12-05 | F67 |
| One PO number for all invoices | Payments Center > Statement of Account > Action menu | One PO number for all invoices | Not stated | Applies one new PO number across all selected invoices, or across all invoices that use a chosen budget. | Not seen on screen | 2026-12-05 | F68–F72 |
| Pay with dropdown (Make a payment) | Make a payment > Pay with dropdown | Add a payment method | Not stated | Choose Add a payment method to pay with a new card. | Not seen on screen | 2026-12-05 | F73 |
| Payer details | Billing menu > Settings | — | Not stated | Expand this section to edit payments profile information, depending on access level, billing country and payment setting. | Not seen on screen | 2026-12-05 | F74–F76 |
| Payer details tax info (Uganda, Zambia) | Billing Settings > Payer details | — | Not stated | Country tax info fields, such as Uganda Tax Info and Zambia tax info, sit in the Payer details section. | Not seen on screen | 2026-12-05 | F77, F78 |
| Paying manager | Billing settings page | — | Not stated | Shows the manager account that pays for a client account; log in through that manager account. | Not seen on screen | 2026-12-05 | F79 |
| Payment method | Billing tab > Settings | — | Not stated | Lets you add a new payment method under the Payment methods section. Variants named in the sources: add. | Not seen on screen | 2026-12-05 | F10, F80–F82 |
| Payment setting | Billing Settings | Postpay; Prepay; Monthly invoicing; Automatically after ads run; Manually before ads run; Monthly | Not stated | Changes how the account pays; only Admin or Edit Payments users can change it, and postpay or monthly invoicing applies where prepay is not supported. Variants named in the sources: postpay or prepay; How you pay; how you pay; tax status, address, billing contacts; prepay or postpay. Sets when you pay: after ads run, before ads run, or monthly; switching is possible only where you are eligible. | Not seen on screen | 2026-12-05 | F83–F102 |
| Payments profile company name | Settings | — | Not stated | Shown as the interface title; can be edited at any time in Settings. | Not seen on screen | 2026-12-05 | F103 |
| Payments users: add a new user (billing contact) | Settings > Billing menu > Payments users section | — | Not stated | Adds a billing contact through Add a new user in the Payments users section. | Not seen on screen | 2026-12-05 | F104, F105 |
| Prepay payment option | Not stated | Prepay | Not stated | Offered only in certain countries. | Not seen on screen | 2026-12-05 | F106 |
| Previous activity period | Summary page | — | Previous 12 months | Sets the period shown in the Previous activity table, which can be switched to the previous year. | Not seen on screen | 2026-12-05 | F107, F108 |
| Primary payment method | Actions dropdown | Set as primary payment method | Not stated | Adding a new primary payment method that complies with RBI is one way to avoid interruption. Variants named in the sources: bank account. | Not seen on screen | 2026-12-05 | F109–F112 |
| Promotional code (billing setup) | Incentive offer dropdown during billing setup | — | Not stated | Enter a promo code, coupon or voucher, then select Apply. | Not seen on screen | 2026-12-05 | F113 |
| Promotional offers (manager account) | Not stated | On | Not stated | When on, eligible partners receive higher-value offers; the manager must tell linked accounts, which get no notifications. | Not seen on screen | 2026-12-05 | F114, F115 |
| Purpose of use | Not stated | Individual; Organization; Eligible non-business | Not stated | Chosen at sign-up and shown only then; it permanently sets how tax is assessed and reported. | Not seen on screen | 2026-12-05 | F64, F116–F120 |
| Reset advertiser verification | billing settings | — | Not stated | Lets you resubmit verification documents with the correct legal name after a reset. | Not seen on screen | 2026-12-05 | F121 |
| Saved card | Billing settings > Payment Methods | — | Not stated | Lets you remove a saved card from the Payment Methods section. | Not seen on screen | 2026-12-05 | F122 |
| Tax status | Settings > Billing menu > Payments profile | Personal; Individual entrepreneur; Business | Not stated | Sets the tax status chosen at account setup, which is shown in the Payments profile. | Not seen on screen | 2026-12-05 | F123–F126 |
| Transaction type filter | Not stated | All; Costs; Payments; Adjustments; Promotions; Taxes | Not stated | Filters the Transactions list by type of entry, using the middle dropdown. | Not seen on screen | 2026-12-05 | F127 |
| Transactions date filter | Not stated | — | Last 3 months | Filters transactions by month with the rightmost dropdown; the Transactions page shows the last 3 months by default. | Not seen on screen | 2026-12-05 | F128–F130 |
| VAT Fapiaos | Payments profile | — | Not stated | Opting out stops Fapiao delivery until the option is changed back. | Not seen on screen | 2026-12-05 | F131 |

### Account: Account settings

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Account cancellation (cancel option) | Account settings > Account status | — | Not stated | Lets the account owner cancel the Google Ads account from the Account status section of Account settings. | Not seen on screen | 2026-12-05 | F132–F134 |
| Account negative keywords | Account settings | — | Not stated | Account negative keywords are set under account settings. | Not seen on screen | 2026-12-05 | F135 |
| Account time zone | Not stated | GMT year-round | Not stated | Sets the account time zone; the GMT year-round option must be selected during account signup. | Not seen on screen | 2026-12-05 | F136 |
| Account type | Not stated | Organization; Individual | Organization | Chooses the correct account type at setup to avoid later verification and billing restrictions. | Not seen on screen | 2026-12-05 | F137, F138 |
| Call reporting | Account settings | On; Off | Not stated | Must be on before call details forwarding can be enabled; turning it off also turns forwarding off. Turns call reporting on or off; when it is off the call details report is unavailable, and call assets need it disabled where forwarding numbers are missing. Variants named in the sources: account settings; needed for call recording. | Not seen on screen | 2026-12-05 | F139–F141, F158, F351–F362 |
| Ad destination (Business Profile at signup) | First step of Google Ads signup | Business Profile | Not stated | Lets you select Business Profile as the ad destination during signup if you have a Business Profile. | Not seen on screen | 2026-12-05 | F142 |
| Ad suggestions application | Preferences > Ad suggestions dropdown | Review and apply suggested ads yourself | Not stated | Stops ad suggestions from being applied automatically; the control is available only in Smart Mode. | Not seen on screen | 2026-12-05 | F143, F144 |
| Bulk upload | Bulk actions drop-down in the section menu | — | Not stated | Bulk uploads are opened from the Bulk actions drop-down in the section menu. | Not seen on screen | 2026-12-05 | F145 |
| Business data sharing | Not stated | On; Off | On | Shares account-level data with other Google business products; switch it off at any time to stop sharing. | Not seen on screen | 2026-12-05 | F146–F148 |
| Business name | Account or campaign settings | — | Not stated | Adds your business name to account or campaign settings before the transition. | Not seen on screen | 2026-12-05 | F149 |
| Call details forwarding (Send real-time information about my calls) | Not stated | On; Off | Not stated | Sends real-time call details when on; a data authorization message must be acknowledged before enabling. | Not seen on screen | 2026-12-05 | F150–F152 |
| Call recording | Admin menu > Account settings > Call ads | On; Off | On | Can be turned off at any time; turning call recording on is recommended for AI-qualified call leads. Variants named in the sources: AI-qualified call leads. | Not seen on screen | 2026-12-05 | F153–F160 |
| Custom notifications and alerts | Settings page of the Google Ads app | — | Not stated | Custom notifications and alerts are set up from the app's Settings page. | Not seen on screen | 2026-12-05 | F161 |
| Email alerts: disapproved ads, policy alerts, campaign maintenance | Admin section menu > Notifications | All; Only critical; No emails | Not stated | Chooses which alert emails a user receives for disapproved ads, policy alerts and campaign maintenance. | Not seen on screen | 2026-12-05 | F162–F164 |
| Email: customized help and newsletters | Admin section menu > Notifications | All emails; None | Not stated | Chooses whether to receive all or none of the customized help and newsletter emails. | Not seen on screen | 2026-12-05 | F164, F165 |
| Featured action types | Account settings | Calls; WhatsApp messages; Lead forms | Not stated | Individual featured action types can be turned off at any time; the banner can be previewed on mobile. | Not seen on screen | 2026-12-05 | F166 |
| Featured actions | Account settings | On; Off | On | Set each featured action to Off to opt out; without a primary communication goal the section does not show. | Not seen on screen | 2026-12-05 | F167–F169 |
| Final URL suffix | Admin menu > Account settings > Tracking Template | — | Not stated | Appends tracking parameters to the end of the landing page URL; a final URL suffix can be applied at the account, campaign, ad, ad group, dynamic ads target, and keyword levels. | Not seen on screen | 2026-12-18 | F2034 |
| Google Partners directory listing | Company details page | Opt out | Opting in to the directory | Sets whether the company is listed in the Google Partners directory; only Premier Partner or Partner status can be listed. | Not seen on screen | 2026-12-05 | F170–F172 |
| Label filter | Not stated | Any of the selected labels | Any of the selected labels | Filters items to those with any, all or none of the selected labels. | Not seen on screen | 2026-12-05 | F173 |
| Level filter (Sub-account settings) | Sub-account settings | Directly linked accounts only | Not stated | Limits the Sub-account settings table to directly linked accounts only. | Not seen on screen | 2026-12-05 | F174 |
| Marketing emails opt-in | Not stated | Yes | Not stated | New users can opt in during signup; manager account admins select Yes per account. Existing accounts in some countries are opted out and must reconfirm, with double opt-in required there. | Not seen on screen | 2026-12-05 | F175–F178 |
| Notification level (per user) | Not stated | All notifications; Only critical notifications; No users receive critical notifications | Not stated | Sets which notifications each user gets; with several users at least one must pick all or only critical. Linked to a manager account, no users may get critical ones. | Not seen on screen | 2026-12-05 | F179–F181 |
| Notification toggles (mobile app) | More > Settings | — | Not stated | Sets which mobile notifications you receive; hidden toggles appear after tapping a category, then Show notifications. | Not seen on screen | 2026-12-05 | F182, F183 |
| Partner badge HTML snippet | Company details card | — | Websites listed on the Company details card | Controls where the Partner badge HTML snippet can appear; by default it can appear on the listed websites. | Not seen on screen | 2026-12-05 | F184 |
| Show recommended columns (column recommendations) | Not stated | Off | Not stated | The table toggle turns all column recommendations off; the X icon in the column list turns off one column's recommendation. | Not seen on screen | 2026-12-05 | F185, F186 |
| Smart campaign help and performance suggestion emails | Admin Preferences > Notifications | — | Not stated | Depends on an opt-in in Admin Preferences under Notifications. | Not seen on screen | 2026-12-05 | F187 |
| Sub-account settings view (hierarchy or list) | Accounts icon > Sub-account settings | Hierarchy view; List view | List view | Switches between a list of directly linked accounts and a hierarchy view that also shows sub-manager accounts. | Not seen on screen | 2026-12-05 | F188–F191 |
| Time zone | Not stated | — | Pacific time | Cannot be changed after setup; if no local time zone is selected at setup, the account defaults to Pacific time. Variants named in the sources: reports and statistics; account. | Not seen on screen | 2026-12-05 | F192–F197 |
| Tracking template precedence | URL options at each level | Keyword; Ad; Ad group; Campaign; Account | Not stated | When tracking templates are defined at several levels, the most specific one is used. | Not seen on screen | 2026-12-18 | F2038 |

### Account: Access and linked accounts

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| 2-Step Verification (2SV) | Not stated | Google prompts; Authenticator codes; SMS | Standard 2-Step Verification | Standard 2SV is the default for all accounts; enable it on both the Google Ads account and the Google Account after a suspected compromise. | Not seen on screen | 2026-12-05 | F198, F199 |
| 2-Step Verification (sign-in) | Access and security > Security tab > Verification during sign-in section | On; Off | Not stated | Turns 2-Step Verification on or off at sign-in; turning it off does not turn off Confirm it's you challenges. | Not seen on screen | 2026-12-05 | F200, F201 |
| Access expiry (user access) | Not stated | Never; selected date | Never | Sets a date when a user's access expires at 11:59 PM; the earliest date is the current day. | Not seen on screen | 2026-12-05 | F202–F204 |
| Account linking (Merchant Center) | Merchant Center > 3-dot icon dropdown > Account linking | — | Not stated | Opens the Account linking option from the 3-dot icon dropdown in Merchant Center. | Not seen on screen | 2026-12-05 | F205 |
| Account recovery remediation choice | Not stated | Restore this account as is; Additional investigation is needed | Not stated | Restore this account as is means no hijacking occurred and removes reimbursement eligibility; the other choice sends the account to support. | Not seen on screen | 2026-12-05 | F206, F207 |
| Actions Center Linking Account ID | Enter link request details | — | Not stated | Entered to choose the feed to link. | Not seen on screen | 2026-12-05 | F208 |
| Authentication (manager account security mandate) | Security tab > Authentication | 2-Step Verification; Advanced Protection | Not stated | Requires sub-account users to turn on the chosen option to log in; mandates are minimums, so sub-accounts may set stricter ones. | Not seen on screen | 2026-12-05 | F209–F212 |
| Campaign Manager 360 support access toggle | Not stated | On | Not stated | When on, Google support representatives get admin access to the Google tag and can act on your behalf. | Not seen on screen | 2026-12-05 | F213, F214 |
| Client manager (Change manager) | Edit > Change manager | — | Not stated | Changes which manager a selected client account belongs to. | Not seen on screen | 2026-12-05 | F215 |
| Confirm it's you challenge options | Not stated | phone prompt; text code; phone call; Android device code; screen lock or fingerprint; security key | Not stated | Security challenges that work separately from account mandates and 2-Step Verification settings. | Not seen on screen | 2026-12-05 | F216, F217 |
| Default passkey setting | Not stated | — | Not stated | Can be changed; while enabled you are asked for a passkey at each next login. For Cloud and Workspace users only the IT Admin can change it. | Not seen on screen | 2026-12-05 | F218, F219 |
| Email/user field | Not stated | Use your existing email | Not stated | Links a corporate email to a Google account using the existing email option. | Not seen on screen | 2026-12-05 | F220 |
| MCC listed as Owner in child account | Admin > Access and Security | — | Not stated | The manager account must be listed as Owner to manage a child account from it. | Not seen on screen | 2026-12-05 | F221 |
| Ownership (owner manager) | Access and security > Managers | On; Off | Does not have administrative ownership | Turns a manager's administrative ownership of a client account on or off; only an admin of the owner manager can turn it off. | Not seen on screen | 2026-12-05 | F222–F231 |
| Ownership transfer | Not stated | Remove all owners | Not stated | Transfers ownership to one chosen manager as the single owner, or removes all owners. | Not seen on screen | 2026-12-05 | F232 |
| Passkey enablement (Google Ads account) | Not stated | — | Not stated | Once an administrator enables passkeys for an account, they cannot be turned off; setting one up does not make it mandatory for every login. | Not seen on screen | 2026-12-05 | F233–F235 |
| Passkey status filter | Not stated | Enabled; Disabled | Not stated | Filters the list by passkey status. | Not seen on screen | 2026-12-05 | F236 |
| Payments profile permissions | Google Payments Center > Settings | — | Not stated | Permissions for the payments profile are changed in Google Payments Center. | Not seen on screen | 2026-12-05 | F237 |
| Property user role | Not stated | Marketer; Viewer; Editor | Not stated | Marketer can import key events and edit attribution settings; Viewer sees settings and data; Editor controls property settings but cannot manage users. | Not seen on screen | 2026-12-05 | F238–F240 |
| Services to link (Actions Center activities feed) | Not stated | Only some services; All services | Not stated | Only some services links a chosen subset of activities; All services shares the entire activities feed. | Not seen on screen | 2026-12-05 | F241, F242 |
| Skip password when possible | How you sign in to Google | On; Off | Not stated | Setting it to Off turns off the passkey-first default. | Not seen on screen | 2026-12-05 | F243, F244 |
| Tag permission for tag-settings-only users | Not stated | Publish; Read | Not stated | Users who can only edit tag settings get either Publish or Read permission. | Not seen on screen | 2026-12-05 | F245 |

### Account: Ads and assets

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Account level automated assets | Advanced settings | On; Off | Not stated | Lets you turn off each account level automated asset separately; turning one off requires choosing a reason. Variants named in the sources: per asset on/off. Turning it off opts out of dynamic business information assets. | Not seen on screen | 2026-12-05 | F246–F250, F255 |
| Automated assets | Account-level automated assets menu | — | Account-level automated assets setting | Sets which automated assets are on account-wide; turning one off asks for a reason and optional comments, and specific ones are turned on by choosing them and selecting Turn on. Variants named in the sources: account level; disable unwanted generated assets. | Not seen on screen | 2026-12-05 | F251–F254 |
| Dynamic image assets | Advanced settings in Account-level automated assets > Dynamic image assets section | On | Not stated | Turns on dynamic image assets; the auction picks the format, so advertisers cannot choose it. | Not seen on screen | 2026-12-05 | F256–F258 |
| Dynamic sitelinks | Account-level automated assets > Advanced settings > Dynamic sitelinks card | Off | Not stated | Turning off stops all dynamic sitelinks in the account; removed sitelinks cannot be re-enabled, while paused ones can. | Not seen on screen | 2026-12-05 | F259–F262 |
| Google-owned rich media | Location manager > Settings | — | Not stated | Unchecking it and saving opts the account out of Google-owned rich media. | Not seen on screen | 2026-12-05 | F263 |
| Merchant photos | Location manager > Settings | — | Not stated | Unchecking it and saving opts out of merchant photos; Google keeps the original location assets. | Not seen on screen | 2026-12-05 | F264, F265 |
| Video enhancements (bundled control) | Not stated | Off | Not stated | One bundled control switches off all video enhancements at once. | Not seen on screen | 2026-12-05 | F266 |

### Account: Brand safety and policy

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Content suitability inventory (YouTube and Display) | Not stated | Maximum inventory | Maximum inventory | Sets how much inventory YouTube and Display ads can use; the default is the maximum. | Not seen on screen | 2026-12-05 | F267 |
| Exclude content keywords | Account settings > View suitability settings | — | Not stated | Lets you enter content keywords whose content is excluded from where ads can show. | Not seen on screen | 2026-12-05 | F268, F269 |
| Excluded content (account level, Display) | Admin icon > Account settings > Choose your content exclusions > Excluded content | Sensitive content categories | Not stated | Excludes the selected sensitive content categories from all Display campaigns in the account. | Not seen on screen | 2026-12-18 | F2062 |
| Excluded content types (live streams; embedded videos) | Not stated | Live streams; Embedded videos | Not stated | Excludes live streams and embedded videos as content types to avoid them. | Not seen on screen | 2026-12-05 | F270 |
| Excluded types and labels (account level, Display) | Admin icon > Account settings > Choose your content exclusions > Excluded types and labels | Content types; Digital content labels | Not stated | Excludes the selected content types and digital content labels from all Display campaigns in the account. | Not seen on screen | 2026-12-18 | F2063 |
| Excluded types, labels and sensitive content (Display, account) | Account settings | — | Not stated | Applies chosen content types, labels and sensitive content categories to all Display campaigns in the account. | Not seen on screen | 2026-12-05 | F271, F272 |
| Inventory type (Video) | Not stated | Moderate inventory; Limited inventory | Moderate inventory | Sets which videos Video ads can run beside; Limited inventory excludes videos with limited clothing in sexual settings or sexually suggestive behavior. | Not seen on screen | 2026-12-05 | F273, F274 |
| Keyword exclusions (Google Play Store, Search, Search Partner Network) | Account Settings | — | Not stated | Keyword exclusions for these placements are applied in Account Settings; Google Play supports only keyword exclusions. | Not seen on screen | 2026-12-05 | F275, F276 |
| Parked domains ads | Content suitability settings | — | Do not serve ads on parked domains | Ads on parked domains must be opted in through content suitability settings in a new account. | Not seen on screen | 2026-12-05 | F277, F278 |
| Placement exclusion lists (manager account) | Sub-account settings tab | — | Not stated | Adds or removes placement exclusion lists across selected sub-accounts from the manager account. | Not seen on screen | 2026-12-05 | F279–F281 |

### Account: Audiences and data

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Continuous audience sharing | Manager account settings > Continuous audience sharing | — | Not stated | Checking this box makes the manager share its segments with all sub accounts. | Not seen on screen | 2026-12-05 | F282–F284 |
| Conversion-based customer lists | Account settings > Customer match | On | Not stated | Adds lists filled with conversions; GA4 conversions fill them when GA4 user-provided data is also opted in. | Not seen on screen | 2026-12-05 | F285–F289 |
| Turn on conversion-based lists | Account Settings | — | Not stated | When ticked, generated conversion-based lists appear under Audience Manager > Audience Segments. | Not seen on screen | 2026-12-05 | F290–F292 |
| Use all Customer Match lists in Smart Bidding or Optimized Targeting | Account settings > Customer Match section | — | Not stated | Unticking it stops automatic use of all Customer Match lists in Smart Bidding or Optimized Targeting; campaign targeting settings are unchanged. | Not seen on screen | 2026-12-05 | F293–F295 |

### Account: Campaign automation

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Auto-apply for brand recommendations | Recommendations screen | — | Not stated | Applies brand recommendations automatically when this option is selected on the Recommendations screen. | Not seen on screen | 2026-12-05 | F296, F297 |
| Auto-apply recommendations | Recommendations page > Auto Apply | Apply automatically; On; Off | Not stated | Chooses which recommendation types apply automatically, and the selection can be changed or opted out of at any time. Turns on automatic application of the chosen recommendations; it can be switched on or off at any time. | Not seen on screen | 2026-12-05 | F298, F299, F319–F321 |
| Automated promotions | Advanced settings | On; Off | Not stated | On opts in; Off opts out. A promotion can be re-enabled only while Google can verify it is still visible on the website. | Not seen on screen | 2026-12-05 | F300–F302 |
| Recommendation on or off | Recommendations page | On; Off | Not stated | Settings can be changed, or a specific recommendation turned off, at any time. | Not seen on screen | 2026-12-05 | F303 |

### Account: Keywords and matching

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Account-level negative keywords | Settings > Account Settings > Negative Keywords | — | Not stated | Account-level negative keyword list kept under Account Settings. | Not seen on screen | 2026-12-05 | F304 |
| Account-level negative keywords list | Account settings > Negative keywords | — | Not stated | Holds one account-level negative keyword list that applies to search and shopping inventory across the account. | Not seen on screen | 2026-12-05 | F305, F306 |
| Negative keyword exclusions (Search Partner Network) | Account Settings menu | — | Not stated | Manages the negative keyword exclusions that apply to Search Partner Network ads. | Not seen on screen | 2026-12-05 | F307 |

### Account: App, lead and video campaigns

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| High engagement ads (App campaigns) | Admin > Account settings | On; Off | Off | Lets App campaigns in the account use high engagement ad formats; the setting applies to all linked App campaigns. | Not seen on screen | 2026-12-05 | F308–F310 |
| Lead notifications | Account settings | Email; Text message (US only); Both; Opt in | Opted in | Sets whether lead notifications are sent by email, by text message, or by both. Opts a user in or out of email alerts for call and message leads; at least one active user must stay opted in. | Not seen on screen | 2026-12-05 | F311–F314 |

### Account: Reporting, experiments and planners

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Quality Score column | Statistics tables | — | Hidden | Controls whether the Quality Score column shows in statistics tables; it is hidden by default in new accounts. | Not seen on screen | 2026-12-05 | F315 |
| Third-party measurement type | Account settings | Third-party viewability; Brand safety; Brand lift; Reach; Conversion attribution | Not stated | Selects which measurement type to enable for a vendor; each type needs its vendor client ID first. | Not seen on screen | 2026-12-05 | F316, F317 |
| Third-party measurement vendor | Account settings | — | Not stated | Selects the measurement vendor when adding a vendor; each new campaign needs its type and vendor selected unless on-by-default. | Not seen on screen | 2026-12-05 | F317, F318 |

### Account: Other

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Auto-tagging | Account settings | On; Off | On | Turns on automatically for new key event actions unless cross-account tracking is used; with cross-account tracking it must be turned on in each child account. Variants named in the sources: gbraid; Tag the URL that people click through from my ad; manager account. | Not seen on screen | 2026-12-05 | F322–F349 |
| Automotive model feed upload | Business data > plus button | Automotive model feed | Not stated | Uploads an automotive model feed through the Business data section. | Not seen on screen | 2026-12-05 | F350 |
| Channel priority tiers | Account settings | High priority | High priority | Sets a priority tier for each channel; every channel starts at High priority. | Not seen on screen | 2026-12-05 | F363, F364 |
| Feed data sharing (account level) | Not stated | On (recommended); Off | Not stated | Sets whether Search, Performance Max and Performance Max for Travel Goals campaigns receive feed data by default; for Performance Max only the account-level setting applies. | Not seen on screen | 2026-12-05 | F365, F366 |
| IP exclusions | Admin menu > Account settings > IP exclusions section | — | Not stated | Account-level IP exclusions are set and managed only in account settings. | Not seen on screen | 2026-12-05 | F367, F368 |
| Parallel tracking | Account settings | On; Off | Not stated | Optional for hotel campaigns; the toggle applies only to hotel campaigns. Variants named in the sources: Hotel. | Not seen on screen | 2026-12-05 | F369, F370 |

## Campaign level


### Campaign: Budget and bidding

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad buying method (Video reach) | Not stated | Auction; Reservation | Not stated | Chooses whether Video reach ads are bought by auction or by reservation. | Not seen on screen | 2026-12-05 | F371 |
| Advance bid adjustments | Advance bid adjustments | — | Not stated | Bid adjustments are changed by selecting the specific campaign under Advance bid adjustments. | Not seen on screen | 2026-12-05 | F372 |
| Allow Smart Bidding to explore new traffic | Campaign Settings | On; Off | Not stated | Lets Smart Bidding explore new traffic and bid higher on some segments; unchecking it turns exploration off. | Not seen on screen | 2026-12-05 | F373–F379 |
| Average daily budget | Campaign settings > Budget | Recommended amount; Custom amount | Not stated | Sets the campaign's average daily budget, which can be changed at any time, using a recommended or custom amount. Variants named in the sources: pay-per-lead. | Not seen on screen | 2026-12-05 | F380–F384 |
| Bid limits | Not stated | — | Not stated | Bid limits on Target CPA are not recommended because they can restrict automatic optimization; they apply only to portfolio strategies in Search Network auctions. Variants named in the sources: Target CPA; Target ROAS. | Not seen on screen | 2026-12-17 | F385, F386 |
| Bid strategy | Not stated | Smart Bidding (Target CPA, Maximize conversions); automated (Maximize clicks, Viewable CPM); manual (Manual CPC) | MaximizeConversions | Sets the bidding strategy for pay-per-lead Performance Max campaigns; MaximizeConversions is the default. Variants named in the sources: Display; pay-per-lead Performance Max. | Not seen on screen | 2026-12-05 | F387, F388 |
| Bid strategy | Not stated | Target cost per install; Target cost per action; Target return on ad spend | Maximize Conversions | Sets the bidding strategy for pay-per-lead campaigns; Maximize Conversions is the default. Variants named in the sources: App campaign; pay-per-lead. | Not seen on screen | 2026-12-05 | F389–F391 |
| Bid strategy | Bid strategy section | Target CPV | maximize clicks | Sets the bid strategy for call campaigns; the default is maximize clicks, which means calls. Variants named in the sources: Video views; Call campaigns. | Not seen on screen | 2026-12-05 | F392, F393 |
| Bid strategy | Bidding settings > bid strategy drop-down menu | Maximize conversion value; Target ROAS; Maximize Clicks; Maximize conversions; Target CPA; Maximize clicks; Omnichannel Bidding | Not stated | Chooses how bids are set; Maximize Clicks suits click goals, and Target ROAS needs a target percentage. Variants named in the sources: Demand Gen; Target CPA; no conversion tracking. | Not seen on screen | 2026-12-05 | F394–F401 |
| Bid strategy | Not stated | Manual CPC; Enhanced CPC; Target Impression Share; CPA bidding | Not stated | Chooses how bids are set; selecting Manual CPC sets a default max. CPC bid automatically, and CPA bidding needs conversion tracking. | Not seen on screen | 2026-12-05 | F402–F406 |
| Bid strategy (App campaign) | Budget and bidding page > Bidding section | Target cost per install; Target cost per action; Target return on ad spend; Maximize conversions for installs; Maximize conversions for in-app actions; Maximize conversion value | Not stated | The bid options shown depend on your pre-selected campaign settings; the maximize options need no target bid. | Not seen on screen | 2026-12-18 | F2083 |
| Bid strategy (Demand Gen) | Not stated | Clicks; Conversions; Conversion Value | Not stated | Sets what Demand Gen campaigns bid to optimize for. | Not seen on screen | 2026-12-05 | F407 |
| Bid strategy (Display) | Not stated | Target CPA; Maximize clicks; Maximize conversions; Viewable CPM | Not stated | Sets the manual bidding strategy for Display; Viewable CPM can be chosen only with CPM bidding on a Display Network only campaign. | Not seen on screen | 2026-12-05 | F408–F410 |
| Bid strategy (Video campaign) | Video campaign settings | Manual CPV; Target CPV | Not stated | Lets you change the video campaign bid strategy to Manual CPV; for a Video views campaign Target CPV is automatically selected in the Bid strategy section. | Not seen on screen | 2026-12-18 | F411, F2091 |
| Bid strategy choice | Not stated | Manual CPC; Smart Bidding | Not stated | Manual CPC is the option to choose if you do not want Smart Bidding; Smart Bidding can be turned on without prior data. | Not seen on screen | 2026-12-05 | F412–F414 |
| Bid strategy scope (standard or portfolio) | Not stated | Standard; Portfolio | Not stated | Chooses whether a bid strategy applies to one campaign or to several; portfolio is the recommended option. | Not seen on screen | 2026-12-05 | F415 |
| Bid strategy type | Not stated | Target CPA; Target ROAS; Maximize conversions; Maximize conversion value | Not stated | From June 2026, Target CPA and Target ROAS appear as standalone options, separate from the maximize strategies. | Not seen on screen | 2026-12-17 | F416–F419 |
| Bidding (commissions per stay) | Bid settings > Bidding | Commission | Not stated | Chooses commission-based bidding for per-stay hotel campaigns; billing must be enabled in Hotel Center. | Not seen on screen | 2026-12-05 | F420, F421 |
| Bidding focus (Search campaign setup) | Create a Search campaign > Set up your bidding | Conversions; Clicks; Conversion value; Impression Share | Not stated | Chooses the action the campaign's spend is optimized for, since bidding determines what you want the people who view your ads to do. | Not seen on screen | 2026-12-18 | F2023 |
| Bidding strategy | Not stated | Smart Bidding; Manual CPC | Not stated | Choose Manual CPC as the bidding strategy if you do not want Smart Bidding. | Not seen on screen | 2026-12-05 | F422 |
| Budget | Campaigns tab | — | Not stated | Can be changed for several campaigns at once on the Campaigns tab. | Not seen on screen | 2026-12-05 | F423, F424 |
| Budget options percentage slider | Budget options dropdown | — | Not stated | Previews how metrics change at different budget percentages. | Not seen on screen | 2026-12-05 | F425, F426 |
| Budget period (Google Ads API) | Google Ads API: CampaignBudget.period | DAILY | DAILY (API default) | Sets the period over which the budget is spent; the amount field is used when the period is DAILY. | Not seen on screen | 2026-12-18 | F2108 |
| Budget type (Demand Gen) | Create > Campaign, step 4 | Daily budgets; Total budgets | Not stated | Sets how budget is applied; start and end dates are optional for daily budgets and required for total budgets, and Demand Gen enforces a minimum average daily budget of $5 USD. | Not seen on screen | 2026-12-18 | F2053 |
| Budget type (hotel campaigns) | Not stated | Average daily budget; Campaign total budget | Not stated | Chooses a daily spend or a total spend over the whole campaign. | Not seen on screen | 2026-12-05 | F427 |
| Campaign cost model (CPM or CPC) | Not stated | Cost-per-thousand-impressions; Cost-per-click | Not stated | Per-impression pricing lets you prioritise impressions instead of paying per click. | Not seen on screen | 2026-12-05 | F428 |
| Channel Prioritization | Not stated | Assign priority tiers; Account-level defaults | Not stated | Sets priority tiers for Google Display Network, or leaves the account-level defaults in place. | Not seen on screen | 2026-12-05 | F429 |
| Commission rate (percent of booking value) | Bid Settings | — | Not stated | Sets the partner commission rate as a percent of booking value; commissions bidding starts after it is set. | Not seen on screen | 2026-12-05 | F430 |
| Customer acquisition bidding option | Create a Shopping campaign > Budget and bidding optimization page | Bid higher for new customers; Only bid for new customers | Bid equally for new and existing customers | Only bid for new customers gives exclusive bidding and must be checked; Bid higher does not limit campaign reach. | Not seen on screen | 2026-12-18 | F431, F432, F2078 |
| Daily budget | Budget Panel | Low; Medium; High | Not stated | Sets the average daily budget, which can be changed at any time; Google advises at least 3 times the CPA or cost per conversion. Variants named in the sources: Demand Gen; Performance Max. | Not seen on screen | 2026-12-05 | F433–F438 |
| Default bid strategy (Loja Integrada Performance Max) | Not stated | Maximize conversion value | Maximize conversion value | Sets the bid strategy that the Loja Integrada campaign setup starts with. | Not seen on screen | 2026-12-05 | F439 |
| Delivery method | Campaigns tab | — | STANDARD (API default, if unspecified in a create operation) | Can be changed for several campaigns at once on the Campaigns tab. The Google Ads API values are STANDARD, which throttles serving evenly across the whole period, and ACCELERATED, which serves as fast as possible. | Not seen on screen | 2026-12-18 | F423, F424, F2106, F2107 |
| Display bid option (target CPA or pay-per-click) | Not stated | target cost-per-action (CPA); pay-per-click | Not stated | Display Campaign Optimizer and Conversion Optimizer can manage bids to a target CPA, and pay-per-click is also an option. | Not seen on screen | 2026-12-05 | F440 |
| Display Expansion budget split | Not stated | Account-level defaults; Campaign-level overrides | Not stated | Controls how Display Expansion spend is split from the overall campaign budget. | Not seen on screen | 2026-12-05 | F441 |
| Enhanced CPC | Bidding settings | On | Not stated | Hotel campaigns using Manual CPC or CPC% can use Enhanced CPC, but Commissions campaigns cannot; it needs conversion tracking. Variants named in the sources: Hotel; hotel campaign. | Not seen on screen | 2026-12-17 | F442–F447 |
| Hotel bidding strategy | Not stated | Manual CPC (fixed); CPC% | Not stated | Chooses the hotel bid method, selected at campaign level. | Not seen on screen | 2026-12-05 | F448 |
| Install event and in-app event (App campaign bidding) | Budget and bidding page > Bidding section | — | Not stated | Selects which install event and in-app event (if applicable) from your conversion settings the campaign optimizes for. | Not seen on screen | 2026-12-18 | F2084 |
| Install volume tracking event | Not stated | GA4 event | Not stated | Selects the GA4 event used to measure installs in campaign bidding. | Not seen on screen | 2026-12-05 | F449 |
| Local customer optimization toggle | Settings > Budget and bidding optimization section | On; Off | Not stated | Turns on local customer optimization for a Performance Max store goals campaign; it must be off before adding an online conversion goal. | Not seen on screen | 2026-12-05 | F450–F454 |
| Optimization metric (Performance Max) | Not stated | conversion value; conversions | Not stated | Sets whether the campaign optimizes for conversion value or for conversions. | Not seen on screen | 2026-12-05 | F455, F456 |
| Pay for | Campaign setup | Conversions | Not stated | Under Pay for, select Conversions. | Not seen on screen | 2026-12-05 | F457 |
| Pay-for-conversions (Target CPA) | Not stated | pay-for-conversions | Not stated | Choosing pay-for-conversions reduces fluctuations in the Target CPA target. | Not seen on screen | 2026-12-05 | F458 |
| Pay-per-lead bidding | Campaigns menu > Settings | — | Not stated | Sets the bidding for a pay-per-lead campaign. | Not seen on screen | 2026-12-05 | F459 |
| Pay-per-lead budget | Campaigns menu > Settings | — | Not stated | Sets the budget for a pay-per-lead campaign. | Not seen on screen | 2026-12-05 | F459 |
| Performance objective | Not stated | max conversions; max conversion value; target CPA; target ROAS; target IS | Not stated | Lets you set the performance goal yourself, overriding the strategy the system inferred. | Not seen on screen | 2026-12-05 | F460 |
| ROAS tolerance (Smart Bidding Exploration) | Campaign Settings | — | Not stated | Sets how much lower the target ROAS can go with exploration, from 5% to 30%; start with 10% when enabling. | Not seen on screen | 2026-12-05 | F373, F377, F461 |
| Shared budget flag (Google Ads API) | Google Ads API: CampaignBudget.explicitly_shared | true | true (API default, if unspecified in a create operation) | Marks a budget as created to be shared across one or more campaigns. | Not seen on screen | 2026-12-18 | F2109 |
| Smart Bidding Exploration | Not stated | On; Off | Not stated | Raises bids selectively on specific traffic slices by accepting a lower Target ROAS tolerance, unlike uniform manual Target ROAS changes. Variants named in the sources: Performance Max. | Not seen on screen | 2026-12-05 | F462–F466 |
| Smart Bidding strategy | Not stated | Target CPA | Not stated | Target CPA maximizes customer actions for your budget; create the strategy with the plus button. | Not seen on screen | 2026-12-05 | F467, F468 |
| Smart campaign budget | Budget card > Edit | Google recommended budget; Enter your own | Not stated | Sets the Smart campaign budget to Google's recommended amount or to your own amount. | Not seen on screen | 2026-12-05 | F469, F470 |
| Target cost per action (Maximize conversions) | Campaign setup > Bidding section | — | Not stated | Checkbox that sets a target cost per action alongside Automatically maximize conversions. | Not seen on screen | 2026-12-05 | F471 |
| Target CPA | Not stated | — | Not stated | Sets the cost per acquisition the bid strategy aims for; the page suggests lowering the target or choosing a custom one to match goals. Variants named in the sources: bid strategy; in-app actions. | Not seen on screen | 2026-12-17 | F472, F473 |
| Target CPA with Maximize conversions (Google Ads API) | Google Ads API: MaximizeConversions.target_cpa_micros | — | Not stated | Sets the average amount to spend per conversion, in micro units of the strategy's currency; if set, the strategy gets as many conversions as possible at or below it. If the target CPA is not set, the strategy aims for the lowest possible CPA given the budget; the page does not call this a default. | Not seen on screen | 2026-12-18 | F2130 |
| Target Impression Share placement | Not stated | Top of the page; Absolute top of the page; Top; Absolute top; Anywhere | Not stated | Sets the page position the Target Impression Share bid strategy aims for, the top or absolute top of the page. Chooses the ad placement that the target impression share goal aims for. | Not seen on screen | 2026-12-05 | F474, F475 |
| Target ROAS | Not stated | — | Not stated | Set using historical 30-day ROAS as a benchmark; check conversion goals before enabling value-based bidding. Variants named in the sources: bid strategy. | Not seen on screen | 2026-12-05 | F476–F478 |
| Target ROAS target | Not stated | — | Not stated | Sets the return-on-ad-spend goal for Target ROAS; set it only after reporting enough conversion value, and a target set too high can keep average ROAS below target. | Not seen on screen | 2026-12-05 | F479–F481 |
| Third-party event in campaign bidding | campaign bidding settings | — | Not stated | Lets you remove a third-party event and add a GA4 event for campaign bidding. | Not seen on screen | 2026-12-05 | F482 |
| Use a portfolio strategy (Google Ads app) | Google Ads app | — | Not stated | Selects a portfolio bid strategy in the app; a portfolio strategy must already exist first. | Not seen on screen | 2026-12-05 | F483, F484 |
| Use a shared budget with this portfolio bid strategy | Portfolio strategy settings | — | Checked | Unchecking it unlinks the shared budget, so campaigns can be added or removed directly from the budget. | Not seen on screen | 2026-12-05 | F485–F487 |
| Use campaign-level channel settings | Campaign Settings | Use campaign-level settings; Account default channel settings | Not stated | Overrides the account channel defaults for one campaign; the campaign can switch back to account defaults at any time. | Not seen on screen | 2026-12-05 | F488–F490 |
| VTC optimized bidding (Demand Gen) | Include view-through conversions under the Conversions Optimization dropdown | On; Off | Off | Counts view-through conversions as biddable conversions; can be turned on or off while building or editing a campaign. | Not seen on screen | 2026-12-05 | F491–F496 |
| VTC optimized bidding (new Demand Gen campaigns) | Not stated | On | On | Newly created Demand Gen campaigns start with view-through conversion optimization on. | Not seen on screen | 2026-12-05 | F497 |

### Campaign: Targeting and delivery

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad schedule | Campaigns tab | — | Running all the time | Controls the days and hours when pay-per-lead ads run; not limited by Business Profile hours. Variants named in the sources: pay-per-lead. | Not seen on screen | 2026-12-05 | F423, F498–F500 |
| Ad schedule chart metric | Campaigns > Ad schedule > Performance metric drop-down at the top right of the chart | Clicks; Impressions; CTR; Average CPC; Cost | Number of clicks | Changes which metric the ad schedule chart shows. | Not seen on screen | 2026-12-18 | F2020 |
| Advanced device options | Not stated | — | Not stated | Lets Demand Gen, Display and Video campaigns use advanced device targeting; some mobile and tablet options are not available for other campaign types. | Not seen on screen | 2026-12-05 | F501, F502 |
| Affiliate locations (chains) | Not stated | Auto; General Retailers | Not stated | Chooses retail chains for affiliate locations, after selecting the countries where the chain exists. | Not seen on screen | 2026-12-05 | F503, F504 |
| Audience exclusions | Audiences section > Exclusions dropdown | — | Not stated | Edits which audiences are excluded from the campaign. | Not seen on screen | 2026-12-05 | F505 |
| Audience expansion (Video) | Audiences settings | — | Not stated | Finds more users similar to the selected audience while keeping CPM and CPV bids; only some Video campaign goals qualify. | Not seen on screen | 2026-12-05 | F506–F509 |
| Audiences (Search campaign setup) | Create a Search campaign > Select your targeting > Browse | Demographics; Interests; Online activity; Remarketing | Not stated | Adds audience segments to a Search campaign's targeting based on demographics, interests, online activity and remarketing. | Not seen on screen | 2026-12-18 | F2021 |
| Campaign language setting | Not stated | — | Not stated | Still applies to YouTube, Display, Discover and Gmail inside Performance Max; from September 2026 it no longer applies to Google Search Network ads, and Shopping ads are not affected. Variants named in the sources: Search; Performance Max. | Not seen on screen | 2026-12-05 | F423, F510–F516 |
| Campaign-level location and language targeting (Demand Gen) | Create > Campaign, step 3 > Location and Language section | Enable campaign level location and language targeting | Ad group level (Help page); true (API default, upgraded_targeting allows ad group level location and language targeting) | Moves location and language targeting from the ad group to the campaign; Google recommends this only when you need to target a radius around a location. | Not seen on screen | 2026-12-18 | F2051, F2112 |
| Channel selection (automatic) | Not stated | All Google channels | Not stated | Google recommends All Google channels as the automatic selection for most advertisers; YouTube Engagement campaigns run only on YouTube. | Not seen on screen | 2026-12-05 | F517, F518 |
| Channel selection (manual) | Not stated | YouTube; YouTube in-stream; YouTube in-feed; YouTube Shorts; Discover; Gmail; Maps; Google Display Network | Not stated | Lets you pick the channels; Maps serves only when a non-affiliated location extension is enabled. | Not seen on screen | 2026-12-05 | F519, F520 |
| Countries and territories (Shopping) | Not stated | All countries and territories | Not stated | With all countries and territories selected, the campaign shows ads only in countries where the products are sold. | Not seen on screen | 2026-12-05 | F521 |
| CTV opt-in and TV screens (device targeting) | Device targeting settings | — | Not stated | Opt in to CTV and include TV screens to use QR codes; do not opt out of CTV for Demand Gen product feeds with QR codes. | Not seen on screen | 2026-12-05 | F522, F523 |
| Data exclusions (Performance Max) | Campaign settings page, listed after More settings: Data exclusions | Customer Match; Web visitor lists; Google Analytics lists | Not stated | Prevents the campaign from targeting the selected remarketing lists; data exclusions apply only to Search, Display, Shopping, Video, and Discover inventory. | Not seen on screen | 2026-12-18 | F2041 |
| Demand Gen channel controls | Not stated | YouTube; Discover; Gmail; Google Display Network | Not stated | Chooses where Demand Gen ads appear; you can opt out of the Google Display Network at any time. | Not seen on screen | 2026-12-05 | F524–F526 |
| Demand Gen channel placement | Not stated | YouTube Shorts | Not stated | Chooses which Demand Gen channel ads show on, such as YouTube Shorts only. | Not seen on screen | 2026-12-05 | F527 |
| Demographic exclusions | Campaign settings > More/Other settings | — | Not stated | Lets you exclude demographic groups from the campaign. | Not seen on screen | 2026-12-05 | F528 |
| Demographic targeting | Audience section | — | Not stated | Changed by selecting the relevant demographic tab in the Demographics module and editing it. Variants named in the sources: Target frequency. | Not seen on screen | 2026-12-05 | F529, F530 |
| Device targeting | Settings tab | Computers; Mobile phones; Tablets; TV screens | All eligible devices | Sets device targeting for display text, image or video ads in this campaign type. Variants named in the sources: Performance Max; Video; Display Network Only - All features. | Not seen on screen | 2026-12-05 | F531–F533 |
| Device targeting (Video campaign) | Campaigns > Campaigns > Settings > Additional settings > Devices | Show on all eligible devices; Set specific targeting for devices | Show on all eligible devices | Controls which device types show your ads; advanced targeting by operating system, device model and wireless network provider is also available. | Not seen on screen | 2026-12-18 | F2075 |
| Display and video keywords (Video campaign) | Campaigns > Campaigns > Video campaign > Content > Display/video keywords > plus icon | — | Not stated | Shows ads to viewers matching the keywords you enter; keyword ideas can come from a landing page, a related website, or descriptive words or phrases. | Not seen on screen | 2026-12-18 | F2073 |
| Dynamic remarketing | Not stated | — | Not stated | Shows ads to past website or app visitors and includes products they viewed. Variants named in the sources: Display campaign option; Performance Max. | Not seen on screen | 2026-12-05 | F534, F535 |
| Final URL expansion | Performance Max settings | On; Off | Turned on (Performance Max campaigns) | Turns Final URL expansion on or off at campaign level; it is recommended when text customization is on, and turning it off is marked not recommended. Variants named in the sources: Performance Max; Search; AI Max for Search; AI Max. | Not seen on screen | 2026-12-18 | F536–F567, F2040 |
| Final URL expansion (AI Max for Search) | Campaigns > Settings > Search campaign > AI Max > Asset optimization | — | Enabled | Sends traffic to the most relevant URLs on your domain that are query relevant and themed to your ad group; URL exclusions apply only to landing pages that Final URL expansion selects automatically. | Not seen on screen | 2026-12-18 | F2093 |
| Frequency cap basis (Video campaign) | Not stated | Impressions; Views; Impressions and views | Not stated | Sets whether the frequency cap counts impressions, views or both, over selected time intervals. | Not seen on screen | 2026-12-05 | F568, F569 |
| Frequency management (Display) | Campaign's Additional settings > Frequency management | Optimize how often ads show; Manual frequency cap | Third-party cookies | Lets Google Ads optimize how often Display ads show, or sets a manual cap at campaign, ad group or ad level; Google recommends optimizing. | Not seen on screen | 2026-12-05 | F570–F573 |
| Google video partners | Not stated | On | Off | Decides whether Demand Gen campaigns reach Google video partners; it is off by default and must be turned on in setup. Variants named in the sources: Demand Gen; video campaigns. A cited page dates this to September 2024. | Not seen on screen | 2026-12-05 | F574–F576 |
| Include Google Display Network (Search) | Networks section > View network settings | — | Not stated | When selected, adds Display Expansion so Search campaign ads can also run on the Display Network. | Not seen on screen | 2026-12-05 | F577, F578 |
| Inventory channels | Not stated | YouTube; Google video partners; Discover; Gmail | Not stated | Demand Gen inventory includes these channels; Google video partners can be opted out of. Variants named in the sources: Demand Gen; Video Action Campaigns. | Not seen on screen | 2026-12-05 | F579 |
| IP exclusions | Campaign settings > Additional settings > IP exclusions | — | Not stated | Added under the Additional settings section of campaign settings. | Not seen on screen | 2026-12-05 | F580 |
| Languages | Campaign settings > Languages dropdown | — | All languages | Chooses the languages your customers speak; several can be selected to show ads to specific customer sets. Variants named in the sources: base campaign; campaign setup; campaign. | Not seen on screen | 2026-12-05 | F581–F585 |
| Location and language values (Demand Gen) | Create > Campaign, step 3 > Location and Language section | All locations; All languages | All languages; All locations | Restricts where ads show and which languages' speakers see them; language and location can be defined only at campaign level or ad group level. | Not seen on screen | 2026-12-18 | F2052 |
| Location exclusion option | Campaign settings menu > Locations section | Presence | Presence | Excludes people likely to be located in excluded areas; Presence or Interest is no longer allowed for exclusions on Search, Display, Performance Max or Shopping. The Google Ads API location targeting guide recommends PRESENCE (negative_geo_target_type) and calls it the recommended default; it does not say what applies if the field is unset. | Not seen on screen | 2026-12-18 | F586, F587, F2135 |
| Location exclusions (store goal campaigns) | Campaign settings tab | Zip code; State; Country | Not stated | Locations can still be excluded by zip code, state or country without affecting the chosen store locations. | Not seen on screen | 2026-12-05 | F588 |
| Location group | Not stated | No location assets; All locations | Account-level location group | Chooses which locations a campaign or ad group uses; an empty group behaves like No location assets. | Not seen on screen | 2026-12-05 | F589–F592 |
| Location options | Campaign settings menu > Locations section | Presence or interest; Presence | Presence or Interest | Chooses whether ads reach people present in, or interested in, targeted locations; the Presence or Interest default cannot be opted out of. Variants named in the sources: Performance Max; Search, Display, Shopping; holdback campaigns; Search. Targets only people who are in, or regularly in, the targeted locations, so ads do not serve outside them. Variants named in the sources: Demand Gen. Chooses whether ads appear for a person's physical location, locations of interest, or both. The Google Ads API location targeting guide recommends PRESENCE_OR_INTEREST (positive_geo_target_type) and calls it the recommended default; it does not say what applies if the field is unset. | Not seen on screen | 2026-12-18 | F423, F586, F593–F606, F2134 |
| Location options (Demand Gen, presence only) | Not stated | presence-only targeting | People physically in or frequently visiting the location, plus people interested in it | Targets only people who are in, or regularly in, the targeted locations, so ads do not serve outside them. Variants named in the sources: Demand Gen. | Not seen on screen | 2026-12-05 | F607–F610 |
| Location options (Demand Gen, physical location or interest) | Not stated | Physical location; Locations of interest; Both | Physical location and/or location of interest | Chooses whether ads appear for a person's physical location, locations of interest, or both. | Not seen on screen | 2026-12-05 | F611–F613 |
| Location options (Demand Gen) | Campaign settings menu > Locations section | Location of presence; Location of interest | Location of presence and location of interest | Sets whether Demand Gen ads reach people present in or interested in targeted locations; these are the recommended defaults. | Not seen on screen | 2026-12-05 | F600, F614, F615 |
| Locations | Audiences, keywords, and content dropdown menu | Include; Exclude; countries; areas such as cities or territories; a radius around a location | Not stated | Adds a location that is not in the list by name, then sets it to include or exclude. Variants named in the sources: Hotel campaign; other location, Include or Exclude. Lets advertisers choose the countries, areas or radius around a location where ads can show. | Not seen on screen | 2026-12-05 | F616–F619 |
| Mobile and tablet device targeting | Settings tab > Advanced settings > Device section | — | Not stated | Sets device targeting for mobile and tablet devices. | Not seen on screen | 2026-12-05 | F620 |
| Network and Devices settings (Travel) | Target Settings page of a Travel campaign | — | Not stated | These settings must not be selected on the Target Settings page of a Travel campaign. | Not seen on screen | 2026-12-05 | F621 |
| Networks | Networks dropdown | Google TV | Google Search Network and Google search partners | Shopping campaigns show ads on the Google Search Network and Google search partners by default. Variants named in the sources: Video reach; Google TV; Shopping campaign; Search, Video, Shopping. | Not seen on screen | 2026-12-05 | F622–F627 |
| Networks | Account or campaign settings | Opt in | Entire network | Opt in or out of networks; new campaigns show ads across the entire network by default. | Not seen on screen | 2026-12-05 | F363, F628 |
| Networks (Search) | Campaign settings | Search Network; Display Network; Both; Google search; Search partners; Google display ads; Google Search Network; Include Google search partners | Search partners are included | Chooses whether a campaign targets the Search Network, the Display Network, or both. Chooses whether Search campaign ads show on Google search, search partners and Google display ads. Chooses whether ads show only on Google Search or also on search partner websites. | Not seen on screen | 2026-12-05 | F629–F636 |
| Optimized targeting | Not stated | On | Not stated | Turning it on lets targeting widen when audience selections are too narrow; selections can still be removed or edited. Variants named in the sources: video campaigns. | Not seen on screen | 2026-12-05 | F637, F638 |
| Page feeds for Dynamic Search Ads | Campaign > Settings > Dynamic Search Ads (under Additional settings) | — | Not stated | Chooses which uploaded page feeds the campaign uses; one or more feeds can be selected. | Not seen on screen | 2026-12-18 | F2027 |
| Pay-per-lead locations | Campaigns menu > Settings | — | Not stated | Sets the locations a pay-per-lead campaign uses. | Not seen on screen | 2026-12-05 | F459 |
| Placements (Video campaign) | Campaigns > Content > Placements > pencil icon | Websites; YouTube channels; YouTube videos | Not stated | Shows ads only on the selected placements; apps and app categories are not supported, and a minimum of 10 YouTube channels or videos is needed to save the campaign. | Not seen on screen | 2026-12-18 | F2071 |
| Radius targeting (Video campaign) | Campaigns > Locations > pencil icon | — | Not stated | Shows ads within a set distance of a specific point given as a place name, address or coordinates. | Not seen on screen | 2026-12-18 | F2074 |
| Regional targeting by Advanced search | Not stated | Enter another location; Advanced search | Not stated | To target a country's regions, enter all of the regions for that country under Advanced search. | Not seen on screen | 2026-12-05 | F639 |
| Set specific targeting for devices (Gmail) | Settings > Devices | — | Not stated | Lets you set device targeting to exclude Gmail apps. | Not seen on screen | 2026-12-05 | F640 |
| Site exclusions | Account or campaign settings | — | Not stated | Lets you exclude sites from where ads can show. | Not seen on screen | 2026-12-05 | F363 |
| Subdomain targeting (Dynamic Search Ads) | Dynamic Search Ads campaign settings | — | Not stated | A subdomain is targeted by adding it in the Dynamic Search Ad campaign settings. | Not seen on screen | 2026-12-05 | F641 |
| Targeting | Not stated | Automated | Not stated | Google recommends Automated targeting so machine learning can find the greatest reach. | Not seen on screen | 2026-12-05 | F642 |
| Targeting optimization | Display Network tab > +Targeting | — | Not stated | Sets the Targeting optimization option for Display targeting. | Not seen on screen | 2026-12-05 | F643 |
| Targeting settings (pay-per-lead) | Campaign settings | — | Not stated | Can be edited at any time in campaign settings. | Not seen on screen | 2026-12-05 | F644 |
| Targeting signals (Display) | Display campaign setup > Targeting > Add targeting | Audience segments; Keywords | Not stated | Adds optional criteria that guide where ads are served alongside optimized targeting. | Not seen on screen | 2026-12-18 | F2060 |
| Targeting source (Dynamic Search Ads) | Campaign > Settings > Dynamic Search Ads (under Additional settings) | Use URLs from my page feed only; Use URLs from both Google's index of my website and my page feed | Not stated | Limits dynamic ad targets to URLs in your page feed, or also includes URLs from Google's index of your website. | Not seen on screen | 2026-12-18 | F2026 |
| Topics (Video campaign) | Campaigns > Campaigns > Video campaign > Content > Topics > pencil icon | — | Not stated | Shows ads only alongside the selected topics; content targeting usually limits the campaign's ability to reach viewers who are likely to convert. | Not seen on screen | 2026-12-18 | F2072 |
| Video partners on the Display Network | Networks section of campaign settings | — | Included | Decides whether Google video partners show Video campaign ads; most Video campaigns include them by default. Variants named in the sources: Video. | Not seen on screen | 2026-12-05 | F645–F648 |
| YouTube TV inventory in YouTube Select lineups | Not stated | — | Included | YouTube TV inventory is included by default in YouTube Select run-of-lineups and content lineups at no extra charge. | Not seen on screen | 2026-12-05 | F649 |

### Campaign: Campaign setup

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Advertising goal (Demand Gen) | Create > Campaign, step 2 | Sales; Leads; Website Traffic; YouTube reach, views, and engagements; Create a campaign without a goal's guidance | Not stated | Sets the objective the Demand Gen campaign works toward, and the conversion goals are then selected based on that goal. | Not seen on screen | 2026-12-18 | F2050 |
| Advertising objective | Not stated | Leads; Local store visits and promotions | Not stated | Leads shows only the lead form; Local store visits and promotions enables local customer optimization on a new Performance Max campaign. | Not seen on screen | 2026-12-05 | F650, F651 |
| AI Max | Campaigns menu > Settings > select the campaign > AI Max section | On; Off | On (new Search campaigns only, existing campaigns opt in) | Turns AI Max on or off for the campaign; turning it off disables its features, and turning it back on restores earlier settings. Variants named in the sources: Search; Search campaign; Search for travel. Turns on AI Max optimization, which is needed to use text customization. | Not seen on screen | 2026-12-18 | F652–F660, F946–F949, F2086 |
| AI Max for Search (API enable field) | Not stated | true | Not stated | Turns AI Max for Search on for a campaign when the API enable field is set to true. Variants named in the sources: API enable field. | Not seen on screen | 2026-12-17 | F661, F662 |
| AI Max search term matching (Google Ads API) | Google Ads API: AiMaxSetting.enable_ai_max (Search campaigns) | — | Enabled (API default, when AI Max is enabled in Search campaigns) | In Search campaigns, Search Term Matching can be disabled at the ad group level; if enable_ai_max is false or cleared, no AI Max features serve for the campaign. | Not seen on screen | 2026-12-18 | F2113 |
| Bidding goal (Waze ads for store goals) | Not stated | Store visits; Store sales; Local actions (directions) | Not stated | Waze store-goal campaigns bid on these goals, and only in select markets. | Not seen on screen | 2026-12-05 | F663 |
| Bulk edit campaigns (Edit) | Bulk mode | Enable; Pause; Remove | Not stated | Applies one status change to several selected campaigns at once; the top checkbox selects all campaigns in bulk mode. | Not seen on screen | 2026-12-05 | F664–F666 |
| Campaign defaults (new Display campaigns) | Not stated | — | Suggested settings | New Display campaigns default to suggested settings that include AI capabilities; Smart Display settings can be replicated with new-campaign defaults. | Not seen on screen | 2026-12-05 | F667, F668 |
| Campaign end date | Campaigns tab | — | No end date (Help page); running indefinitely (API default, on create) | Sets when a campaign stops; by default a campaign has no end date and can run indefinitely. | Not seen on screen | 2026-12-18 | F423, F424, F669, F2111 |
| Campaign goal | Not stated | Clicks | Maximize clicks | Each campaign has one goal that guides its settings options; Performance Max can be chosen for store or omnichannel goals. Variants named in the sources: Demand Gen. | Not seen on screen | 2026-12-05 | F670–F673 |
| Campaign goal for non-skippable in-stream ads | Not stated | Brand awareness and reach | Not stated | Non-skippable in-stream ads can be used only when this campaign goal is selected. | Not seen on screen | 2026-12-05 | F674 |
| Campaign goal option (Search) | Not stated | Messages from your ads | Not stated | Selects the messages goal for a Search campaign. | Not seen on screen | 2026-12-05 | F675 |
| Campaign name | Not stated | — | Google Ads enters a default campaign name for you | Names the campaign so it is easy to find in your account; the name is not visible to customers. | Not seen on screen | 2026-12-18 | F2018 |
| Campaign name (Video action campaign upgraded to Demand Gen) | Campaigns list | — | The original Video Action Campaign name + #2 | Names a Demand Gen campaign created by upgrading a Video action campaign so it maps back to the original. | Not seen on screen | 2026-12-18 | F2056 |
| Campaign name, goal, languages and bidding | Campaign overview > Settings tab | — | Not stated | Changes these campaign settings from the Settings tab on the campaign overview screen. | Not seen on screen | 2026-12-05 | F676 |
| Campaign objective | Not stated | Sales; Leads; Website traffic; Local store visits and promotions; Create a campaign without a goal's guidance | Not stated | Sets the objective under which a Performance Max campaign can be created, or creates it without goal guidance. Variants named in the sources: Performance Max; Leads. | Not seen on screen | 2026-12-05 | F677–F679 |
| Campaign objective | Not stated | Sales; Leads; Website traffic; Local store visits and promotions; creating a campaign without goal guidance | Not stated | Chooses the objective a new campaign is built around; store goals use Local store visits and promotions. | Not seen on screen | 2026-12-05 | F680–F682 |
| Campaign objective (Performance Max) | Not stated | Sales; Create a goal without guidance | Not stated | Sets the campaign goal; Sales is recommended as a best practice, and choosing no-goal guidance skips goal guidance. | Not seen on screen | 2026-12-05 | F683–F685 |
| Campaign objective (Video views) | Not stated | YouTube reach, views and engagements | Not stated | Chosen with the Video views goal and Video campaign type to create a Video views campaign. | Not seen on screen | 2026-12-05 | F686 |
| Campaign objective (Video) | Not stated | YouTube reach, views, and engagements objective; create a campaign without guidance | Not stated | Chooses the objective for a Video campaign, or builds the campaign without guidance. | Not seen on screen | 2026-12-05 | F687 |
| Campaign start date | Campaigns > gear icon beside the campaign > Settings > Start and end dates (under Additional settings for an existing campaign) | — | Not stated | Sets the date the campaign begins; leaving the start date as today starts the campaign as soon as the first ads are approved, and the date can be edited only until it passes. | Not seen on screen | 2026-12-18 | F2019, F2057, F2081 |
| Campaign status | Campaigns tab | Enabled; Paused; Removed; Enable; Pause; Remove | ENABLED (API default, when a new campaign is added) | Can be changed for several campaigns at once on the Campaigns tab; paused stays paused and enabled stays enabled when migrated. Variants named in the sources: pay-per-lead; manager account. Turns a campaign on, pauses it while keeping settings and history, or removes it; pausing stops ads and further charges. | Not seen on screen | 2026-12-18 | F423, F665, F688–F697, F2110 |
| Campaign type (Hotel) | Not stated | Hotel | Not stated | Chosen after selecting a campaign without a goal's guidance to create a hotel campaign. | Not seen on screen | 2026-12-05 | F698 |
| Campaign type (Performance Max) | Campaign setup | Performance Max | Not stated | Chooses Performance Max as the campaign type during setup. | Not seen on screen | 2026-12-05 | F699 |
| Campaign type at setup (Shopping) | Not stated | Performance Max campaign; Shopping campaign | Not stated | Lets you choose between creating a Performance Max campaign and continuing with a Shopping campaign. | Not seen on screen | 2026-12-05 | F700 |
| Campaign URL options (Display) | Campaign settings > Additional campaign settings > Campaign URL options | Custom tracking template | Not stated | Adds a tracking template that puts additional information in the URL to identify the source of an individual ad click. | Not seen on screen | 2026-12-18 | F2058 |
| Channel controls (before Demand Gen migration) | Not stated | GDN-only | Not stated | Keep channel controls GDN-only before migrating so campaign settings transfer properly. | Not seen on screen | 2026-12-05 | F701 |
| Channels when copy-pasting to Demand Gen | Not stated | YouTube only; All Google channels | Not stated | Chooses whether a pasted campaign runs on YouTube only or on all Google channels. | Not seen on screen | 2026-12-05 | F702 |
| Classic display (Demand Gen) | More options | Off | Off | Turns classic display on or off; it is off by default and sits under More options. | Not seen on screen | 2026-12-05 | F703 |
| Conversion goal (Performance Max store goals) | Not stated | Store Visits; Store Sales | Not stated | Picks one store goal, Store Visits or Store Sales, not both at once. | Not seen on screen | 2026-12-05 | F704 |
| Direct business search | Campaign settings > Profile and Budget | On; Off | Not stated | When on, shows the ad for brand or business name searches while screening out returning customers. | Not seen on screen | 2026-12-05 | F705, F706 |
| Final URL suffix (campaign) | Campaigns > Campaigns > Settings tab > Tracking template column > pencil icon | — | Not stated | Opens the campaign's tracking fields so a final URL suffix can be set for the whole campaign. | Not seen on screen | 2026-12-18 | F2035 |
| Goal | Not stated | Sales; Leads; Website traffic; Brand awareness and reach; no goal | Not stated | Only one goal can be chosen when first setting up a Performance Max campaign. Variants named in the sources: Display; Performance Max setup. | Not seen on screen | 2026-12-05 | F707, F708 |
| Google Display Network channel | Let me choose channels dropdown | — | Not stated | Check Google Display Network to serve display ads. | Not seen on screen | 2026-12-05 | F709 |
| Localized campaign status | Not stated | Paused | Paused | Localized campaigns are published paused by default so they can be reviewed before going live. | Not seen on screen | 2026-12-05 | F710 |
| New Demand Gen features (migrated campaigns) | Not stated | On; Off | Off | Turning them on opts a migrated Demand Gen campaign into the new features, which Google recommends. | Not seen on screen | 2026-12-05 | F711, F712 |
| New Demand Gen features (migrated campaigns) | Not stated | Opted out | Opted out | Migrated campaigns start opted out of new Demand Gen features; features with expanded functions default to the closest original setting. | Not seen on screen | 2026-12-05 | F713, F714 |
| Non-skippable reach subtype | Not stated | Non-skippable reach | Not stated | Choosing this subtype creates a non-skippable reach campaign. | Not seen on screen | 2026-12-05 | F674, F715 |
| Optimize your campaign for reach and frequency | Not stated | On | Not stated | Ticking this checkbox turns on group optimization for a video campaign group. | Not seen on screen | 2026-12-05 | F716 |
| Promotion mode (hotel campaigns) | Not stated | On | Not stated | When it is on, you choose the promotion start and end dates. | Not seen on screen | 2026-12-05 | F717 |
| Promotion Mode | Not stated | Off | Not stated | Setting for short promotional events lasting 3 to 14 days; turning it off ends the promotion early. | Not seen on screen | 2026-12-05 | F950, F951 |
| Reach goal (video campaign group) | Not stated | Frequency target; Expand reach | Not stated | Chooses a weekly frequency target between 2 and 7, or expanding reach to as many unique users as possible. | Not seen on screen | 2026-12-05 | F718, F719 |
| Reach option (YouTube reservation) | Not stated | Standard reach; Premier reach | Not stated | Standard reach reserves YouTube inventory without special features; YouTube Select targeting is available only through premier reach. | Not seen on screen | 2026-12-05 | F720, F721 |
| Reservation campaign start and end times | Not stated | — | 12 AM on the start date; 11:59 PM on the end date | Sets when a reservation campaign starts and ends; by default it starts at 12 AM on the start date and ends at 11:59 PM on the end date. | Not seen on screen | 2026-12-05 | F722 |
| Smart campaign landing page | Not stated | Linked Business Profile; Website | Not stated | Chooses whether a Smart campaign sends users to the linked Business Profile or to your website; pick a page matching your ad text. | Not seen on screen | 2026-12-05 | F723, F724 |
| Smart campaign pause (Paused dropdown) | Campaign dashboard > Paused dropdown | Forever, or until I resume; Temporarily | Not stated | Pauses the Smart campaign until you resume it, or schedules a pause that resumes automatically after a chosen period. | Not seen on screen | 2026-12-05 | F725–F727 |
| Target frequency range (Video) | General settings > Target frequency drop-down | Weekly; Monthly | Not stated | Sets how many times the same people see your ads; the supported target ranges are 2-7 for weekly and 4-12 for monthly. | Not seen on screen | 2026-12-18 | F2064 |
| Target language | Campaign settings | — | Not stated | Sets the languages the ads target; advisers suggest selecting all languages so website visitors can be reached. Variants named in the sources: localization. | Not seen on screen | 2026-12-05 | F728–F730 |
| Traffic destination | Not stated | Partner's website; your own website; a partner's website | Not stated | Choose Partner's website to create a commerce media campaign; the option appears only when the account is linked to a commerce partner. For a Sales objective, chooses whether traffic goes to your own website or a partner's website. | Not seen on screen | 2026-12-05 | F731–F734 |
| VTC on the Discover feed (Demand Gen) | Not stated | On | Not stated | When VTC is enabled on the Discover feed, all formats are billed at CPM. | Not seen on screen | 2026-12-05 | F735 |
| Website URL (campaign settings) | Campaign settings | — | Not stated | If your URL only works with www, enter the www version of the URL in the campaign settings. | Not seen on screen | 2026-12-05 | F736 |
| What are you advertising? (hotel campaigns) | Campaign setup | Hotels | Not stated | Selects Hotels as the advertised category for a Performance Max campaign. | Not seen on screen | 2026-12-05 | F699 |

### Campaign: Shopping and Performance Max

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Bid higher for loyalty program members | Settings tab > Customer retention section | Bid higher for loyalty program members | Not stated | Bids higher for loyalty program members; choose it only if you want to bid higher for loyalty members. | Not seen on screen | 2026-12-05 | F737, F738 |
| Campaign priority (Shopping) | Campaigns > Campaigns > select the campaign > Settings tab > Campaign priority section | Low; Medium; High | Low | Sets which Shopping campaign wins the auction when bids are equal; a Shopping campaign must exist first. | Not seen on screen | 2026-12-18 | F739–F741, F2079 |
| Campaign URL options (Performance Max) | Campaign settings page, listed after More settings: Campaign URL options | Account-level tracking template; Campaign-level tracking template | Not stated | Adds tracking information and customizes the landing page URL; Performance Max supports only the account-level or campaign-level tracking template. | Not seen on screen | 2026-12-18 | F2043 |
| Text customization (Performance Max) | Performance Max campaign settings > Asset Optimization | On; Off | On (Help page); opted in for Performance Max (API default, TEXT_ASSET_AUTOMATION) | Turns text customization on or off; turning it off marks such assets as removed and stops them serving. Turns final URL text customization on or off separately; page feeds need the automatically created text setting on. Variants named in the sources: Performance Max. Turns Google's text generation on or off; it is a separate checkbox from Final URL text customization. | Not seen on screen | 2026-12-18 | F742–F744, F750–F756, F2087, F2116 |
| Channel (Shopping) | Not stated | Local stores | Online website | Chooses the sales channel for the campaign's products; by default only products sold on the online website are shown. | Not seen on screen | 2026-12-05 | F745–F747 |
| Channel exclusivity (Shopping) | Not stated | Single-channel | Not stated | Single-channel limits the campaign to products sold only in local stores, not online. | Not seen on screen | 2026-12-05 | F746, F747 |
| Customer retention (loyalty program members) | Settings tab > Customer retention section | — | Not stated | Targets loyalty program members; it cannot be combined with New Customer Only or Retention Only in one campaign. | Not seen on screen | 2026-12-05 | F738, F748 |
| Feed label (campaign settings) | Campaign settings | — | Not stated | Accepts several comma-separated label values to match more than one feed label. | Not seen on screen | 2026-12-05 | F749 |
| Hotel rate source | Not stated | I have a hotel center | Not stated | Selects where hotel rates come from; pick the linked Hotel Center account. | Not seen on screen | 2026-12-05 | F757 |
| Inventory filters | Not stated | — | Not stated | Filter which products are included; updating filters before the stated date keeps online and local budgets separate. Variants named in the sources: Shopping; separate online and local budgets. | Not seen on screen | 2026-12-05 | F758–F760 |
| Landing page images | Not stated | — | Not stated | Controls auto-generated landing page images; disable it, with Text Customization, to stop unwanted generated images. Variants named in the sources: Performance Max. | Not seen on screen | 2026-12-05 | F250, F761 |
| Local inventory ads | Not stated | — | Serve by default | Local inventory ads serve by default when a local inventory feed exists in Merchant Center; the Shopping default is coming soon. Variants named in the sources: automatic; Shopping, Performance Max, Demand Gen. | Not seen on screen | 2026-12-05 | F762–F767 |
| Location targeting | Not stated | City or state; Radius | Not stated | Location targeting settings can be changed at any time. Variants named in the sources: Shopping. | Not seen on screen | 2026-12-05 | F768, F769 |
| New Customer Value setting | Not stated | NCA | Not stated | Customer retention requires the campaign to optimize toward the NCA goal set in this setting. | Not seen on screen | 2026-12-05 | F770, F771 |
| Page feeds (Performance Max campaign settings) | Campaign settings page, listed after More settings: Page feeds | — | Not stated | Supplies a set of URLs used to serve ads and generate dynamic content; the automatically created asset setting must be turned on to use page feeds. | Not seen on screen | 2026-12-18 | F2042 |
| Product feeds (Demand Gen and Video) | Campaign settings | On | Not stated | Turn on product feeds in the campaign settings to show products when they are paused. | Not seen on screen | 2026-12-05 | F772 |
| Show member benefits | Settings tab > Customer retention section | On | Not stated | Shows loyalty price and shipping benefits on Shopping ads in eligible countries; Google recommends enabling it for all campaigns. | Not seen on screen | 2026-12-05 | F738, F773–F776 |
| Store locations (Performance Max) | Campaign settings > Store locations | — | Not stated | Location groups are created and selected for targeting under store locations. | Not seen on screen | 2026-12-05 | F777 |
| Text assets with Final URL (Performance Max) | Not stated | On | Not stated | Must be turned on to use a page feed when creating a Performance Max campaign. | Not seen on screen | 2026-12-05 | F778 |
| Tracking template (Shopping campaigns) | Additional settings > Campaign URL options | — | Not stated | Shopping campaign tracking templates and custom parameters are added under Campaign URL options. | Not seen on screen | 2026-12-05 | F779 |
| URL exclusion rules (Performance Max) | Gear icon > Settings > URL exclusions > Rules tab | — | Not stated | Adds URL exclusion rules from the Rules tab of the URL exclusions settings for the campaign. | Not seen on screen | 2026-12-05 | F780, F781 |
| Vehicle ads (Performance Max and Standard Shopping) | Not stated | On | Not stated | Turns vehicle ads on in the campaign; Standard Shopping gives more control over which inventory is shown. | Not seen on screen | 2026-12-05 | F782–F784 |

### Campaign: Ads and assets

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad rotation | Campaigns tab | Optimize; Do not optimize; Do not optimize: Rotate ads indefinitely; Rotate-evenly | Not stated | Optimize favours ads expected to get clicks in each auction; Google does not recommend Do not optimize for most advertisers. Variants named in the sources: Shopping, Search and Display. Sets how ads rotate; rotate-evenly settings enter ads into auctions evenly, but ads may still not rotate evenly. | Not seen on screen | 2026-12-05 | F423, F785–F791 |
| Animated images from other assets (Demand Gen, Google Ads API) | Google Ads API: AssetAutomationType GENERATE_ANIMATED_IMAGES_FROM_OTHER_ASSETS | — | opted in for DemandGenMultiAssetAd (API default) | Generates animated images using other assets, such as images and text, as input. DemandGenMultiAssetAd, DemandGenVideoResponsiveAd and DemandGenVideoResponsiveAdInfo are API names for Demand Gen multi-asset and video ad types. | Not seen on screen | 2026-12-18 | F2121 |
| Assets added in Search campaign setup | Create a Search campaign > Enhance ads with assets | Sitelink assets; Callout assets; Call assets; Structured snippet assets; App assets; Promotion assets; Lead form asset; Price assets; Location assets; Image assets | Sitelink, callout, and call assets | Adds extra information to Search ads; selecting Ad asset shows all available asset types. | Not seen on screen | 2026-12-18 | F2022 |
| Auto-generated videos (Performance Max) | Campaign-level creative settings | — | Not stated | A campaign-level setting that helps you generate additional video assets for the campaign. | Not seen on screen | 2026-12-18 | F2044 |
| Automatically created assets (legacy) | Edit > Change automatically created assets settings | Off | Not stated | Turning Off uses only assets you provide directly; once disabled, this legacy feature cannot be turned back on. | Not seen on screen | 2026-12-05 | F792–F794 |
| Brand guidelines (business name and logo) | Campaign settings | — | Not stated | Adds business name and logo to ads through brand guidelines in campaign settings. | Not seen on screen | 2026-12-05 | F795 |
| Business phone number (pay-per-lead) | Campaign settings | — | Not stated | Pre-filled from the Business Profile and can be changed in campaign settings. | Not seen on screen | 2026-12-05 | F796 |
| Campaign override of account-level automated assets (Performance Max) | Not stated | — | Account-level automated assets setting | A Performance Max campaign uses the account-level automated assets setting by default, and each campaign can override it. | Not seen on screen | 2026-12-18 | F251 |
| Campaign-level headlines and descriptions (responsive search ads) | Campaigns > Assets > Assets > Associations tab > Add button | — | Not stated | Creates headlines and descriptions for responsive search ads at the campaign level and applies them to the campaigns you select; they cannot be edited yet, only removed or recreated; the start date and end date can be left as None. | Not seen on screen | 2026-12-18 | F2033 |
| Creative automation types | Campaign or creative settings | — | Not stated | Controls steer AI creative output, or a specific creative automation type can be turned off if none fits. | Not seen on screen | 2026-12-05 | F797, F798 |
| Design versions for images (Demand Gen, Google Ads API) | Google Ads API: AssetAutomationType GENERATE_DESIGN_VERSIONS_FOR_IMAGES | — | opted in for DemandGenMultiAssetAd (API default) | Adds design elements and embeds text assets into image assets to create images with different aspect ratios. | Not seen on screen | 2026-12-18 | F2122 |
| Enhanced YouTube videos (Performance Max, Google Ads API) | Google Ads API: AssetAutomationType GENERATE_ENHANCED_YOUTUBE_VIDEOS | — | opted in (API default) | Generates video enhancements (vertical and shorter videos) for Performance Max campaigns. | Not seen on screen | 2026-12-18 | F2117 |
| Final URL expansion text asset automation (Google Ads API) | Google Ads API: AssetAutomationType FINAL_URL_EXPANSION_TEXT_ASSET_AUTOMATION | — | OFF for Search campaigns and ON for Performance Max campaigns (API default) | Creates dynamic landing pages from the final URL and generates text assets from them; enabling final URL expansion also enables it, and there is no way to opt out of it and still use final URL expansion. | Not seen on screen | 2026-12-18 | F2115 |
| Image extraction (Google Ads API) | Google Ads API: AssetAutomationType GENERATE_IMAGE_EXTRACTION | — | the account-level Dynamic Image Extension control value (API default) | Generates image extraction. | Not seen on screen | 2026-12-18 | F2119 |
| Landing page text (Demand Gen, Google Ads API) | Google Ads API: AssetAutomationType GENERATE_LANDING_PAGE_TEXT | — | opted in for DemandGenVideoResponsiveAdInfo (API default) | Generates text from the landing page to be shown in the engagement panel. | Not seen on screen | 2026-12-18 | F2123 |
| Location asset selection | Not stated | all account locations; a subset via Location Groups; no location asset | Not stated | Chooses which business locations a campaign or ad group uses; campaign-level location settings override account-level settings. | Not seen on screen | 2026-12-05 | F799, F800 |
| Overlay text on videos (Demand Gen, Google Ads API) | Google Ads API: AssetAutomationType OVERLAY_TEXT_ON_VIDEOS | — | opted in for DemandGenVideoResponsiveAd (API default) | Overlays text taken from associated text assets, such as headlines, on top of video assets. | Not seen on screen | 2026-12-18 | F2126 |
| Replace or add to existing guidelines | Not stated | Replace; Add to the existing guidelines | Not stated | When copying guidelines into a campaign that already has them, choose to replace or add to the existing guidelines. | Not seen on screen | 2026-12-05 | F801 |
| Shorter YouTube videos (Demand Gen, Google Ads API) | Google Ads API: AssetAutomationType GENERATE_SHORTER_YOUTUBE_VIDEOS | — | opted in for DemandGenVideoResponsiveAdInfo (API default) | Shortens video assets to better capture user attention using content-aware technology. | Not seen on screen | 2026-12-18 | F2124 |
| Show a call button in your ad box | Business info tab | — | Not stated | Adds a button that lets people call the business; a phone number is required for call goals and optional otherwise. | Not seen on screen | 2026-12-05 | F802–F804 |
| Text assets (Performance Max) | Gear icon on Campaigns page > Settings > Text customization | On; Off | Not stated | Turns text asset creation on or off with its own checkbox under the Text customization section. | Not seen on screen | 2026-12-05 | F754, F755, F805 |
| Text customization | Campaign settings | On; Off | On (Help page); opted in for Performance Max and opted out for Search (API default, TEXT_ASSET_AUTOMATION) | Lets ad text be customized to increase Search reach; turning it off also turns off Final URL expansion and stops affected assets serving. Variants named in the sources: Performance Max and Search; Search; Performance Max; AI Max. For Search the two pages differ: the Help page says On, while the Google Ads API reference (TEXT_ASSET_AUTOMATION) says opted out; the screen was not seen. | Not seen on screen | 2026-12-18 | F552, F560, F562, F564, F566, F658, F806–F829, F2116 |
| Text customization (AI Max for Search) | Campaigns > Settings > Search campaign > AI Max > Asset optimization panel | Enabled; Disabled | Enabled | Generates customized ad text from your domain, landing pages, existing ads and keywords; deactivating it automatically disables Final URL expansion. | Not seen on screen | 2026-12-18 | F2094 |
| Text guidelines | Brand guidelines settings > Brand identity | — | Not stated | Text guidelines can be used with AI Max for Shopping; wait at least 2 weeks after enabling it before adding them. Variants named in the sources: AI Max for Shopping. | Not seen on screen | 2026-12-05 | F825, F826, F830–F833 |
| URL exclusions | Campaigns > Settings > AI Max | — | Not stated | Blocks chosen landing pages from AI Max ads; needs AI Max, text customization and Final URL expansion on, and is ignored if AI Max is off. Variants named in the sources: AI Max; AI Max for Shopping; AI Max for Search. | Not seen on screen | 2026-12-05 | F566, F832, F834–F838 |
| Vertical YouTube videos (Demand Gen, Google Ads API) | Google Ads API: AssetAutomationType GENERATE_VERTICAL_YOUTUBE_VIDEOS | — | opted in for DemandGenVideoResponsiveAdInfo (API default) | Converts horizontal video assets to vertical orientation using content-aware technology. | Not seen on screen | 2026-12-18 | F2125 |
| Videos from other assets (Demand Gen, Google Ads API) | Google Ads API: AssetAutomationType GENERATE_VIDEOS_FROM_OTHER_ASSETS | — | opted in for DemandGenMultiAssetAd (API default) | Generates videos using other assets, such as images and text, as input. | Not seen on screen | 2026-12-18 | F2120 |

### Campaign: App, lead and video campaigns

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| App platform (app downloads) | Not stated | Android; iOS | Not stated | Chooses the app platform, such as Android or iOS, for an app download campaign. | Not seen on screen | 2026-12-05 | F839 |
| App to promote | App picker | iOS app | Not stated | Choose the Android or iOS app to promote from the app picker. | Not seen on screen | 2026-12-05 | F840 |
| Attach a feed (App campaign) | App campaign Settings > Data feed | — | Not stated | Attaches a data feed to the App campaign when the Attach a feed box is ticked. | Not seen on screen | 2026-12-05 | F841 |
| Campaign subtype (App promotion) | Not stated | App installs | Not stated | Choosing App installs as the subtype under App promotion creates an app installs campaign. | Not seen on screen | 2026-12-05 | F842 |
| Dynamic ad feed or Merchant Center feed (App campaign) | Show advanced settings | — | Not stated | A checkbox attaches a dynamic ad feed or Google Merchant Center feed to the app campaign. | Not seen on screen | 2026-12-05 | F843 |
| Dynamic ads drop-down | Not stated | No data feed | No data feed | Selects the data feed for dynamic ads; dynamic remarketing for apps requires in-app conversion tracking to be enabled. Variants named in the sources: dynamic remarketing for apps; prospecting in remarketing. | Not seen on screen | 2026-12-05 | F844–F846 |
| Efficient reach ad formats (Video reach) | Not stated | Bumper ads; Skippable in-stream ads; Multi-format ads | Not stated | Chooses the Efficient reach formats; at least one must be selected, and multi-format ads add in-feed and Shorts ads. | Not seen on screen | 2026-12-05 | F847–F849 |
| Multi-format ads (video) | Multi-format ads section | Skippable in-stream ads; In-feed ads | Checked | With extra video assets, Google recommends vertical and horizontal videos and selecting these formats. | Not seen on screen | 2026-12-18 | F850, F851, F2092 |
| Pay-per-lead campaign status | Settings tab | Paused | Not stated | Setting the status to Paused in the Settings tab stops new pay-per-lead leads. | Not seen on screen | 2026-12-05 | F852 |
| Pay-per-lead service types | Campaigns menu > Settings | — | Not stated | Sets the service types a pay-per-lead campaign offers. | Not seen on screen | 2026-12-05 | F459 |
| Sequence steps (video ad sequence) | Settings > Additional settings > Sequence steps | — | Not stated | Lets you edit the steps of a video ad sequence. | Not seen on screen | 2026-12-05 | F853 |
| YouTube Shorts (multi-format ads) | Multi-format ads section | — | Not stated | Adds Shorts to a Video view campaign; it can be changed at any time during the campaign flight dates. | Not seen on screen | 2026-12-05 | F854, F855 |

### Campaign: Brand safety and policy

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Allow Shopping ads (brand exclusions) | Not stated | Allow Shopping ads; Don't allow Shopping ads | Not stated | Decides whether Shopping ads keep showing on searches that mention excluded brands. | Not seen on screen | 2026-12-05 | F856–F858 |
| Brand list inclusions and exclusions | AI Max settings panel | — | Not stated | Applied in the AI Max settings panel, at campaign or ad group level. | Not seen on screen | 2026-12-05 | F859 |
| Brand safety exclusions (Performance Max) | Not stated | content suitability exclusions | Not stated | Sets brand, placement and content suitability exclusions for a Performance Max campaign. | Not seen on screen | 2026-12-05 | F860 |
| Brand settings | Not stated | — | Not stated | Can be applied to Search and Performance Max campaigns to direct branded traffic; use only where needed to avoid limiting conversions. Variants named in the sources: Search and Performance Max; AI Max; AI Max for Shopping. | Not seen on screen | 2026-12-05 | F832, F861–F865 |
| Campaign brand inclusions | AI Max settings panel | Do nothing | Not stated | Sets brand inclusions for a campaign; choosing Do nothing keeps existing brand settings working outside AI Max. | Not seen on screen | 2026-12-05 | F866–F868 |
| Computer ad inventory type (Display) | Settings tab > Advanced settings > Device section > Devices > Edit > Computers box > inventory-type dropdown | — | All inventory | Sets which inventory type Display text, image and video ads use on computers. | Not seen on screen | 2026-12-18 | F2039 |
| Excluded content themes | Content suitability page > Advanced settings | — | Not stated | Excludes chosen content themes, which are set under Advanced settings on the Content suitability page. Variants named in the sources: Google Display, In-stream video; Mobile app. | Not seen on screen | 2026-12-05 | F869–F872 |
| Excluded labels, sensitive content and content types (Display campaign) | Not stated | Digital content labels; Sensitive content; Content types | Not stated | Chosen when creating or editing a Display campaign; ads will not match any of the selected excluded content. | Not seen on screen | 2026-12-05 | F873, F874 |
| Excluded placements (YouTube TV) | Advanced settings > Excluded placements | Enter | Not stated | Adds placements to exclude; the Enter option adds several placements at the same time. | Not seen on screen | 2026-12-05 | F875, F876 |
| Inventory type | Not stated | Limited inventory; Moderate inventory | Not stated | Sets the inventory tier ads run on; limited is recommended for brand safety, and it does not apply to App or YouTube Sponsorship. | Not seen on screen | 2026-12-05 | F877–F880 |
| Limited inventory option (YouTube TV) | Not stated | Limited inventory | Not stated | Choosing it does not change where ads appear on YouTube TV. | Not seen on screen | 2026-12-05 | F881 |
| Placement exclusion level | Exclusions card > Edit exclusions | Campaign; Ad group | Not stated | A placement exclusion added at campaign level applies to every ad group in the campaign unless you choose otherwise. | Not seen on screen | 2026-12-05 | F882, F883 |

### Campaign: Conversions and goals

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Campaign goal source | Not stated | Account-default goals; Campaign-specific goals | Account-default goals | Chooses account-default or campaign-specific goals; account-default goals can be removed from a campaign or reverted with Use account goals. | Not seen on screen | 2026-12-05 | F884–F889 |
| Campaign-specific conversion goals | Campaigns > Conversion goals setting | Campaign-specific; Account-default | Account-default | Chooses which conversion actions a campaign counts for bidding and reporting; removing all of them falls back to account-default goals. Variants named in the sources: Performance Max. | Not seen on screen | 2026-12-05 | F890–F894 |
| Conversions (Display campaign setting) | Campaign settings > Additional campaign settings > Conversions | — | Not stated | Controls which conversion actions are reported in the Conversions column for the campaign. | Not seen on screen | 2026-12-18 | F2059 |
| Customer acquisition setting | Not stated | New Customer Value; New Customer Only | Not stated | Chooses New Customer Value, recommended for purchase goals, or New Customer Only, for strict budgets or non-purchase goals. | Not seen on screen | 2026-12-05 | F895–F898 |
| Customer retention setting | Not stated | Re-engagement; High Value Re-engagement; Loyalty Program Members | Not stated | Chooses which retention group the campaign targets; Loyalty Program Members reaches members of your loyalty program. | Not seen on screen | 2026-12-05 | F899, F900 |
| Lightweight conversion event (video campaigns) | Not stated | Add to cart; Site visit | Not stated | Sets the lightweight event video campaigns optimize for, with a suitable conversion counting option chosen. | Not seen on screen | 2026-12-05 | F901 |
| Local actions conversion option | Not stated | Local actions | Not stated | Can be selected during campaign setup or when editing the campaign-level goal, for Sales, Leads, Website traffic or unknown objectives. | Not seen on screen | 2026-12-05 | F902 |
| Store sales custom variable save choice | Store sales tab, plus button | Save and Enable; Save Only | Not stated | Save and Enable starts using the new variable and pauses the other; Save Only keeps uploading to the last active one. | Not seen on screen | 2026-12-05 | F903–F905 |
| Value adjustments | Not stated | Account-level settings; Settings only for the campaign | Not stated | Chooses whether value adjustments use account-level settings or settings only for the campaign. | Not seen on screen | 2026-12-05 | F906 |

### Campaign: Creative formats

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad format options after multi-format upgrade | Not stated | Skippable in-stream ads; In-feed ads; Shorts ads | Only skippable in-stream | After the upgrade the campaign uses multi-format ads and defaults to in-stream placements only. | Not seen on screen | 2026-12-05 | F907, F908 |
| Ad formats (Multi-format Target frequency) | Campaign settings | Skippable in-stream; Bumper; In-feed; Shorts | Skippable in-stream, bumper, In-feed and Shorts ads | Sets the ad formats used; they can be changed later in Campaign settings. | Not seen on screen | 2026-12-05 | F909, F910 |
| Ad formats (Video views) | Not stated | In-stream skippable; In-feed; Shorts | Not stated | At least one format must be selected; you can opt out of specific formats for the whole campaign, not per asset. | Not seen on screen | 2026-12-05 | F911, F912 |
| Ad inventory for multi-format ads | Not stated | In-stream; In-Feed; Shorts | Not stated | At least one ad inventory must be selected; Google recommends selecting all three. | Not seen on screen | 2026-12-05 | F913 |
| Get vertical versions of your videos (Video campaigns) | Not stated | On; Off | On | Checkbox that makes vertical versions of your videos; it must be unchecked to turn off. | Not seen on screen | 2026-12-05 | F914 |
| In-feed ads (Ad Formats dropdown) | Ad Formats dropdown | — | Not stated | Check In-feed ads during setup; ads serve on Google TV only if that network is also opted in. | Not seen on screen | 2026-12-05 | F915–F917 |
| Video enhancements | Asset optimization > Video dropdown | On; Off | On | Lets Gemini make shorter video versions from key moments, keeping the message; can be turned off any time. Variants named in the sources: Performance Max; Video views. | Not seen on screen | 2026-12-05 | F918–F922 |

### Campaign: Keywords and matching

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Broad match (campaign setting) | Not stated | On; Off | Not stated | When it is turned off or the campaign moves to AI Max, broad keywords are not treated as exact match keywords in prioritization. | Not seen on screen | 2026-12-05 | F865, F923 |
| Broad match keywords (campaign setting) | Campaign settings > Broad match keywords card | On; Off: Use keyword match types | Not stated | On makes a Search campaign use broad match keywords. One cited page says it uses only broad match keywords; another says only searches identical to a keyword are affected and that new keywords use broad match. The pages differ, so check the card on your screen. Needs conversion-based Smart Bidding. | Not seen on screen | 2026-12-17 | F924–F932 |
| Negative keyword lists (several campaigns) | Select campaigns > Edit > Edit targeting | Add negative keyword lists; Remove negative keyword lists | Not stated | Adds or removes negative keyword lists across several selected campaigns at once. | Not seen on screen | 2026-12-05 | F933, F934 |
| Negative keywords (Performance Max) | Not stated | All campaigns; One specific Performance Max campaign | Not stated | Adds negative keywords across all campaigns or to one chosen Performance Max campaign. | Not seen on screen | 2026-12-05 | F935 |
| Search term matching (campaign) | Not stated | On; Off | Not stated | Expands reach with broad match and keywordless technology; turning on AI Max turns it on, and it can be switched off per ad group. | Not seen on screen | 2026-12-17 | F936–F938 |
| Search term status (Smart campaign) | Not stated | On; Off | Not stated | Turns off a search term that does not fit your business; it can be turned back on later. | Not seen on screen | 2026-12-05 | F939 |

### Campaign: Campaign automation

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Asset Optimization | Campaign settings | Off; On | On | Controls automated assets, including AI-generated callouts; turning it off or removing the website URL opts out. Variants named in the sources: AI Max experiment; pay-per-lead. | Not seen on screen | 2026-12-05 | F940–F945 |
| Promotion end date | Campaign settings | — | Not stated | Moving the end date earlier ends a promotion early. | Not seen on screen | 2026-12-05 | F950 |
| Target ROAS and budget (during promotion) | Promotion Mode settings | — | Not stated | Target ROAS and budget changes during an active promotion must be made in the Promotion Mode settings. | Not seen on screen | 2026-12-05 | F952 |

### Campaign: Merchant Center and feeds

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Data feed | Campaign settings | — | Account-level data feed | Selects a data feed for the campaign; campaigns with a specific feed or feed usage off are not switched when the default changes. Variants named in the sources: Search travel campaigns; campaign. | Not seen on screen | 2026-12-05 | F657, F953–F958 |
| Hotel groups selection | Choose hotel groups card | All hotels; Specific hotels | All hotels | Selects which hotels the campaign uses: all hotels by default, or specific hotels. | Not seen on screen | 2026-12-05 | F959 |
| Merchant Center account (Shopping campaign) | New campaign flow, step 4 | Linked Merchant Center accounts | Not stated | Chooses the source of the products to advertise; you can't change the linked Merchant Center account after you've created the campaign. | Not seen on screen | 2026-12-18 | F2077 |
| Run a hotel feed (Demand Gen) | Hotel feeds card | On | On | Attaches a Hotel Center feed to the campaign; hotel feeds are on by default when a Hotel Center feed account is attached. | Not seen on screen | 2026-12-05 | F960, F961 |
| Vehicle feeds opt-out (Search campaign) | Settings > Merchant Center section | — | Not stated | Opt-out steps stop a Search campaign from showing vehicle feeds. | Not seen on screen | 2026-12-05 | F962 |

### Campaign: Reporting, experiments and planners

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Lift Measurement product or brand (YouTube Reserve) | Settings tab > Lift Measurement | — | Not stated | Add the Brand Lift product or brand here for a YouTube Reserve campaign. | Not seen on screen | 2026-12-05 | F963 |
| Recommended columns | Not stated | Add; Remove; Opt out | Not stated | Adds or removes recommended columns, or has a campaign opt out of recommended columns entirely. | Not seen on screen | 2026-12-05 | F964 |
| Vendor reporting ID | Campaign or line item settings, reporting field | — | Not stated | Entered in the reporting field when a measurement partner requires a reporting ID. | Not seen on screen | 2026-12-05 | F965, F966 |
| Video-only campaign (Video Testing) | Campaign settings | — | Not stated | Keeps the test campaign video-only after the experiment ends until you change campaign settings. | Not seen on screen | 2026-12-05 | F967, F968 |

### Campaign: Other

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Audience exclusion level (Exclude from) | Exclude from drop-down | Campaign; Ad group | Not stated | Sets the level at which an audience exclusion applies; exclusions may not apply to users who opted out of ads personalization. | Not seen on screen | 2026-12-05 | F969, F970 |
| Exclusion Audience list (app campaigns) | Audiences settings | — | Not stated | Builds a list of users to exclude, from existing user IDs or emails, or from users who completed first_open. | Not seen on screen | 2026-12-05 | F971 |

## Ad group level


### Ad group: Targeting and delivery

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Activity group subdivisions (Travel) | Not stated | Country or territory; Region; City; Activity ID; User rating | Included | Subdivides activity groups; matching activities are included by default. | Not seen on screen | 2026-12-05 | F972 |
| Age range criteria (Google Ads API) | Google Ads API: AdGroupCriterion.status | — | Not stated | The API reference description of the status field gives an example: campaigns by default show to users of all age ranges unless excluded. This is example text, not a default of the field. The Google Ads UI shows each age range as enabled, but the API status shows removed when no positive criterion was added. | Not seen on screen | 2026-12-18 | F2129 |
| Age targeting | Not stated | 18-24; 25-34; 35-44; 45-54; 55-64; 65+; Unknown | Unknown | Targets chosen age groups; Unknown is selected by default and keeping it reaches sites that opt out of demographic targeting. | Not seen on screen | 2026-12-05 | F973–F975 |
| Age, gender and parental status demographic targeting | Not stated | Enabled | Not stated | Positive age, gender and parental status targeting should be set to enabled. | Not seen on screen | 2026-12-05 | F976 |
| App categories (Display placements) | Ad group placement editor | — | Not stated | Targets Display ads to app categories whose names match the store categories. | Not seen on screen | 2026-12-05 | F977–F979 |
| Audience bid adjustment | Not stated | — | +0% | Lets you vary the Hotel Ads landing page for the audience lists the adjustment applies to. Variants named in the sources: Hotel Ads. | Not seen on screen | 2026-12-05 | F980, F981 |
| Audience expansion | Not stated | Enabled; Disabled | Not stated | For Video campaigns, enables audience expansion for remarketing or Customer Match and includes similar audiences on all ad groups. Variants named in the sources: Video campaigns; Lookalike segments. | Not seen on screen | 2026-12-05 | F982–F984 |
| Audience targeting (Display) | Not stated | Manual; Automated targeting | Not stated | Manual targeting limits ads to chosen audience segments; the article recommends Automated targeting for the broadest optimal reach. | Not seen on screen | 2026-12-05 | F985, F986 |
| Audience targeting setting | Not stated | Observation; Targeting | Observation | Targeting limits ads to data segment members; Observation lets you watch segment performance and set bid adjustments without restricting reach. Variants named in the sources: Search and Shopping; paused audiences. | Not seen on screen | 2026-12-05 | F987–F995 |
| Audience targeting setting | Not stated | Observation; Targeting | Targeting | Default when no active audience segment exists for Video and Display Network campaigns. Variants named in the sources: Video and Display. | Not seen on screen | 2026-12-05 | F987, F988, F993, F996 |
| Audience type (Discovery and Demand Gen) | Not stated | — | Advertiser-curated audiences | Discovery and Demand Gen campaigns use advertiser-curated audiences by default and may be restricted for sensitive interest categories. | Not seen on screen | 2026-12-05 | F997 |
| Bid adjustments | Not stated | Increase; Decrease | Not stated | Display-only campaigns can use bid adjustments; bid adjustments cannot be set on keywords in any campaign type. Variants named in the sources: Display campaigns. | Not seen on screen | 2026-12-05 | F998–F1003 |
| Content targeting removal (conversion campaigns) | Ad group settings | — | Not stated | Content targeting is removed from existing conversion campaigns using ad group settings. | Not seen on screen | 2026-12-05 | F1004 |
| Demographic expansion restriction (Demand Gen) | Create > Campaign, step 5 > ad group audience > optimized targeting | — | Not stated | With optimized targeting on, demographic expansion also takes effect; you can restrict it to the age and gender specifications you selected. | Not seen on screen | 2026-12-18 | F2054 |
| Demographic settings (Access to opportunities fix) | Not stated | Enable | Not stated | Set all demographics to Enable to fix an Access to opportunities flag. | Not seen on screen | 2026-12-05 | F1005 |
| Dynamic ad target type | Dynamic Ad Targets section of the page menu | URL Equals; URL contains | Not stated | A URL Equals target targets one URL at a time; a URL contains target matches pages whose URLs contain the specified text. | Not seen on screen | 2026-12-18 | F2025 |
| Exclude demographic expansion (Google Ads API) | Google Ads API: AdGroup.exclude_demographic_expansion | true; false | false (API default) | When true, demographics are excluded from the types of targeting that are expanded when optimized targeting is on; ignored when optimized targeting is off. | Not seen on screen | 2026-12-18 | F2127 |
| Gender targeting | Not stated | Female; Male; Unknown | Unknown | Targets chosen genders; Unknown is selected by default and keeping it reaches sites that opt out of demographic targeting. | Not seen on screen | 2026-12-05 | F973, F975, F1006 |
| Mobile inventory types | Not stated | Mobile app; Mobile app interstitial; Mobile web | Not stated | Selecting all mobile inventory types makes ads always show on mobile inventory. | Not seen on screen | 2026-12-05 | F1007, F1008 |
| NFL Lineup (Placement targeting) | Placement targeting | — | Not stated | Selecting it limits you to a restricted set of extra targeting options. | Not seen on screen | 2026-12-05 | F1009 |
| Observation or Targeting setting | Not stated | Observation; Targeting | Not stated | Observation monitors performance without changing reach; Targeting narrows the ad group or campaign to selected audiences or content. | Not seen on screen | 2026-12-05 | F1010–F1013 |
| Optimized targeting | Settings tab of an ad group > Optimized targeting section | On; Off; Opt out | On | Lets Google's AI find high-intent users beyond narrow segments; for strict age or gender rules, use it rather than manual exclusions. Variants named in the sources: Demand Gen; product feed campaign. Optimized targeting uses Google AI to find audiences beyond the ones you selected; you can opt out if you are not looking for new audiences. | Not seen on screen | 2026-12-05 | F1014–F1027 |
| Parental status targeting | Not stated | Parent; Not a parent; Unknown | Unknown | Targets chosen parental statuses; Unknown is selected by default and keeping it reaches sites that opt out of demographic targeting. | Not seen on screen | 2026-12-05 | F973, F975, F1028 |
| Placement status and bids | Placements page | — | Not stated | Placements can be paused, enabled, removed, edited, or have their bids changed from the Placements page. | Not seen on screen | 2026-12-05 | F1029 |
| Placement targeting mode (Display) | Not stated | Show only on those placements; Show on all eligible placements | Show only on those placements | Chooses whether ads run only on added placements or on all eligible placements based on other targeting, with placement bids raised. | Not seen on screen | 2026-12-05 | F1030, F1031 |
| Placements, topics, gender, age and parental status targeting | Not stated | Targeting | Targeting | Sets the default targeting for placements, topics, gender, age and parental status. | Not seen on screen | 2026-12-05 | F1032 |
| Specific webpages targeting | Not stated | exact URLs; page title; category; URL content | Not stated | Targets exact URLs or rules based on page title, category or URL content. | Not seen on screen | 2026-12-05 | F1033 |
| Subdivision status (Travel activity group) | Not stated | Automatic; Excluded | Excluded | Subdivisions start as Excluded and must be set to Automatic through the pencil icon for their activities to be targeted. | Not seen on screen | 2026-12-05 | F1034 |
| Target user group (app campaigns) | Not stated | All users; In-app actions | Not stated | Chooses All users for installs, or In-app actions to target users likely to view, install and then complete an in-app action. | Not seen on screen | 2026-12-05 | F1035, F1036 |
| Targeting method (Display campaigns) | Not stated | Optimized targeting; Targeting; Observation | Optimized targeting | Chooses how Display ads reach audiences; Targeting narrows reach to selected audiences, while Observation does not change who sees ads. | Not seen on screen | 2026-12-05 | F1037–F1040 |
| Targeting method drop-down | Ad group or campaign targeting page | Narrow targeting; Add observations | Not stated | Choose Narrow targeting or Add observations, then pick a method. | Not seen on screen | 2026-12-05 | F1041 |
| Targeting setting when pasting data segments | Not stated | Smart default (recommended); Observation; Targeting | Not stated | Smart default keeps the current targeting settings of existing segments; you can override the setting to Observation or Targeting when pasting. | Not seen on screen | 2026-12-05 | F1042–F1044 |
| Topic targeting (Display) | Ad group pencil icon > Edit topics | Targeting (recommended); Observation | Not stated | Chooses whether selected topics apply as targeting or as observation in a Display ad group. | Not seen on screen | 2026-12-05 | F1045 |
| Video demographic targeting | Not stated | Gender; Age; Parental status; Household income | Not stated | Covers these demographics for video ad groups; household income is available only in select countries. | Not seen on screen | 2026-12-05 | F1046 |

### Ad group: Keywords and matching

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Keyword bid (Max CPC) | Keywords page | — | Not stated | A keyword's own Max CPC overrides the ad group default bid for that keyword. | Not seen on screen | 2026-12-05 | F1047–F1049 |
| Keyword column (statistics) | Column icon > Attributes | — | Hidden | The Keyword column is hidden by default; check the Keyword box under Attributes and select Apply to show it. | Not seen on screen | 2026-12-05 | F1050, F1051 |
| Keyword match type | Not stated | Broad match; Exact; Phrase; Broad; Negative; Exact match | Broad match | Sets how a keyword matches searches; broad match is the default. Exact or phrase keywords can be switched to broad match in the Match Type column. Edits the match type of existing keywords to broad, phrase, exact or negative. Sets how closely a keyword's searches must match; broad match is the default for every keyword. | Not seen on screen | 2026-12-17 | F1052–F1062 |
| Keyword text and match type (mobile app) | Mobile app keyword edit screen | — | Not stated | Lets you change a keyword's text or match type in the app. | Not seen on screen | 2026-12-05 | F1063 |
| Negative keyword match type | Not stated | Broad | Broad | A broad negative keyword blocks an ad when the search contains all its terms in any order. Variants named in the sources: Search. | Not seen on screen | 2026-12-17 | F1064–F1066 |
| Search term matching | Ad groups > Settings > AI Max | On; Off | Turns on | Lets you turn search term matching off for specific ad groups once it is enabled at campaign level. Variants named in the sources: ad group; AI Max experiment; AI Max. | Not seen on screen | 2026-12-05 | F560, F937, F938, F940–F942, F1067–F1069 |
| Search term or landing page exclusion action | Not stated | Add as negative keyword; Add as negative URL | Not stated | Excludes a search term or landing page by adding it as a negative keyword or a negative URL. | Not seen on screen | 2026-12-05 | F1070 |

### Ad group: Shopping and Performance Max

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad group type (Dynamic ad group) | Not stated | Dynamic | Dynamic | Sets the type of ad group created when you make a Dynamic ad group. | Not seen on screen | 2026-12-05 | F1071 |
| Ad group type (Hotel Ads) | Not stated | Hotel booking links; Travel promotion | Not stated | New Hotel Ads campaigns offer these two ad group options. | Not seen on screen | 2026-12-05 | F1072 |
| Exclude listing group or subdivision | Not stated | Exclude | Not stated | Excludes a listing group or subdivision by clicking its green circle and selecting Exclude. | Not seen on screen | 2026-12-05 | F1073 |
| Hotel group | Not stated | All hotels | All hotels | Defines which hotels the campaign targets; the default targets every hotel in the linked Hotel Center account. | Not seen on screen | 2026-12-05 | F1074 |
| Max. CPC column (listing group bid) | Not stated | Manual bid; Automatic | Not stated | A product in no listing group must be included in one, with a manual bid or Automatic selected in the max. CPC column. | Not seen on screen | 2026-12-05 | F1075 |
| Product group inventory channel split (Shopping) | Not stated | Local stores | Not stated | Splits inventory by channel so that selecting local stores targets only local offers. | Not seen on screen | 2026-12-05 | F1076 |
| Product groups (Shopping ad group setup) | Ad group setup, step 9 | — | Not stated | Limits which products enter the campaign; only products that match all the requirements you select are added. | Not seen on screen | 2026-12-18 | F2080 |
| Products below video ad (product filter) | Not stated | No products; None; specific products | All products from the feed | No products stops products showing in the ad group; None lets all eligible feed products be shown. | Not seen on screen | 2026-12-05 | F1077–F1080 |
| Shopping Bid Simulator bid | Ad groups page > Default max. CPC column | — | Not stated | A bid chosen in the simulator can be applied to the product group; with Display Select the simulator covers only search traffic. | Not seen on screen | 2026-12-05 | F1081–F1083 |

### Ad group: Budget and bidding

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad group bid (new Shopping ad group) | Ad groups > plus button > Bid | — | Not stated | Sets the bid applied to the ad group's first product group, All products; it can be changed after creation, or refined with more product groups. | Not seen on screen | 2026-12-18 | F2105 |
| Ad group bid mode (Set a target) | Ad group settings > Bid section | Automated bid; Set a target | Automated bid | Ticking Set a target enters a manual target; unticking it returns the ad group to automated bid. | Not seen on screen | 2026-12-05 | F1084–F1087 |
| Ad group default max. CPC bid | Ad groups page > Default max. CPC column | — | Not stated | Sets the maximum cost-per-click default bid for the ad group, applying to keywords and placements that have no bid of their own. | Not seen on screen | 2026-12-05 | F402, F406, F1088–F1098 |
| Ad group target CPA | Target CPA column | — | Not stated | Changes an ad group's target CPA by entering a new value in the dialog and saving. | Not seen on screen | 2026-12-05 | F1099 |
| Bid strategy (Google-optimized bids, Dynamic ad group) | Not stated | Target CPA | Not stated | For Google-optimized bids, choose an automated bid strategy; Google recommends Target CPA. | Not seen on screen | 2026-12-05 | F1100 |
| Default max CPC or CPC% | Default max CPC or CPC% column | — | Not stated | Edits the ad group's default max CPC or CPC% bid. | Not seen on screen | 2026-12-05 | F1101 |
| Hotel group Max. CPC | Not stated | Excluded | Not stated | Setting Max. CPC to 0 causes an error in a hotel group report; use Excluded instead. | Not seen on screen | 2026-12-05 | F1102 |
| Target CPM bid (Video reach) | Ad group step > bid | — | Not stated | Sets the Target CPM bid amount; the in-built bid suggestion helps you bid enough to meet the frequency goal. | Not seen on screen | 2026-12-18 | F2065 |
| Target impression share location | Not stated | Absolute top of page; Top of page; Anywhere on the page | Not stated | Chooses where on the page the target impression share goal aims for. | Not seen on screen | 2026-12-05 | F1103 |
| Target return on ad spend checkbox (Maximize conversion value) | Not stated | On | Not stated | Optional target return on ad spend checkbox; leave it unticked for Maximize conversion value. | Not seen on screen | 2026-12-05 | F1104 |

### Ad group: Ads and assets

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad formats | AI Max settings in the ad group | Travel Promotion Ads; Text ads | All formats | Turns on Travel Promotion Ads through the format setting; they can serve without a responsive search ad unless Text ads is also selected. Variants named in the sources: AI Max, travel Search; travel ad group. | Not seen on screen | 2026-12-05 | F1105–F1108 |
| Ad formats (Search for travel) | Not stated | Text; Travel Promotion Ads; Booking Links | Not stated | Each ad group needs at least one format enabled; hotel formats and item groups are picked per ad group. | Not seen on screen | 2026-12-05 | F659, F1109 |
| Ad rotation | Not stated | Optimize | Not stated | Chooses ads for clicks in each auction using signals such as keyword, search term, device and location. | Not seen on screen | 2026-12-05 | F1110–F1112 |
| Custom Store Listings | Ad group > Ad Assets advanced options | Custom store listing link; None | Not stated | Links a custom store listing to the ad group; None unlinks it. | Not seen on screen | 2026-12-05 | F1113, F1114 |
| URL inclusions | Keywords and ads section | Off | Not stated | Adds chosen URLs for AI Max to use, and pinned Responsive Search Ad assets are then not used; needs search term matching, text customization and Final URL expansion on. Variants named in the sources: AI Max. | Not seen on screen | 2026-12-05 | F1115–F1121 |

### Ad group: Campaign setup

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad group status | Ad groups list > Edit drop-down | Paused; Enable; Pause; Remove | Not stated | A paused ad group does not show products; enable the ad group to show them. Pauses or enables one ad group from its status icon; the Edit drop-down also offers Remove. | Not seen on screen | 2026-12-05 | F1122–F1125 |
| Ad group type | Not stated | Standard | Standard | Standard is the default ad group type. | Not seen on screen | 2026-12-05 | F1126 |
| Ad group type (hotel campaign) | Not stated | Travel Promotion Ads | Not stated | Selecting Travel Promotion Ads as the ad group type creates Travel Promotion Ads in a hotel campaign. | Not seen on screen | 2026-12-05 | F1127 |
| Dynamic ad group domain | Create a Search campaign > Set up ad groups > Create dynamic ad groups | — | Not stated | Sets the website domain or subdomain that Google uses to generate dynamic ads. | Not seen on screen | 2026-12-18 | F2024 |
| Item group | Not stated | — | Not stated | Booking Links are targeted only by item group and ignore keywords, search term matching and brand settings. Variants named in the sources: ad group; travel feed. | Not seen on screen | 2026-12-05 | F1068, F1128, F1129 |
| Select a campaign (new Shopping ad group) | Ad groups > plus button > Select a campaign | — | Not stated | Chooses the campaign the new ad group belongs to; you can't change the campaign after the ad group has been created. | Not seen on screen | 2026-12-18 | F2104 |

### Ad group: Audiences and data

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Additional demographics | Not stated | Household income; Parental status | Not stated | Adds household income and parental status to audience selections; age and gender are shown by default. | Not seen on screen | 2026-12-05 | F1130 |
| Audience option | Not stated | Smart default; Observation; Targeting | Not stated | Smart default picks how to use an audience based on the network targeted, Observation collects data without limiting viewers, and Targeting limits ads to the chosen audiences. | Not seen on screen | 2026-12-05 | F1131–F1133 |
| Audience segments (Video campaign) | Audiences > Audience segments module > Edit audience segments > Ad group > Browse | Who they are (Detailed demographics); What their interests and habits are (Affinity); What they are actively researching or planning (In-market and life events); How they have interacted with your business (Your data and similar segments) | Not stated | Narrows the ad group to viewers in the checked segments. | Not seen on screen | 2026-12-18 | F2076 |
| Audience signal (App campaign) | Ad groups page > Audience signal section | Create audience signal | Not stated | Adds audience hints that help you reach your intended customers faster. | Not seen on screen | 2026-12-18 | F2085 |
| Customer Match targeting and observation | Not stated | Targeting; Observation; Exclusions | Not stated | Policy-compliant advertisers can use Observation and Exclusions; accounts meeting the 90-day history and spend conditions can also use Targeting and bid adjustments. | Not seen on screen | 2026-12-05 | F1134, F1135 |
| Lookalike reach | Not stated | Narrow; Balanced; Broad | Not stated | Sets how wide the Lookalike segment reaches. | Not seen on screen | 2026-12-05 | F1136 |

### Ad group: Other

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| AI Max ad formats (ad group) | Ad group AI Max settings | Text ads; Travel Promotion Ads; Booking Links | All AI Max ad formats are selected | Chooses which formats can serve; at least one must stay selected, and text ads require a responsive search ad. | Not seen on screen | 2026-12-05 | F1137–F1142 |
| App URL (iOS App campaigns for engagement) | Advanced Options | — | Not stated | Sets the app page users open after installation; edit it in the App URL field and select Save. | Not seen on screen | 2026-12-05 | F1143, F1144 |

## Ad level


### Ad: Ads and assets

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad assets (App campaign) | Ad groups page > Ad Assets section | Headlines; Descriptions; Images; Videos; HTML5; Promotions | Not stated | Supplies the creative for app ads; you can add up to 20 of each of the image, video and HTML5 assets. | Not seen on screen | 2026-12-18 | F2082 |
| Ad device preference (Google Ads API) | Google Ads API: Ad.device_preference | Mobile | Not stated | When set, the ad is preferred over other ads on a mobile device and can still show on other device types; supported only by some ad types. If unspecified (no device preference), all devices are targeted; the page does not call this a default. | Not seen on screen | 2026-12-18 | F2128 |
| Ad status (pause or enable) | Ads list menu | Pause; Enable | Not stated | Pauses or resumes an individual ad from the Ads list. | Not seen on screen | 2026-12-05 | F1145 |
| Ad URL options (video ad) | Video ad creation > Ad URL options (advanced) | Tracking template; Final URL suffix; Custom parameters | Not stated | Adds tracking data to the final URL of the video ad. | Not seen on screen | 2026-12-18 | F2070 |
| Add to (callout asset) | Campaigns > Assets > plus button > Callout > Add to drop-down | Account; Campaign; Ad group | Not stated | Sets the level where the callout is added. | Not seen on screen | 2026-12-18 | F2099 |
| Add to (sitelink asset) | Campaigns > Assets > plus button > Sitelink > Add to drop-down | — | Not stated | Sets whether a new sitelink applies at the account, campaign or ad group level; Google suggests creating at least 4 sitelinks at the account level. | Not seen on screen | 2026-12-18 | F2096 |
| Asset generation panel (regenerate pre-filled assets) | Not stated | Generate assets | Not stated | Regenerates pre-filled assets after the information is changed, which also clears the chat content. | Not seen on screen | 2026-12-05 | F1146 |
| Asset group and ad rows (Associations view filter) | Associations view > filter settings | — | Filtered out | Asset group and ad rows must be enabled in the filter settings to show in Associations view. | Not seen on screen | 2026-12-05 | F1147 |
| Asset level (account or campaign) | Not stated | Campaign level | Not stated | Sets whether a new asset is added at account or campaign level; Google recommends one of them for best results. | Not seen on screen | 2026-12-05 | F1148 |
| Asset scheduling (callout asset) | Edit callout window > Advanced options | Start date; End date; Add Schedule | Not stated | Sets when the callout starts and stops appearing, and adds more timeframes for it to appear. | Not seen on screen | 2026-12-18 | F2101 |
| Asset scheduling (sitelink asset) | Assets > Associations > Edit > Advanced options | Start date; End date; Add Schedule | Not stated | Limits a sitelink to a start and end date, and to chosen days and times. | Not seen on screen | 2026-12-18 | F2097 |
| Auto-generated assets (asset group) | Asset group page | — | Auto-generate assets | Lets Google create assets when you supply none; Google recommends adding your own assets so the campaign serves across surfaces. | Not seen on screen | 2026-12-18 | F2047 |
| Auto-generated video ads (Demand Gen) | Not stated | Enable; Disable | Not stated | Turns auto-generated video ads on or off at ad level; App and Performance Max disable them when you upload your own videos. | Not seen on screen | 2026-12-05 | F1149, F1150 |
| Auto-generated video ads | Ad settings | On; Off | On | Creates video ads automatically for new campaigns; they turn off once you upload your own videos, and can be turned off in ad settings. | Not seen on screen | 2026-12-05 | F1213–F1215 |
| Automatically created assets (Performance Max) | Performance Max campaign settings | Off | Not stated | Lets you turn off unwanted auto-generated assets in Performance Max campaigns. | Not seen on screen | 2026-12-05 | F1151 |
| Automatically shown assets | Not stated | Opt out | Not stated | Advertisers can opt out of automatically shown assets. | Not seen on screen | 2026-12-05 | F1152 |
| Bookings | Not stated | On | On | On by default only for eligible verticals with an active booking integration on the Business Profile. | Not seen on screen | 2026-12-05 | F1153 |
| Brand guidelines (asset group) | Edit assets > Brand guidelines | Update brand guidelines | Not stated | Lets you update an asset group's brand guidelines from Edit assets. | Not seen on screen | 2026-12-05 | F1154 |
| Bulk edit options (app assets) | Not stated | Edit; Find and replace; Add text; Change case | Not stated | Offers these bulk editing options for app assets. | Not seen on screen | 2026-12-05 | F1155 |
| Call asset schedule (Advanced options) | Advanced options | — | Not stated | A call asset can be scheduled to show only on set days and hours. | Not seen on screen | 2026-12-05 | F1156 |
| Call assets (responsive search ads) | More Asset Types | — | Not stated | Adds call assets to responsive search ads. | Not seen on screen | 2026-12-05 | F1157 |
| Call to action | Not stated | Automated; chosen from a list; Automated by default; Sign up; Subscribe; Selected from a list | Automated | A call to action is required, one per asset group, either automated by default or chosen from a list. Variants named in the sources: asset group; CTA. Sets the call-to-action button; one is required, and it is automated by default or picked from a list that matches the goal. Each ad needs one call to action, either automated or chosen from a list. | Not seen on screen | 2026-12-05 | F1158–F1163 |
| Call-to-action button type (location assets) | Not stated | Phone calls; Directions; Lead form submissions; Appointments | Not stated | Chooses the call-to-action button shown on ads, depending on business and campaign settings. | Not seen on screen | 2026-12-05 | F1164 |
| Companion banner (video ad) | Video ad creation | Auto-generated from channel videos; Manual upload | Not stated | Sets the image shown beside the video; companion banners appear on computers only. | Not seen on screen | 2026-12-18 | F2069 |
| Countdown time zone | Not stated | Ad viewer's time zone; Account time zone | Not stated | Counts down to the end time in each viewer's time zone or in the Google Ads account's time zone. | Not seen on screen | 2026-12-05 | F1165, F1166 |
| Create a new video asset during Performance Max setup | Performance Max campaign setup | Need a new video | Not stated | Lets you create a video asset during Performance Max campaign setup. | Not seen on screen | 2026-12-05 | F1167 |
| Create or reuse (callout asset) | Campaigns > Assets > plus button > Callout > Add to drop-down | Create a new callout; Use existing | Create a new callout | Chooses between typing new callout text and reusing callouts already in the account; callout text is limited to 25 characters in most languages, or 12 characters in double-width languages. | Not seen on screen | 2026-12-18 | F2100 |
| Dealership locator (lead form qualifying question) | Qualifying questions | — | Not stated | Adds a dealership locator by selecting the preferred dealership qualifying question. | Not seen on screen | 2026-12-05 | F1168 |
| Default ad type (Display Network) | Not stated | Responsive display ads; Responsive ads | Responsive display ads | Responsive display ads have replaced responsive ads as the default ad type for the Display Network. | Not seen on screen | 2026-12-05 | F1169, F1170 |
| Default text | Not stated | — | Not stated | The default word is used when no ad group keyword can replace the insertion code or the keyword is too long to fit. Variants named in the sources: keyword insertion; location insertion. | Not seen on screen | 2026-12-05 | F1171–F1174 |
| Descriptions (responsive search ad) | Campaigns > Ads > plus button > Responsive search ad | — | Not stated | Provides the descriptions that Google Ads combines into ads; enter a minimum of 2 descriptions and up to 4. | Not seen on screen | 2026-12-18 | F2029 |
| Display path (responsive search ad) | Responsive search ad setup > Final URL and display path | — | Only the domain | Adds path text after the domain in the display URL; the path fields support up to 15 each, and paths are not guaranteed to show. | Not seen on screen | 2026-12-18 | F2031, F2032 |
| Display URL (video ad) | Video ad creation | — | Not stated | Shows a website address in the ad; it can be up to 255 characters. | Not seen on screen | 2026-12-18 | F2066 |
| Dynamic ad options (promotion text) | More options | — | Not stated | When Dynamic ad options is checked, promotion text can be entered for the ad. | Not seen on screen | 2026-12-05 | F1175 |
| Dynamic sitelinks | Not stated | Enabled | Not stated | Keeping it enabled gives Google more chances to show assets with your ads. | Not seen on screen | 2026-12-05 | F1176 |
| Dynamic text type (Ad customizer) | Not stated | IF function; Countdown | Not stated | Typing a brace opens dynamic text types; IF inserts specific text when a device or audience condition is met. | Not seen on screen | 2026-12-05 | F1177–F1180 |
| Email lead notifications | Notifications section | — | Not stated | Sends lead notifications to an email address entered when setting up the lead form asset. | Not seen on screen | 2026-12-05 | F1181 |
| Final URL for mobile (Ad URL options) | Ad URL options | — | Not stated | Separate mobile landing pages, such as AMP pages, are entered in this field. | Not seen on screen | 2026-12-05 | F1182 |
| Final URL suffix (ad) | Campaigns > Ads > Edit > Ad URL options (advanced) | — | Not stated | Sets a final URL suffix for one ad. | Not seen on screen | 2026-12-18 | F2036 |
| Headlines (responsive search ad) | Campaigns > Ads > plus button > Responsive search ad | — | Not stated | Provides the headlines that Google Ads combines into ads; enter a minimum of 3 headlines and up to 15. | Not seen on screen | 2026-12-18 | F2028 |
| Image enhancements | Settings > Asset optimization | Opt out; On; Off | On (Help page); opted in for Performance Max by default (API default, GENERATE_IMAGE_ENHANCEMENT) | Opting out is advised, because image enhancements can crop your own AI label. Can be turned off at any time; App campaigns turn it on when a performance opportunity is detected. Variants named in the sources: Performance Max; Demand Gen; App. | Not seen on screen | 2026-12-18 | F1183, F1222–F1228, F2118 |
| Image, logo and video assets (responsive display ad) | Ad assets section > Images, Logos and Videos buttons | Images; Logos; Videos | Not stated | Images can be landscape (1.91:1, 1200 x 628 pixels) or square (1200 x 1200 pixels); logos can be landscape (4:1, 1200 x 300 pixels) or square (1200 x 1200 pixels); a video is added as a YouTube link. | Not seen on screen | 2026-12-18 | F2103 |
| Keyword insertion | Not stated | Manual method | Not stated | Can correct misspelled keywords or show default text; in the manual method, insert {keyword:default text} where the keyword should appear. | Not seen on screen | 2026-12-05 | F1184–F1186 |
| Landing page preview | Final URL card | On; Off | On | Shows a landing page preview for new campaigns; turn it off by unchecking the box in the Final URL card. Variants named in the sources: Demand Gen video creative optimizations. | Not seen on screen | 2026-12-05 | F1187–F1189 |
| Location assets | Campaigns > Assets | — | Not stated | Turns on location assets by linking a verified Business Profile or selecting specific chain locations. Variants named in the sources: Performance Max with Vehicle Feeds. | Not seen on screen | 2026-12-05 | F1190–F1193 |
| Long headline (video ad) | Video ad creation | — | Not stated | Promotes your product or service; required for multi-format ads, up to 90 characters. | Not seen on screen | 2026-12-18 | F2067 |
| Messages | Not stated | On | On | Lets prospective customers start text or email conversations through the ad. | Not seen on screen | 2026-12-05 | F1194 |
| Pin (responsive search ad) | Pin icon to the right of a headline or description | Headline position 1; Headline position 2; Headline position 3; Description position 1; Description position 2 | Headlines and descriptions can appear in any order | Pinning a headline or description makes it show only in the chosen position. | Not seen on screen | 2026-12-18 | F2030 |
| Promotion type | Not stated | monetary discount; percent discount; up to monetary discount; up to percent discount | Not stated | Chooses the kind of discount a promotion shows. | Not seen on screen | 2026-12-05 | F1195 |
| Recommended assets (responsive display ad) | Create responsive display ads | Images; Logos; Headlines; Descriptions; Video | Not stated | To improve effectiveness Google suggests uploading 5 or more images, 2 or more logos, 5 headlines and 5 descriptions, and optionally a video. | Not seen on screen | 2026-12-18 | F2061 |
| Remove automated asset | Assets > Edit dropdown | Remove | Not stated | Removes an automated asset through the Edit dropdown beside its name. | Not seen on screen | 2026-12-05 | F1196 |
| Reported calls | Not stated | On | Not stated | Reported calls are turned on per ad, not for the whole business. | Not seen on screen | 2026-12-05 | F1197 |
| Short call-to-action headline (video ad) | Video ad creation | — | Not stated | An optional headline that accompanies the call-to-action, up to 15 characters. | Not seen on screen | 2026-12-18 | F2068 |
| Sitelinks used by ad groups | Assets > Associations > Sitelink list > check boxes > Remove | — | Using campaign-level sitelinks | Removing ad group level sitelinks lets ad groups use the campaign-level sitelinks again. | Not seen on screen | 2026-12-18 | F2098 |
| Store ratings | Not stated | On; Off | On | Can be turned off for ads using the steps on the page; once a store has a rating, it shows by default. | Not seen on screen | 2026-12-05 | F1198, F1199 |
| Text assets (responsive display ad) | Ad information form after selecting Responsive display ad | Short headline; Long headline; Description; Business name | Not stated | Provides the text of the ad: 1 to 5 short headlines of 30 characters or fewer, a long headline of 90 characters or fewer, and at least 1 and up to 5 descriptions. | Not seen on screen | 2026-12-18 | F2102 |
| Text, image and video assets (asset group) | Build your asset group | — | Not stated | Google's recommended asset guidelines are up to 15 images, 5 logos, 5 videos, 15 headlines of up to 30 characters, 5 long headlines of up to 90 characters, one short description of up to 60 characters and up to 4 long descriptions of up to 90 characters. | Not seen on screen | 2026-12-18 | F2048 |
| Use forwarding number (call asset) | Not stated | Yes; No | No | Chooses whether a call asset uses a forwarding number. | Not seen on screen | 2026-12-05 | F1200 |
| Webhook integration (lead form) | Other data integration options | — | Not stated | Lets you enter a webhook URL and key to connect the lead form to a CRM. | Not seen on screen | 2026-12-05 | F1201 |
| Wizard-suggested assets | Ad Strength wizard | — | Pre-selected | Lets you deselect any suggested asset you do not want. | Not seen on screen | 2026-12-05 | F1202 |
| Zalo URL | Not stated | Custom URL name; Account ID; Default URL | Default URL | A custom URL name or the account ID can be used instead of the default URL. | Not seen on screen | 2026-12-05 | F1203 |

### Ad: Creative formats

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad format (Demand Gen) | Not stated | Video and hotels; single image ad; carousel image ad | Video and hotels | Chooses the ad format; the hotel feed does not show for single image or carousel image ads. | Not seen on screen | 2026-12-05 | F1204, F1205 |
| Ad preview view | Ad preview toggle (top right corner) | By Property; By Format | Not stated | Switches the ad preview between By Property and By Format views. | Not seen on screen | 2026-12-05 | F1206 |
| Adaptive layouts | Not stated | Checked | Checked | Checkbox for adaptive layouts; checked by default in existing Demand Gen campaigns. Variants named in the sources: image enhancements; Demand Gen. | Not seen on screen | 2026-12-05 | F1207, F1208 |
| AI label | Not stated | Label the asset as AI; Not to label it | Not stated | Chooses, when managing AI labels in campaign creation, whether each asset is labelled as AI. Variants named in the sources: asset; YouTube video. | Not seen on screen | 2026-12-05 | F1209–F1211 |
| Animated images | Not stated | Checked | Checked | Checkbox for animated images; checked by default in existing Demand Gen campaigns. Variants named in the sources: image enhancements; Demand Gen. | Not seen on screen | 2026-12-05 | F1207, F1208 |
| Audio ad duration | Not stated | Non-skippable at 6-15 seconds; Skippable at 15-30 seconds; Custom at 6-30 seconds | Not stated | Sets the length of an audio ad as non-skippable, skippable or custom. | Not seen on screen | 2026-12-05 | F1212 |
| Creative types (Demand Gen) | Not stated | Image; Video | Image and Video | Image and Video creative types are selected by default in Demand Gen ads. | Not seen on screen | 2026-12-05 | F1216 |
| Description and long headline fields | Not stated | — | Blank | Blank by default in the automatically created multi-format ad; they must be provided when the campaign is changed. | Not seen on screen | 2026-12-05 | F1217, F1218 |
| Desired video duration (Trim video) | Trim video > Desired video duration section | — | Not stated | Lets you select the desired duration of a trimmed video. | Not seen on screen | 2026-12-05 | F1219 |
| Display ad format (responsive or uploaded) | Not stated | Responsive; Uploaded Display ads | Responsive | Display ads are responsive unless uploaded Display ads are used. | Not seen on screen | 2026-12-05 | F1220 |
| Google AI image enhancements | Not stated | Crop; Uncrop; Animate; Blur; Filter | Not stated | Google AI can enhance uploaded images with these options. | Not seen on screen | 2026-12-05 | F1221 |
| Landing page images | Settings > Asset optimization | On; Off | Enabled (new Performance Max campaigns when opted into Dynamic images) | Lets Google use landing page images in Performance Max ads; set with its checkbox under Asset optimization. Variants named in the sources: Performance Max. | Not seen on screen | 2026-12-05 | F1222, F1224, F1229–F1233 |
| Optional creative options (Video action) | Not stated | Sitelink assets; Lead form assets; Product feeds from Merchant Center | Not stated | Adds a creative option to Video action ads; only one option can serve at a time, and only on the mobile skippable in-stream format. | Not seen on screen | 2026-12-05 | F1234–F1237 |
| Product Feed option (CPM Masthead) | Not stated | Product Feed | Not stated | Works only with CPM Masthead on mobile. | Not seen on screen | 2026-12-05 | F1238 |
| Upload destination for generated videos | Not stated | Default linked YouTube channel; Video ad storage channel | Default linked YouTube channel | Changes where generated videos are uploaded, from the default linked YouTube channel to a video ad storage channel. | Not seen on screen | 2026-12-05 | F1239 |
| Video formats shown (Demand Gen) | Not stated | — | All formats | Limits videos to chosen formats by selecting at least one video per format; a video that does not meet a format's requirements cannot be selected for it. | Not seen on screen | 2026-12-05 | F1240–F1242 |
| Video layout (Masthead) | Not stated | Immersive | Immersive | Sets the layout of the Masthead video on TV screens; Immersive is the default layout. | Not seen on screen | 2026-12-05 | F1243 |
| Video upload channel (Video Builder) | Create > Campaign, step 6 > Media Picker > Videos > Create > Continue to upload | Your video ad storage channel, created by YouTube; Your own channel | Not stated | Chooses which YouTube channel a video made in Video Builder is uploaded to. | Not seen on screen | 2026-12-18 | F2055 |

### Ad: Shopping and Performance Max

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Asset group URL options | Not stated | Tracking template; Final URL suffix; Custom parameters | Not stated | Sets URL tracking fields for an asset group, using the ValueTrack parameters that Performance Max supports. | Not seen on screen | 2026-12-05 | F1244–F1246 |
| Custom labels for page-feed URLs | Asset group settings | — | Not stated | Uses custom labels to select page-feed URLs; the page feed must be attached to the campaign. | Not seen on screen | 2026-12-05 | F1247 |
| Final URL expansion | Asset group settings | On | eligible for expansion unless opted out (API default, URLs in a Performance Max asset group) | When turned on, a page feed acts as a strong signal that prioritizes key pages. Variants named in the sources: Performance Max; commerce media. | Not seen on screen | 2026-12-18 | F1248, F1249, F2114 |
| Hotel callout association | Assets in the Campaigns menu | — | Not stated | Associates a hotel callout with an entity by selecting its checkbox, then Add to, then the entity. | Not seen on screen | 2026-12-05 | F1250, F1251 |
| Listing group channel split (Performance Max) | Not stated | Local stores | Not stated | Splits listing groups by channel so that selecting local stores targets only local offers. | Not seen on screen | 2026-12-05 | F1252 |
| Listing groups (asset group) | Asset group page > Listing groups | All products; Use a selection of products | All products in your attached Google Merchant Center account | Sets which products can appear in the ads of the asset group. | Not seen on screen | 2026-12-18 | F2045 |
| Prioritized products checkbox | Not stated | Ticked; Not ticked | Not stated | When not ticked, the whole feed is used as the asset by default. | Not seen on screen | 2026-12-05 | F1253, F1254 |
| Product attribute filters (asset group listing groups) | Asset group page > Listing groups > Use a selection of products drop-down | Category; Brand; Item ID; Condition; Product type; Channel; Custom labels | Not stated | Filters the products in the asset group by attribute values; product types can also be entered in bulk, separated by line breaks. | Not seen on screen | 2026-12-18 | F2046 |
| Search themes (asset group) | Campaigns > Asset groups > Summary view > pencil icon next to Signals > Signals card > Search themes | — | Not stated | Adds words and phrases your customers use, up to 50 per asset group, each entered by pressing Enter; search themes are optional and additive to the queries and placements Performance Max predicts will perform well. | Not seen on screen | 2026-12-18 | F2049 |
| Sourced videos (Performance Max) | Asset optimization; Asset group section | On; Off | On | Tick the checkbox to turn on sourced videos, or clear it to turn them off. | Not seen on screen | 2026-12-05 | F1255–F1257 |
| URL Contains rules (asset group) | Asset group settings | — | Not stated | Includes all URLs that contain a given path, such as /shoes. | Not seen on screen | 2026-12-05 | F1258 |

### Ad: App, lead and video campaigns

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad group deferred deep link (App URL) | App campaign assets > Advanced options > App URL | — | Not stated | Sets the in-app page URL that the deferred deep link opens; editing the App URL field updates it. | Not seen on screen | 2026-12-05 | F1259, F1260 |
| App asset platform | Not stated | Android; iOS | Not stated | When creating an app asset you choose the Android or iOS version of the app. | Not seen on screen | 2026-12-05 | F1261 |
| Deep link type | Not stated | App Links; Universal Links | Not stated | Google recommends App Links for Android and Universal Links for iOS when enabling deep links. | Not seen on screen | 2026-12-05 | F1262 |
| Lead form optimization | Not stated | More volume | More volume | Changes cost per lead and lead count; the default More volume uses fewer steps and may bring more leads with lower interest. | Not seen on screen | 2026-12-05 | F1263, F1264 |
| Video enhancements | Campaign settings > Asset optimization > Video | On; Off | On | Enhances Demand Gen video ads; on by default for new campaigns and can be turned off by unchecking Enhancement. Variants named in the sources: Video reach; Demand Gen. | Not seen on screen | 2026-12-05 | F1265–F1269 |

### Ad: Other

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Audiences (asset group) | Asset group > Audiences section | Existing audience | Not stated | Select an existing audience or create a new one in the asset group's Audiences section. | Not seen on screen | 2026-12-05 | F1270 |
| Brand verification request | Fix on the disapproved asset > Verify | — | Not stated | Lets you request brand verification by entering the trademark registration number and country. | Not seen on screen | 2026-12-05 | F1271 |
| Final URL suffix (sitelink) | Campaigns > Assets > Sitelink > Edit > Sitelink URL Options (advanced) | — | Not stated | Sets a final URL suffix for a sitelink asset. | Not seen on screen | 2026-12-18 | F2037 |
| Tracking template (sitelink) | Edit > Sitelink URL options | — | Not stated | Sets the tracking template for a sitelink. | Not seen on screen | 2026-12-05 | F1272, F1273 |

## Tools level


### Tools: Conversions and goals

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Account default conversion actions (app link) | Not stated | — | Purchase; Add to cart; Checkout started | Linking an account creates a purchase conversion action and sets suggested conversion actions as the account default. | Not seen on screen | 2026-12-05 | F1274, F1275 |
| Account-default goal | Not stated | — | Account-default goal | New campaigns automatically use the account-default goal for bidding and reporting; changing it needs manager access. | Not seen on screen | 2026-12-05 | F1276, F1277 |
| Account-default goal setting | Goals menu > Summary > Edit goal | On | Not stated | When on, the goal's primary actions count across campaigns in reporting and bidding, except campaigns with campaign-specific goals. | Not seen on screen | 2026-12-05 | F1278–F1282 |
| Action | Action drop-down | Web page visit; event; pagetype; dynx_pagetype; ecomm_pagetype; edu_pagetype; flight_pagetype; hotel_pagetype; hrental_pagetype; job_pagetype; listing_pagetype; local_pagetype; travel_pagetype | Web page visit | Extra Action options appear depending on the tag parameters on the site; the drop-down defaults to Web page visit. Variants named in the sources: conversion action type; website visitor rule. | Not seen on screen | 2026-12-05 | F1283–F1287 |
| ActiveCampaign API Access URL and Key | Settings > Developer | — | Not stated | Holds the ActiveCampaign API Access URL and Key that the integration needs. | Not seen on screen | 2026-12-05 | F1288 |
| App analytics provider | Not stated | Other provider | Not stated | Picks your app analytics provider; if it is not listed, choose Other provider and enter its ID. | Not seen on screen | 2026-12-05 | F1289 |
| App conversion tracking method | Not stated | Google Analytics; Google Play; Third-party app analytics | Not stated | Chooses which tool tracks app conversions. | Not seen on screen | 2026-12-05 | F1290 |
| App install conversion value | Not stated | A value in U.S. dollars per conversion; Choose not to use a conversion value | Not stated | Sets a dollar value per install conversion, or opts out of using a conversion value. | Not seen on screen | 2026-12-05 | F1291 |
| App install tracking (Firebase or third-party analytics) | Not stated | — | Captured by default | App installs and first opens after an ad click are captured when using Firebase or most third-party app analytics providers. | Not seen on screen | 2026-12-05 | F1292 |
| Attribution model | Edit settings > Attribution model | Data-driven | Data-driven (Help page); GOOGLE_SEARCH_ATTRIBUTION_DATA_DRIVEN (API guide default, the other value is GOOGLE_ADS_LAST_CLICK) | Sets how conversions are attributed for each conversion action, changing the Conversions and All conversions columns and bid optimization. | Not seen on screen | 2026-12-18 | F1293–F1305, F2139 |
| Attribution model (hotel booking) | Not stated | Last click | Not stated | Sets how conversion credit is assigned for hotel booking tracking; the model here is last click. | Not seen on screen | 2026-12-05 | F1306 |
| Attribution settings | Not stated | Google paid channels; Paid and organic channels | Not stated | Selects the channels attribution covers; with Paid and organic channels, window and count changes must be made in Google Analytics. | Not seen on screen | 2026-12-05 | F1307–F1309 |
| Before (split by delimiter) | Not stated | true; false | Not stated | true keeps the part before the delimiter; false keeps the part after it. | Not seen on screen | 2026-12-05 | F1310 |
| Biddable conversion goal source | Not stated | Account default; Campaign-specific conversion goals | Not stated | Chooses whether bidding uses the account default conversion goal or campaign-specific conversion goals. | Not seen on screen | 2026-12-05 | F1311 |
| Branded search lookback window | Not stated | 1 to 30 days | 7 days | Sets the lookback window used for branded search, from 1 to 30 days. | Not seen on screen | 2026-12-05 | F1312 |
| Cache option (phone snippet) | Not stated | True; False | Not stated | Set to false to stop the retrieved number being cached in a cookie. | Not seen on screen | 2026-12-05 | F1313 |
| Call duration threshold (AI-qualified call leads) | Edit on AI-qualified call leads > Lead qualification drop-down | — | Not stated | Sets the call duration threshold used to qualify call leads. | Not seen on screen | 2026-12-05 | F1314 |
| Call import method | Not stated | Manual import from API or upload; Track conversions from calls | Not stated | Chooses how a call import conversion action is created and that it tracks conversions from calls. | Not seen on screen | 2026-12-05 | F1315 |
| Change conversion action goal | Goals page > 3-dot icon next to a conversion action | Change to another goal | Not stated | Moves a conversion action to another goal from its three-dot menu. | Not seen on screen | 2026-12-05 | F1316, F1317 |
| Change Goal settings (campaign goals) | Change Goal settings | account default goals; campaign specific goals | Not stated | Campaigns can use account default goals, or campaign-specific goals that you choose. | Not seen on screen | 2026-12-05 | F1318, F1319 |
| Change to another conversion goal | 3-dot icon on the conversion action | — | Not stated | Moves a conversion action to another conversion goal. | Not seen on screen | 2026-12-05 | F1320 |
| Checkout completed event (linked account) | Not stated | Don't measure in linked account | Not stated | Choose this to turn off Shopify purchase measurement in a linked account. | Not seen on screen | 2026-12-05 | F1321 |
| Click-through conversion window | Settings tab of the conversion action's Edit settings | — | 30 days | Sets how long after an ad click a conversion can count; applies to web, imported, in-app and phone call conversions and to App campaigns. | Not seen on screen | 2026-12-05 | F1322–F1326 |
| Click-through window (local actions) | Conversions goal page | — | 30 days | Sets the click-through window for local actions conversions; it can be changed on the conversions goal page. | Not seen on screen | 2026-12-05 | F1327 |
| Conversion action count (secondary action) | Not stated | Secondary action not used for bidding optimization | Not stated | Keeps the conversion action out of the Conversions column and out of bid optimization. | Not seen on screen | 2026-12-05 | F1328 |
| Conversion action optimization | Conversion action optimization section of the goal | Primary; Secondary (observe only); Secondary | Secondary | Sets whether a conversion action is primary or secondary; wrong settings can stop Smart Bidding optimizing effectively. Variants named in the sources: primary or secondary. Sets a Secondary call conversion action to Primary optimization. | Not seen on screen | 2026-12-05 | F1329–F1335 |
| Conversion action primary or account default | Not stated | Primary; Account default | Not stated | Marks a conversion action as primary or as the account default, which changes the conversion goal; do this only after reporting is verified. | Not seen on screen | 2026-12-05 | F1336–F1339 |
| Conversion action primary or secondary | Not stated | Primary; Secondary | true if not set (API default, primary_for_goal) | Sets whether a conversion action is primary or secondary; a wrong choice can stop Smart Bidding from optimizing well. | Not seen on screen | 2026-12-18 | F1340, F1341, F2131 |
| Conversion action sharing | Manager account | — | Not stated | Conversion actions are shared across client accounts only through sharing set up in the manager account. Variants named in the sources: manager account. | Not seen on screen | 2026-12-05 | F1342, F1343 |
| Conversion action status (Enable) | Goals menu > Summary | Enable | ENABLED (API guide default, when a conversion action is created through the API) | A removed conversion action must be enabled again with Edit and Enable. The API default ENABLED applies when a conversion action is created through the API, not to this re-enable action. | Not seen on screen | 2026-12-18 | F1344, F2136 |
| Conversion adjustment identifier (GBRAID) | Not stated | Order ID | Not stated | For conversions originally counted with GBRAID, the order ID is the only identifier you can use in an adjustment. | Not seen on screen | 2026-12-05 | F1345 |
| Conversion category | Section menu > Conversions drop-down | Top 4 recommended categories; See all; see all | Best guess based on the previous category (Help page); DEFAULT (API guide default) | Chooses the category of a new conversion action from the recommended categories or the full list. | Not seen on screen | 2026-12-18 | F1346–F1351, F2137 |
| Conversion category (Google Play) | Not stated | App download | Not stated | Selecting App download as the category creates a Google Play conversion. | Not seen on screen | 2026-12-05 | F1352 |
| Conversion category (hotel booking) | Not stated | Purchase/Sale | Not stated | Sets the conversion category used when tracking hotel booking conversions. | Not seen on screen | 2026-12-05 | F1306 |
| Conversion Count | Not stated | One; Every | Every | Counts all conversions from one ad interaction within the conversion window, which BRAIDs and iOS gBraid tracking require. | Not seen on screen | 2026-12-05 | F1353–F1357 |
| Conversion counting option | Not stated | Every conversion | Not stated | Sets whether each conversion is counted; undoing a retraction by reupload needs every conversion counted. | Not seen on screen | 2026-12-05 | F1306, F1358, F1359 |
| Conversion goal | Not stated | qualified lead; converted lead | Not stated | Best practice is to set the conversion goal to qualified lead or converted lead when setting up enhanced conversions for leads. Variants named in the sources: enhanced conversions for leads; Performance Planner. | Not seen on screen | 2026-12-05 | F1360–F1362 |
| Conversion goal 'primary or secondary' | Conversion setup | Primary; Secondary | Secondary | Sets whether an automatically enabled app conversion feeds bidding; changing it from Secondary to Primary makes it count for bidding. Variants named in the sources: auto-enabled app conversions. | Not seen on screen | 2026-12-05 | F1363–F1368 |
| Conversion goal (primary or secondary) | Not stated | Primary; Secondary | Not stated | Misconfigured primary or secondary settings can stop Smart Bidding from optimizing effectively. | Not seen on screen | 2026-12-05 | F1369 |
| Conversion goal and action optimization | Not stated | Primary | Not stated | Must be set to Primary for the Purchase conversion when setting up conversions with cart data. | Not seen on screen | 2026-12-05 | F1370 |
| Conversion goal for store reporting (value rule) | Not stated | All conversion goals; Store visits; Store sales | Not stated | Chooses which conversion goals a store visit or store sale value rule reports on. | Not seen on screen | 2026-12-05 | F1371 |
| Conversion goals (commerce media) | Not stated | Purchase; Add-to-Cart | Not stated | Selects the purchase and Add-to-Cart goals that the commerce partner configured. | Not seen on screen | 2026-12-05 | F1372 |
| Conversion goals are used for reporting | Not stated | Campaign-specific goal settings | Not stated | Lets you set campaign-level store sales or store visits goals; only one of the two can be used at a time. | Not seen on screen | 2026-12-05 | F1373, F1374 |
| Conversion source (custom goals) | Not stated | Universal Analytics; Google Analytics 4 conversions | Not stated | For custom goals, selects GA4 conversions as the source instead of Universal Analytics. | Not seen on screen | 2026-12-05 | F1375 |
| Conversion tag count type | Not stated | Conversion events; Monetary values | Conversion events | Sets whether conversion tags count events or monetary values; the default counts conversion events. | Not seen on screen | 2026-12-05 | F1376 |
| Conversion tracking (onboarding box) | Not stated | Remove | Not stated | Choosing Remove opts out of conversion tracking; it can be turned back on later in the app Settings page. | Not seen on screen | 2026-12-05 | F1377, F1378 |
| Conversion tracking account (Google Ads API) | Google Ads API: conversion tracking account (create conversion actions guide) | — | itself as the conversion tracking account (API guide default) | Names the account used for conversion tracking. | Not seen on screen | 2026-12-18 | F2140 |
| Conversion tracking opt-in (app) | Settings tab | — | Not stated | Lets you opt back in at any time; opting out also turns off tracking for ads and free listings. | Not seen on screen | 2026-12-05 | F1379, F1380 |
| Conversion URL match type | Not stated | URL is; URL starts with; URL contains | Not stated | Chooses how the conversion page URL is matched when a conversion URL is added. | Not seen on screen | 2026-12-05 | F1381 |
| Conversion value option (hotel booking) | Not stated | Different values; Default value | Not stated | Sets how hotel booking conversion values are assigned, using different values with a default value. | Not seen on screen | 2026-12-05 | F1306 |
| Conversion value rule condition | Conversions drop-down under the Goals icon | Audiences; Geographic locations; Device; No condition | Not stated | Sets the condition a conversion value rule applies to; selecting several options within one condition works as OR. | Menu entry Goals > Conversions > Value rules seen | 2026-12-05 | F1382–F1385 |
| Conversion window | Settings | — | 30 days | Sets how long after a store sale or visit it can count; store sales and visits share this setting, so one change affects both. Variants named in the sources: store sales and store visits; third-party app provider; click-through, engaged-view, view-through. | Not seen on screen | 2026-12-05 | F1386–F1390 |
| Conversions setting | Conversion settings | — | Not stated | Controls which conversion actions are reported and which Smart Bidding optimizes for. | Not seen on screen | 2026-12-05 | F1391, F1392 |
| Count | Edit settings > Count | One; Every | One (calls from ads, Analytics goals, website phone calls, app install); Every (website, in-app, Analytics transaction, mobile number click, import) | One counts only one conversion per ad click, so page refreshes do not duplicate leads; a transaction ID is the recommended way to avoid double-counting purchases. Variants named in the sources: conversion action. | Not seen on screen | 2026-12-05 | F1309, F1393–F1406 |
| Count (conversions) | Not stated | Every conversion; Only 1 conversion | Not stated | Lets you count every conversion or only one conversion after an interaction. | Not seen on screen | 2026-12-05 | F1407, F1408 |
| Count setting (conversion action) | Not stated | Every; One | MANY_PER_CLICK (API guide default, the other value is ONE_PER_CLICK) | Every suits sales where each conversion adds value; One counts only one conversion per ad click, for leads. | Not seen on screen | 2026-12-18 | F1409–F1412, F2138 |
| Coverage rate period | Not stated | Last 7 days; Last 30 days | Last 7 days | Sets the period the coverage rate covers; it defaults to the last 7 days and can be switched to the last 30 days. | Not seen on screen | 2026-12-05 | F1413, F1414 |
| Cross-account conversion tracking | Not stated | Account-specific; Cross-account conversion tracking | Not stated | Switching tracking type moves campaigns that targeted one conversion action to the manager account's default conversion goals. | Not seen on screen | 2026-12-05 | F1415–F1417 |
| Currency for goal values | View settings | — | Not stated | Changing the currency in view settings changes the currency used for goal values. | Not seen on screen | 2026-12-05 | F1418 |
| Custom goals | Goals > Summary > Custom goals | — | Not stated | Adds a custom goal built from the conversion actions you pick. | Not seen on screen | 2026-12-05 | F1419 |
| Custom parameter operator | URL drop-down | Contains; Equals; Starts with | Not stated | Chooses how a custom parameter is matched in the URL. | Not seen on screen | 2026-12-05 | F1420 |
| Custom variables (enabled or paused) | Not stated | Enabled; Paused | Not stated | Only enabled custom variables can be used for reporting; re-enabling a paused one leaves a data gap. | Menu entry Goals > Conversions > Custom variables seen | 2026-12-05 | F1421–F1423 |
| Customer acquisition goal (new customer goal setup) | Not stated | Customer Acquisition | Not stated | Sets up the new customer goal by selecting Customer Acquisition and entering estimated average revenue from new customers. | Not seen on screen | 2026-12-05 | F1424 |
| Customer data terms | Settings under the Goals menu | — | Not stated | Accepting the terms on behalf of your company is required before enhanced conversions can be enabled. | Not seen on screen | 2026-12-05 | F1425–F1427 |
| Customer event settings | Settings tab > Customer event settings | — | Not stated | Its Manage button edits the conversion events. | Not seen on screen | 2026-12-05 | F1428 |
| Data-driven attribution switch | Goals menu > Attribution page > Switch to DDA tab | Switch to DDA; Opt out | Not stated | Sets whether the scheduled move to data-driven attribution happens as planned, or is opted out of or made earlier. | Not seen on screen | 2026-12-05 | F1429, F1430 |
| Deactivate YouTube store or Google Analytics | Settings tab | — | Not stated | Deactivate these in Settings before removing conversion tracking. | Not seen on screen | 2026-12-05 | F1431 |
| Default conversion value | Not stated | — | 1 | Value each conversion carries without dynamic value code; enter the dollar amount if you sell one item at one price. Skipping a value is not recommended. | Not seen on screen | 2026-12-05 | F1432–F1437 |
| Default credit setting (Analytics linking) | Not stated | Google Paid Channels | Google Paid Channels | Sets the credit setting for an Analytics property linking for the first time. | Not seen on screen | 2026-12-05 | F1438 |
| Default store sales value | Not stated | — | Not stated | Used for in-store uploads only when eligible uploads stop for a period; not used when automatic values arrive. Google recommends matching average order value. | Not seen on screen | 2026-12-05 | F1439–F1441 |
| Default value currency (conversion action) | Not stated | — | Not stated | Sets the currency of the default value. If none is set, tag currency codes are ignored; invalid tag codes fall back to the default value's currency. | Not seen on screen | 2026-12-05 | F1442–F1444 |
| Enabled status of automatically created app conversion | Not stated | Enabled; Disabled | Not stated | An automatically enabled app conversion can be disabled again, and that choice is kept. | Not seen on screen | 2026-12-05 | F1445, F1446 |
| Engaged-view conversion window (web and offline import; store visits and store sales) | Conversion action settings | — | 3 days | Sets how long web and offline conversion import conversions are tracked after an ad interaction. The 3-day sentence on Google's conversion windows page says "click-through" and may be a typo. | Not seen on screen | 2026-12-05 | F1447–F1450 |
| Engaged-view conversion window (Video Action, Demand Gen, Performance Max, App Connect, App campaigns for engagement) | Conversion action settings | — | 1 day | Sets how long conversions are tracked after an ad interaction for these campaign types and App Connect in-app actions. Variants named in the sources: Video Action, Demand Gen, Performance Max, App Connect; App campaigns for engagement. | Not seen on screen | 2026-12-05 | F1448, F1451, F1452 |
| Engaged-view conversion window (App campaigns for installs) | Conversion action settings | — | 2 days | Sets how long conversions are tracked after an ad interaction for App campaigns for installs; the page gives 2 days. | Not seen on screen | 2026-12-05 | F1448, F1453 |
| Enhanced conversions | Conversion settings | On | Not stated | From April 2026 web and leads enhanced conversions are one combined setting; upgrading offline import for leads also enables engaged-view and cross-device conversions. Variants named in the sources: web; app; account level; account or conversion action; web and leads. | Not seen on screen | 2026-12-05 | F1427, F1454–F1468 |
| Enhanced conversions for leads | Conversions > Settings | On | Not stated | Requires a Google-default attribution model such as data-driven attribution, and customer data terms accepted in account settings. Ticking the checkbox turns on enhanced conversions for leads. | Not seen on screen | 2026-12-05 | F1469–F1474, F1565 |
| Enhanced conversions for leads tag method | Goals Settings | Google tag; Google Tag Manager | Not stated | Turns on enhanced conversions for leads, with Google tag or Google Tag Manager as the method. Chooses Google tag or Google Tag Manager, depending on how the tag is set up on the website. | Not seen on screen | 2026-12-05 | F1475, F1476 |
| Enhanced conversions for web | Settings under the Goals icon > Enhanced conversions for web panel | On; Off | Not stated | Turning it on requires confirming Google Ads policy compliance and accepting the Data Processing Terms; clearing the checkbox turns it off. | Not seen on screen | 2026-12-05 | F1477–F1485 |
| Enhanced conversions method | Not stated | Google tag | Not stated | Manual or Tag Manager setups must have this method set to Google tag after the app is set up. | Not seen on screen | 2026-12-05 | F1486 |
| Enhanced conversions setup method | Not stated | Automatic; CSS selector; JavaScript | Not stated | Chooses how user-provided data is set up and managed; URL-set conversions can only use JavaScript, CSS selector or automatic. | Not seen on screen | 2026-12-05 | F1487–F1489 |
| Event snippet option | Not stated | Page load; Click | Page load | Page load counts a conversion when a customer visits the conversion page; click counts when a customer clicks a button or link. | Not seen on screen | 2026-12-05 | F1490, F1491 |
| Extraction mode (conversion value) | Not stated | CSS selector | Not stated | Must be set to CSS selector when extracting conversion values with CSS selectors. | Not seen on screen | 2026-12-05 | F1492 |
| Fallback timezone (open-ended file connections) | Transformation settings panel | — | account's timezone | Sets the timezone for rows without one; if none is selected, those rows are not imported. | Not seen on screen | 2026-12-05 | F1493–F1495 |
| Form interactions (ads cookie) | Google tag configuration, under the tools icon | Off | Google uses an ads cookie | Switching it off turns off the ads cookie that links hashed first-party data to conversions in the same session. | Not seen on screen | 2026-12-05 | F1496, F1497 |
| GA4 conversion import source | Not stated | App (Firebase); Web | Not stated | Chooses whether imported GA4 conversions come from an app or the web. | Not seen on screen | 2026-12-05 | F1498 |
| Goal value option | Not stated | YES | Not stated | Setting the goal value option to YES uses the Event value as the goal value. | Not seen on screen | 2026-12-05 | F1499 |
| Google Analytics in Firebase project | Project settings > Integrations tab | — | Not stated | Enables Google Analytics in a Firebase project so its apps link to data streams; a new project must have it enabled at creation. | Not seen on screen | 2026-12-05 | F1500–F1502 |
| History tracking | Not stated | Off | Off | Turns on tracking of stage changes for deals and leads; enabling it needs the Module Customization permission. Variants named in the sources: lead or opportunity object; Zoho CRM. | Not seen on screen | 2026-12-05 | F1503–F1506 |
| In-app event counting (App campaign) | Not stated | Every occurrence | Not stated | Chooses whether an in-app event counts only its first occurrence or every occurrence. | Not seen on screen | 2026-12-05 | F1507 |
| Include in Conversions | Not stated | Yes; No | Include data in the Conversions column | Decides whether a conversion action counts in Conversions; unchecking keeps imported conversions out of other campaigns' Smart Bidding. Variants named in the sources: conversion action. | Not seen on screen | 2026-12-05 | F1407, F1508–F1512 |
| Include in Conversions | Not stated | — | Selected (new import conversion actions) | Decides whether a conversion action is counted in the Conversions and Conversion value columns that bid strategies use. | Not seen on screen | 2026-12-05 | F1513, F1514 |
| Install-event value | Not stated | — | 1 | Sets the value counted for app install events; if none is chosen, a value of 1 is used when the data source is missing. | Not seen on screen | 2026-12-05 | F1515 |
| Key event lookback window | Not stated | Paid and organic channels; Google paid channels | Not stated | Paid and organic channels affects both Analytics key events and conversions; Google paid channels affects only Analytics key events. | Not seen on screen | 2026-12-05 | F1516, F1517 |
| Lead conversion goal | Not stated | Qualified lead; Converted lead | Converted lead | Picks qualified lead or converted lead as the goal for lead conversions; either is highly recommended. | Not seen on screen | 2026-12-05 | F1518–F1521 |
| Lead conversion import method | Not stated | Enhanced conversions for leads; GCLID-based offline conversion import | Not stated | Each conversion action uses one of these methods, never both. | Not seen on screen | 2026-12-05 | F1522 |
| Lead verification option | Not stated | ReCAPTCHA; double opt-in; server-side validation | Not stated | Adds an extra check to confirm that leads are authentic. | Not seen on screen | 2026-12-05 | F1523 |
| Local action types (Menu views, Orders) | Not stated | Menu views; Orders | Not stated | Menu views needs the Menu click option and Orders needs the Order click option for the business. | Not seen on screen | 2026-12-05 | F1524, F1525 |
| Loyalty Program Members | Not stated | Show benefits in eligible countries; Bid higher | Not stated | Lifecycle goal setting that requires a Purchase conversion goal; members can see benefits, be bid higher for, or both. | Not seen on screen | 2026-12-05 | F1526, F1527 |
| Mobile conversions filter | Not stated | — | Not stated | Sets the conversion amount; the filter lists URLs that do not receive more than that amount. Variants named in the sources: conversion amount; time period. | Not seen on screen | 2026-12-05 | F1528–F1530 |
| Offline conversion goal | Not stated | Store visits; Store sales | Not stated | Only one offline conversion goal can be chosen; store visits and store sales cannot be bid on at the same time. | Not seen on screen | 2026-12-05 | F1531 |
| Offline conversion measurement option (retail) | Not stated | Store sales measurement with values | Not stated | Recommended for offline retail sales; implement at least one conversion value measurement option. | Not seen on screen | 2026-12-05 | F1532, F1533 |
| Offline data source connection | Not stated | Direct connection; Third party integration by Zapier; Partner integration | Not stated | Chooses how offline conversion data connects to Google Ads. | Not seen on screen | 2026-12-05 | F1534 |
| Optimization goals (campaign) | Not stated | Account default goals; Custom goals | Account default goals | Chooses whether campaigns optimize to account default goals or to custom goals. | Not seen on screen | 2026-12-05 | F1535 |
| Phone call conversion category | Not stated | Phone call lead | Not stated | Chooses the category used for phone call conversions. | Not seen on screen | 2026-12-05 | F1536 |
| Phone call leads goal | Use these conversion goals to improve Leads | — | Not stated | Adds the Phone call leads goal; to get only phone call leads, remove all other goals from campaign settings. | Not seen on screen | 2026-12-05 | F1537–F1540 |
| Primary or secondary | Not stated | Primary; Secondary | Secondary | Keep only one Purchase action set to Primary; older duplicate Purchase actions are set to Secondary. Variants named in the sources: conversion action; auto-enabled app conversions. | Not seen on screen | 2026-12-05 | F1541–F1543 |
| Select report type (deep link validation) | Select report type drop-down | Validate all deeplinks | Not stated | Scans every deep link in the Android app and checks each one. | Not seen on screen | 2026-12-05 | F1544, F1545 |
| Select what you want to import (conversion import) | Not stated | Google Analytics 4 properties | Not stated | Chooses GA4 properties as the source when importing conversions. | Not seen on screen | 2026-12-05 | F1546 |
| Store goal conversion type | Not stated | store visits; store sales; contacts (Google hosted); directions (Google hosted) | Not stated | Chooses the offline action counted for a store goal, such as visits, sales, contacts or directions. | Not seen on screen | 2026-12-05 | F1547 |
| Store sales checkbox (Filter conversions by) | Filter conversions by | — | Not stated | Ticking the Store sales checkbox builds a custom store sales column. | Not seen on screen | 2026-12-05 | F1548 |
| Store sales data source | Not stated | Upload a file; Google Sheets; HTTPS; SFTP | Not stated | Selects where the store sales data comes from. | Not seen on screen | 2026-12-05 | F1549 |
| Store sales data type (compliance) | Not stated | Unhashed private customer data; Hashed data | Not stated | Requires ticking the compliance checkbox and confirming whether the data is unhashed or hashed. | Not seen on screen | 2026-12-05 | F1550 |
| Store sales measurement variant | Not stated | Default value | Not stated | Uploaded values fall back to the default value if data is not maintained; the default-value variant gives automatic counts. | Not seen on screen | 2026-12-05 | F1551–F1554 |
| Store visit conversion value | Not stated | Default store visit conversion value; Dynamic store sales values | Not stated | Sets store visit value from average basket size and visit-to-purchase rate, or uses dynamic store sales values. | Not seen on screen | 2026-12-05 | F1555, F1556 |
| Store visit conversion window | Not stated | 1 to 30 days | 30 days | Sets how long store visit conversions are tracked; you may shorten it if customers buy sooner after clicking. | Not seen on screen | 2026-12-05 | F1557–F1559 |
| Store visits conversion goal level | Not stated | Account-default goal | Not stated | Sets whether the store visits goal applies per campaign or as an account default, which Google recommends where possible. | Not seen on screen | 2026-12-05 | F1560, F1561 |
| Tag account dropdown | Not stated | Skip for now | Not stated | If you lack access to a tag's Google account, unselect the tag or choose Skip for now. | Not seen on screen | 2026-12-05 | F1562 |
| Tracking method | Not stated | Track conversions from clicks | Not stated | Chooses the tracking method for the Zoho CRM offline conversion import. Variants named in the sources: Oracle conversion import; Zoho CRM offline import. | Not seen on screen | 2026-12-05 | F1563, F1564 |
| URL for URL-based conversions | Conversion action settings | — | Not stated | The exact URL must be entered in the conversion action settings. | Not seen on screen | 2026-12-05 | F1566 |
| User data (tag field user_data) | Not stated | null | Not stated | Setting user_data to null opts out of user-data collection on select pages. Variants named in the sources: event tag; event settings. | Not seen on screen | 2026-12-05 | F1567, F1568 |
| User-provided data setup method | Enhanced conversions panel | — | Not stated | A dropdown in the enhanced conversions panel selects how user-provided data is set up. | Not seen on screen | 2026-12-05 | F1569 |
| Value (conversion action) | Value | Use different values for each conversion | Not stated | Lets each conversion carry its own transaction value; a default value is set and saved first. | Not seen on screen | 2026-12-05 | F1570, F1571 |
| Website call conversion event | Not stated | Someone calls a number shown on my website | Not stated | Records calls made to a phone number shown on your website; you add your phone number. | Not seen on screen | 2026-12-05 | F1572 |
| YouTube channel subscriptions action | Not stated | Primary action | Primary action | Sets whether channel subscriptions count as a primary or secondary action; changing it needs manager access. | Not seen on screen | 2026-12-05 | F1277, F1573 |
| YouTube follow-on views | Conversions Summary > Engagements > Edit goal | Primary action; Secondary action | Not stated | Primary action makes the campaign optimize for these views; Secondary action only reports them. | Not seen on screen | 2026-12-05 | F1574–F1576 |
| YouTube follow-on views action | Not stated | Secondary action | Secondary action | Sets the action type for follow-on views without overriding existing campaigns. | Not seen on screen | 2026-12-05 | F1577 |

### Tools: Analytics and tagging

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad user data (tag field ad_user_data) | Not stated | eu_consent_policy; granted; regional default; denied | Unset | Passes consent choices to Google; eu_consent_policy applies in consent-required regions, granted or regional default elsewhere. Denying it disables personal-data use for online advertising, including user_id and user-provided data. Variants named in the sources: consent. | Not seen on screen | 2026-12-05 | F1578, F1579, F1824–F1827 |
| Add CDN (gateway setup) | Not stated | Add CDN | Not stated | May need to be chosen when the gateway is already set up for another URL. | Not seen on screen | 2026-12-05 | F1580 |
| Additional Consent Checks | Not stated | Not set; No additional consent required | Not set | Not set means no additional consent checks; No additional consent required tells Tag Manager the tag needs none to fire. | Not seen on screen | 2026-12-05 | F1581–F1583 |
| Additional Google tag ID (Webflow) | Apps & Integrations | — | Not stated | Adds an additional Google tag ID to the Webflow site. | Not seen on screen | 2026-12-05 | F1584 |
| Ads cookie | Tools icon > Google tag settings | Off | Google uses an ads cookie | Turns the ads cookie on or off, which links hashed first-party customer data to later conversions in the same session. | Not seen on screen | 2026-12-05 | F1585, F1586 |
| Allow ad personalization signals (tag field allow_ad_personalization_signals) | Not stated | true; false | true | Setting it to false disables use of remarketing data for personalized ads across every product on the same Google tag. Variants named in the sources: gtag set command; Google tag. | Not seen on screen | 2026-12-05 | F1587–F1593 |
| Allow google signals (tag field allow_google_signals) | Not stated | true; false | true | Setting it to false disables all advertising features. | Not seen on screen | 2026-12-05 | F1594 |
| Allow user-provided data capabilities | Google tag settings | — | Not stated | Keep it enabled so Google Ads receives enhanced conversions data. | Not seen on screen | 2026-12-05 | F1595, F1596 |
| Analytics debug mode (Android) | Not stated | Enabled; Disabled | Not stated | Stays on until turned off with the adb setprop command; it is enabled automatically on emulators. | Not seen on screen | 2026-12-05 | F1597, F1598 |
| Analytics property selector | Conversion management link | — | Not stated | Changes the Analytics property the conversion management link opens, which is the last one accessed by default. | Not seen on screen | 2026-12-05 | F1599 |
| Automated script set up (tag gateway) | Not stated | Off | Not stated | Sites that use consent mode must turn this off for the gateway. | Not seen on screen | 2026-12-05 | F1600 |
| Automatic blocking of Google tags | Not stated | Off | Not stated | When switched off for all Google tags, no tags lacking consent mode support may be present. | Not seen on screen | 2026-12-05 | F1601 |
| Automatic collection for Form interactions | Google tag settings > Manage automatic event detection | On | Not stated | Enables automatic collection of form interaction events by the Google tag. | Not seen on screen | 2026-12-05 | F1602, F1603 |
| Automatic event types (Google tag) | Not stated | On | On | Sets whether automatic event types are collected; they are turned on by default. | Not seen on screen | 2026-12-05 | F1604 |
| Automatically mark data as consented | Not stated | Yes | Not stated | Selecting Yes confirms that all data sent to Google is post-consent. | Not seen on screen | 2026-12-05 | F1605 |
| CDN provider (gateway setup) | List of supported providers | Fastly | Not stated | Choose Fastly from the list when the CDN is not detected automatically. | Not seen on screen | 2026-12-05 | F1606 |
| Choose website domains (tag gateway) | Not stated | — | Not stated | Selects which website domains the gateway covers; untagged domains get the missing tag added automatically; closing without Done discards changes. | Not seen on screen | 2026-12-05 | F1607, F1608 |
| client_id cookie lifetime | Not stated | — | two years | Identifies a browser; setting the cookie to expire too quickly inflates user counts and lowers measurement quality. | Not seen on screen | 2026-12-05 | F1609, F1610 |
| Configuration settings variable | Google Tag Manager > Variable Configuration | — | Not stated | Lets a tag reuse configuration settings by picking the variable from a dropdown list. | Not seen on screen | 2026-12-05 | F1611, F1612 |
| Consent banner audience (global or specific countries) | Not stated | All users globally; Users in specific countries | Not stated | Chooses whether the consent banner shows to all users globally or only to users in specific countries. | Not seen on screen | 2026-12-05 | F1613 |
| Consent banner type | Not stated | Opt-in; Opt-out | Not stated | Chooses opt-in or opt-out for each region; the banner must be opt-in before publishing, and an opt-out banner must be changed. | Not seen on screen | 2026-12-05 | F1614–F1616 |
| Consent Overview feature | Not stated | On | Not stated | Turn on in Google Tag Manager to manage consent settings across the container. | Not seen on screen | 2026-12-05 | F1617 |
| Consent reprompting | Consent Studio general settings | — | Not stated | Professional feature in Consent Studio general settings. | Not seen on screen | 2026-12-05 | F1618 |
| Consent Settings tag configuration (Tag Manager) | Advanced > Consent Settings | — | Not stated | Gives tags without built-in consent checks those checks, through a tag configuration. | Not seen on screen | 2026-12-05 | F1619 |
| Cookie banner (Square Online) | Site Preferences | Included partner cookie banner | Not stated | Choose the included partner cookie banner under Site Preferences, then click Save. | Not seen on screen | 2026-12-05 | F1620 |
| Cookie banner style | Not stated | Opt In and Out | Not stated | The Opt In and Out banner blocks non-essential analytics cookies until the visitor accepts. | Not seen on screen | 2026-12-05 | F1621 |
| Cookie consent banner toggle (Ecwid) | Not stated | On | Not stated | Switching the toggle on makes the cookie consent banner active automatically. | Not seen on screen | 2026-12-05 | F1622 |
| Country-specific consent settings (Cookie Information) | Default settings | — | Not stated | Country-specific consent settings are configured under Default settings in the Cookie Information template. | Not seen on screen | 2026-12-05 | F1623 |
| Data sharing options for linked property | Not stated | Importing audiences | Not stated | Must be enabled for the linked property, covering audience import and campaign or cost data sharing. | Not seen on screen | 2026-12-05 | F1624 |
| Data transmission controls (Google tag settings) | Not stated | Transmit limited advertising data only; Prevent all consent diagnostics data transmission; Prevent diagnostics data transmission; Don’t transmit any advertising data | Not stated | Blocks diagnostics or advertising data until consent is granted; if you do not opt in, current collection stays unchanged. | Not seen on screen | 2026-12-05 | F1625–F1630 |
| Debug mode (test device) | Not stated | On | Not stated | Turn it on for the test device so purchase parameters can be checked in DebugView. | Not seen on screen | 2026-12-05 | F1631 |
| Default ad_storage consent state | Not stated | denied | denied | Setting the default ad_storage state to denied stops Google Ads using these cookies and IDs; consent defaults are denied unless configured otherwise. | Not seen on screen | 2026-12-05 | F1632, F1633 |
| Default consent settings by region or globally | Not stated | By region; Globally | Not stated | Default consent can be set per region or globally, with a second block covering all regions not listed. | Not seen on screen | 2026-12-05 | F1634, F1635 |
| Default consent state | Not stated | denied | denied | Default script sets ad_storage, ad_user_data, ad_personalization and analytics_storage to denied. Sets the default consent state for ad_storage, analytics_storage, ad_user_data and ad_personalization, before any tags use or update consent. Each consent parameter starts as denied in this setup, which Google recommends for compliance. Variants named in the sources: My Agile Privacy setup. | Not seen on screen | 2026-12-05 | F1636–F1642, F1865, F1866 |
| Default Google consent state (Concord GTM setup) | Not stated | Denied | Not stated | Recommended starting state for the default Google consent settings in the Concord Google Tag Manager setup. | Not seen on screen | 2026-12-05 | F1643 |
| Destination permissions | External Account Links section of container admin settings | — | Not stated | Lets you change destination permissions at any time. | Not seen on screen | 2026-12-05 | F1644 |
| Disable Analytics Cookies toggle (Opt In and Out style) | Not stated | On | Not stated | With the Opt In and Out cookie banner style, this toggle is always On. | Not seen on screen | 2026-12-05 | F1645 |
| Enable consent overview | Admin > Container Settings > Additional Settings | — | Not stated | Turns on the Consent Overview page for the Tag Manager container; bulk changes take effect only after publishing. | Not seen on screen | 2026-12-05 | F1646–F1648 |
| Enable Google Consent Mode (Mandatly CMP tag) | Not stated | On | Not stated | Must be on in the Mandatly CMP tag. | Not seen on screen | 2026-12-05 | F1649 |
| Enable Restricted Data Processing field (Tag Manager) | Google Ads Conversion and Remarketing tags | — | Not stated | Enables restricted data processing in the Google Ads Conversion and Remarketing tags. | Not seen on screen | 2026-12-05 | F1650 |
| Execute Google Tags Before Consent (Advanced Mode) | Not stated | On | Not stated | When on, Advanced Consent Mode lets default consent tags fire as soon as the website loads. | Not seen on screen | 2026-12-05 | F1651, F1652 |
| Fastly setup method | More ways to set up | Automated | Not stated | Selects automated setup for Fastly. | Not seen on screen | 2026-12-05 | F1653 |
| First-party consent cookies | Consent Studio general settings | — | Not stated | Professional feature in Consent Studio general settings. | Not seen on screen | 2026-12-05 | F1618 |
| Gateway setup method | Not stated | Automated | Automated | Sets up the gateway through your CDN automatically; scanning your site detects the CDN. | Not seen on screen | 2026-12-05 | F1654–F1656 |
| Google Analytics integration (Google & YouTube app) | Google & YouTube app settings | — | Not stated | Disconnecting it stops all Google Analytics data from the app, including purchase events. | Not seen on screen | 2026-12-05 | F1657 |
| Google Analytics Measurement ID box (Blogger) | Basic settings | — | Not stated | Enter the Google tag ID for a G- tag in this box. | Not seen on screen | 2026-12-05 | F1658 |
| Google Consent Mode (GCM) button | Top left of the Google Tag Manager page | On | Not stated | Turn on this button to manage Consent Mode from the page. | Not seen on screen | 2026-12-05 | F1659 |
| Google Consent Mode (per region) | Not stated | On | Not stated | Must be turned on in each region where consent mode is used; when enabled, all data sent to Google carries consent information. | Not seen on screen | 2026-12-05 | F1660, F1661 |
| Google Consent Mode defaults (cookie banner) | Not stated | Off | Not stated | Sites in the EU and EEA are recommended to leave these defaults off; defaults can be set through the cookie banner. | Not seen on screen | 2026-12-05 | F1662, F1663 |
| Google Consent Mode toggle | Commanders Act workspace | On | Not stated | Must be switched on in the Secure Privacy Legacy portal for Google consent mode to work. Variants named in the sources: Commanders Act. | Not seen on screen | 2026-12-05 | F1664, F1665 |
| Google settings and destinations (Tag Manager Settings) | Tag Manager Overview page > Settings | — | Not stated | Configures Google-related settings and destinations in one place. | Not seen on screen | 2026-12-05 | F1666 |
| Google signals | Not stated | On | Not stated | Google Signals must be enabled in Google Analytics for audiences to populate correctly in Google Ads. Variants named in the sources: Google Analytics. | Not seen on screen | 2026-12-05 | F1667–F1670 |
| Google signals data collection | Admin > Data collection > Google signals data collection section | — | Not stated | Turns on Google signals data collection in Google Analytics. | Not seen on screen | 2026-12-05 | F1671 |
| Google tag gateway | Google tag section > Manage > Admin | On; Off | Not stated | Enabled for all tag deployments made by following the Webflow steps; republish the site after setting the tag ID. Variants named in the sources: Webflow. | Not seen on screen | 2026-12-05 | F1672–F1677 |
| Google tag gateway Admin setting | Google Tag Manager > Admin | — | Not stated | Shows a green Active label when the Google tag gateway is working. | Not seen on screen | 2026-12-05 | F1678 |
| Google tag gateway settings | Data manager > Manage under Google tag > Admin | — | Not stated | Holds the gateway settings for the Google tag, reached from Google Ads. | Not seen on screen | 2026-12-05 | F1679 |
| Google tag ID | Seo and settings > Google Tools | — | Not stated | Enter the Google tag ID here; no further action is needed to enable the gateway once it is set. Variants named in the sources: Duda. | Not seen on screen | 2026-12-05 | F1680–F1682 |
| Google Tag Manager access (Akamai sign-in) | Akamai sign-in pop-up | Deny; Authorize | Not stated | Sets the access choice in the Akamai sign-in pop-up; you must choose Authorize. | Not seen on screen | 2026-12-05 | F1683 |
| Google tag settings | Tools menu > Data manager | — | Not stated | Holds the Google tag settings and destinations, reached from Data manager. | Not seen on screen | 2026-12-05 | F1684–F1686 |
| Google Tag: Event Settings variable | Google Tag Manager > Variable Configuration | — | Not stated | Creates an event settings variable that several Google tags and GA4 Event tags can reuse. | Not seen on screen | 2026-12-05 | F1687, F1688 |
| Ignore duplicate on-page configuration instances | Admin tab > Manage Google tag section | On | On | Ignores duplicate on-page configuration when two Google tags are combined; it turns on automatically in that case. | Not seen on screen | 2026-12-05 | F1689, F1690 |
| Ignore referrer (tag field ignore_referrer) | Not stated | true; false | false | Setting it to true stops Analytics from showing the referrer as a traffic source. | Not seen on screen | 2026-12-05 | F1691 |
| Implementation type field | Not stated | My Agile Privacy | Not stated | For setups without Google Tag Manager, choose My Agile Privacy here. | Not seen on screen | 2026-12-05 | F1692 |
| Import app and web metrics and Google Analytics audiences | Linking Google Analytics | On | Not stated | Turning on the toggle imports app and web metrics and Google Analytics audiences; this is recommended. | Not seen on screen | 2026-12-05 | F1693 |
| Import app and web metrics toggle | Not stated | On | Not stated | Turning it on imports site metrics from app and web into Google Ads. | Not seen on screen | 2026-12-05 | F1694 |
| In-Page Default consent state | Not stated | Denied | Not stated | Set to denied on a banner you maintain so that conversion tracking and remarketing keep working. | Not seen on screen | 2026-12-05 | F1695 |
| In-Page Update consent state | Not stated | Granted | Not stated | Set to granted on a banner you maintain so that conversion tracking and remarketing keep working after consent. | Not seen on screen | 2026-12-05 | F1695 |
| Key event marking (Events section) | Google Analytics Events section | — | Not stated | Events selected in the Events section are marked as key events there. | Not seen on screen | 2026-12-05 | F1696 |
| language parameter | Not stated | — | navigator.language | Sets the language sent with events; other event settings parameters start undefined. Variants named in the sources: event settings. | Not seen on screen | 2026-12-05 | F1697, F1698 |
| Legal basis for TCF purposes (Google) | Not stated | legitimate interest; consent | legitimate interest | Sets whether Google relies on legitimate interest or consent for TCF purposes 2, 5, 6, 7, 9 and 10, unless the CMP restricts it. | Not seen on screen | 2026-12-05 | F1699 |
| Manage Data Transmission (Tag Manager) | Not stated | Transmit limited advertising data only; Prevent transmission of behavioral analytics data; Prevent transmission of advertising data | Not stated | Applies only to directly connected Google destinations; the options control what is sent when consent is denied. | Not seen on screen | 2026-12-05 | F1625, F1700–F1703 |
| Manage default consent settings | Not stated | No | Not stated | The consent mode override works only when this is set to No. | Not seen on screen | 2026-12-05 | F1704 |
| Measurement option (click trackers) | Not stated | Third-party click trackers; Google Analytics 4; Third-party app analytics | Not stated | Third-party click trackers can supplement Google Analytics 4 and third-party app analytics. | Not seen on screen | 2026-12-05 | F1705 |
| On-page Default consent (Tag Assistant) | Tag Assistant > Consent tab | Denied | Not stated | Should be set to denied before the banner interaction. | Not seen on screen | 2026-12-05 | F1706 |
| Optimize sharing | Data manager > Google Analytics (GA4) & Firebase > Details | On; Off | Not stated | Turned on at a manager account, it applies to all managed accounts; each added account keeps its own setting, and turning it off needs admin access. | Not seen on screen | 2026-12-05 | F1707–F1713 |
| Overridden consent setting row (Cookie Information) | Not stated | — | Denied | Create one row per overridden setting with default denied, entering comma-separated ISO country codes in the Region box. | Not seen on screen | 2026-12-05 | F1714 |
| Provide new customer data (GTM tag) | Google Tag Manager new customer conversion tag | — | Not stated | Tick the Provide new customer data check box to send new customer data with the tag. | Not seen on screen | 2026-12-05 | F1715 |
| Send page view (tag field send_page_view) | Configuration settings | true; false | true | Setting it to false stops adding visitors to remarketing lists on initial page load; enhanced measurement still sends page_view events. Not recommended. | Not seen on screen | 2026-12-05 | F1716–F1719 |
| Support gtag('config') initialization checkbox | Not stated | Checked; Unchecked | Not stated | Checked makes a legacy /gtag/js Initialization trigger wait for an in-page gtag('config') command; unchecked fires on load. | Not seen on screen | 2026-12-05 | F1720–F1729 |
| Tag coverage summary filter | Not stated | Show all; Included; Suggestions; Added by you; Ignored | Not stated | Filters the URLs shown in the tag coverage summary by their status. | Not seen on screen | 2026-12-05 | F1730 |
| Tag coverage URL upload method | Not stated | Overwrite; Merge | Not stated | Overwrite replaces every URL in the coverage summary with the uploaded CSV; Merge adds new URLs and updates existing ones. | Not seen on screen | 2026-12-05 | F1731, F1732 |
| Tag Diagnostics domain alerts | Google tag settings > Your Google tag > Tag quality | — | Not stated | Chooses which domains send alerts; irrelevant domains can be stopped and re-enabled later. | Not seen on screen | 2026-12-05 | F1733, F1734 |
| Tag gateway | Not stated | On | Not stated | Switches the tag gateway on or off; enabling it changes tag firing, so Consent Mode may need adopting. | Not seen on screen | 2026-12-05 | F1735, F1736 |
| Tag ID type (TAG_ID) | Google Tag Manager Admin page > Container IDs section | GTM- ID; Ads-specific measurement ID (AW-) | GTM- ID | Sets whether the tag uses a GTM ID or an Ads-specific measurement ID generated from container settings. | Not seen on screen | 2026-12-05 | F1737, F1738 |
| Tag Manager container settings | Settings tab | — | Not stated | Tag Manager container settings are managed in one place on the new Settings tab. | Not seen on screen | 2026-12-05 | F1739 |
| Tag trigger (click tracking) | Not stated | Click; Page load | Not stated | Choose Click rather than Page load when setting up the tag for click tracking. | Not seen on screen | 2026-12-05 | F1740 |
| Untagged domains | Not stated | Untagged domains | Not stated | Choosing untagged domains makes the gateway add the missing Google tag automatically. Variants named in the sources: tag gateway; gateway. | Not seen on screen | 2026-12-05 | F1741, F1742 |
| User-provided data collection (Google tag) | Tag settings | Automatic collection; Manual method | Not stated | Configures the Google tag to include user-provided data, by automatic or manual collection. | Not seen on screen | 2026-12-05 | F1743, F1744 |
| User-provided data source (Google tag) | Not stated | CSS selectors; JavaScript variables | Not stated | Lets the tag collect user-provided data from CSS selectors or JavaScript variables on the page. | Not seen on screen | 2026-12-05 | F1745 |

### Tools: Reporting, experiments and planners

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad variation campaigns | Not stated | All campaigns; One specific campaign | Not stated | Applies the ad variation to all campaigns or to one specific campaign. | Not seen on screen | 2026-12-05 | F1746 |
| Ad variation target ad type | Not stated | Responsive search ads | Not stated | Sets the ad type the variation targets. | Not seen on screen | 2026-12-05 | F1747 |
| Apply experiment changes | Recommendations page | Apply as an experiment | Not stated | Lets you apply a finished experiment, which adds Broad Match versions of its keywords, or apply changes automatically if results are favorable. | Not seen on screen | 2026-12-05 | F1748–F1750 |
| Apply treatment changes if treatment wins | Not stated | On | On | Applies treatment changes to the original asset group when the treatment wins. | Not seen on screen | 2026-12-05 | F1751 |
| Asset coverage table date range | Asset coverage table | — | Not stated | Change the date range to view metrics for a specific period. | Not seen on screen | 2026-12-05 | F1752 |
| Asset report filters | Not stated | enabled state; asset type; performance | Not stated | Filters the asset report by enabled state, asset type and performance. | Not seen on screen | 2026-12-05 | F1753 |
| Auto-apply | Not stated | On; Off | Enabled | When on, applies treatment changes to the campaign if the treatment wins; when off, the treatment arm is paused. Variants named in the sources: experiment; experiments. | Not seen on screen | 2026-12-05 | F1754–F1756 |
| Brand Lift campaign types | Not stated | Video; Audio; Demand Gen | Not stated | A study needs a Video, audio or Demand Gen campaign; including both video and audio lets you add either type later. | Not seen on screen | 2026-12-05 | F1757, F1758 |
| Brand Lift metric answer selection | Not stated | Single-select; Multi-select | Multiple selections | Sets whether a metric takes one answer or several; Purchase intent is single-select and Custom metric can be single or multi-select. | Not seen on screen | 2026-12-05 | F1759 |
| Broad Match keywords (Search) | Experiments page > plus button > Campaign features and settings | — | Not stated | On makes a Search campaign use broad match keywords. One cited page says it uses only broad match keywords; another says only searches identical to a keyword are affected and that new keywords use broad match. The pages differ, so check the card on your screen. Needs conversion-based Smart Bidding. | Not seen on screen | 2026-12-05 | F1750, F1760 |
| Campaign subtype (feed-only test) | Not stated | Assets for retail campaigns | Not stated | Sets the subtype to choose for the feed-only test. | Not seen on screen | 2026-12-05 | F1761 |
| Category (Discover YouTube) | Not stated | All categories; 14 core macro categories | Not stated | Filters Discover YouTube trends by category. | Not seen on screen | 2026-12-05 | F1762 |
| Compare (comparison period) | Not stated | Previous period; Previous year; Custom date range | Previous period | When Compare is on, sets the period that current data is compared against. | Not seen on screen | 2026-12-05 | F1763 |
| Compare toggle (date range selector) | Date range selector | — | Not stated | Compares two chosen date ranges in a report. | Not seen on screen | 2026-12-05 | F1764 |
| Conversion Lift focus metric | Not stated | Conversion value; Conversions | Not stated | Conversion value reports incremental conversion value and iROAS; conversions reports incremental conversions and iCPA. | Not seen on screen | 2026-12-05 | F1765, F1766 |
| Conversion Lift study type (Based on Geo) | Lift measurement | Conversion Lift | Not stated | Selects a geo-based Conversion Lift study in Lift measurement, after choosing the plus button. | Not seen on screen | 2026-12-05 | F1767 |
| Conversions dropdown | Not stated | Conversions; Results | Not stated | Switches the reporting dropdown between conversions and results. | Not seen on screen | 2026-12-05 | F1768 |
| Data format (custom column) | Not stated | Number; Text; True/False; Date | Number | Sets how custom column values display; the default Number shows 2 decimal places, and Text, True/False and Date columns cannot go in a chart. | Not seen on screen | 2026-12-05 | F1769, F1770 |
| Date range | Not stated | — | Last 30 days | Audience data is refreshed weekly and looks back over the last 30 days unless another range is selected. Variants named in the sources: text mode; Discover YouTube; audience data. | Not seen on screen | 2026-12-05 | F1762, F1771, F1772 |
| Demographics report view | Demographics module drop-down | Campaign view; Ad Group view; Account view | Not stated | Chooses the reporting level shown in the Demographics module. | Not seen on screen | 2026-12-05 | F1773 |
| Demographics view | Not stated | Campaign view; Ad Group view | Not stated | Filters the demographics report to campaign view or ad group view using the view drop-down menu. | Not seen on screen | 2026-12-05 | F1774 |
| Download options (More options menu) | Download menu > More options | Add segments; Compress file sizes; Include extra data | Not stated | Adds segments, compresses file sizes, or includes extra data in a downloaded report. | Not seen on screen | 2026-12-05 | F1775 |
| End experiment early | Not stated | End now | Not stated | Ends an experiment before its scheduled finish. | Not seen on screen | 2026-12-05 | F1776 |
| Experiment confidence level (Demand Gen A/B) | Not stated | 70%; 80%; 95% | 70% | Lower levels give faster but directional results; higher levels give more certainty. | Not seen on screen | 2026-12-17 | F1777, F1778 |
| Experiment end date (Google Ads API) | Google Ads API: Experiment.end_date | — | ends on the campaign's end date (API default) | If set, the experiment ends at the end of the specified date in the customer's time zone. | Not seen on screen | 2026-12-18 | F2133 |
| Experiment start date (Google Ads API) | Google Ads API: Experiment.start_date | — | starts now or on the campaign's start date, whichever is later (API default) | If set, the experiment starts at the beginning of the specified date in the customer's time zone. | Not seen on screen | 2026-12-18 | F2132 |
| Experiment sync | Not stated | On; Off | On | Keeps the trial matched to the base campaign; when off, later base campaign changes must be applied to the trial manually. | Not seen on screen | 2026-12-05 | F1779–F1783 |
| Experiment type | Not stated | Campaign features and settings; Assets; Campaign types; Custom | Not stated | Lists the experiment types on the Experiments page. | Not seen on screen | 2026-12-05 | F1784 |
| Format (Audience retention card) | Videos Analytics > Audience retention card | Shorts | Not stated | Choosing Shorts shows per-second watch time for Shorts. | Not seen on screen | 2026-12-05 | F1785 |
| Format dropdown | Not stated | Ads using product data; Ads using video; All ads | Not stated | Chooses which ad formats the report covers. | Not seen on screen | 2026-12-05 | F1786 |
| Free clicks (report dimension) | Report editor > Predefined reports (dimensions) > Other | — | Not stated | Free clicks data is selected under Other in the predefined report dimensions. | Not seen on screen | 2026-12-05 | F1787 |
| Geographic breakdown of cross-media reports | Not stated | States; Regions; Sub-locations | Not stated | Breaks reports down to states, regions or sub-locations in selected countries; the choices vary by country. | Not seen on screen | 2026-12-05 | F1788 |
| Insights date range | Insights page, top-right dropdown | Last 7 days; Last 28 days | Not stated | Switches the Insights page between the last 7 days and the last 28 days. | Not seen on screen | 2026-12-05 | F1789 |
| Item dimension placement (report editor) | Item Attributes dropdown | Row; X-Axis; Series; Segment | Not stated | Places item dimensions such as Item code or Item brand into the chosen report area. | Not seen on screen | 2026-12-05 | F1790 |
| Keyword column (search terms report) | Not stated | On | hidden | The Keyword column is hidden in the search terms report and must be turned on to show. | Not seen on screen | 2026-12-05 | F1791 |
| Keyword, Ad Group or Campaign columns (paid and organic report) | Not stated | Keyword; Ad Group; Campaign | Hidden | These columns are hidden by default and can be added to the paid and organic report. | Not seen on screen | 2026-12-05 | F1792 |
| Lift Studies view in Experiments | Campaigns > Experiments | Lift Studies | Not stated | Shows incremental conversions and Relative Lift for all biddable conversions in table view. | Not seen on screen | 2026-12-05 | F1793 |
| Model comparison | Goals menu > Attribution > Model comparison | — | Not stated | Lets you compare attribution models. | Not seen on screen | 2026-12-05 | F1794 |
| Model comparison lookback | Not stated | Default lookback | Not stated | The Default lookback option sets each conversion's lookback to its conversion window in the Model comparison report. | Not seen on screen | 2026-12-05 | F1795 |
| Paused by system reason filter | Google Ads Editor | Low activity | Not stated | Filters for campaigns paused by system reason, so those paused for low activity can be found. | Not seen on screen | 2026-12-05 | F1796 |
| Performance Max placement column (placement report) | Placement report | — | Shown | The Performance Max placement column is shown by default in the placement report. | Not seen on screen | 2026-12-05 | F1797 |
| Performance overview duration | Drop-down on the left of the performance overview | — | Not stated | Sets the duration shown in the performance overview. | Not seen on screen | 2026-12-05 | F1798 |
| Performance summary report type | Performance summary drop-down | App network performance; App campaign performance | Not stated | Chooses which app report appears in the Performance summary. | Not seen on screen | 2026-12-05 | F1799 |
| Reach Planner plan visibility | Not stated | — | Visible only to its creator | Reach Planner plans are private to their creator within a Customer ID, including plans created in a manager account, by default. | Not seen on screen | 2026-12-05 | F1800, F1801 |
| Reach Planner sharing access | Edit Sharing settings > Share in Reach Planner | View-only access | Not stated | Sets view-only sharing for a Reach Planner media plan. | Not seen on screen | 2026-12-05 | F1802 |
| Report email frequency and file format | Not stated | CSV; XML | Not stated | Sets how often a scheduled report email is sent and the file format. | Not seen on screen | 2026-12-05 | F1803 |
| Save as experiment | Campaign Settings > Bidding > Change bid strategy | Save as experiment | Not stated | Instead of applying a bid change immediately, tests the new settings against the original campaign as an experiment. Variants named in the sources: bid strategy change. | Not seen on screen | 2026-12-05 | F1804–F1808 |
| Saved reports view | Not stated | All saved reports; Only the reports you created | Not stated | Chooses whether the saved reports list shows all reports or only reports you created. | Not seen on screen | 2026-12-05 | F1809 |
| Scheduled report format | Not stated | CSV; PDF | Not stated | Sets the file format of a scheduled report. | Not seen on screen | 2026-12-05 | F1810 |
| Scheduled report frequency | Not stated | daily; weekly | Not stated | Sets how often a scheduled report is sent. | Not seen on screen | 2026-12-05 | F1810 |
| Search lift study | Create your lift study page | Search lift | Not stated | Ticking Search lift on the Create your lift study page sets up a Search Lift study. | Not seen on screen | 2026-12-05 | F1811 |
| Search terms report dropdown | Not stated | Search terms and landing pages for Performance Max | Not stated | Shows Performance Max segmentation of search terms and landing pages. | Not seen on screen | 2026-12-05 | F1812 |
| Search terms report view | Not stated | Landing page view | Landing page view | Sets the search terms report to open in landing page view. | Not seen on screen | 2026-12-05 | F1813 |
| Show Everywhere toggle | Not stated | On | Not stated | Displays secondary metrics on both the forecast graph and the forecast table. | Not seen on screen | 2026-12-05 | F1814 |
| Study strength (Brand Lift) | Study settings | Standard; Lift; Enhanced lift | Not stated | Sets how strong the Brand Lift study is, chosen under study settings. | Not seen on screen | 2026-12-05 | F1815 |
| Success metric (A/B test) | Not stated | Cost per conversion; Conversion rate | Not stated | Choosing either metric requires conversion tracking in the ad group. | Not seen on screen | 2026-12-05 | F1816 |
| Switch to previous Insights Finder | Top navigation bar | Switch to previous Insights Finder | Not stated | During the transition period, switches to the legacy interface. | Not seen on screen | 2026-12-05 | F1817 |
| Trend ranking | Not stated | Relevance | Relevance | Ranks trends by a balance of view volume, growth speed and recency. | Not seen on screen | 2026-12-05 | F1818 |
| Update your original campaign (experiment apply) | Not stated | Update your original campaign | Not stated | Applying an experiment with this choice changes the original campaign itself to AI Max. | Not seen on screen | 2026-12-05 | F1819 |
| View asset details (ad-level asset report) | Ads menu > View asset details on the ad | — | Not stated | Opens the ad-level asset report for an ad in a campaign. | Not seen on screen | 2026-12-05 | F1820 |
| Web to app first conv. column | Modify columns | — | Unchecked | Report column that must be added through Modify columns. | Not seen on screen | 2026-12-05 | F1821 |

### Tools: Audiences and data

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad personalization (tag field ad_personalization) | Not stated | denied; Granted; Denied | Unset | Granted sets the desired consent status to grant; Denied sets it to deny and empties the CPS list. Variants named in the sources: consent. | Not seen on screen | 2026-12-05 | F1589, F1822–F1826 |
| Advertising features for opted-out users | Display Features guide | — | Not stated | Advertising features such as remarketing can be disabled for opted-out users, and the Google Ads or Floodlight tag can be made inactive for them. | Not seen on screen | 2026-12-05 | F1828, F1829 |
| App data collection | App analytics card > Details > 3-dot icon > Edit source | Specific attributes; Standard data | Not stated | Sets the app data used for remarketing; specific attributes tailor ads to user activity, while standard data collects general website visit data. | Not seen on screen | 2026-12-05 | F1830–F1833 |
| Audience data source options | Tools icon > Data manager | — | Not stated | Audience data source options are managed on the Data manager page. | Not seen on screen | 2026-12-05 | F1834 |
| Audience list for lifecycle goal | Edit goal box | — | Not stated | Search for an uploaded audience list by name and select it; up to 100 lists can be selected. | Not seen on screen | 2026-12-05 | F1835, F1836 |
| Audience manager opening page | Audience manager | — | Your data segments | Sets the page Audience manager opens on. | Audience manager page opened; its five tabs were listed, choices not read | 2026-12-05 | F1837 |
| Audience template (website visitors) | Not stated | Visitors of a web page | Visitors of a web page | Visitors of a web page is the most common template and the default for website visitor audience lists. | Not seen on screen | 2026-12-05 | F1838 |
| Built-In Consent Checks | Not stated | ad_storage; analytics_storage | Not stated | Lists the consent checks built into the tag; ad_storage and analytics_storage should appear here. | Not seen on screen | 2026-12-05 | F1839 |
| Business type | Data feeds | Other (custom option) | Not stated | The business type chosen sets the tagging parameters; Other (custom option) is used when your type is not listed. Variants named in the sources: Google Ads tag; dynamic remarketing setup; app data collection. | Not seen on screen | 2026-12-05 | F1840–F1844 |
| Combined segments mode | Not stated | Observation mode; Targeting mode | Not stated | Observation mode reports on added criteria without limiting viewers; Targeting mode narrows reach and allows bid adjustments. | Not seen on screen | 2026-12-05 | F1845–F1847 |
| Consent mode | Complianz wizard > Statistics – Configuration | — | Not stated | Consent mode for a Duda site is enabled from the Duda dashboard by following the listed steps. Variants named in the sources: banner settings; Complianz; one.com cookie banner; consent banner; Duda site. | Not seen on screen | 2026-12-05 | F1848–F1853 |
| Consent mode default values by region (Sourcepoint template) | Sourcepoint Google Tag Manager template | — | Not stated | Region-specific consent defaults take a list of ISO 3166-2 region codes in the regions field. | Not seen on screen | 2026-12-05 | F1854, F1855 |
| Consent signal method | Not stated | Google consent mode; IAB Transparency & Consent Framework | Not stated | Chooses how websites and apps send consent signals to Google. | Not seen on screen | 2026-12-05 | F1856 |
| Customer Match upload option | Not stated | Add members; Replace members; Remove members | Not stated | Add members appends new records, Replace members overwrites the list with a new file, and Remove members deletes the listed customers. | Not seen on screen | 2026-12-05 | F1857–F1860 |
| Customer type label for a customer list | Audience Manager | Purchasers | Not stated | Labels a customer list as purchasers when Customer type is selected from the dropdown in Audience Manager. | Not seen on screen | 2026-12-05 | F1861 |
| Data manager connection audience segments and conversion actions | Tools > Data manager | — | Not stated | Adds an audience segment or conversion action to an existing Data manager connection. | Menu entry Tools > Data manager seen | 2026-12-05 | F1862 |
| Data source (Data manager) | Not stated | Google Analytics; Firebase | Not stated | Chooses the data source when connecting a product in Data manager. | Not seen on screen | 2026-12-05 | F1863 |
| Data source for GA audiences | Not stated | Google Analytics (GA4) and Firebase | Not stated | Sets the data source used when connecting Google Analytics audiences. | Not seen on screen | 2026-12-05 | F1864 |
| Default Firebase segments | Not stated | All users; Purchasers | Not stated | Appear in Google Ads only when the account is linked to a Firebase project. | Not seen on screen | 2026-12-05 | F1867–F1869 |
| Default personal data settings | Data Manager | — | Not stated | Chooses defaults for personal data received through the website tag and personal data uploaded to Google. | Not seen on screen | 2026-12-05 | F1870 |
| Disable interest-based ads (YouTube) | YouTube Studio > Settings > Channel > Advanced Settings | — | Not stated | Checkbox in YouTube Studio Advanced Settings that disables interest-based ads. | Not seen on screen | 2026-12-05 | F1871 |
| Enable Personalized Advertising | Not stated | On; Off | On | If turned off, Firebase or Analytics lists cannot be used for remarketing in App or Web campaigns. Variants named in the sources: Analytics link. | Not seen on screen | 2026-12-05 | F1872–F1874 |
| Exclude all California users (personalized advertising) | Audience Manager section | — | Not stated | Excludes all users from California from personalized advertising data collection. | Not seen on screen | 2026-12-05 | F1875, F1876 |
| Framework (Secure Privacy portal) | Secure Privacy portal | GCM + IAB TCF 2.2 | Not stated | Selects the framework for a domain in the Secure Privacy portal. | Not seen on screen | 2026-12-05 | F1877 |
| Google consent mode default values by region (Illow) | Illow tag settings | — | Not stated | Consent defaults are configured under the Google consent mode default values by region section. | Not seen on screen | 2026-12-05 | F1878 |
| Import Google Analytics audiences toggle | Not stated | On | Not stated | Switch on for a property that is not enabled, then save changes. | Not seen on screen | 2026-12-05 | F1879 |
| Lead form audience membership duration | Not stated | — | 30 days | Sets how long people stay in a lead form audience; the maximum is 540 days, and it should be close to the sales cycle. | Not seen on screen | 2026-12-05 | F1880, F1881 |
| List members drop-down (Upload Mobile Device IDs) | Audience manager | Upload Mobile Device IDs | Not stated | Lets you upload device IDs to a new audience list. | Not seen on screen | 2026-12-05 | F1882, F1883 |
| Main audience data source | Tools icon > Data manager | — | Not stated | Sets the main audience data source; its options are found in Data manager. | Not seen on screen | 2026-12-05 | F1884 |
| Personal data defaults (website tag) | Data manager | — | Not stated | Sets default settings for personal data Google receives through the website tag. | Not seen on screen | 2026-12-05 | F1885, F1886 |
| Personalized ads (YouTube account settings) | YouTube account settings | On | Not stated | Must be on for YouTube-interaction audiences to work. | Not seen on screen | 2026-12-05 | F1887 |
| Personalized advertising data collection | Not stated | On; Off | Google tag sets first-party cookies | Lets you turn off personalized advertising data collection for users who do not want personalized ads, or for compliance reasons; the Google tag sets first-party cookies by default. | Not seen on screen | 2026-12-05 | F1875, F1888–F1890 |
| Publish GA audiences to Google Ads | Not stated | On | Not stated | Publishes Google Analytics audiences to the linked Google Ads account; the audience import setting can be changed in Google Analytics. | Not seen on screen | 2026-12-05 | F1891, F1892 |
| Refine action parameter | Not stated | URL; referrer URL; event snippet parameter; Google Merchant Center attribute | Not stated | Chooses the parameter a rule matches; the Merchant Center attribute works only for dynamic remarketing. | Not seen on screen | 2026-12-05 | F1893, F1894 |
| Restricted data processing | Data manager > Consent settings > Website data | true; false | false | Setting it to true makes Google limit how it uses certain data; it can also be set per user in the global site tag. | Not seen on screen | 2026-12-05 | F1895–F1898 |
| Restricted data processing checkbox | Tools menu | — | Not stated | Applies restricted data processing to all users in applicable U.S. states; enabling it stops California users being added to data segments. Variants named in the sources: Data manager; remarketing tag. | Not seen on screen | 2026-12-05 | F1899–F1902 |
| Second condition (rule) | Not stated | contains; equals; starts with | Not stated | Sets how the rule compares the chosen parameter, such as Page URL equals a given page. | Not seen on screen | 2026-12-05 | F1894, F1903 |
| Tag data collection type | Shared library > Audience manager | Segments of visitors and app users; Dynamic remarketing with specific attributes or parameters | Not stated | Chooses whether the tag collects data for segments of visitors and app users or for dynamic remarketing. | Not seen on screen | 2026-12-05 | F1904, F1905 |
| Use case (Google Drive Customer Match) | Not stated | Audiences | Not stated | Sets the use case to Audiences for a Google Drive Customer Match audience; you accept the customer data policy. | Not seen on screen | 2026-12-05 | F1906 |

### Tools: Merchant Center and feeds

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Disable delivery after cutoff | Not stated | Off | Off | When off, delivery options stay visible after the cutoff. | Not seen on screen | 2026-12-05 | F1907 |
| Dynamic ad feed (Data feeds) | Data feeds | Dynamic ad feed | Not stated | Creates a dynamic ad feed by choosing your business type; feed items are used in ads only once approved. | Not seen on screen | 2026-12-05 | F1908–F1911 |
| Feed template (Ad customizer data; Page feed) | Not stated | Ad customizer data; Page feed | Not stated | Lets you download a template CSV file for the feed. | Not seen on screen | 2026-12-05 | F1912 |
| Free local listings (add-on) | Settings > Add-ons > Your add-ons tab | — | Not stated | Activated by selecting its card in the Your add-ons tab. | Not seen on screen | 2026-12-05 | F1913, F1914 |
| Google Ads link in Hotel Center (properties) | Not stated | All properties; Only some properties; No properties (unlink) | All properties | Sets which Hotel Center properties stay linked to a Google Ads account; a manager account link is needed only to enable audience use in rate rules. | Not seen on screen | 2026-12-05 | F1915–F1917 |
| History panel view | Not stated | By job; By day | Not stated | By job shows the last 7 uploaded jobs; By day shows trends for the last 7 days. | Not seen on screen | 2026-12-05 | F1918, F1919 |
| In-store offer option (vehicle feed) | Not stated | Option 1; Option 2 | Not stated | Chooses how the store code is given for in-store offers; option 1 also sets the fulfillment attribute to in_store. | Not seen on screen | 2026-12-05 | F1920–F1922 |
| Local inventory ads (add-on) | Settings > Add-ons > Your add-ons tab | — | Not stated | Activated by selecting its card in the Your add-ons tab. | Not seen on screen | 2026-12-05 | F1913, F1914 |
| Merchant Center link (Data manager) | Data manager > Details under Google Merchant Center | — | Not stated | Lets you unlink a Merchant Center account from Google Ads; the Apps and services page also offers Remove access. | Not seen on screen | 2026-12-05 | F1923, F1924 |
| Merchant Center link option | Not stated | Link to Merchant Center only | Not stated | Links the Google Ads account to Merchant Center without linking Business Manager. | Not seen on screen | 2026-12-05 | F1925 |
| Minimum order value surface | Not stated | online; local; online_local | online plus local | Sets where the minimum order value applies. | Not seen on screen | 2026-12-05 | F1926 |
| Pickup SLA | Not stated | multi-week | Not stated | Setting Pickup SLA to multi-week shows a fixed Store pick-up annotation on the ad. | Not seen on screen | 2026-12-05 | F1927 |
| Product sync (Google & YouTube app) | Not stated | Off | Not stated | Turning it off during onboarding keeps measurement from breaking when third-party product sync is in use. | Not seen on screen | 2026-12-05 | F1928, F1929 |
| Regional feed labels (Merchant Center) | Merchant Center | — | Not stated | Creates feed labels for specific regions to run separate regionally targeted Demand Gen campaigns. | Not seen on screen | 2026-12-05 | F1930 |
| Restocking fee | Not stated | Flat; Percentage | 0 | Submit only one restocking fee type, flat or percentage. | Not seen on screen | 2026-12-05 | F1931 |
| Return window type | Not stated | FINITE_RETURN_WINDOW; NO_RETURNS; LIFETIME | FINITE_RETURN_WINDOW | Sets the type of return window offered. | Not seen on screen | 2026-12-05 | F1932 |
| Site-wide adult-audience settings | Business details tab of Merchant Center | — | Not stated | Site-wide adult-audience settings are kept in the Business details tab of Merchant Center. | Not seen on screen | 2026-12-05 | F1933 |
| Store data source (Point of sale) | Data sources in Merchant Center settings > Point of sale sources | — | Not stated | Lets you add store data under Point of sale sources so store data can be submitted. | Not seen on screen | 2026-12-05 | F1934 |
| Transit time type (carrier shipping) | Not stated | Fixed transit time; Carrier transit time | Not stated | For carrier shipping, choose either a fixed transit time or a carrier transit time. | Not seen on screen | 2026-12-05 | F1935 |
| Vehicle ads add-on | Merchant Center | On | Not stated | Lets merchants in Australia, Canada, Japan and the United States turn the add-on on directly in Merchant Center. Variants named in the sources: Merchant Center. | Not seen on screen | 2026-12-05 | F1936–F1939 |
| vehicle_fulfillment option (Merchant Center) | Not stated | in_store; online | Not stated | Sets whether a vehicle offer is in-store or online; the in_store option needs one or more store code values. | Not seen on screen | 2026-12-05 | F1940–F1943 |
| Warranty duration unit (Vehicle Ads) | Not stated | month | month | Sets the unit for the warranty period; it defaults to month if unspecified. | Not seen on screen | 2026-12-05 | F1944 |

### Tools: Shared library and automation

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Brand category (Product or Service) | Category section | Product or Service | Not stated | A brand that is both a company and a product or service is categorized by selecting Product or Service. | Not seen on screen | 2026-12-05 | F1945 |
| Brand lists (Shared library) | Tools > Shared library | — | Not stated | Opens brand lists, where you create or choose the brand lists used for brand settings. | Not seen on screen | 2026-12-05 | F1946 |
| Creator list name and description | +Create new list | — | Not stated | Sets the name and description of a new creator list. | Not seen on screen | 2026-12-05 | F1947 |
| Customizer data upload preview | Not stated | Preview | Not stated | Shows how ads will change before the customizer data is saved. | Not seen on screen | 2026-12-05 | F1948 |
| Manage creator lists table rows | Manage creator lists table | — | 3 lists | Rows can be adjusted to show more lists. | Not seen on screen | 2026-12-05 | F1949 |
| Manager-level bulk upload type | Not stated | Accounts only; Campaigns | Not stated | Choose Accounts only when the spreadsheet creates new accounts; otherwise choose Campaigns. | Not seen on screen | 2026-12-05 | F1950 |
| Negative keyword lists (manager Shared library) | Shared library > Exclusion lists | — | Added to the Shared library of all client accounts | Lists made in a manager account are added to the Shared library of all client accounts by default. | Exclusion lists page opened; its two tabs were listed, choices not read | 2026-12-05 | F1951, F1952 |
| Script creation option | Tools section menu > Bulk actions drop-down | Start from a template; Customize | Not stated | Creates a Google Ads script from a template or as a new script to customize; scripts are written in JavaScript. | Not seen on screen | 2026-12-05 | F1953–F1956 |
| Script status | Options | Disable | Not stated | Turn off a script by choosing Disable from its Options menu. | Not seen on screen | 2026-12-05 | F1957 |

### Tools: Budget and bidding

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Auction-time bidding (Search Ads 360) | Not stated | — | Not stated | Can be enabled in a Search Ads 360 bid strategy only if the manager account accepts the link; disable it in all strategies to stop sharing conversions. | Not seen on screen | 2026-12-05 | F1958, F1959 |
| Campaign selection (investment strategy) | Not stated | Remove from plan | Selected by default | Eligible campaigns are selected by default; Remove from plan keeps a campaign's existing budget and bid strategy unchanged. | Not seen on screen | 2026-12-05 | F1960, F1961 |
| Currency, bid strategy and targeting (portfolio bid strategy) | Portfolio bid strategies page | — | Not stated | Lets you change currency, bid strategy and targeting on the portfolio bid strategies page. | Not seen on screen | 2026-12-05 | F1962 |
| Investment strategy budget option | Not stated | Reallocate unused budget; Optimize existing spend with Increase budget; Increase budget | Not stated | Reallocate moves spend from underused campaigns to top performers; Increase budget only adds budget. | Not seen on screen | 2026-12-05 | F1963–F1965 |
| Optimization goal (investment strategy) | Not stated | Clicks; Conversions; Conversion value | Not stated | Choose one goal to maximize across the investment plan. | Not seen on screen | 2026-12-05 | F1966 |
| Seasonality adjustment scope | Not stated | All campaign types; Selected campaign types | Not stated | Sets whether a seasonality adjustment covers all campaign types or only selected ones. | Not seen on screen | 2026-12-05 | F1967, F1968 |
| Smart Bidding Exploration | Not stated | — | Not stated | Enabled in campaign settings, or in portfolio bid strategy settings for Search only. Variants named in the sources: portfolio bid strategy; Search Ads 360. | Not seen on screen | 2026-12-05 | F376, F378, F1969, F1970 |
| TV and YouTube budget split (Reach Planner) | Not stated | Keep TV budget the same and add YouTube | Split that maximizes the plan's total reach | Chooses how the TV and YouTube budget is split; the option keeps the linear TV budget and adds YouTube on top. | Not seen on screen | 2026-12-05 | F1971, F1972 |

### Tools: Campaign automation

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Auto-apply recommendations | Auto-apply settings | — | Not stated | Check these settings so an undone recommendation does not reapply automatically. | Not seen on screen | 2026-12-05 | F1973 |
| Campaign on/off schedule rules | Not stated | Enable campaigns; Pause campaigns | Not stated | A one-time campaign on/off schedule uses one Enable campaigns rule and one Pause campaigns rule. | Not seen on screen | 2026-12-05 | F1974 |
| Final URL rule action | Create an automated rule | Set a new URL; Add text to an existing URL; Find and replace text in a URL | Not stated | Chooses how a final URL rule changes URLs: set a new URL, add text, or find and replace text. | Not seen on screen | 2026-12-05 | F1975, F1976 |
| Final URL rule device scope | Not stated | URLs on all devices; only the mobile final URL | Not stated | Chooses whether a final URL rule applies to URLs on all devices or only the mobile final URL. | Not seen on screen | 2026-12-05 | F1977 |
| Pre-fill (Demand Gen from Performance Max) | Recommendations page > Add a Demand Gen campaign recommendation | Pre-fill | Not stated | Creates a pre-filled Demand Gen campaign; changes made before pre-fill are overwritten, and changes made after are kept. | Not seen on screen | 2026-12-05 | F1978–F1981 |
| Rule email frequency | Email results section | No emails | Not stated | Sets how often rule result emails are sent; choosing No emails stops them. | Not seen on screen | 2026-12-05 | F1982–F1984 |
| Rule status | Status icon down-arrow | Pause | Not stated | Pausing a rule stops it running; its email updates stop too. | Not seen on screen | 2026-12-05 | F1983, F1985 |

### Tools: Campaign setup

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Create your own plan option | Not stated | Create your own | Not stated | Lets you choose ad formats, pricing options and budgets yourself when building a plan. | Not seen on screen | 2026-12-05 | F1986 |
| Custom product mix ad format (Reach Planner) | Reach Planner | CPV; CPM; reservation CPM; CPA | Not stated | Chooses the ad format for a custom product mix in Reach Planner. | Not seen on screen | 2026-12-05 | F1987 |
| Plan target goal (Reach Planner) | Not stated | Total Budget; On-target reach %; TRPs; average frequency; average weekly frequency; TrueView views; Conversions | Not stated | Sets the goal the plan is built around, such as reach, frequency or conversions. | Not seen on screen | 2026-12-05 | F1988 |
| Pricing option (Reach Planner) | Not stated | Auction; Reservation; Rate-card | Not stated | Chooses how the campaign is priced; the options available depend on the campaign type. | Not seen on screen | 2026-12-05 | F1989 |
| Travel activities services link | Not stated | Only some services; All services in Actions Center | Not stated | Only some services links a chosen subset of CSV-uploaded activities; All services shares the entire activities feed with the linked account. | Not seen on screen | 2026-12-05 | F1990, F1991 |
| YouTube and linear TV channel (Reach Planner) | Not stated | YouTube and linear TV | Not stated | Selects the combined channel; it cannot be chosen where the target market does not support TV planning. | Not seen on screen | 2026-12-05 | F1992 |

### Tools: Targeting and delivery

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Include Display Network (Search campaign) | Google Ads Editor > Include Display Network dropdown | Enabled | Not stated | Selecting Enabled turns on Display Expansion for a Search campaign. | Not seen on screen | 2026-12-05 | F1993 |
| Include non-skippable video ad formats | Conversions settings in Google Ads | On | Not stated | Opts in to bumper ads on in-stream YouTube and AdMob rewarded and interstitial inventory; other short video formats are not controlled by it. | Not seen on screen | 2026-12-05 | F1994–F1996 |
| Location Manager | Tools > Shared library > Location Manager | — | Not stated | Holds the locations you can use; a group built with attribute filters automatically includes future matching locations. | Menu entry Tools > Shared library > Location Manager seen | 2026-12-05 | F1997–F1999 |
| Video partners on the Display Network (GVP) | Forecast page | Included; Excluded | Included | Includes or excludes Google video partners in a media plan or ad format; removing them on the plan page limits targeting to selected lineups. | Not seen on screen | 2026-12-05 | F2000–F2002 |

### Tools: Ads and assets

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Creator search view | Table view icon, top right of Creator search tab | Card view; Table view | Card view | Switches creator search results between card view and table view. | Not seen on screen | 2026-12-05 | F2003, F2004 |
| Creator suggestion feedback | Three-dot menu on creator card | Thumbs-up; Thumbs-down | Not stated | Gives feedback on a creator suggestion. | Not seen on screen | 2026-12-05 | F2005 |
| Final mobile URL | Google Ads Editor | — | Not stated | Enabled only in Google Ads Editor, as a standard ad field. | Not seen on screen | 2026-12-05 | F2006 |
| Merchant photos from Business Profile | Location Manager | — | Not stated | Lets you opt out of showing merchant photos from Google Business Profile in Google Ads. | Not seen on screen | 2026-12-05 | F2007 |

### Tools: Brand safety and policy

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ads to appeal | Troubleshooting > Policy manager | — | Not stated | Selects which ads to include in the appeal. | Not seen on screen | 2026-12-05 | F2008 |
| Policy appeal reason | Not stated | Dispute decision; Made changes to comply with policy | Not stated | Chooses the reason given when filing a policy appeal. | Not seen on screen | 2026-12-05 | F2009 |
| Reason for appealing | Troubleshooting > Policy manager | Dispute decision; Made changes to comply with policy | Not stated | Sets the reason given when appealing a policy decision on ads. | Not seen on screen | 2026-12-05 | F2010 |
| Response form option (policy notice) | Not stated | Acknowledge; I believe I was contacted in error | Not stated | Choosing acknowledge gets weekly URL list updates; fixed-issue gets a compliance confirmation within 2 weeks. | Not seen on screen | 2026-12-05 | F2011–F2013 |

### Tools: Other

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| App platform (deep link impact calculator) | Not stated | iOS; Android | Not stated | Selects the iOS and Android platforms used by the deep link impact calculator. | Not seen on screen | 2026-12-05 | F2014 |
| Generate code with AI assistance (App Links Assistant) | Create Applink | Generate code with AI assistance | Not stated | Creates app link code with AI assistance in App Links Assistant. | Not seen on screen | 2026-12-05 | F2015 |
| Keyword Planner network settings | Not stated | Google and search partners | Not stated | Selecting it also returns ideas for other Google search sites and partner sites. | Not seen on screen | 2026-12-05 | F2016 |
| Shorts video comments (YouTube Studio) | YouTube Studio | — | Not stated | Turn on so viewers can comment on Shorts ads. | Not seen on screen | 2026-12-05 | F2017 |

## Limits that moved to limits.md

These were drafted as rows here but state only a number. The figure is in [limits.md](limits.md).

| Setting | Where in limits.md |
|---|---|
| Membership duration (customer list) | Audiences and targeting: Customer list membership duration, maximum |
| YouTube TV channel exclusions | Audiences and targeting: YouTube TV channel exclusions, maximum |
| Trimmed video segments | Creative, formats and text: Segments selectable from original video when editing trimmed video |
| Number of AI-generated images | Creative, formats and text: Generated images selectable per generation, maximum |
| Video formats (asset group) | [limits.md](limits.md) (row not matched) |
| Hotel properties to link | Merchant Center, feeds and shopping: Hotel Center properties linked to a campaign, maximum |
| Messaging restrictions (AI Max) | Leads, calls and messaging: Messaging restrictions per campaign, maximum |
| Term exclusions (AI Max) | Audiences and targeting: Term exclusions per campaign, maximum |
| Callouts per business category (pay-per-lead) | Leads, calls and messaging: Callouts per category in pay-per-lead campaign, maximum |
| Search themes | [limits.md](limits.md) (row not matched) |
| Google Maps locations link | Accounts, access and API limits: Google Maps locations linked to account, maximum |
| Original campaigns (custom experiment) | Measurement, conversions and tests: Maximum campaigns in one custom experiment |
