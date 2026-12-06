# 08 — Leads and messaging: December 2026 update

Verified on: 2026-12-05 · Supplement to [08 — Leads and messaging](08-leads-messaging.md) (verified 2026-12-01) · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (1 statement that said something was not known corrected from platform pages)

**How to use this supplement:** read it after the module, or jump from a module section to the section with the same number here. It lists only what is new, changed or better supported since the module was verified.

## Summary of changes

- Section 2.14 (new) explains how to get leads out of Meta with code: a leadgen webhook that notifies your server when a lead is created, or a bulk Graph API read filtered by time. Both need the `leads_retrieval` permission for reading, and webhooks also need `pages_manage_metadata`. `[M]`
- Section 2.14: an app in Development mode cannot retrieve leads. Reading leads in production needs App Review for `leads_retrieval` and `pages_manage_ads`, then Business Verification. `[M]`
- Section 2.5: in Meta's partner guide for CRM integration, the higher API access tier now needs 500 Marketing API calls in the past 15 days (the older wording said 1,500 calls with an error rate under 10%). The tiers are now called Limited Access and Full Access, and the guide gives no date for the change. `[M]`
- Section 2.5: the Salesforce Webhooks route is now documented in detail. It covers field mapping (Lead Status or Opportunity StageName to `event_name`, LastModifiedDate to `event_time`), the flow settings, a connection that can take up to 20 minutes to finalise, and the required `lead_event_source` and `event_source` parameters. `[M]`
- Section 2.5: Meta's partner guide gives time estimates the module lacked, about 3 to 7 weeks for partner-side integration and 3 to 4 weeks to onboard an advertiser. A second vendor blog also reports that the minimum monthly lead volume was removed, but Meta's developer pages still say to choose advertisers with at least 200 leads a month. `[M]` `[P]`
- Section 2.2: the Leads Access Manager setting decides who can read leads. Once business administrators customise access, a Page admin with only basic rights loses lead access unless it is granted. Lead ads for housing, employment or financial products also cannot collect age, gender, marital status or location details such as address or postcode. `[M]`
- Section 2.3: the API documents the form lifecycle and field types. A form can only be archived, never deleted. Meta's developer page lists six national ID question codes, while the module's Help Centre source says seven countries, and the conflict is unresolved. `[M]`
- Section 2.4: new vendor benchmarks put the US average cost per lead for lead campaigns at $27.39 (down from $27.66), with industry medians from $12.30 to $61.56. Meta's average price per ad rose 14% year over year in the third quarter of 2026. These are vendor relays, not Meta figures. `[P]`
- Section 2.9: the Click to Messenger developer page still documents the Messenger lead ad API fields, but Messenger lead ads cannot be created through the API from v24.0. The lead message template cannot be edited or deleted once created. `[M]`
- Section 2.9: from 1 October 2026, WhatsApp service replies beyond the 1,000 free per number each month are charged at the utility-message rate. One vendor quotes French rates of $0.0859 for marketing and $0.0300 for utility messages. `[P]`

### New terms

