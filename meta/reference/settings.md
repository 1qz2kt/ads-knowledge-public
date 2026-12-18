# Meta settings reference

Verified on: 2026-11-30 to 2026-12-18 · Tags: see [README](../README.md#evidence-tags)

The settings in Meta Ads Manager and the tools you open from it, one row each: where it is, the choices, the default, what it changes and, when the library has one, a picture of the screen. Use this page to find a control and its choices. Use the numbered modules to decide what to choose, and [19 — Ads Manager step by step](../19-ads-manager-visual-guide.md) to see the screens in order.

## How to read it

- Every row is `[M]`: it comes from Meta's own pages or from screens of Meta's tools recorded for this library.
- **Level** is where you set it. A campaign holds ad sets, and an ad set holds ads. "Account level and tools" covers settings for the whole ad account and the other screens (billing, audiences, Events Manager, reports).
- **Where** is the path as a source names it. **Not stated** means no recorded source names it.
- **Options** are the named choices the sources give, in their words. A dash means they name none: the control may be a switch or a box to type in.
- **Default** is filled only where a source says so (54 rows). **Not stated** means no recorded source names a default, not that there is none. What one recorded account showed is not counted as a default.
- **Screen** links a redacted picture from module 19 (118 rows). Pictures were taken in one account on 1 December 2026, so yours may look different.
- **Checked** is the newest day a page or screen behind the row was read. Facts from the first research round carry no date of their own, so they show the day that round read them (2026-11-30 or 2026-12-01).
- **Source** numbers belong to this page. To see a fact and its address: `python3 research-kit/tools/kb_query.py --facts meta/research/facts.jsonl --cite settings F1`
- **Pages disagree** means current Meta pages say different things. Check the screen you are using.

## What it does not do

- It is not every control Meta has. It holds the settings that a recorded fact names. Result metrics are not settings and are left out, as are controls in Commerce Manager, the WhatsApp and Instagram apps, Business Suite and "boost post".
- It describes Ads Manager, not the Marketing API. API fields and API defaults are left out unless a row says otherwise. Rows with "Marketing API" in the setting name or the Default cell are API-only or API-sourced.
- An AI model (Gemini) sorted the facts into rows. A script then checked that every option and default appears in a fact the row cites. A script cannot check the wording of "What it changes", so before a decision that costs money, read the fact and Meta's current page.
- Meta renames and moves controls often.

## Contents

| Level | Section | Rows |
|---|---|---|
| Account | [Advertising settings](#advertising-settings) | 16 |
| Account | [Billing and payments](#billing-and-payments) | 15 |
| Account | [Business, people and access](#business-people-and-access) | 13 |
| Account | [Audiences](#audiences) | 20 |
| Account | [Datasets and tracking (Events Manager)](#datasets-and-tracking-events-manager) | 39 |
| Account | [Brand safety and suitability](#brand-safety-and-suitability) | 13 |
| Account | [Tests and experiments](#tests-and-experiments) | 6 |
| Account | [Ads Manager table and toolbar](#ads-manager-table-and-toolbar) | 14 |
| Account | [Columns, breakdowns and reports](#columns-breakdowns-and-reports) | 24 |
| Account | [Automated rules](#automated-rules) | 6 |
| Campaign | [Campaign details](#campaign-details) | 11 |
| Campaign | [Special ad categories](#special-ad-categories) | 1 |
| Campaign | [Budget, bidding and schedule](#budget-bidding-and-schedule) | 9 |
| Campaign | [Advantage+ and campaign setup](#advantage-and-campaign-setup) | 9 |
| Campaign | [Other campaign settings](#other-campaign-settings) | 2 |
| Ad set | [Conversion and performance goal](#conversion-and-performance-goal) | 14 |
| Ad set | [Attribution](#attribution) | 4 |
| Ad set | [Bidding, billing and delivery](#bidding-billing-and-delivery) | 5 |
| Ad set | [Budget and schedule](#budget-and-schedule) | 5 |
| Ad set | [Audience](#audience) | 21 |
| Ad set | [Placements, devices and brand safety](#placements-devices-and-brand-safety) | 14 |
| Ad set | [Other ad set settings](#other-ad-set-settings) | 3 |
| Ad | [Name, identity and partnership](#name-identity-and-partnership) | 8 |
| Ad | [Setup and format](#setup-and-format) | 12 |
| Ad | [Creative, text and media](#creative-text-and-media) | 30 |
| Ad | [Advantage+ creative](#advantage-creative) | 12 |
| Ad | [Destination and call to action](#destination-and-call-to-action) | 10 |
| Ad | [Lead forms and messages](#lead-forms-and-messages) | 19 |
| Ad | [Tracking and URL parameters](#tracking-and-url-parameters) | 13 |
| Ad | [Preview and duplicating](#preview-and-duplicating) | 6 |
| | [Replaced settings](#replaced-settings) | 8 |

## Account level and tools

### Advertising settings

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Account controls | Your business | — | Not stated | Limits who sees your ads and where they appear. | [picture](../assets/ui/74-advertising-settings-top-shortcuts-business.png) | 2026-11-30 | F1 |
| Value rules | Advertising settings > Your business > Value rules | — | Not stated | Tells Meta how much more certain audiences, placements, and conversion locations are worth to your business. | [picture](../assets/ui/74-advertising-settings-top-shortcuts-business.png) | 2026-12-05 | F1–F5 |
| Age-restricted goods and services | Advertising settings > Audience controls | — | Not stated | Sets a minimum age for the ad account, making the unknown-age option unavailable when creating a campaign. |  | 2026-12-09 | F6, F7 |
| Audience controls | Shortcuts strip | — | Not stated | Sets who you want to see your ads at the ad account level. | [picture](../assets/ui/74-advertising-settings-top-shortcuts-business.png) | 2026-11-30 | F8–F15 |
| Custom audience exclusions | Advertising settings | — | Not stated | Sets custom audience exclusions at the account level, including for Advantage+ app campaigns. |  | 2026-12-05 | F16–F19 |
| Engaged audience | Shortcuts strip | — | Not stated | Creates a custom audience for people who are aware of your business but have not made a purchase. | [picture](../assets/ui/74-advertising-settings-top-shortcuts-business.png) | 2026-11-30 | F8 |
| Existing customers | Shortcuts strip | — | Not stated | Creates a custom audience for people who have purchased your products and signed up for your services. | [picture](../assets/ui/74-advertising-settings-top-shortcuts-business.png) | 2026-11-30 | F8 |
| Location inclusions and exclusions | Advertising settings | — | Not stated | Sets account-wide location controls, including excluded locations and city, town, or region targeting. |  | 2026-11-30 | F16, F17, F20–F25 |
| Minimum age | Advertising settings > Audience controls | — | 18+ (21 in some countries) | Sets a default minimum age for the ad account; when set for age-restricted goods and services, the unknown-age option is not offered at campaign creation. |  | 2026-12-09 | F16, F17, F20, F21, F24–F28 |
| Placement controls | Shortcuts strip | — | Not stated | Sets where you want your ads to appear at the ad account level, applying even when Advantage+ placements are used. | [picture](../assets/ui/74-advertising-settings-top-shortcuts-business.png) | 2026-12-01 | F8–F12, F14, F15, F29, F30 |
| Audience segments | Audience segments | — | Not stated | Defines your engaged audience and existing customers using custom audiences to enable reporting breakdowns for all sales campaigns in the ad account. | [picture](../assets/ui/74b-advertising-settings-creating-ads-cards.png) | 2026-11-30 | F31–F33 |
| Test new creative features | Creating ads | — | Not stated | Tests new creative features in eligible campaigns to help improve features and ad performance. | [picture](../assets/ui/74b-advertising-settings-creating-ads-cards.png) | 2026-11-30 | F34 |
| Verifications and ad transparency | Advertising settings > Creating ads | — | Not stated | Start and track verifications, and fill in default advertiser and payer details for ad transparency. | [picture](../assets/ui/74b-advertising-settings-creating-ads-cards.png) | 2026-11-30 | F34 |
| Name templates | Advertising settings > Creating ads | — | Not stated | Names campaigns, ad sets and ads the same way, from templates that follow your naming rules. | [picture](../assets/ui/74b-advertising-settings-creating-ads-cards.png) | 2026-11-30 | F34 |
| Third-party reporting | Advertising settings > Creating ads | — | Not stated | Tracks conversions from ads in your third-party reporting tool when buyers browse products or check out on Meta. | [picture](../assets/ui/74b-advertising-settings-creating-ads-cards.png) | 2026-12-09 | F34, F35 |
| Datasets and pixels | Advertising settings | — | Not stated | A card for checking the status of the datasets and pixels connected to the ad account. | [picture](../assets/ui/74b-advertising-settings-creating-ads-cards.png) | 2026-11-30 | F36 |

Sources: F1–F36

### Billing and payments

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Payment setting | Not stated | automatic billing; available funds | Not stated | Sets whether you are charged at your payment threshold and monthly bill date or add money in advance before ads run. |  | 2026-12-05 | F37–F40 |
| Default payment method | Billing and payments > Payment methods | American Express card; line of credit; Direct debit; Online banking; monthly invoicing; VNPay; PayPal | Not stated | Sets the payment method used to pay for ads, using either automatic billing or prepaid available funds. |  | 2026-12-05 | F41–F67 |
| Auto reload | Not stated | — | Not stated | Adds funds automatically when the available balance falls below a chosen amount so ads are not interrupted. |  | 2026-12-05 | F40, F68 |
| Payment threshold | Payment settings | — | Not stated | Sets the amount you can spend before Meta charges you and issues a bill. |  | 2026-12-05 | F69–F73 |
| Account spending limit | Payment settings > Account spending limit > Options | — | Not stated | Sets a lifetime spending cap across all campaigns in the ad account; ads pause when reached. Can be reset manually or automatically on the 1st of each month on some accounts. |  | 2026-12-05 | F74–F93 |
| Account spend limit reset | Payment settings > Account spending limit | — | Not stated | Resets the amount spent towards the account spending limit manually or automatically on the 1st of every month. |  | 2026-12-05 | F85, F92, F94, F95 |
| Tax ID | Ad account settings | — | Not stated | Stores country-specific tax identification details such as TIN, PAN, BAN, VAT registration status, or business declaration. |  | 2026-12-05 | F96–F102 |
| Vietnamese tax code | Payment settings | — | Not stated | Optionally adds a Vietnamese tax code so it appears on receipts for VAT-registered advertisers. |  | 2026-12-05 | F103, F104 |
| VAT registration | Not stated | — | Not stated | Stores your VAT registration number, or can be left blank if you do not have one. |  | 2026-12-05 | F105 |
| Date range | Billing & payments > Payment activity | — | Not stated | Filters receipts by date range so you can find the receipt you want. |  | 2026-12-05 | F106–F108 |
| Campaign breakdown | Not stated | — | Not stated | Selects the campaign breakdown criteria before creating the report. |  | 2026-12-05 | F109 |
| Invoice breakdown | Not stated | — | Not stated | Selects the invoice breakdown criteria before creating the report. |  | 2026-12-05 | F109 |
| Report type | Invoice report | Invoice and campaign | Not stated | Selects the type of report when creating an invoice report. |  | 2026-12-05 | F110 |
| Currency and time zone | Payment settings > Business info > Edit | — | Not stated | Changes the ad account's currency and time zone. |  | 2026-12-05 | F111–F114 |
| Deactivate ad account | Ad account settings > Business payments | — | Not stated | Deactivates the ad account from a desktop computer. |  | 2026-12-05 | F115–F117 |

Sources: F37–F117

### Business, people and access

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad account roles | Ad account settings > Ad account roles | — | Not stated | Adds people to an ad account not in a business portfolio, assigns their role, or removes users. |  | 2026-12-05 | F118–F125 |
| Business portfolio access | Settings > People | — | Not stated | Changes a person's business portfolio or asset permissions, or removes them. |  | 2026-12-05 | F126–F134 |
| Partners | Settings > Users > Partners | Give a partner access to your assets; Ask a partner to assign you their assets; Remove from business portfolio | Not stated | Shares assets with a partner, requests partner assets, or removes a partner from the business portfolio. |  | 2026-12-05 | F135–F145 |
| System users | Settings > Users > System users | — | Not stated | Creates a named system user and selects an app and permissions to generate a token. |  | 2026-12-05 | F146–F149 |
| Two-factor authentication | Settings > Business portfolio info > Business options | No one; Everyone; Admins only | Not stated | Sets who is required to use two-factor authentication for the business portfolio. |  | 2026-12-05 | F150–F157 |
| Ad limit per ad account | Ad limits per Page > Edit | — | Not stated | Sets how many active or in-review ads an ad account or business portfolio can run for a Page; 0 blocks it. |  | 2026-11-30 | F158, F159 |
| Leads access | Gear > Integrations > Leads access > Customise access | — | Not stated | Enables and customises who in the business portfolio can access lead data. |  | 2026-11-30 | F160 |
| Tagging approvals | Branded content | — | Not stated | Notifies a business partner when tagged in a branded content post if you are on their approved partners list. |  | 2026-12-05 | F161 |
| Cryptocurrency ads | Authorisations and verifications | — | Not stated | Applies for or shares cryptocurrency ads authorisation for selected ad accounts and an eligible country. |  | 2026-12-05 | F162–F165 |
| Email notifications | Notifications | — | Not stated | Must be on for Meta's authorisation confirmation email to reach you. |  | 2026-12-05 | F166 |
| Budget cap | Ads MCP server settings | — | Not stated | Blocks AI agent budget requests above a chosen maximum amount. |  | 2026-12-05 | F167–F170 |
| Create campaigns | Ads MCP server settings | Blocked | Not stated | Denies AI agent requests to create campaigns when set to Blocked. |  | 2026-12-05 | F167, F170, F171 |
| Edit or set budget | Ads MCP server settings | Blocked | Not stated | Denies AI agent requests to change budgets when set to Blocked. |  | 2026-12-05 | F167, F170, F172 |

Sources: F118–F172

### Audiences

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Create audience | Audiences > Create audience | Custom audience; Lookalike audience; Saved audience | Not stated | Starts creating a new custom, lookalike, or saved audience. | [picture](../assets/ui/17-audiences-create-audience-menu.png) | 2026-12-05 | F173–F178 |
| Custom audience source | Audiences | Website; Customer list; App activity; Offline activity; Catalog; Video; Instagram profile; Lead form; Events; Instant Experience; Facebook Page; Shopping; On-Facebook listings | Not stated | Selects the data source used to build a Custom Audience of people who showed interest. | [picture](../assets/ui/18-audiences-custom-audience-source-chooser.png) | 2026-12-01 | F179, F180 |
| Label groups | Audiences | Customers; Engaged audiences; Other audiences; High value; Low value; At risk; Disengaged; General customers | Not stated | Organizes audiences into label groups and labels in the advanced list view. |  | 2026-12-01 | F181 |
| Audiences tabs | Audiences | All audiences; Active ads; Action needed; Unlabeled audiences | Not stated | Filters the audiences list by status or labeling state. |  | 2026-12-01 | F181 |
| Customer list: inclusions or exclusions | Audiences > Create audience > Custom audience > Customer list > Add list | Inclusions or exclusions; Only exclusions | Not stated | Sets whether a customer list custom audience can be used for both inclusions and exclusions, or only exclusions. |  | 2026-11-30 | F182, F183 |
| Map identifiers | Audiences > Create audience > Custom audience > Customer list | — | Not stated | Maps uploaded customer list columns to Meta identifiers before importing and creating the audience. |  | 2026-11-30 | F182 |
| Select value column | Audiences > Create audience > Custom audience > Customer list | — | Not stated | Chooses the customer value column in a customer list to build a customer value custom audience for value-based lookalikes. |  | 2026-11-30 | F182, F184 |
| Edit customer list | Audiences > Edit | Replace customers; Add customers; Remove customers | Not stated | Updates an existing customer list by replacing the whole list, adding customers, or removing customers without resetting learning. |  | 2026-11-30 | F185 |
| Update list | Not stated | — | Not stated | Refreshes an outdated customer list. |  | 2026-12-05 | F186 |
| Show audience overlap | Audiences > Actions > Show audience overlap | — | Not stated | Compares up to five audiences of at least 10,000 Accounts Centre accounts to show shared account count and overlap percentage. |  | 2026-11-30 | F187, F188 |
| Lookalike source | Audiences > Create audience > Lookalike Audience | — | Not stated | Selects the Custom Audience used as the source for a Lookalike Audience. |  | 2026-12-05 | F175, F178, F189, F190 |
| Lookalike audience size | Audiences | — | Not stated | Uses a slider to choose a lookalike audience size range from 1 to 10 percent. |  | 2026-12-05 | F190–F192 |
| Lookalike: advanced options | Audiences | — | Not stated | Creates a set of non-overlapping Lookalike audiences at once by choosing the number of audiences and sliders. |  | 2026-12-05 | F190, F193 |
| Video audience | Audiences | All video viewers; Engaged video viewers; Highly engaged video viewers; Facebook Page; Instagram professional account; Campaign; Video ID | Not stated | Selects one video viewing threshold for a video engagement custom audience, where broader options include narrower ones. |  | 2026-11-30 | F194, F195 |
| Facebook Page audience: match any or all | Audiences > Create audience > Custom audience > Facebook Page | Any; All | Not stated | Chooses whether Accounts Centre accounts must meet any or all of up to five Page engagement criteria. |  | 2026-11-30 | F196 |
| Facebook Page audience: engagement event | Audiences > Create audience > Custom audience > Facebook Page | Everyone who engaged with your Page | Everyone who engaged with your Page | Selects the Page engagement event used to build a Facebook Page custom audience. |  | 2026-11-30 | F196 |
| Facebook Page audience: days kept | Audiences > Create audience > Custom audience > Facebook Page | — | Not stated | Sets the number of days, up to 365, to keep people in a Facebook Page engagement custom audience. |  | 2026-11-30 | F196 |
| Event audience: who to include | Audiences | Going or Interested; Going only; Interested only; visited event page; engaged; entered ticket purchase flow; purchased tickets; abandoned ticket flow | Not stated | Selects which event interactions include people in an events engagement custom audience, with dynamic retention up to 365 days. |  | 2026-11-30 | F197 |
| Instant Experience audience | Audiences | — | Not stated | Creates a custom audience by choosing engagement type, retention in days, Page, and up to five Instant Experience page sections. |  | 2026-11-30 | F198 |
| Lead form audience | Audiences > Create audience > Custom audience > Lead form | — | Not stated | Builds a custom audience by choosing Events, Page, Lead form, and Retention days to collect engagement. |  | 2026-11-30 | F199 |

Sources: F173–F199

### Datasets and tracking (Events Manager)

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Connect data | Events Manager > Connect data | CRM; Web | Not stated | Selects the type of data source to connect in Events Manager. |  | 2026-12-05 | F200–F202 |
| Web events | Events Manager > Overview > Connect your data | Google Tag Manager; Shopify; WooCommerce | Not stated | Lets you choose a partner to connect your website data when no dataset exists. |  | 2026-11-30 | F203 |
| Conversions API | Conversions API | Conversions API with Meta; Set up direct integration; Set up through a partner integration | Not stated | Chooses how to set up a server-side Conversions API connection alongside the Pixel. | [picture](../assets/ui/12-events-manager-settings-capi-with-meta.png) | 2026-12-01 | F204–F206 |
| Turn on automatic advanced matching | Website settings | — | Not stated | Matches hashed customer information such as email or phone number to Meta accounts to attribute more conversions and support remarketing. |  | 2026-12-01 | F204, F207 |
| Cookie usage | Website settings | on; off | Not stated | Controls whether website first-party cookie data can be shared with Meta for more relevant ads. |  | 2026-12-01 | F204, F207 |
| Automatically include more detailed page and product info | Meta Pixel settings | — | Not stated | Lets AI identify and send extra page details, reviews and pricing with Pixel data. | [picture](../assets/ui/11-events-manager-settings-pixel-toggles.png) | 2026-12-01 | F204, F208 |
| Measure conversions on customer devices | Events Manager > Data sources > pixel > Settings > Meta pixel settings | — | On (eligible pixels) | Lets Meta measure conversions from your ads on the customer's device instead of exclusively on Meta servers. | [picture](../assets/ui/11-events-manager-settings-pixel-toggles.png) | 2026-12-01 | F204, F208–F210 |
| Inventory information updates | Inventory information updates | — | Not stated | Limits the pixel to updating only certain catalogue attributes so it does not overwrite scheduled feeds. |  | 2026-11-30 | F211 |
| Connect a dataset to a catalogue | Manage status > Connect Catalog | — | Not stated | Turns a dataset's connection to a business catalog on or off. |  | 2026-12-05 | F212, F213 |
| Auto tracking | Other Settings | — | Not stated | Selects ad accounts for automatic tracking. |  | 2026-12-01 | F214 |
| Track events automatically without code | Other Settings | — | Not stated | Tracks events automatically without requiring code. |  | 2026-12-01 | F214 |
| Extend attribution uploads | Other Settings | — | Not stated | Enables 90-day impression attribution for offline events and turns off automatically after 90 days of inactivity. |  | 2026-12-01 | F214 |
| Allow historical conversion uploads | Other Settings | — | Not stated | Allows uploading offline store conversion events with a 7 to 90 day upload window. |  | 2026-12-01 | F214 |
| In-store transactions | Other Settings | — | Not stated | Manages matchable rates for in-store transactions. |  | 2026-12-01 | F214 |
| Traffic permissions - Websites | Other Settings | allow list; block list | Not stated | Sets an allow list or block list of website domains. |  | 2026-12-01 | F214 |
| Core setup | Events Manager > Datasets > select dataset > Settings > Data restrictions > Core setup | Turn on; Turn off | Not stated | Turns core setup data restrictions on or off for a dataset, unless Meta turned it on. |  | 2026-12-01 | F215–F217 |
| Manage event blocking | Events Manager > Datasets > Settings > Data controls | — | Not stated | Lets you review and track event statuses. A Review button opens it. |  | 2026-12-09 | F217, F218 |
| Manage parameter blocking | Data controls > Manage parameter blocking | — | Not stated | Lets you review parameters blocked for possibly breaching business tools terms and request unblock. | [picture](../assets/ui/11-events-manager-settings-pixel-toggles.png) | 2026-12-01 | F217 |
| Manage data source categories | Events Manager > Datasets > select dataset name and ID > Settings > Manage data source categories | — | Not stated | Lets you edit self-assigned data source categories or request a review of Meta-assigned categories. |  | 2026-12-01 | F204, F219 |
| Automatic events | Events Manager > Datasets > dataset > Settings > Event setup | — | Not stated | Allows AI to identify, add and manage standard events such as purchases or leads on your website without code. |  | 2026-12-01 | F204, F220, F221 |
| Value set | Events Manager | — | Not stated | Enables a group of at least four distinct purchase value ranges required for Maximise value of conversions. |  | 2026-11-30 | F222 |
| Maximise value of conversions | Events Manager > SKAdNetwork configuration | — | Not stated | Enables value optimisation for iOS 14.5+ SKAdNetwork events using at least four event slots. |  | 2026-12-05 | F223–F231 |
| SKAdNetwork event configuration | Events Manager > SKAdNetwork event configuration | — | Not stated | Adds the app optimisation event in Events Manager so it can be selected in Ads Manager. |  | 2026-11-30 | F232 |
| Status tabs | Events Manager > Data sources > select data source > Diagnostics | Active; Previously detected; Ignored | Not stated | Filters dataset diagnostics issues by whether they are currently active, previously detected, or ignored. |  | 2026-11-30 | F233, F234 |
| Activity type | Events Manager > pixel > History | — | Not stated | Filters past changes to the dataset by the type of activity. |  | 2026-12-01 | F235, F236 |
| Changed by | Events Manager > pixel > History | — | Not stated | Filters past changes to the dataset by who made the change. |  | 2026-12-01 | F235, F236 |
| Filter | Not stated | — | Not stated | Selects which activity types and details appear in the Test events tab. |  | 2026-12-05 | F237 |
| Website URL | Events Manager > Data sources > Test events | — | Not stated | Opens the entered website URL in a new window or tab to test setup events. |  | 2026-12-05 | F238–F240 |
| CRM channel | Test events | — | Not stated | Selects the CRM channel, connected Facebook Page, and instant form to generate a verification lead and test CRM events. |  | 2026-11-30 | F241 |
| Event filter and search | Events table | — | Not stated | Filters and searches events in the events table. |  | 2026-12-01 | F242 |
| Custom conversion: name | Create a custom conversion | — | Not stated | Sets the name of the custom conversion, up to 50 characters. |  | 2026-12-01 | F243 |
| Custom conversion: description | Create a custom conversion | — | Not stated | Sets an optional description for the custom conversion, up to 100 characters. |  | 2026-12-01 | F243 |
| Custom conversion: data source | Create a custom conversion | — | Not stated | Selects the data source for the custom conversion. |  | 2026-12-01 | F243 |
| Custom conversion: action source | Create a custom conversion | Website | Not stated | Selects where the conversion action takes place. |  | 2026-12-01 | F243 |
| Custom conversion: event | Create a custom conversion | All URL traffic | Not stated | Selects all URL traffic or a specific event for the custom conversion. |  | 2026-12-01 | F243 |
| Custom conversion: rules | Create a custom conversion | URL; contains | Not stated | Sets rule type, filter, and keyword conditions that traffic must meet to count as the custom conversion. |  | 2026-12-01 | F243 |
| Custom conversion: standard event category | Create a custom conversion | — | Not stated | Lets you use a Meta selected category or choose your own standard event for optimization. |  | 2026-12-01 | F243, F244 |
| Custom conversion: conversion value | Create a custom conversion | — | Not stated | Sets an optional value for the custom conversion. |  | 2026-12-01 | F243 |
| Custom conversion: share | Events Manager > Custom conversions | — | Not stated | Shares a selected custom conversion with a partner or ad account, with permissions that can be changed or removed later. |  | 2026-12-01 | F245, F246 |

Sources: F200–F246

### Brand safety and suitability

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Inventory filters | Controls > Ad account settings > Inventory filters | Expanded; Moderate; Limited | Expanded | Controls brand presence across Feed ads, in-content ads, and Audience Network ads by choosing which content categories are included or excluded. |  | 2026-12-09 | F247–F260 |
| Content-type exclusions | Controls > Content-type exclusions | — | Not stated | Excludes specific content types from ad delivery at the account level. |  | 2026-12-05 | F247, F261, F262 |
| Topic exclusions | Controls > Ad account settings > Topic exclusions | — | Not stated | Excludes selected topics from existing and future campaigns in the selected ad account. |  | 2026-12-05 | F247, F263–F267 |
| Publisher block lists | Controls > Publisher block lists | Select ad accounts; Don't apply to ad accounts now | Not stated | Applies or removes publisher block lists across all or selected ad accounts to stop ads from appearing on blocked URLs and apps. Applying a list to every ad account in the business portfolio needs full control. |  | 2026-12-05 | F247, F268–F283 |
| Share publisher block list | Settings > Brand safety and suitability > Publisher block lists | Assign people; Assign partners; Apply; Manage publisher block list | Not stated | Shares a publisher block list with a person or business portfolio and sets Apply or Manage permissions. |  | 2026-12-05 | F284–F288 |
| Non-partner publisher exclusion | Brand safety and suitability controls | — | Not stated | Stops ads from appearing in non-partner publisher videos. |  | 2026-12-05 | F289, F290 |
| All Pages and profiles | Brand Safety and Suitability Centre > Partner-publisher lists | verified; unverified | Not stated | Filters publishers on Facebook and Instagram placements by verified or unverified Pages. |  | 2026-12-05 | F291, F292 |
| All followers | Brand Safety and Suitability Centre > Partner-publisher lists | — | Not stated | Filters publishers on Facebook placements by follower count. |  | 2026-12-05 | F291, F293 |
| Placement type | Brand Safety and Suitability Centre > Partner-publisher lists | — | Not stated | Selects a placement type to view its publisher list. |  | 2026-12-05 | F291, F294 |
| Ad account | Brand Safety and Suitability Centre > Delivery reports | — | Not stated | Selects which ad account's delivery report data to view. |  | 2026-12-05 | F295, F296 |
| Calendar | Brand Safety and Suitability Centre > Delivery reports | — | Not stated | Changes the date range for delivery reports. |  | 2026-12-05 | F296, F297 |
| All publishers | Brand Safety and Suitability Centre > Delivery reports | partner-publishers; non-partner-publishers | Not stated | Narrows the delivery report list to partner-publishers or non-partner-publishers. |  | 2026-12-05 | F296, F298 |
| Content-level breakdown | Brand Safety and Suitability Centre > Delivery reports | — | Not stated | Shows a content-level breakdown for Ads on Facebook Reels and in-stream reels. |  | 2026-12-05 | F296, F299 |

Sources: F247–F299

### Tests and experiments

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Create test | Experiments > Create test | A/B testing; Brand and Conversion Lift | Not stated | Chooses between comparing ad versions in an A/B test or measuring incremental impact with a lift test. | [picture](../assets/ui/21-experiments-create-test-types.png) | 2026-12-01 | F300–F303 |
| A/B test: variable | Ads Manager main table > A/B test | Custom | Not stated | Selects the variable to compare in an A/B test; Custom duplicates the campaign or ad set so any variable can be edited. |  | 2026-11-30 | F304, F305 |
| Test duration | Not stated | — | Not stated | Sets how long a test runs, from 1 to 30 days. |  | 2026-11-30 | F306, F307 |
| Advantage+ campaign budget test | Experiments > budget optimisation test | — | Not stated | Compares a campaign with and without Advantage+ campaign budget on cost per result by splitting the budget evenly across two copies. |  | 2026-11-30 | F308 |
| Brand lift: country or region | Brand Lift | — | Not stated | Sets the recommended survey language and the minimum budget for a Brand Lift test. |  | 2026-12-05 | F309–F311 |
| Type filter | Experiments > View results | — | Not stated | Filters completed tests by test type. |  | 2026-12-01 | F303 |

Sources: F300–F311

### Ads Manager table and toolbar

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Saved-view tabs | Ads Manager > Campaigns table, above the filter bar | All ads; Actions; Had delivery; Active ads; Suggested views; My views; Shared views | Not stated | Switches between saved table views above the level tabs. |  | 2026-12-09 | F312–F315 |
| Filter bar | Ads Manager > above the Campaigns, Ad sets and Ads tabs | — | Not stated | Searches and filters campaigns, ad sets and ads in plain language or with drop-downs. The three most recently used settings are saved automatically. |  | 2026-12-09 | F312, F316–F323 |
| Date-range picker | Date-range picker | Today; Yesterday; Today and yesterday; Last 7 days; Last 14 days; Last 28 days; Last 30 days; This week; Last week; This month; Last month; Maximum; Custom | Not stated | Sets the date range for shown results using presets or a two-month calendar. |  | 2026-12-05 | F324–F326 |
| Compare | Date-range picker | — | Not stated | Enables comparing results against another preset or custom date range. |  | 2026-11-30 | F324 |
| Grouping | Ads Manager > table toolbar > Grouping | None; Objective; Bid strategy; Delivery; Ad settings; Budget and bidding; Business goals | Not stated | Shows table rows by the group you choose. |  | 2026-12-09 | F325, F327, F328 |
| Reports | Ads Manager > table toolbar > Reports | Create new report; View ad creative performance; Try report templates | Not stated | Opens Ads Reporting: a new report, ad creative performance or a template. |  | 2026-12-09 | F325, F327, F329 |
| Export | Ads Manager > table toolbar > Export | Create custom report; Export as .csv; Export as .xlsx; Customize export; Schedule export; Share table link | Not stated | Opens export options and lets you start a new custom report in Ads Reporting. |  | 2026-12-09 | F325, F327, F330, F331 |
| Changed by filter | Not stated | — | Not stated | Filters change history entries by the user who made the changes. |  | 2026-12-05 | F332 |
| Insights panel tabs | Ads Manager > View charts | Performance; Budget; Actions | Not stated | Switches between performance, budget, and actions views in the insights side pane. |  | 2026-12-05 | F333, F334 |
| Date range (insights panel) | Ads Manager > View charts | — | Not stated | Sets the date range for the charts and performance overview in the insights panel. |  | 2026-11-30 | F333 |
| Platform chart drop-down | Not stated | — | Not stated | Shows where the ad appears on mobile and desktop devices. |  | 2026-12-05 | F335 |
| Customise metrics | Performance chart | — | Not stated | Changes the metrics shown in the Performance chart. |  | 2026-12-05 | F336 |
| View chart | Ads Manager > Breakdown > View breakdown charts | Platform | Not stated | Displays your delivery data as a bar chart when Platform is selected. |  | 2026-12-05 | F337–F339 |
| Auto-apply | Account overview | — | Not stated | A banner on Account overview offers to set it up. The sources do not describe what it applies. |  | 2026-12-01 | F340 |

Sources: F312–F340

### Columns, breakdowns and reports

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Column presets | Columns | Performance; Delivery; Performance and clicks; Digital circular; App promotion; Traffic; Engagement; Video engagement; App engagement; Carousel engagement; Messaging engagement; Facebook group; Messaging conversions; Sales; Setup; Offline conversions; Conversion process; Qualified leads; Cost per qualified lead; Qualified lead rate | Not stated | Chooses which group of columns is shown in the Ads Manager table. | [picture](../assets/ui/03-ads-manager-column-presets.png) | 2026-12-05 | F341–F359 |
| Columns menu | Ads Manager > table toolbar > Columns | Performance; Setup; Engagement; Performance and clicks; Delivery; Video engagement; Discover more column presets; View your column presets; Compare attribution settings; Conditional formatting; Customize columns | Not stated | Lets you choose column presets, customise columns, compare attribution settings, apply conditional formatting, or reset column width. | [picture](../assets/ui/02-ads-manager-columns-menu.png) | 2026-12-09 | F325, F351, F360, F361 |
| Customise columns | Ads Manager > Columns > Customise columns | Key metrics; Supporting metrics; Ad settings; Advanced; Custom; Optimisation events; Profit; Creative diversity; Last significant edit; Attribution setting; ROAS; Standard events; Quality ranking; Engagement rate ranking; Conversion rate ranking | Not stated | Lets you search, pick, and reorder which metric and setting columns appear in the reporting table. | [picture](../assets/ui/71-reporting-customize-columns-dialog.png) | 2026-12-05 | F347–F349, F353, F354, F362–F378 |
| Show all metrics / Hide metrics with no data | Ads Manager > Columns > Customise columns | Show all metrics; Hide metrics with no data | Not stated | Toggles whether metrics with no data are shown or hidden in each tab. |  | 2026-11-30 | F372 |
| Create custom metric | Custom tab | — | Not stated | Creates a custom metric using formulas over existing metrics. |  | 2026-11-30 | F379 |
| Compare attribution settings | Ads Manager > Columns > Compare attribution settings | 1-day click; 7-day click; 28-day click; 1-day view; 1-day engagement; View from SKAdNetwork; Click from SKAdNetwork; Incremental attribution; Custom attribution; Apple SKAdNetwork | Not stated | Shows results side by side across different attribution windows and models. | [picture](../assets/ui/04-ads-manager-compare-attribution-dialog.png) | 2026-12-05 | F349, F367, F380–F389 |
| Choose conversion count | Ads Manager > Columns > Compare attribution settings | All conversions | Not stated | Sets how conversions are counted in the attribution comparison report. |  | 2026-12-01 | F388 |
| Conditional formatting | Ads Manager > Columns > Conditional formatting | — | Not stated | Applies rules you create to customise a report. | [picture](../assets/ui/02-ads-manager-columns-menu.png) | 2026-12-09 | F349, F361, F390 |
| Breakdown menu | Ads Manager > Breakdown | Day; Age; Placement; Country; Platform; Time; Demographics; Geography; Delivery; Action; Creative; Attribution; Value rules; By time; By delivery; By action; None; Attribution settings; Conversion count; Region; gender; age and gender; impression device; platform and device; Placement and device; DMA | Not stated | Splits table rows by specific dimensions such as time, demographics, delivery, action, attribution, or value rules. | [picture](../assets/ui/72-reporting-breakdown-menu-categories.png) | 2026-12-09 | F5, F31, F325, F338, F391–F409 |
| Breakdown: Time | Breakdown > Time | None; Day; Week; 2 weeks; Month | Not stated | Breaks down results by time period. | [picture](../assets/ui/72-reporting-breakdown-menu-categories.png) | 2026-11-30 | F410 |
| Breakdown: Demographics | Breakdown > Demographics | None; Age; Gender; Age and gender; Audience segments | Not stated | Breaks down results by demographic group or audience segment. | [picture](../assets/ui/72-reporting-breakdown-menu-categories.png) | 2026-11-30 | F410 |
| Breakdown: Geography | Breakdown > Geography | None; Country; Country and audience segments; Region; Business locations; Comscore Markets | Not stated | Breaks down results by geographic area; Region shows estimated data by state or province where people live or were located when they saw the ad. | [picture](../assets/ui/01-ads-manager-breakdown-geography-region.png) | 2026-12-01 | F410, F411 |
| Breakdown: Delivery | Breakdown > Delivery | None; Placement; Platform; Reels trending topic; Time of day (ad account time zone); Media type; Impression device; Time of day | Not stated | Breaks down results by delivery dimension. | [picture](../assets/ui/72c-reporting-breakdown-delivery-submenu.png) | 2026-12-01 | F339, F412–F414 |
| Breakdown: Action | Breakdown > Action | None; Messaging purchase source; Messaging outcome destination; Prompts and responses; Conversion device; Carousel card; Destination; Post reaction type; Brand; Category; Video sound; Video view type | Not stated | Breaks down results by action dimension. | [picture](../assets/ui/72b-reporting-breakdown-action-submenu.png) | 2026-12-01 | F339, F412, F415 |
| Breakdown: Dynamic creative element | Breakdown > Dynamic creative element | Image/video/slideshow; Text; Headline; Description; Call to action; Website URL | Not stated | Shows full delivered-ad insights by dynamic creative asset in Ads Manager. | [picture](../assets/ui/72d-reporting-breakdown-dynamic-creative-element-submenu.png) | 2026-12-01 | F339, F416 |
| Breakdown: Creative | Breakdown > Creative | None; Flexible format; Related media | Not stated | Splits table rows by flexible format or related media. | [picture](../assets/ui/72-reporting-breakdown-menu-categories.png) | 2026-12-09 | F339, F397, F415, F417 |
| Breakdown: Attribution | Breakdown > Attribution | None; Attribution settings; Conversion count | Not stated | Splits table rows by attribution settings or conversion count. | [picture](../assets/ui/72-reporting-breakdown-menu-categories.png) | 2026-12-09 | F339, F397, F415, F417 |
| Breakdown: Popular | Breakdown > Popular | Day; Age; Placement; Country; Platform | Not stated | Quick access to the breakdown categories that other businesses frequently use. | [picture](../assets/ui/72a-reporting-breakdown-menu-top-popular.png) | 2026-12-09 | F339, F397 |
| Breakdown: Time of day | By delivery > Time of day | ad account time zone; viewer's time zone | Not stated | Breaks down hourly delivery results by either the ad account time zone or the viewer's time zone. | [picture](../assets/ui/72c-reporting-breakdown-delivery-submenu.png) | 2026-12-05 | F418 |
| Breakdown: Value rules | Breakdown > Value rules | — | Not stated | Applies to ads and ad sets only. | [picture](../assets/ui/72-reporting-breakdown-menu-categories.png) | 2026-12-01 | F339 |
| Custom breakdown | Ads Reporting > Customize > Breakdowns > Custom breakdowns | — | Not stated | Creates a custom breakdown for a report. |  | 2026-12-09 | F390, F419, F420 |
| Delivery filter | Ads Reporting | — | Hides deleted ad sets and ads | Includes deleted ad sets and ads in the report. |  | 2026-12-05 | F421, F422 |
| Report templates | Ads Reporting | — | Not stated | Lets you choose a report template from the right-hand panel. |  | 2026-12-05 | F423 |
| Schedule email | Ads Reporting > report settings | — | Not stated | Sends the report by email on a schedule to added subscribers. |  | 2026-12-05 | F424, F425 |

Sources: F5, F31, F325, F338, F339, F341–F425

### Automated rules

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Apply rule to | Ads Manager > More > Automated rules > Create a new rule | — | Not stated | Chooses which campaigns, ad sets, or ads the automated rule applies to. |  | 2026-12-05 | F426–F430 |
| Rule action | Ads Manager > More > Create a new rule > Custom rule | Adjust budget; Adjust manual bid; Turn off campaigns; Turn off ad sets | Not stated | Sets what the automated rule does when its conditions are met, such as changing budgets or bids or turning off campaigns. |  | 2026-12-05 | F430–F445 |
| Rule conditions | Automated rules > Conditions | is greater than; is smaller than; is between; is not between; Time: Hours since creation; Cost per website conversion (Meta pixel) | Not stated | Sets the metric, operator, time range, and attribution window that trigger the automated rule. |  | 2026-12-05 | F434, F435, F437, F438, F441, F443, F445–F448 |
| Rule schedule | Automated rules > Schedule | Custom | Not stated | Sets specific days and times for the automated rule to run. |  | 2026-11-30 | F434, F435, F449 |
| Rule notifications | Ads Manager > More > Create a new rule > Custom rule | — | Not stated | Sends notifications when automated rule conditions are met or changes are made. |  | 2026-12-05 | F432, F434, F435, F450, F451 |
| Rule on/off switch | Automated rules > rule table > Status column | — | Not stated | Switches an automated rule on (blue toggle) or off (grey toggle). |  | 2026-12-09 | F452–F454 |

Sources: F426–F454

## Campaign level

### Campaign details

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Campaign name | Campaign name | — | Not stated | Sets the name of the campaign. | [picture](../assets/ui/33-campaign-name-details-buying-type-objective.png) | 2026-12-01 | F455, F456 |
| Campaign objective | Campaign details > Objective | Awareness; Traffic; Engagement; Leads; App promotion; Sales | Not stated | Sets the overall goal of the campaign and determines available optimisation, charge, CTA and ad format options. | [picture](../assets/ui/30-create-objective-dialog.png) | 2026-12-05 | F455, F457–F538 |
| Goal (ticketed event ads) | Campaign > Goal | Awareness; Sell tickets | Not stated | Sets the objective for an in-person ticketed event ad and determines whether an Interested or Get tickets button appears. |  | 2026-12-05 | F539–F541 |
| Buying type | Campaign details > Buying type | Auction; reservation | Auction (Marketing API) | Sets how Meta charges you and optimises delivery. | [picture](../assets/ui/30-create-objective-dialog.png) | 2026-12-18 | F455, F460, F462, F476, F542–F544, F1089, F1090 |
| Collaborative Ads | Campaign editor > top of the editor, above Campaign details | — | Not stated | Runs ads for the products you sell on your retail partner's website or app, with access to conversion data to measure the effectiveness of your ads. | [picture](../assets/ui/30-create-objective-dialog.png) | 2026-12-09 | F455, F462, F545 |
| Use existing campaign | Not stated | — | Not stated | Selects an existing campaign to create a new ad set or ad under. |  | 2026-12-05 | F546, F547 |
| Audience segments | Campaign > Audience segment reporting | Engaged audience; Existing customers | Not stated | Defines engaged audience and existing customers from existing Custom Audiences for additional sales campaign insights. | [picture](../assets/ui/35-campaign-ab-test-audience-segment-reporting.png) | 2026-12-01 | F455, F548, F549 |
| A/B test | Campaign > A/B test | — | Not stated | Compares different versions of ads, such as images, text, audiences or placements, to see which works best. | [picture](../assets/ui/35-campaign-ab-test-audience-segment-reporting.png) | 2026-12-05 | F304, F305, F455, F457, F550–F553 |
| Live video ad | Campaign editor > below Campaign details | — | Not stated | Uses the settings Meta suggests for a live video ad, which adjust your budget and schedule to deliver the ads more efficiently and drive engagement. | [picture](../assets/ui/33-campaign-name-details-buying-type-objective.png) | 2026-12-09 | F455, F554 |
| Store locations | Not stated | — | Not stated | Turns on the Store locations feature under the Awareness objective for Facebook Pages with store locations set up. |  | 2026-11-30 | F555, F556 |
| On/off switch (campaign, ad set, ad) | Campaign table > Off / On column; the switch in the editor's top bar works the same way for ad sets and ads | Off; On | Active (ad sets, Marketing API when no status is given); Paused (ads created with a creative through /ads, Marketing API) | Turns a campaign, ad set, or ad on (blue toggle) or off (grey toggle). |  | 2026-12-09 | F345, F557–F565, F887, F896–F899, F1087, F1088 |

Sources: F304, F305, F345, F455–F565, F887, F896–F899, F1087–F1090

### Special ad categories

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Special Ad Categories | Campaign > Special Ad Categories | Financial products and services; Employment; Housing; Social issues, elections or politics; Online gambling and gaming | Not stated | Declares if ads relate to regulated categories, applying required audience restrictions to help prevent rejections. | [picture](../assets/ui/32-campaign-special-ad-categories-dropdown.png) | 2026-12-18 | F455, F566–F582, F1091 |

Sources: F455, F566–F582, F1091

### Budget, bidding and schedule

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Budget strategy | Campaign > Budget > Budget strategy | Campaign budget; Ad set budget; Advantage+ campaign budget | Campaign budget (Advantage+ leads campaigns) | Chooses whether budget is set at campaign level to optimise across ad sets, or separately per ad set. | [picture](../assets/ui/34-campaign-budget-strategy-section.png) | 2026-12-05 | F455, F583–F593 |
| Advantage+ campaign budget | Campaign > Budget | — | On (leads objective) | Sets a daily or lifetime campaign budget that allocates spend freely across ad sets. |  | 2026-12-05 | F457, F589, F594–F611 |
| Campaign budget | Campaign > Budget and schedule | daily budget; lifetime budget | Not stated | Sets the spending type and amount for the campaign. |  | 2026-12-05 | F612–F620 |
| Ad set budget sharing | Campaign > Budget > Budget strategy > Ad set budget | — | Not stated | Allows Meta to share up to 20% of an ad set's flexible daily budget with other ad sets. | [picture](../assets/ui/34-campaign-budget-strategy-section.png) | 2026-12-01 | F588, F621 |
| Campaign spending limit | Campaign details > Show more settings > Campaign spending limit | — | Not stated | Sets an adjustable overall limit on a campaign's spend; when reached, all ad sets and ads in the campaign stop. | [picture](../assets/ui/33-campaign-name-details-buying-type-objective.png) | 2026-12-05 | F455, F595, F611, F622–F627 |
| Campaign bid strategy | Campaign | Highest volume; Highest value; Cost per result goal; ROAS goal; Bid cap | Lowest cost with bid cap (Marketing API, campaign reference page); Lowest cost without cap (Marketing API, ads CLI page, campaign budget or flex campaigns) | Sets how Meta bids in the auction for an Advantage+ campaign budget campaign. The two Marketing API pages disagree on the creation default, and no page names the Ads Manager default. |  | 2026-12-18 | F590, F591, F603, F628–F632, F1092, F1120 |
| Budget scheduling | Not stated | — | Not stated | Raises the campaign budget during chosen high-demand times of day, days of the week, dates, or promotions. |  | 2026-11-30 | F633 |
| Schedule | Campaign > Budget and schedule | — | Not stated | Sets the start date and run schedule for the campaign. |  | 2026-12-05 | F613, F634–F636 |
| Campaign frequency control | Campaign editor > below Budget | — | Not stated | Sets a frequency if you have a specific number of times you want people to see your ads throughout your campaign. |  | 2026-12-09 | F637 |

Sources: F455, F457, F583–F637, F1092, F1120

### Advantage+ and campaign setup

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Advantage+ | Campaign | On; Off | On (leads objective) | Opts the campaign into Advantage+ campaign budget, Advantage+ audience and Advantage+ placements. Shown when the objective is Sales, app promotion or Leads. Manual campaign features remain available, and the broadest settings are advised when Advantage+ is off. |  | 2026-11-30 | F517, F598, F599, F638–F643 |
| Advantage+ catalogue ads | Campaign > Ads Manager > Campaign | — | On (Sales campaigns with promotions) | Uses a product catalogue for Sales campaigns; when on, Meta selects the conversion location. |  | 2026-11-30 | F504, F505, F530, F533–F535, F644–F647 |
| Product data | Campaign setup | — | On (Sales campaigns when a catalogue exists) | Uses catalogue product data for Sales campaigns when a catalogue exists. The Help Center page for ads showing product media says the same: product data is on by default in Campaign details when you have a catalogue and chose Sales. |  | 2026-12-18 | F455, F648, F1122 |
| Catalogue | Campaign | — | Not stated | Selects your catalogue during Sales campaign setup. |  | 2026-11-30 | F649 |
| Countries (Advantage+ app campaigns) | Campaign > Advantage+ app campaigns | — | Not stated | Sets required country, region, or worldwide targeting for Advantage+ app campaigns. |  | 2026-12-05 | F16, F650–F652 |
| Language (Advantage+ app campaigns) | Campaign > Advantage+ app campaigns | — | Not stated | Sets optional language targeting for Advantage+ app campaigns. |  | 2026-12-05 | F16, F650–F653 |
| Operating system (Advantage+ app campaigns) | Campaign > Advantage+ app campaigns | — | Not stated | Targets ads by operating system in Advantage+ app campaigns. |  | 2026-12-05 | F16, F650–F652 |
| iOS 14+ campaign | Not stated | — | Not stated | Marks an app promotion campaign to target people on iOS 14 or later. |  | 2026-11-30 | F654 |
| Attribution method | Campaign (iOS 14+ app promotion) | Aggregated Event Measurement; SKAdNetwork | Not stated | Chooses the attribution method for iOS 14+ app promotion campaigns. |  | 2026-12-05 | F654–F658 |

Sources: F16, F455, F504, F505, F517, F530, F533–F535, F598, F599, F638–F658, F1122

### Other campaign settings

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Exclude live videos | Campaign > Placements | — | Not stated | Excludes partner live streams or all live videos for that campaign or ad under Moderate or Expanded inventory. |  | 2026-12-05 | F659–F663 |
| Duplicate: number of copies | Not stated | — | Not stated | Sets how many copies to create when duplicating. |  | 2026-12-05 | F664 |

Sources: F659–F664

## Ad set level

### Conversion and performance goal

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Conversion location | Ad set > Conversion | Website; Website and app; Website and shop; Website and calls; Website and in-store; App; Instant forms; Messaging apps; Message destinations; Instagram; Calls; On your ad; Website and instant forms; Messenger; Instant forms and Messenger; WhatsApp; web + app + store | Not stated | Sets where people take the desired action, such as your website, app, instant form, or messaging app. Meta preselects one, and you can change it. | [picture](../assets/ui/40-adset-conversion-section.png) | 2026-12-05 | F369, F457, F464, F472, F504, F505, F508–F511, F513, F519, F523–F525, F528–F538, F644, F665–F683 |
| Performance goal | Ad set > Conversion | Maximise number of conversions; Maximise value of conversions; Maximise number of calls; Maximise number of leads; Maximise number of qualified leads; Conversion Leads; Post engagement; Highest Value; Maximise number of leads through messaging; Purchases through messaging; Conversations; Leads; Purchases; Value; Maximise number of app installs; Maximise number of link clicks; Maximise number of app events; Maximise reach; Maximise 2-second continuous video views; Maximise number of impressions; Maximise engagement with a post; landing page views | Maximise number of calls (call ads) | Sets the specific outcome Meta Ads Manager optimises ad delivery for. Meta preselects one, and you can change it. | [picture](../assets/ui/40-adset-conversion-section.png) | 2026-12-05 | F223, F350, F369, F461, F464, F494, F495, F498, F509, F513, F515, F524, F525, F528, F530, F533–F536, F538, F591, F665, F666, F673, F678, F684–F706 |
| Optimization for Ad Delivery | Ad set > Optimization for Ad Delivery | App Events | Not stated | Optimises app install ads for a chosen standard or custom in-app event. |  | 2026-11-30 | F707–F710 |
| Dataset | Ad set > Conversion > Dataset | — | Not stated | Selects the dataset used for conversion tracking when shown for the chosen conversion location. | [picture](../assets/ui/40-adset-conversion-section.png) | 2026-12-01 | F678, F711 |
| Conversion event | Ad set > Conversion | Add payment info; Add to wishlist; Add to cart; Purchase; Initiate checkout; Start trial; Subscribe; Lead | Purchase (Marketing API, catalogue ads optimising for offsite conversions); Lead (lead ads with a dataset) | Selects the specific conversion event the ad set optimises for. | [picture](../assets/ui/40-adset-conversion-section.png) | 2026-12-01 | F369, F644, F673, F678, F1093, F1094 |
| Conversion value | Ad set | Purchase profit | Not stated | Sets the conversion value used for value optimisation, such as purchase profit. |  | 2026-11-30 | F369 |
| Signal source | Not stated | Meta source | Not stated | Selects the signal source used when optimising for qualified leads. |  | 2026-12-05 | F698, F712 |
| Leads follow-up event | Not stated | Leads with WhatsApp conversations | Not stated | Uses WhatsApp conversation signals to reach people likely to chat after submitting an instant form. |  | 2026-12-05 | F698, F712 |
| Conversion Leads optimisation | Ad set > Optimization and Delivery | — | Not stated | Optimises instant-form lead delivery for CRM stages that occur after lead generation. |  | 2026-11-30 | F713 |
| Message destination | Ad set > Message destination | Instagram; Messenger; WhatsApp | Not stated | Selects one or more messaging apps where people are sent to chat with your business. |  | 2026-12-05 | F503, F509, F511, F714, F715 |
| Page | Ad set > Conversion > Page | — | Not stated | Selects the Facebook Page for the ad set. |  | 2026-11-30 | F665 |
| Engagement type | Ad set > Conversion | Event responses | Not stated | Sets the engagement type for an Interested-button event ad. |  | 2026-12-05 | F497, F716 |
| Product set | Ad set > Promoted products | All products | Not stated | Selects which group of catalogue products to promote in the ad set. All products is the catalogue's default set. |  | 2026-11-30 | F504, F505, F513, F645, F717, F718 |
| Prioritize conversions of products in this set instead of your entire catalog | Ad set | — | Not stated | Turns on promoted products optimisation to prioritise conversions for items in the chosen set. |  | 2026-11-30 | F719 |

Sources: F223, F350, F369, F457, F461, F464, F472, F494, F495, F497, F498, F503–F505, F508–F511, F513, F515, F519, F523–F525, F528–F538, F591, F644, F645, F665–F719, F1093, F1094

### Attribution

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Attribution model | Ad set > Conversion | standard; incremental; custom | Not stated | Chooses whether delivery optimises for standard attribution windows, predicted incremental conversions, or external analytics data. | [picture](../assets/ui/40-adset-conversion-section.png) | 2026-12-05 | F2, F380, F383, F385, F678, F720–F727 |
| Attribution settings | Ad set > Conversion > Show more settings | Click-through; View-through; Engage-through; 1-day click; 7-day click; 1-day view; 1-day engagement; 28-day click | 7-day click, 1-day view and 1-day engagement | Sets the time windows after a click, view, or engagement during which conversions are credited under standard attribution. | [picture](../assets/ui/44b-adset-attribution-settings-conversion-count-delivery-type.png) | 2026-12-09 | F673, F722, F724, F725, F727–F750 |
| Conversion count | Ad set > Conversion > Show more settings | All conversions | Not stated | Controls how conversions are counted for the ad set. | [picture](../assets/ui/44b-adset-attribution-settings-conversion-count-delivery-type.png) | 2026-12-09 | F737, F748 |
| Call attribution | Ad set > Conversion | website; app; offline events | Not stated | Enables optional attribution of website, app or offline events for call ads. |  | 2026-11-30 | F508 |

Sources: F2, F380, F383, F385, F508, F673, F678, F720–F750

### Bidding, billing and delivery

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Bid strategy | Ad set > Performance goal > Show more options | Highest volume; Cost per result goal; ROAS goal; Bid cap | Lowest cost without cap (Marketing API, Advantage+ shopping campaign ad sets with a conversions or value goal) | Sets how Meta bids in the auction, with optional cost, ROAS, or maximum bid controls. | [picture](../assets/ui/43b-adset-bid-strategy-dropdown-list.png) | 2026-12-01 | F590, F591, F628, F690, F751–F755, F1095 |
| Value rules: apply a rule set | Ad set > Conversion > Apply a rule set | — | Not stated | Attaches a saved account value rule set to the ad set. | [picture](../assets/ui/43-adset-bid-strategy-cost-per-result-goal-value-rules.png) | 2026-11-30 | F4 |
| Billing event (what you are charged for) | Not stated | impressions; link clicks; ThruPlay; post engagement; app installs; page likes; offer claims | Not stated | Sets the basis on which Meta charges for the ad. Post engagement, app installs, page likes and offer claims are Marketing API billing_event values. |  | 2026-12-18 | F756–F762, F1096 |
| Delivery type | Ad set > Conversion > Show more settings | Standard; Accelerated | Standard (Marketing API pacing_type value) | Controls whether Meta spreads budget evenly over the schedule or disables pacing for faster spend. | [picture](../assets/ui/44b-adset-attribution-settings-conversion-count-delivery-type.png) | 2026-12-18 | F593, F737, F748, F763–F766, F1097 |
| Frequency control | Not stated | Target frequency; Frequency cap | Target frequency (reservation); Frequency cap (auction) | Sets either an average weekly frequency or a limit on impressions per person over a period. With reservation, a frequency cap starts at two impressions every seven days. |  | 2026-12-05 | F767–F771 |

Sources: F4, F590, F591, F593, F628, F690, F737, F748, F751–F771, F1095–F1097

### Budget and schedule

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad set budget | Ad set > Budget and schedule | daily budget; lifetime budget | Not stated | Sets the daily average or total lifetime amount to spend on the ad set. | [picture](../assets/ui/46-adset-budget-and-schedule.png) | 2026-12-05 | F457, F594, F597, F605, F612, F615, F616, F667, F772–F784 |
| Ad set spend limits | Ad set > Budget & schedule > Ad set spending limits > Edit | Use % value; Use $ value | Not stated | Sets a minimum or maximum spend limit for the ad set. |  | 2026-12-01 | F588, F785–F787 |
| Schedule | Ad set > Budget and schedule | — | Not stated | Sets start and end dates, or specific days and times to run ads when using a lifetime budget. Call ads made from a Facebook Page or Business Suite can't schedule ad hours; create the call ad in Ads Manager to do that. An ad whose ad set has ended can be edited only after you change the end date or duplicate the ad into a new ad set. | [picture](../assets/ui/46-adset-budget-and-schedule.png) | 2026-12-05 | F634, F667, F774, F775, F788–F796 |
| Ad scheduling time zone (Marketing API) | Marketing API > ad set > adset_schedule > timezone_type | User; Advertiser | User | Sets which time zone the ad set's ad schedule uses, with the choices User or Advertiser. |  | 2026-12-18 | F1098 |
| Budget scheduling | Ad set editor > Budget & schedule > Show more settings | — | Not stated | Raises the ad set budget during chosen high-demand times of day, days of the week, dates, or promotions. | [picture](../assets/ui/46b-adset-schedule-more-settings-budget-scheduling.png) | 2026-12-09 | F633, F775, F797 |

Sources: F457, F588, F594, F597, F605, F612, F615, F616, F633, F634, F667, F772–F797, F1098

### Audience

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Saved audience | Ad set > Audience | — | Not stated | Applies settings from a saved audience selected in the search bar as audience controls or as an audience suggestion. | [picture](../assets/ui/46b-adset-schedule-more-settings-budget-scheduling.png) | 2026-12-05 | F798 |
| Advantage+ audience | Ad set > Audience | Switch to original audience options; Switch to Advantage+ audience | Advantage+ on | Uses audience suggestions while allowing ads to reach other audiences when likely to improve performance. |  | 2026-12-05 | F596, F598, F600, F799–F807 |
| Use as a suggestion | Ad set > Audience | — | Not stated | Unticking this checkbox stops Meta from targeting beyond your chosen age, gender, detailed targeting, or custom audience inclusion. |  | 2026-11-30 | F801, F808–F810 |
| Locations | Ad set > Audience > Controls | countries; regions; cities; postal codes; Comscore Markets; congressional districts | From the ad account settings; home, recent (Marketing API location_types) | Targets people who live in, recently spent time in, or often visit selected locations, or sets a city with a radius for local events. | [picture](../assets/ui/47-adset-advantage-audience-controls-locations-age-language.png) | 2026-12-18 | F20, F22, F804, F811–F813, F1099 |
| Minimum age | Ad set > Audience > Controls > Show more controls | — | From the ad account settings (default 18+) | Sets an audience control limiting ad delivery to people at or above the chosen age, except WhatsApp users of unknown age. | [picture](../assets/ui/47-adset-advantage-audience-controls-locations-age-language.png) | 2026-12-18 | F17, F20, F804, F814–F816, F1119 |
| Age | Ad set > Audience > Suggest an audience | — | audience suggestions | Suggests an age group for ad delivery by default unless restricted as an audience control. | [picture](../assets/ui/48-adset-audience-saved-locations-age-custom-detailed-language.png) | 2026-12-05 | F808–F810, F814, F817, F818 |
| Gender | Ad set > Audience > Suggest an audience | — | audience suggestions | Suggests a gender for ad delivery by default unless restricted as an audience control. |  | 2026-12-05 | F808–F810, F814, F817, F818 |
| Languages | Ad set > Audience > Controls > Show more controls | — | Not stated | Restricts ad delivery to people using the chosen languages. | [picture](../assets/ui/47-adset-advantage-audience-controls-locations-age-language.png) | 2026-12-05 | F20, F804, F815, F819 |
| Detailed targeting | Ad set > Audience > Suggest an audience | — | Not stated | Suggests demographics, interests, or behaviours for prospecting unless restricted as an audience control. | [picture](../assets/ui/48-adset-audience-saved-locations-age-custom-detailed-language.png) | 2026-12-01 | F804, F810, F817, F820 |
| Advantage+ detailed targeting | Ad set > Audience | — | Off (supported objectives, Marketing API) | Expands delivery beyond detailed targeting selections; applies only to detailed targeting, not location, age, or gender. A developer page says it is off by default for supported objectives. |  | 2026-12-05 | F821, F822 |
| Include these custom audiences | Ad set > Audience > Suggest an audience > Show settings | — | Not stated | Adds custom audiences as targeting suggestions for retargeting, cross-sell, or upsell. |  | 2026-12-05 | F808, F817, F820, F823 |
| Exclude these custom audiences | Ad set > Audience > Controls > Show more controls | — | Not stated | Excludes selected custom audiences from seeing ads; custom audience exclusions always remain controls. |  | 2026-12-05 | F20, F808, F815, F820 |
| Advantage+ custom audience | Ad set > Audience | — | Enabled (campaigns with supported objectives, Marketing API) | Uses a selected custom audience as a suggestion and lets Meta deliver beyond it when likely to improve performance. |  | 2026-12-05 | F824–F826, F1100 |
| Advantage+ lookalike | Ad set > Audience | — | automatically enabled (new, duplicated and draft ad sets that use some lookalikes) | Lets Meta deliver outside the chosen lookalike percentage when it finds better performance; automatically enabled for new, duplicated, and draft setups using mobile, website, or customer list lookalikes. |  | 2026-11-30 | F827, F828 |
| Further limit the reach of your ads | Ad set > Audience | — | Not stated | Restricts ads to chosen audiences by setting Age, Gender, Detailed targeting, and Custom audience inclusions as audience controls. |  | 2026-12-05 | F808–F810, F829, F830 |
| Reach more people likely to respond to your ads | Not stated | — | Not stated | Allows the system to target beyond the chosen locations in a Locations control. |  | 2026-11-30 | F812 |
| Define a broad audience | Ad set > Audience | — | Not stated | Selects broad audience targeting for travel prospecting at the ad set level. |  | 2026-11-30 | F813 |
| Exclude WhatsApp people of unknown age | Ad set > Audience | — | Not stated | Deselecting this option excludes WhatsApp Status users whose age is unknown, which may substantially reduce WhatsApp delivery. |  | 2026-12-05 | F26, F831, F832 |
| Connection type | Ad set > Connections > Edit | people who responded to the event | Not stated | Adds a connection type, such as people who responded to an event under Events. |  | 2026-12-05 | F833, F834 |
| Install state | Ad set > install state | — | Not stated | Targets people who have already installed the app for re-engagement campaigns. |  | 2026-11-30 | F519 |
| Travel retargeting audience | Ad set > Audience | Use info from your pixel or app to create a retargeting audience | Not stated | Creates a travel retargeting audience from pixel or app visitor activity. |  | 2026-11-30 | F835 |

Sources: F17, F20, F22, F26, F519, F596, F598, F600, F798–F835, F1099, F1100, F1119

### Placements, devices and brand safety

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Placements | Ad set > Placements | Advantage+ placements; Manual Placements; Placement controls | Advantage+ placements | Lets the delivery system allocate budget across all default placements automatically, or lets you manually choose specific placements. For Leads, App promotion and Sales, Meta is rolling out a change that removes placement choices from ad sets, while another help page still describes excluding placements there. In Meta's tools a Sales ad set shows no Advantage+ or Manual choice, while an engagement ad set still does. **Pages disagree**: both are current help pages. The "Choose ad placements" Help Center page says Advantage+ placements is selected by default in the Placements section, and that Leads, App promotion and Sales objectives now default to it as part of a gradual rollout. | [picture](../assets/ui/49-adset-placements-value-rules-account-controls.png) | 2026-12-18 | F30, F406, F457, F485, F486, F510, F596, F598, F600, F836–F854, F1121 |
| Platforms | Ad set > Placements > Show more settings > Platforms | Facebook; Messenger; Instagram; WhatsApp; Threads; Meta Audience Network | Not stated | Unticks platforms to exclude from ad delivery. | [picture](../assets/ui/50-adset-devices-platforms-placements-summary.png) | 2026-12-05 | F30, F485, F659, F845, F855 |
| Devices and operating systems | Ad set > Placements > Show more settings > Devices and operating systems | Mobile; Desktop | Not stated | Unticks devices to exclude from ad delivery; opting out of Mobile or Desktop turns Advantage+ off. | [picture](../assets/ui/50-adset-devices-platforms-placements-summary.png) | 2026-12-01 | F30, F485, F840 |
| Instagram placements | Not stated | Feed; Stories | Not stated | Limits an Instagram ad to Feed or Stories only. |  | 2026-12-05 | F856 |
| Threads feed | Ad set > Placements | — | On | Includes or opts out of the Threads feed placement for new, existing, or duplicated campaigns. |  | 2026-12-05 | F857–F864 |
| Allow limited spend to excluded placements | Ad set > Placements | — | Not stated | Lets Meta spend a total of up to 5% of the budget on excluded placements when that is likely to improve performance. One official page says the 5% applies per excluded placement, but the screen says a total. Manage excluded placements sets this placement by placement. | [picture](../assets/ui/49-adset-placements-value-rules-account-controls.png) | 2026-12-09 | F30, F865, F866 |
| Placement controls | Ad set > Placements > Show more settings > Placement controls | — | Not stated | Unticks individual placements to exclude them from the ad set. |  | 2026-12-05 | F30, F485, F867 |
| Placement value rules | Ad set > Placements | — | Not stated | Adjusts bids by audience, placement, and conversion-location criteria such as age, gender, location, operating system, device platform, audience labels, placements, and conversion locations. | [picture](../assets/ui/49-adset-placements-value-rules-account-controls.png) | 2026-12-01 | F30, F868, F869 |
| Bulk edit placements | Ad set > Edit > Placements > Actions | add a placement; remove a placement; Switch to auto placements | Not stated | Bulk edits placements across multiple selected ad sets that use manual placements. |  | 2026-12-05 | F870, F871 |
| Reach more people across other mobile devices | Not stated | — | On (eligible new ad sets, from API v27.0, only when targeting includes user_device or user_os) | For Sales, allows reaching people on other mobile devices when likely to improve performance; deselect to stop. |  | 2026-11-30 | F872, F1101, F1102 |
| Skippable ads | Ad set editor > Placements > Show more settings | — | Not stated | Not stated | [picture](../assets/ui/50-adset-devices-platforms-placements-summary.png) | 2026-12-09 | F30, F873 |
| Inventory filter | Ad set > Placements > Show more options > Inventory filter | Expanded; Moderate; Limited | Expanded | Sets the inventory filter for Feed, in-content, and Audience Network placements on an individual ad set. | [picture](../assets/ui/51-adset-brand-safety-inventory-filters.png) | 2026-12-09 | F247, F251, F252, F257, F258, F874–F880 |
| Publisher block lists | Ad set > Placements > Show more options > Publisher block lists | — | Not stated | Selects a publisher block list so the ad will not appear on blocked URLs. | [picture](../assets/ui/51b-adset-brand-safety-block-lists-exclusions.png) | 2026-12-05 | F881–F886 |
| Comment moderation (Marketing API) | Marketing API > ad set > brand_safety_config | Default; Ad disabled | Public (everyone can comment, Marketing API value DEFAULT) | Sets who can comment on the ad on Facebook and Instagram, and who can reply on Threads, through the comment moderation filters. |  | 2026-12-18 | F1103 |

Sources: F30, F247, F251, F252, F257, F258, F406, F457, F485, F486, F510, F596, F598, F600, F659, F836–F886, F1101–F1103, F1121

### Other ad set settings

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Use existing ad set | Ad set > ad set drop-down menu | — | Not stated | Reuses an existing ad set when creating a new ad. |  | 2026-12-05 | F888 |
| Dynamic creative | Ad set > Dynamic creative | — | false (Marketing API) | Automatically combines uploaded creative elements into ad variations; turning it off resets placements to Advantage+ placements. | [picture](../assets/ui/44b-adset-attribution-settings-conversion-count-delivery-type.png) | 2026-12-18 | F889–F893, F1104 |
| Inventory set | Ad set > Hotels, Flights or Destination | — | Not stated | Picks or creates a travel inventory set for Advantage+ catalogue ads. |  | 2026-11-30 | F646 |

Sources: F646, F888–F893, F1104

## Ad level

### Name, identity and partnership

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad name | Ad name | — | Not stated | The ad's name; the field has a Create template button beside it. | [picture](../assets/ui/60b-ad-editor-identity-facebook-page-instagram-with-preview.png) | 2026-12-09 | F894, F895 |
| Facebook Page | Ad > Identity | — | Not stated | Chooses the Facebook Page representing the business in the ad; pre-selected if chosen at ad set level. | [picture](../assets/ui/60b-ad-editor-identity-facebook-page-instagram-with-preview.png) | 2026-12-05 | F894, F900–F905 |
| Instagram profile | Ad > Identity | — | Not stated | Chooses the Instagram account that represents the business in the ad. | [picture](../assets/ui/60b-ad-editor-identity-facebook-page-instagram-with-preview.png) | 2026-12-05 | F894, F900, F901, F903, F906 |
| Threads account | Ad > Identity | Use Instagram account; Use Facebook Page | Threads profile (if conditions are met); Instagram profile (if no Threads profile) | Sets which account is used for the Threads profile in the ad. | [picture](../assets/ui/61a-ad-editor-ad-setup-media-setup.png) | 2026-12-05 | F894, F907–F912 |
| Branding | Ad > Identity | — | Not stated | Adds branding to an ad, letting you set text tone for text generation and block specific words. | [picture](../assets/ui/61a-ad-editor-ad-setup-media-setup.png) | 2026-12-05 | F894, F913 |
| Partnership ad | Ad | both; first only; dynamic identity | dynamic identity | Turns the ad into a partnership ad with a partner identity. The options are how the two identities show; dynamic identity shows the option predicted to do best. | [picture](../assets/ui/60b-ad-editor-identity-facebook-page-instagram-with-preview.png) | 2026-12-05 | F532, F894, F914–F916 |
| Select second identity | Ad > Identity | — | Not stated | Adds the partner Page as the second header identity for a partnership ad. |  | 2026-12-05 | F905, F914, F917 |
| Dynamic partnership ads | Not stated | — | Not stated | Shows active partnership ads from other campaigns in a collection with catalogue items, without affecting those campaigns. |  | 2026-12-04 | F918, F919 |

Sources: F532, F894, F895, F900–F919

### Setup and format

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad setup | Ad setup | Create ad; Use existing post; Use Creative Hub mockup | Not stated | Chooses whether to create a new ad, promote an existing post or reel, or use a Creative Hub mockup. | [picture](../assets/ui/61b-ad-editor-ad-setup-dropdown-list.png) | 2026-12-05 | F920–F923 |
| Format | Ad setup | Single image or video; Carousel; Collection; Flexible | Not stated | Sets the ad format; Collection may appear under Ad creative > Format display options. | [picture](../assets/ui/61c-ad-editor-media-setup-format-options.png) | 2026-12-05 | F510, F513, F922, F924–F933 |
| Media setup | Ad setup | Manual upload; Product media; Catalogue | Not stated | Chooses whether the ad's media is your own upload or comes from the catalogue. Some pages call this Creative source. | [picture](../assets/ui/61a-ad-editor-ad-setup-media-setup.png) | 2026-12-01 | F505, F506, F647, F648, F922 |
| Catalogue and product set | Ad creative | — | Not stated | Chooses the catalogue and product set used for the ad. |  | 2026-11-30 | F927 |
| Advantage+ catalogue ads | Ad setup | — | Not stated | Turns on Advantage+ catalogue ads at the ad level. |  | 2026-11-30 | F504, F645 |
| Flexible media | Not stated | — | Not stated | Sends a single image or video to additional placements when this may improve performance (with placement asset customisation), and holds back image ads where key information may be cropped. It may be on by default and can be turned off. |  | 2026-11-30 | F934–F936 |
| Multi-advertiser ads | Ad setup | — | Opted in (boosted posts, Ads Manager help page); Enrolled automatically (ads sent with no enroll_status, Marketing API, from 19 August 2024) | Checkbox controlling whether the ad is included in multi-advertiser ads; boosted posts are opted in by default. | [picture](../assets/ui/61c-ad-editor-media-setup-format-options.png) | 2026-12-05 | F922, F937, F1105 |
| Format display options | Ad creative > Format display options | Collection | Not stated | Lets you select the Collection format when it is hidden in Ad setup. | [picture](../assets/ui/62c-ad-editor-format-display-options-primary-text.png) | 2026-11-30 | F927–F929, F938 |
| Set up creative | Ad > Set up creative | Image ad; Video ad | Not stated | Chooses whether a single image or video ad uses an image or a video. |  | 2026-12-05 | F939 |
| Interactive experiences | Ad editor > Interactive experiences | — | Not stated | Lets you review the information people see when they spend a few seconds or interact with the ad. The card offers Reveal details over time, which displays event details such as event name, time and a reminder button, with an Add event button. | [picture](../assets/ui/66a-ad-editor-interactive-experiences-creative-testing-event.png) | 2026-12-09 | F894, F940 |
| Creative testing | Ad > Creative testing > Set up test | — | Not stated | Compares up to 7 different versions of your creative in a test that helps ensure delivery to new test ads. | [picture](../assets/ui/66a-ad-editor-interactive-experiences-creative-testing-event.png) | 2026-12-09 | F894, F941 |
| Event details | Not stated | — | Not stated | A card in the ad editor. The sources do not describe its controls. | [picture](../assets/ui/66a-ad-editor-interactive-experiences-creative-testing-event.png) | 2026-12-01 | F894 |

Sources: F504–F506, F510, F513, F645, F647, F648, F894, F920–F941, F1105

### Creative, text and media

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Media | Ad > Media | — | Not stated | Changes or uploads ad images or videos. | [picture](../assets/ui/62b-ad-editor-creative-media-placements-groups.png) | 2026-12-05 | F942–F944 |
| Primary text | Ad creative | — | Not stated | Sets up to 5 primary text options and lets you insert dynamic catalogue fields. | [picture](../assets/ui/62c-ad-editor-format-display-options-primary-text.png) | 2026-12-05 | F927, F944–F947 |
| Headline | Ad creative | — | Not stated | Sets up to 5 headline options and supports dynamic catalogue fields or travel template tags. | [picture](../assets/ui/62d-ad-editor-headline-description-text-options.png) | 2026-11-30 | F646, F927, F944–F946 |
| Feed link description | Ad creative | — | Not stated | Sets the link description text and lets you insert dynamic catalogue fields. |  | 2026-11-30 | F927, F946 |
| Creative setup | Ad creative > Creative setup | Branding; Site links; Products; Summaries; Website highlights | Not stated | Configures creative extensions and includes a Source URL field. | [picture](../assets/ui/62a-ad-editor-ad-creative-setup-card-catalog-suggestion.png) | 2026-12-01 | F948 |
| Source URL | Ad creative > Creative setup | — | Not stated | Not stated | [picture](../assets/ui/63a-ad-editor-creative-setup-dialog-extensions-top.png) | 2026-12-01 | F948 |
| Highlight your promotions | Ad > Ad creative > Highlight your promotions | Promo codes; Email sign-up offers | Not stated | Highlights active promo codes or email sign-up offers on eligible ads. | [picture](../assets/ui/63-ad-editor-advantage-creative-enhancements-list.png) | 2026-12-09 | F949–F952 |
| Add an offer | Add promotions to your shop > + Add an offer | Amount off; Sale | Not stated | Creates a new shop offer during Shops ads campaign setup. |  | 2026-11-30 | F953 |
| Add cards | Ad > Add cards | Add image cards; Add video cards | Not stated | Adds image or video cards to a carousel ad. |  | 2026-12-05 | F954 |
| Flexible image aspect ratio (Marketing API) | Marketing API > ad creative > link_data > use_flexible_image_aspect_ratio | — | true | For single image ads with no cropping spec, keeps images between 1.91:1 and 1:1 at full size and crops taller or wider images to the nearest limit. |  | 2026-12-18 | F1111 |
| Carousel end card (Marketing API) | Marketing API > ad creative > link_data > multi_share_end_card | — | true | Shows an end card with the Page icon at the end of a carousel ad; setting it to false removes the card. |  | 2026-12-18 | F1110 |
| Order carousel cards automatically (Marketing API) | Marketing API > ad creative > link_data > multi_share_optimized | — | true | Lets Meta automatically select and order the images and links in a carousel ad. |  | 2026-12-04 | F1109 |
| Order dynamically | Not stated | — | Not stated | Lets delivery choose products for a collection ad in a Facebook and Instagram campaign. |  | 2026-11-30 | F945 |
| Fill carousel cards dynamically from a product set | Ad > Carousel | — | Not stated | Populates carousel cards automatically with items from the chosen product set. |  | 2026-11-30 | F933 |
| Show a slideshow when available | Ad > Carousel cards | — | Not stated | Displays a slideshow in carousel cards when available for catalogue items. |  | 2026-11-30 | F933 |
| Include other products from catalogue | Ad creative | — | Not stated | Allows delivery to show relevant products from outside the chosen set when the set holds under 60% of the catalogue. |  | 2026-11-30 | F645, F717, F955–F957 |
| Allow product video | Ad creative > Product media > Allow product video > Edit | Show video when it's likely to improve your cost per result | On (Advantage+ catalogue ads) | Legacy tick box on older or duplicated ads controlling whether product videos show; removed for new ads. |  | 2026-11-30 | F958, F1106, F1107 |
| Products (ad source) | Ad > Ad experiences > Ad sources > Products | — | On (if an eligible catalogue exists) | Under Ad experiences > Ad sources, adds catalogue products to the ad; you then turn on Add product tags and choose the products. |  | 2026-11-30 | F534 |
| Tag another product | Ad | — | Not stated | Adds or removes product tags on a product-tag ad. |  | 2026-11-30 | F959 |
| Video length | Not stated | Original video; Trimmed; Key moments | Not stated | Controls how long videos are trimmed or shortened by AI to fit placements that do not accept longer videos. |  | 2026-11-30 | F960 |
| Music | Ad > Advantage+ creative enhancements > Add music | — | Not stated | Lets you manually select up to five songs for an image ad. |  | 2026-12-09 | F961, F962 |
| Add a frame | Ad creative > Creative tools > Edit creative > Add a frame | — | Not stated | Uploads a custom 1:1 frame image and sets its opacity, size and position. |  | 2026-11-30 | F963 |
| Text overlay font | Not stated | — | Not stated | Chooses from about twelve font typefaces for text overlays on ad images. |  | 2026-12-05 | F964 |
| Always show (Facebook Feed overlay) | Not stated | — | Not stated | Overrides Advantage+ creative automation and always displays the overlay on Facebook Feed. |  | 2026-11-30 | F965 |
| Image template | Ad creative > Image template | — | Not stated | Applies a custom image template to product media ads. |  | 2026-12-05 | F647, F927, F966 |
| Optimise creative for each person | Ad creative | — | Not stated | Allows minor automatic creative adjustments to dynamic creative variations where likely to improve performance. |  | 2026-11-30 | F967 |
| Asset customisation | Not stated | — | Not stated | Lets you choose the ideal assets for each placement within a single ad. |  | 2026-12-05 | F968, F969 |
| Aspect-ratio view | Not stated | square; vertical; portrait; horizontal | Not stated | Shows every aspect-ratio variation the ad needs for preview, opt in or out, and adjustment before publishing. |  | 2026-11-30 | F970 |
| AR Experience template | Not stated | — | Not stated | Selects the AR Experience template for an Instant Experience ad. |  | 2026-12-05 | F971 |
| Languages | Ad > Languages | Off; On | Not stated | Lets you add your own translations or automatically translate your ad to reach people in more languages. | [picture](../assets/ui/67-ad-editor-tracking-website-app-offline-events.png) | 2026-12-01 | F972, F973 |

Sources: F534, F645–F647, F717, F927, F933, F942–F973, F1106, F1107, F1109–F1111

### Advantage+ creative

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Advantage+ creative enhancements | Advantage+ creative | Add animation; Add details to ad layout; Add dynamic overlays; Add music; Add overlays; Add product browsing; Add product tags; Add standard label; Add video effects; Adjust brightness and contrast; Background generation; Create sticker CTA; Dynamic description; Enhance CTA; Enhance media text; Flex media; Highlight carousel card; Image touch-ups; Profile end card; Relevant comments; Reveal details over time; Show spotlights; Show summaries; Store locations; Text generation; Text improvements; Translate voiceover; Translations; Video subtitles; Video touch-ups; Visual touch-ups | Some are on by default | Optimises ad images, videos and text into versions the audience is more likely to interact with; some may be on by default and any can be turned off. | [picture](../assets/ui/63-ad-editor-advantage-creative-enhancements-list.png) | 2026-12-05 | F647, F974–F990 |
| Essential enhancements | Ad > Advantage+ creative > Essential enhancements | Relevant comments; Enhance CTA; Adjust brightness and contrast | Not stated | A group of three enhancements you can turn on for the ad: Relevant comments, Enhance CTA, and Adjust brightness and contrast. | [picture](../assets/ui/63-ad-editor-advantage-creative-enhancements-list.png) | 2026-12-09 | F962, F976 |
| Description automation (Marketing API) | Marketing API > ad creative > creative_features_spec > description_automation | Opt in; Opt out | Opt-in | Opts the ad in or out of Description Automation. |  | 2026-12-18 | F1113 |
| Relevant comments (Marketing API) | Marketing API > ad creative > creative_features_spec > inline_comment | Opt in; Opt out | Opt-in | Opts the ad in or out of the Relevant comments enhancement. |  | 2026-12-18 | F1112 |
| Advantage+ creative for catalogue | Ad | — | Not stated | Enables or disables Advantage+ creative enhancements for catalogue ads. |  | 2026-11-30 | F933 |
| Advantage+ creative image generation | Advantage+ creative | — | Not stated | Creates full image variations from the original ad, with text overlay and image expansion. | [picture](../assets/ui/62b-ad-editor-creative-media-placements-groups.png) | 2026-12-01 | F976, F991 |
| Advantage+ creative video generation | Ad > Ad creative > Advantage+ creative video generation | — | Not stated | Adds generated videos to diversify your creative; Meta tailors each video to fit different placements. A Get started button opens it. | [picture](../assets/ui/63b-ad-editor-advantage-creative-media-generation-suggestions.png) | 2026-12-09 | F976, F992 |
| Text generation | Advantage+ creative | — | Not stated | Generates headline and primary text variations, optionally using personas, text tone and blocked words. | [picture](../assets/ui/63c-ad-editor-advantage-creative-text-generation.png) | 2026-12-05 | F913, F976, F991, F993, F994 |
| Image touch-ups | Ad > Advantage+ creative > Edit | — | Opt-in (Marketing API) | Fits images automatically to the placements predicted to work best. In the API it is on unless you opt out. |  | 2026-12-04 | F986, F995, F996 |
| Add Dynamic Overlays | Ad > Advantage+ creative > Edit | — | Not stated | Adds catalogue item information to the ad as overlays. |  | 2026-12-04 | F987, F997, F998 |
| Hide price | Not stated | — | Not stated | Hides the price automatically when that is likely to improve performance. |  | 2026-12-04 | F999, F1000 |
| Add catalog items | Advantage+ creative | — | Not stated | Adds a hero image or video for catalogue ads. |  | 2026-12-05 | F988, F1001 |

Sources: F647, F913, F933, F962, F974–F1001, F1112, F1113

### Destination and call to action

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Destination | Ad > Destination | website; app; website and app; phone call; messaging apps; Instagram profile; Facebook Page; Instant Experience; Facebook event | Not stated | Sets where a person goes after tapping the ad's call to action. | [picture](../assets/ui/64b-ad-editor-destination-website-url-display-link.png) | 2026-12-05 | F457, F508, F668, F669, F1002–F1010 |
| Website URL | Ad > Destination > Website URL | — | Not stated | Sets the required destination web page address for the ad. | [picture](../assets/ui/64b-ad-editor-destination-website-url-display-link.png) | 2026-12-01 | F1006 |
| Use a display link | Ad > Destination > Use a display link | — | Not stated | Turns on a custom display link shown on the ad. | [picture](../assets/ui/64b-ad-editor-destination-website-url-display-link.png) | 2026-12-01 | F1006 |
| Personalized destinations | Ad > Destination > Personalized destinations | Optimize website destination; Shop; Product browsing; Browser add-ons | May be switched on by default | Enables personalised destination options for the ad. | [picture](../assets/ui/64b-ad-editor-destination-website-url-display-link.png) | 2026-12-05 | F1006, F1011, F1012 |
| Promotion sourcing | Ad > Destination | automatic; manual | Not stated | Chooses automatic or manual sourcing for active promotions on the ad. |  | 2026-11-30 | F1013 |
| Deep link | Ad > Destination | — | Not stated | Adds a deep link or deferred deep link URL to open a specific screen in an app. |  | 2026-11-30 | F1014, F1015 |
| Browser add-ons | Ad > Destination > Browser add-ons | None; Call | Not stated | Adds a call add-on with a phone number or sets add-ons to None so promotions can apply. |  | 2026-12-05 | F508, F1006, F1013, F1016 |
| Call to action | Ad creative | See details; Learn more; Listen now; Order now; Play game; Request time; See menu; Shop now; Contact us; Send message; Chat now; Call now | See details | Sets the call-to-action button label shown on the ad. | [picture](../assets/ui/65-ad-editor-call-to-action-dropdown-list.png) | 2026-12-09 | F507, F646, F925, F927, F951, F1004, F1016–F1023 |
| Callback requests | Ad | — | Not stated | Lets people choose a preferred date and time for a callback, delivered as a spreadsheet or on Messenger. |  | 2026-12-05 | F508, F1024–F1026 |
| Event to promote | Ad > Event | — | Not stated | Sets the event title or URL to promote. |  | 2026-12-05 | F1027 |

Sources: F457, F507, F508, F646, F668, F669, F925, F927, F951, F1002–F1027

### Lead forms and messages

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Instant form | Ad > Instant form | Create form; select an existing form | Not stated | Creates a new instant form or attaches an existing one to a lead ad. |  | 2026-11-30 | F680 |
| Form type | Ad > Form type | More volume; Higher intent; Rich creative | More volume | Sets whether the instant form prioritises quick submission, adds a review screen or uses rich creative. |  | 2026-12-05 | F680, F1028–F1035 |
| Intro | Ad > Intro | — | Not stated | Adds an optional introduction section to the instant form; mandatory for Rich creative. |  | 2026-12-05 | F680, F1036, F1037 |
| Questions | Ad > Questions > + Add question | Multiple choice; Short answer; Conditional; Appointment request | Not stated | Adds up to 15 custom questions and prefill categories to the instant form. |  | 2026-12-05 | F1037–F1043 |
| Conditional logic | Ad > Questions | — | Not stated | Turns dynamic routing on or off so the next question or landing page changes based on answers. |  | 2026-12-05 | F1038, F1041–F1043 |
| Allow people to select multiple answers | Ad > Questions | — | Not stated | Allows respondents to choose more than one option on a multiple-choice question. |  | 2026-11-30 | F1038 |
| Field names | Ad > Settings > Field names | — | Not stated | Replaces default column names in lead downloads and CRM pulls before publishing. |  | 2026-11-30 | F1044 |
| Custom disclaimer | Not stated | — | Not stated | Adds an optional legal or consent notice with tick-box consents to an instant form. |  | 2026-11-30 | F1045 |
| Privacy policy URL | Ad > Privacy policy | — | Not stated | Adds an optional link to your business privacy policy on the instant form. |  | 2026-12-05 | F1037, F1046–F1048 |
| Ending | Ad > Ending > Message for leads | Go to website; Redeem promo code; View file; Call business; Book time; Chat on WhatsApp | Not stated | Sets the completion screen headline, description, promo code and call-to-action button after form submission. |  | 2026-12-05 | F1037, F1049, F1050 |
| Sharing | Ad > Settings > Sharing | Open; Restricted | Restricted | Controls whether people can share the ad so friends can submit organic leads. |  | 2026-11-30 | F1051 |
| Language | Ad > Settings > Form configuration > Language | — | Not stated | Sets the display language for the instant form's standard text. | [picture](../assets/ui/67-ad-editor-tracking-website-app-offline-events.png) | 2026-11-30 | F1052 |
| Tracking parameters | Ad > Create form > Settings > Tracking parameters | — | Not stated | Attaches hidden parameters to instant-form leads for downloads, CRMs, webhooks and APIs. |  | 2026-11-30 | F1053, F1054 |
| Phone number verification | Ad > Instant form | Not enabled; OTP optional; OTP required | Not stated | Requires a one-off password to verify the respondent's phone number before submission. The three options are Marketing API values (NOT_ENABLED, OTP_OPTIONAL, OTP_REQUIRED); OTP optional is limited to eligible ad accounts. |  | 2026-11-30 | F1042, F1108 |
| Work email validation | Ad > Instant form | — | Not stated | Validates work email addresses entered in an instant form. |  | 2026-11-30 | F1042 |
| Lead nurturing | Not stated | — | Not stated | Enables automatic Messenger, Instagram or WhatsApp follow-up after an instant form is submitted. |  | 2026-11-30 | F1055 |
| Chat with leads from instant form | Ad > Follow up with leads > Chat with leads from instant form | — | Not stated | Lets people who opt in chat on Messenger after submitting an instant form. |  | 2026-12-05 | F513, F1042, F1056 |
| Message template | Ad > Message template | Create new; Use existing; Start conversations; Automated chat; Partner app | Not stated | Sets the greeting, questions, automated chat flow or partner app used when a click opens a chat. |  | 2026-12-05 | F503, F516, F1018, F1057–F1063 |
| Prompts and responses | Ad > Ad creative | — | Not stated | Enables prompts and responses; turning it on agrees to the Meta Ad Creative Generative AI Terms. |  | 2026-12-05 | F537, F1064, F1065 |

Sources: F503, F513, F516, F537, F680, F1018, F1028–F1065, F1108

### Tracking and URL parameters

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Tracking | Ad > Tracking | CRM events; website events; app events | The ad account's selected conversion dataset | Sets up CRM, website and app events datasets for the ad. |  | 2026-12-09 | F894, F930, F1066 |
| Website events | Ad > Tracking | — | Not stated | Tracks website events from the dataset chosen on the ad set page; change the dataset there. A warning shows when the website entered for the ad differs from the one connected to the dataset. | [picture](../assets/ui/67-ad-editor-tracking-website-app-offline-events.png) | 2026-12-09 | F1066, F1067 |
| App events | Ad > Tracking | — | Not stated | Not stated | [picture](../assets/ui/67-ad-editor-tracking-website-app-offline-events.png) | 2026-12-01 | F1067 |
| Offline events | Ad > Tracking | — | Not stated | Lets you edit the offline event sets the ad tracks. | [picture](../assets/ui/67-ad-editor-tracking-website-app-offline-events.png) | 2026-12-09 | F1066, F1067 |
| Product events | Ad > Tracking | — | Not stated | An optional tracking item; the screen shows None for it. | [picture](../assets/ui/67-ad-editor-tracking-website-app-offline-events.png) | 2026-12-09 | F1066, F1067 |
| URL parameters | Ad > Show advanced options | — | Not stated | Builds URL parameters for the ad. The ad's destination section now points here: URL parameters have been moved to Tracking so you can manage them in one place. | [picture](../assets/ui/68a-ad-editor-url-parameters-view-tags-third-party.png) | 2026-12-09 | F646, F1066, F1067 |
| Campaign content | Ad > Build a URL parameter > Campaign content | — | Not stated | Sets a dynamic parameter or value for the campaign content URL parameter. | [picture](../assets/ui/68-ad-editor-build-a-url-parameter-dialog.png) | 2026-12-01 | F1068 |
| Campaign medium | Ad > Build a URL parameter > Campaign medium | — | Not stated | Sets a dynamic parameter or value for the campaign medium URL parameter. | [picture](../assets/ui/68-ad-editor-build-a-url-parameter-dialog.png) | 2026-12-01 | F1068 |
| Campaign source | Ad > Build a URL parameter > Campaign source | — | Not stated | Sets a dynamic parameter or value for the campaign source URL parameter. | [picture](../assets/ui/68-ad-editor-build-a-url-parameter-dialog.png) | 2026-12-01 | F1068 |
| Campaign name | Ad > Build a URL parameter > Campaign name | — | Not stated | Sets a dynamic parameter or value for the campaign name URL parameter. | [picture](../assets/ui/68-ad-editor-build-a-url-parameter-dialog.png) | 2026-12-01 | F1068 |
| Custom parameters | Ad > Build a URL parameter > Custom parameters | — | Not stated | Adds custom name and value URL parameter pairs. |  | 2026-12-01 | F1068 |
| View tags | Ad > Tracking | — | Not stated | Not stated | [picture](../assets/ui/68a-ad-editor-url-parameters-view-tags-third-party.png) | 2026-12-01 | F1067 |
| Third-party reporting | Ad > Tracking | — | Not stated | Tracks conversions from ads in your third-party reporting tool when buyers browse products or check out on Meta. | [picture](../assets/ui/68a-ad-editor-url-parameters-view-tags-third-party.png) | 2026-12-01 | F1067, F1069 |

Sources: F646, F894, F930, F1066–F1069

### Preview and duplicating

| Setting | Where | Options | Default | What it changes | Screen | Checked | Source |
|---|---|---|---|---|---|---|---|
| Ad preview | Ad preview | — | Not stated | Lets you select different placements to preview the ad, view Advantage+ creative enhancements, or share a preview URL. |  | 2026-12-05 | F1070–F1075 |
| Shared preview link: days it stays active | Ad preview > Share | 30; 60 | Not stated | Sets how many days a shared preview URL for an unpublished ad stays active. |  | 2026-12-05 | F1076, F1077 |
| Duplicate: carry reactions, comments and shares | Not stated | — | Not stated | Carries existing reactions, comments and shares over to the new duplicated ads. |  | 2026-12-05 | F1078 |
| Duplicate: deep copy (Marketing API) | Marketing API > campaign and ad set copies > deep_copy | — | false | Sets whether the copy is a deep copy. The reference lists it for campaign and ad set copies only, not for ad copies. |  | 2026-12-18 | F1114, F1118 |
| Duplicate: rename strategy (Marketing API) | Marketing API > copies > rename_options > rename_strategy | Deep rename; Only top level rename; No rename | Only top level rename | Chooses how the copy is renamed, for campaign, ad set and ad copies; the default holds for all three. For ad set copies with no suffix given, a localised "- Copy" is added. |  | 2026-12-18 | F1114, F1116, F1117 |
| Duplicate: status of the copy (Marketing API) | Marketing API > copies > status_option | Active; Paused; Inherited from source | Paused | Sets whether the copy is active, paused or takes the status of the original. The default Paused is listed for campaign, ad set and ad copies; the three options are listed for ad set and ad copies. |  | 2026-12-18 | F1114–F1116 |

Sources: F1070–F1078, F1114–F1118

## Replaced settings

Settings and names that older Meta pages still show. Do not look for them.

| Old setting | Now | What happened | Source |
|---|---|---|---|
| Special ad category "Credit" | Financial products and services | Required for US financial ads from 21 January 2025. The category list in Meta's tools now shows Financial products and services, Employment, Housing, and Social issues, elections or politics, with no Credit; older pages still list Credit. | F576, F581, F582 |
| Choosing a country when you create a lookalike | The ad set's location settings | Meta removed the choice; one page about lookalike sets still lists a country | F190, F1079, F1080 |
| Existing customer budget cap | No such setting in Advantage+ sales; set up the split by hand | Removed | F1081, F1082 |
| Choosing between an Advantage+ shopping campaign and a manual campaign | One Advantage+ setup that works with all ad features | Changed from 29 May 2025 | F529, F1083 |
| New Special ad audiences | Not available | No new ones since 25 August 2022 | F1084, F1085 |
| Increased average frequency (reservation) | Target frequency | Replaced by the newer name | F768 |
| Optimising reservation Awareness campaigns for impressions | Optimise for reach | Impressions is no longer offered | F706 |
| Brand safety inventory levels "full", "standard" and "limited" | Expanded, Moderate and Limited inventory | The control in Meta's tools uses these names, with Expanded as the default. One Help Centre page words them differently. | F258, F1086 |

Sources: F190, F258, F529, F576, F581, F582, F706, F768, F1079–F1086
