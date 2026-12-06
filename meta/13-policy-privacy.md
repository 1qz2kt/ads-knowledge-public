# 13 — Policy, privacy and account health: what you may send, say, target and keep running

Verified on: 2026-11-30 · Tags: see [README](README.md#evidence-tags)

**Where this sits:** This module comes after the modules on signals, audiences and the three conversion-goal families (catalogue, leads and messaging, app). It explains the rules, laws and account controls that change which data you may send to Meta, which options an ad set offers, whether an ad may run, and whether the account stays open. Diagnostics and playbooks (modules 11 and 12) rely on it, because a "performance problem" is sometimes a policy or privacy limit.
**Read first:** [00-foundations](00-foundations.md) (campaign, ad set, ad, objective); [02-signals](02-signals.md) (Pixel, Conversions API, events, Event Match Quality); [05-audiences](05-audiences.md) (custom audiences, customer lists, Advantage+ audience); [08-leads-messaging](08-leads-messaging.md) and [09-app](09-app.md) for the lead and app cases mentioned here.
**After this you can:**
- Say whether a campaign needs a special ad category, and list what that category takes away from targeting.
- Explain why a website can lose its purchase or lead event for optimisation, how the restriction is applied, and the documented route to ask for a review.
- List the kinds of information that must never be sent to Meta, and the places where such information leaks without anyone intending it.
- Describe what changes for conversion tracking and delivery under Apple's tracking prompt, EU and UK consent rules and US state laws, and set the Limited Data Use flag correctly.
- Read the status of Meta's 2026 advertiser-terms update, and tell apart what Meta's pages say from what the press reported.

**A note on what this module is.** It describes rules, policies and court and regulator decisions as documented in the sources read for this knowledge base, with dates. It explains them; it is not legal advice, and it cannot tell you how a law applies to your business. Decisions about consent, privacy law and sensitive data belong with a qualified lawyer in the places where you operate. Policies and terms change often: every rule below carries the date it took effect where the sources give one, and statements about the present are "as of November 2026".

## 1. The idea in plain words

Imagine you run an online shop and a clinic-booking page, and you pay Meta to find people who will buy or book. To do that well, Meta's system needs to see what happens after someone clicks: who bought, who booked. You install small pieces of code on your site that report those events back. This is the signal that every earlier module has been about.

Now picture the other side. The people who visit your site have rights and expectations about their information. Laws in Europe and in a growing number of US states say when they must be asked and what they may refuse. Apple's phones ask people whether an app may follow them around. Courts are hearing cases about websites, especially health and tax sites, that passed visitors' details to Meta without those visitors knowing. And Meta itself has written rules: some kinds of information must never be sent at all, some kinds of ads are limited because of the harm they can do, and every ad is checked before and after it runs.

Each of these rules works by taking something away from you. A rule can remove an event you wanted to optimise for. It can remove a targeting option. It can reject an ad, or switch off an account. It can make the numbers in your report smaller than the real number of sales. None of that shows up as a message saying "your strategy is wrong"; it shows up as a campaign that quietly stops behaving the way the earlier modules say it should.

So the skill is not memorising rules. It is knowing which part of the chain from person to report each rule touches, who is responsible when something goes wrong (usually you, the advertiser), and where Meta gives you a way to ask for a review. The last part of the module covers the newest uncertainty: Meta's 2026 plan to change its advertiser terms, which as of the end of November 2026 is on hold.

### Key terms used in this module

Each term is given in plain words first, then precisely.

**The tools and the contracts**

- [**Business Tools**](14-glossary.md#business-tools): in plain words, the pieces of Meta code and connections that move data from your website, app or shop to Meta. Precisely, Meta's name for the Meta Pixel, the Conversions API, the app SDK (software development kit) and the offline-event connections, which send what Meta calls Event Data about visits, installs and purchases `[M]`. The mechanics are in [02-signals](02-signals.md).
- [**Business Tools Terms**](14-glossary.md#business-tools-terms): in plain words, the contract you accept by using those tools. Precisely, Meta's published terms (current page undated) saying what you may and may not send, what Meta may do with it, and what notice you owe your visitors `[M]`.
- [**Commercial Terms**](14-glossary.md#commercial-terms) and [**Self-Serve Ad Terms**](14-glossary.md#self-serve-ad-terms): in plain words, the two main contracts under which you buy ads. Precisely, the Commercial Terms (effective date 6 March 2024) govern business customers' use of Meta products and the Self-Serve Ad Terms (effective date 22 August 2025) govern ads bought through Meta's self-serve tools, as published on 30 November 2026 `[M]`.
- [**Advertising Standards**](14-glossary.md#advertising-standards): in plain words, Meta's rulebook for what an ad may say and show. Precisely, the set of policies that every ad is checked against, alongside Meta's Community Standards and Commerce Policies `[M]`.

**Limits on content and data**

- [**Special ad category**](14-glossary.md#special-ad-category): in plain words, a label you must put on a campaign when its ads concern housing, employment, financial products and services, or social issues, elections or politics, which switches on restricted targeting. Precisely, a campaign-level declaration (field `special_ad_categories` in Meta's application programming interface, or API) whose categories are Financial products and services, Employment, Housing, and Social issues, elections or politics `[M]`.
- [**Data source category**](14-glossary.md#data-source-category): in plain words, a label about what your website, app or shop is about, which can limit what data from it Meta will use. Precisely, a category (for example health and wellness, or financial service) that Meta or the advertiser assigns to a data source, such as a Pixel, an app or an offline event set, based on the topics, products or services it offers `[M]`.
- [**Sensitive information**](14-glossary.md#sensitive-information): in plain words, details about a person that you may not send to Meta through Business Tools. Precisely, Meta's prohibited-information list: health, financial, consumer-report and other sensitive categories, children's data under 13, and identifiers such as social security or card numbers `[M]`.
- [**Core setup**](14-glossary.md#core-setup): in plain words, the mildest restriction on a data source, which strips detail from what is sent. Precisely, a set of restrictions, applied by the advertiser or by Meta, that limits custom parameters and cuts any URL to its domain `[M]`.
- [**Hashing**](14-glossary.md#hashing): in plain words, scrambling an email or phone number into a fixed code before sending it, so the plain value is not exposed. Precisely, applying the SHA-256 function to normalised customer information; Meta's JavaScript Pixel does it automatically, other tools must do it `[M]`.

**Privacy law and consent**

- [**Consent**](14-glossary.md#consent): in plain words, a visitor's informed agreement to tracking. Precisely, where the law requires informed consent for cookies (Meta's example is the EU), the advertiser must make sure, in a verifiable way, that people consent before Meta cookies are stored or read `[M]`.
- [**GDPR**](14-glossary.md#gdpr) (General Data Protection Regulation): in plain words, the EU's main privacy law. Precisely, the regulation under which several European courts have judged Meta's tracking (section 2.12) `[P]`.
- [**DMA**](14-glossary.md#dma) (Digital Markets Act): in plain words, an EU law that sets duties on very large platforms, including how they ask users to choose about personalised ads. Precisely, the law under which the European Commission examined Meta's "pay or consent" model `[P]`.
- [**Less-personalised ads**](14-glossary.md#less-personalised-ads): in plain words, an option for people in the EU, the European Economic Area (EEA) and Switzerland to see ads that use less of their data. Precisely, ads that use context from the current session plus age, location, gender and how the person engages with ads `[M]`.
- [**Limited Data Use**](14-glossary.md#limited-data-use) (LDU): in plain words, a flag you send with events so Meta treats US residents of certain states under stricter data rules. Precisely, a data-processing option, value `LDU`, which makes Meta process the event data as a service provider and limit its use under its State-Specific Terms `[M]`.
- [**App Tracking Transparency**](14-glossary.md#app-tracking-transparency) (ATT): in plain words, the prompt on iPhones that asks a person whether an app may track them across other companies' apps and sites. Precisely, Apple's framework introduced with iOS 14.5 in April 2021, under which Meta relies on Apple's system for a person's permission status `[M]`.

**Review, enforcement and appeals**

- [**Ad review**](14-glossary.md#ad-review): in plain words, the check an ad passes before and after it goes live. Precisely, automated review (with human reviewers training it and checking some cases) of the image, video, text, targeting and destination, typically completed within 24 hours `[M]`.
- [**Restriction**](14-glossary.md#restriction): in plain words, a limit Meta puts on an account, from a lower spend limit to a full ban. Precisely, one of four documented kinds: lower daily spend limit or payment threshold, loss of some payment features, loss of some advertising features, or loss of the ability to advertise `[M]`.
- [**Appeal**](14-glossary.md#appeal) (a "request review"): in plain words, asking Meta to look again at a rejection or restriction. Precisely, a request made from Business Support Home; for account restrictions only an admin can make it `[M]`.
- [**Circumvention**](14-glossary.md#circumvention): in plain words, trying to get around an enforcement action, for example by opening a new account. Precisely, creating accounts or moving assets to evade a restriction, which Meta treats as a violation in itself `[M]`.
- [**Business Support Home**](14-glossary.md#business-support-home): in plain words, the screen where Meta shows account problems and lets you appeal. Precisely, the Meta page showing the status of ad accounts and portfolios, rejected ads and the review request buttons `[M]`.

**AI and automation**

- [**Ads MCP server**](14-glossary.md#ads-mcp-server): in plain words, a connection (MCP stands for Model Context Protocol, a standard way for AI tools to reach outside services) that lets an AI assistant outside Meta read and change your ad account. Precisely, Meta's server at mcp.facebook.com/ads, announced in open beta on 29 April 2026, with tools for reporting, creating and editing ads, catalogues, signals and tests `[M]`.
- [**Class certification**](14-glossary.md#class-certification): in plain words, a court's decision that many people can sue together as one group. Precisely, a procedural ruling, not a finding of liability `[P]`.

## 2. Mechanics

### 2.1 Why policy and privacy belong in a performance guide

**What it is.** Every rule in this module acts on one of four points in the chain that earlier modules describe: the data you send (signals), the audience you may reach, the ad you may show, and the account that may run it.

**Why the system behaves this way.** Meta's optimisation needs events to learn from. The [learning phase](01-system-model.md), the [estimated action rate](01-system-model.md) and value optimisation all work on the events that reach Meta ([01-system-model](01-system-model.md), [02-signals](02-signals.md)). If a rule removes an event from what Meta may use, the ad set has fewer or no examples of the goal you chose. The step-by-step consequence `[I]`: restriction removes the event, the optimisation goal can no longer be set to it or has less data, the system predicts less well, and cost per result tends to rise or delivery changes. Meta does not publish a measured size for this effect; its pages say only that performance may be affected (see 2.3 and 2.7).

Meta also states where responsibility sits. Its systems may detect and restrict prohibited information, but the advertiser remains responsible for the integration, the data shared and compliance with the Business Tools Terms; Meta's systems are not a substitute for the advertiser's own compliance `[M]`. The advertiser must also have all rights and a lawful basis for the data it sends `[M]`.

**Where you see it.** In Events Manager (the Diagnostics tab of a dataset, notifications and emails about data sources), in Ads Manager (a goal or event that can no longer be selected, a rejected ad, a restricted audience), and in Business Support Home (account status).

**Decision it drives.** Before building a tracking setup or a campaign in a sensitive vertical, decide what you may send, to whom, and under which consent rule, then check each of the four points. Treat unexplained drops in events or delivery as possible policy effects as well as technical faults ([11-diagnostics](11-diagnostics.md)).

**Common mistakes.** Treating a privacy rule as a legal-department matter that cannot change delivery; assuming Meta's automatic filters make your own review unnecessary; treating the restriction as proof that the Pixel is broken.

Sources: T12 official#F33, F164, F177.

### 2.2 Special ad categories

**What it is.** Four categories are declared in Ads Manager (table below) `[M]`; a developer page on goal restrictions also names education and online gambling and gaming among the restricted categories `[M]`. Check the live Special Ad Categories menu.

| Category | Developer value or name | Notes |
|---|---|---|
| Financial products and services | `FINANCIAL_PRODUCTS_SERVICES` | Added 7 October 2024 for all API versions; replaced "Credit" |
| Employment | Employment | |
| Housing | Housing | |
| Social issues, elections or politics | Social issues, elections or politics | Authorisation and disclosure steps are not covered in the sources read (section 5) |

"Credit" was deprecated on 14 January 2025: an ad created with it fails, and the two values cannot be selected together `[M]`. The Meta AI business assistant still listed "Credit" on 30 November 2026, which is out of date `[A]`. Meta's Help Centre requires the financial products and services category from 21 January 2025 for US-based advertisers or ads shown to people in the US; an ad may be rejected if no appropriate category is chosen `[M]`. Three Meta dates, three stages of one change: 7 October 2024 (available), 14 January 2025 (old name ends), 21 January 2025 (Help Centre requirement) `[M]`. A practitioner's "January 2025" is a month-level summary of these `[P]`.

**Why the system behaves this way.** The purpose is stated in Meta's discriminatory-practices rule: ads must not discriminate on personal attributes, and advertisers may not use audience tools to wrongfully target or exclude groups `[M]`. Housing, jobs and credit are areas where excluding people by age, gender or place can cause legal harm, so Meta removes the tools that would allow it. The mechanism `[I]`: declaring the category turns on a different set of targeting rules for that campaign, so tools that could be used to exclude people are no longer offered.

**Scope.** The limits apply to advertisers based in the US or its territories and to advertisers showing ads to audiences in the US and its territories, Canada and certain European countries and territories `[M]`. US, Canada or parts of Europe running financial, housing or employment ads must self-identify and use approved targeting `[M]`. A practitioner's narrower summary (US-based or US audiences) is a shorter version of this `[P]`.

**What is limited.** Meta's Help Centre lists as limited or unavailable: location targeting, age, gender, detailed targeting and audience exclusion, Advantage+ lookalike, ZIP or postcode, exclusion targeting, lookalike audiences and saved audiences; custom audiences may only be available through Ads Manager. Meta's two lists in that article are not identical, and both are kept here `[M]`. Detailed-targeting exclusions were restricted for all ad sets from API v22.0 (21 January 2025): adding one that is not among the account-level audience-control exclusions returns an error, duplicating an ad set removes them, and custom audiences go in `excluded_custom_audiences` `[M]`. An employer exclusion can be created once at ad-account level and then applies to all active campaigns `[M]`. The "15-mile minimum radius", the fixed 18 to 65+ age range and "no postcode targeting" come from one practitioner, not from a Meta page (section 3); Meta's Help article gives no radius figure.

**How to declare.** Declare the category in the campaign's Special Ad Categories setting; saved audiences are updated automatically to comply `[M]`. To build a compliant audience: create or open a campaign, go to the ad set, scroll to Audience and create a new custom audience `[M]`. Through the API the fields `special_ad_categories`, `special_ad_category_countries` and `ad_account_id` are used to check whether a custom audience can be used in such an ad set `[M]`. From API v26.0 (29 July 2026), a new or copied housing, employment or financial ad set needs an explicit `advantage_audience` flag; the change-log heading is all that was read, so the rule's detail is not documented here `[M]`.

**Customer lists in these categories.** A restriction on customer-list audiences in these categories was announced on 13 December 2024 for March 2025, with a certification field (`is_sac_cfca_terms_certified`) and a custom-audience eligibility field (`is_eligible_for_sac_campaigns`, added 6 January 2025). Meta's v22.0 change log (21 January 2025) calls the roll-out "will not proceed", and its entry of 29 May 2025 cancels both fields in API v23.0, applying to all versions from 27 August 2025 `[M]`. The restriction is best read as cancelled. Meta's pages show both statements, and the Help article read does not mention the certification field `[M]`. A practitioner's reading that certification was required from January 2025 and non-compliant campaigns paused from March 2025 describes the announced plan, not the later cancellation `[P]`.

**Other regional categories and rules.** Social issues, electoral and political ads are not allowed in the EU from 6 October 2025, under the EU transparency and targeting regulation, and the change applies to the create endpoints for campaigns, ad sets, ads and creatives `[M]`. Ad sets targeting Brazil must supply regional-regulation identities (field `regional_regulated_categories` accepts `BRAZIL_REGULATION`, from 8 December 2025) `[M]`.

**Is Advantage+ audience available inside a category?** Meta's pages do not settle this. The Help article lists Advantage+ lookalike as limited and does not say that Advantage+ audience is available; the Meta AI assistant says audience expansion and Advantage detailed targeting are limited `[A]`; one trade newsletter (7 November 2025) reports that Meta opened Advantage+ audience, Advantage custom audience and Advantage detailed targeting to special ad categories while age and gender stay barred, with no method for the "lower cost per result" it cites `[P]`; and the v26.0 `advantage_audience` flag suggests that Advantage+ audience does apply to these ad sets `[I]`. Check the live ad set before assuming either.

**Where you see it.** In Ads Manager at campaign creation (Special Ad Categories) and, when a category is on, as missing or greyed-out options in the ad set's audience section.

**Decision it drives.** Decide at campaign creation whether the ads fall in a category; if they might, declare it, because an ad for these products or services that is not declared may be rejected `[M]`. A practitioner advises setting the performance goal to a real conversion (purchase, or lead for employment, credit or housing), avoiding top-of-funnel goals, and judging quality with conversion leads or offline events `[P]`.

**Worked example `[I]`.** A US lender launches a campaign to find people who will apply for a personal loan. The campaign concerns financial products, so the advertiser selects Financial products and services. The ad set then no longer offers age narrowing, gender, ZIP code or a lookalike audience built from past customers. Delivery therefore relies on the optimisation goal (for example a lead event) and on the signal sent, rather than on narrow targeting. If the advertiser had left the category off, the ads could be rejected `[M]`.

**Common mistakes.** Using "Credit" (deprecated); reading creator claims as Meta rules (the claims about insurance and IP bans are listed in section 4.1). Meta's Help article names financial products and services and does not name insurance `[M]`.

Sources: T12 changelog#F11, F14–F16, F20–F21, F24, F35, F40, F57, F71; official#F38–F41, F120; practitioner#F35–F37, F40, F76–F80, F146; meta-ai#F7–F8; youtube#F1, F4–F6; T03 official#F64.

### 2.3 Data source categories and restricted events

**What it is.** Meta may assign a category to websites, apps and offline sources that send data through Business Tools, based on the topics, products or services they offer `[M]`. The restricted categories Meta lists are: health and wellness (medical conditions or health status, provider and patient relationships, personal health information services, health products; examples are a patient portal, wellness tracker, telemedicine, pharmacy, health insurance marketplace, condition-specific support group); financial service (financial tools, consultation or services, consumer credit reports); unsuitable content; politics; race; religion; sexuality and gender identity; gender identity; nationality; trade union; personal hardship; economic vulnerability. The list is not exhaustive and may change `[M]`. A December 2024 advertiser notice, as quoted by a practitioner, listed a slightly different set (it named immigration or refugee status, which the current Meta list does not); the current Meta list takes precedence `[P]`.

**Why the system behaves this way.** Meta says its systems may detect and restrict information, and that advertisers are notified and can request a review `[M]`. Meta's position, as relayed in press coverage of the court cases, is that providers configure the Pixel, that its terms prohibit sending sensitive health data and that its filters keep such data out of ad ranking and optimisation `[P]`. Mechanism `[I]`: a site about a sensitive topic produces events (a purchase of a named treatment, a view of a condition page) that would themselves reveal something about the person, so Meta limits what such a source may share rather than judging each event.

**Three restriction types** `[M]`:

| Type | What it does |
|---|---|
| Core setup | Restricts custom parameters and anything in a URL after the domain (a product URL is cut to the domain) |
| Restriction on certain standard events | Meta limits specific mid- and lower-funnel standard events, so they cannot be used for optimisation; Meta advises considering alternative events, including more upper-funnel events |
| Full restrictions | Block sharing of all events in specific regions or all regions, so Business Tools cannot be used for ads where in place; Meta advises optimising for goals that do not rely on Business Tools data: Awareness (reach, impressions), Engagement or Traffic (link clicks) |

Restrictions can be country- or region-specific or global `[M]`. The AI assistant gives the same three types `[A]`.

**What core setup does, as Meta lists it** `[M]`: custom audiences that rely on custom parameters or URLs may stop working; custom audiences with device rules, or aggregation values combined with custom parameters or URLs, cannot be created or updated; ad sets can be affected when a custom audience shrinks; custom parameters and URL data may be missing in Events Manager, in the sampled activity view and in Test Events; automatic advanced matching may be unavailable; adding items to a catalogue through the Pixel may stop; custom events must be reviewed. Meta says most campaigns keep running as expected, although advertisers may see limits in some experiences and need to adjust strategy `[M]`.

**What triggers core setup** `[M]`: Meta decided the source falls in a category that requires it; the advertiser assigned a restricted category; Meta sent several notifications that shared data may breach the Business Tools Terms; or the advertiser switched it on. If Meta turned it on, the advertiser cannot turn it off. If blocked-parameter notifications recur, Meta may place the tool in core setup for at least 90 days `[M]`.

**Which events are lost.** Meta says "specific" mid- and lower-funnel standard events are affected and does not name them `[M]`. Vendors report that Purchase, AddToCart and Lead may be removed while PageView and ViewContent may remain, and that Purchase cannot be selected in an affected ad set `[P]`. A Meta notice quoted by a practitioner tells affected advertisers to optimise on non-restricted events such as Landing Page Views, Donate, Search, ViewContent and App Install `[P]`. Because the examples vary by restriction level, they are only examples; read your own account's event list (below).

**Custom events.** Custom events are blocked automatically until the advertiser reviews and confirms them; under full restrictions they may be unavailable `[M]`. A notice quoted by a practitioner says not to send custom events that capture the same action as a restricted standard event `[P]`. Vendors describe sending server-side custom events (for example a custom purchase event) as a workaround, with a warning that this risks penalties including account bans `[P]`; see section 3 for the evidence and its limits.

**Timing.** Advertisers have 60 days to categorise data sources in Events Manager; a source not yet categorised receives the additional restrictions of the category accounting for the most events in the same dataset `[M]`. The AI assistant gives the same 60 days `[A]`. Reported dates of the notices (emails "from 20 November 2024", restrictions "from January 2025", with at least a week's notice extendable by 30 days) come from quoted notices and vendors; no Meta page read states a start date `[P]`.

**Who assigns the category, and how to ask for a review** `[M]`: the advertiser (by topic and product) or Meta. Advertisers can change their own category but not one Meta assigned; they can ask Meta to review it. Path: Events Manager > Datasets > select the dataset name and ID > Settings tab > Manage data source categories > Manage. For a self-assigned category: View details > the arrow next to View details > Edit category > Save. For a Meta-assigned category you believe is wrong: View details > Request review; Meta emails its decision. You need full control of the business portfolio or an admin role on the ad account that owns the dataset. The AI assistant gives the same path `[A]`. Meta emails the advertiser and shows Events Manager notifications when it limits or fully restricts a data source `[M]`.

**Blocked event parameters.** The dataset's Diagnostics tab shows "Event parameters blocked" > Review. You confirm that only compliant data is sent, then choose Unblock parameter (after fixing) or Keep blocking parameter in the Action required tab. A blocked parameter cannot be used in custom conversions or custom audiences `[M]`.

**Audit steps `[P]`** (one vendor's method, 12 November 2026): in Ads Manager open the ad set > Edit and note conversion location, performance goal, dataset and conversion event; find the dataset ID in Events Manager; use test events; then check whether the event can be selected for that objective and goal. Check separately any Conversions API or CRM integration that sends data directly.

**Worked example `[I]`.** A telehealth clinic sends Purchase for each booked consultation. Events Manager shows that Meta assigned the dataset to health and wellness and that Purchase is no longer selectable as the goal in a new ad set. The ad set's learning phase (about 50 results in the week after the last significant edit, see [01-system-model](01-system-model.md)) can only be reached with an event that is still available. The clinic can (1) ask for a category review if the label looks wrong, (2) choose an unrestricted event (for example a landing page view or a search), accepting that the system now optimises for that event and not for bookings `[M]`; the mechanism is that it finds people likely to do the event you ask for, not the one you want `[I]`, and (3) measure real bookings outside Meta ([10-measurement](10-measurement.md)).

**Where you see it.** Events Manager > Datasets > Settings (category and review request), Diagnostics (blocked parameters), notifications and emails; Ads Manager at the ad set's performance-goal menu.

**Decision it drives.** Whether a lower-funnel goal is still possible on this source; whether to request a category review; whether a campaign should run on a different goal or off Business Tools data.

**Common mistakes.** Treating the restriction as permanent (a review route is documented; the claim that it is permanent comes from a creator, section 4.1); assuming the restriction follows the ad account (one report says it follows the domain, see section 4.1); relying on a workaround that Meta's rule on custom events forbids.

Sources: T12 official#F98–F107, F171–F177; meta-ai#F1–F3, F6; practitioner#F82–F89, F138–F144; social#F6–F8, F30–F34, F36–F38, F41; youtube#F23–F30, F32–F33, F45.

### 2.4 What may not be sent to Meta

**What it is.** Three documents set the limits on data: the Business Tools Terms (events and customer information), the Customer List Custom Audiences Terms (uploaded lists; page states effective 3 December 2025) and the data restrictions in the Commercial Terms `[M]`.

**What the current Business Tools Terms say you must not send** `[M]`: data from or about children under 13; Contact Information not hashed as the terms require; identifiers Meta does not permit, such as social security or credit card numbers; and health, financial, consumer-report or other sensitive categories, including anything the law defines as sensitive. Names you choose for events, conversions and custom audiences must not reflect, imply or be based on those categories. An earlier preview of the terms (replacing the terms effective 25 April 2023) was narrower; the current wording applies `[M]`.

**Examples Meta gives of information it does not approve** `[M]` (list not exhaustive): social security numbers, passwords, GPS coordinates, access tokens, Medicare or EBT (electronic benefit transfer) information, bank account or routing numbers, card numbers, credit score, credit history, loan details, account balances, debt status; and health information: diseases and conditions, sexual and reproductive health, mental health, medical devices and trackers, medical procedures, prescription and over-the-counter medication for specific conditions, body specifications and biological cycles, and physical locations that identify a condition. Prohibited information must not appear in URL parameters, custom audiences, custom conversions, custom event names or custom data. Meta may detect and remove it and notify you; details appear in the Diagnostics tab. Sharing it can lead to performance issues, data restrictions or suspension `[M]`.

**Why the system behaves this way.** The terms put the burden on the sender. Contact Information (names, email, phone) is used only for matching. Meta's JavaScript Pixel hashes it before it leaves the browser; with an image pixel or other tools, you or your provider must hash it as Meta specifies; Meta deletes it after matching `[M]`. Hashed values still identify a person to Meta if Meta holds the same email, which is why the same rules apply to what you hash `[I]`. Parameters that require it must be SHA-256 hashed using the designated names, and Meta may block an event or parameter that breaches its terms; blocked parameters show as deactivated until you remove the unhashed information and reactivate the event `[M]`.

**How Meta may use what you send** `[M]`. Event Data (visits, installs, purchases) can be used for measurement and analytics, for creating website, app and offline custom audiences, and for ad targeting. Meta uses Event Data for delivery only after aggregating it with data from other advertisers or Meta sources, and does not let other advertisers target solely on your Event Data. Event Data may also create custom audiences that exclude people from seeing ads; such audiences may not be sold or transferred. Meta may retain Event Data for a maximum of two years; audiences built from it are kept until you delete them. You may not place a Pixel on a website you do not own without Meta's written permission. Where the Business Tools Terms and the Commercial Terms conflict, the Business Tools Terms govern only that use and only to the extent of the conflict.

**Notice and consent duties.** You must give clear and prominent notice on each page with a Pixel, linking to an explanation that third parties including Meta use cookies for measurement and targeting, with a way to opt out; apps need an equivalent notice in settings or the privacy policy. Where informed consent for cookies is required (for example in the EU), you must ensure in a verifiable way that people consent before Meta cookies are stored or accessed `[M]`.

**Customer-list rules** `[M]`. The advertiser warrants that audience names and criteria will not include, reflect, imply or be based on information from children under 13, identifiers Meta does not permit, or health, financial, consumer-report or other sensitive categories. The advertiser also warrants rights, a lawful basis and no data from people who opted out; if a person opts out after an audience is created, the advertiser must remove them. Meta does not share customer-list data with third parties or other advertisers and deletes it after matching (subject to optional features); audiences cannot be sold or transferred; advertisers may delete audiences at any time. State-specific terms may apply to US data subjects. Technical limits: batches of up to 10,000 records per request, changes usually within 24 hours, and audiences unused in any active ad set for more than two years are flagged for deletion on a rolling basis `[M]`. Whether to upload people who never agreed to be contacted is, in one practitioner's reading, a grey area: the safest reading is to target only people who agreed `[P]`.

**Sharing audiences between ad accounts.** One practitioner reads Meta's terms as allowing sharing within one Business Portfolio only if everyone with campaign-management permission on both accounts uses the same business email domain (generic domains such as Gmail do not satisfy the test), and not across portfolios; the author flags it as needing an official check `[P]`.

**Proactive restriction of audiences and conversions.**

| What Meta does | Date | Effect |
|---|---|---|
| Restricts custom and lookalike audiences whose names or criteria suggest prohibited information (examples: arthritis, diabetes, credit score, high income) | From 2 September 2025 | Flagged audiences cannot be chosen for new campaigns; active campaigns should be edited or paused; API `operation_status` 471 signals a flag |
| Blocks updates to flagged customer-file audiences; lookalikes with a flagged seed fail; flagged custom conversions cannot be updated; campaigns using them cannot be created or updated | API v24.0 (8 October 2025), applying to all versions from 6 January 2026 | Same, enforced in the API |

All `[M]`. Fixes: remove the non-permitted information, create a new audience or choose another one; for a flagged lookalike, fix the seed audience. Request a review from the Ads Manager campaigns table or the Audience Manager summary tab. For a flagged custom conversion on a running campaign, Meta advises duplicating the campaign with an unaffected conversion, because a custom conversion cannot be changed after publishing; review is in Events Manager > custom conversions. The restriction applies to the audience rules, not to the ad `[M]`.

**Where you see it.** Events Manager Diagnostics; Audience Manager and the Ads Manager campaigns table (flag and Request review); Meta emails.

**Decision it drives.** What goes into event names, URL parameters, audience names and lists; whether your event naming scheme could reveal a condition; whether consent is collected before the Pixel fires.

**Worked example `[I]`.** A pharmacy names a custom audience "Diabetes - high risk" and a custom event `buy_insulin`. Both reflect a health condition. Under the terms the names themselves are prohibited, and from 2 September 2025 the audience may be flagged and unavailable for new campaigns. The fix is to rename both to neutral labels, remove condition names from URLs and custom data, and request review; but note that renaming does not make it allowed to send health information that the event actually carries.

**Common mistakes.** Believing hashing makes anything sendable; putting condition names in URLs (a product URL is cut to the domain under core setup, but the data may already have been sent); naming audiences by a sensitive trait; assuming Meta's filters will catch it first.

Sources: T12 official#F13–F18, F20–F37, F88–F90, F94–F97, F152, F162–F164; changelog#F43, F47, F60; practitioner#F38–F41, F81, F118.

### 2.5 Apple's App Tracking Transparency and browser changes

**What it is.** With iOS 14.5 (April 2021) Apple began requiring apps to ask permission before tracking people across other companies' apps and sites `[P]`, as a practitioner summary of Apple's rules puts it. When a person declines, apps lose the cross-site identifier. For Meta's web and app campaigns this limited measurement and the audiences built from website and app activity.

**What Meta documents.** Meta's current developer position on ATT is its SDK page. No current Help Centre article on ATT for advertisers was found; Meta's Help guidance read is from the iOS 14.5 period (2021) `[M]`. The facts that page and that guidance give:

1. Aggregated Event Measurement (AEM) is Meta's protocol for measuring conversions from iOS 14.5+ devices. For website conversion campaigns no setup is needed; website custom audiences, app activity audiences and app connections audiences may shrink; Meta suggests a broad inclusion audience or targeting expansion as alternatives. AEM covers sales campaigns (catalogue on or off), lead campaigns and engagement campaigns with a mobile app destination if the app is eligible; some attribution settings are not available for certain campaign types `[M]`. How AEM is configured is in [02-signals](02-signals.md) and [09-app](09-app.md).
2. App promotion campaigns on iOS 14+ use AEM or Apple's SKAdNetwork (Apple's own app-install attribution system), set up in Events Manager; reporting for them can differ from other campaign types `[M]`.
3. The Advertiser Tracking Enabled flag (SDK for iOS 14.5 to 16.3.1, Conversions API and App Events API): an event from an opted-in iOS 14.5+ person should carry it; if not set, Meta "may restrict" its use of the event. It is true when ATT permission is granted and false when not. It applies to iOS 14 through 17.0; for earlier than iOS 14.5 the older Limit Ad Tracking setting is used. From SDK 17.0.0 the flag is no longer required: Meta relies on Apple's system for permission status, and the setter is deprecated for SDK v17+ on iOS 17+ `[M]`.

**How many people opt in.** Meta publishes no figure. Vendor figures disagree and cannot be reconciled from the sources read (section 3). A summary of an academic study says about 80 to 85 percent of Apple users rejected tracking when ATT began in April 2021 `[P]`.

**Browser and operating-system changes.** Vendor testing (Wicked Reports, 7 October 2025) reports that iOS 26 strips the click identifiers Meta and Google add to URLs in Safari, Mail and Messages, with first-party order records unaffected `[P]`. Other vendors disagree on the iOS version (17 or 26); Apple's documentation was not read for this knowledge base `[P]`. Consequence if true `[I]`: a click identifier (fbc, the Facebook click ID) is a high-weight matching parameter (see [02-signals](02-signals.md)), so losing it lowers match quality for those visitors.

**Related change to reporting.** From 12 January 2026, the 7-day and 28-day view-through windows in Meta's Insights API return no data for all API versions `[M]`. This is a reporting change, not an ATT effect; it is explained in [10-measurement](10-measurement.md).

**Decision it drives.** Whether your measurement of iPhone traffic depends only on browser events (then use server-side events and AEM-compatible setup), and how much to discount iOS reporting when judging campaigns.

**Common mistakes.** Quoting one vendor's opt-in rate as the rate; treating the Advertiser Tracking Enabled flag as still needed on current SDKs; assuming ATT affects only app installs.

Sources: T12 official#F84–F87, F167–F169; changelog#F54; practitioner#F53, F102, F132–F134.

### 2.6 EU and UK: consent, less-personalised ads, regulators

**What it is.** In the European Region (EU, EEA, EFTA (European Free Trade Association) and the UK, as Meta defines it in a 2021 article) people must consent before Meta sets or reads any non-essential cookie or tracking technology `[M]`. Two things follow for advertisers: you must collect and respect consent on your own site (section 2.4), and the people Meta can personalise for are fewer.

**Consent on the Pixel.** Meta's Pixel consent API: call `fbq('consent','revoke')` before `fbq('init')` and on every page to pause Pixel fires; call `fbq('consent','grant')` once consent is given; a tag manager can host the code `[M]`. Pixel data includes HTTP headers (IP address, browser, page location, referrer), the Pixel ID and Facebook cookie, button-click data and optional custom values (for example conversion value, form field names); field values are captured only with Advanced Matching or conversion tracking `[M]`.

**2021 cookie controls.** From 6 July 2021 logged-in users in Europe see two controls, "App and website cookies" and "cookies from other companies", and Meta does not serve targeted ads on Meta's Audience Network (its ads on other apps and sites) to Europeans who decline cross-site cookies; Meta warned Audience Network performance might fall across the region (more no-bids and no-fills) `[M]`. Experiments: conversion metrics were limited for new experiments mixing European and non-European campaigns, and holdout tests were paused on 26 April 2021 `[M]`.

**Less-personalised ads (EU, EEA, Switzerland)** `[M]`. People can choose a free service with ads or a subscription with no ads (the subscription launched October 2023). Those who choose free can pick personalised or less-personalised ads (launched November 2024). Less-personalised ads use context from a session plus age, location, gender and how the person engages with ads. For advertisers Meta warns of fluctuations in audience reach and in cost per thousand impressions (CPM) and cost per action (CPA), smaller estimated audiences and higher CPA and CPM when more personal data is needed, and says metrics and reporting remain reliable and use aggregated, anonymised data. The subscription for no ads (EU and UK, in Accounts Centre, Meta's settings hub for linked accounts) is EUR 5.99 a month for one account plus EUR 4 for each extra on the web, and EUR 7.99 plus EUR 5.00 in app-store purchases `[M]`. A separate Help article covers how cookie-consent updates may affect ads and reporting `[M]`.

**Meta's figures about the effect, as reported by a practitioner (2 July 2025 newsroom post).** Less-personalised ads use almost 90 percent less data; early feedback shows 70 percent fewer onsite and 61 percent fewer offsite conversions than personalised ads, with small and medium direct-response advertisers most affected; and an almost 800 percent rise in ads people close as irrelevant or repetitive. No sample, period or method was published. Meta says the Commission's decision "undermines the goals of the DMA" `[P]`.

**Two dated positions on the EU model.**

| Date | Who | Position |
|---|---|---|
| 2 July 2025 | Meta | Disagrees with the Commission decision (above) |
| 8 December 2025 | European Commission | Accepts Meta's commitment to give EU users, from January 2026, a choice between fully personalised ads and a more limited personalised service; will seek feedback on impact and uptake; says users must have full and effective choice and that the case is not closed |

The European Commission's positions above are as reported by trade press `[P]`. A consumer group's analysis (BEUC, the European consumer organisation, March 2026) contests the model; only a search snippet was read `[P]`. The Commission's earlier steps: preliminary DMA findings on "pay or consent" on 1 July 2024 and a non-compliance decision on user choice in April 2025 `[P]`. No UK-specific consent or ad-choice text, and no measured EU delivery or cost effect of the 2026 model, was found; Meta's self-report above is the only figure.

**Decision it drives.** For EU and UK traffic, what share of visitors your consent tool will let the Pixel see, and whether to expect higher costs and less reach on Meta's side. Reporting of EU conversions should be read with both effects in mind `[I]`.

**Common mistakes.** Firing the Pixel before consent in the European Region; assuming "less-personalised" means fewer ads shown to the same person rather than ads chosen with less data; treating Meta's 70 and 61 percent as a prediction for your account.

Sources: T12 official#F78–F83, F149–F151, F178–F182; changelog#F40; practitioner#F28–F30, F104–F105, F124–F128; social#F20–F23.

### 2.7 US state privacy laws and Limited Data Use

**What it is.** In the United States there is no single federal privacy law covering advertising data, but a growing list of state laws give residents rights such as opting out of "sale" or "sharing" of personal data and of targeted advertising, as law-firm summaries describe the position `[P]`. Meta's answer is Limited Data Use: you send a flag with an event and Meta processes the data as a service provider (processor), limiting its use under its State-Specific Terms `[M]`. The advertiser decides, with its own legal counsel, when to send it; Meta's examples are when a customer opted out of sale or sharing, or on a Global Privacy Control signal from people in California or Colorado `[M]`. Meta first offered the flag in 2020 after the California Consumer Privacy Act (CCPA) took effect `[M]`.

**Products covered** `[M]`: the Meta Pixel, app events through the Facebook SDK, the App Events API, the Conversions API, the Offline Conversions API and the Audience Network SDK. For customer-list custom audiences LDU applies only to people in California (effective 1 June 2023) and must be set on each audience; flags do not carry over, so to enable it for California for audiences you uploaded earlier you upload new audiences or update the existing ones with the flag `[M]`.

**States and effective dates (developer data-processing page).**

| State | Effective |
|---|---|
| Colorado, Connecticut | 1 June 2023 |
| Florida, Oregon, Texas | 24 June 2024 |
| Montana | 23 September 2024 |
| Delaware, Nebraska, New Hampshire, New Jersey | 18 December 2024 |
| Minnesota | 2 June 2025 |
| Maryland | 9 September 2025 |
| Rhode Island | 17 November 2025 |
| California | No date in the row read |

`[M]`. The Help Centre's LDU table lists 13 states for Business Tools and Audience Network (California, Colorado, Connecticut, Delaware, Florida, Maryland, Minnesota, Montana, Nebraska, New Hampshire, New Jersey, Oregon, Texas) and does not list Rhode Island `[M]`. The 13 Help Centre states are California, Colorado, Connecticut, Delaware, Florida, Maryland, Minnesota, Montana, Nebraska, New Hampshire, New Jersey, Oregon and Texas; the newer developer data-processing page adds Rhode Island from 17 November 2025, so the two pages together name 14 states `[M]`. The developer page, which includes Rhode Island and shows dates, is the newer of the two; check the live Help Centre before relying on either list. The 2023 Pixel page that named only California, Colorado and Connecticut is superseded.

**How it is sent.**

- Pixel: `fbq('dataProcessingOptions', [], ...)` before `fbq('init')` leaves LDU off; `fbq('dataProcessingOptions', ['LDU'], 0, 0)` turns it on and lets Meta locate the person; `fbq('dataProcessingOptions', ['LDU'], 1, 1000)` sets the United States and California explicitly `[M]`.
- Conversions API (and Offline Conversions API): the fields `data_processing_options`, `data_processing_options_country` and `data_processing_options_state` sit inside each event object in the `data` array. An empty array or an omitted field means LDU is not enabled `[M]`.
- Codes: country 1 is the United States and 0 means Meta locates the person; states 1000 California, 1001 Colorado, 1002 Connecticut, 1003 Florida, 1004 Oregon, 1005 Texas, 1006 Montana, 1007 Delaware, 1008 Nebraska, 1009 New Hampshire, 1010 New Jersey, 1011 Minnesota, 1012 Maryland, 1013 Rhode Island, 0 to locate. If you set a country you must set a state `[M]`.
- Customer lists: `DATA_PROCESSING_OPTIONS`, with optional `_COUNTRY` and `_STATE` `[M]`.

**What it costs you.** Meta states that LDU may affect campaign performance and effectiveness, that retargeting and measurement are limited (Business Tools and Audience Network), and that customer-list audience size may be affected `[M]`. Meta's pages do not say whether flagged conversions still appear in reporting. A vendor (AuditSocials, 18 June 2026) says a flagged event stops being used for personalisation (custom audience membership, lookalikes, retargeting) while still counting for measurement and modelling; Meta's pages read do not confirm this `[P]`. Meta now recommends the Conversions API over the App Events API and Offline Conversions API for new integrations; the Conversions API supports web, app and offline events `[M]`.

**Worked example `[I]`.** A shop's consent tool records that a Colorado visitor sent a Global Privacy Control signal. The server sends this person's Purchase event with `data_processing_options: ["LDU"]`, `data_processing_options_country: 1`, `data_processing_options_state: 1001`. For a visitor with no opt-out signal it sends `data_processing_options: []`. Meta then limits the use of the first person's data, and the shop accepts that this person's event may be less useful for retargeting.

**State laws in the news (law-firm summaries, 2026) `[P]`.** Three comprehensive laws took effect on 1 January 2026 (Indiana, Kentucky, Rhode Island), with access, deletion, correction and opt-out rights; Oregon's amendments, effective 1 January 2026, prohibit selling precise geolocation and, in some circumstances, the data of people under 16; Maryland's law entered its enforcement phase on 1 April 2026; Virginia's ban on selling precise geolocation takes effect 1 July 2026; Oklahoma (effective 1 January 2027) and Alabama (signed 16 April 2026, effective 1 May 2027) were added. Regulators began coordinated investigations of companies that did not honour universal opt-out signals such as Global Privacy Control in late 2025, and by early 2026 at least a dozen state statutes required recognition; California's amended CCPA regulations took effect 1 January 2026. A law firm (12 October 2026) says enforcement risk concentrates on digital advertising and data sharing, sensitive data (health and geolocation) and opt-out failures, and that exemptions often cover less than businesses expect.

**Decision it drives.** Whether you set LDU from your consent signals, from geography, or both; and which states' rules apply to your customers. This is a legal judgment; this module only shows the mechanism.

**Common mistakes.** Believing LDU is "compliance in a box" (Meta's own pages warn of performance effects and say the advertiser decides when to use it); sending a country without a state; forgetting that customer-list flags must be set per audience.

Sources: T12 official#F1–F12, F91–F93, F144–F148; practitioner#F56–F63, F135–F137.

### 2.8 Ad review and the rejection reasons that matter for conversion ads

**What it is.** Meta checks ads against the Advertising Standards before they go live, looking at the image, video, text, targeting and destination (landing page or website). The system relies mainly on automation, with human reviewers training it and in some cases reviewing manually; review is typically completed within 24 hours, and ads can be reviewed again after going live `[M]`. Every ad is reviewed before going live and is rejected if a violation is found at any point; enforcement is imperfect when a new policy launches `[M]`. Edits to targeting, creative (images, text, links, videos), optimisation and billing event trigger a new review `[M]`.

**Why it behaves this way.** The destination is part of the review, so the landing page is judged as well as the ad `[M]`. The automatic system reads text and images at volume, so wording that asserts something about the viewer can trigger a rejection even when the intent was harmless `[I]`.

**Reasons Meta gives for a rejection** `[M]`: the ad does not comply with laws in the advertiser's jurisdiction; it discriminates against a group or demographic; it uses deceptive or misleading practices to scam people of money or personal information; or it does not follow the Community Standards, Advertising Standards, Commerce Policies or other policies and terms.

**Rules that most often touch conversion ads (as documented)**

| Policy | Rule (Meta wording condensed) | Date |
|---|---|---|
| Personal attributes | Ads must not assert or imply personal attributes (race, ethnicity, religion, beliefs, age, sexual orientation or practices, gender identity, disability, physical or mental health including medical conditions, vulnerable financial status, voting status, trade union membership, criminal record or name) and must not imply the advertiser knows personal, financial or medical information. Disallowed: "Are you bankrupt? Check out our services." Allowed: "New diabetes treatment available"; passing reference to gender or age groups; "you" without an attribute | Change log latest entry 26 June 2024 |
| Discriminatory practices | No discrimination or encouragement of it on listed attributes; no wrongful targeting or exclusion of groups with audience tools | Change log latest entry 20 December 2024 |
| Health and wellness | Ads promoting dietary, health, weight-loss or weight-gain products and services, and cosmetic products, procedures or surgeries, must target people 18 or older; prohibited: statements of inferiority about physical appearance, fat-pinching or wearable-only weight-loss claims, permanent skin-whitening claims, claims to cure listed diseases (diabetes, herpes, thyroid conditions, psoriasis, Ebola, cancer, autism, Alzheimer's, Parkinson's, ALS, HIV; the rule does not cover treating or managing symptoms), clickbait in these contexts. Cosmetic procedures and before-and-after depictions are permitted with 18+ targeting; dietary weight-loss ads must clearly state the time to noticeable results. The 18+ rule does not apply to general wellbeing products, general food including protein products, non-permanent cosmetics and dental products such as teeth whitening. Prescription weight-loss falls under the Drugs and Pharmaceuticals policy; sex toys and erotic products are prohibited | Version change-logged 22 July 2026 (earlier entry 26 December 2024) |
| Prohibited commercial practices | No deceptive pricing, unauthorised endorsements or guaranteed investment returns used to mislead for gain; awareness of scams is allowed if no sensitive information is revealed | Page read 2026 |
| Restricted goods and services (documents, financial services) | No fake, forged or stolen documents, goods or services; money muling or laundering | Page read 2026 |

All `[M]`. Meta says the same policies apply worldwide, applied by a global review team of more than 15,000 reviewers, and that ad quality uses customer feedback after a person clicks or views an ad (a global survey producing over 200 million responses a year); its recommended practices are accurate images and copy, clear delivery and return policies, honouring advertised policies, stating subscription terms and not running ads beyond stock or capacity `[M]`.

**A disputed health-rule change.** Vendor and social-post claims that the rule changed from 24 June 2026 are set out in section 4.1. The Meta AI assistant, replying on Threads on 17 June 2026, said it found no announcement `[A]`. Meta's own page, change-logged 22 July 2026, does not say whether any 24 June change is in it `[M]`. Check the live page.

**When an ad is rejected** `[M]`.

1. Meta emails you with a link to Business Support Home.
2. Choose one: edit the ad (it is resubmitted automatically); create a new ad (deleting the rejected ad may remove your ability to request re-review); or request another review if you think it was rejected incorrectly. An overturned rejection does not count as a violation.
3. To request review: Business Support Home > select the account or catalogue > select the ad, ad sets or campaigns > Request review > Submit. Meta aims to decide within 48 hours. If re-review upholds the rejection, the same ad cannot be submitted for another request. Re-review relies more on human reviewers.
4. Severe or repeated violations can restrict the business account, ad account, Page and/or user account; editing or deleting a rejected ad does not remove the violation.

Review turnaround figures describe different procedures, not a conflict: about 24 hours for first review, 48 hours for a requested re-review and typically 48 hours for an account-restriction review `[M]`.

**Practitioner and creator observations (not Meta).** Rejection causes listed by an agency: repeated Advertising Standards violations, circumventing systems and security or payment signals `[P]`. Creator claims about rejections, which section 4.1 lists, are not Meta statements. Meta's pages say a rejected ad's violation is not removed by editing or deleting it; they do not describe an "account reputation score" `[M]`.
**Where you see it.** Ads Manager (ad status), email, Business Support Home (rejected ads, feedback score, request review).

**Decision it drives.** How to word health, finance and personal-situation copy; whether to edit or request review (edit when the ad really breaches a rule, review when the rejection looks wrong); keeping the landing page consistent with the ad.

**Worked example `[I]`.** A debt-help service tries "Are you bankrupt? Check out our services." This matches Meta's own disallowed example. Meta's allowed examples ("New diabetes treatment available", "Meet seniors") state an offer without asserting a condition about the viewer, so a rewrite that describes the service and not the viewer follows the same pattern; Meta's review may still judge it differently, and financial products and services also trigger the special-category rules in 2.2.

**Common mistakes.** Deleting a rejected ad to "remove" it; resubmitting identical ads; ignoring the landing page; assuming a rule applies only to the ad text.

Sources: T12 official#F43–F45, F62–F68, F71–F77, F80, F115, F117–F120, F160–F161; practitioner#F72, F74; youtube#F98–F106; social#F18–F19, F43–F47.

### 2.9 Account quality, restrictions, appeals and circumvention

**What it is.** Meta can limit or disable an ad account, a business portfolio, a Page or a personal profile. Documented restriction types: lower daily spend limit or payment threshold; loss of some payment features; loss of some advertising features; loss of the ability to advertise on Meta platforms `[M]`.

**Triggers named by Meta** `[M]`: not following the Community Standards, Advertising Standards, Commerce Policies or other terms; a suspected compromised business portfolio or asset; not meeting two-factor authentication requirements; unusual payment or account activity, including high rates of failed or disputed payments. Meta may temporarily limit daily spend, billing frequency or payment features until it confirms compliance. Unusual-activity restrictions are temporary while Meta investigates; they can include a limited spend or lower payment threshold, loss of some payment features, loss of the ability to add admins, partners or users, and loss of the ability to create ad accounts `[M]`.

**What is restricted.** A restricted business portfolio cannot advertise; a restricted ad account has its ads and some assets disabled; a restricted Page cannot advertise; a restricted personal profile means that person cannot advertise, and an ad account where that person is the only user may also be disabled. Other members may still advertise `[M]`. A Facebook account's status affects its personal ad account; a portfolio's status affects the ad accounts, shops and assets it owns `[M]`. An agency says the appeal must be filed on the layer that was hit `[P]`.

**How to request review** `[M]`: Business Support Home > Account overview (or Account status overview) > select the restricted account > "What you can do". This may ask you to confirm identity, complete verification, secure the account or request a review. Only an admin can request review. Typical review time is 48 hours. If restrictions are upheld they stay and the account stays blocked; if not, the account is reinstated, but ads that ran before the restriction do not restart automatically and must be turned on in Ads Manager. The number of review requests is limited and the decision is final once complete; Meta emails the outcome. Business Support Home shows whether ad accounts or portfolios are disabled or restricted, with date ranges of 14, 30 or 90 days and Outstanding and Resolved tabs. Account Quality is still referenced by Meta's Transparency Centre and by practitioners; only a troubleshooting article was read `[M]`/`[P]`.

**Time limits and money.** A disabled ad account whose policy-violation status stays ineligible for reinstatement for six months cannot be reinstated, and unused prepaid services may be forfeited where the law allows; Meta may disable permanently earlier in some cases `[M]`. Vendors report a 180-day appeal window and a 30-day one; Meta's pages read do not give an appeal window `[P]`.

**Market note: Vietnam billing and tax `[M]`.** When an ad account's Sold To country is Vietnam, Meta adds value added tax (VAT) of 10% from 1 July 2025, for advertisers buying for business or personal use. The tax is added on top of the ad charges, so it also counts towards billing thresholds: an account whose charges reach a payment threshold sooner because of the added 10% is billed sooner than the ad spend alone would suggest `[I]`. A Vietnamese tax code can be added in Payment settings; adding it is optional for running ads, and if the advertiser is VAT-registered and provides it, it appears on receipts, which may help recover VAT subject to the tax authority's rules (Meta says it cannot give tax advice). Vietnam's local manual payment method listed is VNPay; local manual methods put the account on available funds (prepaid) rather than automatic billing. A 5% rate applied from June 2022 and no longer applies `[P]`; later trade and tax-adviser summaries mention further withholding duties for buyers that the sources read could not confirm on a primary tax page, so check them with an adviser before using them in a cost model `[P]`. Worked example `[I]`: an advertiser who plans USD 1,000 of ad delivery should budget USD 1,100 of cash after VAT.

Sources: T14 official#F24–F26; practitioner#F45.

**Circumvention.** Meta lists, among reasons it may restrict an advertiser: severe or repeated violations, trying to evade review or enforcement, using inauthentic accounts to set up business assets, and managing assets connected to other abusive assets `[M]`. In a statement on connecting AI tools Meta says bans typically follow advertising-standard violations (non-compliant ads, or creating new accounts to evade enforcement) `[M]`. Practitioners add that opening a replacement account to run the same ads, or moving an ad account or Page to another Business Manager to escape a restriction, counts as circumvention `[P]`. Creator advice on opening a new account after a personal block is listed in section 4.1.

**Health and wellness account restrictions.** One agency interview (5 February 2025) describes a split between "fully restricted" (patient portals, secured app sections, app domains) and "partially restricted" (most marketing sites, landing pages and lead forms; Conversions API still allowed) sources, and says some advertisers appealed to move from full to partial status with no success rate reported `[P]`.
**Prevention steps (agency).** Business verification, two-factor authentication for all admins, a business payment method whose name matches the business `[P]`.

**Where you see it.** Business Support Home (account status, rejected ads), Ads Manager banners, email.

**Decision it drives.** Who holds admin on each asset (only an admin can appeal); whether the restriction hits a portfolio, ad account, Page or person (appeal on the right layer); never opening a new account while an appeal is pending.

**Worked example `[I]`.** An ad account is disabled for repeated policy violations. The advertiser opens a new Business Manager and a new ad account the same day. Under Meta's circumvention statement, this is itself a violation, so the new assets can be restricted as well, and the original appeal is weakened. The documented route is to request review of the original restriction from Business Support Home (48 hours typical) and wait.

**Common mistakes.** Resubmitting the review repeatedly (the number is limited); appealing the wrong layer; assuming ads restart after reinstatement; treating a vendor's window (30 or 180 days) as Meta's.

Sources: T12 official#F67–F70, F109–F114, F159, F165–F166; practitioner#F64–F75, F138–F140, F147–F150; youtube#F31, F72–F94.

### 2.10 Meta's ad terms in 2026: status and what is firm

**What the in-force terms are (read on 30 November 2026)** `[M]`.

- **Commercial Terms**, effective date 6 March 2024. Content: you may not send Meta information prohibited by supplemental terms or policies; Meta may update the terms; the Commercial Terms govern over the general Terms; updates to the disputes section apply only to disputes arising after notice; continued use after notice means agreement; supplemental terms govern their own product in a conflict. Liability: Meta's aggregate liability is capped at the greater of USD 100 or the amount you paid in the past twelve months; you represent your use complies with law and indemnify Meta against third-party claims about your services, content or data. Disputes: US commercial claims go to arbitration (American Arbitration Association) with a class-action waiver and an opt-out within 30 days of first accepting an arbitration version; outside the US, claims against Meta Platforms, Inc. go to US courts and against Meta Platforms Ireland Limited to Irish courts; European users keep their DMA rights.
- **Self-Serve Ad Terms**, effective date 22 August 2025 (the 1 August 2020 version is superseded). Content: some Meta products can help set up ads, including automated selection of audience, placements, objectives and other criteria; these are optional and you can opt in or out. You are "solely responsible" for the order, ad content, targeting decisions and placements; Meta may reject or remove any ad; non-compliance can lead to cancellation, suspension or termination and forfeiture of unused advertiser balance where permitted. Meta uses best efforts and does not guarantee reach, number of people who see ads or clicks; it filters some click activity but is not responsible for click fraud. Meta may require supplemental terms for a feature, naming the Ad Creative Generative AI Terms as an example, which govern that feature in a conflict. Meta runs tests on its interfaces that may affect campaign performance, and you agree. By placing an order you grant Meta the right to access, index, cache, analyse or crawl content on your domains to develop and improve advertising and other business products, for research and training, and to maintain Meta products. The contracting entity is Meta Platforms, Inc. for US or Canada residents and Meta Platforms Ireland Limited elsewhere.

**The 2026 preview: canonical timeline.**

| Date | What happened | Source type |
|---|---|---|
| October 2026 (about 16 to 23 October) | Meta previewed updated terms; trade press read them as making advertisers responsible for the output of Meta's AI features | `[P]` |
| About 23 October 2026 | Press reports the date moved to 20 November 2026 | `[P]` |
| 30 October 2026 | The first effective date reported by press, citing Meta's banner (now superseded) | `[P]` |
| 3 November 2026 | An agency log says implementation was paused after inquiries from the European Commission and the UK Competition and Markets Authority (not confirmed on any Meta or regulator page read) | `[P]` |
| 12 November 2026 | A vendor quotes a Meta notice saying four advertiser terms (Commercial Terms, Product Catalog Terms, Self-Serve Ad Terms, Ad Creative Generative AI Terms) will not take effect on 20 November | `[P]` |
| 30 November 2026 | Meta's own pages for the Commercial Terms and the Self-Serve Ad Terms carry a banner saying the updates are on hold; no new date | `[M]` |

Outcome unknown. The 20 November date is now past, so any plan that depended on the new terms taking effect should be checked against Meta's live pages `[I]`. A vendor advises keeping a dated copy of the notice and notes the update "could return in a new form" `[P]`.

**What is firm and what is not.**

| Question | Answer | Tier |
|---|---|---|
| Are generative creative features governed by separate terms? | Yes: the Self-Serve Ad Terms name the Ad Creative Generative AI Terms as a supplemental term, and turning on "Prompts and responses" means agreeing to them. The text of those terms could not be read | `[M]` |
| Can automated features be switched off? | Meta's own terms say the automated set-up products are optional and you can opt in or out | `[M]` |
| Who is liable for changes Meta's AI features make? | No Meta page read states it. Press readings of the paused preview say the advertiser is "solely responsible" for AI-feature output whether or not it chose the feature; a Meta spokesperson said advertisers can switch off individual Advantage+ features at any time and did not say whether liability covers features never switched on | `[P]` |
| Do the in-force Commercial Terms mention AI? | A news snapshot found no AI reference; a spokesperson said the generative AI ad terms were "folded" into the Commercial Terms, which is not confirmed by Meta's text | `[P]` |
| Does Meta honour robots.txt under the preview's crawl clause? | Not resolved: one reading says the preview makes no promise; a Meta public-affairs manager is reported as saying the crawling terms only applied to Meta's ads and business products and content owners can still use robots.txt | `[P]` |

Practical guidance `[I]`: review which automatic features and auto-applied recommendations are enabled in each account, because the advertiser is the party that pays for the ads and, under the in-force Self-Serve Ad Terms, is solely responsible for ad content, targeting decisions and placements `[M]`.

**Advertiser cases reported in trade press `[P]`.** An agency found AI-added sitelinks, translated copy, AI images and carousels in live ads it had not enabled and pulled the ads; a retailer said an update opted it into an AI illustration on a human-made ad; another buyer turns off Meta's default AI automation on every campaign. One agency notes that replacing creative, changing format or duplicating can reselect enhancements, and that account-level defaults under Ad account settings > Creative features stop new features being switched on automatically. Each is a single account.

**Where you see it.** Banners on the terms pages; Ads Manager's creative-enhancement options; account settings; email notices.

**Decision it drives.** Whether to opt in or out of automated enhancements and generative features; whether to keep a dated record of the terms in force when you launch.

**Common mistakes.** Treating press descriptions of the paused preview as the law in force; assuming that 30 October or 20 November took effect; assuming that an option you did not choose cannot be on.

Sources: T12 official#F51–F56, F131–F143; practitioner#F5–F18, F22–F27, F92–F101; youtube#F107–F111; social#F15–F17.

### 2.11 The Meta AI business assistant and the AI connectors

**What they are, and what they can do.**

| Tool | What Meta's pages say | Limits of the evidence |
|---|---|---|
| Meta AI business assistant | A Help Centre banner offers support "around the clock" to resolve account issues and unblock a business; Meta describes it as for guidance, issue resolution and campaign recommendations in Ads Manager `[M]` | Whether it can change a campaign is not stated on any Meta page read. The assistant describes itself as able to analyse, recommend, draft or duplicate ads, set up A/B tests and prepare edits to budget, audience or placements as drafts, and says it cannot publish, change or spend budget without your confirmation, and that it emails account users within 24 hours of an auto-applied recommendation; these are AI answers, not tested and not found on a Meta page `[A]` |
| Business AI (announced 2 October 2025) | A sales concierge and agent that a business configures for WhatsApp and Messenger chats, Facebook and Instagram ads and its website; free for agents integrated with Facebook and Instagram ads (in testing at announcement); complex support questions can be handed to named support platforms `[M]` | A 13 percent ROAS rise for one brand is self-reported and not identifiably repeatable `[M]` |
| Ads AI connectors (announced 29 April 2026, open beta) | The Ads MCP server and the Ads CLI let an AI agent connect to an ad account for reporting, creating and editing ads, ad sets and campaigns in natural language, catalogue management and signal diagnostics; MCP set-up needs no developer credentials `[M]` | See below |

**The Ads MCP server in detail** `[M]`. Server at mcp.facebook.com/ads; works with any MCP client. Seven tool groups: comprehensive reporting; ad creation and management; catalogue creation and management; signals and datasets; help and troubleshooting; A/B tests and conversion lift studies; activity logs. Tokens need `ads_mcp_management` plus `ads_read` or `ads_management` at minimum; more permissions add tools; Employee-role system user tokens work and Admin-role ones do not.

- **Creation versus activation.** The create tools (`ads_create_campaign`, `ads_create_ad_set`, `ads_create_ad`) create entities in a paused state, and the AI client asks for confirmation before activation, but whether the server or only the client enforces it is not stated. `ads_activate_entity` changes a paused campaign, ad set or ad to active and starts spending budget; `ads_update_entity` changes fields on an existing entity with no stated limit on which fields.
- **Other writes.** Custom audience create, rule update and delete; `ads_update_custom_audience_users`, which adds or removes users on a customer-list audience by uploading hashed personal data; boosting organic Instagram posts into ads; pixel event rules (created inactive); pixel parameter create, read, update, delete; catalogue create, update, delete and feed rules; connecting or disconnecting event sources (after disconnecting, signals are no longer matched); A/B tests and lift studies; reading activity logs.
- **Draft mode.** New campaign work is saved for review before publishing; changes do not automatically pause running campaigns.
- **Safeguards: Ads MCP rules.** A rule denies one agent action on one ad account or catalogue; examples are denying any budget increase above 20 percent or denying delivery status changes. An administrator sets them in Meta Business Suite Settings > Integrations > Ads MCP server: choose an ad account or catalogue and set each action to Allowed or Blocked; budget changes can also be capped with a "Budgets set above this amount" limit (example USD 1,000); blocked actions show "Limited". Only people with full control of a business portfolio can set them. Rule actions for an ad account: create (always), `edit_budget` (triggers: percentage change, absolute change or absolute maximum; daily, lifetime or both), `edit_targeting`, `edit_creative`, `edit_status`, or all. Catalogue actions: `edit_catalog_products` and `edit_catalog_product_sets` (denied while the catalogue is active in ads). A paused rule is kept on ad accounts but removed on catalogues; there is no delete verb; the rules endpoints are in limited availability (a business not enrolled gets error code 10 on the ad account endpoint and HTTP 403 on the catalogue endpoint).
- **Safety statement.** Meta says connecting an ad account through the MCP server is safe and by itself unlikely to lead to a ban; bans typically follow advertising-standard violations `[M]`.
- **Ads CLI.** A command-line tool wrapping the Marketing API, authenticated with a system user access token; flags such as `--no-input` and `--force` suppress prompts for unattended use, and Meta lists AI agents among its users `[M]`.
- **Responsibility.** The Self-Serve Ad Terms and Commercial Terms as read do not say who is responsible for changes an AI tool makes; the only documented control is the MCP rules `[M]`. That an agent can create and then activate spending-capable entities with no stated server-side confirmation does not contradict the assistant's own description, because they are different products `[I]`.

**Also from Meta (developer policy, 28 April 2026).** Policy 10.5 keeps end advertisers in separate ad accounts; Policy 10.6.a, effective 3 February 2027, requires ad-buying solutions to disclose on request the amount spent separate from fees, their fee structure, and configuration and reporting in Meta terminology. Whether this affects your agency or vendor was not checked `[M]`.

**Where you see it.** Business Suite Settings > Integrations > Ads MCP server; the Help Centre's assistant chat; Ads Manager.

**Decision it drives.** Whether to connect an AI agent to a live account; which actions to block; whether the agent works in draft only.

**Worked example `[I]`.** An agency connects an AI assistant through the MCP server and sets rules: `edit_budget` with a percentage-change trigger (20 percent), `edit_status` blocked, and a "Budgets set above this amount" limit of USD 1,000. If the agent tries to raise a USD 500 daily budget by 40 percent, the rule denies the call, so the agent cannot silently scale spend. If the rules endpoint is not enabled for the business, the rule write fails with error code 10, and the account has no rule-level protection at all.

**Common mistakes.** Treating the assistant's description of its own limits as documentation; connecting an agent with a broader token than needed; assuming "paused on creation" means the agent cannot activate; forgetting that rules are limited availability.

Sources: T12 official#F57–F60, F121–F130, F153, F157–F159; official-dev-ai-connectors#F1–F33; meta-ai#F9–F11.

### 2.12 Litigation about the Pixel: one line per case

All items in this sub-section are court or regulator outcomes reported by law firms, news or summaries `[P]`; Meta's own pages do not describe them. They explain why tracking and consent rules matter; they say nothing about your own exposure.

| Court, date | Outcome |
|---|---|
| US District Court, N.D. California (Judge Orrick), In re Meta Pixel Healthcare Litigation, order of 30 October 2026 | Four Facebook user classes certified (patient button-click; patient health information; prescription drug information; patient device intrusion), class period from 17 June 2018; the device-intrusion class drops Conversions API and customer-list uploads; certification is not a finding of liability; plaintiffs count 664 provider web properties; Meta says providers configure the Pixel and its filters keep sensitive data out of ranking, and says it will appeal |
| N.D. California (Judge Pitts), In re Meta Pixel Tax Filing Cases, order of 30 March 2026 (reported 21 April) | Certification of a nationwide class denied: no tax information about any named plaintiff, and identifying tax data needs individual inquiries (defence-side account) |
| N.D. California, A.A. v. Meta Platforms, 13 November 2026 | Motion to dismiss granted: users had consented by agreeing to Meta's privacy policies, which disclosed tracking of purchases and browsing on third-party sites; the suit concerned reproductive health data; whether dismissal was with leave to amend is not stated (summary only) |
| Jena Higher Regional Court (Thuringia), 2 March 2026 | Meta ordered to pay EUR 3,000 damages to one consumer for large-scale tracking through Business Tools without valid consent, including health data; appeal to the Federal Court of Justice allowed, so not final |
| Dresden Higher Regional Court, 13 April 2026 | Confirmed EUR 1,500 non-material damages against Meta Platforms Ireland for Business Tools data collected from an Instagram user on third-party sites without a GDPR legal basis |
| Austria's Supreme Court, 18 December 2025 | Meta's personalised-ads model held unlawful under GDPR as of 2020: consent not specific, informed, unambiguous and freely given; access ordered within 14 days; EUR 500 damages; Meta says it no longer uses sensitive data for personalisation and disputes the third-party findings |

The 30 October certification and the 13 November dismissal are different cases before different judges, and the tax-filing denial and the healthcare certification point in opposite directions in different cases; they do not contradict each other `[P]`. Order dates are used above. The plaintiffs' theories in the healthcare case include breach of contract, intrusion upon seclusion and claims under California and federal wiretap and computer-access laws; law firms add that claims can arise under state all-party-consent wiretap statutes, state consumer-protection laws and state privacy laws `[P]`.

**Where you see it.** Not in Ads Manager or Events Manager. These cases surface through court orders and the law-firm and news reports listed above.

**Why this matters to an advertiser `[I]`.** The first three cases turn on what a site sent to Meta and what the visitor had agreed to; the European cases turn on whether consent was valid. Both are the same two questions that sections 2.4 and 2.6 ask: what do you send, and did the visitor agree?

**Decision it drives.** Whether to audit what each Pixel and API integration sends on health, tax and similar pages, and what your consent record shows.

**Common mistakes.** Reading a class certification as a verdict; reading the dismissal as a rule that consent in a privacy policy is always enough; carrying a ruling about one site type to another.

Sources: T12 practitioner#F31–F34, F90, F106–F123.

## 3. Practitioner evidence

Across this module the practitioner evidence is mostly vendor documentation, agency write-ups and law-firm summaries, with almost no measured data. It tells you what people observe and how they work around limits; it rarely gives a sample, and several authors sell tracking or recovery tools ("vendor"). Meta publishes no measurement of the effect of any restriction in this module, so none of the rows below can be checked against a Meta figure.

### 3.1 Special ad categories

Practitioners restate Meta's limits with some extra specifics that no Meta page read confirms.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Loomer, 9 December 2024, updated 6 March 2025 | Four categories; most ads do not qualify. Limits for financial, employment and housing: age generally 18 to 65+ with no narrowing, gender fixed to all, some detailed targeting unavailable and no exclusions, a radius of at least 15 miles, no postcode or zip targeting, lookalike and saved audiences unavailable (financial); Special Audience discontinued in 2022 | Independent practitioner guide; no test data | Agrees on the direction; the 15-mile and age-range figures are not on the Meta page read |
| Loomer, 2025 | Set the goal to a real conversion; avoid engagement or link-click goals; judge quality with conversion leads or offline conversions; avoid the "more volume" lead form type where data collection is restricted | No test data | Adds advice; mechanism consistent with 2.1 |
| Loomer, 2024 to 2025 | From January 2025 US advertisers in these categories using customer lists must certify the list is not from a consumer reporting agency, not based on sensitive information and follows policies; non-compliant campaigns paused from March 2025 | As announced | Disagrees with the later Meta change log, which cancels the requirement (2.2) |
| Gupta Media, 7 November 2025 | Meta opened Advantage+ audience, Advantage custom audience and Advantage detailed targeting to special categories; age and gender still barred; early Meta results cite lower cost per result | Trade newsletter, needs official check | Conflicts with Meta's Help article; unresolved |

Sources: T12 practitioner#F35–F37, F40–F41, F76–F80, F146.

### 3.2 Data source categories and restricted events

The evidence agrees that sensitive-topic sites lose events and that the effect is visible in Events Manager; it disagrees about which events and how to recover them. Most sources are tool vendors.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Haus, 25 November 2024 | Meta signalled health advertisers would face conversion-event limits from January 2025; severely affected brands could not send on-site events through Pixel or Conversions API; restrictions range from core setup to full restriction. Recommends geo experiments and marketing mix modelling | Vendor, developing report; expected effect, not measured | Agrees on tiers; date not on any Meta page |
| Accelerated Digital Media, 5 February 2025 | Fully restricted: patient portals, secured app sections, app domains. Partially restricted: most marketing sites, landing pages, lead forms, with Conversions API still allowed. Most US healthcare in the partial tier; EU companies face wider limits. Some appeals moved full to partial; no success rate | Interviews; no counts | Adds the tier-to-site mapping, not documented by Meta |
| Stape, 12 November 2026 | Audit steps (2.3); three levels as above; Purchase cannot be selected in an affected ad set; check CRM and Conversions API integrations separately; mislabel goes to the Meta representative | Vendor (server-side tracking) | Agrees with 2.3 |
| wetracked, date not given | Purchase, AddToCart and Lead may be removed; PageView and ViewContent may remain; first-party tools and the Conversions API do not bypass restrictions | Vendor | Agrees on tiers; event list is vendor-only |
| Elevar, 8 January 2026 | Workaround: send server-side custom events alongside standard ones and optimise on a custom purchase event; warns of penalties including account bans | Vendor documentation | Contradicts Meta's notice (as quoted) not to duplicate restricted events with custom events; custom events also sit in the same categorised dataset |
| CustomerLabs, updated 25 October 2026 | Scrub health terms from URLs and query strings, strip sensitive fields before server-side sends, rename health events to generic labels, remove the Pixel | Vendor; the source does not show these satisfy Meta policy | Consistent with Meta's rule on names and URLs; effect on categorisation unproven |
| Observer of dozens of advertisers (via social post) | Performance drops come from being categorised, not from core setup; custom events helped in the first round but less later; the only fix described is a new Conversions API-only dataset with data filters, untested | Observational | Adds; untested |

Sources: T12 practitioner#F1–F4, F81–F89, F138–F144; social#F30–F32.

### 3.3 Business tools terms, customer lists and prohibited data

| Who and when | What they found or do | Conditions | How it relates |
|---|---|---|---|
| Loomer, 2024 to 2025 | Safest reading of customer-list terms is to target only people who explicitly agreed to be contacted | His interpretation | Adds a cautious reading of Meta's warranty (2.4) |
| Loomer | Audience sharing between ad accounts needs a shared business email domain within one portfolio | As read from terms; needs official check | Not on a Meta page read |
| Stape, 12 November 2026 | Meta can categorise sites by subject and prohibits sending health-based event data | Vendor, not read from Meta | Agrees |
| Law360 and IBTimes relay (2026) | Meta's position in court: providers configure the Pixel and its filters keep sensitive data out of ranking and optimisation | Relayed; plaintiffs' count is separate | Agrees with Meta's terms on responsibility |

Sources: T12 practitioner#F38–F41, F81, F118.

### 3.4 App Tracking Transparency

The opt-in figures below cannot be reconciled: the denominators and periods differ and none comes from Meta.

| Who and when | What they found or do | Conditions | How it relates |
|---|---|---|---|
| AppsFlyer, 24 April 2025 | 50 percent of users globally consent to tracking, up about 10 points since launch; France just under 51 percent, Germany 47 percent | Vendor press release; denominator not stated | Context only; no Meta figure |
| Airbridge, updated 5 November 2026 | Opt-in low of 13.85 percent in mid-2024 | Vendor; unsourced | Conflicts with the figure above; unreconciled |
| Aridor, Che, Hollenbeck, Kaiser, McCarthy, Management Science (forthcoming as of September 2025; summary) | ATT caused a large fall in the effectiveness of targeted online advertising and large revenue losses, mostly for smaller e-commerce firms; revenue growth of firms most dependent on Meta fell 37 percent relative to Meta customers with more diverse ad budgets; Meta's share of online advertising fell 4.4 percent after ATT; firms with high Apple-device revenue shares saw declines about 40 percent larger | Academic study, read as a summary; CPM and CPA not in the summary | Adds an independent size estimate of the effect |
| Meta blog of 14 February 2022, as summarised | The iOS web conversion reporting gap narrowed from about 15 percent (September 2021) to about 8 percent with conversion modelling; Meta expected about USD 10 billion lower 2022 revenue from Apple's changes, as widely reported | Meta's own figures via a practitioner summary; no method read | Agrees that modelling recovers some reporting |
| Wicked Reports, 7 October 2025 | iOS 26 strips click identifiers in Safari, Mail and Messages | Vendor testing | Disputed on iOS version by other vendors |
| FunnelFox, 16 June 2026 | If Ads Manager and business records differ by more than 20 percent, check event setup, Conversions API and partner deduplication; use blended ROAS when platform reporting is unreliable | Vendor rule of thumb | Meta sets no gap tolerance |

Sources: T12 practitioner#F42–F44, F47–F49, F51–F55, F102–F103, F129–F134.

### 3.5 EU and UK

| Who and when | What they found or do | Conditions | How it relates |
|---|---|---|---|
| IAPP, 12 November 2024 | Free option uses context from one session plus age, gender, location and ad engagement; Meta said it remains "steadfast" that personalised ads are best; the European Data Protection Board issued a non-binding opinion in April 2024 against pay-or-consent | Trade body report | Agrees with Meta's article |
| TechRadar, December 2025 | Expects weaker returns as targeting becomes less efficient for opt-out users | Writer's expectation | Consistent with Meta's own caution |
| Seufert, 28 September 2025 | UK option launched in late September 2025: GBP 2.99 a month (about USD 3.99) against EUR 5.99 in the EU; the Commission's view is that a binary "pay or okay" model violates the DMA; the UK data regulator had approved the model earlier (author's account) | Single author; no UK regulator source read | Adds the UK; unconfirmed |

Sources: T12 practitioner#F104–F105, F128; social#F21–F23.

### 3.6 Limited Data Use and state law

| Who and when | What they found or do | Conditions | How it relates |
|---|---|---|---|
| AuditSocials, 18 June 2026 | LDU stops an event feeding personalisation but it still counts for measurement and modelling; the advertiser chooses geography-based or its own signal | Vendor; needs official check | Meta's pages say only that performance and measurement may be limited |
| Law-firm summaries, 2026 | State-law dates and enforcement trends listed in 2.7; Alston & Bird, 12 October 2026: risk concentrated in advertising and data sharing, sensitive data and opt-out failures | Legal summaries, not advice for your case | Context for the LDU list |

Sources: T12 practitioner#F56–F63, F135–F137.

### 3.7 Ad review, accounts and terms

| Who and when | What they found or do | Conditions | How it relates |
|---|---|---|---|
| Relevant Audience (agency that sells recovery services) | Four layers can be penalised separately; appeal on the layer hit; review typically 48 hours, do not resubmit; replacement accounts are circumvention; prevention steps | Vendor bias | Agrees with Meta's pages |
| Graphed, 21 December 2025 | Restriction causes and the appeal path; do not open a new Business Manager while appealing | Vendor guide | Agrees |
| Cropink | Disabled ad accounts can be appealed only within 180 days | Vendor; needs official check | Meta pages read give no window |
| PPC Land, Relevant Audience, The Keyword, CIO, Beri, 22 to 25 October 2026 | Preview text on AI-feature liability, crawling and dates | Trade press; Meta's text not read | Section 2.10 |
| Madgicx, 12 November 2026; Common Thread, 3 November 2026 | Four terms will not take effect on 20 November; implementation paused after regulator inquiries; keep a dated copy of the notice | Vendor and agency | Consistent with Meta's "on hold" banner; regulator inquiry unconfirmed |
| Exverus (agency), JumpFly and others via trade press | AI-added elements appeared in live ads; account defaults under Creative features stop new ones being switched on | Single accounts | Shows why 2.10's advice to review enabled features exists |
| Meta announcement, 28 October 2026, as relayed by The Keyword and others | Product browsing added to existing ads unless the advertiser opts out; Meta cites a 3 percent average conversion lift from an experiment (6 to 21 August 2026, about 117,700 advertisers) | Not found on any Meta page read; no method | Unverified claim attributed to Meta |

Sources: T12 practitioner#F5–F27, F64–F75, F92–F101, F147–F150.

## 4. Field hypotheses (untested)

Each row is something a social-media post, a creator video or an AI assistant said. None is advice, and none was verified against a Meta page or data.

### 4.1 Social posts and creator videos `[S]`

| Who and when | Claim | How to test | Relation to Meta's statements |
|---|---|---|---|
| Creator, 2026 (account data, one supplement brand) | A server-side workaround for restricted health events cut cost per purchase by 60 percent and raised ROAS from 1.8 to 4.2 | Single brand; to test, compare a matched pair of campaigns before and after, and check the account for new restriction notices. Meta's custom-event rule (2.3) makes the approach risky | Meta says custom events replicating restricted events are against its terms; no Meta statement on outcome |
| Creators, 2026 | Classification is automatic with no human review, scans pixel events, payloads, URLs and landing-page copy, and arrives in "waves" that hit similar brands | Record the dates of Events Manager notices against changes to URLs, event names and copy | Meta says systems may detect and restrict; it does not describe the method |
| Creators and one Shopify forum author, 2025 to 2026 | Product pages naming a medical condition, treatment-named events or before-and-after pages trigger restrictions; a store was auto-labelled "Health & Wellness" by mistake | Remove one trigger at a time on a staging dataset and watch the category in Events Manager | Meta's examples of categories are broad; no named trigger list |
| Creator, 2026 | Health and wellness restrictions are permanent once applied | Request a category review and record the answer | Contradicted by Meta's documented review route |
| Creator, 2026 | Review of an exemption takes 2 to 5 business days and needs ingredient lists and certifications; FDA-approved over-the-counter medicines, registered devices and wellness vitamins are exempt | Ask Meta's representative for the written process | Not on any Meta page read |
| Creators, 2026 | Escalated appeals take 2 hours to 3 weeks; support reps cannot overturn decisions; a page restriction has a 100 percent appeal success rate with templates; a personal-account block has a 10 percent resolution chance | Keep a log of each appeal's dates and outcomes | Meta states a typical 48-hour review and a limited number of requests, and gives no success rates |
| Social poster, 2026 | From 1 November 2026 Meta removes self-serve registration from most accounts so humans review ads; rejected-ad history lowers account-wide quality scores | Compare review times before and after; log rejections | Meta says editing or deleting a rejected ad does not remove the violation; no "quality score" of this kind is documented |
| Commentator, April 2026 | Meta tested unskippable ads in Europe for users on less-personalised ads | Observe EU feed placements; look for a Meta announcement | Not on any Meta page read |
| Commentator, late October 2026 | A neobank's credit-card BINs were stopped, with about 95 percent of affected users restored via a debit BIN or bank-debit invoice; Meta moved large advertisers from cards to invoicing in April 2026 | Check the payment-method notices in your own account | No Meta source |
| Creators, 2026 | Special-category rules apply to all insurance campaigns; publishing needs personal identity verification; bypassing the rules leads to immediate personal IP bans; ads cannot collect zip or birthday, but a post-click landing page may | Ask Meta support in writing; read the live Help article | Meta's Help article names financial products and services and does not name insurance; the other claims are not on any page read |
| Creator video, November 2026 | A court fined Meta USD 25 billion with 15 percent annual interest for misleading users about privacy settings | Find the order in a court record | Not found on any court or Meta source read; it also looks outside the scope of Pixel and Conversions API issues, so use no figure from it |
| Creator, 2026 | An arbitration window under the new terms closes about 20 December 2026 | Read the live terms | The terms are on hold per Meta; no Meta page confirms any such window |
| Maternity store merchant, in a social media post, date not given | Purchase, InitiateCheckout and AddPaymentInfo were restricted for the store's data source | Check which standard events the dataset still offers in Events Manager and in the ad set's performance goal | Meta names no list of restricted events (section 2.3); this is one store's report |
| Social media posts in the same reports, date not given | A new dataset and a new portfolio on the same domain were also restricted, which suggests the classification follows the domain | Create a dataset on a different domain and compare its category with the original | Meta describes restrictions on data sources and does not say that the domain is the unit |
| Vendor post and social post, posted 30 June 2026 | From 24 June 2026, side-by-side before-and-after images are banned only when combined with a prohibited claim; vitamins and high-protein products lost the 18+ limit; the change was rolled out in stages to 14 August 2026 | Check the live health and wellness page for any 24 June change, and compare how an ad with before-and-after images is reviewed before and after the date | Meta's page change-logged 22 July 2026 does not say whether the change is in it; the AI assistant says it found no announcement (section 2.8) |
| Creators, dates not given | Ads that assert debt or health are rejected instantly; framing results as third-party outcomes passes; accumulated rejections lower an account's reputation and bring stricter scanning; manual review often overturns automatic rejections | Log each rejection and each review outcome for a set of test ads | Meta says a rejected ad's violation is not removed by editing or deleting it, and does not describe an account reputation score (section 2.8) |
| Creator, date not given | Advises opening a new account on an unused device after a personal-account block; the source adds that even the creator does not endorse it | None: the step is not recommended | Contrary to Meta's statement that creating new accounts to evade enforcement is a violation (section 2.9) |

Sources: T12 youtube#F1–F13, F23–F46, F54–F60, F64, F72–F94, F113, F116–F117; social#F9–F11, F18–F19, F27–F29, F36–F41, F48.

### 4.2 AI assistant answers `[A]`

These come from Meta's business AI assistant on 30 November 2026. The assistant's answers cite no Meta article for the points below, and it said at times that it could not find legal wording.

| Who and when | Claim | How to test | Relation to Meta's statements |
|---|---|---|---|
| Meta AI business assistant, 30 November 2026 | "Credit" is a special ad category option in Ads Manager | Open the Special Ad Categories menu when creating a campaign | Contradicts Meta's change log (deprecated 14 January 2025) and Help article |
| Meta AI business assistant | A data source has 60 days to be categorised | Read the dated notice in Events Manager | Agrees with the Help page (60 days) |
| Meta AI business assistant | Three restriction types: core setup, standard events, full restrictions | Read the notice text | Agrees with Meta's Help page |
| Meta AI business assistant | It prepares budget, audience and placement edits as drafts and does not publish, change or spend budget without your confirmation; it emails account users within 24 hours of an auto-applied recommendation | Try a draft-only request on a test account and check email and the activity log | Not stated on any Meta page read; the "24-hour email" has no Meta source |
| Meta AI business assistant | The advertiser "remains responsible" for ads even when using AI or automated recommendations | Ask Meta for a written clause | No Meta page read states it; the Self-Serve Ad Terms say you are solely responsible for content, targeting and placements |

Sources: T12 meta-ai#F1–F11.

## 5. What is not known

**Not published by Meta, as far as the sources read show**

- Which standard events a restricted health or financial source loses. Meta says "specific" mid- and lower-funnel events and does not name them; examples come from vendors and individual advertisers. The financial-services event list was not found in any source.
- The date Meta started restricting health and wellness sources. Dated statements come from quoted notices (20 November and 6 December 2024) and from vendors ("from January 2025", and a February 2025 mention in one search snippet); none is on a Meta page read.
- The measured effect of data-source restrictions on spend, cost per acquisition, ROAS or conversions; the size of the effect of Limited Data Use on delivery; and whether flagged conversions still appear in reporting.
- How Meta decides a category for a given site, and any rate or time for category-review outcomes (the request route is documented; no success rate or time is).
- Any appeal success rate for ad rejections, and any appeal window for disabled accounts (30 and 180 days are vendor figures).
- The full list of ad-review rejection reasons and the prohibited list beyond the examples read; the Account Quality hub (only a troubleshooting article was read).
- The text of the Ad Creative Generative AI Terms and of the State-Specific Terms (the pages could not be read), and therefore who is responsible for changes Meta's AI tools make.
- Whether the Meta AI business assistant can change a campaign; whether the Ads MCP server confirms activation on the server or only in the AI client; per-tool reference pages and the Ads CLI command reference were not read.
- A current Help Centre article on App Tracking Transparency for advertisers; any Meta figure for the opt-in rate; Apple's own documentation on click-identifier stripping.
- The Help Centre article on less-personalised ads in the EU and UK, and any UK-specific consent or ad-choice text; any measured EU delivery or cost effect of the 2026 model beyond Meta's self-report.
- Where Advantage+ audience applies inside a special ad category (the body of the v26.0 change-log entry was not read); whether the certification field for customer lists in these categories has any live meaning.
- Meta's 3 percent product-browsing claim, the 28 October 2026 default and the 2026-10-06 Creative Studio announcement: reported by press, not found on a Meta page read.

**Unresolved conflicts (both sides are shown; check the live pages)**

- **Health and wellness before/after rule.** Meta's page (22 July 2026) requires 18+ targeting for before/after imagery of cosmetic procedures; a vendor post says a change on 24 June 2026 relaxed the rule; an AI answer says no announcement was found. A search snippet suggested a separate policy bans side-by-side weight-loss before/after imagery, and that page returned no text.
- **Rhode Island in Limited Data Use.** The developer page lists it from 17 November 2025; the Help Centre table does not.
- **Who is liable for AI changes** and **whether Meta honours robots.txt** under the paused preview (2.10).
- **Opt-in rates for Apple's tracking prompt** (13.85 to 50 percent, different denominators).
- **Which iOS version strips click identifiers** (17 or 26).
- **Commission and Meta positions on the EU model**: two dated positions, with the case not closed.

**Items waiting for verification**

- The status of the Commercial Terms and Self-Serve Ad Terms preview after 30 November 2026.
- Whether Meta has appealed the 30 October 2026 healthcare class certification and the post-order schedule (a practitioner says it will); whether the 13 November 2026 dismissal was with or without leave to amend; and cases that were found but not read (a Washington state supreme court case about a children's hospital Pixel, a federal appeals-court case about an eyewear retailer, hospital and food-bank Pixel suits and an advertising-technology standing ruling of 21 September 2026).
- Whether the developer transparency rule for ad-buying solutions (Policy 10.6.a, effective 3 February 2027) affects the reader's agency or vendor.
- The 3 percent claim and the neobank card-stop report in section 4.

## 6. Check yourself

1. **A US mortgage broker declares the Financial products and services category. Name two targeting options it will no longer have and say why Meta removes them.**
   Answer: Meta lists age, gender, postcode and ZIP, detailed-targeting exclusions, lookalike and saved audiences among limited or unavailable options. The reason is Meta's discriminatory-practices rule, since excluding people from housing, jobs and credit by such attributes can cause harm `[M]`; the mechanism is that the tools which allow exclusion are not offered `[I]`.

2. **An ad set can no longer select Purchase as its goal, and the Pixel is working. Name three possible policy causes and the first screen you open.**
   Answer: the data source was assigned to a restricted category (by Meta or by you), a restriction on certain standard events is in place, or a full restriction applies. Open Events Manager > Datasets > Settings > Manage data source categories, and read the Diagnostics tab and notifications `[M]`.

3. **Why does Meta recommend an upper-funnel event when a lower-funnel event is restricted, and what do you lose by following that advice?**
   Answer: an unrestricted event keeps optimisation working without sharing prohibited information `[M]`. The cost is that the system finds people likely to do the event you ask for, not the one you want, so conversion quality can fall `[I]`.

4. **Your product pages are for a skin-treatment clinic. List three places where condition names can leak into data sent to Meta.**
   Answer: URLs and URL parameters, custom event names and custom data, and audience or custom conversion names `[M]`. Under core setup the URL is cut to the domain, but sending the data is still the advertiser's responsibility `[M]`.

5. **A visitor from Colorado sends a Global Privacy Control signal. What do you add to the event, and what two things must you not forget?**
   Answer: `data_processing_options: ["LDU"]` with country 1 and state 1001; if a country is set, a state must be set; customer-list flags must be set per audience `[M]`. Meta says performance and measurement may be limited, and the decision of when to use the flag is the advertiser's `[M]`.

6. **An ad is rejected. Why should you not delete it, and what would make a request for review the better choice than an edit?**
   Answer: deleting may remove the ability to request re-review and does not remove the violation; request review when the ad does not actually break the policy (an overturned rejection does not count as a violation); edit when it does `[M]`.

7. **An account is disabled. What must you not do while the appeal is pending, and what limits does Meta put on review requests?**
   Answer: do not open a new account or move assets to another business to get around the restriction, because Meta treats that as circumvention, a violation in itself. Meta says only an admin can request review, the number of requests is limited and the decision is final once complete `[M]`.

8. **A colleague says "the new Meta terms take effect 20 November, so we are now liable for AI changes." What do you check and what do you answer?**
   Answer: Meta's own banners read on 30 November 2026 say the updates are on hold, with no date; the date and the liability reading come from press; meanwhile the Self-Serve Ad Terms in force make the advertiser solely responsible for content, targeting and placements, and automated features can be switched off `[M]`/`[P]`.

9. **Two vendors report different Apple opt-in rates (50 percent and 13.85 percent). Why can you not simply choose one?**
   Answer: the denominators and periods differ, and neither is from Meta; the right response is to measure iPhone traffic in your own data `[P]`/`[I]`.

10. **A court certifies a class of patients suing over Pixel data. Does it mean Meta or the websites were found liable? What do the Pixel cases tell you to audit?**
    Answer: no, certification is a procedural step, not a finding of liability `[P]`. They point to auditing what each integration sends on health and similar pages and what the visitor had agreed to `[I]`.

## 7. Connects to

- [02-signals](02-signals.md): the events, parameters and consent mechanics here decide which signals are allowed to exist; data-source restrictions and blocked parameters change what Event Match Quality and event coverage mean.
- [05-audiences](05-audiences.md): special-category limits, restricted audiences and customer-list terms constrain every audience choice.
- [08-leads-messaging](08-leads-messaging.md): lead forms in special categories, personal-attribute rules for lead copy and customer-information handling.
- [09-app](09-app.md): App Tracking Transparency, Aggregated Event Measurement and SKAdNetwork shape iOS app measurement.
- [10-measurement](10-measurement.md): view-window removal (12 January 2026), consent-driven gaps and modelled conversions affect reported numbers.
- [11-diagnostics](11-diagnostics.md): use the checks in 2.3, 2.8 and 2.9 when events, delivery or ads change without a setting change.
- [12-playbooks](12-playbooks.md): sensitive-vertical and EU-traffic playbooks start from these limits.
