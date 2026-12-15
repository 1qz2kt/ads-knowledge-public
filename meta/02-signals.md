# 02 — Signals: how conversion data reaches Meta

Verified on: 2026-11-30 · Updated on: 2026-12-05 from later platform pages (sections 2.2, 2.3, 2.5 to 2.8, 2.10, 2.11, 2.14, 2.15, 2.17, 2.19, 3, 4, 5, 6 and 7; what changed is in section 8) · Tags: see [README](README.md#evidence-tags)

**Where this sits:** This is the third module in the chain. Module 01 showed that every auction depends on a prediction of what a person will do and that the prediction learns from outcomes. This module covers how those outcomes, the "signals", get from your website, app, shop or CRM to Meta, and what makes them good or bad.
**Read first:** [00-foundations](00-foundations.md) (campaigns, ad sets, objectives, results) and [01-system-model](01-system-model.md) (auction, estimated action rate, learning phase).
**After this you can:**
- Explain why the quality and completeness of conversion data changes who sees your ads and what you pay, using the link from events to the estimated action rate and the learning phase.
- Describe what the Meta Pixel and the Conversions API each send, why you normally run both, and choose among the four documented setup options.
- Work out, for one purchase that reaches Meta twice, whether it is counted once or twice, and what you must send for deduplication to work.
- Read Event Match Quality, event coverage, freshness and diagnostics, and run a signal-health check built only from documented facts.
- Say what Aggregated Event Measurement, on-device measurement, Limited Data Use and consent change, and which parts of the signal-loss story are documented and which are only vendor or creator claims.

## 1. The idea in plain words

An advertising system that cannot see what happened after the ad is blind. Meta shows your ad to a person, the person leaves Facebook or Instagram, goes to your website, and buys something an hour or a week later. Meta is not in your shop. The only way it can learn that the ad worked is if you, or a tool acting for you, tell it.

Signals do two jobs. They are the scoreboard: the purchases you see in reports are the messages Meta received and could connect to an ad. They are also the teacher: the system that decides who sees your ad next learns from which people turned into a purchase and which did not. If the messages are missing, late, wrong or counted twice, both jobs suffer. You get a distorted scoreboard, and a system that is learning from a distorted picture.

Messages can travel by two routes: the browser route and the server route. The browser route is easy, but a browser can block it, close before it finishes, or refuse to share cookies. The server route is harder to build, but it does not depend on the visitor's browser. Most advertisers use both, which creates a new problem: the same purchase arrives twice. Meta has a method to recognise the duplicate, but only if you label each copy the same way.

Meta also needs to know which person a message is about. It cannot read minds, so each message carries scrambled pieces of contact details and some browser identifiers, and Meta tries to match them to an account. The more and better the pieces, the more messages it can use.

Finally, the rules around all this are changing. Privacy laws, consent banners, Apple's browser and phone rules, and Meta's own settings decide which messages may be sent and which are kept. This module explains each route, each label, each score and each rule, and separates what Meta has documented from what only vendors and creators say.

### Key terms used in this module

Each term is given in plain words first, then precisely. Terms from earlier modules ([ad set](14-glossary.md#ad-set), [result](14-glossary.md#result), [optimisation event](14-glossary.md#optimisation-event), [estimated action rate](14-glossary.md#estimated-action-rate), [learning phase](14-glossary.md#learning-phase)) are used as defined there.

Definitions moved from the opening story, in plain words first:

- Messages that tell Meta what a person did are called signals; see the [**signal**](14-glossary.md#signal) entry below `[M]`.
- A small piece of code on your website, the [**Pixel**](14-glossary.md#meta-pixel), runs inside the visitor's browser and reports what it sees `[M]`.
- [**Business Tools**](14-glossary.md#signal): Meta's tools for sending business data to Meta, namely the Pixel, the Conversions API, the app SDK (Meta's software kit for apps) and offline uploads `[M]`.
- Your own server telling Meta's server directly is the server route, described by the [**Conversions API**](14-glossary.md#conversions-api) entry below `[M]`.

**Signals and events.**

- [**Signal**](14-glossary.md#signal). In plain words, a message from outside Meta's apps that tells Meta what a person did. Precisely, it is the shared name for data that businesses send to Meta through Meta's Business Tools (the Pixel, the Conversions API, the app SDK and offline uploads); Meta lists this off-Meta behaviour as one input to the estimated action rate `[M]`.
- [**Event**](14-glossary.md#event). In plain words, one recorded action, such as "viewed a product" or "bought something". Precisely, a single action sent to Meta with a name (`event_name`), a time and optional extra detail; a purchase made once is one event `[M]`.
- [**Parameter**](14-glossary.md#parameter). In plain words, a detail attached to an event, such as how much the purchase was worth. Precisely, a named field inside the event, for example `value`, `currency` or `content_ids`; the ones Meta defines are the standard parameters, and advertisers may add their own custom properties `[M]`.
- [**Standard event**](14-glossary.md#standard-event). In plain words, an event with a name Meta already knows. Precisely, one of 17 named actions (Purchase, AddToCart, Lead and others) that Meta defines, with defined parameters; the reference page listing them was last updated on 2024-07-16 `[M]`.
- [**Custom event**](14-glossary.md#custom-event). In plain words, an event you name yourself. Precisely, an action sent with `fbq('trackCustom')`, with a name of up to 50 characters `[M]`.
- [**Custom conversion**](14-glossary.md#custom-conversion). In plain words, a rule you create inside Events Manager that counts something more specific, such as visits to a thank-you page. Precisely, a rule applied to standard events, custom events or all URL traffic, created in Events Manager; it can be used as a performance goal or to define audiences `[M]`.

**The two routes and the place data lands.**

- [**Meta Pixel**](14-glossary.md#meta-pixel). In plain words, a piece of code on your website that reports visitor actions. Precisely, JavaScript base code that runs in the visitor's browser and sends events (and automatic page information) to Meta `[M]`.
- [**Conversions API**](14-glossary.md#conversions-api) (CAPI), built on an application programming interface (API). In plain words, a way for your own server, platform or CRM to send events to Meta directly. Precisely, an interface that connects marketing data (website, app, business messaging and offline conversions) from the advertiser's server, website platform, app or CRM (customer relationship management) system to Meta systems used to optimise targeting, lower cost per result and measure outcomes `[M]`.
- [**Server event**](14-glossary.md#server-event). In plain words, an event sent by your server rather than by the browser. Precisely, an event sent through the Conversions API; it is processed like a Pixel event once received `[M]`.
- [**Action source**](14-glossary.md#action-source). In plain words, where the action happened (website, app, shop, phone and so on). Precisely, the required `action_source` field of a server event, with accepted values email, website, app, phone_call, chat, physical_store, system_generated, business_messaging and other `[M]`.
- [**Dataset**](14-glossary.md#dataset). In plain words, the container in your Meta account that receives events. Precisely, a container that can gather events from the Pixel, the App Events API, the legacy Offline Conversions API and the Messaging Events API; server events are linked to a dataset ID `[M]`.

**Telling Meta which person the event is about.**

- [**Cookie**](14-glossary.md#cookie). In plain words, a small text file a website stores in the visitor's browser so that it can recognise the browser later. Precisely, a name and value stored by a site in the browser; the Pixel uses cookies named `_fbp` and `_fbc` `[M]`.
- [**First-party cookie**](14-glossary.md#first-party-cookie). In plain words, a cookie set by the website the person is visiting, as opposed to one set by another company's site. Precisely, the Pixel saves `_fbp` as a first-party cookie for the website's own domain, and `_fbc` is stored under the advertiser's domain `[M]`.
- [**Click ID**](14-glossary.md#click-id). In plain words, a code Meta adds to the link when someone clicks your ad, which lets you tell Meta later that this visit came from that click. Precisely, the `fbclid` URL parameter, which Meta generates when a person clicks an ad on Facebook or Instagram; its stored form is the `fbc` value `[M]`.
- [**Hashing**](14-glossary.md#hashing). In plain words, scrambling a piece of text, such as an email address, with a fixed recipe so the original cannot be read but identical inputs always give identical scrambles. Precisely, Meta does not accept unhashed contact information (names, email, phone) except for fields listed as "do not hash", and the hash used is SHA-256 `[M]`.
- [**Event Match Quality**](14-glossary.md#event-match-quality) (EMQ, "match quality"). In plain words, a score for how well the contact details you send can be linked to a Meta account. Precisely, a score out of 10 for each server event, calculated from the quality of the customer information sent and the percentage of event instances matched to Meta accounts, using the last 48 hours of data `[M]`.
- [**Advanced matching**](14-glossary.md#advanced-matching). In plain words, letting the Pixel also send scrambled contact details it finds or is given. Precisely, a Pixel feature, automatic or manual, that passes customer information parameters (such as email and phone) with events; the equivalent on the server side is the `user_data` object `[M]`.

**Counting an event once.**

- [**Event ID**](14-glossary.md#event-id). In plain words, a label that is the same on both copies of one action. Precisely, a unique string chosen by the advertiser: `eventID` on the Pixel side and `event_id` on the server side `[M]`.
- [**Deduplication**](14-glossary.md#deduplication). In plain words, recognising that two messages describe one action and keeping only one. Precisely, the process by which Meta discards a later copy when the event name and the event ID match and both arrive within 48 hours `[M]`.
- [**Event coverage**](14-glossary.md#event-coverage). In plain words, how much of what the Pixel sees the server also sends. Precisely, the ratio of Conversions API events to unique Pixel browser events for the same event; Meta's target is 75% `[M]`.

**Gateways and attribution.**

- [**Parameter Builder**](14-glossary.md#parameter-builder). In plain words, a ready-made library that builds the click and browser identifiers and the hashed customer details for you. Precisely, an open-source library (client-side JavaScript; server-side PHP, Java, Python, Node.js and Ruby) that builds `fbc`, `fbp` and the client IP address and normalises and hashes customer information `[M]`.
- [**Signals Gateway**](14-glossary.md#signals-gateway). In plain words, a gateway you run between your site and Meta. Precisely, a gateway you run that receives events from your site, can filter and route them, and sends them on to destinations such as Meta `[M]`.
- [**Data pipeline**](14-glossary.md#data-pipeline). In plain words, the route one set of events takes inside the gateway. Precisely, one or more data sources, optional filters and one or more data destinations `[M]`.
- [**Conversions API Gateway**](14-glossary.md#conversions-api-gateway). In plain words, one of the two Gateway products. Precisely, one of the two Gateway Products; an instance can be upgraded from it to the Signals Gateway `[M]`.
- [**AppendAttribution**](14-glossary.md#appendattribution). In plain words, a message that passes your own attribution result back to Meta. Precisely, a Conversions API event named exactly `AppendAttribution`, which your own attribution pipeline sends after an original event such as a Purchase or an Install `[M]`.

**Measurement under privacy limits.**

- [**Aggregated Event Measurement**](14-glossary.md#aggregated-event-measurement) (AEM). In plain words, Meta's privacy method for measuring conversions from people on iPhones that have opted out of tracking. Precisely, a protocol for web and app events from iOS 14 and later devices (tied to the iOS 14.5 tracking prompt) in which identifiers are removed, differential privacy is added and data are aggregated across users `[M]`.
- [**On-device measurement**](14-glossary.md#on-device-measurement). In plain words, matching an ad view to a later purchase on the customer's own phone or computer. Precisely, the Pixel setting "Measure conversions on customer devices" in Events Manager `[M]`.
- [**Consent**](14-glossary.md#consent). In plain words, the visitor's permission to be tracked, usually given on a cookie banner. Precisely, in the language of Meta's terms, the lawful basis and rights an advertiser needs before sharing any information with Meta; in some jurisdictions (for example the EU) informed consent is required for cookies or similar storage `[M]`.
- [**Limited Data Use**](14-glossary.md#limited-data-use) (LDU). In plain words, a flag that tells Meta to handle an event under US state privacy rules, with fewer uses. Precisely, a data processing option; when it is sent, Meta processes the flagged personal information as a service provider or processor for people in states where it applies `[M]`.
- [**Modelled conversion**](14-glossary.md#modelled-conversion). In plain words, a conversion Meta estimates rather than observes. Precisely, Meta says modelled (estimated) metrics come from statistical modelling of activity that is hard to count, used where event data is missing or incomplete; they do not include conversions Meta can count directly `[M]` (see [10-measurement](10-measurement.md)). How the models are built and calibrated is not published (section 5).

## 2. Mechanics

### 2.1 Why signals matter: from your event to the estimated action rate

**What it is.** The signals you send are the part of the system that lives outside Meta. In module 01 the auction's score for an ad depends on the estimated action rate, Meta's prediction that this person takes the action the ad set is optimised for. Meta's official list of what that prediction draws on includes the person's behaviour on Meta's apps and their behaviour off Meta that businesses share through Business Tools (the Pixel, the Conversions API and the app SDK), together with the ad's content, the time of day and past interactions between people and ads `[M, 2020-06-11]`. Your signals are the off-Meta part of that list.

**Why the system behaves this way.** A prediction is only as good as the outcomes it has seen. The mechanism, step by step `[I]`:

1. Meta shows your ad to many people.
2. For some of them, an outcome (a purchase, a lead) happens on your website or in your app, outside Meta.
3. The outcome becomes visible to Meta only if you send an event and Meta can connect it to a person who saw or clicked the ad.
4. Connected outcomes count as results for the ad set, and they feed the system that learns which people and which ads lead to results.
5. Outcomes that are never sent, never matched, or sent too late are, from Meta's side, as if they never happened.

Two documented facts make this concrete. First, Meta states that sending events in real time, or as close to it as possible, improves reporting timeliness, audience updates and ad delivery, because delivery needs to judge the likelihood of action after an ad view `[M]`. Second, Meta's engineering posts describe ads models that learn directly from a person's sequence of engagement and conversion events, replacing older hand-built summaries such as aggregated action counts over several windows; the event vocabulary is described as many orders of magnitude larger than a natural-language vocabulary `[E]`. These are ranking-model inputs, not measurement, but they show why the order, attributes and timing of events matter, not only their number.

**Worked example (invented numbers; arithmetic `[I]`).** Module 01 gives Meta's learning rule: an ad set usually leaves the learning phase after about 50 results in the week after the last significant edit. Suppose an ad set truly produces 60 purchases a week on your site, and your Pixel-only setup reaches Meta for 42 of them (70%). Meta sees 42 results, below 50, so on this reading the ad set would stay in "Learning limited" (module 01) even though 60 purchases happened. If a server route recovers 12 of the missing 18, Meta sees 54. Whether Meta's learning count uses exactly the events it receives is an inference from how results are defined (the number of times the ad set achieved its optimised outcome as Meta records it); the percentages are made up.

**Where you see it.** In Events Manager (the tool where you connect and monitor data sources): Data sources → your Pixel or dataset → Overview shows events received, matched and attributed. In Ads Manager the same events appear as results and conversion columns.

**Decision it drives.** Whether the work on signals is worth doing before anything else: if the optimisation event is not arriving reliably, no amount of audience or creative work fixes the prediction. It also drives the choice of the optimisation event (module 01, section 2.3): you can only optimise for an event that arrives.

**Common mistakes.** Treating the Pixel installation as "done" because some events show up; judging an ad set before checking that the counted events are complete; assuming a lost event can be recovered later (see 2.16 and section 5 on backfilling).

Sources: F1–F6; F4, F5; F7–F13; rulings C4 (T1); module 01.

### 2.2 The Meta Pixel

**What it is.** The Pixel is base code installed on a website. It tracks conversions three ways: standard events sent with `fbq('track')`, custom events sent with `fbq('trackCustom')`, and custom conversions, which are rules created in Events Manager (2.4) `[M]`. The base code must be on every page where conversions are tracked, and in the page head when the Conversions API Gateway is used `[M]`.

**How it works in the browser.** When a page loads, the base code runs in the visitor's browser. It sends Meta the HTTP headers (IP address, browser, page location, referrer), the Pixel ID, the Facebook cookie, button-click data and optional values such as conversion value or page type; form field values are captured only with advanced matching or conversion tracking `[M, help page updated 2023-07-14]`. By default the Pixel also sends button-click data and page metadata (Open Graph or Schema.org markup) to improve delivery, measurement and automated setup; to stop this, call `fbq('set','autoConfig','false','PIXEL_ID')` before the init call `[M]`. `fbq('track')` sends an event to all Pixels on the page; `fbq('trackSingle','PIXEL_ID',...)` sends it to one `[M]`. The older image-tag (IMG) version of the Pixel cannot fire more than once per page load, cannot track button clicks, has limits on long URLs and cannot load asynchronously `[M]`.

**Why the system behaves this way.** The browser is where the person actually is, so the Pixel sees the click, the page and the cookie directly, and it sends in real time by default `[M]`. That also explains its weakness: everything depends on the browser letting the code run, send and keep cookies. Meta itself lists ways browser events are lost: the user leaves early, ad blockers block them, and browsers change how messages are passed `[M]`.

**Setup route.** Events Manager → Connect data → Web → Connect → name the Pixel → Create pixel; enter the website URL so Meta can check for a partner integration; otherwise install the base code and set up events by hand, with the point-and-click event setup tool, or through a partner. Meta recommends adding the Conversions API when events are shared by the Pixel `[M]`.

**Automatic events.** A Help Centre note dated 2026-08-03 says AI identifies standard events such as purchases or leads on the website without code; the toggle is in Events Manager → Datasets → the dataset → Settings → Event setup; for new Pixels set up through Google Tag Manager, a screen after setup asks whether to enable them; detected events can be reviewed or switched off `[M]`. Automatic events are deduplicated against manually set events, Meta recommends keeping them on, and they count in the Pixel Overview tab as total events received `[M]`. Trade press quoting Meta reports that Automatic Events is enabled by default for Pixels added to a business portfolio on or after 3 August 2026 `[P]`; the Meta page read does not confirm this for all new Pixels (section 3 gives the practitioner quotation of 3 August 2026, section 5 the gap).

**Automatic page and product information.** A separate setting, "Automatically include more detailed page and product info", was announced on 2026-04-15. Meta's own announcement text was not available; what is known comes from trade press quoting Meta (section 3 and section 5). Meta's Pixel settings screen in Events Manager states that the toggle lets AI identify and send extra page details, reviews and pricing with Pixel data, and sits beside a second toggle, "Measure conversions on customer devices" `[M]` (seen on the screen; no public page found).

**Tools to check it.** Meta Ads Data Advisor (renamed from Meta Pixel Helper; page updated 2026-10-06) is a free Chrome and Edge extension that shows how many Pixel events fired on a page, checks Pixel and Conversions API installation, and flags missing `content_ids`, `value` and `currency` `[M]`.

**Decision it drives.** Which events to track and where to place them; whether to rely on the codeless tools.

**Common mistakes.** Installing the Pixel on some pages only; adding events both by hand and through a codeless tool without checking the result (section 4); sending a Purchase event without `value` and `currency`.

**The Signals Gateway Pixel, installed beside the Meta Pixel.**

**What it is.** The Signals Gateway Pixel is a second script for the same website. It is separate from the Meta Pixel and is the browser-side source for a [**Signals Gateway**](14-glossary.md#signals-gateway) instance (a gateway you run; section 2.19 explains the product). A native Meta Pixel itself can be installed in two ways: through Custom HTML tags, or through a Meta-provided Google Tag Manager (GTM) template `[M]`.

**Why two scripts.** The gateway script sends events to your own gateway instance, so the gateway can filter and route them before anything reaches Meta `[I]`. The two scripts must therefore describe the same events: the track commands of the Meta Pixel (`fbq`) and of the Signals Gateway Pixel (`cbq`) must match `[M]`.

**Where each value comes from.** The installation instructions are on the Setup guide tab of the Signals Gateway Pixel settings, which lists the Pixel ID, the Pixel host and the Pixel script URL `[M]`. The code goes at the bottom of the page header, just above the closing `</head>` tag, on every page `[M]`. In a Custom HTML setup you add it below the existing Meta Pixel code inside each tag that already has the Meta Pixel `[M]`.

**Steps for the GTM template route `[M]`.** Meta's page says the GTM steps reflect that product as it was when the page was published and may be out of date.

1. Add the Meta Signals Gateway Pixel template to your GTM workspace from the template gallery.
2. On the template's Permissions tab, set "Allowed URL match patterns" so that it matches the Signals Gateway Pixel script URL from the Setup guide.
3. Create the tags (section 2.10 shows how each Facebook Pixel tag gets a matching Signals Gateway Pixel tag).
4. Use GTM Preview mode to check that the pixel loads on the site before publishing.
5. Publish the container. Publishing is what starts data flowing from the Signals Gateway Pixel.

**Checking it: the Signals Gateway Pixel Helper `[M]`.** This is a separate Chrome extension from the Chrome Web Store, not Meta Ads Data Advisor. A blue icon with a badge means the page has Signals Gateway Pixels, and the badge counts them. A yellow caution sign means the event has one of the issues the page lists. Meta's advice: if the same event is sent with different custom data parameters, combine them into one pixel event.

**Decision it drives.** Whether you add a gateway script at all (only if you run a gateway) and whether you use Custom HTML or the GTM template.

**Common mistakes.** Putting the gateway script on some pages only; making the `fbq` and `cbq` calls differ in event name or parameters; forgetting to publish the GTM container after Preview looks correct.

**Installing the Pixel by hand for ads that show product media.** The setup route above says to install the base code and set up events by hand or with a partner. For ads that show products from a catalogue, Meta's pages add a checklist `[M]`:

1. Install the Meta Pixel and set up the required events and parameters. To add events and parameters during setup, choose manual installation in Events Manager; the options chosen produce a code snippet, which you paste into the pixel base code on each relevant page. If the Pixel is already on the site, check that the correct standard events and parameters exist; adding missing ones may need a developer to edit the existing code on each relevant page.
2. Connect the Pixel to a product catalogue. Ads then show catalogue products automatically to people who interacted with the business's website or app.
3. Make each product's **content ID** ([glossary](14-glossary.md#content-id)) equal the content ID in the Pixel events code on your site. Without that equality an event cannot be tied to a product.

App-based ads that show product media have their own list of required app SDK events `[M]`. Section 2.3 gives the catalogue match rate that shows whether step 3 worked.

**Landing page view optimisation.**

**What it is.** A [**landing page view**](14-glossary.md#landing-page-view) optimisation goal tells delivery to find people whose click leads to a loaded page, rather than to any click. Meta says delivery may prioritise higher-quality clicks for this goal `[M]`.

**When Meta recommends it `[M]`.**

| Situation | What Meta says |
|---|---|
| You want more traffic to specific pages of your website | Landing page view optimisation is recommended over link click optimisation |
| A conversion ad set gets too few conversions per week | Landing page view optimisation can be an effective alternative (Meta gives no number for "too few" in the pages read) |
| You have not yet set up lower-funnel events such as purchases with the Pixel | It also suits that case |
| The ad format leads to a Facebook Page or a video (Offers, Messenger) | Set the goal to maximise Page visits, not landing page views |

Eligible advertisers can receive landing page view recommendations through **opportunity score** (Meta's score of suggested improvements for an ad account) `[M]`.

**Why the system behaves this way.** A conversion goal needs enough conversion events to learn from (module 01); when events are scarce, a goal that fires much more often still gives delivery something to learn from `[I]`. The cost is that a loaded page is a weaker sign of interest than a purchase `[I]`.

**Common mistake.** Choosing landing page views for a destination that is not a web page, where Meta's own advice is the Page visits goal.

Sources: F14–F25; F26; F27, F28; F827, F828, F837–F850, F852, F853, F856–F866, F919, F982, F1007

### 2.3 Standard events and their parameters

**What it is.** A standard event is sent as `fbq('track', EventName, {optional object})`, for example `fbq('track','Purchase',{currency:'USD', value:30.00})`; it may fire on page load or on a visitor action such as a click `[M]`. Meta defines 17 standard events. Their parameters (the details inside the object) are optional unless the table says otherwise.

| Event | Fires when | Parameters worth knowing |
|---|---|---|
| Purchase | a purchase is made or checkout is completed (thank-you or confirmation page) | `currency` and `value` required; `contents` or `content_ids` required for Advantage+ catalogue ads; also `content_type`, `num_items` |
| AddToCart | a product is added to the cart | `contents` required for Advantage+ catalogue ads; `content_ids`, `content_type`, `currency`, `value` optional |
| InitiateCheckout | a person enters checkout before completing it | `content_ids`, `contents`, `currency`, `num_items` (items when checkout started), `value` optional |
| AddPaymentInfo | payment information is added in checkout | all optional |
| AddToWishlist | a product is added to a wishlist | all optional |
| ViewContent | a visit to a web page such as a product or landing page; it shows a URL was visited, not what the person saw or did | `contents` or `content_ids` required for Advantage+ catalogue ads |
| Search | a search is made | `search_string`, `content_ids`, `content_type`, `contents`, `currency`, `value` |
| Lead | a sign-up is completed | `currency`, `value` optional |
| CompleteRegistration | a registration form is completed | `currency`, `value`, `status` (true or false) optional |
| StartTrial, Subscribe | a free trial or a paid subscription starts | `currency`, `predicted_ltv`, `value` optional |
| Contact, CustomizeProduct, Donate, FindLocation, Schedule, SubmitApplication | the named action happens | no listed parameters |

`[M, standard-event reference last updated 2024-07-16; no newer Meta event list was read]`

The shared parameters, usable on standard and custom events `[M]`:

| Parameter | Type and meaning |
|---|---|
| `value` | number; the event's value to the business; required for Purchase and for any value-optimised event; for value optimisation Meta also accepts an estimated or scored value in place of a monetary amount `[M]` |
| `currency` | string; ISO 4217 three-letter code (USD, EUR) |
| `content_ids` | array of product IDs (SKUs, stock-keeping units) |
| `contents` | array of objects; `id` and `quantity` required, optionally `item_price`, `delivery_category` |
| `content_type` | `product` or `product_group`, matching whether the IDs are item IDs or group IDs; if omitted, Meta matches the event to every item with that ID regardless of type |
| `content_category`, `content_name` | descriptive labels |
| `num_items` | InitiateCheckout only |
| `search_string` | Search only |
| `predicted_ltv`, `status` | predicted lifetime value; registration status |
| `delivery_category` | in_store, curbside or home_delivery |

Custom properties (your own keys) can be added to events to define audiences; key values used for audiences must contain no spaces `[M]`. `net_revenue` (the margin value of a conversion) can be sent from the Pixel or the server side (see below); the server side also adds `order_id` and vertical parameters for travel, hotel, vehicle and real estate with fixed allowed values `[M]`.

**Why the system behaves this way.** A standard event has a fixed name and meaning, so Meta can treat "Purchase" the same way across advertisers and offer it as an optimisation event; a custom event means whatever you decide, so Meta cannot interpret it without help. (Whether Meta's models predict standard events better than custom ones is an AI-assistant claim only; see section 4.) `value` and `currency` exist so that Meta can optimise for how much a conversion is worth, not only how many there are (see [04-bidding-budget](04-bidding-budget.md)); `content_ids` and `contents` exist so that catalogue ads can connect an event to a product (see [07-catalog-commerce](07-catalog-commerce.md)).

**Where you see it.** Events Manager → Datasets or Pixel → Overview lists each event with its count; Test Events (2.11) shows each event's parameters as received; Meta Ads Data Advisor flags missing parameters.

**Decision it drives.** Which events you fire, and whether each carries the parameters the objective needs (value for value optimisation, contents for catalogue ads).

**Common mistakes.** Omitting `value` or `currency` on Purchase; sending `content_ids` without a matching `content_type`; reading ViewContent as proof the person saw a product.

**Profit value: `net_revenue` on the Pixel as well as on the API.**

**What it is.** `net_revenue` is the margin value of a conversion. Profit values for website conversions can be shared through the Pixel too: you add `net_revenue` as an extra parameter to the Purchase event you already send, either in real time or through Google Tag Manager `[M]`. Through the Conversions API you add the same field to the existing Purchase event next to `value` and `currency` `[M]`.

**Rules that are easy to miss `[M]`.**
- There is no separate currency field for `net_revenue`. The Purchase event's `currency` applies to both `value` and `net_revenue`, so both numbers must be in the same currency.
- The field takes a number, the profit value.
- Sending profit does not replace an existing Conversions API integration; the field is added to the event already sent.
- If changing the event payload is too much work, a per-product profit value can be set in the catalogue instead.
- To check, open Events Manager, choose View event parameters, and confirm `net_revenue` appears among the received parameters.
- Completing the integration and being ready for testing takes around one week.

**Worked example `[I]`.** A shop sells a jacket for USD 80.00 and, by its own accounting, keeps USD 22.50 after product and delivery costs. The browser call becomes `fbq('track','Purchase',{value:80.00,currency:'USD',net_revenue:22.50})`. If the server copy sent `net_revenue` of 22.50 but a `currency` of `EUR`, the profit would be read as 22.50 euros, which is the error the single-currency rule prevents. Meta's pages read give no formula for profit; what to subtract is your decision.

**Decision it drives.** Whether to optimise for profit rather than revenue (the bidding side is in [04-bidding-budget](04-bidding-budget.md)), and whether you can reach the weekly conversion volume in the next section.

**Common mistakes.** Putting `net_revenue` in a different currency from `value`; sending profit only from one side (browser or server) and not checking it in View event parameters; building a second integration instead of adding the field.

**Value optimisation: the conditions Meta states.** `value` is required for any value-optimised event. Meta's Help Centre pages add the conditions below `[M]`. [**Value optimisation**](14-glossary.md#value-optimisation) shows ads to people more likely to convert with higher value, rather than chasing the most conversions at the lowest cost.

| Topic | Rule |
|---|---|
| Where it is offered | "Maximise value of conversions" can also optimise app promotion campaigns for purchase values. For app promotion it is the only value option offered; the other value optimisations are limited to web campaigns under the Sales objective |
| Setup in Ads Manager | Choose Sales as the campaign objective |
| Signals needed | Send value signals to Meta before using it. One page says conversion values can be sent through the Pixel, the Conversions API, or both; another says the Conversions API is required, together with the Pixel (the pages disagree; see section 5) |
| Purchase events | The `currency` and `value` parameters must be on the purchase events, and specific events and parameters must be set up for Advantage+ catalogue ads |
| Conversion value selector | Appears only when two values are sent on one event, or for predicted lifetime value optimisation |
| Predicted lifetime value ([**pLTV**](14-glossary.md#predicted-lifetime-value-pltv)) | The figure is sent up to 7 days after the conversion event; the optimisation needs a validated pLTV model with at least five unique values |
| Budget | Cover at least 50 conversions per week; 100 or more for pLTV and for profit value |
| Custom events | A custom event must be reviewed in Events Manager before you can optimise for it; creating a new custom event and campaign does not affect campaigns optimised for purchase events |

**Worked example (Meta's own numbers).** With a USD 200 budget, optimising for purchases gave 4 purchases and USD 250 revenue, a return on ad spend (ROAS, revenue divided by spend) of 250 ÷ 200 = 1.25. Maximising value gave 3 purchases and USD 500 revenue, a ROAS of 500 ÷ 200 = 2.5 `[M]`. Dividing the spend by purchases shows the cost: 200 ÷ 4 = USD 50 per purchase against 200 ÷ 3 = about USD 66.67 `[I]`. This is why Meta warns that value optimisation can have a higher cost per result and can produce fewer total conversions, especially during learning `[M]`: the system accepts fewer, dearer purchases to reach bigger ones.

**Decision it drives.** Whether your event volume (at least 50 a week, 100 for pLTV and profit) supports value optimisation; if it does not, the stated budget rule means either raising the budget to cover that volume or choosing a goal that fires more often, such as landing page views (section 2.2) `[I]`.

**Common mistakes.** Judging a value-optimised campaign by cost per purchase (it should be judged by value per spend); sending `value` without `currency`; expecting a conversion value selector when only one value is sent.

**Tying events to products: content IDs and the catalogue match rate.** `content_ids` and `contents` connect an event to a product. Meta's pages add a way to measure whether they do. The [**catalogue match rate**](14-glossary.md#match-rate) is shown in Commerce Manager `[M]`. Its denominator is the total number of content IDs in all events Meta receives from the website or app `[M]`. A high rate means most product events match catalogue products, so ads can show the most relevant products; a low rate means events cannot be matched, which may point to a Pixel, app SDK or catalogue setup issue `[M]`.

**Worked example `[I]`.** In one week your site sends events carrying 1,000 content IDs, and 920 match items in the catalogue: the match rate is 920 ÷ 1,000 = 92%. A drop to 600 matches would give 60% and point first to IDs in the Pixel that differ from catalogue IDs.

Keep all products in a single catalogue, because splitting them splits the match rate `[M]`. Meta may block events or parameters that appear to violate its terms (section 2.5 explains what you see) `[M]`.

**Adding products by hand `[M]`.** In Commerce Manager, select your catalogue, open the Catalogue tab, go to Products, click + Add at the top right and choose Manual entry. To copy a product, open its menu and choose Duplicate item, then edit what differs. Manual adding is not available for travel, automotive, property or local product catalogues. For automotive ads, Meta's advice is to optimise for automotive detail pages and the cost per action your Pixel tracks.

**Custom parameters and hashing.** Meta's help page on parameters adds two points to the lists above. If no standard parameter fits the detail you want to record, you can create a custom parameter and give it any name `[M]`. And some parameters must be hashed (turned into a fixed scrambled string, so the raw value is never sent) before they leave your system, to protect people's privacy `[M]`. Section 2.8 lists which ones.

**Running a first test of value optimisation.**

**What it is.** Value optimisation tells the system to look for people likely to bring the most purchase value, not the most purchases. How to send `value` is covered above; Meta's page "About maximising the value of conversions" adds rules for running the first test `[M]`.

- **Prediction input.** If you use predicted lifetime value (pLTV, an estimate of how much a customer will spend over time), every pLTV value in the model must be zero or higher. Negative values are not allowed `[M]`.
- **Set-up time.** Finishing the pLTV integration and training the model takes about two weeks `[M]`.
- **Test length and volume.** Run the first test for at least three weeks, aiming for 50 or more conversions a week, or 100 or more for pLTV `[M]`. Meta's reason: peak performance is typically reached after about two weeks, so a shorter test measures the learning period, not the result `[M]`. The learning phase (the period when delivery is still being tuned) usually lasts at least one week for value optimisation, so do not judge results early `[M]`.
- **A different rule: lift tests.** The three-week rule is for value optimisation. It is not a rule for conversion lift tests (experiments that compare exposed and unexposed groups); one agency suggests 2–4 weeks for those, which is the agency's view `[P]`.
- **New accounts.** Meta limits some features until an advertiser meets requirements, so a new business portfolio or ad account may lack some features. Check Business Support Home `[M]`.

**Worked example `[I]`.** A shop earns 30 purchases a week. At 50 or more conversions a week as the aim, it is below the target, so it may need to optimise for a higher-volume event first or accept a slower test. A shop with 120 purchases a week meets the 50 target but not the 100 target for pLTV.

**Common mistake.** Judging the result after one week, inside the learning phase.

Sources: F29–F46, F15–F17, F47–F53; F54–F62; F817, F823, F824, F851, F852, F867, F877–F881, F883–F889, F895–F910, F920, F1000, F1008, F1010, F1202–F1209

### 2.4 Custom events and custom conversions

**Custom events** are events with names you choose, sent with `fbq('trackCustom')`, with names up to 50 characters `[M]`.

**Custom conversions (web) – what they are.** A custom conversion is a rule on standard events, custom events or all URL traffic that measures a more specific action. It can be a performance goal, can define audiences and can be shared with partners `[M]`. It is created in Events Manager → Custom conversions → Create custom conversion, from a URL or partial URL unique to the page (for example `/thank-you`) `[M]`.

**Why the system behaves this way.** A custom conversion lets you promote a distinction the Pixel does not make by itself, without new code: the Pixel already reports page views, and the rule says which page views count `[M]`. The rule operators are "contains", "doesn't contain" and "equals"; "equals" needs the full URL including `https://www.`, so UTM parameters, http versus https or a trailing slash can stop it counting, while "contains" with the shortest distinctive part of the URL is more robust `[M]`. With "All URL traffic" the event is based on PageView, so the target page must carry the base code with PageView; Meta chooses a standard event category that you should keep if it fits; a conversion value can be added only if events lack one, as a whole number; and the status must show Active after the page is visited before it can be a performance goal `[M]`.

**Limits and rules `[M]`.**

| Rule | Value |
|---|---|
| Custom conversions per ad account | 100 (delete one to add one) |
| Archive | automatic if inactive or with no events for two years; re-create with the same rules to reinstate |
| Dynamic product ads | cannot optimise them, but can be used to set up and measure Advantage+ catalogue ads |
| App events | not available (offline custom conversions have a separate article) |
| Ads Insights | product ID breakdowns and unique action counts not supported |
| Deleting | change the optimisation of ad sets that use it first; they keep delivering but may perform worse |
| Access | portfolio members can see and manage conversions made on portfolio ad accounts; people with access only to the ad account see only that account's |
| Sharing | needs full control of the portfolio, and the receiving party needs access to the dataset the conversion uses; one made on a personal ad account outside a portfolio cannot be shared |

**Restricted custom conversions.** Since 2025-09-02 Meta blocks custom conversions that suggest information it does not permit (examples: health conditions such as arthritis or diabetes; financial status such as credit score or high income). Flagged ones cannot be used in new campaigns; for active campaigns you duplicate and choose an unflagged one, because the choice cannot change once published; the API field `is_unavailable` is true for flagged items; review can be requested in Ads Manager or Events Manager `[M]`. From 2025-10-08 (API v24.0; applied to all versions from 2026-01-06) flagged custom conversions cannot be updated, and campaigns and ad sets that use flagged custom conversions or flagged audiences cannot be created or updated `[M]`. Section 2.15 covers the wider rule on sensitive data.

**Decision it drives.** Whether to measure a distinct page or action with a rule instead of new code, and which URL operator to use.

**Common mistakes.** Using "URL equals" with a URL that carries tracking parameters; using the same custom conversion for two different goals; deleting one still used by an active ad set.

Sources: F15, F47–F50, F63–F79; F80.

### 2.5 Datasets

**What it is.** A dataset is the container for signal sources. It can gather Pixel events, App Events API events, legacy Offline Conversions API events and Messaging Events API events `[M]`. Server events sent through the Conversions API are linked to a dataset ID and processed like Pixel events, Facebook SDK events, mobile measurement partner events, offline event sets and CSV uploads, so they can be used for measurement, reporting and optimisation in a similar way `[M]`.

**Why it exists, and how it relates to the Pixel.** Different sources (browser, app, shop, CRM) describe the same business; a shared container lets them be used together. For website events the Pixel ID is used as the dataset ID in the API endpoint `[M]`. Web server events are posted to `/{PIXEL_ID}/events` using the same Pixel ID as the browser Pixel, while app and offline events post to `/{DATASET_ID}/events` `[M]`; and the Help Centre lists datasets and offline event sets as separate assets, while developer pages say a dataset can show the legacy Offline Conversions API as a source `[M]`.
**Setup and access `[M]`.**
- Creating a dataset: routes include an existing mobile app, connecting offline events, creating a messaging event set, or attaching an existing Pixel through the mobile-app route ("Create from a pixel ID"). Creating a dataset should not change campaign optimisation or Ads Manager reporting; relinking an app to another dataset ID changes app event totals and app ad performance.
- A mobile app must be linked to a dataset before its app events go to the Conversions API, and one app can be linked to one dataset.
- Data sources inside a business portfolio (Business Suite Settings → Data sources) are catalogues; datasets and pixels; offline event sets; custom conversions; shared audiences; business creative folders. Adding or removing needs full control of the portfolio.
- Adding people: they must already be in the portfolio (Settings → portfolio → Data sources → Datasets → dataset → Add people). Adding an ad account: it must already be in the portfolio. Assigning a partner: the partner needs its own portfolio; enter its portfolio ID under Assign partners.
- Sharing a dataset, Pixel, app or offline set with another business requires declaring the relationship type and reaffirming the Meta Business Tools Terms; the receiving business must accept.

**Where you see it.** As seen in Events Manager on 30 November 2026, the left menu holds Connect data, Overview, Datasets, Custom conversions and Integrations; on an ad account with no dataset the Datasets entry was disabled. The dataset's own tabs could not be observed.

**Decision it drives.** Where each source is connected and who may see or use it; whether a new dataset is needed for CRM events (2.14).

**Common mistakes.** Relinking an app to a different dataset ID without expecting the totals to change; sharing a custom conversion without giving access to the dataset behind it.

**How the dataset ID relates to Pixel and app IDs.** The Pixel ID is used as the dataset ID in the endpoint for web events. Meta's Help Centre states the full rule, for people who have the new dataset experience `[M]`:

| Situation | What happens to the ID |
|---|---|
| An existing Pixel is linked to the dataset | The dataset ID stays the same as the Pixel ID |
| No existing Pixel is linked | A new dataset ID is issued |
| A dataset is set up for an app | The app ID stays the same and is linked to the dataset ID; app events can connect only after the mobile app ID is linked |

One dataset ID can replace the separate IDs for each integration, covering website, app, offline and messaging data, and it can be used wherever a Pixel ID is used, for example in Pixel setup or in the Conversions API `[M]`. With a dataset and a linked app, the Conversions API alone can connect website, app, offline and messaging data, so you manage one API integration with Meta instead of several `[M]`. Website, app, offline and messaging events are being merged into one view in Events Manager `[M]`.

**Why it matters.** The same ID in browser code, server code and the Events Manager dataset is what lets Meta put the copies of one action in one place (section 2.10) `[I]`. **Common mistake.** Treating the "new dataset ID" case as a new Pixel: when a Pixel is linked, nothing about the ID changes.

**Blocked and deactivated parameters.**

**What it is `[M]`.** Meta may block events or parameters that appear to violate its terms and policies. Blocked parameters appear as deactivated in Events Manager. Sensitive user data must not be shared with Meta when you set up events.

**How to recover `[M]`.**
1. Find the deactivated parameter in Events Manager.
2. Fix the cause. If the parameters held customer information, remove any that is unhashed; parameters with names or email addresses must be hashed before they are sent.
3. Click the event in Events Manager; that reactivates it after the fix.

**Decision it drives.** Check Events Manager for deactivated parameters whenever a value or product parameter seems to have stopped arriving. The wider rule on sensitive data is in 2.15 and in [13-policy-privacy](13-policy-privacy.md).

**Reading dataset statistics and creating event rules through Meta's Ads AI connector.** Meta's developer documentation has a section "Ads AI connectors" (an Ads MCP server) whose signal tools can be called by an AI assistant. Two are described `[M]`:
- `ads_get_dataset_stats` reports event volume for a dataset over a window of up to 28 days, optionally broken down by device or event source.
- A pixel event rule created with `ads_pixel_event_create` starts inactive and must be activated separately. The page read does not define "pixel event rule"; the starts-inactive behaviour is what matters for safety, since nothing changes in delivery until someone activates it.

Sources: F81–F91; F92–F96; F97; F82, F98; F910, F914, F920–F933, F983, F984, F993, F1011, F1082

### 2.6 The Conversions API: what it is, why it exists, and the four setup options

**What it is.** The Conversions API connects marketing data (website, app, business messaging and offline conversions) from the advertiser's server, website platform, app or CRM to Meta's systems that optimise targeting, lower cost per result and measure outcomes `[M]`. One integration can send several event types, instead of one connection per source `[M]`. It supports website, physical-shop, email, business chat, phone, mobile app and offline events `[M]`. For new setups it replaces the App Events API and the Offline Conversions API; existing users may keep using those unless they need to create datasets (see 2.14 for the offline status); Meta recommends the Conversions API and no longer recommends the App Events API for new integrations `[M]`.

**Why it exists.** The Pixel lives in the browser (2.2). The Conversions API sends from a server to Meta's server, so it does not depend on the visitor's browser. Meta names three benefits: wider data (CRM data, lower-funnel events such as qualified leads, multi-site paths); data control in server-only setups (for example adding product margin or a customer value score before sending); and reliability, since it is less exposed to browser crashes and connectivity problems `[M]`. In a redundant setup it can recover events the Pixel misses because of network or page-loading problems, and send events that happen offline or later `[M]`. (Why events were lost in the first place is the signal-loss story in 2.16; the creator and practitioner histories of when the problem started are unsourced.)

**Three ways to combine the Pixel and the API `[M]`.**

| Setup | What is sent | Meta's view |
|---|---|---|
| Redundant | all events through both the Pixel and the API | recommended |
| Split | different event types through each channel | "not as optimal" |
| Server-only | only the API | implement redundant or split first |

An existing Pixel user should build the API as an extension of the Pixel setup and apply the same consent logic to both `[M]`. A business that does not send the same event through both channels needs no deduplication for that event `[M]`. Running both means the same action arrives twice: that is why 2.10 exists.

**The four setup options, as Meta's comparison page lists them.** The one-click option was announced on 2026-04-15 (trade press quoting Meta) and is not on every older page `[P]`. Meta's own Events Manager screen on 30 November 2026 offered partner choices (Google Tag Manager, Shopify, WooCommerce), a "See other ways to set up" link and a "Set up for me" button `(UI)`.

| Option | What it is | Who it suits and what it needs |
|---|---|---|
| 1. One-click (Meta-enabled) | for website events only, set up from Events Manager when a Pixel exists; no code, configuration or setup fees; events are sent alongside the Pixel with automatic deduplication `[M]` | an advertiser with a Pixel and no server integration; a Meta spokesperson said advertisers with a custom or partner integration are not affected, and that Meta hosts and maintains the server side `[P]` |
| 2. Partner integration | the partner sets up the Pixel and the API without code edits; partner types include website platforms (WordPress, Shopify), commerce platforms (WooCommerce, BigCommerce, Ecwid, OpenCart, PrestaShop, Magento/Adobe Commerce, SHOPLINE), tag managers, customer data platforms and system integrators `[M]` | setup depends on the partner; partner-sent events carry a `partner_agent` string naming the platform `[M]` |
| 3. Conversions API Gateway (and its sibling Signals Gateway) | a self-serve, codeless option in Events Manager that sends web events from the advertiser's own server to Meta, with automatic deduplication `[M]` | Meta says it fits an advertiser who already has the Pixel, is not yet sending web events via the API, spends more than USD 300 a month on web-event-optimised campaigns and has no e-commerce partner; if the advertiser already works with a partner that supports the API, Meta recommends that partner `[M]` |
| 4. Direct integration | the advertiser's developers send events to Meta's endpoint (POST to `graph.facebook.com/{API_VERSION}/{PIXEL_ID}/events` for web) `[M]` | most control, most work; Business SDKs (PHP, Node.js, Java, Python, Ruby) and the Payload Helper are provided `[M]` |

Meta's page that says which advertisers are offered the one-click option was not available (section 5). Meta also says that an advertiser with a Pixel who only needs to send website events should switch on the one-click API in Events Manager rather than host a gateway, because no hosting or maintenance is needed `[M]`.

**What the Gateway products are.** The Conversions API Gateway is a Meta product that runs in the advertiser's own cloud account. The Signals Gateway is a Meta product that can be self-hosted in the advertiser's cloud or run through a partner-hosted option, where the sources list one. Both share a server application that receives events, transforms them and sends them to a destination, plus a web admin interface `[M]`.

| | Conversions API Gateway | Signals Gateway |
|---|---|---|
| Sources and destinations | one source type (the Pixel) and one destination (the Conversions API) | several sources and several destinations; the Conversions API plugin must be enabled to send to Meta |
| Pixels | connects to Meta Pixels | Meta Pixels connect only to Gateway pipelines, not to Signals Gateway pipelines |
| Hosting | AWS EKS, AWS ECS Express or Google Cloud, in the business's own account (an older page says AWS or Google Cloud) | partner-hosted (Stape, Madgicx, DataHash, Birch), self-hosted (AWS ECS Express, GCP GKE, GCP Cloud Run) or a cloud template |
| Deduplication | the Gateway creates the `event_id` key automatically and the Pixel tag fires to both Meta and the Gateway | pipeline-dependent |
| Defined as a product | public release 2021-09-23 | changelog v2.0.0 of 2025-01-15 defines it as a product in the advertiser's own cloud instance |

`[M]` for the table. Cost: Meta charges nothing; the business pays cloud costs, which one Help Centre page puts at from about USD 30 a month, varying by region and traffic, while the developer page states no figure but says the cost is lower than a manual integration and that it runs on AWS EKS, AWS ECS Express or GCP in a cloud account the business owns `[M]`. Setup time: Meta's pages say "from weeks to hours or minutes", "under 30 minutes" and, in a video, "usually under an hour", and one page says the AWS stack takes about 30 to 40 minutes; after the first login server and browser counts can show 0 for 5 minutes to 2 hours `[M]` `[E]`. Meta's AI assistant said "Signals Gateway" is not a standard Meta product name; that is wrong, since Meta's own Gateway pages define it `[A]`.

**How the Gateway's checks work `[M]`.** The admin interface at `/hub/capig` shows connected Pixels, event volume from the Pixel and from the Gateway, the API success rate and update notifications. A healthy Gateway shows Total Received (from the Pixel) equal to Total sent (to the API), both matching Events Manager; in Events Manager the green line (server events) should follow the blue line (browser events) with a very small or zero gap. Gateway counts may differ from Ads Manager because they include organic and ad-driven events together. A "not receiving events" check starts with the Blocked Websites list and the base code being in the page head. The "Enhance events" option (off by default) lets the Gateway set a browser cookie with fuller user data; "Include Facebook Login data" (Gateway v1.6.0 or later) is also off by default.

**Prerequisites for the API in general `[M]`.** A Pixel ID (use the same one for browser and server events), Meta Business Suite and an access token. Route 1 (recommended): Events Manager → Pixel → Settings → Conversions API → Generate access token. This also creates a Conversions API app and system user, with no App Review needed. Route 2: with your own app and system user, assign the Pixel to the system user in Business Settings and generate a token. Tokens generated in Events Manager work with all available Graph API versions (Meta's programming interface, since v12.0). Firewalled outbound traffic needs Meta's changing crawler IP list. Meta's guided setup: Datasets → dataset → Add events → Add new integration → Conversions API → Set up → Set up manually, and at least one customer information parameter is required.

**Benefit claims.** Meta's figures: a video of 2026-02-04 says Pixel plus API users see on average 13% lower cost per conversion; trade press reports Meta's figure of 17.8% lower cost per result for one-click users against non-users; the Events Manager connect panel shows "25% lower cost per offsite conversion" with no conditions `(UI)`. These compare different groups, none comes with a method, no independent measurement was found, and they must not be averaged `[E]` `[P]` `(UI)`.

**Where you see it.** Events Manager → Integrations → Partner gallery lists each partner with the data types it sends (Web events, App events, Offline events, CRM events); the dataset Overview shows the Connection Method for each event `[M]` `(UI)`.

**Decision it drives.** Which option you pick: an e-commerce partner if you have one; one-click if you only need web events and have no server integration; a Gateway if you need a server route without developers and are willing to host it; a direct integration if you need to send custom data such as margin or CRM stages.

**Common mistakes.** Running two server routes and the Pixel with no shared event ID (2.10); assuming "one-click" removes the need to check deduplication; treating hosting cost as zero for the Gateway.

Sources: F1, F2, F81, F99–F104, F3, F105–F114, F6, F115–F125; F92, F126–F139; F140–F178, F26, F179; F180–F182; F183–F187; F188–F191; changelog (dated list in T02-A cluster 3).

### 2.7 What a server event contains

**What it is.** A request to the API carries a `data` array of server events and, optionally, a `test_event_code` (2.11). Each server event has the fields below `[M]`.

| Field | Required? | Meaning and rules |
|---|---|---|
| `event_name` | yes | a standard or custom event name; for deduplication it must equal the browser event name |
| `event_time` | yes | Unix timestamp in seconds (GMT) for when the event actually happened; may be earlier than send time, to allow batching; up to 7 days before send time, and if any event_time in a request is older than that, Meta returns an error for the whole request |
| `user_data` | yes | customer information (hashed where listed); at least one parameter in the correct format |
| `action_source` | yes | where it happened (see Key terms); `system_generated` for automatic conversions such as an auto-pay renewal; `business_messaging` for ads that click to Messenger, Instagram or WhatsApp; `physical_store` for all offline and store events |
| `event_source_url` | required for website events sent via the API | the browser URL where the event happened; should match the verified domain |
| `event_id` | optional but recommended; required for app events | a unique string; must equal the browser `eventID` for deduplication |
| `custom_data` | optional | additional business data (value, currency, contents and so on) |
| `data_processing_options` | optional | `LDU` flag (2.15) |
| `referrer_url` | optional | the HTTP referrer seen by the page |
| `original_event_data` | optional | links a delayed event to a past acquisition event; Meta highly recommends it when there is a delay |
| `customer_segmentation` | optional | enumerated values such as new_customer_to_business or existing_customer_to_business |
| `app_data` | required for app events | includes `extinfo` (16 positional values) and `advertiser_tracking_enabled` (iOS 14.5+ tracking permission, 0 or 1) |

Website events through the API need `client_user_agent`, `action_source` and `event_source_url`; non-web events need only `action_source`. Best practice: send `event_id` and `external_id` with all events `[M]`. For Purchase, `currency` and `value` are required; `order_id` goes in `custom_data` and is limited to select Meta partners; `net_revenue` and `predicted_ltv` use the same names on web, app and offline `[M]`. Naming differs by channel: app names carry an `fb_` prefix (`fb_currency`, `fb_order_id`) and `value` is `_valueToSum` in the app SDK `[M]`.

**Why the system behaves this way.** The server cannot see the browser, so it must say everything the browser would have said: what happened, when, where, and about whom. `action_source` tells Meta which objective an event is meant for; `event_time` tells Meta when the person acted, which can differ from when the server sends it; `event_source_url` and `client_user_agent` stand in for the page context.

**Batches, retries and errors `[M]`.** A request can hold up to 1,000 events. If the same `event_id` and `event_name` arrive more than once only the first is kept, so a retried batch is safe. If one event in a batch is invalid the request returns an error, but valid events with an `event_id` are still stored; fix the invalid events and resend. Meta's CRM developer guide says instead that a batch with an error is discarded; this appears to belong to a different endpoint, so test before relying on either (section 5). A valid payload returns a 2xx response; an invalid one returns 4xx with little detail. Retry on non-client errors such as timeouts; Meta recommends a 1,500 ms timeout and says most requests answer within 600 ms. API calls count as Marketing API calls and are excluded from Graph API rate limits; the only stated cap is the 1,000 events per request. Payload Helper and the Business SDK give better error messages.

**Business SDK and Parameter Builder `[M]`.** The Business SDK can fill empty fields it can derive from the request (`fbc`, `fbp`, `client_ip_address`, `event_source_url`, `referrer_url`) and never overwrites a value you set; each setting (a switch) defaults to on, and the per-language notes differ on IP handling (check the SDK before relying on it). Meta's Parameter Builder is a helper library for building these values. The open-source Parameter Builder Library (client-side JavaScript; server-side PHP, Java, Python, Node.js, Ruby) builds `fbc`, `fbp`, IP, referrer and event URL, and normalises and hashes email and phone; Meta says it may improve EMQ. Hash only once, client-side or server-side. The server-side library cannot write cookies, so the advertiser saves the cookie list it returns, ideally on landing-page load, without changing the values.

**Action sources for apps and platforms.** App events through the API need the app linked to a dataset, `action_source = app`, `event_id`, `advertiser_tracking_enabled` and `app_data.extinfo`; `application_tracking_enabled` is optional. Platforms sending on behalf of advertisers need user notice and consent under the Business Tools Terms and an app that passes App Review with Advanced Access to the Marketing API Access Tier (`ads_management`, `pages_read_engagement`, `ads_read`) `[M]`.

**Where you see it.** Test Events (2.11) displays each server event as received; the dataset Overview shows counts; developer tools show the response code.

**Decision it drives.** Which fields you populate, how long events are held before sending (2.9), and whether you build the payload yourself or use Parameter Builder or a partner.

**Common mistakes.** Sending an `event_time` older than 7 days; omitting `event_source_url` on website events; hashing `fbp`, `fbc` or the IP address; changing the case of `fbc`.

**AppendAttribution events.**

**What it is.** [**AppendAttribution**](14-glossary.md#appendattribution) is a Conversions API event whose `event_name` must be exactly `AppendAttribution`; the value must not be changed `[M]`. The advertiser's own attribution pipeline sends it after an original event such as a Purchase or an Install, as a passback event (a message passed back to Meta) `[M]`. The pages read describe the fields and timing, not Meta's use of the result beyond saying every `action_source` value enables ad measurement and custom audience creation `[M]`; what Meta does with it beyond that is not stated.

**Fields `[M]`.** The server-event table above still applies; AppendAttribution adds the following.

| Field | Rule |
|---|---|
| `event_name` | Required; exactly `AppendAttribution` on web, and identifies the event as a passback event for apps |
| `event_time` | Required integer in seconds: when the passback event was generated by the advertiser's attribution pipeline (web) or when the passback event was generated, not the Purchase or Install time (app) |
| `action_source` | Required on web: `email`, `website`, `app`, `phone_call`, `chat`, `physical_store`, `system_generated`, `business_messaging` or `other` |
| `event_source_url` | Required for web; the browser URL where the event happened; should match the verified domain; available only when the server library call is `processRequestFromContext` |
| `event_id` | Optional but highly recommended; should uniquely identify the AppendAttribution event, not the original Purchase or Install |
| `original_event_data.event_time` | Can be up to 7 days before the event is sent to Meta; should be after the attributed click time (`touchpoint_ts`) |
| `original_event_data.order_id` | Optional; the transaction order ID as a string |
| `user_data.fbc` | Required if available; from the `_fbc` cookie under your domain |
| `user_data.client_user_agent` | Required; the browser user agent for the conversion event |
| `user_data.client_ip_address` | Valid IPv4 or IPv6, never hashed; added automatically for browser events, configured manually for server events |
| `user_data.em` | Optional; trim spaces, lowercase, then hash (hashing is required) |
| `user_data.external_id` | Optional but recommended; one or more advertiser IDs per event |
| `custom_data.currency` | Required when applicable; a three-letter ISO 4217 code such as USD (the page says "three-digit" but gives USD as the example) |
| `app_data.campaign_ids` | An encrypted string appended to the outbound URL or deep link; required on iOS and on Android if available |
| `app_data.extinfo` | Missing values are filled with an empty string as a placeholder |

**Timing and counting `[M]`.** AppendAttribution events must reach Meta less than 48 hours after the original event. If matching browser or app and server events arrive within 48 hours of each other, only the first is counted. The original event name must match the browser or app event name for the same customer action so the two can be deduplicated. For app events the Pixel must be correctly associated with the app first, to prevent API errors. If any `original_event_data.event_time` is more than 7 days old, Meta returns an error for the whole request and processes no events.

**What `action_source` now decides `[M]`.** All values enable ad measurement and custom audience creation. Every value except `physical_store` also enables ad optimisation. `physical_store` is required for all offline and store events; this adds the consequence for AppendAttribution events.

**Worked example `[I]`.** A purchase happens at 10:00 on Monday. The advertiser's attribution pipeline sends an AppendAttribution event at 16:00 on Monday, six hours later, inside the 48-hour limit. Its `original_event_data.event_time` is Monday 10:00, which is after the click at 09:40 (`touchpoint_ts`), as required, and 6 hours before sending, inside 7 days. Had the pipeline waited until Thursday, the event would be more than 48 hours after the purchase and outside the stated limit.

**Decision it drives.** Whether you run your own attribution and want to pass its result to Meta.

**Common mistakes.** Reusing the original Purchase's `event_id`; changing the `event_name`; sending the event more than 48 hours late; hashing `client_ip_address`; leaving `extinfo` slots out instead of filling them with empty strings.

**AppendAttribution: the fields.**

**More fields `[M]`.** AppendAttribution also carries attribution information (which ad click deserves credit) for a conversion that Meta already received, such as a Purchase or an app install. The timing rules above (less than 48 hours after the original event; `event_name` exactly `AppendAttribution`) apply. Meta's reference page adds the field rules below.

| Field | Required? | What it holds |
|---|---|---|
| `attribution_data.ad_id` | required | the ad click context ID you received from Meta `[M]` |
| `attribution_data.attribution_share` | required | the fraction of credit given to that click, from 0 to 1; 0 means no credit `[M]` |
| `user_data.ph` | optional | phone number: strip symbols, letters and leading zeros, include the country code, then hash `[M]` |
| `app_data.advertiser_tracking_enabled` | required on iOS 14.5 and later | 1 if the person allowed tracking through the App Tracking Transparency prompt (ATT), 0 if not `[M]` |
| `app_data.application_tracking_enabled` | required | the app-level ad tracking choice: 0 disabled, 1 enabled `[M]` |
| `app_data.extinfo` | optional | if used, every value is required, in the indexed order Meta lists `[M]` |

**Worked example `[I]`.** A customer buys after clicking ad A and ad B. You decide ad A earns 0.6 and ad B earns 0.4. You send two AppendAttribution events, one per click, with `attribution_share` 0.6 and 0.4. The shares add to 1, so the purchase is credited once in total. The pages do not say the shares must add to 1; that is an inference.

**Common mistakes.** Using `attribution_share` above 1 or below 0; leaving out the tracking flags for iOS app events; sending the events later than 48 hours.

Sources: F192–F215, F89, F125; F216–F233, F54–F62, F234–F240, F92, F241–F245, F94, F246–F265, F136, F266–F270; F873–F876, F943–F956, F962–F965, F994–F999, F1038, F1039, F1132–F1137

### 2.8 Telling Meta who the event is about: customer information, hashing, fbp, fbc

**What it is.** The `user_data` object holds customer information parameters. Meta's rules for them follow.

**Why Meta needs them.** An event only helps if Meta can attach it to an account. The parameters are the keys for that match. Meta uses the Help Centre's priority tiers, which say which parameters matter most (see 2.11 for the score that results).

**Hashing `[M]`.** Meta does not accept unhashed contact information (names, email, phone), except where a field is listed as "do not hash". The Meta Business SDK hashes automatically. The Pixel hashes email automatically in `fbq('init')`. Web names and normalisation rules:

| Parameter | Name | Normalise, then SHA-256 |
|---|---|---|
| Email | `em` | trim spaces, lowercase |
| Phone | `ph` | remove symbols, letters and leading zeros; always include the country code |
| First, last name | `fn`, `ln` | lowercase, no punctuation; special characters in UTF-8 |
| Gender | `ge` | lowercase `f` or `m` |
| Date of birth | `db` | `YYYYMMDD`, year between 1900 and the current year |
| City | `ct` | lowercase, no punctuation, special characters or spaces |
| State | `st` | lowercase; two-letter ANSI code for the US |
| Zip | `zp` | lowercase, no spaces or dash; US first five digits; UK area-district-sector form |
| Country | `country` | lowercase ISO 3166-1 alpha-2 code, always sent |
| External ID | `external_id` | hashing recommended |

Offline events use different names (`email`, `phone`, `gen`, `zip`) `[M]`. Not hashed: `client_ip_address`, `client_user_agent`, `fbc`, `fbp`, `subscription_id`, `fb_login_id`, `lead_id`, `page_id`, `page_scoped_user_id`, `ctwa_clid`, `ig_account_id`, `ig_sid`; app events add `anon_id` and `madid`, though one page lists `madid` without a hashing note `[M]`.

**Worked example: hashing an email and a phone number.** Normalisation changes the input before hashing, and a different input gives a different hash. Meta's own example: `John_Smith@gmail.com` becomes `john_smith@gmail.com`, which is then hashed `[M]`. Computing SHA-256 of that string gives `62a14e44f765419d10fea99367361a727c12365e2520f32218d505ed9aa0f62f` `[I]`. Had the capital letters been left in, the result would be a completely different string and Meta could not match it to the same person's other data `[I]`. For phone, Meta's example turns US `(650)555-1212` into `16505551212`, whose SHA-256 is `e323ec626319ca94ee8bff2e4c87cf613be6ea19919ed1364124e16807ab3176` `[I]`. The country code matters because matching is global.

**Rules about combinations and addresses `[M]`.** At least one `user_data` parameter must be in the correct format. A customer-information set is invalid if it is only a subset of city, country, state, zip, gender and user agent, or only date of birth plus user agent, or first name plus gender, or last name plus gender (Graph API v13.0 baseline, still on the best-practice page). `client_ip_address` must be the real Internet Protocol version 4 (IPv4) or version 6 (IPv6) address of the browser (IPv6 preferred), unhashed, with no spaces; browser events add it automatically, server events must set it. `client_user_agent` is unhashed and required for website events through the API; Meta says sending IP and user agent on all events may help.

**`external_id`.** Any advertiser ID (loyalty number, user ID, external cookie ID), one or more per event, the same value across Pixel, API and offline. It expires periodically, so refresh it. Mechanism: the first event carries customer information plus `external_id`; Meta links `external_id` to a Facebook user; later events can send only `external_id`; a match made from Pixel data carries over to later API events. It is used in website, app and offline custom audiences and lookalikes built from them, but customer-file audiences cannot be built from `external_id` alone. If an event has `fbp` but no `external_id`, Meta uses `fbp` as the external ID; if both are sent, both are saved and `external_id` is favoured. Pixel `external_id` values can be checked in Meta Ads Data Advisor but do not appear in Test Events `[M]`.

**Cookies and click IDs `[M]`.**

- `fbp` (browser ID): from the `_fbp` cookie, a first-party cookie the Pixel saves automatically if none exists. Format `fb.{subdomainIndex}.{creationTime}.{randomnumber}` (values returned by the Parameter Builder end with an appendix, see below), for example `fb.1.1596403881668.1116446470`; not hashed.
- `fbc` (click ID): from the `_fbc` cookie when present; otherwise built from the `fbclid` query parameter. The `fbclid` is case-sensitive and must not be changed. Format `fb.{subdomainIndex}.{creationTime}.{fbclid}` (values returned by the Parameter Builder end with an appendix, see below). `subdomainIndex`: `com` = 0, `example.com` = 1, `www.example.com` = 2; a server building `fbc` with no cookie uses 1. `creationTime` is Unix milliseconds: when the `_fbc` cookie was saved, or when the `fbclid` was first seen.
- A server can set `_fbc` as an HTTP cookie with a 90-day expiry, only if no `_fbc` exists and the `fbclid` was read from the URL, or if the URL's `fbclid` differs from the cookie's value; alternatively store the formatted value in backend storage and keep the latest. `fbc` can be sent with an API event when no Pixel runs, provided the page URL has `fbclid`.
- Meta recommends always sending `fbc` and `fbp` when available, refreshing them regularly because values change across browser sessions, and saving them as early as possible, without lowercasing or reformatting.

**Worked example: reading an `fbc`.** Meta's example `fb.1.1554763741205.<fbclid>` has subdomainIndex 1 (the site is `example.com`) and a `creationTime` of 1554763741205 milliseconds, which is 2019-04-08 22:49:01 UTC `[I]`. A server that builds an `fbc` from the URL when no cookie exists would use index 1 and the time it first saw the `fbclid` `[M]`.

**How long cookies last.** Meta gives no cookie lifetime for `_fbp` and `_fbc` in Safari or other browsers; it says only that `fbp` expires and `external_id` matches expire periodically, without a period (section 5).

**Where you see it.** Event Matching tab (2.11) and Test Events show which parameters arrive; Ads Manager shows none of this directly.

**Decision it drives.** Which identifiers you capture at form or checkout time, whether you store `fbclid` on the CRM contact for later offline events, and whether you let a library or partner hash and normalise.

**Common mistakes.** Hashing `fbp`, `fbc` or the IP address; lowercasing `fbc`; sending phone numbers without country codes; sending placeholder email or phone values (2.11); relying on `external_id` alone for customer-file audiences.

**Parameter Builder: formats, server call and IP handling.** The [**Parameter Builder**](14-glossary.md#parameter-builder) is an open-source library (client-side JavaScript; server-side PHP, Java, Python, Node.js and Ruby) that builds `fbc`, `fbp` and the client IP address and normalises and hashes customer information `[M]`. Four points differ from or add to the formats and IP handling given earlier in this section:

| Topic | Given earlier in this section | The Parameter Builder page now says `[M]` |
|---|---|---|
| `fbc` format | `fb.{subdomainIndex}.{creationTime}.{fbclid}` | `fb.subdomain_index.creation_time.fbclid.appendix` |
| `fbp` format | `fb.{subdomainIndex}.{creationTime}.{randomnumber}` | `fb.subdomain_index.creation_time.random_number.appendix` |
| Server call | not named above | `processRequestFromContext`; the older `processRequest` is deprecated (section 8) |
| IP handling | section 5 notes IP support differs by language | If you supply a `getIpFn` function, the `fbi` value is saved in a cookie from that function's result; try IPv6 first and fall back to IPv4 when IPv6 cannot be retrieved on the client |

The pages read do not say what the appendix contains, nor whether it may be absent; the examples above have none. Do not strip or rebuild it: send the values the library returns as they are `[M]`. The same page does not define the `fbi` cookie beyond "saved from the `getIpFn` result".

**How the pieces work together `[M]`.**
1. The client-side builder (`clientParamBuilder`) must be loaded when the page initialises.
2. Read the `_fbp` and `_fbc` cookies when the landing page loads, not only on later events.
3. On the server, `processRequestFromContext` returns a list of recommended cookies that the client should update. The server library does not write cookies itself.
4. The returned values are case sensitive and can be sent as-is without lowercasing; never change the case of `_fbc`.
5. Normalise and hash customer information only once, on the client or the server. The library does it automatically, so no extra action is needed.
6. Apply the libraries on every surface and domain you want to track. The client-side and server-side SDKs can be used together in the same web application and are compatible with each other.

**Why this order matters `[I]`.** The click ID arrives in the landing-page URL; if it is not saved on that first load, a later purchase has nothing to send. Hashing twice produces a value Meta cannot match, which is why the only-once rule exists.

**Decision it drives.** Whether to use the library instead of building `fbc` and `fbp` yourself, and on which domains.

**Common mistakes.** Calling the deprecated `processRequest`; lowercasing the values; loading the client builder after the first event; hashing on both client and server.

**Parameter Builder: what it returns and what to watch.** The Parameter Builder builds `fbc`, `fbp`, IP and hashed email and phone (above). Meta's library pages add the following `[M]`.

- **The 8-character appendix.** Each parameter value it processes ends with an 8-character appendix recording the SDK version, whether the value is incrementality-related, and the SDK language. A 2-character appendix is a legacy format that holds only the language; upgrade the SDK to the latest version if you see it `[M]`.
- **Hashing helper.** `getNormalizedAndHashedPII` accepts these `dataType` values: email, phone, first_name, last_name, date_of_birth, gender, city, state, zip_code, country and external_id `[M]`.
- **Consent first.** `processAndCollectAllParams` saves or updates cookies, so the website must have the visitor's cookie consent before calling it `[M]`. This links to the consent section (2.15).
- **Order of calls in the browser.** Call `processAndCollectAllParams` before `getFbc()`, `getFbp()` or `getClientIpAddress()`, so the values are in cookies first `[M]`.
- **IPv6 cookie.** The IPv6 address returned by `getIpFn` is stored in a cookie named `_fbi` `[M]`.
- **On the server.** Call `builder.processRequestFromContext` with the input data. Cookies to save come from `updatedCookieList` or from `builder.getCookiesToSet` `[M]`. The older `processRequest` is deprecated (see section 8).

**Why the order matters `[I]`.** The getters read cookies. If the cookie has not been written yet, they return nothing, and the event goes out without `fbc` or `fbp`.

**Common mistakes.** Calling it before consent; calling the getters first; ignoring a 2-character appendix after an upgrade.

**Phone number example.** Practitioner example: a Thai number written 081 234 5678 becomes 66812345678 before hashing (leading zero dropped, country code 66 added) `[P]`. This matches Meta's rule that the country code is included and leading zeros are removed `[M]`.

Sources: F271, F272, F192, F195, F196, F273–F299; F300–F327, F250–F265, F328; F283–F290, F329; F805, F806, F882, F966–F981, F1134, F1138–F1145, F1243

### 2.9 Timing: how fast events should arrive

**What it is.** Meta recommends sending events in real time or as close to it as possible `[M]`. The Pixel sends browser events in real time by default; events sent through the API or another connection may need setup changes to be close to real time `[M]`.

**Why the system behaves this way.** Delivery has to judge the likelihood of action after an ad view; an event that arrives days later cannot inform decisions made in the meantime `[M]`. The developer guide puts numbers on it: send in real time or within 1 hour; sending more than 2 hours after the event "can cause a significant decrease in performance" for optimised ads; 24 hours or more "may experience significant issues"; for long conversion windows send once the conversion is complete `[M]`.

**Delay limits by use (Help Centre; recommended / maximum) `[M]`.**

| Use | Recommended | Maximum |
|---|---|---|
| Audiences from web and app events through the API | within 24 hours | 7 days |
| Audiences from offline events | 24 hours | 62 days |
| Attribution in Ads Manager, web and app through the API | 7 days | 7 days |
| Attribution in Ads Manager, offline | 7 days | 62 days |
| Sales, Leads and Engagement objective ads, web and app through the API | 1 hour | 7 days |
| Conversion lift tests | 7 days | 90 days |
| Advantage+ catalogue ads | 1 hour | 24 hours |

Meta describes three bands: the recommended time frame (best results), the maximum time frame (usable but performance may be poor), and after the maximum (events likely perform poorly and Meta may choose not to use them) `[M]`. The page's Event Freshness tab (2.11) reports the average delay.

**Decision it drives.** Whether to batch uploads, and how often. A nightly batch means delays of up to 24 hours `[I]`. That is far beyond the 1-hour recommendation for Sales, Leads and Engagement ads, and at the 24-hour maximum for Advantage+ catalogue ads, so such events fall in the band where Meta says performance may be poor `[M]`.

**Common mistakes.** Treating the maximum window as the target; batching events for convenience without checking freshness.

Sources: F330, F4, F5, F331–F337; F338.

### 2.10 Deduplication: counting one purchase once

**What it is.** When the same action is sent by the browser (Pixel or app SDK) and by the server (the API), Meta must recognise one action and count it once. Meta recommends deduplicating redundant events to avoid double reporting `[M]`.

**Method 1 (recommended): event ID plus event name.** An event is deduplicated only if the Pixel `eventID` equals the API `event_id` and the Pixel event name equals the API `event_name` `[M]`. The event ID goes in the Pixel call's fourth argument, for example `fbq('track','Purchase',{value:12,currency:'USD'},{eventID:'EVENT_ID'})`, or for an event with no value `fbq('track','Lead',{},{eventID:'EVENT_ID'})`; image tags carry it as `eid` in the URL `[M]`. The ID is any unique string you choose: an order number or transaction ID for purchases; for other events a random value works if the same value goes on both sides `[M]`. Events must be sent to the same Pixel ID `[M]`.

**Method 2: `fbp` or `external_id`.** The event name plus `fbp` and/or `external_id`, used consistently on browser and server. Meta compares each server event with the earlier browser event on that combination. It works only browser first, then server; a server event is not discarded if no matching browser event arrived in the previous 48 hours; and it never deduplicates two events from the same source, so consecutive identical browser-only or server-only events are both kept `[M]`. Meta calls event ID "always best" and the alternative "fairly complex" `[M]`. A creator and Meta's AI assistant say Meta falls back to this method when event IDs do not match; no Meta page says so and the documented method is separate, so the fallback claim is unverified (section 4).

**The window and which copy is kept `[M]`.** The two copies must be received within 48 hours of the first event with that ID. Meta generally keeps the event it received first when the two do not differ meaningfully; the Help Centre says "we prefer the event received first". A developer page dated 2026-10-15 adds that if the server and the browser (or app) event arrive within about 5 minutes of each other, the browser or app event is favoured; a Help Centre page now states both rules together: matching events within 48 hours are counted once and only the first is considered, while a server and a browser or app event arriving within about 5 minutes of each other favour the browser or app event `[M]` ([source](https://www.facebook.com/business/help/104039186799009)). Meta's pages do not describe deduplication across three or more sources (for example Pixel, API and a Gateway) (section 5).

**Special cases `[M]`.** App events use the same `event_id` plus `event_name` logic across the API, SDK and App Events API. App installs are already deduplicated: one install is attributed per 90-day window. Offline events deduplicate only against other offline events (by `order_id`, otherwise by customer information; maximum window 7 days). An inaccurate event ID can cause a real conversion to be wrongly deduplicated. The Gateway creates the `event_id` automatically.

**Worked example: one purchase sent twice.** A customer completes order 10482 on `shop.example.com`. Times are invented; the rules are Meta's `[M]`.

| Step | What happens | Event name | Event ID | Received |
|---|---|---|---|---|
| 1 | The browser's Pixel fires | Purchase | `order-10482` | 14:02:00 |
| 2 | Your server sends the same purchase through the API | Purchase | `order-10482` | 14:02:40 |
| 3 | Meta compares: same Pixel ID, same name, same ID, 40 seconds apart (inside 48 hours) | | | |

Result: one Purchase is counted. The two copies differ by less than 5 minutes, so on the developer page's rule the browser copy is favoured; on the Help Centre's rule the first-received copy (also the browser copy here) is kept. Now change three details `[I]`: (a) if the server event were labelled `10482` instead of `order-10482`, the keys do not match, and Purchase would be counted twice unless the `fbp`/`external_id` method happened to apply, which cannot be relied on; (b) if the server event arrived 3 days later with the matching ID, the 48-hour window has passed and it is counted as a second purchase; (c) if the server event were named `purchase` and the browser event `Purchase`, the names differ, so the pair does not match (names are compared as sent; the case rule is not stated, send identical names). Where to check: the Event Deduplication tab (2.11).

**Where you see it.** Event Deduplication tab (rate of deduplicated events per source, rate of key use, overlap); Test Events; the dataset Overview, which shows events received before deduplication and events processed `[M]`.

**Decision it drives.** Generating one ID per action (for example from the order number) in a place both the browser code and the server can read, and keeping the same event name on both sides.

**Common mistakes.** Using a random ID on the server and a different random ID in the browser; sending the ID from only one side; dropping the server event's `event_name` into a different casing or naming scheme; assuming a platform route is deduplicated without looking (Shopify posters report duplicates on the official app route, a Gateway practitioner says it is automatic on the Shopify route; both are anecdotes, section 4).

The Conversions API Gateway creates the `event_id` itself, while the Signals Gateway is "pipeline-dependent" (table in 2.6). Meta's Signals Gateway page for Google Tag Manager (GTM) now gives the procedure for the route where a Signals Gateway Pixel runs beside the Meta Pixel.

**Deduplication with a Signals Gateway Pixel in GTM.**

**What it is.** In GTM the browser already fires a Facebook Pixel tag for each event. Adding a Signals Gateway Pixel tag creates a second browser-side message for the same action, so both must carry the same event ID or Meta may count the action twice `[I]`.

**Steps `[M]`.**
1. Make sure an Event ID variable exists in the GTM workspace; the deduplication setting cannot use one that does not exist.
2. For each existing Facebook Pixel tag, create a matching Signals Gateway Pixel tag with the same Event Name and the same Firing Triggers.
3. In the Signals Gateway Pixel tag, set the ID under More Settings, in the Event ID section.
4. In each existing Meta Pixel tag, also put the `{{Event ID}}` variable in More Settings, Event ID section, to support deduplication.
5. Use Preview mode, then publish (section 2.2).

**Why every tag needs it `[I]`.** A tag left without the variable sends an event with no ID, and Meta compares IDs to decide that two copies are one action (above).

**Where to check.** The Event Deduplication tab and Test Events, (2.11).

**Common mistake.** Adding the ID only to the new Signals Gateway tag and leaving the older Meta Pixel tags without it.

**AppendAttribution and deduplication.** AppendAttribution events (section 2.7) have their own deduplication note: matching browser or app and server events within 48 hours count once, only the first `[M]`.

Sources: F339–F341, F14, F342–F351, F199, F205, F352–F356; F218, F224, F357, F27, F358–F364, F133, F365, F366; F147; F952, F1003–F1006

### 2.11 Event Match Quality, advanced matching, coverage, freshness, diagnostics and test events

**Event Match Quality: what it is.** EMQ shows how effective the customer information parameters sent with a server event may be at matching that event to Meta accounts. Better EMQ means more matched events, which can help attribution and delivery to likely converters and can lower cost per action `[M]`. It applies only to website events sent through the API with `action_source` set to website, for standard and custom web events; for offline and store events, app events, conversion leads, and integrations in alpha or beta, Meta says to contact a Meta representative `[M]`. The Help Centre defines it as a score from 0 to 10, calculated from the quality of the customer information sent for a specific server event and the percentage of event instances matched to Meta accounts, using the last 48 hours of data, so events must be sent regularly to keep the score current; developer pages say "1 to 10". A developer page states that web events are scored 1 to 10 and can be checked in Events Manager under Pixel, Event, View details, Event Quality, or with the Integration Quality API `[M]`. Both scales are written here as "out of 10" because the Events Manager display itself was not observed. Meta does not publish how the score is weighted beyond those two inputs (section 5).

**Targets.** Meta's developer pages say it typically recommends 6.0 or higher and that a higher score can help lower cost per action; the Help Centre page gives no rating labels and no target; the Gateway pages say "Good" or "Great" is the optimal designation `[M]`. Meta gives no target specific to Purchase. The Conversion Lift guidance uses a different figure (EMQ above 5, see [10-measurement](10-measurement.md)).

**Which parameters matter most (Help Centre tiers) `[M]`.**

| Tier | Parameters |
|---|---|
| High | email, click ID (`fbc`) |
| Medium | Facebook Login ID, date of birth, country, phone, external ID, browser ID (`fbp`) |
| Low | lead ID, first name, surname, city, postcode |

A 2026 best-practice page (updated 2026-06-28) names email, client IP address, first name, last name and phone as the key match parameters, and stresses IP address and user agent; first name is Low on the Help Centre and prominent on the best-practice page, so the lists differ `[M]`. Meta's advice is the same in both: send several parameters when available. Only matched events can be used for attribution and optimisation; unmatched events still work for basic measurement `[M]`.

**Why the system behaves this way.** Each parameter is a key. A hashed email is a strong key because it points to one person, while a city is a weak key because many people share it `[I]`. The more keys per event, and the more of them strong, the likelier Meta finds exactly one account. A match is the precondition for using the event for attribution and optimisation (module 01: the event must be connected to a person who saw the ad). Why Meta ranks first name below IP address on one page and above it on another is not explained.

**Where you see it.** EMQ is shown on the Pixel Overview page, and in the Event matching tab of an event's details (View details → Event matching; click the score for recommendations); a Meta video, which is [E], calls the same place the "Event Quality tab". The Dataset Quality API returns EMQ for many Pixels at once (Events Manager shows one Pixel at a time) and, since September 2026, lists six diagnostic issue types: empty IP (no `client_ip_address`), relay IP, IPv4 where IPv6 is available, low `fbc` coverage, an email placeholder and a phone placeholder (a large share of events carrying one repeated value) `[M]`. The event detail view with its five tabs (Event overview, Event coverage, Event matching, Event deduplication, Data freshness) exists only for website events sent through the API, not for every event type or for Pixel events `[M]`.

**Advanced matching `[M]`.**
- Automatic: Events Manager → Data sources → the dataset → Settings → "Turn on automatic advanced matching", then "Show customer information parameters" and toggle those to share; Meta suggests at least email and phone; results can take up to 48 hours.
- It may be unavailable for restricted verticals (banking, lending, financial services, insurance, pharmaceuticals, health), with an image-tag Pixel, a Pixel inside an iframe, or a Facebook SDK older than 5.8.0; those businesses use manual advanced matching.
- Manual: pass the visitor data as a JSON object in the third argument of `fbq('init')`; values placed elsewhere are not treated as advanced matching. The Pixel hashes `em` automatically; the image tag requires you to hash with SHA-256 and send `ud[em]`, `ud[fn]`, `ud[ln]`.

**Additional conversions reported (ACR; formerly "additional attributed conversions").** Counts conversions from the last 7 days attributable to ad sets connected to the API or Pixel event, using both sources to estimate how many more conversions the API reports alongside the Pixel; shown in Events Manager and Ads Manager; counts can change after processing `[M]`.

**Event coverage: what it is, with a worked example.** Meta recommends an event coverage ratio of 75% (API events to Pixel events), shown in the Event coverage tab as API events against unique Pixel browser events `[M]`. Another Meta page words it as total browser and server events sent; the tab's version is the most specific. Meta's AI assistant describes it as events also sent through the API with matching deduplication keys, which is not an authoritative definition `[A]`. Illustration (invented numbers): the Pixel records 1,000 unique Purchase events in a week and the API sends 700 for the same event. Coverage is 700 ÷ 1,000 = 70%, below the 75% target `[I]`. It is the share of Pixel events that also have a server counterpart; whether the server events are correctly paired is a different check (deduplication keys).

**Event freshness.** Event Details → Data freshness shows the average delay from event time to receipt on a scale from Real Time to Weekly; Meta recommends minimising the gap `[M]`.

**Event deduplication tab.** Shows the rate of events deduplicated per source (higher is better; a warning appears when low), the rate of deduplication-key use per source, and overlap (the share of events with a key received from both sources, measured against the source with fewer events). Low overlap suggests non-unique keys or keys sent from only one source `[M]`.

**Overview and Diagnostics `[M]`.** Verification path: Data sources → Pixel → Overview; events should appear within 20 minutes of sending. Overview counts events received before deduplication, events discarded because of consent controls and other policies, and events processed; it also shows raw, matched and attributed counts and the Connection Method column. Diagnostics (Data sources → data source → Diagnostics) covers web, app and offline: a red icon is a critical issue (high-priority changes due to platform updates, privacy regulation or policy violations); yellow is a warning (for example an incorrectly set value parameter or a Pixel sending from new domains). Status tabs: Active (detected in the last 24 hours, unresolved), Previously detected (not touched within three days of first detection), Ignored. For web and app issues you can mark "resolved"; if detected again after three days it returns to Active; ignoring or resolving a web or app issue applies to the whole portfolio, an offline one to the person who ignored it, and offline issues cannot be marked resolved. Event counts in Events Manager can differ from Ads Manager and the Custom conversions page; Meta has a separate article on why `[M]`.

**Test Events `[M]`.** Data sources → dataset → Test events tab → Server events: choose website or app, send a request from a terminal or the Graph API Explorer, click Submit. It shows which events were received, deduplicated or dropped; the information stays for 24 hours or until Clear activity is clicked. Test Events does not show external IDs. If events do not appear, check the payload structure (the Payload Helper helps). **Events sent with `test_event_code` are not dropped; they flow into Events Manager and are used for targeting and measurement, so remove the code in production payloads.** Another developer page says developers should use real customer parameters in tests because test events "may get discarded" if they match no account; the two Meta pages differ, so use real-looking parameters in testing and remove the code afterwards.

**Pixel history.** Events Manager → pixel → History tab lists Activity, Activity details, Item changed, Changed by and Date and time; filters by activity and by who changed it; changes can take up to 15 minutes to appear; sharing history exists from 2025-01-10 `[M]`.

**Dataset Quality API.** `GET graph.facebook.com/v27.0/dataset_quality` with `dataset_id` and token; the caller must be a system user with Manage Pixel permission. Metric fields: `event_match_quality`, `acr`, `event_coverage`, `dedup_key_feedback`, `data_freshness`, `event_spend`, `event_ad_sets`, `value_diagnostics`, `event_delay`. EMQ diagnostics and ACR were added on 2025-05-28; event spend and ad sets in April 2026; value diagnostics, event delay and the six-issue EMQ diagnostic in September 2026 `[M]`. The dated sub-pages for coverage, deduplication-key feedback and freshness were not available. For offline events a beta version (page dated 2026-02-27) returns a composite score out of 10 (from freshness, frequency and attribution over the last 28 days), a match-key score out of 10 (email and phone coverage), frequency and freshness, each with recommendations; a composite of 8.5 or higher "allows" omnichannel ads (one sales campaign covering in-store and website sales). The weighting is not published `[M]`.

**Decision it drives.** Which parameters to add to the server payload (raise the high-tier ones first), whether to switch on advanced matching, which events to chase for coverage, and what to fix first in diagnostics.

**Common mistakes.** Chasing a score without looking at which events carry it (a Purchase with weak match keys matters more than a PageView); reading Test Events as proof of correctness (it shows arrival, not completeness or deduplication); leaving `test_event_code` in production.

**What Meta Ads Data Advisor can do besides checking.** Meta Ads Data Advisor is described above as a checking extension. Meta's Help Centre also says it acts `[M]`:

| Action | Detail |
|---|---|
| Install | From the Chrome Web Store or the Microsoft Edge Add-ons store |
| Verify | Checks Pixel installation and event firing; flags errors such as broken events or missing parameters such as price or currency |
| Set up the Pixel and Conversions API | Can do so via Google Tag Manager |
| Connect a Shopify store | Includes Pixel, Conversions API and catalogue setup |
| Connect a catalogue | For Advantage+ catalogue ads |
| Report | Gives a summary of every action it has taken |

Meta's examples of third-party platforms it can work with are Google Tag Manager, Shopify, Salesforce and HubSpot `[M]`. Because it changes things, read its summary and compare it with Events Manager before relying on the result `[I]`.

**Is there an Event Match Quality target?.** Meta's recommendation of 6.0 or higher and the gateway pages' "Good" or "Great" are given above. The vendor and creator sources add many unofficial numbers. What Meta itself publishes: no per-event target; its Conversions API setup-verification page scores Event Match Quality (EMQ) from 1 to 10; its best-practices page says only that matched events are used for delivery optimisation and that higher match quality gives better results `[M]`. Meta's AI assistant suggests 6 or above as good and 9 or above for Purchase, which is an assistant answer, not a Meta page `[A]`. The vendor and creator figures follow in sections 3.4 and 4.1; none is a platform figure.

**Decision it drives.** Use 6.0 and the "higher is better" statement as the only Meta-backed anchors; treat per-event bands as a vendor's working goals.

Sources: F367–F372, F271, F272, F373–F392, F353, F354, F393–F400, F21, F401–F405; F315, F406–F422; F171–F177, F423; rulings A-C1–C3, A-C8–C9; F854, F855, F890, F1009, F1041–F1045, F1050, F1067, F1237, F1238, F1251–F1253

### 2.12 Aggregated Event Measurement, then and now

**What it is.** AEM is Meta's protocol for measuring web and app events from people on iOS 14 and later devices. Before ads are personalised and measured, identifiers are removed, differential privacy (random noise added so no individual can be singled out) is applied and data are aggregated across users `[M]`. Events sent through the Conversions API may also be processed under AEM limits `[M]`. Since 2024-10-09, AEM reporting also goes to mobile measurement partners (MMP dashboards) for app user-acquisition reporting, with the same privacy processing `[M]`.

**Why it exists.** Meta's pages tie AEM to iOS 14 and later and to people who did not give App Tracking Transparency permission (Apple's prompt that asks a person whether an app may track them): for those people measurement runs through the aggregate, identifier-free processing described above, and whether Meta can report ROAS for them depends on a value-optimisation setting (see below) `[M]`. Meta's pages give no further history; the 2021 introduction is practitioner-sourced `[P]`.

**What it was (the old rule, historical).** Before May 2023, web advertisers had to configure up to eight conversion events per verified domain and rank them by priority; for opted-out iOS users only the highest-priority event in a session was reported, and non-prioritised events did not reach those users `[P]`. Value sets (ranges of purchase values with at least four ranges) were needed to optimise for purchase value; each range counted as one event against the limit (8 per web domain, 63 per app) `[M]`.

**What it is now (as of November 2026) `[M]`.** The Meta AEM hub says: advertisers no longer need to prioritise eight conversion events per domain for web conversion optimisation; value sets are not needed for value optimisation; the AEM tab in Events Manager has been removed because web events no longer need configuring; advertisers do not select a conversion domain when creating a campaign; and domain verification is not required for event configuration (it remains needed for other purposes, such as editing ad and organic links, the news Page index and some Facebook commerce surfaces). Meta's "About value sets" page still mentions 8 events per web domain and 63 per app; the web figure is treated as stale, and Meta's own pages do not agree on this point. Practitioners date the removal to May 2023; Meta's page gives no date (section 3). AEM still exists as the protocol for iOS 14+ measurement and now covers app promotion campaigns (gradual rollout) `[M]`.

**Apps.** For app promotion each iOS 14+ campaign uses either Apple's SKAdNetwork (Apple's app attribution framework) or AEM as its attribution method (API field `campaign_attribution` = `SKADNETWORK` or `AEM`) `[M]`. Under SKAdNetwork configuration in Events Manager you prioritise up to 63 individual or bundled events, each with a priority from 1 (lowest) to 63 (highest); when several actions fall in one conversion window only the highest-priority event is reported; SKAdNetwork 4.0 supports up to three conversion windows, earlier versions one; configurations set in Events Manager apply to the previous SKAdNetwork version, not 4.0, which is rolling out gradually `[M]`. iOS 14+ AEM campaigns get 7-day click attribution windows (the full sentence is truncated on the page read) `[M]`. No Meta page read mentions Apple's AdAttributionKit. Module [09-app](09-app.md) covers app campaigns.

**Return on ad spend (ROAS) under iOS 14.** If value optimisation is on for web AEM events or app SKAdNetwork events, Meta may report ROAS for events on all iOS 14 devices; if off, Meta may not report ROAS for people who did not give App Tracking Transparency permission `[M]`. For iOS 14.5+, website conversion campaigns need no AEM setup; audiences built on app or website activity may shrink on iOS 14+ devices, so consider broad audiences or targeting expansion `[M]`.

**Where you see it.** As the Events Manager AEM tab no longer exists, it appears only in app-campaign attribution settings and SKAdNetwork configuration; Meta says advertisers can check app eligibility for the rollout in Events Manager (that page was not read).

**Decision it drives.** For web: nothing to configure; keep Pixel and API events flowing. For iOS app campaigns: which attribution method and which event priorities.

**Common mistakes.** Following older guides that rank eight events; assuming domain verification is needed for event setup; believing AEM replaces SKAdNetwork (a vendor says it does not; Meta pages say each campaign uses one or the other).

Sources: F424–F460; F461–F470; T09 ruling C3.

### 2.13 On-device measurement ("Measure conversions on customer devices")

**What it is.** A Pixel setting in Meta Events Manager called **Measure conversions on customer devices**, found under Data sources → the Pixel → Settings → "Meta pixel settings". It is turned on by default and is not active for people located in the EU and UK `[M]`. Source: Meta Help Centre, "About measuring conversions on customer devices" (the page carries no date).

**Why it exists (Meta's example).** Someone sees an ad on Instagram, visits the website two days later and buys. Meta may hold a record of the ad view and receive the purchase event, yet cannot always connect the two. With the setting on, the system measures the conversion on the customer's device, where both the ad view and the purchase are present, using information the customer already shared with the business (the page's example is an email address) and temporary, non-identifying device information `[M]`.

**What Meta receives.** No identifying customer information; only confirmation that a purchase happened and which campaign to attribute it to `[M]`.

**What it changes.** Meta's stated benefits: more of the conversions you drive appear in campaign reporting, and campaign performance improves "with a stronger signal" `[M]`. The second benefit implies that the recovered conversions feed optimisation and not only reporting; Meta does not spell out the mechanism `[I]`. It works alongside the Pixel and the Conversions API and does not replace them. The attribution window and attribution model do not change: it affects which conversions can be measured, not how they are credited `[M]`.

**Prerequisites.** The Pixel installed directly on the page and a website that requires log-in with an email address or mobile number (from Meta's setup article, which was read second-hand rather than in full) `[M]`. The advertiser remains responsible for not sharing prohibited information `[M]`.

**Start date.** Meta's page states none. Trade press reports 12 November 2026, quoting an Events Manager notice "Measurement starting November 12, 2026" `[P]`. The assistant's "2021" and "verified domain" answers are wrong (section 4).

**Not stated on Meta's page.** Whether purchase value and currency are transmitted; which browsers and operating systems are covered; how the device-side match interacts with server events and deduplication; whether visitors who declined consent are excluded; which identifier links the match to a campaign; whether sensitive sectors are treated differently (section 5).

**Where you see it.** Under the Pixel's settings in Events Manager; the toggle was not observed in the ad account used for this knowledge base because the account had no dataset `(UI)`.

**What follows `[I]`.** Because the setting changes which conversions are counted without changing how they are credited, reported conversions can rise with no change in real sales. A check practitioners recommend is to record a baseline before 12 November 2026 and track the ratio of platform-reported conversions to backend orders (section 3). Their method is a suggestion, not a Meta requirement.

**Decision it drives.** Whether to leave it on (Meta recommends so); how to read the step-change in reported results after 12 November 2026 (see [10-measurement](10-measurement.md)).

**Common mistakes.** Reading a rise in reported conversions after the setting starts as a performance gain without comparing against orders; assuming it is active in the EU and UK; assuming it needs a new API integration (a vendor reading says it does not; Meta's page does not say).

Sources: rulings 0.1; F471–F479; F480–F498; F499–F501.

### 2.14 Offline and CRM events

**What it is.** Offline events are conversions that happen away from your website or app: physical-store sales, phone calls, actions on devices such as smart TVs or game consoles, and offline subscriptions. CRM events are the later stages of a lead as your sales team records them. Meta recommends the Conversions API as the integration method for both `[M]`. The container for all offline events is the Conversions API sending to a dataset, with an `action_source` other than website; `physical_store` is required for all offline and store events `[M]`. Offline conversions can be used for optimisation in a Sales objective campaign when "Website and in store" is selected `[M]`.

**Status of the standalone Offline Conversions API.** The v20.0 changelog (2024-05-21) and a Help Centre page say it was to be discontinued in May 2025, with uploads to offline event sets no longer possible, and that advertisers already using it may continue unless they need to create datasets ([source](https://www.facebook.com/business/help/2041148702652965)); Meta's Graph API v17.0 note says it no longer supports offline events and advises converting to the Conversions API `[M]`. A developer offline-events page updated on 2026-01-05 still documents the legacy API and says `upload_tag` is still supported for legacy users, and the Conversions API overview calls the App Events API and the Offline Conversions API "no longer recommended", not discontinued `[M]`. Reading these together: do not build anything new on the legacy API; existing integrations may still run; Meta gives no deadline after May 2025 and does not say what happened to existing offline event sets (section 5).

**How to send offline events `[M]`.**
- Create a dataset before the campaign, associate it with the ad account, then upload offline interaction data through the API, a partner integration or manually. Check that a dataset is consolidated and eligible with a GET on the Pixel endpoint with `fields=is_consolidated_container`.
- Request: `POST graph.facebook.com/{API_VERSION}/{DATASET_ID}/events`. Meta recommends uploading in real time or daily for optimisation.
- Required: `event_time`, `event_name`; for Purchase `currency` and `value`; `contents` with `id` and `quantity` if integrated with a catalogue. Optional: `store_data` (including a 64-character `store_code`), `content_type`, `custom_data`, `order_id`, `item_number`.
- Customer information uses the offline names (see 2.8); `external_id` is highly recommended; `lead_id` and `madid` are not hashed.
- The Gateway also accepts offline uploads as a CSV, automatically from an AWS S3 or Google Storage bucket or manually per dataset: `DATA_SET_ID` is required (the event is dropped without it), `EVENT_TIME` as `YYYY-MM-DD HH:mm:ss`, `ACTION_SOURCE` default `physical_store`, `VALUE` and `CURRENCY` required for Purchase, `LEAD_ID` required for Leads.
- Test: generate a payload with Payload Helper (choose `physical_store`) and run it through Test Events.

**Timing windows (offline) `[M]`.** `event_time` can be up to 7 days old; an older `event_time` fails the whole request; for `physical_store` events upload within 62 days of the conversion. Recommended and maximum delays for audiences: 24 hours and 62 days; for attribution in Ads Manager: 7 days and 62 days. A vendor claims 90 days for qualified leads; no Meta page says so.

**Worked example: why two dates exist (invented dates `[I]`).** A customer buys in a shop on 1 March. Uploading on 3 March: `event_time` is 2 days old, so it passes the 7-day rule. Uploading on 20 April (50 days later): `event_time` is older than 7 days, so on the 7-day rule the request fails; the 62-day figure is the window for `physical_store` uploads, so the two numbers describe different checks, and Meta's pages do not reconcile them in one sentence. The practical reading is to upload daily, as Meta recommends, so that neither limit is ever reached `[I]`.

**Deduplication.** Offline events deduplicate only against other offline events: by `order_id` by default, otherwise by customer information; maximum window 7 days; key fields are `dataset_id`, `event_time`, `event_name`, `item_number` and the method's key field `[M]`.

**Conversion Leads optimisation (CRM events for lead ads).** "Maximise number of qualified leads" in Ads Manager and "conversion leads optimisation" in developer pages are the same thing: optimising for a later stage in your own sales funnel, reported back from the CRM (see [08-leads-messaging](08-leads-messaging.md) for the campaign side) `[M]`.

| Element | What Meta's pages say `[M]` |
|---|---|
| Which leads | Meta's pages are inconsistent: one page says Instant Forms only, an FAQ says native lead ads (Instant Forms or Website Forms) |
| Fit criteria | lead ads; a Meta Lead ID (15 to 17 digits) stored in the CRM; at least about 200 leads a month; uploads at least once a day; the optimised stage occurs within 28 days of the lead; the stage conversion rate between 1% and 40% |
| Learning time | Meta's pages give both 2 to 4 weeks and 1 to 2 months before the integration reaches full effect; campaigns run meanwhile |
| Payload | `user_data` required; `event_name` is your CRM stage name; every stage must be sent including the first; `event_time` up to 7 days old; `action_source = system_generated`; `lead_event_source` and `event_source = crm` inside `custom_data` |
| Identifiers by priority | Lead ID (highest, from `leadgen_id` in the webhook), click ID (highest), hashed email (highest), hashed phone (high), other hashed contact data (medium); a valid `lead_id` is required or the event is rejected; `em` and `ph` must be hashed |
| Validation before going live | seven days of CRM events (not necessarily consecutive), no errors in the CRM Pixel's Diagnostics, enough events matching leads, at least two funnel stages (three preferred); keep a running lead campaign at about 200 leads a month and reach a Lead Coverage of at least 60% |
| Verification | events visible in Events Manager within about an hour; a green check after one day once a valid Conversion Leads event is detected |
| Lead download routes | partner integration, webhooks (push, near real time), Graph API bulk read (pull, rate-limited), manual download (not recommended) |
| CRMs that do not store the Meta Lead ID | HubSpot Lead Sync and Zoho CRM Social; Microsoft Dynamics 365 has no leads integration; use a webhook or partner |

**Worked example: events per lead (Meta's example).** If 100 leads arrive, Meta's example sends 100 raw-lead events, then 70 marketing-qualified, 30 sales-opportunity and 15 final-stage events, 215 events in all `[M]`. The same lead appears in each stage it reaches, so the number of events exceeds the number of leads `[I]`. A web-lead payload is accepted by the API and shows in Events Manager, but the Conversion Leads integration does not recognise it for training `[M]`.

**Quality score.** EMQ is for web events; offline and CRM data use the Dataset Quality API scores (2.11) `[M]`.

**Where you see it.** Datasets → dataset → Test events → choose the CRM channel; the dataset Overview shows a CRM integration widget; the funnel can be generated with AI once enough stages arrive and the advertiser reviews it. Changing the Pixel after completion starts a new integration and restarts training `[M]`.

**Decision it drives.** Whether you have enough lead volume and a CRM able to return stages; which stage to optimise for; whether to upload daily.

**Common mistakes.** Sending only the final sale and not the middle stages; losing the Lead ID or click ID when the CRM merges contacts (a vendor recommends storing the `fbclid` on the contact at lead creation `[P]`); expecting the offline column to equal the rows uploaded (match quality and windows differ).

**Connecting a CRM in Events Manager.** The Help Centre page for connecting a CRM gives the steps `[M]`. Why do it: a CRM connection lets the CRM send lead data so Meta can optimise lead ads for higher quality rather than volume. Meta also says Salesforce or HubSpot CRM data can be connected to help targeting and measurement.

1. In Events Manager, choose Connect data.
2. Select CRM and click Next in the Connect a new data source editor.
3. Choose the dataset where CRM events will appear, or create a new one by name.
4. Choose a connection method; one method is to search for a partner or enter your CRM name.
5. Follow the partner-specific instructions for Conversions API for CRM, which are linked for each listed partner such as HubSpot or Salesforce.
6. Open the Overview tab, which shows your CRM integration status and the actions that remain.

The Conversions API can send website, app, offline and messaging events `[M]`.

**The CRM connection page.** Meta's CRM connection help page names these routes `[M]`:

| Route | What it needs |
|---|---|
| Partner route | no developer resources, such as coding, for onboarding |
| Manual route | you code it yourself or invite a developer |
| Google Sheets | can also be connected to send conversion leads data |
| Leads Centre | if you use it, leads from instant forms are sent automatically with no setup |

After connecting, the first initial event should be sent to Meta `[M]`. Besides webhooks and downloads, the page adds Google Sheets and the Leads Centre shortcut.

**The Zapier route.** Zapier is a third-party automation service. Meta documents two ways to use it `[M]`:
- **Sending events to the Conversions API.** Before using it, set up the data source fields to match Facebook's event schema. After the Zap (Zapier's name for a saved automation) is activated, an event is posted to the Conversions API each time the trigger happens. Action events can be Purchase, Lead or Other Events, and custom events are also allowed.
- **Conversion leads.** Events usually take about 30 minutes to appear in Events Manager. Each event must include populated `lead_event_source` and `event_source` custom parameters; an event without them is not registered as a conversion leads event.

CRM quality scores are measured over a 24–48 hour period `[M]`, so a score will not move the moment you fix a field. The separate rule above that events first appear within "about an hour" still stands; the 30 minutes is specific to this route.

**Worked example `[I]`.** A lead record leaves the CRM at 09:00 and Zapier posts it. By about 09:30 it should show in Events Manager. If it shows but is not counted as a conversion leads event, the likely cause is an empty `lead_event_source` or `event_source`. The quality score will take 24–48 hours to reflect later fixes.

**Common mistake.** Fixing a field and reading the quality score the same afternoon.

Sources: rulings A-C7, A-C11–C12, A-C28, B-C8–C11; F379, F383, F384, F502, F82, F98, F503, F297, F504, F83, F505, F352, F506, F115, F507, F508, F84, F509–F515, F405; F93, F516, F363, F364, F517–F529, F249, F530–F545; F546–F548; F549; F915, F916, F942, F1001, F1040, F1071, F1072, F1075–F1082, F1210–F1214

### 2.15 Consent, Limited Data Use, first-party cookies, page and product information, sensitive data

**Consent.** What the Business Tools terms require `[M]`:
- You need a lawful basis and the necessary rights and consents before sharing any information with Meta; some jurisdictions (for example the EU) require informed consent for cookies or similar storage.
- The Pixel must not share data with Meta until the person accepts cookies; the API must not send event data about people who have not consented; the App Events API and SDK must not share event data until consent is given. The same consent logic applies to API data as to Pixel data.
- You must explain what data is collected, who it is shared with (including Meta) and why, and how people can control it.

**Pixel consent calls `[M]` (page updated 2023-07-14).** To pause Pixel fires before consent, call `fbq('consent','revoke')` before `fbq('init')` and the first PageView; after affirmative consent call `fbq('consent','grant')`; revoke must be called on every page. If a tag manager already handles consent, the consent-banner code can be optional. Events Manager's Overview shows events discarded because of consent controls and other policies. The Parameter Builder's cookie calls need an affirmative consent step unless a tag manager already handles it.

**Why consent matters for signals `[I]`.** A consent banner decides whether the Pixel runs. If a visitor declines and your setup honours that, no event is sent for them, whichever route. So consent is itself a source of missing signals; see 2.16 for the numbers practitioners cite.

**Limited Data Use (LDU).** What it is: a data processing option for US state privacy rules. When the flag is sent, Meta processes the flagged personal information as a service provider or processor for people in states where it applies, restricting use under Meta's State-specific Terms `[M]`. It applies to Business Tools (Pixel, API, app SDK, App Events API, Offline Conversions API) and the Audience Network SDK; for customer-list audiences it can be sent as a CSV or TXT column `[M]`.

- **Why it is used:** typical reasons are a customer opting out of sale or sharing of data, or an opt-out signal such as the Global Privacy Control extension from California or Colorado; the choice is the advertiser's, with legal counsel `[M]`.
- **Effect:** when enabled, campaign performance and effectiveness may be affected, and retargeting and measurement capabilities are limited `[M]`. Whether flagged conversions still appear in Ads Manager reporting is not stated by Meta; one vendor says they still count for conversion measurement and modelling but not for building audiences (section 3).
- **States:** the Help Centre's newer table lists 13 states for Business Tools and the Audience Network (California, Colorado, Connecticut, Delaware, Florida, Maryland, Minnesota, Montana, Nebraska, New Hampshire, New Jersey, Oregon, Texas) with customer-list audiences limited to California; the columns were hard to read in the version available. The 13 states above plus Rhode Island (from 2025-11-17, on a developer data-processing page newer than that table) make up the current list. That developer page for US users (current, undated) lists these 14 states with effective dates from 1 June 2023 (Colorado, Connecticut) to 17 Nov 2025 (Rhode Island); the California row has no date `[M]`. An older page (dated 2023-05-01) listed California, Colorado and Connecticut with effect from 2023-06-01 `[M]`.
- **How to send it on the server:** `data_processing_options` accepts `LDU` only; an empty array states explicitly that the event is not processed under LDU; omit the field or send an empty array to opt out; `data_processing_options_country` (1 = United States, 0 = Meta geolocates) is required with LDU; `data_processing_options_state` (1000 = California, 0 = geolocate) is required when a country is set and, with LDU, when no IP address is sent. The flag can be sent with web API events and the Gateway accepts the same fields in custom destinations.
- **How to send it on the Pixel:** call `fbq('dataProcessingOptions', ...)` before `fbq('init')`: `[]` turns it off; `['LDU'], 0, 0` enables it with Meta geolocation; `['LDU'], 1, 1000` enables it for California. The image tag uses `dpo`, `dpoco`, `dpost`.

**First-party cookies.** The Pixel saves `_fbp` as a first-party cookie for the website domain if none exists; `_fbc` is stored under the advertiser's domain; a server can set `_fbc` with a 90-day expiry as described in 2.8; `fbc` and `fbp` are never hashed `[M]`. A vendor says serving the server container from a custom subdomain makes the cookies first-party and improves EMQ; Meta's GTM server-side page states that the Browser ID and Click ID are sent automatically when a custom domain is used and the tagging server domain is first-party, and otherwise you create first-party cookie variables for `_fbp` and `_fbc` and fill the GA4 fields `x-fb-ck-fbp` and `x-fb-ck-fbc` `[M]`; that page does not say it improves EMQ (section 5).

**Automatic page and product information.** "Automatically include more detailed page and product info" was announced on 2026-04-15. Meta's own announcement text was not available; Meta's Pixel settings screen describes the toggle (2.2). Trade press quoting a Meta spokesperson, and vendors, report that the Pixel infers page details (title, description, type), product details (name, price, currency, availability) and some business details (name, location); existing Pixel users get a notice and a 30-day review before it switches on and it can be turned off; the spokesperson said existing consent frameworks, privacy settings and Business Tools terms still govern what may be shared and that sensitive information may not be sent `[P]`. Related setting: the automatic configuration in 2.2, which can be disabled with `autoConfig`. The default-on date for existing Pixels (about 2026-05-15) and the exclusion of special ad categories come from one vendor only; the claim that it reads rendered page content rather than the data layer is a vendor interpretation; no public Meta page for the setting was found (sections 3 and 5) `[P]`.

**Sensitive data.** You must not send health, financial or other sensitive categories, or anything barred by the Business Tools terms, through any Business Tool, including URL parameters, custom events, custom audiences, custom conversions, event names and custom data. Meta's systems try to block it; the advertiser is responsible. Consequences: violating the terms, audit, performance issues, data restrictions, or suspension or termination of Business Tools; Meta removes detected data and sends email or Events Manager or Ads Manager alerts `[M]`. Data-source category restrictions, special ad categories and the wider policy are in [13-policy-privacy](13-policy-privacy.md); this module notes only that custom conversions that suggest restricted information are blocked (2.4) and that automatic advanced matching can be unavailable for restricted verticals (2.11).

**The EU.** Meta's EU "less personalised ads" option is covered in 13; the signals-related point is that no measured effect on match rates or conversions was found (section 5); a secondhand report of a large cut in data signals used for targeting is in section 3.7.

**Decision it drives.** How the consent banner is wired to the Pixel and the server; whether LDU flags are sent and for which users; whether to review the automatic page-and-product setting.

**Common mistakes.** Sending server events for people who declined consent; leaving LDU out of server events while setting it in the Pixel, or the reverse (a vendor says a server event can override a browser restriction when settings differ `[P]`); putting sensitive terms in URLs or event names.

Sources: F550, F207–F209, F284–F291, F374, F386, F551, F552, F111–F113, F47, F553–F559, F329, F560–F562; F227–F229, F325, F563, F132, F262; F564, F80; rulings B-C14–C16, A-C19–C20.

### 2.16 Signal loss and modelled conversions

**What is documented.** Meta says browser events can be lost when a user leaves early, when ad blockers block them, or when browsers change how messages are passed; the API is less exposed to browser crashes and connectivity problems and can capture events the Pixel misses `[M]`. Meta says audiences built on app or website activity may shrink on iOS 14+ devices `[M]`. Beyond that, Meta's pages read for this knowledge base do not quantify signal loss for conversion-optimised campaigns.

**The one controlled study `[P]` (Meta-affiliated authors).** An NBER working paper (WP 32765, 2024-08-01, later in Marketing Science 2025, vol 44(2), pp. 268–286) reports a randomised experiment on more than 70,000 Facebook and Instagram advertisers on how losing offsite data changes ad effectiveness. Two of four authors were Meta employees at the time; Meta could review for trade secrets but not restrict findings. Median cost per incremental customer rose from USD 38.16 at baseline to USD 49.93 under the median loss of effectiveness, a 31% increase, and ads targeted with offsite data produced more long-term customers per dollar; small advertisers were hurt disproportionately. The scenario is removal of offsite-data optimisation, not a switch-off of the Conversions API; only the abstract was read `[P]`.

**Arithmetic check `[I]`.** (49.93 − 38.16) ÷ 38.16 = 11.77 ÷ 38.16 = 0.308, which is the stated 31%.

**Meta engineering on privacy-preserving measurement `[E]`.**
- The Private Conversion Lift protocol (a Meta-authored 2021 paper, applied to Conversion Lift tests) uses private set intersection for identity matching, multi-party computation for aggregation and differential-privacy noise on the released lift and its interval (details in [10-measurement](10-measurement.md)).
- W3C Privacy-Preserving Attribution Level 1 (a Working Draft of 2025-06-16, with a Meta co-editor and a Google-led browser API; this item is [E] only through the Meta co-editor) describes aggregate statistics on how ads lead to conversions, an aggregation service the browser trusts, noise for differential privacy, strict limits on each browser's contribution and conversion values greater than one. W3C says the draft may be replaced and is not an endorsement.

**Modelled conversions.** Meta says estimated metrics are derived by statistical sampling or modelling; modelling estimates activity that is hard to count and can still account for conversions where direct measurement is impossible because data is partial or missing `[M]` (see [10-measurement](10-measurement.md)). The AI assistant's longer description (privacy restrictions, iOS 14.5+ opt-outs, aggregated and anonymised signals, historical conversion rates and similar-user behaviour, included in reported counts and fed back to delivery) is `[A]`. How the models are built and calibrated is not published.

**Apple.** WebKit announced on 2026-10-19 that from Safari 27 it will block identity-resolution providers that turn email addresses entered at login or sign-up into persistent tracking IDs, at domain level (as reported); a possible relevance to on-device email matching is a reader's inference, not a Meta statement `[P]`.

**What follows `[I]`.** The documented defences are: send events on more than one route (2.6), send them fast (2.9), send strong customer information (2.8, 2.11), and use Meta's privacy-preserving methods (2.12, 2.13). The size of the loss is unknown to us; vendor figures are in section 3.

**Decision it drives.** How much effort goes into server-side and CRM routes versus creative; how you read a drop in reported conversions (a fall may be tracking, not performance).

**Common mistakes.** Quoting a vendor "30–60% of conversions are missed" figure as fact; assuming Meta backfills lost events (no Meta page says it does, and posters say it does not).

Sources: F3–F5, F443; F130, F133, F28; F565–F574; F575–F579; F580, F581; F582–F585.

### 2.17 A signal-health checklist

Use in this order; each item points to the fact it rests on. It is built from documented facts only; numbers are Meta's, not our thresholds.

| # | Check | Where | Rests on |
|---|---|---|---|
| 1 | The optimisation event arrives: it appears under Overview, with the right Connection Method, within 20 minutes of a test | Events Manager → Overview; Test Events | 2.11 |
| 2 | Purchase carries `value` and `currency`; `content_ids`/`contents` and `content_type` match the catalogue if you run catalogue ads | Meta Ads Data Advisor | 2.3 |
| 3 | Website server events carry `event_source_url`, `client_user_agent`, `action_source`, and, best practice, `event_id` and `external_id` | payload; Test Events | 2.7 |
| 4 | Pixel `eventID` equals server `event_id`; names are identical; both go to the same Pixel ID | Event Deduplication tab | 2.10 |
| 5 | Event coverage is at or above 75% for each key event | Event coverage tab | 2.11 |
| 6 | EMQ is at least 6.0, the general level Meta's developer pages recommend (Meta gives no Purchase-specific figure), for Purchase and Lead; high-tier parameters (email, `fbc`) are present | Event matching tab; Dataset Quality API | 2.8, 2.11 |
| 7 | Hashed fields are normalised first; `fbp`, `fbc`, IP and user agent are not hashed; `fbc` is not lowercased | payload review | 2.8 |
| 8 | Freshness is near Real Time; no event is older than 7 days | Data freshness tab | 2.9 |
| 9 | No `test_event_code` in production | payload | 2.11 |
| 10 | Diagnostics shows no red items; yellow ones are reviewed | Diagnostics tab | 2.11 |
| 11 | Consent logic gates the Pixel and the server; LDU flags are set where required | Overview (events discarded) | 2.15 |
| 12 | Offline and CRM events are uploaded daily with `physical_store` or `system_generated` and stable identifiers | dataset | 2.14 |
| 13 | Reported conversions and real orders move together; record a baseline before changes such as 12 November 2026 | store and Ads Manager | 2.13 |
| 14 | Cookies `_fbp` and `_fbc` are saved early, untouched and refreshed | page and server | 2.8 |

Item 13's ratio check comes from practitioners, not from Meta `[P]`; it is included because the on-device setting changes counts without changing credit `[I]`.

**Automated setup checks.** Meta's help page describes an automated setup and troubleshooting tool that runs as a browser extension. The page as extracted does not name the tool in the lines available; Shopify is the only e-commerce platform it names now, and more are to follow `[M]`. What it does `[M]`:

- Before each job it checks what is needed and reports anything missing.
- It notifies you of setup problems and recommends fixes; it applies them from the browser only with your approval.
- It can set up advanced matching.

What it needs `[M]`: a Facebook profile to authenticate you; full access to the Meta ad account; admin access to the connected third-party platform; and ad blockers turned off, so the extension can detect the Pixel and website events.

Add to the checklist: if this tool is in use, confirm those access levels first, because a missing one is the likeliest reason a job fails to start `[I]`.

Sources: this checklist is derived from 2.3–2.15, plus the automated setup checks below; F1189–F1198

### 2.18 When the sale happens somewhere you do not own: mini apps, marketplaces and chats

**What it is.** Many sales finish on a surface the advertiser does not control: a [**mini app**](14-glossary.md#mini-app) inside a messaging or super-app (a small app that runs inside a larger app, such as Zalo's Mini Apps), a marketplace shop, or a chat where the buyer confirms the order. The Pixel (2.2) cannot run there, because you cannot put code on the page, and the Conversions API (2.6) can only send what your own systems know. This sub-section sets out what Meta documents for such cases, what it does not, and the options that remain.

**The [`action_source`](14-glossary.md#action-source) field: what Meta documents `[M]`.** Every server event must say where it happened. The documented values are `email`, `website`, `app`, `phone_call`, `chat`, `physical_store`, `system_generated`, `business_messaging` and `other`; `chat` is described as messaging apps, SMS or online messaging features. A website event needs `client_user_agent`, `action_source` and `event_source_url`; any other event needs only `action_source`. Two Meta pages disagree about which values can be used to optimise delivery, so both are stated: the server-event parameter page says all values enable measurement and custom audiences and all enable optimisation, with no per-value restriction; the attribution-append reference says all values except `physical_store` enable optimisation. No Meta page read reconciles them (section 5).

| Value | Plain meaning | Requirement that goes with it |
|---|---|---|
| `website` | the person acted on a web page | `client_user_agent` and `event_source_url` too |
| `app` | the person acted inside a mobile app | app linked to the dataset, `event_id`, `app_data` (2.7) |
| `business_messaging` | the action followed a click to Messenger or WhatsApp (and Instagram for some uses) | `messaging_channel`; see below |
| `chat`, `email`, `phone_call` | the action happened in a messaging feature, an email or a call | only `action_source` |
| `physical_store` | the action happened in a shop | offline rules (2.14) |
| `system_generated` | an automatic conversion such as a renewal | only `action_source` |
| `other` | anything that fits no other value | only `action_source` |

**The business-messaging path `[M]`.** When the buyer starts in a click-to-Messenger or click-to-WhatsApp ad, events can be sent with `action_source = business_messaging` and a `messaging_channel` of `messenger` or `whatsapp`. The identifier is the page-scoped user ID (Messenger) or `ctwa_clid`, the click ID Meta attaches to a click to WhatsApp ad. If the ID is missing, events can be matched with hashed customer data plus the Page ID; Meta says `external_id` is not used for matching on this path. The guide is written for business messaging partners who integrate for a client. Purchase optimisation through this path is available for ads that click to Messenger and to WhatsApp, not to Instagram. A purchase-through-messaging product page says optimising for purchases rather than conversations gives 11% more purchases on average; that figure is Meta's own, with no method published, `[M]`, seen only in a search preview of Meta's page and not checked on the page itself. For the campaign side see [08-leads-messaging](08-leads-messaging.md).

**Mini apps, super-apps and marketplaces: what Meta does not document `[M]`.** No Meta page read documents a conversion location, an event rule or a landing-page-view behaviour for a mini app, a super-app or a marketplace. A search of Meta's developer index found no page matching "webview", "in-app browser" or "mini", and no developer page for Business AI campaigns. The only deep-link page, Product Deep Links, covers catalogue ads: deep links in the product feed follow the App Links specification and override what Meta's crawler gathered. Whether a Sales campaign can use such a sale as its conversion, and under which conversion location, is therefore not stated (section 5).

**What Zalo's documentation covers, as one example `[P]`.** Zalo, a Vietnamese messaging super-app, publishes a Mini App reference. Its `openWebview` function (page updated 9 November 2026, SDK 2.11.0) shows how a mini app opens a web address in a webview, optionally full screen, and its share function can share a deep link to the current mini app page (seen only in a search preview). Neither page documents a Pixel, an analytics event or a conversion event. No official Zalo page was found on a Facebook Pixel or Conversions API inside a mini app, or on short-link and UTM handling. A Google Analytics 4 helper package for mini apps exists, but who maintains it and whether it is deprecated could not be confirmed. A customer-data-platform vendor announced analytics for Zalo mini apps; that is a vendor claim seen only in a search preview, not tested. Vietnamese guides on the Pixel and the Conversions API cover websites only `[P]`.

**Dataset Quality API: how to check what arrives `[M]`.** Whatever route you use, the [**Dataset Quality API**](14-glossary.md#dataset-quality-api), which returns per dataset the health numbers Events Manager shows (2.11), is the way to check it. It reports event match quality (a score out of 10, computed in real time, from which customer-information parameters arrive, their quality and the share of events matched to a Meta account); event coverage (the 7-day average share of Pixel events that are also covered by Conversions API events sharing deduplication keys); deduplication-key feedback; data freshness; event delay (upload latency, including late events); EMQ diagnostics; and spend per event. EMQ is available only for web events; offline and store events go to a separate offline Dataset Quality API. The page says it works per dataset and does not scale for partners who manage many Pixels.

**Practical options `[I]`: test in the account.** Meta documents none of these for mini apps; they are built from the server-event rules above and each must be tested in the account before budget depends on it.

| Option | How it works | What it loses |
|---|---|---|
| Server event from the platform's backend | If the platform (or your own order system behind the mini app) can tell you an order was placed, send a Purchase with `value`, `currency`, hashed customer data and a unique `event_id` per order; choose `action_source` by where the person acted (`website` only if a real page URL and user agent exist, otherwise `other` or `chat`) | There is no browser, so no `fbp`, `fbc` or user agent unless a landing page you own captured them before the person entered the mini app; matching then rests on hashed email or phone that the platform may not share; no Pixel copy exists to deduplicate against |
| Server event through a customer data platform (CDP) | A CDP collects the order from the platform's export or webhook and forwards it through the Conversions API | Same matching limits; adds a delay and another place for the order number to be altered; only as good as the platform's data export |
| Event at the last step you own | Send an event (for example a lead or a checkout start) when the person leaves your page for the mini app or marketplace, and optimise for it | The system finds people who click through, not people who buy; the sale is not seen at all, so judge on sales counted outside Meta ([10-measurement, 2.13](10-measurement.md)) |
| Confirm the order in a chat you can connect | If the buyer is moved to Messenger or WhatsApp to confirm, use the business-messaging path above | Works only for click-to-Messenger and click-to-WhatsApp ads, and only for orders confirmed there |

Two rules apply to any server route. Give every order its own `event_id`: Meta's own example is that two purchases with different order numbers need different IDs, so they are counted separately `[M]`; and a Pixel and a server event with the same name and ID within 48 hours count as one `[M]`. For offline-type events, `order_id` is the default deduplication key, with a window of at most 7 days, and one event older than 7 days causes the whole request to be rejected `[M]` (2.14). Practical reading: send the order the day it is placed; do not wait for a daily export that may be late `[I]`.

**Decision it drives.** Whether a campaign can optimise for the real sale at all, or only for a step before it; and how to judge results when the sale is not visible to Meta.

**Common mistakes.** Assuming that a click-through to a mini app is recorded as a purchase; sending `website` as the `action_source` for an event that did not happen on a page; reusing one `event_id` for different orders; reading Meta's 11% purchase gain as a promise for any account.

Sources: F586–F604; F605–F609.

### 2.19 Signals Gateway and data pipelines

Section 2.6 compares the two Gateway products in one table. This section adds what a [**Signals Gateway**](14-glossary.md#signals-gateway) is made of, who is responsible for what, and how it is installed, maintained and removed.

**Gateway products, hosts and accounts.**

**What they are `[M]`.** "Gateway Products" is Meta's name for two products: the [**Conversions API Gateway**](14-glossary.md#conversions-api-gateway) and the Signals Gateway. An instance can be upgraded from the first to the second. A **Host** is the agency, partner, reseller or advertiser that creates and manages a Gateway Products instance. In a **Managed account**, the advertiser's data implementations are also managed by an agency, partner or reseller acting as host, and the host is given delegated admin access to the specific Meta Pixel(s) in the advertiser's Events Manager.

**Who is responsible for what `[M]`.** The host configures, monitors and troubleshoots the instance, and handles cloud service account management and billing. When the product runs on a cloud provider such as AWS, the advertiser maintains the hardware and operating system. Before onboarding an account, verify the prerequisites. The people onboarding an account, and any future account admins, need administrator access to the DNS provider (the service that holds the domain's records) for the domain the account uses to reach the Gateway.

**Allow and block lists `[M]`.** The Permitted websites list shows every domain whose events the connected Pixels have sent to the Gateway. Events from a domain set to blocked are not sent from the instance to the data destination. The "Blocked Websites list" check in 2.6 refers to this control.

**Activating a Conversions API Gateway instance `[M]`.** Meta recommends doing the initial setup in Google Chrome. The gateway organisation name should match the business name shown in the corresponding Meta Business Account, and that account must be connected during setup. After initial configuration, the final step is adding a domain to the instance.

**Facebook Login data `[M]`.** Advertisers who built Conversions API Gateway pipelines in the Signals Gateway can use Facebook Login data. Section 2.6 already says it is off by default. Where to turn it on: the admin console is a page on the advertiser's own subdomain (it can also be launched from the Signals Gateway section of the Events Manager Settings tab); in it, open Account settings in the side navigation, find Advanced matching, and turn on "Include customer Facebook Login ID for advanced matching".

**Host and account management.** A host is the agency or partner that runs the Gateway instance, and the host sets the terms of the service offered to connected businesses `[M]`. Do onboarding in Google Chrome, because some functions may fail in other browsers `[M]`.

- **How many accounts.** Meta recommends one account for one or more Pixels that are managed by the same group of people or fire on the same advertiser domain. All users of the account can then reach the Pixel through the business account `[M]`.
- **Managed account.** The host creates account users with set permissions for the advertiser's staff: administer, manage or view only `[M]`.
- **Unmanaged account.** The host creates the account and invites the business, as account admin, to onboard and connect to the instance `[M]`.
- **Updates.** Admins can turn automatic updates off with the toggle in Settings, Updates. If off, the business must update manually from the same menu `[M]`.

**Pipelines, sources and destinations.** A [**data pipeline**](14-glossary.md#data-pipeline) is the route one set of events takes inside the Signals Gateway: one or more data sources, optional filters, and one or more data destinations `[M]`. Meta's control plane API (the programming interface to set these up; its pages call write operations mutations and read operations queries) names the objects and their allowed types `[M]`:

| Object | Allowed types or key fields |
|---|---|
| Pipeline type | `META_CAPI_PIPELINE`, `GATEWAY_PIPELINE`. Connecting a Meta Pixel creates a Meta Conversions API pipeline |
| Data source type | `META_PIXEL`, `ADVERTISER_HOSTED_PIXEL`, `FILE_UPLOAD`, `UNKNOWN` |
| Data destination type | `META_CONVERSIONS_API`, `CUSTOM_HTTP_API`, `AUDIENCE_STORAGE`, `GOOGLE_BIGQUERY_API`, `UNKNOWN` |
| Pipeline fields | `pipelineName` (optional; a default is generated if omitted), `active`, `dataSources`, destinations, data filters |
| Data source fields | `pipelineId` required when creating; `name` optional when updating |
| Data destination fields | `pipelineId` required when creating; the input object itself is required; an `active` field sets whether it is active |

Read together with the table in 2.6 (Pixels connect to Gateway pipelines, not to Signals Gateway pipelines), the pages show the type is named "Conversions API Gateway pipeline" in the Create data pipeline menu; it allows only the Meta Pixel as data source and the Meta Conversions API as destination [M] ([source](https://developers.facebook.com/documentation/ads-commerce/gateway-products/conversions-api-gateway-pipeline.md)); compare the type names on your own instance `[I]`.

**Operations `[M]`.**
- Create a pipeline: returns the new pipeline's information; its `dataSources` list is expected to be empty in that response, because sources are added afterwards.
- Get a pipeline: returns it with its data sources, destinations and data filters, looked up by ID. Update changes its fields. Delete removes it and works for both pipeline types.
- Data sources: update, or delete by ID (the mutation returns that ID). A mutation generates the Gateway Pixel header code that the advertiser adds to the site header, and `updateGatewayPixelConfig` changes Signals Gateway Pixel settings.
- Data destinations: query returns a list with ID, name, type and status. For Meta's Conversions API the configuration needs `metaDatasetId` (the Pixel ID to integrate), `businessId`, and `accessToken`, which comes from Meta Business Extension (MBE) setup or is generated manually in Events Manager. `apiVersion` should hold the latest Graph API version and is not marked required. `createOB` decides whether the events routing connection with Meta is created; it defaults to true and is recommended. The update returns true or false for success. The create call returns 401 when the caller is not authorised, but the page's wording speaks of viewing event metrics rather than data routing.

**Filters `[M]`.** The filter update mutation sets which event types a pipeline blocks (`blockedEventTypes`; `filterStatus` shows whether the filter is active). A separate destination filter update sets which event types are blocked for one destination within the pipeline (`destinationFilterBlockedEventTypes`).

**Worked example `[I]`.** A shop's pipeline has two sources, its Pixel (`META_PIXEL`) and a CSV file upload (`FILE_UPLOAD`), and two destinations, Meta's Conversions API and Google BigQuery. The pipeline filter blocks PageView; the BigQuery destination filter also blocks AddToCart. If the two filters stack (the pages read do not say), the result is:

| Event | Sent to Meta | Sent to BigQuery |
|---|---|---|
| Purchase | yes | yes |
| AddToCart | yes | no |
| PageView | no | no |

**Decision it drives.** Which events reach which destination, for example keeping low-value events out of an analytics warehouse without removing them from Meta.

**Common mistakes.** Forgetting that the pipeline filter applies to every destination in it; creating a destination without `pipelineId`; using an `accessToken` that did not come from MBE setup or Events Manager.

**Control plane API: pipelines and destinations.** The control plane API sets up pipelines (a pipeline is a path from a source of events to a destination). Fields and allowed values `[M]`:

| Item | Rule |
|---|---|
| Pipeline `pixelId` | required; the Pixel ID to integrate |
| Pipeline `externalId` | required; must match `external_business_id` in the setup object |
| Custom HTTP destination `endpoint` | required URL |
| HTTP methods | GET, POST, PUT, UNKNOWN |
| Auth types | NONE, API_KEY, BASIC, CLIENT_CREDENTIALS, JSON_WEB_TOKEN, UNKNOWN |
| Where auth is added | HEADER, QUERY_PARAM, UNKNOWN |
| Delete a destination | `id` required; returns the deleted destination's ID |

**Versions, updates and the CDN.** Automatic software updates exist only from version 1.0.8 and are on by default; Automatic System Optimizations are available from version 1.11.0 and are on by default `[M]`. A CDN is enabled for Signals Gateway Pixel customers from version 1.13 `[M]`.

**Enabling the CDN by hand `[M]`.** Customers on an earlier version who do not use Cloudflare for domain management must activate it manually in AWS, and only after the instance has been upgraded from Conversions API Gateway to Signals Gateway. The fallback domain used to find the CloudFront distribution is shown on the DNS setup page. Completing the steps enables a CDN domain for static `.js` files.

**Activation, CDN and Google Tag Manager.**

- Some browsers cause errors when linking the Gateway to Meta; turn ad blockers off during setup `[M]`.
- For the CDN (content delivery network) option, the cache policy time-to-live values are 1800, 3600 and 3600, and all other cache settings stay at default `[M]`. The page does not say in the extracted line which setting each number belongs to.
- In Google Tag Manager, `eventID` must be passed: as the 4th argument for `track` and `trackCustom`, and as the 5th for `trackSingle` and `trackSingleCustom` `[M]`. This is what makes deduplication (2.10) work through the Gateway.

**Uninstalling `[M]`.**

- **Conversions API Gateway:** step 1 disconnects an onboarded Pixel from the gateway; repeat for every data source connected.
- **AWS:** start by opening the installed CloudFormation stack for the gateway.
- **Google Cloud:** run the uninstall script; it lists current gateway installations and you select the one to delete. Afterwards delete the CNAME record for the instance and the CNAME records for each account created during Data Routing setup.

**Common mistakes.** Deleting cloud resources while a Pixel is still connected; leaving CNAME records behind.

**What uninstalling deletes.** On AWS, start with the Delete button in the CloudFormation navigation bar and follow the prompts. Deleting the stack also deletes the AWS resources it created, including EC2 instances and security groups `[M]`. On Google Cloud, you confirm by typing the installation name `[M]`. Check nothing else depends on those resources first `[I]`.

Sources: F807–F809, F825–F836, F917, F918, F1002, F1073, F1074, F1086–F1129, F1146–F1167

## 3. Practitioner evidence

Practitioner sources on signals are mostly vendors that sell tracking, hosting or consent tools, plus agencies and trade press quoting Meta. Their technical rules usually restate Meta's documentation; their numbers (share of conversions lost, uplift from a server setup) are almost always unsourced and come from the seller of the fix. No independent, non-vendor measurement of the effect of the Conversions API or of match quality on cost per result was found. Read the "Conditions" column before the "What they found" column.

### 3.1 Pixel, automatic events, automatic page and product information

Evidence amounts to: trade press and vendors report two 2026 automation changes that Meta's own pages read for this knowledge base do not fully describe.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| AdExchanger, 2026-04-15 (quoting a Meta spokesperson) | Meta announced AI enrichment of Pixel data (page, product and business details); existing users get an Events Manager notice and a 30-day review, can disable it, and it does not switch back on by itself | trade press; Meta's announcement text not read | adds; the spokesperson also said existing consent frameworks and Business Tools terms still govern what can be shared |
| Aimerce (Pixel vendor), 2026-05-13 | enrichment is default-on for most existing advertisers from about 2026-05-15; special ad categories (health, finance, employment, housing) excluded; reads rendered page content ("DOM scraping") not the data layer | vendor; the date and exclusions are not confirmed by Meta | adds; unconfirmed |
| Vaizle (vendor) 2026-09-02 and Loomer 2026-09-01 | per the Help Centre as quoted, Automatic Events is enabled by default for Pixels added to a business portfolio on or after 2026-08-03; Loomer's older Pixels had it off | vendor and consultant; Meta's page read confirms only the Google Tag Manager prompt | partly agrees; default-on unconfirmed |
| Loomer, 2026 | an older "Track events automatically without code" toggle still exists next to Automatic Events and the two can be changed separately without warning | one practitioner's reading | adds |
| Vaizle, 2026 | Automatic Events do not replace the API, do not guarantee events when consent, browser limits or blockers stop the Pixel, and are not optimisation events by themselves | vendor | agrees with 2.2 and 2.6 |
| Aimerce, 2026 | Landing Page Views were affected by a Pixel reporting bug from 2026-01-06 to 2026-01-14 (fixed 2026-01-13); the share of events with `fbc` dipped slightly then recovered across 1,000+ brands | vendor; aggregated, no method; Meta has not confirmed | adds |
| Aspiration (agency blog), 2026-05-11 | Mobile landing pages should load in under 3 seconds, otherwise Meta's crawler pauses ad delivery | Opinion; no test and no source; a claim about Meta's crawler | No Meta page found says this; unverified |
| Usercentrics (vendor), reported by CustomerLabs (vendor), article dated 2025-01-09 | Adding the Signals Gateway pixel to an existing Pixel-plus-Conversions-API setup cut cost per action by 23% on average | Meta-analysis of 15 A/B experiments run May 2024 to January 2025; testers not named | No official figure for this effect; do not average it with the 13% and 17.8% figures in 2.6, which describe other groups |
| Aspiration (agency blog), 2026-05-11 | After temporarily optimising for Add to Cart or Initiate Checkout because purchase data is low, return to Purchase once the campaign gets 50 events per week | Opinion; campaigns with zero purchase conversions in the learning stage; no sample; no source | Meta states 50 conversions per week as the minimum budget coverage for value optimisation, which is a different rule; the practitioner's 50 is not from a Meta page |

Sources: F610–F629; F614–F617, F626–F629; F870–F872, F904, F912, F913

### 3.2 Conversions API: setup options and benefit claims

Evidence amounts to: vendors describe the setup options with their own products in mind, and the only quantified benefit claims are Meta's own or unsourced vendor figures.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| PPC Land and AdExchanger, 2026-04-15 | one-click API is "Meta-enabled": Meta runs the server, no cost, no ongoing maintenance, additive to other setups, aimed at advertisers with low event coverage | trade press; the audience targeting is PPC Land's framing | agrees with the comparison page on cost and code; the low-coverage targeting is unverified |
| PPC Land, 2026-04-27 | the option "went live" on this date | trade press | differs from the 2026-04-15 announcement date; unexplained |
| PPC Land reporting Meta, 2026 | 17.8% lower cost per result for one-click users against non-users | Meta's figure as reported; no method or sample | same figure as in section 2.6; one of three non-comparable claims |
| A vendor's arithmetic (2026) | at USD 100,000 a month, 17.8% lower cost per result means roughly the same results for about USD 82,000 | arithmetic on a claim, not a measurement | consistent: 100,000 × (1 − 0.178) = 82,200 `[I]` |
| IAB Europe, Oct 2025, via PPC Land | about two-thirds of advertisers reported better return on ad spend after implementing a Conversions API | industry survey covering connected TV (CTV) and the industry, not Meta-specific | adds context; not evidence about Meta |
| Trackingplan (vendor) | API alongside the Pixel recovers 60–70% of conversions, up to 95%, with a 20–50% ROAS uplift | vendor; no source named | unsupported; not usable as a benchmark |
| TrackBee (vendor) | browser pixels miss 30–60% of conversions for a typical Shopify store | vendor; unsourced | unsupported |
| Sementa (Stape partner), case dated 2024-12-09 | "up to 30% more data gain" for one brand | vendor claim; no method or control | unsupported |
| Stape (vendor) | three server-side routes: server Google Tag Manager (customisable, needs skills and cloud servers), the Meta Gateway (self-serve), direct backend; a server container serves several platforms, a gateway is a proxy for one; "one platform first" for a gateway | vendor selling gateway hosting; its hosted gateway is priced at USD 10 a month per Pixel (USD 100 for 100 Pixels) in one page and from USD 8 a month in another updated 2026-11-24 | agrees on the options; prices are the vendor's, not Meta's |
| Usercentrics (consent vendor) | its "Meta Signals Gateway" is a hosted, no-code layer joining website, CRM and offline sources; Pixel plus API leaves fragmented data with inconsistent deduplication | vendor; no data | the description differs from Meta's own definition of Signals Gateway (a self-hosted product in the business's cloud) |
| Stape (vendor) | Meta Signals Gateway needs working Meta web tracking first | vendor; Meta's page lists Pixel-based pipelines but not this prerequisite | unverified |

Sources: F183–F186, F611, F630–F642, F187, F643; F630, F643, F642.

### 3.3 Parameters, click IDs, Apple and Safari

Evidence amounts to: vendors and one consultant agree that click IDs can be lost in some Apple contexts but disagree on which contexts and from which iOS version; Apple's documentation was not read.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Aimerce, 2026-01-19 | in an iOS 26 test `fbc` and `gclid` are present in normal Safari and stripped in private or incognito mode; Facebook and Instagram in-app browsers and Android stayed stable | vendor; single test | adds to the click-ID mechanics in 2.8 |
| WorkMagic, 2025-09-15 | Link Tracking Protection strips click IDs; normal Safari has minimal impact; links from Mail or Messages may lose them; capture UTMs and click IDs on first page load and store them server-side | vendor | agrees in part; mitigation matches Meta's advice to save `fbc` early |
| DEV Community post | stripping since iOS 17 in Safari Private Browsing and links from Mail and Messages; regular browsing passes click IDs | vendor-type post; low confidence | disagrees on the version |
| SaaSHero (agency), 2026-10-24 | Link Tracking Protection strips `fbclid` in Mail, Messages and some in-app browsers; script-set cookies are capped at 7 days; if `fbclid` was not stored on the CRM contact at lead creation a later closed-won event cannot match the click | agency; the 7-day cap not checked | adds; Meta gives no cookie lifetime (section 5) |
| WorkMagic, 2025 | if `fbclid` is stripped Meta falls back to weaker signals (cookies, IP, personal data) and timing, so a conversion may still count but the link to the ad often breaks | vendor wording, "deterministic" is the vendor's term | adds an unverified mechanism |
| Stape (vendor) | the cookies are first-party when the Pixel sets them; a custom subdomain for the server container makes them first-party and improves EMQ; Stape's own parameter priority table puts click ID and Facebook Login ID in the medium tier | vendor; layout of the table was ambiguous | partly disagrees with the Help Centre tiers in 2.11 |
| Trackingplan (vendor) | normalise before hashing; keep `fbp`/`fbc` unhashed; richer keys on Purchase and Lead than on PageView; one unnamed source says hashed email alone lifts EMQ by up to 4 points | vendor; the lift is unsourced | the rules match Meta; the lift is unsupported |
| Relevant Audience (agency), 2026-10-05 | A low Event Match Quality score usually means few identifiers are sent, such as no hashed email or phone and no `fbc` or `fbp` | Opinion; no data | Part supported: Meta says send several high-priority parameters |
| Relevant Audience (agency), 2026-10-05 | For Thai customers, phone numbers must drop the leading zero and add the country code before SHA-256 hashing | Thailand; the article quotes Meta's rule and applies it | Agrees with the rule in 2.8 (remove leading zeros; always include the country code) |

Sources: F644–F652, F612, F653–F662; F653–F659, F662; F989, F990

### 3.4 Deduplication, Event Match Quality and testing

Evidence amounts to: vendors repeat Meta's event-ID rule and add audit routines; scores and bands are vendor-invented.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Trackingplan, 2026-04-30 | after a server launch, a reporting "win" can be double-counted purchases; check browser and server events are labelled as one logical event, totals not inflated; generate the event ID once per conversion on the client and pass it identically | vendor | agrees with 2.10 |
| Trackingplan | common failures: duplicate Purchase when browser, plugin and server send without a shared event ID; Purchase firing on every reload of the thank-you page; wrong value or currency; missing `content_ids`; unhashed personal data; consent state not mapped to tags | vendor | adds practical failure modes |
| Trackingplan | in its audit events were counted twice on all 10 top-ranking brands, and on one site Meta page and product events fired twice in 9 of 16 page loads | vendor; no sample period or method | unverifiable |
| SaaSHero, 2026-10-24 | when one sale is recorded online and in the CRM, send the order or invoice number as the shared event identifier; the Pixel and API need the same ID and name inside 48 hours | agency | agrees with 2.10 |
| Trackingplan | Test Events shows arrival, not completeness or deduplication; test consent-denied and high-value paths; walk the purchase funnel and compare browser and server copies | vendor | agrees; extends 2.11 |
| Stape (vendor) | EMQ is 0–10 over the last 48 hours; around 6 is normal; below 3 may be a red flag; PageView with only `fbp`, `fbc`, IP and user agent scores about 4; server-event errors lower EMQ | vendor; no data | the scale and window match Meta's Help Centre; the thresholds are the vendor's |
| Trackingplan | bands: 8.0–10.0 Excellent, 6.0–7.9 Good, 4.0–5.9 Fair, 0.0–3.9 Poor; elsewhere "below 6 poor, above 8 excellent" | vendor labels, not Meta's; scale given as 1 to 10 in one article | Meta gives 6.0 as a typical recommendation and no labels |
| A creator (YouTube) | one account's scores: page view 6.1, schedule 8.8, submit application 6.1, lead 9.3; schedule events sent email in 81% of events and IP and user agent in 100% | one account; no method | illustrates 2.11; not a benchmark |
| Vendors (Trackingplan among them) | lines such as "87% of advertisers lose up to 40% of conversions when EMQ is poor", "70% of initial setups fail deduplication", "a Shopify brand raised EMQ from 5.2 to 8.1 with a 15% lower Q4 CPA" | vendors; unsourced | unsupported |
| Angler AI (vendor) | A/B test in Ads Manager Experiments: one campaign optimising Purchase through a predictive API, one through a basic or advanced API; same budget; cost per website purchase as the metric; about two weeks | vendor; no results published | a method, not a finding |
| Tracify (vendor) | dataset A/B test: two campaigns differing only in the conversion dataset; primary metric new-customer CPA; switch if at least 10% lower; at least one week of data; about 100 conversions per campaign; budget at least 2–3 times the expected CPA; Experiments tool and manual splits need about double budget | vendor; "90% confidence by default" and "no audience overlap" are unverified | adds a testing design; see [10-measurement](10-measurement.md) |
| Analyzify (vendor), guide of 2025-05-23 | To check duplicates, compare Meta's Purchase count in Events Manager (not Ads Manager) with Shopify orders over a few complete days | Shopify stores; opinion | Partly supported: Meta says Ads Manager and Events Manager counts can differ. The Overview shows counts before deduplication (2.11), so the "processed" count is the one to compare `[I]` |
| Relevant Audience (agency), 2026-10-05 | Purchases in Events Manager over a week should roughly match orders in your own platform; large gaps suggest missing events or failed deduplication | Opinion; no test data | No Meta rule gives a tolerance |
| WeltPixel (vendor), 2026-04-06 | After setup, place a few test orders with the Meta test event code and look at the Events Manager Overview 24 hours later | Shopify stores; opinion | Meta's Test Events tab shows server events at once (2.11); the 24 hours is the author's choice |
| Analyzify (vendor), 2025-05-23 | For storefront events such as PageView, ViewContent, AddToCart and Search, generate one event ID in the browser and send that same ID with the server copy | Shopify; opinion | Consistent with the "same ID on both sides" rule in 2.10; order numbers are named only for purchases |
| Analyzify (vendor), 2025-05-23 | The Overview shows counts before deduplication, so a raw count of about twice the order count is not by itself a problem | Shopify; opinion | Part supported: the Overview shows events received before deduplication (2.11) |
| Analyzify (vendor), 2025-05-23 | Ads Manager conversions follow their own attribution settings and are not meant to match Shopify order counts; do not use them for the deduplication check | Shopify; opinion | Part supported: Meta has a separate article on why counts differ |
| Analyzify (vendor), 2025-05-23 | Common causes of a double-fired Pixel: the Shopify Facebook and Instagram channel plus a tracking app, two tracking apps, or Pixel code left in the theme | Shopify; opinion | No Meta page lists causes; consistent with the duplicate-Purchase anecdotes in section 4 |
| Relevant Audience (agency), 2026-10-05 | Deduplication on event name plus `fbp` or `external_id` works only when the browser event arrives first, and is weaker than the event-ID method | Opinion; quotes Meta in part | Agrees with 2.10 (browser first; Meta calls the alternative "fairly complex") |
| Aspiration (agency blog), 2026-05-11 | Keep EMQ above 7 out of 10 to avoid silent delivery throttling; check weekly in Events Manager and act below 7 | Opinion; agency; no sample; no source | Not supported by any Meta page; Meta says only that higher match quality gives better results |
| CustomerLabs (vendor), article updated October 2026 | Per-event EMQ targets: Purchase 8.8–9.3; InitiateCheckout and Lead 7.5–8.5; AddToCart and ViewContent 7.0–8.0; PageView 6.0–7.2 | Vendor recommendation | Not a Meta figure. Meta's AI assistant suggests 6 or above as good and 9 or above for Purchase `[A]`; the vendor's and the assistant's numbers do not agree, and Meta publishes neither |
| CustomerLabs (vendor), same article | An FAQ in the same article says Purchase EMQ should reach at least 8.5 | Same article | Contradicts the 8.8–9.3 Purchase range in the article's own summary |
| CustomerLabs (vendor), same article | Meta's "Good" rating is 6.0 or higher and "Great" is 8.0 or higher | The author's mapping of Meta's rating labels to scores | Not a platform figure; Meta's gateway pages use the labels without numbers (2.11) |
| CustomerLabs (vendor) | When EMQ drops overnight, check Events Manager diagnostics first, then recent site or GTM changes, consent tool updates and failed server events | Vendor troubleshooting order | Part supported: Meta's diagnostics tab is the first place Meta points to |
| Dundas Life (Canadian insurer), published by CustomerLabs | EMQ rose from 3 to 7 after moving to first-party, server-side tracking; audience match rate became twice the Pixel-only rate after fuller identity data was sent from the server | One customer case study published by a vendor; no period given | New; a single case, not a benchmark |
| WeltPixel (vendor), 2026-04-06 | Purchase EMQ below 6: check the parameter coverage breakdown first; the cause is usually missing email on the server event. AddToCart EMQ of 5 to 7 is normal even when well configured. Configuration changes reach the Overview EMQ number within about 24 hours | Shopify; opinion; the same article says EMQ updates in real time | The two timing claims in the article disagree; Meta says the score uses the last 48 hours of data (2.11), which makes a lag plausible `[I]` |
| Analyzify, 2025-05-23 (vendor) | if the browser sends two copies of one purchase with different IDs, both are counted | Shopify | agrees with the rule that IDs must match (2.10) |
| WeltPixel, 2026-04-06 (vendor) | `em` should be on close to 100% of Purchase events; below 90%, fixing it is usually the biggest lift | Shopify; no sample | no official threshold; opinion |
| WeltPixel, 2026-04-06 | running Shopify's native channel with a server-side integration is safe | Shopify; no sample | 2.10 warns of double routes without a shared ID; check deduplication |
| CustomerLabs, 2025-01-09 (vendor) | Dundas Life cost per lead fell 60% (top of funnel) and 67% (retargeting) after server-side tracking | one Canadian insurance case; no period | vendor case; not a controlled test |
| CustomerLabs, 2025-01-09 | Meta's 2018 test: Advanced Matching raised matched purchases about 8% | old test | not a current benchmark |
| CustomerLabs, 2025-01-09 | Safari caps JavaScript-set cookies at 7 days; since Safari 16.4 server cookies from a mismatched IP are limited; Safari 26 (September 2025) turned on Advanced Fingerprinting Protection by default | browser behaviour as restated | Meta gives no cookie lifetime for Safari (2.8); this is outside Meta's pages |
| CustomerLabs, 2025-01-09 | from January 2025 Meta restricted lower-funnel events for some sensitive categories, such as health and wellness | no scope detail | no official page in this set confirms scope |

Sources: F644–F650, F663–F670, F660, F671, F661, F672–F674; F667–F669, F675, F671, F676–F683; F936, F938, F940, F1019, F1022–F1024, F1027, F1048–F1055, F1058–F1061, F1220, F1237–F1242, F1251–F1253

### 3.5 Aggregated Event Measurement and on-device measurement

Evidence amounts to: practitioners date the web AEM simplification to May 2023, a vendor says mid-2025, and Meta's pages give no date; all reactions to the 12 November 2026 on-device change are advice to measure, not data.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Loomer and agencies, 2023-05-16 | Meta removed the AEM section and the eight-event and value-set requirements and said domain verification is no longer required; AEM "will continue to evolve" | consultants reading Meta's announcement; announcement not read | agrees with the current hub text; gives a date Meta's page lacks |
| Segwise (vendor), 2025-06 | web AEM was automated and the eight-event ranking removed in many accounts about mid-2025; the ranking still applies to iOS app campaigns and unmigrated accounts; changing event priority pauses affected ad sets for 72 hours; AEM is on by default for app install ad sets and "SKAdNetwork only" disables AEM postbacks | vendor; no Meta citation | disagrees on the date; the app-side claims are unverified |
| Segwise, a single test (Apple Custom Product Pages, one month) | AEM recorded 2,302 installs and SKAdNetwork 1,071 | anecdote; no spend or design | not evidence of a general effect |
| DEPT (agency), 2023 | AEM, introduced in 2021, cut tracked events sharply, especially in Nordic markets | agency account; no figures | historical |
| PPC Land, 2026-10-27, reporting a Meta notice | the on-device setting is on by default for datasets already sending events (Pixel or API); turn off in each dataset's settings; measurement starts 2026-11-12 | trade press | agrees with Meta's page except the date, which Meta's page lacks |
| MetricMaven, 2026-10-19 | the attribution window and model do not change; record a baseline before 2026-11-12, track the ratio of platform conversions to backend orders, run a holdout before crediting lift to Meta | practitioner; advice only | the first point matches Meta; the testing advice is a suggestion |
| Loomer, 2026-10 | no reason to switch it off; judge only after it has run | opinion | not evidence |
| Stape and Aimerce (vendors), 2026 | reported CPA may fall and ROAS rise with no change in real sales; do not opt out by default; export Meta-attributed purchases beside paid orders by day; keep the API on; opt out only if numbers stop reconciling; Meta does not document how the device match interacts with server events | vendors | consistent with 2.13's "what follows" |
| Captain Compliance, 2026-10-18 | four open questions: opt-out handling, what the on-device code reads, which identifier links a conversion to a campaign, sensitive sectors | question list | same gaps as section 5 |

Sources: F480–F487, F684–F686, F461–F464, F687–F690, F465–F468, F488, F493–F498, F469, F470; F438–F440.

### 3.6 Offline and CRM events

Evidence amounts to: agencies describe operational routines for uploads; none gives results; two offline claims conflict with Meta's windows.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| SaaSHero (agency), 2026-10-24 | Meta optimises on form fills unless the click is joined to CRM outcomes; send daily and at least 12 times in any 14-day period; most failed uploads still return a success response, so monitor offline quality score and volume, not the response; the Ads Manager offline column will not equal the rows uploaded | agency; recommendations | agrees with the Meta timing guidance; the 12-in-14 figure is the agency's |
| SaaSHero | with few closed deals a month, optimise to an earlier stage (for example sales-qualified) and send closed-won for value reporting | agency; recommendation | consistent with Meta's 200-leads fit criterion |
| DEV Community post | offline `event_time` within 7 days for most events, "up to 90 days for qualified leads"; rejected events give no email and appear only in diagnostics; an audit found 84% of signups fraudulent | vendor-type post; single audit, method not shown | the 90-day figure conflicts with Meta's 62-day window and has no Meta source |
| SaaSHero | offline conversions get a 0–10 data quality score with bands 8–10 high, 4–7 medium, 0–3 low and EMQ is not calculated for offline | agency | the 0–10 composite exists in Meta's beta page; the bands are not Meta's (Meta mentions only 8.5 for omnichannel ads) |
| Creators (YouTube) | send only qualified leads back through the API, filter at form level; a workflow tool fires the event on a stage change; one creator enters a purchase value per won job (example USD 5,000); run "maximise leads" in month 1, then "qualified leads" in months 2–3 | creators' own funnels; no data | illustrations of 2.14 |
| Make blog, Zapier, a Meta case study | 21%, about 9.5% and 8% lower cost per qualified lead in different cases | vendor snippets; the 21% and 9.5% are on Meta's Help page "About performance goals for lead ads" (undated, no method; see 08); not independent | Meta claim without method; the 8% is unsupported |
| CustomerLabs (vendor), 2025-01-09 | A test found Conversions API for CRM with Conversion Leads optimisation gave a 21% lower cost per quality lead than standard Leads campaigns across 1,031 advertisers | Test source and period not named | 2.14 already lists a 21% figure from other sources; the 1,031-advertiser count is new and unverified |
| Relevant Audience (agency), 2026-10-05 | Meta recommends sending Conversions API events as soon as they occur, ideally within an hour, rather than in a daily batch | Quotes Meta; no test data | 2.14 says Meta recommends real-time or daily uploads for offline events; the hour figure applies to the API in general |

Sources: F691–F694, F659, F695–F700, F673, F701, F674, F702–F704, F662, F705–F718; F719; F1084, F1085

### 3.7 Consent, Limited Data Use, EU model and court items

Evidence amounts to: vendors describe how consent and the US-state flag behave in practice; court and regulator items reached us only as press or advocacy reports.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| AuditSocials (vendor) | LDU is carried per event; a flagged event is excluded from building custom audiences and lookalike sources but still counts for conversion measurement and statistical modelling; with self-control, LDU must match across Pixel and API or a server event can override a browser restriction | vendor; needs official check | the effect on reporting differs from Meta's statement that measurement is limited; Meta does not state whether flagged conversions count |
| Wpromote (agency), 2022-12-22 | LDU launched in July 2020 for California with auto and manual detection; if a consent pop-up already stops opted-out users from sending data, the flag is unlikely to be needed | agency; historical | superseded in states list; the second point is advice |
| WeltPixel (vendor) | the API has no consent field; an `opt_out` parameter demotes an event to attribution only; LDU lists 14 states | vendor; Meta's parameter lists show no `opt_out` | disagrees with Meta's 13 plus Rhode Island |
| WeltPixel, citing Didomi 2026 (2025 data) | European consent rates 75.1% (Western Europe) to 89.3% (Eastern Europe); opt-in rates 55.7%–67.6%; no-choice rates 21.7%–27.4%; an 80% consent rate can mean browser pixels run on about 56% of EU traffic | secondhand; Didomi not read; the 56% is an illustration | quantifies the consent gap in 2.15; unverified |
| Shopify-side vendors | on Shopify the default consent state (accept or reject when a visitor never answers the banner) decides whether events fire; the Customer Privacy API's `marketingAllowed()` returns true or false | vendors | adds platform behaviour |
| Dresden Higher Regional Court, reported 2026-02-03 | awarded four users EUR 1,500 each over Meta's Business Tools and barred Meta from collecting their data on third-party sites and apps; reported that operators who embed the tools may share GDPR liability | secondhand; court text not checked | adds legal context; see [13-policy-privacy](13-policy-privacy.md) |
| European Commission, December 2025, and BEUC (the European consumer organisation), 2026-03-17 | the Commission accepted Meta's revised EU option as an "effective choice" while monitoring; BEUC says the model rolled out in January 2026 still breaches the Digital Markets Act (DMA), the General Data Protection Regulation (GDPR) and the Unfair Commercial Practices Directive (UCPD) | trade press (The Current) and an advocacy group | two dated positions; no ruling |
| Reported Meta DMA compliance report, March 2026 | a segment of EU users choosing less personalised ads gave about a 90% reduction in data signals used for targeting | secondhand; report not read | the only quantified signal effect of the EU option; unverified |
| Researchers, June 2025 | Meta's Pixel script sent packets to localhost ports on Android despite Incognito Mode and permissions; reported stopped | secondhand | adds; not a claim about advertiser results |

Sources: F720–F723, F655, F724–F734, F643, F576, F735–F745.

## 4. Field hypotheses (untested)

Each row is a hypothesis to test, not advice. `[S]` rows come from social posts and creator videos without disclosed data; `[A]` rows are answers from an AI assistant that no Meta page read for this knowledge base confirms.

### 4.1 Social posts and creator videos `[S]`

| Who and when | Claim | How to test | Relation to Meta's statements |
|---|---|---|---|
| Named agency practitioner, X post, 2025-12-03 | Meta's codeless Event Setup Tool can make events over-fire on top of core e-commerce tracking; its events cannot send event parameters or use the API; they carry a custom parameter `cs_est` visible in Chrome Pixel Helper; to remove them: Events Manager → Settings → Event Setup Tool, enter the domain, "All Events On The Site" tab | open the site with Meta Ads Data Advisor, fire a test purchase, count events per action and look for `cs_est`; compare counts in Overview | Meta's automatic and codeless events are deduplicated against manual ones (2.2); the over-firing and `cs_est` claims are not in any Meta page read |
| Merchant thread (Shopify community), screenshots | an active codeless rule for Purchase sat in the Signals configuration; Meta Support closed the case saying the Pixel code was modified | review the Event Setup Tool domain list and the codeless rules | unverified by Meta |
| Brett Fish (agency practitioner), X, 2026-04-16 | guesses that one-click API takes Pixel data and mirrors it through an API connection | compare event counts and Connection Method in Overview before and after enabling it | Meta's comparison page says one-click sends events alongside the Pixel with automatic deduplication; the mechanism is not published |
| Brett Fish, X, 2025-02-27 (early look, "may be outdated") | the Signals Gateway needs deduplication between itself, the Pixel and the API except on the Shopify route, where he says it is automatic | on a Shopify store, compare the Purchase events of one order across sources | Meta's Gateway pages say the Gateway creates `event_id` automatically; the Shopify-route claim is unconfirmed |
| Shopify community posters, 2025-03 and 2025-04 | the native Facebook & Instagram app plus an unconfigured API causes duplicate Purchase events (one thread: 325 purchases in 7 days against 190 in Shopify); an old hard-coded Pixel or a parallel tracking app is the likelier cause than the event ID; diagnose by inspecting one order's events: two browser events suggest a second Pixel; one browser and one server event with different IDs suggest pairing failed | follow the one-order inspection in Test Events and the dataset Overview | consistent with 2.10; the platform behaviour is anecdotal and conflicts with the Gateway claim above |
| Shopify posters, 2026 (cutoff 26 August) | Meta reported fewer Purchase events than Shopify orders after that date, normal Shopify counts; Meta does not backfill events lost during a gap; reconnecting the API blindly can create duplicates; one reply says stores whose browser Pixel lived in Additional Scripts lost it | compare Purchase events in Events Manager before and after the date against store orders | Meta's pages do not mention backfilling; see section 5 |
| Zach Stuck, X, 2020-10-05 | setting up the Shopify and Facebook integration disables some Pixel automatic advanced matching fields | check the parameters shown in the dataset's advanced matching settings | dated 2020; may not apply now |
| Creator (YouTube) | Meta automatically deduplicates matching browser and API events with the same event ID | test as in 2.10 | agrees with Meta |
| Creator (YouTube) | if event ID matching fails, Meta falls back to external ID and `fbp` | send a deliberate mismatch in a test and read the Deduplication tab | Meta documents the `fbp`/`external_id` method as separate, browser-first only, not an automatic fallback |
| Creator (YouTube) | a high EMQ helps Meta match users and find similar converters without lookalike audiences; EMQ below 4 or 5 means hashed data mapping is failing | compare cost per result before and after raising EMQ, holding other settings fixed | no Meta page states either; the first is an opinion without data and the thresholds are not Meta's |
| Creator (YouTube) | Meta says it has "over 65,000 data points per user" used for broad targeting | none; a figure that is unverified | not on any Meta page read |
| Creator (YouTube) | server-side tracking still sends events when a browser extension blocks the Pixel | install a blocker and compare browser and server counts for a test purchase | consistent with Meta's statement that blockers can lose browser events (2.6) |
| Creator (YouTube; Stape-based test) | enabling advanced matching on the Pixel tag adds user data from earlier sessions to events | inspect parameters on a second visit | not documented by Meta |
| Creator (YouTube) | CAPI began because of Apple's 2021 iOS 14 changes; a practitioner dates browser restrictions to about 2019–2020 | none; history only | no Meta page read gives a history |
| Threads post, 2026-10-17 | the 12 November 2026 changes include a Pixel feature that recovers conversions never reaching Meta, measured on the device with information the customer already shares | see 2.13's baseline-and-ratio check | matches Meta's page in outline; the "never reaching Meta" wording is the poster's |
| Social post, 2023 history | AEM was first modelled on Apple's Private Click Measurement; some third-party tools could send IP address and user agent with AEM events | none; history only | no Meta source |
| Seufert, 2026-04-23 | Meta's April 2026 Pixel and API automation is an effort to expand Meta's optimisation into advertisers' own properties | none; opinion | not a Meta statement |
| Merchant reply | Meta counts view-through conversions that Shopify never records, so counts never match exactly | compare Meta's attribution breakdown to store orders; see [10-measurement](10-measurement.md) | consistent with Meta counting view-through (10) |
| Video "Meta CAPI Event Match Quality: How to Improve Your EMQ Score" (date not given) | Adding `fbc`, `fbp` and `external_id` pushes EMQ above 7. Email alone gives 5 to 7; email plus phone gives 7 to 9 | Change one parameter at a time and read the Event matching tab after the 48-hour window | Meta says several high-priority parameters help; it gives no score bands for combinations |
| Same video | An EMQ of 6 causes campaign throttling in competitive auctions; below 7 costs priority in Meta ad auctions | Hard to test directly; compare delivery of two similar ad sets with different EMQ only if you can hold everything else equal | Meta publishes no such threshold; its pages say only that matched events are used for optimisation and higher quality helps |
| Video "How to Set Up Conversion API for Facebook Ads (2026)" | EMQ above 8 improves attribution and optimisation; below 4 or 5 signals missing hashed parameters | Read the parameter breakdown for the event | Meta says higher helps; no thresholds |
| Video "Event Match Quality on Meta Ads - What Media Buyers Should Know" | Sending empty customer parameters on upper-funnel events (PageView, AddToCart) misleads Meta's tracking | Compare Diagnostics before and after removing empty fields | Part supported: Meta's diagnostics flag a large share of events carrying one repeated placeholder email or phone value (2.11) |
| Video "Meta Conversion API Deduplication: Fix Meta Event Deduplication" (date not given) | Generate the event ID once in the GTM web container and pass it to the server through GA4 parameters | Send a test purchase and read Test Events for both copies | No Meta page read describes this route |
| Same video | Event name must match exactly including capitalisation; event ID must be the same string, format and case; a case difference stops deduplication | Send two test events that differ only in case and read the deduplication rate | 2.10 says the case rule is not stated and advises identical names; consistent with that advice, but Meta states no case rule |
| Same video | Events Manager shows a duplicated badge on purchase events when deduplication works | Look for the badge | 2.10 names the Event Deduplication tab; no badge is described by Meta pages read |
| Video "How to Set Up Conversion API for Facebook Ads (2026)" | If the event ID fails, the external ID and browser cookie ID act as fallback identifiers | Break the event ID on a test and check the count | Meta's pages describe the `fbp` or `external_id` method as a separate method, not as an automatic fallback; 2.10 keeps the fallback claim unverified |
| Partner-access video (via NotebookLM) | offline event sets can be shared with partners for integrations such as Shopify point-of-sale | share one set with a test partner | 2.5 covers dataset sharing; offline-set sharing not stated |
| Agency-access video | business portfolio asset sharing lets you share Pixels and datasets with agencies | check the sharing screen | agrees with 2.5 |
| Invite-team video | Pixels and datasets can be assigned as portfolio assets when inviting people | invite a test user | agrees with 2.5 |

Sources: F746–F763; F764–F771; F772–F776, F746, F777–F787, F762; F788, F709; F991, F992, F1064, F1065, F1067–F1070, F1029, F1031–F1033, F1036, F1037, F1254–F1256

### 4.2 AI assistant answers `[A]`

| Who and when | Claim | How to test | Relation to Meta's statements |
|---|---|---|---|
| Meta's business AI assistant, 2026-11-30 | deduplication keys on event name and event ID; first received is kept; 48-hour window | as in 2.10 | agrees with Meta's pages |
| Same | if event ID matching fails Meta falls back to external ID and `fbp` | as above | not documented; documentation says the methods are separate |
| Same | event coverage is the share of Pixel events also sent through the API with matching deduplication keys, with 75% recommended | compare with the Event coverage tab | Meta's tab defines it as API events against unique Pixel browser events |
| Same | for Purchase EMQ should reach 9 or above and 6 or higher is good for upper-funnel events | track cost per result against EMQ over time in your own account | the Help Centre gives no target; developer pages say 6.0 typically |
| Same | standard events are preferred over custom ones because Meta's system predicts them better across businesses | run an ad set optimised on a standard event and one on a custom conversion with the same trigger, compare cost per result | no Meta page read says so |
| Same | custom events need added code, have no fixed limit and do not automatically support Advantage+ catalogue ads | check the catalogue's event requirements | only the custom-conversion facts in 2.4 are confirmed |
| Same | a dataset is the container and the Pixel one source; Meta is moving signal management to datasets | in Events Manager check where the Pixel appears | consistent with 2.5; the "moving" direction is not stated by Meta pages read |
| Same | "Signals Gateway" is not a standard Meta product name | none | wrong: Meta's own Gateway pages define it (2.6) |
| Same | the on-device setting began in 2021, is available to Pixel advertisers with a verified domain, and is on by default for new Pixels only | read the setting in Events Manager | wrong or unsupported: Meta's page gives no date and requires the Pixel on the page and a login (2.13); the assistant itself said it found no article |
| Same | modelled conversions are estimates Meta creates when it cannot observe a conversion, included in reported counts and fed back to delivery | none available to an advertiser | Meta's estimated-metrics page defines them in general terms `[M]`; the "fed back to delivery" part is `[A]` only (section 5) |
| Same | Pixel AI enrichment identifies page information in the HTML in addition to schema.org or Open Graph; is on by default and reviewable under Events Manager → Data sources → Settings; is used to build a catalogue when no feed exists and to create custom conversions | read the setting; compare events before and after | not on any Meta page read; the catalogue and custom-conversion uses are unconfirmed |
| Same | missing `fbc` removes the direct link between a website action and an ad click; `fbp` alone is usable but `fbc` adds much stronger matching | compare match rates on events with and without `fbc` | consistent in spirit with the High tier for click ID (2.11); the wording is not Meta's |
| Same | events are accepted up to 7 days after occurring for web, app and offline | as in 2.14 | conflates two rules: 7 days for `event_time`, 62 days for `physical_store` uploads |
| Meta AI (Help Centre wording quoted) | After May 2025 the standalone Offline Conversions API can no longer upload events to offline event sets | Check your Events Manager offline event sets | Agrees with 2.14 |
| Meta AI | Meta recommends datasets instead of offline event sets; existing offline event sets can be converted in Events Manager | Look for a convert option on an offline event set | Not covered in 2.14 as a conversion route |
| Meta AI | Offline events with the same event time are counted as duplicates and skipped on upload | Upload two test rows differing only in other fields | Simplification: 2.14 lists event time among several key fields (dataset ID, event name, item number, order ID or customer information) |
| Meta AI | The 8-event ranking no longer applies, including to iOS app campaigns and accounts that have not migrated; value optimisation no longer needs value sets | Open the Aggregated Event Measurement tab | Agrees with the reading of the AEM hub in 2.12; the cited page was not verified |
| Meta AI | Meta recommends consent gating for the Pixel and the Conversions API; one-click setup is Meta's hosted Conversions API option, and it can run alongside a direct server connection only with deduplication | Read consent settings; check the deduplication tab | Agrees in direction with 2.6 and 2.15 |
| Meta AI (Help Centre article cited) | "Automatically include more detailed page and product info" is on by default for eligible Pixels, and can be turned on or off with a toggle in Events Manager under the Pixel's Settings | Open the Pixel's Settings in Events Manager and read the toggle | Agrees with the trade-press reading in 2.15 that existing Pixels were switched on after a notice; 2.2 gives a different path for automatic events, so the navigation is unconfirmed |
| Meta AI | Help Centre lists `content_ids` or `contents` as required for product media ads, and does not list `content_type` | Check the required-events page | Agrees with the table of events and parameters in 2.3 |
| Meta AI answer | an offline event with invalid fields still uploads; Meta skips those fields | upload one test row with a bad field and check the dataset | section 5 notes that sources disagree on batches; unresolved |
| Meta AI answer | Automatic Events are not on by default for all Pixels; the question appears on a screen after setup and can be declined | create a Pixel and note the screens | 2.2 reports a default for Pixels added from 2026-08-03; scope differs |
| Meta AI answer | tab removal and no-ranking change apply once an account has access, not after manual migration | compare two accounts | not confirmed by an official page |
| Meta AI answer | one-click setup goes to advertisers with a Pixel and no partner integration such as Shopify or WooCommerce | check eligibility in Events Manager | partly matches the one-click description in 2.6 |

Sources: F789–F801; F499, F500, F580, F581, F802, F501, F803, F804, F801; F818–F820, F868, F869, F911, F934, F935, F1012–F1014, F1083, F1215–F1219

## 5. What is not known

**What Meta does not publish (as far as the pages read show).**
- How Event Match Quality is weighted beyond "quality of customer information" and "share matched"; the rating labels and a target for the Help Centre version; the Events Manager display and the Help Centre scale (0 to 10) were not observed (a developer page states 1 to 10 for web events and where to read it, 2.11).
- The weighting of the offline composite score (2.11).
- The method and calibration of modelled conversions (Meta defines them only in general terms).
- How long `_fbp` and `_fbc` persist in Safari and other browsers; the lifetime of `external_id` and `fbp` matches ("periodic" and "expires").
- How deduplication behaves with three or more sources (Pixel, API and a partner or Gateway).
- Which advertisers are offered the one-click Conversions API, and whether it can be combined with a partner or direct integration; the full partner list and eligibility.
- Meta's own public text for "Automatically include more detailed page and product info" (Meta's Pixel settings screen describes the toggle, 2.2; still unknown: activation date, exclusions, list of fields, data flow); whether Automatic Events are on by default for all new and existing Pixels; the label of the automatic-configuration toggle in Events Manager.
- On-device measurement: the start date on a Meta page (trade press says 12 November 2026); whether purchase value and currency are transmitted; which browsers and operating systems are covered, and whether it runs in-app, in-browser or both; how it interacts with server events and deduplication; whether visitors who declined consent are excluded; which identifier links a match to a campaign; whether sensitive sectors are treated differently; whether recovered conversions feed bidding, delivery or value optimisation or only reporting.
- Whether flagged Limited Data Use conversions still appear in reporting; whether a server event can override a browser LDU restriction.
- The error codes of the API's troubleshooting page; what `lead_event_source` means; whether `madid` is hashed in all channels (one page lists it without a note, the offline page says it is not hashed).
- Whether Meta backfills events lost during a tracking gap (posters say no; no Meta page says either way).
- The effect of the EU less-personalised option on signals or conversions: no measured figures found; the Commission's current position on Meta's revised model (its page was not read); Meta's own March 2026 DMA report; the Dresden judgment text.
- Independent (non-vendor) measurement of the effect of the Conversions API, one-click setup or higher EMQ on cost per result.
- Meta's consent guide linked from the Business Tools terms and the prohibited-information article were not read; the consent rules for the API in each market are not stated beyond the general requirement.
- Whether a Sales campaign can use a sale completed in a mini app, super-app or marketplace as its conversion, under which conversion location, and how Meta treats landing page views for non-web destinations (no Meta page read documents any of these); whether a Zalo mini app can send Pixel or Conversions API events at all (Zalo's documentation read does not say); and which of the two Meta statements on `action_source` and optimisation applies to `other`, `chat` and `system_generated`.
- Which changes happened after 1 December 2026: most pages carry no change date, so the Added table in section 8 cannot say. No fact found mentions renamed products.
- AppendAttribution: the 48-hour limit after the original event and the 7-day limit for `original_event_data.event_time` appear on one page and are not reconciled. Meta's reference page says `original_event_data.event_name` is the field used to match it against events sent by the Pixel, App Events API or SDK; events with the same name sent within 48 hours are matched and only the first is counted; and `event_id` must uniquely identify the AppendAttribution event [M] ([source](https://developers.facebook.com/documentation/ads-commerce/conversions-api/guides/append-attribution/reference.md)); how this squares with the original event's `event_id` is still unclear. What Meta does with the passed-back attribution is not stated.
- Parameter Builder: what the appendix at the end of `fbc` and `fbp` contains and whether it can be absent; the `fbi` cookie (key `_fbi`) holds the IP address from the `getIpFn` function, is saved only when `getIpFn` is supplied, and is read back with `getClientIpAddress()` and sent as `client_ip_address` [M] ([source](https://developers.facebook.com/documentation/ads-commerce/conversions-api/parameter-builder-library/workflow-and-examples.md)); any other use is not stated.
- Value signals: one Meta page says values can go through the Pixel, the Conversions API or both; another says the Conversions API is required. The profit formula behind `net_revenue` is not given.
- Landing page view: the number of weekly conversions that counts as "too few".
- Datasets: what decides whether an account has the new dataset experience; a pixel event rule created by `ads_pixel_event_create` starts inactive and must be activated separately, and `ads_pixel_event_update` activates or deactivates it [M] ([source](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-tools-signals-and-datasets.md)); other details of the rule are not stated.
- Event Match Quality: no Meta page gives a per-event target or a throttling threshold; the developer pages say 1 to 10 and the Help Centre 0 to 10; the vendor and assistant figures disagree. Meta AI could not confirm that "Measure conversions on customer devices" is on by default from 12 November 2026 with EU and UK exclusions `[A]`; Meta Help pages state the setting is on by default for eligible pixels, can be turned off, and should be kept on to see more conversions in campaign reporting [M] ([source](https://www.facebook.com/business/help/4237575203200036); [source](https://www.facebook.com/business/help/2192875204996675)), but they do not confirm the 12 November 2026 date or the EU and UK exclusions.
- CRM: how a "CRM quality score" is computed (the page says only that it is measured over 24–48 hours).
- Signals Gateway: the pipeline type matching "Gateway pipelines" in 2.6 is named "Conversions API Gateway pipeline" in the Create data pipeline menu and allows only the Meta Pixel as source and the Meta Conversions API as destination [M] ([source](https://developers.facebook.com/documentation/ads-commerce/gateway-products/conversions-api-gateway-pipeline.md)); whether pipeline and destination filters stack; the remaining AWS uninstall steps; the odd 401 wording on the destination page; Meta says the Google Tag Manager steps may be out of date.
- "Activity from other businesses": Meta's own page was not read; the rollout facts come from one trade-press article whose date and content do not match.
- Which setting each of the three cache TTL numbers (1800, 3600, 3600) belongs to.
- The name of the browser-extension setup tool, and which platforms beyond Shopify it will support.
- Whether AppendAttribution shares must add up to 1.
- Whether an invalid field in an offline upload is skipped or the batch is rejected; sources conflict.
- The scope of the January 2025 restriction on lower-funnel events for sensitive categories: Meta's page says data source categories with additional restrictions can trigger up to three restriction types (core setup, which restricts custom parameters and parts of URLs after the domain; restriction on certain standard events, which restricts specific mid- and lower-funnel events; and full restrictions, which block sharing of all events in specific regions or all regions), country-specific, region-specific or global [M] ([source](https://www.facebook.com/business/help/511197658391698)); the page does not tie these to January 2025 or list the events.

**Unresolved conflicts between Meta's own pages (both versions are given; check the live page).**
- Event Match Quality scale: 0 to 10 (Help Centre) versus 1 to 10 (developer pages); target 6.0 or higher (developer) versus none (Help Centre) versus "Good or Great" (Gateway).
- Which parameters matter most: the Help Centre tiers versus the 2026 best-practice page (first name Low versus a key parameter).
- Invalid events in a batch: valid events accepted (general API page) versus the whole batch discarded (CRM guide); likely endpoint-specific.
- Test events: kept and used (Using the API) versus "may get discarded" if they match no account (best-practice page).
- Whether every `action_source` enables optimisation (general pages) or all except `physical_store` (the attribution-append reference).
- The actual status of the standalone Offline Conversions API after May 2025 (a Help Centre page says it will be discontinued in May 2025 and that existing users may continue unless they need to create datasets, 2.14).
- The Gateway's exact price: the Help Centre says from about USD 30 a month and "AWS or GCP"; the developer page says the cost is lower than a manual integration, names AWS EKS, AWS ECS Express or GCP in an account the business owns, and gives no price (2.6).
- The date of the one-click API launch: 2026-04-15 (announcement) versus 2026-04-27 ("went live", PPC Land).
- Event coverage denominator: total events sent (one best-practice page) versus API events against unique Pixel browser events (the tab).
- Conversion Leads: Instant Forms only versus Instant Forms or website forms; learning time 2–4 weeks versus 1–2 months.
- Whether the web 8-event figure and value-set requirement in "About value sets" still apply; the hub says no, and Meta's pages give no removal date.
- SDK handling of `client_ip_address`: the PHP and Node.js samples fill it, the other languages say the developer must set it, and the Parameter Builder lists IP as coming soon for Java, Python and Ruby.
- Click-ID stripping on Apple devices: sources disagree on iOS version (17 or 26) and on Mail and Messages; Apple's documentation was not read.
- When the six-issue expansion of EMQ diagnostics was added: a developer page dates EMQ diagnostics to 28 May 2025 and value diagnostics and event delay to September 2026; only a third-party post dates the six-issue expansion to September 2026 (2.11).
- The EU model: the Commission's December 2025 position and BEUC's March 2026 objection stand side by side; this module does not settle it.

**Items waiting for verification.** The standard-event list is dated 2024-07-16 and no newer Meta event list was read. The Help Centre sub-articles on AEM event slots, priority and domains were unreadable. Whether the eight-event ranking still applies to iOS app campaigns and unmigrated accounts rests on one vendor. Where the on-device toggle sits (Pixel settings, "Meta pixel settings") was not observed in the product.

## 6. Check yourself

1. **Why can a business with a perfect ad and a good audience still get poor delivery if its conversion data is incomplete?** Answer: the estimated action rate draws on off-Meta behaviour that businesses share, and results and learning depend on events Meta receives and can match; a missing or unmatched event looks as if it never happened, so the prediction learns from a distorted picture and the ad set can fail to reach the roughly 50 results needed to leave learning (2.1).
2. **A shop sends Purchase from the Pixel with `eventID` "A17" and from the server with `event_id` "a17" five seconds later. What does Meta do, and what do you check?** Answer: the keys are compared as sent and may not match (case is not addressed by Meta's pages, so assume they must be identical), so the purchase may be counted twice; check the Event Deduplication tab and Test Events, and use one ID generated once and passed to both sides (2.10).
3. **Why must `fbc` not be lowercased or `fbp` hashed, while email must be lowercased before hashing?** Answer: `fbc` and `fbp` are identifiers Meta issued and checks as they are (case-sensitive for `fbclid`); email is contact information Meta accepts only hashed and matches by comparing hashes, which are identical only if the normalised input is identical (2.8).
4. **The Pixel records 1,200 unique Purchase events in a week and the API sends 840 of them. Is coverage acceptable?** Answer: 840 ÷ 1,200 = 70%, below Meta's 75% target. It says server events cover 70% of browser events; it does not tell you whether they were correctly paired (2.11).
5. **An ad set needs about 50 results a week. Your Pixel misses 30% of purchases. At how many true purchases a week does Meta start seeing at least 50?** Answer: 50 ÷ 0.70 ≈ 71.4, so about 72 true purchases a week, if the missed events are never recovered and learning counts only received events (an inference) (2.1).
6. **Which of the four setup options would you choose for a shop on Shopify that has no developers, and what must you still check?** Answer: Meta recommends a partner integration when an e-commerce partner that supports the API exists; you still check deduplication and event coverage because anecdotes report duplicates on some platform routes (2.6, 2.10, section 4).
7. **A server event is sent 10 days after the conversion. What happens, and why?** Answer: for web and app events through the API the maximum delay for attribution is 7 days and `event_time` older than 7 days fails the whole request; Meta's own guidance is to send in real time or within an hour (2.7, 2.9).
8. **After 12 November 2026 reported conversions rise 8% while store orders are flat. What is the most likely reading, and what do you do?** Answer: the on-device setting changes which conversions Meta can measure without changing how they are credited, so reported conversions can rise without more sales; compare the ratio of reported conversions to backend orders against a baseline, and run a holdout test before crediting the rise to performance; the testing advice is practitioners', not Meta's (2.13, 3.5).
9. **What is the difference between Limited Data Use and consent?** Answer: consent is the lawful basis and the visitor's permission to be tracked and to share data with Meta at all; LDU is a flag on events that are sent, telling Meta to process them as a service provider or processor under US state rules with restricted uses (2.15).
10. **What does the removal of the eight-event limit mean for a website advertiser in late 2026?** Answer: nothing to configure for web conversion optimisation; no AEM tab; value sets not needed for value optimisation; domain verification not needed for event configuration, though Meta's pages are not fully consistent and still mention 8 and 63 on the value-sets page (2.12).
11. **Which server-library call should new Parameter Builder users call, and what is available only through it?** Answer: `processRequestFromContext`; the older `processRequest` is deprecated, and `event_source_url` is available only through the new call (2.8).
12. **Why must a Purchase event's `currency` be right when you send `net_revenue`?** Answer: there is no separate currency field for `net_revenue`; the Purchase event's `currency` applies to both `value` and `net_revenue`, so both numbers must be in the same currency (2.3).
13. **What weekly conversion volumes and minimum length does Meta state for a first value-optimisation test?** Answer: aim for at least 50 conversions a week, or 100 or more for predicted lifetime value and profit value; run the first test for at least three weeks, because peak performance is typically reached after about two weeks (2.3).
14. **How late can an AppendAttribution event arrive, and what must its `event_name` be?** Answer: it must reach Meta less than 48 hours after the original event, and its `event_name` must be exactly `AppendAttribution`; any `original_event_data.event_time` more than 7 days old makes Meta return an error for the whole request (2.7).
15. **When you add a Signals Gateway Pixel tag in Google Tag Manager, where does the Event ID go, and which tags need it?** Answer: in More Settings, in the Event ID section, using the `{{Event ID}}` variable; both the new Signals Gateway Pixel tag and each existing Meta Pixel tag need it so that Meta can deduplicate (2.10).
16. **Does Meta publish an Event Match Quality target for each event?** Answer: no; Meta's only backed anchors are the 6.0 recommendation and the statement that higher match quality gives better results; per-event bands come from vendors, and an assistant's answer is not a Meta page (2.11).

## 7. Connects to

- [03-campaign-structure](03-campaign-structure.md): the number of optimisation events an ad set receives decides how many ad sets a budget can support; the event arithmetic in 2.1 feeds consolidation decisions.
- [04-bidding-budget](04-bidding-budget.md): `value` and `currency` make value optimisation and ROAS goals possible; late or missing values limit those strategies; profit values (`net_revenue`) and the conditions Meta states for value optimisation are in 2.3.
- [05-audiences](05-audiences.md): website custom audiences, `external_id` audiences and lookalikes are built from the events and identifiers in 2.3 and 2.8.
- [07-catalog-commerce](07-catalog-commerce.md): `content_ids`, `contents` and `content_type` drive catalogue matching; the Pixel or SDK must be connected to the catalogue.
- [08-leads-messaging](08-leads-messaging.md): CRM events, Lead IDs and Conversion Leads (2.14) are the signal side of lead campaigns; messaging events use `business_messaging`.
- [09-app](09-app.md): app events through the API, `advertiser_tracking_enabled`, SKAdNetwork and AEM (2.7, 2.12).
- [10-measurement](10-measurement.md): attribution windows, modelled and incremental results, and why Meta and your store disagree depend on how events are matched, deduplicated and consented (2.13, 2.15, 2.16); the retired Facebook Attribution tool and why Ads Manager and Events Manager counts differ are covered there too.
- [11-diagnostics](11-diagnostics.md): the signal-health checklist (2.17) is the first step when results look wrong.
- [13-policy-privacy](13-policy-privacy.md): sensitive data, data-source restrictions, LDU, consent and the EU model are expanded there.
- [14-glossary](14-glossary.md): definitions of the Parameter Builder, Signals Gateway, data pipeline, AppendAttribution and Conversions API Gateway entries.

## 8. Changelog

What changed in this module after its first check, newest first. A statement the module no longer makes is listed with what replaced it, the date of the page reading that replaced it and its source (F numbers are resolved in `research/source-maps/02-signals.json`).

### 2026-12-05: later platform pages

**Statements replaced**

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| 2.3 | "The server side adds `net_revenue`" (the margin value of a conversion) | `net_revenue` can also be added to the Pixel's Purchase event, in real time or through Google Tag Manager; through the Conversions API the same field is added to the existing Purchase event next to `value` and `currency` | F817, F823, F824, F851, F852, F867, F877–F881, F883–F889, F895–F910, F920, F1000, F1008, F1010 |
| 2.8 | `fbp` and `fbc` formats end in the random number or the `fbclid` (`fb.{subdomainIndex}.{creationTime}.{randomnumber}`, `...{fbclid}`) | The Parameter Builder page gives `fb.subdomain_index.creation_time.random_number.appendix` and `fb.subdomain_index.creation_time.fbclid.appendix`; send the values as the library returns them | F805, F806, F882, F966–F981 |
| 2.2, 2.15, 5 | Meta's own text for "Automatically include more detailed page and product info" was not available | Meta's Pixel settings screen states that the toggle lets AI identify and send extra page details, reviews and pricing, beside "Measure conversions on customer devices"; no public page found; activation date, exclusions, field list, data flow and default state are still not known | seen on the screen in Events Manager (December 2026) |
| 2.15, 5 | A vendor says a custom subdomain makes cookies first-party; "Meta's pages read do not say so" | Meta's GTM server-side page: Browser ID and Click ID are sent automatically with a custom domain and a first-party tagging server domain; otherwise create first-party cookie variables for `_fbp` and `_fbc` and fill `x-fb-ck-fbp` and `x-fb-ck-fbc`; whether this improves EMQ is not stated | [source](https://developers.facebook.com/documentation/ads-commerce/conversions-api/guides/gtm-server-side.md) |
| 2.11, 5 | The Event Match Quality scale (0 or 1 to 10) and where it shows were not observed | A developer page states 1 to 10 for web events and where to read it (Pixel, Event, View details, Event Quality, or the Integration Quality API); weighting, rating labels and target are still not published | [source](https://developers.facebook.com/documentation/ads-commerce/marketing-api/best-practices/omni-optimal-setup-guide.md) |
| 2.15, 5 | The current Limited Data Use state list was uncertain (the Help Centre table's columns were hard to read) | A developer page lists 14 states with effective dates from 1 June 2023 to 17 Nov 2025; the California row has no date | [source](https://developers.facebook.com/documentation/ads-commerce/marketing-api/overview/data-processing-options.md) |
| 2.10, 5 | The Help Centre page "does not contain that 5-minute rule"; which duplicate is kept was an unresolved conflict | A Help Centre page states both: the first event within 48 hours is considered, and a server and a browser or app event within about 5 minutes favour the browser or app event | [source](https://www.facebook.com/business/help/104039186799009) |
| 2.6, 5 | Whether to use the App Events API or the Conversions API for app-event optimisation was an unresolved conflict | Meta recommends the Conversions API, which supports web, app and offline events, and no longer recommends the App Events API for new integrations | [source](https://developers.facebook.com/documentation/ads-commerce/conversions-api/using-the-api) |
| 2.14, 5 | The status of the standalone Offline Conversions API after May 2025 was an unresolved conflict | A Help Centre page says it will be discontinued in May 2025 and that existing users may continue unless they need to create datasets; the actual status after May 2025 is still not known | [source](https://www.facebook.com/business/help/2041148702652965) |
| 2.6, 5 | The Gateway's cost, setup time and clouds were unclear | A developer page says setup time is cut from weeks to hours or minutes, cost is lower than a manual integration, and it runs on AWS EKS, AWS ECS Express or GCP in a cloud account the business owns; an exact price is not given | [source](https://developers.facebook.com/documentation/ads-commerce/gateway-products/conversions-api-gateway.md) |
| 2.11, 5 | When EMQ diagnostics were added was not confirmed (28 May 2025, then an expanded version in September 2026) | A developer page dates EMQ diagnostics to 28 May 2025 and value diagnostics and event delay to September 2026; no Meta page dates the six-issue expansion | [source](https://developers.facebook.com/documentation/ads-commerce/conversions-api/dataset-quality-api) |

**Added** (nothing earlier is replaced)

Most of the pages behind these changes carry no change date. The table therefore says "undated" where a page gives none; those rows record what the pages say as of December 2026 and cannot be proved to have changed after 1 December. Items this module already stated correctly are left out.

| Date | What changed | Where it matters (section) | Tag |
|---|---|---|---|
| Undated (as of December 2026) | In Meta's Parameter Builder server library, the older call `processRequest` is deprecated. New users should use `processRequestFromContext`, and existing users should migrate to it. The `event_source_url` value is available only through `processRequestFromContext`. | 2.7, 2.8 (see the Parameter Builder part of 2.8) | [M] |
| Undated | Signals Gateway customers who use the Meta Pixel get a CloudFront content delivery network (CDN, servers that deliver the script files near the visitor) from gateway version 1.13. On earlier versions without Cloudflare, the CDN is switched on by hand in AWS, and only after the instance has been upgraded from Conversions API Gateway to Signals Gateway. | 2.19 | [M] |
| Undated | Uninstall guidance now exists for Google Cloud (a script lists installations; CNAME records must be deleted afterwards), for AWS (start from the CloudFormation stack) and for the Conversions API Gateway (disconnect every data source first). | 2.19 | [M] |
| Undated | Website, app, offline and messaging events are being merged into one view in Events Manager; the Help Centre page applies only to people who already have the new dataset experience. | 2.5 | [M] |
| 2021-08-25 and 2022-10-01 | Facebook Attribution (an older Meta attribution product, not the attribution settings of an ad set) stopped being available on 2021-08-25 and its measurement tags stopped being supported on 2022-10-01. Retiring it affects no other Meta product. This module does not otherwise mention it; it matters only when you meet old guides that tell you to install its tags. | 2.2 (old tag guides); [10-measurement](10-measurement.md) | [M] |
| July 2026 (rollout) | A trade-press article reports that Meta began rolling out an "Activity from other businesses" setting that replaces the earlier control over activity that businesses send to Meta from outside Meta's apps. The author expects match rates to change in the second half of 2026. The article is dated 2025-01-09 but quotes later events, so its text was updated; the rollout may be partial. | 2.15, 2.16 | [P] |

Sources: F805, F806, F808–F815, F821, F834, F924, F925, F956, F1096, F1097, F1127–F1129
