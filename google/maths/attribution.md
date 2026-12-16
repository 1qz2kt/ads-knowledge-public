# Attribution and modelled conversions: how credit is assigned, and why reported and real numbers differ

Verified on: 2026-12-17 (Google pages read on 2026-12-17) · Card G-08 · Tags: `[M]` Google's own pages and developer documentation, `[T]` cited textbook or peer-reviewed theory (read, venue named), `[I]` our own inference or arithmetic (full list in the [evidence tags](../README.md#evidence-tags)).

This page writes down how Google Ads and Google Analytics give credit for a conversion, which window and which date a conversion is counted in, what Google models and where it states a threshold, how enhanced conversions match a sale to a Google account, and, step by step, how real sales turn into the numbers Google reports. Every number in a worked example comes from a script ([`examples/attribution.py`](examples/attribution.py)) that the repository's checks re-run. Where Google publishes the inputs of an example the page uses them and says so; elsewhere the inputs are plain round numbers marked "illustrative input, not a benchmark", never typical values for any account.

**Read this first: Google publishes no formula for data-driven attribution and none for modelled conversions.** For data-driven attribution Google describes the method in words: a Google Ads Help methodology PDF gives its two parts, an adaptation of survival analysis, counterfactual gains learned from randomized-trial data and a short list of features, and the Analytics Help page names inputs too `[M]` (F41, F46, F48, F55 to F57). Neither gives a formula or numeric weights, and for modelled conversions Google gives only a description. Every formula on this page is therefore our own arithmetic `[I]`, laid beside Google's statements `[M]`. No textbook or peer-reviewed result is relied on here, so there is no `[T]` claim; the legacy Universal Analytics page that described a game-theory (Shapley) method is deliberately not used.

## 1. The question

1. A buyer meets several ads and buys once. How does Google decide which ad interaction gets the credit, and what does the choice change?
2. Which purchases are inside the attribution window, and on which day does a purchase appear in the report: the day of the click or the day of the purchase?
3. What does Google estimate when it cannot see the link between an ad and a sale, and what click volume does it say it needs?
4. How does enhanced conversions find the link again, and why must the data be prepared in exactly one way before hashing?
5. Starting from the orders in the shop, how do they become the conversions in Google Ads, step by step, and why is the reported number not the real number?

## 2. The picture in plain words

**Credit is a rule for sharing one sale.** The sale happened once. Last click gives all of it to the final ad interaction. Data-driven attribution splits it between the interactions on the path, in shares that add up to one, using patterns learned from converting and non-converting paths `[M]` (F41, F10). The total does not change, only who is shown as responsible `[I]`.

**A window is a clock that starts at the ad.** A purchase is counted only if it follows an ad interaction within the window for that kind of interaction `[M]` (F16 to F18, F20). A date rule then decides which day of the report the purchase lands on: Google Ads dates a conversion by the click, other tools by the day it happened `[M]` (F11, F13).

**Modelling fills a gap in what can be seen.** Where a browser, a consent choice or a second device hides the link between an ad and a sale, Google estimates the link, not the sale `[M]` (F45, F26). The estimate is reported inside the same Conversions column as the observed conversions `[M]` (F24, F29).

**Matching is a second route to the link.** Enhanced conversions sends a scrambled (hashed) copy of the customer's email or phone number, and Google compares it with scrambled data of Google accounts that were signed in when the person engaged with the ad `[M]` (F54, F36).

## 3. Notation

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| p | Chance that a buyer converts, for a given path | probability | `[I]`; Google's example in F47 |
| p(−k) | The same chance with interaction k taken out of the path | probability | `[I]`; the idea is Google's (F46) |
| d_k = p − p(−k) | Drop in the chance when interaction k is removed | probability points | `[I]` |
| s_k = d_k ÷ Σ d | Removal-effect share of interaction k: our split, not Google's model | no unit, adds to 1 | `[I]` |
| W | Window: days within which a purchase after an interaction counts | days | `[M]` (F16 to F19) |
| g | Days between an interaction and the purchase | days | `[I]` |
| N | Ad clicks in a country and domain grouping over a period | clicks | `[M]` threshold (F22, F44) |
| H(x) | SHA-256 hash of the prepared text x, written as 64 hexadecimal characters | text | `[M]` (F36, F52) |
| R | Orders; O observed conversions; M modelled conversions; C = O + M reported | orders or conversions | `[I]` |

Sources: F16–F19, F22, F36, F44, F46, F47, F52

## 4. The derivation, step by step

### 4.1 How Google assigns credit

