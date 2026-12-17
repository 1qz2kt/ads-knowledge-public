# 05 — Audiences

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (2 statements that said something was not known corrected from platform pages) · Corrected on: 2026-12-17 (Google's own account of broad match and AI Max matching added by card G-07; API availability, September 2026 upgrade, relevance step; see section 8); earlier on 2026-12-16 (one link and one unknown corrected)

**Where this sits:** Modules 01 to 04 explain how an ad wins an auction, how conversions are measured, how campaigns are structured and how bids are set. This module covers the inputs you give the system about who and what to reach: keywords, negatives, search themes, audience signals and customer lists.
**Read first:** [01 — System model](01-system-model.md), [02 — Signals](02-signals.md), [03 — Campaign structure](03-campaign-structure.md), [04 — Bidding and budget](04-bidding-budget.md)
**After this you can:**
- Choose between exact, phrase and broad match, and explain why exact is not literal.
- Build negative keywords at the right level and know what they do not catch.
- Tell a hint (search theme, audience signal, optimized targeting) from a hard limit (negatives, brand exclusions, Targeting).
- Prepare and upload a Customer Match list and judge whether it is big enough to serve.
- Decide how far AI Max and Final URL expansion may roam.

## 1. The idea in plain words

Imagine you open a shop and hire a very fast assistant to bring in customers. In the old days you handed the assistant a list of exact phrases: if a passer-by said one of them, you waved them in. That is how keywords work. You write down the words you care about, and Google shows your ad when a search matches them. The match type is how strictly the assistant reads your list: very literally, loosely, or by guessing what the person really wants.

Then the assistant got smarter. Today it can read your website, watch who converts, and look for people you never wrote down. So your job shifts. Instead of listing every search, you give the assistant good starting information (your best customers, the phrases people use, the pages you want pushed) and you set a few firm fences around the places it must not go: unwanted searches, competitor or brand terms, pages you do not want used.

The beginner trap is mixing up the two kinds of input. Some are fences that really hold, such as negative keywords and brand exclusions. Others are hints that the system may follow, widen or drift away from, such as audience signals and search themes. If you treat a hint like a fence, you will be surprised by where your ad shows. If you treat a fence like a hint, you may block good traffic without noticing.

There is also your own customer list. You can hand Google a list of people who already know you, scrambled so the plain details are never readable, and Google finds which of them have accounts. That lets you show ads to existing customers, avoid wasting money on them, or look for people like them. The list has size, freshness and consent rules, and it is the part where small mistakes in a file quietly make the whole list useless.

Last, the machine needs time. Change a setting and the system takes a week or two to adjust. Judge too early and you will read noise as a result. This module teaches you which inputs to set, which controls hold, and how long to wait before deciding.

### Key terms used in this module

- [**keyword**](14-glossary.md#keyword): the word or phrase you add to an ad group to say which searches your ad may appear for; it can contain up to 10 words. [M]
- [**match type**](14-glossary.md#match-type): the setting on each keyword that controls how closely a search must relate to the keyword for your ad to be eligible; there are three, exact, phrase and broad. [M]
- [**exact match**](14-glossary.md#exact-match): written in square brackets; the narrowest reach and most control, but still allowed to match close variants. [M]
- [**phrase match**](14-glossary.md#phrase-match): written in quotation marks; matches searches that keep the keyword's meaning, and the ad does not show when a change of wording changes the meaning. [M]
- [**broad match**](14-glossary.md#broad-match): written with no symbols and the default; reaches everything exact and phrase reach plus more, and is the only type that uses all available signals. [M]
- [**close variant**](14-glossary.md#close-variant): a search that differs slightly from the keyword, such as a misspelling, plural, reordered words, a changed function word or a synonym; all match types include them and advertisers cannot opt out. [M]
- [**search term**](14-glossary.md#search-term): the words a person actually typed into Google, which is different from your keyword. [M]
- [**search terms report**](14-glossary.md#search-terms-report): the report that shows which searches triggered your ads and how they performed. [M]
- [**negative keyword**](14-glossary.md#negative-keyword): a term that tells Google Ads not to show your ad for searches containing it; unlike positive keywords it does not match close variants. [M]
- [**Smart Bidding**](14-glossary.md#smart-bidding): Google's automated bidding strategies that use many signals to set a bid for each auction; Google recommends pairing it with broad match. [M]
- [**AI Max for Search**](14-glossary.md#ai-max-for-search): a package of AI features you switch on inside an existing Search campaign, made of search term matching, text customization and Final URL expansion. [M]
- [**Final URL expansion**](14-glossary.md#final-url-expansion): lets Google replace your Final URL with a page it judges more relevant to the search and generate a matching headline and description; on by default. [M]
- [**search theme**](14-glossary.md#search-theme): a word or phrase added to a Performance Max asset group to say which searches matter to you; it adds to what the system predicts and does not replace it. [M]
- [**brand exclusion**](14-glossary.md#brand-exclusion): stops a Search or Performance Max campaign from serving on queries tied to a brand you want to avoid, including misspellings and subsidiary brands. [M]
- [**audience signal**](14-glossary.md#audience-signal): a suggestion you give a Performance Max campaign about which audiences may convert; it is not a hard target and delivery can go beyond it. [M]
- [**audience segment**](14-glossary.md#audience-segment): a group of people Google Ads can target, observe, exclude or use as a signal, built by Google or from what you supply. [I]
- [**data segment**](14-glossary.md#data-segment): an audience segment built from your own data, such as website visitors, app users, YouTube viewers or uploaded customer lists. [I]
- [**Customer Match**](14-glossary.md#customer-match): showing ads to people who gave your business their contact details, by uploading your first-party list for Google to match to Google accounts. [M]
- [**optimized targeting**](14-glossary.md#optimized-targeting): lets Google reach people beyond the audiences you picked when it finds people likely to perform better; your audiences are hints, and it is on by default. [M]

## 2. Mechanics

### 2.1 Keywords and match types

#### What a keyword and a match type are
A [**keyword**](14-glossary.md#keyword) is the word or phrase you add to an ad group to tell Google Ads which searches your ad may appear for. A keyword can contain up to 10 words. [M] A [**match type**](14-glossary.md#match-type) is the setting on each keyword that controls how closely a person's search must relate to that keyword before your ad is eligible. Google Ads has three match types: exact, phrase and broad. [M] The text a person actually types into Google is called a [**search term**](14-glossary.md#search-term); a keyword and a search term are different things, and the match type is the rule that links them (section 2.4 shows how to read the two side by side). [I]

Sources: F1, F68, F289, F311

#### The three match types

| Match type | How you write it | What it lets through | Where the control sits |
|---|---|---|---|
| [**Exact match**](14-glossary.md#exact-match) | Square brackets, e.g. `[running shoes]` [M] | The narrowest reach. Starting with exact match keywords gives the most control over who sees your ad. [M] Exact match is still allowed to match close variants (below). [M] | Most control, least reach. Using only exact or phrase keywords can limit reach. [M] |
| [**Phrase match**](14-glossary.md#phrase-match) | Quotation marks, e.g. `"running shoes"` [M] | Searches that keep the keyword's meaning. Word order still matters, and the ad does not show when a change of wording changes the meaning [M] (the close variants page lists reordered words for phrase match; see below). [M] | Middle ground. [I] |
| [**Broad match**](14-glossary.md#broad-match) | No symbols, e.g. `running shoes` [M] | Reaches every search that exact and phrase match reach, plus more. [M] It is the only match type that can use all available signals. [M] | Widest reach. It is also the default (see below). [M] |

Illustration of the difference (our own example, not a Google list; the system decides each real match) [I]: for the keyword `running shoes`, an exact match keyword is meant for that search and its close variants such as a plural or a misspelling; a phrase match keyword is meant for searches that still carry that meaning, possibly with extra words around it; a broad match keyword can also reach related searches that do not contain those words at all, because it draws on signals beyond the words.

Sources: F1, F2, F6, F56, F57, F89, F90, F91, F142

#### Close variants: what "exact" really means
All keyword match types match [**close variants**](14-glossary.md#close-variant) by default, and advertisers cannot opt out. [M] For an exact match keyword, the close variants can include misspellings, plurals, reordered words, changes to function words (small connecting words such as "in" or "for"), implied words, synonyms and searches with the same intent. [M] The language used for close-variant matching is detected from the language of the person's search. [M] Practical consequence: an exact match keyword is not a promise that only that exact string triggers your ad. Check the search terms report (section 2.4) to see what it actually matched. [I] For exact match, Google limits implied words, synonyms and same-intent matching to a listed set of 27 languages. [M] For phrase match, only closely related syntax applies in all languages; reordered words, function words, implied words, synonyms and same intent are limited to the listed languages. [M] The close variants page lists reordered words for phrase match, while the phrase match update page says word order still matters. [M] We read these as pages that disagree. [I] The whole selection order is on one page: [which searches your ads can enter](reference/search-matching.md). [I]

Keywords that contain an ampersand (&) or an accent mark (á) count as different keywords from their plain versions, for example sidewalk cafe and sidewalk café. [M] One help page for broad match keywords advises adding both singular and plural forms (wine and wines); this sits uneasily with the close-variant rule above, and no page found reconciles the two (see "What is not known"). [M]

Sources: F93, F107, F143, F144, F444, F1247, F1248, F1249

#### Broad match is the default
A keyword with no match option set is treated as broad match, so plain text typed into the keyword box becomes a broad match keyword. [M] The reason given is that broad match is the most comprehensive type. [M] To change one, edit its match type in the Match Type column and choose Broad Match, or bulk-convert through Change match types and Upgrade to broad match (if Upgrade is not offered, choose Change all match types and select broad match). [M] Each keyword can use one or more matching options. [M]

Sources: F32, F33, F34, F36, F37, F79, F82, F112, F113, F135

#### Why broad match behaves differently: signals
Exact and phrase match must meet extra matching requirements and cannot use the additional signals that broad match uses. [M] The signals named on Google's pages are landing pages, other keywords in the same ad group, previous searches and the person's location; broad match is the only keyword match type that uses all of them. [M] Because broad match can find searches the keyword text never mentions, Google recommends pairing it with [**Smart Bidding**](14-glossary.md#smart-bidding) (automated bidding that uses many signals to set a bid for each auction, covered in section 2.2), so that each query is bid on according to your performance goals. [M] Layering broad match with Smart Bidding can increase the volume of relevant queries while pursuing your goals. [M] Responsive search ads with several headlines and descriptions let Google Ads learn which combinations work, especially with broad match. [M] Google's help page states that 62% of advertisers using Smart Bidding use broad match as their primary match type. [M] The pages give no sample or period for that figure (as of December 2026). [I]

Google's own pages also name cases where exact or phrase match may suit better: campaigns where matching only specific searches is mandatory under industry regulation, such as finance or pharma. [M] For a goal of showing the ad 100% of the time on brand searches, Google suggests target impression share bidding with exact or phrase match. [M] Google's page on a customer case study reports that Amity University Online saw a 2.5x higher conversion rate and 10% more admissions after using broad match with Smart Bidding; this is an advertiser-reported result with no conditions given. [M]

Sources: F56, F57, F58, F60, F61, F62, F63, F64, F65, F66, F67, F69, F75, F92

#### Broad match modifier: retired
The old **broad match modifier** (BMM) let advertisers put a plus sign in front of words, for example `+running +shoes`, to force those words to appear. [M] It is no longer a separate match type. [M] Key rules from Google's help page:

1. New keywords cannot be created with the +keyword notation, and new BMM keywords cannot be created. [M]
2. Existing BMM keywords keep serving and behave as phrase match keywords. [M] Phrase and legacy BMM keywords share the same updated phrase-matching behavior in every language. [M]
3. Keywords that had the modifier on only some words now behave fully as phrase match. [M] Modifiers now apply to every word in a keyword, not only some of its words. [M]
4. No action is needed to see these changes. [M] The changes do not affect exact, broad or negative keywords. [M]
5. Editing the text of a legacy BMM keyword converts it to phrase match notation when saved. [M]
6. You can convert BMM keywords yourself through Change match types, then Change broad match modifier keywords; in Google Ads Editor, the Fix prompt converts selected BMM keywords to any match type. [M] Converting creates new keywords and removes the old BMM keywords, and the new keywords start with fresh statistics because old BMM statistics do not carry over. [M]
7. Phrase and legacy BMM keywords get no separate preference in the auction. [M]
8. Phrase keywords may see higher traffic volume after the change, so monitor the search terms report. [M]
9. With Smart Bidding, Google suggests considering converting phrase and BMM keywords to broad match. [M]

Outside Search: on the Display Network every keyword counts as broad match only, so plurals and misspellings need no separate keywords. [M] Video campaigns, including YouTube search, use only exact, phrase and broad; BMM counts as broad there and was not affected by the change. [M]

Sources: F3, F4, F5, F7, F8, F9, F10, F11, F12, F13, F14, F15, F16, F17, F18, F19, F20, F21, F22, F102, F383

#### Where keywords and match types sit in the product
- Add keywords for Search campaigns from the Keywords item in the Audiences, keywords and content menu. [M] The Keyword column is hidden by default; turn it on through the column icon, then under Attributes check Keyword and select Apply. [M]
- You can edit the match type of existing keywords to broad, phrase, exact or negative. [M] In a Search campaign, click the pencil icon next to the keyword. [M] Edits other than enable, pause or remove are applied with the Apply button. [M]
- Editing a keyword's text or match type removes the original keyword and creates a new one. [M] Statistics for the original can be seen by changing filters to include removed keywords, and an edited keyword shows in reports only if it has statistics in the selected period. [M]
- Bulk edit can change bid strategy, bid, budget or match type across all selected items; the selected count may differ from the confirmed count, especially when items are filtered by a performance metric. [M]
- The Google Ads mobile app also lets you enter a keyword with a match type and change either later. [M]

Sources: F97, F98, F101, F125, F126, F130, F131, F132, F133, F134, F138, F139, F290

#### How exact keywords compete with other campaigns
When a search matches an exact keyword in a Search campaign, that keyword is prioritized over Performance Max (Google's campaign type that serves across channels from one set of assets). [M] The pages word the rule in two ways: one says a Search keyword that exactly matches the query, in any match type, takes priority over Performance Max; another says an identical exact match keyword in a Search campaign beats any broad or phrase keyword and a Performance Max campaign. [M] In the keyword prioritization order, rank 1 is an exact match keyword identical to the search term. [M] Search themes (a Performance Max input, covered in 2.7) rank with the same priority as phrase and broad match keywords. [M] A keyword can also be ineligible in Search, for example when every ad or landing page in its ad group is disapproved, and then the search can be served by Performance Max instead. [M]

Sources: F23, F24, F47, F59, F72, F136, F137, F348, F436

#### Common mistakes
- Treating exact match as literal: it matches close variants (above). [I]
- Making keywords too specific, which may reach fewer people than you want, or too general, which may need higher bids when competition is strong. [M]
- Using only exact and phrase keywords and then wondering why reach is limited. [M]
- Using the keyword diagnostic tool on a phrase or broad keyword and assuming it tests that type: it tests only the exact match version. [M]
- Making many changes at once while automated bidding learns (see 2.2). [M]

Sources: F94, F95, F142, F146

### 2.2 Broad match with Smart Bidding

#### The bidding strategies involved
[**Smart Bidding**](14-glossary.md#smart-bidding) is Google's set of automated bidding strategies that use many contextual signals to set bids for each auction; Google recommends it. [M] Conversion-based strategies adjust bids to get the most conversions within budget. [M] A *conversion* is an action you have told Google Ads to count (a sale, a lead form); see the conversions module for how to define one. [I] Three terms you will meet:

- **Maximize conversions / Maximize conversion value** without a CPA or ROAS goal spends up to the daily budget to get as much conversion volume or value as possible. [M]
- **Target CPA** (cost per acquisition, the average cost you aim to pay per conversion) and **Target ROAS** (return on ad spend, conversion value divided by cost) add a goal to that. [I] Worked example: 40 conversions for $1,000 is a CPA of $25; $5,000 of conversion value on $1,000 of spend is a ROAS of 5.0 (500%). [I]
- **Manual CPC** (cost per click) lets you set a maximum price for each click on your ads. [M] It does not use the learning described here. [I]

With Smart Bidding on Search campaigns, Google prioritizes better-performing keywords to reach campaign goals. [M]

Sources: F181, F184, F196, F197, F199, F430

#### The broad match campaign setting
Google has a campaign-level setting called **Broad match keywords**. The facts below come from Google's help page.

1. **What it does.** It makes a Search campaign use only broad match keywords. [M] It is available only with conversion-based or conversion-value-based Smart Bidding, and broad match keywords require such a strategy. [M] Google recommends using broad match with Smart Bidding. [M]
2. **Prioritization.** With the setting on, keywords are prioritized as if both a broad and an exact version existed. [M] If the same keyword is exact match in another campaign, the one with the highest Ad Rank goes to the auction. [M] This changes things only for searches identical to a keyword. [M]
3. **Turning it on.** For a new campaign, select On in the Broad match keywords card under Campaign settings. [M] For an existing campaign, use the Edit dropdown on the Settings table toolbar and select Broad match keywords. [M] With the setting on, all newly added keywords use broad match. [M] After enabling, converted non-broad keywords show status Removed but keep visible historical stats. [M]
4. **Turning it off.** Choose Off: Use keyword match types in the dropdown. [M] Campaigns with all broad keywords but without the setting are not affected by it. [M]
5. **After off or moving to AI Max.** Broad keywords are no longer treated as exact in prioritization. [M] To keep exact-match prioritization in AI Max (section 2.5), add copies of exact keywords; converting broad to exact removes historical keyword stats. [M]
6. **Reporting.** With the setting on, broad keyword stats can be broken down by the narrowest match type that would have reached the traffic. [M]
7. **Upgrade to AI Max.** Google's page banner, still in the future tense when read on 17 December 2026, says that starting in September 2026 campaigns using the campaign-level broad match setting will automatically be upgraded to AI Max. [M] Check in your account whether the upgrade has already happened before relying on points 1 to 4.

Sources: F38, F39, F40, F41, F42, F43, F44, F45, F46, F48, F49, F50, F51, F52, F53, F186, F35, F1250

#### How broad match reads a search
Two Google engineers wrote in March 2023, on Think with Google, that broad match began with hand-written synonym lists, and that large language models trained on billions of pieces of text now let it interpret the intent of a search, including word order ("London to Paris" against "Paris to London") and users who switch languages [M]. The same article says broad match is most effective with Smart Bidding, and that for broad match, which of two ads from one advertiser to show was previously decided by looking at Ad Rank, and now takes supporting information, such as other keywords in the ad group and the landing page, even more into account [M]. This agrees with Google's help page of 23 September 2021, which says relevance signals (the meaning of the search, of all keywords in the ad group and of the landing pages) are considered in addition to Ad Rank when choosing among eligible keywords [M], and with the current help page, which says the system selects the best combination of relevance and Ad Rank [M]. In the sources we read, we found no Google publication of how the language model chooses searches.

Sources: F1255–F1258, F1260, F1264

#### One keyword, several match types
Using the same keyword in several match types splits the data Smart Bidding works with and can reduce performance; with Smart Bidding, using multiple match types gives no additional benefit. [M] Smart Bidding already accounts for device, so separate device campaigns add nothing. [M] Google also advises moving ad groups that hold a single keyword into themed ad groups so the account suits Google's AI. [M]

Sources: F188, F189, F190, F241

#### Changing things while the system learns
After significant changes to an existing campaign, allow a learning period of 1-2 weeks or at least one full conversion cycle (the time between a click and the conversion it leads to). [M] Frequent changes to budget, bid strategy or campaign status during the initial learning period can reset learning and cause performance swings. [M] When adjusting a campaign with abnormal performance, wait 1 to 2 conversion cycles between changes; the Explanations tool helps investigate large changes. [M] To get the full capabilities of AI Max, use a conversion or conversion-value bidding strategy. [M] Google reports that campaigns using Smart Bidding Exploration saw on average 18% more search query categories with conversions and 19% more conversions; the page gives no sample or period. [M] A Google case study reports Mitsubishi Motors saw a 107% increase in ROAS after enabling value-based bidding (advertiser-reported). [M]

Sources: F25, F26, F70, F71, F191, F192, F194

#### Common mistakes
- Turning the setting on and then expecting old keyword statistics on the converted keywords: converted non-broad keywords are removed and the new broad ones start fresh. [I]
- Stacking exact, phrase and broad versions of the same keyword under Smart Bidding. [M]
- Comparing results before the learning period ends. [M]

Sources: F26, F186, F188

### 2.3 Negative keywords

#### What a negative keyword does
A [**negative keyword**](14-glossary.md#negative-keyword) tells Google Ads not to show your ad for searches that contain a term you do not want, such as jobs or services you do not offer. [M] Each negative keyword has its own match type, but negative match types work differently from positive ones: negative keywords do not match close variants or other expansions. [M]

Sources: F216, F276, F319

#### Negative match types
Search campaigns accept broad, phrase and exact negatives. [M] In Search you choose the type with symbols typed with the keyword (quotation marks for phrase, square brackets for exact, nothing for broad); in Display and Video campaigns every negative is broad and the type cannot be changed. [M] At account level you can instead set the type in the Match type column or with the drop-down in the edit view. [M]

| Negative type | Written as | It blocks the ad when | It does not block | Example |
|---|---|---|---|---|
| Broad | `house` [M] | The search contains all of the negative's words, in any order [I] | Searches containing only some of the words [M] | `-house` blocks "house" searches but not "blue houses", because a plural is a different word [M] |
| Phrase | `"wine bottle"` [M] | The search contains all its terms in the same order, even with extra words around them [M] | Searches with the words in another order [I] | Blocks "red wine bottle gift" [I] |
| Exact | `[bottle opener]` [M] | The search is exactly those terms in that order, with no extra words [M] | The phrase plus extra words [M] | Blocks "bottle opener" but not "electric bottle opener" [I] |

Because negatives do not match close variants, you must add synonyms and singular or plural forms yourself. [M] Casing and misspellings are covered automatically. [M] A negative keyword that overlaps with a regular keyword stops the ad showing, so check new negatives against the keywords you want. [M]

Sources: F74, F85, F86, F87, F96, F110, F111, F115, F116, F119, F120, F121, F122, F145, F235, F277, F278, F299, F308, F322, F114, F27

#### What you can type
Negative keywords may use three symbols: ampersand (&), accent mark (á) and asterisk (*); the asterisk can be added only to negatives. [M] Periods are ignored. [M] These symbols are rejected with an error: , ! @ % ^ () = {} ; ~ ` <> ? \ |. [M] The site: operator is removed, so the rest of the keyword is used; a minus (-) at the front is ignored; search operators such as OR are ignored. [M] Length: a negative keyword stops working for searches longer than 16 words when it appears after the 16th word; before October 2019 the limit was 10 words. [M] Worked example: a 20-word search whose only negative term sits at word 18 can still trigger the ad. [I]

Sources: F280, F281, F282, F283, F284, F291, F293, F286, F364, F365

#### Where negatives live: levels and limits

| Level | What it is | Limits and notes |
|---|---|---|
| Ad group | Negatives added inside one ad group. [M] | Google recommends at least 3 per ad group. [M] |
| Campaign | Added from Keywords, then Negative keywords. [M] | One negative list can be applied to multiple campaigns (up to 1,000 at one time, up from 200). [M] |
| Negative keyword list | A shared set you create once and apply to campaigns. [M] | Up to 20 lists per account, up to 5,000 negatives per list (Google says subject to change). [M] That is at most 100,000 list keywords per account. [I] |
| Account | Applies automatically to eligible search and shopping inventory in Search, Performance Max, App, Shopping, Smart and Local campaigns. [M] Found under Settings, Account Settings, Negative Keywords. [M] | Up to 1,000 per account; match type set in the Match type column. [M] |

For Display and Video ads, only 1,000 account-level negatives are considered, and negatives are less precise on the Display Network than on Search. [M] On Display, negatives make an ad less likely to appear on sites whose content matches. [M] Negative lists cannot be excluded from Smart Display campaigns (keywords there are excluded manually only), and they cannot be applied to App campaigns directly. [M]

Managing lists:
1. Enter negatives one per line when creating a list. [M]
2. Apply lists from Exclusion lists in the Shared library (Tools menu); to add a list to several campaigns, select them, then Edit, Edit targeting, Add negative keyword lists. [M] A list does nothing until applied to specific campaigns. [M]
3. Editing a list changes it in every campaign that uses it. [M]
4. A list cannot be deleted while used in at least one campaign: remove it from each campaign first. [M]
5. Lists created in a manager account are added to the Shared library of all client accounts by default, and must be added to each client account from its Shared library before applying. [M]

Change history under Campaigns in the main menu shows when a negative was applied, and an unapplied list can be why a keyword is not blocked. [M]

Sources: F227, F228, F229, F230, F275, F285, F294, F295, F296, F298, F303, F304, F312, F313, F314, F315, F316, F317, F318, F320, F321, F324, F325, F326, F327, F328, F330, F331, F332, F333, F334, F335, F336, F337, F338, F349, F350, F351, F352, F353, F366, F367, F368, F369, F221

#### Negatives in Shopping, Performance Max, AI Max, Smart and Final URL expansion
- **Shopping:** create the campaign first; negatives can be at campaign or ad group level. [M]
- **Performance Max:** can use account-level negatives; negatives can also be added to all campaigns or to one Performance Max campaign. [M] Campaign-level negatives first launched with a limit of 100 per campaign and the limit was raised to 10,000 (dated 9 April 2025). [M] Campaign negatives apply only to Search and Shopping inventory. [M] Google calls negatives highly restrictive here, so use them only for essential brand safety or to block irrelevant terms. [M] A tool predicts performance before you add negatives (up to 10 keywords at a time, currently Performance Max only, as of December 2026). [M]
- **AI Max:** negatives are still respected. [M] Wait at least 2 weeks after enabling AI Max before changes such as adding negatives. [M]
- **Final URL expansion** (letting Google choose landing pages beyond the ones you list; see 2.5) stays on while you block queries with account-level or campaign-level negatives. [M] Pages can also be excluded with URL exclusions or URL parameter rules, or with campaign-level brand exclusions. [M]
- **Smart campaigns:** negative keyword themes do not match close variants, and too many reduce reach. [M]
- **"Near me":** to stop ads for Google Maps "near me" searches, add "near me" as a negative. [M]

Sources: F217, F218, F224, F232, F240, F247, F248, F255, F256, F257, F260, F261, F264, F265, F266, F267, F269, F270, F271, F272, F305, F306, F323

#### How to find negative candidates
The two main tools are Keyword Planner and the Search terms report. [M] Add search terms not relevant to what you sell as negatives. [M] In the report, tick the term or landing page and choose Add as negative keyword or Add as negative URL. [M] Negatives added from the search terms report to a Search campaign default to exact match. [M] Check results about 24 hours after adding exclusions, since the report does not update hourly. [M] Use negatives sparingly, only when a term consistently underperforms across all campaigns, and monitor reach and performance. [M]

Common mistakes:
- Too many negatives reduce the customers reached; they can block traffic that performs well. [M]
- Blocking terms that overlap your own keywords. [M]
- Assuming a negative covers synonyms or plurals. [M]
- Leaving lists unreviewed; Google says to review them so they do not block relevant traffic. [M]

Sources: F104, F234, F238, F258, F262, F263, F287, F300, F301, F354, F361, F419, F428, F433, F329

### 2.4 Search terms report and keyword research

#### Reading the search terms report
The [**search terms report**](14-glossary.md#search-terms-report) shows which searches trigger your ads and how those searches perform. [M] It sits under Search terms in the Campaigns menu, or under Insights and reports in the Campaign menu. [M] The Keyword column is hidden by default; turn it on. [M] The match type shown for a search term can differ from the keyword's match type, because broader keywords can match narrower searches. [M]

Views (top right corner): Search terms; Search terms and ad combinations; Search terms from Dynamic Search Ads; Search terms and landing pages from Dynamic Search Ads. [M] Dynamic Search Ads (ads built from your website, section 2.6) show no keyword and always show as Exact match, since they use no match types; view them in the DSA report. [M] The landing page URL shown is the final URL after redirects. [M]

AI Max (2.5): add the Source column to see its matching; the bottom of the keywords report has two aggregate rows for AI Max performance; filtering by match type AI Max may show lower numbers; if the AI Max report is missing, the data is under Search terms and ad combinations. [M] For Performance Max, choose Search terms and landing pages for Performance Max in the dropdown; data starts from March 2023; reporting is available for all Performance Max campaigns and through the API (dated 7 August 2025). [M]

Limits: terms with too little query activity are left out to protect privacy. [M] Store visits and store sales conversions cannot be used with it. [M] Search terms insights labels use the last 56 days, and conversions are processed differently there than in the report. [M] Check exclusions about 24 hours after adding. [M]

A help page for travel search campaigns advises reviewing search terms and item group performance every 1 to 2 weeks and prioritizing conversion goals over strict keyword relevance. [M] Smart campaigns: select irrelevant terms in the report and click Add to negative keyword themes. [M] One page says keywords and negatives cannot be added directly from the report (see "What is not known"). [M]

Sources: F99, F100, F380, F381, F382, F389, F390, F391, F395, F396, F397, F398, F399, F400, F402, F403, F404, F405, F406, F407, F412, F413, F414, F416, F417, F419, F438, F439, F440, F441, F442, F97

#### Keyword Planner
Keyword Planner gives keyword ideas and traffic estimates for Search Network campaigns. [M] Aim for at least 25 keyword ideas before organizing; a saved plan needs at least 25 to be submitted; keywords marked In plan are not active until you implement the plan. [M]

- Historical statistics such as average monthly searches are shown only for exact match keywords; search volume counts only exact matches, while estimated impressions follow your selected match types. [M]
- Forecasts use one week of data averaged into a daily figure (worked example: 700 clicks in the week gives 100 a day). [M][I] They account for bid, budget, seasonality and historical ad quality. [M]
- New accounts get forecasts based on average data for all advertisers until they have enough of their own. [M]
- Forecasts cover the Search Network only and do not account for competition between your campaigns. [M]
- The default bid falls back to the average maximum CPC across manual-bidding ad groups in the same currency. [M]
- The top of page bid high range approximates the 80th percentile of bids advertisers have historically paid. [M]

Sources: F30, F31, F105, F106, F302, F385, F420, F421, F422, F423, F424, F425, F432

#### Refining keywords and bids
- Filter keywords with a click-through rate below 1% (about 1% or higher is generally good on Search) or a Quality Score below 3 (5 or higher is generally good). [M]
- Lowering CPC bids on poorly performing keywords moves budget toward better ones. [M] Under manual CPC set and fine-tune max CPC bids; bids meeting first page estimates help ads show on the first page. [M] With automated bidding the Max. CPC column has no pencil button. [M] Keywords with zero impressions or clicks are not in the Statistics report. [M]
- Impression share (share of eligible impressions you received): exact match impression share data exists for Search Network campaigns only; if low only on broad searches, run a search term report. [M]

Sources: F81, F88, F288, F409, F418, F426, F427, F434, F435, F117, F118

### 2.5 AI Max for Search

#### What AI Max changes
A standard Search campaign shows your ad when a search matches a [**keyword**](14-glossary.md#keyword) you chose, according to its [**match type**](14-glossary.md#match-type). **AI Max for Search** (a package of AI features that you switch on inside an existing Search campaign) loosens that link in three separate places: which searches can trigger the ad, what the ad text says, and which page of your website the ad sends people to. The three features are called **search term matching**, **text customization** and **Final URL expansion**. Each one can be reviewed, limited or removed on its own, so AI Max is best read as three levers, not one switch.

Two limits come first. AI Max search term matching does not work with manual CPC bidding (you set the maximum price per click yourself), so the campaign needs an automated bid strategy [M]. One Google help page says AI Max is not yet available in the Google Ads API or in Google Ads Editor (the same answer says support was expected later in 2025 and that the article would be updated, so it is probably stale [I]), so switching it on or off, or changing text customization and brand settings, through those tools may produce errors [M]. Pages disagree: Google's developer page describes turning it on in the API with `Campaign.ai_max_setting.enable_ai_max` and refers to API versions 25 and 26 [M]. Editor support is not stated on either page. If you switch AI Max off, every AI Max feature stops in that campaign and performance may change; if you switch it back on, the settings return exactly as you left them [M].

Sources: F489, F667, F669, F670, F1251

#### Lever 1: search term matching
A **search term** is the exact words a person typed. With ordinary keywords, a search term reaches your ad only if a keyword matches it. With search term matching, the campaign can also serve for search terms that none of your keywords match under their match type [I]. The platform tags these clicks so you can find them: in the tracking parameters, a click where the keyword's match type value is `e` (exact), `p` (phrase) or `b` (broad) and the search term match type value is `a` came through AI Max expansion; the same keyword values with a search term match type that is not `a` came through standard keyword matching [M].

Worked example [I]: a campaign got 2,000 clicks last month. Filtering for the expansion pattern above returns 400 clicks. Expansion share = 400 ÷ 2,000 = 20%. The other 1,600 clicks (80%) came through your keywords the normal way. Compare cost per conversion for the two groups before deciding whether the expansion traffic is worth keeping.

Google's 6 May 2025 post says search term matching expands your keywords through broad match and keywordless technology, that Google AI learns from your existing keywords, creative assets and URLs to decide which extra searches to show on, and that keyword and keywordless matches are prioritised as in Search and Performance Max [M]. Google's help pages say, and the post repeats, that advertisers who activate AI Max in Search campaigns typically see 14% more conversions or conversion value at a similar CPA or ROAS, without a baseline, sample size, period or method [M]. It gives 27% for campaigns where more than 70% of conversions or value came from exact or phrase match keywords, from Google internal data in 2025 for non-Retail advertisers [M]. It does not say how queries are chosen or how keywordless matching works [M]. The [G-07 maths page](maths/ranking-stack.md) works the 14% into units.

Search term matching can be turned on or off per ad group, and when you build an experiment you can set it (and asset optimization) differently for individual ad groups in the treatment arm [M]. The experiment itself is explained below.

Sources: F489, F491, F519, F520, F1259, F1261–F1263, F1265, F1266

#### Lever 2: text customization
**Text customization** lets the campaign read your landing page and generate extra Search text assets (headlines and descriptions) for the ad. It is on by default [M]. An AI Max ad may also reuse your existing ad copy when that copy is relevant to the query and to the ad's URL [M]. Some assets, such as grammar fixes or special offers, are fully automated: you cannot create, edit or customize them [M].

Because you did not write these assets, Google states that you remain responsible for checking that landing page content and every dynamically generated asset is accurate and complies with policy [M].

Google's plan, announced on 8 December 2025, was to expand the AI Max "text guidelines" beta (rules that exclude specific terms and set boundaries on brand messaging) to all advertisers in the first quarter of 2026 [M]. As of December 2026, check your account to see whether the option is visible.

Sources: F451, F452, F486, F506, F554

#### Lever 3: Final URL expansion
Every ad has a **Final URL**: the page a person lands on after clicking. With [**Final URL expansion**](14-glossary.md#final-url-expansion) on, Google may replace your Final URL with a page it judges more relevant to the search and generate a matching dynamic headline and description [M]. It is on by default, and Google recommends keeping it on when text customization is on [M]. For Performance Max (a campaign type that runs across all Google channels from one set of assets), Google reports an average rise of more than 9% in conversions or conversion value from Final URL expansion at a similar CPA or ROAS [M].

How the pieces fit together: the page the AI picks is the page whose content the generated text is written from [I]. That is why page feeds require text customization to be on [M].

Sources: F450, F453, F458, F470

#### Choosing how far the AI may roam
The table lists the controls the help pages describe for limiting which pages receive traffic.

| Your goal | Setting | What happens | Cost of the choice |
|---|---|---|---|
| Keep expansion but stay away from some pages (for example blog or FAQ pages) | Final URL expansion on, plus URL exclusions or URL parameter rules | Those pages are not targeted | Exact URL exclusions are case-sensitive, so a capital letter makes a different URL [M] |
| Guide the AI toward some pages | Final URL expansion on, plus URL contains rules | The rules guide the AI but do not restrict matching to those pages [M] | Pages outside the rule can still be used |
| Use only one category of pages | Final URL expansion off, plus URL contains rules | Matching is restricted to pages in that category [M] | Less discovery by the AI; Google says concentrating on one section may limit overall performance |
| Use only a fixed list of pages | Final URL expansion off, plus a page feed (a list of URLs you supply) | Matching is restricted to the listed URLs [M] | Maximum control, less AI discovery; the page feed needs text customization on |
| One landing page is the only way to convert | Final URL expansion off | Only your Final URL is used | Google lists this option and marks it not recommended |

The AI Max ruling worth remembering: URL inclusions limit ads to your chosen URLs only when Final URL expansion is off. With both on, Google may also use other URLs it predicts will perform. Performance Max "URL contains" rules behave the same way [M].

Where you set these in the product (as of December 2026): URL inclusion rules (URL contains, custom labels) are in the URL Inclusions tab of the Keywords page; URL exclusions are in the URL Exclusions tab of the same page and can also be added from the landing pages report [M].

Common mistake: assuming that a "URL contains" rule is a fence. With expansion on, it is only a hint.

Sources: F454, F455, F456, F457, F458, F459, F460, F461, F462, F502, F503, F504, F505, F521, F677, F678

#### Pinned assets
In a responsive search ad (an ad assembled from several headlines and descriptions you supply), **pinning** fixes an asset in a chosen position. If text customization and Final URL expansion are both on, AI Max does not respect pinned assets. It also ignores pins when URL inclusions are provided. If you need pinned assets to be honored, do not use Final URL expansion or URL inclusions [M].

Sources: F487, F488, F668

#### Brand lists inside AI Max
Brand inclusions and brand exclusions (explained fully in section 2.7) are applied in the AI Max settings panel, at campaign or ad group level. Brand lists themselves are managed under Tools, then Shared library, then Brand lists [M].

Sources: F675, F676

#### Competition with Performance Max
If one query could match both an AI Max for Search campaign and a Performance Max campaign, the one with the highest Ad Rank serves [M]. (Ad Rank is the score the auction uses to order ads; see [module 01](01-system-model.md).)

Sources: F485

#### Reporting: what you can see
- The asset report marks text assets created by text customization as "Google AI" in the Added by column; the ad-level asset report does the same [M].
- The landing pages report has a Selected by column that shows whether AI Max chose the URL [M].
- Updated reporting (from 7 August 2025) shows assets served through Final URL expansion, and you can remove them [M].
- In the Google Ads interface you cannot remove Google-customized text assets in bulk; bulk removal is possible only through the Google Ads API or Google Ads Editor [M].

Sources: F495, F496, F497, F498, F499

#### Testing AI Max
The one-click AI Max experiment creates a 50/50 split test of your base Search campaign against an AI Max treatment arm [M]. A 50/50 split means each arm receives about half of the eligible auctions. Google's experiment guidance recommends running at least 4 to 6 weeks, longer when conversions are delayed, and waiting one to two conversion cycles before judging; Performance Max pages say to let a campaign run at least 6 weeks [M]. (A conversion cycle is the typical time from first click to conversion.)

Sources: F653, F671

#### Mistakes to avoid
1. Turning on Final URL expansion with a pinned-asset plan: the pins will be ignored.
2. Using URL contains rules as a restriction while expansion is on.
3. Assuming you can bulk-delete generated text in the interface; you cannot.
4. Using manual CPC and expecting search term matching to work.

### 2.6 Dynamic Search Ads

#### What a Dynamic Search Ad is
A **Dynamic Search Ad** (DSA) is a Search ad that is matched to a search by reading your website, not by a keyword you chose. DSA targeting does not use keywords [M]. Google generates the Final URL automatically, and website changes reach DSA when its web index updates [M]; in practice it compares the indexed pages with the search term and writes the headline from the page [I]. You write the description lines and decide which parts of the site are eligible [I].

Why the system works this way: a keyword list can only cover the searches you thought of. A site-reading system can cover searches that match a page you never wrote a keyword for, which is useful for a large or frequently changing catalogue [I].

Status as of December 2026: Google states that starting in February 2027, campaigns that use Dynamic Search Ads will be automatically upgraded to AI Max [M]. Plan for the AI Max controls in section 2.5 to apply to those campaigns.

Sources: F566, F576, F580, F594

#### What the website must be like
A DSA campaign needs a website domain and a language that match the pages you want to target, and the language must match the site's language [M]. The following sites cannot be used or may not serve [M]:

| Site situation | Result |
|---|---|
| Domain that redirects to a different domain | Cannot be used |
| Most content behind a login | Cannot be used |
| Mostly flash content or images | Cannot be used |
| Few pages indexed by Google | Cannot be used |
| Sensitive verticals such as pharmaceutical, gambling and adult | May not serve |

If your URL works only with www, enter the www version in the campaign settings [M]. DSA also needs optimized landing pages and enough eligible pages to serve [M].

Sources: F513, F581, F582, F583, F584, F585, F586, F587, F617

#### Dynamic ad groups, targets and page feeds
A dynamic ad group needs two things before the ad can run: the Dynamic Search Ad text and **dynamic ad targets** (the rules that say which pages the ad group may use) [M]. Targets can be categories Google builds from the site [I], or custom targets, which must be formatted in a way the system understands [M]. Targets can overlap: then the most targeted one may serve, or traffic may split between them [M]. A **page feed** is a list of URLs you supply; Google crawls the pages on it [M].

Tracking: the tracking template must include a ValueTrack parameter such as `{lpurl}` that inserts the final URL, because Google generates that URL, not you [M].

Sources: F575, F588, F589, F592, F595, F596

#### Timing: how fast changes take effect
| Event | Time stated |
|---|---|
| New campaign, domain not used in another active DSA campaign | May take 24 to 48 hours to start serving |
| New campaign, domain already used in other active DSA campaigns | May start serving within 8 hours |
| Website changes appearing in DSA | When the web index updates, typically 7 to 10 days |
| New pages added to a page feed | Crawled within a day, then recrawled up to every 21 days |
| A large page feed | Up to 10 days to finish crawling |
| Website coverage column for a new dynamic ad group | Up to 72 hours to appear |

Worked example [I]: you change a product page's title on day 0. Through the web index, the ad may still use the old title until day 7 to 10. If the page is in a page feed, a recrawl may take up to 21 days after the previous crawl. Do not judge the change before day 21.

Sources: F591, F594, F595, F596, F597, F598

#### Controlling where DSA shows
- **Exclusions** can be set by category, page content, page title or URL [M]. A new page can start serving before DSA has categorized it; once it is categorized, it stops serving in campaigns that exclude its category [M].
- **Negative keywords** still affect when DSA appears, even though DSA does not use keywords [M]. Do not add your brand term as a negative broad match keyword in DSA, because you will lose serving opportunities [M].
- **Overlap with keyword ad groups:** DSA can show in place of keyword ad groups when those keywords are active, paused or removed [M].
- **Location:** DSA can use the user's location signals to match a search term even when the user did not type the location [M].

Sources: F590, F593, F602, F603, F604, F605, F613

#### Fixing low traffic
Work down this list in order; each step removes one cause [I].
1. Is the site eligible (domain, language, indexing, login, redirects)? See the table above.
2. Is a dynamic ad group fully set up: ad text, targets, and are landing pages approved? A Search ad that does not trigger can have all creatives or landing pages disapproved, or its targeting not met [M].
3. Is the budget too low? A low budget reduces how often ads serve because spend is capped; a very low bid may rarely win auctions and gives no impressions [M].
4. Is the bid strategy starved? Automated bidding without enough conversion data, or with broken conversion tracking, can limit serving [M].
5. Are negatives or exclusions too broad? Review both [I].
6. Open diagnostic insights, which flag issues that limit serving and suggest fixes, and the Ad Preview and Diagnosis tool, which shows why a specific search term may not serve (its results can change over time) [M].
7. Wait out the timing delays in the table above before changing more.

Common mistakes: changing targets and budget in the same week (you will not know which helped); adding a brand negative in a DSA campaign; expecting a new page to appear in a few hours.

Sources: F526, F552, F614, F615, F616, F779

### 2.7 Search themes and brand controls

#### Search themes
Performance Max normally decides for itself which searches to enter, using your website, assets and conversion history. A [**search theme**](14-glossary.md#search-theme) is a word or phrase you add to a Performance Max asset group to tell that system which searches matter to you; it lets you add the words and phrases customers use to find your offerings [M]. Search themes are optional, and they add to the queries and placements Performance Max already predicts; they do not replace them [M]. Google presents them as a way to give the AI insight it cannot learn from your website alone [M].

Limits and rules:
- You can add up to 50 search themes per asset group. The limit was 25 before it was raised to 50 on 8 December 2025 [M].
- Themes should be distinct and should not overlap with each other or with closely related terms [M]. Reason: overlapping themes describe the same demand twice, so they add no new information [I].
- Search themes follow brand exclusions and negative keywords [M]. If a term is excluded, a theme containing it will not override that [I].
- Search themes can be changed after signup, but changes may affect how long the campaign takes to learn [M]. Avoid frequent changes in the early learning phase because they may prolong it [M].
- Google's foundation for a Performance Max setup is Final URL expansion on plus search themes; together they give Performance Max strategic guidance [M]. Google also recommends providing data about previous purchasers and using search themes in asset groups [M].

Common mistake: treating a theme like a keyword. A keyword restricts, while a theme is a suggestion that adds to what the system predicts. Performance Max does not limit ads to the audiences you select either [M].

Sources: F500, F501, F631, F633, F642, F643, F657, F658, F680, F681, F689, F692, F693, F475

#### Which wins: a keyword or a search theme?
When one search could be served by a keyword in a Search campaign and by a Performance Max search theme, the system ranks them [M]:
1. An exact match keyword identical to the search takes priority over search themes and other keywords.
2. Phrase and broad match keywords, or search themes, that are identical to the search term share the next priority; Google's pages say search themes have the same serving priority as phrase and broad match keywords.
3. If none is identical, AI relevance narrows the candidates first (set out in the campaign structure module). [M] When what is left ties, the ad or asset group with the highest Ad Rank is prioritized.

Worked example [I]: you sell trail running shoes. A Search campaign has the exact keyword [trail running shoes]. Your Performance Max asset group has the search theme "trail running shoes". A person searches exactly "trail running shoes": the exact match keyword wins. If your Search campaign instead has the phrase match keyword "trail running shoes", the phrase keyword and the theme share priority, so the higher Ad Rank wins. Because Ad Rank depends on bid and quality, you cannot know ahead of time which wins; this is why the Search campaign's reporting should be checked after you add themes.

Sources: F626, F632, F644, F645, F695, F696, F1252

#### Brand exclusions and brand inclusions
A **brand** here means a brand name Google recognizes [I]. A [**brand exclusion**](14-glossary.md#brand-exclusion) stops a Search or Performance Max campaign from serving on queries associated with a brand you want to avoid [M]. A brand inclusion does the opposite: it limits a Search campaign to queries associated with the brands you select [M].

How the system behaves:
- Brand exclusions automatically block brand name searches, common misspellings and related subsidiary brands [M]. A brand list matches a brand across several languages through the newest version of broad match, so you need not list separate spellings [M].
- If a campaign has both exclusions and inclusions, the exclusions take priority [M].
- For Performance Max, exclusions apply to both Search and Shopping inventory; you can choose to let Shopping ads keep serving for the excluded terms [M].
- Exclusions can be added to any new or existing Performance Max or Search campaign, and brand lists applied to campaigns carry no additional cost [M].
- Brand lists can be created at account level and then applied to individual campaigns [M]. Where they are stored: Tools, then Shared library, then Brand lists [M]. For AI Max, apply lists in the AI Max settings panel (section 2.5).

When to use which tool:
| Situation | Tool | Why |
|---|---|---|
| You run brand searches in a separate Search campaign and want Performance Max to stay off them | Brand exclusion on the Performance Max campaign | Google calls brand exclusions the most effective way to control how ads appear on searches for your brand; they also cover misspellings and subsidiaries [M] |
| Same, but you want to keep Final URL expansion on | Campaign-level brand exclusions | The page recommends them for excluding certain branded terms with expansion on [M] |
| You want to stop paying for clicks on your own brand in Performance Max | Brand exclusions, not negative keywords | Stated in Google's page for Performance Max [M] |
| You want a Search campaign to serve only on queries about specific brands | Brand inclusions | Restricts traffic to those brands [M] |
| You want to avoid a competitor's brand | Brand exclusion | Works for any brand, yours or a competitor's [M] |

Limits: brand settings limit campaign reach, so performance may decrease, and Google recommends using them only on campaigns that need them [M]. After adding exclusions, monitor their effect on reach and performance so valuable conversions are not missed [M]. Review brand exclusions and negative keywords together so they do not significantly restrict Search and Shopping inventory [M]. In sum: URL exclusions, page feeds, negative keywords and brand exclusions are the firm boundaries on where Performance Max can and cannot appear [M].

A different control with a similar name: Performance Max also has brand safety settings, namely brand suitability, placement and content suitability exclusions, which are about where ads may appear, not about brand search terms [M].

Common mistakes: excluding your brand and then wondering why total conversions fell (some of those conversions came from your brand traffic) [I]; adding a competitor brand as a search theme without checking trademark rules (see the claims to test below).

Sources: F549, F628, F629, F630, F646, F647, F648, F649, F650, F651, F652, F659, F660, F661, F673, F675, F679, F682, F683, F684, F685, F686, F687, F688

### 2.8 Audience signals

#### What an audience signal is, and what it is not
An **audience** is a group of people the platform can recognize: your customers, your website visitors, or people grouped by interests. An [**audience signal**](14-glossary.md#audience-signal) is a suggestion you give a Performance Max campaign about which audiences you think will convert. It is not a hard target. Adding audience signals is optional, but they can help Google Ads automation optimize for your goals [M]. Performance Max may show ads to people outside your signals if those people have a strong likelihood of converting [M], and Performance Max does not limit ads to the audiences you select [M].

Why the system works this way: Performance Max bids in real time on whatever inventory it predicts will deliver the most cost-efficient, highest return conversions [M]. A signal gives the model a head start on who to look at first, but the bid decision is still made from its own predictions [I]. Relevant audience lists used as signals can speed up the machine learning and improve results [M].

Contrast with a hard target:
| Setting | What it does to reach | Where it applies |
|---|---|---|
| Audience signal | Starting hint; delivery can expand beyond it | Performance Max asset groups (typically asset group level) [M] |
| Targeting (in Search, Display, Demand Gen audience settings) | Limits reach to chosen audiences [I] | Campaign or ad group |
| Observation (Search audiences) | Does not restrict reach; used to see how audiences perform [I] | Search; Google advises it for new Search campaigns instead of Targeting to avoid restricting reach [M] |

Each added targeting layer narrows potential reach [M]. A signal is the one layer designed not to narrow it [I].

Sources: F631, F719, F720, F738, F757, F758, F766, F874, F875

#### What can go in a signal
- **Your own customer lists** (for example a list of your most valuable customers, so Google can find similar users) [M]. Google also advises strong signals such as Customer Match lists or remarketing data to guide the campaign's broad match logic [M]. Customer Match is explained in section 2.10.
- **Custom segments** built from keywords, URLs or apps (section 2.9). Custom segments cannot be applied directly to Performance Max; audience signals are used instead [M]. Google recommends search term based custom segments to enhance machine learning [M].
- **Search themes** (section 2.7), which Google groups with Final URL expansion as Performance Max's strategic guidance [M].
- **Demographics** exclusions apply in Performance Max; App campaigns for installs do not use them [M].

Sources: F500, F741, F759, F764, F788, F827

#### How to build one
1. Create the asset group and add signals during campaign set-up or early in the campaign's life, so the campaign ramps up faster [M].
2. Start with your best first-party data: Google says first-party data gives the highest accuracy when targeting new customers [M].
3. Keep each asset group built around one unified theme such as a product or service category [M], so the signal and the creative describe the same people [I].
4. To edit later, open the asset group Summary view and click the pencil icon next to the signal [M].
5. Refresh customer lists regularly, because signals keep informing the campaign as your first-party data changes [M]. Audience lists should be refreshed every 540 days to maintain optimal performance [M].
6. After a change, wait. Google's models can take up to 2 weeks to fully integrate and optimize new signals [M]. Performance Max campaigns should run at least 6 weeks so the learning can ramp up [M].

Worked example [I]: a campaign launches on 1 March and you add a customer list that same day. Models may take until about 15 March to integrate it, and the campaign as a whole should be judged no earlier than about 12 April (6 weeks after launch). Judging on 5 March mixes the effect of the signal with the learning noise.

Sources: F637, F653, F656, F728, F729, F739, F740, F809, F814

#### Structure: one asset group or many
Google advises building multiple asset groups in one Performance Max campaign, rather than one asset group per campaign, when the groups have similar bidding, location and language targets [M]. Splitting traffic across more campaigns restricts Smart Bidding (automated bidding that uses conversion data) from finding the most conversions at your target [M], and Smart Bidding finds the most conversions when it optimizes for a single target [M].

Sources: F730, F731, F737

#### Signals in App campaigns for installs
In App campaigns for installs, audience signals are optional, and they apply at ad group level, not asset group level [M]. They support all the app bidding strategies listed on the page, including Maximize conversion value, Maximize conversions (in-app actions or installs), target CPA, target CPI and target ROAS [M]. Models can take up to 2 weeks to integrate new signals [M]. App user lists and Firebase (Google Analytics) lists are recommended as the most effective signal lists [M]. Custom Combination segments currently cannot be attached as signals in App campaigns [M].

Sources: F743, F744, F745, F746, F747, F830

#### Reading the results
The Insights page shows which audience segments your Performance Max conversions come from [M]. Audience insights (reports on who your audience is) are available for these campaign types: persona insights for Search, Shopping, Performance Max and Display (beta); asset insights for Search, Performance Max and Video [M]. Google's guidance on refining signals also says that they steer spend, along with account-level placement exclusions [M].

Common mistakes: expecting a signal to exclude people; changing the signal every few days (you restart the two-week integration each time) [I]; mixing very different customers in one asset group.

Sources: F709, F710, F711, F765, F816

### 2.9 Audience segments and data segments

#### The vocabulary
An [**audience segment**](14-glossary.md#audience-segment) is a group of people that Google Ads can target, observe, exclude or use as a signal. Some groups are built by Google (affinity and in-market interests, life events, detailed demographics). Others are built from what you give Google: keywords, web addresses, apps, or your own records. A [**data segment**](14-glossary.md#data-segment) (also called "your data segment") is a group built from your own data: website visitors, app users, YouTube viewers, or uploaded customer lists [I]. Your data segments can reach people across devices on over 2 million websites and mobile apps [M]. Remarketing, the oldest use of data segments, shows ads on Display Network sites and apps to people who visited your website or interacted with your business before [M]. In-market audiences help remarketing performance and reach people close to completing a purchase [M].

Audience segments, custom segments and customer data segments can all be used as signals for optimized targeting (the AI expansion described in section 2.11) [M]. Optimized targeting does not show ads to users you excluded with customer data segments [M].

Sources: F577, F805, F804, F808, F847

#### Custom segments
A **custom segment** is an audience you describe with keywords, URLs or apps [M]. They are available in Display, Gmail, Demand Gen and Video campaigns [M]; in Performance Max they cannot be applied directly, and you use audience signals instead [M].

| Input | Who it reaches |
|---|---|
| Interests or purchase intentions (keywords) | By default, people with any of these interests or purchase intentions [M] |
| Search terms | People who searched those terms, only on campaigns running on Google properties [M] |
| URLs | People who browse websites similar to the URLs you enter [M] |
| Apps | People who download and use apps similar to the apps you enter [M] |

Rules and traps:
- Entering a URL does not mean your ads will show on that URL [M]. The URL is a description of interests, not a placement list [I].
- Google Ads reviews the keywords, URLs and apps against advertising policies [M].
- The audience focus (reach, consideration or performance) is chosen from the campaign goal and bidding strategy [M].
- Custom segments cannot be shared between accounts, and a manager account does not show a custom segments table in Audience manager [M].
- Audience insights estimate settings that appear again after you edit a segment are not saved and do not affect its performance [M].

Sources: F780, F781, F782, F783, F784, F785, F786, F787, F788, F828, F876, F877, F878

#### Data segments: when they can serve
A data segment can be ineligible for a campaign for two reasons: it lacks enough visitors or users on the network you selected, or its type does not work with that network [M]. For the Google Display Network a segment needs at least 100 active visitors or users in the last 30 days to serve [M].

Worked example [I]: a website visitors segment has 80 people active in the last 30 days. It is below 100, so it will not serve on the Display Network, however long the segment has existed. When 25 more people visit, it reaches 105 and can serve.

Sources: F871, F872, F873

#### App segments and Analytics segments
- Linking Google Ads with Google Play automatically creates a segment of all app users; this needs the Google Ads and Google Play Developer accounts to be linked [M].
- Rule-based app-action segments (people who did a specific thing in the app) require app conversion tracking to be set up in Google Ads [M].
- Audience segments created in Google Analytics 4 can be shared automatically with a linked Google Ads account, once the Google Ads account and the GA4 property are linked [M].
- Google-engaged audience lists (people who engaged with Google's own properties) are created per advertiser Customer ID at the full website level, not for individual landing pages; they can be activated across Search, YouTube, Discovery, Gmail, Shopping, Performance Max and Display & Video 360 owned inventory and currently have no lookback window [M].

Sources: F662, F742, F829, F835, F836, F837, F838, F839

#### Website visitor segments
No platform page found describes how the rules for a website visitor segment are built (which pages, how long people stay in it). The conditions a segment must satisfy to serve are above; the rule builder is listed under "What is not known".

#### Customer data segments and consent
A segment built from uploaded customer records is a customer data segment; section 2.10 covers Customer Match in full. Three upload rules apply. First, every header from the template must be in the file even when some columns are empty [M]. Second, if you hash emails and phone numbers yourself, hashing must use SHA-256 [M]. Hashing is a one-way scramble of each value so the plain text is never sent; before hashing, remove leading and trailing whitespace and convert text to lowercase, so the same email always produces the same scramble [M]. Third, rows after the first 100 are not pre-checked, so the displayed success percentage is the only signal for them [M].

Consent matters. Advertisers must obtain consent for sharing customer data where required by law or Google policies [M]. For European Economic Area users, you must collect consent and share the consent signals with Google to keep using tags or SDKs for measurement, ad personalization and remarketing [M]. Missing consent signals are treated as not consented, and an UNSPECIFIED consent value is treated as missing, so that EEA data cannot be used for ad personalization [M].

Sources: F517, F735, F736, F778, F821, F825, F869, F870

#### Sharing across accounts and managers
- Customer types (labels that tell Google what kind of customers a list holds) must be set while signed in to the account that owns the audience lists, such as the manager account [M].
- Custom segments cannot be shared between accounts [M].
- Segments from GA4 or Google Play follow the account link, not a manual share [M].
- The opt-out from conversion-based customer lists (turned on by a checkbox in Account settings, and opted out through Admin, then Account settings) cannot be used by agencies and managers of multiple accounts on their manager account, Display and Video 360, or Search Ads 360 account [M].
- Business data sharing, which shares account-level data with other Google business products, is on by default; to stop it, turn off the data sharing toggle under Admin, then Preferences [M].
- Data connections (for example to Shopify, Zapier or Ads Data Hub) are started in Data manager under Tools, in the Connected products tab; unlinking is done in the Linked tab or the confirmation prompt [M]. Ads Data Hub uses strict aggregation rules and privacy checks so that individual users cannot be identified [M].

Sources: F623, F625, F784, F807, F810, F811, F817, F818, F819, F820, F822, F837, F854, F879, F881, F882

#### Demographics
Demographic targeting and exclusions work through age and gender and similar categories. Performance Max supports demographic exclusions, but App campaigns for installs do not [M]. In Demand Gen, demographic expansion can be restricted to age and gender, which may limit performance [M]. Users can see and control which interests and demographics Google associates with their Google Account [M], so segments built on those labels depend on user settings [I]. Audience reports, including demographics, segments and exclusions, are under Audiences in the Campaigns menu [M].

Sources: F806, F827, F848, F849, F850

#### Privacy-preserving signals
In a February to March 2023 Google test of interest-based advertising on the Display Network, privacy-preserving signals reduced advertiser spend by 2 to 7% and conversions per dollar fell by 1 to 3%, compared with third-party cookies [M]. The pages do not say what the 2 to 7% reduction means for total conversions.

Sources: F721, F722

### 2.10 Customer Match

#### What Customer Match is
[**Customer Match**](14-glossary.md#customer-match) is a way to show ads to people who have already given your business their contact details. You upload a list of your own (first-party) customer data, such as email addresses, phone numbers, mailing addresses, user IDs or mobile device IDs. Google then checks which of those people also have a Google account, and those people become an audience you can use in campaigns. [M] It reaches your existing customers and people similar to them across Search, the Shopping tab, Gmail, YouTube and Display. [M] Customer Match ads reach a matched person only while that person is signed in to their Google account on Search, YouTube, Gmail or the Display Network. [M] Third-party ad-serving creatives (ads whose files are hosted and tracked by another company) are not supported with Customer Match. [M] People can control which Customer Match ads they see in their Google Ads Settings. [M]

Why it works this way: Google does not receive your list in readable form. The upload is converted into **hashes** (a one-way scrambling of each value, so the original cannot be read back), matched against Google account codes, and the codes are deleted straight after matching. [M] Google says it does not keep the uploaded file longer than it needs to build the audience and enforce policies, and deletes uploaded files promptly once processing completes. [M] The data cannot be shared or used outside the account that manages it. [M]

Limits of the match: on iPhones and iPads running iOS 14 or later, Customer Match segments work only for signed-in users on mobile web Safari. [M] Google says advertisers keep access to their own advertiser data through existing Customer Match products after third-party cookies are deprecated. [M] Website visitors uploaded through Data Management Platforms (third-party tools that collect audience data) cannot be targeted on Google properties. [M]

Where to find it: lists built from store sales data are created from the plus button, then Customer list, then the option to create a list of customers with store sales data. [M] Account owners or administrators can also manage Customer Match files and configurations through the Google Ads API (the programming interface for Google Ads). [M]

#### Who may use it, and in which setting
Customer Match requires a good policy-compliance history and a good payment history. [M] Every account that uses a Customer Match segment must comply with the Customer Match policy. [M] An account flagged for sensitive content may be restricted from advertiser-curated audiences such as Customer Match. [M] Only account owners and administrators can add or remove Customer Match data. [M]

There are two levels of access, and the help pages give a ruling that covers both:

| Use of the list | Who can use it |
|---|---|
| **Observation** (the list is attached to a campaign for reporting and bidding signals, without limiting who sees ads) and **Exclusions** (the list is used to keep ads away from those people) | All policy-compliant accounts with a good payment history. [M] Accounts with a good policy history that do not meet the full Customer Match requirements can use lists only in these two ways. [M] |
| **Targeting** setting (ads show only to the list) and manual bid adjustments on the list | Only accounts with at least 90 days of Google Ads history and more than USD 50,000 lifetime spend. [M] This was stated in a page dated 15 November 2021. [M] |

The help pages do not say whether use of Customer Match as a Performance Max audience signal follows the same rule. [M] With Smart Bidding (bidding that sets bids automatically using machine learning), lists added under Observation are used as bidding signals. [M] For accounts billed in another currency, lifetime spend is converted to US dollars at the average monthly exchange rate for that currency. [M]

Customer Match lists are not used by campaigns that use manual bidding strategies. [M]

What this drives: a small advertiser below the USD 50,000 mark can still upload a list and use it to suppress existing buyers (Exclusions) or to give automated bidding more information (Observation). It cannot restrict a campaign to the list. Common mistake: adding extra targeting on top of a list that is already set to Targeting. Extra targeting shrinks the reachable audience and can cause low or no volume. [M]

#### Preparing the file
Accepted identifiers: emails, phone numbers or mailing addresses, user IDs, or mobile device IDs. [M] A segment can be built from a list of mobile device IDs or from contact information such as emails and phone numbers, but one list cannot mix device IDs and contact information. [M]

File rules from the help pages:

- The file must be a CSV (comma-separated values) file no larger than 5 GB, with no multiple tabs. [M]
- It must contain at least 100 user records. [M]
- Allowed column headers are Email, Phone, First Name, Last Name, Country, Zip and Mobile Device ID, written in English. [M] A file may have several Email, Zip or Phone columns when one customer has several of those values. [M]
- Put several identifiers for the same person, such as a phone number and an email, in the same row. [M] Separate identifiers in a row with commas, not with spaces or semicolons. [M] Every row must have as many values as there are headers. [M]
- Check the file for hidden characters and save it with a correct encoding such as UTF-8 (a standard way of storing text characters). [M]

Email rules: each email needs an @ sign and a period followed by a top-level domain (such as .com). [M] No spaces or whitespace, no consecutive dots, and no dot at the start or end. [M] For Gmail addresses, remove any dot before the @ sign. [M] Emails must be lowercase before hashing; only the hashed result may contain capital letters. [M] Name fields must not carry a prefix such as Mr. [M] Phone numbers must include the country code, and when you hash them yourself they should be in E.164 format (the international format: plus sign, country code, number, no spaces). [M]

Worked example [I]: a spreadsheet cell reads ` Jane.Doe@Gmail.COM ` and the phone cell reads `(415) 555-0132`, a US number. Normalized, the email becomes `janedoe@gmail.com` (lowercase, spaces removed, dot before the @ removed because it is a Gmail address), and the phone becomes `+14155550132`. Both go in one row so the same person is matched on either identifier.

Hashing: you can hash the data yourself with the SHA256 algorithm (a standard one-way scrambling method; Google asks for the hexadecimal form of the result) before upload. [M] Alternatively, if you upload unhashed data, Google Ads can hash it for you when you choose that option, and Google detects whether a file is hashed or not. [M] That hashing runs on the uploading computer before the data is sent. [M] Google's hashing tool does not clean the data for you, so lowercase and remove spaces and dots yourself first; the CSV output option of Google's hashing demo does lowercase capitals and remove spaces and periods before the @ sign. [M]

Checks before and after upload: an upload preview tool shows formatting issues and lets you apply suggested fixes before you upload. [M] Only the first 100 rows are pre-checked for errors, so a mistake further down the file is not caught by the preview. [M] Processing can take up to 48 hours. [M] The success page reports the number of rows uploaded and the match rate. [M]

Two help pages disagree about headers. One page says the upload file must have no header row. [M] The page with the column list above says headers are required and lists them. [M] The troubleshooting table on that same page lists First Name, Last Name, Country, Zip and Phone for mailing-address matching, which conflicts with a shorter header rule stated earlier on the same page. [M] The practical consequence is to use the upload preview, which checks your file against the format the tool currently expects.

#### Match rate and list size
The **match rate** is the share of uploaded rows that Google could connect to a Google account. Most advertisers see between 29% and 62%. [M] The list size shown in Google Ads is a bucketed (rounded into bands) count of successfully matched records, not an exact number. [M]

A list must also be large enough to serve. Lists uploaded or refreshed on or after 1 February 2024 need 100 active users to be eligible. [M] Ads serve only when enough list members are active when the ad is served. [M] Even when a list type works on a network, the size requirement must still be met. [M]

Worked example [I]: you upload 10,000 rows. At the reported range of 29% to 62%, that is roughly 2,900 to 6,200 matched people. To reach 100 matched users you would need about 161 rows at a 62% match rate (100 divided by 0.62) or about 345 rows at 29% (100 divided by 0.29). Because the requirement is 100 active users, not 100 matched, the safe size is larger.

With the Google Ads API, batch-level match rate information is visible; without the newer API it is not. [M]

#### Keeping lists fresh
Memberships expire after 540 days, which is the maximum membership duration, and a list stays eligible only if at least 100 members are added or updated in that window. [M] A different help page says membership duration is unlimited by default and can be set to a custom limit. [M] The pages therefore differ on the default; plan for the 540-day cap. Google says to refresh lists regularly, either by continuous syncing with a third-party CRM (customer relationship management system, the database where a business stores customer records) or by manual upload. [M]

Update frequency advice: Google recommends updating lists every 4 hours and at least once a day. [M] API uploads should append to lists at least once per day. [M] Lists based on conversions (customers who completed an action you track) update in real time as conversions are captured. [M]

#### Consent and the European Economic Area
Customer Match for ad personalization must follow Google's EU user consent policy, and manual uploads must contain only consented data. [M] By default, every Google service receives the consented-user lists you upload. [M] For lists used in the European Economic Area (EEA), starting March 2024 both consent fields in the Google Ads API consent object (one for ad user data, one for ad personalization) must be set to GRANTED. [M] The consent object was added in Google Ads API version 15. [M] Sending DENIED for either field returns an error, and that job's data cannot be used for ad personalization. [M] If consent fields are missing, the value is treated as not consented. [M] When one user has conflicting consent in two upload jobs, the result is decided by processing order. [M]

Older data: EEA user data that was consented, or already existed, before March 2024 continues to be used, and lists uploaded before March 2024 keep being used until they expire or are removed. [M] If a user withdraws consent, partners can remove that user from lists or replace the list without them. [M] Store sales data for EEA users must also carry both consent values to keep Customer Match access, and only rows with granted consent can be used; separate files per consent label are not needed. [M] If you use a partner to upload EEA data, you must make sure it passes the required consent signals. [M] Consent mode must be enabled before you can send consent signals with conversion-based lists. [M]

#### Partners and connectors
Using a verified upload partner reduces the manual work of uploading. [M] Before a partner can upload for you, you must email your Google representative to authorize it, and your account must be approved for partner uploads. [M] Uploads through a partner are allowed only through a Google-integrated third party, and all data must meet the Customer Match policy. [M] Approved partners currently offer two levels of service depending on which API they use; partners marked with an asterisk have not finished integrating, so ask them about timing. [M]

- **Zapier** (an automation service) can connect CRM data to Customer Match, and a list connected this way updates automatically in Google Ads. [M] It requires the app to be supported by Zapier and approval, including at least 90 days in Google Ads, a history of policy compliance and a good payment history. [M] Customer information is hashed before it reaches Google. [M] Zapier is described as connecting Google Ads to over 4,000 apps. [M]
- **Shopify** imports into Google Ads support Customer Match lists only, not conversion data. [M] Unlinking Shopify stops updates to imported audiences. [M]
- For new integrations, Google recommends Data Manager or the Data Manager API over the Google Ads API. [M]

#### Fixing a small or non-matching list
These steps follow from the rules above. [I]
1. Check the match rate on the upload success page. [M]
2. Clean the data: lowercase, no spaces or stray dots, country code on phones. [M]
3. Add more than one identifier per row, so a person can match on email or phone. [M]
4. Add more rows or keep appending: a list needs 100 active users and at least 100 members added or updated per 540 days. [M]
5. Remove extra targeting layered on top of the list. [M]
6. Wait up to 48 hours after upload before judging the size. [M]
7. Add Google-engaged audiences (below) when your own list is too small or missing.

**Google-engaged audiences** are lists Google generates for you from user-consented, first-party activity of people who logged in to Google and engaged with your ads. [M] They are segmented by your customer IDs, created and updated automatically, and need no upload. [M] They start populating in close to real time after clicks begin. [M] You do not need Customer Match eligibility, but you must comply with customer data policies. [M] Without Customer Match they can supplement tag-based remarketing lists; if you already use Customer Match, Google recommends using them alongside it. [M] They should be applied to a specific campaign. [M]

#### New customer acquisition
The new customer acquisition goal uses your existing customer lists to reach new customers. [M] It has two modes: **New Customer Value** mode values new customers above existing ones, and **New Customer Only** mode targets only new customers while maximizing conversions. [M] Google strongly recommends New Customer Value mode for advertisers who want to grow online sales and their new customer base. [M] New Customer Only mode can miss sales from returning customers, so use it only with dedicated acquisition budgets or for non-purchase goals such as lead generation. [M] For lead goals, New Customer Only mode requires a Customer Match list. [M]

Setting the value: set the customer acquisition value so that it plus a typical first purchase value equals the lifetime revenue of a typical new customer. [M] Worked example [I]: if a typical new customer brings USD 300 in lifetime revenue and the first purchase averages USD 80, the acquisition value is USD 220.

How the system tells new from existing customers: New Customer Value mode uses the Purchasers list. [M] Google Analytics Purchasers audiences are labeled Purchasers, and Cart Abandoners and Checkout Starters audiences are labeled Cart Abandoners. [M] When you upload Customer Match lists you can label them existing customers, lapsed customers or high value existing customers, and customer types can be set or edited only for first-party audiences. [M] Adding the new customer acquisition parameter to the conversion tracking tag gives more precise new-customer results (page dated 7 August 2025). [M] Retention goals let advertisers bid more for lapsed customers (page dated 9 April 2025). [M] Wait 30 days of data before judging store-goal campaigns. [M]

#### Store sales data
Store sales measurement estimates in-store purchases influenced by ads, and it is available only to advertisers who meet the eligibility criteria. [M] It supports Retail, Restaurant, Automotive, OEM and Telecommunications verticals, and Search, Shopping (including local inventory ads), Performance Max, Display, Demand Gen and Video campaigns. [M] Your account must be allowlisted first, by asking your Google Ads representative or Google Ads support. [M] After allowlisting, a store sales conversion action is created automatically. [M] Not every model type is available to every advertiser or region. [M]

| Requirement | Value |
|---|---|
| Store visits for store sales counts and default values | About 300,000 in the last 90 days. [M] |
| Manual dynamic value reporting: uploaded transactions | At least 30,000 in the last 90 days. [M] |
| Manual dynamic value reporting: ongoing uploads | 10,000 or more new transactions from the past 30 days, regularly. [M] |
| Upload cadence | Ideally daily, at least weekly. [M] |
| Store visit reporting | Based on location assets; automotive advertisers need affiliate location assets. [M] |
| Policy | Compliance with Google Ads customer data policies. [M] |

Arithmetic [I]: 300,000 visits over 90 days is about 3,333 a day; 30,000 transactions over 90 days is about 333 a day, the same pace as 10,000 over 30 days. Reporting keeps appearing only while the backend thresholds continue to be met. [M]

Value types: default value reporting gives automated store sales counts one static average order value. [M] Manual dynamic values (the real value of each transaction) are available to all eligible store sales counts advertisers. [M] Automated dynamic store sales values are currently limited to the US, Canada, Brazil, Mexico, France, Germany, Netherlands, Denmark, Sweden, Switzerland, Austria, Belgium, Poland, Italy and Australia. [M] Store sales measurement runs on Google Ads and Search Ads 360. [M]

**Store sales customer lists.** To create them the account must be approved for store sales data with Customer Match and must have uploaded store sales data; approval is confirmed through a Google Ads representative. [M] Customer Match policies, including the EU User Consent Policy, still apply. [M] Lists can be used in Search, Shopping, Display, Video, Gmail and Performance Max campaigns, and are eligible to serve in Search, Shopping, Video and Gmail. [M] They refresh with every store sales upload, and every uploaded transaction is used. [M] Rules can use total, average or individual transaction spend, number of transactions, time since the last purchase, or custom variables from the transaction file, mixed and combined. [M] The look-back window can go up to 180 days. [M] A custom variable value must match the exact name in the file, and the variable must be active before a linked list can be created or edited. [M] Deactivating a custom variable (or creating one) sets linked lists to inactive, and campaigns using them stop serving. [M] To add a list to a campaign, tick it in Audiences and choose Add to. [M] List size can differ from reported store sales conversions, because conversions are reported after attribution and lists are filled after matching. [M]

Worked example [I]: a rule "average transaction spend above USD 100 in the last 180 days" builds a high-spenders list that refreshes whenever you upload new transactions.

Sources: F897–F911, F916–F921, F924, F926–F928, F932, F940–F943, F946–F955, F957–F970, F971–F973, F975–F981, F984–F996, F997–F1000, F1001, F1004–F1013, F1014–F1018, F1019–F1030, F1032–F1034, F1035–F1047, F1050–F1055, F1056–F1080, F1131–F1132, F1144, F1158–F1160, F1178, F1195–F1197, F1199, F1201–F1202, F1227–F1237, F1241–F1245

### 2.11 Optimized targeting and expansion

#### What [**optimized targeting**](14-glossary.md#optimized-targeting) is
Optimized targeting lets Google reach people beyond the audiences you picked when its system finds people likely to perform better for your goal. You give it starting points (audience segments, data segments, Customer Match lists) and it treats them as hints, not as walls. [I] It is turned on by default and can be turned off in the ad group settings. [M] Adding signals to it is optional, not required. [M] You can opt out if you are not looking for new audiences. [M]

Where it is available: Display, Demand Gen and Video campaigns using the Sales, Leads or Website traffic goals. [M] In Demand Gen, turning on optimized targeting also turns on demographic expansion. [M] In Video campaigns, placements are not used as optimized targeting signals, and ads show only on the placements you provide. [M]

Why this matters for control: if optimized targeting finds better-performing traffic, it may reduce or stop serving on the signals you added. [M] So your signals are a starting point that the system can move away from.

Safety and reporting: optimized targeting follows your existing brand safety settings, such as content exclusions, with no extra changes. [M] Traffic it finds appears in the row labeled "Total: Expansion and optimized targeting" in performance reports, so you can judge it separately. [M] It could not yet be added through the Google Ads API or Google Ads Editor (the desktop bulk-editing app), with this planned for a future release; this is as stated on the help page and may have changed since. [M] In the new Display campaign experience you can change your Google AI choices at any time without creating a new campaign. [M]

To block keywords on Display and Video inventory, use excluded content keywords in the Content Suitability center. [M] For a campaign, excluded content keywords are entered under Advanced settings, then Exclude content keywords. [M]

#### Audience expansion on Video campaigns
Audience expansion is the related feature for Video campaigns. It finds more users similar to your selected audience while keeping your CPM (cost per thousand views) and CPV (cost per view) bids. [M] The checkbox appears after audience segments are selected during campaign creation. [M] Video campaigns that use audience expansion must have the goal Product and brand consideration or Brand awareness and reach, while optimized targeting on Video campaigns needs the goal Sales, Leads or Website traffic. [M] The extra reach depends on the available budget and the audience size. [M] Its results are in the same "Total: Expansion and optimized targeting" row, and should be judged as a contribution to the campaign's overall goals rather than on their own. [M]

Lookalike segments (groups of people similar to a seed audience) and other new or updated audience lists may take 24 to 72 hours before audience size populates accurately; a new Lookalike segment takes about 72 hours whether or not an active campaign targets it. [M]

#### Customer Match lists enter campaigns automatically
Before Q2 2022, Customer Match lists had to be applied manually to each campaign. [M] From Q2 2022, campaigns using Smart Bidding and optimized targeting automatically include all Customer Match lists in the account, and the system learns which lists help the campaign and keeps optimizing their use. [M] Later launches of auto-inclusion of untargeted lists, by campaign type:

| Campaign type | Launch of auto-inclusion |
|---|---|
| YouTube video action (VAC) campaigns | Q4 2022 [M] |
| Search ads | Q3 2023 [M] |
| Demand Gen, non-YouTube ads | Q3 2023 [M] |
| Shopping campaigns | Q1 2024 [M] |

Older help text says auto-inclusion of unapplied lists was available for YouTube and YouTube Video Action campaigns and "coming soon" for in-feed and Search ads. [M] This is history; the launch dates above are the later statement.

How to opt out: in the Customer Match section of Account settings, uncheck the box that uses all Customer Match lists in Smart Bidding or optimized targeting. [M] Opting out does not change your campaign targeting settings, and lists already applied to campaigns keep being used. [M] To stop a particular list being used at all, remove it from the account. [M] Decision: opt out or remove a list when it holds data you do not want shaping bids (for example, a list of staff or a test list).

Sources: F907, F912–F915, F1090–F1104, F1107–F1109, F1111–F1112, F1114, F1115–F1123, F1127, F1135, F1177

### 2.12 Location targeting

Location targeting chooses the geographic areas where your ads may show. This part of the knowledge base has few location-specific statements from the platform's pages, so this section covers only what they state.

#### Presence versus Presence or interest
Google recommends checking that conversion tracking is active and setting location targeting to **Presence**, so ads reach users who are physically in your areas. [M] Presence only is restrictive; **Presence or interest** reaches more people. [M] The help pages used here do not define "interest" beyond that comparison. A reasonable reading is that people who are not in the area but have shown interest in it also qualify. [I] Decision: choose Presence when the product can only be bought or delivered in the area (a local store), and Presence or interest when people outside the area may buy for it (tourism, gifts). [I]

#### Related settings that depend on location
- Separate campaigns may be needed for bidding, budget or location targeting reasons, although Google strongly recommends consolidating the structure overall. [M]
- Conversion value rules can apply a multiplication factor to conversion values for chosen audiences, devices or locations, and can reflect profit goals by audience or geographic location. [M] Worked example [I]: a rule that multiplies values by 1.2 for a region where margin is higher turns a USD 100 sale into USD 120 for bidding.
- Brand exclusions: the brand URL does not change how branded traffic is filtered, so geographic URLs do not need separate brand submissions. [M]
- Keyword Planner (the tool that estimates search volume): forecasts are less accurate when targeting a small geographic location, and search volume statistics are rounded, so volumes across several locations may not add up. [M] Its estimate settings default to all campaign types, language and location, and the Segment Insights section defaults to the US and English. [M]
- If store visits are not measured, local action conversions such as Get directions clicks or Clicks to call can stand in. [M]

Sources: F1125–F1126, F1128–F1130, F1133, F1138–F1139, F1146–F1148

### 2.13 Working with AI inputs

Google's AI-driven campaigns choose where to show ads and which combination of text, images and video to show. The advertiser's job is to supply inputs and goals. The help pages say what to supply.

#### Structure and budget
Google AI performs best with a single consolidated campaign structure and one unified budget. [M] Separate campaigns may still be needed for bidding, budget or location reasons. [M] You choose an average daily budget and Google Ads shows a recommended amount and estimated results first. [M] Daily spend can reach up to twice the average daily budget on some days, and monthly charges are capped at the average daily budget times 30.4 days. [M] Worked example [I]: a USD 50 average daily budget has a monthly cap of USD 1,520 (50 times 30.4) and may spend up to USD 100 on a single day.

#### Goals and values
- Choose the conversion actions to optimize for. Use Maximize conversion value when you track conversion values. [M]
- Retailers should give each conversion its own transaction-specific value when customers buy items at different prices. [M] Example values show relative worth: a lead form at USD 20, a phone call at USD 50 and an in-store visit at USD 75. [M]
- Store visit value or store sales values let you optimize for in-store purchases. [M] Conversion value rules add information for customer types, devices, locations, store visits or store sales. [M]
- Lead goal conversion categories are Contact, Submit lead form, Book appointment, Sign-up, or Request Quote. [M]
- Advertisers optimizing toward a non-purchase event should follow the measurement best practices. [M]
- Evaluate Performance Max campaigns mainly on conversion data, not clicks and impressions. [M]

#### Assets (the text, images and videos you supply)
- Text assets should differ meaningfully and make sense when combined. [M] Ad text works best when it focuses on 1 to 2 selling points. [M]
- Pinning (forcing an asset to a fixed position) is not recommended for most advertisers because it reduces the number of headline and description combinations that can show. [M] Assets pinned to Headline position 1, Headline position 2 or Description position 1 always appear. [M]
- Ad Strength shows whether the asset mix is strong and where to improve; aim for Excellent or Good. [M]
- Videos: upload at least one video of at least 10 seconds, and Google recommends one for each aspect ratio (horizontal, vertical, square). [M] Google may auto-generate a video from other assets unless you upload your own at construction or launch. [M] Google reports a 12% average rise in total conversions for advertisers including at least one video. [M]
- Generative AI image tools can make lifestyle imagery or generic product images, and you can approve every image before it goes live. [M] Asset Studio can create scenes with up to five products and its newest generative tools were described as free (page dated 8 December 2025). [M] Image enhancements are optional and create cropped extra versions (page dated 9 April 2025). [M]
- Keywords of 2 to 3 words tend to work best, and keywords that are not working, for example with CTRs (click-through rates) below 1% or low Quality Scores, should be paused or removed. [M] Title case can help clickthrough rates. [M]
- Existing broad match modifier (BMM) keywords, an older match type that was merged into phrase match, keep working, and converting them gives no performance benefit; the change does not affect Quality Score. [M]

#### What the system does with keywords in Performance Max
Performance Max uses keywordless targeting powered by Google AI instead of manual keyword management. [M] Ads can also appear in generative AI-powered Search results based on the contextual intent of the conversation. [M] Ads in AI Mode were being tested in the US, below and integrated into AI Mode responses (page dated 8 December 2025). [M] US advertisers using Performance Max for store goals can appear as a Promoted Places in Navigation pin in Waze. [M]

#### Retail advice
- Upload holiday assets and asset groups at least 2 weeks before needed, so they can be approved; asset group scheduling switches seasonal groups on at a set time. [M]
- Seasonality adjustments are for short, infrequent events where conversion rates are expected to change by more than 30% in under 7 days, need conversion history, and so belong on existing campaigns. [M]
- Return annotations can highlight return windows such as a free 90-day returns message. [M]
- Exclude pages with words like sold out or unavailable, to stop ads for products people cannot buy. [M]
- Google reports a 25% average rise in conversion value at a similar ROAS (return on ad spend) for advertisers who moved from Standard Shopping to Performance Max; over 20% more conversions at similar or lower CPA for Display advertisers who upgraded; and about twice the conversions when a responsive display ad is added next to a static one. [M] These are Google-reported averages without stated sample or period.
- Google case studies report results such as a 104% higher conversion rate and 47% lower CPA for Mitsubishi Motors, a 54% lower cost per admission for Amity University Online, and 36% more conversion volume with 7% lower CPA for ServiceTitan. [M]

#### Data and privacy inputs
Advertisers may turn off data collection for users who do not want personalized ads, and can stop the Google Ads or Floodlight tag from being active for those users. [M] Google is testing an addition to the global site tag and Floodlight on a small share of traffic that can call the Topics, Protected Audience and Attribution Reporting APIs, which are parts of Google's Privacy Sandbox; use is subject to the EU User Consent policy. [M] It does not affect ads or performance, advertisers need take no action now, and sites can opt out through Chrome permission policy. [M]

Before ads run: ads go through policy review. Most are reviewed within 24 to 48 hours, but new accounts or image or video formats can take up to 5 business days. [M] An enabled campaign still needs active ad groups, assets or ads to serve. [M]

Sources: F923, F929–F931, F933–F934, F937–F939, F982, F1003, F1089, F1110, F1113, F1126, F1134, F1142, F1149–F1157, F1160–F1174, F1179–F1194, F1203–F1204, F1206–F1210, F1239–F1240

## 3. Practitioner evidence

#### Broad match with Smart Bidding
Practitioner tests disagree: some accounts gained volume, others lost efficiency. Most tests used campaign experiments, a split of traffic between a control and trial campaign.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Web agency guide, April 2026 | 50/50 test splits traffic between base campaign (exact/phrase) and trial adding broad match [P] | Google Ads campaign experiments | Consistent |
| Same author: photographer, Florida | Cost per conversion down 29%, conversions up 42%, cost per lead $18 to $13; applied [P] | ~800 clicks, 30 days, low spend | Supports broad match |
| Same: emergency centre, Texas | Cost per conversion down 3%, conversions up 8%; not applied [P] | 50/50 | Marginal |
| Same: garbage/dumpster, Texas | Cost per conversion down 23%, conversions 133 to 173, cost per lead $32 to $25; applied [P] | ~1,400 clicks | Supports |
| Same: bridal shop, Wisconsin | ROAS down 60%, conversion value down 58%; not applied [P] | Conversions valued by type | Counter-example |
| Same: fertility centre, Midwest | Conversion value up 175%, ROAS up 178%, conversions 37 to 78, cost per lead $17 to $50; applied [P] | 50/50 | Volume up, cost per lead up three times |
| Same author summary | Three of six experiments clear wins; broad works best with Maximize conversions or Target CPA [P] | 6 accounts | Matches Google's pairing |
| Practical Ecommerce author, June 2023 | Adding broad keywords: 7,000 more conversions April-May, cost per lead up $67, revenue up $1.5 million, ROAS fell; each metric up 70%+ [P] | One client, target ROAS, new phrase/exact keywords added too, vertical unknown | Volume up, efficiency down |
| Same author | Calls a test successful if volume is higher even with same or slightly lower efficiency [P] | Opinion | Differs from goal-based view |
| Seer (vendor), 3 accounts | Exact and phrase gave more conversions at lower CPA than broad-only; broad improved after negatives [P] | 50/50, verticals not given | Contradicts "broad wins" |
| Seer Test A | After 2 weeks: conversions down 50%, CPA up 62%, ROAS down 47%; stopped. After negatives and a month: conversions down 36%, CPA up 49%, ROAS down 37% [P] | Irrelevant queries became negatives | Negatives alone did not close the gap |
| Seer Test B | CPA up 52% after two weeks; later zero conversions [P] | Not budget-limited | — |
| Seer Test C | CPA up 74% after one month; ended early [P] | Duplicated broad-only campaigns | — |
| Seer recommendation | Test only with audience layering (RLSA) and no budget cap; may be weaker in prospecting; extra audience layer for vague terms [P] | Opinion | Not a Google rule |
| Marin Software (vendor) | Smart Bidding + broad + RSAs: 20% more conversions at similar cost per action, quoting Google data [P] | No sample or period | Unverified |
| Web agency author | Caution: brand-new accounts with limited data may give unpredictable results; manual CPC for first-time advertisers because AI needs data [P] | Opinion | Consistent with learning guidance |

Sources: F147, F148, F149, F150, F151, F152, F153, F154, F155, F156, F157, F158, F159, F160, F161, F162, F163, F164, F165, F202, F204, F207, F208, F209, F210, F211, F212, F213, F214, F374

#### Search terms and settings
A vendor guide says that if ad rotation is set to Do not optimize, Smart Bidding cannot optimize for conversions. [P] Treat as vendor statement.

Sources: F203

#### 2.6 Dynamic Search Ads
Practitioner material here is thin and comes from one vendor (a company that sells account management software); it mostly repeats platform advice and adds one structure opinion.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Marin Software, vendor guide on account structure, date not given [P] | Recommends one landing page per ad group, except during a landing page test | Opinion of the author, not a test | Not covered by the help pages found; for DSA the page set is chosen by dynamic ad targets, so this advice applies to keyword ad groups [I] |
| Same vendor [P] | Repeats Google's advice that DSA does not suit sites where most content requires sign-in | Quotes the platform as one of its listed exceptions | Matches the help page that says sites requiring login for most content cannot be used for DSA |

Sources: F585, F619, F621

#### Customer Match, structure and asset reporting
Two practitioner items appear, both from a vendor and neither independently documented.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Marin Software (vendor of a bid and account management tool), date not given [P] | Advertisers who raise their Optiscore (a vendor-defined account health score) by 10 points see a 14% increase in conversions. [P] | Unsourced vendor figure; no sample or period given. | No platform page gives a comparable figure. [P] |
| Same vendor, example for asset-level reporting [P] | An asset with no impressions for more than two weeks should be replaced, after reviewing asset reports every two weeks. [P] | Opinion; an example, not a test. | The platform's pages only say to refresh and test creative assets frequently, with no two-week rule. [P] |

Sources: F1175, F1246, F1224

## 4. Field hypotheses (untested)

#### Broad match and bidding (video claims [S])

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video: Broad Match Keywords | Don't use broad match with manual CPC or Max Clicks [S] | Run 50/50 experiment under each bid strategy | Google says broad match requires Smart Bidding |
| Same | Start new campaigns with phrase/exact and manual CPC or Max Clicks; reach 30+ monthly conversions before Smart Bidding [S] | Track conversions per month | Google pages give no such threshold |
| Same | Avoid broad on uncapped Max Conversions/Conversion Value (runaway spend) [S] | Compare with a capped version | Google says broad pairs well with those strategies; a caution, not a Google rule |
| Same | Add broad as amplifier only with Target CPA/ROAS cap [S] | Experiment | Not stated by Google |
| Same | $100K+/month spenders: broad ~90% of conversions; use broad plus exact, phase out phrase [S] | Check conversion share by match type | Not stated |
| Same | $10K or less: exact and phrase matter most [S] | Test | Not stated |
| Video: Match Types Explained (2026) | Local businesses start with phrase and exact [S] | Compare lead quality | Not stated |
| Same | Local broad users need clean conversion goals, negatives, weekly search term review [S] | Weekly log | Not stated |
| Same | Group keywords by theme, one idea per ad group [S] | Check ad groups | Fits Google's themed groups advice |
| Same | Use keyword columns in search terms report, then add negatives and tighten match types [S] | Review report | Consistent |
| Video: PMax audience signals | Phrase, broad and PMax search themes have equal priority; ad rank decides [S] | Check which campaign serves | Partly matches Google |

Sources: F167, F168, F169, F170, F171, F172, F173, F174, F176, F178, F375, F376, F378

#### 2.7 Search themes and brand controls (creator videos)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video explaining Performance Max signals and themes [S] | Search themes can hint at competitor terms, new product launches, or landing pages that lack clear content | Add a theme for a new product, then compare search terms and conversions for that asset group over 6 weeks | No help page found says this; the pages say themes add to predicted queries |
| Same video [S] | Performance Max targets converting queries even when no search themes are supplied | Compare a copy of the campaign with and without themes | Consistent with the help page that says themes are optional |
| Creator video on search theme best practices [S] | Competitor brand names and keywords may be used as search themes only if trademark rules are followed | Check the trademark policy before adding any competitor term | No platform page found covers trademark rules for themes |
| Creator video on why signals are not control [S] | Performance Max treats themes as optional suggestions and bypasses them to target queries that convert | Review the search terms report and count converting queries that match no theme | Partly consistent: help pages say themes add to predicted queries |
| Same video [S] | Exact match keywords that match a query exactly always take priority over themes | Run a query that matches an exact keyword and a theme; check which campaign served | Consistent with the help pages (exact match first) |
| Same video, account data [S] | Without themes, Performance Max can still win query auctions over Search campaigns because of Ad Rank or budget | Compare impression share for the same queries before and after pausing Performance Max | Partly consistent: help pages say ties go to the highest Ad Rank |
| Same video [S] | Green squiggly arrows in the asset group view show that Performance Max is optimizing with your themes | Look at the asset group view after adding a theme | No help page found mentions this indicator |
| Same video [S] | Spend no more than five minutes on signals: customer lists, high-intent segments and themes | Compare a quick set-up to a heavily tuned one over 6 weeks | Partly consistent: help pages say signals are optional and to add them early |
| Same video, account data [S] | Brand traffic that is not excluded can make Performance Max spend on existing brand searches rather than reaching new customers | Add brand exclusions and compare new customer share | Related to the help pages that recommend brand exclusions |
| Creator video on search theme best practices [S] | Search themes are in beta, replace custom segments in Performance Max signals, and are limited to 10 | Check the current limit in an asset group | Out of date: the help pages say the limit was raised from 25 to 50 on 8 December 2025; the claim about replacing custom segments does not match the help page that recommends search term custom segments as signals |

Sources: F632, F644, F657, F658, F687, F689, F696, F700, F701, F702, F703, F704, F705, F706, F707, F708, F728, F741, F798

#### 2.8 Audience signals (creator videos)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video explaining Performance Max signals [S] | Performance Max serves on conversion tracking and bid strategy goals and overrides signal suggestions | Compare the Insights page: share of conversions from signal audiences against other audiences | Partly consistent: help pages say delivery may go beyond signals |
| Same video, account data [S] | Duplicating identical assets across asset groups to test different signals wastes budget | Run one asset group with all signals for 6 weeks before splitting | No help page found; help pages favor several asset groups only when targets are similar |
| Creator video on search theme best practices [S] | Stores with under 1,000 users should use 90-day total website visitors or product page visitors as signals | Check that the segment has enough active users (see the 100-in-30-days rule for Display) | No help page found gives this threshold |
| Creator video on why signals are not control [S] | The Insights tab audience breakdown labels signal matches as "signal" and AI-found audiences as "optimized" | Open the Insights tab and read the labels | No help page found uses these labels; the Insights page is said to show audience sources |
| Same video [S] | Create separate asset groups only when you use distinct creative for different audiences | Compare to a campaign with several asset groups sharing creative | Partly consistent with the advice to group by one unified theme |
| Same video [S] | Tweaking signals or themes on an active campaign is not an effective way to optimize | Hold signals fixed for 6 weeks, then change one at a time | Partly consistent: help pages say models take up to 2 weeks to integrate new signals and also advise updating lists regularly |
| Same video, own test [S] | Target low Quality Score search keywords by using a custom search segment in Demand Gen | Build the segment from those keywords and compare cost per conversion | Custom segments can use keywords in Demand Gen; the Quality Score tactic is not covered |
| Creator video on lead generation, own test [S] | Splitting customer lists into high, middle and low value tiers across asset groups gave similar performance | Repeat with your lists; compare cost per lead per tier | No help page found covers this |

Sources: F622, F728, F729, F730, F739, F741, F780, F796, F797, F799, F800, F801, F802, F803, F816

#### 2.9 Audience segments and data segments (creator videos)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video on signals [S] | Signals accept in-market, demographic, affinity, life event, custom interest and customer data segment types | Open the signal picker and list available types | Partly consistent with help pages that list audience, custom and customer data segments |
| Creator video on search theme best practices, own test [S] | Test data segments in separate asset groups for two weeks before turning off underperforming signals | Run the two-week test, then compare cost per conversion | Two weeks matches the stated integration time; the "separate asset groups" step is the creator's own |
| Same video, own test [S] | Limit interest and detailed demographic signals to at most 10 specific, highly relevant audiences | Compare a 10-audience asset group with a 30-audience one | No help page found sets this number |
| Same video [S] | Review the Insights tab for indexed audiences that convert and add them as signals | Add the top audiences and watch the next 2 weeks | Consistent with the Insights page showing converting segments |

Sources: F739, F805, F816, F893, F894, F895, F896

#### AI-assistant answers (not tested)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google's in-product AI assistant, as of December 2026 [A] | AI Max works only inside existing Search campaigns and requires conversion-based Smart Bidding (Target CPA or Target ROAS) | Try enabling AI Max on a campaign using Maximize clicks or manual CPC and note what the interface allows | Help pages say only that search term matching does not work with manual CPC |
| Same [A] | Text customization can be switched on or off at campaign level; text guidelines can exclude terms and set messaging limits | Open campaign settings, asset optimization | Consistent with the help pages on text customization and the text guidelines beta |
| Same [A] | Final URL expansion sits under asset optimization and requires text customization | Turn text customization off and see whether expansion can still be enabled | Partly consistent: help pages say page feeds need text customization and that Google recommends it with expansion |
| Same [A] | Search term matching can be set per ad group; locations of interest at ad group level limit geographic query intent | Open an ad group's settings | Per-ad-group switching matches the experiment help page; locations of interest are not described |
| Same [A] | Brand inclusions and exclusions are applied at campaign level in AI Max | Compare the campaign settings with the AI Max panel | Help pages say campaign or ad group level, so "campaign level" alone may be incomplete |
| Same [A] | URL exclusions keep Final URL expansion away from non-converting pages | Add an exclusion and watch the landing pages report | Consistent with the help pages |
| Same [A] | With expansion off in standard Search, Display or Video campaigns, audience targeting limits ads strictly to the chosen lists | Switch an audience from observation to targeting and watch impressions | Consistent with the help advice to use observation to avoid restricting reach |
| Same [A] | Audience signals attach to asset groups in Performance Max and act as targeting inputs in Demand Gen | Check where the signal option appears in each campaign type | Partly consistent: help pages say signals are applied at asset group level |
| Same [A] | With optimized targeting, manual segments are only initial hints and delivery expands when higher-converting traffic is found | Compare reach with and without the setting | Consistent with the help page on optimized targeting (section 2.11) |
| Same [A] | First-party lists and custom segments are built and organized in Audience manager; connecting a CRM or file feed keeps Customer Match lists from running down | Connect a feed and watch list size over 30 days | Partly consistent with help pages about audience lists and Data manager |
| Same [A], partly conflicts with the policy page | Policy-compliant accounts with clean payment history can use Customer Match for exclusions, observation and Performance Max signals without spend minimums | Check Customer Match options in a new account | Per the Customer Match policy page: such accounts can use Customer Match in Observation and for exclusions; targeting and manual bid adjustments need 90 days of Google Ads history and over USD 50,000 lifetime spend. Use as a Performance Max signal is not stated there |

Sources: F530, F531, F532, F533, F534, F535, F536, F676, F698, F699, F730, F738, F788, F789, F790, F791, F875, F888, F889, F890

#### Audience signals, Customer Match and optimized targeting: creator video claims
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video "Search Themes Best Practices For Pmax Audience Signals", date not given [S] | Lead generation accounts with customer data should connect a CRM such as HubSpot to feed live customer and qualified lead lists. (the creator's own test) | Compare a campaign fed by a continuously synced list against one with a manual monthly upload, same budget, for at least 30 days. | Partly supported: the platform says lists can be refreshed by continuous CRM syncing or manual upload and should be refreshed regularly. [S] |
| Creator video "The PMax Lie: Why Audience Signals Feel Like Control (But Aren't)", date not given [S] | With optimized targeting off, Demand Gen respects audience choices, whereas Performance Max overrides signals to pursue conversions. (quotes the platform) | Run a Demand Gen ad group with optimized targeting off and check that delivery stays on the chosen audiences; look for the "Total: Expansion and optimized targeting" row. | Partly supported: the platform says optimized targeting may reduce or stop serving on your signals, and that it is optional. [S] |
| Creator video on Performance Max audience signals and search themes explained, date not given [S] | Advertisers cannot choose targeting directly in Performance Max campaigns. (opinion) | Check whether Performance Max settings offer a Targeting-style restriction; compare reach with and without a signal. | Consistent with the platform description of keywordless targeting powered by AI. [S] |

Sources: F1088, F1124, F1176, F1163

#### Customer Match: AI assistant answers
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google's advisor assistant, session date not given [A] | Base-tier Customer Match use needs no spend minimum, so it can suppress current buyers or guide automated bidding. | Upload a list to a new account under Exclusions and Observation and see whether it is accepted. | Partly matches the official ruling on Observation and Exclusions. [A] |
| Same assistant [A] | Targeting setting or manual bid adjustments need 90 days of history and more than USD 50,000 lifetime spend, converted monthly for non-USD accounts. | Check the Targeting option in a young account. | Matches the official pages. [A] |
| Same assistant [A] | Data must be first-party, with valid consent signals where regulations require. | Review consent fields before upload. | Partly matches: official pages detail consent for the EEA. [A] |
| Same assistant [A] | Records not refreshed within 540 days expire. | Note upload dates and watch list size at 540 days. | Matches the official pages. [A] |
| Same assistant [A] | A segment needs 100 active matched users to serve on Search, YouTube or Display; below that, delivery pauses. | Track list size against 100. | Partly matches: official pages set 100 active users but do not say "pause". [A] |

Sources: F1081–F1087

## 5. What is not known

- The method behind the AI Max figures of 14% (typical uplift) and 27% (campaigns mostly on exact and phrase match): Google's post gives no baseline, sample or period for the first and says the second comes from internal 2025 data for non-Retail advertisers; and how keywordless matching works. Sources: F1261, F1263, F1265.
- No page found gives the date the broad match modifier was retired; they describe it as no longer a separate match type.
- Pages disagree on whether plural/singular versions need adding for broad keywords: one advises adding both; the close-variant page says all match types include plurals.
- On the "Search terms report" page, negatives cannot be added directly; other pages say tick the term and choose Add as negative keyword. No page reconciles this.
- Another help page (diagnosing blocked keywords) says negatives do not match misspellings or casing variants; the search terms report page says they are covered automatically.
- Whether Google's 62% broad match figure, the Smart Bidding Exploration figures (18% and 19%) and the case-study results apply to your account type: no sample, period or conditions given.
- No thresholds from Google on when to use phrase/exact versus broad match by spend or conversion volume; video thresholds are unverified.
- Whether the negative keyword prediction tool will reach Search campaigns: Google says it may roll out later.
- Performance Max priority: beyond the two identical-match tiers, Google's page gives AI relevance prioritization and then Ad Rank [M] ([source](https://support.google.com/google-ads/answer/2756257?hl=en)); it does not say how the relevance score is computed.
- How Final URL expansion and URL scope controls behave in AI Max versus Performance Max: the pages describing the choices mostly address Performance Max, and the AI Max page confirms only the URL inclusion rule.
- Which bid strategies AI Max requires beyond "not manual CPC", and what "locations of interest" means exactly.
- Whether the AI Max text guidelines beta is visible to every advertiser as of December 2026.
- What happens to existing DSA page feeds, targets and negative keywords when DSA campaigns are upgraded to AI Max in February 2027.
- The rule builder for website visitor segments (which events and how long a visitor stays) is not described in any page found.
- A platform page states that to exclude brand traffic from a Performance Max campaign you first build a brand list and then apply it to the campaign as a brand exclusion [M] ([source](https://support.google.com/google-ads/answer/13607727?hl=en)); the exact screen steps for attaching it are not given; only the Shared library location and the AI Max panel are stated.
- The 2023 test of privacy-preserving signals reports lower spend and lower conversions per dollar but not total conversions.
- Platform pages disagree with creator video claims on the search theme limit (10 and beta in the video, 50 in the help pages); the help pages' 50 as of 8 December 2025 is used here.
- Whether Customer Match lists may be used as Performance Max audience signals without the spend minimums is not stated on the Customer Match policy page.
- Whether Customer Match works as a Performance Max audience signal for accounts below the 90-day, USD 50,000 mark: no page found says.
- The default membership duration: a platform page states that for a data segment on the Display Network and on Google Search the default is 30 days and the maximum is 540 days [M] ([source](https://support.google.com/google-ads/answer/2472738?hl=en)); the page that says unlimited by default with a custom limit is not reconciled with this.
- Whether an upload file has a header row: one help page says none, another lists required headers; the mailing-address header list also differs inside one page.
- Which store sales model types apply to which advertiser or region, beyond the countries listed for automated dynamic values.
- Exact definition of "Presence or interest", and how location exclusions work: not covered by the pages used for this part.
- Whether the Google Ads API and Google Ads Editor now support optimized targeting (the page says this was planned).
- Evidence for the Google-reported performance averages (sample, period) is not given.

## 6. Check yourself

1. You add the exact match keyword `[running shoes]`. Does that mean only the search "running shoes" can trigger your ad?
   **Answer:** No. Exact match still matches close variants such as misspellings, plurals, reordered words, function-word changes, implied words, synonyms and searches with the same intent, and advertisers cannot opt out. Check the search terms report to see what it actually matched.

2. A colleague types plain text into the keyword box without any symbols. Which match type did they create, and why does it matter?
   **Answer:** Broad match, because a keyword with no match option set is treated as broad. It matters because broad is the widest reach and the only type that uses all signals, so it should be paired with Smart Bidding.

3. You add the negative keyword `-house`. A search for "blue houses" still shows your ad. Why?
   **Answer:** Negative keywords do not match close variants, so the plural "houses" is a different word. You must add plurals and synonyms yourself.

4. Where can negative keywords live, and what is the catch with a shared negative keyword list?
   **Answer:** At ad group, campaign, list and account level. A list does nothing until it is applied to specific campaigns, and editing it changes every campaign that uses it. A list cannot be deleted while any campaign still uses it.

5. You add a search theme to a Performance Max asset group. Does the campaign now serve only on those searches?
   **Answer:** No. A search theme is an optional suggestion that adds to the queries Performance Max already predicts. It still follows brand exclusions and negative keywords. If the same search could be served by an exact match keyword in a Search campaign, the exact keyword takes priority.

6. You want Performance Max to stay off searches for your own brand, because a separate Search campaign covers them. Which control fits, and what should you watch afterwards?
   **Answer:** A brand exclusion on the Performance Max campaign. It covers misspellings and subsidiary brands. Monitor reach and performance afterwards, because some conversions may have come from that brand traffic.

7. A teammate adds an audience signal and, five days later, says it failed and changes it. What went wrong?
   **Answer:** Models can take up to 2 weeks to integrate new signals, and a Performance Max campaign should run at least 6 weeks. Changing the signal every few days restarts the integration. A signal is also a hint, not a limit, so delivery may go beyond it.

8. Your Customer Match upload of 10,000 rows is accepted, but the list does not serve. Name three things to check.
   **Answer:** Any three of these: the list needs 100 active users to serve, and most match rates are between 29% and 62%; the data should be cleaned (lowercase, no spaces, country code on phones); only the first 100 rows are pre-checked; processing can take up to 48 hours; extra targeting on top of the list can shrink reach; and the list must be refreshed within 540 days.

9. A small advertiser with under USD 50,000 lifetime spend wants to use a customer list. What can it do with it?
   **Answer:** Use it under Observation, to give bidding more information without limiting who sees ads, and under Exclusions, to keep ads away from existing buyers. The Targeting setting and manual bid adjustments need at least 90 days of Google Ads history and more than USD 50,000 lifetime spend.

10. You turn on AI Max with Final URL expansion and then add a "URL contains" rule to keep traffic on your shoes pages. Does the rule fence the traffic?
    **Answer:** No. With expansion on, the rule only guides the AI and other pages can still be used. URL inclusions limit ads to your chosen URLs only when Final URL expansion is off. Pinned assets are also ignored when both text customization and expansion are on.

## 7. Connects to

- [01 — System model](01-system-model.md): Ad Rank decides ties between a search theme, a keyword and AI Max campaigns, and learning periods shape when to judge changes.
- [02 — Signals](02-signals.md): conversion data and consent signals decide what Smart Bidding, audience signals and Customer Match can learn from.
- [03 — Campaign structure](03-campaign-structure.md): Search, Performance Max and Demand Gen campaigns each treat keywords and audiences differently, and consolidated structure helps the AI.
- [04 — Bidding and budget](04-bidding-budget.md): broad match, AI Max and Customer Match bidding signals need automated bid strategies, not manual CPC.
- [06 — Creative](06-creative.md): text customization, pinned assets and asset quality interact with the AI targeting choices here.
- [13 — Policy and privacy](13-policy-privacy.md): Customer Match policy, consent rules for the European Economic Area and sensitive-content limits apply to every list you upload.
- [22 — Placements and brand safety](22-placements-brand-safety.md): brand exclusions, content exclusions and negatives are the firm boundaries on where AI-driven campaigns appear.

## 8. Changelog

What changed in this module after its first check, newest first.

| Date | What changed | Where |
|---|---|---|
| 2026-12-17 | Card G-07: section 2.2 described only what the help page says about broad match with Smart Bidding. Added Google's March 2023 Think with Google article (by two Google engineers) saying broad match now reads intent with language models and weighs the ad group's other keywords and landing page more, beside Google's help pages that weigh relevance together with Ad Rank. Section 2.5 said search term matching can serve for searches no keyword matches, with no source from Google; it now cites Google's 6 May 2025 AI Max post, including its 14% and 27% figures and what the post leaves out | 2.2, 2.5, 5 |
| 2026-12-17 | AI Max and the API: one help page says not available (and says support was expected in 2025), the developer page describes it. Both now stated. Added the September 2026 upgrade of the Broad match keywords setting, the language limit on close variants and the relevance step in the keyword-or-theme order. New page: [which searches your ads can enter](reference/search-matching.md) | 2.1, 2.2, 2.5, 2.7 |
| 2026-12-16 | The pointer for Ad Rank named module 03; it now names and links module 01 | 2.5 |
| 2026-12-16 | Said no page found describes ranks below the two identical-match tiers. Google gives relevance prioritisation, then Ad Rank | 5 |
