# Attribution and modelled conversions: how credit is assigned, and why reported and real numbers differ

Verified on: 2026-12-16 for the facts added for this page (ids starting `m07`); the older facts come from the library's earlier reading (30 November to 5 December 2026) · Review: pending (the writer of this page is not its reviewer) · Every number in the worked examples is computed by [`examples/attribution.py`](examples/attribution.py), and its `--check` fails if the page and the script disagree.

This page asks how a conversion count in Ads Manager is made: which events exist, which of them are credited to an ad, to which day, which are estimated, and why the total differs from other counts. It keeps three things apart at every step: what **Meta states** (`[M]`, `[E]`), what a **practitioner reports** (`[P]`) and what **we infer or compute ourselves** (`[I]`). Meta publishes the rules of the settings, but no formula, so every formula here is our way of writing those rules down. The tags are explained in [meta/README.md](../README.md#evidence-tags).

How to measure what ads **caused** (lift tests) and how to model total sales from total spend (media mix modelling) have their own maths cards. This page only points to them. The settings, options and reporting tools are described at length in [module 10](../10-measurement.md).

## 1. The question this page answers

A shop sells something on Tuesday. The buyer touched one of its ads on Monday. Should the ad get the sale? Meta's answer is a set of rules, and the rules decide the number you read. This page answers six questions:

1. What is an event, and how is one action kept from being counted twice?
2. Which ad contacts count, and for how long?
3. Which ad gets the credit?
4. On which day does the sale appear?
5. What changes under incremental attribution and under modelled conversions?
6. Why does the reported number differ from the real one, and from other tools?

**The short answers (details and sources below):**

- A purchase is sent to Meta as an **event**. Copies of one event are dropped if they carry the same name and ID and arrive within 48 hours `[M]`.
- A conversion is credited if a qualifying contact falls inside the **window** for its kind: 1 or 7 days after a link click, 1 day after an impression, 1 day after another interaction `[M]`.
- One Meta Help page, an older one that compares Commerce Manager with Ads Manager, says Ads Manager credits the last ad the person clicked or interacted with, or, if they clicked none, the last ad viewed `[M]`.
- A website purchase is dated by the day it happened; a link click by the day the ad was shown `[M]`. An older Help page says impression date instead (Step 7).
- Incremental attribution counts only conversions that a model judges the ad caused, and modelled conversions are estimates added where Meta cannot count `[M]`.
- The gaps come from who can see what, which rule is used and which day is used. Meta names many causes; on the pages read it gives no size for any of them `[I]`.

Sources: F13, F2, F74, F30, F75, F39, F49.

## 2. The idea in plain words

Picture a clerk with two stacks of slips. One stack records every time a person touched an ad: saw it, clicked its link, saved it. The other records every purchase. For each purchase the clerk looks back through that person's slips, as far back as the rules allow, and if a suitable slip is there, puts a tick against an ad. `[I]`

Four things make the clerk's total differ from the till. Some purchase slips arrive twice. Some never arrive, or arrive without enough on them to find the person, so the clerk may estimate how many were missed. The rules for "how far back" are a choice, and a different choice gives a different total. And a tick says only that the person touched the ad before buying, not that the ad caused the purchase. `[I]`

**Words used on this page.**

- **Conversion**: an action you care about, such as a purchase or a lead. **Event**: the message that tells Meta it happened.
- **Contact**: something a person did with your ad. An **impression** is the ad appearing on their screen. A **link click** is a click that takes them to the destination. Other interactions are likes, shares, saves, comments, other clicks and video plays.
- **Attribution**: deciding which conversions are credited to ads. The **attribution setting** of an ad set says which contacts count and for how many days; each number of days is a **window**.
- **Pixel** and **Conversions API**: the two usual ways to send website events, from the visitor's browser and from your server ([module 02](../02-signals.md)).
- **Events Manager**: Meta's tool that shows the events your sources send. **Commerce Manager**: Meta's tool for running a shop on Facebook and Instagram.
- **Standard event**: an action with a name Meta has defined, such as Purchase. **Custom conversion**: your own rule, for example a page address, that picks which events count.
- **API** (developer API, Insights API): the way for your own software to pull ad results from Meta.
- **SKAdNetwork**: Apple's system that reports app installs from ads in bulk, without naming the person. **Mobile measurement partner**: an outside company that measures an app's installs across ad networks.
- **Referrer**: the address of the page a visitor came from, passed on by the browser.
- **Hold-out group**: people deliberately not shown the ads, kept for comparison.
- **Out-of-sample R²**: how much of the difference between campaigns a prediction explains, tested on campaigns not used to build it. Higher is better.

## 3. Notation

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| *c* | One conversion | count | `[I]` |
| *t*(*c*) | When the conversion happened (the event's `event_time`) | time | `[M]` F19 |
| *i* | One contact of the same person with one of your ads | none | `[I]` |
| *t*(*i*) | When the contact happened | time | `[I]` |
| *k*(*i*) | Kind of contact: link click, impression, or other interaction | none | `[M]` F2, F3 |
| *W_k* | Window for kind *k* in the setting; kinds not selected have none | days | `[M]` F2 |
| credit(*c*) | 1 if the conversion is counted, 0 if not | 0 or 1 | `[I]` |
| *N* | Conversions counted | count | `[I]` |
| *S* | Spend | currency | `[I]` |
| *S* ÷ *N* | Spend per counted conversion (the cost per result when results are these conversions) | currency | `[I]` |
| *V* | Value of one conversion | currency | `[M]` F26 |
| *a_j* | Share of a conversion given to contact *j* by an advertiser's own model (custom attribution) | 0 to 1 | `[M]` F27 |
| *N*_obs, *N*_mod | Conversions counted directly, and estimated by modelling | count | `[I]` |
| *N*_inc | Conversions judged incremental (caused by the ad) | count | `[I]` |

## 4. The derivation, step by step

### Step 1. An action becomes an event

Meta can only count what it receives. A website purchase reaches it through the Pixel, the Conversions API or both; app and in-store events have their own routes ([module 02](../02-signals.md)). Each server event carries `event_time`, the moment the action happened, which may be up to 7 days before you send it; if any event in a request is older, Meta rejects the whole request `[M]`. Meta's offline events page states the same 7-day limit and also says to upload physical-store transactions within 62 days of the conversion `[M]`. Send promptly rather than rely on the longer figure `[I]`.

Sources: F19, F20.

To credit an ad, Meta must also connect the event to the account that saw the ad. The customer details sent with a server event (such as a hashed email address) decide how often that works: better **Event Match Quality** means more matched events, which can help attribution `[M]`.

Sources: F22.

### Step 2. One action, one event: de-duplication

If the browser and the server both report the same purchase, it must count once. Meta's recommended method compares two fields, the **event name** and the **event ID**. Written as a rule `[I]`:

> a later copy is dropped if its (event name, event ID) equals that of an earlier event sent to the same Pixel and it arrives within 48 hours of the first one received

Meta states the 48 hours and the matching fields; when a server copy and a browser copy arrive within about 5 minutes of each other it favours the browser copy `[M]`. The ID is any string that is unique to the action; an order number is Meta's own suggestion for a purchase `[M]`. The script treats the 48th hour itself as still inside; Meta says only "within" `[I]`.

Sources: F13, F14, F15, F16.

<!-- worked:dedup -->
**Worked example 1.** Meta's page uses two purchases with order numbers <!--c:order1-->123<!--/c--> and <!--c:order2-->456<!--/c-->: each copy must carry its order number, so that four messages are understood as two purchases `[M]`. The other rows are our variations with illustrative input (not a benchmark) `[I]`.

<!--table:dedup-->
| What is sent | Copies received | Events counted |
|---|---|---|
| Two orders, each sent by Pixel and by server, same event ID on both copies | 4 | 2 |
| The same, but the server copy carries a different ID from the browser copy | 4 | 4 |
| One order: browser copy first, server copy with the same ID 1 hour later | 2 | 1 |
| One order: browser copy first, server copy with the same ID 50 hours later | 2 | 2 |
<!--/table-->

With matching IDs <!--c:dedup_sends-->4<!--/c--> messages become <!--c:dedup_events-->2<!--/c--> events. With IDs that do not match they stay <!--c:dedup_bad-->4<!--/c-->, so, unless the second method below catches them, reported conversions would be twice the real ones `[I]`.

Sources: F16, F72, F17, F15.
<!-- /worked:dedup -->

There is a second method, matching on the browser ID or your own customer ID instead of an event ID. Meta says it generally works only when the browser event arrives first and the server event after it `[M]`.

Sources: F18.

### Step 3. Which contacts count: the window rule

An ad set's **attribution model** can be standard, incremental or custom (custom may not be available to you yet); windows belong to the standard model `[M]`. Under the standard model, for website and in-store conversions, Meta lists these options `[M]`:

| Kind of contact | Window | What counts as the contact |
|---|---|---|
| Click-through | 1 day or 7 days | A link click on the ad |
| View-through | 1 day | An impression of the ad |
| Engage-through | 1 day | A click other than a link click (share, like, save, comment and others), or a video played for 5 seconds, or 97% of a video shorter than 5 seconds |

Sources: F1, F2, F3, F12, F28.

The attribution page says any non-link click counts; the engage-through set-up page says 1-day engagement is not shown in reporting for campaigns that use no video assets `[M]`. In example 2 we assume D's ad qualifies `[I]`.

Sources: F3, F79.

Written as a formula `[I]`, for a conversion *c*:

> eligible(*c*) = all contacts *i* whose kind is selected and with *t*(*c*) − *W*<sub>*k*(*i*)</sub> ≤ *t*(*i*) ≤ *t*(*c*)
>
> credit(*c*) = 1 if eligible(*c*) is not empty, otherwise 0

and the counted conversions are *N* = the sum of credit(*c*) over all conversions `[I]`.

Three things about this rule matter.

**Meta changed what a click is.** On 3 March 2026 Meta announced that click-through attribution for website and in-store conversions would count only link clicks, with the rollout starting later that month; shares, saves, likes and other non-link clicks move to engage-through, which is the new name for engaged-view `[M]`. Some accounts may still show the earlier versions while the change rolls out `[M]`.

Sources: F11, F12, F4.

**Not every campaign has every option.** For iOS 14 and later, the attribution page says app re-engagement campaigns measured by Meta report 1-day attribution, app install campaigns measured by Meta report 1-day or 7-day click, and campaigns measured by Apple's SKAdNetwork show Apple's label instead of a window `[M]`. Meta's page on app reporting also lists a 28-day click for install events `[M]`. The two pages differ; read the setting on your ad set.

Sources: F5, F57.

**The default is stated in more than one way.** The Help Centre's definition of Results says 7-day click, 1-day view and 1-day engagement `[M]`. An older Help page says the default for new ad sets was changed to 7-day click or 1-day view `[M]`. In the developer API, where you ask for windows when pulling numbers, the value called `default` means 7-day click and 1-day view `[M]`; the same reference page reverses the two numbers in its section on creating reports, apparently a slip `[I]`. None of these shows what a new ad set is pre-filled with today `[I]`.

Sources: F6, F75, F7.

The setting also steers delivery: Meta says standard attribution optimises delivery for the selected windows `[M]`. A developer page adds that the windows set for optimisation are separate from the windows used in reporting `[M]`. You can therefore view a result under another window without changing what the ad set aims for `[I]`.

Sources: F1, F8.

One gap remains: no page read says whether "1 day" means 24 hours or a calendar day. The script uses 24-hour periods, and no example sits near an edge `[I]`.

### Step 4. The same purchases under different settings

The example below fixes everything except the setting. The seven people, their times and the spend are **illustrative input, not a benchmark**; the windows are Meta's. Two assumptions are ours `[I]`: a person who clicked or otherwise interacted is recorded under that kind only (so "view" means seen, with no click and no other interaction), and a window of *d* days is *d* × 24 hours.

<!-- worked:windows -->
**Worked example 2.** The ads run on Day 1 and Day 2.

<!--table:contacts-->
| Person | Contact with the ad | When | Purchase | Time between |
|---|---|---|---|---|
| A | clicked the link | Day 1 10:00 | Day 1 20:00 | 10 hours |
| B | clicked the link | Day 1 12:00 | Day 4 12:00 | 3 days |
| C | saw the ad, no click | Day 2 09:00 | Day 2 15:00 | 6 hours |
| D | saved the ad (a non-link click) | Day 2 11:00 | Day 3 09:00 | 22 hours |
| E | clicked the link | Day 1 18:00 | Day 12 18:00 | 11 days |
| F | saw the ad, no click | Day 2 10:00 | Day 4 10:00 | 48 hours |
| G | clicked the link | Day 2 20:00 | Day 3 08:00 | 12 hours |
<!--/table-->

Apply each window to each person:

<!--table:windows-->
| Person | 1-day click | 7-day click | 28-day click (reporting only) | 1-day view | 1-day engage-through |
|---|---|---|---|---|---|
| A | yes | yes | yes |  |  |
| B |  | yes | yes |  |  |
| C |  |  |  | yes |  |
| D |  |  |  |  | yes |
| E |  |  | yes |  |  |
| F |  |  |  |  |  |
| G | yes | yes | yes |  |  |
| Purchases counted | 2 | 3 | 4 | 1 | 1 |
<!--/table-->

Now add up by setting, with <!--c:spend_total-->200<!--/c--> dollars of spend over the two days:

<!--table:settings-->
| Setting | Purchases counted | Spend per purchase (USD) |
|---|---|---|
| 1-day click | 2 | 100 |
| 7-day click | 3 | 66.67 |
| 7-day click, 1-day view | 4 | 50 |
| 7-day click, 1-day view, 1-day engage-through (each purchase once) | 5 | 40 |
| 28-day click (reporting comparison only) | 4 | 50 |
<!--/table-->

All <!--c:n_people-->7<!--/c--> people bought. The ads are credited with <!--c:n_c1-->2<!--/c--> of them under 1-day click and <!--c:n_all-->5<!--/c--> under the setting with all three kinds, <!--c:ratio_c1_all-->2.5<!--/c--> times as many, at <!--c:cpp_c1-->100<!--/c--> and <!--c:cpp_all-->40<!--/c--> dollars each. No sale was added or removed. `[I]`

The row with all three kinds applies our reading that any selected window counts the purchase once. Meta's set-up page says the Results column then adds click-through and view-through only (Step 5), which here could give <!--c:n_clickview-->4<!--/c--> `[I]`.

F is not credited by any window here: seeing the ad is counted for one day only. E appears only in the 28-day click column. Ads Manager offers that window in its comparison view, for reporting only `[M]` `(UI)`, and it is not among the windows you can choose for a website ad set `[M]`.

Sources: F2, F8, F9.
<!-- /worked:windows -->

Two properties of the rule follow from the formula `[I]`:

- **Windows nest.** Every purchase inside 1 day of a click is also inside 7 days, so a 7-day click count is never smaller than a 1-day click count for the same contacts.
- **Columns overlap.** A is in three click columns. Adding comparison columns together counts A several times. A single setting counts each conversion once `[I]`.

To see one set of ads under several windows at once, Meta offers **Compare attribution settings**, which is for reporting and, according to the dialog, does not change what the ads are optimised for `[M]`. Results under different attribution **models** cannot be compared directly in the campaign overview table; Meta says to use the compare feature or an external tool `[M]`.

Sources: F9, F34.

### Step 5. Several windows selected: what the Results column adds up

With several windows in one setting, the natural reading of the rule is "count a conversion once if any selected window holds a contact", which is the row "each purchase once" in example 2 `[I]`. One Meta page adds up fewer columns than you might expect. Its set-up page for engage-through says that when a campaign uses click-through, view-through and engage-through, the Results column includes click-through and view-through conversions, and that it includes engagement conversions when the campaign uses click-through and engage-through only `[M]`.

Sources: F23.

<!-- worked:results -->
**Worked example 3 (Meta's own numbers).** All three settings are selected, with <!--c:res_click-->5<!--/c--> click-through, <!--c:res_view-->15<!--/c--> view-through and <!--c:res_engage-->3<!--/c--> engagement conversions. The page says Results shows <!--c:res_shown-->20<!--/c-->, not the <!--c:res_all-->23<!--/c--> you would get by adding all three `[M]`.

Sources: F24, F23.
<!-- /worked:results -->

The page does not say why the engagement conversions are not added. The definition of Results lists 1-day engagement as part of the default setting `[M]`, so they are meant to be counted somewhere. Two readings fit the sum: anyone who interacted also saw the ad, so those conversions already sit inside the view-through number; or they are left out. No page read settles it `[I]`. In example 2 the difference is whether D would also appear under view-through.

Sources: F6, F24.

### Step 6. Which ad gets the credit

A person may touch several of your ads before buying. One Meta Help page, which compares Commerce Manager with Ads Manager, states the rule: Ads Manager uses a **last-touch** model, giving credit to the last ad the person clicked or interacted with, and, if they did not click an ad, to the last ad viewed `[M]`. A Meta advertising agency reports the same from practice: each purchase appears under one ad, not split across ads `[P]`.

Two cautions. The page is older than the current settings (it does not mention engage-through), and the current attribution pages read do not repeat the rule `[I]`. And it does not say how a link click on one ad ranks against a later like or save on another `[I]`.

Sources: F74, F25.

Combined with the window rule, our way of writing it is `[I]`:

> winner(*c*) = the latest link click or other interaction among the eligible contacts; if there is none, the latest view among them

Two parts of that line are our reading, not Meta's words `[I]`: the windows are applied first and the last-touch rule then picks among what is left, and a link click and a later interaction are ranked by time alone.

<!-- worked:lasttouch -->
**Worked example 4 (illustrative input, not a benchmark).** One buyer clicks the link of Ad X on Day 1 10:00, sees Ad Y without clicking on Day 2 09:00, and buys on Day 2 12:00. The click is <!--c:lt_gap_x-->26 hours<!--/c--> before the purchase, the view <!--c:lt_gap_y-->3 hours<!--/c-->.

<!--table:lasttouch-->
| Setting | Ad X: link click inside its window? | Ad Y: view inside its window? | Purchase credited to |
|---|---|---|---|
| 7-day click, 1-day view | yes | yes | Ad X |
| 1-day click, 1-day view | no | yes | Ad Y |
| 1-day click | no | not selected | no ad |
<!--/table-->

The purchase and the two contacts never change. Changing from a 7-day to a 1-day click window moves the sale from Ad X to Ad Y; leaving out view-through as well drops it altogether. This assumes the windows are applied first and the last-touch rule then picks among what is left; the Meta page does not say so. In the second row the buyer did click an ad, only too long ago, a case its wording does not cover. `[I]`

Sources: F74, F2.
<!-- /worked:lasttouch -->

One consequence: the ad credited is the one touched last, so a comparison between ads says who came last, not who mattered. An ad that started the interest and was followed by another shows no conversion for it `[I]`.

**Custom attribution replaces the rule with your own.** Here you send Meta, for each conversion, how much credit each Meta ad contact deserves under your model, and delivery optimises on that `[M]`. It is for new campaigns, suits sales campaigns that optimise for purchases, and typically needs 1 to 2 weeks of good data before you can create a campaign with it `[M]`. In the developer method, each ad click gets a share between 0 and 1 and a value equal to the share times the conversion value `[M]`:

> value_*j* = *a_j* × *V*

For a model that spreads credit over several clicks, Meta says the shares for one order should add up to 1 `[M]`.

Sources: F28, F26, F27, F73.

Meta says results and reporting in Ads Manager will then reflect your data, though they may differ from your own analytics tool; the credit you share is click-through credit, order by order; and the feature may not be available to you yet `[M]`.

Sources: F28.

<!-- worked:shares -->
**Worked example 5 (illustrative input, not a benchmark).** An order worth <!--c:order_value-->100<!--/c--> dollars had two ad clicks. Your model gives them <!--c:share1-->0.75<!--/c--> and <!--c:share2-->0.25<!--/c-->. The values sent are <!--c:value1-->75<!--/c--> and <!--c:value2-->25<!--/c--> dollars; the shares add up to <!--c:share_sum-->1<!--/c--> and the values to <!--c:value_sum-->100<!--/c--> dollars. `[I]`

Sources: F26.
<!-- /worked:shares -->

### Step 7. On which day the conversion appears

The two basic dating rules in Meta's API are by **impression** time (the day the ad was shown) and by **conversion** time (the day the action happened) `[M]`. A developer notice says that since 10 June 2025 the API disregards that choice and mimics Ads Manager with a **mixed** rule: actions on Meta, such as link clicks, are dated by the impression; actions off Meta, such as website purchases, by the conversion `[M]`.

Sources: F31, F30.

<!-- worked:datemeta -->
**Meta's own example.** Someone sees the ad on <!--c:seen_date-->1 January<!--/c--> and converts on <!--c:conv_date-->2 January<!--/c-->. Dated by impression, the conversion is in <!--c:seen_date-->1 January<!--/c-->; dated by conversion, in <!--c:conv_date-->2 January<!--/c--> `[M]`.

Sources: F31.
<!-- /worked:datemeta -->

Meta's pages do not fully agree here. The older Help page of Step 6 says Ads Manager reports by impression date `[M]`; the developer notice says the mixed rule `[M]`. Check the date basis of the report you are reading `[I]`.

Sources: F75, F30.

Spend is always on the day the ads were served, so a conversion dated by when it happened can sit on a day with no spend `[I]`.

<!-- worked:days -->
**Worked example 6 (same illustrative week).** The setting is 7-day click and 1-day view, so <!--c:n_day_set-->4<!--/c--> purchases count: A, B, C and G. Spend is <!--c:spend_day-->100<!--/c--> dollars on each of Day 1 and Day 2.

<!--table:days-->
| Day | Spend (USD) | Purchases, by purchase date | Spend per purchase | Purchases, by ad date | Spend per purchase |
|---|---|---|---|---|---|
| Day 1 | 100 | 1 | 100 | 2 | 50 |
| Day 2 | 100 | 1 | 100 | 2 | 50 |
| Day 3 | 0 | 1 | – | 0 | – |
| Day 4 | 0 | 1 | – | 0 | – |
| Total | 200 | 4 | 50 | 4 | 50 |
<!--/table-->

The totals match; the days do not. By purchase date, Day 1 shows <!--c:cpp_day1_conv-->100<!--/c--> dollars per purchase; by ad date it ends at <!--c:cpp_day1_imp-->50<!--/c-->.

The ad-date figure for Day 1 keeps changing. Read on successive evenings:

<!--table:asof-->
| Read on the evening of | Spend so far (USD) | Purchases so far | Spend per purchase so far | Of them, from Day 1's ads | Day 1 spend per Day 1 purchase |
|---|---|---|---|---|---|
| Day 1 | 100 | 1 | 100 | 1 | 100 |
| Day 2 | 200 | 2 | 100 | 1 | 100 |
| Day 3 | 200 | 3 | 66.67 | 1 | 100 |
| Day 4 | 200 | 4 | 50 | 2 | 50 |
<!--/table-->

Recent days look dear until the slower buyers have arrived. `[I]`

Sources: F30, F31.
<!-- /worked:days -->

Two more clocks matter. Apple's SKAdNetwork reaches Meta at least 24 hours late, and Meta dates those results by when they were reported to it, not when they happened `[M]`. Meta's developer page says Insights refresh every 15 minutes, can keep changing for a couple of days after an ad finishes, and do not change after 28 days of reporting `[M]`.

Sources: F32, F33.

A practical rule `[I]`: judge a day only after the longest window in the setting has passed (7 days for 7-day click), and compare periods of equal age.

### Step 8. Incremental attribution: a different question

Standard attribution asks "did a suitable contact come first?". **Incremental attribution** asks "did the ad cause this?". Meta describes it as a model that optimises delivery for incremental conversions, using machine-learning models that predict whether a conversion is caused by an ad `[M]`. Written down `[I]`:

> *N*_inc = the number of conversions the model judges incremental, with *N*_inc ≤ all conversions it looks at

Sources: F39.

**How to use it** `[M]`: a Sales, Engagement or Leads campaign with the website, or website and app, conversion location, optimising for the number or value of conversions. Bid controls cannot be used, and the model cannot be changed after publishing. The developer API records it in its own field, and its table of allowed windows gives the incremental goal no click or view window `[M]`.

Sources: F35, F36, F42, F8.

**Reading the results** `[M]`: you can view the incremental count even for campaigns that use another model; it is not available for dates before 1 April 2025; it includes only conversions considered incremental.

Sources: F37.

<!-- worked:incremental -->
**Worked example 7.** Meta's example: a campaign has <!--c:inc_total-->100<!--/c--> conversions, of which it judges <!--c:inc_inc-->70<!--/c--> incremental. Results shows <!--c:inc_total-->100<!--/c--> under standard attribution and <!--c:inc_inc-->70<!--/c--> under incremental; cost per result follows the count shown `[M]`. With a spend of <!--c:inc_spend-->1,000<!--/c--> dollars (illustrative input, not a benchmark), the cost per result is <!--c:inc_cpr_std-->10<!--/c--> dollars under the first and <!--c:inc_cpr_inc-->14.29<!--/c--> under the second, <!--c:inc_cpr_ratio-->1.43<!--/c--> times as high. The <!--c:inc_left-->30<!--/c--> left out are sales that happened; the model does not count them as caused by the ad. The incremental share is <!--c:inc_share-->70%<!--/c--> `[I]`.

Sources: F38.
<!-- /worked:incremental -->

Meta calls these results modelled and says they are designed to help you understand the relative incrementality between Meta campaigns `[M]`. So read them as a way to compare campaigns, not as a measured share of sales caused `[I]`.

Sources: F37.

Meta recommends comparing within the same attribution models and not across them `[M]`; the British English copy of the page says "settings" in the same sentence.

Sources: F38.

**How could a model know?** Meta publishes no description of its model on the pages read. A paper by a Meta researcher and two academics, "Predicted Incrementality by Experimentation" (PIE), learns from a large set of randomised experiments how campaign features relate to the measured incremental effect `[E]`. The paper says Meta's Incremental Attribution uses similar approaches, built on features known before and after a campaign across many earlier experiments, and was developed by Meta separately `[E]`. In the paper's own out-of-sample test on incremental conversions per dollar, PIE explained far more of the difference between campaigns than 7-day last-click attribution did (R² of 0.88 against 0.19) `[E]`. The paper predicts per campaign, while Meta describes a prediction per conversion, so "similar" is as far as the sources go `[I]`.

Sources: F45, F43, F44, F46, F39.

Meta also reports that its latest Q4 model rollout gave 24% more incremental conversions than the standard model (post of 28 January 2026) `[M]`. It is Meta's claim about its own product, not an independent test.

Sources: F41.

An attribution model is still a prediction. To measure what ads caused, Meta calls incrementality experiments such as Conversion Lift the best way `[M]`; their statistics belong to the [lift-test card (M-08)](lift-tests.md), and the tool is described in [module 10, section 2.7](../10-measurement.md#27-experiments-conversion-lift-ab-tests-brand-lift-and-holdouts). Media mix modelling is the other route (card M-09, [module 10, section 2.9](../10-measurement.md#29-marketing-mix-modelling-mmm)).

Sources: F47.

### Step 9. Modelled conversions: estimates inside the count

Meta cannot see every conversion. Some cannot be tied to an ad because data is partial or missing. Meta says that in such cases it may use **statistical modelling** to account for some conversions, for example because of changes in how actions can be measured on the web; its modelled metrics leave out the attributed conversions it can count directly `[M]`. We read this as: the counted and the modelled parts do not overlap `[I]`. So, as we write it `[I]`:

> *N* reported = *N*_obs + *N*_mod

Sources: F48, F49.

Ads Manager marks results where modelling may be used, saying the gap in data is likely due to industry or regulatory changes; where modelling is not used, results may not include all conversions `[M]`. Meta publishes no formula, no error range and no share for the modelled part on the pages read `[I]`.

Sources: F50.

**How, in outline.** Meta groups the people whose conversions it can measure with people whose data is missing or partial but who are likely to behave similarly, judged on things such as browser, device, demographics and geography, and models the missing conversions from the measured ones `[M]`. It also models how conversions are shared out among campaigns, ad sets and ads when a level is incomplete `[M]`, so a single ad's number can contain modelling even when the total is well measured `[I]`. Meta says it checks and calibrates the models against "ground truth" data, such as historical data and hold-out groups `[M]`.

Sources: F76, F77, F78.

<!-- worked:modelled -->
**Worked example 8 (illustrative input, not a benchmark).** <!--c:obs-->40<!--/c--> conversions are counted directly and <!--c:mod-->10<!--/c--> are modelled, so <!--c:rep-->50<!--/c--> are reported; the modelled share is <!--c:mod_share-->20%<!--/c-->. On <!--c:mod_spend-->500<!--/c--> dollars of spend the cost per result reads <!--c:cpr_rep-->10<!--/c--> dollars; counting only the direct ones it would read <!--c:cpr_obs-->12.50<!--/c-->. Neither is wrong: one includes an estimate, the other leaves out conversions that happened `[I]`. Meta does not show the split between the two parts in the reports read `[I]`.

Sources: F49.
<!-- /worked:modelled -->

Where modelling and privacy limits show up:

- **Aggregated Event Measurement (AEM)** is Meta's protocol for people on iOS 14 and later. It removes identifiers, adds differential privacy (deliberate statistical noise) and combines data across people before measuring `[M]`. Meta says it helps recover limited measurement of website conversions from iOS 14.5 and later; website events need no set-up, and, for accounts that have the update, the earlier rule of ranking eight events is gone `[M]`. Events sent by the Conversions API may also be processed under its limits `[M]`.
- **App campaigns** measured by AEM report in near real time, with modelling where event data is partial `[M]`.
- **SKAdNetwork** reports to Meta at campaign level. Modelling may spread results down to ad sets and ads, but not when the campaign has a single ad or ad set `[M]`. The API flag `is_conversion_id_modeled` only says whether SKAdNetwork conversion values are modelled `[M]`, so it does not split website results into modelled and counted `[I]`.

Sources: F53, F56, F55, F54, F57, F52, F51.

One thing that is **not** modelling: the Events Manager setting "Measure conversions on customer devices" matches an ad view to a later purchase on the person's own device. It is on by default, is not active for people in the EU and UK, and does not change the attribution window or model `[M]`. It can add counted conversions without adding sales `[I]`.

Sources: F71, F59, F60, F58.

### Step 10. Why the reported number differs

The table lists causes that Meta's pages state. The last column is **our** reading of which way each pushes the number in Meta's reports, compared with the other count named `[I]`.

| Cause | What Meta states | Meta's number compared with the other | Fact |
|---|---|---|---|
| Attributed against all events | Events Manager shows most events received; Ads Manager and Ads Reporting show only those attributed to an ad, without duplicates | Lower than Events Manager | F61 |
| Discarded custom conversions | Events Manager custom conversion counts subtract discarded ones, so they are below standard event counts | Affects Events Manager itself | F62 |
| Across devices | A tool that relies on cookies may not measure cross-device conversions well | Higher | F63 |
| Views without clicks | Some third-party tools struggle to credit a conversion to an impression | Higher | F64 |
| Link click against any click | Before the change rolled out (from March 2026) Meta counted every click type; many other tools count link clicks only | Was higher; meant to be closer now | F69, F11 |
| Ad blockers | The Pixel may not fire | Lower than your own records | F65 |
| Referrer lost | Tools that credit by referrer can under-report, for example when the buyer returns in a new tab | Higher | F66 |
| Different definitions | Platforms may calculate a metric differently | Either way | F67 |
| Limited data sharing | Where sharing is limited, Ads Reporting may receive less | Lower | F67 |
| Shops on Meta | Shop activity may be invisible to third-party tools | Higher | F68 |
| Modelled conversions | Estimates are added where direct counting is impossible | Higher than a tool that counts only what it sees | F49 |
| App partners' windows | Meta's window is generally larger than most mobile measurement partners' | More installs than the partner | F70 |
| Dates | Website purchases are dated by conversion, on-Meta actions by impression; SKAdNetwork by report time | Differs day by day | F30, F32 |
| Model | Incremental attribution counts only conversions judged caused | Lower than standard | F38 |

Sources: F61, F62, F63, F64, F69, F11, F65, F66, F67, F68, F49, F70, F30, F32, F38.

Three causes follow from earlier steps rather than from a Meta list of differences `[I]`: copies that fail to de-duplicate raise the count (Step 2); a wider setting raises it (Step 4); and a day that is still young shows fewer conversions than it will (Step 7).

Sources: F13, F33.

None of these rows answers the other question: how many of the counted sales the ads caused. A conversion can be counted correctly and still have happened without the ad `[I]`.

## 5. What Meta states, what is standard theory, and what is not stated

### 5.1 What Meta states (`[M]`, `[E]`)

- The three attribution models, and the windows and contact kinds of the standard model.
- The default in the Results definition; a different `default` value in the API.
- The de-duplication rule by event name and ID, and its 48 hours.
- The last-touch rule between ads (on an older page).
- The mixed dating rule; SKAdNetwork delays; refresh and the 28 days after which numbers do not change.
- Incremental attribution's purpose, requirements, restrictions and earliest date.
- That some results are modelled, that they are annotated, and the outline of the method.
- The causes of differences in the table of Step 10.

Sources: F1, F2, F6, F7, F13, F30, F32, F33, F35, F37, F50, F74, F76.

### 5.2 Standard theory (`[T]`)

None is needed. The formulas are bookkeeping: membership of a time interval, sums and ratios `[I]`. The statistics of experiments, which would need textbook theory, belong to [M-08](lift-tests.md).

### 5.3 What is not stated

On the pages read, Meta does not state the following `[I]`:

- whether the last-touch rule still works as that older page words it, and how a click on one ad ranks against a later non-link interaction on another;
- whether a window is counted in hours or calendar days;
- the formula, share or error range of modelled conversions;
- how incremental attribution is trained or checked;
- the size of any of the differences in Step 10;
- whether engagement conversions sit inside the view-through number in the three-setting example of Step 5.

## 6. What this means in practice

Each point follows from a step above. `[I]` marks our inference.

1. **Write the setting, date rule and pull date next to every number** `[I]`. Steps 4, 7: each changes the count with no change in sales.
2. **Send the same event ID from browser and server** (Meta's recommended method, Step 2) `[M]`, and check that both copies carry it `[I]`.
3. **Compare settings side by side rather than switching the live setting to make a report look better** (Step 4) `[I]`.
4. **Wait before judging recent days** (Step 7) `[I]`.
5. **Do not mix standard and incremental counts in one total or one ranking** (Step 8); Meta says results across models cannot be compared in the overview table `[M]`.
6. **Expect a gap with your shop or analytics tool, and explain it cause by cause** (Step 10) before changing anything `[I]`.
7. **Do not read an attributed count as proof that the ads caused the sales** `[I]`. Meta calls experiments the best way to test it `[M]` ([card M-08](lift-tests.md)).

Sources: F13, F34, F47.

## 7. Related pages

- [10 Measurement](../10-measurement.md): the settings and screens, incrementality, experiments, geo tests, mix modelling and blended metrics.
- [02 Signals](../02-signals.md): Pixel, Conversions API, matching and de-duplication set-up.
- [01 System model](../01-system-model.md) and [04 Bidding and budget](../04-bidding-budget.md): how the counted conversions feed learning and bidding.
- [Statistics of the learning phase](learning-phase-stats.md): why the number of counted results matters.
- [Lift-test statistics](lift-tests.md) (card M-08) and [media mix modelling with Robyn](robyn-mmm.md) (card M-09): measuring what ads caused.

## 8. Sources

Fact numbers resolve through [`../research/source-maps/maths-attribution.json`](../research/source-maps/maths-attribution.json) to `meta/research/facts.jsonl`.

- Meta Business Help Centre: attribution models and settings; actions attributed to your ad; Results; set up engage-through; incremental attribution (three pages); custom attribution; Aggregated Event Measurement; AEM app reporting; SKAdNetwork reporting; estimated metrics; modelled conversions; how conversions are attributed in Commerce Manager; results calculated differently; conversion count differences with third-party tools; event counts in Ads Manager and Events Manager; on-device measurement. Fact records give the address of each.
- Meta for Business news, 3 March 2026: "Simplifying Ad Measurement for a Social-First World"; Meta news, January 2026, on incremental attribution.
- Meta developer documentation: Conversions API de-duplication, server event parameters, offline events, custom attribution; Ads Insights API, breakdowns and best practices; ad set reference; app events.
- Gordon, Moakler and Zettelmeyer, "Predicted Incrementality by Experimentation (PIE) for Ad Measurement", arXiv 2304.06828, version of 1 April 2026.
- Practitioner: Biddyco, "Meta Attribution in 2026: How It Works and Which Ad Gets Credit".
