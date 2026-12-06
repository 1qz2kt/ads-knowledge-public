# 13 — Policy, privacy and account health: December 2026 update

Verified on: 2026-12-05 · Supplement to [13 — Policy, privacy and account health](13-policy-privacy.md) (verified 2026-12-01) · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (1 statement that said something was not known corrected from platform pages)

**How to use this supplement:** read it after the module, or jump from a module section to the section with the same number here. It lists only what is new, changed or better supported since the module was verified.

## Summary of changes

- Section 2.2: a US housing, employment or credit ad without the matching Special Ad Category "will not run" (the module said "may be rejected"). Multicultural affinity targeting is also barred, and Lookalike Audiences are no longer available in these categories. `[M]`
- Section 2.2: a housing section was added to the Ad Library for US housing ads. `[M]`
- Section 2.5: the 13.85 percent iOS opt-in figure now has a named source (a Singular Q2 2024 report, as stated by a vendor page dated 13 May 2026) and a split into games and non-games. `[P]`
- Section 2.7: for people in six states, using Limited Data Use from 1 July 2023 requires updating the SDK and sending Data Processing Options. Older mobile SDK versions can no longer enable default Limited Data Use. `[M]`
- Section 2.7: the developer page says that when you send a country for Data Processing Options without a state, Meta geolocates. The module said a country requires a state. `[M]`
- Section 2.8: already-approved ads can be picked for another review (after negative feedback, at random, or after unusually high engagement). The advertiser is told only if the ad now fails. `[M]`
- Sections 2.8 and 2.9: a domain identified as violating or suspicious is blocked from ads for 60 days, and every ad pointing to it is rejected. `[M]`
- Section 2.11 (new): the conversation turns endpoint of the Meta Business Agent lets a business read back what the agent did in a chat, with access rules, paging rules and limits. `[M]`
- Section 2.13 (new): Feed Verification and adjacent content report APIs for brand safety, plus rules for scheduled catalogue feeds, country and language feeds, and automotive feeds (model feeds accept up to 20 images; `dealer_communication_channel` must be `CHAT` or `LEAD_FORM`). `[M]`
- Section 2.14 (new): UI skills (interactive message components) for the Meta Business Agent, and seller-support rules for commerce platforms. `[M]`

### New terms

