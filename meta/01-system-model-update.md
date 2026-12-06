# 01 — The system model: December 2026 update

Verified on: 2026-12-05 · Supplement to [01 — The system model](01-system-model.md) (verified 2026-12-01) · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (2 statements that said something was not known corrected from platform pages)

**How to use this supplement:** read it after the module, or jump from a module section to the section with the same number here. It lists only what is new, changed or better supported since the module was verified.

## Summary of changes

- Section 2.1: edits to a published campaign, ad set or ad take effect only after Publish. Closing saves a draft, shown in green in the main table. Published changes cannot be reversed, and results cannot be split into before and after an edit. `[M]`
- Section 2.7: new click path for the "Last significant edit" and "Results" columns, and a tooltip when a low bid or cost control causes learning limited. `[M]`
- Section 2.7: Conversion Leads campaigns have a separate learning phase of 2–4 weeks, so the 50-result rule does not apply to them. `[M]`
- Section 2.7: the vendor claim that Advantage+ shopping campaigns exit learning after 25 purchases is still not on any Meta page, so the module's advice to use 50 stands. `[P]`
- Section 2.10: two rule templates act on overlap and fragmentation. One combines ad sets, audiences and budgets. The other permanently pauses overlapping ad sets with no results. Each has a notification-only option. `[M]`
- Section 2.10: Meta's newer wording limits ad volume per Page for ads running or in review, with no number given. It may be a different limit from the module's 50 ads per ad set. `[M]`
- Section 2.14 (new): a rule template is a ready-made automated rule with recommended conditions and actions. Whether a template's combine step counts as a significant edit is untested. `[M]` `[I]`
- Section 2.15 (new): changing creative or targeting sends an ad back to review, and a change to the optimisation goal or billing event may. Changes to bid amount, budget or ad set schedule do not. `[M]`
- Section 2.15 (new): ads about elections or politics need authorisation and a "Paid for by" disclaimer. Social issues ads need them in certain countries. `[M]`
- Section 2.16 (new): after a CRM integration, conversion events must occur within 28 days of the lead and have a conversion rate of 1–40%. Changing the pixel afterwards restarts training. `[M]`
- Section 2.1: Meta asks API users to move ad objects they no longer need from archived to deleted. Suggested bids refresh within a few hours. `[M]`

### New terms

