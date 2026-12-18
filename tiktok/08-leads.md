# 08 — Leads and messaging

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (4 statements that said something was not known corrected from platform pages)

**Where this sits:** Modules 03 and 04 cover how a campaign is built and bid; this module applies that to a goal where the result is a person's contact details or a conversation, not a purchase. It leans on module 02 for the signals that teach delivery and on module 25 for the account levels that unlock lead and messaging features.
**Read first:** [02 — Signals](02-signals.md), [03 — Campaign structure](03-campaign-structure.md), [04 — Bidding and budget](04-bidding-budget.md)
**After this you can:**
- Build an Instant Form with the right form type, questions and logic, and explain what a published form can and cannot change.
- Set up a Lead Generation campaign: optimization location, budget and bid, and the audience rule that applies in Europe.
- Get leads out of TikTok by hand or into a CRM before they expire, and say who is allowed to see them.
- Send CRM outcomes back to TikTok as quality signals and map them to funnel stages.
- Set up TikTok Direct Messaging ads, Instant Messaging ads and Promote lead campaigns, and name what each needs.

## 1. The idea in plain words

Picture a small business that sells home renovations. Nobody buys a renovation by tapping an ad, so the business does not ask for a sale. It asks for a name and a phone number, and a salesperson follows up later.

The business makes a short video ad. When a viewer taps the button, a form opens right inside TikTok, with some details already filled in, so the person never waits for a website to load. A few questions help the business tell a serious homeowner from someone just curious. The viewer submits, and a lead now exists.

Where it goes next matters as much as the ad. The lead appears in a page inside Ads Manager, and it does not stay there for long. The business connects its customer system, called a CRM, so each lead flows in automatically instead of being downloaded as a spreadsheet. Someone calls. Some people answer, some do not, a few become customers.

Here is the part beginners miss. TikTok only sees that a form was filled in. A form fill is cheap and says little about whether the person will ever buy. So the business reports back what happened next: this lead was reached, this one became a customer. TikTok learns from those reports and starts showing the ad to people who look like the ones who actually bought, not just the ones who fill in forms.

The same idea works without a form. The ad can start a chat instead, inside TikTok or in another messaging app, and a small boost tool lets a business try lead ads straight from the app without building a full campaign.

Along the way there are guardrails. Phone numbers are checked so unreachable ones do not count. Lead data is locked to administrators because it is personal information. Forms cannot be edited once published, and swapping one mid-campaign has a cost. Some features need a verified business account, and in Europe a narrow audience can stop an ad group from being created.

If you remember one thing, make it this: cheap leads are easy, useful leads need a loop. Collect, follow up, report back, and let the delivery system learn from the result.

### Key terms used in this module