**Google states `[M]`.** The Attribution model setting is chosen per conversion action and changes how conversions are counted in the Conversions and All conversions columns, and any bid strategy that uses the Conversions column (F8, F9). Last click is still supported; first click, linear, time decay and position-based were retired and their actions upgraded to data-driven attribution (F6, F7). Data-driven attribution analyses clicks and video engagements on Search, YouTube, Display and Demand Gen ads (F1), compares the paths of customers who convert with those who do not, and gives more credit to the interactions that prove valuable (F41). Fractional conversions, such as 0.4 and 0.6 for one purchase, come from it and are expected (F10). Google says last click and data-driven attribution can give the same result in some situations (F42).

**Thresholds `[M]`.** Every conversion action can use data-driven attribution whatever its volume (F3). For best performance Google asks for at least 200 conversions and 2,000 ad interactions in 30 days (F2). A second page says some action types need 3,000 interactions and 300 conversions over 30 days to become eligible, and 2,000 and 200 every 30 days to stay eligible (F4, F5). Both pages are true under their own conditions.

**Google's methodology PDF `[M]`.** The Google Ads Help resource "Data-driven attribution methodology" (a PDF linked from the Help article, product documentation, undated) says the method has two parts: conversion probability models built from the paths of converting and non-converting users, and an algorithm that assigns fractional credit from how adding each ad changes the estimated conversion probability (F55). The algorithm adapts "survival analysis" and computes counterfactual gains by training on randomized controlled trial data against a holdback group (F56). It lists the features as time between the ads and the conversion, format type, device type and other query signals, and repeats the 3% to 2% (+50%) illustration, "use the learned contributions as attribution weights"; it gives no formula (F57). The weights themselves are not published.

**Analytics `[M]`.** The Analytics Help page describes the model as counterfactual: it compares the key event probability of users who saw an ad with similar users in a holdback group, and says it is trained on randomized-trial data (F46). It uses converting and non-converting paths and factors such as time from the key event, device, number of interactions, order of exposure and creative type, and each model is specific to one advertiser and one key event (F48). Its example is a probability of 3% that falls to 2% without one exposure, so the exposure drives a rise of 50% (F47). Conversions can be reattributed for up to 7 days after the conversion, and direct visits get no credit unless the whole path is direct (F49).

**Our arithmetic `[I]`.** The Analytics example is a comparison of two probabilities: (p − p(−k)) ÷ p(−k). To share one order between the interactions on a path we use a simple "removal effect": d_k = p − p(−k) and s_k = d_k ÷ Σ d. It follows Google's idea (an interaction is worth what its removal costs; F56, F57) but is not Google's method, whose formula and weights are not published. In Google's model the drops need not add up as they do in our table, because each exposure is evaluated in the context of the path `[I]`.

**Worked example 1.**

<!-- example:credit -->
Part A. Google's own numbers (Analytics Help, data-driven attribution): the chance of a key event is 3% with an ad exposure and 2% without it.

- Extra chance from the exposure: 3% − 2% = 1 percentage point; relative to 2% that is a rise of 50%.

Part B. Illustrative input, not a benchmark: one buyer, one $100 order, three interactions, and a purchase chance of 3.0% for a similar buyer who sees the whole path.

| Interaction | Chance with it removed | Drop when removed | Removal-effect share | Last click gets | Removal-effect split gets |
|---|---|---|---|---|---|
| YouTube video view | 2.7% | 0.3 points | 0.143 | $0.00 | $14.29 |
| Display click | 2.4% | 0.6 points | 0.286 | $0.00 | $28.57 |
| Search click | 1.8% | 1.2 points | 0.571 | $100.00 | $57.14 |
| Total |  | 2.1 points | 1.000 | $100.00 | $100.00 |

- Last click puts the whole order on the final interaction. The removal-effect split spreads it by how much each removal lowers the chance; Google does not publish its own method, so this split is not what Google reports.
- The shares add to 1.000 and the split adds to $100.00: credit is shared, not added.
<!-- /example:credit -->

What the example cannot show `[I]`: real paths have more than three interactions, ordering matters to Google's model (F48), and the probabilities in Part B are made up.

Sources: F1–F10, F41, F42, F46–F49, F55–F57

### 4.2 Windows, and click date against conversion date

**Google states `[M]`.** With a 7-day window, a conversion more than 7 days after the ad interaction is not recorded (F20); by extension a purchase counts only inside the window of its action `[I]`. Defaults when not customised: 30 days for click-through, 3 days for engaged-view and 1 day for view-through (F16 to F18). A window can be 1 to 90 days depending on the conversion source (F19), and conversions can be reported up to 90 days after the click (F21). View-through conversions are, outside a few campaign types, reporting only and not in the main Conversions column; the module [10](../10-measurement.md) gives the rules.

