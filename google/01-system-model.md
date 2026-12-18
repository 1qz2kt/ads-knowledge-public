# 01 — System model

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (1 statement that said something was not known corrected from platform pages) · Corrected on: 2026-12-18 (budgets and the Learning status: the page that says budget changes never trigger it and the geo experiments page that gives a 20% rule are now both stated; see 15, section 7) and 2026-12-17 (the matching and one-ad-per-advertiser steps of the auction reworded, and what is unpublished added, by card G-07; the simulators section completed by card G-05; earlier that day: the six Ad Rank factors, the price, the 1 June 2026 pacing wording and the impression share formula corrected, and the learning durations table completed; see section 8); earlier on 2026-12-16 (August 2026 bidding change, monthly limit and Enhanced CPC)

**Where this sits:** This is the second module in the chain. It builds on the account basics in module 00 and explains the machinery (auction, quality, price, budget, learning) that the structure, bidding, audience, creative and diagnostics modules all rely on.
**Read first:** [00 — Foundations](00-foundations.md)
**After this you can:**
- Explain why an ad with a lower bid can beat one with a higher bid in the same auction.
- Say what Quality Score is, and why it is a diagnostic and not an auction input.
- Work out what a click costs, what a daily budget really allows, and what the monthly limit is.
- Tell what the Learning status means, and which changes do and do not trigger it.
- Walk through the checks for an ad that is not showing, and use simulators and impression share to judge a change.

## 1. The idea in plain words

Picture a shop window on a busy street. Every time a passer-by stops and says what they are looking for, a quick contest happens behind the scenes. Every advertiser whose ad could fit that request is checked: is the ad approved, is the budget still available, is the place and time right? The ads that pass are scored, and the scores decide who gets the spots and in what order. Then the contest is forgotten, and the whole thing starts again for the next person who stops.

Here is the surprise for a newcomer: the score is not simply the biggest bid. It mixes what you are willing to pay with how useful and relevant Google judges your ad and your page to be for that particular search. That is why a careful advertiser with a modest bid can sit above a careless one who pays more, and why the same ad can win one minute and lose the next.

The price works in the same spirit. The number you set is a ceiling, not a bill. On a win you pay roughly the least needed to stay ahead of the next advertiser, so you often pay less than you offered.

Money is also handled with some give. A daily budget is an average, so on a busy day the system may spend more than the figure and on a quiet day less, with a monthly ceiling that protects you. Automatic bidding adds one more layer: it sets the bid fresh for every contest, and after a big change it needs a little time to settle.

When something looks wrong, you do not have to guess. There are tools that replay the past week under a different bid, reports that show how much of the available traffic you caught and who you met in the contest, and a fixed order of checks for an ad that is missing. A beginner who understands this picture can read most of what Google Ads shows without being fooled by it.

### Key terms used in this module

