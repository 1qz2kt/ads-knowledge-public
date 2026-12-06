# 08 — Leads

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (6 statements that said something was not known corrected from platform pages)

**Where this sits:** This module applies the tracking and bidding basics to businesses that win customers after the click, by form, phone or sales team. It builds on conversion signals and bidding, and feeds measurement and policy work later in the chain.
**Read first:** [02 — Signals](02-signals.md), [03 — Campaign structure](03-campaign-structure.md), [04 — Bidding and budget](04-bidding-budget.md)
**After this you can:**
- Choose lead goals and decide when to move bidding from form fills to qualified or converted leads.
- Set up a lead form asset and get its leads out of Google Ads before they expire.
- Connect an ad click to a later sale using enhanced conversions for leads or a stored GCLID.
- Track phone calls with forwarding numbers and decide what counts as a call conversion.
- Judge lead quality by cost per qualified lead, not cost per lead.

## 1. The idea in plain words

Picture a dental clinic that advertises on Google. Someone searches, clicks the ad, and either fills in a short form or taps a phone number. The clinic now has a lead: a person who raised a hand but has not paid. Nothing has been sold yet. The real money arrives days or weeks later, in the clinic's own booking system, where Google cannot see it.

This gap is the whole story of the module. Google's automated bidding buys more of whatever you tell it counts. If you count every form fill, it gets good at finding people who fill in forms, including people who never book. So the first job is to choose carefully what counts, and the second job is to carry the later outcomes back to Google.

There are several ways to capture the lead itself: a form shown inside the ad, a form on your website, or a phone call routed through a number that Google can recognise. Each has its own setup and its own traps, such as leads that vanish if nobody downloads them, or a number typed slightly differently from the one on the page.

Then comes the return trip. When the clinic's team marks a lead as qualified, or a patient books, that fact has to travel back and be matched to the original click. It can match by a click code saved with the lead, or by the person's email or phone number scrambled so it cannot be read. Either way, timing rules apply, and a sale that closes too late can no longer be sent.

Finally comes judgement. A campaign with fewer leads can still be the better one if more of them turn into customers. A beginner who learns to ask "how much does a qualified lead cost?" rather than "how much does a lead cost?" will avoid the most common and expensive mistake in lead generation. The sections that follow show how to set each piece up and where the platform's own pages disagree or stay silent.

### Key terms used in this module