**Dates `[M]`.** The primary conversion columns are calculated by the time of the click, not the time of the conversion, and "by conversion time" versions report by the day it happened (F50, F14). Google Ads dates by the click while Analytics and backend systems may use the conversion date (F13); another page words it as the ad impression date and calls the difference conversion delay (F12). The two Google pages word the date differently: page A says click, page B says ad impression. Data can take up to 7 days to fully appear after significant changes (F15).

**Worked example 2.**

<!-- example:dates -->
Inputs: window lengths are Google's defaults (30 days click-through, 3 days engaged-view, 1 day view-through); buyers, days and values are illustrative input, not a benchmark.

| Buyer | Kind of interaction | Interaction | Purchase | Days between | Window (days) | Counted |
|---|---|---|---|---|---|---|
| P1 | click | Day 1 | Day 1 | 0 | 30 | yes |
| P2 | click | Day 1 | Day 3 | 2 | 30 | yes |
| P3 | click | Day 2 | Day 3 | 1 | 30 | yes |
| P4 | click | Day 2 | Day 20 | 18 | 30 | yes |
| P5 | click | Day 3 | Day 40 | 37 | 30 | no |
| P6 | view | Day 3 | Day 3 | 0 | 1 | yes |
| P7 | view | Day 3 | Day 5 | 2 | 1 | no |

- Not counted: P5, P7. A view-through purchase after more than 1 day, and a click purchase after more than 30 days, fall outside the default windows.

| Day | Spend | Click conversions dated by the click | Click conversions dated by the conversion | View-through conversions (separate column, by conversion date) |
|---|---|---|---|---|
| Day 1 | $100 | 2 | 1 | 0 |
| Day 2 | $100 | 2 | 0 | 0 |
| Day 3 | $100 | 0 | 2 | 1 |
| Day 20 | $0 | 0 | 1 | 0 |
| Total | $300 | 4 | 4 | 1 |

- Both click columns total 4: the date rule moves conversions between days and adds none. The 1 view-through conversion is kept in its own column because view-through conversions are reporting only in most campaign types, not in the main Conversions column.
- By click date Day 1 shows 2 conversions and Day 3 shows 0; by conversion date Day 1 shows 1 and Day 3 shows 2.
<!-- /example:dates -->

View-through purchases are reporting only and not in the main Conversions column outside a few campaign types (module [10](../10-measurement.md)), so the table keeps them apart `[I]`.

Reading `[I]`: the click totals match and the days do not, so a recent day dated by click can still gain conversions, while the same day dated by conversion cannot gain from earlier clicks. This is why Google tells you to wait before reading recent days (F15).

Sources: F11–F21, F50

### 4.3 What Google models, and at which thresholds

**Google states `[M]`.** Modelling covers conversions Google cannot link to an ad, for reasons the pages name: browser limits on cookies, consent choices and cross-device journeys (F39, F40, F45). The model estimates attribution, not whether a conversion happened (F45); Google cannot see whether an unconsented conversion followed an ad interaction (F26). Consented users typically convert 2 to 5 times as often as unconsented users, a range that varies (F25). Google builds separate models for each channel and interaction type (F35) and checks accuracy by holding back part of the observed conversions and modelling that slice (F34). Modelled conversions are reported only when Google is highly confident, and for some users none are reported (F30, F31); they are reported in the Conversions column together with observed ones, at the same granularity (F29, F33, F24); they take up to 5 days to finish processing (F28). Offline imports and accounts with very few weekly conversions may not get some types of modelling (F32).

**Two wordings of the click threshold `[M]`.** The consent mode modelling page requires correct consent mode or TCF implementation and "a daily ad click threshold of 700 ad clicks over a 7 day period" per country and domain grouping (F22, F23, F43). The "How to improve your modeling" page says "100 clicks per day" per country and domain grouping, required for basic consent mode and not for advanced (F44). The pages do not say the two are the same condition, and neither says how a day or a week is counted.

**Our arithmetic `[I]`.** 700 ÷ 7 = 100, so the arithmetic is equal; nothing on the pages says the two conditions are the same. They differ in shape: a 7-day total can be met by one big day, while "100 clicks per day" read strictly needs every day to reach 100.

**Worked example 3.**

<!-- example:threshold -->
Inputs: the two thresholds are Google's wordings (700 clicks over 7 days; 100 clicks per day). The daily clicks of each country and domain grouping are illustrative input, not a benchmark.

