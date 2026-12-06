# 23 — Creators and branded content

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (2 statements that said something was not known corrected from platform pages)

**Where this sits:** This module covers the case where the face of an ad is someone else's account. It builds on how creative is chosen and tested (06), and it feeds the measurement questions in 10 and 24.
**Read first:** [00 — Foundations](00-foundations.md), [05 — Audiences](05-audiences.md), [06 — Creative](06-creative.md), [13 — Policy, privacy and account health](13-policy-privacy.md)
**After this you can:**
- Tell a branded content post, a paid partnership label and a partnership ad apart.
- Choose the right permission route (post, account, ad code or same business) and say what happens if it is missing.
- Set up and boost a partnership ad, and know which settings the creator controls.
- Read a performance claim about creators and judge what it was compared with.
- Diagnose the common tag, permission and insight problems.

## 1. The idea in plain words

A bakery hires a well-known local food creator to post about its new sourdough. The creator posts a video on Instagram and tags the bakery. Because something of value changed hands, a line appears above the post saying it is a paid partnership. That line is a disclosure to viewers, and it is a rule, not a choice.

The post does well, and the bakery wants more people to see it. Now a question appears that ordinary ads never raise: whose name goes on the ad? The creator's followers trust the creator, not the bakery. So Meta lets the bakery run an ad that shows the creator's identity. Because that uses the creator's name, the creator has to say yes first. The yes can be small (this one post) or large (the bakery may run ads from my account whenever it likes). If the bakery publishes the ad before the yes arrives, the ad simply waits.

Money is a separate matter. The fee is agreed and paid between the bakery and the creator, outside Meta.

Then comes the part where beginners get lost. Plenty of numbers circulate about how well these ads perform: big percentages, lower costs, higher returns. Most come from Meta's own reports as repeated by trade press, from agencies, or from vendors selling creator content. Each was measured against a different comparison, in a different region and period, and some with little certainty. A number that says "45% lower cost" means little until you know lower than what, across how many advertisers, and whether it describes the middle result or every result.

This module walks the whole path in order. First what the words mean and which rules apply. Then the permission routes, building and boosting the ad, finding creators, and the programming interfaces behind all of it. Then how to see results, how to read the studies with a cool head, and a table that takes you from a symptom to its likely cause.

### Key terms used in this module