- [**lead**](14-glossary.md#lead): a person who has shown interest and given a way to contact them, but has not yet paid. The sale is the later event; Google Ads sees the lead but not the sale unless the business sends it back. [M]
- [**lead form asset**](14-glossary.md#lead-form-asset): a form Google shows inside or beside your ad so people can give details without visiting your site. An asset is a reusable piece of ad content attached to campaigns. [M]
- [**conversion goal**](14-glossary.md#conversion-goal): a named group of conversion actions that a campaign can be told to optimize toward; Google sorts actions into standard goals by their category. [M]
- [**qualified lead**](14-glossary.md#qualified-lead): a lead that meets criteria you set, such as a qualifying answer on a form or a "qualified" mark later in your CRM. [M]
- [**lead quality**](14-glossary.md#lead-quality): how likely a lead is to become a customer. [M]
- [**CRM**](14-glossary.md#crm): customer relationship management software, the system where a business records its contacts and their progress; examples are Salesforce and HubSpot. [M]
- [**GCLID**](14-glossary.md#gclid): the Google click identifier, a unique code that auto-tagging appends to your landing page address after an ad click; stored with a lead, it lets you say which click became a customer. [M]
- [**offline conversion**](14-glossary.md#offline-conversion): a result that happens outside your website after an ad click, such as a phone sale, a signed contract or a closed deal. [M]
- [**enhanced conversions for leads**](14-glossary.md#enhanced-conversions-for-leads): a way to connect a website lead to a later sale using the person's email or phone number, hashed with SHA-256 on both sides so Google can compare the scrambled values. [M]
- [**call conversion**](14-glossary.md#call-conversion): a phone call that Google Ads counts as a conversion because it met a rule you set, such as a minimum length or an AI quality judgement. [M]
- [**forwarding number**](14-glossary.md#forwarding-number): a phone number owned by Google that rings through to your real business line, so Google can link the call to the ad. [M]
- [**call reporting**](14-glossary.md#call-reporting): the account setting that makes Google show a forwarding number with your ads and record call details; managed at account level, not per campaign. [M]
- [**Performance Max**](14-glossary.md#performance-max): a campaign type that places ads across Google channels from one set of assets, using automation to choose where they show. [M]

## 2. Mechanics

### 2.1 Lead goals and conversion goals

A [**lead**](14-glossary.md#lead) is a person who has shown interest in what a business sells and has handed over a way to contact them (a name, an email address, a phone number) but has not yet paid. A sale is the later event in which that person pays. For businesses that close deals by phone, in an office or through a sales team, the sale happens outside Google Ads, so Google Ads can see the lead but not the sale unless the business sends it back. Everything in this module is about measuring that first step, and then connecting it to what happens next.

Google Ads learns from **conversions**: actions you tell it to count. Each counted action is defined once as a conversion action (for example "Contact form submitted"). To track several types of action, you create a separate conversion action for each type [M]. Conversion measurement is also what makes automated bid strategies such as Target CPA (a bid strategy that aims for an average cost per conversion you set) and Target ROAS (return on ad spend) possible [M].

Sources: F68, F81

#### Conversion categories: how Google Ads knows what kind of action it is
When you create a conversion action you choose a category. You pick from the top four recommended categories or open "see all" to see every option [M]. The expanded list is: Purchase, Add to cart, Begin checkout, Subscribe, Qualified leads, Converted leads, Submit lead form, Book appointment, Sign up, Request quote, Get directions, Outbound click, Contact, Page view and Other [M]. For lead generation the important ones form a ladder from early to late:

| Category | Plain meaning | Where it sits in a lead funnel [I] |
|---|---|---|
| Submit lead form, Contact, Request quote, Book appointment, Sign up | The person raised their hand | Top: easy to get, quality varies |
| Qualified leads | Your team judged the lead worth pursuing (a [**qualified lead**](14-glossary.md#qualified-lead)) | Middle |
| Converted leads | The lead became a customer | Bottom |

Google Ads suggests a default category as a best guess based on the category the action had before, and since October 15, 2020 suggested categories are applied automatically if you have not updated or accepted them [M]. Review them so each action carries the right category [M]. To review, open the Conversions drop-down in the section menu, then click "Update now" in the notification at the centre of the page [M]. When you update imported lead conversion actions, review Google's default suggestion so the correct lead type is selected [M]. If you update a conversion goal that is an account default goal, the change applies to every campaign that uses the account default goals; otherwise Google lists the affected campaigns [M].

The category matters because it decides which goal a conversion action falls into and, for lead goals, which protections apply. Lead-generation goals such as qualified lead or request quote automatically trigger invalid-traffic protections built for lead generation campaigns [M].

Sources: F100, F101, F183, F184, F394, F395, F29, F30, F34, F85, F95

#### Conversion goals: the groups campaigns optimize toward
A [**conversion goal**](14-glossary.md#conversion-goal) is a named group of conversion actions that a campaign can be told to optimize toward. Google Ads sorts conversion actions into standard goals automatically, according to their conversion category type [M]. Hovering over a goal shows which of its conversion actions are Primary [M].

Each campaign picks its goals in one of two ways [M]:

| Setting | What the campaign uses | Notes |
|---|---|---|
| Account-default goals | Every goal marked account-default on the conversions summary page | New campaigns select all account-default goals automatically |
| Campaign-specific goals | Only the goals you select for that campaign, which can include custom goals | Overrides the account default for that campaign |

Google recommends optimizing all campaigns toward the same set of goals, so that learning carries across campaigns. When several standard goals track different stages of one funnel (say, form submitted and qualified lead), set only one of them as an account-default goal [M].

A **custom goal** lets you hand-pick conversion actions into your own group. A campaign can bid toward only one custom goal and you cannot combine several custom goals in a single campaign. Google describes custom goals as for advanced users and not recommended in most cases [M].

Sources: F1, F2, F3, F4, F5, F6, F7, F11, F12, F13, F14

#### Primary and secondary actions: what feeds bidding and what is only observed
Each conversion action is either Primary or Secondary [M].

- A **primary** action is eligible for bidding and appears in the Conversions column when the campaign optimizes toward its goal.
- A **secondary** action is left out of the Conversions column used for bidding and is tracked only in the All conversions column (reported as "All conv." and "All conv. value"). It is for observation.

A campaign uses a conversion action for bidding only when two conditions are both true: the action is set as Primary, and the campaign uses the goal that contains it [M]. The table shows the four combinations.

| Action is | Campaign optimizes toward its goal? | Used for bidding? | Where it shows |
|---|---|---|---|
| Primary | Yes | Yes | Conversions and All conv. |
| Primary | No | No (may still help predictions) | All conv. only |
| Secondary | n/a | No, except inside a custom goal the campaign uses | All conv. |

One exception: a secondary action inside a custom goal is used for bidding when that custom goal is set in the campaign settings [M]. View-through conversions (conversions after someone saw but did not click an ad) count only in the View-through conversions and All conversions columns, not in Conversions [M]. If several conversion actions track the same events, such as the same calls, include only one in the Conversions column, and you can untick "Include in Conversions" to keep an action out of it [M].

Why this matters: Smart Bidding (Google's automated bidding, which sets each bid at auction time from predicted conversions) learns from whatever lands in the Conversions column. Marking an action wrongly can stop it from optimizing well, so Google calls getting primary versus secondary right critical [M]. After a significant change to the conversion behavior Smart Bidding optimizes toward, allow 1 to 2 conversion cycles for it to adapt [M]. A conversion cycle is the typical time from click to conversion [I].

Common mistake: counting both "form submitted" and "qualified lead" as primary in campaigns that bid toward both. Google's lead-generation guidance says to avoid choosing conversion goals from multiple Lead Journey Mapping stages for bidding optimization [M]. Lead Journey Mapping is the account feature that lines up your lead stages in a funnel; its funnels can be built through data import or manually, and its lead funnel report shows volumes from interactions through leads, qualified leads and converted leads [M].

Sources: F14, F15, F16, F17, F18, F19, F20, F21, F22, F23, F24, F25, F26, F35, F71, F72, F73, F79, F80, F84, F86, F87, F241, F261, F336

#### Reporting columns and what you can see where
The conversion columns available depend on whether you view campaign, ad group, ad or keyword level [M]. Phone calls made after viewing an ad on a tablet or computer count in All conversions [M], and calls placed after manually dialing a number from an ad on those devices count only there [M]. When you segment by device, a cross-device conversion is counted under the device on which the ad click happened [M].

Sources: F9, F75, F83, F361

#### Which lead goal to choose, and when to move down the funnel
For lead generation advertisers who measure offline outcomes, Google says to use qualified or converted lead goals [M]. The reasoning is mechanical: a bid strategy buys more of whatever you count. If you count every form submission, it finds people who submit forms, including people who never become customers. If you count qualified leads, it looks for the pattern of clicks that preceded qualified leads [I].

Google publishes a procedure for moving from an upper-funnel goal (such as form submitted) to a lower-funnel goal (qualified or converted lead) and warns that it may temporarily hurt performance [M]:

1. Make sure the lower-funnel actions are in the categories Purchases, Qualified lead or Converted lead. If one is in the wrong category, recategorize it first and then track it for 2–3 conversion cycles before using it for bidding [M].
2. Mark the lower-funnel actions as Primary [M].
3. Do not yet use the newly primary actions for bid optimization, at campaign or account level [M].
4. Track them for at least 2–3 conversion cycles before using them for optimization [M]. The longer your conversion delay, the longer the ramp-up [M].
5. When you switch, raise the CPA target so it matches the lower-funnel conversions [M].

Worked example [I]: a clinic pays on average $30 per form submission and finds that 1 in 5 submissions is qualified. A qualified lead then costs about $30 × 5 = $150. If the Target CPA stays at $30 while bidding on qualified leads, the system is asked for a five-times-cheaper result than is realistic, and delivery usually drops. A target near $150 reflects the new, rarer event.

For a lead goal to work as a bidding signal, Google's lead-generation page says the conversion action should have at least 15 conversions in the last 30 days at account level, and ideally the conversion should happen within 7 days of the ad interaction [M]. It also lists extra lead verification options (reCAPTCHA, double opt-in, server-side validation) to confirm leads are real [M]. With enhanced conversions for leads or offline imports, upload data regularly, ideally daily [M]. A phone call leads goal for new campaigns needs a Call from Ads conversion action to exist first, and you add "Phone call leads" from the drop-down under "Use these conversion goals to improve Leads" (on existing campaigns, select Phone call leads before saving) [M]. Imported conversions need a conversion window of at most 90 days, set on the conversion action [M].

Sources: F27, F32, F33, F36, F45, F46, F47, F48, F49, F50, F51, F52, F64, F65, F66, F97, F262

### 2.2 Lead form assets

A [**lead form asset**](14-glossary.md#lead-form-asset) is a form that Google shows inside or beside your ad, so the person can give their details without visiting your website. An "asset" in Google Ads is a reusable piece of ad content attached to campaigns (formerly called extensions). The form collects the answers and Google passes them to you as a lead.

#### Where lead forms can run and what they require
- Lead forms can be added to Search and Performance Max campaigns [M]. For Search, the campaign must use responsive search ads (ads whose headlines and descriptions Google mixes automatically); expanded text ads, the older fixed format, are not eligible [M].
- The campaign must use a conversion-focused bidding strategy optimized toward a Google lead form conversion goal, otherwise the form will not serve [M].
- A lead form can be added to an existing campaign only if that campaign's goal is Leads [M].
- Lead forms are available only to eligible advertisers in supported countries and, in some countries, only for non-sensitive verticals; sensitive verticals and sub-verticals are not eligible [M].
- Advertisers above certain spend levels may be eligible for the Display and direct-to-form Search formats, subject to verification [M]. The help page states the thresholds separately; this knowledge base has no figure for them.
- Only one lead form asset can be added at the account level [M].
- Lead forms with qualifying responses work only in Search campaigns [M].

Data-driven attribution (the attribution model that assigns credit across touchpoints using your account's data) can show which ads and keywords drive form submissions and landing page conversions [M]. Google also says to use an Ad Strength of Good or Excellent for asset groups (Ad Strength is Google's rating of ad creative variety; it has four levels: Excellent, Good, Average, Poor) [M].

Sources: F54, F120, F126, F128, F142, F148, F149, F150, F154, F171, F174, F177, F178, F179, F180, F181

#### What the form contains
- A privacy policy URL is required before the form can collect information; the link appears at the end of the form [M].
- The terms of service must be reviewed and accepted before a first lead form can go live [M].
- At least one basic contact question must be selected before you can continue [M].
- The headline is limited to 30 characters, and the call-to-action description is also 30 characters [M]. The longer form description is a separate field; no official page found sets its limit.
- If none of the listed questions fits, you can suggest your own custom question; this can trigger a review that pauses associated campaigns until the updated form is approved [M].
- Conditional answers (later questions whose options change according to a multiple choice answer) are built in the Custom questions section [M].
- Qualifying questions added to an existing form may require creating a new form [M].
- OTP (one-time password) verification is a lead form feature that helps ensure the contact details belong to a real prospect [M].

Common mistake: assuming a long-form description limit from videos or older guides. The platform's help pages list 30 characters for the headline and for the call-to-action description; other numbers appear only in third-party material (see the hypotheses table below).

Sources: F67, F123, F124, F125, F129, F130, F143, F144, F145, F151, F152, F153, F175, F176, F182

#### Creating a lead form step by step
1. Open the campaign settings or the account's Assets drop-down in the section menu [M].
2. During campaign creation, select Assets in the page menu to create a new lead form [M].
3. Complete the headline, description, questions, privacy policy link and any custom or conditional questions.
4. Under Notifications, enter email addresses if you want an email for each lead [M].
5. Optionally set up delivery to your CRM (see 2.3). Only one data integration is supported for each lead form [M].
6. Send test data and confirm your CRM receives it. Saving the form without successfully sending test data produces an error state [M].
7. Submit. A campaign with an attached lead form runs only after the form is approved [M]. Some edits trigger a new policy review [M].

To edit an existing lead form, hover over it on the Assets page and click the pencil icon [M]. The platform's help pages do not say whether form questions can be changed after saving; one video says they cannot (see hypotheses).

A removed lead form cannot be restored. Leads from it can still be downloaded for 30 days after removal, by filtering Status to Removed in Assets [M].

Sources: F102, F107, F108, F131, F132, F133, F147, F155, F172, F173

#### Lead form audiences
A lead form audience is a list of people who submitted your form, which Google Ads maintains for targeting or exclusion. The default membership duration (how long someone stays on the list) is 30 days and the maximum is 540 days. People leave the list when their duration expires unless they submit again, which resets the clock [M]. Google recommends setting the duration close to the length of your sales cycle, so a list covers the period when a person might still buy [M]. Changing the duration after people have joined applies the new duration to all current and future members [M].

Worked example [I]: your average sales cycle is 45 days. With the default 30, someone who submitted on day 0 leaves the list on day 30, 15 days before the typical sale. Setting 45 keeps them in for the full cycle.

How to use it:
1. A campaign with a lead form asset must already exist [M].
2. In Audience manager, select "+ Lead forms segment" under Your data segment [M].
3. Tick the box acknowledging that the data was collected and shared with Google [M].
4. Apply the audience to Search, Shopping, Performance Max or Video campaigns [M].

Excluding people who have already submitted can raise the chance of reaching new customers [M].

Sources: F31, F110, F111, F112, F113, F114, F115, F116, F338

#### Add-on features
- Dealership locator: needs a lead form on a Performance Max or Search campaign, dealership locations linked as location groups or location assets, and a city or state/province field in the form's contact information; the editor shows up to 20 eligible locations, and it can be used only when you create new lead form assets [M].
- Featured actions: a Google-provided banner shown only in the Google Search app to people arriving from a search ad. It is in beta, available to a limited number of advertisers optimizing for communication leads, and on by default for eligible campaigns. Tapping it adds no fees beyond the initial click. A campaign qualifies if it has at least one biddable communication conversion (phone call leads, message leads or submitted lead forms) and the account has not opted out; you can preview it on mobile and switch individual types (Calls, WhatsApp messages, Lead forms) off in Account settings [M]. Without a primary communication conversion goal the section does not appear [M].

Sources: F134, F135, F136, F137, F138, F156, F157, F158, F159, F160, F161, F162, F163, F164, F165

### 2.3 Getting leads out

Leads in Google Ads are stored temporarily. If you do nothing, they disappear, so the first decision is how they leave.

#### Retention: 60 days stored, 30 days downloadable
Google Ads stores lead form leads for 60 days, but the CSV download covers only the last 30 days, so download at least monthly or use a CRM integration [M]. The API can retrieve up to 60 days [M]. One video says only 30 days exist before permanent removal (see hypotheses). Download frequency practice is a practitioner point, noted in the hypotheses block.

Sources: F203, F208, F230, F242, F243

#### The routes compared
| Route | What it is | Speed | Needs |
|---|---|---|---|
| CSV download | Manual export from Google Ads | Manual | Standard or Admin access; from a manager account only if the client account grants ownership [M] |
| Email notification | Email per lead | Immediate | Addresses entered in the form's Notifications section [M] |
| Lead Manager / extensions table | Download or review inside Google Ads | Manual | Same access rules [M] |
| Webhook | Google sends each lead to a URL by HTTP POST right after submission | Near real time | Webhook URL and key from your CRM or provider [M] |
| Google Ads API | Your system pulls leads | Near real time; up to 60 days | Google Cloud project, API enabled, OAuth 2.0 credentials [M] |
| Zapier | A no-code connector that uses the Google Ads API | Near real time | Paid Zapier account [M] |

A webhook is simply a web address that receives the data the moment something happens. Use a webhook or Zapier when follow-up speed matters [M].

Sources: F204, F205, F206, F209, F210, F217, F218, F219, F222, F228, F229, F147

#### Webhook steps
1. Generate a webhook URL and a webhook key (a third-party provider can generate and apply them for you, sometimes for a paid subscription) [M].
2. In the lead form editor open Other data integration options, then Webhook integration (optional), and enter the URL and key [M].
3. Select Send test data and check your CRM receives it correctly before saving [M].
4. Optionally run a small-budget test campaign with the webhook to confirm real leads arrive [M].
5. Deduplicate: the same lead can be delivered more than once, so dedupe on lead_id [M].

Sources: F219, F220, F223, F226, F227, F348

#### API steps
1. Have at least one active lead form [M].
2. Enable the Google Ads API in a Google Cloud project and configure OAuth 2.0 credentials [M]. API access can be managed in the Google Cloud Console, and a developer token and the MCC API Center are no longer needed [M].
3. Pull leads into your CRM; this works for accounts you own or manage and replaces CSV downloads and webhooks [M]. A separate help page says API lead export also involves applying for API Access, which sits oddly beside the statement that no developer token is needed; no platform page found settles the difference [M].

Sources: F109, F208, F209, F210, F211, F212, F213, F244, F355

#### Zapier steps
1. Use a paid Zapier account [M].
2. Create a conversion action with the source "Import from Click" in Google Ads before starting [M].
3. Configure, test and turn on the Zap in Zapier before returning to Google Ads to finish the lead form [M].
4. Save the lead export; new leads go to the linked app in near real time [M].
5. Check the link in Data manager under the Tools menu [M].

Only one Zapier integration is supported per lead form. Your CRM must store the GCLID or the lead's email address for the link to work [M]. Zapier also imports offline conversions (see 2.5): it supports only conversion actions whose source is Import from Click, and if you also upload by CSV the campaigns report total should equal Zapier plus CSV uploads [M]. Third-party exports (LeadsBridge, HubSpot, Salesforce, Adverity, Driftrock) may require paid accounts [M].

Troubleshooting: the lead CSV stays empty until the first lead arrives; if conversions show but no leads, segment by conversion action to find the source [M].

Sources: F206, F207, F231, F232, F233, F234, F235, F236, F245, F246, F248, F327, F356

### 2.4 Enhanced conversions for leads

[**Enhanced conversions for leads**](14-glossary.md#enhanced-conversions-for-leads) is a way to connect a lead on your website to a later sale, using the person's own contact details instead of relying only on a click ID. When the person submits your form, the Google tag reads the email or phone number and scrambles it with a one-way function called hashing (SHA-256), so the real value cannot be read back. Later, when your CRM reports that this person became a customer, you upload the same details, hashed the same way. Google compares the two scrambled values; if they match, it knows which ad click led to the sale [M]. This builds on offline conversion measurement and is not a separate feature you must migrate to [M].

Why it exists: click IDs can be lost (a form on another page, a cookie blocked, a developer who never saved them). Email and phone are things almost every CRM already holds. Google lists benefits as more accurate, durable reporting plus engaged-view and cross-device conversions, and recommends upgrading from plain offline imports [M].

#### Requirements checklist
| Requirement | Detail |
|---|---|
| Auto-tagging on | Must be enabled before setup [M] |
| Customer data terms accepted | By the account or manager account; managers uploading through cross-account tracking must accept too [M]; tick the confirm checkbox and click Agree [M] |
| Google tag or Google Tag Manager | Sitewide, on every page with lead forms; tag gateway upgrade is recommended [M] |
| Conversion linker tag | On every page where visitors may land after an ad click [M] |
| User-provided data collection | Enabled in tag settings, collected automatically or by manual method (CSS selectors or JavaScript) [M] |
| At least one identifier | Email, phone number or address per upload [M] |
| Consent | Follow local cookie-consent rules [M] |
| Upload all conversions for the event | Including those not attributed to Google Ads [M] |
| Conversion source | Import from clicks [M] |

#### Hashing rules
- All personally identifiable information (PII, data that identifies a person) must be hashed with SHA-256 before being sent to Google [M].
- If you hash before the tag sees the data, use hex-encoded SHA-256; data sent through the data layer pre-hashed must be hex-encoded [M]. If the tag receives raw data, it hashes using web-safe Base64 encoded SHA-256 [M].
- For gmail.com and googlemail.com addresses, remove periods before the domain when normalizing, so the two sides hash the same string [M].
- Geographic fields (Country, State, City, Zip Code) are sent in plain text and are not hashed [M].
- With server-side Tag Manager or the Google tag gateway, data is encrypted before Google receives it [M].

Sources: F258, F257, F259, F28, F59, F141, F260, F319, F320, F375, F376, F377

#### Setup through the tag or Google Tag Manager
1. Confirm auto-tagging is on and customer data terms are accepted [M].
2. Place a sitewide Google tag (gtag.js), Google Tag Manager or the tag gateway on every page with lead forms [M]. Only one global site tag is needed per account, and to stop it adding visitors to remarketing lists you add send_page_view set to false to the config command [M]. Turning off first-party conversion linker cookies is not recommended, as measurement gets less accurate [M].
3. Turn on enhanced conversions for leads: tick "Turn on enhanced conversions for leads" in the Enhanced conversions for leads section of Conversions settings. If you skip it, you can turn it on while creating a conversion action [M].
4. With Google Tag Manager, use the Google Ads User-Provided Data Event tag type with variables set to capture user data; Tag Manager can deploy the capture script when all forms use the same field name [M].
5. Verify in Chrome's network panel: a request to google.com/pagead/form-data/ with an em parameter holding hashed data should appear [M].
6. Mark the new action secondary for the first 2–3 weeks, then promote it [M]. When upgrading from an offline import, check whether attribution is External Attribution or a Google Ads attribution method [M].
7. When using the API or server-side Tag Manager, include an order_id or transaction_id for deduplication [M].
8. Check the diagnostics report: Goals icon, Conversions, Summary, Diagnostics tab, then View Diagnostics [M].

Import options can take 24 to 48 hours to appear after linking accounts or marking a key event [M]. Since April 2026, Google Ads accepts user-provided data from website tags, Data Manager and API connections at the same time [M]. Enhanced conversions for leads does not require changing lead forms or storing the GCLID in your CRM [M], although if a tag is used the tag collects GCLIDs automatically and you should still import existing GCLIDs [M]. Without a tag, uploads must include the GCLID [M].

Sources: F250, F251, F252, F254, F255, F256, F262, F263, F268, F269, F270, F272, F273, F274, F275, F276, F277, F278, F279, F280, F281, F282, F283, F289, F290, F291, F292, F293, F294, F296, F297, F302, F313, F314, F358, F365, F366, F88, F106, F239

### 2.5 Offline conversions with GCLID

An [**offline conversion**](14-glossary.md#offline-conversion) is a result that happens outside your website after someone clicked your ad: a phone sale, a signed contract, a closed deal [M]. The [**GCLID**](14-glossary.md#gclid) (Google click identifier) is a unique code that auto-tagging appends to your landing page address when someone clicks an ad. If you store it with the lead, you can later tell Google "the click with this code became a customer". The [**CRM**](14-glossary.md#crm) (customer relationship management system) is the software where your team records leads and their progress: examples are Salesforce and HubSpot.

#### The chain, step by step
1. Auto-tagging is enabled [M].
2. A script on every page of your site captures the GCLID from the address into a cookie or local storage [M]. Google strongly recommends placing it on every page, not only landing pages, immediately before the closing body tag. The sample script stores the GCLID with a 90-day expiry; update its gclidFormFields list with your hidden field IDs [M]. Follow local cookie-consent rules [M].
3. Each form page has a hidden form field that carries the GCLID to your backend, which stores it with the prospect's details [M]. You need to be able to edit all web pages [M].
4. The CRM has fields for the GCLID (or hashed lead details) and the conversion timestamp; value and currency fields are optional [M].
5. When a lead reaches a milestone, you upload the GCLID, the conversion action name and the time of the event [M].

#### Upload file rules
| Field | Rule |
|---|---|
| GCLID | Case sensitive; upload exactly as captured [M]; include in every upload [M] |
| Match keys | gClid and PII required; Session Attributes, IP Address and Braids strongly recommended [M] |
| Identifier | Email recommended: unique and rarely reformatted; collect email and phone together to improve matches [M] |
| Conversion name | Must equal the conversion action name exactly, including capitalization [M] |
| Conversion time | Accurate time the event occurred, in an accepted time zone format to avoid daylight saving errors [M] |
| Value | Do not upload 0-value conversions unless you use adjustments [M] |
| Consent | Populate it; empty may make conversions unattributable [M] |
| Cart data | Needed only for item/price/quantity reporting [M] |
| Size | At most 25,000 rows per file [M] |
| Conversion actions | One unique action per offline event to track [M] |

Common mistake: a typo or wrong capitalization in the conversion name, which causes an error or conversions that are not counted [M].

Sources: F98, F253, F315, F316, F330, F331, F332, F333, F334, F349, F350, F351, F352, F353, F89, F318, F382, F384, F385, F386, F387, F388, F389, F390, F391, F392, F379, F380, F381, F396, F397, F398, F301, F267

#### Timing and windows
- Wait at least 4 hours after creating the conversion action before the first upload [M]. Conversions uploaded in the first 4–6 hours may take 2 days to appear [M]. Conversions within one day of the click may not yet be recorded [M].
- With automated bidding, uploading about once a day works best [M]. Upload an extra day of data each time; Google Ads does not count duplicates [M]. Fresh imports keep automated bidding accurate [M].
- Conversions uploaded more than 90 days after the last click are not imported, so the click-to-conversion cycle must be under 90 days [M]. Depending on the data source, the limit is 14 or 90 days [M]. Data Manager runs from GCS, Amazon S3, HTTP, SFTP and Google Sheets import conversions from 90 days back; BigQuery, Redshift, Snowflake, MySQL and PostgreSQL sources import the last 14 days every run [M].
- First import from Salesforce or HubSpot covers the last 14 days; later runs import changes since the last successful run [M]. For web-to-lead imports, the first import covers 14 days, and later ones go back up to 14 days since the last import, so import at least weekly [M].
- Upload history logs are available for 90 days; raw upload data cannot be downloaded, but error logs are available for 30 days; download links on the import history page are removed 30–60 days after upload [M].
- A new offline setup stays inactive until a data source is connected [M].

Worked example [I]: a click on January 1 gives an upload deadline of April 1 (90 days). A deal that closes on April 10 can no longer be sent. If your sales cycle regularly exceeds 90 days, send an earlier milestone instead.

How to send: Data Manager (recommended), a direct CRM connection such as HubSpot, or the Google Ads API [M]. Data Manager makes both GCLID and user-provided data available as match keys [M]. Scheduled automatic imports require the file in Google Sheets or online over HTTPS or SFTP; Google Ads notifies you if a scheduled import has a problem [M]. Importing GA events needs them marked as key events [M].

Sources: F38, F39, F82, F91, F97, F118, F169, F214, F224, F240, F264, F298, F299, F300, F303, F304, F310, F311, F312, F328, F343, F364, F373, F383, F439, F440

#### Multiple accounts
To upload one file for several accounts, link all accounts to a shared manager (MCC) account, and upload to the manager account [M]. An upload for an unlinked account fails with a not-authorized error [M]. With cross-account conversion measurement, import conversion actions must be created at manager level; use it when all accounts belong to one business [M]. Without it, names must match exactly across accounts [M]. Confirm the upload went to the right account [M].

Sources: F92, F99, F305, F306, F307, F308, F309, F374

#### Conversion value and stage rates
In Google's Salesforce example, imported value equals stage probability multiplied by the latest opportunity amount: 75% × $1,600 = $1,200 [M]. Moving a lead or opportunity back to an earlier stage records no new conversion [M].

Worked funnel (all stage rates are our own illustrative reasoning, not platform figures) [I]: $4,000 spend yields 200 form leads ($20 per lead). If 40% are qualified, that is 80 qualified leads ($50 each). If 25% of qualified leads buy, that is 20 customers ($200 each). A deal worth $2,000 at a 25% close rate from the qualified stage gives that stage a value of $500, the idea behind giving intermediate stages a value when the sales cycle is long. Sending only the final sale would show Smart Bidding 20 conversions per $4,000; also sending qualified leads shows 80 earlier signals.

Sources: F344, F345, F346, F404

### 2.6 Salesforce and CRM integrations

Salesforce is a widely used CRM. Google Ads historically offered a direct Salesforce link, now retired.

#### Status as of December 2026
The legacy Salesforce integration stopped being supported on May 31, 2025; users must migrate to Data manager to keep importing Salesforce data [M]. Another help page still says an upgrade option "will be offered later" with no date; given the May 2025 notice, treat that sentence as outdated [M, I]. You are on the legacy integration if "Salesforce" appears in the import source list when you create a conversion action [M]; its conversion source shows as Website (Salesforce.com) [M].

#### How the legacy integration worked (useful for diagnosing old setups)
- Needs administrative access to Google Ads and to Salesforce, Salesforce API enabled for the linked account, and a dedicated Salesforce login rather than a personal one [M].
- Salesforce needed Lead Status, Opportunity Amount, Probability and StageName fields and a custom GCLID field on both Lead and Opportunity: 255 characters and read-only [M]. In Group or Professional Edition, add required fields to the Lead and Opportunity page layouts [M]. Field history must be tracked for old and new values of any field used in an event condition [M].
- Lead information had to reach Salesforce through web-to-lead or another solution [M].
- Google Ads pulled only Leads and Opportunities holding a GCLID, only for the objects you specified [M].
- You chose which statuses and stages recorded a conversion; a skipped status or stage recorded none. A conversion was recorded each time a picklist value changed and met your event conditions, so a record could be imported more than once [M]. Order statuses to match the real funnel [M].
- Conversion window: pick the 90-day maximum [M]. The default goal for Salesforce or CRM imports is Converted lead [M].
- Permissions: keep at least READ-only on imported events, request the minimum data scope in OAuth, delete the tokens on unlinking [M]. Agency-owned accounts need either advertiser Salesforce credentials or temporary Google Ads access for the one-time authentication [M]. With cross-account tracking, link Salesforce to the manager account [M].
- Data handling: downloaded Salesforce data is deleted within a few days while upload logs are kept; used only to update conversion metrics and not shared with third parties except for legal reasons [M]. A transformation function can hash phone and email [M].
- If SFTP imports show File not found, try a double slash between path and file name [M].

#### Alternatives
Data Manager, a direct HubSpot connection, the Google Ads API, or Zapier (see 2.3) [M]. Regardless of route, the principles from 2.5 apply: a stored GCLID or hashed contact details, an event time, and consistent conversion names.

Sources: F90, F168, F298, F335, F375, F409, F410, F411, F412, F413, F414, F415, F416, F417, F418, F419, F420, F421, F422, F423, F424, F425, F426, F427, F428, F429, F430, F431, F432, F433, F434, F435, F436, F437, F438, F224, F370

### 2.7 Call conversions

Many leads never fill in a form. They pick up the phone. A **[call conversion](14-glossary.md#call-conversion)** is a phone call that Google Ads counts as a conversion, meaning a recorded action the advertiser wants, because the call met a rule you set (a minimum length, or a quality judgement covered in 2.8). To count calls, Google Ads has to know that a given call came from a given ad click. A phone number alone carries no such information, so Google swaps the number for a **[forwarding number](14-glossary.md#forwarding-number)**: a phone number owned by Google that rings through to your real business line, so Google sees the call and can link it to the ad. [M]

Sources: F515, F521, F529

#### The ways calls can be tracked

The platform's help pages say phone call conversions can be tracked in four ways. [M] The pages describe these routes, which I list here as I read them from the individual statements [I]:

| Route | What is counted | What you need |
|---|---|---|
| Calls from ads | Calls placed by tapping the call button on a call ad, or a call asset (the phone number attached to an ad) | At least one call asset or call-only ad that uses a Google forwarding number; call reporting switched on [M] |
| Calls to a number on your website | Calls from someone who clicked your ad, landed on your site and then called the number shown there | The Google tag plus a second snippet on the website (see below) [M] |
| Clicks on a number on a mobile website | Only the click is tracked, not the call that follows | The tag and a JavaScript snippet with an onclick event handler, added by you or your web developer [M] |
| Imported call conversions | Calls whose details you tracked in another system, for example a **[CRM](14-glossary.md#crm)** (customer relationship management software, the system where a business records its contacts and sales) | Call details uploaded to Google Ads, matched to calls Google tracked [M] |

Tracking calls from ads, tracking calls to a website number, and importing call conversions all need Google forwarding numbers. [M] A call that starts as a click on a phone number on a mobile site is the exception: Google counts the tap, not the call, so it cannot tell you whether anyone answered. [M]

Sources: F490, F515, F520, F521, F531, F532, F634

#### Call ads, call assets and call campaigns

A **call ad** shows your business name and phone number and is built for people to call. [M] In a call ad, the "Visit website" link opens the website, while tapping the headline starts a call. [M] A call asset attaches the number to other ad types. Google says to choose call campaigns when your main goal is phone calls, and call campaigns can bid cost per click (CPC, the amount you pay for each click) based on what a call is worth to the business. [M]

To show a phone number in an ad, you add a verification URL. This is a landing page where Google can see the same number as the one in the ad. The number on the page must match the ad. The URL is optional if you provide a Final URL that leads to a page showing the matching number. [M]

Practical settings:

- **Opening hours.** Call ads can be set to show only when the business can take calls, and Google advises ad scheduling (call ads) or scheduling on call assets so calls arrive only when someone can answer. [M] The account time zone may differ from your customers' time zone, so factor that into the schedule. [M]
- **Minimum call duration.** You can set how long a call must last to count as a conversion. [M]
- **Primary action.** Set "Calls from ads" as the primary conversion action for the campaign so call conversions are tracked. [M]
- **Non-standard cost numbers.** In some countries you may use numbers that cost callers differently from local numbers. A disclaimer then appears on the call button warning that extra charges may apply. [M] The help page lists, for example: Brazil 0800, 3003 and 4000 to 4009; Czech Republic 810 to 819 and 830 to 849; France 0810, 0811, 0819, 0820, 0821, 0825, 0826, 0884 and 0890; Jordan 0810, 0850 to 0859 and 0870 to 0879; Liechtenstein 900 22, 900 27, 900 28, 900 79, 901 23, 906 66, 0900, 0901 and 0906. [M]
- **India.** Users can call directly or choose a missed call option: their outgoing call disconnects automatically and an automated call back follows, with a Google number on the caller ID. It needs no setup by the advertiser. [M]
- **Call ads on the Display Network.** Call assets targeting the Display Network do not support Google forwarding numbers or call conversion tracking. [M]
- **Desktop and tablet.** On the Search Network, desktop and tablet call conversions are reported together in the Computer row; tablet cannot be separated, and these conversions cannot be viewed by keyword. [M] Conversions from manually dialed calls on tablets and computers cannot be used for automated bidding. [M] Mobile calls report in the mobile row and count in the Conversions column. [M] Cross-device call conversion data exists only for Search Network campaigns. [M]

Sources: F457, F484–F489, F522, F523, F525, F555–F575, F748, F464

#### How the Google forwarding number behaves

Why a forwarding number? Your own number cannot tell Google which ad led to a call. A Google number can. When the caller dials it, Google connects them to your business phone and records the call details. The call still reaches your phone directly. [M]

What you need to know about it:

- **Switching on.** Turning on call reporting assigns a Google forwarding number that tracks calls as conversions. The number works only after call reporting is turned on in account settings. [M]
- **Look.** It shares your business area code or prefix when possible. [M] If no local number is available, the ad shows a toll-free Google number. [M] On mobile, the ad shows your business number, and the Google number appears in the dialer after the click. [M]
- **Caller ID.** Caller ID still shows the caller's number for calls through forwarding numbers, except some calls in India and Japan, where it shows a Google number. [M] Elsewhere on the pages, caller ID on some calls is said to show a Google number instead; the pages are not precise about which. [M]
- **Caller number tracking.** The caller's phone number is tracked for calls over 15 seconds, except in India. [M]
- **Cost.** You are charged only when the forwarding number shown in the ad is clicked. Manually dialing it is not charged. [M]
- **Do not copy it.** The number belongs to Google and may change or be reassigned. It is not meant to be kept or promoted beyond the ad campaign, or copied outside Google Ads. [M]
- **Saved numbers and time windows.** A user who saves the number can still reach you for 60 days after the first call, and every call inside that window resets it for another 60 days. After a full 60 days with no calls it stops routing calls to the business. [M] The first call must come within about 30 minutes of viewing the ad (up to about 2 hours in certain markets); a first call outside that window is not routed. [M]
- **Phone trees.** Phone systems using "early media" (a recording or menu that plays before the call is answered) are incompatible with Google Ads call tracking and can cause missed calls to be reported. [M]
- **Sponsored map listings.** If a sponsored map listing shows an incorrect number, remove the conflicting ad phone number from the Google Business Profile. [M]
- **Availability.** Forwarding numbers exist only in certain eligible countries; they exist in Japan and India, but importing call conversions is not supported in Japan and only part of calls qualify in India. [M] If not available in your country, call reporting must be disabled to use call assets. [M]

Worked example [I]: a customer clicks your ad at 10:00, saves the forwarding number, and calls first at 10:20. That is inside about 30 minutes, so the call connects and the 60-day clock starts. They call again on day 50: the clock resets and the number works until day 110. If they never call again after day 50, it stops working on day 110.

Sources: F460–F483, F478, F529, F530, F620, F624

#### Website calls: the phone snippet

The setup tracks someone who clicked your Search ad, visited the site and then called the number shown there. Google swaps the number on your page for a forwarding number. It needs two things on the site: the Google tag (global site tag, gtag), and a phone snippet. You or your web developer must be able to add them. [M] Google Tag Manager can do the same job with a tag and a trigger that fires when a user clicks the Search ad and then calls the forwarding number. [M] The forwarding numbers that replace your site's number are free. [M]

Steps and details:

1. Create a conversion action: for phone calls choose the category Phone call lead; for website call conversions choose the event "Someone calls a number shown on my website" and add your phone number. [M]
2. Enter the number exactly as it appears on the site, with the same digits. Leave out the country code if the site has none, because a number entered without its full digits or country code as shown on the page prevents Google Ads from finding it. [M] The `phone_conversion_number` must match the page exactly. [M]
3. Install the tag and snippet. The default JavaScript snippet tracks one number per page; entering a single number in the snippet does not work for several numbers. [M]
4. Set the minimum call length. A call must last longer than the minimum you set to count. [M]
5. Wait: ads can take up to one hour to be enabled for the call conversion action. [M]
6. Verify your domain ownership to avoid an ad disapproval for an unverified phone number. [M] If you use Dynamic Number Insertion (software that swaps numbers on the page) or a third-party call tracker, Google cannot verify the number by scanning source code. [M]

Technical parameters of the snippet: the timeout defaults to 5000 milliseconds, and if no number is fetched in that time none is sent. [M] The `phone_conversion_callback` function receives two arguments: the formatted number and the plain number. [M] The cache option is set to false to stop the retrieved number being cached in a cookie, otherwise it is true. [M] When testing repeatedly, delete the `gwcc` cookie before clicking the ad again. [M]

How long is a website call tied to the click? Website call conversions measure calls for up to 60 days after the initial ad click. [M] Calls to a website number from non-Search ads must be tracked with your own systems. [M]

Counting fails commonly when numbers are mismatched, so treat the exact-match rules above as the first thing to check.

Sources: F490, F501–F514, F524, F528, F532, F538–F542, F495, F496, F658, F743

#### Importing call conversions

Importing call conversions means uploading details about calls that your own system tracked, so Google Ads can attribute them. This needs call details tracked in another system, such as a CRM, then uploaded. [M] You must track the caller's phone number and the call start time. [M] Google matches those details to the calls tracked by your conversion action. [M]

Conditions:

- Calls match only if Google forwarding numbers were enabled for your call assets and call-only ads when the calls were received. [M]
- Only calls from Google click-to-call and call-only ads can be matched; other sources are not counted. [M]
- Manually dialed calls to the number shown in the ad are free and not counted as conversions. [M]
- The call conversion import requires Google forwarding numbers, available in certain countries. [M]

Set-up: choose "Manual import from API or upload", then "Track conversions from calls". [M] The conversion action "Calls via uploads" cannot be used in the Phone call lead category, but can be used in others. [M]

The caller phone number must be in a supported format. One format is a plus sign, the country code and the number (the E.164 standard, for example +16505551234). A US number can also be given as area code and number. For international numbers, the country code can be up to 3 characters and the number up to 14. [M] The call start time can include a time zone using one of the formats listed on the page; entering a time zone ID from the list is recommended to avoid errors at daylight saving changes, and a GMT offset must begin with + or - followed by a 4-digit time difference. [M]

Conversion value: a blank value uses the value set when the conversion action was created. A value can be a currency amount or a relative value from 0 to 10; negative numbers are not accepted. [M]

Common mistake: counting a call twice. If two conversion actions count the same calls, each call counts as 2 conversions, and bidding then aims for 2 per call. Check "Include in Conversions" for the import action and uncheck it on other actions tracking the same calls. [M] Example [I]: 40 real calls tracked by two actions both included in Conversions show as 80 conversions, and the bid strategy treats the account as having twice the true results.

Data handling: imported conversions cannot be removed, so check accuracy before importing. [M] Uploaded files are used only to measure conversions and are not shared with third parties, including other advertisers, except as required by law or a government request. [M] Debugging data (including phone numbers) is visible only to users of the uploading account plus authorized Google employees, and stays 90 days to fix upload and matching errors. [M] A problem with a scheduled upload triggers an alert in the account and an email; a schedule fails to save if the file source cannot be reached (wrong username or password) or the file is badly formatted. [M]

If call import is not possible, a minimum call duration can be set to count a call. [M]

Sources: F527, F534–F537, F543–F553, F582–F585, F634, F635, F548–F550, F660, F661, F682, F749–F753, F755

#### Reading call data in reports

Call reporting columns show call assets, location assets and call-only ads. [M] Phone calls, Phone Impr. and PTR (phone through rate: calls divided by phone impressions) include events from October 11, 2018 onward, and show 0 before that date. [M] Manually dialed calls count for campaigns and ad groups but not for keywords and ads. [M] Website call ads may not appear in reports as call ads. [M] Phone calls are dated when they occur, but call conversions are dated to the ad click. [M]

Worked example: with a 30 second minimum, a 26-second call is reported as a phone call but not as a conversion. [M]

Sources: F576–F581, F638

### 2.8 Call reporting and call quality

#### Call reporting: the account-level switch

**Call reporting** is the account setting that makes Google show a forwarding number with your ads and record call details. It is managed at account level for call assets, location assets and call-only campaigns, not per campaign. [M] When it is on, Google shows a unique forwarding number with your ads, including Performance Max and location-based ads. [M] It must be on for calls from ads to be recorded, [M] and for Business Profile call tracking. [M] It is available only for businesses in eligible countries, and the option may be missing for some countries or account types. [M]

Turning it off:

1. Ads show your direct business number on all call-only ads, call assets and location assets instead of a Google number. [M]
2. Google Ads stops tracking "Calls from ads" as conversions, which can affect Smart Bidding (automated bidding that learns from conversions). [M]
3. The call details report is no longer available. [M]
4. Calls to the Google number are still routed directly to your phone. [M]

You would turn it off to show your own number or use third-party call tracking. [M] For calls that route incorrectly or fail to connect, the help pages suggest turning call reporting off temporarily to check the fix. [M] A change can take up to 24 hours to show in live ads. [M]

Where the calls count: after call reporting is on, new calls count under the default conversion action "Calls from ads", which is automatically included in the Conversions column. [M] Calls from a linked Business Profile (with call history enabled in the listing) that can be attributed to an ad interaction are also reported as "Calls from ads". [M] Calls to a number shown in the Business Profile are tracked only if call history is on there. [M] You need at least one call asset or a location asset with a verified phone number whose country code is on the eligible-countries list. [M]

Related: Phone Analytics reporting is now available in Google Analytics. [M] Enabling Google Signals (a Google Analytics feature for cross-device data) is recommended for consistent conversion data. [M] To see all conversion metrics, open Modify columns and expand the Conversions category. [M]

Sources: F499, F500, F476, F492, F493, F497, F498, F517, F586–F589, F595, F596, F620–F626, F632–F633, F641–F644, F625–F627, F631

#### Call recording and AI qualification

Besides length, Google can judge whether a call was a real lead. When call recording is on, all calls are recorded and evaluated by AI, and only qualified calls count as conversions. [M] That makes this an **[AI-qualified call lead](14-glossary.md#qualified-lead)** measure: a call counts when the content shows a genuine prospect, instead of just when it lasts long enough. Recordings are used to evaluate lead quality, monitor spam and fraud, and improve reporting accuracy. [M]

Rules and limits (as of December 2026):

- Recording is now on by default so that AI can qualify leads. [M]
- It is available only when both dialing and receiving numbers are in the United States or Canada. [M]
- It stays off if you turned it off before, or if your business is identified in healthcare or financial services. Advertisers in sensitive industries are skipped unless they explicitly enable it by accepting the Call Ads Supplemental Terms. [M]
- Only calls to call ads, call assets, or website-visit calls can be recorded; location asset calls cannot be recorded at this time. [M] It needs calls routed through a Google forwarding number, so call reporting must be on. [M]
- Callers hear an automated message at the start saying the call will be recorded for quality purposes. [M]
- If a call cannot be recorded, it counts as a conversion only if it lasts the set duration. [M] When recording is off, AI cannot judge quality and conversions fall back to call duration. [M] If no Google forwarding number is available, conversions are classified from ad interaction data. [M]
- You can turn recording off at any time: Admin, Account settings, Call ads, set Call recording to Off, save. [M]
- Settings location: in the Goals menu, under Summary, open Phone call leads, search for AI-qualified call leads; select Edit, then the Lead qualification drop-down to change the call duration threshold. [M]

What counts as a conversion, then, is either Google's AI analysis of recordings, or a minimum call duration you set. [M]

Filters also remove non-qualified interactions such as robocalls, spam calls and misdials from conversion reporting. [M]

Worked example [I]: 50 calls come in, 5 are misdials or spam, 20 are real enquiries the AI judges qualified, and 25 are other conversations. With recording on, 20 conversions are reported. With recording off and a 30-second minimum, every call lasting 30 seconds or more would count, possibly including spam that stays on the line.

Legal obligations: you must notify your agents, employees and anyone else who may take part in calls that calls may be recorded, [M] and obtain express consent from participants before communications are monitored, recorded and used. [M] By using recording features you agree to the Call Ads Supplemental Terms, which currently apply only to advertisers in the United States. [M] Under those terms you warrant that you are not a HIPAA Covered Entity or Business Associate and must not use the features for any purpose involving Protected Health Information; you must comply with the Telephone Consumer Protection Act and other applicable laws. [M] Google may monitor and record a sample of communications made through the programs, and you must tell participants that. [M]

Sources: F452–F456, F458, F453, F605–F619, F628–F630, F674–F677, F681, F737–F740, F736, F618

#### Lead goals tied to call outcomes

Google Ads replaced the imported-leads goal with two goal types, qualified leads and converted leads. [M] Offline conversion imports can be set up for either; the event name you import must be known, for example Marketing Qualified, Sales Qualified or Closed Won. [M] See 2.10.

Sources: F598, F645, F646

### 2.9 Performance Max for lead generation

A **Performance Max** campaign is a campaign type that places ads across Google channels from one set of assets, using automation to choose where they show. This section covers only what the platform's pages state that affects lead campaigns. No page found gives a lead-generation-specific setup checklist, so the points below are general features that bear on leads.

#### Setup choices

- **Landing page options.** Performance Max can send clicks directly to the Business Profile instead of a website when the advertiser has a verified Google Business Profile. Only campaigns associated with a Business Profile are eligible. [M] The optimized Business Profile landing page automatically pulls location, phone number, hours, photos and reviews; call-to-action buttons may vary by business vertical, location and account configuration. [M]
- **Call numbers.** With call reporting on, Performance Max ads show a unique forwarding number. [M]
- **Assets.** Assets show only when Google predicts they will get better results, such as website clicks. [M] Message assets let people chat with your business from a Search or Performance Max ad. [M] Google recommends choosing account or campaign level when adding an asset. [M] Unwanted auto-generated assets can be turned off with the "Automatically created assets" setting. [M]
- **Vehicle ads (dealers).** Vehicle ads can be turned on in Performance Max or Standard Shopping campaigns after vehicle data sources are uploaded to Merchant Center. [M] A Performance Max campaign with a vehicle feed can show ads on the Display network without separately adding headlines, descriptions or images. [M] Vehicle ads are fully available in Australia, Canada, Japan and the United States, in open beta in France, Germany, Italy, the Netherlands, Spain and the UK, and the program must first be enabled in Merchant Center. [M]

#### Evaluating results

- The Insights page is refreshed daily and recommended for reviewing Performance Max performance. [M]
- Placement reports show where ads served. [M]
- Channel performance reporting is live for Performance Max and Demand Gen and extends to all Shopping and Search campaigns in standard and manager accounts in 2027. [M]
- Performance Max experiments are the way to A/B test features, settings and campaigns. [M]
- Aim for an Excellent Ad Strength rating by adding diverse, high-quality assets. [M]

#### Using lead value

Conversion tracking must be set up before you can calculate the value of your campaigns. [M] For imported conversions, a blank value uses the value set on the conversion action, and a value can be a currency amount or a relative number from 0 to 10; negatives are not accepted. [M] Uploading conversions daily is strongly recommended. [M] Worked example [I]: if a lead is worth 50 and the conversion action's default value is 50, an upload row with no value counts as 50; a row marked 0 to 10 is relative, not currency.

Sources: F446, F447, F586, F647–F649, F650–F656, F657, F659–F661, F663–F665, F685, F686, F600

### 2.10 Lead quality

**[Lead quality](14-glossary.md#lead-quality)** is how likely a lead is to become a customer. A **[qualified lead](14-glossary.md#qualified-lead)** is a lead that meets criteria you set, for example by answering a screening question in a way that signals a fit or by being marked as qualified later in your CRM. Counting every form fill or call equally lets cheap, poor leads dominate; tracking outcomes shows the difference. The platform gives three routes to do this.

#### Route 1: qualified answers on lead forms

When a form has a qualifying question, you select one or more multiple-choice answers to act as the qualifying response. [M] A form submission with a qualifying answer is tagged automatically as a qualified lead. [M] When a qualifying question is in an active campaign, the conversion type "Lead form - Response qualified (Google-hosted)" is added to the Qualified lead goal. [M] Qualifying questions cannot be optional, and optional questions still require an email or phone number for PII (personally identifiable information) measurement. [M] A help page also states that phone number verification by one-time password is currently supported for Search campaigns only. [M]

#### Route 2: importing outcomes from your CRM

When creating a lead import conversion action, choose Qualified lead or Converted lead from the "Goal and action optimization" dropdown. [M] Details of imports are in 2.5 and 2.6.

#### Route 3: call evaluation

AI analysis of recordings (see 2.8) filters out robocalls, spam and misdials, and can count only qualified calls. [M] If recording is off, AI cannot judge quality and counts fall back on duration. [M]

Worked example [I]: spend 1,000 USD, 100 leads: cost per lead 10 USD. If 20 are qualified: cost per qualified lead 50 USD. A second campaign with 60 leads but 24 qualified costs 16.67 USD per lead and 41.67 USD per qualified lead, and is better on quality despite fewer leads.

Other points: app installs and in-app purchases are tracked by setting up app conversions. [M] Only certain call sources can be tracked directly from ads (see 2.7). [M]

Sources: F450, F449, F673–F683, F678, F679, F741, F680

## 3. Practitioner evidence

#### Lead form assets
One practitioner source describes how lead form extensions behave inside Search campaigns.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Law-firm marketing vendor blog (AttorneySync), December 2019 | Lead form extensions run inside Search campaigns, so the campaign's bidding and targeting settings apply | Law firms; Search only; 2019, before the rename to assets | Consistent with the help page that lead forms need a conversion-focused bidding strategy on Search |

Sources: F187, F150

## 4. Field hypotheses (untested)

#### Lead form assets and delivery (video claims to test)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video: Google Ads Lead Form Assets (undated), quoting platform | Form fields cannot be edited after saving; changing fields needs a new asset | Open a saved form with the pencil icon and try changing a question in a test account | Help pages say the pencil opens a saved form but do not say whether questions can change |
| Same video | 25 characters for business name and 200 for the form description | Enter longer text in a draft form and see where the editor stops | Help pages give only 30 for headline and for call-to-action description; no official limit found for these two |
| Same video | Display campaigns need responsive display ads to attach lead forms | Attach a form to a Display campaign with image ads in a test account | Official pages name Search and Performance Max; some other Google pages list Display. Unconfirmed |
| Same video | Lead forms can run on Discovery, Display and Video Action (Video Action Android-only in beta) | Check which campaign types offer the asset in your account | Older format; not matched by current help pages |
| Same video | Requires good policy history, non-sensitive vertical, privacy policy URL, accepted terms | Review account status before creating | Consistent with help pages on privacy, terms and sensitive verticals; "policy history" not found on a page |
| Same video | Campaign-level lead form assets override account-level assets | Add forms at both levels and see which serves | Help pages state one lead form at account level; override rule not found |
| Same video | Lead form assets get less impression share than sitelinks or callouts and suit top-of-funnel offers such as whitepapers | Compare impression share for the asset against sitelinks over the same period | Observed account data from one video; no platform statement |
| Same video | With only the form submission option checked on Search, clicks open only the form | Preview an ad after unticking other actions | Not stated on help pages |
| Video: LIVE Conversion Tracking Tutorial, undated | Website form tracking via Tag Manager thank-you page view trigger; settings of count 1, 90-day click-through, 3-day engaged view, 1-day view-through | Copy settings in a test account and compare to your defaults | Own test; settings not stated on the pages reviewed |
| Video: Lead Form Assets | Leads stay in Google Ads only 30 days before permanent removal unless exported | Check the oldest lead visible in your account | Platform says leads are stored 60 days with only 30 days downloadable; the "30 days" figure fits the download window only |

Sources: F188, F189, F190, F191, F192, F193, F194, F195, F197, F198, F199, F201, F202, F249, F108, F153

#### Call and conversion settings (video claim)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video: LIVE Conversion Tracking Tutorial | A call-from-ads conversion should be primary, count 1 per click, with data-driven attribution | Set up and compare call counts against call logs | Matches the primary/secondary rules; settings not on pages reviewed |
| Same video | Call click-through conversion window can extend to 60 days | Open the call conversion action's window setting | Not found on pages reviewed |
| Same video | Tag Manager website call tracking needs the conversion ID and label and an all-pages trigger | Build in a test container | Not found on pages reviewed |

Sources: F325, F326, F408

#### AI-assistant answers (Google advisor) to test
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google advisor answer, 2026 | Enhanced conversions for leads must be uploaded within 63 days of the click | Upload a test conversion at day 70 [I] | Help pages found state 90 days for GCLID imports; a help page states 63 days for conversions with personally identifiable information for enhanced conversions, and later uploads are not imported [M] ([source](https://support.google.com/google-ads/answer/15081888?hl=en)) |
| Same | GCLID imports within 90 days; later ones rejected | Upload an old click | Matches the help pages |
| Same | If the sales cycle exceeds 63–90 days, import intermediate milestones; value = close rate × average deal value | Compare cohort close rates by stage | Value arithmetic is a method, not a platform rule |
| Same | Website form stores GCLID in a hidden CRM field | Inspect CRM records | Matches the help pages |
| Same | CRM data syncs via native connectors, third-party tools, scheduled SFTP or Data Manager | Check Data Manager | Partly matches |
| Same | Pipeline is set up in data manager settings | Open Data Manager | Not stated word for word |
| Same | Enhanced conversions for leads hash email or phone at submission | Network inspection (see 2.4) | Matches the tag description |
| Same | Conversion value rules: up to two conditions, AND logic, five categories; set in conversion settings; device conditions for Mobile, Desktop or Tablet; audience conditions (e.g. Customer Match); store visit and store sales rules need no demographic or geographic condition | Create a rule and read the editor | A platform page lists the condition types as audiences, geographic locations, device, and no condition (for select conversion goals) [M] ([source](https://support.google.com/google-ads/answer/10518330?hl=en)); no page found states the other details (number of conditions, AND logic, five categories, store rules) |

Sources: F186, F321, F322, F323, F324, F399, F400, F401, F402, F403, F404, F405, F406, F407

#### Call conversions
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video, live tutorial on phone-call and lead-form tracking [S] | Website call tracking swaps landing page numbers for Google forwarding numbers, set up with Google Tag Manager | Follow the setup on a test page and call from an ad click | Consistent with the official description; the official pages also allow direct tag installation [M] |
| Same video [S] | Enter the number with the exact formatting the landing page shows | Enter it with different formatting and see whether the swap occurs | Matches the official instruction to enter it exactly as shown [M] |
| Same video [S] | A 30-second call threshold defines a conversion more accurately than 60 seconds (opinion) | Compare conversion counts and qualification rates at 30 vs 60 seconds over several weeks | Official pages say only that you set a minimum length; no recommended value |
| Same video [S] | Adding `#google-wcc-debug` to the page URL confirms that forwarding numbers show | Load the page from an ad click with that suffix | No official page found mentions this suffix; reported from the speaker's own test |

Sources: F591–F594

#### Lead form submission message (video claim with ruling)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video on lead form assets [S] | The submission message allows a 30-character headline, a 200-character description, a call to action, and a 30-character call-to-action description | Enter longer text in each field in a draft form and note the limit messages | The platform's best-practices page says the 30-character field is the call-to-action description, not the main description. The other limits are not on official pages reviewed [M] |

Sources: F590

#### Conversion value rules (AI-assistant answers)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google AI advisor answer [A] | Conversion value rules express business criteria that standard tags cannot capture | Create a rule in a test account and compare value columns | Partly supported; no platform page in the reviewed set covers value rules |
| Same [A] | Rules apply to Maximize conversion value or Target ROAS bidding in live auctions | Run with and without a rule on a small budget | Not covered by reviewed pages |
| Same [A] | A rule can multiply the value by 0.5 to 10, add a fixed value, or set a flat default for offline goals | Set each type and check the Conversion value column | Not covered by reviewed pages |
| Same [A] | Adjusted values appear in Conversion value; Original conversion value shows unadjusted values | Compare the two columns after a rule goes live | Not covered by reviewed pages |
| Same [A] | Only one rule applies per conversion event, using the most specific match | Create two overlapping rules and read which applies | Not covered by reviewed pages |
| Same [A] | Geographic conditions use physical location or location of interest; itinerary and timeframe conditions are available only for Hotel and travel campaigns | Check available conditions in a non-travel account | Not covered by reviewed pages |

Sources: F666–F672

## 5. What is not known

- No platform page found sets a character limit for the long lead form description or for the business name; videos give 200 and 25 and are unconfirmed.
- Whether lead form questions can be edited after saving is not stated on the platform's pages; one video says no.
- The platform's pages differ on lead storage: stored 60 days, but CSV download only 30 days; the API retrieves up to 60 days. Plan around the shorter window.
- One help page states that API lead export requires enabling the API in Google Cloud and applying for API Access from the Google Ads API Overview page [M] ([source](https://support.google.com/google-ads/answer/9423234?hl=en)); another help page's wording about a developer token is not reconciled with it.
- A platform page states that reputable advertisers spending more than $1,000 USD per account (or more than $15,000 USD across all accounts) may also be eligible for the Display and direct-to-form Search lead form formats, subject to verification [M] ([source](https://support.google.com/google-ads/answer/9423234?hl=en)).
- One help page states that the legacy Salesforce integration stopped being supported on May 31, 2025, and that users should migrate to Data manager to keep importing Salesforce data [M] ([source](https://support.google.com/google-ads/answer/10029210?hl=en)); another help page still promises a future Salesforce upgrade option, and no page reconciles them.
- No page found confirms the 63-day upload limit for enhanced conversions for leads given by an AI assistant.
- Whether lead forms are available on Display, Discovery or Video campaigns now is unconfirmed (official pages name Search and Performance Max).
- No page found says what minimum call length is best.
- A help page lists criteria for a feature (one is that the campaign must not use website call tracking through a Google tag), but the material does not state which feature. (F459)
- The call-import help page says calls directly from ads can be tracked only from mobile, while another sentence of the same page lists call extensions with call reporting on mobile and desktop. The wording differs and no page reconciles them. (F636, F683)
- No page found says which markets get the 2-hour first-call window instead of about 30 minutes.
- No platform page found describes lead-generation-specific Performance Max setup or how to weigh lead value there; a platform page states that conversion value rules also feed value-based bidding in Target ROAS, Maximize conversion value and Performance Max campaigns [M] ([source](https://support.google.com/google-ads/answer/10520348?hl=en)).
- No page found gives a standard definition of "qualified" beyond the qualifying answer on forms and the AI call evaluation; no published AI criteria.

## 6. Check yourself

1. Why can Google Ads see a lead but usually not the sale, and what must the business do about it?
   **Answer:** For businesses that close deals by phone, in an office or through a sales team, the sale happens outside Google Ads. Google can see the lead unless the business sends the later outcome back.
2. A campaign counts both "form submitted" and "qualified lead" as primary and bids toward both. What does Google's guidance say about this?
   **Answer:** It is a common mistake. Google's lead-generation guidance says to avoid choosing conversion goals from several Lead Journey Mapping stages for bidding. When several goals track stages of one funnel, set only one as an account-default goal.
3. A clinic pays $30 per form submission and 1 in 5 submissions is qualified. It switches bidding to qualified leads. What should happen to the Target CPA, and why?
   **Answer:** Raise it to about $150 (30 x 5). Qualified leads are rarer, so keeping $30 asks the system for a result five times cheaper than is realistic and delivery usually drops.
4. Name two things a lead form needs before it can serve, and one thing that stops a campaign from running with it.
   **Answer:** Any two of: a Search or Performance Max campaign, a conversion-focused bidding strategy optimized toward a Google lead form conversion goal, a privacy policy URL, accepted terms of service. A campaign with an attached form runs only after the form is approved.
5. How long does Google Ads keep lead form leads, and what does that mean for how you collect them?
   **Answer:** Leads are stored for 60 days, but the CSV download covers only the last 30 days, and the API can retrieve up to 60. Download at least monthly or use a CRM integration, a webhook or Zapier.
6. What does enhanced conversions for leads send, and why is hashing used?
   **Answer:** It sends the person's email, phone number or address, hashed with SHA-256 before it goes to Google. The one-way scrambling means the real value cannot be read back, yet Google can match it with the hash from the website form to find the click that led to the sale.
7. A deal closes 100 days after the ad click. Can you upload it as an offline conversion, and what can you do instead?
   **Answer:** No. Conversions uploaded more than 90 days after the last click are not imported. If your sales cycle regularly exceeds 90 days, send an earlier milestone instead.
8. You enter your phone number for website call tracking with different digits or a different country code than the page shows. What happens?
   **Answer:** Google Ads cannot find the number on the page, so the swap fails. The number must be entered exactly as it appears on the site.
9. Two conversion actions both count the same 40 calls and both are included in Conversions. What does the account report, and how do you fix it?
    **Answer:** It reports 80 conversions, and bidding aims for two per call. Keep "Include in Conversions" on the import action and untick it on the other actions that track the same calls.
10. Campaign A has 100 leads for 1,000 USD with 20 qualified. Campaign B has 60 leads, 24 of them qualified, for the same 1,000 USD. Which is better, and why?
    **Answer:** B is better on quality: A costs 50 USD per qualified lead, B about 41.67 USD, despite B having fewer leads.

## 7. Connects to

- [02 — Signals](02-signals.md): the tag, enhanced conversions and offline data basics that this module applies to leads.
- [03 — Campaign structure](03-campaign-structure.md): which campaign types can carry lead forms and call assets, including Performance Max and Search.
- [04 — Bidding and budget](04-bidding-budget.md): Target CPA and Smart Bidding learn from what you count, so lead goals and targets must match.
- [10 — Measurement](10-measurement.md): attribution and conversion windows decide how uploaded lead outcomes are credited.
- [13 — Policy and privacy](13-policy-privacy.md): customer data terms, consent, sensitive verticals and call recording rules limit what lead tools you can use.
