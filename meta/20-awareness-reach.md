# 20 — Awareness and reach

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (6 statements that said something was not known corrected from platform pages)

**Where this sits:** This module takes one objective from the campaign structure in module 03 and shows how to buy it: through the live auction from module 01, or through a booked reservation. It ends where the measurement modules begin, with the question of how you know people remembered your ad.
**Read first:** [00 — Foundations](00-foundations.md), [01 — The system model](01-system-model.md), [03 — Campaign structure](03-campaign-structure.md), [04 — Bidding and budget](04-bidding-budget.md)
**After this you can:**
- Choose between auction buying and reservation buying for an awareness campaign, using the audience size, the need for a known price and the need to edit while running.
- Calculate reach, frequency and CPM from impressions, people and spend.
- Pick a frequency cap or a target frequency, and say what each does to reach.
- Read ThruPlay, estimated ad recall lift and a Brand Lift test, and say how far to trust each.
- Work through the checklist for an awareness campaign or reservation that is not delivering.

## 1. The idea in plain words

Imagine you run a shop that nobody in town has heard of yet. You do not need anyone to buy today. You need the right people to see your name, and to still remember it when they next need what you sell. That is the job of an awareness campaign: it is paid for being seen and remembered, not for clicks or sales.

Now you have a choice about how to buy those showings. One way is to join the live auction, the same as every other kind of campaign. You set a budget, the system bids for you, and the price moves with competition from hour to hour. You can change almost anything at any time, but you cannot know the exact result in advance. The other way is to book the showings ahead of time, a bit like booking a billboard. You are told in advance roughly how many people will see the ad and how often, and the price is fixed. The catch is that a booking is rigid. Once it is running you can barely touch it, and it only makes sense when the audience is big.

Whichever you pick, you must decide how many times the same person should see the ad. Too few showings and the message may never register. Too many and people get tired of it, and results fall. Meta gives you two dials for this: a hard ceiling per person, or an average to aim for.

Finally, you need some way to tell whether it worked. For video you can count the people who watched long enough to count. For memory, there is a quick estimate of how many extra people remember the ad, and a proper survey experiment that compares people who could see the ad with people who could not. A beginner should care because awareness money is easy to spend and hard to judge. Knowing which number is a guess and which is an experiment keeps you from paying for people who already knew you, or from judging the campaign by the wrong measure.

### Key terms used in this module

