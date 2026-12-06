# 05 — Audiences: December 2026 update

Verified on: 2026-12-05 · Supplement to [05 — Audiences](05-audiences.md) (verified 2026-12-01) · Tags: see [README](README.md#evidence-tags)

**How to use this supplement:** read it after the module, or jump from a module section to the section with the same number here. It lists only what is new, changed or better supported since the module was verified.

## Summary of changes

- Section 2.2: Meta's own page now gives the label for turning Advantage+ audience off, "Switch to original audience options". Unticking "Use as a suggestion" for age only makes age a hard limit; it does not turn Advantage+ audience off. `[M]`
- Section 2.2: on a new campaign, or a duplicate made with recommended settings, Advantage+ audience is applied automatically when available, except in an Advantage+ sales campaign. `[M]`
- Section 2.2: Ads Manager can predict a high cost per result before you publish (when it may be twice your past results) and show recommendations, such as broadening the audience or combining similar ad sets. `[M]`
- Section 2.4: audiences can now be created in the Leads Centre once you have generated more than 20 leads with Meta technologies. `[M]`
- Section 2.4: new ad sets cannot use audiences based on a deleted Facebook Page, including engagement, lookalike and saved audiences built on it. `[M]`
- Section 2.5: permissions needed to create a lookalike are listed by source type, and special ad audiences can no longer be created since 25 August 2022. `[M]`
- Section 2.6: new API rules for targeting search, including validating interests by ID, plus the rule that NON-DELIVERABLE-IN-EXCLUSION targets cannot be used as exclusions. `[M]`
- Section 2.8: Meta's guidance is a delivery audience of 2 to 10 million people, and at least 2 million for interest targeting. `[M]`
- Section 2.9: new rules for prescription drugs, online gambling and games, and social issue, election and political ads. `[M]`
- Section 2.11: topic exclusions (Gaming, News, Politics, Religion and spirituality) are rolling out gradually for Facebook in-stream reels and Facebook Reels ads. `[M]`
- New section 2.12: audiences, set-up and call-to-action rules for event ads and local ads. `[M]`
- New section 2.13: Threads ads, which ride on the Instagram placement, with creative rules that decide delivery. `[M]`

### New terms

- [**special ad audience**](14-glossary.md#special-ad-audience): an audience made from a source audience for ads in a special ad category; new ones can no longer be created since 25 August 2022. `[M]`
- [**topic exclusion**](14-glossary.md#topic-exclusion): a setting that keeps your ads from appearing next to organic (non-paid) content on a topic: Gaming, News, Politics, and Religion and spirituality. `[M]`
- [**local ads**](14-glossary.md#local-ads): ads that promote a physical business to people near it, targeting a radius around a location. `[M]`

## What changed, section by section

### 0 Changes since 1 December 2026
**Module section:** [05 — Audiences, sections 2.2–2.11](05-audiences.md) · **What changed:** one label resolved, several new rules and features, two new sections (2.12, 2.13)

The table lists dated changes first, then changes Meta's pages show without a date. "Not dated" means no page found gives a start date; read it as "true as of December 2026".

| Date | What changed | Where it matters (module section) | Tag |
|---|---|---|---|
| 25 August 2022 | New **special ad audiences** (a type of audience once offered for housing, jobs and credit ads) can no longer be created. The module did not mention them; they are explained in 2.9 below | 2.5, 2.9 | `[M]` |
| 29 January 2026 | Threads accounts created after this date are not linked to the Business Portfolio automatically; they must be added by hand | 2.13 (new) | `[M]` |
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

Sources: F1–F3, F11, F13–F16, F43–F44, F196, F198–F200, F203–F204, F194

### 2.2 Advantage+ audience
**Module section:** [05 — Audiences, section 2.2](05-audiences.md) · **What changed:** label confirmed, new rules for turning it on, new cost recommendations, more detail for app campaigns

The module describes the control that returns an ad set to the original options, but says its current label was seen only in a 2025 social post and was never observed. That gap is now closed.

#### The official label for turning Advantage+ audience off
**Module says:** the label was "Switch to original audience options" in one social post `[S]`, and whether an ad set that has used "Further limit" still counts as Advantage+ is not stated.
**True now:** Meta's page "Meta Advantage+ audience" gives the label itself: to turn Advantage+ audience off on a new campaign, select **Switch to original audience options** `[M]`. A different Meta page explains what the age tick box does: unticking "Use as a suggestion" for age under "Further limit the reach of your ads" only turns age from a hint into a hard limit; it does not turn Advantage+ audience off `[M]`.
**What to do differently:** a creator video says that disabling the age suggestion turns Advantage+ audience off in lead campaigns `[S]`. Meta's pages disagree, so do not rely on it: use "Switch to original audience options" when you want the original audience setup, and use the age tick box only when you want a hard age limit.

#### When Advantage+ audience is switched on for you
This is new. Meta's page says that on a new campaign Advantage+ audience is applied automatically when it is available, except in an Advantage+ sales campaign `[M]`. Duplicating a campaign with recommended settings also applies it automatically, again except with the Advantage+ sales objective `[M]`. If you edit or duplicate a campaign and it is off, select **Switch to Advantage+ audience** under Audience to turn it on `[M]`. The module covered the API default (flag value 1 for new ad sets from v23.0); this is the Ads Manager side of the same default.

*Why it matters.* If you duplicate an old campaign to reuse its targeting, check the Audience section afterwards: the copy may have been given Advantage+ audience, which turns your old inputs into suggestions `[I]` (module 2.2).

#### A saved audience chosen in the search bar
Meta says that when you pick a saved audience in the audience search bar, its settings are applied either as audience controls or as an audience suggestion `[M]`. Which of the two a given setting becomes is not stated. This matters because a control is a hard limit and a suggestion is only a hint (module 2.2): check each applied setting in the ad set before you publish.

#### Recommendations that appear before you publish (new)
Ads Manager can now warn you before publishing that your cost per result is likely to be high. Meta states `[M]`:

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

#### Meta's cost claim: extra conditions
The module already gives Meta's 14.8%, 9.7% and 7.2% figures and says no method was published. One Meta page adds a condition the module lacks: it reports a **14.8% median cost-per-acquisition improvement at 99.9% confidence for campaigns using upper funnel optimisation goals** `[M]`. That is the same number described with a goal type and a confidence level; the sample, dates and comparison group are still not given.

#### Advantage+ app campaigns: additions
The module lists the targeting limits. New or more exact items `[M]`:

- Automatic 90-day exclusion window: people who installed or opened the app in the last 90 days are not shown ads. A trade publication reports a 180-day default for users of two measurement partners (Adjust and Singular); no Meta page confirms the 180 days `[P]`.
- No limit on how many Advantage+ app campaigns you can create.
- Reporting breakdowns include age, gender, country, platform and placement, plus impression device and platform-and-device. Designated market area (DMA) breakdowns exist only for campaigns that target Android devices.
- Delivery information differs by campaign type: Android and non-SKAN campaigns show reach, impressions, clicks, results and spend; SKAN campaigns (Apple's privacy-limited attribution) show reach, impressions, clicks and spend, with no results figure listed.

Meta also states that "end-to-end" Advantage+ campaign solutions exist only for sales, app promotion and leads objectives `[M]`, and that Meta's wrongful-discrimination standards still apply when Advantage+ detailed targeting is used `[M]`.

*Common mistakes.* Expecting a 180-day exclusion because a measurement partner's article says so; reading a "no results" SKAN column as zero results.

Sources: F10, F17–F21, F28–F32, F36, F34, F43–F50, F64, F274, F278, F280–F281, F305–F315, F331–F333, F28

### 2.4 Custom audiences
**Module section:** [05 — Audiences, section 2.4](05-audiences.md) · **What changed:** new feature (Leads Centre audiences), new rule (deleted Pages), more detail for event audiences

The module lists every custom audience type, retention windows, customer-list rules and match score. Most of Meta's newer wording confirms it (the 30-day "Outdated" status, the "Update list" fix, the match score out of 10, the 100-person lookalike source, Advantage+ custom audience going beyond the chosen list). Only what is missing is added here.

#### Audiences built in the Leads Centre (new)
**What it is.** The **Leads Centre** is a page reached from Meta Business Suite for the leads you have generated using Meta technologies `[M]`. Meta says audiences can be created there `[M]`.

**Requirements and path `[M]`.**

1. You need a business portfolio before you can create audiences here.
2. The audiences feature becomes available once you have generated more than 20 leads using Meta technologies.
3. Open the Leads Centre from the menu in Meta Business Suite, or from All tools under "Engage audience".
4. Choose "Create custom audience" from the Audiences drop-down menu in the Leads Centre.
5. Name the group, or select one from "Recommended groups" instead of naming a new one. Adding other leads to the group is optional. Click Create to finish.
6. Saved audiences are viewed from the same drop-down with "View saved audiences".

**Why it matters.** It gives a route to an audience for businesses that collect leads through forms and may not use the customer-list upload described in the module. The pages do not say how often the audience refreshes or what retention window applies; see the unknown list.

#### Audiences based on a deleted Facebook Page (new rule)
Meta states that new ad sets cannot be created with audiences based on a deleted Facebook Page `[M]`. The restriction also covers engagement custom audiences, associated lookalikes, special ad audiences and saved audiences built on them `[M]`. Practical effect: if a Page is deleted or merged away, every audience derived from it stops being usable in new ad sets, so keep the Page, or rebuild the audience from another source before the Page goes.

#### Event audiences (more detail)
The module lists "Events" as a type (people who responded to Facebook Events, up to 365 days). Meta's event pages add `[M]`:

- Two ways to use it: include people who responded to events or expressed interest in buying tickets, or exclude them.
- One type is people who responded **Going** only.
- You can build a custom audience from past attendees, or upload a list of past ticket buyers in Ads Manager, to reach people who may not have seen the current event.
- Excluding people who already responded reaches a new audience unfamiliar with the event.
- The audience page notes that a new audience appears in your list of All audiences.

How these audiences are used in an event ad is in 2.12.

#### Other small additions
- Audience options are limited when an audience includes people under 18 (or older in some countries) `[M]`.
- If you cannot delete an audience in Audience Manager, Meta says to request deletion through the Help form, selecting your ad account `[M]`.

*Common mistakes.* Expecting the Leads Centre audience option before 20 leads exist; building event audiences on a Page that may later be deleted.

Sources: F74–F79, F84, F85–F87, F93–F96, F125, F132–F133, F162, F336–F339

### 2.5 Lookalike audiences
**Module section:** [05 — Audiences, section 2.5](05-audiences.md) · **What changed:** new rules (permissions, preview, special ad audiences), a size range that differs by page, and an official statement on European privacy

The module covers requirements, the ratio, build time, value-based lookalikes and the v27.0 location change. Meta's wording confirms the 100-person minimum, 500 lookalikes per source, source exclusion, no saved-audience sources, "Audience not created" for small sources and the up-to-three-day Populating status. Items not in the module:

#### Permissions required to create a lookalike (new)
Meta lists who may create one `[M]`:

| Source | Permission needed |
|---|---|
| A custom audience | Admin or advertiser permission on the ad account |
| A Page or a Meta pixel | Admin permission for that Page or pixel |
| An app | Administrator or developer of that app |

If the option is missing or fails, check your role on the source (the account, Page, pixel or app) before assuming the source is too small.

#### Creation steps in the interface, and one size-range difference
Meta's Help pages describe the steps `[M]`: on the Audiences page choose Lookalike Audience from the Create audience drop-down; choose the source; pick the audience size with a slider; use Advanced options to create a set of lookalikes at once; **Preview** shows the new lookalike before you create it; a value-based lookalike needs its source to be Ready first and the source must be a custom audience you created that has a value column.

One page, written for creating a lookalike in the Leads Centre, says you choose an audience size range of **1 to 10 percent**, and that a 1% lookalike contains the people most similar to the source `[M]`. The module gives a range of 1% to 20% (steps of 0.01). The pages do not explain the difference. One possible explanation is that the Leads Centre flow offers a smaller range `[I]`; no page says so. If you create lookalikes in a Leads Centre flow, read the range the dialog offers.

#### Advantage+ lookalike in practice
A creator video says Advantage+ (Advantage) lookalike expands reach beyond the selected percentage, depending on campaign objective `[S]`, which agrees with the module's description of Advantage+ lookalike.

#### Special ad audiences (now history)
A **[special ad audience](14-glossary.md#special-ad-audience)** was an audience made for ads in a special ad category, created from a source audience `[M]`. Meta's help page states `[M]`:

- It could be created only during campaign creation in Ads Manager (from the Create New drop-down in the Custom Audience subsection of an ad set), never in Audience Manager, and only for campaigns in a special ad category.
- Campaigns using one had to comply with Meta's Discriminatory Practices Policy.
- The source could shrink because it may not include some iOS 14 users, which could reduce accuracy.
- From 25 August 2022, new special ad audiences can no longer be created.

Special ad audiences that were built on a deleted Page fall under the deleted-Page rule in 2.4 `[M]`.

#### Europe
The module reports, from an AI answer only, that European privacy-rule alignment may affect EU campaigns that use lookalikes, and that no Meta page was found. One Meta page now says ongoing changes to align with European privacy rules may affect campaigns targeting people in the European Region `[M]`. It does not name lookalikes. A Meta AI answer says campaigns needing more personalised targeting in the EU, EEA and Switzerland may see a lower estimated audience size and higher cost per result and CPM `[A]`. Treat the second statement as a hypothesis.

#### Where lookalikes can and cannot be used
Meta says custom or lookalike audiences can be used for targeting in awareness, traffic, engagement, sales, app promotion and leads campaigns `[M]`. Lookalikes are limited or unavailable for some ads about financial products and services, employment or housing `[M]`.

*Common mistakes.* Trying to create a lookalike from a Page you do not administer; building a value-based lookalike before the source finishes populating.

Sources: F13, F72, F80–F82, F111–F112, F114–F122, F124, F126–F131, F132–F133, F134–F135, F137–F140, F141, F185–F186, F293, F325

### 2.6 Detailed targeting
**Module section:** [05 — Audiences, section 2.6](05-audiences.md) · **What changed:** new API detail (targeting search rules, deprecation behaviour, exclusion rule)

The module describes how detailed targeting works, the dated removals and the NORMAL / NON-DELIVERABLE / DEPRECATING labels. The following is new.

#### Changes to the deprecation labels
- **DEPRECATING.** The module says existing ad sets keep delivering but cannot be duplicated and updates are rejected unless the term is removed. Meta's page adds that a DEPRECATING target cannot be used to create or update ad sets, and that an ad set with one is rejected on update unless the target is removed `[M]`.
- **NON-DELIVERABLE-IN-EXCLUSION.** The module lists this label. Meta's page states the rule: such targets cannot be used in targeting exclusions `[M]`. Practical effect: an exclusion list that works for one term can fail for another; fix by removing that term.
- To check the current or planned status of a targeting object, use the `targeting_option_list` parameter `[M]`.

#### Searching for options in the API (new)
Meta's Targeting Search reference adds these rules `[M]`:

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

#### Default audience choice and related notes
Meta says the default audience selection in Ads Manager is the option for new customers with specific interests or from a specific location `[M]`. Meta's lookalike help says demographics, interests and behaviours of the source audience are used to find similar people `[M]`.

#### Creator video
A video says Advantage detailed targeting expands reach beyond targeted interests only if Meta believes it improves results `[S]`; this matches the module and Meta.

*Common mistakes.* Validating interests by name; assuming a city can always be targeted by region; expecting METRO_AREA to work.

Sources: F3–F7, F109, F144–F149, F153–F154, F226–F237, F238–F241, F161

### 2.8 Audience size, saturation, frequency and overlap
**Module section:** [05 — Audiences, section 2.8](05-audiences.md) · **What changed:** new size guidance and new practitioner data (Advantage+ against manual)

The module says Meta publishes no numeric threshold for audience size, and gives only per-audience-type minimum sizes. Meta's ad targeting page now gives two numbers.

#### Meta's size guidance for delivery
**Module says:** Meta publishes no numeric threshold for overlap, saturation or frequency; audience-size rules are per audience type.
**True now, for audience size:** Meta's ad targeting page says delivery works best when the audience is between **2 and 10 million people** `[M]`. It also says to use interest targeting only when the audience is at least **2 million** people `[M]`. No Meta page found supports a figure of 1,000 active users as the minimum for best delivery.
**Conditions:** the pages state the figures without naming the measure; they most likely refer to the estimated audience size shown in Ads Manager `[I]`. The module explains why that estimate is not reliable once Advantage+ products expand the audience: Meta says the estimate then does not show the total of matching Accounts Centre accounts `[M]`. So apply the 2 to 10 million band to original-audience ad sets, not to Advantage+ audience ad sets.
**Worked example** `[I]`: an interest-targeted ad set shows an estimate of 800,000. Under Meta's wording it is below 2 million, so Meta's guidance points to widening the interest list or location, not to adding more interests.
The audience meter in Ads Manager shows whether the audience is too specific, too broad or just right `[M]`; the module refers to it as the gauge.

#### European privacy changes
Meta says ongoing changes to align with European privacy rules may affect campaigns targeting people in the European Region `[M]`. A Meta AI answer says the effect may be a lower estimated audience size and higher cost per result and CPM for EU, EEA and Swiss campaigns that need more personalised targeting `[A]`. Only the first statement is official.

#### Deleting audiences
If an audience cannot be deleted in Audience Manager, Meta says to request deletion through the Help form, selecting the ad account `[M]`.

Sources: F14, F17, F110–F111, F141, F162, F273

### 2.9 Special ad category limits
**Module section:** [05 — Audiences, section 2.9](05-audiences.md) · **What changed:** new rules (prescription drugs, gambling, social issue authorisation, special ad audiences) and more evidence

The module covers the category list, what is removed from targeting, `tune_for_category` and customer lists. The new sources add Meta's rules for three more kinds of regulated advertising and for **special ad audiences**.

#### Special ad audiences (history)
A **[special ad audience](14-glossary.md#special-ad-audience)** was created only for campaigns that are part of a special ad category `[M]`. In an ad set it was created from the Create New drop-down in the Custom Audience subsection `[M]`. Campaigns using one had to comply with Meta's Discriminatory Practices Policy `[M]`. The source could shrink because it may not include some iOS 14 users, which can affect accuracy `[M]`. Since 25 August 2022 new ones cannot be created `[M]`. Why this matters now: an old campaign may still show the term; the module's lookalike advice for special categories (lookalikes limited or unavailable) is the current rule.

#### Prescription drugs (new)
Meta's policy page says `[M]`:

- Promoting prescription drugs is not allowed without authorisation from Meta. Ads that only educate, advocate or give public service announcements about prescription drugs need no authorisation. Ads that promote telehealth services generally need none.
- Authorisation is open only to online pharmacies, telehealth providers and pharmaceutical manufacturers. Requirements vary by business type. There are two application routes: Meta's internal review, or the LegitScript process. Authorisation can be shared across ad accounts.
- Authorised ads may only target people in eligible countries (United States, Canada or New Zealand), only in the countries where the advertiser is certified, and only people aged 18 or older. The advertiser must comply with all other policies; the list of allowed examples is not exhaustive.

*Decision it drives.* Check three things before targeting: the country list, the certification countries and a minimum age of 18.

#### Online gambling and games (new)
Meta's gambling page says `[M]`:

- Authorisation is requested in the Authorisations and verifications tab in Meta Business Suite. Advertisers must also declare their intent to advertise there, before targeting a jurisdiction for the first time. A list of unsupported markets is on the Online gambling and games transparency page.
- Meta does not allow targeting of online gambling and games ads to people under 18.
- Social casino and free-to-play game ads need no prior authorisation if conditions are met: no chance to win money, coins, gifts or anything of monetary value; no targeting of people under 18; no targeting of prohibited countries (the list is on the transparency page).

#### Social issue, election and political ads: authorisation details (new)
The module says these ads end in the EU (6 October 2025). Meta's page adds `[M]`:

- Advertisers cannot create or edit such ads in the EU; selected advertisers and intergovernmental organisations can run social issue ads that target several countries.
- Authorisation is only for advertisers who live in and are located in the targeted country when they run ads. Authorisation documents must be issued by the advertiser's local country or state; in selected countries a notarised form is accepted.
- Ads need a disclaimer naming the entity that paid. An ad without one is paused, disapproved and added to the Ad Library until authorisation is complete. All such ads go into the Ad Library, even before authorisation.
- Qualifying charitable and humanitarian organisations can run specific social issue ads in the UK and US.
- Several placements, including Messenger, WhatsApp, right-hand column, Marketplace and search, do not support these ads. Dynamic product ads and boosted ambient live video are the only unsupported formats.

A trade publication adds dates and API details `[P]`: Meta reminded API users on 6 October 2026 to select `ISSUES_ELECTIONS_POLITICS` to get the disclaimer; Meta told developers it would block new US political ads from 27 October to 3 November 2026; and since 9 January 2024 political ads with digitally created or altered content carry the ad-level value `POLITICAL_WITH_DIGITALLY_CREATED_MEDIA`.

#### Declaration in the API: history (as reported)
The module says every API campaign must send `special_ad_categories`. A trade publication, quoting developer documentation, adds that this has been required since 31 March 2020 even if the value is NONE; that `special_ad_category_country` takes two-letter country codes and is required whenever a category is set; and that the requirement began in the US on 4 December 2019, reaching Canada on 3 December 2020 and parts of Europe on 7 December 2021 `[P]`. Ads that belong in a category but were not declared can be rejected `[P]`.

#### Location in restricted categories
The same publication says that in housing, employment and credit categories location targeting must cover at least a 15-mile radius around any chosen point, which rules out ZIP-code targeting `[P]`. The module says postcode and tight location options are "limited or unavailable" without a number; this supplies a number but only from a secondary source.

Sources: F13, F16, F175–F194, F282–F290, F294–F304, F316–F322, F185–F188

### 2.11 Timeline of audience changes
**Module section:** [05 — Audiences, section 2.11](05-audiences.md) · **What changed:** new rows

Rows to add to the module's table. Rows marked `[P]` come from articles that cite no Meta page.

| Date | Change | Where explained | Tag |
|---|---|---|---|
| 25 Aug 2022 | New special ad audiences can no longer be created | 2.9 above | `[M]` |
| 29 Jan 2026 | Threads accounts created after this date must be added manually to the Business Portfolio | 2.13 | `[M]` |
| March 2026 (reported) | Review said to judge implied meaning of ad copy; a vendor estimates health, wellness and beauty advertisers saw rejection rates 34% higher in Q1 2026 than Q4 2025, and undisclosed AI content about 14% of rejections (estimates; no sample or method given) | 2.9 | `[P]` |
| 6 Oct 2026 | Reminder to API users to use `ISSUES_ELECTIONS_POLITICS` (reported) | 2.9 | `[P]` |
| 27 Oct to 3 Nov 2026 | New US political ads blocked (reported) | 2.9 | `[P]` |
| Not dated | Topic exclusions for Facebook in-stream reels and Facebook Reels ads rolling out in specific regions; content-type exclusions introduced gradually | below | `[M]` |

#### Topic exclusions and live-video exclusions (new)
A **[topic exclusion](14-glossary.md#topic-exclusion)** lets you exclude your ads from appearing next to organic (non-paid) content on a topic. Meta lists four topics: Gaming, News, Politics, and Religion and spirituality, set at ad account level `[M]`. Topic exclusions for Facebook in-stream reels and Facebook Reels ads are rolling out gradually in specific regions only `[M]`. Content-type exclusions are also being introduced gradually and may not be available to you yet `[M]`. You can stop in-stream reels and Facebook Reels ads from appearing in live videos, including current and previously live content, and from appearing in videos published by non-partners `[M]`. You can stop in-stream reels from appearing in organic content within live videos `[M]`.

Meta also says brand suitability controls cannot guarantee that all content and publishers match your standards `[M]`. So a topic exclusion lowers the chance of adjacency; it does not remove it.

What to do: look for the exclusion options at ad account level; if they are missing, your account or region may not yet be in the rollout `[I]`.

Sources: F11, F13, F15, F196–F204, F324

### 2.12 Event and local ads audiences (new)
**Module section:** new section, no counterpart in [05 — Audiences](05-audiences.md) · **What changed:** new feature

The module has no section on ads for events or for local businesses. Meta's Marketing API event-ads guide and two Help pages describe how audiences work for both. Terms used here:

- An **event ad** promotes a Facebook Event, with goals such as event responses or ticket sales.
- **[Local ads](14-glossary.md#local-ads)** promote a physical business to people near it. They target a radius around a location and reach people by where they live and their most recent location `[M]`.

#### Event ads: targeting people connected to a Page or event
**What it is.** The `targeting:connections` field lets you target people connected to pages, apps or events `[M]`. For events, the **Connections** field set when creating the ad reaches people who responded to an event from your Page and their friends `[M]`.

**Why the system behaves this way.** A response to an event is a signal that the person, and by social proximity their friends, may care about the event. `[I]`

**Where it appears.** In the ad set's targeting (API field `targeting`); in Ads Manager as the Connections field `[M]`.

**Decisions it drives.**
- For events at one place, choose the city and set a radius around it `[M]`. Events held in multiple locations should each be a separate event `[M]`. Use the targeting search type `adradiussuggestion` to get a suggested radius `[M]`.
- Combine Connections targeting with the audiences in 2.4: include "Going" responders or past attendees, or exclude responders to reach people unfamiliar with the event `[M]`.
- A lookalike built from attendees finds people similar to them `[M]`.

#### Event ad set types
Meta's guide lists these set-ups `[M]`:

| Goal | Campaign objective | Ad set optimisation goal | Notes |
|---|---|---|---|
| Event responses (standard event ad) | `EVENT_RESPONSES` | `EVENT_RESPONSES` | Creative object type EVENT; `object_story_spec` holds the `page_id` and the event link |
| Ticket sales, website clicks | `OUTCOME_TRAFFIC` | `LINK_CLICKS` | The event needs a ticket URL; the Get Tickets button sends people to an external ticket site |
| Ticket sales, website conversions | `CONVERSIONS` | `OFFSITE_CONVERSIONS` | The ad set must set `promoted_object` with `pixel_id` and `custom_event_type` |
| Ticket sales on Facebook | (ticket checkout on Facebook) | (not given in the material) | Shows a Get Tickets button that opens checkout on Facebook; needs tickets published to the event by a qualified ticketing partner |

Creative details: if the `picture` field is omitted, Facebook scrapes a default image from the event link `[M]`. Carousel event ads use `child_attachments` for each card; `link_data:link` is the URL of the final card and `child_attachments:link` holds the links for the image cards at the start `[M]`. A video event ad's `object_story_spec` contains `page_id` and `video_data` with title, image URL, video ID and call to action `[M]`.

#### Local ads: audience and set-up rules
Meta's guide states `[M]`:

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

Sources: F8–F9, F66–F67, F75–F79, F85–F87, F112, F150–F152, F205–F212, F233, F242–F272, F291–F292

### 2.13 Threads ads audiences (new)
**Module section:** new section; the module mentions Threads only as a placement in [2.10](05-audiences.md) · **What changed:** new feature

Threads is one of the apps where Meta ads can appear. The Meta page found describes set-up and creative rules for Threads ads but no Threads-only targeting options, so the audience choices are made through the placement and account rules below `[M]`.

#### Which ads are delivered on Threads
1. The ad set's `publisher_platforms` must include both `instagram` and `threads`. To select the Threads placement `threads_stream` (the Threads Feed), the Instagram stream placement must also be added.
2. The Threads Feed placement is compatible with awareness, traffic, engagement and sales objectives.
3. If a Threads account is linked to a matching Instagram account in the Business Portfolio, or is Instagram-backed, that Instagram account must be used for the ad. The Facebook Page name does not appear on a Threads ad.
4. Threads accounts created after 29 January 2026 are not added to the Business Portfolio automatically; add them manually.
5. Some Threads Ads updates are not yet available to every advertiser.

*Why this matters for audiences.* Because Threads delivery rides on the Instagram placement, the audience you build for Instagram (2.2–2.6) is the audience that Threads ads reach `[I]`. The pages do not say whether Threads-specific audience data is used.

#### Creative rules that decide whether an ad delivers on Threads
| Item | Rule |
|---|---|
| Formats | Image, video and carousel image |
| Caption | Up to 1,000 characters; a longer ad is created for Instagram but not delivered on Threads. 80 to 160 characters recommended. Hashtags and URLs cannot be used in the caption |
| Hashtags | At most 30 per ad |
| Image width | At least 500 px |
| Image ratio | 1.91:1 to 9:16 supported; images taller than 4:5 are cropped to 4:5 |
| Carousel image ratio | 1.91:1 to 9:16 supported; images that are not 1:1 are centre cropped to 1:1 |

The page lists a hashtag limit of 30 and also says hashtags cannot be used in the caption; it does not say where hashtags may go, which is unresolved (see unknown).

Worked example `[I]`: a 1080 × 1920 image has ratio 9:16 (0.5625). It is taller than 4:5 (0.8), so it is cropped to 4:5, which at 1080 px width gives 1080 × 1350.

*Common mistakes.* A caption longer than 1,000 characters; forgetting to include Instagram in `publisher_platforms`; expecting the Page name to show.

Sources: F1–F2, F196, F214–F225

## Practitioner evidence on these changes

#### Advantage+ against manual campaigns (2.2, 2.8)
One vendor's account data is the only quantitative comparison found; the other items are structure rules of thumb with no tests. The same dataset appears in two articles dated June 2025 and November 2025.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Wicked Reports (attribution vendor), June and November 2025 | Advantage+ nCAC rose from USD 257 to USD 528 between May 2024 and May 2025; manual campaigns acquired new customers more cheaply in 2025 than in 2024 | 55,661 Meta campaigns, January to May 2024 against 2025; vertical and region not stated | Meta publishes no comparable figure |
| Same | Budget share moving toward Advantage+ over manual swung 4% year over year (a swing in share, not absolute spend) | Same data | None |
| Same | Advantage+ last-click ROAS ran well above first-click ROAS over the last three months, and first-click ROAS fell sharply in May 2025 | Advantage+ campaigns only | Different attribution views of one campaign; Meta states neither |
| Same, as an opinion | Use Advantage+ for bottom-of-funnel and manual campaigns for top-of-funnel cold traffic, if the trends hold another month | Conditional on the trend | Meta recommends testing Advantage+ audience for almost all campaign types except retargeting; this differs from Meta's advice |

Sources: F58–F59, F167–F173, F381

#### Account structure and frequency (2.8)
Vendor articles give starting points. None shows test data.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Benly (tool vendor), January 2026 | 2–3 campaigns for startups, 5–8 for mid-market, 10–15+ for enterprise; startup at USD 1,000–10,000 a month: 2–3 campaigns with 2–4 ad sets each; at USD 5,000 a month on one product: one Advantage+ Shopping campaign for most of the budget plus one manual retargeting campaign | Opinion, not tested | Meta states no such counts |
| Benly, January 2026 | Meta cannot reliably optimise below about 50 conversions per ad set per week; move budget to consolidated campaigns over 2–4 weeks; campaign budget optimisation is the default in the Advantage+ era; name campaigns Objective_Audience_Geography_DateOrVersion | Opinion | The 50-conversion figure is not in Meta's pages read here; consolidation agrees with Meta's advice to combine similar ad sets |
| Segwise (vendor), 2026 | Maximum ad sets per campaign = weekly budget ÷ (50 × target CPA); if below 1, run one ad set. Example `[I]`: weekly budget USD 2,100, target CPA USD 30, so 50 × 30 = 1,500 and 2,100 ÷ 1,500 = 1.4, so one ad set. Keep a retargeting campaign only if it can reach about 50 results a week on its own budget | Rule of thumb; worked example by the author uses a USD 30 CPA | Not a Meta rule |
| Segwise, 2026 | Start with two campaigns, add a third only with its own job and enough budget; split by goal, CPA target or budget owner; split by product only when margin or target CPA differ; several ad sets in a scaling campaign only if each does a different job; agencies: one ad account per brand with the same template | Opinion | Not covered by Meta pages |
| Cropink (vendor blog), March 2026 | Frequency above about 3–4 may signal an audience that is too small; let an ad run 4–7 days before judging; refresh creatives every 2–3 weeks; submit ads 48 hours before launch; review usually within 24 hours but longer at peak seasons; an unnamed study says the average Facebook ad reaches 2.2% of a brand's followers organically; Auction Overlap shows losing auctions to competitors; to fix low delivery switch bid strategy to Highest Value or Lowest Cost | No test data | The module says Meta publishes no frequency threshold; Meta says to let campaigns exit the learning phase before making changes |
| Triple Whale (vendor), February 2026 | For Add-to-Cart and Initiate Checkout events, aim for an Event Match Quality of 6 to 8 | Opinion, no sample | Event Match Quality is covered in module 02 |
| WordStream (vendor), September 2026 | Block specific email domains or phone numbers on lead forms to limit spam leads | Lead forms with Advantage+ targeting | Not a Meta statement |

Sources: F163–F166, F341–F344, F345–F351, F373–F379, F380, F382, F305, F307

#### Special categories and policy (2.9, 2.11)
A trade publication (October 2026) summarises Meta documentation, with audits and a vendor's reported rules:

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| PPC Land, October 2026, citing developer documentation | Restricted special categories (housing, employment, credit): lookalike audiences, saved audiences, targeting expansion, bid multipliers, location exclusions and detailed-targeting exclusions are unavailable; the system blocks restricted targeting with a hard error, not a warning; age fixed at 18 to 65+ except credit ads in Europe | Secondary summary | Agrees with the module's list; adds bid multipliers and the hard error |
| PPC Land, citing Jon Loomer (consultant) | Lead forms for financial and employment ads cannot ask for age, gender or location | Opinion by a third party | Not read on a Meta page |
| PPC Land | The financial products and services category was introduced on 14 January 2025, mandatory for US-based or US-targeting campaigns | Secondary | Disagrees with the module, which gives 7 October 2024 for the category being added, 14 January 2025 for CREDIT being deprecated and 21 January 2025 for US requirement; module dates stand |
| PPC Land | Political ads need identity authorisation, residence in the targeted country and a paid-for-by disclaimer | Secondary | Agrees with Meta's page |
| Academic audits cited by PPC Land | A June 2025 external evaluation (Imana and colleagues, ACM FAccT) of Meta's Variance Reduction System found racial variance below 10% in all 18 paired tests for housing ads, but reach fell 9.82% and cost per 1,000 people reached rose 12.02%; Meta's voluntary extension to employment and credit ads did not bring variance below 10%. A 2021 audit (Imana, Korolova and Heidemann) found gender skew in Facebook job ad delivery that qualifications could not explain, and none on LinkedIn | Academic studies, second-hand | Background for why category limits exist; no Meta page here cites them |
| Denote (vendor blog), March 2026 | Advertiser verification required in 38 countries (up from 12 in 2024); Account Health Score below 25 means Restricted Delivery and below 50 longer reviews (recovery up to 90 days); automated Request Review resolves about 35% of false positives within 24 hours; do not duplicate and resubmit a rejected ad (flagged as evasion); age targeting for housing, employment and credit (HEC) ads limited to 18–65+; crypto ads may not target under 25; supplement ads must carry a disclaimer in ad copy; AI-generated or substantially modified visuals or audio must carry a label at submission; run creator content as Partnership Ads; check creator whitelisting consent is no older than 90 days | Opinion, unsourced | Not confirmed by any Meta page in the material; treat each as unverified |

Sources: F142, F201–F203, F353–F363, F364–F372, F57

## Field hypotheses (untested)

#### Custom audiences, lookalikes and expansion (2.4, 2.5, 2.6)
**Creator videos `[S]`**

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Jon Loomer video "Creative Testing on Meta Ads in 2026" | Custom audiences with expansion enabled reached the targeted custom audience users less than wide-open broad targeting did (own test) | Compare the share of delivery to list members with and without expansion | Not covered by Meta pages |
| Video "Do Custom Audiences Still Work in Meta Ads 2026?" | Top-of-funnel campaigns should use strict custom audience exclusions to keep frequency below 2; retargeting of website visitors from 7–14 days is "critical"; e-commerce retargeting of 7-day visitors should keep frequency of at least 3 to 5 | Track frequency by campaign type | Meta states no frequency target |
| Video "Advantage Custom Audiences" | The system models website visitor traits from the past 30 days to reach similar users beyond lists; own tests: expanding 30-day visitors raised conversions 14% with a 5% rise in cost per lead; expanding a 2-year customer list raised conversions 41% but inflated cost per lead 37%; wait until a custom audience campaign is profitable before expansion | Run the same audience with expansion on and off | Meta says Advantage+ custom audience can go beyond the list; the 30-day modelling is not on a Meta page |
| Video "How Advantage Expansion Targeting Works" | The expansion can be toggled; Advantage detailed targeting expands only if Meta thinks it helps; Advantage lookalike expands beyond the selected percentage depending on objective | Read the toggle in the ad set | Agrees with the module |
| Video "Inside The Ad Account: How To Do Creative Testing In 2026" | Shopify audiences beat 180-day pixel purchase audiences for customer exclusions; exclude lifetime customers using Klaviyo or Shopify audiences; dedicated retention campaigns for lapsed customers give incremental sales; on broad targeting, 65+ women and 18-year-old men in one ad set reach the right demographics | Compare exclusion sources by match rate and duplicate purchases | Meta states match rules but not which source is better |
| Video "Meta Ads Case Study: Doubling ROAS in 2 Months" | 10% lookalikes tested alongside 1% lookalikes gave top account performance (ROAS 51); retargeting 14-day visitors with small catalogue ads had USD 0.18 per click and USD 7 CPM; 2% buyer lookalikes with top-10% income zip codes gave USD 0.03 per click | Single-account results; replicate with your own account | Not supported by Meta pages |
| Video "Advantage+ Audience… 2026" | Advertisers in India can target based on income levels | Open detailed targeting in an India account | Not read on a Meta page |
| Video "How to Create Product Sets in Meta Advantage+ Catalog Ads" | International advertisers must filter product sets by country to avoid showing foreign audiences the wrong currency symbols | Check currency display per country | Not confirmed on a Meta page |
| Video "Why We Turned OFF Flexible Ads & Cost Caps in 2026" | Creating region-specific Facebook Pages lets large DTC (direct-to-consumer) brands bypass account page limits when targeting international audiences | Check page limits in an international account | Not confirmed on a Meta page |
| Video "How to Setup Facebook Catalog Ads (2025)" | Manual catalogue campaigns allow multiple ad sets with separate audiences while Advantage+ shopping campaigns do not | Create each type | Conflicts with another video (see 2.2 hypotheses) |
| Video "Meta Spends More Budget on Your WORST Ads?" | Frequency above 2.0 indicates middle and bottom-of-funnel targeting; below 2.0 top-of-funnel | Compare against known funnel position | Opinion; not a Meta rule |

Sources: F100–F108, F143, F174, F195, F213, F383–F391

#### Caution
All rows above are creator opinions or single-account results; none is a controlled test. The conflict between two videos about multiple ad sets in Advantage+ shopping campaigns remains open.

Sources: F65, F174, F386

## What is still not known

- Whether an ad set that has used "Further limit" or "Switch to original audience options" is still counted as Advantage+ in reporting is not stated on the pages found. The age tick box is stated to make age a hard limit only.
- Which Advantage+ audience settings a saved audience chosen in the search bar becomes (control or suggestion) is not stated.
- The cost-per-result recommendation feature "may not yet be available to every advertiser"; no page says who has it or what the recommendations contain beyond broadening the audience and combining ad sets.
- No Meta page confirms a 180-day default exclusion window for Advantage+ app campaigns for Adjust or Singular users; Meta's page says 90 days.
- Lookalike size range: Meta's Leads Centre help page says 1 to 10 percent; the module's sources say 1% to 20%. The pages do not explain the difference.
- The Leads Centre audiences: retention window, refresh rate and whether the lead threshold (more than 20 leads) applies per portfolio or per account are not stated.
- Whether the interest-based 2 million minimum and the 2 to 10 million delivery band apply to Advantage+ audience ad sets, whose estimate is not reliable, is not stated.
- What Meta means by the European "privacy alignment" for lookalikes is not stated; only a Meta AI answer names lower estimated size and higher costs.
- The financial products and services category date: a trade article says 14 January 2025; the module's Meta-sourced dates differ. Not reconciled.
- Whether special ad audiences already created before 25 August 2022 still deliver, and until when, is not stated.
- Threads: no Meta page found describes Threads-specific audience targeting; the pages list a limit of 30 hashtags per ad but also say hashtags cannot be used in the caption, and do not say where hashtags may go.
- Event and local ads: the optimisation goal for on-Facebook ticket ads is not given in the pages found.
- Topic exclusions and content-type exclusions: the regions and the end of the rollout are not stated.
- The vendor figures (Wicked Reports nCAC, Benly, Segwise, Cropink, Denote) have no stated vertical, region or method; Denote's claims about verification countries, Account Health Score tiers and HEC rules have no Meta source.

## Open questions from the module, now answered

Checked on 2026-12-05: open questions listed in [05-audiences](05-audiences.md) that a platform page read for this knowledge base does answer, fully or in part.

- **Open question:** The module said the scope of the special ad category rules was unclear (US only, US plus Canada, or US, Canada and certain European countries). A Meta Help Centre page states that for advertisers in the US or US territories, and for those showing ads to the US, Canada and certain European countries, age, gender, ZIP or postcode, audience exclusions, lookalikes, saved audiences and some interests are limited or unavailable [M] ([source](https://en-gb.facebook.com/business/help/2220749868045706)). Still not known: the customer-list restriction status and the financial-products dates are not covered by this page.
- **Open question:** The module said the body of the v26.0 changelog entry on the explicit advantage_audience flag was not read. A Meta page states that advantage_audience defaults to 1 when age, gender, custom audience inclusion and detailed targeting inclusion are default or omitted, or when individual relaxation settings are used, and that non-default, non-relaxed setups error unless the flag is set explicitly [M] ([source](https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/reference/targeting-expansion/advantage-audience)). Still not known: the full changelog entry, the Help page on Advantage+ detailed targeting defaults by objective, and the lookalike location change page.

## Check yourself

1. You edit an old campaign and want a hard age limit but still want Advantage+ audience. What does unticking "Use as a suggestion" for age do, and which control turns Advantage+ audience off?
   **Answer:** Unticking it only turns age from a hint into a hard limit; it does not turn Advantage+ audience off. To return to the original setup, select "Switch to original audience options". `[M]`

2. Your Page was deleted. What happens to audiences built on it?
   **Answer:** New ad sets cannot be created with them. This covers engagement custom audiences, associated lookalikes, special ad audiences and saved audiences built on them. `[M]`

3. Why should you validate an interest by its ID and not by its name in the API?
   **Answer:** Interest names can change at any time, so validating by name can fail. Validate with the ID list (`interest_fbid_list`). `[M]`

4. An interest-targeted ad set shows an estimated audience of 800,000. What does Meta's guidance suggest?
   **Answer:** Meta says delivery works best at 2 to 10 million people, and interest targeting should be used only at 2 million or more. Widen the interest list or location instead of adding more interests. The band is for original-audience ad sets, not Advantage+ audience ad sets. `[M]` `[I]`

5. What is a special ad audience, and can you still create one?
   **Answer:** It was an audience made from a source audience for campaigns in a special ad category. New ones can no longer be created since 25 August 2022. `[M]`

6. What rules decide whether a Threads ad delivers?
   **Answer:** The ad set's `publisher_platforms` must include both `instagram` and `threads`, and the Instagram stream placement must also be added to select the Threads Feed. A caption over 1,000 characters is created for Instagram but not delivered on Threads. `[M]`

## Connects to

- [05 — Audiences](05-audiences.md): the module this supplement updates
- [14 — Glossary](14-glossary.md): definitions of special ad audience, topic exclusion and local ads
- [03 — Campaign structure: December 2026 update](03-campaign-structure-update.md): related update
- [13 — Policy and privacy: December 2026 update](13-policy-privacy-update.md): related update
- [01 — System model: December 2026 update](01-system-model-update.md): related update
