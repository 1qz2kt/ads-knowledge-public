# 13 — Policy and privacy

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-18 (module consistency sweep, see the 15 changelog); earlier: 2026-12-17 (catch-all blocks folded into their topics, no statement changed; see section 8); earlier: 2026-12-05 (8 statements that said something was not known corrected from platform pages)

**Where this sits:** Every other module assumes your ad is allowed to run. This module sits upstream of them: it covers the checks that decide whether an account, an ad or a product gets to deliver at all, and what data you may send to TikTok.
**Read first:** [00 — Foundations](00-foundations.md), [01 — How delivery works](01-system-model.md), [02 — Signals](02-signals.md)
**After this you can:**
- Check whether a product or ad is allowed, prohibited or restricted in your market before you build creatives.
- Explain how ad review, account review and ad account health work, and choose the right route to fix a rejection or appeal.
- Spot the common reasons an ad fails review, including mismatches between ad, landing page and display name.
- Read the Vietnam tax and licence rules where the platform documents them, and tell them apart from unverified creator-video claims.
- Tell what data your Pixel, Events API, forms and landing pages must not collect or send.

## 1. The idea in plain words

Picture a shop that wants to open a stall in a busy market. Before it sells anything, the market office looks at the business: who owns it, what it sells, whether it has the papers its trade needs. Only then does it hand out a stall. After that, every sign the shop hangs is looked at too. If a sign promises something the shop does not deliver, or the shop's door leads to something other than what the sign shows, the sign comes down. And if customers keep complaining, the stall can be closed.

TikTok advertising works the same way. First comes a check of the business, called account review. Then every ad is checked before it can reach anyone, and the check follows the ad to the page it sends people to. Some products are simply banned. Others are allowed only with a licence, an age limit or a conversation with a TikTok sales contact, and the answer changes from country to country. A health product that is fine in one market may be banned in the next.

This matters to a beginner because none of the clever work in the other modules counts until the ad passes. Good targeting, a sharp bid and a strong video produce nothing if the ad is rejected or the account is suspended. Most rejections come from small, avoidable things: text that does not match the website, a page that does not load, a promise the landing page does not keep.

The same care applies to data. Your website and forms can quietly pass information to TikTok, such as a page address that reveals a health condition. Rules exist about what you may send and what you may ask visitors for.

Finally, local law matters. In Vietnam, tax on ad purchases and licences for some industries are documented. Other claims about new Vietnamese advertising rules circulate in creator videos; treat those as things to check, not as facts.

### Key terms used in this module

