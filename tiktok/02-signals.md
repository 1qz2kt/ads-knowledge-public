# 02 — Signals

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-17 (deduplication window corrected from TikTok's developer page; Events API 2.0 fields, matching keys, match quality and limited data use added from the developer documentation and Help Center; 6 statements that said something was not known corrected from platform pages on 2026-12-05)

**Where this sits:** Module 01 shows how TikTok decides which ad to show to whom. This module covers the raw material that decision runs on: the records your website, app, shop or till send back to TikTok about what people did.
**Read first:** [01 — How delivery works](01-system-model.md)
**After this you can:**
- Install the TikTok Pixel and add the Events API as a second route, using the install route that fits your site.
- Send standard events with correctly formatted names and parameters, and turn a custom event into an optimization goal through a custom conversion.
- Stop the same purchase being counted twice by giving the browser copy and the server copy the same event ID.
- Raise match quality with hashed customer details, first-party cookies and the right consent controls.
- Run the signal-health checklist in Events Manager and read its statuses and diagnostics.

## 1. The idea in plain words

Imagine you run a small online shop and you hire someone to find you more customers. That person can only learn from what you tell them. If you say "someone bought a lamp", they go looking for more people like that buyer. If you say nothing, they guess. If you say the same thing twice, they think you sold twice as many lamps as you did, and they chase the wrong crowd.

TikTok's ad system is that helper. Everything it knows about what happens after someone taps your ad comes from signals: small messages that say "this person looked at a product", "this person added it to the basket", "this person paid". Something has to send those messages. One sender sits inside the visitor's web page and reports what the browser can see. Another sits on your own server and reports from behind the scenes. Browsers sometimes block the first sender, so many advertisers run both. That creates a new problem: one purchase can arrive twice, once from each sender, and TikTok must be told the two messages describe the same sale.

Each message also needs a name TikTok recognises and the right details, such as the amount and the currency. A message with an invented name can still be counted, but it cannot be used as the goal you ask TikTok to chase. Messages work better when TikTok can tell who the visitor is, which is why customer details, cookies and consent all matter here.

Then you check your work. Events Manager shows whether messages are arriving, whether they are healthy, and what is wrong when they are not. Because some of its numbers lag behind real life, part of the skill is knowing how long to wait before deciding something is broken.

Get this module right and every later module works from a true picture. Get it wrong and bidding, audiences and measurement all quietly work from bad data.

### Key terms used in this module

- [**event**](14-glossary.md#event): one record telling TikTok that a visitor did something, such as viewing a product or buying. It has a name and usually extra details. [I]
- [**standard event**](14-glossary.md#standard-event): an event whose name is on TikTok's predefined list. Standard events work with both the Pixel and the Events API and can be used as the goal of a campaign. [M]
- [**parameter**](14-glossary.md#parameter): an extra detail attached to an event, such as `currency`, `value` or `product_id`, used for more granular tracking. [M]
- [**Pixel**](14-glossary.md#pixel): a block of JavaScript, called the base code, placed on your web pages. It runs in the visitor's browser and sends events to TikTok, so what the browser blocks it cannot send. [I] [M]
- [**Events API**](14-glossary.md#events-api): the second route for sending events. Your own server or a partner's server sends them to TikTok directly instead of the browser. TikTok recommends it as a second channel alongside the Pixel. [M]
- [**server event**](14-glossary.md#server-event): an event sent through the Events API, as opposed to a browser event sent by the Pixel. [I]
- [**Events Manager**](14-glossary.md#events-manager): the part of TikTok Ads Manager where you create pixels, add events and check whether events are arriving. You open it from Tools, then Events. [M]
- [**custom conversion**](14-glossary.md#custom-conversion): a saved rule that turns a subset of one standard event into its own optimization goal, for example Purchases in USD only. The rules cannot be edited afterwards. [I] [M]
- [**tag manager**](14-glossary.md#tag-manager): a service where you add and change tracking code (tags) through a web screen instead of editing your site's files. Google Tag Manager is the best known. [I]
- [**event ID**](14-glossary.md#event-id): a unique identifier you attach to an event. If the browser copy and the server copy of an action carry the same event ID, TikTok can match them. [M]
- [**deduplication**](14-glossary.md#deduplication): keeping one record and discarding the other when the browser and the server both report the same action. Without it, purchases are counted twice. [M]
- [**event match quality**](14-glossary.md#event-match-quality): how well the identifiers on your events let TikTok link each event to a TikTok account. No platform page found publishes a score scale or formula. [I]
- [**first-party cookie**](14-glossary.md#first-party-cookie): a cookie created by your own website that recognises a person on your domain only. Turning it on helps matching, especially when paired with Advanced Matching. [I] [M]
- [**offline event**](14-glossary.md#offline-event): a conversion that happens outside your website or app, such as a store purchase or a phone sale, reported to TikTok afterwards through an offline event set. [I] [M]
- **custom event**: an event whose name you invent. It can be used for reporting and audiences but is not currently supported for optimization. [M]
- **data connection status**: Active (data in the past 7 days), No recent activity (data in the past 90 days but not the past 7) or Waiting for activity (none in 90 days). Waiting for activity cannot be used for optimization. [M]
- **Advanced Matching**: a setting that adds customer details such as email and phone to events, SHA-256 hashed before sending, in Manual or Automatic mode. [M]
- **hashing**: running a value through a one-way scrambling function (SHA-256 here) so the original cannot be read back. Email, phone and external ID must be hashed before an Events API send. [M]
- **catalog match rate**: the share of your events whose content ID matches a catalog item; supported for ViewContent, AddToCart and CompletePayment. [I] [M]

## 2. Mechanics

### 2.1 Why signals matter

#### The chain from a visitor's action to ad delivery

TikTok's ad system can only learn from what it is told. A **signal** in this module means any record that tells TikTok a person did something on your website, in your app or in your shop. The record has a name and, usually, extra details. The platform's help pages use these words:

- An [**event**](14-glossary.md#event) is one such record: "a visitor viewed a product", "a visitor bought something" [I]. A [**standard event**](14-glossary.md#standard-event) is an event whose name is on TikTok's predefined list. Standard events work with both the Pixel and the Events API [M]. A custom event is an event whose name you invent. Custom events can be used for reporting and audiences, but the platform says they are not currently supported for optimization [M].
- A [**parameter**](14-glossary.md#parameter) is an extra detail attached to an event, such as `currency`, `value` or `product_id`, used for more granular tracking [M].
- The [**TikTok Pixel**](14-glossary.md#pixel) is a piece of code on your website that sends events from the visitor's browser. The browser-only connection is easy to set up but can be limited by browser issues or restrictions [M]. Section 2.2 covers it in full.
- The [**Events API**](14-glossary.md#events-api) is the second way to send events: your own server (or a partner's server) sends them to TikTok instead of the browser. Events Manager lists the connection method for a pixel as browser only, server only, or server and browser [M]. Sections 2.6 and 2.7 cover it in full.
- [**Events Manager**](14-glossary.md#events-manager) is the part of TikTok Ads Manager where you create pixels, add events, and check whether events are arriving. You open it from the Tools tab of TikTok Ads Manager, by choosing Events [M].

The chain from action to delivery has six links. Each link can break, and a break at any link weakens everything after it.

1. **A person acts.** For example, they add a product to the basket on your site.
2. **An event is sent.** The Pixel (browser) or the Events API (server) sends an event, such as `AddToCart`, with its parameters [M].
3. **TikTok receives it.** The data shows in Events Manager, but not in real time: the platform says event data can lag behind the moment the event fired [M].
4. **The data connection gets a status.** A data connection is the link between a pixel (or other source) and your ad account. Its status tells you whether event data is arriving (table below) [M].
5. **You choose an optimization event in the ad group.** The optimization event is the action you want the campaign to produce. If an event type does not exist or is not usable, it does not appear in the optimization dropdown [M].
6. **Delivery is steered by that event.** The platform's web attribution page says optimization events such as add to cart or purchase are used to target people more likely to visit the website [M]. That page does not explain the targeting mechanism further, and no platform page found says how many events are needed.

#### Why weak signals make optimization worse

The platform's pages do not state this reasoning in one place, so the following is explanation, not a quoted rule [I]. Delivery is steered by the events TikTok has seen. If the events are few, TikTok has few examples of the action to learn from. If events are missing, TikTok sees fewer actions than really happened. If events are counted twice, TikTok sees more actions than really happened. In each case the optimization works from a distorted picture of who converts.

Three ways the platform confirms signals go missing or get inflated:

- **Missing.** Browser-based ad blockers can stop the Pixel from collecting data [M]. A pixel removed from the website sends no data [M].
- **Inflated.** Existing pixels can send duplicate events that inflate Purchase counts when the same events also arrive from a server connection and are not matched up (the Blotout setup guide gives this warning) [M]. Matching browser and server copies of one event is called [**deduplication**](14-glossary.md#deduplication) and is covered in section 2.7.
- **Unusable.** A custom event cannot be the optimization event, so tracking a goal only as a custom event leaves nothing to optimize toward [M]. Section 2.4 shows how to map a custom event to a standard event through a custom conversion.

The platform recommends creating an event for each customer action on the website and enabling event optimization [M]. Practitioner estimates of how many conversions are needed, and how large the losses can be, are in the evidence block at the end of this part.

#### Data connection status: what each word means

| Status | Meaning | Eligible for optimization? |
|---|---|---|
| Active | Event data was received in the past 7 days; ready for campaign creation [M] | Yes [M] |
| No recent activity | Data was received in the past 90 days, but none in the past 7 days; check the connection still works [M] | Yes [M] |
| Waiting for activity | The connection exists but has received no event data in the past 90 days [M] | No [M] |

Worked example [I]: your pixel last received an event on 1 December. On 5 December (4 days later) the status is Active. On 10 December (9 days later) it is No recent activity, yet you can still pick it for optimization. If nothing arrives for roughly 90 days, around 1 March, it falls to Waiting for activity and cannot be used. Statuses can take up to 2 hours to update after TikTok receives event data [M], so a status is always slightly behind reality.

Where it appears: the status shows on data connections in Events Manager, and a working optimization event shows Active in the Events Manager dashboard [M]. The Datasets overview shows events received for each dataset in the last 7 days [M]. When you enter a destination URL for a campaign, a warning appears if no optimization events came from that URL's domain in the past 7 days [M].

What it drives: whether you can build a campaign at all, and which optimization events you can pick. Check the status before you plan a launch, not on launch day.

Common mistakes:

- Reading "no data" as "broken" within minutes. Timing rules are in section 2.2.
- Choosing a custom event as the goal and wondering why it is missing from the dropdown [M].
- Ignoring the destination-domain warning. It means TikTok has seen no optimization events from that domain in the past 7 days [M].

Sources: F2–F8, F12, F17, F18, F63–F65, F80, F88, F102–F104, F105, F203, F207, F269, F275, F276

### 2.2 The TikTok Pixel

#### What the Pixel is and how it fires

The TikTok [**Pixel**](14-glossary.md#pixel) is a block of JavaScript, called the base code, that you place on your web pages. When a visitor loads a page, the browser runs the code, and the code sends data to TikTok [I]. The base code must be installed in the header section of the website HTML [M]; TikTok advises placing it early on the page, ideally between the head tags [M]. All of your pages must carry the base code before you set up events [M].

A Pixel does two kinds of work [I]: it reports page views, and it reports events you define (a click, a purchase, a form submit). For page views, the Pixel measures a pageview each time the URL changes in a single page application, by default, with no setup [M]. A single page application is a site that changes what you see without loading a new page, so without this rule the Pixel would see only the first page. By default, the Pixel does not need code changes for IPv6 (the newer internet address format) [M].

With Enhanced Data Postback enabled, the Pixel also collects page content, visitor actions and page performance data [M]. Assisted Events and Auto Event Setup (section 2.4) both need it [M].

The Pixel runs in the visitor's browser, so what the browser blocks, it cannot send. Browser-based ad blockers can stop the Pixel from collecting data [M]. Section 2.6 covers the server route that avoids this.

#### Creating a Pixel and finding its ID

1. Log in to TikTok Ads Manager and click the app switcher menu in the top-left corner [M].
2. Go to Tools, then Events, and click Connect data source at the top left of Events to create a Pixel ID [M].
3. Name the pixel. A pixel name can be at most 128 characters, counting spaces [M]. You need administrative access to rename a pixel later [M].
4. Install the base code (routes below) and test. The steps Install base code and Testing can be skipped by clicking Next [M]. Skipping them leaves an unverified pixel, so skip only if you will install and test afterwards [I].

Pixel setup requires the TikTok Ads account you use to manage the campaigns [M]. To find the Pixel ID later, open Events Manager from the Tools menu, then choose the Pixel from the Datasets overview on the right side [M]. Pixel details and the settings for the Conversion API open from Data sources [M]. Pixel data sits under the Website Pixel option [M].

#### Install routes

| Route | What it is | Notes from the platform |
|---|---|---|
| Events Manager and manual code | You paste the base code into your site | Manual setup takes a few minutes [M] |
| Google Tag Manager (GTM) | A tool that loads code on your site without editing the site's files (section 2.5) | Installing the Pixel through Events Manager is the recommended way [M]; the alternative is a Custom HTML tag holding the base code [M] |
| Partner platform (shop or commerce platforms) | You connect your store through the TikTok App inside the partner platform | Often takes less than a few minutes with third-party partners [M]; no website code changes on Shoplazza, Adobe Commerce, OpenCart or Salesforce Commerce Cloud [M] |
| Customer data platform or server partner | A partner such as Elevar, Grivy, SignalSight or AnyTrack loads the pixel for you | No separate pixel setup is needed [M] |

For partner platforms, TikTok recommends creating a pixel and linking it from the TikTok App inside the partner's platform [M]. If a pixel is already in use but not linked to a partner, TikTok recommends connecting the current pixel in the TikTok App rather than creating a new one [M]. To do this, the TikTok For Business account must be connected to a TikTok Ads Manager account on the app's Settings page [M]. Once connected, the pixel starts tracking website events automatically, and pixel changes made in Ads Manager appear in the partner platform [M]. When you create a pixel in Events Manager for a partner, the option Automatically Install Pixel Code via Partner Platform is selected [M]. Platform specifics differ: on Shoplazza, Cafe24 and similar integrations, the platform recommends creating and installing a new pixel over connecting an existing one [M]. In Shoplazza you do this by clicking Data Sharing, then choosing Create New (new pixel) or Connect (existing pixel) [M]. Availability varies by market: for example, TikTok on Haravan is not available in every market [M].

#### Avoid installing the same pixel twice

Remove existing TikTok Pixel code from the website before installing a new Pixel [M]. If a pixel was installed manually in a BigCommerce, Shoplazza or Cafe24 store, remove that code before completing the integration setup [M]. Avoid installing the same pixel repeatedly, to prevent duplicate event data [M]. A merchant reinstalling the TikTok App who wants to reuse an old pixel must first log in and disconnect the existing pixel [M]. Before connecting an existing pixel to a store integration, verify it with the TikTok Pixel Helper [M].

Why this matters [I]: two copies of the base code on one page each send the same page view and events, so TikTok counts one action twice.

#### Verifying a Pixel: Pixel Helper and Events Manager

The platform says there are three ways to verify that a pixel and its events are set up correctly [M]. The help pages name TikTok Pixel Helper and testing in Events Manager; no platform page found names the third.

1. **TikTok Pixel Helper.** A Chrome browser extension (a Chrome Store download) that checks the pixel for errors and shows the data the pixel sends [M]. Use it to confirm the pixel is installed and working, and use the latest version [M]. TikTok recommends it for checking the data the pixel sends against data-sharing policies [M]. Pixel Helper also checks formats: email parameters must be in standard lower-case format, phone numbers in E164 standard format (country code first, digits only, for example +14155550123 [I]), content type must be product or product_group, and currency must be a supported currency code [M].
2. **Events Manager.** Its test events tab and its Datasets overview show events received. Filters switch between Pixel and Events API testing, and between local time and UTC [M]. A timezone toggle switches the views [M]. Events Manager also has a Diagnostic tab that summarises the issue, severity, affected dataset and impacted ads for each pixel [M].

The pixel must be successfully installed before you test events [M].

#### How long data takes to show

| What | Delay stated | Context |
|---|---|---|
| Event count after you trigger an event | Up to 10 minutes | Pixel visibility troubleshooting [M] |
| Event Builder changes taking effect | Up to 30 minutes | Event Builder help [M] |
| Event fully processed and eligible for campaign creation | Up to 2 hours | Pixel visibility troubleshooting [M] |
| Data connection and optimization event status updates | Up to 2 hours | Data connection page [M] |
| Events API data after a DataHash setup | 1 to 2 hours | DataHash guide [M] |
| Pixel event data populating in Events Manager | Up to 24 hours, or slightly more | Pixel activation troubleshooting [M] |
| Pixel Upload catalog update | Up to 15 minutes after each event | Catalog help [M] |

These numbers differ because they measure different things: a count you can see, a status that updates, and a full data population [I]. The platform says event data is not real-time and can lag [M]. If an event still does not populate, wait the full 24 hours before troubleshooting further [M].

Worked example [I]: you fire a test purchase at 10:00. By 10:10 the count may move. By 12:00 the event can be eligible for campaign creation. By 10:00 the next day all of its data should have populated. A missing event at 10:30 is not a fault.

#### Troubleshooting a pixel that does not appear or does not activate

1. Confirm you have sufficient permissions through Business Center, or are the account owner [M].
2. Go to Tools in TikTok Ads Manager and confirm the pixel exists [M].
3. Create or edit events so the pixel is fully operational [M]. If an event does not exist, set it up in the data connection first [M].
4. Trigger the event on the site. A pixel event must be triggered on the site before it shows as active [M]. Pixel activation only works for an actual purchase or lead form submission, and it cannot be triggered from the test event tab [M].
5. Wait for the stated delays above.

If Pixel APIs are implemented, remove the Enable/Disable functions from the website [M].

#### Permissions, sharing and deleting

- **Edit rights.** You need edit permissions on a pixel to set up events on it [M]. Admin or edit permission is required to set up events in Event Builder [M].
- **Sharing.** Pixels can be shared with an ad account, partner or member, or accessed through the Custom conversion permission level [M]. Before accessing a shared Pixel in Events Manager, the Pixel must be transferred to the Business Center [M]. A shared Pixel shows the label Shared by you or Shared with you [M]. Any ad account with access can view its event data and reports [M]. Creating campaigns with a shared Pixel requires admin or operator level access [M]. If Pixel access is revoked, the Pixel disappears from Events Manager [M].
- **Deleting.** A Pixel can be deleted only when no ad group currently uses it [M]. Deleting a Pixel used in active campaigns is not recommended because it reduces performance [M]. Deletion starts in Event Manager in your TikTok Ads account [M].

#### Sensitive data and policy

Before installing the Pixel, check that the page does not collect sensitive data such as driver's license numbers, SSNs or prohibited health or financial information [M]. If you get a notification of potentially prohibited data sharing, check the pages carrying Pixel code and remove the Pixel from pages where you do not want to keep using it [M]. Sharing prohibited data violates section 2.8 of the TikTok Business Products (Data) Terms, and the advertiser is ultimately responsible for the data it shares [M]. Customer information that passes TikTok's format check is hashed in the visitor's browser with SHA-256 before it is sent [M].

#### Other places a Pixel is needed

- **Promote.** Installing the Pixel is not required when the goal is website visits. For Promote website conversions, the pixel must match the website URL entered [M].
- **Automotive Ads.** A pixel must be installed before setting up signals; at least 3 web lead generation events are needed and View Content is mandatory [M].
- **Instant Page.** Instant Page URLs must point to pages where the Pixel is installed to track web events. Offsite web events can be monitored in Ads Manager on the Campaign and Reporting tabs [M].
- **Domain mismatch warning.** A destination URL mismatch warning can occur when one pixel is used by more than 10 domains, because the check compares the entered domain with the top 10 high-traffic domains covered by the selected pixel [M].

#### Pixel Upload (building a catalog from pixel events)

Pixel Upload adds products to a catalog from pixel events, without a feed file [I]. A Pixel can be used for Pixel Upload only if it is Active, meaning it has posted a new event within the last 7 days [M]. Rules: each trusted website URL must be 100 characters or fewer, with up to 20 domain names, matched as a contain condition [M]. A product enters the catalog only if its landing page contains one of the listed trusted URLs [M]. The `product_url` (link) parameter is required [M]. The `image_url` parameter is required (it is used to generate the ad creative) and images must be JPG or PNG [M]. The `contents` parameter must be an array of objects, and each object must include product id(s) and quantity [M]. Section 2.10 covers catalogs more broadly.

Common mistakes with the Pixel:

- Installing the base code lower down the page instead of in the header, or loading it late [I], given the placement advice above.
- Installing it twice (manual code plus partner plugin) [M].
- Testing an activation from the test event tab and expecting it to count [M].
- Judging the setup after 10 minutes instead of waiting [M].

Sources: F5, F13, F40–F42, F45, F47, F59, F64, F92–F94, F96–F98, F100, F105–F107, F111–F114, F115–F126, F130, F136–F141, F146–F148, F151, F154, F160–F166, F170, F174–F179, F180–F188, F194, F197, F207, F208, F218–F220, F234–F237, F288, F289, F326–F328, F347, F348, F49, F273, F90, F91, F95, F52, F77, F312, F155

### 2.3 Standard events and parameters

#### What a standard event is, and why exact names matter

A [**standard event**](14-glossary.md#standard-event) is an event with a name TikTok has predefined. TikTok currently supports the predefined standard events listed on its standard events help page, and they work with both the Events API and the TikTok Pixel [M]. The name matters because campaign optimization works from standard events: custom events do not currently support optimization [M]. If your site fires a name TikTok does not recognise, it can be reported but not used as the goal [I].

Event labels must follow TikTok's advertising, anti-discrimination, and housing, employment and credit policies, and non-compliant event names may be removed [M].

Standard events must be created in Events Manager with their required fields, or the events will not be visible in the dashboard. Properties must also be configured for each standard event, or TikTok discards them (this is the RudderStack guide's wording; the same logic applies to any setup route) [M].

#### Standard events seen in the platform's pages

No single platform page found gives the complete list of standard events with every parameter marked required or optional. The table below collects what the pages say. Names appear in two spellings: the display name with spaces (View Content) and the code without spaces (`ViewContent`).

| Event (code) | What the platform says | Parameters it names |
|---|---|---|
| View Content (`ViewContent`) | Set up on any page that shows intent or interest in the product or service [M]; measure it on pages important to the business, such as product comparison, announcement or release pages [M] | Recommended: content_type, quantity, description, content_id, currency, value [M] |
| Search (`Search`) | Fires when a visitor completes a search (Cafe24 example) [M] | Recommended: search_string [M] |
| Add to Cart (`AddToCart`) | Standard event [M] | Recommended: content_type, quantity, description, content_ids, currency, value [M] |
| Initiate Checkout (`InitiateCheckout`) | Fires on checkout pages when visitors proceed to checkout [M] | Not stated on pages found |
| Purchase / Complete Payment (`CompletePayment`) | Fires when order IDs are populated for a Tealium purchase event [M]. In Segment, Order Completed maps to CompletePayment by default [M] | value and currency for value optimization [M] |
| Complete Registration (`CompleteRegistration`) | Fires when a visitor signs up for an account (Cafe24) [M] | Not stated |
| Start Trial (`StartTrial`) | Supports the Lead objective [M] | content_ids, currency, value [M] |
| Subscribe (`Subscribe`) | Subscription businesses can optionally enable it; fires on each subscription purchase (Elevar) [M] | Not stated |
| Lead, Contact, Add to Wishlist, Customize Product, Find Location, Schedule | Part of the ten web lead generation events (below) [M] | Not stated |
| Add Payment Info, Download | Accepted in offline event files [M]; Download is also in the Blotout recommendations [M] | Not stated |
| ClickButton, SubmitForm | In the standard events TikTok recommends for Blotout, with AddToWishlist, Contact, Download and CompleteRegistration [M] | Not stated |

Sets of event names differ by setup route:

| Route | Event names allowed or offered |
|---|---|
| Web lead generation | Ten: View Content, Search, Contact, Add to Wishlist, Complete Registration, Subscribe, Lead, Customize Product, Find Location, Schedule. They can be set up through Events Manager or by custom code [M] |
| Offline event files | The event_type column is required and must be one of 12: Purchase, Contact, Subscribe, Lead, Add Payment Info, Add to Cart, Add to Wishlist, Complete Registration, Download, Initiate Checkout, Search, View Content [M] |
| Google Tag Manager TikTok Pixel template | 14 events, each set with a trigger of your choice [M] |
| Hightouch web event sync | The event name must be one of 14 listed TikTok event names [M] |

These lists differ in size and content, so a name valid in one route may not be valid in another [I].

#### Parameters

A parameter is a named value that travels with an event. Custom events accept the same parameters as standard events [M]. The platform names these parameters and rules:

| Parameter | Meaning and rule |
|---|---|
| `value` | The money value of the event. Required, together with currency, for value optimization and ROAS reporting [M] |
| `currency` | A currency code such as USD [M], taken from ISO 4217 (the international three-letter standard) [M]. Required or recommended for ecommerce [M]. Must be a supported code [M] |
| `content_type` | Must be `product` or `product_group` [M]. Standardize it across events for consistency [M] |
| `content_id` / `content_ids` | The product identifier(s). Travel Ads accept a single string or array of content_ids, or contents.content_id [M]. Standardize across events [M] |
| `contents` | An array of objects. When used, each sub-object must include the product id(s) and quantity [M] |
| `quantity`, `description` | Recommended for ViewContent and AddToCart [M] |
| `search_string` | Recommended for Search [M] |
| `price`, `content_name`, `content_category` | Supported in the mParticle PlaceAnOrder mapping with quantity, currency, value and content_id [M] |

Format rules checked by Pixel Helper: lower-case emails, E164 phone numbers, content_type of product or product_group, supported currency codes [M]. Server-side contexts add rules: a timestamp in millisecond resolution (for example 1455236520490) for the mParticle connection [M], and an ISO-8601 date and time for offline event files [M]. The mParticle page URL value (context.page.url) is required and must start with http:// or https:// or the event fails [M]. Section 2.6 covers server events in detail.

#### Value and ROAS: a worked example

Return on Ad Spend (**ROAS**) is revenue from ads divided by the money spent on ads [I]. Product parameters sent with the pixel can unlock Value Based Optimization and add ROAS to reporting [M]. The Value and Currency parameters are required for ROAS reporting and Value Optimization [M].

Worked example [I]: a customer buys two items at 25.00 USD each. A correct Purchase event carries `value: 50.00` and `currency: "USD"`. If your campaign spent 100 USD and the events it produced carried values totalling 300 USD, reported ROAS would be 300 / 100 = 3.0. If `value` is missing, the event still counts as a purchase, but no revenue can be added up, so ROAS cannot be shown and value optimization cannot work [I], consistent with the platform's requirement above.

In Event Builder, when you set a Value parameter you must also set the Currency in the dropdown [M]. Event Builder parameter setup is best suited to a site that uses one currency; sites with multiple currencies should use Custom Code or the Events API for parameters [M].

Common mistakes: sending value without currency; mixing `product` and category strings in content_type (Segment's default mapping assigns a category dynamic parameter to content_type, which must be changed, as of the guide's date) [M]; and using different content_id formats on different events, which the platform advises against by asking you to standardize them [M].

#### Travel Ads and Automotive Ads events

| Rule | Detail |
|---|---|
| Minimum events | Travel Ads require the Pixel and/or Events API to send at least three standard events [M] |
| View Content | Set up on any page that shows intent or interest in the product or service [M] |
| Initiate Checkout (or Search) | Required event that fires on checkout pages when visitors proceed to checkout [M] |
| content_ids | Sent as a single string or array of content_ids, or as contents.content_id [M] |
| Automotive Ads | At least 3 web lead generation pixel events; View Content is mandatory [M] |

#### Parameters and Assisted Events

Parameters cannot be added to Assisted Events; use manual event creation to add parameters [M]. If you use both the pixel and the Events API, set up the same events and parameters on your website for both [M]. An event type that does not exist or is not usable will not appear in the optimization dropdown [M].

Sources: F7, F15, F16, F50, F51, F76, F99, F165, F191, F192, F206, F230, F249, F252–F254, F255–F257, F261, F263–F265, F269, F270, F272, F274–F279, F282, F285, F288, F289, F291, F292, F300, F332, F346–F348, F367, F71, F388, F389, F391, F399, F126, F196, F334, F189, F6, F338

### 2.4 Event Builder, custom code and custom conversions

#### Two ways to add events to a Pixel

Installing the base code (section 2.2) only reports page views. To report actions, you add events to the pixel [I]. TikTok offers two setup paths, and the Event Builder is the default in Events Manager, with custom setup as the alternative you can choose [M].

| | Event Builder | Custom code |
|---|---|---|
| What it is | A point-and-click tool in Events Manager. It creates events and parameters without changing website code [M] | You write or paste event code into your site, with the Pixel and the Events API [M] |
| Platform's view | Recommended method in the Google Tag Manager setup help [M]; an alternative that avoids heavy technical resources [M] | Recommended way to set up web events [M] |
| Needs | Base code on all pages [M]; edit permission on the pixel [M]; a verified pixel connection [M] | Base code installed first; event code does not work without it [M] |
| Event triggers | Button clicks (fires when a specific button or element is clicked) and URL visits (fires when a URL containing a specified keyword is visited) [M] | Whatever your code decides [I] |
| Parameters | Best for a site with one currency [M] | Use for multiple currencies [M] |
| Speed of changes | Changes may take up to 30 minutes to take effect [M] | Depends on your own release process [I] |

The two descriptions of the platform's recommendation differ in emphasis: one help page calls Event Builder the recommended method (in the Google Tag Manager context), another calls custom code with the Pixel and Events API the recommended way to set up web events. The platform's own pages therefore differ on which path is recommended (the Google Tag Manager setup page and the page archived under the Event Builder and custom code topic), and no platform page found settles it. A practical reading [I]: Event Builder suits simple sites and single currencies; custom code suits multiple currencies and server-side sending.

If Content Security Policy (a browser security setting that limits which scripts may run) is enabled on your website, TikTok recommends reviewing the developer documentation for setup [M].

#### Steps: adding events with Event Builder

1. Make sure all pages have the base code and that you have edit permission on the pixel [M].
2. In Events Manager, open the Pixel details page and choose to add or edit events [M].
3. Event Builder is the default path; choose it (or choose custom setup instead) [M].
4. Pick the kind of trigger: a button click or a URL visit [M]. For a URL visit, enter a keyword that appears in the page URL, for example `thank-you` for a confirmation page [I].
5. Set parameters. If you set Value, set Currency in the dropdown [M].
6. Review under the Events summary, then click Complete Setup [M].
7. Wait up to 30 minutes, then test (section 2.2) [M].

Key funnel events such as ViewContent, AddToCart and Purchase are set up in Event Builder in Ads Manager [M]. Web lead generation events can be set up through Events Manager or by custom code [M].

#### Assisted Events and Auto Event Setup

These two helper features suggest events for you [I].

- **Assisted Events.** Requires Enhanced Data Postback to be enabled on the pixel [M]. Open it from the pixel's Settings tab by clicking Manage [M]. Allow 48 hours of data postback before recommendations are most effective [M]. A new Assisted Event shows a New icon in the reporting table for 7 days [M]. The pencil icon next to an Assisted Event's name removes it from the dataset [M]. Parameters cannot be added to Assisted Events; use manual event creation instead [M].
- **Auto Event Setup.** Enhanced Data Postback must be enabled and 48 hours of data allowed for recommendations [M]. Turn it on with the Auto event setup toggle in the pixel's Settings [M], reached through Tools, then Events, then Manage Web Events [M]. After enabling, its events and parameters appear in the Overview tab for the selected pixel [M]. If you cannot see it in Ads Manager, you may lack access because the feature is being phased out [M] (as of December 2026, check the live interface).

#### Custom events: what you can name

A custom event is an event you name yourself [M]. It can be set up in the Event Builder in Events Manager or directly through the Pixel and the Web Events API [M]. Rules:

- The name must not exceed 50 characters [M].
- It must comply with TikTok's terms and policies, and must not suggest sensitive information or illicit user activities [M].
- It must not match a reserved name or one of TikTok's predefined standard events [M]. Reserved names are auto-mapped to standard events, so using one for a custom event hides data under the intended custom name [M].
- Custom events accept the same parameters as standard events [M].
- They are used for reporting and audiences, not campaign optimization [M], and appear in the Event Type reporting column in Events Manager and Ads Manager [M].
- The Events Manager Events table and Overview tab paginate when more than 100 custom events are present [M].

#### Custom conversions

A [**custom conversion**](14-glossary.md#custom-conversion) is a saved rule that turns a subset of one standard event into its own optimization goal [I]. You create and manage them in Events Manager, opened from the Tools tab in Ads Manager [M]. In Events Manager, the custom conversion tab is where you view or create them [M].

Requirements and rules:

- A Pixel (web) or App Source (app) must be connected to your Ads Manager account, and you need edit permissions for it [M]. Choose the Pixel or App Source in Events Manager before you start [M].
- You select a standard event, such as Purchase, AddToCart or Subscribe [M].
- When mapping a custom event to a standard event, pick the standard event most similar to your business goal [M]. A custom event used in a custom conversion must be mapped to a standard event for optimization [M].
- Rules filter the selected event by standard parameters such as value, content_type, currency and brand [M]. A custom conversion can have up to 10 rules, combined with AND, so all conditions must be met [M].
- Rules cannot be edited. To change them, create a new custom conversion [M].
- Offline and CRM events cannot yet be used for custom conversions [M].

Worked example [I]: you sell in USD and EUR and want to optimize only for Purchases in USD with a product content type. Choose the standard event Purchase, add the rule currency equals USD and the rule content_type equals product, and save. Both rules must be true (AND) for an event to count.

Using one for delivery: create a new campaign with the Conversions objective [M], and in the campaign's Optimization Goal select your custom conversion [M]. TikTok uses it as the event for delivery and optimization [M], and you can track it in reporting [M].

Common mistakes: expecting to edit a rule later (you cannot); trying to optimize on a custom event without mapping it; using more than 10 rules [M].

#### Sharing pixels and events across accounts

Pixels can be shared with an ad account, partner or member, or accessed through the Custom conversion permission level [M]. Section 2.2 lists the sharing labels and the rights needed. Creating a custom conversion needs edit permission on the Pixel [M].

#### Data sharing levels for shop integrations

Online store data sharing with TikTok has three levels: Standard, Enhanced and Maximum, and data sharing must be enabled with one level selected for the commerce integration [M]. Under the Standard level, browser-based ad blockers can stop the Pixel from collecting data [M]. The merchant's privacy policy should reflect how customer data is used, and merchants should make sure customers understand how their information is collected and assessed [M]. The platform's pages found do not describe what Enhanced and Maximum add beyond Standard (see "What is not known").

#### Naming that must not imply prohibited data

A custom audience, including its name and criteria, must not reflect or imply prohibited data about people [M]. Event labels follow the same spirit (section 2.3).

Sources: F26, F30–F32, F37–F39, F50, F62, F89, F108, F123–F129, F142, F156–F159, F172, F173, F193–F196, F261–F263, F266, F267, F268, F272, F296–F299, F301, F302, F306–F309, F310–F322, F327–F329, F330, F333, F334, F340, F341, F358, F20, F103, F1, F6, F18, F19, F264, F313, F315, F317

### 2.5 Tag managers and data platforms

#### What these tools are and why use them

A [**tag manager**](14-glossary.md#tag-manager) is a service where you add and change tracking code (called tags) through a web screen instead of editing your site's files. You put one container snippet on the site; every tag then loads from the manager [I]. Google Tag Manager (GTM) is the best known. A customer data platform (CDP) is a service that collects your visitor and customer data once and forwards it to many destinations, TikTok among them [I]. Both save a developer's time, and CDPs are also a common route to the Events API (section 2.6). The TikTok pages that cover them are written for people who already know the tool; where the steps need familiarity with Tag Manager, ask the person who manages your tags [M].

#### Google Tag Manager

TikTok Pixel can be set up with GTM in two ways [M]. Installing the Pixel through TikTok Events Manager is the recommended way [M].

**Route 1: from Events Manager.**
1. Create a GTM web container for the website. Your container permissions must include Publish, Approve, Edit and Read [M].
2. In Events Manager, choose the GTM account, container and workspace where TikTok tags will be installed [M].
3. Click Publish. This installs the tags, triggers and variables the Pixel needs [M].
4. Refresh the website so the changes take effect [M].

The data layer API method installs TikTok tags and variables that convert GTM data layer events into Pixel events [M]. (A data layer is a list your site fills with facts such as "purchase happened, value 50" for the tag manager to read [I].) To modify the published version or reset TikTok tags, variables or triggers, follow the Developer Help Center reinstallation instructions, because changes cannot be modified after they are published in GTM [M].

**Route 2: manual.** Paste the TikTok Pixel base code into a Custom HTML tag and set the trigger to All Pages [M].

**Event tags.** Before creating TikTok Event Tags in GTM, the Pixel must be installed in Events Manager or in GTM [M]. The TikTok Pixel template in GTM offers 14 events, each set with a trigger of your choice [M]. TikTok recommends selecting the GTM custom event that the page invokes as the tag trigger [M]. For the base code in the Web GTM setup, it fires as Custom HTML on all page views before specific events such as purchase are configured [S] (a creator-video claim; see the hypotheses block).

**Server-side GTM and the Events API.** The Events Manager flow for GTM configures both the Pixel and the Events API by default [M]. Requirements: Publish, Approve, Edit and Read permissions on both the web and server GTM containers [M]; a Google Cloud Platform account and a GCP billing account to provision the tagging server [M]; and a Google Analytics account and familiarity with GA4 [M]. To send events only through the Events API, delete the TikTok Pixel and Custom HTML tags from the web container [M].

**GTM troubleshooting.** Events must be defined in GTM before they report data, even if the pixel creates them automatically [M]. The GTM container must be correctly installed on the landing page for the pixel to record data [M]. Avoid installing the same pixel repeatedly, to prevent duplicate event data [M].

#### Event ID and deduplication: why every browser-plus-server route must handle them

When the same action is reported twice (once by the browser Pixel and once by the server), TikTok must be able to recognise the two copies as one. An [**event ID**](14-glossary.md#event-id) is a unique identifier you attach to an event. If the browser event and the server event for the same action carry the same event ID, TikTok can match them [M]. [**Deduplication**](14-glossary.md#deduplication) is that matching: keeping one and discarding the other. Without it, the same purchase is counted twice and Purchase counts are inflated [M].

Where it appears in setup:
- With the Events Manager interactive flow for GTM, no extra deduplication setup is needed [M].
- If GTM was set up by another method, a custom JavaScript variable can be used as `event_id` to deduplicate events [M].
- In Blotout, without the Browser pixel option, existing pixels may send duplicate events that inflate Purchase counts; enabling it makes Blotout inject the browser pixel and send the same events from browser and server [M].

Worked example [I]: a customer buys once. The browser sends Purchase with event_id `ord-1001`; the server sends Purchase with event_id `ord-1001`. TikTok records one purchase. If the server instead sent `srv-9f3a`, TikTok would see two different events and count two purchases for one order. Section 2.7 covers deduplication and event match quality in full.

#### Data platforms compared

| Platform | What the platform's page says it needs | Pixel or server | Watch for |
|---|---|---|---|
| Segment | Two channels in the best-practice setup: TikTok Pixel Destination and TikTok Conversions Destination [M]. Conversions destination needs your Access Token and Pixel Code on its Settings tab [M] | Both | Presets enabled by default on adding the destination [M]. Use Existing Pixel is OFF by default and recommended; turning it ON makes Segment detect a pixel already loaded outside Segment, and if the pixel is not loaded, collection may be disrupted [M]. Order Completed maps to CompletePayment by default; the Order Completed presets in both destinations must be updated to enable VBO campaigns [M]. Default Content Type mapping assigns a category parameter, so change it to set content_type (product or product_group) [M]. A planned eAPI 2.0 update (ETA Q2 2024 per the page) was to add all standard web events to default presets [M]; as of December 2026 no platform page found confirms it shipped |
| Tealium | Recommended setup uses both the TikTok Pixel Tag and the TikTok Events Connector together (dual channel) [M]. Collect tag must be loaded last in Load Order Manager [M] | Both | E-commerce extension gives default mappings from Tealium variables to TikTok standard event parameters [M]. Auto PageView fires on all pages, CompletePayment fires when order IDs are populated for a purchase event [M]. Default load rule is All Pages [M]. Auto Identity Tracking fires ttq.identify() for every event where email or phone is detected [M]. Custom mappings need a new Pixel tag or a copy of the existing one [M]. Set phone and email mappings in User Parameters [M] |
| RudderStack | Pixel code in the destination [M]; a long-term access token for the TikTok Ads destination [M] | Server | Create standard events in Events Manager with required fields, or they are not visible [M]. Error 40002 "No permission to operate pixel code" relates to account authentication [M]. One RudderStack event name can map to several TikTok standard events and vice versa [M]. Open Source needs rudder-transformer v1.52.0 or later for custom events [M]. Page calls send no page properties; TikTok fetches them [M] |
| mParticle | Access Token and Pixel ID [M]. Supported identifiers: Email, External ID, Phone Number [M] | Server | Timestamp in milliseconds [M]. TikTok.URL (context.page.url) required, starting http:// or https://, or the event fails [M]. Identity types required: Email, Mobile Number, Customer ID defaults [M]. TikTok.Referrer optional [M]. PlaceAnOrder mapping supports price, quantity, currency, value, content_id, content_name and content_category [M] |
| Hightouch | Pixel ID to sync web events [M] | Server | Event name must be one of 14 listed names [M]. Identity fields (email, external_id, phone_number) must be SHA256-hashed; Hightouch hashes by default and lets you opt out [M]. Only Insert sync mode [M]. Destinations configured before 06/06/23 must be re-authenticated [M]. The file upload API for custom audiences is deprecated though TikTok still supports it [M] |
| Blotout (EdgeTag) | Pixel ID, Advertiser ID (for audience sync) and an oAuth token [M] | Both (browser pixel option) | Enable Browser pixel option to avoid duplicates [M]. npm SDK needs the TikTok provider package added to the init call [M]. Recommended events: ClickButton, AddToWishlist, Contact, Download, SubmitForm, CompleteRegistration [M] |
| Elevar | Generate the Events API access token in Events Manager and paste into Elevar [M]. Click Go Live on the Overview page [M] | Both (Elevar loads the pixel) | No separate pixel setup [M]. Standard recommended events selected by default [M]. Add the ttclid query parameter to the end of ad URLs [M]. Download and import the pre-built web tags into GTM and publish [M]. Non-default Product Identifier needs matching changes to the TikTok tags in GTM [M]. Subscribe event is optional for subscription businesses [M] |
| SignalSight | Pixel ID pasted into SignalSight [M] | Both (SignalSight loads the pixel) | In the TikTok Base Code tag, comment out ttq.load and ttq.page with // [M]. In the loader code line add -tt after the version information [M] |
| AnyTrack | Pixel ID from a Pixel created in Developer Mode [M] | Both (AnyTrack loads the pixel) | Conversions are mapped to TikTok standard events [M] |
| Grivy | Pixel ID plus Access Token; choose TikTok, All Campaigns and events to send [M] | Both (Grivy loads the pixel) | Post-ad-click events start to appear automatically [M] |
| DataHash | Access token from Events Manager Settings, Events API section [M] | Server | Events appear after 1 to 2 hours [M] |
| Adobe | Access Token from the Pixel's settings page [M] | Server | ViewContent recommended properties: content_type, quantity, description, content_id, currency, value [M] |

#### Events API Gateway

The Events API Gateway is a TikTok-provided option with two roles: Host Admins manage the overall Gateway setup and control who can use it, and Tenant Admins manage their own account space [M]. Each Gateway tenant connects directly to TikTok using access tokens tied to its ad account [M].

#### Choosing a route and what to avoid

Decision: use the route your team already runs. TikTok's pages list the same needs again and again: a Pixel ID, an access token generated in Events Manager (Settings tab, Events API section at the bottom) [M], and correct event name mapping. Mistakes the pages warn about: two copies of one pixel [M], browser and server events without a shared event ID [M], standard events not created in Events Manager [M], and a CDP default mapping that sends the wrong content_type [M].

Sources: F21, F58, F59, F60, F61, F71–F73, F74–F76, F78, F109, F110, F199, F200, F201–F206, F209, F210, F211, F214, F216, F217, F221–F230, F231, F232, F233, F236, F250, F280–F282, F284–F287, F290–F294, F335–F339, F344–F346, F349–F351, F356, F357, F359–F375, F377–F379, F380–F383, F387–F403, F51, F198, F68–F70, F355, F392

### 2.6 The Events API

#### What the Events API is and why it exists next to the Pixel

The [**Events API**](14-glossary.md#events-api) is the second route for sending events to TikTok. The [**Pixel**](14-glossary.md#pixel) runs inside the visitor's browser. The Events API runs outside it: your own server, or a partner's server, sends the event to TikTok directly. An event sent this way is called a [**server event**](14-glossary.md#server-event), and an event sent from the browser is a browser event [I].

Why have both? A browser-based connection depends on what the browser lets the code do, and the platform says the Pixel alone can miss conversions that the Events API can capture, which can improve ad delivery and targeting [M]. The platform therefore recommends setting up the Pixel and the Events API together, as a second channel alongside the Pixel, and says this gives a more reliable data connection [M]. In Events Manager, sending from both the browser and the server is the option that maximizes the number of events sent [M]. For website connections, TikTok recommends an Events API integration alongside the existing Pixel [M].

The Events API can also run alone. The platform describes two shapes: a standalone integration, or a second channel next to the Pixel, and it recommends the second shape [M]. A Pixel or Events API connection (either one) is a prerequisite for the Web Conversions objective in Ads Manager [M].

Two practical consequences follow [I]:

- If the same purchase reaches TikTok twice, once from each channel, you must tell TikTok the two records are the same purchase. That is [**deduplication**](14-glossary.md#deduplication), covered in section 2.7. Without it, the sum of the two channels over-counts.
- Pixel and Events API versions update automatically and need no action from the advertiser [M].

The platform also lists the data-sharing levels offered in some shop integrations. The Maximum level combines every option, including server-side APIs and the Pixel, and is currently available only to Shopify merchants [M]. Section 2.10 covers it.

Sources: F411, F414, F415, F416, F417, F418, F421, F422, F451, F412, F628

#### What an event contains

An event sent through the Events API is a structured message. The help pages describe its parts across several integration guides, so the list below combines them. Some limits come from a single partner's page and are marked as such [I].

| Part of the event | What it is | What the platform says |
|---|---|---|
| Event name | Which action happened, for example a standard event name | An offline event needs at least an event name and one user property such as email or phone [M] |
| [**Event ID**](14-glossary.md#event-id) | A unique label for this one action, used to match browser and server copies | Must be the same in both copies for deduplication (section 2.7) [M] |
| Timestamp | When the action happened | Include timestamps, order IDs and item numbers where possible so duplicate events can be removed [M] |
| `value` and `currency` | The money amount and its currency | Currency is sent in ISO 4217 form, for example USD (mParticle page) [M]. `value` is a number giving the total price of the order or items sold [M] |
| `contents` | The products involved | Each product item requires an id string; the item price is optional and is the price of one item (Blotout page) [M] |
| User data | Identifiers that let TikTok match the event to a person | Hashed email, hashed phone, external ID, click ID, IP address, user agent (see below) [M] |
| Test event code | A code that routes the event to the Test Events tab | Used only for testing; see section 2.12 [M] |

Notes on the user-data row:

- **Hashing.** To hash a value is to run it through a one-way scrambling function so the original cannot be read back from the result. Email, phone and external ID must be hashed (SHA-256) before they are sent. The IP address and user agent are not hashed [M]. Section 2.7 covers hashing in detail.
- **IP address and user agent.** The Pixel shares these by default. For the Events API they must be configured manually [M]. The mParticle guide says both are required for TikTok processing [M]. If you leave them out of a server event, TikTok has less to match on [I].
- **Minimum identifier.** On the mParticle integration, at least one of email, external ID or phone number is required, otherwise the event is not forwarded to TikTok [M].
- **Click ID.** The mParticle page says the TikTok click ID value (`ttclid`) must start with E.C.P and must not be a TikTok dummy value [M]. The click ID is a value TikTok attaches to the landing-page link when someone clicks an ad; your site has to capture it and pass it back [I].
- **Third-party cookie value.** A third-party cookie can be passed to the Events API as an `external_id` parameter, and the external ID must be sent with type `tiktokExternalId` for TikTok to match it (RudderStack page) [M]. Section 2.8 covers cookies.

Worked example [I]. A customer buys two items on your shop for a total of 50.00 USD. A well-formed server event carries: the event name for a completed purchase; an event ID such as `order-10482`; the time the order was placed; `value` 50.00 and `currency` USD; a `contents` list with one id string per product; the SHA-256 hash of the customer's email and phone; and the IP address and user agent. The value must be a plain number: the platform says it must not include currency signs, letters or commas (see section 2.12) [M].

Sources: F689, F485, F691, F528, F648, F749, F750, F429, F527, F720, F757, F588, F529, F563, F500, F503, F612, F501, F551

#### Setup routes

The platform describes several ways to connect the Events API. They trade effort against control.

| Route | What it means | What the platform says |
|---|---|---|
| Partner or commerce integration | A shop platform or data platform sends events for you | Partner integrations often need no edits to your site's code [M]. Setup time varies and can be under an hour [M] |
| [**Tag manager**](14-glossary.md#tag-manager) server container | A server-side container (for example server-side Google Tag Manager) forwards events | The Events Manager Google Tag Manager setup flow creates the event ID variable automatically [M] |
| Events API Gateway | A managed host that sends Events API data | Available in Events Manager and Ads Manager. Supports In-feed and Spark Ads placements for the Conversions and Web Value-Based Optimization objectives. One host can send data for many ad accounts. It avoids duplicates by matching IDs such as `event_id` and `_ttp`. Its dashboard handles tenant account creation, team members and custom domains [M] |
| Direct API integration | Your developers write the calls | The option for advertisers who need more control over data management. Setup takes 1 to 4 weeks [M] |

The platform adds that advertisers without a listed partner can set up the Pixel and Events API manually from the official instructions [M]. Setting up both the Pixel and the Events API together needs extra time to configure deduplication [M].

Sources: F432, F433, F450, F499, F404, F405, F406, F407, F408, F420, F537

#### Setup steps

1. **Agree the scope first.** TikTok recommends agreeing what data the Events API will share with your marketing, legal and technical teams before you start. Legal should review and approve TikTok's Privacy and Data Usage policies and terms [M].
2. **Choose a route** from the table above.
3. **Create the pixel with the right option.** When creating a web Pixel, choose the TikTok Pixel + Events API option [M].
4. **Generate the access token.** An access token is an encrypted string that authorizes your calls; Events API 2.0 calls require one [M]. Open the pixel's Settings tab in Events Manager and scroll to the Events API section at the bottom to find it [M]. A Shoplazza page words the path as Settings, Event API, Access Token Generation [M]. Treat the token as a secret [I].
5. **Send events and parameters.** Map your events to TikTok's standard event names and parameters. A tag-manager connector such as the Tealium server-side Events Connector has no default conversion-data mappings like its Pixel tag, so you enter every mapping by hand [M].
6. **Pass match keys and set the identifier basics.** TikTok recommends passing all relevant match keys to increase match rates [M]. See section 2.7.
7. **Set up deduplication.** See section 2.7.
8. **Validate.** After implementation, validate the Events API setup with TikTok's web diagnostics tools [M]. See section 2.12.

Common mistakes [I]: leaving the IP address and user agent unset, sending the server event under a different event ID from the browser event, and forgetting to remove the test event code before going live (section 2.12).

Sources: F419, F423, F425, F424, F443, F438, F439, F426, F449, F490, F696

#### What the major integrations do

These platform-specific facts come from the platform's per-partner help pages and show how differently the same Events API is delivered.

| Integration | What the help page says |
|---|---|
| Cafe24 | Events API is included and enabled during setup. For integrations set up after October 1, 2023 it is turned on automatically; earlier setups may need manual steps. Events included: View Content, Add to Cart, Initiate Checkout and Complete Payment; not Complete Registration or Search. Updates release automatically [M] |
| Haravan | Events API is included and turned on during Pixel setup. Initiate Checkout is included, and Purchase is the order event (not Complete Payment) [M] |
| Mercado Shops | Events API is turned on automatically during integration setup. The listed Pixel and Events API events are supported as of that page [M] |
| Shoplazza | The TikTok plugin can activate the Events API for server-side event tracking [M] |
| Adobe | The Adobe TikTok Web Events API extension requires the Pixel Code and the Access Token from Ads Manager [M] |
| Segment | The TikTok Conversions destination sends server-side events using the Events API [M] |
| SignalSight | Offers two ways to create the connection, automatic and manual. You copy the generated access token into a SignalSight field [M] |
| Hightouch | Web event syncs can send up to 1,000 events per API call, with a default of one per call. Offline syncs can send up to 100 events per call, which is also the default. The source model needs a truly unique primary key so every event is sent. If TikTok finds one bad row in a batch, it rejects the whole batch [M] |
| Elevar | Its Data Layer and Shopify Source must be installed before the TikTok Events API destination is enabled [M] |

Sources: F427, F428, F434, F444, F445, F413, F435, F410, F436, F409, F437, F446, F447, F448, F440, F441, F442, F521, F756, F650

#### Events API 2.0: the request, field by field

Events API 2.0 is TikTok's current version. One endpoint, `/event/track/`, takes web, app, offline and CRM events, one at a time or in a batch, and replaces the six older Events API 1.0 endpoints [M]. A call is a POST to `https://business-api.tiktok.com/open_api/v1.3/event/track/` with an `Access-Token` header and the content type `application/json` [M]. The access token can be made in Events Manager, which TikTok recommends, or with your own developer app [M].

| Field | Needed? | What it holds |
|---|---|---|
| `event_source` | Required | Where the events happened: `web` (measured by a Pixel Code), `app` (a TikTok App ID), `offline` (an Offline Event Set ID) or `crm` (a CRM Event Set ID) [M] |
| `event_source_id` | Required | The ID that matches the source, for example the Pixel Code for web events [M] |
| `data` | Required | The list of events. Up to 1,000 per request; a request with more is rejected whole. TikTok highly recommends sending one event at a time, as soon as your server sees it [M] |
| `event` (in each item) | Required | A standard or custom event name for web and app events, only a standard name for offline events, and only a custom name for CRM events on the Parameters page [M]. Names are case-sensitive [M] |
| `event_time` | Required | When it happened, as a whole-number Unix timestamp in seconds, UTC+0 [M] |
| `event_id` | Needed in some cases | Required when web events come from both the Pixel and the Events API, or CRM events from both the Events API and a CSV upload; used in deduplication (section 2.7) [M] |
| `user` | Matching keys | The customer details and identifiers of section 2.7 [M] |
| `properties` | Optional | Product, order and value details. `content_ids`, `contents`, `content_type`, `currency` and `value` are needed to report ROAS or use value-based optimization; the first three are also required for Video Shopping Ads [M] |
| `page` | Required for web events | `url` is required and should be the full URL with its parameters; `referrer` is optional [M] |
| `app` | Required for app events | `app_id` is required (the App Store ID number on iOS, the package name on Android); `app_name` and `app_version` are optional [M] |
| `lead` | Required for CRM events | `lead_id`, the ID TikTok gave the lead when it was exported, for example from Leads Center; `lead_event_source` may name your CRM [M] |
| `ad` | Optional | Attribution details that a partner worked out (see below) [M] |
| `limited_data_use` | Optional | A true-or-false flag, supported for web and app events only (section 2.8) [M] |

Inside `properties`: `value` is the total order value and `price` is the price of one item, so two items sold at ten dollars each give price 10.00 and value 20.00; `value` must be a plain number with no currency sign or comma [M]. `content_type` is `product` when the content ID is a SKU ID and `product_group` when it is an item group ID [M]. `currency` takes ISO 4217 codes and is recommended for revenue events; the Parameters page lists 63 entries, PHP twice, so 62 different codes [M]. The object also takes `num_items`, `search_string`, `description`, `order_id`, `shop_id` and `customer_type` (`new` or `returning`) [M]. Each item in `contents` can carry `price`, `content_id`, `content_category`, `content_name` and `brand` [M].

Limits and access. The rate limit is 1,000 queries per second per advertiser account when the token comes from Events Manager, or per developer app when it comes from your own app; higher limits go through a TikTok representative [M]. Reporting app events through Events API 2.0 is allowlist-only, so you must ask your TikTok representative [M].

**Where TikTok's pages disagree: the ad object.** The Events API 2.0 overview calls the `ad` object a way to report app events only. The Parameters page says it is for app and web events. The web setup guide lists the ad parameters in its web events section [M]. Which scope TikTok intends is not settled by the pages; the Parameters page is the fuller reference [I]. The object carries information your own attribution system computed: `attribution_share` (a credit score you assign, 0.0 for none, 0.5 for partial, 1.0 for full), `attribution_value` (the conversion value times that share; the page's example is a 120 dollar order credited 25 percent under a linear model, giving 30.0), `attribution_model` (examples: even_weight, first_click, first_touch, last_click, last_touch, linear), `touchpoint_type` (click, view, engaged_view, engaged_click, click_to_store, hybrid, other), `attribution_method` (pixel, PPS, deeplink, modeled, SKAN, shop), the click and view windows in hours (examples: 1, 24, 168 and 720), and a `decline_reason` for cases where you gave TikTok no credit [M]. The web guide also lists `utm_id`, `utm_source`, `utm_medium` and `utm_campaign`, and describes `ad_id` as the TikTok ad group ID and `creative_id` as the TikTok ad ID, which is not the usual naming [M].

Sources: F782, F783, F784, F785, F786, F787, F788, F789, F790, F791, F792, F773, F793, F794, F795, F796, F797, F798, F799, F800, F801, F802, F803, F804, F805, F806, F807, F808, F809, F810, F811, F812, F813, F814, F815

#### Events API 2.0: supported events

TikTok separates standard events (pre-defined names that work with all its integration tools for reporting, optimization and audiences) from custom events (names you define). Custom events can be used for reporting and for building audiences, but optimization is not supported for them at this time [M]. The web standard events are AddPaymentInfo, AddToCart, AddToWishlist, ApplicationApproval, CompleteRegistration, Contact, CustomizeProduct, Download, FindLocation, InitiateCheckout, Lead, Purchase, Schedule, Search, StartTrial, SubmitApplication, Subscribe and ViewContent [M]. For AddToCart, Purchase and ViewContent TikTok recommends the properties `content_type`, `quantity`, `description`, `content_id`, `currency` and `value`; for StartTrial it recommends `currency` and `value` [M].

Where TikTok's pages disagree: CRM event names. The Supported events page says the offline and CRM sources use the same 18 standard events as web. The Parameters page says CRM events can be only custom events. The CRM setup guide says CRM events can be standard or custom [M]. If your CRM events are rejected, check this first [I].

App events use their own names, and the name in an Events API event differs from the `optimization_event` value used when you create an ad group through the API. For example Purchase maps to ACTIVE_PAY, InstallApp to ACTIVE, Registration to ACTIVE_REGISTER, Checkout to IN_APP_ORDER, AddToCart to IN_APP_CART and ViewContent to IN_APP_DETAIL_UV [M].

Sources: F816, F817, F818, F819, F820, F791, F821, F822

#### Events API 2.0: responses and errors

A successful call returns HTTP 200 with API code 0; a failure returns a 4XX or 5XX status with an error code and a message [M]. The response has `code`, `message`, `request_id` and `data`; on success `data` is empty, and on failure it is not returned [M]. When you send several events in one call, the error message gives the position of the first invalid event, counting from zero, for example `data.2.event_id` for the third event [M]. Three codes the page lists: 40002 (HTTP 400, invalid payload) is caused by invalid JSON, a missing required field, a wrong field type, an unhashed value in a field that needs SHA-256, or more than 1,000 events in one request; 40001 (HTTP 400) means no permission to operate the advertiser account; 40100 (HTTP 401) means the rate limit was reached; 40104 (HTTP 401) means the access token is empty [M].

Sources: F823, F824, F825, F826, F827

#### From Events API 1.0 to 2.0

Events API 1.0 had separate endpoints for web (`/pixel/track/`, `/pixel/batch/`), offline (`/offline/track/`, `/offline/batch/`) and app (`/app/track/`, `/app/batch/`) events [M]. As listed on 17 December 2026, TikTok's changelog says version 1.0 was introduced on 15 August 2022 with availability ending in the second half of 2024, a period that has passed, while the pages are still published; version 2.0 was introduced on 18 July 2023, and no end date is announced [M]. In 1.0 the web call needed a pixel code, an event and a `context` (used to attribute events to campaigns); the click ID lived in `context.ad.callback` and the cookie in `context.user.ttp` [M]. In 2.0 these became top-level `event_source`, `event_source_id` and `data`, with the click ID in `user.ttclid` and the cookie in `user.ttp` [M]. Build new work on 2.0; the older pages are useful mainly for reading an integration that still calls them [I].

Sources: F828, F782, F829, F830, F831, F832, F787, F833, F834

### 2.7 Deduplication and event match quality

#### Why one purchase can arrive twice

When you run the Pixel and the Events API together (section 2.6), both channels can report the same real-world action. A customer places one order; the browser sends a Purchase event and your server sends a Purchase event for the same order. TikTok has received two records and, unless told otherwise, has no way to know they describe one order [I]. [**Deduplication**](14-glossary.md#deduplication) is how TikTok recognises the two records as one and keeps one.

The platform says deduplication is required when an advertiser uses both channels to send duplicate copies of the same conversion. It is not needed when the two channels send different events with no overlap [M]. For example, the browser sends page views and the server sends only purchases: nothing overlaps, so nothing needs removing [I].

#### How deduplication works: the event ID

The key is the [**event ID**](14-glossary.md#event-id) (`event_id`): a label you generate for each action, such as an order number. The platform's rule is that the `event_id` must be sent as a parameter through both the Pixel and the Events API for deduplication to happen [M]. Browser and server copies of an event must carry the same event ID so TikTok can de-duplicate them [M]. The platform's Adobe guide adds that both copies must use the same Pixel Code and event name [M]. The developer page states the full key: the event source ID (the Pixel Code, for web events), the event name and the `event_id` together [M]. For Events API 2.0, `event_id` may be hashed or unhashed, and it is required when web events come from both the Pixel and the Events API, or when CRM events come from both the Events API and a CSV upload in Events Manager [M].

A random number can serve as the event ID, but it must be the same value in the browser event and the server event for deduplication to work [M]. This is the hard part in practice: the browser creates the ID, and your server has to receive the same ID, not make up its own [I].

| Case | What the platform says about timing |
|---|---|
| Two Pixel events with the same event and `event_id` | Deduplicated when the second arrives within 48 hours of the first [M] |
| Two Events API events with the same event and `event_id` | Deduplicated when the second arrives within 48 hours of the first (Help Center) [M] |
| A Pixel event and an Events API event with the same event and `event_id`: Help Center wording | Merged or deduplicated when the second arrives more than 5 minutes after the first and within 48 hours; the page does not say what happens in the first 5 minutes [M] |
| The same case: developer page wording | The first event received is kept. Later events with the same event source ID, event name and `event_id` that arrive within 48 hours of the first are discarded. A duplicate arriving within 5 minutes of the first is merged into it where possible, for example adding an email the first copy lacked [M] |
| Adobe extension | A duplicate arriving within 5 minutes is merged into the first event if the first event lacks the data field; a duplicate arriving within 48 hours of the first is dropped [M] |

The two TikTok pages describe one rule, and only the developer page states the first 5 minutes. The Help Center page gives the Pixel-plus-server window as later than 5 minutes and within 48 hours, and says nothing about an earlier arrival; the developer page says an arrival inside 5 minutes is merged into the first copy and a later one inside 48 hours is discarded [M]. This module follows the developer page, because it covers both cases [I]. The Help Center page as rendered on 17 December 2026 also does not mention cookie-based deduplication or how to check the result; the developer page covers both (see "How deduplication decides, step by step" below) [M]. Caveat: the Help Center page's own embedded data holds a second version of the article that does describe the 5-minute merge and cookie-based deduplication, so TikTok may serve both versions and the gap may be one of page versions rather than of rules [M]. Two further differences: the Help Center page names the event name and `event_id` as the match, while the developer page also includes the event source ID (the Pixel Code for web); and the developer deduplication page labels `event_id` as recommended, while the Parameters page and the web setup guide call it required when web events come from both channels [M]. Treat `event_id` as required in that case [I].

Sources: F767, F768, F769, F770, F771, F772, F872, F776

Worked example [I]. Order 10482 is placed at 14:00 on a shop that sends both channels. The Pixel sends a Purchase with `event_id` `order-10482` and value 50.00 USD. At 14:20 the server sends a Purchase for the same order, also with `event_id` `order-10482`. Same event, same ID, second arrival 20 minutes after the first (after 5 minutes, within 48 hours): TikTok treats them as one purchase worth 50.00 USD. Now suppose the server had generated its own ID, `srv-9931`. The IDs differ, so TikTok keeps both. Across 100 orders of 50.00 USD each, the account would show 200 purchases and 10,000 USD of value instead of 100 purchases and 5,000 USD: double the true figure. A server copy arriving more than 48 hours after the first would also fall outside the stated window [I]. If the server copy had instead arrived within 5 minutes of the Pixel copy, the developer page says TikTok would try to merge its data into the first copy, for example adding an email the first copy lacked [M]; the order would still count once [I].

Sources: F770, F771

Where this appears in the product and in partner tools:

| Tool | What the page says |
|---|---|
| Events Manager Google Tag Manager setup flow | Creates the `event_id` variable automatically [M] |
| Adobe | Deduplication relies on the Pixel Code, event name and event ID from both the TikTok Pixel and the Adobe extension. `event_id` must be present in all overlapping events. CompletePayment sent from both needs deduplication unless the channels send non-overlapping events [M] |
| Segment | The Conversions destination maps `messageId` to Event ID by default. The server-side Event ID mapping must match the client-side TikTok Pixel destination's mapping, and you must confirm the mapping for both destinations [M] |
| Tealium | Deduplication using Event ID must be enabled. Automatic Deduplication in the Events Connector requires the Generate Event ID option on the Pixel tag [M] |
| mParticle | `event.source_message_id` is the default event ID, with `event_id` as the fallback [M] |
| Events API Gateway | Avoids duplicates by matching IDs such as `event_id` and `_ttp` [M] |
| AnyTrack | The TikTok Pixel should be removed from the website, to avoid duplicate browser and server data [M] |

A related cause of double counting is not channel overlap but a single channel firing twice: duplicate or overlapping URL keywords in an event rule can make an event fire more than once [M]. Check this when a single channel shows too many events [I].

Common mistakes [I]: a server ID that differs from the browser ID; setting up the mapping on only one of two destinations; and treating every event type the same. The platform's example is that the Purchase event applies when placing an order and paying are the same step [M].

Sources: F484, F485, F486, F487, F488, F512, F513, F517, F510, F511, F514, F499, F530, F531, F532, F533, F534, F535, F536, F526, F407, F516, F509, F508, F573, F574, F773, F774, F775, F776

#### Advanced Matching: giving TikTok more to match on

When an event arrives, TikTok tries to link it to a TikTok user. Cookies help (section 2.8). **Advanced Matching** adds customer details from your own site to the event. When it is on, the Pixel sends hashed customer email addresses and phone numbers to TikTok [M]. Turning it on means you agree to share customer data with TikTok, which can include email, phone number, name and location [M]. The platform says to make sure your privacy policy reflects how you use customer data [M]. Advanced Matching is optional and is available through the Pixel [M]; it can be set to Manual or Automatic when setting up the Events API or the Pixel [M].

**Hashing** means turning a value into a fixed-length string with a one-way function. The platform uses SHA-256, and Advanced Matching data (such as email and phone) is SHA-256 hashed before it is sent to TikTok, over HTTPS [M]. For the Events API, email and phone must be hashed before they are sent, and external IDs must be hashed too [M]. TikTok's postback page says to always hash email and phone before sending [M]. The partner tools (mParticle, RudderStack, Hightouch) hash for you under the settings described on their pages [M]. IP address and user agent are the exceptions: they are sent non-hashed [M].

A vendor guide adds that match quality depends on sending a hash of a valid, normalized email address rather than the raw address or a malformed one [P]. The developer documentation gives the steps: for email, trim spaces at both ends, lowercase, then hash with SHA-256; for phone, convert to E.164 (a plus sign, the country code, and no spaces, parentheses, letters or other symbols), then hash with SHA-256 [M]. The Advanced Matching help page adds that Manual mode needs code for each tracked event, while Automatic mode detects form fields on pixel pages [M].

| | Manual Advanced Matching | Automatic Advanced Matching |
|---|---|---|
| What it does | You write code that passes customer data with each tracked event | The Pixel detects form fields on pages where it is installed and hashes what customers enter |
| What it needs | Code per event and developer resources | The Pixel installed first, and on each page where you want it; it only activates when a designated event happens on a Pixel page |
| Best for | Regulated or sensitive industries such as financial services or healthcare; also when customer details go to third-party payment platforms such as PayPal or Google Pay | Pages where first-party customer data is collected |
| Address data | Whatever you send | City, state, zip code and country only; street details are not collected |

TikTok recommends using both Manual and Automatic together when possible, for the Pixel and the Events API alike [M]. If you use a partner integration, Advanced Matching must be turned on in the pixel settings of the partner platform [M]. For better Advanced Matching results, first-party cookies should also be on (section 2.8) [M]. Because third-party cookies are being phased out, TikTok recommends also activating Advanced Matching [M].

Data-sharing levels in shop integrations show how these pieces stack: Standard uses the Pixel with Advanced Matching off and shares browsing behaviour only; Enhanced uses the Pixel, Events API and Advanced Matching; Maximum combines all data-sharing options, including server-side APIs and the Pixel [M].

Sources: F466, F467, F468, F469, F470, F471, F472, F473, F474, F475, F476, F477, F478, F479, F480, F493, F494, F495, F496, F497, F498, F500, F502, F503, F507, F523, F525, F527, F482, F483, F415, F559, F560, F563, F584, F546, F777, F778, F779, F780

#### Event match quality: what it measures and how to raise it

[**Event match quality**](14-glossary.md#event-match-quality) (EMQ) is the name partner guides use for how well the identifiers on your events let TikTok link each event to a TikTok account [I]. The more identifiers you send, and the cleaner they are, the more events can be matched. TikTok's Events Manager help page shows an EMQ Score on each data connection's Overview tab and describes it as a weighted average of the coverage values of all match keys; it gives no scale and no thresholds, and mentions no separate match rate figure [M]. The page does not define coverage; the likely reading is the share of your events that carry each key [I]. No page found gives the weights, so this section covers the levers the pages name [I].

Levers the platform names:

1. **Pass all relevant match keys**, as TikTok recommends for the Events API [M]. DataHash recommends selecting as many user data fields as possible, and lists its minimum recommended website fields: email, phone, first name, last name, state, zip code and client user agent [M].
2. **Turn on Advanced Matching**, Manual and Automatic together [M].
3. **Turn on first-party cookies** in the pixel settings and pass the cookie values through the Events API (section 2.8) [M].
4. **Use the Pixel and Events API together.** The recommendation to pair first-party cookies and Advanced Matching comes with a dual setup [M].
5. **Send the IP address and user agent** from the server, which you must configure yourself [M].
6. **Send an identifier at all.** On mParticle, an event with none of email, external ID or phone is not forwarded [M].

Offline events, audiences and Match Booster also use matching, with their own field lists. Segment mode custom audience matching fields are IDFA_SHA256, IDFA_MD5, GAID_SHA256, GAID_MD5, EMAIL_SHA256 and PHONE_SHA256, and enabling Match Booster in TikTok is the way the Hightouch page says to raise audience match rates [M]. Section 2.11 covers offline matching.

Sources: F490, F519, F576, F474, F480, F560, F589, F583, F429, F527, F720, F522, F524, F781

#### Matching keys, one by one

A **match key** is a piece of information on an event that helps TikTok link that event to a TikTok user or to an ad click. An event with no key is still received, but TikTok has little to tie it to a person or a click [I]. TikTok recommends including several kinds of matching data, for example Advanced Matching fields, the click ID and cookies, to improve targeting and optimization accuracy [M]. The table shows each key as the Events API 2.0 pages state it, and whether it is hashed.

| Key (field) | What it is | Hashed? | Rules the pages give |
|---|---|---|---|
| ttclid (`user.ttclid`) | The TikTok Click ID: added to your landing page address when someone clicks a TikTok ad, and unique to that click | No | Web only. It stays valid for the click-through window set in Attribution Manager. It can be up to 1,000 characters long, so do not cut it [M] |
| ttp (`user.ttp`) | The value of the `_ttp` first-party cookie that the Pixel saves on your domain when first-party cookies are on | No | Web only [M] |
| email (`user.email`) | The customer's email address, as one value or a list | Yes, SHA-256 | Trim spaces, lowercase, then hash. Web, app, offline and CRM events [M] |
| phone (`user.phone`) | The customer's phone number, as one value or a list | Yes, SHA-256 | Convert to E.164 first (for example +12133734253), then hash [M] |
| external_id (`user.external_id`) | Your own identifier for the person, such as a loyalty ID or user ID | Yes, SHA-256 | Web and CRM events on the Parameters page [M] |
| ip and user_agent | The public IP address and the browser or app description of the device | No | IPv4 and IPv6 both work. TikTok recommends sending both together. The Pixel shares them by default; for the Events API you set them up yourself [M] |
| first_name, last_name, zip_code | Name and postcode | Yes, SHA-256 | Lowercase first; US zip codes use the first 5 digits. Web only, listed on the Parameters page but not in the web setup guide's user table [M] |
| city, state, country | Place | No | Lowercase; US states as two-letter codes; country as a lowercase two-letter ISO 3166-1 code such as us. Web only [M] |
| idfa, idfv, gaid | Device advertising IDs, for app events | Raw or SHA-256 | Raw IDFAs uppercase, raw GAIDs lowercase, SHA-256 values lowercase [M] |
| att_status | Whether the iOS user allowed app tracking | Not applicable | If it is DENIED, TikTok does not use personal data such as email or phone in that event for user-level matching [M] |

So the hashed keys are email, phone, external_id, first_name, last_name and zip_code; the others are sent as they are [M]. Hash first and send the hash, never the raw value: an unhashed value in a field that needs SHA-256 can make the whole request fail with error 40002 [M]. The Help Center matching page lists five keys in plain words: Click ID, hashed email and phone, hashed external ID, IP address with user agent, and the first-party cookie value [M].

Sources: F835, F836, F837, F838, F839, F840, F841, F842, F843, F844, F826, F845, F846, F777, F778, F847, F848, F849, F850

#### The ttclid, the _ttp cookie and the external ID in practice

- **ttclid.** TikTok strongly recommends sending it back with every web event [M]. There are three ways to keep it during a visit: leave it on the address and send the full URL in `page.url`, which the API backend reads; let the Pixel store it in a first-party cookie, also named ttclid, on your domain; or read it from the landing address yourself and keep it in a cookie, session storage or local storage [M]. If you store it yourself, the guide suggests a lifetime of 28 days or more and overwriting the value whenever a new ttclid appears, because TikTok applies the expiry from your attribution window [M]. To tie a later visit on another device to the click, you can keep it in your own database against the customer once they are identified, again replacing it on each new click [M]. You may remove the ttclid from visible addresses with a short script, as you would other parameters [M].
- **_ttp.** With first-party cookies on in the Pixel settings, TikTok stores a unique ID in a first-party cookie named `_ttp` on your domain. If you also run the Pixel, read it from the cookie request header on your server and send it as `user.ttp` [M].
- **External ID.** It represents a person on your side, such as a customer ID or loyalty card number [M]. TikTok's example: a visitor views a product and the Pixel sends the hashed external ID with hashed email or phone; TikTok uses the hashed details to find a match; days later the Events API sends a purchase carrying only the external ID, and TikTok can tie it to the earlier browsing [M]. TikTok says it improves match rates, optimization and cross-device measurement, and that you should also set up Manual and Automatic Advanced Matching [M]. To stop TikTok using it, remove the `external_id` field from your setup [M].

Sources: F833, F851, F852, F853, F854, F855, F834, F856, F857, F858, F859, F860

#### How deduplication decides, step by step

1. **Build the key.** TikTok compares the event source ID (the Pixel Code for web events), the event name and the `event_id`. Events that share all three are copies of one event [M].
2. **Keep the first.** The first copy received is kept [M].
3. **A copy within 5 minutes is merged.** The developer page says TikTok tries to merge its data into the first copy; an email missing from the first copy can be added from the later one [M]. The Help Center page as rendered does not describe this window; its embedded data does (see the caveat under the table).
4. **A later copy within 48 hours is discarded.** Copies with the same key received within 48 hours of the first are dropped [M]. A copy after 48 hours is outside the stated window, so it can count again [I].
5. **No `event_id` from the Events API but `_ttp` sent: cookie-based deduplication.** TikTok tries to deduplicate using the Pixel Code, the event name and the `_ttp` value; after the first unique event, matching events in the next 5 minutes are dropped. It drops only Events API events, never browser Pixel events, and only when the Events API payload has no `event_id`, so leave `event_id` out of the payload if you want to rely on it. First-party cookies must be on in the pixel settings [M]. This is a separate 5-minute window from the one in step 3 [M].
6. **No `event_id` and no cookie.** Nothing links the two copies, so both count [I].

To check the result, the pixel detail page shows Browser (Pixel only), Server (Events API only) and Server & Browser (the same event from both channels, counted once) figures, and an Event Health page covers events connected both ways [M]. TikTok's verification guide says to set up deduplication whenever both channels are used so that measurement and reporting do not double count [M].

Sources: F775, F770, F771, F772, F861, F862, F863, F864, F767

#### What lowers match quality

Match quality is how well your events can be tied to TikTok users (see above). These are the causes the pages support, with our own reading marked [I]:

- **Few or no keys.** Each key you leave out removes something TikTok could match on; TikTok recommends several kinds together [M]. Its guide asks for both email and phone on all visitor events, captured early in the funnel, for example at login [M].
- **Missing IP address and user agent on server events.** The Events API does not share them by default; TikTok recommends both [M].
- **First-party cookies off.** There is then no `_ttp` to send, and a diagnostic card in Events Manager gives this as an example issue, with the action Enable first-party cookies [M].
- **A lost or cut ttclid.** It is a web matching key tied to the click; if your site drops it on redirects or truncates it past 1,000 characters, it cannot match [I]. TikTok's guide lists ways to keep it [M].
- **Wrong formatting before hashing.** A value that is not trimmed, lowercased or in E.164 form gives a different hash from the one TikTok expects, so it is unlikely to match [I]. The guides give the exact recipe [M].
- **Unhashed values in hashed fields.** These can get the request rejected [M].
- **iOS tracking denied.** If `att_status` is DENIED, TikTok does not use email or phone in that event for matching [M].
- **Limited data use.** Events flagged for LDU are not used for optimization (section 2.8) [M].
- **Only external IDs with nothing to match them to.** TikTok matches an external ID through earlier events that carried hashed email or phone or cookie data, so an external ID alone, with no earlier match, has less to work with [I].
- **Missing metadata that Diagnostics flags.** Examples the help page names are missing parameter data and a missing content ID [M].

The EMQ Score summarizes key coverage but is not a list of faults; read Diagnostics for named issues, and Test Events for payload problems [I]. The Events Manager help page also says that Event Status is Active when an event was shared in the last 7 days and No recent activity otherwise, that Connection Method shows browser only, server only or both, and that Last Received is not real time [M].

Sources: F835, F860, F840, F865, F848, F826, F844, F866, F856, F867, F868, F778, F777

### 2.8 Cookies and first-party data

#### What a cookie does for the Pixel

A cookie is a small piece of text a website stores in a visitor's browser so that it can recognise the same browser later [I]. The Pixel uses cookies so that an action on your site (a purchase) can be tied back to the same browser that earlier clicked or viewed an ad. Without such a link TikTok cannot say which ad led to the action [I].

| | [**First-party cookie**](14-glossary.md#first-party-cookie) | Third-party cookie |
|---|---|---|
| Who creates it | Your website | TikTok, from a different domain than yours [I] |
| What it recognises | A person on your domain only | A person across different websites |
| Setting | Can be turned off in the pixel settings | Used by default; used to match events across different websites |

The platform's pages agree on the table but differ on how first-party cookies are described. The page on using cookies with the TikTok Pixel says first-party cookies are on by default and can be turned off in pixel settings. The TikTok Pixel overview page says first-party cookies are optional and third-party cookies are on by default. The best-practices page for Advanced Matching says first-party cookies should be toggled on in the pixel settings, and the Pixel Helper page says they must be turned on under Events Manager settings, Cookie Info. The pages disagree on whether the toggle starts on or off for a given pixel, so open the pixel's settings in Events Manager and check the toggle yourself [M].

The default setting uses both first-party and third-party cookies [M]. You can choose third-party only and turn off first-party, but the platform says doing so will not maximize the Pixel's matching and attribution [M]. Pairing first- and third-party cookies with Advanced Matching improves Pixel performance [M]. Two behaviours to know [M]:

- If you turn first-party cookies off after having them on, no new first-party cookies are set from then on, but existing ones keep working until they expire.
- Cookies expire 13 months after being set on a browser or after they were last used. Example [I]: a cookie set on 10 January 2026 and last used on 5 June 2026 would expire on 5 July 2027.

Allowing cookies does not change the Pixel's conversion windows (the time after an ad interaction in which a conversion still counts) [M]. Where advertisers use the TikTok Pangle Ad Network, the Pixel may also collect Pangle cookies to measure campaigns [M]. The cookie help page lists partner platforms eligible for first- and third-party cookies, starting with WooCommerce, WordPress, BigCommerce and Shopify [M].

#### Passing cookies to the Events API

The Events API has no browser to hold cookies, so you pass cookie values to it. First-party cookies can be passed through a dual Pixel and Events API setup to improve matching [M]. Third-party cookies can be passed to the Events API as an `external_id` parameter [M]. External IDs must be hashed before they are sent [M]. Assisted Events can automatically add new events and turn on Automatic Advanced Matching and first-party cookies [M].

For first-party setups on your own domain, DataHash currently lists Cloudflare, GoDaddy and AWS as Domain Manager partners for subdomain DNS setup [M].

Decisions this drives [I]: leave first-party cookies on unless a legal or policy reason says otherwise; pass the cookie values from the browser to your server so the server event carries them; and test whether the server event shows them (section 2.12).

Sources: F567, F568, F569, F582, F583, F560, F581, F591, F592, F593, F595, F596, F587, F590, F594, F662, F589, F588, F563, F564, F575

#### Consent, privacy and legal duties

Cookies and consent are linked by law, and the platform places the duty on you:

- Advertisers must give notices and obtain consents as required by law when using Pixel cookies [M]. Advertisers choose and implement the consent solution that fits their jurisdiction [M].
- Where consent is legally required, the website must disable cookies when a visitor declines, using a tag manager or a consent management platform. A tag manager or consent platform should control whether the Pixel base code fires [M]. Without developer resources, use a third-party consent management platform [M].
- The Pixel's **Hold Consent** command delays data collection until the user makes a choice. Under it, the Pixel queues events and sends nothing until consent is explicitly granted [M].
- When a user revokes consent, TikTok stops all future data collection for that user on the website [M]. The cookie help page adds that it also deletes data previously collected for that user [M].
- Partner tools have their own switches: in Elevar, enable consent mode and select consent categories if consent is required; SignalSight's script should be activated only when users have given consent under your consent framework [M].
- Do not send sensitive visitor data when setting up events [M].
- TikTok states it complies with Apple's App Tracking Transparency framework where applicable on iOS [M].

Other facts that affect whether events arrive: if your site uses a Content Security Policy (CSP, a browser rule listing which domains a page may talk to), review the developer documentation for extra setup steps [M]. IPv6 support is on by default for all Pixels, and CSP users may need minimal action [M]. Sites with restrictive CSP headers may need to allow the new IPv6 domain to avoid console errors, and the `script-src`, `img-src` and `connect-src` directives should include `anlytics-ipv6.tiktokw.us` (spelling as the help page gives it) [M]. If the CSP blocks that endpoint, analytics events may not reach TikTok [M].

Sources: F565, F556, F566, F571, F597, F553, F554, F555, F570, F578, F586, F572, F557, F562, F736, F737, F602, F603

#### Limited data use (US state opt-outs)

**Limited data use** (LDU) lets you flag events so that TikTok limits how it processes them. It exists to help advertisers honour a person's opt-out of the sale or sharing of personal data under certain US state privacy laws, and TikTok applies it only when the event happened in an eligible location [M]. The guide lists 19 states: California, Colorado, Connecticut, Utah, Virginia, Iowa, Minnesota, Tennessee, Maryland, Delaware, Florida, Montana, Nebraska, New Hampshire, New Jersey, Oregon, Texas, Indiana and Kentucky [M]. To flag an event in Events API 2.0, add `limited_data_use` set to true to that event; the IP address must be included in the data you send [M]. TikTok warns that LDU may reduce audience sizes in those states and campaign effectiveness, because LDU data is not used for optimization [M]. The guide tells businesses to consult their own legal advisors [M]. Do not treat the flag as a substitute for the consent steps above [I].

Sources: F869, F870, F871, F866, F793

### 2.9 Connecting Google Analytics and other sources

#### What the Google Analytics connection is

Google Analytics (GA) is a web-analytics product from Google. In Events Manager you can connect a GA property (a tracked website or app) to TikTok so that purchases GA records are passed to TikTok as conversion data [M]. It is a way to send purchase data without writing Pixel or Events API code on the site, if the site already uses GA [I].

What it can and cannot do, as the help pages state it:

- **Only purchases.** The integration currently supports only purchase events; other event types may be added later (as of December 2026, per the page as found) [M]. It cannot send add-to-cart, lead or other events [I].
- **A key event named purchase is required.** Each GA property you connect must have `purchase` set as a key event, or it will not pass conversion data [M].
- **Which traffic is sent.** The "All traffic" option sends purchases attributed to all channels, not only TikTok. The "TikTok traffic only" option sends only purchases GA attributes to TikTok traffic [M].
- **Only chosen properties.** Properties you select are shared with TikTok; unselected properties are excluded [M].
- **Optimization may be gated.** Campaign optimization for the GA connection may need additional allowlisting from TikTok [M]. Whether your account is allowlisted is not something the help pages let you check [I].

#### Setup steps and permissions

1. The Google account you use to authorize the connection needs Viewer access or higher on the GA account and on each property to connect. Account-level access alone is not enough, because permissions are also checked per property [M].
2. Mapping a property requires at least Viewer permission on that property for your Google email [M].
3. Select the properties to connect, and confirm each has `purchase` as a key event [M].
4. Decide on **auto-append**. Authorizing it lets TikTok add `utm_source`, `utm_id` and `utm_content` to destination URLs when a new GA connection is set up [M]. UTM parameters are tags on a link's address that tell analytics software where a visit came from [I]. Example [I]: an ad pointing to `https://shop.example/summer` would reach the visitor as `https://shop.example/summer?utm_source=…&utm_id=…&utm_content=…`, with TikTok filling in the values. `utm_content` is recommended when `utm_id` is not available [M].
5. Choose All traffic or TikTok traffic only.

If something fails, allow up to 24 hours for the system to retry before reconnecting [M]. The platform's separate warning about a destination URL mismatch does not stop you from submitting campaigns [M].

Common mistakes [I]: connecting with an account that only has access to the GA account but not to each property; forgetting the `purchase` key event; and expecting non-purchase events to flow.

#### Other sources

The same Events Manager path supports other ways to bring data in: partner integrations (section 2.10), tag managers and data platforms (section 2.5), the Events API (section 2.6) and offline sources (section 2.11). To connect an offline partner, choose one available in your region and follow its instructions or contact the partner directly [M].

Sources: F481, F609, F697, F699, F700, F698, F610, F743, F606, F608, F604, F739, F605, F735, F611

### 2.10 Catalog and shop platform events

Module 07 covers catalogs in detail. This section covers only what the signals must contain so that events match catalog items.

#### Why events must match catalog items

A product catalog is a list of the items you sell, each with an ID (a SKU, or stock-keeping unit). Catalog-driven ads show the products people viewed or might want. For that to work, an event such as "viewed product" must name the product in a way TikTok can look up in your catalog [I]. The platform's rule: for Video Shopping Ads and Catalog Management, events must include the Content ID and Content Type parameters [M]. When using Video Shopping Ads, Content ID must match the SKU ID in your catalog, and in the same format [M]. Parameter values must match the corresponding values in your catalog for full effect [M].

| Parameter | What to send | Where it comes from |
|---|---|---|
| `content_id` | The item's SKU ID, in the same format as in the catalog. Use only valid unicode characters, without control or function characters | Catalog [M] |
| `content_type` | `product` for individual items, or `product_group` for product groups, matching how the catalog feed is configured | Catalog feed setup [M] |
| `value` | An optional number giving the total price of the order or items sold | Order [M] |

On Elevar, select Product Group when sending product IDs and Product when sending Variant IDs [M]. For travel catalogs, `content_type` accepts hotel, flight and destination; for a hotel catalog `content_id` must match the `hotel_id` field, for a flight catalog it is the origin and destination airport codes in IATA form such as SFO:JFK, and for a destination catalog it must match `destination_id` [M]. Beyond the three required travel events, TikTok recommends sending every event in the user journey [M]. For Automotive Ads, adding `content_id` is highly recommended at minimum [M].

Items must be in stock to be advertised: availability is required, and items marked out of stock cannot be advertised [M]. Haravan syncs inventory automatically so that out-of-stock items do not waste budget [M].

#### Catalog match rate

**Catalog match rate** is the share of your events whose content ID matches a catalog item; the help pages describe it as a check on how well events and catalog line up, without giving a formula [I]. Facts [M]:

- It currently supports three event types: ViewContent, AddToCart and CompletePayment.
- The `content_id` of events must use the same format as the SKU ID in the catalog.
- After a catalog and event source are first connected, the match rate may take several days to stabilize.
- It should stay about the same over a 7-day lookback window. Replacing the catalog or large product-volume changes can affect it; changes of plus or minus 20% can indicate a misconfiguration.
- From May 31, 2024, catalog match rates are matched to the origin country of the catalog.

Worked example [I]. The match rate was 90% last week. This week it reads 68%, a 22-point fall. The platform's plus-or-minus 20% signal would flag this, so check whether events send IDs like `SKU-1001` while the catalog stores `1001`.

Pixel Upload can build catalog items from Pixel events; section 2.2 covers it. The Asset Manager for Smart+ Catalog Ads (available globally to advertisers who sell products on TikTok and use Smart+ Catalog Ads) shows in a status bar on the Ads Manager homepage whether events, catalog and creative are set up. Smart+ Catalog Ads require uploaded video creative assets added through the Creative Library. After all three are connected, "Create your first campaign" starts the flow [M].

#### Shop platform integrations

| Platform or topic | What the help pages say |
|---|---|
| Shopify | Listed as a partner supporting Pixel and Events API integration [M]. For website conversions the Shopify method means selecting Shopify and entering your Shopify URL; it requires logging in to Shopify from a mobile browser and installing the TikTok Shopify channel app [M]. Installing the Pixel through the TikTok app in Shopify gives the most advanced Pixel setup and automatic updates [M]. The Maximum data-sharing level adds Shopify APIs and In-App Shopify Checkout, which is in beta and not available to every advertiser; merchants can opt out at any time through the TikTok App on Shopify [M] |
| Shoplazza | The plugin pushes product catalog data to TikTok automatically. Catalog sync is set up under Catalog by clicking Create New [M] |
| Salesforce Commerce Cloud | Setup can create or link your TikTok for Business account, Ads Manager and Business Center, install the Pixel and Events API, and sync your catalog. The cartridges come from Salesforce's Partner LINK Marketplace [M] |
| Google Tag Manager setup | Items with the same names as existing tags, variables or triggers are skipped on publish to protect production settings [M] |
| Availability | Some integrations are only in listed countries or markets (PrestaShop, OpenCart) [M] |
| Elevar | Subscription sellers can send first-time orders only, or first-time plus recurring. Blocking some transactions auto-blocks return and exchange orders from the selected channels. Remove any pre-existing TikTok setup before going live. The existing Pixel must not have been created via the Shopify method [M] |

To change a web data connection's settings, open its detail page and click the Settings tab [M]. To disconnect, remove TikTok from the integration management page of the e-commerce platform and press Disconnect. Uninstalling the TikTok App before disconnecting can cause problems. Business Centers, ad accounts, pixels and catalogs, and any TikTok for Business account created during onboarding, still exist afterwards [M].

#### TikTok Storefront (Shopify)

As of December 2026, per the FAQ as found: TikTok Storefront for Shopify is in testing and not available to all users. A launch needs at least 1 product, with a recommended minimum of 5 and a maximum of 1,000. TikTok reviews products for compliance, relevance to the video and user experience. Multi-variant products can be synced. Purchases complete on the seller's website, not in the TikTok app. Product links are visible only in the user's local region while the video is visible globally. To track sales in Shopify analytics the Shopify Pixel must be installed first. Driving ads to Storefront is not yet available; it is being developed through Video Shopping Ads. In the US and UK, paid support for organic product-link videos can be added with the Promote feature; in the UK and Indonesia, with Spark Ads, where product links replace the call to action [M].

Actions on a TikTok Instant Page are automatically measured [M]. To set up a Promote website campaign, choose the Get sales tab under Choose your goal [M].

Sources: F631, F632, F621, F645, F649, F634, F648, F709, F751, F752, F620, F622, F623, F624, F693, F744, F644, F618, F633, F635, F636, F637, F638, F614, F615, F616, F617, F646, F639, F640, F661, F625, F626, F627, F619, F641, F652, F760, F642, F722, F745, F577, F753, F754, F651, F643, F629, F630, F561, F740, F741, F653, F654, F655, F656, F657, F658, F659, F660, F762, F763, F764, F430

### 2.11 Offline events and conversion lift data

#### What offline events are

An [**offline event**](14-glossary.md#offline-event) is a conversion that happens outside your website or app, for example a purchase in a physical store or a sale closed by phone, which you report to TikTok afterwards [I]. They are collected in an offline event set (a container in Events Manager, found under Offline Events, not Web Events) so they can be matched to people who saw your ads [M]. The offline data you send is matched to the offline event set throughout your ad campaigns [M].

The offline events available on the Pixel are Purchase, Contact, Subscribe, Lead, Add Payment Info, Add to Cart, Add to Wishlist, Complete Registration, Download, Initiate Checkout, Search and View Content [M].

#### Three ways to get offline events to TikTok

| Method | What the platform says |
|---|---|
| Events API for Offline | Developers send offline events from your system. This is the route when you have no data partner [M] |
| Partner integration | TikTok offline conversion data can be uploaded and managed securely through an approved data management partner such as LiveRamp. Choose a partner available in your region [M] |
| Manual upload | Without API resources or a partner, upload a file in Events Manager [M] |

For a partner sending on your behalf, give the partner the offline event set ID and the access token from Events Manager [M]. An event set ID is required to sync offline events, and the Hightouch page says offline event syncing is allowlist-only and needs TikTok approval [M].

#### Requirements for an offline event

- At minimum an event name and one user property, such as email or phone [M]. Only email- or phone-based personal data is supported for offline events [M].
- Identity fields (emails, phone numbers) must be SHA-256 hashed [M]. Hashing is explained in section 2.7.
- Include timestamps, order IDs and item numbers where possible so duplicate events can be removed [M].
- Hightouch sends up to 100 offline events per API call [M].

#### Manual upload steps

1. Prepare a comma-delimited CSV file. The first row must be a header with column names matching offline events [M].
2. Check file size. The same help page (on the Events API for offline) states two limits: 50 MB in its "before you begin" section, and ".csv only, 10 MB maximum" in the upload steps. The platform's page disagrees with itself, so keep files under 10 MB to be safe [M][I].
3. Upload in Events Manager. Results can take a couple of hours to appear [M].

Turning on the **Auto-tracking** toggle makes all future campaigns in the ad account use that offline event set for measurement and attribution [M]. The toggle affects every future campaign, so decide before switching it on [I].

#### Conversion Lift data sources (pointer to module 10)

Module 10 covers how to run lift studies. The signals side: a Conversion Lift Study compares test and control groups to calculate how many additional conversions your ads drove [M]. TikTok recommends the Events API as the data source, capturing online and offline events across app and web [M]. TikTok Shop as a data source measures on-platform shopping conversions automatically, with no external connection [M]. A study can use one source or several [M]. It supports conversion objectives such as website purchases, app installs or offline sales; needs a campaign that runs long enough for statistically significant data; and can cover one campaign or all your TikTok ads [M]. Eligibility requires meeting a minimum ad spend that depends on your objectives and scope; the page gives no fixed amount [M]. It is offered as a managed service for eligible accounts, where TikTok representatives help define objectives, key metrics, duration and the test and control groups [M]. Split tests and Lift studies are not yet available for custom conversions [M].

Sources: F673, F674, F675, F676, F677, F678, F679, F680, F681, F682, F683, F684, F685, F686, F687, F688, F689, F690, F691, F441, F442, F465, F664, F665, F666, F667, F668, F669, F670, F671, F672, F599, F600, F611

### 2.12 Signal-health checklist

This checklist runs in the order install, test, match, deduplicate, monitor. Every line comes from a platform statement given earlier in this module; the number in brackets points to the section.

#### 1. Install

- [ ] Pixel installed, and Events API set up as a second channel (2.2, 2.6). TikTok recommends both together to maximize event coverage and campaign performance [M].
- [ ] No duplicate pre-existing TikTok setup left from an older integration when you go live (2.2, 2.10) [M].
- [ ] Event names are valid. Custom event names may contain only letters, Arabic numerals, underscores and dashes, must start with a letter and cannot end with a space [M].
- [ ] Beyond required events, every step in the user journey is sent where possible (2.10) [M].
- [ ] Purchase is reported with the right event. The Purchase event can be reported as either CompletePayment or PlaceAnOrder [M]. Use Place an Order when ordering and paying are separate steps [M]. Segment's Order Completed maps to CompletePayment [M].
- [ ] `value` is a number such as 100 or 12.34, with no currency signs, letters or commas, and greater than 0 [M]. `currency` is a valid code such as USD [M].
- [ ] No sensitive data. Prohibited data includes health data such as medical conditions, medications or treatments, and financial data such as insurance, tax, income or filing status [M].
- [ ] Consent controls are in place where the law requires them (2.8) [M].
- [ ] On any partner integration, check its own constraints, for example mParticle supports only the CommerceEvent type; RudderStack keeps only TikTok-supported standard fields on custom events and drops every other field, and its Send custom events setting must be on [M].

#### 2. Test

1. **Browser side.** Use the TikTok Pixel Helper Chrome extension to check that the Pixel fires and what event data it sends [M].
2. **Test Events tab.** Use Test Events in Events Manager or Ads Manager to validate changes. Test events run in a live environment that mimics how your website appears in the TikTok app; check them by scanning the Events Manager QR code in the TikTok app's Discover tab [M]. The `test_event_code` is on the Test Events tab of the pixel details page; on server routes you assign it as a parameter in the mapping section (Tealium) or the `testEventCode` property (RudderStack) [M].
3. **Trigger real actions.** If an event shows with count 0, trigger it manually on your site [M]. Use a 100% coupon code or a test credit card to trigger purchase events [M].
4. **Payload Helper.** The Payload Helper for structured payload validation is in the Test Events section of Events Manager [M].
5. **If test events do not fire,** reconfigure the Pixel's event tracking rules or event parameters [M].
6. **Remove the test event code before going live.** Otherwise events are not recorded [M]. Remove it before a production sync as well [M].
7. **Server tests in partner tools** show in real time on the Test Event tab (AnyTrack) [M].

#### 3. Match

- [ ] Advanced Matching is on, Manual and Automatic together, and first-party cookies are on (2.7, 2.8) [M].
- [ ] Email, phone and external ID are hashed with SHA-256 before sending; IP address and user agent are sent for server events (2.6, 2.7) [M].
- [ ] At least one of email, external ID or phone is present on every server event (on mParticle, otherwise the event is not forwarded) [M].
- [ ] Content ID and content type match the catalog, if you use catalog ads (2.10) [M]. The `sku id` uses only valid unicode characters [M].
- [ ] The `__CLICKID__` macro (Elevar) is left exactly as shown [M].

#### 4. Deduplicate

- [ ] Every overlapping event carries the same `event_id` in the browser and the server copy (2.7) [M]. A vendor guide suggests confirming in Test Events that both show the same ID [P].
- [ ] Offline events include timestamps, order IDs and item numbers so duplicates can be removed (2.11) [M].
- [ ] URL keywords in event rules do not overlap, which can make an event fire more than once [M].
- [ ] Single-page-application (SPA) page-view collection: instructions to turn it off are in the Business Developer Documentation if you do not want it [M].

#### 5. Monitor

- [ ] Open Diagnostics (Tools tab in Ads Manager, then Events), and review the Diagnostics section on the Events Manager home page [M]. Fixing the errors and applying the recommended fixes can improve campaign performance and reporting [M]. A diagnostic card can be removed with the three dots and Dismiss [M].
- [ ] The Diagnostics tab also shows types of data and sources TikTok flagged as potentially prohibited [M].
- [ ] After implementation, validate the Events API setup with web diagnostics tools [M].
- [ ] Re-check after any site change, integration change or catalog change; catalog match rate should stay about steady over 7 days (2.10) [M].
- [ ] Auto Event Setup is in beta and available to only a limited number of advertisers, so do not plan around it [M].

Other facts [M]: the Enhanced Data Postback collects only media URLs and descriptions, not image or video content or media interactions; the Google Analytics connection supports only purchase events (2.9); DataHash allows one subdomain per project.

Sources: F706, F754, F694, F607, F693, F518, F710, F711, F724, F725, F612, F759, F528, F703, F721, F723, F585, F705, F707, F712, F718, F727, F726, F613, F431, F708, F692, F713, F715, F719, F714, F520, F527, F720, F634, F709, F717, F691, F509, F738, F729, F730, F728, F765, F704, F696, F636, F637, F702, F695, F697, F716, F543

## 3. Practitioner evidence

#### Why signals matter (2.1) and the events you send (2.4)
Practitioner articles say that conversion volume, tracking gaps and a conversion-count threshold decide whether optimization works. The numbers come from opinion pieces and illustrative sums, not from published account data, and the platform's own pages state none of them.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Agency article on the Journify site, undated | TikTok's learning phase needs roughly 50 conversions in the first seven days of a campaign [P] | Author quotes the platform; no account data shown | Partly supported: a platform page on Smart+ App campaigns says to run at least 7 days to pass the Learning Phase, which is up to 50 conversion events [M] ([source](https://ads.tiktok.com/resources/help/article/best-practices-for-smart-plus-app-campaigns?lang=en)); no page found gives a count for other campaign types |
| Same article | With a 30 USD target CPA (cost per acquisition, the average cost to get one conversion) and a 60 USD daily budget, 60 / 30 = 2 conversions a day, so 14 in seven days, below the 50 needed [P]. To reach 50 in seven days you would need about 7.1 conversions a day, or about 214 USD a day at the same CPA [I] | Illustrative calculation, not account data | The 50 figure is the article's; the arithmetic is simple division |
| Same article | Test three to five creatives from launch rather than one asset [P] | Opinion; no sample | No official fact covers it |
| Same article | If purchase volume is too low for purchase optimization early on, optimize for AddToCart first [P] | Opinion; condition is low purchase volume; no sample | Partly consistent: AddToCart is a standard event and can be an optimization event [M]; the choice rule is the author's |
| Same article | A 10% gap between Events Manager purchases and backend orders is normal; a 30% gap means severely incomplete data [P] | Opinion; compares Events Manager purchases to commerce orders; no sample | Not covered by any platform page found |
| Same article | Brands with meaningful Safari or iOS volume may miss 20 to 35% of conversions before they reach TikTok [P] | Estimate; no sample or period given | The platform confirms browser-based blocking in general [M] but gives no percentage |

Sources: F81, F82, F83, F84, F352, F353

#### Event ID and delivery timing (2.2 and 2.5)

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Usercentrics (vendor documentation for server-side tagging), 2026-11-17 | Each event needs a unique ID that is identical in the browser event and the server event so TikTok can deduplicate [P] | Vendor guide; region not stated | Matches the platform's event_id guidance for GTM [M] |
| Same guide, 2026-11-17 | After parallel tracking is set up, reported web-pixel and server-event data can take some hours to appear [P] | No exact figure given | Consistent with the platform's stated delays (1 to 2 hours for a DataHash setup, up to 24 hours for pixel data) [M] |

Sources: F238, F239

#### Events API and server-side setup (sections 2.6, 2.12)
The practitioner material on setup is two vendor guides and one blog post from a data-tool vendor. None shows test data except where noted.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Usercentrics (vendor, guide published 2026-11-17) | Suggests the server-side TikTok tag fire on all incoming GA4 client events. If server events are missing, check the server-side GTM preview's Outgoing Requests for TikTok API error responses | Server-side Google Tag Manager; region not stated; opinion | No official page found says this; it is a vendor way to implement the server route the platform recommends |
| Usercentrics (vendor, 2026-11-17) | Once server-side tracking is verified, optionally block some browser Pixel tags, for example for logged-in users with rich server data | The vendor calls this advanced and says to approach with caution; no test data | Not covered by an official page. The platform recommends running the Pixel and the Events API together, so this goes beyond the default advice |
| Journify (vendor of a data tool; blog post, date not given) | Says an Events API match rate below 50% indicates significant matching failures; says strong implementations reach 70 to 90% | No source or sample given | No official page found gives a target match rate |
| Journify (vendor) | Reports one brand, Baytonia, saw +80% ROAS (return on ad spend) after adding server-side tracking, same campaigns and budgets | Single brand; period and spend not given | Consistent with the platform's statement that the Events API can capture conversions the Pixel misses; one case does not show a general effect size |

Sources: F452, F453, F454, F455, F456, F457, F458, F459, F411

#### Deduplication and matching (section 2.7)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Usercentrics (vendor, 2026-11-17) | Add an `event_id` parameter to every GA4 event tag using a custom JavaScript unique-ID variable; make the TikTok tag and the GA tag fire on the same triggers so the same ID reaches the server container; in the server-side tag, map the received `event_id` to the Event ID field | Server-side GTM; no test data | Fits the official rule that browser and server copies share one event ID |
| Usercentrics (vendor, 2026-11-17) | In Test Events, the browser and server events for one action must show the same `event_id` to confirm deduplication works | Same guide | A practical check; the official pages give the rule but not this exact check |
| Usercentrics (vendor, 2026-11-17) | Send SHA-256 hashed email, phone and external ID in the Events API tag to improve Event Match Quality; pass a hash of a valid, normalized email rather than the raw address | Same guide | Fits official hashing rules; the "normalized" detail is not spelled out in the official pages found |
| Journify (vendor) | Running a Pixel and Events API without a shared event ID makes TikTok count the same purchases twice | No test shown | Same direction as the official rule that deduplication needs matching IDs |

Sources: F538, F539, F540, F541, F542, F543, F544, F545, F546, F547

#### Targeting and learning window (outside signals)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Journify (vendor) | Start with broad targeting (location and age only) before narrowing to interests; budget changes above 20% and other major edits restart the seven-day learning window; an audience under one million users leaves too little room to learn buyer patterns | Opinion; no sample or test shown | Belongs to targeting and delivery modules; no official page in this module's material states these thresholds |

Sources: F731, F732, F766

## 4. Field hypotheses (untested)

#### Creator-video claims about setup (test these, do not treat as advice)
Creator-video claims in this part mostly restate setup steps. Each is checked against the platform's pages above, and the useful test is to follow the step in your own account.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "Campañas Smart+ de TikTok Ads", undated | Smart+ ad group setup sets the website destination URL, pixel connection, purchase event and optimization event [S] | Open a Smart+ draft (do not publish) and note the fields | Partly consistent with the data connection and optimization event steps [M]; a platform page also states each ad in an upgraded Smart+ ad group can have its own destination URL, product set and up to 50 creative assets [M] ([source](https://ads.tiktok.com/resources/help/article/about-updates-to-smart-plus?lang=en)); other Smart+ specifics not covered in these pages |
| Video "How To Create A TikTok Smart Performance Campaign", undated | Ad group setup requires choosing a pixel and an optimization event such as Conversions or dynamic Value [S] | Same draft check | Partly consistent [M] |
| Video "My $173k/m TikTok Ads Testing Strategy (Smart Performance Campaigns)", undated | Setup configures the pixel connection and the Complete Payment optimization event [S] | Same draft check | Partly consistent: CompletePayment is a standard event name [M] |
| Video "STOP Wasting Money on TikTok Ads", 2026 | Ad group settings require a TikTok pixel data connection to track website conversion events [S] | Check the ad group form with no pixel | Partly consistent with data connection rules [M] |
| Video "The NEW Way To Run TikTok LEAD Ads", undated | Campaign setup requires selecting a pixel to enable lead and conversion tracking [S] | Check the form | Partly consistent [M] |
| Same video | Retargeting setup maps pixel tracking to Complete Registration on a call-booking landing page [S]; presenter's own test | Repeat on a test landing page and watch the event appear in Events Manager | Consistent with CompleteRegistration being a standard event [M]; the mapping is the presenter's choice |
| Video "TikTok Business Center Tutorial: How to Add Users & Assign Access (2026)" | Business Center pixel permissions let you assign pixel assets with Edit Pixel and Pixel Ad Delivery toggles [S] | Open Business Center asset permissions | Partly consistent with edit and shared-pixel rules [M]; toggle names not on the pages found |
| Video "How To Set Up A TikTok Ads Manager & Business Center (in 2026)" | The Business Center Assets tab lets you share pixels across connected Ads Manager accounts [S] | Open Assets and look for pixel sharing | Partly consistent with sharing rules [M] |
| Video "How to Set Up TikTok Events API [Step-by-Step Guide]" | In Web GTM setup, the base code fires as Custom HTML on all page views before specific events are configured [S] | Compare with a GTM container you built | Consistent with the Custom HTML and All Pages guidance [M] |
| Video "TikTok Events API Setup: Get 30-50% More Conversions (Complete 2026 Guide)" | Manual token setup: Business Center > Assets > Events > Web Events > Pixel Settings > Generate Token [S] | Follow the menu path | Partly consistent: the platform places the token in Events Manager Settings, Events API section [M]; the menu path differs and may reflect a different interface |

Sources: F240–F247, F354, F355

#### Creator-video claims confirming where to open things

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "How To Set Up A TikTok Ads Manager & Business Center (in 2026)" | Events Manager opens from Tools > Events in Ads Manager [S] | Click it | Matches the platform [M] |
| Video "How to Set Up TikTok Events API [Step-by-Step Guide]" | Events API configuration requires a pixel ID, an access token generated in Events Manager and a test event code [S] | Look for a test event code field | Token and pixel ID match [M]; test event code not covered by the pages found for this part |
| Video "TikTok Events API Setup On Kajabi 2026" | The access token is under Pixel Settings in Events Manager [S] | Open Pixel Settings | Matches the platform [M] |
| Video "TikTok Pixel & Events API Setup with Google Tag Manager" | Pixel and Conversion API tracking is configured under Tools > Events [S] | Click it | Matches the platform [M] |

Sources: F85, F86, F87, F248

#### Events API and deduplication: video claims
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video: How to Set Up TikTok Events API [Step-by-Step Guide] | Set up both a web Pixel and server-side tracking with event deduplication; event deduplication works by sending the same unique event ID with web and server events so duplicates are discarded | Compare Events Manager purchase counts with your shop's order count before and after turning on the second channel | Matches the platform's recommendation and rule |
| Same video | Advanced matching sends user parameters such as email either SHA-256 hashed or as plain-text data layer variables | Do not test with real customer data in plain text; check what leaves the browser in the Test Events payload | Contradicts the platform: official pages say email and phone reach TikTok only as SHA-256 hashes and to always hash before sending. Treat hashing as required |
| Same video | Server GTM setup uses the Stape tag template, mapping event name, data source, access token, pixel ID, test code and event ID | Follow it on a test property and confirm events in Test Events | A vendor template route; the platform's pages describe the fields, not this template |
| Video: TikTok Events API Setup On Kajabi 2026 | Server-side tracking needs a browser GTM with a GA4 tag, a Server GTM container, a Pixel ID and an access token; the Stape template sends lead conversions from Kajabi thank-you pages | Fire a test lead and check it with a test event code | The Pixel ID and access token parts match the platform; the GA4 and GTM structure is the creator's route |
| Video: TikTok Events API Setup: Get 30-50% More Conversions (Complete 2026 Guide) | Events API recovers 30% to 50% of conversion data lost to ad blockers and Safari restrictions; the purchase payload sends event name, unique event ID, timestamp, value, currency, product contents and hashed user data; deduplication matches by identical event ID, prioritizes the pixel context and discards duplicate server events | Compare events that arrive only through the server with the total over a few weeks | The payload list matches the platform's parts; no platform page found gives a recovery figure; the developer page says the first copy received is kept and later ones within 48 hours are discarded, not that the Pixel copy always wins; treat the figure and the pixel-priority claim as unverified |
| Same video | Sending the TikTok click ID (TT_CLID) in a first-party cookie gives near 100% conversion matching confidence | Compare match rate in Test Events with and without the click ID | No platform page found gives a figure; the click ID is supported on the platform's pages, but "near 100%" is unverified |
| Same video | Verification in Test Events should show an Event Match Rate of 80% or higher | Watch the match figure after go-live and note what it is on your account | No platform page found sets a target |
| Video: How To Set Up A TikTok Ads Manager & Business Center (in 2026) | Pixel setup can connect data sources such as websites (Shopify, WordPress, Wix), apps or CRM systems | Open the data-connection setup and see which sources it offers | Partly supported: official pages list shop platforms as partners |
| Video: TikTok Events API Setup On Kajabi 2026 | The Test Events tab checks that server-side lead form events arrive, using a Test Event Code | Send a test lead with the code and confirm it appears | Matches the platform's Test Events procedure |

Sources: F460, F461, F462, F463, F548, F549, F550, F551, F552, F598, F663, F733, F734, F770

## 5. What is not known

- The complete list of standard events, with each parameter marked required or optional, is not in the pages found. The pages name 10 web lead generation events (View Content, Search, Contact, Add to Wishlist, Complete Registration, Subscribe, Lead, Customize Product, Find Location, Schedule) [M] ([source](https://ads.tiktok.com/resources/help/article/available-events-for-web-lead-generation?lang=en)) and 12 offline events (Purchase, Contact, Subscribe, Lead, Add Payment Info, Add to Cart, Add to Wishlist, Complete Registration, Download, Initiate Checkout, Search, View Content) [M] ([source](https://ads.tiktok.com/resources/help/article/offline-activity-audiences?lang=en)); the offline file column event_type is required [M] ([source](https://ads.tiktok.com/resources/help/article/about-events-api-for-offline?lang=en)). The 14 names (GTM template; Hightouch) are still not given, and the lists differ.
- What the platform says about the exact mechanism by which an optimization event steers delivery is not published in the pages found. For app event optimization, a platform page states an event becomes available for optimization once one event conversion is reported [M] ([source](https://ads.tiktok.com/resources/help/article/best-practices-for-app-event-optimization?lang=en)), but how many events are enough is not stated. The 50-conversion figure is a practitioner claim only.
- The third of the "three ways" to verify a pixel is not named in the pages found.
- The pages disagree on which setup path is recommended for web events: one calls Event Builder recommended (Google Tag Manager setup page), another calls custom code with the Pixel and Events API recommended (Event Builder and custom code archive page).
- What the Enhanced and Maximum data sharing levels add over Standard is not described in the pages found.
- Whether the Segment eAPI 2.0 update planned for Q2 2024 shipped is not confirmed in the pages found.
- A platform page states Auto Event Setup is in beta, available to a limited number of advertisers, and being phased out, so an account that does not see it in Ads Manager may lack access [M] ([source](https://ads.tiktok.com/resources/help/article/how-to-enable-auto-event-setup?lang=en)); whether it is available to a given account is still unclear (as of December 2026).
- The "Smart+" and "Smart Performance" campaign setup claims come from videos only; no platform page in this set confirms the fields.
- The creator-video claim of a test event code requirement for the Events API is unverified here; it is covered in the Events API section (2.6).
- The vendor claim of "some hours" for data to appear after parallel tracking has no exact figure.
- TikTok's Events Manager help page describes the EMQ Score as a weighted average of match key coverage, but no page found gives the weights, a score scale or a target, or a match rate for Events API events [M] ([source](https://ads.tiktok.com/resources/help/article/tiktok-events-manager-monitor-and-diagnose?lang=en)). Figures in this part come from vendors and videos.
- No platform page found says how much the Events API raises conversions or return on ad spend, or how many conversions it recovers.
- The Help Center deduplication page as rendered does not say how a Pixel and server pair arriving within 5 minutes of each other is handled (its embedded data carries a second version that does); the developer page does (merged into the first copy) [M] ([source](https://business-api.tiktok.com/portal/docs/event-deduplication/v1.3)). The two pages' wording differs and TikTok does not say which governs; section 2.7 follows the developer page.
- A platform cookie help page states first-party cookies are on by default with the pixel and can be turned off in pixel settings [M] ([source](https://ads.tiktok.com/resources/help/article/using-cookies-with-tiktok-pixel?lang=en)); another page says the default setting uses both first- and third-party cookies [M] ([source](https://ads.tiktok.com/resources/help/article/how-to-use-cookies-with-tiktok-pixel?lang=en)). Check the pixel's settings.
- The platform's offline events page states two file-size limits, 50 MB and 10 MB, and no page found reconciles them.
- Whether your account is allowlisted for Google Analytics campaign optimization, and the minimum ad spend for a Conversion Lift Study, are not published.
- Which events each shop integration includes differs by partner (for example Cafe24, Haravan); check the partner's own events page.
- The email and phone normalization steps are spelled out in the developer documentation (section 2.7), not in the Help Center pages found [M] ([source](https://business-api.tiktok.com/portal/docs/setup-guide-for-web/v1.3)).
- TikTok's own pages disagree on three points: the scope of the Events API 2.0 `ad` object (app only, or app and web), whether CRM events may use standard event names, and the 5-minute rule for deduplication (sections 2.6 and 2.7). Not read: the Events API 2.0 app setup guide and the Authentication page.

## 6. Check yourself

1. A campaign needs an optimization goal, but your site fires an event named by your developer that is not on TikTok's list. Why does it not appear in the optimization dropdown, and what are two ways to fix it?
   **Answer:** A custom event is not currently supported for optimization. You can fire a standard event instead, or map the custom event to the most similar standard event through a custom conversion and select that conversion as the optimization goal.

2. Your pixel last received an event 9 days ago. What status does the data connection show, and can you still pick it for optimization? What if nothing arrives for about 90 days?
   **Answer:** No recent activity (data in the past 90 days but none in the past 7), and yes, it is still eligible. After about 90 days with no data it becomes Waiting for activity and is not eligible. Statuses can take up to 2 hours to update.

3. You fire a test purchase and see nothing in Events Manager after 30 minutes. Is the setup broken?
   **Answer:** Not necessarily. The count can take up to 10 minutes, full processing for campaign creation up to 2 hours, and data population up to 24 hours or slightly more. Wait the full 24 hours before troubleshooting further. Also, pixel activation only works for an actual purchase or lead submission, not from the test event tab.

4. A shop sends Purchase from both the Pixel and the Events API. In one setup the server creates its own ID for each order. What does the account show after 100 orders, and why?
   **Answer:** About 200 purchases and double the true value, because the browser and server IDs differ, so TikTok treats them as two events. Deduplication needs the same event_id, event name and Pixel Code in both copies, and works when the second copy arrives within 48 hours of the first (the developer page also merges a copy arriving within 5 minutes into the first).

5. When is deduplication not needed?
   **Answer:** When the two channels send different events with no overlap, for example the browser sends page views and the server sends only purchases.

6. Why does the Events API need the IP address and user agent set up by hand, and what other fields help matching?
   **Answer:** The Pixel shares them by default, but for the Events API they must be configured manually. Matching improves with hashed email, phone and external ID, the click ID, and first-party cookie values passed from the browser to the server. IP address and user agent are not hashed; the others are hashed with SHA-256.

7. A customer buys two items at 25.00 USD each. What should the Purchase event carry for ROAS reporting and value optimization, and what happens if `value` is missing?
   **Answer:** `value` of 50.00 and `currency` of USD, as a plain number with no currency signs, letters or commas. Without `value` the event still counts as a purchase, but revenue cannot be added up, so ROAS cannot be shown and value optimization cannot work.

8. Which kind of Google Analytics connection data can you send, and what must be true in GA for it to pass anything?
   **Answer:** Only purchase events are supported. Each connected GA property must have `purchase` set as a key event, and the Google account must have at least Viewer access on each property, not only on the GA account.

9. You are about to go live after testing the Events API. What do you do with the test event code, and why?
   **Answer:** Remove it before going live, and before a production sync. Otherwise the events are not recorded.

10. Your catalog match rate was 90% last week and reads 68% now. What does the platform's guidance suggest, and what is a likely cause?
    **Answer:** A change of plus or minus 20% can indicate a misconfiguration. A likely cause is a content_id format that differs from the catalog SKU ID, for example `SKU-1001` in events but `1001` in the catalog.

## 7. Connects to

- [01 — How delivery works](01-system-model.md): the optimization event you choose here is what steers delivery there.
- [03 — Campaign structure](03-campaign-structure.md): the pixel, data connection and optimization event are chosen when you build the ad group.
- [04 — Bidding and budget](04-bidding-budget.md): value and currency parameters are what make value-based bidding and ROAS reporting possible.
- [07 — Catalog and commerce](07-catalog-commerce.md): content ID and content type must match the catalog, and catalog match rate depends on clean events.
- [08 — Leads](08-leads.md): lead events and the web lead generation event set start from the pixel and Events API set up here.
- [10 — Measurement](10-measurement.md): conversion lift studies and offline data use the Events API and offline event sets described here.
- [13 — Policy and privacy](13-policy-privacy.md): consent, sensitive data rules and hashing of customer details govern what you may send.
