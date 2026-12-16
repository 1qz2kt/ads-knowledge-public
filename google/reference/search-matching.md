# Which searches your ads can enter: matching and selection rules

Verified on: 2026-12-17 · Tags: see [README](../README.md#evidence-tags)

One ordered flow, from a person's search to the auction: what makes a keyword, a negative keyword, a search theme, AI Max or Performance Max eligible, and which one wins when several match. Each step says what Google states and cites the fact behind it. Use this page to look up a rule. Use [05 — Audiences and keywords](../05-audiences.md) and [03 — Campaign structure](../03-campaign-structure.md) to understand it.

## How to read it

- `[M]` is a statement on a Google Ads Help page or Google developer page, read on 2026-12-17; facts reused from the library (F50 to F62) were read on 2026-12-05. `[I]` is our own reasoning, and the text says so each time. Where Google does not state an ordering step, the step is marked `[I]`.
- `Sources: F..` numbers belong to this page. To see a fact and its address: `python3 research-kit/tools/kb_query.py --facts google/research/facts.jsonl --cite search-matching F1`
- Google's pages give no formula for relevance or for Ad Rank in these steps, and this page gives none. Ad Rank is explained in [01 — System model](../01-system-model.md).
- Google rewrites these pages often. Where two pages disagree, both are shown and marked **Pages disagree**.

## The flow at a glance

| Step | What happens | Who decides | Tag |
|---|---|---|---|
| 1 | The search is interpreted and candidate keywords are retrieved | Google | [M] |
| 2 | Candidates are checked: match type, then campaign and ad group checks, including negative keywords | Match type, your negatives and settings | [M] |
| 3 | Any eligible keyword identical to the search is preferred, in every match type | Google's priority rules | [M] |
| 4 | Rank 1: an identical exact match keyword | Priority rule | [M] |
| 5 | Rank 2: identical phrase or broad keywords, AI Max keywords, and Performance Max search themes | Priority rule | [M] |
| 6 | No identical keyword: AI relevance keeps only the most relevant ad groups or asset groups | Google's AI | [M] |
| 7 | Ties are broken by Ad Rank | Auction | [M] |
| 8 | Ad groups without keywords compete on Ad Rank alone | Auction | [M] |
| 9 | One ad per advertiser enters the auction | Auction | [M] |

## Step 1. The search is interpreted and candidates are retrieved

Google interprets the search, accounting for spell-corrections, synonyms and related concepts, and retrieves potentially relevant keywords whose status is enabled rather than "low search volume". [M]

Sources: F23

## Step 2. Eligibility: match type first, then campaign and ad group checks

Before the auction, each retrieved keyword is checked for eligibility by its match type. Then the campaign and ad group are checked: budget, geotargeting, audience targeting, negative keywords, at least one approved creative and landing page, and time-of-day restrictions. [M] Google lists these checks together and gives no order inside the second group. [I]

Sources: F24

### 2a. Match types decide how far a keyword reaches

| Match type | Written as | What it can match | Tag |
|---|---|---|---|
| Broad | No symbol. Every keyword is broad unless you choose another type | Related searches, including some that do not share the keyword's literal meaning, plus everything phrase and exact would catch | [M] |
| Phrase | `"tennis shoes"` | Searches that include the keyword's meaning; the meaning can be implied and the search can be more specific | [M] |
| Exact | `[red shoe]` | Searches with the same meaning or intent as the keyword. The most control, the fewest searches | [M] |

Broad match uses recent user search activity, the content of landing pages and assets, and the other keywords in the same ad group as signals. [M] Google recommends Smart Bidding for all match types and says it works best with broad match. [M]

Sources: F13, F14, F15, F16, F18

### 2b. Close variants apply to every match type and cannot be turned off

By default all match types can match close variants, and there is no opt-out. [M] An exact match keyword can match misspellings, singular and plural forms, word stems, abbreviations and accents in all languages, plus reordered words, added or dropped function words, implied words, synonyms and paraphrases, and searches with the same intent. Implied words, synonyms and same-intent matching are limited to a listed set of languages. [M] Phrase match can cover the same categories. [M] The language of a search comes from the search terms, not from the user's location. [M]

**Pages disagree** on phrase match and word order. The close variants page lists reordered words for phrase match (F21). The phrase match update page says word order continues to affect matching and that ads do not show when a change of wording changes the meaning (F58). Google's match types page does not mention word order (F15). [I]

Near-identical broad keywords, such as "red car" and "car red", are treated as duplicates, and the one with the higher Ad Rank is used. [M]

Sources: F17, F19, F20, F21, F22, F58

### 2c. Negative keywords remove a search before any ranking

Negative keywords are one of the eligibility checks of Step 2. [M] So a negative removes a keyword's chance to enter, and no priority rule is applied to what it removed. [I] Google does not state this consequence in these words.

| Negative type | Blocks when | Google's example, negative `running shoes` | Tag |
|---|---|---|---|
| Broad (the default) | The search contains all the terms, in any order | Blocks "blue running shoes" and "shoes running"; does not block "running shoe" or "blue tennis shoes" | [M] |
| Phrase | The terms appear in the same order, extra words allowed | Blocks "blue running shoes"; does not block "shoes running" | [M] |
| Exact | The terms appear in the same order with no extra words | Blocks only "running shoes"; allows "blue running shoes" | [M] |

Negatives do not match close variants or other expansions. With a broad negative "flowers", ads are not eligible for "red flowers" but can serve for "red flower". Add synonyms and singular or plural forms yourself. Casing and misspellings are handled automatically. [M] A negative keyword stops working for a search longer than 16 words when it comes after the 16th word. [M]

Sources: F28, F29, F30, F31, F55

### 2d. Where negatives reach in each campaign type

| Where | Rule | Tag |
|---|---|---|
| Performance Max | Negative keywords apply to Search and Shopping inventory only, not Display or Video | [M] |
| Account level | One list applies automatically to search and shopping inventory in Search, Performance Max, App, Shopping, Smart and Local campaigns; match type is chosen per negative; no close variants | [M] |
| AI Max | Negatives are respected with AI Max on | [M] |
| Search themes | Exclusions and negative keywords still apply to a Performance Max campaign that uses themes | [M] |
| Performance Max brand traffic | Brand exclusions can block misspellings and brand names in foreign scripts, which negatives cannot. Google recommends them over negatives for brand traffic | [M] |

Sources: F33, F40, F46, F47, F48

### Limits that matter in this step

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| Words in a keyword, maximum | 10 words | Keywords | 2026-12-05 | F50 |
| Negative keywords at account level, maximum | 1,000 | Account-level negative keywords | 2026-12-05 | F51 |
| Negative keywords per Performance Max campaign, maximum | 10,000 | Campaign-level negatives, Performance Max | 2026-12-05 | F52 |
| Negative keyword lists per account, maximum | 20 lists | Shared negative keyword lists (up to 5,000 negatives each) | 2026-12-05 | F61 |
| Word position after which a negative stops working | 16 words | Searches longer than 16 words | 2026-12-05 | F55 |
| Search themes per asset group, maximum | 50 | Performance Max (raised from 25) | 2026-12-05 | F53, F54 |

## Step 3. Identical keywords are preferred, in every match type

Eligible keywords identical to the search term are prioritized across all match types. Broad match can route traffic to identical keywords without repeating them in exact and phrase match. [M] "Identical" includes a spell-corrected search term but not a plural or a synonym. [M]

Sources: F6, F25

## Step 4. Rank 1: an identical exact match keyword

An exact match keyword identical to the search term is prioritized over any broad or phrase keyword and over a Performance Max campaign. [M] A Search campaign with an exact match keyword is prioritized to serve over Performance Max when a query matches that keyword. [M]

Sources: F2, F57

## Step 5. Rank 2: identical phrase or broad keywords, AI Max and search themes

Phrase and broad match keywords, including AI Max, or search themes, that are identical to the search term come next, as one group. [M] Search themes follow the same prioritization as phrase and broad match keywords, and behave like them in Search campaigns. [M] Themes are optional and additive: they add to the queries and placements Performance Max predicts from assets, feeds and landing pages. [M] Google advises against near-synonym themes such as "car" and "automobile". [M]

Sources: F3, F8, F32, F33, F34

## Step 6. No identical keyword: relevance picks the candidates

When keywords are not identical, only the most relevant ad groups or asset groups are considered. Relevance comes from the meaning and context of the search term, all keywords in the ad group and the ad group's landing pages. This applies to keyword-based Search campaigns, including AI Max ad groups with keywords, and to Performance Max asset groups with search themes. [M] Google gives no scoring method. [I]

Searches on Lens, AI Mode, AI Overviews or auto-complete are not considered identical to a keyword, so relevance prioritization selects the ad groups that best fit the user's overall intent. [M]

Sources: F4, F11

## Step 7. Ties are broken by Ad Rank

If several Search keywords or Performance Max search themes are equal under the earlier criteria, the one that produces the highest Ad Rank is prioritized. If several ad groups have related relevance, the one with the higher Ad Rank enters the auction. [M] If a query can match both an AI Max for Search campaign and a Performance Max campaign, the one with the highest Ad Rank serves. [M] After an ad enters the auction, the cost per click is the minimum needed to clear the Ad Rank thresholds and beat the competitor immediately below. [M]

Sources: F5, F12, F56

## Step 8. Ad groups without keywords compete on Ad Rank alone

Dynamic Search Ads, AI Max ad groups without keywords and Performance Max asset groups without search themes are selected by the highest Ad Rank compared with other ads in the account. [M] No relevance step is described for them. [I]

Sources: F7

## Step 9. One ad per advertiser enters the auction

For each ad group with an eligible keyword, the responsive search ad system assembles the best-performing creative, and bids are calculated for Ad Rank. The system selects the best mix of relevance and Ad Rank among candidates. The highest-Ad Rank ad from each advertiser enters the auction, and the ads with the highest Ad Rank across all advertisers are shown. [M]

Sources: F26, F27

## When the rule above does not give the result you expect

Google lists reasons an intended ad group does not serve: low search volume (the keyword is temporarily inactive), disapproval of all its creatives or landing pages, targeting that does not match the search, and a budget-restricted campaign. [M] The rules also do not apply to Shopping or other Google inventory, so a Shopping ad may appear beside an exact match ad. [M] The Ad preview and diagnosis tool shows whether AI prioritization rejected your ad group. [M]

Sources: F9, F10, F59

## The three special cases

### The Broad match keywords campaign setting

With the setting on, keywords are treated as both exact and broad for prioritization, and only searches identical to a keyword are affected. If the same keyword is an exact keyword in another campaign, the one with the highest Ad Rank is sent to the auction. [M] Google's page, still written in the future tense on 17 December 2026, says that starting September 2026 campaigns using the setting are upgraded to AI Max automatically. [M] After the setting is off or the campaign has moved to AI Max, broad keywords are not treated as exact in prioritization. Adding copies of the exact keywords keeps that behaviour; converting broad keywords to exact removes their historical keyword statistics. [M]

Sources: F35, F36, F37, F38

### AI Max for Search

Turning on AI Max also turns on search term matching, which expands reach with broad match and keywordless technology and can be switched off for an ad group. [M] Search term matching does not work with manual CPC bidding. [M] In the API, an ad group can set `disable_search_term_matching`; once disabled, the individual keyword match types take effect, otherwise all keywords are treated as broad match. [M] Brand exclusions are set at campaign level; brand inclusions at campaign or ad group level, and an ad group inclusion overrides the campaign one. [M] AI Max is not effective if the campaign is limited by budget. [M] The search terms report adds an AI Max match type and a Source column. [M]

**Pages disagree** on API support. One help page says AI Max is not yet available in the API or Editor (F62). The developer page describes enabling it with `Campaign.ai_max_setting.enable_ai_max` and refers to v25 and v26 (F44). Editor support is not stated on either page.

Sources: F39, F42, F43, F44, F45, F41, F60, F62

### Performance Max with Search

Performance Max reaches Search through keywordless targeting and through the search themes you add, which add to what it predicts. [M] The search terms insights Source column shows whether a query came from your search themes or from keywordless targeting. [M] Where a keyword and a Performance Max campaign could serve the same search, Steps 4 to 8 above decide. Where Google does not say how Performance Max candidates are scored against each other within one campaign, this page does not either. [I]

Sources: F32, F49

## What it does not say

- Google gives no formula for relevance, no weights, and no figure for how often a given step decides.
- No page found states in what order the eligibility checks of Step 2 run against each other.
- How Performance Max scores its own candidates against each other inside one campaign is not described on the pages read.

## Worked example (Google's own keywords, our own sequence)

Google's page uses the search "running shoes" with the keywords "shoes", "shoes for running", "marathon shoes", "footwear for running" and "running shoes". With no identical keyword, the broad keywords are all eligible and the most relevant, "shoes for running" and "footwear for running", advance. With an identical "running shoes" keyword, only that keyword advances. [M] If a negative `running shoes` existed, the search would be blocked at Step 2 before any of this. [I] Illustrative walk-through, not a Google table: the identical keyword takes Step 3, so Steps 6 and 7 are not reached. [I]
