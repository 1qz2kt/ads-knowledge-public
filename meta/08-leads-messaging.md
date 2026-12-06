# 08 — Leads and messaging: campaigns whose conversion is not a sale

Verified on: 2026-11-30 · Tags: see [README](README.md#evidence-tags)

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

Sources: T08 official#F73, F162, F26; practitioner#F3, F68.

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

Sources: T08 official#F1–F9, F73; practitioner#F80, F111, F119; meta-ai#F27 (not used as fact).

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

Sources: T08 official#F11–F34, F72, F74–F84, F133, F137–F139, F141, F144–F147, F151–F155, F160–F163; official-dev#F32–F34, F46–F56; changelog#F81; youtube#F23, F25 (hypothesis rows only).

### 2.4 Website lead campaigns and optimising for a deeper event

**What it is.** In a website lead campaign the person clicks through to your site and fills in your own form there. At ad-set level you choose the conversion location Website (or Website and instant forms), the goal is Maximise number of conversions (Meta advises using it with the Conversions API for web), and the destination is the URL that hosts the form. The Website location needs a Meta Pixel set up and installed first `[M]`.

**Why the system behaves this way.** Meta cannot see into your page. It learns that a person became a lead only when your page, through the Pixel or the Conversions API, sends an event for the submission (see [02-signals](02-signals.md)); an unsent or badly matched event is an outcome the system never hears about `[I]`. What the website route buys you is control: your own form fields, your own validation, your own thank-you page and any tracking you already run. What it costs is the extra step for the person, which usually means fewer submissions per click (in the controlled test in section 3, a lead from the website route cost USD 3.77 against 2.04 from the instant form) `[P]`.

**The combined location.** "Website and instant forms" lets one ad set serve both. A practitioner reports that Meta decides which people see the landing page and which see the form (October 2025) `[P]`; Meta's page confirms the combined location exists `[M]`. Whether the combined location supports the qualified-leads goal is unresolved: Meta's developer pages say conversion leads works only with instant forms, one Help Centre hub says quality optimisation is available for instant forms and website forms, and Meta's AI assistant says the combined location supports only Maximise number of leads `[M]` `[A]`. The creation flow for this location could not be observed; check the goals Ads Manager actually offers for it.

**Optimising for something deeper than the form.** For a website form you can ask Meta to optimise for a later event (a booked call, a qualified application) only if your site or CRM sends that event. No Meta page read for this knowledge base documents a website-lead campaign optimised for a deeper event or a sequence of events; the evidence is practitioner and creator reports of a test of "sequenced events" for leads (August 2026) in which the lead event is a two-event sequence counted only in order `[P]` `[S]`. Treat it as unconfirmed. Meta's general guidance for any campaign that cannot get enough of its intended event is to optimise for a more frequent event, and practitioners report that this can lower the quality of what is delivered; the mechanism `[I]`: the system finds people likely to do the event you asked for, not the one you wanted.

**Where you see it.** Ads Manager, ad-set level: Conversion location (Website) and Performance goal (Maximise number of conversions). Events Manager holds the Pixel that must be installed first.

**Decision it drives.** Whether you want the volume and speed of the in-app form or the control of your own page; whether you can send a later event yourself.

**Common mistakes.** Choosing Website without the Pixel; sending no event, or a duplicate one without matching (see deduplication in [02-signals](02-signals.md)); expecting the website route to give better quality without testing it (section 3 shows one controlled test finding equal quality).

Sources: T08 official#F1, F100, F102, F133; official-dev#F78, F10; practitioner#F111, F119, F89, F127, F2; meta-ai#F27 (as [A]).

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

Sources: T08 official#F4, F7, F36–F41, F102, F143; official-dev#F35–F37, F58–F99; practitioner#F127–F130, F45, F46, F51, F69–F79, F76, F77; changelog#F5; meta-ai-extra#F4, F5 (as [A]); T03 official#F193.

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

Sources: T08 official#F14, F16, F20, F26, F28, F133, F162; official-dev#F41, F40, F57; changelog#F60; practitioner#F3, F81, F86; meta-ai#F41, F42 (as [A]).

### 2.7 Advantage+ leads

**What it is.** An Advantage+ leads campaign is a Leads campaign with Meta's automation on for audience, placements, budget and creative. Since an April 2026 notice on Meta's page, starting a Leads campaign in Ads Manager starts one, and the campaign-setup choice that used to precede it is not shown `[M]`. Advantage+ single-step solutions for audience, placement, budget and creative can also be used for click-to-message lead campaigns on the Leads objective `[M]`. The general rules for what makes a campaign Advantage+ (three automations on together: campaign budget, audience and placements; turning one off removes the label) are in [03-campaign-structure](03-campaign-structure.md); the audience inputs (audience controls versus audience suggestions) are in [05-audiences](05-audiences.md).

**Why the system behaves this way.** With the automations on, Meta decides who sees the ad and where, instead of working inside your narrower limits. For a lead campaign the consequence follows from 2.1: the system looks for the cheapest way to produce the event it was told about, so what it learns from, the form submission or a deeper event, decides what kind of lead it favours `[I]`. A practitioner reports exactly this in his own campaigns: budget went to cheap leads from people aged 65 and over, and an age maximum set inside Advantage+ audience was only a suggestion `[P]`. That observation matches Meta's rule that, with Advantage+ audience on, the maximum age is fixed at 65+ and ages inside the suggestion range are hints `[M]`; the lack of numbers in his report means it shows the mechanism, not its size.

**Meta's recommendations and defaults for lead ads.** Advantage+ placements are recommended for lead ads and can include WhatsApp; advertisers who used brand-safety controls in the past 12 months are opted out of the WhatsApp Status placement `[M]`. From API version 24.0 (8 October 2025) Sales and Leads campaigns may spend up to 5% of budget on placements the advertiser excluded when the system expects better results (`placement_soft_opt_out`); full opt-out is unchanged `[M]`. Whether the Ads Manager screen shows this as a default is unconfirmed (a creator and a practitioner describe it; the practitioner dates it 16 October 2025) `[P]` `[S]`.

**Advantage+ catalogue lead ads.** Lead ads can use a product catalogue: the objective is Leads, the ad set needs a product set, and the form or a Call now button collects the lead while product images and details come from the catalogue `[M]`. They need a catalogue and a Meta Pixel; automotive advertisers use a vehicles catalogue and a modified pixel, travel advertisers a hotel catalogue `[M]`. Whether they run on Instagram is unresolved: one Help Centre feature table lists Instagram, another Help Centre page says they are not supported there `[M]`. Catalogue basics are in [07-catalog-commerce](07-catalog-commerce.md).

**Where you see it.** Ads Manager: campaign creation under the Leads objective; the campaign score; the Placements section.

**Decision it drives.** Whether to let automation choose audience and placement, and therefore how much weight the conversion event and the form's friction must carry.

**Common mistakes.** Expecting an age cap or an excluded placement to be absolute; leaving automation on while optimising for the raw form submission and then judging quality only by cost per lead.

Sources: T08 official#F8, F9, F29, F128, F135, F136, F149, F156; practitioner#F12, F42; changelog#F49; official-dev#F30, F31; youtube#F46, F47.

### 2.8 Value optimisation for leads

**What it is.** "Maximise value of conversions" appears in Ads Manager's list of goals for leads with instant forms: Meta's page says it assigns and optimises a value for leads and shows the ad to people most likely to become high-value leads, based on conversion values you share `[M]`. What it needs for lead ads is documented on Meta's lead-goals page (next paragraph); Meta's general page on value-optimisation requirements is written for website, in-app and predicted-lifetime-value events and does not mention lead ads `[M]`.

**What the general requirement says.** For website standard or custom events Meta recommends at least 100 conversion events with at least 5 distinct values in the past 14 days; for predicted-lifetime-value events at least 100 per week with at least 5 distinct values over 28 days; and Meta says it may take weeks after the thresholds are met `[M]`. The value must be sent with the event, together with a currency (see [02-signals](02-signals.md)). For lead ads, Meta's page "About performance goals for lead ads" states its own requirements `[M]`: pixel and Conversions API, at least 5 distinct values per event, at least 100 conversions in the past 14 days, a run of at least 3 weeks aiming for 50 or more a week, and a budget for 50 or more a week; peak performance typically comes after about two weeks. The general value-optimisation page does not mention leads. Since 1 May 2025 an ad set's `promoted_object` can carry a `value_semantic_type` field for campaigns that maximise total value `[M]`.

**Why it would work, and what it would need** `[I]`. If the CRM can attach a value to each stage (the expected revenue of a lead that has reached that stage), then the optimisation event becomes a number, not a yes-or-no, and the system can favour people likely to reach the valuable stages. This needs enough events carrying at least five different values. Example with invented values: a lead is worth USD 10, a booked consultation USD 60, a signed contract USD 400. If in 14 days the CRM sends 120 events, of which 80 are booked consultations and 12 are signed contracts and the rest raw leads, there are 3 distinct values and the rule of 5 distinct values is not met; adding a USD 150 "attended" stage and a USD 25 "contacted" stage would give 5. This shows the arithmetic of the rule, not a way Meta documents for leads.

**Where you see it.** Ads Manager: the list of goals offered under the Leads objective, including Maximise value of conversions.

**Decision it drives.** Whether your sales process produces enough differently valued outcomes to justify it; otherwise stay with the qualified-leads goal (2.5).

**Common mistake.** Switching it on because the option is listed.

Sources: T08 official#F5, F114, F115; changelog#F29; meta-ai#F24 (as [A]); meta-ai-extra#F1 (as [A]); T03 official#F193, F194; T03 official#F194.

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

**Purchases through messaging: where the pages disagree.** The Help Centre page says the goal applies to Messenger only (set the conversion location to Messaging apps and select only Messenger) and needs more than 5 purchase events within 30 days; if you use a messaging partner the partner sends the events, otherwise create orders in Business Suite, get consent on the first order, send the order in chat and mark it as paid `[M]`. Meta's later WhatsApp pages (June 2025 onward) describe purchase optimisation for click-to-WhatsApp, including case studies, so WhatsApp is also supported in practice `[M]`. Meta's AI assistant gives a threshold of 10 or more purchase events in 30 days for Messenger and Instagram Direct, which conflicts with the Help Centre `[A]`. Instagram Direct purchase eligibility has no Meta page among those read. Check the goal and eligibility on screen.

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

The rates themselves differ by country and category and were not captured in the sources read for this knowledge base; read the current table before budgeting messages.

**Protecting the account.** Meta advises people expect the message (the button says tapping opens a chat), give an opt-out, test on a sample before messaging everyone and focus on people who recently messaged the Page or are repeat customers; a block is a person who stops receiving messages from the Page `[M]`.

**Best practice from Meta** (undated Help Centre guidance): run at least 7 days with a competitive budget; square or vertical media; the call to action Send message or Chat now; a greeting or automated response that shows availability; link Facebook, WhatsApp and Instagram accounts; send a follow-up template to remind people to book or use a promotion `[M]`.

**WhatsApp marketing messages and Status (Marketing API).** WhatsApp marketing messages became available in the Marketing API on 13 August 2026 (ad account, ad set and ad creative reads and creates, and insights) `[M]`. Prerequisites: a developer app with the Marketing API use case, acceptance of the Marketing Messages Terms and an ad account onboarded in Ads Manager; a status of MARKETING_MESSAGE_NOT_ONBOARDED or MARKETING_MESSAGE_INELIGIBLE means no delivery. Ads in WhatsApp Status run as a placement (single image, single video or a carousel of up to 10 cards), are not available in the EU, UK, Iran, Cuba, Syria, Russia or North Korea, and are not compatible with A/B tests or Reach and Frequency; with instant forms only the More volume form type is supported `[M]`. No outcome data for either feature was found.

**Where you see it.** Ads Manager: ad-set Conversion location (Messaging apps, Messenger, Instagram, WhatsApp) and Performance goal; Business Suite: Inbox, Automations, Leads Centre; Events Manager for Conversions API for Business Messaging.

**Decision it drives.** Which app your customers actually use; which goal your inbox data can support; whether the person answering messages is available when ads run (use ad scheduling).

**Common mistakes.** Optimising for conversations when the business needs leads or sales; not labelling chats so Meta sees no lead event; expecting WhatsApp pricing to follow the old 24-hour conversation model; running messaging ads for audiences in Europe or Japan.

Sources: T08 official#F42–F67, F107–F113, F116–F134, F140, F157–F159; official-dev#F1–F23; practitioner#F96–F106, F135, F136, F12; changelog#F42, F53, F70, F72; meta-ai#F29–F37 (as [A]); youtube#F76 (as [S]).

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

Sources: T08 official#F69, F85–F95; official-dev#F25–F29; practitioner#F57–F59, F149, F150.

### 2.11 Follow-up speed and lead handling

**What it is.** Everything between "the lead exists" and "someone with authority to sell speaks to the lead". Meta's guidance covers it from the platform side `[M]`: capture leads immediately in a CRM or Leads Centre instead of manual CSV downloads; run ads during business hours so someone can reply quickly; use custom or appointment-request questions to learn the best time to make contact; turn on lead nurturing in Ads Manager for automatic follow-up on Messenger, Instagram or WhatsApp after the form. Meta also says that with a CRM integration leads are available in real time, follow-up is faster (the longer the wait, the less likely the lead converts later), and a confirmation email can go out through the CRM. Global reach can produce thousands of leads quickly and overwhelm a sales team or call centre, so Meta advises scheduling ads (in the Advantage+ campaign budget section) so the team is ready.

**Why it matters to the ad system, not only to sales** `[I]`. If the funnel stage you send back to Meta is "contacted" or "meeting booked", a slow team produces fewer of those events and produces them later. The system then learns from a weaker, delayed picture of which leads were good, so slow follow-up can degrade the targeting as well as the sales result. This is our reasoning from the data loop in 2.5; no Meta page states it.

**Latency in Meta's own plumbing** `[M]`: webhook notifications arrive up to a few minutes after a submission; the Salesforce app sends edits by standard users on a 15-minute schedule (immediately for users with Modify All Data); Events Manager shows events from Salesforce Webhooks within an hour. Leads can be downloaded for 90 days after submission; messages to the Page remain in the Page inbox.

**What the evidence on speed looks like.** Meta publishes no study of follow-up speed and its own effect on lead outcomes. The figures that circulate (five-minute contact rates, response-time studies) are second-hand and measure different things; they are in section 3.

**Where you see it.** Business Suite: Leads Centre and CRM setup. Ads Manager: the lead nurturing setting.

**Decision it drives.** Staffing and scheduling of the ads, the choice between a CRM and manual downloads, and whether the funnel stage sent to Meta depends on speed.

**Common mistakes.** Manual CSV downloads; running ads at night with nobody to answer; messaging leads about something other than the purpose they gave their details for.

Sources: T08 official#F30, F37, F42, F75, F124, F138, F143; official-dev#F51, F62, F97.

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

Sources: T08 official#F45, F52, F61, F87, F96–F99, F101, F121, F129; practitioner#F108, F114, F131–F135.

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
| 29 July 2026 (v26.0) | The Messenger Stories placement and the Instagram Explore Feed placement are removed from the API; campaigns using Messenger Stories have it removed automatically. A practitioner agency reports 27 August 2026 as the date Meta removes Messenger Stories across campaign types; that is the interface rollout as reported and Meta has not confirmed it. Meta's Help Centre page on lead placements still lists both | `[M]` `[P]` |
| 13 August 2026 | WhatsApp marketing messages available in the Marketing API | `[M]` |
| August 2026 | The CRM requirement reaches existing qualified-leads campaigns | `[M]` (page notice) |
| 1 October 2026 | WhatsApp pricing changes (2.9) | `[M]` |
| 4 November 2026 (v27.0) | `phone_otp_verification_type` on lead forms (2.3) | `[M]` |

Sources: changelog#F42, F53, F70, F72, F81, F60, F29, F49, F50; official#F7, F8, F91, F98, F116; practitioner#F92, F96, F99–F106, F108–F110, F125.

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

Sources: T08 practitioner#F1–F3, F40, F60–F63, F62, F80, F85, F86, F144; official#F96.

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

### 3.3 Advantage+ leads

The evidence is one vendor's hotel test, one practitioner's quality-blind observations and a trade report of Meta's figures; none gives spend, control design and quality data together.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| ADDITIVE (agency), 4 June 2026 | Hotel lead generation, 25 clients: Advantage+ lead campaigns averaged 20% more leads, 17% lower cost per lead, 48% more impressions and 10% more clicks than the agency's previous strategy | No spend, period, control design or baseline; no quality data | Shows cheaper leads, silent on quality |
| Jon Loomer | Advantage+ leads often produce low-quality leads because the algorithm seeks the most leads within budget; budget concentrated on cheap leads from people 65 and over; unconvinced by Meta's claimed 10% lower cost per qualified lead | Own campaigns, no numbers | Matches the mechanism in 2.7; disagrees with Meta's average |
| Trade press, October 2025 | Meta's figures: 14% lower cost per lead, 10% lower cost per qualified lead; Advantage+ leads available globally | Meta figures as reported | See 2.12 |

Sources: T08 practitioner#F39, F41, F42, F108, F114.

### 3.4 Click-to-message

No independent benchmark for click-to-WhatsApp or click-to-Messenger costs was found; Meta's case pages and vendor summaries are the whole evidence.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Spur (vendor), 1 October 2026 | Four brands that moved from conversation to purchase optimisation: cost per purchase fell 21% to 79% in the three that reported cost; no independent public benchmark for cost per conversation or click-through rate exists; recommends a minimum of 14 days per A/B arm against Meta's 7; options differ by app (WhatsApp against Instagram DM), so check the metric on each ad | Vendor; the underlying Meta case pages are in 2.12 | Adds a longer test length; agrees that eligibility differs by app |
| Message Central (vendor, Brazil), 20 May 2026 | Click-to-WhatsApp converts 3 to 5 times better than landing-page ads and costs 40% to 60% less per qualified lead; vendor-estimated 2026 cost per conversation by sector (BRL 3–8 fashion and beauty to 15–40 real estate); says Meta bills per conversation with a 24-hour window | No sources; low confidence | The billing statement is out of date (2.9) |
| A vendor guide | EUR 1.50 to 8.00 per conversation by industry | No sample | Not usable as a benchmark |

Sources: T08 practitioner#F9, F11, F14, F15, F137, F138.

### 3.5 Call ads

One 2021 agency test with one client is the only practitioner call-ad evidence here, and it predates the 60-second optimisation.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Search Engine Journal (Sean Johnston), 26 January 2022 | A 2021 agency test with one client: an average form lead about USD 100 against about USD 4 for an inbound call; about 50% of calls did not reach the phone menu and about 15% reached a sales representative; reps qualified those calls at twice the rate of form leads; cost per net qualified lead about equal to form leads; kept on a limited basis | One client, small budget, no control, 2021 interface | Shows that a cheap call is not a qualified call; predates the 60-second optimisation |
| Same author | Advice: a dedicated monitored line with a script; call tracking (Invoca, CallRail); phone as retargeting-only for leads not yet contacted; lifetime budgets with "Run ads on a schedule" | 2022 | Agrees with 2.10 |

Sources: T08 practitioner#F57–F59, F149, F150.

### 3.6 Follow-up speed

These studies measure how fast firms respond, not how lead conversion changes with speed; none is a Meta study.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Workato (vendor), 19 March 2026 | Of 114 business-to-business (B2B) companies tested with demo requests, fewer than 1% answered within 5 minutes; 31% replied by phone (average 14 hours 29 minutes); average reply by email 11 hours 54 minutes; firms using lead-routing tools averaged 3 hours 32 minutes against nearly 13 hours | Not Meta lead ads; measures response time, not conversion | Shows how slow typical follow-up is |
| Workato citing a Harvard Business Review study | Odds of qualifying a lead fall by 400% when response goes from 5 to 10 minutes (15,000 leads, 100,000 call attempts) | Second-hand, not checked | |
| leadgen-economy | The widely quoted figure of 391% from a 2010 vendor study (1 minute against 2) | Not verified | |
| Groas citing lead365 (India), 1 November 2026 | Contact rates near 80% within five minutes, about 15% after four hours | Second-hand, source unread | Different metric from Workato; not comparable |
| Adamigo (vendor) | Fast follow-up within five minutes significantly improves conversion | No data | |

Sources: T08 practitioner#F87, F88, F143, F146.

### 3.7 Cost per lead benchmarks

Benchmarks are vendor panels with different samples and periods. Several figures from different vendors match to the cent, which suggests one origin. Never treat one of them as the benchmark for an account. These are averages, not tests, so they have no "how it relates to section 2" column; read each against the arithmetic in section 2.1.

| Who and when | What they found | Conditions |
|---|---|---|
| WordStream 2026, as summarised by TechWyse, 15 September 2026 | Lead campaigns: click-through rate 2.70%, CPC (cost per click) USD 1.80, conversion rate 8.54%, cost per lead USD 27.39 (down 0.98%); cost per lead by industry from USD 13.74 (real estate) to USD 61.56 (dentists and dental services) | 452 lead campaigns, some industry samples as few as 4; WordStream was not read; the summary contradicts itself on the conversion-rate direction (about +11% in the introduction, -0.98% in the section) and shows a period ending in 2028 |
| Focus Digital (agency), 21 August 2026 | Average cost per lead (USD) by industry: legal 72.40, B2B SaaS (software as a service) 63.40, financial services 58.70, real estate 51.90, home services 45.50, healthcare 41.60, automotive 39.10, hospitality 37.20, education 34.85, retail 31.95, e-commerce 27.25, nonprofit 22.80. By format: lead form 34.10, video 45.80, carousel 41.50, single image 38.60, Instant Experience 49.70 | 138 North American Meta campaigns, 3 March to 21 June 2026; campaigns under 50 conversions excluded |
| Adamigo (vendor), 15 March 2026 | Several of the same industry figures as Focus Digital; real estate by market tier (Tier 1 USD 35–65, Tier 2 20–45, Tier 3 8–20) | Likely not independent of the above |
| leadgen-economy, 20 November 2025 | Average lead-ad cost per lead USD 27.66 in early 2025, up 21% year on year; landing-page cost per lead USD 35–55 | No source named; low confidence |
| Clay (vendor), 26 February 2026 | Cost per lead from USD 250 to 25 on LinkedIn and about USD 10 on Meta after CRM-synced exclusions and enriched lookalikes | No test design |

Sources: T08 practitioner#F1–F4, F39–F51, F57–F73, F75–F88, F108, F114, F131–F150, F10, F11, F14, F15, F85, F86; social#F15.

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

Sources: T08 social#F1, F3, F9, F12–F15, F17, F22, F24, F26, F27, F29–F34; youtube#F22–F23, F27–F28, F31–F32, F46–F47, F58–F65, F73, F82, F84, F88–F91, F93, F106–F107, F113, F116–F118, F122–F124, F127–F128, F131–F132, F135–F137; practitioner#F40, F109, F110.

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

Sources: T08 meta-ai#F2, F10, F17, F24, F25, F27, F28, F30, F32–F34, F38, F41, F42, F44; meta-ai-extra#F4–F6.

## 5. What is not known

**What Meta does not publish** (no page read for this knowledge base answers it):

- Which performance goals each Leads conversion location offers in Ads Manager. Only the instant-form goals are described in full; the locations list is the only complete list.
- Whether lead value optimisation ("Maximise value of conversions" for leads) is available and what it requires. It is listed in Ads Manager and its requirements are documented on Meta's lead-goals page; whether Ads Manager shows the goal for every conversion location is not known.
- Whether a website-lead campaign can optimise for a deeper event or a sequence of events. The only reports are practitioner and creator observations of a test in August 2026.
- The learning-phase length for ordinary (non-CRM) lead campaigns, and whether the general learning threshold of about 50 results in 7 days applies to funnel-stage events in conversion leads optimisation.
- How the "Qualified leads", "Cost per qualified lead" and "Qualified lead rate" estimates are modelled; Meta says only that they come from CRM custom events and are partly modelled.
- The effect on lead quality or volume of each Meta quality tool (phone verification, work email validation, conditional logic, Higher intent, Rich creative). The only evidence is Meta's 2024 case claims, practitioner reports and a 2023 trade article; no controlled test of any single tool was found.
- Performance and quality outcomes of Advantage+ leads on a Meta page; only Meta averages relayed by press, one agency's 25-client report and one practitioner's opposing experience.
- Any dated results for call ads from 2025 or 2026 (only 2021 and 2022 practitioner material and Meta averages with footnotes not read); the mapping between the `QUALITY_CALL` goal and the 60-second rule.
- Cost per qualified lead by vertical from Meta or an independent panel; independent cost benchmarks for click-to-WhatsApp and click-to-Messenger; click-to-message rules and results outside the US, Europe and Japan beyond single brand case studies.
- Instagram Direct purchase optimisation eligibility, and WhatsApp purchase and lead eligibility as the Ads Manager screen states it.
- The effect of follow-up speed on Meta lead outcomes: no Meta or primary study was read.
- Practical CRM outcomes beyond one vendor case.
- Whether Meta's 2026 lead-form features exist as described: sequenced events, the preferred-answers slider, address validation before submission, an automated lead-generation agent, the "turn off autofill" option, a Messenger conversation after form completion with approval, flexible form delivery, templates by goal, lead delivery by email, clickable answer suggestions, one-step CRM setup in campaign creation (Zapier free up to 100,000 lead events; Salesforce Sales Cloud direct). All come from practitioners or creators only.
- WhatsApp Status and marketing-message performance (only set-up facts), the steps and limits of lead nurturing, and the Multi-Advertiser Ads setting (creator and social posts only).
- The WhatsApp per-message rates themselves, which vary by category and country and were not captured.

**Unresolved conflicts between sources**

| Question | One side | Other side | Status |
|---|---|---|---|
| Does conversion leads work with website forms? | Developer and Help Centre pages: instant forms only | A Help Centre hub: instant forms and website forms; Meta's assistant `[A]`: website forms yes, combined location no; Meta's lead-goals Help page claims 9.5% lower cost per quality lead on website-form campaigns | Verify in Ads Manager |
| Is the 200-leads-a-month minimum still in force? | Partner and developer pages state it | A search snippet reports its removal on 30 October 2025; the post was not read | Plan on 200 until the post is read |
| Learning period after CRM set-up | 2 to 4 weeks after funnel analysis | About 1 to 2 months for the whole path; 3 to 4 weeks in total | Totals compatible; period unresolved |
| Stage conversion band | 1% to 40% (developer pages) | 10% to 30% and one-third to one-half (vendors quoting Meta) | Use Meta's pages; the others are unverified |
| Purchases through messaging: which destinations | Help Centre: Messenger only, more than 5 events in 30 days | Meta's later WhatsApp pages and case studies: WhatsApp too; assistant `[A]`: 10 or more events | Unresolved; check Ads Manager |
| Lead retrieval token | Page access tokens (one developer page) | Page or User token from someone who can advertise (another) | Use a Page token and test |
| Privacy policy link on instant forms | Meta pages: optional, existing policy can be linked | Creator: required; general industry practice: required | Plan on including one; confirm in form creation |
| Character limits | Help Centre values (2.3) | A creator reports an 81-character short description | Read the field |
| Catalogue lead ads on Instagram | One feature table lists Instagram | Another page says not supported | Unresolved |
| Instagram Explore and Messenger Stories for lead ads | Removed from the API 29 July 2026 | Help Centre pages still list them; an agency reports 27 August 2026 | The interface may differ from the API |
| Cost per quality lead from CRM-connected forms | Meta's newer post: 15% | Meta's lead-goals Help page: 21% for instant forms with CRM data and 9.5% for website forms, undated, no method; vendors repeat 21% (Make test of 1,031 advertisers) | Both are Meta claims on different dates and bases; do not average |
| Braip result | Body: 30% lower cost per lead | Headline: 44% | Body used |
| Call-ad optimisation | 60-second calls (Help Centre); `QUALITY_CALL` (API) | 20-second calls as default Results metric for the calls goal with US-only audiences | Mapping not stated |
| Batch failure in CRM uploads | Partner guide: one error discards the batch of up to 1,000 events | General API: valid events still accepted | Endpoint-specific; test |
| Higher intent and phone verification | Meta: separate features | Creator: Higher intent requires OTP | Meta's page wins |
| Multi-destination result | 9% lower cost per message (mean) | 9.5% (median, vendor) | Different statistics; not two results |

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

## 7. Connects to

- [07-catalog-commerce](07-catalog-commerce.md): catalogue lead ads use the product sets and catalogue basics; what carries over: the product-set and match rules.
- [02-signals](02-signals.md): lead and CRM events travel through the Conversions API; Event Match Quality and the lead ID are the matching keys; the Offline Conversions API retirement affects CRM set-ups. What carries over: a funnel-stage event is only as useful as its match.
- [03-campaign-structure](03-campaign-structure.md): Advantage+ leads is one of the Advantage+ campaign types; the 50-ads and ad-set limits apply. What carries over: which automations make a campaign Advantage+.
- [04-bidding-budget](04-bidding-budget.md): cost per result goal and the learning-phase budget arithmetic apply to lead ad sets; the 5 × goal minimum applies when a cost per result goal is set. What carries over: the budget a lead ad set needs to reach enough results.
- [05-audiences](05-audiences.md) and [06-creative](06-creative.md): audience suggestions versus controls matter more when quality is the goal; creative sets expectations before the form. What carries over: the hard limits (age, location) and the soft hints.
- [10-measurement](10-measurement.md): attribution windows, the 28-day limit for quality events, incrementality and Conversion Lift to test whether lead campaigns cause extra customers. What carries over: do not judge quality on a window shorter than your sales cycle.
- [13-policy-privacy](13-policy-privacy.md): prohibited form questions, the Lead Ads Terms, special ad categories, data-source restrictions on lead events and Limited Data Use. What carries over: what a form may ask and what events may be shared.
- [11-diagnostics](11-diagnostics.md) and [12-playbooks](12-playbooks.md): "Learning limited", too few conversions and CRM data-quality problems feed the diagnostic and playbook modules.
- [14-glossary](14-glossary.md): every bolded term above.
