# 05 — Audiences: who the system may show your ad to, and what you give it to start from

Verified on: 2026-11-30 · Updated on: 2026-12-05 from later platform pages (sections 2.2, 2.4 to 2.6, 2.8, 2.9, 2.11 to 2.13, 3.1, 3.6, 3.7, 4.2, 5 and 6; what changed is in section 8) · Tags: see [README](README.md#evidence-tags)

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

**Special categories, topics and local ads.** A [**special ad audience**](14-glossary.md#special-ad-audience) is, in plain words, an audience made from a source audience for ads in a special ad category; precisely, a type of which new ones can no longer be created since 25 August 2022 `[M]` (2.5, 2.9). A [**topic exclusion**](14-glossary.md#topic-exclusion) is a setting that keeps your ads from appearing next to organic (non-paid) content on a topic: Gaming, News, Politics, and Religion and spirituality `[M]` (2.11). [**Local ads**](14-glossary.md#local-ads) are ads that promote a physical business to people near it, targeting a radius around a location `[M]` (2.12).

## 2. Mechanics

### 2.1 How the system finds people at all: eligibility versus prediction

**What it is.** In the chain in [01-system-model](01-system-model.md), the first stage is eligibility: before any auction, the system gathers every ad whose advertiser-chosen audience includes the person `[M]`. Audience settings act at this stage and nowhere else. Every later stage (retrieval of a shortlist, ranking with the estimated action rate, the auction) works on the ads that passed it. Meta describes two ways of setting the audience `[M]`: a *specific* approach, audiences built from your own customer data or from activity in your app or on your website (custom, lookalike and dynamic audiences with strict parameters); and a *broad* approach, basic restrictions such as demographics or location, with the delivery system finding people who match the goal.

**Why the system behaves this way.** Eligibility can only include or exclude a person; it cannot make that person more likely to respond. The likelihood is predicted later, from the person's behaviour on Meta's apps, behaviour shared through the Pixel, Conversions API and SDK, the ad's content and similar signals (see 2.3 in [01-system-model](01-system-model.md)) `[M]`. Reasoning step by step `[I]`: if the eligible group is small and hand-picked, the prediction stages can only choose among those people; if the eligible group is large, they choose among more people and can find likelier responders you did not think of. That is the logic Meta gives for Advantage+ audience: the system uses past conversions, Pixel data and interactions with earlier ads to find the audience instead of the advertiser defining it `[M]`. Meta does not publish how much the choice of audience changes cost for a typical account.

**Where you see it.** In the ad set's Audience section, and in the estimated audience size shown beside it. Meta warns that when Advantage+ products expand the audience, the estimate no longer shows the total number of accounts matching your criteria `[M]` (see 2.8). The Audiences page of Ads Manager opens with three blocks, Custom Audiences, Lookalike audiences and Saved audience, each with a create button `(UI, as seen in Ads Manager on 30 November 2026)`. The account used to observe this was restricted, so the creation dialogs themselves could not be opened.

**Decision it drives.** Deciding which of your settings must be real boundaries (the law, the product, the brand) and which may be only starting points.

**Common mistakes.** Treating an interest selection as a fence the system will respect; reading the estimated audience size as the number of people who can see the ad; spending effort on narrow targeting for an objective where the system already expands beyond it (2.6).

Sources: F1, F2; F3, F4; F5–F8; T01 chain in [01-system-model](01-system-model.md).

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

**Switching a hint into a fence.** To make reaching a specific audience more important than performance, choose "Further limit your audience" or "Further limit the reach of your ads", which sets Age, Gender, Detailed targeting and Custom audience inclusions as audience controls; where needed, untick "Use as a suggestion" for that input `[M]`. The ad set then behaves under the original audience options, where the inputs act as constraints (subject to the expansions in 2.6). Whether the ad set still counts as Advantage+ after doing this is not stated on the Meta pages read (section 5). The control that returns an ad set to the original options is labelled "Switch to original audience options" on a Meta page `[M]` (below); one 2025 social post `[S]` (section 4) used the same name, and the label was not observed in the interface (section 5).

**API view.** `targeting_automation.advantage_audience` set to 1 opts in and 0 opts out `[M]`. From v23.0 (29 May 2025) new ad sets using the default or relaxed audience setup are opted in by default, with opt-out at creation; updating an existing ad set does not change it `[M]`. If the ad set's age, gender, custom-audience and detailed-targeting inputs are non-default and the flag is not explicit, the call returns an error `[M]`. From v26.0 (29 July 2026) an explicit flag is required for new or copied constrained ad sets (special-category ad sets) `[M]`. A Meta page states that `advantage_audience` defaults to 1 when age, gender, custom audience inclusion and detailed targeting inclusion are default or omitted, or when individual relaxation settings are used, and that non-default, non-relaxed setups error unless the flag is set explicitly `[M]` ([source](https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/reference/targeting-expansion/advantage-audience)). The full text of the v26.0 changelog entry was not read. Three separate expansion flags exist, with different defaults `[M]`: custom-audience expansion (on by default for supported objectives; opt out with 0), lookalike expansion (on by default; opt out with 0) and detailed-targeting expansion (`targeting_optimization`; off by default, opt in with `expansion_all`, opt out with `none`). For a list of optimisation goals, Meta sets the detailed-targeting and lookalike flags to 1 itself: Value, App installs, App events, Conversations, Offsite clicks, Landing page views, Replies, Messaging purchase conversions, Research poll responses, In-app value, Subscribers, Clicks, Reminder set, Social impressions, Offer claims, Offsite conversions, Return on ad spend, Onsite conversions, App installs and offsite conversions, Incremental offsite conversions, Store visits; not in reservation (Reach and Frequency) flows `[M]`. Because the API has separate flags with different defaults, the Ads Manager default for each needs checking in the account (the Help page on defaults was not read). That Advantage+ audience became the Ads Manager default for new ad sets in the first quarter of 2026 is a single vendor report with no Meta confirmation `[P]`.

**Advantage+ app campaigns.** Targeting is limited to operating system, countries and language (at least one country; language optional). They offer no exclusion targeting, detailed audience expansion, device targeting, gender or relationship status, and no lookalike or custom audience selection at creation; custom audience exclusions are set in Advertising settings. Age is automatically 18+ (21 in some countries) on an older, undated page; minimum age can be changed in Advertising settings. A person who installed or opened the app in the last 90 days is not eligible. Advantage+ placements are used for all ad sets `[M]`. A second Help page says a custom audience created inside an Advantage+ app campaign can be used only as a suggestion; the two pages are not reconciled (section 5).

**Decision it drives.** For each input, ask "is this a fence or a hint?" Put the purchaser list and legal or brand exclusions in controls; put everything you only believe helps (interests, age bands, a customer list you want to start from) in suggestions. Test against your own alternative rather than assuming either wins (section 3 shows the public evidence is single-account or vendor-sourced).

**Common mistakes.** Setting "Women" as a suggestion and expecting no men; using Advantage+ audience for a retargeting campaign Meta says it is not meant for; assuming a custom audience you added as a suggestion will receive all the spend; copying an ad set in the API without an explicit `advantage_audience` flag after the default changed.

**The official label for turning Advantage+ audience off.**

Meta's page "Meta Advantage+ audience" gives the label itself: to turn Advantage+ audience off on a new campaign, select **Switch to original audience options** `[M]`. A different Meta page explains what the age tick box does: unticking "Use as a suggestion" for age under "Further limit the reach of your ads" only turns age from a hint into a hard limit; it does not turn Advantage+ audience off `[M]`.
**What to do differently:** a creator video says that disabling the age suggestion turns Advantage+ audience off in lead campaigns `[S]`. Meta's pages disagree, so do not rely on it: use "Switch to original audience options" when you want the original audience setup, and use the age tick box only when you want a hard age limit.

**When Advantage+ audience is switched on for you.** Meta's page says that on a new campaign Advantage+ audience is applied automatically when it is available, except in an Advantage+ sales campaign `[M]`. Duplicating a campaign with recommended settings also applies it automatically, again except with the Advantage+ sales objective `[M]`. If you edit or duplicate a campaign and it is off, select **Switch to Advantage+ audience** under Audience to turn it on `[M]`. The API default (flag value 1 for new ad sets from v23.0) is described above; this is the Ads Manager side of the same default.

*Why it matters.* If you duplicate an old campaign to reuse its targeting, check the Audience section afterwards: the copy may have been given Advantage+ audience, which turns your old inputs into suggestions `[I]` (2.2).

**A saved audience chosen in the search bar.** Meta says that when you pick a saved audience in the audience search bar, its settings are applied either as audience controls or as an audience suggestion `[M]`. Which of the two a given setting becomes is not stated. This matters because a control is a hard limit and a suggestion is only a hint (2.2): check each applied setting in the ad set before you publish.

**Recommendations that appear before you publish.** Ads Manager can now warn you before publishing that your cost per result is likely to be high. Meta states `[M]`:

- The feature may not yet be available to every advertiser.
- A high cost per result is "predicted" when it may be twice what your past ads achieved.
- Meta compares with earlier ad sets or campaigns that had the same performance goal, and with ad performance and costs of similar advertisers by size and industry.
- When the prediction is high, recommendations appear before the campaign is published. Meta says they may help reduce cost per result, but results and cost impacts may vary.

Meta gives two named reasons for a high prediction:

| Reason | Why it raises cost | Recommended response |
|---|---|---|
| Audience too specific | A narrow audience may cost more to reach the relevant people; broadening it can lower cost per result | Broaden the audience; combine similar ad sets, which widens the pool so delivery can find opportunities more efficiently |
| Budget significantly higher than usual | Cost per result may rise; Meta says the increase may be temporary or sustained | Let the campaign exit the learning phase before making further changes; use Advantage+ campaign budget, which Meta says spreads the budget to the ad sets with the best opportunities in real time |

Meta describes the budget as used in the auction to capture the lowest-cost opportunities first, so a much larger budget has to reach further into more expensive opportunities `[M]`. Worked example `[I]`: if your recent ads cost USD 12 per result, the warning threshold under Meta's wording is about 2 × 12 = USD 24 per result (the page gives the rule in words; no calculation is shown). Related, Meta says Advantage+ placements are typically the most efficient use of budget `[M]`.

Meta's Account overview page also shows an **opportunity score** with recommendations to apply. Recommendations show only when you are eligible, and Meta says a high score does not guarantee ad performance `[M]`.

**Meta's cost claim: extra conditions.** Meta's 14.8%, 9.7% and 7.2% figures (above) come with no published method. One Meta page adds a condition: it reports a **14.8% median cost-per-acquisition improvement at 99.9% confidence for campaigns using upper funnel optimisation goals** `[M]`. That is the same number described with a goal type and a confidence level; the sample, dates and comparison group are still not given.

**Advantage+ app campaigns: additions.** More items on Advantage+ app campaigns `[M]`:

- Automatic 90-day exclusion window: people who installed or opened the app in the last 90 days are not shown ads. A trade publication reports a 180-day default for users of two measurement partners (Adjust and Singular); no Meta page confirms the 180 days `[P]`.
- No limit on how many Advantage+ app campaigns you can create.
- Reporting breakdowns include age, gender, country, platform and placement, plus impression device and platform-and-device. Designated market area (DMA) breakdowns exist only for campaigns that target Android devices.
- Delivery information differs by campaign type: Android and non-SKAN campaigns show reach, impressions, clicks, results and spend; SKAN campaigns (Apple's privacy-limited attribution) show reach, impressions, clicks and spend, with no results figure listed.

Meta also states that "end-to-end" Advantage+ campaign solutions exist only for sales, app promotion and leads objectives `[M]`, and that Meta's wrongful-discrimination standards still apply when Advantage+ detailed targeting is used `[M]`.

*Common mistakes.* Expecting a 180-day exclusion because a measurement partner's article says so; reading a "no results" SKAN column as zero results.

Sources: F9, F10, F3, F11–F26, F4, F27–F39; F40–F44; F45–F49; F577, F584–F588, F595–F599, F601, F603, F610–F617, F631, F841, F845, F847, F848, F872–F882, F898–F900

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

Sources: F14, F18, F20, F21, F50, F24, F51–F59, F32, F33, F60–F72; F73–F77; F78, F48, F46, F79–F81.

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

**Audiences built in the Leads Centre.**

**What it is.** The **Leads Centre** is a page reached from Meta Business Suite for the leads you have generated using Meta technologies `[M]`. Meta says audiences can be created there `[M]`.

**Requirements and path `[M]`.**

1. You need a business portfolio before you can create audiences here.
2. The audiences feature becomes available once you have generated more than 20 leads using Meta technologies.
3. Open the Leads Centre from the menu in Meta Business Suite, or from All tools under "Engage audience".
4. Choose "Create custom audience" from the Audiences drop-down menu in the Leads Centre.
5. Name the group, or select one from "Recommended groups" instead of naming a new one. Adding other leads to the group is optional. Click Create to finish.
6. Saved audiences are viewed from the same drop-down with "View saved audiences".

**Why it matters.** It gives a route to an audience for businesses that collect leads through forms and may not use the customer-list upload described above. The pages do not say how often the audience refreshes or what retention window applies (section 5).

**Audiences based on a deleted Facebook Page.** Meta states that new ad sets cannot be created with audiences based on a deleted Facebook Page `[M]`. The restriction also covers engagement custom audiences, associated lookalikes, special ad audiences and saved audiences built on them `[M]`. Practical effect: if a Page is deleted or merged away, every audience derived from it stops being usable in new ad sets, so keep the Page, or rebuild the audience from another source before the Page goes.

**Event audiences.** The type table above lists "Events" (people who responded to Facebook Events, up to 365 days). Meta's event pages add `[M]`:

- Two ways to use it: include people who responded to events or expressed interest in buying tickets, or exclude them.
- One type is people who responded **Going** only.
- You can build a custom audience from past attendees, or upload a list of past ticket buyers in Ads Manager, to reach people who may not have seen the current event.
- Excluding people who already responded reaches a new audience unfamiliar with the event.
- The audience page notes that a new audience appears in your list of All audiences.

How these audiences are used in an event ad is in 2.12.

**Other small additions.**

- Audience options are limited when an audience includes people under 18 (or older in some countries) `[M]`.
- If you cannot delete an audience in Audience Manager, Meta says to request deletion through the Help form, selecting your ad account `[M]`.

*Common mistakes.* Expecting the Leads Centre audience option before 20 leads exist; building event audiences on a Page that may later be deleted.

Sources: F82–F137, F39, F138–F146; F147–F172; F173–F177; F5–F8, F178; T03 official#S50; F641–F646, F651–F654, F660–F663, F692, F699, F700, F729, F903–F906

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

**Permissions required to create a lookalike.** Meta lists who may create one `[M]`:

| Source | Permission needed |
|---|---|
| A custom audience | Admin or advertiser permission on the ad account |
| A Page or a Meta pixel | Admin permission for that Page or pixel |
| An app | Administrator or developer of that app |

If the option is missing or fails, check your role on the source (the account, Page, pixel or app) before assuming the source is too small.

**Creation steps in the interface, and one size-range difference.** Meta's Help pages describe the steps `[M]`: on the Audiences page choose Lookalike Audience from the Create audience drop-down; choose the source; pick the audience size with a slider; use Advanced options to create a set of lookalikes at once; **Preview** shows the new lookalike before you create it; a value-based lookalike needs its source to be Ready first and the source must be a custom audience you created that has a value column.

One page, written for creating a lookalike in the Leads Centre, says you choose an audience size range of **1 to 10 percent**, and that a 1% lookalike contains the people most similar to the source `[M]`. The requirements table above gives a range of 1% to 20% (steps of 0.01). The pages do not explain the difference. One possible explanation is that the Leads Centre flow offers a smaller range `[I]`; no page says so. If you create lookalikes in a Leads Centre flow, read the range the dialog offers.

**Advantage+ lookalike in practice.** A creator video says Advantage+ (Advantage) lookalike expands reach beyond the selected percentage, depending on campaign objective `[S]`, which agrees with the Advantage+ lookalike description above.

**Special ad audiences (now history).** A **[special ad audience](14-glossary.md#special-ad-audience)** was an audience made for ads in a special ad category, created from a source audience `[M]`. Meta's help page states `[M]`:

- It could be created only during campaign creation in Ads Manager (from the Create New drop-down in the Custom Audience subsection of an ad set), never in Audience Manager, and only for campaigns in a special ad category.
- Campaigns using one had to comply with Meta's Discriminatory Practices Policy.
- The source could shrink because it may not include some iOS 14 users, which could reduce accuracy.
- From 25 August 2022, new special ad audiences can no longer be created.

Special ad audiences that were built on a deleted Page fall under the deleted-Page rule in 2.4 `[M]`.

**Europe.** One Meta page says ongoing changes to align with European privacy rules may affect campaigns targeting people in the European Region `[M]`. It does not name lookalikes. A Meta AI answer says campaigns needing more personalised targeting in the EU, EEA and Switzerland may see a lower estimated audience size and higher cost per result and CPM `[A]`. Treat the second statement as a hypothesis.

**Where lookalikes can and cannot be used.** Meta says custom or lookalike audiences can be used for targeting in awareness, traffic, engagement, sales, app promotion and leads campaigns `[M]`.

*Common mistakes.* Trying to create a lookalike from a Page you do not administer; building a value-based lookalike before the source finishes populating.

Sources: F102, F106, F179–F190, F107, F191, F133, F192–F197; F198, F199; F175, F200, F201; F580, F639, F647–F649, F678, F679, F681–F689, F691, F693–F702, F704–F708, F752, F753, F860, F892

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

**Changes to the deprecation labels.**

- **DEPRECATING.** Existing ad sets keep delivering but cannot be duplicated, and updates are rejected unless the term is removed (see Deprecated options above). Meta's page adds that a DEPRECATING target cannot be used to create or update ad sets, and that an ad set with one is rejected on update unless the target is removed `[M]`.
- **NON-DELIVERABLE-IN-EXCLUSION.** Meta's page states the rule: such targets cannot be used in targeting exclusions `[M]`. Practical effect: an exclusion list that works for one term can fail for another; fix by removing that term.
- To check the current or planned status of a targeting object, use the `targeting_option_list` parameter `[M]`.

**Searching for options in the API.** Meta's Targeting Search reference adds these rules `[M]`:

| Task | Rule |
|---|---|
| Validate an interest | Interest names can change at any time, so validating by name can fail. Validate with the ID list (`interest_fbid_list`). When no ID list is given, `interest_list` is required; its terms are case sensitive |
| Interest names | Returned in the language of the locale in language_TERRITORY format; default en_US |
| Interest search coverage | It does not return every available interest |
| Behaviours | Retrieved with type `adTargetingCategory` and class `behaviors` |
| Demographics | `class` accepts life_events, industries, income, family_statuses or user_device, or `demographics` for all; with `adTargetingCategory` the query string `q` is ignored and `class` selects the options. Not offered in every country; results can be empty or different depending on the home country of the token's user |
| Geography | Use `location_types` rather than `type=adcountry`. `match_country_code` (default false) decides whether a country is matched by code or by name. `electoral_district` is available only in the US |
| Regions and cities | A city can be targeted by region only when `supports_region` is true; a region with `supports_region` true can be targeted, and `supports_city` true means it has city codes |
| Metro areas | METRO_AREA targeting is not yet available |
| Zip codes | Search with type `adgeolocation` and `location_types` set to zip; codes must be full with a country prefix, for example US:92103; the optional `list` parameter (adzipcode) returns Facebook global IDs instead of FIPS codes |
| Result size | `limit` returns at most 8 results by default. Queries must be UTF-8 |
| Radius | Request `suggested_radius` to get a radius that reaches enough people (used in 2.12) |

Worked example `[I]`: you validate the interest "Running" by name in March, Meta renames it in April, and the check fails. Validating by the stored ID keeps working because the ID does not change. Always store IDs.

**Default audience choice and related notes.** Meta says the default audience selection in Ads Manager is the option for new customers with specific interests or from a specific location `[M]`. Meta's lookalike help says demographics, interests and behaviours of the source audience are used to find similar people `[M]`.

**Creator video.** A video says Advantage detailed targeting expands reach beyond targeted interests only if Meta believes it improves results `[S]`; this matches Meta's pages.

*Common mistakes.* Validating interests by name; assuming a city can always be targeted by region; expecting METRO_AREA to work.

Sources: F27, F28, F53, F202–F205, F64; F206, F40–F44, F207–F211, F76; F45, F78, F212, F46, F47, F213; F570–F574, F676, F711–F716, F720, F721, F728, F793–F808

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

Sources: F12, F18, F21, F214, F204, F126, F215–F217; F218, F219; T03 structure (audience segments, retired budget cap); T07 catalog (exclusion windows).

### 2.8 Audience size, saturation, frequency and overlap

**What it is.** The *estimated audience size* is Ads Manager's estimate of how many accounts match your criteria; it is not reliable once expansion is on (below). The *Reach Estimate* and *delivery estimate* are API calls that return a reach range and an outcomes curve; the bid estimate depends on account history, and Ads Manager shows only Daily Reach and the Results Curve in this area; with `expansion_all` the Reach Estimate may differ from Ads Manager `[M]`.

**Why the system behaves this way.** Meta says that when Advantage+ products expand the audience, the estimate does not show the total of accounts meeting the criteria `[M]`. Plainly `[I]`: if the system may deliver beyond your suggestions, the number of people who could see the ad is bigger than the number who match what you typed, and no pre-delivery number can state how much bigger.

**Size rules for each audience type `[M]`.** Customer list: 1,000 customers with one main identifier. Lookalike source: at least 100, 1,000–5,000 recommended. Website audience: wait until several hundred people. Video audience: size reflects ad reach when the video was uploaded during ad creation, but can reflect post views when a post video was reused (Meta's example: 1,000 shown against 200,000 campaign views). Overlap data is useful only for audiences of at least 10,000 accounts. Lookalike size appears only once used in an ad set. Estimated size excludes WhatsApp people of unknown age.

**Overlap, saturation, frequency.** How overlap works and why it costs delivery rather than a bidding war is in 2.10 of [01-system-model](01-system-model.md); audience saturation, frequency and first-time impression ratio are in 2.11 of the same module. The audience-specific parts: the overlap tool is in the Audiences tab: tick up to five audiences, then Actions → Show audience overlap; the first one selected is the "Selected audience", and the table shows how many accounts are in both and "% overlap of selected audience" `[M]`; the percentage changes with which audience is selected (a point 01 illustrates with a worked example). When ad sets from one advertiser would enter the same auction, only one of them competes, so they do not bid against each other. Meta's auction-overlap article says it enters the ad set with the best performance history and prevents the others from competing; another Meta page says only the ad with the highest total value competes. The consequence is the same: the others get fewer chances, deliver less and learn more slowly `[M]`. Meta publishes no numeric threshold for overlap, saturation or frequency; the figures in circulation are vendor and creator rules of thumb (section 3).

**Where you see it.** The Audience section's gauge; Audiences → select → Show audience overlap; Columns on the Audiences tab (match score, size, status) `(UI as described by Meta's Help Centre)`.

**Decision it drives.** Whether an audience is large enough to be worth building (several hundred for a website audience, 10,000 for the overlap tool to say anything) and whether to merge ad sets that draw on largely the same people.

**Common mistakes.** Judging whether an Advantage+ ad set is "too broad" from the audience gauge; reading overlap percentages without noting which audience was selected first.

**Meta's size guidance for delivery.**

Meta's ad targeting page says delivery works best when the audience is between **2 and 10 million people** `[M]`. It also says to use interest targeting only when the audience is at least **2 million** people `[M]`. No Meta page found supports a figure of 1,000 active users as the minimum for best delivery.
**Conditions:** the pages state the figures without naming the measure; they most likely refer to the estimated audience size shown in Ads Manager `[I]`. As explained above, that estimate is not reliable once Advantage+ products expand the audience: Meta says the estimate then does not show the total of matching Accounts Centre accounts `[M]`. So apply the 2 to 10 million band to original-audience ad sets, not to Advantage+ audience ad sets.
**Worked example** `[I]`: an interest-targeted ad set shows an estimate of 800,000. Under Meta's wording it is below 2 million, so Meta's guidance points to widening the interest list or location, not to adding more interests.
The audience meter in Ads Manager shows whether the audience is too specific, too broad or just right `[M]`; it is the gauge described above.

Sources: F4, F103–F105, F114, F62, F220–F223, F193, F194; F224, F225, F43; see [01-system-model](01-system-model.md) 2.10–2.11; F581, F584, F677, F678, F708, F729, F840

### 2.9 Special ad category limits

**What it is.** A special ad category is a declaration made on the campaign that switches on audience restrictions. Categories `[M]`: financial products and services (added 7 October 2024; it replaced "Credit", which was deprecated on 14 January 2025; required from 21 January 2025 for US-based advertisers or US audiences), employment, housing, and social issues, elections or politics. Every campaign creation in the API must send `special_ad_categories` (an empty array or NONE when none apply), and when any category is set the country must also be set `[M]`. Housing, employment and financial products restrict targeting; the scope per Meta's Help Centre is advertisers in, or targeting, the US and its territories, Canada and certain European countries `[M]`. Meta's pages give slightly different scopes (US only on one developer page; a "US, Canada or Europe" phrasing on another), so check the current special ad categories page before relying on one.

**What is removed or limited `[M]`.** Options describing or appearing to relate to protected classes are unavailable. Specifically: age is generally fixed at 18 through 65+ (an exception for credit opportunity ads in Europe); specific genders cannot be selected and Meta recommends leaving gender unset; postcode and tight location options are limited or unavailable; detailed-targeting options, audience exclusion, Advantage+ lookalike and lookalikes are limited or unavailable; Advantage+ audience is not available; saved audiences are updated to comply; declaring the category is needed to get compliant audiences. The `tune_for_category` setting changes an ad set's audience settings to comply immediately: it keeps custom audience inclusion, exclusion and expansion and removes saved and lookalike audiences, sets location radius to the required minimum and gender to all genders (the page layout is ambiguous; check before relying on it). Advantage+ detailed targeting is unavailable for social issues, elections or politics, and Advantage+ custom audience for those and pharmaceuticals. Account controls do not apply to special-category ads (2.3). From 6 October 2025, social issues, elections or politics ads are no longer allowed to run in the EU and its associated territories (the EU political advertising regulation) `[M]`.

**Customer lists in special categories.** A notice dated 13 December 2024 said restricted customer-list audiences could not be used in housing, employment and financial ad sets from v22.0 and March 2025, with advertisers certifying through a field on the ad set. The v22.0 changelog then says the rollout "will not proceed" while repeating the March 2025 wording, and v23.0 (29 May 2025) says the certification field should no longer be added and the rollout will not proceed `[M]`. Meta's later changelog entries say the rollout will not proceed; Meta's pages show both statements. Custom audiences carry an `is_eligible_for_sac_campaigns` field (added 6 January 2025) for checking whether an audience can be used `[M]`. Do not try to avoid restrictions by opening new accounts or moving assets: Meta treats circumvention as a violation (see [13-policy-privacy](13-policy-privacy.md)) `[M]`.

**Why this works as it does, where you see it, decision.** Meta states that options describing or appearing to relate to protected classes are unavailable; the purpose (preventing discrimination in housing, jobs and credit advertising) is our reading `[I]`. The category is declared when the campaign is created; the audience section then shows only the compliant options. The decision it drives is to declare honestly: ads can be rejected if the category is not chosen. Full policy detail, data-source restrictions for sensitive categories, Limited Data Use and the "restricted data source" events are in [13-policy-privacy](13-policy-privacy.md).

**Common mistakes.** Using an old campaign with `CREDIT`; copying an Advantage+ ad set into a special-category campaign; assuming lookalikes remain available.

**Scope of the category rules.** A Meta Help Centre page states that for advertisers in the US or US territories, and for those showing ads to the US, Canada and certain European countries, age, gender, ZIP or postcode, audience exclusions, lookalikes, saved audiences and some interests are limited or unavailable `[M]` ([source](https://en-gb.facebook.com/business/help/2220749868045706)). The customer-list restriction status and the financial-products dates are not covered by this page.

**Special ad audiences.** These are explained in 2.5; new ones can no longer be created since 25 August 2022 `[M]`. Why this matters now: an old campaign may still show the term; the lookalike advice for special categories (lookalikes limited or unavailable) is the current rule.

**Prescription drugs.** Meta's policy page says `[M]`:

- Promoting prescription drugs is not allowed without authorisation from Meta. Ads that only educate, advocate or give public service announcements about prescription drugs need no authorisation. Ads that promote telehealth services generally need none.
- Authorisation is open only to online pharmacies, telehealth providers and pharmaceutical manufacturers. Requirements vary by business type. There are two application routes: Meta's internal review, or the LegitScript process. Authorisation can be shared across ad accounts.
- Authorised ads may only target people in eligible countries (United States, Canada or New Zealand), only in the countries where the advertiser is certified, and only people aged 18 or older. The advertiser must comply with all other policies; the list of allowed examples is not exhaustive.

*Decision it drives.* Check three things before targeting: the country list, the certification countries and a minimum age of 18.

**Online gambling and games.** Meta's gambling page says `[M]`:

- Authorisation is requested in the Authorisations and verifications tab in Meta Business Suite. Advertisers must also declare their intent to advertise there, before targeting a jurisdiction for the first time. A list of unsupported markets is on the Online gambling and games transparency page.
- Meta does not allow targeting of online gambling and games ads to people under 18.
- Social casino and free-to-play game ads need no prior authorisation if conditions are met: no chance to win money, coins, gifts or anything of monetary value; no targeting of people under 18; no targeting of prohibited countries (the list is on the transparency page).

**Social issue, election and political ads: authorisation details.** These ads end in the EU (6 October 2025). Meta's page adds `[M]`:

- Advertisers cannot create or edit such ads in the EU; selected advertisers and intergovernmental organisations can run social issue ads that target several countries.
- Authorisation is only for advertisers who live in and are located in the targeted country when they run ads. Authorisation documents must be issued by the advertiser's local country or state; in selected countries a notarised form is accepted.
- Ads need a disclaimer naming the entity that paid. An ad without one is paused, disapproved and added to the Ad Library until authorisation is complete. All such ads go into the Ad Library, even before authorisation.
- Qualifying charitable and humanitarian organisations can run specific social issue ads in the UK and US.
- Several placements, including Messenger, WhatsApp, right-hand column, Marketplace and search, do not support these ads. Dynamic product ads and boosted ambient live video are the only unsupported formats.

A trade publication adds dates and API details `[P]`: Meta reminded API users on 6 October 2026 to select `ISSUES_ELECTIONS_POLITICS` to get the disclaimer; Meta told developers it would block new US political ads from 27 October to 3 November 2026; and since 9 January 2024 political ads with digitally created or altered content carry the ad-level value `POLITICAL_WITH_DIGITALLY_CREATED_MEDIA`.

**Declaration in the API: history (as reported).** Every API campaign must send `special_ad_categories`. A trade publication, quoting developer documentation, adds that this has been required since 31 March 2020 even if the value is NONE; that `special_ad_category_country` takes two-letter country codes and is required whenever a category is set; and that the requirement began in the US on 4 December 2019, reaching Canada on 3 December 2020 and parts of Europe on 7 December 2021 `[P]`. Ads that belong in a category but were not declared can be rejected `[P]`.

**Location in restricted categories.** The same publication says that in housing, employment and credit categories location targeting must cover at least a 15-mile radius around any chosen point, which rules out ZIP-code targeting `[P]`. Meta's pages, as given above, call postcode and tight location options "limited or unavailable" without a number; this supplies a number but only from a secondary source.

Sources: F226, F28, F227–F230, F51, F231, F52, F232, F233, F56, F31, F190, F67, F197, F234, F235; F170; F236, F173, F174, F237–F239; T12 policy (special categories); F580, F583, F742–F761, F849–F857, F861–F871, F883–F889

### 2.10 Placement and brand-safety controls

**What it is.** Placements are the surfaces ads can appear on (Facebook Feed, Instagram Reels and so on). The full treatment, including Advantage+ placements, belongs to [03-campaign-structure](03-campaign-structure.md); this section covers only how placement fields restrict *where* an audience is reached `[M]`.

*What the API offers.* Fields in targeting: device platforms; publisher platforms (Facebook, Instagram, Threads, Messenger, Audience Network); positions per platform (for example Facebook feed, Reels, story, in-stream video; Instagram stream, story, explore, Reels; Audience Network classic and rewarded video; Messenger story and sponsored messages; WhatsApp status and marketing messages). If a field is unspecified, all positions are allowed. Within one field options are OR-ed; across fields they are AND-ed; combinations that target nobody return an error (for example Instagram on desktop only); some positions need others (Facebook story needs Facebook feed or Instagram story; WhatsApp status needs Instagram story; Audience Network cannot be chosen alone) `[M]`. The `effective_` prefix reads the placements actually delivered `[M]`.

*Current state in Ads Manager.* For Sales, Leads and App promotion, the manual placement option has been removed from ad sets (a gradual rollout, with no date on Meta's page); Awareness, Traffic and Engagement keep it `[M]`. From Marketing API v24.0 (8 October 2025), Sales and Leads campaigns may spend up to 5% of budget on placements the advertiser excluded when the system expects better results (the developer page words it as up to 5% of spend on each excluded placement) `[M]`. Account controls can exclude only five placements: Audience Network classic, rewarded video and in-stream video, Facebook Marketplace and Facebook right-hand column `[M]`.

*Brand safety.* Content filter levels for in-content ads (Facebook in-stream and Reels) and Audience Network are Expanded, Moderate and Limited; the account and campaign can each set a level, and the effective level on an ad set is the most conservative of them. Publisher exclusions: excluded categories (Audience Network and in-stream video: dating, gambling, debated social issues, mature audiences, tragedy and conflict), publisher block lists (by app store URL or domain) and content block lists. Third-party-partner tools: content delivery reports (about impressions at content level, 15-day lookback), publisher delivery reports, Feed Verification (adjacent content, hourly, with about nine hours average latency), partner-publisher lists (unified from 2 September 2025 for in-stream video and Reels overlay), and a Passback API where partners submit content risk labels. Access needs the Marketing API access tier (Standard renamed Limited Access; Advanced renamed Full Access, whose threshold was reduced from 1,500 to 500) and specific permissions; Full Access requires Business Verification `[M]`.

*Not observed.* The placement and brand-safety screens of Ads Manager were not read; only developer pages were (section 5). The creator claim that value rules can lower bids on weak placements such as Audience Network is in section 4.

**Decision it drives.** Whether a brand-safety need justifies lost reach; the 5% soft opt-out means exclusions are no longer absolute for Sales and Leads.

**Common mistakes.** Expecting a placement exclusion in Sales or Leads to be absolute; selecting Audience Network alone.

Sources: F240–F254, F2, F255–F264, F218, F219; F265, F266, F37; F267; T03 structure (manual placements).

### 2.11 Timeline of audience changes, 2024–2026 (all `[M]` unless marked)

| Date | Change | Where explained |
|---|---|---|
| 25 Aug 2022 | New special ad audiences can no longer be created | 2.5, 2.9 |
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
| 29 Jan 2026 | Threads accounts created after this date must be added manually to the Business Portfolio | 2.13 |
| March 2026 (reported) | Review said to judge implied meaning of ad copy; a vendor estimates health, wellness and beauty advertisers saw rejection rates 34% higher in Q1 2026 than Q4 2025, and undisclosed AI content about 14% of rejections (estimates; no sample or method given) `[P]` | 2.9 |
| 30 Apr 2026 | Audience labels on customer file, website and app audiences | 2.4 |
| 22 Jun 2026 | Comscore Markets replace Nielsen DMA (designated market area) | 2.3 |
| 29 Jul 2026 (v26.0) | Explicit `advantage_audience` flag required for constrained ad sets | 2.2 |
| Oct 2026 | Video engagement audience options updated | 2.4 |
| 6 Oct 2026 | Reminder to API users to use `ISSUES_ELECTIONS_POLITICS` (reported) `[P]` | 2.9 |
| 19 Oct 2026 | Creative audience pairing | 2.3 |
| 27 Oct to 3 Nov 2026 | New US political ads blocked (reported) `[P]` | 2.9 |
| 4 Nov 2026 (v27.0) | Lookalikes lose their own country; device-reach default on for eligible Sales ad sets | 2.3, 2.5 |
| Not dated | Topic exclusions for Facebook in-stream reels and Facebook Reels ads rolling out in specific regions; content-type exclusions introduced gradually | below |

**Topic exclusions and live-video exclusions.** A **[topic exclusion](14-glossary.md#topic-exclusion)** lets you exclude your ads from appearing next to organic (non-paid) content on a topic. Meta lists four topics: Gaming, News, Politics, and Religion and spirituality, set at ad account level `[M]`. Topic exclusions for Facebook in-stream reels and Facebook Reels ads are rolling out gradually in specific regions only `[M]`. Content-type exclusions are also being introduced gradually and may not be available to you yet `[M]`. You can stop in-stream reels and Facebook Reels ads from appearing in live videos, including current and previously live content, and from appearing in videos published by non-partners `[M]`. You can stop in-stream reels from appearing in organic content within live videos `[M]`.

Meta also says brand suitability controls cannot guarantee that all content and publishers match your standards `[M]`. So a topic exclusion lowers the chance of adjacency; it does not remove it.

What to do: look for the exclusion options at ad account level; if they are missing, your account or region may not yet be in the rollout `[I]`.

Sources: F45, F236, F173, F174, F237, F78, F212, F48, F46, F47, F239, F268, F175, F200, F267, F213, F177, F79, F49, F80, F81, F201; F269–F273, F232, F274–F286, F92, F287–F298, F111, F299–F304; F578, F580, F582, F763–F771, F891

### 2.12 Event and local ads audiences

Meta's Marketing API event-ads guide and two Help pages describe how audiences work for ads for events and for local businesses. Terms used here:

- An **event ad** promotes a Facebook Event, with goals such as event responses or ticket sales.
- **[Local ads](14-glossary.md#local-ads)** promote a physical business to people near it. They target a radius around a location and reach people by where they live and their most recent location `[M]`.

**Event ads: targeting people connected to a Page or event.**

**What it is.** The `targeting:connections` field lets you target people connected to pages, apps or events `[M]`. For events, the **Connections** field set when creating the ad reaches people who responded to an event from your Page and their friends `[M]`.

**Why the system behaves this way.** A response to an event is a signal that the person, and by social proximity their friends, may care about the event. `[I]`

**Where it appears.** In the ad set's targeting (API field `targeting`); in Ads Manager as the Connections field `[M]`.

**Decisions it drives.**
- For events at one place, choose the city and set a radius around it `[M]`. Events held in multiple locations should each be a separate event `[M]`. Use the targeting search type `adradiussuggestion` to get a suggested radius `[M]`.
- Combine Connections targeting with the audiences in 2.4: include "Going" responders or past attendees, or exclude responders to reach people unfamiliar with the event `[M]`.
- A lookalike built from attendees finds people similar to them `[M]`.

**Event ad set types.** Meta's guide lists these set-ups `[M]`:

| Goal | Campaign objective | Ad set optimisation goal | Notes |
|---|---|---|---|
| Event responses (standard event ad) | `EVENT_RESPONSES` | `EVENT_RESPONSES` | Creative object type EVENT; `object_story_spec` holds the `page_id` and the event link |
| Ticket sales, website clicks | `OUTCOME_TRAFFIC` | `LINK_CLICKS` | The event needs a ticket URL; the Get Tickets button sends people to an external ticket site |
| Ticket sales, website conversions | `CONVERSIONS` | `OFFSITE_CONVERSIONS` | The ad set must set `promoted_object` with `pixel_id` and `custom_event_type` |
| Ticket sales on Facebook | (ticket checkout on Facebook) | (not given in the pages read) | Shows a Get Tickets button that opens checkout on Facebook; needs tickets published to the event by a qualified ticketing partner |

Creative details: if the `picture` field is omitted, Facebook scrapes a default image from the event link `[M]`. Carousel event ads use `child_attachments` for each card; `link_data:link` is the URL of the final card and `child_attachments:link` holds the links for the image cards at the start `[M]`. A video event ad's `object_story_spec` contains `page_id` and `video_data` with title, image URL, video ID and call to action `[M]`.

**Local ads: audience and set-up rules.** Meta's guide states `[M]`:

1. Campaign objective: `OUTCOME_AWARENESS`. Ad set optimisation goal: `REACH`. Local ads can use optimised CPM bidding to maximise reach and control frequency.
2. The ad set creation call needs `name`, `campaign_id`, `billing_event`, `targeting`, `lifetime_budget`, `bid_amount` and `end_time`.
3. `promoted_object` must include the `page_id` of the advertised business. Local ads can use only posts from that Page as the promoted object: an unpublished Page post must be created for the ad; currently linked Page posts are supported; video Page posts only work with the GET_DIRECTIONS call to action.
4. Targeting may combine `geo_locations` except countries, and all locations must be in the same country.
5. Example in the guide: a 10-mile radius around an address, excluding zip code 94040. Custom-location targeting lets you request a suggested radius that reaches enough people around the business.

**Call-to-action rules for local ads `[M]`:**

| Call to action | Rule |
|---|---|
| LEARN_MORE | Any link allowed; for all others the link must match the business's Facebook Page URL |
| GET_DIRECTIONS | Opens a map with directions to the store; the link must be the store's coordinates |
| CALL_NOW | Opens the phone dialer with the number filled in; a telephone number must be set. The number must start with a plus sign and the country code, and apart from the plus only numeric characters; it must come from the same country as the ad set's targeted locations; the ad set should not target people younger than 18; combine with a mobile targeting option so the device can place a call; with several geotargeted locations all must be in one country |
| MESSAGE_PAGE | Needs no value; opens the Messenger composer to message the Page |

**Worked example `[I]`.** A dentist's local ad in the US uses CALL_NOW with number +14155550100 (plus sign, country code 1, digits only), targets a 10-mile radius around the clinic, excludes zip 94040, targets adults aged 18 and over on mobile, and uses objective `OUTCOME_AWARENESS` with goal `REACH`. If the number were written (415) 555-0100, it would fail the format rule.

**Common mistakes.** Targeting a country in a local ad; mixing locations from two countries; using a phone number from another country; using a published post rather than an unpublished Page post (the guide states an unpublished post is needed).

Sources: F575, F576, F633, F634, F642–F646, F652–F654, F679, F717–F719, F772–F779, F800, F809–F839, F858, F859

### 2.13 Threads ads audiences

Threads is one of the apps where Meta ads can appear. The Meta page found describes set-up and creative rules for Threads ads but no Threads-only targeting options, so the audience choices are made through the placement and account rules below `[M]`.

**Which ads are delivered on Threads.**

1. The ad set's `publisher_platforms` must include both `instagram` and `threads`. To select the Threads placement `threads_stream` (the Threads Feed), the Instagram stream placement must also be added.
2. The Threads Feed placement is compatible with awareness, traffic, engagement and sales objectives.
3. If a Threads account is linked to a matching Instagram account in the Business Portfolio, or is Instagram-backed, that Instagram account must be used for the ad. The Facebook Page name does not appear on a Threads ad.
4. Threads accounts created after 29 January 2026 are not added to the Business Portfolio automatically; add them manually.
5. Some Threads Ads updates are not yet available to every advertiser.

*Why this matters for audiences.* Because Threads delivery rides on the Instagram placement, the audience you build for Instagram (2.2–2.6) is the audience that Threads ads reach `[I]`. The pages do not say whether Threads-specific audience data is used.

**Creative rules that decide whether an ad delivers on Threads.**

| Item | Rule |
|---|---|
| Formats | Image, video and carousel image |
| Caption | Up to 1,000 characters; a longer ad is created for Instagram but not delivered on Threads. 80 to 160 characters recommended. Hashtags and URLs cannot be used in the caption |
| Hashtags | At most 30 per ad |
| Image width | At least 500 px |
| Image ratio | 1.91:1 to 9:16 supported; images taller than 4:5 are cropped to 4:5 |
| Carousel image ratio | 1.91:1 to 9:16 supported; images that are not 1:1 are centre cropped to 1:1 |

The page lists a hashtag limit of 30 and also says hashtags cannot be used in the caption; it does not say where hashtags may go, which is unresolved (section 5).

Worked example `[I]`: a 1080 × 1920 image has ratio 9:16 (0.5625). It is taller than 4:5 (0.8), so it is cropped to 4:5, which at 1080 px width gives 1080 × 1350.

*Common mistakes.* A caption longer than 1,000 characters; forgetting to include Instagram in `publisher_platforms`; expecting the Page name to show.

Sources: F568, F569, F763, F781–F792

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

**Advantage+ against manual campaigns (2.2, 2.8).** One vendor's account data is the only quantitative comparison found; the other items are structure rules of thumb with no tests. The same dataset appears in two articles dated June 2025 and November 2025.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Wicked Reports (attribution vendor), June and November 2025 | Advantage+ nCAC rose from USD 257 to USD 528 between May 2024 and May 2025; manual campaigns acquired new customers more cheaply in 2025 than in 2024 | 55,661 Meta campaigns, January to May 2024 against 2025; vertical and region not stated | Meta publishes no comparable figure |
| Same | Budget share moving toward Advantage+ over manual swung 4% year over year (a swing in share, not absolute spend) | Same data | None |
| Same | Advantage+ last-click ROAS ran well above first-click ROAS over the last three months, and first-click ROAS fell sharply in May 2025 | Advantage+ campaigns only | Different attribution views of one campaign; Meta states neither |
| Same, as an opinion | Use Advantage+ for bottom-of-funnel and manual campaigns for top-of-funnel cold traffic, if the trends hold another month | Conditional on the trend | Meta recommends testing Advantage+ audience for almost all campaign types except retargeting; this differs from Meta's advice |

Sources: F305–F323; F625, F626, F734–F740, F948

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

Sources: F324, F313, F325–F336.

### 3.3 Lookalikes against broad targeting

No 2025–2026 controlled lookalike-versus-broad test was found; all lookalike arms are 2024 single-advertiser tests (3.1). Practitioner views split.

| Who and when | What they found or do | Conditions | How it relates |
|---|---|---|---|
| jetfuel.agency, late 2024 onward (agency) | Removed lookalikes from most prospecting; open audiences (broad with Advantage+ and no interest restrictions) outperformed lookalike equivalents consistently; below 20–30 purchases a month, test broad with a 1% lookalike; Advantage+ shopping needs at least 50 weekly purchase events | No figures | Opinion; the 50-a-week figure matches Meta's learning rule (01) |
| Loomer, 6 Oct 2025 | Lookalikes now force suggestions for Advantage+ campaigns with Sales, Leads or App promotion; nine performance goals expand beyond lookalikes; goals still limited to lookalikes: interactions, daily unique reach, impressions, page likes, reach, estimated ad recall lift; not seen in Meta documentation; doubts lookalikes are still needed | Observation plus opinion | Meta's pages say lookalike expansion is on by default (2.2) but not this specific list |
| AuditSocials, 12 May 2026 (AI-drafted compliance vendor) | Meta is phasing out static lookalikes through 2026; Advantage+ shopping and app accept lookalikes only as suggestions; lookalike sits under "Advanced"; author says it is not a Meta statement; suggests a 4–6 week parallel test | Vendor thresholds, no data | Unconfirmed |
| Post, undated | A vendor-linked advertiser reports USD 230,000+ in one month on seeded lookalikes and proposes a test against broad; lookalikes scaled and competed with broad | Vendor bias | Disagrees with the preceding rows |

Sources: F337–F343; F344–F346.

### 3.4 Detailed targeting changes: what practitioners observed

| Who and when | What they found or do | Conditions | How it relates |
|---|---|---|---|
| Loomer, 2025 | Exclusions left ad sets on 31 March 2025 and boosted posts on 10 June 2025 (staged) | Observation | Meta's pages give 21 January and 21 April 2025 for the API; these Ads Manager dates are not on a Meta page read |
| Social Media Today via a practitioner, 2024 | Exclusions removed from new campaigns in July 2024; existing campaigns stop 31 January 2025 | Secondhand | Not confirmed; conflicts with the Meta dates |
| Practitioner, 17 August 2025 and 15 January 2026 | An Ads Manager notice announced further removal or consolidation (reasons given: options not widely used, too granular, topics people may see as sensitive); delivery of affected ad sets stopped on 15 January 2026 | Observation | The stop date agrees with Meta's 15 January 2026; the reasons are not on a Meta page read |
| Loomer, 25 Feb 2026 | Meta dropped "before searching more widely" from the suggestion description; new text says Meta reaches people beyond any custom audience, age, gender and detailed targeting setting when likely to improve performance; the "Audience Suggestions" button was removed; he thinks Meta may remove suggestions entirely | Observation; not confirmed by Meta | Meta's Help page keeps the older wording; shows which text is current is unresolved |
| Wicked Reports (vendor) | After the removal, use custom audience exclusions (website visitors, full CRM list) in audience controls and track the share of new visits from prospecting alongside new-customer acquisition cost | Recommendation, no test | Agrees with Meta's replacement route (2.6) |
| Loomer, 2024 | In one test, under conversion optimisation the audience expands whatever detailed targeting is chosen, so he doubts the impact of interest selections | One test | Agrees with 2.6 |

Sources: F310, F347–F355, F329, F356–F358.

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

Sources: F359–F361, F313, F362, F363, F316, F364–F379.

### 3.6 Customer lists, matching and saturation

| Who and when | What they found or do | Conditions | How it relates |
|---|---|---|---|
| Journify (vendor) | Event Match Quality out of 10: below 7 leaves match potential unused, below 5 suggests a structural problem; rule of thumb: match rate above 80% solid, below 60% a meaningful share cannot be tied to a user, below 40% largely incomplete; most implementations send 2–3 identifiers, the strongest 6 or more; adding first name, surname, city and country moved one implementation from the 60s to the 80s; email matters most, phone second | Vendor scale; scale itself needs checking | Related to the match score in 2.4 (a different score) and to [02-signals](02-signals.md) |
| An agency, 10 Aug 2026 | Exclusion-only customer lists launched: locked to suppression, applied on Facebook, Instagram and Audience Network, with a confirmation step; compatible with Advantage+ shopping and Advantage+ audience; says Meta's documentation notes such audiences can exclude people a business is legally obliged not to target | Not confirmed by Meta | Agrees with Meta's exclusion-only description (2.4) |
| TrackBee, 6 July 2026 (vendor) | Saturation shows as three signals moving the wrong way together over one to two weeks: 7-day frequency up, CPM up, click-through rate down. If only one ad drops it is creative fatigue; if all ads to one audience soften while the same ads hold elsewhere it is saturation. For prospecting most advertisers keep 7-day frequency under about 2–3; browser pixels commonly miss an estimated 30–60% of sales | Rules of thumb, no test; the check path cites the retired Inspect tool | Meta gives no threshold (01); the Inspect tool is retired |
| Loomer, Pubcast, July 2026 | Fatigue is likely only with a limited audience or few creative assets; with broad delivery, detailed and lookalike inputs are almost always suggestions | Opinion | Agrees with 2.2 |

**Account structure and frequency (2.8).** Vendor articles give starting points. None shows test data.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Benly (tool vendor), January 2026 | 2–3 campaigns for startups, 5–8 for mid-market, 10–15+ for enterprise; startup at USD 1,000–10,000 a month: 2–3 campaigns with 2–4 ad sets each; at USD 5,000 a month on one product: one Advantage+ Shopping campaign for most of the budget plus one manual retargeting campaign | Opinion, not tested | Meta states no such counts |
| Benly, January 2026 | Meta cannot reliably optimise below about 50 conversions per ad set per week; move budget to consolidated campaigns over 2–4 weeks; campaign budget optimisation is the default in the Advantage+ era; name campaigns Objective_Audience_Geography_DateOrVersion | Opinion | The 50-conversion figure is not in Meta's pages read here; consolidation agrees with Meta's advice to combine similar ad sets |
| Segwise (vendor), 2026 | Maximum ad sets per campaign = weekly budget ÷ (50 × target CPA); if below 1, run one ad set. Example `[I]`: weekly budget USD 2,100, target CPA USD 30, so 50 × 30 = 1,500 and 2,100 ÷ 1,500 = 1.4, so one ad set. Keep a retargeting campaign only if it can reach about 50 results a week on its own budget | Rule of thumb; worked example by the author uses a USD 30 CPA | Not a Meta rule |
| Segwise, 2026 | Start with two campaigns, add a third only with its own job and enough budget; split by goal, CPA target or budget owner; split by product only when margin or target CPA differ; several ad sets in a scaling campaign only if each does a different job; agencies: one ad account per brand with the same template | Opinion | Not covered by Meta pages |
| Cropink (vendor blog), March 2026 | Frequency above about 3–4 may signal an audience that is too small; let an ad run 4–7 days before judging; refresh creatives every 2–3 weeks; submit ads 48 hours before launch; review usually within 24 hours but longer at peak seasons; an unnamed study says the average Facebook ad reaches 2.2% of a brand's followers organically; Auction Overlap shows losing auctions to competitors; to fix low delivery switch bid strategy to Highest Value or Lowest Cost | No test data | Meta publishes no frequency threshold (section 5); Meta says to let campaigns exit the learning phase before making changes |
| Triple Whale (vendor), February 2026 | For Add-to-Cart and Initiate Checkout events, aim for an Event Match Quality of 6 to 8 | Opinion, no sample | Event Match Quality is covered in [02-signals](02-signals.md) |
| WordStream (vendor), September 2026 | Block specific email domains or phone numbers on lead forms to limit spam leads | Lead forms with Advantage+ targeting | Not a Meta statement |

Sources: F364, F365, F380–F389; F730–F733, F872, F874, F908–F918, F940–F947, F949

### 3.7 Settings reported by practitioners that no Meta page read confirms

| Who and when | Claim | Status |
|---|---|---|
| Practitioner reports, 5–18 May 2026 | Maximum purchase-audience retention raised from 180 to 730 days on 18 May 2026, with existing purchase audiences migrated unless opted out beforehand | Not on any Meta page read; one search snippet says an account's 180-day audience did not change |
| A vendor, Q1 2026 | Advantage+ audience became the default for new Ads Manager ad sets | A Meta page says Advantage+ audience is applied automatically on new campaigns, except in Advantage+ sales campaigns (2.2), but gives no date, so the Q1 2026 timing is not confirmed; the dated Meta default is the API's, 29 May 2025 |
| A shared screenshot, April 2026 | Screens "Reach new and existing customers" (default) and "Acquire new customers"; and "Reach engaged or non-engaged audiences" | From a shared screenshot, not seen in an account |

**Special categories and policy (2.9, 2.11).** A trade publication (October 2026) summarises Meta documentation, with audits and a vendor's reported rules:

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| PPC Land, October 2026, citing developer documentation | Restricted special categories (housing, employment, credit): lookalike audiences, saved audiences, targeting expansion, bid multipliers, location exclusions and detailed-targeting exclusions are unavailable; the system blocks restricted targeting with a hard error, not a warning; age fixed at 18 to 65+ except credit ads in Europe | Secondary summary | Agrees with the list in 2.9; adds bid multipliers and the hard error |
| PPC Land, citing Jon Loomer (consultant) | Lead forms for financial and employment ads cannot ask for age, gender or location | Opinion by a third party | Not read on a Meta page |
| PPC Land | The financial products and services category was introduced on 14 January 2025, mandatory for US-based or US-targeting campaigns | Secondary | Disagrees with 2.9, which gives 7 October 2024 for the category being added, 14 January 2025 for CREDIT being deprecated and 21 January 2025 for US requirement; the dates in 2.9 stand |
| PPC Land | Political ads need identity authorisation, residence in the targeted country and a paid-for-by disclaimer | Secondary | Agrees with Meta's page |
| Academic audits cited by PPC Land | A June 2025 external evaluation (Imana and colleagues, ACM FAccT) of Meta's Variance Reduction System found racial variance below 10% in all 18 paired tests for housing ads, but reach fell 9.82% and cost per 1,000 people reached rose 12.02%; Meta's voluntary extension to employment and credit ads did not bring variance below 10%. A 2021 audit (Imana, Korolova and Heidemann) found gender skew in Facebook job ad delivery that qualifications could not explain, and none on LinkedIn | Academic studies, second-hand | Background for why category limits exist; no Meta page here cites them |
| Denote (vendor blog), March 2026 | Advertiser verification required in 38 countries (up from 12 in 2024); Account Health Score below 25 means Restricted Delivery and below 50 longer reviews (recovery up to 90 days); automated Request Review resolves about 35% of false positives within 24 hours; do not duplicate and resubmit a rejected ad (flagged as evasion); age targeting for housing, employment and credit (HEC) ads limited to 18–65+; crypto ads may not target under 25; supplement ads must carry a disclaimer in ad copy; AI-generated or substantially modified visuals or audio must carry a label at submission; run creator content as Partnership Ads; check creator whitelisting consent is no older than 90 days | Opinion, unsourced | Not confirmed by any Meta page read; treat each as unverified |

Sources: F390, F391, F366, F367, F369, F370, F392; F624, F709, F768–F770, F920–F939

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
| Post, 2025 | The control that returns an ad set to the original options is named "Switch to original audience options" | Look for it in an ad set | A Meta page gives the same label (2.2) |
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

Sources: F393–F396, F344–F346, F397–F424.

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
| Jon Loomer video "Creative Testing on Meta Ads in 2026" | Custom audiences with expansion enabled reached the targeted custom audience users less than wide-open broad targeting did (own test) | Compare the share of delivery to list members with and without expansion | Not covered by Meta pages |
| Video "Do Custom Audiences Still Work in Meta Ads 2026?" | Top-of-funnel campaigns should use strict custom audience exclusions to keep frequency below 2; retargeting of website visitors from 7–14 days is "critical"; e-commerce retargeting of 7-day visitors should keep frequency of at least 3 to 5 | Track frequency by campaign type | Meta states no frequency target |
| Video "Advantage Custom Audiences" | The system models website visitor traits from the past 30 days to reach similar users beyond lists; own tests: expanding 30-day visitors raised conversions 14% with a 5% rise in cost per lead; expanding a 2-year customer list raised conversions 41% but inflated cost per lead 37%; wait until a custom audience campaign is profitable before expansion | Run the same audience with expansion on and off | Meta says Advantage+ custom audience can go beyond the list; the 30-day modelling is not on a Meta page |
| Video "How Advantage Expansion Targeting Works" | The expansion can be toggled; Advantage detailed targeting expands only if Meta thinks it helps; Advantage lookalike expands beyond the selected percentage depending on objective | Read the toggle in the ad set | Agrees with 2.5 and 2.6 |
| Video "Inside The Ad Account: How To Do Creative Testing In 2026" | Shopify audiences beat 180-day pixel purchase audiences for customer exclusions; exclude lifetime customers using Klaviyo or Shopify audiences; dedicated retention campaigns for lapsed customers give incremental sales; on broad targeting, 65+ women and 18-year-old men in one ad set reach the right demographics | Compare exclusion sources by match rate and duplicate purchases | Meta states match rules but not which source is better |
| Video "Meta Ads Case Study: Doubling ROAS in 2 Months" | 10% lookalikes tested alongside 1% lookalikes gave top account performance (ROAS 51); retargeting 14-day visitors with small catalogue ads had USD 0.18 per click and USD 7 CPM; 2% buyer lookalikes with top-10% income zip codes gave USD 0.03 per click | Single-account results; replicate with your own account | Not supported by Meta pages |
| Video "Advantage+ Audience… 2026" | Advertisers in India can target based on income levels | Open detailed targeting in an India account | Not read on a Meta page |
| Video "How to Create Product Sets in Meta Advantage+ Catalog Ads" | International advertisers must filter product sets by country to avoid showing foreign audiences the wrong currency symbols | Check currency display per country | Not confirmed on a Meta page |
| Video "Why We Turned OFF Flexible Ads & Cost Caps in 2026" | Creating region-specific Facebook Pages lets large DTC (direct-to-consumer) brands bypass account page limits when targeting international audiences | Check page limits in an international account | Not confirmed on a Meta page |
| Video "How to Setup Facebook Catalog Ads (2025)" | Manual catalogue campaigns allow multiple ad sets with separate audiences while Advantage+ shopping campaigns do not | Create each type | Conflicts with another video (see the caution below) |
| Video "Meta Spends More Budget on Your WORST Ads?" | Frequency above 2.0 indicates middle and bottom-of-funnel targeting; below 2.0 top-of-funnel | Compare against known funnel position | Opinion; not a Meta rule |

**Caution.** The rows on custom audiences, lookalikes and expansion that end this table are creator opinions or single-account results; none is a controlled test. The conflict between two videos about multiple ad sets in Advantage+ shopping campaigns remains open.

Sources: F425–F532 (selected); F632, F667–F675, F710, F741, F762, F780, F950–F958

### 4.3 Meta's business assistant `[A]`

Answers from Meta's AI business assistant, asked on 30 November 2026 (no Help Centre page was supplied with the answers).

| Who and when | Claim | How to test it | Relation to Meta's statements |
|---|---|---|---|
| Meta AI assistant, 30 Nov 2026 | Using "Further limit" turns Advantage+ audience off for the ad set, and the audience section shows Advantage+ as off | Apply it to a copy | Meta's page describes the change; a Meta page gives the label "Switch to original audience options" (2.2) |
| Same | Account controls override campaign-level controls and suggestions; they can include or exclude countries or country groups, set a minimum age and exclude audiences | Set an account control and try to violate it in a campaign | Meta's pages support the controls applying to all campaigns but do not use the word "override" |
| Same | The website audience retention list is "typically 180" and engagement sources go to 365, then contradicts itself; Instagram 365; the website audience fills from creation with no backfill; at most five rules per website audience | Create each audience and read the dialog | Meta's developer page gives 1–180 days, prefill on by default and up to 10 rules; the assistant's statements about backfill and five rules are wrong |
| Same | The 22.6% result came from 15 worldwide A/B tests between April and June 2024 | None | Meta's page describes one advertiser test |
| Same | Detailed-targeting consolidation began on 23 June 2025, with older campaigns running to 15 January 2026 and Advantage+ detailed targeting not expected to be affected | Compare with ad set notices | The end date agrees with Meta; the start is 8 October 2025 in Meta's changelog |
| Same | Affected ad sets: Campaigns page, warning banner, "See affected ad sets", then edit selections | Observe on an affected account | Not seen on the account used for this module |
| Same | "Acquire new customers" has the advertiser choose existing-customer custom audiences to exclude; Meta then applies extra treatments that raise reach to new people; the smaller audience may raise cost per result | Set it and read the exclusions it lists | Contradicts the claim of an automatic purchaser exclusion (3.5); unresolved |
| Same | Minimum age is 13; more identifiers and correct mapping raise the match rate; lookalikes up to 500 per source and several per ad set; Advantage+ lookalike expands beyond the chosen percentage; "Only exclusions" lists cannot target or seed lookalikes | — | Agrees with Meta (2.3–2.5) |
| Same | Under broad targeting, location, age and gender limits still apply and only the interest part expands | Compare with an ad set where age is a suggestion | True of Advantage+ detailed targeting; not true of Advantage+ audience where age and gender are suggestions (2.2, 2.6) |
| Same | European privacy rule alignment may affect EU campaigns that use lookalikes | None found | A Meta page says European privacy alignment may affect campaigns targeting the European Region; it does not name lookalikes (2.5) |

Sources: F533–F567 (selected).

## 5. What is not known

**Not published by Meta (as far as the pages read show)**

- How much of an Advantage+ ad set's spend goes to people matching your suggestions compared with people beyond them. Meta says only that matching people come first.
- Any measured effect of audience controls, account-level controls or exclusions on CPM or cost per result. For audience size, Meta's ad targeting page says delivery works best at 2 to 10 million people and that interest targeting needs at least 2 million, without naming the measure (2.8); other size advice is "several hundred people" for website audiences, and one Meta page for tailored campaigns suggests an audience of at least 1 million people, see [03-campaign-structure](03-campaign-structure.md).
- A similarity formula for lookalikes, and the value weighting for value-based lookalikes.
- Numeric thresholds for audience saturation, frequency and overlap; the numbers in circulation are vendor and creator rules of thumb (section 3).
- Test conditions, dates or method for Meta's claims of 14.8%, 9.7% and 7.2% lower cost per result with Advantage+ audience, and for the 22.6% figure.
- How language is applied when a person's app language and ad language differ.
- Match-rate benchmarks for customer lists with disclosed data (only a vendor scale), and the rounding rule behind the match score's half-point steps.
- Which detailed-targeting options were consolidated on 6 January 2026 (the list of affected options was not read).
- Which Advantage+ audience settings a saved audience chosen in the search bar becomes (control or suggestion), and whether the 2 to 10 million band and the 2 million interest-targeting minimum apply to Advantage+ audience ad sets, whose estimate is not reliable.
- The cost-per-result recommendation before publishing "may not yet be available to every advertiser"; no page says who has it or what the recommendations contain beyond broadening the audience and combining ad sets.
- Leads Centre audiences: the retention window, the refresh rate and whether the lead threshold (more than 20 leads) applies per portfolio or per account.
- Whether special ad audiences created before 25 August 2022 still deliver, and until when.
- Threads: no Meta page found describes Threads-specific audience targeting; the pages list a limit of 30 hashtags per ad but also say hashtags cannot be used in the caption, and do not say where hashtags may go.
- Event and local ads: the optimisation goal for on-Facebook ticket ads is not given in the pages found.
- Topic exclusions and content-type exclusions: the regions and the end of the rollout are not stated.

**Conflicts that Meta's own pages leave open**

- *Maximum retention.* Instagram and Page engagement: 365 days (Help Centre) against 730 (developer page); Shopping: 180 against 365; website: 1–180 days for the audience field, while the rule syntax allows up to 365 at rule level. Video engagement: no maximum stated. Check the live creation dialog.
- *Age and gender expansion.* They are suggestions under Advantage+ audience and fences under the original options; whether an ad set that has used "Further limit your audience" or "Switch to original audience options" still counts as Advantage+ is not stated. Meta's page says unticking "Use as a suggestion" for age only makes age a hard limit.
- *Suggestion wording.* The Help page says matching people come first and others when likely to help; a practitioner observed new wording on 25 February 2026 that adds reach beyond any custom audience, age, gender and detailed targeting. Which text is current was not settled.
- *Location expansion.* The Help rule is that nothing is delivered beyond chosen locations unless "Reach more people likely to respond" is ticked; the API has had a location-expansion field since v22.0 (21 January 2025). The default in new ad sets was not observed.
- *Advantage+ app campaigns.* One Help page says no custom audience selection at creation; another says a custom audience created inside the campaign can be used only as a suggestion.
- *Special ad categories.* The customer-list restriction (announced for March 2025, then described as "will not proceed" and its certification field cancelled in v23.0); and the financial-products category, which is required from 21 January 2025 ("Credit" was deprecated on 14 January 2025); a trade article gives 14 January 2025 for the category itself, which is not reconciled (3.7).
- *Lookalike location.* From v27.0 (4 November 2026) a lookalike takes the ad set's location; other API versions follow about 90 days later, date to be confirmed; one search snippet gave 1 September 2026, unconfirmed.
- *Lookalike size range.* Meta's Leads Centre help page says 1 to 10 percent; section 2.5 gives 1% to 20%. The pages do not explain the difference.

**Waiting for verification**

- The Ads Manager audience creation dialogs, the source grouping in the custom audience dialog, the current Advantage+ audience section and the labels "Switch to original audience options" (on a Meta page, 2.2, but not seen in the interface), "Reach new and existing customers" and "Acquire new customers": the observed account was restricted and creation was disabled on 30 November 2026.
- Practitioner reports that purchase-based audiences can run to 730 days from 18 May 2026 (and that existing audiences were migrated), that "Acquire new customers" adds an automatic exclusion of purchasers from conversion data, that lookalikes are forced into suggestions for some goals, that lookalikes are being phased out, that Advantage+ audience became the Ads Manager default in the first quarter of 2026 (a Meta page says it is applied automatically on new campaigns, 2.2, but gives no date), and that Meta describes an audience in words and generates detailed targeting options (observed March 2026). Apart from the default itself, none is on a Meta page read.
- Meta's own Help Centre statement on the "Acquire new customers" lifecycle option.
- The full v26.0 changelog entry on the explicit `advantage_audience` flag (a Meta page gives the default rule, 2.2); the Help page on Advantage+ detailed targeting defaults by objective; the Meta page on the lookalike location change (redirected, unread).
- What Meta means by European "privacy alignment" for lookalikes: one Meta page says campaigns targeting the European Region may be affected but does not name lookalikes; only a Meta AI answer names lower estimated size and higher costs (2.5).
- Placement and brand-safety screens in Ads Manager (developer pages only).
- No Meta page confirms a 180-day default exclusion window for Advantage+ app campaigns for Adjust or Singular users; Meta's page says 90 days.

**Evidence gaps**

- No independent, controlled comparison of Advantage+ audience, lookalikes, broad targeting and retargeting for 2025–2026; all lookalike arms are 2024 single-advertiser tests.
- No retargeting-only holdout with a published result: the vendor geo tests cover all of Meta.
- No measured effect of auction overlap on cost beyond Meta's description, and no data on frequency and saturation by audience size.
- No evidence that Advantage+ audience performs better or worse for lagged incremental return beyond the vendor data set and single accounts.
- The vendor figures (Wicked Reports nCAC, Benly, Segwise, Cropink, Denote) have no stated vertical, region or method; Denote's claims about verification countries, Account Health Score tiers and HEC rules have no Meta source.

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

**11.** You edit an old campaign and want a hard age limit but still want Advantage+ audience. What does unticking "Use as a suggestion" for age do, and which control turns Advantage+ audience off?
*Answer:* Unticking it only turns age from a hint into a hard limit; it does not turn Advantage+ audience off. To return to the original setup, select "Switch to original audience options". `[M]`

**12.** Your Page was deleted. What happens to audiences built on it?
*Answer:* New ad sets cannot be created with them. This covers engagement custom audiences, associated lookalikes, special ad audiences and saved audiences built on them. `[M]`

**13.** Why should you validate an interest by its ID and not by its name in the API?
*Answer:* Interest names can change at any time, so validating by name can fail. Validate with the ID list (`interest_fbid_list`). `[M]`

**14.** An interest-targeted ad set shows an estimated audience of 800,000. What does Meta's guidance suggest?
*Answer:* Meta says delivery works best at 2 to 10 million people, and interest targeting should be used only at 2 million or more. Widen the interest list or location instead of adding more interests. The band is for original-audience ad sets, not Advantage+ audience ad sets. `[M]` `[I]`

**15.** What is a special ad audience, and can you still create one?
*Answer:* It was an audience made from a source audience for campaigns in a special ad category. New ones can no longer be created since 25 August 2022. `[M]`

**16.** What rules decide whether a Threads ad delivers?
*Answer:* The ad set's `publisher_platforms` must include both `instagram` and `threads`, and the Instagram stream placement must also be added to select the Threads Feed. A caption over 1,000 characters is created for Instagram but not delivered on Threads. `[M]`

## 7. Connects to

- [01-system-model](01-system-model.md): the eligibility stage that audience settings control; overlap, saturation and the learning arithmetic that limit how many audiences an account can feed.
- [02-signals](02-signals.md): Pixel, Conversions API and match quality supply the website, app and offline audiences and the list match; weak signals make weak audiences.
- [03-campaign-structure](03-campaign-structure.md): which campaigns are Advantage+, where audience segments and placements are set, the retired existing-customer budget cap.
- [04-bidding-budget](04-bidding-budget.md): value rules (bids by segment or placement) and the budget needed to feed the audiences you build.
- [06-creative](06-creative.md): with audiences loosened, creative carries more of the targeting work; creative-versus-audience fatigue and the creative audience pairing field.
- [07-catalog-commerce](07-catalog-commerce.md): catalogue audiences, exclusion windows for catalogue ads.
- [10-measurement](10-measurement.md): incrementality, holdouts, the audience-segment breakdown, why customers who would have bought anyway inflate reported results.
- [13-policy-privacy](13-policy-privacy.md): special ad categories, flagged audiences, data-source restrictions, Limited Data Use, circumvention rules.
- [14-glossary](14-glossary.md): definitions of special ad audience, topic exclusion and local ads.
- [11-diagnostics](11-diagnostics.md) and [12-playbooks](12-playbooks.md): diagnosing a stalled ad set from audience size, exclusions and overlap; applying the tests in section 4.

## 8. Changelog

What changed in this module after its first check, newest first. A statement the module no longer makes is listed with what replaced it, the date of the page reading that replaced it and its source (F numbers are resolved in `research/source-maps/05-audiences.json`).

### 2026-12-05: later platform pages

**Statements replaced**

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| 2.2, 4.1, 4.3, 5 | The label "Switch to original audience options" came from one 2025 social post `[S]`; no Meta page was read and the current label was not observed | Meta's page "Meta Advantage+ audience" gives the label `[M]`; it was still not seen in the interface | F586 |
| 2.2 (API view), 5 | The body of the v26.0 entry on the explicit `advantage_audience` flag was not read; the exact rule was not known | A Meta page states the default (1 when age, gender, custom audience inclusion and detailed targeting inclusion are default or omitted) and that other setups error unless the flag is explicit; the full changelog entry is still unread | Meta developer page (link in 2.2) |
| 2.2, 3.7, 5 | Advantage+ audience as the Ads Manager default (vendor, Q1 2026) was not on any Meta page | A Meta page says Advantage+ audience is applied automatically on new campaigns when available, except in Advantage+ sales campaigns, and on campaigns duplicated with recommended settings; it gives no date `[M]` | F585, F588 |
| 2.5, 4.3, 5 | European privacy alignment for lookalikes came from one AI answer only; no Meta page was read | One Meta page says European privacy alignment may affect campaigns targeting the European Region; it does not name lookalikes `[M]` | F581 |
| 2.9, 5 | The scope of the special ad category rules was unclear (US only, US plus Canada, or US, Canada and certain European countries) | A Meta Help Centre page says that for advertisers in the US or US territories, and for those showing ads to the US, Canada and certain European countries, age, gender, ZIP or postcode, audience exclusions, lookalikes, saved audiences and some interests are limited or unavailable `[M]` | Meta Help Centre page (link in 2.9) |
| 5 (not published by Meta) | No minimum audience size for delivery beyond "several hundred people" for website audiences and one page for tailored campaigns | Meta's ad targeting page says delivery works best at 2 to 10 million people and that interest targeting needs at least 2 million `[M]` | F584, F677 |

**Added**

The table lists dated changes first, then changes Meta's pages show without a date. "Not dated" means no page found gives a start date; read it as "true as of December 2026".

| Date | What changed | Where it matters (section) | Tag |
|---|---|---|---|
| 25 August 2022 | New **special ad audiences** (a type of audience once offered for housing, jobs and credit ads) can no longer be created. They are explained in 2.5 and 2.9 | 2.5, 2.9 | `[M]` |
| 29 January 2026 | Threads accounts created after this date are not linked to the Business Portfolio automatically; they must be added by hand | 2.13 | `[M]` |
| March 2026 (reported) | A vendor article says an enforcement update made ad review judge the implied meaning of ad copy, not only its literal words. No Meta page found says this | 2.9, 2.11 | `[P]` |
| 6 October 2026 | Meta reminded API users to select the category `ISSUES_ELECTIONS_POLITICS` so the required disclaimer is added to political ads (as reported by a trade publication) | 2.9 | `[P]` |
| 27 October to 3 November 2026 | Meta told API developers it would block new US political ads in this window (as reported by a trade publication) | 2.9, 2.11 | `[P]` |
| Not dated | The "Switch to original audience options" control is now documented by Meta; unticking "Use as a suggestion" for age only makes age a hard limit | 2.2 | `[M]` |
| Not dated | Ads Manager can predict a high cost per result before you publish and show recommendations | 2.2 | `[M]` |
| Not dated | Meta now states that European privacy alignment may affect campaigns that target people in the European Region | 2.5, 2.8 | `[M]` |
| Not dated | Topic exclusions for Facebook in-stream reels and Facebook Reels ads are rolling out gradually in specific regions; content-type exclusions are also introduced gradually | 2.10, 2.11 | `[M]` |
| Not dated | Audiences built on a deleted Facebook Page cannot be used in new ad sets | 2.4, 2.5 | `[M]` |
| Not dated | API: ad sets with a DEPRECATING target are rejected on update unless the target is removed; targets marked NON-DELIVERABLE-IN-EXCLUSION cannot be used as exclusions; METRO_AREA geographic targeting is not yet available | 2.6 | `[M]` |
| Not dated | Threads ads: image ratios from 1.91:1 to 9:16 are supported for images and for carousels; some Threads updates are not yet available to every advertiser | 2.13 | `[M]` |

Sources: F568–F570, F578, F580–F583, F610, F611, F761, F763, F765–F767, F770, F771
