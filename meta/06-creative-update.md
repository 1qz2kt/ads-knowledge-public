# 06 — Creative: December 2026 update

Verified on: 2026-12-05 · Supplement to [06 — Creative](06-creative.md) (verified 2026-12-01) · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (1 statement that said something was not known corrected from platform pages)

**How to use this supplement:** read it after the module, or jump from a module section to the section with the same number here. It lists only what is new, changed or better supported since the module was verified.

## Summary of changes

- Section 0 and 2.4: the ad creative screens in Ads Manager are being changed in a gradual rollout from October 2026, and some options move into Ad experiences, so your screen may not match a click path in the module. `[M]`
- Section 2.3: the url_tags macro `{{ad.name}}` is filled in when the ad link is shown to a viewer, and the name-based macros read a stored snapshot, so renaming an ad does not necessarily change what analytics receives. `[M]`
- Section 2.3: the API can set the top and bottom background colours of Stories ads as hex codes, for Stories placements on Instagram, Facebook and Messenger. It is not supported for Advantage+ catalogue ads or Collection ads. `[M]`
- Section 2.3: new rules for creating ads (a Page chosen at ad set level is pre-selected, an `X-Client-Idempotent-Key` header prevents duplicate creatives on retry, and preview links need specific access) plus new limits on moderating comments on Instagram ads. `[M]`
- Section 2.4: text generation produces up to five variations each of primary text and headline, with tone and blocked-word controls. Reporting does not show performance for individual text variations. `[M]`
- Section 2.4: prompt-based ad creation ("Prompts and responses") is limited to Sales campaigns with a website conversion location, on Facebook Feed, Reels and Stories only. `[M]`
- Section 2.4: Meta publishes three conversion figures for creative features (2 to 3% for background generation, 2% for video expansion, 13% for related media), with no method given and no way to compare them. `[M]`
- Section 2.4: an agency test of 50 campaigns reports a 23% better cost per conversion for Advantage+ creative on average, with a wide spread between campaigns. `[P]`
- Section 2.5: the flexible ad format is limited to Sales and App promotion in the API, while Meta's Help Centre says it is also available for Traffic and Engagement. New API limits apply (at most five text entries per text type, one call-to-action type). `[M]`
- Section 2.8: a `creative_fatigue` webhook reports a LOW, MEDIUM or HIGH level and needs two calls with two different tokens. `[M]`
- Section 2.11 (new): secondary benchmarks for cost, click-through and return on ad spend, and a Motion sample of more than 550,000 ads in which about 5% become winners. `[P]`

### New terms

