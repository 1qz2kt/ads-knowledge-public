# 03 — Campaign structure: December 2026 update

Verified on: 2026-12-05 · Supplement to [03 — Campaign structure](03-campaign-structure.md) (verified 2026-12-01) · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (1 statement that said something was not known corrected from platform pages)

**How to use this supplement:** read it after the module, or jump from a module section to the section with the same number here. It lists only what is new, changed or better supported since the module was verified.

## Summary of changes

- Section 2.1 adds a path to create an ad under an existing campaign or ad set (Create, then Use existing campaign), with rules: the campaign or ad set must already be published and approved, and the campaign's objective limits placements and formats `[M]`.
- Section 2.1 and 2.2 add where call ads sit in the objective choice: a call ad needs the Sales objective at campaign level, or Traffic, Leads or Sales at ad level; a call add-on is limited to Traffic, Leads or Sales `[M]`.
- Section 2.2 adds a condition on personalised destinations: the controls appear only for sales-objective campaigns with the Website conversion location `[M]`.
- Section 2.2 adds Instagram Direct ads (Traffic, Engagement, Leads or Sales; not targetable to people under 18) and three messaging lead-generation templates, with CRM download only for the Automated chat template `[M]`.
- Section 2.3 and 2.5 add Meta's learning-phase advice: more ad sets and ads in one campaign can keep it in learning longer, and settings changes should be entered in bulk `[M]`. Practitioner learning-phase figures are mixed and do not reconcile `[P]`.
- Section 2.4 adds Advantage+ catalogue ads for lead generation (Instant forms or Calls, with a catalogue and a Meta pixel) `[M]`.
- Section 2.5 turns 70 ad sets into a recommended ceiling and adds new rules: add ad sets in bulk (one active ad set can take about two hours to re-adjust), and do not pause low-delivery ad sets `[M]`.
- Section 2.10 adds A/B test guidance: at least 100 events, 2 to 30 days, 65% confidence for a winning A/B result, 90% for a lift test `[M]`.
- Section 2.11 is new: event ads, with an Interested-button type (Engagement) and a Get-tickets-button type (Sales, in-person ticketed events only) `[M]`.
- Section 2.12 is new: ads from existing posts, with conditions on compatible posts, active stories and the iOS fee, plus ad previews and sharing rules `[M]`.
- Section 2.13 is new: special ad category set-up rules, including the US financial products requirement and the EU TTPA limit on social issue ads `[M]`.
- Section 2.14 is new: Meta Business Agent on ads, switched on in the ad's creative step for eligible website-based campaigns `[M]`.

### New terms

