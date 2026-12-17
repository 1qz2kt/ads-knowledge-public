# Google Ads settings reference

Verified on: 2026-12-05 to 2026-12-17 · Tags: see [README](../README.md#evidence-tags)

The settings in Google Ads and the tools around it (Merchant Center, Analytics, Tag Manager, Editor, the API), one row each: the level, where it is, the choices, the default and what it changes. Use this page to find a control and its choices. Use the numbered modules to decide what to choose, and [limits.md](limits.md) for the numbers Google sets, which are not repeated here.

## How to read it

- Every row is `[M]`: it comes from Google's own help pages, policies or developer documentation. Where the Screen column says a screen was read, only the control's name, place and choices were checked there.
- **Level** is the heading the row sits under: account, campaign, ad group (keywords, targeting and bids), ad (ads, assets and asset groups), or tools (Audience manager, goals, shared library, Merchant Center, Analytics, reports, experiments and other screens outside the campaign tree). A campaign type, where a source names one, is in brackets in the setting name.
- **Where** is the path as a source names it. **Not stated** means no recorded source names it.
- **Options** are the named choices the sources give, in their words. A dash means they name none: the control may be a switch or a box to type in.
- **Default** is filled only where a source says so. **Not stated** means no recorded source names a default, not that there is none.
- **Screen** says whether the control was seen in Google's own screens, read only. **Not seen on screen** means only a help page shows it, including settings that appear only while a campaign is being created.
- **Checked** is the newest day a page behind the row was read.
- **Source** numbers belong to this page. To see a fact and its address: `python3 research-kit/tools/kb_query.py --facts google/research/facts.jsonl --cite settings F1`

## What it does not do

- It is not every control Google has. It holds the settings that a recorded fact names. It leaves out result metrics, and numeric limits, which are in [limits.md](limits.md).
- It describes the interface and its help pages, not the API's wire format, except where a page ties a field to a setting.
- A language model (Claude, in small batches) sorted the facts into rows. A script then checked that every option and default appears in a fact the row cites, and that every number is in a cited fact. A script cannot check the wording of "What it changes" or the level, so before a decision that costs money, read the fact and Google's current page.
- Rows can repeat: the same control may appear under two names, or twice at different levels, where two pages name it differently.
- Google renames and moves controls often.

## Contents

| Level | Section | Rows |
|---|---|---|
| Account | [Billing and payments](#account-billing-and-payments) | 83 |
| Account | [Account settings](#account-account-settings) | 47 |
| Account | [Access and linked accounts](#account-access-and-linked-accounts) | 26 |
| Account | [Brand safety and policy](#account-brand-safety-and-policy) | 15 |
| Account | [Ads and assets](#account-ads-and-assets) | 14 |
| Account | [Audiences and data](#account-audiences-and-data) | 9 |
| Account | [Conversions and goals](#account-conversions-and-goals) | 8 |
| Account | [Reporting, experiments and planners](#account-reporting-experiments-and-planners) | 6 |
| Account | [Merchant Center and feeds](#account-merchant-center-and-feeds) | 4 |
| Account | [App, lead and video campaigns](#account-app-lead-and-video-campaigns) | 4 |
| Account | [Keywords and matching](#account-keywords-and-matching) | 3 |
| Account | [Campaign automation](#account-campaign-automation) | 3 |
| Account | [Budget and bidding](#account-budget-and-bidding) | 2 |
| Account | [Campaign setup](#account-campaign-setup) | 2 |
| Account | [Shopping and Performance Max](#account-shopping-and-performance-max) | 2 |
| Account | [Shared library and automation](#account-shared-library-and-automation) | 1 |
| Account | [Creative formats](#account-creative-formats) | 1 |
| Account | [Targeting and delivery](#account-targeting-and-delivery) | 1 |
| Account | [Analytics and tagging](#account-analytics-and-tagging) | 1 |
| Campaign | [Targeting and delivery](#campaign-targeting-and-delivery) | 95 |
| Campaign | [Budget and bidding](#campaign-budget-and-bidding) | 93 |
| Campaign | [Campaign setup](#campaign-campaign-setup) | 62 |
| Campaign | [Shopping and Performance Max](#campaign-shopping-and-performance-max) | 56 |
| Campaign | [App, lead and video campaigns](#campaign-app-lead-and-video-campaigns) | 24 |
| Campaign | [Conversions and goals](#campaign-conversions-and-goals) | 22 |
| Campaign | [Brand safety and policy](#campaign-brand-safety-and-policy) | 22 |
| Campaign | [Ads and assets](#campaign-ads-and-assets) | 21 |
| Campaign | [Creative formats](#campaign-creative-formats) | 14 |
| Campaign | [Campaign automation](#campaign-campaign-automation) | 12 |
| Campaign | [Audiences and data](#campaign-audiences-and-data) | 9 |
| Campaign | [Keywords and matching](#campaign-keywords-and-matching) | 8 |
| Campaign | [Merchant Center and feeds](#campaign-merchant-center-and-feeds) | 8 |
| Campaign | [Reporting, experiments and planners](#campaign-reporting-experiments-and-planners) | 8 |
| Campaign | [Analytics and tagging](#campaign-analytics-and-tagging) | 1 |
| Ad group | [Targeting and delivery](#ad-group-targeting-and-delivery) | 57 |
| Ad group | [Budget and bidding](#ad-group-budget-and-bidding) | 22 |
| Ad group | [Shopping and Performance Max](#ad-group-shopping-and-performance-max) | 16 |
| Ad group | [Keywords and matching](#ad-group-keywords-and-matching) | 14 |
| Ad group | [Audiences and data](#ad-group-audiences-and-data) | 11 |
| Ad group | [Ads and assets](#ad-group-ads-and-assets) | 7 |
| Ad group | [Campaign setup](#ad-group-campaign-setup) | 4 |
| Ad group | [Campaign automation](#ad-group-campaign-automation) | 3 |
| Ad group | [App, lead and video campaigns](#ad-group-app-lead-and-video-campaigns) | 1 |
| Ad group | [Reporting, experiments and planners](#ad-group-reporting-experiments-and-planners) | 1 |
| Ad group | [Brand safety and policy](#ad-group-brand-safety-and-policy) | 1 |
| Ad | [Ads and assets](#ad-ads-and-assets) | 90 |
| Ad | [Creative formats](#ad-creative-formats) | 45 |
| Ad | [Shopping and Performance Max](#ad-shopping-and-performance-max) | 14 |
| Ad | [App, lead and video campaigns](#ad-app-lead-and-video-campaigns) | 8 |
| Ad | [Brand safety and policy](#ad-brand-safety-and-policy) | 2 |
| Ad | [Targeting and delivery](#ad-targeting-and-delivery) | 1 |
| Ad | [Analytics and tagging](#ad-analytics-and-tagging) | 1 |
| Tools | [Conversions and goals](#tools-conversions-and-goals) | 243 |
| Tools | [Analytics and tagging](#tools-analytics-and-tagging) | 183 |
| Tools | [Reporting, experiments and planners](#tools-reporting-experiments-and-planners) | 149 |
| Tools | [Audiences and data](#tools-audiences-and-data) | 98 |
| Tools | [Merchant Center and feeds](#tools-merchant-center-and-feeds) | 60 |
| Tools | [App, lead and video campaigns](#tools-app-lead-and-video-campaigns) | 23 |
| Tools | [Access and linked accounts](#tools-access-and-linked-accounts) | 17 |
| Tools | [Budget and bidding](#tools-budget-and-bidding) | 14 |
| Tools | [Shared library and automation](#tools-shared-library-and-automation) | 12 |
| Tools | [Campaign setup](#tools-campaign-setup) | 9 |
| Tools | [Campaign automation](#tools-campaign-automation) | 9 |
| Tools | [Targeting and delivery](#tools-targeting-and-delivery) | 7 |
| Tools | [Account settings](#tools-account-settings) | 7 |
| Tools | [Ads and assets](#tools-ads-and-assets) | 5 |
| Tools | [Brand safety and policy](#tools-brand-safety-and-policy) | 4 |
| Tools | [Billing and payments](#tools-billing-and-payments) | 3 |
| Tools | [Keywords and matching](#tools-keywords-and-matching) | 2 |
| Tools | [Shopping and Performance Max](#tools-shopping-and-performance-max) | 2 |
| Tools | [Creative formats](#tools-creative-formats) | 1 |

Total: 1833 rows.

## Account level


### Account: Billing and payments

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Account budget agreement | Not stated | Use master service agreement; Create budget service agreement | Not stated | Chooses the existing contract or a new agreement; the Payments contact must accept it to complete billing setup. | Not seen on screen | 2026-12-05 | F1, F2 |
| Account budget amount | Not stated | — | Not stated | Sets the maximum billed across all campaigns; budget can be added only while the account budget has not reached its end date. | Not seen on screen | 2026-12-05 | F3, F4 |
| Account budget amount (Unlimited) | Budget amount field | Unlimited | Not stated | Selecting Unlimited means total campaign spend is not limited to a set amount. | Not seen on screen | 2026-12-05 | F5 |
| Account budget requested start date | Not stated | — | Not stated | Set the requested start date as soon as possible so ads can go live. | Not seen on screen | 2026-12-05 | F6 |
| Add a payment method | Billing > Settings > Payment Methods | — | Not stated | Adds a payment method, such as a credit card or bank account, to the account. | Not seen on screen | 2026-12-05 | F7–F9 |
| Add a payment method (postpay card) | Settings > Billing menu > Payment methods | — | Not stated | Adds a card as a payment method under Payment methods on postpay. | Not seen on screen | 2026-12-05 | F10 |
| Automatic payment application (FIFO) | Payments profile > Settings > Automatically Apply Payments | On; Off | Not stated | Applies incoming payments to the oldest open invoices first; the on/off toggle is not available in some countries. | Not seen on screen | 2026-12-05 | F11–F14 |
| Backup credit card | Billing tab > Settings | — | Not stated | Lets you assign a backup credit card for prepay or postpay accounts. | Not seen on screen | 2026-12-05 | F15 |
| Backup payment method | Settings > Billing | Set as backup payment method | Not stated | Set a payment method as backup from its Actions menu so ads keep running if the primary payment fails. | Not seen on screen | 2026-12-05 | F16–F18 |
| Bank account payment method | Settings > Billing > Payment methods section | — | Not stated | Bank accounts are added under the Payment methods section; setting one as primary can take a few days. | Not seen on screen | 2026-12-05 | F19, F20 |
| Bank account re-enable | Settings > Payment methods > Fix it | — | Not stated | Re-enables a bank account after its details are checked; the payment normally processes within 4 working days. | Not seen on screen | 2026-12-05 | F21–F24 |
| Bank money transfer and convenience store payment | Not stated | Bank money transfer; Convenience store payment | Not stated | Available only if chosen when the account was created. | Not seen on screen | 2026-12-05 | F25 |
| Bill-to address | Settings > Billing menu > Payments account section | — | Registered business address | Sets the address invoices are billed to; by default invoices show the registered business address. | Not seen on screen | 2026-12-05 | F26, F27 |
| Billing activity date range | Billing icon > Billing activity | — | Not stated | Sets the date range shown in Billing activity; the selector can cover up to a 3 month range. | Not seen on screen | 2026-12-05 | F28, F29 |
| Billing alert email preferences | Settings within the Billing menu | — | Not stated | Changes which billing alert emails the user receives. | Not seen on screen | 2026-12-05 | F30 |
| Billing country | Not stated | — | Not stated | The billing country determines which billing options are available for your location and currency. | Not seen on screen | 2026-12-05 | F31–F33 |
| Business name and address | Billing Settings > Payer details section | — | Not stated | Changes the business address on billing documents; edits show on future statements, not on issued ones. | Not seen on screen | 2026-12-05 | F34–F36 |
| Card details (Payment methods) | Billing menu > Settings > Payment methods > Fix it | — | Not stated | Updates card details; correcting the information and saving retries a declined card. | Not seen on screen | 2026-12-05 | F37–F39 |
| Challenge deposit amount (postpay) | Not stated | — | Not stated | Ads start running once the correct challenge deposit amount is entered. | Not seen on screen | 2026-12-05 | F40 |
| Change who pays | Billing transfers | — | Not stated | Transfers billing for an existing account to another payer; the feature is in beta, so some options are not yet available. | Not seen on screen | 2026-12-05 | F41, F42 |
| Chile tax info (exempt from additional tax) | Chile tax info | Yes | Not stated | Select Yes if exempt from the additional tax. | Not seen on screen | 2026-12-05 | F43 |
| Chile tax info (VAT taxpayer) | Chile tax info | Yes | Not stated | Select Yes if registered as a VAT taxpayer. | Not seen on screen | 2026-12-05 | F44 |
| Colombia tax info (Regimen comun) | Colombia tax info | Yes | Not stated | Select Yes if registered under Regimen comun. | Not seen on screen | 2026-12-05 | F45 |
| Consolidated billing | Not stated | — | Not stated | Requires paying advertising costs with the monthly invoicing payment setting. | Not seen on screen | 2026-12-05 | F46 |
| Create or link advertiser payments profile | Billing transfers | Create or link an advertiser payments profile | Not stated | Creates or links an advertiser payments profile from the menu when it is not yet linked. | Not seen on screen | 2026-12-05 | F47 |
| Decline incoming billing transfer | Not stated | Decline | Not stated | Lets the receiving agency refuse a transfer by selecting Decline and entering a reason. | Not seen on screen | 2026-12-05 | F48 |
| Declined payment method (enable or disable) | Not stated | — | Not stated | A declined payment method can be disabled, which may stop ads or get the account suspended; check the card details before re-enabling it. | Not seen on screen | 2026-12-05 | F49–F51 |
| Default invoice format (payments profile) | Invalid activity credits section | — | Not stated | Sets the default format for all invoices under a payments profile; changing it needs admin access and the manager account as Payments profile manager. | Not seen on screen | 2026-12-05 | F52–F54 |
| Direct debit (primary payment method) | Not stated | — | Not stated | Direct debit must be re-enabled after the outstanding balance is paid to keep the bank account as primary. | Not seen on screen | 2026-12-05 | F55 |
| Document language for invoices and statements | Not stated | — | Not stated | Sets the language of invoices and statements; if none can be selected, the billing country's official language is used. | Not seen on screen | 2026-12-05 | F56 |
| Electronic document delivery opt-out | Billing Settings > Electronic delivery | Opt out | Not stated | Stops electronic delivery of billing documents; the change takes effect the following month and can be reversed later. | Not seen on screen | 2026-12-05 | F57–F62 |
| Electronic-only delivery (DiaDoc) | Settings | — | Not stated | Makes monthly invoices electronic-only when the account is already registered with DiaDoc, by checking this box. | Not seen on screen | 2026-12-05 | F63 |
| Email invoice address | Settings | — | Not stated | Email-only invoices need mail addresses removed and an email invoice address added. | Not seen on screen | 2026-12-05 | F64 |
| How you pay | Not stated | Postpay; Prepay | Not stated | Chooses postpay or prepay when creating a new account's billing setup. | Not seen on screen | 2026-12-05 | F65, F66 |
| India tax info (GSTIN) | Billing & payments > Settings > India Tax info | — | Not stated | Other Indian advertisers enter their GSTIN in this section. | Not seen on screen | 2026-12-05 | F67 |
| Individual Entrepreneur status (Nepal) | Not stated | Individual Entrepreneur | Not stated | Individual-account users in Nepal who use services for business with a Nepal PAN select this status. | Not seen on screen | 2026-12-05 | F68 |
| Internal transfer effective date | Not stated | Pick an effective date; As soon as possible | Not stated | Sets when an internal transfer between accounts takes effect. | Not seen on screen | 2026-12-05 | F69 |
| Introductory offer (promotional code) | Not stated | — | Not stated | Enter a promotional code in this field during billing setup and select Apply. | Not seen on screen | 2026-12-05 | F70 |
| Invalid activity credit line items (new billing setups) | Not stated | — | Not stated | New billing setups show invalid activity credit lines per campaign, so each one needs its format set. | Not seen on screen | 2026-12-05 | F71 |
| Invoice delivery options and invoicing address | Billing Settings page | — | Not stated | On a consolidated billing account you can change invoice delivery options and the invoicing address. | Not seen on screen | 2026-12-05 | F72 |
| Invoice format settings (billing setup) | Billing setups table > Invoice format settings column (pencil icon) | No invalid activity details; In-line invalid activity details | Not stated | Sets the invoice format per billing setup; only Active setups can change, by invoicing accounts with admin, standard or billing access, before month-end. | Not seen on screen | 2026-12-05 | F73–F78 |
| Invoice name and address option | Not stated | Advertiser name/address; Bill-to name/address | Not stated | US agencies on Sequential Liability must use the advertiser option, not bill-to. | Not seen on screen | 2026-12-05 | F79 |
| Ireland tax info (VAT ID) | Billing > Settings > Ireland tax info > Manage tax info | — | Not stated | Change an Irish VAT ID by adding tax info and entering the VAT registration number. | Not seen on screen | 2026-12-05 | F80, F81 |
| Late invalid traffic credits display | Invalid activity credits section | No invalid activity details; In-line invalid activity details | Off | Sets how late invalid traffic credit details appear on the invoice; the default shows them as Off. | Not seen on screen | 2026-12-05 | F52, F76, F78, F82 |
| Link Payments profile option (child account) | Billing Configuration page > Payments profile section | — | Not stated | Lets you link a Payments profile when creating a child account; linking to a manager account needs admin access on both. | Not seen on screen | 2026-12-05 | F83, F84 |
| Mail invoice delivery address | Billing Settings > Google Payments account section > Mail invoice delivery | — | Not stated | Changes the mailing address used for invoices and other documents. | Not seen on screen | 2026-12-05 | F85 |
| Nepal PAN declaration (organization) | Not stated | — | Not stated | Organization accounts in Nepal select the declaration checkbox and enter their Nepal PAN. | Not seen on screen | 2026-12-05 | F86 |
| NetBanking payment method | Not stated | — | Not stated | NetBanking must be added as a payment method in Billing settings before a payment can be made. | Not seen on screen | 2026-12-05 | F87 |
| New account billing setup | Not stated | Create a new setup with a different payment method | Not stated | From a manager account, sets billing for a new account with a different payment method. | Not seen on screen | 2026-12-05 | F88 |
| One new PO number for selected invoices | Not stated | — | Not stated | Applies one new PO number across selected invoices; unavailable when only one invoice is selected. | Not seen on screen | 2026-12-05 | F89, F90 |
| One PO number for all invoices | Payments Center > Statement of Account > Action menu | One PO number for all invoices | Not stated | Applies one new PO number across all selected invoices, or across all invoices that use a chosen budget. | Not seen on screen | 2026-12-05 | F91–F95 |
| One-time-use card credit limit | Not stated | — | Not stated | Sets the card's credit limit; add $1 USD above the amount to be charged, because the $1 USD test debit is not charged. | Not seen on screen | 2026-12-05 | F96, F97 |
| Opt out of automatic threshold increases | Not stated | — | Not stated | Ticking it lets you adjust your payment threshold manually. | Not seen on screen | 2026-12-05 | F98 |
| Pay with dropdown (Make a payment) | Make a payment > Pay with dropdown | Add a payment method | Not stated | Choose Add a payment method to pay with a new card. | Not seen on screen | 2026-12-05 | F99 |
| Payer details | Billing menu > Settings | — | Not stated | Expand this section to edit payments profile information, depending on access level, billing country and payment setting. | Not seen on screen | 2026-12-05 | F100–F104 |
| Payer details tax info (Uganda, Zambia) | Billing Settings > Payer details | — | Not stated | Country tax info fields, such as Uganda Tax Info and Zambia tax info, sit in the Payer details section. | Not seen on screen | 2026-12-05 | F105, F106 |
| Paying manager | Billing settings page | — | Not stated | Shows the manager account that pays for a client account; log in through that manager account. | Not seen on screen | 2026-12-05 | F107 |
| Payment method (add) | Billing tab > Settings | — | Not stated | Lets you add a payment method for prepay or postpay accounts. | Not seen on screen | 2026-12-05 | F15 |
| Payment methods | Billing menu > Settings > Payment Methods section | — | Not stated | Lets you add a new payment method under the Payment methods section. | Not seen on screen | 2026-12-05 | F108–F110 |
| Payment setting | Settings > Billing menu > How you pay section | Automatically after ads run; Manually before ads run; Monthly | Not stated | Sets when you pay: after ads run, before ads run, or monthly; switching is possible only where you are eligible. | Not seen on screen | 2026-12-05 | F111–F113 |
| Payment setting (How you pay) | Billing Settings > How you pay | Postpay; Prepay; Monthly invoicing | Not stated | Changes how the account pays; only Admin or Edit Payments users can change it, and postpay or monthly invoicing applies where prepay is not supported. | Not seen on screen | 2026-12-05 | F32, F114–F121 |
| Payment setting (postpay or prepay) | Billing Settings | Postpay; Prepay | Not stated | May switch between postpay and prepay; the switch may not be available with more than one Google Ads account. | Not seen on screen | 2026-12-05 | F122, F123 |
| Payment setting (prepay or postpay) | Billing > Settings > How you pay | Prepay; Postpay | Not stated | Lets you switch between prepay and postpay when both are available for the account's billing country. | Not seen on screen | 2026-12-05 | F124–F128 |
| Payment settings (tax status, address, billing contacts) | Billing > Payment settings | — | Not stated | Updates tax status, address and billing contacts in the mobile app. | Not seen on screen | 2026-12-05 | F129 |
| Payment threshold | Not stated | — | Not stated | A user with the option can set a custom payment threshold, up to the recommended value; otherwise the system sets it. | Not seen on screen | 2026-12-05 | F130, F131 |
| Payments profile company name | Settings | — | Not stated | Shown as the interface title; can be edited at any time in Settings. | Not seen on screen | 2026-12-05 | F132 |
| Payments users: add a new user (billing contact) | Settings > Billing menu > Payments users section | — | Not stated | Adds a billing contact through Add a new user in the Payments users section. | Not seen on screen | 2026-12-05 | F133, F134 |
| Permanent currency (manager account) | Not stated | — | Not stated | Sets the manager account's permanent currency; client accounts are billed in their own chosen currencies. | Not seen on screen | 2026-12-05 | F135 |
| PO number change by budget | Not stated | — | Not stated | Applies a PO number change to invoices with the selected budget. | Not seen on screen | 2026-12-05 | F136 |
| Prepay payment option | Not stated | Prepay | Not stated | Offered only in certain countries. | Not seen on screen | 2026-12-05 | F137 |
| Previous activity period | Summary page | — | Previous 12 months | Sets the period shown in the Previous activity table, which can be switched to the previous year. | Not seen on screen | 2026-12-05 | F138, F139 |
| Primary payment method | Actions dropdown | Set as primary payment method | Not stated | Adding a new primary payment method that complies with RBI is one way to avoid interruption. | Not seen on screen | 2026-12-05 | F140–F142 |
| Primary payment method (bank account) | Settings > Billing > Payment methods > Actions dropdown | Set as primary payment method | Not stated | Sets a bank account as the primary payment method from its Actions dropdown. | Not seen on screen | 2026-12-05 | F143 |
| Promotional code (billing setup) | Incentive offer dropdown during billing setup | — | Not stated | Enter a promo code, coupon or voucher, then select Apply. | Not seen on screen | 2026-12-05 | F144 |
| Promotional offers (manager account) | Not stated | On | Not stated | When on, eligible partners receive higher-value offers; the manager must tell linked accounts, which get no notifications. | Not seen on screen | 2026-12-05 | F145, F146 |
| Purpose of use | Not stated | Individual; Organization; Eligible non-business | Not stated | Chosen at sign-up and shown only then; it permanently sets how tax is assessed and reported. | Not seen on screen | 2026-12-05 | F81, F147–F151 |
| Reset advertiser verification | billing settings | — | Not stated | Lets you resubmit verification documents with the correct legal name after a reset. | Not seen on screen | 2026-12-05 | F152 |
| Saved card | Billing settings > Payment Methods | — | Not stated | Lets you remove a saved card from the Payment Methods section. | Not seen on screen | 2026-12-05 | F153 |
| Tax status | Settings > Billing menu > Payments profile | Personal; Individual entrepreneur; Business | Not stated | Sets the tax status chosen at account setup, which is shown in the Payments profile. | Not seen on screen | 2026-12-05 | F154–F157 |
| Transaction type filter | Not stated | All; Costs; Payments; Adjustments; Promotions; Taxes | Not stated | Filters the Transactions list by type of entry, using the middle dropdown. | Not seen on screen | 2026-12-05 | F158 |
| Transactions date filter | Not stated | — | Last 3 months | Filters transactions by month with the rightmost dropdown; the Transactions page shows the last 3 months by default. | Not seen on screen | 2026-12-05 | F159–F161 |
| Transfer request notification | Not stated | — | notified | Admins of the new manager account are notified of a transfer request by default. | Not seen on screen | 2026-12-05 | F162 |
| VAT Fapiaos | Payments profile | — | Not stated | Opting out stops Fapiao delivery until the option is changed back. | Not seen on screen | 2026-12-05 | F163 |

### Account: Account settings

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Account cancellation (cancel option) | Account settings > Account status | — | Not stated | Lets the account owner cancel the Google Ads account from the Account status section of Account settings. | Not seen on screen | 2026-12-05 | F164–F166 |
| Account negative keywords | Account settings | — | Not stated | Account negative keywords are set under account settings. | Not seen on screen | 2026-12-05 | F167 |
| Account time zone | Not stated | GMT year-round | Not stated | Sets the account time zone; the GMT year-round option must be selected during account signup. | Not seen on screen | 2026-12-05 | F168 |
| Account type | Not stated | Organization; Individual | Organization | Chooses the correct account type at setup to avoid later verification and billing restrictions. | Not seen on screen | 2026-12-05 | F169, F170 |
| Account-level call reporting | Not stated | On; Off | Not stated | Must be on before call details forwarding can be enabled; turning it off also turns forwarding off. | Not seen on screen | 2026-12-05 | F171–F173 |
| Ad destination (Business Profile at signup) | First step of Google Ads signup | Business Profile | Not stated | Lets you select Business Profile as the ad destination during signup if you have a Business Profile. | Not seen on screen | 2026-12-05 | F174 |
| Ad suggestions application | Preferences > Ad suggestions dropdown | Review and apply suggested ads yourself | Not stated | Stops ad suggestions from being applied automatically; the control is available only in Smart Mode. | Not seen on screen | 2026-12-05 | F175, F176 |
| Allowed domains | Not stated | — | Not stated | Remove an allowed domain with the x icon beside it, then select Save. | Not seen on screen | 2026-12-05 | F177 |
| Auto-tagging (manager account) | Admin > Manager account settings | — | Not stated | Auto-tagging is turned on for a manager account in its Admin settings. | Not seen on screen | 2026-12-05 | F178 |
| Auto-tagging (Tag the URL that people click through from my ad) | Account settings | On; Off | Not stated | Turns tagging of click-through URLs on or off; enabling it on a manager account applies it to linked accounts. | Not seen on screen | 2026-12-05 | F179–F183 |
| Bulk upload | Bulk actions drop-down in the section menu | — | Not stated | Bulk uploads are opened from the Bulk actions drop-down in the section menu. | Not seen on screen | 2026-12-05 | F184 |
| Business data sharing | Not stated | On; Off | On | Shares account-level data with other Google business products; switch it off at any time to stop sharing. | Not seen on screen | 2026-12-05 | F185–F187 |
| Business name | Account or campaign settings | — | Not stated | Adds your business name to account or campaign settings before the transition. | Not seen on screen | 2026-12-05 | F188 |
| Call details forwarding (Send real-time information about my calls) | Not stated | On; Off | Not stated | Sends real-time call details when on; a data authorization message must be acknowledged before enabling. | Not seen on screen | 2026-12-05 | F189–F191 |
| Call recording | Account settings | On; Off | Not stated | Can be turned off at any time; turning call recording on is recommended for AI-qualified call leads. | Not seen on screen | 2026-12-05 | F192–F194 |
| Call recording (AI-qualified call leads) | Admin menu > Account settings > Call ads | On; Off | On | Records calls so AI can qualify leads; you can turn it off at any time. | Not seen on screen | 2026-12-05 | F195–F199 |
| Call recording for sensitive industries | Not stated | — | Not stated | Advertisers in sensitive industries are skipped unless they accept the Call Ads Supplemental Terms to enable recording. | Not seen on screen | 2026-12-05 | F200 |
| Call reporting (needed for call recording) | Not stated | — | Not stated | Recording needs calls routed through a Google Forwarding Number, which requires call reporting to be turned on. | Not seen on screen | 2026-12-05 | F201 |
| Country (account) | Not stated | — | Not stated | Cannot be changed after setup. | Not seen on screen | 2026-12-05 | F202 |
| Create account without a campaign | Not stated | — | Not stated | Only eligible advertisers with more than $1,000 USD in spend and in good standing can choose it. | Not seen on screen | 2026-12-05 | F203 |
| Custom notifications and alerts | Settings page of the Google Ads app | — | Not stated | Custom notifications and alerts are set up from the app's Settings page. | Not seen on screen | 2026-12-05 | F204 |
| Customer data terms | Not stated | — | Not stated | Must be accepted in account settings before enhanced conversions for leads will function. | Not seen on screen | 2026-12-05 | F205 |
| Customer data terms for enhanced conversions | Account settings | — | Not stated | Must be accepted before enhanced conversions for web can be used; can be accepted from the Settings page. | Not seen on screen | 2026-12-05 | F206, F207 |
| Date range, page size and home page (manager account sync) | Not stated | — | Not stated | These and some table settings are synchronized across all accounts in a manager account. | Not seen on screen | 2026-12-05 | F208 |
| Display language | Not stated | — | Google Account language | Sets the language the account displays in. | Not seen on screen | 2026-12-05 | F209 |
| Email alerts: disapproved ads, policy alerts, campaign maintenance | Admin section menu > Notifications | All; Only critical; No emails | Not stated | Chooses which alert emails a user receives for disapproved ads, policy alerts and campaign maintenance. | Not seen on screen | 2026-12-05 | F210–F212 |
| Email: customized help and newsletters | Admin section menu > Notifications | All emails; None | Not stated | Chooses whether to receive all or none of the customized help and newsletter emails. | Not seen on screen | 2026-12-05 | F212, F213 |
| Featured action types | Account settings | Calls; WhatsApp messages; Lead forms | Not stated | Individual featured action types can be turned off at any time; the banner can be previewed on mobile. | Not seen on screen | 2026-12-05 | F214 |
| Featured actions | Account settings | On; Off | On | Set each featured action to Off to opt out; without a primary communication goal the section does not show. | Not seen on screen | 2026-12-05 | F215–F217 |
| Level filter (Sub-account settings) | Sub-account settings | Directly linked accounts only | Not stated | Limits the Sub-account settings table to directly linked accounts only. | Not seen on screen | 2026-12-05 | F218 |
| Marketing emails opt-in | Not stated | Yes | Not stated | New users can opt in during signup; manager account admins select Yes per account. Existing accounts in some countries are opted out and must reconfirm, with double opt-in required there. | Not seen on screen | 2026-12-05 | F219–F222 |
| Non-critical notifications for client accounts | Not stated | — | Not stated | Controls whether the manager account receives non-critical notifications for a client account. | Not seen on screen | 2026-12-05 | F223 |
| Notification level (per user) | Not stated | All notifications; Only critical notifications; No users receive critical notifications | Not stated | Sets which notifications each user gets; with several users at least one must pick all or only critical. Linked to a manager account, no users may get critical ones. | Not seen on screen | 2026-12-05 | F224–F226 |
| Notification toggles (mobile app) | More > Settings | — | Not stated | Sets which mobile notifications you receive; hidden toggles appear after tapping a category, then Show notifications. | Not seen on screen | 2026-12-05 | F227, F228 |
| Overview page card content | Not stated | — | Not stated | Google selects the Overview cards; you can refine what each card shows but not the card types. | Not seen on screen | 2026-12-05 | F229 |
| Overview page starting level | Not stated | — | Account level | The Overview page opens at account level by default when you sign in. | Not seen on screen | 2026-12-05 | F230 |
| Owner of bulk action | Not stated | — | Account you are directly signed into | Sets which account owns a bulk action you take. | Not seen on screen | 2026-12-05 | F231 |
| Performance modules on custom home page | Not stated | — | Not stated | Chooses which performance modules appear on your custom default home page. | Not seen on screen | 2026-12-05 | F232 |
| Physical mail from Google Partners | Not stated | — | Not stated | Lets you opt out of physical mail from Google Partners at any time. | Not seen on screen | 2026-12-05 | F233 |
| Reset account time zone (manager accounts) | Not stated | — | Not stated | Lets a manager account reset its account time zone; this option exists only in manager accounts. | Not seen on screen | 2026-12-05 | F234 |
| Show recommended columns (column recommendations) | Not stated | Off | Not stated | The table toggle turns all column recommendations off; the X icon in the column list turns off one column's recommendation. | Not seen on screen | 2026-12-05 | F235, F236 |
| Smart campaign help and performance suggestion emails | Admin Preferences > Notifications | — | Not stated | Depends on an opt-in in Admin Preferences under Notifications. | Not seen on screen | 2026-12-05 | F237 |
| Sub-account settings view (hierarchy or list) | Accounts icon > Sub-account settings | Hierarchy view; List view | List view | Switches between a list of directly linked accounts and a hierarchy view that also shows sub-manager accounts. | Not seen on screen | 2026-12-05 | F238–F242 |
| Time zone | Not stated | — | Not stated | Sets the time zone for the budget cycle; it does not change where ads may show. | Not seen on screen | 2026-12-05 | F243–F245 |
| Time zone (account) | Not stated | — | Pacific time | Cannot be changed after setup; if no local time zone is selected at setup, the account defaults to Pacific time. | Not seen on screen | 2026-12-05 | F202, F246 |
| Time zone (reports and statistics) | Not stated | — | Not stated | Reports and statistics follow the account time zone that is selected. | Not seen on screen | 2026-12-05 | F247 |
| Unhide canceled accounts | Not stated | — | Hidden | Canceled-for-inactivity accounts stay hidden in linked manager accounts unless you choose to unhide them. | Not seen on screen | 2026-12-05 | F248 |

### Account: Access and linked accounts

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| 2-Step Verification (2SV) | Not stated | Google prompts; Authenticator codes; SMS | Standard 2-Step Verification | Standard 2SV is the default for all accounts; enable it on both the Google Ads account and the Google Account after a suspected compromise. | Not seen on screen | 2026-12-05 | F249, F250 |
| 2-Step Verification (sign-in) | Access and security > Security tab > Verification during sign-in section | On; Off | Not stated | Turns 2-Step Verification on or off at sign-in; turning it off does not turn off Confirm it's you challenges. | Not seen on screen | 2026-12-05 | F251, F252 |
| 2-Step Verification start date | Not stated | — | 7 days after the day it is set | Sets when the manager account's 2-Step Verification requirement starts, in the manager account's time zone. | Not seen on screen | 2026-12-05 | F253 |
| Access expiry (user access) | Not stated | Never; selected date | Never | Sets a date when a user's access expires at 11:59 PM; the earliest date is the current day. | Not seen on screen | 2026-12-05 | F254–F256 |
| Authentication (manager account security mandate) | Security tab > Authentication | 2-Step Verification; Advanced Protection | Not stated | Requires sub-account users to turn on the chosen option to log in; mandates are minimums, so sub-accounts may set stricter ones. | Not seen on screen | 2026-12-05 | F257–F260 |
| Client manager (Change manager) | Edit > Change manager | — | Not stated | Changes which manager a selected client account belongs to. | Not seen on screen | 2026-12-05 | F261 |
| Confirm it's you challenge options | Not stated | phone prompt; text code; phone call; Android device code; screen lock or fingerprint; security key | Not stated | Security challenges that work separately from account mandates and 2-Step Verification settings. | Not seen on screen | 2026-12-05 | F262, F263 |
| Connect verified Business Profile | Not stated | — | Not stated | Connecting a verified Business Profile enables location assets that show address, phone, open hours and directions. | Not seen on screen | 2026-12-05 | F264 |
| Default passkey setting | Not stated | — | Not stated | Can be changed; while enabled you are asked for a passkey at each next login. For Cloud and Workspace users only the IT Admin can change it. | Not seen on screen | 2026-12-05 | F265, F266 |
| Direct connection consent checkboxes | Not stated | — | Not stated | Requires ticking the checkboxes for Google's EU user consent policy and Customer data policies before you can proceed. | Not seen on screen | 2026-12-05 | F267 |
| Email/user field | Not stated | Use your existing email | Not stated | Links a corporate email to a Google account using the existing email option. | Not seen on screen | 2026-12-05 | F268 |
| Link an existing account (manager account request) | Accounts > Sub-account settings > Link an existing account | — | Not stated | Requests linking an existing account by adding its account IDs (CIDs). | Not seen on screen | 2026-12-05 | F269 |
| Link-management permission (manager account) | Not stated | — | Not stated | Google recommends choosing the topmost manager account linked to the payments profile. | Not seen on screen | 2026-12-05 | F270 |
| Manager account a sub-account links to | Not stated | — | Not stated | During linking, you choose which manager account a sub-account links to. | Not seen on screen | 2026-12-05 | F271 |
| Manager account ID (link invitation) | Not stated | — | Not stated | Enter a 10-digit manager account ID after selecting Link account to invite that manager account to link. | Not seen on screen | 2026-12-05 | F272 |
| MCC listed as Owner in child account | Admin > Access and Security | — | Not stated | The manager account must be listed as Owner to manage a child account from it. | Not seen on screen | 2026-12-05 | F273 |
| Multi-party approval | Not stated | — | Not stated | Is re-enabled automatically after you add additional admins to the account. | Not seen on screen | 2026-12-05 | F274 |
| Ownership (owner manager) | Access and security > Managers | On; Off | Not stated | Turns a manager's administrative ownership of a client account on or off; only an admin of the owner manager can turn it off. | Not seen on screen | 2026-12-05 | F275–F284 |
| Ownership transfer | Not stated | Remove all owners | Not stated | Transfers ownership to one chosen manager as the single owner, or removes all owners. | Not seen on screen | 2026-12-05 | F285 |
| Passkey enablement (Google Ads account) | Not stated | — | Not stated | Once an administrator enables passkeys for an account, they cannot be turned off; setting one up does not make it mandatory for every login. | Not seen on screen | 2026-12-05 | F286–F288 |
| Passkey status filter | Not stated | Enabled; Disabled | Not stated | Filters the list by passkey status. | Not seen on screen | 2026-12-05 | F289 |
| Payments profile link request | Not stated | — | Not stated | Requests a payments profile link by entering its 12-digit ID and sending the request. | Not seen on screen | 2026-12-05 | F290 |
| Payments profile permissions | Google Payments Center > Settings | — | Not stated | Permissions for the payments profile are changed in Google Payments Center. | Not seen on screen | 2026-12-05 | F291 |
| Remove access | Access and security | — | Not stated | Removes a user's access using the Remove access action in the Actions column. | Not seen on screen | 2026-12-05 | F292 |
| Screen lock and 2-step verification (mobile) | Not stated | — | Not stated | Set these on mobile to protect the Google Ads account. | Not seen on screen | 2026-12-05 | F293 |
| Skip password when possible | How you sign in to Google | On; Off | Not stated | Setting it to Off turns off the passkey-first default. | Not seen on screen | 2026-12-05 | F294, F295 |

### Account: Brand safety and policy

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Account-level suitability settings | Not stated | — | Not stated | Manages suitability choices across platforms from account level, which makes performance more consistent. | Not seen on screen | 2026-12-05 | F296 |
| Brand suitability settings | Not stated | — | Not stated | Gives more control over where ads show when brand restrictions apply. | Not seen on screen | 2026-12-05 | F297 |
| Content exclusion settings (Video campaigns) | Not stated | — | Not stated | Content exclusion settings for Video campaigns are set once for the whole account. | Not seen on screen | 2026-12-05 | F298 |
| Content suitability inventory (YouTube and Display) | Not stated | Maximum inventory | Maximum inventory | Sets how much inventory YouTube and Display ads can use; the default is the maximum. | Not seen on screen | 2026-12-05 | F299 |
| Content suitability settings | Not stated | — | Not stated | Controls the content placements where ads may show; the Parked Domains option was removed from these settings. | Not seen on screen | 2026-12-05 | F300, F301 |
| Core content suitability (Demand Gen) | Not stated | — | Not stated | Managed at account level for Demand Gen, not at campaign level. | Not seen on screen | 2026-12-05 | F302 |
| Domain allowlist | Not stated | — | Not stated | Review the domain allowlist settings so they match intended operational requirements. | Not seen on screen | 2026-12-05 | F303 |
| Exclude content keywords | Account settings > View suitability settings | — | Not stated | Lets you enter content keywords whose content is excluded from where ads can show. | Not seen on screen | 2026-12-05 | F304, F305 |
| Excluded content types (live streams; embedded videos) | Not stated | Live streams; Embedded videos | Not stated | Excludes live streams and embedded videos as content types to avoid them. | Not seen on screen | 2026-12-05 | F306 |
| Excluded types, labels and sensitive content (Display, account) | Account settings | — | Not stated | Applies chosen content types, labels and sensitive content categories to all Display campaigns in the account. | Not seen on screen | 2026-12-05 | F307, F308 |
| Inventory type (Video) | Not stated | Moderate inventory; Limited inventory | Moderate inventory | Sets which videos Video ads can run beside; Limited inventory excludes videos with limited clothing in sexual settings or sexually suggestive behavior. | Not seen on screen | 2026-12-05 | F309, F310 |
| Keyword exclusions (Google Play Store, Search, Search Partner Network) | Account Settings | — | Not stated | Keyword exclusions for these placements are applied in Account Settings; Google Play supports only keyword exclusions. | Not seen on screen | 2026-12-05 | F311, F312 |
| Mature and unlabeled content on video partners | Not stated | — | Excluded | Keeps mature and unlabeled content out of Video campaigns on video partners by default. | Not seen on screen | 2026-12-05 | F313 |
| Parked domains ads | Content suitability settings | — | Not stated | Ads on parked domains must be opted in through content suitability settings in a new account. | Not seen on screen | 2026-12-05 | F314, F315 |
| Placement exclusion lists (manager account) | Sub-account settings tab | — | Not stated | Adds or removes placement exclusion lists across selected sub-accounts from the manager account. | Not seen on screen | 2026-12-05 | F316–F318 |

### Account: Ads and assets

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Account level automated assets (per asset on/off) | Advanced settings | On; Off | Not stated | Lets you turn off each account level automated asset separately; turning one off requires choosing a reason. | Not seen on screen | 2026-12-05 | F319–F322 |
| Account-level automated assets | Not stated | — | Not stated | Controls account-level automated assets; consider disabling them if Performance Max shows wrong images. | Not seen on screen | 2026-12-05 | F323 |
| Automated assets (account level) | Not stated | — | Not stated | Sets which automated assets are on account-wide; turning one off asks for a reason and optional comments, and specific ones are turned on by choosing them and selecting Turn on. | Not seen on screen | 2026-12-05 | F324–F326 |
| Automated assets (disable unwanted generated assets) | Account-level automated assets menu | — | Not stated | Lets you disable unwanted automatically generated assets such as Dynamic Sitelinks. | Not seen on screen | 2026-12-05 | F327 |
| Automated assets setting (account level) | Not stated | Off | Not stated | Turning it off opts out of dynamic business information assets. | Not seen on screen | 2026-12-05 | F328 |
| Automatically created assets (opt-in) | Not stated | — | Not stated | When opted in, assets Google creates at account or campaign level are labeled Google AI in the asset report. | Not seen on screen | 2026-12-05 | F329 |
| Call reporting for location assets | Not stated | — | Not stated | Enabling it is recommended; viewing calls from location assets requires account-level reporting to be turned on. | Not seen on screen | 2026-12-05 | F330, F331 |
| Dynamic Business Logos | Not stated | — | Not stated | If incorrect logos appear, check whether it is enabled at account level and consider disabling it. | Not seen on screen | 2026-12-05 | F332 |
| Dynamic image assets | Advanced settings in Account-level automated assets > Dynamic image assets section | On | Not stated | Turns on dynamic image assets; the auction picks the format, so advertisers cannot choose it. | Not seen on screen | 2026-12-05 | F333–F335 |
| Dynamic sitelinks | Account-level automated assets > Advanced settings > Dynamic sitelinks card | Off | Not stated | Turning off stops all dynamic sitelinks in the account; removed sitelinks cannot be re-enabled, while paused ones can. | Not seen on screen | 2026-12-05 | F336–F339 |
| Google-owned rich media | Location manager > Settings | — | Not stated | Unchecking it and saving opts the account out of Google-owned rich media. | Not seen on screen | 2026-12-05 | F340 |
| Location assets | Not stated | — | Not stated | Must be enabled in the Google Ads account for search ads to show on Google Maps. | Not seen on screen | 2026-12-05 | F341 |
| Merchant photos | Location manager > Settings | — | Not stated | Unchecking it and saving opts out of merchant photos; Google keeps the original location assets. | Not seen on screen | 2026-12-05 | F342, F343 |
| Video enhancements (bundled control) | Not stated | Off | Not stated | One bundled control switches off all video enhancements at once. | Not seen on screen | 2026-12-05 | F344 |

### Account: Audiences and data

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Continuous audience sharing | Manager account settings > Continuous audience sharing | — | Not stated | Checking this box makes the manager share its segments with all sub accounts. | Not seen on screen | 2026-12-05 | F345–F347 |
| Conversion-based customer lists | Account settings > Customer match | On | Not stated | Adds lists filled with conversions; GA4 conversions fill them when GA4 user-provided data is also opted in. | Not seen on screen | 2026-12-05 | F348–F352 |
| Customer data terms checkbox (store sales upload) | Not stated | — | Not stated | Must be checked, on behalf of the company, and saved before store sales data can be uploaded. | Not seen on screen | 2026-12-05 | F353 |
| Data collection for personalized ads | Not stated | — | Not stated | Advertisers may turn off collection of data for users who do not want personalized ads. | Not seen on screen | 2026-12-05 | F354 |
| Remarketing data collection | Not stated | — | Not stated | Turns off collection of remarketing data where legal consent is required and has not been obtained. | Not seen on screen | 2026-12-05 | F355 |
| Remarketing list sharing (owner manager) | Not stated | — | Not stated | Lets the client account's remarketing lists be shared with other accounts in the manager account. | Not seen on screen | 2026-12-05 | F356, F357 |
| Restricted data processing | Not stated | — | Not stated | Limits how Google uses certain unique identifiers and stops adding users to remarketing lists going forward. | Not seen on screen | 2026-12-05 | F358, F359 |
| Turn on conversion-based lists | Account Settings | — | Not stated | When ticked, generated conversion-based lists appear under Audience Manager > Audience Segments. | Not seen on screen | 2026-12-05 | F360–F362 |
| Use all Customer Match lists in Smart Bidding or Optimized Targeting | Account settings > Customer Match section | — | Not stated | Unticking it stops automatic use of all Customer Match lists in Smart Bidding or Optimized Targeting; campaign targeting settings are unchanged. | Not seen on screen | 2026-12-05 | F363–F365 |

### Account: Conversions and goals

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Auto-tagging | Not stated | On | On | Turns on automatically for new key event actions unless cross-account tracking is used; with cross-account tracking it must be turned on in each child account. | Not seen on screen | 2026-12-05 | F366–F384 |
| Auto-tagging (gbraid) | Account settings | — | Not stated | When auto-tagging is enabled, the gbraid parameter is added to landing page URLs for iOS 14.5+ clicks. | Not seen on screen | 2026-12-05 | F385–F387 |
| Automatic sharing for lifecycle goal setup | Not stated | — | Not stated | Manager account users must turn it on before lifecycle goals can be set up. | Not seen on screen | 2026-12-05 | F388 |
| Call reporting | Account settings | On; Off | Not stated | Turns call reporting on or off; when it is off the call details report is unavailable, and call assets need it disabled where forwarding numbers are missing. | Not seen on screen | 2026-12-05 | F192, F389–F398 |
| Call reporting (account settings) | Account settings | On | Not stated | Must be turned on, with minimum call length verified, for call tracking. | Not seen on screen | 2026-12-05 | F399 |
| Cross-account conversion tracking | Not stated | — | Not stated | Must be enabled on an account inside an MCC when uploads to the MCC account carry that account's ad clicks. | Not seen on screen | 2026-12-05 | F400 |
| Enhanced conversions for leads opt-in | Not stated | — | Not stated | Must be opted in before upgrading an offline conversion import, with the Google tag set up on the website. | Not seen on screen | 2026-12-05 | F401 |
| Primary events for app conversions (Web to App Connect) | Not stated | — | Not stated | Requires bidding on app conversion events as primary events at account level for Web to App Connect. | Not seen on screen | 2026-12-05 | F402 |

### Account: Reporting, experiments and planners

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Call recording playback | Not stated | — | Not stated | Once recording is enabled, MCC and direct Admin or Standard users can play call recordings; unverified domains cannot be played back. | Not seen on screen | 2026-12-05 | F403, F404 |
| Date range (account-wide) | Not stated | — | Not stated | A chosen date range applies across the whole account until it is changed. | Not seen on screen | 2026-12-05 | F405 |
| Quality Score column | Statistics tables | — | Hidden | Controls whether the Quality Score column shows in statistics tables; it is hidden by default in new accounts. | Not seen on screen | 2026-12-05 | F406 |
| Third-party measurement type | Account settings | Third-party viewability; Brand safety; Brand lift; Reach; Conversion attribution | Not stated | Selects which measurement type to enable for a vendor; each type needs its vendor client ID first. | Not seen on screen | 2026-12-05 | F407, F408 |
| Third-party measurement vendor | Account settings | — | Not stated | Selects the measurement vendor when adding a vendor; each new campaign needs its type and vendor selected unless on-by-default. | Not seen on screen | 2026-12-05 | F408, F409 |
| Vendor client ID | Not stated | — | Not stated | Needed before enabling a measurement type; changing it requires a new account configuration ticket. | Not seen on screen | 2026-12-05 | F407, F410 |

### Account: Merchant Center and feeds

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Account default feed | Not stated | — | Not stated | Adding a first feed or changing it moves campaigns that use the default feed to the new feed automatically. | Not seen on screen | 2026-12-05 | F411, F412 |
| Automotive model feed upload | Business data > plus button | Automotive model feed | Not stated | Uploads an automotive model feed through the Business data section. | Not seen on screen | 2026-12-05 | F413 |
| Default data feed for AI Max campaigns | Not stated | — | Not stated | Sets an account-level data feed that AI Max campaigns use by default; for travel Search the data feed option appears after linking. | Not seen on screen | 2026-12-05 | F414, F415 |
| Feed data sharing (account level) | Not stated | On (recommended); Off | Not stated | Sets whether Search, Performance Max and Performance Max for Travel Goals campaigns receive feed data by default; for Performance Max only the account-level setting applies. | Not seen on screen | 2026-12-05 | F416, F417 |

### Account: App, lead and video campaigns

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| High engagement ads (App campaigns) | Admin > Account settings | On; Off | Off | Lets App campaigns in the account use high engagement ad formats; the setting applies to all linked App campaigns. | Not seen on screen | 2026-12-05 | F418–F420 |
| Lead notifications | Account settings | Email; Text message (US only); Both | Not stated | Sets whether lead notifications are sent by email, by text message, or by both. | Not seen on screen | 2026-12-05 | F421 |
| Lead notifications (email alerts) | Not stated | Opt in | Opted in | Opts a user in or out of email alerts for call and message leads; at least one active user must stay opted in. | Not seen on screen | 2026-12-05 | F422–F424 |
| Lead routing phone number | Not stated | — | Not stated | Changes, in real time, the phone number that call and message leads are routed to. | Not seen on screen | 2026-12-05 | F425 |

### Account: Keywords and matching

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Account-level negative keywords | Settings > Account Settings > Negative Keywords | — | Not stated | Account-level negative keyword list kept under Account Settings. | Not seen on screen | 2026-12-05 | F426 |
| Account-level negative keywords list | Account settings > Negative keywords | — | Not stated | Holds one account-level negative keyword list that applies to search and shopping inventory across the account. | Not seen on screen | 2026-12-05 | F427, F428 |
| Negative keyword exclusions (Search Partner Network) | Account Settings menu | — | Not stated | Manages the negative keyword exclusions that apply to Search Partner Network ads. | Not seen on screen | 2026-12-05 | F429 |

### Account: Campaign automation

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Auto-apply for brand recommendations | Recommendations screen | — | Not stated | Applies brand recommendations automatically when this option is selected on the Recommendations screen. | Not seen on screen | 2026-12-05 | F430, F431 |
| Automated promotions | Advanced settings | On; Off | Not stated | On opts in; Off opts out. A promotion can be re-enabled only while Google can verify it is still visible on the website. | Not seen on screen | 2026-12-05 | F432–F434 |
| Recommendation on or off | Recommendations page | On; Off | Not stated | Settings can be changed, or a specific recommendation turned off, at any time. | Not seen on screen | 2026-12-05 | F435 |

### Account: Budget and bidding

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Channel budget allocation | Not stated | — | Not stated | Sets each channel's budget share; a Low priority channel allocated 0% stops Google spending on that channel. | Not seen on screen | 2026-12-05 | F436, F437 |
| Channel priority tiers | Account settings | High priority | High priority | Sets a priority tier for each channel; every channel starts at High priority. | Not seen on screen | 2026-12-05 | F438, F439 |

### Account: Campaign setup

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Account mode (Smart campaign account) | Not stated | — | Smart Mode | Creating a Smart campaign account from a manager account creates it in Smart Mode. | Not seen on screen | 2026-12-05 | F440 |
| Campaign type selector | Not stated | — | Not stated | Lets you pick a campaign type to view; it appears only when the account has more than one campaign type. | Not seen on screen | 2026-12-05 | F441, F442 |

### Account: Shopping and Performance Max

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Comparison shopping service choice | Not stated | — | Not stated | In CSS program countries, Shopping ads run through one or more comparison shopping services you choose. | Not seen on screen | 2026-12-05 | F443 |
| Shopping ad optimizations opt-out | Not stated | — | Not stated | You can opt out of Google's Shopping ad optimizations through your account manager or by contacting Google; requests take 3-5 business days. | Not seen on screen | 2026-12-05 | F444 |

### Account: Shared library and automation

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Auto-apply recommendations | Admin > Account settings > Auto-apply | On; Off; Apply automatically | Not stated | Chooses which recommendation types apply automatically, and the selection can be changed or opted out of at any time. | Not seen on screen | 2026-12-05 | F445–F449 |

### Account: Creative formats

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| YouTube user channel design | Not stated | — | Not stated | Sets up a free YouTube user channel and customizes its design to reflect your brand. | Not seen on screen | 2026-12-05 | F450 |

### Account: Targeting and delivery

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| IP exclusions | Admin menu > Account settings > IP exclusions section | — | Not stated | Account-level IP exclusions are set and managed only in account settings. | Not seen on screen | 2026-12-05 | F451, F452 |

### Account: Analytics and tagging

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Parallel tracking (Hotel) | Account settings | On; Off | Not stated | Turns parallel tracking on or off; it applies only to Hotel campaigns. | Not seen on screen | 2026-12-05 | F453 |

## Campaign level


### Campaign: Targeting and delivery

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad schedule | Campaigns tab | — | All day | Chooses specific hours or days of the week when ads show; campaigns show ads all day by default. | Not seen on screen | 2026-12-05 | F454–F458 |
| Ad schedule (pay-per-lead) | Not stated | — | Running all the time | Controls the days and hours when pay-per-lead ads run; not limited by Business Profile hours. | Not seen on screen | 2026-12-05 | F459–F461 |
| Ad scheduling (call ads or call assets) | Not stated | — | Not stated | Enable so calls come in only when someone can answer; the account time zone may differ from customers' time zones. | Not seen on screen | 2026-12-05 | F462, F463 |
| Advanced device options | Not stated | — | Not stated | Lets Demand Gen, Display and Video campaigns use advanced device targeting; some mobile and tablet options are not available for other campaign types. | Not seen on screen | 2026-12-05 | F464, F465 |
| Affiliate locations (chains) | Not stated | Auto; General Retailers | Not stated | Chooses retail chains for affiliate locations, after selecting the countries where the chain exists. | Not seen on screen | 2026-12-05 | F466, F467 |
| All countries and territories (location option) | Not stated | — | Not stated | Limits Shopping and Search ads to countries where your products are sold. | Not seen on screen | 2026-12-05 | F468 |
| Audience exclusions | Audiences section > Exclusions dropdown | — | Not stated | Edits which audiences are excluded from the campaign. | Not seen on screen | 2026-12-05 | F469 |
| Audience expansion (Video) | Audiences settings | — | Not stated | Finds more users similar to the selected audience while keeping CPM and CPV bids; only some Video campaign goals qualify. | Not seen on screen | 2026-12-05 | F470–F473 |
| Audience signals | Not stated | — | Not stated | Optional; adds audience signals that can help automation optimize for your selected goals. | Not seen on screen | 2026-12-05 | F474 |
| Auto-targeting (Display Network) | Not stated | — | Conservative | Display Network campaigns use conservative auto-targeting by default. | Not seen on screen | 2026-12-05 | F475 |
| Automatic placements | Not stated | — | Not stated | Google can choose automatic placements for you based on your keywords or other targeting methods. | Not seen on screen | 2026-12-05 | F476 |
| Bulk location entry | Not stated | — | Not stated | Locations can be added in bulk when that option is selected. | Not seen on screen | 2026-12-05 | F477 |
| Campaign language setting (Performance Max) | Not stated | — | Not stated | Still applies to YouTube, Display, Discover and Gmail inside Performance Max; from September 2026 it no longer applies to Google Search Network ads, and Shopping ads are not affected. | Not seen on screen | 2026-12-05 | F478–F480 |
| Campaign language setting (Search) | Not stated | — | Not stated | From September 2026 Search campaigns no longer use a campaign-level language setting; Search ads match based on the language of the ads. | Not seen on screen | 2026-12-05 | F454, F481–F484 |
| Channel exclusions (channel placement settings) | Not stated | — | Not stated | Excludes channels from a campaign in channel placement settings during campaign setup. | Not seen on screen | 2026-12-05 | F485 |
| Channel selection (automatic) | Not stated | All Google channels | Not stated | Google recommends All Google channels as the automatic selection for most advertisers; YouTube Engagement campaigns run only on YouTube. | Not seen on screen | 2026-12-05 | F486, F487 |
| Channel selection (manual) | Not stated | YouTube; YouTube in-stream; YouTube in-feed; YouTube Shorts; Discover; Gmail; Maps; Google Display Network | Not stated | Lets you pick the channels; Maps serves only when a non-affiliated location extension is enabled. | Not seen on screen | 2026-12-05 | F488, F489 |
| Countries and territories (Shopping) | Not stated | All countries and territories | Not stated | With all countries and territories selected, the campaign shows ads only in countries where the products are sold. | Not seen on screen | 2026-12-05 | F490 |
| CTV opt-in and TV screens (device targeting) | Device targeting settings | — | Not stated | Opt in to CTV and include TV screens to use QR codes; do not opt out of CTV for Demand Gen product feeds with QR codes. | Not seen on screen | 2026-12-05 | F491, F492 |
| Demand Gen channel controls | Not stated | YouTube; Discover; Gmail; Google Display Network | Not stated | Chooses where Demand Gen ads appear; you can opt out of the Google Display Network at any time. | Not seen on screen | 2026-12-05 | F493–F495 |
| Demand Gen channel placement | Not stated | YouTube Shorts | Not stated | Chooses which Demand Gen channel ads show on, such as YouTube Shorts only. | Not seen on screen | 2026-12-05 | F496 |
| Demographic exclusions | Campaign settings > More/Other settings | — | Not stated | Lets you exclude demographic groups from the campaign. | Not seen on screen | 2026-12-05 | F497 |
| Demographic targeting | Demographics module | — | Not stated | Changed by selecting the relevant demographic tab in the Demographics module and editing it. | Not seen on screen | 2026-12-05 | F498 |
| Demographic targeting (Target frequency) | Audience section | — | Not stated | Lets you select age and gender demographic targeting for Target frequency campaigns. | Not seen on screen | 2026-12-05 | F499 |
| Device bids (Hotel campaign) | Not stated | — | Not stated | Device bids can be adjusted after the campaign is created. | Not seen on screen | 2026-12-05 | F500 |
| Device targeting (Display Network Only - All features) | Settings tab | — | Not stated | Sets device targeting for display text, image or video ads in this campaign type. | Not seen on screen | 2026-12-05 | F501 |
| Device targeting (Performance Max) | Not stated | Computers; Mobile phones; Tablets; TV screens | Not stated | Chooses which device types the campaign can reach. | Not seen on screen | 2026-12-05 | F502 |
| Device targeting (Video) | Not stated | — | All eligible devices | Video ads show on all eligible devices by default. | Not seen on screen | 2026-12-05 | F503 |
| Devices (Hotel campaign) | Not stated | — | All devices | Hotel campaign ads show on all devices unless you change this. | Not seen on screen | 2026-12-05 | F500, F504 |
| Discover Feed | Not stated | — | Not stated | May need to be enabled in the settings when channel controls are used. | Not seen on screen | 2026-12-05 | F505 |
| Display Network opt-out (Smart campaigns) | Not stated | — | Not stated | Smart campaigns can be opted out of the Display Network through an opt-out form; requests are typically processed weekly. | Not seen on screen | 2026-12-05 | F506, F507 |
| Display Select (Search Network campaigns) | Not stated | — | Not stated | Image ads need the campaign opted into Display Network only or into Search Network with Display Select. | Not seen on screen | 2026-12-05 | F508 |
| DSA language setting | Not stated | — | Not stated | Must match the page language, or Dynamic Search Ads cannot serve. | Not seen on screen | 2026-12-05 | F509 |
| Dynamic ads drop-down (prospecting in remarketing) | Not stated | No data feed | No data feed | Chooses the data feed for dynamic ads when prospecting is added to a remarketing campaign. | Not seen on screen | 2026-12-05 | F510 |
| Dynamic remarketing (Display campaign option) | Not stated | — | Not stated | Shows ads to past website or app visitors and includes products they viewed. | Not seen on screen | 2026-12-05 | F511 |
| Final URL expansion | Not stated | Off; On | Not stated | Keeping it on maximizes reach and conversions on relevant search queries. | Not seen on screen | 2026-12-05 | F512, F513 |
| Final URL expansion (Performance Max) | Performance Max settings | On; Off | On | Turns Final URL expansion on or off at campaign level; it is recommended when text customization is on, and turning it off is marked not recommended. | Not seen on screen | 2026-12-05 | F514–F526 |
| Final URL expansion (Search) | Campaign settings | On; Off | Not stated | Lets AI Max send ads to URLs beyond your chosen pages; turn it off to keep pinned Responsive Search Ad assets always in use. | Not seen on screen | 2026-12-05 | F527–F532 |
| Frequency cap basis (Video campaign) | Not stated | Impressions; Views; Impressions and views | Not stated | Sets whether the frequency cap counts impressions, views or both, over selected time intervals. | Not seen on screen | 2026-12-05 | F533, F534 |
| Frequency management (Display) | Campaign's Additional settings > Frequency management | Optimize how often ads show; Manual frequency cap | Not stated | Lets Google Ads optimize how often Display ads show, or sets a manual cap at campaign, ad group or ad level; Google recommends optimizing. | Not seen on screen | 2026-12-05 | F535–F538 |
| Google video partners (Demand Gen) | Not stated | On | Off | Decides whether Demand Gen campaigns reach Google video partners; it is off by default and must be turned on in setup. | Not seen on screen | 2026-12-05 | F539, F540 |
| Google video partners (video campaigns) | Not stated | — | Not stated | Enabling it in campaign settings helps video campaigns capture more conversions efficiently. | Not seen on screen | 2026-12-05 | F541 |
| Household income exclusions | Not stated | — | Not stated | Excludes household income groups; this beta feature is only available to select advertisers. | Not seen on screen | 2026-12-05 | F542 |
| Include Google Display Network (Search) | Networks section > View network settings | — | Not stated | When selected, adds Display Expansion so Search campaign ads can also run on the Display Network. | Not seen on screen | 2026-12-05 | F543, F544 |
| Inventory channels (Demand Gen) | Not stated | YouTube; Google video partners; Discover; Gmail | Not stated | Demand Gen inventory includes these channels; Google video partners can be opted out of. | Not seen on screen | 2026-12-05 | F545 |
| Inventory channels (Video Action Campaigns) | Not stated | YouTube; Google video partners | Not stated | Video Action Campaigns have only YouTube and Google video partners as inventory. | Not seen on screen | 2026-12-05 | F545 |
| IP exclusions | Campaign settings > Additional settings > IP exclusions | — | Not stated | Added under the Additional settings section of campaign settings. | Not seen on screen | 2026-12-05 | F546 |
| Language (campaign setup) | Not stated | — | Not stated | Google Ads does not translate ads, so choose the correct languages during campaign setup. | Not seen on screen | 2026-12-05 | F547 |
| Language and location setting level | Not stated | — | Not stated | Cannot be changed once a Demand Gen campaign is set live. | Not seen on screen | 2026-12-05 | F548 |
| Language targeting | Not stated | — | Not stated | Sets the campaign languages; ads should be written in them, and the domain and campaign language settings must match for Dynamic Ad Target. | Not seen on screen | 2026-12-05 | F549, F550 |
| Languages | Campaign settings > Languages dropdown | — | Not stated | Chooses the languages your customers speak; several can be selected to show ads to specific customer sets. | Not seen on screen | 2026-12-05 | F551, F552 |
| Languages (base campaign) | Not stated | — | All languages | Removing all languages from the base campaign makes it target all languages by default. | Not seen on screen | 2026-12-05 | F553 |
| Live sports content targeting (YouTube) | Not stated | — | Not stated | Chooses which live sports content to target and excludes content that does not fit the brand. | Not seen on screen | 2026-12-05 | F554 |
| Location exclusion option | Campaign settings menu > Locations section | Presence | Presence | Excludes people likely to be located in excluded areas; Presence or Interest is no longer allowed for exclusions on Search, Display, Performance Max or Shopping. | Not seen on screen | 2026-12-05 | F555, F556 |
| Location exclusions (store goal campaigns) | Campaign settings tab | Zip code; State; Country | Not stated | Locations can still be excluded by zip code, state or country without affecting the chosen store locations. | Not seen on screen | 2026-12-05 | F557 |
| Location group | Not stated | No location assets; All locations | Account-level location group | Chooses which locations a campaign or ad group uses; an empty group behaves like No location assets. | Not seen on screen | 2026-12-05 | F558–F561 |
| Location options | Not stated | presence-only targeting; Physical location; Locations of interest; Both; Presence | Physical location and/or location of interest | Targets only people who are in, or regularly in, the targeted locations, so ads do not serve outside them. | Not seen on screen | 2026-12-05 | F562–F571 |
| Location options (Demand Gen) | Campaign settings menu > Locations section | Location of presence; Location of interest | Location of presence and location of interest | Sets whether Demand Gen ads reach people present in or interested in targeted locations; these are the recommended defaults. | Not seen on screen | 2026-12-05 | F572–F575 |
| Location options (holdback campaigns) | Not stated | Presence | Not stated | Set to Presence to prevent location leakage in holdback campaigns. | Not seen on screen | 2026-12-05 | F576 |
| Location options (Performance Max) | Not stated | Presence or interest | Not stated | A recommended location option that includes people interested in your locations, not only people physically there. | Not seen on screen | 2026-12-05 | F577 |
| Location options (Search) | Not stated | Presence | Not stated | Set to Presence so ads reach the right audience when location targeting is restrictive. | Not seen on screen | 2026-12-05 | F578 |
| Location options (Search, Display, Shopping) | Campaign settings menu > Locations section | Presence or Interest; Presence | Presence or Interest | Chooses whether ads reach people present in, or interested in, targeted locations; the Presence or Interest default cannot be opted out of. | Not seen on screen | 2026-12-05 | F454, F555, F574, F579–F584 |
| Location targeting | Not stated | — | Not stated | Location targeting settings can be changed at any time. | Not seen on screen | 2026-12-05 | F585 |
| Locations | Audiences, keywords, and content dropdown menu | countries; areas such as cities or territories; a radius around a location | Not stated | Lets advertisers choose the countries, areas or radius around a location where ads can show. | Not seen on screen | 2026-12-05 | F586, F587 |
| Locations (Hotel campaign) | Not stated | — | Not stated | Limits where hotel campaign ads show to specific user locations. | Not seen on screen | 2026-12-05 | F588 |
| Locations (other location, Include or Exclude) | Not stated | Include; Exclude | Not stated | Adds a location that is not in the list by name, then sets it to include or exclude. | Not seen on screen | 2026-12-05 | F589 |
| Locations of interest (AI Max) | Not stated | — | Not stated | Locations of interest can be used only after AI Max settings are enabled. | Not seen on screen | 2026-12-05 | F590 |
| Mobile and tablet device targeting | Settings tab > Advanced settings > Device section | — | Not stated | Sets device targeting for mobile and tablet devices. | Not seen on screen | 2026-12-05 | F591 |
| Mobile device eligibility | Not stated | — | Not stated | New campaigns and text ads are automatically eligible to run on most mobile devices. | Not seen on screen | 2026-12-05 | F592 |
| Network and Devices settings (Travel) | Target Settings page of a Travel campaign | — | Not stated | These settings must not be selected on the Target Settings page of a Travel campaign. | Not seen on screen | 2026-12-05 | F593 |
| Networks | Account or campaign settings | Opt in; Search Network; Display Network; Both | Entire network | Opt in or out of networks; new campaigns show ads across the entire network by default. | Not seen on screen | 2026-12-05 | F438, F508, F594, F595 |
| Networks (Google TV) | Networks dropdown | Google TV | Not stated | Checking Google TV adds Google TV to the campaign's networks. | Not seen on screen | 2026-12-05 | F596 |
| Networks (Search campaigns) | Not stated | Google search; Search partners; Google display ads | Not stated | Chooses whether Search campaign ads show on Google search, search partners and Google display ads. | Not seen on screen | 2026-12-05 | F597 |
| Networks (Search) | Campaign settings | Google Search Network; Include Google search partners | Not stated | Chooses whether ads show only on Google Search or also on search partner websites. | Not seen on screen | 2026-12-05 | F598–F602 |
| Networks (Search, Video, Shopping) | Campaigns menu > Settings > Networks | — | Not stated | Controls where the ad can appear for Search, Video and Shopping campaigns. | Not seen on screen | 2026-12-05 | F603–F605 |
| Networks (Shopping campaign) | Not stated | — | Google Search Network and Google search partners | Shopping campaigns show ads on the Google Search Network and Google search partners by default. | Not seen on screen | 2026-12-05 | F606 |
| Networks (Video reach) | Not stated | — | Not stated | Video reach campaigns automatically select YouTube and Google TV as networks. | Not seen on screen | 2026-12-05 | F607 |
| Optimized targeting | Not stated | On | Not stated | Turning it on lets targeting widen when audience selections are too narrow; selections can still be removed or edited. | Not seen on screen | 2026-12-05 | F608 |
| Optimized targeting (video campaigns) | Not stated | — | Not stated | Staying opted in lets audience targeting work on iOS when paired with a similar segment in the campaign. | Not seen on screen | 2026-12-05 | F609 |
| Pay-per-lead locations | Campaigns menu > Settings | — | Not stated | Sets the locations a pay-per-lead campaign uses. | Not seen on screen | 2026-12-05 | F610 |
| Radius location target | Not stated | — | Not stated | Sets a radius around a location, with the unit of measurement chosen from a drop-down. | Not seen on screen | 2026-12-05 | F611 |
| Regional targeting by Advanced search | Not stated | Enter another location; Advanced search | Not stated | To target a country's regions, enter all of the regions for that country under Advanced search. | Not seen on screen | 2026-12-05 | F612 |
| Set specific targeting for devices (Gmail) | Settings > Devices | — | Not stated | Lets you set device targeting to exclude Gmail apps. | Not seen on screen | 2026-12-05 | F613 |
| Site exclusions | Account or campaign settings | — | Not stated | Lets you exclude sites from where ads can show. | Not seen on screen | 2026-12-05 | F438 |
| Subdomain targeting (Dynamic Search Ads) | Dynamic Search Ads campaign settings | — | Not stated | A subdomain is targeted by adding it in the Dynamic Search Ad campaign settings. | Not seen on screen | 2026-12-05 | F614 |
| Target entire country (advanced option) | Not stated | — | Not stated | Advanced option that requires Target by physical location to be selected first. | Not seen on screen | 2026-12-05 | F615 |
| Target frequency period | Not stated | Weekly; Monthly | Not stated | Drop-down sets a weekly or monthly frequency for Target frequency campaigns. | Not seen on screen | 2026-12-05 | F616 |
| Target language | Campaign settings | — | Not stated | Sets the languages the ads target; advisers suggest selecting all languages so website visitors can be reached. | Not seen on screen | 2026-12-05 | F617, F618 |
| Targeting | Not stated | Automated | Not stated | Google recommends Automated targeting so machine learning can find the greatest reach. | Not seen on screen | 2026-12-05 | F619 |
| Targeting optimization | Display Network tab > +Targeting | — | Not stated | Sets the Targeting optimization option for Display targeting. | Not seen on screen | 2026-12-05 | F620 |
| Targeting settings (pay-per-lead) | Campaign settings | — | Not stated | Can be edited at any time in campaign settings. | Not seen on screen | 2026-12-05 | F621 |
| Travel start day (hotel campaigns) | Not stated | — | Not stated | Sets the travel start day rule based on the guest's arrival weekday, and allows multiple selections. | Not seen on screen | 2026-12-05 | F622 |
| Video partners network | Not stated | — | Not stated | Google recommends keeping it selected to expand reach beyond YouTube. | Not seen on screen | 2026-12-05 | F623 |
| Video partners on the Display Network | Not stated | — | Not stated | If it is selected and only Google Display Network placements are added, ads may still show on YouTube. | Not seen on screen | 2026-12-05 | F624 |
| YouTube TV inventory in YouTube Select lineups | Not stated | — | Included | YouTube TV inventory is included by default in YouTube Select run-of-lineups and content lineups at no extra charge. | Not seen on screen | 2026-12-05 | F625 |

### Campaign: Budget and bidding

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad buying method (Video reach) | Not stated | Auction; Reservation | Not stated | Chooses whether Video reach ads are bought by auction or by reservation. | Not seen on screen | 2026-12-05 | F626 |
| Advance bid adjustments | Advance bid adjustments | — | Not stated | Bid adjustments are changed by selecting the specific campaign under Advance bid adjustments. | Not seen on screen | 2026-12-05 | F627 |
| Allow Smart Bidding to explore new traffic | Campaign Settings | On; Off | Not stated | Lets Smart Bidding explore new traffic and bid higher on some segments; unchecking it turns exploration off. | Not seen on screen | 2026-12-05 | F628–F634 |
| Average daily budget | Not stated | Recommended amount; Custom amount | Not stated | Sets the campaign's average daily budget, which can be changed at any time, using a recommended or custom amount. | Not seen on screen | 2026-12-05 | F635–F638 |
| Average daily budget (pay-per-lead) | Campaign settings > Budget | — | Not stated | Sets the average daily budget of a pay-per-lead campaign, edited through the Budget option. | Not seen on screen | 2026-12-05 | F639 |
| Bid for new vs existing customers (Shopping) | Not stated | — | Not stated | Sets whether campaigns bid differently for new and existing customers. | Not seen on screen | 2026-12-05 | F640 |
| Bid goal funnel stage | Not stated | — | Not stated | Choose one lead-to-sale funnel stage as the bid goal, with a short conversion delay and enough monthly conversions. | Not seen on screen | 2026-12-05 | F641 |
| Bid higher for new customers than existing customers | Not stated | — | Not stated | Lets bids for new customers be higher than for existing customers; offered only with Max conversion value or target ROAS. | Not seen on screen | 2026-12-05 | F642 |
| Bid higher setting (loyalty members) | Not stated | — | Not stated | Lets the campaign bid more competitively to show ads to loyalty program members. | Not seen on screen | 2026-12-05 | F643, F644 |
| Bid limits (Target CPA) | Not stated | — | Not stated | Bid limits on Target CPA are not recommended because they can restrict automatic optimization; they apply only to portfolio strategies in Search Network auctions. | Not seen on screen | 2026-12-17 | F645 |
| Bid limits (Target ROAS) | Not stated | — | Not stated | Bid limits with Target ROAS are not recommended because they restrict AI bid optimization. | Not seen on screen | 2026-12-05 | F646 |
| Bid strategy | Not stated | Maximize conversion value; Target ROAS; Maximize Clicks; Manual CPC; Enhanced CPC; Target Impression Share; CPA bidding | Not stated | Chooses how bids are set; selecting Manual CPC sets a default max. CPC bid automatically, and CPA bidding needs conversion tracking. | Not seen on screen | 2026-12-05 | F647–F655 |
| Bid strategy (App campaign) | Not stated | Target cost per install; Target cost per action; Target return on ad spend | Not stated | Bid options shown depend on the campaign settings for App campaigns. | Not seen on screen | 2026-12-05 | F656 |
| Bid strategy (Call campaigns) | Not stated | — | maximize clicks | Sets the bid strategy for call campaigns; the default is maximize clicks, which means calls. | Not seen on screen | 2026-12-05 | F657 |
| Bid strategy (Demand Gen) | Not stated | Clicks; Conversions; Conversion Value; Maximize conversions; Target CPA; Maximize conversion value; Target ROAS; Maximize clicks; Omnichannel Bidding | Not stated | Chooses the bidding approach for a Demand Gen campaign. | Not seen on screen | 2026-12-05 | F658, F659 |
| Bid strategy (Display) | Not stated | Smart Bidding (Target CPA, Maximize conversions); automated (Maximize clicks, Viewable CPM); manual (Manual CPC); Target CPA; Maximize clicks; Maximize conversions; Viewable CPM | Not stated | Sets the manual bidding strategy for Display; Viewable CPM can be chosen only with CPM bidding on a Display Network only campaign. | Not seen on screen | 2026-12-05 | F660–F663 |
| Bid strategy (no conversion tracking) | Not stated | Maximize clicks | Not stated | Automated bidding stays available without conversion tracking, with Maximize clicks as the option. | Not seen on screen | 2026-12-05 | F664 |
| Bid strategy (pay-per-lead Performance Max) | Not stated | — | MaximizeConversions | Sets the bidding strategy for pay-per-lead Performance Max campaigns; MaximizeConversions is the default. | Not seen on screen | 2026-12-05 | F665 |
| Bid strategy (pay-per-lead) | Not stated | — | Maximize Conversions | Sets the bidding strategy for pay-per-lead campaigns; Maximize Conversions is the default. | Not seen on screen | 2026-12-05 | F666, F667 |
| Bid strategy (Target CPA) | Bidding settings > bid strategy drop-down menu | Target CPA | Not stated | Switches the bid strategy to Target CPA; conversion tracking must be enabled first. | Not seen on screen | 2026-12-05 | F668, F669 |
| Bid strategy (Video campaign) | Video campaign settings | Manual CPV | Not stated | Lets you change the video campaign bid strategy to Manual CPV. | Not seen on screen | 2026-12-05 | F670 |
| Bid strategy (Video views) | Bid strategy section | Target CPV | Not stated | Sets the average amount you are willing to pay per view. | Not seen on screen | 2026-12-05 | F671 |
| Bid strategy choice | Not stated | Manual CPC; Smart Bidding | Not stated | Manual CPC is the option to choose if you do not want Smart Bidding; Smart Bidding can be turned on without prior data. | Not seen on screen | 2026-12-05 | F672–F674 |
| Bid strategy scope (standard or portfolio) | Not stated | Standard; Portfolio | Not stated | Chooses whether a bid strategy applies to one campaign or to several; portfolio is the recommended option. | Not seen on screen | 2026-12-05 | F675 |
| Bid strategy type | Not stated | Target CPA; Target ROAS; Maximize conversions; Maximize conversion value | Not stated | From June 2026, Target CPA and Target ROAS appear as standalone options, separate from the maximize strategies. | Not seen on screen | 2026-12-17 | F676–F679 |
| Bidding (commissions per stay) | Bid settings > Bidding | Commission | Not stated | Chooses commission-based bidding for per-stay hotel campaigns; billing must be enabled in Hotel Center. | Not seen on screen | 2026-12-05 | F680, F681 |
| Bidding strategy | Not stated | Smart Bidding; Manual CPC | Not stated | Choose Manual CPC as the bidding strategy if you do not want Smart Bidding. | Not seen on screen | 2026-12-05 | F682 |
| Billing per conversion at Target CPA | Not stated | — | Not stated | Eligible Target CPA advertisers can choose per-conversion billing at their target instead of per-click billing. | Not seen on screen | 2026-12-05 | F683 |
| Budget | Campaigns tab | — | Not stated | Can be changed for several campaigns at once on the Campaigns tab. | Not seen on screen | 2026-12-05 | F454, F455 |
| Budget options percentage slider | Budget options dropdown | — | Not stated | Previews how metrics change at different budget percentages. | Not seen on screen | 2026-12-05 | F684, F685 |
| Budget type (hotel campaigns) | Not stated | Average daily budget; Campaign total budget | Not stated | Chooses a daily spend or a total spend over the whole campaign. | Not seen on screen | 2026-12-05 | F686 |
| Campaign cost model (CPM or CPC) | Not stated | Cost-per-thousand-impressions; Cost-per-click | Not stated | Per-impression pricing lets you prioritise impressions instead of paying per click. | Not seen on screen | 2026-12-05 | F687 |
| Campaign-wide fixed bid | Not stated | — | Not stated | Applying it sets all ad group default bids to one value and erases keyword-level bids. | Not seen on screen | 2026-12-05 | F688 |
| Channel Prioritization | Not stated | Assign priority tiers; Account-level defaults | Not stated | Sets priority tiers for Google Display Network, or leaves the account-level defaults in place. | Not seen on screen | 2026-12-05 | F689 |
| Commission (per stay) bidding | Not stated | — | Not stated | Charges only when a traveler completes a stay; available only to select partners and needs no minimum conversions to enable. | Not seen on screen | 2026-12-05 | F690, F691 |
| Commission rate (percent of booking value) | Bid Settings | — | Not stated | Sets the partner commission rate as a percent of booking value; commissions bidding starts after it is set. | Not seen on screen | 2026-12-05 | F692 |
| Customer acquisition bidding option | Not stated | Bid higher for new customers; Only bid for new customers | Not stated | Only bid for new customers gives exclusive bidding and must be checked; Bid higher does not limit campaign reach. | Not seen on screen | 2026-12-05 | F693, F694 |
| Customer acquisition preference | Not stated | — | Bids equally for new and existing customers | Can make new or lapsed customers worth more in bidding. | Not seen on screen | 2026-12-05 | F695 |
| Daily budget | Not stated | — | Not stated | Sets how much a campaign can spend per day; if it is used up or set to zero, an enabled campaign stops delivering ads. | Not seen on screen | 2026-12-05 | F696, F697 |
| Daily budget (Demand Gen) | Budget Panel | Low; Medium; High | Not stated | Budget Panel shows up to three daily budget suggestions based on campaign settings and account history. | Not seen on screen | 2026-12-05 | F698 |
| Daily budget (Performance Max) | Not stated | — | Not stated | Sets the average daily budget, which can be changed at any time; Google advises at least 3 times the CPA or cost per conversion. | Not seen on screen | 2026-12-05 | F699–F701 |
| Daily spend target (Performance Max) | Not stated | — | Not stated | Lets you set daily spend targets for a Performance Max campaign. | Not seen on screen | 2026-12-05 | F702 |
| Default bid strategy (Loja Integrada Performance Max) | Not stated | Maximize conversion value | Maximize conversion value | Sets the bid strategy that the Loja Integrada campaign setup starts with. | Not seen on screen | 2026-12-05 | F703 |
| Delivery method | Campaigns tab | — | Not stated | Can be changed for several campaigns at once on the Campaigns tab. | Not seen on screen | 2026-12-05 | F454, F455 |
| Demand Gen bid strategy (pre-fill) | Not stated | — | Same bidding strategy as the reference Performance Max campaign | Generally sets the Demand Gen bid strategy to match the chosen Performance Max campaign. | Not seen on screen | 2026-12-05 | F704 |
| Display bid option (target CPA or pay-per-click) | Not stated | target cost-per-action (CPA); pay-per-click | Not stated | Display Campaign Optimizer and Conversion Optimizer can manage bids to a target CPA, and pay-per-click is also an option. | Not seen on screen | 2026-12-05 | F705 |
| Display Expansion budget split | Not stated | Account-level defaults; Campaign-level overrides | Not stated | Controls how Display Expansion spend is split from the overall campaign budget. | Not seen on screen | 2026-12-05 | F706 |
| Enhanced CPC | Bidding settings | On | Not stated | Turns on enhanced CPC from manual CPC bidding; conversion tracking must be enabled on the campaign first. | Not seen on screen | 2026-12-05 | F707, F708 |
| Enhanced CPC (hotel campaign) | Bid Settings | — | Not stated | Checking the box helps increase conversions; conversion tracking must be enabled on the campaign to use it. | Not seen on screen | 2026-12-05 | F709–F711 |
| Enhanced CPC (Hotel) | Not stated | — | Not stated | Hotel campaigns using Manual CPC or CPC% can use Enhanced CPC, but Commissions campaigns cannot; it needs conversion tracking. | Not seen on screen | 2026-12-17 | F712 |
| Extra daily budget (promotion) | Not stated | — | Not stated | Not available for campaigns that use a campaign total budget. | Not seen on screen | 2026-12-05 | F713 |
| Hotel bidding strategy | Not stated | Manual CPC (fixed); CPC% | Not stated | Chooses the hotel bid method, selected at campaign level. | Not seen on screen | 2026-12-05 | F714 |
| Increase budget | Not stated | — | Not stated | Adds budget to constrained campaigns without reducing any existing campaign budget. | Not seen on screen | 2026-12-05 | F715 |
| Install volume tracking event | Not stated | GA4 event | Not stated | Selects the GA4 event used to measure installs in campaign bidding. | Not seen on screen | 2026-12-05 | F716 |
| Local customer optimization toggle | Settings > Budget and bidding optimization section | On; Off | Not stated | Turns on local customer optimization for a Performance Max store goals campaign; it must be off before adding an online conversion goal. | Not seen on screen | 2026-12-05 | F717–F721 |
| Maximize conversion value bidding (Demand Gen) | Not stated | — | Not stated | Can be selected for Demand Gen only after the campaign meets the minimum conversions; otherwise it cannot be selected. | Not seen on screen | 2026-12-05 | F722 |
| Maximize conversions bid strategy | Not stated | — | Not stated | Can be created from a new campaign, from campaign settings, or from the Shared library Bid strategies page. | Not seen on screen | 2026-12-05 | F723, F724 |
| Only bid for new customers | Not stated | — | Not stated | Limits ads to new customers, regardless of the bid strategy. | Not seen on screen | 2026-12-05 | F725 |
| Optimization goal | Not stated | — | Not stated | Sets what the campaign optimizes for; it should match business objectives. | Not seen on screen | 2026-12-05 | F650 |
| Optimization metric (Performance Max) | Not stated | conversion value; conversions | Not stated | Sets whether the campaign optimizes for conversion value or for conversions. | Not seen on screen | 2026-12-05 | F726, F727 |
| Optional ROAS or CPA target (Performance Max) | Not stated | — | Not stated | Lets you set an optional ROAS or CPA target for a Performance Max campaign. | Not seen on screen | 2026-12-05 | F728 |
| Pay for | Campaign setup | Conversions | Not stated | Under Pay for, select Conversions. | Not seen on screen | 2026-12-05 | F729 |
| Pay per conversion (Display bid option) | Not stated | — | Not stated | A Display-only bid option, available only if the campaign is eligible. | Not seen on screen | 2026-12-05 | F730 |
| Pay-for-conversions (Target CPA) | Not stated | pay-for-conversions | Not stated | Choosing pay-for-conversions reduces fluctuations in the Target CPA target. | Not seen on screen | 2026-12-05 | F731 |
| Pay-per-lead bidding | Campaigns menu > Settings | — | Not stated | Sets the bidding for a pay-per-lead campaign. | Not seen on screen | 2026-12-05 | F610 |
| Pay-per-lead budget | Campaigns menu > Settings | — | Not stated | Sets the budget for a pay-per-lead campaign. | Not seen on screen | 2026-12-05 | F610 |
| Performance objective | Not stated | max conversions; max conversion value; target CPA; target ROAS; target IS | Not stated | Lets you set the performance goal yourself, overriding the strategy the system inferred. | Not seen on screen | 2026-12-05 | F732 |
| ROAS tolerance (Smart Bidding Exploration) | Campaign Settings | — | Not stated | Sets how much lower the target ROAS can go with exploration, from 5% to 30%; start with 10% when enabling. | Not seen on screen | 2026-12-05 | F628, F632, F733 |
| Shared budget amount | Not stated | — | Not stated | Required when creating a portfolio bid strategy; pre-fills with the sum of campaign budgets when campaigns are selected first. | Not seen on screen | 2026-12-05 | F734, F735 |
| Smart Bidding Exploration | Not stated | On | Not stated | Raises bids selectively on specific traffic slices by accepting a lower Target ROAS tolerance, unlike uniform manual Target ROAS changes. | Not seen on screen | 2026-12-05 | F736–F738 |
| Smart Bidding strategy | Not stated | Target CPA | Not stated | Target CPA maximizes customer actions for your budget; create the strategy with the plus button. | Not seen on screen | 2026-12-05 | F739, F740 |
| Smart campaign budget | Budget card > Edit | Google recommended budget; Enter your own | Not stated | Sets the Smart campaign budget to Google's recommended amount or to your own amount. | Not seen on screen | 2026-12-05 | F741, F742 |
| Target cost per action (Maximize conversions) | Campaign setup > Bidding section | — | Not stated | Checkbox that sets a target cost per action alongside Automatically maximize conversions. | Not seen on screen | 2026-12-05 | F724 |
| Target cost per click (Demand Gen) | Not stated | — | Not stated | Shown only when the campaign goal is Clicks. | Not seen on screen | 2026-12-05 | F743 |
| Target CPA (bid strategy) | Not stated | — | Not stated | Sets the cost per acquisition the bid strategy aims for; the page suggests lowering the target or choosing a custom one to match goals. | Not seen on screen | 2026-12-17 | F744 |
| Target CPA (in-app actions) | Not stated | — | Not stated | Sets the target cost per action; Google recommends matching it to the value of the in-app actions being optimized. | Not seen on screen | 2026-12-05 | F745 |
| Target CPA or ROAS (Demand Gen) | Not stated | — | Not stated | Google recommends setting social-like CPA or ROAS targets for Demand Gen campaigns. | Not seen on screen | 2026-12-05 | F746 |
| Target CPA target | Not stated | — | Not stated | Sets the average cost per conversion that Target CPA bidding aims for; individual conversions may cost more or less. | Not seen on screen | 2026-12-17 | F747 |
| Target impression share percentage | Not stated | — | Not stated | Sets the share of auctions the system tries to show the ad in, for example 100%. | Not seen on screen | 2026-12-05 | F748 |
| Target Impression Share placement | Not stated | Top of the page; Absolute top of the page; Top; Absolute top; Anywhere | Not stated | Sets the page position the Target Impression Share bid strategy aims for, the top or absolute top of the page. | Not seen on screen | 2026-12-05 | F749, F750 |
| Target ROAS | Not stated | — | Not stated | Set using historical 30-day ROAS as a benchmark; check conversion goals before enabling value-based bidding. | Not seen on screen | 2026-12-05 | F751, F752 |
| Target ROAS (bid strategy) | Not stated | — | Not stated | Sets the return on ad spend goal used when Target ROAS is selected as the bid strategy. | Not seen on screen | 2026-12-05 | F753 |
| Target ROAS (tROAS) value | Not stated | — | Not stated | Benchmark for setting it is the campaign's ROAS (conv. value / cost) over the previous month. | Not seen on screen | 2026-12-05 | F754 |
| Target ROAS percentage | Not stated | — | Not stated | Sets the target return on ad spend that bidding aims for; Google suggests a value below the campaign's last 30-day ROAS when switching. | Not seen on screen | 2026-12-05 | F647, F755 |
| Target ROAS target | Not stated | — | Not stated | Sets the return-on-ad-spend goal for Target ROAS; set it only after reporting enough conversion value, and a target set too high can keep average ROAS below target. | Not seen on screen | 2026-12-05 | F756–F758 |
| Third-party event in campaign bidding | campaign bidding settings | — | Not stated | Lets you remove a third-party event and add a GA4 event for campaign bidding. | Not seen on screen | 2026-12-05 | F759 |
| Timeframe bid adjustments | Not stated | — | Not stated | Can be selected only for campaigns or ad groups that use manual bid strategies. | Not seen on screen | 2026-12-05 | F760 |
| Use a portfolio strategy (Google Ads app) | Google Ads app | Use a portfolio strategy | Not stated | Selects a portfolio bid strategy in the app; a portfolio strategy must already exist first. | Not seen on screen | 2026-12-05 | F761, F762 |
| Use a shared budget with this portfolio bid strategy | Portfolio strategy settings | — | Not stated | Unchecking it unlinks the shared budget, so campaigns can be added or removed directly from the budget. | Not seen on screen | 2026-12-05 | F763–F765 |
| Use campaign-level channel settings | Campaign Settings | Use campaign-level settings; Account default channel settings | Not stated | Overrides the account channel defaults for one campaign; the campaign can switch back to account defaults at any time. | Not seen on screen | 2026-12-05 | F766–F769 |
| View-through lookback window (App) | Not stated | — | 24 hours | Sets the default view-through lookback window for App campaigns. | Not seen on screen | 2026-12-05 | F770 |
| VTC optimized bidding (Demand Gen) | Include view-through conversions under the Conversions Optimization dropdown | On; Off | Off | Counts view-through conversions as biddable conversions; can be turned on or off while building or editing a campaign. | Not seen on screen | 2026-12-05 | F771–F776 |
| VTC optimized bidding (new Demand Gen campaigns) | Not stated | On | On | Newly created Demand Gen campaigns start with view-through conversion optimization on. | Not seen on screen | 2026-12-05 | F777 |

### Campaign: Campaign setup

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad rotation | Campaigns tab | Do not optimize: Rotate ads indefinitely; Rotate-evenly | Not stated | Sets how ads rotate; rotate-evenly settings enter ads into auctions evenly, but ads may still not rotate evenly. | Not seen on screen | 2026-12-05 | F454, F455, F778, F779 |
| Advertising objective | Not stated | Leads; Local store visits and promotions | Not stated | Leads shows only the lead form; Local store visits and promotions enables local customer optimization on a new Performance Max campaign. | Not seen on screen | 2026-12-05 | F780, F781 |
| AI Max (Search for travel) | Not stated | On | Not stated | Turning AI Max on, with a chosen data feed, lets a Search campaign for travel run hotel formats. | Not seen on screen | 2026-12-05 | F782, F783 |
| AI Max (Search) | Not stated | On; Off | On | Turns AI Max on or off for the campaign; turning it off disables its features, and turning it back on restores earlier settings. | Not seen on screen | 2026-12-05 | F784–F788 |
| Bidding goal (Waze ads for store goals) | Not stated | Store visits; Store sales; Local actions (directions) | Not stated | Waze store-goal campaigns bid on these goals, and only in select markets. | Not seen on screen | 2026-12-05 | F789 |
| Bulk edit campaigns (Edit) | Bulk mode | Enable; Pause; Remove | Not stated | Applies one status change to several selected campaigns at once; the top checkbox selects all campaigns in bulk mode. | Not seen on screen | 2026-12-05 | F790–F792 |
| Business Profile to advertise | Not stated | — | Not stated | With several verified profiles, chooses which Business Profile to advertise; selecting it creates an account-level link. | Not seen on screen | 2026-12-05 | F793, F794 |
| Campaign defaults (new Display campaigns) | Not stated | — | Suggested settings | New Display campaigns default to suggested settings that include AI capabilities; Smart Display settings can be replicated with new-campaign defaults. | Not seen on screen | 2026-12-05 | F795, F796 |
| Campaign end date | Campaigns tab | — | No end date | Sets when a campaign stops; by default a campaign has no end date and can run indefinitely. | Not seen on screen | 2026-12-05 | F454, F455, F797 |
| Campaign goal | Not stated | — | Not stated | Each campaign has one goal that guides its settings options; Performance Max can be chosen for store or omnichannel goals. | Not seen on screen | 2026-12-05 | F798, F799 |
| Campaign goal (Demand Gen) | Not stated | Clicks | Maximize clicks | Sets what a Demand Gen campaign aims for; by default it aims to maximize clicks. | Not seen on screen | 2026-12-05 | F743, F800 |
| Campaign goal for non-skippable in-stream ads | Not stated | Brand awareness and reach | Not stated | Non-skippable in-stream ads can be used only when this campaign goal is selected. | Not seen on screen | 2026-12-05 | F801 |
| Campaign goal option (Search) | Not stated | Messages from your ads | Not stated | Selects the messages goal for a Search campaign. | Not seen on screen | 2026-12-05 | F802 |
| Campaign name, goal, languages and bidding | Campaign overview > Settings tab | — | Not stated | Changes these campaign settings from the Settings tab on the campaign overview screen. | Not seen on screen | 2026-12-05 | F803 |
| Campaign objective | Not stated | Sales; Leads; Website traffic; Local store visits and promotions; creating a campaign without goal guidance | Not stated | Chooses the objective a new campaign is built around; store goals use Local store visits and promotions. | Not seen on screen | 2026-12-05 | F804–F806 |
| Campaign objective (Leads) | Not stated | Leads | Not stated | Choose Leads as the objective, then focus on goals such as qualified lead or request quote. | Not seen on screen | 2026-12-05 | F807 |
| Campaign objective (Performance Max) | Not stated | Sales; Leads; Website traffic; Local store visits and promotions; Create a campaign without a goal's guidance; Create a goal without guidance | Not stated | Sets the campaign goal; Sales is recommended as a best practice, and choosing no-goal guidance skips goal guidance. | Not seen on screen | 2026-12-05 | F808–F812 |
| Campaign objective (Video views) | Not stated | YouTube reach, views and engagements | Not stated | Chosen with the Video views goal and Video campaign type to create a Video views campaign. | Not seen on screen | 2026-12-05 | F813 |
| Campaign objective (Video) | Not stated | YouTube reach, views, and engagements objective; create a campaign without guidance | Not stated | Chooses the objective for a Video campaign, or builds the campaign without guidance. | Not seen on screen | 2026-12-05 | F814 |
| Campaign schedule (start and end) | Not stated | — | Not stated | The schedule setting controls which hours or days ads appear and how long the campaign runs. | Not seen on screen | 2026-12-05 | F458 |
| Campaign start date | Not stated | — | Today | Sets the day a campaign starts; a new campaign's start date defaults to today. | Not seen on screen | 2026-12-05 | F815 |
| Campaign status | Campaigns tab | Enabled; Paused; Enable; Pause; Remove | Not stated | Can be changed for several campaigns at once on the Campaigns tab; paused stays paused and enabled stays enabled when migrated. | Not seen on screen | 2026-12-05 | F454, F455, F791, F816–F823 |
| Campaign status (manager account) | Manager account > Campaigns page | Enabled; Paused; Removed | Not stated | Sets campaign status from the manager account Campaigns page; the change is saved once selected. | Not seen on screen | 2026-12-05 | F824, F825 |
| Campaign status (pay-per-lead) | Not stated | Enabled; Paused | Not stated | Enabled serves the ads; Paused stops ads and lead intake. | Not seen on screen | 2026-12-05 | F826 |
| Campaign type (Hotel) | Not stated | Hotel | Not stated | Chosen after selecting a campaign without a goal's guidance to create a hotel campaign. | Not seen on screen | 2026-12-05 | F827 |
| Campaign type (Performance Max) | Campaign setup | Performance Max | Not stated | Chooses Performance Max as the campaign type during setup. | Not seen on screen | 2026-12-05 | F828 |
| Campaign type at setup (Shopping) | Not stated | Performance Max campaign; Shopping campaign | Not stated | Lets you choose between creating a Performance Max campaign and continuing with a Shopping campaign. | Not seen on screen | 2026-12-05 | F829 |
| Channel controls (before Demand Gen migration) | Not stated | GDN-only | Not stated | Keep channel controls GDN-only before migrating so campaign settings transfer properly. | Not seen on screen | 2026-12-05 | F830 |
| Channels when copy-pasting to Demand Gen | Not stated | YouTube only; All Google channels | Not stated | Chooses whether a pasted campaign runs on YouTube only or on all Google channels. | Not seen on screen | 2026-12-05 | F831 |
| Classic display (Demand Gen) | More options | Off | Off | Turns classic display on or off; it is off by default and sits under More options. | Not seen on screen | 2026-12-05 | F832 |
| Conversion goal (Performance Max store goals) | Not stated | Store Visits; Store Sales | Not stated | Picks one store goal, Store Visits or Store Sales, not both at once. | Not seen on screen | 2026-12-05 | F833 |
| Direct business search | Campaign settings > Profile and Budget | On; Off | Not stated | When on, shows the ad for brand or business name searches while screening out returning customers. | Not seen on screen | 2026-12-05 | F834, F835 |
| Global instructions for AI (localization) | Not stated | — | Not stated | Adds optional instructions for the AI, such as keeping the brand name or using a formal tone. | Not seen on screen | 2026-12-05 | F836 |
| Goal (Display) | Not stated | Sales; Leads; Website traffic; Brand awareness and reach; no goal | Not stated | Sets the goal a new Display campaign works toward, or no goal. | Not seen on screen | 2026-12-05 | F837 |
| Goal (Performance Max setup) | Not stated | — | Not stated | Only one goal can be chosen when first setting up a Performance Max campaign. | Not seen on screen | 2026-12-05 | F838 |
| Goal category required fields | Not stated | — | Not stated | Each selected goal category (website visits, phone calls, app downloads) needs its required field completed. | Not seen on screen | 2026-12-05 | F839 |
| Google AI choices (Display) | Not stated | — | Not stated | Google AI choices can be changed at any time without creating a new campaign. | Not seen on screen | 2026-12-05 | F840 |
| Google Display Network (migrated Demand Gen campaigns) | Not stated | — | Opted in | Migrated campaigns have Google Display Network opted in, and it cannot be unselected during migration. | Not seen on screen | 2026-12-05 | F841 |
| Google Display Network channel | Let me choose channels dropdown | — | Not stated | Check Google Display Network to serve display ads. | Not seen on screen | 2026-12-05 | F842 |
| Language (campaign) | Not stated | — | Not stated | A campaign-level setting, alongside budget, location and Google Network distribution. | Not seen on screen | 2026-12-05 | F843 |
| Localized campaign status | Not stated | Paused | Paused | Localized campaigns are published paused by default so they can be reviewed before going live. | Not seen on screen | 2026-12-05 | F844 |
| New Demand Gen features (migrated campaigns) | Not stated | On; Off; Opted out | Off | Migrated campaigns start opted out of new Demand Gen features; features with expanded functions default to the closest original setting. | Not seen on screen | 2026-12-05 | F845–F848 |
| Non-skippable reach subtype | Not stated | Non-skippable reach | Not stated | Choosing this subtype creates a non-skippable reach campaign. | Not seen on screen | 2026-12-05 | F801, F849 |
| Optimize your campaign for reach and frequency | Not stated | On | Not stated | Ticking this checkbox turns on group optimization for a video campaign group. | Not seen on screen | 2026-12-05 | F850 |
| Pause option when copying campaigns | Not stated | — | Not stated | Chooses whether copied campaigns are paused when pasted; without the pause option, active copies stay active. | Not seen on screen | 2026-12-05 | F455, F851 |
| Promotion mode (hotel campaigns) | Not stated | On | Not stated | When it is on, you choose the promotion start and end dates. | Not seen on screen | 2026-12-05 | F852 |
| Put campaigns on hold | Not stated | — | Not stated | Putting selected campaigns on hold locks in their impressions and cost. | Not seen on screen | 2026-12-05 | F853 |
| Reach goal (video campaign group) | Not stated | Frequency target; Expand reach | Not stated | Chooses a weekly frequency target between 2 and 7, or expanding reach to as many unique users as possible. | Not seen on screen | 2026-12-05 | F854, F855 |
| Reach option (YouTube reservation) | Not stated | Standard reach; Premier reach | Not stated | Standard reach reserves YouTube inventory without special features; YouTube Select targeting is available only through premier reach. | Not seen on screen | 2026-12-05 | F856, F857 |
| Reservation campaign start and end times | Not stated | — | 12 AM on the start date; 11:59 PM on the end date | Sets when a reservation campaign starts and ends; by default it starts at 12 AM on the start date and ends at 11:59 PM on the end date. | Not seen on screen | 2026-12-05 | F858 |
| Search themes | Not stated | — | Not stated | Optional; you can add up to 50 search themes. | Not seen on screen | 2026-12-05 | F859 |
| Smart campaign goal | Not stated | — | Not stated | Sets the main goal of a Smart campaign; setup offers 4 main goal options. | Not seen on screen | 2026-12-05 | F860 |
| Smart campaign landing page | Not stated | Linked Business Profile; Website | Not stated | Chooses whether a Smart campaign sends users to the linked Business Profile or to your website; pick a page matching your ad text. | Not seen on screen | 2026-12-05 | F861, F862 |
| Smart campaign pause (Paused dropdown) | Campaign dashboard > Paused dropdown | Forever, or until I resume; Temporarily | Not stated | Pauses the Smart campaign until you resume it, or schedules a pause that resumes automatically after a chosen period. | Not seen on screen | 2026-12-05 | F863–F865 |
| Start date of copied campaign | Not stated | — | Today | Once the start date is selected, the budget type of the copied campaign cannot be changed. | Not seen on screen | 2026-12-05 | F866 |
| Target language (localization) | Not stated | — | Not stated | Chooses the target language from the supported list when localizing a campaign. | Not seen on screen | 2026-12-05 | F867 |
| Traffic destination (commerce media) | Not stated | Partner's website | Not stated | Choose Partner's website to create a commerce media campaign; the option appears only when the account is linked to a commerce partner. | Not seen on screen | 2026-12-05 | F868–F870 |
| Traffic destination (Sales objective) | Not stated | your own website; a partner's website | Not stated | For a Sales objective, chooses whether traffic goes to your own website or a partner's website. | Not seen on screen | 2026-12-05 | F871 |
| VTC on the Discover feed (Demand Gen) | Not stated | On | Not stated | When VTC is enabled on the Discover feed, all formats are billed at CPM. | Not seen on screen | 2026-12-05 | F872 |
| Website domain (Dynamic Search Ads) | Not stated | — | Not stated | The landing page test flags an empty Website domain field in Campaign settings. | Not seen on screen | 2026-12-05 | F873 |
| Website URL (campaign settings) | Campaign settings | — | Not stated | If your URL only works with www, enter the www version of the URL in the campaign settings. | Not seen on screen | 2026-12-05 | F874 |
| What are you advertising? (hotel campaigns) | Campaign setup | Hotels | Not stated | Selects Hotels as the advertised category for a Performance Max campaign. | Not seen on screen | 2026-12-05 | F828 |

### Campaign: Shopping and Performance Max

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Bid higher for loyalty program members | Settings tab > Customer retention section | Bid higher for loyalty program members | Not stated | Bids higher for loyalty program members; choose it only if you want to bid higher for loyalty members. | Not seen on screen | 2026-12-05 | F875, F876 |
| Bidding for new and existing customers (Shopping) | Not stated | — | Bid equally for new and existing customers | Sets whether Shopping campaigns bid differently for new and existing customers. | Not seen on screen | 2026-12-05 | F877 |
| Brand settings (AI Max for Shopping) | Not stated | — | Not stated | Brand settings can also be used with AI Max for Shopping campaigns. | Not seen on screen | 2026-12-05 | F878 |
| Business Profile landing page (Performance Max) | Not stated | — | Not stated | Without a website, you can create a Google Business Profile landing page for Performance Max campaigns. | Not seen on screen | 2026-12-05 | F879 |
| Campaign priority (Shopping) | Not stated | Low; Medium; High | Low | Sets which Shopping campaign wins the auction when bids are equal; a Shopping campaign must exist first. | Not seen on screen | 2026-12-05 | F880–F882 |
| Change text customization settings (Performance Max) | Performance Max campaign settings > Asset Optimization | On; Off | Not stated | Turns text customization on or off; turning it off marks such assets as removed and stops them serving. | Not seen on screen | 2026-12-05 | F883–F885 |
| Channel (Shopping) | Not stated | Local stores | Online website | Chooses the sales channel for the campaign's products; by default only products sold on the online website are shown. | Not seen on screen | 2026-12-05 | F886–F888 |
| Channel exclusivity (Shopping) | Not stated | Single-channel | Not stated | Single-channel limits the campaign to products sold only in local stores, not online. | Not seen on screen | 2026-12-05 | F887, F888 |
| Customer retention (loyalty program members) | Settings tab > Customer retention section | — | Not stated | Targets loyalty program members; it cannot be combined with New Customer Only or Retention Only in one campaign. | Not seen on screen | 2026-12-05 | F876, F889 |
| Feed label (campaign settings) | Campaign settings | — | Not stated | Accepts several comma-separated label values to match more than one feed label. | Not seen on screen | 2026-12-05 | F890 |
| Final URL expansion (AI Max) | Not stated | On | Not stated | Lets Google AI choose landing pages for ads; turn it on together with text customization for the best performance. | Not seen on screen | 2026-12-05 | F891–F895 |
| Final URL text customization (Performance Max) | Performance Max campaign settings > Asset Optimization | On; Off | Not stated | Turns final URL text customization on or off separately; page feeds need the automatically created text setting on. | Not seen on screen | 2026-12-05 | F896–F901 |
| Hotel rate source | Not stated | I have a hotel center | Not stated | Selects where hotel rates come from; pick the linked Hotel Center account. | Not seen on screen | 2026-12-05 | F902 |
| Inventory filters (separate online and local budgets) | Not stated | — | Not stated | Update inventory filters to keep separate online and local budgets; review campaign settings before August 2026. | Not seen on screen | 2026-12-05 | F903 |
| Inventory filters (Shopping) | Not stated | — | Not stated | Filter which products are included; updating filters before the stated date keeps online and local budgets separate. | Not seen on screen | 2026-12-05 | F904, F905 |
| Landing page images (Performance Max) | Not stated | — | Not stated | Controls auto-generated landing page images; disable it, with Text Customization, to stop unwanted generated images. | Not seen on screen | 2026-12-05 | F323, F906 |
| Lapsed customer value | Not stated | — | Not stated | Set a value for a lapsed customer that reflects that customer's worth to your business. | Not seen on screen | 2026-12-05 | F907 |
| Local inventory ads | Not stated | — | Not stated | A Local Inventory campaign needs this setting enabled to run its ads; it will soon run by default in Shopping campaigns. | Not seen on screen | 2026-12-05 | F908–F910 |
| Local inventory ads (automatic) | Not stated | — | Not stated | Adding a local product data feed automatically turns on local inventory ads in the campaigns. | Not seen on screen | 2026-12-05 | F911 |
| Local inventory ads (Shopping, Performance Max, Demand Gen) | Not stated | — | Serve by default | Local inventory ads serve by default when a local inventory feed exists in Merchant Center; the Shopping default is coming soon. | Not seen on screen | 2026-12-05 | F912, F913 |
| Local Shopping (local inventory campaigns) | Campaign settings | — | Not stated | Must be re-enabled in campaign settings to restore local inventory campaigns after an opt-out. | Not seen on screen | 2026-12-05 | F914 |
| Location targeting (Shopping) | Not stated | City or state; Radius | Not stated | Targets a chosen city or state plus a selected radius. | Not seen on screen | 2026-12-05 | F915 |
| Loyalty tier | Not stated | — | Not stated | Sets the loyalty tier, which must match the tier definitions in Google Merchant Center. | Not seen on screen | 2026-12-05 | F916 |
| Merchant Center feed (Performance Max) | Not stated | — | Not stated | Setting up a Performance Max campaign with a Merchant Center feed requires meeting listed requirements. | Not seen on screen | 2026-12-05 | F917 |
| Messaging restrictions (AI Max) | Not stated | — | Not stated | Refines ads with messaging restrictions; up to 40 can be added per campaign. | Not seen on screen | 2026-12-05 | F918 |
| New customer value (store goals campaign) | Not stated | — | Not stated | Selecting it means the store goals campaign does not optimize for new customer acquisition. | Not seen on screen | 2026-12-05 | F919 |
| New Customer Value setting | Not stated | NCA | Not stated | Customer retention requires the campaign to optimize toward the NCA goal set in this setting. | Not seen on screen | 2026-12-05 | F920, F921 |
| Offline conversion goal (Local Inventory Ads) | Not stated | — | Not stated | Selecting any offline goal automatically opts the campaign into Local Inventory Ads. | Not seen on screen | 2026-12-05 | F922 |
| Opt in to member annotation bidding (Member Price, Member Shipping) | Not stated | — | Not stated | Campaigns already using these annotations must opt in manually to get targeted bidding and tiered reporting. | Not seen on screen | 2026-12-05 | F923 |
| Product countries and languages (Shopping) | Not stated | — | Not stated | Countries and languages in the product data should match the countries chosen in campaign settings. | Not seen on screen | 2026-12-05 | F924 |
| Product feeds (Demand Gen and Video) | Campaign settings | On | Not stated | Turn on product feeds in the campaign settings to show products when they are paused. | Not seen on screen | 2026-12-05 | F925 |
| Product matching (Shopping) | Not stated | — | Entire Merchant Center inventory | Shopping ads match searches to products from the entire Merchant Center inventory. | Not seen on screen | 2026-12-05 | F926 |
| Product-group requirements (vehicle Shopping campaign) | Not stated | — | Not stated | Chooses requirements; only products matching all selected requirements are added to the campaign. | Not seen on screen | 2026-12-05 | F927 |
| Products shown in video ads | Not stated | — | All products in the Merchant Center feed | Shows all feed products with video ads unless you select specific products. | Not seen on screen | 2026-12-05 | F928 |
| Re-engagement (customer retention) | Not stated | — | Not stated | Requires a Performance Max campaign optimizing toward purchase conversion goals with NCA set in the New Customer Value setting. | Not seen on screen | 2026-12-05 | F921, F929 |
| Regular Shopping campaigns for local inventory | Not stated | — | Not stated | Regular Shopping campaigns must be enabled for local to show local inventory products. | Not seen on screen | 2026-12-05 | F930 |
| Run a product feed campaign automatically | Not stated | — | Not stated | Selecting it automatically includes product feed items in Unified Ads. | Not seen on screen | 2026-12-05 | F931 |
| Sales country (Shopping) | Not stated | — | Not stated | Limits Shopping ads to people in the country chosen as where products are sold and shipped. | Not seen on screen | 2026-12-05 | F932 |
| Show member benefits | Settings tab > Customer retention section | On | Not stated | Shows loyalty price and shipping benefits on Shopping ads in eligible countries; Google recommends enabling it for all campaigns. | Not seen on screen | 2026-12-05 | F876, F933–F936 |
| Smart Bidding Exploration (Performance Max) | Not stated | On; Off | Not stated | With a Merchant Center feed, one toggle turns on exploration for Search and Shopping traffic; a portfolio bid strategy turns it off. | Not seen on screen | 2026-12-05 | F937, F938 |
| Store locations (Performance Max) | Campaign settings > Store locations | — | Not stated | Location groups are created and selected for targeting under store locations. | Not seen on screen | 2026-12-05 | F939 |
| Term exclusions (AI Max) | Not stated | — | Not stated | Adds term exclusions to a campaign; up to 25 are allowed and they are not case sensitive. | Not seen on screen | 2026-12-05 | F940 |
| Text assets with Final URL (Performance Max) | Not stated | On | Not stated | Must be turned on to use a page feed when creating a Performance Max campaign. | Not seen on screen | 2026-12-05 | F941 |
| Text customization (AI Max) | Not stated | On | Not stated | Must be turned on, with Final URL expansion, for URL exclusions to work; needed for travel-feed Text ad formats. | Not seen on screen | 2026-12-05 | F892, F894, F942, F943 |
| Text customization (Performance Max) | Not stated | On | Not stated | Must be on before a page feed can be used in a Performance Max campaign. | Not seen on screen | 2026-12-05 | F944 |
| Text customization generation (Performance Max) | Performance Max campaign settings > Asset Optimization | On; Off | Not stated | Turns Google's text generation on or off; it is a separate checkbox from Final URL text customization. | Not seen on screen | 2026-12-05 | F896, F898 |
| Text guidelines (AI Max for Shopping) | Not stated | — | Not stated | Text guidelines can be used with AI Max for Shopping; wait at least 2 weeks after enabling it before adding them. | Not seen on screen | 2026-12-05 | F878, F945 |
| Tracking template (Shopping campaigns) | Additional settings > Campaign URL options | — | Not stated | Shopping campaign tracking templates and custom parameters are added under Campaign URL options. | Not seen on screen | 2026-12-05 | F946 |
| URL exclusion or URL parameter rules (Performance Max) | Not stated | — | Not stated | Stops Performance Max sending traffic to the pages you choose to exclude. | Not seen on screen | 2026-12-05 | F947 |
| URL exclusion rules (Performance Max) | Gear icon > Settings > URL exclusions > Rules tab | — | Not stated | Adds URL exclusion rules from the Rules tab of the URL exclusions settings for the campaign. | Not seen on screen | 2026-12-05 | F948, F949 |
| URL exclusions (AI Max for Shopping) | Not stated | — | Not stated | URL exclusions can also be used with AI Max for Shopping campaigns. | Not seen on screen | 2026-12-05 | F878 |
| URL exclusions and URL parameter rules | Not stated | — | Not stated | Used to exclude pages from Final URL expansion. | Not seen on screen | 2026-12-05 | F950 |
| Vehicle ads (Performance Max and Standard Shopping) | Not stated | On | Not stated | Turns vehicle ads on in the campaign; Standard Shopping gives more control over which inventory is shown. | Not seen on screen | 2026-12-05 | F951–F953 |
| Vehicle ads opt-in (Performance Max) | Not stated | — | Not stated | Opt-in is automatic when the Merchant Center account is in the Vehicle ads program and the Leads or Sales objective is selected. | Not seen on screen | 2026-12-05 | F954 |
| Vehicle Feed option (Shopping campaign) | Not stated | — | Not stated | Requires approved vehicle offers in the Merchant Center account. | Not seen on screen | 2026-12-05 | F955 |
| Vehicle Feed option (Shopping) | Not stated | — | Not stated | Turning it on requires approved vehicle offers in the Merchant Center account. | Not seen on screen | 2026-12-05 | F956 |

### Campaign: App, lead and video campaigns

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Adjust bids when copy-pasting video campaign | Not stated | Opt out of adjusting bids | Not stated | If you opt out when copy-pasting a video campaign, bids are copied unchanged from the original. | Not seen on screen | 2026-12-05 | F957 |
| App platform (app downloads) | Not stated | Android; iOS | Not stated | Chooses the app platform, such as Android or iOS, for an app download campaign. | Not seen on screen | 2026-12-05 | F958 |
| App to promote | App picker | iOS app | Not stated | Choose the Android or iOS app to promote from the app picker. | Not seen on screen | 2026-12-05 | F959 |
| Attach a feed (App campaign) | App campaign Settings > Data feed | — | Not stated | Attaches a data feed to the App campaign when the Attach a feed box is ticked. | Not seen on screen | 2026-12-05 | F960 |
| Booking checkbox for 30- or 60-second non-skippable ads | Not stated | — | Not stated | Tick this checkbox after selecting non-skippable in-stream to run 30- or 60-second non-skippable ads. | Not seen on screen | 2026-12-05 | F961 |
| Business categories (pay-per-lead) | Not stated | — | Not stated | Choose a custom subset of 1 to 10 categories; a single eligible category is selected and cannot be turned off during setup. | Not seen on screen | 2026-12-05 | F962–F965 |
| Campaign subtype (App promotion) | Not stated | App installs | Not stated | Choosing App installs as the subtype under App promotion creates an app installs campaign. | Not seen on screen | 2026-12-05 | F966 |
| Conversion actions (App campaigns) | Not stated | — | Not stated | For App campaigns, conversion actions are set at campaign level, so account-default goals do not apply. | Not seen on screen | 2026-12-05 | F967 |
| Dynamic ad feed or Merchant Center feed (App campaign) | Show advanced settings | — | Not stated | A checkbox attaches a dynamic ad feed or Google Merchant Center feed to the app campaign. | Not seen on screen | 2026-12-05 | F968 |
| Dynamic ads drop-down (dynamic remarketing for apps) | Not stated | No data feed | No data feed | Selects the data feed for dynamic ads; dynamic remarketing for apps requires in-app conversion tracking to be enabled. | Not seen on screen | 2026-12-05 | F969, F970 |
| Efficient reach ad formats (Video reach) | Not stated | Bumper ads; Skippable in-stream ads; Multi-format ads | Not stated | Chooses the Efficient reach formats; at least one must be selected, and multi-format ads add in-feed and Shorts ads. | Not seen on screen | 2026-12-05 | F971–F973 |
| Multi-format ads (video) | Multi-format ads section | Skippable in-stream ads; In-feed ads | Not stated | With extra video assets, Google recommends vertical and horizontal videos and selecting these formats. | Not seen on screen | 2026-12-05 | F974, F975 |
| Multi-format ads option (copied legacy campaign) | Not stated | — | Not stated | Copying a legacy non-skippable campaign pre-selects changing its video ads to multi-format ads. | Not seen on screen | 2026-12-05 | F976 |
| Pay-per-lead campaign status | Settings tab | Paused | Not stated | Setting the status to Paused in the Settings tab stops new pay-per-lead leads. | Not seen on screen | 2026-12-05 | F977 |
| Pay-per-lead service types | Campaigns menu > Settings | — | Not stated | Sets the service types a pay-per-lead campaign offers. | Not seen on screen | 2026-12-05 | F610 |
| Sequence steps (video ad sequence) | Settings > Additional settings > Sequence steps | — | Not stated | Lets you edit the steps of a video ad sequence. | Not seen on screen | 2026-12-05 | F978 |
| Service types (pay-per-lead) | Not stated | — | Not stated | At least one service type must be selected to keep the business category active. | Not seen on screen | 2026-12-05 | F979, F980 |
| Shorts ads (reservation) | Not stated | — | Not stated | Shorts ads bought through reservation are available only with YouTube Select Shorts. | Not seen on screen | 2026-12-05 | F981 |
| Target frequency (Video) | Not stated | — | Not stated | Lets you choose how often to reach the same people, using bumper, skippable or non-skippable in-stream ads. | Not seen on screen | 2026-12-05 | F982 |
| Targeted install or in-app event settings | Not stated | — | Not stated | Advised not to change these during the learning period before 100 conversions. | Not seen on screen | 2026-12-05 | F983 |
| Video ad sequence frequency cap | Not stated | — | One sequence per person in a 7-day period | Caps how often one person sees a video ad sequence by default. | Not seen on screen | 2026-12-05 | F984 |
| Video partners on the Display Network (Video) | Networks section of campaign settings | — | Included | Decides whether Google video partners show Video campaign ads; most Video campaigns include them by default. | Not seen on screen | 2026-12-05 | F985–F987 |
| YouTube Select Lineups (premier reach reservation) | Not stated | — | Not stated | Lets eligible clients target the top 1% of popular YouTube channels in a market; only in a premier reach reservation campaign. | Not seen on screen | 2026-12-05 | F988, F989 |
| YouTube Shorts (multi-format ads) | Multi-format ads section | — | Not stated | Adds Shorts to a Video view campaign; it can be changed at any time during the campaign flight dates. | Not seen on screen | 2026-12-05 | F990, F991 |

### Campaign: Conversions and goals

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Campaign goal source | Not stated | Account-default goals; Campaign-specific goals | Account-default goals | Chooses account-default or campaign-specific goals; account-default goals can be removed from a campaign or reverted with Use account goals. | Not seen on screen | 2026-12-05 | F992–F997 |
| Campaign-level conversion setting | Not stated | — | Not stated | Chooses which conversion actions apply to one campaign or a group of campaigns. | Not seen on screen | 2026-12-05 | F998 |
| Campaign-specific conversion goals | Campaigns > Conversion goals setting | Campaign-specific; Account-default | Account-default | Chooses which conversion actions a campaign counts for bidding and reporting; removing all of them falls back to account-default goals. | Not seen on screen | 2026-12-05 | F999–F1002 |
| Campaign-specific conversion goals (Performance Max) | Not stated | — | Not stated | Locking to campaign-specific goals stops the campaign optimizing for all Account-Default Primary goals. | Not seen on screen | 2026-12-05 | F1003 |
| Conversion actions to optimize for (Performance Max) | Not stated | — | Not stated | You choose the conversion actions a Performance Max campaign optimises for. | Not seen on screen | 2026-12-05 | F728 |
| Conversion goals added to a campaign | Not stated | — | Not stated | Adds a conversion goal to one campaign so it can optimize that campaign's bids. | Not seen on screen | 2026-12-05 | F1004, F1005 |
| Conversion goals override (campaign) | Not stated | — | Account-default conversion goals | Lets a campaign override the account-default conversion goals for reporting and bidding. | Not seen on screen | 2026-12-05 | F1006 |
| Customer acquisition setting | Not stated | New Customer Value; New Customer Only | Not stated | Chooses New Customer Value, recommended for purchase goals, or New Customer Only, for strict budgets or non-purchase goals. | Not seen on screen | 2026-12-05 | F1007–F1010 |
| Customer lifecycle goals (Performance Max, Search, Shopping and Demand Gen) | Not stated | — | Not stated | Lifecycle goals are available in these campaign types, with different settings eligible for each type. | Not seen on screen | 2026-12-05 | F1011 |
| Customer retention setting | Not stated | Re-engagement; High Value Re-engagement; Loyalty Program Members | Not stated | Chooses which retention group the campaign targets; Loyalty Program Members reaches members of your loyalty program. | Not seen on screen | 2026-12-05 | F1012, F1013 |
| Existing customer definition (Customer Acquisition) | Not stated | — | Not stated | Defines existing customers using first-party data, such as a customer list and website tag. | Not seen on screen | 2026-12-05 | F1014 |
| In-app conversion actions (web campaigns) | Not stated | — | Not stated | Lets web campaigns optimize for the in-app conversion actions you select. | Not seen on screen | 2026-12-05 | F1015 |
| In-app conversion actions for web campaigns (Web to App Connect) | Not stated | — | Not stated | Selects the in-app conversion actions that web campaigns are optimised for. | Not seen on screen | 2026-12-05 | F402 |
| In-app conversion actions to optimize for (web campaigns) | Not stated | — | Not stated | For web campaigns, you can choose which in-app conversion actions to optimize for. | Not seen on screen | 2026-12-05 | F1016 |
| Invalid-traffic protections for lead campaigns | Not stated | — | Not stated | Picking lead-generation conversion goals automatically turns on invalid-traffic protections built for lead campaigns. | Not seen on screen | 2026-12-05 | F1017 |
| Lightweight conversion event (video campaigns) | Not stated | Add to cart; Site visit | Not stated | Sets the lightweight event video campaigns optimize for, with a suitable conversion counting option chosen. | Not seen on screen | 2026-12-05 | F1018 |
| Local actions conversion option | Not stated | Local actions | Not stated | Can be selected during campaign setup or when editing the campaign-level goal, for Sales, Leads, Website traffic or unknown objectives. | Not seen on screen | 2026-12-05 | F1019 |
| Standard goals added from goals menu | Goals menu | — | Not stated | Standard goals that are not account-default can be added to a campaign from the goals menu. | Not seen on screen | 2026-12-05 | F1020 |
| Store sales custom variable save choice | Store sales tab, plus button | Save and Enable; Save Only | Not stated | Save and Enable starts using the new variable and pauses the other; Save Only keeps uploading to the last active one. | Not seen on screen | 2026-12-05 | F1021–F1023 |
| Store visits bidding | Not stated | — | Not stated | Store visits fill the Conversions column only after bidding for store visits is enabled and configured. | Not seen on screen | 2026-12-05 | F1024 |
| Value adjustments | Not stated | Account-level settings; Settings only for the campaign | Not stated | Chooses whether value adjustments use account-level settings or settings only for the campaign. | Not seen on screen | 2026-12-05 | F1025 |
| View-through optimization (Demand Gen) | Not stated | — | Not stated | When on, Demand Gen campaigns can also use view-through conversion signals alongside click-through and engaged-view conversions. | Not seen on screen | 2026-12-05 | F1026 |

### Campaign: Brand safety and policy

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Allow Shopping ads (brand exclusions) | Not stated | Allow Shopping ads; Don't allow Shopping ads | Not stated | Decides whether Shopping ads keep showing on searches that mention excluded brands. | Not seen on screen | 2026-12-05 | F1027–F1029 |
| Brand exclusions | Not stated | — | Not stated | Campaign-level brand exclusions can be used to keep pages out of Final URL expansion. | Not seen on screen | 2026-12-05 | F950, F1030 |
| Brand exclusions (Search) | Not stated | — | Not stated | Stops Search ads from showing on searches for excluded brands. | Not seen on screen | 2026-12-05 | F1027, F1031 |
| Brand inclusions (Search) | Not stated | — | Not stated | Limits a Search campaign to serve only for queries associated with the selected brands. | Not seen on screen | 2026-12-05 | F1032 |
| Brand list inclusions and exclusions | AI Max settings panel | — | Not stated | Applied in the AI Max settings panel, at campaign or ad group level. | Not seen on screen | 2026-12-05 | F1033 |
| Brand safety exclusions (Performance Max) | Not stated | content suitability exclusions | Not stated | Sets brand, placement and content suitability exclusions for a Performance Max campaign. | Not seen on screen | 2026-12-05 | F702 |
| Brand settings | Not stated | — | Not stated | Limit campaign reach, so performance may drop; use them only where campaigns really need them. | Not seen on screen | 2026-12-05 | F1034, F1035 |
| Brand settings (Search and Performance Max) | Not stated | — | Not stated | Can be applied to Search and Performance Max campaigns to direct branded traffic; use only where needed to avoid limiting conversions. | Not seen on screen | 2026-12-05 | F1036, F1037 |
| Campaign brand inclusions | AI Max settings panel | Do nothing | Not stated | Sets brand inclusions for a campaign; choosing Do nothing keeps existing brand settings working outside AI Max. | Not seen on screen | 2026-12-05 | F1038–F1040 |
| Channel or network opt-out (auction and reservation buys) | Not stated | — | Not stated | Opts out of channels or networks by channel ID, for auction and reservation buys. | Not seen on screen | 2026-12-05 | F1041 |
| Content label exclusions (Google Display, Mobile app) | Not stated | — | Not stated | Excludes content labels; a campaign will not run if all content labels are selected. In-stream video does not support it. | Not seen on screen | 2026-12-05 | F1042–F1045 |
| Excluded content themes (Google Display, In-stream video) | Content suitability page > Advanced settings | — | Not stated | Excludes chosen content themes, which are set under Advanced settings on the Content suitability page. | Not seen on screen | 2026-12-05 | F1042, F1044, F1046 |
| Excluded content themes (Mobile app) | Content suitability page > Advanced settings | — | Not stated | Excludes chosen content themes for mobile apps; themes apply except News themes. | Not seen on screen | 2026-12-05 | F1045, F1046 |
| Excluded labels, sensitive content and content types (Display campaign) | Not stated | Digital content labels; Sensitive content; Content types | Not stated | Chosen when creating or editing a Display campaign; ads will not match any of the selected excluded content. | Not seen on screen | 2026-12-05 | F1047, F1048 |
| Excluded placements (YouTube TV) | Advanced settings > Excluded placements | Enter | Not stated | Adds placements to exclude; the Enter option adds several placements at the same time. | Not seen on screen | 2026-12-05 | F1049, F1050 |
| Excluded types and labels (Video) | Not stated | — | Not stated | Select content types and digital content labels to exclude in a new or edited Video campaign. | Not seen on screen | 2026-12-05 | F1051 |
| Inventory type | Not stated | Limited inventory; Moderate inventory | Not stated | Sets the inventory tier ads run on; limited is recommended for brand safety, and it does not apply to App or YouTube Sponsorship. | Not seen on screen | 2026-12-05 | F1052–F1055 |
| Limited inventory option (YouTube TV) | Not stated | Limited inventory | Not stated | Choosing it does not change where ads appear on YouTube TV. | Not seen on screen | 2026-12-05 | F1056 |
| Placement exclusion level | Exclusions card > Edit exclusions | Campaign; Ad group | Not stated | A placement exclusion added at campaign level applies to every ad group in the campaign unless you choose otherwise. | Not seen on screen | 2026-12-05 | F1057, F1058 |
| Topic exclusions | Not stated | — | Not stated | Select topics with the checkboxes, then click Remove, to exclude them. | Not seen on screen | 2026-12-05 | F1059 |
| Topic or category exclusions (Auction campaign) | Not stated | — | Not stated | Enabled for an overall Auction campaign and applies automatically to YouTube TV. | Not seen on screen | 2026-12-05 | F1060 |
| YouTube TV channel exclusions | Not stated | — | Not stated | Lets you exclude YouTube TV channels from Google Ads campaigns, up to 10 channels. | Not seen on screen | 2026-12-05 | F1061 |

### Campaign: Ads and assets

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad rotation (Shopping, Search and Display) | Not stated | Optimize; Do not optimize | Not stated | Optimize favours ads expected to get clicks in each auction; Google does not recommend Do not optimize for most advertisers. | Not seen on screen | 2026-12-05 | F1062–F1066 |
| Asset optimization (pay-per-lead) | Campaign settings | On; Off | On | Controls automated assets, including AI-generated callouts; turning it off or removing the website URL opts out. | Not seen on screen | 2026-12-05 | F1067–F1069 |
| Automated assets (Performance Max) | Not stated | — | Account-level automated assets setting | Each Performance Max campaign uses the account-level setting by default and can override it. | Not seen on screen | 2026-12-05 | F324 |
| Automatically created assets (legacy) | Edit > Change automatically created assets settings | Off | Not stated | Turning Off uses only assets you provide directly; once disabled, this legacy feature cannot be turned back on. | Not seen on screen | 2026-12-05 | F1070–F1072 |
| Brand guidelines (business name and logo) | Campaign settings | — | Not stated | Adds business name and logo to ads through brand guidelines in campaign settings. | Not seen on screen | 2026-12-05 | F1073 |
| Business phone number (pay-per-lead) | Campaign settings | — | Not stated | Pre-filled from the Business Profile and can be changed in campaign settings. | Not seen on screen | 2026-12-05 | F1074 |
| Campaign opt-in to show assets | Not stated | — | Not stated | Campaigns must be opted in to show assets, otherwise store visits are not reported. | Not seen on screen | 2026-12-05 | F1075, F1076 |
| Creative automation types | Campaign or creative settings | — | Not stated | Controls steer AI creative output, or a specific creative automation type can be turned off if none fits. | Not seen on screen | 2026-12-05 | F1077, F1078 |
| Final URL text customization | Not stated | Off | Not stated | Must be turned off for a Performance Max campaign to join an experiment. | Not seen on screen | 2026-12-05 | F1079 |
| Location asset selection | Not stated | all account locations; a subset via Location Groups; no location asset | Not stated | Chooses which business locations a campaign or ad group uses; campaign-level location settings override account-level settings. | Not seen on screen | 2026-12-05 | F1080, F1081 |
| Location assets campaign opt-out | Not stated | — | Not stated | Location assets must be enabled for all campaigns, since opted-out campaigns are not eligible for store visits. | Not seen on screen | 2026-12-05 | F1082 |
| Parallel tracking toggle (hotel campaigns) | Not stated | — | Not stated | May still appear in some accounts, but applies only to hotel campaigns. | Not seen on screen | 2026-12-05 | F1083 |
| Replace or add to existing guidelines | Not stated | Replace; Add to the existing guidelines | Not stated | When copying guidelines into a campaign that already has them, choose to replace or add to the existing guidelines. | Not seen on screen | 2026-12-05 | F1084 |
| Show a call button in your ad box | Business info tab | — | Not stated | Adds a button that lets people call the business; a phone number is required for call goals and optional otherwise. | Not seen on screen | 2026-12-05 | F1085–F1087 |
| Text assets (Performance Max) | Gear icon on Campaigns page > Settings > Text customization | On; Off | Not stated | Turns text asset creation on or off with its own checkbox under the Text customization section. | Not seen on screen | 2026-12-05 | F899, F900, F1088 |
| Text customization | Asset optimization panel of AI Max | On; Off | On | Lets the campaign use landing page content to generate extra Search text assets; page feeds require it on. | Not seen on screen | 2026-12-05 | F1089–F1098 |
| Text customization (Performance Max and Search) | Campaign settings | On; Off | On | When off, Search ads serve only to the Final URL; when on, they may serve to URLs beyond its domain. | Not seen on screen | 2026-12-05 | F1099–F1103 |
| Text customization (Search) | Not stated | On; Off | Not stated | Lets ad text be customized to increase Search reach; turning it off also turns off Final URL expansion and stops affected assets serving. | Not seen on screen | 2026-12-05 | F531, F1104–F1110 |
| Text guidelines | Brand guidelines settings > Brand identity | — | Not stated | Holds text guidelines for Performance Max; Search campaigns need AI Max with Text customization to use them. | Not seen on screen | 2026-12-05 | F1096, F1097, F1111, F1112 |
| URL exclusions (AI Max) | Campaigns > Settings > AI Max | — | Not stated | Blocks chosen landing pages from AI Max ads; needs AI Max, text customization and Final URL expansion on, and is ignored if AI Max is off. | Not seen on screen | 2026-12-05 | F1113–F1117 |
| URL options | Not stated | — | Not stated | Can be set at account, campaign, ad group, keyword or sitelink level and updated without resubmitting ads. | Not seen on screen | 2026-12-05 | F1118, F1119 |

### Campaign: Creative formats

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad format options after multi-format upgrade | Not stated | Skippable in-stream ads; In-feed ads; Shorts ads | Not stated | After the upgrade the campaign uses multi-format ads and defaults to in-stream placements only. | Not seen on screen | 2026-12-05 | F1120, F1121 |
| Ad format settings on upgraded campaigns | Not stated | — | Original ad format settings | Upgraded campaigns keep their original ad format settings by default. | Not seen on screen | 2026-12-05 | F1122 |
| Ad formats (Multi-format Target frequency) | Campaign settings | Skippable in-stream; Bumper; In-feed; Shorts | Skippable in-stream, bumper, In-feed and Shorts ads | Sets the ad formats used; they can be changed later in Campaign settings. | Not seen on screen | 2026-12-05 | F1123, F1124 |
| Ad formats (Video views) | Not stated | In-stream skippable; In-feed; Shorts | Not stated | At least one format must be selected; you can opt out of specific formats for the whole campaign, not per asset. | Not seen on screen | 2026-12-05 | F1125, F1126 |
| Ad inventory for multi-format ads | Not stated | In-stream; In-Feed; Shorts | Not stated | At least one ad inventory must be selected; Google recommends selecting all three. | Not seen on screen | 2026-12-05 | F1127 |
| Change video ads to multi-format responsive ads | Not stated | — | Not stated | When copy-pasting TrueView campaigns, selecting this option changes video ads to multi-format responsive ads. | Not seen on screen | 2026-12-05 | F1128 |
| Get vertical versions of your videos (Video campaigns) | Not stated | On; Off | On | Checkbox that makes vertical versions of your videos; it must be unchecked to turn off. | Not seen on screen | 2026-12-05 | F1129 |
| Image extraction (Performance Max) | Not stated | — | Not stated | The campaign-level Performance Max control overrides the account-level setting for image extraction. | Not seen on screen | 2026-12-05 | F1130 |
| In-feed ads (Ad Formats dropdown) | Ad Formats dropdown | — | Not stated | Check In-feed ads during setup; ads serve on Google TV only if that network is also opted in. | Not seen on screen | 2026-12-05 | F1131–F1133 |
| Multi-format video ads (Video views) | Not stated | — | checked | Opting out leaves only skippable in-stream and in-feed ads, with no Shorts ads. | Not seen on screen | 2026-12-05 | F1134, F1135 |
| Vertical Video Ads opt-in | Not stated | — | Not stated | Advertisers must opt in to buy Vertical Video Ads; viewability is measured on the player rather than the creative. | Not seen on screen | 2026-12-05 | F1136 |
| Video enhancements (Performance Max) | Asset optimization > Video dropdown | On; Off | On | Lets Gemini make shorter video versions from key moments, keeping the message; can be turned off any time. | Not seen on screen | 2026-12-05 | F1137–F1140 |
| Video enhancements (Video views) | Not stated | On | On | Creates vertical 9:16 versions of videos with Google AI; can be unticked. | Not seen on screen | 2026-12-05 | F1141 |
| Video resizing opt-out | Not stated | — | Not stated | Advertisers who do not want video resizing must contact Google support to opt out. | Not seen on screen | 2026-12-05 | F1142 |

### Campaign: Campaign automation

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| AI Max | Not stated | — | Not stated | Before enabling AI Max, verify that its dynamic landing pages work with any existing tracking template. | Not seen on screen | 2026-12-05 | F1143 |
| AI Max (Search campaign) | Not stated | On | Not stated | Must be turned on for Search campaigns for travel and for feed-based features, including Text ad formats. | Not seen on screen | 2026-12-05 | F943, F1144–F1146 |
| AI Max for Search | Not stated | — | Not stated | Can be turned on in one click for Search campaigns. | Not seen on screen | 2026-12-05 | F1147 |
| Asset Optimization (AI Max experiment) | Not stated | Off | Not stated | Turning it off disables asset optimization in the treatment arm only, not in the control arm. | Not seen on screen | 2026-12-05 | F1148–F1150 |
| Exploration tolerance (Smart Bidding Exploration) | Not stated | — | Not stated | Sets how far the target ROAS can be lowered during exploration. | Not seen on screen | 2026-12-05 | F737, F1151 |
| Final URL expansion (AI Max for Search) | Asset optimization | On; Off | Not stated | Opt-in setting per campaign that lets AI Max use landing pages it selects; without it, Search serving is limited. | Not seen on screen | 2026-12-05 | F942, F1098, F1152–F1155 |
| Optimize your campaign with AI Max | Campaign settings page > AI Max panel | On; Off | Not stated | Turns on AI Max optimization, which is needed to use text customization. | Not seen on screen | 2026-12-05 | F1156–F1159 |
| Promotion end date | Campaign settings | — | Not stated | Moving the end date earlier ends a promotion early. | Not seen on screen | 2026-12-05 | F1160 |
| Promotion Mode | Not stated | Off | Not stated | Setting for short promotional events lasting 3 to 14 days; turning it off ends the promotion early. | Not seen on screen | 2026-12-05 | F1160, F1161 |
| Search Journey Awareness | Not stated | — | Not stated | Turns on automatically when its criteria are met; there is no on/off switch or explicit opt-in. | Not seen on screen | 2026-12-05 | F1162–F1164 |
| Target ROAS and budget (during promotion) | Promotion Mode settings | — | Not stated | Target ROAS and budget changes during an active promotion must be made in the Promotion Mode settings. | Not seen on screen | 2026-12-05 | F1165 |
| URL exclusions (AI Max for Search) | Not stated | — | Not stated | Available only when Text customization and Final URL expansion are both turned on. | Not seen on screen | 2026-12-05 | F942 |

### Campaign: Audiences and data

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Audience exclusion level (Exclude from) | Exclude from drop-down | Campaign; Ad group | Not stated | Sets the level at which an audience exclusion applies; exclusions may not apply to users who opted out of ads personalization. | Not seen on screen | 2026-12-05 | F1166, F1167 |
| Audience expansion checkbox (campaign creation) | Not stated | — | Not stated | The checkbox appears after audience segments are selected during campaign creation. | Not seen on screen | 2026-12-05 | F470 |
| Customer Match list inclusion | Not stated | — | Not stated | Campaigns using Smart Bidding or optimized targeting include all Customer Match lists in the account unless opted out or removed. | Not seen on screen | 2026-12-05 | F1168 |
| Dynamic remarketing (Performance Max) | Not stated | — | Not stated | Turns on automatically when the site is tagged for dynamic remarketing. | Not seen on screen | 2026-12-05 | F1169 |
| Exclusion Audience list (app campaigns) | Audiences settings | — | Not stated | Builds a list of users to exclude, from existing user IDs or emails, or from users who completed first_open. | Not seen on screen | 2026-12-05 | F1170 |
| Include bids (campaign copy) | Not stated | — | Not stated | Copies the existing bids associated with the audiences being pasted. | Not seen on screen | 2026-12-05 | F1171 |
| Member pricing and member shipping annotations on Shopping ads | Not stated | — | Not stated | Sets which customer list segment is prioritized for member annotations on Shopping ads and whether Google autodetection is included. | Not seen on screen | 2026-12-05 | F1172 |
| One-click audience exclusion (Performance Max) | Not stated | — | Not stated | Planned beta option to exclude recent brand searchers, YouTube clickers, website visitors and app users from Performance Max. | Not seen on screen | 2026-12-05 | F1173 |
| Restricted data processing (Local inventory ads) | Not stated | — | Not stated | Google disables third-party ad tracker callouts for users in applicable U.S. states. | Not seen on screen | 2026-12-05 | F1174 |

### Campaign: Keywords and matching

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Brand settings (AI Max) | Not stated | — | Not stated | Brand settings turned on before AI Max are upgraded into AI Max and managed there. | Not seen on screen | 2026-12-05 | F1175 |
| Broad match (campaign setting) | Not stated | On; Off | Not stated | When it is turned off or the campaign moves to AI Max, broad keywords are not treated as exact match keywords in prioritization. | Not seen on screen | 2026-12-05 | F1175, F1176 |
| Broad match keywords (campaign setting) | Campaign settings > Broad match keywords card | On; Off: Use keyword match types | Not stated | On makes a Search campaign use only broad match keywords, prioritized as both exact and broad; it needs conversion-based Smart Bidding. | Not seen on screen | 2026-12-17 | F1177–F1185 |
| Match type for negatives from search terms report | Not stated | — | Exact match | Negative keywords added from the search terms report default to exact match. | Not seen on screen | 2026-12-05 | F1186 |
| Negative keyword lists (several campaigns) | Select campaigns > Edit > Edit targeting | Add negative keyword lists; Remove negative keyword lists | Not stated | Adds or removes negative keyword lists across several selected campaigns at once. | Not seen on screen | 2026-12-05 | F1187, F1188 |
| Negative keywords (Performance Max) | Not stated | All campaigns; One specific Performance Max campaign | Not stated | Adds negative keywords across all campaigns or to one chosen Performance Max campaign. | Not seen on screen | 2026-12-05 | F1189 |
| Search term matching (campaign) | Not stated | On; Off | Not stated | Expands reach with broad match and keywordless technology; turning on AI Max turns it on, and it can be switched off per ad group. | Not seen on screen | 2026-12-17 | F1190–F1192 |
| Search term status (Smart campaign) | Not stated | On; Off | Not stated | Turns off a search term that does not fit your business; it can be turned back on later. | Not seen on screen | 2026-12-05 | F1193 |

### Campaign: Merchant Center and feeds

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Data feed (campaign) | Campaign settings | — | Not stated | Selects a data feed for the campaign; campaigns with a specific feed or feed usage off are not switched when the default changes. | Not seen on screen | 2026-12-05 | F412, F1145 |
| Data feed (Search travel campaigns) | Not stated | — | Account-level data feed | Sets which data feed a travel campaign uses; campaigns on the default feed update when the account default feed changes. | Not seen on screen | 2026-12-05 | F1194–F1198 |
| Feed data sharing (Search) | Not stated | — | Not stated | A Search campaign's feed data sharing setting can override the account-level selection. | Not seen on screen | 2026-12-05 | F1199 |
| Hotel groups selection | Choose hotel groups card | All hotels; Specific hotels | All hotels | Selects which hotels the campaign uses: all hotels by default, or specific hotels. | Not seen on screen | 2026-12-05 | F1200 |
| Merchant Center account (commerce media) | Not stated | — | Not stated | Confirms the correct Merchant Center account when creating a commerce media campaign. | Not seen on screen | 2026-12-05 | F1201 |
| Online fulfillment option | Not stated | — | Not stated | Requires the account to be allowlisted by Google before it can be used. | Not seen on screen | 2026-12-05 | F1202 |
| Run a hotel feed (Demand Gen) | Hotel feeds card | On | On | Attaches a Hotel Center feed to the campaign; hotel feeds are on by default when a Hotel Center feed account is attached. | Not seen on screen | 2026-12-05 | F1203, F1204 |
| Vehicle feeds opt-out (Search campaign) | Settings > Merchant Center section | — | Not stated | Opt-out steps stop a Search campaign from showing vehicle feeds. | Not seen on screen | 2026-12-05 | F1205 |

### Campaign: Reporting, experiments and planners

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Brand Lift measurement setting (reservation) | Not stated | — | Not stated | A reservation campaign can reuse an existing Brand Lift measurement setting or use one created beforehand. | Not seen on screen | 2026-12-05 | F1206 |
| Date range (Campaigns view) | Not stated | — | Last 30 days | Sets the performance period shown in the default Campaigns view. | Not seen on screen | 2026-12-05 | F1207 |
| Lift Measurement product or brand (YouTube Reserve) | Settings tab > Lift Measurement | — | Not stated | Add the Brand Lift product or brand here for a YouTube Reserve campaign. | Not seen on screen | 2026-12-05 | F1208 |
| Measurement partner enablement (campaign or line item) | Not stated | — | Not stated | Measurement partners must be enabled at campaign or line item level; advertisers self-enable for DV360 and Google Ads. | Not seen on screen | 2026-12-05 | F1209, F1210 |
| On-by-default measurement partners | Not stated | — | Not stated | Vendor client ID settings fill in when a campaign is created, and you can remove them. | Not seen on screen | 2026-12-05 | F1211 |
| Recommended columns | Not stated | Add; Remove; Opt out | Not stated | Adds or removes recommended columns, or has a campaign opt out of recommended columns entirely. | Not seen on screen | 2026-12-05 | F1212 |
| Vendor reporting ID | Campaign or line item settings, reporting field | — | Not stated | Entered in the reporting field when a measurement partner requires a reporting ID. | Not seen on screen | 2026-12-05 | F1210, F1213 |
| Video-only campaign (Video Testing) | Campaign settings | — | Not stated | Keeps the test campaign video-only after the experiment ends until you change campaign settings. | Not seen on screen | 2026-12-05 | F1214, F1215 |

### Campaign: Analytics and tagging

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Parallel tracking (Hotel) | Not stated | — | Not stated | Optional for hotel campaigns; the toggle applies only to hotel campaigns. | Not seen on screen | 2026-12-05 | F1216 |

## Ad group level


### Ad group: Targeting and delivery

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Activity group subdivisions (Travel) | Not stated | Country or territory; Region; City; Activity ID; User rating | Included | Subdivides activity groups; matching activities are included by default. | Not seen on screen | 2026-12-05 | F1217 |
| Age targeting | Not stated | 18-24; 25-34; 35-44; 45-54; 55-64; 65+; Unknown | Unknown | Targets chosen age groups; Unknown is selected by default and keeping it reaches sites that opt out of demographic targeting. | Not seen on screen | 2026-12-05 | F1218–F1220 |
| Age, gender and parental status demographic targeting | Not stated | Enabled | Not stated | Positive age, gender and parental status targeting should be set to enabled. | Not seen on screen | 2026-12-05 | F1221 |
| App categories (Display placements) | Ad group placement editor | — | Not stated | Targets Display ads to app categories whose names match the store categories. | Not seen on screen | 2026-12-05 | F1222–F1224 |
| Audience bid adjustment | Not stated | — | +0% | Audience lists are added to ad groups with a +0% bid adjustment by default. | Not seen on screen | 2026-12-05 | F1225 |
| Audience bid adjustment (Hotel Ads) | Not stated | — | Not stated | Lets you vary the Hotel Ads landing page for the audience lists the adjustment applies to. | Not seen on screen | 2026-12-05 | F1226 |
| Audience expansion (Lookalike segments) | Not stated | Enabled; Disabled | Not stated | Does not effectively broaden reach with Lookalike segments; Google recommends disabling it on Video Brand campaigns. | Not seen on screen | 2026-12-05 | F1227, F1228 |
| Audience expansion (Video campaigns) | Not stated | — | Not stated | For Video campaigns, enables audience expansion for remarketing or Customer Match and includes similar audiences on all ad groups. | Not seen on screen | 2026-12-05 | F1229 |
| Audience segment actions | Show table view of the Audience segments card | Copy; Enable; Pause; Remove; Change bid settings; Create an automated rule | Not stated | Edit options for an audience; segments can be enabled, paused or removed from the table view. | Not seen on screen | 2026-12-05 | F1230, F1231 |
| Audience targeting (Display) | Not stated | Manual; Automated targeting | Not stated | Manual targeting limits ads to chosen audience segments; the article recommends Automated targeting for the broadest optimal reach. | Not seen on screen | 2026-12-05 | F1232, F1233 |
| Audience targeting setting (paused audiences) | Not stated | Observation; Targeting | Not stated | Shows a paused audience as Observation; the claims say this changes to Targeting after the audience is paused. | Not seen on screen | 2026-12-05 | F1234 |
| Audience targeting setting (Search and Shopping) | Not stated | Observation; Targeting | Observation | Targeting limits ads to data segment members; Observation lets you watch segment performance and set bid adjustments without restricting reach. | Not seen on screen | 2026-12-05 | F1235–F1242 |
| Audience targeting setting (Video and Display) | Not stated | Observation; Targeting | Targeting | Default when no active audience segment exists for Video and Display Network campaigns. | Not seen on screen | 2026-12-05 | F1235, F1236, F1240, F1243 |
| Audience type (Discovery and Demand Gen) | Not stated | — | Advertiser-curated audiences | Discovery and Demand Gen campaigns use advertiser-curated audiences by default and may be restricted for sensitive interest categories. | Not seen on screen | 2026-12-05 | F1244 |
| Bid adjustments | Not stated | Increase; Decrease | Not stated | Sets a bid adjustment by choosing Increase or Decrease and entering a percentage. | Not seen on screen | 2026-12-05 | F1245–F1247 |
| Change bid adjustment (placement) | Not stated | — | Not stated | Adding a placement with this setting raises the bid for that placement only. | Not seen on screen | 2026-12-05 | F1248 |
| Computer inventory type | Not stated | — | All inventory | The default inventory type for computers. | Not seen on screen | 2026-12-05 | F1249 |
| Content targeting methods | Not stated | — | Not stated | Several content targeting methods can be combined in one ad group, and ads target any of the selected content. | Not seen on screen | 2026-12-05 | F1250, F1251 |
| Content targeting removal (conversion campaigns) | Ad group settings | — | Not stated | Content targeting is removed from existing conversion campaigns using ad group settings. | Not seen on screen | 2026-12-05 | F1252 |
| Data segment setting when added | Not stated | Smart default; Targeting; Observation | Not stated | Sets how a data segment is applied when it is added to ad groups or campaigns. | Not seen on screen | 2026-12-05 | F1253 |
| Demographic exclusions | Not stated | — | Not stated | Excludes chosen demographic categories so ads are not shown to them; selecting Unknown excludes users whose traits are unidentified. | Not seen on screen | 2026-12-05 | F1254, F1255 |
| Demographic expansion (Demand Gen) | Not stated | — | Not stated | Turning on optimized targeting in Demand Gen also turns on demographic expansion. | Not seen on screen | 2026-12-05 | F1256 |
| Demographic groups | Not stated | — | All demographic groups | Chooses which demographic groups are targeted; all are targeted until you change them. | Not seen on screen | 2026-12-05 | F1257 |
| Demographic settings (Access to opportunities fix) | Not stated | Enable | Not stated | Set all demographics to Enable to fix an Access to opportunities flag. | Not seen on screen | 2026-12-05 | F1258 |
| DSA domain | Not stated | — | Not stated | After enabling a new DSA domain, wait at least 2 days before judging performance results. | Not seen on screen | 2026-12-05 | F1259 |
| Excluded placements | Not stated | — | Not stated | Excludes a placement by its URL, entered without www. | Not seen on screen | 2026-12-05 | F1260 |
| Gender targeting | Not stated | Female; Male; Unknown | Unknown | Targets chosen genders; Unknown is selected by default and keeping it reaches sites that opt out of demographic targeting. | Not seen on screen | 2026-12-05 | F1218, F1220, F1261 |
| Gender targeting (NFL Lineup) | Not stated | — | No targeting | Gender targeting defaults to no targeting when not selected for the NFL Lineup. | Not seen on screen | 2026-12-05 | F1262 |
| Item group (travel feed) | Not stated | — | Not stated | Booking Links are targeted only by item group and ignore keywords, search term matching and brand settings. | Not seen on screen | 2026-12-05 | F1263, F1264 |
| Language (Demand Gen) | Not stated | — | All languages | Sets the languages ads target; language targeting defaults to the ad group level. | Not seen on screen | 2026-12-05 | F1265, F1266 |
| Location (Demand Gen) | Not stated | — | All locations | Sets the locations ads target; location targeting defaults to the ad group level. | Not seen on screen | 2026-12-05 | F1265, F1266 |
| Location of presence (Demand Gen) | Not stated | — | Physically in or often visit the location | The default and recommended setting targets people who are physically in or often visit the location. | Not seen on screen | 2026-12-05 | F1267 |
| Mobile inventory types | Not stated | Mobile app; Mobile app interstitial; Mobile web | Not stated | Selecting all mobile inventory types makes ads always show on mobile inventory. | Not seen on screen | 2026-12-05 | F1268, F1269 |
| NFL Lineup (Placement targeting) | Placement targeting | — | Not stated | Selecting it limits you to a restricted set of extra targeting options. | Not seen on screen | 2026-12-05 | F1270 |
| Observation | Not stated | — | Not stated | Only monitors performance and does not limit reach; data is reported only for ads meeting both observation and targeting criteria. | Not seen on screen | 2026-12-05 | F1271–F1275 |
| Observation or Targeting setting | Not stated | Observation; Targeting | Not stated | Observation monitors performance without changing reach; Targeting narrows the ad group or campaign to selected audiences or content. | Not seen on screen | 2026-12-05 | F1276–F1279 |
| Optimized targeting | Settings tab of an ad group > Optimized targeting section | On; Off; Opt out | On | Optimized targeting uses Google AI to find audiences beyond the ones you selected; you can opt out if you are not looking for new audiences. | Not seen on screen | 2026-12-05 | F1280–F1291 |
| Optimized targeting (Demand Gen) | Not stated | On | Not stated | Turning it on also turns on demographic expansion. | Not seen on screen | 2026-12-05 | F1292 |
| Optimized targeting (product feed campaign) | Not stated | On | Not stated | Google recommends keeping it turned on for the ad group. | Not seen on screen | 2026-12-05 | F1293 |
| Parental status targeting | Not stated | Parent; Not a parent; Unknown | Unknown | Targets chosen parental statuses; Unknown is selected by default and keeping it reaches sites that opt out of demographic targeting. | Not seen on screen | 2026-12-05 | F1218, F1220, F1294 |
| Placement status and bids | Placements page | — | Not stated | Placements can be paused, enabled, removed, edited, or have their bids changed from the Placements page. | Not seen on screen | 2026-12-05 | F1295 |
| Placement targeting mode (Display) | Not stated | Show only on those placements; Show on all eligible placements | Show only on those placements | Chooses whether ads run only on added placements or on all eligible placements based on other targeting, with placement bids raised. | Not seen on screen | 2026-12-05 | F1296, F1297 |
| Placements (Display) | Not stated | — | Not stated | Lets you choose placements where ads can appear on Display Network partner websites and apps. | Not seen on screen | 2026-12-05 | F1298 |
| Placements, topics, gender, age and parental status targeting | Not stated | Targeting | Targeting | Sets the default targeting for placements, topics, gender, age and parental status. | Not seen on screen | 2026-12-05 | F1299 |
| Set specific targeting for devices (Masthead) | Not stated | — | Not stated | Lets you target specific devices; Device Models cannot be selected. | Not seen on screen | 2026-12-05 | F1300 |
| Smart default targeting setting | Not stated | — | Not stated | When an audience is first added, keeps the current audience targeting settings. | Not seen on screen | 2026-12-05 | F1301 |
| Specific mobile carriers | Not stated | — | Not stated | Choosing specific mobile carriers as a target is available in many countries but not all. | Not seen on screen | 2026-12-05 | F1302 |
| Specific webpages targeting | Not stated | exact URLs; page title; category; URL content | Not stated | Targets exact URLs or rules based on page title, category or URL content. | Not seen on screen | 2026-12-05 | F1303 |
| Subdivision status (Travel activity group) | Not stated | Automatic; Excluded | Excluded | Subdivisions start as Excluded and must be set to Automatic through the pencil icon for their activities to be targeted. | Not seen on screen | 2026-12-05 | F1304 |
| Target user group (app campaigns) | Not stated | All users; In-app actions | Not stated | Chooses All users for installs, or In-app actions to target users likely to view, install and then complete an in-app action. | Not seen on screen | 2026-12-05 | F1305, F1306 |
| Targeting method (Display campaigns) | Not stated | Optimized targeting; Targeting; Observation | Optimized targeting | Chooses how Display ads reach audiences; Targeting narrows reach to selected audiences, while Observation does not change who sees ads. | Not seen on screen | 2026-12-05 | F1307–F1310 |
| Targeting method drop-down | Ad group or campaign targeting page | Narrow targeting; Add observations | Not stated | Choose Narrow targeting or Add observations, then pick a method. | Not seen on screen | 2026-12-05 | F1311 |
| Targeting setting when pasting data segments | Not stated | Smart default (recommended); Observation; Targeting | Not stated | Smart default keeps the current targeting settings of existing segments; you can override the setting to Observation or Targeting when pasting. | Not seen on screen | 2026-12-05 | F1312–F1314 |
| Topic targeting (Display) | Ad group pencil icon > Edit topics | Targeting (recommended); Observation | Not stated | Chooses whether selected topics apply as targeting or as observation in a Display ad group. | Not seen on screen | 2026-12-05 | F1315 |
| Video demographic targeting | Not stated | Gender; Age; Parental status; Household income | Not stated | Covers these demographics for video ad groups; household income is available only in select countries. | Not seen on screen | 2026-12-05 | F1316 |
| Wi-Fi traffic targeting | Not stated | — | Not stated | Selecting Wi-Fi traffic targets all Wi-Fi users, whatever carrier they use. | Not seen on screen | 2026-12-05 | F1317 |
| YouTube channels or videos selection | Not stated | — | Not stated | A Display ad group must have at least 10 YouTube channels or videos selected, or the campaign cannot be saved. | Not seen on screen | 2026-12-05 | F1318 |

### Ad group: Budget and bidding

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad group bid mode (Set a target) | Ad group settings > Bid section | Automated bid; Set a target | Automated bid | Ticking Set a target enters a manual target; unticking it returns the ad group to automated bid. | Not seen on screen | 2026-12-05 | F1319–F1322 |
| Ad group default bid (Max CPC) | Not stated | — | Not stated | Sets one bid for all keywords in the ad group; editable with manual bidding, and overridden by keyword or placement bids. | Not seen on screen | 2026-12-05 | F1323–F1327 |
| Ad group default max. CPC bid | Ad groups page > Default max. CPC column | — | Not stated | Sets the maximum cost-per-click default bid for the ad group, applying to keywords and placements that have no bid of their own. | Not seen on screen | 2026-12-05 | F651, F655, F1328–F1338 |
| Ad group target CPA | Target CPA column | — | Not stated | Changes an ad group's target CPA by entering a new value in the dialog and saving. | Not seen on screen | 2026-12-05 | F1339 |
| Bid (Manual CPC, Shopping ad group) | Not stated | — | Not stated | With a Manual CPC bid strategy, you set the bid for the ad group. | Not seen on screen | 2026-12-05 | F1340 |
| Bid adjustments (Display campaigns) | Not stated | — | Not stated | Display-only campaigns can use bid adjustments; bid adjustments cannot be set on keywords in any campaign type. | Not seen on screen | 2026-12-05 | F1341–F1343 |
| Bid strategy (Google-optimized bids, Dynamic ad group) | Not stated | Target CPA | Not stated | For Google-optimized bids, choose an automated bid strategy; Google recommends Target CPA. | Not seen on screen | 2026-12-05 | F1344 |
| CPA and ROAS targets | Not stated | — | Not stated | CPA and ROAS targets can be changed as often and by as much as you like, according to Google. | Not seen on screen | 2026-12-05 | F1345 |
| Default bid (ad group setup) | Not stated | — | Not stated | Some bidding strategies ask for a default bid when the ad group is set up. | Not seen on screen | 2026-12-05 | F1346 |
| Default max CPC or CPC% | Default max CPC or CPC% column | — | Not stated | Edits the ad group's default max CPC or CPC% bid. | Not seen on screen | 2026-12-05 | F1347 |
| Display Network bid (separate) | Not stated | — | Not stated | Sets a separate bid for Display Network placements in a campaign that runs on both Search and Display. | Not seen on screen | 2026-12-05 | F1348 |
| Display Network max. CPC bid | Not stated | — | Not stated | Sets a separate max. CPC bid for clicks that happen only on the Display Network; an optional per-network bid cap. | Not seen on screen | 2026-12-05 | F1349–F1351 |
| Hotel group Max. CPC | Not stated | Excluded | Not stated | Setting Max. CPC to 0 causes an error in a hotel group report; use Excluded instead. | Not seen on screen | 2026-12-05 | F1352 |
| Keyword or targeting bid | Not stated | — | Ad group default bid | A keyword or targeting bid overrides the ad group default; leaving it blank uses the ad group default bid. | Not seen on screen | 2026-12-05 | F1330, F1337, F1343, F1353–F1355 |
| Max. CPC (Shopping subdivision) | Not stated | — | Not stated | Can be edited for a subdivision; applies to Shopping campaigns only. | Not seen on screen | 2026-12-05 | F1356 |
| Max. viewable CPM bid | Not stated | — | Not stated | A viewable CPM bid set at ad group level applies to all keywords and placements in that ad group. | Not seen on screen | 2026-12-05 | F1357 |
| Placement bid | Not stated | — | Not stated | A placement's own bid overrides the ad group default bid. | Not seen on screen | 2026-12-05 | F1323 |
| Target cost per action checkbox (Maximize conversions, in-app actions) | Not stated | — | Not stated | Optional target cost per action checkbox; the guidance is to leave it unticked. | Not seen on screen | 2026-12-05 | F1358 |
| Target cost per install checkbox (tCPI and Maximize conversions installs) | Not stated | — | Not stated | Optional target cost per install checkbox; tick it for tCPI with All users, leave it unticked for Maximize conversions installs. | Not seen on screen | 2026-12-05 | F1359, F1360 |
| Target impression share location | Not stated | Absolute top of page; Top of page; Anywhere on the page | Not stated | Chooses where on the page the target impression share goal aims for. | Not seen on screen | 2026-12-05 | F1361 |
| Target return on ad spend checkbox (Maximize conversion value) | Not stated | On | Not stated | Optional target return on ad spend checkbox; leave it unticked for Maximize conversion value. | Not seen on screen | 2026-12-05 | F1362 |
| Target ROAS target per ad group | Not stated | — | Not stated | Setting individual Target ROAS targets per ad group is not recommended because it can restrict Smart Bidding. | Not seen on screen | 2026-12-05 | F1363 |

### Ad group: Shopping and Performance Max

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad group feed filtering | Not stated | — | Not stated | Google suggests turning it on so shown products match each ad group's theme. | Not seen on screen | 2026-12-05 | F1364 |
| Ad group type (Dynamic ad group) | Not stated | Dynamic | Dynamic | Sets the type of ad group created when you make a Dynamic ad group. | Not seen on screen | 2026-12-05 | F1365 |
| Ad group type (Hotel Ads) | Not stated | Hotel booking links; Travel promotion | Not stated | New Hotel Ads campaigns offer these two ad group options. | Not seen on screen | 2026-12-05 | F1366 |
| Bid for new Everything else product group | Not stated | — | Default ad group bid | A new Everything else product group with no previous bid uses the ad group's default bid. | Not seen on screen | 2026-12-05 | F1367 |
| Custom parameter and Tracking template columns | Attributes | — | Not stated | Enabling these columns under Attributes lets you add tracking templates to product groups. | Not seen on screen | 2026-12-05 | F1368 |
| Exclude listing group or subdivision | Not stated | Exclude | Not stated | Excludes a listing group or subdivision by clicking its green circle and selecting Exclude. | Not seen on screen | 2026-12-05 | F1369 |
| Excluded listing group | Not stated | — | Not stated | Fully excludes a product from a product group. | Not seen on screen | 2026-12-05 | F1370 |
| Hotel group | Not stated | All hotels | All hotels | Defines which hotels the campaign targets; the default targets every hotel in the linked Hotel Center account. | Not seen on screen | 2026-12-05 | F1371 |
| Initial product group (Shopping) | Not stated | — | All products | A new Shopping campaign starts with an All products product group that uses the default max CPC bid. | Not seen on screen | 2026-12-05 | F1372 |
| Max. CPC column (listing group bid) | Not stated | Manual bid; Automatic | Not stated | A product in no listing group must be included in one, with a manual bid or Automatic selected in the max. CPC column. | Not seen on screen | 2026-12-05 | F1373 |
| Product group criteria | Not stated | — | Not stated | A product group includes only products that match all the criteria you select. | Not seen on screen | 2026-12-05 | F1374 |
| Product group inventory channel split (Shopping) | Not stated | Local stores | Not stated | Splits inventory by channel so that selecting local stores targets only local offers. | Not seen on screen | 2026-12-05 | F1375 |
| Products below video ad (product filter) | Not stated | No products; None; specific products | All products from the feed | No products stops products showing in the ad group; None lets all eligible feed products be shown. | Not seen on screen | 2026-12-05 | F1376–F1379 |
| Shopping Bid Simulator bid | Ad groups page > Default max. CPC column | — | Not stated | A bid chosen in the simulator can be applied to the product group; with Display Select the simulator covers only search traffic. | Not seen on screen | 2026-12-05 | F1380–F1382 |
| Subdivision type and status | Not stated | — | Not stated | Type and Status can be edited for a subdivision. | Not seen on screen | 2026-12-05 | F1356 |
| URL options (Shopping subdivision) | Not stated | — | Not stated | Can be edited for a subdivision; applies to Shopping campaigns only. | Not seen on screen | 2026-12-05 | F1356 |

### Ad group: Keywords and matching

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Fix prompt (BMM keywords, Editor) | Not stated | — | Not stated | Converts selected BMM keywords to any match type. | Not seen on screen | 2026-12-05 | F1383 |
| Keyword bid (Max CPC) | Keywords page | — | Not stated | A keyword's own Max CPC overrides the ad group default bid for that keyword. | Not seen on screen | 2026-12-05 | F1327, F1384, F1385 |
| Keyword column (statistics) | Column icon > Attributes | — | Hidden | The Keyword column is hidden by default; check the Keyword box under Attributes and select Apply to show it. | Not seen on screen | 2026-12-05 | F1386, F1387 |
| Keyword match type | Not stated | Broad match; Exact; Phrase; Broad; Negative; Exact match | Broad match | Sets how a keyword matches searches; broad match is the default. Exact or phrase keywords can be switched to broad match in the Match Type column. | Not seen on screen | 2026-12-17 | F1388–F1398 |
| Keyword set for call-only ads and call assets | Not stated | — | Not stated | The keyword set you provide at campaign setup decides where call-only ads and call assets show. | Not seen on screen | 2026-12-05 | F1399 |
| Keyword setting (Display) | Not stated | — | Not stated | Depending on the keyword setting, Display ads may instead show to audiences based on browsing history or other factors. | Not seen on screen | 2026-12-05 | F1400 |
| Keyword text and match type (mobile app) | Mobile app keyword edit screen | — | Not stated | Lets you change a keyword's text or match type in the app. | Not seen on screen | 2026-12-05 | F1401 |
| Negative keyword match type | Not stated | — | Not stated | Set with symbols in Search campaigns; can be changed with the drop-down in the edit view. | Not seen on screen | 2026-12-05 | F1402, F1403 |
| Negative keyword match type (Search) | Not stated | Broad | Broad | A broad negative keyword blocks an ad when the search contains all its terms in any order. | Not seen on screen | 2026-12-17 | F1404 |
| Search term matching (ad group) | Ad groups > Settings > AI Max | On; Off | Not stated | Lets you turn search term matching off for specific ad groups once it is enabled at campaign level. | Not seen on screen | 2026-12-05 | F1191, F1192, F1405 |
| Search Term Matching (AI Max experiment) | Not stated | On; Off | Not stated | Turning it off stops search term matching in the treatment arm only, not in the control arm. | Not seen on screen | 2026-12-05 | F1098, F1148–F1150 |
| Search term matching (AI Max) | Not stated | On | Not stated | Must be turned on for travel-feed Text ads; Google recommends AI-powered targeting with it. | Not seen on screen | 2026-12-05 | F1264, F1406 |
| Search term or landing page exclusion action | Not stated | Add as negative keyword; Add as negative URL | Not stated | Excludes a search term or landing page by adding it as a negative keyword or a negative URL. | Not seen on screen | 2026-12-05 | F1407 |
| Upload of auto-organized keyword ad groups | Not stated | — | Not stated | Keyword ad groups are not applied to the account until you choose to upload them. | Not seen on screen | 2026-12-05 | F1408 |

### Ad group: Audiences and data

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Additional demographics | Not stated | Household income; Parental status | Not stated | Adds household income and parental status to audience selections; age and gender are shown by default. | Not seen on screen | 2026-12-05 | F1409 |
| Audience option | Not stated | Smart default; Observation; Targeting | Not stated | Smart default picks how to use an audience based on the network targeted, Observation collects data without limiting viewers, and Targeting limits ads to the chosen audiences. | Not seen on screen | 2026-12-05 | F1410–F1412 |
| Bid higher for high-value new customers | Not stated | — | Not stated | Raises bids for high-value new customers using the High value existing customers list, without Google autodetection. | Not seen on screen | 2026-12-05 | F1413 |
| Bid higher for lapsed customers | Not stated | — | Not stated | Raises bids for lapsed customers using the Lapsed customers list, without Google autodetection. | Not seen on screen | 2026-12-05 | F1414 |
| Bid higher for new customers | Not stated | — | Not stated | Raises bids for new customers using the Existing customers list, with Google autodetection included. | Not seen on screen | 2026-12-05 | F1415 |
| Combined segment relationship (AND) | Not stated | AND option; Separate lines | Not stated | Combines up to 5 segments in an AND relationship; a combined segment's settings cannot be edited within an ad group. | Not seen on screen | 2026-12-05 | F1416, F1417 |
| Customer Match targeting and observation | Not stated | Targeting; Observation; Exclusions | Not stated | Policy-compliant advertisers can use Observation and Exclusions; accounts meeting the 90-day history and spend conditions can also use Targeting and bid adjustments. | Not seen on screen | 2026-12-05 | F1418, F1419 |
| Lookalike reach | Not stated | Narrow; Balanced; Broad | Not stated | Sets how wide the Lookalike segment reaches. | Not seen on screen | 2026-12-05 | F1420 |
| Lookalike segment mode | Not stated | Suggestion mode | Suggestion mode | Lookalike segments use suggestion mode unless the ad group opts out; a form lets advertisers keep the previous behavior. | Not seen on screen | 2026-12-05 | F1421, F1422 |
| Lookalike segment mode (Demand Gen) | Not stated | Suggestion mode; Targeting Constraint | Suggestion mode | Opting out keeps the original behavior as a Targeting Constraint. | Not seen on screen | 2026-12-05 | F1423 |
| Lookalike segment size | Ad group settings page > Audience section | Broad; Narrow; Balanced | Balanced | Sets the share of target-location users in the segment: broad 10%, balanced 5%, narrow 2.5%; broad is less similar to the seed list. | Not seen on screen | 2026-12-05 | F1424–F1427 |

### Ad group: Ads and assets

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad formats (AI Max, travel Search) | AI Max settings in the ad group | Travel Promotion Ads; Text ads | All formats | Turns on Travel Promotion Ads through the format setting; they can serve without a responsive search ad unless Text ads is also selected. | Not seen on screen | 2026-12-05 | F1428–F1430 |
| Ad formats (Search for travel) | Not stated | Text; Travel Promotion Ads; Booking Links | Not stated | Each ad group needs at least one format enabled; hotel formats and item groups are picked per ad group. | Not seen on screen | 2026-12-05 | F782, F1431 |
| Ad formats (travel ad group) | Not stated | — | Not stated | Keep all relevant ad formats turned on within a single ad group for travel campaigns. | Not seen on screen | 2026-12-05 | F1432 |
| Ad rotation | Not stated | Optimize | Show better-performing ads more often | Chooses ads for clicks in each auction using signals such as keyword, search term, device and location. | Not seen on screen | 2026-12-05 | F1433–F1439 |
| Custom Store Listings | Ad group > Ad Assets advanced options | Custom store listing link; None | Not stated | Links a custom store listing to the ad group; None unlinks it. | Not seen on screen | 2026-12-05 | F1440, F1441 |
| Listing priority (ads-targeted vs country-targeted) | Not stated | — | Ads-targeted custom store listing | Sets which listing wins when an ads-targeted and a country-targeted custom store listing both apply. | Not seen on screen | 2026-12-05 | F1442 |
| URL inclusions (AI Max) | Keywords and ads section | — | Not stated | Adds chosen URLs for AI Max to use, and pinned Responsive Search Ad assets are then not used; needs search term matching, text customization and Final URL expansion on. | Not seen on screen | 2026-12-05 | F1443–F1447 |

### Ad group: Campaign setup

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad group status | Ad groups list > Edit drop-down | Paused; Enable; Pause; Remove | Not stated | Pauses or enables one ad group from its status icon; the Edit drop-down also offers Remove. | Not seen on screen | 2026-12-05 | F1448–F1451 |
| Ad group type | Not stated | Standard | Standard | Standard is the default ad group type. | Not seen on screen | 2026-12-05 | F1452 |
| Ad group type (hotel campaign) | Not stated | Travel Promotion Ads | Not stated | Selecting Travel Promotion Ads as the ad group type creates Travel Promotion Ads in a hotel campaign. | Not seen on screen | 2026-12-05 | F1453 |
| Item group (ad group) | Not stated | — | Not stated | Each ad group can have one item group, which replaces hotel groups and turns on item targeting. | Not seen on screen | 2026-12-05 | F1454 |

### Ad group: Campaign automation

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| AI Max ad formats (ad group) | Ad group AI Max settings | Text ads; Travel Promotion Ads; Booking Links | Not stated | Chooses which formats can serve; at least one must stay selected, and text ads require a responsive search ad. | Not seen on screen | 2026-12-05 | F1455–F1460 |
| URL exclusions | Not stated | — | Not stated | Excludes landing pages that Final URL expansion picks automatically; needs AI Max, Text customization and Final URL expansion on. | Not seen on screen | 2026-12-05 | F1094, F1461, F1462 |
| URL inclusions | Not stated | Off | Not stated | When enabled, pinned assets are not used; turn off it and Final URL expansion to always use pinned assets. | Not seen on screen | 2026-12-05 | F1463–F1465 |

### Ad group: App, lead and video campaigns

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| App URL (iOS App campaigns for engagement) | Advanced Options | — | Not stated | Sets the app page users open after installation; edit it in the App URL field and select Save. | Not seen on screen | 2026-12-05 | F1466, F1467 |

### Ad group: Reporting, experiments and planners

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Date range (Ad groups view) | Not stated | — | Last 30 days | Sets the performance period shown in the default Ad groups view. | Not seen on screen | 2026-12-05 | F1468 |

### Ad group: Brand safety and policy

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Placement, topic and keyword exclusions | Not stated | — | Not stated | Adding multiple exclusions stops ads matching the excluded content in that ad group. | Not seen on screen | 2026-12-05 | F1469 |

## Ad level


### Ad: Ads and assets

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad assets | Not stated | — | Not stated | Recommended to enable at least 3 ad assets. | Not seen on screen | 2026-12-05 | F1470 |
| Ad customizer default value | Not stated | — | Not stated | Supplies alternative text for customized text; if an ad uses more than one customizer, each needs a default value. | Not seen on screen | 2026-12-05 | F1471, F1472 |
| Ad status (pause or enable) | Ads list menu | Pause; Enable | Not stated | Pauses or resumes an individual ad from the Ads list. | Not seen on screen | 2026-12-05 | F1473 |
| Ad-level URL options | Not stated | — | Not stated | Saving a change to ad-level URL options sends the ad for review and removes the old ad. | Not seen on screen | 2026-12-05 | F1474 |
| Adaptive layouts (Demand Gen) | Not stated | — | Checked | Checkbox for adaptive layouts; checked by default in existing Demand Gen campaigns. | Not seen on screen | 2026-12-05 | F1475 |
| Affiliate location assets | Not stated | — | Not stated | Links store locations when products are sold through third-party retail chains. | Not seen on screen | 2026-12-05 | F1476 |
| AI label (asset) | Not stated | Label the asset as AI; Not to label it | Not stated | Chooses, when managing AI labels in campaign creation, whether each asset is labelled as AI. | Not seen on screen | 2026-12-05 | F1477 |
| AI label setting | Not stated | — | Not stated | Using the AI label does not by itself guarantee regulatory compliance; it is available in several Google ad and feed tools. | Not seen on screen | 2026-12-05 | F1478–F1484 |
| Animated images (Demand Gen) | Not stated | — | Checked | Checkbox for animated images; checked by default in existing Demand Gen campaigns. | Not seen on screen | 2026-12-05 | F1475 |
| Asset generation panel (regenerate pre-filled assets) | Not stated | Generate assets | Not stated | Regenerates pre-filled assets after the information is changed, which also clears the chat content. | Not seen on screen | 2026-12-05 | F1485 |
| Asset group and ad rows (Associations view filter) | Associations view > filter settings | — | Filtered out | Asset group and ad rows must be enabled in the filter settings to show in Associations view. | Not seen on screen | 2026-12-05 | F1486 |
| Asset group scheduling | Not stated | — | Not stated | Switches holiday or seasonal asset groups on at a set time. | Not seen on screen | 2026-12-05 | F1487 |
| Asset groups (Performance Max) | Not stated | — | Not stated | Lets you create one or more asset groups, each built around one theme or audience, before or after launch. | Not seen on screen | 2026-12-05 | F1488, F1489 |
| Asset level (account or campaign) | Not stated | Campaign level | Not stated | Sets whether a new asset is added at account or campaign level; Google recommends one of them for best results. | Not seen on screen | 2026-12-05 | F1490 |
| Auto-generate assets (Performance Max) | Not stated | — | Auto-generate assets | Google auto-generates assets by default, and a Performance Max campaign can be launched without assets. | Not seen on screen | 2026-12-05 | F1491, F1492 |
| Auto-generated video ads (Demand Gen) | Not stated | Enable; Disable | Not stated | Turns auto-generated video ads on or off at ad level; App and Performance Max disable them when you upload your own videos. | Not seen on screen | 2026-12-05 | F1493, F1494 |
| Automatically created assets (Performance Max) | Performance Max campaign settings | Off | Not stated | Lets you turn off unwanted auto-generated assets in Performance Max campaigns. | Not seen on screen | 2026-12-05 | F1495 |
| Automatically shown assets | Not stated | Opt out | Not stated | Advertisers can opt out of automatically shown assets. | Not seen on screen | 2026-12-05 | F1496 |
| Basic contact questions (lead form) | Not stated | — | Not stated | Requires at least one basic contact question to be selected before the lead form can continue. | Not seen on screen | 2026-12-05 | F1497 |
| Bookings | Not stated | On | On | On by default only for eligible verticals with an active booking integration on the Business Profile. | Not seen on screen | 2026-12-05 | F1498 |
| Brand colors (generated assets) | Not stated | — | Not stated | Sets the default primary and secondary colors used for generated assets. | Not seen on screen | 2026-12-05 | F1499, F1500 |
| Brand font (generated assets) | Not stated | — | Most recently used font | Sets the default font, taken from existing brand guidelines when the final URL was used there. | Not seen on screen | 2026-12-05 | F1501 |
| Brand guidelines (asset group) | Edit assets > Brand guidelines | Update brand guidelines | Not stated | Lets you update an asset group's brand guidelines from Edit assets. | Not seen on screen | 2026-12-05 | F1502 |
| Bulk edit options (app assets) | Not stated | Edit; Find and replace; Add text; Change case | Not stated | Offers these bulk editing options for app assets. | Not seen on screen | 2026-12-05 | F1503 |
| Business name and logo | Not stated | — | Not stated | Lets you set the business name and logo at campaign or account level instead of the auto-detected ones. | Not seen on screen | 2026-12-05 | F1504 |
| Call asset schedule (Advanced options) | Advanced options | — | Not stated | A call asset can be scheduled to show only on set days and hours. | Not seen on screen | 2026-12-05 | F1505 |
| Call assets (responsive search ads) | More Asset Types | — | Not stated | Adds call assets to responsive search ads. | Not seen on screen | 2026-12-05 | F1506 |
| Call to action | Not stated | Automated by default; Chosen from a list; Sign up; Subscribe; Selected from a list | Automated | Sets the call-to-action button; one is required, and it is automated by default or picked from a list that matches the goal. | Not seen on screen | 2026-12-05 | F1507–F1510 |
| Call to action (asset group) | Not stated | Automated; chosen from a list | Automated | A call to action is required, one per asset group, either automated by default or chosen from a list. | Not seen on screen | 2026-12-05 | F1511 |
| Call to Action (CTA) | Not stated | — | Not stated | Enabling a call to action increases engagement. | Not seen on screen | 2026-12-05 | F1512 |
| Call-only ad or call asset | Not stated | — | Not stated | Can be disabled to stop unwanted calls. | Not seen on screen | 2026-12-05 | F1513 |
| Call-to-action button type (location assets) | Not stated | Phone calls; Directions; Lead form submissions; Appointments | Not stated | Chooses the call-to-action button shown on ads, depending on business and campaign settings. | Not seen on screen | 2026-12-05 | F1514 |
| Callouts per business category (pay-per-lead) | Not stated | — | Not stated | Select up to 6 structured callouts per business category. | Not seen on screen | 2026-12-05 | F1515–F1517 |
| Campaign-level RSA headlines and descriptions | Not stated | — | Not stated | Campaign-level headlines and descriptions apply to all enabled RSAs in the campaign. | Not seen on screen | 2026-12-05 | F1518 |
| Carrier code (call asset, Brazil) | Not stated | — | Not stated | In Brazil, call asset numbers need a carrier code for the carrier you choose. | Not seen on screen | 2026-12-05 | F1519 |
| Chain stores (location asset) | Not stated | — | Not stated | Adds chain stores by selecting one or several chains from the list for a chosen country. | Not seen on screen | 2026-12-05 | F1520 |
| Companion videos | Not stated | — | Not stated | Can be enabled only after two unique YouTube videos are added. | Not seen on screen | 2026-12-05 | F1521 |
| Conversational experience (responsive search ad) | Not stated | — | Not stated | Lets eligible accounts use the conversational experience when building or editing a responsive search ad. | Not seen on screen | 2026-12-05 | F1522, F1523 |
| Countdown time zone | Not stated | Ad viewer's time zone; Account time zone | Not stated | Counts down to the end time in each viewer's time zone or in the Google Ads account's time zone. | Not seen on screen | 2026-12-05 | F1524, F1525 |
| Create a new video asset during Performance Max setup | Performance Max campaign setup | Need a new video | Not stated | Lets you create a video asset during Performance Max campaign setup. | Not seen on screen | 2026-12-05 | F1526 |
| Create duplicate (copy ads) | Not stated | — | Not stated | Copies ads that already exist in the destination; leave it unchecked to avoid duplicates. | Not seen on screen | 2026-12-05 | F1527 |
| Dealership locator (lead form qualifying question) | Qualifying questions | — | Not stated | Adds a dealership locator by selecting the preferred dealership qualifying question. | Not seen on screen | 2026-12-05 | F1528 |
| Default ad type (Display Network) | Not stated | Responsive display ads; Responsive ads | Responsive display ads | Responsive display ads have replaced responsive ads as the default ad type for the Display Network. | Not seen on screen | 2026-12-05 | F1529, F1530 |
| Default text (keyword insertion) | Not stated | — | Not stated | The default word is used when no ad group keyword can replace the insertion code or the keyword is too long to fit. | Not seen on screen | 2026-12-05 | F1531, F1532 |
| Default text (location insertion) | Not stated | — | Not stated | Shows when a location cannot be inserted; location-insertion ads need 3 headlines without it or default text. | Not seen on screen | 2026-12-05 | F1533, F1534 |
| Duplicate ads when pasting | Not stated | — | Not stated | Tick the option to create duplicate ads when a pasted ad already exists in the destination ad group. | Not seen on screen | 2026-12-05 | F1535 |
| Dynamic ad options (promotion text) | More options | — | Not stated | When Dynamic ad options is checked, promotion text can be entered for the ad. | Not seen on screen | 2026-12-05 | F1536 |
| Dynamic callouts | Not stated | — | Not stated | Keeping them enabled gives the system more chances to show assets; Google selects which eligible callouts to show. | Not seen on screen | 2026-12-05 | F1537, F1538 |
| Dynamic image assets | Not stated | — | Not stated | Once turned on, Google AI picks images from the landing page and adds them to ads automatically. | Not seen on screen | 2026-12-05 | F1539, F1540 |
| Dynamic sitelinks | Not stated | Enabled | Not stated | Keeping it enabled gives Google more chances to show assets with your ads. | Not seen on screen | 2026-12-05 | F1541 |
| Dynamic structured snippet | Not stated | — | Not stated | Pausing it stops it serving, but it stays available to re-enable. | Not seen on screen | 2026-12-05 | F1542 |
| Dynamic text type (Ad customizer) | Not stated | IF function; Countdown | Not stated | Typing a brace opens dynamic text types; IF inserts specific text when a device or audience condition is met. | Not seen on screen | 2026-12-05 | F1543–F1546 |
| Email lead notifications | Notifications section | — | Not stated | Sends lead notifications to an email address entered when setting up the lead form asset. | Not seen on screen | 2026-12-05 | F1547 |
| Feed selection for creative | Not stated | — | All available feeds | Lets you pick individual feeds, or several at a time, using feed labels. | Not seen on screen | 2026-12-05 | F1548 |
| Final URL for mobile (Ad URL options) | Ad URL options | — | Not stated | Separate mobile landing pages, such as AMP pages, are entered in this field. | Not seen on screen | 2026-12-05 | F1549 |
| Final URL text shown in ad | Not stated | — | Only the domain of the final URL | By default only the domain of the final URL appears in the ad text. | Not seen on screen | 2026-12-05 | F1550 |
| Google banner template (EU consent) | Not stated | — | Not stated | Keep the recommended Google banner template option enabled to comply with the Google EU User Consent Policy. | Not seen on screen | 2026-12-05 | F1551 |
| Google forwarding numbers (call assets) | Not stated | — | Not stated | Calls only match if forwarding numbers were enabled for call assets and call-only ads when the calls arrived. | Not seen on screen | 2026-12-05 | F1552 |
| Google Maps locations link | Not stated | — | Not stated | If no Business Profile or chain option works, up to 10 Google Maps locations can be linked to the Ads account. | Not seen on screen | 2026-12-05 | F1553 |
| Headline and description order (responsive search ad) | Not stated | — | Any order | Controls whether headlines and descriptions can appear in any order in the ad. | Not seen on screen | 2026-12-05 | F1554 |
| Image enhancements | Not stated | Opt out | Not stated | Opting out is advised, because image enhancements can crop your own AI label. | Not seen on screen | 2026-12-05 | F1555 |
| Image enhancements (App) | Not stated | On; Off | Not stated | Can be turned off at any time; App campaigns turn it on when a performance opportunity is detected. | Not seen on screen | 2026-12-05 | F1556, F1557 |
| Image enhancements (Demand Gen) | Not stated | On; Off | On | Can be turned off at any time; new Demand Gen campaigns enable image enhancements by default. | Not seen on screen | 2026-12-05 | F1556, F1557 |
| Keyword insertion | Not stated | Manual method | Not stated | Can correct misspelled keywords or show default text; in the manual method, insert {keyword:default text} where the keyword should appear. | Not seen on screen | 2026-12-05 | F1558–F1561 |
| Landing page preview | Final URL card | On; Off | On | Shows a landing page preview for new campaigns; turn it off by unchecking the box in the Final URL card. | Not seen on screen | 2026-12-05 | F1562, F1563 |
| Location assets | Campaigns > Assets | — | Not stated | Turns on location assets by linking a verified Business Profile or selecting specific chain locations. | Not seen on screen | 2026-12-05 | F1564–F1566 |
| Location assets (Performance Max with Vehicle Feeds) | Not stated | — | Not stated | Removing these location assets from the campaign opts it out of local actions. | Not seen on screen | 2026-12-05 | F1567 |
| Merchant photos | Not stated | — | Not stated | Lets an advertiser opt out of showing merchant photos, which may reduce ad performance. | Not seen on screen | 2026-12-05 | F1568 |
| Messages | Not stated | On | On | Lets prospective customers start text or email conversations through the ad. | Not seen on screen | 2026-12-05 | F1569 |
| Number of AI-generated images | Not stated | — | Not stated | Sets how many generated images to choose from when generating an image with AI, up to 8. | Not seen on screen | 2026-12-05 | F1570 |
| Page feed custom labels | Not stated | — | Not stated | Chooses which page-feed URLs feed ads for each asset group. | Not seen on screen | 2026-12-05 | F1571 |
| Promotion start and end dates | Not stated | — | Not stated | Start and end dates set the window in which the promotion runs. | Not seen on screen | 2026-12-05 | F1572 |
| Promotion type | Not stated | monetary discount; percent discount; up to monetary discount; up to percent discount | Not stated | Chooses the kind of discount a promotion shows. | Not seen on screen | 2026-12-05 | F1573 |
| Promotional text and headlines (multiple versions) | Not stated | — | Not stated | Lets you upload several versions of promotional text and headlines, and Google selects among them. | Not seen on screen | 2026-12-05 | F1574 |
| Remove automated asset | Assets > Edit dropdown | Remove | Not stated | Removes an automated asset through the Edit dropdown beside its name. | Not seen on screen | 2026-12-05 | F1575 |
| Reported calls | Not stated | On | Not stated | Reported calls are turned on per ad, not for the whole business. | Not seen on screen | 2026-12-05 | F1576 |
| Responsive Display ads (app dynamic remarketing) | Not stated | — | Not stated | Google recommends enabling Responsive Display ads for dynamic remarketing for apps. | Not seen on screen | 2026-12-05 | F1577 |
| Sitelink, callout and call assets | Not stated | — | Filled in | These assets are filled in by default when building ads. | Not seen on screen | 2026-12-05 | F1578 |
| Sitelinks source (ad group or asset group) | Not stated | — | Not stated | Removing ad group level sitelinks restores the default use of campaign-level sitelinks. | Not seen on screen | 2026-12-05 | F1579, F1580 |
| Smart campaign ad text | Not stated | — | Not stated | Ad text of a Smart campaign can be changed at any time. | Not seen on screen | 2026-12-05 | F1581 |
| Store ratings | Not stated | On; Off | On | Can be turned off for ads using the steps on the page; once a store has a rating, it shows by default. | Not seen on screen | 2026-12-05 | F1582, F1583 |
| Suggested assets review | Not stated | — | Not stated | Lets you review each suggested Google-optimized asset before it appears in ads, even if you opted out of full automation. | Not seen on screen | 2026-12-05 | F1584–F1586 |
| Text customization | Asset optimization panel | Off | Not stated | Turns text customization on or off using its checkbox. | Not seen on screen | 2026-12-05 | F1587, F1588 |
| Text customization (commerce media) | Asset optimization | — | Not stated | Must stay unchecked and disabled for commerce media campaigns. | Not seen on screen | 2026-12-05 | F1589 |
| Upload assets manually (asset group) | Asset group | — | Not stated | Overrides system-generated defaults or billing names by uploading assets manually within the asset group. | Not seen on screen | 2026-12-05 | F1590 |
| Use forwarding number (call asset) | Not stated | Yes; No | No | Chooses whether a call asset uses a forwarding number. | Not seen on screen | 2026-12-05 | F1591 |
| Verified business information asset | Not stated | — | Not stated | Once verified, it is automatically enabled to serve in ads. | Not seen on screen | 2026-12-05 | F1592 |
| Webhook integration (lead form) | Other data integration options | — | Not stated | Lets you enter a webhook URL and key to connect the lead form to a CRM. | Not seen on screen | 2026-12-05 | F1593 |
| Wizard-suggested assets | Ad Strength wizard | — | Pre-selected | Lets you deselect any suggested asset you do not want. | Not seen on screen | 2026-12-05 | F1594 |
| Zalo URL | Not stated | Custom URL name; Account ID; Default URL | Default URL | A custom URL name or the account ID can be used instead of the default URL. | Not seen on screen | 2026-12-05 | F1595 |

### Ad: Creative formats

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad format (Demand Gen) | Not stated | Video and hotels; single image ad; carousel image ad | Video and hotels | Chooses the ad format; the hotel feed does not show for single image or carousel image ads. | Not seen on screen | 2026-12-05 | F1596, F1597 |
| Ad preview view | Ad preview toggle (top right corner) | By Property; By Format | Not stated | Switches the ad preview between By Property and By Format views. | Not seen on screen | 2026-12-05 | F1598 |
| Ad type (Display Network) | Not stated | — | Responsive display ads | Responsive display ads are the default ad type for the Display Network. | Not seen on screen | 2026-12-05 | F1599 |
| Adaptive layouts (image enhancements) | Not stated | Checked | Checked | Allows adaptive layouts in image enhancements; the checkbox is checked by default. | Not seen on screen | 2026-12-05 | F1600 |
| AI label | Not stated | — | Not stated | Using the AI label setting does not guarantee legal compliance. | Not seen on screen | 2026-12-05 | F1601 |
| AI label (YouTube video) | Not stated | — | Not stated | Lets you set the AI label when selecting a YouTube video that is not in the asset library. | Not seen on screen | 2026-12-05 | F1602 |
| Animated images (image enhancements) | Not stated | Checked | Checked | Allows animated images in image enhancements; the checkbox is checked by default. | Not seen on screen | 2026-12-05 | F1600 |
| Audio ad duration | Not stated | Non-skippable at 6-15 seconds; Skippable at 15-30 seconds; Custom at 6-30 seconds | Not stated | Sets the length of an audio ad as non-skippable, skippable or custom. | Not seen on screen | 2026-12-05 | F1603 |
| Auto end screens | Not stated | — | Not stated | When auto end screens are on, YouTube end screens do not appear. | Not seen on screen | 2026-12-05 | F1604 |
| Auto-generated video ads | Ad settings | On; Off | On | Creates video ads automatically for new campaigns; they turn off once you upload your own videos, and can be turned off in ad settings. | Not seen on screen | 2026-12-05 | F1605–F1607 |
| Content shelf (Masthead) | Not stated | — | Not stated | Adds an optional shelf of 2 to 5 unique videos on TV screens. | Not seen on screen | 2026-12-05 | F1608 |
| Creative types (Demand Gen) | Not stated | Image; Video | Image and Video | Image and Video creative types are selected by default in Demand Gen ads. | Not seen on screen | 2026-12-05 | F1609 |
| Description and long headline fields | Not stated | — | Blank | Blank by default in the automatically created multi-format ad; they must be provided when the campaign is changed. | Not seen on screen | 2026-12-05 | F1610, F1611 |
| Desired video duration (Trim video) | Trim video > Desired video duration section | — | Not stated | Lets you select the desired duration of a trimmed video. | Not seen on screen | 2026-12-05 | F1612 |
| Display ad format (responsive or uploaded) | Not stated | Responsive; Uploaded Display ads | Responsive | Display ads are responsive unless uploaded Display ads are used. | Not seen on screen | 2026-12-05 | F1613 |
| Enhanced images to animate | Not stated | — | Not stated | Choose which enhanced images to animate. | Not seen on screen | 2026-12-05 | F1614 |
| Generated text (Demand Gen video creative optimizations) | Not stated | — | Not stated | Adds generated text to Demand Gen video ads; the box is ticked by default. | Not seen on screen | 2026-12-05 | F1615 |
| Google Ads environment (Google Web Designer) | Not stated | — | Not stated | Assets built in Google Web Designer must be created with this environment selected. | Not seen on screen | 2026-12-05 | F1616 |
| Google AI image enhancements | Not stated | Crop; Uncrop; Animate; Blur; Filter | Not stated | Google AI can enhance uploaded images with these options. | Not seen on screen | 2026-12-05 | F1617 |
| Image Enhancement (Performance Max) | Settings > Asset optimization | On; Off | Not stated | Opts a Performance Max campaign in or out of image enhancements; can be changed at any time. | Not seen on screen | 2026-12-05 | F1618–F1622 |
| Landing page images (Performance Max) | Settings > Asset optimization | On; Off | Not stated | Lets Google use landing page images in Performance Max ads; set with its checkbox under Asset optimization. | Not seen on screen | 2026-12-05 | F1618, F1620, F1623–F1627 |
| Landing page previews (Demand Gen video creative optimizations) | Not stated | — | Not stated | Adds landing page previews to Demand Gen video ads; the box is ticked by default. | Not seen on screen | 2026-12-05 | F1615 |
| Location information on video ads | Not stated | — | On | Location information shows on video ads unless the advertiser explicitly opts out. | Not seen on screen | 2026-12-05 | F1628 |
| Logo (YouTube formats) | Not stated | — | Not stated | YouTube formats use only the square logo uploaded during ad creation, not the YouTube channel logo. | Not seen on screen | 2026-12-05 | F1629 |
| Logo and business name | Not stated | — | Not stated | Must be added during copy-and-paste, because Video Action Campaigns lack these settings. | Not seen on screen | 2026-12-05 | F1630 |
| Optional creative options (Video action) | Not stated | Sitelink assets; Lead form assets; Product feeds from Merchant Center | Not stated | Adds a creative option to Video action ads; only one option can serve at a time, and only on the mobile skippable in-stream format. | Not seen on screen | 2026-12-05 | F1631–F1634 |
| Pre-generated videos selection | Not stated | — | Not stated | Chooses which suggested pre-generated videos to use; you can edit their color and font before accepting. | Not seen on screen | 2026-12-05 | F1635, F1636 |
| Product Feed option (CPM Masthead) | Not stated | Product Feed | Not stated | Works only with CPM Masthead on mobile. | Not seen on screen | 2026-12-05 | F1637 |
| QR codes (Connected TV performance ads) | Not stated | — | Not stated | Offers QR codes for performance ads on Connected TV alongside standard call-to-action options. | Not seen on screen | 2026-12-05 | F1638 |
| Resized videos (Demand Gen video creative optimizations) | Not stated | — | Not stated | Lets Google resize videos for Demand Gen ads; the box is ticked by default. | Not seen on screen | 2026-12-05 | F1615 |
| Shorter videos (Demand Gen video creative optimizations) | Not stated | — | Not stated | Lets Google create shorter video versions for Demand Gen ads; the box is ticked by default. | Not seen on screen | 2026-12-05 | F1615 |
| Shorts action buttons | Not stated | — | Not stated | Advertiser settings change which action buttons are visible on Shorts ads; the comment button hides when comments are off. | Not seen on screen | 2026-12-05 | F1639, F1640 |
| Shorts image ad format | Not stated | — | Not stated | Selects four product images from the Merchant Center feed for the Shorts image format. | Not seen on screen | 2026-12-05 | F1641 |
| Sound in Playable ads | Not stated | — | Not stated | Sound must not be enabled before the user interacts with the Playable ad. | Not seen on screen | 2026-12-05 | F1642 |
| Thumbnail (in-feed video ad) | Not stated | — | Not stated | Choose one of 4 thumbnails taken from the video. | Not seen on screen | 2026-12-05 | F1643 |
| Trimmed video segments | Not stated | — | Not stated | When editing a trimmed video, up to 2 segments can be selected from the original video. | Not seen on screen | 2026-12-05 | F1644 |
| Upload destination for generated videos | Not stated | Default linked YouTube channel; Video ad storage channel | Default linked YouTube channel | Changes where generated videos are uploaded, from the default linked YouTube channel to a video ad storage channel. | Not seen on screen | 2026-12-05 | F1645 |
| Uploaded display ad | Not stated | — | Not stated | Appears only when Google Display Network is the selected ad channel. | Not seen on screen | 2026-12-05 | F1646 |
| Video enhancements (Demand Gen) | Campaign settings > Asset optimization > Video | On; Off | On | Enhances Demand Gen video ads; on by default for new campaigns and can be turned off by unchecking Enhancement. | Not seen on screen | 2026-12-05 | F1647–F1649 |
| Video formats (asset group) | Not stated | — | Not stated | Chooses video formats based on where the ads run; up to 5 videos can be added to an asset group. | Not seen on screen | 2026-12-05 | F1650 |
| Video formats shown (Demand Gen) | Not stated | — | All formats | Limits videos to chosen formats by selecting at least one video per format; a video that does not meet a format's requirements cannot be selected for it. | Not seen on screen | 2026-12-05 | F1651–F1653 |
| Video layout (Masthead) | Not stated | Immersive | Immersive | Sets the layout of the Masthead video on TV screens; Immersive is the default layout. | Not seen on screen | 2026-12-05 | F1608 |
| Video mute (Asset library videos) | Not stated | — | Muted | Videos created in the Asset library are muted by default. | Not seen on screen | 2026-12-05 | F1654 |
| Video template (Asset Library) | Not stated | — | Not stated | Choose an Asset Library template to make a video from your branding, images and video-friendly messaging. | Not seen on screen | 2026-12-05 | F1655 |
| Voice-over volume | Not stated | — | 100% | Sets the voice-over volume of a video; it defaults to 100%. | Not seen on screen | 2026-12-05 | F1656 |

### Ad: Shopping and Performance Max

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Asset group URL options | Not stated | Tracking template; Final URL suffix; Custom parameters | Not stated | Sets URL tracking fields for an asset group, using the ValueTrack parameters that Performance Max supports. | Not seen on screen | 2026-12-05 | F1657–F1659 |
| Custom labels for page-feed URLs | Asset group settings | — | Not stated | Uses custom labels to select page-feed URLs; the page feed must be attached to the campaign. | Not seen on screen | 2026-12-05 | F1660 |
| Final URL expansion (commerce media) | Asset optimization | — | Not stated | Must stay unchecked and disabled for commerce media campaigns. | Not seen on screen | 2026-12-05 | F1589 |
| Final URL expansion (Performance Max) | Asset group settings | On | Not stated | When turned on, a page feed acts as a strong signal that prioritizes key pages. | Not seen on screen | 2026-12-05 | F1661 |
| Hotel callout association | Assets in the Campaigns menu | — | Not stated | Associates a hotel callout with an entity by selecting its checkbox, then Add to, then the entity. | Not seen on screen | 2026-12-05 | F1662, F1663 |
| Listing group channel split (Performance Max) | Not stated | Local stores | Not stated | Splits listing groups by channel so that selecting local stores targets only local offers. | Not seen on screen | 2026-12-05 | F1664 |
| Listing groups (Performance Max) | Not stated | — | All products in the Merchant Center account | Sets which products the asset group uses; listing groups are required. | Not seen on screen | 2026-12-05 | F1665 |
| Prioritized products checkbox | Not stated | Ticked; Not ticked | Not stated | When not ticked, the whole feed is used as the asset by default. | Not seen on screen | 2026-12-05 | F1666, F1667 |
| Search themes (Performance Max asset group) | Not stated | — | Not stated | Lets you add search themes to a Performance Max asset group. | Not seen on screen | 2026-12-05 | F1668 |
| Sourced videos (Performance Max) | Asset optimization; Asset group section | On; Off | On | Tick the checkbox to turn on sourced videos, or clear it to turn them off. | Not seen on screen | 2026-12-05 | F1669–F1671 |
| URL Contains rules (asset group) | Asset group settings | — | Not stated | Includes all URLs that contain a given path, such as /shoes. | Not seen on screen | 2026-12-05 | F1672 |
| URL exclusions (Performance Max) | Not stated | — | Not stated | URL exclusions can be added only while Final URL expansion is turned on. | Not seen on screen | 2026-12-05 | F1673 |
| View-in-your-space AR option (Shopping) | Not stated | — | Not stated | Offered only for free listings of products with a 3D badge; not offered for products with 3D models. | Not seen on screen | 2026-12-05 | F1674, F1675 |
| Ways to add hotel asset groups (Performance Max for travel goals) | Not stated | — | Not stated | After creating the campaign, 3 options are available for adding asset groups for hotels. | Not seen on screen | 2026-12-05 | F1676 |

### Ad: App, lead and video campaigns

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad group deferred deep link (App URL) | App campaign assets > Advanced options > App URL | — | Not stated | Sets the in-app page URL that the deferred deep link opens; editing the App URL field updates it. | Not seen on screen | 2026-12-05 | F1677, F1678 |
| App asset platform | Not stated | Android; iOS | Not stated | When creating an app asset you choose the Android or iOS version of the app. | Not seen on screen | 2026-12-05 | F1679 |
| Call to action as QR code (YouTube Select video) | Not stated | — | Not stated | Shows the call to action as a QR code on TV screens when its checkbox is selected. | Not seen on screen | 2026-12-05 | F1680 |
| Deep link type | Not stated | App Links; Universal Links | Not stated | Google recommends App Links for Android and Universal Links for iOS when enabling deep links. | Not seen on screen | 2026-12-05 | F1681 |
| Lead form optimization | Not stated | More volume | More volume | Changes cost per lead and lead count; the default More volume uses fewer steps and may bring more leads with lower interest. | Not seen on screen | 2026-12-05 | F1682, F1683 |
| Qualifying question answers (lead form) | Not stated | — | Not stated | Each qualifying question takes one or more multiple-choice answers; later answer options can change based on earlier choices. | Not seen on screen | 2026-12-05 | F1684, F1685 |
| Show final URL as QR code on TV screens | Not stated | — | Not stated | Shows the final URL as a QR code on TV screens when its checkbox is selected. | Not seen on screen | 2026-12-05 | F1680 |
| Video enhancements (Video reach) | Not stated | On; Off | On | Adds vertical versions of your videos; can be turned off by unticking the vertical versions checkbox. | Not seen on screen | 2026-12-05 | F1686, F1687 |

### Ad: Brand safety and policy

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Appeal for policy exemption | Not stated | — | Not stated | Ticking it submits ads with policy violations for review. | Not seen on screen | 2026-12-05 | F1688 |
| Brand verification request | Fix on the disapproved asset > Verify | — | Not stated | Lets you request brand verification by entering the trademark registration number and country. | Not seen on screen | 2026-12-05 | F1689 |

### Ad: Targeting and delivery

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Audiences (asset group) | Asset group > Audiences section | Existing audience | Not stated | Select an existing audience or create a new one in the asset group's Audiences section. | Not seen on screen | 2026-12-05 | F1690 |

### Ad: Analytics and tagging

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Tracking template (sitelink) | Edit > Sitelink URL options | — | Not stated | Sets the tracking template for a sitelink. | Not seen on screen | 2026-12-05 | F1691, F1692 |

## Tools level


### Tools: Conversions and goals

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Account conversion goals (default) | Not stated | — | Not stated | Default account goals are filled in automatically and can be removed. | Not seen on screen | 2026-12-05 | F1693 |
| Account default (conversion actions) | Not stated | — | Not stated | Decides which conversion actions feed the Conversions reporting column when there are several; new goals are not account-default. | Not seen on screen | 2026-12-05 | F1004, F1694 |
| Account default conversion actions (app link) | Not stated | Purchase; Add to cart; Checkout started | Purchase; Add to cart; Checkout started | Linking an account creates a purchase conversion action and sets suggested conversion actions as the account default. | Not seen on screen | 2026-12-05 | F1695, F1696 |
| Account-default conversion goal | Not stated | — | Not stated | Makes a conversion action an account-default goal, which applies to all campaigns that use account-default settings. | Not seen on screen | 2026-12-05 | F1697–F1701 |
| Account-default conversion goals setting | Not stated | — | Not stated | Unchecking it leaves a conversion action out of the Conversions column. | Not seen on screen | 2026-12-05 | F1702 |
| Account-default goal | Not stated | — | Account-default goal | New campaigns automatically use the account-default goal for bidding and reporting; changing it needs manager access. | Not seen on screen | 2026-12-05 | F1703, F1704 |
| Account-default goal setting | Goals menu > Summary > Edit goal | On | Not stated | When on, the goal's primary actions count across campaigns in reporting and bidding, except campaigns with campaign-specific goals. | Not seen on screen | 2026-12-05 | F1705–F1709 |
| Action (conversion action type) | Action drop-down | Web page visit; event; pagetype; dynx_pagetype; ecomm_pagetype; edu_pagetype; flight_pagetype; hotel_pagetype; hrental_pagetype; job_pagetype; listing_pagetype; local_pagetype; travel_pagetype | Web page visit | Extra Action options appear depending on the tag parameters on the site; the drop-down defaults to Web page visit. | Not seen on screen | 2026-12-05 | F1710, F1711 |
| Action optimization (imported conversion) | Not stated | — | Not stated | Change the action optimization settings in Google Ads so an imported conversion can be used for bidding. | Not seen on screen | 2026-12-05 | F1712 |
| Action optimization setting (UA and GA4 actions) | Not stated | — | Not stated | Can be swapped manually or by applying Google Ads recommendations; projected metric changes can be reviewed before saving. | Not seen on screen | 2026-12-05 | F1713–F1716 |
| ActiveCampaign API Access URL and Key | Settings > Developer | — | Not stated | Holds the ActiveCampaign API Access URL and Key that the integration needs. | Not seen on screen | 2026-12-05 | F1717 |
| ad_impression conversion event | Not stated | — | Not stated | Reserved for tROAS ad revenue campaigns; it cannot be selected in other campaign types. | Not seen on screen | 2026-12-05 | F1718 |
| Additional scripts (Shopify checkout) | Settings > Checkout (Shopify admin) | Disable script | Not stated | Lets you disable an additional checkout script; then check Google tags to confirm events still arrive. | Not seen on screen | 2026-12-05 | F1719–F1721 |
| Adjusted value currency (conversion adjustment) | Not stated | — | Not stated | Sets the currency of an adjusted conversion value; if none is given, the currency set for the conversion in Google Ads is used. | Not seen on screen | 2026-12-05 | F1722 |
| API access (Salesforce) | Not stated | — | Not stated | Linking to Salesforce fails unless the API is enabled in Salesforce settings. | Not seen on screen | 2026-12-05 | F1723, F1724 |
| App analytics provider | Not stated | Other provider | Not stated | Picks your app analytics provider; if it is not listed, choose Other provider and enter its ID. | Not seen on screen | 2026-12-05 | F1725 |
| App conversion tracking method | Not stated | Google Analytics; Google Play; Third-party app analytics | Not stated | Chooses which tool tracks app conversions. | Not seen on screen | 2026-12-05 | F1726 |
| App install conversion value | Not stated | A value in U.S. dollars per conversion; Choose not to use a conversion value | Not stated | Sets a dollar value per install conversion, or opts out of using a conversion value. | Not seen on screen | 2026-12-05 | F1727 |
| App install tracking (Firebase or third-party analytics) | Not stated | — | Captured by default | App installs and first opens after an ad click are captured when using Firebase or most third-party app analytics providers. | Not seen on screen | 2026-12-05 | F1728 |
| Attribution and conversion window (Google Analytics conversions) | Not stated | — | Not stated | Can be changed in either Google Ads or Google Analytics; the place depends on the attribution settings selected. | Not seen on screen | 2026-12-05 | F1729–F1731 |
| Attribution model | Edit settings > Attribution model | Data-driven | Data-driven | Sets how conversions are attributed for each conversion action, changing the Conversions and All conversions columns and bid optimization. | Not seen on screen | 2026-12-05 | F1732–F1744 |
| Attribution model (hotel booking) | Not stated | Last click | Not stated | Sets how conversion credit is assigned for hotel booking tracking; the model here is last click. | Not seen on screen | 2026-12-05 | F1745 |
| Attribution settings | Not stated | Google paid channels; Paid and organic channels | Not stated | Selects the channels attribution covers; with Paid and organic channels, window and count changes must be made in Google Analytics. | Not seen on screen | 2026-12-05 | F1730, F1731, F1746 |
| Before (split by delimiter) | Not stated | true; false | Not stated | true keeps the part before the delimiter; false keeps the part after it. | Not seen on screen | 2026-12-05 | F1747 |
| Biddable conversion goal source | Not stated | Account default; Campaign-specific conversion goals | Not stated | Chooses whether bidding uses the account default conversion goal or campaign-specific conversion goals. | Not seen on screen | 2026-12-05 | F1748 |
| Branded search lookback window | Not stated | 1 to 30 days | 7 days | Sets the lookback window used for branded search, from 1 to 30 days. | Not seen on screen | 2026-12-05 | F1749 |
| Cache option (phone snippet) | Not stated | True; False | Not stated | Set to false to stop the retrieved number being cached in a cookie. | Not seen on screen | 2026-12-05 | F1750 |
| Call duration threshold (AI-qualified call leads) | Edit on AI-qualified call leads > Lead qualification drop-down | — | Not stated | Sets the call duration threshold used to qualify call leads. | Not seen on screen | 2026-12-05 | F1751 |
| Call from ads conversion action (Phone call leads goal) | Not stated | — | Included | Includes the call from ads conversion action under the Phone call leads goal. | Not seen on screen | 2026-12-05 | F1752 |
| Call from ads conversion type | Not stated | — | Call from ads | Google Ads creates a default call conversion type with this name. | Not seen on screen | 2026-12-05 | F1753 |
| Call history (Business Profile listing) | Business Profile listing | — | Not stated | Must be enabled for Business Profile call tracking. | Not seen on screen | 2026-12-05 | F1754 |
| Call import method | Not stated | Manual import from API or upload; Track conversions from calls | Not stated | Chooses how a call import conversion action is created and that it tracks conversions from calls. | Not seen on screen | 2026-12-05 | F1755 |
| Call tracking (phone call conversions) | Not stated | — | Not stated | Phone calls can be a biddable conversion only when call tracking is enabled. | Not seen on screen | 2026-12-05 | F1756 |
| Calls from website | Not stated | — | Not stated | Tracks customers who visited your site before they call. | Not seen on screen | 2026-12-05 | F1757 |
| Change conversion action goal | Goals page > 3-dot icon next to a conversion action | Change to another goal | Not stated | Moves a conversion action to another goal from its three-dot menu. | Not seen on screen | 2026-12-05 | F1758, F1759 |
| Change Goal settings (campaign goals) | Change Goal settings | account default goals; campaign specific goals | Not stated | Campaigns can use account default goals, or campaign-specific goals that you choose. | Not seen on screen | 2026-12-05 | F1760, F1761 |
| Change to another conversion goal | 3-dot icon on the conversion action | — | Not stated | Moves a conversion action to another conversion goal. | Not seen on screen | 2026-12-05 | F1762 |
| Checkout completed event (linked account) | Not stated | Don't measure in linked account | Not stated | Choose this to turn off Shopify purchase measurement in a linked account. | Not seen on screen | 2026-12-05 | F1763 |
| Click-through conversion window | Settings tab of the conversion action's Edit settings | — | 30 days | Sets how long after an ad click a conversion can count; applies to web, imported, in-app and phone call conversions and to App campaigns. | Not seen on screen | 2026-12-05 | F1764–F1768 |
| Click-through window (local actions) | Conversions goal page | — | 30 days | Sets the click-through window for local actions conversions; it can be changed on the conversions goal page. | Not seen on screen | 2026-12-05 | F1769 |
| Click-time check-in date (hotel conversions) | Not stated | — | Conversion date | If the click-time check-in date is before the conversion date, the conversion date is used instead. | Not seen on screen | 2026-12-05 | F1770 |
| Commissions (per stay) | Campaigns > Assets > Hotels | — | Not stated | Must be enabled for an account through the Google account team before hotel commissions can be used. | Not seen on screen | 2026-12-05 | F1771, F1772 |
| Conversion action count (secondary action) | Not stated | Secondary action not used for bidding optimization | Not stated | Keeps the conversion action out of the Conversions column and out of bid optimization. | Not seen on screen | 2026-12-05 | F1773 |
| Conversion action optimization | Conversion action optimization dropdown | Primary; Secondary (observe only) | Not stated | Sets whether a conversion action is used for bidding (primary) or only observed (secondary). | Not seen on screen | 2026-12-05 | F1774–F1776 |
| Conversion action optimization (primary or secondary) | Conversion action optimization section of the goal | Primary; Secondary (observe only); Secondary | Secondary | Sets whether a conversion action is primary or secondary; wrong settings can stop Smart Bidding optimizing effectively. | Not seen on screen | 2026-12-05 | F1777–F1780 |
| Conversion action primary or account default | Not stated | Primary; Account default | Not stated | Marks a conversion action as primary or as the account default, which changes the conversion goal; do this only after reporting is verified. | Not seen on screen | 2026-12-05 | F1781–F1784 |
| Conversion action primary or secondary | Not stated | Primary; Secondary | Not stated | Sets whether a conversion action is primary or secondary; a wrong choice can stop Smart Bidding from optimizing well. | Not seen on screen | 2026-12-05 | F1785, F1786 |
| Conversion action sharing | Manager account | — | Not stated | Conversion actions are shared across client accounts only through sharing set up in the manager account. | Not seen on screen | 2026-12-05 | F1787 |
| Conversion action sharing (manager account) | Not stated | — | Not stated | Conversion actions are shared across managed accounts through sharing set up inside the manager account. | Not seen on screen | 2026-12-05 | F1788 |
| Conversion action status (Enable) | Goals menu > Summary | Enable | Not stated | A removed conversion action must be enabled again with Edit and Enable. | Not seen on screen | 2026-12-05 | F1789 |
| Conversion adjustment identifier (GBRAID) | Not stated | Order ID | Not stated | For conversions originally counted with GBRAID, the order ID is the only identifier you can use in an adjustment. | Not seen on screen | 2026-12-05 | F1790 |
| Conversion category | Section menu > Conversions drop-down | Top 4 recommended categories; See all; see all | Best guess based on the previous category | Chooses the category of a new conversion action from the recommended categories or the full list. | Not seen on screen | 2026-12-05 | F1791–F1796 |
| Conversion category (Google Play) | Not stated | App download | Not stated | Selecting App download as the category creates a Google Play conversion. | Not seen on screen | 2026-12-05 | F1797 |
| Conversion category (hotel booking) | Not stated | Purchase/Sale | Not stated | Sets the conversion category used when tracking hotel booking conversions. | Not seen on screen | 2026-12-05 | F1745 |
| Conversion Count | Not stated | One; Every | Every | Counts all conversions from one ad interaction within the conversion window, which BRAIDs and iOS gBraid tracking require. | Not seen on screen | 2026-12-05 | F1798–F1802 |
| Conversion counting option | Not stated | Every conversion | Not stated | Sets whether each conversion is counted; undoing a retraction by reupload needs every conversion counted. | Not seen on screen | 2026-12-05 | F1745, F1803, F1804 |
| Conversion event filters (imported file) | Not stated | — | Not stated | Filters which conversion events are chosen when the imported file holds several conversion goals. | Not seen on screen | 2026-12-05 | F1805 |
| Conversion goal 'primary or secondary' (auto-enabled app conversions) | Conversion setup | Primary; Secondary | Secondary | Sets whether an automatically enabled app conversion feeds bidding; changing it from Secondary to Primary makes it count for bidding. | Not seen on screen | 2026-12-05 | F1806, F1807 |
| Conversion goal (enhanced conversions for leads) | Not stated | qualified lead; converted lead | Not stated | Best practice is to set the conversion goal to qualified lead or converted lead when setting up enhanced conversions for leads. | Not seen on screen | 2026-12-05 | F1808 |
| Conversion goal and action optimization | Not stated | Primary | Not stated | Must be set to Primary for the Purchase conversion when setting up conversions with cart data. | Not seen on screen | 2026-12-05 | F1809 |
| Conversion goal for store reporting (value rule) | Not stated | All conversion goals; Store visits; Store sales | Not stated | Chooses which conversion goals a store visit or store sale value rule reports on. | Not seen on screen | 2026-12-05 | F1810 |
| Conversion goal primary or secondary | Not stated | Primary; Secondary | Secondary | Conversion actions under a goal must be set to primary to appear in the goal drop-down for forecastable campaigns. | Not seen on screen | 2026-12-05 | F1811–F1815 |
| Conversion goal value (Smart Bidding) | Not stated | — | Not stated | Sets a value for each conversion goal to control bids; ROAS targets may need updating when goals are combined. | Not seen on screen | 2026-12-05 | F1816, F1817 |
| Conversion goals (commerce media) | Not stated | Purchase; Add-to-Cart | Not stated | Selects the purchase and Add-to-Cart goals that the commerce partner configured. | Not seen on screen | 2026-12-05 | F1818 |
| Conversion goals are used for reporting | Not stated | Campaign-specific goal settings | Not stated | Lets you set campaign-level store sales or store visits goals; only one of the two can be used at a time. | Not seen on screen | 2026-12-05 | F1819, F1820 |
| Conversion linking (first-party cookie) | Not stated | — | On | Disabling conversion linking opts out of first-party cookie tracking for ATT-affected conversions. | Not seen on screen | 2026-12-05 | F1821, F1822 |
| Conversion lookback window | Not stated | — | Not stated | Adjusts how far back a tracked conversion can count when the default is not suitable; avoid changing it during the learning period. | Not seen on screen | 2026-12-05 | F1823, F1824 |
| Conversion modeling (consent mode) | Not stated | — | Not stated | Turns on conversion modeling with consent mode, filling conversion gaps when observable data is unavailable. | Not seen on screen | 2026-12-05 | F1825 |
| Conversion source (custom goals) | Not stated | Universal Analytics; Google Analytics 4 conversions | Not stated | For custom goals, selects GA4 conversions as the source instead of Universal Analytics. | Not seen on screen | 2026-12-05 | F1826 |
| Conversion tag count type | Not stated | Conversion events; Monetary values | Conversion events | Sets whether conversion tags count events or monetary values; the default counts conversion events. | Not seen on screen | 2026-12-05 | F1827 |
| Conversion tracking (onboarding box) | Not stated | Remove | Not stated | Choosing Remove opts out of conversion tracking; it can be turned back on later in the app Settings page. | Not seen on screen | 2026-12-05 | F1828, F1829 |
| Conversion tracking opt-in (app) | Settings tab | — | Not stated | Lets you opt back in at any time; opting out also turns off tracking for ads and free listings. | Not seen on screen | 2026-12-05 | F1830, F1831 |
| Conversion URL match type | Not stated | URL is; URL starts with; URL contains | Not stated | Chooses how the conversion page URL is matched when a conversion URL is added. | Not seen on screen | 2026-12-05 | F1832 |
| Conversion Value (offline upload) | Not stated | — | Default value set when the offline conversion action was created | A blank Conversion Value uses the default value set when the offline conversion action was created. | Not seen on screen | 2026-12-05 | F1833 |
| Conversion value option (hotel booking) | Not stated | Different values; Default value | Not stated | Sets how hotel booking conversion values are assigned, using different values with a default value. | Not seen on screen | 2026-12-05 | F1745 |
| Conversion value rule condition | Conversions drop-down under the Goals icon | Audiences; Geographic locations; Device; No condition | Not stated | Sets the condition a conversion value rule applies to; selecting several options within one condition works as OR. | Not seen on screen | 2026-12-05 | F1834–F1837 |
| Conversion value rules | Not stated | — | Not stated | Sets rules that change conversion values at campaign or account level; a rule setting values to $0 USD may hurt Smart Bidding. | Not seen on screen | 2026-12-05 | F1838–F1840 |
| Conversion window | Not stated | — | Not stated | Controls conversion windows; avoid changing it while the campaign is learning. | Not seen on screen | 2026-12-05 | F1841 |
| Conversion window (Salesforce) | Not stated | 90 days | Not stated | Sets the conversion window for Salesforce conversion actions; choose the maximum. | Not seen on screen | 2026-12-05 | F1842 |
| Conversion window (store sales and store visits) | Not stated | — | 30 days | Sets how long after a store sale or visit it can count; store sales and visits share this setting, so one change affects both. | Not seen on screen | 2026-12-05 | F1843, F1844 |
| Conversion window (third-party app provider) | Not stated | — | 30 days | Sets the conversion window used by most third-party app providers. | Not seen on screen | 2026-12-05 | F1845 |
| Conversion windows (click-through, engaged-view, view-through) | Settings | — | Not stated | Each changed window is saved separately by selecting Save for that window. | Not seen on screen | 2026-12-05 | F1846 |
| Conversions setting | Conversion settings | — | Not stated | Controls which conversion actions are reported and which Smart Bidding optimizes for. | Not seen on screen | 2026-12-05 | F1847, F1848 |
| Convert date and time | Not stated | — | added | Added by default to the conversion event time and date columns. | Not seen on screen | 2026-12-05 | F1849 |
| Count (conversion action) | Edit settings > Count | One; Every | Not stated | One counts only one conversion per ad click, so page refreshes do not duplicate leads; a transaction ID is the recommended way to avoid double-counting purchases. | Not seen on screen | 2026-12-05 | F1746, F1850–F1863 |
| Count (conversions) | Not stated | Every conversion; Only 1 conversion | Not stated | Lets you count every conversion or only one conversion after an interaction. | Not seen on screen | 2026-12-05 | F1864, F1865 |
| Count setting (conversion action) | Not stated | Every; One | Not stated | Every suits sales where each conversion adds value; One counts only one conversion per ad click, for leads. | Not seen on screen | 2026-12-05 | F1866–F1869 |
| Counting options | Not stated | — | Not stated | Controls how conversions are counted; avoid changing it while the campaign is learning. | Not seen on screen | 2026-12-05 | F1841 |
| Coverage rate period | Not stated | Last 7 days; Last 30 days | Last 7 days | Sets the period the coverage rate covers; it defaults to the last 7 days and can be switched to the last 30 days. | Not seen on screen | 2026-12-05 | F1870, F1871 |
| Cross-account conversion tracking | Not stated | Account-specific; Cross-account conversion tracking | Not stated | Switching tracking type moves campaigns that targeted one conversion action to the manager account's default conversion goals. | Not seen on screen | 2026-12-05 | F1872–F1874 |
| CSS selectors or JavaScript variables for user-provided data | Not stated | — | Not stated | You can manually name the CSS selectors or JavaScript variables on the page that hold user-provided data. | Not seen on screen | 2026-12-05 | F1875 |
| Currency for goal values | View settings | — | Not stated | Changing the currency in view settings changes the currency used for goal values. | Not seen on screen | 2026-12-05 | F1876 |
| Custom goals | Goals > Summary > Custom goals | — | Not stated | Adds a custom goal built from the conversion actions you pick. | Not seen on screen | 2026-12-05 | F1877 |
| Custom parameter operator | URL drop-down | Contains; Equals; Starts with | Not stated | Chooses how a custom parameter is matched in the URL. | Not seen on screen | 2026-12-05 | F1878 |
| Custom variables (enabled or paused) | Not stated | Enabled; Paused | Not stated | Only enabled custom variables can be used for reporting; re-enabling a paused one leaves a data gap. | Not seen on screen | 2026-12-05 | F1879–F1881 |
| Customer acquisition goal (new customer goal setup) | Not stated | Customer Acquisition | Not stated | Sets up the new customer goal by selecting Customer Acquisition and entering estimated average revenue from new customers. | Not seen on screen | 2026-12-05 | F1882 |
| Customer data terms | Settings under the Goals menu | — | Not stated | Accepting the terms on behalf of your company is required before enhanced conversions can be enabled. | Not seen on screen | 2026-12-05 | F1883–F1885 |
| Customer data terms acceptance | Not stated | — | Not stated | Tick the checkbox to accept the terms on behalf of your company, then click Agree. | Not seen on screen | 2026-12-05 | F1886 |
| Customer event settings | Settings tab > Customer event settings | — | Not stated | Its Manage button edits the conversion events. | Not seen on screen | 2026-12-05 | F1887 |
| Customer segment value | Not stated | — | Not stated | Sets the customer segment value used by default in campaigns that optimize for acquisition or retention. | Not seen on screen | 2026-12-05 | F1888 |
| Data-driven attribution switch | Goals menu > Attribution page > Switch to DDA tab | Switch to DDA; Opt out | Not stated | Sets whether the scheduled move to data-driven attribution happens as planned, or is opted out of or made earlier. | Not seen on screen | 2026-12-05 | F1889, F1890 |
| Deactivate YouTube store or Google Analytics | Settings tab | — | Not stated | Deactivate these in Settings before removing conversion tracking. | Not seen on screen | 2026-12-05 | F1891 |
| Default conversion value | Not stated | — | 1 | Value each conversion carries without dynamic value code; enter the dollar amount if you sell one item at one price. Skipping a value is not recommended. | Not seen on screen | 2026-12-05 | F1892–F1897 |
| Default conversion value and currency | Not stated | — | Not stated | Used when hotel data is missing from conversion data; the default conversion value must be greater than 0. | Not seen on screen | 2026-12-05 | F1898, F1899 |
| Default credit setting (Analytics linking) | Not stated | Google Paid Channels | Google Paid Channels | Sets the credit setting for an Analytics property linking for the first time. | Not seen on screen | 2026-12-05 | F1900 |
| Default store sales value | Not stated | — | Not stated | Used for in-store uploads only when eligible uploads stop for a period; not used when automatic values arrive. Google recommends matching average order value. | Not seen on screen | 2026-12-05 | F1901–F1903 |
| Default value currency (conversion action) | Not stated | — | Not stated | Sets the currency of the default value. If none is set, tag currency codes are ignored; invalid tag codes fall back to the default value's currency. | Not seen on screen | 2026-12-05 | F1904–F1906 |
| Default value reporting (automated store sales) | Not stated | — | Not stated | Assigns one static average order value to automated store sales counts. | Not seen on screen | 2026-12-05 | F1907 |
| Enabled status of automatically created app conversion | Not stated | Enabled; Disabled | Not stated | An automatically enabled app conversion can be disabled again, and that choice is kept. | Not seen on screen | 2026-12-05 | F1908, F1909 |
| Engaged-view conversion attribution window | Not stated | — | 3 days | Sets the window in which an engaged view can be credited as a conversion. | Not seen on screen | 2026-12-05 | F1910 |
| Engaged-view conversion window | Not stated | — | 3 days | Sets how long after an engaged view a conversion can count. | Not seen on screen | 2026-12-05 | F1911 |
| Engaged-view conversion window (App campaigns for engagement) | Conversion action settings | — | 1 day | Sets how long conversions are tracked after an ad interaction for App campaigns for engagement. | Not seen on screen | 2026-12-05 | F1912, F1913 |
| Engaged-view conversion window (App campaigns for installs) | Conversion action settings | — | 2 days | Sets how long conversions are tracked after an ad interaction; for App campaigns for installs the default is this window. | Not seen on screen | 2026-12-05 | F1913, F1914 |
| Engaged-view conversion window (store visits and store sales) | Conversion action settings | — | 3 days | Sets how long store visit and store sales conversions are tracked after an ad interaction. | Not seen on screen | 2026-12-05 | F1913, F1915 |
| Engaged-view conversion window (Video Action, Demand Gen, Performance Max, App Connect) | Conversion action settings | — | 1 day | Sets how long conversions are tracked after an ad interaction for these campaign types and App Connect in-app actions. | Not seen on screen | 2026-12-05 | F1913, F1916 |
| Engaged-view conversion window (web conversions and offline import) | Conversion action settings | — | 3 days | Sets how long web and offline conversion import conversions are tracked after an ad interaction. | Not seen on screen | 2026-12-05 | F1913, F1917 |
| Enhanced conversions | Settings page of the Google & YouTube app | On | Not stated | Switch that turns enhanced conversions on or off for the account. | Not seen on screen | 2026-12-05 | F1918, F1919 |
| Enhanced conversions (account level) | Not stated | On | Not stated | Turns enhanced conversions on for the account; enabling requires agreeing to Google Ads policies and the Data Processing Terms. | Not seen on screen | 2026-12-05 | F1920–F1923 |
| Enhanced conversions (account or conversion action) | Customer data use panel | — | Not stated | Turns enhanced conversions on at account or conversion action level; you can opt out per action at any time. | Not seen on screen | 2026-12-05 | F1924–F1927 |
| Enhanced conversions (app) | Settings tab > Google Ads settings | On | Not stated | Turns enhanced conversions on in the app; can be set when the Google Ads account first connects. | Not seen on screen | 2026-12-05 | F1928, F1929 |
| Enhanced conversions (web and leads) | Not stated | — | Not stated | From April 2026 web and leads enhanced conversions are one combined setting; upgrading offline import for leads also enables engaged-view and cross-device conversions. | Not seen on screen | 2026-12-05 | F1930, F1931 |
| Enhanced conversions (web) | Conversion settings | On | Not stated | Turns on enhanced conversions for eligible web conversions; the customer data terms must be accepted first. | Not seen on screen | 2026-12-05 | F1885, F1932 |
| Enhanced Conversions and Google tag gateway | Not stated | — | Not stated | Advanced option that improves privacy and data accuracy. | Not seen on screen | 2026-12-05 | F1933 |
| Enhanced conversions for leads | Conversions > Settings | On; Google tag; Google Tag Manager | Not stated | Requires a Google-default attribution model such as data-driven attribution, and customer data terms accepted in account settings. | Not seen on screen | 2026-12-05 | F205, F1934–F1939 |
| Enhanced conversions for leads (Salesforce) | Settings view | On | Not stated | Can be turned on later, and changed at any time, in the Conversion Settings view. | Not seen on screen | 2026-12-05 | F1940, F1941 |
| Enhanced conversions for leads tag method | Not stated | Google tag; Google Tag Manager | Not stated | Chooses Google tag or Google Tag Manager, depending on how the tag is set up on the website. | Not seen on screen | 2026-12-05 | F1942 |
| Enhanced conversions for new conversion actions | Not stated | — | Not stated | New conversion actions inherit the account-level enhanced conversions settings. | Not seen on screen | 2026-12-05 | F1943 |
| Enhanced conversions for web | Settings under the Goals icon > Enhanced conversions for web panel | On; Off | Not stated | Turning it on requires confirming Google Ads policy compliance and accepting the Data Processing Terms; clearing the checkbox turns it off. | Not seen on screen | 2026-12-05 | F1944–F1952 |
| Enhanced conversions method | Not stated | Google tag | Not stated | Manual or Tag Manager setups must have this method set to Google tag after the app is set up. | Not seen on screen | 2026-12-05 | F1953 |
| Enhanced conversions setup method | Not stated | Automatic; CSS selector; JavaScript | Not stated | Chooses how user-provided data is set up and managed; URL-set conversions can only use JavaScript, CSS selector or automatic. | Not seen on screen | 2026-12-05 | F1954–F1956 |
| EVC conversion window | Not stated | — | three days | Sets the EVC conversion window; Google's incrementality studies set the default at three days. | Not seen on screen | 2026-12-05 | F1957 |
| Event snippet option | Not stated | Page load; Click | Page load | Page load counts a conversion when a customer visits the conversion page; click counts when a customer clicks a button or link. | Not seen on screen | 2026-12-05 | F1958, F1959 |
| Extraction mode (conversion value) | Not stated | CSS selector | Not stated | Must be set to CSS selector when extracting conversion values with CSS selectors. | Not seen on screen | 2026-12-05 | F1960 |
| Fallback timezone (open-ended file connections) | Transformation settings panel | — | account's timezone | Sets the timezone for rows without one; if none is selected, those rows are not imported. | Not seen on screen | 2026-12-05 | F1961–F1963 |
| Field history tracking (Lead status field) | Not stated | — | Not stated | Must be enabled in Salesforce for the Lead status field. | Not seen on screen | 2026-12-05 | F1964 |
| Field history tracking (Opportunity Stage field) | Not stated | — | Not stated | Must be enabled in Salesforce for the Opportunity Stage field. | Not seen on screen | 2026-12-05 | F1965 |
| Firebase events to track | Not stated | — | Not stated | After linking accounts, you choose which Firebase events to track as Google Ads conversion actions. | Not seen on screen | 2026-12-05 | F1966 |
| Floodlight conversions (Search Ads 360 bid strategy) | Not stated | — | Included in Conversions and All conversions | When an auction-time bid strategy manages the campaigns, Floodlight conversions are included by default. | Not seen on screen | 2026-12-05 | F1967 |
| Form interactions (ads cookie) | Google tag configuration, under the tools icon | Off | Not stated | Switching it off turns off the ads cookie that links hashed first-party data to conversions in the same session. | Not seen on screen | 2026-12-05 | F1968, F1969 |
| GA4 conversion import source | Not stated | App (Firebase); Web | Not stated | Chooses whether imported GA4 conversions come from an app or the web. | Not seen on screen | 2026-12-05 | F1970 |
| Goal recording (obsolete goal) | Not stated | — | Not stated | Goals cannot be deleted, so turning off recording stops an obsolete goal from being recorded. | Not seen on screen | 2026-12-05 | F1971 |
| Goal value option | Not stated | YES | Not stated | Setting the goal value option to YES uses the Event value as the goal value. | Not seen on screen | 2026-12-05 | F1972 |
| Google Ads conversions in Search Ads 360 custom column | Not stated | — | Not stated | In Search Ads 360 you select which Google Ads conversions a custom column includes. | Not seen on screen | 2026-12-05 | F1973 |
| Google Analytics in Firebase project | Project settings > Integrations tab | — | Not stated | Enables Google Analytics in a Firebase project so its apps link to data streams; a new project must have it enabled at creation. | Not seen on screen | 2026-12-05 | F1974–F1976 |
| Google Play store app installs as conversions | Not stated | — | Not stated | Google Ads automatically counts Google Play store app installs as conversions. | Not seen on screen | 2026-12-05 | F1977 |
| High Value New Customer | Not stated | — | Not stated | Lifecycle goal setting that requires a Purchase conversion goal. | Not seen on screen | 2026-12-05 | F1978 |
| High Value Re-engagement | Not stated | — | Not stated | Lifecycle goal setting that requires a Purchase conversion goal. | Not seen on screen | 2026-12-05 | F1978 |
| History tracking (lead or opportunity object) | Not stated | — | Not stated | Must be enabled in Salesforce on the lead or opportunity object. | Not seen on screen | 2026-12-05 | F1979 |
| History tracking (Zoho CRM) | Not stated | Off | Off | Turns on tracking of stage changes for deals and leads; enabling it needs the Module Customization permission. | Not seen on screen | 2026-12-05 | F1980–F1982 |
| Import from external data sources | Not stated | — | Not stated | Unchecking it disables offline conversion imports, such as from a CRM, for that conversion action. | Not seen on screen | 2026-12-05 | F1983 |
| Import from external data sources (CRM) for conversion action | Upload Conversions | — | Not stated | Turns offline conversion import from external sources such as a CRM on or off for a conversion action. | Not seen on screen | 2026-12-05 | F1984 |
| In-app event counting (App campaign) | Not stated | Every occurrence | Not stated | Chooses whether an in-app event counts only its first occurrence or every occurrence. | Not seen on screen | 2026-12-05 | F1985 |
| Include cross-device conversions | Not stated | — | Not stated | Changes the conversion numbers shown in the Performance by stage report. | Not seen on screen | 2026-12-05 | F1864 |
| Include in Conversions | Not stated | Yes; No | Include data in the Conversions column | Decides whether a conversion action counts in Conversions; unchecking keeps imported conversions out of other campaigns' Smart Bidding. | Not seen on screen | 2026-12-05 | F1864, F1986–F1992 |
| Include in Conversions (conversion action) | Not stated | — | Not stated | Decides whether a conversion action's conversions appear in product Conversions. | Not seen on screen | 2026-12-05 | F1993 |
| Install-event value | Not stated | — | 1 | Sets the value counted for app install events; if none is chosen, a value of 1 is used when the data source is missing. | Not seen on screen | 2026-12-05 | F1994 |
| Key event lookback window | Not stated | Paid and organic channels; Google paid channels | Not stated | Paid and organic channels affects both Analytics key events and conversions; Google paid channels affects only Analytics key events. | Not seen on screen | 2026-12-05 | F1995, F1996 |
| Lapse window (new_customer) | Not stated | — | 540-day lapse window | Sets the lapse window for new_customer; a 540-day window is recommended but not required. | Not seen on screen | 2026-12-05 | F1997 |
| Lapsed customer settings | Not stated | — | Not stated | Beta settings that may not be available to every account; optimizing toward lapsed customers needs both related settings toggled on. | Not seen on screen | 2026-12-05 | F1998, F1999 |
| Lead conversion goal | Not stated | Qualified lead; Converted lead | Converted lead | Picks qualified lead or converted lead as the goal for lead conversions; either is highly recommended. | Not seen on screen | 2026-12-05 | F2000–F2003 |
| Lead conversion import method | Not stated | Enhanced conversions for leads; GCLID-based offline conversion import | Not stated | Each conversion action uses one of these methods, never both. | Not seen on screen | 2026-12-05 | F2004 |
| Lead statuses and opportunity stages (legacy integration) | Not stated | — | Not stated | Chooses which lead statuses and opportunity stages record a conversion. | Not seen on screen | 2026-12-05 | F2005 |
| Lead verification option | Not stated | ReCAPTCHA; double opt-in; server-side validation | Not stated | Adds an extra check to confirm that leads are authentic. | Not seen on screen | 2026-12-05 | F2006 |
| Local action types (Menu views, Orders) | Not stated | Menu views; Orders | Not stated | Menu views needs the Menu click option and Orders needs the Order click option for the business. | Not seen on screen | 2026-12-05 | F2007, F2008 |
| Local actions value and biddable inclusion | Not stated | — | Not stated | Smart Bidding on local actions needs a value set and inclusion in biddable conversions in select campaigns. | Not seen on screen | 2026-12-05 | F2009 |
| Lookback window (attribution reports) | Not stated | — | 30-day lookback window | Sets how far back conversions are credited in attribution reports. | Not seen on screen | 2026-12-05 | F2010 |
| Loyalty Program Members | Not stated | Show benefits in eligible countries; Bid higher | Not stated | Lifecycle goal setting that requires a Purchase conversion goal; members can see benefits, be bid higher for, or both. | Not seen on screen | 2026-12-05 | F1978, F2011 |
| Minimum call duration (Call From Ads) | Not stated | — | Not stated | Sets how long a call must last, for example 60 seconds, to count as a booked appointment. | Not seen on screen | 2026-12-05 | F2012 |
| Minimum call duration for a call conversion | Not stated | — | Not stated | Sets how long a call must last before it counts as a conversion. | Not seen on screen | 2026-12-05 | F2013 |
| Mobile conversions filter (conversion amount) | Not stated | — | Not stated | Sets the conversion amount; the filter lists URLs that do not receive more than that amount. | Not seen on screen | 2026-12-05 | F2014, F2015 |
| Mobile conversions filter (time period) | Not stated | — | Not stated | Lets you choose a past start date; the period always ends on the previous day. | Not seen on screen | 2026-12-05 | F2016 |
| New Customer Only | Not stated | — | Not stated | Lifecycle goal setting that does not require a Purchase conversion goal. | Not seen on screen | 2026-12-05 | F2017 |
| New Customer Value | Not stated | — | Not stated | Lifecycle goal setting that requires a Purchase conversion goal. | Not seen on screen | 2026-12-05 | F1978 |
| Offline conversion goal | Not stated | Store visits; Store sales | Not stated | Only one offline conversion goal can be chosen; store visits and store sales cannot be bid on at the same time. | Not seen on screen | 2026-12-05 | F2018 |
| Offline conversion measurement option (retail) | Not stated | Store sales measurement with values | Not stated | Recommended for offline retail sales; implement at least one conversion value measurement option. | Not seen on screen | 2026-12-05 | F2019, F2020 |
| Offline data source connection | Not stated | Direct connection; Third party integration by Zapier; Partner integration | Not stated | Chooses how offline conversion data connects to Google Ads. | Not seen on screen | 2026-12-05 | F2021 |
| On-device conversion measurement | Not stated | — | Not stated | Excluding the GoogleAdsOnDeviceConversion library from the app build opts out of on-device measurement. | Not seen on screen | 2026-12-05 | F2022 |
| Opt out of cross-account conversion actions | Not stated | — | Not stated | A managed account can opt out of cross-account conversion actions at any time. | Not seen on screen | 2026-12-05 | F2023 |
| Opt-out form for automatic GA4 key events and audiences | Not stated | — | Not stated | Adding a manager account ID does not opt out its linked accounts; some Universal Analytics properties may still offer an opt-out. | Not seen on screen | 2026-12-05 | F2024–F2026 |
| Opt-out of automatic UA-to-GA4 migration | Not stated | — | Not stated | Each individual Google Ads account ID must be added to the form to opt out. | Not seen on screen | 2026-12-05 | F2027 |
| Optimization goals (campaign) | Not stated | Account default goals; Custom goals | Account default goals | Chooses whether campaigns optimize to account default goals or to custom goals. | Not seen on screen | 2026-12-05 | F2028 |
| Phone call conversion category | Not stated | Phone call lead | Not stated | Chooses the category used for phone call conversions. | Not seen on screen | 2026-12-05 | F2029 |
| Phone call leads goal | Use these conversion goals to improve Leads | — | Not stated | Adds the Phone call leads goal; to get only phone call leads, remove all other goals from campaign settings. | Not seen on screen | 2026-12-05 | F2030–F2033 |
| Phone calls conversion action (pay-per-lead) | Not stated | — | Not stated | Phone calls must be selected as a conversion action for pay-per-lead campaigns. | Not seen on screen | 2026-12-05 | F2034 |
| Phone numbers tracked per page (default JavaScript tag) | Not stated | — | One phone number per page | The default JavaScript tag tracks only one phone number per page. | Not seen on screen | 2026-12-05 | F2035 |
| Phone snippet timeout | Not stated | — | 5000 milliseconds | If no number is fetched within the timeout, no number is sent. | Not seen on screen | 2026-12-05 | F2036 |
| Pipeline option (ActiveCampaign) | Not stated | — | Not stated | Lets you pick a pipeline; the option is hidden without permission to manage pipelines. | Not seen on screen | 2026-12-05 | F2037 |
| Pre-fill option (tag visitors) | Not stated | — | Not stated | Pre-fill can include matching visitors from a global site tag for the previous 30 days; it does not identify signed-out users' sessions. | Not seen on screen | 2026-12-05 | F2038, F2039 |
| Primary or secondary (auto-enabled app conversions) | Not stated | Secondary | Secondary | App conversion actions that Google Ads enables automatically are set to secondary by default. | Not seen on screen | 2026-12-05 | F2040, F2041 |
| Primary or secondary (conversion action) | Not stated | Primary; Secondary | Not stated | Keep only one Purchase action set to Primary; older duplicate Purchase actions are set to Secondary. | Not seen on screen | 2026-12-05 | F2042 |
| Re-engagement | Not stated | — | Not stated | Lifecycle goal setting that requires a Purchase conversion goal. | Not seen on screen | 2026-12-05 | F1978 |
| Re-engagement (AppsFlyer) | Not stated | — | Not stated | Must be enabled, with all app events configured in AppsFlyer, for the integration to work. | Not seen on screen | 2026-12-05 | F2043 |
| Remove Goals | Not stated | — | Not stated | Removes conversion goals only from campaigns that use campaign-specific goal settings. | Not seen on screen | 2026-12-05 | F2044 |
| Removed conversion actions | Not stated | — | Not stated | Removed conversion actions are archived and can be re-enabled at any time. | Not seen on screen | 2026-12-05 | F2045 |
| Removed conversion actions (re-enable) | Not stated | — | Not stated | Removed actions are hidden and archived by default; you can re-enable them at any time. | Not seen on screen | 2026-12-05 | F2046 |
| Salesforce SObject | Not stated | Lead; Opportunity | Not stated | Chooses Lead or Opportunity as the SObject when setting up a Salesforce data integration. | Not seen on screen | 2026-12-05 | F2047 |
| Scheduled upload options | Not stated | — | Not stated | Scheduled upload options cannot be changed on a read-only account. | Not seen on screen | 2026-12-05 | F2048 |
| Select report type (deep link validation) | Select report type drop-down | Validate all deeplinks | Not stated | Scans every deep link in the Android app and checks each one. | Not seen on screen | 2026-12-05 | F2049, F2050 |
| Select what you want to import (conversion import) | Not stated | Google Analytics 4 properties | Not stated | Chooses GA4 properties as the source when importing conversions. | Not seen on screen | 2026-12-05 | F2051 |
| Sending option (AppsFlyer in-app event postbacks) | Not stated | All media sources, including organic | Not stated | Sets which media sources, including organic, receive AppsFlyer in-app event postbacks. | Not seen on screen | 2026-12-05 | F2052 |
| SFTP port | Not stated | — | 21 | Sets the port for SFTP file uploads; append a colon and the port number to the file path to change it. | Not seen on screen | 2026-12-05 | F2053 |
| Shopify event (conversion action) | Not stated | — | Not stated | Without a selected Shopify event the conversion action will not trigger; you can change it later in settings. | Not seen on screen | 2026-12-05 | F2054 |
| Shopify event for a conversion action | Not stated | — | Not stated | A Google Ads conversion action with no Shopify event selected will not trigger; the event can be changed later in settings. | Not seen on screen | 2026-12-05 | F2055 |
| Shopify measurement in Google & YouTube app | Google & YouTube app on Shopify | — | Not stated | Turning it off also disables purchase measurement for the tag and server-side integration; not recommended. | Not seen on screen | 2026-12-05 | F2056, F2057 |
| Single phone number in snippet | Not stated | — | Not stated | The option to enter one phone number in the snippet does not work for tracking multiple phone numbers. | Not seen on screen | 2026-12-05 | F2058 |
| Store goal conversion type | Not stated | store visits; store sales; contacts (Google hosted); directions (Google hosted) | Not stated | Chooses the offline action counted for a store goal, such as visits, sales, contacts or directions. | Not seen on screen | 2026-12-05 | F2059 |
| Store goal value | Not stated | — | Not stated | Sets the value of store goal conversions; low values can undervalue the offline action. | Not seen on screen | 2026-12-05 | F2060 |
| Store sales checkbox (Filter conversions by) | Filter conversions by | — | Not stated | Ticking the Store sales checkbox builds a custom store sales column. | Not seen on screen | 2026-12-05 | F2061 |
| Store sales conversion action name | Not stated | — | Store sales | Can be changed at any time by editing the conversion action. | Not seen on screen | 2026-12-05 | F2062 |
| Store sales conversion goal | Not stated | — | Not stated | Requires enabling store sales measurement and importing offline conversion data first. | Not seen on screen | 2026-12-05 | F2063 |
| Store sales conversion value | Not stated | — | 1 | Sets the value given to each store sales conversion; the Google-provided default is 1. | Not seen on screen | 2026-12-05 | F2064 |
| Store sales conversion window | Not stated | — | 30 days | Matches the store visits conversion window, setting how long store sales are tracked. | Not seen on screen | 2026-12-05 | F2065 |
| Store sales data source | Not stated | Upload a file; Google Sheets; HTTPS; SFTP | Not stated | Selects where the store sales data comes from. | Not seen on screen | 2026-12-05 | F2066 |
| Store sales data type (compliance) | Not stated | Unhashed private customer data; Hashed data | Not stated | Requires ticking the compliance checkbox and confirming whether the data is unhashed or hashed. | Not seen on screen | 2026-12-05 | F2067 |
| Store sales measurement variant | Not stated | Uploaded dynamic values; Default value | Not stated | Uploaded values fall back to the default value if data is not maintained; the default-value variant gives automatic counts. | Not seen on screen | 2026-12-05 | F2068–F2072 |
| Store visit conversion value | Not stated | Default store visit conversion value; Dynamic store sales values | Not stated | Sets store visit value from average basket size and visit-to-purchase rate, or uses dynamic store sales values. | Not seen on screen | 2026-12-05 | F2073, F2074 |
| Store visit conversion window | Not stated | 1 to 30 days | 30 days | Sets how long store visit conversions are tracked; you may shorten it if customers buy sooner after clicking. | Not seen on screen | 2026-12-05 | F2075–F2077 |
| Store visit conversions | Not stated | — | On | Google turns store visit conversions on automatically once an account meets specific eligibility criteria. | Not seen on screen | 2026-12-05 | F2078 |
| Store visits as account-default goal | Not stated | — | Not stated | Counts store visits in the Conversions column only when set as an account-default goal; by default they sit under All Conversions. | Not seen on screen | 2026-12-05 | F2079, F2080 |
| Store visits conversion goal level | Not stated | Account-default goal | Not stated | Sets whether the store visits goal applies per campaign or as an account default, which Google recommends where possible. | Not seen on screen | 2026-12-05 | F2081, F2082 |
| Suggested conversion actions when linking | Not stated | — | purchase, add to cart and checkout started | Linking Google Ads suggests these as the default conversion actions. | Not seen on screen | 2026-12-05 | F2083 |
| Tag account dropdown | Not stated | Skip for now | Not stated | If you lack access to a tag's Google account, unselect the tag or choose Skip for now. | Not seen on screen | 2026-12-05 | F2084 |
| Tracking method (Oracle conversion import) | Not stated | Track conversions from clicks | Not stated | Sets how imported Oracle conversions are tracked. | Not seen on screen | 2026-12-05 | F2085 |
| Tracking method (Zoho CRM offline import) | Not stated | Track conversions from clicks | Not stated | Chooses the tracking method for the Zoho CRM offline conversion import. | Not seen on screen | 2026-12-05 | F2086 |
| Turn on enhanced conversions for leads | Conversions settings > Enhanced conversions for leads | — | Not stated | Ticking the checkbox turns on enhanced conversions for leads. | Not seen on screen | 2026-12-05 | F2087 |
| Unified enhanced conversions setting | Not stated | — | Not stated | Lets Google Ads accept website tag, Data Manager and API user-provided data at the same time. | Not seen on screen | 2026-12-05 | F2088 |
| URL for URL-based conversions | Conversion action settings | — | Not stated | The exact URL must be entered in the conversion action settings. | Not seen on screen | 2026-12-05 | F2089 |
| Use different values for each conversion | Not stated | — | Not stated | Enable it when conversion values are missing or default to $1.00. | Not seen on screen | 2026-12-05 | F2090 |
| Use Engagement as account-default goal | Not stated | — | Not stated | Required in the account-default goal settings when editing an Engagement goal. | Not seen on screen | 2026-12-05 | F2091 |
| Use external attribution | Not stated | — | Not stated | Must be selected when creating the conversion action for external attribution imports. | Not seen on screen | 2026-12-05 | F2092 |
| User-provided data setup method | Enhanced conversions panel | — | Not stated | A dropdown in the enhanced conversions panel selects how user-provided data is set up. | Not seen on screen | 2026-12-05 | F2093 |
| user_data parameter (event tag) | Not stated | — | Not stated | Can override the tag-wide user-provided data setting for an event tag. | Not seen on screen | 2026-12-05 | F2094 |
| Value (conversion action) | Value | Use different values for each conversion | Not stated | Lets each conversion carry its own transaction value; a default value is set and saved first. | Not seen on screen | 2026-12-05 | F2095, F2096 |
| Value field (conversion action) | Not stated | — | one | When no value field is mapped, the conversion action uses this default value. | Not seen on screen | 2026-12-05 | F2097 |
| Value-based conversion goal | Not stated | — | Not stated | Switching to a value-based goal requires conversions with value enabled that have two or more differentiated values. | Not seen on screen | 2026-12-05 | F2098 |
| View-through conversion lookback window (App Connect) | Not stated | — | 24-hour lookback window | Sets how long after an ad view a view-through conversion can count for App Connect. | Not seen on screen | 2026-12-05 | F2099 |
| View-through conversion window | Not stated | — | 1 day | Sets how long after a view without a click a conversion can count. | Not seen on screen | 2026-12-05 | F2100 |
| View-through conversions (All conv. column) | Conversion settings > View-through conversions | — | Not stated | Ticking the box includes view-through conversions in the All conv. column. | Not seen on screen | 2026-12-05 | F2101 |
| Website call conversion event | Not stated | Someone calls a number shown on my website | Not stated | Records calls made to a phone number shown on your website; you add your phone number. | Not seen on screen | 2026-12-05 | F2102 |
| YouTube channel subscriptions action | Not stated | Primary action | Primary action | Sets whether channel subscriptions count as a primary or secondary action; changing it needs manager access. | Not seen on screen | 2026-12-05 | F1704, F2103 |
| YouTube follow-on views | Conversions Summary > Engagements > Edit goal | Primary action; Secondary action | Not stated | Primary action makes the campaign optimize for these views; Secondary action only reports them. | Not seen on screen | 2026-12-05 | F2104–F2106 |
| YouTube follow-on views action | Not stated | Secondary action | Secondary action | Sets the action type for follow-on views without overriding existing campaigns. | Not seen on screen | 2026-12-05 | F2107 |
| Zapier import matching option | Not stated | — | Not stated | Chooses how CRM leads are matched to clicks when they convert, by click ID or hashed first-party data. | Not seen on screen | 2026-12-05 | F2108, F2109 |

### Tools: Analytics and tagging

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| ad_storage default consent (EEA and UK) | Not stated | — | Denied | Advanced consent mode users must set ad_storage to denied by default for the EEA and UK. | Not seen on screen | 2026-12-05 | F2110 |
| ad_user_data parameter | Not stated | eu_consent_policy; granted; regional default | Not stated | Passes consent choices to Google; eu_consent_policy applies in consent-required regions, granted or regional default elsewhere. | Not seen on screen | 2026-12-05 | F2111, F2112 |
| Add CDN (gateway setup) | Not stated | Add CDN | Not stated | May need to be chosen when the gateway is already set up for another URL. | Not seen on screen | 2026-12-05 | F2113 |
| Additional Consent Checks | Not stated | Not set; No additional consent required | Not set | Not set means no additional consent checks; No additional consent required tells Tag Manager the tag needs none to fire. | Not seen on screen | 2026-12-05 | F2114–F2116 |
| Additional container IDs | Not stated | — | Not stated | An ID added here makes the tag fire on config commands for that ID and merges their settings into the tag. | Not seen on screen | 2026-12-05 | F2117, F2118 |
| Additional Google tag ID (Webflow) | Apps & Integrations | — | Not stated | Adds an additional Google tag ID to the Webflow site. | Not seen on screen | 2026-12-05 | F2119 |
| Ads cookie | Tools icon > Google tag settings | Off | Not stated | Turns the ads cookie on or off, which links hashed first-party customer data to later conversions in the same session. | Not seen on screen | 2026-12-05 | F2120, F2121 |
| ads_data_redaction | Not stated | — | false | Another consent setting listed alongside Wait for update and url_passthrough. | Not seen on screen | 2026-12-05 | F2122, F2123 |
| Allow user-provided data capabilities | Google tag settings | — | Not stated | Keep it enabled so Google Ads receives enhanced conversions data. | Not seen on screen | 2026-12-05 | F2124, F2125 |
| allow_ad_personalization_signals | Not stated | true; false | true | Setting it to false disables use of remarketing data for personalized ads across every product on the same Google tag. | Not seen on screen | 2026-12-05 | F2126–F2129 |
| allow_ad_personalization_signals (Google tag) | Not stated | — | Not stated | Setting it to false in the Google tag disables use of your data for ad personalization. | Not seen on screen | 2026-12-05 | F2130 |
| allow_ad_personalization_signals (gtag set command) | Not stated | — | Not stated | Setting it to false disables remarketing data collection for all configured Google Ads accounts. | Not seen on screen | 2026-12-05 | F2131 |
| allow_google_signals | Not stated | true; false | true | Setting it to false disables all advertising features. | Not seen on screen | 2026-12-05 | F2132 |
| Analytics debug mode (Android) | Not stated | Enabled; Disabled | Not stated | Stays on until turned off with the adb setprop command; it is enabled automatically on emulators. | Not seen on screen | 2026-12-05 | F2133, F2134 |
| Analytics property selector | Conversion management link | — | Not stated | Changes the Analytics property the conversion management link opens, which is the last one accessed by default. | Not seen on screen | 2026-12-05 | F2135 |
| Analytics view for site engagement import | Not stated | — | Not stated | Imports site engagement metrics from the chosen view into Analytics reporting columns; Google recommends choosing one view. | Not seen on screen | 2026-12-05 | F2136 |
| Analytics view for site engagement metrics | Not stated | — | Not stated | Choosing one Analytics view is recommended for site engagement metrics, though optional. | Not seen on screen | 2026-12-05 | F2137 |
| API testing opt-out (Chrome permission policy) | Not stated | — | Not stated | Websites can opt out of the API testing through a Chrome permission policy. | Not seen on screen | 2026-12-05 | F2138 |
| App and web metrics import | Not stated | — | Not stated | Imports Google Analytics app and web metrics into Google Ads. | Not seen on screen | 2026-12-05 | F2139 |
| App deep linking | Not stated | — | Not stated | Deep linking for Search, Display and Shopping needs App Links for Android, Universal Links for iOS, and Google Analytics for Firebase enabled. | Not seen on screen | 2026-12-05 | F2140 |
| App link ID | Not stated | — | Not stated | For an app managed in several accounts, Google recommends setting up the link ID in the manager account. | Not seen on screen | 2026-12-05 | F2141 |
| Auto-tagging (when linking) | Not stated | — | Not stated | Enabling auto-tagging on selected Google Ads accounts is recommended when linking. | Not seen on screen | 2026-12-05 | F2142 |
| Automated script set up (tag gateway) | Not stated | Off | Not stated | Sites that use consent mode must turn this off for the gateway. | Not seen on screen | 2026-12-05 | F2143 |
| Automatic blocking of Google tags | Not stated | Off | Not stated | When switched off for all Google tags, no tags lacking consent mode support may be present. | Not seen on screen | 2026-12-05 | F2144 |
| Automatic collection for Form interactions | Google tag settings > Manage automatic event detection | On | Not stated | Enables automatic collection of form interaction events by the Google tag. | Not seen on screen | 2026-12-05 | F2145, F2146 |
| Automatic event detection | Not stated | — | Not stated | When disabled, no products or accounts using the Google tag receive the associated events. | Not seen on screen | 2026-12-05 | F2147 |
| Automatic event types (Google tag) | Not stated | On | On | Sets whether automatic event types are collected; they are turned on by default. | Not seen on screen | 2026-12-05 | F2148 |
| Automatically mark data as consented | Not stated | Yes | Not stated | Selecting Yes confirms that all data sent to Google is post-consent. | Not seen on screen | 2026-12-05 | F2149 |
| campaign_source | Not stated | — | Not stated | Overrides the utm_source query parameter with the campaign source you set. | Not seen on screen | 2026-12-05 | F2150 |
| CDN provider (gateway setup) | List of supported providers | Fastly | Not stated | Choose Fastly from the list when the CDN is not detected automatically. | Not seen on screen | 2026-12-05 | F2151 |
| Choose website domains (tag gateway) | Not stated | — | Not stated | Selects which website domains the gateway covers; untagged domains get the missing tag added automatically; closing without Done discards changes. | Not seen on screen | 2026-12-05 | F2152, F2153 |
| client_id cookie lifetime | Not stated | — | two years | Identifies a browser; setting the cookie to expire too quickly inflates user counts and lowers measurement quality. | Not seen on screen | 2026-12-05 | F2154, F2155 |
| CMP banner setting that blocks Google tags | Not stated | — | Not stated | Many CMP banners can block Google tags until consent is given; check this setting when using advanced consent mode. | Not seen on screen | 2026-12-05 | F2156, F2157 |
| Configuration settings variable | Google Tag Manager > Variable Configuration | — | Not stated | Lets a tag reuse configuration settings by picking the variable from a dropdown list. | Not seen on screen | 2026-12-05 | F2158, F2159 |
| Consent banner audience (global or specific countries) | Not stated | All users globally; Users in specific countries | Not stated | Chooses whether the consent banner shows to all users globally or only to users in specific countries. | Not seen on screen | 2026-12-05 | F2160 |
| Consent banner type | Not stated | Opt-in; Opt-out | Not stated | Chooses opt-in or opt-out for each region; the banner must be opt-in before publishing, and an opt-out banner must be changed. | Not seen on screen | 2026-12-05 | F2161–F2163 |
| Consent Initialization - All Pages trigger | Not stated | — | Not stated | Each Tag Manager web container includes this trigger by default. | Not seen on screen | 2026-12-05 | F2164 |
| Consent mode (Complianz) | Complianz wizard > Statistics – Configuration | — | Not stated | Consent mode is enabled in the Complianz wizard under Statistics – Configuration. | Not seen on screen | 2026-12-05 | F2165 |
| Consent mode (consent banner) | Not stated | — | Not stated | Consent mode turns on automatically once the consent banner is enabled. | Not seen on screen | 2026-12-05 | F2166 |
| Consent mode (Duda site) | Duda dashboard | — | Not stated | Consent mode for a Duda site is enabled from the Duda dashboard by following the listed steps. | Not seen on screen | 2026-12-05 | F2167 |
| Consent mode (iubenda) | Not stated | — | Active | Consent mode is active by default for every iubenda configuration. | Not seen on screen | 2026-12-05 | F2168 |
| Consent mode (one.com cookie banner) | Not stated | — | Not stated | Consent mode turns on automatically once the cookie banner is enabled. | Not seen on screen | 2026-12-05 | F2169 |
| Consent mode (Shopify consent banner) | Not stated | — | Not stated | Consent mode is enabled automatically once the Shopify consent banner is enabled. | Not seen on screen | 2026-12-05 | F2170 |
| Consent mode override regions | Not stated | — | Not stated | Sets default consent to denied for the chosen regions, replacing defaults in the website code. | Not seen on screen | 2026-12-05 | F2171 |
| Consent Overview feature | Not stated | On | Not stated | Turn on in Google Tag Manager to manage consent settings across the container. | Not seen on screen | 2026-12-05 | F2172 |
| Consent reprompting | Consent Studio general settings | — | Not stated | Professional feature in Consent Studio general settings. | Not seen on screen | 2026-12-05 | F2173 |
| Consent Settings tag configuration (Tag Manager) | Advanced > Consent Settings | — | Not stated | Gives tags without built-in consent checks those checks, through a tag configuration. | Not seen on screen | 2026-12-05 | F2174 |
| Consent Studio tag default settings | Not stated | — | Not stated | The Consent Studio tag in Google Tag Manager has default settings that you may change. | Not seen on screen | 2026-12-05 | F2175 |
| Content-encoding compression (proxy path) | Not stated | — | Not stated | Must be turned on for the proxy path. | Not seen on screen | 2026-12-05 | F2176 |
| conversion_linker | Not stated | — | Not stated | Setting it to false opts out of conversion linking for Ads and Floodlight. | Not seen on screen | 2026-12-05 | F2177 |
| conversion_linker parameter | Not stated | — | Not stated | Setting it to false stops first-party cookies being set on your domain; disabling it is not recommended. | Not seen on screen | 2026-12-05 | F2178, F2179 |
| Cookie banner (Square Online) | Site Preferences | Included partner cookie banner | Not stated | Choose the included partner cookie banner under Site Preferences, then click Save. | Not seen on screen | 2026-12-05 | F2180 |
| Cookie banner and Google Consent Mode v2 (WordPress plugin) | Not stated | — | Enabled | The cookie and consent banner and Google Consent Mode v2 are enabled once the WordPress plugin is activated. | Not seen on screen | 2026-12-05 | F2181 |
| Cookie banner style | Not stated | Opt In and Out | Not stated | The Opt In and Out banner blocks non-essential analytics cookies until the visitor accepts. | Not seen on screen | 2026-12-05 | F2182 |
| Cookie consent banner toggle (Ecwid) | Not stated | On | Not stated | Switching the toggle on makes the cookie consent banner active automatically. | Not seen on screen | 2026-12-05 | F2183 |
| Cookie Consent Tracking (BigCommerce) | Settings > Security and Privacy | — | Not stated | Checking it enables consent mode; enabling the consent banner also turns consent mode on automatically. | Not seen on screen | 2026-12-05 | F2184, F2185 |
| Cookie expiry extension (Google tag) | Not stated | — | Extended on each visit | Controls whether cookie expiry is extended on each visit, measured from the user's most recent visit. | Not seen on screen | 2026-12-05 | F2186 |
| cookie_domain | Not stated | — | auto | Sets the cookie on the top-level domain plus one subdomain by default. | Not seen on screen | 2026-12-05 | F2187 |
| cookie_domain parameter | Not stated | — | Not stated | Setting it to 'none' sets the analytics cookie without specifying a domain. | Not seen on screen | 2026-12-05 | F2188 |
| cookie_expires | Not stated | — | two years (63072000 seconds) | Setting it to 0 seconds makes the cookie a session cookie that ends with the browser session. | Not seen on screen | 2026-12-05 | F2189, F2190 |
| cookie_path | Not stated | — | Not stated | Sets the subpath where the Google tag cookie is stored. | Not seen on screen | 2026-12-05 | F2191 |
| cookie_update | Not stated | — | true | Controls whether GA4 and Merchant Center refresh cookies on each page load. | Not seen on screen | 2026-12-05 | F2192 |
| Country-specific consent settings (Cookie Information) | Default settings | — | Not stated | Country-specific consent settings are configured under Default settings in the Cookie Information template. | Not seen on screen | 2026-12-05 | F2193 |
| Cross-domain tracking | Not stated | — | Not stated | Can be enabled when landing page and conversion domains differ. | Not seen on screen | 2026-12-05 | F2194 |
| Custom configuration parameter | Not stated | — | Not stated | If no predefined parameter fits, type a name in the Name field to create one. | Not seen on screen | 2026-12-05 | F2195 |
| Data sharing options for linked property | Not stated | Importing audiences | Not stated | Must be enabled for the linked property, covering audience import and campaign or cost data sharing. | Not seen on screen | 2026-12-05 | F2196 |
| Data transmission controls (Google tag settings) | Not stated | Transmit limited advertising data only; Prevent all consent diagnostics data transmission; Prevent diagnostics data transmission; Don’t transmit any advertising data | Not stated | Blocks diagnostics or advertising data until consent is granted; if you do not opt in, current collection stays unchanged. | Not seen on screen | 2026-12-05 | F2197–F2202 |
| Debug mode (test device) | Not stated | On | Not stated | Turn it on for the test device so purchase parameters can be checked in DebugView. | Not seen on screen | 2026-12-05 | F2203 |
| Deep linking tracking (Singular) | Not stated | — | Not stated | Confirm the app is enabled to track deep linking in Singular. | Not seen on screen | 2026-12-05 | F2204 |
| Default ad_storage consent state | Not stated | denied | denied | Setting the default ad_storage state to denied stops Google Ads using these cookies and IDs; consent defaults are denied unless configured otherwise. | Not seen on screen | 2026-12-05 | F2205, F2206 |
| Default consent (app manifest) | Not stated | — | Not stated | Sets default consent in the app manifest so it applies to new users automatically. | Not seen on screen | 2026-12-05 | F2207 |
| Default consent mode settings (Termly) | Advanced Consent Mode Settings | — | Not stated | Default consent mode settings are configured under Advanced Consent Mode Settings. | Not seen on screen | 2026-12-05 | F2208 |
| Default consent settings by region or globally | Not stated | By region; Globally | Not stated | Default consent can be set per region or globally, with a second block covering all regions not listed. | Not seen on screen | 2026-12-05 | F2209, F2210 |
| Default consent state (ad_storage and related) | Not stated | denied | denied | Default script sets ad_storage, ad_user_data, ad_personalization and analytics_storage to denied. | Not seen on screen | 2026-12-05 | F2211–F2213 |
| Default consent state (My Agile Privacy setup) | Not stated | — | Denied | Each consent parameter starts as denied in this setup, which Google recommends for compliance. | Not seen on screen | 2026-12-05 | F2212, F2214 |
| Default consent state by consent type | Not stated | Denied | Not stated | Sets the default consent state for ad_storage, analytics_storage, ad_user_data and ad_personalization, before any tags use or update consent. | Not seen on screen | 2026-12-05 | F2215–F2218 |
| Default Google Consent Mode command | Not stated | — | Not stated | Must be configured for the regions where visitors come from. | Not seen on screen | 2026-12-05 | F2219 |
| Default Google consent state (Concord GTM setup) | Not stated | Denied | Not stated | Recommended starting state for the default Google consent settings in the Concord Google Tag Manager setup. | Not seen on screen | 2026-12-05 | F2220 |
| Destination permissions | External Account Links section of container admin settings | — | Not stated | Lets you change destination permissions at any time. | Not seen on screen | 2026-12-05 | F2221 |
| Disable Analytics Cookies toggle (Opt In and Out style) | Not stated | On | Not stated | With the Opt In and Out cookie banner style, this toggle is always On. | Not seen on screen | 2026-12-05 | F2222 |
| Domain selection (Akamai setup) | Not stated | — | Not stated | Selecting too many domains shows an error and disables the Complete setup button. | Not seen on screen | 2026-12-05 | F2223 |
| Enable consent overview | Admin > Container Settings > Additional Settings | — | Not stated | Turns on the Consent Overview page for the Tag Manager container; bulk changes take effect only after publishing. | Not seen on screen | 2026-12-05 | F2224–F2226 |
| Enable Google Consent Mode (Mandatly CMP tag) | Not stated | On | Not stated | Must be on in the Mandatly CMP tag. | Not seen on screen | 2026-12-05 | F2227 |
| Enable Personalized Advertising | Not stated | On | Not stated | Turning it on links audience lists and events or parameters to the linked Google Ads accounts. | Not seen on screen | 2026-12-05 | F2228 |
| Enable reattribution (Adjust) | Adjust settings | On | Not stated | Must be turned on in Adjust settings. | Not seen on screen | 2026-12-05 | F2229 |
| Enable Restricted Data Processing field (Tag Manager) | Google Ads Conversion and Remarketing tags | — | Not stated | Enables restricted data processing in the Google Ads Conversion and Remarketing tags. | Not seen on screen | 2026-12-05 | F2230 |
| Engaged-session threshold | Not stated | — | 10 seconds | Sets how long a session must last to count as engaged; the default is 10 seconds and it can be changed. | Not seen on screen | 2026-12-05 | F2231 |
| Execute Google Tags Before Consent (Advanced Mode) | Not stated | On | Not stated | When on, Advanced Consent Mode lets default consent tags fire as soon as the website loads. | Not seen on screen | 2026-12-05 | F2232, F2233 |
| Fastly setup method | More ways to set up | Automated | Not stated | Selects automated setup for Fastly. | Not seen on screen | 2026-12-05 | F2234 |
| First-party consent cookies | Consent Studio general settings | — | Not stated | Professional feature in Consent Studio general settings. | Not seen on screen | 2026-12-05 | F2173 |
| Gateway setup method | Not stated | Automated | Automated | Sets up the gateway through your CDN automatically; scanning your site detects the CDN. | Not seen on screen | 2026-12-05 | F2235–F2237 |
| Google Ads Retargeting (AppsFlyer) | AppsFlyer settings | On | Not stated | Turning it on in AppsFlyer enables Google Ads retargeting. | Not seen on screen | 2026-12-05 | F2238 |
| Google Analytics conversion value settings | Not stated | — | Not stated | Can be adjusted in either Google Ads or Google Analytics. | Not seen on screen | 2026-12-05 | F2239 |
| Google Analytics integration (Google & YouTube app) | Google & YouTube app settings | — | Not stated | Disconnecting it stops all Google Analytics data from the app, including purchase events. | Not seen on screen | 2026-12-05 | F2240 |
| Google Analytics Measurement ID box (Blogger) | Basic settings | — | Not stated | Enter the Google tag ID for a G- tag in this box. | Not seen on screen | 2026-12-05 | F2241 |
| Google Analytics views to import | Not stated | — | Not stated | After enabling auto-tagging and linking the accounts, you choose which Analytics views to import from. | Not seen on screen | 2026-12-05 | F374 |
| Google Consent Mode (GCM) button | Top left of the Google Tag Manager page | On | Not stated | Turn on this button to manage Consent Mode from the page. | Not seen on screen | 2026-12-05 | F2242 |
| Google Consent Mode (per region) | Not stated | On | Not stated | Must be turned on in each region where consent mode is used; when enabled, all data sent to Google carries consent information. | Not seen on screen | 2026-12-05 | F2243, F2244 |
| Google Consent Mode (Termly) | Consent Banner section > Consent Settings | On | Not stated | Set to On to enable Google Consent Mode in Termly's Consent Banner section. | Not seen on screen | 2026-12-05 | F2245 |
| Google consent mode (Usercentrics) | Usercentrics configuration | — | Enabled | Google consent mode is enabled by default in the Usercentrics configuration. | Not seen on screen | 2026-12-05 | F2246 |
| Google Consent Mode defaults (cookie banner) | Not stated | Off | Not stated | Sites in the EU and EEA are recommended to leave these defaults off; defaults can be set through the cookie banner. | Not seen on screen | 2026-12-05 | F2247, F2248 |
| Google Consent Mode option (TRUENDO) | Not stated | — | Not stated | Enabling it inserts Consent Mode boilerplate and sets default consent settings. | Not seen on screen | 2026-12-05 | F2249 |
| Google Consent Mode toggle (Commanders Act) | Commanders Act workspace | On | Not stated | The Google Consent Mode toggle must be switched on in the Commanders Act workspace. | Not seen on screen | 2026-12-05 | F2250 |
| Google Consent Mode v2 setting (Clickio banner) | Not stated | — | Not stated | Must be enabled on the Clickio consent banner. | Not seen on screen | 2026-12-05 | F2251 |
| Google settings and destinations (Tag Manager Settings) | Tag Manager Overview page > Settings | — | Not stated | Configures Google-related settings and destinations in one place. | Not seen on screen | 2026-12-05 | F2252 |
| Google signals | Not stated | On | Not stated | Turning it on is recommended for cross-device reporting and consistent conversion data. | Not seen on screen | 2026-12-05 | F2253–F2255 |
| Google Signals (Google Analytics) | Not stated | — | Not stated | Google Signals must be enabled in Google Analytics for audiences to populate correctly in Google Ads. | Not seen on screen | 2026-12-05 | F2256 |
| Google signals data collection | Admin > Data collection > Google signals data collection section | — | Not stated | Turns on Google signals data collection in Google Analytics. | Not seen on screen | 2026-12-05 | F2257 |
| Google tag (app) | Not stated | — | Not stated | Lists Google tags already loaded on the website by connected accounts, and lets you add more by ID. | Not seen on screen | 2026-12-05 | F2258 |
| Google tag gateway | Google tag section > Manage > Admin | On; Off | Not stated | Changes when Google tags fire; deleting the gateway configuration turns it off for all active domains. | Not seen on screen | 2026-12-05 | F2259–F2261 |
| Google tag gateway (Webflow) | Not stated | — | Not stated | Enabled for all tag deployments made by following the Webflow steps; republish the site after setting the tag ID. | Not seen on screen | 2026-12-05 | F2262–F2264 |
| Google tag gateway Admin setting | Google Tag Manager > Admin | — | Not stated | Shows a green Active label when the Google tag gateway is working. | Not seen on screen | 2026-12-05 | F2265 |
| Google tag gateway for advertisers | Not stated | — | Not stated | Its absence triggers a tag data restricted recommendation when a supported CDN such as Cloudflare is used. | Not seen on screen | 2026-12-05 | F2266 |
| Google tag gateway settings | Data manager > Manage under Google tag > Admin | — | Not stated | Holds the gateway settings for the Google tag, reached from Google Ads. | Not seen on screen | 2026-12-05 | F2267 |
| Google tag ID | Not stated | — | Not stated | Setting up the Google tag requires your Google tag ID. | Not seen on screen | 2026-12-05 | F2268 |
| Google tag ID (Duda) | Seo and settings > Google Tools | — | Not stated | Enter the Google tag ID here; no further action is needed to enable the gateway once it is set. | Not seen on screen | 2026-12-05 | F2269, F2270 |
| Google Tag Manager access (Akamai sign-in) | Akamai sign-in pop-up | Deny; Authorize | Not stated | Sets the access choice in the Akamai sign-in pop-up; you must choose Authorize. | Not seen on screen | 2026-12-05 | F2271 |
| Google tag settings | Tools menu > Data manager | — | Not stated | Holds the Google tag settings and destinations, reached from Data manager. | Not seen on screen | 2026-12-05 | F2272–F2274 |
| Google Tag: Event Settings variable | Google Tag Manager > Variable Configuration | — | Not stated | Creates an event settings variable that several Google tags and GA4 Event tags can reuse. | Not seen on screen | 2026-12-05 | F2275, F2276 |
| Ignore duplicate on-page configuration instances | Admin tab > Manage Google tag section | On | On | Ignores duplicate on-page configuration when two Google tags are combined; it turns on automatically in that case. | Not seen on screen | 2026-12-05 | F2277, F2278 |
| ignore_referrer | Not stated | true; false | false | Setting it to true stops Analytics from showing the referrer as a traffic source. | Not seen on screen | 2026-12-05 | F2279 |
| Implementation type field | Not stated | My Agile Privacy | Not stated | For setups without Google Tag Manager, choose My Agile Privacy here. | Not seen on screen | 2026-12-05 | F2280 |
| Import app and web metrics and Google Analytics audiences | Linking Google Analytics | On | Not stated | Turning on the toggle imports app and web metrics and Google Analytics audiences; this is recommended. | Not seen on screen | 2026-12-05 | F2281 |
| Import app and web metrics toggle | Not stated | On | Not stated | Turning it on imports site metrics from app and web into Google Ads. | Not seen on screen | 2026-12-05 | F2282 |
| Import settings (Analytics property) | 3-dot icon next to the property > Manage | — | Not stated | Lets you change the import settings for an Analytics property. | Not seen on screen | 2026-12-05 | F2283 |
| In-Page Default consent state | Not stated | Denied | Not stated | Set to denied on a banner you maintain so that conversion tracking and remarketing keep working. | Not seen on screen | 2026-12-05 | F2284 |
| In-Page Update consent state | Not stated | Granted | Not stated | Set to granted on a banner you maintain so that conversion tracking and remarketing keep working after consent. | Not seen on screen | 2026-12-05 | F2284 |
| Individual destination tag parameters | Not stated | — | Not stated | Editing a destination tag's parameters overrides the settings for that individual destination. | Not seen on screen | 2026-12-05 | F2285 |
| Initialization trigger (Tag Manager) | Not stated | — | Not stated | Sets initialization behavior for sending data directly to Google destinations. | Not seen on screen | 2026-12-05 | F2286 |
| Inject Concord Script | Not stated | — | Not stated | Recommended to uncheck in the standard Concord direct embed within the Concord Google Tag Manager template. | Not seen on screen | 2026-12-05 | F2287 |
| Key event marking (Events section) | Google Analytics Events section | — | Not stated | Events selected in the Events section are marked as key events there. | Not seen on screen | 2026-12-05 | F2288 |
| language (event settings) | Not stated | — | navigator.language | Sets the language sent with events; other event settings parameters start undefined. | Not seen on screen | 2026-12-05 | F2289 |
| language parameter | Not stated | — | navigator.language | Specifies the user's language preference. | Not seen on screen | 2026-12-05 | F2290 |
| Legal basis for TCF purposes (Google) | Not stated | legitimate interest; consent | legitimate interest | Sets whether Google relies on legitimate interest or consent for TCF purposes 2, 5, 6, 7, 9 and 10, unless the CMP restricts it. | Not seen on screen | 2026-12-05 | F2291 |
| Manage Data Transmission (Tag Manager) | Not stated | Transmit limited advertising data only; Prevent transmission of behavioral analytics data; Prevent transmission of advertising data | Not stated | Applies only to directly connected Google destinations; the options control what is sent when consent is denied. | Not seen on screen | 2026-12-05 | F2197, F2292–F2295 |
| Manage default consent settings | Not stated | No | Not stated | The consent mode override works only when this is set to No. | Not seen on screen | 2026-12-05 | F2296 |
| Measurement option (click trackers) | Not stated | Third-party click trackers; Google Analytics 4; Third-party app analytics | Not stated | Third-party click trackers can supplement Google Analytics 4 and third-party app analytics. | Not seen on screen | 2026-12-05 | F2297 |
| New vs returning customer tag parameter | Not stated | — | Not stated | Sets whether the Google tag reports new or returning customers; Google strongly recommends it for accurate campaign reporting. | Not seen on screen | 2026-12-05 | F2298, F2299 |
| On-page Default consent (Tag Assistant) | Tag Assistant > Consent tab | Denied | Not stated | Should be set to denied before the banner interaction. | Not seen on screen | 2026-12-05 | F2300 |
| Optimize sharing | Data manager > Google Analytics (GA4) & Firebase > Details | On; Off | Not stated | Turned on at a manager account, it applies to all managed accounts; each added account keeps its own setting, and turning it off needs admin access. | Not seen on screen | 2026-12-05 | F2301–F2307 |
| Overridden consent setting row (Cookie Information) | Not stated | — | Denied | Create one row per overridden setting with default denied, entering comma-separated ISO country codes in the Region box. | Not seen on screen | 2026-12-05 | F2308 |
| page_hostname | Not stated | — | location.hostname | Can be overridden to set your site's hostname. | Not seen on screen | 2026-12-05 | F2309 |
| page_location | Not stated | — | document.location | Lets you override the default page location with the full page URL. | Not seen on screen | 2026-12-05 | F2310 |
| page_path | Not stated | — | location.pathname | Lets you override the default page path with your own page path. | Not seen on screen | 2026-12-05 | F2311 |
| Provide new customer data (GTM tag) | Google Tag Manager new customer conversion tag | — | Not stated | Tick the Provide new customer data check box to send new customer data with the tag. | Not seen on screen | 2026-12-05 | F2312 |
| Re-engagement Tracking (Singular) | Partner Configuration > App-specific Configuration | — | Not stated | Must be enabled in Singular to track re-engagement for the app. | Not seen on screen | 2026-12-05 | F2313 |
| Reference region for Google service (iubenda) | Not stated | Ireland; United States | Not stated | For each Google service added to the policy, chooses a reference region. | Not seen on screen | 2026-12-05 | F2314 |
| Region box (GTM consent defaults) | Not stated | — | Not stated | Global settings row leaves Region blank; region rows list comma-separated ISO 3166-2 country codes. | Not seen on screen | 2026-12-05 | F2315–F2317 |
| Region-specific consent default | Not stated | — | Not stated | Sets consent defaults for listed regions using comma-separated ISO codes; all other regions get a separate default. | Not seen on screen | 2026-12-05 | F2318–F2325 |
| Regions where Shopify cookie banner appears | Not stated | — | Not stated | Choose the regions where the banner appears, then click Activate. | Not seen on screen | 2026-12-05 | F2326 |
| Scanner list (Consent Studio) | Not stated | — | Not stated | Scans only the homepage by default; more pages must be added to the scanner list manually. | Not seen on screen | 2026-12-05 | F2327 |
| Script Injection (Akamai integration) | Not stated | — | Not stated | Can stay disabled when you use multiple containers on Akamai. | Not seen on screen | 2026-12-05 | F2328 |
| send_page_view | Not stated | true; false | true | Setting it to false stops the default snippet from sending a page_view event. | Not seen on screen | 2026-12-05 | F2329 |
| send_page_view parameter | Configuration settings | — | Not stated | Setting it to false stops adding visitors to remarketing lists on initial page load; enhanced measurement still sends page_view events. Not recommended. | Not seen on screen | 2026-12-05 | F2179, F2330, F2331 |
| Sending Option (AppsFlyer) | AppsFlyer settings | Events attributed to any partner or organic | Not stated | Chooses which events AppsFlyer sends to Google Ads. | Not seen on screen | 2026-12-05 | F2332 |
| Session timeout | Not stated | — | 30 minutes | Sets the session timeout; the default is 30 minutes and it can be changed. | Not seen on screen | 2026-12-05 | F2333 |
| Set Google Consent Mode default status | Not stated | — | Not stated | Sets the default Google Consent Mode status in its own section of the tag. | Not seen on screen | 2026-12-05 | F2334 |
| Sharing with Google products and services (Analytics) | Not stated | — | Not stated | Unless enabled, Google Analytics acts as a service provider under the U.S. state privacy addendum. | Not seen on screen | 2026-12-05 | F2335 |
| Show all platforms (gateway scan results) | Not stated | — | Not stated | Shows all CDN platforms in scan results instead of only the detected ones. | Not seen on screen | 2026-12-05 | F2237 |
| Site stats export (Google Analytics link) | Not stated | — | Not stated | Must be enabled on the Google Analytics link before site stats can be imported. | Not seen on screen | 2026-12-05 | F2336 |
| Storage type a tag requires (Cookiebot) | Cookiebot consent settings | — | Not stated | Chooses the storage type a tag requires before it fires. | Not seen on screen | 2026-12-05 | F2337 |
| Support gtag('config') initialization checkbox | Not stated | Checked; Unchecked | Not stated | Checked makes a legacy /gtag/js Initialization trigger wait for an in-page gtag('config') command; unchecked fires on load. | Not seen on screen | 2026-12-05 | F2118, F2338–F2346 |
| Tag coverage summary filter | Not stated | Show all; Included; Suggestions; Added by you; Ignored | Not stated | Filters the URLs shown in the tag coverage summary by their status. | Not seen on screen | 2026-12-05 | F2347 |
| Tag coverage URL upload method | Not stated | Overwrite; Merge | Not stated | Overwrite replaces every URL in the coverage summary with the uploaded CSV; Merge adds new URLs and updates existing ones. | Not seen on screen | 2026-12-05 | F2348, F2349 |
| Tag Diagnostics domain alerts | Google tag settings > Your Google tag > Tag quality | — | Not stated | Chooses which domains send alerts; irrelevant domains can be stopped and re-enabled later. | Not seen on screen | 2026-12-05 | F2350, F2351 |
| Tag gateway | Not stated | On | Not stated | Switches the tag gateway on or off; enabling it changes tag firing, so Consent Mode may need adopting. | Not seen on screen | 2026-12-05 | F2352, F2353 |
| Tag ID type (TAG_ID) | Google Tag Manager Admin page > Container IDs section | GTM- ID; Ads-specific measurement ID (AW-) | GTM- ID | Sets whether the tag uses a GTM ID or an Ads-specific measurement ID generated from container settings. | Not seen on screen | 2026-12-05 | F2354, F2355 |
| Tag Manager container settings | Settings tab | — | Not stated | Tag Manager container settings are managed in one place on the new Settings tab. | Not seen on screen | 2026-12-05 | F2356 |
| Tag trigger (click tracking) | Not stated | Click; Page load | Not stated | Choose Click rather than Page load when setting up the tag for click tracking. | Not seen on screen | 2026-12-05 | F2357 |
| TCF v2.0 support (gtag_enable_tcf_support) | Not stated | — | Not stated | Adding the gtag_enable_tcf_support line above the Google tag or GTM snippet on every page enables TCF v2.0 support. | Not seen on screen | 2026-12-05 | F2358, F2359 |
| TEE (Google Ads as destination) | Not stated | — | On | Turned on automatically for advertisers who use Google Ads as a destination, with no opt-out. | Not seen on screen | 2026-12-05 | F2360 |
| traffic_type parameter (internal traffic rule) | Not stated | — | internal | Sets the traffic type value used by the internal traffic rule. | Not seen on screen | 2026-12-05 | F2361 |
| Trigger for advanced consent mode (Cookiebot) | Not stated | — | Not stated | Assigning the trigger normally used for Google's own tags enables advanced consent mode. | Not seen on screen | 2026-12-05 | F2362 |
| Untagged domains (gateway) | Not stated | Untagged domains | Not stated | Choosing untagged domains makes the gateway add the missing tag automatically. | Not seen on screen | 2026-12-05 | F2363 |
| Untagged domains (tag gateway) | Not stated | — | Not stated | Choosing untagged domains makes the gateway add the missing Google tag automatically. | Not seen on screen | 2026-12-05 | F2364 |
| Unwanted referral domains | Not stated | — | Not stated | Adds an ignore_referrer parameter to events whose traffic source matches the listed domains. | Not seen on screen | 2026-12-05 | F2365 |
| url_passthrough | Not stated | — | Not stated | Another consent setting; Google suggests considering it to keep user origin data. | Not seen on screen | 2026-12-05 | F2123, F2366 |
| Use ad partner attribution settings (Branch) | Branch | On | Not stated | Turning it on overrides the Configuration attribution windows. | Not seen on screen | 2026-12-05 | F2367 |
| User-defined data collection opt-out (Google tag setting) | Not stated | — | Not stated | Using the Google tag setting turns off user-defined data collection entirely. | Not seen on screen | 2026-12-05 | F2368 |
| User-provided data collection (Google tag) | Tag settings | Automatic collection; Manual method | Not stated | Configures the Google tag to include user-provided data, by automatic or manual collection. | Not seen on screen | 2026-12-05 | F2369, F2370 |
| User-provided data source (Google tag) | Not stated | CSS selectors; JavaScript variables | Not stated | Lets the tag collect user-provided data from CSS selectors or JavaScript variables on the page. | Not seen on screen | 2026-12-05 | F2371 |
| user_data (event settings) | Not stated | null | Not stated | Setting user_data to null opts out of user-data collection on select pages. | Not seen on screen | 2026-12-05 | F2372 |
| Wait for update in milliseconds | Not stated | — | Not stated | Another consent setting; sets how long tags wait for a consent update. | Not seen on screen | 2026-12-05 | F2123 |

### Tools: Reporting, experiments and planners

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| A/B test video assets option | Not stated | — | Not stated | Works only for Video Reach (Efficient Reach) and Video View; other video campaign types need the Custom option. | Not seen on screen | 2026-12-05 | F2373, F2374 |
| Ad destination segment (Campaigns page) | Campaigns page > Segment icon | Ad destination | Not stated | Segments the Campaigns page by ad destination. | Not seen on screen | 2026-12-05 | F2375 |
| Ad format breakdown (reports) | Segment icon > Ad format; report editor | — | Not stated | Breaks down metrics by ad format, as a segment or as a row or column. | Not seen on screen | 2026-12-05 | F2376, F2377 |
| Ad format segment | Segment menu | Ad format | Not stated | Selecting Ad format from the Segment menu shows ad formats in reports. | Not seen on screen | 2026-12-05 | F2378 |
| Ad schedule chart metric | Not stated | — | Clicks | The Ad schedule chart shows clicks by default. | Not seen on screen | 2026-12-05 | F2379 |
| Ad variation campaigns | Not stated | All campaigns; One specific campaign | Not stated | Applies the ad variation to all campaigns or to one specific campaign. | Not seen on screen | 2026-12-05 | F2380 |
| Ad variation end date | Not stated | — | Not stated | Sets when the variation ends; the end date can still be edited after creation. | Not seen on screen | 2026-12-05 | F2381, F2382 |
| Ad variation start date | Not stated | — | Not stated | Sets the start date; the variation starts automatically on that date. | Not seen on screen | 2026-12-05 | F2382, F2383 |
| Ad variation target ad type | Not stated | Responsive search ads | Not stated | Sets the ad type the variation targets. | Not seen on screen | 2026-12-05 | F2384 |
| Ad variation traffic percent | Not stated | — | Not stated | Sets the percent of traffic that sees the modified ads. | Not seen on screen | 2026-12-05 | F2381 |
| App asset experiment scorecard metrics | Not stated | — | Clicks, CTR, Impressions, Cost and All conversions | Chooses which metrics the app asset experiment scorecard shows. | Not seen on screen | 2026-12-05 | F2385 |
| Apply experiment changes | Recommendations page | Apply as an experiment | Not stated | Lets you apply a finished experiment, which adds Broad Match versions of its keywords, or apply changes automatically if results are favorable. | Not seen on screen | 2026-12-05 | F2386–F2388 |
| Apply treatment changes if treatment wins | Not stated | On | On | Applies treatment changes to the original asset group when the treatment wins. | Not seen on screen | 2026-12-05 | F2389 |
| Asset coverage table date range | Asset coverage table | — | Not stated | Change the date range to view metrics for a specific period. | Not seen on screen | 2026-12-05 | F2390 |
| Asset report columns (multi-campaign) | Not stated | — | Not stated | Sets the columns the multi-campaign asset report shows by default. | Not seen on screen | 2026-12-05 | F2391 |
| Asset report filters | Not stated | enabled state; asset type; performance | Not stated | Filters the asset report by enabled state, asset type and performance. | Not seen on screen | 2026-12-05 | F2392 |
| Auto-apply (experiment) | Not stated | On; Off | Not stated | When on, applies treatment changes to the campaign if the treatment wins; when off, the treatment arm is paused. | Not seen on screen | 2026-12-05 | F2393–F2395 |
| Auto-apply experiment variations | Not stated | — | Not stated | With auto-apply enabled, winning experiment variations upgrade the base campaign automatically. | Not seen on screen | 2026-12-05 | F2396 |
| Automatic drilldown | Not stated | — | Not stated | Turns on only when no hierarchy has been set by the user in the selection panel. | Not seen on screen | 2026-12-05 | F2397 |
| Brand Lift budget bucket | Not stated | — | Highest bucket | If no listed country is targeted, the Brand Lift budget defaults to the highest bucket. | Not seen on screen | 2026-12-05 | F2398 |
| Brand Lift campaign types | Not stated | Video; Audio; Demand Gen | Not stated | A study needs a Video, audio or Demand Gen campaign; including both video and audio lets you add either type later. | Not seen on screen | 2026-12-05 | F2399, F2400 |
| Brand Lift metric answer selection | Not stated | Single-select; Multi-select | Multiple selections | Sets whether a metric takes one answer or several; Purchase intent is single-select and Custom metric can be single or multi-select. | Not seen on screen | 2026-12-05 | F2401 |
| Brand mapped to you filter | Not stated | — | Not stated | Lets you choose specific brands, domains or sub-brands mapped to your account. | Not seen on screen | 2026-12-05 | F2402 |
| Broad Match keywords (Search) | Experiments page > plus button > Campaign features and settings | — | Not stated | Lets you choose Broad Match keywords for Search campaigns in an experiment. | Not seen on screen | 2026-12-05 | F2388, F2403 |
| Campaign subtype (feed-only test) | Not stated | Assets for retail campaigns | Not stated | Sets the subtype to choose for the feed-only test. | Not seen on screen | 2026-12-05 | F2404 |
| Campaign table column metrics | Not stated | — | Pre-selected based on the plan's objective | Chooses which metric columns show in the campaign table of the plan. | Not seen on screen | 2026-12-05 | F2405 |
| Campaigns filter (product insights) | Not stated | — | Not stated | Optionally limits product insights to one selected campaign. | Not seen on screen | 2026-12-05 | F2406 |
| Category (Discover YouTube) | Not stated | All categories; 14 core macro categories | Not stated | Filters Discover YouTube trends by category. | Not seen on screen | 2026-12-05 | F2407 |
| Comparable campaign list | Not stated | — | Not stated | Lets you add or remove campaigns until the experiment concludes, once the list is populated. | Not seen on screen | 2026-12-05 | F2408 |
| Comparable campaign reporting | Not stated | — | Not stated | Until enabled, comparable campaigns are excluded from reporting and not shown on the Report page. | Not seen on screen | 2026-12-05 | F2409–F2412 |
| Comparable campaigns (experiment) | Not stated | — | Not stated | Google picks comparable campaigns automatically unless you edit them manually during the experiment. | Not seen on screen | 2026-12-05 | F2413 |
| Compare (comparison period) | Not stated | Previous period; Previous year; Custom date range | Previous period | When Compare is on, sets the period that current data is compared against. | Not seen on screen | 2026-12-05 | F2414 |
| Compare toggle (date range selector) | Date range selector | — | Not stated | Compares two chosen date ranges in a report. | Not seen on screen | 2026-12-05 | F2415 |
| Comparison arm (Video Testing) | Not stated | — | Lowest-performing arm | Sets the arm that each test arm is compared against. | Not seen on screen | 2026-12-05 | F2416 |
| Conv. value/cost column (reports) | Not stated | — | Not stated | Turn on this column in campaign reports to see ROAS. | Not seen on screen | 2026-12-05 | F2417 |
| Conversion actions (Conversion Lift study) | Not stated | — | Not stated | For a web study, select both web conversion actions and matching Android and iOS app conversion actions. | Not seen on screen | 2026-12-05 | F2418, F2419 |
| Conversion actions (custom column metric) | Not stated | — | Not stated | With no conversion actions selected the metric is not filtered; selecting several shows total conversions across them. | Not seen on screen | 2026-12-05 | F2420, F2421 |
| Conversion actions in attribution reports | Not stated | — | All conversion actions marked as primary | Sets which conversion actions each attribution report includes; by default these are the ones marked primary. | Not seen on screen | 2026-12-05 | F2422 |
| Conversion columns in Modify Columns | Modify Columns | — | Not stated | Relevant conversion columns must be enabled here to view YouTube TV conversions. | Not seen on screen | 2026-12-05 | F2423 |
| Conversion Lift focus metric | Not stated | Conversion value; Conversions | Not stated | Conversion value reports incremental conversion value and iROAS; conversions reports incremental conversions and iCPA. | Not seen on screen | 2026-12-05 | F2424, F2425 |
| Conversion Lift study type (Based on Geo) | Lift measurement | Conversion Lift | Not stated | Selects a geo-based Conversion Lift study in Lift measurement, after choosing the plus button. | Not seen on screen | 2026-12-05 | F2426 |
| Conversion source (custom column) | Not stated | — | Not stated | Some conversion source values appear only when the account has that feature enabled. | Not seen on screen | 2026-12-05 | F2427 |
| Conversions dropdown | Not stated | Conversions; Results | Not stated | Switches the reporting dropdown between conversions and results. | Not seen on screen | 2026-12-05 | F2428 |
| Credited and adjusted metric columns (Invalid Activity Credit Report) | Not stated | — | Added | Adds credited and adjusted metric columns to the report. | Not seen on screen | 2026-12-05 | F2429 |
| Cross-campaign card campaign selection | Not stated | — | Not stated | With only Action campaigns selected, the two Action campaign types with the most reach are compared. | Not seen on screen | 2026-12-05 | F2430 |
| Custom experiment run length | Not stated | — | Not stated | Sets how long the custom experiment runs. | Not seen on screen | 2026-12-05 | F2431 |
| Custom experiment traffic and budget share | Not stated | — | Not stated | Sets the share of the original campaigns' traffic and budget the custom experiment uses. | Not seen on screen | 2026-12-05 | F2431 |
| Data exclusion dates | Not stated | — | Not stated | Data exclusion dates apply to clicks, so the conversion delay must be considered when choosing them. | Not seen on screen | 2026-12-05 | F2432 |
| Data format (custom column) | Not stated | Number; Text; True/False; Date | Number | Sets how custom column values display; the default Number shows 2 decimal places, and Text, True/False and Date columns cannot go in a chart. | Not seen on screen | 2026-12-05 | F2433, F2434 |
| Date published filter | Not stated | — | Not stated | Lets you select specific upload dates with a calendar. | Not seen on screen | 2026-12-05 | F2435 |
| Date range (Discover YouTube) | Not stated | — | Last 30 days | Sets the date range for Discover YouTube data. | Not seen on screen | 2026-12-05 | F2407 |
| Date range (text mode) | Not stated | — | Not stated | Exactly one allowed text-mode date range value must be selected. | Not seen on screen | 2026-12-05 | F2436 |
| Delayed incremental conversions (Demand Gen only studies) | Not stated | — | Not stated | Adds delayed incremental conversions to Conversion Lift reporting for Demand Gen only studies. | Not seen on screen | 2026-12-05 | F2437 |
| Demographics report view | Demographics module drop-down | Campaign view; Ad Group view; Account view | Not stated | Chooses the reporting level shown in the Demographics module. | Not seen on screen | 2026-12-05 | F2438 |
| Demographics view | Not stated | Campaign view; Ad Group view | Not stated | Filters the demographics report to campaign view or ad group view using the view drop-down menu. | Not seen on screen | 2026-12-05 | F2439 |
| Device exclusions (data exclusion) | Not stated | — | Not stated | Lets you select the devices to exclude, for example only mobile if the issue affected only mobile tracking. | Not seen on screen | 2026-12-05 | F2440 |
| Digital campaign selection (cross-media reach reports) | Not stated | — | Not stated | Choose Video campaigns within the current account scope; both report types require at least one Digital campaign. | Not seen on screen | 2026-12-05 | F2441, F2442 |
| Download options (More options menu) | Download menu > More options | Add segments; Compress file sizes; Include extra data | Not stated | Adds segments, compresses file sizes, or includes extra data in a downloaded report. | Not seen on screen | 2026-12-05 | F2443 |
| Effective frequency | Not stated | — | 1+ | Sets how many exposures count a person as reached; the default counts one exposure. | Not seen on screen | 2026-12-05 | F2444 |
| End A/B test option | Not stated | — | Not stated | The first option replaces control assets with treatment assets; the second ends the test without applying treatment assets. | Not seen on screen | 2026-12-05 | F2445, F2446 |
| End date (Video Testing) | Not stated | — | 14 days after the start date | Sets when the Video Testing experiment ends, relative to its start date. | Not seen on screen | 2026-12-05 | F2447 |
| End experiment early | Not stated | End now | Not stated | Ends an experiment before its scheduled finish. | Not seen on screen | 2026-12-05 | F2448 |
| Experiment budget share (custom experiment) | Not stated | — | Not stated | Sets what percentage of the original campaign budget goes to the experiment. | Not seen on screen | 2026-12-05 | F2449 |
| Experiment confidence level (Demand Gen A/B) | Not stated | 70%; 80%; 95% | 70% | Lower levels give faster but directional results; higher levels give more certainty. | Not seen on screen | 2026-12-17 | F2450, F2451 |
| Experiment control campaign | Not stated | — | Not stated | Limits the control campaign to upgrade-eligible, running campaigns that are not already in an experiment. | Not seen on screen | 2026-12-05 | F2452, F2453 |
| Experiment dates | Not stated | — | Not stated | Changing a custom experiment's dates lets you end it early. | Not seen on screen | 2026-12-05 | F2454 |
| Experiment outcome | Not stated | — | Not stated | After evaluating, applies the experiment's settings to the base campaign or runs it as a new independent campaign. | Not seen on screen | 2026-12-05 | F2455, F2456 |
| Experiment start date | Not stated | — | Not stated | Sets when the experiment starts. | Not seen on screen | 2026-12-05 | F2457 |
| Experiment success metric | Not stated | — | Chosen based on the experiment's campaign | The default success metric is picked automatically from the experiment's campaign. | Not seen on screen | 2026-12-05 | F2458 |
| Experiment sync | Not stated | On; Off | On | Keeps the trial matched to the base campaign; when off, later base campaign changes must be applied to the trial manually. | Not seen on screen | 2026-12-05 | F2459–F2463 |
| Experiment test type | Not stated | — | Not stated | Sets the kind of test an experiment runs when you create it. | Not seen on screen | 2026-12-05 | F2453 |
| Experiment treatment option (upgrade-eligible campaigns) | Not stated | — | Not stated | For upgrade-eligible control campaigns, the only treatment option is creating a new Performance Max campaign. | Not seen on screen | 2026-12-05 | F2464 |
| Experiment type | Not stated | Campaign features and settings; Assets; Campaign types; Custom | Not stated | Lists the experiment types on the Experiments page. | Not seen on screen | 2026-12-05 | F2465 |
| Filter category (custom column) | Not stated | — | Not stated | With nothing selected in a filter category, the custom column metric is not filtered. | Not seen on screen | 2026-12-05 | F2466 |
| Format (Audience retention card) | Videos Analytics > Audience retention card | Shorts | Not stated | Choosing Shorts shows per-second watch time for Shorts. | Not seen on screen | 2026-12-05 | F2467 |
| Format dropdown | Not stated | Ads using product data; Ads using video; All ads | Not stated | Chooses which ad formats the report covers. | Not seen on screen | 2026-12-05 | F2468 |
| Free clicks (report dimension) | Report editor > Predefined reports (dimensions) > Other | — | Not stated | Free clicks data is selected under Other in the predefined report dimensions. | Not seen on screen | 2026-12-05 | F2469 |
| Geographic breakdown of cross-media reports | Not stated | States; Regions; Sub-locations | Not stated | Breaks reports down to states, regions or sub-locations in selected countries; the choices vary by country. | Not seen on screen | 2026-12-05 | F2470 |
| Google Analytics columns | Column options > Google Analytics drop-down | — | Not stated | Chooses which Google Analytics columns to show from the Google Analytics drop-down in column options. | Not seen on screen | 2026-12-05 | F2471 |
| Insights date range | Insights page, top-right dropdown | Last 7 days; Last 28 days | Not stated | Switches the Insights page between the last 7 days and the last 28 days. | Not seen on screen | 2026-12-05 | F2472 |
| Item dimension placement (report editor) | Item Attributes dropdown | Row; X-Axis; Series; Segment | Not stated | Places item dimensions such as Item code or Item brand into the chosen report area. | Not seen on screen | 2026-12-05 | F2473 |
| Keyword column (search terms report) | Not stated | On | hidden | The Keyword column is hidden in the search terms report and must be turned on to show. | Not seen on screen | 2026-12-05 | F2474 |
| Keyword, Ad Group or Campaign columns (paid and organic report) | Not stated | Keyword; Ad Group; Campaign | Hidden | These columns are hidden by default and can be added to the paid and organic report. | Not seen on screen | 2026-12-05 | F2475 |
| Lift Studies view in Experiments | Campaigns > Experiments | Lift Studies | Not stated | Shows incremental conversions and Relative Lift for all biddable conversions in table view. | Not seen on screen | 2026-12-05 | F2476 |
| Marketing objective filter | Not stated | — | Not stated | With no marketing objective filter selected, top ads from both categories are shown. | Not seen on screen | 2026-12-05 | F2477 |
| Metrics in mobile performance snapshot | Not stated | — | Not stated | At least 4 metrics must be selected for the mobile performance snapshot. | Not seen on screen | 2026-12-05 | F2478 |
| Minimum certainty for Search Lift results | Not stated | — | Not stated | A minimum below 50% cannot be chosen; results below a higher limit such as 80% can be discarded. | Not seen on screen | 2026-12-05 | F2479 |
| Model comparison | Goals menu > Attribution > Model comparison | — | Not stated | Lets you compare attribution models. | Not seen on screen | 2026-12-05 | F2480 |
| Model comparison lookback | Not stated | Default lookback | Not stated | The Default lookback option sets each conversion's lookback to its conversion window in the Model comparison report. | Not seen on screen | 2026-12-05 | F2481 |
| Occasion (date range) | Not stated | — | Not stated | Narrows the date range within the occasion's dates; dates outside that range cannot be chosen. | Not seen on screen | 2026-12-05 | F2482 |
| Open test countries | Not stated | — | Not stated | Google recommends choosing countries that match the markets where you plan to launch. | Not seen on screen | 2026-12-05 | F2483 |
| Original campaigns (custom experiment) | Not stated | — | Not stated | Select up to 100 original campaigns for one custom experiment. | Not seen on screen | 2026-12-05 | F2484 |
| Pause original ads when applying a variation | Not stated | — | Not stated | Lets you pause the original ads and create new ads when a variation is applied. | Not seen on screen | 2026-12-05 | F2485 |
| Paused by system reason filter | Google Ads Editor | Low activity | Not stated | Filters for campaigns paused by system reason, so those paused for low activity can be found. | Not seen on screen | 2026-12-05 | F2486 |
| Performance Max placement column (placement report) | Placement report | — | Shown | The Performance Max placement column is shown by default in the placement report. | Not seen on screen | 2026-12-05 | F2487 |
| Performance Max placement type column | Not stated | — | Not shown | The placement type column must be added manually because it is not shown by default. | Not seen on screen | 2026-12-05 | F2488 |
| Performance overview duration | Drop-down on the left of the performance overview | — | Not stated | Sets the duration shown in the performance overview. | Not seen on screen | 2026-12-05 | F2489 |
| Performance reporting option (Brand Lift emails) | Not stated | — | Not stated | When this option is disabled for an address, Brand Lift emails are not sent to that address. | Not seen on screen | 2026-12-05 | F2490 |
| Performance summary report type | Performance summary drop-down | App network performance; App campaign performance | Not stated | Chooses which app report appears in the Performance summary. | Not seen on screen | 2026-12-05 | F2491 |
| Projected conversions in Conversion Lift reporting | Not stated | — | Not stated | Adds projected conversions to Conversion Lift reporting where they are available. | Not seen on screen | 2026-12-05 | F2492 |
| Projected cool-down conversions (Conversion Lift results) | Not stated | — | Not stated | Results include projected cool-down conversions by default; results without that modeling can be viewed in the tooltip or dashboard. | Not seen on screen | 2026-12-05 | F2493 |
| Reach percentage population base | Not stated | — | Not stated | Sets the population used as the base for reach percentage. | Not seen on screen | 2026-12-05 | F2494 |
| Reach Planner plan visibility | Not stated | — | Visible only to its creator | Reach Planner plans are private to their creator within a Customer ID, including plans created in a manager account, by default. | Not seen on screen | 2026-12-05 | F2495, F2496 |
| Reach Planner sharing access | Edit Sharing settings > Share in Reach Planner | View-only access | Not stated | Sets view-only sharing for a Reach Planner media plan. | Not seen on screen | 2026-12-05 | F2497 |
| Reach report demographic | Not stated | — | Female and Male aged 18-99 (adults 18+) | Sets the demographic the reach report covers; it can be narrowed. | Not seen on screen | 2026-12-05 | F2498 |
| Redownload counting option (app reporting) | Not stated | — | Not stated | One option uses a fixed redownload definition; the configured options decide redownload versus new install counts. | Not seen on screen | 2026-12-05 | F2499, F2500 |
| Report date range | Not stated | — | Available period of the selected campaigns | Sets the period the report covers; it can be narrowed. | Not seen on screen | 2026-12-05 | F2501 |
| Report email frequency and file format | Not stated | CSV; XML | Not stated | Sets how often a scheduled report email is sent and the file format. | Not seen on screen | 2026-12-05 | F2502 |
| Report hierarchy | Not stated | — | Account > Campaign > Ad group | Sets the default row hierarchy for reports other than Performance Max. | Not seen on screen | 2026-12-05 | F2503 |
| Report hierarchy (Performance Max) | Not stated | — | Account > Campaign > Asset groups | Sets the default row hierarchy for Performance Max reports. | Not seen on screen | 2026-12-05 | F2503 |
| Require statistical significance (custom experiment) | Not stated | — | Not stated | Lets you require statistical significance before the treatment arm is declared the winner. | Not seen on screen | 2026-12-05 | F2504 |
| Save as experiment | Not stated | — | Not stated | Compares new campaign settings against the original campaign before they are applied. | Not seen on screen | 2026-12-05 | F2505, F2506 |
| Save as experiment (bid strategy change) | Campaign Settings > Bidding > Change bid strategy | Save as experiment | Not stated | Instead of applying a bid change immediately, tests the new settings against the original campaign as an experiment. | Not seen on screen | 2026-12-05 | F2507–F2509 |
| Saved reports view | Not stated | All saved reports; Only the reports you created | Not stated | Chooses whether the saved reports list shows all reports or only reports you created. | Not seen on screen | 2026-12-05 | F2510 |
| Schedule frequency and time frame (scheduled solution) | Not stated | — | Not stated | Sets how often a scheduled solution runs and its time frame, chosen from the Schedule dropdown menus. | Not seen on screen | 2026-12-05 | F2511 |
| Scheduled report format | Not stated | CSV; PDF | Not stated | Sets the file format of a scheduled report. | Not seen on screen | 2026-12-05 | F2512 |
| Scheduled report frequency | Not stated | daily; weekly | Not stated | Sets how often a scheduled report is sent. | Not seen on screen | 2026-12-05 | F2512 |
| Search category metrics (default view) | Not stated | — | Conversions and search volume | The default view shows two metrics for each search category. | Not seen on screen | 2026-12-05 | F2513 |
| Search lift study | Create your lift study page | Search lift | Not stated | Ticking Search lift on the Create your lift study page sets up a Search Lift study. | Not seen on screen | 2026-12-05 | F2514 |
| Search terms for Search Lift | Not stated | — | Not stated | Choose a small number of closely related search terms, avoiding generic ones; 1-5 per term group is recommended. | Not seen on screen | 2026-12-05 | F2515–F2517 |
| Search terms report dropdown | Not stated | Search terms and landing pages for Performance Max | Not stated | Shows Performance Max segmentation of search terms and landing pages. | Not seen on screen | 2026-12-05 | F2518 |
| Search terms report view | Not stated | Landing page view | Landing page view | Sets the search terms report to open in landing page view. | Not seen on screen | 2026-12-05 | F2519 |
| Segment (statistics view) | Segment icon | None | Not stated | Removes a segment from the view when None is chosen. | Not seen on screen | 2026-12-05 | F2520 |
| Segment by ad format (Demand Gen reports) | Not stated | — | Not stated | Breaks down Demand Gen traffic in reports by ad format. | Not seen on screen | 2026-12-05 | F2521 |
| Segment by network (Demand Gen reports) | Not stated | — | Not stated | Splits Demand Gen reports by channel. | Not seen on screen | 2026-12-05 | F2522 |
| Segment by Time | Not stated | Day of the week; Day; Week; Month; Quarter; Year; Hour of day | Not stated | Breaks reporting data down by the chosen time periods. | Not seen on screen | 2026-12-05 | F2523 |
| Share campaign data with vendor (Editor checkbox) | Not stated | — | Not stated | Checking the row's box shares its selected campaign data with the vendor; unchecking stops sharing. | Not seen on screen | 2026-12-05 | F2524, F2525 |
| Share daily view trends (creator opt-in) | Not stated | — | Not stated | A creator who has not opted in has the daily view trendline hidden. | Not seen on screen | 2026-12-05 | F2526 |
| Show Everywhere toggle | Not stated | On | Not stated | Displays secondary metrics on both the forecast graph and the forecast table. | Not seen on screen | 2026-12-05 | F2527 |
| Source column (search terms report) | Not stated | — | Not stated | Adding it to the default view shows AI Max search term matching in the search terms report. | Not seen on screen | 2026-12-05 | F2528 |
| Study strength (Brand Lift) | Study settings | Standard; Lift; Enhanced lift | Not stated | Sets how strong the Brand Lift study is, chosen under study settings. | Not seen on screen | 2026-12-05 | F2529 |
| Success metric (A/B test) | Not stated | Cost per conversion; Conversion rate | Not stated | Choosing either metric requires conversion tracking in the ad group. | Not seen on screen | 2026-12-05 | F2530 |
| Success metrics (experiment) | Not stated | — | Not stated | Choose one or two success metrics before the experiment starts. | Not seen on screen | 2026-12-05 | F2531 |
| Survey language (Brand Lift) | Not stated | — | Not stated | Can be changed to match answer options written in a different alphabet, such as romanized text. | Not seen on screen | 2026-12-05 | F2532 |
| Switch to previous Insights Finder | Top navigation bar | Switch to previous Insights Finder | Not stated | During the transition period, switches to the legacy interface. | Not seen on screen | 2026-12-05 | F2533 |
| Sync (custom experiment base and treatment campaigns) | Not stated | — | Not stated | When enabled, text-customization asset removals in the base campaign also sync to the treatment campaign. | Not seen on screen | 2026-12-05 | F2534 |
| Target demo for GRPs | Not stated | — | Not stated | Shows GRPs for another demographic only when a target demo is selected; otherwise GRPs are based on A18+. | Not seen on screen | 2026-12-05 | F2535 |
| Traffic split (Uplift experiment) | Not stated | — | 50% | Sets how traffic is split in an Uplift experiment; only active campaigns can be selected. | Not seen on screen | 2026-12-05 | F2536, F2537 |
| Trend ranking | Not stated | Relevance | Relevance | Ranks trends by a balance of view volume, growth speed and recency. | Not seen on screen | 2026-12-05 | F2538 |
| TV campaign selection (cross-media reach reports) | Not stated | — | Not stated | Choose the TV campaign that corresponds to the digital campaign; TV campaigns are not pre-populated. | Not seen on screen | 2026-12-05 | F2539–F2541 |
| TV cost adjustment factor | Not stated | — | 100% | Raises or lowers TV cost above or below the default cost using an adjustment factor. | Not seen on screen | 2026-12-05 | F2542 |
| Update your original campaign (experiment apply) | Not stated | Update your original campaign | Not stated | Applying an experiment with this choice changes the original campaign itself to AI Max. | Not seen on screen | 2026-12-05 | F2543 |
| Upgrade campaign (custom experiment draft) | Not stated | — | Not stated | Selecting it in the draft makes the test campaign upgrade to AI Max at launch. | Not seen on screen | 2026-12-05 | F2544 |
| URLs to exclude from experiment | Not stated | — | Not stated | Lets an experiment exclude specified URLs so the test focuses on selected landing pages. | Not seen on screen | 2026-12-05 | F2545 |
| Value adjustment column (reports) | Modify columns > Conversion options | — | Not stated | Adds the Value adjustment column to reports when ticked and applied. | Not seen on screen | 2026-12-05 | F2546 |
| View asset details (ad-level asset report) | Ads menu > View asset details on the ad | — | Not stated | Opens the ad-level asset report for an ad in a campaign. | Not seen on screen | 2026-12-05 | F2547 |
| View-through conversion interaction type reporting | Not stated | — | Not stated | Must be enabled in that AAP to evaluate view-through conversions accurately. | Not seen on screen | 2026-12-05 | F2548 |
| Web to app first conv. column | Modify columns | — | Unchecked | Report column that must be added through Modify columns. | Not seen on screen | 2026-12-05 | F2549 |
| Winning campaign selection (custom experiment) | Not stated | — | Not stated | In custom experiments you pick the winning campaign; unsuccessful campaigns pause automatically. | Not seen on screen | 2026-12-05 | F2550 |

### Tools: Audiences and data

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Action (website visitor rule) | Not stated | Web page visit | Web page visit | Chooses the visitor action the rule matches; other options appear depending on the parameters in your website tag. | Not seen on screen | 2026-12-05 | F2551–F2553 |
| Activity window (all-app-users segment) | Not stated | — | 30 days | Sets how far back an all-app-users segment looks; the maximum is 540 days. | Not seen on screen | 2026-12-05 | F2554 |
| Ad Personalization | Not stated | Granted; Denied | Unset | Granted sets the desired consent status to grant; Denied sets it to deny and empties the CPS list. | Not seen on screen | 2026-12-05 | F2555–F2557 |
| Ad User Data | Not stated | Granted; Denied | Unset | Granted sets the desired consent status to grant; Denied sets it to deny and empties the CPS list. | Not seen on screen | 2026-12-05 | F2555–F2557 |
| ad_personalization (consent) | Not stated | denied | Not stated | Denying it disables personalized advertising, and listed features receive no data. | Not seen on screen | 2026-12-05 | F2127, F2558, F2559 |
| ad_user_data (consent) | Not stated | denied | Not stated | Denying it disables personal-data use for online advertising, including user_id and user-provided data. | Not seen on screen | 2026-12-05 | F2560 |
| Advertising features for opted-out users | Display Features guide | — | Not stated | Advertising features such as remarketing can be disabled for opted-out users, and the Google Ads or Floodlight tag can be made inactive for them. | Not seen on screen | 2026-12-05 | F2561, F2562 |
| allow_ad_personalization_signals parameter | Not stated | — | Not stated | Can disable data segment collection for users who opt out of personalized ads. | Not seen on screen | 2026-12-05 | F2563 |
| allow_interest_groups | Not stated | — | Not stated | Privacy Sandbox setting that lets you opt out of storing interest group data. | Not seen on screen | 2026-12-05 | F2564 |
| App data collection | App analytics card > Details > 3-dot icon > Edit source | Specific attributes; Standard data | Not stated | Sets the app data used for remarketing; specific attributes tailor ads to user activity, while standard data collects general website visit data. | Not seen on screen | 2026-12-05 | F2565–F2568 |
| App user data collection | Not stated | — | Not stated | Collection of your data must be enabled for the app before ads can reach people who used it. | Not seen on screen | 2026-12-05 | F2569 |
| Audience baseline | Not stated | — | Online adult population (anyone over 18) | Sets the comparison group; defaults to online adults in the selected location and date range. | Not seen on screen | 2026-12-05 | F2570 |
| Audience data look-back period | Not stated | — | Not stated | Audience data refreshes weekly and looks back 30 days unless another month is selected. | Not seen on screen | 2026-12-05 | F2571 |
| Audience data source options | Tools icon > Data manager | — | Not stated | Audience data source options are managed on the Data manager page. | Not seen on screen | 2026-12-05 | F2572 |
| Audience insights estimate settings | Not stated | — | All campaign types, languages and locations | Sets the campaign types, languages and locations used for audience insights estimates. | Not seen on screen | 2026-12-05 | F2573 |
| Audience list for Customer Match with HubSpot | Not stated | — | Not stated | Exactly one audience list from the existing segments is selected to import. | Not seen on screen | 2026-12-05 | F2574 |
| Audience list for lifecycle goal | Edit goal box | — | Not stated | Search for an uploaded audience list by name and select it; up to 100 lists can be selected. | Not seen on screen | 2026-12-05 | F2575, F2576 |
| Audience lists for existing customers | Not stated | — | Not stated | Existing customers are defined by choosing audience lists that include them; this identifies who is new. | Not seen on screen | 2026-12-05 | F2577 |
| Audience manager opening page | Audience manager | — | Your data segments | Sets the page Audience manager opens on. | Not seen on screen | 2026-12-05 | F2578 |
| Audience template (website visitors) | Not stated | Visitors of a web page | Visitors of a web page | Visitors of a web page is the most common template and the default for website visitor audience lists. | Not seen on screen | 2026-12-05 | F2579 |
| Baseline audience for Index comparisons | Not stated | — | User population in the selected location | Sets the group that Index comparisons are measured against. | Not seen on screen | 2026-12-05 | F2580 |
| Built-In Consent Checks | Not stated | ad_storage; analytics_storage | Not stated | Lists the consent checks built into the tag; ad_storage and analytics_storage should appear here. | Not seen on screen | 2026-12-05 | F2581 |
| Business type (app data collection) | Not stated | — | Not stated | The selected business type determines which website activity information is collected. | Not seen on screen | 2026-12-05 | F2582 |
| Business type (Google Ads tag) | Not stated | — | Not stated | With specific attributes or parameters, you select the business type that best fits your products and services. | Not seen on screen | 2026-12-05 | F2583 |
| Collection of remarketing data | Not stated | — | Not stated | Can be turned off for users who do not want personalized ads. | Not seen on screen | 2026-12-05 | F2584 |
| Combined segments mode | Not stated | Observation mode; Targeting mode | Not stated | Observation mode reports on added criteria without limiting viewers; Targeting mode narrows reach and allows bid adjustments. | Not seen on screen | 2026-12-05 | F2585–F2587 |
| Consent mode (banner settings) | Not stated | — | Not stated | Must be enabled in banner settings for a Google-certified CMP or a partner banner. | Not seen on screen | 2026-12-05 | F2588, F2589 |
| Consent mode default values by region (Sourcepoint template) | Sourcepoint Google Tag Manager template | — | Not stated | Region-specific consent defaults take a list of ISO 3166-2 region codes in the regions field. | Not seen on screen | 2026-12-05 | F2590, F2591 |
| Consent setting for customer data upload job | Not stated | — | Not stated | One consent setting applies to every user in a job, so users with different consent need separate jobs. | Not seen on screen | 2026-12-05 | F2592 |
| Consent signal method | Not stated | Google consent mode; IAB Transparency & Consent Framework | Not stated | Chooses how websites and apps send consent signals to Google. | Not seen on screen | 2026-12-05 | F2593 |
| Customer list channel | Not stated | — | Not stated | Several lists can be created per channel, but the same list cannot be used on multiple channels. | Not seen on screen | 2026-12-05 | F2594 |
| Customer Match for Shopify | Not stated | On | On | Turned on automatically after the Google Ads account is connected to Shopify. | Not seen on screen | 2026-12-05 | F2595 |
| Customer Match list membership duration | Not stated | — | Unlimited | Sets how long users stay on a list; it can be set to a custom time limit. | Not seen on screen | 2026-12-05 | F2596 |
| Customer Match list sharing with Google services | Not stated | — | Every Google service | Controls which Google services receive the consented-user lists you upload. | Not seen on screen | 2026-12-05 | F2597 |
| Customer Match policy compliance checkbox | Not stated | — | Not stated | Must be ticked to confirm the data was collected and shared under Customer Match policies before uploading. | Not seen on screen | 2026-12-05 | F2598 |
| Customer Match upload option | Not stated | Add members; Replace members; Remove members | Not stated | Add members appends new records, Replace members overwrites the list with a new file, and Remove members deletes the listed customers. | Not seen on screen | 2026-12-05 | F2599–F2602 |
| Customer segment data option | Not stated | Specific attributes; Standard data | Not stated | Specific attributes tailors ads to user activity (dynamic remarketing); standard data collects general website visit data. | Not seen on screen | 2026-12-05 | F2603, F2604 |
| Customer type label for a customer list | Audience Manager | Purchasers | Not stated | Labels a customer list as purchasers when Customer type is selected from the dropdown in Audience Manager. | Not seen on screen | 2026-12-05 | F2605 |
| Data collection (YouTube channel link) | Not stated | — | Not stated | Data collection must be enabled while linking YouTube channels to Google Ads accounts. | Not seen on screen | 2026-12-05 | F2606 |
| Data manager connection audience segments and conversion actions | Tools > Data manager | — | Not stated | Adds an audience segment or conversion action to an existing Data manager connection. | Not seen on screen | 2026-12-05 | F2607 |
| Data segment membership duration | Not stated | — | 30 days | Sets how long a user stays in a data segment on Search or Display Network; the maximum is 540 days. | Not seen on screen | 2026-12-05 | F2608, F2609 |
| Data source (Data manager) | Not stated | Google Analytics; Firebase | Not stated | Chooses the data source when connecting a product in Data manager. | Not seen on screen | 2026-12-05 | F2610 |
| Data source for a use case | Not stated | — | Not stated | Lets you choose a data source created earlier from the existing sources when applying a use case. | Not seen on screen | 2026-12-05 | F2611 |
| Data source for GA audiences | Not stated | Google Analytics (GA4) and Firebase | Not stated | Sets the data source used when connecting Google Analytics audiences. | Not seen on screen | 2026-12-05 | F2612 |
| Date range (audience data) | Not stated | — | Not stated | Audience data is refreshed weekly and looks back over the last 30 days unless another range is selected. | Not seen on screen | 2026-12-05 | F2613 |
| Days (action rule) | Not stated | — | Not stated | Each action rule takes a chosen action and a number of days entered for it. | Not seen on screen | 2026-12-05 | F2614, F2615 |
| Default consent state | Not stated | Denied | Denied | Sets default consent to denied; each override row lists the country codes it applies to. | Not seen on screen | 2026-12-05 | F2616 |
| Default Firebase segments | Not stated | All users; Purchasers | Not stated | Appear in Google Ads only when the account is linked to a Firebase project. | Not seen on screen | 2026-12-05 | F2617–F2619 |
| Default personal data settings | Data Manager | — | Not stated | Chooses defaults for personal data received through the website tag and personal data uploaded to Google. | Not seen on screen | 2026-12-05 | F2620 |
| Disable interest-based ads (YouTube) | YouTube Studio > Settings > Channel > Advanced Settings | — | Not stated | Checkbox in YouTube Studio Advanced Settings that disables interest-based ads. | Not seen on screen | 2026-12-05 | F2621 |
| Enable Personalized Advertising (Analytics link) | Not stated | On; Off | On | If turned off, Firebase or Analytics lists cannot be used for remarketing in App or Web campaigns. | Not seen on screen | 2026-12-05 | F2622, F2623 |
| Estimate settings (audience insights) | Not stated | — | All campaign types, language and location | Sets the campaign types, language and location used for estimates; these changes are not saved after editing. | Not seen on screen | 2026-12-05 | F2624, F2625 |
| Exclude all California users (personalized advertising) | Audience Manager section | — | Not stated | Excludes all users from California from personalized advertising data collection. | Not seen on screen | 2026-12-05 | F2626, F2627 |
| Framework (Secure Privacy portal) | Secure Privacy portal | GCM + IAB TCF 2.2 | Not stated | Selects the framework for a domain in the Secure Privacy portal. | Not seen on screen | 2026-12-05 | F2628 |
| Google autodetection (New Customer Acquisition goal) | Not stated | — | Not stated | Used automatically with the new customer goal; less comprehensive because users can clear cookies or opt out. | Not seen on screen | 2026-12-05 | F2629–F2632 |
| Google consent mode default values by region (Illow) | Illow tag settings | — | Not stated | Consent defaults are configured under the Google consent mode default values by region section. | Not seen on screen | 2026-12-05 | F2633 |
| Google consent mode toggle | Secure Privacy Legacy portal > Installation page | On | Not stated | Must be switched on in the Secure Privacy Legacy portal for Google consent mode to work. | Not seen on screen | 2026-12-05 | F2634 |
| Hash personal information on upload | Not stated | — | Not stated | When you upload unhashed data, Google Ads can hash the personal information for you. | Not seen on screen | 2026-12-05 | F2635 |
| High Value New Customer and Re-engagement Modes | Not stated | — | Not stated | Cannot be used with autodetection, tag-based remarketing lists or other Customer Match options; both modes share one list. | Not seen on screen | 2026-12-05 | F2636, F2637 |
| Import Google Analytics audiences toggle | Not stated | On | Not stated | Switch on for a property that is not enabled, then save changes. | Not seen on screen | 2026-12-05 | F2638 |
| Include people from the past 30 days | Not stated | — | Not stated | Must be checked for audiences to auto-populate when starting with an empty list. | Not seen on screen | 2026-12-05 | F2639 |
| Integrate CMP with Google Consent Mode | Not stated | — | Not stated | Enabling it connects the consent management platform to Google Consent Mode. | Not seen on screen | 2026-12-05 | F2640 |
| Interest or behavior inputs (custom segment) | Not stated | People with any of these interests or purchase intentions | People with any of these interests or purchase intentions | Sets how interest or behavior inputs in a custom segment are matched to people. | Not seen on screen | 2026-12-05 | F2641 |
| Lead form audience membership duration | Not stated | — | 30 days | Sets how long people stay in a lead form audience; the maximum is 540 days, and it should be close to the sales cycle. | Not seen on screen | 2026-12-05 | F2642, F2643 |
| List members drop-down (Upload Mobile Device IDs) | Audience manager | Upload Mobile Device IDs | Not stated | Lets you upload device IDs to a new audience list. | Not seen on screen | 2026-12-05 | F2644, F2645 |
| Main audience data source | Tools icon > Data manager | — | Not stated | Sets the main audience data source; its options are found in Data manager. | Not seen on screen | 2026-12-05 | F2646 |
| Membership duration (customer list) | Not stated | — | Not stated | Sets how long members stay on a new customer list, at most 540 days, before you select Upload and create list. | Not seen on screen | 2026-12-05 | F2647 |
| Operating system (app audience segment) | Not stated | — | Not stated | Choose the correct operating system for each audience segment; a wrong one can stop App campaign for engagement ads from serving. | Not seen on screen | 2026-12-05 | F2648, F2649 |
| Personal data defaults (website tag) | Data manager | — | Not stated | Sets default settings for personal data Google receives through the website tag. | Not seen on screen | 2026-12-05 | F2650, F2651 |
| Personalized ads (YouTube account settings) | YouTube account settings | On | Not stated | Must be on for YouTube-interaction audiences to work. | Not seen on screen | 2026-12-05 | F2652 |
| Personalized advertising data collection | Not stated | On; Off | Not stated | Lets you turn off personalized advertising data collection for users who do not want personalized ads, or for compliance reasons; the Google tag sets first-party cookies by default. | Not seen on screen | 2026-12-05 | F2626, F2653–F2655 |
| Pre-fill new YouTube-user segment | Not stated | Pre-filled with users who matched the selected actions in the past 30 days; Start empty | Not stated | Sets whether a new YouTube-user segment starts with users who matched the chosen actions or starts empty. | Not seen on screen | 2026-12-05 | F2656 |
| Protected Audience API testing opt-out | Not stated | — | Not stated | Publishers or advertisers can opt out of Protected Audience API testing at any time through the Chrome permission policy. | Not seen on screen | 2026-12-05 | F2657 |
| Publish GA audiences to Google Ads | Not stated | On | Not stated | Publishes Google Analytics audiences to the linked Google Ads account; the audience import setting can be changed in Google Analytics. | Not seen on screen | 2026-12-05 | F2658, F2659 |
| Redshift database location URL | Not stated | — | cluster-identifier.account-number.aws-region.redshift.amazonaws.com | Sets the database location URL, which defaults to the Redshift template address. | Not seen on screen | 2026-12-05 | F2660 |
| Refine action parameter | Not stated | URL; referrer URL; event snippet parameter; Google Merchant Center attribute | Not stated | Chooses the parameter a rule matches; the Merchant Center attribute works only for dynamic remarketing. | Not seen on screen | 2026-12-05 | F2661, F2662 |
| Region box for consent settings | Not stated | — | Not stated | A blank region row sets global consent; region rows list comma-separated ISO 3166-2 country codes. | Not seen on screen | 2026-12-05 | F2663, F2664 |
| Remarketing data collection (Google tag) | Not stated | — | Not stated | Where consent is legally required and not obtained, the Google tag is modified to disable collection for specific users. | Not seen on screen | 2026-12-05 | F2665 |
| Restricted data processing | Data manager > Consent settings > Website data | — | Not stated | Sets restricted data processing for website data under consent settings. | Not seen on screen | 2026-12-05 | F2666 |
| Restricted data processing checkbox (Data manager) | Tools menu | — | Not stated | Applies restricted data processing to all users in applicable U.S. states; enabling it stops California users being added to data segments. | Not seen on screen | 2026-12-05 | F2667–F2669 |
| Restricted data processing checkbox (remarketing tag) | Not stated | — | Not stated | Enables restricted data processing for all users in applicable U.S. states from the remarketing tag setup. | Not seen on screen | 2026-12-05 | F2669, F2670 |
| restricted_data_processing parameter | Not stated | true; false | false | Setting it to true makes Google limit how it uses certain data; it can also be set per user in the global site tag. | Not seen on screen | 2026-12-05 | F2671–F2673 |
| Second condition (rule) | Not stated | contains; equals; starts with | Not stated | Sets how the rule compares the chosen parameter, such as Page URL equals a given page. | Not seen on screen | 2026-12-05 | F2662, F2674 |
| Segment access (Audiences page) | Shared library > Audiences page | — | Not stated | Segment owners choose which accounts can access their segments. | Not seen on screen | 2026-12-05 | F2675 |
| Segment Insights location and language | Not stated | — | US; English | Sets the location and language used in the Segment Insights section of a custom segment. | Not seen on screen | 2026-12-05 | F2676 |
| Segment membership duration | Not stated | Unlimited; Custom time limit | Unlimited | Sets how long users stay in a customer segment; a custom time limit can be set. | Not seen on screen | 2026-12-05 | F2677 |
| Segment sharing (client account) | Not stated | — | Not stated | If a client account turns off segment sharing, campaigns in other accounts that use those segments stop running. | Not seen on screen | 2026-12-05 | F2678 |
| Segment status (Open or Closed) | Not stated | Open; Closed | Not stated | A segment can be switched between Open and Closed at any time without affecting its event snippet or settings. | Not seen on screen | 2026-12-05 | F2679 |
| Shopify audience list segments | Not stated | — | Not stated | Segments are pre-selected for import by default and can be unselected. | Not seen on screen | 2026-12-05 | F2680 |
| Tag data collection type | Shared library > Audience manager | Segments of visitors and app users; Dynamic remarketing with specific attributes or parameters | Not stated | Chooses whether the tag collects data for segments of visitors and app users or for dynamic remarketing. | Not seen on screen | 2026-12-05 | F2681, F2682 |
| Third-party app analytics provider link | Not stated | — | Not stated | A third-party app analytics provider must be linked to Google Ads before data segments can be created. | Not seen on screen | 2026-12-05 | F2683 |
| Topic selection (audience insights) | Not stated | — | Not stated | Several topics can be selected for combined results, but policy may block some sensitive topics. | Not seen on screen | 2026-12-05 | F2684 |
| Turn on conversion-based customer lists | Not stated | — | Not stated | Lets Google use user-provided data to build customer lists from your conversions. | Not seen on screen | 2026-12-05 | F2685 |
| Turn on conversion-based lists | Not stated | — | Not stated | Conversion-based customer lists appear only after this box is checked. | Not seen on screen | 2026-12-05 | F2686 |
| Unhashed data (one-time manual upload) | Not stated | — | Not stated | Google Ads hashes the data itself, so unhashed data in a one-time manual upload needs no hashing by you. | Not seen on screen | 2026-12-05 | F2687 |
| Use case (Google Drive Customer Match) | Not stated | Audiences | Not stated | Sets the use case to Audiences for a Google Drive Customer Match audience; you accept the customer data policy. | Not seen on screen | 2026-12-05 | F2688 |
| Use case (Shopify setup) | Not stated | Audiences | Audiences | Audiences is the default use case when setting up Shopify. | Not seen on screen | 2026-12-05 | F2689 |
| User ID parameter | Not stated | — | Not stated | An optional parameter that lets the tag receive a user ID per visitor, enabling features such as cross-device linking. | Not seen on screen | 2026-12-05 | F2690 |

### Tools: Merchant Center and feeds

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| All for online store (data source) | Not stated | — | Not stated | Deselecting it on a data source automatically disables Free listings, Shopping ads and Display ads. | Not seen on screen | 2026-12-05 | F2691 |
| Android app link column (business data feed) | Business Data settings attributes | — | Not stated | Adds an Android app link column to the business data feed; supporting app links lets the device OS choose between browser and app. | Not seen on screen | 2026-12-05 | F2692, F2693 |
| Automatic product attribute updates | Not stated | — | Not stated | Requires turning on the feature and setting up structured data on your websites. | Not seen on screen | 2026-12-05 | F2694 |
| aw_merchant_id | Not stated | — | Not stated | When an item is in several Merchant Center accounts, picks which account's data is read. | Not seen on screen | 2026-12-05 | F2695 |
| aw_merchant_id attribute | Not stated | — | Not stated | Set only when an item is submitted in several Merchant Center accounts, to choose which account supplies its data. | Not seen on screen | 2026-12-05 | F2696 |
| Business Profile store group for linking | Not stated | — | Not stated | If only some stores fulfill online orders, put them in a separate Business Profile group and select it when linking. | Not seen on screen | 2026-12-05 | F2697 |
| Business type (dynamic remarketing setup) | Data feeds | Other (custom option) | Not stated | The business type chosen sets the tagging parameters; Other (custom option) is used when your type is not listed. | Not seen on screen | 2026-12-05 | F2698–F2700 |
| Checkout link template attribute | Not stated | — | Not stated | Enables checkout for each product through a checkout link template attribute in the product feed. | Not seen on screen | 2026-12-05 | F2701 |
| Checkout URL template (Merchant Center account) | Not stated | — | Not stated | Enables checkout through a checkout or cart URL template set at account level in Merchant Center. | Not seen on screen | 2026-12-05 | F2702 |
| Collect specific attributes or parameters (dynamic remarketing) | Not stated | — | Not stated | Selecting this option is how dynamic remarketing is set up. | Not seen on screen | 2026-12-05 | F2703 |
| Cost of goods sold (COGS) attribute | Not stated | — | Not stated | Adds cost of goods sold to every product in the Merchant Center feed. | Not seen on screen | 2026-12-05 | F2704 |
| Countries on a data source | Not stated | — | Not stated | Deleting the last country removes the Free local listings or Local Inventory Ads add-on, which must then be enabled again. | Not seen on screen | 2026-12-05 | F2705 |
| Disable delivery after cutoff | Not stated | Off | Off | When off, delivery options stay visible after the cutoff. | Not seen on screen | 2026-12-05 | F2706 |
| Dynamic ad feed (Data feeds) | Data feeds | Dynamic ad feed | Not stated | Creates a dynamic ad feed by choosing your business type; feed items are used in ads only once approved. | Not seen on screen | 2026-12-05 | F2707–F2710 |
| Dynamic remarketing for retail | Merchant Center | — | Not stated | Must first be enabled in Merchant Center. | Not seen on screen | 2026-12-05 | F2711 |
| Excluded countries for Shopping ads | Not stated | — | Not stated | This setting is available only for Shopping ads. | Not seen on screen | 2026-12-05 | F2712 |
| Feed labels | Not stated | — | Not stated | Feed labels can be set only when a new data source is created, and only with Advanced data source management enabled. | Not seen on screen | 2026-12-05 | F2713 |
| Feed template (Ad customizer data; Page feed) | Not stated | Ad customizer data; Page feed | Not stated | Lets you download a template CSV file for the feed. | Not seen on screen | 2026-12-05 | F2714 |
| Free local listings (add-on) | Settings > Add-ons > Your add-ons tab | — | Not stated | Activated by selecting its card in the Your add-ons tab. | Not seen on screen | 2026-12-05 | F2715, F2716 |
| Google Ads link in Hotel Center (properties) | Not stated | All properties; Only some properties; No properties (unlink) | All properties | Sets which Hotel Center properties stay linked to a Google Ads account; a manager account link is needed only to enable audience use in rate rules. | Not seen on screen | 2026-12-05 | F2717–F2719 |
| Google Customer Reviews | Not stated | — | Not stated | Retailers can enable Google Customer Reviews at no charge. | Not seen on screen | 2026-12-05 | F2720 |
| History panel view | Not stated | By job; By day | Not stated | By job shows the last 7 uploaded jobs; By day shows trends for the last 7 days. | Not seen on screen | 2026-12-05 | F2721, F2722 |
| Hotel properties to link | Not stated | — | Not stated | Selects Hotel Center properties to link; no more than 100 can be selected, or the account cannot be used in the campaign. | Not seen on screen | 2026-12-05 | F2723 |
| id custom parameter | Not stated | — | Not stated | Required to enable dynamic remarketing. | Not seen on screen | 2026-12-05 | F2724 |
| In-store offer option (vehicle feed) | Not stated | Option 1; Option 2 | Not stated | Chooses how the store code is given for in-store offers; option 1 also sets the fulfillment attribute to in_store. | Not seen on screen | 2026-12-05 | F2725–F2727 |
| Installment credit type | Not stated | — | finance | Used when no installment credit type is submitted. | Not seen on screen | 2026-12-05 | F2728 |
| Installment down payment | Not stated | — | 0 | Used when no installment down payment is submitted. | Not seen on screen | 2026-12-05 | F2729 |
| Local inventory ads (add-on) | Settings > Add-ons > Your add-ons tab | — | Not stated | Activated by selecting its card in the Your add-ons tab. | Not seen on screen | 2026-12-05 | F2715, F2716 |
| Merchant Center account for vehicle feed | Not stated | — | Not stated | Selects the Merchant Center account whose approved vehicle offers feed a linked vehicle feed. | Not seen on screen | 2026-12-05 | F2730 |
| Merchant Center feed optimizations opt-out | Not stated | — | Not stated | Lets you opt out at any time through your account manager or Google; requests are typically processed in 3-5 business days. | Not seen on screen | 2026-12-05 | F2731, F2732 |
| Merchant Center link (Data manager) | Data manager > Details under Google Merchant Center | — | Not stated | Lets you unlink a Merchant Center account from Google Ads; the Apps and services page also offers Remove access. | Not seen on screen | 2026-12-05 | F2733, F2734 |
| Merchant Center link option | Not stated | Link to Merchant Center only | Not stated | Links the Google Ads account to Merchant Center without linking Business Manager. | Not seen on screen | 2026-12-05 | F2735 |
| Minimum order value surface | Not stated | online; local; online_local | online plus local | Sets where the minimum order value applies. | Not seen on screen | 2026-12-05 | F2736 |
| Physical store marketing methods | Not stated | — | Not stated | Disable them when the Shopify App API is used for online offers, to avoid ID conflicts. | Not seen on screen | 2026-12-05 | F2737 |
| Pickup later offers display | Not stated | — | Not stated | Sets where pickup later offers show; by default Google shows them in the linked Business Profile business group. | Not seen on screen | 2026-12-05 | F2738 |
| Pickup option | Not stated | — | Not stated | Enabling pickup requires the local add-on and the Advanced data source management add-on. | Not seen on screen | 2026-12-05 | F2739 |
| Pickup SLA | Not stated | multi-week | Not stated | Setting Pickup SLA to multi-week shows a fixed Store pick-up annotation on the ad. | Not seen on screen | 2026-12-05 | F2740 |
| Product pages with in-store availability (automatic selection) | Not stated | — | Not stated | Google selects these product pages automatically; merchants can opt out by contacting Google. | Not seen on screen | 2026-12-05 | F2741, F2742 |
| Product sync (Google & YouTube app) | Not stated | Off | Not stated | Turning it off during onboarding keeps measurement from breaking when third-party product sync is in use. | Not seen on screen | 2026-12-05 | F2743, F2744 |
| Regional feed labels (Merchant Center) | Merchant Center | — | Not stated | Creates feed labels for specific regions to run separate regionally targeted Demand Gen campaigns. | Not seen on screen | 2026-12-05 | F2745 |
| Restocking fee | Not stated | Flat; Percentage | 0 | Submit only one restocking fee type, flat or percentage. | Not seen on screen | 2026-12-05 | F2746 |
| Return policy label | Not stated | — | Default return policy | If no return policy label is given, the default return policy applies. | Not seen on screen | 2026-12-05 | F2747 |
| Return shipping fee | Not stated | — | 0 | Required field for the return shipping fee. | Not seen on screen | 2026-12-05 | F2748 |
| Return window type | Not stated | FINITE_RETURN_WINDOW; NO_RETURNS; LIFETIME | FINITE_RETURN_WINDOW | Sets the type of return window offered. | Not seen on screen | 2026-12-05 | F2749 |
| Shipping handling business days | Not stated | — | Monday–Saturday | Defaults to Monday–Saturday unless you customize the handling business days. | Not seen on screen | 2026-12-05 | F2750 |
| Shipping transit business days | Not stated | — | Monday–Saturday | Defaults to Monday–Saturday when not filled, and applies to all countries when no country is given. | Not seen on screen | 2026-12-05 | F2751 |
| Shipping weight | Not stated | — | Not stated | Submit when you use carrier-calculated rates or weight-based shipping services. | Not seen on screen | 2026-12-05 | F2752 |
| Shopping ads (Merchant Center) | Not stated | — | Not stated | Shopping ads must be enabled in the Merchant Center account. | Not seen on screen | 2026-12-05 | F2753 |
| Shopping ads marketing method | Merchant Center | — | Not stated | Must be enabled in Merchant Center before a product feed campaign can be used. | Not seen on screen | 2026-12-05 | F2754 |
| Site-wide adult-audience settings | Business details tab of Merchant Center | — | Not stated | Site-wide adult-audience settings are kept in the Business details tab of Merchant Center. | Not seen on screen | 2026-12-05 | F2755 |
| Store data source (Point of sale) | Data sources in Merchant Center settings > Point of sale sources | — | Not stated | Lets you add store data under Point of sale sources so store data can be submitted. | Not seen on screen | 2026-12-05 | F2756 |
| store_code attribute (in-store vehicle ads) | Not stated | — | Not stated | Identifies the store for in-store vehicle ads and is equivalent to the in-store fulfillment option. | Not seen on screen | 2026-12-05 | F2757–F2759 |
| Transit time type (carrier shipping) | Not stated | Fixed transit time; Carrier transit time | Not stated | For carrier shipping, choose either a fixed transit time or a carrier transit time. | Not seen on screen | 2026-12-05 | F2760 |
| Vehicle ads | Merchant Center > Add-ons | — | Not stated | Must first be enabled as a program in the Merchant Center account before vehicle ads can be used. | Not seen on screen | 2026-12-05 | F2761, F2762 |
| Vehicle ads add-on (Merchant Center) | Merchant Center | On | Not stated | Lets merchants in Australia, Canada, Japan and the United States turn the add-on on directly in Merchant Center. | Not seen on screen | 2026-12-05 | F2763–F2765 |
| Vehicle data sources | Not stated | — | Not stated | After enabling, vehicle data sources can be uploaded to Merchant Center for Performance Max or Standard Shopping campaigns. | Not seen on screen | 2026-12-05 | F2766 |
| vehicle_fulfillment option (Merchant Center) | Not stated | in_store; online | Not stated | Sets whether a vehicle offer is in-store or online; the in_store option needs one or more store code values. | Not seen on screen | 2026-12-05 | F2767–F2770 |
| vehicle_option attribute (installed options) | Not stated | — | Not stated | Lists installed features or options of cars for sale, comma-separated; accurate listing can improve performance. | Not seen on screen | 2026-12-05 | F2771–F2774 |
| Warranty duration unit | Not stated | — | Month | Used when no warranty duration unit is given. | Not seen on screen | 2026-12-05 | F2775 |
| Warranty duration unit (Vehicle Ads) | Not stated | month | month | Sets the unit for the warranty period; it defaults to month if unspecified. | Not seen on screen | 2026-12-05 | F2776 |

### Tools: App, lead and video campaigns

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| addGranularOption (Adjust consent, third-party sharing) | Not stated | — | Not stated | Must be enabled for Adjust consent with third-party sharing. | Not seen on screen | 2026-12-05 | F2777 |
| Adjust DDL postback behavior | Not stated | — | Not stated | Disabling or changing it requires setting up a deferred deep link callback. | Not seen on screen | 2026-12-05 | F2778 |
| AdSupport framework (Xcode project) | Xcode project | — | Not stated | Must be enabled in the Xcode project to access IDFA. | Not seen on screen | 2026-12-05 | F2779 |
| Advanced Data Sharing (AppsFlyer) | Not stated | — | Not stated | Must be enabled for Google Ads. | Not seen on screen | 2026-12-05 | F2780 |
| App platform (deep link impact calculator) | Not stated | iOS; Android | Not stated | Selects the iOS and Android platforms used by the deep link impact calculator. | Not seen on screen | 2026-12-05 | F2781 |
| App pre-registration (Play Console) | Not stated | — | Not stated | Turn it on at least 2 weeks before pre-launch marketing begins. | Not seen on screen | 2026-12-05 | F2782 |
| Attribution window (Adjust) | Not stated | — | 6 hours | Must be set to 24 hours for Google Ads. | Not seen on screen | 2026-12-05 | F2783 |
| Click Reconciliation for Modeled Lookback (Kochava) | Not stated | — | 7 days on Android; disabled on iOS | Must be 24 hours or longer for Google Ads. | Not seen on screen | 2026-12-05 | F2784 |
| Click To Install attribution window (Branch) | Not stated | — | 7 days | Must be 24 hours or longer for Google Ads. | Not seen on screen | 2026-12-05 | F2785 |
| CRM webhook URL and key | Not stated | — | Not stated | Sends lead data to a CRM through a webhook URL and key; test the connection with a small-budget campaign. | Not seen on screen | 2026-12-05 | F2786 |
| DDL test mode (test devices) | Not stated | — | Not stated | Turned on from the command line on test devices before testing deferred deep links. | Not seen on screen | 2026-12-05 | F2787 |
| Deferred deep linking (measurement SDK) | Not stated | — | Not stated | Must be enabled in the measurement SDK, either Google Analytics for Firebase or a supported App Attribution Partner. | Not seen on screen | 2026-12-05 | F2788 |
| Deferred deep linking with Google feeds (AppsFlyer) | Configuration > Integrated Partners > Google Ads (Adwords) | — | Not stated | Enables deferred deep linking with Google feeds in AppsFlyer. | Not seen on screen | 2026-12-05 | F2789 |
| Deferred deep links enabled in app measurement SDK | Not stated | — | Not stated | Deferred deep links must be enabled in the app measurement SDK. | Not seen on screen | 2026-12-05 | F2790 |
| Deferred deep links meta-data tag (GA4F) | Not stated | — | Not stated | Adding this tag to the application tag enables deferred deep links in GA4F. | Not seen on screen | 2026-12-05 | F2791 |
| enableOdmWithTimeoutInterval (SingularConfig) | Not stated | — | Not stated | Added to SingularConfig for the iOS SDK v12.8.1 or later, set to 5 seconds or longer. | Not seen on screen | 2026-12-05 | F2792 |
| Generate code with AI assistance (App Links Assistant) | Create Applink | Generate code with AI assistance | Not stated | Creates app link code with AI assistance in App Links Assistant. | Not seen on screen | 2026-12-05 | F2793 |
| Perform Deeplink Request (Kochava) | Not stated | On | On | Must be enabled for deferred deep link postbacks to Google Ads; it is on by default. | Not seen on screen | 2026-12-05 | F2794 |
| Probabilistic Attribution lookback window (Singular) | Not stated | — | 24 hours | Must be 24 hours for Google Ads. | Not seen on screen | 2026-12-05 | F2795 |
| Probabilistic Matching attribution window (Tenjin) | Not stated | — | 1 hour | Must be 24 hours for Google Ads. | Not seen on screen | 2026-12-05 | F2796 |
| Probabilistic Modeling (Adjust) | Not stated | — | Not stated | Modeled attribution switch for Adjust; it is disabled by default. | Not seen on screen | 2026-12-05 | F2783 |
| Probabilistic Modeling Matching lookback window (Airbridge) | Not stated | — | 24 hours | Must be 24 hours or longer for Google Ads. | Not seen on screen | 2026-12-05 | F2797 |
| Zapier Zap for lead form | Not stated | — | Not stated | The Zap must be configured, tested and turned on in Zapier before the lead form is finished in Google Ads. | Not seen on screen | 2026-12-05 | F2798 |

### Tools: Access and linked accounts

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Account linking (Merchant Center) | Merchant Center > 3-dot icon dropdown > Account linking | — | Not stated | Opens the Account linking option from the 3-dot icon dropdown in Merchant Center. | Not seen on screen | 2026-12-05 | F2799 |
| Account recovery remediation choice | Not stated | Restore this account as is; Additional investigation is needed | Not stated | Restore this account as is means no hijacking occurred and removes reimbursement eligibility; the other choice sends the account to support. | Not seen on screen | 2026-12-05 | F2800, F2801 |
| Actions Center Linking Account ID | Enter link request details | — | Not stated | Entered to choose the feed to link. | Not seen on screen | 2026-12-05 | F2802 |
| Brand channel selection for creator video requests | Not stated | — | Not stated | If no linked brand channel is selected, the Google Ads ID and name are shared with the creator. | Not seen on screen | 2026-12-05 | F2803 |
| Campaign Manager 360 support access toggle | Not stated | On | Not stated | When on, Google support representatives get admin access to the Google tag and can act on your behalf. | Not seen on screen | 2026-12-05 | F2804, F2805 |
| Data flow from Google Analytics to Google Ads | Not stated | — | Not stated | Enables data flow from Google Analytics to Google Ads through a control on the link. | Not seen on screen | 2026-12-05 | F2806 |
| Features given to linked Google Ads account (YouTube channel) | Not stated | — | Not stated | The channel owner chooses which features the linked account gets; linking a whole channel does not enable creator partnership features. | Not seen on screen | 2026-12-05 | F2807, F2808 |
| Google Ads API access | Not stated | — | Not stated | Requires enabling the API in a Google Cloud project and configuring OAuth 2.0 credentials. | Not seen on screen | 2026-12-05 | F2809 |
| Google tag settings access | Not stated | — | Not stated | Lets you manage access to Google tag settings separately from access to other Google products. | Not seen on screen | 2026-12-05 | F2810 |
| Property user role | Not stated | Marketer; Viewer; Editor | Not stated | Marketer can import key events and edit attribution settings; Viewer sees settings and data; Editor controls property settings but cannot manage users. | Not seen on screen | 2026-12-05 | F2811–F2813 |
| Role inheritance (properties) | Not stated | — | Not stated | Roles assigned at a parent level, such as the account, pass to the properties under it. | Not seen on screen | 2026-12-05 | F2814 |
| Services to link (Actions Center activities feed) | Not stated | Only some services; All services | Not stated | Only some services links a chosen subset of activities; All services shares the entire activities feed. | Not seen on screen | 2026-12-05 | F2815, F2816 |
| Subset feeds | Not stated | — | Not stated | Lets an advertiser link only selected properties to a Google Ads account. | Not seen on screen | 2026-12-05 | F2817 |
| Tag permission for tag-settings-only users | Not stated | Publish; Read | Not stated | Users who can only edit tag settings get either Publish or Read permission. | Not seen on screen | 2026-12-05 | F2818 |
| Uniform Bucket Access (storage bucket) | Not stated | — | Not stated | Must be enabled, with bucket IAM policy version 3 or higher, for object-level access control to work in Google Ads. | Not seen on screen | 2026-12-05 | F2819 |
| Video ad control | Not stated | — | Not stated | Lets a linked YouTube channel block unlinked Google Ads accounts from using its videos as ads, and stops such ads already running. | Not seen on screen | 2026-12-05 | F2820, F2821 |
| Zapier connection | Data Manager > Linked tab | Unlink | Not stated | Lets you unlink Zapier from the Linked tab in Data Manager. | Not seen on screen | 2026-12-05 | F2822 |

### Tools: Budget and bidding

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Auction-time bidding (Search Ads 360) | Not stated | — | Not stated | Can be enabled in a Search Ads 360 bid strategy only if the manager account accepts the link; disable it in all strategies to stop sharing conversions. | Not seen on screen | 2026-12-05 | F2823, F2824 |
| Bid strategy (Video Testing experiment) | Not stated | — | Maximize conversions | Sets the experiment bid strategy; Maximize conversions may cost more. | Not seen on screen | 2026-12-05 | F2825, F2826 |
| Bulk edit (bid strategy, bid, budget, match type) | Not stated | — | Not stated | Changes bid strategy, bid, budget or match type across all selected items. | Not seen on screen | 2026-12-05 | F2827 |
| Campaign selection (investment strategy) | Not stated | Remove from plan | Selected by default | Eligible campaigns are selected by default; Remove from plan keeps a campaign's existing budget and bid strategy unchanged. | Not seen on screen | 2026-12-05 | F2828, F2829 |
| Conversion goals (Performance Planner) | Not stated | — | Not stated | Choose plans that drive the same goal or the pre-selected conversion goals; selecting goals limits planner data to those goals. | Not seen on screen | 2026-12-05 | F2830, F2831 |
| Currency, bid strategy and targeting (portfolio bid strategy) | Portfolio bid strategies page | — | Not stated | Lets you change currency, bid strategy and targeting on the portfolio bid strategies page. | Not seen on screen | 2026-12-05 | F2832 |
| Demand Gen efficiency target | Not stated | — | 30% less restrictive than Search, Shopping or Performance Max targets | A slider lets you change the default Demand Gen efficiency targets. | Not seen on screen | 2026-12-05 | F2833, F2834 |
| Investment strategy budget option | Not stated | Reallocate unused budget; Optimize existing spend with Increase budget; Increase budget | Not stated | Reallocate moves spend from underused campaigns to top performers; Increase budget only adds budget. | Not seen on screen | 2026-12-05 | F2835–F2837 |
| Optimization goal (investment strategy) | Not stated | Clicks; Conversions; Conversion value | Not stated | Choose one goal to maximize across the investment plan. | Not seen on screen | 2026-12-05 | F2838 |
| Seasonality adjustment scope | Not stated | All campaign types; Selected campaign types | Not stated | Sets whether a seasonality adjustment covers all campaign types or only selected ones. | Not seen on screen | 2026-12-05 | F2839, F2840 |
| Smart Bidding Exploration (portfolio bid strategy) | Not stated | — | Not stated | Sets exploration at portfolio level; unchecking the same checkbox turns it off. | Not seen on screen | 2026-12-05 | F631, F633, F2841 |
| Smart Bidding Exploration (Search Ads 360) | Not stated | — | Not stated | Enabled in campaign settings, or in portfolio bid strategy settings for Search only. | Not seen on screen | 2026-12-05 | F2842 |
| Specific ad groups (seasonality adjustment) | Not stated | — | Not stated | Specific ad groups can be selected for a seasonality adjustment only in App campaigns. | Not seen on screen | 2026-12-05 | F2843 |
| TV and YouTube budget split (Reach Planner) | Not stated | Keep TV budget the same and add YouTube | Split that maximizes the plan's total reach | Chooses how the TV and YouTube budget is split; the option keeps the linear TV budget and adds YouTube on top. | Not seen on screen | 2026-12-05 | F2844, F2845 |

### Tools: Shared library and automation

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Brand category (Product or Service) | Category section | Product or Service | Not stated | A brand that is both a company and a product or service is categorized by selecting Product or Service. | Not seen on screen | 2026-12-05 | F2846 |
| Brand lists (Shared library) | Tools > Shared library | — | Not stated | Opens brand lists, where you create or choose the brand lists used for brand settings. | Not seen on screen | 2026-12-05 | F2847 |
| Bulk upload schedule | Not stated | — | Not stated | A scheduled bulk upload is not processed until the schedule selected in the save step runs. | Not seen on screen | 2026-12-05 | F2848 |
| Creator list name and description | +Create new list | — | Not stated | Sets the name and description of a new creator list. | Not seen on screen | 2026-12-05 | F2849 |
| Customizer data upload preview | Not stated | Preview | Not stated | Shows how ads will change before the customizer data is saved. | Not seen on screen | 2026-12-05 | F2850 |
| Manage creator lists table rows | Manage creator lists table | — | 3 lists | Rows can be adjusted to show more lists. | Not seen on screen | 2026-12-05 | F2851 |
| Manager-level bulk upload type | Not stated | Accounts only; Campaigns | Not stated | Choose Accounts only when the spreadsheet creates new accounts; otherwise choose Campaigns. | Not seen on screen | 2026-12-05 | F2852 |
| Negative keyword lists (manager Shared library) | Shared library > Exclusion lists | — | Not stated | Lists made in a manager account are added to the Shared library of all client accounts by default. | Not seen on screen | 2026-12-05 | F2853, F2854 |
| Script creation option | Tools section menu > Bulk actions drop-down | Start from a template; Customize | Not stated | Creates a Google Ads script from a template or as a new script to customize; scripts are written in JavaScript. | Not seen on screen | 2026-12-05 | F2855–F2858 |
| Script status | Options | Disable | Not stated | Turn off a script by choosing Disable from its Options menu. | Not seen on screen | 2026-12-05 | F2859 |
| Status column (bulk upload) | Not stated | — | Enabled | If the status column is left out for a new item, the item is enabled. | Not seen on screen | 2026-12-05 | F2860 |
| Weekly auto-apply summary emails | Not stated | — | Not stated | Requires campaign maintenance notifications to be turned on in preferences. | Not seen on screen | 2026-12-05 | F2861 |

### Tools: Campaign setup

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| AI Max for Search (API enable field) | Not stated | true | Not stated | Turns AI Max for Search on for a campaign when the API enable field is set to true. | Not seen on screen | 2026-12-17 | F2862 |
| Create your own plan option | Not stated | Create your own | Not stated | Lets you choose ad formats, pricing options and budgets yourself when building a plan. | Not seen on screen | 2026-12-05 | F2863 |
| Custom product mix ad format (Reach Planner) | Reach Planner | CPV; CPM; reservation CPM; CPA | Not stated | Chooses the ad format for a custom product mix in Reach Planner. | Not seen on screen | 2026-12-05 | F2864 |
| Plan target goal (Reach Planner) | Not stated | Total Budget; On-target reach %; TRPs; average frequency; average weekly frequency; TrueView views; Conversions | Not stated | Sets the goal the plan is built around, such as reach, frequency or conversions. | Not seen on screen | 2026-12-05 | F2865 |
| Pricing option (Reach Planner) | Not stated | Auction; Reservation; Rate-card | Not stated | Chooses how the campaign is priced; the options available depend on the campaign type. | Not seen on screen | 2026-12-05 | F2866 |
| Target Frequency average target | Not stated | Average weekly target of 2–4; Average monthly target of 4–8 | Not stated | Sets the average weekly or monthly target that the Target Frequency plan aims for. | Not seen on screen | 2026-12-05 | F2867 |
| Target Frequency campaign option | Not stated | Weekly; Monthly | Not stated | Sets whether the Target Frequency campaign runs on a weekly or monthly basis. | Not seen on screen | 2026-12-05 | F2868, F2869 |
| Travel activities services link | Not stated | Only some services; All services in Actions Center | Not stated | Only some services links a chosen subset of CSV-uploaded activities; All services shares the entire activities feed with the linked account. | Not seen on screen | 2026-12-05 | F2870, F2871 |
| YouTube and linear TV channel (Reach Planner) | Not stated | YouTube and linear TV | Not stated | Selects the combined channel; it cannot be chosen where the target market does not support TV planning. | Not seen on screen | 2026-12-05 | F2872 |

### Tools: Campaign automation

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Auto-apply recommendations | Auto-apply settings | — | Not stated | Check these settings so an undone recommendation does not reapply automatically. | Not seen on screen | 2026-12-05 | F2873 |
| Automated rule recurring schedule | Not stated | — | Not stated | Sets an automated rule to run on a recurring schedule after a first run that checks its impact. | Not seen on screen | 2026-12-05 | F2874 |
| Campaign condition (automated rule) | Not stated | — | Not stated | Limits an automated rule to specific campaigns, chosen through a campaign condition. | Not seen on screen | 2026-12-05 | F2875 |
| Campaign on/off schedule rules | Not stated | Enable campaigns; Pause campaigns | Not stated | A one-time campaign on/off schedule uses one Enable campaigns rule and one Pause campaigns rule. | Not seen on screen | 2026-12-05 | F2876 |
| Final URL rule action | Create an automated rule | Set a new URL; Add text to an existing URL; Find and replace text in a URL | Not stated | Chooses how a final URL rule changes URLs: set a new URL, add text, or find and replace text. | Not seen on screen | 2026-12-05 | F2877, F2878 |
| Final URL rule device scope | Not stated | URLs on all devices; only the mobile final URL | Not stated | Chooses whether a final URL rule applies to URLs on all devices or only the mobile final URL. | Not seen on screen | 2026-12-05 | F2879 |
| Pre-fill (Demand Gen from Performance Max) | Recommendations page > Add a Demand Gen campaign recommendation | Pre-fill | Not stated | Creates a pre-filled Demand Gen campaign; changes made before pre-fill are overwritten, and changes made after are kept. | Not seen on screen | 2026-12-05 | F2880–F2883 |
| Rule email frequency | Email results section | No emails | Not stated | Sets how often rule result emails are sent; choosing No emails stops them. | Not seen on screen | 2026-12-05 | F2884–F2886 |
| Rule status | Status icon down-arrow | Pause | Not stated | Pausing a rule stops it running; its email updates stop too. | Not seen on screen | 2026-12-05 | F2885, F2887 |

### Tools: Targeting and delivery

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Audience bid adjustment (bulk upload) | Not stated | — | Not stated | A bulk upload can edit only the audience bid adjustment, not other audience edits. | Not seen on screen | 2026-12-05 | F2888 |
| Country and Languages segments | Segment estimate settings | — | Not stated | Country and Languages segments can be added from the segment estimate settings. | Not seen on screen | 2026-12-05 | F2889 |
| Device selection (seasonality adjustment) | Not stated | — | Not stated | Device selection does not apply to App campaigns in a seasonality adjustment. | Not seen on screen | 2026-12-05 | F2890 |
| Include Display Network (Search campaign) | Google Ads Editor > Include Display Network dropdown | Enabled | Not stated | Selecting Enabled turns on Display Expansion for a Search campaign. | Not seen on screen | 2026-12-05 | F2891 |
| Include non-skippable video ad formats | Conversions settings in Google Ads | On | Not stated | Opts in to bumper ads on in-stream YouTube and AdMob rewarded and interstitial inventory; other short video formats are not controlled by it. | Not seen on screen | 2026-12-05 | F2892–F2895 |
| Location Manager | Tools > Shared library > Location Manager | — | Not stated | Holds the locations you can use; a group built with attribute filters automatically includes future matching locations. | Menu entry seen on screen | 2026-12-05 | F2896–F2898 |
| Video partners on the Display Network (GVP) | Forecast page | Included; Excluded | Included | Includes or excludes Google video partners in a media plan or ad format; removing them on the plan page limits targeting to selected lineups. | Not seen on screen | 2026-12-05 | F2899–F2901 |

### Tools: Account settings

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Custom notifications | Not stated | — | Not stated | Custom notifications require push notifications to be turned on first. | Not seen on screen | 2026-12-05 | F2902 |
| Google Partners directory listing | Company details page | Opt out | Not stated | Sets whether the company is listed in the Google Partners directory; only Premier Partner or Partner status can be listed. | Not seen on screen | 2026-12-05 | F2903–F2905 |
| Label filter | Not stated | Any of the selected labels | Any of the selected labels | Filters items to those with any, all or none of the selected labels. | Not seen on screen | 2026-12-05 | F2906 |
| Notification check schedule (advanced settings) | Not stated | — | Not stated | Sets how often, on which day and at what time notification eligibility is checked. | Not seen on screen | 2026-12-05 | F2907 |
| Partner badge HTML snippet | Company details card | — | Websites listed on the Company details card | Controls where the Partner badge HTML snippet can appear; by default it can appear on the listed websites. | Not seen on screen | 2026-12-05 | F2908 |
| Termly plan | Not stated | Basic; Pro | Not stated | Chooses one of the two Termly plugin plans. | Not seen on screen | 2026-12-05 | F2909 |
| Usercentrics plan | Not stated | Free; Business | Not stated | Chooses one of the two Usercentrics plugin plans. | Not seen on screen | 2026-12-05 | F2910 |

### Tools: Ads and assets

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Creator search view | Table view icon, top right of Creator search tab | Card view; Table view | Card view | Switches creator search results between card view and table view. | Not seen on screen | 2026-12-05 | F2911, F2912 |
| Creator suggestion feedback | Three-dot menu on creator card | Thumbs-up; Thumbs-down | Not stated | Gives feedback on a creator suggestion. | Not seen on screen | 2026-12-05 | F2913 |
| Final mobile URL | Google Ads Editor | — | Not stated | Enabled only in Google Ads Editor, as a standard ad field. | Not seen on screen | 2026-12-05 | F2914 |
| Merchant photos from Business Profile | Location Manager | — | Not stated | Lets you opt out of showing merchant photos from Google Business Profile in Google Ads. | Not seen on screen | 2026-12-05 | F2915 |
| Table view default filters | Not stated | — | Subscriber count; Average views; Creator location; Ways of contact | Sets the filters shown by default in table view. | Not seen on screen | 2026-12-05 | F2916 |

### Tools: Brand safety and policy

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ads to appeal | Troubleshooting > Policy manager | — | Not stated | Selects which ads to include in the appeal. | Not seen on screen | 2026-12-05 | F2917 |
| Policy appeal reason | Not stated | Dispute decision; Made changes to comply with policy | Not stated | Chooses the reason given when filing a policy appeal. | Not seen on screen | 2026-12-05 | F2918 |
| Reason for appealing | Troubleshooting > Policy manager | Dispute decision; Made changes to comply with policy | Not stated | Sets the reason given when appealing a policy decision on ads. | Not seen on screen | 2026-12-05 | F2919 |
| Response form option (policy notice) | Not stated | Acknowledge; Fixed issue; I believe I was contacted in error | Not stated | Choosing acknowledge gets weekly URL list updates; fixed-issue gets a compliance confirmation within 2 weeks. | Not seen on screen | 2026-12-05 | F2920–F2922 |

### Tools: Billing and payments

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| BillingActionType (billing transfer, bulk upload) | Not stated | — | BillingTransfer | Changing this default parameter makes the upload fail. | Not seen on screen | 2026-12-05 | F2923 |
| BillingActionType (new invoice setups, bulk upload) | Not stated | — | BillingSignup | Default parameter for adding new invoice setups in a bulk upload. | Not seen on screen | 2026-12-05 | F2924 |
| Partners promotional offer credit | Not stated | — | Not stated | Choose one of the credit values, review terms, and select Redeem to apply it to specific clients; not applied automatically. | Not seen on screen | 2026-12-05 | F2925–F2929 |

### Tools: Keywords and matching

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Disable search term matching (AI Max ad group) | Not stated | — | Not stated | Disables search term matching in an ad group whose campaign has AI Max, so individual keyword match types take effect. | Not seen on screen | 2026-12-17 | F2930 |
| Keyword Planner network settings | Not stated | Google and search partners | Not stated | Selecting it also returns ideas for other Google search sites and partner sites. | Not seen on screen | 2026-12-05 | F2931 |

### Tools: Shopping and Performance Max

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Language and logo settings (Performance Max upload) | Not stated | — | Not stated | Required upload fields, especially language and logo settings, must be filled in correctly. | Not seen on screen | 2026-12-05 | F2932 |
| Vehicle Ads add-on | Not stated | — | Not stated | Enabling the add-on requires a linked Google Business Profile account. | Not seen on screen | 2026-12-05 | F2933 |

### Tools: Creative formats

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Shorts video comments (YouTube Studio) | YouTube Studio | — | Not stated | Turn on so viewers can comment on Shorts ads. | Not seen on screen | 2026-12-05 | F2934 |