- [**creator**](14-glossary.md#creator): the person or publisher who makes and posts the content. Meta's pages describe the posting account as a Facebook Page, group or profile, or an Instagram account with access to the branded content tool. [M]
- [**brand**](14-glossary.md#brand): the business whose product, service or name is featured and which wants to run ads from the content. [M]
- [**business partner**](14-glossary.md#business-partner): the account the creator tags in the post. Pages written for creators call the brand the business partner, and pages written for advertisers call the creator the partner, so check whose page you are reading. [M]
- [**branded content**](14-glossary.md#branded-content): content a creator or publisher posts when value is exchanged with a business partner; the business-partner tag is required, and the post must be made with the branded content tool. [M]
- [**paid partnership label**](14-glossary.md#paid-partnership-label): the disclosure line above the post, worded "Paid partnership with" and the partner's name; a boosted post also shows an Ad label. [M]
- [**partnership ad**](14-glossary.md#partnership-ad): an ad the advertiser creates from a partner's content, or from the partner's handle, so the ad can show the creator's identity as primary, secondary or both. [M]
- [**post-level permission**](14-glossary.md#post-level-permission): the creator says yes to one post; it applies only to organic branded content posts. [M]
- [**account-level permission**](14-glossary.md#account-level-permission): the creator approves the brand once, and the brand can then run partnership ads from that handle with no per-post permission, even before the creator posts. [M]
- [**Partnership Ads Hub**](14-glossary.md#partnership-ads-hub): a Meta tool where, per a page dated 27 July 2026, you request permission to run a creator's organic post as a partnership ad. Whether it is the same screen as Creator Marketing Hub is not stated. [M]
- [**ad code**](14-glossary.md#ad-code): a code the creator shares; with it an advertiser can create an ad from any post, Story or Reel of that creator, and Meta makes an unpublished copy of the source post. [M]
- [**creator marketplace**](14-glossary.md#creator-marketplace): a directory where brands find creators; brands join in Meta Business Suite and creators from their professional dashboard in the Instagram app. [M]
- [**Content Discovery**](14-glossary.md#content-discovery): the API (a way for software to talk to Meta) that lists partnership content a brand can use; it replaces the older Facebook-only and Instagram-only endpoints. [M]
- [**whitelisting**](14-glossary.md#whitelisting): the older industry word for getting a creator's permission to run ads from their handle. Current Meta pages say "permission" and "allowlist"; the older word is explanation only. [I]
- [**conversion lift study**](14-glossary.md#conversion-lift-study): a test that compares a group shown the ads with a comparable held-out group, to measure purchases the ads caused. Module 10 explains how to run one. [I]
- [**median**](14-glossary.md#median): the middle result when all results are lined up, so half the studies did worse. [I]
- [**cost per incremental purchase**](14-glossary.md#cost-per-incremental-purchase): spend divided by purchases the ads caused, as measured by a lift study. [P]
- [**incremental ROAS**](14-glossary.md#incremental-roas): revenue the ads caused divided by spend. [P]
- [**confidence level**](14-glossary.md#confidence-level): how unlikely it is that a result came from chance; 95% is the usual bar. [P]

## 2. Mechanics

### 2.1 Branded content and partnership ads defined

Three separate things are easy to mix up in this module: a **post** that a creator publishes about a business, a **label** that discloses the relationship, and an **ad** that runs from that post or that creator's name. The terms below keep them apart.

#### Who is involved

A [**creator**](14-glossary.md#creator) is the person or publisher who makes and posts content on Facebook, Instagram or Threads. Meta's pages call the posting account a Facebook Page, group or profile, or an Instagram account that has access to the branded content tool [M]. A [**brand**](14-glossary.md#brand) is the business whose product, service or name is featured and which wants to run ads from that content. A [**business partner**](14-glossary.md#business-partner) is the account that the creator tags in the post [M]. The words flip depending on whose help page you read: pages written for creators call the brand the "business partner", while pages written for advertisers call the creator the "partner" [M]. In this module "creator" and "brand" are used for the two sides, and "partner" for whichever side is not the one being discussed.

Creators whose content is used in partnership ads are paid off the platform, which means the fee is agreed and paid between the brand and the creator, not through Meta [M].

Sources: F26, F36, F41, F46, F52

#### Branded content and the paid partnership label

[**Branded content**](14-glossary.md#branded-content) is content that a creator or publisher posts when value is exchanged between them and a business partner; the business-partner tag is required in that case [M]. Meta does not say in the pages used here what counts as "value" (money, free product or something else). Branded content may only be posted with the branded content tool, and the creator must tag the featured product, brand or partner with that party's prior permission [M]. Policies apply to anyone on a professional or personal account [M]. The branded content tag can be used on photos, videos, links, text, live broadcasts, carousels (several images or videos in one post) and Stories posts [M].

The [**paid partnership label**](14-glossary.md#paid-partnership-label) is the disclosure line that appears above the post once a partner is added. Its wording is "Paid partnership with" followed by the name of the business or brand partner [M]. The creator or partner tags the advertiser in this label when creating the branded content [M].

| Situation | What the viewer sees | What must be done |
|---|---|---|
| Organic (unpaid) branded content post | "Paid partnership with" and the partner's name [M] | Tag the business partner [M] |
| The same post once boosted (paid to reach more people), or an unpublished partnership post used only as an ad | The paid partnership label and also an Ad label [M] | Partner has permission to boost (see 2.4 and 2.6) [M] |
| Content with an affiliate link (a link that pays the creator per sale) | The paid partnership label should be used [M] | A business partner does not need to be tagged [M] |

Sources: F24, F25, F36, F37, F38, F39, F40, F45, F52, F61, F114, F198

#### Partnership ads

A [**partnership ad**](14-glossary.md#partnership-ad) is an ad that an advertiser creates from a partner's content, or from the partner's handle (their account name), so that the ad can show the creator's identity [M]. Advertisers can create ads or marketing messages from a partner's existing Instagram or Facebook posts, Stories or Reels that tag them, and can edit the content for the ad without changing the partner's original post [M]. If the creator has granted the right permission, the advertiser can also build the ad from the creator's handle with no existing post (see 2.4 and 2.5) [M].

In the ad, either the advertiser or the creator can be the **primary identity** (the account name shown most prominently), and the other is the **secondary identity** [M]. The advertiser needs permission from the partner before running a partnership ad that uses the partner's handle [M].

How a partnership ad differs from an ordinary ad:

| Point | Ordinary ad | Partnership ad |
|---|---|---|
| Whose handle can show | The advertiser's | The creator's, the advertiser's, or both [M] |
| Source of the content | Made by or for the advertiser | A partner's existing post, Story or Reel, or the partner's handle [M] |
| Permission needed | None beyond ad account access | Permission from the creator, unless one business owns both accounts (see 2.4) [M] |
| Audience | The advertiser's targeting | The advertiser can also include or exclude the partner's custom audience (a saved group of people) after the partner accepts [M] |
| Comments | Controlled by the advertiser | The advertiser can hide comments on the ad and on the partner's original post, and the partner can unhide them [M] |
| Insights | The advertiser's own | The advertiser can see all insights on partnered content [M] |

To create partnership ads from a creator's existing posts, the brand must be tagged in the post. On Instagram the tag can be the paid partnership label, an @mention, a people tag, a product tag or an Instagram Collab (a post shared by two accounts). On Facebook only the paid partnership label counts [M]. If the partner has linked Instagram and Facebook accounts, notifications go to both apps [M].

Sources: F1, F2, F3, F43, F44, F46, F47, F48, F49, F50, F51, F53, F148, F199, F204, F236, F237, F260, F262, F323

#### Terms used in this module

| Term | In plain words | Precise meaning |
|---|---|---|
| [**Post-level permission**](14-glossary.md#post-level-permission) | The creator says yes to one post | The creator grants a brand permission to use an individual post as a partnership ad; it applies only to organic branded content posts [M] |
| [**Account-level permission**](14-glossary.md#account-level-permission) | The creator says yes to the whole account | The creator approves the brand once; the brand can then run partnership ads from that handle without a separate permission for each piece of content [M] |
| [**Partnership Ads Hub**](14-glossary.md#partnership-ads-hub) | A Meta tool where brands find creator posts and request permission | Meta's page dated 27 July 2026 says a creator's organic post can be run as a partnership ad after you request permission in Partnership Ads Hub [M]. Whether it is the same screen as Creator Marketing Hub (below) is not stated |
| [**Ad code**](14-glossary.md#ad-code) | A code the creator hands over to unlock one post | A code the creator shares; with it an advertiser can create an ad from any Instagram or Facebook post, Story or Reel of that creator, and Meta makes an unpublished copy of the source post for eligible ad accounts [M] |
| [**Creator marketplace**](14-glossary.md#creator-marketplace) | A directory where brands find creators | Meta's tool where brands join in Meta Business Suite and creators join from their professional dashboard in the Instagram app (see 2.7) [M] |
| [**Content Discovery**](14-glossary.md#content-discovery) | A programmatic way to list partnership content | The Content Discovery API (application programming interface, a way for software to talk to Meta), which replaces the older Facebook-only and Instagram-only partnership content endpoints (see 2.7 and 2.8) [M] |
| [**Whitelisting**](14-glossary.md#whitelisting) | The older industry word for getting a creator's permission to run ads from their handle | Current Meta pages use "permission" and "allowlist" instead [M]; the older word is [I] explanation only, because no page used here defines it |

Sources: F7, F18, F170, F179, F190, F192, F193, F212, F226, F227, F229, F235, F273, F284, F285

#### Scale as reported by Meta

Meta reported partnership ads at a revenue run-rate (current pace of revenue, annualised) of $10 billion in the first quarter of 2026, more than double a year earlier, and later said on its third-quarter 2026 earnings call that partnership ads grew over 97% year over year and passed a $15 billion annual run-rate. Both figures are quoted by trade press [P] (see the evidence section below).

Sources: F88, F101

### 2.2 Branded content policies

This section covers the rules that apply specifically to branded content. General advertising policy is in module 13; the rules here sit on top of it. Depending on the type of content, other policies besides the branded content policies may also apply [M].

#### Who may post and how

1. Branded content may only be posted using the branded content tool, and only where that tool is available, such as Instagram posts [M].
2. Only Facebook Pages, groups and profiles, and Instagram accounts with branded content tool access, may post branded content [M]. If the tool is not available for a Page, the Page must apply for access [M].
3. Before posting, the creator must comply with the Branded Content Policies and meet eligibility requirements [M].
4. The creator must tag the business partner (on Threads, Facebook or Instagram) whenever value is exchanged between the creator or publisher and the partner [M].

#### Always required: the tag and the label

The tag requirement means anyone on a professional or personal account who posts branded content must tag the business partner [M]. Content that features an affiliate link should carry the "Paid partnership with" label, but no business partner has to be tagged for affiliate-link content [M].

#### What is not allowed

| Category | Rule in branded content |
|---|---|
| Firearms | No promotion of firearms, firearm parts, ammunition, paintball guns or BB guns [M] |
| Adult products | No promotion of the sale or use of adult products or services [M] |
| Tobacco | No tobacco, vaporisers, e-cigarettes or products that simulate smoking [M] |
| Drugs | No drugs or drug-related products, including illegal or recreational drugs [M] |
| Unsafe supplements | Not allowed; Meta's examples are anabolic steroids, chitosan, comfrey, dehydroepiandrosterone, ephedra and human growth hormones [M] |
| Risky financial products | No initial coin offerings (selling new crypto tokens to raise money), binary options or contract for difference trading [M] |
| Social issues, elections, politics | Content that would violate the prohibited ads policy on these topics is not allowed [M] |
| Exploiting crises | Controversial political or social issues, or crises, may not be exploited for commercial purposes [M] |
| Ads inside the content | No pre-, mid- or post-roll ads (ads that play before, during or after a video or audio), no banner ads in videos or images, and no title cards in the first 3 seconds of a video [M] |

#### What needs written permission from Meta first

Some categories require the business partner who sponsors the content to be authorised to promote its services [M]. For these partners, written pre-authorisation from Meta is needed before posting branded content: dating, real-money gambling, pharmacy, prescription drugs, cryptocurrency, drug and alcohol treatment, and government, elections or politics [M]. Restricted-product branded content also needs appropriate written pre-authorisation [M]. For restricted products, read the Branded Content Policies and set audience restrictions [M]. Some sensitive content may be promoted only with restrictions, such as limits on who can see it by age or location [M].

Common mistakes: assuming a tag alone makes content compliant (the content itself must also pass these rules), and assuming the product is allowed because the creator's account has the tool (access to the tool does not replace partner authorisation for the restricted categories) [I].

Sources: F22, F24, F25, F26, F27, F28, F29, F30, F31, F32, F33, F34, F35, F36, F37, F38, F39, F42, F109, F110, F111, F112, F113, F114, F115, F116, F117, F317

### 2.3 Formats and where partnership ads can run

#### Content types that can carry branded content

The branded content tag can be used on photos, videos, links, text, live broadcasts, carousels and Stories posts [M]. A brand can build partnership ads from a partner's existing posts, Stories or Reels that tag it [M]. Partnership ads and boosting organic branded posts are not currently available on Threads [M] (see "Threads" below).

#### Reels

**Reels** are Meta's short vertical videos on Facebook and Instagram. A Reels ad is an ad that appears inside the full-screen Reels viewer. The facts that matter for partnership ads that use Reels:

| Point | What Meta's Reels ads page says |
|---|---|
| Where the viewer opens | A user must first open the immersive Reels viewer before a Reels ad can be served. Entry points are the dedicated Reels tab, Reels in Explore, and the Reels in-feed unit [M] |
| Sound | Reels ads play with sound on unless the user has turned the sound setting off [M] |
| Where they do not show | Reels ads are not shown on audio pages [M] |
| Delivery | Not guaranteed; depending on whether criteria are met, an ad may not be delivered [M] |
| Placement choice | Advantage+ placements (Meta chooses where the ad shows) are recommended and include both Facebook Reels and Instagram Reels [M]. With manual placements, tick Facebook Reels and Instagram Reels under Stories and Reels, and Meta recommends selecting six or more placements [M] |
| Creative | Key messages inside the safe zone (the area not covered by the Reels interface), quality audio and vertical video see better results [M]. Campaigns with 9:16 (tall) video ads with audio get 2X higher delivery to the Reels placement [M]. Meta Design Check can review Reels before you set them up as ads, and the Safe Zones feature in Adobe Express shows whether key elements are overlapped [M] |
| Music | Selected music is trimmed to fit across eligible placements [M]. Reels that use copyrighted music are not eligible to be boosted as ads [M] |
| Survey | Meta reports that 79% of surveyed people say they bought a product or service after watching Reels; the page as quoted does not give the sample or the date, so treat it as a marketing statement, not a measured effect [M] |

Common mistake: commissioning a creator Reel with licensed commercial music and then finding it cannot be boosted. Check the music before the content is made [I].

Sources: F123, F132, F133, F134, F135, F136, F137, F138, F139, F140, F141, F142, F143, F144, F145, F146

#### How the two identities are shown

When a partnership ad is created through the Marketing API, an `ad_format` setting for branded content controls the header (the line with the account name above the ad) [M]. This is shown here as reference.

| `ad_format` value | Header shows |
|---|---|
| 1 | Both identities (this is the default if nothing is passed) [M] |
| 2 | The first identity only [M] |
| 3 | The system chooses between 2 and 1; this "dynamic header optimization" currently works only on Instagram [M] |

Sources: F124, F125, F126

#### Threads

**Threads** is Meta's text-based social app. Rules as of December 2026:

- Partnership ads and boosting organic branded posts are not currently available on Threads [M]. Boosting existing posts as partnership ads or branded content is not supported there [M].
- Existing organic Threads posts cannot be promoted as ads [M].
- Facebook posts can be promoted as Threads ads in image, video or image carousel format [M]. In the API such a Threads ad creative uses `object_story_id` plus the identity fields [M].
- Likes and comments on a Threads ad do not appear on the original Facebook or Instagram post [M].
- A creator must still tag the business partner when posting branded content on Threads [M].

The apparent conflict resolves like this: a Facebook post can be reused as an ordinary Threads ad, but the partnership-ad and boost-branded-content features themselves do not work on Threads [I].

Sources: F36, F127, F128, F129, F130, F246, F251

#### Account requirements for running on Facebook

Creating partnership ads needs the ID of the brand's Instagram professional account; the username is optional [M]. Account-level permission operations on Facebook are performed against the brand's Facebook Page ID [M]. Whether a Facebook Page is needed to run partnership ads at all is reported differently: Meta's Instagram API guide says ads from Instagram accounts without a Facebook Page run only in Instagram placements, while Meta's partnership ads API guides take the brand's Facebook Page ID as the ad identity, and a trade article citing a Meta paper reports advertisers need a Page for partnership ads. Both statements hold in their own conditions: without a Page the ad can run on Instagram only; with a Page it can also run on Facebook [M].

Sources: F4, F5, F160, F161, F180

### 2.4 Permission models: post, account and Page level

A partnership ad uses the creator's identity, so the creator must say yes. Meta offers several routes, differing in how much the creator approves at once.

#### The routes compared

| | Post-level permission | Account-level permission (Instagram) and Page level (Facebook) | Ad code | Same business |
|---|---|---|---|---|
| What the creator approves | One organic branded content post at a time [M] | The brand's use of the whole handle; no separate permission per piece of content [M] | One piece of content, through a code the creator shares [M] | Nothing; one business owns both accounts |
| Can the brand create an ad with no existing post? | No, the permission applies only to organic branded content posts [M] | Yes, from the partner's handle without existing content [M] | No, the code points to an existing post, Story or Reel [M] | Not stated |
| Who must act | The creator, who grants it to the tagged brand [M] | The creator accepts a request sent by the brand [M] | The creator shares the code [M] | One employee needs ads access to both accounts [M] |
| Withdrawn how | The creator or partner can withdraw at any time [M] | The creator or partner can withdraw at any time; the brand can remove a sent permission, which ends its own right to create ads with that creator [M] | Not stated | Not stated |

**Post-level permission.** The creator grants a brand permission before the brand can use an individual post as a partnership ad [M]. In the app this is the toggle "Allow brand partner to boost"; advertisers can boost a partner's existing content only when it is on [M]. When you have permission to tag the brand, the Allow post boosting setting is on by default, and the Page owner decides whether partners may boost [M]. Creators can choose which posts an advertiser may promote with their handle [M]. A brand can also restrict who may tag it in the paid partnership label [M].

**Account-level permission.** The brand sends a request once; if the creator accepts, the brand can run partnership ads without content-level permissions and can create ads from the handle even before the creator posts [M]. After that, no further permission requests are needed with that partner [M]. Accepting a request gives the advertiser account-level permissions on both linked Instagram and Facebook accounts [M]. This reduces the need for repeated approvals of each piece of content [M].

**Page level (Facebook).** On Facebook the same idea works with Page IDs: all account-level permission operations are performed against the brand's Facebook Page ID, and with them partnership ads run without a separate permission for each content piece [M]. In the API, this is where the request, accept, cancel and revoke actions live (see 2.8) [M].

**Same-business exception.** If two accounts are owned by the same business and one employee has ads access to both, partnership ads can run without partnership ad permissions [M].

#### What must be true for delivery

For the ad to deliver, one of two things must hold: the creator approved the brand through account-level permission, or the brand was approved by the creator through post-level permission [M]. If a partnership ad is published before permissions are in place, it stays in a pending delivery state until the creator approves the request [M]. If the "Allow business partners to promote" toggle is not on, the ad can still be published, but the creator receives a request to grant permission to post [M]. The creator's side therefore must be done first or the ad waits [I].

#### Steps: a brand requests account-level permission

1. In Meta Business Suite, open Creator Marketing in the left navigation [M].
2. Below the Creators tab, open Manage permissions [M].
3. Click Add partnership in the top right corner and send the request [M].
4. The partner accepts in Creator Marketing Hub, the Instagram app or the Facebook app [M]. To help, Get link creates a link that opens the request screen in the Instagram app, and Notify re-sends the notification [M].
5. Until the partner accepts, Manage permissions shows Request sent [M].
6. After acceptance the brand can create partnership ads from that handle (see 2.5) [M].

A request can name the creator by either their Instagram account ID or their Instagram username in the API [M]. A new request can be sent only when none exists or the existing one is not active; a sent request that the creator has not accepted yet can be cancelled [M].

#### Permission status codes (API reference)

| Value of `alp_permission_status` | Meaning |
|---|---|
| 1 | Pending Approval, awaiting the creator's acceptance [M] |
| 2 | Approved [M] |
| 3 | Rejected [M] |
| 4 | Revoked [M] |
| 6 | Canceled; the creator can no longer accept it [M] |

The pages list no value 5. Removing a received permission stops the partner Page from using your content for partnership ads [M]; removing a sent permission revokes your right to create partnership ads with that creator [M]. A creator revokes through a POST call setting `revoke` to true [M].

#### Who needs which software permission (reference)

For sending, viewing and revoking account-level permissions the app needs `instagram_branded_content_ads_brand`, `instagram_basic` and `business_management` [M]. Post-level work needs a Facebook User access token with `instagram_basic`, `instagram_branded_content_brand` (tag approval), `instagram_branded_content_creator` (partner promote) and Advanced Access [M]. Advanced Access is required for all permissions when retrieving media and creating ads for an Instagram professional account you do not own or administer [M]. Listing permissions can be filtered by `status`, `partner_page_ids` and `permission_direction`, and returns at most 1,000 per request [M], with `limit` and `offset` for paging [M]. Worked example: a brand with 2,500 permissions needs three requests at the maximum of 1,000 each (1,000 + 1,000 + 500) [I].

Common mistakes: publishing before the permission is accepted (the ad sits in pending delivery); assuming that tagging alone gives permission to boost (tagging and the boost toggle are separate); assuming one creator's approval covers an agency or another brand account (each brand-creator pair is its own permission) [I].

Sources: F7, F17, F18, F19, F43, F54, F55, F56, F57, F163, F164, F165, F166, F167, F169, F170, F171, F172, F179, F180, F181, F182, F183, F184, F185, F186, F187, F188, F189, F190, F197, F200, F201, F202, F203, F205, F206, F207, F208, F209, F210, F224, F230, F236, F237, F238, F243, F244, F254, F255, F259, F261, F162

### 2.5 Creating partnership ads step by step

There are four ways to start, depending on what the brand already has. The permission side is explained in 2.4; this section is the order of actions.

#### Route A: from the creator's handle (account-level permission, no existing post needed)

1. The brand sends an account-level permission request (steps in 2.4) [M].
2. The creator accepts in the Instagram app, the Facebook app or Creator Marketing Hub [M].
3. Once accepted, the brand can create partnership ads from the creator's handle without an existing post, and also other ads from that handle [M]. No further permission requests are needed with that partner [M].
4. The brand builds the ad in Meta Ads Manager (Meta's tool for creating and managing ads) or through the API [M].

#### Route B: from a tagged post (post-level permission)

1. The creator posts branded content and tags the brand in the paid partnership label (on Instagram an @mention, people tag, product tag or Collab also counts for boosting) [M].
2. The creator turns on the toggle that lets the brand partner boost (see 2.6) [M].
3. The brand creates the ad in Ads Manager. To use an existing post or Reel, choose Use existing post in the ad setup section [M].
4. Partnership ads can be created in Ads Manager if the creator has allowed you to boost their content [M].

#### Route C: from an ad code

1. The creator shares a partnership ad code for the post, Story or Reel [M]. Creators can also generate codes through the API, a change recorded on 30 March 2026 [M].
2. The brand enters the code when creating the ad; with it, an advertiser can create an ad from any Instagram or Facebook post, Story or Reel of that creator [M].
3. Meta makes an unpublished copy of the source post for eligible ad accounts [M].
4. When no account-level permission exists, the ad code is how the ad is created through the ads creation APIs [M].

#### Route D: same business

If one business owns both accounts and an employee has ads access to both, no partnership ad permission is needed [M].

#### What each side needs

| Side | Requirement |
|---|---|
| Brand, Instagram | The ID of the brand's Instagram professional account; username optional [M]. A Page access token with the ADVERTISE role on the Facebook Page linked to that Instagram account [M]. The permissions `ads_management`, `business_management`, `instagram_basic`, `instagram_branded_content_ads_brand`, `pages_read_engagement`, `pages_show_list` and `create_ads` [M] |
| Brand, Facebook | Account-level operations use the brand's Facebook Page ID [M]. A verified Facebook Page or Profile is required to create branded content posts [M] |
| Creator | Access to the branded content tool [M]; for Facebook content, `object_story_id` is the creator's delegate Page ID and post ID joined by an underscore [M] |
| Agency or any user not owning the creator's account | Advanced Access for retrieving media and creating ads for an Instagram professional account you do not own or administer [M] |

#### Common mistakes

- Creating the ad before the permission is accepted: it stays in pending delivery [M].
- Editing a branded post with a brand ID on web or mobile: this is not supported [M].
- Using an ad code from a creator who has not given one: not every creator provides a code, so check before commissioning content [P] (see the evidence section).

Sources: F4, F5, F6, F8, F52, F240, F55, F167, F168, F171, F172, F180, F201, F224, F225, F226, F228, F229, F231, F233, F234, F235, F236, F237, F238, F250, F314

### 2.6 Boosting existing posts and partner posts

**Boosting** here means paying to show an existing post to more people. For branded content, the brand or business partner can pay to boost branded content posts they sponsor so that the content reaches more people [M]. Partnership ads can be created by boosting existing media, using the existing media ID, or by using an ad code [M]. Advertisers can boost organic Instagram posts as partnership ads [M].

#### Who controls boosting

The Page owner decides whether business partners may boost its branded content posts [M]. Allowing post boosting lets a business partner boost each individual post that tags their Page [M]. In the Reels ads page's setup, the Allow business partners to promote toggle must be on [M]. In the Facebook Marketing API, setting `direct_share_status=1` lets a brand partner directly boost the Page post; otherwise it is 0 [M]. Allowing or prohibiting partner boosting is done by sending `sponsor_id` with a changed `direct_share_status` [M]. A creator can turn on Allow brand partner to boost through the API without using the Instagram app [M].

#### Boosting a partner's post: procedure

1. Confirm the brand is tagged in the post (see 2.1) [M].
2. Confirm the Allow brand partner to boost toggle is on [M].
3. In Ads Manager choose Use existing post [M].
4. If the partner wants a call-to-action button on the post, see the next heading for how it behaves.
5. Publish. If permission was missing the ad can still publish but waits for the creator's approval [M].

Facebook posts: copying a post for the ad creative with `object_id` and `source_facebook_post_id` is limited to eligible ad accounts and still needs partnership ad permissions and post eligibility [M]. Reels that use copyrighted music are not eligible to boost [M].

#### Call-to-action (CTA) buttons

A **call-to-action button** is the clickable button on an ad, such as a "Shop now" type button. The CTA on a boosted branded post links to a destination the business partner picks [M]. During tagging the creator chooses whether to let the partner add a custom CTA; letting a partner boost does not require allowing a custom CTA [M]. Points to know:

- Business partners can add a custom CTA when boosting ads that feature their branded content [M].
- The CTA stays part of the post after boosting ends [M].
- The partner can change the button at any time, without notice to the creator or approval [M].
- On a photo post the button can crop the photo, and the photo may also link to the same destination [M].
- To remove the CTA permission from a published post, delete the post and start again [M].

#### Comments

A brand can moderate comments on a partnership ad even when another Page created the post, without the creator acting, using the `is_hidden` setting in the API [M]. Advertisers can hide comments on ads they run with a creator and on the partner's original post, and the creator can unhide them [M]. The business partner can hide comments on ads you run together and on the original post [M]. In the Marketing API, comment moderation on partnership ads works only for comments on Page posts [M].

#### Threads

Boosting existing posts as partnership ads or branded content is not supported on Threads, though a Facebook post can be promoted as a Threads ad (see 2.3) [M].

Common mistakes: agreeing a creator CTA with the creator but not realising the partner can change it later; promoting an image that the CTA will crop [I].

Sources: F44, F58, F59, F60, F128, F173, F174, F196, F211, F245, F246, F247, F248, F249, F250, F252, F253, F254, F255, F256, F257, F258, F259, F260, F262, F263, F264, F265, F266, F267, F268, F10, F123, F242

### 2.7 Creator marketplace and discovery

#### Creator marketplace

The creator marketplace is a tool in which brands find creators. Brands join in Meta Business Suite and creators join from their professional dashboard in the Instagram app [M]. Businesses that have joined can open it in Meta Business Suite [M]. Creators receive brand messages in a Partnership Messages folder at the top of the Primary tab, and can review the details, requirements and rate of a brand opportunity inside the Instagram app [M].

Where it is available: Meta's Reels ads page says the Instagram creator marketplace is available only in selected markets [M]. Meta announced on 22 February 2024 a planned expansion to eight new markets, and from 7 May 2024 it expanded to ten additional countries [M]. The pages used here do not list the countries. In February 2024 Meta also began testing machine-learning creator recommendations for brands in the US, with eligible brands to receive them over the coming months [M]. An AI assistant answer that the marketplace is available wherever Meta ads run is unconfirmed (see hypotheses).

#### Partnership Ads Hub

Meta's page dated 27 July 2026 says a creator's organic post can be run as a partnership ad after you request permission in Partnership Ads Hub [M].

#### Content Discovery API (reference)

The **Content Discovery API** lets software list partnership content a brand can use; it replaces the older Facebook-only and Instagram-only partnership content endpoints [M]. The advertisable-posts endpoint was due to be removed on 1 December 2026, with developers asked to migrate beforehand [M]. As of December 2026 that date has passed, and no page used here says whether the removal happened.

| Task | Parameter or rule |
|---|---|
| Authorisation | The `business_management` permission is required on the access token [M] |
| Restrict by creator country | `country_codes` takes two-letter ISO country codes and returns only content from creators in those countries [M] |
| Choose what comes back | Only `content_id` is returned unless other fields are requested with `fields` [M] |
| Page through results | Forward only, using a cursor in each response's `paging` object [M] |

More parameters appear in 2.8.

Sources: F62, F63, F64, F272, F273, F274, F275, F276, F277, F278, F279, F280, F281, F282, F283, F284, F285, F212

### 2.8 Marketing API for branded content

The **Marketing API** is the set of programmatic calls developers use to do in software what Ads Manager does by hand. This section is reference: the names below are field and endpoint names as the pages give them, and they can change (see the dated changes at the end).

#### Task-to-field table

| Task | Field, endpoint or rule |
|---|---|
| Send, view or revoke an Instagram account-level permission | Needs `instagram_branded_content_ads_brand`, `instagram_basic` and `business_management` [M]. The creator is identified by Instagram account ID or username [M] |
| Filter permissions | `status`, `partner_page_ids`, `permission_direction`; max 1,000 per request; page with `limit` and `offset` [M] |
| Facebook account-level actions | Operations use the brand's Facebook Page ID; accept-request accepts a pending request from another brand or creator Page; send-request only when no active request exists; cancel-request cancels one not yet accepted [M] |
| Ask a creator for post-level permission | `permission` is true to grant the tagged brand partner promotion permission and false to withhold it [M]. A creator reads which brands may promote a post with a GET on `branded_content_partner_promote`, which returns approved business account IDs for the post [M] |
| Approve which brands may tag a creator, or which creators may tag a brand | The approval list: a GET returns the approved creators among the IDs you give; a POST that fails for any one ID returns false and adds none of them [M] |
| Brand allowlist for Facebook | Turn it on or off with a PUT passing `is_enabled`; add creators with a POST of `creator_page_ids` [M]. Legacy Pages no longer authorised for branded content are flagged `creator_ineligible_for_bc` [M]. `limit` returns up to 5000 branded content posts and `offset` starts at 0 [M] |
| Create a branded post on a Page | `sponsor_id`, `share_status` and `message` are required for a Page post and for a Page photo post at `/{page-id}/photos` [M]. A branded video needs a `sponsor_id`, and is finished by setting its share status after upload [M]. A photo post can link to an existing photo with `url` [M] |
| Add, change or remove a sponsor | Change `sponsor_id` on an existing post [M]. Sponsor tags can be removed from several posts in one request, with a result per post [M]. Editing a branded post with a brand ID on web or mobile is not supported [M] |
| Let a partner boost | `direct_share_status=1` (otherwise 0) [M] |
| Create the ad from a creator's content | `ad_code` (optional, the code the creator shares); `object_story_id` (delegate Page ID and post ID joined by an underscore) for Facebook content [M]. `creator_page_id` and `creator_username` are optional filters to one creator's branded content [M] |
| List advertisable content | The range header paginates as `post=START-END` and defaults to `post=0-10000` [M]. `only_fetch_allowlisted` defaults to false, so media from non-allowlisted creators is also fetched [M] |

Worked example: a Page with 12,000 branded content posts needs three calls at the maximum `limit` of 5000 (5000 + 5000 + 2000) [I]. A request for 120 posts' insights through `content_ids` needs three requests, because each takes at most 50 IDs [M][I].

#### Content Discovery API: access rules

- At least one brand scope is needed: Facebook (`facebook_branded_content_ads_brand`) or Instagram (`instagram_branded_content_ads_brand`); with both, content from both platforms is returned [M]. With only the Facebook scope, only Facebook partnership content comes back [M]. The Instagram scope also requires `instagram_basic` on the same Instagram account, otherwise the API returns a 403 error [M].
- The Page or Instagram account ID must belong to the business identified by `business_id` [M]. The caller must hold some permission on that business and basic admin permission on the Page or account used [M].
- If `platform_types` is omitted, the API returns content for every platform the token has a brand scope for [M].
- Every response field other than `content_id` must be requested explicitly with `fields` [M].

#### Dated changes

- 30 March 2026: the `branded_content_ad_permissions` endpoint can be filtered by `creator_username`, and creators can generate partnership ad codes through the API [M].
- 1 December 2026: the advertisable-posts endpoint was due to be removed; use Content Discovery instead [M].

Sources: F4, F6, F8, F9, F11, F12, F14, F17, F19, F20, F21, F23, F131, F162, F163, F164, F165, F175, F176, F180, F186, F188, F191, F192, F193, F194, F195, F227, F228, F232, F233, F243, F244, F247, F272, F274, F299, F300, F301, F303, F304, F307, F308, F309, F310, F311, F312, F313, F314, F122

### 2.9 Measuring partnership ads: insights

Reporting in general is covered in module 24. This section covers what is specific to partnership content.

#### What the brand can see

Advertisers can see all insights on partnered content [M]. For software access, the Content Discovery API returns three kinds of numbers per post: `organic_insights` (what happened without paid spend), `paid_insights` (what happened as an ad) and `combined_insights` [M].

| Rule | Detail |
|---|---|
| Instagram only for paid and combined | `paid_insights` and `combined_insights` are available only for Instagram content [M]. Facebook posts return only `organic_insights`; the API omits the other two entirely [M] |
| Access needed | The token holder must have performance-report access on every ad account that ran the post as an ad [M]. Missing access to even one such ad account makes the API omit both paid and combined insights for that post [M]. Beyond the brand scopes and `business_management`, no further permission is needed [M] |
| Cross-platform ads | If an Instagram post's ad also ran on Facebook, `paid_insights` returns only reach [M]. Paid engagement metrics count only the ad's Instagram placements, and in cross-platform ads they are null because they cannot yet be split by platform [M] |
| Missing is not zero | The API never shows 0 for an unreliable figure; a missing or null value does not mean there was no paid activity [M] |

Worked example: an Instagram creator post was promoted from two of the brand's ad accounts, A and B, and the token holder can see reports for A only. The paid and combined insights for that post are both left out, not shown as A's numbers alone [M][I]. Reading a blank paid figure as "no spend" would then be a mistake [M].

Decision this drives: before comparing a creator post's paid results with other ads, check whether every ad account that ran it is visible and whether it also ran on Facebook; otherwise the comparison is incomplete [I].

#### The Ad Library

The **Ad Library** is Meta's public archive of ads. Anyone can view and search it, by any term, name or Page [M]. Downloading Ad Library searches requires being logged in to Facebook and agreeing to the Terms of Service [M]. The Ad Library Report is available in every country that requires authorisation to run social issue, election or political ads [M], and the Ad Library API allows deeper analysis of social issue, electoral and political ads, and ads delivering to the EU and associated territories [M]. The pages used here do not say how partnership ads, or their two identities, appear in the Ad Library.

Sources: F13, F15, F16, F177, F178, F302, F305, F306, F315, F316, F318, F319, F320, F321, F322, F323

### 2.10 What the performance studies claim

Almost every number in this section is a claim about how partnership ads perform compared with something else. A claim is only useful if you know what it was compared with, how many advertisers it covers, where and when it was measured, and whether it measures cost per result or true added sales. This section first explains how to read such a claim, then lists what the platform's own pages claim. The studies and tests from trade press, agencies and vendors are in the evidence block at the end of this part.

#### How to read a performance claim

Three kinds of numbers appear in the claims below.

- **Cost per result.** Ads Manager divides spend by the number of results (for example purchases) it attributes to the ad. Worked example: $1,000 spent, 40 attributed purchases, so $25 per result [I]. This number depends on the attribution rules, so it can include purchases that would have happened without the ad.
- **Conversion rate.** The share of people who took an ad action and then completed the goal. Worked example: a rate of 2.00% that rises 11% becomes 2.22% [I].
- **Incremental results.** Purchases that happened because of the ads, measured by comparing a group shown the ads with a comparable group held out. A [**conversion lift study**](14-glossary.md#conversion-lift-study) is a test of this kind. Module 10 explains incrementality and how to run such tests; this section only reports what the partnership ad claims measured. [I]

When you meet a claim, check these six things: the comparison group ("lower than what?"), the sample (how many advertisers or ads), the region, the dates, whether the number is an average or a [**median**](14-glossary.md#median) (the middle result when all results are lined up), and whether the claim states a confidence level (how sure the test is that the result is not chance). [I]

#### What the platform's own pages claim

| Claim as the platform words it | Comparison | What is not stated | Source tag |
|---|---|---|---|
| Campaigns of the type described on its Reels ads page show 34.5% lower cost per result than image ads | Reels campaigns against image ads | The page text available gives no sample size, region, period or whether this is a lift result | [M] |
| Adding partner-enabled native Reels creative drove on average 5% lower cost per result and 11% higher conversion rate | A partner creative test that put partner-enabled creative on Reels with at least 30% of campaign budget | Number of advertisers, region and dates | [M] |
| Advertisers with a Conversions API setup see an average 17.8% lower cost per result (page dated July 2026) | Advertisers with the setup against those without | This claim is about a data-sharing setup, not about partnership ads; it is listed here only because it sits in the same Meta pages | [M] |

Worked examples of what these numbers mean [I]: if an image ad campaign costs $20 per result, a 34.5% reduction means $20 × (1 − 0.345) = $13.10 per result. If a campaign paid $25 per result, a 5% reduction gives $23.75.

The 30% budget figure is a feature of how one study was set up, not a rule for advertisers. The platform's page describes it as the partner creative test's design. [M]

Sources: F331, F332, F333, F395

#### Paid engagement numbers are net

The Content Discovery interface (the programming interface that lists creator content usable for partnership ads) reports paid likes, comments, saves and interactions as net figures. Net figures can be lower than the gross numbers Ads Manager shows for the same ad. [M] So when you compare a creator post's numbers between the two tools, a gap in engagement counts does not by itself mean one tool is wrong. [I]

Sources: F330

#### Comparing creators with the creator breakdown

A change dated 5 November 2026 added an Ads Insights breakdown called pa_creator_ig_handle. It groups results by the Instagram handle of the creator or partner the ad ran with. It supports impressions, reach, inline_link_clicks and the video watched actions from video_p25 to video_p100 (the share of viewers who reached 25% through 100% of the video). It cannot be combined with other breakdowns, and results can be filtered by creator. [M]

Why it matters: the performance claims above are averages over many advertisers. Your own decision is which of your creators to keep, and this breakdown is the way to see impressions, reach and link clicks per creator. [I] Worked example: if creator A's ads had 200,000 impressions and 1,600 link clicks, and creator B's had 150,000 impressions and 1,800 link clicks, the link click-through rates are 0.80% and 1.20% [I]. Because the breakdown supports no conversion metric, as listed, you would need another source for purchases per creator. [I]

Sources: F418

### 2.11 Recommendations for working with creators

The platform's pages give workflow rules rather than creative briefs. This sub-section covers what the platform documents on roles, building the ad from a creator's post, finding content and creators, creative production controls and budget for testing. Practitioner advice on volume, test design and usage rights is in the evidence block.

#### Who needs which role

To call the account-level permission interface, the user who granted the app access must hold the ADS, CREATOR_MANAGEMENT or CREATOR_CONTENT role on the Instagram business account. A business admin assigns the required roles in the People tab of Meta Business Suite. [M] Batch requests report success or failure per item, so check each item and retry only the failed ones. [M]

Common mistake: assigning the role to the wrong person. The role must be held by the user who granted the app access, not just by anyone in the business. [I]

Sources: F381, F430, F431

#### What a partnership ad can add

Partnership ads can add these capabilities: Placement Asset Customization (different creative per placement), Advantage+ Creative (Meta's automatic creative enhancements), Click to Message Destinations, Advantage+ Catalog Ads, Testimonials and Lead Generation. [M]

Sources: F382

#### Building the ad from a creator's Facebook post

1. Take the creator's delegate Page ID and put it in object_id, and the post's ID in source_facebook_post_id. Together they create an unpublished copy of the post for the ad creative. [M]
2. Use this route when the ad creative needs settings, such as a call to action, that differ from the organic post. [M]
3. Do not also send object_story_id in the same request. [M]
4. Create the ad with the returned creative ID. Its status starts as PAUSED, so it will not deliver until you set it active. [M]

Why step 3 matters: object_story_id points at an existing published post, while object_id with source_facebook_post_id makes a copy. Sending both asks for two different things. [I]

Sources: F383, F384, F385, F433

#### Using an Instagram post as a Threads ad

The creative needs source_instagram_media_id plus the identity fields. After the creative is created, use its ID to create an ad linked to your ad set. [M] Posts with copyrighted music or interactive elements such as filters cannot be promoted. [M]

Sources: F387, F388, F415

#### Finding content and creators

- In Content Discovery, is_recommended defaults to false; when true, only content that Meta's model recommends for partnership ads is returned. [M] When only_fetch_allowlisted is set, results are limited to media from allowlisted creators. [M]
- A change dated 11 June 2026 extended the Creator Marketplace interface. It added follower filters (100k to 250k, 250k to 1M, 1M and above), US state filtering for creators and audiences, and a recommendation_type filter with five values: most relevant for me, high ad performance, most ads experience, similar brands and similar audience. It also added creator badges and thumbnails. Creators can be matched to a saved custom or lookalike audience from Ads Manager, and agencies can pass acting_business_id. [M]

How this drives decisions: "high ad performance" and "most ads experience" let you start from creators who already have ad history, while matching to a saved audience checks whether a creator's audience resembles yours before you contact them. [I]

Sources: F386, F432, F389

#### Creative production controls for Reels

| Control | What the platform says it does |
|---|---|
| Reels-specific creative at ad level | You can upload Reels-specific ad creative at the ad level [M] |
| Advantage+ creative | Opting in may improve performance, according to the page [M] |
| Fine-tune visuals | Adjusts the aspect ratio of image and video ads where it can improve performance [M] |
| Image expansion | Uses generative AI to expand creative to the 9:16 vertical ratio for Reels [M] |
| Reels safe zone checker | Confirm key creative elements sit inside the Reels safe zone [M] |
| Music for image ads | You can manually select up to five songs [M] |
| Sound Collection | Lets you download free audio to use in an ad [M] |

Common mistake: letting an automatic crop or expansion cover the creator's face or on-screen text. The safe zone checker exists to prevent this. [I]

Sources: F390, F391, F392, F393, F394, F459, F460

#### How much budget to give a creator test

The platform's Reels page describes one partner creative test that put partner-enabled creative on Reels with at least 30% of campaign budget. That is a study setup, not a rule. [M] No platform page found sets a minimum or maximum budget share for your own test. An AI assistant answer suggested a limit of 20% of the existing budget for a creative test; it is a different figure from a different source type and is listed in the hypotheses block. [I]

Sources: F395

#### Age-restricted content and timing

Ads with age-restricted content, such as alcohol or gambling, are not shown to underage people or to people not logged in to Facebook. [M] This reduces the audience a creator ad for these products can reach, which matters when you compare its reach with other creator ads. [I]

A Meta announcement from July 2026 says scaling through January is worthwhile because ad costs are at their lowest then. [M] It also reports a holiday shopper study of 14,473 shoppers in 18 countries, in which 49% of holiday shoppers using Meta technologies plan to increase holiday spending compared with last year. [M] Both are survey and seasonal statements, not evidence about creator ads specifically. [I]

Sources: F396, F473, F397, F398

### 2.12 Troubleshooting permissions and tags

Use the table to go from what you see to the cause and the fix. Where a cause is the platform's stated rule it carries [M]; where the fix is a plain consequence of that rule it carries [I]. As of December 2026 these are the rules the platform documents; where the platform does not say how to fix something, the table says so.

#### Tags and permissions

| Symptom | Cause | Fix |
|---|---|---|
| A creator cannot tag the brand in a branded content post | When tag restrictions are on, only users on the brand's approved creator list can tag the brand; when the brand allowlist is ENABLED, only Pages on the allowlist can tag the brand's Page [M] | The brand adds the creator to the list [I]. The creator can also tap Request when they lack permission to tag [M] |
| The creator is unsure where to give boosting permission | Permission is given while creating a post [M] | Create a post, tap Brand partnerships, tap Tag a brand partner, type the brand name and select the brand [M] |
| A creator was removed from the allowlist but their posts are still branded | Removal leaves existing branded content posts in place [M] | Remove those posts separately [M] |
| Partner promote permission call returned false and the brand has no permission | If the call errors it returns false and the brand partner receives no permission [M] | Repeat the call after fixing the error, then confirm permission was granted [I] |
| A DELETE call to remove several user IDs returned false | If any one ID fails, the call returns false and removes none of the IDs [M] | Find the failing ID, then resend [I] |
| The approval-list check fails on a long list | The check accepts a maximum of 100 user IDs per request [M] | Split the list into groups of 100 or fewer [I] |
| A batch POST looks successful but some items failed | Batch responses report success or failure per item [M] | Check each item and retry only the failed ones [M] |
| Role error when calling the account-level interface | The granting user must hold the ADS, CREATOR_MANAGEMENT or CREATOR_CONTENT role on the Instagram business account [M] | A business admin assigns the role in the People tab of Meta Business Suite [M] |
| Call to action cannot be changed on a published post | After publication you cannot edit or remove the CTA permission [M] | A Meta page states that to remove the CTA permission from a published post you must delete the post and start again [M] ([source](https://www.facebook.com/business/help/693442938087680)); creating a new post with the intended setting is the consequence of the rule [I] |

Sources: F412, F416, F417, F422, F423, F424, F413, F414, F455, F431, F381, F430, F427

#### Posts that cannot be promoted or ads that do not run

| Symptom | Cause | Fix |
|---|---|---|
| Threads post cannot be promoted | It has copyrighted music or interactive elements such as filters [M] | Use a version without them [I] |
| Ad created from a creator's Facebook post does not deliver | The new ad is created with status PAUSED [M] | Set it active once the settings are checked [I] |
| Creative request is rejected when using object_id with source_facebook_post_id | object_story_id must not be included in that request [M] | Remove object_story_id [M] |
| Content shows as not ready | The eligibility values include AD_READY, INELIGIBLE, NEEDS_ATTENTION or EXCLUDED, and each error carries a severity of success, info, warning or error [M] | Read the eligibility_errors for that item; the platform pages found here do not list every cause [I] |
| Content is removed | Branded content below the appropriate age minimum will be removed [M] | Do not use that content; the platform names no fix [I] |
| A post is refused for the product it promotes | Certain goods, services or brands cannot be promoted with branded content; alcohol, subscription services, financial and insurance products, cosmetic procedures and weight loss, and family planning each have required restrictions [M]. The adult products or services ban does not cover family planning and contraception posts [M] | Check the product against the branded content policy before briefing the creator [I] |
| A post is refused although the creator is in it | Creators may not accept anything of value to post content that does not feature them [M] | Ensure the creator features in the content [I] |
| Video ad is refused for card overlays | Interstitial cards outside a video's first 3 seconds, such as mid or end cards, must not last longer than 3 consecutive seconds [M] | Shorten the card [I] |
| Payment through the app | Agencies and brands can only pay creators off the platform; payments through the Instagram app or on Facebook are not supported [M] | Pay the creator by contract outside the platform [M] |

Sources: F415, F385, F433, F440, F410, F421, F420, F462, F461, F419, F463, F464, F465

#### Comments

| Symptom | Cause | Fix |
|---|---|---|
| Brand cannot delete a comment on a partner post | Only the Page owner can delete comments; the business partner cannot [M] | Ask the Page owner [I]. Creators can hide or delete comments on ads and on their original post themselves [M] |
| A partner hid a comment the brand wants visible | You can still unhide any comment the partner has hidden [M] | Set is_hidden to false to unhide; true hides [M] |
| is_hidden has no effect | Comment moderation with is_hidden only works on comments on Page posts [M] | Use it only on Page post comments [M] |

Sources: F425, F426, F466, F434, F456, F457

#### Content Discovery errors

| Symptom | Cause | Fix |
|---|---|---|
| Request is rejected for having no account | Each request needs a Facebook Page ID, an Instagram user ID, or both; if both are sent they must be linked to each other [M] | Send at least one ID, and check the two accounts are linked [I] |
| 403 error | The platform_types value requested is one the token has no brand scope for [M] | Request only platform types in scope (INSTAGRAM or FACEBOOK) [M] |
| 400 Bad Request when paging | Pagination is forward-only and a before cursor was sent [M] | Use the after cursor from paging.cursors.after [M] |
| Filter and lookup parameters rejected together | Filter parameters work only in search mode; direct lookups (content_ids, permalinks or ad_codes) cannot be combined with filters, sort parameters or cursors, and only one direct lookup parameter may be sent [M] | Send either filters or one lookup parameter [M] |
| Date filter error | start_date uses YYYY-MM-DD, must be sent with end_date, must be on or before end_date and cannot be a future date [M] | Send both dates in that format [M] |
| Fewer results than expected | limit is 1 to 50, default 25; direct lookups return everything in one response with no pagination [M] | Page through search results with the after cursor [I] |
| Paid insights are null | paid_insights and combined_insights are withheld when paid reach is below 100 [M] | Wait until paid reach passes 100 [I] |
| Facebook organic reach is null | organic_insights.reach is always null for Facebook posts [M] | None; use combined_insights.reach for total deduplicated reach [M] |
| Combined reach does not equal organic plus paid | Organic and paid reach overlap and are estimated separately, so the combined figure can occasionally exceed the sum slightly [M] | Do not add them. Combined reach minus organic reach approximates profiles reached only because the post ran as an ad [M] |
| Creator breakdown returns an error | pa_creator_ig_handle cannot be combined with other breakdowns [M] | Request it alone, filtering by creator if needed [M] |

Accepted values are: platform_types INSTAGRAM or FACEBOOK; media_types IMAGE, VIDEO, CAROUSEL or LINK; post_types FEED, STORY or REEL; ad_usages NEVER_USED, ACTIVE or PREVIOUSLY_USED; sort_by RECOMMENDED or DATE (default RECOMMENDED). [M]

Sources: F435, F436, F407, F437, F411, F446, F406, F409, F444, F408, F442, F445, F452, F451, F447, F448, F449, F450, F418, F438, F439, F441, F443

## 3. Practitioner evidence

#### Scale and platform-reported results (sections 2.1 and 2.9)
These figures are reported by trade press or agencies and mostly quote Meta; the platform's own pages used here do not contain them. Treat them as claims with the conditions shown.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Trade press (PPC Land), Oct 2026, quoting Meta | Partnership ads reached a $10 billion revenue run-rate in Q1 2026, more than doubling year over year [P]. The CFO then said on the Q3 2026 call they grew over 97% year over year and passed $15 billion [P] | Platform-reported company figures | No platform page used here gives these numbers |
| Trade press (PPC Land), Oct 2026, and a second trade article, quoting Meta | Intent (brand) lift of 71%, comparing business as usual with business as usual plus at least 20% of cell spend on partnership ads, at 98% confidence [P] | 14 global brand lift studies, June 2023 to June 2024; the threshold is a share of spend, not of assets. Example: with $50,000 of cell spend, at least $10,000 on partnership ads [I] | Not found on a platform page used here |
| Trade press (PPC Land), Oct 2026, quoting Meta | 63% of people reached by partnership ads were new to the advertiser's business-as-usual ads in the same ad set, audience and time period [P] | 10 advertisers described as EMEA-based; Oct 2025; 684 ad sets. Advertisers spent over 10% of budget on partnership ads and over $150,000 in total in the month, across consumer goods, technology, travel, retail and health care. Limited to ad sets where over 15% of reach came from both partnership and non-partnership ads [P] | Not found on a platform page used here |
| Same article, quoting Meta, 2021 studies | Under 2% of people who got a paid ad from an advertiser also got that advertiser's organic content [P] | 119 North American conversion lift studies, 18 Oct to 15 Nov 2021 | Not found on a platform page used here |
| Agency Charlie Oscar, reported Oct 2026 | New customers were 48% of orders from partnership ads versus 32% from business-as-usual ads, a gap of 16 percentage points [P][I] | Research on 94 marketing mix models (statistical models that estimate each channel's contribution); no period or vertical given | Not found on a platform page used here |
| Agentio (vendor), reported Aug 2026 | Partnership ads delivered 19% better click-through rate than licensed user-generated content on Meta platforms [P] | 65,000 Meta partnership ads with $130 million of spend; period not stated | Not found on a platform page used here |
| Practitioner article, Aug 2026 | One e-commerce client: partnership ads were 4.7% of paid social budget in summer 2025, a 310% rise in share a year later, implying about 19% [P][I], and their share of total revenue rose from 6% to 25% [P]. Partnership ads beat non-partnership ads by 11% on efficiency (metric not defined) [P] | One client; efficiency measured for late June to July 2026; region not stated | Single account, not a benchmark |
| IPA "Beyond engagement" study, Oct 2025, cited by Meta | Creators scored 151 on long-term return on investment (ROI), a multiplier of 3.35, against 3.27 for linear TV and 1.98 for paid social [P] | IPA is the Institute of Practitioners in Advertising; the landing page cites 220 campaigns and 144 brands | Not found on a platform page used here |

Sources: F81, F82, F83, F84, F85, F88, F89, F90, F91, F92, F93, F94, F95, F96, F97, F101

#### Creator handle versus brand handle (section 2.3)
One vendor test compared how video ads performed as Partnership Ads (shown from a creator handle) versus from the brand's own page.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Billo (vendor), report 16 Nov 2026 | As Partnership Ads, the creator-story video's link click-through rate rose 56% and the client-story video's fell 48% [P]. The client-story video lost on every metric, and its quality ranking fell from above average to average [P]. A "Kitchen hot take" video's hold rate fell 21% with clicks level, and an "I just applied" video's hold rate rose 19% [P] | Billo's own ad account; 3 videos, one third of budget each; directional; 22 to 31 Oct 2026. Billo says ten days did not give enough conversions to compare fairly, so results cover creative metrics only [P] | The official pages say either identity can be primary (see 2.1); they say nothing about which content suits which identity |
| Billo (vendor) | Run content that presents the brand's own results, claims, data, case studies, founder stories or press mentions from the brand's own page, not from a creator's handle [P] | Opinion drawn from the test above | Consistent with the official option to choose the primary identity [I] |

Sources: F79, F80, F153, F154, F155, F156, F157, F326

#### Setup and permission practice (sections 2.4 to 2.7)

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Meta setup guidance in a creator white paper, reported by PPC Land, Oct 2026 | Request account-level permissions so you can run tagged posts and create ads without an existing organic post [P] | Platform advice quoted by press | Matches the official account-level behaviour (2.4) |
| Same source | Run partnership ads in the same ad set as business-as-usual ads, or in the same campaign with Advantage campaign budget on, rather than on their own [P]. Use Advantage+ placements, Reels and a dynamic header that switches between creator and brand handles [P] | Reported by two articles | Dynamic identity is on by default and picks the version predicted to perform best, as one author describes it [P]; the `ad_format` 3 behaviour in 2.3 is the closest official match |
| Same source | Agencies need ad account access plus ads access to both the brand's Instagram account and Facebook Page [P] | Platform advice quoted by press | Matches the Page-ID rules in 2.3 and 2.4 in part |
| Same source and a second article | Advertisers need a Facebook Page to run partnership ads, and creators without one will not deliver to Facebook placements [P] | As reported; official pages scope it: without a Page, ads run on Instagram only | See 2.3: both are true in their own conditions |
| Meta test ladder, reported Oct 2026 | Second test stage compares business-as-usual creator selection with Partnership Ads Hub recommendations, available on Instagram only [P] | Description of a test design | Official pages do not say Hub recommendations are Instagram only |
| Vendor service page, Sept 2026 | Not every creator will provide a partnership ad code, so check before content is commissioned [P] | No count given | Consistent with the ad-code route in 2.5 |
| Advertiser recommendation, Sept 2026 | Check that Shopify purchase events record the correct value and currency before launch [P] | Shopify stores only | Outside the official pages used here |
| Article on Thai brands, Oct 2026 | Map each influencer (key opinion leader, KOL) fee to the content it paid for; track sponsored posts, organic advocacy and boosted posts as separate lines [P] | Opinion, based on a beauty company's practice | Fits the fact that creators are paid off the platform |
| Meta white paper, Oct 2026 | Creator Marketplace now lists Facebook creators alongside Instagram creators, with filters for Instagram-only, Facebook-only or both [P] | As reported | Official pages used here describe the Instagram marketplace only |
| Agentio (vendor) estimate, Aug 2026 | To keep 10 winning Creator ads live, about 40 new creator ads must be tested each month [P] | Estimate, not a measured result; region not stated | Not found on a platform page used here |
| Agentio report, reported Aug 2026 | 34% of US YouTube Shorts users are not active on TikTok or Instagram Reels, so moved fatigued ads can reach new audiences [P] | Survey figure quoted in the report; US; period not stated | Outside Meta; not tested on Meta |

Sources: F86, F87, F98, F99, F100, F158, F159, F160, F161, F215, F216, F240, F291, F292, F327

#### Meta's headline studies, as reported by trade press (section 2.10)

Trade press (PPC Land, Relevant Audience, Single Grain) report several studies that Meta ran or cited, mostly from a Meta white paper on creators of 7 October 2026. These are second-hand readings of the platform's claims. Three terms recur: [**cost per incremental purchase**](14-glossary.md#cost-per-incremental-purchase) (spend divided by purchases the ads caused, as measured by a lift study), [**incremental ROAS**](14-glossary.md#incremental-roas) (revenue the ads caused divided by spend) and [**confidence level**](14-glossary.md#confidence-level) (how unlikely it is that the result came from chance; 95% is the usual bar).

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Meta, via PPC Land and Relevant Audience, October 2026 [P] | Median cost per incremental purchase 45% lower and median incremental ROAS 35% higher in the treatment cell | Meta's analysis of 20 EMEA conversion lift studies run 1 January to 30 June 2025; treatment meant at least 30% of assets were partnership ads creatives, compared with the advertiser's existing strategy | No platform page found states this figure; it comes only from the white paper as relayed |
| Same sources [P] | The 30% is a share of the test cell's assets that are partnership ads creatives, not a share of budget | Same 20 studies | Different from the 30% of campaign budget in the partner Reels creative test on the platform's Reels ads page, which is a separate study [I] |
| Same sources [P] | The result is stated at 92% confidence, below the usual 95% threshold, according to both outlets | Same 20 studies | Not covered by a platform page found |
| Relevant Audience, October 2026 [P] | The 45% and 35% are medians across 20 studies: the middle result, not every advertiser's result | EMEA advertisers, January to June 2025 | Not covered by a platform page found |
| Relevant Audience, October 2026 [P] | The article says the 45% result has no APAC or Thai data because all 20 studies were run by EMEA advertisers; advises a Thai brand to test with at least 30% of test-cell assets as partnership ads and to judge the result against its own baseline cost per incremental purchase, not the EMEA median (opinion) | Article's advice, not a tested result | Not covered by a platform page found |
| Meta, via PPC Land and Relevant Audience, October 2026 [P] | 19% lower acquisition cost (the article gives it as when partnership ads spend exceeded 20%) | 15 advertiser tests in North America and APAC, June 2021 to January 2022, across e-commerce, retail, CPG, tech and travel; PPC Land notes the data was over four years old at publication | Not covered by a platform page found |
| Billo, citing a Meta experiment of June 2025, and Single Grain [P] | 19% lower cost per acquisition and 13% higher click-through rates on average when partnership ads were added | Billo: about 2,400 advertisers, June 2025. Single Grain: a Meta internal test, no period given | The origin of this 19% is reported two different ways (2021-22 tests of 15 advertisers; a 2025 experiment with about 2,400); the sources do not reconcile them, and no platform page found settles it |
| Meta, via PPC Land, October 2026 [P] | Intent lift of 71% | 14 global brand lift studies, June 2023 to June 2024; brand lift studies measure change in awareness or intent between exposed and held-out groups | Not covered by a platform page found |
| Meta, via PPC Land and Relevant Audience, October 2026 [P] | New reach of 63% (new reach = people reached only by partnership ads, in the sources' definition) | 10 advertisers described as EMEA-based, October 2025, 684 ad sets with over 15% reach from both ad types; the footnote shows ads ran mostly in North America (about 43% of spend in the US, 13% in Europe, 10% in APAC) | Region labels do not match the delivery footnote; Relevant Audience flags the mismatch |
| Omnicom Media Group UK with Meta, via PPC Land, October 2026 [P] | Median 52% lower cost per ad recall for partnership ads | Study year given only as "last year" | Not covered by a platform page found |
| Meta, via PPC Land, October 2026 [P] | Audiences exposed to an advertiser's organic content had 2x observed conversion rates | 119 North American conversion lift studies, 18 October to 15 November 2021; studies under 200 conversions excluded; data over four years old | Not covered by a platform page found |

Worked example of the 45% and 35% claims [I]: suppose a brand spends $10,000 and a lift study shows 125 purchases caused by ads, so cost per incremental purchase is $80. A 45% reduction would mean $80 × 0.55 = $44. If its incremental revenue was $20,000, incremental ROAS is 2.0; a 35% increase gives 2.7. Because the real figures are medians, half the studies did worse than these shifts. [I]

Sources: F343, F348, F349, F350, F351, F352, F353, F354, F355, F357, F366, F367, F368, F369, F370, F374, F375, F376, F377, F480, F481, F482, F483, F494, F495

#### Independent and vendor tests (section 2.10)

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Billo (vendor that sells creator videos), test of 22 to 31 October 2026, published 16 November 2026 [P] | Each of three creator videos ran twice: once from Billo's page, once as a partnership ad. Combined result: partnership ads had an 11% higher cost per link click because link click-through rate was 9% lower ("too close to call") | Billo's own ad account, cold audiences on Meta, one unnamed market, a B2B product sold to brands. Meta A/B test, ten days, no changes during the run; each video in its own ad set with equal daily budgets, and the six ads spent within 0.2% of each other | No platform page found reports a comparable result |
| Billo, same test [P] | Partnership ads had an 11% higher hook rate and a 13% lower hold rate, and reached about 14% fewer accounts for the same spend | Combined over 3 videos. The sources do not define hook and hold rate; in common use hook rate is the share of views that pass the first few seconds and hold rate is the share that keep watching [I] | Not covered by a platform page found |
| Billo, same test [P] | The creator-story video "I just applied" beat the Billo page version on every metric as a partnership ad, and its Meta quality ranking rose from average to above average | One video of three, one third of budget; Billo calls it directional | Not covered by a platform page found |
| Agentio (vendor), report reported August 2026 [P] | Partnership ads gave 19% higher CTR, 10% higher conversion rate and 5% lower CPA than identical creative run from a brand account | $130 million of spend, 65,000 partnership ads, 137 brands; period not stated | No platform page found reports it; the three differences point the same way as Meta's reported lower costs but use different measures [I] |
| Agentio report [P] | Agentio's figure that CPMs on YouTube Shorts were 30% lower than on comparable partnership ads | Comparison basis and region not fully stated | Outside the platform's pages |
| Charlie Oscar (agency), reported October 2026 [P] | Partnership ads delivered 30% more incremental conversions than business-as-usual ads even with unchanged in-platform CPA; its chief data officer says 80% of creator value across 30 brands is indirect and passive (opinion) | Research on 94 marketing mix models (a statistical method that estimates each channel's contribution to sales from past data); no period or vertical given | Not covered by a platform page found |
| Propellernet (agency), reported August 2026 [P] | In the last week of data: revenue up 364%, sales up 745%, ROAS up 75%. Year-on-year revenue growth 100% for ages 18-34, 388% for 45-54 and 536% for 55-64+. Partnership ads for the client grew from 13 to 37 | One e-commerce client, June to July 2026 (peak summer), region and baseline not stated; the author says results depend on the creators and products used | Single account without a stated baseline: it cannot be used to forecast results [I] |
| Propellernet [P] | Author says the client's 19.3% partnership share is below Meta's recommended allocation of up to 50% of budget | The 50% is the author's citation, not checked against platform pages | No platform page found gives this allocation |

Sources: F334, F335, F336, F337, F338, F339, F340, F341, F344, F347, F356, F364, F365, F402, F479, F484, F492, F493

#### Brand-wide measures (section 2.10)

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| L'Oréal Luxe, via Meta's paper, October 2026 [P] | Campaigns using brand plus creator content delivered 35% higher ROI | Marketing mix models by Ekimetrics, 1,150 campaigns in the UK and US, January 2022 to December 2023 (one source says "over 1,000") | Not covered by a platform page found |
| IPA "Beyond engagement" study (October 2025), cited by Meta [P] | Creators scored 99 on short-term ROI against an all-media average of 100, and 151 on long-term index with a long-term multiplier of 3.35 | 220 campaigns and 144 brands, according to Meta's web copy only | Not covered by a platform page found |
| Unilever Vaseline Verified, reported October 2026 [P] | 136 million views and a 43% sales lift | Over 450 influencers; the sales figure is not attributed to a method | Not covered by a platform page found |

Reading: the IPA figures say creators are about average on short-term returns and stronger on long-term effects; an 80% "indirect" share is a vendor claim. [I]

Sources: F371, F401, F403, F485, F486, F487, F488, F496, F497

#### Workflow and volume (section 2.11)

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Agentio, August 2026 [P] | 45% of eventual winning creator ads still looked like underperformers below $100 spend, falling to 26% by about $1,000; winners lasted an average of 36 days before CPA rose 1.8 times. Agentio advises waiting until about $1,000 spend before final decisions, replacing winners near 36 days, and testing 40 new ads a month (opinion) | $130 million, 65,000 ads, 137 brands; period not stated; averages | Reading [I]: the 45% is a share of eventual winners, not of all ads. If 20 ads end up as winners, about 9 of them looked like losers below $100 and about 5 still did at $1,000. Cutting an ad at $80 therefore removes some future winners. Not covered by a platform page found |
| Agentio, August 2026 [P] | Mixing new ads with incumbents gives newcomers a 20% lower chance to earn their fair share of spend (Agentio's explanation of how delivery works) | Vendor explanation | Not covered by a platform page found |
| Billo, November 2026 [P] | To test the creator's handle alone: Meta's A/B test with one ad per ad set and equal budgets, identical copy and landing page, newly published posts, creative enhancements off, at least ten days. Reason: otherwise Meta would push most spend to one video | Recommendation from its own test | Creative enhancements correspond to the Advantage+ creative options in section 2.11 [I] |
| Single Grain [P] | Run partnership and brand-only ads with the same objective, budget and audience, and compare CPA over the same window | Author's advice, no sample | No platform page found says this |
| Relevant Audience and PPC Land, October 2026 [P] | Meta's three-stage test ladder: stage one runs 3-4 weeks for a brand lift read or 3-8 weeks for a conversion lift read, comparing a strategy with and without creators; every test should run at least one conversion cycle (the time customers take from first exposure to buying) | Meta's creator white paper as relayed | The platform's own pages describe no such ladder |
| Stack Influence, September 2026 [P] | Create a separate ad record for each ad asset instead of one folder per influencer campaign (opinion). Illustrative model: a $600 one-time rights fee makes a $24 partnership-ad media cost per purchase equal to a $30 brand-ad cost at 100 purchases | Illustration, not a test or market rate. Check [I]: ($30 − $24) × 100 = $600 | Not covered by a platform page found |
| L'Oréal, via Meta's paper, October 2026 [P] | Mapped every creator cost to the individual content piece and reconciled with finance before measuring creator campaigns | Account described by its marketing effectiveness director | Not covered by a platform page found |
| eMarketer, cited in Meta's paper [P] | Paid amplification of creator content forecast at $13 billion next year, up 48% year over year | Forecast year not stated | Not a performance result |

Sources: F345, F346, F361, F362, F363, F360, F342, F358, F359, F371, F372, F373, F378, F399, F400, F479, F489, F490, F491

#### Permissions (section 2.12)

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Meta advice as reported by Relevant Audience, October 2026 [P] | Ask each creator for account-level permissions so the brand can run posts that tag it and create partnership ads without an existing organic post | Quotes the platform | An official page says the same, so this agrees with the permission rules in section 2.4 |

Sources: F428

## 4. Field hypotheses (untested)

#### Claims from creator videos to test (S)
The videos' dates are not given. "Quotes platform" means the video presenter says Meta stated it; it is still a claim to check.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "How to Set Up Branded Content Ads Featuring Creators" | Organic branded content shows a paid partnership label, and branded content ads show both paid partnership and sponsored labels [S] | Boost a test post and check the labels on screen | Official pages say a boosted post shows an Ad label as well (2.1) |
| Same video | Without a prior post, choose Create Ad and pick the creator username under Ad Identity [S] | Try it with an account-level permission in place | Official pages say ads can be created from the handle after acceptance (2.5) |
| Same video | Permissions are set in Meta Business Suite and campaigns managed in Ads Manager; account permissions are under Settings, then Paid Partnerships; select the creator, turn on the branded content ads permission, send the request [S] | Follow the path and see whether the request arrives | Official path is Creator Marketing, Creators tab, Manage permissions (2.4); the video's path is different |
| Same video | To use an existing Reel, Feed or Story post, set Ad Setup to Use Existing Post [S] | Same | Matches the official Reels page |
| Video "Meta 2026 Partnership Ads Updates" | The partnership toggle in the ad has three modes: Select Partnership, Add Partnership, Create Multiple Ads from a List; Select Partnership lets you pick active approved partners [S] | Open the ad-level toggle in Ads Manager | No official page used here names these modes |
| Same video | $100 to under $500 per day: put all partnership ads in one ad set or campaign [S]. Partnership ads should run in separate campaigns from evergreen ads so they do not take all the spend [S]. Several creator personas or SKUs: give each creator a dedicated ad set [S] | Compare spend share and results per structure over a fixed period | Meta's advice, as reported, is to run them in the same ad set as business-as-usual ads, which conflicts with the separate-campaign claim |
| Same video | Creator Marketplace offers brand-aligned recommendations, engagement metrics, direct messaging, and filters for followers, interests, age and gender [S] | Open the marketplace | Official pages mention messaging and recommendations only |
| Video "Meta's New Update Just Changed UGC Forever" | Brands can turn tagged creator posts into paid collaboration ads and target retargeting audiences from the creator's page [S]. Partnership Ads Hub collects past tagged or mentioned posts going back 2 to 6 years [S] | Open the Hub and check the date range | Official pages say nothing about the lookback or retargeting |
| Same video | Pre-approved tagged videos marked Ad Ready can launch by copying the ad ID into Ads Manager [S]. Automatically approved tagged posts need no commission payment to launch [S] | Try with a tagged post; check whether any terms apply | Contradicts nothing official, but "no commission" is not stated by any official page |
| Same video | To request permission for a tagged post without licensed music, open the creator page, select the brand page and send a direct message [S] | Try it | Not found on a platform page |
| Same video | One e-commerce client reportedly grew monthly revenue from $40,000 to nearly $100,000 in under 30 days, about 2.5 times [S][I] | Single case; cannot be replicated without the same offer and spend | Anecdote |
| Video "How Partnership Ads Are Changing the Way Brands Win on Meta" | Consumers see 5,000 to 6,000 brand messages a day and consciously register about 100 [S] | No test; background claim | No official page used here |

Sources: F102, F103, F104, F105, F106, F107, F108, F217, F218, F219, F220, F221, F222, F223, F241, F270, F271, F328, F329

#### Answers from Meta's AI assistant to verify (A)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| AI assistant, date not given | Partnership ads need a Facebook Page or a professional Instagram account; they can run on Facebook and Instagram if the partner has both linked, or on one if only one exists [A] | Create a test ad with each account type | Official API pages require the Instagram professional account ID and a Page for Facebook (2.3) |
| Same | All six advertising objectives support partnership ads, but some conversion locations do not. Traffic: Website, App, Messaging apps and Instagram/Facebook profile, not Calls. Awareness: On your ad and Messaging apps. Leads: Website, Instant forms and App, not Messenger, Instant forms plus Messenger, Instagram or Calls. Engagement: not Calls [A] | In Ads Manager, switch objective and location and see whether the partnership toggle is available | No official page used here lists this |
| Same | Sales goal with Website location works in Advantage+ and manual sales boosts [A] | Test both | Not found on an official page |
| Same | Placements: the listed Instagram, Facebook and WhatsApp placements. With Advantage+ catalog ads, Instagram Stories is not supported and dynamic identity works only on Facebook Reels and Feed; Collection format works through the manual flow or Advantage+ creative workflows [A] | Open placements and catalog setup | Official `ad_format` 3 note says dynamic header optimisation works only on Instagram; this answer says Facebook Reels and Feed; the two differ |
| Same | Creator turns on branded content tools in the Instagram app via Branded content setup if eligible, otherwise requests review; brand access is by tagging with the paid partnership label and approving the brand as business partner [A] | Check the creator account settings | Matches official tool-access rules in 2.2 in broad terms |
| Same | A creator needs to be at least 18, have a professional public Instagram account with at least 1,000 followers and agree to monetization policies to join Creator Marketplace; eligibility applies only to business and creator accounts on Instagram [A] | Check the eligibility page | No official page used here gives the age or follower number |
| Same | Creator Marketplace is available wherever Meta ads run, except Crimea, Cuba, Iran, North Korea, Syria and Russia [A] | Check availability for the account's country | Contradicts the Reels ads page: available only in selected markets; unconfirmed |
| Same | Brands reach Creator Marketing Hub through Creator marketing in Meta Business Suite or through Ads Manager under All tools then Advertise; a business admin must enable at least one Pages toggle; sending prioritised partnership messages needs messages and calls or creator management permission, and campaigns need creator management permission [A] | Check the Business Suite people settings | The official path matches the first route |
| Same | Partnership boost performance appears in Ads Reporting with reach, impressions, results and cost per result; Advantage+ catalog collection product-level reporting is under Catalog reporting [A] | Open the reports | Not found on an official page |
| Same | After approval, the advertiser creates the ad in Ads Manager from the creator's post or as a new ad with the creator as partner; creative must meet normal ad policies and placement specifications; all branded content must be disclosed with the label [A] | Check the setup | Matches official statements (2.1, 2.2, 2.5) |

Sources: F65, F66, F67, F68, F69, F70, F71, F75, F76, F118, F119, F120, F149, F150, F151, F213, F214, F239, F269, F286, F287, F288, F289, F290, F324, F325

#### Video claims (section 2.10)

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video "How Partnership Ads Are Changing the Way Brands Win on Meta" [S] | Mixing creator content with standard campaigns cuts CPA by 19%, according to Meta | Run the mix against standard-only campaigns with the same objective and budget over one conversion cycle | Matches the 19% in the evidence block; its origin is disputed there |
| Same video [S] | Partnership Reels raise CTR by 53%, lower CPC by 18%, raise ThruPlay (video views to completion or 15 seconds) by 22% and raise 3-second play rate by 21% | Compare identical Reels from the brand account and the creator handle in a Meta A/B test | No platform page found gives these figures |
| Video "How to Set Up Branded Content Ads Featuring Creators" [S] | Instagram branded content ads have 3.9% lower cost per purchase on average than creator ads without branded content setup | Run the same creator video with and without the paid partnership label | Not covered by a platform page found |
| Same video [S] | Creators must link their Facebook and Instagram pages, use professional accounts and confirm monetization eligibility in the Instagram app | Check each setting in a creator's app before contracting | Partly supported by the account requirements in earlier sections |
| First video [S] | The creator economy is worth $250 billion and projected to reach $480 billion by late 2027; 73% of Gen Z social media users follow creators for niche topic knowledge | Context claims; no test | Not performance results |
| First video [S] | Agree whitelisting, raw asset rights, platforms and usage durations before launch to avoid unexpected bills | Compare actual invoices with the written agreement after a test | No platform page found covers usage rights |

Sources: F379, F380, F404, F405, F498, F499, F500

#### AI-assistant answers (sections 2.10 and 2.11)

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| AI advisor answer [A] | Eligible Creator Marketplace creators are invited to onboard and can tap Accept invite on their profile or feed | Ask a creator whether the invite appears, and where | Not confirmed by a platform page found |
| AI assistant answer [A] | Use no more than 20% of the existing budget for a creative test | Run a test at 20% of budget and one at a higher share, and compare cost per incremental purchase | The Reels page's 30% is a study setup, not a rule; neither is a platform limit |

Sources: F478, F395

## 5. What is not known

- No page used here says what counts as "value" that triggers the required business-partner tag.
- Not stated whether Partnership Ads Hub and Creator Marketing Hub are the same screen.
- The ten countries (and the earlier eight announced) for the creator marketplace are not listed; the current country list is not published on the pages used here.
- Whether the advertisable-posts endpoint was actually removed on 1 December 2026 is not stated; check the current API changelog.
- A Meta page states that for organic posts a creator must give the brand permission per post before it can be promoted as a partnership ad, and can tag the brand at publish time through the Content Publishing API or the Instagram app [M] ([source](https://developers.facebook.com/documentation/ads-commerce/marketing-api/ad-creative/partnership-ads/post-level-permissioning.md)); the exact steps to find or revoke a permission in the apps, and to generate an ad code in the app, are not given in the official pages used here.
- No page used here defines "whitelisting"; the term is treated as the older industry word.
- Which objectives and conversion locations support partnership ads is available only from the AI assistant, not from an official page.
- Whether a Facebook Page is required for partnership ads is scoped by condition: Instagram-only without a Page, per Meta's Instagram API guide, versus a Page ID taken as ad identity in partnership ads API guides.
- Hint of disagreement on dynamic header optimisation: official API page says Instagram only; the AI assistant says Facebook Reels and Feed for catalog partnership ads.
- How partnership ads appear in the Ad Library is not stated.
- The sample and date of the 79% Reels purchase survey are not given.
- Status value 5 for `alp_permission_status` is not listed.
- The creator eligibility requirements for Creator Marketplace (age, followers, policies) are unverified.
- No platform page found gives a sample size, region or period for the 34.5% lower cost per result on Reels, or whether it is a lift result. (2.10)
- The sources disagree on where the 19% lower acquisition cost comes from: 15 tests from June 2021 to January 2022 in North America and APAC, or a 2025 experiment with about 2,400 advertisers. No platform page found settles it. (2.10)
- The 45% result is stated at 92% confidence, below the usual 95%, covers only EMEA advertisers, and the 63% new-reach study's regions do not match its delivery footnote. No APAC or Thai result for the 45% claim exists in the sources. (2.10)
- No independent, peer-reviewed test of partnership ads was found; the independent results are one vendor's test (about three videos, one market not named, ten days) and vendor or agency account data. (2.10)
- The definitions of hook rate and hold rate used in Billo's test, and the baseline for Propellernet's growth figures, are not given. (2.10)
- No platform page found gives a brief template, a recommended number of creators or ads, or standard usage-rights terms and rates. (2.11)
- The platform's pages do not list what each ad eligibility value (INELIGIBLE, NEEDS_ATTENTION, EXCLUDED) means in every case, or how to change a CTA permission after publishing. (2.12)
- The platform's pages state no budget share to use for a creator test; the 30% (Reels page) and 20% (AI assistant) figures are a study setup and an unverified suggestion. (2.11)

## 6. Check yourself

1. A creator posts about your product and tags you. Is that enough for you to boost the post as an ad?
   **Answer:** No. Tagging and permission to boost are separate. The creator must allow the brand partner to boost (the "Allow brand partner to boost" toggle, which applies to post-level permission), or the brand must hold account-level permission. Without it the ad can be published but waits in a pending delivery state until the creator approves.

2. What is the difference between post-level and account-level permission, and when would you want the second?
   **Answer:** Post-level permission covers one organic branded content post. Account-level permission is approved once and lets the brand run partnership ads from the handle without a permission per piece of content, including before any post exists. Choose it when you want to build ads from the creator's handle or work with a creator repeatedly.

3. Who pays the creator, and why does that matter for tracking?
   **Answer:** The fee is agreed and paid between brand and creator off the platform; payments through the Instagram app or Facebook are not supported. Because Meta does not record the fee, the brand has to map each creator cost to the content it paid for in its own records.

4. You commissioned a creator Reel with licensed commercial music. What problem can you expect?
   **Answer:** Reels that use copyrighted music are not eligible to be boosted as ads. Check the music before the content is made. Threads posts with copyrighted music or interactive elements like filters also cannot be promoted.

5. The creator is happy for you to boost, and later you change the call-to-action button. Does the creator need to approve?
   **Answer:** No. A partner can change the button at any time without notice or approval, and the button stays on the post after boosting ends. The creator chooses at tagging time whether to allow a custom CTA, and the permission cannot be edited after publishing.

6. A brand reads that partnership ads gave "45% lower cost per incremental purchase". Which questions should it ask before relying on that?
   **Answer:** Lower than what comparison, how many studies, which region and dates, whether it is a median or an average, and the confidence level. Here the reported figure is a median across 20 EMEA studies at 92% confidence, below the usual 95%, so it does not show what a brand in another region would get.

7. You see an empty paid insights figure for a creator's Instagram post. Does that mean no money was spent on it?
   **Answer:** No. The API never shows 0 for an unreliable figure. Paid and combined insights are left out when the token holder lacks report access to even one ad account that ran the post, and when paid reach is below 100. Facebook posts return only organic insights, and cross-platform ads return only reach. Check access and platform before drawing a conclusion.

8. Your ad created from a creator's Facebook post will not deliver, and the creative request was rejected earlier. What are the two likely causes?
   **Answer:** An ad created from a copy of the post starts with status PAUSED and must be set active. And the creative request is rejected if object_story_id is sent together with object_id and source_facebook_post_id, because one points at a published post and the other makes a copy.

9. Why is the "30%" in Meta's studies not a rule for how much of your budget to give creators?
   **Answer:** One study put partner-enabled creative on Reels with at least 30% of campaign budget; that is how the test was designed. A different study counted 30% of the assets in the test cell as partnership ad creatives. No platform page sets a minimum or maximum budget share for your own test.

10. Which tool can show you how each of your creators performed, and what can it not tell you?
    **Answer:** The Ads Insights breakdown pa_creator_ig_handle groups impressions, reach, link clicks and video watch figures by creator handle. It cannot be combined with other breakdowns and supports no conversion metric, so purchases per creator need another source.

## 7. Connects to

- [00 — Foundations](00-foundations.md): the account, Page and Instagram account structure that decides who can run and who can approve a partnership ad.
- [05 — Audiences](05-audiences.md): the partner's custom audience can be included or excluded after the partner accepts; creators can be matched to a saved audience.
- [06 — Creative](06-creative.md): creator content is creative, so the testing and format habits carry over, including Reels safe zones and music limits.
- [10 — Measurement](10-measurement.md): incrementality, lift studies and why the studies in this module disagree.
- [13 — Policy, privacy and account health](13-policy-privacy.md): general ad policy sits under the branded content rules, including restricted categories and written pre-authorisation.
- [21 — Traffic and engagement](21-traffic-engagement.md): objective and goal choices affect what a boosted creator post is optimised for.
- [22 — Placements and brand safety](22-placements-brand-safety.md): where partnership ads can run, including Reels, Threads and the Facebook Page question.
- [24 — Reporting and brand measurement](24-reporting-brand-measurement.md): reports and the Insights API, and the Brand Lift and marketing mix studies cited in the creator claims.