- [**data processing options**](14-glossary.md#data-processing-options): the parameter that carries the Limited Data Use choice, whose only accepted value is `LDU`, optionally with a country field and a state field. `[M]`
- [**conversation turn**](14-glossary.md#conversation-turn): one round of a chat, a record holding the turn's timing, status and the model and tool-call steps the agent ran before responding. `[M]`
- [**feed verification**](14-glossary.md#feed-verification): a way for a partner to see what content appeared next to an advertiser's ads, through Meta's brand safety and suitability APIs, so the advertiser can judge brand suitability. `[M]` `[I]`

## What changed, section by section

### 0 Changes since 1 December 2026

This supplement updates module 13. The table lists what is new or different compared with the module. The "Date" column gives the date the platform's page states; where a page gives none, it says "no date on page", which means the page was read for this update and the change cannot be placed on a calendar. No page read for this part carries a date after 1 December 2026, so read the table as "what the module did not yet say", not as "what happened this week".

| Date | What changed | Where it matters (module section) | Tag |
|---|---|---|---|
| 1 July 2023 | Older mobile SDK versions can no longer enable default Limited Data Use; for people in six states, using Limited Data Use requires updating the SDK and sending Data Processing Options | 2.7 | [M] |
| No date on page | The developer page says that when you send a country for Data Processing Options without a state, Meta geolocates; the module says a country requires a state | 2.7 | [M] |
| No date on page | A US housing, employment or credit ad without the matching Special Ad Category "will not run" (module: "may be rejected"); multicultural affinity is also barred; Lookalike Audiences are no longer available in these categories | 2.2 | [M] |
| No date on page | A housing section was added to the Ad Library for US housing ads | 2.2 | [M] |
| No date on page | A domain identified as violating or suspicious is blocked from ads for 60 days, and every ad pointing to it is rejected | 2.8, 2.9 | [M] |
| No date on page | Already-approved ads can be picked for another review (after negative feedback, at random, or after unusually high engagement), and the advertiser is told only if the ad now fails | 2.8 | [M] |
| No date on page | Conversation turns endpoint of the Meta Business Agent: access rules, paging rules, limits | 2.11 (new) | [M] |
| No date on page | Feed Verification and adjacent content report APIs (brand safety); scheduled catalogue feed rules; country and language feeds; automotive feed fields (model feeds accept up to 20 images; `dealer_communication_channel` must be `CHAT` or `LEAD_FORM`) | 2.13 (new) | [M] |
| No date on page | UI skills (interactive message components) for the Meta Business Agent, and seller-support rules for commerce platforms | 2.14 (new) | [M] |
| Page dated 13 May 2026 | A vendor attributes the 13.85 percent iOS opt-in figure to a Singular Q2 2024 report and splits it into games and non-games | 2.5 | [P] |

Sources: F1–F3, F14–F15, F23–F24, F7–F8, F71, F81–F82, F218, F269–F271, F48–F49, F107, F110, F141, F226

### 2.2 Special ad categories
**Module section:** [13 — Policy, privacy and account health, section 2.2](13-policy-privacy.md) · **What changed:** new rule (stricter wording, more removed options), new feature (Special Ad Audience, Ad Library housing section), more evidence

The module explains which categories exist, the 2024 and 2025 renames, the API fields and the targeting limits. This part adds what the module leaves out: a stronger statement about what happens when you do not declare, two more removed targeting options, the replacement audience tool, a certification, a transparency feature, the ordinary age and gender controls that apply outside the categories, and one point about who can change a data source category.

#### Not declaring: "will not run", not only "may be rejected"
The module says an ad for these products that is not declared "may be rejected". Meta's news page on housing, employment and credit ads in Ads Manager is firmer for the US: you must select the matching Special Ad Category for US housing, employment or credit ads, or the ad will not run `[M]`. Meta's general rule page adds that choosing the correct category when you create a campaign is part of following the Advertising Standards, and that the categories (housing, employment, financial products, social issues, elections or politics) carry additional requirements `[M]`. Both statements can be true together `[I]`: the news page describes the US housing, employment and credit case and the Help page the general expectation. What to do differently: treat the declaration as a precondition for delivery in the US, not a risk to be weighed. If an ad might fall in a category, declare it before publishing, because the cost of declaring wrongly is a restricted audience, while the cost of not declaring may be an ad that never delivers.

Sources: F21–F23

#### Two more things removed: multicultural affinity and Lookalike Audiences
The module lists age, gender, ZIP or postcode, detailed targeting exclusions and lookalike options as limited. The news page adds two items. First, housing, employment and credit ads cannot be targeted by age, gender, ZIP code or **multicultural affinity** (a targeting option that grouped people by cultural interest; the page names it only as a barred option) `[M]`. Second, advertisers using Special Ad Categories can no longer access Lookalike Audiences `[M]`. The module says lookalikes are "limited or unavailable" and that Meta's two lists disagree; this page states plainly that they are no longer available. The page carries no date, and it describes the product at the time it was written, so check the live ad set before relying on it, in particular because the module records that Advantage+ audience may behave differently inside a category.

Meta's replacement is **Special Ad Audience**: in plain words, a lookalike-style audience that Meta builds without the sensitive attributes. Precisely, an audience built from similarities in online behaviour, without age, gender or ZIP code `[M]`. The module does not mention it. The page does not say whether Special Ad Audience is still offered in 2026, so do not plan on it without finding it in the live menu `[I]`.

Sources: F14, F24–F25

#### Certification of the non-discrimination policy
The same page says every advertiser must certify and accept the non-discrimination policy, whatever kind of ads they run `[M]`. This is separate from the customer-list certification field the module reports as cancelled. The page gives no date and no screen where the certification is made; the module's reading of Meta's pages (which show different statements on customer lists) is unchanged `[I]`.

Sources: F331

#### Ad Library: housing section
The Ad Library, Meta's public search of ads, added a housing section for searching and viewing US ads about housing opportunities `[M]`. Why it matters: ads in the categories are visible to the public and to regulators, so a housing ad that does not follow the rules can be found by anyone `[I]`. Social issues, elections and politics ads have their own disclosure and retention rules, which the module says it did not cover; a Meta page states such ads may need a disclaimer and requirements vary by country [M] ([source](https://www.facebook.com/business/help/198009284345835)); a creator video claims they need a "Paid for by" disclaimer and stay in the Library for seven years, which no Meta page read confirms (see the hypotheses table below).

Sources: F15

#### Age and gender controls outside the categories
This is new to the module and applies to ordinary campaigns, not only the categories. Meta's Help page says that in Ads Manager, age and gender targeting are by default only audience **suggestions**: Meta may deliver beyond them when it expects better results. Minimum age, by contrast, is an audience control that limits who sees the ad. When you do limit age or gender, Meta will not target beyond your settings `[M]`. To make a choice binding, in the ad set's Audience section select "Further limit your audience"; in some setups you must also deselect "Use as a suggestion" for each age or gender choice `[M]`.

Unknown age is a separate case. Meta does not show ads for age-restricted goods or services to people of unknown age, and for other ads the content must be suitable for all ages to reach them `[M]`. If the ad account has a minimum age set in the age-restricted goods and services setting, the unknown-age option is unavailable when you create a campaign `[M]`. For WhatsApp, with WhatsApp Status as a placement, a minimum age selection does not apply to WhatsApp people whose age is unknown; including them may greatly enlarge the audience, and excluding them (by deselecting the option in audience settings) may greatly cut delivery to people you want to reach `[M]`. The estimated audience size leaves these people out `[M]`. WhatsApp requires people to be at least 13 to register, and older in some countries `[M]`.

What this means for decisions: if you set an age range and still see ages outside it in reports, check whether the range was a suggestion; and when WhatsApp Status is a placement, expect the estimate to understate real reach.

Sources: F16–F20, F100, F274–F281

#### Data source categories: who can change a category
The module already gives the 60-day period, the largest-category default and the review route (the module and a Meta AI answer agree on these). One extra point from the assistant: you can set a category yourself, but a category that Meta assigned can only be changed by requesting a review `[A]`. It is an AI answer and not on a Meta page read (see hypotheses).

Sources: F28

### 2.5 Apple's App Tracking Transparency
**Module section:** [13 — Policy, privacy and account health, section 2.5](13-policy-privacy.md) · **What changed:** number changed (the vendor opt-in figure now has a named source and a split), more evidence

The module's Meta-side description of ATT (Aggregated Event Measurement, SKAdNetwork, the Advertiser Tracking Enabled flag) is not touched by anything new here. The change is on the practitioner side, in section 3.4 of the module.

#### The 13.85 percent figure now has a source and a split
The module lists "Airbridge, updated 5 November 2026: opt-in low of 13.85 percent in mid-2024" as "vendor; unsourced" and as conflicting with other figures. The Airbridge article (dated 13 May 2026 on the page read) attributes the figure to Singular's Q2 2024 report, which reports global opt-in of 13.85 percent in mid-2024 `[P]`. It splits it: 11.92 percent for non-gaming apps and 18.58 percent for games `[P]`. What this changes: the figure is not Airbridge's own measurement but a quote of a second vendor's report, so it is one data point from one vendor's dataset, not two independent ones. Whether it reflects consent among all users or only among those who saw the prompt is not stated, and the sample is not given, so it is still not comparable with the 50 percent figure the module quotes from another vendor. The module's reading, that the vendors' denominators and periods differ and none comes from Meta, still holds. Decision impact: when you discount iOS reporting, use a range and say which vendor it comes from; for a game, the higher games figure is the closest match to the Singular split `[I]`.

#### When the prompt appears
The same article cites Purchasely (2025) for the claim that apps that show the ATT prompt after a meaningful action, such as signup or paywall, reported better opt-in than apps that prompt on first launch; no sample or vertical is given `[P]`. This is relevant to app advertisers because opt-in sets how much of the app audience Meta can match; the module's mechanism applies `[I]`.

Sources: F48–F50

### 2.7 US state privacy laws and Limited Data Use
**Module section:** [13 — Policy, privacy and account health, section 2.7](13-policy-privacy.md) · **What changed:** new rule (SDK minimums, mediation, tag parameters), one condition changed (country without state)

The module gives the list of states, the codes, the Pixel and Conversions API examples and the customer-list rules. This supplement adds the parts that decide whether the flag works at all on an app or a tag: minimum SDK versions, the order of calls, every place the three fields are written, and a point where the developer page differs from the module.

Terms. **Data Processing Options** (DPO) is the name of the parameter that carries the Limited Data Use choice. In plain words: a field you add to the data you send, saying "treat this person's data under the stricter state-law rules". Precisely, a parameter whose only accepted value is `LDU`, optionally accompanied by a country field and a state field `[M]`. [**Limited Data Use**](14-glossary.md#limited-data-use) is the module's term for the resulting processing. Limited Data Use is opt-in: Meta does not turn it on for you `[M]`.

#### Where the page differs from the module: country without state
The module says "If you set a country you must set a state". Meta's developer page says setting a country without a state makes Meta perform geolocation instead `[M]`. The page also says the state field accepts `0` so that Meta geolocates instead of using a given state, and that an advertiser unsure of the country or state can let Meta decide whether the event or record is from an applicable state `[M]`. So the two statements are a difference of strictness: the module's rule is the safe way to write a correct tag; the developer page says a country-only value does not fail but triggers Meta's own guess. The mechanism is that Meta falls back to geolocation `[I]`. What to do: to say "United States, California" send country `1` and state `1000`; to let Meta decide, send `0` and `0`, or omit country and state. Do not rely on a country-only value for a person you know to be in a specific state, because you then hand the decision to Meta's geolocation, which may place the person differently `[I]`.

The module already settles which states are covered: the developer page lists 14 states and accepts state codes `1000` (California) through `1013` (Rhode Island), or `0` for geolocation; for Customer List Custom Audiences, Limited Data Use covers California only `[M]`. Nothing new changes that.

Sources: F54–F55, F62–F65, F217–F218

#### Minimum SDK versions and the 1 July 2023 date
For Business Tools and the Audience Network SDK, LDU applies to people in the 14 listed states, and availability differs by state `[M]`. For mobile apps, Meta's instructions apply to the iOS Facebook SDK v7.1.1 or higher, the Android Facebook SDK v7.1.0 or higher and the Unity SDK v7.21.0 or higher `[M]`. Audience Network SDK versions below 5.10 cannot enable default Limited Data Use `[M]`. From 1 July 2023, older mobile SDK versions below these minimums can no longer enable default Limited Data Use `[M]`, and for people in six states, using LDU from that date requires updating the SDK and implementing Data Processing Options `[M]`. The pages read for this update do not name the six states.

Why it matters: "default" LDU is what an older SDK did without any flag, switching state-law handling on for the user base it recognised. Without a current SDK there is no Data Processing Options call to make, so an app on an old version cannot express the choice at all `[I]`. Check the SDK version in your app before assuming your consent tool's setting reaches Meta.

Publishers using a mediation partner must set Limited Data Use on the Audience Network SDK before initialising the mediation SDK `[M]`. The order matters because the mediation layer can start requesting ads on initialisation; set later, the first requests may go out without the flag `[I]`.

Sources: F3, F54, F71–F73, F220

#### How and where the three fields are written
The same three values, Data Processing Options, country and state, are named differently in each tool `[M]`. A reader building the tag needs the exact names:

| Where | How the three fields are added | Note |
|---|---|---|
| Meta Pixel (JavaScript) | `dataProcessingOptions` call | Must be set before `fbq('init')` is called |
| Meta Pixel (image tag) | URL parameters `dpo`, `dpoco`, `dpost` | An empty `dpo` turns LDU off |
| Conversions API and Offline Conversions API | Fields `data_processing_options`, `data_processing_options_country`, `data_processing_options_state` inside each event in the `data` parameter | Names differ from the Pixel's camel-case field |
| Offline Conversions API, manual CSV upload | The same three fields as file columns | |
| Graph API | The three fields added to the call | |
| Customer List Custom Audiences | Include LDU; omit country and state to have Meta geolocate the record | Applies to California only; a flag on one audience does not carry to others |

`[M]`. Worked example `[I]`: a retailer's server sends a Purchase event for a Texas visitor who opted out of sale. It adds `"data_processing_options": ["LDU"], "data_processing_options_country": 1, "data_processing_options_state": 1005` to the event. If the same retailer builds an image-tag fallback it appends `&dpo=LDU&dpoco=1&dpost=1005`; the image-tag form for "off" is `dpo=` with nothing after the equals sign. The state code `1005` is Texas in the module's code list. The Pixel call must run before `fbq('init')`, because the Pixel reads the option when it initialises `[I]`.

For customer lists, the module says flags must be set per audience; the developer page confirms this and adds that if the location is not set, Meta determines whether a record is from California `[M]`. It also says LDU for customer-list audiences may reduce audience size `[M]`.

Sources: F57–F61, F66–F70, F74–F75, F219, F221

#### Costs
The module records that LDU may affect performance and limit retargeting and measurement. The developer page repeats this for Business Tools and customer lists `[M]`; nothing here adds a number.

Sources: F56–F57

### 2.8 Ad review and rejection reasons
**Module section:** [13 — Policy, privacy and account health, section 2.8](13-policy-privacy.md) · **What changed:** new rules (re-review triggers, domain rejection, policy checklist, publishing steps), more evidence

The module already says: review comes before delivery, takes up to 24 hours, relies mainly on automation, can be repeated after approval, and edits trigger new review; and it gives the rejection reasons, the review-request route and the health and personal-attribute rules. This part adds what is missing: why an approved ad can be pulled back, what the advertiser is told, the checklist of rules on the Advertising Standards page, the delivery schedule rules, and the steps and states of the publishing flow.

#### Why an approved ad can be reviewed again
Meta says ads that were already approved can be picked for another review `[M]`. The page lists the triggers: negative feedback on an ad (people hiding, blocking or reporting it), random selection to check accuracy, and unexpectedly high engagement, especially reports, blocks or hides `[M]`. Editing an ad that is already running also sends it through review `[M]`. When Meta missed something earlier, it uses a combination of signals, including people's reports, to find the cause `[M]`.

What the advertiser is told: during a re-review the advertiser is not notified unless the ad is found to violate the Advertising Standards `[M]`. If the ad does violate, it is rejected and delivery stops `[M]`. So a sudden stop in delivery of an ad that was running for days is consistent with re-review after negative feedback, and an ad that is re-reviewed and passes leaves no trace `[I]`. What to do: read the rejection message and Business Support Home (below); do not assume the change came from your last edit.

Also stated: reviewers train the automated technology and in some cases manually review ads `[M]`. An ad cannot start running until it has been reviewed against the Advertising Standards, and Meta's system is designed to check every ad before it goes live `[M]`. The review typically takes up to 24 hours but can take longer `[M]`.

Sources: F5, F77–F78, F80–F82, F268–F273, F296–F297

#### Rejection: what you are told and how to fix it
A rejected ad comes with a notification naming the Meta Advertising Standard violated `[M]`. Three routes follow: fix the ad and publish again (it goes through review again), request a manual review if you think the decision was wrong, or, if the ad cannot be edited, create a new ad `[M]`. The reason can also be checked in Business Support Home `[M]`. An ad is rejected if a policy violation is found at any point in the review `[M]`. Meta may restrict advertisers who do not follow the Advertising Standards, the Community Standards or other policies, and says that both machines and people make mistakes `[M]`. Both sets of standards apply to ads `[M]`.

Where the ad was rejected because of its destination domain, see section 2.9: the fix there is to change to a domain that meets the standards `[M]`.

Sources: F86–F89, F93–F95, F101, F302–F303, F85, F87

#### The checklist on the Advertising Standards page
Meta's page on the standards (a list of rules, as summarised) states the following. Each rule maps to one reason an ad can be refused `[M]`.

| Area | Rule |
|---|---|
| Landing page | The linked website must work properly, be clearly accessible and relevant to the ad, and must not contain sexually suggestive, shocking, misleading or disruptive content; the volume of ads must not be out of proportion to the site's content |
| Laws and accuracy | Ads must follow applicable laws and advertising codes, and accurately represent the company, product, service or brand |
| Presentation | No improper grammar or punctuation; no low-quality content such as sensationalised or exaggerated language or withheld key information |
| Personal characteristics | Ads must not reference or imply a user's personal characteristics; must not discriminate or promote discrimination |
| Misleading content | No misleading or deceptive practices or products; no images portraying functionality that does not exist; no potentially misleading claims or unrealistic expectations; no celebrity-bait scams that falsely use a public figure's name, likeness or imagery |
| Adult content | No sexual content, nudity or allusions to sexual activity; no adult products or services |
| Restricted products | No tobacco, unsafe supplements, prescription drugs, recreational or illegal drugs; no weapons, ammunition, weapon modification accessories or explosives |
| Contraceptives | Must not focus on sexual pleasure or enhancement; may only target people aged 18 and over |

The module's table covers the personal-attributes, discriminatory-practice, health and wellness, commercial-practice and restricted-goods rules in more detail; the rows above that duplicate it (personal characteristics, discrimination) are repeated only so the checklist is complete. The rows on landing pages, grammar and punctuation, volume of ads relative to site content, functionality that does not exist, celebrity-bait scams, drugs, weapons and contraceptives are not in the module. A practical reading `[I]`: a conversion advertiser can run the table as a pre-flight check before publishing; the landing-page row is the one most often missed, because it concerns the site and not the ad.

Sources: F89, F304–F323

#### Publishing: steps, states and delivery schedule
Ads are published in Meta Ads Manager on a desktop web browser `[M]`. Publishing comes last, after the campaign, ad set and ad creative are set up; before it, check the campaign objective, the ad set audience and budget, and the creative `[M]`. The Publish button is in the bottom-right corner `[M]`. Clicking Publish means agreeing to the listed Meta terms and the Advertising Standards `[M]`. After publishing, review is automatic and typically takes up to 24 hours; Meta checks the published ad against the Advertising Standards `[M]`. The status shows in the Delivery column `[M]`. A Meta AI answer says "In review" means the ad is being checked for compliance before it runs `[A]`.

Before publishing, breadcrumb tabs at the top of the screen let you go back to earlier levels to make changes `[M]`. Closing the creation flow before publishing saves the work as a draft that can be edited later `[M]`. After publishing, you can edit the ad (some changes trigger a new review), turn it on or off at any time, duplicate it to copy its settings, or delete it if it is no longer needed `[M]`.

Start and schedule: an ad set to start immediately begins running once review completes `[M]`. To start on a future date, either create the ad in advance and leave it off until you want it to run, or set a schedule when you create the ad set `[M]`. Ads are not delivered outside the schedule, but a small number of people may still see them outside it, because Meta controls delivery and not when people view `[M]`. Meta's example: a day schedule of 1 pm to 5 pm, an ad delivered at 16:58 may be seen at 17:08 `[M]`. The cause is the gap between delivery and viewing, here ten minutes `[I]` (17:08 minus 16:58). Decision impact: if an ad must stop at a hard time (a sale ending at 17:00), schedule it to stop earlier than the real deadline.

Sources: F10–F13, F90–F92, F96, F261–F267, F324–F330

### 2.9 Account quality, restrictions and appeals
**Module section:** [13 — Policy, privacy and account health, section 2.9](13-policy-privacy.md) · **What changed:** new rule (domain restriction mechanism and 60-day block)

The module mentions domain restriction only through an agency's health-and-wellness interview (a new dataset and portfolio on the same domain also restricted). Meta has a dedicated help page on restricted domains, summarised here.

#### Domain restrictions
**What it is.** In plain words: Meta can block a website address, not just an ad or an account. Precisely, Meta may restrict the ability to direct ads to violating or suspicious domains, also called landing pages `[M]`.

**Why the system behaves this way.** Meta reviews domains continuously using several signals to identify violating or suspicious ones; one signal is that the domain is associated with an ad account disabled for policy violations `[M]`. The reason `[I]`: an account can be disabled, but the website it sent traffic to stays the same, so blocking the destination stops a new account promoting the same page.

**What happens.**
1. If a domain is identified as violating or suspicious, all ads directing people to it are rejected `[M]`. The rejection message says ads must not promote restricted domains `[M]`.
2. The domain is blocked from ads for 60 days `[M]`.
3. The 60-day block repeats if violating or suspicious activity is detected from ad accounts linked to the domain `[M]`.

Worked example `[I]`: a domain is restricted on day 0. If no linked account is flagged again, the block would end on day 60. If a linked ad account is flagged on day 40, the block repeats, so it would end 60 days after that, on day 100.

**How to fix it.** You may continue advertising with a non-restricted domain `[M]`. A rejected ad can be edited to use a different domain that meets the Advertising Standards; after saving, Meta reviews the ad again `[M]`. If it cannot be edited, create a new ad `[M]`. Check the reason in Business Support Home `[M]`.

**Decision it drives.** Who owns the domain and which ad accounts send traffic to it: one disabled account on a shared domain can restrict others (module section 2.9, circumvention). A common mistake: moving the same ads to a new account while keeping the restricted domain, which is rejected for the domain; the module's circumvention rules may also apply `[I]`.

**Related.** If ads cannot be published, the ad account may be disabled or restricted `[M]`. A practitioner says in 2026 enforcement is mostly automated, with ads often restricted by AI systems before human review `[P]`; accounts with repeated violations are reviewed more strictly `[P]`.

Sources: F7–F9, F88, F102–F104, F298–F303, F106, F364

### 2.11 The Meta AI business assistant and connectors
**Module section:** [13 — Policy, privacy and account health, section 2.11](13-policy-privacy.md) · **What changed:** new feature (conversation turns endpoint of the Meta Business Agent)

The module covers the Help Centre assistant, Business AI (the sales agent businesses configure for chats) and the Ads MCP server and CLI. It does not describe how a business can read back what the Business AI agent did in a chat. Meta's developer documentation for the Meta Business Agent has an endpoint for that.

#### Conversation turns
A **conversation turn** is, in plain words, one round of a chat: a customer message (or an event you sent) and the agent's response. Precisely, a record in the endpoint's response holding the turn's timing, status and the list of model and tool-call steps the agent ran before responding, which shows why the agent answered as it did `[M]`. It is a read endpoint for debugging and quality checking of the agent; it does not change anything `[I]`.

**Who can call it.** Access requires one of: the capability `bizai_wa_enterprise_api_3p_access`, the capability `bizai_ig_enterprise_api_3p_access`, or the permission `whatsapp_business_messaging` `[M]`. Every request needs an `Authorization` header with a Bearer access token; the `X-API-Version` header is documented with value 2.0.0 and is optional `[M]`. Each app and `entity_id` pair is limited to 1,000 requests an hour; beyond that the endpoint returns HTTP 429 until the limit resets `[M]`.

**What you must send.**

| Parameter | Rule |
|---|---|
| `entity_id` (path) | Required: the WhatsApp Business Phone Number ID or the Instagram account ID |
| `user_phone_number` | Required when `entity_id` is a WhatsApp number; must not be sent for Instagram. Digits only with country code, no plus sign, spaces or separators, for example 15551234567; any other format returns a "Consumer not found" error |
| `user_id` | Required when `entity_id` is an Instagram account; must not be sent for WhatsApp. Either the Instagram-scoped ID from the webhook or the consumer's username, with or without `@`. A value made only of digits is treated as an Instagram-scoped ID, not a username |
| `start_timestamp_ms` | Returns turns that started at or after this Unix time in milliseconds, inclusive |
| `limit` | Page size; default 25; values above 5000 are capped at 5000 |
| `after`, `before` | Cursors for the next page and for the page ahead of the current one |

`[M]`. Two conditions: the Instagram consumer must already have a conversation with the account before turns can be retrieved `[M]`; and for any consumer who has adopted a WhatsApp username, use the business-scoped user ID (BSUID) and not the phone number, because a phone-number lookup can fail with "Consumer not found" `[M]`.

**Paging: the rule that is easy to get wrong.** A page can hold fewer turns than `limit` because results are filtered, so a short page does not mean the end; a page can even be empty and still carry a next link; keep paging until the response has no next link `[M]`. A response without a previous link is the first page `[M]`. Worked example `[I]`: with `limit=100` and a first response of 37 turns plus a next link, a program that stops at fewer than 100 loses every later page; the correct loop continues until the next link is absent.

**What the response contains.** `timestamp` is the turn time in milliseconds since epoch, when available; `e2e_latency_ms` is the time in milliseconds from the agent receiving the customer message to finishing its response, including model and tool-call time; `agent_event` is present only when the turn was started by an event you sent rather than by a customer message; each step has a status of SUCCESS, ERROR or TIMEOUT and a latency in milliseconds when available `[M]`. Latency, status and model output appear only when that data is available, and the response may leave out malformed records and tool responses that cannot be matched to a tool call `[M]`. Reading it: a turn whose steps include a TIMEOUT but whose response was still sent points to the step to fix `[I]`.

Decision it drives: whether to monitor an agent through these records, and how to build the monitoring loop so that paging and the hourly limit do not hide data. For example, at 1,000 requests an hour and 5000 turns a page, a nightly job is easily within the limit; a job that polls every second is not (3,600 requests an hour) `[I]`.

Sources: F4, F107–F108, F115, F237–F260

### 2.13 Feed policy and verification APIs (new)
**Module section:** [13 — Policy, privacy and account health](13-policy-privacy.md) (no matching section yet) · **What changed:** new feature

This section is new. It covers two things that share the word "feed": the brand-safety Feed Verification API, and the rules for the catalogue and inventory feeds that advertisers upload and Meta checks.

#### Feed verification (brand safety)
**Feed verification** is, in plain words, a way for a partner to see what content appeared next to an advertiser's ads, so the advertiser can judge brand suitability `[I]`. Precisely, a set of APIs under Meta's brand safety and suitability tools: the Post API, the oEmbed API, the Instagram Media API and the adjacent content report, which are used with the advertiser's ad account `[M]`. Which one a partner needs:

| Item | What it requires or does |
|---|---|
| Feed Verification API | The app must have the `brand_safety_feed_verification` capability grant |
| Ads APIs | Read (View Performance) permission on the ad account |
| Post API | The Page Public Content Access app review permission |
| oEmbed API | The oEmbed Read app review permission |
| Instagram Media API | A capability grant to the app |
| Partner access | The advertiser grants a partner read access to an ad account with the Assign Partners button in Business Settings |

`[M]`. Error code 80011 means too many Brand Safety API calls: wait and retry later `[M]`. The adjacent content report (named ACDR on the page) is published daily with an average latency of about 9 hours `[M]`; `platform` and `position` are required, and omitting the date returns the most recent data `[M]`. `platform` accepts only `facebook`, `instagram` or `threads`; `position` accepts only `feed` or `reels` `[M]`. `is_download` defaults to false and, when true, returns the date range for file-based reports `[M]`. The business-level hourly report requires `datetime` in the form `YYYY-MM-DDTHH:00`, covers a 15-day lookback, and includes only public content in supported languages `[M]`; language fields use ISO 639-1 codes `[M]`. Impressions from campaigns targeting people under 18 are excluded from the report `[M]`.

Returned fields: `above_content_privacy` is public, private or unknown; `above_content_distance` is currently always 1; `above_content_position` is currently always `above` `[M]`. For Instagram media, `media_product_type` is AD, FEED, STORY or REELS; `media_type` is CAROUSEL_ALBUM, IMAGE or VIDEO; `thumbnail_url` is returned only for video; `timestamp` is an ISO 8601 creation date in UTC `[M]`. The read-only field `effective_brand_safety_content_filter_levels` shows the stricter merge of the account and campaign settings `[M]`.

What it drives: whether you can rely on a partner's report at all. Because data arrive about 9 hours late and cover 15 days, a partner's "yesterday" report may not yet be complete `[I]`.

Sources: F76, F110–F114, F198–F216

#### Scheduled catalogue feeds
A scheduled feed is a file Meta fetches from a URL on a timetable, so the catalogue stays current. After creating the file, host it at a URL `[M]`. Supported formats: CSV, TSV, Excel (XLSX), XML (RSS or ATOM) and Google Sheets `[M]`. Rules:

1. The URL must link directly to the data file, not to a website or Facebook Page, and start with http, https, ftp or sftp `[M]`.
2. A scheduled file can be at most 4 GB; a file larger than that, or with more than one million products, must be split into several feeds `[M]`.
3. For a password-protected file, enter the username and password in the feed settings `[M]`. For Google Sheets, link sharing must be "Anyone with the link", not "Restricted" `[M]`.
4. Set a schedule when you upload the feed in Commerce Manager, or add or change it later in Data sources, through the feed's Settings `[M]`. Updates can run hourly, daily or weekly `[M]`.
5. Time the upload after your feed usually updates: for example 09:15 after a 09:00 update `[M]`.

**Replace versus update.** Replace is the default for a newly uploaded scheduled feed `[M]`. A replace schedule deletes products removed from the new file, and takes longer to process `[M]`. An update schedule ignores products or fields that are simply deleted from the file `[M]`, so using only updates can make the catalogue keep growing because nothing is deleted `[M]`. To delete products under an update schedule, add a delete field, enter true for each product to remove and upload once `[M]`. Meta recommends update over replace for large feeds because processing is faster `[M]`. Replace and update schedules for the same feed must be at least 10 minutes apart `[M]`. Worked example `[I]`: a 900,000-product feed on a daily update schedule keeps old products until you upload a delete field once; the same file under replace removes them automatically but takes longer each day.

Sources: F6, F109, F116–F125, F282–F288

#### Country and language feeds
Feeds with localised prices and other information are created before upload; accepted formats are XLSX, CSV, TSV, Google Sheets or XML (RSS/ATOM) `[M]`. Steps `[M]`:
1. In Commerce Manager, select your catalogue, open the Catalogue tab, then Data sources.
2. Click + Add and select Country or language data.
3. Choose Country feed or Language feed.
4. Choose how to upload: File upload for a one-time upload from your computer; Google Sheets (sharing set to "Anyone with the link"); or Scheduled feed for regular automatic uploads. For a scheduled feed, save the file on a hosting site or import it into Google Sheets first and have the URL ready.
5. The scheduled link must start with http://, https://, ftp:// or sftp:// and point to the downloadable file itself, not to your website or Facebook Page.
6. Name the feed, then select Save feed and upload. It appears in the Data sources tab.

To preview an item's localised information, open its product page in the Products tab and select a country, a language or both from the drop-downs `[M]`. After upload, the right localised information is shown automatically in ads or the shop depending on the viewer `[M]`.

Sources: F126–F138, F289–F292

#### Automotive inventory feeds
Automotive feeds (vehicle inventory and model ads) have their own format rules `[M]`. Formats: CSV, TSV or XML; in CSV, a double quote inside a double-quoted field is written as two consecutive double quotes; an XML feed starts with the `<?xml` declaration `[M]`. For on-Facebook inventory ads, the catalogue and Page must be on an allow list set by your Facebook representative (the Page added in Business Manager) before you send page IDs `[M]`. If several vehicles share a `vehicle_id`, all instances are ignored `[M]`.

| Field | Rule |
|---|---|
| Description | Required; max 5,000 characters; no promotional text or links; not all capitals |
| `url` | Required; links to the external site where the listing can be viewed |
| `year` | Required; `yyyy` |
| `mileage.value` | Required; current mileage for used vehicles, 0 for new; for Marketplace, over 500 miles or km |
| Images | At least one, up to 4 MB each; Marketplace needs at least 2; carousel ads: square 1:1, 600x600 px; single-vehicle ads: 1.91:1, 1200x630 px |
| `transmission` | Optional; Automatic or Manual |
| `body_style` | Required; from a listed set |
| `drivetrain` | Optional; 4X2, 4X4, AWD, FWD, RWD or Other |
| VIN | Exactly 17 characters; not required for pre-1983 vehicles |
| `price` | Required; cost, a space, then ISO currency code |
| `state_of_vehicle` | Required; New, Used or CPO (certified pre-owned) |
| `condition` | Optional; EXCELLENT, GOOD, FAIR, POOR or OTHER |
| `availability` | Optional; available or not_available; not_available vehicles are not shown |
| `availability_circle_radius` | 5 km to 255 km (in chosen unit); unit `KM` or `MI`, default `KM` |
| `vehicle_type` | Defaults to `car_truck` |
| `date_first_on_lot` | `yyyy-mm-dd`; `days_on_lot` should increase by one each day |
| Status | `active` or `archived`; active by default |
| `custom_number_0` to `custom_number_2` | Whole numbers 0 to 4,294,967,295; no negatives, decimals or commas |
| Dealership address | Use the single address format or the separate fields, never both, or the feed errors; postal code optional |
| Dealer phone | Must be shown with a Call button on a Marketplace listing |
| Contact method | `dealer_communication_channel` must be `CHAT` or `LEAD_FORM`; `LEAD_FORM` requires a privacy policy URL; `dealer_privacy_policy_url` is optional for Messenger chat |

`[M]`. For model ads (the "model" feed), up to 20 images may be given, numbered `image[1]` to `image[20]`, with no gaps; carousel images are square 1:1 at 600x600 px `[M]`. Offers need `offer_type` (lease, finance or cash); `amount_price` is cost then ISO currency code; `amount_qualifier` is per month or APR; `term_qualifier` is months or years; `start_date` is `yyyy-mm-dd`; `comscore_market_codes` is required for regional offers and optional for national ones `[M]`. Model `transmission` is Automatic, Manual, Other or None; `body_style` is required and from a listed set; models with NOT_AVAILABLE vehicles are not shown `[M]`. Worked example `[I]`: a dealer that gives `dealer_communication_channel=LEAD_FORM` without a `dealer_privacy_policy_url` breaks the rule above, which requires the URL for that contact method.

Sources: F1–F2, F148–F197

### 2.14 Messaging policy for interactive messages (new)
**Module section:** [13 — Policy, privacy and account health](13-policy-privacy.md) (no matching section yet) · **What changed:** new feature

This section is new. It covers two sets of rules from Meta's developer documentation: the UI skills of the Meta Business Agent (interactive message components) and the support rules for platforms that connect sellers.

#### UI skills for interactive messages
A **UI skill** is, in plain words, a rule that tells the AI agent when to send a particular interactive element (for example a list, buttons or a form) instead of plain text. Precisely, an object tied to an entity, with a `component_type`, an instruction and a status, which the agent uses when chatting `[M]`. The endpoints create, list, retrieve, update and delete UI skills for an entity `[M]`, and `entity_id` is the WhatsApp Business Phone Number ID `[M]`.

| Field | Rule |
|---|---|
| `component_type` | One of 14 UI component types |
| instruction | Must say when to send the component and include all data the agent needs to fill its fields; the needed fields vary by component type |
| `title` | Required when creating a UI skill |
| `flow_id` | Integer; required when `component_type` is `flow`; must not be sent for any other type |
| `status` | `disabled` or `enabled`; only enabled skills are available to the agent |

`[M]`. A flow UI skill cannot be set to `enabled` on update unless its flow is published `[M]`. The limit parameter is the maximum number of objects returned; a page can hold fewer because of filtering, so detect the end of a list by the absence of the next link, not by fewer results than `limit` `[M]`. Each operation is limited to 1,000 requests an hour per app and `entity_id`; further requests return HTTP 429 `[M]`. The endpoints need the permission `whatsapp_business_messaging` and a Bearer token; `X-API-Version` 2.0.0 is listed on each endpoint but not marked required `[M]`.

Why it matters: because only enabled skills reach the agent, a disabled or unpublished-flow skill is the first thing to check when the agent never sends the component `[I]`.

Sources: F141, F222–F236

#### Seller support for commerce platforms
For platforms (marketplaces and commerce software) that connect sellers to Meta Commerce: sellers should first use Commerce Manager to manage issues, because many operations are not available through the API `[M]`. Meta support will not share a seller's commerce account information with anyone but the seller, so platforms should send sellers to the Commerce Manager Help link `[M]`. With the seller's agreement, a platform can monitor seller inquiries by adding its support email alias to the seller's Commerce Manager support email settings `[M]`. Buyer and seller communication on these platforms is by email only `[M]`. A platform giving full customer care can ask for its care-team accounts to be given access to sellers' Commerce Manager, which is hard to scale and needs personal Facebook accounts `[M]`. During integration, questions go to your Facebook representative; after a successful launch, the Direct Support tool is enabled in Business Manager for contacting Meta about integration issues `[M]`. Sellers can appeal Instagram and Ads product rejections in Commerce Manager or directly in Instagram `[M]`.

Sources: F139–F140, F142–F147

## Practitioner evidence on these changes

#### Special ad categories
One vendor-written opinion post covers sensitive-category ads. It gives no sample, date or region, so treat each line as a practitioner's opinion, not a measured result.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| WeTracked (vendor), 2026 | Avoid "you" statements and assumptions in sensitive-category ads | Opinion; no sample | Matches Meta's rule on implying personal attributes in the module's section 2.8, which is stated by Meta; not a tested effect |
| WeTracked (vendor), 2026 | Wording that suggests someone struggles with anxiety or cannot lose weight is more likely to be rejected than before | Opinion; no sample | Consistent with the personal-attributes rule; "than before" is not documented by Meta |
| WeTracked (vendor), 2026 | Incomplete or delayed conversion data makes performance fall faster in restricted categories | Opinion | No Meta statement |
| WeTracked (vendor), 2026 | Use server-side first-party tracking so Meta still gets reliable signals when targeting is constrained | Opinion | No Meta statement; the module's signals chapter covers server-side sending |

Sources: F30, F362, F365–F366

#### Ad review and landing pages
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| WeTracked (vendor), 2026 | A landing page can cause a retroactive rejection after an ad has passed review; fixing only the ad copy is often not enough if the page contradicts policy | Opinion | Agrees with the module: the destination is part of review and approved ads can be reviewed again |
| WeTracked (vendor), 2026 | Request review when a compliant ad is rejected; many automated rejections are overturned by human review | Opinion; no overturn rate | Agrees with the documented review route; Meta publishes no overturn rate |
| WeTracked (vendor), 2026 | Accounts with repeated violations are reviewed more strictly and borderline ads are more likely to be limited | Opinion | Meta says severe or repeated violations can restrict accounts; it does not describe stricter review of borderline ads |

Sources: F98–F99, F363–F364

#### App Tracking Transparency
One vendor article (Airbridge, 13 May 2026) bundles opt-in rates with several account-data claims. None comes from Meta, and the sample for each is the vendor's own subscription-app dataset, so treat them as one vendor's view of one segment of apps.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Airbridge (vendor), 13 May 2026, quoting Singular Q2 2024 | Global opt-in 13.85 percent; non-gaming 11.92 percent; games 18.58 percent | Mid-2024; global; denominator not stated | Meta publishes no opt-in figure; conflicts with the module's 50 percent vendor figure |
| Airbridge, citing Purchasely 2025 | Prompting after signup or paywall gave better opt-in than prompting at first launch | No sample or vertical | No Meta statement |
| Airbridge | Android share of paid installs rose from 43 to 51 percent; Android paid installs grew 57 percent year over year; North America UA ad spend fell 40 percent year over year | 1.7 billion paid installs, 2,900 subscription apps; period not stated | No Meta statement; context for where app budgets moved |
| Airbridge | Growth of 423 percent in the Indian subcontinent, 77 percent in Latin America, 96 percent in Eastern Europe, 197 percent in the Middle East | Period not stated; spend context | No Meta statement |
| Airbridge | In Health and Fitness the top five apps' share of UA spend rose from 54 to 73 percent | One measurement period, dates not given | No Meta statement |
| Airbridge, opinion | Keep a library of about 100 creative variants for enough test data; Meta's algorithm favours 1-2 creatives per ad group; set daily budget to at least 10 times target CPA; about 50 percent of viewers scroll past a video ad by 3 seconds | Subscription app teams; no test shown | The 10x budget rule is consistent with Meta's budget guidance; the other claims are not on a Meta page |

Sources: F48–F50, F353–F361

#### Account quality and enforcement
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| WeTracked (vendor), 2026 | Enforcement is largely automated; ads are often restricted by AI systems before human review | Opinion; no sample | Meta says it relies mainly on automation for ad review; "before human review" is not stated by Meta |

Sources: F106

## Field hypotheses (untested)

#### Special ad categories (creator videos [S])
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video, Meta Ads Special Ad Categories | Meta checks category compliance using the landing page, creative visuals and ad copy | Submit the same ad with a clean and a regulated landing page in a test account and compare outcomes | Partly supported: Meta says the destination is part of review |
| Same video | The categories lock age to 18-65+, disable gender, remove ZIP targeting, need at least a 15-mile radius around a location, and bar detailed-targeting exclusions | Open a new ad set with the category on and read the options | Age, gender and ZIP match Meta's page; the radius and the exact age lock are only the video's; the exclusion limit matches the module's API note |
| Same video | A campaign not placed in a category when its copy, creative or page covers regulated topics is rejected | Compare with Meta's rule that an undeclared ad may be rejected | Consistent with Meta's wording that it will not run |
| Same video | Social issues, elections or politics ads need a "Paid for by" disclaimer and stay in the Ad Library for seven years | Check the authorisation flow and the Library | Not covered by any Meta page read; the module lists this as unread |
| Video on insurance agents | Insurance was officially classified under the category in January 2025; age is locked to 18-65+ at ad set level; gender, ZIP and some interest options are disabled | Look for insurance on the live category menu | Meta's page names financial products and services, not insurance (the module says the same); the lock and disabled options match the general rules |
| Video, 2019 history | The category was introduced in 2019 for financial, housing, employment and political ads to prevent discrimination; it removes ZIP, gender, age or birthday and relationship status options | Compare with the live menu | Purpose agrees with Meta's discriminatory-practices rule; the extra options are the video's |
| Same video | Putting ZIP code fields in lead forms under the category causes rejections | Submit a lead form with and without a ZIP field | No Meta statement; account data from one video |
| Videos on insurance | Trying to trick the rules risks permanent bans at identity and IP-address level | Not testable safely; see Meta's circumvention statement | Meta lists evasion as a reason to restrict, and does not mention IP-level bans |
| Video, app campaigns | Manual app campaigns can exclude ages under 25 at ad set level, while Advantage+ app campaigns need account-level exclusions | Try both in a test account | Not found on a Meta page read |
| Video, Click-to-WhatsApp | The Instagram account linked to the Page must be a professional or business account | Try linking a personal account | Not found on a Meta page read |

Sources: F31–F40, F44–F47, F367–F368, F370–F371

#### Special ad categories and data source categories (AI answers [A])
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Meta AI assistant answer | You have 60 days to confirm or assign data source categories before the largest category's restrictions are applied; uncategorised data gets the restrictions of the category with the most events | Read the dated notice in Events Manager | Agrees with the module and the Help page (60 days) |
| Same | Categories are found in Events Manager, Data Source Categories (a video says Settings, Manage Data Source Categories); the blocked-event list is in Diagnostics; assigned categories depend on topics, products and services linked to the source; a review request ends with an on-screen message and an email | Follow the path on a live account | Module has the review route; these paths are not on a Meta page read |
| Same | Meta says no fixed time for category reviews is published | Ask support for a time | Agrees with the module's unknown list |
| Same | In the EU, EEA and Switzerland, less-personalised ads use only age, location, gender and how a person engages with ads | Compare with the Help article, which the module says was not read | Not verified; see module section 2.6 |
| Same | A "Restriction on certain standard events" limits sharing of specific mid and lower funnel events, for example for Health and Wellness or Financial Service | Read Diagnostics | Same as the module's section 2.3; the events are not named |
| Video, Meta's New Data Restrictions | EU advertisers face full sensitive-category data limits and North American advertisers partial limits including a ban on lower-funnel events such as purchase and lead optimisation; restrictions cover health and wellness, financial services and politics | Check Diagnostics for a health source | Meta's page confirms restrictions exist; the full/partial split by region is the video's |
| Meta AI assistant answer | Advertisers must verifiably ensure people give consent before Business Tools enable Meta cookies: specific and informed, granular, as easy to withdraw as to give, toggles off and boxes unticked by default, scrolling is not consent, nothing stored or sent before an affirmative choice for visitors from the EU, EEA and UK, and consent should be recorded; the guide is not legal advice | Compare with Meta's consent pages read for module section 2.6 | Not verified on a Meta page here; see module section 2.6 |

Sources: F26–F29, F41–F43, F105, F333–F338, F339–F352, F372

#### App Tracking Transparency (creator video [S])
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video, Aggregated Event Measurement | If the prioritised event is not optimised for, ads risk losing delivery to opted-out iOS 14.5+ users | Compare delivery to iOS 14.5+ users in a campaign with and without the prioritised event | Opt-out applies to iOS 14.5 and later. Meta's page says website conversion campaigns need no AEM setup, and app re-engagement campaigns need an AEM-eligible app. Treat the delivery-loss warning as dated |

Sources: F369

## What is still not known

- Whether Special Ad Audience is still offered in 2026 and whether Lookalike Audiences are unavailable in every category (the news page is undated).
- Where in Ads Manager the non-discrimination certification is made, and whether it is the same as the customer-list certification the module reports as cancelled.
- Whether the "will not run" rule applies outside the US; the page speaks of US housing, employment and credit ads.
- Meta publishes no time for category reviews, as far as these pages show.

- Any Meta figure for the ATT opt-in rate, and whether the Singular figure counts users or devices.

- The names of the six states the 1 July 2023 SDK rule covers; the pages read for this update say only "these six states".
- Whether country-only values are recorded as geolocation in diagnostics, and how Meta resolves a conflict between a sent state and its own geolocation.

- Any rate at which re-reviews overturn rejections or pull approved ads; Meta says high engagement and negative feedback can trigger review but gives no thresholds.
- The "unexpectedly high engagement" level that triggers a review is not defined.

- How long after a block ends a domain returns to normal review, and how Meta decides that an ad account is "linked" to a domain.

- No page found says how long turn records are kept, or whether the endpoint covers Messenger.

- The values of the full body-style and vehicle-type lists and the supported-language list were not read.
- No page read says how often Meta refetches a scheduled feed beyond hourly, daily or weekly, or what happens to the catalogue when a fetch fails.

- The full list of the 14 component types was not read.
- No page read states whether UI skills are subject to a separate messaging policy review beyond the WhatsApp messaging policy.

## Open questions from the module, now answered

Checked on 2026-12-05: open questions listed in [13-policy-privacy](13-policy-privacy.md) that a platform page read for this knowledge base does answer, fully or in part.

- **Open question:** The module said it was unknown whether the certification field for customer lists in special categories has live meaning. A platform change log dated 2025-05-29 (v23.0) states the is_sac_cfca_terms_certified field should no longer be added to ad sets and the rollout of that requirement will not proceed [M] ([source](https://developers.facebook.com/documentation/ads-commerce/marketing-api/marketing-api-changelog/version23.0.md)). Where Advantage+ audience applies is still not known from a linked page.

## Check yourself

1. What happens to a US housing, employment or credit ad that has no Special Ad Category selected, and how does this differ from the module?
   **Answer:** It will not run. The module said such an ad "may be rejected".

2. Why can an app on an old SDK version not express the Limited Data Use choice?
   **Answer:** Since 1 July 2023, SDK versions below the minimums can no longer enable default Limited Data Use. Without a current SDK there is no Data Processing Options call to make, so the choice cannot be expressed.

3. If you send a country for Data Processing Options but no state, what does the developer page say happens?
   **Answer:** Meta geolocates. The module said a country requires a state.

4. Can an ad that was already approved be reviewed again, and will you be told?
   **Answer:** Yes. It can be picked after negative feedback, at random, or after unusually high engagement. You are told only if the ad now fails.

5. What happens when a domain is identified as violating or suspicious?
   **Answer:** It is blocked from ads for 60 days, and every ad pointing to it is rejected.

6. What is a conversation turn, and what is the endpoint for?
   **Answer:** One round of a chat, recorded with its timing, status and the steps the agent ran before responding. The endpoint is read-only, for debugging and checking the quality of the Meta Business Agent.

## Connects to

- [13 — Policy, privacy and account health](13-policy-privacy.md): the module this supplement updates
- [14 — Glossary](14-glossary.md): definitions of Limited Data Use and the new terms above
