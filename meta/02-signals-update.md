# 02 — Signals: December 2026 update

Verified on: 2026-12-05 · Supplement to [02 — Signals](02-signals.md) (verified 2026-12-01) · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (7 statements that said something was not known corrected from platform pages)

**How to use this supplement:** read it after the module, or jump from a module section to the section with the same number here. It lists only what is new, changed or better supported since the module was verified.

## Summary of changes

- Section 2.8: in the Parameter Builder server library the older call `processRequest` is deprecated; use `processRequestFromContext`, which is also the only call that makes `event_source_url` available. `fbc` and `fbp` now end in an appendix and must be sent exactly as the library returns them. [M]
- Section 2.7: AppendAttribution is a new Conversions API event for passing your own attribution result back to Meta. It has its own field rules, a 48-hour limit after the original event and a 7-day limit on `original_event_data.event_time`. [M]
- Section 2.3: profit values can now be sent through the Pixel as well as the Conversions API, by adding `net_revenue` to the Purchase event. It shares the event's `currency`. [M]
- Section 2.3: Meta states the conditions for value optimisation: at least 50 conversions a week (100 for predicted lifetime value and profit), a first test of at least three weeks, and no negative pLTV values. [M]
- Section 2.2: a Signals Gateway Pixel can be installed beside the Meta Pixel, and the `fbq` and `cbq` calls must match. New rules also cover manual installation for product ads and landing page view optimisation. [M]
- Section 2.3: the catalogue match rate in Commerce Manager shows whether event content IDs match catalogue products. [M]
- Section 2.5: the dataset ID keeps the Pixel ID when a Pixel is linked, and blocked parameters show as deactivated in Events Manager until you fix them. [M]
- Section 2.10: there is now a step-by-step deduplication procedure for Google Tag Manager with a Signals Gateway Pixel; every Pixel tag needs the same Event ID variable. [M]
- Section 2.11: Meta Ads Data Advisor can also set things up, not only check them. Meta publishes no per-event Event Match Quality target. [M]
- Section 2.14: Events Manager now has steps for connecting a CRM, and a Zapier route with its own rules for conversion leads. [M]
- Section 2.19: new section on Signals Gateway pipelines, hosts and accounts, API objects, filters, versions, the CDN and uninstalling. [M]
- Section 2.17: an automated browser-extension setup tool can be added to the signal-health checklist, with access requirements to confirm first. [M]

### New terms

