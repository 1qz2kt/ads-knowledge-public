# 08 — Leads and messaging: campaigns whose conversion is not a sale

Verified on: 2026-11-30 · Updated on: 2026-12-05 from later platform pages (sections 2.2 to 2.5, 2.7 to 2.9, 2.13, 2.14, 3.1, 3.2, 3.4, 3.6, 3.7, 4, 5 and 6; what changed is in section 8) · Tags: see [README](README.md#evidence-tags)

**Where this sits:** This module covers the second family of lower-funnel campaigns (the first, sales through a catalog, is in [07-catalog-commerce](07-catalog-commerce.md)): campaigns whose goal is a lead or a conversation, where the money arrives later and outside Meta. It builds on the system model (what the system optimises for and how it learns) and on the signals module (how outcomes reach Meta).
**Read first:** [00-foundations](00-foundations.md), [01-system-model](01-system-model.md), [02-signals](02-signals.md), [03-campaign-structure](03-campaign-structure.md), [04-bidding-budget](04-bidding-budget.md), [05-audiences](05-audiences.md), [06-creative](06-creative.md), [10-measurement](10-measurement.md).
**After this you can:**
- Choose a conversion location and a performance goal for a Leads campaign, and say what the system will and will not learn from that choice.
- Build and read an instant form: form type, questions, conditional logic, consent text, and how the leads get from Meta to your own systems.
- Explain what conversion leads optimisation needs (CRM, lead ID, funnel stage, volume), walk through the data loop step by step, and check a funnel against Meta's documented limits.
- Compare cost per lead with cost per qualified lead, and judge a claim about "lead quality" by asking how quality was measured.
- Set up and read click-to-message campaigns (Messenger, Instagram Direct, WhatsApp) and call ads, including their eligibility rules and what Meta charges for WhatsApp messages.

## 1. The idea in plain words

A shop that sells shoes online has a simple relationship with an ad: someone sees it, buys, and Meta is told about the purchase within seconds. Most businesses are not like that. A dentist, a solar-panel installer, a language school, a car dealer or a law firm cannot sell on a web page. What they can get from an ad is a person's attention and, if things go well, a way to reach that person: a name and a phone number typed into a form, a message sent in a chat window, or a phone call.

That contact is what this module calls a lead, and it changes the problem in three ways. First, the thing Meta can see (the form was submitted) is not the thing the business cares about (the person later turned up, signed and paid). Between the two there is a gap of days or weeks, and a salesperson. Second, getting contacts is easy and getting good contacts is hard: a form that is quick to fill in produces many submissions, a lot of them from people who were never going to buy. Third, the system that picks who sees the ad learns from the outcome you tell it about. If the only outcome it ever hears about is "a form was submitted", it will find more people who submit forms, whatever happens next.

So the craft of this module is about closing that gap. You choose where the lead happens: a form inside the app, a form on your own site, a chat, a phone call. You decide how much effort you ask of the person, which trades volume against quality. And, for businesses that can do it, you send the later outcomes (this lead was contacted, this lead booked a visit, this lead paid) back to Meta so it can look for more people like the ones who went on to pay, not just the ones who filled in the form.

Because the system can only learn from what it is told, almost every decision here comes down to one question: what outcome am I asking Meta to find more of, and does it have enough of that outcome to learn from?

### Key terms used in this module

Each term is given in plain words first, then precisely. Terms from earlier modules (ad set, learning phase, optimisation event, result, Conversions API, dataset, attribution) are used as defined there.

- [**Lead**](14-glossary.md#lead). In plain words, a person who has shown interest and given you a way to contact them. Precisely, in Meta's lead products it is a record created when a person submits a form, starts a qualifying messaging conversation, or places a call, carrying the contact details or answers they gave `[M]`. (The definition is ours, built from how Meta's pages use the word; Meta's pages do not define it in one sentence `[I]`.)
- [**Cost per lead**](14-glossary.md#cost-per-lead) (CPL). In plain words, what you paid for each lead. Precisely, amount spent ÷ leads, the cost per result when the result is a lead (see "results and cost per result" in [00-foundations](00-foundations.md)) `[M]`.
- [**Conversion location**](14-glossary.md#conversion-location). In plain words, the place where the person completes what you wanted. Precisely, an ad-set setting for the Leads objective that says where the lead happens: on a website, in an instant form, in Messenger, in Instagram Direct, in WhatsApp, on a call, or in an app `[M]`.
- [**Performance goal**](14-glossary.md#performance-goal). In plain words, what you ask Meta to find more of. Precisely, the ad-set setting that names the optimisation event for the chosen conversion location, for example "Maximise number of leads" `[M]`.
- [**Instant form**](14-glossary.md#instant-form). In plain words, a form that opens inside Facebook or Instagram, often with the person's details already filled in. Precisely, a conversion location that lets people submit a form without leaving the app; Meta designs it to generate and qualify leads `[M]`.
- [**Lead quality**](14-glossary.md#lead-quality). In plain words, how likely a lead is to become a customer. Precisely, Meta has no single definition; "quality" is whatever the business decides counts, and Meta's own quality results state that the business defined it `[M]`.
- [**Qualified lead**](14-glossary.md#qualified-lead). In plain words, a lead that passed the business's own test. Precisely, a lead that reached a stage the advertiser defines in its own sales process; Meta's "Qualified leads" metric is an estimate built from the advertiser's CRM events and is partly modelled `[M]`. The matching cost is the **cost per qualified lead**.
- [**CRM**](14-glossary.md#crm) (customer relationship management system). In plain words, the software where a business keeps its contacts and tracks what happens to each. Precisely, a database such as Salesforce, HubSpot or Zoho that holds each lead's record and status; in Meta's lead flow it is the system that sends the later outcomes back `[M]`.
- [**Funnel stage**](14-glossary.md#funnel-stage). In plain words, a step a lead passes through on the way to becoming a customer. Precisely, a status value in the CRM (for example "contacted", "meeting booked", "contract signed") that is sent to Meta as an event `[M]`.
- [**Lead ID**](14-glossary.md#lead-id). In plain words, the number Meta stamps on each lead so the same lead can be recognised later. Precisely, the Meta lead ID (called `leadgen_id` in the developer pages), a 15 to 17 digit identifier; it is the most reliable key for matching a CRM outcome to the ad that produced the lead `[M]`.
- [**Conversion leads**](14-glossary.md#conversion-leads) (optimisation). In plain words, asking Meta to find people who will go on to be good leads, not just people who fill in a form. Precisely, an optimisation that uses funnel-stage events sent back from the CRM through the Conversions API; Ads Manager calls the goal "Maximise number of qualified leads", the developer pages call it "conversion leads" and the API goal is `QUALITY_LEAD` `[M]`.
- [**Advantage+ leads**](14-glossary.md#advantage-leads). In plain words, the automated way to run a Leads campaign. Precisely, a Leads campaign with Meta's automation on for audience, placements, budget and creative, which is what Ads Manager starts when you begin a Leads campaign (an April 2026 notice on Meta's page) `[M]`.
- [**Click-to-message**](14-glossary.md#click-to-message) ad. In plain words, an ad whose button opens a chat with the business. Precisely, an ad that sends people into a one-to-one conversation with the business on Messenger, Instagram or WhatsApp `[M]`.
- [**Conversation**](14-glossary.md#conversation) (messaging conversation started). In plain words, a chat that began because of the ad. Precisely, the count of people who start a conversation with the business after at least seven days of inactivity, attributed to the ads; WhatsApp counts only chats started from a click on the ad `[M]`. (This is Meta's reporting term; WhatsApp billing uses a different unit, covered in 2.9.)
- [**Call ad**](14-glossary.md#call-ad). In plain words, an ad that makes the phone ring. Precisely, an ad with a Call now button whose calls Meta optimises toward calls of at least 60 seconds `[M]`.
- [**Leadgen webhook**](14-glossary.md#leadgen-webhook). In plain words, a message Meta's servers send to your server the moment someone submits a lead form, so you need not keep asking whether anything new arrived. Precisely, a notification for the `leadgen` field of a Page subscription; the `leadgen_id` it carries is used to fetch the lead's data `[M]` (2.14).
- [**Lead retrieval**](14-glossary.md#lead-retrieval). In plain words, getting the answers a person gave. Precisely, a Graph API read of a lead (or of all leads for a form) using the `leadgen_id`; it needs the `leads_retrieval` permission `[M]` (2.14).

What this module does not claim: no Meta page read for this knowledge base gives a benchmark cost per lead for an advertiser's own account, a controlled comparison of lead quality across Meta's tools, or an independent measurement of any of Meta's lead-quality results. Where figures appear they carry their source, date and scope.

## 2. Mechanics

### 2.1 Why a lead campaign is a different problem from a sales campaign

**What it is.** In a sales campaign the optimisation event is the money event: a purchase, with a value, sent to Meta within seconds of happening (see [02-signals](02-signals.md)). In a lead campaign the optimisation event is an intermediate one: a form submitted, a chat started, a call placed. The money, if it comes, arrives later and usually outside any system Meta can see, after a salesperson has spoken to the lead `[I]`.

**Why the system behaves this way.** The system predicts, for each person and each ad opportunity, the probability that the person takes the action the ad set is optimised for, and that estimate is one of the three parts of the auction's total value (see [01-system-model](01-system-model.md), section 2.2) `[M]`. It follows `[I]` that the system can only get better at predicting the event it is told about. If the event is "submitted a form", the system looks for people likely to submit forms. Whether those people later answer the phone, attend the appointment or pay is invisible to it unless you send those outcomes back (2.5). Meta's lead-ads guidance for forms says the same at the form level: fewer multiple-choice questions give more submissions, more questions give more quality leads `[M]`.

**Cost per lead is not cost per customer: a worked example.** The numbers are invented for illustration `[I]`.

| | Campaign X | Campaign Y |
|---|---|---|
| Spend | USD 2,000 | USD 2,000 |
| Leads | 100 | 160 |
| Cost per lead = spend ÷ leads | 2,000 ÷ 100 = USD 20.00 | 2,000 ÷ 160 = USD 12.50 |
| Leads the sales team judged qualified | 20 (20%) | 16 (10%) |
| Cost per qualified lead = spend ÷ qualified leads | 2,000 ÷ 20 = USD 100.00 | 2,000 ÷ 16 = USD 125.00 |

Campaign Y looks 37.5% cheaper on cost per lead (12.50 against 20.00) and is 25% more expensive per qualified lead (125 against 100). A decision made on the column Ads Manager shows by default would move budget to the worse campaign. The general lesson, which a practitioner states with the same kind of arithmetic `[P]`, is that reallocation should follow the cost of the outcome you care about, not the cost of the outcome that is easiest to count.

**Where you see it.** In Ads Manager, the columns Qualified leads, Cost per qualified lead and Qualified lead rate (Performance, Customise columns, Conversions, Leads) show estimates built from CRM events; they exist only for campaigns on the qualified-leads goal with a CRM connected through the Conversions API, and they are partly modelled. For A/B tests Meta says to use cost per lead as the metric `[M]`.

**Decision it drives.** Which event you ask Meta to optimise for, and therefore whether you need the CRM data loop of 2.5 at all.

**Common mistakes.** Comparing campaigns on cost per lead when their forms differ in effort; treating "quality" as a property of the platform rather than of your own definition (2.6); judging lead quality before the leads have had time to move through the sales process (the controlled test in section 3 waited at least two weeks after each lead).

Sources: F1–F3; F4, F5.

### 2.2 The Leads objective: conversion location, then performance goal

**What it is.** For a Leads campaign you make two choices at ad-set level. The conversion location says where the lead happens; the performance goal says what the system optimises for there. The options on offer for the goal change with the location `[M]`.

**Why the system behaves this way.** The location decides what the system can observe and what the person has to do. A form in the app can be submitted in seconds and Meta sees the submission directly. A form on your website is on a page Meta cannot see into, so the submission reaches Meta only through the Pixel or the Conversions API (see [02-signals](02-signals.md)). A chat or a call happens in a different surface again. Each location therefore has its own event definition and its own eligibility rules `[I]`.

**The conversion locations**, as listed in Ads Manager's Conversion section at ad-set level (Help Centre; undated page; see the live screen) `[M]`:

| Conversion location | What it is | Note |
|---|---|---|
| Website and instant forms | Both in one ad set; a practitioner reports that Meta decides who is shown the form and who the landing page | Reported as a 2025 addition by a practitioner `[P]`; the location itself is on Meta's list `[M]` |
| Website | The person goes to your site, where your own form lives | Needs a Meta Pixel set up and installed first |
| Website and calls | Website plus a call option | |
| Instant forms | Form inside Facebook or Instagram | Described in 2.3 |
| Messenger | Lead flow inside a Messenger chat | 2.9 |
| Instant forms and Messenger | Instant-form questions rebuilt as a chat flow, optimised across both | 2.9 |
| Instagram | Instagram Direct | 2.9 |
| WhatsApp | WhatsApp chat | 2.9 |
| Calls | Phone call | 2.10 |
| App | Lead happens in an app | The app must be registered on Facebook and its app store selected |

Some locations show a Dataset dropdown in the Conversion section; if it is not shown, skip it `[M]`.

**The performance goals for leads with instant forms** (Help Centre, undated) `[M]`:

| Goal in Ads Manager | What Meta says it does | What you need |
|---|---|---|
| Maximise number of leads | Shows the ad to people most likely to share their contact information | Nothing beyond the form |
| Maximise number of qualified leads | Shows the ad to people most likely to convert after sharing their contact information | A CRM integrated through the Conversions API, or a Meta source connected (2.5) |
| Maximise value of conversions | Assigns and optimises a value for leads, showing the ad to people most likely to become high-value leads, using conversion values you share | Unconfirmed for leads; see 2.8 |

The same goal is named differently in different places. "Maximise number of qualified leads" is the Ads Manager label; "conversion leads" or "conversion leads optimisation" is the developer-page term; vendors write "Maximize number of conversion leads" or "quality leads". They are one thing: optimising for a later stage in the advertiser's own funnel, reported back from the CRM `[M]`. Use the label on the screen you are looking at.

**The campaign score and the default flow.** When Leads is selected, Ads Manager can show a score that predicts how well optimised the campaign is before publishing, with recommendations to apply while drafting `[M]`. Since an April 2026 notice on Meta's page, starting a Leads campaign in Ads Manager starts an Advantage+ leads campaign and the older setup choice is not shown `[M]`; see 2.7. A 2023 practitioner article records that the default goal at that time was Maximise number of leads, and recommended the conversion-leads goal for high-intent prospects, warning of fewer leads `[P]`; the current default of each ad set should be read on screen.

**Where you see it.** Ads Manager, ad-set level: the Conversion section (Conversion location) and the Performance goal.

**Decision it drives.** Locations that keep the person inside the app give volume and low effort for the lead; locations that send the person to your site give you control of the form and, if you send the event, a stronger signal from your own page; messaging and calls give you a live conversation. Which to use depends on what your sales team can follow up (2.11).

**Common mistakes.** Choosing the Website location without the Pixel installed; assuming every goal is offered at every location (the page describes only the instant-form goals in full); picking "qualified leads" before the CRM connection exists (2.5 says what is now required).

Lead ads can be built by hand in Ads Manager or Meta Business Suite, or as an Advantage+ leads campaign from Ads Manager, and they run in Facebook and Instagram Feed and Stories and other placements `[M]`. Lead ads are optimised for lead volume by default `[M]`.

**Who inside a business can read the leads.** Section 2.3 says that by default every Page admin can download leads and that once access is customised, new people must be added manually. Meta's developer page adds the second half of the rule. **Leads Access Manager** is the Meta setting, named on the developer page, through which business administrators grant lead access. If no one has customised access and nothing was granted there, every admin of the Page has access. Once business administrators customise access, a Page admin with only basic rights gets lead access only if the business administrator set it up for that person `[M]`. The practical consequence is that customising access can silently remove lead visibility, and lead downloads or CRM connections run by that person stop working until access is granted. The mechanism is Meta's; the consequence is our inference `[I]`.

**Lead ads for housing, employment and financial products.** Lead ads must follow the Advertising Standards, including the Discriminatory Practices advertising policy, and lead ads used for housing, employment or financial products have collection restrictions `[M]`. Meta's lead-ads page lists what such an advertiser may not collect `[M]`:

| Kind of information | Examples Meta names as prohibited |
|---|---|
| Personal | Age, gender, marital or relationship status |
| Location | Street address, town, city, postcode |

The advertiser may not copy a prohibited prefill question into the form, and may not ask for the prohibited information through a custom field. A custom field may still ask about the customer's location preferences for the service (for example, which area they want service in), because that describes the service wanted, not where the person lives `[M]`. The list of questions that no instant form may ask (see [13-policy-privacy](13-policy-privacy.md)) is separate and stricter in other ways; this table adds the category-specific limits.

**Creating lead ads through the Marketing API: prerequisites.** Meta's Marketing API (the programming interface for creating ads) needs these before lead ads can be created `[M]`:

- A Page access token (a credential tied to the Page) requested by a person who can perform the ADVERTISE task on the Page (the Page role that permits running ads).
- The `ads_management` permission, which Meta's guide lists as required before creating lead ads.
- For a lead ad that runs on Instagram, an Instagram account must be connected `[M]`.

Reading leads needs a different and longer set of permissions; section 2.14 sets them out.

Sources: F6–F14, F1; F15–F17; F18 (not used as fact); F644–F646, F648, F649, F653–F658, F890, F921–F924

### 2.3 Instant forms

**What it is.** An instant form is the conversion location that lets a person fill in a form without leaving Facebook or Instagram. You create it at ad level in Ads Manager (choose Instant forms as the conversion location at ad-set level, then Create form or pick an existing one) `[M]`. Submission works only inside the Facebook or Instagram mobile app on iOS and Android, not in a phone's web browser `[M]`.

**Why the system behaves this way.** The form removes the steps that lose people on a website: the page load, the typing of details Meta already holds, the switch between apps. That is why it produces more submissions per click `[I]`. The same ease is also why it admits people who were not serious. Meta's form design reflects that trade: it offers form types and verification tools that add effort on purpose (below). Meta's own advice on the trade is that fewer multiple-choice questions give more submissions and more of them give more quality leads, that you should ask few questions, use prefill, and test form length with an A/B test that compares completion rate, cost per lead and cost per conversion `[M]`.

#### Form types

| Form type | What Meta says | Where it is delivered |
|---|---|---|
| More volume (default) | Quick submission on mobile, larger number of leads | Facebook and Instagram, mobile |
| Higher intent | Targets very intentional leads (Meta's example: booking a test drive). Adds inline text under the contact fields saying the business may follow up, and an extra review screen on which people confirm their information; Meta says this stops submissions from people only marginally interested | Facebook Feed and Instagram feed, mobile only, not desktop |
| Rich creative | A flexible, personalised form: brand colours, relevant images, product descriptions or promotions; an intro section is mandatory; Meta says this can raise lead quality | Facebook mobile app |

Higher intent and phone verification are different features. Higher intent is the form type with the review screen; phone verification is a separate instant-form tool (below). A creator's claim that Higher intent requires phone verification contradicts Meta's pages `[S]` (section 4).

#### Structure, questions and logic

A form has up to four sections: Intro (optional, mandatory for Rich creative), Questions (at least one), Privacy policy (optional link) and Ending (text, promo code or call-to-action buttons) `[M]`. A form holds up to 15 custom questions, each optional or required; up to 100 forms are kept and a 101st keeps only the most recent 100 `[M]`.

| Question type | What it does |
|---|---|
| Multiple choice | Fixed options; can allow several answers. Meta's advice: use ranges to shorten the list (for example 2001–2004 instead of four separate years) |
| Short answer | Free text |
| Conditional answer | The answer options of a later question change according to earlier answers; every viewer sees the same questions in the same order. Built by uploading a UTF-8 CSV (a comma-separated values file) with one column per question |
| Shop locator | Lets the person pick a location from Page locations in your business portfolio; needs a prefilled postcode question; mobile only |
| Appointment request | Lets the person book a date and time or a shop visit; default availability Monday to Sunday 07:00 to 22:00, which Meta says cannot be customised; Facebook mobile app only |

**Conditional logic** is different from conditional answers: it changes the next question, or the landing page, in real time based on a multiple-choice answer `[M]`. Meta lists conditional answers as available on Android, iOS, form preview and desktop, and conditional logic on Android, iOS, form preview and Instagram (a feature table whose cell mapping should be checked on screen) `[M]`. The quality tools (custom questions, conditional answers and logic, gated content, chat with leads on Messenger, phone verification, work email validation) are created in Ads Manager; forms made in Business Suite are simple contact forms `[M]`.

**Prefill.** Contact fields may be filled in if the person has already given them to Meta; people can edit any prefilled answer except date of birth `[M]`. The prefill categories are contact (email, phone, WhatsApp number, address fields), user information (first name, surname), vehicle information (eligible advertisers only), demographic (date of birth, gender, marital, relationship and military status), work information (job title, work phone, work email, company) and national ID for seven Latin American countries `[M]`. A form can ask for only one national ID, the ad is then delivered only to people in that country, and validation checks the format, not whether the ID is real `[M]`.

**What an instant form must not ask.** Forms with these questions do not run `[M]`: account numbers (loyalty, frequent flyer, TV or phone provider), criminal history, financial information (card or bank numbers, credit score, income, debt, bankruptcy), government identifiers, health, insurance details, political affiliation, race or ethnicity, religious or philosophical beliefs, sexual orientation, trade union membership, login details, a child's date of birth, and anything the same as or similar to the prefill questions. The special ad categories that restrict targeting for financial products and services (the older name was "credit"), employment, housing and similar ads are in [13-policy-privacy](13-policy-privacy.md).

**Consent and privacy.** The business must accept the Lead Ads Terms for each Facebook Page that runs lead ads, before creating a form `[M]`. A reasonably prominent notice must explain why the contact information is collected and how it is used or shared with third parties; it is created in the form and shown before submission `[M]`. A custom disclaimer (a title, text and optional or required tick boxes) can be added; once added, people must agree to submit, and it cannot be added to a form that is already running in an ad, so duplicate the form instead `[M]`. The privacy policy link: Meta's pages say an existing business privacy policy can be linked and describe the link as optional, while recommending that every instant-form advertiser have one; the link cannot point to a PDF, image or direct download `[M]`. Background knowledge `[K]`: a privacy-policy link has long been required on instant forms in practice, so plan on including one and confirm the requirement on the form creation screen. Meta stores lead-form data on its servers and may use it under its Data Policy, including to prefill future instant forms; Meta and the advertiser are both data controllers under the EU General Data Protection Regulation (GDPR) `[M]`. Messages sent to leads should relate only to the purpose for which the contact information was collected `[M]`.

**Limits to design to** (Help Centre values, as of November 2026): intro headline 60 characters for More volume and Higher intent, 45 for Rich creative; Rich creative adds an 81-character overview and one to three benefits of 57 characters each; completion headline up to 60 characters and call-to-action text up to 60 characters `[M]`. A creator also reports an 81-character limit on the short description `[S]`; read the field in Ads Manager.

**Ending.** The completion screen can offer: Go to website (with optional promo code; it cannot link straight to a PDF or image), Redeem promo code, View file (gated content: a PDF, JPEG or PNG up to 10 MB; a PDF that fails malware scanning or contains scripts, sound or animation is rejected), Call business, Book time (may not be available) and Chat on WhatsApp (needs a WhatsApp Business account connected to the Page) `[M]`.

**Editing, language, names.** A published instant form cannot be edited; duplicate it and publish the copy. A draft can be edited `[M]`. The form appears in the language it was created in, so Meta recommends one form per language; changing the language setting does not translate text you wrote `[M]`. Field names set in Settings, Field names replace the default column names in downloads and CRM pulls; published forms may need duplicating to change them `[M]`. Forms can be archived and reactivated in Business Suite; an archived form cannot be used in new ads `[M]`.

**Verification tools.** Phone number verification asks the person to enter a one-off password before they can submit; work email validation requires a work address `[M]`. In the Marketing API from version 27.0 (4 November 2026) the form field `phone_otp_verification_type` (OTP means one-time password) takes NOT_ENABLED, OTP_REQUIRED or OTP_OPTIONAL; OTP_OPTIONAL is limited to eligible ad accounts, and the older `is_phone_sms_verify_enabled` still works if the new field is omitted `[M]`. The option "Require SMS verification to submit form" is greyed out unless a phone number is a required contact field `[M]`. Meta's pages do not say what these tools do to lead volume or lead quality; see section 5.

#### Getting leads out of Meta

| Route | What it is | Notes |
|---|---|---|
| Download | CSV from Ads Manager, the Instant forms page or Leads Centre in Business Suite; the Ads Manager app shows leads on mobile | Leads can be downloaded for 90 days after submission; downloads can show fewer leads than the Results column counts. Meta recommends frequent downloads or a CRM |
| CRM integration | Leads flow into a connected CRM automatically (direct, through Zapier or LeadsBridge, or a custom build) | Only Page admins with leads-access permission can connect one; leads stop reaching a CRM that is not assigned if access has been customised |
| Webhook | A real-time notification when a form is submitted, carrying the lead ID; your server then fetches the lead from the Graph API (Meta's programming interface) | Pings arrive up to a few minutes after the submission |
| Bulk read (API) | Read leads in batches | Needs the `leads_retrieval` permission; the rate limit per Page is 200 × 24 × the number of leads created in the past 90 days, counted per 24 hours |

Worked example of the rate limit (arithmetic ours `[I]`): a Page that created 1,000 leads in the past 90 days may make 200 × 24 × 1,000 = 4,800,000 calls per 24-hour period.

Further rules `[M]`: by default every Page admin and person with messaging permissions can download leads; once access is customised, new people must be added manually. Apps in Development mode cannot retrieve leads (only leads from people with a role in the app); Live-mode apps can, after App Review for `leads_retrieval` and `pages_manage_ads` and Business Verification. Test leads (one per form at a time) are organic and are not linked to an ad. Organic leads occur when someone shares an ad and a friend submits the form; they arrive only if the form's sharing setting is Open (the default is Restricted, which also removes the Share button), they are not counted in Results and do not change cost per lead. Which token type to use for lead retrieval: one developer page recommends Page access tokens for lead integrations and says user tokens are rate-limited by active users, another says a Page or User token from someone who can advertise on the account and Page works `[M]`; use a Page token and test.

**Lead download columns** include id, created_time, ad and ad set and campaign IDs and names, form ID and name, is_organic and platform, followed by your question columns `[M]`. Tracking parameters (metadata that people do not see) appear in downloads and pass to an integrated CRM, webhook or API `[M]`.

**Where you see it.** Ads Manager, ad level: Instant form section (form type, Questions, Privacy, Ending, Settings); Business Suite: Instant forms and Leads Centre; Events Manager for CRM data.

**Decision it drives.** Form type and number of questions set the trade between volume and effort; consent text and question content determine whether the form is allowed to run; the retrieval route determines how fast a salesperson can act (2.11).

**Common mistakes.** Expecting to edit a published form; asking a prohibited question; leaving leads in Ads Manager past 90 days; running the app in Development mode and finding no leads arrive; assuming Higher intent verifies phone numbers.

**Forms through the API.** The additions below are for people who create or manage forms through the API.

**Form lifecycle through the API.** A lead ad is created in Ads Manager or with the Marketing API and linked to a form by its ID `[M]`. In the API the lifecycle works like this `[M]`:

1. The form is created. New lead ads wait in the status PENDING_REVIEW until Meta approves them, then become ACTIVE and are delivered. To publish through the API you set the ad's status to ACTIVE.
2. A form cannot be deleted, only **archived**. An archived form cannot be used in an ad; trying to use one can produce an API error, and archived forms are not offered during ad creation for "CF or PE" (the page does not expand these abbreviations). Archived forms are hidden by default in the Forms Library.
3. An archived form is reactivated by setting its status to ACTIVE.

An archived form cannot be used in new ads (stated earlier in this section); the API behaviour above adds that deletion is not possible at all.

**How a form is attached to an ad creative.**

- In the ad creative, `call_to_action` must be an object whose `value` holds the lead form ID `[M]`.
- A carousel lead ad must use the same lead form ID on every child attachment `[M]`.
- In the creative's `link_data`, the link value can only be `https://fb.me/`, and the call-to-action type must be one of APPLY_NOW, DOWNLOAD, GET_QUOTE, LEARN_MORE, SIGN_UP or SUBSCRIBE `[M]`.
- `is_optimized_for_quality` set to true adds a review-and-confirm step before submission (the review step described earlier in this section); `block_display_for_non_targeted_viewer` set to true filters out organic leads `[M]`.
- `tracking_parameters` is a list of key-value pairs added to a form to track lead sources; it does not appear in the ad. Tracking parameters reach downloads and CRMs; this is the field that carries them `[M]`.

**Question types and fields available in the API.**

| Feature | How the API names it | Condition |
|---|---|---|
| Store locator | Question type STORE_LOOKUP with context provider type LOCATION_MANAGER | Needs a Store Pages Structure set up on Facebook |
| Appointment scheduling | Question type DATE_TIME | None stated |
| Gated content download | The `upload_gated_file` parameter on the form, plus a `thank_you_page` with button type VIEW_ON_FACEBOOK | The Help Centre adds: PDF, JPEG or PNG, up to 10 MB and 1080 pixels wide |
| National ID question | Meta-listed codes ID_AR_DNI (Argentina), ID_CPF (Brazil), ID_CL_RUT (Chile), ID_CO_CC (Colombia), ID_EC_CI (Ecuador), ID_PE_DNI (Peru) | A form may ask for only one national ID and the ad audience must be limited to that country; only the format is checked, not whether the person owns the ID |

`[M]` for the whole table. The Help Centre source above says national ID questions exist for seven Latin American countries; the developer page lists six. The two pages disagree and Meta has not said which is current; treat the six as certain and check for a seventh on screen.

Meta's lead-ad page states that the 100-form limit applies (a 101st form keeps only the most recent 100) and that an instant form needs at least one question; the privacy-policy section is optional and may reuse an existing policy URL `[M]`.

Chat with leads, the Messenger conversation a business can start with a lead, works only if the lead also opts in `[M]`.

Sources: F19–F33, F3, F34–F69, F2, F70; F71–F84; F85; F86, F87 (hypothesis rows only); F624, F677–F687, F698–F700, F787, F800, F897–F905, F940

### 2.4 Website lead campaigns and optimising for a deeper event

**What it is.** In a website lead campaign the person clicks through to your site and fills in your own form there. At ad-set level you choose the conversion location Website (or Website and instant forms), the goal is Maximise number of conversions (Meta advises using it with the Conversions API for web), and the destination is the URL that hosts the form. The Website location needs a Meta Pixel set up and installed first `[M]`.

**Why the system behaves this way.** Meta cannot see into your page. It learns that a person became a lead only when your page, through the Pixel or the Conversions API, sends an event for the submission (see [02-signals](02-signals.md)); an unsent or badly matched event is an outcome the system never hears about `[I]`. What the website route buys you is control: your own form fields, your own validation, your own thank-you page and any tracking you already run. What it costs is the extra step for the person, which usually means fewer submissions per click (in the controlled test in section 3, a lead from the website route cost USD 3.77 against 2.04 from the instant form) `[P]`.

**The combined location.** "Website and instant forms" lets one ad set serve both. A practitioner reports that Meta decides which people see the landing page and which see the form (October 2025) `[P]`; Meta's page confirms the combined location exists `[M]`. Whether the combined location supports the qualified-leads goal is unresolved: Meta's developer pages say conversion leads works only with instant forms, one Help Centre hub says quality optimisation is available for instant forms and website forms, and Meta's AI assistant says the combined location supports only Maximise number of leads `[M]` `[A]`. The creation flow for this location could not be observed; check the goals Ads Manager actually offers for it.

**Optimising for something deeper than the form.** For a website form you can ask Meta to optimise for a later event (a booked call, a qualified application) only if your site or CRM sends that event. A Meta page states that advertisers can optimise for lead quality on instant forms and website forms using first-party data integrations `[M]` ([source](https://www.facebook.com/business/ads/ad-objectives/lead-generation)). No Meta page read documents a sequence of events; the evidence for that is practitioner and creator reports of a test of "sequenced events" for leads (August 2026) in which the lead event is a two-event sequence counted only in order `[P]` `[S]`. Treat it as unconfirmed. Meta's general guidance for any campaign that cannot get enough of its intended event is to optimise for a more frequent event, and practitioners report that this can lower the quality of what is delivered; the mechanism `[I]`: the system finds people likely to do the event you asked for, not the one you wanted.

**Where you see it.** Ads Manager, ad-set level: Conversion location (Website) and Performance goal (Maximise number of conversions). Events Manager holds the Pixel that must be installed first.

**Decision it drives.** Whether you want the volume and speed of the in-app form or the control of your own page; whether you can send a later event yourself.

**Common mistakes.** Choosing Website without the Pixel; sending no event, or a duplicate one without matching (see deduplication in [02-signals](02-signals.md)); expecting the website route to give better quality without testing it (section 3 shows one controlled test finding equal quality).

**Permission for partners that send CRM data.** The `business_management` permission is a prerequisite for all Pages permissions and covers sending business activities for Pages owned by app users `[M]`. It is explained with the other partner permissions in 2.5. What a lead costs, and a way to set a ceiling on cost per lead, are in 3.7.

Sources: F6, F88, F89, F54; F90, F91; F16, F17, F92–F94; F18 (as [A]); F713

### 2.5 Conversion leads optimisation with a CRM

**What it is.** Normally Meta learns from one event: the lead. Conversion leads optimisation adds the events that happen after the lead, so Meta learns which generated leads become quality leads and looks for more people like them. The business's CRM reports each lead's later status back to Meta through the [Conversions API](02-signals.md), tied to the lead by the lead ID `[M]`. Meta says that connecting the CRM and using the goal may give leads that are more likely to convert, and that the CRM integration is separate from ordinary Conversions API setup because its parameters and data source differ `[M]`.

**Why the system behaves this way.** The estimated action rate in the auction (see [01-system-model](01-system-model.md)) is a prediction of the event the ad set is optimised for. With the lead as the event, the system's training examples are "this person submitted" and "this person did not". With a funnel-stage event, the examples become "this person submitted and later reached the stage" and "this person submitted and did not", so the model can find what distinguishes the two groups, provided there are enough examples of each `[I]`. That last condition is why Meta sets volume and rate limits (below).

**The data loop, step by step** (Meta's partner and developer pages) `[M]`:

1. **A person submits an instant form.** Meta creates the lead and stamps it with the lead ID.
2. **The lead reaches your CRM**, by a direct integration (Business Suite, Page admins with leads-access permission), a third-party connector (Zapier, LeadsBridge; no coding) or a custom build using webhooks and the Graph API. The CRM must store the lead ID with the lead record (Meta recommends this; it is the most important identifier). A Meta Business Partner can connect the CRM for you.
3. **You connect a CRM dataset.** In Events Manager: plus icon, CRM, Connect; create or choose the dataset (Meta pixel) for the CRM, Continue, then open the Dataset settings tab and Continue. Share the dataset with the ad accounts that will use it (Events Manager, Settings, Share With an Ad Account).
4. **The sales team works the lead and the CRM status changes** (contacted, meeting booked, signed).
5. **Each status change is sent to Meta** as a Conversions API event: `user_data` carries the lead ID (preferred) or, alternatively, hashed email and phone and the click ID; `action_source` must be `system_generated`; `custom_data` needs `event_source` = `crm` and a `lead_event_source` (for example the CRM's name); the event name is the stage. At least one valid customer parameter is required or the event is rejected.
6. **Meta checks the first events.** When a CRM event passes data verification the status moves to Configure Sales Funnel; verification takes about one to two days.
7. **You configure the funnel**: choose the stage to optimise for (under a day).
8. **Funnel analysis** checks the stage against Meta's rules (below). Errors appear in the Diagnostics tab.
9. **Learning** follows: Meta gives two to four weeks before training finishes. Do not change datasets after this step; a change restarts training.
10. **You run the goal in Ads Manager**: Leads objective, ad-set goal Maximise number of qualified leads (Conversions, Leads dropdown, Qualified leads, Next). Meta says it can be turned on during the learning phase but full gains appear only after training, and that if performance is subpar you should wait until learning finishes before enabling it.

**Requirements.** Where the documents differ, both statements are shown.

| Requirement | Meta's statement | Disagreement or caveat |
|---|---|---|
| Lead source | Instant forms (developer and Help Centre pages) | One Help Centre hub says quality optimisation is available for instant forms and website forms; Meta's lead-goals Help page claims 9.5% lower cost per quality lead on website-form campaigns (undated, no method). Meta's pages are inconsistent; test in Ads Manager |
| CRM through the Conversions API | Required from April 2026 for creating new campaigns with the qualified-leads goal; existing campaigns affected from August 2026 (Help Centre notice) | Another Help Centre page says the CRM is not automatically enabled when the goal is chosen, though Meta says the integration is highly recommended; the notice is the later statement |
| Volume | At least about 200 leads a month (partner and developer pages) | A search-result snippet reported that a Meta news post of 30 October 2025 removed the minimum; the post was not read. Meta's AI assistant says the 200 is a recommendation, not a setting `[A]` |
| Stage timing | The optimised stage happens within 28 days of lead generation | A vendor notes that a sale closing after 60 days falls outside `[P]` |
| Stage rate | The stage converts at between 1% and 40% of leads | A vendor quoting Meta says 10% to 30% and another says one-third to one-half, and that about 5% is too little `[P]` |
| Data history | At least as many days of good data as the lead conversion window (a 14-day window needs 14 days) | |
| Coverage | At least 60% of leads should have matching uploaded events; send at least two funnel stages including the raw lead event, three or more recommended; sending only the sale stage is not enough | |
| Timing | Upload at least once a day, ideally in real time; each batch holds up to 1,000 events; `event_time` must be after the lead creation time; backfill up to 7 days | The partner guide says an error discards the whole batch; elsewhere Meta says valid events in a batch are still accepted. Endpoint-specific: test with a small batch |
| Learning | Two to four weeks after funnel analysis | Another Meta page gives about one to two months for the whole path after integration, and about three to four weeks in total; the totals are compatible, the period itself is unresolved |
| Lead ID | 15 to 17 digits | |

**Worked example: choosing the stage.** The numbers are invented for illustration; the rules applied are the ones in the table `[I]`. A clinic generates 1,000 leads in a month at a cost of USD 10,000, so cost per lead is 10,000 ÷ 1,000 = USD 10. Its CRM records these stages:

| Funnel stage | Leads reaching it | Share of leads | Typical time from lead | Fits Meta's 1% to 40% band? | Reached within 28 days? |
|---|---|---|---|---|---|
| Lead (raw) | 1,000 | 100% | 0 | Not an optimisation stage; it must still be sent | Yes |
| Contacted by phone | 650 | 65% | 1 day | No: above 40% | Yes |
| Consultation booked | 220 | 22% | 6 days | Yes | Yes |
| Treatment paid | 45 | 4.5% | 60 days | Yes | No: most arrive after 28 days |

"Contacted" is too common to separate good leads from poor ones (and above the band), and "paid" is rare and arrives too late. "Consultation booked" passes both tests. The cost per booked consultation is 10,000 ÷ 220 = USD 45.45. A volume check `[I]`: Meta's general learning threshold is about 50 results in the week after the last significant edit (see [01-system-model](01-system-model.md)); no page read says whether that threshold applies to funnel-stage events, but if it did, 220 events a month is about 220 ÷ 30 × 7 = 51 a week, while the paid stage would give about 45 ÷ 30 × 7 = 10.5 a week. This is the reason a practitioner article and some creators advise a stage that more leads reach (section 3), and it is an inference, not a Meta rule.

**Integrations in more detail.** Meta's documented routes `[M]`:

- **Zapier.** Business Suite, All tools, Instant forms, CRM setup; choose a Zapier-supported CRM, connect the Meta account, choose the Page and form, test the trigger, map fields and store the lead ID in the CRM (required for a Conversions API for CRM setup). A Zap then creates a CRM contact per submission. Meta also documents a Facebook Conversions Zapier app for sending events without developer resources.
- **Salesforce Conversion Leads app** (free on AppExchange; Lightning Experience; v1.2.2 as described). It sends Lead and Opportunity stage changes from Salesforce Sales Cloud to a Meta CRM dataset. It hashes email, phone, names, date of birth, gender, city, state, zip, country and external ID with SHA-256 (a one-way hashing method) before sending, while the lead ID and click ID go unhashed. Edits by users with Modify All Data are sent immediately; other users' edits are queued and sent every 15 minutes. A user without the right permission set, or a profile that cannot read the stage field, sends no event and gets no error. The app's diagnostics rate Event Match Quality per event name as Good, Needs Improvement or No Data (colour changes at 50% and 80% coverage).
- **Salesforce Webhooks** (alternative, no code): outbound messages or a record-triggered Flow send Lead changes to an endpoint Events Manager provides. Allow up to 20 minutes after activating; events appear within an hour; each event needs `lead_event_source` and `event_source`.
- **Partner authentication.** Meta Business Extension (preferred) or a system user token created in Events Manager and shared with the partner.

CRM events go through the standard Conversions API: the Offline Conversions API was announced for discontinuation in May 2025 (see [02-signals](02-signals.md)); a developer page updated in January 2026 still documents the legacy behaviour, so old integrations may still run, but nothing new should be built on it.

**Where you see it.** Ads Manager: ad-set Optimization and delivery, Performance goal. Events Manager: the CRM dataset, its Diagnostics tab and its funnel status. Meta Business Suite: Instant forms, CRM setup, Leads access.

**Decision it drives.** Whether the business has the volume, the CRM discipline and a stage that qualifies; if not, the standard lead goal with a strong form is the honest alternative.

**Common mistakes.** Sending only the sale; picking a stage outside the band or beyond 28 days; changing the dataset during learning; failing to store the lead ID; sending events before the lead's creation time; uploading unqualified leads as if they were qualified (a creator's warning, section 4).

**Partner access: what changed and what is required.**

**Changed.** The partner guide's older wording said advanced access needed 1,500 Marketing API calls with an error rate under 10% over 15 days. The guide now sets the threshold for the higher tier at 500 calls in the past 15 days, and the tiers are named Limited Access and Full Access `[M]`. The guide gives no date for the change.

**Required.** The Meta app a partner uses must pass App Review and obtain Advanced Access for the permissions it lists `[M]`:

| Permission | What it allows |
|---|---|
| `business_management` | A prerequisite for all Pages permissions; covers sending business activities for Pages owned by app users |
| `ads_read` | API access to ad performance data for custom dashboards and analytics, or sending web events from your server to Meta |
| `ads_management` | Allows an unlimited number of ad accounts and lower rate limiting |
| `pages_read_engagement` | Read Page content, Page metadata and insights |
| `pages_show_list` | Shows the Pages a person manages; a prerequisite for `pages_read_engagement` and `ads_management` |

Two practices from the same guide: when the API reports a rate limit or returns an error, pause calls immediately instead of retrying, and log error messages with alerts `[M]`.

**Two ways to authenticate for a customer's dataset.** For datasets the partner does not manage, there are two options `[M]`:

- **Option 1, Meta Business Extension (MBE), preferred.** MBE is Meta's onboarding flow that lets a partner connect to a customer's dataset. It needs the private `manage_business_extension` permission, which requires Meta to add the app to an allow list. The partner must be able to receive the webhook response that arrives when onboarding completes, and must save a copy of `external_business_id`, `pixel_id`, `business_id` and the system user access token.
- **Option 2, client system user token.** The advertiser creates a system user access token through the Conversions API section in Events Manager Settings and gives it to the partner.

**What each CRM event must contain.** In addition to the requirements listed earlier in this section, the partner guide requires `[M]`:

- A unique `partner_agent` string in each event payload.
- At least one valid Custom Parameter; an event without one is rejected. (The wording earlier in this section says customer parameter; the Salesforce Webhooks guide separately says you must send at least one customer information field, and more fields improve matching. Send both kinds.)
- If email (`em`) and phone (`ph`) are sent directly, they must be hashed. In the Salesforce Webhooks route Meta hashes the email automatically on receipt, as described below.
- Partners whose advertisers use different CRMs must map each CRM's fields to `lead_id`, `event_name` and `event_time`.
- The CRM event structure differs from Conversions API events for web, offline, app or business-messaging events, so do not reuse those payloads.

**Salesforce Webhooks setup in detail.** Salesforce Webhooks is a no-code alternative. Meta's guide says you do not write code, generate access tokens or build Conversions API payloads by hand `[M]`. The details:

**Before you start.** You must be a Salesforce admin (the profile to check is in Salesforce setup under Users). The Events Manager admin must have Full control for both the ad account and the business account. Each Salesforce lead must store its Meta lead ID (`leadgen_id`), 15 to 17 digits, which is the highest-priority matching field `[M]`.

**Choosing Lead only or Lead plus Opportunity.** In the setup you answer whether you track deal stages with the Salesforce Opportunity object. Yes means completing both the Lead setup and the Opportunity setup. No means you track the whole funnel with lead status values only, and only the Lead setup is needed `[M]`.

**How Salesforce fields map to Meta fields** `[M]`:

| Salesforce field | Meta parameter | Required? |
|---|---|---|
| Email | `user_data.em` (Meta hashes it on receipt) | Send at least one customer information field; more improves matching |
| Lead Status | `event_name` | Yes |
| Opportunity StageName | `event_name` | Yes |
| LastModifiedDate (Lead or Opportunity) | `event_time` | Yes |

**Steps and settings, as the guide gives them** `[M]`:
1. In Events Manager, under the Partner tab, search for and select Salesforce Webhooks.
2. Set the Salesforce flow's run setting for updated records to run only when the record is updated to meet the condition requirements.
3. Set the flow's entry condition to Formula Evaluates to True, using the formula from the Meta modal. If the formula's syntax check fails, copy the formula again from the Meta modal and remove extra whitespace or line breaks.
4. After you finish, Meta can take up to 20 minutes to finalise the connection.
5. Incoming events should appear in the CRM dataset within one hour of the webhook firing. If the outbound message fails, check the token in Dataset Settings under Webhooks Settings in Events Manager.
6. Events must carry the `lead_event_source` and `event_source` custom parameters, or they are not recognised for conversion-leads optimisation.
7. For good lead coverage include the Meta Lead ID field and send all lead stages, including the first raw lead event. After verification allow 2 to 4 weeks for learning.

Example of the mapping `[I]`: a Salesforce lead in status "Meeting booked", last modified at the time the status changed, with an email address, produces a CRM event named Meeting booked, timed at that modification, carrying the hashed email and the lead ID. If the status field were not mapped to `event_name`, Meta would receive no stage and could not learn from it.

**Quality optimisation in the API.** For an ad set with a CRM data source and the QUALITY_LEAD optimisation goal, `pixel_id` may be added to `promoted_object` for quality optimisation, without a `pixel_rule` (a `pixel_rule` is not needed when a `pixel_id` is supplied) `[M]`. The same developer pages tell developers to share CRM lead outcomes back through the Conversions API to improve lead optimisation, which is the data loop described earlier in this section `[M]`.

Sources: F9, F12, F95–F100, F89, F101; F102–F124, F90, F125–F145; F93, F146–F162; F163; F164, F165 (as [A]); F166; F617, F671, F673, F713, F725–F727, F731–F741, F744, F745, F819–F834, F838, F839, F846–F853, F867, F896

### 2.6 Lead quality: what Meta gives you and what it does not

**What it is.** Lead quality is how likely a lead is to become a customer. Meta has no single measure of it. The quality results Meta publishes say the quality lead is defined by the business, and the "Qualified leads" metric in Ads Manager is an estimate built from the advertiser's own CRM events `[M]`. There are therefore two separate things to separate: tools that change who submits (2.6, this section) and signals that change who Meta looks for (2.5).

**Why the system behaves this way.** A lead form is a filter with a price. Each extra step (a question to type, a review screen, a code to enter) removes some submissions. If the people removed are mostly the uninterested, quality per lead rises while volume falls; if they are removed at random, you only lose volume `[I]`. Meta's pages describe each tool as a way to improve quality; none of the pages read gives the effect of any tool on volume or on quality (section 5).

| Tool | What it does (Meta's description) | Cost to volume | Where |
|---|---|---|---|
| Custom questions | Qualifying questions about the person's need; up to 15 | Each added question adds effort | Instant form, Questions |
| Conditional answers | Answer options change with earlier answers | Little; same questions for everyone | Instant form, Questions |
| Conditional logic | Next question or landing page changes with a multiple-choice answer; disqualifying answers can end the form | Meta says (as reported in a 2023 trade article) it may raise cost per lead, while overall cost may fall if qualification improves `[P]` | Instant form, Questions |
| Higher intent form type | Review screen before submission | Fewer submissions by design | Form type |
| Rich creative form type | Brand context, benefits and social proof set expectations; Meta says it can raise quality | Not stated | Form type |
| Phone number verification | One-off password before submit | Meta's pages do not say; Meta's AI assistant says it can reduce volume and raise cost per lead `[A]` | Instant form, Settings |
| Work email validation | Requires a work email | Same caveat; the AI assistant says free personal domains are blocked and that it works only on Facebook and Instagram mobile `[A]` | Instant form |
| Gated content | A file viewed inside the form | Not stated | Ending |
| Chat with leads on Messenger | Opt-in conversation after the form | Not stated | Ending |
| Review-and-confirm (`is_optimized_for_quality`, API) | Extra review step | Not stated | API |
| Filter organic leads (`block_display_for_non_targeted_viewer`, API) | Hides the form from people the ad was not targeted to; must be false for in-thread forms | Removes shared-ad submissions | API |
| Restricted form sharing | Only people the ad was shown to can submit (the default) | Removes friend submissions | Form Settings |

**Quality as an input to targeting.** Meta's own advice for lead-ad audiences: a lookalike built from existing customers, not from form submitters, and an engagement audience of people who started but did not finish the form `[M]`. Since 30 April 2026 the Marketing API accepts `audience_labels` (for example HIGH_VALUE_CUSTOMERS or QUALIFIED_LEADS) on customer-file and website custom audiences `[M]`; see [05-audiences](05-audiences.md).

**Measuring quality yourself.** Because the platform will not, the measure is your own: pick a downstream event that is observable soon enough (a booked meeting; a click in a follow-up email; a sale if volume allows), count it per lead, and compare cost per qualified lead across campaigns (2.1). The one controlled public test found used a link click in the lead-magnet email sequence as the quality signal because purchases were too rare, required at least 100 quality leads and about USD 2,000, and waited at least two weeks after each lead `[P]` (section 3).

**Where you see it.** Ads Manager: Performance, Customise columns, Conversions, Leads for Qualified leads, Cost per qualified lead and Qualified lead rate. At ad level, the Questions and Settings sections of the instant form hold the quality tools.

**Decision it drives.** How much friction to add, and which side of the volume-quality trade you are on; whether to graduate to conversion leads (2.5).

**Common mistakes.** Adding every tool at once and being unable to say which one changed volume; judging quality on a week of data; reading Meta's "quality lead" results as if Meta had defined quality for you.

Sources: F22, F24, F28, F3, F35, F54, F2; F167–F169; F170; F4, F171, F172; F173, F174 (as [A]).

### 2.7 Advantage+ leads

**What it is.** An Advantage+ leads campaign is a Leads campaign with Meta's automation on for audience, placements, budget and creative. Since an April 2026 notice on Meta's page, starting a Leads campaign in Ads Manager starts one, and the campaign-setup choice that used to precede it is not shown `[M]`. Advantage+ single-step solutions for audience, placement, budget and creative can also be used for click-to-message lead campaigns on the Leads objective `[M]`. The general rules for what makes a campaign Advantage+ (three automations on together: campaign budget, audience and placements; turning one off removes the label) are in [03-campaign-structure](03-campaign-structure.md); the audience inputs (audience controls versus audience suggestions) are in [05-audiences](05-audiences.md).

**Why the system behaves this way.** With the automations on, Meta decides who sees the ad and where, instead of working inside your narrower limits. For a lead campaign the consequence follows from 2.1: the system looks for the cheapest way to produce the event it was told about, so what it learns from, the form submission or a deeper event, decides what kind of lead it favours `[I]`. A practitioner reports exactly this in his own campaigns: budget went to cheap leads from people aged 65 and over, and an age maximum set inside Advantage+ audience was only a suggestion `[P]`. That observation matches Meta's rule that, with Advantage+ audience on, the maximum age is fixed at 65+ and ages inside the suggestion range are hints `[M]`; the lack of numbers in his report means it shows the mechanism, not its size.

**Meta's recommendations and defaults for lead ads.** Advantage+ placements are recommended for lead ads and can include WhatsApp; advertisers who used brand-safety controls in the past 12 months are opted out of the WhatsApp Status placement `[M]`. From API version 24.0 (8 October 2025) Sales and Leads campaigns may spend up to 5% of budget on placements the advertiser excluded when the system expects better results (`placement_soft_opt_out`); full opt-out is unchanged `[M]`. Whether the Ads Manager screen shows this as a default is unconfirmed (a creator and a practitioner describe it; the practitioner dates it 16 October 2025) `[P]` `[S]`.

**Advantage+ catalogue lead ads.** Lead ads can use a product catalogue: the objective is Leads, the ad set needs a product set, and the form or a Call now button collects the lead while product images and details come from the catalogue `[M]`. They need a catalogue and a Meta Pixel; automotive advertisers use a vehicles catalogue and a modified pixel, travel advertisers a hotel catalogue `[M]`. A Help Centre page on lead ads on Instagram states that Advantage+ catalogue ads for leads are not supported there `[M]` ([source](https://www.facebook.com/business/help/563690893827148)); one other Help Centre feature table lists Instagram, a conflict recorded in section 5. Catalogue basics are in [07-catalog-commerce](07-catalog-commerce.md).

**Where you see it.** Ads Manager: campaign creation under the Leads objective; the campaign score; the Placements section.

**Decision it drives.** Whether to let automation choose audience and placement, and therefore how much weight the conversion event and the form's friction must carry.

**Common mistakes.** Expecting an age cap or an excluded placement to be absolute; leaving automation on while optimising for the raw form submission and then judging quality only by cost per lead.

Sources: F13, F14, F36, F175–F179; F180, F181; F182; F183, F184; F185, F186.

### 2.8 Value optimisation for leads

**What it is.** "Maximise value of conversions" appears in Ads Manager's list of goals for leads with instant forms: Meta's page says it assigns and optimises a value for leads and shows the ad to people most likely to become high-value leads, based on conversion values you share `[M]`. What it needs for lead ads is documented on Meta's lead-goals page (next paragraph); Meta's general page on value-optimisation requirements is written for website, in-app and predicted-lifetime-value events and does not mention lead ads `[M]`.

**What the general requirement says.** For website standard or custom events Meta recommends at least 100 conversion events with at least 5 distinct values in the past 14 days; for predicted-lifetime-value events at least 100 per week with at least 5 distinct values over 28 days; and Meta says it may take weeks after the thresholds are met `[M]`. The value must be sent with the event, together with a currency (see [02-signals](02-signals.md)). For lead ads, Meta's page "About performance goals for lead ads" states its own requirements `[M]`: pixel and Conversions API, at least 5 distinct values per event, at least 100 conversions in the past 14 days, a run of at least 3 weeks aiming for 50 or more a week, and a budget for 50 or more a week; peak performance typically comes after about two weeks. The general value-optimisation page does not mention leads. Since 1 May 2025 an ad set's `promoted_object` can carry a `value_semantic_type` field for campaigns that maximise total value `[M]`.

**Why it would work, and what it would need** `[I]`. If the CRM can attach a value to each stage (the expected revenue of a lead that has reached that stage), then the optimisation event becomes a number, not a yes-or-no, and the system can favour people likely to reach the valuable stages. This needs enough events carrying at least five different values. Example with invented values: a lead is worth USD 10, a booked consultation USD 60, a signed contract USD 400. If in 14 days the CRM sends 120 events, of which 80 are booked consultations and 12 are signed contracts and the rest raw leads, there are 3 distinct values and the rule of 5 distinct values is not met; adding a USD 150 "attended" stage and a USD 25 "contacted" stage would give 5. This shows the arithmetic of the rule, not a way Meta documents for leads.

**Where you see it.** Ads Manager: the list of goals offered under the Leads objective, including Maximise value of conversions.

**Decision it drives.** Whether your sales process produces enough differently valued outcomes to justify it; otherwise stay with the qualified-leads goal (2.5).

**Common mistake.** Switching it on because the option is listed.

**Which locations offer the goal.** A Meta page states that under Leads with instant forms the goals include Maximise value of conversions, and that the options shown change with the chosen conversion location `[M]` ([source](https://www.facebook.com/business/help/375478503258484)). Which conversion locations show this goal is still not known.

Sources: F10, F187, F188; F189; F190 (as [A]); F191 (as [A]); F166, F192; F192.

### 2.9 Click-to-message ads: Messenger, Instagram Direct and WhatsApp

**What it is.** A click-to-message ad sends the person into a one-to-one conversation with the business on Messenger, Instagram or WhatsApp. The ad's button (Send message, Chat now) opens the chat with the business's welcome message `[M]`. Messenger ads can be created in Ads Manager or by boosting a Page post; click-to-WhatsApp needs a WhatsApp number connected to the Page or business portfolio and the WhatsApp Business app or API `[M]`. Instagram Direct ads appear in Instagram Feed and Stories and cannot be targeted to under-18s `[M]`.

**Why the system behaves this way.** The thing Meta can observe is the chat starting; what happens inside the chat (the person gives a phone number, orders, pays) is invisible unless the business tells Meta through its inbox tools, labels or the Conversions API `[I]`. That is why each messaging goal has an eligibility rule that asks for a minimum number of such signals: the system needs examples of the deeper outcome to learn from, exactly as in 2.5. A conversation is also cheap to start and can be started by someone with no intention of buying; Meta's own definition counts a first message as a conversation whatever follows `[I]` (a creator makes the same point `[S]`).

**Destinations and placements** `[M]`:

| Destination | Where the ad runs | Notes |
|---|---|---|
| Messenger | Facebook, Instagram and WhatsApp | Lead ads that click to Messenger also run in Marketplace, Search, video feeds and (until the removal in 2.13) Messenger Stories |
| Instagram Direct | Instagram only | Leads objective conversion location is Instagram; for Traffic, Engagement or Sales the location is Message destinations, then Instagram |
| WhatsApp | Facebook, Instagram and WhatsApp | Four objectives are offered: Awareness, Traffic or Engagement, Leads, Sales |
| Multiple destinations | If the business messages on two or more apps, it can select them; the system sends each person to the app where they are most likely to engage and shares the budget by likelihood of a conversation | |

**Performance goals** `[M]`:

| Goal | What it optimises | Eligibility as documented |
|---|---|---|
| Conversations | People most likely to start a chat | None beyond a connected account |
| Maximise number of leads through messaging (Leads or Engagement objective) | People likely to share contact details; the conversation must produce a lead event | Messenger, Instagram Direct and WhatsApp each have a rule (below). Gradually introduced; may not be visible yet |
| Maximise number of purchases through messaging (Sales objective) | People more likely to buy after they start a chat | Help Centre: Messenger only, more than 5 purchase events in 30 days |
| Value | Revenue per sale | Messenger only, per one Help Centre page |

**Eligibility for lead optimisation through messaging** `[M]`:

| Destination | Rule |
|---|---|
| Messenger | Data sharing turned on in Inbox ("Share business activities with Meta to improve ads"), and either share reported leads through Leads Centre or turn on Leads in Automations. Through a third-party partner: complete Conversions API integration with an eligible partner and allow lead detection, or send `leads_submitted` events. Meta lists Pancake as the only partner eligible for detected leads and names Pancake, AhaChat, fchat, CareSoft, Kommo, SmaxBot, Biglead, Group and CHATISFY as listed partners |
| Instagram Direct | At least 5 lead events shared with Meta within 30 days from the Instagram professional inbox, data sharing on, and either the predefined labels Lead or Booked (other labels are not attributed) or lead detection under Automations |
| WhatsApp | At least 1 lead or purchase event shared with Meta from chats from the ad identified within 7 days of the click: through the WhatsApp Business app (turn on "Allow Meta to receive information about events", then add chats to the Lead, New customer, Follow up or Important lists, or purchase lists such as New order and Paid), or a partner using the Conversions API for Business Messaging. Each Page qualifies separately |
| Multiple destinations | Only Messenger plus Instagram Direct; at least 5 lead signals in the last 30 days; not available for combinations that include WhatsApp |

**Purchases through messaging: where the pages disagree.** The Help Centre page says the goal applies to Messenger only (set the conversion location to Messaging apps and select only Messenger) and needs more than 5 purchase events within 30 days; if you use a messaging partner the partner sends the events, otherwise create orders in Business Suite, get consent on the first order, send the order in chat and mark it as paid `[M]`. Meta's later WhatsApp pages (June 2025 onward) describe purchase optimisation for click-to-WhatsApp, including case studies, so WhatsApp is also supported in practice `[M]`. Meta's AI assistant gives a threshold of 10 or more purchase events in 30 days for Messenger and Instagram Direct, which conflicts with the Help Centre `[A]`. Instagram Direct purchase eligibility has no Meta page among those read. For WhatsApp, a Help Centre page states that leads optimisation needs at least 1 lead or purchase event shared with Meta from ad chats identified within 7 days of the click, set up through the WhatsApp Business app lists or a partner using Conversions API for Business Messaging, with each Page qualifying separately `[M]` ([source](https://www.facebook.com/business/help/575610661605746)). Check the goal and eligibility on screen.

**Message templates and flows.** For the Leads objective Meta offers: Start conversations (a short list of frequently asked questions (FAQ) with instant replies), Automated chat (questions and answers, then contact details) and Partner app (needs a Page set up for the Messenger Send API or the Instagram Messaging API). Start conversations and Partner app need eligibility for Maximise number of leads through messaging; Automated chat is recommended for qualifying many leads, and Meta says six questions or fewer is usually optimal, starting with easy qualifying questions `[M]`. In a Messenger lead flow the welcome message is followed by questions as quickfill (mobile or email, with validation and an optional Skip) or custom questions (predefined answers, or accept other answers); a disqualifying answer sends a disqualifying message; the completion message can carry a coupon or call to action; a privacy-policy link is needed before saving `[M]`. The Advanced tab can send a completion reminder after 5 minutes without answers and choose the inbox that receives leads `[M]`. Instagram Direct has a single automated lead template `[M]`. The "Instant forms and Messenger" location builds a chat flow from the instant-form questions and optimises across both; no third-party tool, automated response system or live support is needed `[M]`. Leads can receive automatic follow-up messages (lead nurturing) on Messenger, Instagram or WhatsApp after the form if lead nurturing is turned on in Ads Manager; the steps and limits of that feature were not read `[M]`.

**What gets counted.** "Messaging conversations started" counts people who start a conversation after at least seven days of inactivity, attributed to the ads (for WhatsApp, only chats started from a click on the ad). Related columns: Cost per messaging conversation started, Messaging connections, New messaging connections, New blocked messaging connections, and for leads, engagement and sales campaigns Meta purchases, Meta leads, Appointments scheduled and Meta checkouts initiated `[M]`. Messaging features, metrics and campaigns are unavailable for businesses and ads delivered to or from Europe and Japan (the WhatsApp page adds South Korea) `[M]`.

**Worked example: from cost per conversation to cost per qualified lead.** Invented numbers `[I]`. A business spends USD 1,500 and Ads Manager shows 1,200 conversations started: cost per conversation = 1,500 ÷ 1,200 = USD 1.25. If 25% of conversations produce a phone number, that is 300 leads, so cost per lead = 1,500 ÷ 300 = USD 5.00. If the sales team qualifies 20% of those, that is 60 qualified leads and cost per qualified lead = 1,500 ÷ 60 = USD 25.00. A goal that optimises for conversations improves the first number; the lead and purchase goals exist because the later numbers are the ones that matter.

**WhatsApp pricing** (Meta's pricing documentation, rates effective 1 October 2026) `[M]`:

- Since 1 July 2025 WhatsApp charges per delivered message, not per 24-hour conversation. A vendor that says Meta bills per conversation with a 24-hour window is out of date `[P]`.
- Five categories: marketing, utility, authentication, service and Meta Business Agent. The rate depends on the category and on the recipient's country calling code.
- Volume tiers apply only to utility and authentication messages, per market and category; messages inside a free entry-point window do not count toward tiers.
- A click-to-WhatsApp entry point opened from the Android or iOS app (not desktop or web) makes marketing, utility, authentication and service messages free for up to 7 days; Meta Business Agent messages are still charged. A vendor says the window was lengthened from 72 hours (documentation updated 28 September 2026) `[P]`.
- From 1 October 2026: service messages become chargeable after 1,000 free per phone number per month; utility messages sent in an open customer service window become chargeable; 40 rates were updated across 47 markets; a payment method is required by 30 September 2026.
- From 1 July 2026 a non-template message powered by the Meta Business Agent costs USD 2.00 per million tokens, which Meta estimates at about 4 to 5 cents a message. BRL pricing was enabled on 1 July 2026 (MXN on 1 January 2026; ARS, COP, MYR and SGD on 1 April 2026).

The rates themselves differ by country and category; Meta's table was not captured in the sources read for this knowledge base, and the one vendor example (French rates, 3.4) is not a price list. Read the current table before budgeting messages.

**Protecting the account.** Meta advises people expect the message (the button says tapping opens a chat), give an opt-out, test on a sample before messaging everyone and focus on people who recently messaged the Page or are repeat customers; a block is a person who stops receiving messages from the Page `[M]`.

**Best practice from Meta** (undated Help Centre guidance): run at least 7 days with a competitive budget; square or vertical media; the call to action Send message or Chat now; a greeting or automated response that shows availability; link Facebook, WhatsApp and Instagram accounts; send a follow-up template to remind people to book or use a promotion `[M]`.

**WhatsApp marketing messages and Status (Marketing API).** WhatsApp marketing messages became available in the Marketing API on 13 August 2026 (ad account, ad set and ad creative reads and creates, and insights) `[M]`. Prerequisites: a developer app with the Marketing API use case, acceptance of the Marketing Messages Terms and an ad account onboarded in Ads Manager; a status of MARKETING_MESSAGE_NOT_ONBOARDED or MARKETING_MESSAGE_INELIGIBLE means no delivery. Ads in WhatsApp Status run as a placement (single image, single video or a carousel of up to 10 cards), are not available in the EU, UK, Iran, Cuba, Syria, Russia or North Korea, and are not compatible with A/B tests or Reach and Frequency; with instant forms only the More volume form type is supported `[M]`. No outcome data for either feature was found.

**Where you see it.** Ads Manager: ad-set Conversion location (Messaging apps, Messenger, Instagram, WhatsApp) and Performance goal; Business Suite: Inbox, Automations, Leads Centre; Events Manager for Conversions API for Business Messaging.

**Decision it drives.** Which app your customers actually use; which goal your inbox data can support; whether the person answering messages is available when ads run (use ad scheduling).

**Common mistakes.** Optimising for conversations when the business needs leads or sales; not labelling chats so Meta sees no lead event; expecting WhatsApp pricing to follow the old 24-hour conversation model; running messaging ads for audiences in Europe or Japan.

**Messenger lead ads in the API: what is still documented.** From v24.0 Messenger lead ads can no longer be created through the API but still can in Ads Manager (2.13) `[M]`. Meta's Click to Messenger page, which carries that notice, still documents the API fields for Messenger Ads for Leads. Read them as a reference for existing ads and for the closely related general Click to Messenger ads, not as a recipe for creating new Messenger lead ads by API `[I]`. Other Meta pages state that the change (announced 2025-10-08 for Marketing API v24.0, available until 2026-11-10) affects the `messenger_lead_forms` endpoint, ad creatives for Messenger leads and reading Messenger lead-generation templates [M] ([source](https://developers.facebook.com/documentation/ads-commerce/marketing-api/marketing-api-changelog/version24.0.md)).

| Item | Rule on Meta's page `[M]` |
|---|---|
| Campaign objective | General Click to Messenger: OUTCOME_ENGAGEMENT, OUTCOME_SALES or OUTCOME_TRAFFIC. Messenger Ads for Leads: OUTCOME_LEADS |
| `buying_type` | AUCTION (the default) for Messenger Ads for Leads |
| `destination_type` | MESSENGER; required for Messenger Ads for Leads |
| `optimization_goal` | CONVERSATIONS for click to Messenger or click to subscribe (the page spells the value CONVERSIONS in that row, which is a mismatch on the page itself); LEAD_GENERATION or QUALITY_LEAD for Messenger Ads for Leads |
| `billing_event` | IMPRESSIONS: you are billed when the ad is shown |
| `promoted_object` | Your Facebook Page ID; required for Messenger lead ads. A `pixel_id` may be added for quality optimisation, without a `pixel_rule` |
| `object_story_spec` | Required for Click to Messenger and Click to Subscribe creatives; its `page_id` (the Page that sends the message) is required |
| `instagram_user_id` | Must be a Page-connected or Page-backed Instagram account ID |
| `call_to_action` | Type MESSAGE_PAGE, with `app_destination` set to MESSENGER (required) |
| `privacy_url` | Your privacy policy URL; required for Messenger Ads for Leads |
| `object_story_id` | Ads created from an existing post by this field are not supported for Messenger ads |
| `standard_enhancements.enroll_status` | Required for creatives eligible for standard enhancements |

Who can call these endpoints: a Page access token requested by someone who can perform the ADVERTISE task on the Page, and an app user who has granted `ads_management`, `pages_manage_ads`, `pages_read_engagement` and `pages_show_list` `[M]`.

Practical limits `[M]`:
- A person needs Messenger installed on their device to see the ad.
- Messenger ads do not support right-side placements.
- Supported formats are image, video, carousel and slideshow. A message in the ad can carry an image, video, carousel or slideshow.
- If you do not set a greeting, the customer sees the default text "Hello! Can I get more info on this?"

**The lead message template and its flow.** In a Messenger lead ad, the creative sets `page_welcome_message` to the `ctm_lead_gen_template_id` `[M]`. Rules around the template `[M]`:

1. You must accept the Messenger Ads for Leads terms and conditions before creating their ad creatives.
2. Creating a lead message template also creates a linked `fblead_form`.
3. The template must include a Privacy Policy because customer information is collected.
4. A template cannot be edited or deleted after it is created. If a flow is wrong you must create a new template, so draft it in full first.
5. The `message` field can hold a default template or up to 5 template messages after the call to action.

Limits on the text `[M]`:

| Field | Maximum |
|---|---|
| Icebreaker title | 80 characters |
| Icebreaker response | 300 characters |
| Message text in `page_welcome_message` | 300 characters |

The flow is a list of steps. Each step has a `step_type` of CONFIRMATION, DISQUALIFY, INTRO or QUESTION, and INTRO and CONFIRMATION steps are required. For each question `[M]`:
- `allow_to_skip` is false when an answer is mandatory and true when it is optional.
- `answer_validation_enabled` supports only city, country, email, national ID, phone number and zip code validation.
- `reply_type` of QUICK_REPLIES requires an `answers` list.
- `reply_type` of PREFILL fills the answer from information the person already shared (prefill types CITY, EMAIL or PHONE), and then `next_step_ids` and `answers` must have the same number of entries.
- `next_step_ids` cannot point back to an earlier question in the list, so the flow only moves forward.

The form behind a Messenger conversation is restricted `[M]`: it may use only the question types CUSTOM, EMAIL, FIRST_NAME, FULL_NAME, LAST_NAME and PHONE; a form with any other type is not eligible for Messenger conversations. It must set `block_display_for_non_targeted_viewer` to false, which marks it Open Sharing (the sharing setting described in 2.3 that lets shared-ad organic leads arrive), because setting it to true filters out organic leads.

Choosing between the templates, per Meta's help text: choose Start conversations if you plan to handle incoming messages manually, and Partner app if you plan to use third-party apps to automate conversations `[M]`. The Partner app template requires the Page to be set up for the Messenger Send API or the Instagram Messaging API.

A **Call prompt** welcome message is a welcome message that invites the person to call. Set `landing_screen_type` to `call_prompt` and `media_type` to `text`; `call_prompt_data` is required and holds `call_prompt_message`, text that prompts a person to call your business `[M]`.

**Click to Subscribe and marketing messages.** For Click to Subscribe, `page_welcome_message` must set `landing_screen_type` to `marketing_messages` and `template_type` to `notification_messages` `[M]`. Ads that use the marketing messages template show clickers an invitation to opt in. After opt-in, marketing messages can be sent up to once per day; customers who do not opt in receive none `[M]`.

**Showing catalog products in a Click to Messenger ad.** A catalog connected to a Facebook shop is required, with at least 1 product item `[M]`. The campaign objective can be OUTCOME_ENGAGEMENT, OUTCOME_SALES, OUTCOME_LEAD or LINK_CLICK as the page writes them (the lead objective is spelled OUTCOME_LEAD here and OUTCOME_LEADS above; the page is inconsistent) `[M]`. It applies to single-image or single-video ads, or content from an existing Facebook post. For eligible multi-photo posts Meta can convert the photos to a video and add products; setting `multi_photo_to_video` `enroll_status` to OPT_OUT stops this, and omitting it from `creative_features_spec` means it is on `[M]`. The consequence of omission is that a creative can change without a deliberate choice, so set it explicitly if you want the photos left alone `[I]`.

**Instagram posts used as ads.** Meta's Instagram posts-as-ads guide says `[M]`:

- Instagram feed posts with a single photo, video, carousel or reel can become ads, as can feed posts with feed images, carousels or existing videos with product tags. Instagram TV posts cannot currently be used.
- Posts with copyrighted music or interactive elements such as filters cannot be boosted. The `boost_eligibility_info` field shows whether a media item can be boosted.
- The Instagram user ID of a business or creator account is read from the `instagram_business_account` field on the linked Facebook Page. The Instagram media ID from the Graph API becomes `source_instagram_media_id` in the ad.
- A Facebook post can be used for an Instagram ad only when its `is_instagram_eligible` field returns true; some Facebook posts cannot be. An existing Facebook feed post or Story can be the creative of an Instagram boost.
- The call to action can point to Instagram, Messenger or multidestination messaging.
- If an error says the creative is missing a DOF spec (the page does not expand the abbreviation), add `optimization_type` DOF_MESSAGING_DESTINATION to `asset_feed_spec`. An `enroll_status` error for Standard Enhancements is explained in the Standard Enhancements guide.

**Publishing and review.** A new ad is created with status PAUSED and changed to ACTIVE only when you are ready to launch; to publish through the API, repeat the creation call with status ACTIVE. A campaign in PAUSED status is not ready yet. After you publish, Meta reviews the ad, it shows PENDING_REVIEW, and it becomes ACTIVE and is delivered once approved. In Ads Manager the Review and publish button is in the upper right corner `[M]`.

Set up webhooks to receive a notification when someone clicks on your ad; the webhook mechanism is in section 2.14 `[M]`.

**Boosting a Page post to click to WhatsApp.** Beyond the requirement that a number be connected to a Page or business portfolio, Meta's help page describes the boost route `[M]`:

1. Create a business account by downloading the WhatsApp Business app or integrating the WhatsApp Business API, and connect it to your Facebook Page and make yourself its admin (alternatively connect the number to your business portfolio instead of a Page).
2. From the Page, boost a post. The boost option for click-to-WhatsApp works only on posts with external links, videos or single photos.
3. In the Goal section choose Get more messages; in the Apps section choose WhatsApp and pick your number.
4. Set up a welcome message as part of the flow.
5. Choose an audience; Create new lets you build one from traits such as age, location and interests.

The steps in Ads Manager vary by campaign objective, so follow the flow for your objective `[M]`.

Sources: F193–F237, F175, F238–F241, F54, F242–F246; F247–F255, F91, F256–F268; F269–F281, F180; F282–F285; F286–F294 (as [A]); F295 (as [S]); F618–F621, F640, F641, F674–F676, F750–F775, F779–F781, F797, F798, F854–F889, F925–F930, F933–F935

### 2.10 Call ads

**What it is.** A call ad (or call add-on) encourages people to phone the business to learn more, place an order or schedule an appointment `[M]`. In Ads Manager: objective Leads, conversion location Calls, destination a phone number, with optional callback requests and optional call attribution at ad-set level (a pixel for website events, a software development kit (SDK) for app events, an offline event set for offline events). A call add-on is the Leads objective with the Website location and, in the Browser add-ons section, Call with phone number `[M]`.

**Why the system behaves this way.** A tap on Call now can be an accident or a hang-up. Meta therefore optimises not for the tap but for calls of a minimum length: calls of at least 60 seconds, which it calls quality calls, when the traffic, engagement, leads or sales objective is used `[M]`; the intent is to find people who stay on the line `[I]`. The mapping between the API's `QUALITY_CALL` optimisation goal and the 60-second rule is not stated on any page read; a separate page says the 20-second calls metric is the default Results metric for Maximise number of calls when the audience is US-only `[M]`.

**Details** `[M]`:
- Calls are delivered only on mobile (Facebook Feed, Marketplace, Reels, Video feed, Instagram Feed and Stories).
- Callback requests: when enabled, people choose a date and time to be called. You collect them as a CSV or XLS download from Ads Manager (fields Full_name, Phone_number, Callback_time) or through a templated Messenger message.
- Metrics (Performance, Customise columns, Engagement, Calling): Calls placed; 20-second calls; 60-second calls; Callback requests submitted. They are partly modelled. For campaigns created before 20 June 2025, call metrics are not available outside the US, Australia, Brazil, Canada, Mexico and Israel.
- Simpler call ads from a Page or Business Suite cannot schedule ad hours; use Ads Manager. If calls are answered only in set hours, Meta suggests adding an instant-form or click-to-message campaign that runs outside those hours.
- API: ad-set `destination_type` PHONE_CALL, `optimization_goal` QUALITY_CALL, creative call-to-action CALL_NOW; the audience must be 18 or older and the phone number must be in the same country as the audience.

**Where you see it.** Ads Manager: conversion location Calls at ad-set level; Performance, Customise columns, Engagement, Calling for the call metrics. Business Suite holds the call insights.

**Decision it drives.** Whether you have people to answer during the hours the ad runs, and how calls will be tracked (call-tracking tools such as Invoca or CallRail are a practitioner suggestion `[P]`).

**Common mistakes.** Running a call ad outside staffed hours; reading placed calls as qualified calls; expecting call metrics for older campaigns.

Sources: F296–F307; F308–F312; F313–F317.

### 2.11 Follow-up speed and lead handling

**What it is.** Everything between "the lead exists" and "someone with authority to sell speaks to the lead". Meta's guidance covers it from the platform side `[M]`: capture leads immediately in a CRM or Leads Centre instead of manual CSV downloads; run ads during business hours so someone can reply quickly; use custom or appointment-request questions to learn the best time to make contact; turn on lead nurturing in Ads Manager for automatic follow-up on Messenger, Instagram or WhatsApp after the form. Meta also says that with a CRM integration leads are available in real time, follow-up is faster (the longer the wait, the less likely the lead converts later), and a confirmation email can go out through the CRM. Global reach can produce thousands of leads quickly and overwhelm a sales team or call centre, so Meta advises scheduling ads (in the Advantage+ campaign budget section) so the team is ready.

**Why it matters to the ad system, not only to sales** `[I]`. If the funnel stage you send back to Meta is "contacted" or "meeting booked", a slow team produces fewer of those events and produces them later. The system then learns from a weaker, delayed picture of which leads were good, so slow follow-up can degrade the targeting as well as the sales result. This is our reasoning from the data loop in 2.5; no Meta page states it.

**Latency in Meta's own plumbing** `[M]`: webhook notifications arrive up to a few minutes after a submission; the Salesforce app sends edits by standard users on a 15-minute schedule (immediately for users with Modify All Data); Events Manager shows events from Salesforce Webhooks within an hour. Leads can be downloaded for 90 days after submission; messages to the Page remain in the Page inbox.

**What the evidence on speed looks like.** Meta publishes no study of follow-up speed and its own effect on lead outcomes. The figures that circulate (five-minute contact rates, response-time studies) are second-hand and measure different things; they are in section 3.

**Where you see it.** Business Suite: Leads Centre and CRM setup. Ads Manager: the lead nurturing setting.

**Decision it drives.** Staffing and scheduling of the ads, the choice between a CRM and manual downloads, and whether the funnel stage sent to Meta depends on speed.

**Common mistakes.** Manual CSV downloads; running ads at night with nobody to answer; messaging leads about something other than the purpose they gave their details for.

Sources: F37, F96, F193, F44, F234, F56, F101; F79, F109, F143.

### 2.12 What Meta says its lead and messaging products achieve

All figures in this table are Meta-reported. Meta published no method for most of them, the baselines differ, they cover different periods, surfaces and advertiser groups, and they cannot be added together or compared with each other. None is a benchmark for an advertiser's own account.

| Product or comparison | Result as Meta states it | Scope, date and caveat |
|---|---|---|
| Instant forms against website forms | 20% lower cost per qualified lead | Meta post of 18 April 2024: 15 global A/B tests, November 2022 to February 2023, self-reported, 86% confidence, conversion-leads goal against website conversions |
| Instant forms with a CRM connected through the Conversions API, optimised for conversion leads | 15% lower cost per quality lead and 44% more quality-lead conversions, on average | Same post, "recent analysis"; quality lead as defined by the business. Meta's lead-goals Help page gives 21% for the qualified-leads goal with instant forms and CRM data (undated, no method), a different comparison from the 15% (see section 3) |
| Advantage+ audience with instant forms, small-business advertisers | 8% lower average cost per lead against the original audience | Same post; October and November 2023 sample |
| Conditional logic | 62% higher lead-to-customer conversion than instant forms alone | One advertiser's report in the same post |
| Instant forms and website forms together | 60% lower cost per lead and 125% more lead volume than website-form campaigns alone | Undated Help Centre page; footnote not read |
| Lead optimisation through messaging, against conversation optimisation | Cost per lead 31% lower (Messenger), 28% (Instagram Direct), 24% (WhatsApp); Messenger plus Instagram Direct: 24% more leads and 29% lower cost per lead | Help Centre page, no test design stated. The WhatsApp figure matches Meta's WhatsApp page of 2 June 2025: 116,000 campaigns, 43,000 businesses, 4 to 10 November 2024 |
| Instant forms and Messenger as one location | 8% lower cost per lead and 48% more reach than instant-form campaigns alone | Method not on the page |
| Lead ads that click to message | On average 62% more leads than legacy solutions (email, website, web chat, phone, SMS, non-Meta social) | Low confidence in the recorded wording |
| Multiple destinations against one | 9% lower cost per message and 11% higher conversion rate, average | 734,000 businesses, three weeks in the second half of 2024; Meta says performance is not guaranteed. A vendor quotes 9.5% as the median of the same experiment: a different statistic, not a second result |
| Purchases through messaging (Messenger) | 11% more purchases and lower cost per purchase than conversation optimisation, on average | Footnotes cite 70% more purchases from doubling the budget and 33% lower marginal cost; no test design in the body |
| Purchase optimisation on WhatsApp | On average 10% lower cost per purchase than conversation optimisation | Week-long global incrementality study, second half of 2024; WhatsApp page of 2 June 2025 |
| Meta WhatsApp case: Confer On, Indonesia | 3.9 times the purchases and 79% lower cost per purchase | Page dated 13 December 2024; one brand, self-reported |
| Meta WhatsApp case: VIP Leather Craft, Indonesia | 28% more sales and 21% lower cost per purchase | A/B test 9 to 23 December 2024, adults 25 and over; page dated 6 August 2025 |
| Meta WhatsApp case: izzi, Mexico | 2.3 times the sales, 57% lower cost per sale, conversation-to-purchase rate 17% against 4% | Two-week test with purchase events through the Conversions API; page dated 28 October 2026; self-reported |
| Meta WhatsApp case: Braip, Brazil | 30% lower cost per lead and 45% more qualified leads | Test 13 to 26 March 2025; page dated 16 December 2025. The page headline says 44% lower cost per lead while the body says 30%; the body, which carries the test detail, is used here |
| Call ads | Median 21% lower cost per 60-second call and 25% higher conversion rate per 60-second call; calling during business hours gave 25.4% more call conversions | "Recent product updates"; footnotes not read |
| Advantage+ leads | 14% lower cost per lead and 10% lower cost per qualified lead (October 2025); 10% lower cost per qualified lead in early testing (February 2025) | [P] Meta's figures as reported by trade press and practitioners; no Meta page read confirms them |

Sources: F196, F203, F212, F299, F318–F322, F231, F238; F323–F328, F280.

### 2.13 Dated changes, newest last

| Date | Change | Source type |
|---|---|---|
| 26 September 2017 | The Messages objective is introduced for click-to-Messenger ads | `[M]` |
| 18 April 2024 | Meta post on conversion-leads, instant-form and Advantage+ audience results (2.12); HubSpot and Zoho added to the Meta Business Partner roster for CRM integration; Business Suite includes a free lightweight CRM for instant-form and click-to-message leads | `[M]` |
| 2 October 2024 (v21.0) | New campaigns must use the current objectives (Leads is one) | `[M]` |
| 30 October 2024 | Most "unique" action metrics were removed; the lead action no longer appears in unique counts | `[M]` |
| 14 January 2025 | The Credit special ad category is replaced by Financial products and services (see [13-policy-privacy](13-policy-privacy.md)) | `[M]` |
| 1 May 2025 (v22.0) | `value_semantic_type` can be set on the ad set's promoted object | `[M]` |
| May 2025 | Offline Conversions API announced for discontinuation; CRM events use the standard Conversions API | `[M]` (see [02-signals](02-signals.md)) |
| 20 June 2025 | Call-ad metrics are unavailable for earlier campaigns outside the US, Australia, Brazil, Canada, Mexico and Israel | `[M]` |
| 1 July 2025 | WhatsApp charges per delivered message instead of per 24-hour conversation | `[M]` |
| 8 October 2025 (v24.0) | Messenger lead ads can no longer be created through the API (they can still be created in Ads Manager); up to 5% of budget may go to excluded placements in Sales and Leads (`placement_soft_opt_out`); the Facebook video feed placement is deprecated and its spend moves automatically | `[M]` |
| 11 November 2025 | The Messenger Inbox placement can no longer be targeted for new ads (announced 9 October 2025) | `[M]` |
| October 2025 (day not given) | Practitioners report SMS phone verification and "require work email" for instant forms, and Advantage+ leads available globally | `[P]`; the verification tools are confirmed on a Meta page, their date is not |
| April 2026 (page notice) | Starting a Leads campaign starts an Advantage+ leads campaign; a CRM connected through the Conversions API is required to create new campaigns with the qualified-leads goal | `[M]` |
| 30 April 2026 | `audience_labels` available on customer-file and website custom audiences | `[M]` |
| 1 July 2026 | WhatsApp Meta Business Agent message category and BRL pricing | `[M]` |
| 29 July 2026 (v26.0) | The Messenger Stories placement and the Instagram Explore Feed placement are removed from the API; campaigns using Messenger Stories have it removed automatically. A practitioner agency reports 27 August 2026 as the date Meta removes Messenger Stories across campaign types; that is the interface rollout as reported and Meta has not confirmed it. Meta's Help Centre page on lead placements still lists both. A Meta developer blog post states that the Messenger Stories value is removed from `messenger_positions` from 29 July 2026 for v26.0 calls and from 27 October 2026 for all API versions ([source](https://developers.facebook.com/blog/post/2026/07/29/introducing-graph-api-v26-and-marketing-api-v26/)); the Explore date is not given there | `[M]` `[P]` |
| 13 August 2026 | WhatsApp marketing messages available in the Marketing API | `[M]` |
| August 2026 | The CRM requirement reaches existing qualified-leads campaigns | `[M]` (page notice) |
| 1 October 2026 | WhatsApp pricing changes (2.9) | `[M]` |
| 4 November 2026 (v27.0) | `phone_otp_verification_type` on lead forms (2.3) | `[M]` |

Sources: F282–F285, F85, F170, F189, F182, F329; F330–F337, F12, F338–F350, F13, F351–F363, F303, F364–F374, F320, F375–F385, F226, F386–F388; F389–F406, F269, F407–F416, F272, F417–F426, F273, F427–F436, F274, F437–F445, F275, F446–F454, F276, F455–F463, F277, F464–F471, F278, F472–F479, F279, F480–F487, F323, F488–F511.

### 2.14 Retrieving and routing leads

The table of ways to get leads out of Meta in 2.3 lists four: download, CRM integration, webhook and bulk read. This section explains the two routes that need code: the webhook and the Graph API read. Meta's Graph API is its programming interface.

**The two terms.** A [**leadgen webhook**](14-glossary.md#leadgen-webhook) is, in plain words, a message Meta's servers send to your server the moment someone submits a lead form, so that you do not have to keep asking whether anything new arrived. Precisely, it is a notification for the `leadgen` field of a Page subscription, sent when a lead is created; the `leadgen_id` it carries is then used to fetch the lead's data `[M]`.

[**Lead retrieval**](14-glossary.md#lead-retrieval) is, in plain words, getting the answers a person gave. Precisely, it is a Graph API read of a lead (or of all leads for a form) using the `leadgen_id`, which needs the `leads_retrieval` permission `[M]`.

The `leadgen_id` is the same 15 to 17 digit Meta lead ID defined in the key terms; it is also what the CRM integration uses as its highest-priority matching field, so storing it in your CRM serves both routes `[M]`.

**Webhook route or bulk read.** The webhook is sent when a lead is created, and the `leadgen_id` in it is used to fetch the lead's data `[M]`. Real-time lead webhook pings can be delayed by up to a few minutes `[M]`. Meta's guidance on choosing `[M]`:

| Route | Use it when | Needs |
|---|---|---|
| Webhook, then fetch by `leadgen_id` | You need frequent or near-real-time updates | A Page that has installed an app configured for webhooks; the `pages_manage_metadata` permission (required only for webhooks); a long-lived Page access token for continuous fetching |
| Bulk read | You fetch leads a few times a day | The `leads_retrieval` permission and a token; time filters (below) |

Partners that send CRM events are told to use a webhook or a Graph API bulk read to find the `lead_id` `[M]`. A third route needs no code: a CRM connector such as Zapier, where a test trigger pulls in a lead from Meta and displays the Lead ID, and the setup asks you to connect the ad account and pick the Page and lead forms `[M]`.

**Setting up a leadgen webhook, step by step.** Meta's quickstart uses the Graph API Explorer (a Meta developer tool for sending test requests) `[M]`:

1. **Get a user token with the right permission.** In Graph API Explorer, Get User Access Token with `pages_manage_metadata` exchanges the app token for a User access token carrying that permission.
2. **Turn it into a Page token.** After Get Token, selecting your Page exchanges the User token for a Page access token. The Page token must be requested by a person who can perform the ADVERTISE task on the Page.
3. **Check what is installed.** A GET to the Page's `subscribed_apps` edge returns an empty data set if no apps are installed on the Page.
4. **Install the app and subscribe to leadgen.** Send a POST to the Page's `subscribed_apps` edge using the Page access token. In Explorer, replace the default query with the Page id followed by `/subscribed_apps?subscribed_fields=leadgen`.
5. **Receive and fetch.** When a lead is created your endpoint receives the `leadgen` notification; use its `leadgen_id` to fetch the lead.

Two reasons no notification arrives `[M]`: the Page has not installed the app configured for webhooks, or the Page has disabled the App platform in its App Settings.

**Permissions, tokens and app status.**

| What you want to read | Token and permissions Meta lists `[M]` |
|---|---|
| Lead data and ad-level data together | A token from a person who can advertise on the Page, plus `ads_management`, `leads_retrieval`, `pages_show_list`, `pages_read_engagement` and `pages_manage_ads` |
| Ad-level fields only | A Page or User token from a person who can advertise on the ad account and the Page, plus `ads_management`, `pages_read_engagement` and `pages_show_list` |
| Leads | `leads_retrieval` |
| Webhooks | `pages_manage_metadata`, in addition |

Reading lead data also requires Page Admin access or flexible permissions, as the developer page states `[M]`. To retrieve lead data, the app must request `leads_retrieval` and `pages_manage_ads` in App Review, and after approval Business Verification must be completed `[M]`. An app in Development mode cannot retrieve leads, and for testing, Development-mode app users see only leads submitted by someone with a role in the same app `[M]`.

**Token type.** Page access tokens are recommended for lead ads because they are rate-limited by active users on the Page, while user access tokens are rate-limited by active users on the app, usually just one for a lead-ad integration `[M]`. Use a long-lived Page token for continuous webhook fetching, but note that token lifetimes can change without warning or expire early, so build the integration to detect a token error and re-authorise rather than assume a fixed expiry `[M]` `[I]`. Meta's other page, which says a Page or User token works, is the conflict recorded in 2.3 and in section 5.

The rate limit per Page is as stated in 2.3 (200 × 24 × leads created in the past 90 days, per 24 hours); the worked example there applies.

**Reading leads: time filters and what the result contains.**

- Lead filter timestamps must be Unix timestamps (seconds since 1 January 1970, UTC). The filter operator must be LESS_THAN, GREATER_THAN or GREATER_THAN_OR_EQUAL `[M]`.
- If `from_date` is missing or earlier than the form's creation, the form creation time is used. If `to_date` is missing or later than now, the current time is used `[M]`.
- Worked example `[I]`: 1 December 2026 00:00 UTC is 1796083200 and 2 December 2026 00:00 UTC is 1796169600. A filter of GREATER_THAN_OR_EQUAL 1796083200 combined with LESS_THAN 1796169600 selects leads created on 1 December 2026 UTC and no others, so two daily reads never overlap or leave a gap.
- A form can be reused across ads, so reading leads by form can return far more leads than a single ad `[M]`.
- Leads can lack Ad IDs or Adgroup IDs when the person requesting them lacks advertiser privileges on the Ad Account `[M]`. This is why the token must come from a person who can advertise.
- Answers to an optional custom disclaimer checkbox are not in `field_data`; read them with the `custom_disclaimer_responses` field `[M]`.

**Where each lead's ID must be stored.** Each Salesforce lead must store its Meta lead ID, 15 to 17 digits `[M]`. Whichever route you use to fetch leads, write the `leadgen_id` into the CRM record on arrival; without it the CRM events in section 2.5 cannot be matched to the lead `[I]`.

Sources: F622, F642, F643, F647, F650–F652, F670, F672, F743, F746, F747, F778, F799, F813–F818, F891–F894, F906–F920

## 3. Practitioner evidence

Every row in this section is `[P]` (named practitioner, agency or vendor).

Nearly all public evidence on leads comes from vendors, agencies and single accounts. Almost none shows spend, period and design together, and several figures are repeated from one original without a link. Read each row for its conditions before using the number. "Vendor" means the source sells a tool or service.

### 3.1 Instant forms against website forms, and lead quality

The only controlled public test found shows equal quality and a large difference in volume; Meta's own 2023 comparison and several vendor summaries point the other way or give no data.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Jon Loomer, published 6 May 2024 | Instant form: 392 leads, USD 801.26 spend, USD 2.04 per lead. Website landing page: 238 leads, USD 897.78, USD 3.77 per lead. Quality (a click on at least one link in the lead-magnet emails): 114 of 392 (29.1%) against 69 of 238 (29.0%). Cost per quality lead USD 7.03 against 13.01. The cost gap came from volume | One lead magnet, same ads with three text variants, US, UK, Canada and Australia, Advantage+ audience and placements. Quality defined as an email click because purchases were too rare. He used the CRM for lead counts (the CRM and Ads Manager counts did not match exactly) and Ads Manager for spend | Agrees with 2.3: the in-app form adds submissions without lowering this quality measure. One account; one niche |
| Loomer, interim report (same test) | About 500 leads: instant forms gave more leads at lower cost, quality about 25% for both | Superseded by the final test | Same direction |
| Loomer, same article | Decision rule for calling the test: at least 100 quality leads, about USD 2,000, at least two weeks after the lead before judging it | Own rule of thumb | Adds a method for 2.6 |
| Social Media Examiner, 4 September 2023 | The default goal was Maximise number of leads; recommends the conversion-leads goal for high-intent prospects; manual placements if a placement gives low-quality leads; says Meta told it conditional logic may raise cost per lead | Trade article; secondhand statements from Meta | Agrees with 2.6 trade-offs |
| leadgen-economy blog (unsourced) | Form conversion 7–9% against 4–8% for landing pages; valid phone 75–85% against 90–95%; "qualified" 15–30% against 35–55%; invalid data 10–20% against 3–8%; Higher intent cuts volume 10–20% and raises quality 20–30%; each extra question cuts completion 10–15% | No data source named; low confidence | Direction agrees with 2.6; the numbers should not be relied on |
| Groas, 1 November 2026 | Instant forms usually win cost per lead; landing pages often win cost per qualified lead and cost per sale | Illustrative, second-hand | Consistent with the arithmetic in 2.1, not evidence for it |
| Polygraph (fraud vendor) | Advantage+ lead ads can be filled by bots because Meta places ads on Audience Network, and Meta counts bot-filled forms as valid leads | No measured fake-lead rate; vendor bias; low confidence | Not confirmed by any Meta page |

**Lead ads against landing pages: how to run the comparison.** Vendor advice on choosing between lead ads and a landing page is opinion with no test data behind it; the one new data point is a click-through-rate benchmark. The advice is useful mainly for how to set up a fair test, and Meta's own statement about modelled columns limits how far the "cost per qualified lead" advice can be trusted when one side is an instant form.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Madgicx (vendor), updated 12 November 2026 | When unsure, run lead ads and a landing page with the same offer and audience and compare cost per qualified lead | Opinion; no test data shown | Meta's Help Centre says the Qualified leads and Cost per qualified lead columns are partly modelled estimates for instant-form leads on the conversion-leads goal, and advises using cost per lead for A/B tests. Both statements hold in their own scope: the vendor's advice fits when both routes feed real outcomes from your own CRM; Meta's caution applies to the columns Ads Manager shows for instant forms. A landing-page side counted from your CRM and an instant-form side read from partly modelled columns are not counted the same way `[I]` |
| Madgicx, 12 November 2026 | For low-friction offers (a quote request, free guide, webinar seat, sample) try lead ads first | Opinion | Not addressed by Meta's pages |
| Madgicx, 12 November 2026 | Split the budget evenly and run both routes at the same time | Opinion | Partly matches Meta's general A/B test advice (same period, comparable audiences) |
| Madgicx, 12 November 2026 | The landing-page form should ask the same questions as the lead form | Opinion | Not addressed by Meta; it removes form length as a second difference between the routes `[I]` |
| WordStream (LocaliQ) account data, 14 September 2026 | Facebook leads-campaign click-through rate rose in 9 of 15 industries compared with the prior-year sample | US leads campaigns; compared with a 2024 sample; no figures per industry in the facts used | Not addressed by Meta |

**Form design: volume, quality and verification.** Practitioner figures on form design are thin and each comes from a single source or a single case. They agree with the direction in 2.3 (more effort per form, fewer but better leads) but cannot be turned into expected percentages for another account.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| adsuploader (vendor), 20 June 2026 | Switching an instant form to Higher intent typically cuts total leads by about 20% to 30% | Author's estimate; no sample, period or vertical | Agrees with Meta that Higher intent trades volume for intent. Another unsourced blog, recorded earlier in this section, says 10% to 20%; the two estimates differ and neither has a method |
| Meta case study as relayed by a vendor blog | SMS phone verification on instant forms cut invalid phone numbers by 45% for one Dubai real-estate firm (The First Group); its quality conversion rate rose 11% | One company; period not given | Consistent with Meta offering phone verification as a quality tool; shows effect for one advertiser only, which is why section 5 lists the effect of each tool as unknown |
| CXL test relayed by a vendor blog | Cutting a form from 9 fields to 6 lowered conversions by 14%, while rewriting the labels on all 9 fields raised them by 19.2% | Sample and period not given; not specific to Meta | Meta advises fewer questions for volume. This test shows label wording can matter more than field count; it is not a Meta lead-form test |
| Madgicx (vendor), 12 November 2026 | If no one calls a lead within one day, the speed advantage of an easy form is lost | Opinion | Not addressed by Meta; consistent with 2.11 |

Sources: F512, F94, F4, F513–F517, F15, F518, F172, F519; F318; F636, F659–F663; F705, F707–F709

### 3.2 Conversion leads with a CRM

Four sources repeat one headline, about 21% lower cost per quality lead; none of them links to it, but it is on Meta's Help page "About performance goals for lead ads" (undated, no method), while Meta's newer post gives 15%.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Make (vendor), article of 25 June 2026 | Conversions API for CRM with the conversion-leads goal: average 21% lower cost per quality lead than the standard Leads goal. Aim for at least 50 leads a week through CRM events, optimise a stage reached by 10% to 30% of leads within 28 days (attributed to Meta). Lead ID is the most reliable identifier, then phone and email, then click and browser IDs for website-sourced leads. Switch the Ads Manager goal to Conversion Leads once live | A/B test of 1,031 advertisers, 28 July to 11 August 2025; "quality lead" undefined; Meta page not linked | Meta's pages give 15% (2.12) and a 1% to 40% band; the 10%–30% and 50 a week are not on a Meta page read |
| Click Here (agency), 30 March 2026 | Meta reported 15% lower cost per quality lead for instant-form campaigns with CRM through the Conversions API; CRM setup needs its own setup separate from web Conversions API | Agency citing Meta | Agrees with Meta's April 2024 figure |
| LeadsBridge (vendor), 12 October 2026 | The goal works only with instant forms; needs 200 leads a month, daily uploads, a stage within 28 days at 1% to 40%; start once lead volume is steady, learning usually 2 to 4 weeks, avoid big changes; in Meta's tests advertisers paid about 21% less per quality lead, cost per lead may rise while cost per customer falls | Vendor; repeats the figure above | Agrees with the requirements table; the claim "CPL may rise" follows from 2.1 |
| Zapier (vendor), 3 June 2026 | Needs three baseline events (new lead, a funnel event such as appointment booked, a purchase event); Meta's attribution window for quality events is 28 days; a stage should be completed by about one-third to one-half of leads and about 5% gives too little data; 21% lower on instant forms and 9.5% lower on website-form campaigns (both attributed to Meta, no link; both are on Meta's lead-goals Help page); leave `event_time` blank in the Zap, check match rate and error rate twice a week | Vendor | The one-third to one-half figure conflicts with Meta's 1% to 40% band; the 9.5% website-form figure is the only evidence of the website route |
| Groas, 1 November 2026 | Restates 21% and 9.5% citing Zapier | Not new evidence | |
| Spur (vendor), House Hunt case, India real estate, Instagram direct message (DM) ads | Before: 3,800 conversations for Rs 126,000 gave 840 quality leads. After the business qualified leads in chat and sent a LeadSubmitted event through the Conversions API per qualified lead: a lead-optimised ad set ran 14 days with the same geography and audience, Rs 117,600 for 3,250 conversations and 1,200 quality leads, about Rs 98 per quality lead against about Rs 150 before (about one-third lower) | One account, two periods, no holdout | Shows the 2.9 mechanism (send the deeper event); arithmetic check: 126,000 ÷ 840 = Rs 150; 117,600 ÷ 1,200 = Rs 98 |
| Make, citing a 2022 Meta study | Raising Event Match Quality from 5.0 to 7.0 gave 33% to 82% more incremental conversions | The study covered purchases and subscriptions, not lead events; not verified | Relevant to match quality in [02-signals](02-signals.md), not shown for leads |

**Volume rule and integration time.**

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor blog, undated, late 2025 change | Meta removed the minimum monthly lead volume for lead campaigns | Date approximate; stated by the author, not independently checked | Contradicts the partner guide's advice to choose advertisers with at least 200 leads a month. The guide says "choose" (a selection rule for partners), so the two may differ in scope: partner onboarding advice against an advertiser eligibility rule. The planning figure stays 200; this is a second report of the removal, not an official statement `[I]` |
| Vendor blog, 2026 | The qualified-leads goal needs a CRM integration through the Conversions API for new campaigns from April 2026, and existing campaigns lose it from August 2026 | As stated by the author, quoting the platform | Agrees with Meta's page notice recorded in 2.5 and 2.13 |

Meta's partner guide gives time estimates: partner-side integration may take about 3 to 7 weeks, and after integration, onboarding an advertiser to fully optimised conversion-leads campaigns may take 3 to 4 weeks `[M]`. The second number matches the learning figures in 2.5. Changing datasets after integration starts a new integration and restarts learning `[M]`.

Sources: F631, F637, F840, F841, F844, F845, F946

### 3.3 Advantage+ leads

The evidence is one vendor's hotel test, one practitioner's quality-blind observations and a trade report of Meta's figures; none gives spend, control design and quality data together.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| ADDITIVE (agency), 4 June 2026 | Hotel lead generation, 25 clients: Advantage+ lead campaigns averaged 20% more leads, 17% lower cost per lead, 48% more impressions and 10% more clicks than the agency's previous strategy | No spend, period, control design or baseline; no quality data | Shows cheaper leads, silent on quality |
| Jon Loomer | Advantage+ leads often produce low-quality leads because the algorithm seeks the most leads within budget; budget concentrated on cheap leads from people 65 and over; unconvinced by Meta's claimed 10% lower cost per qualified lead | Own campaigns, no numbers | Matches the mechanism in 2.7; disagrees with Meta's average |
| Trade press, October 2025 | Meta's figures: 14% lower cost per lead, 10% lower cost per qualified lead; Advantage+ leads available globally | Meta figures as reported | See 2.12 |

Sources: F520, F521, F181, F323, F324.

### 3.4 Click-to-message

No independent benchmark for click-to-WhatsApp or click-to-Messenger costs was found; Meta's case pages and vendor summaries are the whole evidence.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Spur (vendor), 1 October 2026 | Four brands that moved from conversation to purchase optimisation: cost per purchase fell 21% to 79% in the three that reported cost; no independent public benchmark for cost per conversation or click-through rate exists; recommends a minimum of 14 days per A/B arm against Meta's 7; options differ by app (WhatsApp against Instagram DM), so check the metric on each ad | Vendor; the underlying Meta case pages are in 2.12 | Adds a longer test length; agrees that eligibility differs by app |
| Message Central (vendor, Brazil), 20 May 2026 | Click-to-WhatsApp converts 3 to 5 times better than landing-page ads and costs 40% to 60% less per qualified lead; vendor-estimated 2026 cost per conversation by sector (BRL 3–8 fashion and beauty to 15–40 real estate); says Meta bills per conversation with a 24-hour window | No sources; low confidence | The billing statement is out of date (2.9) |
| A vendor guide | EUR 1.50 to 8.00 per conversation by industry | No sample | Not usable as a benchmark |

**WhatsApp pricing and set-up advice from a vendor.** The Kanal article of 23 October 2026 is a practitioner post that gives its own reading of Meta's pricing documents and adds opinions.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Kanal (practitioner), 23 October 2026 | From 1 October 2026, service replies beyond 1,000 free per business phone number each month cost the utility rate | Author's reading of Meta's pricing documents read 23 October 2026; region not stated | Agrees with the 1,000 free in 2.9 and adds the rate class |
| Kanal | Example for a French number: marketing message $0.0859 and utility message $0.0300, effective 1 October 2026 | One country; rates as quoted by the author | Rates differ by country and category; this is one example. For a conversation of 1,000 marketing messages at that rate the cost would be 1,000 × $0.0859 = $85.90 `[I]` |
| Kanal | A chat started from a click-to-WhatsApp ad on the Android or iOS app opens a free entry-point window in which replies inside 24 hours are not charged. Elsewhere the same article reads the window as lasting up to 7 days | Applies only to chats started from the Android or iOS app | Section 2.9 (from Meta's pricing documentation) says up to 7 days. The article states both 24 hours and 7 days; the facts do not reconcile them. Use the 7 days in 2.9 and read the current pricing page |
| Kanal | Start a click-to-WhatsApp campaign on the Engagement objective and move to Sales once the pixel sends purchase events | Opinion; no test data | Consistent with the creator evidence in section 4; Meta's pages say objective choices differ by goal and 2.9 says to check on screen |
| Kanal | Start the welcome flow with three messages and then test variants against that baseline. A 10-message welcome sequence pushes new contacts to block or opt out | Opinion; no test data | Consistent with Meta's advice to give an opt-out and expect blocks, and with the Automated chat advice of six questions or fewer in 2.9; not a Meta number |
| Kanal | Set a daily budget per ad set and hold it until the ad set leaves the learning phase | Opinion; no figures | Partly matches the advice to run at least 7 days with a competitive budget |

Sources: F522–F527; F633–F635, F790, F791, F950–F952

### 3.5 Call ads

One 2021 agency test with one client is the only practitioner call-ad evidence here, and it predates the 60-second optimisation.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Search Engine Journal (Sean Johnston), 26 January 2022 | A 2021 agency test with one client: an average form lead about USD 100 against about USD 4 for an inbound call; about 50% of calls did not reach the phone menu and about 15% reached a sales representative; reps qualified those calls at twice the rate of form leads; cost per net qualified lead about equal to form leads; kept on a limited basis | One client, small budget, no control, 2021 interface | Shows that a cheap call is not a qualified call; predates the 60-second optimisation |
| Same author | Advice: a dedicated monitored line with a script; call tracking (Invoca, CallRail); phone as retargeting-only for leads not yet contacted; lifetime budgets with "Run ads on a schedule" | 2022 | Agrees with 2.10 |

Sources: F313–F317.

### 3.6 Follow-up speed

These studies measure how fast firms respond, not how lead conversion changes with speed; none is a Meta study.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Workato (vendor), 19 March 2026 | Of 114 business-to-business (B2B) companies tested with demo requests, fewer than 1% answered within 5 minutes; 31% replied by phone (average 14 hours 29 minutes); average reply by email 11 hours 54 minutes; firms using lead-routing tools averaged 3 hours 32 minutes against nearly 13 hours | Not Meta lead ads; measures response time, not conversion | Shows how slow typical follow-up is |
| Workato citing a Harvard Business Review study | Odds of qualifying a lead fall by 400% when response goes from 5 to 10 minutes (15,000 leads, 100,000 call attempts) | Second-hand, not checked | |
| leadgen-economy | The widely quoted figure of 391% from a 2010 vendor study (1 minute against 2) | Not verified | |
| Groas citing lead365 (India), 1 November 2026 | Contact rates near 80% within five minutes, about 15% after four hours | Second-hand, source unread | Different metric from Workato; not comparable |
| Adamigo (vendor) | Fast follow-up within five minutes significantly improves conversion | No data | |

**New figures and cautions relayed by vendors.**

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor blog (adsuploader), 20 June 2026 | Run 5 to 10 creative variations per campaign and cut the losing ones quickly | Author's recommendation; no test data | Not addressed by Meta's pages used |
| Same blog | Follow up with a lead within five minutes; it matters more than the lead's cost | Author's view, citing unnamed research | Not addressed by Meta; 2.11 records that no Meta or primary study was read |
| Same blog | Meta models some conversions rather than counting each one, because of iOS privacy limits and SKAdNetwork (Apple's attribution framework), so reported cost per lead can include estimated leads | Author's description; no date of change | Partly agrees with Meta's Help Centre, which says its Qualified leads and Cost per qualified lead columns are partly modelled for instant-form leads |
| Madgicx (vendor), 12 November 2026 | A short prefilled lead form can produce many cheap leads, some of which never answer the phone | Opinion; no data | Agrees with the trade-off between volume and effort in 2.3 |
| Vendor blog (creatify), 2026 | NCSolutions' analysis of nearly 450 sales-effect studies found creative accounted for 49% of the sales lift from advertising, against 11% for targeting | Consumer-goods campaigns on TV and digital; not Meta-only | Not addressed by Meta; of limited use for lead campaigns |
| Same blog | A 2011 Harvard Business Review study found companies that contacted a lead within an hour were nearly 7 times more likely to qualify it | Old, second-hand, not Meta-specific | Adds a figure beside the second-hand Harvard citation in the rows above; the one above is a different figure |
| Same blog | In a Workato test of 114 B2B companies, only 1 sent a personalised email within 5 minutes, none called within 5 minutes, and the average email reply took almost 12 hours | Not Meta-specific | Agrees with the Workato row above (11 hours 54 minutes); adds that none called within 5 minutes |
| Same blog | Ads Manager can label an ad as creative fatigue or creative limited when its cost per result rises above its earlier level | Interface behaviour as described by the author | Not on the Meta pages used; check the label on screen |
| Vendor (Kanal), 23 October 2026 | Certain messaging metrics are unavailable for ads delivered to and from Europe, Japan and South Korea | Author cites Meta help page | Agrees with 2.9 and with the help page, which also names campaigns and organic messaging features as unavailable there |

Sources: F528–F531; F627, F632, F801–F803, F810, F811, F947–F949

### 3.7 Cost per lead benchmarks

Benchmarks are vendor panels with different samples and periods. Several figures from different vendors match to the cent, which suggests one origin. Never treat one of them as the benchmark for an account. These are averages, not tests, so they have no "how it relates to section 2" column; read each against the arithmetic in section 2.1.

| Who and when | What they found | Conditions |
|---|---|---|
| WordStream 2026, as summarised by TechWyse, 15 September 2026 | Lead campaigns: click-through rate 2.70%, CPC (cost per click) USD 1.80, conversion rate 8.54%, cost per lead USD 27.39 (down 0.98%); cost per lead by industry from USD 13.74 (real estate) to USD 61.56 (dentists and dental services) | 452 lead campaigns, some industry samples as few as 4; WordStream was not read; the summary contradicts itself on the conversion-rate direction (about +11% in the introduction, -0.98% in the section) and shows a period ending in 2028 |
| Focus Digital (agency), 21 August 2026 | Average cost per lead (USD) by industry: legal 72.40, B2B SaaS (software as a service) 63.40, financial services 58.70, real estate 51.90, home services 45.50, healthcare 41.60, automotive 39.10, hospitality 37.20, education 34.85, retail 31.95, e-commerce 27.25, nonprofit 22.80. By format: lead form 34.10, video 45.80, carousel 41.50, single image 38.60, Instant Experience 49.70 | 138 North American Meta campaigns, 3 March to 21 June 2026; campaigns under 50 conversions excluded |
| Adamigo (vendor), 15 March 2026 | Several of the same industry figures as Focus Digital; real estate by market tier (Tier 1 USD 35–65, Tier 2 20–45, Tier 3 8–20) | Likely not independent of the above |
| leadgen-economy, 20 November 2025 | Average lead-ad cost per lead USD 27.66 in early 2025, up 21% year on year; landing-page cost per lead USD 35–55 | No source named; low confidence. The 2025 WordStream (LocaliQ) benchmark, quoted by a vendor blog, gives the same USD 27.66 (below) |
| Clay (vendor), 26 February 2026 | Cost per lead from USD 250 to 25 on LinkedIn and about USD 10 on Meta after CRM-synced exclusions and enriched lookalikes | No test design |

**What a lead costs in 2025 and 2026.** The new benchmarks disagree at the edges (the cheapest and dearest industry differ by source and year), and vendor panels share origins (see the rows above). Read them as ranges, never as a target for one account.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| WordStream (LocaliQ) 2026 Facebook benchmark, as relayed by a vendor blog | Average cost per lead for lead campaigns $27.39, down from $27.66 a year earlier. By industry, median cost per lead from $12.30 (career and employment) to $61.56 (dentists) | US campaigns, April 2025 to June 2026; medians | The WordStream 2026 row above gives the same $27.39 and $61.56 but names real estate at $13.74 as the cheapest. The two relays of the same benchmark disagree on the low end ($12.30 against $13.74); neither the benchmark nor Meta's pages were read directly |
| WordStream (LocaliQ) 2025 edition, quoted by a vendor blog, 20 June 2026 | Average Facebook cost per lead $27.66 across industries, up 21% year over year (from $22.87, per a second vendor blog) | 2025 cross-industry data, reported September 2025 | Gives the benchmark origin of the $27.66 in the leadgen-economy row above, which names no source. 27.66 ÷ 22.87 is 1.21, so "up 21%" is consistent `[I]` |
| The same 2025 benchmark as summarised by the same vendor | Cost per lead from about $3 (restaurants) to $77 (dentists) | Summary by the author; not an own test | Not addressed by Meta. Compare with the 2026 figures above: dentists $77 in the 2025 summary against $61.56 in the 2026 edition, which reads as a fall, but the two summaries may use different statistics `[I]` |
| One unnamed analysis of 138 Facebook campaigns, quoted by a vendor blog | Instant lead form had the lowest cost per lead of the formats compared. Average cost per lead $33.15 for bottom-of-funnel, $42.25 for mid-funnel and $51.40 for top-of-funnel campaigns | Period and vertical not stated. The Focus Digital row above records a 138-campaign North American analysis with a lead-form cost of $34.10; the two may be the same data, but the pages do not say | Agrees with Meta's description that instant forms produce more submissions per click; the funnel-stage split is not addressed by Meta |
| Community threads, quoted by a vendor blog | Cost per lead from $16 for a niche pond-digging business to $5 to $7 for home-services accounts in good months | Anecdotes; no sample, period or region | Shows spread, not a norm |
| Meta's average price per ad (vendor relay) | Up 14% year over year in the third quarter of 2026, after 12% in each of the two prior quarters | Quarter-level; the blog does not give the method | Not addressed by Meta's pages used. If the price of reaching a person rises 14% and the share of impressions that become leads is unchanged, cost per lead rises by the same 14% `[I]` |
| Triple Whale account data, relayed by a vendor blog | Meta CPMs (cost per thousand impressions) averaged $22.26 over Black Friday and Cyber Monday 2025, against $14.19 across full-year 2025 | More than 33,000 e-commerce shops; region not stated; sales, not lead, accounts | $22.26 ÷ $14.19 is 1.57, a 57% rise `[I]`. Not addressed by Meta; a lead account that runs through the same weeks competes in the same auctions `[I]` |
| Meta figure relayed by a vendor blog | In the first week of January 2025, CPM and cost per qualified lead were about 25% and 26% lower than in early October 2024 for qualified-lead campaigns | First week of each month; Meta's figures as cited | A comparison between two seasons, not the effect of any feature. |
| Madgicx (vendor), 12 November 2026 | Cost per qualified lead or cost per booked call, not cost per lead, should decide between lead ads and a landing page | Opinion; no test data | Contradicts Meta's own advice only in part: Meta advises cost per lead for A/B tests because its qualified columns for instant forms are partly modelled. The two are scoped differently, as described in section 2.2 |
| Madgicx, 12 November 2026 | Test a landing page for considered purchases such as high-ticket services or courses. Define what counts as qualified in writing before the test (budget, location, timeline filters). Follow up both groups at the same speed, or the test measures the sales team instead of the route. Check the form is visible without scrolling on a phone | Opinion | Not addressed by Meta; the follow-up rule removes a known confounder `[I]` |

**Setting a ceiling on cost per lead.** A vendor blog gives a formula: the maximum affordable cost per lead equals your target ad cost per customer multiplied by your lead-to-customer rate (the share of leads that become customers). Its worked example: with $600 of ad cost allowed per customer, a 1-in-10 close rate allows up to $600 × 0.10 = $60 per lead, and a 1-in-30 close rate drops that to about $600 ÷ 30 = $20 `[P]`. The arithmetic is correct; the target ad cost per customer is your own decision, and the formula says nothing about whether your leads can be bought at that price. The same blog's rough arithmetic for volume: at a $30 cost per lead, about 50 optimisation events a week per ad set needs roughly 50 × $30 = $1,500 a week per ad set `[P]`. This uses the learning threshold of about 50 events in 7 days from Meta's pages; the vendor presents the threshold as Meta's and the pages agree.

Sources: F512, F94, F4, F532, F520, F513, F521, F181, F533, F534, F149, F150, F535–F538, F151, F313–F315, F514–F517, F539–F542, F5, F152–F156, F158–F162, F15, F171, F543–F545, F518, F172, F528, F529, F323–F328, F280, F281, F526, F527, F546–F549, F530, F519, F550, F531, F551, F552, F316, F317, F553, F523–F525; F554; F629, F630, F714–F719, F721, F804, F807, F808, F953–F956; F805, F806, F809, F945

## 4. Field hypotheses (untested)

Each row is a hypothesis to test in your own account, not advice.

### 4.1 Social posts and creator videos `[S]`

| Who and when | Claim | How to test | Relation to Meta's statements |
|---|---|---|---|
| Creator video, 2026 | The Higher intent setting requires phone OTP verification to filter leads | Create one form with Higher intent and read its settings for a verification requirement | Contradicts Meta's pages: Higher intent adds a review screen; phone verification is a separate tool |
| Creator, 2026 | Website lead submissions generally give higher quality than instant forms | Run Loomer's design: same ad, same offer, one instant form and one landing page, measure a downstream event after at least two weeks | Contradicted by the one controlled test (equal quality, section 3) |
| Creator, 2026 | Include at least one typed short-answer question because typing slows people from fast to deliberate thinking | Split-test a form with and without a short-answer question; compare cost per qualified lead | Meta advises limiting short-answer questions; silent on this effect |
| Creator, 2026 | Add a conditional question (for example "Are you a homeowner?") so that "No" leads to a non-lead end page and "Yes" to a booking prompt | Compare qualified-lead rate and cost per lead with and without | Matches Meta's description of conditional logic; the effect size is unstated |
| Creator and a social post, 2026 | Turn off the Multi-Advertiser Ads setting at ad level because it can turn an exclusive lead into a shared one | Check the setting in Ads Manager; compare lead exclusivity in downloads | No Meta page read describes the setting |
| Creator, 2026 | B2B forms should require work emails; background images distract respondents; collect full name, email, phone and street address | A/B test each | Work email validation is a Meta tool; the rest is unaddressed |
| Creator, 2026 | The restricted form setting lets only ad viewers submit; open suits sharing | Compare organic leads in downloads | Matches Meta's description of the Sharing setting |
| Creators and Threads posts, 2026 | Sequenced events: optimise for a lead who later schedules a call, or a registration followed by a purchase; keeps volume while raising quality | If your account shows the option, run it against the plain lead goal | Not documented on a Meta page read (2.4) |
| Creator, August 2026 | A "preferred answers" setting for multiple-choice questions prioritises higher-quality leads without disqualifying anyone | If it appears in your account, test with a revenue question | A practitioner also saw it in a test; no Meta page read |
| Creators, 2026 | Send only ideal-client outcomes back to Meta; feeding unqualified leads back makes the system deliver more poor leads | Compare two event definitions for the same stage | Consistent with the mechanism in 2.1 and 2.5 |
| Creators, 2026 | One or two qualified events a day beat 50 weekly low-quality conversions; with USD 20–50 a day or a 30–90 day sales cycle use qualified-lead optimisation; with USD 1,000+ a day and a cycle under 7 days sales optimisation is possible; qualified-call optimisation suits USD 100–1,000 a day | Compare event definitions at your own spend | Meta's documented rule is the stage within 28 days and 1%–40%; no Meta page gives spend bands |
| A social post, 2026 | Open on Lead, move to marketing-qualified and sales-qualified events as pipeline data arrives, because the proxy needs volume first | Stage the optimisation event as volume allows | Compatible with the volume requirements in 2.5 |
| A social post, 2026 | Upload three audiences (full target list, 1% lookalike from top tiers, 1% lookalike from closed-won) and keep sources separate | Compare delivery by source | See [05-audiences](05-audiences.md); Meta advises lookalikes from customers |
| Creators, 2026 | Call leads within 15 minutes or one hour; waiting three to five days ruins the probability | Compare conversion by time to first contact in your CRM | No Meta or primary study read (section 3) |
| Creators, 2026 | Switch to conversion-leads optimisation after 200 monthly leads | Track monthly lead count | Agrees with the 200-a-month figure on Meta's pages |
| Creators, 2026 | For WhatsApp purchase optimisation choose WhatsApp as the only destination; start with Engagement at low budgets and Sales to sell e-commerce products; daily budget = target cost per conversation × number of creatives (example USD 5 × 10 = USD 50); minimum about Rs 300 a day; two copies per ad; three creative variations per ad set | Test each | Meta's Help Centre says Messenger only for the purchase goal; budget rules are not on a Meta page read (for budget arithmetic see [04-bidding-budget](04-bidding-budget.md)) |
| Creators, 2026 | Restricting ads to feeds raises cost; allowing all placements such as Reels lowers it (both claims appear, opposed) | A/B test placements | Meta recommends Advantage+ placements for lead ads |
| Creator, 2026 | A USD 100 daily budget for Advantage+ leads | Compare with the learning-phase budget arithmetic in [01-system-model](01-system-model.md), using your own cost per lead | Not a Meta recommendation read |
| A Threads post, 14 November 2025 | Click-to-WhatsApp website-button ads produce cheap clicks but few real conversations; Meta optimises for cost per result, not purchase value | Compare ad results with chat-to-sale rates | Consistent with 2.9 |
| A creator, 2026 | Meta's native website event matching for WhatsApp is not one-to-one | Compare reported and CRM-recorded WhatsApp events | Unaddressed on pages read |
| A merchant thread, February 2025 | Meta places some advertisers in sensitive categories that can block lower-funnel events including leads (Events Manager, Data sources, Settings, Manage event blocking); a custom event with a generic name is a workaround (disputed) | Check event blocking in Events Manager | See [13-policy-privacy](13-policy-privacy.md); using a workaround may breach policy |
| A single advertiser, 18 March 2025 | A broad-targeting test cut cost per lead from USD 50 to 32 and cost per sales call from USD 325 to 145 | Repeat with a holdout | One account, no spend or design |
| A small-business advertiser | About 200 instant-form fills in a month, none real; two-factor verification did not fix quality | Review the placement report for Audience Network; test verification tools | Commenters advised removing Audience Network and using a landing page; untested |
| Creator video on click-to-WhatsApp lead generation | Selecting the Leads objective lets you choose website, instant form, Messenger, Instagram or WhatsApp as the conversion location | Open a new Leads campaign and read the Conversion location list | Agrees with the conversion-location table in 2.2 |
| Same video | Choosing WhatsApp as the location sets the call-to-action button to Send WhatsApp Message and it stays that way | Create the ad set, then try to change the button in the ad | Not stated in the pages used; check on screen |
| Creator video on creating a WhatsApp campaign | At ad-set level the conversion location must keep Message destination selected for messaging campaigns | Create a campaign and read the Conversion section | Agrees with the description of messaging locations in 2.9 |
| Creator video on click-to-WhatsApp | Conversion points send lead-qualification or purchase data, such as cart messages within 7 days, back to Meta | Check which events appear under your WhatsApp Business events setting | Partly matches 2.9: WhatsApp lead eligibility looks at events within 7 days of the click |
| Creator video on the insurance special ad category | Generic final-expense lead ads offering $50,000 of burial coverage with no branding bring worse leads than customised, branded ads (the creator's account data) | Run a branded and an unbranded version, same form, and compare cost per qualified lead | Not addressed by Meta |
| Same video | Final-expense lead ads first deliver to younger people, then shift mostly to people 60 and over over several weeks | Read the age breakdown weekly for the first month | Not addressed by Meta |
| Creator video for insurance agents | Lead forms under a special ad category may collect name, email, phone number, state and custom questions | Build a form under the category and read what the form builder offers | Partly matches Meta's restrictions in section 2.2; the allowed list itself is not on the pages used |
| Same video | Such forms explicitly prohibit requests for zip code, gender, age or birthday and relationship status | Read the form builder warnings | Matches the prohibited items in section 2.2 for age, gender and relationship status; zip code corresponds to Meta's prohibited postcode |
| Same video | Putting a zip code field inside the form causes ad rejections | Submit a form with and without it | Consistent with the postcode ban |
| Same video | A zip code or other restricted demographic may be requested only after redirecting the person off Meta's platform | Check Meta's policy text for the category; leads collected elsewhere are subject to other rules | Not stated by Meta in the pages used; do not rely on it without reading the policy |
| Creator video: How to run Click to WhatsApp ads and 5X your leads (own test) | Click to WhatsApp ads gave 5 times as many quality leads as landing-page ads at the same budget | Run both routes with one budget, count qualified leads from your own records | Not a Meta result; one creator's test with no design given. Compare Meta's own figures in section 2.12 |
| Same video and one other | Radius location targeting for click-to-WhatsApp supports radii from 1 km to 80 km | Open the location control and read the radius limits | Not stated on the pages used |
| Creator video: How to create a WhatsApp message campaign | WhatsApp campaigns are set up under the Engagement objective using manual engagement setup | Create a campaign and read the setup | Agrees with the note in 2.9 that Engagement is one of the offered objectives |
| Same video | Connecting a Facebook Page automatically includes its linked messaging destinations (Messenger, Instagram, WhatsApp) | Create the ad set and read the destination checkboxes | Partly matches the multiple-destinations row in 2.9 |
| Same video | WhatsApp ad creative needs primary text, a headline and the call to action Send Message | Check the creative form | Partly matches the best practice in 2.9 of Send message or Chat now |
| Same video | The performance goal for WhatsApp messaging campaigns is Maximum number of conversions | Read the goal list | 2.9 uses the label Conversations; the video's label may be an older name. Read the screen |
| Same video | To run WhatsApp-only ads, switch the conversion destination to manual and select only WhatsApp. Unchecking Reach more people likely to send you a message keeps delivery strictly inside the target location | Compare the delivery location report with the box on and off | Not stated on the pages used |
| Same video | Editing the chat template allows customising welcome messages, call-to-action buttons, prefilled questions and frequently asked questions. Meta Chat Builder can also set greetings, prefilled questions, FAQ answers and website or call buttons | Open the template editor and compare | Partly matches the Start conversations and icebreaker description in 2.9 |
| Creator video: Click-to-WhatsApp ads tutorial | Running WhatsApp campaigns requires a WhatsApp Business account; a personal account raises the risk of a ban. The business number must be connected to the Facebook business Page to avoid verification errors. Trying to connect a personal account triggers a Meta recommendation to install WhatsApp Business and migrate chats | Try to connect each account type to a test Page | Partly matches Meta's rule that the number be connected to a Page or business portfolio; the ban claim is unconfirmed |
| Creator video: How to use Click to WhatsApp ads (Interact tool) | Connecting a third-party tool needs permissions for Pages, Business Manager accounts and Instagram accounts. The WhatsApp number linked to the tool must be the primary number on the Page. Instagram accounts must be professional or business accounts. Creating an ad account through the tool charges spend to the tool's wallet. A second video says setting up AiSensy needs Business Manager admin access, Page permissions and WhatsApp linking by one-time password | Follow the tool's own set-up on a test account | Mostly not stated on Meta's pages used; Meta's lead-ads page does say an Instagram account is required to run lead ads on Instagram (section 2.2) |
| Same Interact video | Click-to-WhatsApp campaigns allow Facebook and Instagram placements together, with single image, carousel and video formats. Autofill messages and icebreakers can trigger automated replies or attach chat workflows | Check placements and format options in the ad set | Agrees with the placements table in 2.9 |

Sources: F555–F560, F554, F561–F571; F572, F86, F573–F576, F185, F186, F577–F608; F513, F495, F502; F664–F669; F710–F712, F972; F792–F796, F812, F957–F971

### 4.2 Answers from AI (artificial intelligence) assistants `[A]`

These are answers from Meta's business assistant or an AI summary, not confirmed by a Meta page.

| Who and when | Claim | How to test | Relation to Meta's statements |
|---|---|---|---|
| Meta's business assistant, 30 November 2026 | Maximise value of conversions is supported for lead campaigns once event and value requirements are met | Look for the goal in Ads Manager for your location | Meta's requirements page does not mention leads |
| Meta's lead-goals Help page `[M]` | Lead value optimisation: at least 100 conversions in 14 days, 5 distinct values, a run of at least 3 weeks aiming for 50 or more a week | Check the goal's eligibility message | Agrees with the lead-goals page; the general page gives 100 events and 5 values in 14 days for website events |
| Same | Conversion leads works with website forms, but the combined "Website and instant forms" location supports only Maximise number of leads | Open the location and read the goals offered | Meta's developer pages say instant forms only; one Help Centre hub says both |
| Same | The 200-leads-a-month figure is still a recommendation, not a setting; below 200 the campaign can run but learning takes 2 to 4 weeks longer | Run a campaign below 200 and watch the learning status | A search snippet reported that Meta removed the minimum in October 2025; not read |
| Same | Messenger and Instagram Direct purchase optimisation needs 10 or more purchase events in 30 days; WhatsApp needs 10 or more within a prior 30 days | Read the eligibility message for your goal | Meta's Help Centre says more than 5 events in 30 days for Messenger |
| Same | Lead ID is 15 or 16 digits | | Meta's developer pages say 15 to 17 |
| Same | Phone verification and work email validation can reduce volume and raise cost per lead; work email blocks free personal domains | A/B test | Meta's pages do not state the effect |
| Same | Conditional logic disqualifies unfit leads automatically; conditional-logic non-leads do not trigger the Meta lead conversion event | Compare form submissions and Meta lead counts | Not on a Meta page read |
| Same | A good CRM stage is reached by a reasonable share of leads; a suggested event set is qualified lead, demo, booking, signed contract | Check against 2.5 | Compatible with the band and 28-day rule |
| Same | WhatsApp Orders are not available in India, Malaysia or Pakistan | Check in Commerce settings | Not on a Meta page read |
| A Threads reply from the assistant, October 2026 | A WhatsApp Business app number moved to coexistence connects directly to Meta's Cloud API; the partner dashboard shows no Meta cost data for coexistence numbers | Check your provider's dashboard | Pricing page (2.9) is silent on coexistence |
| A Threads reply from the assistant, 2026 | A "Message Me" button lets people message a business from a post or profile; gradual 2026 rollout | Look for it in your account | Not on a Meta page read |
| Meta AI assistant, citing Help Centre pages on purchases through messaging | Purchase events can be sent through the Conversions API for ads that click to WhatsApp, Messenger or Instagram | Open Events Manager and check which messaging sources accept purchase events | 2.9 records that Instagram Direct purchase eligibility has no Meta page; this answer supports it but is unconfirmed |
| Same answer | For WhatsApp, purchase events can be sent through either the Cloud API or the On-Premises API | Check the API options in your WhatsApp Business setup | Not stated on the pages used; do not rely on it for set-up decisions |

Sources: F609–F611, F190, F612, F18, F613, F287, F289–F291, F614, F173, F174, F615; F164, F165, F616; F788, F789

## 5. What is not known

**What Meta does not publish** (no page read for this knowledge base answers it):

- Which performance goals each Leads conversion location offers in Ads Manager. Only the instant-form goals are described in full; the locations list is the only complete list.
- Whether lead value optimisation ("Maximise value of conversions" for leads) is available and what it requires. It is listed in Ads Manager and its requirements are documented on Meta's lead-goals page; a Meta page states that the options shown change with the chosen conversion location (2.8), and which conversion locations show the goal is not known.
- Whether a website-lead campaign can optimise for a sequence of events; a Meta page documents optimising for lead quality with first-party data (2.4). The only reports of a sequence are practitioner and creator observations of a test in August 2026.
- The learning-phase length for ordinary (non-CRM) lead campaigns, and whether the general learning threshold of about 50 results in 7 days applies to funnel-stage events in conversion leads optimisation.
- How the "Qualified leads", "Cost per qualified lead" and "Qualified lead rate" estimates are modelled; Meta says only that they come from CRM custom events and are partly modelled.
- The effect on lead quality or volume of each Meta quality tool (phone verification, work email validation, conditional logic, Higher intent, Rich creative). The only evidence is Meta's 2024 case claims, practitioner reports and a 2023 trade article; no controlled test of any single tool was found.
- Performance and quality outcomes of Advantage+ leads on a Meta page; only Meta averages relayed by press, one agency's 25-client report and one practitioner's opposing experience.
- Any dated results for call ads from 2025 or 2026 (only 2021 and 2022 practitioner material and Meta averages with footnotes not read); the mapping between the `QUALITY_CALL` goal and the 60-second rule.
- Cost per qualified lead by vertical from Meta or an independent panel; independent cost benchmarks for click-to-WhatsApp and click-to-Messenger; click-to-message rules and results outside the US, Europe and Japan beyond single brand case studies.
- Instagram Direct purchase optimisation eligibility (only an AI assistant answer says it is available), and the Ads Manager wording of the WhatsApp purchase and lead eligibility (the lead rule from a Help Centre page is in 2.9).
- The effect of follow-up speed on Meta lead outcomes: no Meta or primary study was read.
- Practical CRM outcomes beyond one vendor case.
- Whether Meta's 2026 lead-form features exist as described: sequenced events, the preferred-answers slider, address validation before submission, an automated lead-generation agent, the "turn off autofill" option, a Messenger conversation after form completion with approval, flexible form delivery, templates by goal, lead delivery by email, clickable answer suggestions, one-step CRM setup in campaign creation (Zapier free up to 100,000 lead events; Salesforce Sales Cloud direct). All come from practitioners or creators only.
- WhatsApp Status and marketing-message performance (only set-up facts), the steps and limits of lead nurturing, and the Multi-Advertiser Ads setting (creator and social posts only).
- The WhatsApp per-message rates for countries other than the French example in 3.4; they vary by category and country.
- Whether the Leads Access Manager rules (2.2) apply the same way to leads read by an app through the API; the developer page and the Help Centre describe access in different words.
- A cost-per-lead benchmark by vertical for the second half of 2026 from Meta or an independent source: the figures in 3.7 are first or second-hand relays of 2025 and early 2026 vendor panels. Whether the 138-campaign analysis quoted by two vendors is one dataset.
- The date of the change from 1,500 to 500 Marketing API calls in the partner guide (2.5), and whether the partner guide's whole-batch rejection and the Salesforce route's behaviour on a bad event are the same.
- How long the WhatsApp free entry-point window lasts: one vendor article states both 24 hours and up to 7 days (3.4); read Meta's pricing documentation.
- Which fields of the Click to Messenger developer page still apply to Messenger lead ads after the v24.0 deprecation, and the meaning of the abbreviations "CF or PE" and "DOF" on Meta's developer pages.
- A Meta-published result for lead products in 2026: the last dated Meta figures in this module are from 2024 and 2025, plus case pages up to 28 October 2026.
- How a leadgen webhook should be verified and how replies are acknowledged (the pages read say only that a notification is sent and that the lead is fetched by `leadgen_id`); how to recover notifications that never arrived (a bulk read with a time filter is the nearest documented route `[I]`); and whether the Page-versus-User token difference changes rate limits in practice.

**Unresolved conflicts between sources**

| Question | One side | Other side | Status |
|---|---|---|---|
| Does conversion leads work with website forms? | Developer and Help Centre pages: instant forms only | A Help Centre hub: instant forms and website forms; Meta's assistant `[A]`: website forms yes, combined location no; Meta's lead-goals Help page claims 9.5% lower cost per quality lead on website-form campaigns | Verify in Ads Manager |
| Is the 200-leads-a-month minimum still in force? | Partner and developer pages state it | A search snippet reports its removal on 30 October 2025, and a vendor blog (late 2025, date approximate) reports it too; the post was not read | Plan on 200 until the post is read |
| Learning period after CRM set-up | 2 to 4 weeks after funnel analysis | About 1 to 2 months for the whole path; 3 to 4 weeks in total | Totals compatible; period unresolved |
| Stage conversion band | 1% to 40% (developer pages) | 10% to 30% and one-third to one-half (vendors quoting Meta) | Use Meta's pages; the others are unverified |
| Purchases through messaging: which destinations | Help Centre: Messenger only, more than 5 events in 30 days | Meta's later WhatsApp pages and case studies: WhatsApp too; assistant `[A]`: 10 or more events | Unresolved; check Ads Manager |
| Lead retrieval token | Page access tokens (one developer page) | Page or User token from someone who can advertise (another) | Use a Page token and test |
| Privacy policy link on instant forms | Meta pages: optional, existing policy can be linked | Creator: required; general industry practice: required | Plan on including one; confirm in form creation |
| Character limits | Help Centre values (2.3) | A creator reports an 81-character short description | Read the field |
| Catalogue lead ads on Instagram | One feature table lists Instagram | A Help Centre page on lead ads on Instagram says not supported (2.7) | The page on lead ads on Instagram says not supported |
| Instagram Explore and Messenger Stories for lead ads | Removed from the API from 29 July 2026 (v26.0); a developer blog gives 27 October 2026 for Messenger Stories in all API versions (2.13) | Help Centre pages still list them; an agency reports 27 August 2026 | The Explore date for all versions is not given; the interface may differ from the API |
| Cost per quality lead from CRM-connected forms | Meta's newer post: 15% | Meta's lead-goals Help page: 21% for instant forms with CRM data and 9.5% for website forms, undated, no method; vendors repeat 21% (Make test of 1,031 advertisers) | Both are Meta claims on different dates and bases; do not average |
| Braip result | Body: 30% lower cost per lead | Headline: 44% | Body used |
| Call-ad optimisation | 60-second calls (Help Centre); `QUALITY_CALL` (API) | 20-second calls as default Results metric for the calls goal with US-only audiences | Mapping not stated |
| Batch failure in CRM uploads | Partner guide: one error discards the batch of up to 1,000 events | General API: valid events still accepted | Endpoint-specific; test |
| Higher intent and phone verification | Meta: separate features | Creator: Higher intent requires OTP | Meta's page wins |
| Multi-destination result | 9% lower cost per message (mean) | 9.5% (median, vendor) | Different statistics; not two results |
| National ID question countries | Help Centre source (2.3): seven Latin American countries | Developer page lists six codes (Argentina, Brazil, Chile, Colombia, Ecuador, Peru) | Treat the six as certain; check for a seventh on screen |

## 6. Check yourself

1. **A lead campaign's cost per lead falls by a third over two weeks, but the sales team reports fewer booked meetings. What mechanism could explain it, and what would you check first?**
   The system optimises for the event it is told about, so with the form submission as the event it can find a cheaper way to produce submissions (the campaign may be reaching people who submit easily but do not follow through). Check cost per qualified lead or cost per booked meeting from the CRM, the placement and age breakdowns of the new leads, and whether form friction or automation settings changed (2.1, 2.6, 2.7).

2. **What is the difference between the Higher intent form type and phone number verification?**
   Higher intent adds a review screen where people confirm their information, and inline text that the business may follow up. Phone verification is a separate tool that sends a one-off password before submission. Neither implies the other (2.3).

3. **A CRM records three stages: "contacted" (reached by 60% of leads in 2 days), "proposal sent" (15% within 20 days) and "contract signed" (3% after an average of 75 days). Which would Meta's documented rules accept for conversion leads optimisation, and why?**
   "Proposal sent": it converts within the 1% to 40% band and occurs within 28 days. "Contacted" is above 40%. "Contract signed" is inside the band but occurs mostly after 28 days, so events arrive too late (2.5).

4. **Why does Meta ask for at least two funnel stages including the raw lead event, and not just the sale?**
   Meta says that sending only the sale is not enough; it needs the raw lead event so it knows each lead was processed and can compute rates between stages, and at least 60% of leads should have matching events. The mechanism is our inference: with only rare sale events the system has too few examples (2.5).

5. **Since April 2026, what changes for someone creating a new campaign with the qualified-leads goal, and what is the date for existing campaigns?**
   A CRM connected through the Conversions API is required to create new campaigns with that goal; existing campaigns are affected from August 2026 (2.5, 2.13).

6. **Four sources say conversion leads gives about 21% lower cost per quality lead. Why should you not treat that as proof?**
   It is an undated Meta claim with no published method: the figure is on Meta's Help page "About performance goals for lead ads", the vendors only repeat it, "quality lead" is undefined in the vendor's test, and Meta's newer post gives 15%. Different comparisons and no method (2.12, section 3).

7. **A business spends USD 3,000 on click-to-message ads and gets 1,500 conversations; 20% share a phone number and 30% of those are qualified. Compute cost per conversation, per lead and per qualified lead.**
   Cost per conversation 3,000 ÷ 1,500 = USD 2.00. Leads 1,500 × 20% = 300, cost per lead USD 10.00. Qualified 300 × 30% = 90, cost per qualified lead 3,000 ÷ 90 = USD 33.33 (2.9).

8. **What changed in WhatsApp billing on 1 July 2025, and what is free when a person opens the chat from an ad?**
   Charging moved from per 24-hour conversation to per delivered message, by category and country. A click-to-WhatsApp entry point opened from the Android or iOS app makes marketing, utility, authentication and service messages free for up to 7 days; Meta Business Agent messages are still charged (2.9).

9. **You find a typo in a published instant form that is running. What can you do, and what can you not?**
   You cannot edit a published form; duplicate it, correct the copy and publish it in the ad. A draft form can be edited. Note that a custom disclaimer cannot be added to a running form either (2.3).

10. **Meta's page offers "Maximise value of conversions" for lead campaigns. Why is it unwise to rely on it, and what general rule does Meta publish?**
    Meta's lead-goals page documents the lead requirements (see above); the general value-optimisation page is written for website, app and lifetime-value events and recommends at least 100 events with at least 5 distinct values in 14 days. Test availability and eligibility on screen (2.8).

11. **Which two permissions does a webhook route need that a bulk read does not, and which permission do both need to read the leads?**
   The webhook route additionally needs `pages_manage_metadata`, which is required only for webhooks, plus a Page that has installed an app configured for webhooks. Reading the leads needs `leads_retrieval` in both cases (2.14).

12. **A webhook is set up correctly but no notification arrives. What are the two documented reasons?**
   The Page has not installed the app configured for webhooks, or the Page has disabled the App platform in its App Settings (2.14).

13. **Your app is in Development mode. Can it retrieve leads?**
   No. An app in Development mode cannot retrieve leads. The app must request `leads_retrieval` and `pages_manage_ads` in App Review, and Business Verification must be completed after approval (2.14).

14. **A business administrator customises lead access, and a Page admin with only basic rights can no longer download leads. Why?**
   Once access is customised through Leads Access Manager, a Page admin with only basic rights gets lead access only if the business administrator set it up for that person. Until then, downloads or CRM connections run by that person stop working (the consequence is an inference) (2.2).

15. **What changed in Meta's partner guide for the higher API access tier?**
   The threshold is now 500 Marketing API calls in the past 15 days, replacing the older 1,500 calls with an error rate under 10%, and the tiers are called Limited Access and Full Access. The guide gives no date for the change (2.5).

16. **Why should you write the `leadgen_id` into your CRM record as soon as a lead arrives?**
   It is the same 15 to 17 digit Meta lead ID that the CRM integration uses as its highest-priority matching field, and without it the CRM events in 2.5 cannot be matched to the lead (2.14).

## 7. Connects to

- [00-foundations](00-foundations.md): shared foundations and terms.
- [07-catalog-commerce](07-catalog-commerce.md): catalogue lead ads use the product sets and catalogue basics; what carries over: the product-set and match rules.
- [02-signals](02-signals.md): lead and CRM events travel through the Conversions API; Event Match Quality and the lead ID are the matching keys; the Offline Conversions API retirement affects CRM set-ups. What carries over: a funnel-stage event is only as useful as its match.
- [03-campaign-structure](03-campaign-structure.md): Advantage+ leads is one of the Advantage+ campaign types; the 50-ads and ad-set limits apply. What carries over: which automations make a campaign Advantage+.
- [04-bidding-budget](04-bidding-budget.md): cost per result goal and the learning-phase budget arithmetic apply to lead ad sets; the 5 × goal minimum applies when a cost per result goal is set. What carries over: the budget a lead ad set needs to reach enough results.
- [05-audiences](05-audiences.md) and [06-creative](06-creative.md): audience suggestions versus controls matter more when quality is the goal; creative sets expectations before the form. What carries over: the hard limits (age, location) and the soft hints.
- [10-measurement](10-measurement.md): attribution windows, the 28-day limit for quality events, incrementality and Conversion Lift to test whether lead campaigns cause extra customers. What carries over: do not judge quality on a window shorter than your sales cycle.
- [13-policy-privacy](13-policy-privacy.md): prohibited form questions, the Lead Ads Terms, special ad categories, data-source restrictions on lead events and Limited Data Use. What carries over: what a form may ask and what events may be shared.
- [11-diagnostics](11-diagnostics.md) and [12-playbooks](12-playbooks.md): "Learning limited", too few conversions and CRM data-quality problems feed the diagnostic and playbook modules.
- [14-glossary](14-glossary.md): every bolded term above.

## 8. Changelog

What changed in this module after its first check, newest first. A statement the module no longer makes is listed with what replaced it, the date of the page reading that replaced it and its source (F numbers are resolved in `research/source-maps/08-leads-messaging.json`).

### 2026-12-05: later platform pages

**Statements replaced**

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| 2.4, 5 | No Meta page read documented a website-lead campaign optimised for a deeper event or a sequence of events | A Meta page states that advertisers can optimise for lead quality on instant forms and website forms using first-party data integrations; a sequence of events is still reported only by practitioners and creators | [Meta page](https://www.facebook.com/business/ads/ad-objectives/lead-generation) |
| 2.8, 5 | Whether Ads Manager shows lead value optimisation for every conversion location was not known | A Meta page states that the options shown change with the chosen conversion location; which locations show Maximise value of conversions is still not known | [Meta Help Centre](https://www.facebook.com/business/help/375478503258484) |
| 2.9, 5 | WhatsApp purchase and lead eligibility "as the Ads Manager screen states it" was not known | A Help Centre page gives the WhatsApp leads rule (2.9); Instagram Direct purchase eligibility and the Ads Manager wording are still not known | [Meta Help Centre](https://www.facebook.com/business/help/575610661605746) |
| 2.7, 5 | Whether catalogue lead ads run on Instagram was unresolved | A Help Centre page on lead ads on Instagram states that Advantage+ catalogue ads for leads are not supported there | [Meta Help Centre](https://www.facebook.com/business/help/563690893827148) |
| 2.13, 5 | Messenger Stories and Instagram Explore: removed from the API 29 July 2026, an agency reports 27 August 2026, the interface may differ | A Meta developer blog gives 29 July 2026 for v26.0 calls and 27 October 2026 for all API versions for Messenger Stories; the Explore date is not given | [developer blog](https://developers.facebook.com/blog/post/2026/07/29/introducing-graph-api-v26-and-marketing-api-v26/) |
| 2.9, 5 | WhatsApp rates "were not captured" | One vendor quotes French rates, $0.0859 for marketing and $0.0300 for utility messages (3.4); other countries are not known | F633–F635, F790, F791, F950–F952 |
| 3.7 | The USD 27.66 average cost per lead came from a blog that names no source | A 2025 WordStream (LocaliQ) benchmark, quoted by another vendor blog, gives the same figure | F629, F630, F714–F719, F721, F804, F807, F808, F953–F956 |

**Added**

Everything in the table of dated changes in 2.13 (the v24.0 removal of Messenger lead ads from the API, the April and August 2026 CRM requirement, the 1 October 2026 WhatsApp pricing change, the 4 November 2026 phone-verification field) is unchanged and is not repeated. The rows below are the dated items that are new or that add a number section 2.13 lacked.

| Date | What changed | Where it matters (section) | Tag |
|---|---|---|---|
| 1 October 2026 | Section 2.9 says service replies beyond 1,000 free per business phone number each month become chargeable. The added detail: they are then charged at the utility-message rate. A vendor's example rates for a French number, effective the same day: marketing message $0.0859, utility message $0.0300. These are one country's rates as quoted by the vendor, not a price list | 2.9 (WhatsApp pricing) | `[P]` |
| Third quarter 2026 | Meta's average price per ad rose 14% year over year, after rises of 12% in each of the two quarters before (Meta's figure as relayed in a vendor blog) | 2.4, 2.12 | `[P]` |
| April 2025 to June 2026 data, published 2026 | The 2026 WordStream (LocaliQ) Facebook benchmark gives US lead-campaign median cost per lead from $12.30 (career and employment) to $61.56 (dentists), and an average of $27.39, down from $27.66 a year earlier | 2.4 and 3.7 | `[P]` |
| Late 2025 (date approximate) | A vendor blog says Meta removed the minimum monthly lead volume for lead campaigns. This is a second report of the change that section 2.5 could only trace to a search snippet; Meta's developer pages read in December 2026 still tell partners to choose advertisers with at least 200 leads a month | 2.5 | `[P]` against `[M]` |
| As of December 2026 (the page gives no date) | In Meta's CRM integration guide for partners, the call threshold for the higher API access tier is now 500 Marketing API calls in the past 15 days (the older wording said 1,500 calls with an error rate under 10%), and the tiers are renamed Limited Access and Full Access | 2.5 (partner access) | `[M]` |

Sources: F629, F630, F633, F634, F671, F819, F841, F946