- [**leadgen webhook**](14-glossary.md#leadgen-webhook): a message Meta's servers send to your server the moment someone submits a lead form, so you need not keep asking whether anything new arrived. It is a notification for the `leadgen` field of a Page subscription, and the `leadgen_id` it carries is used to fetch the lead's data. `[M]`
- [**lead retrieval**](14-glossary.md#lead-retrieval): getting the answers a person gave, through a Graph API read of a lead (or of all leads for a form) using the `leadgen_id`. It needs the `leads_retrieval` permission. `[M]`

## What changed, section by section

### 0 Changes since 1 December 2026
**Module section:** [08 — Leads and messaging, section 2.13](08-leads-messaging.md) · **What changed:** a few new numbers and one new rule; most dated items in this update were already in the module

Everything in the module's table of dated changes (the v24.0 removal of Messenger lead ads from the API, the April and August 2026 CRM requirement, the 1 October 2026 WhatsApp pricing change, the 4 November 2026 phone-verification field) is unchanged and is not repeated. The rows below are the dated items that are new or that add a number the module lacked.

| Date | What changed | Where it matters (module section) | Tag |
|---|---|---|---|
| 1 October 2026 | The module says service replies beyond 1,000 free per business phone number each month become chargeable. The added detail: they are then charged at the utility-message rate. A vendor's example rates for a French number, effective the same day: marketing message $0.0859, utility message $0.0300. These are one country's rates as quoted by the vendor, not a price list | 2.9 (WhatsApp pricing) | `[P]` |
| Third quarter 2026 | Meta's average price per ad rose 14% year over year, after rises of 12% in each of the two quarters before (Meta's figure as relayed in a vendor blog) | 2.4, 2.12 | `[P]` |
| April 2025 to June 2026 data, published 2026 | The 2026 WordStream (LocaliQ) Facebook benchmark gives US lead-campaign median cost per lead from $12.30 (career and employment) to $61.56 (dentists), and an average of $27.39, down from $27.66 a year earlier | 2.4 and the module's section 3.7 | `[P]` |
| Late 2025 (date approximate) | A vendor blog says Meta removed the minimum monthly lead volume for lead campaigns. This is a second report of the change the module could only trace to a search snippet; Meta's developer pages read for this update still tell partners to choose advertisers with at least 200 leads a month | 2.5 | `[P]` against `[M]` |
| As of December 2026 (the page gives no date) | In Meta's CRM integration guide for partners, the call threshold for the higher API access tier is now 500 Marketing API calls in the past 15 days (the older wording said 1,500 calls with an error rate under 10%), and the tiers are renamed Limited Access and Full Access | 2.5 (partner access) | `[M]` |

Sources: F13, F14, F17, F18, F55, F203, F225, F330.

### 2.2 The Leads objective
**Module section:** [08 — Leads and messaging, section 2.2](08-leads-messaging.md) · **What changed:** new rules (who can see leads, restricted-category forms, API prerequisites) and more practitioner evidence on lead ads against landing pages

The module's table of conversion locations and performance goals, its April 2026 note that a Leads campaign now starts as an Advantage+ leads campaign, and the CRM requirement for the qualified-leads goal are all still what Meta's pages say. Lead ads can be built by hand in Ads Manager or Meta Business Suite, or as an Advantage+ leads campaign from Ads Manager, and they run in Facebook and Instagram Feed and Stories and other placements `[M]`. Lead ads are optimised for lead volume by default `[M]`. What follows is only what the module does not say.

#### Who inside a business can read the leads
The module says that by default every Page admin can download leads and that once access is customised, new people must be added manually. Meta's developer page adds the second half of the rule. **Leads Access Manager** is the Meta setting, named on the developer page, through which business administrators grant lead access. If no one has customised access and nothing was granted there, every admin of the Page has access. Once business administrators customise access, a Page admin with only basic rights gets lead access only if the business administrator set it up for that person `[M]`. The practical consequence is that customising access can silently remove lead visibility, and lead downloads or CRM connections run by that person stop working until access is granted. The mechanism is Meta's; the consequence is our inference `[I]`.

#### Lead ads for housing, employment and financial products
Lead ads must follow the Advertising Standards, including the Discriminatory Practices advertising policy, and lead ads used for housing, employment or financial products have collection restrictions `[M]`. Meta's lead-ads page lists what such an advertiser may not collect `[M]`:

| Kind of information | Examples Meta names as prohibited |
|---|---|
| Personal | Age, gender, marital or relationship status |
| Location | Street address, town, city, postcode |

The advertiser may not copy a prohibited prefill question into the form, and may not ask for the prohibited information through a custom field. A custom field may still ask about the customer's location preferences for the service (for example, which area they want service in), because that describes the service wanted, not where the person lives `[M]`. The module's list of questions that no instant form may ask is separate and stricter in other ways; this table adds the category-specific limits.

#### Creating lead ads through the Marketing API: prerequisites
Meta's Marketing API (the programming interface for creating ads) needs these before lead ads can be created `[M]`:

- A Page access token (a credential tied to the Page) requested by a person who can perform the ADVERTISE task on the Page (the Page role that permits running ads).
- The `ads_management` permission, which Meta's guide lists as required before creating lead ads.
- For a lead ad that runs on Instagram, an Instagram account must be connected `[M]`.

Reading leads needs a different and longer set of permissions; section 2.14 sets them out.

Sources: F28, F29, F30, F32, F33, F37–F42, F274, F305–F308.

## Practitioner evidence on these changes

#### Lead ads against landing pages: how to run the comparison
Vendor advice on choosing between lead ads and a landing page is opinion with no test data behind it; the one new data point is a click-through-rate benchmark. The advice is useful mainly for how to set up a fair test, and Meta's own statement about modelled columns limits how far the "cost per qualified lead" advice can be trusted when one side is an instant form.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Madgicx (vendor), updated 12 November 2026 | When unsure, run lead ads and a landing page with the same offer and audience and compare cost per qualified lead | Opinion; no test data shown | Meta's Help Centre says the Qualified leads and Cost per qualified lead columns are partly modelled estimates for instant-form leads on the conversion-leads goal, and advises using cost per lead for A/B tests. Both statements hold in their own scope: the vendor's advice fits when both routes feed real outcomes from your own CRM; Meta's caution applies to the columns Ads Manager shows for instant forms. A landing-page side counted from your CRM and an instant-form side read from partly modelled columns are not counted the same way `[I]` |
| Madgicx, 12 November 2026 | For low-friction offers (a quote request, free guide, webinar seat, sample) try lead ads first | Opinion | Not addressed by Meta's pages |
| Madgicx, 12 November 2026 | Split the budget evenly and run both routes at the same time | Opinion | Partly matches Meta's general A/B test advice (same period, comparable audiences) |
| Madgicx, 12 November 2026 | The landing-page form should ask the same questions as the lead form | Opinion | Not addressed by Meta; it removes form length as a second difference between the routes `[I]` |
| WordStream (LocaliQ) account data, 14 September 2026 | Facebook leads-campaign click-through rate rose in 9 of 15 industries compared with the prior-year sample | US leads campaigns; compared with a 2024 sample; no figures per industry in the facts used | Not addressed by Meta |

Sources: F20, F43–F47.

#### Form design: volume, quality and verification
Practitioner figures on form design are thin and each comes from a single source or a single case. They agree with the module's direction (more effort per form, fewer but better leads) but cannot be turned into expected percentages for another account.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| adsuploader (vendor), 20 June 2026 | Switching an instant form to Higher intent typically cuts total leads by about 20% to 30% | Author's estimate; no sample, period or vertical | Agrees with Meta that Higher intent trades volume for intent. The module records another unsourced blog saying 10% to 20%; the two estimates differ and neither has a method |
| Meta case study as relayed by a vendor blog | SMS phone verification on instant forms cut invalid phone numbers by 45% for one Dubai real-estate firm (The First Group); its quality conversion rate rose 11% | One company; period not given | Consistent with Meta offering phone verification as a quality tool; shows effect for one advertiser only, which is why the module lists the effect of each tool as unknown |
| CXL test relayed by a vendor blog | Cutting a form from 9 fields to 6 lowered conversions by 14%, while rewriting the labels on all 9 fields raised them by 19.2% | Sample and period not given; not specific to Meta | Meta advises fewer questions for volume. This test shows label wording can matter more than field count; it is not a Meta lead-form test |
| Madgicx (vendor), 12 November 2026 | If no one calls a lead within one day, the speed advantage of an easy form is lost | Opinion | Not addressed by Meta; consistent with the module's section on follow-up speed |

Sources: F89, F91, F92, F93.

#### What a lead costs in 2025 and 2026
The new benchmarks disagree at the edges (the cheapest and dearest industry differ by source and year), and the module already warns that vendor panels share origins. Read them as ranges, never as a target for one account.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| WordStream (LocaliQ) 2026 Facebook benchmark, as relayed by a vendor blog | Average cost per lead for lead campaigns $27.39, down from $27.66 a year earlier. By industry, median cost per lead from $12.30 (career and employment) to $61.56 (dentists) | US campaigns, April 2025 to June 2026; medians | The module's section 3.7 gives the same $27.39 and $61.56 but names real estate at $13.74 as the cheapest. The two relays of the same benchmark disagree on the low end ($12.30 against $13.74); neither the benchmark nor Meta's pages were read directly |
| WordStream (LocaliQ) 2025 edition, quoted by a vendor blog, 20 June 2026 | Average Facebook cost per lead $27.66 across industries, up 21% year over year (from $22.87, per a second vendor blog) | 2025 cross-industry data, reported September 2025 | Gives the benchmark origin of the $27.66 that the module attributes to an unsourced blog. 27.66 ÷ 22.87 is 1.21, so "up 21%" is consistent `[I]` |
| The same 2025 benchmark as summarised by the same vendor | Cost per lead from about $3 (restaurants) to $77 (dentists) | Summary by the author; not an own test | Not addressed by Meta. Compare with the 2026 figures above: dentists $77 in the 2025 summary against $61.56 in the 2026 edition, which reads as a fall, but the two summaries may use different statistics `[I]` |
| One unnamed analysis of 138 Facebook campaigns, quoted by a vendor blog | Instant lead form had the lowest cost per lead of the formats compared. Average cost per lead $33.15 for bottom-of-funnel, $42.25 for mid-funnel and $51.40 for top-of-funnel campaigns | Period and vertical not stated. The module records a 138-campaign North American analysis with a lead-form cost of $34.10; the two may be the same data, but the pages do not say | Agrees with Meta's description that instant forms produce more submissions per click; the funnel-stage split is not addressed by Meta |
| Community threads, quoted by a vendor blog | Cost per lead from $16 for a niche pond-digging business to $5 to $7 for home-services accounts in good months | Anecdotes; no sample, period or region | Shows spread, not a norm |
| Meta's average price per ad (vendor relay) | Up 14% year over year in the third quarter of 2026, after 12% in each of the two prior quarters | Quarter-level; the blog does not give the method | Not addressed by Meta's pages used. If the price of reaching a person rises 14% and the share of impressions that become leads is unchanged, cost per lead rises by the same 14% `[I]` |
| Triple Whale account data, relayed by a vendor blog | Meta CPMs (cost per thousand impressions) averaged $22.26 over Black Friday and Cyber Monday 2025, against $14.19 across full-year 2025 | More than 33,000 e-commerce shops; region not stated; sales, not lead, accounts | $22.26 ÷ $14.19 is 1.57, a 57% rise `[I]`. Not addressed by Meta; a lead account that runs through the same weeks competes in the same auctions `[I]` |
| Meta figure relayed by a vendor blog | In the first week of January 2025, CPM and cost per qualified lead were about 25% and 26% lower than in early October 2024 for qualified-lead campaigns | First week of each month; Meta's figures as cited | A comparison between two seasons, not the effect of any feature. |
| Madgicx (vendor), 12 November 2026 | Cost per qualified lead or cost per booked call, not cost per lead, should decide between lead ads and a landing page | Opinion; no test data | Contradicts Meta's own advice only in part: Meta advises cost per lead for A/B tests because its qualified columns for instant forms are partly modelled. The two are scoped differently, as described in section 2.2 |
| Madgicx, 12 November 2026 | Test a landing page for considered purchases such as high-ticket services or courses. Define what counts as qualified in writing before the test (budget, location, timeline filters). Follow up both groups at the same speed, or the test measures the sales team instead of the route. Check the form is visible without scrolling on a phone | Opinion | Not addressed by Meta; the follow-up rule removes a known confounder `[I]` |

Sources: F13, F14, F98–F103, F105, F188, F191, F192, F337–F340.

#### Setting a ceiling on cost per lead
A vendor blog gives a formula: the maximum affordable cost per lead equals your target ad cost per customer multiplied by your lead-to-customer rate (the share of leads that become customers). Its worked example: with $600 of ad cost allowed per customer, a 1-in-10 close rate allows up to $600 × 0.10 = $60 per lead, and a 1-in-30 close rate drops that to about $600 ÷ 30 = $20 `[P]`. The arithmetic is correct; the target ad cost per customer is your own decision, and the formula says nothing about whether your leads can be bought at that price. The same blog's rough arithmetic for volume: at a $30 cost per lead, about 50 optimisation events a week per ad set needs roughly 50 × $30 = $1,500 a week per ad set `[P]`. This uses the learning threshold of about 50 events in 7 days that the module already records from Meta; the vendor presents the threshold as Meta's and the module's pages agree.

Sources: F189, F190, F193, F329.

#### Volume rule and integration time
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor blog, undated, late 2025 change | Meta removed the minimum monthly lead volume for lead campaigns | Date approximate; stated by the author, not independently checked | Contradicts the partner guide's advice to choose advertisers with at least 200 leads a month. The guide says "choose" (a selection rule for partners), so the two may differ in scope: partner onboarding advice against an advertiser eligibility rule. The module keeps 200 as the planning figure; this is a second report of the removal, not an official statement `[I]` |
| Vendor blog, 2026 | The qualified-leads goal needs a CRM integration through the Conversions API for new campaigns from April 2026, and existing campaigns lose it from August 2026 | As stated by the author, quoting the platform | Agrees with Meta's page notice recorded in the module |

Meta's partner guide gives time estimates the module does not: partner-side integration may take about 3 to 7 weeks, and after integration, onboarding an advertiser to fully optimised conversion-leads campaigns may take 3 to 4 weeks `[M]`. The second number matches the module's learning figures. Changing datasets after integration starts a new integration and restarts learning `[M]`, as the module says.

Sources: F15, F21, F224, F225, F228, F229, F330.

#### WhatsApp pricing and set-up advice from a vendor
The Kanal article of 23 October 2026 is a practitioner post that gives its own reading of Meta's pricing documents and adds opinions.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Kanal (practitioner), 23 October 2026 | From 1 October 2026, service replies beyond 1,000 free per business phone number each month cost the utility rate | Author's reading of Meta's pricing documents read 23 October 2026; region not stated | Agrees with the 1,000 free in the module and adds the rate class |
| Kanal | Example for a French number: marketing message $0.0859 and utility message $0.0300, effective 1 October 2026 | One country; rates as quoted by the author | The module lacks rates because they differ by country and category; this is one example. For a conversation of 1,000 marketing messages at that rate the cost would be 1,000 × $0.0859 = $85.90 `[I]` |
| Kanal | A chat started from a click-to-WhatsApp ad on the Android or iOS app opens a free entry-point window in which replies inside 24 hours are not charged. Elsewhere the same article reads the window as lasting up to 7 days | Applies only to chats started from the Android or iOS app | The module (from Meta's pricing documentation) says up to 7 days. The article states both 24 hours and 7 days; the facts do not reconcile them. Use the 7 days in the module and read the current pricing page |
| Kanal | Start a click-to-WhatsApp campaign on the Engagement objective and move to Sales once the pixel sends purchase events | Opinion; no test data | Consistent with the module's creator evidence; Meta's pages say objective choices differ by goal and the module says to check on screen |
| Kanal | Start the welcome flow with three messages and then test variants against that baseline. A 10-message welcome sequence pushes new contacts to block or opt out | Opinion; no test data | Consistent with Meta's advice to give an opt-out and expect blocks, and with the module's Automated chat advice of six questions or fewer; not a Meta number |
| Kanal | Set a daily budget per ad set and hold it until the ad set leaves the learning phase | Opinion; no figures | Partly matches the module's advice to run at least 7 days with a competitive budget |

Sources: F17, F18, F19, F174, F175, F334, F335, F336.

#### New figures and cautions relayed by vendors
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor blog (adsuploader), 20 June 2026 | Run 5 to 10 creative variations per campaign and cut the losing ones quickly | Author's recommendation; no test data | Not addressed by Meta's pages used |
| Same blog | Follow up with a lead within five minutes; it matters more than the lead's cost | Author's view, citing unnamed research | Not addressed by Meta; the module's section on follow-up speed records that no Meta or primary study was read |
| Same blog | Meta models some conversions rather than counting each one, because of iOS privacy limits and SKAdNetwork (Apple's attribution framework), so reported cost per lead can include estimated leads | Author's description; no date of change | Partly agrees with Meta's Help Centre, which says its Qualified leads and Cost per qualified lead columns are partly modelled for instant-form leads |
| Madgicx (vendor), 12 November 2026 | A short prefilled lead form can produce many cheap leads, some of which never answer the phone | Opinion; no data | Agrees with the module's trade-off between volume and effort in 2.3 |
| Vendor blog (creatify), 2026 | NCSolutions' analysis of nearly 450 sales-effect studies found creative accounted for 49% of the sales lift from advertising, against 11% for targeting | Consumer-goods campaigns on TV and digital; not Meta-only | Not addressed by Meta; of limited use for lead campaigns |
| Same blog | A 2011 Harvard Business Review study found companies that contacted a lead within an hour were nearly 7 times more likely to qualify it | Old, second-hand, not Meta-specific | Adds a figure beside the module's second-hand Harvard citation; the module quotes a different one |
| Same blog | In a Workato test of 114 B2B companies, only 1 sent a personalised email within 5 minutes, none called within 5 minutes, and the average email reply took almost 12 hours | Not Meta-specific | Agrees with the module's Workato row (11 hours 54 minutes); adds that none called within 5 minutes |
| Same blog | Ads Manager can label an ad as creative fatigue or creative limited when its cost per result rises above its earlier level | Interface behaviour as described by the author | Not on the Meta pages used; check the label on screen |
| Vendor (Kanal), 23 October 2026 | Certain messaging metrics are unavailable for ads delivered to and from Europe, Japan and South Korea | Author cites Meta help page | Agrees with the module and with the help page, which also names campaigns and organic messaging features as unavailable there |

Sources: F16, F185, F186, F187, F194, F195, F331, F332, F333, F11.

## Field hypotheses (untested)

#### Creator video claims about the Leads objective and WhatsApp
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video on click-to-WhatsApp lead generation | Selecting the Leads objective lets you choose website, instant form, Messenger, Instagram or WhatsApp as the conversion location | Open a new Leads campaign and read the Conversion location list | Agrees with the module's location table |
| Same video | Choosing WhatsApp as the location sets the call-to-action button to Send WhatsApp Message and it stays that way | Create the ad set, then try to change the button in the ad | Not stated in the pages used; check on screen |
| Creator video on creating a WhatsApp campaign | At ad-set level the conversion location must keep Message destination selected for messaging campaigns | Create a campaign and read the Conversion section | Agrees with the module's description of messaging locations |
| Creator video on click-to-WhatsApp | Conversion points send lead-qualification or purchase data, such as cart messages within 7 days, back to Meta | Check which events appear under your WhatsApp Business events setting | Partly matches the module: WhatsApp lead eligibility looks at events within 7 days of the click |
| Creator video on the insurance special ad category | Generic final-expense lead ads offering $50,000 of burial coverage with no branding bring worse leads than customised, branded ads (the creator's account data) | Run a branded and an unbranded version, same form, and compare cost per qualified lead | Not addressed by Meta |
| Same video | Final-expense lead ads first deliver to younger people, then shift mostly to people 60 and over over several weeks | Read the age breakdown weekly for the first month | Not addressed by Meta |

Sources: F48–F53.

#### Special ad category lead forms (creator video claims)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video for insurance agents | Lead forms under a special ad category may collect name, email, phone number, state and custom questions | Build a form under the category and read what the form builder offers | Partly matches Meta's restrictions in section 2.2; the allowed list itself is not on the pages used |
| Same video | Such forms explicitly prohibit requests for zip code, gender, age or birthday and relationship status | Read the form builder warnings | Matches the prohibited items in section 2.2 for age, gender and relationship status; zip code corresponds to Meta's prohibited postcode |
| Same video | Putting a zip code field inside the form causes ad rejections | Submit a form with and without it | Consistent with the postcode ban |
| Same video | A zip code or other restricted demographic may be requested only after redirecting the person off Meta's platform | Check Meta's policy text for the category; leads collected elsewhere are subject to other rules | Not stated by Meta in the pages used; do not rely on it without reading the policy |

Sources: F94, F95, F96, F356.

#### Meta AI assistant answer `[A]`
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Meta AI assistant, citing Help Centre pages on purchases through messaging | Purchase events can be sent through the Conversions API for ads that click to WhatsApp, Messenger or Instagram | Open Events Manager and check which messaging sources accept purchase events | The module records that Instagram Direct purchase eligibility has no Meta page; this answer supports it but is unconfirmed |
| Same answer | For WhatsApp, purchase events can be sent through either the Cloud API or the On-Premises API | Check the API options in your WhatsApp Business setup | Not stated on the pages used; do not rely on it for set-up decisions |

Sources: F172, F173.

#### Creator video claims about click-to-WhatsApp `[S]`
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video: How to run Click to WhatsApp ads and 5X your leads (own test) | Click to WhatsApp ads gave 5 times as many quality leads as landing-page ads at the same budget | Run both routes with one budget, count qualified leads from your own records | Not a Meta result; one creator's test with no design given. Compare Meta's own figures in the module's section 2.12 |
| Same video and one other | Radius location targeting for click-to-WhatsApp supports radii from 1 km to 80 km | Open the location control and read the radius limits | Not stated on the pages used |
| Creator video: How to create a WhatsApp message campaign | WhatsApp campaigns are set up under the Engagement objective using manual engagement setup | Create a campaign and read the setup | Agrees with the module's note that Engagement is one of the offered objectives |
| Same video | Connecting a Facebook Page automatically includes its linked messaging destinations (Messenger, Instagram, WhatsApp) | Create the ad set and read the destination checkboxes | Partly matches the module's multiple-destinations row |
| Same video | WhatsApp ad creative needs primary text, a headline and the call to action Send Message | Check the creative form | Partly matches the module's best practice of Send message or Chat now |
| Same video | The performance goal for WhatsApp messaging campaigns is Maximum number of conversions | Read the goal list | The module uses the label Conversations; the video's label may be an older name. Read the screen |
| Same video | To run WhatsApp-only ads, switch the conversion destination to manual and select only WhatsApp. Unchecking Reach more people likely to send you a message keeps delivery strictly inside the target location | Compare the delivery location report with the box on and off | Not stated on the pages used |
| Same video | Editing the chat template allows customising welcome messages, call-to-action buttons, prefilled questions and frequently asked questions. Meta Chat Builder can also set greetings, prefilled questions, FAQ answers and website or call buttons | Open the template editor and compare | Partly matches the module's Start conversations and icebreaker description |
| Creator video: Click-to-WhatsApp ads tutorial | Running WhatsApp campaigns requires a WhatsApp Business account; a personal account raises the risk of a ban. The business number must be connected to the Facebook business Page to avoid verification errors. Trying to connect a personal account triggers a Meta recommendation to install WhatsApp Business and migrate chats | Try to connect each account type to a test Page | Partly matches Meta's rule that the number be connected to a Page or business portfolio; the ban claim is unconfirmed |
| Creator video: How to use Click to WhatsApp ads (Interact tool) | Connecting a third-party tool needs permissions for Pages, Business Manager accounts and Instagram accounts. The WhatsApp number linked to the tool must be the primary number on the Page. Instagram accounts must be professional or business accounts. Creating an ad account through the tool charges spend to the tool's wallet. A second video says setting up AiSensy needs Business Manager admin access, Page permissions and WhatsApp linking by one-time password | Follow the tool's own set-up on a test account | Mostly not stated on Meta's pages used; Meta's lead-ads page does say an Instagram account is required to run lead ads on Instagram (section 2.2) |
| Same Interact video | Click-to-WhatsApp campaigns allow Facebook and Instagram placements together, with single image, carousel and video formats. Autofill messages and icebreakers can trigger automated replies or attach chat workflows | Check placements and format options in the ad set | Agrees with the module's placements table |

Sources: F176–F180, F196, F341–F355.

## What is still not known

- Whether the Leads Access Manager rules above apply the same way to leads read by an app through the API; the developer page and the Help Centre describe access in different words.

### 2.3 Instant forms
**Module section:** [08 — Leads and messaging, section 2.3](08-leads-messaging.md) · **What changed:** new feature detail (form fields and lifecycle in the API), one country-list conflict, new evidence

The module already covers the three form types, the 100-form limit, the Description field for the notice, gated content, the Business Suite limitation, phone and work-email verification, the form-creation prefill categories, and the review step. The additions are mostly for people who create or manage forms through the API.

#### Form lifecycle through the API
A lead ad is created in Ads Manager or with the Marketing API and linked to a form by its ID `[M]`. In the API the lifecycle works like this `[M]`:

1. The form is created. New lead ads wait in the status PENDING_REVIEW until Meta approves them, then become ACTIVE and are delivered. To publish through the API you set the ad's status to ACTIVE.
2. A form cannot be deleted, only **archived**. An archived form cannot be used in an ad; trying to use one can produce an API error, and archived forms are not offered during ad creation for "CF or PE" (the page does not expand these abbreviations). Archived forms are hidden by default in the Forms Library.
3. An archived form is reactivated by setting its status to ACTIVE.

The module says an archived form cannot be used in new ads; this adds the API behaviour and the fact that deletion is not possible at all.

#### How a form is attached to an ad creative
- In the ad creative, `call_to_action` must be an object whose `value` holds the lead form ID `[M]`.
- A carousel lead ad must use the same lead form ID on every child attachment `[M]`.
- In the creative's `link_data`, the link value can only be `https://fb.me/`, and the call-to-action type must be one of APPLY_NOW, DOWNLOAD, GET_QUOTE, LEARN_MORE, SIGN_UP or SUBSCRIBE `[M]`.
- `is_optimized_for_quality` set to true adds a review-and-confirm step before submission (already in the module as the review step); `block_display_for_non_targeted_viewer` set to true filters out organic leads `[M]`.
- `tracking_parameters` is a list of key-value pairs added to a form to track lead sources; it does not appear in the ad. The module says tracking parameters reach downloads and CRMs; this is the field that carries them `[M]`.

#### Question types and fields available in the API
| Feature | How the API names it | Condition |
|---|---|---|
| Store locator | Question type STORE_LOOKUP with context provider type LOCATION_MANAGER | Needs a Store Pages Structure set up on Facebook |
| Appointment scheduling | Question type DATE_TIME | None stated |
| Gated content download | The `upload_gated_file` parameter on the form, plus a `thank_you_page` with button type VIEW_ON_FACEBOOK | The Help Centre adds: PDF, JPEG or PNG, up to 10 MB and 1080 pixels wide |
| National ID question | Meta-listed codes ID_AR_DNI (Argentina), ID_CPF (Brazil), ID_CL_RUT (Chile), ID_CO_CC (Colombia), ID_EC_CI (Ecuador), ID_PE_DNI (Peru) | A form may ask for only one national ID and the ad audience must be limited to that country; only the format is checked, not whether the person owns the ID |

`[M]` for the whole table. The module says national ID questions exist for seven Latin American countries; the developer page lists six. The two pages disagree and Meta has not said which is current; treat the six as certain and check for a seventh on screen.

Meta's lead-ad page states that the 100-form limit applies (a 101st form keeps only the most recent 100) and that an instant form needs at least one question; the privacy-policy section is optional and may reuse an existing policy URL `[M]`. These repeat the module.

Chat with leads, the Messenger conversation a business can start with a lead, works only if the lead also opts in `[M]`.

Sources: F61, F62, F63, F64, F65, F66, F67, F68, F69, F70, F71, F8, F82, F83, F84, F171, F184, F281, F282, F283, F284, F285, F286, F287, F288, F289, F324.

- Which country list for national ID questions is current: six on the developer page, seven in the module's Help Centre source.
- What Meta's phone verification and Higher intent actually do to lead volume or quality across advertisers; the only evidence is single cases and estimates.

### 2.4 Website lead campaigns
**Module section:** [08 — Leads and messaging, section 2.4](08-leads-messaging.md) · **What changed:** more evidence (new cost-per-lead benchmarks and a way to set a ceiling on cost per lead); no change to Meta's rules

Meta's pages used for this update add nothing to how a website lead campaign is set up: the Pixel must be installed, the goal is Maximise number of conversions, and Meta cannot see the form on your page. The one platform fact that touches this section is a permission requirement for partners that send CRM data. The `business_management` permission is a prerequisite for all Pages permissions and covers sending business activities for Pages owned by app users `[M]`. It is explained with the other partner permissions in section 2.5.

What is new is evidence on what a lead costs, and a method for deciding what a lead may cost. All of it is from vendors and none of it is from Meta.

Sources: F97.

- No Meta or independent source read gives a cost-per-lead benchmark by vertical for the second half of 2026; the figures above are first or second-hand relays of 2025 and early 2026 vendor panels.
- Whether the 138-campaign analysis quoted by two vendors is one dataset.

### 2.5 Conversion leads optimisation with a CRM
**Module section:** [08 — Leads and messaging, section 2.5](08-leads-messaging.md) · **What changed:** new feature detail (Salesforce Webhooks field mapping and flow settings, partner authentication options, API access tier) and one number changed

The module's ten-step data loop and its requirements table stand: lead ID stored in the CRM, a CRM dataset, `action_source` of `system_generated`, upload at least daily with up to 1,000 events per batch, 7 days of backfill, at least 60% lead coverage, two or more funnel stages, a stage reached within 28 days, a stage converting at 1% to 40%, and a 2 to 4 week learning phase. The batch rule is confirmed by Meta's partner guide: a batch containing any error is discarded entirely `[M]`, so test with a small batch, as the module advises. The sections below are what the module lacks.

#### Partner access: what changed and what is required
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

#### Two ways to authenticate for a customer's dataset
For datasets the partner does not manage, there are two options `[M]`:

- **Option 1, Meta Business Extension (MBE), preferred.** MBE is Meta's onboarding flow that lets a partner connect to a customer's dataset. It needs the private `manage_business_extension` permission, which requires Meta to add the app to an allow list. The partner must be able to receive the webhook response that arrives when onboarding completes, and must save a copy of `external_business_id`, `pixel_id`, `business_id` and the system user access token.
- **Option 2, client system user token.** The advertiser creates a system user access token through the Conversions API section in Events Manager Settings and gives it to the partner.

#### What each CRM event must contain
In addition to the module's list, the partner guide requires `[M]`:

- A unique `partner_agent` string in each event payload.
- At least one valid Custom Parameter; an event without one is rejected. (The module's wording says customer parameter; the Salesforce Webhooks guide separately says you must send at least one customer information field, and more fields improve matching. Send both kinds.)
- If email (`em`) and phone (`ph`) are sent directly, they must be hashed. In the Salesforce Webhooks route Meta hashes the email automatically on receipt, as described below.
- Partners whose advertisers use different CRMs must map each CRM's fields to `lead_id`, `event_name` and `event_time`.
- The CRM event structure differs from Conversions API events for web, offline, app or business-messaging events, so do not reuse those payloads.

#### Salesforce Webhooks setup in detail
The module says Salesforce Webhooks is a no-code alternative. Meta's guide says you do not write code, generate access tokens or build Conversions API payloads by hand `[M]`. The details:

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

#### Quality optimisation in the API
For an ad set with a CRM data source and the QUALITY_LEAD optimisation goal, `pixel_id` may be added to `promoted_object` for quality optimisation, without a `pixel_rule` (a `pixel_rule` is not needed when a `pixel_id` is supplied) `[M]`. The same developer pages tell developers to share CRM lead outcomes back through the Conversions API to improve lead optimisation, which is the loop in the module `[M]`.

Sources: F1, F55, F57, F97, F109, F110, F111, F115–F125, F128, F129, F203–F208, F209–F218, F222, F223, F230–F237, F251, F280.

- Whether Meta's 30 October 2025 post removing the 200-lead minimum exists and applies to advertisers; two vendor and search-snippet reports against partner pages that still state 200.
- The date of the change from 1,500 to 500 calls in the partner guide.
- Whether the partner guide's whole-batch rejection and the Salesforce route's behaviour on a bad event are the same.

### 2.9 Click-to-message ads
**Module section:** [08 — Leads and messaging, section 2.9](08-leads-messaging.md) · **What changed:** new feature detail (Messenger, Instagram-post and WhatsApp-boost rules), one conflict in a WhatsApp pricing statement, more evidence

The module's destinations, goals, eligibility rules, flow templates, metrics, WhatsApp pricing and the 13 August 2026 Marketing API change are unchanged. The three templates for Messenger lead ads (Start conversations, Automated chat, Partner app), the Instagram Direct template, the requirement that Start conversations and Partner app meet the eligibility for the Maximise number of leads through messaging goal, the Europe, Japan and South Korea restrictions and the Page-or-portfolio WhatsApp number rule are already there. What follows is detail a person building these ads or working with the API needs.

#### Messenger lead ads in the API: what is still documented
The module records that from v24.0 Messenger lead ads can no longer be created through the API but still can in Ads Manager `[M]`. Meta's Click to Messenger page, which carries that notice, still documents the API fields for Messenger Ads for Leads. Read them as a reference for existing ads and for the closely related general Click to Messenger ads, not as a recipe for creating new Messenger lead ads by API `[I]`. Other Meta pages state that the change (announced 2025-10-08 for Marketing API v24.0, available until 2026-11-10) affects the `messenger_lead_forms` endpoint, ad creatives for Messenger leads and reading Messenger lead-generation templates [M] ([source](https://developers.facebook.com/documentation/ads-commerce/marketing-api/marketing-api-changelog/version24.0.md)).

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

#### The lead message template and its flow
In a Messenger lead ad, the creative sets `page_welcome_message` to the `ctm_lead_gen_template_id` `[M]`. Rules around the template `[M]`:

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

The form behind a Messenger conversation is restricted `[M]`: it may use only the question types CUSTOM, EMAIL, FIRST_NAME, FULL_NAME, LAST_NAME and PHONE; a form with any other type is not eligible for Messenger conversations. It must set `block_display_for_non_targeted_viewer` to false, which marks it Open Sharing (in the module's terms, the sharing setting that lets shared-ad organic leads arrive), because setting it to true filters out organic leads.

Choosing between the templates, per Meta's help text: choose Start conversations if you plan to handle incoming messages manually, and Partner app if you plan to use third-party apps to automate conversations `[M]`. The Partner app template requires the Page to be set up for the Messenger Send API or the Instagram Messaging API, as the module says.

A **Call prompt** welcome message is a welcome message that invites the person to call. Set `landing_screen_type` to `call_prompt` and `media_type` to `text`; `call_prompt_data` is required and holds `call_prompt_message`, text that prompts a person to call your business `[M]`.

#### Click to Subscribe and marketing messages
For Click to Subscribe, `page_welcome_message` must set `landing_screen_type` to `marketing_messages` and `template_type` to `notification_messages` `[M]`. Ads that use the marketing messages template show clickers an invitation to opt in. After opt-in, marketing messages can be sent up to once per day; customers who do not opt in receive none `[M]`.

#### Showing catalog products in a Click to Messenger ad
A catalog connected to a Facebook shop is required, with at least 1 product item `[M]`. The campaign objective can be OUTCOME_ENGAGEMENT, OUTCOME_SALES, OUTCOME_LEAD or LINK_CLICK as the page writes them (the lead objective is spelled OUTCOME_LEAD here and OUTCOME_LEADS above; the page is inconsistent) `[M]`. It applies to single-image or single-video ads, or content from an existing Facebook post. For eligible multi-photo posts Meta can convert the photos to a video and add products; setting `multi_photo_to_video` `enroll_status` to OPT_OUT stops this, and omitting it from `creative_features_spec` means it is on `[M]`. The consequence of omission is that a creative can change without a deliberate choice, so set it explicitly if you want the photos left alone `[I]`.

#### Instagram posts used as ads
Meta's Instagram posts-as-ads guide says `[M]`:

- Instagram feed posts with a single photo, video, carousel or reel can become ads, as can feed posts with feed images, carousels or existing videos with product tags. Instagram TV posts cannot currently be used.
- Posts with copyrighted music or interactive elements such as filters cannot be boosted. The `boost_eligibility_info` field shows whether a media item can be boosted.
- The Instagram user ID of a business or creator account is read from the `instagram_business_account` field on the linked Facebook Page. The Instagram media ID from the Graph API becomes `source_instagram_media_id` in the ad.
- A Facebook post can be used for an Instagram ad only when its `is_instagram_eligible` field returns true; some Facebook posts cannot be. An existing Facebook feed post or Story can be the creative of an Instagram boost.
- The call to action can point to Instagram, Messenger or multidestination messaging.
- If an error says the creative is missing a DOF spec (the page does not expand the abbreviation), add `optimization_type` DOF_MESSAGING_DESTINATION to `asset_feed_spec`. An `enroll_status` error for Standard Enhancements is explained in the Standard Enhancements guide.

#### Publishing and review
A new ad is created with status PAUSED and changed to ACTIVE only when you are ready to launch; to publish through the API, repeat the creation call with status ACTIVE. A campaign in PAUSED status is not ready yet. After you publish, Meta reviews the ad, it shows PENDING_REVIEW, and it becomes ACTIVE and is delivered once approved. In Ads Manager the Review and publish button is in the upper right corner `[M]`.

Set up webhooks to receive a notification when someone clicks on your ad; the webhook mechanism is in section 2.14 `[M]`.

#### Boosting a Page post to click to WhatsApp
Beyond the module's requirement that a number be connected to a Page or business portfolio, Meta's help page describes the boost route `[M]`:

1. Create a business account by downloading the WhatsApp Business app or integrating the WhatsApp Business API, and connect it to your Facebook Page and make yourself its admin (alternatively connect the number to your business portfolio instead of a Page).
2. From the Page, boost a post. The boost option for click-to-WhatsApp works only on posts with external links, videos or single photos.
3. In the Goal section choose Get more messages; in the Apps section choose WhatsApp and pick your number.
4. Set up a welcome message as part of the flow.
5. Choose an audience; Create new lets you build one from traits such as age, location and interests.

The steps in Ads Manager vary by campaign objective, so follow the flow for your objective `[M]`.

Sources: F2, F3, F4, F5, F24, F25, F58–F60, F134–F159, F163–F165, F181, F182, F238–F242, F243–F245, F246–F250, F251–F257, F258–F264, F265–F268, F269, F270–F273, F309–F312, F313, F314, F317, F318, F319.

- The two statements in one vendor article about how long the WhatsApp free entry-point window lasts (24 hours and up to 7 days); read Meta's pricing documentation.
- Which fields of the Click to Messenger developer page still apply to Messenger lead ads after the v24.0 deprecation.
- The meaning of the abbreviations "CF or PE" and "DOF" on Meta's developer pages.
- Whether Instagram Direct purchase optimisation is available (only an AI assistant answer says yes).
- WhatsApp message rates for countries other than the French example.

### 2.12 What Meta says its lead and messaging products achieve
**Module section:** [08 — Leads and messaging, section 2.12](08-leads-messaging.md) · **What changed:** more evidence; no new Meta-published result in the material for this update

Every figure in the module's 2.12 table is still the latest Meta-stated result found, and the module's warning that these figures use different baselines and cannot be added together still applies. No Meta page used for this update gives a new product-result figure. The Meta-attributed numbers below reached us through vendor blogs, so they are in the evidence table, not here.

Sources: F192.

- A Meta-published result for lead products in 2026; the last dated Meta figures in the module are from 2024 and 2025, plus case pages up to 28 October 2026.

### 2.14 Retrieving and routing leads (new)
**Module section:** [08 — Leads and messaging, section 2.3 (Getting leads out of Meta) and 2.5](08-leads-messaging.md) · **What changed:** new feature (the module has only a four-row table; this section explains webhooks, tokens, permissions and time filters)

The module's table lists four ways to get leads out of Meta: download, CRM integration, webhook and bulk read. This section explains the two routes that need code: the webhook and the Graph API read. Meta's Graph API is its programming interface.

#### The two terms
A [**leadgen webhook**](14-glossary.md#leadgen-webhook) is, in plain words, a message Meta's servers send to your server the moment someone submits a lead form, so that you do not have to keep asking whether anything new arrived. Precisely, it is a notification for the `leadgen` field of a Page subscription, sent when a lead is created; the `leadgen_id` it carries is then used to fetch the lead's data `[M]`.

[**Lead retrieval**](14-glossary.md#lead-retrieval) is, in plain words, getting the answers a person gave. Precisely, it is a Graph API read of a lead (or of all leads for a form) using the `leadgen_id`, which needs the `leads_retrieval` permission `[M]`.

The `leadgen_id` is the same 15 to 17 digit Meta lead ID the module describes; it is also what the CRM integration uses as its highest-priority matching field, so storing it in your CRM serves both routes `[M]`.

#### Webhook route or bulk read
The webhook is sent when a lead is created, and the `leadgen_id` in it is used to fetch the lead's data `[M]`. Real-time lead webhook pings can be delayed by up to a few minutes `[M]`. Meta's guidance on choosing `[M]`:

| Route | Use it when | Needs |
|---|---|---|
| Webhook, then fetch by `leadgen_id` | You need frequent or near-real-time updates | A Page that has installed an app configured for webhooks; the `pages_manage_metadata` permission (required only for webhooks); a long-lived Page access token for continuous fetching |
| Bulk read | You fetch leads a few times a day | The `leads_retrieval` permission and a token; time filters (below) |

Partners that send CRM events are told to use a webhook or a Graph API bulk read to find the `lead_id` `[M]`. A third route needs no code: a CRM connector such as Zapier, where a test trigger pulls in a lead from Meta and displays the Lead ID, and the setup asks you to connect the ad account and pick the Page and lead forms `[M]`.

#### Setting up a leadgen webhook, step by step
Meta's quickstart uses the Graph API Explorer (a Meta developer tool for sending test requests) `[M]`:

1. **Get a user token with the right permission.** In Graph API Explorer, Get User Access Token with `pages_manage_metadata` exchanges the app token for a User access token carrying that permission.
2. **Turn it into a Page token.** After Get Token, selecting your Page exchanges the User token for a Page access token. The Page token must be requested by a person who can perform the ADVERTISE task on the Page.
3. **Check what is installed.** A GET to the Page's `subscribed_apps` edge returns an empty data set if no apps are installed on the Page.
4. **Install the app and subscribe to leadgen.** Send a POST to the Page's `subscribed_apps` edge using the Page access token. In Explorer, replace the default query with the Page id followed by `/subscribed_apps?subscribed_fields=leadgen`.
5. **Receive and fetch.** When a lead is created your endpoint receives the `leadgen` notification; use its `leadgen_id` to fetch the lead.

Two reasons no notification arrives `[M]`: the Page has not installed the app configured for webhooks, or the Page has disabled the App platform in its App Settings.

#### Permissions, tokens and app status
| What you want to read | Token and permissions Meta lists `[M]` |
|---|---|
| Lead data and ad-level data together | A token from a person who can advertise on the Page, plus `ads_management`, `leads_retrieval`, `pages_show_list`, `pages_read_engagement` and `pages_manage_ads` |
| Ad-level fields only | A Page or User token from a person who can advertise on the ad account and the Page, plus `ads_management`, `pages_read_engagement` and `pages_show_list` |
| Leads | `leads_retrieval` |
| Webhooks | `pages_manage_metadata`, in addition |

Reading lead data also requires Page Admin access or flexible permissions, as the developer page states `[M]`. To retrieve lead data, the app must request `leads_retrieval` and `pages_manage_ads` in App Review, and after approval Business Verification must be completed `[M]`. An app in Development mode cannot retrieve leads, and for testing, Development-mode app users see only leads submitted by someone with a role in the same app `[M]`.

**Token type.** Page access tokens are recommended for lead ads because they are rate-limited by active users on the Page, while user access tokens are rate-limited by active users on the app, usually just one for a lead-ad integration `[M]`. Use a long-lived Page token for continuous webhook fetching, but note that token lifetimes can change without warning or expire early, so build the integration to detect a token error and re-authorise rather than assume a fixed expiry `[M]` `[I]`. Meta's other page, which says a Page or User token works, is the conflict the module already records.

The rate limit per Page is as the module states (200 × 24 × leads created in the past 90 days, per 24 hours); the module's worked example applies.

#### Reading leads: time filters and what the result contains
- Lead filter timestamps must be Unix timestamps (seconds since 1 January 1970, UTC). The filter operator must be LESS_THAN, GREATER_THAN or GREATER_THAN_OR_EQUAL `[M]`.
- If `from_date` is missing or earlier than the form's creation, the form creation time is used. If `to_date` is missing or later than now, the current time is used `[M]`.
- Worked example `[I]`: 1 December 2026 00:00 UTC is 1796083200 and 2 December 2026 00:00 UTC is 1796169600. A filter of GREATER_THAN_OR_EQUAL 1796083200 combined with LESS_THAN 1796169600 selects leads created on 1 December 2026 UTC and no others, so two daily reads never overlap or leave a gap.
- A form can be reused across ads, so reading leads by form can return far more leads than a single ad `[M]`.
- Leads can lack Ad IDs or Adgroup IDs when the person requesting them lacks advertiser privileges on the Ad Account `[M]`. This is why the token must come from a person who can advertise.
- Answers to an optional custom disclaimer checkbox are not in `field_data`; read them with the `custom_disclaimer_responses` field `[M]`.

#### Where each lead's ID must be stored
Each Salesforce lead must store its Meta lead ID, 15 to 17 digits `[M]`. Whichever route you use to fetch leads, write the `leadgen_id` into the CRM record on arrival; without it the CRM events in section 2.5 cannot be matched to the lead `[I]`.

Sources: F6, F26, F27, F31, F34, F35, F36, F54, F56, F127, F130, F131, F162, F183, F197, F198, F199, F200, F201, F202, F275, F276, F277, F278, F290, F291, F292, F293, F294, F295, F296, F297, F298, F299, F300, F301, F302, F303, F304.

- How the webhook should be verified and how replies are acknowledged: the pages used say only that a notification is sent and that the lead is fetched by `leadgen_id`.
- How to recover notifications that never arrived: the pages used do not say; a bulk read with a time filter is the nearest documented route `[I]`.
- Whether the Page-versus-User token difference changes rate limits in practice; two Meta pages describe the token differently.

## Open questions from the module, now answered

Checked on 2026-12-05: open questions listed in [08-leads-messaging](08-leads-messaging.md) that a platform page read for this knowledge base does answer, fully or in part.

- **Open question:** The module said no Meta page documents a website-lead campaign optimised for a deeper event or a sequence of events. A platform page states that advertisers can optimise for lead quality on instant forms and website forms using first-party data integrations [M] ([source](https://www.facebook.com/business/ads/ad-objectives/lead-generation)). Still not known: whether sequences of events are supported.
- **Open question:** The module said it was not known whether Ads Manager shows lead value optimisation for every conversion location. A page states that under Leads with instant forms the goals include Maximise value of conversions, and that the options shown change with the chosen conversion location [M] ([source](https://www.facebook.com/business/help/375478503258484)). Still not known: which locations show the goal.
- **Open question:** The module said Instagram Direct purchase optimisation eligibility, and WhatsApp purchase and lead eligibility as the Ads Manager screen states it, were not known. A page states WhatsApp leads optimisation needs at least 1 lead or purchase event shared with Meta from ad chats identified within 7 days of the click, set up through the WhatsApp Business app lists or a partner using Conversions API for Business Messaging, with each Page qualifying separately [M] ([source](https://www.facebook.com/business/help/575610661605746)). Still not known: Instagram Direct purchase eligibility and the Ads Manager wording.
- **Open question:** The module said one feature table lists catalogue lead ads on Instagram while another page says they are not supported, and left it unresolved. A platform page on lead ads on Instagram states that Advantage+ catalogue ads for leads are not supported there [M] ([source](https://www.facebook.com/business/help/563690893827148)).
- **Open question:** The module said the removal date for Instagram Explore and Messenger Stories in lead ads was unclear between the API, Help Centre pages and an agency report. A platform page (developer blog, July 2026) states the Messenger Stories value is removed from `messenger_positions`, from 29 July 2026 for v26.0 calls and from 27 October 2026 for all API versions [M] ([source](https://developers.facebook.com/blog/post/2026/07/29/introducing-graph-api-v26-and-marketing-api-v26/)). Still not known: the Instagram Explore date and whether the interface differs from the API.

## Check yourself

1. Which two permissions does a webhook route need that a bulk read does not, and which permission do both need to read the leads?
   **Answer:** The webhook route additionally needs `pages_manage_metadata`, which is required only for webhooks, plus a Page that has installed an app configured for webhooks. Reading the leads needs `leads_retrieval` in both cases.
2. A webhook is set up correctly but no notification arrives. What are the two documented reasons?
   **Answer:** The Page has not installed the app configured for webhooks, or the Page has disabled the App platform in its App Settings.
3. Your app is in Development mode. Can it retrieve leads?
   **Answer:** No. An app in Development mode cannot retrieve leads. The app must request `leads_retrieval` and `pages_manage_ads` in App Review, and Business Verification must be completed after approval.
4. A business administrator customises lead access, and a Page admin with only basic rights can no longer download leads. Why?
   **Answer:** Once access is customised through Leads Access Manager, a Page admin with only basic rights gets lead access only if the business administrator set it up for that person. Until then, downloads or CRM connections run by that person stop working (the consequence is an inference).
5. What changed in Meta's partner guide for the higher API access tier?
   **Answer:** The threshold is now 500 Marketing API calls in the past 15 days, replacing the older 1,500 calls with an error rate under 10%, and the tiers are called Limited Access and Full Access. The guide gives no date for the change.
6. Why should you write the `leadgen_id` into your CRM record as soon as a lead arrives?
   **Answer:** It is the same 15 to 17 digit Meta lead ID that the CRM integration uses as its highest-priority matching field, and without it the CRM events in section 2.5 cannot be matched to the lead.

## Connects to

- [08 — Leads and messaging](08-leads-messaging.md): the module this supplement updates
- [02 — Signals](02-signals-update.md): signals and event data that feed the CRM loop
- [03 — Campaign structure](03-campaign-structure-update.md): campaign structure that leads and messaging campaigns sit inside
- [00 — Foundations](00-foundations-update.md): shared foundations and terms
- [14 — Glossary](14-glossary.md): definitions of leadgen webhook and lead retrieval