- [**Parameter Builder**](14-glossary.md#parameter-builder): an open-source library (client-side JavaScript; server-side PHP, Java, Python, Node.js and Ruby) that builds `fbc`, `fbp` and the client IP address and normalises and hashes customer information. [M]
- [**Signals Gateway**](14-glossary.md#signals-gateway): a gateway you run that receives events from your site, can filter and route them, and sends them on to destinations such as Meta. [M]
- [**data pipeline**](14-glossary.md#data-pipeline): the route one set of events takes inside the Signals Gateway: one or more data sources, optional filters, and one or more data destinations. [M]
- [**AppendAttribution**](14-glossary.md#appendattribution): a Conversions API event, named exactly `AppendAttribution`, that your own attribution pipeline sends after an original event such as a Purchase or an Install. [M]
- [**Conversions API Gateway**](14-glossary.md#conversions-api-gateway): one of the two Gateway Products; an instance can be upgraded from it to the Signals Gateway. [M]

## What changed, section by section

### 0 Changes since 1 December 2026

Most of the pages behind this supplement carry no change date. The table therefore says "undated" where a page gives none; those rows record what the pages say as of December 2026 and cannot be proved to have changed after 1 December. Items the module already states correctly are left out.

| Date | What changed | Where it matters (module section) | Tag |
|---|---|---|---|
| Undated (as of December 2026) | In Meta's Parameter Builder server library, the older call `processRequest` is deprecated. New users should use `processRequestFromContext`, and existing users should migrate to it. The `event_source_url` value is available only through `processRequestFromContext`. | 2.7, 2.8 (see the Parameter Builder part of 2.8) | [M] |
| Undated | Signals Gateway customers who use the Meta Pixel get a CloudFront content delivery network (CDN, servers that deliver the script files near the visitor) from gateway version 1.13. On earlier versions without Cloudflare, the CDN is switched on by hand in AWS, and only after the instance has been upgraded from Conversions API Gateway to Signals Gateway. | 2.19 | [M] |
| Undated | Uninstall guidance now exists for Google Cloud (a script lists installations; CNAME records must be deleted afterwards), for AWS (start from the CloudFormation stack) and for the Conversions API Gateway (disconnect every data source first). | 2.19 | [M] |
| Undated | Website, app, offline and messaging events are being merged into one view in Events Manager; the Help Centre page applies only to people who already have the new dataset experience. | 2.5 | [M] |
| 2021-08-25 and 2022-10-01 | Facebook Attribution (an older Meta attribution product, not the attribution settings of an ad set) stopped being available on 2021-08-25 and its measurement tags stopped being supported on 2022-10-01. Retiring it affects no other Meta product. The module does not mention it; it matters only when you meet old guides that tell you to install its tags. | 2.2 (old tag guides); [10-measurement](10-measurement.md) | [M] |
| July 2026 (rollout) | A trade-press article reports that Meta began rolling out an "Activity from other businesses" setting that replaces the earlier control over activity that businesses send to Meta from outside Meta's apps. The author expects match rates to change in the second half of 2026. The article is dated 2025-01-09 but quotes later events, so its text was updated; the rollout may be partial. | 2.15, 2.16 (not in this part) | [P] |

Sources: F1–F2, F152, F4, F30, F323, F5, F324–F325, F292–F293, F120–F121, F6–F11, F17.

### 2.2 The Meta Pixel
**Module section:** [02 — Signals, section 2.2](02-signals.md) · **What changed:** new feature (a second pixel script for the Signals Gateway), new rule (landing page view optimisation), more detail on installing by hand

The module explains the Pixel and says the base code belongs in the page head when a gateway is used. The newer pages add four things.

#### The Signals Gateway Pixel, installed beside the Meta Pixel
**What it is.** The Signals Gateway Pixel is a second script for the same website. It is separate from the Meta Pixel and is the browser-side source for a [**Signals Gateway**](14-glossary.md#signals-gateway) instance (a gateway you run; section 2.19 explains the product). A native Meta Pixel itself can be installed in two ways: through Custom HTML tags, or through a Meta-provided Google Tag Manager (GTM) template `[M]`.

**Why two scripts.** The gateway script sends events to your own gateway instance, so the gateway can filter and route them before anything reaches Meta `[I]`. The two scripts must therefore describe the same events: the track commands of the Meta Pixel (`fbq`) and of the Signals Gateway Pixel (`cbq`) must match `[M]`.

**Where each value comes from.** The installation instructions are on the Setup guide tab of the Signals Gateway Pixel settings, which lists the Pixel ID, the Pixel host and the Pixel script URL `[M]`. The code goes at the bottom of the page header, just above the closing `</head>` tag, on every page `[M]`. In a Custom HTML setup you add it below the existing Meta Pixel code inside each tag that already has the Meta Pixel `[M]`.

**Steps for the GTM template route `[M]`.** Meta's page says the GTM steps reflect that product as it was when the page was published and may be out of date.

1. Add the Meta Signals Gateway Pixel template to your GTM workspace from the template gallery.
2. On the template's Permissions tab, set "Allowed URL match patterns" so that it matches the Signals Gateway Pixel script URL from the Setup guide.
3. Create the tags (section 2.10 shows how each Facebook Pixel tag gets a matching Signals Gateway Pixel tag).
4. Use GTM Preview mode to check that the pixel loads on the site before publishing.
5. Publish the container. Publishing is what starts data flowing from the Signals Gateway Pixel.

**Checking it: the Signals Gateway Pixel Helper `[M]`.** This is a separate Chrome extension from the Chrome Web Store, not the Meta Ads Data Advisor of the module. A blue icon with a badge means the page has Signals Gateway Pixels, and the badge counts them. A yellow caution sign means the event has one of the issues the page lists. Meta's advice: if the same event is sent with different custom data parameters, combine them into one pixel event.

**Decision it drives.** Whether you add a gateway script at all (only if you run a gateway) and whether you use Custom HTML or the GTM template.

**Common mistakes.** Putting the gateway script on some pages only; making the `fbq` and `cbq` calls differ in event name or parameters; forgetting to publish the GTM container after Preview looks correct.

#### Installing the Pixel by hand for ads that show product media
The module's setup route says to install the base code and set up events by hand or with a partner. For ads that show products from a catalogue, Meta's pages add a checklist `[M]`:

1. Install the Meta Pixel and set up the required events and parameters. To add events and parameters during setup, choose manual installation in Events Manager; the options chosen produce a code snippet, which you paste into the pixel base code on each relevant page. If the Pixel is already on the site, check that the correct standard events and parameters exist; adding missing ones may need a developer to edit the existing code on each relevant page.
2. Connect the Pixel to a product catalogue. Ads then show catalogue products automatically to people who interacted with the business's website or app.
3. Make each product's **content ID** ([glossary](14-glossary.md#content-id)) equal the content ID in the Pixel events code on your site. Without that equality an event cannot be tied to a product.

App-based ads that show product media have their own list of required app SDK events `[M]`. Section 2.3 gives the catalogue match rate that shows whether step 3 worked.

#### Landing page view optimisation
**What it is.** A [**landing page view**](14-glossary.md#landing-page-view) optimisation goal tells delivery to find people whose click leads to a loaded page, rather than to any click. Meta says delivery may prioritise higher-quality clicks for this goal `[M]`. The module mentions landing page views only in practitioner evidence.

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

Sources: F23–F24, F33–F46, F48–F49, F52–F62, F115, F178, F203.

### 2.3 Standard events and their parameters
**Module section:** [02 — Signals, section 2.3](02-signals.md) · **What changed:** number and rule changed (`net_revenue` now also through the Pixel), new rules for value optimisation, new check for product matching

#### Profit value: `net_revenue` on the Pixel as well as on the API
**What the module says.** The server side adds `net_revenue` (the margin value of a conversion). **What is true now.** Profit values for website conversions can be shared through the Pixel too: you add `net_revenue` as an extra parameter to the Purchase event you already send, either in real time or through Google Tag Manager `[M]`. Through the Conversions API you add the same field to the existing Purchase event next to `value` and `currency` `[M]`.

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

#### Value optimisation: the conditions Meta states
The module says `value` is required for any value-optimised event. Meta's Help Centre pages add the conditions below `[M]`. [**Value optimisation**](14-glossary.md#value-optimisation) shows ads to people more likely to convert with higher value, rather than chasing the most conversions at the lowest cost.

| Topic | Rule |
|---|---|
| Where it is offered | "Maximise value of conversions" can also optimise app promotion campaigns for purchase values. For app promotion it is the only value option offered; the other value optimisations are limited to web campaigns under the Sales objective |
| Setup in Ads Manager | Choose Sales as the campaign objective |
| Signals needed | Send value signals to Meta before using it. One page says conversion values can be sent through the Pixel, the Conversions API, or both; another says the Conversions API is required, together with the Pixel (the pages disagree; see the unknown list) |
| Purchase events | The `currency` and `value` parameters must be on the purchase events, and specific events and parameters must be set up for Advantage+ catalogue ads |
| Conversion value selector | Appears only when two values are sent on one event, or for predicted lifetime value optimisation |
| Predicted lifetime value ([**pLTV**](14-glossary.md#predicted-lifetime-value-pltv)) | The figure is sent up to 7 days after the conversion event; the optimisation needs a validated pLTV model with at least five unique values |
| Budget | Cover at least 50 conversions per week; 100 or more for pLTV and for profit value |
| Custom events | A custom event must be reviewed in Events Manager before you can optimise for it; creating a new custom event and campaign does not affect campaigns optimised for purchase events |

**Worked example (Meta's own numbers).** With a USD 200 budget, optimising for purchases gave 4 purchases and USD 250 revenue, a return on ad spend (ROAS, revenue divided by spend) of 250 ÷ 200 = 1.25. Maximising value gave 3 purchases and USD 500 revenue, a ROAS of 500 ÷ 200 = 2.5 `[M]`. Dividing the spend by purchases shows the cost: 200 ÷ 4 = USD 50 per purchase against 200 ÷ 3 = about USD 66.67 `[I]`. This is why Meta warns that value optimisation can have a higher cost per result and can produce fewer total conversions, especially during learning `[M]`: the system accepts fewer, dearer purchases to reach bigger ones.

**Decision it drives.** Whether your event volume (at least 50 a week, 100 for pLTV and profit) supports value optimisation; if it does not, the stated budget rule means either raising the budget to cover that volume or choosing a goal that fires more often, such as landing page views (section 2.2) `[I]`.

**Common mistakes.** Judging a value-optimised campaign by cost per purchase (it should be judged by value per spend); sending `value` without `currency`; expecting a conversion value selector when only one value is sent.

#### Tying events to products: content IDs and the catalogue match rate
The module says `content_ids` and `contents` connect an event to a product. The newer pages add a way to measure whether they do. The [**catalogue match rate**](14-glossary.md#match-rate) is shown in Commerce Manager `[M]`. Its denominator is the total number of content IDs in all events Meta receives from the website or app `[M]`. A high rate means most product events match catalogue products, so ads can show the most relevant products; a low rate means events cannot be matched, which may point to a Pixel, app SDK or catalogue setup issue `[M]`.

**Worked example `[I]`.** In one week your site sends events carrying 1,000 content IDs, and 920 match items in the catalogue: the match rate is 920 ÷ 1,000 = 92%. A drop to 600 matches would give 60% and point first to IDs in the Pixel that differ from catalogue IDs.

Keep all products in a single catalogue, because splitting them splits the match rate `[M]`. Meta may block events or parameters that appear to violate its terms (section 2.5 explains what you see) `[M]`.

**Adding products by hand `[M]`.** In Commerce Manager, select your catalogue, open the Catalogue tab, go to Products, click + Add at the top right and choose Manual entry. To copy a product, open its menu and choose Duplicate item, then edit what differs. Manual adding is not available for travel, automotive, property or local product catalogues. For automotive ads, Meta's advice is to optimise for automotive detail pages and the cost per action your Pixel tracks.

Sources: F13, F19–F20, F47–F48, F63, F73–F77, F79–F85, F91–F106, F116, F196, F204, F206.

### 2.5 Datasets
**Module section:** [02 — Signals, section 2.5](02-signals.md) · **What changed:** new rules (dataset ID, blocked parameters), new tools (event statistics and rule creation through Meta's AI connector)

#### How the dataset ID relates to Pixel and app IDs
The module says the Pixel ID is used as the dataset ID in the endpoint for web events. Meta's Help Centre now states the full rule, for people who have the new dataset experience `[M]`:

| Situation | What happens to the ID |
|---|---|
| An existing Pixel is linked to the dataset | The dataset ID stays the same as the Pixel ID |
| No existing Pixel is linked | A new dataset ID is issued |
| A dataset is set up for an app | The app ID stays the same and is linked to the dataset ID; app events can connect only after the mobile app ID is linked |

One dataset ID can replace the separate IDs for each integration, covering website, app, offline and messaging data, and it can be used wherever a Pixel ID is used, for example in Pixel setup or in the Conversions API `[M]`. With a dataset and a linked app, the Conversions API alone can connect website, app, offline and messaging data, so you manage one API integration with Meta instead of several `[M]`. Website, app, offline and messaging events are being merged into one view in Events Manager `[M]`. Creating a dataset should not change campaign optimisation or Ads Manager reporting `[M]`.

**Why it matters.** The same ID in browser code, server code and the Events Manager dataset is what lets Meta put the copies of one action in one place (section 2.10) `[I]`. **Common mistake.** Treating the "new dataset ID" case as a new Pixel: when a Pixel is linked, nothing about the ID changes.

#### Blocked and deactivated parameters
**What it is `[M]`.** Meta may block events or parameters that appear to violate its terms and policies. Blocked parameters appear as deactivated in Events Manager. Sensitive user data must not be shared with Meta when you set up events.

**How to recover `[M]`.**
1. Find the deactivated parameter in Events Manager.
2. Fix the cause. If the parameters held customer information, remove any that is unhashed; parameters with names or email addresses must be hashed before they are sent.
3. Click the event in Events Manager; that reactivates it after the fix.

**Decision it drives.** Check Events Manager for deactivated parameters whenever a value or product parameter seems to have stopped arriving. The wider rule on sensitive data is in 2.15 and in [13-policy-privacy](13-policy-privacy.md).

#### Reading dataset statistics and creating event rules through Meta's Ads AI connector
Meta's developer documentation has a section "Ads AI connectors" (an Ads MCP server) whose signal tools can be called by an AI assistant. Two are described `[M]`:
- `ads_get_dataset_stats` reports event volume for a dataset over a window of up to 28 days, optionally broken down by device or event source.
- A pixel event rule created with `ads_pixel_event_create` starts inactive and must be activated separately. The page read does not define "pixel event rule"; the starts-inactive behaviour is what matters for safety, since nothing changes in delivery until someone activates it.

Sources: F106, F110, F116–F129, F179–F180, F189, F207, F278.

### 2.7 What a server event contains
**Module section:** [02 — Signals, section 2.7](02-signals.md) · **What changed:** new feature (the AppendAttribution event), new rule (`action_source` effects), new detail (`event_source_url` and the library call)

#### AppendAttribution events
**What it is.** [**AppendAttribution**](14-glossary.md#appendattribution) is a Conversions API event whose `event_name` must be exactly `AppendAttribution`; the value must not be changed `[M]`. The advertiser's own attribution pipeline sends it after an original event such as a Purchase or an Install, as a passback event (a message passed back to Meta) `[M]`. The pages read describe the fields and timing, not Meta's use of the result beyond saying every `action_source` value enables ad measurement and custom audience creation `[M]`; what Meta does with it beyond that is not stated.

**Fields `[M]`.** The module's server-event table still applies; AppendAttribution adds the following.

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

**What `action_source` now decides `[M]`.** All values enable ad measurement and custom audience creation. Every value except `physical_store` also enables ad optimisation. The module says `physical_store` is required for all offline and store events; this adds the consequence for AppendAttribution events.

**Worked example `[I]`.** A purchase happens at 10:00 on Monday. The advertiser's attribution pipeline sends an AppendAttribution event at 16:00 on Monday, six hours later, inside the 48-hour limit. Its `original_event_data.event_time` is Monday 10:00, which is after the click at 09:40 (`touchpoint_ts`), as required, and 6 hours before sending, inside 7 days. Had the pipeline waited until Thursday, the event would be more than 48 hours after the purchase and outside the stated limit.

**Decision it drives.** Whether you run your own attribution and want to pass its result to Meta.

**Common mistakes.** Reusing the original Purchase's `event_id`; changing the `event_name`; sending the event more than 48 hours late; hashing `client_ip_address`; leaving `extinfo` slots out instead of filling them with empty strings.

Sources: F69–F72, F139–F152, F158–F161, F190–F195, F234–F235.

### 2.8 Telling Meta who the event is about
**Module section:** [02 — Signals, section 2.8](02-signals.md) · **What changed:** format changed (`fbc` and `fbp` now end in an appendix), new feature (`getIpFn` and the `fbi` cookie), new rules for the Parameter Builder

#### What the Parameter Builder page now says
The module describes the [**Parameter Builder**](14-glossary.md#parameter-builder): an open-source library (client-side JavaScript; server-side PHP, Java, Python, Node.js and Ruby) that builds `fbc`, `fbp` and the client IP address and normalises and hashes customer information `[M]`. Four points differ from or add to the module:

| Topic | The module says | Meta's page now says `[M]` |
|---|---|---|
| `fbc` format | `fb.{subdomainIndex}.{creationTime}.{fbclid}` | `fb.subdomain_index.creation_time.fbclid.appendix` |
| `fbp` format | `fb.{subdomainIndex}.{creationTime}.{randomnumber}` | `fb.subdomain_index.creation_time.random_number.appendix` |
| Server call | not named | `processRequestFromContext`; the older `processRequest` is deprecated (section 0) |
| IP handling | module section 5 notes IP support differs by language | If you supply a `getIpFn` function, the `fbi` value is saved in a cookie from that function's result; try IPv6 first and fall back to IPv4 when IPv6 cannot be retrieved on the client |

The pages read do not say what the appendix contains, nor whether it may be absent; the module's examples have none. Do not strip or rebuild it: send the values the library returns as they are `[M]`. The same page does not define the `fbi` cookie beyond "saved from the `getIpFn` result".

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

Sources: F1–F2, F78, F162–F177.

### 2.10 Deduplication: counting one purchase once
**Module section:** [02 — Signals, section 2.10](02-signals.md) · **What changed:** new procedure (Google Tag Manager with a Signals Gateway Pixel); more evidence on the rest

The module's rules (same event name, same ID, within 48 hours, first copy kept) are confirmed by the newer pages and are not repeated. The module says the Conversions API Gateway creates the `event_id` itself and that the Signals Gateway is "pipeline-dependent". Meta's Signals Gateway page for Google Tag Manager (GTM) now gives the procedure for that route.

#### Deduplication with a Signals Gateway Pixel in GTM
**What it is.** In GTM the browser already fires a Facebook Pixel tag for each event. Adding a Signals Gateway Pixel tag creates a second browser-side message for the same action, so both must carry the same event ID or Meta may count the action twice `[I]`.

**Steps `[M]`.**
1. Make sure an Event ID variable exists in the GTM workspace; the deduplication setting cannot use one that does not exist.
2. For each existing Facebook Pixel tag, create a matching Signals Gateway Pixel tag with the same Event Name and the same Firing Triggers.
3. In the Signals Gateway Pixel tag, set the ID under More Settings, in the Event ID section.
4. In each existing Meta Pixel tag, also put the `{{Event ID}}` variable in More Settings, Event ID section, to support deduplication.
5. Use Preview mode, then publish (section 2.2).

**Why every tag needs it `[I]`.** A tag left without the variable sends an event with no ID, and Meta compares IDs to decide that two copies are one action (module 2.10).

**Where to check.** The Event Deduplication tab and Test Events, as in the module (2.11).

**Common mistake.** Adding the ID only to the new Signals Gateway tag and leaving the older Meta Pixel tags without it.

#### AppendAttribution and deduplication
AppendAttribution events (section 2.7) have their own deduplication note: matching browser or app and server events within 48 hours count once, only the first `[M]`.

Sources: F148, F199–F202.

### 2.11 Event Match Quality, diagnostics and test events
**Module section:** [02 — Signals, section 2.11](02-signals.md) · **What changed:** new feature (Ads Data Advisor can set things up), more evidence on score targets

#### What Meta Ads Data Advisor can do besides checking
The module describes Meta Ads Data Advisor as a checking extension. Meta's Help Centre also says it acts `[M]`:

| Action | Detail |
|---|---|
| Install | From the Chrome Web Store or the Microsoft Edge Add-ons store |
| Verify | Checks Pixel installation and event firing; flags errors such as broken events or missing parameters such as price or currency |
| Set up the Pixel and Conversions API | Can do so via Google Tag Manager |
| Connect a Shopify store | Includes Pixel, Conversions API and catalogue setup |
| Connect a catalogue | For Advantage+ catalogue ads |
| Report | Gives a summary of every action it has taken |

Meta's examples of third-party platforms it can work with are Google Tag Manager, Shopify, Salesforce and HubSpot `[M]`. Because it changes things, read its summary and compare it with Events Manager before relying on the result `[I]`.

#### Is there an Event Match Quality target?
The module quotes Meta's recommendation of 6.0 or higher and the gateway pages' "Good" or "Great". The newer sources add many unofficial numbers. What Meta itself publishes: no per-event target; its Conversions API setup-verification page scores Event Match Quality (EMQ) from 1 to 10; its best-practices page says only that matched events are used for delivery optimisation and that higher match quality gives better results `[M]`. Meta's AI assistant suggests 6 or above as good and 9 or above for Purchase, which is an assistant answer, not a Meta page `[A]`. The vendor and creator figures follow in the evidence and hypotheses tables; none is a platform figure.

**Decision it drives.** Use 6.0 and the "higher is better" statement as the only Meta-backed anchors; treat per-event bands as a vendor's working goals.

Sources: F50–F51, F86, F205, F237–F241, F246, F263.

### 2.14 Offline and CRM events
**Module section:** [02 — Signals, section 2.14](02-signals.md) · **What changed:** new page (CRM connection in Events Manager), new route (Zapier), new number (CRM quality scores)

#### Connecting a CRM in Events Manager
The module lists where CRM events appear. The Help Centre page for connecting one gives the steps `[M]`. Why do it: a CRM connection lets the CRM send lead data so Meta can optimise lead ads for higher quality rather than volume. Meta also says Salesforce or HubSpot CRM data can be connected to help targeting and measurement.

1. In Events Manager, choose Connect data.
2. Select CRM and click Next in the Connect a new data source editor.
3. Choose the dataset where CRM events will appear, or create a new one by name.
4. Choose a connection method; one method is to search for a partner or enter your CRM name.
5. Follow the partner-specific instructions for Conversions API for CRM, which are linked for each listed partner such as HubSpot or Salesforce.
6. Open the Overview tab, which shows your CRM integration status and the actions that remain.

The Conversions API can send website, app, offline and messaging events `[M]`.

#### The Zapier route
Zapier is a third-party automation service. Meta documents two ways to use it `[M]`:
- **Sending events to the Conversions API.** Before using it, set up the data source fields to match Facebook's event schema. After the Zap (Zapier's name for a saved automation) is activated, an event is posted to the Conversions API each time the trigger happens. Action events can be Purchase, Lead or Other Events, and custom events are also allowed.
- **Conversion leads.** Events usually take about 30 minutes to appear in Events Manager. Each event must include populated `lead_event_source` and `event_source` custom parameters; an event without them is not registered as a conversion leads event.

CRM quality scores are measured over a 24–48 hour period `[M]`, so a score will not move the moment you fix a field. The module's separate rule about "about an hour" for the first appearance still stands; the 30 minutes is specific to this route.

**Worked example `[I]`.** A lead record leaves the CRM at 09:00 and Zapier posts it. By about 09:30 it should show in Events Manager. If it shows but is not counted as a conversion leads event, the likely cause is an empty `lead_event_source` or `event_source`. The quality score will take 24–48 hours to reflect later fixes.

**Common mistake.** Fixing a field and reading the quality score the same afternoon.

Sources: F111–F112, F138, F197, F236, F267–F268, F271–F278.

### 2.19 Signals Gateway and data pipelines (new)
**Module section:** [02 — Signals, section 2.6 (the Gateway table) and section 2.2](02-signals.md) · **What changed:** new section: pipelines, objects, hosts, CDN, versions, uninstall

The module's 2.6 compares the two Gateway products in one table. This section adds what a [**Signals Gateway**](14-glossary.md#signals-gateway) is made of, who is responsible for what, and how it is installed, maintained and removed.

#### Gateway products, hosts and accounts
**What they are `[M]`.** "Gateway Products" is Meta's name for two products: the [**Conversions API Gateway**](14-glossary.md#conversions-api-gateway) and the Signals Gateway. An instance can be upgraded from the first to the second. A **Host** is the agency, partner, reseller or advertiser that creates and manages a Gateway Products instance. In a **Managed account**, the advertiser's data implementations are also managed by an agency, partner or reseller acting as host, and the host is given delegated admin access to the specific Meta Pixel(s) in the advertiser's Events Manager.

**Who is responsible for what `[M]`.** The host configures, monitors and troubleshoots the instance, and handles cloud service account management and billing. When the product runs on a cloud provider such as AWS, the advertiser maintains the hardware and operating system. Before onboarding an account, verify the prerequisites. The people onboarding an account, and any future account admins, need administrator access to the DNS provider (the service that holds the domain's records) for the domain the account uses to reach the Gateway.

**Allow and block lists `[M]`.** The Permitted websites list shows every domain whose events the connected Pixels have sent to the Gateway. Events from a domain set to blocked are not sent from the instance to the data destination. The module's "Blocked Websites list" check (2.6) refers to this control.

**Activating a Conversions API Gateway instance `[M]`.** Meta recommends doing the initial setup in Google Chrome. The gateway organisation name should match the business name shown in the corresponding Meta Business Account, and that account must be connected during setup. After initial configuration, the final step is adding a domain to the instance.

**Facebook Login data `[M]`.** Advertisers who built Conversions API Gateway pipelines in the Signals Gateway can use Facebook Login data. The module already says it is off by default. Where to turn it on: the admin console is a page on the advertiser's own subdomain (it can also be launched from the Signals Gateway section of the Events Manager Settings tab); in it, open Account settings in the side navigation, find Advanced matching, and turn on "Include customer Facebook Login ID for advanced matching".

#### Pipelines, sources and destinations
A [**data pipeline**](14-glossary.md#data-pipeline) is the route one set of events takes inside the Signals Gateway: one or more data sources, optional filters, and one or more data destinations `[M]`. Meta's control plane API (the programming interface to set these up; its pages call write operations mutations and read operations queries) names the objects and their allowed types `[M]`:

| Object | Allowed types or key fields |
|---|---|
| Pipeline type | `META_CAPI_PIPELINE`, `GATEWAY_PIPELINE`. Connecting a Meta Pixel creates a Meta Conversions API pipeline |
| Data source type | `META_PIXEL`, `ADVERTISER_HOSTED_PIXEL`, `FILE_UPLOAD`, `UNKNOWN` |
| Data destination type | `META_CONVERSIONS_API`, `CUSTOM_HTTP_API`, `AUDIENCE_STORAGE`, `GOOGLE_BIGQUERY_API`, `UNKNOWN` |
| Pipeline fields | `pipelineName` (optional; a default is generated if omitted), `active`, `dataSources`, destinations, data filters |
| Data source fields | `pipelineId` required when creating; `name` optional when updating |
| Data destination fields | `pipelineId` required when creating; the input object itself is required; an `active` field sets whether it is active |

Read together with the module's table (Pixels connect to Gateway pipelines, not to Signals Gateway pipelines), the pages show the type is named "Conversions API Gateway pipeline" in the Create data pipeline menu; it allows only the Meta Pixel as data source and the Meta Conversions API as destination [M] ([source](https://developers.facebook.com/documentation/ads-commerce/gateway-products/conversions-api-gateway-pipeline.md)); compare the type names on your own instance `[I]`.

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

#### Versions, updates and the CDN
Automatic software updates exist only from version 1.0.8 and are on by default; Automatic System Optimizations are available from version 1.11.0 and are on by default `[M]`. A CDN is enabled for Signals Gateway Pixel customers from version 1.13 `[M]`.

**Enabling the CDN by hand `[M]`.** Customers on an earlier version who do not use Cloudflare for domain management must activate it manually in AWS, and only after the instance has been upgraded from Conversions API Gateway to Signals Gateway. The fallback domain used to find the CloudFront distribution is shown on the DNS setup page. Completing the steps enables a CDN domain for static `.js` files.

#### Uninstalling `[M]`
- **Conversions API Gateway:** step 1 disconnects an onboarded Pixel from the gateway; repeat for every data source connected.
- **AWS:** start by opening the installed CloudFormation stack for the gateway.
- **Google Cloud:** run the uninstall script; it lists current gateway installations and you select the one to delete. Afterwards delete the CNAME record for the instance and the CNAME records for each account created during Data Routing setup.

**Common mistakes.** Deleting cloud resources while a Pixel is still connected; leaving CNAME records behind.

Sources: F3–F5, F21–F32, F113–F114, F198, F269–F270, F282–F325.

### 2.3 Standard events and their parameters
**Module section:** [02 — Signals, section 2.3](02-signals.md) · **What changed:** new rules (value-optimisation tests, custom parameters)

#### Custom parameters and hashing
The module lists the standard parameters of each event. Meta's help page on parameters adds two points. If no standard parameter fits the detail you want to record, you can create a custom parameter and give it any name `[M]`. And some parameters must be hashed (turned into a fixed scrambled string, so the raw value is never sent) before they leave your system, to protect people's privacy `[M]`. The module's section 2.8 lists which ones.

Sources: F404, F405.

#### Running a first test of value optimisation
**What it is.** Value optimisation tells the system to look for people likely to bring the most purchase value, not the most purchases. The module's section 2.3 covers how to send `value`; Meta's page "About maximising the value of conversions" adds rules for running the first test `[M]`.

- **Prediction input.** If you use predicted lifetime value (pLTV, an estimate of how much a customer will spend over time), every pLTV value in the model must be zero or higher. Negative values are not allowed `[M]`.
- **Set-up time.** Finishing the pLTV integration and training the model takes about two weeks `[M]`.
- **Test length and volume.** Run the first test for at least three weeks, aiming for 50 or more conversions a week, or 100 or more for pLTV `[M]`. Meta's reason: peak performance is typically reached after about two weeks, so a shorter test measures the learning period, not the result `[M]`. The learning phase (the period when delivery is still being tuned) usually lasts at least one week for value optimisation, so do not judge results early `[M]`.
- **A different rule: lift tests.** The three-week rule is for value optimisation. It is not a rule for conversion lift tests (experiments that compare exposed and unexposed groups); one agency suggests 2–4 weeks for those, which is the agency's view `[P]`.
- **New accounts.** Meta limits some features until an advertiser meets requirements, so a new business portfolio or ad account may lack some features. Check Business Support Home `[M]`.

**Worked example `[I]`.** A shop earns 30 purchases a week. At 50 or more conversions a week as the aim, it is below the target, so it may need to optimise for a higher-volume event first or accept a slower test. A shop with 120 purchases a week meets the 50 target but not the 100 target for pLTV.

**Common mistake.** Judging the result after one week, inside the learning phase.

Sources: F398–F403 (F400 and F401 ruling: value optimisation, not lift tests).

### 2.7 What a server event contains
**Module section:** [02 — Signals, section 2.7](02-signals.md) · **What changed:** new feature (AppendAttribution field rules)

#### AppendAttribution: the fields
**What it is.** AppendAttribution is a special server event that adds attribution information (which ad click deserves credit) to a conversion that Meta already received, such as a Purchase or an app install. The module's part on timing says it must arrive less than 48 hours after the original event and that `event_name` must be exactly `AppendAttribution`. Meta's reference page adds the field rules below `[M]`.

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

Sources: F328–F333.

### 2.8 Telling Meta who the event is about
**Module section:** [02 — Signals, section 2.8](02-signals.md) · **What changed:** new details (Parameter Builder behaviour)

#### Parameter Builder: what it returns and what to watch
The module says Parameter Builder builds `fbc`, `fbp`, IP and hashed email and phone. Meta's library pages add the following `[M]`.

- **The 8-character appendix.** Each parameter value it processes ends with an 8-character appendix recording the SDK version, whether the value is incrementality-related, and the SDK language. A 2-character appendix is a legacy format that holds only the language; upgrade the SDK to the latest version if you see it `[M]`.
- **Hashing helper.** `getNormalizedAndHashedPII` accepts these `dataType` values: email, phone, first_name, last_name, date_of_birth, gender, city, state, zip_code, country and external_id `[M]`.
- **Consent first.** `processAndCollectAllParams` saves or updates cookies, so the website must have the visitor's cookie consent before calling it `[M]`. This links to the module's consent section (2.15).
- **Order of calls in the browser.** Call `processAndCollectAllParams` before `getFbc()`, `getFbp()` or `getClientIpAddress()`, so the values are in cookies first `[M]`.
- **IPv6 cookie.** The IPv6 address returned by `getIpFn` is stored in a cookie named `_fbi` `[M]`.
- **On the server.** Call `builder.processRequestFromContext` with the input data. Cookies to save come from `updatedCookieList` or from `builder.getCookiesToSet` `[M]`. The older `processRequest` is deprecated (see section 0).

**Why the order matters `[I]`.** The getters read cookies. If the cookie has not been written yet, they return nothing, and the event goes out without `fbc` or `fbp`.

**Common mistakes.** Calling it before consent; calling the getters first; ignoring a 2-character appendix after an upgrade.

Sources: F334–F341.

#### Phone number example
Practitioner example: a Thai number written 081 234 5678 becomes 66812345678 before hashing (leading zero dropped, country code 66 added) `[P]`. This matches Meta's rule that the country code is included and leading zeros are removed `[M]`.

Sources: F330, F439.

### 2.11 Event Match Quality, diagnostics and test events
**Module section:** [02 — Signals, section 2.11](02-signals.md) · **What changed:** more evidence

No new official rule here. The practitioner items below add numbers and context. See also the evidence table.

Sources: F433–F434, F447–F449.

### 2.14 Offline and CRM events
**Module section:** [02 — Signals, section 2.14](02-signals.md) · **What changed:** new page (CRM connection routes)

#### The CRM connection page
Meta's CRM connection help page names these routes `[M]`:

| Route | What it needs |
|---|---|
| Partner route | no developer resources, such as coding, for onboarding |
| Manual route | you code it yourself or invite a developer |
| Google Sheets | can also be connected to send conversion leads data |
| Leads Centre | if you use it, leads from instant forms are sent automatically with no setup |

After connecting, the first initial event should be sent to Meta `[M]`. The module's table of lead routes (2.14) covers webhooks and downloads; the page above adds Google Sheets and the Leads Centre shortcut.

Sources: F406–F410.

### 2.17 A signal-health checklist
**Module section:** [02 — Signals, section 2.17](02-signals.md) · **What changed:** new feature (automated setup assistant)

#### Automated setup checks
Meta's help page describes an automated setup and troubleshooting tool that runs as a browser extension. The page as extracted does not name the tool in the lines available; Shopify is the only e-commerce platform it names now, and more are to follow `[M]`. What it does `[M]`:

- Before each job it checks what is needed and reports anything missing.
- It notifies you of setup problems and recommends fixes; it applies them from the browser only with your approval.
- It can set up advanced matching.

What it needs `[M]`: a Facebook profile to authenticate you; full access to the Meta ad account; admin access to the connected third-party platform; and ad blockers turned off, so the extension can detect the Pixel and website events.

Add to the checklist: if this tool is in use, confirm those access levels first, because a missing one is the likeliest reason a job fails to start `[I]`.

Sources: F385–F394.

### 2.19 Signals Gateway and data pipelines (new)
**Module section:** [02 — Signals, section 2.19](02-signals.md) · **What changed:** new feature (host management, API objects, uninstall)

#### Host and account management
A host is the agency or partner that runs the Gateway instance, and the host sets the terms of the service offered to connected businesses `[M]`. Do onboarding in Google Chrome, because some functions may fail in other browsers `[M]`.

- **How many accounts.** Meta recommends one account for one or more Pixels that are managed by the same group of people or fire on the same advertiser domain. All users of the account can then reach the Pixel through the business account `[M]`.
- **Managed account.** The host creates account users with set permissions for the advertiser's staff: administer, manage or view only `[M]`.
- **Unmanaged account.** The host creates the account and invites the business, as account admin, to onboard and connect to the instance `[M]`.
- **Updates.** Admins can turn automatic updates off with the toggle in Settings, Updates. If off, the business must update manually from the same menu `[M]`.

Sources: F351–F358.

#### Activation, CDN and Google Tag Manager
- Some browsers cause errors when linking the Gateway to Meta; turn ad blockers off during setup `[M]`.
- For the CDN (content delivery network) option, the cache policy time-to-live values are 1800, 3600 and 3600, and all other cache settings stay at default `[M]`. The page does not say in the extracted line which setting each number belongs to.
- In Google Tag Manager, `eventID` must be passed: as the 4th argument for `track` and `trackCustom`, and as the 5th for `trackSingle` and `trackSingleCustom` `[M]`. This is what makes deduplication (2.10) work through the Gateway.

Sources: F342, F359–F361.

#### Control plane API: pipelines and destinations
The control plane API sets up pipelines (a pipeline is a path from a source of events to a destination). Fields and allowed values `[M]`:

| Item | Rule |
|---|---|
| Pipeline `pixelId` | required; the Pixel ID to integrate |
| Pipeline `externalId` | required; must match `external_business_id` in the setup object |
| Custom HTTP destination `endpoint` | required URL |
| HTTP methods | GET, POST, PUT, UNKNOWN |
| Auth types | NONE, API_KEY, BASIC, CLIENT_CREDENTIALS, JSON_WEB_TOKEN, UNKNOWN |
| Where auth is added | HEADER, QUERY_PARAM, UNKNOWN |
| Delete a destination | `id` required; returns the deleted destination's ID |

Sources: F344–F350.

#### Uninstalling
On AWS, start with the Delete button in the CloudFormation navigation bar and follow the prompts. Deleting the stack also deletes the AWS resources it created, including EC2 instances and security groups `[M]`. On Google Cloud, you confirm by typing the installation name `[M]`. Check nothing else depends on those resources first `[I]`.

Sources: F343, F362, F363.

## Practitioner evidence on these changes

#### The Pixel (2.2)
Two practitioner claims touch the Pixel: one is an unsupported performance rule, the other a vendor-reported effect of the gateway.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Aspiration (agency blog), 2026-05-11 | Mobile landing pages should load in under 3 seconds, otherwise Meta's crawler pauses ad delivery | Opinion; no test and no source; a claim about Meta's crawler | No Meta page found says this; unverified |
| Usercentrics (vendor), reported by CustomerLabs (vendor), article dated 2025-01-09 | Adding the Signals Gateway pixel to an existing Pixel-plus-Conversions-API setup cut cost per action by 23% on average | Meta-analysis of 15 A/B experiments run May 2024 to January 2025; testers not named | No official figure for this effect; do not average it with the 13% and 17.8% figures in the module, which describe other groups |

Sources: F66–F68.

#### Value and products (2.3)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Aspiration (agency blog), 2026-05-11 | After temporarily optimising for Add to Cart or Initiate Checkout because purchase data is low, return to Purchase once the campaign gets 50 events per week | Opinion; campaigns with zero purchase conversions in the learning stage; no sample; no source | Meta states 50 conversions per week as the minimum budget coverage for value optimisation, which is a different rule; the practitioner's 50 is not from a Meta page |

Sources: F100, F108–F109.

#### Checking that events arrive and match (2.5)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Analyzify (vendor), guide of 2025-05-23 | To check duplicates, compare Meta's Purchase count in Events Manager (not Ads Manager) with Shopify orders over a few complete days | Shopify stores; opinion | Partly supported: Meta says Ads Manager and Events Manager counts can differ. The module says the Overview shows counts before deduplication, so the "processed" count is the one to compare `[I]` |
| Relevant Audience (agency), 2026-10-05 | Purchases in Events Manager over a week should roughly match orders in your own platform; large gaps suggest missing events or failed deduplication | Opinion; no test data | No Meta rule gives a tolerance |
| WeltPixel (vendor), 2026-04-06 | After setup, place a few test orders with the Meta test event code and look at the Events Manager Overview 24 hours later | Shopify stores; opinion | Meta's Test Events tab shows server events at once (module 2.11); the 24 hours is the author's choice |

Sources: F132, F134, F136.

#### Customer information parameters (2.8)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Relevant Audience (agency), 2026-10-05 | A low Event Match Quality score usually means few identifiers are sent, such as no hashed email or phone and no `fbc` or `fbp` | Opinion; no data | Part supported: Meta says send several high-priority parameters |
| Relevant Audience (agency), 2026-10-05 | For Thai customers, phone numbers must drop the leading zero and add the country code before SHA-256 hashing | Thailand; the article quotes Meta's rule and applies it | Agrees with the module's rule (remove leading zeros; always include the country code) |

Sources: F185–F186.

#### Deduplication (2.10)
These practitioner points add checks and causes that the module does not list.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Analyzify (vendor), 2025-05-23 | For storefront events such as PageView, ViewContent, AddToCart and Search, generate one event ID in the browser and send that same ID with the server copy | Shopify; opinion | Consistent with the module's "same ID on both sides" rule; the module names order numbers only for purchases |
| Analyzify (vendor), 2025-05-23 | The Overview shows counts before deduplication, so a raw count of about twice the order count is not by itself a problem | Shopify; opinion | Part supported: the module says the Overview shows events received before deduplication |
| Analyzify (vendor), 2025-05-23 | Ads Manager conversions follow their own attribution settings and are not meant to match Shopify order counts; do not use them for the deduplication check | Shopify; opinion | Part supported: Meta has a separate article on why counts differ |
| Analyzify (vendor), 2025-05-23 | Common causes of a double-fired Pixel: the Shopify Facebook and Instagram channel plus a tracking app, two tracking apps, or Pixel code left in the theme | Shopify; opinion | No Meta page lists causes; consistent with the module's duplicate-Purchase anecdotes |
| Relevant Audience (agency), 2026-10-05 | Deduplication on event name plus `fbp` or `external_id` works only when the browser event arrives first, and is weaker than the event-ID method | Opinion; quotes Meta in part | Agrees with the module (browser first; Meta calls the alternative "fairly complex") |

Sources: F215, F218–F220, F223.

#### Event Match Quality scores (2.11)
Meta publishes no per-event target and no threshold below which delivery is restricted. The sources below give numbers anyway; none is a platform figure.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Aspiration (agency blog), 2026-05-11 | Keep EMQ above 7 out of 10 to avoid silent delivery throttling; check weekly in Events Manager and act below 7 | Opinion; agency; no sample; no source | Not supported by any Meta page; Meta says only that higher match quality gives better results |
| CustomerLabs (vendor), article updated October 2026 | Per-event EMQ targets: Purchase 8.8–9.3; InitiateCheckout and Lead 7.5–8.5; AddToCart and ViewContent 7.0–8.0; PageView 6.0–7.2 | Vendor recommendation | Not a Meta figure. Meta's AI assistant suggests 6 or above as good and 9 or above for Purchase `[A]`; the vendor's and the assistant's numbers do not agree, and Meta publishes neither |
| CustomerLabs (vendor), same article | An FAQ in the same article says Purchase EMQ should reach at least 8.5 | Same article | Contradicts the 8.8–9.3 Purchase range in the article's own summary |
| CustomerLabs (vendor), same article | Meta's "Good" rating is 6.0 or higher and "Great" is 8.0 or higher | The author's mapping of Meta's rating labels to scores | Not a platform figure; the module notes that Meta's gateway pages use the labels without numbers |
| CustomerLabs (vendor) | When EMQ drops overnight, check Events Manager diagnostics first, then recent site or GTM changes, consent tool updates and failed server events | Vendor troubleshooting order | Part supported: Meta's diagnostics tab is the first place Meta points to |
| Dundas Life (Canadian insurer), published by CustomerLabs | EMQ rose from 3 to 7 after moving to first-party, server-side tracking; audience match rate became twice the Pixel-only rate after fuller identity data was sent from the server | One customer case study published by a vendor; no period given | New; a single case, not a benchmark |
| WeltPixel (vendor), 2026-04-06 | Purchase EMQ below 6: check the parameter coverage breakdown first; the cause is usually missing email on the server event. AddToCart EMQ of 5 to 7 is normal even when well configured. Configuration changes reach the Overview EMQ number within about 24 hours | Shopify; opinion; the same article says EMQ updates in real time | The two timing claims in the article disagree; Meta says the score uses the last 48 hours of data (module 2.11), which makes a lag plausible `[I]` |

Sources: F244–F246, F247–F251, F254–F257.

#### Offline and CRM (2.14)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| CustomerLabs (vendor), 2025-01-09 | A test found Conversions API for CRM with Conversion Leads optimisation gave a 21% lower cost per quality lead than standard Leads campaigns across 1,031 advertisers | Test source and period not named | The module already lists a 21% figure from other sources; the 1,031-advertiser count is new and unverified |
| Relevant Audience (agency), 2026-10-05 | Meta recommends sending Conversions API events as soon as they occur, ideally within an hour, rather than in a daily batch | Quotes Meta; no test data | The module says Meta recommends real-time or daily uploads for offline events; the hour figure applies to the API in general |

Sources: F280–F281.

#### Signals and match quality (2.8, 2.10, 2.11)
Practitioners add numbers for coverage and browser limits; most are unsourced opinions or vendor claims.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Analyzify, 2025-05-23 (vendor) | if the browser sends two copies of one purchase with different IDs, both are counted | Shopify | agrees with the module's rule that IDs must match |
| WeltPixel, 2026-04-06 (vendor) | `em` should be on close to 100% of Purchase events; below 90%, fixing it is usually the biggest lift | Shopify; no sample | no official threshold; opinion |
| WeltPixel, 2026-04-06 | running Shopify's native channel with a server-side integration is safe | Shopify; no sample | module warns of double routes without a shared ID; check deduplication |
| CustomerLabs, 2025-01-09 (vendor) | Dundas Life cost per lead fell 60% (top of funnel) and 67% (retargeting) after server-side tracking | one Canadian insurance case; no period | vendor case; not a controlled test |
| CustomerLabs, 2025-01-09 | Meta's 2018 test: Advanced Matching raised matched purchases about 8% | old test | not a current benchmark |
| CustomerLabs, 2025-01-09 | Safari caps JavaScript-set cookies at 7 days; since Safari 16.4 server cookies from a mismatched IP are limited; Safari 26 (September 2025) turned on Advanced Fingerprinting Protection by default | browser behaviour as restated | module gives no cookie lifetime for Safari; this is outside Meta's pages |
| CustomerLabs, 2025-01-09 | from January 2025 Meta restricted lower-funnel events for some sensitive categories, such as health and wellness | no scope detail | no official page in this set confirms scope |

Sources: F416, F433–F437, F438, F447–F449.

## Field hypotheses (untested)

#### Event Match Quality and parameters (2.8, 2.11) `[S]`
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "Meta CAPI Event Match Quality: How to Improve Your EMQ Score" (date not given) | Adding `fbc`, `fbp` and `external_id` pushes EMQ above 7. Email alone gives 5 to 7; email plus phone gives 7 to 9 | Change one parameter at a time and read the Event matching tab after the 48-hour window | Meta says several high-priority parameters help; it gives no score bands for combinations |
| Same video | An EMQ of 6 causes campaign throttling in competitive auctions; below 7 costs priority in Meta ad auctions | Hard to test directly; compare delivery of two similar ad sets with different EMQ only if you can hold everything else equal | Meta publishes no such threshold; its pages say only that matched events are used for optimisation and higher quality helps |
| Video "How to Set Up Conversion API for Facebook Ads (2026)" | EMQ above 8 improves attribution and optimisation; below 4 or 5 signals missing hashed parameters | Read the parameter breakdown for the event | Meta says higher helps; no thresholds |
| Video "Event Match Quality on Meta Ads - What Media Buyers Should Know" | Sending empty customer parameters on upper-funnel events (PageView, AddToCart) misleads Meta's tracking | Compare Diagnostics before and after removing empty fields | Part supported: Meta's diagnostics flag a large share of events carrying one repeated placeholder email or phone value (module 2.11) |

Sources: F187–F188, F260–F261, F263–F266.

#### Deduplication (2.10) `[S]`
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "Meta Conversion API Deduplication: Fix Meta Event Deduplication" (date not given) | Generate the event ID once in the GTM web container and pass it to the server through GA4 parameters | Send a test purchase and read Test Events for both copies | No Meta page read describes this route |
| Same video | Event name must match exactly including capitalisation; event ID must be the same string, format and case; a case difference stops deduplication | Send two test events that differ only in case and read the deduplication rate | The module says the case rule is not stated and advises identical names; consistent with that advice, but Meta states no case rule |
| Same video | Events Manager shows a duplicated badge on purchase events when deduplication works | Look for the badge | The module names the Event Deduplication tab; no badge is described by Meta pages read |
| Video "How to Set Up Conversion API for Facebook Ads (2026)" | If the event ID fails, the external ID and browser cookie ID act as fallback identifiers | Break the event ID on a test and check the count | Meta's pages describe the `fbp` or `external_id` method as a separate method, not as an automatic fallback; the module keeps the fallback claim unverified |

Sources: F225, F227–F229, F232–F233.

#### AI-assistant answers `[A]`
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Meta AI (Help Centre wording quoted) | After May 2025 the standalone Offline Conversions API can no longer upload events to offline event sets | Check your Events Manager offline event sets | Agrees with the module (2.14) |
| Meta AI | Meta recommends datasets instead of offline event sets; existing offline event sets can be converted in Events Manager | Look for a convert option on an offline event set | Not in the module as a conversion route |
| Meta AI | Offline events with the same event time are counted as duplicates and skipped on upload | Upload two test rows differing only in other fields | Simplification: the module lists event time among several key fields (dataset ID, event name, item number, order ID or customer information) |
| Meta AI | The 8-event ranking no longer applies, including to iOS app campaigns and accounts that have not migrated; value optimisation no longer needs value sets | Open the Aggregated Event Measurement tab | Agrees with the module's 2.12 reading of the AEM hub; the cited page was not verified |
| Meta AI | Meta recommends consent gating for the Pixel and the Conversions API; one-click setup is Meta's hosted Conversions API option, and it can run alongside a direct server connection only with deduplication | Read consent settings; check the deduplication tab | Agrees in direction with the module (2.6, 2.15) |
| Meta AI (Help Centre article cited) | "Automatically include more detailed page and product info" is on by default for eligible Pixels, and can be turned on or off with a toggle in Events Manager under the Pixel's Settings | Open the Pixel's Settings in Events Manager and read the toggle | Agrees with the module's trade-press reading that existing Pixels were switched on after a notice; the module gives a different path for automatic events, so the navigation is unconfirmed |
| Meta AI | Help Centre lists `content_ids` or `contents` as required for product media ads, and does not list `content_type` | Check the required-events page | Agrees with the module's table |

Sources: F14–F16, F64–F65, F107, F130–F131, F208–F210, F279.

#### AI-assistant answers `[A]`
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Meta AI answer | an offline event with invalid fields still uploads; Meta skips those fields | upload one test row with a bad field and check the dataset | module notes that sources disagree on batches; unresolved |
| Meta AI answer | Automatic Events are not on by default for all Pixels; the question appears on a screen after setup and can be declined | create a Pixel and note the screens | module reports a default for Pixels added from 2026-08-03; scope differs |
| Meta AI answer | tab removal and no-ranking change apply once an account has access, not after manual migration | compare two accounts | not confirmed by an official page |
| Meta AI answer | one-click setup goes to advertisers with a Pixel and no partner integration such as Shopify or WooCommerce | check eligibility in Events Manager | partly matches the module's one-click description |

Sources: F411–F415.

#### Creator videos `[S]`
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Partner-access video (via NotebookLM) | offline event sets can be shared with partners for integrations such as Shopify point-of-sale | share one set with a test partner | module covers dataset sharing; offline-set sharing not stated |
| Agency-access video | business portfolio asset sharing lets you share Pixels and datasets with agencies | check the sharing screen | agrees with the module |
| Invite-team video | Pixels and datasets can be assigned as portfolio assets when inviting people | invite a test user | agrees with the module |

Sources: F450–F452.

## What is still not known

- Which changes happened after 1 December 2026: most pages carry no change date, so section 0 cannot say. No fact found mentions renamed products. No facts were available for the module's section 2.17 (signal-health checklist).
- AppendAttribution: the 48-hour limit after the original event and the 7-day limit for `original_event_data.event_time` appear on one page and are not reconciled. Meta's reference page says `original_event_data.event_name` is the field used to match it against events sent by the Pixel, App Events API or SDK; events with the same name sent within 48 hours are matched and only the first is counted; and `event_id` must uniquely identify the AppendAttribution event [M] ([source](https://developers.facebook.com/documentation/ads-commerce/conversions-api/guides/append-attribution/reference.md)); how this squares with the original event's `event_id` is still unclear. What Meta does with the passed-back attribution is not stated.
- Parameter Builder: what the appendix at the end of `fbc` and `fbp` contains and whether it can be absent; the `fbi` cookie (key `_fbi`) holds the IP address from the `getIpFn` function, is saved only when `getIpFn` is supplied, and is read back with `getClientIpAddress()` and sent as `client_ip_address` [M] ([source](https://developers.facebook.com/documentation/ads-commerce/conversions-api/parameter-builder-library/workflow-and-examples.md)); any other use is not stated.
- Value signals: one Meta page says values can go through the Pixel, the Conversions API or both; another says the Conversions API is required. The profit formula behind `net_revenue` is not given.
- Landing page view: the number of weekly conversions that counts as "too few".
- Datasets: what decides whether an account has the new dataset experience; a pixel event rule created by `ads_pixel_event_create` starts inactive and must be activated separately, and `ads_pixel_event_update` activates or deactivates it [M] ([source](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-tools-signals-and-datasets.md)); other details of the rule are not stated.
- Event Match Quality: no Meta page gives a per-event target or a throttling threshold; the developer pages say 1 to 10 and the Help Centre 0 to 10; the vendor and assistant figures disagree. Meta AI could not confirm that "Measure conversions on customer devices" is on by default from 12 November 2026 with EU and UK exclusions `[A]`; Meta Help pages state the setting is on by default for eligible pixels, can be turned off, and should be kept on to see more conversions in campaign reporting [M] ([source](https://www.facebook.com/business/help/4237575203200036); [source](https://www.facebook.com/business/help/2192875204996675)), but they do not confirm the 12 November 2026 date or the EU and UK exclusions.
- CRM: how a "CRM quality score" is computed (the page says only that it is measured over 24–48 hours).
- Signals Gateway: the pipeline type matching the module's "Gateway pipelines" is named "Conversions API Gateway pipeline" in the Create data pipeline menu and allows only the Meta Pixel as source and the Meta Conversions API as destination [M] ([source](https://developers.facebook.com/documentation/ads-commerce/gateway-products/conversions-api-gateway-pipeline.md)); whether pipeline and destination filters stack; the remaining AWS uninstall steps; the odd 401 wording on the destination page; Meta says the Google Tag Manager steps may be out of date.
- "Activity from other businesses": Meta's own page was not read; the rollout facts come from one trade-press article whose date and content do not match.
- Which setting each of the three cache TTL numbers (1800, 3600, 3600) belongs to.
- The name of the browser-extension setup tool, and which platforms beyond Shopify it will support.
- Whether AppendAttribution shares must add up to 1.
- Whether an invalid field in an offline upload is skipped or the batch is rejected; sources conflict.
- The scope of the January 2025 restriction on lower-funnel events for sensitive categories: Meta's page says data source categories with additional restrictions can trigger up to three restriction types (core setup, which restricts custom parameters and parts of URLs after the domain; restriction on certain standard events, which restricts specific mid- and lower-funnel events; and full restrictions, which block sharing of all events in specific regions or all regions), country-specific, region-specific or global [M] ([source](https://www.facebook.com/business/help/511197658391698)); the page does not tie these to January 2025 or list the events.

## Open questions from the module, now answered

Checked on 2026-12-05: open questions listed in [02-signals](02-signals.md) that a platform page read for this knowledge base does answer, fully or in part.

- **Section 4:** The module said Meta's pages did not confirm that a custom subdomain makes the cookies first-party. A platform page states that in Google Tag Manager the Browser ID and Click ID are sent automatically when a custom domain is used and the tagging server domain is first-party; otherwise you create first-party cookie variables for `_fbp` and `_fbc` and fill the GA4 fields `x-fb-ck-fbp` and `x-fb-ck-fbc` [M] ([source](https://developers.facebook.com/documentation/ads-commerce/conversions-api/guides/gtm-server-side.md)). Still not known: whether this improves EMQ.
- **Open question:** The module said the Event Match Quality scale (0 or 1 to 10) and where it shows were not observed. A platform page states EMQ is scored 1 to 10 for web events and can be checked in Events Manager under Pixel, Event, View details, Event Quality, or with the Integration Quality API [M] ([source](https://developers.facebook.com/documentation/ads-commerce/marketing-api/best-practices/omni-optimal-setup-guide.md)). Still not known: how EMQ is weighted, its rating labels and a target.
- **Open question:** The module said Meta's own text for "Automatically include more detailed page and product info" was not found. Meta's Pixel settings screen in Events Manager states that this toggle lets AI identify and send extra page details, reviews and pricing with Pixel data, and sits beside a second toggle, "Measure conversions on customer devices" [M] (seen on the screen; no public page found). Still not known: activation date, exclusions, the list of fields, the data flow, and whether Automatic Events are on by default.
- **Open question:** The module said the current Limited Data Use state list was uncertain. A platform page for US users (current, undated) states LDU is available for Business Tools and the Audience Network SDK in California, Colorado, Connecticut, Delaware, Florida, Maryland, Minnesota, Montana, Nebraska, New Hampshire, New Jersey, Oregon, Rhode Island and Texas, with effective dates from 1 June 2023 (Colorado, Connecticut) to 17 Nov 2025 (Rhode Island); the California row has no date [M] ([source](https://developers.facebook.com/documentation/ads-commerce/marketing-api/overview/data-processing-options.md)). Still not known: whether flagged conversions appear in reporting and whether a server event can override a browser LDU restriction.
- **Open question:** The module said it was unclear which duplicate is kept, the first received or the browser or app event within about 5 minutes. A platform page states events with a matching name sent within 48 hours are counted once and only the first is considered, while a server and a browser or app event arriving within about 5 minutes of each other favour the browser or app event [M] ([source](https://www.facebook.com/business/help/104039186799009)).
- **Open question:** The module said it was unclear whether to use the App Events API or the Conversions API for app-event optimisation. A platform page states Meta recommends the Conversions API, which now supports web, app and offline events, and no longer recommends the App Events API for new integrations [M] ([source](https://developers.facebook.com/documentation/ads-commerce/conversions-api/using-the-api)).
- **Open question:** The module said the status of the standalone Offline Conversions API after May 2025 was not known. A platform page states it will be discontinued in May 2025 with uploads to offline event sets no longer possible, and that advertisers already using it may continue unless they need to create datasets [M] ([source](https://www.facebook.com/business/help/2041148702652965)). Still not known: what the actual status is after May 2025.
- **Open question:** The module said the Gateway's cost, setup time and clouds were unclear. A platform page states setup time is cut from weeks to hours or minutes, cost is lower than a manual integration, and it runs on AWS EKS, AWS ECS Express or GCP in a cloud account the business owns [M] ([source](https://developers.facebook.com/documentation/ads-commerce/gateway-products/conversions-api-gateway.md)). Still not known: an exact price from these pages.
- **Open question:** The module said it was not confirmed when EMQ diagnostics were added (28 May 2025, then an expanded version in September 2026). A platform page states EMQ diagnostics were added on May 28, 2025, and dates value diagnostics and event delay to Sep 2026 [M] ([source](https://developers.facebook.com/documentation/ads-commerce/conversions-api/dataset-quality-api)). Still not known: a Meta page dating the six-issue expansion; only a third-party post says September 2026.

## Check yourself

1. Which server-library call should new Parameter Builder users call, and what is available only through it?
   **Answer:** `processRequestFromContext`. The older `processRequest` is deprecated, and `event_source_url` is available only through the new call.
2. Why must a Purchase event's `currency` be right when you send `net_revenue`?
   **Answer:** There is no separate currency field for `net_revenue`. The Purchase event's `currency` applies to both `value` and `net_revenue`, so both numbers must be in the same currency.
3. What are the weekly conversion volumes and the minimum length Meta states for a first value-optimisation test?
   **Answer:** Aim for at least 50 conversions a week, or 100 or more for predicted lifetime value and profit value. Run the first test for at least three weeks, because peak performance is typically reached after about two weeks.
4. How late can an AppendAttribution event arrive, and what must its `event_name` be?
   **Answer:** It must reach Meta less than 48 hours after the original event, and its `event_name` must be exactly `AppendAttribution`. Any `original_event_data.event_time` more than 7 days old makes Meta return an error for the whole request.
5. When you add a Signals Gateway Pixel tag in Google Tag Manager, where does the Event ID go, and which tags need it?
   **Answer:** In More Settings, in the Event ID section, using the `{{Event ID}}` variable. Both the new Signals Gateway Pixel tag and each existing Meta Pixel tag need it so that Meta can deduplicate.
6. Does Meta publish an Event Match Quality target for each event?
   **Answer:** No. Meta's only backed anchors are the 6.0 recommendation and the statement that higher match quality gives better results. Per-event bands come from vendors, and an assistant's answer is not a Meta page.

## Connects to

- [02 — Signals](02-signals.md): the module this supplement updates
- [04 — Bidding and budget](04-bidding-budget.md): the bidding side of profit and value optimisation
- [10 — Measurement](10-measurement.md): the retired Facebook Attribution tool and why Ads Manager and Events Manager counts differ
- [13 — Policy and privacy](13-policy-privacy.md): the wider rules on sensitive data
- [14 — Glossary](14-glossary.md): definitions of the terms above