- [**text generation**](14-glossary.md#text-generation): an Advantage+ creative feature that takes your own primary text and headline and proposes up to five alternative wordings of each. `[M]`
- [**prompt-based ad creation**](14-glossary.md#prompt-based-ad-creation): building ad content from a written instruction you give the system, rather than from assets you supply (Meta's help page calls it "Prompts and responses"). `[M]`

## What changed, section by section

### 0 Changes since 1 December 2026
**Module section:** [06 — Creative, sections 2.3 to 2.8](06-creative.md) · **What changed:** new tracking macro detail, a Page pre-selection rule, a staged rollout of ad creative screens

| Date | What changed | Where it matters (module section) | Tag |
|---|---|---|---|
| Not dated on the page (as of December 2026) | The url_tags macro for the ad's name, `{{ad.name}}`, is filled in with the ad's name at the moment the ad link is shown to a viewer. Five sibling macros exist (section 2.3 below) | 2.3 Formats and specifications | [M] |
| Not dated on the page (as of December 2026) | When a Page was already chosen at ad set level, the ad opens with that same Page pre-selected | 2.3 Formats and specifications (creating the ad) | [M] |
| From October 2026 | The ad creative screens in Ads Manager are being changed in a gradual rollout, and some options move into a section called Ad experiences. Your account may show the old or the new layout, so a click path in this knowledge base may not match your screen | 2.4 Advantage+ creative; 2.5 Flexible ads | [M] |

Sources: F1–F3

## Practitioner evidence on these changes

#### Changes since 1 December 2026 (practitioner view)
Two practitioner accounts bear on how to read the rollout above; neither is an official rule.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Agency client brief reported by Marketing Brew, 7 April 2026 | A client brief of 300 creative assets under one concept grew to 1,000 assets when planned across 4 personas with 5 new concepts each `[P]` | Account data; The Charles Group (agency); vertical not stated | Adds a number to the module's concept-versus-variant point (4 personas × 5 concepts = 20 concept-persona pairs, so 1,000 ÷ 20 = 50 assets per pair `[I]`) |
| Author of a 50-campaign test, 26 November 2025 | Start with 20 to 30% of budget in Advantage+ campaigns and scale after testing `[P]` | Opinion; based on the author's own 50-campaign test; region not stated | Partly supported by the platform's advice to review previews and turn off options you do not want; the platform gives no budget split |

Sources: F4, F5

#### Advantage+ creative: what practitioners measured
The largest new dataset is one agency's test of 50 campaigns, published 26 November 2025. It is vendor-side opinion and own data, not a controlled experiment.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Synergist Digital Media (agency), 26 Nov 2025 | Advantage+ Creative averaged a 23% better cost per conversion than manual campaigns `[P]` | 50 campaigns, about USD 2.1M total spend, e-commerce, B2B and lead gen, past eight months; region not stated | Meta gives no comparable average; module 3.4 has only Meta's 22% ROAS claim |
| Same test | 14 of 50 campaigns improved by 40% or more; 4 had 8 to 15% higher cost per acquisition than manual controls; 11 changed by no more than 5% either way `[P]` | Versus manual controls. 50 − 14 − 4 − 11 = 21 campaigns remain unreported `[I]` | The average hides a wide spread; the 23% average is therefore not what a typical campaign got |
| Same test | Three of the four underperformers were B2B companies selling technical products `[P]` | 4 of 50 campaigns | No platform statement |
| Same test | Campaigns letting the AI modify headlines and primary text with brand safety guardrails averaged 19% better than locked-text campaigns; one finance client's best AI-rewritten headline did 28% better with approved regulatory terms left unchanged `[P]` | Own test; one finance client | Matches the platform's block-words and tone controls (above) |
| Same test | With little creative input the AI made minor changes and performance stayed flat; 10 to 15 distinct concepts recommended before running; one outdoor-gear client saw 247 combinations tested; mismatched image and headline pairs beat logical pairs by 31% for that client `[P]` | One campaign; opinion; one client | Extends the module's point that variants of one concept add little |
| Same test | Early results from three campaigns suggest Advantage+ Creative works well together with Advantage+ Shopping `[P]` | Three campaigns; early | No platform statement |
| Marketing Brew, 7 April 2026 | Meta said that as of March, opting out of Advantage+ creative is saved for future campaigns; a media buyer at an agency says marketers are often opted into new AI features without choosing them `[P]` | Quotes a Meta spokesperson; opinion | Same two sides as module 3.4 (unresolved) |
| Marketing Brew, 7 April 2026 | Meta says advertisers who opt out of AI features are not penalised and delivery optimises to the objectives set; manual controls beyond certain thresholds may switch a campaign to Advantage+ off, reducing automation benefits; threshold values are not disclosed `[P]` | Spokesperson statements; not independently verified | The threshold values appear on no platform page read |
| Marketing Brew, 7 April 2026 | Meta says Andromeda changes in Q3 2025 gave a 14% improvement in ads quality on Facebook; Hawke Media says Advantage+ makes up 60 to 70% of its Meta spend; a growth agency says Meta's built-in creative AI did worse than its third-party systems `[P]` | Statements and agency data; no figures for the last | Adds; no method |

Sources: F66–F72, F82, F157–F164, F169–F176

#### Flexible ads
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Synergist Digital Media (agency), 26 Nov 2025 | Keep about 60 to 70% of creative flexible for the AI, with logo, claims and regulatory language locked `[P]` | Opinion from the 50-campaign test | Platform gives no share; consistent with the block-words control in 2.4 |

Sources: F82

## Field hypotheses (untested)

#### Changes since 1 December 2026
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video on Advantage+ Audience, 2026 `[S]` | After the Andromeda retrieval change, advertisers must upload about 10 to 15 or more creatives because creative now drives targeting | Compare delivery share and cost per result in two matched ad sets, one with 3 distinct creatives and one with 12 | Consistent in direction with the module's section 2.1 (the ad shapes who sees it); the platform names no number of creatives |

Sources: F6

### 2.3 Formats and specifications
**Module section:** [06 — Creative, section 2.3](06-creative.md) · **What changed:** new feature (tracking macros, story backgrounds, preview sharing, creation steps); more detail on API creation

#### Tracking parameters on the ad link: url_tags
**What it is.** A **url_tag** is a text string that Meta appends to the link people reach when they click your ad, so your website analytics can tell which campaign, ad set and ad sent the visit. It is set on the ad creative in the Marketing API (the programming interface for Ads Manager) `[M]`.

**How it works.** You write ordinary parameters as name=value pairs. When you give several pairs, they are joined by the `&` character `[M]`. Instead of typing a fixed value you can use one of six macros (placeholders that Meta fills in): `{{campaign.id}}`, `{{adset.id}}`, `{{ad.id}}`, `{{campaign.name}}`, `{{adset.name}}` and `{{ad.name}}` `[M]`. Meta replaces `{{ad.name}}` with the ad's name when the link is rendered for the viewer `[M]`. The name-based macros read the value from a stored snapshot, not from the name as it is today in your account `[M]`.

*Worked example `[I]`.* The string `utm_source=facebook&utm_campaign={{campaign.name}}&utm_content={{ad.name}}` has three pairs joined by two `&` characters. A viewer who clicks an ad named "Spring-video-A" in a campaign named "Spring-sales" lands on a link ending `utm_source=facebook&utm_campaign=Spring-sales&utm_content=Spring-video-A`. Because name macros come from the stored snapshot, renaming the ad in Ads Manager later does not necessarily change the value that analytics receives; compare names in your analytics with the snapshot, not with the live name.

**Decision it drives.** Whether to use IDs or names in tags. IDs never contain spaces or special characters and do not depend on the name snapshot; names are readable. **Common mistake:** assuming a renamed ad appears under its new name in analytics straight away.

Sources: F1, F9–F11

#### Story background colours
**What it is.** A Stories ad is vertical (9:16). If your image or video does not fill the screen, the space above and below is a background. The API lets you set that background as a **hex colour code** (a six-character code such as `#1A1A1A` that names a colour) separately for the top and for the bottom `[M]`.

**Where it works.** The setting (called Customize Stories) works for all Stories placements on Instagram, Facebook and Messenger, and for single-image ads, video ads and ads that use placement asset customisation `[M]`. It is not supported for Advantage+ catalogue ads or Collection ads `[M]`. Note: the module's list of placements records a removal of Messenger Stories (section 2.3 sources); the developer page still names Messenger, so check the placement list in your account before relying on it.

**Decision it drives.** Choose a top and bottom colour that match the creative's edge so that a letterboxed (padded) image does not show a mismatched bar. *Example `[I]`:* a 1:1 product photo on a white studio background shown in a 9:16 placement leaves two empty bands; setting both to white (`#FFFFFF`) hides the join.

Sources: F7, F32, F33, F79, F80

#### Creating an ad through the API, and Instagram specifics
Instagram ad requirements are similar to Facebook's but have exceptions, including the recommended aspect ratio, size and cropping, so check them separately `[M]`. An Instagram ad creative can be created inline with `object_story_spec` (a required parameter holding the creative's specification, such as the Page, the media and the text) and `call_to_action` `[M]`. A creative request carries the ad name, message, image or video URLs, call-to-action buttons and destination URLs `[M]`. If a request must be retried after a network failure, send the `X-Client-Idempotent-Key` header so the retry does not create a duplicate creative `[M]`.

*Why the key matters `[I]`.* Without it, a request that reached Meta but whose reply was lost looks, to your code, like a failure; a naive retry then creates a second identical creative. With the key, Meta can recognise the repeat.

The `instagram_permalink_url` link for a post, opened in a website, shows something different from what people see in the mobile app `[M]`.

**Comments on Instagram ads (new rules for moderation).**
- Post moderation is not available for Instagram Stories `[M]`.
- Comment moderation does not work with Advantage+ catalogue ads `[M]`.
- Age-restricted media and their comments cannot currently be retrieved through the Graph API `[M]`.
- Managing comments through the Instagram Graph API needs additional permissions `[M]`.
- For an ad boosted from an existing post, reading the comments edge on either media ID returns both organic and non-organic (paid) comments. For an ad not boosted from a post, the effective Instagram media gives only non-organic comments `[M]`.
- The `ordered_comments` edge returns comments in Instagram's display order and can cover every Instagram media item of a multi-media ad `[M]`.

Sources: F8, F12–F17, F107–F113

#### Creating an ad in Ads Manager, previewing and sharing a preview
1. Create ads in Ads Manager on a desktop web browser `[M]`. The ad is created only after the campaign and ad set settings are complete `[M]`.
2. Choose Create ad, then select the ad format `[M]`. In Ad setup you pick one of three ways to build the ad `[M]`. Type an ad name in the Ad name box; use a name that helps you identify the creative later `[M]`.
3. In Identity, choose the Facebook Page and Instagram account that represent the business `[M]`. If a Page was already chosen at ad set level, it is pre-selected `[M]`.
4. For a single image or video ad, click Set up creative, then choose Image ad or Video ad; fill primary text, headline, description and destination URL `[M]`. For a carousel (two or more scrollable cards, each with its own media, headline, link and description) click Add cards, then Add image cards or Add video cards; a carousel needs at least two cards `[M]`. The collection format requires a product catalogue `[M]`.
5. Turn on the Ad preview toggle to see the ad as people would see it, then publish when you are satisfied `[M]`. Meta recommends checking and approving the previews of all ads before they go live `[M]`.

**Sharing a preview.** You can check an ad on different placements by generating an ad preview link `[M]`. Sharing needs one of: at least partial access to the catalogue, at least partial access to the business portfolio, or advertiser access to the ad account `[M]`.

**Why a preview can differ from the live ad.** Rendering and interaction depend on device, format and other factors `[M]`. If the ad's text is left blank, the preview may show text pulled from the destination website `[M]`. If the ad uses an existing Facebook Page post, its creative text cannot be edited `[M]`.

**Destination warnings.** A warning appears when ads in the same campaign have a destination not supported for the chosen objective or conversion location; the warning icon gives guidance `[M]`. In an Awareness campaign with WhatsApp Status ads, WhatsApp Status stays in the placements section even when some destinations are unsupported `[M]`.

**Catalogue crops (scoped).** For Advantage+ catalogue ads on Instagram Stories, images are cropped to 1:1 whatever their original size, and non-square catalogue images on Instagram are cropped when displayed.

Sources: F2, F18–F27, F41, F94, F121, F123–F132, F183

#### Formats and specifications
Creator-video claims, relayed through a notebook tool; treat each as a claim to test.
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creative testing video (Jon Loomer), 2026 `[S]` | Under Andromeda, creatives must vary in format (static, video, carousel), video length, primary text and headlines | Run one ad set with four variants of one format and another with four formats; compare delivery share | Direction matches the module's concept-versus-variant guidance; no platform figure |
| Creative testing video, 2026 `[S]` | On broad targeting, creative text and visuals drive targeting more than ad set demographic settings | Change only the creative in two matched ad sets and compare who is reached (age and gender breakdown) | Consistent with module section 2.1 |
| Catalogue ads video, 2025 `[S]` | Catalogue ads support a single image or video for one product and a carousel for slideshows; the collection format creates an Instant Experience and can auto-make cover videos from product images | Create one of each in a test catalogue and read the preview | Partly matches the platform's pages: three catalogue formats (single image, carousel, collection) `[S]` |
| Custom DPA feed video, 2026 `[S]` | Standard 4:5 product images show white bars unless custom frames or feed treatments are used; standard feeds with white backgrounds go stale and limit reach; custom video feeds can carry product videos in the spreadsheet feed | Preview the same product with and without a frame on Instagram Stories | The platform says catalogue images are cropped to 1:1 in some placements (above); the white-bar claim is not on a page read |
| Catalogue ads video, 2026 `[S]` | Catalogue image templates let you add logo or discount PNG badges, crop non-square images and choose background colours | Open the template step in a test catalogue ad | Not found on a platform page read |
| Catalogue ads video, 2026 `[S]` | Pixel and Conversions API data trigger carousels that match a user's browsing history; Meta AI shows the product the user is likeliest to buy first | Compare the first card shown with the viewer's last viewed product in a test | Matches the general catalogue logic in [07-catalog-commerce](07-catalog-commerce.md); no platform figure |

Sources: F28–F31, F180–F182, F184–F187

### 2.4 Advantage+ creative
**Module section:** [06 — Creative, section 2.4](06-creative.md) · **What changed:** new feature (text generation limits and prompts and responses); new numbers (Meta claims); more evidence

#### Text generation
**What it is.** [**Text generation**](14-glossary.md#text-generation) is an Advantage+ creative feature, in plain words a writing assistant: you give Meta your own primary text and headline and it proposes alternative wordings. Precisely, it can produce up to five variations each of primary text and headline from your original text `[M]`. Meta shows a variation only when it predicts the variation can improve performance `[M]`. The module already says it uses a Llama model and is opted in with `text_generation` through the API.

**Where it is available.** In Meta Ads Manager, on the Facebook Page and in Meta Business Suite `[M]`. It is being rolled out gradually, so it is not in every region or language `[M]`. Text variations with and without personas (versions aligned with how you speak to customers) are currently available only when your primary text is in English, Portuguese or Spanish `[M]`. You can choose to generate variations using personas `[M]`.

**Controls.** When you add branding to an ad, you can set the text tone and block specific words `[M]`. After branding is applied you can still edit your ad at any time `[M]`. Meta is currently testing whether text generation can reflect a brand's tone using key selling points from past campaigns `[M]`.

**Reporting limit.** Reporting is based on the single ad, so performance is not shown for individual text variations `[M]`. *Consequence `[I]`:* a test of five headlines inside one ad cannot tell you which headline won; use separate ads in an A/B test (module 2.7) for that.

**Who may not get it at once.** Advertisers in financial services, pharma and health, housing, employment, credit, social issues, elections and politics, and some countries, may not have immediate access to all generative AI features `[M]`. The Ad Creative Generative AI Terms apply to the existing generative features, including text generation, and to future ones `[M]`.

Sources: F45–F54, F133–F136

#### Prompts and responses (prompt-based ad creation)
**What it is.** [**Prompt-based ad creation**](14-glossary.md#prompt-based-ad-creation) means building ad content from a written instruction you give the system, rather than from assets you supply. Meta's help page for it uses the name "Prompts and responses". The pages read here set out who can use it but do not describe its output, so how the responses look is not stated here (see "What is not known").

**Who can use it, step by step.**
1. Your account must have it: prompts and responses may not yet be available to every account `[M]`.
2. The campaign objective must be Sales; choose it and click Continue `[M]`.
3. At the ad set's Conversion section, pick one supported website conversion location: website, website and app, website and calls, or website and in-store `[M]`.
4. The ad may run only on Facebook Feed (including the Friends tab), Facebook Reels and Facebook Stories `[M]`.
5. A carousel ad needs at least two cards before you set up the feature `[M]`.
6. Turn the Prompts and responses toggle on (blue means on). Turning it on means you agree to the Meta Ad Creative Generative AI Terms `[M]`.

Sources: F55–F62, F137

#### Previews, switching off, the API and the AI logo
- Advantage+ creative tools appear in Ads Manager when you add an image or video or build a catalogue ad `[M]`. Some enhancements may be on by default; any can be turned off at any time, including from the preview `[M]`. The preview shows examples of possible versions, not every media variation `[M]`. Advanced preview shows all placement variations and how Advantage+ creative may adapt the ad `[M]`. When text generation is used, the preview may show variations predicted to improve performance `[M]`.
- The Marketing API currently supports opt-in and opt-out for Advantage+ creative, and previews for some features `[M]`.
- Features that use generative AI show an AI logo under the feature name `[M]`.
- Story backgrounds cannot be customised for Advantage+ creative for catalogue ads (see 2.3) `[M]`.
- From October 2026 the ad creative screens are being changed gradually and some options move to Ad experiences (section 0) `[M]`.

#### Meta's own results figures (as of December 2026)
Meta's creative page states these; Meta presents them as published figures, not guaranteed results, and the method is not given `[M]`.
| Feature | Figure on the page |
|---|---|
| Background generation, Advantage+ catalogue ads | 2 to 3% conversion lift |
| Video expansion, Facebook Reels | 2% conversion lift |
| Related media | +13% more conversions |

Meta also says advertisers using its video generation tools saw conversion rates more than 3% higher in tests (relayed from its Q1 2026 earnings call by a third-party blog) `[P]`; the module's section 3.4 already records the 3% claim.

*Why the figures cannot be compared `[I]`:* each one has a different baseline, feature and placement, so they cannot be added or ranked.

Sources: F34–F40, F42–F45, F93, F122, F151

#### Advantage+ creative
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creative testing video (Jon Loomer), 2026 `[S]` | Using 5 primary texts and 5 headlines can generate thousands of variations from one ad; the music enhancement lets you choose up to five tracks | Count the options offered in the enhancement screen | The platform says up to five variations each of primary text and headline for text generation (above) |
| Same video `[S]` | Meta AI video translation covers Spanish, Portuguese and Hindi with lip-sync | Check the translation option on a test video | Contradicted for ads: the platform's voiceover translation is English to Spanish only, an AI voice similar to the speaker, for single videos in Facebook and Instagram Feed and Reels; Portuguese, Hindi and lip-sync are not listed for ads |
| Catalogue video, 2026 `[S]` | Dynamic Media, placement adaptation, generated backgrounds and info labels change uploaded catalogue visuals automatically; Advantage+ Sales campaigns support multiple ad sets | Compare the catalogue preview with the source image | Partly matches the module's enhancement list |
| Ads Manager observation (video), 2026 `[S]` | A breakdown compares original images against AI-generated images | Look for it under Breakdown in a test account | Not found on a platform page read |
| Meta AI assistant answers `[A]` | Meta's updates to its commercial, catalogue, self-serve ad and generative AI terms are paused and will not take effect on 20 November 2026 | Read the current terms page and note its effective date | Not verified against a platform page; the platform page says only that the Terms apply to existing and future features |

Sources: F63–F65, F73–F78

### 2.5 Flexible ads
**Module section:** [06 — Creative, section 2.5](06-creative.md) · **What changed:** new rule (objectives, API limits); more evidence

#### Which objectives allow the flexible ad format
**The module says** the flexible format is for Sales and App promotion and that Meta's Help page for it had not been read. **What is true now (as of December 2026):** the platform's pages disagree by where you look, and both are correct for their own scope. The Marketing API page for the flexible ad format supports only `OUTCOME_SALES` and `OUTCOME_APP_PROMOTION` `[M]`. Meta's Help Centre page "Available ad placements and ad formats by ad objectives" says the flexible ad format is available for Traffic, Engagement, Sales and App promotion campaigns `[M]`. Flexible media is a separate feature (module 2.5). **What to do differently:** if you buy through the API or a tool built on it, plan for Sales and App promotion only; if you build in Ads Manager, check whether the format is offered for Traffic and Engagement in your account.

#### API rules for building a flexible ad
- Several creative assets are supplied through `creative_asset_groups_spec` `[M]`.
- Each asset group must contain at least one image or one video `[M]`.
- All call-to-action buttons in the ad must be the same type `[M]`.
- A group can hold at most five text entries for each `text_type` `[M]`.

*Worked example `[I]`.* A group with 10 images, 5 primary texts and 5 headlines is allowed (the text limit is per type), and its raw combinations are 10 × 5 × 5 = 250; the module's per-combination sample arithmetic therefore applies.

#### Story backgrounds
Customize Stories background colours work for single image ads, video ads and ads using placement asset customisation (see 2.3) `[M]`.

Sources: F79–F81, F117–F120

#### Flexible ads
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creative testing video (Jon Loomer) `[S]` | One flexible ad holds up to 10 images or videos | Count slots in a new flexible ad | Agrees with the module (up to ten) |
| Video "Why we turned off flexible ads", 2026 `[S]` | Bundling 10 assets helps high-volume brands get around Meta page limits; DTC brands instead create cloned or regional pages | Count live ads per Page before and after | Not covered by a platform page read; module has the 250 live ads per Page figure |
| Same video `[S]` | Flexible ads hide reporting on individual assets, so you cannot tell which creative drove results | Open Breakdown > Creative on a flexible ad | Disagrees with the module, which records per-image and per-video breakdowns from late 2025 and October 2026; check your account |
| Same video `[S]` | Flexible ads crop images in uncontrolled ways (1:1 stretched to 9:16) and place static images into carousels with poor layouts | Preview every placement in Advanced preview | Meta's flexible media detects cropping risk for images only (module 2.3) |
| Creative video `[S]` | Creatives can be customised per placement, for example 9:16 for Reels and Stories | Use placement asset customisation | Agrees with the module |

Sources: F83–F87, F178, F196

### 2.8 Creative fatigue
**Module section:** [06 — Creative, section 2.8](06-creative.md) · **What changed:** new feature (fatigue webhook for developers)

#### The `creative_fatigue` webhook
**What it is.** A **webhook** is a message Meta's servers send to an address you provide when something happens. Here, Meta tells your system about an ad's creative fatigue level so you need not check Ads Manager by hand `[M]`. The module's labels "Creative limited" and "Creative fatigue" describe the Ads Manager column; the webhook reports a level field.

**The level field.** `creative_fatigue_level` takes one of LOW, MEDIUM or HIGH `[M]`. How these levels map to the two Ads Manager labels is not stated on the page read (see "What is not known").

**Setting it up: two calls with two different tokens `[M]`.**
1. Subscription call, using an **app access token**, registers the `creative_fatigue` field and your callback URL `[M]`.
2. The `subscribed_apps` call must use an ad account admin token and runs once per ad account; repeat it for every ad account that should send events `[M]`.
3. Your callback endpoint must return `hub.challenge` for the subscription to succeed (this is the standard check that the endpoint belongs to you) `[M]`.

*Worked example `[I]`.* An agency with 12 client ad accounts needs one subscription call (one app, one callback URL) and 12 `subscribed_apps` calls, one per account, each with that account's admin token.

**Decision it drives.** Whether to send an alert or start a creative refresh automatically when a level reaches HIGH. **Common mistakes:** using one token for both calls; forgetting to repeat step 2 for a newly added account; an endpoint that does not return `hub.challenge`.

Sources: F88–F90, F114–F116

#### Creative fatigue
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creative testing framework video, 2026 `[S]` | An automated rule that flags a 15% ROAS drop protects accounts from fatigue | Create a rule on a test ad set and record how often it fires before the cost-per-result label appears | Meta itself uses cost per result (twice the past cost) for its label; no ROAS rule is stated |
| Post-Andromeda strategy video, 2026 `[S]` | When creatives are consolidated in one ad set, ads for every awareness stage are needed to prevent high frequency; up to 32 active creatives in one campaign-budget-optimised ad set maximises learning; duplicating creatives between test and scale campaigns creates overlap and duplicate bidding | Run two structures with equal budgets for two weeks and compare frequency | Consistent with the module's consolidation advice; the 32 figure is not on a platform page read |
| Creative testing video, 2026 `[S]` | Launch new creative batches weekly; top messaging themes rotate about every two months with seasons; high-click-through "clickbait" ads cause temporary overspend because of past conversion rate assumptions | Record theme winners by month; compare spend before and after a high-CTR ad | No platform statement |

Sources: F91, F92, F190–F192, F194, F195

### 2.11 Creative statistics and benchmarks (new)
**Module section:** [06 — Creative, sections 3.2, 3.3 and 3.9](06-creative.md) · **What changed:** new numbers; new section for benchmarks

**A warning first.** Every figure below is secondary: it comes from a blog, an agency or a vendor repeating or collecting data, not from Meta's own pages, unless it is marked `[M]`. Samples, periods and definitions differ between sources, so figures cannot be added together or used as targets. Use them to see which way a number tends to move, then build your own baseline.

#### Meta's own figures
Meta states +2% conversions for video expansion on Facebook Reels, as a published figure, not a guarantee `[M]`. See 2.4 for the two other Meta figures. Meta recommends comparing hook rate with your own account history rather than a public benchmark; this comes from Meta's AI assistant, which attributes it to Meta, and is unverified `[A]`. The assistant also says the hook-rate article has no benchmarks by format (Reels, Feed, Stories) `[A]`.

#### The benchmark tables
All rows in this section are `[P]` from one benchmark blog dated 25 September 2026 unless another source is named. Meta's own pages give none of these.

#### Averages and medians
| Who and when | What they found | Conditions | How it relates to the official rules |
|---|---|---|---|
| Coupler.io blog, 25 Sep 2026 | 2026 averages: cost per click (CPC) USD 0.60 for traffic campaigns; cost per lead (CPL) USD 27.39 for lead campaigns; ecommerce return on ad spend (ROAS) 1.88 | Aggregated third-party benchmarks, all accounts, global, sample not stated | No Meta benchmark exists to compare |
| Same blog | SaaS and cloud advertisers on Facebook: click-through rate (CTR) 1.40%, CPC USD 2.02 from July 2025 to July 2026; CPL USD 80.08 against USD 44.10 globally | SaaS and cloud companies; sample not stated | The CPL gap is 80.08 − 44.10 = USD 35.98, or 80.08 ÷ 44.10 = 1.82 times `[I]` |
| Triple Whale data, via the same blog | Medians for ecommerce on Meta: CPM USD 15.06, CTR 2.39%, conversion rate 1.53%, cost per acquisition (CPA) USD 38.99, ROAS 1.88, average order value (AOV) USD 73.36 | Median ecommerce brands, 2026, year-on-year changes shown | Consistency check `[I]`: AOV ÷ CPA = 73.36 ÷ 38.99 = 1.88, which equals the ROAS shown. Chaining the other medians gives cost per click 15.06 ÷ (1,000 × 0.0239) = USD 0.63 and CPA 0.63 ÷ 0.0153 = about USD 41.18, close to but not equal to 38.99, because medians of separate metrics are not from one account |
| Triple Whale | CTR rose in all 17 ecommerce verticals, CPM in 16 of 17 and CPA in 14 of 17 year on year; in Electronics CTR rose 21.5% while conversion rate fell 15.7% | Year-on-year, 2026 | A rising CTR with a falling conversion rate means more clicks of lower intent `[I]` |
| Triple Whale | Brands put 66.88% of their total ad budget on Meta | Ecommerce brands, 2026 | No platform comparison |
| Meta earnings calls, via the blog | Average price per ad up 12% year on year in Q1 and Q2 2026, with impressions up 19% then 14%; GEM ranking model and language-model understanding raised Facebook ad clicks 8.3% and conversions 15.7% in Q2 2026; incremental attribution model gave 24% more incremental conversions than standard attribution in Q4 2025 | Meta's own statements, secondhand through a blog | The 15.7% figure is not the same as the Electronics 15.7% fall above; they are unrelated |
| DataReportal citing Meta planning data, Oct 2025 | Facebook potential ad reach 2.35 billion people | A planning estimate, not delivery | Not a delivery figure |
| Indian apparel brand Underneat (Meta case study) | 13% incremental purchases and 16% more add-to-cart conversions after moving to Advantage+ sales campaigns | One brand; period not stated | A single-brand case, not a benchmark |

Sources: F96–F99, F102, F103, F143, F150, F152, F153, F155, F156

#### Winners, hit rates and invalid traffic
| Who and when | What they found | Conditions | How it relates to the official rules |
|---|---|---|---|
| Motion benchmark, 2026 | A "winner" is an ad that gets at least 10 times the account's median spend; about 5% of Meta ads become winners and about half get little or no spend | More than 550,000 Facebook and Instagram ads, about USD 1.3 billion spend | Newer, larger sample than the module's March 2026 Motion report (about 500,000 ads, over USD 1 billion); the 10-times definition fills a gap the module noted |
| Motion | Hit rate (share of ads that become winners): text-only 11.60%, product image with text 8.75%, user-generated content 7.56% | Same sample | Matches the module's section 3.3 values |
| Lunio vendor report (sells click-fraud protection) | 8.20% of Meta ad clicks are invalid (a vendor estimate, not a precise waste figure); lead generation campaigns show 32% higher invalid-traffic rates than transactional ones | 2.7 billion paid clicks across five platforms | Invalid clicks are not the same as Meta's own invalid-activity filtering; no Meta figure |
| Blog author | Check Meta's status page before rebuilding a campaign when results fall suddenly; the status history lists 20 resolved incidents in 2026 (12 delivery, 6 creation or editing, 2 reporting) | Counts from Meta's Ads Manager status history; opinion for the advice | 12 + 6 + 2 = 20 `[I]` |
| Blog author | If CPM rises while CTR stays stable, read it as auction or audience pressure; if clicks stay stable but onsite engagement weakens, read it as traffic quality or landing-page trouble; Ads Manager conversions and ROAS can fall after the March 2026 attribution change even when backend revenue moves much less | Opinion; Facebook | See [10-measurement](10-measurement.md) for attribution; not an official diagnostic order |
| Blog, quoting Meta | From March 2026 website and in-store conversions count as click-through conversions only when someone clicks a link; the engaged-view threshold for video ads dropped from 10 seconds to 5 seconds | Reported as part of the March 2026 attribution change | Matches the platform's attribution statements recorded in module 10 `[P]` |

Sources: F100, F101, F140–F142, F144–F149, F154

#### What agency account data says about creative volume and variety
| Who and when | What they found | Conditions | How it relates to the official rules |
|---|---|---|---|
| Synergist Digital Media, 26 Nov 2025 | After one Shopify brand created 15 genuinely different concepts, CPA improved 47%; its first setup with 5 product images on different backgrounds gave an 11% bump | One brand; period not stated | Supports the module's concepts-over-variants point; one case |
| Same author | Reshooting videos with bold text overlays and visual metaphors in the first second raised CTR 34% for one B2B SaaS client, while the original talking-head videos had minimal impact; the first 1 to 2 seconds of video must work as a static image | One client; opinion | Consistent with the hook-rate logic in module 2.9 |
| Same author | For one luxury goods client, engagement-optimised automatic enhancements raised CTR 12% but the brand team ended the campaign | One client | Shows a higher CTR need not mean a better outcome for the brand |
| Same author | Campaigns that kept performance added new assets every 2 to 3 weeks; recommends 3 to 5 new concepts per month, a 30 to 40% higher creative production budget when planning 2026, and says campaigns under USD 1,000 a month do not give the AI enough data | Opinion from the 50-campaign test; manual testing time cut by about 60% | Meta gives no monthly budget minimum or refresh interval |

Sources: F104–F106, F160, F165–F168, F170

#### Creative statistics and benchmarks
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video, 2026 `[S]` | Full-funnel creative diversity requires supplying top-of-funnel and bottom-of-funnel messages for Meta to allocate; Meta gives about 4 times more spend to lower-ROAS top-of-funnel ads, reaching 61% net new website visitors | Split spend by funnel stage in a breakdown for four weeks | Not on a platform page read |
| Same video `[S]` | Creative diversity needs distinct messages, visual contrast and different customer-persona angles inside ad sets | Label ads by message and angle; count distinct angles per ad set | Matches the module's concept definition |
| Case-study video, 2026 `[S]` | Reusing existing ad posts with high social proof and engagement improves conversion performance | Run a post-ID ad against a new-creative ad with matched budgets | Meta's existing-post ads keep their likes and comments; no performance claim is stated |

Sources: F188, F189, F193, F197

## What is still not known

- What the "Prompts and responses" feature produces, and how its responses are shown, is not described on the pages read (2.4).
- How the `creative_fatigue_level` values LOW, MEDIUM and HIGH relate to the Ads Manager labels "Creative limited" and "Creative fatigue" is not stated (2.8).
- Which Ads Manager screens the October 2026 rollout of ad creative changes has reached in a given account, and which options move to Ad experiences, is not listed (section 0).
- Whether Messenger Stories still accept background colours: the developer page states the top and bottom background colours can be set as hex codes for all Stories placements on Instagram, Facebook and Messenger `[M]` ([source](https://developers.facebook.com/documentation/ads-commerce/instagram/ads-api/guides/customize-stories.md)), while the module records a Messenger Stories removal (2.3).
- The threshold values at which manual controls switch a campaign to Advantage+ off are not disclosed (2.4).
- Whether the paused terms update (reported only by Meta's AI assistant) is real is not confirmed on a platform page (2.4).
- Whether the flexible format is offered in Ads Manager for Traffic and Engagement in every account, given the API supports only Sales and App promotion (2.5).
- Meta publishes no creative benchmarks (CTR, hook rate, hold rate by format) and no method for its own conversion-lift figures (2.11).

## Open questions from the module, now answered

Checked on 2026-12-05: open questions listed in [06-creative](06-creative.md) that a platform page read for this knowledge base does answer, fully or in part.

- **Open question:** The module said Meta does not say how many ads to launch per ad set or whether a new creative belongs in an existing or new ad set. A Meta page recommends fewer ads per ad set with diverse creative, up to ten creative assets in one ad, combining ad sets, and using multiple text optimisation and dynamic creative instead of many ad variants [M] ([source](https://www.facebook.com/business/help/2720085414702598)). Still not known: an exact number of ads, and whether a new creative should go into an existing or a new ad set.
- **Open question:** The module said no frequency, impression count or time for wear-out is given and the baseline behind past ads is undefined. A Meta page states that Creative limited shows when cost per result is above past ads but less than twice as much, and Creative fatigue when it is twice as much or more, and that exposure counts all recent exposures, including other campaigns from the same Page [M] ([source](https://www.facebook.com/business/help/1346816142327858)). Still not known: any frequency or time level, how far back past ads go, and the reason for the exemptions.
- **Section 2.5, 3.5:** The module said it was unclear whether dynamic creative supports Sales and App promotion objectives. A Meta page dated June 2024 states that Ads Manager may no longer let advertisers create dynamic creative ad sets with the Sales or App promotion objective, that existing campaigns were unaffected then, and that Meta recommends the flexible ad format instead [M] ([source](https://www.facebook.com/business/help/170372403538781), [source](https://www.facebook.com/business/help/303639570334185)). Still not known: the position after June 2024, WhatsApp Status exclusion, and the 250-ads-per-Page claim.

## Check yourself

1. You rename an ad in Ads Manager and your analytics still shows the old name in `utm_content={{ad.name}}`. Why can this happen?
   **Answer:** The name-based macros read the value from a stored snapshot, not from the name as it is today in your account. Using IDs avoids this. `[M]`
2. You test five headlines inside one ad with text generation. Can you tell which headline won?
   **Answer:** No. Reporting is based on the single ad, so performance is not shown for individual text variations. Use separate ads in an A/B test instead. `[M]` `[I]`
3. Which conditions must hold before "Prompts and responses" can be used?
   **Answer:** The account must have it, the objective must be Sales, the conversion location must be a supported website one, the ad may run only on Facebook Feed, Reels and Stories, a carousel needs at least two cards, and the toggle must be on, which means agreeing to the Ad Creative Generative AI Terms. `[M]`
4. An agency with 12 client ad accounts sets up the `creative_fatigue` webhook. How many calls does it need?
   **Answer:** One subscription call (using an app access token) and 12 `subscribed_apps` calls, one per ad account, each with that account's admin token. The callback endpoint must return `hub.challenge`. `[M]` `[I]`
5. For which objectives is the flexible ad format available?
   **Answer:** The Marketing API supports only Sales and App promotion. Meta's Help Centre page says it is available for Traffic, Engagement, Sales and App promotion, so check your account if you build in Ads Manager. `[M]`
6. Can you add together or rank Meta's three conversion-lift figures for Advantage+ creative features?
   **Answer:** No. Each figure has a different baseline, feature and placement, and the method is not given. `[M]` `[I]`

## Connects to

- [06 — Creative](06-creative.md): the module this supplement updates
- [01 — System model](01-system-model.md): creative shapes who sees the ad (supplement: [01 — System model update](01-system-model-update.md))
- [07 — Catalog and commerce](07-catalog-commerce.md): catalogue ads and their image cropping (supplement: [07 — Catalog and commerce update](07-catalog-commerce-update.md))
- [10 — Measurement](10-measurement.md): the March 2026 attribution change