- [**advertising policy**](14-glossary.md#advertising-policy): the written rules a platform applies to every paid ad: what you may sell, what you may say, what a landing page must contain and who may advertise. On TikTok these are the TikTok Advertising Policies, with separate pages for creatives, industries and ad products. [M]
- [**ad review**](14-glossary.md#ad-review): the automatic and human check of an ad against the advertising policy, run before the ad can deliver. New ads are reviewed after setup, and an approved ad can be re-reviewed later. [M]
- [**account review**](14-glossary.md#account-review): the check of the advertiser's business that must pass before the account may publish ads. [M]
- [**ad account health**](14-glossary.md#ad-account-health): a status in Ads Manager (Good, Attention needed, Poor) that summarises how well an account follows policy and how customers react to its ads; it refreshes once a day. [M]
- [**appeal**](14-glossary.md#appeal): a request that TikTok re-examine a decision it made against your ad or account, for example through One Click Appeal or an Advertiser Support ticket. [M]
- [**deceptive practice**](14-glossary.md#deceptive-practice): advertising that gives people a false or incomplete picture of what they will get, such as misleading claims, hidden costs or missing risk. [M]
- [**prohibited**](14-glossary.md#prohibited): an ad for the product or service cannot run. [I]
- [**restricted**](14-glossary.md#restricted): the ad can run only when conditions are met, such as a licence, an age limit, a market list or a Sales Representative's approval. Not the same as the "Restricted" status on an account, which is a penalty. [I]
- [**landing page**](14-glossary.md#landing-page): the web page a user reaches after tapping the ad; it is reviewed together with the ad and must work, match the ad and carry required information. [M]
- [**over-the-counter (OTC) medicines**](14-glossary.md#over-the-counter-otc-medicines): medicines sold without a doctor's prescription; ads for them are allowed only where market requirements are met. [M]
- [**HFSS**](14-glossary.md#hfss): food high in fat, salt or sugar, a category regulated and age-restricted in some markets. [M]
- [**Branded Content**](14-glossary.md#branded-content): a creator's post that promotes a brand and is paid for or sponsored by it; it has its own policy and market lists, separate from paid ads. [M]
- [**Promote**](14-glossary.md#promote): the simplified way to pay to boost a video from inside the TikTok app, with its own contract terms that win over the general policies for Promote. [M]
- [**Spark Ad**](14-glossary.md#spark-ads): an ad that boosts an existing organic post; the display-name consistency rule does not apply to it. [I]
- [**Ad Credits**](14-glossary.md#ad-credits): promotional balance in an Ads Manager account, applied to advertising spend before other payment, with an expiry date, no cash value and no transfer. [M]
- [**GMV Pay**](14-glossary.md#gmv-pay): a Promote payment method that takes the cost of orders from TikTok Shop sales (GMV is gross merchandise value, the total value of goods sold). [M]
- [**TikTok Pixel**](14-glossary.md#tiktok-pixel): a snippet of code on a website that reports visitor actions to TikTok. [M]
- [**Events API**](14-glossary.md#events-api): the server-to-server way of sending the same kind of events to TikTok; both it and the Pixel can carry prohibited data by accident. [M]
- [**Instant Form**](14-glossary.md#instant-form): the in-app lead form viewers fill without leaving TikTok; it cannot be used to request sensitive information. [M]
- [**VAT**](14-glossary.md#vat): value-added tax, added to the price of goods and services at each sale; all purchases made in Vietnam carry 10% VAT on the total amount. [M]
- [**CIT**](14-glossary.md#cit): corporate income tax, a tax on a company's profit; for ads bought with a Vietnam billing country, TikTok reports and pays it with VAT under the Foreign Contractor Tax. [M]

## 2. Mechanics

### 2.1 Why policy belongs in a performance guide

#### What advertising policy is and where it sits in the workflow
An [**advertising policy**](14-glossary.md#advertising-policy) is the written set of rules a platform applies to every paid ad: what you may sell, what you may say, what a landing page (the web page a user reaches after tapping the ad) must contain, and who may advertise at all. On TikTok these rules are published as the TikTok Advertising Policies, with separate pages for creatives (the video, image and text of an ad), for individual industries and for specific ad products. The Ad Creatives rules apply to all of TikTok's paid advertising products [M]. Destination links (the URL an ad sends people to) must follow TikTok's Business Product Data Terms and the Advertising Policies [M]. Any asset you import from elsewhere, for example from a Meta ad account, must be one you have the rights to use and must itself comply with the Advertising Policies [M].

Policy belongs in a performance guide because it sits upstream of every performance lever. [**Ad review**](14-glossary.md#ad-review) is the check TikTok runs on an ad before it can deliver. Until an ad passes, none of the targeting, bidding or budget choices you made produce any impressions. [I] A rejected creative, a suspended account or a product that is simply not allowed in your market therefore costs more than a weak click-through rate: it stops delivery altogether. [I] Under-18 restrictions are one example of policy changing results directly: TikTok states they may reduce campaign reach or performance [M].

Three points about how far the written rules go:
- The best-practice list in the review checklist is not a full list of reasons an ad may be disapproved [M].
- The industry handbooks are introductions only and do not replace the full Advertising Guidelines [M]. The Korea industry guide describes itself as helpful tips that do not represent TikTok's full policies [M].
- Branded Content (a creator's post that promotes a brand) has its own policy. Content barred from Branded Content can still be allowed in paid ads, so the Advertising Policies must be checked separately [M].

Sources: F6, F7, F10, F18, F23, F40, F42, F46

#### How ad review works
Ad review is the automatic and human checking of an ad against the advertising policy. The help pages say the process in detail as follows.

| Question | What the help pages say |
|---|---|
| When does it start? | New ads are reviewed automatically after setup [M]. |
| How long does it take? | About 24 hours; most ads are reviewed within 24 hours and some take longer [M]. |
| What triggers a new review? | Editing an ad group's targeting location, or saving or editing an ad's creative [M]. A save of edits to a rejected ad also resubmits it [M]. |
| Which changes trigger it? | Only changes to previously approved ads or ad groups trigger a new review [M]. |
| What happens to a group? | An ad group is rejected if any ad inside it violates policy [M]. |
| Extra checks | Videos with product links go through an additional review before the products are approved [M]. After approval, the product link appears above the username on the video [M]. |
| Where do I see the result? | Rejection details are under Notifications and appear in the Ad Group as suggestions [M]. |

A hierarchy note, because the table uses it: in Ads Manager (the web tool where advertisers build and manage campaigns) a campaign holds ad groups, and an ad group holds ads. [I] The "any ad rejects the group" rule means one bad creative can block good creatives that sit beside it. [I]

Approval is not permanent. An approved ad can be sent for re-review, for example after users hide, block or report it [M]. If re-review finds a violation, the ad is suspended and the advertiser is notified [M]. All commercial content and paid ads are reviewed by TikTok before they go live [M].

Sources: F11, F12, F13, F14, F15, F16, F19, F20, F68, F69, F85, F146, F170

#### Advertisers and formats that need approval before they start
Some advertisers and formats cannot simply be set up self-serve:

- Government organizations may advertise only in limited circumstances, by working with a TikTok Sales Representative, and their content must follow the Advertising Policies and Community Guidelines [M].
- Non-governmental organizations (NGOs) and non-profit organizations (NPOs) may advertise only in limited circumstances and only after an approval process, working with a Sales Representative [M]. Eligibility differs by market, so the market-specific page for the target market must be checked [M]. A page titled August 2026 adds that NGO ads may be allowed only with strict compliance with the policies and local registration or certification requirements [M].
- Out of Phone (OOP) creatives (advertising placed outside the TikTok app) must follow the Community Guidelines and advertising policies, and the concept and final assets need approval from two internal teams (GM&LP and Ad Policy) before the campaign starts [M].
- The TikTok Industry Pilot Program has four entry steps: advertiser verification and attestation, internal risk review, final review and result; approved advertisers are then monitored continuously [M].

Sources: F8, F34, F35, F39, F43, F44, F45, F104

#### Promote and other self-serve products with their own terms
TikTok Promote is a simplified product for boosting an existing post. Its terms are a useful example of how policy binds even simple products [M]. Promote requires compliance with the Terms of Service, Community Guidelines and Advertising Policies [M]; the IP, Branded Content and Virtual Items policies also apply [M]. The terms add commercial points that matter to a buyer:

- Your bid competes with bids from other Promote users and TikTok's other advertising options [M]. TikTok does not guarantee how many people will see the ad or how many clicks it gets [M].
- You must make all legally required disclosures, and TikTok may add or change disclosures [M]. You must not release content that violates law, regulations or industry codes [M]. Nothing prohibited by the Advertising Guidelines may appear [M]. TikTok can remove or reject Promoted Content at any time [M].
- TikTok does not have to deliver the ad until it receives full payment [M]. It may stop a running campaign or reject a new one if the payment is refunded, rejected or insufficient [M].
- You can ask to pause online after launch [M]. If TikTok cannot pause when you ask, you still pay all charges for ads already served [M].
- Money handling differs. Without Ad Account Integration, unused funds from a rejected or partly fulfilled order are held by TikTok for future orders [M]. With it, unused funds go to your account balance, also shown in Ads Manager, and refunds follow the Ads Manager refund process [M].
- Tell TikTok immediately about any unauthorized or inaccurate transaction [M]. If a technical failure makes payment fail, you may ask for the transaction to be completed later [M].

Messaging Ads follow all advertising policies, and content shared in messages must be appropriate under the Ad Creative policy [M]. A rejected ad group or ad review is appealed through the One Click Appeal process [M]. Section 2.8 covers messaging and Promote in depth.

Running ads does not require an organic TikTok account (a regular profile that posts unpaid content), according to a Cafe24 integration FAQ [M]. A Shopify promotional ad credit is not given to stores whose linked Ads Manager account is in a conflicting promotion or already took part, and accounts flagged for safety irregularities may have the credit blocked [M].

Sources: F9, F61, F62, F63, F64, F65, F66, F120, F121, F122, F123, F124, F125, F126, F127, F128, F129, F160, F161, F162, F163, F164, F280

### 2.2 Ad review and common failures

#### Why ads fail: reasons the help pages list
Most failures are avoidable mechanical or consistency problems, not deep policy questions. [I] The help pages list these reasons for failing review [M]:

| Area | What fails |
|---|---|
| Text | Spelling errors or symbols in place of letters in the ad or caption (for example S@le) [M] |
| Claims | Exaggerated, overstated or misleading product performance claims [M] |
| Consistency | An ad saying "up to 50% off" while the website says "up to 30% off" [M]. Products shown in the video or images must match the ad text [M]. |
| Audio | Audio so poor it is hard to understand, and video ads with no audio [M] |
| Landing page | A website that does not work or shows a 404 page [M]. An e-commerce site with no clearly stated refund or return policy [M]. |
| Brand misuse | A false claim that a product is a TikTok Bestseller, or use of the TikTok logo [M] |
| Shock content | Suggestive or sexually provocative scenes, and gruesome or graphic images likely to shock or scare [M] |

More generally, ads should avoid misleading claims, false information and sensational or shocking content [M]. If the company website shows violent, pornographic or illegal content, the account will not pass review (see the checklist below) [M].

Common mistake: treating the list as complete. It is not [M].

Sources: F10, F24, F25, F26, F27, F28, F29, F30, F31, F32, F33, F89, F131, F132, F166

#### Account review: the check before any ad can run
[**Account review**](14-glossary.md#account-review) is the check of the advertiser's business, done before the account may publish ads. Ads cannot be published until the advertiser account is approved in account review [M]. Two items on the checklist: the business must be located in a region supported by TikTok Ads Manager, and it must be permitted to advertise its products in its market on TikTok [M]. The company website must not show violent, pornographic or illegal content [M]. For self-serve accounts, the country of registration sets which Global App Bundle locations and which TikTok Ad Network locations are available [M].

Some industries need a licence or certificate as part of this permission. The table gives the examples the help pages list; the entries differ by country and a missing country does not mean no rule applies [I].

| Market | Industry | Requirement |
|---|---|---|
| Cambodia | Cosmetics | Ministry of Health (MOH) licence [M] |
| Singapore | Cosmetics | Health Sciences Authority (HSA) licence [M] |
| Cambodia | Genetic testing | Ministry of Health registration [M] |
| Singapore | Genetic testing | HSA registration for clinical testing; none for non-clinical testing [M] |
| Thailand | Genetic testing | Registration with the Department of Health Service Support, Ministry of Health [M] |
| Cambodia | Pregnancy or ovulation test kits; menstrual or ovulation trackers and apps; oral contraceptives and morning-after pills | MOH licence or advertisement permit [M] |
| Indonesia | Pregnancy or ovulation test kits; menstrual and ovulation trackers or apps | Ministry of Trade distribution licence and Ministry of Health approval [M] |
| Cambodia | Hand sanitizer | Prior MOH permit [M] |
| Indonesia | Hand sanitizer | Ministry of Health registration [M] |
| Singapore | Hand sanitizer | HSA permit, with the permit number displayed [M] |
| Cambodia | Gynecology products listed as allowed | MOH licence or advertisement permit [M] |
| Indonesia | Cosmetic clinic | Hospital Establishment Licence from the Ministry of Health [M] |
| Philippines | Clinic or hospital cosmetic surgery | License to Operate from the HFSRB of the Department of Health [M] |
| Sri Lanka | Cosmetic clinic | Proof of approval such as from the PHSRC of the Ministry of Health [M] |
| Thailand | Pharmacy | Proof of approval such as a Pharmacy License from the Ministry of Public Health [M] |
| Bangladesh | OTC medicine, device, institution and pharmacy | Certificate from the Directorate General of Drugs Administration and/or Health Services [M] |
| Canada | Prescription medicine | Approval and certification from authorities such as Health Canada, plus an 18+ restriction [M] |
| Canada | OTC medicine and veterinary products | Necessary approval and certification, such as from Health Canada [M] |
| Israel | OTC medicine | Proof of approval such as from the Israeli Ministry of Health [M] |

For a corporation selling through TikTok Shop's Seller Center, the bank account name must match the company name [M].

No fact in the material reviewed gives a Vietnam entry for these certificate tables. Section 2.10 covers Vietnam where documented. [I]

Sources: F80, F81, F82, F87, F88, F91, F92, F93, F94, F95, F96, F97, F98, F99, F100, F101, F102, F103, F106, F107, F108, F109, F110, F111, F112, F113, F114, F115, F131

#### Ad account health
[**Ad account health**](14-glossary.md#ad-account-health) is a status that Ads Manager shows for an account, summarising how well the account follows policy and how customers react to its ads. It refreshes once a day based on account performance [M].

| Overall status | Meaning |
|---|---|
| Good | Complies with policies; no action needed [M] |
| Attention needed | Must be fixed to comply with policies [M] |
| Poor | Suspended; cannot run ads [M] |

Further detail:
- At ad group level, Attention Needed means one or more ad groups violated policy and must be fixed to avoid restrictions or suspension [M].
- A customer-feedback status of Poor means suspension because of significant negative feedback [M].
- Some improvement tasks have a deadline, and Ads Manager shows the remaining time [M].
- A jump straight from Good to Poor can signal unpaid payment issues or other account risks [M].
- A suspended account may lose access to funds subject to the Refund Policy [M].

Decision it drives: treat Attention needed as a deadline, not a notice. Because the status refreshes daily, a fix made today may not show until the next refresh. [I]

Sources: F1, F2, F3, F4, F5, F72, F73, F74, F75, F76

#### Ad review: timing, checklist and account warnings
- **Review time.** Most ads are reviewed within 24 hours, but some take longer. [M] The advertiser gets a notification once an ad is approved and published. [M]
- **Video length.** A video ad must be between 5 seconds and 10 minutes long. Ads shorter than 5 seconds or longer than 10 minutes will not be approved. [M]
- **What the review checklist asks for.** Media must meet the image and video specifications, and video ads need clear audio. [M] The creative and the ad copy must be in a language accepted in the target location. [M] An ad must not tell viewers to take an action the app does not support, for example "swipe up" or showing a mouse cursor, because the viewer cannot do it. [M]
- **Responsibility.** Advertisers are responsible for their own ads. [M] TikTok may also revoke participation in, or end, alpha or beta tests (early-access trials of a feature) at any time. [M]
- **Warnings and appeals.** In the account warning notices, the view of warned campaigns may include ad groups that have since been deleted. [M] If an ad group in a warning was flagged by mistake, the advertiser can appeal through the TikTok sales representative or on their own. [M]
- **Where to get help.** The "?" icon in the bottom-right corner of Ads Manager opens the help options. [M]

#### Ad account health: customer feedback
Ad account health includes a customer-feedback signal: buyers of an advertised product can rate their experience. [M] The platform's own pages disagree on the scale. The Ad After Conversion Experience: Customer Review Guidelines page (July 2025) says sampled customers give a 1 to 5 star rating, 1 being Poor and 5 being Perfect. The About Ad Account Health in TikTok Ads Manager page (November 2026) says buyers rate on a 0 to 5 scale. [M] The 1 to 5 star version is the better documented; treat the 0 to 5 wording as unreconciled.

| Status | Meaning |
|---|---|
| Good | Feedback is positive and no action is needed. [M] |
| Attention needed | The ads have received complaints and low ratings. [M] |

Sources: F949, F950, F951, F959, F960, F962, F963, F964, F965, F956, F957, F958, F974, F975

#### Warnings, suspension and appeals
Suspension has two paths. Continued policy violations may lead to suspension [M], but some violations can cause immediate suspension with no prior warning [M]. You can get more than one suspension warning in a day for repeated violations [M]. After a warning, review the violations listed on the campaign page in Ads Manager [M]. A valid intellectual property report can lead to temporary or permanent suspension depending on severity [M].

An [**appeal**](14-glossary.md#appeal) is a request to reverse a review decision. The routes in the help pages:

1. Fixable rejections are shown in the Ad Group in Ads Manager; edit the ad and save, which resubmits it [M].
2. If an ad cannot be edited, or you believe it was rejected by mistake, request a review through Advertiser Support [M]. A re-review can also be requested with an Advertiser Support ticket [M].
3. A rejected ad group or ad review can be appealed through One Click Appeal [M].

These three routes are for rejected ads and ad groups. A suspended account uses a different route: Submit Appeal in Account health, Suspension Details inside Ads Manager, available to all advertisers (June 2026 help page) [M]; an older help page (April 2025) describes a ticket route through Ad Assistant, Submit ticket, Account/Ad Review, Account Suspension Appeal [M]. A suspended account cannot submit One Click Appeals until the suspension is lifted [M]. Module 25 section 2.8 has the full steps and the deadlines. The June 2026 route is the current one for ads policy suspensions; the ticket route is older wording. [I]

Sources: F36, F37, F38, F83, F84, F85, F86, F90, F119, F120, F1136, F1137, F1138, F1139

### 2.3 Deceptive practices, IP and misleading content

#### Deceptive practices policy
A [**deceptive practice**](14-glossary.md#deceptive-practice) is advertising that gives people a false or incomplete picture of what they will get. The policy bans:

| Banned | Detail |
|---|---|
| Deceptive claims | Deceptive, false or misleading claims and unrealistic expectations about a product or service [M] |
| Hidden costs | Omitted fee or tariff information [M] |
| Harmful business models | Listed as not allowed [M] |
| Missing risk | Ads that do not mention risk associated with a product or service are misleading [M] |
| Mass duplication | A high volume of identical or similar content across one or more accounts [M] |
| False offers | Ads that mislead the audience with false offers (stated in the gambling policy) [M] |
| Unlawful activity | Circumventing access restrictions, identity theft, document falsification and misleading claims [M] |
| Counterfeit money | Ads for counterfeit currency or the means to make or distribute it [M] |
| Legal-adjacent | Legal ads must not promote illegal, deceptive or unethical behavior [M] |

Sector examples: in Australia, therapeutic goods advertising must be accurate, balanced, not misleading and contain only substantiated information [M]; Australian testimonials need proof that the giver's identity and product use were verified [M]. Cosmetics and beauty ads must not promise permanent changes to the human body or exaggerate a product's effect [M]; Bangladesh states the exaggeration rule explicitly [M]. Alcohol ads cannot imply that alcohol improves health, attractiveness or social success [M].

Sources: F52, F53, F54, F55, F130, F136, F137, F138, F139, F140, F142, F151, F156, F228

#### Intellectual property and misuse of identity
Intellectual property (IP) rules protect owners of copyrights, trademarks and brands. Ads that infringe IP, including copyright, trademark and counterfeit goods, are not allowed [M]. Ad content and landing pages may not display or promote counterfeit products [M]; promoting or selling counterfeits, replicas or pirated digital products without authorization is prohibited [M]. Ads may not imply sponsorship or endorsement by TikTok or ByteDance without permission [M]. A person's image or content cannot be used in ads without their permission [M]. Insulting words, actions or gestures are not allowed in media and entertainment ad content [M].

Enforcement mechanism: advertiser accounts are suspended for detected counterfeit, trademark or copyright violations [M], and advertisers are notified when an ad is removed after an IP report [M]. IP owners report through an online webform. A report is rejected if TikTok cannot locate the ad from the information given [M], and also if it concerns user content or TikTok Shop content instead of paid ads (use the right channel) [M]. After a rejection, a new report can use the same webform [M].

Event rules show IP policy in practice. The 2022 International Football Championship event handbook barred counterfeit or unauthorized replicas and infringing use of official brands unless the advertiser was a sponsor or partner [M]. The material reviewed does not say whether that handbook still applies [I].

Sources: F116, F117, F118, F134, F135, F144, F145, F147, F148, F149, F153, F214, F263

#### Intellectual property reports
Intellectual property (IP) means creations the law protects, such as brands and music. Third-party brands may not appear in ads without authorization. [M] To report an ad that infringes IP, the reporter files the online webform. Finding the ad in the Ad Library (the public archive of ads) does not replace filing that report. [M] The webform accepts one URL per report at present. [M] For a complete, valid and clear-cut report, TikTok usually removes the ad within 2 working days. [M] The advertiser may appeal a removal by following the guidance in the removal notification. [M]

Sources: F1075, F1076, F1077, F1078, F1079

#### Services and content whose rules vary by market
The "Other products and services" policy sets different answers by market. The help pages name only the first and last market of each list, so the middle is unknown here.

| Category | Rule |
|---|---|
| Accounting and taxation | Not allowed in the listed markets, from Albania to Ukraine [M] |
| Law firms | Not allowed in the listed markets, from Albania to Uganda [M] |
| Chemical fertilizer and pesticide | Allowed in listed markets from Bahrain to United Arab Emirates [M]; not allowed in markets including Australia, Canada, United States and United Kingdom [M] |
| VPN services | Not allowed in listed markets including Russia, Brunei, Ethiopia, Libya and Mali [M]; allowed in other listed markets only if requirements are met [M]; never allowed if used for copyright infringement, dishonest behavior or bypassing subscription walls [M] |

Sources: F150, F152, F154, F155, F157, F158, F159

#### Hypothesis-grade point on fake interface elements
See the hypotheses table below for a video claim on fake close buttons in pop-up ads.

Sources: F165

### 2.4 Prohibited products and services

#### Prohibited, restricted and allowed
[**Prohibited**](14-glossary.md#prohibited) means an ad for the product or service cannot run. [**Restricted**](14-glossary.md#restricted) means it can run only when conditions are met, such as a licence, an age limit, a market list or a Sales Representative's approval. [I] Some products are prohibited in all markets, and each country or region has its own prohibited or restricted list [M]. Some regions add age limits [M]. A disclaimer does not rescue a prohibited category: if alcohol promotion is prohibited in your market, you cannot advertise alcohol even with a disclaimer [M]. Decision: check the product against the policy for your market before building creatives. [I]

Sources: F167, F168, F169

#### Dangerous and unlawful products
| Category | Rule |
|---|---|
| Recreational, homeopathy, enhancement, performance or weight-loss drugs | Not allowed [M] |
| Dangerous weapons, ammunition, explosives | Not displayed or promoted in real-life use [M]; general-use devices without special police or military modification, such as body cameras, may be allowed [M] |
| Tobacco, nicotine, related products | Not shown, promoted or sold [M]; products promoted without any tobacco or nicotine use, such as a lighter with no mention of smoking, may be allowed with age restrictions [M] |
| Background-check products | Those revealing criminal, driving, education or employment history are not allowed [M] |
| Hemp and CBD | Topical hemp-oil products and CBD cosmetics may be allowed in some markets with extra restrictions [M]; ingestible hemp is not allowed [M]; hemp cannot be bought self-serve and needs a Sales Representative [M]. In the United States only topical hemp products with less than 0.3% THC are allowed [M], and ads must follow local law including regional bans [M]. |

Sources: F48, F143, F224, F225, F226, F227, F229, F255, F256, F257, F262

#### Financial services
The financial services policy covers banking, insurance, trusts, securities, leases, payments, investments and debt relief [M].

| Topic | Rule |
|---|---|
| Not allowed (market not named) | Multi-level marketing, peer-to-peer services, penny auctions, pyramid schemes and virtual currencies such as Bitcoin and Ethereum [M]; loans, credit cards and cryptocurrency are given as examples of financial products not allowed [M] |
| Crypto exchanges and custodial wallets | May be allowed only if licensed by local and regional authorities and permitted by TikTok through an application via a Sales Representative [M]; NFT ads need the same permission route [M]. NFT ads must not present NFTs as investments or guarantee returns [M]. Romania uses the same permission route [M]. |
| Algeria | May be allowed only if the advertiser follows laws, is licensed by regional authorities and limits to viewers aged 18 and older [M]; crypto, crypto trading platforms and advisory not allowed [M] |
| Austria, Bulgaria, Greece, Hungary, Cyprus, Czech Republic, Croatia group | High-risk investments such as forex trading and binary options not allowed in Austria, Bulgaria, Greece and Hungary [M]; also land banking in Cyprus, the Czech Republic and the Croatia group (binary options and land banking there) [M] |
| Cambodia | Allowed with no restrictions [M] |
| Indonesia | Consumer banking and credit only if registered with Bank Indonesia or OJK [M]; internet banking needs an OJK licence or Bappebti certificate for investment apps [M] |
| Japan | Crypto trading and advisory must be authorized by the Japanese FSA [M]; overseas institutions serving Japan, and gold and futures trading, not allowed [M] |
| Kazakhstan | Banking only if registered at the national financial-market agency [M] |
| Malaysia | Investment services only if registered with the Central Bank of Malaysia, the Securities Commission or a financial regulator elsewhere [M]; banking needs an FSA or IFSA licence [M]; internet banking needs FSA or IFSA or a place on the Securities Commission list [M] |
| Singapore | Banking needs a Capital Markets Services (CMS) licence [M] |
| Thailand | Internet banking needs a Bank of Thailand or SEC licence [M] |
| South Korea | Accounting and taxation ads prohibited [M] |

Certain debt-related services are allowed with restrictions in Denmark, Finland, France, Germany, Italy, Norway, Spain, Sweden and the United Kingdom [M]. Finance ads (credit lines, digital currency trading, stock trading, MLM, debt consolidation, cash advances, buy now pay later) are only allowed for adults [M].

Sources: F49, F50, F51, F197, F198, F199, F204, F205, F206, F216, F230, F231, F232, F233, F234, F235, F236, F237, F238, F239, F240, F241, F242, F243, F244, F245, F246, F247, F264

#### Financial services: disclosure, NFT and P2P rules
- In Canada and the United States, financial ads must meet disclosure requirements, and evidence of regulator and third-party accreditations or certifications may be required. [M]
- In Canada and the United States, NFT (non-fungible token) ads must not imply that NFTs are an investment or can be traded in the market. [M]
- In South Korea, peer-to-peer (P2P) investment ads must show the highest annual rate in the ad itself. [M]

Sources: F1039, F1040, F1041

#### Gambling, games and prediction markets
Gambling ads require passing TikTok's certification process [M] and are allowed only in specified markets where gambling is legal and all local certifications are met [M], and only if they comply with local law or are lawful in the delivery market [M]. They must include clear risk warnings and legally mandated disclaimers [M], and where possible link to addiction help [M]. Unlicensed or illegal gambling is not allowed [M]. Ads may not feature or appeal to young people [M] and may not target audiences below the legal gambling age [M]. Requirements may change and other restrictions may apply [M].

Prediction markets are available only in markets on a published list; other markets are currently not eligible [M]. Advertisers must apply via a Sales Representative [M]. Platforms that call users placing bets or use gambling terminology, and odds-based or sportsbook-style products, are not allowed as prediction markets [M].

Sources: F58, F59, F141, F217, F248, F249, F250, F251, F252, F253, F254, F274, F275

#### Alcohol
Alcohol advertising, promotion, sale or branding must meet the listed requirements plus market-specific ones [M]. Ads may not target people below the legal drinking age [M]. Sale and delivery services are not allowed unless the market's requirements allow them [M]. An update page titled June 2026 says alcohol ads in Cyprus and Luxembourg may be allowed only with strict compliance [M].

Sources: F47, F67, F215, F223

#### Alcohol, drugs and weight management: further rules
- **Alcohol licences.** Advertisers must obtain and submit all licences needed from the authorised regulators, or be established as lawful in each target market. [M] Alcohol ads may not mention, show or encourage irresponsible drinking. [M] In Cyprus and Luxembourg, alcohol advertisers must work with a TikTok sales representative to get eligibility and permission (policy update of June 2026). [M] An event handbook for a 2022 football championship states that alcohol promotion was not authorised in Argentina, Chile, Colombia, Ecuador, Mexico, Uruguay and Peru. [M]
- **Drugs.** Ads may not depict drug use, drug abuse or prescription drug abuse. [M]
- **Weight management (May 2026 update).** A second change in the weight-management and body-image policy applies to a list of markets where only weight-loss surgery and meal-replacement ads are allowed. [M] The page excerpt available here does not list those markets (see "What is not known").
- **Other products.** Jump scares and horror or supernatural visuals may appear in ad creatives only after the first 6 seconds. [M] Real estate advertisers must follow the relevant laws and be registered and licensed with regional authorities. [M] Prediction market ads (ads for platforms where people take positions on the outcome of future events) must be age-targeted to the appropriate audience and must carry the required disclosures, including disclaimers. [M]
- **HFSS food and drink.** HFSS means high in fat, salt or sugar, a food category regulated in some markets. For auction ads (ads sold by real-time bidding), the advertiser can declare HFSS status when uploading a new ad group. For reservation ads (booked in advance through a representative), HFSS status is disclosed through the TikTok representative. [M] When uploading an ad group, advertisers must also attest compliance with the Less Healthy Food Regulations 2024. [M]

Sources: F1037, F1038, F1130, F1131, F1012, F1132, F1080, F1081, F1085, F1086, F1082, F1083, F1084

#### Minors and body image
TikTok does not allow advertising material that might endanger the health or safety of minors [M]. Dating apps, chat rooms and fictional content with adult scenes go only to adults [M]. Film, TV and gaming products with excessive violence, torture or horror can only target adults [M]. Using a minor's image to advertise AI photo-generation features is prohibited [M]. Weight-loss, weight-gain and muscle-gain product ads, including gyms with such claims, are not permitted [M]; content harmful to body image or well-being is not allowed [M].

Sources: F105, F218, F219, F220, F221, F222

#### Other restricted or prohibited services
| Category | Rule |
|---|---|
| Films, TV, games | Age targeting must match local age certification [M]; any mention or clip is not allowed in some listed markets regardless of rating [M] |
| Real estate | Allowed only if requirements are met [M]; not allowed in Cyprus or South Africa for real estate service and investment franchise ads [M]; not allowed in listed markets from Albania to Uganda [M] |
| HFSS food (high in fat, salt, sugar) | Not allowed in listed markets from Albania to Uganda [M] |
| Horoscope and fortune telling | Allowed in South Korea [M]; not allowed in markets including Iraq, Saudi Arabia, Turkey and United Arab Emirates [M] |
| Health products, baby food | Paraguay: no ads for complementary nutrition for babies under 24 months [M]. Sri Lanka: contraceptives need NMRA approval, other gynecology and andrology products not allowed [M]. Belgium and Estonia: OTC and veterinary medicines only with approval, certification and 18+ [M] |
| Southeast Asia | Covid-19 tests prohibited in Cambodia [M]; Cambodia gynecology and andrology products not listed are prohibited [M]; oral contraceptive and morning-after pill ads prohibited in Malaysia [M]; Philippine fertilizer and pesticide ads also need an FPA licence [M] |
| Baby milk and food | Prohibited by age: 12 months or under in Cambodia, Indonesia and Taiwan; 36 months in Malaysia; 24 months in the Philippines; 6 months in Singapore [M]. Thailand needs an FDA licence and prohibits 12 months or under [M]. Taiwan: other certificates come from a Sales Representative [M]. |
| Other | Promotion of unsuitable, illegal or Community Guidelines-violating services is not allowed [M]; legal ads may not relate to prohibited or restricted industries [M], nor may legal consultation be offered for them [M] |

Sources: F56, F57, F91, F200, F201, F202, F203, F207, F208, F209, F210, F211, F212, F213, F258, F259, F260, F261, F265, F266, F267, F268, F269, F270, F271, F272, F273

#### Political content
Merchandise featuring prohibited individuals, entities or content, including campaign slogans, symbols or logos, is not allowed [M]. Anyone acting for a prohibited advertiser is also prohibited [M]. Messaging Ads may not promote products prohibited by the Industry Entry policy, which strictly prohibits categories such as political content and dangerous products [M]. Under a June 2026 political advertising update, landing pages may reference otherwise prohibited content, entities or individuals if their primary focus is not prohibited [M]. Section 2.6 covers politics in full.

Sources: F276, F277, F278, F279, F281

#### Branded Content prohibitions
Branded Content has its own market lists, which are separate from paid ad rules [M]. TikTok blocks prohibited Branded Content from the relevant markets or audiences [M]. A summary table follows.

| Market | Prohibited in Branded Content |
|---|---|
| EEA, Switzerland, UK | Infant food, cosmetic clinics and surgery, cosmetics with medicinal claims [M] |
| UK, Portugal, Norway, Ireland | HFSS food and drinks [M] |
| All markets covered by the rule | Ingestible fat-burning or weight products (pills, appetite suppressants, detox teas) [M]; weight-loss or fasting products and services, waist trainers, sculpting products, weight-loss injections or surgery [M] |
| Latin America | The weight-loss and body-sculpting list above [M] |
| Belarus | Plastic surgery, tattoo services, laser hair removal in professional places [M] |
| Kazakhstan | Skincare and cosmetics including perfumes, teeth whitening, hair colour or perming, hair removal and tanning [M] |
| Canada and US | Alcoholic beverages, clubs, subscriptions, making kits and alcohol-sponsored events [M]; also alcohol-free alternatives and soft drinks presented as mixers [M]; credit repair, BNPL, investment, trading, crypto, NFT, MLM, pyramid schemes [M]; shapewear [M]. Some may be allowed in regular ads with targeting limits [M]. |
| South Africa | Real estate services and investment franchises [M] |
| Korea and Taiwan | Films, TV and games rated 18+ only [M] |
| Japan, Australia, New Zealand | All gambling [M] |
| Japan | Nightclub, brothel and adult entertainment services; 18+ adult-content titles [M] |
| Bangladesh | Pork products and energy drinks [M] |
| New Zealand | Skincare and cosmetics incl. permanent makeup [M] |
| Australia and New Zealand | Alcohol beverages and branding and alcohol-free drinks from alcohol brands [M]; debit and credit cards, bank accounts, insurance, crypto, forex, BNPL, loans, no exception listed [M]; films, TV and games [M] |

Branded Content for movies, TV shows or games must show the title's age rating [M]. Content for products aimed at minors must not speak directly to minors or look overly childish [M].

Sources: F171, F172, F173, F174, F175, F176, F177, F178, F179, F180, F181, F182, F183, F184, F185, F186, F187, F188, F189, F190, F191, F192, F193, F194, F195, F196

### 2.5 Restricted industries: healthcare and pharmaceuticals

Healthcare is the largest single block of TikTok's advertising rules. The reason is simple: a wrong claim about a medicine, a medical device or a clinic can hurt a person, and each country regulates these products differently. So the platform does not publish one global healthcare rule. It publishes a policy that says "follow the law of each market" and then lists, market by market, what extra proof or audience limit it asks for. This section explains how to read that policy, then lists the rules by sub-category.

#### How the healthcare policy is built

The healthcare and pharmaceuticals policy says that products and services in this area must comply with the laws and regulations of each market where they are advertised [M]. It splits the area into two groups: some healthcare content is banned from advertising entirely, and other content is allowed only with restrictions [M]. For OTC medicines ([**over-the-counter (OTC) medicines**](14-glossary.md#over-the-counter-otc-medicines): medicines sold without a doctor's prescription), medical institutions and pharmacies, the platform says they may be advertised only if the market-specific requirements are met [M].

Three kinds of requirement recur in the market lists. Knowing them lets you read any row quickly [I]:

1. **Proof of approval or certification.** The advertiser shows a licence, registration or certificate from a named local regulator (for example a Ministry of Health or a food-and-drug authority) [M].
2. **An audience limit.** The ad must be restricted to users of a minimum age, usually 18, sometimes 25 [M].
3. **A content limit.** For example no medical claims, no before-and-after comparisons, no sexualised treatment of a product [M].

Several markets simply tell advertisers to contact a TikTok Sales Representative (a person at TikTok who handles the advertiser's account) for details on restricted categories [M]. The platform may also invite advertisers to alpha and beta tests (early trials of a new programme) in industries that are otherwise prohibited or restricted [M]. Which industries qualify for such programmes is told by a Sales Representative, not published [M]. Advertisers must in addition follow the laws and advertising codes of each region they target, for example the UK CAP Non-broadcast Code [M].

A common mistake is to confuse two meanings of "restricted". In this policy a restricted category is an industry that may run only if conditions are met. Separately, in the account health screen of Ads Manager, "Restricted" is a status on the whole account or on one ad group, meaning some features are blocked because of persistent violations [M]. They are different things: the first is a rule about the product, the second is a penalty on the account.

Sources: F282, F283, F285, F288, F289, F349, F378, F379, F436, F500

#### Age limits on healthcare and related ads

A restricted age audience means the ad is delivered only to users at or above a stated age. Two general rules sit above the market lists. First, permitted medical clinic, medical procedure, vitamin, OTC and prescription medication ads can only be targeted at adults [M]. Second, nutrition apps and supplements such as protein powder, when they make no weight-loss or muscle-gain claims, must also target adults [M]. When you advertise an age-restricted product or service, some targeting settings may be unavailable [M]. Part of 2.7 lists where age-targeting restrictions are published.

Most healthcare rows below say 18 or older. Exceptions are higher: prescription medicine ads in New Zealand must be restricted to users aged 25 or older, and CBD product ads in the United States likewise to audiences aged 25 or older [M].

Sources: F290, F347, F348, F432, F455

#### Over-the-counter medicines

The table shows what each listed market asks for OTC medicine ads. A market that is absent from the table is not necessarily free of rules; the platform's snippet simply does not list it [I].

| Market | Requirement stated | 
|---|---|
| Argentina, Chile, Colombia, Ecuador, Peru | Restricted to users aged 18 or older [M] |
| Azerbaijan | Registered with local regulators such as the Ministry of Health [M] |
| Belarus | Approval and certification from authorities such as the Ministry of Health [M] |
| Brazil | Proof of approval from local authorities such as ANVISA [M] |
| Cambodia | Proof of approval and certification from local authorities such as the Ministry of Health, plus an 18+ restriction [M] |
| Croatia, Latvia, Lithuania, Serbia, Slovakia | Restricted to users aged 18 or older [M] |
| Japan | Proof of approval and certification must be shown in the ad content and on landing pages [M] |
| Kazakhstan | Approval from the Committee for Quality Control and Safety of Goods and Services [M] |
| South Korea | Proof of approval and certification, such as from the Ministry of Food and Drug Safety, and an 18+ restriction [M] |
| Sri Lanka | May be allowed under listed requirements, which the page marks as subject to change [M] |
| Thailand | Registration with the appropriate regulators, such as an FDA licence, and an 18+ restriction [M] |
| Ukraine | Restricted to audiences aged 18 or older [M] |
| United States | Certifications from local regulators may be required [M] |

Sources: F379, F380, F391, F398, F403, F405, F412, F429, F442, F444, F447, F452, F454, F603

#### Prescription medicines

Prescription drugs may be allowed in select markets only if approved by the regional regulating authority, free of misleading claims, and restricted to viewers aged 18 and older [M]. Two market rows refine this. In the United States, prescription medicine ads may be allowed with proof of approval and certification such as from the FDA, and must be restricted to audiences aged 18 or older [M]. In New Zealand the age floor is 25 [M]. The platform's Branded Content rules are stricter in North America and are covered further below: there, pharmaceutical and healthcare products, including prescription drugs, are prohibited in Branded Content [M].

A common mistake is to treat "ads" and "Branded Content" as one thing. Branded Content ([**Branded Content**](14-glossary.md#branded-content): a creator's post that promotes a brand and is paid for or sponsored by it) has its own policy with its own market lists, so a product allowed in an ad can still be banned in creator content [I].

Sources: F303, F352, F432, F453

#### Medical devices and medical masks

A medical device is an instrument, test or appliance used for a health purpose [I]. The market rows ask for proof of approval, often with an age limit:

| Market | Requirement stated |
|---|---|
| Argentina, Chile, Colombia, Ecuador, Peru | Approval and certification, plus an 18+ restriction [M] |
| Austria | CE or UKCA marking, plus approval, certification and an 18+ restriction [M] |
| Belgium, Estonia | Registered with the local regulating authorities, and must bear the CE or UKCA marking [M] |
| Brazil | Proof of approval from local authorities such as ANVISA [M] |
| Cambodia | Proof of approval and certification, plus an 18+ restriction [M] |
| Canada | Must follow local laws and certifications may be required; devices whose results need professional interpretation, such as hormone panel tests, are not allowed [M] |
| Croatia, Latvia, Lithuania, Serbia, Slovakia | Restricted to users aged 18 or older [M] |
| Indonesia | Proof of approval and certification, such as a licence from the Ministry of Health Directorate General of Pharmaceuticals and Medical Devices [M] |
| Malaysia | Proof of approval, such as a Medical Device Authority (MDA) licence [M] |
| New Zealand | Registered in the WAND database [M] |
| Philippines | Proof of approval, such as a Certificate of Medical Device Listing from CDRRHR [M] |
| Singapore | Proof of approval and certification, such as a PHMCA licence, and an 18+ restriction [M] |
| South Korea | MFDS certification [M] |
| Turkey | Restricted to audiences aged 18 or older [M] |
| Ukraine | Restricted to audiences aged 18 or older [M] |
| United States | Certifications from local regulators may be required [M] |
| Vietnam | Proof of approval and certification, such as a Ministry of Health medical device licence, and an 18+ restriction [M] |

CE and UKCA are product-conformity markings used in Europe and the United Kingdom; the platform's page names them but does not explain them [M]. For medical masks, a separate certificate page lists three markets: in Malaysia the device must be registered and the ad approved by the Authority; in the Philippines the mask needs FDA market authorization, which only licensed entities can obtain; and in Taiwan the mask needs FDA approval and a deliberation number in the ad creative [M].

Sources: F339, F340, F341, F342, F343, F344, F345, F381, F388, F399, F400, F403, F405, F408, F409, F412, F422, F430, F433, F435, F438, F449, F452, F454, F456

#### Medical institutions, clinics and cosmetic surgery

A medical institution here means a hospital or clinic; a cosmetic clinic offers appearance-changing medical procedures [I]. The rules differ sharply by market.

| Market | Requirement stated |
|---|---|
| Argentina, Chile, Colombia, Ecuador, Peru | Cosmetic clinic ads may run only if restricted to users aged 18 or older; plastic surgery ads are not allowed [M] |
| Australia | Cosmetic clinic ads are not allowed; medical institution ads need an 18+ restriction [M] |
| Belarus | Cosmetic clinics must not promote procedures with the same effect as botox, facelifts or plastic surgery [M] |
| Bolivia | Plastic surgery ads are not allowed under medical institutions [M] |
| Cambodia | Medical institution ads need a Ministry of Health licence; some cosmetic surgeries are not allowed (the page snippet does not name them); weight loss surgery ads are allowed only after working with a TikTok sales representative for eligibility and permission [M] |
| Canada | Cosmetic surgery ads must be restricted to audiences aged 18 or older; buying or selling donor sperm or ova is not allowed in medical institution ads [M] |
| Croatia, Latvia, Lithuania, Serbia, Slovakia | Cosmetic clinic and institution ads restricted to users aged 18 or older [M] |
| Cyprus | Medical institution ads registered with local authorities; non-invasive cosmetic treatment ads only if restricted to 18+; Botox is named as a not-allowed aesthetic treatment [M] |
| Czech/European group | Non-invasive cosmetic treatment ads restricted to users aged 18 or older [M] |
| France | Non-invasive cosmetic treatment ads need an 18+ restriction [M] |
| Indonesia | Medical institution ads need Ministry of Health registration and a hospital establishment licence [M] |
| Kazakhstan | Cosmetic clinic ads need approval from the Committee for Quality Control and Safety of Goods and Services; procedures with the same effect as Botox, facelifts or plastic surgery are not allowed [M] |
| Malaysia | Cosmetic clinic, cosmetic surgery and medical institution ads need proof of approval such as a PHFSA licence [M] |
| Philippines | Medical institution ads need a Department of Health licence [M] |
| Singapore | Medical institution ads need a PHMCA licence; cosmetic surgery ads need approval such as an HCSA licence and an 18+ restriction [M] |
| South Korea | Cosmetic clinic ads must include medical deliberation numbers issued by KMA in the ad content [M] |
| Taiwan | Cosmetic clinic ads need approval such as from MOHWC and an 18+ restriction; medical institution advertisers contact a TikTok Sales Representative for certificate requirements [M] |
| Thailand | Medical institution ads need pre-approval from the Department of Health Service Support; cosmetic clinic and cosmetic surgery ads need approval such as from DoHSS and an 18+ restriction [M] |
| Turkey | Medical institution ads need approval and certification from the local Ministry of Health [M] |
| United States | Certifications from local regulators may be required [M] |

One page also says that invasive cosmetic procedures such as rhinoplasty, fillers and microdermabrasion are not allowed in "the markets listed under this heading", but the snippet does not say which markets those are [M].

For aesthetic treatments the content rules are explicit: ads must not contain misleading or exaggerated claims, unsafe or exploitative messaging, prohibited testimonials or restricted before-and-after imagery [M]. In Cyprus the policy adds harmful body-image content to that list [M].

Sources: F333, F334, F335, F336, F337, F338, F382, F383, F401, F408, F410, F411, F412, F415, F416, F417, F418, F421, F431, F439, F443, F445, F446, F448, F450, F454, F501, F505, F509, F510, F512, F513, F601, F605

#### Pharmacies and online medical services

Pharmacy ads may run only if market requirements are met [M]. Rows: Azerbaijan, Belarus and Kazakhstan require registration or approval from the health authorities [M]; Brazil requires ANVISA certification for both brick-and-mortar and online pharmacies and an 18+ restriction [M]; Cyprus requires registration with local regulating authorities [M]; Indonesia requires a Pharmacy License and a Pharmaceutical Standard Certificate from the Ministry of Health [M]; Singapore requires a PHMCA licence issued by the Ministry of Health [M]; Australia requires third-party licensing certification and may ask for proof of licensing [M]. In France pharmacy ads are not allowed [M].

Online medical consultation is treated differently by market. Austria does not allow medical services online or via apps that include remote diagnosis and treatment [M]. Romania does not allow online services or apps for GP or medical consultation [M]. France may allow online or app-based GP services with online appointments or teleconsultation if approved, certified and restricted to users aged 18 or older [M]. Canada and the United States are different again: telehealth providers and online pharmacies are prohibited in Branded Content there [M].

Sources: F301, F379, F389, F391, F398, F404, F415, F420, F423, F429, F437, F440, F504, F513

#### Supplements, vitamins and nutrition

Supplement rules cluster around disclosure and around who may see the ad. In Argentina, Chile, Colombia, Ecuador, Peru, Bolivia and Mexico, dietary supplement ads need a disclosure of potential health risks or effects in the local language (Spanish in Mexico's case), per local rules [M]. Turkey restricts medical device and healthcare supplement ads to audiences aged 18 or older [M]. In the Gulf and North Africa group, private healthcare products such as family planning, supplements and menstrual cups are not allowed [M]; the same ban on private healthcare products is listed for Japan, Jordan, Lebanon, Qatar, South Africa and the UAE, and in Turkey [M].

Some markets ban supplements outright in Branded Content (see the Branded Content table below). Hemp and CBD cosmetics may be allowed where local law allows, and then the ad and landing page must follow the local laws of the target country [M].

Sources: F393, F426, F449, F451, F455, F597, F598, F602, F606

#### Sexual and reproductive health

Contraception, fertility and pregnancy tests are regulated more tightly than general healthcare:

| Market | Rule |
|---|---|
| Argentina, Chile, Colombia, Ecuador, Peru | Condom and lubricant ads need certification and an 18+ restriction [M] |
| Australia | Contraceptive ads must not focus on sexual pleasure or be overtly sexual and must be restricted to users 18 or older; therapeutic goods ads also need an 18+ restriction [M] |
| Cambodia | Pregnancy and ovulation test kits, cycle tracking apps and oral or emergency contraceptives may be advertised only with listed requirements (not detailed in the snippet); gynecology and andrology products or services such as supplements, medicines and hospitals are not allowed [M] |
| Indonesia | Pregnancy and ovulation test kits and menstrual trackers, and oral contraceptives, may be allowed only with proof of licence or advertisement permit and users aged 18 or older; gynecology and andrology products or services are not allowed; condom ads may be allowed only under listed requirements, including users aged 18 or older and a run window of 9:30 p.m. to 5:00 a.m. [M] |
| Japan | Condom and lubricant ads need a verifiable medical device certification number in the ad or landing page [M] |
| Malaysia | Pregnancy and ovulation test kits need proof of licence or advertisement permit from the MDA and users aged 18 or older; menstrual and ovulation trackers or tracking apps only for users aged 18 or older [M] |
| Singapore | Pregnancy and ovulation test kits need FDA registration and a licence to operate (LTO), and an 18+ restriction [M] |
| Thailand | Pregnancy and ovulation test kits and trackers may be allowed only under listed requirements including an 18+ audience; condom ads that focus on sexual pleasure or are overtly sexual are not allowed [M] |

For the certificate side, Malaysia needs Medical Device Authority approval for pregnancy or ovulation kits, and Singapore needs approval from the Director of Medical Services and HSA [M]. Genetic testing needs Medical Device Authority registration plus Medical Device Advertising Regulations registration for the ad creative in Malaysia, and a Certificate of Medical Registration and FDA registration in the Philippines [M]. In Branded Content, condoms and any product, service or method to prevent or terminate pregnancy, including abortion-related services, are prohibited [M]. Abortion services are also listed among banned services elsewhere in the policies [M].

Sources: F300, F329, F330, F331, F332, F384, F385, F406, F424, F425, F441, F502, F511, F514, F515, F516, F517, F518, F519, F526, F604

#### Infant formula and baby food

Infant formula is regulated by the age of the child it is for:

| Market | Rule |
|---|---|
| Gulf and North Africa group | Infant formula for children under two is not allowed [M] |
| Belarus | Follow-on formula and baby food for 12 months and older are allowed only if listed requirements are met [M] |
| Azerbaijan | Baby food and infant formula ads allowed only if listed requirements are met [M] |
| Bolivia | Infant formula, follow-on formula, baby food and complementary nutrition for babies under 24 months are not allowed [M] |
| Cambodia | Other infant food with medical benefits may be allowed with a licence, registration and TikTok sales contact [M] |
| Pakistan | Infant formula ads restricted to audiences aged 18 and older [M] |
| Thailand | Infant formula for children 12 months and younger is not allowed [M] |

Baby food, including infant formula and baby dietary supplements, is also prohibited in Branded Content in Belarus and Kazakhstan [M].

Sources: F297, F407, F434, F506, F507, F508, F520, F600

#### Medical claims and cosmetics

Cosmetic and beauty ads may make medical claims only with an approved medical licence or certification [M]. Azerbaijan, Croatia, Latvia, Lithuania, Serbia, Slovakia and the Czech/European group repeat the rule; for Croatia, Latvia, Lithuania, Serbia and Slovakia the page states cosmetic ads cannot make medical claims, and that medical claims need an approved licence or certification [M]. Medical claims to treat, cure, heal or prevent any medical condition, disease or symptoms are not allowed [M]. Gulf and North Africa rules add that ads must not encourage self-diagnosis or discourage proper medical advice, medical-claim ads must not feature or appeal to people aged 18 and younger, and before-and-after comparisons are not allowed for OTC medicines, medical devices and food supplements [M]. Jordan lists the same before-and-after ban [M]. In Australia, therapeutic goods ads must not claim the goods are safe, harmless, a guaranteed cure or miraculous, and a testimonial or endorsement must not be made by a hospital, healthcare facility, or their employees or contractors; clinical trial recruitment ads are not allowed [M]. Bolivia, Argentina, Chile, Colombia, Ecuador and Peru do not allow herbal remedies that claim to cure illnesses [M].

An exception in Canada and the US Branded Content ban: topical beauty products for beauty, haircare, skincare and personal care that make no medical claims are not caught by the pharmaceutical and healthcare ban [M].

Sources: F304, F386, F387, F390, F392, F394, F395, F396, F397, F402, F413, F414, F419, F427, F428, F503, F599

#### Weight management and body image

Weight loss products and services are prohibited in Branded Content in many markets, including Vietnam (see table below) [M]. In May 2026 the platform updated its weight management and body image policy; the page states that appearance-shaming ads, which imply that body type or appearance decides confidence, success or well-being, are restricted [M]. The page fragment does not give further detail.

Sources: F319, F464

#### Branded Content rules by market (health and related categories)

Branded Content is subject to the global Branded Content Policy, a global ban on political content and market-specific restrictions on top [M]. The archived market page lists categories as prohibited or restricted in each market [M]. Health-related rows:

| Market | Prohibited in Branded Content | Allowed but 18+ |
|---|---|---|
| Canada, US | Cosmetic clinics, medical institutions, dental surgeries, opticians, cosmetic surgeries, nutritionists, GP services, online pharmacies, telehealth; vitamins, powders, shakes, protein powders and gummies claiming vitamin or health benefits; pharmaceutical and healthcare products including OTC, prescription and medical devices; accounting, legal and immigration services except taxation services that help file government taxes [M] | Films, TV shows, games; products for minors such as toys, children's clothing, diapers and summer camps [M] |
| EEA, Switzerland, UK | | Underwear; films, TV shows and games; energy drinks (subject to HFSS rules); credit cards, traditional loans, debit cards and bank accounts need explicit TikTok permission [M] |
| Belarus | Non-alcoholic drinks from alcohol brands, food supplements and vitamins, weight loss products, baby food, real estate, psychological consulting, cosmetology services, dangerous toys, employment services, overseas education, offline entertainment events | Underwear [M] |
| Latin America | | Products and services designed for minors [M] |
| METAP (Bahrain, Egypt, Iraq, Jordan, Kuwait, Lebanon, Morocco, Oman, Qatar, Saudi Arabia, UAE) | Infant food, weight loss products, food supplements and vitamins, cosmetic clinics and medical institutions, cosmetics making medicinal claims [M] | |
| Israel | Weight loss products, infant food, food supplements and vitamins, cosmetic clinics and medical institutions, cosmetics making medicinal claims [M] | |
| South Africa, Turkey | Weight loss or management supplements, fasting services and products [M] | |
| Korea, Taiwan | Medical institutions including dental surgeries, opticians, cosmetic surgeries, nutritionists, GP services [M] | Korea: credit cards, loans, debit cards, bank accounts need TikTok permission and 18+ [M] |
| Japan | Weight loss clinics, weight loss or management supplements, fasting; venereal diseases, psychiatry, genitals, breast augmentation and hormones; vitamins, powders, shakes and protein powders as food supplements; overseas medical institutions and various financial and real estate services [M] | |
| Bangladesh, Sri Lanka, Indonesia, Malaysia, Vietnam, Cambodia, Philippines, Singapore, Thailand | Weight loss supplements and weight loss services such as surgery [M] | |
| New Zealand | Alcohol, cosmetic clinics and medical institutions, financial services, gambling, accounting and taxation services, adoption and surrogacy, infant food, skincare and cosmetics, pharmaceuticals and medical products, media and entertainment, charities, contraceptives, weight loss products [M] | Energy drinks [M] |
| Australia | Therapeutic goods, including vitamins, healthcare supplements, sunscreens and medical devices [M] | Underwear; energy drinks [M] |

Other facts on this page: vitamins, powders, shakes and gummies claiming vitamin or health benefits are prohibited in South Africa, Turkey and Israel [M]. In Bangladesh and Sri Lanka, vitamins, powders, shakes, gummies and tablets claiming vitamin or health benefits, and cosmetic clinics, dental surgeries, opticians, cosmetic surgeries, nutritionists and GP services, are listed as "prohibited for persons aged 18 and older"; the page does not explain that wording further [M]. Japan requires Branded Content products to comply with Japanese medical law, the Pharmaceutical and Medical Device Act, the Act against Unjustifiable Premiums and Misleading Presentations, and industry guidelines [M]. Underwear in Belarus, energy drinks in the listed regions and underwear in the EEA, Switzerland, UK and Australia are allowed but restricted to 18+ [M].

Sources: F291, F292, F293, F294, F295, F296, F297, F298, F299, F300, F301, F302, F303, F304, F305, F306, F307, F308, F309, F310, F311, F312, F313, F314, F315, F316, F317, F318, F319, F320, F321, F322, F323, F324, F325, F326, F469, F470, F471

#### Other age-gated categories filed with this policy

The same help pages restrict other regulated categories by age. Financial services ads must be restricted to audiences aged 18 and older [M], as must gambling's age-appropriate audience rule (ads may not be shown to minors) [M], legal service ads (18+) [M], and knives (only in listed markets and only for viewers aged 18 or older) [M]. Brief alcohol references in film, TV or game trailers are allowed only for 18+ audiences, with no minors, no specific brands and no glamorizing [M]. HFSS product ads must be restricted to audiences aged 18 years and older in Australia, Ireland, New Zealand, Norway, Portugal and the United Kingdom [M]. HFSS is the abbreviation the page uses; it is commonly read as "high in fat, salt or sugar" but the page snippet does not expand it [I]. The finance details, including crypto, are in the table below.

| Market | Finance or crypto age rule |
|---|---|
| Australia | Financial ads restricted to viewers 18+ [M] |
| Bolivia | 18+, licensed, with disclosure and disclaimers [M] |
| Costa Rica | 18+, licensed, with disclosures [M] |
| Croatia group | Financial ads 18+; foreign exchange trading ads only if licensed and 18+ [M] |
| Ireland | Crypto exchange, advisory and custodial wallet ads only if licensed, approved through a TikTok Sales Representative application process and 18+ [M] |
| Japan | Crypto and virtual currency ads 20+; NFT ads 18+ with permission through an application process; financial trade ads 20+ [M] |
| Jordan | Crypto ads only under listed requirements, including a trade licence and 18+ [M] |
| Kazakhstan | Crypto ads only under listed requirements including 18+, certificates and a TikTok Sales Representative; marked subject to change [M] |
| Kenya | Crypto, crypto trading and advisory ads only if 18+ [M] |
| Luxembourg | Forex trading ads only if licensed and 18+ [M] |
| New Zealand | Crypto exchange ads need a licence, TikTok permission through a Sales Representative and 18+ [M] |
| Pakistan | Virtual currency and crypto ads need a trade licence for financial virtual business and 18+; financial services ads 18+ [M] |
| South Korea | P2P investment ads must disclose the highest annual rate, be 18+ and show a registration number [M] |
| Sri Lanka | Financial ads 18+, except educational content, which is allowed for all ages [M] |
| Turkey | Crypto and crypto trading platform ads only if 18+ [M] |
| Ukraine | Crypto exchange, trading platform and education ads need TikTok permission through an application process and 18+ [M] |
| General | Crypto, crypto trading platform and NFT ads may be allowed only if licensed by local and regional authorities, approved through a TikTok Sales Representative application process, and restricted to viewers 18+ [M] |

Sources: F350, F353, F354, F355, F356, F357, F358, F359, F360, F361, F362, F363, F364, F365, F366, F367, F368, F369, F370, F371, F372, F373, F374, F375, F376, F377, F457, F458, F459

#### Healthcare and pharmaceuticals by country
Healthcare ads face local rules. The items below are the country-specific points documented in the platform's healthcare policy page. "OTC" means over-the-counter, sold without a prescription.

| Topic | Market | Rule |
|---|---|---|
| Pharmacy | United States | Proof of certification by a third-party licensing organisation such as NABP or LegitScript, or a regional equivalent. [M] |
| Pharmacy | Canada | Brick-and-mortar and online pharmacies need certification by a third party such as NABP or LegitScript. [M] |
| Pharmacy | Canada, Australia | Proof of licensing may be needed before approval. [M] |
| Pharmacy | Australia | Proof of certification by a third-party licensing organisation. [M] |
| Therapeutic goods | Australia | The good must be on the Australian Register of Therapeutic Goods (ARTG). [M] |
| Therapeutic goods testimonials | Australia | No testimonial from a person paid or incentivised in any form; none from a person presenting as qualified to diagnose, treat or prevent disease; none from a person or family member involved in producing, marketing or supplying the good, or from a corporation. [M] |
| OTC, devices, cosmetic clinics, institutions, pharmacies, condoms | Bolivia | Target users aged 18 or older. [M] |
| OTC, devices, cosmetic clinics, institutions, pharmacies | Croatia, Latvia, Lithuania, Serbia, Slovakia | Registered with the regulating authorities. [M] |
| OTC medicine | Bahrain, Egypt, Iraq, Kuwait, Morocco, Oman, Saudi Arabia | Disclose safety and usage requirements. [M] |
| Comparison with prescription medicines | Same Gulf and North Africa group | Ads must not suggest a product is equivalent to or better than prescription-only medicines. [M] |
| OTC medicine | Japan | Wording must follow the guidelines for each product. [M] |
| OTC medicine | Taiwan | Must include the deliberation number. [M] |
| OTC medicine | Sri Lanka | Work with a TikTok Sales Representative to determine eligibility. [M] |
| Condoms | Cambodia | Target users aged 18 or older. [M] |
| Condoms and lubricants | Brazil | Comply with all applicable laws and contact a TikTok Sales Representative. [M] |
| Aesthetic treatment | Cyprus | Work with a TikTok sales representative for eligibility and permission. [M] |
| Weight-loss surgery | Indonesia | Work with a TikTok sales representative and obtain permission. [M] |
| Cosmetic surgery | Philippines | Surgeons need Board Certification in General Surgery. [M] |
| Gynecology and andrology | Philippines | FDA registration and a licence to operate (LTO) as proof. [M] |
| Cosmetic clinic | Taiwan | No shocking or disturbing elements in surgical scenes. [M] |
| Oral and emergency contraceptives, morning-after pills | Malaysia | Ads not allowed. [M] |

Rules that apply more widely:
- Condom and lubricant ads must not focus on sexual pleasure or be overtly sexual. [M]
- Cosmetics and beauty ads must not claim to remove or cure acne, remove wrinkles or treat hair loss. [M]
- Ads must not call a product or service a miracle or claim it holds the secret or cure. [M]

**Infant formula and baby food.** Ads need proof of licence and registration and contact with a TikTok Sales Representative. [M] Country limits differ:

| Market | Rule |
|---|---|
| Greece | No infant formula ads for children 12 months and under. [M] |
| Philippines | No infant formula ads for children 24 months and younger. [M] |
| Malaysia | No infant formula ads for children 36 months and younger. [M] |
| Kazakhstan | Follow-on formula and baby food must not be described as a breast milk substitute or compared with breast milk. [M] |
| Pakistan | Work with a TikTok sales representative to confirm eligibility and get permission; the page's example allows infant formula for 6 months and above and toddler food for 1 to 3 years only in Punjab, Khyber Pakhtunkhwa and Balochistan. [M] |

Sources: F1042–F1074

### 2.6 Politics, governments and elections

Political content is treated very differently depending on whether it is organic (an ordinary unpaid post) or paid (an ad, sponsored creator content or a boosted post). Ads are the product this guide is about, so the short answer for an advertiser is that paid political advertising is banned. The rest of this section explains what exactly is covered, who counts as a prohibited advertiser, and the narrow exceptions for governments and election authorities.

#### The core rule: no paid political advertising

TikTok does not allow paid political advertising [M]. Political content can still be shared organically if it follows the Community Guidelines, which are the platform's rules for ordinary posts [M]. The ban covers paid ads, paid branded creator content (creators paid to make branded political content) and other promotional tools such as **[Promote](14-glossary.md#promote)** [M]. Promote is one of TikTok's paid ad formats, and the platform's Promote policy says government, politician and political party accounts (abbreviated GPPPAs) cannot use it and that political content is not allowed in Promote [M]. Branded Content is subject to the global Branded Content Policy and a global ban on political content, on top of market-specific restrictions [M].

Advertising of any kind by political figures and entities is prohibited, not only political ads [M]. In practice that means a politician cannot run an ad for a book or a shop either [I]. The help page for government agency advertisers states the same: no government, politician or political party may advertise [M].

What counts as political content in an ad:

| Prohibited in ads | Source rule |
|---|---|
| Referencing, promoting or opposing current candidates or nominees for public office | [M] |
| Referencing, promoting or opposing political parties and their current leaders | [M] |
| Promoting or opposing government policies, officials, governance or political systems | [M] |
| Any reference by non-election authorities to upcoming or current elections, including appeals for votes or voter registration | [M] |

In the EU, ads are not allowed during election periods if they could influence the election outcome [M].

A landing page (the page an ad sends people to) may mention prohibited content or people only if its primary focus is not prohibited [M]. Note the logic: the ad review looks at the destination too, so a political landing page behind an innocent ad is still a violation [I]. A June 2026 update to the political advertising policy says political ads whose landing pages fall under the update may be allowed only with strict compliance with TikTok ad policies; the snippet does not describe which landing pages the update covers [M].

Sources: F466, F467, F469, F472, F476, F529, F530, F531, F532, F533, F534, F535, F536, F554, F596, F610

#### Prohibited advertisers

Certain individuals and entities are not allowed to advertise at all [M]. The listed examples include Royal Family members holding current official government roles, and Political Action Committees and political campaign organizations [M]. The page names others in a list the snippet does not reproduce [M].

Sources: F547, F548, F549

#### Exceptions: governments, election authorities and public service campaigns

Government and intergovernmental entities may advertise only if they work with a TikTok sales representative, complete certification and follow all policies [M]. The certification must be completed with a TikTok sales representative before launching any campaign [M]. TikTok may deny or restrict advertising for government entities that undermine platform integrity or civil processes [M].

Government advertisers may promote significant public interest topics such as public health, safety or education [M]. Public-interest and employment ads by government advertisers can only be targeted within the advertiser's home region [M]. A PSA (public service announcement) campaign from an approved government agency or a validated charity may be approved under strict content and targeting guidelines [M].

Elections have their own rule. Only official election-overseeing entities may advertise about elections or referendums [M]. Their ads are limited to how to take part, including logistics, voter registration and recruiting election workers [M]. These advertisers may not target ads by gender or age, and their landing pages may include factual information on how to take part in elections [M]. All other advertisers may not reference upcoming or current elections [M].

Royal Family mentions: tourism, cultural, entertainment and charity ads may incidentally mention Royal Family members with official government roles [M]. Such ads can only be geo-targeted to the advertiser's home region [M].

Sources: F460, F477, F537, F538, F539, F540, F541, F542, F543, F544, F545, F546, F550

#### Branded Content and tax-service exceptions

Accounting, legal and immigration services are prohibited in Branded Content in Canada and the US, except taxation services that help file government taxes, which are allowed [M]. In ads, legal service ads must be restricted to audiences aged 18 and older [M].

Sources: F457, F470, F471

#### Other rules the same pages state

These facts are filed with the political policy pages but concern other topics, so they are kept short here.

| Topic | Rule |
|---|---|
| Prohibited personal data | Government identifiers such as Social Security, passport, ITIN and driver licence numbers are examples of prohibited data [M] |
| Business verification | A corporation must upload a government-issued ID of its legal representative, company director or person with significant control to set up TikTok Shop through Seller Center [M] |
| Weapons | Guns, gun parts, ammunition, paintball guns and BB guns are not allowed; batons, nunchucks, taser guns, pepper spray and self-defense weaponry are not allowed; utility knives such as box cutters or pocket knives may be allowed [M] |
| Tobacco | Nicotine pouches and any device designed for smoking or consuming tobacco and nicotine are not allowed [M] |
| Deceptive money claims | Flaunting money, exaggerated financial claims, exaggerated gain from schemes or games including government benefits, and guarantees of winning are not allowed; informative ads on public benefits without promises of high gains, and ads that do not guarantee a win, may be allowed [M]. Accounts with deceptive behaviours or patterns of abuse may be suspended or banned [M] |
| Risky finance | Complex speculative investments such as CFDs, financial spread betting, penny stocks, binary options and mini-bonds; multi-level marketing focused on downline recruitment with strict inventory or sales quotas; loans with an annual percentage rate (APR, the yearly cost of a loan as a percentage) of 50% or higher; short-term loans with repayment of 90 days or less; unaccredited digital banks doing bank-like functions: all not allowed [M] |
| Finance by market | Bolivia bans loans with an APR of 50% or higher [M]. Mortgage, consumer finance, P2P and BNPL (buy now, pay later) loans are listed as examples that may be allowed in the Argentina group of markets [M]. Egypt and Iraq list cryptocurrencies as not allowed [M]. Japan allows crypto only under listed requirements and lists P2P loans as not allowed [M]. Kazakhstan allows banking and securities-market operations only with a licence [M]. Bangladesh, Oman, Qatar, Saudi Arabia, South Africa and the UAE allow crypto only under listed requirements including a trade licence and 18+ [M]. Stock trading investment ads are allowed in Cambodia without specific certificate requirements [M] |
| Other products | Underwear and shapewear ads, on or off a model, and swimwear ads including micro-bikinis, cut-out bikinis and bikini bottoms, are not allowed in the markets the pages list (the lists run from Albania to Uganda for underwear) [M]. Mystery or blind boxes that claim to include luxury or high-cost goods are not allowed [M]. Human organ or tissue trading and transplanting ads are not allowed [M]. Agencies that acquire, rent or lease properties overseas are not allowed in Cyprus or Japan [M]. LHF (Less Healthy Foods) ads are not allowed in the United Kingdom [M]. Prediction market ads may be allowed with restrictions in listed markets including Canada, the United States, the Philippines and Israel [M]. |
| Health and hygiene certificates | In Indonesia at-home Covid-19 self-test kits need FDA authorization and in-person ART or PCR testing services need registration with the regional government database [M]. Hand sanitizer ads in Taiwan need an FDA and deliberation number; general hygiene sanitizer is allowed [M] |
| Coupons | A person can use one coupon per discounted service under the Shopify promotional ad credit programme, unless TikTok expressly allows otherwise [M] |

Sources: F465, F473, F474, F475, F478, F479, F480, F481, F482, F483, F484, F485, F486, F487, F488, F489, F490, F491, F492, F493, F494, F495, F496, F497, F498, F499, F521, F522, F523, F524, F525, F526, F527, F528

### 2.7 Ad formats and destination rules

An ad has three parts that the review looks at together: the creative (the video or image), the text around it, and the place it sends the viewer, called the landing page or destination. This section covers what the platform requires of each, how they must agree with each other, and the technical rules for special formats.

#### What formats exist

Only video ads are allowed on TikTok itself; image ads can only be placed on News Feed Apps [M]. In the markets the financial services policy lists (the list runs from Albania to Uganda), Promote is the only paid ad format allowed [M]. Meta creative import, a tool for bringing assets from a Meta account into TikTok, supports video and image assets only, and catalogs are not supported at this time [M]. The Import from Meta button is on the Creative Library overview page, and imported assets can be found with the Imported from Meta option under the Video or Image Material Source filter [M].

Sources: F284, F468, F566, F567, F596

#### Landing page rules

A landing page must pass its own checks, separate from the ad:

1. **It must work.** Sending users to a non-functional landing page violates the policy [M].
2. **It must be mobile-friendly** and viewable in both horizontal and vertical orientation [M].
3. **It must be in the right language:** the landing page language must match the accepted languages of the countries or regions the ad group targets [M].
4. **It must carry required local information.** The landing page must display information required by local regulations [M]. E-commerce and financial service landing pages must show valid company information in a visible place such as the footer [M]. Real estate advertisers must disclose advertiser information and contact details [M].
5. **It must not show prohibited products,** even when the ad does not promote them [M].
6. **It must not display TikTok elements** such as the TikTok logo; the same applies to ads [M].
7. **It needs permissions.** Brands, hashtags, copyrighted media and imitations need required permission in both the ad and the landing page [M].

Where a company website is entered at account setup, it must be a URL written in the correct format [M]. A common mistake is to fix the ad after a rejection but leave a prohibited product visible elsewhere on the site, which keeps the landing page in violation [I].

Sources: F568, F572, F573, F574, F575, F576, F577, F578, F580, F607, F609

#### Consistency checks

The ad review checks that the ad is consistent with its landing page [M]. TikTok checks that each ad's creative, landing page and display or app name are consistent [M]. The display name or app name must match the branding on the landing page [M]. This display-name consistency policy does not apply to Spark Ads [M]; a [**Spark Ad**](14-glossary.md#spark-ads) is an ad that boosts an existing organic post [I]. Further consistency rules:

| Requirement | Detail |
|---|---|
| Creative matches products | Ad creative must match the products or services shown on the landing page [M] |
| Promotion and price | Promotion, price and discount information on the ad and landing page must be consistent and include all required disclaimers and T&Cs [M] |
| Free offers | If a video creative offers something free, the messages and landing page must not ask for payment for it [M] |
| Claims in messaging | Claims in the video creative must match what is discussed in messages and on any shared landing page [M] |
| No malicious comparisons | Ads may not contain malicious comparisons to other brands [M] |

Worked example [I]: a video ad shows a "free sample" of face cream and the landing page checkout adds a USD 4 shipping charge before the sample ships. The ad promises something free, the landing page asks for payment for it, so the ad fails the consistency rule above.

Sources: F569, F570, F571, F579, F581, F585, F586, F641, F642

#### Category rules that apply to ads and landing pages

Several categories carry rules that extend to the landing page:

| Category | Rule |
|---|---|
| Alcohol | Must clearly state the beverage's alcoholic content and strength and carry a responsible drinking disclaimer on ad content and landing pages [M]. May not portray excessive drinking, intoxication or reckless behaviour under the influence [M]. Not allowed in ad content or on landing pages: featuring people below age 25 and featuring pregnant people [M] |
| Loans and credit cards | Must clearly disclose interest rates, APRs, transaction fees, disclaimers, repayment periods and representative examples on landing pages; the same is stated for Austria and the Croatia group [M] |
| Police or military gear | Ads and landing pages may not display, promote, sell or give access to such gear [M] |
| Drugs | Ads and landing pages may not display, promote, sell or give access to illegal drugs, controlled drugs, prescription drug abuse or recreational drugs [M] |
| Energy drinks | Ads and landing pages are not allowed in the listed markets, including Kuwait [M] |
| Dietary supplements | Local-language disclosure of health risks in Argentina, Chile, Colombia, Ecuador, Peru, Bolivia and Mexico (see 2.5) [M] |
| CBD cosmetics | Ad and landing page must follow local laws of the target country [M] |
| Japan OTC medicine and condoms | OTC proof of approval must appear in ad content and landing pages; condom and lubricant ads need a verifiable medical device certification number in the ad or landing page [M] |

Sources: F589, F590, F591, F592, F593, F594, F595, F597, F598, F602, F603, F604, F606, F608

#### Age targeting

Some markets, including the United States and the United Kingdom, have additional age-targeting restrictions listed on the platform's age-targeting page [M]. The page itself is not reproduced in the material available here, so the per-market ages are not given [M].

Sources: F290, F582

#### Minors and age targeting: further rules
- Ads must follow the age-targeting restrictions of each market to be delivered as intended. [M]
- TikTok does not deliver personalised ads to users aged 13 to 17 in the EEA, UK, Switzerland and Brazil based on their activity on or off TikTok. [M]
- Ads cannot show minor models in inappropriate or illegal behaviour. [M]
- A veterinary service must target adults. [M] Items such as water pistols and toy drones may not target minors. [M]
- Campaigns that include US users under 18 show reduced targeting options because of these initiatives. [M]
- Whoever promotes a video through Promote must be 18 or older. [M]

Sources: F966, F1022, F1023, F1024, F1025, F1026, F955

#### Destination Links

A Destination Link is a clickable link attached to an organic video or at the top of its comments, sending viewers to an external page [M]. Up to 100 external links can be added in Business Suite, and one Destination Link can be attached to any new or existing video [M]. With Spark Ads enabled, videos with Destination Links can be boosted with paid traffic [M]. Requirements:

1. A Verified Business Account is required [M].
2. During setup, an active website pixel or eAPI with a complete payment event must be connected [M]. (A pixel is a small code snippet on your website that reports visitor actions to TikTok; eAPI is the server-to-server version [I].)
3. Destination Links are available to e-commerce customers and to select non-e-commerce customers [M]. For e-commerce they are available in listed North and South American countries, listed European countries, and in Morocco and South Africa [M]. The lists themselves are not reproduced here.
4. Products in restricted industries cannot be sold through Destination Links [M].

Sources: F556, F557, F558, F559, F560, F561, F562, F563, F564, F565

#### Out-of-phone creative and Instant Pages

Where possible, creative for TikTok Out-of-Phone (OOP, advertising outside the app) should include a call to action pointing to the TikTok profile or a branded H5 page (a lightweight mobile web page) [M]. Community amplification for OOP features user-generated content, with partners sourcing content, securing creator rights and building the asset [M].

TikTok Instant Pages, lightweight native landing pages for ads, became available to all users in January 2022 [M]. The platform states they load up to 11 times faster than standard mobile pages; this is a platform claim, not a guaranteed speed [M]. As of December 2026, no page found here says whether Instant Pages remain available in that form.

Sources: F327, F583, F587, F588

#### Destination, location and placement rules
- Non-EU users cannot target EU markets, and non-US users cannot target the US. Availability varies for some customers; the page says to check with a TikTok representative. [M]
- Lead generation (collecting sign-ups inside TikTok) is available to Europe, the UK and Israel. [M]
- Placement location lists exist for the Global App Bundle (managed accounts) and for TikTok Ad Network placement (the in-app network that shows ads in partner apps, covering Middle East and Africa and North and South American markets). The market lists are not reproduced in the facts available here. [M]
- As of January 2022, Japan was removed as an available targeting location for all regions and placements except Japan itself. [M]
- Out-of-phone (OOP, ads shown on screens outside the phone such as billboards): design for sound-off viewing because most screens have no sound, and add captions or subtitles so the message works without audio. [M] Billboard videos should be 10 to 15 seconds or shorter. [M] Full technical specifications come through a TikTok sales representative. [M]
- To add a product link to a video, go to the Post module and click Add Link. [M] To import creative from Meta, go to Tools in Ads Manager, then Creative Library under Creative. [M]

Sources: F953, F952, F1027, F967, F968, F969, F1013, F970, F971, F972, F973, F961, F954

#### Branded Effect specifications

A Branded Effect is a camera effect that a brand sponsors; the platform publishes strict asset specs [M]. Failing a spec means the asset is rejected, so check each before you build [I].

| Element | Spec |
|---|---|
| Logo | One logo only, in a display area within 150 by 130 px [M] |
| Products | Any number, each in a display area within 150 by 130 px [M] |
| Promotion area (slogan, campaign theme) | Within 300 by 130 px [M] |
| Effect name | Up to 30 English characters; under 18 recommended so it shows in the top row on major mobile devices; no emojis, special symbols or hashtags [M] |
| Icon | 162 by 162 px design canvas, 144 by 144 px safe area, 20 px rounded corners, transparent bleed area 9 px from the edge [M] |
| Hint text | Up to 48 English characters; must exactly match the trigger details so that following it produces the intended effect [M] |
| Official music | Cover image 10 MB or less; music in MP3 or WAV [M] |
| Description | No character limit but collapses after 4 lines until tapped Expand; cannot contain &, <, >, quotation marks or URLs [M] |
| Official Videos | One to six; shown above all other user-generated videos [M] |
| Featured tag | At most six brand or influencer videos on the detail page; if none are marked, the description gets no video tag explanation [M] |
| Landing page | One external link only, a web URL starting with https://; title up to 20 English characters; no emojis or special symbols in link text or titles [M] |
| Sponsor mark (icon and text) | Required in Canada and the United States; Belgium, France, Germany, Italy, Spain and the United Kingdom; Saudi Arabia, United Arab Emirates and Turkey; icon is a PNG, 40 px high, 40 to 96 px long, under 200K [M] |

Worked example [I]: a brand names its effect "Summer Glow Challenge 2027" (26 characters). It passes the 30-character limit but exceeds the 18-character recommendation, so the end may be cut off in the top row on some phones.

Sources: F611, F612, F613, F614, F615, F616, F617, F618, F619, F620, F621, F622, F623, F624, F625, F626, F627, F628, F629, F630, F631, F632, F633, F634, F635, F636

#### Interactive add-ons

An ad with a Countdown Sticker must include a URL, which can be the same as the destination page URL [M]. For the Download Card, the safe zone (the screen area free of app interface elements) depends on the ad format (vertical, horizontal or square) and the caption length; use the preview tool to check key elements appear as intended within the safe zone [M]. Clicking the optional Super Like pop-up card takes the viewer to the ad landing page [M].

Sources: F637, F638, F639, F640

#### Interactive add-ons: specifications
An interactive add-on is an extra element laid over a video ad that the viewer can tap. Key elements must sit inside the safe zone (the screen area not covered by app buttons and captions), or they may be covered or cropped. [M]

| Add-on | Specifications |
|---|---|
| Countdown Sticker | Size, angle and position adjustable in Ads Manager. Colour orange, black, blue or pink; custom colours not supported. Title up to 54 characters (27 in Chinese, Japanese or Korean), text only, no hashtag symbol, shown in the language typed with no auto-translation. Use phrases such as "ends in" or "starts in". The call to action matches the one chosen in Ads Manager and is translated into the viewer's app language. Time is translated and calculated from each viewer's time zone. Must sit inside the blue safe zone. [M] |
| Download Card | A longer caption makes the safe zone smaller. The standard left-to-right (LTR) safe zone applies to all regions except Arabic, which uses the right-to-left (RTL) version; safe zones are shown in green. [M] |
| Super Like | Design at most 196 by 196 px and at least 160 by 160 px; image file 50 KB or less; output size 200 by 200 px, and the visual may not go beyond it; rectangular designs need corners rounded to 24 px; minimum key element 160 px wide and 160 px high; avoid hollow, shadow, dispersed, unplump or stereoscopic visuals; pop-up card file 3 MB or less. [M] |
| Voting Sticker | A title and two options, A and B. Title is white and fixed; option text can be red, light blue or dark blue. Title up to 65 English characters (32 Chinese, Japanese or Korean); each option up to 16 English characters (8 CJK). Must sit inside the safe zone. [M] |

Worked check [I]: a Super Like design of 150 by 150 px is below the 160 by 160 px minimum and would need to be redrawn. As of January 2022 the Voting Sticker added one voting topic and two poll options to an ad. [M]

Branded effect assets: a spokesperson or IP figure has no specific requirement, but its display area must be within 480 by 270 px. [M] Hint text should be under 24 English characters so it appears in the top row on major mobile devices. [M] Official music tracks must be 15 seconds to one minute; longer tracks may not work fully on older app versions. [M] Keep song and artist name to 12 English characters or fewer. [M] The advertiser must sign an authorisation letter allowing TikTok to upload the music and let people use it. [M]

Sources: F1087–F1116, F1021, F1100, F1101

#### Responsibility and related tools

You alone are responsible for your ad content, including keywords, media, sounds and landing pages [M]. Content that breaks the Promote rules may be removed or restricted [M]. You are responsible for all sales, use and other taxes and government fees on Promote payments, except taxes on TikTok's income [M]. Refunds go to the original payment method when it is available [M]. Ads with Showcase as product source are optimized for sales of products currently displayed in the Showcase, and when creating an ad you choose TikTok Shop or Showcase as product source [M]. For ad credits: TikTok may restrict Ad Credits to a certain territory or to a certain type of ad inventory [M]; some credits apply only to certain ad products, listed under Targeted products in See details [M]; the Redeem Coupon button is in the upper-right corner of the Billing page [M].

Sources: F286, F287, F328, F461, F462, F463, F553, F584, F643

### 2.8 Messaging, Promote and shop terms

This section covers the rules attached to four things that sit beside ordinary ad campaigns: messaging ads (ads that lead into a private conversation), **Promote** (the simplified paid tool inside the TikTok app), TikTok Shop and Showcase (selling products inside TikTok), and the account set-up checks that decide whether you may run ads at all. Each has its own terms, and those terms can override the general advertising policies.

#### Promote: what it is and what may be promoted
[**Promote**](14-glossary.md#promote) is the way to pay to boost a video from inside the TikTok app, without opening the full ad-buying tool (Ads Manager). Three rules decide what may be promoted.

1. Only public videos can be promoted. [M]
2. The video must use original sound, or a sound licensed for commercial use. [M] The Commercial Music Library holds more than 1,000,000 sounds that can be used in a Promote video. [M]
3. Boosting posts through Promote, and access to upcoming features, requires a Business Account with an organic presence (that is, a business account that already posts normally). [M]

Why these rules exist, in plain terms: a paid ad is commercial use, and music licensed only for personal posting does not cover commercial use. This is an [I] explanation; the help pages state the rule, not the reason.

Promote is also limited by market. In sixteen listed markets Promote is the only form of paid ads allowed: Albania, Brunei, El Salvador, Ethiopia, Honduras, Kyrgyzstan, Laos, Libya, Mali, Mauritius, Monaco, Myanmar, Nicaragua, Senegal, Tanzania and Uganda. [M] (This appears on the healthcare and pharmaceuticals policy page; the full Ads Manager is not available there for paid ads.)

#### Promote terms: money, orders and liability
The Promote Terms are a contract. The points that change what you do:

| Topic | What the terms say |
|---|---|
| Who may use it | You must be of legal age in your place of residence. [M] You must provide a valid payment method and confirm you are allowed to use it. [M] |
| Prices | All Promote bids are priced in US dollars. [M] You alone are responsible for understanding your transaction details, including prices. [M] On Apple devices payments are made in Coins, which pay for dollar-denominated orders. [M] Coins left in the Promote balance can be withdrawn at any time back to your Coin balance. [M] |
| Confirming an order | Once you confirm a Promote order you cannot cancel it. [M] You must accept the current Terms each time you place a bid. [M] |
| Refunds | Orders are not refundable unless TikTok does not fulfil them. [M] To dispute a payment, notify TikTok within 30 days of the payment or transaction, using a ticket in the Promote app order history. [M] |
| What the balance is | Promote and Ads Manager balances earn no interest, are not deposits and are not insured. [M] TikTok may deduct amounts you owe from a prepayment before adding the rest to your balance. [M] |
| Conduct | You must not generate automated, fraudulent or invalid impressions, inquiries, clicks or conversions. [M] You must not scrape or extract advertising data from TikTok without its prior consent. [M] You must comply with economic sanctions, export control and anti-boycott laws. [M] |
| TikTok's rights | TikTok may end Promote or your access at any time. [M] It may cancel transactions, delay payments, limit payment methods or deactivate accounts to prevent loss or fraud. [M] It may forfeit all funds in your balance if it finds you broke the Terms or the Policies. [M] You authorize TikTok, its affiliates and service providers to retrieve, analyze and create test access to your Promoted Content. [M] |
| Liability | TikTok and its affiliates can be held liable only for direct damages. [M] If testing downtime is unreasonably excessive, your only remedy is Promote ad credits, at TikTok's discretion. [M] |
| Which text wins | If the Promote Terms conflict with the Policies, the Promote Terms win for your use of Promote. [M] |
| Law and notices | For US individuals living in the US, or US businesses, the Terms are governed by California law. [M] Written notices go to promotelegal@tiktok.com. [M] TikTok sends receipts only on request, to the email address you gave it. [M] |

#### Prepayment limits in Promote
Prepaying means adding money to your Promote balance before you place orders.

- Only users based in the US may prepay for future Promote orders. [M]
- Without Ad Account Integration (a link between Promote and your Ads Manager account), a prepaid balance cannot exceed US$2,000, and total balance access per day cannot exceed US$2,000. [M] The daily period is measured in UTC+0 time (Coordinated Universal Time, no offset). [M]
- Without Ad Account Integration you can ask for a refund of your Promote balance at any time unless the prepayment limits apply. [M] After prepaying, the prepaid funds cannot be refunded unless you stop using Promote. [M]
- With Ad Account Integration you prepay in TikTok Ads Manager under the TikTok For Business Ad Services Payment Terms. [M]
- Prepaid Promote funds can only be used for Promote and Ads Manager. They cannot pay creators or other third parties. [M]
- Unless agreed otherwise, you pay all Promote fees after credits or coupons are subtracted, using your designated payment method. [M]

Worked example [I]: your prepaid balance is US$1,500 and you want to add more. The cap is US$2,000, so the most you can add is 2,000 - 1,500 = US$500. Adding US$800 would take the balance to US$2,300, over the cap. The help pages give the limits but do not say what happens to an over-limit payment, so check the payment screen before relying on this.

#### Promote for Others
Promote for Others means promoting a post that someone else made. You are responsible for third-party posts you promote as if they were your own. [M] The order goes ahead only after the original poster approves it in TikTok's approval tool. [M] If the poster does not approve within seven days, or denies approval, TikTok cancels the order and returns payment to your Promote balance. [M]

#### GMV Pay
GMV Pay is a payment method in Promote that takes the cost of Promote orders from shop sales. GMV is gross merchandise value, the total value of goods sold. It deducts only the exact Promote order total, with no third-party fees. [M] Requirements and handling:

1. Integrate your TikTok account with TikTok for Business. [M]
2. Connect your TikTok Shop with Promote and your Business Center. [M]
3. To manage it, open the Promote payments menu and use the three dots to set it as default or remove it. [M]

GMV Pay is available in Indonesia, Malaysia, Thailand and Vietnam, each with only its local currency. [M]

#### Account set-up checks (account review)
An [**account review**](14-glossary.md#account-review) is the check TikTok runs on an advertiser account before and after it can run ads. The account review checklist includes:

- The account and business name entered on Account Setup must contain no offensive language or incoherent text. [M]
- Where the local market requires it, you must be able to provide official documents such as a business license or professional certification. [M]
- Where required locally, the name on the official documents must match the business name and the company website. [M]
- Creating an ad account requires verifying your business information. [M]
- Business Center accounts can be created self-serve, without a TikTok representative, only in the countries and regions on the self-serve list. [M] The list itself is not reproduced in the material available here.
- Billing Group, introduced in January 2022, lets one Business Center issue a single invoice that covers multiple ad accounts. [M]

#### Messaging ads
A messaging ad opens a direct message conversation after a viewer taps the ad. The rules:

- The product in the ad video must match the product discussed in the direct message. [M]
- Do not ask users for sensitive personal information during the conversation or on linked landing pages. [M]
- Using a Messaging Partner (a third-party tool that runs the conversation) means that partner's own terms and policies govern your use of it. [M]
- Violations may lead to ad rejection or restrictions, a direct messaging restriction, or an account ban if severe or repeated. [M]
- You can check the appeal status of account or content enforcements in the in-app Safety Center. [M] An [**appeal**](14-glossary.md#appeal) is a request that TikTok re-examine a decision it made against your ad or account.

#### Lead generation from a Business Account
Lead generation collects contact details through a form.

- It requires a TikTok for Business Account; general TikTok accounts cannot use it. [M] More exactly, it requires a Verified Business Account. [M]
- Leads can be generated from a Verified Business Account via a call to action, a video anchor or a live anchor. [M] Using the LIVE anchor requires Business Verification. [M]
- You must be 18 or older and use TikTok version 25.9.0 or later. [M]
- The account must be registered in an eligible region: Latin America and Asia-Pacific countries on the list, and North America (Canada and the United States). [M] The full country list is not in the material available here.
- Set-up: open Profile, tap the three dots, then Business Suite, then Get Leads. After accepting the Terms, click Start getting leads to reach the lead form creation page. [M]

#### TikTok Shop and Showcase
**TikTok Shop** is TikTok's in-app store. A **Showcase** is a product display attached to an account.

- Adding product links to TikTok videos requires a TikTok Shop. [M]
- With TikTok Shop as the product source, you can advertise only products belonging to the selected shop, and the ads are optimized for sales of products from that shop. [M]
- A Showcase can exist without a TikTok Shop. Showcase ads can promote products on a connected TikTok account. [M]
- A shop owner can give marketing partners access to sell on their behalf. Partners with shop access can create Showcase ads for some or all of the shop's products. [M]

Where the shop is available, the help pages disagree. The page on adding product links lists eight markets: Indonesia, Malaysia, the Philippines, Singapore, Thailand, the United Kingdom, the United States and Vietnam. [M] The page on TikTok Shopping and Showcase lists 15 countries, including Brazil, France, Indonesia, the United States and Vietnam. [M] The Seller Center set-up page lists eleven countries. [M] Both pages include Vietnam. No page found explains the difference; the likely cause is that the pages were written at different dates [I]. Check Seller Center for the current list.

Shop set-up in Seller Center (the shop's back office):

1. Prepare documents to verify the business, banking information for the business, and a valid phone number and email address. [M]
2. An Organization Account cannot be used to sign up. [M]
3. A shop for a business needs the legal business name and an employment identification number (EIN, a US tax number). [M]
4. An individually owned business uploads front and back images of a passport, national ID or driver's license. [M] A corporation uploads a business license, registration or similar official document proving it may sell through the shop. [M]
5. After submission the application stays pending until approved. [M]
6. Linking a bank account needs the account name, bank name, account number, email, address and building number. [M] For an individually owned business the bank account name must match the registered name. [M]

#### Integration permissions (Cafe24)
Cafe24 is an online-shop platform that can be connected to TikTok. An agency setting up the integration for a client needs Admin rights to the connected Ad Account, Catalog and Pixel in Business Center. [M] Removing the Cafe24 integration stops the ad account receiving website events and conversion data, which can hurt performance. [M]

#### Branded Content, minors and body-image rules in this area
- Branded Content must not promote negative or unhealthy body images or exploit insecurities about beauty ideals, and must not promote an unhealthy relationship with food or exercise. [M]
- Ads cannot contain creative elements that generate excessive appeal to a product by minors. [M]
- Global ads may not contain exaggerated or harmful weight loss or muscle gain claims, or promote unhealthy weight behaviors or negative body image (policy update of May 2026). [M] Aesthetic treatment ads must not promote harmful body image, eating disorders or high-risk weight management behaviours. [M]
- Product-specific market rules that appear on pages for other topics: sweepstakes or giveaways promoting alcoholic beverages are not allowed in Argentina, Chile, Colombia, Ecuador, Mexico, Uruguay and Peru. [M] Only products permissible in approved countries may be promoted for alcohol. [M] In Belarus, ads must not promote infant formula for 0-12 months or baby food implying use from birth. [M]

#### Industry licences listed for Southeast Asia and North-East Asia
Some industries need a certificate before ads run. Examples listed outside Vietnam (Vietnam is in 2.10):

| Market | Industry | Requirement |
|---|---|---|
| Singapore | Accounting and taxation | Registration as a business entity with ACRA [M] |
| South Korea | E-commerce | Fair Trade Commission business license number [M] |
| Cambodia | Fertilizer and pesticide | General business license [M] |
| Indonesia | Fertilizer and pesticide | General business license, plus Ministry of Agriculture registration number for the product [M] |
| Philippines | Fertilizer and pesticide | General business license, plus proof of FPA product registration [M] |
| Indonesia | Recruitment services | Business Identification Number (NIB) [M] |
| Gulf group of markets | Crypto ads | Trade licence permitting financial virtual business [M] |

Chemical fertilizer and pesticide content is allowed with restrictions in the listed markets, and general business licences are required in some of them. [M]

#### Brand-asset specifications on the Branded Effect page
These specs appear for Branded Effects (sponsored camera effects) and similar assets.

| Item | Rule |
|---|---|
| Official music cover image | 800 by 800 px, key brand elements inside a 260 px diameter circle in the center [M] |
| Official music song name | Up to 60 English characters; artist name has no limit [M] |
| External link text | Up to 30 English characters; longer text may be cut off on major mobile devices [M] |
| External link to another app | Needs both an https web URL and a schema URL [M] |
| External link to an app store | Must use a OneLink [M] |
| Super Like add-on | Requires one static image, scaled down automatically [M] |

#### Out of Phone ads
Advertisers must make sure their Out of Phone ads follow local out-of-home advertising regulations. [M]

Common mistakes in this section [I]: confirming a Promote order before checking the price (it cannot be cancelled); using a trending sound that is not in the commercial library; showing one product in the ad video and discussing another in the direct message; using a name on shop or account documents that differs from the business name on the website.

Sources: F647–F730, F790–F803, F811, F822, F824, F843, F844, F884, F941–F943

#### Licence and certificate requirements in Asia
Some industries need a certificate or licence from a local regulator before TikTok approves the ad. The platform's table for Southeast Asia and North-East Asia lists these entries. Note that Vietnam entries are not among the facts available here.

| Industry | Market | Required |
|---|---|---|
| Accounting and taxation | Indonesia | PSE certificate [M] |
| Banking | Cambodia | National Bank of Cambodia online licence [M] |
| Banking | Indonesia | OJK licence [M] |
| Banking | Philippines | SEC or BSP certificate [M] |
| Banking | Thailand | Bank of Thailand (BOT) licence [M] |
| Cosmetics | Indonesia | BPOM licence [M] |
| Cosmetics | Philippines | FDA licence [M] |
| Dietary supplements | South Korea | Food Safety Korea certificate [M] |
| Dietary supplements | Thailand | FDA licence [M] |
| Games | South Korea | Game Rating and Administration Committee (GRAC) certificate [M] |
| Oral contraceptives and morning-after pills | Indonesia | Approval from the National Agency of Drug and Food Control plus a distribution licence [M] |
| Oral contraceptives and morning-after pills | Philippines | FDA registration and licence to operate [M] |
| Pregnancy or ovulation test kits | Philippines | FDA registration and licence to operate [M] |
| Pregnancy or ovulation test kits | Thailand | FDA licence [M] |
| Menstrual and ovulation trackers and apps | Philippines | FDA registration and licence to operate [M] |
| Menstrual and ovulation trackers and apps | Thailand | FDA licence [M] |
| Menstrual and ovulation trackers and apps | Malaysia | No licence needed [M] |
| Hand sanitiser | Malaysia | Proof of product registration and Medicine Ads Board approval [M] |
| Hand sanitiser | South Korea | MFDS registration [M] |
| Milk powder or baby food | Indonesia | BPOM licence [M] |
| NGO and NPO | Cambodia | Check certificate requirements with a TikTok sales representative [M] |
| OTC medicine | Malaysia | Medicine Advertisements Board licence [M] |
| Recruitment services | Malaysia | Private Employment Agency licence, Ministry of Human Resources [M] |
| Recruitment services | Singapore | Employment Agency licence, Ministry of Manpower [M] |
| Recruitment services | Thailand | Licence under the EJPA, Ministry of Labour [M] |
| Stock trading investment | Malaysia | Securities Commission Malaysia approval [M] |
| Stock trading investment | Philippines | SEC licence [M] |
| Stock trading investment | Singapore | Monetary Authority of Singapore approval [M] |
| Stock trading investment | South Korea | KOFIA and FSS approval [M] |

For Taiwan, several industry tables tell the advertiser to contact a TikTok sales representative about certificate requirements instead of listing them. [M]

Sources: F982–F1011, F1002–F1011

#### Messaging, Promote and shop terms: further rules
- Messages must not carry coupons or offers using TikTok branding unless they use an existing TikTok ad feature. [M]
- A corporation setting up TikTok Shop through Seller Center must upload images of the documents listed for it. [M]
- The Cafe24 TikTok channel can install a new TikTok Pixel or connect an existing one and enable Events API. [M]

**Promote terms.** Promote is the tool for boosting a video. All information and authorisations given to TikTok must be complete, correct and current. [M] When ordering, the advertiser gives the amount to spend and the number of days the ad runs. [M] A bid in another currency or in Coins is converted into US dollars. [M] Payment is due as soon as the bid is submitted, and TikTok uses any existing balance on new orders before asking for more payment. [M] The advertiser authorises TikTok to charge the full amount of each purchase or prepurchase to the chosen payment method. [M] If the advertiser does not promptly provide the information needed to refund to another method, the refund request is treated as cancelled. [M]

Disputes: the terms say disputes raised after a seven-day period are deemed waived, and the same page notes that this conflicts with a 30-day window stated elsewhere in it. [M] Liability is capped at the lesser of $100.00 USD or what the advertiser paid in the last 6 months. Example [I]: if the advertiser paid $40 in six months, the cap is $40; if they paid $5,000, the cap is $100. TikTok is not liable for click fraud, technical issues or other invalid clicks that affect reach. [M]

**GMV Pay** (paying for Promote from shop sales). Once connected it becomes the default payment method. Activation may take time, and a notification and email arrive when ready. To pay, click Pay, select GMV Pay, then click Make Payment. [M]

Sources: F1117, F1028, F1118, F1119–F1128, F979, F980, F981

### 2.9 Credits, incentives and legal terms

Money that TikTok gives you is not the same as money you deposit. Ad Credits and coupons come with conditions, and the conditions decide whether a credit helps you or is lost.

#### What Ad Credits are and how they are used
**Ad Credits** are promotional balance in an Ads Manager account, applied against advertising spend.

1. To use Ad Credits you need an Ads Manager account with capabilities for managing campaigns and accessing Ad Credits. [M]
2. Credits in your account are applied to advertising spend before other forms of payment. [M]
3. If an order costs more than the credit applied, you are charged the remaining balance. [M]

Worked example [I]: you hold US$100 of Ad Credits and run a US$130 order. The credit pays US$100 first and your payment method is charged US$30.

#### What Ad Credits cannot do
| Limit | Rule |
|---|---|
| New spend only | Credits can only pay for new advertising; they cannot pay off outstanding debts or fees [M] |
| Expiry | They expire on the expiry date shown in Ads Manager [M] |
| No cash value | Non-refundable, no cash value [M] |
| No transfer | Cannot be transferred or sold to a third party [M] |
| One use | Each Ad Credit can be redeemed only once [M] |
| Currency | Usable only if they match the currency of your Ads Manager account, unless otherwise agreed [M] |
| Currency moves | When credits are moved to a different territory or currency, TikTok applies its official nominated exchange rate and you bear exchange rate fluctuations [M] |
| Sanctioned places | Cannot be used in Cuba, Iran, North Korea, Syria, Crimea, Donetsk, Luhansk or other territories under trade control restrictions [M] |
| Taxes | Use may be subject to taxes and levies, including withholding taxes, which you must remit [M] |

#### When TikTok can take credits back
- TikTok may charge you for advertising paid with credits that were used fraudulently. [M]
- TikTok may revoke credits at any time without notice if it reasonably believes they are used fraudulently or in breach of the TikTok Terms. [M]
- No refund is given for ads paid with credits that are later withdrawn, cancelled or suspended for breaching TikTok Terms. [M]
- If the Ad Credit Terms conflict with the TikTok Terms, the TikTok Terms win. [M]

#### Finding and registering credits
- Qualifying advertisers can receive credits from a TikTok sales representative or find them in Ads Manager. [M] Some customers get credits without registering, so they may not see the ad credit list menu. [M]
- The ad credit icon in the top-right corner shows all eligible new and ongoing credits. [M] To register, click Register on the credit's details. [M] If the credit is already registered or was assigned automatically, the button shows Create campaign instead. [M]

#### Promo codes
- Promo codes must be activated manually within 14 days of receiving them (How to activate promotional codes page, December 2026). [M] The promotional codes terms page (April 2025) says to activate a code by its expiration date, and that promotional credit normally expires on 31 March of the year after activation [M]; the two statements are not reconciled on any page, so activate within 14 days and never later than the code's expiry. [I] Module 25 section 2.4 has the coupon terms. They may be activated automatically for new accounts that receive special promotions once the account is created. [M]
- After activation, a progress bar toward the offer appears on the Ads Manager homepage. [M]
- The example offer on the help page: after spending 10,000 JPY (excluding taxes) following activation, a 10,000 JPY credit appears within one day. [M] Coupon credits in general appear within several hours after the spend is calculated. [M]
- The activation article currently applies only to self-service customers in Vietnam, Japan, Taiwan, Malaysia, Indonesia and Thailand. [M]

#### The Shopify promotional ad credit
- It is for specially invited Shopify merchants in seven countries. [M] The seven are not named in the material available here.
- Each eligible merchant receives it once and cannot transfer it to other stores. [M]
- After the spending threshold is met, the credit is applied to the Ads Manager account within 48 hours. [M]
- With manual payment, credits are used before the account balance. [M] With automatic payment, credits arrive after the account balance is paid and are applied first on the next campaign. [M]
- To use a coupon you must have the TikTok account needed for the discounted service. [M] A coupon cannot be combined with any other offer or discount, and cannot be exchanged for cash, credit or an equivalent. [M]
- TikTok may disqualify any or all coupons if the coupon terms or laws are violated. [M]
- You are responsible for taxes, penalties or interest on a coupon, subject to unwaivable local consumer rights. [M]

#### Landing page company information
The company information on landing pages should cover site owner, policies, local-currency prices, terms and conditions, and business licenses. [M]

#### Minors and age targeting
TikTok limits advertisers' ability to target users under 18 in the U.S., Canada, the EEA (European Economic Area), the UK, Switzerland, Latin America, Turkey and Indonesia. [M] Advertisers must follow local legal requirements, including rules on advertising to users under 18, and TikTok's Ads policies. [M]

#### Incentives in specific industries
- Alcohol ads may not target or appeal to people below the legal drinking age. [M] Alcohol may not be offered as a prize or reward, and offers, discounts or incentives that encourage drinking may not be promoted (restated in the June 2026 alcohol update). [M]
- Gambling promotions must clearly define their terms and conditions. [M] A **sweepstakes or giveaway** is a promotion where prizes are won by chance, typically with no purchase required. [M]
- Participants in alpha and beta tests are bound by confidentiality under section 8.4 of the Commercial Terms of Service and may face additional requirements. [M]

#### Financial services: what is allowed, by market
The financial services policy lists categories that are not allowed: advisory services, bail bonds, credit repair, cryptocurrency trading platforms, debt consolidation, get-rich-quick schemes and loan sharks. [M] Categories that may be allowed: buy now pay later, cashback, credit cards, coupon or voucher services, investment services and loans. [M] Loan and credit card ads may be allowed only if the listed requirements are met. [M]

| Market | Rule |
|---|---|
| Austria, Bulgaria, Cyprus, Denmark, Israel | Loan and credit card ads may be allowed only if licensed by the appropriate authorities and disclosure requirements are met [M] |
| Bulgaria, Cyprus | Ads must clearly disclose interest rates, APRs (annual percentage rates), transaction fees, disclaimers, repayment periods and representative examples [M] |
| Croatia group | Licensed, compliant with local laws, and disclose rates, fees, disclaimers, repayment periods and examples on landing pages [M] |
| Australia | Crypto credit or debit cards, wallets, crypto advisory services and NFT trading or investments not allowed [M] |
| Japan | Factoring services (payroll prepayment, prepaid goods purchasing, post payment, credit card cashing) not allowed [M] |
| Philippines | Consumer banking and credit ads only if the advertiser is registered with the Bangko Sentral ng Pilipinas (BSP) [M] |
| Taiwan | Crypto and NFT ads may be allowed with TikTok Sales Representative work and legal compliance; audience 18 and older; TikTok says the requirements are subject to change [M] |

#### Healthcare and legal services (market-specific terms)
- Medical devices used to diagnose, treat or monitor conditions may be advertised only if market-specific requirements are met. [M]
- Prescription medicine ads are not allowed in Argentina, Chile, Colombia, Ecuador and Peru; OTC (over-the-counter) medicines need conditions. [M]
- Ads must not imply that serious conditions such as cancer, HIV, COVID-19, MS, MND or Parkinson's disease are treatable. [M] The Gulf and North Africa group has its own version naming cancer, HIV and Parkinson's. [M]
- Legal service and product ads are allowed only if requirements are met, and may not be allowed depending on target market. [M] The advertiser alone is responsible for making legal-related ads comply with applicable laws and professional guidelines. [M]
- Educational content about any legal topic is allowed only if the ad is purely informative. [M] Ads for legal services by law firms and licensed professionals are allowed only in the listed markets and if requirements are met. [M] Legal products such as books, software and courses are allowed only if requirements are met. [M]
- Ads for criminal law services or legal matters involving children are not allowed. [M]
- Legal counseling content is not allowed in listed markets, including India, Macau, South Korea and Taiwan. [M] Legal consulting, lawyer hiring and arbitration ads are not allowed in the listed markets from Albania to Uganda. [M] The full lists are not in the material available here.

Sources: F685, F731–F789, F760–F762, F804–F809, F823, F845, F1140, F1141

#### Credits, coupons and payment methods
- **Promo codes.** Spending counts toward a promo code offer only after the code is activated. To activate manually, open Tools in Ads Manager, go to Settings, then Billing, enter the code and click Activate. [M]
- **Shopify promotional ad credit.** Merchants have 14 days to create a campaign and meet the program spending threshold. [M] Coupon terms: you must be offered the coupon by TikTok (for example by message or email); one coupon per order; it cannot be used after its validity window ends; some coupons need at least $500 spent on the discounted service; a coupon described "Save up to $100" gives at most $100 off (for example [I], a calculated $140 discount would be paid as $100); it cannot be transferred or sold; it is void if obtained by theft, fraud, deception or unlawful means; and you must meet the minimum age for the service where you live. [M]
- **Payment methods added in January 2022.** PIX in Brazil and ShopeePay in Indonesia; in Malaysia advertisers could pay with FPX, Touch 'n Go or Boost. [M]
- **Billing Group** became available in select markets only. [M]

Sources: F976, F977, F978, F1129, F1029–F1036, F1018, F1019, F1016

### 2.10 Vietnam: VAT and CIT and local rules

Everything in this section is split by source quality. The official help pages document Vietnam tax handling and a set of Vietnam-specific licence rules. A group of creator-video claims about new Vietnamese advertising law is listed under the hypotheses block, not here, because no platform page found confirms them.

#### Who pays tax on ads bought in Vietnam
Two taxes matter. **VAT** (value-added tax) is a tax added to the price of goods and services at each sale; the buyer ultimately bears it. **CIT** (corporate income tax) is a tax on a company's profit. A foreign company that earns income in Vietnam can owe both, and Vietnam collects them through the "Foreign Contractor Tax" (a tax on foreign suppliers that earn income from Vietnam). [M]

What the help page states:

1. TikTok is the tax filer for Ads supplied to accounts whose billing country is set to Vietnam. [M]
2. TikTok reports and pays the Foreign Contractor Tax (VAT and CIT) on purchases made in Vietnam. [M] So the advertiser does not file CIT for TikTok's income on these purchases; this is [I] reading of the statement.
3. All purchases made in Vietnam carry 10% VAT on the total amount. [M] From 1 July 2025 the VAT rate for foreign digital-platform services delivered in Vietnam rises to 10%. [M] The page does not state the rate before that date in the material available here.
4. You remain fully liable for any tax you are legally required to report, withhold or pay. [M]

Worked example [I]: suppose a campaign's ad spend before VAT is 10,000,000 VND. At 10% VAT the tax is 1,000,000 VND and the total is 11,000,000 VND. Whether the price shown in Ads Manager already includes VAT is not stated in the help page found, so check an invoice before budgeting.

#### The Tax ID field and invoices
- Tax-registered organizations in Vietnam should enter their valid Tax Code in the Tax ID field of Ads Manager settings. [M]
- A Vietnam Tax Code must be a 10 or 13 digit number that can be verified on the national business registration portal. [M]
- Once entered, the Tax Code appears on your invoices. [M]
- TikTok will not re-issue invoices if the tax information submitted is incorrect. [M] You alone are responsible for the accuracy of the information you provide. [M]
- Organizations not registered for tax in Vietnam need take no further action. [M]

Decision this drives [I]: enter the Tax Code before the first invoice is produced, because a wrong code cannot be fixed by re-issue. Common mistake: entering a personal ID or a code with the wrong number of digits.

#### Which TikTok products reach Vietnam
- TikTok Shop is available in Vietnam. [M] (See 2.8 for the market lists, which differ between pages.)
- GMV Pay is available in Vietnam, in local currency only. [M]
- The promo code activation article applies to self-service customers in Vietnam, among five other markets. [M]
- The NGO ad policy update (August 2026) applies in seven markets: Cambodia, Indonesia, Malaysia, the Philippines, Singapore, Thailand and Vietnam. [M] The requirements themselves are not stated in the material available here.
- Sponsorship mark is required for Branded Effects in Australia, Hong Kong, Indonesia, Malaysia, Singapore, Taiwan, Thailand and Vietnam. [M] The mark text is limited to 30 English characters in the form "Sponsor: [Brand name]" or "[Brand name]", with no emojis, special symbols or hashtags. [M] The description of an Official Video must contain #ad. [M] The Featured tag and its explanation appear in the viewer's app language automatically. [M]
- Weight-management ads in the listed Asia-Pacific markets need sales-rep eligibility approval, age-targeting and local licensing where necessary. [M] The ten markets are not named in the material available here, so whether Vietnam is one of them is not confirmed.

#### Industry licences required in Vietnam
Where a licence is required, the advertiser must be able to show it (see the account review checks in 2.8).

| Industry in Vietnam | What is required |
|---|---|
| Banking | State Bank of Vietnam (SBV) license [M] |
| Stock trading investment | State Securities Commission of Vietnam securities trading license [M] |
| Cosmetics | Ministry of Health (MOH) cosmetic license [M] |
| Dietary supplements | FDA Dietary Supplement and Milk Advertising license [M] |
| Milk powder or baby food | Same FDA license; prohibited for products targeting age 6 months or under [M] |
| Infant formula (healthcare policy) | Not allowed for children 6 months and younger, in Singapore and Vietnam [M] |
| Medical devices | Ministry of Health medical device license [M] |
| Medical masks | Registration with the Department of Health, and an import permit or Certificate of Free Sale [M] |
| Hand sanitizer | Manufacturer declaration and registration for circulation (Certificate of Sale Registration) [M] |
| OTC medicine | Drug Administration of Vietnam (DAV) license [M]; ad must be restricted to users aged 18 or older [M] |
| Pharmacy | Proof of approval and certification, such as a certificate of eligibility for pharmacy business from the Ministry of Health [M] |
| Fertilizer and pesticide | General business license plus an advertisement content certification from a competent state agency [M] |
| Recruitment employment service | Enterprise establishment license plus recruitment service operation license [M] |
| Guest worker service | Enterprise establishment license, guest worker service operation license and approval letters from Vietnamese authorities [M] |
| Genetic testing | No registration for clinical testing; Class C self-test kits and devices need Ministry of Health approval [M] |
| Pregnancy or ovulation test kits | No license needed [M]; but may be allowed only if the ad is restricted to users 18 or older (healthcare policy) [M] |
| Oral contraceptive and morning-after pill | No license needed [M]; the healthcare policy also says these, with ovulation trackers, may be allowed only if restricted to 18+ [M] |
| Breast augmentation or weight-loss surgery (Thailand and Vietnam) | Allowed only if the listed requirements are met, including working with a TikTok sales representative [M] |
| Accounting and taxation | Allowed with restrictions in a list of markets running from Argentina to Vietnam [M]; tax planning, tax accounting and tax declaration services are generally allowed [M] |
| Law firm, legal counseling, legal consulting, lawyer hiring, arbitration | Allowed with restrictions in listed markets from Australia to Vietnam [M] |
| Horoscope and fortune-telling | Allowed in listed markets from Australia to Vietnam only if requirements are met [M]; may not claim exact predictions, guaranteed outcomes or definitive solutions [M] |
| Chemical fertilizer and pesticide (other products policy) | General business license in Cambodia, India, Indonesia, Japan, Malaysia, Pakistan, Philippines, Singapore, Taiwan, Thailand and Vietnam [M] |

Two pages treat contraceptives differently in wording: the licence page says no licence is needed, and the healthcare page says an 18+ age restriction applies. These are not contradictory, because one is about certificates and the other about audience [I].

Content prohibited in Vietnam:
- Game ads that mimic gambling are prohibited. [M] Branded Content that mimics gambling is likewise prohibited. [M]
- In Branded Content: raw food or beverages, and the sale of gold pieces, are prohibited. [M]
- In Branded Content in Bangladesh, Sri Lanka, Indonesia, Malaysia, Vietnam, Cambodia, the Philippines, Singapore, Thailand and Turkey, infant food including milk powder is prohibited. [M]
- Other forms of contraceptives or pills are prohibited in Branded Content in Indonesia, Malaysia, Vietnam, Cambodia, the Philippines, Singapore and Thailand. [M]

#### Other rules that bear on Vietnam advertisers
- Financial services ads generally must meet listed requirements (local law compliance, licensing, disclaimers, an 18+ audience), which may vary by market. [M] Loan and credit card ads must be licensed by the appropriate authorities and comply with local laws. [M]
- The advertiser is responsible for making movie, game and TV ads comply with local classification laws. [M]
- A brand or product classed as HFSS (high in fat, salt or sugar) under local rules must be disclosed to TikTok. [M]
- Prediction market products not licensed or permitted under local regulation in the target market are not allowed. [M]
- Using clips from unauthorized media sources to promote a product or service is not allowed. [M]
- Out of Phone ads must follow local out-of-home regulations (see 2.8).

Sources: F811, F817–F824, F825–F842, F846–F848, F863–F868, F869–F879, F880–F886, F887–F897

### 2.11 Privacy, data handling and consent

Privacy rules decide what information may leave your website or app and enter TikTok, and what information your ads and landing pages may ask visitors for. Breaking them can reject an ad, flag your measurement setup or restrict an account.

#### Data you may not send to TikTok (prohibited data)
Measurement tools send events from your site or app to TikTok. The **TikTok Pixel** is a snippet of code on a website that reports visitor actions; **Events API** sends the same kind of events from your server. Both can carry prohibited data by accident.

- Advertisers may not share children's, health or financial information, or other prohibited data, with TikTok. [M]
- If you measure events with Events API or the Pixel, you must check what you send so you do not send prohibited data. [M]
- Do not use the Pixel on web pages where you may share personal health or financial information. [M]
- Review forms, website events, event names, product names, product IDs, custom properties and content names for prohibited data. [M]
- URLs and UTM parameters (tags added to a link to track its source) can contain prohibited data. Example: a UTM parameter that reveals previously viewed pages containing personal information. [M]
- TikTok may notify you by email, in the Diagnostics tab of Events Manager, or in Ads Manager when it detects potentially prohibited data. [M]
- The examples list is not complete and may change over time. [M] TikTok recommends having your legal team review your data sharing. [M]

Worked example [I]: a clinic sells booking slots, and the confirmation page URL is `clinic.example/thanks?condition=diabetes`. The Pixel records the page URL with the event, so the condition would be sent to TikTok. The fix is to remove the condition from the URL and from the event name, or to not run the Pixel on that page.

Common mistake [I]: checking only the event fields you configured on purpose, and forgetting that product names, content names and URLs also travel with the event.

#### What your pages and forms may ask for
| Place | Rule |
|---|---|
| Company website (account review) | Must not point to a third-party marketplace, personal website or unverified social media account [M]; must comply with local policies on payment, privacy and refunds [M]; must not require users to give personal information or download anything to access content [M] |
| Landing page | Cannot require visitors to give sensitive data such as ID, financial, health or biometric information to access the site [M] |
| Privacy Policy on the page | A promoted website without a clearly stated privacy policy causes the ad to fail review [M]. A page with no Privacy Policy that requests sensitive personal information violates the policy [M], and so does one that asks users for personal information to access the site [M] |
| Lead Ads | Cannot be used to request sensitive information such as financial or medical information [M]. If rejected for this, update the Instant Form or appeal through Business Support [M] |
| Messaging ads | Do not ask for sensitive personal information during the conversation or on linked landing pages [M] |

An **Instant Form** is the in-app lead form that viewers fill without leaving TikTok.

#### Consent and terms you accept
During campaign set-up you must agree to the Promote Terms of Service and acknowledge the TikTok Privacy Policy when prompted. [M]

#### Products that violate privacy
- Products or services that might expose, steal or infringe on an individual's privacy are not allowed. [M]
- Lookup directories that reveal a person's name, age, address or phone number are not allowed. [M]
- Offering deals at unreasonably low prices compared with the market average to scam people out of money or personal data is not allowed. [M]
- Ads for family law, immigration law, employment law and personal injury lawsuit services are not allowed. [M]

#### Sensitive subject matter and transparency
- Ads should avoid political, religious or culturally sensitive content. [M] The minors page states that ads with political, religious or other sensitive content are not permitted. [M] The two pages differ in strength ("should avoid" against "not permitted"); no page found says which wording applies in which case.
- The Ad Library and Commercial Content API currently contain data from Europe only. [M] So for ads outside Europe you cannot use them as a public record of competitors' ads [I].

Sources: F912–F947

#### Tracking and cookies: dated platform changes
From February 28, 2022, the TikTok Pixel uses first- and third-party cookies, and pixels created after that date have cookies on by default. [M] Other items in the January 2022 release notes: TikTok Instant Pages became available globally from January 25, 2022; Video Shopping Ads (product cards in ads) were in Beta for allow-listed accounts only; and from January 18, 2022 each iOS 14 Dedicated Campaign supports 2 ad groups. [M] These are history; check the current help pages before relying on them (as of December 2026).

Sources: F1020, F1014, F1015, F1017

## 3. Practitioner evidence

No practitioner evidence was found for this module.

## 4. Field hypotheses (untested)

#### Ad text, subtitles and pop-ups
Video claims, to be tested rather than relied on.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video "TikTok Ads not delivering? Here's how to solve it" (date not given) [S] | Avoid symbols and gimmicky spelling in ad text to prevent review delays (stated as opinion) [S] | Submit two otherwise identical ads, one with plain text and one with symbols, and compare review time | Help pages say symbols in place of letters fail review [M]; the delay claim is not on a help page |
| Same video [S] | Subtitles that do not match the accepted languages of the targeted location cause review delays or rejections [S] | Add subtitles in a non-target language to a test ad in one location and record the outcome | No help page in the material reviewed states this |
| Video "Vietnam Just Changed the Rules for Online Ads. What Happens Now?" (date not given) [S] | Non-fixed-position pop-up ads may not use fake, camouflaged or misleading close buttons [S] | Read the pop-up rule in the platform's policy for the market; the format is not established here | No platform page in the material reviewed states this |

Sources: F24, F25, F70, F71, F165

#### Vietnam and ad review (creator video claims)

These come from creator videos as summarised by an AI notebook tool; treat them as claims to test, not rules.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video "Vietnam Just Changed the Rules for Online Ads. What Happens Now?" (date not given) | Platforms must build illegal-ad reporting tools and keep 24-hour response teams for government takedown orders [S] | Find the Vietnamese legal text it refers to, and check whether TikTok's help pages mention a reporting tool or response time | No platform page found says this; nothing in this part's sources covers it |
| Creator video "TikTok Ads not delivering? Here's how to solve it" (date not given) | Ad review can take up to 24 hours and checks the destination page, app quality, ad messaging and ad language [S] | Submit a test ad and note the review time across several submissions | The platform's help pages support the checks on landing page, messaging and language; this part's sources give no review time |
| Same video | Ad messaging, display name and promoted products must match the landing page or the ad may be rejected [S] | Change only the display name on a test ad and see whether it is rejected | Agrees with the platform's consistency rules (and Spark Ads are exempt from the display-name rule) |
| Same video | Ad text, captions, subtitles, spoken words and landing page text must be in the accepted language of the target location [S] | Run one ad with mismatched landing page language and note the outcome | The platform page states the landing-page language rule; subtitles and spoken words are not mentioned there |

Sources: F555, F569, F570, F571, F577, F644, F645, F646

#### Landing pages and ad delivery
Claims from creator videos, relayed through an AI notebook summary of the video. They are claims to test, not rules.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "TikTok Ads not delivering? Here's how to solve it" [S], date not stated | Landing pages must show valid terms and conditions, a business license, contact information and a privacy policy | Take an ad rejected for a landing-page reason, add each item, resubmit one change at a time and note which change clears review | Partly supported: official pages list owner, policies, prices, terms and business licences as company information, and say a missing privacy policy fails review. Contact information is not listed in those facts |
| Same video [S] | Destination landing pages may not show illegal products such as drugs, or sensitive information | Review the landing page against the prohibited products list in 2.4 before submitting | Partly supported: official pages bar sensitive data requests on landing pages; the illegal-products point rests on the product policies |

Sources: F731, F810, F924, F928, F931, F948

#### Vietnam market size and spend
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "How to Win the Vietnam Market in 2026: Facebook, TikTok, and the E-Commerce Revolution" [S], date not stated | Digital ad spend in Vietnam reached $2.8 billion in 2025, growing 18% to 22% a year | Compare with a published market report; check the stated source in the video | No platform page found gives this figure |
| Same video [S] | Digital advertising is projected to reach 60% of total ad spend in Vietnam by 2026 | Same | No platform page found says this |
| Same video [S] | Social media takes 45%, search 25% and e-commerce advertising 20% of digital ad spend; e-commerce advertising grows above 40% a year | Same; the three shares add to 90% [I], so ask what the other 10% is | No platform page found says this |
| Same video [S] | SMBs in Vietnam typically spend $1,000 to $5,000 a month on campaigns | Compare with your own account spend and with agency benchmarks | No platform page found says this |
| Same video [S] | Advertisers should aim for ROAS (return on ad spend: revenue divided by ad cost) of at least 2.5x to 4x | Compute your break-even ROAS as 1 divided by gross margin [I], then compare. A 40% margin gives break-even ROAS of 2.5 [I] | The video's author calls it an opinion; not a platform rule |

Sources: F898–F903

#### Vietnam online advertising rules (skippable and closable ads)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "Vietnam Is Banning Unskippable Ads #funfact" [S], date not stated | A law taking effect in February (year not stated) requires a clear skip button 5 seconds after an online video ad starts | Find the decree text on the Vietnamese government legal portal and check its date and scope | No platform page found mentions it |
| Same video [S] | Pop-up ads must close with one click at once; no fake close buttons or misleading icons | Same | Partly: the official pages ban misleading ad behaviour in general; none found names Vietnam's pop-up rule |
| Same video [S] | All online ads must include a way for users to report illegal ads directly to the government | Same | No platform page found says this |
| Same video [S] | Platforms that do not remove non-compliant ads may have content blocked or face legal action | Same | No platform page found says this |
| Video "Vietnam Just Changed the Rules for Online Ads. What Happens Now?" [S], date not stated | Decree 342 requires online video game and moving-image ads to be skippable after at most 5 seconds; static banner and splash ads must be dismissible at once with no countdown | Read Decree 342 itself and compare with the first video's description | Not covered by a platform page found |
| Same video [S] | The rules apply to domestic and foreign platforms, including YouTube, TikTok, Facebook, Instagram, game apps and news sites; breakers may face service blocking, account suspension or legal action | Same | Partly: no platform page found mentions Decree 342 |

The two videos agree on the 5-second rule but not on its scope: one says "clear skip button" on online video ads, the other limits it to game and moving-image ads. Treat scope as unverified.

Sources: F904–F911

#### Vietnam and delivery claims from video sources
These are claims to test, not rules.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "How to Win the Vietnam Market in 2026" [S] | Vietnamese users spend over 3.5 hours a day on social platforms, with engagement 3 to 4 times the global average. | Find a dated third-party audience survey and compare against your own account's engagement by market. | No platform page in the facts available gives these figures. |
| Video "TikTok Ads not delivering?" [S] | Do not put countries with different accepted languages in one ad group (author's opinion). | Split two language markets into separate ad groups and compare delivery and approval. | Partly consistent: the checklist requires creative and copy language accepted in the target location. |
| Video "Vietnam Just Changed the Rules for Online Ads" [S] | Non-fixed pop-up ads must close with one click and no waiting time, under a 5-second maximum rule. | Check the current Vietnamese regulation text and the platform's local-rule pages. | No platform page found says this. The 5-second figure on the platform's pages is the minimum video length, a different rule. |

Sources: F1133, F1134, F1135, F956, F959

## 5. What is not known

- The names of the middle markets in lists described as "from Albania to Ukraine", "Albania to Uganda" and "Bahrain to United Arab Emirates" are not in the material reviewed.
- Which markets the "not allowed" financial list (MLM, virtual currencies, loans, credit cards) applies to is not stated in full; a platform page states that in Australia, virtual currencies and cryptocurrencies, crypto credit or debit cards, wallets, advisory services and NFT trading or investments are not allowed [M] ([source](https://ads.tiktok.com/resources/help/article/tiktok-ads-policy-financial-services?lang=en)), and one fact says Cambodia allows financial ads without restrictions.
- No Vietnam entry appears in the certificate and prohibited-product tables reviewed.
- What the TikTok Industry Pilot Program covers or who is eligible is not stated.
- Whether the 2022 International Football Championship rules still apply is not stated.
- The meaning of "harmful business models", and the specific wording of the Industry Entry policy, are not given.
- Whether the daily health refresh also applies to status improvements after a fix is not stated.
- Which markets are covered by "the markets listed under this heading" for the ban on invasive cosmetic procedures such as rhinoplasty, fillers and microdermabrasion; the snippet does not say.
- A platform page states that in Cambodia these cosmetic surgeries are not allowed in ads: breast augmentation, labiaplasty, tummy tuck, buttock or anal rejuvenation, and any other aesthetic genital surgery [M] ([source](https://ads.tiktok.com/resources/help/article/tiktok-ads-policy-healthcare-pharmaceuticals?lang=en)).
- The exact requirements for several "may be allowed under listed requirements" rows (Sri Lanka OTC, devices and institutions; Cambodia reproductive health products; Jordan crypto; Azerbaijan and Belarus infant food) are not in the available text. Sri Lanka's are marked subject to change. For Kazakhstan, a platform page states that crypto ads may be allowed only if listed requirements are met, including an 18+ audience, certificates and a TikTok Sales Representative, and marks them subject to change [M] ([source](https://ads.tiktok.com/resources/help/article/tiktok-ads-policy-financial-services?lang=en)).
- The platform's pages do not say whether LHF (Less Healthy Foods, not allowed in the UK) and HFSS (age-restricted in several markets including the UK) are the same category.
- What "prohibited for persons aged 18 and older" means for Bangladesh and Sri Lanka Branded Content is not explained.
- A platform page states that in South Korea, over-the-counter medicine ads need proof of approval and certification, such as from the Ministry of Food and Drug Safety, and must be restricted to users aged 18 or older [M] ([source](https://ads.tiktok.com/resources/help/article/tiktok-ads-policy-healthcare-pharmaceuticals?lang=en)); the table itself reads "Drug Safety Country". The Philippines is misspelled in one table and Ethereum in another.
- Which Branded Content rules still apply: the page used here is labelled as an archive, so the current Branded Content market rules should be checked on the live page.
- A platform page lists the Destination Links countries for e-commerce customers: North and South America (Argentina, Canada, Chile, Colombia, Ecuador, Peru); Europe (Austria, Belgium, Czech Republic, Denmark, Finland, Germany, Greece, Hungary, Netherlands, Norway, Poland, Portugal, Romania, Sweden, Switzerland); Middle East (Egypt, Iraq, Israel, Turkey, United Arab Emirates); Asia-Pacific (Australia, Bangladesh, Cambodia, Kazakhstan, New Zealand, Pakistan, South Korea) [M] ([source](https://ads.tiktok.com/resources/help/article/about-destination-links?lang=en)). The full lists of countries for underwear/swimwear bans, energy drink bans and the finance "Promote only" markets are not reproduced in the available text.
- The June 2026 political advertising update states that landing pages may reference content, entities or individuals that the policy otherwise prohibits, provided the primary focus of the landing page is not prohibited [M] ([source](https://ads.tiktok.com/resources/help/article/update-to-political-advertising-june-2026?lang=en)).
- No page found here gives an ad review time limit; the 24-hour figure comes from a video only.
- The meaning of some regulator abbreviations (for example KMA, CDRRHR, PHFSA, DoHSS) is not expanded by the platform page.
- Whether the Vietnam reporting-tool and 24-hour response claim reflects a current legal obligation is unverified.
- Whether the price shown in Ads Manager for Vietnam already includes the 10% VAT, and what the VAT rate was before 1 July 2025; no platform page found says.
- Which payment or refund treatment applies when a Promote prepayment would exceed the US$2,000 limit; the Promote terms state limits only.
- Platform pages now list some of these: lead generation eligible regions are Argentina, Brazil, Colombia, Mexico, Peru in Latin America and Australia, Cambodia, Indonesia, Japan, Malaysia, New Zealand, Pakistan, Philippines, Singapore, South Korea, Taiwan, Thailand, Vietnam in Asia-Pacific [M] ([source](https://ads.tiktok.com/resources/help/article/set-up-lead-generation-from-business-account?lang=en)); Performance Auction Global App Bundle locations include Malaysia, Thailand, Vietnam, Indonesia, Philippines, Singapore, Cambodia, Taiwan, Australia, New Zealand, Sri Lanka in Asia Pacific and Canada, Brazil, Mexico, Argentina, Chile, Colombia, Peru, Ecuador, Uruguay, Paraguay, Bolivia in North and South America [M] ([source](https://ads.tiktok.com/resources/help/article/available-locations-for-global-app-bundle-placement?lang=en)). Still not spelled out in the pages used here: self-serve Business Center countries, the seven Shopify promotional credit countries, the ten Asia-Pacific weight-management markets, the Global App Bundle locations outside those regions, the TikTok Ad Network locations, and the market lists for legal-service restrictions.
- TikTok Shop availability: the help pages list 8, 11 and 15 countries respectively on different pages; the pages disagree, and no page found explains the difference.
- What the August 2026 NGO ad policy update requires; only its seven markets are known.
- Whether Vietnam is among the markets where weight-management ads need sales-representative approval.
- Which wording applies when ads touch political, religious or culturally sensitive content ("should avoid" or "not permitted").
- Whether the Vietnamese online-ad rules reported in creator videos (skip button, closable pop-ups, reporting channel) exist as described, and how TikTok applies them; no platform page found mentions them.
- Contact information as a landing-page requirement: only a creator video states it; the official pages found do not.
- A platform page states that the second weight-management change, which allows only weight loss surgery and meal replacement ads, applies to Azerbaijan, Bahrain, Bangladesh, Belarus, Egypt, Iraq, Jordan, Kazakhstan, Kenya, Kuwait, Morocco, Nigeria, Oman, Pakistan, Qatar, South Africa, Türkiye, United Arab Emirates and Ukraine [M] ([source](https://ads.tiktok.com/resources/help/article/update-to-weight-management-and-body-image-policy-may-2026?lang=en)).
- The full market lists for Global App Bundle placement and TikTok Ad Network placement are not in the available facts.
- The customer-review rating scale: 1 to 5 stars on one page, 0 to 5 on another; the pages disagree.
- The Promote terms state both a seven-day and a 30-day dispute window; which one governs is not stated.
- Full Out-of-phone technical specifications are given only through a sales representative.
- Vietnam-specific certificate requirements do not appear in the Asia certificate table facts available; Taiwan entries are deferred to sales representatives.
- Whether the Vietnamese pop-up ad rule in the video is current law is unverified.

## 6. Check yourself

1. Why does policy belong in a performance guide when it is not a bidding or targeting setting?
   **Answer:** It sits upstream of every performance lever. Until an ad passes review, no targeting, bidding or budget choice produces impressions, and a rejected creative or suspended account stops delivery altogether.

2. You edit the targeting location of an approved ad group. What happens, and what if one ad in that group violates policy?
   **Answer:** Editing the location (or saving or editing an ad's creative) triggers a new review. An ad group is rejected if any ad inside it violates policy, so one bad creative can block good ones beside it.

3. An ad says "up to 50% off" and the website says "up to 30% off". Will it pass, and why?
   **Answer:** It is likely to fail. Review checks that the ad is consistent with its landing page, including promotion, price and discount information, and the help pages give this exact mismatch as a failure reason.

4. Your ad account health shows "Attention needed". How should you treat it, and why might a fix not show at once?
   **Answer:** As a deadline, not a notice: it means something must be fixed to comply with policies, and some tasks show a time limit. The status refreshes once a day, so a fix made today may not show until the next refresh.

5. Your ad was rejected and you think it was a mistake. Which routes can you use?
   **Answer:** For a fixable rejection, edit the ad and save, which resubmits it. If it cannot be edited or you think it was rejected by mistake, request review through Advertiser Support, or appeal through One Click Appeal.

6. What is the difference between a "prohibited" and a "restricted" product, and can a disclaimer rescue a prohibited one?
   **Answer:** Prohibited means the ad cannot run; restricted means it can run only when conditions such as a licence, age limit or Sales Representative approval are met. A disclaimer does not rescue a prohibited category.

7. A product is allowed in paid ads. Does that mean a creator may promote it as Branded Content?
   **Answer:** No. Branded Content has its own policy and market lists, so content barred there can still be allowed in paid ads. Check each policy separately.

8. You fix a rejected ad but a prohibited product is still visible elsewhere on your site. What happens?
   **Answer:** The landing page stays in violation, because landing pages must not show prohibited products even when the ad does not promote them.

9. Your site's confirmation page address contains a customer's health condition, and the Pixel runs on that page. What is the problem and the fix?
   **Answer:** The Pixel records the page URL with the event, so prohibited data would be sent to TikTok. Remove the condition from the URL and event names, or do not run the Pixel on that page.

10. A creator video says Vietnam now requires a skip button on online video ads after a few seconds. How should you treat that?
    **Answer:** As an unverified claim to test. No platform page found confirms it, and the two videos disagree on its scope; check the legal text before relying on it.

11. For ads bought with a Vietnam billing country, what does TikTok handle and what stays with you?
    **Answer:** TikTok is the tax filer and reports and pays the Foreign Contractor Tax (VAT and CIT) on purchases made in Vietnam, and purchases carry 10% VAT. You stay fully liable for any tax you must report, withhold or pay, and you are responsible for the accuracy of the Tax Code you enter, because incorrect invoices are not re-issued.

## 7. Connects to

- [01 — How delivery works](01-system-model.md): ad review is the gate before delivery begins; nothing in the delivery chain runs until an ad passes.
- [02 — Signals](02-signals.md): the Pixel and Events API are the channels that must not carry prohibited data.
- [05 — Audiences](05-audiences.md): age-restricted products and under-18 limits change which targeting settings are available.
- [08 — Leads](08-leads.md): Instant Forms and messaging ads must not ask for sensitive information.
- [11 — Diagnostics](11-diagnostics.md): rejections, warnings and account health are the status checks you work through when ads do not deliver.
- [25 — Admin and billing](25-admin-billing.md): account approval, credits, Promote payment terms and invoicing carry the account-side rules.

## 8. Changelog

What changed in this module after its first check, newest first. The same rows, with those of the other modules, are in [15 — Sources and changelog](15-sources-changelog.md), section 7.

### 2026-12-17: catch-all sub-sections moved to their topics (T-15)

No sentence, number or tag changed; only headings did, where shown. No section number changed, and the link `15-sources-changelog.md` uses into this module (`#5-what-is-not-known`) still works.

| Where | Earlier place | Now | Source |
|---|---|---|---|
| 13: Ad review: timing, checklist and account warnings (extends 2.2) | Supplementary rules and details | Section 2.2, after "Ad account health"; heading now "Ad review: timing, checklist and account warnings" | none: moved, text unchanged |
| 13: Ad account health: customer feedback (extends 2.2) | Supplementary rules and details | Section 2.2, after "Ad review: timing, checklist and account warnings"; heading now "Ad account health: customer feedback" | none: moved, text unchanged |
| 13: Intellectual property reports (extends 2.3) | Supplementary rules and details | Section 2.3, after "Intellectual property and misuse of identity"; heading now "Intellectual property reports" | none: moved, text unchanged |
| 13: Alcohol, drugs and weight management (extends 2.4 and 2.5) | Supplementary rules and details | Section 2.4, after "Alcohol"; heading now "Alcohol, drugs and weight management: further rules" | none: moved, text unchanged |
| 13: Financial services (extends 2.4) | Supplementary rules and details | Section 2.4, after "Financial services"; heading now "Financial services: disclosure, NFT and P2P rules" | none: moved, text unchanged |
| 13: Healthcare and pharmaceuticals by country (extends 2.5) | Supplementary rules and details | Section 2.5, after "Other age-gated categories filed with this policy"; heading now "Healthcare and pharmaceuticals by country" | none: moved, text unchanged |
| 13: Licence and certificate requirements in Asia (extends 2.5 and 2.10) | Supplementary rules and details | Section 2.8, after "Out of Phone ads"; heading now "Licence and certificate requirements in Asia" | none: moved, text unchanged |
| 13: Minors and age targeting (extends 2.7 and 2.11) | Supplementary rules and details | Section 2.7, after "Age targeting"; heading now "Minors and age targeting: further rules" | none: moved, text unchanged |
| 13: Destination, location and placement rules (extends 2.7) | Supplementary rules and details | Section 2.7, after "Out-of-phone creative and Instant Pages"; heading now "Destination, location and placement rules" | none: moved, text unchanged |
| 13: Interactive add-ons: specifications (extends 2.7) | Supplementary rules and details | Section 2.7, after "Interactive add-ons"; heading now "Interactive add-ons: specifications" | none: moved, text unchanged |
| 13: Messaging, Promote and shop terms (extends 2.8) | Supplementary rules and details | Section 2.8, after "Licence and certificate requirements in Asia"; heading now "Messaging, Promote and shop terms: further rules" | none: moved, text unchanged |
| 13: Credits, coupons and payment methods (extends 2.9) | Supplementary rules and details | Section 2.9, after "Healthcare and legal services (market-specific terms)"; heading now "Credits, coupons and payment methods" | none: moved, text unchanged |
| 13: Tracking and cookies: dated platform changes (extends 2.11) | Supplementary rules and details | Section 2.11, after "Sensitive subject matter and transparency"; heading now "Tracking and cookies: dated platform changes" | none: moved, text unchanged |