- [**awareness**](14-glossary.md#awareness): the objective for campaigns meant to be seen and remembered, not to produce a click, lead or sale. It is one of six simplified objectives and replaces the older brand awareness, reach, video views and store traffic objectives. [I][M]
- [**reach**](14-glossary.md#reach): how many different people saw the ad at least once. [M]
- [**impressions**](14-glossary.md#impressions): how many times the ad was shown, so one person seeing it three times adds 1 to reach and 3 to impressions. [M]
- [**frequency**](14-glossary.md#frequency): the average number of times each reached person saw the ad, calculated as impressions ÷ reach. It is an average, so it hides the spread between people. [M]
- [**CPM**](14-glossary.md#cpm): cost per 1,000 impressions, calculated as spend ÷ impressions × 1,000. [M]
- [**auction buying**](14-glossary.md#auction-buying): your ad competes with other advertisers' ads in the live auction, so price and delivery vary from moment to moment; it gives only a daily reach prediction. [M]
- [**reservation**](14-glossary.md#reservation): you book a predicted amount of reach in advance at a CPM that stays fixed while the campaign is not paused; you are charged for impressions actually delivered, and delivery is not guaranteed at 100%. [M]
- [**reach and frequency buying**](14-glossary.md#reach-and-frequency-buying): the older name for reservation buying, used until October 2023. [M][A]
- [**prediction**](14-glossary.md#prediction): the forecast shown before you book, giving reach, frequency distribution, spend per day and placement distribution. A reservation is made by reserving a prediction. [M]
- [**frequency cap**](14-glossary.md#frequency-cap): a ceiling on how many times one person sees the ad in a period. It is the auction default, and reservation defaults to 2 impressions per 7 days on one help page. [M]
- [**target frequency**](14-glossary.md#target-frequency): an aim for the average number of times per week people see the ad, recommended for campaigns of seven days or longer. [M]
- [**ThruPlay**](14-glossary.md#thruplay): a counted video view, meaning at least 15 seconds (or 6 seconds, billed per impression only), with shorter videos counting at 97% completion. [M]
- [**ad recall lift**](14-glossary.md#ad-recall-lift): an Ads Manager estimate of how many extra people remember seeing the ad. It is still in development and may be imprecise. [M]
- [**Brand Lift**](14-glossary.md#brand-lift): a controlled survey experiment that polls a test group and a held-out control group and reports the difference as the lift. [M]
- [**audience fatigue**](14-glossary.md#audience-fatigue): the drop in response when people have seen the same ad too often. Meta's sign is results falling as frequency rises. [M]

## 2. Mechanics

### 2.1 What the Awareness objective does and its goals

[**Awareness**](14-glossary.md#awareness) is the Ads Manager objective for campaigns whose purpose is to be seen and remembered rather than to produce a click, lead or sale [I]. It is one of six simplified objectives (awareness, traffic, engagement, leads, app promotion, sales), and it replaces the older brand awareness, reach, video views and store traffic objectives [M]. Module 03 explains how objectives, campaigns, ad sets and ads fit together; this module covers only what is specific to awareness.

#### The quantities every awareness campaign is read in
Four plain quantities appear throughout this module.

- [**Reach**](14-glossary.md#reach) is the number of different people who saw an ad at least once. [**Impressions**](14-glossary.md#impressions) is the number of times the ad was shown, so one person who sees it three times adds 1 to reach and 3 to impressions [M].
- [**Frequency**](14-glossary.md#frequency) is the average number of times each reached person saw the ad. The formula is frequency = impressions ÷ reach [M]. Worked example: 10,000 impressions delivered to 4,000 people gives 10,000 ÷ 4,000 = 2.5 times per person [I].
- [**CPM**](14-glossary.md#cpm) (cost per mille, meaning cost per 1,000 impressions) is total spend ÷ impressions × 1,000 [M]. Worked example from the help pages: £50 spent over 10,000 impressions is £50 ÷ 10,000 × 1,000 = £5 CPM [M].
- Because impressions can repeat and reach cannot, a campaign can raise impressions without raising reach. Awareness buying is largely the art of controlling that difference.

#### What the objective optimises for
The Awareness objective optimises for exposure, and the exact exposure measure depends on the performance goal you choose inside it. The platform's own pages that were found do not list the goals one by one. The list below comes from AI-assistant answers, so treat it as a description to confirm in Ads Manager [A].

| Performance goal | What it buys | When it fits | Buying types offering it |
|---|---|---|---|
| Reach | Delivery to as many different people as possible, which follows from the definition of reach [I] | You want the widest spread of people and each person seen about as often as you choose | Auction and reservation [A] |
| Impressions (also called Maximise impressions) | The ad shown as many times as possible, even if the same account sees it several times [A] | You want sheer volume of showings and repeat views are acceptable | Auction only [A] |
| Ad recall lift | Fewer people, but a higher chance that they remember the ad [A] | Memorability is the goal and you will read recall results (see 2.8) | Auction and reservation [A] |
| ThruPlay | Video shown to people likely to watch to the end or for at least 15 seconds [A] | The video itself has to be watched (see 2.7) | Auction and reservation [A]; the help pages confirm ThruPlay is available in Awareness and Engagement for both buying types [M] |
| 2-second continuous video view | Video shown to people likely to watch at least 2 seconds in a row [A] | Cheap, brief video exposure | Auction only [A] |

Two further facts shape the choice.

- **Billing differs by goal and buying type.** Reservation campaigns are charged on actual impressions delivered [M]. When optimising for ThruPlay you can pay per impression or per ThruPlay [M]; section 2.7 gives which ThruPlay length allows which billing.
- **Reservation has fewer goals than it once did.** An AI-assistant answer says Link click, Impressions and Post engagement goals are no longer available for reservation, leaving only Reach, Ad recall lift and ThruPlay [A].

The help pages say that combining the Awareness objective with reservation buying gives the greatest reach optimisation Meta offers [M], and that the Awareness objective can be used with reservation buying [M]. The two buying types are compared in 2.2.

#### Naming in the Marketing API
Developers meet older names. The video ads guide lists BRAND_AWARENESS and VIDEO_VIEWS among objectives that allow a video call-to-action button [M], and the reminder-ads guide uses the newer OUTCOME_AWARENESS value [M]. They are the same family of goals under different naming generations [I].

Sources: F1–F5, F10–F15, F17–F19, F30, F82, F233, F251, F252, F259, F294, F339

### 2.2 Auction versus reservation buying

There are two ways to buy awareness. [**auction buying**](14-glossary.md#auction-buying) means your ad competes with other advertisers' ads in the ad auction, using your bid and budget, so price and delivery vary from moment to moment; module 01 explains the auction. [**reservation**](14-glossary.md#reservation) buying (also called [**reach and frequency buying**](14-glossary.md#reach-and-frequency-buying), the older name) means you book a predicted amount of reach at a fixed price in advance. The reservation documentation calls it a specialised, advanced option for advertisers who need high assurance of reaching a set number of Accounts Center accounts [M]. An advisor answer says the product was renamed from Reach and Frequency to Reservation [A].

#### Why the two behave differently
In an auction, the price you pay depends on competition at the time your ad is shown, so the platform cannot promise a price or a result [I]. Auction prices can change because you compete with your bid [M]. In a reservation, the platform sets aside ad inventory for you before delivery starts; that is why a reservation makes inventory unavailable to others [M]. Setting inventory aside is only possible if the platform can predict what the audience will do, which is why reservation gives a prediction of reach, frequency distribution, spend per day and placement distribution before purchase, while auction gives only a daily reach prediction [M]. The reservation CPM stays fixed once the order is placed, as long as the campaign is not paused [M]. The cost of that certainty is rigidity: a running reservation can barely be changed (see 2.4).

#### Comparison
| Dimension | Auction buying | Reservation buying |
|---|---|---|
| Price | Can change, because you compete with your bid [M] | CPM fixed after ordering while the campaign is not paused [M] |
| What you are charged for | Depends on the billing option of the goal | Actual impressions delivered [M] |
| Prediction before purchase | Daily reach only [M] | Reach, frequency distribution, spend per day, placement distribution [M] |
| Availability | No eligibility restriction appears on the pages found | Only certain ad accounts; the ad account has a parameter, CAN_USE_REACH_AND_FREQUENCY, that shows whether it qualifies [M]. An advisor answer says standard reservation is open to all advertisers without a sales representative [A]; the two statements are not reconciled on any page found |
| Placements | Facebook, Messenger, Instagram, WhatsApp and Audience Network [M] | Facebook and Instagram; Audience Network can be added only alongside Facebook Feed or Instagram Feed [M]. No premium or exclusive placements exist [M] |
| Formats | Depend on the campaign objective [M] | All formats except 360 video and 360 photos [M] |
| Countries | The help page lists no restriction | The help page allows multi-country targeting [M]; the Marketing API doc says only one country can be set at a time in the target specification [M]. The pages disagree, so check the setup screen |
| Time-of-day schedule | Different times of day can be set for different days of the week [M] | The same time-of-day selection applies to every day of the week [M] |
| Ad sequencing (showing a person ads in a set order) | Not available [M] | Available [M] |
| Brand safety inventory | Full, standard and limited options [M] | Full, standard and limited options [M] |
| Default frequency control | Frequency cap [M] | Target frequency, per the comparison page [M]; see 2.6 for a conflicting page |
| Budget | Daily or lifetime budget, with Advantage+ campaign budget also available [M][A] | Chosen in Ads Manager to predict cost and results, but in the API cannot be set on the campaign or ad set; the budget comes from the reserved prediction [M] |
| Changes once running | No restriction appears on the pages found | Heavily restricted (2.4) |

#### Restrictions that apply to reservation targeting and placements
- Specific mobile operating-system versions cannot be targeted [M], and minimum iOS versions are not allowed in OS targeting [M].
- Friends of connections cannot be targeted [M].
- Website Custom Audiences, fan targeting and video-engagement exclusion targeting are not allowed on reservation ad sets [M].
- A reservation ad set can use a Custom Audience or Partner Categories, but not both [M].
- Facebook Marketplace needs the Facebook Feeds placement [M]; Instagram Explore needs Instagram Feed as well [M]; the Facebook Right Column cannot be combined with other placements [M].
- Audience Network cannot be the only placement and does not support every objective [M].
- For the Facebook Story placement the same documentation page says both that it requires Facebook Feeds or Instagram Stories alongside it and that reservation does not support it [M]. Treat Facebook Stories as unreliable for reservation until the setup screen confirms it.
- The reservation documentation allows Instagram stream, story, explore, explore_home and reels placements and Facebook feed and right column [M]. An advisor says a separate product, Reels Trending Ads, runs only on Instagram Reels; no official page found confirms this (see the hypotheses block).
- Instagram reservation campaigns are created the same way, with buying type RESERVED, and the estimate policies that apply to Facebook also apply to Instagram [M]. If the placements include Instagram the API wants destination_ids instead of destination_id [M]. Since the 29 May 2025 change (API v23.0), the Instagram destination returns ig_user_id and the old instagram_actor_id is no longer accepted [M].
- For in-stream video in a reservation with insertion-order buying the objective must be Video Views [M], and in-stream is available only for audiences in a listed set of countries [M].

#### Decision rule
1. Is the reachable audience large? Reservation predictions fail below minimum reach (typically 200,000 accounts, see 2.4) [M]. If the audience is smaller, use auction [I].
2. Do you need a stated reach and a known price before spending? If yes, and the audience is large enough, reservation fits [I]. An advisor adds that auction suits small audiences and testing [A].
3. Do you need to change targeting, budget or placements while running, or pause freely? Then auction, because a running reservation is nearly locked [M][I].
4. Do you need ad sequencing, or an exact frequency distribution reported before launch? Then reservation [M].
5. Do you need Messenger, WhatsApp or Audience Network on its own? Then auction [M].

#### Common mistakes
- Booking a reservation you may not run: the documentation says only to book what you intend to run and that reserved inventory is real [M].
- Expecting auction-style editing on a reservation (2.4).
- Assuming fixed CPM survives a pause; a pause beyond 30 minutes cancels the guarantee (2.3).

Sources: F3, F16, F42, F44–F47, F151, F57–F66, F71–F73, F79, F80, F87–F95, F102, F130, F131, F141, F142, F162, F163, F171, F210, F221, F25, F353, F354

### 2.3 Reservation terms and how a reservation is built

#### Terms
| Term | Plain meaning | Precise meaning |
|---|---|---|
| Inventory | The ad slots the platform has available | Reserving makes inventory unavailable to other advertisers until you cancel or it expires [M] |
| [**Prediction**](14-glossary.md#prediction) | A quote: the platform's forecast of what a given audience, schedule and budget will deliver | A request that returns reach, frequency distribution, spend per day and placement distribution [M]. In the API it has an ID and a status that must be polled with GET requests until it is no longer 2 [M] |
| Reserve | Turning a quote into a booking | The reach-frequency prediction action `reserve` reserves inventory using a previous prediction [M] |
| Accounts Center account | The unit in which reach is counted | The documentation states minimum reach and target audience in Accounts Center accounts [M]. No page found says how this relates to individual people |
| rf_spec | The country rule sheet | A field you read from the ad account; it gives the minimum campaign length in days (min_campaign_duration) and the minimum reach in accounts (min_reach_limits) for each supported country [M] |
| rf_prediction_id | The booking reference | The ID that must be put on the new ad set to attach the prediction to it [M] |
| destination_id | The page or profile being promoted | The ad set's promoted_object must match the prediction's destination_id [M] |
| Curve point | One point on the reach-versus-budget curve | To reserve at a specific point, reach, budget and impression must all be specified together [M] |
| Ad sequencing | Showing each person ads in a set order | Available only on reservation ad sets (buying type RESERVED with an rf_prediction_id) [M]; a non-empty creative sequence should have the same length as the prediction's frequency cap [M] |
| Blackout days | Dates the platform will not sell | Prediction status 14 means the ad set dates include blackout days [M] |

#### What is predicted and what is guaranteed
The prediction describes reach, frequency distribution, spend per day and placement distribution [M]. The documentation says Meta keeps the prediction-time values at reservation time as long as inventory changes stay within a reasonable threshold [M]. The guarantee therefore holds for an unchanged, continuously running ad set: pausing it for more than 30 minutes means Meta no longer guarantees the prediction, and a new prediction is needed to reactivate it [M]. An advisor answer says that editing targeting, placement or ad format after publishing needs a new quote, so the original reach, frequency and fixed CPM no longer apply [A]. Uploading or editing creative during an active campaign does not change predicted reach and frequency [M].

Predictions depend on creative quality. The platform uses the past creative quality of the Facebook Page linked to the ad account, measured from positive and negative feedback that ads received in the past 90 days [M]. A Page with poor recent feedback may therefore receive a weaker prediction [I].

You are charged for actual impressions delivered [M], and creating a reservation is an agreement to pay the proposed costs for the inventory you reserve [M]. What the platform does if delivery falls short of the prediction, beyond the "heavily under-delivered" restriction in 2.4, is not described on any page found.

#### Steps to build a reservation (API path)
No platform page found gives the Ads Manager click path for reservation, so the steps below follow the Marketing API reservation documentation.
1. Check eligibility: read CAN_USE_REACH_AND_FREQUENCY on the ad account [M]. Error 1487680 means the account lacks permission to use reservation ad sets [M].
2. Read the country limits with a GET call to rf_spec [M]. Only one country can be set at a time in the target specification [M].
3. Create the campaign with buying type RESERVED [M]. A Reach and Frequency video ad needs three actions: create a prediction, reserve it, assign it to the ad set [M].
4. Create the prediction. Default limits require a target audience of at least 300,000 Accounts Center accounts and a minimum reach of 200,000 [M]; the figure for your country comes from rf_spec [M]. The ad set's stop time must fall within 180 days of the prediction [M]. Dates must start at midnight and cover full days: status 12 flags a start time in the past, not at midnight, or not a full day [M].
5. Poll the prediction status until it is no longer 2 [M]. Status 3 means the audience is unreachable because reach or budget is too high [M].
6. Reserve the prediction. Reserving at a specific curve point needs reach, budget and impression together [M]. Sharing a previous prediction ID invalidates that earlier reservation so its inventory can be reused [M].
7. Create or update the ad set with rf_prediction_id. When assigning a prediction the ad set must not specify start time, end time, targeting, bid amount, optimisation goal or lifetime or daily budget, because these come from the prediction [M]. The Traffic objective and the post-engagement and link-click optimisations require a valid rf_prediction_id_to_share [M].
8. Attach at least one ad. After a successful reservation you have about one hour to assign an ad to an ad set [M], because the reserved inventory is held back from others [M]. The documentation says an ad set can be assigned without active ads but needs at least one active ad before it starts [M], while error 1487583 says an ad set with no ads cannot be assigned a prediction [M]; the likely difference is no ads versus no active ads [I]. For ad sets lasting 1 to 2 days the first ad is due within 6 hours or Meta deletes the reservation [M].
9. Make sure ads are approved before the start date (see 2.11). If sequencing is not needed, use two or more ads or variations in each ad set [M].

If an ad set already has a reservation, error 1487600 appears: detach it with a null value before assigning another [M]. Setting rf_prediction_id to 0 with a POST detaches the reservation, but only before the ad set becomes active [M].

#### Rate limit and API changes
Exceeding the hourly limit for reservation requests returns error 613, a rate limit error [M]. From 4 November 2026 (API v27.0; older versions about 90 days after v27.0 launches, date to be confirmed by Meta) the field meta_moment_maker_spec is deprecated for third-party apps on ad sets and reservation predictions, and product_type with ADS_BURST or ADS_SUPER_BURST replaces it [M]. The change notice calls this a reach product.

#### Common mistakes
- Not having an active ad before the start time: the reservation fails to deliver and is not charged [M], and a campaign with no uploaded ads cannot deliver as planned [M].
- Putting start or end dates or budget on the ad set when assigning the prediction [M].
- Setting a start time in the past [M].
- Leaving test reservations running: they reserve real inventory [M].

Sources: F3, F42, F43, F44, F45, F46, F47, F52, F53, F67, F68, F69, F74, F81, F83, F84, F85, F111–F116, F118–F124, F126–F130, F134, F143–F145, F148–F150, F153, F154, F205, F335, F360, F361

### 2.4 Reservation limits, changes and cancellation

#### Table of limits
| Limit | Value | Notes |
|---|---|---|
| Campaign length | At least 1 day and at most 90 days [M] | Per-country minimum length is in rf_spec min_campaign_duration [M] |
| Booking window | Stop time within 180 days of the prediction [M] | An advisor says up to 6 months ahead [A] |
| Minimum reach | 200,000 Accounts Center accounts by default [M]; a prediction fails if available reach is below the country minimum, usually 200,000, or if the account's own requirement is not met [M] | Per-country values in min_reach_limits [M] |
| Minimum target audience | 300,000 Accounts Center accounts by default [M] | Audience is who could be reached; reach is what is booked [I] |
| End time | After 6AM on the last day, in the ad account time zone [M] | |
| Start time | Cannot be in the past [M] | |
| Minimum budget | No figure found on any platform page | An advisor says no fixed dollar minimum is published and the minimum depends on the prediction [A] |
| Frequency cap | Cannot be longer than the number of days the campaign runs [M] | |
| Pause | More than 30 minutes loses the guarantee and requires a new prediction [M] | |
| Request rate | An hourly limit; error 613 on breach [M] | |
| Spending limit | If the account spend limit is reached during an active reservation campaign, the campaign stops serving [M] | The limit is found in Ads Manager under the All tools tab [M] |

#### What can be changed, and when
The documentation is not consistent about running campaigns. One statement says a running campaign cannot be edited or paused except to swap creatives, and another says it cannot be modified at all, including when created with an Insertion Order [M]. Elsewhere it says that after the start only the ad creative, budget or end date can be edited [M]. The safest reading is that creative can be changed, budget and end date only under the conditions in the table, and everything else is locked [I].

| Stage | What you can do |
|---|---|
| Before the campaign starts | Edit or pause it [M]; edit the ad creative [M]; detach the reservation by setting rf_prediction_id to 0 [M] |
| Running, normal | Edit creative, budget or end date [M]; budget must be higher than current spend, and budget or reach must be greater than current spend or delivered reach [M]; the schedule can be extended to 90 days [M] |
| Running, restricted | Cannot be edited or paused if heavily under-delivered, if it runs only one day, or if it ends within 24 hours [M]; also cannot be edited or paused if it has delivered less than 10% of its prediction [M] |
| Active reservation ad set | The reservation cannot be detached and most attributes cannot be changed [M]; ads in an ad set that uses sequencing cannot be paused, archived or deleted [M] |
| Started | Cannot be paused but can be deleted at any time [M] |

#### Cancellation
- Deleting a reservation campaign cancels it. Re-booking may give a new CPM and a new prediction [M].
- Cancelling releases the reserved inventory for other advertisers [M].
- If the start time passes with no active ads, delivery fails and you are not charged [M].
- Advisor answers say there is no cancellation fee, that you pay only for delivered impressions, and that a campaign, ad set or ad can be deleted at any time even after starting [A]. This is consistent with the official statement that reservation is charged on actual impressions delivered [M]. A Meta page also states that if the start time passes with no active ads in the ad set, the reservation fails to deliver and no charges apply, and that a started reservation campaign cannot be paused but can be deleted at any time [M] ([source](https://developers.facebook.com/documentation/ads-commerce/marketing-api/reservation.md)); no official page found says "no fee" in those words.
- One advisor answer says a started campaign cannot be paused and must be deleted to stop; another says it can be paused before the start but needs a new prediction after 30 minutes off [A]. The official pages agree that a started campaign cannot be paused [M].
- Worked example of cost on cancellation: at a fixed CPM of $8, a reservation deleted after 1,500,000 impressions have been delivered costs $8 × 1,500,000 ÷ 1,000 = $12,000 [I]. The $8 and the volume are illustrative.

#### Budget wording differs by surface
Ads Manager describes reservation cost and results as predicted from a campaign budget you choose. The API documentation says lifetime_budget and daily_budget cannot be set on a reservation campaign or ad set, because the budget comes from the reserved prediction [M]. The API also says a reservation campaign cannot have an impression limit, a frequency cap, an external bid or a pacing type set directly [M]; the frequency cap belongs to the prediction instead (2.6). An advisor says a reservation uses a lifetime budget as the maximum you pay [A].

#### Common mistakes
- Assuming budget can be reduced mid-run: it must stay above current spend [M].
- Trying to fix a creative problem by pausing: a started campaign cannot be paused [M].
- Changing creative or budget during a Brand Lift study; the platform says to keep both unchanged for the whole study (2.8) [M].

Sources: F3, F22, F48, F49, F54–F56, F74–F78, F86, F99, F112, F122–F125, F132, F136, F142–F147, F151–F153, F155–F160, F166, F168–F170, F204, F345

### 2.5 Frequency: what it is and why it matters

#### Definition and arithmetic
Frequency is the average number of times each reached person saw the ad: impressions ÷ reach [M]. It is an average, so it hides the spread: with a frequency of 3.0, some people may have seen the ad once and others ten times [I]. Reservation predictions publish the frequency distribution (the share of people at each exposure count) before purchase, which is the more informative view [M].

Worked example [I]: a campaign delivers 90,000 impressions to a 30,000-person audience, so frequency = 90,000 ÷ 30,000 = 3.0. If the audience were 90,000 people and the same impressions were spread evenly, frequency would be 1.0.

#### Why small audiences reach high frequency faster
The system keeps spending against whatever audience you define. When a given budget buys a fixed number of impressions, fewer eligible people means more impressions per person [I]. Worked example [I]: a budget buying 400,000 impressions a week gives frequency 400,000 ÷ 40,000 = 10 on a 40,000-person audience if everyone is reached, versus 400,000 ÷ 400,000 = 1 on a 400,000-person audience. Practitioner examples of the same effect are in the evidence block below.

#### Why it matters: audience fatigue
[**Audience fatigue**](14-glossary.md#audience-fatigue) is the decline in response when people have seen the same ad too often. The help pages say that if results drop as frequency rises, the target audience may be experiencing ad fatigue, and suggest considering a change of ad creative or targeting [M]. Reach campaigns carry the opposite risk: if frequency is too low the message may not register [I].

#### What the sources say about good ranges
The platform's own pages that were found give no recommended frequency number, and the vendor heuristics disagree with each other [P]. Reservation defaults to a cap of two impressions per person per seven days [M] (see 2.6). Practitioner and vendor ranges, all tagged [P], appear in the evidence block under "Frequency ranges and effects"; these come from blogs and agencies and are not Meta data. Short videos from creators [S] make bolder claims, listed in the hypotheses block.

#### Reading frequency in practice
- Frequency is shown in the Delivery columns (see 2.10). Because lifetime frequency keeps rising as a campaign runs, a practitioner suggests also checking a shorter window such as the last 7 or 14 days to see current exposure [P].
- Frequency is a diagnosis, not a decision. The platform's rule is to look for falling results alongside rising frequency [M].

#### Common mistakes
- Treating a frequency number from one campaign type as a universal threshold. Sources give different ranges for different goals (see evidence).
- Reading frequency without reach: the same frequency can mean 5,000 people or 5,000,000 people [I].

Sources: F11, F130, F186, F199, F206, F357, F369

### 2.6 Frequency caps and target frequency settings

#### The two controls
| | [**Frequency cap**](14-glossary.md#frequency-cap) | [**Target frequency**](14-glossary.md#target-frequency) |
|---|---|---|
| Plain meaning | A ceiling: nobody sees the ad more than this many times in a period [A] | An aim: the average number of times per week people see the ad [M] |
| Official description | The reservation help page says the cap defaults to two impressions every seven days per person and can be adjusted up or down [M] | Lets you set the average number of times per week people see your ads; recommended for campaigns of seven days or longer [M] |
| Default | Auction: the default frequency control is the cap [M]. Reservation: default of 2 impressions per 7 days [M] | Reservation: the comparison page says target frequency is the default frequency control [M] |
| Where it applies | Reach and ThruPlay goals; no minimum duration [A] | Awareness and Engagement with Reach or ThruPlay; at least 7 days [A] |
| Auction conditions | Set at campaign level when Advantage+ campaign budget is on, or at ad set level when it is off, but not both [A] | Reach or ThruPlay goal, lifetime budget, 7 to 90 days, no bid control, and not available with Advantage+ campaign budget [A] |
| Not available when | The goal is Ad recall lift, 2-second continuous video views or Post engagement (auction) [A] | Same unavailable goals [A] |

The sources disagree on the reservation default. The reach and frequency help page says reservation has a cap with a 2-per-7-days default [M], while the comparison page says reservation uses target frequency as default and auction uses the cap [M]; an advisor says Reach and Frequency was renamed Reservation with target frequency as the new default [A]. A possible reading is that older screens defaulted to the cap and newer ones to target frequency [I]; check the setup screen.

#### How they differ in behaviour
A cap of 2 per 7 days is a hard limit: no person gets a third impression in the week, so spending can run out of people and reach is bounded by audience size and the cap [I]. A target of 3 per week asks the system to concentrate impressions on fewer people until the average is near 3, so reach falls and depth rises [I]. The one published test of this (an agency case on a beta version) is in the evidence block: it saw average weekly frequency of 3x versus 1.7x and reach roughly halved [P].

Worked example of arithmetic [I]: an audience of 500,000 and a cap of 2 per week means at most 1,000,000 impressions per week with full reach; a target frequency of 3 on a budget of 1,200,000 impressions per week implies about 400,000 people reached at the average.

#### Rules for reservation caps
- The cap cannot be longer than the number of days the campaign runs [M].
- A non-empty creative sequence should have the same length as the prediction's frequency cap [M].
- The cap is part of the prediction in the API; the campaign itself cannot have a frequency cap set directly [M].

#### Frequency in auction (as of December 2026)
An advisor says there is no fixed maximum cap published, that the advertiser sets the impressions and days window, that 2 impressions every 5 days is a valid setting, and that a default of 2 per 7 days applies [A]. A practitioner restatement says caps and target frequency are available only in reservation campaigns [P]; that conflicts with both the official page naming the cap as the auction default and the advisor answers, so it is not relied on here.

#### What decision this drives
- Prefer a cap when the aim is reach and household penetration: the Hill's Pet agency says capping remains a strong default for maximum reach [P].
- Consider target frequency for newer products or time-sensitive messages where depth matters more than breadth [P].
- Set the control after choosing the buying type (2.2) and before reading prediction output.

#### Common mistakes
- Setting target frequency on a campaign shorter than 7 days [M].
- Combining target frequency with Advantage+ campaign budget in auction [A].
- Expecting both ad-set and campaign-level caps at once [A].

Sources: F20, F21, F24, F142, F164, F165, F172, F173, F204–F218, F221, F223, F225, F226, F228, F193, F298

### 2.7 ThruPlay and video views for awareness

#### What counts as a ThruPlay
[**ThruPlay**](14-glossary.md#thruplay) is a counted video view: someone watched at least a set number of seconds, or the near-whole video if it is shorter. The help pages offer two durations [M].

| Type | Counted when | Short videos | Billing |
|---|---|---|---|
| 15-second ThruPlay | Someone watches at least 15 seconds [M] | A video shorter than 15 seconds counts at 97% completion [M] | CPM or ThruPlay billing [M] |
| 6-second ThruPlay | Someone watches at least 6 seconds [M] | A video shorter than 6 seconds counts at 97% completion [M] | CPM billing only [M] |

"CPM billing" means you pay per 1,000 impressions even though the optimisation aims at ThruPlays; "ThruPlay billing" means you pay per ThruPlay (the API names the choice bidding_event IMPRESSIONS or THRUPLAY) [M]. The ThruPlay billing option cannot be used with the Instant Experience format [M].

Worked example [I]: at ThruPlay billing, 2,000 ThruPlays at $0.04 each costs $80. At CPM billing the same $80 buys 80 ÷ 5 × 1,000 = 16,000 impressions at a $5 CPM, and the number of ThruPlays depends on the share of those impressions that become ThruPlays.

#### Where and in what form
- ThruPlay is available in the Awareness and Engagement objectives for auction and reservation campaigns [M].
- Facebook placements: Feed, in-stream video, Stories, Marketplace, Facebook Business Explore, Reels and search results [M]. Instagram: Feed, Stories, Reels, Explore and search results [M]. Messenger: Stories [M]. WhatsApp: Status [M].
- Ad formats: single video and Instant Experience [M].
- With a video views objective, the ad set optimisation goal THRUPLAY is how to aim for the lowest cost per view [M], and ThruPlay ad sets have lower cost-per-view rates than Reach and Frequency video-view buying; the end date must be in the future [M]. With the VIDEO_VIEWS objective the ad gets video-view tracking specifications by default [M].
- The action_video_type breakdown accepts total, click_to_play or auto_play, which separates views a person started from views that started on their own [I]; the page lists only the three values [M].

#### Video events behind the numbers
The API defines the video events used for reporting and for video audiences. Each video audience rule needs an object_id such as a video ID and an event_name [M].

| Event | Counts |
|---|---|
| video_watched | At least 3 seconds in aggregate, or nearly the full length, whichever comes first [M] |
| video_view_10s | At least 10 seconds, same rule [M] |
| video_view_15s | At least 15 seconds, same rule; this is the basis of 15-second ThruPlay [M][I] |
| video_view_25_percent / 50 / 75 | Views reaching 25%, 50% or 75% of the length [M] |
| video_completed | Views reaching 95% of the length [M] |

An advisor lists three video engagement audiences as All video viewers (3 seconds), Engaged viewers (10 seconds) and Highly engaged viewers (50%); two answers disagree on what the second and third include, so verify in Ads Manager [A]. A video engagement audience can only be created with advertiser permission for the Page that holds the video, uses subtype ENGAGEMENT, and is built from rules [M]; backfill is supported only for views after 16 October 2015 [M].

#### Carousel and placement rules for video awareness ads
- Carousel ads cannot run on Facebook Stories [M].
- The child_attachments field must contain between 2 and 10 link objects [M]. A carousel mobile app ad needs at least 3 images, and non-app carousel ads need 2 [M].
- Creating a creative from an unpublished Page post is not available for video carousel ads [M]; a carousel can instead be created together with its unpublished Page post in one creative call [M].
- A video carousel child attachment can set a caption to customise the display URL on the end screen [M].
- Carousel preview images should be 1:1 and at least 458 × 458 px [M].
- With only the right-hand column placement, the ad group can use only a single-video or carousel format [M], yet another line says video cannot be used when right-hand column is the only placement [M]. The pages differ; avoid relying on the right column for video.
- The action_carousel_card_id and action_carousel_card_name breakdowns work only for carousel ads [M].
- Video call-to-action buttons are allowed only with a listed set of objectives (see 2.1) [M].

#### Benchmarks
Cost-per-ThruPlay and ThruPlay-rate benchmarks come from a vendor blog; they appear, with their limits, in the evidence block. The platform publishes no benchmark.

#### Common mistakes
- Treating 6-second and 15-second ThruPlay as interchangeable: 6-second is CPM only [M].
- Choosing ThruPlay billing with an Instant Experience [M].
- Using Facebook Stories for carousel ads [M].

Sources: F1, F2, F82, F139, F140, F234–F261, F313–F319, F349–F352

### 2.8 Ad recall lift and Brand Lift for awareness

Two different things carry the word "lift", and they differ in reliability. **[Ad recall lift](14-glossary.md#ad-recall-lift)** is a modelled estimate, shown in Ads Manager, of how many extra people remember seeing your ad. **[Brand Lift](14-glossary.md#brand-lift)** is a controlled survey experiment that measures the effect of your ads on brand metrics. The help pages say ad recall lift is only an estimate and may be imprecise, and that for an accurate measurement you should use a brand lift study [M].

#### Estimated ad recall lift and cost per ad recall lift
- Where it appears: in Ads Manager, view ad recall lift and cost per ad recall lift for an awareness campaign optimised for ad recall lift [M]. Cost per ad recall lift is available only for assets in the awareness and engagement objectives [M].
- Status: it is an estimated metric still in development [M].
- Formula: the help page gives cost per ad recall lift as total amount spent divided by ad recall lift rate [M]. An advisor describes the underlying metric as the difference between estimated recall among accounts that saw the ads and among those that did not, counted in people who are likely to remember within 2 days of seeing it [A]. The page wording and the advisor wording use different units (rate versus people); no page found reconciles them. Worked example treating the lift as a count of people [I]: $2,000 spent and an estimated 400 additional people recalling the ad gives $2,000 ÷ 400 = $5.00 per additional person recalling.
- Use: compare cost per ad recall lift across two creatives run at the same time to a broad audience, to see which may be more memorable [M]. An advisor says to compare only campaigns running at the same time with similar targeting [A].
- Frequency controls: an advisor says frequency controls are not available in auction when the goal is Ad recall lift [A]. See 2.6.
- API: since v19.0 (23 January 2024), the Ads Insights metrics estimated_ad_recall_rate_lower_bound and _upper_bound and estimated_ad_recallers_lower_bound and _upper_bound stopped being available on insights reads (v19.0 and later) [M]. Reporting systems built on those fields no longer receive them.

#### Brand Lift test: what it is and what it needs
A Brand Lift test polls people in a test group (who could see the ads) and a control group (who are held out) on topics such as ad recall, brand awareness and message association [M]. The platform selects a representative sample of eligible people and randomly splits it into test and holdout groups, then calculates the difference in performance between them as the lift [M]. A brand survey test is set up step by step alongside ongoing ads in the experiments tool and measures recall, perception and awareness [M].

Worked example [I]: if 40% of the control group recalls the brand and 46% of the test group does, the difference is 6 percentage points. The pages do not say whether lift is reported as points or as a relative percentage (here 15%).

Requirements and cautions from the help pages:
1. Eligibility depends on several factors and availability is not guaranteed [M].
2. A Brand Lift test can run on one specific campaign or on all your campaigns across Meta technologies [M]. It is suited to one campaign for one brand or product, and the platform advises against it if you have other active campaigns for the same brand or product [M].
3. Ad sets created for the test should fall either completely inside or completely outside the test dates; for a test from 8 June to 8 July, each ad set must sit wholly inside or wholly outside both dates [M].
4. Keep the creative and the budget unchanged for the whole length of the campaign [M]. That conflicts with the reservation habit of swapping creative or raising budget (2.4); a reservation under a lift test should be left alone [I].
5. A Meta account representative can give test requirements that depend on your audience locations [M]; a test set up through a representative is free to create, but the campaigns may have requirements [M].
Module 10 covers lift testing in general and module 24 gives Brand Lift minimums.

Practitioner findings from published lift studies are in the evidence block. What a Brand Lift result looks like on screen is not described in the pages found.

#### Common mistakes
- Reading estimated ad recall lift as proven recall: it is an estimate [M].
- Running a Brand Lift test while another campaign for the same brand is active [M].
- Changing the budget mid-test [M].

Sources: F8, F9, F160, F277–F293, F295–F298, F356

### 2.9 Awareness for events and reminders

Two awareness uses involve dates: promoting an event, and reminding people of an upcoming Instagram event. The facts support the setup below and say nothing about results or metrics specific to either.

#### Event ads
1. An event must be created before it can be promoted with an event ad [M].
2. An event ad can be created in Meta Ads Manager, or the event can be boosted directly from a Facebook Page [M].
3. Add a start date and an end date to the event where relevant [M].
Best practices for the event itself, from the help pages [M]:
- Do not use all capital letters or hard-to-read symbols in the name; keep it short, because long names can be cut off.
- Link the location to a Page or suggested location so nearby people can find the event through Discover events.
- State when and how often a recurring event takes place.
- Put details such as parking, age requirements, beneficiaries and related events in the Description, and schedules or line-ups in the Details section.
- Add keywords so people can find the event on Facebook.
- Add other Pages as co-hosts to spread awareness. The event then appears on each co-host Page's calendar, and any co-host can edit the event.

#### Instagram reminder ads
A reminder ad lets people sign up for a reminder about an Instagram upcoming event. Key facts [M]:
- It needs an Instagram upcoming event already created, through the Upcoming Event Management API or Ads Manager, and the ads_management permission.
- Supported objective and goal pairs:

| Campaign objective | Optimisation goals that support reminders |
|---|---|
| OUTCOME_ENGAGEMENT | REMINDERS_SET or THRUPLAY |
| OUTCOME_AWARENESS | THRUPLAY or REACH |
| OUTCOME_SALES | OFFSITE_CONVERSIONS |

- The ad set optimisation goal is required, and not every goal supports reminders [M].
- Placements: instagram_positions can be stream, story or reels [M].
- The creative's asset_feed_spec holds the ID of the upcoming event [M]. object_story_spec must specify a link value; to hide the link, use the dummy URL https://fb.com/, which does not appear on the ad [M].
- A creative may not work across objectives, so create separate creatives for each objective [M].
- If the ad set has an end date it must fall after the start date of the linked event [M]. The ad stops delivering after the event date has passed [M].

How to read results for a reminder (for example, the number of reminders set) is not described in the pages found.

Sources: F161, F233, F303–F312, F320–F332

### 2.10 Setup steps and columns

#### Steps: auction awareness campaign
No platform page found lists the exact Ads Manager screens, so the order below is built from the pages that exist.
1. In Ads Manager choose the Awareness objective, one of six simplified objectives [M].
2. Choose the performance goal: Reach, Ad recall lift or ThruPlay in either buying type; Impressions or 2-second continuous video view in auction [A].
3. Choose the buying type; auction is the alternative to reservation [A].
4. Set budget: daily or lifetime [A][M]. If you want target frequency, use a lifetime budget with a 7 to 90 day schedule and without Advantage+ campaign budget [A].
5. Set a frequency control (cap by default in auction) [M][A].
6. Choose placements. Awareness, Traffic and Engagement still allow manual placement selection; Sales, Leads and App do not [A].
7. Upload creative that meets the format rules in 2.7, and publish.

#### Steps: reservation awareness campaign
See 2.3 for the API path. In outline: confirm eligibility, choose the goal (Reach, Ad recall lift or ThruPlay [A]), build and reserve the prediction, set frequency control, upload approved ads before the start date, and attach them within the time limits in 2.3 and 2.11. Creating the campaign is an agreement to pay the proposed costs [M]. An advisor adds that a combined Awareness and Sales boost is set by choosing Awareness, then Combine awareness and sales in details; see the hypotheses block [A].

#### Columns to read results
Customising columns lets you view specific data to see whether campaigns help meet business goals [M].
1. Choose the Campaigns, Ad sets or Ads level, depending on what you want to change [M].
2. Open the Columns drop-down and select Customise columns [M]. The Performance category can be customised to include metrics such as results, reach, frequency and impressions [M]; the Engagement category can show Page post, messaging, media, clicks and awareness metrics [M].
3. Search for the metrics, pick them, and select Apply [M].
4. Save a preset; apply it later by selecting Columns and choosing it in Column presets [M].

| To see | Do this |
|---|---|
| Reach and frequency | Columns, then Delivery [M] |
| Video metrics (if you used video) | Columns, then Video engagement [M] |
| Ad recall lift and cost per ad recall lift | Available for an awareness campaign optimised for ad recall lift; add through Customise columns [M] |
| Account spending limit | All tools tab in Ads Manager [M] |

Creative labels. A vendor describes the Creative Fatigue label as flagging an ad whose cost per result has reached at least twice its historical level, and Creative Limited as flagging a rise that is still under twice [P]. A Meta page states that the Delivery column shows Creative limited when cost per result is above that of past ads but less than twice as much, and Creative fatigue when it is twice as much or more [M] ([source](https://www.facebook.com/business/help/1346816142327858)).

Sources: F6, F7, F19, F26, F29, F31, F32, F162, F164, F171, F172, F210, F212, F282, F283, F335–F347, F339

### 2.11 Meta's recommendations and practitioner guidance

#### What Meta's own pages say
The platform's pages give these recommendations and requirements for awareness, particularly reservation [M]:
1. Upload ads and creative to the campaign before its start date, and have the creative approved before the start date.
2. Make sure creative is relevant to the target audience.
3. Remember that predictions depend on past creative quality from the linked Page, using the past 90 days of feedback.
4. Use two or more ads or variations in each reservation ad set when sequencing is not a concern.
5. If results fall as frequency rises, consider changing creative or targeting.
6. Use target frequency for campaigns of seven days or longer.
7. Keep creative and budget unchanged during a Brand Lift campaign.
8. Compare cost per ad recall lift across creatives run at the same time to a broad audience.
9. Book only reservations you intend to run; during testing keep them as small and short as possible and cancel them, because they reserve real inventory.
10. Add reservation placements with their dependencies, for example Audience Network cannot be the only placement and needs Facebook Feed or Instagram Feed.
11. Pair the Awareness objective with reservation buying for the greatest reach optimisation Meta offers.

#### Practitioner guidance and advisor suggestions
Practitioner guidance is tagged [P] and appears in the evidence block; creator-video claims are tagged [S] and advisor answers [A] in the hypotheses block. The short-form video lift claim is in the evidence block under "Short-form video and lift claims", where its caveats are given: Meta-reported, no sample or period given, not independently verified.

Sources: F15, F50, F85, F148, F160, F209, F278, F353, F357–F362

### 2.12 Troubleshooting reservation and awareness delivery

This section helps you work out why an awareness campaign, or a reservation, is not delivering the way you expected. Two buying methods are involved. **Auction buying** means your ads compete with other advertisers' ads in a live auction each time a person could see one. **Reservation buying** (called reach and frequency buying until October 2023) means you book a fixed amount of reach in advance at a price per 1,000 impressions. See [**reservation**](14-glossary.md#reservation) and [**auction buying**](14-glossary.md#auction-buying) for the full definitions. The two fail in different ways, so the first job is to know which method the campaign uses. For general delivery diagnostics that apply to every objective (learning, budget, bids, audience size), see module 11.

#### Step 0: what to check first

Work through these in order. Each one is cheap to check and each one stops delivery completely when it fails.

1. **Is the ad account active?** If the ad account is inactive, a campaign cannot begin delivering on time, and the help pages tell you to confirm the account you advertise from is active. [M]
2. **Is the account spending limit reached?** The limit is found in the Billing area, under the Accounts tab, in the field called Account spending limit. To resume delivery, raise or reset it and select Save. [M]
3. **Do the ads meet Meta Advertising Standards?** Ads that do not meet the standards are not delivered. [M]
4. **Is the ad set end time valid?** For reservation ad sets, the end time must lie in the future, within 90 days of the start time, and after 6 AM. [M] Example: an ad set that starts on 1 March can end no later than 30 May, because 1 March plus 90 days is 30 May. [I]
5. **Was the first ad created in time?** If an ad set with no active ads is activated, the first ad must be created within 24 hours when the ad set lasts 3 to 30 days. [M]
6. **Only then** look at the reservation mechanics below.

Sources: F391, F429, F431, F450, F453–F456

#### Why a reservation can still under-deliver

A reservation gives you predictable reach, but the help pages state that delivery is not guaranteed at 100%. [M] This surprises people who think "reserved" means "guaranteed". The reason is that the system books the plan against a forecast of how many people want to see the ad. If fewer people want to see it than expected, delivering the full amount becomes too expensive, so it is not delivered in full. [M] Because you pay only for impressions actually delivered (an assistant-sourced statement that agrees with the help pages' predictability point), a shortfall shows up as fewer impressions billed, not as a refund claim. [A]

Three reservation rules also shape what you can fix:

- Reservation ad sets support Standard and Scheduled Ads Pacing (how the system spreads delivery over time) but not accelerated delivery. So you cannot "speed up" a lagging reservation with a faster pacing setting. [M]
- Reservation supports sequenced or scheduled delivery, which sets the order or dates on which people see ads. [M] In an ad sequence, an ad is delivered only after all preceding ads in the sequence have been delivered. [M] If the first ad in a sequence under-delivers, every later ad in that sequence waits behind it. [I]
- Auction, by contrast, supports only standard delivery, and Meta automatically tries to identify the highest-performing ad to serve most. [M] A reservation likewise tries to deliver the better-performing version when one ad variation underperforms. [M]

Sources: F389–F390, F392–F393, F395, F432, F451–F452

#### Prediction status 20 and the frequency cap

A **[prediction](14-glossary.md#prediction)** is the forecast the reservation tool shows before you book: how many people it expects to reach and at what frequency. The API documentation for reservations lists numeric prediction statuses. Status 20 means the frequency cap is too low for blended delivery. [M] A **[frequency cap](14-glossary.md#frequency-cap)** is a limit on how often the same person may see your ad in a period. If the cap is set lower than the forecast needs in order to deliver the planned impressions, the system cannot fit the booked volume under it and flags the plan. The pages found do not explain what "blended delivery" means in detail, and no page found gives the other status numbers in this section's material. The practical reading is: raise the cap, or lower the impressions or reach you asked for. [I]

Worked example: you ask for 1,000,000 impressions to a reachable audience that the forecast puts at 400,000 people, with a cap of 2 impressions per person in the period. The most the cap can allow is 400,000 × 2 = 800,000 impressions, which is below 1,000,000, so the plan cannot fill. Raising the cap to 3 allows 1,200,000. [I] The 400,000 figure is invented to show the arithmetic; real predictions come from the tool.

Sources: F388

#### Symptom, likely cause, fix

| Symptom | Likely cause | Fix |
|---|---|---|
| Campaign never starts delivering, or starts late | Ad account inactive | Check the account is active, then restart. [M] |
| Delivery stopped part-way and spend is flat | Account spending limit reached | Raise or reset the limit in Billing, Accounts tab, then Save. [M] |
| Ads show as not delivering from the first day | Ads breach Advertising Standards | Fix or replace the ad; non-compliant ads are not delivered. [M] |
| Reservation delivers less than booked | Fewer people want to see the ad than forecast, so full delivery is too costly | Accept partial delivery (you pay for what is delivered), or rebook with a revised plan. [M] |
| Prediction shows status 20 | Frequency cap too low for blended delivery | Raise the cap or reduce the plan. [M][I] |
| Reservation cannot be sped up | Accelerated delivery is not supported | Use Standard or Scheduled pacing, or change the dates. [M] |
| End time rejected | Not in the future, over 90 days from start, or before 6 AM | Set an end time that meets all three rules. [M] |
| Ad set activated but nothing runs | No active ad within 24 hours (3 to 30 day ad sets) | Create the first ad inside that window. [M] |
| Later ads in a sequence never appear | Earlier ads in the sequence have not finished delivering | Fix the first ad's delivery, or drop the sequence. [M][I] |
| Auction ad set shows one ad taking most delivery | System favours the highest-performing ad under standard delivery | Expected behaviour; test creatives in separate ad sets if you need an even split. [M][I] |

Sources: F388–F389, F391, F393, F429, F431–F432, F450–F456

#### Reach numbers are sampled

When you compare reservation results with what you booked, remember that **[reach](14-glossary.md#reach)** (the number of distinct people who saw the ad at least once) is calculated using sampled data. [M] Small gaps between the predicted and reported reach can therefore be sampling and not a delivery fault. Treat gaps of a few percent with caution before changing anything. [I]

Sources: F449

#### Awareness campaigns that look healthy but skew to familiar people

An awareness campaign can deliver in full and still reach the wrong people. The evidence block below shows an agency finding that ad recall and ThruPlay goals tend to reach people who already know the brand. If your goal is new customers, check the audience mix and not only the delivery total. [I]

Sources: F402

#### Account-level blocks that also stop delivery

A disabled account stops all delivery, including awareness campaigns. The platform's own pages in this material only cover the active-account and spending-limit checks above; the appeal process itself is described only by practitioners (see the evidence block).

## 3. Practitioner evidence

#### Which goal and creative style lift brand metrics (sections 2.1, 2.8)
One agency analysed 46 Meta brand lift studies covering 225 UK campaigns across 10 brands and used a Random Forest regression (a statistical model that tries to isolate one factor while holding others constant) to separate the effect of goal and creative type. The date is not given. It is observational account data, not a controlled test of the choices themselves.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Brainlabs (agency), date not given [P] | Reach campaigns reached audiences where 69% of the control group knew the brand, versus 82% for other goals. The author concludes the Reach goal is ideal for new customer acquisition | 46 studies, 225 UK campaigns, 10 brands; control-group brand awareness | Brand Lift measures the test-versus-control gap, so a lower control baseline means the audience knew the brand less well [I]. The conclusion is the author's opinion |
| Brainlabs [P] | View Content goal gave 8.0% product purchase intent lift versus a 4.2% average across goals | Same studies; purchase intent | No official page found makes goal-level lift claims |
| Brainlabs [P] | Hi-Fi brand and Product creatives delivered to net-new or reach audiences gave 8% and 7.5% brand awareness lift, versus no detectable lift | Same studies; net-new or reach audiences | No official equivalent |
| Brainlabs [P] | Lo-Fi native creative gave 6% product purchase intent lift versus 4% average; View Content with Lo-Fi native gave 9.7% versus 8% for View Content | Same studies; purchase intent | No official equivalent |
| Brainlabs [P] | Product-focused ads gave 3.9% product consideration lift versus 2.6%, and 6.2% brand consideration lift versus 5.2% | Same studies; consideration | No official equivalent |
| Brainlabs [P] | The strongest ad recall gains came from campaigns delivering two exposures every seven days | Same studies; ad recall | Matches the reservation default of two impressions per seven days [M] but the pages do not link the two |

Sources: F35–F40, F206, F300, F374–F376

#### Reservation versus auction in practice (sections 2.2, 2.4)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Lebesgue (vendor), 2025-06-23 [P] | Reach and frequency buying lets advertisers book placements in advance with fixed costs and predictable delivery; changes after booking may be limited | Describes reach and frequency versus auction | Agrees with the official fixed-CPM and edit-lock rules [M] |
| Lebesgue, 2025-06-23 [P] | Reach and frequency CPM can be 4-5 times higher than regular campaigns, with a US average CPM around $15 that can exceed $100 | Opinion; no test or account data; US | The platform publishes no comparative CPM |
| Lebesgue, 2025-06-23 [P] | For an eCommerce store the author recommends the Sales (Conversions) objective when setting up a reach and frequency campaign; reach and frequency may not suit smaller eCommerce businesses | Opinion; eCommerce | Reservation is documented for the Awareness and Engagement objectives with Reach, Ad recall lift or ThruPlay [A]; the Sales recommendation is not supported by any official page found |
| GrowthSpree (B2B SaaS vendor) [P] | Frequency caps and reach-and-frequency buying are recommended mainly for awareness campaigns, where controlling exposure is the goal | Opinion | Consistent with the official purpose of reservation [M] |
| 1ClickReport (vendor), no date [P] | After the Andromeda update, ThruPlay events are weighted more heavily in the auction than in 2023-2024 | Opinion; no source or test | Not covered by any official page found |
| 1ClickReport, 2026 [P] | ThruPlay optimisation is advised when launching a new pixel, when conversions are below 50 per week per ad set, for awareness campaigns, or to seed a remarketing audience | Opinion; no sample | Not covered by official pages found |

Sources: F23, F34, F104–F110

#### Frequency ranges and effects (section 2.5)
No Meta figure exists for a good frequency. Two vendor heuristics for cold top-of-funnel campaigns illustrate the spread: Atria (2024) flags frequency above 2.5 to 3.0, while GrowthSpree sees the first fatigue signal at 2.5 to 3.5 in week 2 [P]. All numbers below are from blogs or agencies, not from Meta.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Cropink (vendor), 2026-06-02, quoting Meta research [P] | Ad recall levels off at about one impression per week; purchase intent keeps rising past 1 per week and slows near 1.5 per week | Meta experiment as summarised by the author; sample and period not given | No official Meta page found states this |
| Cropink quoting AdEspresso [P] | Once frequency exceeds 4, CTR falls by up to 23.34% and CPC rises by 68.02%; at frequency 9 CTR is down nearly 50% and CPC up 161.15% | Third-party figures; no sample or period | The platform only says fatigue is possible when results fall as frequency rises [M] |
| Jason Gan (Tribeup) via Cropink, 2026-06-02 [P] | Keep frequency below 2 over 7 days for top of funnel; for retargeting use 3 to 8 over seven days depending on journey and product | Opinion; author notes no fixed benchmark | None official |
| Flighted (agency), 2026-06-16 [P] | One unnamed analysis found CPA more than doubled when frequency rose from 1.5 to 5.2. Many advertisers see diminishing returns above 3 to 4 impressions per week for prospecting. Starting caps of 1 to 2 per week for prospecting. B2B SaaS uses lower caps (1 to 2) than consumer brands (3 to 5) | B2B SaaS; no data | None official |
| GrowthSpree (vendor) [P] | Awareness frequency about 1 to 3 per week; SaaS cold prospecting about 3.5 to 5.0; small warm retargeting about 5 to 8. Treat frequency above about 3 to 4 with falling CTR and rising CPM and cost per result as fatigue | Directional; not Meta data | None official |
| GrowthSpree [P] | For cold lead-gen, cost per lead typically rises 20 to 30 percent by weekly frequency 3, with a ceiling of about 2.0 to 3.0. In a cold prospecting arc, week 2 at about 2.5 to 3.5 gives the first signal (CTR down 10 to 15 percent, CPM up 5 to 10 percent); by week 4, overshooting the threshold by 20 to 40 percent leaves CTR roughly halved and CPM about 30 percent above baseline | Practitioner observation; B2B SaaS cold | None official |
| GrowthSpree [P] | Advises against a hard cap on performance campaigns because a cap can throttle delivery; use creative refresh and audience size | Opinion | Meta documents caps as a control, not their effect on delivery [M] |

Sources: F33, F41, F189–F192, F194, F197–F201, F222, F230–F232

#### Audience size and monitoring (section 2.5)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Flighted, 2026-06-16 [P] | A 30,000-person audience with a $5,000 weekly budget reaches high frequency much faster than a 300,000-person audience at the same spend | Illustrative; no account data | Same mechanism as the arithmetic in 2.5 [I] |
| GrowthSpree [P] | A prospecting audience of about 200,000 to 500,000 can absorb real budget; a 5,000-person named-account list saturates almost immediately | Directional; no dataset | Reservation requires at least 200,000 reach [M] |
| Flighted, 2026-06-16 [P] | Check frequency daily for audiences under 100,000; review caps every 2 weeks; treat a first-time impression ratio below 50% as saturation or too loose a cap; manage frequency proactively under 100,000 | Opinion | The first-time impression ratio is not defined on any official page found |
| Cropink, 2026-06-02 [P] | Check frequency over the last 7 or 14 days, not the campaign lifetime | Opinion | None official |

Sources: F184, F185, F195, F196, F369, F377, F378

#### Target frequency versus frequency cap, a case study (section 2.6)
Trevant (agency) ran a 16-day A/B split for Hill's Pet Nutrition (CPG pet food; region not stated) in 2024, comparing a frequency cap with Meta's Target Frequency while it was a beta. Both cells had the same targeting, flighting and budget; the Target Frequency cell used 3x per 7 days. There was no holdout group, so the test shows delivery differences and cannot show incremental effect.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Trevant, 2024-07-17 [P] | Target Frequency gave 3x average weekly frequency versus 1.7x for the cap, and 4x on a measure the source calls single average weekly frequency versus 2.3x | One test; 16 days | Official page: target frequency is an average per week [M] |
| Trevant [P] | Target Frequency raised CPM by 11% and lowered reach by 49%: the cap reached 11.9 million users, Target Frequency 6.1 million | Same test | Check: 6.1 ÷ 11.9 = 0.51, a 49% fall, consistent [I] |
| Trevant [P] | Target Frequency gave an 11% higher video completion rate and a 35% higher estimated ad recall rate | Same test; ad recall is an estimate | Estimated recall is only an estimate [M] |
| Trevant [P] | Recommends Target Frequency for newer products or time-sensitive messages; capping is a strong default for maximum reach. Would test a lower setting, such as 2x per 7 days or 3x per 10 days (untested) | Opinion from one test | None official |

Sources: F182, F193, F224–F229, F299

#### ThruPlay benchmarks (section 2.7)
These come from one vendor blog (1ClickReport, 2026) that shows no method or sample. "ThruPlay rate" is not defined in the source; it is most likely ThruPlays as a share of impressions or video plays [I].

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| 1ClickReport, 2026 [P] | Cost per ThruPlay: awareness $0.02-$0.06; e-commerce $0.05-$0.15; B2B $0.10-$0.30; SaaS $0.10-$0.25; DTC $0.04-$0.12; local services $0.06-$0.18 | Vendor-reported; global | The platform publishes no benchmark |
| 1ClickReport [P] | Healthy ThruPlay rate: e-commerce 22-28%; SaaS 15-22%; DTC 25-32%; B2B 12-20%; local services 18-25%. General: 15% to 30% healthy, below 15% suggests a failing hook; above 30% means scale. Top DTC UGC videos reach 35-45%, polished agency ads 12-18% | Opinion; no sample | None official |
| 1ClickReport [P] | Sweet spot: cost within range plus rate above 20%; low cost with low rate usually means cheap, low-intent viewers; ThruPlay rate predicts CTR, CPC and ROAS more strongly than cost per ThruPlay | Opinion | None official |
| 1ClickReport [P] | Hard-coded captions lift ThruPlay rates 12-25% (80% of feed video watched without sound); Advantage+ creative features lower cost per ThruPlay 8-15%; Reels give lower cost but a lower rate | Opinion; no test | None official |
| 1ClickReport [P] | A cost per ThruPlay more than 50% outside range signals a structural problem; sudden rises are blamed on creative fatigue above frequency 3.0, seasonal auction spikes or saturation; refreshing creative first solves 70% of cases | Opinion; no source for the 70% | Meta suggests changing creative or targeting when results fall as frequency rises [M] |

Sources: F262–F276, F370–F373

#### Creative refresh timing (section 2.11)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Cropink, 2026-06-02 [P] | If frequency rises and CTR drops, refresh creative before changing targeting or budget | Opinion | Compatible with the official suggestion to change creative or targeting [M] |
| Flighted, 2026-06-16 [P] | Refresh creative every 2 to 3 weeks on a schedule | Active campaigns; no data | None official |
| GrowthSpree [P] | The fatigue window shrank from about 4 to 6 weeks in 2024 to about 2 to 3 weeks in 2026; refresh every 3 to 6 weeks for broad SaaS and lead-gen prospecting, every 1 to 2 weeks for a small named-account audience | Opinion; directional | None official |
| Flighted, 2026-06-16 [P] | Exclude users who completed the conversion event in the past 30 to 90 days using a CRM list upload | Agency advice | Not covered by official pages found here |
| Vendor description of Ads Manager labels [P] | Creative Fatigue means cost per result at least twice its historical level; Creative Limited means a rise below twice | A Meta page states the same thresholds: Creative limited when cost per result is above past ads but under twice as much, Creative fatigue at twice or more [M] ([source](https://www.facebook.com/business/help/1346816142327858)) | Checked against the Meta page named in the previous cell |

Sources: F181, F183, F333, F346, F347, F379, F380

#### Short-form video and lift claims (section 2.11)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Influencers-Time (trade press) [P] | Meta is citing an 18 percent brand awareness lift for short-form video ads versus static and longer creative, from data it gave advertisers and agencies | Aggregated Meta brand lift data; no sample size or period given; Meta-reported, not independently verified | No official page found states this |
| Influencers-Time [P] | Suggests shifting 10 to 15 percent of static or long-form budget into short form for one full quarter while measuring brand lift independently; calls a $50,000 incremental brand lift study cheap insurance before a large budget decision | Trade-article advice, not a tested result; cost figure not sourced; aimed at mid to large advertisers | The official page says a Brand Lift test set up through a Meta representative is free to create [M]; the source does not say what its $50,000 covers |

Sources: F301, F381, F382, F293

#### Account disabled or restricted

Practitioner advice on disabled ad accounts comes from one vendor page, with no sample size and no date. It agrees with the platform on the main points but adds time frames the platform pages do not give.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Cropink (vendor, undated) | A disabled account can be appealed only within 180 days before it becomes permanent. [P] | Quotes the platform; no region given | Supports the idea of a limited appeal window; no platform page in this material gives the 180 days. |
| Cropink (vendor, undated) | Disabled-account reviews typically take about 48 hours; follow up with support if there is no reply. [P] | Opinion; no sample | Not covered by any platform page in this material. |
| Cropink (vendor, undated) | After a disable over an unpaid balance, ads resume once the balance is paid. [P] | Payment-related disables only | Consistent with the spending-limit and active-account checks above, which are about money and account status. |
| Cropink (vendor, undated) | Keep the appeal message under 1,000 characters. [P] | Describes the Ads Manager support chat | Not covered by official pages here. |
| Cropink (vendor, undated) | A restriction review can be requested only a limited number of times, and a reviewed appeal is final. [P] | No number given | Consistent with a limited-appeals rule; the number is not stated. |
| Cropink (vendor, undated) | A non-compliance finding can disable the whole ad account, not only the flagged ad. [P] | Observation, no sample | Official pages say non-compliant ads are not delivered; they do not say the whole account is disabled. |
| Cropink (vendor, undated) | Raise spend in small steps to avoid flags. [P] | No figure given | No official page found says this. |

Sources: F397–F401, F461–F462

#### Audience skew in awareness goals

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Brainlabs (agency, undated) | Ad recall and ThruPlay campaigns skewed to people already familiar with the brand: 73% of Facebook delivery versus 65% for other goals. [P] | UK; 46 brand lift studies, 225 campaigns, 10 brands | No platform page in this material says this; it is one agency's account data. |

Sources: F402

#### Frequency caps in practice

Under the platform's rules, reservation uses target frequency by default, while an auction ad set uses a frequency cap. [M] The agency source below describes the cap steps in the auction case.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Flighted (agency, 16 June 2026) | Set a frequency cap at ad set level under Optimization & Delivery with the Reach option; start prospecting at 1 impression every 7 days. [P] | B2B prospecting; interface may have changed since the article | Both are true under different conditions: reach and frequency buying was renamed reservation in October 2023 and uses target frequency by default; auction ad sets use a frequency cap, set with the Reach goal. The 1-per-7-days figure is an agency starting point, not a platform rule. |
| Flighted (agency, 16 June 2026) | Example: prospecting capped at 1 impression per 7 days, retargeting at 1 impression per 2 days, both at ad set level. [P] | Illustration, no test data | Not a platform setting recommendation. |
| Flighted (agency, 16 June 2026) | B2B software sales cycles run from 2 weeks to 6 months. [P] | General claim, no source | Context only. |
| Flighted (agency, 16 June 2026) | 6 in 10 B2B buyers are less likely to buy from brands that show repetitive ads. [P] | Source not named | Unverified. |
| Cropink (vendor, 2 June 2026) | Build exclusion audiences of converted users from website data, customer lists or CRM and set them at ad set level. [P] | No sample | Supports reducing wasted repeats; no official page here describes this exact setup. |
| Unnamed vendor (undated) | Showing the same ad five or more times a week can cut its conversion rate by about 30 percent. [P] | Unverified vendor data | Not confirmed by any platform page found. |

Sources: F403, F463, F467–F470

#### Video opening tests

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| 1ClickReport (vendor, 2026) | Test five versions of the opening 3 seconds as separate ads in one ad set; one version reportedly did 2 to 3 times better within 48 to 72 hours. [P] | No sample or account count | Not covered by any platform page found. |

Sources: F465

## 4. Field hypotheses (untested)

#### Creator-video claims to test [S]
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "How to Drive More Incremental Reach on Meta", summarised by NotebookLM [S] | Showing ads 32 times a month for 12 months to non-buyers gives no incremental reach | Compare unique reach and first-time impression ratio across a long-running audience for two equal budgets | No platform page found |
| Same video [S] | When spend is scaled up, frequency rises and the first-time impression ratio falls sharply | Raise budget in steps in a reservation or auction ad set and record frequency and reach each week | Consistent with the frequency formula [M] |
| Same video [S] | Retargeting campaigns on bottom-of-funnel assets can reach a frequency of 75 within five minutes | Check frequency on a small retargeting ad set at 5-minute and 1-hour windows | No platform page found |
| Same video, quoting Meta lift studies [S] | 63% of people reached by partnership ads never saw normal ads, with 45% lower incremental purchase cost | Run a Brand Lift or conversion lift test comparing partnership ads with standard ads | Cited by the video; not verified by the platform |
| Same video, quoting Meta fatigue studies [S] | Conversion likelihood drops by 45% by the fourth exposure to the same creative | Compare conversion rate by exposure number using a reservation distribution | Not verified by the platform |
| Video on Audience Network [S] | Excluding third-party game apps lowers low-quality traffic and raises qualified leads (own test); excluding Audience Network can raise cost of reach and CPM in some cases; Audience Network reach is only worth keeping for limited retargeting audiences | A/B placements with and without Audience Network, same budget | Official pages say reservation can add Audience Network only with Feed [M] |
| Video "Kickstarter - Prelaunch" [S] | Reaching 1,000 followers saturates audience on Facebook and raises cost per follower by 50 to 100%; retargeting 3-second viewers to create a real-time lookalike halves follower cost; retargeting ad sets can use the "further limit the reach of your ads" setting | Track cost per follower before and after 1,000; test 3-second viewer retargeting | The 3-second audience exists as All video viewers [A]; the setting is cited by the video |

Sources: F137, F138, F202, F203, F260, F302, F348, F353, F383–F387

#### AI-assistant answers to check in Ads Manager [A]
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Meta AI advisor [A] | Goals: Maximise impressions (repeat views allowed), 2-second continuous video view; auction and reservation both offer Reach, Ad recall lift and ThruPlay, only auction also offers Impressions and 2-second view | Open the Awareness setup under each buying type and list the goals shown | No official page found lists goals |
| Meta AI advisor [A] | Reservation requires the Awareness or Engagement goal with Reach, Ad recall lift or ThruPlay, a lifetime budget, and is open to all advertisers without a rep; Link click, Impressions and Post engagement are no longer available | Attempt to create a reservation in an eligible account and note the goal list | Official page: only certain accounts qualify [M] |
| Meta AI advisor [A] | Reels Trending Ads must use reservation with Awareness, run only on Instagram Reels with video, need a Meta sales rep, have a 7-day minimum and up to 180 days advance booking, default to Limited inventory, and need at least one video creative within 24 hours of launch; a $200,000 to $250,000 budget is recommended for 2-3 weeks (a recommendation, not a stated rule); standard reservation does not include the trending Reels slot | Ask a Meta representative for the product terms in writing | No official page found describes this product; the official reservation doc lists Reels among normal reservation placements [M] |
| Meta AI advisor [A] | Reservation is for reaching more than 200,000 accounts with predictable reach, planned up to 6 months ahead; auction suits small audiences and testing | Compare with rf_spec limits for your country | Official minimum reach is 200,000 by default [M] |
| Meta AI advisor [A] | Cap defaults: 2 impressions per 7 days; no published maximum; 2 per 5 days is valid; target frequency of 1 per 7 days over 6 weeks gives even distribution; frequency controls are unavailable in auction for Ad recall lift, 2-second views or Post engagement | Try each setting in an auction ad set | The default matches the official reservation default [M] |
| Meta AI advisor [A] | Estimated ad recall lift counts people likely to remember within 2 days; a reservation that is edited after publishing needs a new quote; reservation shows "not enough people in your audience" if the audience is too small | Create a reservation with a deliberately small audience | Official: prediction fails below minimum reach [M] |
| Meta AI advisor [A] | Combined Awareness and Sales boost: choose Awareness, select Combine awareness and sales, add both kinds of ads; no minimum budget; it optimises for lower-funnel cost per result and not for reach; Advantage+ campaign budget auto-splits spend toward the cheapest conversions. Example plan: a small Awareness video boost to build 3-second viewers, then a Sales boost to retarget them | Run a boost with both goals and read the budget split by day | No official page found describes the combined boost |
| Meta AI advisor [A] | Upper-funnel boosts can build an audience of video viewers, profile visitors or people who engaged; for the lower funnel, the Sales goal with Advantage+ audience, placements and budget; Advantage+ sales campaigns had 9% lower cost per conversion than constrained campaigns (no source given) | Treat the 9% figure as unverified until a source is found | No source given |
| Meta AI advisor [A] | Best practices for Advantage+ sales boosts: connect first-party data, provide diverse creative, build audience segments | Not testable here | None official |

Sources: F17–F28, F30, F96, F100, F102, F103, F132–F135, F164, F165, F167, F172–F180, F187, F188, F219, F220, F295–F298, F364–F368

#### Reservation delivery claims from an AI assistant

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Meta AI advisor answer on reservation buying | Reservation gives a fixed price per 1,000 impressions and a prediction of delivery outcomes before booking. [A] | Compare the price and the prediction shown in the booking screen with the invoice after the campaign. | Partly supported: the help pages describe predictable reach, but no platform page found in this material states a fixed price per 1,000 impressions. |
| Meta AI advisor answer on reservation buying | For reservation, bid strategy and delivery type are fixed, and Meta bids and paces delivery. [A] | Open a reservation ad set and check whether the bid strategy and delivery type fields can be edited. | No platform page found states this. It fits the pages' point that only Standard and Scheduled pacing are available. |

Sources: F394, F396

## 5. What is not known

- No platform page found states a minimum reservation budget in currency; an advisor says none is published and that the minimum depends on the prediction.
- The reservation pages disagree on how much can be changed on a running campaign: one statement allows only creative swaps, another allows creative, budget or end date, and a third says nothing can be modified. A Meta reservation page states that once the campaign has started you can edit only the ad creative, the budget or extend the end date [M] ([source](https://developers.facebook.com/documentation/ads-commerce/marketing-api/reservation.md)); the other two statements are not resolved.
- The reach and frequency help page says the reservation frequency cap defaults to 2 per 7 days, while the comparison page says reservation uses target frequency as its default frequency control.
- The help page allows multi-country reservation targeting while the Marketing API doc says only one country can be set at a time.
- The Marketing API reservation doc both says Facebook Stories requires another placement and that reservation does not support it.
- The video ads guide says that with right-hand column as the only placement the ad group can use only single-video or carousel formats, and also that the video format cannot be used there.
- The platform's eligibility rule for reservation is a per-account parameter, while an advisor says it is available to all advertisers; the real rule is not published in the pages found.
- Whether Reels Trending Ads is a separate product with its own terms, and what its minimum budget is, is unconfirmed; an advisor answer is the only source.
- The meaning of an Accounts Center account relative to a person, and whether reach is de-duplicated across the Meta apps, is not stated.
- What happens if a reservation under-delivers beyond the restrictions listed, and any make-good or refund, is not described.
- The unit of cost per ad recall lift (rate versus people), and the exact definition of ad recall lift as a calculation, are not published; the estimated recall metrics were removed from the API at v19.0.
- No platform page found says whether Brand Lift is reported in percentage points or as a relative percentage.
- No platform page found gives a recommended frequency, a fatigue threshold, or a ThruPlay benchmark; practitioner numbers differ and carry no samples.
- The video engagement audience definitions (what "Engaged viewers" and "Highly engaged viewers" include) conflict between two advisor answers. A Meta page (updated as of October 2026) states that Engaged video viewers are people who watched at least 10 seconds (including 15-second ThruPlay and 25%, 50%, 75% views) and Highly engaged video viewers watched at least 50% of the video (including 75% and 95%); All video viewers is at least 3 seconds, and broader options include narrower ones [M] ([source](https://www.facebook.com/business/help/1099865760056389)).
- The Ads Manager click path for reservation, the metrics to read for reminder ads, and the fixed shape of the Brand Lift result screen are not described in the pages found.
- A practitioner restatement says caps and target frequency exist only in reservation; this conflicts with official and advisor statements about auction caps.
- The meta_moment_maker_spec deprecation date across older API versions is to be confirmed by Meta.
- A Meta page states that prediction status 20 means the frequency cap is too low for blended delivery [M] ([source](https://developers.facebook.com/documentation/ads-commerce/marketing-api/reservation.md)); no platform page found explains what "blended delivery" means or lists the other prediction status numbers.
- No platform page found gives a standard way to recover a reservation that is under-delivering, beyond raising the cap, changing dates, or accepting partial delivery; how the system decides a reservation is too costly to fill is not published.
- The platform pages in this material give no time frame or appeal count for disabled-account reviews; the 180-day, 48-hour, 1,000-character and limited-appeals figures come only from one vendor page.
- Whether a non-compliance finding on one ad can disable the whole account is stated only by a practitioner.
- No platform page found sets the sampling error of reach figures.

## 6. Check yourself

1. A campaign delivers 10,000 impressions to 4,000 people and costs £50. What are its frequency and CPM, and why can impressions rise while reach does not?
   **Answer:** Frequency is 10,000 ÷ 4,000 = 2.5. CPM is £50 ÷ 10,000 × 1,000 = £5. Impressions count every showing, while reach counts each person once, so repeat showings to the same people add impressions but not reach.

2. Your reachable audience is only 100,000 people and you want to adjust targeting while the campaign runs. Which buying type fits, and why?
   **Answer:** Auction. Reservation predictions fail below the minimum reach (typically 200,000 by default), and a running reservation is nearly locked, with most attributes unchangeable and a started campaign unable to be paused.

3. Name two things a reservation gives you that auction buying does not, and one cost of having them.
   **Answer:** A prediction before purchase of reach, frequency distribution, spend per day and placement distribution (auction gives only daily reach), and a CPM fixed after ordering while the campaign is not paused. Ad sequencing is also available only on reservation. The cost is rigidity: it can barely be changed once running, and pausing for more than 30 minutes loses the guarantee and needs a new prediction.

4. A colleague says "reserved" means guaranteed delivery. Is that right?
   **Answer:** No. The help pages say delivery is not guaranteed at 100%. If fewer people want to see the ad than forecast, delivering in full becomes too costly and it is not delivered in full. You pay only for impressions actually delivered.

5. How does a frequency cap differ from target frequency, and what happened in the one agency test comparing them?
   **Answer:** A cap is a ceiling per person in a period, so reach is bounded by audience size and the cap. Target frequency is an average to aim for per week, so the system concentrates impressions on fewer people. In the agency test on a beta version, target frequency gave about 3x weekly frequency against 1.7x for the cap, and reach fell by about half. It was one test with no holdout, so it shows delivery differences, not incremental effect.

6. A 15-second ThruPlay and a 6-second ThruPlay are both offered. What is the difference in billing?
   **Answer:** 15-second ThruPlay can be billed per 1,000 impressions or per ThruPlay. 6-second ThruPlay is billed per 1,000 impressions only. ThruPlay billing also cannot be used with the Instant Experience format.

7. Why should you not treat the ad recall lift column in Ads Manager as proof that people remembered your ad, and what does Meta suggest instead?
   **Answer:** It is a modelled estimate, still in development, that may be imprecise. For an accurate measurement Meta says to use a Brand Lift study, which compares a test group with a randomly split holdout group.

8. You are running a Brand Lift test and want to swap the creative and raise the budget mid-way. What should you do?
   **Answer:** Neither. Meta says to keep the creative and budget unchanged for the whole length of the campaign, and to avoid running other active campaigns for the same brand or product during the test.

9. Frequency has risen from 2 to 4 over three weeks and results are falling. What does Meta say this may mean, and what does it suggest?
   **Answer:** The target audience may be experiencing ad fatigue. Meta suggests considering a change of creative or targeting. Meta gives no recommended frequency number, so practitioner ranges are directional only.

10. An awareness campaign delivers in full but you want new customers. What should you check besides the delivery total?
    **Answer:** The audience mix. One agency analysis of its own accounts found ad recall and ThruPlay goals skewed toward people already familiar with the brand, and no platform page says this. So check who was actually reached before judging the campaign.

## 7. Connects to

- [00 — Foundations](00-foundations.md): the objective, campaign, ad set and ad levels and how to read basic numbers carry over into reach, frequency and CPM here.
- [01 — The system model](01-system-model.md): the auction explains why auction prices move and why a reservation has to set inventory aside instead.
- [03 — Campaign structure](03-campaign-structure.md): where the Awareness objective, performance goals and placements are set.
- [04 — Bidding and budget](04-bidding-budget.md): budget and bid choices for auction awareness, and why a reservation takes its budget from the prediction.
- [06 — Creative](06-creative.md): creative quality affects reservation predictions, and refreshing creative is the first response to fatigue.
- [10 — Measurement](10-measurement.md): lift testing in general, which Brand Lift is one case of.
- [11 — Diagnostics](11-diagnostics.md): general delivery checks that apply to every objective, beyond the awareness-specific checklist here.
- [21 — Traffic and engagement](21-traffic-engagement.md): the neighbouring objectives, where ThruPlay and frequency controls also appear.
- [22 — Placements and brand safety](22-placements-brand-safety.md): placement rules and inventory options that shape where awareness ads can run.
- [24 — Reporting and brand measurement](24-reporting-brand-measurement.md): Brand Lift minimums and how to report awareness results.