| Grouping | Clicks on days 1 to 7 (space-separated) | 7-day total | Total of at least 700 | Average per day | Average of at least 100 | Every day at least 100 |
|---|---|---|---|---|---|---|
| Group 1 | 100 100 100 100 100 100 100 | 700 | yes | 100 | yes | yes |
| Group 2 | 60 60 60 60 60 60 60 | 420 | no | 60 | no | no |
| Group 3 | 0 0 0 0 0 0 700 | 700 | yes | 100 | yes | no |
| Group 4 | 120 90 110 100 100 100 100 | 720 | yes | 103 | yes | no |
| Group 5 | 200 200 200 200 0 0 0 | 800 | yes | 114 | yes | no |

- 700 ÷ 7 = 100: the arithmetic is equal. Nothing on the pages says the two conditions are the same, and the second names basic consent mode only.
- Group 3 passes the total test and fails the every-day test; Group 5 passes the total and the average tests and fails the every-day test: the wording decides the answer.
- Not a threshold: Google's consent mode page gives an example of 12 of 62 conversions lost, which is 19% (F27).
<!-- /example:threshold -->

Google's consent mode impact figure is modelled conversions divided by observed conversions, per domain and country pair; the module [02](../02-signals.md) has the rule. Google gives no modelled share to expect (module 02, section 5).

Sources: F22–F35, F39, F40, F43–F45

### 4.4 How enhanced conversions match

**Google states `[M]`.** Enhanced conversions hash first-party data with SHA-256 before it is sent (F36) and match the hash to Google accounts that were signed in when the person engaged with an ad, inside a confidential computing environment (F54, F37). It can be set up through Tag Manager, the Google tag or the API (F38). The developer documentation says normalise first, then hash (F51): trim and lowercase an email (the prose says to trim the ends; the Java and Python code samples also remove whitespace inside the address, F60); for gmail.com and googlemail.com also remove periods from the username and delete the first plus sign and what follows (F51); put phones in E.164; trim and lowercase first name, last name and street address; write the digest as 64 lowercase hexadecimal characters (F52). Country, state, city and postal code are sent as plain text, not hashed (F53).

**Why preparation matters `[I]`.** A hash changes completely with any change of input, so two copies of the same address match only if both were prepared the same way. The match rate is simply matched ÷ sent.

**Worked example 4.**

<!-- example:hash -->
Inputs: illustrative input, not a benchmark. The shopper's addresses and phone number are made up; the rules are the Google Ads API developer documentation's.

| As typed | After trim, lowercase and the Gmail rules | SHA-256 (first 12 of 64 hex characters) | Same hash as janedoe@gmail.com |
|---|---|---|---|
| '  Jane.Doe+Offers@Gmail.com ' | janedoe@gmail.com | d6117306485e… | yes |
| 'jane.doe@gmail.com' | janedoe@gmail.com | d6117306485e… | yes |
| 'janedoe@gmail.com' | janedoe@gmail.com | d6117306485e… | yes |

- Full hash of the normalised address: `d6117306485ed0e50afab3ac871e98f81699151f30281527d63ff5f233656c69` (64 characters).
- Hashing the address as typed, with no normalising, gives `070913d9f3a0…`, not the same hash: no match.
- The phone number typed as (415) 555-0123 becomes `+14155550123` (E.164) and hashes to `36a2cef4ff9bf7a1abd2a93359136b870393be4106e6c5d19b72ff564f9deca4`.
- Match rate when 20 hashed records are sent and 12 are matched to signed-in Google accounts: 12 ÷ 20 = 60%. Google gives no typical match rate.
<!-- /example:hash -->

Sources: F36–F38, F51–F54, F60

### 4.5 The bridge: from real sales to reported numbers

Each step below removes or adds orders for a reason Google states; the sizes are illustrative `[I]`.

1. **Real orders** are the orders in the shop. An order is not a conversion: one order can be 0, 1 or several conversions depending on the counting setting, Every or One (F61), and on how many tags and accounts record it `[I]`. Google Ads reports a conversion only after an ad interaction from the account `[M]` (module [10](../10-measurement.md)).
2. **Remove orders with no ad interaction**, and **orders outside the window** (section 4.2).
3. **Split what is left** into orders linked by the normal tag and orders not linked because of cookies, consent or devices (section 4.3).
4. **Add the matches** that enhanced conversions recovers (section 4.4).
5. **Add modelled conversions** for part of what stays unlinked (section 4.3). Google adds only what it is confident of (F30, F31).
6. **Share the credit** by the attribution model (section 4.1); the total does not change.
7. **Date it** by click or by conversion (section 4.2).

Step 2's number is not observable from the shop: an order with an interaction Google cannot see looks the same as an order with no interaction, so the split between steps 2 and 5 is an assumption of the example `[I]`.