- [**lead**](14-glossary.md#lead): a person who has shown interest and handed over contact details so the business can follow up. In a Lead Generation campaign the goal is to collect these instead of selling directly. [I]
- [**Instant Form**](14-glossary.md#instant-form): a form that opens inside TikTok when a person taps the ad's call-to-action button, so no separate website has to load. It can pre-populate fields. [M]
- **cost per lead**: money spent divided by leads collected. 500 dollars of spend that produces 100 leads is 5 dollars per lead. [M]
- **optimization location**: the place where the person completes the action you want. It is set at ad group level, and for lead campaigns the options include Instant Form, Website, TikTok Direct Messages and Phone Calls. [M]
- [**lead quality**](14-glossary.md#lead-quality): how well a lead turns into the business outcome you want, such as a qualified conversation or a sale, not just how cheap it was to collect. [I]
- [**CRM**](14-glossary.md#crm): customer relationship management system, the software where a business records its contacts and tracks each one through the sales process. HubSpot and Salesforce are examples. [M]
- [**postback**](14-glossary.md#postback): a message the business sends back to TikTok after a lead was created, saying what happened to it later, such as contacted or became a customer. [I]
- [**Leads Center**](14-glossary.md#leads-center): the page in Ads Manager, under Tools, where Instant Form leads are stored and managed. Leads expire 90 days after collection. [M]
- **Higher Intent**: a form type that adds a review screen and a CAPTCHA after Submit, so each lead is more likely to be a real person. The default, More Volume, adds no review page. [M]
- **Qualifying Question**: a multiple-choice question whose answer decides whether a lead counts as preferred or not preferred. [M][I]
- [**phone verification**](14-glossary.md#phone-verification): the automatic checks TikTok runs on a phone number typed into an Instant Form, to block numbers that cannot be reached. Format validation and country match apply on supported forms; activity verification works only in listed countries. [I]
- [**deep funnel optimization**](14-glossary.md#deep-funnel-optimization): optimizing delivery toward events further down the sales path than the form submit. With CRM signals it runs in the background on events from Stage 2 onward. [M]
- [**Custom Conversion**](14-glossary.md#custom-conversion): a Standard Event narrowed by rules you set, for example Add to Cart only when the value is above 100 USD. [M]
- [**lead optimization goal**](14-glossary.md#lead-optimization-goal): the outcome you tell the delivery system to find more of. An easy goal such as a click usually gives more volume and less quality than a hard one such as a qualified customer. [I]
- [**messaging ad**](14-glossary.md#messaging-ad): an ad whose goal is to start a conversation instead of a form fill, either inside TikTok direct messages or in another app such as WhatsApp or Messenger. [M]
- [**Messaging Partner**](14-glossary.md#messaging-partner): an integrated third-party platform, Pancake for example, that connects another app's chats to TikTok, because TikTok cannot see inside those chats. [M]
- [**Promote**](14-glossary.md#promote): TikTok's simplified way to pay to show a video, account or LIVE from the app or web without building a campaign in Ads Manager. Its Get leads objective aims for messages, calls, form leads or messages in other apps. [M]
- [**entitlement**](14-glossary.md#entitlement): the level of business features an account has been granted. The three levels are General TikTok Account, Advanced Access and Verified Business Account. [I][M]

## 2. Mechanics

### 2.1 What a lead is and the Lead Generation objective

#### The lead, the Instant Form and the cost per lead
A [**lead**](14-glossary.md#lead) is a person who has shown interest in what a business sells and has handed over contact details, such as a name, an email address or a phone number, so the business can follow up. [I] A Lead Generation campaign is a TikTok ad campaign whose goal is to collect these contact details instead of selling directly. [I]

The most common way to collect them is an [**Instant Form**](14-glossary.md#instant-form): a form that opens inside TikTok when a person taps the ad's call-to-action (CTA) button, so the person does not have to load a separate website. When someone taps the CTA button on a lead ad, it opens an Instant Form, or it can redirect to your website or to TikTok Direct Messages (a chat inside TikTok). [M] The platform says Instant Forms load faster than a typical landing page and can pre-populate (fill in ahead of time) fields, and it states that this can raise the conversion rate. [M]

Cost is counted per lead. **Cost per lead** (CPL) is the money spent divided by the number of leads collected. The platform's guide gives this example: 500 dollars of spend that produces 100 leads is a cost per lead of 5 dollars (500 ÷ 100 = 5). [M]

Collected leads carry a status that the business updates as it works them. The status options in Leads Center (the TikTok page where leads are managed) are Raw, Contacted, Qualified, Converted and Unqualified. [M] Using the Mark as lead action on a contact sets that lead's status to Raw. [M] A separate filter groups leads as Preferred lead, Not-preferred lead or Other. [M] These labels are the starting point for **lead quality**: a measure of how likely a collected lead is to become a customer, not just how cheap it was to collect. [I] The platform asks that the criteria for calling a lead qualified stay stable and be applied the same way by every team that handles leads. [M]

Two more terms appear throughout this module and are explained fully in later sections. A [**CRM**](14-glossary.md#crm) (customer relationship management system) is software where a business records its contacts and tracks each one through the sales process. [I] A [**postback**](14-glossary.md#postback) is a message the business's system sends back to TikTok to report what happened to a lead afterwards (for example, that it became qualified). [I] The platform says it recommends connecting a CRM to Lead Generation. [M] It also says that retrieving leads into a CRM does not by itself send lead outcomes to TikTok: signal postback must be enabled during CRM setup for that to happen. [M] Once postbacks are on, each new Lead Generation campaign optimizes automatically toward deep-funnel events (events late in the customer journey, such as a lead becoming qualified), and new or duplicated campaigns show a banner saying so. [M]

Sources: F3, F16, F33, F34, F42, F79, F90, F93, F17, F341, F342

#### Objective, optimization location and how this differs from Sales
TikTok campaigns are built in three levels: the campaign (holds the objective, meaning the overall goal), the ad group (holds targeting, budget and the **optimization location**, meaning the place where the person completes the action you want) and the ad (holds the creative and, for lead ads, the form). [I] For a Lead Generation campaign you set the ad group's Optimization Location to Instant Form to use an Instant Form. [M] After the ad group is set up, the form is created or attached at the ad level in the Destination section. [M] One help page about signal optimization tells advertisers to choose Leads or Website Engagements as the objective when creating a campaign in the interface it calls TTAM. [M] The page does not expand that abbreviation.

The platform's bulk-import page lists the optimization locations by objective, which shows the main structural difference from Sales:

| Objective | Optimization locations listed on the page |
|---|---|
| Lead Generation | TikTok Direct Messages, Support website, Instant Form, Phone Calls |
| Sales | App |

Sources for the table: F8. [M]

The Lead Generation list uses the words "Support website" as printed; no other page in this material explains that label. In practice the locations work as follows:

| Location | What happens after the tap | Notes from the platform's pages |
|---|---|---|
| Instant Form | A form opens inside TikTok | Form is created or attached at ad level [M] |
| Website | The person goes to your landing page | The page should load quickly on all devices, especially mobile [M] |
| TikTok Direct Messages | A chat starts with the business | Direct message optimization for the Lead goal is available only in listed Asia Pacific markets (the list is not in the page text available here) [M] |
| Instant Messaging apps | A chat in an outside app such as WhatsApp | Chosen as the Optimization location in the lead generation setup [M] |
| Phone Calls | The person calls the business | Listed as an option for the Lead Generation objective [M] |

Sources for the table: F8, F28, F45, F72, F95, F341, F354.

A campaign can combine locations. Multiple location selection works with Smart+ Lead Generation campaigns. [M] Smart+ is TikTok's automated campaign type, in which the system handles more of the targeting and creative choices. [I] For example, setting Website, Instant Form and TikTok Direct Messages together lets the platform's AI tool (explained in section 2.3) automate setup across all three. [M] To convert a website form with that tool, select Instant Form plus Website, or Instant Form, as the optimization locations. [M]

How is this different from a Sales campaign? On the bulk-import page the only Sales location is App, while Lead Generation lists the four destinations above. [M] The result that Lead Generation counts is a submitted contact (or a started chat or call), not a purchase. [I] One restriction follows from the same split: videos that carry TikTok Shop product links cannot use the lead generation objective in Promote (see below). [M] Sales campaign setup is covered in other modules; this module covers the lead side only.

Sources: F4, F8, F27, F32, F70, F95, F239, F354

#### Setting up a lead campaign: structure, audience, budget and bidding
Four published recommendations shape a first lead campaign. They are the platform's own advice, not rules:

1. **Start broad.** TikTok recommends beginning a first lead generation campaign with broadly defined audiences and narrowing them based on results. [M] For Smart+ Lead Generation campaigns it recommends broad targeting. [M] If broad targeting lowers lead quality, the platform says to narrow the audience with the other available options. [M]
2. **Use several ad groups.** Launch with 3 to 5 ad groups, each with different targeting and creative, so the results show which combination works. [M]
3. **Check the forecast.** A lead forecast estimate appears in the right-hand navigation of Ads Manager while you edit ad group settings. [M]
4. **Prefer Instant Forms for Smart+.** The platform says to consider TikTok Instant Forms for a Smart+ Lead Generation campaign. [M]

No Instant Form is created for you in your first lead generation campaign: you build one manually, or use the AI tool with a website address. [M]

**Budget.** TikTok advises a daily budget of at least 10 times your cost per result, and for Lead Generation this applies per ad group using the expected cost per result. [M] Worked example: if you expect to pay 8 dollars per lead, the minimum recommended ad group daily budget is 10 × 8 = 80 dollars per day. [I] The logic is that a budget this size gives the delivery system room to collect enough results each day to learn from. [I]

**Bidding.** The Cost Cap option (by our reading an older name of Target Cost per Result [I]; see 04 section 2.2) takes a target cost per action (CPA) that you enter during campaign setup. [M] Pairing single-event optimization with Target Cost Per Result sets an explicit target CPA for the deep event. [M] A cost cap is a ceiling the system tries to stay under on average, so a very low cap can restrict delivery. [I]

**Promote (the in-app boost tool).** [**Promote**](14-glossary.md#promote) lets an account boost its own content from the TikTok app. It can boost content for website visits and conversions, lead generation, product purchases and other messaging apps. [M] Lead generation Promote campaigns have four destination options. [M] For More leads you need a lead form, which you can set up in the flow. [M] For More phone calls you choose a country or region and a phone number. [M] These campaigns need a Business Account, target only users aged 18 or older, and require the video to be posted in the region where the account is registered. [M] Section 2.9 covers Promote in full.

Sources: F44, F46, F5, F66, F67, F68, F69, F71, F86, F87, F88, F96, F192, F387, F393, F394, F401, F820

#### New advertiser rebate for lead campaigns
Lead Generation campaigns that use a TikTok Instant Form or a Website form qualify for the new-advertiser rebate offer. [M] To claim it, create a campaign with a supported objective that carries the Rebate Offer tag, switch Rebate Offer on, and pick the daily budget tier that matches the results you want. [M] The campaign must run continuously for the minimum number of days shown in the ad creation screen, counted from the first impression, with dayparting (scheduling ads by time of day) set to all day. [M] Website-conversion and website-form rebate campaigns must send a TikTok Pixel event successfully. [M] TikTok decides credit eligibility up to 2 business days after the trial campaign ends, and eligible credits are added to the account within 2 weeks after it ends. [M] The credit value depends on the gap between the target and actual results, the estimated cost per result, the offer tier chosen and the spend. [M] The tier amounts themselves are not stated in the material available here.

Sources: F29, F30, F134, F135, F136, F263, F386

#### Published examples from the platform
The platform's guides and case pages quote results from lead campaigns. Treat them as marketing examples chosen by the platform, not as benchmarks, because none states the audience, spend or the exact meaning of each rate.

| Example | Reported result |
|---|---|
| Nina Ricci case study | 41.85% conversion rate, with cost per lead 83% lower than earlier campaigns [M] |
| Unnamed lead campaign in the small-business guide | Over 1,000 leads, a 5.06% conversion rate and a 35% qualified rate [M] |
| Lazada case study | 47% of Instant Form submitters became marketplace sellers within a week [M] |
| Question Card form versus Blank Form (Nurraysa case) | Leads collected up 9%, cost per lead down 11% [M] |

Sources for the table: F1, F2, F89, F97, F343, F98.

#### Where leads are stored, and for how long
Leads from Instant Forms and TikTok Direct Messages sync automatically to Ads Manager and Leads Center. [M] Ads Manager keeps lead data for only 90 days, so a business that wants a longer record must download or route the data out within that window. [M][I] To download in Ads Manager, open a Lead Generation ad and click Download Lead Data in the Results column. [M] Section 2.5 covers retrieval and routing in detail.

Sources: F40, F41, F284

### 2.2 Business verification and account requirements for lead ads
This section is aligned with module 25, which covers accounts in more depth.

#### Business verification and account entitlements
**Business verification** is a formal TikTok review of your business credentials. [M] It is open to TikTok accounts of all types and sizes, it is optional, and it is not the blue checkmark, which is reserved for high-profile accounts such as celebrities and major brands. [M] It is currently offered only in the markets listed in a region-code table on the platform's business registration page. [M]

An [**entitlement**](14-glossary.md#entitlement) is the level of business features that a TikTok account has been granted. [I] The platform defines three levels, and business verification is what unlocks the highest one. [M]

| Entitlement level | How an account gets it | What it can and cannot do |
|---|---|---|
| General TikTok Account | The default for an ordinary account | No entry to Web Business Suite or Mobile Business Suite; cannot show business information or a bio-link on the profile; has no Business Page [M] |
| TikTok Account with Advanced Access | Link the TikTok account to a TikTok for Business account or to an unverified Business Center [M] | Gets advanced access features; some, such as automatic messages, also need verification (see the next table) [M] |
| Verified Business Account | Pass business verification in Web or Mobile Business Suite, or link the account to a verified Business Center [M] | Gets all advanced access features plus messaging auto-lead collection and an AI chatbot [M] |

Sources for the table: F9, F155, F156, F157, F158, F159, F160, F162.

An Organization Account created inside a verified Business Center automatically qualifies as a Verified Business Account. [M] Each organization must pass business qualification verification during registration and is linked to one business license. [M] Only members with admin permission can create an Organization Account and assign usage permissions. [M] Members log in with verification codes instead of a password, members with operator permissions can log in, and several members can be logged in at the same time. [M] An invitation to join expires 24 hours after it is sent, accepting it needs a 6-digit code sent to the phone number or email that received it, and the confirmation then shows the role, Admin or Operator. [M]

A verified account can lose its status. Violations of the Community Guidelines can put it into a re-verification period during which it loses access to Verified Business Account features and may lose the status. [M] The platform describes a 30-day trial period for a manually verified account, which must have 0 violations to be re-verified; on day 31 the account is told that verification is restored, and any violation during re-verification revokes verification so the account must verify again. [M] Verified accounts show a Verified badge in Business Suite in the TikTok app, which opens a verification details page. [M]

Verification also controls what content an account may post. Only Verified Business Accounts may post organic content featuring regulated goods and services, and a business must operate in an approved industry and region to do so. [M] Dating app content and financial services content are each allowed for business accounts only in listed countries (the lists are not in the material available here). [M] Licensed gambling and prescription medicine content is allowed only for licensed users with explicit written permission from TikTok, arranged through a TikTok Sales Representative. [M]

Sources: F9, F10, F118, F119, F120, F121, F122, F123, F124, F125, F126, F137, F138, F139, F140, F155, F156, F157, F158, F159, F160, F161, F162, F168, F169, F170, F264, F381, F382, F383, F384, F385

#### What lead and messaging features need, account by account
Lead ads built in Ads Manager are run from an ad account, [I] and the Promote route needs a Business Account. [M] The pages in this material do not say that an Instant Form campaign itself requires business verification. What verification unlocks are the messaging and lead-capture features below. [I]

| Feature | Requirement stated by the platform |
|---|---|
| Lead generation objectives in Promote | A Business Account [M] |
| Automated chat for TikTok Direct Messaging ads | A TikTok Business Account linked to Ads Manager [M] |
| Automatic messages in the TikTok app (welcome message, suggested questions, keyword reply, chat prompts) | Advanced Access and a Verified Business Account; General TikTok Accounts cannot use them [M] |
| Integrating a Business Account with Business Center, and granting a user permission to manage direct messages | A Verified Business Account; the receiving user must already be a Business Center member [M] |
| Setting up automatic messages in Business Center | The account integrated with Business Center, and its message privacy setting must allow direct messages [M] |
| Auto lead capture (phone numbers and emails from chats collected as leads) | A Verified Business Account registered in Indonesia, Singapore, Malaysia, the Philippines, Thailand or Vietnam; managing leads in TikTok App Business Suite; TikTok app version 40.0 or above; a privacy policy upload and company information at application [M] |
| Message Assistant (answers only from the Knowledge Base the business supplied) | A Verified Business Account; in testing with limited accounts in 12 listed countries, including Canada, the United States and Vietnam [M] |
| Professional Inbox for Businesses | Access to it, which is not yet available to every account [M] |

Sources for the table: F9, F39, F69, F73, F74, F76, F163, F164, F165, F172, F178, F179, F180, F182, F183, F184, F185, F190, F191, F206, F207, F335, F391.

The privacy policy review for auto lead capture takes 1 to 2 hours and the result arrives as an inbox notification. [M] After approval, phone numbers and emails from direct message chats are collected as leads. [M] If the Get leads entrance is missing, the platform says to create a lead generation campaign with Direct Messages as the location and Leads as the goal. [M] Leads Center Lead Management then shows contacts from both organic (unpaid) and paid sources, and a team member assigned a lead must first be added as an authorized user in Business Center. [M]

To change the direct message setting from Ads Manager, the Ads Manager account must be linked to a TikTok account and the user must be able to manage that account's privacy settings. [M] If the chosen account does not accept direct messages from everyone, hover over it in the Identity step and click Set up. [M] If Ads Manager has never been linked to a TikTok account, click Connect account under Identity and sign in with a TikTok Business Account. [M]

Location targeting options depend on the country or region used to register the Ads Manager account. [M]

Sources: F69, F75, F77, F78, F80, F81, F199, F200, F201, F210

#### Who can see and change lead data
Lead data is protected by role. Access to lead data requires Admin permission on the ad account, and Leads Center data access is limited to advertisers with Admin permission. [M] Only admin users can download lead data and consent records from Leads Center, as csv or xlsx files. [M] The permissions table says the Administrator and Operator roles can create and edit Lead Ads campaigns and Instant Forms, the Analyst role cannot, and all three roles can view Lead Ads campaigns. [M] Lead ad data goes only to the advertiser who created the lead ad. [M] An advertiser who wants to block an agency from lead data can have the agency transfer leads access to Business Center. [M] Downloading leads from the Web Business Suite route requires signing in with the Verified Business Account credentials, not the Ads Manager credentials. [M]

On how TikTok treats the data: lead data is encrypted before it is sent to TikTok servers and processed only in encrypted form. [M] TikTok does not use responses to an advertiser's custom questions. [M] TikTok may, however, use lead ad data on its own, including to prefill future Instant Forms, as its Lead Generation Terms allow. [M] Lead ads require a linked privacy policy, with an optional custom disclaimer link. [M]

Sources: F18, F19, F20, F21, F22, F23, F24, F25, F26, F51, F133, F205, F261, F262

#### Account security that protects lead access
Because lead data sits behind account access, the platform's security guidance matters here. TikTok states that it will never ask for your account password or multifactor code, so any such request is fraudulent. [M] Business Center members should hold only the privileges their jobs require, and two-step verification (2SV) adds a layer of protection if a password is compromised. [M] With 2SV on, signing in to a TikTok for Business account requires the password plus a second step: a text message (SMS) to the account's phone number, an email, or a third-party authentication app. [M] To turn it on, open your user profile in TikTok Ads Manager, click User settings, then Account Security. [M] The platform recommends setting up more than one method so another can be used if a code does not arrive. [M] 2SV must be turned on before it can be used to log in, and you must still have access to the email, phone number or authenticator app chosen at setup. [M]

To check that a contact claiming to be TikTok for Business is genuine, the platform says genuine email contacts use the domains bytedance.com, tiktok.com, c.tiktok.com or advertiser.tiktok.com, and a genuine WhatsApp account shows a green checkmark and a number whose last 4 digits match the platform's regional table. [M]

Sources: F175, F176, F177, F197, F198, F202, F203, F204, F208, F209, F213, F214

### 2.3 Creating an Instant Form

#### Where and when a form is created
An Instant Form can be created in four places:

1. **During campaign creation.** Choose Instant Form as the Optimization Location at ad group level, then create or attach the form at ad level in the Destination section. [M]
2. **From the Tools tab in Ads Manager.** Go to Tools, choose Instant Page, click Create and select the Instant Form tab. [M]
3. **From Leads Center.** Forms can be created and shared across Ads Manager and your Business Account. [M]
4. **From a website address with the AI tool** (below). [M]

A live campaign is not needed to create a form. [M] Several connection guides require at least one form to exist before a CRM can be connected, so creating the form first is the usual order. [M] Form engagement metrics are on the Tools page under Instant page, and the Custom Columns control on the Instant form tab chooses which metrics to show. [M]

Sources: F287, F288, F290, F291, F328, F323, F324, F325, F327, F331, F354, F357

#### Form type: More Volume or Higher Intent
**Form type** is a setting that trades lead volume against how deliberate each submission is. The default is More Volume, which adds no review page before submission and so prioritizes volume. [M] Higher Intent adds a review screen and a CAPTCHA (a test that checks the visitor is a person) after Submit, so each lead is more likely to be a real person who meant to submit. [M] The reason is friction: every extra step loses some people, and the people who remain are, on average, more committed. [I] Higher Intent cannot be used with the Form Card format. [M] The platform does not publish how much volume or cost per lead each type changes.

Sources: F47, F167, F293, F298

#### Layouts (templates)
A **layout** is the template that decides how questions are shown. The platform's pages describe these:

| Layout | Key rules |
|---|---|
| Simple Form | Personal Information questions appear before Custom Questions [M] |
| Rich Content Form | Settings step sets language, color scheme and tracking parameters; Questions step adds personal and custom questions; a Thank You screen can be added; introduction logo recommended at 1080 pixels and display name under 60 characters; the Questions section is required and needs a purpose statement; Steps components need 2 to 5 bullet points [M] |
| Blank Form | Optional banner image recommended at 1080 pixels; the Questions section is required and needs a purpose statement; company name under 50 characters; privacy policy link required; Steps components need 2 to 5 bullet points [M] |
| Question Card | Shows one question per page; Display time estimate can be switched on; at least two Custom Questions are needed before question logic can be set [M] |
| Form Card | Works when the form has 3 or fewer questions, all Personal Information (name, email, phone); or begins with a Personal Information question (U.S. traffic only); or begins with a multiple-choice custom question [M] |

Sources for the table: F150, F211, F245, F259, F269, F270, F273, F274, F302, F303, F304, F305, F306, F310, F311, F312, F352, F353, F363.

Details by layout:

- **Classic layouts** require a Purpose Statement (a short sentence saying why you collect the information) for all form templates. [M]
- **Banner:** optional for the Form layout and not applicable to the Card layout. [M]
- **Question Card:** to create one from Tools, go to Tools and choose Instant page; during campaign creation, choosing Instant Form as the Optimization Location at ad group level is how a Card form is created. [M] A Display time estimate shows an estimated completion time, based on the average time users take, or on the maximum number of questions if logic is set. [M] The platform describes one question per page as streamlining the experience. [M]
- **Form Card:** clicking the card outside the input box sends the user straight to the Instant Form, and the card works for fields the user may have shared with TikTok before, which can be pre-filled. [M] It is not available when the form has multiple CTA buttons on the final page or a View content CTA button, nor with carousel creatives or display or inventory card add-ons. [M] It also cannot be used when a custom disclaimer is enabled. [M]
- **Custom components** work in all layouts except card layouts and are added with Add component at the bottom of the Content tab. [M]

Sources: F151, F152, F166, F243, F244, F245, F275, F276, F292, F294, F302, F303, F304, F305, F363

#### Questions and fields
Questions fall into two groups. **Personal Information questions** ask for standard contact details and are auto-filled from the logged-in TikTok user's details when possible. [M] **Custom Questions** are the business's own.

| Group | Fields offered |
|---|---|
| User information | First name, last name, name [M] |
| Contact information | Phone number, email, address, country, province/state, city, postal/zip code [M] |
| Work information | Company name, job title, work email, work phone number [M] |
| National ID | CPF (Brazil), DNI (Argentina and Peru), RUT (Chile), CC (Colombia), CI (Ecuador), RFC (Mexico); only certain markets; one National ID type per form; format checked only, not validity [M] |
| Custom Questions | The advertiser's own questions; the pages name multiple-choice and image types [M] |

Sources for the table: F129, F130, F154, F256, F257, F258, F278, F279.

The Phone field goes in the Personal information section. [M] A multiple-choice question can be set as the form's **Qualifying Question**, a question whose answer decides whether the lead counts as preferred. [M][I] One page says the Qualifying Question must be a Custom Question of multi-choice or image type; the Blank Form page says Qualifying Questions are allowed only for the Multiple Choice type. [M] The pages therefore differ for non-multiple-choice types, and a multiple-choice question is the safe choice under either page.

To ask everyone the same Multiple Choice question before conditional questions, map every answer to the same question number. [M] With Conditional Answer questions, the questions and their order are the same for every user and only the answer options change. [M]

Sources: F128, F246, F247, F254, F267, F272

#### Logic settings
**Logic Settings** decide what happens after each answer. The three actions are Go to the next question, Complete all custom questions, and Exit Form. [M] The rules:

1. Logic Settings apply only to Custom Questions, not to Personal Information questions. [M]
2. Set up all Custom Questions first; once Logic Settings is enabled, question order can no longer be changed. [M]
3. Every Custom Question must be linked to Logic Settings or the Logic Map shows an alert. [M]
4. In the Blank Form, Logic Settings are allowed only when the form has more than two custom questions; for Question Card, at least two Custom Questions are required before logic can be set. [M] The two pages give different thresholds because they describe different layouts. [I]
5. The updated Logic Settings need a new form, or a copy of a form built on Simple Form, Rich Content Form, Question Card or Blank Form, and are not available to all advertisers at this time (as of December 2026). [M]
6. With logic, you can set separate Final Pages for preferred and not-preferred leads. [M]

Using the Exit Form action may raise your cost per lead. [M] The reason is that the form ends early for some people, so fewer submissions result from the same ad spend. [I]

Worked example. A form has one multiple-choice qualifying question, "Do you own your home?", with answers Yes and No. The Yes answer goes to the next question and the No answer uses Exit Form. If 1,000 people open the form and 400 answer No, 400 never reach submission and at most 600 can become leads, so at an unchanged spend the cost per lead rises compared with a form that lets everyone submit. [I]

Sources: F11, F248, F249, F250, F251, F252, F253, F255, F271, F297, F306, F307

#### Business Locator, disclaimers, privacy and the Final Page
A **Business Locator** question lets the person choose a business location. It is not available to all advertisers at this time. [M] Each question can include only one location set, and a set holds up to 300 locations. [M] Each location needs a unique code of up to 20 characters that is not shown on the form. [M] Phone numbers, description, website and hours are optional and not shown to end users. [M] A location set can be reused across forms, and the Final Page can optionally send each lead to the landing page of their chosen location if you added a landing page URL for each. [M]

Every Instant Form needs a privacy policy URL, and an existing one can be reused. [M] The form also needs a company name, limited to under 50 characters in the Blank Form. [M] A custom disclaimer can be added; disclaimers marked as required must be accepted before the user can submit. [M] For SMS follow-up, customized consent must be added to the form. [M]

Every Instant Form must have a Final Page. [M] On the Final Page tab, gated content (PDFs or images) can be attached to the CTA button on the Thank You page. [M]

Sources: F48, F49, F127, F173, F174, F289, F273, F295, F296, F313, F314, F315, F316, F329

#### AI assistance: AIGC for forms and direct messages
**AIGC** (AI-generated content) is TikTok's tool for generating Instant Forms and direct message templates from a website, existing forms or text descriptions. [M]

1. In a first lead campaign nothing is generated by default; create a form manually or use AIGC with a website URL. [M]
2. After a website URL is entered, TikTok automatically generates a form from it using AI. [M] Only static website forms convert; forms with logic-based flows are not supported. [M]
3. If you change the URL you can choose between previously generated forms and newly generated ones. [M]
4. Existing Instant Form users have their most recent form from the past 90 days attached automatically, and can always create a new form manually or pick one from the library. [M]

To convert an Instant Form into a direct message chat template, select Instant form and TikTok direct message as optimization locations. [M] The form must meet three conditions: phone and email captured by Personal Information questions or only multiple-choice custom questions, no logic-based questions, and an approved (not pending) form. [M] Phone and email cannot both be converted; if both are present, only the phone number is captured. [M] Users new to direct messages who have form history get a template from their last used form, with multiple-choice questions moved into the chat. [M] If the form is not eligible, TikTok generates a template from high-performing templates in the advertiser's industry. [M] To avoid a generated template, click Convert from form to choose another form or Create New to start from scratch, and click Review to validate a generated template before publishing. [M] With Website, Instant form and TikTok direct messages all selected, end-to-end AIGC creates a form from the website and then a chat flow from that form. [M]

Automated chat, the follow-on chat tool, supports simple text questions, contact information collection and business info sharing messages, as multiple choice or open-ended questions in a fixed sequence. [M] The platform advises short, easy questions and ending the chat by asking for contact details. [M] Section 2.8 covers messaging ads in full.

Sources: F5, F62, F224, F225, F226, F227, F228, F229, F230, F231, F232, F233, F234, F235, F236, F237, F238, F239, F240, F241, F242, F337

#### Sharing, editing and replacing a form
After the form is built, it behaves like a published document:

1. A completed form cannot be edited, but can be copied and saved as a new form; it also cannot be deleted. [M] Before it is published it can be replaced or edited. [M]
2. A published form's questions and text cannot be edited; to change them, create a new form and attach it to each ad creative one by one, because replacing it in one ad does not change others. [M]
3. The name can be edited in draft or published status: hover over the name in Tools > Instant page and click Edit Name. Ads show the new name. [M]
4. Replacing a form during a live campaign is not recommended because it pauses delivery and can raise cost per lead. [M] Each form has its own page ID, so replacing it changes the campaign's page ID, the CRM must be reconnected, and some fields can be NULL (empty) when lead files are downloaded at ad level. [M]
5. Deleting a CRM connection disconnects the form, and you stop receiving its leads. [M] You can edit field mapping or delete the connection. [M]
6. To share a form to Ads Manager, click Link accounts and select the ad account; a Shared label then appears under Instant page. [M] A lead form added to an organic post is linked to that video, and a Get quote tag appears after publishing. [M]
7. Downloaded lead data for a form includes all leads from that form, even if used in several ads. [M]

Sources: F50, F286, F299, F300, F301, F318, F319, F320, F321, F322, F345, F346, F347, F348, F349, F350, F351, F358, F359, F360, F361, F362

### 2.4 Phone verification and spam control

#### What phone verification is
[**Phone verification**](14-glossary.md#phone-verification) is the set of automatic checks that TikTok runs on a phone number typed into an Instant Form, to block numbers that cannot be reached. [I] The platform's pages describe three separate checks. Two run on every supported form and one only in some countries.

| Check | What it tests | Setup needed | Where it applies |
|---|---|---|---|
| Format validation | Whether the number looks valid for the chosen country code, before the form is submitted | None | Supported Instant Forms [M] |
| Country match | Whether the number's country code matches a country you target | Switch on "Only allow local phone numbers from targeted countries" (optional, can be turned on or off) | Forms with country targeting on [M] |
| Activity verification | Whether the number is active | None; automatic | Supported countries only [M] |

Sources for the table: F145, F146, F147, F148, F265, F266.

#### How each check works
**Format validation.** A valid number contains only numeric characters, has the length required for the selected country code, and begins with a valid starting digit for that country. [M] The form pre-selects the country code from the user's TikTok account country. [M] The Phone field goes in the Personal information section of the form. [M] Reason: the check runs against the country code, so a number that is the wrong length for that country is rejected on the spot, before it can become a lead. [I]

**Country match.** With country targeting on, the number's country code must match a targeted country. [M] Worked example: a campaign targets only Singapore and Malaysia and the toggle is on. A person whose number carries another country's code is stopped from submitting, so no lead from outside the target markets is created through the phone field. [I] The setting is optional.

**Activity verification.** The platform supports it in Japan, Malaysia, Iraq, Singapore, Thailand, Kuwait, Indonesia, Pakistan, the Philippines, Nigeria, Cambodia, Oman and Bahrain. [M] In those countries, submissions with inactive phone numbers are not counted as leads and are removed from Leads Center and from connected CRMs. [M] Worked example (illustrative numbers): if a supported-country form receives 100 submissions and 12 have inactive numbers, 88 count as leads. [I] If the campaign spent 440 dollars, the cost per lead computed on the counted leads would be 440 ÷ 88 = 5 dollars. [I] The pages do not say whether removed submissions are also removed from billing or from the optimization result, so this arithmetic only shows how the count changes.

Sources: F31, F141, F142, F143, F144, F145, F146, F147, F148, F149, F265, F266, F267

#### Other spam defences in a form and in messaging
- **Higher Intent form type.** The review screen and CAPTCHA after Submit are described by the platform as a check that the lead is a real person. [M] See section 2.3 for the trade-off with volume.
- **Professional Inbox spam folder.** In the Professional Inbox for Businesses, messages can be filtered by Unread, Starred, Ads, Leads, Unanswered and Spam, and several chats can be deleted, starred or marked as spam at once. [M] On iOS, swipe left on a chat and tap Spam; on Android, long-press the chat and tap Spam. [M] A chat marked as spam moves to the Spam tab automatically. [M] To undo, swipe left and tap Not spam on iOS, or long-press and tap Not spam on Android. [M] Spam chats cannot be starred or unstarred. [M]
- **Targeting.** If broad targeting lowers lead quality, the platform says to narrow the audience with more available options. [M]
- **Signal volume.** Insufficient or inconsistent signal volume weakens the models that optimize for lead quality, so a thin or irregular stream of outcome reports reduces the benefit. [M]

#### Effects on cost and quality
The platform states two effects directly. First, removing inactive-number submissions lowers the lead count. [M] Second, replacing or restructuring a form, or using the Exit Form action, can raise cost per lead (section 2.3). [M] No platform page found for this material says how much phone verification changes cost per lead or lead quality, so the size of any change is unknown.

For budgeting, the platform advises a daily budget of at least 10 times your expected cost per result per ad group for Lead Generation. [M] Worked example: if phone checks remove enough bad submissions that the real expected cost per counted lead is 6 dollars, the matching minimum is 10 × 6 = 60 dollars per day per ad group. [I]

Sources: F11, F31, F167, F388, F389, F390, F394, F395, F396, F397, F398, F399, F400, F401, F348

### 2.5 Retrieving and routing leads

Collecting a lead is only half of the job. A lead is a person's contact details, handed over through a form or a chat, and it is worth something only when someone on your side can read it, contact the person, and record what happened next. This section covers how leads leave TikTok: by hand, by a connected tool, or through code. The next section (2.6) covers how information flows back the other way.

#### Where leads are stored, who can see them, and for how long
**What it is.** Leads from an Instant Form are stored in [**Leads Center**](14-glossary.md#leads-center), a page you open in TikTok Ads Manager from the Tools menu in the top navigation [M]. You can also reach the same data in Ads Manager itself, in a connected [**CRM**](14-glossary.md#crm), and, for developers, by downloading it through the TikTok Marketing API [M]. A CRM (customer relationship management system) is the software where a sales team records every person it talks to and what happened in each conversation; HubSpot and Salesforce are examples [M].

**Why the system behaves this way.** Leads contain personal information. TikTok states that lead data and personal information are encrypted and can be viewed only by clients with Admin permission in Ads Manager, in Leads Center and in the connected CRM [M]. For that reason, the permissions table lists only the Administrator role as able to download leads, and Leads Center pages repeat that only Admin members can access, manage and download leads [M]. The Admin can assign leads to other members, and each assignee then receives admin authority over leads [M].

**What is not collected here.** Leads that people leave directly on your own website are not synced to Leads Center or to Ads Manager [M]. Only leads created inside TikTok (Instant Forms and messaging) arrive there.

**Retention.** Collected leads expire and become unavailable 90 days after collection [M]. Worked example: a lead collected on 1 March is available up to about 30 May (30 days remain in March, then 30 in April, then 30 in May, which makes 90) [I]. After that date you cannot download it from TikTok, so a team that exports once a quarter loses the oldest leads.

**Common mistakes.** Giving a salesperson a normal (non-admin) role and expecting them to see leads; waiting longer than 90 days to export; expecting website-form leads to appear in Leads Center.

Sources: F418, F419, F465, F410, F466, F468, F490, F491, F718

#### Downloading leads by hand
**What it is.** A manual download produces a spreadsheet of the leads in a chosen period. It needs no integration and is the right first test of a new form.

Steps:
1. Sign in to TikTok Ads Manager on a computer. Leads can be downloaded only from the PC version of a web browser, not from the phone app [M].
2. Open Tools, then Leads Center [M].
3. Optionally sort the leads. They can be sorted by submission source (Profile page, Video or Live) and by time [M].
4. Select the time range you want [M].
5. Click the download icon in the top right corner of the navigation banner [M]. In Web Business Suite the equivalent Download button sits on the right side of the Leads Manager screen [M].
6. Choose the file format: XLSX (Excel) or CSV [M].

**Decision it drives.** The sort by source tells you whether leads come from a profile, a video or a LIVE session, so you can compare the sources of your leads without a CRM [M].

**Common mistakes.** Using a non-admin account (the download icon is not available to it); trying on a phone.

Sources: F410, F419, F420, F421, F467, F469, F470, F576

#### Connecting a CRM or email tool so leads flow automatically
**What it is.** An integration copies each new lead from TikTok to another system the moment it is created, so nobody has to download files.

**Where it appears.** In Ads Manager go to Tools, choose Leads Center, then click Connect CRM; this is one of three access paths [M]. You can also connect a CRM while building the form, if you already have one integrated on TikTok [M]. To change an existing connection, open the campaign or Instant Form page under Tools and click Download Leads [M]. The Google Sheets connection can start in three ways in Ads Manager, one of which is Tools, then Leads, then Connect CRM [M].

**Which tools are supported.** TikTok lists HubSpot, Salesforce Sales Cloud, Zoho CRM, Google Sheets, Zapier, LeadsBridge and Albato as supported integrations [M]. Leads can also sync to a CRM through Zapier, LeadsBridge or Custom APIs [M]. Other help pages cover Klaviyo, Mailchimp, Constant Contact, Pancake and Privyr, listed below.

**Authorization step.** When you authorize a connection, three access boxes must be ticked: Ad Account Management, Creative Management and Lead Management [M]. You can manage these permissions later in the TikTok for Business user settings page [M]. Where the tool sends email or SMS to your contacts, you must also acknowledge consent by ticking the check icon on the disclaimer box [M].

| Tool | Requirements and behavior stated by TikTok |
|---|---|
| Any CRM connection | A TikTok for Business account with admin access [M]. |
| Google Sheets | Google Drive login and editor access to the specific spreadsheet; admin access to the Ads Manager account [M]. Only leads created after setup are synced; older leads must be imported by hand [M]. Several forms can feed one sheet, but one form's leads cannot go to several sheets [M]. As of December 2026 the feature is described as not yet available to all advertisers and as in testing [M]. |
| Salesforce Sales Cloud | Enterprise or Unlimited Edition of Salesforce [M]. Admin access to the ad account used [M]. During setup you apply for permission to manage leads from your TikTok account [M]. Installing the TikTok App module requires Salesforce Admin status and should use "Install for All Users"; if it was installed for "Admin Only", the login step also needs Salesforce Admin status [M]. |
| HubSpot | Start from Tools, then Leads Center [M]. You can remove the integration from Ads Manager at any time, or uninstall the TikTok app inside HubSpot [M]. Leads already synced stay in HubSpot, and no new TikTok leads sync after removal [M]. |
| Klaviyo | At least one Instant Form must already exist; the Klaviyo account needs at least one list, or you can create one during setup [M]. Admin access to the designated ad account [M]. TikTok must be allowed to access Account, Events, List, Profiles and Subscriptions [M]. Leads sync into the list you choose [M]. A list created through TikTok defaults to double opt-in (the person must confirm their subscription by email); switching it to single opt-in is done in Klaviyo and needs admin access there [M]. All form fields, including consent records, can be mapped [M]. Klaviyo contacts can also be imported into Ads Manager to build audience lists [M]. |
| Mailchimp | Admin access to the TikTok ad account used [M]. You tick a box confirming you understand the rules for subscribed contacts, and choose the subscription status (such as subscribed or non-subscribed) that new contacts receive [M]. Once saved, new leads are pushed to the connected Mailchimp audience automatically [M]. |
| Constant Contact | A Constant Contact account with access to the Lead Gen & CRM platform; the integration appears there as "TikTok (New!)" [M]. The third-party tool LeadSync needs no API keys and renews tokens automatically for TikTok and Constant Contact [M]. |
| Albato | Authorize access to your ad account and agree to the Platform Service Agreement; connect from Tools, Leads Center, Connect CRM [M]. |
| LeadsBridge | At least one Instant Form must exist first; admin credentials for LeadsBridge are needed [M]. |
| Zapier | As of December 2026 the Leads Center to Zapier feature is described as in testing and not available to all advertisers [M]. |
| Pancake | A Pancake account is required before you set up the TikTok integration [M]. |
| Privyr | The TikTok sign-in step may fail on some mobile devices; use the desktop site in a mobile browser, or a laptop [M]. |

**Naming fields for your CRM.** When you build the form you can give each field a custom field name. It changes only the column name in the exported lead data or the CRM, and users never see it [M]. Worked example: the visible question "Your phone number" can be given the custom name `mobile_phone`, so the exported column matches a CRM field called `mobile_phone` and no manual re-mapping is needed [I].

**Troubleshooting wrong formatting.** If leads look badly formatted in a third-party CRM, first download them from Ads Manager's Lead Export to see whether the problem exists in TikTok itself [M]. If fewer than 10% of leads are incorrectly formatted, the cause is probably the input format (what people typed) [M]. A particularly high share of badly formatted leads may point to a problem in TikTok's system [M].

**Common mistakes.** Connecting before any form exists (Klaviyo and LeadsBridge require one); forgetting that Google Sheets syncs only new leads; assuming a Klaviyo list sends to subscribers at once when double opt-in holds sends until each person confirms.

Sources: F409, F414, F425, F426, F427, F428, F429, F430, F431, F432, F433, F434, F435, F436, F437, F438, F439, F440, F441, F442, F443, F444, F445, F446, F447, F448, F449, F450, F451, F456, F457, F458, F459, F462, F463, F464, F471, F472, F473, F519, F520, F521, F524, F525, F526, F527, F528, F532, F533, F534, F535, F536, F572, F648, F697, F698, F717, F792, F793

#### A reported result
TikTok's own case study of an agency (Nurraysa) says the agency built a Question Card form to gauge user interest and sent the collected leads into a CRM through LeadsBridge. It reports that leads from the Question Card converted to customers at least 29% more often than leads from a Blank Form [M]. Worked example of what "at least 29% more often" means: if Blank Form leads convert at 10%, Question Card leads convert at 12.9% or more [I]. This is a single, platform-published case and does not show that the form type caused the difference.

Sources: F474, F475

### 2.6 CRM integration and quality signals

#### Why quality signals exist
**What it is.** A form fill is cheap to produce and says little about whether the person will ever buy. [**Lead quality**](14-glossary.md#lead-quality) is how well a lead turns into the business outcome you want, such as a qualified conversation or a sale. A [**postback**](14-glossary.md#postback) (also called a signal postback) is a message you send back to TikTok after the lead was created, saying what happened to that lead later, for example "contacted" or "became a customer". The CRM is the place where those later outcomes are recorded, so it is the usual source.

**Why the system behaves this way.** TikTok's delivery system learns from the events it is told about. After you send signals from your Pixel (a snippet of code on your website that reports visitor actions) or from your CRM, the system uses those events to find users who are more likely to convert [M]. If it only ever hears "form submitted", it can only learn to find people who fill in forms. If it also hears "became a qualified lead", it can learn to find people who resemble the qualified ones.

**Who it suits.** TikTok says lead quality optimization suits advertisers with longer sales funnels, several trackable events, and a goal of more deeper-funnel conversions [M]. For best results, send upper- and deeper-funnel events back through website, offline or CRM data connections, mapped to standardized events [M]. TikTok also says the feature does not guarantee results or benefits [M].

Sources: F487, F488, F489, F496

#### What you need before you start
1. **A way to match the later outcome to the original lead.** Advertisers using an Instant Form should keep the TikTok Lead ID next to the CRM record, because it is the preferred matching identifier [M]. For a CSV upload each row needs an event type and a timestamp, plus at least one of: lead_id, email (hashed or raw) or phone (hashed or raw); click_id is optional [M]. (Hashing means converting a value to a scrambled code so the raw email or phone number is not sent.)
2. **Permissions.** The CRM integration must be allowed to read the CRM record and send updates to TikTok [M]. Events API setup requires admin access to the TikTok Ads Manager account and access to the CRM or server that stores lead outcomes [M]. Other tools need admin credentials for that tool and for your CRM [M].
3. **Honest events.** Events must carry valid timestamps and must be sent only when the matching lifecycle action actually happens [M].
4. **No double counting.** Choose one primary postback method and do not send the same event by more than one route unless deduplication is in place; duplicate CRM events must be prevented or deduplicated before going live [M].

Sources: F478, F479, F483, F484, F485, F486, F547, F462, F455

#### Choosing a postback route
| Route | What it is | Lead Status field | Timestamp field |
|---|---|---|---|
| CRM integration (one-click or a partner tool) | The tool reads your CRM and sends updates for you [M] | Mandatory [M] | Not used [M] |
| Events API | An automated server-to-server connection (your server calls TikTok's interface directly); recommended when you need automation or have a custom CRM [M] | Mandatory, called `event` [M] | Optional, called `time` [M] |
| CSV upload | A spreadsheet file you upload by hand | Mandatory, called `event_type` [M] | Mandatory [M] |

**One-click CRM integration** is currently supported only for Google Sheets [M]. It can be set up for lead export only (leads from Ads Manager to the sheet), for signal postback only (signals from the sheet to Ads Manager), or for both [M]. If you want only the postback, you can skip steps 10 to 13 of its setup [M]. Postback setup needs admin credentials for Google Sheets and admin access to the Ads Manager account [M].

Sources: F478, F479, F480, F481, F482, F492, F493, F494, F455, F567

#### The data loop, step by step
1. **Create the event set.** In Events Manager (the TikTok area for data connections; reach it by hovering over Tools and selecting Events), choose Connect data source, select CRM, and name the event [M]. Mapping CRM events needs access to Events Manager [M].
2. **Collect the lead and keep its ID.** The form creates the lead; store the Lead ID with the CRM record [M].
3. **Record outcomes in the CRM.** Each time the lead moves (for example from "new" to "contacted"), the CRM stores the new status and time.
4. **Send the outcome back by your chosen route.**
   - *Events API:* the CRM Event Set ID is shown in the top left corner of Events Manager and is needed to complete postback [M]. Choose Manual setup when connecting a CRM event set [M]. Create an access token with Generate access token [M]. Send events to `/event/track/` with `event_source` set to `crm` and `event_source_id` set to the CRM Event Set ID [M].
   - *CSV:* the file must be .CSV and saved as UTF-8 to avoid garbled characters [M]. Besides "Submit Form", include the other deep-funnel events under `event_type` [M]. TikTok suggests uploading updated signals weekly [M].
   - *Partner tools (Zapier, LeadsBridge, Albato, Make, Pancake):* choose the tool as the integration platform after selecting your CRM, and map the required Lead Status field [M].
5. **Format times correctly.** `event_time` is a Unix timestamp in seconds (the number of seconds since 1 January 1970) for when the lead status changed [M]. Dates must be in GMT (UTC-0) [M]. Worked example: 1 January 2026 at 00:00 GMT is 1767225600 [I].
6. **Validate.** Postback data can take about 10 minutes to sync, so check for attributed events within 10 minutes of setup [M]. Setup is complete when the matched events number is greater than 0 [M]. After a CSV upload most uploaded leads should appear within 15 minutes, and all of them can take up to 2 hours to show on the dashboard [M]. Seeing "No recent activity" is normal for a new campaign or a first-time postback setup [M].
7. **Keep sending.** TikTok recommends sending full-funnel and full-channel CRM events to get a higher match rate and attribution rate [M].

**Languages.** CRM signal event names are accepted in 19 languages: Arabic, Chinese (Simplified), Japanese, English, Spanish, French, German, Russian, Italian, Korean, Turkish, Thai, Vietnamese, Indonesian, Malay, Portuguese (Brazil), Swedish, Polish and Czech [M]. Multi-language signals are accepted only for CRM signal postback [M]. Non-English names may show minor display differences on the mapping screen, but backend matching and optimization are not affected [M].

**Common mistakes.** Sending times in local time instead of GMT; sending an event before the action happened; sending the same event by both a partner tool and a CSV; saving the CSV in another encoding.

Sources: F478, F512, F513, F539, F544, F547, F548, F549, F550, F551, F552, F556, F558, F559, F560, F561, F562, F563, F564, F565, F566, F570, F571, F531, F538, F452, F553, F554, F555, F529, F540

#### Mapping CRM events to four funnel stages
**What it is.** Your CRM may use dozens of status names. TikTok asks you to group them into four defined funnel stages in Events Manager [M]. All CRM events, standard or custom, can be mapped this way [M]. Up to 3 CRM events can be added to each stage [M]. The pages available do not state in these passages what Stage 1 to Stage 4 each stand for; the mapping screen is where you assign your own statuses to them.

**Why it matters.** The system needs enough events per stage to learn. TikTok recommends more than 50 signal postbacks within 14 days for stable optimization, and grouping event types helps reach that volume [M]. The funnel is created automatically, typically within one day after 30 or more CRM events have been received [M]. A Deep Funnel Optimization campaign can optimize the 2nd, 3rd or 4th stage only if that stage meets the listed volume requirements [M]. The Change Log tab in Events Manager records changes to the CRM funnel from 2025-11-13 onward [M].

Sources: F514, F530, F537, F543, F541, F542, F545, F546, F511, F575

#### How the optimization treats the stages
**Definitions.** [**Deep funnel optimization**](14-glossary.md#deep-funnel-optimization) (DFO) means optimizing delivery toward events further down the sales path than the form submit. TikTok Events Manager is abbreviated TTEM. A [**Custom Conversion**](14-glossary.md#custom-conversion) is a Standard Event (a predefined event such as Add to Cart) narrowed by rules you set; for example, Add to Cart only when the value is above 100 USD [M]. A raw Custom Event (an event you named yourself) cannot optimize ads by itself and must be mapped to a Standard Event first, which is also required before rules can create a Custom Conversion [M].

| | Pixel signals | CRM signals |
|---|---|---|
| What the campaign optimizes toward | A Standard Event or a Custom Conversion defined in TTEM [M] | All events from Stage 2 onward by default (Stages 2, 3 and 4 combined) [M] |
| Where you set it | Campaign: under Optimization locations choose Website and the matching Pixel data source, then pick the Optimization event [M] | No toggle in campaign creation; DFO runs always on in the background [M] |
| Per campaign or account | Each Pixel-based campaign can target its own event or Custom Conversion [M] | Starting stage and events per stage are set only in TTEM and apply at account level to all campaigns [M] |
| Change the start | Change the event in the campaign | Change the Optimization Start Stage in TTEM to Stage 3 or Stage 4 [M] |
| Target CPA control | Cost Cap bidding with a target CPA is covered in 2.7 | Not currently available for CRM signals [M] |

**How results are counted.** The optimization event you chose appears under the Conversions column in reporting [M]. In a linear CRM funnel through Stages 2, 3 and 4, one user journey counts as one conversion, and mapping events across the three stages shows a deduplicated total in the Conversions column [M].

**What changed.** DFO is becoming an automated backend strategy and no longer appears as a standalone option in campaign creation [M]. After the upgrade, campaigns optimize across all deeper-funnel events (Stages 2 to 4) [M]. Only newly created or duplicated campaigns follow the new event-mapping flow automatically; campaigns created before the update keep running unchanged [M]. Existing DFO campaigns using CRM signals can switch with the Switch Funnel button in the Events Manager banner, and advertisers with legacy DFO campaigns using CRM signals can opt in manually to the new event-mapping experience [M].

Sources: F413, F496, F497, F498, F499, F500, F501, F502, F503, F504, F505, F506, F507, F508, F509, F510, F515, F516, F517, F580, F636, F637, F678, F679, F750, F751, F764

#### Worked funnel example (illustrative numbers)
Assume a campaign spends 3,000 USD in 14 days and produces 1,000 leads [I]. The CRM statuses are mapped so that Stage 2 is "qualified by phone", Stage 3 is "meeting held" and Stage 4 is "customer" (the mapping is the advertiser's own choice) [I].

| Step | Count | Rate from previous step | Cost per event (3,000 / count) |
|---|---|---|---|
| Leads (form submits) | 1,000 | n/a | 3.00 USD |
| Stage 2 events | 300 | 30% | 10.00 USD |
| Stage 3 events | 90 | 30% | 33.33 USD [I] |
| Stage 4 events | 27 | 30% | 111.11 USD [I] |

Reading the table [I]:
- Under the default start stage (Stage 2 onward) a customer who passed Stages 2, 3 and 4 counts as one conversion, so the Conversions column would show 300, the deduplicated number of people who reached at least Stage 2.
- Against the recommendation of more than 50 signals in 14 days, Stage 2 (300) and Stage 3 (90) pass, but Stage 4 (27) does not. Setting the start stage to Stage 4 would therefore feed the system too little data. Adding up to 3 related events to the Stage 4 group, or staying at Stage 2 or 3, raises the volume.
- The cost per customer (111.11 USD) is what the business cares about, but the system can only optimize toward it once enough Stage 4 events exist.

**Common mistakes.** Changing the start stage for one campaign (it is account-wide); choosing a deep stage with too few events; expecting a target CPA control with CRM signals.

Sources: F505, F506, F507, F508, F510, F511, F541, F543, F546, F580

### 2.7 Lead optimization goals

**What it is.** A [**lead optimization goal**](14-glossary.md#lead-optimization-goal) is the outcome you tell the delivery system to find more of: it shows your ads to the people it predicts are most likely to produce that outcome. Choosing it is a decision about what the system is rewarded for, so a goal that is easy to reach (a click) usually gives more volume and less quality than a goal that is hard to reach (a qualified customer) [I].

**Why the choice has several parts.** In Ads Manager you choose the objective, the destination, the optimization goal and the optimization event, and a promotional offer can require exactly the combination the offer shows [M].

| Goal or signal | Where it applies | What the system aims for | Condition or note |
|---|---|---|---|
| Lead optimization goal with the direct message optimization location | TikTok Direct Messaging campaigns | Leads through direct messages | Available only for the Lead optimization goal in the markets the help page lists [M]. The market list is not reproduced in the material available here. |
| Pixel event (Standard Event or Custom Conversion) | Website-based lead campaigns | The event you pick in the Optimization event dropdown | Each Pixel-based campaign can target its own event [M]; the chosen event shows under Conversions [M]. |
| CRM signals (DFO) | Instant Form lead campaigns with a CRM postback | All events from Stage 2 onward by default | Runs in the background with no toggle; no target CPA control [M] (details in 2.6). |
| Clicks (instant messaging) | Facebook Messenger, WhatsApp, Zalo, LINE, or an Instant Messaging URL | Clicks to the chat | Available for all instant messaging apps, including advertisers who have not integrated a Messaging Partner [M]. |
| Conversations (instant messaging) | Facebook Messenger, WhatsApp or Zalo only | Conversations | TikTok recommends it [M]; set up the Messaging Partner integration first (see 2.8) [M]. |
| Lead and conversation goals | TikTok Direct Messaging ads; other messaging platforms | Leads or conversations | Other platforms only if integrated with a Messaging Partner [M]. |
| Get leads (Promote) | Promote tool (see 2.9) | TikTok messages, phone calls, form leads, or messages in other messaging apps | [M] |

#### Budget and learning rules for lead campaigns
TikTok's best-practice page for Smart lead generation campaigns gives these rules [M]:
- Set the daily budget to at least 10 times your average daily CPA (cost per acquisition, the cost of one lead or event). Worked example: if the average CPA is 8 USD, the daily budget should be at least 80 USD [I].
- Base the Cost Cap target CPA on the last 7 days of historical data [M]. (Cost Cap tells the system to keep average cost at or near your target.)
- Run the campaign for 7 days without significant edits to bid, audience or creative; changes during the first 7 days of the learning phase are not recommended [M].
- After the learning phase, monitor CPA over three days, and increase the budget by no more than 50% per day while stabilizing it [M]. Worked example: from 80 USD, the first allowed step is 120 USD, and the next at most 180 USD [I].
- Add 2 to 5 new creatives without deleting existing ones, and never more than 10 at once [M].
- Optional controls in Advanced settings: dayparting (show ads only in set operating hours) and a minimum age of 18 or 25 [M].

**Common mistakes.** Choosing a deep-funnel goal without enough events; editing the campaign daily in the first week; a budget below 10 times CPA, which leaves few results per day for the system to learn from [I].

Sources: F578, F579, F413, F503, F504, F499, F508, F602, F607, F617, F618, F620, F627, F518, F682, F768, F769, F770, F771, F772, F773, F774, F775

### 2.8 Instant Messaging Ads

#### What messaging ads are
A [**messaging ad**](14-glossary.md#messaging-ad) is an ad whose goal is to start a conversation instead of a form fill. The pages describe two families:
- **TikTok Direct Messaging ads**: the conversation happens inside TikTok's direct messages. TikTok presents the lack of any need for third-party tools as a reason to start with them [M].
- **Instant Messaging ads**: the ad sends people to another app, such as Facebook Messenger, WhatsApp, Zalo or LINE [M].

TikTok Messaging Ads are available only in some regions; the passage that says so does not list them [M]. As of December 2026 the Other messaging apps option in Promote is available only to select customers and regions [M]. Messaging ads are subject to TikTok's policies against harmful products, services and behaviors using direct messages [M]. The advertiser is responsible for legal compliance of regulated-goods content, including required disclosures [M].

Sources: F581, F598, F611, F582, F710

#### Setting up TikTok Direct Messaging ads
1. **Permission to receive messages.** The TikTok direct message permission must be Everyone; in the app this is the "Allow direct messages from" setting under Direct Messages [M].
2. **Account type.** Automatic direct message features are not available to General TikTok accounts [M]. The Professional Inbox (the business version of the inbox) is currently available to Organization Accounts, Verified Business Accounts, and Advanced Access accounts with TikTok Messaging Ads history [M]. Such account levels are examples of an [**entitlement**](14-glossary.md#entitlement): a feature that an account level is allowed to use.
3. **Who can manage chats.** In Business Center, direct message permissions are granted by selecting users under Assign new member on the TikTok accounts page and clicking Assign [M].
4. **Inbox settings.** Potential connections and Others messaging permissions default to Inbox [M]. For Organization Accounts, settings open from the three dots next to the magnifying glass at the top right of the Inbox [M]. Messaging insights shows new contacts, 24-hour response rate and message rate, and may not be available to every account [M]. After switching to a Personal Inbox you can change who can DM you [M].
5. **Welcome message.** The Greeting module (required) welcomes customers entering a new Direct Messaging chat [M]. A person re-entering a chat from different messaging ads receives the welcome message of the newest ad [M]. Users who ran DM campaigns within the past 90 days get the template prefilled from their last used template [M].
6. **Forms and cards.** Leads collected by the Form Card sync to Leads Center and any integrated CRMs [M]. The Message Card needs no extra setup in Ads Manager, but cannot be used with Display Card, Inventory Card or other interactive add-ons, with the carousel creative format, or when targeting Europe or South Korea [M].
7. **Hours.** Dayparting is on by default in the ad group; choose the days and times when you can reply [M].
8. **Reply fast.** TikTok recommends replying within 3 minutes to keep a conversation going [M].
9. **Where leads appear.** With a Conversations-goal Direct Messages campaign, the Get leads entry should appear 3 to 5 days after the campaign goes live [M].

#### Automatic messages, automated chat and Message Assistant
| Feature | Rules stated by TikTok |
|---|---|
| Automatic messages (welcome message, keyword reply, chat prompt, suggested messages) | Must be switched on before any can be set up, and the Receive messages from Everyone setting must be on [M]. Each message type sends only if its own toggle is on [M]. A welcome message can be at most 250 characters; keywords at most 40 and keyword replies at most 500 [M]. A keyword reply triggers only on an exact match [M]. New or edited messages go through a review that typically takes 1 to 5 days; the result arrives as an in-app notification within 1 to 5 business days; the text cannot be edited during approval, and any edit needs a new approval [M]. Messages under review cannot be edited but can be deleted [M]. |
| Automated chat | Choosing the Leads goal makes setting up the automated chat flow the default; you can choose response types such as collecting user contacts [M]. As of December 2026 it may not be available to every advertiser, so check with your account manager [M]. The demo image is for reference and the interface may differ by region [M]. |
| Message Assistant | An automated chat helper with a knowledge base you maintain; the knowledge base can be updated in Ads Manager, the TikTok app, or Leads Center in a web browser [M]. It supports 16 languages, including English (UK), English (US), French, German, Japanese and Vietnamese [M]. It is available only in select countries and regions, and only TikTok users in the listed testing countries can interact with it [M]. It pauses when a customer asks for a human agent, and after a manual reply it stays paused until 3 minutes of business inactivity pass [M]. It may not be available to every account; contact your account manager [M]. |

Inbox housekeeping (marking a chat as read shows a Seen status to the contact; filters; starring) is available in the Professional Inbox, and deleting a chat there is permanent and cannot be undone [M].

Sources: F403, F404, F414, F416, F417, F424, F453, F460, F523, F593, F594, F595, F597, F599, F601, F603, F604, F605, F608, F609, F631, F632, F649, F725, F757, F758, F759, F760, F762, F763, F777, F783, F784, F785, F786, F788, F794, F797, F798, F799, F800, F801, F802, F806, F809, F810, F811

#### Setting up Instant Messaging ads (other apps)
**Messaging Partners.** A [**Messaging Partner**](14-glossary.md#messaging-partner) is an integrated third-party platform (Pancake is one example) that connects the chat app to TikTok. It is needed because TikTok cannot see inside another app's chats. TikTok uses a tracking ID to tie a conversation to the ad campaign that drove it [M]. Partners scan conversations for a curated keyword list supplied by TikTok and report keyword signals back [M]. Message content stays private and is not shared with TikTok [M]. To track events on instant messaging apps, and for conversation optimization and reporting, you must connect to a supported Messaging Partner, and you can disconnect at any time [M]. Message events can be created in the partner's integration flow or in TikTok Events Manager, and after partner setup Events Manager shows the event set created there [M].

Steps:
1. Connect to a Messaging Partner before building the campaign (TikTok recommends this) [M]. If you will optimize for Conversations, set up the TikTok integration on the partner first, before selecting Conversations and your messaging event [M].
2. Pick the destination. For Facebook Messenger, WhatsApp and Zalo the destination is filled automatically and can be edited at the ad group level [M]. Messenger needs the Facebook Page ID [M]. For other destinations, including LINE, enter an Instant Messaging URL; with Clicks optimization on LINE and Zalo the destination must be Instant messaging URL, and the URL is entered at the ad creative level [M]. Other URL links currently supported are LINE, Zalo, WhatsApp and Facebook Messenger only [M].
3. Pick the goal: Clicks (Messenger, WhatsApp, Zalo, LINE or an Instant Messaging URL) or Conversations (Messenger, WhatsApp or Zalo only, recommended by TikTok) [M]. With Clicks on Messenger, WhatsApp or Zalo you may add a message event set for extra tracking [M].
4. Select the event set. For unique event sets created after 7 November (the page does not state the year) with a selected partner, the set is matched automatically using the Facebook page ID, WhatsApp number or Zalo official account entered earlier [M]. On Pancake, choose Facebook for Messenger or WhatsApp as the destination to match the app, select the event set Pancake created, and tick the consent box that agrees to send Conversation Started signals to TikTok [M].
5. Check costs. WhatsApp Instant Messaging ads need a unique phone number for the WhatsApp Business API that is not used in any other WhatsApp personal or business account [M]. Some partners, such as Pancake, may require funds in your wallet before you can reply to customers, and extra WhatsApp Business API charges are collected by the partner and passed back to Meta [M].
6. Leave dayparting (on by default) set to the hours you can answer [M].

**Contact Template (Instant Pages).** On an Instant Page, the Contact template lets people reach you by text, phone call or a third-party messaging app that provides a URL [M]. The Contact button can start a text message, a phone call, or a chat in several messaging apps [M].

**Regional note on Zalo.** The pages found here name Zalo as supported for Clicks, Conversations and Other URL, but do not say in which countries it is available [M].

**Common mistakes.** Choosing Conversations before finishing the partner setup; reusing a WhatsApp number that already has a WhatsApp account; leaving dayparting on all hours when nobody can reply within 3 minutes [I].

Sources: F568, F583, F584, F585, F586, F587, F588, F601, F606, F612, F613, F614, F615, F616, F617, F618, F619, F620, F621, F622, F623, F624, F625, F626, F627, F628, F629, F630, F633, F746, F805, F806

### 2.9 Promote for lead generation

#### What Promote is and how to open it
[**Promote**](14-glossary.md#promote) is TikTok's simplified way to pay to show a video, account or LIVE to more people, from the TikTok app or the web, without building a campaign in Ads Manager. You choose a goal ("objective"), an audience and a budget, and TikTok does the rest.

| Promote objective | What it aims for |
|---|---|
| Get leads | TikTok messages, phone calls, form leads, or messages in other messaging apps [M] |
| Get sales | Website visits, website conversions, product purchases, or maximized GMV (gross merchandise value, total sales value) [M] |
| Boost account | Video views, followers and profile views [M] |
| Boost LIVE | LIVE views and LIVE followers [M] |

Where to open it [M]:
- On a video: the Promote icon in the video's three-dot menu.
- In TikTok Studio: the Promote icon in the tools list.
- Before going LIVE: the Promote icon above the Go LIVE button; during a LIVE: the Promote icon inside the Share menu.
- On the web: tiktok.com/promote/web/main.
- To promote a video again: find it in the Order history on the Promote Dashboard.

You can start from a ready-made promotion pack with a pre-set budget, duration and audience, or from a custom promotion [M]. In the setup you choose the audience as Default audience or Create your own [M].

Sources: F607, F639, F640, F641, F642, F643, F644, F645, F646, F647, F666, F696, F699

#### Get leads: the three destinations
1. **TikTok messages (More TikTok messages).** The direct messages setting must be Everyone [M].
2. **Phone calls and form leads** are also valid destinations of the Get leads objective [M].
3. **Other messaging apps.** This option sends potential customers to external apps such as WhatsApp or Messenger [M]. It is available only to select customers and regions [M]. Supported Other URL links are LINE, Zalo, WhatsApp and Facebook Messenger only [M]. Such campaigns target only users aged 18 or older, and LIVE content or Promote for others is not supported [M]. Up to 5 videos or photos can be used as creatives [M]. The audience excludes people without the selected WhatsApp or Messenger app installed, except when Other URL is selected [M]. A Backup URL is needed when the Default URL is a schema URL (an app-opening link) that does not open [M]. A Promote campaign goes live once its order is approved [M].

Sources: F607, F610, F611, F612, F650, F651, F652, F700, F803, F804

#### Paying for Promote and getting money back
The Promote Balance is the stored amount in your Promote account that orders draw from and refunds return to [I].

| Question | Answer from TikTok |
|---|---|
| What can pay for an order? | A TikTok Coins balance, while the balance lasts [M]. Mobile payments made in the TikTok app may carry additional fees, depending on the method [M]. |
| What happens to unused money if an order closes early or fails review? | The unused balance is refunded to the Promote Balance [M]. |
| Are coupons returned? | Coupons used for an order may not be returned when the promotion ends [M]. |
| How do I withdraw the Promote Balance? | Withdrawals are paid back to your bank account; on Android and in European countries, click Withdrawal on the Promote Balance pages [M]. |
| Apple Pay and iOS limits | Balance paid directly with Apple Pay cannot be withdrawn from the Promote Balance, and Apple Pay withdrawal rules apply; on iOS only the amount paid from the coin balance can be withdrawn [M]. |
| After Promote is integrated with Ads Manager | The Promote Balance cannot be withdrawn. It can only be used for a future Promote campaign, or withdrawn by closing the Promote account [M]. Promote campaigns can then be paid from the Ads Manager account balance [M]. |

**Decision it drives.** Before linking Promote to Ads Manager, spend or withdraw any Promote Balance you want back, because afterwards it cannot be withdrawn without closing the Promote account [M].

Sources: F655, F656, F657, F658, F659, F660, F661, F662, F663, F664, F665

#### Rebates for new advertisers
TikTok describes a new advertiser campaign rebate offer that is available only to select advertisers and regions [M]. To qualify you must choose the objective, destination, optimization goal and optimization event that the offer shows in Ads Manager [M]. The daily budget is fixed as soon as you select a budget tier [M]. Making any edits or changes to the rebate trial campaign during the trial period is not allowed [M]. Ad credits are revoked if TikTok finds abnormal behavior, fraud, or violations of its terms or policies [M]. The amount of the rebate is not stated in the material available here.

Sources: F579, F589, F747, F748, F749

### 2.10 Audience rules for lead ads in the EEA, Switzerland and UK

#### The 1,000-person audience threshold
**What it is.** If the targeting location of an ad group includes any country of the European Economic Area (EEA), Switzerland (CH) or the United Kingdom (UK), the TikTok audience must be more than 1,000 people for the ad group to run [M]. An audience of 1,000 or fewer stops the ad group from being created [M].

**Why it matters for lead ads.** Lead campaigns often use narrow audiences (a customer list, an engagement audience, a small city). A narrow audience that is fine elsewhere can fall under the threshold here.

Worked example: a lead ad group targets a custom audience built from 900 people who watched your videos, in Germany. The audience is 900, which is 1,000 or fewer, so the ad group cannot be created. If the audience grows to 1,200, it passes [I]. Because the rule applies if the location includes any listed country, adding Germany to an otherwise US-only audience brings the whole ad group under the rule [I].

Countries and territories on the list, as the help page gives them [M]: Austria, Belgium, Bulgaria, Croatia, Cyprus, Czech Republic, Denmark, Estonia, Finland, France, French Guiana, Germany, Greece, Guadeloupe, Hungary, Iceland, Ireland, Italy, Latvia, Liechtenstein, Lithuania, Luxembourg, Malta, Martinique, Mayotte, Netherlands, Norway, Poland, Portugal, Reunion, Romania, Saint Martin, Slovakia, Slovenia, Spain, Sweden, Switzerland and the United Kingdom (38 entries).

**Common mistake.** Treating the rule as only for "EU" countries: the list also holds Switzerland, the UK, Norway, Iceland, Liechtenstein and several overseas territories such as Reunion and Martinique.

Sources: F684, F685, F686, F687, F688, F689, F690, F691, F692, F693

#### Audience controls for lead campaigns
- **Default or custom audience.** Promote offers Default audience or Create your own [M].
- **Narrow audience** requires one engagement type and another engagement type together [M].
- **Exclusions.** Custom or lookalike audiences can be excluded to focus on new potential leads [M].
- **Lead forecast.** For the forecast, targeting should include at least one location and a broad audience size [M].
- **Audience suggestion** is limited to allowlisted advertisers [M].
- **Geo-targeting by account level.** Audience Geo-Targeting is an entitlement of Verified Business Accounts; General accounts get standard creator tools and Advanced Access adds the Creative Hub Post Scheduler [M].
- **Restricted content.** Regulated-goods content is restricted to age-appropriate audiences and to the market where it was originally posted [M].
- **Markets.** Feature availability can change and some features depend on market or account factors [M]. If your country or region is not on TikTok's list of ad locations, TikTok may not be available there or may be unable to deliver ads to that market [M].
- **Consent.** On an Instant Form consent is required by default, so people cannot submit without ticking the consent box [M].

Sources: F423, F677, F681, F683, F695, F699, F701, F702, F703, F676

#### Bulk Import and Export for Smart+ campaigns
**What it is.** Smart+ is TikTok's automated campaign type; Bulk Import and Export lets you build or edit many Smart+ campaigns in a spreadsheet instead of one by one. It is opened from the left-hand menu in Ads Manager under Bulk Import/Export [M]. Smart+ is now a supported ad format option there [M].

| Item | What the page says |
|---|---|
| Sales destinations | Website, App, and Website + App [M] |
| Budget | With CBO (campaign budget optimization) on, budget type rules are enforced, including the same budget type across ad groups, and the campaign budget amount is required [M] |
| Optimization events | Can be set, such as Add to Cart, Purchase and View Content [M] |
| Creatives | Up to 45,000 video creatives per campaign by bulk upload [M]; up to 5 ad texts per ad [M]; multiple post IDs can be used [M] |
| AI-generated content | Creatives with AI-generated content require the AI-generated content field to be declared [M] |
| URL | The Web URL field fills in automatically when Website URL is selected [M] |

Two limits apply under different conditions. The bulk-upload limit is 45,000 video creatives per campaign. A video walkthrough says a Smart+ ad built by hand in Ads Manager takes up to 30 videos and 5 ad texts [S]; no official page found confirms the per-ad numbers of that manual build.

For store-location questions, a downloaded bulk location template, once edited, is uploaded back on the location management page to import locations [M].

Sources: F668, F669, F670, F671, F672, F673, F674, F675, F694, F726, F727, F728

### 2.11 Practitioner guidance on lead ads

The practitioner evidence for this module is collected in the evidence block below. This section keeps the form-building limits and platform checks that the guidance depends on, because advice such as "make the form short" only helps when you know what the form allows.

#### Form limits and checks
| Item | Limit or rule |
|---|---|
| Product Details headline and description | Headline under 30 characters, description under 50 [M] |
| Product Details sub headline | Under 30 characters; description allows a maximum of 3 bullet points [M] |
| Product Details carousel | Maximum 5 sets of images and texts [M] |
| Testimonials | One row with 2 or 3 columns, maximum 3 rows [M]; the page lists the title as under 3 characters and the description under 100 [M] |
| Introduction logo, display name | Logo recommended at 1080 pixels; display name under 60 characters [M] |
| Custom Components | The page lists these blocks: product details and benefits, testimonials, steps, about us, FAQ, text, image and carousel (8 types); they can be reordered by dragging [M] |
| Welcome Page / Final Page | Welcome Page is the first page of a Card layout form, required for Card layout only; the Final Page is required and holds headline, description and call-to-action buttons or links [M] |
| Custom question types | Short Answer, Multiple Choice (up to 10 options), Appointment Scheduling, Conditional Answer and Image Question (up to 8 image options) [M] |
| Conditional Answer CSV template | Maximum 5 questions in Columns A to E; second row left blank [M] |
| Qualifying Question | Sorts leads into Preferred or Not Preferred, set by toggling it on and choosing a Preference tag per answer, and can send each group to a different Final Page; Exit Form is recommended only for strict filtering [M] |
| Privacy section | Needs your Company Name and a privacy policy link starting with http:// or https:// [M]. Consent is required by default; tick Optional to make the checkbox optional; turn on Custom disclaimer to add your own text [M]. TikTok states its disclaimer guidance is not legal advice [M] |
| Form Card | Not available if the form has a Custom Disclaimer [M], nor, for a U.S. audience, with the High intent form type or Logic Settings 2.0 [M] |
| Personal information fields | Demographics includes gender; Date of birth uses dd/mm/yyyy (day/month/year) and must be picked by hand, without autofill [M]; National ID supports seven types: CPF (Brazil), DNI (Argentina), DNI (Peru), RUT (Chile), CC (Colombia), CI (Ecuador) and RFC (Mexico) [M] |
| Gated content | Choose PDF or image; a PDF must have open access (anyone with the link can view); if adding the link errors, paste the URL manually [M] |
| Completing the form | Clicking Complete fails while a required section is incomplete; a red exclamation mark marks the section [M] |

**Autofill.** Autofill lets a user save details to the device and be prompted before filling next time; TikTok saves information only if the user chooses [M]. It currently works on third-party web pages, Instant Forms and TikTok Direct Message pages reached through messaging ads, depending on product availability [M].

**Platform best practice.** TikTok's small-business guide advises lowering the barrier to response and solving the customer's problem before selling [M]. It cites a 2023 TikTok Marketing Science global study, quoted by the guide, saying TikTok users are 1.3 times as likely to sign up for ad content as users on other platforms [M].

Sources: F405, F407, F408, F476, F477, F590, F591, F592, F680, F695, F705, F706, F707, F708, F709, F711, F712, F713, F714, F715, F716, F723, F724, F739, F740, F741, F742, F743, F744, F745, F752, F753, F754, F755, F765, F776, F778, F779, F780, F787, F812, F600, F422

## 3. Practitioner evidence

#### Results and benchmarks (sections 2.1 and 2.3)
The practitioner evidence here is a single vendor blog post, dated 30 October 2026, from a company that sells lead-routing software. It repeats case results and some platform rules. None of the results can be reproduced from the data given: they come without spend, audience size or time range. The post's cost comparisons carry no source.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor blog post (LeadsBridge, 30 Oct 2026) quoting Geely Italia | Reached 1.8 million people, over 1,400 conversions and a cost per lead under €16 | Automotive; Italy; brand-new account with no audience; Smart+ Lead Generation; Instant Forms tested | Matches the platform's advice to use Instant Forms in Smart+ campaigns; nothing official covers the result |
| Same post, UAG School of Medicine | Cost per lead down 88% and cost per click down 80% versus its previous lead campaign; 2.1% conversion rate | Education; first TikTok lead campaign; Spark Ads with a TikTok lead form; region not stated | No official page covers it |
| Same post, Qatch | 32% more leads at a 24% lower cost per lead than regular lead ads | Retail; style quiz in a card layout, one question per screen; region not stated | Consistent in direction with the platform's own Question Card example (leads up 9%, cost per lead down 11%) |
| Same post, Rent. | Cost per lead as low as $4; click-through rate 27% above industry average; cost per click 16% below it; Instant Forms load 11 times faster than its website forms | Real estate; apartment listings; campaigns by local market; region not stated; load-speed figure is vendor-reported | Direction matches the platform's statement that Instant Forms load faster than landing pages; the 11-times figure is not on any official page |
| Same post, unsourced benchmarks | B2B cost per lead on TikTok about $25 to $60 versus $75 to $200 or more on LinkedIn; TikTok lead costs about 35% below comparable Meta ads | B2B; unnamed 2026 benchmarks; not tied to an account | No official page publishes cost benchmarks; treat as unverified |

Sources: F97, F99, F100, F101, F102, F103, F104, F342, F364

#### Rules relayed by the vendor (sections 2.1–2.3)
The same post repeats platform rules, which the official pages also give. A few add detail not found on an official page in this material.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor blog post, 30 Oct 2026 | Lead data stays available 90 days after submission, then is gone | Leads Center | Same as the official statement of 90 days |
| Same post | Daily budget at least 10 times the expected cost per lead | Ad group daily budget, lead generation | Same as the official rule |
| Same post | New lead forms can take up to 24 hours for TikTok to review; a form with a broken privacy policy link can be rejected | Form review | Official pages require a privacy policy link but give no review time or rejection reason in this material |
| Same post | Smart+ Lead Generation lets you set a minimum age of 18 or 25, plus location, language, audience exclusions and ad schedule | Smart+ Lead Generation | Official pages confirm broad Smart+ targeting but not these specific options |
| Same post | A website used for lead ads should track at least three pixel events | Leads sent to your own website | Official pages in this material require a Pixel event only for the rebate campaigns |
| Same post | The Higher Intent option gives fewer leads that are more likely real | Compared with the More Volume default | Agrees with the official description of Higher Intent |
| Same post | Every lead ad needs a privacy policy; the Privacy section is required in an Instant Form | All Instant Forms | Same as the official rule |

Sources: F26, F30, F40, F46, F105, F106, F107, F108, F109, F110, F167, F273, F289, F365, F366, F401

#### Account requirements (section 2.2)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor blog post, 30 Oct 2026 | A website link in a TikTok bio needs at least 1,000 followers or a Registered Business Account | Availability can vary by country | No official page in this material states the follower threshold |
| Same post | From January 2026, new ad campaigns must be linked to a real TikTok account, which ends the fake-profile Custom Identity approach | New campaigns | The Identity step in Ads Manager does link a TikTok account; a platform page states that from January 2026 all new campaigns must be linked to a TikTok account instead of using Custom Identity, with listed exceptions [M] ([source](https://ads.tiktok.com/resources/help/article/about-changes-coming-to-custom-identity?lang=en)) |

Sources: F201, F221, F222

#### Practitioner evidence
Few practitioner facts exist for this part, and none is a controlled lead-ad test. They are market context and opinion, all from a vendor blog (LeadsBridge, a tool vendor that sells lead-routing software) dated 30 October 2026.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| LeadsBridge blog, 2026-10-30 (account data cited in the post) | Perfume brand Dossier moved 20% of its GMV Max budget into a Smart+ campaign; conversion rate rose 362%, new buyer rate 311%, average revenue per buyer 52% | Ecommerce on TikTok Shop; region not stated; this is a sales, not a lead, campaign | No official page found reports this case; the official Smart+ pages describe the format only |
| LeadsBridge blog, 2026-10-30 (advertiser tip) | Retarget viewers who watched at least 50% of your previous videos when running dark-post tests (dark posts are ads not shown on your profile) | Opinion; advertiser tip for dark-post tests | No official page found covers it; official pages cover excluding custom or lookalike audiences to find new leads, which is the opposite use |
| LeadsBridge blog, 2026-10-30 (survey cited in the article) | 49% of US consumers say they have used TikTok as a search engine, up from 41% in 2024 | US consumers; survey quoted second-hand | None found |
| LeadsBridge blog, 2026-10-30 (quotes TikTok's ad tools) | Ads can reach 2.21 billion adults, excluding India | Excludes India; the figure is TikTok's own tool output as reported by the blog | No official page found states it |

Sources: F704, F815, F816, F817

## 4. Field hypotheses (untested)

#### Campaign setup and budget (section 2.1) — creator videos
These claims come from creator videos, relayed through a note-taking tool. Each is a claim to test, not advice.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "GET MORE LEADS - How To Run TIKTOK Lead Gen Ads" | Choose the Lead Generation objective at the campaign level | Open campaign creation and check the objective list | Consistent with the official setup, where the objective is chosen first |
| Same video | Ad group daily budget must be at least $20 per day, depending on expected cost per lead | Compare the budget field's warning with 10 times your expected cost per lead; at an expected cost per lead of $2 the two rules give the same $20 [I] | Partly matches: the official rule is 10 times the expected cost per result, not a fixed amount |
| Same video | Schedule lead forms to run only during business hours when staff can reach out | Run two ad groups, one all day and one with business-hour dayparting, and compare cost per lead and contact rate | Not covered by any official page; note that the rebate offer requires dayparting to be all day |
| Same video | Bidding can use a cost cap based on target cost per lead, or lowest cost | Run both in separate ad groups and compare spend pacing | Matches the official cost cap description |
| Video "TikTok Ads Instant Form Tutorial (Lead Generation Setup Step-by-Step 2026)" | Instant forms are accessed during campaign creation under the Lead Generation objective, or via Tools > Lead Center > Instant Form | Look for both paths in your account | Partly matches: the official path is Tools > Instant Page |

Sources: F32, F111, F112, F113, F114, F115, F134, F290, F393, F401

#### Account and profile (section 2.2)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "TikTok Lead Generation 2026: How to Get Leads on TikTok (Step-by-Step for Businesses)" | A business profile must convey who you help, what you do and the next step within 5 seconds | Compare click-through to your form for two profile versions | Not covered by any official page |

Sources: F223

#### Form building (section 2.3) — creator videos
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "GET MORE LEADS..." | Classic forms offer a More Volume option with fewer questions, or a Higher Intent option with a review screen | Build both and compare | Partly matches: officially More Volume has no review page; the "fewer questions" part is not stated |
| Same video | Default fields are email and name; custom options include contact info, demographics, short answer, multiple choice or appointment scheduling | Open the editor and list the fields | Partly matches the official field lists; appointment scheduling is not on the official pages in this material |
| Same video | A form needs a purpose statement and a privacy policy URL | Try to save without each | Matches the official rule |
| Same video | Leads can be downloaded from Assets > Creative > Instant Forms | Find the menu in your account | Partly matches: the official routes are the Results column, Leads Center and Web Business Suite |
| Video "How To Set Up TikTok Instant Form For Leads (Step-By-Step)" | Setup uses the Lead objective at campaign level, Instant Form at ad group level, and Instant Form at ad level or Tools > Instant Page | Walk through the setup | Partly matches the official steps |
| Same video | Instant form lead data can be connected to a CRM such as Google Sheets | Connect a test form and send a test lead | Matches the official statement that a one-click Google Sheets integration exists |
| Same video | Instant forms keep users inside TikTok, preventing them from leaving | Compare bounce between a form and a website destination | Not stated in these terms; the official page says forms load faster than landing pages |
| Same video | Instant forms can be shared across several ad accounts | Share one form to a second account | Partly matches: the official page describes sharing by linking an ad account |
| Same video | Logic settings allow qualifying questions that redirect respondents to email collection or an external URL | Build a logic map with a redirect | Partly matches: official pages describe Final Pages and Exit Form, not external-URL redirects |
| Same video | A form can be created by submitting an existing website link | Try the AI tool with a site URL | Matches the official AI tool |
| Video "TikTok Ads Instant Form Tutorial..." | Default fields are email and name; more fields include phone number, state, user info, demographics, work info and national ID | Open the editor | Partly matches the official field groups |
| Same video | Custom short answer or multiple choice questions help filter and qualify leads | Add both types | Matches the official custom questions; short answer is not named on official pages here |
| Same video | A business name and a valid privacy policy link are mandatory; a completed form cannot be edited | Try to save and edit | Matches the official rules |

Sources: F41, F47, F63, F115, F129, F130, F167, F205, F225, F250, F253, F256, F257, F273, F289, F290, F296, F299, F318, F342, F367, F368, F369, F370, F371, F372, F373, F374, F375, F376, F377, F378, F379, F380

#### Video claims to test
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video: "TikTok Attribution Manager" (via notes, no date) | For form-fill registration conversions at the bottom of the funnel, extend the click-through attribution window to 14 or 28 days | Run the same campaign with two attribution windows and compare reported conversions against CRM outcomes for the same leads | Official pages cited in this module do not give a recommended window; a platform page states that after moving to the Self-Attributing Network, new ad groups can set click-through to 1 or 7 days [M] ([source](https://ads.tiktok.com/resources/help/article/about-the-attribution-window-on-tiktok-ads-manager?lang=en)); no official page found confirms the video's 14 or 28 day windows |
| Video: "TikTok Lead Generation 2026: How to Get Leads on TikTok" (via notes) | Daily budget per ad group should be at least 10 times the expected CPA for system learning | Set the budget at 10 times, then 5 times, the expected CPA and compare the number of results per day and learning stability | Agrees with TikTok's best-practice page, which says at least 10 times the average daily CPA |
| Video: "TikTok Ads Instant Form Tutorial (Lead Generation Setup Step-by-Step 2026)" (own test) | The thank-you page supports custom text, a CTA button (such as Contact on WhatsApp) and custom URLs such as WhatsApp links | Build a form with a WhatsApp link on the final page and check on a phone that it opens the chat | Official pages say the Final Page holds a headline, description and CTA buttons or links; WhatsApp links specifically are not confirmed |
| Video: "TikTok Lead Generation 2026: How to Get Leads on TikTok" (via notes) | Profile structure: service in the name field, result/target/no-pain in the bio, three pinned videos (who, proof, offer) | Compare profile-to-lead conversion before and after the change | No official page found covers it |

Sources: F577, F722, F768, F818, F755, F819

## 5. What is not known

- No page in this material defines a "lead" or says how conversion rate and qualified rate are calculated in the published case examples (denominators are not given).
- A platform page lists these Asia Pacific markets for direct message optimization with the Lead goal: Singapore, Malaysia, Philippines, Thailand, Vietnam, Indonesia, Cambodia, Japan, Australia and New Zealand [M] ([source](https://ads.tiktok.com/resources/help/article/about-multiple-location-selection?lang=en)). The markets for business verification, the countries for dating and financial content, and the 12 countries for Message Assistant are not in the page text available here.
- The meaning of the "Support website" optimization location and of the abbreviation TTAM is not explained on the pages that use them.
- No platform page says whether business verification is required to run an Instant Form campaign; pages only state what verification unlocks.
- How much phone verification, Higher Intent or Form Card changes cost per lead or lead quality is not published, and it is not stated whether submissions removed for inactive phone numbers are also removed from billing or from the optimization result.
- The amount of ad credit for each rebate tier and the minimum number of rebate days are shown only in the ad creation interface.
- Pages differ on which question types can be a Qualifying Question (multi-choice or image on one page, multiple choice only on another) and on the minimum custom questions for logic (more than two for Blank Form, at least two for Question Card).
- Two help pages give different routes to download leads (Download Lead Data in the Results column of Ads Manager, and Web Business Suite with Verified Business Account credentials); section 2.5 should be checked for which applies when.
- The vendor figures on B2B cost per lead, the 35% saving over Meta and the 11-times form load speed are unsourced and unverified.
- A platform page lists these Asia Pacific markets for the Lead optimization goal with the direct message location: Singapore, Malaysia, Philippines, Thailand, Vietnam, Indonesia, Cambodia, Japan, Australia and New Zealand [M] ([source](https://ads.tiktok.com/resources/help/article/about-multiple-location-selection?lang=en)); markets outside Asia Pacific are not shown in the material available (2.7).
- Which regions have TikTok Messaging Ads, which countries have Message Assistant, and in which countries Zalo ads can run: the pages say "some" or "select" without a list (2.8).
- The year of the "7 November" change to automatic event-set matching for messaging partners (2.8).
- What Stage 1 to Stage 4 of the CRM funnel each stand for, and the volume thresholds for each stage beyond "more than 50 signals within 14 days" (2.6).
- How a non-linear CRM journey (for example, a lead that skips Stage 3) is counted: the pages state the rule only for linear funnels (2.6).
- Whether leads from Promote "Get leads" campaigns that use forms are stored in Leads Center: no page found says (2.9).
- The size of the new advertiser rebate, who is eligible, and the Promote service fees: no page found states them (2.9).
- A TikTok case page says a brand "brought cost per lead down to 83%" with the right format and audience; the passage does not name the brand or say whether 83% is the new level or the size of the drop, so it is not used (2.10).
- Whether the 90-day lead expiry also applies to leads already copied into a CRM: pages say copies synced to HubSpot stay after disconnect, but state nothing about expiry of the copies (2.5).
- One help page about LeadsBridge words multi-language signals as the only accepted kind, while another says multi-language signals apply only to CRM signal postback; the second wording is used here because it is consistent with the rest (2.6).
- Google Sheets and Zapier connections in Leads Center are described as in testing, so availability varies by advertiser as of December 2026 (2.5).

## 6. Check yourself

1. Why does a business that collects leads still need to report outcomes back to TikTok?
   **Answer:** A form fill is cheap and says little about whether the person will buy. If TikTok only hears "form submitted" it can only learn to find people who fill in forms. Reporting later outcomes through a postback lets it learn from the qualified ones.
2. A campaign has 1,000 leads and 3,000 USD spend. What is the cost per lead, and what budget does the 10-times rule suggest for an ad group expecting 8 USD per lead?
   **Answer:** 3,000 ÷ 1,000 = 3 USD per lead. The platform advises a daily budget of at least 10 times the expected cost per result, so 10 × 8 = 80 USD per day for that ad group.
3. A form uses the default More Volume type and you switch it to Higher Intent. What changes, and what is the trade-off?
   **Answer:** Higher Intent adds a review screen and a CAPTCHA after Submit. Each extra step loses some people, so volume tends to fall while the leads left are more likely real people who meant to submit. The platform does not publish how much volume or cost per lead each type changes.
4. A published Instant Form has a typo in a question. What are your options, and what is the risk of replacing it during a live campaign?
   **Answer:** Its questions and text cannot be edited. You copy it as a new form and attach it to each ad creative one by one, because replacing it in one ad does not change others. Replacing a form mid-campaign pauses delivery and can raise cost per lead. It also changes the page ID, so the CRM must be reconnected.
5. Why might a salesperson be unable to see or download leads, and how long do the leads stay available?
   **Answer:** Access to lead data and downloads is limited to Admin permission, and downloads work only from a computer's web browser. Leads expire 90 days after collection, so an export has to happen inside that window. Leads people leave on your own website are not synced to Leads Center.
6. Which identifier should you keep next to each CRM record, and what must each CSV row contain when sending outcomes back?
   **Answer:** Keep the TikTok Lead ID, the preferred matching identifier. A CSV row needs an event type and a timestamp, plus at least one of lead_id, email or phone (hashed or raw). Times must be in GMT, and the file saved as UTF-8.
7. Under the default CRM signal setup, a funnel has 300 Stage 2 events, 90 Stage 3 events and 27 Stage 4 events in 14 days. Which stages have enough volume to optimize toward, and why does the start stage matter?
   **Answer:** TikTok recommends more than 50 signal postbacks within 14 days, so Stages 2 and 3 pass and Stage 4 does not. By default optimization targets Stage 2 onward, and the start stage is set in Events Manager for the whole account. Starting at Stage 4 would feed the system too little data.
8. What does a phone number check do in Japan that it does not do in the United States, and what is not known about its effect?
   **Answer:** Activity verification runs only in listed countries, including Japan. There, submissions with inactive numbers are not counted as leads and are removed from Leads Center and connected CRMs. Format validation and country match apply more widely. The platform does not say how much phone verification changes cost per lead or quality, or whether removed submissions leave billing.
9. A lead ad group targets a custom audience of 900 people in Germany. What happens, and what would change it?
   **Answer:** The ad group cannot be created. If the targeting location includes any EEA country, Switzerland or the UK, the audience must be more than 1,000 people. At 1,200 it would pass. Adding such a country to an otherwise US-only audience brings the whole ad group under the rule.
10. What must be in place before you choose Conversations as the goal for a WhatsApp messaging ad, and what do Messaging Partners do?
    **Answer:** Set up the Messaging Partner integration first, then select Conversations and your messaging event. WhatsApp also needs a unique phone number for the WhatsApp Business API not used in any other WhatsApp account. The partner scans conversations for a keyword list from TikTok and reports signals back, and message content stays private.

## 7. Connects to

- [02 — Signals](02-signals.md): Pixel and Events API events are what teach delivery. CRM postbacks are the lead-side version of the same idea, with event sets, access tokens and deduplication.
- [03 — Campaign structure](03-campaign-structure.md): the objective, ad group and ad levels carry over. The optimization location is chosen at ad group level and the form at ad level.
- [04 — Bidding and budget](04-bidding-budget.md): the 10-times-cost-per-result budget rule, Cost Cap with a target cost, and the learning-phase advice apply here too.
- [10 — Measurement](10-measurement.md): the conversions reported for a lead campaign depend on the optimization event and the attribution window, and CRM outcomes are the check on them.
- [13 — Policy and privacy](13-policy-privacy.md): lead ads need a privacy policy and consent, regulated goods have content limits, and messaging ads fall under policies on harmful direct messages.
- [25 — Admin and billing](25-admin-billing.md): business verification, the three entitlement levels, Business Center roles and account security decide who can run and read lead and messaging features.