- [**event ad**](14-glossary.md#event-ad): an ad that promotes a Facebook event, so people can respond to it or buy tickets, instead of promoting a product or a website `[M]`
- [**Meta Business Agent on ads**](14-glossary.md#meta-business-agent-on-ads): a feature that lets Meta's agent chat with people who respond to an ad; it may not be available to every advertiser `[M]`
- [**personalised destination**](14-glossary.md#personalised-destination): a setting that chooses where a person lands after clicking the ad's call to action, instead of one fixed address `[M]`

## What changed, section by section

### 0 Changes since 1 December 2026

The Meta help pages behind these rows carry no change date, so the first column says when they were read, not when Meta changed them. "Previously" means what the published module says.

| Date | What changed | Where it matters (module section) | Tag |
|---|---|---|---|
| As of December 2026 (undated help pages) | Meta's learning-phase advice now names two structure habits: too many ad sets and ads in one campaign lengthens the time spent in the learning phase, and changes to campaign settings should be entered in bulk to keep that time short | 2.6 Account structure (learning phase); 2.5 Budget structure | `[M]` |
| As of December 2026 | Call ads can be created at campaign level (objective Sales) or at ad level (objective Traffic, Leads or Sales); a call add-on is limited to Traffic, Leads or Sales; call ads and call add-ons can be scheduled to Business hours | 2.1, 2.2, 2.3 | `[M]` |
| As of December 2026 | A call to action can be removed from an ad made from an existing post, and a stock image can be picked during event-ad creation when no image exists (where the button is shown) | 2.11, 2.12 | `[M]` |
| As of December 2026 | Meta Business Agent (a Meta feature whose chats with people who respond to ads are managed in Messenger, Instagram Direct or Meta Business Suite) can be switched on in the ad's creative step for eligible campaigns | 2.14 (new) | `[M]` |
| As of December 2026 | Event ads, ads from existing posts, ad previews and the special-ad-category set-up steps are written up as full paths | 2.11, 2.12, 2.13 (new) | `[M]` |
| 2026-09-21 (practitioner article) | A vendor published aggregated data that compares ad sets still in learning with ad sets that exited it | 2.3, 2.5 (evidence) | `[P]` |
| As of December 2026 (video claim) | A video says the Advantage+ shopping campaign "is no longer available under the old name" and is now the Advantage+ sales campaign; the module already records the retirement of the legacy type in stages, so this adds only the name | 2.4 | `[S]` |

Sources: F1–F7, F9–F13, F17, F36, F38–F40, F193–F194

### 2.1 The three settings that define a conversion campaign
**Module section:** [03 — Campaign structure, section 2.1](03-campaign-structure.md) · **What changed:** new creation paths (existing campaign, existing post, calls, events) and one new rule about which objective unlocks which option

The module explains the objective, the conversion location and the performance goal. This supplement adds the paths for creating a campaign or an ad that the module does not describe, and the rules that decide which options you will see.

#### What decides which options appear
The help pages say that the objective you choose decides which optimisation options appear later, that some placements and previews are unavailable for some objectives, and that the options shown also differ by account type and buying type `[M]`. This confirms the module's statement that the objective works as a menu. What it adds: if an option you expect is missing, check the objective and the account type before looking for a bug `[M]`.

A payment method must be on the ad account before you create a campaign; Ads Manager prompts you for one before you can publish your first ad `[M]`. A reservation campaign uses its own separate set-up instructions instead of the standard flow `[M]`. For the objective in the create flow, you pick one and click Continue; a third-party video says the choice is one of awareness, traffic, engagement, leads, app promotion or sales `[S]`. An AI assistant answer says the objective cannot be changed after the campaign is created; no help page read states this, and the module notes that the API page does not say either `[A]`.

#### Creating an ad under an existing campaign or ad set (new)
Meta documents a path that avoids rebuilding a campaign `[M]`:

1. In Meta Ads Manager select **Create**, then choose **Use existing campaign** and pick or type the campaign name in the Choose a campaign box.
2. To make a new ad set and a new ad under that campaign, stop there and select **Continue**.
3. To reuse an existing ad set as well, choose **Use existing ad set** in the ad set drop-down and select **Continue** to create the new ad.

Rules that come with this path:
- The campaign or ad set must have been published and approved before `[M]`.
- The campaign's objective decides which placement options the new ad set offers and which ad formats the new ad offers `[M]`.
- If the existing ad set has reached its end date, change the end date to a future date in the ad set's Budget and schedule section before you can use it `[M]`.
- Duplicating an ad leaves the original unchanged. The duplicate stays in the older ("original") creative workflow if you switched back to the original creative experience or if the ad uses a feature the newer multi-media workflow does not yet support `[M]`.

#### Creating an ad from an existing post (new)
Choose the ad objective and click Continue, then in Ad setup use the drop-down to pick **Use existing post** `[M]`. Under Conversion, the conversion location **App** makes app ads, **Website** sends people to an online destination, **On your ad** gets people to watch a video or interact with the post or event, and **Messaging apps** makes ads that click to message `[M]`. The Conversion section does not appear for an awareness objective `[M]`. Full conditions are in 2.12.

#### Call ads and call add-ons: where they sit in the objective choice (new)
A call ad is an ad whose main action is a phone call; a call add-on is a Call now button added to an ad whose main action is something else `[M]`. At campaign level a call ad needs the **Sales** objective; at ad level the objective can be Traffic, Leads or Sales `[M]`. A new lead ad with calling is created in Ads Manager (desktop or app) by choosing **Calls** as the conversion location or destination, depending on the objective `[M]`. A call ad can run under Awareness, Traffic, Engagement, Leads or Sales; a call add-on only under Traffic, Leads or Sales `[M]`. Previously the module listed Calls only as a Sales and Leads conversion location, with no objective limits.

#### Other creation paths in one table
| Path | Objective and key choice | Source tag |
|---|---|---|
| Event with tickets, from Ads Manager or a Page | Goal section picks the objective; Sell tickets or Awareness (see 2.11) | `[M]` |
| App ad | Start with + Create; Conversion location must be App; Traffic is one of the two app objectives and aims to get more people to open the app | `[M]` |
| Instagram Direct ad | Traffic, Engagement, Leads or Sales (see 2.2) | `[M]` |
| Social issues ad | Select the special ad category in campaign setup (see 2.13) | `[M]` |

After you finish the steps the campaign goes to review, and after it passes it should start on the schedule you set `[M]`. To start on desktop click **+ Create** at the top left of Ads Manager, name the campaign, and click Next at the bottom right to reach the ad set level `[M]`.

Common mistakes: expecting the objective to be editable later; building a new campaign when an existing approved ad set would do; forgetting that the existing campaign's objective limits the formats.

Sources: F18–F23, F31–F37, F41–F47, F48, F51, F27–F28, F38–F40, F131, F212–F213, F221–F223, F224, F227, F292–F296, F309–F314

### 2.2 Conversion locations and destinations
**Module section:** [03 — Campaign structure, section 2.2](03-campaign-structure.md) · **What changed:** new feature (Instagram chat ads, messaging lead generation and Meta Business Agent as destinations), one new condition on personalised destinations

#### Personalised destinations: a condition the module lacks
A [**personalised destination**](14-glossary.md#personalised-destination) is a setting that chooses where a person lands after clicking the ad's call to action, instead of one fixed address `[M]`. The module says the options exist. What it lacks: the Main destination and Personalised destinations controls appear only for ads in a sales-objective campaign whose conversion location is Website `[M]`. The main destination can be the website, an Instant Experience or a Facebook event `[M]`. Some personalised features may be on by default, and the **Edit** link under Personalised destinations is where you switch them on or off and see an example preview of each `[M]`. Meta says the feature may not yet be available to every advertiser `[M]`.

#### Instagram Direct ads (new)
An Instagram Direct ad opens a chat in Instagram messages when someone clicks `[M]`. Rules `[M]`:
1. You need an Instagram business account (professional account); create one if you have none. To advertise on Instagram generally the account must be professional (business or creator).
2. Choose the objective Traffic, Engagement, Leads or Sales.
3. For Traffic, Engagement or Sales set the conversion location to **Message destinations**; for Leads choose **Instagram**.
4. If no Instagram account shows in the Message destination section, connect one there.
5. Ads that click to Instagram messages cannot be targeted to people under 18.
6. They appear in Instagram Feed or Stories.

#### Messaging lead generation (new)
Create a Leads campaign, choose Instagram, Messenger or WhatsApp as the message destination, and create a chat template; the ad sends interested people to the app you chose `[M]`. Three templates are named `[M]`:

| Template | What it is | Meta recommends it for |
|---|---|---|
| Start conversations | A short list of frequently asked questions or icebreakers with instant replies, after which you chat directly | Businesses very responsive to messages that qualify and nurture leads in Messenger |
| Automated chat | A flow that asks questions; afterwards you continue in Messenger or download lead data through a CRM or as a CSV file | Businesses that qualify a large number of leads |
| Partner app | Messaging handled through a third-party app | Advanced advertisers who rely on such apps |

Connecting a CRM to download leads is available for Instagram Direct and Messenger only with the Automated chat template `[M]`. Meta says messaging leads can be nurtured at lower cost than by phone and in a more responsive way than by email `[M]`. Under Message template you can create a new template or reuse one `[M]`. The module's table of conversion locations for Leads already lists these destinations; the template rules are new.

#### Calling and callbacks
Website and calls conversion locations let one ad optimise for both at once `[M]` (the module already says this). New: an optional callback-requests feature lets people pick a preferred date and time for a call back, delivered as a spreadsheet or on Messenger `[M]`. See 2.3 for goals and 2.4 for catalogue lead ads.

#### Meta Business Agent as a place where chats happen
Agent chats for ads on Instagram are managed in Instagram Direct messages; Meta Business Agent can also be added to your website and to Messenger, Instagram or WhatsApp `[M]`. Details are in 2.14.

A video says the Traffic objective optimises for link clicks, landing page views, Messenger, Instagram profile visits or calls at lower cost `[S]`; it fits the module.

Sources: F53–F75, F198, F230, F253, F315–F319, F76

### 2.3 Performance goals and what delivery optimises for
**Module section:** [03 — Campaign structure, section 2.3](03-campaign-structure.md) · **What changed:** new rules for call ads and event ads; learning-phase evidence is new

#### Call ads and call add-ons
For call ads, **Maximise number of calls** is the default goal and, at campaign level, the only goal you can choose `[M]`. The module's table already lists it; the new part is that no alternative exists at that level. A call add-on is optimised only for website conversion events, not calls `[M]`. Calls are counted in Call insights in Meta Business Suite: calls placed, 20-second calls, 60-second calls and callback requests submitted `[M]`. The attribution setting for a call ad is chosen at ad set level `[M]`. In one Meta experiment, call ads scheduled to run only during business hours delivered more call conversions than ads not scheduled that way; no size or period is stated `[M]`. Scheduling to the business hours you list means someone is available to answer `[M]`.

#### Event goals
Online events and events that need no tickets optimise for event responses and show an **Interested** button; in the Goal section, **Awareness** gives an Interested button and **Sell tickets** gives a Get tickets button `[M]`. See 2.11.

#### Staying in the learning phase
The module explains that an ad set needs about 50 results in the week after its last significant edit. Meta adds two points: more ad sets and more ads in one campaign can keep it in learning longer, and when you change campaign settings you should enter the changes in bulk to minimise learning time `[M]`. A vendor warns against switching to a higher-funnel event, such as add to cart, only to escape the Learning limited label `[P]`. This agrees with the module's worked example, which shows the same trade-off. A video claims that turning on Advantage+ placements widens reach and helps ad sets reach 50 events a week `[S]`; see the hypotheses block. An AI assistant answer says the Advantage+ set-up appears for Sales, App promotion and Leads, which matches the module `[A]`.

Sources: F1, F2, F77–F84, F125, F256–F257, F273–F274, F280–F283, F7, F80

### 2.4 What makes a campaign Advantage+
**Module section:** [03 — Campaign structure, section 2.4](03-campaign-structure.md) · **What changed:** new feature (Advantage+ catalogue ads for lead generation) and new conditions on where Advantage+ is available

#### Advantage+ catalogue ads for lead generation (new)
An Advantage+ catalogue ad shows items from a product catalogue (a list of products or services you upload) inside an ad. For lead generation you need a catalogue and a Meta pixel installed `[M]`. Create one by choosing **Instant forms** or **Calls** as the conversion location at ad set level `[M]`. For instant-form catalogue lead ads, select **Carousel** as the format at ad level `[M]`. The leads data then includes a retailer_item_id field that tells you which carousel card the person clicked `[M]`. For call ads, phone numbers typed into catalogue items in Commerce Manager are found and used for each item automatically `[M]`. Automotive advertisers must use a vehicles catalogue and modify the pixel for vehicles; travel advertisers need a hotel catalogue and a pixel modified for hotels `[M]`. The optional **Chat with leads from instant form** box under Follow up with leads helps nurture leads after they fill in the form, and leads can be downloaded from Meta or sent to a connected CRM `[M]`.

#### Where Advantage+ features are available
In Ads Manager every Advantage+ feature available to the advertiser can be reached, and full Advantage+ features are available only there; Meta Business Suite offers some of them; boosting in the Instagram app sets audience and placements automatically `[M]`. Special ad category and pharmaceutical campaigns may not get all Advantage+ features `[M]`. Manual options remain available even where Advantage+ settings show as on, which the module already says `[M]`.

#### Where the module already agrees
A video repeats that the shopping type combines prospecting and retargeting in one campaign `[S]`.

Sources: F85–F89, F190, F251–F255, F303, F299, F344

### 2.5 Budget structure
**Module section:** [03 — Campaign structure, section 2.5](03-campaign-structure.md) · **What changed:** number changed (70 ad sets becomes a recommended ceiling) and new troubleshooting rules

#### Meta's best practices and troubleshooting for Advantage+ campaign budget
An Advantage+ campaign budget is one budget that Meta spreads across the ad sets automatically; the module covers it. Meta's troubleshooting page adds the following `[M]`.

| Item | What the page says | Difference from the module |
|---|---|---|
| Ad set count | Keep each Advantage+ campaign budget campaign at no more than 70 ad sets | The module states 70 as a point after which editing is limited; the page also gives it as a goal |
| New ad sets | After the initial set-up add extra ad sets in bulk; adding one active ad set can take about two hours for the budget to re-adjust | New: the two-hour figure |
| Pausing | Do not pause and unpause ad sets by hand; pausing an ad set removes it from the budget's consideration; do not pause low-delivery ad sets | New |
| Why not to pause | Pausing a low-delivery ad set today stops the budget finding later opportunities, which can raise the cost per action of active ad sets | New explanation of the mechanism |
| Non-delivering ad set | An ad set that is not delivering is finding no opportunities, so no budget can be given to it; make sure every ad set can be delivered | New |
| Audience size | Where audiences differ greatly in size, the largest audiences will probably get the most budget; if you need strict per-ad-set budgets use ad set budgets | The module has the choice; this adds the size effect |
| Spend limits | Use ad set spend limits sparingly or not at all; too many constraints, especially with a cost or bid control, can make an ad set deliver less or not at all | Confirms the module; adds the cost-control link |
| Reading results | Analyse at campaign level; check total optimisation events and average cost per optimisation event | Confirms the module |

If a campaign is not delivering as expected, Meta says that campaign, ad set or ad settings may be non-optimal, and that you should learn how the budget works so you can tell normal behaviour from a problem `[M]`.

Worked example `[I]`: a campaign has 3 active ad sets and one has had almost no delivery for two days. If you pause it, the budget can no longer consider it, and if audience conditions improve later the system cannot use it; Meta says this can raise the cost per action of the active ad sets `[M]` `[I]`.

#### Choosing the budget level
A campaign budget (also called Advantage Campaign Budget) lets Meta spread the budget across ad sets automatically; an ad set budget gives manual control over how much each ad set spends; you choose this at campaign level `[M]`. A video says that setting the budget at ad set level lowers the shopping campaign's Advantage+ score to about 93 points `[S]`; no page read gives the scoring rule. An A/B test can only be configured after the campaign is published `[M]`.

Sources: F93–F105, F95–F97, F119, F121–F122, F225, F232–F238, F110

### 2.10 Meta's own performance claims
**Module section:** [03 — Campaign structure, section 2.10](03-campaign-structure.md) · **What changed:** more evidence; new test-confidence thresholds

The module's table lists Meta's claims. This section adds what Meta says about how to test them, and which claims repeat what is already there.

#### Test confidence guidance (new)
An A/B test splits your audience into groups that see different versions of one thing. Meta's advice `[M]`:
- Test one variable at a time.
- Do not use the A/B test audience in any other campaign running at the same time.
- Results start to show once at least 100 events are observed for the cost per result being tested.
- Keep the test running at least 2 weeks and no more than 30 days.
- Judge the final result only after the test has ended; in Experiments, find the test and click **View report**; the Test details section shows name, schedule, ads seen and how spend was spread.
- 65% or higher confidence represents a winning result for an A/B test; 90% or higher represents a statistically reliable result for a lift test.
- Meta suggests tests have an estimated power of 80% or higher; a power calculation is only an estimate and does not guarantee a causal result.
- In a Meta study, winning A/B tests had on average a 30% lower cost per result.

Two different confidence thresholds exist because the two test types answer different questions: 65% asks which version is likely better, 90% asks whether the ads caused extra conversions `[I]`. Module 10 explains reading results.

#### Claims that repeat or add
A high opportunity score does not reflect actual or future performance and does not guarantee results `[M]`. An AI assistant relayed the 11.7% lower cost per action claim for Advantage+ placements, which is already in the module table, and noted that it is Meta's own claim `[A]`. A video says following Meta AI campaign-score suggestions cuts cost per result by 5 percent `[S]`; no page read gives this figure. A video repeats an average 22 percent higher return on ad spend for Advantage+ campaigns; the module already records this as relayed from a developer announcement, and no Meta page read carries it. Meta's omnichannel ads page gives 15% lower median cost per omni purchase and 21% higher store incremental return on ad spend; both apply to their stated conditions, so report each with its source `[M]` `[S]`.

Sources: F114–F118, F120, F123–F124, F126, F130, F204–F206, F249–F250, F112

### 2.11 Event ads (new)
**Module section:** [03 — Campaign structure, section 2.11](03-campaign-structure.md) · **What changed:** new feature (module has no event-ad section)

An [**event ad**](14-glossary.md#event-ad) is an ad that promotes a Facebook event, so people can respond to it or buy tickets, instead of promoting a product or a website `[M]`.

#### Requirements before you start
1. A Facebook event must exist before it can be promoted `[M]`.
2. You must be a Page admin or have advertiser permissions for the Page that hosts the event, and the Page chosen for the ad must host or co-host the event `[M]`.
3. The ad account must be set up in Meta Ads Manager `[M]`. Without a Facebook Page you need a business portfolio with your Instagram account added to it `[M]`.
4. If **Boost an event** does not appear, the event was probably created from a personal profile; it must be created from the Facebook Page `[M]`.

#### The two event ad types
| | Interested-button ad | Get-tickets-button ad |
|---|---|---|
| Objective | Engagement | Sales |
| Key setting | Engagement type: Event responses | Single image or video format in Ad setup |
| Events that qualify | Online events or events with no tickets | Only in-person events that have tickets and Admission information; events without tickets, online events or events lacking Admission information cannot run Traffic or Sales event ads |
| Goal-section label | Awareness gives an Interested button | Sell tickets gives a Get tickets button |
| Instagram | not stated | Tickets button can run on Instagram, shown as Buy tickets |
All from `[M]`.

#### Steps in Ads Manager
1. Create a campaign with the objective for your ad type.
2. Set the conversion location to **On your ad**.
3. In the Event section, enter the event title or URL; the cover image or video and description fill in automatically.
4. In Identity choose the Page used to promote the event.
5. In Ad creative set the destination to **Facebook event**; change the media in the Media section or the text in Primary text. The Description box fills in automatically and can be edited.
6. Click **Publish**; after approval the ad starts in the selected placements `[M]`.
Only in-person events with tickets show in the Event box `[M]`.

#### Creating from a Page
Click **Advertise** on the Facebook Page, choose the goal (Sell tickets or Awareness), then set audience, duration, budget and optional conversion tracking before publishing `[M]`. A Page-boosted event ad runs on Facebook Feed `[M]`. A Page can be linked to an Instagram professional account so ads appear on both `[M]`. If no image is available, a stock image can be chosen during creation `[M]`. Use an engaging image with little or no text, not a text-heavy flyer `[M]`.

Common mistakes: creating the event from a personal profile; choosing Sales for an event without tickets.

Sources: F29–F30, F79, F131–F151, F256–F260, F320–F325, F3, F137, F256

### 2.12 Ads from existing posts and previews (new)
**Module section:** [03 — Campaign structure, section 2.12](03-campaign-structure.md) · **What changed:** new feature (module has no section on existing posts or preview)

#### Using an existing post as an ad
Steps: Create, pick the ad objective, Continue, in Identity select your Page and (if applicable) Instagram account, then in Ad setup choose **Use existing post** `[M]`. Conditions `[M]`:
- Some posts are not compatible with the chosen objective; a post whose call to action has a different goal cannot be used; some calls to action are unavailable for existing posts.
- An Instagram story can become an ad only if active; archived stories or stories added to highlights cannot be selected.
- To search by post ID, use the ID shown in the ID column of page posts, not an ID copied from a URL.
- Some ad types need extra information (a phone number for call ads, a website link for website ads); editing these details on the ad also changes the existing post.
- The call to action can be removed from both the new ad and the post with **Remove**, but the button may be missing where the ad type requires a call to action.
- Feed posts, Reels, Stories and partner content can be boosted from the Instagram app; boosting on instagram.com has the same features. The iOS app requires payment with available funds, and in most regions a 30% Apple service fee on the total ad payment, before taxes and local fees, may apply; instagram.com avoids it.

Worked example of the fee `[I]`: if you add funds worth USD 100 in the iOS app, a 30% fee means about USD 30 goes to the fee, which Meta words as applying to the total ad payment `[M]`; on instagram.com no fee applies `[M]`.

Meta Business Suite can schedule posts, create ads, manage permissions and show insights `[M]`.

#### Previewing an ad
Ad preview shows how an ad may look across placements and devices `[M]`.
| Case | How |
|---|---|
| Unpublished ad | In Ads Manager click + Create and complete the steps; preview appears right of the ad on desktop; the campaign must already contain at least one ad set; previewable at any stage |
| Published ad | The campaign must contain at least one published ad; click Ads, select it, click Edit in the menu above the table; Advanced preview shows placements; See post opens a new browser tab |
| View on Facebook | Previews on a mobile device: refresh the Feed to see it; it stays 10 minutes; it is not actually delivered |
| Share | In Ad preview choose Share; copying the URL lets colleagues view published or unpublished ads |

Sharing rules `[M]`:
- Viewers of a published ad's preview are asked to allow the ad to show in all selected placements for 24 hours.
- An unpublished ad's preview URL can stay active for 30 or 60 days, and stops working once the ad is published.
- Shared previews show only the original creative and one possible variation (one page says only the original); variations cannot be shared. The platform's own help pages disagree here: one says a shared preview includes the original creative and one possible variation, another says only the original creative.
- Sending the preview notification to a Facebook profile works only on iOS, not on Android or Instagram.
- For an unpublished ad you can turn off creative enhancements to reject variations you dislike; Expand opens the advanced preview showing placements and Advantage+ creative enhancements.

#### Checks before publishing to avoid rendering problems
Check the image's aspect ratio and resolution, that its format is supported, that its colour mode is RGB, whether placement asset customisation is used, which Advantage+ creative enhancements are on (they can be turned off in Ads Manager), and whether you are opted into testing new optimisations `[M]`. Campaign score predicts how optimised the campaign is before publishing, and recommendations can be applied while drafting `[M]`. Opportunity score and recommendations are in Account overview when you are eligible `[M]`.

Sources: F153–F168, F212–F220, F239–F248, F263–F271, F286–F291, F297–F302, F229, F261–F262

### 2.13 Special ad category campaigns (new)
**Module section:** [03 — Campaign structure, section 2.13](03-campaign-structure.md) · **What changed:** new rule set (set-up steps; module 13 holds the policy)

A [**special ad category**](14-glossary.md#special-ad-category) is a label you declare when creating a campaign whose ads concern credit (financial products and services), employment, housing, or social issues, elections or politics `[M]`. The platform's rule: declare it at the campaign, not a dataset; religion is not a category; if the ad fits none, leave it unselected `[M]`.

#### Set-up rules
- Chosen in Meta Ads Manager while creating the campaign `[M]`.
- Financial products and services is required for advertisers based in the US or showing ads to US audiences; credit ads in the US, Canada or parts of Europe can need a category `[M]`.
- If qualifications apply and no category is chosen, the ad may be rejected `[M]`. The category does not change how long review takes `[M]`.
- Meta applies extra audience restrictions to avoid discrimination, but the choice does not limit you to people interested in these topics `[M]`.
- Special categories and pharmaceutical campaigns may not get all Advantage+ features `[M]`.
- An ad believed wrongly rejected can be reviewed by requesting a review in Business Support Home `[M]`. Meta says its examples are not comprehensive or legal advice `[M]`.

#### Social issues, elections or politics
Choose it in the Special ad category section during setup; if you do not and Meta decides the campaign is about these topics, the campaign is disapproved `[M]`. Ads can only target the country you are in `[M]`. You must be authorised; unauthorised advertisers are prompted to confirm identity, and if no ad account is linked or no disclaimer exists you are prompted to set them up `[M]`. Qualifying organisations, including non-governmental ones, can run social issue ads across markets if they completed authorisation and transparency requirements in at least one country `[M]`. Under the EU TTPA regulation, advertisers cannot create or edit such ads in the European Union `[M]`. Manually chosen placements can show a notice that some are unavailable `[M]`. Audience settings are in the Audience item of the left bar within the ad set `[M]`.

Common mistake: leaving the category unselected for a US financial ad, which can cause rejection.

Sources: F170–F190, F226, F284–F285, F304–F308

### 2.14 Meta Business Agent on ads (new)
**Module section:** [03 — Campaign structure, section 2.14](03-campaign-structure.md) · **What changed:** new feature

**Meta Business Agent on ads** is a feature that lets Meta's agent chat with people who respond to an ad `[M]`. It may not be available to every advertiser: check eligibility in Meta Business Suite `[M]`.

#### Conditions
It works only for campaigns that meet listed conditions `[M]`:
| Condition | Required |
|---|---|
| Conversion location (ad set level, Conversion section) | Website, website and app, website and calls, or website and in-store |
| Placements | Facebook Feed, Reels or Stories, or Instagram Feed, Reels or Stories |
| Destination (ad level) | Details include a default website URL; the agent may offer other URLs on your domain |

#### Turning it on
- Single image or video ad: Enhancements screen in Ad creative, toggle **Add Meta Business Agent**.
- Carousel ad: at least two cards, then the toggle in the Advantage+ creative enhancements step, opened with **Edit**.
- It is on when the toggle shows blue; turning it on means agreeing to the Meta Business Agent Terms.

#### Where chats are handled
Facebook chats in Messenger, Instagram chats in Instagram Direct, and chats in Inbox in Meta Business Suite `[M]`. The agent can also be added to your website or to Messenger, Instagram or WhatsApp `[M]`.

No help page read gives a price or a list of eligible regions for agent chats on ads.

Sources: F53–F54, F191–F200, F207–F211

## Practitioner evidence on these changes

#### Learning phase and structure
Practitioner data on the learning phase is mixed and does not clearly match Meta's advice.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Lebesgue (vendor), 2026-09-21 | Ad sets still in learning had a 10% lower cost to acquire a customer (CAC) than ad sets that exited | Aggregated across accounts; period, vertical and region not stated | Meta says learning is less stable and costlier; this reverses it |
| Same, large sample | Learning: CAC USD 45, CPC USD 1.90, conversion rate 5.7%, spend USD 65k, 2,204 conversions. Exited: CAC USD 51, CPC USD 1.82, 5%, USD 317k, 9,702 | As above | Not comparable with Meta's statement; the figures do not match each other: 65,000 ÷ 2,204 is about USD 29.5 `[I]` |
| Same, small sample | Learning: CAC USD 81, CPC USD 0.85, 1.4%, 235 conversions. Exited: CAC USD 100, CPC USD 1.10, 1.5%, 591 | Smaller sample | Same direction; 0.85 ÷ 0.014 is about USD 61 `[I]`, not 81 |
| Same | Restarts: targeting, placement, optimisation event, new ad, bid changes, budget over 20%, pause of 7 days or more; learning ends at 50 events in 7 days | Quotes Meta, not verified | Module 01 holds Meta's list |
| Same | Do not switch to a higher event to escape Learning Limited | Opinion; ecommerce | Agrees with the module example |
| Same | Daily budget = target CPA × 50–60 ÷ 7; example USD 15 a day × 7 = USD 105, which buys 50 conversions at about USD 2.10 | Opinion | Same arithmetic as Meta's weekly formula in the module `[I]` |
| Same | 3 to 5 ad sets with 1 ad each; broad audiences of at least 2 million perform better (restated Meta) | No sample | Agrees with the consolidation guidance |
Sources: F9–F15, F82, F331–F334

#### Advantage+ against manual setups
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Haus (measurement vendor) via MediaCat, 2025-07-30 | 640 tests over 18 months; at midpoint Advantage+ beat manual by 9% but lost its lead faster; by the end manual caught up and then outperformed it in the post-treatment window | Geographic hold-out, tests 18.6 days, then 8.8 days post-treatment; advertisers averaged USD 14m a year; region not given | Module section 3.3 has other Haus figures; Meta claims differ |
| Same | 58% of brands got higher incremental ROAS from their manual campaign; Advantage+ 12% lower DTC iROAS at 18% lower daily spend | DTC brands | The module quotes 58% of tests; here it is brands |
| Same | 70% of Advantage+ impact on new customers vs 65% manual; Meta drove 19% average lift; 77 of the 100 highest-lift experiments were Meta tests | Haus data | Not in Meta claims |
| Same | Manual usually wins evergreen periods; Advantage+ may suit short promotions or holidays | Opinion | Meta recommends all levers on |
| Wordstream (vendor), 2026-09-14 | Benchmark samples: 554 US campaigns (traffic) and 726 (leads), April 2024 to June 2025, described as search advertising campaigns | US | The source's own wording; the description is odd for Meta ads |
| An expert quoted there | Use Advantage+ sparingly or add quality control to limit bot form submissions | Leads | No Meta statement |
Sources: F90, F107–F109, F127–F129, F335–F340

#### Lead quality and creative (secondhand)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Shortgenius (blog), 2026-04-13 | Ask fit questions and prefer multiple choice in lead forms | B2B, services | Not in module |
| Same | Quoted secondhand: lookalike audiences gave cost per lead USD 3.10, 8% of leads active; AdEspresso: video gets 2x CTR; first-party data raises lead quality up to 10x | No sample | Unverified |
Sources: F16, F169, F341–F343

## Field hypotheses (untested)

#### Advantage+ and structure (video)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video, 2026 | Shopping campaign needs the sales objective and campaign budget; setting budget at ad set level lowers the score to about 93 | Create both and compare the score | Module has the levers; 93 not on a Meta page |
| Same | Retargeting frequency in Advantage+ was too low to warm audiences in 7 to 14 days; split budget 80% top of funnel, 20% retargeting | Run a separate retargeting campaign against it | The module and a video say the shopping type already combines prospecting and retargeting |
| Video, 2026 | Consolidate to 1 to 4 campaigns; Advantage+ placements help reach 50 events a week | Compare ad set events | Consistent with the module's consolidation guidance |
| Video, 2026 | Advantage+ audience is the default; best for scaling with conversion data; original targeting for new accounts, awareness, local, niche | Split test | Matches Meta; the best-fit claims are opinion |
| Account data in a video | Automatic creative adjustments turned themselves back on after being switched off | Check settings weekly | No Meta statement |
Sources: F49–F50, F83, F91–F92, F110, F113, F152, F344, F347–F348, F356, F359

#### AI-assistant answers
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Meta AI answer | A campaign objective cannot be changed after creation | Try it in the editing screen | Not on a help page read |
| Meta AI answer | Purchase segments for the Customer lifecycle strategy use a 180-day look-back; new customers means no purchase in 180 days; acquire-new may raise cost | Compare with module 05 | Module says this comes only from relayed sources |
| Meta AI answer | With Advantage+ destination Meta picks where people act | Observe destination reports | Relayed |
Sources: F48, F125, F326–F330

## What is still not known

- A page states that a campaign's settings, including its objective, can be changed after creation through the API by a POST to the campaign ID, with an example that sets objective=CONVERSIONS [M] ([source](https://developers.facebook.com/documentation/ads-commerce/marketing-api/get-started/manage-campaigns.md)).
- The two help pages about shared previews disagree on whether one variation is included.
- No help page read states what Meta Business Agent on ads costs or exactly who is eligible.
- Practitioner learning-phase figures lack period, vertical and region, and do not reconcile.
- The Wordstream benchmark samples are called search advertising campaigns, which does not match Meta placements; the source does not explain.

## Open questions from the module, now answered

Checked on 2026-12-05: open questions listed in [03-campaign-structure](03-campaign-structure.md) that a platform page read for this knowledge base does answer, fully or in part.

- **Open question:** The module said it was unclear what placement controls remain for Sales, Leads and App promotion. A platform article, as it then describes the steps (undated), states that under Show more settings you can untick devices and operating systems, platforms and placements to exclude, and placements not shown are not available for that objective or ad type [M] ([source](https://www.facebook.com/business/help/175741192481247)). Still not known: the removal date, rollout reach, the 5% allowance and the current exclusion list.
- **Open question:** The module said Meta's pages disagree on the goals for website plus instant forms. A platform page lists Maximise number of leads and Maximise number of qualified leads as lead goals, and states qualified leads needs the Conversions API for CRM integration and works with website and instant forms [M] ([source](https://www.facebook.com/business/help/782657799338685)). Still not known: which goals the creation flow actually offers for this combination.

## Check yourself

1. Which objective does a call ad need at campaign level, and which objectives allow a call add-on?
   **Answer:** At campaign level a call ad needs the Sales objective. A call add-on is limited to Traffic, Leads or Sales.
2. Why does Meta advise against pausing a low-delivery ad set in an Advantage+ campaign budget?
   **Answer:** A paused ad set is removed from the budget's consideration, so the budget cannot use it if conditions improve later. This can raise the cost per action of the active ad sets.
3. What do you need before you can promote an event, and which events can run the Get-tickets-button ad?
   **Answer:** A Facebook event must exist, created from the Page rather than a personal profile, and you need Page admin or advertiser permissions. Only in-person events with tickets and Admission information can run the Sales ad with a Get tickets button.
4. Which confidence level counts as a winning A/B test result, and which counts as reliable for a lift test?
   **Answer:** 65% or higher for a winning A/B test result, and 90% or higher for a statistically reliable lift test result.
5. When do the Main destination and Personalised destinations controls appear?
   **Answer:** Only for ads in a sales-objective campaign whose conversion location is Website.
6. What conversion locations must a campaign have for Meta Business Agent to be switched on in the ad's creative step?
   **Answer:** Website, website and app, website and calls, or website and in-store, with Facebook or Instagram Feed, Reels or Stories placements.

## Connects to

- [03 — Campaign structure](03-campaign-structure.md): the module this supplement updates
- [05 — Audiences](05-audiences-update.md): audience changes that go with the campaign set-up paths here
- [08 — Leads and messaging](08-leads-messaging-update.md): lead forms, messaging and calls in more depth
- [04 — Bidding and budget](04-bidding-budget-update.md): bidding and budget changes that go with section 2.5
