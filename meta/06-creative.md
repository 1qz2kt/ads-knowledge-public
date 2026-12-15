# 06 — Creative: what the ad itself does to delivery, and how to test it

Verified on: 2026-11-30 · Updated on: 2026-12-05 from later platform pages (sections 2.2 to 2.5, 2.8, 2.11, 3.2, 3.4, 3.5, 4, 5, 6 and 7; what changed is in section 8) · Tags: see [README](README.md#evidence-tags)

**Where this sits:** This module follows audiences. By now the chain in [01-system-model](01-system-model.md) is known (retrieval, ranking, auction, learning), and the advertiser's choices about structure, bidding and audience are set; the ad itself (pictures, video, words, the creators who appear in it) is the input the system reads and the one the advertiser changes most often. It also covers the tools Meta offers to change creative automatically, how to test creative fairly, and how to tell when it has worn out.
**Read first:** [00-foundations](00-foundations.md) (campaign, ad set, ad; click-through rate and cost per result), [01-system-model](01-system-model.md) (sections 2.3, 2.4, 2.8 and 2.10: what the system predicts, ad quality, retrieval, ad volume and the learning phase), [03-campaign-structure](03-campaign-structure.md) (placements, Advantage+ placements, campaign budget), [05-audiences](05-audiences.md) (Advantage+ audience), [10-measurement](10-measurement.md) (attribution, Conversion Lift).
**After this you can:**
- Say what Meta documents and what it does not about how creative decides who sees an ad, and name the only hard limits on ad count and ad assets.
- Pick the right aspect ratio and safe zone for each placement group, and know where the specifications disagree and which page to check.
- List the Advantage+ creative enhancements, find the switches that control them, and explain what the "AI info" label means.
- Design a creative test that Meta's own rules would call valid: one variable, enough time, enough budget, a result read at the right confidence.
- Read the "Creative limited" and "Creative fatigue" statuses, compute hook rate and hold rate from raw numbers, and separate Meta's definitions from practitioner rules of thumb.

## 1. The idea in plain words

Picture two shop windows on the same street. The street, the people walking past and the rent are identical. One window shows a list of prices; the other shows a person using the product. The two windows do not attract the same people, and a shopkeeper who changes the window changes who walks in. On Facebook and Instagram the ad is the window. Meta shows an ad to the people it expects to respond, and it learns what to expect partly from the ad itself and partly from how people react to it.

Nobody knows in advance which window will work, so the practical job is to make several, show them, and let people's reactions decide. That raises two problems. The first is balance. Make too many windows and none is shown enough times to judge; make too few and you may never find the good one. The second is wear. A window that works today is shown to the same people again and again, and after a while it stops working, so new windows have to arrive before the old ones tire.

Creative work is therefore a loop: invent genuinely different ideas, test them fairly, notice when one is wearing out, and replace it. Each step has a mechanism behind it, and this module explains each one.

Meta also offers machines that change creative for you. They crop a picture to fit a screen, add music, write text variations, translate a voiceover or animate a still image. These can help, but they change what people see under your name, so you need to know which switches exist, which are on, and what label the public sees on an ad that used generative AI.

The module also covers ads that run from a creator's account, which borrow the creator's audience and credibility, and the few video measurements Meta defines, together with the ratios practitioners build from them. Throughout, one rule helps: Meta publishes very few numbers about creative. Where a number appears, the text says whether it is Meta's or someone's opinion.

### Key terms used in this module

Each term is given in plain words first, then precisely. Terms already defined in the modules listed under "Read first" (ad set, learning phase, total value, estimated action rate, ad quality, retrieval, ranking, Andromeda, placement, CPM, click-through rate) are used without being defined again.

[**Creative**](14-glossary.md#creative). In plain words, everything a person sees of your ad: the picture or video, the words and the button. Precisely, the media (images or video), the text (primary text, headline, description), the call-to-action (CTA) button and, where relevant, the destination that together make up one ad `[I]`. Meta's Ads Manager groups these under "Ad creative" `[M]`.

[**Concept**](14-glossary.md#concept). In plain words, the underlying idea of an ad: what it argues and from which angle. Precisely, a practitioner term, not a Meta one. One vendor defines concept diversity by emotional angle (for example problem-focused, social proof, contrarian, storytelling) and says the same angle shown as video, static image and carousel is not a new concept `[P]`.

[**Variant**](14-glossary.md#variant). In plain words, one version of an idea that differs from its siblings in a smaller way: a new opening, a different crop, other words. Precisely, a practitioner term; one vendor counts about three to five ads per concept produced by hook swaps, opening-frame changes, aspect-ratio adaptations and copy variants `[P]`. Meta does not define "variant" as a creative term; for the product sense see [Product variant](14-glossary.md#product-variant).

[**Format**](14-glossary.md#format). In plain words, the shape of the ad: one image, one video, a swipeable row of cards, or a cover followed by products. Precisely, the layout types Meta documents: single image, single video, carousel (2 to 10 cards on Facebook Feed), and collection (a cover image or video followed by product images that opens a full-screen Instant Experience) `[M]`.

[**Aspect ratio**](14-glossary.md#aspect-ratio). In plain words, how wide the media is compared with how tall. Precisely, width to height; Meta's labels are 1.91:1 and 16:9 (horizontal), 1:1 (square), 4:5 and 9:16 (vertical), and 2:3 appears in some tables `[M]`.

[**Safe zone**](14-glossary.md#safe-zone). In plain words, the part of a tall screen where nothing covers your message. Precisely, the area of a vertical ad that stays clear of the app's own buttons, captions and the screen edge. Meta says to keep critical text and visuals comfortably inside it, because devices taller than 9:16 may zoom the creative and crop the edges `[M]`. Numbers for it are in section 2.3.

[**Placement asset customisation**](14-glossary.md#placement-asset-customisation). In plain words, giving each placement its own version of the media. Precisely, a feature in which the advertiser supplies different edits (for example a 9:16 video for Stories and Reels and a 4:5 or 1:1 one for Feed) and rules for where each is used `[M]`.

[**Advantage+ creative**](14-glossary.md#advantage-creative). In plain words, Meta's set of automatic changes to your images, video and text. Precisely, when turned on it optimises images and videos into versions the audience is more likely to interact with, and shows each person the variation most likely to get a response `[M]`.

[**Enhancement**](14-glossary.md#enhancement). In plain words, one switch inside Advantage+ creative, such as adding music or touching up an image. Precisely, one of the individual features Meta lists (30 of them); some use generative AI, some do not, some are on by default, and any can be turned off `[M]`.

[**Generative AI (in creative)**](14-glossary.md#generative-ai). In plain words, software that produces new pictures, video or words rather than only resizing what you gave it. Precisely, in Meta's creative tools it covers text generation, text improvements, background generation, image expansion and similar features, governed by supplemental Ad Creative Generative AI Terms `[M]`.

[**AI info label**](14-glossary.md#ai-info-label). In plain words, a small public note that an ad used Meta's generative tools. Precisely, ads created or significantly edited with certain Meta generative creative features may show "AI info" in the About this ad menu or next to the "Ad" label `[M]`.

[**Dynamic creative**](14-glossary.md#dynamic-creative). In plain words, you upload several pictures, headlines and texts and Meta mixes them. Precisely, an ad-level feature in which the advertiser provides several creative elements and Meta combines them into variations according to the elements and placements chosen `[M]`.

[**Flexible ad**](14-glossary.md#flexible-ad). In plain words, one ad that holds many assets and lets Meta choose the combination for each person. Precisely, Meta's recommended replacement for dynamic creative in Sales and App promotion campaigns; one ad can hold up to ten images or videos `[M]`. Meta's pages on it say which objectives allow it (section 2.5); the rest of the detail comes from practitioners `[P]`.

[**Flexible media**](14-glossary.md#flexible-media). In plain words, a switch that lets one image or video run on more placements than it was made for. Precisely, an automated feature that delivers a single image or video asset to additional placements when it may improve performance; it is a different feature from the flexible ad `[M]`.

[**Partnership ad**](14-glossary.md#partnership-ad). In plain words, an ad that runs from a creator's or partner's account instead of, or beside, the brand's. Precisely, formerly "branded content ads": a creator's or partner's handle runs the ad, the partner, the advertiser or both appear in the header, and the ad uses signals from both accounts `[M]`.

[**A/B test**](14-glossary.md#a-b-test). In plain words, a fair comparison of two versions where nobody sees both. Precisely, Meta's tool that compares two versions of an ad strategy by changing one variable (images, ad text, audience or placement), shows each version to a separate segment, and declares the better version `[M]`.

[**Statistical confidence**](14-glossary.md#statistical-confidence). In plain words, how sure the test is that the winner would win again. Precisely, Meta says confidence describes how consistent the outcome would be if the test were repeated; a confidence of 65% or higher marks an A/B winner, and 90% or higher is treated as statistically reliable for lift tests `[M]`.

[**Creative testing feature**](14-glossary.md#creative-testing-feature). In plain words, a tool inside an existing campaign that splits delivery between a small set of test ads. Precisely, a separate product from the A/B test tool whose setup, variant count, budget and winner rule are described, in the material read for this knowledge base, only by practitioners and Meta's AI assistant; no Meta page on it was read `[P]`.

[**Creative fatigue**](14-glossary.md#creative-fatigue). In plain words, an ad wearing out because the same people have seen it too often. Precisely, Meta's Delivery column shows "Creative limited" when cost per result is above that of past ads but less than twice as much, and "Creative fatigue" when it is twice as much or more `[M]`.

[**Creative diversity (column)**](14-glossary.md#creative-diversity). In plain words, a report on how alike the ads in an ad set look. Precisely, a column seen in the Ads Manager column picker on 30 November 2026, marked as in development; no Meta page documents how it is computed `(UI)` `[M]`.

[**3-second video play**](14-glossary.md#3-second-video-play). In plain words, a view that lasted at least three seconds. Precisely, the number of times a video played for at least 3 seconds, or nearly its full length if it is shorter than 3 seconds (Meta's help counts 97% of the length for such videos), with replays excluded per impression `[M]`.

[**ThruPlay**](14-glossary.md#thruplay). In plain words, a view that reached the end or at least 15 seconds. Precisely, the number of times a video was played to completion or for at least 15 seconds `[M]`. The ThruPlay performance goal has a 6-second version as well (section 2.9).

[**Hook rate**](14-glossary.md#hook-rate). In plain words, the share of people who watched past the opening. Precisely, a practitioner ratio, not a Meta metric: 3-second video plays ÷ impressions (the formula one vendor states) `[P]`.

[**Hold rate**](14-glossary.md#hold-rate). In plain words, of those who got past the opening, the share who stayed. Precisely, a practitioner ratio, not a Meta metric: video plays that reached the 50% point ÷ 3-second video plays (the formula one vendor states); other formulas are in use `[P]`.

[**Text generation**](14-glossary.md#text-generation). In plain words, a writing assistant: you give Meta your own primary text and headline and it proposes alternative wordings. Precisely, an Advantage+ creative feature that can produce up to five variations each of primary text and headline from your original text `[M]` (section 2.4).

[**Prompt-based ad creation**](14-glossary.md#prompt-based-ad-creation). In plain words, building ad content from a written instruction you give the system, rather than from assets you supply. Precisely, the feature Meta's help page calls "Prompts and responses" `[M]` (section 2.4).

What the module does not claim: Meta publishes no number for how many ads to run, how different they must be, when an ad begins to wear out or how much to spend on a test. Every such figure here is attributed to its author.

## 2. Mechanics

### 2.1 Why the ad itself decides who sees it

**What it is.** In the chain of [01-system-model](01-system-model.md) the advertiser chooses an audience, a budget and a goal, but the system also reads the ad. The ad is therefore both a message to people and an input to delivery.

**Why the system behaves this way: what Meta documents.** Three statements from Meta make the link.

1. Meta's only published list of what feeds the estimated action rate (the predicted chance that this person takes the action the ad set is optimised for) includes the ad's content, alongside the person's behaviour on and off Meta, the time of day and past interactions between people and ads `[M, 2020]`. See [01-system-model](01-system-model.md) section 2.3.
2. Meta's 2026 description of ad quality covers the ad itself and the experience after the click (landing page, purchase experience, product satisfaction), plus feedback such as people hiding the ad and low-quality traits such as sensational language or engagement bait `[M]`. See section 2.4 of 01.
3. Meta's engineering posts describe retrieval as the first stage that narrows tens of millions of eligible ads to a few thousand, and describe a 2026 approach (GenRecs) in which a language model reads each ad's text and images and turns them into tokens used for retrieval `[E]` `[M]`. See section 2.8 of 01.

Putting these together `[I]`: the ad's content enters the auction's total value twice, once through the predicted action rate and once through ad quality, and, if the GenRecs description is accurate for production, it also influences which ads are shortlisted at all. An ad that is not shortlisted cannot win by bidding more, as 01 explains.

**Worked example: creative moving the score without moving the bid.** The numbers are invented and use the 2020 formula as a model of how the pieces relate, as 01 cautions `[I]`. Two creatives for the same product, same bid of USD 12 per purchase, same quality: creative X is predicted to earn a purchase from this person with probability 1.0%, creative Y with 2.0%. Advertiser value = bid × estimated action rate: X = 12 × 0.010 = 0.12; Y = 12 × 0.020 = 0.24. Y has twice the advertiser value with no change in bid or budget. This is why Meta, in its 2026 statements quoted in 01, says a more relevant ad can beat a higher bid.

**Why this matters more as the ad pool grows.** Meta's engineering posts say generative creative tools helped advertisers create hundreds of millions of new ads, enlarging the pool the retrieval stage must search, and that the October 2026 Andromeda post credits Advantage+ automation and generative creative tools for that growth `[E]`. Meta also cites Nielsen research that more than 50% of auction outcomes can be attributed to visually diverse creative and recommends diversifying settings, characters, emotions and product benefits (a cited figure; the Nielsen source was not checked) `[M]`, discussed in 01 section 2.10.

**What Meta does not document.** No Meta page found says how the content of an ad decides who sees it: which features of an image or video are read, how "similar" two ads are judged, or whether similar ads are treated as one. Explanations of this kind exist only as practitioner claims (section 3.1) and as answers from Meta's AI assistant (section 4.2).

**Creative as a targeting control: audience pairing (2026-10-19).** From 19 October 2026 (all API versions) age and gender can be set on the creative rather than on the ad set. An advertiser opts in per ad set by setting `creative_audience_pairing` to 1 inside `targeting_automation`; persona fields can be attached to the ad or to an individual image or video in the ad's media list, and a media asset's own persona overrides the ad's `[M]`. Meta's page, as read, does not explain how delivery weighs these personas. Its existence shows Meta treating the creative as a place where audience intent is declared; whether that raises performance is untested in the sources read.

**Where you see it.** Nowhere in Ads Manager are the content features the system read shown to you. Two displays are adjacent. The three ad relevance diagnostics (quality, engagement rate and conversion rate rankings) describe past performance against competing ads and are not inputs to the auction `[M]` (01 section 2.9). In the account observed on 30 November 2026 the Ads Manager column picker also held an unticked column named "Creative diversity" whose tooltip called it estimated and in development `(UI)` `[M]`. No Meta page documents it, so its scale and computation are unknown (sections 3.1 and 5).

**Decision it drives.** Whether to give the system several genuinely different ideas to work with (section 2.2), and which parts of the creative to protect from automatic change (section 2.4).

**Common mistakes.** Treating a practitioner's "similarity rule" (for example that two ads with the same first three seconds are one ad) as Meta's rule; reading the relevance diagnostics as the score used in the auction; assuming the "Creative diversity" column is a published, thresholded metric.

Sources: F1, F2; F3; F4–F16; T01-B engineering (retrieval, GenRecs) and F17–F29 as summarised in 01 sections 2.8–2.10; F30; ui (Ads Manager column picker, 2026-11-30).

### 2.2 How many ads, and how different

**What it is.** Two separate questions: how many ads to put in an ad set (volume) and how much they should differ from each other (diversity). Meta answers the first with limits and a direction, and the second with a recommendation to diversify; it gives no number for either.

**Meta's hard limits `[M]`.**

| Item | Limit | Where it applies |
|---|---|---|
| Ads per ad set | 50 | Every ad set; a 51st ad needs a new ad set |
| Images or videos in one ad | Up to 10 | Ads Manager single ad; media is adjusted to fit placements, or you upload specific ratios for more control |
| Media assets in an API multi-media ad | Up to 10 | Each asset can carry its own placement, text, crop and destination |
| Ads that can use dynamic creative | 1,000 | Delete or archive some before creating more |
| Dynamic creative ads per ad set (API) | One | The ad set must be empty when the ad is created |
| Assets per type in a multi-language ad (API) | 49 | Single image or single video only; at least one text asset per language and exactly one call-to-action asset |

**Meta's guidance.** Meta gives no recommended number of ads per ad set. Its guidance, set out in [01-system-model](01-system-model.md) section 2.10, is to decrease ads per ad set while keeping the creative diverse, because one ad can already hold up to ten creative assets, and to use multiple text optimisation and dynamic creative instead of separate ads for text variants `[M]`. Its stated reason: too many active ads means each delivers less often, fewer ads exit the learning phase and more budget is spent before optimisation `[M]`. Inside an ad set the system shows the ad most likely to achieve the lowest cost per optimisation event for the person, so ads are not delivered equally; over time it gives better ads more delivery `[M]`. Meta's official video also names creative fragmentation (different images or messages for similar audiences spread over many ad sets) as a problem and advises combining ad sets with similar audiences, creatives or budgets `[E]`. Read together `[I]`: the advice is diversity inside one consolidated ad set, not many near-identical ad sets each holding a different creative.

**Why too many ads thin out learning: worked example `[I]`.** Take an ad set with a daily budget of USD 200 and a cost per result of USD 25. It buys 200 ÷ 25 = 8 results a day, or 56 a week. Meta's learning threshold is about 50 results in the week after the last significant edit (see 01 section 2.7), so this ad set clears it by only 6 results. The daily budget needed to reach 50 results a week at a cost per result of USD 25 is 50 × 25 ÷ 7 = about USD 179. If delivery were split evenly, which Meta says it is not, 56 weekly results over 4 ads would be 14 per ad, over 10 ads 5.6 per ad, over 50 ads about 1.1 per ad. The real split is lopsided because the system favours the ad it predicts will do best, so a few ads take most of the delivery and the rest receive too little to show whether they would have worked. The even split is only an upper bound on how much evidence each ad can gather.

**Where you see it.** The ad count is visible in Ads Manager's Ads tab; delivery per ad shows in the impressions and spend columns; the Delivery column shows "Learning" or "Learning limited" at ad-set level `[M]`. Opportunity score recommendations can suggest reducing overlap or ad volume (01 section 2.12).

**Decision it drives.** How many ads to launch per ad set, and whether to put a new creative into an existing ad set or a new one. Meta does not say which; practitioner views are tabled in section 3.2 and they disagree.

**Common mistakes.** Quoting a specific ad count as Meta's recommendation (the figures of 3 to 6, 6 and 10 to 20 are practitioner opinions or answers from Meta's AI assistant, section 3.2 and 4.2; 50 is Meta's documented hard limit, not a practitioner figure); counting copies of the same idea as diversity; launching more ads than the budget can feed with results.

**What a Meta Help Centre page adds `[M]`.** A Meta page recommends fewer ads per ad set with diverse creative, up to ten creative assets in one ad, combining ad sets, and using multiple text optimisation and dynamic creative instead of many ad variants ([source](https://www.facebook.com/business/help/2720085414702598)). Still not known: an exact number of ads, and whether a new creative should go into an existing or a new ad set.

Sources: F31, F32; F33–F35; F36–F59 (summarised in 01 section 2.10); F60–F65 (Meta official video on fragmentation, via 01).

### 2.3 Formats and specifications

**What it is.** The shapes, sizes and file types Meta accepts for each placement, and the areas of the screen where your message is safe. **A warning that applies to every table below:** Meta's own pages give different figures for the same item (the Help Centre, the Ads Guide and the developer reference are not always aligned, and the figures change). The numbers here are what each page said when read, with the disagreement shown. The Ads Guide and the upload screen in Ads Manager are the references to check before producing assets `[M]`.

**Why the specifications exist.** An ad is shown in places with very different screens. A tall full-screen placement (Stories, Reels) covers the whole phone, with the app's own buttons and captions on top. A feed placement shows a framed post. If the media does not fit, Meta crops or pads it, and a crop can cut off the product or the words `[I]`. Meta's flexible media feature (section 2.5) detects when important image content may be cropped and stops those ads from delivering, though it cannot yet detect cropped objects or text inside video `[M]`.

**A formula for assets.** Height in pixels = width × (second number of the ratio ÷ first number). For 9:16 at 1,440 px wide: 1,440 × 16 ÷ 9 = 2,560 px. For 4:5 at 1,440 px wide: 1,440 × 5 ÷ 4 = 1,800 px. These match the sizes Meta lists for the Reels and Facebook Feed 4:5 specifications `[M]`.

**Aspect ratios Meta accepts, by placement group** (manual uploads; Advantage+ catalogue ads follow their own rules, see [07-catalog-commerce](07-catalog-commerce.md)) `[M]`:

| Placement group | Ratios accepted | Meta's recommendation |
|---|---|---|
| Facebook Feed | 1.91:1, 16:9, 1:1, 4:5 | 4:5 for single-image ads |
| Instagram Feed and Threads feed | All six: 1.91:1, 16:9, 1:1, 4:5, 2:3, 9:16 | 1:1 for single-image Instagram Feed ads |
| Facebook profile feed, Marketplace, business explore | 1.91:1, 16:9, 1:1 | None stated |
| Facebook right column, Instagram Explore home | 1.91:1, 16:9 | None stated |
| Instagram and Facebook Stories | 1.91:1, 16:9, 1:1, 4:5, 9:16 | 9:16 |
| Instagram and Facebook Reels | All six | 9:16 |
| Messenger Stories | Listed as 1.91:1 and 16:9 | 9:16 (as the page lists it; Messenger Stories was removed as a placement in API v26.0 on 29 July 2026, see [08-leads-messaging](08-leads-messaging.md)) |
| WhatsApp Status | 1.91:1, 16:9, 1:1, 4:5, 9:16 | 9:16 |
| Audience Network | Not tabulated in the pages read | 9:16 |

One page states "2:3 recommended" for Stories in its text while its own table marks 9:16 as recommended for Stories; the table and the Instagram Stories specification both say 9:16, so 9:16 is used here `[M]`. Facebook Feed on a computer shows video at 1:1, which can leave black bars at the sides `[M]`.

**Sizes, files and text, by format.** Each cell gives the Ads Guide value; where the Help Centre differs, the difference is in the last column.

| Format and placement | Ads Guide specification | Where Meta's pages differ |
|---|---|---|
| Facebook Feed image | 4:5, 1,440 × 1,800 px; JPG or PNG; max 30 MB; minimum 600 × 750 px; ratio tolerance 3%; primary text listed as 50 to 150 characters, headline 27 | Help Centre recommended minimums: 1:1 at 1,080 × 1,080 px, 4:5 at 1,440 × 1,800 px |
| Facebook Feed video | 4:5, 1,440 × 1,800 px; MP4, MOV or GIF; H.264, square pixels, fixed frame rate, progressive scan, stereo AAC at 128 kbps or higher; 1 second to 241 minutes; max 4 GB; minimum 120 × 120 px; captions and sound optional but recommended | Files should not contain edit lists or special boxes |
| Instagram Feed video | 9:16, 1,080 × 1,920 px; MP4, MOV or GIF; primary text 125 characters; up to 30 hashtags; 1 second to 60 minutes; max 4 GB; minimum width 250 px; tolerance 1% | Another page says Instagram Feed supports all six ratios and recommends 1:1 for single images; the 9:16 line is a single-video specification |
| Instagram Stories | 9:16, 1,440 × 2,560 px; 1 second to 60 minutes; primary text 125; minimum width 250 px; tolerance 1%; videos under 16 seconds play in full, 16 seconds or more may split into 1 to 3 cards | Help Centre: recommended 1,080 × 1,920 px, minimum 600 × 1,067 px; photos 30 MB and shown 5 seconds by default; video 4 GB |
| Reels | 9:16, 1,440 × 2,560 px; MP4 or MOV (GIF not listed); same encoding as Stories; sound strongly recommended; primary text listed as 44 characters; 0 seconds to 15 minutes; minimum width 250 px under 30 seconds and 500 px at 30 seconds or longer | Help Centre recommends a minimum image size of 1,080 × 1,080 px for Reels |
| Carousel, Facebook Feed | 1:1; at least 1,080 × 1,080 px; 2 to 10 cards; images up to 30 MB; video 1 second to 240 minutes, up to 4 GB; tolerance 3%; recommended text lengths 80 (primary), 20 (headline), 18 (description) | Help Centre allows 1:1 or 4:5 (4:5 only for Advantage+ catalogue carousels using catalogue images) and gives limits of 125, 40 and 25 characters |
| Collection, Facebook Feed | Cover image JPG or PNG from 1.91:1 to 1:1 and at least 1,080 × 1,080 px, or a cover video; primary text 125, headline 40; needs a landing page and an Instant Experience; at least 4 products in the product set | Cover uses the first media asset |

How to read the text figures `[I]`: a limit is the most Meta will accept; a recommendation is the length Meta suggests for display. They are different numbers for the same field, as the carousel row shows (limit 125 characters, recommendation 80), so they are kept separate. For planning, use about 125 characters of primary text, 40 of headline and 25 of description as the commonly stated limits and check the live screen.

**Carousel and collection behaviour `[M]`.** Instagram Feed carousels take up to 10 cards, Instagram Stories carousels 2 to 3 cards, and Messenger and Audience Network 2 to 10. Keep all cards at one ratio to prevent automatic adjustments. A carousel video autoplays as a person swipes; one under 30 seconds loops for about 90 seconds and a longer one does not loop; sound is off by default. A carousel with an intro card is downgraded automatically to a collection or single-media ad. A collection ad opens a full-screen Instant Experience (formerly Canvas); on Facebook Feed the primary text sits above the cover and the headline between cover and products, while on Instagram Feed only the primary text shows. From March 2026 collection ads on Facebook Feed include the Facebook Friends tab.

**Video length `[M]`.**

| Placement | Length accepted |
|---|---|
| Facebook Feed, Marketplace | Up to 241 minutes |
| Facebook in-stream | 5 seconds to 10 minutes |
| Facebook Stories | 1 to 120 seconds |
| Instagram Stories, Feed, Explore | Up to 60 minutes each |
| WhatsApp Status | Up to 60 minutes |
| Audience Network native, banner, interstitial | 1 to 120 seconds |
| Audience Network rewarded video | 3 to 61 seconds |

Meta adds that shorter video is usually more engaging on mobile. A "video length" setting in Ads Manager offers three options: Original video (you trim manually, only for videos over 15 seconds), Trimmed (automatically cut to 60 seconds for Audience Network, only for videos over 60 seconds) and Key moments (AI builds a shorter video, only for videos over 2 minutes, and Meta delivers the version it believes will perform best alongside the original) `[M]`.

**The safe zone, with arithmetic.** For Instagram Stories and Reels the Ads Guide says to keep about 14% at the top, 35% at the bottom and 6% at each side free of text, logos and key creative `[M]`. A separate Reels page says only to keep the bottom 35% free and to build for sound on `[M]`. Meta's general Safe Zone page does not give numbers `[M]`, and the Facebook Stories design page could not be read, so no Facebook Stories safe zone is documented here. Worked example `[I]` for a 1,080 × 1,920 px vertical ad: top 14% = 269 px, bottom 35% = 672 px, leaving a band 1,920 − 269 − 672 = 979 px tall (about 51% of the height); sides 6% each = 65 px, leaving about 950 px of width. Everything you need people to read has to fit inside that band of roughly 950 × 979 px. On a 1,440 × 2,560 px file the same percentages give a 1,306 px tall band.

**Reels restrictions `[M]`.** A Reels ad must not contain: Reels published before 15 October 2021; licensed music (use original audio or Meta's Sound Collection); media with a face or camera effect; media with a GIF; media with product tags; or files with edit lists or special boxes. When the objective is Awareness, or the performance goal is reach, 2-second continuous views, impressions or post engagement, the ad footer (headline, description, call to action) is not displayed on Facebook Feed mobile.

**Other format changes and details `[M]`.**

| Date | Change |
|---|---|
| 2025-10-08 (API v24.0) | The Facebook video feed placement was deprecated; delivery stops and spend moves automatically; Facebook Reels is recommended |
| 2026-06-01 | Instagram audio swap for Reels ads is available through the API (upload with a source Instagram media ID and selected audio, then wait until the replace status is successful) |
| 2026-10-06 (gradual) | Single-video and carousel-video ads can run in Instagram search results (the `ig_search` placement) |

Threads ads accept images, videos and carousels; a caption over 1,000 characters still creates an Instagram ad but is not delivered on Threads; images must be at least 500 px wide; at most 30 hashtags. Meta's Threads page contradicts itself on whether existing posts can be promoted with video, so check it before relying on that route `[M]`. For catalogue-driven formats (catalogue carousel turned into a single product video, product showcase) see [07-catalog-commerce](07-catalog-commerce.md); for click-to-message creatives see [08-leads-messaging](08-leads-messaging.md).

**Where you see it.** In the upload and preview screens of Ads Manager, and in the Ads Guide pages. The crop and "Flex media" settings sit in the ad's creative section (section 2.5).

**Decision it drives.** Which ratios and files to produce. A common approach `[I]`: make one 9:16 version with message inside the safe zone and one 4:5 or 1:1 version for feed, then decide whether to let Meta crop (flexible media, section 2.5) or to assign each version to its placements (placement asset customisation).

**Common mistakes.** Putting the offer or logo in the bottom 35% of a vertical ad; supplying only one ratio and letting automatic cropping decide; treating a Help Centre recommended minimum as a limit; copying a specification from a three-year-old guide without checking the Ads Guide.

**Tracking parameters on the ad link: url_tags.**

**What it is.** A **url_tag** is a text string that Meta appends to the link people reach when they click your ad, so your website analytics can tell which campaign, ad set and ad sent the visit. It is set on the ad creative in the Marketing API (the programming interface for Ads Manager) `[M]`.

**How it works.** You write ordinary parameters as name=value pairs. When you give several pairs, they are joined by the `&` character `[M]`. Instead of typing a fixed value you can use one of six macros (placeholders that Meta fills in): `{{campaign.id}}`, `{{adset.id}}`, `{{ad.id}}`, `{{campaign.name}}`, `{{adset.name}}` and `{{ad.name}}` `[M]`. Meta replaces `{{ad.name}}` with the ad's name when the link is rendered for the viewer `[M]`. The name-based macros read the value from a stored snapshot, not from the name as it is today in your account `[M]`.

*Worked example `[I]`.* The string `utm_source=facebook&utm_campaign={{campaign.name}}&utm_content={{ad.name}}` has three pairs joined by two `&` characters. A viewer who clicks an ad named "Spring-video-A" in a campaign named "Spring-sales" lands on a link ending `utm_source=facebook&utm_campaign=Spring-sales&utm_content=Spring-video-A`. Because name macros come from the stored snapshot, renaming the ad in Ads Manager later does not necessarily change the value that analytics receives; compare names in your analytics with the snapshot, not with the live name.

**Decision it drives.** Whether to use IDs or names in tags. IDs never contain spaces or special characters and do not depend on the name snapshot; names are readable. **Common mistake:** assuming a renamed ad appears under its new name in analytics straight away.

**Story background colours.**

**What it is.** A Stories ad is vertical (9:16). If your image or video does not fill the screen, the space above and below is a background. The API lets you set that background as a **hex colour code** (a six-character code such as `#1A1A1A` that names a colour) separately for the top and for the bottom `[M]`.

**Where it works.** The setting (called Customize Stories) works for all Stories placements on Instagram, Facebook and Messenger, and for single-image ads, video ads and ads that use placement asset customisation `[M]`. It is not supported for Advantage+ catalogue ads or Collection ads `[M]`. Note: the placement table in this section records a removal of Messenger Stories; the developer page still names Messenger, so check the placement list in your account before relying on it.

**Decision it drives.** Choose a top and bottom colour that match the creative's edge so that a letterboxed (padded) image does not show a mismatched bar. *Example `[I]`:* a 1:1 product photo on a white studio background shown in a 9:16 placement leaves two empty bands; setting both to white (`#FFFFFF`) hides the join.

**Creating an ad through the API, and Instagram specifics.** Instagram ad requirements are similar to Facebook's but have exceptions, including the recommended aspect ratio, size and cropping, so check them separately `[M]`. An Instagram ad creative can be created inline with `object_story_spec` (a required parameter holding the creative's specification, such as the Page, the media and the text) and `call_to_action` `[M]`. A creative request carries the ad name, message, image or video URLs, call-to-action buttons and destination URLs `[M]`. If a request must be retried after a network failure, send the `X-Client-Idempotent-Key` header so the retry does not create a duplicate creative `[M]`.

*Why the key matters `[I]`.* Without it, a request that reached Meta but whose reply was lost looks, to your code, like a failure; a naive retry then creates a second identical creative. With the key, Meta can recognise the repeat.

The `instagram_permalink_url` link for a post, opened in a website, shows something different from what people see in the mobile app `[M]`.

**Comments on Instagram ads (new rules for moderation).**
- Post moderation is not available for Instagram Stories `[M]`.
- Comment moderation does not work with Advantage+ catalogue ads `[M]`.
- Age-restricted media and their comments cannot currently be retrieved through the Graph API `[M]`.
- Managing comments through the Instagram Graph API needs additional permissions `[M]`.
- For an ad boosted from an existing post, reading the comments edge on either media ID returns both organic and non-organic (paid) comments. For an ad not boosted from a post, the effective Instagram media gives only non-organic comments `[M]`.
- The `ordered_comments` edge returns comments in Instagram's display order and can cover every Instagram media item of a multi-media ad `[M]`.

**Creating an ad in Ads Manager, previewing and sharing a preview.**

1. Create ads in Ads Manager on a desktop web browser `[M]`. The ad is created only after the campaign and ad set settings are complete `[M]`.
2. Choose Create ad, then select the ad format `[M]`. In Ad setup you pick one of three ways to build the ad `[M]`. Type an ad name in the Ad name box; use a name that helps you identify the creative later `[M]`.
3. In Identity, choose the Facebook Page and Instagram account that represent the business `[M]`. If a Page was already chosen at ad set level, it is pre-selected `[M]`.
4. For a single image or video ad, click Set up creative, then choose Image ad or Video ad; fill primary text, headline, description and destination URL `[M]`. For a carousel (two or more scrollable cards, each with its own media, headline, link and description) click Add cards, then Add image cards or Add video cards; a carousel needs at least two cards `[M]`. The collection format requires a product catalogue `[M]`.
5. Turn on the Ad preview toggle to see the ad as people would see it, then publish when you are satisfied `[M]`. Meta recommends checking and approving the previews of all ads before they go live `[M]`.

**Sharing a preview.** You can check an ad on different placements by generating an ad preview link `[M]`. Sharing needs one of: at least partial access to the catalogue, at least partial access to the business portfolio, or advertiser access to the ad account `[M]`.

**Why a preview can differ from the live ad.** Rendering and interaction depend on device, format and other factors `[M]`. If the ad's text is left blank, the preview may show text pulled from the destination website `[M]`. If the ad uses an existing Facebook Page post, its creative text cannot be edited `[M]`.

**Destination warnings.** A warning appears when ads in the same campaign have a destination not supported for the chosen objective or conversion location; the warning icon gives guidance `[M]`. In an Awareness campaign with WhatsApp Status ads, WhatsApp Status stays in the placements section even when some destinations are unsupported `[M]`.

**Catalogue crops (scoped).** For Advantage+ catalogue ads on Instagram Stories, images are cropped to 1:1 whatever their original size, and non-square catalogue images on Instagram are cropped when displayed.

Sources: F66–F97; F98–F124; F125–F128; T08 ruling C20 (Messenger Stories removal); F586, F594–F596; F592, F617, F618, F664, F665; F593, F597–F602, F692–F698; F587, F603–F612, F626, F679, F706, F708–F717, F768

### 2.4 Advantage+ creative: enhancements, generative AI, defaults, switching off, labels

**What it is.** Advantage+ creative is Meta's umbrella for automatic changes to your media and text. When turned on in Ads Manager or Business Suite it optimises images and videos into versions the audience is more likely to interact with; the enhancements available depend on the ad format, the placements and whether a catalogue is used; some are on by default and any can be turned off at any time `[M]`. It covers single image, single video, carousel, catalogue and existing-post ads, and creates variations and shows each person the variation most likely to get a response `[M]`.

**Why the system behaves this way.** Meta says media and text may be adjusted while the campaign's core message is kept, that enhancements may vary by audience and by optimisation, and that, if the branding feature is on, brand preferences are used in some enhancements `[M]`. Meta also says a given change is applied only where it is expected to help on certain placements, and that Site links (one of the enhancements) are shown only when Meta predicts an improvement `[M]`. The mechanism, step by step `[I]`: each enhancement creates an additional version of your ad; each version can be given its own predicted action rate for a given person; the system shows the version with the better prediction. This is the same logic as the auction in [01-system-model](01-system-model.md), applied inside one ad. It also explains why the advertiser cannot preview every combination: the combination chosen depends on the person.

**The 30 enhancements Meta lists `[M]`.** Meta marks 16 as using, or able to use, generative AI (labelled "AI" in Ads Manager) and 14 as not.

| Group | Enhancements |
|---|---|
| Generative-AI labelled (16) | Add animation; Add music; Add overlays; Add video effects; Background generation; Create sticker CTA; Enhance CTA; Enhance media text; Image touch-ups; Show summaries; Text generation; Text improvements; Translations; Video subtitles; Video touch-ups; Visual touch-ups |
| Not AI-labelled (14) | Add details to ad layout; Add dynamic overlays; Add product browsing; Add product tags; Add standard label; Adjust brightness and contrast; Dynamic description; Flex media; Highlight carousel card; Profile end card; Relevant comments; Reveal details over time; Show spotlights; Store locations |

Names differ between Ads Manager and the API. Ads Manager shows "Image touch-ups (AI)", "Visual touch-ups (AI)", "Video touch-ups (AI)" and "Translations (AI)"; the API calls them `adapt_to_placement` ("Image touch-ups"), `video_auto_crop` ("Visual touch-ups", video only) and `text_translation` ("Translate Text"). Other API features recorded are `add_text_overlay`, `creative_stickers`, `description_automation`, `enhance_cta`, `translate_voiceover`, `video_filtering`, `video_uncrop`, `image_uncrop` (image expansion), `image_animation`, `image_background_gen`, `text_generation`, `product_extensions` and `site_extensions`. Meta's pages as read do not map every Ads Manager name to an API name, and the API list contains no feature called `inline_comment`, which an older developer snippet suggested, so confirm names with a GET call on the ad `[M]`.

**Defaults: what is known.** Meta says some enhancements are on by default but no Meta page read lists which `[M]`. The API documents these defaults and changes:

| Item | Default or change | Date |
|---|---|---|
| `adapt_to_placement` | Opt-in by default; the 4:5 and 9:16 placements are on by default | Undated page |
| Individual feature opt-in | The `STANDARD_ENHANCEMENTS` bundle can no longer be used to opt ads in or to preview them; features are opted in one by one; new features reached all API versions by the end of February 2025 | 2025-01-21 (API v22.0) |
| Multi-advertiser ads (ads from several advertisers shown to people likely to keep shopping) | Opt-in by default; ads created on or after this date with no `enroll_status` are enrolled automatically; switch off with `contextual_multi_ads` set to OPT_OUT | 2024-08-19 |
| Product showcase | May be turned on by default when a creative has no `product_extensions` setting and Meta is highly confident that a specific catalogue product set matches the ad; otherwise it stays off; opt out with `enroll_status` OPT_OUT; preview with `catalog_suggestions_preview` | 2026-11-04 (API v27.0) |

An opt-in feature that is ineligible for the ad setup is removed from the feature list automatically; `standard_enhancements` may appear when the spec is read but is not applied unless set to OPT_IN `[M]`. Reports that particular enhancements (for example text improvements) are on by default come from Meta's AI assistant (section 4.2) and from practitioners (section 3.4), not from a Meta page.

**Generative AI features.** Meta's news of 2024-05-07 announced full image variations with text overlay (a dozen fonts), image expansion for other aspect ratios on Reels and Feed, and headline and primary-text variations, and centralised the generative features under Advantage+ creative; at the same time it described video optimisation at 9:16 for Reels or mobile Facebook and Instagram when visual touch-ups are used `[M]`. The API exposes text generation (the primary text in the creative's message with the `text_generation` opt-in; generated text is readable in the asset feed), image expansion (`image_uncrop`; a pending preview means request again) and background generation (`image_background_gen`; dynamic product ads or Advantage+ catalogue ads on Mobile Feed only) `[M]`. Image animation, video filter and video uncrop reached the API on 2026-06-28 `[M]`. Voiceover translation (`translate_voiceover`) is English to Spanish only, for a single video on Facebook Feed, Facebook Reels, Instagram Feed and Instagram Reels; the preview shows the first 6 seconds; the translated voiceover cannot be edited or regenerated; overlays and captions are not translated; it is generated after publishing `[M]`. A creator's claim that Meta AI translates and lip-syncs Spanish, Portuguese and Hindi conflicts with Meta's page and is treated as unconfirmed (section 4.1). Meta's engineering post says text generation uses Llama, with additional models for video and image generation `[E]`.

**Rules and cautions Meta attaches `[M]`.** The Ad Creative Generative AI Terms, a supplement to the Meta Platform Terms, launched on 6 May 2024 and cover text generation, text improvements, background generation, image expansion and future features. Advertisers must preview AI-made creative before publishing and Meta gives no warranty on its accuracy. Some generative features may not be immediately available for financial services, pharma and health, housing, employment or credit, social issues, elections or politics, or in certain countries. Ads created through the API with a creative are PAUSED by default. See [13-policy-privacy](13-policy-privacy.md) for the terms and for special ad categories.

**The "AI info" label `[M]`.** Ad images created or significantly edited with certain Meta generative creative features may show "AI info" in the About this ad (three-dot) menu or as an "AI info" label next to the "Ad" label. One developer page says the label sits beside "Sponsored"; another Meta page says "Ad" replaced "Sponsored", so the newer wording is used here. Whether the Meta Ad Library shows the label is not documented; one practitioner observed that it does not (section 3.4).

**Switching enhancements off.** Meta says any enhancement can be turned off at any time. In the API, set the feature's `enroll_status` to OPT_OUT inside `creative_features_spec`; for music pass the audio list empty; read the spec back with GET to confirm `[M]`. The click path inside Ads Manager is described only by Meta's AI assistant (section 4.2); on Meta's own pages the flexible-media switch is in the ad's creative section under the crop screen or under Enhancements > Flex media `[M]`. Meta's relayed statement on whether the preference persists, and agency reports that it does not, are in section 3.4; the conflict is unresolved.

**Product tags, step by step `[M]`.** Product tags attach catalogue products to an Instagram ad. (1) Have an eligible catalogue in Commerce Manager. (2) Choose the Traffic, Engagement or Sales objective; for Sales, turn off Advantage+ catalogue ads at campaign level. (3) Set the Instagram conversion location to Website (Traffic or Sales) or "On your ad" with post engagement (Engagement). (4) At ad level open Ad experiences > Ad sources > Products, which is on by default when an eligible catalogue exists. (5) Turn on "Add product tags", choose Customise, pick products and Save; add more with "+ Tag another product". The default status of this switch is disputed: Meta's page says the advertiser must turn it on, while an AI assistant's answer says it may be on by default `[A]`; the more specific Meta page is followed here.

**Where you see it.** In the ad's creative section (Enhancements, Crop screen, Advanced preview) and in the preview, which shows the enhancements active for the chosen format and placements. The three-dot "About this ad" menu on the live ad shows the AI label `[M]`.

**Decision it drives.** For each enhancement: leave on, turn off, or turn off for a given ad. Meta gives no performance rule per enhancement; Meta's own results claims are in section 3.4 with their caveats.

**Common mistakes.** Assuming an enhancement is off because the ad was approved with it off, then duplicating the ad; skipping the preview of AI-made creative; treating the label as proof an ad was made by AI (the label appears on ads that used certain features, including significant edits); mixing up Ads Manager names and API names when auditing an account.

**Text generation.**

**What it is.** [**Text generation**](14-glossary.md#text-generation) is an Advantage+ creative feature, in plain words a writing assistant: you give Meta your own primary text and headline and it proposes alternative wordings. Precisely, it can produce up to five variations each of primary text and headline from your original text `[M]`. Meta shows a variation only when it predicts the variation can improve performance `[M]`. As noted earlier in this section, it uses a Llama model and is opted in with `text_generation` through the API.

**Where it is available.** In Meta Ads Manager, on the Facebook Page and in Meta Business Suite `[M]`. It is being rolled out gradually, so it is not in every region or language `[M]`. Text variations with and without personas (versions aligned with how you speak to customers) are currently available only when your primary text is in English, Portuguese or Spanish `[M]`. You can choose to generate variations using personas `[M]`.

**Controls.** When you add branding to an ad, you can set the text tone and block specific words `[M]`. After branding is applied you can still edit your ad at any time `[M]`. Meta is currently testing whether text generation can reflect a brand's tone using key selling points from past campaigns `[M]`.

**Reporting limit.** Reporting is based on the single ad, so performance is not shown for individual text variations `[M]`. *Consequence `[I]`:* a test of five headlines inside one ad cannot tell you which headline won; use separate ads in an A/B test (section 2.7) for that.

**Who may not get it at once.** Advertisers in financial services, pharma and health, housing, employment, credit, social issues, elections and politics, and some countries, may not have immediate access to all generative AI features `[M]`. The Ad Creative Generative AI Terms apply to the existing generative features, including text generation, and to future ones `[M]`.

**Prompts and responses (prompt-based ad creation).**

**What it is.** [**Prompt-based ad creation**](14-glossary.md#prompt-based-ad-creation) means building ad content from a written instruction you give the system, rather than from assets you supply. Meta's help page for it uses the name "Prompts and responses". The pages read here set out who can use it but do not describe its output, so how the responses look is not stated here (section 5).

**Who can use it, step by step.**
1. Your account must have it: prompts and responses may not yet be available to every account `[M]`.
2. The campaign objective must be Sales; choose it and click Continue `[M]`.
3. At the ad set's Conversion section, pick one supported website conversion location: website, website and app, website and calls, or website and in-store `[M]`.
4. The ad may run only on Facebook Feed (including the Friends tab), Facebook Reels and Facebook Stories `[M]`.
5. A carousel ad needs at least two cards before you set up the feature `[M]`.
6. Turn the Prompts and responses toggle on (blue means on). Turning it on means you agree to the Meta Ad Creative Generative AI Terms `[M]`.

**Previews, switching off, the API and the AI logo.**

- Advantage+ creative tools appear in Ads Manager when you add an image or video or build a catalogue ad `[M]`. Some enhancements may be on by default; any can be turned off at any time, including from the preview `[M]`. The preview shows examples of possible versions, not every media variation `[M]`. Advanced preview shows all placement variations and how Advantage+ creative may adapt the ad `[M]`. When text generation is used, the preview may show variations predicted to improve performance `[M]`.
- The Marketing API currently supports opt-in and opt-out for Advantage+ creative, and previews for some features `[M]`.
- Features that use generative AI show an AI logo under the feature name `[M]`.
- Story backgrounds cannot be customised for Advantage+ creative for catalogue ads (see 2.3) `[M]`.
- From October 2026 the ad creative screens are being changed gradually and some options move to Ad experiences (section 8) `[M]`.

**Meta's own results figures (as of December 2026).** Meta's creative page states these; Meta presents them as published figures, not guaranteed results, and the method is not given `[M]`.
| Feature | Figure on the page |
|---|---|
| Background generation, Advantage+ catalogue ads | 2 to 3% conversion lift |
| Video expansion, Facebook Reels | 2% conversion lift |
| Related media | +13% more conversions |

Meta also says advertisers using its video generation tools saw conversion rates more than 3% higher in tests (relayed from its Q1 2026 earnings call by a third-party blog) `[P]`; section 3.4 already records the 3% claim.

*Why the figures cannot be compared `[I]`:* each one has a different baseline, feature and placement, so they cannot be added or ranked.

Sources: F129–F148; F149–F163; F164–F167; F168, F169; F170; F630–F639, F718–F721; F640–F647, F722; F619–F625, F627–F630, F678, F707, F736

### 2.5 Flexible ads, dynamic creative and placement asset customisation

**What they are.** Four different ways of letting one ad carry more than one asset, which are often confused.

| Feature | What the advertiser supplies | What Meta does | Source tier |
|---|---|---|---|
| Dynamic creative | Several images or videos, headlines and texts | Combines them into variations for the chosen placements and shows aggregate results across the variations | `[M]` |
| Flexible ad (flexible ad format) | Up to ten images or videos with text | Combines assets into the format it expects to perform best per person and placement | Recommendation `[M]`; detail `[P]` `[A]` |
| Placement asset customisation | Different edits per placement and rules for where each is used | Follows the rules; the advertiser, not Meta, decides which asset shows where | `[M]` |
| Flexible media | One image or video | Delivers it to additional placements when that may improve performance | `[M]` |

**Dynamic creative `[M]`.** It is an ad-level feature in Ads Manager. With "Optimise creative for each person" on, Meta may enhance thumbnails or images; crop image and video; apply a Stories template; create a Stories carousel from one image, headline or catalogue product; change the playback speed of videos without sound; swap text between fields such as primary text and headline; create videos from images; display carousel cards as a video; add matching songs; optimise the destination between a website and a Facebook or Instagram shop; and expand an image with matching background colours or patterns. Meta says each change is applied only where it is likely to help, changes are minor and cannot be previewed. Dynamic creative does not work with ads in multiple languages, with asset customisation or with political content. Meta says it helps when you are unsure which media resonates, that results are shown as aggregate performance across variations, and that it is therefore not a substitute for split testing. Meta's developer pages recommend it for new and ongoing campaigns, including those longer than five days, and recommend split testing it against existing campaigns.

*Where Meta's pages differ.* (a) Objectives: Ads Manager may not let you use dynamic creative for Sales or App promotion (as of June 2024) and Meta recommends the flexible ad format for a similar result (availability varies: the setting was still offered for Sales ad sets in one account checked on 2 December 2026 `(UI)`), yet the API page lists OUTCOME_SALES and OUTCOME_APP_PROMOTION among supported objectives; treat Ads Manager as the practical limit and test the API route. (b) Placements: one page says WhatsApp Status cannot be selected while dynamic creative is on (turning it off resets placements to Advantage+ placements, which include WhatsApp Status); another says all placements are supported except sponsored messages on Messenger. Check the placement list in Ads Manager.

**Flexible ad `[M]` `[P]`.** Meta's recommendation is the flexible format in place of dynamic creative for Sales and App promotion; one ad can hold up to ten images or videos `[M]`. Which objectives allow it differs by page (below). A practitioner's description of it (April 2025) is in section 3.5: Sales or App promotion only, up to ten assets mixed, one destination URL, no per-placement customisation, not compatible with Advantage+ catalogue ads `[P]`. Do not confuse it with flexible media, below.

**Why per-asset conclusions are hard: worked example `[I]`.** A practitioner notes that 10 images × 5 primary texts × 5 headlines gives too small a sample for per-creative conclusions `[P]`. The arithmetic: 10 × 5 × 5 = 250 combinations. With the 56 results a week from the ad set in section 2.2, that is 56 ÷ 250 = about 0.22 results per combination per week. Even if the system concentrates delivery on a handful, no single combination gathers enough results to rank it reliably. Flexible and dynamic ads are for letting the system pick, not for learning which asset won; for a readable comparison use a test (section 2.7).

**Placement asset customisation `[M]`.** The advertiser supplies different video edits (or images) for different placements. In the API, customisations are set per asset by `publisher_platform` (facebook, instagram, audience_network, messenger, whatsapp, threads), with image crop types manual, auto_crop, smart_crop and super_crop; an ad needs at least two customisation rules; allowed objectives include lead generation; the ad set must have `is_dynamic_creative` false. Threads was added as a platform for it, with video, on 2025-08-15. Segment Asset Customization was removed from v22.0 on 2025-01-21. Multi-language ads use the same asset feed: rules label assets by language, exactly one rule is the default, text limits are 255 characters (title), 4,096 (body) and 10,000 (description), translations can be automatic with dialect codes and are labelled "Automatically Translated"; objectives include link clicks, app installs, conversions, reach, brand awareness and video views. Multi-media ads add global text plus per-asset text and destination customisations and an optional persona per asset.

**Flexible media `[M]`.** It delivers a single image or video asset to additional placements when it may improve performance, for example a 9:16 image made for Stories and Reels used on Feed when placement asset customisation is in use. It is available for Awareness, Traffic, Engagement, Leads, App promotion and Sales (with conversion-location limits), for a single image or video, manual upload only; it may be on by default and can be turned off in the ad's creative section; Meta says it is being moved into Advantage+ creative.

**Reporting per asset `[M]` `[P]`.** For dynamic creative, Ads Manager shows delivered-ad insights under "By Dynamic Creative Asset", and the API offers breakdowns by body, description, image, title, call-to-action, link URL, video and ad format asset, combinable with age and gender; carousel in-card impressions aggregate onto the first card `[M]`. For flexible ads the position changed: a practitioner reported in April 2025 that there was no breakdown by creative; a Search Engine Journal report of 12 November 2025 describes a breakdown by creative with per-image and per-video results (screens as of October 2025), and a report dated 27 October 2026 gives the path Breakdown > Creative > Media and describes an expansion that excludes carousel and collection ads and does not support custom conversions. Another report notes that some of these values are labelled as estimates `[P]`. The latest state is used here; per-asset reporting exists but its coverage is partial and has changed.

**Where you see it.** In the ad's creative section (the asset slots, Customise, Crop, Enhancements) and under Breakdown > Creative in Ads Manager.

**Decision it drives.** Whether the goal is to let the system choose (dynamic or flexible), to control where each asset shows (placement asset customisation), or to learn which asset is better (separate ads in a test, section 2.7).

**Common mistakes.** Reading aggregate dynamic-creative results as a test; using flexible media and placement asset customisation together without knowing which asset wins each placement; hitting the 1,000-ad dynamic creative limit because switched-off ads still count (a practitioner's report; Meta says delete or archive some) `[P]`.

**Which objectives allow the flexible ad format.**

As of December 2026 the platform's pages differ by where you look, and both are correct for their own scope. The Marketing API page for the flexible ad format supports only `OUTCOME_SALES` and `OUTCOME_APP_PROMOTION` `[M]`. Meta's Help Centre page "Available ad placements and ad formats by ad objectives" says the flexible ad format is available for Traffic, Engagement, Sales and App promotion campaigns `[M]`. Flexible media is a separate feature (see above). **What to do differently:** if you buy through the API or a tool built on it, plan for Sales and App promotion only; if you build in Ads Manager, check whether the format is offered for Traffic and Engagement in your account.

**API rules for building a flexible ad.**

- Several creative assets are supplied through `creative_asset_groups_spec` `[M]`.
- Each asset group must contain at least one image or one video `[M]`.
- All call-to-action buttons in the ad must be the same type `[M]`.
- A group can hold at most five text entries for each `text_type` `[M]`.

*Worked example `[I]`.* A group with 10 images, 5 primary texts and 5 headlines is allowed (the text limit is per type), and its raw combinations are 10 × 5 × 5 = 250; the per-combination sample arithmetic above therefore applies.

**Story backgrounds.** Customize Stories background colours work for single image ads, video ads and ads using placement asset customisation (see 2.3) `[M]`.

Sources: F171–F176, F31, F32, F177–F179, F137; F33, F180–F191, F34, F192–F199, F35, F200, F201, F149; F202, F125; F203–F210; F211; F212–F216; F664–F666, F702–F705

### 2.6 Partnership ads

**What it is.** A partnership ad (formerly a branded content ad) runs from a creator's or partner's handle. The partner, the advertiser or both appear in the ad header, and the ad uses signals from both accounts to improve performance; Meta says this reaches new audiences `[M]`. It can run from the advertiser's Facebook Page and ad account together with the creator's account and Page, and text-only testimonials are an option `[M]`. It is separate from organic branded content; letting a partner tag your account with the paid-partnership label on organic posts needs its own permission `[M]`.

**Why the system behaves this way.** Meta's stated reason is the two-account signal and the new audience; it publishes no figure for the gain. The mechanism implied `[I]`: the creator's account carries its own history of engagement and its own followers, so the system has more behaviour data about who responds to this content than it has for a new brand-account ad. Whether that raises results is tested only by vendors and by a Meta white paper reported in trade press (section 3.6).

**Permission: who must agree `[M]`.** The advertiser needs permission from the partner whose handle the ad includes, and the partner can revoke it at any time. There are two types.

| Type | Scope | How it is granted |
|---|---|---|
| Content-level | One post, story or reel; for a specific promotion | The creator turns on "Allow brand partner to boost" and tags the advertiser in the paid partnership label, or shares a partnership ad code |
| Account-level | Ongoing partnerships; needs linked Instagram and Facebook accounts | The creator accepts the request in the Partnership Ads Hub, the Instagram app or the Facebook app |

With account-level permission on Instagram, once accepted the brand can create partnership ads from the creator's handle with no post, or from any creator post that tags the brand (paid partnership label, @mention, people tag, product tag or Collab; the last four are Instagram only), and the creator can include or exclude their own audience `[M]`. Exception: if two Instagram or Facebook accounts belong to one business and one employee has access to both, partnership ads run without partnership permissions `[M]`. What happens to a running ad when permission is revoked is not stated on the pages read (section 5).

**Eligibility and labels `[M]`.** Public content only; Facebook Pages or profiles in professional mode and Instagram professional accounts; community standards apply; no systemic violations. Current elected or appointed officials, candidates, parties, registered political committees and government agencies cannot run branded content. In the EU, EEA and Switzerland, advertising and monetisation with ads are limited if the Accounts Centre account subscribes to use Meta products without ads (see [13-policy-privacy](13-policy-privacy.md)). The ad carries a "Paid partnership with" label naming the partner, and an "Ad" label if boosted or unpublished; affiliate-link content carries the paid partnership label without needing a tagged partner.

**Setting it up in Ads Manager `[M]`.**

*With an ad code:*
1. Click + Create and choose the objective.
2. Set conversion location, budget, schedule and audience, then Next.
3. Turn on the partnership ad toggle and choose "Enter ad code or post info".
4. Paste the ad code, post ID or URL; this sets the first identity.
5. Choose the second identity and the identity display: both, first only, or dynamic identity (on by default).
6. Click Done, then Publish.

*Without an ad code:* click + Create, choose the objective, Next, turn on the partnership ad toggle, choose Identities > Edit, pick the header identities, Save, then boost an existing post or upload new creative. Meta reviews every partnership ad and notifies the advertiser on approval; likes and comments on a boosted post cannot be managed or deleted until the ad is live. Identity display on WhatsApp Status uses the Facebook Page or Instagram identity (or the WhatsApp Business identity if the ad clicks to WhatsApp); dynamic and single identity are not supported there; partnership ads for the WhatsApp Status placement can be created from September 2026.

**Content you can boost, and capabilities you can add `[M]`.** Boostable content includes Facebook branded content with the paid partnership label, Collab posts, mentions, Page tags and other content without the label; Instagram adds product tags. The API's recommended-content call returns only posts using the paid partnership label, applies a 3-day lag so engagement can stabilise, covers content from the last 60 days and returns recommended objectives. Partnership ads can add placement asset customisation, Advantage+ creative, click-to-message destinations, Advantage+ catalogue ads (collection only for partnership catalogue ads), testimonials and lead generation. Content already boosted as a partnership or regular ad cannot be edited but can be boosted again. A creator can generate a partnership ad code (through the API since 2026-03-30); the code lets a brand boost content including archived content and hidden Collab posts, the ad is listed in the Meta Ad Library and does not show on the creator's profile.

**Identities in the API `[M]`.** The primary identity is `page_id`; the secondary is `sponsor_id` (Instagram) and/or `sponsor_page_id` (Facebook). If the two accounts are not hard-linked, the ad is not delivered on that platform; a creator without a Page can use the advertiser's Page, but the ad is then not delivered on Facebook. Without permission the created ad sits in a pending state, the creator receives a request, and delivery starts when approved.

**Reporting and API changes `[M]`.**

| Date | Change |
|---|---|
| 2026-03-30 | Partnership ad permissions can be filtered by creator username; creators can generate ad codes through the API |
| 2026-06-11 | Creator Marketplace API: follower filters, US state filters, recommendation filters, creator badges and matching of creators to saved audiences |
| 2026-11-05 | Ads Insights breakdown `pa_creator_ig_handle` groups results by the creator's Instagram handle (impressions, reach, inline link clicks and video watch percentages p25 to p100); it cannot be combined with other breakdowns |
| 2026-12-01 (scheduled) | The two older content-listing endpoints for partnership ads are removed; use the Content Discovery API |

Trade press reported in June 2026 that the Creator Marketplace and the Partnership Ads Hub would merge into a "Meta Creator Marketing Hub" later in 2026 `[P]`; no Meta page confirmed it.

**Where you see it.** The Partnership Ads Hub (reachable from All tools or the ad-level toggle, according to a creator `[S]`), the ad-level partnership toggle in Ads Manager, and performance in Ads Manager like any other ad. Meta says suggested posts show approved eligible branded content from the last 60 days that can be added to new or existing campaigns `[M]`.

**Decision it drives.** Content-level or account-level permission; which identity appears first (the identity chosen first appears first in the header, per a creator `[S]`); whether to test creator content against brand-made content (section 2.7 and 3.6).

**Common mistakes.** Starting with account-level permission when only one post is needed; not linking the creator's Instagram and Facebook accounts and then wondering why the ad does not deliver on Facebook; assuming a boosted post can be edited.

Sources: F217–F234; F235–F269; F270–F272; F273–F279 (consistent with official pages, not used as confirmation).

### 2.7 Creative testing: A/B tests, the creative testing feature and how to design a valid test

**What it is.** Two Meta tools compare creative: the **A/B test** (a Meta Help Centre feature, rules documented) and the **creative testing feature** (a separate tool whose Help page was not read; section 3.7). A third option, dynamic and flexible ads, is not a test (section 2.5).

**How the A/B test works `[M]`.**
- It compares two versions of an ad strategy by changing one variable (images, ad text, audience or placement); each version goes to a separate segment so nobody sees both; the test decides the better version.
- Meta recommends choosing a hypothesis before choosing the variable (its example: a custom audience versus interest-based targeting).
- To create one, duplicate an existing campaign, ad set or ad and change a variable, or compare two existing campaigns or ad sets. Duplicating a campaign duplicates its budget; otherwise current budgets are used, and Meta says to use the same budget for both versions.
- The measure is cost per result, or cost per conversion lift.
- Routes: in Ads Manager tick a campaign or ad set and click A/B test in the toolbar, then choose a variable (a campaign already in a test cannot be used; Custom duplicates the selection), or use the Experiments tool.
- Variables Meta lists, one at a time: ad format (single image or video versus video and image), video aspect ratio (1:1 versus 9:16), video content (product versus human), audio (none versus royalty-free), video placements (six or more manual placements versus Advantage+), video length (30 seconds versus 5 seconds). Avoid overlapping audiences running at the same time.
- Number of versions (Meta calls each version a cell): Meta's developer guide for creative tests allows 2 to 7 cells, one ad per cell `[M]`; a Help page and an API reference describe up to 5 versions `[M]`.

**Why one variable, the same budget and no overlap (the mechanism) `[I]`.** If two things differ, a difference in result cannot be assigned to either. If budgets differ, the version with more budget buys more of the cheap, easy conversions first and the comparison favours it. If audiences overlap, the same people can be reached by both versions and the segments are no longer separate. Meta's own wording supports this: it recommends A/B tests over informal testing (switching campaigns or ad sets on and off) because informal testing causes inefficient delivery and overlapping audiences `[M]`.

**Reading the result `[M]`.** Results are in Experiments (View results) and in Ads Manager (View charts). The performance chart shows cost per result per version and may change while the test runs. A green trophy marks the version with the lowest cost per result for the key metric. With no clear winner the page shows top performers on other metrics and next steps, such as extending the test. A beaker icon marks campaigns with a scheduled, running or recently completed test; an email with results is sent unless the advertiser opted out of Meta emails. To apply a result, turn off the losing ads and move budget to the winners; then run more tests, for example in another region or age range.

**Confidence, duration and sample.**

| Item | What Meta says `[M]` | Note |
|---|---|---|
| Confidence | For A/B tests a confidence of 65% or higher marks a winning result; for lift tests 90% or higher is statistically reliable; confidence describes how consistent the outcome would be if repeated | Meta's threshold for an A/B winner is lower than for a lift test; read a 65% winner as "probably better", not as proven `[I]` |
| Power | Before a test Meta suggests an estimated power of 80% or higher | Power is the chance the test detects a real difference of the size you care about `[I]`; Meta states the figure only |
| Duration | At least 7 days for the most reliable results; Ads Manager allows 1 to 30 days; tests under 7 days may be inconclusive; run longer (for example 10 days) when typical customers take more than seven days to convert | Another Meta page says to keep tests running at least two weeks, up to 30 days; both are Meta, neither dated, so check the range Ads Manager shows |
| Early results | Early results appear after at least 100 events for the cost per result tested; wait for the test to end | Meta does not say whether the 100 is per version or in total |
| Budget | Enough to produce results that determine a winning strategy with confidence | No dollar figure |
| No winner or under-delivery | Broaden audiences more than usual, increase the budget, make ad sets different enough | |
| After a creative test | Test a different variable next; test different creatives in the same format; repeat the test for each objective used | |

Meta reports, in a footnote on its page, that winning A/B tests drove a 30% lower cost per result on average; no method is given `[M]`. How the winner and its confidence are computed is not documented on a Meta page read; an AI-assistant answer is in section 4.2.

**Why at least seven days `[I]`.** Performance differs by weekday, so a window shorter than a week covers some days twice and others not at all; and a conversion can arrive days after the click, so a shorter test reads incomplete results. This matches Meta's wording about customers who take more than seven days to convert and 01's judgement window (see [01-system-model](01-system-model.md) and [11-diagnostics](11-diagnostics.md)).

**Worked example: what a test costs `[I]`.** Budget needed ≈ events needed × cost per result. Suppose each version should reach 100 events (reading Meta's figure as per version, which Meta does not say) and the cost per result is USD 25. Two versions need 2 × 100 = 200 events, so 200 × 25 = USD 5,000 over the test; over 7 days that is about USD 714 a day. If the 100 were a total across both versions it would be USD 2,500, about USD 357 a day. A practitioner's rule for the creative testing feature, about 50 optimised events a week per test ad before a result is meaningful (section 3.7), applied to four ads, gives 4 × 50 = 200 events a week, which is again USD 5,000 a week at USD 25 a result. These are budgets for reading the test, not guarantees of significance; a test that cannot afford them should test fewer ads or a more frequent event (see 11 on the trade-off).

**A valid creative test, step by step `[M]` `[I]`.**
1. Write the hypothesis and pick one variable from Meta's list (for example video length: 30 seconds versus 5 seconds).
2. Duplicate the ad set or campaign and change only that variable; keep audiences, placements, optimisation goal and bid strategy identical.
3. Use the same budget for each version, and size it with the arithmetic above.
4. Make sure the audiences do not overlap with other running ads from you.
5. Set a duration of at least 7 days (longer if your customers convert slowly); do not read results before the test ends.
6. Read the winner on cost per result for the metric you chose at setup, and check the confidence (65% for an A/B winner in Meta's terms).
7. Apply the result (turn off the loser, move budget), then test the next variable.

**The creative testing feature: what is known.** It is described by practitioners as a tool in the ad's creative section that splits delivery evenly between a small set of test ads inside an existing or draft campaign without Meta optimising between them `[P]` (details, conflicts and the AI assistant's version in sections 3.7 and 4.2). Because Meta's Help page for it was not read, its variant count, budget rule, duration and winner logic are not established. Meta's documented A/B test rules above are the only ones that can be called official.

**Where you see it.** A/B test: Ads Manager toolbar and the Experiments tool; results under View charts or View results; the beaker icon on campaigns.

**Decision it drives.** What to test first, how long to wait, and whether to trust a result; the measurement side (lift tests, 90% confidence) is in [10-measurement](10-measurement.md).

**Common mistakes.** Ending a test after two days; changing two variables at once; giving the versions different budgets; reading the chart while the test is still running; treating the creative testing feature's rules as Meta's documented rules; testing the same variable on every new creative instead of moving to the next one.

Sources: F280–F298; official (2–5 / 2–7 cells) per T06 rulings C2–C5 and T10 rulings C21–C24; F299–F308 (feature description only); F309–F320 (section 4.2); F321, F322.

### 2.8 Creative fatigue: Meta's statuses and what they mean

**What it is.** Fatigue is the loss of an ad's effectiveness as the same people see it again and again. Meta's product expression of it is a pair of labels in the Delivery column of Ads Manager.

**The two statuses `[M]`.**

| Status | Meaning |
|---|---|
| Creative limited | Cost per result is above that of past ads, but less than twice as much |
| Creative fatigue | Cost per result is twice as much as that of past ads, or more |

Exposure to an image or video counts across all recent exposures, including other campaigns from the same Page `[M]` ([source](https://www.facebook.com/business/help/1346816142327858)). Meta attaches no frequency threshold to either label (as analysed by a practitioner reading Meta's definitions) `[P]`.

**Worked example `[I]`.** Suppose the ad's past cost per result was USD 20. A current cost of USD 30 is 1.5 times as much, above the past figure but under twice, so the status is "Creative limited". A current cost of USD 40 or more is at least twice as much: "Creative fatigue". Meta's page does not say how far back "past ads" reaches or whether it means this ad's own history or other ads, so the baseline window is unknown (section 5).

**Why the system behaves this way.** Meta's official video explains fatigue as audiences seeing the same ad too often; it correlates with the total volume of new people reached, and it usually hits direct-response campaigns and top-spending ads first `[E]`. The mechanism, step by step `[I]`: the people most likely to respond see the ad first; as they act or ignore it, the reachable pool of likely responders shrinks; later impressions go to people less likely to respond, or to the same people repeatedly; the predicted and actual action rates fall; to keep winning auctions at the same bid the system must accept lower-value impressions, and cost per result rises. Because exposure counts across campaigns from the same Page `[M]`, duplicating an ad set that uses the same image or video does not give the system a fresh creative.

**Frequency, for reference.** Frequency is impressions ÷ reach (see 00 and 01). An ad set with 50,000 impressions delivered to 20,000 accounts has a frequency of 2.5. Meta publishes no frequency level at which an ad is worn out; the levels practitioners quote are in section 3.8.

**Which ads get a status `[M]`.** The measure applies only to ad sets with one creative; it does not apply to Advantage+ catalogue ads, dynamic creative or Advantage+ app campaigns, and it is not available for the Sales objective before the ad set is active. Why the exempt types have no status, or how the measure is computed for them, is not stated.

**Before publishing `[M]`.** Ads Manager can warn, before a campaign is active, if creative fatigue may occur in the first 7 days. When Meta predicts that the cost per result may be twice that of past ads, it shows recommendations: expand the audience (Advantage+ detailed targeting or detailed targeting as a suggestion); update the budget (let the campaign exit the learning phase first); consider optimisation tools; combine similar ad sets and campaigns; use Advantage+ placements; use Advantage+ campaign budget. Meta says these may help and results vary.

**What Meta says to do when the status shows `[M]` `[E]`.**
1. Create another ad with an image or video materially different from the original; keeping the original active may maximise results.
2. Expand the audience to people who have not seen the ad too much.
3. Try Advantage+ creative (available only for Traffic or Sales with a website destination).
4. Meta's official video adds: do not pause fatigued ads; refresh creative concepts by changing product benefits, use cases, perspectives or featured people; fresh creatives lower acquisition cost and expand reach.

The recommendations also appear through the opportunity score, which is not a guarantee of performance `[M]` (see 01 section 2.12).

**Where you see it.** The Delivery column of the Ads tab; recommendations in Account overview, the Campaigns tab and the creation flow; the warning in the publish step.

**Decision it drives.** When to bring in new creative, and whether the cause is the creative or the audience. The label compares cost with history, so any cause of rising cost can trigger it, and practitioners note it is hard to separate creative fatigue from audience saturation `[P]`; see [11-diagnostics](11-diagnostics.md) for the diagnostic order and the audience-saturation view in 01 section 2.11.

**Common mistakes.** Pausing the ad as soon as a label appears (Meta advises against it); duplicating the same creative into a new ad set as the "fresh" ad; treating a frequency figure from a blog as Meta's limit; reading "Creative fatigue" as proof that the creative is at fault when cost rose for another reason.

**The `creative_fatigue` webhook.**

**What it is.** A **webhook** is a message Meta's servers send to an address you provide when something happens. Here, Meta tells your system about an ad's creative fatigue level so you need not check Ads Manager by hand `[M]`. The labels "Creative limited" and "Creative fatigue" describe the Ads Manager column; the webhook reports a level field.

**The level field.** `creative_fatigue_level` takes one of LOW, MEDIUM or HIGH `[M]`. How these levels map to the two Ads Manager labels is not stated on the page read (section 5).

**Setting it up: two calls with two different tokens `[M]`.**
1. Subscription call, using an **app access token**, registers the `creative_fatigue` field and your callback URL `[M]`.
2. The `subscribed_apps` call must use an ad account admin token and runs once per ad account; repeat it for every ad account that should send events `[M]`.
3. Your callback endpoint must return `hub.challenge` for the subscription to succeed (this is the standard check that the endpoint belongs to you) `[M]`.

*Worked example `[I]`.* An agency with 12 client ad accounts needs one subscription call (one app, one callback URL) and 12 `subscribed_apps` calls, one per account, each with that account's admin token.

**Decision it drives.** Whether to send an alert or start a creative refresh automatically when a level reaches HIGH. **Common mistakes:** using one token for both calls; forgetting to repeat step 2 for a newly added account; an endpoint that does not return `hub.challenge`.

Sources: F323–F327; F328–F334 (Meta official video, tier E); F335, F336; F673–F675, F699–F701

### 2.9 Video metrics: Meta's definitions and the practitioner ratios built on them

**What Meta defines `[M]`.**

| Metric | Definition | Cost version |
|---|---|---|
| 2-second continuous video play | The video played for 2 continuous seconds or more; most such views have at least 50% of the video's pixels in view | Spend ÷ these plays |
| 3-second video play | Played at least 3 seconds, or nearly the full length if shorter than 3 seconds (the help counts 97% of the length for videos under 3 seconds); replays excluded per impression | Spend ÷ these plays |
| ThruPlay (metric) | Played to completion or for at least 15 seconds | Spend ÷ ThruPlays |
| ThruPlay (performance goal) | A 6-second option counts 6 seconds or 97% completion (CPM billing only); a 15-second option counts 15 seconds or 97% (CPM or ThruPlay billing); for Awareness and Engagement auction and reservation campaigns | |
| Milestone plays | Video plays at 25%, 50%, 75%, 95% and 100% of the length; count playback reaching that point, including viewers who skipped ahead | |
| Video play | The video starts after an impression is counted, whether auto-played or clicked; replays not counted; in a carousel, plays counted per card | |
| Video average play time | Total time played, including replays within one impression, ÷ total video plays; can exceed the video length; Meta's page marks the metric "in development" | |

Meta's two ThruPlay thresholds (15 seconds for the metric, 6 seconds as one of two goal options) are both official and apply to different things, so always say which. Duration metrics (2-second plays, 3-second plays, ThruPlays) use unique seconds watched: watching 10 seconds and then rewatching the first 5 does not make a 15-second ThruPlay. Milestone metrics do not use that method `[M]`. Video metrics are in Ads Manager under Columns > Video engagement; for carousels they sum all videos (other metrics are per card); milestone metrics are not available during a live broadcast boost `[M]`.

**Worked example: cost per play `[I]`.** An ad spends USD 300 and records 27,000 3-second plays and 6,000 ThruPlays. Cost per 3-second play = 300 ÷ 27,000 = USD 0.0111; cost per ThruPlay = 300 ÷ 6,000 = USD 0.05.

**Hook rate and hold rate: practitioner ratios.** Meta has no definition of either (section 5). One vendor states them `[P]`:

- Hook rate = 3-second video plays ÷ impressions.
- Hold rate = video plays that reached the halfway point ÷ 3-second video plays.

*Worked example `[I]`.* An ad delivers 100,000 impressions, 27,000 3-second plays and 12,150 plays that reached 50% of the length. Hook rate = 27,000 ÷ 100,000 = 27%. Hold rate = 12,150 ÷ 27,000 = 45%. Read together: 27 in 100 people got past the opening, and 45 in 100 of those stayed to the middle. Because Meta's milestone counts include viewers who skipped ahead and are not unique-seconds counts `[M]`, this hold rate can be slightly higher than the share who watched continuously to the halfway point `[I]`. Other vendors use other formulas (a ThruPlay-based hold rate is mentioned in some vendor material but no source for it was recorded here), so a quoted hold rate means nothing until its formula is stated. Typical values quoted by practitioners are in section 3.9.

**Why the ratios exist `[I]`.** Click-through rate and cost per result describe the end of the path; a video can lose people in the first seconds or in the middle, and those losses show only in play counts. The hook rate isolates the opening; the hold rate isolates the middle.

**Where you see it.** Meta's counts in Columns > Video engagement. Hook and hold rates are not columns in the sources read; they are computed by hand or in a vendor tool (one creator says Ads Creative Studio reports them `[S]`).

**Decision it drives.** Which part of a video to rework: the opening (hook rate low), the middle (hold rate low), or the page after the click (both fine, conversion poor). Practitioner diagnoses are tabled in section 3.9.

**Common mistakes.** Comparing a hold rate computed one way with a benchmark computed another; comparing hook rates across very different video lengths or formats; treating a high hook rate as success when the conversion rate is weak.

Sources: F337–F345; F197, F198; F346 (formulas).

### 2.10 What Meta says about making creative

**What it is.** Meta's own guidance on what to put in an ad. It is short, partly directed at small advertisers, and gives few numbers.

**Meta's statements `[M]`.**
- Meta's direct-response research (method and sample not given) reports that campaigns with both static images and video achieved a conversion lift at a 17% higher rate than static-only campaigns, and suggests video may complement static images or reach different audiences.
- Four simple video types to test against a still image: Basic (animate one or two elements in the first 3 seconds, keeping the benefit or brand still); Brand (bring brand elements or the logo to life in the first 3 seconds); Benefit (animate a benefit in the first 3 seconds: a promotion, product benefit, offer, discount or testimonial); Demo (demonstrate an app, website, product or feature).
- For conversion creative: use the same base photo for the basic, brand and benefit videos; put the animation in the first 3 seconds; use 1:1 or 4:5; make videos ideally 5 to 10 seconds; carry one benefit; add a call to action and a consistent end card; reuse brand templates; upgrading still images to a carousel can also work.
- For lower-cost production: one point of focus in image ads; a carousel when video is too expensive (cards can mix images and videos); shoot on a phone; use GIFs, cinemagraphs and boomerangs for movement in Feed; add automated captions for sound-off viewing; use Meta Creative Hub to mock up designs and preview on mobile. The named third-party apps in the same page are vendor references.
- For engagement: vertical or square ratio; short text; add movement (Ads Manager templates can turn images into a video); use call-to-action buttons and experiment with the ones available per objective and format; shorter videos are usually more engaging on mobile.

**Why it matters `[I]`.** Meta's advice focuses on the first three seconds and on one clear benefit, which is consistent with the view that the ad must earn attention before anything else it contains can count; Meta does not state this mechanism.

**What Meta does not cover.** User-generated content as a creative type, the best length of a video, hook styles, and production volume are not covered by any Meta page read; the figures practitioners give for production volume and concept counts are in section 3.2.

**Common mistakes.** Treating the 17% figure as a forecast (it has no stated method); copying a vendor's "hook" or "UGC" recipe as if Meta recommended it.

Sources: F347–F351, F76.

### 2.11 Creative statistics and benchmarks

**A warning first.** Every figure below is secondary: it comes from a blog, an agency or a vendor repeating or collecting data, not from Meta's own pages, unless it is marked `[M]`. Samples, periods and definitions differ between sources, so figures cannot be added together or used as targets. Use them to see which way a number tends to move, then build your own baseline.

**Meta's own figures.** Meta states +2% conversions for video expansion on Facebook Reels, as a published figure, not a guarantee `[M]`. See 2.4 for the two other Meta figures. Meta recommends comparing hook rate with your own account history rather than a public benchmark; this comes from Meta's AI assistant, which attributes it to Meta, and is unverified `[A]`. The assistant also says the hook-rate article has no benchmarks by format (Reels, Feed, Stories) `[A]`.

**The benchmark tables.** All rows in this section are `[P]` from one benchmark blog dated 25 September 2026 unless another source is named. Meta's own pages give none of these.

**Averages and medians.**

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

**Winners, hit rates and invalid traffic.**

| Who and when | What they found | Conditions | How it relates to the official rules |
|---|---|---|---|
| Motion benchmark, 2026 | A "winner" is an ad that gets at least 10 times the account's median spend; about 5% of Meta ads become winners and about half get little or no spend | More than 550,000 Facebook and Instagram ads, about USD 1.3 billion spend | Newer, larger sample than the March 2026 Motion report in section 3.2 (about 500,000 ads, over USD 1 billion); the 10-times definition fills a gap noted in section 3.2 |
| Motion | Hit rate (share of ads that become winners): text-only 11.60%, product image with text 8.75%, user-generated content 7.56% | Same sample | Matches the values in section 3.3 |
| Lunio vendor report (sells click-fraud protection) | 8.20% of Meta ad clicks are invalid (a vendor estimate, not a precise waste figure); lead generation campaigns show 32% higher invalid-traffic rates than transactional ones | 2.7 billion paid clicks across five platforms | Invalid clicks are not the same as Meta's own invalid-activity filtering; no Meta figure |
| Blog author | Check Meta's status page before rebuilding a campaign when results fall suddenly; the status history lists 20 resolved incidents in 2026 (12 delivery, 6 creation or editing, 2 reporting) | Counts from Meta's Ads Manager status history; opinion for the advice | 12 + 6 + 2 = 20 `[I]` |
| Blog author | If CPM rises while CTR stays stable, read it as auction or audience pressure; if clicks stay stable but onsite engagement weakens, read it as traffic quality or landing-page trouble; Ads Manager conversions and ROAS can fall after the March 2026 attribution change even when backend revenue moves much less | Opinion; Facebook | See [10-measurement](10-measurement.md) for attribution; not an official diagnostic order |
| Blog, quoting Meta | From March 2026 website and in-store conversions count as click-through conversions only when someone clicks a link; the engaged-view threshold for video ads dropped from 10 seconds to 5 seconds | Reported as part of the March 2026 attribution change | Matches the platform's attribution statements recorded in module 10 `[P]` |

**What agency account data says about creative volume and variety.**

| Who and when | What they found | Conditions | How it relates to the official rules |
|---|---|---|---|
| Synergist Digital Media, 26 Nov 2025 | After one Shopify brand created 15 genuinely different concepts, CPA improved 47%; its first setup with 5 product images on different backgrounds gave an 11% bump | One brand; period not stated | Supports the concepts-over-variants point in section 3.2; one case |
| Same author | Reshooting videos with bold text overlays and visual metaphors in the first second raised CTR 34% for one B2B SaaS client, while the original talking-head videos had minimal impact; the first 1 to 2 seconds of video must work as a static image | One client; opinion | Consistent with the hook-rate logic in section 2.9 |
| Same author | For one luxury goods client, engagement-optimised automatic enhancements raised CTR 12% but the brand team ended the campaign | One client | Shows a higher CTR need not mean a better outcome for the brand |
| Same author | Campaigns that kept performance added new assets every 2 to 3 weeks; recommends 3 to 5 new concepts per month, a 30 to 40% higher creative production budget when planning 2026, and says campaigns under USD 1,000 a month do not give the AI enough data | Opinion from the 50-campaign test; manual testing time cut by about 60% | Meta gives no monthly budget minimum or refresh interval |

Sources: F681–F684, F687, F688, F728, F735, F737, F738, F740, F741; F685, F686, F725–F727, F729–F734, F739; F689–F691, F745, F750–F753, F755

## 3. Practitioner evidence

All rows are `[P]`: named practitioners, agencies, vendors and trade press. Many authors sell creative tools or services, which is flagged as "vendor". Figures that reached the sources only through a second party are marked second-hand. Creator-video claims without disclosed data are in section 4.1.

### 3.1 How creative affects delivery, diversification and "similarity"

What the evidence amounts to: practitioners agree on the direction (more genuinely different creative helps the system) and disagree on the mechanism by which Meta judges two ads to be "the same". None of it is Meta documentation, and the two competing mechanisms (first three seconds versus thumbnails) cannot both be right.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Motion presenter, January 2026 | After the Andromeda change more variations are needed to find winners; concept diversity means different emotional angles, and the same angle shown as video, static and carousel is not diversity | Vendor (Motion); talk; no test shown; says Andromeda "fully rolled out in 2024", unsourced | Adds an opinion on creative volume; Meta's engineering dates for Andromeda are in 01 |
| Same presenter, relaying a Meta executive (Matt Steiner), January 2026 | Account structure does not affect Andromeda's ability to find the best ads; the presenter says structure matters for budget flow and reporting | Second-hand; not verified | Meta's documented position is to consolidate (01 section 2.10); unresolved |
| Mile Marker (agency), 2026-01-28 | Variants without concept diversity are incremental tweaks; concepts without variants fatigue quickly; delivery cycles are faster so creative is exhausted sooner | Opinion; no measurement | Adds; consistent with section 2.8 on fatigue |
| Loomer, 2025-08-19 | After Andromeda keep ad sets broad, use Advantage+ defaults, run one campaign per goal and move targeting into the creative; creative diversification should replace demographic targeting; write for pain points and personas | Opinion | Partly consistent with Meta's consolidation advice; "replace targeting" is not a Meta statement |
| Olly Hudson (agency founder), 2025-10-06 and 07 | Meta treats two ads as identical if their first 3 seconds are similar; a new first 3 seconds counts as a new ad; Meta flagged several top Spacegoods ads as "highly similar" despite different people and scripts | Workshop account, second-hand; one account audit | Not documented by Meta; conflicts with the thumbnail model below |
| Lorenzo (creative studio), 2026-10-15 | When ads look alike Meta treats them as one; a new ad gets its own chance at new people only when it looks different | Vendor | Not documented |
| Fastlane (vendor), 2026-11-22 | A "Creative diversity" column rates ad sets High, Medium or Low; it looks only at image and video thumbnails within an ad set, so copy changes do not change it; a 70% change in the frame counts as new (vendor rule); ad sets built around one creator or hero shot score Low | Vendor; rules of thumb | The column existed, unticked, in the account observed on 30 November 2026 and its tooltip called it estimated and in development `(UI)`; the rating scale and the 70% rule are not on any Meta page |
| Same author's earlier post, 2025-10-07 | A creative-similarity reporting test was rolling out to a random sample of accounts; a similarity score, a Creative Health panel and the diversity column are three features in about a year | Author's account; dates do not line up with a single rollout | Naming suggests stages of one feature; unresolved |
| Kanish, 2026-01-27 | Give Meta "diverse creative signals" and let the models work out the rest | Low confidence; business not stated | Consistent in spirit with Meta's diversification advice |

Sources: F352–F358; F359–F377.

### 3.2 How many ads, how many concepts, how much to produce

What the evidence amounts to: ad-count advice ranges from 3 to 50 per ad set with no shared test behind any figure; production-volume advice scales with budget and comes mostly from vendors who sell creative software or services.

**Ads per ad set**

| Who and when | What they recommend | Conditions | Relation |
|---|---|---|---|
| Web Tonic (vendor), 2026-08-21 | 3 to 6 live ads per ad set for most budgets; consolidate rather than fragment | Low confidence | Consistent with Meta's consolidation advice; the number is not Meta's |
| Motion, January 2026 | Campaign-level campaign budget, ad sets grouped by concept or persona, 10 to 20 ad variations per ad set, minimum spend to force delivery to new creative | Vendor; recommendation, no result shown | Within Meta's 50-ad limit; more than Web Tonic's |
| Mile Marker (agency), 2026-01-28 | 20 or more creatives per ad set is often counter-productive with a small budget because learning slows and delivery fragments | Opinion | Agrees with Meta's reasoning (section 2.2) |
| Loomer, 2025-08-19 | Meta's "at most six ads" advice dropped away in February (year not stated); he runs one ad set with 50 ads and advises going beyond a two- or three-ad minimum | Single practitioner; no results promised | Disagrees with the small-number view; Meta's page states no count |
| An advertiser's reply, 2025-10-07 | Add new creative to existing ad sets until about 50 ads; start with 5 to 8 flexible ads, turn off the worst after 4 to 5 days, add 5 to 8 new test ads | One account; low confidence | Within Meta's limit; untested |

**Production volume, concepts and winners**

| Who and when | What they found or do | Conditions | Relation |
|---|---|---|---|
| Motion, January 2026 | 50 to 100 ads a month from about 10 concepts with 5 to 10 hook variations each; a four-week cycle launching about 15 to 20, 10 to 15, 10 to 15 and 15 to 20 ads in weeks 1 to 4 (the source totals this to 50 to 80; the weekly ranges add to 50 to 70) | Vendor; recommendation | Adds; the arithmetic mismatch is ours `[I]` |
| Web Tonic, 2026-08-21 | One concept yields about 3 to 5 ads (hook swaps, opening-frame changes, aspect-ratio adaptations, copy variants). Quotas by monthly spend (new concepts, ads per week, testing budget): under USD 10K: 1 to 2, 3 to 5, 20 to 25%; USD 10K to 50K: 2 to 4, 5 to 10, 20%; USD 50K to 150K: 4 to 6, 10 to 20, 15 to 20%; USD 150K to 500K: 6 to 10, 20 to 40, 15%; USD 500K and above: 10 to 15, 40 to 60, 10 to 15% | Vendor; method not disclosed; low confidence | Adds; no Meta equivalent |
| Motion report, March 2026 | About 500,000 ads, over USD 1 billion of spend, 6,000 brands. Share of ads that were winners by monthly spend tier: Micro 3.7%, Small 6.2%, Medium 7.3%, Large 8.1%, Enterprise 8.2%. Creatives tested per week (all accounts / top 25%): Micro 2.80 / 4.83, Small 4.10 / 8.09, Medium 6.67 / 15.95, Large 11.24 / 31.11, Enterprise 18.85 / 54.64 | Vendor; values read from charts; "winner" not defined; another edition of the study is cited as 578,000 creatives, 6,000 accounts and USD 1.29 billion | Adds; shows volume rising with spend, not that volume causes results |
| Motion, March 2026 | 5 to 8% of ads win: 20 ads give about 1 to 1.6 winners, 50 ads about 2.5 to 4; with equal budgets, brands launching more creative get about twice the winners. A warning: account A with 5 launches and 1 winner (20%) has fewer winners than account B with 50 launches and 5 winners (10%) | Vendor; winner undefined | Arithmetic checks: 20 × 5% = 1 and 20 × 8% = 1.6 `[I]` |
| Web Tonic, 2026-08-21 | Most accounts turn 10 to 15% of tested ads into winners, strong accounts 20 to 25%; ads to test = winners needed ÷ win rate, then ÷ 3 to 5 ads per concept | Vendor; no source for the win rates | Disagrees with Motion's 5 to 8% (winner not defined in either) |
| Mile Marker, opinion | Upper funnel can support more concepts if each gets budget; mid-funnel a tighter set; lower funnel fewer concepts and more performance variants | Opinion | Adds |
| Charles Group via Marketing Brew, 2026-04-07 | One client asked for 300 unique assets under one concept; four personas × five concepts reached 1,000 assets; the agency's view is that several fully distinct concepts beat many minor variations | Agency opinion; interview | Adds; consistent with the concept versus variant distinction (4 personas × 5 concepts = 20 concept-persona pairs, so 1,000 ÷ 20 = 50 assets per pair `[I]`) |

*Worked example of Web Tonic's formula `[I]`.* To obtain 2 winners at a 15% win rate you must test 2 ÷ 0.15 = about 13 ads; at 10%, 2 ÷ 0.10 = 20 ads. At 3 to 5 ads per concept that is between 13 ÷ 5 = about 2.7 and 20 ÷ 3 = about 6.7 concepts, so roughly 3 to 7. The output depends wholly on the unsourced win rate.

Sources: F378–F395; F396; F397–F401 (study editions, section 4.1); F589

### 3.3 Formats and creative types

What the evidence amounts to: vendor ordering of creative types by "hit rate" and a single-account test; neither reaches Meta's own claim in section 2.10, which has no method either.

| Who and when | What they found or do | Conditions | Relation |
|---|---|---|---|
| Motion, January 2026 | Hit rate by asset type: text only 11.60%; product image with text 8.75%; lifestyle-product image 7.59%; user-generated content (UGC) 7.56%; high-production 6.87%; GIF 6.82%; illustration 6.80%; UGC mashup 6.28% | Vendor; definitions not given; differences under 5 percentage points, read as ordering only | Does not agree or disagree with Meta's 17% claim (which compares static-only with static plus video campaigns) |
| Loomer, 2025 | In a test of five ads, a two-card carousel was the worst format | Single account, USD 50 a day; test ended early | Not generalisable |

Sources: F402, F305.

### 3.4 Advantage+ creative and generative AI

What the evidence amounts to: Meta's own results claims are relayed by trade press without method; agencies report unwanted edits and re-enabled features; Meta's relayed statement says opt-outs persist. These two accounts conflict and neither is on a Meta page.

**Meta's claims, as relayed.** These figures were published by Meta (or reported as Meta's) and reached the sources read through trade press; no method is given and they cannot be compared.

| Who and when | Claim | Conditions | Relation |
|---|---|---|---|
| Meta announcement relayed by trade press, 2025-11-30 | Advantage+ creative users saw a 22% increase in ROAS; businesses using image generation saw a 7% increase in conversions; over 1 million advertisers created 15 million ads in one month | Meta's figures as reported by trade press; the 7% and 15-million figures also appear in an early-stage (2024) Meta post `[E]` | Cannot be compared with other Meta figures; no baseline |
| Unidentified incrementality test cited by trade press, 2025-11-30 | Advantage+ generated 17% of the conversions Meta's attribution reported | Test not identified; low confidence | Conflicts with the 22% claim in framing (ROAS versus share of attributed conversions); unresolved; see [10-measurement](10-measurement.md) for the attribution distinction |
| Meta's Q1 2026 earnings call, relayed 2026-04-30 | Over 8 million advertisers use at least one AI creative tool, up from 4 million at the end of 2024; image animation expanded to Instagram Reels, Facebook Reels, Facebook Feed and Instagram Stories; advertisers using video generation had 3% higher conversion rates | The transcript was later read: the 8 million figure is as Meta's CFO stated it; the 4 million baseline is not in the call; by Q3 2026 the call gives nearly 10 million advertisers | Meta claim; no method |
| Meta's single-case figure | A small e-commerce advertiser (ObjectsHQ) saw a 60% ROAS increase in the text-generation test | One case named by Meta `[E]` | Not a general result |
| Trade-press account of a June 2026 Meta announcement | Brand-aware generation tools, a Tools tab, text generation for headlines and captions, improved translation and a streamlined approval flow | Select advertisers; not confirmed on a Meta page | Adds |
| Trade press, September 2025 | Dynamic Media is on by default for Advantage+ catalogue ads, enforced by 2025-10-20 | Not confirmed on a Meta page | Adds to the defaults table in section 2.4 |
| Trade press, 2025-08-20 | Restricted-word controls were added for AI-generated text | Not confirmed on a Meta page | Adds |

**Practitioner and agency accounts.**

| Who and when | What they found or do | Conditions | Relation |
|---|---|---|---|
| Loomer, November 2026 (47 enhancements) | Brand settings (logo, font, colours, tone, restricted words) influence AI text and image output; accept Text Generation; Image Generation "sometimes acceptable"; keep Optimize Website Destination, Product Browsing and Browser Add-Ons off unless high-ticket; keep Website Summaries and Site Links on; turn off Video Generation for outputs with fake people; keep Translation on; leave many enhancements on and turn off specific ones where context calls for it | Opinion | The count of 47 differs from Meta's list of 30 (section 2.4), which may reflect a different page or later additions; unresolved |
| Loomer (AMP article) | Each enhancement or text variation is a possible ad version; turning one off needs a clear reason; enhancements are shown only to some people and placements where Meta predicts improvement | Opinion | Consistent with Meta's statement that changes apply only where expected to help |
| Meta statement relayed by trade press, 2026-04-07 | Advertisers who opt out keep that preference for future campaigns, are not penalised, and Advantage+ use is not a weighted delivery factor; if manual controls pass certain thresholds a campaign may switch to the Advantage+ off state and the system may prompt re-enabling | Statement relayed; no Meta page read | One side of the opt-out conflict |
| Meta spokesperson, 2026-04-21 | Advertisers can opt out of AI creative testing at any time in Ad Account Settings; Meta runs the tests on a small share of impressions | Relayed by press | Same side |
| Agencies, 2026; Business Insider, 2025-10-29; Shopifreaks, 2026-01-05 | Unwanted edits (size, background, full reimagining, a stretched image; edits to clothing, footwear and e-bike ads); AI features re-enabled on duplicated approved ads; toggles hard to find; some budgets included AI creative testing; one agency CEO says his team spends two to three mornings a week, up to an hour per account, checking that enhancements are off, and that the setting "randomly turns on" | Anecdotal; agencies | Other side of the conflict; unresolved |
| Meta spokesperson (relayed by Shopifreaks) and a clothing brand | Meta says full image generation can be reviewed before running; the brand says it could not preview its AI image | Conflicting accounts | Meta's rule that advertisers must preview AI-made creative (section 2.4) is not shown to be unmet in the sources |
| Marketing Brew, 2026-04-07 and 2026-04-21 | Most large brands avoid generative creative over legal risk from undisclosed images; one growth agency says Meta's creative AI gave consistently worse results than its third-party system; Hawke Media says Advantage+ steers spend to low-quality placements and regions; one brand says Meta's tools modified its ads without its knowledge and Meta turned off AI testing at its request | Interviews; low confidence; single brands | Adds; no data |
| Dan Pantelo, 2025-11-25 | Enhancements are auto-on for most accounts; can rewrite headlines, mix primary text with descriptions, add animations and adjust brightness and contrast | Author's description | Meta says only that some are on by default |
| A user's Ads Manager observation, 2025-03-25 | The enhancements counter showed 0/10 with "optimize text per person" enabled; turning off the text enhancements changed it to 0/11 | Single user | Shows the counter is not a simple count of what is on |
| Observation of 100 top ads, 2026-10-15 | None of the 100 top ads from 10 large direct-to-consumer (DTC) accounts read as AI-made; four AI-made drama ads from different brands shared one hook template | Author's sample; vendor; the same post says the Ad Library has no AI label, so a zero means "none spotted" | Adds; internal tension noted |
| Author of a 50-campaign test, 26 November 2025 | Start with 20 to 30% of budget in Advantage+ campaigns and scale after testing `[P]` | Opinion; based on the author's own 50-campaign test; region not stated | Partly supported by the platform's advice to review previews and turn off options you do not want; the platform gives no budget split |

**Advantage+ creative: what practitioners measured.** The largest new dataset is one agency's test of 50 campaigns, published 26 November 2025. It is vendor-side opinion and own data, not a controlled experiment.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Synergist Digital Media (agency), 26 Nov 2025 | Advantage+ Creative averaged a 23% better cost per conversion than manual campaigns `[P]` | 50 campaigns, about USD 2.1M total spend, e-commerce, B2B and lead gen, past eight months; region not stated | Meta gives no comparable average; section 3.4 has only Meta's 22% ROAS claim |
| Same test | 14 of 50 campaigns improved by 40% or more; 4 had 8 to 15% higher cost per acquisition than manual controls; 11 changed by no more than 5% either way `[P]` | Versus manual controls. 50 − 14 − 4 − 11 = 21 campaigns remain unreported `[I]` | The average hides a wide spread; the 23% average is therefore not what a typical campaign got |
| Same test | Three of the four underperformers were B2B companies selling technical products `[P]` | 4 of 50 campaigns | No platform statement |
| Same test | Campaigns letting the AI modify headlines and primary text with brand safety guardrails averaged 19% better than locked-text campaigns; one finance client's best AI-rewritten headline did 28% better with approved regulatory terms left unchanged `[P]` | Own test; one finance client | Matches the platform's block-words and tone controls (above) |
| Same test | With little creative input the AI made minor changes and performance stayed flat; 10 to 15 distinct concepts recommended before running; one outdoor-gear client saw 247 combinations tested; mismatched image and headline pairs beat logical pairs by 31% for that client `[P]` | One campaign; opinion; one client | Extends the point in section 3.2 that variants of one concept add little |
| Same test | Early results from three campaigns suggest Advantage+ Creative works well together with Advantage+ Shopping `[P]` | Three campaigns; early | No platform statement |
| Marketing Brew, 7 April 2026 | Meta said that as of March, opting out of Advantage+ creative is saved for future campaigns; a media buyer at an agency says marketers are often opted into new AI features without choosing them `[P]` | Quotes a Meta spokesperson; opinion | Same two sides as the Meta and agency rows above (unresolved) |
| Marketing Brew, 7 April 2026 | Meta says advertisers who opt out of AI features are not penalised and delivery optimises to the objectives set; manual controls beyond certain thresholds may switch a campaign to Advantage+ off, reducing automation benefits; threshold values are not disclosed `[P]` | Spokesperson statements; not independently verified | The threshold values appear on no platform page read |
| Marketing Brew, 7 April 2026 | Meta says Andromeda changes in Q3 2025 gave a 14% improvement in ads quality on Facebook; Hawke Media says Advantage+ makes up 60 to 70% of its Meta spend; a growth agency says Meta's built-in creative AI did worse than its third-party systems `[P]` | Statements and agency data; no figures for the last | Adds; no method |

Sources: F403–F420, F395, F421, F422; F423–F428; F429–F433; F590; F651–F657, F667, F742–F749, F754–F761

### 3.5 Flexible ads and dynamic creative

What the evidence amounts to: Meta's own pages on the format are in section 2.5; the behaviour described here comes from one prolific practitioner, who did not check Meta's documents.

| Who and when | What they found or do | Conditions | Relation |
|---|---|---|---|
| Loomer, 2025-04-14 | Flexible ad format: up to 10 images or videos (mixed allowed) per ad; Sales or App promotion only (he cannot explain why); with Sales the Website conversion location is needed; not compatible with Advantage+ catalogue ads; no per-placement customisation; one destination URL; no breakdown by creative (April 2025); Meta crops media and can turn groups of static images into slideshow videos; keep 4:5 and 9:16 key content in a centred square safe zone | Meta documents not checked | The "up to ten assets" matches Meta's limit (section 2.2); the rest is unconfirmed |
| Loomer, 2025-04-14 | The flexible format is not a split-test feature because results cannot be seen per image; 10 images × five primary texts × five headlines is too small a sample for per-creative conclusions; group creative into one design theme, one flexible ad per theme (three ads, nine variants); Meta's Creative Groups option (described 2024) appears only in some accounts | Opinion; single account | The arithmetic in section 2.5 supports his sample-size point |
| Loomer, 2025 | Two flexible ads in one ad set with 10 creatives each (images in one, videos in the other), using 9:16 creative that crops to 1:1 | One advertiser; no results | Adds |
| Search Engine Journal, 2025-11-12 | Breakdown by creative shows per-image and per-video clicks, link clicks, impressions, CPC, CTR, reach, frequency and spend; custom conversions cannot be broken down by asset; dynamic creative shows which assets are served most and get the highest CTR | Screens as of October 2025 | Corrects the April 2025 "no breakdown" statement; see section 2.5 |
| Report dated 2026-10-27 | Reporting expansion: Breakdown > Creative > Media shows per-image and per-video impressions, clicks and spend; Breakdown > Dynamic creative element shows text variations; excludes carousel and collection ads; availability varies by account | Needs check; some values labelled estimates in a 5 November 2026 examination, second-hand | Later state of the same feature |
| Social post, 2026-03-04 | An account can hold up to 1,000 dynamic creative ads including switched-off ones, and up to 250 live ads per Page unless the Page spends over USD 100K a month | Author | The 1,000 figure matches Meta's account limit; the 250 matches Meta's "Ad limits per Page" page for Pages spending under USD 100K in their highest month `[M]` (see [03-campaign-structure](03-campaign-structure.md)) |
| Synergist Digital Media (agency), 26 Nov 2025 | Keep about 60 to 70% of creative flexible for the AI, with logo, claims and regulatory language locked `[P]` | Opinion from the 50-campaign test | Platform gives no share; consistent with the block-words control in 2.4 |

Sources: F305, F415, F203–F208, F308, F209, F210; F211; F434; F667

### 3.6 Partnership ads and creator content

What the evidence amounts to: the only quantified results are a vendor's A/B tests with undisclosed samples and a Meta-authored white paper known through trade press; neither is independent.

| Who and when | What they found or do | Conditions | Relation |
|---|---|---|---|
| BMG360 (self-described badged Meta partner agency), date not given | About USD 5,000 of Meta ad credits in A/B tests of creator-led partnership ads against brand-made ads, same budget and audience: +53% click-through rate, -19% cost per acquisition, +35% ROAS in creator-led segments; +296% engagement for one fashion client | Vendor; no sample sizes or dates; the same headline figures recur, so not independent | Adds; no Meta equivalent |
| Meta white paper (54 pages, 2026-10-07) via trade press, 2026-10-11 | Mixing at least 30% partnership ads into business-as-usual campaigns gave a 45% lower median cost per incremental purchase across 20 Europe, Middle East and Africa (EMEA) Conversion Lift studies | Meta-authored; method and dates not given in the article | Meta claim relayed; see [10-measurement](10-measurement.md) on lift |
| Same paper citing Institute of Practitioners in Advertising (IPA) data (October 2025) | Creators' short-term return on investment index 99 (all media 100) and long-term 151 with a 3.35 multiplier, against 3.27 for linear TV and 1.98 for paid social (landing page: 220 campaigns, 144 brands) | Needs check; second-hand | Adds |
| Meta's framing in the paper | The creator return gap is a measurement problem; five moves: confront the shift, convert with creators, craft the creative, connect organic and paid, confirm payback | Meta position, relayed | Adds |
| Trade press, June 2026 | Creator Marketplace (listing more than 5 million Instagram creators) and Partnership Ads Hub to merge later in 2026 | Not confirmed on a Meta page | Adds |

Sources: F435–F439.

### 3.7 Creative testing

What the evidence amounts to: practitioners describe the creative testing feature in detail, but different authors give different variant counts, test lengths and budgets, and none was checked against a Meta page. Their descriptions of the feature are therefore a set of reports, not documentation.

| Who and when | What they found or do | Conditions | Relation |
|---|---|---|---|
| Loomer, 2025-10-13 (updated 2026-01-02) | Creative Testing sits in the Ad Creative section; "Set Up Test"; 2 to 5 test ads, a test budget, a test length (default 7 days in his view), a comparison metric (cost per result, CPC, CPM, or cost per standard event, custom event or custom conversion); confirming only saves settings, then ads must be edited and published; creating a test duplicates the ad being edited and the original is not part of the test; the test needs the Highest volume bid strategy; Meta spreads similar spend across test ads during the test and afterwards does not necessarily give most budget to the best performer | Single practitioner; screens and behaviour as he saw them | Adds; conflicts with the next row on the original ad |
| Search Engine Journal, 2025-11-12 | Open the edit view of an existing ad, scroll to Creative Testing, Set up test, pick up to five ads, set budget and a test length up to 30 days, choose a metric, confirm, then edit the new creative; learnings can be kept in the ad set | Screens as of October 2025 | Conflicts with Loomer on whether the original ad takes part, and on default length versus maximum length |
| Loomer, later update to the same post (January 2026 per the author) | Lifetime budgets are supported, not only daily budgets | Date from the author | Adds |
| Loomer | A rule of thumb of about 50 optimised events a week before a result is meaningful; he would like the top performer to reach about 50 conversions by itself; test meaningfully different ads (formats, themes, personas, angles), not subtle changes | Opinion | Echoes Meta's learning threshold (01); for an A/B test Meta's early-result figure is 100 events (section 2.7) |
| Loomer's test, 2025 | Five ads at USD 50 a day with Complete Registration as the goal (expected cost USD 3 to 5): the flexible image ad was best, a two-card carousel worst, flexible video about USD 1 more per registration than its image version | Single account; test ended early; not generalisable | Illustration only |
| Web Tonic (vendor), 2026-08-21 | Run a test until it has enough conversions to judge, typically several days to two weeks; judging after one day measures noise; confirm conversion tracking first (pixel and Conversions API deduplication); no conversion threshold | Low confidence | Agrees with Meta's "at least 7 days" |
| Ben Radack, 2025-04-18 and 2026-01-19 | Larger accounts: ad-set budgets with one concept per ad set and 3 to 4 variations; smaller accounts: campaign budget optimisation with a new ad set per test and a minimum spend per ad set; in a campaign budget Meta concentrates spend on one or two ads and ignores the rest; ad-set budgets give each ad set its own spend and per-ad data | Author's practice and reasoning | Adds; consistent with Meta's statement that the system gives better ads more delivery (section 2.2) |
| Camm, 2026-03-07 | Test campaign on ad-set budgets, one new concept per ad set from USD 100 a day; scale a winning ad set's budget when it hits its KPI; a separate cost-cap campaign scales winners with the cap starting at the average CPA of winning ads; a landing-page test as three ad sets differing only by URL | Author's practice | Adds |
| Ryan Clogg, 2025-05-02 | Test in ad-set budgets with one ad per ad set to isolate the variable, then scale winning post IDs into a campaign budget | No data | Adds |

Sources: F440, F441, F299–F308; F442–F450.

### 3.8 Creative fatigue

What the evidence amounts to: practitioners quote frequency and impression thresholds and decay curves, but the numbers differ by source and none comes from Meta. Independent research from other media suggests wear-out is gradual rather than a cliff.

| Who and when | What they found or do | Conditions | Relation |
|---|---|---|---|
| PPC Land, 2026-10-21 (consensus summary) | Signals: frequency rising week on week; CTR falling over several consecutive days; cost per result rising; for video a falling hook rate | Trade press summary | Consistent with section 2.8; Meta itself uses only cost per result |
| Atria (vendor guide), 2026-06-03 | Top-of-funnel frequency above 2.5 to 3.0 is a warning; fatigue appears in two to four weeks | Cites no sources; low confidence | Meta gives no frequency threshold |
| Web Tonic (vendor), 2026-09-19, dataset 1 | 368 ads, 15 DTC brands, 48.45 million impressions: 80% of creatives never reached 100,000 lifetime impressions and 89% never reached 250,000; median creative ran 18 days and 10,665 impressions | Small sample; vendor | Adds |
| Web Tonic, dataset 2 | 57 creatives, 13 brands, at least 150,000 impressions each: CTR falls 5.5% from the first 100,000 impressions to 100,000 to 250,000, then broadly flattens; CPA rises 19.6% above baseline by 500,000 to 1 million impressions and stays elevated; CPM stays within 3.1 points of baseline | Small sample; vendor | The flat CTR curve weakens CTR as a single trigger; conflicts with "several days of falling CTR" above |
| Web Tonic, same report | Measurable click-through decay starts around weekly frequency 2.0 to 2.8; CPA rises 47 to 98% once weekly frequency exceeds 3.4; CPM can rise 28 to 40% in the first 14 days on the same pool, typically 4 to 7 days before CTR drops | Low confidence; vendor | Overlaps but differs from Atria's 2.5 to 3.0 |
| Web Tonic, separate sample | 2.9 million Meta ads (source and dates not given): median run 3 days; 75% pulled within 8 days; 5% run past 38 days; high-reach ads (500K+ impressions) run a median of 17 days | Low confidence | Adds |
| Loomer, 2026-10-21 (second-hand) | A 2022 Meta study found a 45% drop in performance after four exposures; the average user saw the same ad 4.2 times; he cautions that averages ignore time window and placement | The Meta study was not read | Not on any Meta page read |
| System1, 2023-02-23 | About 50,000 ads: little evidence of ads wearing out | Mostly television; pre-2024 | Different medium; disagrees with a cliff |
| Google researchers, February 2026 (relayed) | Second YouTube impressions carry indexes of 1.5 to 1.8 against a first impression, read as diminishing returns, not a cliff | Second-hand | Different platform |
| Kronrod and Huber, 2019 (relayed) | Heavily repeated ads rated annoying still produced higher brand choice six weeks later, because annoyance faded faster than memory | Second-hand; low confidence | Suggests a trade-off between cost per result and brand effect; not tested on Meta |
| Client example in a 2024 social post | The top video's hook rate fell from 45 to 50% in the first 3 to 4 months to 36% as frequency rose | Single client | Illustrates the pattern in section 2.8 |

Sources: F451–F456, F336, F457–F460; F461, F462.

### 3.9 Video metrics, hook rate and hold rate

What the evidence amounts to: the formulas come from one vendor; benchmarks come from vendors with different samples; two agencies disagree on whether hook rate matters.

| Who and when | What they found or do | Conditions | Relation |
|---|---|---|---|
| Web Tonic (vendor), 2026-08-21 | Hook rate = 3-second plays ÷ impressions; hold rate = plays to the halfway point ÷ 3-second plays; typical hook rate 25 to 30%, above 40% exceptional; hold rates cluster at 40 to 50%, 60% and above is engaging; UGC and phone-shot content reach 35 to 50% hook, polished brand films 15 to 25%; compare within format | Low confidence; the formulas are the only ones recorded | Built on Meta's 3-second play (section 2.9); the ratios are not Meta's |
| Web Tonic, same source | Diagnosis: hook falling with hold steady means the opening has worn out; hold falling with hook steady means the middle no longer holds attention; both falling with frequency rising means audience fatigue; both flat with CPA rising means the cause is not the creative | Low confidence | Our reading of the logic is in section 2.9 |
| Billo (vendor), first half of 2026 | 88,329 Meta video ads with the sales objective, January to June 2026, 14 industries, USD 122M spend, USD 212M purchase value: average hook rate rose from 24.42% to 25.44% while average ROAS fell from 2.41 to 2.17 (about 10%); category examples include Toys and Games with the highest hook rate (28.79%) and ROAS 1.62, and Software with ROAS 1.04 | Vendor; hook-rate formula not stated; medium confidence | Shows hook rate and ROAS can move apart |
| Billo interpretation | A strong hook with weak CTR means the ad reaches the wrong part of a broad audience; strong CTR with weak ROAS points to the post-click page or offer | Vendor interpretation; low confidence | Adds |
| Nõmmann (agency), 2024-07-07 | Hook, hold and link CTR correlate with ROAS for less-obvious products, not for clear offers (fashion, accessories, large-SKU stores); hook-rate benchmarks differ by country, demographic and vertical | Author's client data | Vertical explains much of the disagreement below |
| Lachezar Voynov (agency), 2025-05-06 | Hook rate is irrelevant in most cases and hold rate matters more; ads with a 40% hook rate failed and some with 20% succeeded; a high hold rate usually gets lower CPMs | Anecdote; vendor; mechanism not from Meta | Disagrees with Web Tonic's emphasis on the hook |
| Motion, January 2026 | Track hook rate, hold rate and conversion rate per concept; double down on concepts that convert about 2 times better (labelled hypothetical) | Vendor | Adds |

Sources: F463–F465, F346, F466, F379; F467, F444, F468, F469.

## 4. Field hypotheses (untested)

Every row is a hypothesis, not advice. The "How to test it" column is our suggestion `[I]`; where a test needs a fair comparison, use the A/B test rules in section 2.7 (one variable, same budget, no audience overlap, at least 7 days).

### 4.1 Creator-video and social-post claims `[S]`

Dates are not given for the YouTube creators unless shown. Several creators sell tools or services (vendor).

| Who and when | Claim | How to test it | Relation to Meta's statements |
|---|---|---|---|
| A creator | Meta officially declared creative diversification the top targeting lever in April 2024 | Look for the original Meta statement; if none is found, the claim stays unsourced | Not found on any Meta page read; Meta's diversification advice is in 01 section 2.10 |
| A creator | Andromeda narrows millions of candidates to thousands using creative signals; it also evaluates the viewer's position in the buying journey before choosing an ad | Not testable directly; observe whether a distinct new creative receives early delivery in an existing ad set | Meta's engineering posts describe the narrowing (01); neither "creative signals" nor the buying-journey step is stated there |
| A creator | Meta treats 10 headlines on one photo as one creative idea; four hooks on identical footage count as one ad and fail after Andromeda | Run (a) one video with four hooks and (b) four different videos in matched ad sets; compare the share of spend each ad receives and cost per result | Not documented; a practitioner (section 3.1) says the opposite mechanism (thumbnails only) |
| A creator | Accounts with two creatives rarely reach 50 conversions a week and pay more | Compare matched ad sets with 2 versus 5 creatives on the same budget; track exit from learning | Opposes part of Meta's "fewer ads" guidance; consistent with Meta's diversity advice; unresolved |
| A creator | Sweet spot is 4 to 8 new creatives per ad set; or launch cold ad sets with 25 to 30 completely unique creatives, filming rather than swapping hooks; of 25 to 30 ads only 1 to 3 get most distribution | Launch both set sizes at equal budget; compare spend concentration and cost per result | No Meta figure; the two creators' numbers differ several-fold |
| Threads post, 2026-02-16 | Never add new creatives to existing ad sets, because existing ads have data and take most of the spend | Add the same new ad to an existing ad set and to a fresh one; compare the share of spend it receives after 3 days | Meta says the system favours the ad it predicts will do best, which is consistent; Meta also lists adding a new ad among significant edits (01); one practitioner reports adding an ad did not restart learning (n = 1) |
| A creator | Keep low-performing ads running if the overall ad set ROAS is good | Switch off the weakest ad in one ad set and keep it in a matched one; compare ad-set ROAS after 7 days | Meta advises not to pause fatigued ads (section 2.8) but says nothing on weak ones |
| A creator | Duplicating ad sets to force reach inflates costs | Compare a duplicated pair with a consolidated ad set | Meta says near-identical ad sets fragment delivery (01) |
| A creator | Daily minimum spend per ad set of 1 × target CPA for seven days, then remove it; change only one variable per pair; test five hooks across four formats per product; merge two winning concepts into a hybrid | Treat each as a design for a test; compare with a control | No Meta statement (Meta describes a minimum spend as a target the system tries to reach, not a guarantee; see [03-campaign-structure](03-campaign-structure.md)) |
| A creator | Evaluate incremental ROAS over a 14-day window to pick iteration candidates; ads that bring low-quality leads must be treated as losers even when they win | Compare reported ROAS with lift or holdout results (see 10) and with lead quality downstream | Aligns with Meta's own lift guidance; the 14-day window is not Meta's |
| Creators (several) | The first 3 to 5 seconds should be swapped for new hooks; an AI investigative-journalism format reached a 77% hook rate; image ads have a CTR minimum threshold of 2.92% and video 1% higher; a cost-per-result minimum of USD 20.13 | Read these as one account's numbers; build your own baseline from your account | No Meta benchmark exists for hook rate or CTR; thresholds are account-specific |
| A creator (vendor) | A 99% drop in ROAS in a month indicates fatigue; nearly 20% of impressions on top-spending ads went to people who had seen ads five or more times; ads running three weeks show CTR drops and higher CPM | Chart ROAS, frequency and CTR by week for your top ads; compare with Meta's status | Meta's status uses cost per result only; the rest are single-account figures |
| Creators | Conversion probability drops 45% by the fourth exposure and the average user saw the same ad 4.2 times, attributed to a 2022 Meta study | Find the study; otherwise the claim stays unsourced | The study was not read; the claim appears second-hand in section 3.8 |
| A creator | AI backgrounds are safe but other AI visuals look distorted; AI image backgrounds performed slightly better than originals; turn off Advantage+ enhancements except the option that highlights positive comments; rejecting 95% of AI images works if 1 in 20 succeeds | A/B test the ad with and without the enhancement (section 2.7) | Meta says each enhancement can be switched off; no Meta performance data per enhancement |
| A creator | Meta AI translates audio and lip-syncs Spanish, Portuguese and Hindi | Check the voiceover translation setting in your account | Meta's developer page says voiceover translation is English to Spanish only; the creator's claim conflicts and is unconfirmed |
| Creators | Allocate 30 to 50% of ad spend to partnership ads (brands under 25% or 5% suffer); micro-creators under 50K followers perform best on Meta (a survey by a vendor, Modash); personal storytelling is the top scaling format; test both identity formats; negotiate lifetime ownership of creator content; a famous influencer whose followers miss the target audience is a common mistake | Split a budget between partnership ads and brand-made ads at different shares; compare cost per incremental purchase using a lift test | Meta's white paper, via trade press, tested a mix of at least 30% (section 3.6); no Meta page gives an ideal share |
| A creator | Carousel and collection formats improve performance; minimalist static flatlays underperform because they lack human connection | A/B test the format variable (section 2.7) | Meta's research claim on static plus video is in section 2.10; no Meta data on carousel or flatlays |
| Creators | Top-quarter large accounts ship 31 new creatives a week against 11; Dribble Up raised its weekly count to 50; only 5% of creatives spend ten times the median; the auction rewards accounts shipping 20 fresh creatives a week over two | Compare your own launch rate against win count over a quarter | Cites the vendor study in section 3.2; volume's causal role is untested |
| Creators | Staged variation: Stage 1 net-new concepts (test short, medium and long scripts); Stage 2 iterations (swap B-roll, repackage talking UGC as a demo, change the actor); Stage 3 expansion (shift the angle, for example back pain to neck pain); five scaling formats (authority, personal history, educational, investigative, comparison); funnel-stage content is missing in most accounts | Run each stage as a separate test with one variable changed | No Meta statement; "concept" and "variant" in section 1 are practitioner terms |
| Creators | B2B formats (spec-sheet ads, case studies, product comparisons); B2B clicks convert at 20 times the value of consumer clicks; source competitor ads from the Meta Ad Library or paid tools and filter by longest running; small USD 1M brands should benchmark USD 10M brands; handmade production takes three weeks and USD 1,000 per ad; an assembly line produces 20 pieces in an afternoon | Not directly testable; use as inputs to a concept backlog | No Meta statement |
| A creator and a social post | Personal storytelling ads beat problem-solution; a 40+ age segment produced higher video retention and website conversions; educational breakdown ads perform well for fashion and beauty; evergreen content is more sustainable than launch content | Test per audience and vertical | No Meta statement; single accounts |
| Social post, 2025-10-07 and 2026-01-27 | Meta says different motivators unlock new audiences 89% of the time; "preheating creatives" is Meta-confirmed best practice; Meta now recommends 16 ads per ad set | Look for the original Meta source; none was found | Unsourced; none of the three appears on a Meta page read |
| A creator (vendor) | The Ads Creative Studio (under All tools, then Advertise) can scale top creatives by purchase ROAS and reports hook rate, hold rate and ThruPlay | Check whether the tool exists in your account and whether the formulas are stated | Not on any Meta page read; vendor |
| Creator video on Advantage+ Audience, 2026 `[S]` | After the Andromeda retrieval change, advertisers must upload about 10 to 15 or more creatives because creative now drives targeting | Compare delivery share and cost per result in two matched ad sets, one with 3 distinct creatives and one with 12 | Consistent in direction with section 2.1 (the ad shapes who sees it); the platform names no number of creatives |
| Creative testing video (Jon Loomer), 2026 `[S]` | Under Andromeda, creatives must vary in format (static, video, carousel), video length, primary text and headlines | Run one ad set with four variants of one format and another with four formats; compare delivery share | Direction matches the concept-versus-variant guidance in section 2.2; no platform figure |
| Creative testing video, 2026 `[S]` | On broad targeting, creative text and visuals drive targeting more than ad set demographic settings | Change only the creative in two matched ad sets and compare who is reached (age and gender breakdown) | Consistent with section 2.1 |
| Catalogue ads video, 2025 `[S]` | Catalogue ads support a single image or video for one product and a carousel for slideshows; the collection format creates an Instant Experience and can auto-make cover videos from product images | Create one of each in a test catalogue and read the preview | Partly matches the platform's pages: three catalogue formats (single image, carousel, collection) `[S]` |
| Custom DPA feed video, 2026 `[S]` | Standard 4:5 product images show white bars unless custom frames or feed treatments are used; standard feeds with white backgrounds go stale and limit reach; custom video feeds can carry product videos in the spreadsheet feed | Preview the same product with and without a frame on Instagram Stories | The platform says catalogue images are cropped to 1:1 in some placements (above); the white-bar claim is not on a page read |
| Catalogue ads video, 2026 `[S]` | Catalogue image templates let you add logo or discount PNG badges, crop non-square images and choose background colours | Open the template step in a test catalogue ad | Not found on a platform page read |
| Catalogue ads video, 2026 `[S]` | Pixel and Conversions API data trigger carousels that match a user's browsing history; Meta AI shows the product the user is likeliest to buy first | Compare the first card shown with the viewer's last viewed product in a test | Matches the general catalogue logic in [07-catalog-commerce](07-catalog-commerce.md); no platform figure |
| Creative testing video (Jon Loomer), 2026 `[S]` | Using 5 primary texts and 5 headlines can generate thousands of variations from one ad; the music enhancement lets you choose up to five tracks | Count the options offered in the enhancement screen | The platform says up to five variations each of primary text and headline for text generation (above) |
| Same video `[S]` | Meta AI video translation covers Spanish, Portuguese and Hindi with lip-sync | Check the translation option on a test video | Contradicted for ads: the platform's voiceover translation is English to Spanish only, an AI voice similar to the speaker, for single videos in Facebook and Instagram Feed and Reels; Portuguese, Hindi and lip-sync are not listed for ads |
| Catalogue video, 2026 `[S]` | Dynamic Media, placement adaptation, generated backgrounds and info labels change uploaded catalogue visuals automatically; Advantage+ Sales campaigns support multiple ad sets | Compare the catalogue preview with the source image | Partly matches the enhancement list above |
| Ads Manager observation (video), 2026 `[S]` | A breakdown compares original images against AI-generated images | Look for it under Breakdown in a test account | Not found on a platform page read |
| Creative testing video (Jon Loomer) `[S]` | One flexible ad holds up to 10 images or videos | Count slots in a new flexible ad | Agrees with the figure above (up to ten) |
| Video "Why we turned off flexible ads", 2026 `[S]` | Bundling 10 assets helps high-volume brands get around Meta page limits; DTC brands instead create cloned or regional pages | Count live ads per Page before and after | Not covered by a platform page read; section 5 notes the 250 live ads per Page figure |
| Same video `[S]` | Flexible ads hide reporting on individual assets, so you cannot tell which creative drove results | Open Breakdown > Creative on a flexible ad | Disagrees with section 3.5, which records per-image and per-video breakdowns from late 2025 and October 2026; check your account |
| Same video `[S]` | Flexible ads crop images in uncontrolled ways (1:1 stretched to 9:16) and place static images into carousels with poor layouts | Preview every placement in Advanced preview | Meta's flexible media detects cropping risk for images only (section 2.3) |
| Creative video `[S]` | Creatives can be customised per placement, for example 9:16 for Reels and Stories | Use placement asset customisation | Agrees with the placement asset customisation rules above |
| Creative testing framework video, 2026 `[S]` | An automated rule that flags a 15% ROAS drop protects accounts from fatigue | Create a rule on a test ad set and record how often it fires before the cost-per-result label appears | Meta itself uses cost per result (twice the past cost) for its label; no ROAS rule is stated |
| Post-Andromeda strategy video, 2026 `[S]` | When creatives are consolidated in one ad set, ads for every awareness stage are needed to prevent high frequency; up to 32 active creatives in one campaign-budget-optimised ad set maximises learning; duplicating creatives between test and scale campaigns creates overlap and duplicate bidding | Run two structures with equal budgets for two weeks and compare frequency | Consistent with the consolidation advice in [03-campaign-structure](03-campaign-structure.md); the 32 figure is not on a platform page read |
| Creative testing video, 2026 `[S]` | Launch new creative batches weekly; top messaging themes rotate about every two months with seasons; high-click-through "clickbait" ads cause temporary overspend because of past conversion rate assumptions | Record theme winners by month; compare spend before and after a high-CTR ad | No platform statement |
| Creator video, 2026 `[S]` | Full-funnel creative diversity requires supplying top-of-funnel and bottom-of-funnel messages for Meta to allocate; Meta gives about 4 times more spend to lower-ROAS top-of-funnel ads, reaching 61% net new website visitors | Split spend by funnel stage in a breakdown for four weeks | Not on a platform page read |
| Same video `[S]` | Creative diversity needs distinct messages, visual contrast and different customer-persona angles inside ad sets | Label ads by message and angle; count distinct angles per ad set | Matches the definition of a concept in the key terms |
| Case-study video, 2026 `[S]` | Reusing existing ad posts with high social proof and engagement improves conversion performance | Run a post-ID ad against a new-creative ad with matched budgets | Meta's existing-post ads keep their likes and comments; no performance claim is stated |

Sources: F470–F491, F397–F401, F492–F553; F362, F554, F375, F555; F378; F591; F613–F616, F765–F767, F769–F772; F648–F650, F658–F663; F668–F672, F763, F781; F676, F677, F775–F777, F779, F780; F773, F774, F778, F782

### 4.2 Answers from Meta's AI business assistant `[A]`

The answers below were given by Meta's AI assistant on 30 November 2026. They are not Meta pages. Where an answer matches a Meta page that is cited in section 2, the page is the evidence and the answer adds nothing; where there is no page, the answer is only a hypothesis.

| Who and when | Claim | How to test it | Relation to Meta's statements |
|---|---|---|---|
| AI assistant, 2026-11-30 | The system reads an ad's image, video, text and headline to infer the offer and the people likely to respond; content influences who sees an ad more strongly than targeting settings alone; clicks, reactions, comments and started conversations tell the system the audience matches and it shows the ad to more similar people; quick scrolling or hiding reduces that | Compare two creatives on identical targeting and budget (section 2.7) and look at who each reaches in the age, gender and placement breakdowns | Consistent with Meta's list of inputs (the ad's content is one) and ad quality (hiding the ad is feedback); the "more strongly than targeting" comparison is not on a Meta page |
| AI assistant | Meta measures how similar the images and thumbnails in an ad set are under the name "Creative diversity"; it is rated High, Medium or Low; the video version is "estimated" and the value is "in development"; if Low, add more varied images and videos | Tick the column if it appears in your picker; add distinct creative to a Low ad set and see whether the rating moves | The column's existence and its "estimated, in development" tooltip were seen in Ads Manager on 30 November 2026 `(UI)`; the scale and the advice are not on a Meta page |
| AI assistant | Meta recommends 3 to 6 ads per ad set; the maximum is 50; fewer than 3 gives less chance to find what resonates; far more than 6 slows learning; start with 3 to 6 versions that vary image or video, text or headline | A/B test 3 versus 6 versus 12 ads at equal budget | The maximum matches Meta's limit; no Meta page read states a recommended count |
| AI assistant | The creative testing feature: 2 to 7 variants inside an existing campaign; test budget is a daily amount or a percentage of lifetime budget split evenly; no more than 20% of campaign or ad set budget; requires the Highest volume bid strategy; all objectives; cannot be changed once started; duration and comparison metric are set at confirmation; an email names high performers; no confidence level is included; ads revert to standard delivery at the end; top performers keep running with learnings kept and no learning reset | Create a test in a small campaign and read each field on the setup screen | Practitioners report 2 to 5 variants and a different handling of the original ad (section 3.7); the developer guide gives 2 to 7 cells for creative split tests; no Meta Help page was read; the 20% figure is attributed to Meta by one practitioner but confirmed by no Meta page |
| AI assistant | An A/B winner is found by simulating outcomes from observed activity tens of thousands of times, and confidence is the share of simulations in which the winner wins; a winning test can still show a higher cost if it was too short or had too few results; the winner has the lower cost per result for the event chosen at setup; Ads Manager sends a notification and an email | Read the results panel's "learn more" text of a finished test | Meta's page says confidence describes how consistent the outcome would be if repeated, and a trophy marks the lowest cost per result; the simulation description is consistent with that but not confirmed |
| AI assistant | Enhancements: names of which use generative AI, music rules (non-AI music on Facebook Feed and Reels, Instagram Feed, Stories and Reels for single image and carousel; AI-generated music on Facebook Reels single image only), non-generative ones (brightness and contrast, carousel description, profile end card, highlight comments, flexible media, reveal details over time, product tags, personalised browsing); text improvements on by default; product tags and reveal details may be on by default | Open an ad's enhancements section in Ads Manager and read the switches and their defaults | Meta's list of 30 names confirms most names; no Meta page lists defaults except the API's `adapt_to_placement` |
| AI assistant | To turn enhancements off: per enhancement in Ads Manager, under Ad creative > Enhancements, in the Advanced preview, or by editing in Advantage+ creative; check the ad preview for the active enhancements | Follow the path in a test ad and confirm the switch state persists after duplication | Meta says any can be switched off; the path is not on a Meta page read |
| AI assistant | A flexible ad combines many assets into the format expected to perform best per person and placement; flexible media is one asset on more placements; per-asset results are under Breakdown > Creative > Media; text variations are under Breakdown > Dynamic creative element; removed media appear under Breakdown > Ad delivery | Open the breakdown menu in your account | The per-asset path is also described by practitioners (section 3.5); the distinction between the two features is consistent with Meta's description of flexible media |
| AI assistant | Product tags are an Advantage+ catalogue enhancement that appears only on Instagram Feed; Add product tags may be on by default for Traffic or Sales with an eligible catalogue | Create a Traffic ad with an eligible catalogue and check the default | Meta's page says the advertiser must turn Add product tags on and describes it as an Instagram ad feature; no feed-only limit is stated |
| AI assistant | Copy advice: be specific about the offer; match the goal (a reason to message for message goals, a question or offer for engagement); use the words customers use | A/B test two copy approaches | Not on a Meta page read |
| AI assistant | Creative limited and Creative fatigue thresholds, eligibility and recommendations as in section 2.8; partnership ad eligibility, permissions and procedures as in section 2.6 | None needed | Match Meta's pages; not confirmation |
| AI assistant | Meta's updates to its commercial, catalogue, self-serve ad and generative AI terms are paused and will not take effect on 20 November 2026 | Read the current terms page and note its effective date | Not verified against a platform page; the platform page says only that the Terms apply to existing and future features |

Sources: F556–F585, F212–F216, F309–F320, F273–F279; F492 (creator citing the same 2 to 7 variants and 20% budget); F648–F650, F658–F663

## 5. What is not known

**What Meta does not publish, found nowhere in the pages read for this knowledge base:**
- How the content of an ad decides who sees it: which features are read, how "similar" two ads are judged, and whether similar ads are treated as one. Whether Meta's similarity or "Creative diversity" measure is a published metric, what its levels and thresholds are, and what it measures (the first three seconds, thumbnails, or the share of the frame changed) are unknown; the column was seen once, marked in development `(UI)`. A help article that Meta's AI assistant cited for it was not read.
- An exact recommended number of ads per ad set or per campaign (a Meta page recommends fewer ads per ad set with diverse creative, section 2.2), whether a new creative belongs in an existing or a new ad set, and how different ads must be to count as diverse. The only hard limit found is 50 ads per ad set; one ad can hold up to ten assets.
- Any frequency level, impression count or time at which an ad wears out. The baseline behind "past ads" in the Creative limited and Creative fatigue statuses is not defined (how far back, this ad or other ads). Why Advantage+ catalogue ads, dynamic creative and Advantage+ app campaigns are exempt, and how fatigue would be measured for them, are not stated.
- A Meta definition of hook rate or hold rate, or any Meta benchmark for them, for click-through rate by format, or for performance by format (static, video, carousel, Reels). Meta's average play time metric is marked "in development".
- Meta's own evidence for the figures practitioners attribute to it (a 20% test-budget share, 45% lost after four exposures, 89% of the time, 16 ads per ad set, hybrid 60 to 70% Advantage+).
- How delivery uses the personas in creative audience pairing (2026-10-19).
- What happens to a running partnership ad when the creator revokes permission; which objectives and placements partnership ads support (the setup article links to a page that was not read); how audience sharing with the creator works in detail.
- Whether the Meta Ad Library shows the "AI info" label; one practitioner's observation says it does not.
- User-generated content as a creative type, production volume and cost benchmarks: no Meta page read covers them.
- What the "Prompts and responses" feature produces, and how its responses are shown: the pages read set out who can use it but not its output (section 2.4).
- How the `creative_fatigue_level` values LOW, MEDIUM and HIGH relate to the Ads Manager labels "Creative limited" and "Creative fatigue" (section 2.8).
- Which Ads Manager screens the October 2026 rollout of ad creative changes has reached in a given account, and which options move to Ad experiences (section 8).
- The threshold values at which manual controls switch a campaign to Advantage+ off (section 3.4).
- Whether the paused update to Meta's terms, reported only by Meta's AI assistant (section 4.2), is real: no platform page confirms it.
- A method for Meta's three conversion-lift figures for creative features (section 2.4).

**Pages not read, so their content is unknown:** Meta's Help page for the creative testing feature (so its variant count, budget rule, duration, winner logic, requirement for a particular bid strategy and whether the original ad takes part are all unestablished, and whether it can be used with an Advantage+ campaign budget); the Help page for setting up Advantage+ creative and its controls (which enhancements are on by default); the Facebook Stories design page (it returned an error), so there is no documented Facebook Stories specification or safe zone.

**Unresolved conflicts between Meta's own pages or between sources** (each with its sides in the section named):
- A/B test duration: at least 7 days (1 to 30 allowed) versus at least two weeks up to 30 days; neither dated (section 2.7). Whether Meta's "at least 100 events" is per version or in total (section 2.7).
- Number of cells in a test: 2 to 5 versus 2 to 7 (sections 2.7, 3.7, 4.2).
- Whether the creative testing feature includes the original ad, its default and maximum length, its budget share and its bid-strategy requirement (sections 3.7 and 4.2).
- Whether an opt-out from AI creative testing persists: Meta's relayed statement says it does; agencies report features re-enabling on duplicated ads (section 3.4).
- Whether per-asset reporting exists for flexible ads: reports of April 2025 say no, later ones say yes with exclusions (section 2.5).
- Dynamic creative: whether Sales and App promotion objectives are supported (Ads Manager versus the API page), whether WhatsApp Status is excluded, and the 250-live-ads-per-Page claim (Meta's Ad limits per Page page gives it for Pages spending under USD 100K a month) (section 2.5, 3.5).
- Specifications: the Facebook Feed carousel ratio and text figures, the Instagram Feed video ratio, Reels and Stories resolutions and minimums, and the 4:5 image minimums differ between the Help Centre and the Ads Guide (section 2.3); Threads promotion of existing posts is described both ways on one page.
- Enhancement counts: 30 on Meta's list versus 47 in one practitioner's account; enumeration names in a developer snippet (`inline_comment`, `image_templates`) not confirmed.
- Meta's results claims about Advantage+ creative (22% higher ROAS) against an unidentified incrementality test (17% of attributed conversions): unresolved (section 3.4).
- Voiceover translation: English to Spanish only (Meta's developer page) versus a creator's claim of three languages with lip-sync; the translation feature is also described elsewhere as still in testing `[P]`.
- The date and scope of Andromeda's rollout as stated by practitioners (2024 versus late 2024 expanding in mid-2025); Meta's own dates are in 01.
- Whether Messenger Stories still accept background colours: the developer page states the top and bottom background colours can be set as hex codes for all Stories placements on Instagram, Facebook and Messenger `[M]` ([source](https://developers.facebook.com/documentation/ads-commerce/instagram/ads-api/guides/customize-stories.md)), while section 2.3 records a Messenger Stories removal.
- Whether the flexible format is offered in Ads Manager for Traffic and Engagement in every account, given that the API supports only Sales and App promotion (section 2.5).

**Waiting for verification.** The scheduled removal on 2026-12-01 of the two older partnership-ad content endpoints (confirm it took effect); the merger of the Creator Marketplace and Partnership Ads Hub reported by trade press; the reporting expansion reported on 2026-10-27; the "Creative diversity" column's documentation; whether Meta has updated the 2024-era figures about its generative tools (1 million advertisers, 15 million ads, +7% conversions).

## 6. Check yourself

**1. Two ads for the same product have the same bid, the same audience and the same budget, yet one costs half as much per purchase. Name the mechanism in Meta's own terms and show it with numbers.**
Answer: the ad's content is one input to the estimated action rate (and the ad itself and the post-click experience feed ad quality), so a creative the system predicts the person is more likely to act on has a higher advertiser value without a higher bid. With a bid of USD 12, a 1.0% predicted rate gives 12 × 0.010 = 0.12 and a 2.0% rate gives 12 × 0.020 = 0.24, twice the advertiser value. The numbers are illustrative; Meta publishes no weights or units (section 2.1).

**2. An ad set has USD 200 a day and a cost per result of USD 25. A colleague wants to launch 40 ads in it. Evaluate the plan.**
Answer: the ad set buys about 8 results a day, or 56 a week, barely above the learning threshold of about 50 results in 7 days. Even with an even split (which Meta says does not happen) 40 ads would get 56 ÷ 40 = 1.4 results each, too few to compare. Meta's stated reason is that too many active ads means each delivers less often, fewer ads exit learning and more budget is spent before optimisation; its guidance is to reduce ads per ad set while keeping creative diverse. The hard limit is 50, but nothing says to use it (section 2.2).

**3. Two Meta pages disagree on the Stories image size (1,080 × 1,920 versus 1,440 × 2,560). Which do you build, what do you check, and where must the message sit in a 1,080 × 1,920 file?**
Answer: both are 9:16; newer Ads Guide pages recommend 1,440 × 2,560 px, and the Help Centre gives 1,080 × 1,920 px as recommended with a minimum of 600 × 1,067 px, so build at 1,440 × 2,560 where possible and confirm on the upload screen. In a 1,080 × 1,920 file, keep about 14% at the top (269 px), 35% at the bottom (672 px) and 6% at each side (65 px) free, so the message sits in a band about 950 px wide and 979 px tall (section 2.3).

**4. An ad's past cost per result was USD 18 and it is now USD 33. What status does Meta show, and what should you not do?**
Answer: 33 ÷ 18 = 1.83, above the past cost but under twice, so "Creative limited"; "Creative fatigue" would need USD 36 or more. Meta advises not pausing a fatigued ad: create another ad with a materially different image or video, consider widening the audience, or try Advantage+ creative where eligible. The label compares cost with history, so another cause of rising cost can trigger it (section 2.8).

**5. A teammate says dynamic creative with 10 images, 5 texts and 5 headlines is a good way to find the best image. What is wrong?**
Answer: Meta says dynamic creative reports aggregate performance across variations and is not a substitute for split testing. The combinations number 10 × 5 × 5 = 250, so even 56 weekly results is about 0.22 per combination; the system picks, but you cannot learn which asset won. For a readable result use an A/B test of one variable (sections 2.5 and 2.7).

**6. A test of two videos ran for 3 days; the chart marks version B with a trophy. Should you shift the budget?**
Answer: not yet. Meta says tests under 7 days may be inconclusive, the chart can change while the test is running, and early results appear only after at least 100 events (and it advises waiting for the end). The trophy marks the lowest cost per result so far, and Meta's A/B winner threshold is 65% confidence, below the 90% used for lift tests (section 2.7).

**7. A video has 100,000 impressions, 30,000 3-second plays and 12,000 plays that reached the halfway point. State hook rate and hold rate, say whose metrics they are, and say what falling hook with steady hold would suggest.**
Answer: hook rate = 30,000 ÷ 100,000 = 30%; hold rate = 12,000 ÷ 30,000 = 40%, using one vendor's formulas. They are practitioner ratios, not Meta metrics; Meta defines the 3-second play and ThruPlay. A falling hook with a steady hold suggests the opening has worn out while those who stay still value the middle (a vendor's reading, section 3.9).

**8. Which feature lets you decide which version of an asset shows on which placement, and which lets Meta show one asset on more placements than you made it for?**
Answer: placement asset customisation (the advertiser supplies edits and rules) and flexible media (an automated feature). A flexible ad is a third thing: one ad holding many assets that Meta combines (section 2.5).

**9. You want a creator's post boosted once next month and a long-term arrangement with another creator. Which permission types fit, and what goes wrong if the creator's Instagram and Facebook accounts are not linked?**
Answer: content-level permission for the single promotion and account-level permission for the ongoing partnership. Account-level requests need linked Instagram and Facebook accounts; without a hard link between the accounts the ad is not delivered on that platform (section 2.6).

**10. A creator says Meta treats ads with the same first three seconds as one ad. How do you classify the claim and how would you test it?**
Answer: it is a hypothesis in the creator-claim tier, not a Meta statement (no Meta page documents any similarity mechanism). Test with matched ad sets, one with one video and four hooks and one with four different videos, and compare the share of spend per ad and cost per result (section 4.1).

**11. You rename an ad in Ads Manager and your analytics still shows the old name in `utm_content={{ad.name}}`. Why can this happen?**
Answer: The name-based macros read the value from a stored snapshot, not from the name as it is today in your account. Using IDs avoids this. `[M]`

**12. You test five headlines inside one ad with text generation. Can you tell which headline won?**
Answer: No. Reporting is based on the single ad, so performance is not shown for individual text variations. Use separate ads in an A/B test instead. `[M]` `[I]`

**13. Which conditions must hold before "Prompts and responses" can be used?**
Answer: The account must have it, the objective must be Sales, the conversion location must be a supported website one, the ad may run only on Facebook Feed, Reels and Stories, a carousel needs at least two cards, and the toggle must be on, which means agreeing to the Ad Creative Generative AI Terms. `[M]`

**14. An agency with 12 client ad accounts sets up the `creative_fatigue` webhook. How many calls does it need?**
Answer: One subscription call (using an app access token) and 12 `subscribed_apps` calls, one per ad account, each with that account's admin token. The callback endpoint must return `hub.challenge`. `[M]` `[I]`

**15. For which objectives is the flexible ad format available?**
Answer: The Marketing API supports only Sales and App promotion. Meta's Help Centre page says it is available for Traffic, Engagement, Sales and App promotion, so check your account if you build in Ads Manager. `[M]`

**16. Can you add together or rank Meta's three conversion-lift figures for Advantage+ creative features?**
Answer: No. Each figure has a different baseline, feature and placement, and the method is not given. `[M]` `[I]`

## 7. Connects to

- [01-system-model](01-system-model.md): carries over the total-value logic (the ad's content feeds the estimated action rate and ad quality), the retrieval step that comes before the auction, the learning threshold and the ad-volume guidance this module applies. Sections 2.1, 2.2 and 2.8 rely on it.
- [03-campaign-structure](03-campaign-structure.md): carries over consolidation (fewer ad sets, enough conversions each), placements and Advantage+ placements, campaign budget versus ad set budget (which shapes how test spend is allocated), and the Advantage+ campaign definition.
- [05-audiences](05-audiences.md): creative audience pairing and Advantage+ audience; suggestions versus controls, which decide how much the creative has to do to find people.
- [07-catalog-commerce](07-catalog-commerce.md): catalogue ads and their image cropping, product tags, product showcase, Dynamic Media and format automation; the creative rules here apply, with catalogue-specific rules there.
- [08-leads-messaging](08-leads-messaging.md): click-to-message and lead-form creative, and the Messenger Stories removal.
- [10-measurement](10-measurement.md): attribution, Conversion Lift and the 90% confidence rule that sits above the A/B test's 65%; how to judge claims such as Advantage+ creative ROAS, and the March 2026 attribution change that the benchmark rows in 2.11 refer to.
- [11-diagnostics](11-diagnostics.md): fatigue versus saturation, how long to wait before judging a creative, and the order of checks when cost per result rises; Creative limited and Creative fatigue as inputs.
- [12-playbooks](12-playbooks.md): testing cadence, creative refresh and peak-season creative routines; this module supplies the mechanisms and the evidence tiers.
- [13-policy-privacy](13-policy-privacy.md): the Ad Creative Generative AI Terms, the status of Meta's updated ad terms, AI features and advertiser responsibility, special ad categories, and partnership ad eligibility in the EU.
- [14-glossary](14-glossary.md): every term bolded in section 1.

## 8. Changelog

What changed in this module after its first check, newest first. A statement the module no longer makes is listed with what replaced it, the date of the page reading that replaced it and its source (F numbers are resolved in `research/source-maps/06-creative.json`).

### 2026-12-05: later platform pages

**Statements replaced**

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| 1 (key terms) and 2.5 | Meta's own page for the flexible ad format was not read; the detail came from practitioners | The Marketing API page supports only Sales and App promotion; the Help Centre page "Available ad placements and ad formats by ad objectives" also lists Traffic and Engagement | F664–F666, F702–F705 |
| 3.5 and 5 (pages not read) | Meta's Help page for the flexible ad format was not read, so its behaviour came from one practitioner | Meta's pages on the format are summarised in 2.5; the rest of the behaviour described in 3.5 is still practitioner-sourced, and the page is off the list of pages not read | F664–F666, F702–F705 |
| 2.8 | That exposure counts all recent exposures, including other campaigns from the same Page, was a practitioner's reading of Meta's definitions `[P]` | A Meta Help page states it `[M]`; still no frequency or time level, and how far back past ads go is not stated | Meta Help page linked in 2.8 |
| 2.2 and 5 | Meta gives no recommended number of ads per ad set (only the limit of 50) | A Meta Help page recommends fewer ads per ad set with diverse creative; still no exact number | Meta Help page linked in 2.2 |

**Added**

The rows below are changes on the platform; the body also gained detail from later pages (sections listed in the header line).

| Date | What changed | Where it matters (section) | Tag |
|---|---|---|---|
| Not dated on the page (as of December 2026) | The url_tags macro for the ad's name, `{{ad.name}}`, is filled in with the ad's name at the moment the ad link is shown to a viewer. Five sibling macros exist (section 2.3 below) | 2.3 Formats and specifications | [M] |
| Not dated on the page (as of December 2026) | When a Page was already chosen at ad set level, the ad opens with that same Page pre-selected | 2.3 Formats and specifications (creating the ad) | [M] |
| From October 2026 | The ad creative screens in Ads Manager are being changed in a gradual rollout, and some options move into a section called Ad experiences. Your account may show the old or the new layout, so a click path in this knowledge base may not match your screen | 2.4 Advantage+ creative; 2.5 Flexible ads | [M] |

Sources: F586–F588