- [**ad volume**](14-glossary.md#ad-volume): the number of ads running at the same time. `[M]`
- [**rule template**](14-glossary.md#rule-template): a ready-made automated rule with recommended conditions and actions already filled in. `[M]`
- [**CRM**](14-glossary.md#crm): customer relationship management, a system that stores what happens to a lead after the form (called, qualified, sold). `[I]`

## What changed, section by section

### 0 Changes since 1 December 2026
None of the pages below states a date for the change, so the table gives the page as read in December 2026. Treat every row as "true as of December 2026".

| Date | What changed | Where it matters (module section) | Tag |
|---|---|---|---|
| Not stated (read December 2026) | Meta's developer pages list the edits that send an ad back into review (creative, targeting, and in some cases optimisation goal or billing event). Changes to bid amount, budget or ad set schedule do not. | 2.7 (which edits reset learning) and 2.15 (review) | `[M]` |
| Not stated (read December 2026) | A rule template can now combine ad sets, audiences and budgets automatically, or turn off overlapping ad sets, if the advertiser allows it. | 2.10 and 2.14 | `[M]` |
| Not stated (read December 2026) | Ads Manager highlights unpublished drafts in green in the main table. Edits take effect only after Publish. | 2.7 and 2.1 | `[M]` |
| Not stated (read December 2026) | After a CRM (customer relationship management) integration, Meta lists follow-up conditions: events within 28 days of the lead and a 1–40% conversion rate. | 2.16 | `[M]` |
| Not stated (read December 2026) | Meta tells API users to move ad objects they no longer need from archived to deleted, and says suggested bids refresh within a few hours. | 2.1 and 2.14 | `[M]` |

Sources: F1–F4, F81, F105.

### 2.1 The whole chain in one picture
**Module section:** [01 — The system model, section 2.1](01-system-model.md) · **What changed:** new feature (editing and publishing mechanics, rule templates, API rules); the seven-stage picture itself is unchanged

The module's chain (eligibility, retrieval, ranking, auction, pacing, outcome, feedback) still stands. Meta's newer pages add what happens when you change something in Ads Manager or through the API (application programming interface, the way software talks to Meta). These facts sit around the chain, not inside it.

#### Levels of an account, as Meta now words them
The campaign level holds the ad objective, the overall goal. The ad set level holds the audience (demographics, interests, behaviours or custom audiences), the placements (where ads appear) and the budget (daily or lifetime) `[M]`. This matches the module; the only addition is that Meta adds the schedule at ad set level too, covered in 2.14.

#### Editing: what Meta says about publishing
When you edit a published campaign, ad set or ad, the new version replaces the old one. Edits become active only when you click Publish; clicking Close instead saves them as a draft to publish later, and drafts are highlighted in green in the main table `[M]`. An ad can look active (a blue toggle is on) while your edits are still unpublished, so confirm that you published `[M]`. Meta states three limits: published changes cannot be reversed; there is no way to separate metrics from before and after an edit; and the text, images or video of a boosted post cannot be edited once the post has been reviewed and published as an ad `[M]`.

What the reader should do differently `[I]`: because results cannot be split at the moment of an edit, write down the date and time of each edit yourself, and use the "Last significant edit" column described in 2.7 to see which edits reset learning. Check performance before editing, as Meta advises `[M]`. Editing can also change the opportunity score (module section 2.12) `[M]`.

#### Merging by language
Meta says you can combine ad sets by setting several languages in a single ad set instead of one ad set per language `[M]`. The reason is fragmentation, explained in 2.10: fewer ad sets means more results per ad set.

#### API rules that touch the chain
Meta says it may audit your Marketing API activity at any time, and that API changes are versioned with change windows of 90 days `[M]`. Suggested bids refresh within a few hours and depend on what competitors bid `[M]`, so a bid read in the morning may be stale by afternoon `[I]`. Meta also asks that ad objects you no longer need be moved from archived to deleted `[M]`.

Sources: F3, F7, F8, F2, F16–F20, F22, F27, F129–F134, F4, F131–F132, F135–F139.

### 2.7 The learning phase
**Module section:** [01 — The system model, section 2.7](01-system-model.md) · **What changed:** more evidence; two small additions (timing of the CRM learning window, and one open question on budget scheduling)

Almost everything Meta's newer pages say here is already in the module: learning starts with a new ad or ad set or a significant edit; exit comes after about 50 results in the week after the last significant edit; Shops ads need 17 website and 5 Meta purchases; "Learning limited" appears in the Delivery column; the Last significant edit column exists; and the causes and fixes of learning limited are the same list. These are not repeated. The lines below add only what the module lacks.

#### What is added
- **Where to find the columns.** To see optimisation events, open Columns, choose Customise columns, tick Optimisation events and click Apply. If your columns are customised, add "Last significant edit" and "Results" by hand to view results since the last edit `[M]`. The module says the columns exist; this is the click path.
- **A tooltip.** When a low bid or cost control is the cause of learning limited, hovering over the status shows a tooltip saying so `[M]`.
- **Shops ads check.** For Shops ads, the learning limited check is made after 7 days `[M]`.
- **A different learning window.** For Conversion Leads campaigns (lead ads optimised on CRM outcomes), Meta describes a separate 2–4 week learning phase after funnel analysis, before training finishes, and says to wait for it to end before turning on the optimisation if performance looks poor `[M]`. This is not the 50-results rule; see 2.16.
- **Meta's reason for not avoiding learning.** Testing new creative and strategies is needed to optimise, so some learning is the cost of progress `[M]`; Meta words the balance in terms of giving the system "enough opportunity to learn about each ad" `[M]`.

#### Where the module is confirmed, with one open point
The vendor claim that Advantage+ shopping campaigns can exit after 25 purchases (vendors, August 2026, relayed by trade press) is already in the module's conflict list. No Meta page read in this update publishes it, so the module's advice to use 50 stands `[P]`. Whether budget scheduling resets learning is answered only by an AI assistant (see the hypotheses table below); Meta's own list of significant edits, which the module reproduces, does not name budget scheduling.

Sources: F13, F36–F58, F34, F35, F107, F44, F64.

### 2.10 Overlap, fragmentation and ad volume
**Module section:** [01 — The system model, section 2.10](01-system-model.md) · **What changed:** new feature (rule templates act on overlap and fragmentation) and a possible change in the ad-volume limit

The module explains auction overlap, the three forms of fragmentation and the 50-ad-per-ad-set limit. Meta's newer pages add the automation that acts on them and one ad-volume wording that differs from the module.

#### Rule templates for overlap and fragmentation
A **rule template** is a ready-made automated rule with recommended conditions and actions already filled in; you can still build a custom rule by choosing conditions in a form. Section 2.14 explains templates in full. For overlap and fragmentation there are two:

| Template | What the rule can do | Notification-only option |
|---|---|---|
| Reduce audience fragmentation | Combine ad sets, audiences and budgets automatically. When ad sets are combined, the best-performing ad set is kept and expanded, and it takes over the audiences and budgets of the ones turned off. | Yes: set it to send a notification when fragmentation is detected |
| Reduce auction overlap | Turn off overlapping ad sets and raise the budget on the remaining ones. Ad sets that compete with each other and get no results are permanently paused. | Yes: set it to send a notification when ad sets are competing |

Two limits from Meta: overlapping ad sets that are all performing well are not paused, and automatic changes happen only if the advertiser chooses to allow them `[M]`. The module said an automated rule could "notify you or combine ad sets"; the new fact is that the overlap rule can also pause ad sets, and the word "permanently" matters because a pause you did not make is hard to notice `[M]` `[I]`. What to do differently: start with the notification-only option, and check the notified ad sets in Ads Manager before allowing automatic changes, since Meta says you are notified even when changes are automatic `[M]`.

#### Ad volume
**Ad volume** is the number of ads running at the same time. The module gives a limit of 50 ads per ad set. Meta's newer page says instead to monitor your active ad volume and not exceed the limit per Page for ads that are running or in review, and gives no number in the text read `[M]`. The module's per-ad-set figure and this per-Page wording may be two different limits, but no page read says so, so both stand and the exact per-Page number is unknown (see the unknown list).

Meta's reasons for keeping volume low confirm the module: too many ads at once can make an ad set learning limited, each ad delivers less often, fewer ads exit learning and more budget is spent before optimisation `[M]`. New detail: one ad can hold up to ten creative assets; multiple text optimisation in one ad is usually more effective than several ads without it; dynamic creative finds the best creative per person within one ad; asset customisation picks the best assets per placement; catalogue ads with a language and country feed cover several languages and countries; shop location features customise ads for many physical shops; and Meta's industry-specific solutions let you promote a whole catalogue with fewer ads `[M]`. Combining ad sets and campaigns is also Meta's suggested fix for slow results, and a larger audience gives more chances for people to complete the optimisation event `[M]`.

Sources: F9–F12, F73–F79, F122, F140–F149, F27, F59.

### 2.14 Automated rules templates (new)
**Module section:** [01 — The system model, section 2.10 and 2.7 (the module mentions rules only in passing)](01-system-model.md) · **What changed:** new feature

#### What a rule template is
An automated rule runs a check on your ads and then takes an action, for example notify you or turn something off. You can build one yourself by choosing conditions in a form (a custom rule), or start from a **rule template** that already contains recommended conditions and actions `[M]`. Templates can apply across the whole ad account `[M]`. Meta says templates exist to help spend budget more efficiently and exit the learning phase sooner `[M]`.

#### The templates for overlap and fragmentation
The two known templates are described in 2.10. In short: Reduce audience fragmentation combines ad sets, audiences and budgets, keeping the best-performing ad set; Reduce auction overlap turns off overlapping ad sets and raises budgets on the rest. Each can instead only notify `[M]`.

#### When a rule can disturb delivery
Meta says changes from a template happen automatically only if the advertiser allows it, and that you are still notified so you can check them in Ads Manager `[M]`. The pages read do not say whether a combined or turned-off ad set counts as a significant edit. What follows is reasoning, not a Meta statement `[I]`: the kept ad set receives other ad sets' audiences and budgets, and Meta's own list of significant edits (in the module) names any targeting change and, depending on size, the budget, so a combine step could put the kept ad set back into learning. Treat that as a risk to test, not a fact.

What Meta does say about edit types for review: changes to bid amount, budget or ad set schedule do not affect review status `[M]`. That is about review, not learning. The ad set schedule sets when ads run through start and end dates and time-of-day scheduling `[M]`.

#### Common mistakes
Turning on automatic combining without first running the notification-only version; assuming "permanently paused" can be undone by the rule; reading the lack of review as the lack of a learning reset `[I]`.

Sources: F81–F87, F11–F12, F73–F76, F86, F122.

### 2.15 Review of social issues, elections or politics ads (new)
**Module section:** [01 — The system model, section 2.7 (the module lists the disclaimer change as a significant edit)](01-system-model.md) · **What changed:** new rule

#### How all ads are reviewed
All ads are reviewed by the ad review system before they are shown on Facebook or Instagram. The system relies mainly on automated technology; teams build it and sometimes review ads by hand `[M]`. Review can cover an ad's images, video, text and targeting, plus its landing page. Advertisers must follow the Community Standards (all content) and the Meta Advertising Standards (paid ads) `[M]`.

#### Which edits send an ad back to review
Changing the creative (image, text, link, video) triggers review; changing targeting triggers review; changing the optimisation goal or billing event may trigger it `[M]`. Bid amount, budget and ad set schedule changes do not `[M]`. Meta's help page adds only that some edits cause another review `[M]`.

What review does to delivery: an ad that enters review while Paused stays Paused afterwards; otherwise it becomes Active `[M]`. So an edit that triggers review can interrupt delivery while the ad waits, and this is separate from a learning reset, although creative and targeting edits trigger both `[I]`. The pages read give no review duration.

#### Ads that need authorisation
Ads about elections or politics need authorisation and a "Paid for by" disclaimer when the content includes: advocacy for a politician, candidate or party; grassroots advocacy that calls people to contact an elected official or sign a petition aimed at one; or information about voting such as when and where `[M]`. Ads about social issues need authorisation and a disclaimer when they discuss, debate or advocate on social issues, in certain countries `[M]`; the pages read do not list the countries or issues. Ads mainly selling a product or promoting a service may not need either, but this exemption does not cover products or services that mention politicians, parties, elections or legislation `[M]`.

Link to the module: changing the disclaimer on these ads counts as a significant edit and re-enters learning (module section 2.7). Authorisation itself is outside this module.

Sources: F90–F103, F150–F152, F81, F94.

### 2.16 Follow-up steps after a CRM integration (new)
**Module section:** [01 — The system model, section 2.7 (feedback and learning); related: 08 — Leads and messaging](01-system-model.md) · **What changed:** new feature

A **CRM** (customer relationship management) system stores what happens to a lead after the form: called, qualified, sold. A Conversion Leads campaign tells Meta's delivery system which leads turned into outcomes, so it can optimise toward better leads, not only more leads `[I]`.

#### What Meta says to check after setup
1. When the integration completes, a confirmation modal appears. After that, no further work is needed unless the system finds a data issue `[M]`.
2. Conversion events must occur within 28 days of lead generation and have a conversion rate of 1–40% `[M]`. A rate near zero gives too few outcomes to learn from; a very high rate gives no contrast between good and poor leads `[I]`.
3. You need at least as many days of good data as your lead conversion window `[M]`. Example `[I]`: with a 28-day window, you need at least 28 days of good data.
4. After the funnel analysis, a learning phase of 2–4 weeks follows before training finishes. If performance is poor, wait for it to end before enabling the optimisation `[M]`.
5. Enable Conversion Leads optimisation in the Optimization and Delivery menu in Ads Manager `[M]`. The ad account must have access to the Meta Pixel; add accounts under Connected Assets in Business Settings to give it `[M]`.
6. Changing the pixel after this step restarts training `[M]`.

What the reader should do differently: do not judge a Conversion Leads campaign by the standard 50-result rule; allow 2–4 weeks and keep the pixel fixed `[I]`.

Sources: F5, F6, F34, F35, F104–F106, F108–F110.

## Practitioner evidence on these changes

#### Learning phase
Only one practitioner item in this part is not already in the module.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendors relayed by a trade-press site, August 2026 (relayed 2026-09-23) | Advantage+ shopping campaigns could exit learning after 25 purchases | Vendor reports; no Meta documentation published | Differs from the 50-result rule Meta states; unconfirmed. Already listed in the module's conflicts |

Sources: F64.

## Field hypotheses (untested)

#### Learning phase and budget `[S]` `[A]`
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video on learning limited (2026) | Every new ad set enters learning; about 50 events within 7 days of the last significant edit; learning limited if Meta predicts it will not reach 50; causes are small budgets, narrow audiences, infrequent events | Compare the Delivery column with Optimisation events | Agrees with Meta's help pages (the 7-day window is "usually") |
| Creator video on the learning mistake (2026) | About 50 conversions per ad set per week; splitting budget across 20–30 campaigns can leave ad sets learning limited | Count weekly results per ad set; merge ad sets and compare | Threshold agrees; the 20–30 campaign figure is an account observation |
| Same video | Keep 20% or less of budget in learning; the account overview shows the share spent in learning over the last 7 days | Read the share in Account overview weekly | Not on a Meta page read in this part; the module cites a Meta claim with a 20% figure |
| Creator video on Advantage+ shopping (2026) | Unticking full Advantage+ targeting and placement options may change learning and lengthen it | Compare time to exit with and without the options | No Meta page read says this |
| Meta AI answer, December 2026 | Budget scheduling does not trigger a new learning phase | Schedule an increase, then check the Last significant edit column | Meta's significant-edit list does not name budget scheduling; unconfirmed |

Sources: F28, F33, F63, F65–F72.

#### Budget scheduling `[S]` `[A]`
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator videos (2026) | Budget scheduling lets you plan budget increases at campaign level (CBO) or ad set level (ABO), with initial budgets and incremental increases over days; good for high-urgency windows | Run a scheduled uplift on one ad set and note delivery and learning status | Partly supported; Meta pages read here do not describe scheduling |
| Same series | Scheduled budget may be spent during unpredictable drops in account performance | Compare spend against results across the window | No platform statement found |
| Meta AI answer | Works only with daily budgets; the 75% daily flexibility applies to the higher scheduled budget | Try a lifetime-budget ad set; read the daily spend cap | Unconfirmed; no Meta page read |
| Creator video on Advantage+ (2026) | Advantage+ budget delivery can spend 150% or more of the daily budget between 1 a.m. and 2 a.m. with no conversions | Check the hourly breakdown | Account observation; module 2.6 covers spending above daily budget |

Sources: F32, F88, F89, F154, F155, F157, F158.

#### Other claims `[S]` `[A]`
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video on event match quality (2026) | Scores of six or below throttle delivery in competitive auctions; the same video also says below seven loses priority | Raise the score and compare delivery | The video contradicts itself; verify on a Meta page |
| Creator video on audiences (2026) | Advantage+ audience expands beyond the selected parameters; original targeting restricts delivery strictly to the manual choices | Compare delivery with expansion on and off | Original options fix location, age, gender and exclusions, but Meta expands detailed targeting and lookalikes for many goals; both are true under different conditions |
| Meta AI answer | Buying type (Auction or Reservation) is fixed at creation | Try to edit it on a live campaign | Unconfirmed |
| Creator videos | Auction is the main buying type; bidding strategies include highest volume or highest value | n/a | Agrees with Meta's page saying most advertisers use auction |

Sources: F29–F31, F153, F156, F159, F160, F125.

## What is still not known

- The per-Page limit on ads running or in review: Meta says not to exceed it; a Meta page gives it as 250 ads for Pages spending under USD 100K in their highest-spending calendar month, 1,000 under USD 1M, 5,000 under USD 10M and 20,000 at USD 10M or more, applying globally regardless of industry [M] ([source](https://www.facebook.com/business/help/766697140509126)); the relation to the 50-ads-per-ad-set limit is not stated.
- Whether a combine or turn-off by a rule template counts as a significant edit and re-enters learning.
- Whether budget scheduling resets learning; only an AI assistant says it does not.
- How long ad review takes, and which countries and social issues trigger authorisation.
- The date on which each change in section 0 took effect: one page states that the Meta Business Agent category took effect on 2026-07-01 [M] ([source](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing.md)); none of the other pages read states a date for the other changes.
- Whether the Advantage+ shopping exit at 25 purchases is real: vendors only.
- Event match quality: one video gives both six and seven as the threshold.

## Open questions from the module, now answered

Checked on 2026-12-05: open questions listed in [01-system-model](01-system-model.md) that a platform page read for this knowledge base does answer, fully or in part.

- **Open question:** The module said the detail of Meta's daily spending limit was not known because the linked article was not read. A platform page states that the daily spending limit is set by Meta and is different from the payment threshold, that ads can pause if the limit is hit, and that payment thresholds do not apply to available-funds accounts [M] ([source](https://en-gb.facebook.com/business/help/1342874532544030)). Still not known: the limit amounts and how they are set.
- **Open question:** The module said it was not known whether the Opportunity score is per account or per campaign. A platform page states that the score is 0-100 per ad account and reflects how optimised it is; recommendations carry point values and raise the score when applied [M] ([source](https://developers.facebook.com/documentation/ads-commerce/marketing-api/overview/performance-recommendations)). Still not known: the full list of recommendations, their point values and how estimated impact is calculated.
- **Open question:** The module said the text of the Reduce auction overlap rule was not known. A platform page states that the Reduce auction overlap template creates a rule that turns off overlapping ad sets and raises budget on the remaining ones [M] ([source](https://www.facebook.com/business/help/1018241822269949)). Still not known: the full rule text and conditions.

## Check yourself

1. You edited an ad set and the ad shows a blue active toggle. What must you confirm, and what can you not do afterwards?
   **Answer:** Confirm that you clicked Publish, because edits take effect only then. Clicking Close saves a draft, shown in green in the main table. Published changes cannot be reversed, and metrics from before and after an edit cannot be separated.
2. Which edits send an ad back to review, and which do not?
   **Answer:** Changes to creative (image, text, link, video) and to targeting trigger review. Changes to the optimisation goal or billing event may. Changes to bid amount, budget or ad set schedule do not.
3. Why should you start with the notification-only version of the "Reduce audience fragmentation" or "Reduce auction overlap" templates?
   **Answer:** Automatic changes happen only if you allow them, and the overlap rule can permanently pause ad sets, which is hard to notice. Check the notified ad sets in Ads Manager first. Whether a combine step resets learning is not known.
4. How should you judge a Conversion Leads campaign that performs poorly early on?
   **Answer:** Not by the 50-result rule. After funnel analysis, a learning phase of 2–4 weeks follows. Wait for it to end before enabling the optimisation, and keep the pixel fixed, because changing it restarts training.
5. What conditions does Meta give for conversion events after a CRM integration?
   **Answer:** Events must occur within 28 days of lead generation and have a conversion rate of 1–40%. You also need at least as many days of good data as your lead conversion window.
6. What does Meta say about ad volume, and how does it compare with the module?
   **Answer:** Meta says to monitor active ad volume and not exceed the limit per Page for ads running or in review, with no number given. The module gives 50 ads per ad set. They may be two different limits, and the per-Page number is unknown.

## Connects to

- [01 — The system model](01-system-model.md): the module this supplement updates
- [08 — Leads and messaging](08-leads-messaging.md): Conversion Leads and CRM follow-up steps
