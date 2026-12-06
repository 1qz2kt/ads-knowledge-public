# 05 — Audiences: who the system may show your ad to, and what you give it to start from

Verified on: 2026-11-30 · Tags: see [README](README.md#evidence-tags)

**Where this sits:** This module covers the first stage of the chain in [01-system-model](01-system-model.md), eligibility: which people an ad set is allowed to reach, and which starting hints (customer lists, website visitors, lookalikes, interests) you hand to the prediction stages that come after it. It follows bidding and budget because audience choices decide how many auctions an ad set can enter, and so how fast it learns.
**Read first:** [00-foundations](00-foundations.md) (campaign, ad set, ad, objective), [01-system-model](01-system-model.md) (eligibility, the auction, overlap, saturation), [02-signals](02-signals.md) (Pixel, Conversions API, match quality: the data audiences are built from), [03-campaign-structure](03-campaign-structure.md) (Advantage+ campaigns and where audience settings sit).
**After this you can:**
- Say which settings in an ad set are hard limits and which are only hints, and predict who will and will not see the ads.
- Build, size and maintain each kind of custom audience, name its retention limit, and say what will make it small, stale or unusable.
- Explain what a lookalike audience is built from, what its percentage means, and what changed for lookalikes and detailed targeting in 2025–2026.
- Set up exclusions of existing customers, understand why "retargeting" still happens when you did not ask for it, and read the evidence on how much it is worth.
- Check which audience options a special ad category removes, and where placement controls fit.

## 1. The idea in plain words

Imagine a shop owner who stands at a busy crossroads and may hand a leaflet to anyone who passes. For years Meta asked the owner to describe, in advance, exactly which passers-by should get one: women aged 25 to 40 who like yoga and live in these towns. The owner was drawing a fence. Meta delivered only inside the fence.

Meta's current approach treats most of that description as a hint rather than a fence. The owner still draws a few fences that cannot be crossed: which countries, how young at the youngest, which people must never be shown the ad, which languages. Everything else (the interests, the customer list, the "people like my best customers") tells the system where to look first. If the system predicts that someone outside the hint is more likely to respond, it goes there. The owner is no longer choosing the audience so much as choosing the starting point and the boundaries.

This changes what a beginner should worry about. The old craft was picking the right interests. The current craft is smaller and more practical: set the real boundaries honestly, give the system good data to start from (a clean customer list, a Pixel that records visits), keep your existing customers out when you want new ones, and understand that a lot of spend will still land on people already close to your business, because they are the likeliest to act.

Audiences also take effort to keep healthy. A list of customers goes stale. A website audience is only as good as the tracking behind it. A lookalike is only as good as the people it is copied from. Some categories of advertising (housing, jobs, credit) are not allowed to use many of the tools at all.

The rest of this module takes each of those pieces in turn: what Meta says it does, what happened to it in 2025 and 2026, what practitioners have measured, and what nobody has published.

### Key terms used in this module

Each term is given in plain words first, then precisely.

**Targeting and audience.** [**Targeting**](14-glossary.md#targeting): in plain words, telling Meta who may see the ad. Precisely, the set of choices at ad set level (location, age, gender, languages, interests, custom audiences and so on) that decide which people are eligible for the ad set's ads `[M]`. An [**audience**](14-glossary.md#audience) is the group of people those choices describe or that you supply; precisely, a group of Accounts Centre accounts (Meta's unit for "people", see Reach in [01-system-model](01-system-model.md)) defined by your settings, your data, or Meta's modelling `[M]`.

**Controls and suggestions.** An [**audience control**](14-glossary.md#audience-control) is, in plain words, a fence; precisely, an audience setting the system will not cross when Advantage+ audience is on: locations, minimum age, custom audiences to exclude and languages (plus any account-level controls) `[M]`. An [**audience suggestion**](14-glossary.md#audience-suggestion) is a hint; precisely, an input (custom audiences to include, lookalikes, age range, gender, detailed targeting) that tells the system where to deliver first but does not stop it delivering elsewhere when it predicts better results `[M]`. [**Advantage+ audience**](14-glossary.md#advantage-audience) is the setting that gives the system this freedom; precisely, Meta's AI-driven audience setting in which the advertiser supplies controls and suggestions and Meta finds the audience, which Meta says can lower cost per result `[M]`.

**Broad and detailed targeting.** [**Broad targeting**](14-glossary.md#broad-targeting): in plain words, giving the system only the basic boundaries and letting it find people. Precisely, Meta's "broad" approach is basic restrictions such as demographics or location with the delivery system finding matching people, as opposed to the "specific" approach of audiences built from your own data `[M]`. [**Detailed targeting**](14-glossary.md#detailed-targeting): in plain words, choosing people by interests, behaviours and demographics Meta has inferred; precisely, the ad-set-level options (interests, behaviours, education, work, family status and similar segments) that describe people by attributes `[M]`. [**Advantage+ detailed targeting**](14-glossary.md#advantage-detailed-targeting) is the expansion that shows ads beyond the options you chose to additional people Meta believes are likely to get more or cheaper results, applying to detailed targeting only, not to location, age or gender `[M]`.

**Your own data.** A [**custom audience**](14-glossary.md#custom-audience) is, in plain words, a group made from people you already know about; precisely, an audience built from your own sources: a customer list, website activity (via the Pixel), app activity, offline activity, catalogue activity, or engagement on Meta (video, lead forms, Instagram, Page, events and so on) `[M]`. A [**customer list**](14-glossary.md#customer-list) is a custom audience built by uploading a file of contact details such as emails and phone numbers, which Meta hashes (turns into an irreversible code) before matching them to accounts `[M]`. A [**website custom audience**](14-glossary.md#website-custom-audience) is built from people recorded by your Pixel as visiting pages or doing events on your site. An [**engagement custom audience**](14-glossary.md#engagement-custom-audience) is built from what people did on Meta's apps with your content. The [**retention window**](14-glossary.md#retention-window) is how many days a person stays in an audience after the qualifying action, counted in rolling days `[M]`. [**Prefill**](14-glossary.md#prefill) is, for website audiences, whether the audience is filled at creation with matching activity from before it existed (default on, up to 180 days) `[M]`. The [**match score**](14-glossary.md#match-score) is a number out of ten shown for customer lists: matched rows ÷ uploaded rows at the last successful upload `[M]`.

**Lookalikes.** A [**lookalike audience**](14-glossary.md#lookalike-audience) is, in plain words, "more people like these people"; precisely, an audience Meta builds by finding people who resemble a source audience, with a percentage that sets how close (small) or how wide (large) the resemblance is `[M]`. The [**seed or source audience**](14-glossary.md#seed-audience) is the group it is copied from (the "origin" in the API). [**Advantage+ lookalike**](14-glossary.md#advantage-lookalike) is the setting under which the source guides delivery and the system may deliver outside the chosen percentage `[M]`.

**Excluding and retargeting.** An [**exclusion**](14-glossary.md#exclusion) is a group you tell Meta never to show the ad to. [**Prospecting**](14-glossary.md#prospecting) means advertising to people who have not yet bought from or engaged with you; [**retargeting**](14-glossary.md#retargeting) (also called remarketing) means advertising to people who already visited, engaged or bought. Meta's own wording for the website case: people who visited the site in the last 30 days and have not converted `[M]`. These are practitioner words for two ends of the audience; Meta's current setup instead uses [**audience segments**](14-glossary.md#audience-segments) (engaged, existing customers, new), which the advertiser defines from custom audiences `[M]`.

**Account-level and restricted tools.** [**Account controls**](14-glossary.md#account-controls) are minimum-age and location exclusions (and a few placement exclusions) set once in Advertising settings that apply to every campaign in the ad account `[M]`. A [**saved audience**](14-glossary.md#saved-audience) is a stored set of demographics, interests and behaviours for reuse `[M]`. A [**special ad category**](14-glossary.md#special-ad-category) is a declaration (housing, employment, financial products and services, social issues/elections/politics) that switches on restrictions on audience options `[M]`.

## 2. Mechanics

### 2.1 How the system finds people at all: eligibility versus prediction

**What it is.** In the chain in [01-system-model](01-system-model.md), the first stage is eligibility: before any auction, the system gathers every ad whose advertiser-chosen audience includes the person `[M]`. Audience settings act at this stage and nowhere else. Every later stage (retrieval of a shortlist, ranking with the estimated action rate, the auction) works on the ads that passed it. Meta describes two ways of setting the audience `[M]`: a *specific* approach, audiences built from your own customer data or from activity in your app or on your website (custom, lookalike and dynamic audiences with strict parameters); and a *broad* approach, basic restrictions such as demographics or location, with the delivery system finding people who match the goal.

**Why the system behaves this way.** Eligibility can only include or exclude a person; it cannot make that person more likely to respond. The likelihood is predicted later, from the person's behaviour on Meta's apps, behaviour shared through the Pixel, Conversions API and SDK, the ad's content and similar signals (see 2.3 in [01-system-model](01-system-model.md)) `[M]`. Reasoning step by step `[I]`: if the eligible group is small and hand-picked, the prediction stages can only choose among those people; if the eligible group is large, they choose among more people and can find likelier responders you did not think of. That is the logic Meta gives for Advantage+ audience: the system uses past conversions, Pixel data and interactions with earlier ads to find the audience instead of the advertiser defining it `[M]`. Meta does not publish how much the choice of audience changes cost for a typical account.

**Where you see it.** In the ad set's Audience section, and in the estimated audience size shown beside it. Meta warns that when Advantage+ products expand the audience, the estimate no longer shows the total number of accounts matching your criteria `[M]` (see 2.8). The Audiences page of Ads Manager opens with three blocks, Custom Audiences, Lookalike audiences and Saved audience, each with a create button `(UI, as seen in Ads Manager on 30 November 2026)`. The account used to observe this was restricted, so the creation dialogs themselves could not be opened.

**Decision it drives.** Deciding which of your settings must be real boundaries (the law, the product, the brand) and which may be only starting points.

**Common mistakes.** Treating an interest selection as a fence the system will respect; reading the estimated audience size as the number of people who can see the ad; spending effort on narrow targeting for an objective where the system already expands beyond it (2.6).

Sources: T05 official-dev#F25, F67/S28; official#F3, F24; ui#UI4-F1–F4; T01 chain in [01-system-model](01-system-model.md).

### 2.2 Advantage+ audience: controls and suggestions

**What it is.** Advantage+ audience lets Meta's AI find the audience for a campaign instead of the advertiser defining it `[M]`. The advertiser gives two kinds of input.

| | Audience controls (fences) | Audience suggestions (hints) |
|---|---|---|
| What they are | Hard limits the system will not cross | Starting points: the system delivers to matching people first, and to others when it predicts better results |
| Inputs | Locations; minimum age; custom audiences to exclude; languages; plus account-level controls set in Advertising settings | Custom audiences to include; lookalike audiences; age range; gender; detailed targeting |
| Source | `[M]` Help Centre, "About Advantage+ audience" and the Marketing API reference (page updated 26 June 2026) | `[M]` same |

Suggestions never override controls. Suggestions also do not always constrain: Meta's own example is that suggesting "Women" can still deliver to men `[M]`. Location expansion has one switch: with a Locations control, nothing is delivered beyond the chosen locations unless the advertiser ticks "Reach more people likely to respond to your ads" `[M]`. (Since Marketing API version 22.0, 21 January 2025, the API also has a location-expansion field that lets an ad set deliver beyond selected cities or regions to people who showed interest in them `[M]`. The setting, not the label, decides which rule applies; check it in the ad set.)

**Why the system behaves this way.** Meta's stated aim is lower cost per result by letting the system find the audience `[M]`. Meta reports 14.8% lower cost per result for Awareness, 9.7% for Traffic, Engagement and Leads, and 7.2% for Sales and App promotion with Advantage+ audience; no test conditions, dates or method were published, so treat the numbers as Meta's claim, not a measurement `[M]`. The mechanism, as far as Meta states it, is in 2.1: a larger eligible pool gives the prediction stages more to choose from. The fences exist because some limits are not about performance: where you may legally sell, the minimum age of your customers, people who must never see the ad.

**Where it applies.** Meta recommends A/B testing Advantage+ audience for almost all campaign types and does not recommend it for retargeting campaigns `[M]`. For Sales, Leads and App promotion, Meta recommends the Advantage+ campaign solution (see [03-campaign-structure](03-campaign-structure.md)); Advantage+ audience alone is the alternative when you want AI audience-finding but want to keep control of other steps `[M]`. It is not available for ads in the special ad categories of financial products and services, employment, housing, and social issues, elections or politics `[M]` (see 2.9). Advantage+ custom audience, a custom audience used as a suggestion that delivery can go beyond, is not available for social issues, elections, politics or pharmaceuticals `[M]`.

**Worked example: one ad set `[I]`.** All names and numbers below are invented to show the logic; Meta publishes no figure for how much goes to suggested people.

An online shop sells running shoes. In one ad set with Advantage+ audience on it sets:

- Controls: Location Germany; minimum age 25; exclude the custom audience "Buyers, last 180 days" (12,000 accounts); language German.
- Suggestions: custom audience "Website visitors, 30 days"; age 25–45; gender Women; detailed targeting "Running".

Seven people could be eligible for an auction:

| Person | Result | Why |
|---|---|---|
| A: woman, 31, Berlin, visited the shop last week, not a buyer | Reached first | Matches every suggestion and passes every control |
| B: man, 52, Munich, no running interest recorded | May be reached | Gender, age range and interest are suggestions; he passes the controls; delivered if the system predicts he is likely to buy |
| C: man, 70, Stuttgart | May be reached | With Advantage+ audience on, the maximum age is fixed at 65+, so there is no upper age fence; only the minimum age is a control |
| D: woman, 23, Hamburg | Never | Below the minimum age of 25, which is a control |
| E: woman, 34, Vienna | Never (location unticked) | Outside Germany; location is a control unless "Reach more people likely to respond to your ads" is ticked |
| F: woman, 40, Cologne, bought last month | Never | In the excluded audience; exclusions are controls |
| G: woman, 29, Düsseldorf, no prior contact | May be reached | Matches the age and gender suggestions; no custom-audience match, so lower priority than A |

What the example shows: a control removes people absolutely; a suggestion only changes the order in which the system looks. The sources give no rule for how much spend goes to people like A versus people like B; practitioners measure it (section 3).

**Switching a hint into a fence.** To make reaching a specific audience more important than performance, choose "Further limit your audience" or "Further limit the reach of your ads", which sets Age, Gender, Detailed targeting and Custom audience inclusions as audience controls; where needed, untick "Use as a suggestion" for that input `[M]`. The ad set then behaves under the original audience options, where the inputs act as constraints (subject to the expansions in 2.6). Whether the ad set still counts as Advantage+ after doing this is not stated on the Meta pages read (section 5). The control that returns an ad set to the original options was named "Switch to original audience options" in one 2025 social post `[S]` (section 4); its current label was not observed.

**API view.** `targeting_automation.advantage_audience` set to 1 opts in and 0 opts out `[M]`. From v23.0 (29 May 2025) new ad sets using the default or relaxed audience setup are opted in by default, with opt-out at creation; updating an existing ad set does not change it `[M]`. If the ad set's age, gender, custom-audience and detailed-targeting inputs are non-default and the flag is not explicit, the call returns an error `[M]`. From v26.0 (29 July 2026) an explicit flag is required for new or copied constrained ad sets (special-category ad sets); the entry's body was not read, so the exact rule is not known `[M]`. Three separate expansion flags exist, with different defaults `[M]`: custom-audience expansion (on by default for supported objectives; opt out with 0), lookalike expansion (on by default; opt out with 0) and detailed-targeting expansion (`targeting_optimization`; off by default, opt in with `expansion_all`, opt out with `none`). For a list of optimisation goals, Meta sets the detailed-targeting and lookalike flags to 1 itself: Value, App installs, App events, Conversations, Offsite clicks, Landing page views, Replies, Messaging purchase conversions, Research poll responses, In-app value, Subscribers, Clicks, Reminder set, Social impressions, Offer claims, Offsite conversions, Return on ad spend, Onsite conversions, App installs and offsite conversions, Incremental offsite conversions, Store visits; not in reservation (Reach and Frequency) flows `[M]`. Because the API has separate flags with different defaults, the Ads Manager default for each needs checking in the account (the Help page on defaults was not read). That Advantage+ audience became the Ads Manager default for new ad sets in the first quarter of 2026 is a single vendor report with no Meta confirmation `[P]`.

**Advantage+ app campaigns.** Targeting is limited to operating system, countries and language (at least one country; language optional). They offer no exclusion targeting, detailed audience expansion, device targeting, gender or relationship status, and no lookalike or custom audience selection at creation; custom audience exclusions are set in Advertising settings. Age is automatically 18+ (21 in some countries) on an older, undated page; minimum age can be changed in Advertising settings. A person who installed or opened the app in the last 90 days is not eligible. Advantage+ placements are used for all ad sets `[M]`. A second Help page says a custom audience created inside an Advantage+ app campaign can be used only as a suggestion; the two pages are not reconciled (section 5).

**Decision it drives.** For each input, ask "is this a fence or a hint?" Put the purchaser list and legal or brand exclusions in controls; put everything you only believe helps (interests, age bands, a customer list you want to start from) in suggestions. Test against your own alternative rather than assuming either wins (section 3 shows the public evidence is single-account or vendor-sourced).

**Common mistakes.** Setting "Women" as a suggestion and expecting no men; using Advantage+ audience for a retargeting campaign Meta says it is not meant for; assuming a custom audience you added as a suggestion will receive all the spend; copying an ad set in the API without an explicit `advantage_audience` flag after the default changed.

Sources: T05 official#F1–F14, F19–F27, F82, F83, F108–F109, F127–F130, F136, F153; official-dev#F34–F38/S10–S13; changelog#F3, F31, F32, F22, F71.

### 2.3 Audience controls: ad set and account level, age, location, language, device

**What it is.** Controls are set at two levels. Ad-set controls are in the ad set's Audience section (Locations, Minimum age, Custom audiences to exclude, Languages) `[M]`. Account controls are set once in Advertising settings: a minimum age and excluded locations that apply to all campaigns in the ad account, including new campaigns, which inherit them `[M]`. They are meant to stop AI settings such as Advantage+ audience and Advantage+ placements from showing ads in ways that do not suit the business; they cannot be changed during campaign creation; changes can take up to 48 hours to reach existing campaigns; Advertising settings access is needed; they do not apply to ads about social issues, elections or politics, financial products and services, employment or housing `[M]`. Account controls can also hold audience exclusions (for brand protection, a selection of detailed-targeting options) and, after the removal of detailed-targeting exclusions (2.6), an employer exclusion at account level (v22.0, 21 January 2025) `[M]`. Account-level placement exclusions are covered in 2.10.

**Age.** The general minimum age for targeting is 13, and higher in some jurisdictions (Australia 16 is Meta's example); advertisers of age-restricted goods set a minimum age before submitting `[M]`. The maximum definable age is 65+, which means "65 and over" `[M]`. Under Advantage+ audience, `age_min` can be set only between 18 and 25 and the maximum is fixed at 65+; ages inside the suggested range are hints `[M]`. Age and gender settings are suggestions by default in Ads Manager; minimum age is a control that limits delivery, except for WhatsApp people of unknown age `[M]`. From v23.0 (29 May 2025) age and gender suggestions can be set through the API, and ads may then reach people outside the setting when that is likely to improve performance `[M]`. Audiences of under-18s are limited to location, age and gender; detailed targeting, custom, lookalike and saved audiences cannot be used for those ages `[M]`. WhatsApp Status placement includes people of unknown age automatically; to exclude them deselect "Unknown age on WhatsApp", which may substantially reduce WhatsApp delivery; ads shown to people of unknown age must suit all ages, and age-restricted goods are not shown to them `[M]`. A minimum age set for age-restricted goods removes the unknown-age option at campaign creation `[M]`. The two figures are not in conflict: 13 is the general limit, and the 18–25 range for the minimum-age control applies only when Advantage+ audience is on. The 18+ (21 in some countries) default for Advantage+ app campaigns comes from an older, undated page and needs checking against a current one.

**Gender.** In the special ad categories specific genders cannot be selected and Meta recommends leaving the gender parameter unset (see 2.9) `[M]`.

**Creative audience pairing (19 October 2026, all API versions).** Age and gender can be set on the creative instead of the ad set; the advertiser opts in per ad set with `creative_audience_pairing` set to 1 inside `targeting_automation`, and sets persona fields (the age and gender settings stored on the ad or on an individual image or video; a media asset's own persona overrides the ad's). Persona age must be 18 or older with a maximum up to 65; at most two genders; it cannot be combined with Advantage+ audience or with age and gender suggestions, and a single gender is not allowed while pairing is on `[M]`. Age and gender suggestions set through `individual_setting` are available only for the Sales and App installs objectives and were rolling out to select advertisers `[M]`.

**Location.** Location targets people who live in, recently spent time in or often visit the selected places (the API can restrict to "home" or "recent"; the default is both) `[M]`. Choices are countries, regions, cities, postal codes and US regions such as Comscore Markets and congressional districts. Location signals are imperfect, so some impressions can come from outside the selected places, and a third-party report such as Google Analytics may show different locations `[M]`. For excluded locations: a person whose current and home locations are both excluded will not see the ad; if only one is excluded they still can `[M]`. Nielsen DMA (designated market area) was replaced by Comscore Markets (a US media-market area) for ads targeting and for reporting breakdowns from 22 June 2026 `[M]`. Limits in the API: 250 cities, 200 regions, 200 custom locations, 210 geo markets per targeting spec; up to 50,000 postal codes per ad (previously 2,500); custom radius 0.63–50 miles (1–80 km) `[M]`. A targeting spec must include at least one country unless it uses custom audiences `[M]`. Special-category campaigns have limited or no location options (2.9) `[M]`.

**Language.** A hard limit that Advantage+ audience does not expand; the API accepts up to 90 per ad (50 recommended) `[M]`. How Meta applies language when a person's app language and ad language differ is not described in the pages read.

**Device and operating system.** From v27.0 (4 November 2026; for all versions about 90 days later, date to be confirmed), "reach more people across other mobile devices" is on by default for eligible new ad sets (Sales campaigns whose conversion location is not Mobile App and whose targeting includes a device or operating system); set `device` to 0 to keep delivery to the chosen devices; existing ad sets are unchanged and special ad categories are excluded `[M]`.

**Why this works as it does.** Meta states that controls exist so an advertiser can keep real-world limits that must hold even when automation widens the audience; where a setting is listed as a suggestion, Meta states that delivery can go outside it `[M]`. The one place where the two differ for the same attribute is age and gender: with Advantage+ audience they are hints; with the original audience options (after "Further limit your audience") they are fences `[M]`.

**Where you see it.** Ad set → Audience section for ad-set controls; Advertising settings (account level) for account controls; the Account Controls API accepts `audience_controls` and `placement_controls`, and error 2641 means an ad includes or excludes locations the account controls restrict `[M]`.

**Decision it drives.** Put a rule that must never be broken (minimum age for your product, countries you cannot ship to, brand exclusions) at account level so no campaign, copy or AI setting can drop it. Put campaign-specific limits at ad set level.

**Common mistakes.** Setting a minimum age only on the ad set and then creating a new campaign that does not have it; expecting account controls to apply to special-category ads (they do not); reading a third-party location report as proof that location targeting failed.

Sources: T05 official#F7, F11, F13, F14, F16, F21, F33, F35, F39, F40, F76–F80, F108–F113, F126, F132–F135, F168–F171; official-dev#F43–F45, F48–F49/S18–S19; changelog#F20, F22, F31, F65, F74, F78.

### 2.4 Custom audiences: every type, retention windows, rules, customer lists

**What it is.** A custom audience is a group built from your own sources. Meta's Help Centre lists these types `[M]`: website, app activity, catalogue, customer list, offline activity, and an exclusion-only customer list (usable only to exclude); plus engagement types built from what people did on Meta: video, lead form, Instant Experience, shopping (browsed or bought from a Facebook or Instagram Shop), Instagram account, events (responded to Facebook Events), Facebook Page, and on-Facebook listings (Marketplace). The developer pages group them as customer file, engagement, mobile app, website (Pixel), offline, dynamic and lookalike `[M]`. Any custom audience can be the source of a lookalike (2.5) `[M]`. Account limits: up to 500 custom audiences per ad account, of which up to 500 may be engagement audiences, and up to 200 through Custom Audiences from Your Mobile App `[M]`.

**Why the system behaves this way.** A custom audience is a list of people the system can recognise (by hashed contact details, a Pixel record, an app event or an on-Meta action). It acts in two ways, depending on how you use it: as an include (a suggestion under Advantage+ audience, or a fence under the original options) or as an exclusion (always a fence) `[M]`. Because a person is in the audience only while the qualifying action is recent enough, retention windows decide how fresh and how large it is.

**Retention windows and sizes, by type.** All windows are rolling: with 30 days, someone who engaged 29 days ago is still in, and anyone who engages inside the window is added `[M]`. Where Meta's Help Centre and developer pages give different maxima, both appear, and the live creation dialog is the reference (the dialogs could not be observed; section 5). Meta's Help Centre and developer reference give different maximum retention periods for several audience types, and the retention selector in Ads Manager could not be observed, so check the limit offered on screen.

| Type | Qualifying action | Retention (Help Centre) | Developer-page figure, if different | Other rules |
|---|---|---|---|---|
| Website (Pixel) | Visited pages or did events on your site | 1–180 days | — | Up to 10 rules per audience (inclusions and exclusions together), up to 100 filters per rule; prefill default on, up to 180 days |
| App activity | Logged app events (SDK, App Events API or measurement partner) | 1–180 days | — | A person stays N days after their last matching event; 15 standard events in Meta's developer table (an older Help Centre page says 14), plus custom events |
| Customer list | Appeared in your uploaded file | No retention clock; marked Outdated if not updated for over 30 days | — | At least 1,000 customers and at least one main identifier (2.4 below) |
| Video | Watched your video on Meta | Set in days; no maximum stated on the Meta page read | — | Options: at least 3 seconds, at least 10 seconds, or at least 50% (updated October 2026); up to 200 videos per audience |
| Lead form | Opened or submitted a lead form on your ads | — | 90 days | Developer events: opened, dropped off, submitted |
| Instant Experience | Engaged with an Instant Experience | In days | 730 days | Up to five page sections |
| Instagram account | Engaged with your professional account | Up to 365 days | 730 days (business profile) | Professional accounts only; exclusion rules override inclusion rules |
| Facebook Page | Engaged with your Page | Up to 365 days | 730 days; Page-likes audiences have none | Up to five criteria, Any or All |
| Events | Responded to or acted on a Facebook Event | Up to 365 days | — | Needs a Page and an event; up to 24 hours to build |
| Shopping | Browsed or bought in a Shop | Up to 180 days | 365 days | Basket and checkout events need in-app checkout |
| Catalogue | Interacted with a product set | In days | — | Needs a catalogue and Pixel or SDK |
| Offline | Conversion events uploaded to an offline event set | — | — | Built from offline event sources (see [02-signals](02-signals.md)) |

`[M]` throughout. Two further points: Meta's pages give 365 days for the Help Centre and 730 for the developer reference for Instagram and Page engagement, and 180 versus 365 for Shopping; the pages are not reconciled. The audience-level maximum is 180 days; the rule syntax in the developer reference accepts up to 365 days at rule level, which is not reconciled with that.

**Website audiences in detail.** Rules combine filters on URL, domain, path, event, device type and custom data, with operators such as "contains" and a regular-expression match, and aggregations (count, sum, average, minimum, maximum, time spent) `[M]`. Examples from the developer page: visitors whose referrer contains a word in the last 30 days; purchasers whose purchases sum to over USD 1,000 in 90 days `[M]`. Prefill: by default the audience includes activity from before it was created (up to 180 days back); if prefill is off, only activity from creation onward counts `[M]`. Editing aggregation or retention does not flush people already in the audience; they stay until they expire `[M]`. Website audience size: Pixel fires are not unique visitors; the size counts unique visitors who use Meta technologies, and accounts that opted out of online behavioural advertising are excluded `[M]`. Estimated size can read "Unavailable" or "Populating" even when the status is Ready, for privacy reasons `[M]`. If an audience is too small, Meta suggests waiting until it holds several hundred people, using fewer conditions or "Anyone who visits your website", or lengthening the retention window; Meta gives no minimum size for delivery `[M]`. Website audiences require accepting the Custom Audiences terms of service in Ads Manager `[M]`.

*Worked example, retention and prefill `[I]`.* A shop creates a website audience on 1 December: "Visited the shop, 30 days", prefill on. A person who visited on 10 November (21 days earlier) is in the audience at creation, because prefill counts activity before creation inside the window; she drops out on 10 December unless she visits again, and a visit on 5 December keeps her until 4 January. With prefill off, she would not be in the audience on 1 December at all and would enter only on her next visit.

**Customer lists in detail.**

*Building one.* Steps in Ads Manager `[M]`: (1) Audiences → Create audience → Custom audience → Customer list; (2) Prepare list, then Add list, choosing Inclusions or exclusions, or Only exclusions; (3) upload a CSV or TXT file or paste CSV; (4) optionally add a customer value column and a label; (5) accept the terms; (6) map the identifiers; (7) Import and create. You need to own the ad account connected to a business portfolio, or hold admin or advertiser permission; new or recently linked accounts may wait a few weeks `[M]`. The terms of service for custom audiences must be accepted once per user per business before creating or editing customer file audiences `[M]`.

*Identifiers.* Main identifiers (at least one required) `[M]`: email (up to three columns), phone (up to three; country code required), mobile advertiser ID (the Android advertising ID or Apple's IDFA), Facebook app user ID, Facebook Page user ID (a person who interacted with the Page, not a personal profile). Additional identifiers that raise matching: first name, last name, city, state, country (a two-letter ISO 3166 country code, always its own column), postcode, date of birth, year of birth, gender, age; each in its own column, no single full-name column `[M]`.

*Hashing.* Identifiers are hashed (converted by a one-way function into a code) before matching, so Meta does not see the readable values; extra data that is not a contact identifier is not hashed; hashed information, matched or not, is deleted promptly after the match `[M]`.

*Match score.* Add "Match score" via Columns on the Audiences tab. It is out of ten: matched rows ÷ uploaded rows at the last successful upload, shown in steps of 0.5, with limited retention; adding emails, phone numbers and device IDs can raise it `[M]`. The mapping step shows a tick where an identifier is mapped and an exclamation mark where one is skipped or needs correction; fixing errors before upload gives a better match `[M]`. *Worked example `[I]`.* A file of 5,000 rows, of which 3,600 match accounts, matches 3,600 ÷ 5,000 = 72%, or about 7 out of 10 (the page does not state how the score is rounded to half-points). Adding phone numbers to the 1,400 unmatched rows is the step Meta's advice points to.

*Status and freshness.* Status runs Populating, then Ready; it becomes Outdated when not updated for over 30 days, which may affect delivery, though ads keep running; the fix is "Update list" `[M]`. Edits (Audiences tab → Edit): Replace, Add or Remove customers; uploading a new file replaces the whole list; changes flow to linked ad sets and lookalikes without resetting learning, in a few hours; changes usually take up to 24 hours `[M]`. Customer file audiences not used in any active ad set for two years are flagged for deletion on a rolling basis; use in an active ad set keeps them `[M]`.

*Exclusion-only lists.* A list saved as "Only exclusions" cannot be changed to another type later, cannot seed a lookalike, and is greyed out under Include; Meta recommends it for opt-out suppression `[M]`.

*Value column.* A header named `value` with numbers only (no currency symbols) is used to build a value-based lookalike (2.5) `[M]`.

*Audience labels.* From 30 April 2026 customer file, website and app custom audiences can carry optional labels (for example high-value customers, at-risk, qualified leads) that help you find audiences; they are not targeting `[M]`.

*Privacy and legal.* A customer list cannot be named for, include or be based on prohibited information, including government ID numbers, health, financial and consumer-report data, opt-outs, and information about children under 13 `[M]`. For Limited Data Use in California, uploads on or after 1 June 2023 need the flag, set per audience `[M]`; see [13-policy-privacy](13-policy-privacy.md). Custom and lookalike audiences that suggest a health condition (Meta's examples: arthritis, diabetes) or financial status (credit score, high income) have been flagged from 2 September 2025 and cannot be used in new campaigns; from Marketing API v24.0 (8 October 2025, applying from 6 January 2026) flagged customer file audiences cannot be updated and flagged seeds cannot create lookalikes `[M]`.

**Where you see it.** Ads Manager → Audiences (Custom audiences block); the Audiences table with Columns for match score, status and size; the ad set's Audience section (include and exclude fields) `(UI as described by Meta's Help Centre; the creation dialogs were disabled on the account observed on 30 November 2026)`.

**Decision it drives.** Which source to turn into an audience (freshest, highest-quality first), how long a window fits your sales cycle, and whether it will be an inclusion (a suggestion or a fence depending on the setting) or an exclusion.

**Common mistakes.** Uploading a list with no country column or without country codes in phone numbers; letting a list go over 30 days without update; treating Pixel fires as people; expecting an engagement audience older than its retention window to remain; naming a list "diabetes patients" and having it flagged.

**Not confirmed on any Meta page read.** Reports that purchase-based audiences can now run to 730 days from 18 May 2026, and what "Acquire new customers" excludes in Ads Manager, are in section 3 and 4 with their tiers. Meta's developer guide does list 730 days among the look-back options for the existing-customer auto-exclusion (see [03-campaign-structure](03-campaign-structure.md); T03 official S50).

Sources: T05 official#F42–F66, F90–F105, F138–F161, F175; official-dev#F1–F11, F14–F22, F27–F32/S1–S7; changelog#F14, F15, F43, F47, F60; ui#UI4-F1–F5; T03 official#S50.

### 2.5 Lookalike audiences

**What it is.** A lookalike audience is built from the demographics, interests and behaviours of a source audience: Meta finds people who resemble it `[M]`. A smaller percentage means people closer to the source; a larger one means a broader group `[M]`. Source quality matters: Meta says to use your best customers rather than everyone `[M]`.

**Why the system behaves this way.** Meta states the principle (the more the source reflects the people you want, the better the match) but publishes no formula for similarity; for value-based lookalikes Meta says the source is weighted by value and gives no formula `[M]`. In plain terms `[I]`: the system learns what the source people have in common, scores everyone in the location on how closely they resemble that, and keeps the top slice you ask for. A slice built from poor sources copies poor features.

**Requirements and settings `[M]`.**

| Item | Rule |
|---|---|
| Source size | At least 100 people; 1,000 to 5,000 recommended. Website and app custom audiences can be sources; saved audiences cannot |
| Source types | An existing custom audience; the conversions of a campaign or ad set (at least 100 unique conversions, 200 or more recommended, up to 180 days of past data); Page fans |
| Per source | Up to 500 lookalikes; several lookalikes may be used in one ad set; people in the source are excluded |
| Ratio | 0.01 to 0.20 in steps of 0.01 (1% to 20%). "Similarity" is the top 1% most similar; "Greater reach" is the top 5% |
| Lookalike sets | Non-overlapping bands (for example 0–1%, 1–3%, 3–6%) so you can bid differently by closeness; no need to exclude other bands |
| International seeds | `allow_international_seeds` (default false): if a country has fewer than 100 source members, true finds the minimum in another country |
| Build time | Populates in 1 to 6 hours; ad sets can use it meanwhile; members refresh about every 3 days. Status: Populating (up to three days), Audience not created (source too small), Ready |
| Creation path | Audiences → Create audience → Lookalike audience |

*Worked example, ratio `[I]`.* Suppose 20,000,000 accounts are in the location. A 1% lookalike holds the 200,000 most similar to the source; a 5% lookalike holds 1,000,000 (the 200,000 plus the next 800,000). In the band structure 0–1%, 1–3%, 3–6%, the bands hold 200,000, 400,000 and 600,000. The 20,000,000 is invented; Meta's pages state the percentage logic but not a population.

*Value-based lookalikes.* Build a customer list that includes a customer-value column, then create the lookalike from it. In the API: a custom audience with `is_value_based` set to 1, uploaded with the schema email plus lookalike value (a non-negative number); once the source has at least 100 people, create a lookalike (`custom_ratio`, `ratio`); the ad account must accept the value-based lookalike terms of service `[M]`.

**What changed.**

- *Location (4 November 2026).* From Marketing API v27.0, `country` and `location_spec` are no longer accepted when creating a lookalike, and v27.0 rejects them immediately; lookalikes deliver to the locations selected in the ad set; existing lookalikes keep delivering and reads still return their country; other versions follow about 90 days after v27.0, date to be confirmed `[M]`. In Ads Manager, creating a lookalike no longer asks for a location, and the estimated size appears only once the lookalike is used in an ad set `[M]`.
- *Field checks and flagged seeds (v24.0, 8 October 2025, applying from 6 January 2026).* `lookalike_spec` must match valid field types; a flagged seed (see 2.4) cannot be used to create a lookalike `[M]`.
- *Advantage+ lookalike.* The source custom audience guides delivery; the system may deliver outside the chosen percentage when it finds better performance and may expand to similar people. It is switched on automatically for new, duplicated and draft campaigns and ad sets that use lookalikes built from mobile, website or customer list audiences `[M]`.
- *Special categories.* Lookalikes are limited or unavailable for ads about financial products and services, employment and housing (2.9) `[M]`.
- *Phase-out.* Statements that lookalikes are being phased out in 2026, or forced into suggestions for some goals, come from practitioners and a vendor, with no Meta page confirming them (sections 3 and 4).

**Where you see it.** Audiences → Create audience → Lookalike audience; the lookalike block describes basing one on Page likers, conversion pixels or any custom audience `(UI, 30 November 2026)`; in the ad set's Audience section as an include (suggestion or control).

**Decision it drives.** Which source (best customers by value, not all visitors), how many percent, and whether to use it at all in an Advantage+ audience ad set where it can only be a hint.

**Common mistakes.** Seeding with all site visitors; seeding with fewer than 100 people (the lookalike is not created); assuming a 1% lookalike restricts delivery to 1% when Advantage+ lookalike is on; building the lookalike on a flagged audience.

Sources: T05 official#F62, F66–F75, F86, F87, F89, F90, F121, F148, F162–F167; official-dev#F12–F13/S3; changelog#F43, F44, F79.

### 2.6 Detailed targeting: expansion, removals and consolidation

**What it is.** Detailed targeting selects people by interests, behaviours and demographics (education, work, family status, life events, income, industries and so on) `[M]`. In the API this is `flexible_spec`: an array of arrays. Items inside one inner array are OR-ed; the inner arrays are AND-ed; everything outside it (age, gender, location) is AND-ed with the result `[M]`. Limits: top-level 25, secondary 1,000 `[M]`; interests have no stated limit (100 recommended), colleges, workplaces and majors 200 each `[M]`.

*Worked example, how the logic combines `[I]`.* `flexible_spec = [ [Running, Marathon], [Yoga] ]` with age 25–45 and location Germany means: (interested in Running OR Marathon) AND (interested in Yoga), AND aged 25–45, AND in Germany. Adding "Marathon" to the first array widens the group; adding a second array narrows it.

**Why the system behaves this way.** Meta's pages describe Advantage+ detailed targeting as showing ads to additional people Meta believes are likely to get more or cheaper results, for detailed targeting only (not location, age or gender) `[M]`. It is off by default in the API for supported objectives (opt in with `expansion_all`), but Meta sets the detailed-targeting and lookalike expansion flags to 1 itself for a list of conversion-type and other optimisation goals (2.2), and from 22 April 2024 the API no longer accepts `targeting_optimization` for campaigns optimised for link clicks or landing page views, nor for the optimisations that were forced into Advantage detailed targeting (conversions, value, app installs, app events, conversations); for impressions, video views, reach, engagement, ad recall lift and lead campaigns the setting must be null or 0 `[M]` (announced 23 January 2024, v19.0). Advantage+ detailed targeting is not available for social issues, elections or politics `[M]`. Creators describe detailed targeting as "signals rather than boxes" `[S]`; that is their view, not a Meta statement.

**Dated changes `[M]`.**

| Date | Change |
|---|---|
| 21 January 2025 (v22.0; all versions from 21 April 2025) | Detailed-targeting exclusions removed. Adding an exclusion not among the account-level control exclusions returns an error; duplicating an ad set removes them; delivery estimates allow only employer exclusions; custom audiences can no longer be put in the exclusions field and must go in `excluded_custom_audiences`; an employer exclusion can be set at account level. Existing ad sets keep their exclusions until edited |
| 29 May 2025 (v23.0) | Age and gender usable as suggestions; new API ad sets default to Advantage+ audience |
| 2 September 2025 | Health- and financial-status audiences flagged (2.4) |
| 8 October 2025 (v24.0; applying from 6 January 2026) | Many detailed-targeting options consolidated into groups; new or updated campaigns using affected options return an error. Campaigns created before 8 October 2025 keep running but stop being delivered from 15 January 2026 unless updated with the suggested combined options; duplicates made from 8 October use the combined options |

Meta's stated reason for removing exclusions is an advertiser test where median cost per conversion was 22.6% lower without detailed-targeting exclusions; Meta's pages say it was a single advertiser's test, while one AI-assistant answer says 15 A/B tests; no method or conditions are published `[M]`. The earlier Ads Manager rollout dates (31 March 2025 for ad sets, 10 June 2025 for boosted posts), a July 2024 report, a 17 August 2025 in-product notice and a start date of 23 June 2025 for consolidation come from practitioners or an AI answer, and no Meta page read confirms them (sections 3 and 4).

**Deprecated options.** Targeting Search labels each option NORMAL, NON-DELIVERABLE, DEPRECATING (existing ad sets keep delivering but cannot be duplicated, and updates are rejected unless the term is removed), NON-DELIVERABLE-IN-EXCLUSION or UNKNOWN; an ad set whose terms are no longer valid is paused (`delivery_paused`); `deprecatedtargetingadsets` lists them `[M]`. Detailed Targeting Search, Suggestions, Browse and Validation tools exist in the API; without a `limit_type` they filter out results of fewer than 2,000 people `[M]`.

**Replacement for exclusions.** Exclude people with custom audiences (the `excluded_custom_audiences` field, or the exclusion field in the ad set) and use account controls for brand protection and employers `[M]`. Under Advantage+ audience, custom audience exclusions remain hard limits `[M]`.

**Where you see it.** Ad set → Audience → Detailed targeting (interests, behaviours, demographics); a warning banner and "See affected ad sets" are described by an AI answer and were not observed (section 5); in the API, `targetingsentencelines` returns human-readable lines of an ad's effective targeting `[M]`.

**Decision it drives.** Whether interests are worth setting at all (when delivery is optimised for conversions the system expands them anyway), and how to keep your own customers out without detailed-targeting exclusions (customer-list exclusions).

**Common mistakes.** Rebuilding an old interest-exclusion stack through a long list of narrow interests; leaving an ad set created before 8 October 2025 with consolidated options and finding it stopped delivering on 15 January 2026; assuming Advantage+ detailed targeting broadens age or location.

Sources: T05 official#F25, F26, F39, F122–F126; official-dev#F33–F41, F46–F48/S9–S19; changelog#F3, F20, F21, F31, F32, F51.

### 2.7 Excluding existing customers, prospecting and retargeting

**What it is.** *Prospecting* aims at people who have not yet engaged or bought; *retargeting* aims at people who have. Meta's own description of website retargeting is people who visited the site in the last 30 days and have not converted, and Meta may add on-platform events `[M]`. An *exclusion* removes a group from delivery. Meta does not recommend Advantage+ audience for retargeting campaigns `[M]`.

**Why the system behaves this way.** The auction rewards the ad with the highest total value, and the estimated action rate is a large part of it (see [01-system-model](01-system-model.md)). People who already know a business are, on average, likelier to take its action `[I]`. So unless they are fenced out, a share of the spend in a "cold" ad set can reach them, even when the advertiser built no retargeting audience (the measured shares are in section 3). Those people also tend to convert, which makes the ad set's reported results look better without showing whether the ads caused the purchases (the question [10-measurement](10-measurement.md) deals with) `[I]`.

**The tools, from firmest to softest `[M]`.**

1. *Account-level audience exclusion.* An audience that must never see ads, set in Advertising settings, applies to all campaigns `[M]`.
2. *Custom audience exclusion in the ad set.* A hard limit, also under Advantage+ audience `[M]`. In the API, custom audiences go in `excluded_custom_audiences`.
3. *Exclusion-only customer list.* A list saved so it can never be used for inclusion or lookalikes (2.4), recommended by Meta for opt-out suppression `[M]`.
4. *Audience segments.* Advertisers define "engaged audience" and "existing customers" from their own custom audiences in Advertising settings → Audience segments; everyone else counts as new `[M]`. In Ads Manager wording, engaged means aware of the business or interacted with it without purchasing, and existing customers means people who have purchased `(UI)`. The segments are used for reporting breakdowns and for the "reach new customers" options of Sales ad sets (see [03-campaign-structure](03-campaign-structure.md), which also covers the retired existing-customer budget cap and its replacement: two ad sets, one aimed at the existing-customer audience with its own limits and one that excludes it).
5. *Catalogue recommendations.* For catalogue ads Meta recommends: retargeting (include people who viewed or added to basket, exclude purchasers), prospecting (broad audience, exclude purchasers), cross-selling (include purchasers of a different product set), upselling (viewed or added, not purchased, from a different product set) `[M]`. For broad ads showing product media, exclude a catalogue custom audience of people who bought in the last 10 days, avoid excluding all website visitors (keeping some helps relevance), limit behavioural and interest criteria, and optimise for standard events `[M]`. Meta's retargeting example is people who viewed products in the last 3 to 5 days without buying `[M]`. Detail in [07-catalog-commerce](07-catalog-commerce.md).

Which people an automatic option excludes under "Acquire new customers" (a Sales ad set choice seen in a shared screenshot dated April 2026 `[P]`) is not documented on a Meta page read; the competing accounts are in section 3 and section 4, and in section 5.

*Worked example: how complete is an exclusion? `[I]`* A shop uploads its purchaser list of 12,000 rows as an exclusion; the match score is 7.2 (72%). Roughly 12,000 × 0.72 = 8,640 of the buyers are matched to accounts and excluded; about 3,360 buyers were not matched, so the exclusion cannot see them, and they can still receive the prospecting ad. A buyer who purchased yesterday is excluded only after the next upload and the up-to-24-hour update. Raising the match score (2.4) raises how many buyers the exclusion catches.

**Where you see it.** Ad set → Audience → Exclude; Advertising settings → Audience controls and Audience segments; Audiences → customer list → "Only exclusions" `(UI as described by Meta's Help Centre)`; the Audience Segments breakdown in reporting (see [10-measurement](10-measurement.md)).

**Decision it drives.** Whether a campaign is meant to find new people (exclude buyers, and probably recent engagers) or to win back known people (include them, and leave Advantage+ audience off), and how often the lists are refreshed.

**Common mistakes.** Placing the purchaser list in suggestions rather than controls (a suggestion does not stop delivery); letting the file go stale; forgetting that duplicating an ad set removes detailed-targeting exclusions (Meta, 2.6) and checking, after a copy, that custom audience exclusions are intact (the vendor advice in section 3); excluding all website visitors from a catalogue prospecting ad set.

Sources: T05 official#F5, F11, F14, F120, F124, F141, F174, F176, F177; official-dev#F74/S31; T03 structure (audience segments, retired budget cap); T07 catalog (exclusion windows).

### 2.8 Audience size, saturation, frequency and overlap

**What it is.** The *estimated audience size* is Ads Manager's estimate of how many accounts match your criteria; it is not reliable once expansion is on (below). The *Reach Estimate* and *delivery estimate* are API calls that return a reach range and an outcomes curve; the bid estimate depends on account history, and Ads Manager shows only Daily Reach and the Results Curve in this area; with `expansion_all` the Reach Estimate may differ from Ads Manager `[M]`.

**Why the system behaves this way.** Meta says that when Advantage+ products expand the audience, the estimate does not show the total of accounts meeting the criteria `[M]`. Plainly `[I]`: if the system may deliver beyond your suggestions, the number of people who could see the ad is bigger than the number who match what you typed, and no pre-delivery number can state how much bigger.

**Size rules for each audience type `[M]`.** Customer list: 1,000 customers with one main identifier. Lookalike source: at least 100, 1,000–5,000 recommended. Website audience: wait until several hundred people. Video audience: size reflects ad reach when the video was uploaded during ad creation, but can reflect post views when a post video was reused (Meta's example: 1,000 shown against 200,000 campaign views). Overlap data is useful only for audiences of at least 10,000 accounts. Lookalike size appears only once used in an ad set. Estimated size excludes WhatsApp people of unknown age.

**Overlap, saturation, frequency.** How overlap works and why it costs delivery rather than a bidding war is in 2.10 of [01-system-model](01-system-model.md); audience saturation, frequency and first-time impression ratio are in 2.11 of the same module. The audience-specific parts: the overlap tool is in the Audiences tab: tick up to five audiences, then Actions → Show audience overlap; the first one selected is the "Selected audience", and the table shows how many accounts are in both and "% overlap of selected audience" `[M]`; the percentage changes with which audience is selected (a point 01 illustrates with a worked example). When ad sets from one advertiser would enter the same auction, only one of them competes, so they do not bid against each other. Meta's auction-overlap article says it enters the ad set with the best performance history and prevents the others from competing; another Meta page says only the ad with the highest total value competes. The consequence is the same: the others get fewer chances, deliver less and learn more slowly `[M]`. Meta publishes no numeric threshold for overlap, saturation or frequency; the figures in circulation are vendor and creator rules of thumb (section 3).

**Where you see it.** The Audience section's gauge; Audiences → select → Show audience overlap; Columns on the Audiences tab (match score, size, status) `(UI as described by Meta's Help Centre)`.

**Decision it drives.** Whether an audience is large enough to be worth building (several hundred for a website audience, 10,000 for the overlap tool to say anything) and whether to merge ad sets that draw on largely the same people.

**Common mistakes.** Judging whether an Advantage+ ad set is "too broad" from the audience gauge; reading overlap percentages without noting which audience was selected first.

Sources: T05 official#F24, F63–F65, F97, F112, F114–F117, F163, F164; official-dev#F23–F24/S5–S8, F37/S12; see [01-system-model](01-system-model.md) 2.10–2.11.

### 2.9 Special ad category limits

**What it is.** A special ad category is a declaration made on the campaign that switches on audience restrictions. Categories `[M]`: financial products and services (added 7 October 2024; it replaced "Credit", which was deprecated on 14 January 2025; required from 21 January 2025 for US-based advertisers or US audiences), employment, housing, and social issues, elections or politics. Every campaign creation in the API must send `special_ad_categories` (an empty array or NONE when none apply), and when any category is set the country must also be set `[M]`. Housing, employment and financial products restrict targeting; the scope per Meta's Help Centre is advertisers in, or targeting, the US and its territories, Canada and certain European countries `[M]`. Meta's pages give slightly different scopes (US only on one developer page; a "US, Canada or Europe" phrasing on another), so check the current special ad categories page before relying on one.

**What is removed or limited `[M]`.** Options describing or appearing to relate to protected classes are unavailable. Specifically: age is generally fixed at 18 through 65+ (an exception for credit opportunity ads in Europe); specific genders cannot be selected and Meta recommends leaving gender unset; postcode and tight location options are limited or unavailable; detailed-targeting options, audience exclusion, Advantage+ lookalike and lookalikes are limited or unavailable; Advantage+ audience is not available; saved audiences are updated to comply; declaring the category is needed to get compliant audiences. The `tune_for_category` setting changes an ad set's audience settings to comply immediately: it keeps custom audience inclusion, exclusion and expansion and removes saved and lookalike audiences, sets location radius to the required minimum and gender to all genders (the page layout is ambiguous; check before relying on it). Advantage+ detailed targeting is unavailable for social issues, elections or politics, and Advantage+ custom audience for those and pharmaceuticals. Account controls do not apply to special-category ads (2.3). From 6 October 2025, social issues, elections or politics ads are no longer allowed to run in the EU and its associated territories (the EU political advertising regulation) `[M]`.

**Customer lists in special categories.** A notice dated 13 December 2024 said restricted customer-list audiences could not be used in housing, employment and financial ad sets from v22.0 and March 2025, with advertisers certifying through a field on the ad set. The v22.0 changelog then says the rollout "will not proceed" while repeating the March 2025 wording, and v23.0 (29 May 2025) says the certification field should no longer be added and the rollout will not proceed `[M]`. Meta's later changelog entries say the rollout will not proceed; Meta's pages show both statements. Custom audiences carry an `is_eligible_for_sac_campaigns` field (added 6 January 2025) for checking whether an audience can be used `[M]`. Do not try to avoid restrictions by opening new accounts or moving assets: Meta treats circumvention as a violation (see [13-policy-privacy](13-policy-privacy.md)) `[M]`.

**Why this works as it does, where you see it, decision.** Meta states that options describing or appearing to relate to protected classes are unavailable; the purpose (preventing discrimination in housing, jobs and credit advertising) is our reading `[I]`. The category is declared when the campaign is created; the audience section then shows only the compliant options. The decision it drives is to declare honestly: ads can be rejected if the category is not chosen. Full policy detail, data-source restrictions for sensitive categories, Limited Data Use and the "restricted data source" events are in [13-policy-privacy](13-policy-privacy.md).

**Common mistakes.** Using an old campaign with `CREDIT`; copying an Advantage+ ad set into a special-category campaign; assuming lookalikes remain available.

Sources: T05 official#F18, F26, F29–F38, F77, F83, F89, F134, F167, F172, F173; official-dev#F30/S6; changelog#F11, F14–F16, F24, F35; T12 policy (special categories).

### 2.10 Placement and brand-safety controls

**What it is.** Placements are the surfaces ads can appear on (Facebook Feed, Instagram Reels and so on). The full treatment, including Advantage+ placements, belongs to [03-campaign-structure](03-campaign-structure.md); this section covers only how placement fields restrict *where* an audience is reached `[M]`.

*What the API offers.* Fields in targeting: device platforms; publisher platforms (Facebook, Instagram, Threads, Messenger, Audience Network); positions per platform (for example Facebook feed, Reels, story, in-stream video; Instagram stream, story, explore, Reels; Audience Network classic and rewarded video; Messenger story and sponsored messages; WhatsApp status and marketing messages). If a field is unspecified, all positions are allowed. Within one field options are OR-ed; across fields they are AND-ed; combinations that target nobody return an error (for example Instagram on desktop only); some positions need others (Facebook story needs Facebook feed or Instagram story; WhatsApp status needs Instagram story; Audience Network cannot be chosen alone) `[M]`. The `effective_` prefix reads the placements actually delivered `[M]`.

*Current state in Ads Manager.* For Sales, Leads and App promotion, the manual placement option has been removed from ad sets (a gradual rollout, with no date on Meta's page); Awareness, Traffic and Engagement keep it `[M]`. From Marketing API v24.0 (8 October 2025), Sales and Leads campaigns may spend up to 5% of budget on placements the advertiser excluded when the system expects better results (the developer page words it as up to 5% of spend on each excluded placement) `[M]`. Account controls can exclude only five placements: Audience Network classic, rewarded video and in-stream video, Facebook Marketplace and Facebook right-hand column `[M]`.

*Brand safety.* Content filter levels for in-content ads (Facebook in-stream and Reels) and Audience Network are Expanded, Moderate and Limited; the account and campaign can each set a level, and the effective level on an ad set is the most conservative of them. Publisher exclusions: excluded categories (Audience Network and in-stream video: dating, gambling, debated social issues, mature audiences, tragedy and conflict), publisher block lists (by app store URL or domain) and content block lists. Third-party-partner tools: content delivery reports (about impressions at content level, 15-day lookback), publisher delivery reports, Feed Verification (adjacent content, hourly, with about nine hours average latency), partner-publisher lists (unified from 2 September 2025 for in-stream video and Reels overlay), and a Passback API where partners submit content risk labels. Access needs the Marketing API access tier (Standard renamed Limited Access; Advanced renamed Full Access, whose threshold was reduced from 1,500 to 500) and specific permissions; Full Access requires Business Verification `[M]`.

*Not observed.* The placement and brand-safety screens of Ads Manager were not read; only developer pages were (section 5). The creator claim that value rules can lower bids on weak placements such as Audience Network is in section 4.

**Decision it drives.** Whether a brand-safety need justifies lost reach; the 5% soft opt-out means exclusions are no longer absolute for Sales and Leads.

**Common mistakes.** Expecting a placement exclusion in Sales or Leads to be absolute; selecting Audience Network alone.

Sources: T05 official-dev#F52–F74b/S21–S31; official#F17, F81, F130; changelog#F49; T03 structure (manual placements).

### 2.11 Timeline of audience changes, 2024–2026 (all `[M]` unless marked)

| Date | Change | Where explained |
|---|---|---|
| 23 Jan 2024 (from 22 Apr 2024) | Forced detailed-targeting expansion for conversion-type optimisations; `targeting_optimization` restrictions | 2.6 |
| 7 Oct 2024 | Financial products and services special category added | 2.9 |
| 14 Jan 2025 | `CREDIT` category deprecated | 2.9 |
| 21 Jan 2025 (v22.0; all versions 21 Apr 2025) | Detailed-targeting exclusions removed; location expansion; account-level employer exclusion | 2.3, 2.6 |
| 29 May 2025 (v23.0) | Age and gender suggestions; Advantage+ audience default for new API ad sets; special-category certification cancelled | 2.2, 2.9 |
| 19 Aug 2025 | Comscore Market codes in location targeting | 2.3 |
| 2 Sep 2025 | Health- and financial-status audiences flagged; partner-publisher lists unified | 2.4, 2.10 |
| 6 Oct 2025 | Social issues, elections and politics ads end in the EU | 2.9 |
| 8 Oct 2025 (v24.0; applying 6 Jan 2026) | Detailed-targeting consolidation; flagged seeds blocked; `lookalike_spec` type checks; 5% placement soft opt-out | 2.4–2.6, 2.10 |
| 6 and 15 Jan 2026 | Consolidation takes effect; pre-8 October ad sets with old options stop delivering | 2.6 |
| 30 Apr 2026 | Audience labels on customer file, website and app audiences | 2.4 |
| 22 Jun 2026 | Comscore Markets replace Nielsen DMA (designated market area) | 2.3 |
| 29 Jul 2026 (v26.0) | Explicit `advantage_audience` flag required for constrained ad sets | 2.2 |
| Oct 2026 | Video engagement audience options updated | 2.4 |
| 19 Oct 2026 | Creative audience pairing | 2.3 |
| 4 Nov 2026 (v27.0) | Lookalikes lose their own country; device-reach default on for eligible Sales ad sets | 2.3, 2.5 |

Sources: changelog#F3, F11, F14–F16, F20–F22, F31, F32, F35, F38, F43, F44, F49, F51, F60, F65, F71, F74, F78, F79; official#F37, F52, F94.

## 3. Practitioner evidence

How to read this section: every audience comparison found is a single-account test, a vendor data set or an opinion. No independent, controlled comparison of Advantage+ audience, lookalikes, broad targeting and retargeting was found for 2025–2026, and none of the sources can be combined with another. "Vendor" marks a source that sells a measurement, tracking or advertising service.

### 3.1 Advantage+ audience against other audience setups

The evidence amounts to: in the one detailed public test, Advantage+ audience without suggestions beat detailed targeting and lookalikes on platform-counted results; a large vendor data set of incrementality tests finds Advantage+ campaigns slightly worse on incremental return than manual ones; the two measure different things.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Loomer, 2024 | Three arms: Advantage+ audience with no suggestions, original audience with Advantage detailed targeting (six interests), lookalikes with Advantage lookalike (three sources). Advantage+ had the lowest CPM (USD 0.89 below detailed targeting, USD 0.68 below lookalikes) and 9 more registrations than detailed targeting and 36 more than lookalikes in Ads Manager (14 and 43 more confirmed in the advertiser's customer relationship management (CRM) system). Meta gave detailed targeting a 36% chance of winning a rerun and lookalikes under 5%, so the gap may not be significant. The lookalike arm was worst despite the second-lowest CPM | One advertiser; Sales objective optimised for Complete Registration; 30 days; USD 25 a day per ad set, about USD 2,250 in total; US, Canada, Australia; Advantage+ placements; author says results are not universal | Agrees that suggestions add little (2.2); shows CPM alone does not predict results |
| Loomer, 2024 | Second three-arm test (subscriber offer): Advantage+ audience had 5% more conversions than Advantage detailed targeting and 25% more than Advantage lookalike; Meta gave Advantage+ a 61% chance of winning a rerun and lookalike under 5%; it had the fewest remarketing conversions of the three | One advertiser | Same direction as above |
| Loomer, date not given | Third three-arm test: detailed targeting and lookalikes were auto-expanded because they optimised for conversions (expansion cannot be turned off); reach, impressions and frequency nearly equal; CPM lowest for Advantage+ audience; most registrations, also by CRM quality, for Advantage+ audience | One advertiser; Complete Registration, 1-day click | Agrees with the forced expansion in 2.2 and 2.6 |
| Haus, undated (vendor; 640 incrementality tests) | On average 58% of brands had higher incremental ROAS (iROAS: extra return caused by the ads; see [10-measurement](10-measurement.md)) on manual campaigns; Advantage+ had 12% lower direct-to-consumer iROAS at 18% lower daily spend; Advantage+ was 9% ahead at the midpoint but 12% behind at the end; post-treatment lift +17% against +32% for manual; platform ROAS overstated Advantage+ by about 12 points. 42% of brands saw Advantage+ outperform on iROAS; a 50/50 budget split gave 18% lower efficiency than the better setup. Average test 18.6 days plus an 8.8-day post window | Vendor sells incrementality testing; compares campaign types, not only audience settings | Adds a different measure from platform conversions; does not isolate the audience setting |
| Hunch via Linear Design, undated (vendor guide, secondhand) | 150 Meta A/B tests: 9.7% lower median cost per result with Advantage+ audience; a Loomer analysis cited with 13% lower cost per catalog sale and 7% lower cost per conversion | Conditions not checked; secondhand | The 9.7% matches the figure Meta gives for Traffic, Engagement and Leads (2.2); not independent |
| Seer, 30 July 2025 | Broad targeting and hyper-narrow segments such as retargeting had the lowest incremental performance; refined mid-funnel audiences the clearest lift; no figures; in six accounts Meta reported 87% incremental against Google Analytics 67% | Agency; six accounts, USD 1.05M | Adds; small sample; not an audience-setting test |
| Alex Neiman, undated | One creative in three ad sets (no audience, Advantage+ with no seed, Advantage+ with a detailed-interest seed) converged on near-identical CPA within 72 hours | One operator; no figures | Agrees that inputs change little |

Sources: T05 practitioner#F1–F5, F7, F16–F19, F25–F26, F50, F61, F68, F83–F85, F100.

### 3.2 Do suggestions change delivery, and how much goes to people already close to the business?

Across setups, a substantial share of spend goes to remarketing-type people (engaged and existing-customer segments) even when no retargeting was requested.

| Who and when | What they found or do | Conditions | How it relates |
|---|---|---|---|
| Loomer, 2024 | Remarketing took about 9–10% of delivery in the three arms of one test; in an earlier side-by-side test, 25–35% of budget regardless of targeting; an A/B split may understate remarketing | One account | Adds: the share varies with setup |
| Loomer, 2024 (Advantage Custom Audience with segments set) | 26% of spend to engaged audience and existing customers; 74% to people outside the audience settings | One account, Sales, one test | Adds: most spend went beyond the suggestion |
| Loomer | With original audiences and only location and exclusions ("go broad"), 25% of spend still reached website visitors and the email list | One account | Agrees with 2.7: people close to the business are favoured |
| Loomer | Advantage+ audience with suggestions matching his segments gave 32% of spend to that group; without suggestions 35%; prospecting CPM about USD 5 lower without suggestions; share of impressions to his segments 23.7% without, 29% with; he calls the difference small | One account | Agrees that suggestions change delivery less than expected |
| Loomer, early flight of a second test | Spend USD 272.37: engaged audience USD 84.46, existing customers USD 12.07, new audience USD 175.84; (84.46 + 12.07) ÷ 272.37 = 35.4% remarketing; remarketing CPM about twice the new-audience CPM | One account; registration optimisation; segments set in account settings | Illustrates the same pattern |
| Loomer, an eight-week campaign | Remarketing share 19.6%, 19.9%, 21.6% and 27.5% in weeks 1–4 while performance fell; the source text describes the share as declining, so the figures and the wording conflict | One account | Unresolved |
| Loomer, Pubcast, 1 July 2026 | What is called creative fatigue is often Meta moving delivery from remarketing to prospecting when likely converters run out; fatigue is likely only with a limited audience or few assets | Opinion | Adds a hypothesis; see [06-creative](06-creative.md) |
| Haus | Retargeting share of spend about 15% for both Advantage+ and manual; 70% against 65% of impact on new customers | Vendor | Different definition of "retargeting" from Loomer's segments |
| Linear Design (vendor guide citing others) | Only minimum age survives as an age control; with Advantage+ on, a website-visitor suggestion is prioritised and true remarketing is not possible; detailed-targeting inputs are always suggestions for 11 common goals and lookalike inputs for 9 | Secondhand | Partly agrees with 2.2 (controls); the goal counts are not on a Meta page read |

The scopes and definitions of "remarketing share" differ across these rows, so the percentages cannot be compared.

Sources: T05 practitioner#F6, F18, F39, F47–F49, F65, F66, F69, F70, F74, F78, F80, F81.

### 3.3 Lookalikes against broad targeting

No 2025–2026 controlled lookalike-versus-broad test was found; all lookalike arms are 2024 single-advertiser tests (3.1). Practitioner views split.

| Who and when | What they found or do | Conditions | How it relates |
|---|---|---|---|
| jetfuel.agency, late 2024 onward (agency) | Removed lookalikes from most prospecting; open audiences (broad with Advantage+ and no interest restrictions) outperformed lookalike equivalents consistently; below 20–30 purchases a month, test broad with a 1% lookalike; Advantage+ shopping needs at least 50 weekly purchase events | No figures | Opinion; the 50-a-week figure matches Meta's learning rule (01) |
| Loomer, 6 Oct 2025 | Lookalikes now force suggestions for Advantage+ campaigns with Sales, Leads or App promotion; nine performance goals expand beyond lookalikes; goals still limited to lookalikes: interactions, daily unique reach, impressions, page likes, reach, estimated ad recall lift; not seen in Meta documentation; doubts lookalikes are still needed | Observation plus opinion | Meta's pages say lookalike expansion is on by default (2.2) but not this specific list |
| AuditSocials, 12 May 2026 (AI-drafted compliance vendor) | Meta is phasing out static lookalikes through 2026; Advantage+ shopping and app accept lookalikes only as suggestions; lookalike sits under "Advanced"; author says it is not a Meta statement; suggests a 4–6 week parallel test | Vendor thresholds, no data | Unconfirmed |
| Post, undated | A vendor-linked advertiser reports USD 230,000+ in one month on seeded lookalikes and proposes a test against broad; lookalikes scaled and competed with broad | Vendor bias | Disagrees with the preceding rows |

Sources: T05 practitioner#F55–F59, F96, F97; social#F9–F11.

### 3.4 Detailed targeting changes: what practitioners observed

| Who and when | What they found or do | Conditions | How it relates |
|---|---|---|---|
| Loomer, 2025 | Exclusions left ad sets on 31 March 2025 and boosted posts on 10 June 2025 (staged) | Observation | Meta's pages give 21 January and 21 April 2025 for the API; these Ads Manager dates are not on a Meta page read |
| Social Media Today via a practitioner, 2024 | Exclusions removed from new campaigns in July 2024; existing campaigns stop 31 January 2025 | Secondhand | Not confirmed; conflicts with the Meta dates |
| Practitioner, 17 August 2025 and 15 January 2026 | An Ads Manager notice announced further removal or consolidation (reasons given: options not widely used, too granular, topics people may see as sensitive); delivery of affected ad sets stopped on 15 January 2026 | Observation | The stop date agrees with Meta's 15 January 2026; the reasons are not on a Meta page read |
| Loomer, 25 Feb 2026 | Meta dropped "before searching more widely" from the suggestion description; new text says Meta reaches people beyond any custom audience, age, gender and detailed targeting setting when likely to improve performance; the "Audience Suggestions" button was removed; he thinks Meta may remove suggestions entirely | Observation; not confirmed by Meta | Meta's Help page keeps the older wording; shows which text is current is unresolved |
| Wicked Reports (vendor) | After the removal, use custom audience exclusions (website visitors, full CRM list) in audience controls and track the share of new visits from prospecting alongside new-customer acquisition cost | Recommendation, no test | Agrees with Meta's replacement route (2.6) |
| Loomer, 2024 | In one test, under conversion optimisation the audience expands whatever detailed targeting is chosen, so he doubts the impact of interest selections | One test | Agrees with 2.6 |

Sources: T05 practitioner#F7, F27–F32, F34–F36, F65, F75–F77.

### 3.5 Retargeting, existing customers and incrementality

The evidence amounts to: practitioners agree platform-reported return on retargeting is inflated, but no public result isolates retargeting in a controlled holdout. The designs proposed are in the table.

| Who and when | What they found or do | Conditions | How it relates |
|---|---|---|---|
| Rockerbox, 5 May–16 June 2025 (vendor) | Geo holdout, 10 DMAs paused for six weeks: incremental CPA USD 130 (10.4% lift, 99% confidence); incremental ROAS 0.51; new-customer incremental CPA USD 190 | Whole-Meta test, not retargeting only; total impact not measured (retail sales about 8 times ecommerce) | Adds; does not isolate retargeting |
| Crealytics (vendor, "Retailer X") | Geo test covering 16% of US sessions; 84% of acquisition activity paused for a month; prospecting then produced sessions +6% and revenue +5% against control; true incremental ROAS stated as over 28 times the Google Analytics 4 figure (ROAS definition not given) | One retailer | Adds |
| Top Growth Marketing (vendor) | Withhold a random 20% of the retargeting audience for three weeks, or run a Conversion Lift study on retargeting alone; holdouts of 10–20% for audience holdouts, 15–25% of national orders for geo tests; break-even incremental share = 1 ÷ (reported ROAS × gross margin); benchmarks cold ROAS 1.5–3x, retargeting often above 5x (the vendor's own) | Design, not a result | Adds a method (below) |
| Top Growth Marketing, anecdote | A home-goods brand at 1.9x blended return reached 2.7x in 90 days after cutting a 6x retargeting campaign | One brand | Adds; single case |
| Jordan Glickman (vendor), 2026 | Platform ROAS for mid-funnel retargeting is often the most inflated; recommends holdouts | No figure in the part read | Agrees with the mechanism in 2.7 |
| Haus | Mid-funnel campaigns (add to cart, product views) averaged 14% lower DTC iROAS than lower-funnel but 9% higher post-treatment lift; purchase optimisation tends to work for brands above 5,000 purchase events a week | Vendor; campaign-level, not audience-level | Adds |
| Common Thread Collective and Linear Design (vendors) | Build the suppression list from CRM (customers, purchasers in the last 180 days, opt-outs); keep employees on a separate list; refresh monthly; audit after duplication, which drops exclusions; place the purchaser list in controls, not suggestions | Recommendations, no test | Agrees with 2.7 |
| Loomer, October 2026 | Meta added an automatic exclusion "Customers from your conversion data (730 days)" under "Acquire new customers" that cannot be switched off under that option, with lookbacks of 730, 180, 90, 60 or 30 days; he suggests "Get conversions from all audiences" plus manual exclusions as a workaround, and says offline sales need a customer list too | Observation; not confirmed on a Meta page read | Unresolved: other sources say the option does not exclude automatically (section 4) |
| Loomer, 2026 | The option resembles the retired existing-customer budget cap; only as accurate as the segment definitions | Opinion | Links to [03-campaign-structure](03-campaign-structure.md) |
| jetfuel.agency | Runs about 70% new and 30% existing; says Meta research supports an existing-customer spend limit of at least 10% (attributed secondhand to Meta) | Not verified | Not on a Meta page read |

*Worked example, the break-even incremental share `[I]` on the vendor's formula.* If reported ROAS is 4.0 and gross margin is 40%, break-even share = 1 ÷ (4.0 × 0.40) = 62.5%. Each USD 1 of ad spend then produces USD 4 of attributed revenue and USD 1.60 of attributed gross profit; the spend only pays for itself if at least 62.5% of those attributed purchases would not have happened without the ads (0.625 × 1.60 = 1.00). A retargeting campaign whose true incremental share is lower than the break-even loses money while reporting a high ROAS.

Sources: T05 practitioner#F10–F12, F18, F22, F23, F26, F37, F38, F51, F52, F62, F71–F73, F79, F86, F87, F91, F92, F94, F98, F101.

### 3.6 Customer lists, matching and saturation

| Who and when | What they found or do | Conditions | How it relates |
|---|---|---|---|
| Journify (vendor) | Event Match Quality out of 10: below 7 leaves match potential unused, below 5 suggests a structural problem; rule of thumb: match rate above 80% solid, below 60% a meaningful share cannot be tied to a user, below 40% largely incomplete; most implementations send 2–3 identifiers, the strongest 6 or more; adding first name, surname, city and country moved one implementation from the 60s to the 80s; email matters most, phone second | Vendor scale; scale itself needs checking | Related to the match score in 2.4 (a different score) and to [02-signals](02-signals.md) |
| An agency, 10 Aug 2026 | Exclusion-only customer lists launched: locked to suppression, applied on Facebook, Instagram and Audience Network, with a confirmation step; compatible with Advantage+ shopping and Advantage+ audience; says Meta's documentation notes such audiences can exclude people a business is legally obliged not to target | Not confirmed by Meta | Agrees with Meta's exclusion-only description (2.4) |
| TrackBee, 6 July 2026 (vendor) | Saturation shows as three signals moving the wrong way together over one to two weeks: 7-day frequency up, CPM up, click-through rate down. If only one ad drops it is creative fatigue; if all ads to one audience soften while the same ads hold elsewhere it is saturation. For prospecting most advertisers keep 7-day frequency under about 2–3; browser pixels commonly miss an estimated 30–60% of sales | Rules of thumb, no test; the check path cites the retired Inspect tool | Meta gives no threshold (01); the Inspect tool is retired |
| Loomer, Pubcast, July 2026 | Fatigue is likely only with a limited audience or few creative assets; with broad delivery, detailed and lookalike inputs are almost always suggestions | Opinion | Agrees with 2.2 |

Sources: T05 practitioner#F37, F38, F40–F46, F88–F90.

### 3.7 Settings reported by practitioners that no Meta page read confirms

| Who and when | Claim | Status |
|---|---|---|
| Practitioner reports, 5–18 May 2026 | Maximum purchase-audience retention raised from 180 to 730 days on 18 May 2026, with existing purchase audiences migrated unless opted out beforehand | Not on any Meta page read; one search snippet says an account's 180-day audience did not change |
| A vendor, Q1 2026 | Advantage+ audience became the default for new Ads Manager ad sets | Not confirmed; the dated Meta default is the API's, 29 May 2025 |
| A shared screenshot, April 2026 | Screens "Reach new and existing customers" (default) and "Acquire new customers"; and "Reach engaged or non-engaged audiences" | From a shared screenshot, not seen in an account |

Sources: T05 practitioner#F8, F9, F51, F52, F71, F72, F99.

## 4. Field hypotheses (untested)

Everything here is a hypothesis to test in your own account, not advice. Where a claim repeats something in section 2, the last column says whether Meta's pages agree.

### 4.1 Social posts `[S]`

| Who and when | Claim | How to test it | Relation to Meta's statements |
|---|---|---|---|
| Post, 2024 (author's own test) | Advantage+ audience got traction within days, but after 6–7 weeks CPM, CPC and cost per sale rose, click-through fell and frequency rose; unrestricted targeting took 3–7 days to gain traction | Run one Advantage+ ad set for 8 weeks and log weekly CPM, CTR, frequency and the share of new versus engaged people in the audience-segment breakdown | Meta gives no trajectory; the mechanism is untested |
| Same author | Cause: Advantage+ audiences target warmer middle- and bottom-funnel people, run out of new people and push frequency up; many engagements, few sales | Watch whether the new-customer share of results falls over the weeks; compare cost per purchase, not engagement | Consistent with the mechanism in 2.7 `[I]`; not Meta's wording |
| Relayed post (Loomer), no dates | Four setups (Advantage+ with no suggestions; with suggestions; custom audience plus Advantage custom audience; country only) gave nearly the same ad performance | Four ad sets, equal budget, 14 days, one creative | Consistent with section 3.2 |
| Post, January 2024 | An "Advantage detailed targeting" setting expands the interests you specify (skincare extends to cosmetics); copied ad sets may have it on with no visible check | Compare the API `targeting_optimization` value of an original and its copy | Meta's pages say expansion is off by default in the API for supported objectives but forced on for some goals (2.2) |
| Post, 2025 | "Narrow reach further" lets you set age and gender per ad set but turns the optimisation half off and the ad set stops being Advantage+ | Apply it to a copy and read the campaign label | Meta describes the setting but not the label (section 5) |
| Post, 2025 | The control that returns an ad set to the original options is named "Switch to original audience options" | Look for it in an ad set | Not on a Meta page read |
| Post, 2025 | After the May 2025 Advantage+ sales update, exclusions sit under "show other controls" in the audience section | Open the audience section of a new Sales ad set | Not on a Meta page read |
| Post, no source | Meta has a built-in 25% remarketing share in the Advantage+ setup | Read the audience-segment breakdown of a cold ad set | No Meta page; measured shares in section 3.2 range from 9% to 35% |
| Posts, 2026 | The "Develop new customers" lifecycle option does not automatically exclude existing customers and custom audiences must be chosen by hand; a second post claims the opposite: it excludes recent buyers dynamically from sales data, Pixel and Conversions API, while uploaded lists are static; the first author says "Get conversions from all audiences" is usually cheaper unless the product is subscription or high repurchase | Run both settings on equal budgets and compare the existing-customer share of results | Unresolved; no Meta page read on this option |
| Post (author link), 27 May 2026 | A customer lifecycle feature was released that aims to reach new audiences instead of concentrating on existing customers; value rules gained audience labels in beta (new, engaged, existing, other) in May 2026 | Look for the option and the label in a value-rule set | Not on a Meta page read |
| Post | Warm retargeting cost 2.6 times cold prospecting and converted worse | Compare cost per purchase with a holdout | Disagrees with vendors who report retargeting ROAS above 5x (3.5); both single sources |
| Post (agency) | Existing customers should be reported and optimised separately from new customers; their inclusion makes Advantage+ shopping look more efficient without proving incremental value | Compare results with and without the segment | Agrees with the reporting caution in 2.7 |
| Posts | Seed lookalikes with 200–500 high-value conversions; avoid seeds under 100; start at 1%; run two or three seeds; refresh seeds every 2–4 weeks; Meta can build lookalikes from Advantage+ shopping conversions | Compare a 1% lookalike from each seed against broad | Meta: minimum 100, 1,000–5,000 recommended; campaign conversions are an allowed source (2.5) |
| Posts | Lookalikes and interest stacks win only for niche products where they shrink the search space (about 270 million to 10 million people); broad works where buyer density is high | Run niche product tests of broad against a stack | Opinion; no Meta statement |
| Post, 2024, one Japanese account | Interest targeting with a target cost had about twice the CPA of broad with no target cost; the target cost pushed CPM up sharply | Same product, interest versus broad, with and without a cost goal | Single account |
| Post (agency) | The audience panel mixes controls that hold (location, minimum age, language, exclusions) and suggestions Meta may override (age, gender, detailed targeting); the two look the same | Test a suggestion and a control in two ad sets | Agrees with 2.2 |
| Posts relaying Loomer | Detection of health or financial terms in audiences may rely on file names or headers, and bypass attempts risk permanent bans | Not testable without risk | Meta confirms the restriction, not the detection method; circumvention is a violation (2.9) |
| Shopify Community post, 2023 | Product-specific retargeting uses "People who visited specific web pages" filtered by product URL, or a custom conversion, with purchasers of that product excluded; a new custom conversion shows "inactive" until it has data | Build the audience and check size after 24 hours | Consistent with 2.4 |

Sources: T05 social#F1–F49 (selected: F3–F6, F9–F15, F19, F24–F26, F28–F37, F40–F49).

### 4.2 Creator videos `[S]`

These are YouTube creators in 2025–2026 (ages given by YouTube as relative times). The videos were read through a NotebookLM summary, so each claim carries the extra uncertainty of a summary. Results the creator says came from client accounts are unverified.

| Who and when | Claim | How to test it | Relation to Meta's statements |
|---|---|---|---|
| Creators | Unchecking "use as a suggestion" enforces hard age boundaries; setting a custom age range turns the suggestion box on by default; choosing one gender auto-selects suggestion mode, which allows cross-gender delivery | Set an age range with and without the box ticked and compare the age and gender breakdown after 7 days | Agrees with Meta (2.2, 2.3) |
| Creators | Unchecking "reach more people" forces strict geographic boundaries; another creator says Advantage+ audience expands to the full reach of the selected country | Check the location breakdown of delivery with the box ticked and unticked | The first agrees with Meta (2.2); the second conflicts with Meta's rule that location is a control |
| Creators | Cold campaigns spend roughly 40% on engaged and existing audiences; cost per purchase from them is much lower; Meta retargets warm audiences automatically inside cold ad sets | Read the audience-segment breakdown | Within the 9–35% range of section 3.2; account data unverified |
| Creators | Separate warm campaigns cause auction overlap and fragment conversion data; hybrid ad sets allow dynamic reallocation | Merge two ad sets and compare results | Meta says overlap costs delivery and recommends consolidation (01); no bidding war |
| Creator test (USD 2,500) | Advantage+ audience with a value rule against broad: 71 qualified leads against 72; spend USD 1,285 against USD 1,280; about one third of budget on engaged audiences in both; 159 total leads for broad against 147 | Replicate with equal budgets | Single test; consistent with 3.1 |
| Creators | Detailed targeting is a signal rather than a box; interest suggestions expand to broad anyway; adding interest options raises CPM; mature accounts show identical delivery with or without suggestions | Run two ad sets, with and without interest suggestions, for 14 days | Consistent with 2.6 and with Loomer's CPM observation |
| Creators | New accounts or untrained pixels should start with interest suggestions; low CPM traffic on new accounts often means low-quality visitors; seed with custom audiences to train a new account | Start two new ad sets, one with a seed audience | Meta gives no new-account guidance |
| Creators | Lookalike quality depends on the source, not its size; take the top 25% of customers by revenue; for service businesses use closed paying deals, not leads; test 1%, 3%, 10%; keep each lookalike in its own ad set; below USD 10,000 a month use 1%, above test 2–3%; the submitted lead-form audience is the best 1% source; 1% lookalike from Instagram engagers if there are thousands | Compare sources at equal budget | Meta: source quality matters; the percentages and spend thresholds are not Meta's; one insurance client at 20x ROAS is unverified |
| Creators | Lookalikes and stacked lookalikes are unnecessary if broad works; Advantage+ lookalikes expand beyond their boundaries | Compare broad against a 1% lookalike | Agrees with Advantage+ lookalike (2.5) |
| Creator | A customer list needs at least 500 rows because 10–20% fail to match | Upload 500 and read the match score | Meta states 1,000 (2.4) |
| Creators | Engaged audiences mean website visitors within 180 days plus Page engagers within 365; video audiences should target 75% or 95% viewers of videos of two minutes or more; lead-form audiences should target people who opened but did not submit; 365-day lookbacks for Instagram; do not stack several signals in one custom audience | Build each and check size | Retention limits agree with 2.4; the rest is advice |
| Creators | Excluding customer lists from cold campaigns lowers cost per lead by 10–20%; cold campaigns must exclude existing customers, leads and active funnels | Same campaign with and without the exclusion | Direction agrees with 2.7; the figure is unverified |
| Creators | Value rules (bids by age, gender, location, device, placement) can steer a broad audience; up to 10 rules per set; they can lower bids on weak placements such as Audience Network | See [04-bidding-budget](04-bidding-budget.md) | No Meta page for this topic was read for this module |
| Creators | Targeting specific postcodes may stop ads serving to tourists in the area | Check location breakdown for visitors | Meta says location includes people who recently spent time there (2.3) |
| Creator | A client's supplement brand got 70% of purchases from women despite a male gender setting | Check the gender breakdown of purchases | Consistent with gender being a suggestion by default |
| Creators | Account results: USD 3.69M for 214,000 leads in a year; USD 1M in five months at 3.1x ROAS; USD 5–10M a month across 30 accounts "validating" broad | None; unverifiable | Not evidence |

Sources: T05 youtube#F1–F108 (selected).

### 4.3 Meta's business assistant `[A]`

Answers from Meta's AI business assistant, asked on 30 November 2026 (no Help Centre page was supplied with the answers).

| Who and when | Claim | How to test it | Relation to Meta's statements |
|---|---|---|---|
| Meta AI assistant, 30 Nov 2026 | Using "Further limit" turns Advantage+ audience off for the ad set, and the audience section shows Advantage+ as off | Apply it to a copy | Meta's page describes the change but not the label |
| Same | Account controls override campaign-level controls and suggestions; they can include or exclude countries or country groups, set a minimum age and exclude audiences | Set an account control and try to violate it in a campaign | Meta's pages support the controls applying to all campaigns but do not use the word "override" |
| Same | The website audience retention list is "typically 180" and engagement sources go to 365, then contradicts itself; Instagram 365; the website audience fills from creation with no backfill; at most five rules per website audience | Create each audience and read the dialog | Meta's developer page gives 1–180 days, prefill on by default and up to 10 rules; the assistant's statements about backfill and five rules are wrong |
| Same | The 22.6% result came from 15 worldwide A/B tests between April and June 2024 | None | Meta's page describes one advertiser test |
| Same | Detailed-targeting consolidation began on 23 June 2025, with older campaigns running to 15 January 2026 and Advantage+ detailed targeting not expected to be affected | Compare with ad set notices | The end date agrees with Meta; the start is 8 October 2025 in Meta's changelog |
| Same | Affected ad sets: Campaigns page, warning banner, "See affected ad sets", then edit selections | Observe on an affected account | Not seen on the account used for this module |
| Same | "Acquire new customers" has the advertiser choose existing-customer custom audiences to exclude; Meta then applies extra treatments that raise reach to new people; the smaller audience may raise cost per result | Set it and read the exclusions it lists | Contradicts the claim of an automatic purchaser exclusion (3.5); unresolved |
| Same | Minimum age is 13; more identifiers and correct mapping raise the match rate; lookalikes up to 500 per source and several per ad set; Advantage+ lookalike expands beyond the chosen percentage; "Only exclusions" lists cannot target or seed lookalikes | — | Agrees with Meta (2.3–2.5) |
| Same | Under broad targeting, location, age and gender limits still apply and only the interest part expands | Compare with an ad set where age is a suggestion | True of Advantage+ detailed targeting; not true of Advantage+ audience where age and gender are suggestions (2.2, 2.6) |
| Same | European privacy rule alignment may affect EU campaigns that use lookalikes | None found | No Meta page read |

Sources: T05 meta-ai#F3–F37 (selected).

## 5. What is not known

**Not published by Meta (as far as the pages read show)**

- How much of an Advantage+ ad set's spend goes to people matching your suggestions compared with people beyond them. Meta says only that matching people come first.
- Any measured effect of audience controls, account-level controls or exclusions on CPM or cost per result, and any minimum audience size for delivery (only the advice "several hundred people" for website audiences; one Meta page for tailored campaigns suggests an audience of at least 1 million people, see [03-campaign-structure](03-campaign-structure.md)).
- A similarity formula for lookalikes, and the value weighting for value-based lookalikes.
- Numeric thresholds for audience saturation, frequency and overlap; the numbers in circulation are vendor and creator rules of thumb (section 3).
- Test conditions, dates or method for Meta's claims of 14.8%, 9.7% and 7.2% lower cost per result with Advantage+ audience, and for the 22.6% figure.
- How language is applied when a person's app language and ad language differ.
- Match-rate benchmarks for customer lists with disclosed data (only a vendor scale), and the rounding rule behind the match score's half-point steps.
- Which detailed-targeting options were consolidated on 6 January 2026 (the list of affected options was not read).

**Conflicts that Meta's own pages leave open**

- *Maximum retention.* Instagram and Page engagement: 365 days (Help Centre) against 730 (developer page); Shopping: 180 against 365; website: 1–180 days for the audience field, while the rule syntax allows up to 365 at rule level. Video engagement: no maximum stated. Check the live creation dialog.
- *Age and gender expansion.* They are suggestions under Advantage+ audience and fences under the original options; whether an ad set that has used "Further limit your audience" still counts as Advantage+ is not stated.
- *Suggestion wording.* The Help page says matching people come first and others when likely to help; a practitioner observed new wording on 25 February 2026 that adds reach beyond any custom audience, age, gender and detailed targeting. Which text is current was not settled.
- *Location expansion.* The Help rule is that nothing is delivered beyond chosen locations unless "Reach more people likely to respond" is ticked; the API has had a location-expansion field since v22.0 (21 January 2025). The default in new ad sets was not observed.
- *Advantage+ app campaigns.* One Help page says no custom audience selection at creation; another says a custom audience created inside the campaign can be used only as a suggestion.
- *Special ad categories.* The customer-list restriction (announced for March 2025, then described as "will not proceed" and its certification field cancelled in v23.0); the scope of the category rules (US only, US plus Canada, or US, Canada and certain European countries); and the financial-products category, which is required from 21 January 2025 ("Credit" was deprecated on 14 January 2025).
- *Lookalike location.* From v27.0 (4 November 2026) a lookalike takes the ad set's location; other API versions follow about 90 days later, date to be confirmed; one search snippet gave 1 September 2026, unconfirmed.

**Waiting for verification**

- The Ads Manager audience creation dialogs, the source grouping in the custom audience dialog, the current Advantage+ audience section and the labels "Switch to original audience options", "Reach new and existing customers" and "Acquire new customers": the observed account was restricted and creation was disabled on 30 November 2026.
- Practitioner reports that purchase-based audiences can run to 730 days from 18 May 2026 (and that existing audiences were migrated), that "Acquire new customers" adds an automatic exclusion of purchasers from conversion data, that lookalikes are forced into suggestions for some goals, that lookalikes are being phased out, that Advantage+ audience became the Ads Manager default in the first quarter of 2026, and that Meta describes an audience in words and generates detailed targeting options (observed March 2026). None is on a Meta page read.
- Meta's own Help Centre statement on the "Acquire new customers" lifecycle option.
- The body of the v26.0 changelog entry on the explicit `advantage_audience` flag; the Help page on Advantage+ detailed targeting defaults by objective; the Meta page on the lookalike location change (redirected, unread).
- The effect of European privacy rules on lookalikes (one AI answer only).
- Placement and brand-safety screens in Ads Manager (developer pages only).

**Evidence gaps**

- No independent, controlled comparison of Advantage+ audience, lookalikes, broad targeting and retargeting for 2025–2026; all lookalike arms are 2024 single-advertiser tests.
- No retargeting-only holdout with a published result: the vendor geo tests cover all of Meta.
- No measured effect of auction overlap on cost beyond Meta's description, and no data on frequency and saturation by audience size.
- No evidence that Advantage+ audience performs better or worse for lagged incremental return beyond the vendor data set and single accounts.

## 6. Check yourself

**1.** An ad set has Advantage+ audience on, location Spain, minimum age 30, an excluded custom audience of past buyers, and suggestions: women, 30–50, interest "Cycling". Which of these can see the ad: (a) a man, 62, in Madrid; (b) a woman, 28, in Madrid; (c) a woman, 35, in Lisbon; (d) a past buyer, 40, in Seville?
*Answer:* (a) Yes, possibly: gender, age range and interest are suggestions, and the maximum age is fixed at 65+. (b) No: below the minimum age, which is a control. (c) No, unless the option to reach more people likely to respond is ticked: location is a control. (d) No: exclusions are controls.

**2.** A shop adds its purchaser list under "include" as a suggestion and later finds buyers still receiving prospecting ads. Why, and what is the fix?
*Answer:* A suggestion only affects the order in which the system looks; it does not stop delivery elsewhere. Exclusions are controls only when entered as exclusions. The list must go into the excluded custom audiences (or an exclusion-only list), and be refreshed, because a stale file misses recent buyers.

**3.** You upload a purchaser list of 8,000 rows and the match score reads 7.0. About how many buyers does the exclusion fail to catch, and what raises the score?
*Answer:* 7.0 means about 70% matched, so about 2,400 of 8,000 are unmatched and can still be reached (`[I]` approximation). Adding more identifiers per row (phone with country code, names, city, country in its own column) and fixing mapping errors raises it.

**4.** A website audience is created on 1 December with a 14-day retention window and prefill on. A person visited on 25 November and returns on 8 December. When does she leave the audience?
*Answer:* She enters at creation because prefill counts activity from before creation inside the window; the 8 December visit restarts her clock, so she stays until about 22 December unless she visits again.

**5.** In a location with 5,000,000 accounts, how many people are in a 2% lookalike, and how many in the 1–3% band? What changed about lookalike location on 4 November 2026?
*Answer:* 2% × 5,000,000 = 100,000; the 1–3% band is 2% of the location, also 100,000. From Marketing API v27.0 a lookalike no longer has its own country; it delivers to the ad set's locations.

**6.** Why does choosing interests rarely change delivery for a conversion-optimised ad set, and what replaced detailed-targeting exclusions?
*Answer:* For conversion-type goals Meta sets detailed-targeting and lookalike expansion on itself, so interests act as starting points; the system's prediction decides who sees the ad. Exclusions were removed from 21 January 2025 (applying to all versions from 21 April 2025); the replacement is excluded custom audiences and account-level controls.

**7.** Meta reports 7.2% to 14.8% lower cost per result with Advantage+ audience. How firmly can you rely on this?
*Answer:* As Meta's claim only: no test conditions, dates or method are published, and no independent measurement was found. The public independent-style evidence (single accounts and one vendor data set of incrementality tests) points in different directions.

**8.** What does auction overlap cost you, and what does it not cost?
*Answer:* When two of your ad sets would enter the same auction, only one of them competes, so they do not bid against each other. The cost is that the others get fewer chances and learn more slowly (see [01-system-model](01-system-model.md)). Meta publishes no overlap threshold.

**9.** A vendor says a retargeting campaign shows ROAS 4.0; margin is 40%. What share of its attributed purchases must be truly incremental to break even, and what does that imply?
*Answer:* 1 ÷ (4.0 × 0.40) = 62.5%. If a holdout shows lower incremental share, the campaign loses money despite the reported ROAS. The formula is the vendor's; the arithmetic is ours.

**10.** Which audience options disappear for a housing campaign, and where is the full policy?
*Answer:* Advantage+ audience, lookalikes and Advantage+ lookalike, most detailed targeting, audience exclusions, specific genders (age is fixed at 18–65+), postcode and tight location options. The full policy is in [13-policy-privacy](13-policy-privacy.md).

## 7. Connects to

- [01-system-model](01-system-model.md): the eligibility stage that audience settings control; overlap, saturation and the learning arithmetic that limit how many audiences an account can feed.
- [02-signals](02-signals.md): Pixel, Conversions API and match quality supply the website, app and offline audiences and the list match; weak signals make weak audiences.
- [03-campaign-structure](03-campaign-structure.md): which campaigns are Advantage+, where audience segments and placements are set, the retired existing-customer budget cap.
- [04-bidding-budget](04-bidding-budget.md): value rules (bids by segment or placement) and the budget needed to feed the audiences you build.
- [06-creative](06-creative.md): with audiences loosened, creative carries more of the targeting work; creative-versus-audience fatigue and the creative audience pairing field.
- [07-catalog-commerce](07-catalog-commerce.md): catalogue audiences, exclusion windows for catalogue ads.
- [10-measurement](10-measurement.md): incrementality, holdouts, the audience-segment breakdown, why customers who would have bought anyway inflate reported results.
- [13-policy-privacy](13-policy-privacy.md): special ad categories, flagged audiences, data-source restrictions, Limited Data Use, circumvention rules.
- [11-diagnostics](11-diagnostics.md) and [12-playbooks](12-playbooks.md): diagnosing a stalled ad set from audience size, exclusions and overlap; applying the tests in section 4.