**Worked example 5.**

<!-- example:bridge -->
Inputs: every number is illustrative input, not a benchmark; it is not Google data and not typical of any account.

| Step | What happens | Working | Orders in the step | Running total |
|---|---|---|---|---|
| 1 | Real orders in the week |  | 200 | 200 |
| 2 | Orders with no Google Ads interaction at all | − 80 |  | 120 |
| 3 | Orders whose last interaction is older than the window | − 12 |  | 108 |
| 4 | Of these, linked to an interaction by the normal tag | 84 | 84 |  |
| 5 | Of these, not linked (cookie, consent, device) | 108 − 84 | 24 |  |
| 6 | Recovered by enhanced conversions matching | + 12 | 12 | 96 |
| 7 | Still not linked | 24 − 12 | 12 |  |
| 8 | Added by modelling | + 8 | 8 | 104 |

- Reported conversions: 104 (which is 52% of the 200 real orders). Of the 104: 96 are observed and 8 are modelled, a modelled share of 7.7%.
- With a spend of $5,200: $5,200 ÷ 104 = $50.00 per reported conversion, and $5,200 ÷ 200 = $26.00 per real order. The first is not wrong and the second is not Google's number: they answer different questions.
- Modelling reports 8 of the 12 orders still unlinked at step 7; the other 4 are not reported as modelled in this illustration; Google says it reports modelled conversions only when it is highly confident.
- Under last click or under data-driven attribution the total stays 104: the model splits the credit between campaigns and does not change the count.
<!-- /example:bridge -->

Reading `[I]`: the reported count is neither the real order count nor a count of sales caused by the ads. It is a count of sales that Google linked or estimated to follow an ad interaction inside the window. Incrementality (whether the ads caused the sale) is a different question, answered by lift tests, see module [10](../10-measurement.md) section 2.6.

Sources: F11–F13, F24, F29–F31, F61

## 5. What Google states, what is theory, what is not stated

**Google states `[M]`:**
- Credit models, the retired models, fractional credit and the eligibility figures (F1 to F10, F41, F42); the method's two parts, survival analysis, holdback training and feature list (F55 to F57).
- Analytics' counterfactual description, its inputs and its 7-day reattribution (F46 to F49).
- Default windows, click-date reporting and conversion-time columns (F11 to F21, F50).
- Modelling reasons, confidence rule, reporting column and 5-day stabilisation (F24 to F35, F45).
- Two wordings of the click threshold (F43, F44), and the hashing rules (F36, F51 to F54).

**Theory `[T]`:** none is used. The legacy Universal Analytics page on a Shapley method is not used.

**Our reasoning `[I]`:** the removal-effect split, the date table, the 700 ÷ 7 reading, the bridge and the match rate.

**Not stated by Google, so unknown:**
- the data-driven model's formula and numeric weights, and how paths are sampled (Google's PDF and the Analytics page describe the method and the feature list, not the numbers);
- whether the 700-click and 100-click wordings are the same condition, and how a day is counted;
- the share of conversions that is modelled, and how the Conversions column separates modelled from observed;
- a typical enhanced conversions match rate.

## 6. What this means in practice

Only where the sources support it:
- Judge a change of model on cost per conversion and on the reporting date, not on the total, which does not move (F8, F10, F11).
- Compare a Google Ads day with an Analytics day only after the lag has passed (F12, F13, F15).
- Keep the preparation of customer data identical to the documentation before hashing (F51 to F53).
- Do not read the reported number as sales caused by ads `[I]`.

## 7. Related modules

- [10 Measurement and attribution](../10-measurement.md): attribution models, windows, view-through, conversion modelling and lift.
- [02 Signals and conversion tracking](../02-signals.md): enhanced conversions, consent mode modelling and the 700-click threshold.
- [24 Reporting](../24-reporting.md): conversion lag and discrepancies.
- [Limits and rules reference](../reference/limits.md).
- Meta's counterpart: [attribution and modelled conversions](../../meta/maths/attribution.md).

## 8. Sources

Google pages and documents read on 2026-12-17: About data-driven attribution, and the "Data-driven attribution methodology" PDF it links to; Meridian page (developers.google.com/meridian); About consent mode modeling; How to improve your modeling; About modeled online conversions; About conversion windows; Understand your conversion tracking data; About enhanced conversions; Analytics Help, Get started with attribution; Google Ads API developer documentation, enhanced conversions for web. Facts are in `google/research/facts.jsonl`; the F numbers on this page resolve through `google/research/source-maps/maths-attribution.json`. The new facts have ids starting `g08-20261217`.

Sources: F1–F61