- [**auction**](14-glossary.md#auction): the automatic contest that runs for every search; every eligible ad enters, and it is run again for the next search, so results can differ each time. [M]
- [**Ad Rank**](14-glossary.md#ad-rank): the set of values that decides whether an ad may show and, if so, where; it is calculated on every search and recalculated for each position. [M]
- [**Ad Rank threshold**](14-glossary.md#ad-rank-threshold): the minimum Ad Rank an ad must reach to appear, set dynamically at the time of each auction; higher positions and lower-quality ads face higher thresholds. [M]
- [**ad asset**](14-glossary.md#ad-asset): an extra piece of information (a link, a callout, an image, a phone number) attached to an ad; Ad Rank decides whether assets show. [M]
- [**Quality Score**](14-glossary.md#quality-score): a 1–10 number shown per keyword in the account, summarizing three components; it is diagnostic and not an input in the auction. [M]
- [**expected CTR**](14-glossary.md#expected-ctr): the likelihood your ad is clicked when shown (clicks divided by impressions), normalized for position. [M]
- [**ad relevance**](14-glossary.md#ad-relevance): how closely the ad matches the keyword. [M]
- [**landing page experience**](14-glossary.md#landing-page-experience): the quality of the page people reach after clicking; it affects both Quality Score and Ad Rank. [M]
- [**max CPC**](14-glossary.md#max-cpc): the maximum cost-per-click bid, the most you will pay for one click; a ceiling, not the price. [M]
- [**actual CPC**](14-glossary.md#actual-cpc): what you really pay for a click, often less than the max CPC because you pay only the minimum needed to hold your Ad Rank. [M]
- [**daily budget**](14-glossary.md#daily-budget): the average amount per day you are willing to spend on a campaign. [M]
- [**overdelivery**](14-glossary.md#overdelivery): spend on a single day of up to 2 times the average daily budget; also the gap between served cost and billed cost, which you are not charged. [M]
- [**monthly charging limit**](14-glossary.md#monthly-charging-limit): the average daily budget multiplied by 30.4; you will not pay more than this in a month. [M]
- [**auction-time bidding**](14-glossary.md#auction-time-bidding): setting the bid separately for each auction from the user's search context, instead of one fixed number you typed in. [M]
- [**learning period**](14-glossary.md#learning-period): the time after a significant change when bidding models adjust to new data; shown as the Learning status, never longer than 7 days. [M]
- [**impression share**](14-glossary.md#impression-share): a report metric: impressions received divided by estimated eligible impressions [M]; the plain reading of the lost-share columns is an interpretation. [I]
- [**simulator**](14-glossary.md#simulator): a what-if calculator in Google Ads that estimates how clicks, cost and conversions might have changed under a different bid, using the last 7 days of data. [M]
- [**keyword status**](14-glossary.md#keyword-status): a label in the Status column of the Keywords view saying whether a keyword can currently be matched to searches. [M]
- [**first page bid estimate**](14-glossary.md#first-page-bid-estimate): the bid likely needed for your ad to reach the first page of results; not a guarantee. [M]
- [**Ad Preview and Diagnosis tool**](14-glossary.md#ad-preview-and-diagnosis): a tool that shows whether and how your ad would appear for a search without you searching on Google yourself. [M]

## 2. Mechanics

### 2.1 The auction and Ad Rank

#### What the auction is
Every time someone searches on Google, the system has to decide which advertisers' ads appear, how many, and in what order. It does this with an [**auction**](14-glossary.md#auction): an automatic, per-search contest that every eligible ad enters each time it could appear for that search [M]. The auction is run again for the next search, so the same ad can win, lose or sit in a different position from one search to the next [M]. An **impression** is one showing of an ad; a **click** is a person selecting it; a **keyword** is the word or phrase an advertiser chooses to make an ad eligible for searches [I].

The sequence for one search, as the help pages describe it:
1. **Matching.** The system starts by finding the ads that match the search. In keyword-based Search that means ads whose keywords match [M]. A March 2023 article by two Google engineers, published on Think with Google, says broad match now uses language models to read the intent of a search, including word order [M], and Google's May 2025 AI Max post says search term matching can reach searches through keywordless technology as well as through keywords [M]. For the language model and for keywordless matching, we found no Google publication of how queries are chosen, among the sources read.
2. **Eligibility checks.** Campaigns and ad groups must pass checks on budget, geotargeting (the places you chose to reach), audience targeting, negative keywords (words you chose to exclude), an approved ad and landing page, and time-of-day restrictions [M]. Ads aimed at a different country, or disapproved for a policy violation, are ignored in the auction [M]. An ad also cannot show when its daily budget is used up or it was disapproved [M].
3. **One ad per advertiser.** Each advertiser's single highest-ranking ad enters the auction [M]. Before that, Google's help says the system selects the best combination of relevance and Ad Rank among the candidate keywords and ads [M]. Keywords from the same account that match the same search term do not compete with each other [M], and an advertiser never bids against itself, in either the top or the bottom auction [M].
4. **The contest.** The auction runs and the ads with the highest Ad Rank across all advertisers are shown [M].

Google runs a separate auction for each ad location on the results page (for example above the organic results and below them), not one auction for the whole page [M].

The same principle extends beyond Search keyword ads. When several campaigns could serve the same impression, Google Ads prioritizes the one with the highest Ad Rank [M]. Performance Max campaigns in one account do not compete with each other: the one with the highest Ad Rank enters the auction [M]. In Performance Max, when a search query is not identical to an eligible Search keyword, the campaign or ad with the highest Ad Rank is selected [M]. When several ads or data segments match a visitor, Google Ads again picks the ad with the highest Ad Rank to enter [M]. Display ads are likewise ranked against other advertisers' ads by Ad Rank [M].

#### What Ad Rank is
[**Ad Rank**](14-glossary.md#ad-rank) is a set of values that decides two things: whether an ad is eligible to show at all and, if eligible, where on the page it appears [M]. It is calculated on every search and recalculated for each position on the results page [M]. Within one auction it is calculated twice: first to decide eligibility, then to order the eligible ads [M].

The About Ad Rank page lists six factors [M]: your bid; the quality of your ads and landing page; the Ad Rank thresholds; the competitiveness of an auction; the context of the person's search; and the expected impact from your ad assets and other ad formats. The table groups what other pages add under those six [I]:

| Element | What the help pages say |
|---|---|
| Your bid | The [**max CPC**](14-glossary.md#max-cpc) (maximum cost per click) is the most you are willing to pay for a click [M]. With Smart Bidding, Google sets the bid for each auction from the user's search context [M]. A higher bid generally helps an ad reach a higher position [M]. |
| Auction-time ad quality | Ad Rank combines auction-time ad quality, the max CPC bid and the Ad Rank thresholds, among other factors [M]. Ad quality is judged in real time; it differs from the 1–10 Quality Score shown in the account (see 2.2) [M]. |
| Ad Rank thresholds | Minimum scores an ad must reach in order to show [M]. |
| Competition | A larger Ad Rank gap makes the higher-ranking ad more likely to win, but it may pay a higher cost per click [M]. |
| Context | Search terms, searcher location, device type, search time and other context [M]. |
| Ad assets | Assets that show beyond headlines and descriptions are part of Ad Rank, alongside bids, ad quality and landing page quality [M]. |

An **ad asset** is an extra piece of information attached to an ad, such as a sitelink or callout [I]. Callouts, for example, need at least 2 to be eligible and up to 4 can show at one time, depending on space [M].

No platform page found publishes a formula or point scale for Ad Rank, or says how the factors are weighted. The numbers used on the help pages are labeled illustrations. To read the examples below, treat Ad Rank as a single score where higher wins [I].

#### Ad Rank thresholds
An **Ad Rank threshold** is the minimum Ad Rank an ad must reach to appear [M]. Key properties:
- Thresholds are set dynamically at the time of each auction [M].
- They are set by your ad quality and then adjusted by ad position, search topic, user signals, location and device type [M].
- Ads in higher positions have higher thresholds [M]. Top-spot thresholds are generally higher than elsewhere, which is why top ads typically have higher costs per click [M]. On the Search Network, both thresholds and actual CPCs are typically higher for ads above search results [M].
- Lower-quality ads face higher thresholds [M]. Ad quality therefore decides whether an ad can appear at all [M], and Google also requires a minimum ad quality level before any ad can show [M].
- To be eligible for a top spot, an ad must meet the relevant thresholds [M].

The help pages give an illustration: a minimum Ad Rank of 0 to show anywhere on the results pages and 40 for the top location above search results [M]. These are examples, not real values.

#### Why a higher bid alone does not win
Ad Rank is not the bid. A relevant keyword and ad can win a higher position at a lower price even when a competitor bids more [M]. Two mechanisms explain this: quality changes the thresholds the ad must clear, and quality is itself part of the score [M]. A low Ad Rank can come from low quality, insufficient bids or restrictive targeting [M].

**Worked example 1: a high bid with low quality** (all scores invented for illustration, using the help page's illustrative thresholds of 0 and 40) [I].

| Advertiser | Max CPC | Ad quality | Ad Rank (invented) | Result |
|---|---|---|---|---|
| A | $4.00 | Poor | 35 | Clears 0, misses the top threshold of 40: cannot take the top location |
| B | $2.00 | Good | 55 | Clears 40: takes the top location |

B wins the top location despite bidding half as much, because its score is higher and it clears the top threshold [I]. A may still appear in a lower location if its 35 clears that location's threshold [I].

**Worked example 2: what the winner pays.** In each auction you pay the least needed to clear the Ad Rank thresholds and beat the advertiser just below you [M]. In the help pages' example, an advertiser with Ad Rank 50 and no other eligible competition pays just enough to beat the minimum Ad Rank of 40 [M]. If no competitor below clears the thresholds, you pay only the reserve price, which is the threshold rounded up to the minimum billable unit in your country [M]. Continuing example 1 with B at 55 and A at 35: B must stay above both A's 35 and the top threshold of 40, so the binding requirement is 40 and B pays what is needed to hold 40 [I]. Section 2.3 covers the price in detail.

#### Where this appears in the product, and mistakes to avoid
- The Ad Rank threshold and Ad Rank are not shown as a number in the account; what you can see are consequences (position, impression share, Auction insights, see 2.6) [I].
- The preview tool shows one auction only, so an ad missing from it does not prove it never appears [M].
- Mistake: assuming position is stable. Ad position and whether an ad shows at all can fluctuate from search to search [M].
- Mistake: raising bids when the real problem is quality. A low Ad Rank can come from quality, bids or targeting, so check which one it is first [M].
- A help page about a top/bottom auction change states that the unfair advantage policy still applies within a single ad location and that the change does not loosen query matching or change how many top ads are shown [M].

Sources: F829, F5, F8–F10, F14, F15, F20–F24, F26–F28, F32–F34, F41–F51, F55, F74–F76, F78, F79, F82–F88, F93, F95, F96, F98, F149, F175, F196, F201, F209, F280, F298, F362, F849, F851, F856

### 2.2 Quality Score and ad quality

#### Two different things: auction-time ad quality and the Quality Score number
**Ad quality** is Google's estimate of how useful and relevant your ad and landing page are for a given search. It varies with the context of every search [M]. The auction uses real-time evaluations of three components of ad quality, not the Quality Score itself [M]. [**Quality Score**](14-glossary.md#quality-score) is a 1–10 number shown in the account for each keyword, based on estimated performance compared with other advertisers [M]. The help pages are explicit that Quality Score values are diagnostic and are not inputs in the ad auction [M], and that it is not used at auction time to determine Ad Rank [M]. Auction-time ad quality differs from the 1–10 number [M].

So why does Quality Score exist? It is a summary you can use to diagnose weak spots, built from the same three components the auction looks at in real time [M].

#### The three components
| Component | Plain meaning | What Google advises when it is weak |
|---|---|---|
| [**Expected CTR**](14-glossary.md#expected-ctr) (expected click-through rate) | The likelihood your ad is clicked when shown. CTR is clicks divided by impressions: 5 clicks from 100 impressions is a CTR of 5% [M]. | If Below average or Average, improve ad text and calls to action [M] |
| [**Ad relevance**](14-glossary.md#ad-relevance) | How closely the ad matches the keyword [M] | If Below average or Average, make ads more relevant to the keyword (improve ad-to-keyword match) [M] |
| [**Landing page experience**](14-glossary.md#landing-page-experience) | The quality of the page people reach after clicking, usually the ad's final URL [M] | If Below average or Average (one page says "not Above average"), improve the landing page [M] |

Each component is rated Above average, Average or Below average [M]. Quality Score combines the three [M]; no page found says how they are weighted or combined.

Details that matter:
- **Expected CTR is normalized for position.** A high position on the page does not raise the expected CTR rating [M].
- **Assets do not raise Quality Score.** Adding assets does not improve it, because their influence is removed from expected CTR [M]. Assets still count in the auction through Ad Rank (2.1) [M].
- **Landing page experience affects both Quality Score and Ad Rank** [M]. The landing page and display URL must share the same domain under Google Ads policy [M]. Conversion rate does not change the landing page experience status but can be used to measure and optimize it [M]. Google does not require a separate mobile site, but the information should be easy to find on mobile [M]; one help page quotes a statistic that most mobile visitors leave a page taking more than 3 seconds to load [M].
- **Device matters.** The user's device is taken into account when ad quality is calculated [M]. Some quality factors (device, user location, time of day, assets) may not be captured by Quality Score [M].

#### Where Quality Score appears and what it covers
- It exists only at the keyword level, not for ad groups, campaigns or accounts [M]. It is found, with its components, in the keywords' Status column [M].
- It is reported only for keywords with text-ad impressions [M]. A broad match keyword can show a Quality Score with no impressions if a matching exact match keyword had impressions in the last 90 days [M].
- Quality Score uses historical impressions for exact searches, so changing a keyword's match type does not change it [M].
- The Quality Score column is disabled in new accounts. To show it, use the columns icon on the Search keywords page and choose Modify columns [M]. Historical columns ("hist.") show past values for the reporting period you are viewing [M].

#### What does and does not change ad quality
| Does not change it | Can change it |
|---|---|
| The bid (bidding does not change the assessment of quality, though it can affect Ad Rank) [M] | Changing ad text or landing page [M] |
| How often ads show [M] | Moving a keyword into an ad group with new ad text [M] |
| Reported conversions [M] | |
| Moving an ad group with the same ads and keywords to another campaign or account [M] | |
| Targeting the Display Network or search partners [M] | |

You do not need to bid for higher positions to increase Quality Score [M]. Searching Google.com for your own ad records impressions without clicks, which can lower your click-through rate [M].

#### What it does to cost
A higher Quality Score for a keyword lowers the cost you pay for a given ad position [M]. Higher-quality ads can often lead to a lower cost per click [M]. Rising costs with flat clicks can be caused by a falling Quality Score, which you can check with Diagnose keywords [M]. Bid estimates in the account are guidelines based on the keyword's Quality Score and recent competition [M].

Because of the three-way link (quality sets thresholds, thresholds set what you need to pay), the mechanism is: better quality, so lower thresholds, so a lower Ad Rank is enough to show and to hold position, so a lower price [I].

#### How to use it, and mistakes
1. Read the three component ratings first; the help pages say the component columns matter more than the 1–10 number and should be read alongside business-critical metrics [M].
2. Fix the weakest component using the advice in the table above.
3. Judge by current performance: current performance matters most, more than historical ratings [M].

Mistakes the help pages warn against:
- Chasing the 1–10 number as the goal of optimization [M]. It should not be optimized, or averaged with other data as if it were a key performance indicator [M]. Business fundamentals matter more [M].
- Expecting a low Quality Score to be the only cause of non-delivery. One page says a low Quality Score can stop ads from showing [M]; given that Quality Score is not an auction input, read this as a shorthand for the underlying low ad quality [I].

Sources: F72, F73, F94, F145, F146, F149, F150–F154, F158, F160–F163, F165, F167, F169, F173, F177–F193, F195, F206, F210–F214, F257, F275, F279, F185, F186, F187, F188, F190, F130, F131, F132, F133, F155, F156, F89, F202, F29, F40, F134

### 2.3 What you are charged

#### Max CPC and actual CPC
**CPC** means cost per click. With CPC bidding you are charged only when someone clicks your ad [M]. Two numbers matter:
- The [**max CPC**](14-glossary.md#max-cpc) (maximum cost-per-click bid): the most you will pay for one click. You may pay less [M]. With manual bidding you set one max CPC per ad group and can set different bids per keyword [M]; the ad group bid applies to both the Search and Display Networks by default, with an optional separate cap per network [M].
- The [**actual CPC**](14-glossary.md#actual-cpc): what you really pay for a click. It is often less than the max CPC, because you pay only the minimum needed to hold your Ad Rank [M].

Why the system works this way: the auction (2.1) charges each winner the least needed to clear the thresholds and beat the advertiser just below, so the bid works as a ceiling, not a price [M] [I]. Google adds that the price is influenced not only by the competitor immediately below you but also by the competitors below them, and that the same dynamic applies down the page [M]; its simplified examples do not show how. Three consequences follow:
- If no competitor below you clears the thresholds, you pay the reserve price, the threshold rounded up to the minimum billable unit in your country [M]. The same page says that when your ad is the only eligible ad you pay the reserve price [M].
- Actual CPC is rounded up to the nearest billable unit, which is $0.01 in the U.S. [M]
- Higher-quality ads can often pay less per click (2.2) [M].

**Worked example of rounding and averaging** [I]. If the auction's computed requirement for a click were $1.231 (an invented number), the charge would round up to $1.24 [M] [I]. Average CPC is total cost divided by clicks: two clicks costing $0.20 and $0.40 give an average CPC of $0.30 [M]. Suppose a keyword has a $2.00 max CPC. Each click then costs $2.00 or less, never more [M].

**When the ceiling can be exceeded.** Without automated bidding, a click is never charged above your max CPC, regardless of ad quality, unless you use automated bidding tools [M]. Actual bids can exceed the max CPC when using Enhanced CPC (an automated adjustment), manual bidding for Search Partners, or bid adjustments [M]. Enhanced CPC ended for Search and Display campaigns in the week of 31 March 2025 [M]; the hotel campaigns help page still describes it for hotel campaigns on Manual CPC or CPC%, and says Hotel campaigns migrate to Search campaigns for Travel from Q4 2026 [M]. Actual CPC on the Display Network can differ from the general auction description [M].

**Where a lower bid leads.** The help pages give one example: an 18% bid decrease cut average CPC by 50% but clicks by only 10% [M]. This shows the relationship between bid, price and volume is not proportional, but the page's own numbers are one example, not a rule [I].

#### Other bid types and what they charge
| Bid type | What is charged | Notes |
|---|---|---|
| Manual CPC | Per click, up to your max CPC | You choose the max CPC per ad group, keyword or placement [M] |
| Target CPC (Demand Gen campaigns, goal Clicks) | Google Ads sets bids to keep average CPC equal to the target; some clicks cost more, some less [M] | A $10 target makes Google set bids to get as many clicks as possible at $10 on average [M]. It can be set per ad group, which overrides the campaign value [M]. The setting appears only when the campaign goal is Clicks [M] |
| Maximize Clicks | You set an average daily budget; Google adjusts bids to get the most clicks within it [M] | Suggested starting point for new or low-data campaigns [M] |
| Cost per view (CPV) for video | Charged per TrueView view: 30 seconds or the whole ad if shorter, or an interaction, for in-stream; 10 seconds or the call to action click for Shorts; thumbnail click or 10-second autoplay for in-feed [M] | The target CPV (tCPV) is optimized to charge the lowest amount available; the actual CPV is what you pay [M]. A CPV bid set too low prevents the campaign from effectively joining the auction [M] |
| Pay for conversions (Display) | Only for conversions delivered [M] | Daily spend can exceed twice the average daily budget for campaigns paid per conversion [M] |
| Smart campaigns | Only ad clicks and calls to your business [M] | Costs can vary daily but will not exceed the maximum monthly budget [M] |

For ad inventory sold through Google Ad Manager, if Google Ads wins the auction, you pay no more than needed to rank above the next advertiser, on a CPC basis [M].

#### What is not charged
Google Ads does not charge for more than 2 clicks per ad impression [M]. Invalid clicks from robots or automated tools are filtered out and not charged [M]. If you suspect they are not filtered, you can exclude specific IP addresses, or report concerns through the Click Quality Form [M].

#### The monthly charging limit
Spend per day can vary, so the system also needs a ceiling on a whole month. The [**monthly charging limit**](14-glossary.md#monthly-charging-limit) for a campaign equals the average daily budget multiplied by 30.4, the average number of days in a month [M]. Daily spend can vary, but you will not pay more than this limit [M]. If an ad schedule turns off whole days of the week, the most a month can cost is daily budget × 2 × scheduled days when 15 or fewer days are scheduled, and daily budget × 30.4 when 16 or more are. Since 1 June 2026 pacing aims at the full 30.4 times the daily budget however many days the campaign runs, so with 15 days or fewer it is the daily limit that holds spend down: in Google's example a $100 budget on 10 scheduled days paces toward $3,040 but can spend at most $2,000 [M]. Google says campaigns scheduled for 15 days or fewer and limited by budget typically spend the maximum daily amount, though reaching it depends on inventory, competition and bid targets [M].

**Worked example.** A $10 average daily budget all month gives a maximum monthly charge of $304 [M]. A $25 budget gives $25 × 30.4 = $760 [I].

If delivery on busy days pushes served spend above the limit (this is [**overdelivery**](14-glossary.md#overdelivery), covered in 2.4), Google applies a credit so that you are not charged the excess [M]. The Billed cost report can compare served cost with billed cost [M]. Campaigns paused mid-month or not running for a full month can show differences between budgets and total charges [M].

#### When money actually leaves your account
Charging has two parts: when cost accrues (each click) and when your payment method is billed.
- With postpay, your payment method is charged when accrued costs reach your payment threshold and also on the first day of each month [M]. An account can be charged several times in a month if it keeps reaching its threshold [M], and a charge can slightly exceed the threshold when costs build up very quickly [M].
- Some US advertisers may have their payment threshold raised automatically, so they are charged less often [M]. Only some advertisers can raise the threshold, and the feature may not exist in every account [M].
- A pending authorization from billing to the card bank can appear as an amount identical to a charge already processed [M]. Differences of a day or two between bank and Google Ads usually resolve within a few days [M].
- Unpaid costs show in the Balance card on the Billing Summary page [M]. The Billing activity page shows the last 3 months, is not real-time [M].
- Once ads have stopped, no further costs accrue, but because billing is monthly, final charges can take several weeks to arrive [M].
- Google cannot refund or cancel a prepayment; extra payment becomes a credit for future spend [M].

#### Common mistakes
- Treating max CPC as the price: it is the ceiling [M].
- Expecting a 1:1 link between bid changes and spend (see the 18% example above) [M].
- Comparing the first hours of "today" in reports: clicks and impressions upload at different rates, so the Today range can mislead [M].
- Setting Target CPA or ROAS with no regard to history: adjusting targets to within 15% of actual historical performance is advised when they are too tight [M]. For Target CPA campaigns, cost per conversion is a better performance indicator than cost per click and impressions [M].

Sources: F9, F59, F65, F77, F79, F89, F198, F200, F230, F231–F233, F236–F244, F250, F252, F255–F257, F262–F266, F267–F269, F274, F276–F277, F281, F282–F286, F290–F293, F298, F300, F304, F305, F368–F371, F287–F289, F332, F35–F37, F36, F245, F246, F6, F7, F228, F128, F60–F64, F272, F249, F377, F342, F369, F266, F823, F824, F826, F827, F828, F830, F831, F834, F846, F847

### 2.4 Daily budget and overdelivery

#### What the budget is
A [**daily budget**](14-glossary.md#daily-budget) is the average amount per day you are willing to spend on a campaign. You can change it at any time [M]. A recommended budget shown in the account is based on campaign performance, typically from the past 15 days [M]. A shared budget sets one amount across multiple campaigns for the same client [M] and does not work with campaigns in a campaign group or in an experiment [M].

#### Overdelivery
Demand varies from day to day, so the system does not try to spend exactly the budget each day. On any single day, actual spend can go up to 2 times the average daily budget; this is called [**overdelivery**](14-glossary.md#overdelivery) [M]. The guarantee is on the month: total spend will not exceed 30.4 times the average daily budget [M]. When served costs exceed the limits, the advertiser never pays more than the limits [M]. Per the billing page, costs above the monthly limit are overdelivery, and for most campaigns that limit is 30.4 times the average daily budget [M].

Two terms in reports:
- **Served cost**: what ads accrued.
- **Billed cost**: what you actually pay, after adjustments such as overdelivery and invalid activity [M].
- Overdelivery = served cost minus billed cost [M]. To check, compare the two in the Report editor [M].

**Worked example** [I]. Budget $10/day, so the daily ceiling is $20 and the monthly limit is $304 [M]. Suppose a 30-day month in which the campaign spends $20 on 4 high-demand days and $9 on 26 quiet days: 4 × 20 + 26 × 9 = 80 + 234 = $314 served [I]. That is $10 above the $304 limit, so served cost is $314, overdelivery is $10 and billed cost is $304 (before any other adjustment) [M] [I]. A $20 day breaks no rule, because the daily budget is an average [M].

Exceptions and variations:
- Campaigns paid per conversion can exceed twice the average daily budget on a day [M].
- Maximize conversions campaigns: total daily cost could be up to 2 times the average daily budget; overdelivery never charges more than the monthly limit; budget may be spent quickly at the start and should stabilize after ramp-up [M]. Significant budget changes may adjust the learning period and delay full budget use [M].
- Performance Max: on likely high-traffic days a campaign may spend up to 2 times its average daily budget [M]. Experiment campaigns can spend up to twice the daily budget on a given day but not exceed 30.4 times the daily budget in the month [M].
- A campaign with a total budget (a fixed amount over a set duration) is spent evenly over the campaign's duration, adjusted for higher and lower traffic days [M].
- Smart campaigns are more likely to fluctuate when their budget is limited [M].

If you change the daily budget during the month, the rest of the month cannot cost more than the new daily budget times the calendar days left, so the new limit is what you have already spent plus that amount [M]. Google's example: $103 already spent, then $10 a day for the 7 remaining days, gives a monthly limit of $173 [M].

#### Choosing a first budget
There is no universal published budget for Search. The facts the help pages give:
1. **Performance Max:** set an average daily budget of at least 3 times your CPA (cost per acquisition, the cost per conversion) or cost per conversion for the selected conversion actions [M]. Example [I]: a $40 CPA gives at least $120/day, and a monthly limit of 120 × 30.4 = $3,648 [I].
2. **Budget versus bids:** a daily budget very low compared with CPC bids can stop ads from entering auctions; a campaign limited by budget may not run or spend effectively [M]. A recently changed budget that is fully spent can stop an ad from running [M]. Limited budgets make performance more likely to fluctuate [M].
3. **New campaigns:** use Maximize Conversions or Maximize Clicks without a target until the campaign has 15–30 conversions [M]. Maximize Clicks may be a better start than Maximize Conversions or Target CPA/ROAS for campaigns with little data [M].
4. **Reality check from vendor data** (see Evidence): average search CPC of $2–4 implies that a $20/day budget buys roughly 5 to 10 clicks a day (20 ÷ 4 and 20 ÷ 2) [I].
5. **Moving money:** when moving budget between Performance Max campaigns yourself, 20% weekly increments are recommended [M]. Raising spend to boost volume may mean a higher CPA or lower ROAS [M].

**Since 17 August 2026**, a campaign that is limited by budget and uses a target-based bid strategy (such as Target CPA or Target ROAS) stays closer to its target, including after you change the budget; the rollout finished on 27 August 2026 [M]. Google did not change your budgets or targets for you [M]. [Module 04](04-bidding-budget.md) covers what to review.

Common mistakes:
- Reading a $20 day on a $10 budget as an error [M].
- Judging performance of a budget-limited campaign by single-day swings [M].
- Making large budget changes and expecting nothing to change: the help page says a budget change takes effect in the next auction and does not trigger Learning status (see 2.5), but significant budget changes may adjust the learning period for Maximize conversions [M].

Sources: F168, F312, F314, F315, F316, F317–F319, F322, F327–F331, F334, F337–F347, F350–F355, F362, F363, F366–F369, F372, F377–F379, F391, F397, F200, F230, F340, F428, F339, F409, F407, F320, F819, F820, F821, F822, F825

### 2.5 Smart Bidding learning

#### Auction-time bidding
**Smart Bidding** is the family of automated bid strategies that use machine learning (Maximize conversions is one example) [M] [I]. Their key property is [**auction-time bidding**](14-glossary.md#auction-time-bidding): the bid is set separately for each auction, based on the user's search context, instead of being one fixed number you typed in [M]. For example, Maximize conversions uses machine learning to optimize bids for each auction to get the most conversions for your budget [M]. Smart Bidding uses conversion data at query level across the account to bid more accurately on low-volume keywords, and keeps updating its algorithms as performance changes [M]. It optimizes only toward the primary conversion goal, so secondary metrics may fluctuate [M]. A bid strategy can be set at portfolio level for several campaigns or as a standard strategy at campaign level [M].

A **conversion** is an action you count as a result, such as a purchase or a lead [I]. The **conversion cycle** is the time from click to conversion, and when conversions are imported it also includes the time until they are reported [M]. If most clicks convert within 2 days, the system adjusts conversion performance in about 2 days [M]. The bid strategy report shows how long customers take to convert [M].

#### What the Learning status means
The [**learning period**](14-glossary.md#learning-period) is the time after a significant change when the bidding models are adjusting to new data. In the account this appears as a bid strategy status called Learning.
- It shows that the campaign configuration recently changed, and never lasts more than 7 days [M].
- During it, ads keep running and entering auctions normally [M].
- Bid strategy statuses, including Learning, are not shown for Hotel campaigns [M].

#### What triggers it, and what does not
| Triggers Learning status | Does not trigger it |
|---|---|
| A bid strategy newly created or reactivated; creating or applying a new portfolio strategy can show it for up to 7 days [M] | Changes to budgets, targets, creatives or targeting: these never remove historical data or trigger Learning [M] |
| Campaigns, ad groups or keywords added to or removed from a bid strategy [M] | Budget, ROI target or targeting updates: they take effect in the next auction [M] |
| The conversion goals being optimized change significantly [M] | Example: changing Target ROAS from 500% to 400% takes effect immediately, without Learning [M] |
| Major structural changes to a campaign or bid strategy [M] | Adjusting daily budgets [M] |

With past conversion data in the account, Smart Bidding does not start from scratch when a strategy is switched [M], and a new experiment builds initial bidding models from similar past campaigns [M]. All Maximize conversions bid strategies have a learning period while models adjust to accumulating data [M].

On budgets, two Google pages differ, and both are kept here. The Smart Bidding learning page (answer 13020501, read 2026-12-05, no date shown on the page) says budget updates take effect in the next auction and never trigger the Learning status [M] ([source](https://support.google.com/google-ads/answer/13020501?hl=en)). The geo experiments setup page (answer 18073432, read 2026-12-18, no date shown) says any budget change over 20% needs a new learning period, but it states this for the campaigns of a geo experiment, not for every campaign [M] ([source](https://support.google.com/google-ads/answer/18073432?hl=en)). A page on App campaigns' Maximize conversions strategies (answer 16550675, read 2026-12-05, no date shown) says significant budget changes may adjust the learning period and delay full budget use [M] ([source](https://support.google.com/google-ads/answer/16550675?hl=en)). The pages measure different things (the status label, experiment campaigns, how fast the budget is used), and none of them says which applies to an ordinary campaign. If unsure: change the budget in small steps and wait before the next step [I]. The same disagreement is set out in 04, sections 2.6 and 2.7, for bid adjustments and experiments.

Since 17 August 2026, Google's bidding systems have treated campaigns limited by budget differently [M] ([source](https://support.google.com/google-ads/answer/12266223?hl=en)). Those that use a target-based bid strategy now stay closer to the target, Google changes no budget or target for you, and the rollout finished on 27 August 2026 [M] ([source](https://support.google.com/google-ads/answer/17125145?hl=en)). Smart Bidding Exploration is generally not affected [M] ([source](https://support.google.com/google-ads/answer/17125145?hl=en)).

#### How long things take (different clocks)
The pages use several durations for different things. They are not contradictory; they measure different processes [I].

| Process | Duration | Source of the figure |
|---|---|---|
| Learning status label | Up to 7 days, never more [M] | Bid strategy help |
| Initial learning period | Depends on conversions in the ad group or period: up to 4 weeks with fewer than 30, up to 3 weeks at 50, up to 2 weeks at 100 and at 500 [M] | Smart Bidding help, conversion volume table |
| Performance converging to a new goal | Typically 1 to 2 conversion cycles [M] | Bid strategy help |
| Evaluating after convergence | 2 conversion cycles or a 2-week window, whichever is longer, allowing for conversion delay [M] | Bid strategy help |
| Experiment arms completing the learning phase | Typically 7–14 days; avoid reactive changes in the first 2 weeks because altering variables can restart learning [M] | Experiment help |
| Running an experiment | At least 4–6 weeks, longer if conversion delay is long [M] | Experiment help |

**Worked example** [I]. A lead-generation campaign where most leads arrive 10 days after the click: one conversion cycle is about 10 days. After a change, convergence takes 1 to 2 cycles, about 10 to 20 days; the evaluation window is then the longer of 2 cycles (about 20 days) or 14 days, so about 20 days. A week-long look at results would be too short [I].

Another help page describes a beta test of a feature it calls iCVR as 5 weeks, with 2 weeks of learning time without target shifts, 2 weeks for evaluating and adjusting, and the last week for capturing conversions [M]. The pages found do not explain what iCVR is.

#### What not to touch meanwhile
- Avoid multiple target changes within one conversion cycle unless there is a clear business need [M].
- Do not judge secondary metrics: only the primary goal is optimized [M].
- Sudden changes in conversions or conversion value, edits to bid strategy, budget or ad scheduling, and changes to ad review status can all cause fluctuations in conversion-based bidding performance [M].
- Avoid overlapping tests, which makes the impact of any change hard to pinpoint [M]. Google recommends against running several experiments at once because they can interfere with each other [M].

#### Common mistakes
- Reading "Learning" as "paused": ads run normally [M].
- Expecting a budget or target change to reset learning: the pages say they do not (the differing practitioner view is in Hypotheses) [M].
- Judging results in the first days: performance can take up to 1 to 2 conversion cycles to stabilize [M].

Sources: F835, F836, F837–F840, F5, F12, F13, F227, F388, F389, F391, F398–F416, F419–F425, F427, F428, F439, F157, F30, F235, F426, F463, F129, F414, F393–F395, F413, F420, F822, F825, F857

### 2.6 Impression share and auction insights

#### Impression share
[**Impression share**](14-glossary.md#impression-share) is a report metric about how much of the available opportunity your ads captured. Google's Impression share page defines it as impressions divided by total eligible impressions, where eligible impressions are estimated [M]. The estimate counts auctions where the ad showed and auctions where it was competitive enough to show, for example where it could show at twice its current bid, but not auctions that would need a bid increase of about 1,000% [M]. That page does not define Lost IS (budget) or Lost IS (rank); the plain reading is that they are the shares you missed because the budget ran out or because Ad Rank was too low [I]. Treat that second reading as an interpretation, not an official definition.

What the help pages do state:
- Impression share metrics are reported separately per campaign type and not combined across the account [M]. They update within 1 to 2 days [M].
- Lost impression share (budget) is available only at the campaign level [M]. Lost IS (rank) does not appear on the Ad groups tab if the budget ran out at any point in the date range [M].
- Search exact match impression share is not available for Shopping campaigns [M].
- Search and Display impression share data is available from October 2012; Shopping from September 2013; Search lost IS (budget) for Shopping from November 2014 [M].
- Add the columns through the Competitive metrics dropdown in the columns menu (Search and Display) [M]. Shopping data can be viewed on the Campaigns, Ad Groups or Product Groups pages [M]. For ad groups and keywords, enable the Impression share column [M].
- To bid for page location, use the Target Impression Share bid strategy with the option to target the top or absolute top of the page [M]. For Search, it replaces vCPM (cost per thousand viewable impressions), which works only for Display Network campaigns [M].

**Worked example, with invented numbers and one assumption** [I]. If the metric parts add up to the whole, a campaign with 60% impression share, 15% lost to budget and 25% lost to rank would have captured 60 of every 100 eligible impressions, would gain up to 15 more by raising the budget, and up to 25 more by improving Ad Rank (via bid or quality). The pages found do not state that the three parts sum to 100%, so use this only to understand the logic.

What decision it drives: a high lost-to-budget share points to budget or bid-to-budget mismatch (2.4); a high lost-to-rank share points to Ad Rank (2.1, 2.2) [I].

#### Auction insights
**Auction insights** is a report that shows how competitors appearing in the same auctions compare with you on the statistics listed below [I].
- **Availability:** Search, Shopping and Performance Max campaigns [M]. Search: keyword, ad group and campaign level [M]. Performance Max: campaign level only [M]. Only campaigns, keywords and ad groups with enough activity have a report [M], and the report shows no data when your impression share is below 10% [M]. Auction insights and Performance Planner are not currently compatible with Search campaigns for travel [M].
- **Statistics for Search:** impression share, overlap rate, outranking share, position above rate, top of page rate and absolute top of page rate [M]. **Shopping:** impression share, overlap rate and outranking share [M]. Shopping data is available from October 2014 [M]. Shopping auction insight metrics come only from the Search Network [M].
- **Performance Max:** split into Search and Shopping ads, described as available at account and campaign level in one place and at campaign level only in another; the platform's pages disagree [M].
- **Exclusions:** search partner traffic is not included, because search partners do not separate top from other placements [M].
- **Reading competitors:** a competitor's impression share in your report can differ from the figure they see: 100% in your report may be 50% in their own eligible auctions [M]. The domain google.com can appear when you use Google-hosted domains or Google Business Profile [M].
- Open the report from the Campaigns, Ad groups or Search keywords pages in the Campaigns menu; use the filter icon above the statistics table to see availability [M].

The page found does not define overlap rate, outranking share or position above rate in words, so this part gives only their names (see Unknown).

Sources: F466–F468, F470–F485, F488–F499, F68, F69, F832, F833

### 2.7 Simulators

#### What a simulator is
A [**simulator**](14-glossary.md#simulator) is a what-if calculator inside Google Ads. You pick a possible change, such as a higher bid, and the tool shows an estimate of how clicks, cost and (when data allows) conversions might have changed. Google recommends using the bid simulator tools to explore performance changes before you adjust bids or targets. [M] The reason is practical: a bid change moves the money you spend, and an estimate costs nothing while a wrong live change does. [I]

#### How Google builds the estimate
The bid simulators estimate results from the last 7 days of data. [M] They analyze ad auction data, including Quality Score, keyword traffic and competition. [M] In plain words: the tool looks at the auctions your ads took part in during the past week and asks, for each one, what would have happened at a different bid. Because the input is recent history, the output is a replay of last week under new settings, not a forecast of next week. [I] If competitors change their bids, or your Quality Score moves, the result will differ from the estimate. [I]

#### Bid simulators and Smart Bidding simulators
Google Ads has two kinds: Manual CPC bid simulators, and Smart Bidding simulators. [M] The Smart Bidding ones forecast cost, conversions, conversion value, impressions and clicks if different CPA or ROAS targets, or different budgets, had been set. [M] Google tells you to use the Target CPA and Target ROAS simulators to help set targets. [M] Active bid adjustments on the campaign or ad groups are taken into account in a bid simulation. [M] The [bid strategy maths page](maths/bid-strategies.md) shows, on a toy week, why to read the added columns and not the averages.

#### Where you find each simulator
| Where | What you see |
|---|---|
| Campaigns view | The bid simulator icon is in the Budget column. [M] The Campaign Bid Simulator shows how campaign bid changes might affect performance. [M] |
| Ad groups view | The bid simulator icon is in the Default max. CPC column. [M] |
| Keywords statistics table | Bid simulator columns can be added to see estimates for several keywords at once. [M] |
| Shopping product groups (subdivided) | A Bid scaling (%) option in the Bid Simulator window shows the effect of percentage bid changes. [M] A new bid chosen there can be applied to the product group by selecting Save. [M] |
| Hotel campaigns | The Hotel Campaigns Bid Simulator shows how max. CPC, max. CPC% or Commission % changes might have affected recent hotel group performance. [M] |

The Campaign Bid Simulator lets you test raising or lowering all bids by a set percentage, such as 10%. [M] It also tells you whether a campaign-level bid change needs a higher budget and what that budget should be. [M]

#### Worked example (invented numbers, for illustration)
A campaign has a max CPC (the highest price you allow per click) of $1.50 on a keyword. The simulator shows, for the last 7 days: 200 clicks at a cost of $300. The average cost per click is $300 / 200 = $1.50. [I] You test a 10% rise: $1.50 x 1.10 = $1.65. [I] The simulator shows 230 clicks and $360. The new average is $360 / 230 = about $1.57, but the extra clicks are the real question: 30 more clicks for $60 more, or $60 / 30 = $2.00 per added click. [I] Decision: if one conversion is worth more than the $2.00 you pay for each added click divided by your conversion rate, the rise pays; if not, it does not. [I] Always look at the cost of the added clicks, not only the average.

#### Where the simulators do not work
| Situation | Rule |
|---|---|
| Travel campaigns | Bid simulators are not supported. [M] |
| Shopping product groups using the Item ID attribute | The Bid Simulator is not available. [M] |
| Campaigns using shared budgets | The campaign bid simulator is not available. [M] |
| Campaigns with a running experiment, or one that ended in the last 8 days | Simulators do not work. [M] |
| Campaign reached or nearly reached its average daily budget at least once in the last 7 days | The simulators may not be able to provide estimates. [M] |
| Campaign has Limited by budget status | A pop-up on the Campaigns page shows budget ideas instead of the Campaign Bid Simulator. [M] |
| Search Network campaign with Display Select | The simulator covers only the search portion of the traffic. [M] |
| App, Demand Gen and Performance Max | Each has its own Bid Simulator, usable only for that campaign type. [M] |
| Networks | Bid simulators work on the Search and Display Networks and on Search Network campaigns with Display Expansion. [M] |

#### How conversions are counted, and why data volume matters
Search, Performance Max and App campaign simulators count conversions already recorded plus conversions expected to arrive later. [M] Simulators for all other campaign types count only conversions recorded during the simulation period. [M] A conversion can occur up to 90 days after an interaction, depending on the chosen conversion window. [M] So for the second group the estimate leans low where conversions arrive late. [I]

Conversion columns appear only if the account received a minimum number of conversions in the last week. [M] With few conversions the simulators may not have enough data to estimate conversions at all. [M] Do not make major changes to conversion tracking code for at least 2 weeks before using the simulators for conversion estimates. [M]

#### Common mistakes
- Treating the estimate as a promise. It is built from the past 7 days. [M][I]
- Running it during an experiment or right after one (8 days). [M]
- Making large changes at once. Google advises changing bids in small increments and checking clicks and conversions before editing again. [M]
- Forgetting that settings changes can change performance in ways the simulator does not model. Google notes that editing bid strategy, bids, budget or keywords can change performance. [M] Google may also run experiments that change how your ads look or how a campaign performs, and help text may not apply during them. [M]

Sources: F511, F518, F527–F551, F561, F564, F697, F770, F841, F842, F843, F844, F845

### 2.8 Why an ad does not show

This section collects the documented reasons an ad may not appear. Work through them from the cheapest check (status settings) to the hardest (competition and quality). The order is mine. [I]

#### Step 1: Is the account, campaign, ad group and ad allowed to run?
Ads do not run until the account is active with valid billing information. [M] When ads are not running, check the ad, ad group and campaign statuses for Paused or Removed. [M] A paused keyword shows no ads and accrues no new costs until restarted, and a removed keyword does not show ads. [M] Keywords also stop showing when their campaign is paused or their ad group is paused. [M] They are inactive once the campaign is past its scheduled end date, and reaching the end date stops all the campaign's ads. [M] After pausing, removing or canceling, it can take several hours for ads to stop serving completely, so a short delay in the other direction is expected too. [M][I]

#### Step 2: Is the schedule open?
Ads are eligible to show only during the times set in the ad schedule, and do not show at dates and times that are not listed. [M] Ad schedules use the account's time zone, so adjust them for customers in a different time zone. [M] A schedule that spans midnight is entered as two blocks. For example, Monday 11 PM to Tuesday 7 AM is Monday 23:00 to 0:00 plus Tuesday 0:00 to 7:00. [M]

#### Step 3: What is the keyword status?
A [**keyword status**](14-glossary.md#keyword-status) is a label in the Status column of the Keywords view that says whether a keyword can currently be matched to searches. [M]

| Status or cause | What it means | What to do |
|---|---|---|
| Low search volume | The keyword is inactive until its search traffic increases. [M] Only keywords with status enabled, not low search volume, are retrieved for a search. [M] | The status is not related to Quality Score, bid or creatives, so editing those does not change it. [M] The system regularly rechecks it; you may do nothing, since Google checks again automatically in a week. [M] |
| Paused automatically for low activity | A keyword with zero impressions in the past 13 months is paused automatically. [M] | Restart it if you still want it. [I] |
| Paused or removed | No ads; paused accrues no new cost. [M] | Restart a paused keyword. [I] |
| Temporarily suspended (Display) | A keyword can be suspended when it matches very few Display Network pages. [M] | Broaden the targeting. [I] |

Check keywords for Low search volume when ads are not running. [M] Newly created keywords start from the performance of related ads and landing pages, and are later judged on their own data. [M]

#### Step 4: Is the budget limiting you?
A limited budget can stop an ad from showing as often as you want, or at all. [M] Google advises checking your account daily to see how campaigns have performed so far. [M]

#### Step 5: Is the bid high enough? First page bid estimates
A [**first page bid estimate**](14-glossary.md#first-page-bid-estimate) is a figure in the Keywords tab for the bid likely needed for your ad to reach the first page of Google search results. Google Ads shows three bid estimate types there. [M] To reach the first page, set the bid at or above the estimate. [M] Limits on what the estimate means:
- It is not a guarantee. Meeting or exceeding it does not guarantee placement. [M]
- It applies only to search queries that exactly match the keyword. [M]
- It reflects the device the campaign targets; for a mobile-only campaign it reflects mobile. [M]
- First position bid estimates are not available for campaigns using automated bidding or ad scheduling. [M]

To see the columns, open the Audiences, keywords, and content drop-down in the section menu, click Search keywords, add the estimate attribute columns, and click Apply. [M]

Higher quality ads have a lower minimum bid to show. [M] This is why a low Quality Score can mean a keyword needs a higher bid just to enter the auction. [I]

#### Step 6: Is quality or relevance low?
On the Search Network, an ad click-through rate (CTR, clicks divided by impressions) under 1% generally indicates the ad is not targeted to a relevant audience, and a keyword CTR under 1% generally indicates the keyword can be improved. [M] If CTR is below 1% on the Search Network for certain keywords, Google advises removing those keywords and adding more specific ones. [M] Consider CTR separately for each network rather than comparing Display and Search directly. [M] Worked example: 40 clicks on 5,000 impressions is 40 / 5,000 = 0.8%, below the 1% guide. [I]

Google compares your component statuses with other advertisers whose ads showed for the exact same search in the last 90 days. [M] Google recommends 3 to 5 ads per ad group so optimized ad serving has enough options. [M] It also advises keeping keywords, ad copy and landing pages themed to what users search for. [M]

#### Step 7: Was the ad disapproved, or is it still in review?
After ads are created, allow 24 to 48 hours for review. [M] If ads are disapproved for destination or accessibility problems caused by crawlability, check whether robots.txt blocks the AdsBot crawlers. [M] Landing pages should return a 200 OK status and not show 403, 404 or other errors. [M] A disapproval may clear after you request a review, and if the review succeeds the issue disappears. [M]

#### Step 8: Is targeting or competition causing the gap?
An ad typically shows only to the audience you targeted: people searching your keywords in the selected language and location. [M] Google matches ads to a search by how closely the search matches your keywords and campaign settings. [M] Google determines a customer's location from signals including IP address, settings, devices and behavior. [M] Where several campaigns or ad groups carry similar keywords they can enter overlapping auctions and fluctuate. [M] Very narrow audience, location or keyword targeting makes performance fluctuations more likely. [M] The August 2026 bidding update may cause temporary performance and traffic fluctuations for Target CPA or Target ROAS campaigns (as of December 2026; dated 17 August 2026). [M] An ad shows only once in a given ad location, though it can show in more than one ad location. [M] A Search keyword that exactly matches, or spell-corrects to, a query is preferred over Performance Max. [M] A campaign using Do not optimize: Rotate ads indefinitely can serve unevenly. [M]

#### Check safely: the Ad Preview and Diagnosis tool
The [**Ad Preview and Diagnosis tool**](14-glossary.md#ad-preview-and-diagnosis) shows whether and how your ad would appear for a search, without you searching on Google yourself. Open it from the Tools icon, then the Troubleshooting drop-down, then Ad preview and diagnosis. [M] Google recommends it over searching for your own ad on Google.com. [M] Reason: it simulates a search and may not reflect real-time conditions such as search history, location, device or auction dynamics, so a miss in the preview is a clue, not proof. [M][I]

If previews will not load, an ad blocker can cause a red error banner in Google Ads and block previews. [M] Test by checking Google Ads in at least 2 browsers and in a private window. [M] The Chrome steps do not apply to other browsers' blockers; follow the developer's guidance for a third-party blocker. [M] If Chrome removes ads from your own site, check the Ad Experience Report. [M]

#### Top and bottom positions, and what changed in reporting
Google shows the most relevant Search ad for each placement, so the top and bottom ads may differ. [M] Google recommends segmenting metrics by top versus other ad locations to see the impact. [M] The search terms report keeps showing query-level clicks for both top and bottom locations. [M] Returning to the search results with the back button does not record new impressions. [M]

#### Routine checks Google suggests
Sign in at least once a week and budget 30 minutes to an hour a week to check ads and keywords and adjust. [M]

Sources: F563, F568, F575, F582, F583, F586, F594–F600, F603, F605, F609–F616, F619, F620, F627–F630, F634–F641, F643–F645, F647–F649, F651–F655, F659, F666–F668, F681, F685, F687, F688, F692–F695, F700, F701, F704, F707, F716, F737, F749, F758, F769, F795, F816, F817

### 2.9 Ad formats by position

#### Where Search ads appear
Google ads typically appear along the edge of the search results page, at the top, side or bottom. [M] Top ads are generally above the top organic results, but can show below them on certain queries. [M] The Ad Rank worked example in Google's help pages assumes five advertisers competing for four ad positions above the search results. [M] An ad shows only once per ad location but can show in more than one ad location, so one query can show the same ad at the top and again at the bottom. [M] Smart campaign ads can appear on Google Search, Maps, YouTube and Google partner websites. [M]

#### How extras (ad assets) are earned
An [**ad asset**](14-glossary.md#ad-asset) is an extra piece of information (a link, a callout, an image, a phone number) that Google can attach to an ad. Ad Rank decides whether an ad is eligible to show with assets such as sitelinks. [M] Some assets (seller ratings, dynamic sitelinks, dynamic callouts, dynamic structured snippets) show automatically if the account qualifies. [M] Google does not guarantee that any asset appears; for hotel callouts the pages say so explicitly. [M] The mechanism: assets raise the space and relevance of the ad, and the same auction that ranks the ad also decides whether the extras are shown. [I]

| Asset | Documented rules |
|---|---|
| Business name and logo | If Google Ads cannot find the auto-detected logo and name, or you prefer not to use them, set them at campaign or account level. [M] Logos often display as circles, so keep key content centered. [M] Google's internal data says advertisers showing a logo and name with Search ads see on average 8% more conversions at a similar cost per conversion. [M] |
| Image assets | Include at least 4 unique, relevant images. [M] Provide square and landscape versions with key content in the center. [M] Avoid white backgrounds where possible. [M] |
| Sitelinks | Keep at least 4 active; up to 20 per ad group, campaign or account. [M] Link text allows 25 characters and should differ from the headlines and descriptions. [M] Versions can be tested in a campaign experiment. [M] |
| Callouts | Short snippets of 25 characters or fewer. [M] |
| Structured snippets | Use many relevant headers and at least 4 snippets per header; for mobile keep values to about 12 characters or fewer. [M] |
| Seller ratings | Ratings with a total below 3.5 stars are not shown on Search ads. [M] |
| Call assets | Use Google forwarding numbers to see call details and track calls as conversions. [M] Call reporting can be turned off in account settings to show your direct number instead. [M] |
| Promotion | Some occasion labels make the promotion show only on certain dates. [M] |
| Location | Business Profile updates can take up to one day to appear in Google Ads; chain store locations update automatically. [M] |
| Hotel callouts | Up to 2 lines of text; not guaranteed to appear; may not show when multiple rates (for example different occupancies) display. [M] Specifying more than 2 in a language lets Google rotate them. [M] Ad group callouts override campaign callouts, and campaign callouts override account callouts. [M] They are language-specific. [M] |

Worked example of the sitelink rule: a link text "Free delivery on all orders over $50" has 35 characters, above the 25 allowed, so it needs shortening, for instance "Free delivery over $50" (22 characters). [I]

Check whether account-level automated assets or auto-applied suggestions are on, because they can create ad variations you did not write. [M]

#### Finding your own ads and formats in the account
1. Open the Campaigns menu in the section menu and click Ads to view ad performance. [M]
2. Find the ad ID in the Ad ID column of the statistics table. [M]
3. Segment by ad format in the Campaign, Ad group or Search keywords reports. [M]
4. Segment by top versus other locations to compare positions. [M]
5. To check how an ad would appear for a search, use the preview tool from section 2.8. [M]

The search terms report includes text ads and Travel Promotion Ads; Booking Links are not targeted by keywords. [M] Travel Promotion Ads and Booking Links cannot be deleted or edited directly from the Ads report, and ad strength is not calculated for them. [M] Hotel-specific metrics are in Report Editor and the Google Ads API and cover Search Network traffic only. [M]

#### YouTube TV and other special formats
YouTube TV ads are currently only available in the United States, use the same targeting as YouTube video ads, and are bought on a reservation basis. [M] You cannot completely opt out of YouTube TV or exclude its programs, but you can exclude up to 10 channels. [M] They suit brand awareness goals; conversion measurement should not be the primary objective. [M] Reach and frequency are not yet available at the program level. [M] Things to do Travel campaigns let you set your own budget and target travelers by country of residence and device; they require a product feed. [M] Travel campaigns are scheduled to migrate to new Search campaigns for Travel starting Q3 2026 (as of December 2026), with settings mirroring the closest equivalent. [M]

Sources: F507, F508, F509, F522, F524, F579, F580, F581, F596, F597, F639, F643, F660, F661, F662, F673, F675–F679, F689, F690, F691, F706, F710–F714, F719–F721, F727, F728, F729, F730, F731, F732, F733, F734, F735, F750–F754, F576, F577, F608, F601, F602, F510, F578, F766

## 3. Practitioner evidence

#### Benchmarks for quality, click-through and conversion (relates to 2.1, 2.2)
One vendor (WebFX, which sells marketing services) published aggregated U.S. benchmarks in June 2026, without stating sample sizes. The author says these are directional planning ranges that vary by industry, competition, budget, bidding strategy and account maturity.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| WebFX (vendor), June 2026 | Average Quality Score is 5 to 7 | Aggregated data, sample not given, U.S. | Official pages describe the 1–10 scale but publish no average [P] |
| WebFX, June 2026 | Author says a Quality Score of 8 to 10 lowers CPC and improves ad position | Author's claim, not a measured result | Part support: official pages say higher quality can lower cost, but also that the 1–10 number is diagnostic and not an auction input [P] |
| WebFX, June 2026 | Author recommends starting Quality Score work with high-spend keywords whose score is below 7 | Opinion | Official pages say not to chase the number; component columns matter more [P] |
| WebFX, June 2026 | Average search CTR 3% to 5%, top performers 7% to 10%; display CTR 0.05% to 0.1%; shopping CTR 0.8% to 1.2%; search CTR and conversions run 5x to 10x display | Aggregated, U.S. | No official benchmark found [P] |
| WebFX, June 2026 | Conversion rate 2% to 3% for ecommerce, 5% to 10% for B2B services, 7% to 12% for lead generation; display 0.5% to 1% (author says most viewers are browsing) | By business model, U.S. | No official benchmark found [P] |

Sources: F118, F119, F223, F224, F225, F454, F502, F504

#### Costs and budgets (relates to 2.3, 2.4)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| WebFX, June 2026 | Average search CPC $2 to $4; display CPC $0.50 to $1 | U.S. | Official pages say actual CPC is below max CPC but publish no averages [P] |
| WebFX, June 2026 | Legal and insurance keywords commonly $50 to $100 or more per click | U.S., vertical-specific | No official counterpart [P] |
| WebFX, June 2026 | Average CPA $50 to $80; B2B services $100 to $300; ecommerce $20 to $50. Author recommends judging CPA against your own deal value and margin | By business model | The only official CPA rule found is the Performance Max budget of at least 3 times CPA (2.4) [P] |
| WebFX, June 2026 | Average ROAS 200% to 400%; ecommerce accounts often target 400% to 600% | U.S. | No official benchmark found [P] |
| WebFX consultant, June 2026 | One account switched to value-based bidding by setting dynamic conversion values from lead quality and bidding toward the highest-value leads; nearly 20% more qualified leads and 25% lower cost per qualified lead month over month | One account; vertical, region and period not given | Consistent with the idea that bidding follows the conversion data you give it; one account proves no general rule [P] |

Sources: F310, F311, F383, F384, F385, F455, F505

#### Learning period and impression share (relates to 2.5, 2.6)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Brandon Ervin, Google search ads product manager, as reported by PPC Land, February 2026 | Merging similar ad groups or campaigns should not need much learning | Statement, not a test | Differs in scope from the help page, which lists adding or removing campaigns, ad groups or keywords of a bid strategy as a Learning trigger [P] |
| Same source | Switching conversion actions or adopting AI Max does trigger a learning period | Same | Matches the help page rule that significantly changing the optimized conversion goals triggers Learning [P] |
| Google guidance as reported by PPC Land | AI Max for Search: learning period of one to two weeks and a $50 per day budget floor | AI Max for Search | Longer than the 7-day maximum of the Learning status label; no help page in the sources gives the $50 floor [P] |
| WebFX, June 2026 | Most accounts capture 60% to 80% impression share; top advertisers aim for 85% or higher on branded terms | U.S. | No official benchmark [P] |

Sources: F451, F452, F453, F503

#### Benchmarks that help judge whether an ad is under-delivering (2.8)
One agency (WebFX) publishes aggregated benchmarks from its own U.S. campaigns, last updated June 2026; the sample size is not given. [P] They are context, not rules.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| WebFX, June 2026 (agency) | Display CPCs run about 70% below search CPCs. | Search versus display; U.S.; aggregated data, sample not given | No official page found gives a figure. Consistent with Google's advice to look at each network separately. [P] |
| WebFX, June 2026 | Search CPM is $2 to $10; display CPM is $0.50 to $2. | Same | Not covered by official pages. [P] |
| PPC consultant quoted by WebFX, June 2026 | When an account underperforms benchmarks, check conversion tracking setup and bid strategy first. | Opinion | Matches the official advice to have conversion tracking and to wait 2 weeks after tracking changes before using simulators. [P] |
| WebFX, June 2026 | Check benchmarks at least quarterly; monthly for high-spend or seasonal accounts. | Opinion | Official advice is weekly sign-in. Different purpose. [P] |
| WebFX, June 2026 | A $250 CPA can be efficient if each closed deal is worth $20,000. | Hypothetical example | Illustrates why a high CPA is not automatically bad. [P] |

Worked check of that last row: $20,000 / $250 = 80 times the cost. [I]

Sources: F669, F670, F671, F672, F717, F818

## 4. Field hypotheses (untested)

#### Learning and budgets (video claims [S])
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "The Easiest Way to Scale Google Ads (profitably)" | Raising a campaign's daily budget by more than 20% every 5 to 7 days is too large a learning curve for Google | Change budget in steps of 20% or less versus larger steps on comparable campaigns; compare CPA over 2 conversion cycles | Official pages say budget changes do not trigger Learning status; 20% weekly steps appear only in Performance Max advice for moving budget between campaigns |
| Video "Stop Wasting 20% of Your Google Ads Budget (Ecom Audit)" | Editing smart bidding settings needs a 2 to 3 week learning period to read trends | Hold changes for 3 weeks and compare with the 2-conversion-cycle or 2-week window | Partly matches the official evaluation window of 2 cycles or 2 weeks, whichever is longer |
| Same video | Learning takes place at four levels: account, campaign, ad group or asset group, and ad | Compare performance of a new ad in an old ad group against a new campaign with the same ad | No official page in the sources lists these four levels |
| Video "The Easiest Way to Scale Google Ads (profitably)" | Launching Performance Max smart bidding needs accumulated volume and high-quality historical conversion data | Compare launches with and without conversion history | Partly matches the official note that existing account conversion data lets Smart Bidding avoid starting from scratch |
| Video "Achieving 31% Google Ads Return On Ad Spend (ROAS) Increase In 2.5 Months" | Performance Max bids aggressively when recent site visitors search for relevant products | Compare PMax spend and conversion on audiences with and without recent-visitor signals | No official page in the sources says this |
| Same video | Limiting Standard Shopping to 5 top SKUs concentrates budget to build conversion frequency for learning | Run a split with a restricted versus full product set | No official page in the sources addresses it |

#### Targets and eligibility (video claim [S])
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "Google Ads Q&A: Scaling ROAS, Campaign Structure & Landing Pages" | An artificially high Target ROAS such as 2,000% restricts ad eligibility, so Google shrinks traffic or pauses spend | Raise Target ROAS in steps on a test campaign and watch impression share lost to rank | Official pages say adjust targets to within 15% of historical performance; they do not describe pausing |

#### Ad Rank, Quality Score and charging (AI-assistant answers [A])
These are answers from Google's own AI advisor in the account, quoted as claims to test, not as published rules.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google AI advisor answer on Ad Rank | Ad Rank is based on six factors evaluated in each auction, including the bid (manual max or Smart Bidding's real-time bid) | Compare against the help page wording | Matches the help pages |
| Same | Quality is judged in real time on relevance, transparency and usefulness | Compare with component ratings | Partly matches |
| Same | Thresholds are minimum quality bars for a position or format; Ad Rank counts expected uplift from visuals, sitelinks and callouts | Add or remove assets and watch Ad Rank-related metrics | Partly matches; the help page says assets are part of Ad Rank |
| Same | Auction competitiveness is the gap between competing ads, affecting position eligibility and price sensitivity | Compare Auction insights over time | Not found as a named factor in the pages beyond the statement about gap size |
| Same | Context (location, device, time, exact terms, other results) and higher relevance lowering effective cost | Segment CPC by device and location | Matches the help pages |
| Same | Quality Score is not a direct input or multiplier in the real-time auction; Quality Score and Ad Rank both evaluate expected CTR, ad relevance and landing page experience | Compare Quality Score and Ad Rank statements | Matches |
| Google AI advisor answer on charging | Monthly charging limit is average daily budget times 30.4; the charge should never exceed it, if the budget is unchanged all month | Change budget mid-month in a test account and compare billed cost with the limit | Matches the help pages for an unchanged budget; after a mid-month change the limit is what was already spent plus the new daily budget times the days left [M] (section 2.4) |
| Same | If delivery exceeds the limit, an overdelivery credit covers the difference; billed cost is the net amount after adjustments; credits can be monitored in the billing summary; a campaign can spend twice its daily budget on one day | Compare served cost and billed cost in the Report editor | Matches |

Sources: F110–F117, F120, F221, F222, F306–F309, F381, F382, F386, F456–F459, F506

#### Bid-target changes (2.7)
Claims from a creator video (not official):

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Ecom Audit video, "Stop Wasting 20% of Your Google Ads Budget", cited via an AI notebook tool [S] | Lowering Target ROAS from 200% to 180% makes Google bid more aggressively for identical products in the same auctions. | Change the target in a campaign experiment, not live; compare clicks, cost and conversion value after the first 7 days of experiment data, which Google discards. | Partly supported: the official pages advise small increments and checks before editing again. They give no figure for this target. [S][M] |

No AI-assistant answers apply to these sections.

Sources: F564, F574, F683

## 5. What is not known

- In the sources we read, no Google publication describes the machine-learning models that rank ads today or how their outputs combine into Ad Rank. Google's papers cover the search ads click model as it was in 2013 and in 2022 and a conversion model tested on app-install ads in 2021, and none says it is the model behind Ad Rank, Smart Bidding or any campaign type today [E] (see the [G-07 maths page](maths/ranking-stack.md)). The sequence of steps is published (section 2.1). Sources: F854, F855.

- No platform page found gives a formula, point scale or weighting for Ad Rank, or lists the six Ad Rank factors in one place; the "set of six" is reassembled from several pages.
- The numeric thresholds (0 and 40) are labeled illustrations; actual thresholds are set dynamically per auction and are not published.
- No page found says how Quality Score's three components are weighted into the 1–10 number, or what values separate each rating.
- One older page ties Ad Rank to Quality Score and max CPC, and one page says a low Quality Score can stop ads from showing; the pages on Quality Score say it is not an auction input. This part follows the latter and treats the others as shorthand for ad quality.
- No page found gives the exact formula for the price paid per click, only the principle (least needed to clear the thresholds and beat the advertiser below).
- No page read gives a figure for how far spend or cost per result moves for a given campaign under the 17 August 2026 bidding change.
- Lost IS (budget) and Lost IS (rank) are not defined by formula in the pages found (impression share itself is: impressions divided by estimated eligible impressions); overlap rate, outranking share, position above rate, top of page rate and absolute top of page rate are not defined either.
- The platform's pages disagree on whether Performance Max auction insights exist at account and campaign level or at campaign level only.
- iCVR, mentioned in a beta test guide with a 5-week schedule, is not explained in the pages found.
- The $50 per day AI Max budget floor and Google's reported view on merging campaigns come from press reports, not from a help page found.
- The video and AI-advisor claims in the hypotheses tables are untested.
- How the simulators turn auction data into estimates, and how accurate they are, is not published beyond the 7-day window.
- The minimum number of conversions needed for conversion columns to appear is not stated.
- How long the August 2026 bidding update's fluctuations last is not stated (as of December 2026).
- Whether the Travel campaign migration (scheduled from Q3 2026) has completed is not stated.
- Google does not publish how first page bid estimates are calculated.
- No page found says exactly how long Low search volume status lasts beyond the weekly recheck.

## 6. Check yourself

1. Two advertisers enter the same auction. One bids $4.00 with poor ad quality, the other bids $2.00 with good quality. Can the second one win the top location, and why?
   **Answer:** Yes. Ad Rank is not the bid: quality is part of the score and also sets the thresholds the ad must clear. In the worked example the $4.00 ad misses the top threshold of 40, while the $2.00 ad clears it and takes the top location.

2. Is Quality Score used at auction time to decide Ad Rank? What is it for, then?
   **Answer:** No. The help pages say its values are diagnostic and not inputs in the auction; the auction uses real-time evaluations of the same three components. It is a summary for spotting weak spots.

3. Name the three components of Quality Score and what to do if one is rated Below average.
   **Answer:** Expected CTR (improve ad text and calls to action), ad relevance (make the ad match the keyword better) and landing page experience (improve the landing page).

4. A keyword has a max CPC of $2.00. Can a click cost more than that, and what usually decides what you pay?
   **Answer:** Without automated bidding tools a click is never charged above your max CPC. You usually pay less, the least needed to clear the thresholds and beat the advertiser just below, rounded up to the nearest billable unit. The listed exceptions are Enhanced CPC (ended for Search and Display in March 2025; the hotel campaigns help page still describes it for Manual CPC or CPC% hotel campaigns and announces their move to Search campaigns for Travel from Q4 2026), search-partner manual bidding and bid adjustments.

5. A campaign has a $10 average daily budget and spends $20 on one day. Is that an error? What is the most you can be charged in a 30.4-day month?
   **Answer:** It is not an error, because the daily budget is an average and a day may reach 2 times the budget (overdelivery). The monthly limit is $10 x 30.4 = $304; any served cost above it is credited, not billed. If an ad schedule left 15 or fewer active days, the most would be $10 x 2 x that number of days [I].

6. You change Target ROAS from 500% to 400%. Does that put the campaign into Learning status?
   **Answer:** No. The pages say changes to budgets, targets, creatives or targeting take effect in the next auction and do not trigger Learning. Triggers include a newly created or reactivated strategy, adding or removing campaigns, ad groups or keywords from a strategy, significantly changing the optimized conversion goals, and major structural changes.

7. Most leads arrive 10 days after the click. Roughly how long before you should judge a bidding change?
   **Answer:** One conversion cycle is about 10 days. Convergence takes 1 to 2 cycles (10 to 20 days), and evaluation uses the longer of 2 cycles or 2 weeks, so about 20 days. A week-long look is too short.

8. A simulator shows 30 extra clicks for $60 more after a 10% bid rise. What should you look at, and why does the average CPC mislead?
   **Answer:** Look at the cost of the added clicks: $60 / 30 = $2.00 per added click, which is higher than the new average of about $1.57. The estimate is also a replay of the last 7 days, not a forecast.

9. An ad is not showing. In what order do the pages suggest checking, and what does a miss in the Ad Preview and Diagnosis tool prove?
   **Answer:** Go from the cheapest checks to the hardest: statuses, schedule, keyword status, budget, bid, quality or relevance, disapproval or review, then targeting and competition. A miss in the preview is a clue, not proof, because it simulates a search and may not reflect real-time conditions.

10. Impression share is high but Lost IS (rank) is large. Which part of the system should you look at first?
    **Answer:** Ad Rank, meaning bid and quality (sections on the auction and Quality Score). A large lost-to-budget share would point to budget instead. This reading of the metric names is an interpretation, since no page defines the formula.

## 7. Connects to

- [00 — Foundations](00-foundations.md): the account levels and core metrics (CTR, CPC, CPA) used throughout this module.
- [03 — Campaign structure](03-campaign-structure.md): which campaign type and structure you choose changes which auction, budget and simulator rules apply.
- [04 — Bidding and budget](04-bidding-budget.md): max CPC, budgets, overdelivery and Learning status carry over directly into choosing strategies and targets.
- [05 — Audiences](05-audiences.md): targeting and audience choices feed eligibility and the competition the auction sees.
- [06 — Creative](06-creative.md): ad quality, assets and landing pages are what the auction rewards and what Quality Score diagnoses.
- [11 — Diagnostics](11-diagnostics.md): the checks for an ad that is not showing, impression share and auction insights are the start of a performance investigation.

## 8. Changelog

What changed in this module after its first check, newest first.

| Date | What changed | Where |
|---|---|---|
| 2026-12-17 | Card G-07: the first step of the auction said the system finds all ads whose keywords match the search. Google's March 2023 article by two of its engineers (Think with Google) says broad match now uses language models to read intent, and its May 2025 AI Max post says search term matching also uses keywordless technology; the step now says so. The one-ad-per-advertiser step keeps its text and gains Google's statement that the system selects the best combination of relevance and Ad Rank among candidates (an addition, not a correction). Section 5 says that, in the sources read, no publication describes the models that rank ads today | 2.1, 5 |
| 2026-12-17 | Card G-05 review: the lines saying Enhanced CPC remains for hotel campaigns now say what Google's hotel page says: it describes Enhanced CPC for hotel campaigns on Manual CPC or CPC%, and announces their migration to Search campaigns for Travel from Q4 2026, where it is not available. Matches module 04 section 2.6 | 2.3, 6 |
| 2026-12-17 | Card G-05: the simulators section covered only the bid simulators and listed the conditions where they do not work without one Google gives: a campaign that reached or nearly reached its average daily budget in the last 7 days may get no estimate. Added the Smart Bidding simulators (targets and budgets), Google's advice to use the Target CPA and Target ROAS simulators, and that active bid adjustments are taken into account | 2.7 |
| 2026-12-17 | Card G-04: the table of learning durations listed the 7-day Learning label, convergence, evaluation and experiment times but not the initial learning period that Google gives by conversion volume (up to 4 weeks below 30 conversions, down to 2 weeks at 100 and 500). Added as a row, and the G-04 maths page explains the statistics | 2.5 |
| 2026-12-17 | Said no single page lists the six Ad Rank factors. The About Ad Rank page does; the module now lists them | 2.1 |
| 2026-12-17 | Added Google's statement that competitors below the next advertiser also influence the price | 2.3 |
| 2026-12-17 | Said that from 1 June 2026 pacing tries to spend up to the monthly figure on a reduced schedule. Pacing aims at 30.4 times the daily budget; with 15 days or fewer the daily limit holds spend lower. Google's $100, 10-day example added | 2.3 |
| 2026-12-17 | Said no page defines impression share by formula. Google's page defines it as impressions divided by estimated eligible impressions | 2.6, 5 |
| 2026-12-16 | Section 2.5 still gave the August 2026 bidding change as starting and said no further details were found. It now says what changed and when the rollout finished | 2.5 |
| 2026-12-16 | Added the June 2026 rule for ad schedules that turn off whole days beside the monthly charging limit | 2.3, 6 |
| 2026-12-16 | Said no page found explains the monthly limit after a mid-month budget change. Google's pages do: what is already spent plus the new daily budget times the calendar days left | 2.4, 4, 5 |
| 2026-12-16 | Said the pages found did not describe the 17 August 2026 bidding change. Budget-limited campaigns with target strategies now stay closer to their target; the rollout finished on 27 August 2026 | 2.4, 5 |
| 2026-12-16 | Added that Enhanced CPC, named as a way a bid can exceed the maximum, ended for Search and Display in March 2025 and remains for hotel campaigns | 2.3, 6 |
