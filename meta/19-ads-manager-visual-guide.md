# 19 — Ads Manager step by step: a visual guide to setting up, checking and reading a conversion campaign

Verified on: 2026-12-01 · Tags: see [README](README.md#evidence-tags)

**Where this sits:** Modules 00 to 18 explain how Meta's delivery system works and which decision to take in each situation. This module is the hands-on map: it shows, screen by screen and in the order you meet them, where each of those decisions is made in Meta's own tools, what each control does, and which setting to pick.
**Read first:** [00-foundations](00-foundations.md) (campaign, ad set, ad, the metrics), [03-campaign-structure](03-campaign-structure.md) (objective, conversion location, performance goal, budgets, placements), [17-project-runbook](17-project-runbook.md) (the decision trees that tell you which objective and event to choose).
**After this you can:**
- Open any of Meta's advertising tools from the All tools menu and say what it is for, without searching.
- Walk through the creation of a conversion campaign, naming for every field what it controls, which fields lock after publishing, and which module explains the right choice.
- Find where a control you have read about in another module lives on screen: the 5% placement allowance, the minimum-age control, the attribution setting, the Advantage+ creative toggles, the URL parameters.
- Read a results table: statuses in the Delivery column, columns, breakdowns, the Compare attribution settings dialog, Account overview and the opportunity score.
- Check the signal side in Events Manager (dataset, diagnostics, history, the Pixel and Conversions API settings) and the audience side in Audiences, and run a ten-minute account check from these screens.
- Say which screens this guide could not show, and why.

**How to read this module.** The screens were observed in one live account on 1 December 2026, read-only, and every picture was redacted afterwards: names, numbers, dates, identifiers and images were blacked out and show as grey boxes marked "redacted" (UI, 1 December 2026). Meta rolls out changes gradually and account by account, so your layout may differ from the pictures, a control may have moved, and a label may read differently; the pictures show one account at one moment. Where a picture and Meta's help pages disagree, the step says so. Each statement about a screen carries the tag `(UI, 1 December 2026)`. A statement about Meta's documented rule carries `[M]` and a link to the module that explains it. Our own advice carries `[I]`. Statements that came from Meta's AI assistant carry `[A]` and appear only in section 4.

## 1. The idea in plain words

Imagine you are handed the keys to a large building you have never entered. Before you change anything you need a floor plan: which room holds what, and which doors are locked once you are inside. That is what this module is.

Meta's advertising tools are several rooms under one roof. The main room is **Ads Manager**. It has three floors, one above the other: the campaign (what result you want and how much you will spend), the ad set (who may see the ads, where, when, and which action Meta should look for) and the ad (what people actually see and where the click leads). Almost everything you decide in the other modules is a setting on one of these three floors.

Next to it is **Events Manager**, the room where the shop's own signals arrive: each purchase, each page view, sent from the website or the server. Without it the ad set cannot be told what to look for, so you visit it before you build anything. **Audiences** keeps the lists of people you have built, such as past buyers or site visitors. **Experiments** runs fair tests. **Commerce Manager** holds the product catalog, which only matters when ads show products from a feed. **Advertising settings** holds rules that apply to every campaign in the account, so that nobody has to remember them each time.

Why a picture for every step? Because the same word appears in three places and means three things, and because a beginner cannot tell which field is the important one. So every step in section 2 has the same four parts: what you see, what each control does, what to choose, and the mistakes people make there. Where a screen could not be shown, the text says so and describes the control from Meta's documented pages.

One warning before you start. Opening these screens costs nothing. Pressing **Publish** can start spending money. Everything in this module was looked at without publishing, saving or changing anything, and you can do the same in your own account: you can open a draft, read every field and close it.

### Key terms used in this module

Every term below is defined in the glossary and in the module named beside it; this module defines none of its own.

- **Three levels of Ads Manager.** [**Campaign**](14-glossary.md#campaign), [**ad set**](14-glossary.md#ad-set), [**ad**](14-glossary.md#ad): [00 §2.4](00-foundations.md#24-the-campaign--ad-set--ad-hierarchy). The tool itself: [**Ads Manager**](14-glossary.md#ads-manager) ([00 §2.6](00-foundations.md#26-a-tour-of-ads-manager)).
- **The three settings of a conversion campaign.** [**Objective**](14-glossary.md#objective), [**conversion location**](14-glossary.md#conversion-location), [**performance goal**](14-glossary.md#performance-goal): [03 §2.1](03-campaign-structure.md#21-the-three-settings-that-define-a-conversion-campaign), [03 §2.2](03-campaign-structure.md#22-conversion-locations-and-destinations), [03 §2.3](03-campaign-structure.md#23-performance-goals-and-what-delivery-optimises-for).
- **Where the signal comes from.** [**Events Manager**](14-glossary.md#events-manager), [**dataset**](14-glossary.md#dataset), [**Meta Pixel**](14-glossary.md#meta-pixel), [**Conversions API**](14-glossary.md#conversions-api), [**custom conversion**](14-glossary.md#custom-conversion), [**deduplication**](14-glossary.md#deduplication), [**Event Match Quality**](14-glossary.md#event-match-quality): [02 §2.5](02-signals.md#25-datasets), [02 §2.6](02-signals.md#26-the-conversions-api-what-it-is-why-it-exists-and-the-four-setup-options), [02 §2.10](02-signals.md#210-deduplication-counting-one-purchase-once), [02 §2.11](02-signals.md#211-event-match-quality-advanced-matching-coverage-freshness-diagnostics-and-test-events).
- **Money.** [**Campaign budget**](14-glossary.md#campaign-budget), [**ad set budget**](14-glossary.md#ad-set-budget), [**daily budget**](14-glossary.md#daily-budget), [**lifetime budget**](14-glossary.md#lifetime-budget), [**bid strategy**](14-glossary.md#bid-strategy), [**cost per result goal**](14-glossary.md#cost-per-result-goal), [**value rule**](14-glossary.md#value-rule): [04 §2.2](04-bidding-budget.md#22-the-five-bid-strategies-one-by-one), [04 §2.4](04-bidding-budget.md#24-value-rules), [04 §2.6](04-bidding-budget.md#26-budgets).
- **Counting.** [**Attribution setting**](14-glossary.md#attribution-setting), [**attribution model**](14-glossary.md#attribution-model), [**attribution window**](14-glossary.md#attribution-window), [**incremental attribution**](14-glossary.md#incremental-attribution): [10 §2.2](10-measurement.md#22-attribution-settings), [10 §2.6](10-measurement.md#26-incremental-attribution).
- **Who and where.** [**Advantage+ audience**](14-glossary.md#advantage-audience), [**audience control**](14-glossary.md#audience-control), [**audience suggestion**](14-glossary.md#audience-suggestion), [**custom audience**](14-glossary.md#custom-audience), [**saved audience**](14-glossary.md#saved-audience), [**placement**](14-glossary.md#placement), [**special ad category**](14-glossary.md#special-ad-category): [05 §2.2](05-audiences.md#22-advantage-audience-controls-and-suggestions), [05 §2.3](05-audiences.md#23-audience-controls-ad-set-and-account-level-age-location-language-device), [05 §2.4](05-audiences.md#24-custom-audiences-every-type-retention-windows-rules-customer-lists), [03 §2.8](03-campaign-structure.md#28-placements), [13 §2.2](13-policy-privacy.md#22-special-ad-categories).
- **The ad.** [**Advantage+ creative**](14-glossary.md#advantage-creative), [**dynamic creative**](14-glossary.md#dynamic-creative), [**partnership ad**](14-glossary.md#partnership-ad): [06 §2.4](06-creative.md#24-advantage-creative-enhancements-generative-ai-defaults-switching-off-labels), [06 §2.5](06-creative.md#25-flexible-ads-dynamic-creative-and-placement-asset-customisation), [06 §2.6](06-creative.md#26-partnership-ads).
- **Reading results.** [**Delivery column**](14-glossary.md#delivery-column), [**learning phase**](14-glossary.md#learning-phase), [**learning limited**](14-glossary.md#learning-limited), [**result**](14-glossary.md#result), [**cost per result**](14-glossary.md#cost-per-result): [00 §2.10](00-foundations.md#210-ad-review-and-delivery-statuses), [01 §2.7](01-system-model.md#27-the-learning-phase).

## 2. Step by step

The steps follow the order in which a beginner meets the screens: finding the tools (2.1), creating a campaign (2.2 to 2.9), reading results (2.10), the signal and audience rooms (2.11 and 2.12), tests and account-wide settings (2.13 and 2.14), and a ten-minute check that ties them together (2.15). One rule applies throughout: **a control that looks greyed out may be locked by publishing** (2.4 shows which ones), so the safe habit is to read the whole editor before you publish and to change nothing you do not understand.

### 2.1 Finding your way

#### 2.1.1 The All tools menu

![The All tools menu open over the Ads Manager table, with a search box, a Frequently used row and the Manage and Advertise lists](assets/ui/19-ads-manager-all-tools-menu.png)

**What you see.** A panel titled "All tools" slides over the left of the Ads Manager page. At the top is a search box ("Search all tools for keywords"), then a row called "Frequently used" with six icons (Ads Manager, Events Manager, Automated rules, Audiences, Content, Ads Reporting), then two lists side by side: "Manage" (Apps, Billing and payments, Brand Rights Protection, Brand safety and suitability, Business Support Home, Business Apps, Store Locations, Business settings, Collaboration Center, Invoices and more) and "Advertise" (Ad account settings, Ads, Ad limits per Page, Ads Manager, Advertising settings, Audiences, Automated rules, Reach Planner, Creative Hub, Instant Forms and more) (UI, 1 December 2026). The menu opens from the icon with three horizontal lines at the bottom of the narrow left rail (UI, 1 December 2026). The list continues below the visible part; other sections seen in the same menu on the same date were "Analyze and report" (Ads Reporting, Experiments, Insights and others) and "Sell products and services" (Commerce Manager) (UI, 1 December 2026).

**What each control does.**
- *Search box:* finds a tool by keyword (UI, 1 December 2026).
- *Frequently used:* shortcuts to the tools this account opens most (UI, 1 December 2026).
- *Advertise > Ads Manager:* the three-level table where campaigns are built and read (UI, 1 December 2026); [00-foundations](00-foundations.md) [00 §2.6](00-foundations.md#26-a-tour-of-ads-manager) describes it `[M]`.
- *Advertise > Advertising settings:* account-wide defaults, covered in 2.14 (UI, 1 December 2026).
- *Advertise > Audiences:* your saved lists, covered in 2.12 (UI, 1 December 2026).
- *Advertise > Events Manager:* where the website and server signals arrive, covered in 2.11 (UI, 1 December 2026).
- *Manage > Business Support Home:* where Meta shows rejection reasons and account restrictions `[M]` ([00 §2.10](00-foundations.md#210-ad-review-and-delivery-statuses), [13 §2.9](13-policy-privacy.md#29-account-quality-restrictions-appeals-and-circumvention)).
- *Manage > Billing and payments:* payment method and spending limits `[M]` ([00 §2.9](00-foundations.md#29-budgets-and-billing-basics)).
- *Analyze and report > Experiments, and Sell products and services > Commerce Manager:* see 2.13 and the note on Commerce Manager in section 5.

**What to choose.** Learn four doors first: Ads Manager, Events Manager, Audiences, Advertising settings. `[I]` The deciding order for a new account is signal first, then audience and account defaults, then the campaign ([17 §2.1](17-project-runbook.md#21-tree-0-which-objective-which-optimisation-event), [12 §2.1](12-playbooks.md#21-readiness-checklist-before-spending)).

**Common mistakes.** Looking for a setting in Ads Manager that lives in Advertising settings or Events Manager (the account-wide minimum age and the dataset settings are examples); using the Business settings entry, which controls who has access, when you wanted Advertising settings, which controls how ads are built.

Sources: T15 ui UI5-F33; T00 ui UI3-F18–F21; official#F140–F146.

#### 2.1.2 The campaigns table, the toolbar and the Meta AI assistant panel

![Ads Manager Campaigns tab with the Meta AI business assistant panel open on the right: a question box, Add file, Select ad, suggestions and a scheduled task](assets/ui/22-ads-manager-meta-ai-assistant-panel.png)

**What you see.** The page title "Campaigns" has a small "Beta" tag, followed by an "Opportunity score" drop-down showing a circled number, a refresh button, a greyed button "Review and publish" and a three-dot menu (UI, 1 December 2026). Below are saved-view tabs ("All ads", "Actions", "ROAS reporting", "Active ads", "Had delivery", "See more") and a blue "Create a view" button, then a search bar ("Describe what you're looking for") (UI, 1 December 2026). Three tabs, "Campaigns", "Ad sets" and "Ads", choose which of the three floors the table shows (UI, 1 December 2026). The toolbar has "Create", "Duplicate", "Edit", "A/B test", "More", and on the right icon buttons for Priorities, Filter, Columns, Breakdown, Groups, Reports, Export and charts (UI, 1 December 2026). The column headers visible are Off/On, Campaign, Delivery, Actions, Attribution setting, Results and Cost per result (UI, 1 December 2026). A row called "Priorities (Beta)" says "No notable trends right now" (UI, 1 December 2026). On the right edge, a panel titled "Meta AI business assistant" is open: a question box ("Ask a question..."), two buttons "Add file" and "Select ad", a "Suggestions" heading with three suggested questions (redacted), and a "Scheduled tasks" item "Get a campaign snapshot" that reads "a quick read on your top and underperforming campaigns every 3 days" (UI, 1 December 2026). A round coloured icon at the lower right opens the panel (UI, 1 December 2026).

**What each control does.**
- *Campaigns / Ad sets / Ads tabs:* switch the level of the table; selecting a row at one level and clicking the next tab shows only its children (UI, 1 December 2026); the hierarchy is in [00 §2.4](00-foundations.md#24-the-campaign--ad-set--ad-hierarchy) `[M]`.
- *Off/On switch per row:* turns that campaign, ad set or ad on or off (UI, 1 December 2026).
- *Create:* opens the objective dialog (2.2) (UI, 1 December 2026).
- *Duplicate and Edit:* grey until a row is ticked (UI, 1 December 2026).
- *A/B test:* starts an [06 §2.7](06-creative.md#27-creative-testing-ab-tests-the-creative-testing-feature-and-how-to-design-a-valid-test) test from the selected item `[M]`.
- *Review and publish:* collects edits you made but have not published; here it is greyed out because there was nothing waiting (UI, 1 December 2026). Inside an editor the footer offers "Close", "Discard draft" and "Publish" (picture in 2.3.1). Close leaves an editor without publishing anything `[I]`.
- *Meta AI business assistant:* answers questions in plain language about the account and about Meta's tools; its suggested questions are built from the account (UI, 1 December 2026). Its answers are not Meta's documentation; section 4.2 lists answers we asked it and checks them against Meta's screens and pages `[A]`.

**What to choose.** Start with the Campaigns tab for budget questions and the Ads tab for creative questions `[I]` ([00 §2.6](00-foundations.md#26-a-tour-of-ads-manager)). Use the assistant for orientation and check anything it says against a Meta help page or a screen before acting `[I]` ([13 §2.11](13-policy-privacy.md#211-the-meta-ai-business-assistant-and-the-ai-connectors)).

**Common mistakes.** Pressing Publish while an editor is still open on a campaign you meant only to read; reading the "Priorities" strip as a verdict (it says "no notable trends" when it has nothing to show); trusting an assistant answer that cites a page you cannot find.

Sources: T00 ui UI3-F1–F10; T15 ui UI5-F34.

### 2.2 Creating a campaign: the objective dialog

![The Create dialog on the Create new campaign tab: Collaborative Ads switch, buying type, the six objectives and Cancel and Continue buttons](assets/ui/30-create-objective-dialog.png)

**What you see.** Clicking "Create" in the toolbar opens a window with two tabs, "Create new campaign" and "New ad set or ad" (UI, 1 December 2026). On the first tab, from top to bottom: a switch "Collaborative Ads" (Off); a drop-down "Choose a buying type" showing "Auction"; the list "Choose a campaign objective" with six round buttons (Awareness, Traffic, Engagement, Leads, App promotion, Sales); a link "About campaign objectives"; and the buttons "Cancel" and "Continue", where Continue stays pale until an objective is chosen (UI, 1 December 2026). The empty right-hand panel says the objective is the business goal you hope to achieve and invites you to hover over each one (UI, 1 December 2026).

![The same dialog while the pointer rests on Sales: a short description and a row of "Good for" chips appear on the right](assets/ui/30b-create-objective-hover-sales-description.png)

Hovering over Sales fills the right-hand panel with a heading, the sentence "Find people likely to purchase your product or service", and a "Good for" row of chips: Conversions, Catalog sales, "Messenger, Instagram and WhatsApp" and a fourth chip cut off at the edge of the panel (UI, 1 December 2026).

**What each control does.**
- *Tab "New ad set or ad":* adds an ad set or an ad to an existing campaign instead of creating a campaign (UI, 1 December 2026).
- *Collaborative Ads:* a switch for ads that promote another business's products through a shared catalog (UI, 1 December 2026); the mechanism is in [07 §2.9](07-catalog-commerce.md#29-collaborative-ads) `[M]`.
- *Buying type "Auction":* the way ad space is sold; almost every advertiser uses the auction ([03 §2.1](03-campaign-structure.md#21-the-three-settings-that-define-a-conversion-campaign)) `[M]`.
- *Objective list:* the first of the three settings that define a conversion campaign. The objective is a menu, not an engine: it decides which conversion locations, goals and ad types will be offered later, while the performance goal chosen in the ad set decides who delivery looks for `[M]` ([03 §2.1](03-campaign-structure.md#21-the-three-settings-that-define-a-conversion-campaign)).
  - *Awareness, Traffic, Engagement:* reach, clicks or interactions; not conversion objectives `[M]` ([00 §2.5](00-foundations.md#25-the-six-objectives)).
  - *Leads:* people who leave their details, through instant forms, a website, calls or messages `[M]` ([08 §2.1](08-leads-messaging.md#21-why-a-lead-campaign-is-a-different-problem-from-a-sales-campaign)).
  - *App promotion:* installs and in-app actions `[M]` ([09 §2.1](09-app.md#21-what-has-to-exist-before-a-campaign-can-optimise-for-installs)).
  - *Sales:* purchases or other conversions on a website, in an app, in a shop or in a messaging chat `[M]` ([03 §2.1](03-campaign-structure.md#21-the-three-settings-that-define-a-conversion-campaign)).
- *Continue:* closes the dialog and opens the campaign editor (not captured, below).

**What to choose.** For a shop that sells online, Sales; for a business that sells by phone call or quote, Leads; for an app, App promotion. `[I]` The full decision, including which event to optimise for, is Tree 0 in [17 §2.1](17-project-runbook.md#21-tree-0-which-objective-which-optimisation-event). Choose the objective by the goal it will allow in the ad set, not by its name [03 §2.1](03-campaign-structure.md#21-the-three-settings-that-define-a-conversion-campaign).

**Not captured: what happens after Continue.** The creation flow that opens after Continue could not be shown, because the visit was read-only and nothing was created; the pictures in 2.3 to 2.9 come from the editors of campaigns that already existed, and some fields in them are locked in a way a new campaign's are not. From Meta's documented pages in the modules `[M]`: after Continue you land in a single streamlined editor in which a campaign for Sales, Leads or App promotion starts with Advantage+ on, so that its budget, audience and placement sections each show "Advantage+ on" by default; you then name the campaign, choose the budget strategy, and move down to the ad set (conversion location, goal, budget, audience, placements) and the ad ([03 §2.4](03-campaign-structure.md#24-what-makes-a-campaign-advantage-and-the-retirement-of-the-legacy-types)). Starting a Leads campaign starts an Advantage+ leads campaign (April 2026 Help Centre notice) `[M]`. While you draft, a campaign score predicts how optimised the campaign is `[M]`. The conversion-location and performance-goal lists differ by objective ([03 §2.2](03-campaign-structure.md#22-conversion-locations-and-destinations), [03 §2.3](03-campaign-structure.md#23-performance-goals-and-what-delivery-optimises-for)); their exact appearance on screen is described in 2.4.

**Common mistakes.** Choosing the objective by how it sounds and discovering in the ad set that the goal you wanted is not offered; assuming that an objective alone guarantees purchase-oriented delivery (a Sales campaign optimised for link clicks delivers like a clicks campaign) `[M]` ([03 §2.1](03-campaign-structure.md#21-the-three-settings-that-define-a-conversion-campaign)); following old guides that use the retired objective names.

Sources: ui#UI6-F1; T03 official#F80–F86, F205–F206, F219; changelog#F2, F8; official#F4–F12.

### 2.3 Campaign settings

#### 2.3.1 Name, campaign details and the footer

![The campaign editor: Campaign name with Create template, Campaign details showing Buying type and Campaign objective, a spending limit field loading, and a Live video ad switch](assets/ui/33-campaign-name-details-buying-type-objective.png)

**What you see.** The editor has a narrow strip on the left with a search box and the tree of campaign, ad sets and ads (names blacked out), a centre column of cards, and on the right a collapsed card "Account controls" that reads "None set" (UI, 1 December 2026). A blue-grey banner across the top says that campaigns with more than 200 ads may load slowly and suggests deleting inactive ads, with a "Review" button (UI, 1 December 2026). The centre cards, in order: "Campaign name" with a box and a "Create template" button; "Campaign details" showing "Buying type: Auction" and "Campaign objective: Sales", a link "Show more settings" and, under it, "Campaign spending limit · Optional" (still loading in the picture); a card "Live video ad" with a switch (Off) and the sentence that its suggested settings adjust budget and schedule (UI, 1 December 2026). At the very bottom of the editor a fixed bar reads "By clicking Publish, you acknowledge that your use of Meta's ad tools is subject to our Terms and Conditions", with the buttons "Close", "Discard draft" and "Publish" (UI, 1 December 2026). At the top right is a switch labelled "Off" (for an ad it reads "Ad set off", and for an ended ad set "Completed"); the pictures do not label it, and it appears to be the item's own on/off switch (UI, 1 December 2026).

**What each control does.**
- *Campaign name and Create template:* the name appears in every report; "Create template" lets you save a naming pattern, which appears to be the same feature as "Name templates" in Advertising settings (2.14) `[I]` (UI, 1 December 2026).
- *Buying type and Campaign objective:* read-only here; both were fixed in the dialog of 2.2 (UI, 1 December 2026).
- *Campaign spending limit (optional):* an overall ceiling on what the campaign may spend; it does not change how delivery works, and when it is reached every ad set and ad in the campaign stops `[M]` ([00 §2.9](00-foundations.md#29-budgets-and-billing-basics)). Meta's help pages say a campaign lifetime budget replaces it when Advantage+ campaign budget is on `[M]`.
- *Live video ad:* applies Meta's suggested budget and schedule settings for promoting a live video (UI, 1 December 2026); it is outside this guide's conversion path.
- *Account controls:* the account-wide minimum age and excluded locations or placements, set once in Advertising settings and shown here as "None set" when none exist (UI, 1 December 2026) `[M]` ([03 §2.4](03-campaign-structure.md#24-what-makes-a-campaign-advantage-and-the-retirement-of-the-legacy-types), [05 §2.3](05-audiences.md#23-audience-controls-ad-set-and-account-level-age-location-language-device)).
- *Close, Discard draft, Publish:* Close leaves the editor; Discard draft throws away unpublished edits; Publish makes changes live and may start spending `[I]`.

**What to choose.** Name campaigns with a pattern you can sort by (objective, audience type, date) and save it as a template `[I]` ([17 §2.8](17-project-runbook.md#28-operating-cadence)). Leave Live video ad off unless you are promoting a live video `[I]`.

**Common mistakes.** Editing a live campaign in the editor and then closing the window while thinking the change is saved; renaming campaigns mid-test and losing the thread of a report; treating a spending limit as a bid control (it stops spend, it does not steer cost).

Sources: ui#UI6-F2; T00 official#F208–F209.

#### 2.3.2 Budget strategy: campaign budget or ad set budget

![The Budget card in the campaign editor: Budget strategy with Campaign budget and Ad set budget options, an Ad set budget sharing checkbox and a warning about multiple bid strategies](assets/ui/34-campaign-budget-strategy-section.png)

**What you see.** A card "Budget" with a small label "Advantage+ off" at its right edge. Inside, "Budget strategy" has two boxed choices: "Campaign budget" (with a green note "4.6% lower CPR", meaning cost per result; the picture covers this note) described as "Spend shifts to best opportunities across your campaign. You have the option to set a min/max spending limit for ad sets", and "Ad set budget" (selected here) described as "Set different bid strategies or budget schedules for each ad set", with a checkbox "Ad set budget sharing" (green note "3.3% lower CPR"; covered in the picture), "Share up to 20% of your budget with other ad sets" (UI, 1 December 2026). Under "Eligibility" a warning reads "Campaign has multiple bid strategies" and advises choosing one bid strategy to check delivery optimization eligibility (UI, 1 December 2026).

**What each control does.**
- *Campaign budget:* one central budget that Meta spreads across the ad sets in real time; bid strategy and pacing are then set once for the campaign `[M]` ([03 §2.5](03-campaign-structure.md#25-budget-structure-campaign-budget-ad-set-budgets-and-spend-limits), [04 §2.6.2](04-bidding-budget.md#262-campaign-budget-versus-ad-set-budget)).
- *Ad set budget:* each ad set has its own budget, and different bid strategies or schedules are allowed `[M]` ([04 §2.6.2](04-bidding-budget.md#262-campaign-budget-versus-ad-set-budget)).
- *Ad set budget sharing:* lets Meta move up to 20% of an ad set's budget to other ad sets in the same campaign when that is likely to improve performance `[M]` ([04 §2.6.3](04-bidding-budget.md#263-ad-set-budget-sharing)).
- *Green "lower CPR" notes:* Meta's own figures shown beside each option; the screen gives no method, date or sample for them, so treat them as Meta's claims, not measurements (UI, 1 December 2026) `[M]`.
- *"Advantage+ off" label:* the budget lever of an Advantage+ campaign needs a campaign budget (a single ad set works the same way); several ad sets on ad set budgets switch the label off `[M]` ([03 §2.4](03-campaign-structure.md#24-what-makes-a-campaign-advantage-and-the-retirement-of-the-legacy-types)).
- *Eligibility warning:* the campaign contains ad sets with different bid strategies (UI, 1 December 2026): ad sets with different bid strategies are one of the situations for which Meta says ad set budgets fit [04 §2.6.2](04-bidding-budget.md#262-campaign-budget-versus-ad-set-budget).
- *Spend limits per ad set (minimum and maximum):* appear only when campaign budget is on; Meta recommends as few as possible `[M]` ([04 §2.6.4](04-bidding-budget.md#264-spend-limits)).

**What to choose.** Campaign budget when the ad sets share a goal and you accept an uneven split; ad set budget when ad sets have different goals, bid strategies, schedules or very different audience sizes `[I]` ([03 §2.5](03-campaign-structure.md#25-budget-structure-campaign-budget-ad-set-budgets-and-spend-limits), [17 §2.2](17-project-runbook.md#22-tree-s-sales)).

**Not captured: the campaign-level bid strategy.** The campaign opened here had ad set budgets, so the campaign did not offer a bid-strategy control. With campaign budget on, Meta's documented behaviour is that the bid strategy (highest volume, cost per result goal, ROAS goal or bid cap) is chosen once at campaign level and shared by all ad sets `[M]` ([03 §2.5](03-campaign-structure.md#25-budget-structure-campaign-budget-ad-set-budgets-and-spend-limits)). The ad-set version of the control is in 2.4.2.

**Common mistakes.** Judging an ad set by its share of campaign spend; putting minimum and maximum limits on every ad set until the budget cannot move; changing the budget structure of a running campaign without knowing whether it restarts learning (Meta does not document it) ([03 §2.5](03-campaign-structure.md#25-budget-structure-campaign-budget-ad-set-budgets-and-spend-limits)).

Sources: ui#UI6-F3; T03 official#F54–F58, F114–F119, F143–F155; T04 official-dev#F49.

#### 2.3.3 A/B test switch and audience segment reporting

![The A/B test card with its switch and the Audience segment reporting card listing Engaged audience and Existing customers](assets/ui/35-campaign-ab-test-audience-segment-reporting.png)

**What you see.** Two cards. "A/B test" has a switch (Off) and the text "Help improve ad performance by comparing versions to see what works best. For accuracy, each one will be shown to separate groups of your audience", with a link "About A/B tests". "Audience segment reporting" says "You've defined audience segments in Advertising settings" and lists two expandable rows, "Engaged audience" and "Existing customers", their contents blacked out (UI, 1 December 2026).

**What each control does.**
- *A/B test switch:* starts a split test of this campaign against a version with one changed variable; each version goes to a separate part of the audience so that nobody sees both `[M]` ([06 §2.7](06-creative.md#27-creative-testing-ab-tests-the-creative-testing-feature-and-how-to-design-a-valid-test), [10 §2.7](10-measurement.md#27-experiments-conversion-lift-ab-tests-brand-lift-and-holdouts)). It is the same feature as the "A/B test" button in the table toolbar and the A/B Testing card in Experiments (2.13).
- *Audience segment reporting:* shows which custom audiences define "engaged" and "existing customers" for this account; Meta then splits sales results into new, engaged and existing customers. It is a reporting definition, not a delivery rule `[M]` ([03 §2.7](03-campaign-structure.md#27-audience-segments-the-existing-customer-cap-and-customer-lifecycle)). The definitions are edited in Advertising settings (2.14).

**What to choose.** Switch A/B test on only when you have one hypothesis, one changed variable and the same budget for both versions `[M]` ([10 §2.7](10-measurement.md#27-experiments-conversion-lift-ab-tests-brand-lift-and-holdouts)). Define both segments before you read any "new customer" figure `[I]` ([03 §2.7](03-campaign-structure.md#27-audience-segments-the-existing-customer-cap-and-customer-lifecycle)).

**Common mistakes.** Treating segment reporting as an exclusion (it does not stop ads reaching existing customers; the exclusion belongs in the ad set audience, see 2.7); starting an A/B test with overlapping audiences.

Sources: ui#UI6-F2; modules 03 §2.7, 06 §2.7, 10 §2.7.

#### 2.3.4 Special ad categories

![The Special Ad Categories card with its drop-down "Declare category if applicable" and the explanatory text about ad rejections](assets/ui/31-campaign-special-ad-categories-section.png)

![The Special ad categories list open: Financial products and services, Employment, Housing and a fourth entry partly hidden, with a note and a "Get help declaring categories" link](assets/ui/32-campaign-special-ad-categories-dropdown.png)

**What you see.** At the bottom of the campaign editor, a card "Special Ad Categories" reads "Declare if your ads are related to financial products and services, employment, housing, social issues, elections or politics to help prevent ad rejections. Requirements differ by country", with a link "About Special Ad Categories" and a drop-down "Categories: Declare category if applicable" (UI, 1 December 2026). Opening the drop-down shows tick boxes: "Financial products and services" (described as ads for credit cards, long-term financing, checking and savings accounts, investment services, insurance services or other related financial opportunities), "Employment" (job offers, internships, professional certification programs or other related opportunities), "Housing" (real estate listings, homeowners insurance, mortgage loans or other related opportunities) and a fourth entry, "Social issues, elections or politics", cut off at the edge (UI, 1 December 2026). Below the list: "If none of the categories apply to your ad, you may not need to select a Special Ad Category. If you are unsure, you can also get help declaring categories", with a link "Get help declaring categories" (UI, 1 December 2026).

**What each control does.**
- *The drop-down:* each tick declares that the campaign's ads fall in that category. Declaring removes audience tools that could be used to discriminate: location detail, age, gender, detailed targeting and exclusions, lookalikes and saved audiences are limited, and account-level audience and placement controls do not apply to these ads `[M]` ([13 §2.2](13-policy-privacy.md#22-special-ad-categories), [03 §2.4](03-campaign-structure.md#24-what-makes-a-campaign-advantage-and-the-retirement-of-the-legacy-types)).
- *"Get help declaring categories" link:* opens Meta's own help on whether your ads qualify (UI, 1 December 2026).
- *Scope:* the screen says requirements differ by country (UI, 1 December 2026); Meta's pages tie the limits to the US and its territories, Canada and certain European countries and territories `[M]` ([13 §2.2](13-policy-privacy.md#22-special-ad-categories)).

**What to choose.** Declare the category whenever the product or service is a financial product or service, a job, housing or a social, electoral or political issue, because an undeclared ad can be rejected and the account's standing can suffer `[M]` ([13 §2.2](13-policy-privacy.md#22-special-ad-categories), [13 §2.8](13-policy-privacy.md#28-ad-review-and-the-rejection-reasons-that-matter-for-conversion-ads)). When you are unsure, use the help link before you publish `[I]`. The old value "Credit" is deprecated `[M]`.

**Insurance note.** The screen lists "insurance services" under Financial products and services (UI, 1 December 2026), whereas the help article read for [13 §2.2](13-policy-privacy.md#22-special-ad-categories) names financial products and services without naming insurance; where the two differ, treat the screen's wording as the practical rule for insurance advertisers and read the live help article `[I]`.

**Common mistakes.** Publishing a housing, job or loan campaign without declaring it; declaring a category and then wondering why the age and location controls vanished from the ad set (2.7); relying on a creator's claim about which products count (Meta's own list is on the screen).

Sources: ui#UI6-F4; T12 changelog#F11, F14–F16, F20–F21; official#F38–F41.

### 2.4 Ad set: the conversion section

#### 2.4.1 Conversion location, performance goal, dataset and conversion event

![The Conversion section of an ad set that has been published: Conversion location, Performance goal, Dataset and Conversion event shown as greyed fields, then Attribution model](assets/ui/40-adset-conversion-section.png)

**What you see.** Inside the ad set editor, a card "Conversion" holds, from top to bottom: "Conversion location" (Website, with an info icon); "Performance goal: How you measure success for your ads" (Maximize number of conversions) with a link "About performance goals"; "* Dataset: Track actions that people take on your website" (name blacked out); "* Conversion event: The action you want people to take when they see your ads" (Purchase) with a link "About conversion events"; then "Attribution model" (Standard) (UI, 1 December 2026). All of these boxes are greyed out (UI, 1 December 2026). On the right, an "Estimated audience size" card (figure blacked out) sits under "Account controls" (UI, 1 December 2026).

**What each control does.**
- *Conversion location:* where the person takes the action: website, app, website and app, messaging apps, calls, instant forms and so on. It decides which data source reports the action and which goals are offered `[M]` ([03 §2.2](03-campaign-structure.md#22-conversion-locations-and-destinations)).
- *Performance goal:* the outcome that delivery bids on in the auction; "Maximize number of conversions" looks for people likely to complete the chosen event, while "Maximize value of conversions" bids on the value attached to each event and needs events that carry a value `[M]` ([03 §2.3](03-campaign-structure.md#23-performance-goals-and-what-delivery-optimises-for), [04 §2.3](04-bidding-budget.md#23-value-optimisation)).
- *Dataset:* the container in Events Manager (2.11) that receives the events for this ad set `[M]` ([02 §2.5](02-signals.md#25-datasets)).
- *Conversion event:* the one action the system learns from, here Purchase; it is also the action the Results column counts `[M]` ([03 §2.3](03-campaign-structure.md#23-performance-goals-and-what-delivery-optimises-for), [00 §2.7.3](00-foundations.md#273-results-and-conversions)).
- *Attribution model:* "Standard" means that credit is given by attribution windows (2.4.2); incremental and custom models exist `[M]` ([10 §2.2](10-measurement.md#22-attribution-settings), [10 §2.6](10-measurement.md#26-incremental-attribution)).
- *Why greyed out:* once an ad set is published, the conversion location, performance goal, dataset, conversion event and attribution model cannot be changed, and the screen says so in a tooltip on the attribution model (UI, 1 December 2026, see 2.4.2). To change one of them, duplicate the ad set and edit the copy before publishing `[I]`; the duplicate starts a new learning phase `[M]` ([01 §2.7](01-system-model.md#27-the-learning-phase)).

**What to choose.** Website location with a conversion goal and the Purchase event for an online shop that sends purchases through the Pixel and the Conversions API `[I]` ([17 §2.2](17-project-runbook.md#22-tree-s-sales)); the right event is, in our advice `[I]`, the lowest one in the funnel that can still reach about 50 results a week `[M]` ([03 §2.3](03-campaign-structure.md#23-performance-goals-and-what-delivery-optimises-for), [01 §2.7](01-system-model.md#27-the-learning-phase)).

**Not captured: the conversion-location and performance-goal lists.** Both drop-downs are locked on every published ad set, so they do not open, and no new ad set was created, so their lists could not be shown. Meta's documented lists `[M]`: Sales offers the locations Website, App, Website and app, Website and shop, messaging apps, Calls and Website and in-store; for the Website location the conversion goals are "Maximize number of conversions" and "Maximize value of conversions", with the other goals landing page views, link clicks, daily unique reach and impressions ([03 §2.2](03-campaign-structure.md#22-conversion-locations-and-destinations), [03 §2.3](03-campaign-structure.md#23-performance-goals-and-what-delivery-optimises-for)). Leads and App promotion offer their own lists (same sections). Meta's pages disagree on which goals website-and-instant-forms supports, so read the list in the live ad set ([03 §2.3](03-campaign-structure.md#23-performance-goals-and-what-delivery-optimises-for)).

**Not captured: a catalog ad set.** No ad set that uses a product catalog was opened. In Advantage+ catalog ads, Meta selects the conversion location and the product events must match catalog items by content ID `[M]` ([07 §2.4](07-catalog-commerce.md#24-matching-events-to-items-content-ids-and-the-catalog-match-rate), [07 §2.6](07-catalog-commerce.md#26-advantage-catalog-ads-choosing-products-prospecting-versus-retargeting)).

**Common mistakes.** Picking a location whose events you are not sending; optimising for a cheap proxy such as clicks and judging the result by sales; expecting to edit these fields after publishing; forgetting that the dataset shown here must be the one that really receives the shop's purchases (check in 2.11).

Sources: ui#UI6-F6; T03 official#F80, F83, F137, F186–F203, F246–F255; module 07 §2.4, §2.6.

#### 2.4.2 Attribution model, bid strategy and the cost per result goal

![The lower half of the Conversion section: Attribution model, Bid Strategy set to Cost per result goal with an amount field, a notice that a ROAS goal is now available, Value rules and Show more settings](assets/ui/43-adset-bid-strategy-cost-per-result-goal-value-rules.png)

![The Bid strategy drop-down open: Highest volume, Cost per result goal, ROAS goal (greyed), Other options with Bid cap; a tooltip says the attribution model cannot be changed after publishing](assets/ui/43b-adset-bid-strategy-dropdown-list.png)

**What you see.** Below "Attribution model" (Standard, greyed) comes "Bid Strategy" with a drop-down (here "Cost per result goal") and a box for the amount, contents blacked out; the helper line reads "Meta will aim to get the most purchases and try to keep the average cost around [amount]. Some results may cost more and some may cost less" (UI, 1 December 2026). A notice with a close button says "ROAS goal is now available for Maximize number of conversions" alongside Cost per result goal and Highest volume (UI, 1 December 2026). Then "Value rules" with the text "Enabled: No", a link "Show more settings", and below it a card headed "Dynamic creative" with no content (UI, 1 December 2026). Opening the Bid Strategy drop-down lists "Highest volume: Get the most results or purchase value for your budget", "Cost per result goal: Aim for a certain cost per result while maximizing the volume of results", "ROAS goal: Aim for a certain return on ad spend with flexibility to match your goals" (greyed out), and "Other options" which opens to "Bid cap" (UI, 1 December 2026). A tooltip over the greyed attribution model says "Attribution model cannot be changed after publishing" (UI, 1 December 2026).

**What each control does.**
- *Highest volume:* spends the whole budget to get the most results; cost per result floats with the auction; it is the default and Meta's starting point when you have no cost history `[M]` ([04 §2.2.1](04-bidding-budget.md#221-highest-volume)).
- *Cost per result goal:* a target average cost per optimisation event; the system raises or lowers its bid per auction and keeps the weekly average near the goal. In a competitive market it may spend less than the budget to protect the goal `[M]` ([04 §2.2.3](04-bidding-budget.md#223-cost-per-result-goal)). Meta's starting rule is a goal 10 to 20% above the average cost per result of the last 30 days; for example, a 20 average gives a 22 goal `[M]` ([04 §2.2.3](04-bidding-budget.md#223-cost-per-result-goal)).
- *ROAS goal:* a target return on ad spend (ROAS: purchase value divided by spend); greyed in the list although the notice above announces it (UI, 1 December 2026); the screen does not say why, and Meta's documented requirements are value optimisation and a purchase value sent with each event `[M]` ([04 §2.2.4](04-bidding-budget.md#224-roas-goal)).
- *Bid cap (Other options):* the most the system may bid in an auction; a manual strategy, not a cost cap `[M]` ([04 §2.2.5](04-bidding-budget.md#225-bid-cap)).
- *Value rules:* a line that shows whether a value-rule set is attached; here "Enabled: No" (UI, 1 December 2026); see 2.5.
- *Dynamic creative card:* empty in this account (UI, 1 December 2026); see the "not captured" note in 2.9.
- *Attribution model locked after publishing:* because the model decides which conversions count and are optimised for, changing it would change the meaning of every earlier number `[I]` ([10 §2.2](10-measurement.md#22-attribution-settings)).

**What to choose.** Highest volume first; after about two weeks of history, a cost per result goal set from the observed average, never from the business target `[I]`; judge goal-based strategies on weekly averages and change them no more than weekly `[M]` ([04 §2.2.6](04-bidding-budget.md#226-choosing-and-sequencing)). Which strategy for which situation: Tree S in [17 §2.2](17-project-runbook.md#22-tree-s-sales).

**Common mistakes.** Setting the cost goal at the figure the business wishes for rather than the figure the account achieves; changing it daily; reading unspent budget as a fault rather than as the goal protecting itself; leaving a goal on an ad set that cannot reach about 50 results a week `[M]` ([04 §2.2.3](04-bidding-budget.md#223-cost-per-result-goal)).

Sources: ui#UI6-F5, F6; T04 official#F2–F14, F29–F32, F57–F62, F116–F119.

#### 2.4.3 Show more settings: attribution settings, conversion count and delivery type

![Show more settings opened under the Conversion section: an "engage-through attribution" notice, Attribution settings, Conversion count, Delivery type, and the start of Budget and schedule](assets/ui/44b-adset-attribution-settings-conversion-count-delivery-type.png)

**What you see.** After clicking "Show more settings", a collapsed notice "Introducing engage-through attribution", then three read-only lines: "Attribution settings: 7-day click, 1-day engagement, 1-day view"; "Conversion count: All conversions"; "Delivery type: Standard" (UI, 1 December 2026). Under them, the empty "Dynamic creative" card and the beginning of "Budget & schedule" (UI, 1 December 2026).

**What each control does.**
- *Attribution settings:* the rule for which ad contacts count and for how long: 7 days after a click, 1 day after an engagement such as a like, share, save, comment or a video played for at least 5 seconds (called engage-through), and 1 day after an impression `[M]` ([10 §2.2](10-measurement.md#22-attribution-settings)). The three together are the default in Meta's definition of the Results metric `[M]` ([10 §2.2](10-measurement.md#22-attribution-settings)). The attribution setting steers what the learning phase learns from, so it is part of the optimisation, not only of the report `[M]`.
- *Engage-through notice:* announces the March 2026 redefinition, after which click-through counts only link clicks for website conversions and other interactions moved to engage-through `[M]` ([10 §2.2](10-measurement.md#22-attribution-settings)).
- *Conversion count:* here "All conversions", meaning every conversion is counted; the sources read do not document the alternative choice, which the Compare attribution dialog also lists (2.10) (UI, 1 December 2026).
- *Delivery type:* "Standard" is Meta's default pacing, which adjusts the bid over the day for smooth delivery; accelerated delivery is a different option Meta's developer pages describe `[M]` ([01 §2.6](01-system-model.md#26-pacing-and-daily-spend)).

**What to choose.** Leave the attribution setting at Meta's default unless you have a measured reason, and write down which setting you judge by before launch `[I]` ([12 §2.1](12-playbooks.md#21-readiness-checklist-before-spending), [10 §2.2](10-measurement.md#22-attribution-settings)). Leave Delivery type on Standard; accelerated delivery spends faster and does not fix a low bid `[M]` ([01 §2.6](01-system-model.md#26-pacing-and-daily-spend)).

**Common mistakes.** Comparing ad sets that have different attribution settings as if the numbers meant the same thing; judging a change in results that began in March 2026 without allowing for the redefinition; changing the setting to make a report look better.

Sources: ui#UI6-F7; T10 official#F33–F39, F88–F93; module 01 §2.6.

### 2.5 Ad set: value rules

![Advertising settings, upper part: Shortcuts for Engaged audience, Existing customers, Audience controls and Placement controls, then a Your business row with the Account controls and Value rules cards](assets/ui/74-advertising-settings-top-shortcuts-business.png)

**What you see.** Value rules appear in three places. (1) In the ad set's Conversion card, a line "Value rules" with the text "Enabled: No" (picture in 2.4.2) (UI, 1 December 2026). (2) In the ad set's Placements card, a collapsible "Placement value rules" with the sentence "Prioritize the placements that matter most to your business by adjusting bids for them" and a button "Create a rule set" (picture in 2.8) (UI, 1 December 2026). (3) In Advertising settings, under "Your business", a card "Value rules": "Create rules to tell us how much more certain audiences, placements and conversion locations are worth to your business", with the status "No rule sets created" (the picture above) (UI, 1 December 2026). Reporting also offers "Value rules" as a breakdown, for ads and ad sets only (picture in 2.10) (UI, 1 December 2026).

**What each control does.**
- *The rule set in Advertising settings:* a rule set is saved on the ad account and then attached to ad sets, where it appears as the "Value rules" line `[M]` ([04 §2.4](04-bidding-budget.md#24-value-rules)). A rule has between one and four criteria (the list is age, gender, operating system type, device platform, location, placement and audience label; one Meta page also lists conversion location), and an adjustment: an increase of 1 to 1,000% or a decrease of 1 to 90% `[M]` ([04 §2.4](04-bidding-budget.md#24-value-rules)). A set can hold up to 10 rules `[M]` ([04 §2.4](04-bidding-budget.md#24-value-rules)).
- *How a rule acts:* it multiplies the bid for matching people by a fixed percentage, so those people win more or fewer auctions; if several rules match one person, only the first applicable rule adjusts the bid `[M]` ([04 §2.4](04-bidding-budget.md#24-value-rules)). Meta notes that conversions may rise from the favoured people while overall cost per result may rise too `[M]`.
- *Placement value rules:* the same mechanism with the placement as the criterion (UI, 1 December 2026).
- *Breakdown "Value rules":* splits results by the rule that applied, and only appears for items that have a rule set attached `[M]` ([04 §2.4](04-bidding-budget.md#24-value-rules)).
- *Rule sets with more than two criteria, custom age ranges and some placements:* editable only through the API, read-only in the interface `[M]` ([04 §2.4](04-bidding-budget.md#24-value-rules)).

**What to choose.** Skip value rules until you have evidence, from your own customer value data, that a group (an age band, an operating system, a region) is worth a different amount; then start with one rule and a modest premium `[I]` ([04 §2.4](04-bidding-budget.md#24-value-rules)). Where the law requires a limit, use an audience control, not a value rule `[M]` ([04 §2.4](04-bidding-budget.md#24-value-rules)). Meta's pages do not say which bid strategies accept value rules. Meta's pages disagree on the account limit: the developer page read in full on 1 December 2026 says 6 rule sets per account, an earlier partial reading of a developer page said 20 `[M]` ([04 §2.3](04-bidding-budget.md#23-value-optimisation)).

**Common mistakes.** Stacking rules and expecting the percentages to multiply (only the first applies); giving a premium to a group that is most of the audience, which can use up the budget early in the day `[P]`; applying rules without proof that the groups differ in value; confusing value rules with the older bid multipliers (an ad set cannot use both) `[M]` ([04 §2.4](04-bidding-budget.md#24-value-rules)).

Sources: ui#UI6-F5, F24; T04 official#F45–F55, F83–F91; practitioner#F146–F149.

### 2.6 Ad set: budget and schedule

![The Budget and schedule card: Budget strategy set to Daily budget with an amount, a note that spending may be higher some days and lower on others, a budget recommendation with an Apply recommended budget button, and Schedule start and end dates](assets/ui/46-adset-budget-and-schedule.png)

![The Schedule area with Show more settings opened, showing Budget scheduling with "None selected", and the start of the Audience card](assets/ui/46b-adset-schedule-more-settings-budget-scheduling.png)

**What you see.** A card "Budget & schedule". "Budget strategy" shows a drop-down ("Daily budget") followed by an amount box (blacked out); below them a line about the maximum spend per day and per week (blacked out) and the sentence "Spending may be higher some days and lower on others" (UI, 1 December 2026). A green-edged card "Budget recommendation based on similar businesses" (its figures blacked out) has a button "Apply recommended budget" (UI, 1 December 2026). Under "Schedule" are "Start date" and "End date" boxes (blacked out) and a link "Show more settings" (UI, 1 December 2026). Opening it adds "Budget scheduling" with the text "None selected" (UI, 1 December 2026).

**What each control does.**
- *Budget strategy drop-down:* chooses between a daily budget and a lifetime budget (only the daily choice is on screen; the list was not opened) (UI, 1 December 2026). A daily budget is an average over a week, not a hard cap: a day can run up to 75% above it, and the week is capped at seven times the daily amount; a lifetime budget is a hard cap on the whole run `[M]` ([03 §2.5](03-campaign-structure.md#25-budget-structure-campaign-budget-ad-set-budgets-and-spend-limits), [01 §2.6](01-system-model.md#26-pacing-and-daily-spend), [04 §2.6.1](04-bidding-budget.md#261-daily-and-lifetime-budgets-and-changing-them)).
- *The "higher some days" note:* the 75% rule in plain words (UI, 1 December 2026) `[M]` ([01 §2.6](01-system-model.md#26-pacing-and-daily-spend)).
- *Budget recommendation based on similar businesses:* a benchmark that compares your budget with that of similar advertisers; the screen says nothing about how it is computed, no Meta page read documents the calculation, and Meta's AI assistant gave a formula for it that we could not confirm (4.2) (UI, 1 December 2026). Applying it changes the budget immediately, so do not press it without comparing with your own arithmetic `[I]`.
- *Start date and End date:* when delivery may begin and stop; with no end date a daily-budget ad set keeps running until you stop it `[M]` ([04 §2.6.1](04-bidding-budget.md#261-daily-and-lifetime-budgets-and-changing-them)). An ad whose ad set has ended cannot be edited until the end date is extended or the ad is duplicated into a new ad set (2.9.1) `[M]`.
- *Budget scheduling:* raises the budget for chosen high-demand periods; it works with daily budgets only, allows up to 50 periods, and a period's total cannot exceed 8 times the daily budget `[M]` ([04 §2.7](04-bidding-budget.md#27-budget-scheduling-and-ad-scheduling)). Whether a scheduled increase restarts learning is not documented `[M]` ([04 §2.7](04-bidding-budget.md#27-budget-scheduling-and-ad-scheduling)).
- *Ad scheduling (hours and days):* not on this card; it requires a lifetime budget `[M]` ([04 §2.7](04-bidding-budget.md#27-budget-scheduling-and-ad-scheduling)).
- *Three different "limits":* the ad set spend limits (2.3.2), the account spending limit and Meta's own daily spending limit, which starts low and rises with history; ads stop for the day at whichever applies first `[M]` ([04 §2.6.4](04-bidding-budget.md#264-spend-limits)).

**What to choose.** Size the daily budget by the learning arithmetic: about 50 times the cost per result divided by 7, which is about 7.1 times the cost per result; with a cost per result goal, at least 5 times the goal `[M]` `[I]` ([04 §2.6.5](04-bidding-budget.md#265-minimum-budgets-and-the-learning-arithmetic), [01 §2.7](01-system-model.md#27-the-learning-phase)). Example: at a cost per result of 30, one ad set needs about 50 × 30 ÷ 7 = 214 per day to reach 50 results in a week `[I]`. Use a daily budget unless you need a hard total or hour-by-hour scheduling `[I]` ([12 §2.2](12-playbooks.md#22-launching-a-sales-campaign)).

**Common mistakes.** Treating a day that spends 75% more as an error; applying the recommended budget without the arithmetic; changing the budget several times a day (Meta advises avoiding sudden spikes) `[M]` ([03 §2.5](03-campaign-structure.md#25-budget-structure-campaign-budget-ad-set-budgets-and-spend-limits)); setting an end date by accident and finding the ads uneditable later.

Sources: ui#UI6-F8; T03 official#F54–F58, F114–F119; T04 official#F40–F44, F98–F99, F124–F127; modules 01 §2.6, 04 §2.6.4–2.6.5.

### 2.7 Ad set: audience

#### 2.7.1 The audience card, controls and suggestions

![The Audience area: Use a saved audience, a note about one additional task, Controls with Locations, Minimum age and Language, and the Suggest an audience heading, beside an estimated audience size panel](assets/ui/47-adset-advantage-audience-controls-locations-age-language.png)

**What you see.** The Audience card opens with the sentence "We'll automatically reach people most likely to respond. Suggestions can be changed to controls to limit ads to specific audiences", a link "About audiences" and a small label "Advantage+ off" (UI, 1 December 2026). Below, a drop-down "Use a saved audience" (name blacked out) and a notice "There is 1 additional task to review" with a button "Review requirements" (UI, 1 December 2026). Then a block "Controls: Limit where your ads can be shown", with a chip "No advertising settings set", and three fields: "Locations" (blacked out), "Minimum age" (18) and "Language" (a list of languages, not named here) (UI, 1 December 2026). Under a rule, "Suggest an audience" with the sentence "We'll reach people beyond these settings when it's likely to improve performance" (UI, 1 December 2026). On the right, "Estimated audience size" (figure blacked out) carries the note "Estimates don't include Advantage+ audience options and may vary significantly over time" (UI, 1 December 2026).

**What each control does.**
- *Controls block:* hard limits that the system will not cross: locations, minimum age, languages and custom-audience exclusions `[M]` ([05 §2.2](05-audiences.md#22-advantage-audience-controls-and-suggestions), [05 §2.3](05-audiences.md#23-audience-controls-ad-set-and-account-level-age-location-language-device)).
- *Chip "No advertising settings set":* no account-level audience controls exist, so nothing from Advertising settings is being applied here (UI, 1 December 2026); this agrees with the "Audience controls: Not defined" card in 2.14 `[I]`; account controls are explained in [05 §2.3](05-audiences.md#23-audience-controls-ad-set-and-account-level-age-location-language-device) `[M]`.
- *Locations:* people who live in, recently were in, or often visit the places chosen; nothing is delivered outside them unless "Reach more people likely to respond to your ads" is ticked `[M]` ([05 §2.3](05-audiences.md#23-audience-controls-ad-set-and-account-level-age-location-language-device)).
- *Minimum age:* with Advantage+ audience it can be set only between 18 and 25, and the maximum is fixed at 65+ `[M]` ([05 §2.3](05-audiences.md#23-audience-controls-ad-set-and-account-level-age-location-language-device)).
- *Language:* a hard limit that Advantage+ audience does not widen `[M]` ([05 §2.3](05-audiences.md#23-audience-controls-ad-set-and-account-level-age-location-language-device)).
- *Suggest an audience:* inputs you add here (custom audiences to include, lookalikes, age range, gender, detailed targeting) are hints; delivery starts with matching people and goes beyond them when the system predicts better results `[M]` ([05 §2.2](05-audiences.md#22-advantage-audience-controls-and-suggestions)).
- *Use a saved audience:* loads a saved set of inputs; Meta updates saved audiences automatically when a special ad category is declared `[M]` ([13 §2.2](13-policy-privacy.md#22-special-ad-categories)).
- *"Advantage+ off" label:* the audience lever of an Advantage+ campaign needs Advantage+ audience in at least one ad set, with inputs acting only as suggestions; the sources do not say what switched it off in this ad set `[M]` ([03 §2.4](03-campaign-structure.md#24-what-makes-a-campaign-advantage-and-the-retirement-of-the-legacy-types)).
- *Estimated audience size:* excludes Advantage+ audience options (UI, 1 December 2026), so it probably understates the real reach `[I]`.

**What to choose.** Put what must never be broken (minimum age for the product, countries you cannot serve, the list of past purchasers) in controls or in account-level controls; put what you merely believe helps in suggestions `[I]` ([05 §2.2](05-audiences.md#22-advantage-audience-controls-and-suggestions), [05 §2.7](05-audiences.md#27-excluding-existing-customers-prospecting-and-retargeting)). Which audience structure for which situation: [17 §2.2](17-project-runbook.md#22-tree-s-sales).

**Common mistakes.** Adding "Women" as a suggestion and expecting no men; expecting a custom audience added as a suggestion to receive all the spend; assuming account controls reach special-category ads (they do not) `[M]` ([05 §2.2](05-audiences.md#22-advantage-audience-controls-and-suggestions), [05 §2.3](05-audiences.md#23-audience-controls-ad-set-and-account-level-age-location-language-device)).

Sources: ui#UI6-F9; T05 official#F1–F14, F19–F27, F76–F80, F108–F113.

#### 2.7.2 What a saved audience contains, and how suggestions are marked

![An audience summary listing Locations, Age, Custom audiences, Detailed targeting and Language, with the Use a saved audience drop-down above](assets/ui/48-adset-audience-saved-locations-age-custom-detailed-language.png)

![A note that detailed targeting inclusions are a suggestion, a Remove saved audience button, and the Ad transparency card](assets/ui/48b-adset-audience-suggestion-note-ad-transparency.png)

![A saved audience block with Age and a Custom audience list blacked out, with Edit and Remove saved audience buttons](assets/ui/48c-adset-suggest-audience-custom-audience-age.png)

**What you see.** In this ad set the saved audience expands into an old-style summary: "Locations" (blacked out), "Age" (a range starting at 18), "Custom audiences" and "Detailed targeting" (blacked out), and "Language" (UI, 1 December 2026). Below it a notice says "You've added Detailed targeting inclusions as a suggestion. We'll show ads beyond your suggestions when it's likely to improve performance. About your suggestions" (UI, 1 December 2026). A button "Remove saved audience" (and, in another ad set, "Edit" beside it) closes the block (UI, 1 December 2026). The picture of the third ad set shows "Age" and a long "Custom audience" list, entirely blacked out (UI, 1 December 2026). Under the card is "Ad transparency" (2.9.1) (UI, 1 December 2026).

**What each control does.**
- *The summary rows:* each row is one input of the saved audience; the pictures do not show whether the custom audiences are inclusions or exclusions, because their names are blacked out (UI, 1 December 2026). Under Advantage+ audience, custom-audience exclusions are controls and inclusions are suggestions `[M]` ([05 §2.2](05-audiences.md#22-advantage-audience-controls-and-suggestions)).
- *The "as a suggestion" notice:* confirms that the detailed-targeting inclusions are hints, not fences (UI, 1 December 2026) `[M]` ([05 §2.2](05-audiences.md#22-advantage-audience-controls-and-suggestions)). To turn a hint into a fence you use "Further limit your audience" and untick "Use as a suggestion" for that input `[M]` ([05 §2.2](05-audiences.md#22-advantage-audience-controls-and-suggestions)).
- *Edit and Remove saved audience:* appear to change or detach the saved set for this ad set only `[I]` (UI, 1 December 2026).

**What to choose.** Keep detailed targeting as a suggestion unless a legal or brand reason demands a fence `[I]` ([05 §2.6](05-audiences.md#26-detailed-targeting-expansion-removals-and-consolidation)). If prospecting must stay away from buyers, exclude the customer list in the ad set; the "Existing customers" segment of Advertising settings is only a reporting definition (2.3.3, 2.14) `[M]` ([05 §2.7](05-audiences.md#27-excluding-existing-customers-prospecting-and-retargeting)).

**Common mistakes.** Assuming Meta's reporting segments exclude anyone; leaving a very small audience in a controls block, which can stop delivery; pasting an old saved audience into a new campaign and carrying its fences along unnoticed.

Sources: ui#UI6-F9; T05 official#F1–F14, F19–F27, F82–F83; module 05 §2.6–2.7.

### 2.8 Ad set: placements and brand safety

#### 2.8.1 Placements, value rules, account controls and the 5% allowance

![The Placements card: an Advantage+ off label, Placement value rules with Create a rule set, Account controls with Excluded placements: None, and a checkbox "Allow limited spending to excluded placements"](assets/ui/49-adset-placements-value-rules-account-controls.png)

**What you see.** The card "Placements" shows a label "Advantage+ off" and the sentence "We'll automatically show ads in the places where people are likely to respond. About placements" (UI, 1 December 2026). Inside: a collapsible "Placement value rules" with "Create a rule set" (2.5); "Account controls" with "Excluded placements: None"; an unticked checkbox "Allow limited spending to excluded placements" with the text "We'll aim to spend a total of up to 5% of your budget on excluded placements when it's likely to improve performance. About limited spending on placements"; and a link "Show more settings" (UI, 1 December 2026). There is no list of placements to tick, only this summary (UI, 1 December 2026).

![Show more settings opened: Devices and operating systems, Platforms, Placements counts, the limited-spending checkbox and Skippable ads, then the start of Brand safety](assets/ui/50-adset-devices-platforms-placements-summary.png)

After "Show more settings": "Devices and operating systems: All"; "Platforms: Facebook, Instagram and Threads"; "Placements: Included: 17, Allowed with limited spend: 0, Excluded: 3"; the limited-spending checkbox again; and "Skippable ads: Included" (UI, 1 December 2026).

**What each control does.**
- *No manual placement list:* for Sales, Leads and App promotion, Meta's help pages say the option to select placements is being removed and ad sets default to Advantage+ placements; exclusions of devices, platforms and individual placements remain under Show more settings; Awareness, Traffic and Engagement keep manual selection `[M]` ([03 §2.8](03-campaign-structure.md#28-placements)). The rollout is gradual, so your account may still show a list `[M]`.
- *"Advantage+ off" label:* excluding any placement in an ad set, or opting out of mobile or desktop devices, turns Advantage+ placements off and, with it, the Advantage+ label of the campaign `[M]` ([03 §2.4](03-campaign-structure.md#24-what-makes-a-campaign-advantage-and-the-retirement-of-the-legacy-types), [03 §2.8](03-campaign-structure.md#28-placements)). This ad set shows three excluded placements and the label off, which agrees with that rule (UI, 1 December 2026).
- *Account controls "Excluded placements: None":* placement exclusions made once in Advertising settings apply to every campaign and do not switch the Advantage+ label off `[M]` ([03 §2.4](03-campaign-structure.md#24-what-makes-a-campaign-advantage-and-the-retirement-of-the-legacy-types), [03 §2.8](03-campaign-structure.md#28-placements)); the three exclusions here were made on the ad set, not the account (UI, 1 December 2026).
- *Allow limited spending to excluded placements:* when ticked, up to 5% of budget may still go to excluded placements if that is likely to help performance; Meta's pages word the 5% two ways (5% of the total budget, or 5% per excluded placement); here it is unticked (UI, 1 December 2026) `[M]` ([03 §2.8](03-campaign-structure.md#28-placements)). The ticked box therefore makes an exclusion soft `[I]`.
- *Devices and operating systems; Platforms:* summary of the device and platform choices; "All" means no restriction (UI, 1 December 2026). Selecting mobile devices can still reach people on other mobile devices unless "Reach more people across other mobile devices" is cleared, and that option becomes the default for eligible new Sales ad sets from API version 27.0 (4 November 2026) `[M]` ([03 §2.8](03-campaign-structure.md#28-placements)).
- *Skippable ads:* shows "Included" (UI, 1 December 2026); the pages read do not explain the setting, and it probably says whether skippable video formats may be used `[I]`.

**What to choose.** For Sales, rely on Advantage+ placements and on account-level exclusions for places that are wrong for the business; if you must exclude at ad set level, know that the Advantage+ label turns off, and decide whether the 5% allowance should be ticked `[I]` ([03 §2.8](03-campaign-structure.md#28-placements), [12 §2.2](12-playbooks.md#22-launching-a-sales-campaign)).

**Common mistakes.** Following an old guide that tells you to exclude Audience Network without checking what turns the label off; treating an exclusion as absolute despite the 5% allowance; cutting a placement because its average cost per result looks high (the breakdown effect) `[M]` ([03 §2.8](03-campaign-structure.md#28-placements), [01 §2.11](01-system-model.md#211-audience-saturation-frequency-first-time-impression-ratio-and-the-breakdown-effect)).

Sources: ui#UI6-F10; T03 official#F70–F72, F125–F126, F204, F212, F260–F263, F289–F300; changelog#F28, F36, F49, F50, F53.

#### 2.8.2 Brand safety and suitability

![The Brand safety and suitability card: an explanation of brand safety and suitability, Inventory filters with Feed ads, In-content ads and Audience Network ads](assets/ui/51-adset-brand-safety-inventory-filters.png)

![The same card scrolled down: Publisher block lists, Content type exclusions and Topic exclusions](assets/ui/51b-adset-brand-safety-block-lists-exclusions.png)

**What you see.** A card "Brand safety and suitability". It says that Meta applies brand safety to all ads through its Community Standards and Monetization Policies, and that brand suitability filters or excludes specific topics or publishers, with the warning "using these controls can lower your reach and increase costs" (UI, 1 December 2026). A link "Hide options" opens "Inventory filters": "We apply the default inventory filter unless you change it. Content that's excessively controversial or offensive is always excluded, regardless of what filter you choose." Three rows follow: "Feed ads: Moderate (ad set)", "In-content ads: Moderate (ad set)" with a pencil icon, and "Audience Network ads: None selected" (UI, 1 December 2026). Further down: "Publisher block lists" (a count, blacked out), "Content type exclusions: None selected" and "Topic exclusions: None selected", the last two with pencil icons (UI, 1 December 2026).

**What each control does.**
- *Inventory filters:* set how cautious Meta is about the content next to your ad. The screen shows three filters (feed ads, in-content ads, Audience Network ads) (UI, 1 December 2026); Meta's developer pages describe the levels Expanded, Moderate and Limited for in-content ads (in-stream video and Reels) and Audience Network, and say the effective level is the most conservative of the account, campaign and ad set levels; they do not describe the feed filter `[M]` ([05 §2.10](05-audiences.md#210-placement-and-brand-safety-controls)).
- *Publisher block lists:* publishers (by app store address or domain) that may never carry the ad `[M]` ([05 §2.10](05-audiences.md#210-placement-and-brand-safety-controls)).
- *Content type exclusions and Topic exclusions:* exclude categories of content or topics; the exact lists are not shown here (UI, 1 December 2026).
- *The reach warning:* each restriction shrinks the pool of auctions the system can enter, which can raise cost `[I]` ([03 §2.4](03-campaign-structure.md#24-what-makes-a-campaign-advantage-and-the-retirement-of-the-legacy-types), [01 §2.2](01-system-model.md#22-the-auction-and-total-value)).

**What to choose.** Keep the default filter unless there is a brand reason, and use block lists for specific publishers you have evidence against; apply account-wide needs once in Advertising settings `[I]` ([05 §2.10](05-audiences.md#210-placement-and-brand-safety-controls)).

**Common mistakes.** Selecting Audience Network alone; setting the strictest filter everywhere and then wondering why reach fell; forgetting that these controls act per ad set.

Sources: ui#UI6-F11; T05 official-dev#F52–F74b/S21–S31; official#F17, F81, F130.

### 2.9 Ad level

The ad editor is a long column of cards on the left and a live preview on the right. The steps below follow the cards from top to bottom. Every card needs its own decision, but only a few change delivery; the others change what people see or how clicks are tracked.

#### 2.9.1 Ad name, partnership ad and identity

![The ad editor: Ad name with Create template, a Partnership ad switch, Identity with a required Facebook Page and an Instagram profile, and the ad preview toolbar on the right](assets/ui/60b-ad-editor-identity-facebook-page-instagram-with-preview.png)

![A read-only ad whose ad set has ended: a notice that the ad cannot be edited, with the buttons Edit ad set and Duplicate ad, then Ad name, Partnership ad, Facebook Page and Instagram account](assets/ui/60-ad-identity-page-instagram-ended-adset-notice.png)

**What you see.** Cards in order: "Ad name" with "Create template"; "Partnership ad" with a switch (Off) and the sentence "Run ads with creators, brands and other businesses to improve campaign performance" plus a link to the Creator Marketing Hub; "Identity: The profiles and branding that will be used in your ad" with "Facebook Page · Required" and "Instagram profile" (both blacked out), then a "Threads profile" drop-down (here "Use Instagram account") and "Branding" with the status "Inactive" and a button "Add branding" (UI, 1 December 2026). On the right, an "Ad preview" switch, a button "Review defaults" with a count, expand and share buttons, and four small icons that appear to switch the preview between placements (UI, 1 December 2026). The second picture shows what an ad looks like when its ad set has ended: "You cannot edit this ad because the ad set has ended", with "Edit ad set" and "Duplicate ad", and the fields shown as plain text (UI, 1 December 2026).

**What each control does.**
- *Partnership ad:* runs the ad from a creator's or partner's account instead of, or beside, the brand's; permissions and codes are in [06 §2.6](06-creative.md#26-partnership-ads) `[M]`.
- *Facebook Page (required) and Instagram profile:* the identities the ad appears under; the screen marks the Page as required (UI, 1 December 2026); an Instagram professional account can run ads, and Meta recommends connecting a Page to it `[M]` ([03 §2.8](03-campaign-structure.md#28-placements)).
- *Threads profile:* lets the ad run on Threads under the Instagram account, a Threads profile or the Page; Threads is one of the platforms in the placement summary (2.8.1) (UI, 1 December 2026).
- *Branding:* saves colours, fonts and tone as defaults for this and later ads (UI, 1 December 2026); it feeds some Advantage+ creative features `[M]` ([06 §2.4](06-creative.md#24-advantage-creative-enhancements-generative-ai-defaults-switching-off-labels)).
- *Preview switch and device icons:* show the ad in each placement; they show what the ad will look like, not whether it is approved (UI, 1 December 2026).
- *Ended ad set notice:* an ad cannot be edited once its ad set has ended; extend the ad set's end date or duplicate the ad into a new ad set (UI, 1 December 2026).

**What to choose.** Use the Page and Instagram account people recognise; add a partnership ad only when a creator has given permission `[I]` ([06 §2.6](06-creative.md#26-partnership-ads)). Name ads with a template so that a report reads cleanly `[I]`.

**Common mistakes.** Running an ad from an unfamiliar Page; deleting an ad that was rejected before asking for review `[M]` ([00 §2.10](00-foundations.md#210-ad-review-and-delivery-statuses)); editing an ad on a running ad set and forgetting that edits to creative or links send it back to review `[M]` ([00 §2.10](00-foundations.md#210-ad-review-and-delivery-statuses)).

Sources: ui#UI6-F12, F21; modules 00 §2.10, 06 §2.6.

#### 2.9.2 Ad setup and format

![The Ad setup drop-down open with Create ad, Use existing posts and Use Creative Hub mockup](assets/ui/61b-ad-editor-ad-setup-dropdown-list.png)

![Media setup with Manual upload and Product media, the Format choice (Single image or video, Carousel), a Multi-advertiser ads checkbox and Show more settings](assets/ui/61c-ad-editor-media-setup-format-options.png)

**What you see.** "Ad setup" is a drop-down offering "Create ad", "Use existing posts" and "Use Creative Hub mockup" (UI, 1 December 2026). Below, "Media setup" has two round buttons, "Manual upload" and "Product media" ("Drive sales by showing relevant product media from your catalog"); "Format: Choose an ad creative layout" offers "Single image or video" and "Carousel"; a checkbox "Multi-advertiser ads" (unticked) says the ad can appear with others in the same ad unit and may be resized or cropped; and a link "Show more settings" (UI, 1 December 2026).

**What each control does.**
- *Create ad / Use existing posts / Creative Hub mockup:* build a new ad, reuse a post from your Page or Instagram account, or load a mock-up made in Creative Hub (UI, 1 December 2026).
- *Manual upload vs Product media:* your own images and videos, or media drawn from a connected catalog (UI, 1 December 2026) `[M]` ([07 §2.7](07-catalog-commerce.md#27-catalog-creative-tools)).
- *Format:* a single asset or a carousel of cards `[M]` ([06 §2.3](06-creative.md#23-formats-and-specifications)).
- *Multi-advertiser ads:* lets Meta show the ad next to other advertisers' ads to people likely to keep shopping; Meta's developer pages say it was opt-in by default for new API ads from 19 August 2024; here the box is unticked (UI, 1 December 2026) `[M]` ([06 §2.4](06-creative.md#24-advantage-creative-enhancements-generative-ai-defaults-switching-off-labels)).

**What to choose.** "Create ad" with manual upload for a first campaign; a single image or video, or several assets in one flexible ad, rather than a carousel until you have a reason `[I]` ([06 §2.2](06-creative.md#22-how-many-ads-and-how-different), [06 §2.5](06-creative.md#25-flexible-ads-dynamic-creative-and-placement-asset-customisation)). Untick multi-advertiser ads if you do not want your creative resized next to others `[I]`.

**Not captured: a catalog option in Ad setup.** The Ad setup list shows only the three entries above; the catalog route (Advantage+ catalog ads) was not seen, because no catalog ad set was opened ([07 §2.6](07-catalog-commerce.md#26-advantage-catalog-ads-choosing-products-prospecting-versus-retargeting)).

**Common mistakes.** Using an existing post whose text and image were made for one placement; leaving multi-advertiser ads on without noticing that the creative may be cropped.

Sources: ui#UI6-F13; modules 06 §2.3–2.5, 07 §2.7.

#### 2.9.3 Media and primary text

![The Ad creative media list with Edit and delete buttons and three placement groups: Feeds, Stories, Status, Reels and Search results, and Right column and Search results; an Advantage+ creative image generation card is below](assets/ui/62b-ad-editor-creative-media-placements-groups.png)

![Format display options with a notice about adding products or site links, a Single media chip and the Primary text box](assets/ui/62c-ad-editor-format-display-options-primary-text.png)

**What you see.** "Media · Required" with "Edit" and a bin icon; under it three collapsible groups, "Feeds", "Stories, Status, Reels, Search results" and "Right column, Search results", each with a thumbnail (blacked out) (UI, 1 December 2026). Below, a card "Advantage+ creative image generation" with the label "Meta AI" and the words "Add generated media to diversify your creative. View terms" (UI, 1 December 2026). Further down: "Format display options (1/1)" with the notice "Add products or site links: Enable format display options by adding site links in Creative setup" and a button "Go to Creative setup", a chip "Single media" with "Edit", and a box "Primary text" (blacked out) (UI, 1 December 2026). Beneath the text, buttons for more text options, then lists "Headline" and "Description" (their contents are blacked out) (UI, 1 December 2026).

**What each control does.**
- *Placement groups:* show which crop or version of your media each family of placements will use; an ad is not delivered where its media is unsupported `[M]` ([06 §2.3](06-creative.md#23-formats-and-specifications), [03 §2.8](03-campaign-structure.md#28-placements)).
- *Format display options:* ways of showing the media with added elements such as site links (UI, 1 December 2026).
- *Primary text, headline, description:* the words people read; you can add several of each and let Meta combine them `[M]` ([06 §2.2](06-creative.md#22-how-many-ads-and-how-different), [06 §2.5](06-creative.md#25-flexible-ads-dynamic-creative-and-placement-asset-customisation)).
- *Advantage+ creative image generation:* offers generated images; you must preview AI-made creative before publishing, and Meta gives no warranty of accuracy `[M]` ([06 §2.4](06-creative.md#24-advantage-creative-enhancements-generative-ai-defaults-switching-off-labels)).

**What to choose.** Supply media that fits the vertical placements as well as the feed `[I]` ([06 §2.1](06-creative.md#21-why-the-ad-itself-decides-who-sees-it), [06 §2.3](06-creative.md#23-formats-and-specifications)). Which creative to make and how many: [06 §2.2](06-creative.md#22-how-many-ads-and-how-different).

**Common mistakes.** Uploading one square image and wondering why it looks cropped in Stories; filling every text slot with near-identical wording, which tests nothing.

Sources: ui#UI6-F15, F16; modules 06 §2.2–2.5.

#### 2.9.4 Creative setup: site links, products, summaries and branding

![The Ad creative card with Creative setup (0/5) chips and a suggestion about showing catalog products next to the media](assets/ui/62a-ad-editor-ad-creative-setup-card-catalog-suggestion.png)

![The Creative setup dialog: a Source URL box and Extensions for Website summaries, Branding and Site links, with Cancel and Save](assets/ui/63a-ad-editor-creative-setup-dialog-extensions-top.png)

**What you see.** The card "Ad creative: Select and optimize your ad text, media and enhancements" shows "Creative setup (0/5)" with five grey chips (Branding, Site links, Products, Summaries, Website highlights) and an "Edit" button (UI, 1 December 2026). Under it a green-edged suggestion states a percentage lower cost per action "by showing products" next to the media, explains that Meta will show the products most likely to lower cost per result, which may not all appear or may appear in another order, and offers "Apply now" and "Change catalog or set" (UI, 1 December 2026). The dialog opened by Edit has a "Source URL" box and a section "Extensions": "Website summaries (AI): On", "Branding: Off", "Site links: Off" ("Potentially help increase conversions by giving people more ways to learn and buy"), with "Cancel" and "Save" (UI, 1 December 2026).

**What each control does.**
- *Source URL:* the page from which Meta reads text and links to add to the ad (UI, 1 December 2026).
- *Website summaries (AI):* adds short text taken from your website and Instagram profile; it is on in this dialog (UI, 1 December 2026).
- *Site links:* extra links shown under the ad; Meta asks for at least four before it displays them (UI, 1 December 2026), and shows them only when it predicts an improvement `[M]` ([06 §2.4](06-creative.md#24-advantage-creative-enhancements-generative-ai-defaults-switching-off-labels)).
- *Products suggestion:* shows catalog products beside the media; the percentage on the card is Meta's own, with no method or date on the screen, so treat it as a claim `[M]`. "Apply now" attaches the catalog; "Change catalog or set" picks another (UI, 1 December 2026).

**What to choose.** Leave a feature off until you can say what it would add and have previewed it; if the shop uses a catalog, connect it and check the match rate in Commerce Manager first `[I]` ([07 §2.4](07-catalog-commerce.md#24-matching-events-to-items-content-ids-and-the-catalog-match-rate)).

**Common mistakes.** Clicking "Apply now" on a suggestion because of the percentage on the card; turning on summaries and not reading what they say about the business.

Sources: ui#UI6-F15; modules 06 §2.4, 07 §2.4.

#### 2.9.5 Advantage+ creative enhancements and AI generation

![Promo codes and Email sign-up offers checkboxes, then Advantage+ creative enhancements (0/7) and Essential enhancements (1/3) as lists of chips](assets/ui/63-ad-editor-advantage-creative-enhancements-list.png)

![Two cards for Advantage+ creative image and video generation, each with Apply now and See more media](assets/ui/63b-ad-editor-advantage-creative-media-generation-suggestions.png)

![Optimize text per person (Disabled) and Advantage+ creative text generation with Apply all selling points and AI-generated suggestions](assets/ui/63c-ad-editor-advantage-creative-text-generation.png)

![The Advanced preview dialog on the Advantage+ creative tab: five switches, Add overlays, Visual touch-ups, Add music, Text improvements and Add animation, each labelled Meta AI](assets/ui/63d-ad-editor-advanced-preview-advantage-creative-toggles.png)

**What you see.** "Highlight your promotions" with two unticked checkboxes, "Promo codes" and "Email sign-up offers" (UI, 1 December 2026). "Advantage+ creative enhancements (0/7)": Add overlays, Visual touch-ups, Add music, Text improvements, Add details to ad layout, Add product tags, Add animation; "Essential enhancements (1/3)": Relevant comments (marked on), Enhance CTA, Adjust brightness and contrast (UI, 1 December 2026). Two suggestion cards for generated images and videos ("Meta AI" label) with "Apply now" and "See more media" (UI, 1 December 2026). "Optimize text per person: Disabled" and a card "Advantage+ creative text generation" with a switch "Apply all selling points" and a list "AI Generated Suggestions" with "Apply primary text" (UI, 1 December 2026). In the "Advanced preview" dialog, a tab "Advantage+ creative" with an "All optimizations" switch and five individual switches, all off, each tagged Meta AI (UI, 1 December 2026).

**What each control does.**
- *Enhancements list:* each chip is one automatic change to your media or text; Meta lists 30 enhancements in all, 16 of them marked as using generative AI, and says some are on by default without saying which `[M]` ([06 §2.4](06-creative.md#24-advantage-creative-enhancements-generative-ai-defaults-switching-off-labels)). Here only "Relevant comments" is on (UI, 1 December 2026); one user reported that the counter is not a simple count of what is on `[P]` ([06 §3.4](06-creative.md#34-advantage-creative-and-generative-ai)).
- *Switches in Advanced preview:* let you see each change and turn it on or off per ad (UI, 1 December 2026); any enhancement can be turned off at any time `[M]` ([06 §2.4](06-creative.md#24-advantage-creative-enhancements-generative-ai-defaults-switching-off-labels)).
- *Generation cards and "Apply all selling points":* create images, videos and text variations; a generated ad image may carry an "AI info" label `[M]` ([06 §2.4](06-creative.md#24-advantage-creative-enhancements-generative-ai-defaults-switching-off-labels)).
- *Optimize text per person:* lets Meta swap text between fields; here it reads Disabled (UI, 1 December 2026) `[M]` ([06 §2.5](06-creative.md#25-flexible-ads-dynamic-creative-and-placement-asset-customisation)).
- *Promo codes and Email sign-up offers:* show a promotion on the ad and, for sign-up offers, replace your site's email pop-up (UI, 1 December 2026) `[M]` ([07 §2.10](07-catalog-commerce.md#210-promotions-and-offers)).

**What to choose.** Meta gives no performance rule per enhancement, so preview each, keep those that keep the message and the brand intact, and switch off those you would not approve by hand `[I]` ([06 §2.4](06-creative.md#24-advantage-creative-enhancements-generative-ai-defaults-switching-off-labels)). Check an ad again after you duplicate it, because defaults can differ `[I]`.

**Common mistakes.** Assuming an enhancement is off because the ad was approved with it off; skipping the preview of AI-made creative; mixing up the names in Ads Manager and in the API when auditing an account `[M]` ([06 §2.4](06-creative.md#24-advantage-creative-enhancements-generative-ai-defaults-switching-off-labels)).

Sources: ui#UI6-F16, F17; module 06 §2.4–2.5.

#### 2.9.6 Destination and personalised destinations

![The Destination card: Main destination Website, a required Website URL, a note that URL parameters moved to Tracking, a display link checkbox and Personalized destinations chips](assets/ui/64b-ad-editor-destination-website-url-display-link.png)

**What you see.** "Destination: Where you send people after they click your ad" with "Main destination" (a drop-down showing Website), "Website URL · Required" (blacked out, with an open-in-new-tab icon), a notice "URL parameters have been moved to Tracking so you can manage them in one place", a checkbox "Use a display link", and "Personalized destinations (0/4)" with chips including "Optimize website destination", "Shop", "Product browsing" and "Browser add-ons", and an "Edit" button (UI, 1 December 2026).

**What each control does.**
- *Main destination and Website URL:* where the click leads; the destination differs from the conversion location chosen in the ad set `[M]` ([03 §2.2](03-campaign-structure.md#22-conversion-locations-and-destinations)).
- *Use a display link:* shows a shorter address on the ad instead of the real one (UI, 1 December 2026).
- *Personalized destinations:* let Meta pick the page most likely to convert for each person; "Optimize website destination" exists since 8 October 2025 `[M]` ([03 §2.2](03-campaign-structure.md#22-conversion-locations-and-destinations)).

**What to choose.** Send people to the page where the chosen conversion event can happen, with the Pixel installed `[I]` ([17 §2.2](17-project-runbook.md#22-tree-s-sales)); try personalised destinations only after the basic setup is stable `[I]`.

**Common mistakes.** Linking to a page without the Pixel and then judging the ad by a missing event; changing the URL on a running ad (a new review) `[M]` ([00 §2.10](00-foundations.md#210-ad-review-and-delivery-statuses)).

Sources: ui#UI6-F14; module 03 §2.2.

#### 2.9.7 Call to action

![The Call to action list open with See details, Learn more, Listen now, Order now, Play game, Request time, See menu and Shop now](assets/ui/65-ad-editor-call-to-action-dropdown-list.png)

![The Call to action field with a note that See details is the default text and a Highlight your promotions heading](assets/ui/65a-ad-editor-call-to-action-field.png)

**What you see.** A drop-down "Call to action" opens a list: See details, Learn more, Listen now, Order now, Play game, Request time, See menu, Shop now (the list continues above) (UI, 1 December 2026). Under the field, a notice says that "See details" is the default text and that it drives a stated percentage higher conversion rate than "Learn more", while "Learn more" or another option can still be chosen (UI, 1 December 2026).

**What each control does.** The button text on the ad; it changes what people expect to find after the click and does not change the conversion event `[I]`. The percentage in the notice is Meta's own claim, with no method or date shown (UI, 1 December 2026) `[M]`.

**What to choose.** The label that describes the next step honestly ("Shop now" for a shop); change it only as a creative test `[I]` ([06 §2.7](06-creative.md#27-creative-testing-ab-tests-the-creative-testing-feature-and-how-to-design-a-valid-test)).

**Common mistakes.** Treating Meta's default as a measured result for your account; changing the button on a running ad without noting the date.

Sources: ui#UI6-F17.

#### 2.9.8 Interactive experiences, creative testing, event details and languages

![Three cards: Interactive experiences (0/1) with Reveal details over time, Creative testing with a Set up test button, and Event details (optional) with Add event](assets/ui/66a-ad-editor-interactive-experiences-creative-testing-event.png)

**What you see.** "Interactive experiences (0/1)" ("Reveal details over time", with "Edit"); "Creative testing: Compare up to 7 different versions of your creative in a test that helps ensure delivery to new test ads", with a grey button "Set up test"; "Event details · Optional" with "Add event" (UI, 1 December 2026). Further down (picture in 2.9.9) "Languages" has a switch (Off): "Add your own translations or automatically translate your ad to reach people in more languages" (UI, 1 December 2026).

**What each control does.**
- *Creative testing:* sets up a test of up to seven creative versions, distinct from an A/B test of an ad set (UI, 1 December 2026); no Meta page read describes this feature beyond its screen text, and for A/B tests Meta's developer guide allows 2 to 7 versions while a Help page says up to 5 `[M]` ([06 §2.7](06-creative.md#27-creative-testing-ab-tests-the-creative-testing-feature-and-how-to-design-a-valid-test)).
- *Languages:* translations of the ad text, off by default here (UI, 1 December 2026).
- *Interactive experiences and Event details:* optional extras that have no visible link to conversion tracking `[I]`.

**What to choose.** Test creative with this feature or an A/B test, not by switching ads on and off by hand `[I]` ([06 §2.7](06-creative.md#27-creative-testing-ab-tests-the-creative-testing-feature-and-how-to-design-a-valid-test), [12 §2.7](12-playbooks.md#27-testing-creative)). Leave the optional cards alone at first.

**Not captured: dynamic creative.** The ad set's "Dynamic creative" card was empty in the ad sets opened (pictures in 2.4.2 and 2.4.3), and no dynamic creative section appeared in the ad editor. From Meta's documented pages `[M]`: dynamic creative is an ad-level feature that combines your images, videos, headlines and texts into variations and reports on the elements; since June 2024 Ads Manager may not offer it when creating Sales or App promotion ad sets (existing ones were unaffected), and Meta recommends the flexible ad format with up to ten assets instead. "May not" is not "does not": the setting was still offered for Sales ad sets in the account these pictures come from when it was checked on 2 December 2026 `(UI)`, so the empty card only means these ad sets did not use it `[I]` ([06 §2.5](06-creative.md#25-flexible-ads-dynamic-creative-and-placement-asset-customisation)).

**Common mistakes.** Reading aggregate dynamic-creative results as a test; assuming the Creative testing card runs a test as soon as it is shown.

Sources: ui#UI6-F12, F18; module 06 §2.5, §2.7.

#### 2.9.9 Tracking and URL parameters

![The Languages card and the Tracking card: Website events with a dataset and pixel shown, App events, an Offline events checkbox and Product events](assets/ui/67-ad-editor-tracking-website-app-offline-events.png)

![The Build a URL parameter dialog with fields for Campaign source, medium, name and content, each with an example](assets/ui/68-ad-editor-build-a-url-parameter-dialog.png)

![The URL parameters field with Build a URL parameter, View tags and Third-party reporting with a Connect button](assets/ui/68a-ad-editor-url-parameters-view-tags-third-party.png)

**What you see.** "Tracking: Choose conversion events to track. This ad account's selected conversion dataset will be tracked by default." "Website events" is ticked and greyed, with the dataset and Pixel shown (blacked out); "App events"; a checkbox "Offline events" with a link "Edit tracked offline event sets"; "Product events · Optional" (None) (UI, 1 December 2026). Under them "URL parameters" with a field (blacked out) and a link "Build a URL parameter"; "View tags" (an empty box); and "Third-party reporting": "Meta purchases may not be included in your Google reporting. Connect your account to measure actions on ads that send people to your website or shop", with a "Connect" button (UI, 1 December 2026). The "Build a URL parameter" dialog has four fields, "Campaign source", "Campaign medium", "Campaign name" and "Campaign content", each reading "Select a dynamic parameter or enter a value" with an example, then custom parameters, and "Cancel" and "Apply" (UI, 1 December 2026).

**What each control does.**
- *Website events:* the dataset chosen in the ad set (2.4.1) is tracked by default; the box is ticked and greyed (UI, 1 December 2026).
- *App events and Offline events:* add events from an app or from in-store sales when the ad should be credited for them; offline events need an offline event set (UI, 1 December 2026) `[M]` ([02 §2.14](02-signals.md#214-offline-and-crm-events)).
- *URL parameters:* extra text added to the link so that analytics tools can tell which campaign, ad set or ad a visit came from; the dialog offers dynamic values (such as the ad's ID) `[M]` ([10 §2.10](10-measurement.md#210-why-ads-manager-differs-from-shopify-google-analytics-and-other-tools)). Parameters were moved here from the Destination card (2.9.6) (UI, 1 December 2026).
- *View tags:* shows tracking tags attached to the ad (UI, 1 December 2026).
- *Third-party reporting:* connects another reporting tool so that it can include Meta purchases (UI, 1 December 2026).

**What to choose.** Keep website events on, tick offline events only if you upload them, and build one consistent parameter scheme for all ads `[I]` ([10 §2.10](10-measurement.md#210-why-ads-manager-differs-from-shopify-google-analytics-and-other-tools)). Never put sensitive data, such as health or financial details, in parameters `[M]` ([13 §2.4](13-policy-privacy.md#24-what-may-not-be-sent-to-meta)).

**Common mistakes.** Using a different parameter scheme in each ad, which splits analytics; sending personal data in a URL parameter; connecting third-party reporting and assuming its totals will equal Meta's (they will not) `[M]` ([10 §2.10](10-measurement.md#210-why-ads-manager-differs-from-shopify-google-analytics-and-other-tools)).

Sources: ui#UI6-F19, F20; modules 02 §2.14, 10 §2.10, 13 §2.4.

#### 2.9.10 The preview

The preview on the right-hand side of the editor (picture in 2.9.1) renders the ad for each placement and for each enhancement; "Review defaults" appears to open the list of Meta defaults applied to this ad `[I]`, and the Advanced preview (2.9.5) lets you switch individual enhancements on and off (UI, 1 December 2026). **What to choose:** check every placement version and every enabled enhancement before publishing `[I]` ([06 §2.4](06-creative.md#24-advantage-creative-enhancements-generative-ai-defaults-switching-off-labels)). The preview panel in the one ad opened showed only a notice that other supported placements were available, so its placement thumbnails are not described further.

Sources: ui#UI6-F12; module 06 §2.4.

### 2.10 Reading results

#### 2.10.1 Delivery statuses

The status of each campaign, ad set and ad is in the "Delivery" column of the table shown in 2.1.2, next to "Actions" and "Attribution setting" (UI, 1 December 2026). **What you see:** a coloured dot and a word per row; the pictures of this account had every row blacked out, so no status wording is shown here. **What each status means** `[M]` ([00 §2.10](00-foundations.md#210-ad-review-and-delivery-statuses)): *Active* (running), *In review* (Meta is checking the ad, normally within 24 hours), *Processing* (an update is being applied, usually minutes, sometimes up to 8 hours), *Preparing* (passed review; delivery is matching a bid and audience; a significant edit sends the ad back here), *Learning* (the learning phase; results are less stable), *Learning limited* (not enough results to exit learning; delivery continues; it is not a penalty `[I]`), *Scheduled*, *Completed*, *No ads*, *Rejected* and *Update required* (an error blocks delivery and must be fixed, then the item switched on again by hand). Hover over an error or warning for detail `[M]`. **What to choose:** check all three levels before changing anything else, since a campaign can be on while its ad set is off `[I]` ([11 §2.3](11-diagnostics.md#23-not-delivering-or-not-spending-what-meta-documents), [01 §2.7](01-system-model.md#27-the-learning-phase)). **Common mistakes:** deleting a rejected ad before requesting review; treating Learning limited as an error; assuming a budget change triggers a new review (it does not; edits to targeting, creative, optimisation or billing event do) `[M]` ([00 §2.10](00-foundations.md#210-ad-review-and-delivery-statuses)).

Sources: modules 00 §2.10, 01 §2.7.

#### 2.10.2 Columns, presets and customising

![The Columns menu on the Ad sets tab: Customize columns, Recently used presets, See more, Compare attribution settings, Conditional formatting and Reset column width](assets/ui/02-ads-manager-columns-menu.png)

![The See more list of column presets: Performance, Delivery, Performance and clicks, Digital circular and App promotion, each with a short description](assets/ui/03-ads-manager-column-presets.png)

![The Customize columns dialog: search box, tabs, Suggested columns, a Results group and a right-hand list of 22 selected columns](assets/ui/71-reporting-customize-columns-dialog.png)

**What you see.** The Columns button opens a menu: "Customize columns", "Recently used" (Performance, Copy of Performance), "See more", "Compare attribution settings", "Conditional formatting" and "Reset column width" (UI, 1 December 2026). "See more" lists "Your column presets" and "Other column presets" with one-line descriptions: Performance (common performance metrics), Delivery (how often ads are delivered and to how many people), Performance and clicks, Digital circular (Instant Experience ads), App promotion (app install engagement), and more below (UI, 1 December 2026). "Customize columns" has a search box; tabs "Key metrics", "Supporting metrics", "Ad settings", "Advanced" and "Custom"; "Suggested columns" with ticked boxes (CPM, meaning cost per 1,000 impressions; Frequency, Purchase ROAS, Purchases) and unticked messaging columns; a collapsible group "Results" (Cost per result and Results ticked; Results ROAS, Result rate and Results value unticked); and a right-hand list "22 columns selected, drag and drop to reorder" beginning Delivery, Actions, Attribution setting, Results, Cost per result, Budget, Amount spent, Impressions, Reach, Frequency, CPM, with "Cancel" and "Save" (UI, 1 December 2026).

**What each control does.** A *column* is one metric or setting shown for every row; a *preset* is a saved set of columns (UI, 1 December 2026) `[M]` ([00 §2.6](00-foundations.md#26-a-tour-of-ads-manager)). Setting columns, such as Attribution setting, Bid strategy and Last significant edit, sit in "Ad settings"; ad relevance diagnostics sit in "Supporting metrics" `[M]` ([00 §2.6](00-foundations.md#26-a-tour-of-ads-manager), [01 §2.9](01-system-model.md#29-ad-relevance-diagnostics)). "Conditional formatting" is listed (UI, 1 December 2026) and presumably colours cells by rule `[I]`. The right-hand list sets the order. **What to choose:** keep a working preset with Delivery, Attribution setting, Results, Cost per result, Budget, Amount spent, Reach, Frequency and CPM, plus the setting columns that explain them `[I]` ([00 §2.7](00-foundations.md#27-the-core-metrics), [12 §2.6](12-playbooks.md#26-the-weekly-review)). **Common mistakes:** reading a column without its exact name (many near-identical names exist); looking for a column that this account does not offer and concluding the metric does not exist `[M]` ([00 §2.6](00-foundations.md#26-a-tour-of-ads-manager)).

Sources: ui#UI5-F6, F7, UI6-F22; module 00 §2.6.

#### 2.10.3 Breakdowns

![The Breakdown menu open on the Campaigns tab with Geography expanded: None, Country, Country and audience segments, Region and Business locations, and a tooltip explaining Region](assets/ui/01-ads-manager-breakdown-geography-region.png)

![The Breakdown menu list: Time, Demographics, Geography, Delivery, Action, Dynamic creative element, Creative, Attribution and a Value rules checkbox marked "Ads and ad sets only"](assets/ui/72-reporting-breakdown-menu-categories.png)

![The Delivery submenu: None, Placement, Platform, Reels trending topic, Time of day (last 13 months) and Impression device](assets/ui/72c-reporting-breakdown-delivery-submenu.png)

**What you see.** The Breakdown button shows "Breakdown: 1 selected" once a choice is made (UI, 1 December 2026). The top of the list has a search box, "View breakdown charts", "Recently used" and "Popular" (Day, Age, Placement, Country, Platform); below are submenus Time, Demographics, Geography, Delivery, Action, Dynamic creative element, Creative, Attribution, and a tick box "Value rules: Ads and ad sets only" (UI, 1 December 2026). Geography offers None, Country, "Country and audience segments", Region, Business locations and "Additional breakdowns" such as Comscore Markets; the Region tooltip says it shows data by the state or province where people live or were located when they saw the ad, depending on location targeting, and that the values are estimated (UI, 1 December 2026). Delivery offers None, Placement, Platform, "Reels trending topic", "Time of day (ad account time zone)", available for the last 13 months, and Impression device (UI, 1 December 2026). Action lists Messaging purchase source, Messaging outcome destination, Prompts and responses, Conversion device, Carousel card and Destination; Dynamic creative element lists Image/video/slideshow, Text, Headline, Description, Call to action and Website URL (UI, 1 December 2026).

**What each control does.** A breakdown splits each row's numbers by a second dimension; choosing one makes a temporary view `[M]` ([00 §2.6](00-foundations.md#26-a-tour-of-ads-manager)). Placement breakdowns answer "where"; Time of day answers "when"; Creative and Dynamic creative element split results by asset `[M]` ([06 §2.5](06-creative.md#25-flexible-ads-dynamic-creative-and-placement-asset-customisation)). **What to choose:** use a breakdown to ask one question, not to cut spend: a row with a higher average cost may be where the next unit of money buys most (the breakdown effect), so a row is not a verdict `[M]` ([01 §2.11](01-system-model.md#211-audience-saturation-frequency-first-time-impression-ratio-and-the-breakdown-effect), [11 §2.10](11-diagnostics.md#210-the-breakdown-effect-as-a-diagnostic-trap)). **Caution seen once:** in this account the Region breakdown returned impressions, reach and spend by region but dashes in the Purchases and Results columns although the campaign had purchases (UI, 1 December 2026); the sources do not explain it, and it may depend on the account, so do not count conversions by region from this breakdown; split ad sets by location instead `[I]` (section 5). **Common mistakes:** treating an estimated value as exact; cutting a placement because of its average cost.

Sources: ui#UI5-F1–F5, UI6-F23; modules 00 §2.6, 01 §2.11, 11 §2.10.

#### 2.10.4 Compare attribution settings

![The Compare attribution settings dialog: Standard attribution tick boxes (1-day click, 7-day click, 28-day click, 1-day view, 1-day engagement), Apple SKAdNetwork, Advanced options and Apply](assets/ui/04-ads-manager-compare-attribution-dialog.png)

**What you see.** A dialog "Compare attribution settings: Compare when and how people take action after engaging with your ads. Selections in this tool are for reporting only and do not change ad optimization". "Standard attribution": tick boxes 1-day click, 7-day click, 28-day click, 1-day view, 1-day engagement. A collapsed row "Apple SKAdNetwork, App ads only". "Advanced option": Incremental attribution and Custom attribution. Buttons "Cancel" and "Apply" (UI, 1 December 2026). Applying adds "by attribution setting" columns beside Results, Cost per result, Purchases and ROAS (UI, 1 December 2026).

**What each control does.** It shows the same ads under several counting rules at once, without changing delivery `[M]` ([10 §2.5](10-measurement.md#25-comparing-attribution-settings-in-ads-manager)). The default count is not the sum of the separate windows, because a purchase credited by more than one window is counted once `[M]` ([10 §2.2](10-measurement.md#22-attribution-settings)). The 28-day click window is available in reporting only, not as an ad set setting `[M]` ([10 §2.2](10-measurement.md#22-attribution-settings)). **What to choose:** compare before judging any trend that crosses the March 2026 redefinition, and note which share of credit comes from view windows `[I]` ([10 §2.5](10-measurement.md#25-comparing-attribution-settings-in-ads-manager)). **Common mistakes:** reading the reporting-only 28-day column as if it were what the system optimised for; adding the columns together.

Sources: ui#UI5-F8, F9; module 10 §2.5.

#### 2.10.5 Account overview and the opportunity score

![Account overview: the left navigation, the opportunity score, a banner about auto-apply and a recommendation card with Preview and Apply now buttons](assets/ui/73-account-overview-page.png)

![The Opportunity score panel in the table view: a circled score, the sentence that all recommendations were applied, and the empty state "No recommendations available yet"](assets/ui/05-ads-manager-opportunity-score-panel.png)

**What you see.** The left navigation lists Notifications, Account Overview, Campaigns, Ads Reporting, Audiences, Advertising settings, Billing and payments, Events Manager and All tools, with Help below (UI, 1 December 2026). The page shows an "Opportunity score" with a circled number and the sentence "You applied all recommendations, which are proven to help improve performance", a button "Set up auto-apply", and a banner "Optimize your campaigns with auto-apply: save time and stay optimized by automatically applying the most impactful performance recommendations" (UI, 1 December 2026). Below, tabs "Available", "Dismissed" and "Applied", a sort control ("Sort by personalized") and a recommendation card, "Gain more conversions by increasing the budget of this ad set", with "Preview" and "Apply now" (UI, 1 December 2026). In the table view, clicking the score opens a small panel with the same sentence and the empty state "No recommendations available yet. Your score changes as new recommendations become available" (UI, 1 December 2026).

**What each control does.** The score runs from 0 to 100 and measures how many of Meta's recommendations you applied, ranked by estimated impact; it does not measure or predict performance, and a low score is no reason to switch off campaigns `[M]` ([01 §2.12](01-system-model.md#212-opportunity-score)). "Preview" shows a change before you apply it; "Apply now" makes it (UI, 1 December 2026). "Set up auto-apply" lets Meta apply recommendations for you (UI, 1 December 2026). **What to choose:** treat each recommendation as a hypothesis and check it against your own arithmetic (a budget rise changes the learning arithmetic of 2.6) `[I]` ([01 §2.12](01-system-model.md#212-opportunity-score), [04 §2.8](04-bidding-budget.md#28-budget-and-bid-changes-scaling-and-the-learning-phase)); do not switch on auto-apply before you know which recommendations it would apply `[I]`. **Common mistakes:** reading the score as a performance grade; applying a budget recommendation without checking cost per result and the 50-results rule.

Sources: ui#UI5-F10, UI6-F25; module 01 §2.12.

### 2.11 Events Manager

Events Manager is where you check that Meta receives the events the ad set optimises for. Its left menu (all screens in this section) offers "Connect data", "Overview", "Datasets", "Custom conversions" and "Integrations" (UI, 1 December 2026). There is no separate page for Aggregated Event Measurement in this menu, which agrees with Meta's statement that web events no longer need configuring in an AEM tab `[M]` ([02 §2.12](02-signals.md#212-aggregated-event-measurement-then-and-now)).

#### 2.11.1 Overview and dataset overview

![Events Manager Overview: the left menu, a Datasets card with a total-events figure, the Conversions API and Meta Pixel labels, a View event activity button and Optimize your ad performance cards](assets/ui/06-events-manager-overview.png)

![A dataset's Overview tab: tabs Overview, Test events, Diagnostics, History and Settings; an event activities chart; a side panel with Integrations and a connected catalog; and the start of the events table](assets/ui/07-events-manager-dataset-overview.png)

**What you see.** The Overview page has a "Datasets" card ("Get an overview of all your datasets, which include events from connected data"), a "Total events" figure and chart (blacked out), the labels "Conversions API" and "Meta Pixel", a button "View event activity", and below it "Optimize your ad performance" tip cards (UI, 1 December 2026). A dataset opens with five tabs: Overview, Test events, Diagnostics, History, Settings (UI, 1 December 2026). The Overview tab shows a tip banner, two sub-tabs "Event activities" and "Integrations", a chart with the note "Events may take up to 30 minutes to appear", and a side panel: "Integrations: Conversions API · Meta Pixel" with "Manage integrations", and "1 Connected catalog" with "Manage status" (UI, 1 December 2026). Under the chart: "Add events", a column menu ("Event usage metrics"), an event filter and a search box (up to 50) (UI, 1 December 2026). The events table has the columns Events, Status, Used by, Integration, Event match quality, Total events and last received; Event match quality is scored out of 10 per event and Status can read "Update recommended" (UI, 1 December 2026).

**What each control does.** The dataset is the container that gathers Pixel, server and other events for an ad account `[M]` ([02 §2.5](02-signals.md#25-datasets)). The *Used by* and *Integration* columns appear to show which campaigns use an event and through which connection (browser Pixel or server) `[I]`; Event match quality shows how well the customer information sent with the event can be matched to people, and Meta's developer pages typically recommend 6.0 or higher `[M]` ([02 §2.11](02-signals.md#211-event-match-quality-advanced-matching-coverage-freshness-diagnostics-and-test-events)). "Manage status" under the connected catalog opens a dialog that lists catalogs with a "Connect website" switch and a link to the content-ID match rate in Commerce Manager (UI, 1 December 2026) `[M]` ([07 §2.4](07-catalog-commerce.md#24-matching-events-to-items-content-ids-and-the-catalog-match-rate)). **What to choose:** confirm that the event named in the ad set (2.4.1) shows recent activity under the right integration, and that purchases carry a value and currency `[M]` ([02 §2.3](02-signals.md#23-standard-events-and-their-parameters), [12 §2.1](12-playbooks.md#21-readiness-checklist-before-spending)). **Common mistakes:** reading the chart as proof that events are correct (it shows arrival, not completeness or deduplication) `[M]` ([02 §2.11](02-signals.md#211-event-match-quality-advanced-matching-coverage-freshness-diagnostics-and-test-events)).

Sources: ui#UI5-F11–F13, F26; modules 02 §2.5, 2.11.

#### 2.11.2 Diagnostics and Test events

![The Diagnostics tab: sub-tabs Active, Previously detected and Ignored, the line "Active errors", and the empty state "No errors at this time"](assets/ui/08-events-manager-diagnostics.png)

**What you see.** The Diagnostics tab reads "Find and resolve the top errors affecting your performance", with sub-tabs "Active", "Previously detected" and "Ignored". "Active errors: If an error has been detected in the last 3 days it will appear here. Follow the steps to resolve it." The list here was empty: "No errors at this time" (UI, 1 December 2026).

**What each control does.** Diagnostics lists errors detected in the last three days with steps to fix them; "Ignored" holds the ones you dismissed `[M]` ([02 §2.11](02-signals.md#211-event-match-quality-advanced-matching-coverage-freshness-diagnostics-and-test-events)). The Test events tab (not opened in this pass) lets you send a test request and see whether Meta received, deduplicated or dropped it, and keeps the result for 24 hours `[M]` ([02 §2.11](02-signals.md#211-event-match-quality-advanced-matching-coverage-freshness-diagnostics-and-test-events)). **What to choose:** open Diagnostics after every change to the website, the tag set-up or the server integration `[I]` ([12 §2.1](12-playbooks.md#21-readiness-checklist-before-spending)). **Common mistakes:** leaving a test code in production traffic (test events are real events) `[M]` ([02 §2.11](02-signals.md#211-event-match-quality-advanced-matching-coverage-freshness-diagnostics-and-test-events)); reading an empty Diagnostics list as proof that every event is deduplicated.

Sources: ui#UI5-F14; module 02 §2.11.

#### 2.11.3 History

![The History tab: a description, the filters Changed by and Activity type, and the table column headers; the rows are blacked out](assets/ui/09-events-manager-history.png)

**What you see.** A description of the tab, two filters ("Changed by" and "Activity type") and a table whose rows are blacked out (UI, 1 December 2026). **What it does:** lists past changes to the dataset, such as an access token being generated, the Conversions API being switched on, sharing with a business or ad account, and automatic advanced matching being turned on; entries can take up to 15 minutes to appear (UI, 1 December 2026) `[M]` ([02 §2.11](02-signals.md#211-event-match-quality-advanced-matching-coverage-freshness-diagnostics-and-test-events)). **What to choose:** use it to find who changed what and when whenever the event counts jump `[I]` ([11 §2.2](11-diagnostics.md#22-first-question-did-reality-change-or-did-the-measurement)). **Common mistakes:** treating a short or empty history as proof that nothing changed, since entries can take up to 15 minutes to appear.

Sources: ui#UI5-F15; module 02 §2.11.

#### 2.11.4 Settings

![Settings, upper part: Details (dataset ID, creator, owner) and Sharing (business portfolios and ad accounts) with Share buttons](assets/ui/10-events-manager-settings-top.png)

![Settings: the Meta Pixel settings switches Automatically include more detailed page and product info and Measure conversions on customer devices, both On, and the Data controls section](assets/ui/11-events-manager-settings-pixel-toggles.png)

![Settings: Automatic website matching (On) and the Conversions API section with Conversions API with Meta shown as Connected and Active](assets/ui/12-events-manager-settings-capi-with-meta.png)

**What you see.** The Settings tab runs down one long page (UI, 1 December 2026): Details (dataset ID, creator, owner), Sharing (business portfolios and ad accounts, with "Share with a business" and "Share with an ad account"), dataset categories, Meta Pixel settings, Data controls, event setup, website settings, Conversions API, and further items down the page (offline-conversion upload windows, in-store transactions, traffic permissions by website, auto tracking and tracking events without code) (UI, 1 December 2026). Meta Pixel settings has two switches, both On in this account: "Automatically include more detailed page and product info" and "Measure conversions on customer devices" ("measurement happens on your customer's device instead of exclusively on Meta servers") (UI, 1 December 2026). Data controls has "Manage parameter blocking" (a Review button) and "Manage event blocking" (UI, 1 December 2026). Further down "Automatic website matching" is On, with a button "Show customer information parameters"; the Conversions API section says "Send web events directly from your server", and its first card, "Conversions API with Meta", reads Connected, "Active · Last received" a few minutes earlier, and "Datasets connected (1)" (UI, 1 December 2026).

**What each control does.**
- *Detailed page and product info:* uses AI to send more page details, reviews and pricing with Pixel data (UI, 1 December 2026) `[M]` ([02 §2.15](02-signals.md#215-consent-limited-data-use-first-party-cookies-page-and-product-information-sensitive-data)).
- *Measure conversions on customer devices:* measures purchases on the customer's device, adds conversions to reports, is on by default and is not active for people in the EU and UK, and works alongside the Pixel and the Conversions API; Meta states no start date `[M]` ([02 §2.13](02-signals.md#213-on-device-measurement-measure-conversions-on-customer-devices)). Real sales do not change; reported conversions can rise `[I]`.
- *Automatic website matching (advanced matching):* matches hashed customer details such as email or phone to Meta accounts so more conversions can be attributed; the parameters it uses are listed under the button `[M]` ([02 §2.11](02-signals.md#211-event-match-quality-advanced-matching-coverage-freshness-diagnostics-and-test-events)).
- *Manage parameter blocking:* shows parameters blocked for possibly breaching the Business Tools terms, which you can fix and ask to unblock `[M]` ([13 §2.4](13-policy-privacy.md#24-what-may-not-be-sent-to-meta)).
- *Conversions API with Meta:* a server-side connection that Meta manages alongside the Pixel; the other routes on the same screen are a direct integration (needs developers) and a partner integration (no code) `[M]` ([02 §2.6](02-signals.md#26-the-conversions-api-what-it-is-why-it-exists-and-the-four-setup-options)). Two copies of one event are counted once only if the event name and event ID match, within 48 hours `[M]` ([02 §2.10](02-signals.md#210-deduplication-counting-one-purchase-once)).
- *Sharing:* controls which businesses and ad accounts can use this dataset; sharing needs a declared relationship and acceptance by the other business `[M]` ([02 §2.5](02-signals.md#25-datasets)).

**What to choose.** Leave the Pixel switches on unless a policy or legal reason says otherwise, record the ratio of reported to actual orders before you change anything, and check that "Active" shows a recent "last received" time `[M]` `[I]` ([12 §2.1](12-playbooks.md#21-readiness-checklist-before-spending), [02 §2.13](02-signals.md#213-on-device-measurement-measure-conversions-on-customer-devices)). **Common mistakes:** reading a rise in reported conversions after switching a setting on as a performance gain; sending the same event from browser and server with different event IDs, which counts one sale twice `[M]` ([02 §2.10](02-signals.md#210-deduplication-counting-one-purchase-once)).

Sources: ui#UI5-F16–F22; modules 02 §2.5–2.13.

#### 2.11.5 Integrations

![The Integrations page: Your existing integrations with Connected badges and a partner catalogue with search and filters, then the list of Meta products](assets/ui/15-events-manager-integrations.png)

**What you see.** "Your existing integrations" shows tiles with a green "Connected" badge: Conversions API gateway, Google Tag Manager, Conversions API and Meta Pixel, plus one more tile blacked out; counts under some tiles are blacked out (UI, 1 December 2026). Below, "Integrations: Connect marketing data from your business and get insights to optimize ad campaigns" with a "Connect data" button, a partner search and the filters "Filter by data source" and "Filter by categories"; "Meta Products" lists Meta Pixel (web events), Conversions API (web events), Facebook SDK (app events), Conversions API gateway and Signals gateway (UI, 1 December 2026). Other categories further down include e-commerce, analytics, website platforms, customer data platforms and tag management (UI, 1 December 2026).

**What each control does.** Each tile is one way events get to Meta; the Conversions API gateway sends web events from your own cloud server and de-duplicates automatically `[M]` ([02 §2.6](02-signals.md#26-the-conversions-api-what-it-is-why-it-exists-and-the-four-setup-options)). The same Pixel event can arrive by several routes, so the *Integration* column in 2.11.1 and the deduplication rules matter `[M]` ([02 §2.10](02-signals.md#210-deduplication-counting-one-purchase-once)). **What to choose:** the route with the least maintenance that fits your platform, partner or Meta-managed first `[I]` ([02 §2.6](02-signals.md#26-the-conversions-api-what-it-is-why-it-exists-and-the-four-setup-options)). **Common mistakes:** adding a second server route without checking deduplication.

Sources: ui#UI5-F25; module 02 §2.6.

#### 2.11.6 Custom conversions

![The Custom conversions empty state with a Create custom conversion button and the three explanations Measure, Optimize and Share](assets/ui/14-events-manager-custom-conversions-empty.png)

![The Create a custom conversion dialog: Name, Description, Data source, Action Source, Event, a standard event category and Rules with URL contains](assets/ui/13-events-manager-custom-conversion-create-dialog.png)

**What you see.** The empty state reads "Get started with custom conversions" with a button "Create custom conversion" and three notes: Measure, Optimize (map custom events to standard events) and Share (with other ad or business accounts and agencies) (UI, 1 December 2026). The dialog has "Name" (50 characters), "Description · Optional" (100), "Data source" (blacked out), "Action Source: Website", "Event: All URL traffic", "Choose a standard event for optimization" (a category chosen by Meta, or "Select your own category"), "Rules · Required" ("must meet all of these rules"; here "URL" "contains" and a box for keywords) and "Cancel" and "Create" (UI, 1 December 2026).

**What each control does.** A custom conversion is a rule on events or URL traffic that measures a more specific action, such as a thank-you page, and can serve as a performance goal `[M]` ([02 §2.4](02-signals.md#24-custom-events-and-custom-conversions)). "Contains" and "doesn't contain" tolerate tracking parameters; "equals" needs the exact full address `[M]` ([02 §2.4](02-signals.md#24-custom-events-and-custom-conversions)). Meta blocks custom conversions that suggest health or financial status `[M]` ([02 §2.4](02-signals.md#24-custom-events-and-custom-conversions)). **What to choose:** use a standard event when the Pixel already sends one; a custom conversion when only a page distinguishes the action `[I]` ([02 §2.4](02-signals.md#24-custom-events-and-custom-conversions)). **Common mistakes:** "URL equals" with an address that carries parameters; deleting one that an active ad set uses.

Sources: ui#UI5-F23, F24; module 02 §2.4.

### 2.12 Audiences

![The Audiences list: tabs, the Create audience button, label groups and labels, columns for Type, Estimated size, Match score, Status, Date created, Sharing and Audience ID](assets/ui/16-audiences-list-labels-statuses.png)

![The Create audience menu open: Custom audience, Lookalike audience and Saved audience](assets/ui/17-audiences-create-audience-menu.png)

![The Choose a custom audience source dialog: Your sources (Website, Customer list, App activity, Offline activity, Catalog) and Meta sources (Video, Instagram profile, Lead form, Events, Instant Experience, Facebook Page, Shopping, On-Facebook listings)](assets/ui/18-audiences-custom-audience-source-chooser.png)

**What you see.** The list view has tabs "All audiences", "Active ads", "Action needed" and "Unlabeled audiences", a search box, the buttons "Create audience", "Edit", "Share" and a bin, and a link "Switch to standard audience view" (UI, 1 December 2026). Rows are grouped by label: a group "Customers" holds labels "High value", "Low value", "At risk", "Disengaged" (UI, 1 December 2026). Columns: Audiences, Type, Estimated size, Match score, Status, Date created, Sharing, Audience ID (UI, 1 December 2026). In this account, rows were custom audiences of type "Customer List" with the note "Small after matching" under the size, and the statuses "Ready" or "Outdated" (UI, 1 December 2026). "Create audience" opens a three-item menu: Custom audience, Lookalike audience, Saved audience (UI, 1 December 2026). Choosing Custom audience opens "Choose a custom audience source": "Your sources" are Website, Customer list, App activity, Offline activity and Catalog; "Meta sources" are Video, Instagram profile, Lead form, Events, Instant Experience, Facebook Page, Shopping and On-Facebook listings; buttons "Cancel" and "Next" (UI, 1 December 2026).

**What each control does.**
- *Custom audience:* people you can recognise from your own sources or from actions on Meta; each source has its own retention window, up to 180 days for website and app activity `[M]` ([05 §2.4](05-audiences.md#24-custom-audiences-every-type-retention-windows-rules-customer-lists)).
- *Customer list:* needs at least 1,000 customers and one main identifier, has no retention clock, and shows Outdated if not updated for over 30 days; Match score (out of 10) shows how well the list matched `[M]` ([05 §2.4](05-audiences.md#24-custom-audiences-every-type-retention-windows-rules-customer-lists)).
- *Lookalike audience:* people similar to a source audience `[M]` ([05 §2.5](05-audiences.md#25-lookalike-audiences)).
- *Saved audience:* a saved set of targeting inputs, loaded in the ad set with "Use a saved audience" (2.7.1) `[M]` ([05 §2.3](05-audiences.md#23-audience-controls-ad-set-and-account-level-age-location-language-device)).
- *Labels:* tags such as High value or At risk; Meta's API can exclude all audiences with a label when a Sales ad set sets a customer-lifecycle goal `[M]` ([03 §2.7](03-campaign-structure.md#27-audience-segments-the-existing-customer-cap-and-customer-lifecycle)).
- *"Small after matching" and Outdated:* the matched list is small, or has not been refreshed, so it may deliver poorly (UI, 1 December 2026) `[I]`.

**What to choose.** Refresh customer lists on a schedule; use the "Action needed" tab as your to-do list; put purchasers in an exclusion for prospecting ad sets `[I]` ([05 §2.7](05-audiences.md#27-excluding-existing-customers-prospecting-and-retargeting)). The audience that suits each case: [17 §2.2](17-project-runbook.md#22-tree-s-sales).

**Common mistakes.** Leaving an Outdated list as an exclusion and then seeing buyers reached again; using a lookalike on a very small source; assuming a label, a segment definition or a custom audience in Audiences excludes anyone by itself.

Sources: ui#UI5-F28–F31; modules 05 §2.4–2.7, 03 §2.7.

### 2.13 Experiments

![Experiments, Create test: two cards, A/B Testing (compare up to 5 versions, best for quick tests) and Brand and Conversion Lift (best for big investment decisions)](assets/ui/21-experiments-create-test-types.png)

**What you see.** A left menu with "Create test" and "View results" (UI, 1 December 2026). A purple notice says that Conversion Lift and Brand Lift now share one unified setup with save-anytime drafts (UI, 1 December 2026). Two cards: "A/B Testing: Compare different versions of your ads to see what works best", tagged "Available to you", "Best for quick tests" and "Compare up to 5 versions", with the button "Create an A/B test"; and "Brand and Conversion Lift: Measure the incremental impact of your Meta ads with a Lift test", tagged "Brand Lift available to you", "Conversion Lift available to you" and "Best for big investment decisions", with "Create a Lift test" (UI, 1 December 2026). "View results" lists completed tests with date and type filters; in this account it held a completed test and its page was mostly empty, so it is not pictured (UI, 1 December 2026).

**What each control does.** An A/B test splits the audience into groups that never overlap and compares versions of one variable; the winner is the lowest cost per result `[M]` ([10 §2.7](10-measurement.md#27-experiments-conversion-lift-ab-tests-brand-lift-and-holdouts), [06 §2.7](06-creative.md#27-creative-testing-ab-tests-the-creative-testing-feature-and-how-to-design-a-valid-test)). A Lift test randomly holds some people out to measure how many conversions the ads caused, which attribution cannot do `[M]` ([10 §2.7](10-measurement.md#27-experiments-conversion-lift-ab-tests-brand-lift-and-holdouts)). Results appear under View results and in Ads Manager charts `[M]` ([06 §2.7](06-creative.md#27-creative-testing-ab-tests-the-creative-testing-feature-and-how-to-design-a-valid-test)). **What to choose:** A/B tests for creative or audience questions; Lift tests for big budget decisions and only when volume is high enough `[I]` ([10 §2.7](10-measurement.md#27-experiments-conversion-lift-ab-tests-brand-lift-and-holdouts), [12 §2.7](12-playbooks.md#27-testing-creative)). Meta's guide for a Conversion Lift study: the ad account should have a campaign that started in the past year with at least USD 5,000 of spend and at least 500 conversions, as a guide rather than a rule `[M]` ([10 §2.7](10-measurement.md)). **Common mistakes:** changing two variables; unequal budgets; reading a win on cost per result as proof of incremental sales.

Sources: ui#UI5-F32; modules 10 §2.7, 06 §2.7.

### 2.14 Advertising settings

![Advertising settings, lower part: the Creating ads cards Creative features, Audience segments, Verifications and ad transparency, Marketing messages, Datasets and pixels, Third-party reporting, Name templates and Social information](assets/ui/74b-advertising-settings-creating-ads-cards.png)

**What you see.** The page (upper part in the picture of 2.5) opens with "Your advertising settings give you access to features and recommendations based on your business and are used when you create ads for this ad account", two buttons "Billing and payments" and "Ad account settings", and a "Shortcuts" panel with four cards: "Engaged audience" (Defined), "Existing customers" (Defined), "Audience controls" (Not defined) and "Placement controls" (Not defined) (UI, 1 December 2026). "Your business" holds "Account controls" ("No account controls set") and "Value rules" ("No rule sets created") (UI, 1 December 2026). "Creating ads" holds eight cards: Creative features ("Test new creative features: Off"), Audience segments (Engaged audience and Existing customers: Defined), Verifications and ad transparency (Verifications: Available; Advertiser and payer: Not added), Marketing messages (WhatsApp, Off), Datasets and pixels (a count, blacked out), Third-party reporting (Ad account: Unconnected), Name templates ("No name templates created") and Social information (UI, 1 December 2026).

**What each control does.**
- *Audience controls and Placement controls (account controls):* a minimum age, excluded locations and excluded placements that apply to all active campaigns, including new ones; changes can take up to 48 hours; they do not apply to special-category ads; they do not turn the Advantage+ label off `[M]` ([05 §2.3](05-audiences.md#23-audience-controls-ad-set-and-account-level-age-location-language-device), [03 §2.4](03-campaign-structure.md#24-what-makes-a-campaign-advantage-and-the-retirement-of-the-legacy-types)).
- *Engaged audience, Existing customers, Audience segments:* the definitions behind the segment reporting of 2.3.3; they classify, they do not exclude `[M]` ([03 §2.7](03-campaign-structure.md#27-audience-segments-the-existing-customer-cap-and-customer-lifecycle)).
- *Value rules:* where rule sets are created (2.5).
- *Creative features:* a switch to test new creative features in eligible campaigns, Off here (UI, 1 December 2026); see [06 §2.4](06-creative.md#24-advantage-creative-enhancements-generative-ai-defaults-switching-off-labels) for the features.
- *Verifications and ad transparency:* verification status and default advertiser and payer details shown in Meta's ad library (UI, 1 December 2026).
- *Marketing messages:* allow new campaigns to include marketing messages on WhatsApp (UI, 1 December 2026).
- *Datasets and pixels:* the connected sources, as in 2.11; *Third-party reporting:* connects another reporting tool (2.9.9); *Name templates:* naming patterns for campaigns, ad sets and ads (2.3.1); *Social information:* controls likes and follows shown on ads (UI, 1 December 2026).

**What to choose.** Set account controls first for any rule that must hold in every campaign, such as a minimum age or a country you cannot ship to `[I]` ([05 §2.3](05-audiences.md#23-audience-controls-ad-set-and-account-level-age-location-language-device)); define both audience segments before reading any "new customer" report `[I]` ([03 §2.7](03-campaign-structure.md#27-audience-segments-the-existing-customer-cap-and-customer-lifecycle)); create a name template `[I]`.

**Common mistakes.** Setting a rule only on one ad set and then creating a campaign without it; expecting account controls to reach special-category ads; assuming "Existing customers: Defined" removes them from delivery.

Sources: ui#UI6-F24; modules 03 §2.4, §2.7, 05 §2.3.

### 2.15 A ten-minute account check using these screens

This check uses only screens from this guide. It follows the daily fault check of [17 §2.8](17-project-runbook.md#28-operating-cadence) and the readiness checklist of [12 §2.1](12-playbooks.md#21-readiness-checklist-before-spending), and it decides nothing; if a step turns something up, open the playbook in [17 §2.9](17-project-runbook.md#29-incident-playbooks) before changing any setting. `[I]`

1. **Spend and status (2 minutes).** In the Campaigns tab, look at Amount spent against plan and the Delivery column at all three levels; open any Rejected or Update required item (2.10.1). Check Business Support Home for payment or restriction notices (2.1.1).
2. **Learning (1 minute).** Note any ad set labelled Learning limited; compare its weekly results with 50 (2.6, 2.10.1).
3. **Events arriving (2 minutes).** In Events Manager, open the dataset and check that the optimised event shows recent activity under the expected integration, and the "last received" time under Settings (2.11.1, 2.11.4). Compare today's count with the shop's own order count for the same hours `[I]`.
4. **Diagnostics and history (1 minute).** Open Diagnostics for active errors; if counts jumped, open History to see what changed (2.11.2, 2.11.3).
5. **Counting rule (1 minute).** Confirm the Attribution setting column is the one you judge by; use Compare attribution settings before reading a trend (2.4.3, 2.10.4).
6. **Where (1 minute).** If cost per result moved, open one placement breakdown and read it at campaign level, not as a verdict (2.10.3).
7. **Audiences (1 minute).** Open the "Action needed" tab; refresh any Outdated list that serves as an exclusion (2.12).
8. **Account-wide rules (30 seconds).** Check that Advertising settings still show the account controls you expect (2.14).
9. **Recommendations (30 seconds).** Read Account overview; note recommendations but apply none in a check (2.10.5).
10. **Write it down.** Record anything odd and its time in the decision log before touching a setting `[I]` ([17 §2.8](17-project-runbook.md#28-operating-cadence), [12 §2.6](12-playbooks.md#26-the-weekly-review)).

Sources: modules 00 §2.6, 02 §2.11, 03 §2.8, 12 §2.1, 12 §2.6, 17 §2.8; screens of sections 2.1 to 2.14.

## 3. Practitioner evidence

The practitioner material read for this knowledge base says little about screens. The rows below are the few reports about Ads Manager's own controls that other modules already cite; they agree with what the screens in section 2 show, and each is a report, not Meta's documentation.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| WeltPixel, 2026 (see [10 §3.1](10-measurement.md#31-attribution-settings)) | Use Compare attribution settings to judge trends across the March 2026 counting change | Vendor | Agrees with 2.10.4: the dialog exists for exactly this and is reporting-only |
| Search Engine Journal, 12 November 2025 (see [06 §3.5](06-creative.md#35-flexible-ads-and-dynamic-creative)) | The Breakdown by creative shows per-asset clicks, impressions, CTR and spend; custom conversions cannot be broken down by asset | Trade press; screens as of October 2025 | Adds to 2.10.3: the Creative and Dynamic creative element submenus are the place to look |
| Fastlane, 22 November 2026 (see [06 §3.1](06-creative.md#31-how-creative-affects-delivery-diversification-and-similarity)) | A "Creative diversity" column rates ad sets High, Medium or Low from thumbnails | Vendor; rules of thumb undisclosed | Relates to 2.10.2: the column was listed as in development under Supporting metrics in the account seen for [00 §2.6](00-foundations.md#26-a-tour-of-ads-manager) |
| A user's Ads Manager observation, 25 March 2025 (see [06 §3.4](06-creative.md#34-advantage-creative-and-generative-ai)) | The Advantage+ creative counter changed when text enhancements were switched off, so it is not a simple count | Single user | Relates to 2.9.5: read the counters (0/7, 1/3) as labels, not totals |
| Loomer, March 2026 (see [11 §3.1](11-diagnostics.md#31-the-identity-and-diagnostic-order-in-practice)) | Used the placement breakdown to locate where a cost jump began | Single case study | Agrees with 2.10.3, with the caution there that a row is not a verdict |
| PPC Land, 26 August 2026 (see [03 §3.7](03-campaign-structure.md#37-placements)) | Advertisers reported the ad set placements control disappearing; the author of the original post had not seen it himself | Trade press quoting a social post; no Meta statement at the time | Consistent with 2.8.1, where the ad set showed only a summary, but the picture is one account and does not confirm the report |

Sources: modules 03 §3.7, 06 §3.1, §3.4–3.5, 10 §3.1, 11 §3.1.

## 4. Field hypotheses (untested)

### 4.1 Social posts and creator videos `[S]`

None are used in this module; the screens are described in section 2 and the open points are in section 5.

### 4.2 AI-assistant answers `[A]`

We asked Meta's business assistant ten questions in the panel of 2.1.2. Its answers are not Meta's documentation. The right-hand column says where an answer agrees or disagrees with Meta's screens and pages; none was turned into advice in section 2.

| Question | Answer, paraphrased `[A]` | Status against Meta's screens and pages | How to check |
|---|---|---|---|
| What does "Measure conversions on customer devices" do? (2.11.4) | A measurement setting that may add device-measured or modelled purchases, so counts can be higher with it on; it does not change real sales; attribution windows still apply. It could not confirm how a purchase inside a web view in another app is treated, and named no help article | Agrees with Meta's page ([02 §2.13](02-signals.md#213-on-device-measurement-measure-conversions-on-customer-devices)) and with the switch text on screen ("measurement happens on your customer's device"); the web-view case is unconfirmed | Open Events Manager, then the dataset's Settings tab, and read the Meta Pixel settings switch. |
| What is "Conversions API through Meta" and how are duplicates handled? (2.11.4, 2.11.5) | A Meta-managed server route that sends a second copy of events beside the Pixel; copies are merged only when event name and event ID match (or event name with an external or browser ID); otherwise the first received is kept; check in Test events and Diagnostics | Agrees with [02 §2.10](02-signals.md#210-deduplication-counting-one-purchase-once); the "Conversions API with Meta" card with Connected and Active appears on screen (2.11.4) | Open Events Manager, then the dataset's Settings tab (Conversions API card) and check Test events. |
| Can a sale inside a third-party mini app be counted with a Website conversion location? (2.4.1) | No; the Pixel on your site never fires there; options are an App or Website-and-app location, a partner integration, or a combined website and app event needing eligible events from both sources in the past 28 days | No Meta page read documents a conversion location for mini apps ([02 §2.18](02-signals.md#218-when-the-sale-happens-somewhere-you-do-not-own-mini-apps-marketplaces-and-chats)); the combined-event pages the assistant named were not read; unconfirmed | Open a draft ad set and read the conversion-location list; check Meta's current pages on mini apps. |
| Can cancelled cash-on-delivery orders be subtracted from Purchases? | No cancel event exists; a sent Purchase cannot be edited or retracted; send Purchase only when an order is confirmed or delivered; reconcile cancellations outside Meta | Agrees with what the Meta pages read describe, which is no reversal event ([10 §2.13](10-measurement.md#213-cash-on-delivery-cancellations-and-orders-meta-cannot-see)); the advice on timing is not on any Meta page | Read Meta's server-event pages for any cancellation or refund event, then reconcile outside Meta. |
| Why can Purchases in a region breakdown exceed shop orders? (2.10.3) | Duplicate counting, modelled or on-device conversions, attribution date differing from order date, cancelled orders; it suggested Test events, Diagnostics, a region breakdown with Compare attribution settings, and a Meta page on Aggregated Event Measurement and an event-source breakdown view | **Disagrees on two points:** the Events Manager menu seen has no Aggregated Event Measurement page (2.11, [02 §2.12](02-signals.md#212-aggregated-event-measurement-then-and-now)), and no "event breakdown by event source" view was found in the screens read; the other checks exist as screens (2.10.3, 2.10.4, 2.11.2) | Open the Breakdown menu, choose Geography and Region, and compare with the Purchases column. |
| How should two location campaigns be structured and bid? (2.3.2, 2.4.2) | One ad set per location, a broad audience with purchasers excluded, one conversion event, highest volume for the first 7 to 10 days, no cost cap or bid cap at launch because a cap below current cost throttles delivery, no daily edits for a few days, and merge the locations if neither reaches 50 results a week | Mostly agrees with [04 §2.2.6](04-bidding-budget.md#226-choosing-and-sequencing); **differs on duration:** Meta's pages say at least two weeks of highest volume before adding a cost goal | Read Meta's performance-goal and learning pages, then compare the ad sets in a draft. |
| What is the opportunity score? (2.10.5) | An account-level 0 to 100 score on how optimised the account is; recommendations ranked by points; changes to targeting, creative, placement or event, or a budget rise of over about 20%, restart learning | Agrees with [01 §2.12](01-system-model.md#212-opportunity-score) on the score; the 20% figure is the assistant's and is on no Meta page read | Open Account overview and read the score and its tooltip. |
| How is "Budget recommendation based on similar businesses" computed? (2.6) | Compares your budget with the median of similar advertisers whose ad sets exit learning; a benchmark not tied to your cost per result; its own rule is daily budget = 50 × cost per result ÷ 7 | No Meta page read describes the method; the formula is the learning arithmetic of [01 §2.7](01-system-model.md#27-the-learning-phase), so plausible but unconfirmed; the screen shows no method | Compare the recommended figure with 50 times cost per result divided by 7 before pressing Apply. |
| Do ad sets with manual placements change on their own, and what does a duplicate get? (2.8.1) | They keep their placements until edited; a duplicate gets current defaults (Advantage+ placements) and can be switched back before publishing | Unconfirmed; Meta's notice says manual selection is being removed for Sales ad sets ([03 §2.8](03-campaign-structure.md#28-placements)) and the ad set seen showed only a summary (2.8.1); test in a draft | Open a draft ad set's Placements card and check whether a placement list appears. |
| Does the "Existing customers" definition exclude anyone? (2.3.3, 2.14) | No: it is an account-level reporting definition; excluding a customer list in the ad set stops delivery to that list for that ad set | Agrees with [03 §2.7](03-campaign-structure.md#27-audience-segments-the-existing-customer-cap-and-customer-lifecycle), [05 §2.7](05-audiences.md#27-excluding-existing-customers-prospecting-and-retargeting) and with the "Audience segment reporting" card on screen | Open the ad set audience and check the exclusion list, not the reporting segment. |

Sources: ui#MA-F1–F10; modules 01 §2.7, §2.12, 02 §2.10–2.13, §2.18, 03 §2.7–2.8, 04 §2.2.6, 05 §2.7, 10 §2.13.

## 5. What is not known

**Screens not captured, and why.**
- *The creation flow after Continue (2.2).* The visit was read-only and nothing was created. Described from Meta's pages in the modules.
- *The conversion-location and performance-goal lists (2.4.1).* Locked on every published ad set; the dropdowns do not open.
- *The campaign-level bid strategy (2.3.2) and the budget-strategy list (2.6).* The campaign seen had ad set budgets, and the list of daily and lifetime choices was not opened.
- *The dynamic creative section (2.4.2, 2.9.8).* The card was empty in the ad sets seen, and no section appeared in the ad editor.
- *A catalog ad set, the catalog route in Ad setup (2.9.2) and Commerce Manager.* No catalog ad set was opened. Commerce Manager opened as a business-level page listing assets beyond this one ad account, so it was deliberately not saved; catalog diagnostics were not reachable from the account used, so the content-ID match rate was not readable. The guide therefore describes only what Meta's pages say in [07 §2.4](07-catalog-commerce.md#24-matching-events-to-items-content-ids-and-the-catalog-match-rate) and [07 §2.3](07-catalog-commerce.md#23-catalog-quality-diagnostics-and-review).
- *The Test events tab (2.11.2), and the Reports, Export and Grouping controls (2.1.2).* Visible, not opened.
- *The manual placement list (2.8.1) and the live preview thumbnails (2.9.10).* The editor showed only a summary, and the preview showed only a notice.

**Rollout differences.** Meta changes these screens account by account and without dating each change. Placement selection, the Advantage+ labels, the attribution wording, the Creative testing card and the "Priorities" strip may differ in your account; where this guide and your screen disagree, trust your screen and the live help page ([03 §2.8](03-campaign-structure.md#28-placements)).

**Controls whose effect Meta does not document in the pages read.**
- The switch at the top right of each editor and its labels (2.3.1).
- The alternative value of "Conversion count" (2.4.3) and the other values of "Delivery type" beyond standard and accelerated (2.4.3).
- Why the ROAS goal was greyed although a notice announced it (2.4.2); and what turned "Advantage+" off for the audience card of the ad set seen (2.7.1).
- How "Budget recommendation based on similar businesses" is computed (2.6).
- What "Skippable ads" and "Review defaults" do in detail (2.8.1, 2.9.1).
- The columns "Profit" and "pLTV" (predicted lifetime value) in the standard events grid, listed in [00 §2.6](00-foundations.md#26-a-tour-of-ads-manager).
- Which enhancements are on by default ([06 §2.4](06-creative.md#24-advantage-creative-enhancements-generative-ai-defaults-switching-off-labels)).

**Observations the sources do not explain.** The Region breakdown returned spend but no results in the account seen (2.10.3); the Account overview showed an available budget recommendation while the opportunity score read 100 and the table panel said no recommendations were available (2.10.5); the special-category list names insurance services, which the help article read for [13 §2.2](13-policy-privacy.md#22-special-ad-categories) does not (2.3.4).

**Evidence limits.** One account, one day, read-only. Statuses (2.10.1) could not be shown because the rows were redacted. Every number in a Meta label on screen (for example "lower CPR" and "lower CPA" (cost per action) notes) is Meta's claim without a published method.

## 6. Check yourself

1. **Where do you set the minimum age that must apply to every campaign in the account, and how long can a change take?** In Advertising settings, on the "Audience controls" card (2.14); the change can take up to 48 hours, and it does not apply to special-category ads [05 §2.3](05-audiences.md#23-audience-controls-ad-set-and-account-level-age-location-language-device).
2. **A published ad set's conversion event needs to change. What do you do, and why?** The conversion location, performance goal, dataset, conversion event and attribution model are greyed out after publishing (2.4.1, 2.4.2). Duplicate the ad set, change the event in the copy before publishing, and expect a new learning phase [01 §2.7](01-system-model.md#27-the-learning-phase).
3. **You excluded one placement on the ad set and the campaign lost its "Advantage+" label. Which two controls on the Placements card decide how absolute that exclusion is?** "Allow limited spending to excluded placements" (up to 5% of budget may still go there) and the account controls' "Excluded placements", which apply to every campaign without removing the label (2.8.1) [03 §2.8](03-campaign-structure.md#28-placements).
4. **What does "Compare attribution settings" change in delivery?** Nothing: its own text says the selections are for reporting only and do not change optimisation (2.10.4) [10 §2.5](10-measurement.md#25-comparing-attribution-settings-in-ads-manager).
5. **Where would you check whether yesterday's purchases reached Meta at all, and which tab tells you about errors?** Events Manager > Datasets > the dataset's Overview tab (events table, last received) and Diagnostics for errors of the last three days (2.11.1, 2.11.2) [02 §2.11](02-signals.md#211-event-match-quality-advanced-matching-coverage-freshness-diagnostics-and-test-events).
6. **Your Audiences list shows a customer list as Outdated and used as an exclusion. What is the risk and where do you fix it?** Buyers may be reached again by prospecting ad sets; refresh the list in Audiences, filtering by the "Action needed" tab (2.12) [05 §2.4](05-audiences.md#24-custom-audiences-every-type-retention-windows-rules-customer-lists), [05 §2.7](05-audiences.md#27-excluding-existing-customers-prospecting-and-retargeting).
7. **"Existing customers: Defined" appears in Advertising settings. Does it stop ads reaching those people?** No; it only defines the segment for reporting; exclusion happens in the ad set audience (2.3.3, 2.7.2, 2.14) [03 §2.7](03-campaign-structure.md#27-audience-segments-the-existing-customer-cap-and-customer-lifecycle).
8. **The Breakdown by placement shows one placement with a high cost per result. Should you exclude it?** Not on that evidence: a row with a higher average cost can be where the next unit of money buys most (the breakdown effect); read it at campaign level and, for Sales, remember exclusions turn the Advantage+ label off (2.10.3, 2.8.1) [01 §2.11](01-system-model.md#211-audience-saturation-frequency-first-time-impression-ratio-and-the-breakdown-effect).

## 7. Connects to

- [00-foundations](00-foundations.md): the tour of Ads Manager ([00 §2.6](00-foundations.md#26-a-tour-of-ads-manager)) and the delivery statuses ([00 §2.10](00-foundations.md#210-ad-review-and-delivery-statuses)); this module adds the screens for creation, Events Manager, Audiences and Advertising settings.
- [02-signals](02-signals.md): every control in 2.11 is explained there; check it with 2.15, steps 3 and 4.
- [03-campaign-structure](03-campaign-structure.md), [04-bidding-budget](04-bidding-budget.md), [05-audiences](05-audiences.md), [06-creative](06-creative.md): each step in 2.2 to 2.9 links to the section that explains the right choice.
- [10-measurement](10-measurement.md): the attribution setting (2.4.3) and Compare attribution settings (2.10.4); Experiments (2.13).
- [12-playbooks](12-playbooks.md) and [17-project-runbook](17-project-runbook.md): the readiness checklist and the daily fault check that 2.15 shortens; the decision trees that tell you what to choose in each field.
- [14-glossary](14-glossary.md): every term used here.
